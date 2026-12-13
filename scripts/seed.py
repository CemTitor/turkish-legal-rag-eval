"""Sistemi ilk kullanıma hazırlar: korpusu indeksler ve SQL veritabanını kurar.

  uv run python -m scripts.seed            # eksik olanı kurar, hazırsa atlar
  uv run python -m scripts.seed --force    # her şeyi yeniden kurar

Docker Compose'da `seed` servisi bunu bir kez çalıştırır; API ve arayüz o bitince başlar.
Sırası: Ollama'da gereken modeller var mı → Qdrant koleksiyonu + parça dosyası
(scripts.ingest) → SQLite (scripts.build_db). Hazır olan adım atlanır, böylece her
`docker compose up` korpusu yeniden embed etmez.
"""
from __future__ import annotations

import argparse
import sys
import time
from pathlib import Path

import httpx

from app.config import chunks_path_for, settings
from app.db import DB_PATH, build

NEEDED = [settings.embed_model, settings.llm_model]


def wait(url: str, name: str, tries: int = 30) -> None:
    for _ in range(tries):
        try:
            httpx.get(url, timeout=3).raise_for_status()
            return
        except httpx.HTTPError:
            time.sleep(2)
    sys.exit(f"{name} yanıt vermiyor: {url}")


def check_models() -> None:
    wait(f"{settings.ollama_url}/api/tags", "Ollama")
    have = {m["name"] for m in httpx.get(f"{settings.ollama_url}/api/tags", timeout=10).json()["models"]}
    have |= {n.removesuffix(":latest") for n in have}
    missing = [m for m in NEEDED if m not in have]
    if missing:
        sys.exit("Ollama'da eksik model: " + ", ".join(missing)
                 + "\nHost'ta çalıştır: " + " && ".join(f"ollama pull {m}" for m in missing))


def collection_points() -> int:
    from qdrant_client import QdrantClient

    client = QdrantClient(url=settings.qdrant_url)
    if not client.collection_exists(settings.collection):
        return 0
    return client.count(settings.collection).count


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--force", action="store_true", help="hazır olsa da yeniden kur")
    force = ap.parse_args().force

    check_models()
    wait(f"{settings.qdrant_url}/readyz", "Qdrant")

    chunks = Path(chunks_path_for(settings.collection))
    points = collection_points()
    if force or points == 0 or not chunks.exists():
        print(f"İndeksleniyor: koleksiyon '{settings.collection}' (Ollama {settings.embed_model})")
        from scripts import ingest
        sys.argv = ["ingest", "--collection", settings.collection]
        ingest.main()
    else:
        print(f"Qdrant '{settings.collection}' hazır ({points} nokta), atlandı")

    if force or not DB_PATH.exists():
        k, m = build(str(chunks))
        print(f"{DB_PATH}: {k} kanun, {m} madde")
    else:
        print(f"{DB_PATH} hazır, atlandı")


if __name__ == "__main__":
    main()
