# Mevzuat Asistanı: Plan

**Hedef:** RAG, MCP/agent ve değerlendirme tekniklerini tek projede gösteren, ölçümlü ve çalışan bir proje.
**Durum işaretleri:** ✅ bitti · 🔄 sırada · ⬜ başlamadı · ⛔ kesildi

## Genel bakış

| Faz | Tema | Çıktı | Durum |
|---|---|---|---|
| 1 | RAG temeli | Madde bazlı parçalama, bge-m3 + Qdrant, dense arama, eval runner | ✅ |
| 2 | Arama kalitesi + cevap | Dipnot temizliği, BM25 + RRF hibrit, reranker, `/ask`, citation doğrulama, prompt v1 → v2 → v3 | ✅ |
| 3 | MCP ve agent | TypeScript MCP sunucusu, agent, salt-okunur SQL aracı + guardrail | ✅ |
| 4 | Ölçüm | 100 soruluk golden set, parçalama karşılaştırması, LLM hakem + human evaluation + ikinci hakem, CI regresyon kapısı | ✅ |
| 5 | Dağıtım + hazırlık | Sadeleştirme, Docker Compose + seed script, embedding karşılaştırması, README, sözlük | ✅ |

Sonuçlar [README.md](README.md#sonuçlar) ve [results/README.md](results/README.md) içinde. Bütün ölçümler aynı 100 soruluk setle (`eval/golden.jsonl`) yapılır.

## Akış

```
Soru → /ask (FastAPI)
        └─ Arama: madde | sabit | anlamsal parçalar × dense · bm25 · hybrid (RRF) · *_rerank (top 20 → top 5)
             → Qwen (prompt v1) → Cevap + [K1]..[K5] kaynaklar
             → Citation doğrulama (kodla) + atıf doğrulama (LLM hakem, isteğe bağlı)
Agent (MCP client) ──→ MCP server (TS): search_mevzuat · get_madde · query_db (sadece SELECT)
```

## Faz 5: Dağıtım ve hazırlık ✅

| # | İş | Bitti sayılır |
|---|---|---|
| 5.0 ✅ | **Sadeleştirme:** korpus iki kanuna (657, 6698), ölçüm tek sete (100 soru) indirildi; eski setler (`golden_v1`, zor set, uydurma tuzakları) ve sonuçları kaldırıldı. Bütün ölçümler yeni korpusla yeniden koşuldu: 3 parçalama × 5 arama, prompt v1/v2/v3, hakem v2, agent v1/v2, CI referansı | README'de dört tablo (parçalama × arama, prompt, hakem, agent); her tablo aynı set ve korpusla |
| 5.1 ✅ | **Docker Compose:** API, Qdrant ve Streamlit arayüzü tek komutla ayağa kalkar (Ollama host'ta). **Seed script** korpusu indeksler: inceleyen kişi `docker compose up` ve tek komutla sistemi deneyebilir | Temiz bir makinede `docker compose up` + seed ile `/ask` ve arayüz çalışıyor; README'de adımlar |
| 5.8 ✅ | **Embedding karşılaştırması:** Bilge-embedding-1B (TÜBİTAK BİLGEM, Türkçe) ile bge-m3 aynı madde parçalarında, dense / hibrit / reranker'lı | README'de tablo; varsayılan değişip değişmeyeceği gerekçeli |
| 5.5 ✅ | **README**: sayılar önce, "işe yaramayanlar" ve "bilinçli olarak yapılmayanlar" | 1 dakikada proje anlaşılıyor |
| 5.6 ✅ | `SOZLUK.md` son tekrar | Hiçbir terimde takılmıyorum |

## Kesilenler ⛔

Bilinçli olarak yapılmayan işler, gerekçesiyle.

| # | İş | Gerekçe | Karar |
|---|---|---|---|
| 4.5 | Model karşılaştırması (Qwen2.5 · Llama 3.1 8B) | Projenin hedeflediği iki kapsamda (retrieval eval ve hibrit aramalı RAG) model karşılaştırması yok. Her model GB'larca indirme ve 100 soruda uzun eval demek | 2026-12-11 |
| 4.8 | nDCG@k | Denendi, ölçüldü, kaldırıldı: soruların 96/100'ü tek maddelik; tek maddeli soruda nDCG, MRR'ın yumuşak hali ve yöntem sıralaması değişmedi | 2026-12-11 |
| 4.6 (cevap kısmı) | Parçalama stratejilerinde cevap üretip hakemle puanlamak | Retrieval kısmı kazananı belirlemedi, madde varsayılan kaldı; üç stratejide cevap + hakem (~2 saat × 2) yeni bir karar üretmeyecekti | 2026-12-12 |
| 4.9 | Güven puanı ve eşik altında cevap vermeme (abstention) | Coverage ve completeness her `/ask`'e hakem çağrısı (+20-30 sn) ekliyor, hakemin partial kararları gürültülü; eşik için 30-40 yeni cevapsız soru ve ayrı set gerekiyordu | 2026-12-12 |
| 5.2–5.4 | Kubernetes (Deployment, PersistentVolume, HPA, NetworkPolicy) | Docker Compose (5.1) inceleyen kişinin sistemi tek komutla kaldırması için yeterli; tek makinede çalışan demo için Kubernetes yeni bir şey ölçmüyor | 2026-12-10 |
| 5.7 | Belge yükleme API'si (`GET /documents`, `POST /ingest`) | Belge yükleme komut satırından (`scripts/ingest.py`) yapılabiliyor; API'den yüklemek projenin iki hedefine (eval, hibrit RAG) yeni bir ölçüm eklemiyor | 2026-12-13 |
| — | Eski soru setleri (`golden_v1` 40 soru, zor set 10 soru, uydurma tuzakları 8 soru) ve 4734, 4982 kanunları | Sonuçlar tek set ve tek korpusla karşılaştırılabilir olsun diye kaldırıldı; 100 soruluk set yalnızca 657 ve 6698'i kapsıyor | 2026-12-13 |
