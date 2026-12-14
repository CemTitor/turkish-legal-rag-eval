"""LLM hakem eval'i (Faz 4.4): kaydedilmiş bir cevap çalıştırmasını hakeme puanlatır.

  uv run python -m scripts.run_judge --answers answers_v2
  uv run python -m scripts.run_judge --answers answers_v2 --only kv01,dm07   (hızlı deneme)
  uv run python -m scripts.run_judge --answers answers_v2 --prompt v1        (eski hakem)

Cevap modeli yeniden çalışmaz. Modelin gördüğü bağlam, aynı arama yeniden koşularak kurulur (arama
deterministik); kaydedilen kaynak listesiyle eşleşmeyen soru raporda işaretlenir.

Ölçülenler (app/judge.py): answer correctness (correct/partial/incorrect), faithfulness (bağlamda
karşılığı olan iddia oranı), citation precision (atıflı iddialardan kaynağınca desteklenenlerin oranı),
v2'de answer relevance (relevant/partial/off_topic). Reddedilen cevaplar hakeme gitmez: "refused"
sayılır (cevaplı setlerde correctness 0).

Çıktılar results/<answers>/ altına; v1 eski adlarla (judge.jsonl, judge_metrics.json, judge_rapor.md),
sonraki sürümler ekle: judge_v2.jsonl, judge_metrics_v2.json, judge_rapor_v2.md. v1 dosyaları eski
(Türkçe) anahtarlarla yazılmıştı; okurken app/metric_keys.normalize ile çevrilir. v1 sonucu varsa
rapora karşılaştırma eklenir. Rapordaki "Elle kontrol": 10 karar, katmanlı örnek (önce incorrect ve
partial), önceki sürümün elle kontrol örneğindeki sorular hariç (human evaluation).
"""
from __future__ import annotations

import argparse
import json
import random
import time
from collections import defaultdict
from datetime import date
from pathlib import Path

from app.answer import DEFAULT_CONTEXT_ITEM, SEARCH_DEPTH, build_sources, format_context, load_prompt
from app.config import settings
from app.judge import Verdict, judge
from app.metric_keys import normalize_row

RESULTS = Path("results")
HAND_CHECK = 10


# ---------- saf fonksiyonlar (test edilir) ----------

def files(version: str) -> tuple[str, str, str]:
    """(judge.jsonl, judge_metrics.json, judge_rapor.md) adları; v1 eski adları korur."""
    sfx = "" if version == "v1" else f"_{version}"
    return f"judge{sfx}.jsonl", f"judge_metrics{sfx}.json", f"judge_rapor{sfx}.md"


def judged_row(row: dict, v: Verdict | None) -> dict:
    """Bir cevabın hakem sonucu. v None ise cevap reddedilmiştir."""
    if v is None:
        return {"verdict": "refused", "score": 0.0 if row.get("expected") else None, "relevance": None,
                "relevance_score": None, "faithfulness": None, "citation_precision": None, "claims": [],
                "unsupported": 0}
    return {"verdict": v.correctness, "reason": v.reason, "score": v.correctness_score, **v.rulings,
            "relevance": v.relevance, "relevance_score": v.relevance_score,
            "faithfulness": v.faithfulness, "citation_precision": v.citation_precision,
            "claims": [c.__dict__ for c in v.claims], "unsupported": len(v.unsupported())}


def summarize(rows: list[dict], key: str) -> dict:
    groups: dict[str, list[dict]] = defaultdict(list)
    for r in rows:
        groups[r[key]].append(r)
        groups["TOPLAM"].append(r)
    out = {}
    for g, rs in groups.items():
        scored = [r for r in rs if r["score"] is not None]
        answered = [r for r in scored if r["verdict"] != "refused"]
        faith = [r["faithfulness"] for r in rs if r["faithfulness"] is not None]
        rel = [r["relevance_score"] for r in rs if r.get("relevance_score") is not None]
        cited = [c for r in rs for c in r["claims"] if c["cites"]]
        out[g] = {
            "n": len(rs),
            **{lab: sum(r["verdict"] == lab for r in rs) for lab in ("correct", "partial", "incorrect", "refused", "error")},
            # tüm cevaplı sorular üzerinden (refused = 0) ve yalnızca cevap verilenler üzerinden
            "answer_correctness": round(sum(r["score"] for r in scored) / len(scored), 3) if scored else None,
            "answer_correctness_answered": round(sum(r["score"] for r in answered) / len(answered), 3) if answered else None,
            "answer_relevance": round(sum(rel) / len(rel), 3) if rel else None,
            "off_topic": sum(r.get("relevance") == "off_topic" for r in rs),
            "faithfulness": round(sum(faith) / len(faith), 3) if faith else None,
            # mikro ortalama: tüm atıflı iddialar tek havuzda
            "citation_precision": round(sum(bool(c["supported"]) for c in cited) / len(cited), 3) if cited else None,
            "unsupported_citations": sum(not c["supported"] for c in cited),
        }
    return out


def failure_split(rows: list[dict], answers: list[dict]) -> dict:
    """Correct olmayan cevaplar: hata aramada mı (beklenen madde bağlamda yok) üretimde mi (bağlamda var)?

    Hakemin etiket veremediği (unknown/error) ve beklenen maddesi olmayan sorular sayılmaz."""
    in_ctx = {a["id"]: a.get("expected_in_context") for a in answers}
    out = {lab: {"retrieval": 0, "generation": 0} for lab in ("incorrect", "partial", "refused")}
    for r in rows:
        ctx = in_ctx.get(r["id"])
        if r["verdict"] in out and ctx is not None:
            out[r["verdict"]]["generation" if ctx else "retrieval"] += 1
    gen = sum(v["generation"] for v in out.values())
    ret = sum(v["retrieval"] for v in out.values())
    return {**out, "total": {"retrieval": ret, "generation": gen},
            "generation_share": round(gen / (gen + ret), 3) if gen + ret else None}


# ---------- çıktı ----------

def _fmt(x) -> str:
    return "–" if x is None else f"{x:.2f}"


def hand_check_sample(rows: list[dict], exclude: set[str], k: int = HAND_CHECK, seed: int = 7) -> list[dict]:
    """Elle kontrol örneği: önce incorrect, sonra partial, sonra correct; her katmandan sırayla birer tane
    (seed'li karıştırma). Önceki elle kontroldeki sorular hariç. Leniency bias sınırda kararlarda olduğu
    için katmanlı: rastgele 10 çoğunlukla 'correct' olurdu."""
    rng = random.Random(seed)
    strata = []
    for lab in ("incorrect", "partial", "correct"):
        pool = [r for r in rows if r["verdict"] == lab and r["id"] not in exclude]
        rng.shuffle(pool)
        strata.append(pool)
    out: list[dict] = []
    while len(out) < k and any(strata):
        for pool in strata:
            if pool and len(out) < k:
                out.append(pool.pop())
    return out


def compare(prev: list[dict], rows: list[dict]) -> tuple[dict, list[tuple[dict, str]]]:
    """Önceki hakem sürümüyle aynı cevaplarda karşılaştırma: (önceki etiket, yeni etiket) sayımı ve değişenler."""
    before = {r["id"]: normalize_row(r)["verdict"] for r in prev}
    matrix: dict[tuple[str, str], int] = defaultdict(int)
    changed = []
    for r in rows:
        b = before.get(r["id"])
        if b is None:
            continue
        matrix[(b, r["verdict"])] += 1
        if b != r["verdict"]:
            changed.append((r, b))
    return dict(matrix), changed


def human_agreement(rows: list[dict], labels: list[dict]) -> dict:
    """İnsan etiketleriyle (human_labels.jsonl) hakem uyumu. Etiketler cevaba aittir, hakem sürümüne değil:
    aynı etiketlerle v1 ve v2 karşılaştırılabilir. Relevance yalnızca hakem relevance verdiyse sayılır."""
    by_id = {normalize_row(r)["id"]: normalize_row(r) for r in rows}
    items, c_ok, r_ok, r_n = [], 0, 0, 0
    for h in labels:
        r = by_id.get(h["id"])
        if r is None:
            continue
        cok = r["verdict"] == h["correctness"]
        rok = None if r.get("relevance") is None else r["relevance"] == h["relevance"]
        c_ok += cok
        if rok is not None:
            r_n += 1
            r_ok += rok
        items.append({"id": h["id"], "human": h["correctness"], "judge": r["verdict"], "correctness_agree": cok,
                      "human_relevance": h["relevance"], "judge_relevance": r.get("relevance"),
                      "relevance_agree": rok, "note": h.get("note", "")})
    n = len(items)
    return {"n": n, "correctness_agree": c_ok, "correctness_agreement": round(c_ok / n, 3) if n else None,
            "relevance_n": r_n, "relevance_agree": r_ok,
            "relevance_agreement": round(r_ok / r_n, 3) if r_n else None, "items": items}


def second_judge(rows: list[dict], labels: list[dict], human_labels: list[dict] | None = None) -> dict:
    """İkinci hakem (claude_labels.jsonl, reddedilmeyen tüm cevaplar) ile hakem uyumu; insan etiketi varsa
    ikinci hakemin insanla uyumu da. Aynı ölçüm human_agreement ile yapılır, yalnızca etiket kaynağı farklı."""
    agree = human_agreement(rows, labels)
    matrix: dict = defaultdict(int)
    for it in agree["items"]:
        matrix[(it["judge"], it["human"])] += 1
    vs_human = None
    if human_labels:
        as_rows = [{"id": l["id"], "verdict": l["correctness"], "relevance": l.get("relevance")} for l in labels]
        vs_human = human_agreement(as_rows, human_labels)
    return {**agree, "matrix": dict(matrix), "vs_human": vs_human,
            "reviewer": labels[0].get("reviewer", "") if labels else ""}


def report(meta: dict, rows: list[dict], by_cat: dict, by_origin: dict,
           prev: list[dict] | None = None, exclude: set[str] = frozenset(),
           human: dict | None = None, second: dict | None = None, split: dict | None = None) -> str:
    L = [f"# Hakem raporu: {meta['answers']}", "",
         f"- **Tarih:** {meta['date']}  |  **Hakem:** `{meta['judge_model']}` (prompt `{meta['judge_prompt']}`)  |  "
         f"**Cevap modeli:** `{meta['answer_model']}` (prompt `{meta['answer_prompt']}`, `{meta['retriever']}`)",
         f"- **Soru seti:** {meta['n']} soru (hash `{meta['golden_hash']}`)  |  **Süre:** {meta['seconds']} sn  |  "
         f"**Bağlamı eşleşmeyen:** {meta['context_mismatch'] or 'yok'}", ""]
    head = ("| {} | n | Correct | Partial | Incorrect | Refused | Answer correctness | Answer correctness (answered) | "
            "Answer relevance | Off-topic | Faithfulness | Citation precision | Unsupported citations |")
    for title, table in (("Kategori", by_cat), ("Köken", by_origin)):
        L += [head.format(title), "|---|---|---|---|---|---|---|---|---|---|---|---|---|"]
        for g, s in sorted(table.items(), key=lambda kv: kv[0] == "TOPLAM"):
            name = f"**{g}**" if g == "TOPLAM" else g
            L.append(f"| {name} | {s['n']} | {s['correct']} | {s['partial']} | {s['incorrect']} | {s['refused']} | "
                     f"{_fmt(s['answer_correctness'])} | {_fmt(s['answer_correctness_answered'])} | "
                     f"{_fmt(s['answer_relevance'])} | {s['off_topic']} | {_fmt(s['faithfulness'])} | "
                     f"{_fmt(s['citation_precision'])} | {s['unsupported_citations']} |")
        L.append("")
    L += ["### Nasıl okunur", "",
          "- **Answer correctness:** correct=1, partial=0.5, incorrect ve refused=0; cevaplı soruların ortalaması. "
          "**Answered:** yalnızca reddedilmeyenler. v2'de incorrect = ana hüküm yanlış ya da konu dışı.",
          "- **Answer relevance (v2):** relevant=1, partial=0.5, off_topic=0; cevap doğru olmasa da sorulan soruya mı cevap veriyor.",
          "- **Faithfulness:** cevaptaki iddiaların bağlamda karşılığı olan oranı (cevap başına, sonra ortalama).",
          "- **Citation precision:** `[K]` etiketli iddiaların, etiketin gösterdiği madde tarafından gerçekten "
          "desteklenen oranı (tüm atıflı iddialar tek havuzda).",
          "- Hakem de bir model; kararları aşağıdaki örnekle elle kontrol edilir.", ""]
    if split:
        t = split["total"]
        L += ["## Hata nerede: arama mı, üretim mi?", "",
              "Correct olmayan cevaplar, beklenen madde modelin gördüğü bağlamda (ilk 5 parça) var mıydı diye "
              "ayrıldı. Varsa hata üretimde (model doğru maddeyi gördü), yoksa aramada.", "",
              "| Karar | Arama (madde bağlamda yok) | Üretim (madde bağlamda) |", "|---|---|---|"]
        for lab in ("incorrect", "partial", "refused"):
            L.append(f"| {lab} | {split[lab]['retrieval']} | {split[lab]['generation']} |")
        L += [f"| **toplam** | {t['retrieval']} | {t['generation']} ({_fmt(split['generation_share'])}) |", ""]
    if prev:
        matrix, changed = compare(prev, rows)
        labs = ["correct", "partial", "incorrect", "unknown", "refused", "error"]
        L += ["## Önceki hakem sürümüyle karşılaştırma (aynı cevaplar)", "",
              "Satır: önceki karar, sütun: bu karar.", "", "| | " + " | ".join(labs) + " |",
              "|---" * (len(labs) + 1) + "|"]
        for b in labs:
            if any(matrix.get((b, a)) for a in labs):
                L.append(f"| {b} | " + " | ".join(str(matrix.get((b, a), 0)) for a in labs) + " |")
        L += ["", f"**Kararı değişen {len(changed)} soru:**", ""]
        for r, b in changed:
            L.append(f"- **{r['id']}** {b} → **{r['verdict']}**: {r.get('reason', '')}")
        L.append("")
    if human and human["n"]:
        L += ["## Human evaluation (insan etiketleriyle uyum)", "",
              f"İnsan etiketi olan {human['n']} cevapta hakem correctness'te **{human['correctness_agree']}/{human['n']}**"
              + (f", relevance'ta **{human['relevance_agree']}/{human['relevance_n']}**" if human["relevance_n"] else "")
              + " kez insanla aynı karar verdi. Etiketler: `human_labels.jsonl`.", "",
              "| Soru | İnsan | Hakem | Relevance (insan / hakem) | Not |", "|---|---|---|---|---|"]
        for it in human["items"]:
            mark = "" if it["correctness_agree"] else " ❌"
            rmark = "" if it["relevance_agree"] in (True, None) else " ❌"
            L.append(f"| {it['id']} | {it['human']} | {it['judge']}{mark} | {it['human_relevance']} / "
                     f"{it['judge_relevance'] or '–'}{rmark} | {it['note']} |")
        L.append("")
    if second and second["n"]:
        labs = ["correct", "partial", "incorrect"]
        L += [f"## İkinci hakem ({second['reviewer']})", "",
              f"Reddedilmeyen {second['n']} cevabın hepsi ikinci bir model tarafından aynı kurallarla (prompt v2'nin "
              "tanımları) tek tek okunarak etiketlendi. Hakemle correctness'te "
              f"**{second['correctness_agree']}/{second['n']}** ({_fmt(second['correctness_agreement'])}), relevance'ta "
              f"**{second['relevance_agree']}/{second['relevance_n']}** uyum. Etiketler: `claude_labels.jsonl`."]
        vh = second.get("vs_human")
        if vh and vh["n"]:
            L.append(f"İkinci hakem insan etiketleriyle correctness'te **{vh['correctness_agree']}/{vh['n']}**, "
                     f"relevance'ta **{vh['relevance_agree']}/{vh['relevance_n']}** uyumlu.")
        L += ["", "Satır: hakem, sütun: ikinci hakem.", "", "| | " + " | ".join(labs) + " |", "|---" * 4 + "|"]
        for b in labs:
            L.append(f"| {b} | " + " | ".join(str(second["matrix"].get((b, a), 0)) for a in labs) + " |")
        L += ["", "| Soru | Hakem | İkinci hakem | Relevance (hakem / ikinci) | Not |", "|---|---|---|---|---|"]
        for it in second["items"]:
            if it["correctness_agree"] and it["relevance_agree"] in (True, None):
                continue
            mark = "" if it["correctness_agree"] else " ❌"
            rmark = "" if it["relevance_agree"] in (True, None) else " ❌"
            L.append(f"| {it['id']} | {it['judge']} | {it['human']}{mark} | {it['judge_relevance'] or '–'} / "
                     f"{it['human_relevance']}{rmark} | {it['note']} |")
        L.append("")
    L += ["## Incorrect ve partial cevaplar", ""]
    for r in rows:
        if r["verdict"] in ("incorrect", "partial", "error"):
            L += [f"### {r['id']} ({r['verdict']}, relevance {r.get('relevance')})", "", f"**Soru:** {r['question']}  ",
                  f"**Beklenen:** {r.get('answer_hint')}  ",
                  *( [f"**Ana hüküm:** beklenen: {r['expected_ruling']} / cevap: {r.get('answer_ruling', '')}  "]
                     if r.get("expected_ruling") else []),
                  f"**Hakem:** {r.get('reason', '')}", "",
                  "> " + r["answer"].replace("\n", "\n> "), ""]
    L += ["## Desteklenmeyen atıflar", ""]
    for r in rows:
        for c in r["claims"]:
            if c["cites"] and not c["supported"]:
                L.append(f"- **{r['id']}** {', '.join(f'[K{n}]' for n in c['cites'])}: {c['text']}")
    sample = hand_check_sample(rows, set(exclude))
    L += ["", f"## Elle kontrol (human evaluation, {len(sample)} karar)", "",
          "Katmanlı örnek: incorrect, partial ve correct kararlardan sırayla (seed 7); önceki elle kontroldeki "
          f"sorular hariç ({len(exclude)} soru). Her satırda correctness ve relevance kararına katılıp katılmadığını "
          "işaretle: `[x]` katılıyorum, `[ ]` katılmıyorum (doğru etiketi ve nedenini yaz).", ""]
    for r in sample:
        L += [f"- [ ] **{r['id']}** hakem: **{r['verdict']}**, relevance **{r.get('relevance')}**, "
              f"faithfulness {_fmt(r['faithfulness'])}, citation precision {_fmt(r['citation_precision'])}. "
              f"Soru: {r['question']} / Beklenen: {r.get('answer_hint')}",
              *( [f"  - Ana hüküm: beklenen: {r['expected_ruling']} / cevap: {r.get('answer_ruling', '')}"]
                 if r.get("expected_ruling") else []),
              f"  - Cevap: {r['answer'][:600].replace(chr(10), ' ')}", f"  - Hakem gerekçesi: {r.get('reason', '')}"]
    return "\n".join(L) + "\n"


def main() -> None:
    from app.retrieval import RETRIEVERS

    ap = argparse.ArgumentParser()
    ap.add_argument("--answers", required=True, help="results/ altındaki cevap çalıştırması, ör. answers_v2")
    ap.add_argument("--only", default=None, help="virgülle soru id'leri (hızlı deneme; dosyalar yazılmaz)")
    ap.add_argument("--prompt", default=settings.judge_prompt, help="hakem prompt sürümü (prompts/judge/vN.yaml)")
    ap.add_argument("--report-only", action="store_true",
                    help="hakemi çalıştırmadan kayıtlı judge dosyasından metrik ve raporu yeniden üret (ör. insan etiketi eklenince)")
    a = ap.parse_args()
    if a.report_only:
        write_outputs(RESULTS / a.answers, a.prompt)
        return

    run = RESULTS / a.answers
    meta_in = json.loads((run / "metrics.json").read_text(encoding="utf-8"))["meta"]
    rows_in = [json.loads(l) for l in (run / "answers.jsonl").read_text(encoding="utf-8").splitlines() if l.strip()]
    if a.only:
        rows_in = [r for r in rows_in if r["id"] in set(a.only.split(","))]
    item = load_prompt(meta_in["prompt"]).get("context_item", DEFAULT_CONTEXT_ITEM)
    retrieve = RETRIEVERS[meta_in["retriever"]]

    def retrieve_retry(q: str, tries: int = 4):
        # Qdrant ara sıra zaman aşımı veriyor (hakem modeli belleği zorlarken); sonuçlar sonda yazıldığı
        # için tek bir hata 80 dakikalık çalıştırmayı boşa çıkarmasın.
        for k in range(tries):
            try:
                return retrieve(q, SEARCH_DEPTH, meta_in["collection"])
            except Exception as e:  # noqa: BLE001
                if k == tries - 1:
                    raise
                print(f"  arama hatası ({type(e).__name__}), {10 * (k + 1)} sn sonra tekrar", flush=True)
                time.sleep(10 * (k + 1))

    t0, rows, mismatch = time.time(), [], []
    for i, r in enumerate(rows_in, 1):
        sources = build_sources(retrieve_retry(r["question"]))
        if [(s.source, s.madde) for s in sources] != [(s["source"], s["madde"]) for s in r["sources"]]:
            mismatch.append(r["id"])
        v = None if r["refused"] else judge(r["question"], r["answer"], format_context(sources, item),
                                            len(sources), r.get("answer_hint"), version=a.prompt)
        out = {k: r[k] for k in ("id", "category", "origin", "question", "answer_hint", "answer", "expected")}
        out.update(judged_row(r, v))
        rows.append(out)
        print(f"[{i}/{len(rows_in)}] {r['id']} {out['verdict']} rel={out['relevance']} faith={_fmt(out['faithfulness'])} "
              f"cit={_fmt(out['citation_precision'])}", flush=True)

    by_cat, by_origin = summarize(rows, "category"), summarize(rows, "origin")
    meta = {"answers": a.answers, "date": date.today().isoformat(), "judge_model": settings.judge_model,
            "judge_prompt": a.prompt, "answer_model": meta_in["model"], "answer_prompt": meta_in["prompt"],
            "retriever": meta_in["retriever"], "n": len(rows), "golden_hash": meta_in["golden_hash"],
            "context_mismatch": mismatch, "seconds": round(time.time() - t0, 1)}
    t = by_cat["TOPLAM"]
    print(f"{a.answers}: answer correctness {_fmt(t['answer_correctness'])} (answered {_fmt(t['answer_correctness_answered'])}), "
          f"relevance {_fmt(t['answer_relevance'])}, faithfulness {_fmt(t['faithfulness'])}, "
          f"citation precision {_fmt(t['citation_precision'])}")
    if a.only:
        return
    jl = files(a.prompt)[0]
    with open(run / jl, "w", encoding="utf-8") as f:
        for r in rows:
            f.write(json.dumps(r, ensure_ascii=False) + "\n")
    write_outputs(run, a.prompt, meta)


def _read_jsonl(p: Path) -> list[dict]:
    return [json.loads(l) for l in p.read_text(encoding="utf-8").splitlines() if l.strip()]


def write_outputs(run: Path, version: str, meta: dict | None = None) -> None:
    """judge{sfx}.jsonl'den metrikleri ve raporu yazar: önceki sürümle karşılaştırma ve insan etiketleri varsa uyum."""
    jl, jm, jr = files(version)
    rows = [normalize_row(r) for r in _read_jsonl(run / jl)]
    if meta is None:
        meta = json.loads((run / jm).read_text(encoding="utf-8"))["meta"]
    by_cat, by_origin = summarize(rows, "category"), summarize(rows, "origin")
    prev, exclude = None, set()
    if version != "v1" and (run / "judge.jsonl").exists():
        prev = _read_jsonl(run / "judge.jsonl")
        exclude = {r["id"] for r in hand_check_sample_v1(prev)}
    human = None
    if (run / "human_labels.jsonl").exists():
        human = human_agreement(rows, _read_jsonl(run / "human_labels.jsonl"))
    second = None
    if (run / "claude_labels.jsonl").exists():
        hl = _read_jsonl(run / "human_labels.jsonl") if (run / "human_labels.jsonl").exists() else None
        second = second_judge(rows, _read_jsonl(run / "claude_labels.jsonl"), hl)
    split = None
    if (run / "answers.jsonl").exists():
        split = failure_split(rows, _read_jsonl(run / "answers.jsonl"))
    out = {"meta": meta, "summary": by_cat, "by_origin": by_origin}
    if split:
        out["failure_split"] = split
    if human:
        out["human_agreement"] = {k: v for k, v in human.items() if k != "items"}
    if second:
        out["second_judge_agreement"] = {
            "reviewer": second["reviewer"], "n": second["n"], "correctness_agree": second["correctness_agree"],
            "correctness_agreement": second["correctness_agreement"], "relevance_n": second["relevance_n"],
            "relevance_agree": second["relevance_agree"], "relevance_agreement": second["relevance_agreement"],
            "matrix": {f"{a}->{b}": n for (a, b), n in second["matrix"].items()},
            "vs_human": {k: v for k, v in second["vs_human"].items() if k != "items"} if second["vs_human"] else None}
    (run / jm).write_text(json.dumps(out, ensure_ascii=False, indent=2), encoding="utf-8")
    (run / jr).write_text(report(meta, rows, by_cat, by_origin, prev, exclude, human, second, split),
                            encoding="utf-8")
    print(f"-> {run}/{jr}")


def hand_check_sample_v1(prev: list[dict]) -> list[dict]:
    """v1 raporundaki elle kontrol örneği (seed 42, reddedilmeyenlerden 10 rastgele), yeni örnekten çıkarmak için."""
    pool = [r for r in prev if normalize_row(r)["verdict"] != "refused"]
    return random.Random(42).sample(pool, min(HAND_CHECK, len(pool)))


if __name__ == "__main__":
    main()
