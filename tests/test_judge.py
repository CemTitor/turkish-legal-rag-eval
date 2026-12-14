"""LLM hakem: çıktı okuma, puan hesabı, rapor özeti ve /ask entegrasyonu (hakem modeli yerine sahte fonksiyon)."""
import json

import app.api as api
from app.judge import citation_issues, judge, parse_verdict
from app.metric_keys import normalize, normalize_row
from scripts.run_judge import compare, failure_split, files, hand_check_sample, human_agreement, judged_row, second_judge, summarize
from tests.test_api import client, fake_ask  # noqa: F401  (fixture)


def raw(label="dogru", claims=()):
    return json.dumps({"dogruluk": label, "gerekce": "g", "iddialar": list(claims)}, ensure_ascii=False)


def claim(text="i", ctx=True, cites=(1,), sup=True):
    return {"iddia": text, "baglamda": ctx, "atif": list(cites), "atif_destekliyor": sup}


def test_scores_are_computed_from_labels():
    v = parse_verdict(raw("kismen", [claim(), claim(ctx=False, sup=False), claim(cites=())]), n_sources=5)
    assert v.correctness_score == 0.5
    assert v.faithfulness == 2 / 3                     # 3 iddiadan 2'si bağlamda
    assert v.citation_precision == 0.5                  # atıflı 2 iddiadan 1'i destekleniyor
    assert v.claims[2].supported is None and len(v.unsupported()) == 1


def test_citation_to_missing_source_counts_as_unsupported():
    v = parse_verdict(raw(claims=[claim(cites=("K7",), sup=True)]), n_sources=5)
    assert v.claims[0].cites == [7] and v.claims[0].supported is False


def test_k_labels_and_string_booleans_are_read():
    v = parse_verdict(raw("Doğru", [{"iddia": "x", "baglamda": "true", "atif": ["[K2]"], "atif_destekliyor": "evet"}]), 5)
    assert v.correctness == "correct" and v.claims[0].cites == [2] and v.claims[0].supported


def test_broken_output_is_marked_not_scored():
    v = parse_verdict("puan: iyi", 5)
    assert v.correctness == "error" and v.correctness_score is None and v.faithfulness is None


def test_judge_sends_hint_context_and_answer():
    seen = {}

    def chat(messages, options):
        seen["user"] = messages[1]["content"]
        return raw()
    v = judge("Soru?", "Cevap [K1].", "[K1] 4982 MADDE 11\nmetin", 1, hint="on beş gün", chat=chat)
    assert v.correctness == "correct"
    assert "on beş gün" in seen["user"] and "[K1] 4982 MADDE 11" in seen["user"] and "Cevap [K1]." in seen["user"]


def test_judge_without_hint_says_yok():
    seen = {}

    def chat(messages, options):
        seen["user"] = messages[1]["content"]
        return raw("bilinmiyor")
    assert judge("S", "C", "B", 1, chat=chat).correctness_score is None
    assert "BEKLENEN CEVAP: (yok)" in seen["user"]


def test_summary_counts_refusal_as_zero_and_pools_citations():
    rows = [
        {"category": "tek", **judged_row({"expected": [1]}, parse_verdict(raw("dogru", [claim()]), 5))},
        {"category": "tek", **judged_row({"expected": [1]}, parse_verdict(raw("yanlis", [claim(sup=False)]), 5))},
        {"category": "tek", **judged_row({"expected": [1]}, None)},
    ]
    s = summarize(rows, "category")["TOPLAM"]
    assert (s["correct"], s["incorrect"], s["refused"]) == (1, 1, 1)
    assert s["answer_correctness"] == round(1 / 3, 3) and s["answer_correctness_answered"] == 0.5
    assert s["citation_precision"] == 0.5 and s["unsupported_citations"] == 1
    assert s["answer_relevance"] is None                # v1 çıktısında relevance yok


def test_ask_without_flag_does_not_call_judge(client, monkeypatch):  # noqa: F811
    monkeypatch.setattr(api, "judge", lambda *a, **k: (_ for _ in ()).throw(AssertionError("çağrılmamalı")))
    assert client.post("/ask", json={"question": "q"}).status_code == 200


def test_ask_verify_citations_adds_unsupported_claim_warning(client, monkeypatch):  # noqa: F811
    v = parse_verdict(raw(claims=[claim("süre on beş gündür", sup=False)]), 2)
    monkeypatch.setattr(api, "judge", lambda *a, **k: v)
    body = client.post("/ask", json={"question": "q", "verify_citations": True}).json()
    assert any("[K1]" in i["message"] and "on beş" in i["message"] for i in body["issues"])
    assert "judge" in body["seconds"]
    assert citation_issues(v)[0][0] == "uyarı"


# ---------- v2 ve geriye uyumluluk ----------

def raw_v2(label="correct", rel="relevant", claims=()):
    return json.dumps({"expected_ruling": "15 gün", "answer_ruling": "15 gün", "correctness": label,
                       "relevance": rel, "reason": "g", "claims": list(claims)}, ensure_ascii=False)


def claim_v2(ctx=True, cites=(1,), sup=True):
    return {"claim": "i", "in_context": ctx, "cites": list(cites), "citation_supported": sup}


def test_v2_output_is_read_with_relevance_and_rulings():
    v = parse_verdict(raw_v2("incorrect", "off_topic", [claim_v2(), claim_v2(sup=False)]), 5)
    assert v.correctness == "incorrect" and v.correctness_score == 0.0
    assert v.relevance == "off_topic" and v.relevance_score == 0.0
    assert v.citation_precision == 0.5 and v.rulings["expected_ruling"] == "15 gün"
    row = judged_row({"expected": [1]}, v)
    assert row["relevance"] == "off_topic" and row["answer_ruling"] == "15 gün"


def test_v2_relevance_partial_and_bad_label():
    assert parse_verdict(raw_v2(rel="Partial"), 5).relevance_score == 0.5
    assert parse_verdict(raw_v2(rel="belki"), 5).relevance is None
    assert parse_verdict(raw_v2(label="off-topic"), 5).correctness == "error"


def test_summary_counts_off_topic_and_relevance():
    rows = [{"category": "t", **judged_row({"expected": [1]}, parse_verdict(raw_v2(rel=r), 5))}
            for r in ("relevant", "partial", "off_topic")]
    s = summarize(rows, "category")["TOPLAM"]
    assert s["answer_relevance"] == 0.5 and s["off_topic"] == 1


def test_old_metric_keys_are_normalized():
    old = {"TOPLAM": {"n": 3, "dogru": 1, "kismen": 1, "dogruluk": 0.5, "atif_dogrulugu": 0.9,
                      "cevap_verdi": 2, "yanlis_ret_arama": 1, "faithfulness": 0.8}}
    t = normalize(old)["TOPLAM"]
    assert t == {"n": 3, "correct": 1, "partial": 1, "answer_correctness": 0.5, "citation_precision": 0.9,
                 "answered": 2, "false_refusal_retrieval": 1, "faithfulness": 0.8}
    assert normalize(normalize(old)) == normalize(old)   # yeni dosyalarda etkisiz
    r = normalize_row({"verdict": "kismen", "citation_accuracy": 0.5})
    assert r == {"verdict": "partial", "citation_precision": 0.5}


def test_output_files_keep_v1_names():
    assert files("v1") == ("judge.jsonl", "judge_metrics.json", "judge_rapor.md")
    assert files("v2") == ("judge_v2.jsonl", "judge_metrics_v2.json", "judge_rapor_v2.md")


def test_hand_check_sample_is_stratified_and_excludes_previous():
    rows = ([{"id": f"c{i}", "verdict": "correct"} for i in range(10)]
            + [{"id": f"p{i}", "verdict": "partial"} for i in range(3)]
            + [{"id": f"x{i}", "verdict": "incorrect"} for i in range(2)] + [{"id": "r", "verdict": "refused"}])
    s = hand_check_sample(rows, exclude={"x0"})
    labels = [r["verdict"] for r in s]
    assert len(s) == 10 and "x0" not in {r["id"] for r in s} and "refused" not in labels
    assert labels.count("incorrect") == 1 and labels.count("partial") == 3
    assert s == hand_check_sample(rows, exclude={"x0"})   # seed'li, tekrarlanabilir


def test_compare_reads_old_labels():
    prev = [{"id": "a", "verdict": "kismen"}, {"id": "b", "verdict": "dogru"}]
    new = [{"id": "a", "verdict": "incorrect"}, {"id": "b", "verdict": "correct"}]
    matrix, changed = compare(prev, new)
    assert matrix == {("partial", "incorrect"): 1, ("correct", "correct"): 1}
    assert [(r["id"], b) for r, b in changed] == [("a", "partial")]


def test_human_agreement_counts_correctness_and_relevance():
    rows = [{"id": "a", "verdict": "kismen"}, {"id": "b", "verdict": "correct", "relevance": "partial"},
            {"id": "c", "verdict": "incorrect", "relevance": "off_topic"}]
    labels = [{"id": "a", "correctness": "partial", "relevance": "relevant"},
              {"id": "b", "correctness": "correct", "relevance": "relevant"},
              {"id": "c", "correctness": "incorrect", "relevance": "off_topic"}, {"id": "z", "correctness": "correct"}]
    h = human_agreement(rows, labels)
    assert (h["n"], h["correctness_agree"]) == (3, 3)          # v1 etiketi "kismen" partial'a çevrildi; z yok
    assert (h["relevance_n"], h["relevance_agree"]) == (2, 1)  # a'da hakem relevance vermedi (v1)


def test_second_judge_matrix_and_vs_human():
    rows = [{"id": "a", "verdict": "partial", "relevance": "relevant"},
            {"id": "b", "verdict": "partial", "relevance": "relevant"},
            {"id": "c", "verdict": "incorrect", "relevance": "partial"}]
    labels = [{"id": "a", "correctness": "correct", "relevance": "relevant", "reviewer": "m"},
              {"id": "b", "correctness": "partial", "relevance": "relevant", "reviewer": "m"},
              {"id": "c", "correctness": "incorrect", "relevance": "off_topic", "reviewer": "m"}]
    human = [{"id": "a", "correctness": "correct", "relevance": "relevant"},
             {"id": "c", "correctness": "partial", "relevance": "off_topic"}]
    s = second_judge(rows, labels, human)
    assert (s["n"], s["correctness_agree"], s["relevance_agree"]) == (3, 2, 2)
    assert s["matrix"] == {("partial", "correct"): 1, ("partial", "partial"): 1, ("incorrect", "incorrect"): 1}
    assert (s["vs_human"]["correctness_agree"], s["vs_human"]["relevance_agree"]) == (1, 2)
    assert s["reviewer"] == "m"


def test_failure_split_separates_retrieval_from_generation():
    rows = [{"id": "a", "verdict": "incorrect"}, {"id": "b", "verdict": "incorrect"},
            {"id": "c", "verdict": "refused"}, {"id": "d", "verdict": "correct"},
            {"id": "e", "verdict": "unknown"}, {"id": "f", "verdict": "partial"}]
    answers = [{"id": "a", "expected_in_context": True}, {"id": "b", "expected_in_context": False},
               {"id": "c", "expected_in_context": True}, {"id": "d", "expected_in_context": True},
               {"id": "e", "expected_in_context": True}, {"id": "f", "expected_in_context": None}]
    s = failure_split(rows, answers)
    assert s["incorrect"] == {"retrieval": 1, "generation": 1}
    assert s["refused"] == {"retrieval": 0, "generation": 1}
    assert s["partial"] == {"retrieval": 0, "generation": 0}  # beklenen maddesi yok: sayılmaz
    assert s["total"] == {"retrieval": 1, "generation": 2} and s["generation_share"] == 0.667
