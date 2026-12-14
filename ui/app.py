"""Mevzuat Asistanı arayüzü.

  uv run --group ui streamlit run ui/app.py
  (reranker'lı arama/eval için: uv run --group ui --group rerank streamlit run ui/app.py)

Sekmeler: Agent, Soru sor, Arama, Eval sonuçları, Karşılaştırma, Soru seti.
Veriyi results/ ve eval/ altındaki dosyalardan okur; yeni mantık içermez, scripts/ ile aynı
fonksiyonları kullanır.

Demo modu (Streamlit Community Cloud): parça dosyaları (data/chunks*.jsonl, git'te yok) bulunmazsa
ya da DEMO_MODE=1 ise canlı sekmeler (Agent, Soru sor, Arama) yalnızca kurulum notu gösterir;
kayıtlı sonuçları okuyan sekmeler (Karşılaştırma, Eval sonuçları, Soru seti) öne alınır.

Arayüz dili EN/TR (başlığın yanındaki seçici). Yalnızca arayüz metni çevrilir; sorular, cevaplar,
madde metinleri ve veri kimlikleri (kategori, köken, çalıştırma adı) olduğu gibi kalır.
"""
from __future__ import annotations

import json
import os
import re
import subprocess
import sys
import time
from pathlib import Path

import pandas as pd
import streamlit as st

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))  # Streamlit sadece ui/ klasörünü yola ekler; scripts ve app import edilebilsin
os.chdir(ROOT)                 # .env ve data/ yolları göreli, nereden başlatılırsa başlatılsın çalışsın
RESULTS = ROOT / "results"
GOLDEN = ROOT / "eval" / "golden.jsonl"
REPO_URL = "https://github.com/CemTitor/turkish-legal-rag-eval"
# Barındırılan demoda Ollama/Qdrant yok; parça dosyaları da yalnızca yerel indekslemeden sonra var
DEMO = os.environ.get("DEMO_MODE") == "1" or not any((ROOT / "data").glob("chunks*.jsonl"))


# ---------- dil ----------

def lang() -> str:
    return st.session_state.get("lang") or "EN"  # segmented_control seçimi kaldırılırsa None döner


def t(tr: str, en: str) -> str:
    """Arayüz metni: seçili dile göre Türkçe ya da İngilizce."""
    return en if lang() == "EN" else tr


st.set_page_config(page_title=t("Mevzuat Asistanı", "Turkish Legal RAG"), page_icon="⚖️", layout="wide")

# Veri değerleri (config ve scripts/difficulty.py Türkçe döner) → İngilizce görünen ad
CHUNK_EN = {"madde": "structural", "sabit": "fixed-size", "anlamsal": "semantic", "bilinmiyor": "unknown"}
CLASS_EN = {
    "zor": ("hard", "Most methods miss it in the top 5"),
    "karışık": ("mixed", "Depends on the method, no clear pattern"),
    "kelime gerekir": ("needs keywords", "Only keyword (BM25) methods find it reliably"),
    "anlam gerekir": ("needs meaning", "Semantic (dense) methods find it, keyword methods miss it"),
    "sıralama zor": ("hard to rank", "All find it in the top 5 but rarely at rank 1"),
    "kolay": ("easy", "Every method finds it, mostly at rank 1"),
    "cevapsız": ("unanswerable", "The answer is not in the law; excluded from retrieval metrics"),
}


def chunk_name(c: str) -> str:
    return t(c, CHUNK_EN.get(c, c))


def class_name(c: str) -> str:
    return t(c, CLASS_EN.get(c, (c, ""))[0])


def class_desc(c: str, desc_tr: str) -> str:
    return t(desc_tr, CLASS_EN.get(c, ("", desc_tr))[1])


def issue_text(msg: str) -> str:
    """app/citations.py ve app/answer.py doğrulama mesajları Türkçe üretilir; İngilizcede çevrilir."""
    if lang() == "TR":
        return msg
    rules = [
        (r"^Bağlamda olmayan atıf: (.*)$", r"Citation not in context: \1"),
        (r"^Cevapta hiç \[n\] atfı yok$", "The answer has no [n] citation"),
        (r"^Cevap Madde (\d+)'den söz ediyor ama \[(\d+)\] atfı yok$",
         r"The answer mentions Article \1 but has no [\2] citation"),
        (r"^Bağlamda olmayan maddeden söz ediliyor: (.*)$", r"Mentions an article not in context: \1"),
        (r"^Cevap atıflı bilgi verirken.*$",
         "The answer gives cited information but also says no answer was found (partial, self-contradicting). "
         "Check the cited parts against the source."),
        (r"^Hakem: (.*) şu iddiayı desteklemiyor: (.*)$", r"Judge: \1 does not support this claim: \2"),
    ]
    for pat, rep in rules:
        if re.match(pat, msg, re.DOTALL):
            return re.sub(pat, rep, msg, flags=re.DOTALL)
    return msg


# ---------- veri yükleme ----------

def read_jsonl(path: Path) -> list[dict]:
    if not path.exists():
        return []
    return [json.loads(l) for l in path.read_text(encoding="utf-8").splitlines() if l.strip()]


def list_runs() -> list[str]:
    """Yalnızca arama (retrieval) çalıştırmaları. Cevap eval'leri (scripts/run_answers.py) farklı
    metrik taşır (recall yok) ve per_question.jsonl yerine answers.jsonl yazar; burada atlanır."""
    return sorted(p.parent.name for p in RESULTS.glob("*/metrics.json")
                  if (p.parent / "per_question.jsonl").exists())


@st.cache_data
def load_run(name: str, mtime: float) -> tuple[dict, list[dict]]:  # mtime: dosya değişince cache düşsün
    d = RESULTS / name
    return json.loads((d / "metrics.json").read_text(encoding="utf-8")), read_jsonl(d / "per_question.jsonl")


def run_mtime(name: str) -> float:
    return (RESULTS / name / "metrics.json").stat().st_mtime


@st.cache_data
def load_chunk_texts() -> dict[tuple[str, str], str]:
    """(kaynak, madde) -> madde metni. Parçalar birleştirilir."""
    out: dict[tuple[str, str], list[tuple[int, str]]] = {}
    from app.config import chunks_path_for, settings
    path = ROOT / chunks_path_for(settings.collection)
    if not path.exists():  # demo modu: madde metni yok, yalnızca sıralar gösterilir
        return {}
    for c in read_jsonl(path):
        out.setdefault((c["source"], c["madde"]), []).append((c.get("part", 0), c["text"]))
    return {k: "\n".join(t for _, t in sorted(v)) for k, v in out.items()}


def short(source: str, madde: str) -> str:
    return f"{source.split('_')[0]} {madde}"


# ---------- hangi sekme hangi parçayı kullanıyor ----------

# Sistem parçaları (sabit sıra). Her sekmenin başında kullanılanlar renkli, kullanılmayanlar gri ve üstü çizili.
PARTS = {  # anahtar -> ((tr, en), renk, simge)
    "arama": (("Arama", "Search"), "blue", ":material/search:"),          # Qdrant/BM25 (app/retrieval.py)
    "llm": (("LLM", "LLM"), "violet", ":material/psychology:"),           # Qwen cevap üretimi (Ollama)
    "arac": (("Araç çağrısı (MCP, tool calling)", "Tool calling (MCP)"), "orange", ":material/build:"),
    "sql": (("SQL", "SQL"), "green", ":material/database:"),              # SQLite istatistik (app/db.py)
}

# RAG aşamaları (akış sırası). Parçalama ve madde embedding'i indekslemede (scripts/ingest.py) bir kez yapılır.
STAGES = {
    "chunk": ("Parçalama (chunking)", "Chunking"),
    "embed": ("Embedding", "Embedding"),
    "retrieve": ("Arama (retrieval)", "Retrieval"),
    "generate": ("Üretim (generation)", "Generation"),
    "eval": ("Değerlendirme (evaluation)", "Evaluation"),
}
# Sekme kimlikleri sabit; görünen adları TAB_NAMES'te
TAB_NAMES = {
    "agent": ("Agent", "Agent"),
    "ask": ("Soru sor", "Ask"),
    "search": ("Arama", "Search"),
    "results": ("Eval sonuçları", "Eval results"),
    "compare": ("Karşılaştırma", "Comparison"),
    "golden": ("Soru seti", "Question set"),
}
TAB_STAGES = {
    "agent": ("embed", "retrieve", "generate"),
    "ask": ("embed", "retrieve", "generate"),
    "search": ("embed", "retrieve"),
    "results": ("retrieve", "eval"),
    "compare": ("eval",),
    "golden": ("eval",),
}
TAB_PARTS = {
    "agent": ("arama", "llm", "arac", "sql"),
    "ask": ("arama", "llm"),
    "search": ("arama",),
    "results": ("arama",),
    "compare": (),
    "golden": (),
}


def tab_name(tab: str) -> str:
    return t(*TAB_NAMES[tab])


def _uses(tab: str, note: str = "") -> None:
    stages = TAB_STAGES[tab]
    flow = " → ".join(f":green-badge[{t(*label)}]" if key in stages else f":gray-badge[{t(*label)}]"
                      for key, label in STAGES.items())
    used = TAB_PARTS[tab]
    badges = [f":{color}-badge[{icon} {t(*label)}]" if key in used else f":gray-badge[~~{t(*label)}~~]"
              for key, (label, color, icon) in PARTS.items()]
    st.markdown(t("RAG aşaması: ", "RAG stage: ") + flow + "  \n" + t("Kullanılan: ", "Uses: ") + " ".join(badges)
                + (f"  \n:small[{note}]" if note else ""))


def _collections() -> list[str]:
    """Parça dosyası olan koleksiyonlar (indekslenmiş sayılır); varsayılan en başta."""
    from app.config import COLLECTION_CHUNKING, chunks_path_for, settings
    found = [c for c in COLLECTION_CHUNKING if (ROOT / chunks_path_for(c)).exists()]
    return sorted(set(found) | {settings.collection}, key=lambda c: c != settings.collection)


def _collection_label(c: str) -> str:
    from app.config import chunking_for, settings
    from app.embed import embed_label
    return (f"{chunk_name(chunking_for(c))} · {embed_label(c).split(' (')[0]}"
            + (t(" (varsayılan)", " (default)") if c == settings.collection else ""))


def _config_line(collection: str, method: str, extra: str = "") -> None:
    """Cevabın/sonucun hangi ayarla üretildiği: parçalama, embedding, vektör DB, arama yöntemi."""
    from app.config import chunking_for
    from app.embed import embed_label
    emb = t("kullanılmadı (BM25)", "not used (BM25)") if method == "bm25" else embed_label(collection)
    st.caption(t(f"Parçalama (chunking): **{chunk_name(chunking_for(collection))}** · Embedding: **{emb}** · "
                 f"Vektör DB: **Qdrant**, koleksiyon `{collection}` · Arama (retrieval): **{method}**",
                 f"Chunking: **{chunk_name(chunking_for(collection))}** · Embedding: **{emb}** · "
                 f"Vector DB: **Qdrant**, collection `{collection}` · Retrieval: **{method}**") + extra)


# ---------- soru seti yardımcıları (Soru sor + Arama) ----------

def _eval_questions() -> list[dict]:
    """Golden set: hazır senaryo listesi ve beklenen madde bilgisi için."""
    return read_jsonl(GOLDEN)


def _pick_question(key: str) -> str:
    qs = _eval_questions()
    own = t("(kendi sorunu yaz)", "(write your own question)")
    options = [own] + [f"{g['id']} · {g['category']} · {g['question']}" for g in qs]
    pick = st.selectbox(t("Hazır senaryo (soru setinden)", "Example (from the question set)"), options, key=key)
    return "" if pick == own else pick.split(" · ", 2)[2]


def _expected(question: str) -> tuple[dict | None, set[tuple[str, str]]]:
    """Soru setteyse: kaydı ve beklenen (kaynak, madde) kümesi. Bilgi kutusunu da çizer."""
    g = next((x for x in _eval_questions() if x["question"] == question.strip()), None)
    if g is None:
        return None, set()
    exp = (", ".join(short(e["source"], e["madde"]) for e in g["expected"])
           or t("yok (cevapsız soru: ret beklenir)", "none (unanswerable: refusal expected)"))
    st.info(t(f"Soru setinde **{g['id']}** ({g['category']}) · beklenen: {exp}",
              f"In the question set: **{g['id']}** ({g['category']}) · expected: {exp}"))
    return g, {(e["source"], e["madde"]) for e in g["expected"]}


# ---------- sekme: soru sor (cevap üretimi) ----------

COMPARE = ("dense", "hybrid")  # karşılaştırma modunda yan yana çalışan iki yöntem


def _show_answer(r, exp_keys: set[tuple[str, str]], collection: str) -> None:
    (st.warning if r.refused else st.success)(
        t("Model cevap vermeyi reddetti.", "The model refused to answer.") if r.refused else t("Cevap", "Answer"))
    st.markdown(r.answer)
    issues = r.issues()
    for level, msg in issues:
        label = t("Hata", "Error") if level == "hata" else t("Uyarı", "Warning")
        (st.error if level == "hata" else st.warning)(f"{label}: {issue_text(msg)}")
    if not issues:
        st.caption(t("Doğrulama: temiz (`app/citations.py`)", "Verification: clean (`app/citations.py`)"))
    _config_line(collection, r.retriever)
    st.caption(t(f"LLM: **{r.model}** · prompt `{r.prompt_version}` · "
                 f"arama {r.seconds['retrieve']} sn · üretim {r.seconds['generate']} sn",
                 f"LLM: **{r.model}** · prompt `{r.prompt_version}` · "
                 f"retrieval {r.seconds['retrieve']} s · generation {r.seconds['generate']} s"))
    if exp_keys:
        found = sum((s.source, s.madde) in exp_keys for s in r.sources)
        st.caption(t(f"Beklenen maddelerden {found} / {len(exp_keys)} bağlamda",
                     f"{found} / {len(exp_keys)} expected articles in context"))
    st.markdown(t("**Modele verilen bağlam** (✅ = cevapta atıf yapıldı)",
                  "**Context given to the model** (✅ = cited in the answer)"))
    for s in r.sources:
        tags = (("✅ " if s.n in r.cited else "▫️ ")
                + (t(" · 🎯 beklenen", " · 🎯 expected") if (s.source, s.madde) in exp_keys else ""))
        with st.expander(f"[{s.n}] {short(s.source, s.madde)}  {tags}"):
            st.text(s.text)


def tab_ask() -> None:
    st.subheader(tab_name("ask"))
    _uses("ask", t("Sabit akış: her soruda önce arama, sonra LLM. Model araç seçmez.",
                   "Fixed pipeline: retrieval first, then the LLM. The model does not choose tools."))
    st.caption(t("Arama → ilk 5 madde → Qwen → [n] kaynaklı cevap (`app/answer.py`). Üretim soru başına ~8-20 sn.",
                 "Retrieval → top 5 articles → Qwen → answer with [n] citations (`app/answer.py`). "
                 "Generation takes ~8-20 s per question."))
    default = _pick_question("ask_pick")
    compare = st.toggle(t("Dense ve hibrit yan yana", "Dense and hybrid side by side"), key="ask_compare",
                        help=t("Aynı soru iki arama yöntemiyle cevaplanır; süre iki katına çıkar.",
                               "The same question is answered with two retrieval methods; takes twice as long."))
    with st.form("ask"):
        q = st.text_area(t("Soru", "Question"), value=default, height=80,
                         placeholder="Memurun yıllık izni kaç gündür?")
        c1, c2, c0 = st.columns(3)
        method = c1.selectbox(t("Arama yöntemi", "Retrieval method"), _retrievers(), disabled=compare,
                              help=t("Karşılaştırma açıkken: ", "When side by side is on: ") + " / ".join(COMPARE))
        collection = c0.selectbox(t("Parçalama · embedding", "Chunking · embedding"), _collections(),
                                  format_func=_collection_label,
                                  help=t("Qdrant koleksiyonu. Bilge için torch ve Hugging Face girişi gerekir.",
                                         "Qdrant collection. Bilge needs torch and a Hugging Face login."))
        prompts = sorted(p.stem for p in (ROOT / "prompts" / "answer").glob("*.yaml"))
        from app.config import settings
        version = c2.selectbox(t("Prompt (cevap talimatı)", "Prompt (answer instructions)"), prompts,
                               index=prompts.index(settings.prompt_version)
                               if settings.prompt_version in prompts else 0)
        go = st.form_submit_button(t("Sor", "Ask"), type="primary")
    if go and q.strip():
        try:
            from app.answer import ask
            methods = COMPARE if compare else (method,)
            with st.spinner(t("Aranıyor ve cevap üretiliyor...", "Retrieving and generating...")):
                st.session_state["last_answers"] = [ask(q.strip(), m, version, collection) for m in methods]
                st.session_state["last_collection"] = collection
        except Exception as e:
            st.error(t(f"Cevap üretilemedi: {e}\n\nQdrant ve Ollama çalışıyor mu? "
                       "(`docker compose up -d`, `ollama serve`)",
                       f"Could not generate an answer: {e}\n\nAre Qdrant and Ollama running? "
                       "(`docker compose up -d`, `ollama serve`)"))
            return
    answers = st.session_state.get("last_answers")
    if not answers:
        return

    _, exp_keys = _expected(answers[0].question)
    from app.config import settings
    coll = st.session_state.get("last_collection", settings.collection)
    if len(answers) == 1:
        _show_answer(answers[0], exp_keys, coll)
        return
    for col, r in zip(st.columns(len(answers)), answers):
        with col:
            st.markdown(f"#### `{r.retriever}`")
            _show_answer(r, exp_keys, coll)


# ---------- sekme: agent (MCP + araç kullanımı) ----------

AGENT_SET = ROOT / "eval" / "agent.jsonl"
MCP_DIR = ROOT / "mcp"
TOOL_ICONS = {"query_db": ":material/database:", "get_madde": ":material/article:",
              "search_mevzuat": ":material/search:"}


def _agent_events(question: str):
    """TS agent'ını (mcp/scripts/agent.ts --json) alt süreç olarak çalıştırır, satır satır olay döner.
    Agent mantığı TS tarafında kalır; arayüz yalnızca olayları gösterir (terminalle aynı davranış)."""
    p = subprocess.Popen(["node", "scripts/agent.ts", "--json", question], cwd=MCP_DIR,
                         stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True)
    assert p.stdout is not None
    for line in p.stdout:
        if line.strip():
            yield json.loads(line)
    if p.wait() != 0 and p.stderr is not None:
        err = p.stderr.read().strip()
        if err:
            yield {"type": "error", "message": err[-1500:]}


def _show_step(s: dict, state: str = "complete") -> None:
    label = (f"{s['tool']}  ·  {t('hata', 'error') if s['isError'] else t('tamam', 'ok')}"
             + (t("  ·  argüman onarıldı", "  ·  arguments repaired") if s.get("repaired") else ""))
    with st.status(label, type="step", state="error" if s["isError"] else state):
        st.code(s["args"].get("sql") or json.dumps(s["args"], ensure_ascii=False),
                language="sql" if "sql" in s["args"] else "json")
        st.text(s["result"])


def tab_agent() -> None:
    st.subheader(tab_name("agent"))
    _uses("agent", t("Model hangi aracı kullanacağına kendisi karar verir; arama ve SQL birer araç.",
                     "The model decides which tool to use; search and SQL are both tools."))
    st.caption(t("Qwen araçları kendisi seçer: `query_db` (SQL istatistik), `get_madde` (madde metni), "
                 "`search_mevzuat` (anlamsal arama). Araçlar MCP sunucusundan (`mcp/src/server.ts`) gelir, "
                 "o da bu API'yi çağırır. Gerekenler: `uv run uvicorn app.api:app --port 8000`, Ollama, Node.",
                 "Qwen picks the tools itself: `query_db` (SQL statistics), `get_madde` (article text), "
                 "`search_mevzuat` (semantic search). The tools come from the MCP server (`mcp/src/server.ts`), "
                 "which calls this API. Requires: `uv run uvicorn app.api:app --port 8000`, Ollama, Node."))
    examples = read_jsonl(AGENT_SET)
    own = t("(kendi sorunu yaz)", "(write your own question)")
    options = [own] + [f"{e['id']} · {e['question']}" for e in examples]
    pick = st.selectbox(t("Hazır soru (agent eval setinden)", "Example (from the agent eval set)"), options,
                        key="agent_pick")
    default = "" if pick == own else pick.split(" · ", 1)[1]
    with st.form("agent"):
        q = st.text_area(t("Soru", "Question"), value=default, height=80,
                         placeholder="657 sayılı kanunda kaç madde var ve 104. madde ne diyor?")
        go = st.form_submit_button(t("Çalıştır", "Run"), type="primary")

    if go and q.strip():
        result, steps = None, []
        with st.chat_message("assistant", avatar=":material/smart_toy:"):
            with st.status(t(":shimmer[Araçlar çalışıyor]", ":shimmer[Running tools]"), type="compact",
                           expanded=True) as box:
                try:
                    for ev in _agent_events(q.strip()):
                        if ev["type"] == "step":
                            steps.append(ev)
                            _show_step(ev)
                        elif ev["type"] == "result":
                            result = ev
                        else:
                            st.error(ev.get("message", t("bilinmeyen hata", "unknown error")))
                except FileNotFoundError:
                    st.error(t("`node` bulunamadı. Node 22+ kurulu ve PATH'te olmalı.",
                               "`node` not found. Node 22+ must be installed and on PATH."))
                box.update(label=t(f"{len(steps)} araç çağrısı", f"{len(steps)} tool calls"),
                           state="complete" if result else "error", expanded=False)
        st.session_state["agent_last"] = {"question": q.strip(), "result": result, "steps": steps}
        if result is None:
            st.error(t("Agent sonuç üretmedi. API (8000) ve Ollama çalışıyor mu? `curl localhost:8000/health`",
                       "The agent returned no result. Are the API (8000) and Ollama running? "
                       "`curl localhost:8000/health`"))
            return

    last = st.session_state.get("agent_last")
    if not last or not last["result"]:
        return
    r = last["result"]
    if not go:  # önceki çalıştırma: adımları yeniden göster
        with st.chat_message("assistant", avatar=":material/smart_toy:"):
            with st.status(t(f"{len(r['steps'])} araç çağrısı", f"{len(r['steps'])} tool calls"),
                           type="compact", state="complete"):
                for s in r["steps"]:
                    _show_step(s)
    (st.warning if r["stoppedBy"] == "max_steps" else st.success)(
        t("Adım sınırına ulaşıldı.", "Step limit reached.") if r["stoppedBy"] == "max_steps" else t("Cevap", "Answer"))
    st.markdown(r["answer"])
    st.caption(t(f"`{r['model']}` · prompt `{r['prompt']}` · {len(r['steps'])} araç · {r['modelCalls']} model çağrısı · "
                 f"{r['seconds']} sn · bitiş: {r['stoppedBy']}",
                 f"`{r['model']}` · prompt `{r['prompt']}` · {len(r['steps'])} tools · {r['modelCalls']} model calls · "
                 f"{r['seconds']} s · stopped by: {r['stoppedBy']}"))
    ex = next((e for e in examples if e["question"] == last["question"]), None)
    if ex:
        used = [s["tool"] for s in r["steps"]]  # agent_eval.ts ile aynı kural
        tools_ok = any(all(tool in used for tool in combo) for combo in ex["tools_any_of"])
        facts = [(f, bool(re.search(f, r["answer"], re.IGNORECASE))) for f in ex["facts"]]
        st.info(t(f"Eval setinde **{ex['id']}** · beklenen araçlar: ", f"In the eval set: **{ex['id']}** · expected tools: ")
                + t(" veya ", " or ").join("+".join(c) for c in ex["tools_any_of"])
                + f" → {'✅' if tools_ok else '❌'} · " + t("beklenen bilgiler: ", "expected facts: ")
                + ", ".join(f"`{f}` {'✅' if ok else '❌'}" for f, ok in facts))


# ---------- sekme: arama ----------

def tab_search() -> None:
    st.subheader(tab_name("search"))
    _uses("search", t("LLM yok: yalnızca bulunan maddeler.", "No LLM: only the retrieved articles."))
    default = _pick_question("search_pick")
    c1, c2, c4, c3 = st.columns([5, 2, 2, 1])
    q = c1.text_input(t("Soru", "Question"), value=default, placeholder="Memur greve katılabilir mi?")
    collection = c4.selectbox(t("Parçalama · embedding", "Chunking · embedding"), _collections(),
                              format_func=_collection_label, key="search_collection")
    method = c2.selectbox(t("Yöntem", "Method"), _retrievers(),
                          help=t("dense: varsayılan · *_rerank: torch gerekir, ilk açılışta model yüklenir "
                                 "(~10 sn), sonra soru başına ~2 sn",
                                 "dense: default · *_rerank: needs torch, loads the model on first use "
                                 "(~10 s), then ~2 s per question"))
    k = c3.number_input("k", 1, 20, 5)
    if not q:
        return
    try:
        from app.retrieval import RETRIEVERS
        t0 = time.time()
        with st.spinner(t("Aranıyor...", "Searching...")):
            if method == "dense":  # dense'te benzerlik skorunu da göster
                from scripts.search import dense_search
                hits = [(h.payload, h.score) for h in dense_search(q, int(k), collection)]
            else:
                hits = [(p, None) for p in RETRIEVERS[method](q, int(k), collection)]
        _config_line(collection, method, f" · {time.time() - t0:.1f} {t('sn', 's')}")
    except Exception as e:  # Qdrant/Ollama kapalıysa veya torch yoksa arayüz çökmesin
        st.error(t(f"Arama başarısız: {e}\n\nQdrant ve Ollama çalışıyor mu? (`docker compose up -d`) "
                   "Reranker için arayüzü `--group rerank` ile başlat.",
                   f"Search failed: {e}\n\nAre Qdrant and Ollama running? (`docker compose up -d`) "
                   "For the reranker, start the UI with `--group rerank`."))
        return

    _, exp_keys = _expected(q)
    if exp_keys:
        ranks = {key: next((i for i, (p, _) in enumerate(hits, 1) if (p["source"], p["madde"]) == key), None)
                 for key in exp_keys}
        st.caption(t("Beklenen maddelerin sırası: ", "Rank of expected articles: ") + " · ".join(
            f"{short(*key)} → {r if r else t(f'ilk {int(k)} içinde yok', f'not in top {int(k)}')}"
            for key, r in sorted(ranks.items())))
    for i, (p, score) in enumerate(hits, 1):
        tag = t("  ·  🎯 beklenen", "  ·  🎯 expected") if (p["source"], p["madde"]) in exp_keys else ""
        label = (f"{i}. {short(p['source'], p['madde'])}"
                 + (f"  ·  {t('skor', 'score')} {score:.3f}" if score is not None else "") + tag)
        with st.expander(label, expanded=i <= 2):
            st.caption(f"{p['source']} · {t('parça', 'chunk')} {p.get('part', 0)}")
            st.text(p["text"])


# ---------- sekme: eval sonuçları ----------

def tab_results() -> None:
    st.subheader(tab_name("results"))
    _uses("results", t("Kayıtlı sonuçları okur; arama yalnızca yeni eval çalıştırınca.",
                       "Reads saved results; retrieval runs only when you start a new eval."))
    runs = list_runs()
    if not runs:
        st.info(t("Henüz sonuç yok. Aşağıdan bir eval çalıştır.", "No results yet. Run an eval below."))
    else:
        name = st.selectbox(t("Çalıştırma", "Run"), runs, index=len(runs) - 1)
        metrics, rows = load_run(name, run_mtime(name))
        meta, summary = metrics["meta"], metrics["summary"]
        ax = _axes(meta)
        st.caption(t(f"{meta['date']} · parçalama **{chunk_name(ax['chunking'])}** · embedding **{ax['embedding']}** · "
                     f"arama `{meta['retriever']}` · koleksiyon `{meta.get('collection', 'mevzuat')}` · "
                     f"{meta['n_questions']} soru · hash `{meta['golden_hash']}` · {meta['seconds']} s",
                     f"{meta['date']} · chunking **{chunk_name(ax['chunking'])}** · embedding **{ax['embedding']}** · "
                     f"retrieval `{meta['retriever']}` · collection `{meta.get('collection', 'mevzuat')}` · "
                     f"{meta['n_questions']} questions · hash `{meta['golden_hash']}` · {meta['seconds']} s"))

        tot = summary["TOPLAM"]
        m = st.columns(4)
        m[0].metric("Recall@1", f"{tot['recall@1']:.2f}")
        m[1].metric("Recall@5", f"{tot['recall@5']:.2f}")
        m[2].metric("Recall@10", f"{tot['recall@10']:.2f}")
        m[3].metric("MRR", f"{tot['mrr']:.2f}")

        st.markdown(t("**Kategori bazlı**", "**By category**"))
        order = [c for c in summary if c != "TOPLAM"] + ["TOPLAM"]  # TOPLAM her zaman en altta
        st.dataframe(pd.DataFrame(summary).T.loc[order].rename(index={"TOPLAM": t("TOPLAM", "TOTAL")}),
                     width="stretch")

        st.markdown(t("**Soru bazlı**", "**By question**"))
        df = pd.DataFrame(rows)
        f1, f2, f3 = st.columns(3)
        cats = f1.multiselect(t("Kategori", "Category"), sorted(df["category"].unique()))
        origins = f2.multiselect(t("Köken", "Source"), sorted(df["origin"].unique()))
        only_bad = f3.checkbox(t("Sadece 1. sırada olmayanlar", "Only those not at rank 1"), value=True)
        view = df
        if cats:
            view = view[view["category"].isin(cats)]
        if origins:
            view = view[view["origin"].isin(origins)]
        if only_bad:
            view = view[view.apply(lambda r: r["category"] != "cevapsiz" and
                                   (None in r["ranks"] or max(r["ranks"]) > len(r["expected"])), axis=1)]
        st.caption(t(f"{len(view)} / {len(df)} soru", f"{len(view)} / {len(df)} questions"))
        for _, r in view.iterrows():
            exp = ", ".join(short(e["source"], e["madde"]) for e in r["expected"])
            if r["category"] == "cevapsiz":
                label = f"⚪ {r['id']} · {r['question']}  ({t('cevapsız', 'unanswerable')})"
            else:
                ok = all(x == i + 1 for i, x in enumerate(sorted(x or 99 for x in r["ranks"])))
                label = f"{'🟢' if ok else '🔴'} {r['id']} · {r['question']}  → {t('sıra', 'rank')} {r['ranks']}"
            with st.expander(label):
                st.markdown(t(f"**Kategori:** {r['category']} · **Köken:** {r['origin']}  \n**Beklenen:** {exp}",
                              f"**Category:** {r['category']} · **Source:** {r['origin']}  \n**Expected:** {exp}"))
                if isinstance(r.get("top5"), list):
                    st.markdown(t("**İlk 5:** ", "**Top 5:** ")
                                + " → ".join(short(h["source"], h["madde"]) for h in r["top5"]))
                texts = load_chunk_texts()
                for e in r["expected"]:
                    body = texts.get((e["source"], e["madde"]))
                    if body:
                        with st.popover(t("Beklenen madde: ", "Expected article: ") + short(e["source"], e["madde"])):
                            st.text(body[:3000])

    if DEMO:  # yeni eval Qdrant ve Ollama ister
        return
    st.divider()
    st.markdown(t("**Yeni eval çalıştır**", "**Run a new eval**"))
    c1, c2, c3 = st.columns([3, 2, 1])
    new_name = c1.text_input(t("Ad", "Name"), placeholder="my_bm25")
    retr = c2.selectbox("Retriever", _retrievers())
    from app.config import settings  # Arama sekmesiyle aynı koleksiyon (.env: COLLECTION)
    st.caption(t("Koleksiyon: ", "Collection: ") + f"`{settings.collection}`")
    if c3.button(t("Çalıştır", "Run"), disabled=not new_name, width="stretch"):
        with st.spinner(t("Eval çalışıyor...", "Running eval...")):
            p = subprocess.run([sys.executable, "-m", "scripts.run_eval", "--name", new_name, "--retriever", retr,
                                "--collection", settings.collection],
                               cwd=ROOT, capture_output=True, text=True)
        (st.success if p.returncode == 0 else st.error)((p.stdout or p.stderr).strip())
        if p.returncode == 0:
            st.cache_data.clear()
            st.rerun()


def _retrievers() -> list[str]:
    try:
        from scripts.run_eval import RETRIEVERS
        return list(RETRIEVERS)
    except Exception:
        return ["dense"]


# ---------- sekme: karşılaştırma ----------

def _question_sets() -> dict[str, str]:
    """İçerik hash'i -> soru dosyası adı (eval/*.jsonl). Çalıştırmalar meta'daki hash ile eşlenir:
    dosya adı değişse de içerik aynıysa aynı set sayılır."""
    import hashlib  # run_eval.py ile aynı: sha256'nın ilk 10 hanesi
    return {hashlib.sha256(p.read_bytes()).hexdigest()[:10]: p.name for p in sorted((ROOT / "eval").glob("*.jsonl"))}


METRICS = {"R@1": "recall@1", "R@5": "recall@5", "R@10": "recall@10", "MRR": "mrr"}
METHOD_ORDER = ["dense", "bm25", "hybrid", "dense_rerank", "hybrid_rerank"]
DEFAULT_CHUNKING, DEFAULT_EMBED = "madde", "bge-m3"
COLS = {"run": ("Çalıştırma", "Run"), "chunking": ("Parçalama", "Chunking"), "embedding": ("Embedding", "Embedding"),
        "method": ("Yöntem", "Method"), "n": ("Soru", "Questions")}


def col(key: str) -> str:
    return t(*COLS[key])


def _axes(meta: dict) -> dict:
    """Bir çalıştırmanın üç ekseni (iç anahtarlar, Türkçe değerler): parçalama, embedding, arama yöntemi."""
    from app.config import chunking_for
    from app.embed import embed_label
    coll, method = meta.get("collection", "mevzuat"), meta["retriever"]
    emb = "–" if method == "bm25" else embed_label(coll).split(" (")[0]
    return {"chunking": chunking_for(coll), "embedding": emb, "method": method}


def _runs_frame(names: list[str], data: dict[str, dict]) -> pd.DataFrame:
    rows = []
    for n in names:
        tot = data[n]["summary"]["TOPLAM"]
        rows.append({"run": n, **_axes(data[n]["meta"]), "n": data[n]["meta"]["n_questions"],
                     **{label: tot[key] for label, key in METRICS.items()}})
    return pd.DataFrame(rows)


def _method_sort(index) -> list:
    return sorted(index, key=lambda m: METHOD_ORDER.index(m) if m in METHOD_ORDER else 99)


def _show_styled(df: pd.DataFrame, per_column: bool) -> None:
    """per_column: her sütun kendi içinde renklenir; değilse bütün tablo tek ölçekte (en iyi hücre ★)."""
    if per_column:
        styler = df.style.apply(_shade).format({c: _star_best(df[c].max()) for c in df.columns}, na_rep="–")
    else:
        lo, best = df.min().min(), df.max().max()
        styler = df.style.apply(lambda c: _shade(c, lo, best)).format(_star_best(best), na_rep="–")
    st.dataframe(styler, width="stretch",  # yöntem/parçalama adı ("hybrid_rerank") kesilmesin
                 column_config={"_index": st.column_config.TextColumn(width="medium")})


def _compare_table(names: list[str], data: dict[str, dict]) -> None:
    """Tüm çalıştırmalar: eksenler + metrikler + kategori bazlı R@5."""
    cats = []  # sütun sırası: setteki kategoriler ilk görüldüğü sırayla, cevapsız hariç (recall yok)
    for n in names:
        cats += [c for c in data[n]["summary"] if c not in ("TOPLAM", "cevapsiz", *cats)]
    df = _runs_frame(names, data).set_index("run").drop(columns="R@10")
    if len(cats) > 1:
        for c in cats:
            df[f"{c} R@5"] = [data[n]["summary"].get(c, {}).get("recall@5") for n in df.index]
    df["chunking"] = df["chunking"].map(chunk_name)
    df = df.rename(columns={k: col(k) for k in COLS}).rename_axis(col("run"))
    metric_cols = [c for c in df.columns if c not in [col(k) for k in COLS]]
    st.dataframe(df.style.apply(_shade, subset=metric_cols)
                 .format({c: _star_best(df[c].max()) for c in metric_cols}, na_rep="–"),
                 width="stretch")


def _compare_views(names: list[str], data: dict[str, dict], key: str) -> None:
    """Tek değişkenli görünümler: diğer eksenler varsayılanda sabit, yalnızca biri değişir."""
    df = _runs_frame([n for n in names if not n.startswith("ci_")], data)  # ci_*: CI kopyası, madde_dense ile aynı
    views = {"method": t("Arama yöntemi", "Retrieval method"), "chunking": t("Parçalama", "Chunking"),
             "embedding": t("Embedding modeli", "Embedding model"), "all": t("Tüm çalıştırmalar", "All runs")}
    view = st.segmented_control(t("Neye göre karşılaştır?", "Compare by"), list(views), default="method",
                                format_func=views.get, key=f"cmp_view_{key}")
    if view in (None, "all"):
        _compare_table(names, data)
        return
    chunk, emb = chunk_name(DEFAULT_CHUNKING), DEFAULT_EMBED
    if view == "method":
        sub = df[(df["chunking"] == DEFAULT_CHUNKING) & df["embedding"].isin([DEFAULT_EMBED, "–"])]
        st.caption(t(f"Sabit: **{chunk}** parçalama, **{emb}** embedding. Değişen: arama yöntemi "
                     "(dense = anlamsal, bm25 = kelime, hybrid = ikisi RRF ile, *_rerank = cross-encoder ile "
                     "yeniden sıralama).",
                     f"Fixed: **{chunk}** chunking, **{emb}** embedding. Varies: retrieval method "
                     "(dense = semantic, bm25 = keyword, hybrid = both fused with RRF, *_rerank = reranked "
                     "with a cross-encoder)."))
        tbl = sub.set_index("method")[list(METRICS)]
        tbl = tbl.loc[_method_sort(tbl.index)].rename_axis(col("method"))
        _show_styled(tbl, per_column=True)
        return
    metric = st.segmented_control(t("Metrik", "Metric"), list(METRICS), default="R@5", key=f"cmp_metric_{key}") or "R@5"
    if view == "chunking":
        sub = df[df["embedding"].isin([DEFAULT_EMBED, "–"])]
        st.caption(t(f"Sabit: **{emb}** embedding. Satır: parçalama stratejisi, sütun: arama yöntemi, hücre: {metric}. "
                     "Sabit = 800 karakterlik parçalar. Not: sabit ve anlamsal parçalar birden çok maddeyi "
                     "kapsayabildiği için recall'ları biraz şişkin (README, bölüm 1).",
                     f"Fixed: **{emb}** embedding. Rows: chunking strategy, columns: retrieval method, cells: {metric}. "
                     "Fixed-size = 800-character chunks. Note: fixed-size and semantic chunks can span several "
                     "articles, so their recall is slightly inflated (README, section 1)."))
        tbl = sub.pivot_table(index="chunking", columns="method", values=metric)
        tbl = tbl.loc[sorted(tbl.index, key=lambda c: (c != DEFAULT_CHUNKING, c)), _method_sort(tbl.columns)]
        tbl = tbl.rename(index=chunk_name).rename_axis(index=col("chunking"), columns=col("method"))
    else:
        sub = df[(df["chunking"] == DEFAULT_CHUNKING) & (df["method"] != "bm25")]
        st.caption(t(f"Sabit: **{chunk}** parçalama (aynı 643 parça). Satır: arama yöntemi, "
                     f"sütun: embedding modeli, hücre: {metric}. BM25 embedding kullanmadığı için yok.",
                     f"Fixed: **{chunk}** chunking (the same 643 chunks). Rows: retrieval method, "
                     f"columns: embedding model, cells: {metric}. BM25 is left out because it uses no embedding."))
        tbl = sub.pivot_table(index="method", columns="embedding", values=metric)
        tbl = tbl.loc[_method_sort(tbl.index), sorted(tbl.columns, key=lambda e: (e != DEFAULT_EMBED, e))]
        tbl = tbl.rename_axis(index=col("method"), columns=col("embedding"))
    _show_styled(tbl, per_column=False)


def tab_compare() -> None:
    st.subheader(tab_name("compare"))
    _uses("compare", t("Model çalışmaz: kayıtlı sonuçlar (results/).", "No model runs: saved results (results/)."))
    runs = list_runs()
    with st.expander(t(f"Çalıştırmalar ({len(runs)})", f"Runs ({len(runs)})")):
        chosen = st.multiselect(t("Çalıştırmalar", "Runs"), runs, default=runs, label_visibility="collapsed")
    if not chosen:
        return
    data = {n: load_run(n, run_mtime(n))[0] for n in chosen}
    sets = _question_sets()
    groups: dict[str, list[str]] = {}
    for n in chosen:
        groups.setdefault(data[n]["meta"]["golden_hash"], []).append(n)

    st.caption(t("★ ve parlak yeşil: en iyi değer (eşitse hepsi); diğerleri değere göre soluklaşır. "
                 "Farklı soru setlerinin skorları birbiriyle karşılaştırılmaz: her set ayrı.",
                 "★ and bright green: best value (all of them on a tie); the rest fade by value. "
                 "Scores from different question sets are not compared: each set is separate."))
    for h, names in groups.items():
        fname = sets.get(h, t("bilinmeyen set (dosya değişmiş)", "unknown set (file changed)"))
        n_q = data[names[0]]["meta"]["n_questions"]
        st.markdown(f"**{fname}** · {n_q} {t('soru', 'questions')} · hash `{h}`")
        _compare_views(names, data, h)


def _shade(c: pd.Series, lo: float | None = None, hi: float | None = None) -> list[str]:
    """Göreli renk: en yüksek parlak yeşil, aşama aşama açılır (matplotlib gerekmez).
    lo/hi verilmezse sütunun kendi aralığı; verilirse bütün tablo tek ölçekte."""
    lo = c.min() if lo is None else lo
    hi = c.max() if hi is None else hi
    out = []
    for v in c:
        if pd.isna(v):
            out.append("")
            continue
        if v == hi:  # sütunun en iyisi: dolu parlak yeşil + koyu yazı
            out.append("background-color: rgb(46, 204, 113); color: rgb(10, 30, 15); font-weight: 700")
            continue
        x = 0.0 if hi == lo else (v - lo) / (hi - lo)
        out.append(f"background-color: rgba(34, 160, 90, {0.06 + 0.44 * x:.2f})")
    return out


def _star_best(best: float):
    """Sütunun en iyi değerinin başına ★ koyar (renk görmeyen için de okunur)."""
    return lambda v: f"★ {v:.3f}" if v == best else f"{v:.3f}"  # README ile aynı hane


# ---------- sekme: soru seti ----------

def _fmt_ranks(ranks: list) -> str:
    return ", ".join("–" if x is None else str(x) for x in ranks)


def tab_golden() -> None:
    from scripts.difficulty import CLASSES, difficulty_table, golden_hash, load_runs

    st.subheader(tab_name("golden"))
    _uses("golden", t("Model çalışmaz: eval/golden.jsonl ve kayıtlı sonuçlar.",
                      "No model runs: eval/golden.jsonl and saved results."))
    rows = read_jsonl(GOLDEN)
    runs = load_runs()
    diff = {d["id"]: d for d in difficulty_table(runs)}

    counts = pd.Series([d["class"] for d in diff.values()]).value_counts()
    legend = sorted(CLASSES.items(), key=lambda kv: kv[1][0])
    cols = st.columns(len(legend))
    for c, (name, (_, icon, desc)) in zip(cols, legend):
        c.metric(f"{icon} {class_name(name)}", int(counts.get(name, 0)), help=class_desc(name, desc))
    with st.expander(t("Zorluk nasıl hesaplanıyor?", "How is difficulty computed?")):
        items = "\n".join(f"- {icon} **{class_name(name)}**: {class_desc(name, desc)}" for name, (_, icon, desc) in legend)
        st.markdown(t(
            f"Her soru, aynı soru setiyle (hash `{golden_hash()}`) koşulmuş **{len(runs)} çalıştırmanın** "
            "hepsindeki sonucuna göre sınıflanır. Bir çalıştırmada soru *bulundu* sayılır: beklenen maddelerin "
            "**hepsi ilk 5'te**. Yöntemler aileye ayrılır: anlam (`dense*`), kelime (`bm25*`), hibrit.\n\n"
            + items
            + "\n\nSınıflar yukarıdan aşağı kontrol edilir: önce *herkes buldu mu* (kolay / sıralama zor), "
            "sonra *bir aile tamamen buldu mu* (anlam / kelime gerekir), sonra *çoğu kaçırdı mı* (zor). "
            "Tablodaki yöntem sütunları beklenen maddenin sırasıdır (– = ilk 20'de yok, 1-5 yeşil).\n\n"
            "Terminalden: `uv run python -m scripts.difficulty`",
            f"Each question is classified by its result in all **{len(runs)} runs** on the same question set "
            f"(hash `{golden_hash()}`). In a run a question counts as *found* when **all** expected articles "
            "are **in the top 5**. Methods are grouped into families: semantic (`dense*`), keyword (`bm25*`), hybrid.\n\n"
            + items
            + "\n\nClasses are checked top to bottom: first *did every run find it* (easy / hard to rank), "
            "then *did one family find it every time* (needs meaning / needs keywords), then *did most miss it* (hard). "
            "The method columns in the table are the rank of the expected article (– = not in the top 20, 1-5 green).\n\n"
            "From the terminal: `uv run python -m scripts.difficulty`"))

    # Sütun adları seçili dilde; filtreler aynı adları kullanır
    c_diff, c_cat, c_q, c_exp = t("zorluk", "difficulty"), t("kategori", "category"), t("soru", "question"), t("beklenen", "expected")
    c_found, c_mrr, c_src, c_hint = t("ilk 5'te", "in top 5"), t("ort. MRR", "mean MRR"), t("köken", "source"), t("ipucu", "hint")
    run_cols = {name: name for name in runs}
    df = pd.DataFrame([{
        c_diff: f"{CLASSES[diff[r['id']]['class']][1]} {class_name(diff[r['id']]['class'])}",
        "id": r["id"], c_cat: r["category"], c_q: r["question"],
        c_exp: ", ".join(short(e["source"], e["madde"]) for e in r["expected"]),
        c_found: diff[r["id"]]["found"],
        c_mrr: diff[r["id"]]["mean_rr"],
        **{label: _fmt_ranks(diff[r["id"]]["ranks"][name]) if name in diff[r["id"]]["ranks"] else ""
           for name, label in run_cols.items()},
        c_src: r.get("origin"), c_hint: r.get("answer_hint"),
        "_order": CLASSES[diff[r["id"]]["class"]][0],
    } for r in rows]).sort_values(["_order", c_mrr, "id"]).drop(columns="_order")

    c1, c2, c3 = st.columns([2, 2, 3])
    classes = c1.multiselect(t("Zorluk", "Difficulty"), [f"{icon} {class_name(name)}" for name, (_, icon, _) in legend])
    cats = c2.multiselect(t("Kategori", "Category"), sorted(df[c_cat].unique()), key="golden_cat")
    text = c3.text_input(t("Ara", "Search"), placeholder=t("soru veya ipucunda geçen kelime", "a word in the question or hint"))
    if classes:
        df = df[df[c_diff].isin(classes)]
    if cats:
        df = df[df[c_cat].isin(cats)]
    if text:
        mask = df[c_q].str.contains(text, case=False, na=False) | df[c_hint].str.contains(text, case=False, na=False)
        df = df[mask]
    st.caption(t(f"{len(df)} / {len(rows)} soru · en zordan kolaya sıralı · "
                 "düzenleme için `eval/golden.jsonl` (hash değişir, eski çalıştırmalar yeniden koşulmalı)",
                 f"{len(df)} / {len(rows)} questions · sorted hardest first · "
                 "edit `eval/golden.jsonl` to change (the hash changes, old runs must be rerun)"))

    def rank_color(v: str) -> str:
        """Yeşil: hepsi ilk 5'te ve biri 1. sırada · sarı: ilk 5'te ama 1. değil · kırmızı: ilk 5 dışında."""
        if not v:
            return ""
        parts = v.split(", ")
        if "–" in parts or max(int(x) for x in parts) > 5:
            return "background-color: rgba(231, 76, 60, 0.30)"
        if "1" in parts:
            return "background-color: rgba(46, 204, 113, 0.30)"
        return "background-color: rgba(241, 196, 15, 0.25)"

    styled = df.style.map(rank_color, subset=list(run_cols.values())).format({c_mrr: lambda v: "" if pd.isna(v) else f"{v:.2f}"})
    st.dataframe(styled, width="stretch", hide_index=True, column_config={
        c_q: st.column_config.TextColumn(width="medium"),
        c_hint: st.column_config.TextColumn(width="small"),
    })


# ---------- sayfa ----------

head, switch = st.columns([6, 1], vertical_alignment="center")
with switch:  # dil seçici önce çizilir ki aşağıdaki her metin seçili dilde olsun
    st.segmented_control("Language / Dil", ["EN", "TR"], default="EN", key="lang", label_visibility="collapsed")
head.title(t("⚖️ Mevzuat Asistanı", "⚖️ Mevzuat Asistanı · Turkish Legal RAG"))
st.caption(t("Türk mevzuatı (657 Devlet Memurları, 6698 KVKK) üzerinde kaynak gösteren RAG ve onu ölçen eval.",
             "Citation-grounded RAG over Turkish law (657 Civil Servants Law, 6698 Personal Data Protection Law) "
             "and the evaluation that measures it. Questions, answers and law texts are in Turkish."))
with st.expander(t("Sekmeler ve RAG aşamaları", "Tabs and RAG stages"), icon=":material/account_tree:"):
    st.markdown(t(
        "Akış: **Parçalama (chunking)** → **Embedding** → **Arama (retrieval)** → **Üretim (generation)** → "
        "**Değerlendirme (evaluation)**. Parçalama ve maddelerin embedding'i indekslemede bir kez yapılır "
        "(`scripts/ingest.py`); sekmeler sonraki aşamaları gösterir.\n\n"
        "| Sekme | RAG aşaması | Ne yapar |\n|---|---|---|\n"
        "| Agent | arama + üretim, araç seçimi (tool calling) | Model MCP araçlarından (arama, madde, SQL) hangisini "
        "çağıracağına kendisi karar verir |\n"
        "| Soru sor | arama → üretim | Sabit RAG akışı: ilk 5 madde → LLM → `[n]` kaynaklı cevap, kodla doğrulama |\n"
        "| Arama | arama | Yalnızca bulunan maddeler, LLM yok; yöntem ve koleksiyon seçilebilir |\n"
        "| Eval sonuçları | arama değerlendirmesi | Bir çalıştırmanın Recall@k / MRR'ı, soru soru sıralar |\n"
        "| Karşılaştırma | değerlendirme | Parçalama, embedding ve arama yöntemini tek tek değiştirerek karşılaştırma |\n"
        "| Soru seti | değerlendirme verisi | 100 soruluk golden set ve her sorunun zorluğu |",
        "Pipeline: **Chunking** → **Embedding** → **Retrieval** → **Generation** → **Evaluation**. "
        "Chunking and article embeddings are done once at indexing time (`scripts/ingest.py`); the tabs show "
        "the later stages.\n\n"
        "| Tab | RAG stage | What it does |\n|---|---|---|\n"
        "| Agent | retrieval + generation, tool calling | The model decides which MCP tool to call "
        "(search, article, SQL) |\n"
        "| Ask | retrieval → generation | Fixed RAG pipeline: top 5 articles → LLM → answer with `[n]` citations, "
        "checked by code |\n"
        "| Search | retrieval | Only the retrieved articles, no LLM; method and collection can be chosen |\n"
        "| Eval results | retrieval evaluation | Recall@k / MRR of one run, ranks question by question |\n"
        "| Comparison | evaluation | Compare chunking, embedding and retrieval method one at a time |\n"
        "| Question set | evaluation data | The 100-question golden set and the difficulty of each question |"))
def demo_note(tab: str) -> None:
    """Canlı sekmenin yerine: ne yaptığı, neden burada çalışmadığı, yerelde nasıl açılacağı."""
    st.subheader(tab_name(tab))
    _uses(tab)
    st.info(t("Bu barındırılan demo yalnızca kayıtlı sonuçları gösterir. Bu sekme canlı model ister "
              "(Ollama ile Qwen 2.5 7B, bge-m3 ve Qdrant); yerelde Docker Compose ile açılır:",
              "This hosted demo shows saved results only. This tab needs live models "
              "(Qwen 2.5 7B and bge-m3 on Ollama, plus Qdrant); run it locally with Docker Compose:"),
            icon=":material/cloud_off:")
    st.code(f"git clone {REPO_URL}\ncd turkish-legal-rag-eval\nollama pull bge-m3\nollama pull qwen2.5:7b-instruct\n"
            "docker compose up --build   # UI: localhost:8501", language="bash")
    setup, res = f"{REPO_URL}#kurulum-setup", f"{REPO_URL}/blob/main/results/README.md"
    st.markdown(t(f"Agent sekmesi Node da ister: [geliştirme kurulumu]({setup}). "
                  f"Kayıtlı cevaplar ve hakem etiketleri: [results/README.md]({res})",
                  f"The Agent tab also needs Node: [development setup]({setup}). "
                  f"Saved answers and judge labels: [results/README.md]({res})"))


TABS = {  # id -> (simge, çizim fonksiyonu, canlı model ister mi)
    "agent": (":material/smart_toy:", tab_agent, True),
    "ask": (":material/chat:", tab_ask, True),
    "search": (":material/search:", tab_search, True),
    "results": (":material/analytics:", tab_results, False),
    "compare": (":material/compare_arrows:", tab_compare, False),
    "golden": (":material/list:", tab_golden, False),
}
order = (["compare", "results", "golden", "agent", "ask", "search"] if DEMO else list(TABS))
if DEMO:
    st.caption(t(f":material/cloud: Barındırılan demo: kayıtlı sonuçlar. Canlı soru-cevap yerelde: [GitHub]({REPO_URL})",
                 f":material/cloud: Hosted demo: saved results. Live Q&A runs locally: [GitHub]({REPO_URL})"))
for tab, box in zip(order, st.tabs([f"{TABS[k][0]} {tab_name(k)}" for k in order])):
    with box:
        _, draw, live = TABS[tab]
        if DEMO and live:
            demo_note(tab)
        else:
            draw()
