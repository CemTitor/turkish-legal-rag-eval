"""Arayüz tanıtım videosu: headless Chromium'la arayüzü gezer, CDP screencast ile kare kare kaydeder,
ffmpeg ile MP4 ve GIF üretir. Model beklemeleri hızlandırılır (ekranda "⏩" etiketi).

  uv run --group ui --group rerank streamlit run ui/app.py --server.port 8503   # ayrı terminalde
  uv run --group rerank uvicorn app.api:app --port 8000                          # Agent sekmesi için
  uv run --with playwright --with imageio-ffmpeg python -m scripts.demo_video --url http://localhost:8503

Senaryo: aynı soru önce Search (yalnızca arama), sonra Ask (arama + LLM); Agent'ta (model araç seçer)
eval setinden tek araçlı ve çok araçlı birer soru; Comparison sekmesi ve EN/TR seçici. Ollama, Qdrant ve API açık olmalı.
Playwright ve imageio-ffmpeg proje bağımlılığı değil (--with ile geçici). Çıktılar docs/ altına.
"""
from __future__ import annotations

import argparse
import base64
import shutil
import subprocess
import tempfile
import time
from pathlib import Path

from playwright.sync_api import Page, sync_playwright

from scripts.screenshots import ASK_PROMPT, ASK_QUESTION, HIDE_CHROME

OUT = Path("docs")
# Agent'ta eval setinden iki soru: kv31'de 7B agent "Evet" diyip tekrar döngüsüne giriyor (Ask v2 doğru cevaplıyor)
AGENT_SEARCH = "Veri sorumlusu ilgili kişinin başvurusunu en geç kaç gün içinde sonuçlandırmak zorundadır?"  # a05
AGENT_MULTI = "6698 sayılı kanunda kaç madde var ve 21. madde ne diyor?"   # a01: SQL + madde metni
FAST = 6            # model beklemeleri bu kat hızlı oynatılır
OVERLAY_CSS = """
#demo-cap {position: fixed; left: 50%; bottom: 28px; transform: translateX(-50%); z-index: 99999;
  background: rgba(20,20,24,.92); color: #fff; font: 600 19px/1.4 'Source Sans Pro', sans-serif;
  padding: 12px 22px; border-radius: 10px; border: 1px solid #ff4b4b; max-width: 85%; text-align: center;
  box-shadow: 0 6px 24px rgba(0,0,0,.5)}
#demo-cap small {display: block; font-weight: 400; font-size: 15px; color: #c9c9d1}
#demo-ff {position: fixed; right: 28px; top: 24px; z-index: 99999; background: #ff4b4b; color: #fff;
  font: 700 17px 'Source Sans Pro', sans-serif; padding: 6px 14px; border-radius: 8px}
"""


class Recorder:
    """CDP screencast: Chromium yalnızca ekran değişince kare yollar; her karenin zamanı saklanır."""

    def __init__(self, page: Page, max_w: int) -> None:
        self.frames: list[tuple[float, bytes]] = []
        self.fast: list[list[float]] = []
        self.cdp = page.context.new_cdp_session(page)
        self.cdp.on("Page.screencastFrame", self._on_frame)
        self.cdp.send("Page.startScreencast", {"format": "jpeg", "quality": 90, "maxWidth": max_w,
                                                "maxHeight": max_w, "everyNthFrame": 1})

    def _on_frame(self, ev: dict) -> None:
        # Kare zamanı Chromium'dan (epoch sn): sync API olayları geç işleyebilir, time.time() kayardı
        self.frames.append((ev["metadata"].get("timestamp") or time.time(), base64.b64decode(ev["data"])))
        self.cdp.send("Page.screencastFrameAck", {"sessionId": ev["sessionId"]})

    def fast_start(self) -> None:
        self.fast.append([time.time(), float("inf")])

    def fast_end(self) -> None:
        self.fast[-1][1] = time.time()

    def stop(self) -> None:
        self.cdp.send("Page.stopScreencast")

    def speed(self, t: float) -> float:
        return FAST if any(a <= t < b for a, b in self.fast) else 1.0


def caption(page: Page, title: str, sub: str = "") -> None:
    page.evaluate("""([t, s]) => {
        let el = document.getElementById('demo-cap');
        if (!el) { el = document.createElement('div'); el.id = 'demo-cap'; document.body.appendChild(el); }
        el.innerHTML = t + (s ? '<small>' + s + '</small>' : '');
    }""", [title, sub])


def ff_badge(page: Page, on: bool) -> None:
    page.evaluate("""(on) => {
        let el = document.getElementById('demo-ff');
        if (on && !el) { el = document.createElement('div'); el.id = 'demo-ff'; el.textContent = '⏩ %dx';
                         document.body.appendChild(el); }
        if (!on && el) el.remove();
    }""" % FAST, on)


def pause(page: Page, ms: int) -> None:
    page.wait_for_timeout(ms)


def scroll(page: Page, dy: int, steps: int = 12) -> None:
    """Yumuşak kaydırma: Streamlit kendi kutusunda kaydırır, fare tekerleği onu hareket ettirir."""
    page.mouse.move(700, 450)
    for _ in range(steps):
        page.mouse.wheel(0, dy / steps)
        page.wait_for_timeout(35)


def to_top(page: Page) -> None:
    page.evaluate("document.querySelector('[data-testid=stMain]')?.scrollTo({top: 0})")
    page.wait_for_timeout(300)


def tab(page: Page, name: str) -> None:
    to_top(page)
    page.get_by_role("tab", name=name).click()
    page.wait_for_timeout(900)


def wait_model(page: Page, rec: Recorder, locator, timeout: int = 240_000) -> None:
    rec.fast_start()
    ff_badge(page, True)
    locator.wait_for(timeout=timeout)
    page.wait_for_timeout(500)
    ff_badge(page, False)
    rec.fast_end()


def panel(page: Page):
    return page.locator("[role=tabpanel]:not([hidden])")


def scenario(page: Page, rec: Recorder) -> None:
    caption(page, "Mevzuat Asistanı · Turkish Legal RAG",
            "Citation-grounded RAG over two Turkish laws (657, 6698 KVKK) + the evaluation that measures it")
    pause(page, 2500)
    page.get_by_text("Tabs and RAG stages").click()
    caption(page, "Each tab covers one stage of the RAG pipeline",
            "Chunking → Embedding → Retrieval → Generation → Evaluation")
    pause(page, 3500)
    page.get_by_text("Tabs and RAG stages").click()
    pause(page, 600)

    # 1. Search: yalnızca arama
    tab(page, "Search")
    caption(page, "1 · Search: retrieval only, no LLM", "Dense search with bge-m3 over Qdrant · top 5 law articles")
    box = page.get_by_placeholder("Memur greve katılabilir mi?")
    box.click()
    box.press_sequentially(ASK_QUESTION, delay=28)
    box.press("Enter")
    panel(page).get_by_text("Rank of expected articles").wait_for(timeout=60_000)
    caption(page, "1 · Search: the expected article (KVKK Art. 14) is ranked 2nd, inside the top 5",
            "🎯 marks the article the golden set expects · the top 5 go to the LLM in the next tab")
    pause(page, 2500)
    scroll(page, 450)
    pause(page, 3000)

    # 2. Ask: arama + LLM, kaynak etiketli cevap
    tab(page, "Ask")
    caption(page, "2 · Ask: retrieval → Qwen 2.5 7B → answer with [n] citations",
            "Same question; prompt v2 · the citations are then checked by code")
    q = page.get_by_placeholder("Memurun yıllık izni kaç gündür?")
    q.click()
    q.press_sequentially(ASK_QUESTION, delay=28)
    sel = panel(page).get_by_label("Prompt (answer instructions)")
    sel.click()
    pause(page, 500)
    sel.press_sequentially(ASK_PROMPT, delay=80)   # selectbox aranabilir: yazıp Enter
    sel.press("Enter")
    pause(page, 600)
    page.get_by_role("button", name="Ask", exact=True).click()
    wait_model(page, rec, page.get_by_text("Context given to the model"))
    scroll(page, 520)
    caption(page, "2 · Answer: “No” — cites [K2] = KVKK Art. 14, verification clean",
            "Also shown: the chunking, embedding, collection, retrieval method and prompt behind it")
    pause(page, 4500)
    scroll(page, 380)
    panel(page).locator("[data-testid=stExpander]").filter(has_text="MADDE 14").first.click()
    caption(page, "2 · The 5 articles the model saw — ✅ cited, 🎯 expected",
            "Open any article to read the exact law text the answer is grounded on")
    pause(page, 2500)
    scroll(page, 350)
    pause(page, 3000)

    # 3. Agent: model aracı kendisi seçer (MCP)
    tab(page, "Agent")
    caption(page, "3 · Agent: the model picks its own tools over MCP",
            "Tools: search_mevzuat (search) · get_madde (article text) · query_db (read-only SQL)")
    a = page.get_by_placeholder("657 sayılı kanunda kaç madde var ve 104. madde ne diyor?")
    a.click()
    a.press_sequentially(AGENT_SEARCH, delay=28)
    page.get_by_role("button", name="Run", exact=True).click()
    panel(page).get_by_text("Running tools").wait_for(timeout=30_000)   # önceki sonucun etiketi yakalanmasın
    wait_model(page, rec, panel(page).get_by_text("tool calls").first)
    scroll(page, 420)
    caption(page, "3 · A topic question: the agent chose search_mevzuat, then answered “30 days”",
            "Checked against the agent eval set: expected tool ✅ · expected fact ✅")
    pause(page, 4500)

    to_top(page)
    caption(page, "3 · A multi-step question: count articles (SQL) + read one article",
            "From the agent eval set (8/8 correct tool choice with prompt agent-v2)")
    a.click()
    a.fill("")
    a.press_sequentially(AGENT_MULTI, delay=28)
    page.get_by_role("button", name="Run", exact=True).click()
    panel(page).get_by_text("Running tools").wait_for(timeout=30_000)   # önceki sonucun etiketi yakalanmasın
    wait_model(page, rec, panel(page).get_by_text("tool calls").first)
    panel(page).get_by_text("tool calls").first.click()   # adımları aç: SQL ve madde metni
    pause(page, 800)
    scroll(page, 420)
    caption(page, "3 · query_db → SELECT COUNT(*) …, get_madde → Art. 21, then the answer")
    pause(page, 5000)

    # 4. Comparison: kayıtlı eval sonuçları
    tab(page, "Comparison")
    caption(page, "4 · Comparison: 20 eval runs on the same 100-question golden set",
            "Change one axis at a time · ★ best value")
    scroll(page, 520)
    pause(page, 3500)
    for view, cap, sub in [("Chunking", "4 · Chunking strategy × retrieval method (Recall@5)",
                            "Structural (one article per chunk) vs fixed-size vs semantic"),
                           ("Embedding model", "4 · bge-m3 vs Bilge-embedding-1B (Turkish)",
                            "Same chunks; Bilge is ahead at R@1 for all four methods")]:
        panel(page).locator("[data-testid=stButtonGroup]").get_by_text(view, exact=True).click()
        caption(page, cap, sub)
        pause(page, 900)
        if view == "Embedding model":
            panel(page).locator("[data-testid=stButtonGroup]").get_by_text("R@1", exact=True).click()
        pause(page, 3800)

    # 5. Soru seti ve dil
    tab(page, "Question set")
    caption(page, "5 · Question set: 100 questions from official FAQ sources",
            "Each question's difficulty is derived from how every run ranked it")
    pause(page, 1500)
    scroll(page, 600)
    pause(page, 3000)
    to_top(page)
    page.get_by_text("TR", exact=True).first.click()
    caption(page, "UI in English or Turkish · questions, answers and law text stay Turkish")
    pause(page, 3000)
    page.get_by_text("EN", exact=True).first.click()
    caption(page, "github.com/CemTitor/turkish-legal-rag-eval",
            "Fully local: Ollama · Qdrant · FastAPI · MCP · Streamlit · Docker Compose")
    pause(page, 3500)


def encode(rec: Recorder, out: Path, ffmpeg: str, gif_width: int) -> None:
    """Kareleri süreleriyle (hızlandırılmış bölümler kısaltılarak) MP4'e, oradan GIF'e çevirir."""
    tmp = Path(tempfile.mkdtemp())
    frames = rec.frames + [(time.time(), rec.frames[-1][1])]
    lines = []
    for i, ((t0, data), (t1, _)) in enumerate(zip(frames, frames[1:])):
        (tmp / f"{i:05d}.jpg").write_bytes(data)
        lines += [f"file '{i:05d}.jpg'", f"duration {max(t1 - t0, 0.001) / rec.speed(t0):.4f}"]
    lines.append(f"file '{len(frames) - 2:05d}.jpg'")
    (tmp / "list.txt").write_text("\n".join(lines))
    mp4, gif = out.with_suffix(".mp4"), out.with_suffix(".gif")
    run = lambda *a: subprocess.run([ffmpeg, "-y", "-loglevel", "error", *a], check=True)
    run("-f", "concat", "-safe", "0", "-i", str(tmp / "list.txt"), "-vf", "fps=30,scale=trunc(iw/2)*2:trunc(ih/2)*2",
        "-c:v", "libx264", "-pix_fmt", "yuv420p", "-crf", "20", "-movflags", "+faststart", str(mp4))
    run("-i", str(mp4), "-vf", f"fps=8,scale={gif_width}:-1:flags=lanczos,split[a][b];"
        "[a]palettegen=max_colors=128:stats_mode=diff[p];[b][p]paletteuse=dither=bayer:bayer_scale=4:diff_mode=rectangle",
        str(gif))
    shutil.rmtree(tmp)
    for p in (mp4, gif):
        print("->", p, f"{p.stat().st_size / 1e6:.1f} MB")


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--url", default="http://localhost:8501")
    ap.add_argument("--out", default=str(OUT / "demo"))
    ap.add_argument("--gif-width", type=int, default=960)
    a = ap.parse_args()
    import imageio_ffmpeg
    with sync_playwright() as p:
        browser = p.chromium.launch()
        page = browser.new_page(viewport={"width": 1440, "height": 900}, device_scale_factor=2, color_scheme="dark")
        page.goto(a.url)
        page.get_by_role("tab").first.wait_for()
        page.add_style_tag(content=HIDE_CHROME + OVERLAY_CSS)
        page.wait_for_timeout(1500)
        rec = Recorder(page, max_w=1920)
        try:
            scenario(page, rec)
        finally:
            rec.stop()
            browser.close()
    print(f"{len(rec.frames)} kare")
    encode(rec, Path(a.out), imageio_ffmpeg.get_ffmpeg_exe(), a.gif_width)


if __name__ == "__main__":
    main()
