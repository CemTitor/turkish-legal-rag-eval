import app.embed as E


def test_model_for_collection():
    assert E.model_for("mevzuat_bilge").startswith("hf:")
    assert E.model_for("mevzuat_clean") == E.settings.embed_model
    assert E.model_for("bilinmeyen") == E.settings.embed_model


def test_routing_and_query_prompt(monkeypatch):
    calls = []
    monkeypatch.setattr(E, "_embed_ollama", lambda m, t, b: calls.append(("ollama", m, t)) or [[0.0]] * len(t))
    monkeypatch.setattr(E, "_embed_hf", lambda m, t, k: calls.append(("hf", m, k)) or [[0.0]] * len(t))
    E.embed(["soru"], "mevzuat_clean", kind="query")
    E.embed(["soru"], "mevzuat_bilge", kind="query")
    assert calls[0][0] == "ollama" and calls[0][2] == ["soru"]   # bge-m3: talimat yok
    assert calls[1] == ("hf", "BILGEM-AI/Bilge-embedding-1B", "query")
    assert E.BILGE_QUERY.startswith("Yönerge:") and E.BILGE_QUERY.endswith("Sorgu: ")


def test_labels_for_ui():
    from app.config import chunking_for
    assert E.embed_label("mevzuat_bilge") == "Bilge-embedding-1B (Hugging Face)"
    assert E.embed_label("mevzuat_clean") == f"{E.settings.embed_model} (Ollama)"
    assert chunking_for("mevzuat_bilge") == chunking_for("mevzuat_clean") == "madde"
    assert chunking_for("mevzuat_fixed").startswith("sabit")
