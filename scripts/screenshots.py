"""README ekran görüntüleri: arayüzü headless Chromium'la açar, İngilizce seçer, 2x çözünürlükte çeker.

  uv run --group ui streamlit run ui/app.py --server.port 8503     # ayrı terminalde
  uv run --with playwright python -m playwright install chromium    # bir kez (~100 MB)
  uv run --with playwright python -m scripts.screenshots --url http://localhost:8503

Playwright proje bağımlılığı değil (yalnızca bu script için, --with ile geçici). Ask görüntüsü gerçek bir
cevap üretir: Ollama ve Qdrant açık olmalı. Çıktılar docs/ altına.
"""
from __future__ import annotations

import argparse
import re
from pathlib import Path

from playwright.sync_api import Page, sync_playwright

OUT = Path("docs")
ASK_QUESTION = "Veri sorumlusuna başvurmadan doğrudan Kurula şikâyette bulunulabilir mi?"
ASK_PROMPT = "v2"   # v1 bu soruyu yanlış cevaplıyor (results/answers_v1, kv31); görüntüde v2
HIDE_CHROME = "header[data-testid=stHeader], [data-testid=stToolbar], [data-testid=stDecoration] {display: none !important}"


def open_app(page: Page, url: str) -> None:
    page.goto(url)
    page.get_by_role("tab").first.wait_for()
    page.add_style_tag(content=HIDE_CHROME)
    page.wait_for_timeout(1500)   # varsayılan dil EN; seçili segmente tıklamak seçimi kaldırır


def tab(page: Page, name: str) -> None:
    page.get_by_role("tab", name=name).click()
    page.wait_for_timeout(1500)


def button(page: Page, text: str) -> None:
    page.locator("[role=tabpanel]:not([hidden]) [data-testid=stButtonGroup]").get_by_text(text, exact=True).click()
    page.wait_for_timeout(1500)


def shot_between(page: Page, top_text: str, bottom, path: Path, pad: int = 16, top_loc=None) -> None:
    """top_text başlığından (ya da top_loc'tan) bottom öğesinin altına kadar kırpılmış görüntü.
    Streamlit kendi kutusunda kaydırır, full_page işe yaramaz: görünüm alanı (2600 px) içeriği sığdıracak kadar uzun."""
    panel = page.locator("[role=tabpanel]:not([hidden])")
    top = (top_loc or panel.get_by_role("heading", name=top_text)).bounding_box()
    bot = bottom.bounding_box()
    width = page.viewport_size["width"]
    page.screenshot(path=path, full_page=True,
                    clip={"x": 0, "y": top["y"] - pad, "width": width, "height": bot["y"] + bot["height"] - top["y"] + 2 * pad})
    print("->", path)


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--url", default="http://localhost:8501")
    ap.add_argument("--skip-ask", action="store_true", help="LLM gerektiren Ask görüntüsünü atla")
    a = ap.parse_args()
    OUT.mkdir(exist_ok=True)
    with sync_playwright() as p:
        browser = p.chromium.launch()
        page = browser.new_page(viewport={"width": 1440, "height": 2600}, device_scale_factor=2, color_scheme="dark")
        open_app(page, a.url)

        # 1. Agent sekmesi seçiliyken tam sayfa, sekme/RAG aşaması özeti açık
        page.get_by_text("Tabs and RAG stages").click()
        page.wait_for_timeout(1000)
        shot_between(page, "", page.get_by_role("button", name="Run", exact=True), OUT / "ui_overview.png",
                     top_loc=page.locator("h1").first)
        page.get_by_text("Tabs and RAG stages").click()

        # 2-4. Karşılaştırma görünümleri
        tab(page, "Comparison")
        panel = page.locator("[role=tabpanel]:not([hidden])")
        table = panel.locator("[data-testid=stDataFrame]").first
        # "Retrieval method" varsayılan görünüm: tıklamadan çekilir
        shot_between(page, "Comparison", table, OUT / "compare_method.png")
        button(page, "Chunking")   # metrik varsayılanı R@5: tıklamak seçimi kaldırır
        shot_between(page, "Comparison", table, OUT / "compare_chunking_r5.png")
        button(page, "Embedding model")
        button(page, "R@1")
        shot_between(page, "Comparison", table, OUT / "compare_embedding_r1.png")

        # 5. Soru sor: gerçek cevap
        if not a.skip_ask:
            tab(page, "Ask")
            # Streamlit gizli sekmeleri de DOM'da tutar: alanlar Ask sekmesine özgü yer tutucu/etiketle bulunur
            page.get_by_placeholder("Memurun yıllık izni kaç gündür?").fill(ASK_QUESTION)
            page.get_by_label("Prompt (answer instructions)").click()
            page.get_by_role("option", name=ASK_PROMPT, exact=True).click()
            page.get_by_role("button", name="Ask", exact=True).click()
            page.get_by_text("Context given to the model").wait_for(timeout=180_000)
            last = page.locator("[data-testid=stExpander]").filter(has_text=re.compile(r"\[5\] \d+ MADDE")).first
            page.wait_for_timeout(1000)
            shot_between(page, "Ask", last, OUT / "ask_answer.png")
        browser.close()


if __name__ == "__main__":
    main()
