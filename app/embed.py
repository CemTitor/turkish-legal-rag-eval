"""Embedding: koleksiyona göre model seçilir.

Varsayılan Ollama'daki bge-m3 (soru ve madde aynı şekilde kodlanır). `EMBED_MODELS`'te
"hf:" önekli bir model eşlenen koleksiyonlar Hugging Face modeliyle yerelde (MPS) kodlanır;
şu an yalnızca Bilge-embedding-1B. Bir koleksiyon hangi modelle indekslendiyse arama da
aynı modelle yapılmalı, yoksa vektörler aynı uzayda olmaz.
"""
from __future__ import annotations

from functools import lru_cache
from typing import Literal

import httpx

from app.config import settings

Kind = Literal["query", "document"]

# Koleksiyon → embedding modeli. Burada olmayan koleksiyon settings.embed_model'i (bge-m3) kullanır.
EMBED_MODELS = {"mevzuat_bilge": "hf:BILGEM-AI/Bilge-embedding-1B"}

# Bilge soruyu talimatla, maddeyi düz metin olarak kodlar (model kartındaki "query" istemi).
BILGE_QUERY = "Yönerge: Bir soru verildiğinde, soruyu yanıtlayan pasajları getirin\nSorgu: "


def model_for(collection: str | None) -> str:
    return EMBED_MODELS.get(collection or settings.collection, settings.embed_model)


def embed_label(collection: str | None) -> str:
    """Arayüz için kısa ad: 'bge-m3 (Ollama)' ya da 'Bilge-embedding-1B (Hugging Face)'."""
    model = model_for(collection)
    if model.startswith("hf:"):
        return f"{model.rsplit('/', 1)[-1]} (Hugging Face)"
    return f"{model} (Ollama)"


def embed(texts: list[str], collection: str | None = None, kind: Kind = "document",
          batch_size: int = 16) -> list[list[float]]:
    model = model_for(collection)
    if model.startswith("hf:"):
        return _embed_hf(model.removeprefix("hf:"), texts, kind)
    return _embed_ollama(model, texts, batch_size)


def _embed_ollama(model: str, texts: list[str], batch_size: int) -> list[list[float]]:
    """Ollama /api/embed ile toplu embedding (normalize edilmiş vektörler)."""
    out: list[list[float]] = []
    with httpx.Client(base_url=settings.ollama_url, timeout=120) as client:
        for i in range(0, len(texts), batch_size):
            r = client.post("/api/embed", json={"model": model, "input": texts[i: i + batch_size]})
            r.raise_for_status()
            out.extend(r.json()["embeddings"])
    return out


@lru_cache(maxsize=2)
def _load_hf(name: str):
    try:
        import torch
        from transformers import AutoModel, AutoTokenizer
    except ImportError as e:  # pragma: no cover
        raise RuntimeError("Hugging Face embedding için: uv run --group rerank ...") from e
    device = "mps" if torch.backends.mps.is_available() else "cpu"
    tok = AutoTokenizer.from_pretrained(name, trust_remote_code=True)
    model = AutoModel.from_pretrained(name, trust_remote_code=True, dtype=torch.bfloat16).to(device).eval()
    return torch, tok, model, device


def _embed_hf(name: str, texts: list[str], kind: Kind, batch_size: int = 8,
              max_len: int = 2048) -> list[list[float]]:
    """Model kartındaki gibi: maske üzerinden ortalama (mean pooling), sonra L2 normalize."""
    torch, tok, model, device = _load_hf(name)
    if kind == "query":
        texts = [BILGE_QUERY + t for t in texts]
    out: list[list[float]] = []
    with torch.no_grad():
        for i in range(0, len(texts), batch_size):
            enc = tok(texts[i:i + batch_size], padding=True, truncation=True, max_length=max_len,
                      return_tensors="pt").to(device)
            hidden = model(**enc).last_hidden_state
            mask = enc["attention_mask"].unsqueeze(-1).to(hidden.dtype)
            pooled = (hidden * mask).sum(1) / mask.sum(1).clamp(min=1)
            out += torch.nn.functional.normalize(pooled.float(), p=2, dim=1).cpu().tolist()
    return out
