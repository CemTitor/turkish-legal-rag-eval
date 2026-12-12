"""Metrik anahtarlarının standart İngilizce adları ve eski (Türkçe) adlar için geriye uyumluluk.

Faz 4'te sonuç dosyalarındaki anahtarlar eval literatüründeki adlara çevrildi (answer correctness,
citation precision, ...). Eski çalıştırmaların dosyaları yeniden yazılmadı; onları okuyan kod
`normalize()` ile eski adları yeni adlara çevirir. Yeni dosyalar yalnızca yeni adlarla yazılır.
"""
from __future__ import annotations

# eski anahtar -> yeni anahtar (judge_metrics.json ve metrics.json özetleri)
KEY_ALIASES = {
    # hakem (scripts/run_judge.py)
    "dogru": "correct",
    "kismen": "partial",
    "yanlis": "incorrect",
    "ret": "refused",
    "hata": "error",
    "dogruluk": "answer_correctness",
    "dogruluk_cevaplananda": "answer_correctness_answered",
    "atif_dogrulugu": "citation_precision",
    "desteklenmeyen_atif": "unsupported_citations",
    # cevap (scripts/run_answers.py)
    "cevap_verdi": "answered",
    "yanlis_ret_model": "false_refusal_model",
    "yanlis_ret_arama": "false_refusal_retrieval",
    "celiskili": "contradictory",
    "citation_hata": "citation_errors",
    "citation_uyari": "citation_warnings",
    "beklenene_atif": "cited_expected",
}

# hakem kararı etiketleri (judge.jsonl "verdict" alanı)
VERDICT_ALIASES = {"dogru": "correct", "kismen": "partial", "yanlis": "incorrect",
                   "bilinmiyor": "unknown", "ret": "refused", "hata": "error"}

# satır düzeyindeki alan adları (judge.jsonl)
ROW_ALIASES = {"citation_accuracy": "citation_precision"}


def normalize_verdict(label: str | None) -> str | None:
    return VERDICT_ALIASES.get(label, label) if label is not None else None


def normalize(summary: dict) -> dict:
    """Özet sözlüğünü (kategori -> metrikler, iç içe) yeni anahtarlara çevirir. Yeni dosyalarda etkisiz.
    Yalnızca metrik sözlüklerindeki anahtarlar çevrilir; kategori adları (TOPLAM, tek_madde) olduğu gibi kalır."""
    out = {}
    for k, v in summary.items():
        if isinstance(v, dict):
            out[k] = normalize(v)
        else:
            out[KEY_ALIASES.get(k, k)] = v
    return out


def normalize_row(row: dict) -> dict:
    """judge.jsonl satırı: eski karar etiketi ve alan adları yeni adlara."""
    r = {ROW_ALIASES.get(k, k): v for k, v in row.items()}
    if "verdict" in r:
        r["verdict"] = normalize_verdict(r["verdict"])
    return r
