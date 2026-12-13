# API, seed ve Streamlit arayüzü aynı imajı kullanır; hangisinin çalışacağını compose'daki
# `command` belirler. Reranker (torch, ~2 GB) imaja girmez: dense, bm25 ve hybrid çalışır.
FROM python:3.12-slim

COPY --from=ghcr.io/astral-sh/uv:0.9 /uv /usr/local/bin/uv
ENV UV_COMPILE_BYTECODE=1 UV_LINK_MODE=copy UV_PROJECT_ENVIRONMENT=/opt/venv \
    PATH="/opt/venv/bin:$PATH" PYTHONUNBUFFERED=1

WORKDIR /app

# Önce yalnızca bağımlılıklar: kod değişince bu katman önbellekten gelir.
COPY pyproject.toml uv.lock ./
RUN uv sync --frozen --no-dev --group ui --no-install-project

COPY app ./app
COPY scripts ./scripts
COPY ui ./ui
COPY prompts ./prompts
COPY eval ./eval
COPY results ./results
COPY data/raw ./data/raw

EXPOSE 8000 8501
CMD ["uvicorn", "app.api:app", "--host", "0.0.0.0", "--port", "8000"]
