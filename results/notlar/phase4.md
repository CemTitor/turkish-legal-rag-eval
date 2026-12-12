# Faz 4 notları

Çalıştırmalar: yeni golden set (`phase4_g100_dense`, `phase4_g100_bm25`, `phase4_g100_hybrid`, `phase4_g100_dense_rerank`, `phase4_g100_hybrid_rerank`), cevap eval'i ve hakem (`phase4_g100_answers_dense_v2`: `judge*` v1, `judge*_v2`), parçalama karşılaştırması (`phase4_g100_chunk_{fixed,semantic}_{dense,bm25,hybrid,dense_rerank}`, `phase4_v1_chunk_*_dense`, `phase4_hard_chunk_*_dense`)

- Bugün ne eklendi:
  - İnternet kaynaklı 100 soruluk yeni golden set (`eval/golden.jsonl`, hash `7159cb6dd5`); eski 40 soru `golden_v1` olarak kaldı
  - LLM hakem (`scripts/run_judge.py`, `qwen2.5:14b`): answer correctness, faithfulness, citation precision. `/ask`'te `verify_citations` ile atıf kontrolü
  - Hakem prompt v2: önce beklenen ve cevaptaki ana hüküm yazılıyor, sonra karar; yeni boyut answer relevance; alan adları İngilizce (eski anahtarlar `app/metric_keys.py` ile okunuyor)
  - Human evaluation: 10 kararlık katmanlı örnek (`human_labels.jsonl`); ikinci hakem olarak Claude Opus 5.5 ile 87 cevabın etiketlenmesi (`claude_labels.jsonl`)
  - CI: GitHub Actions'ta birim testler ve retrieval kapısı (Recall@10 referanstan 1 sorudan fazla düşerse PR kırmızı); demo PR'da kasıtlı bozma yakalandı
  - Parçalama stratejileri (`app/chunking.py`): sabit boyut + örtüşme ve anlamsal; ayrı koleksiyonlar, çok maddeli parça için eval kuralı
- Neyi iyileştirdi / neyi bozdu:
  - Yeni sette yöntem sırası değişmedi: dense + reranker en iyi (R@5 0.985), hibrit dense'i geçmedi
  - Hakem v1 kod kontrolünden temiz geçen yanlışları yakaladı (h02 ve golden'da 4 cevap), ama "kısmen"e cömertti: v1 elle kontrolünde kv05 (konu dışı) ve dm46 (evet/hayır ters) kısmen almıştı
  - Hakem v2 daha sıkı: aynı 100 cevapta answer correctness 0.68 → 0.55, incorrect 4 → 16. İnsanla uyum 5/10 → 8/10. İlk v2 taslağı dört kusur gösterdi (şablon gerekçe, atıf biçimi için incorrect, sorulmayan ayrıntı için partial, başka kanun cevabını konu dışı saymama), prompt'ta düzeltildi
  - İkinci hakemle 69/87 uyum: incorrect kararları güvenilir, partial kararları gürültülü (17 ayrılığın hepsi partial'dan)
  - Parçalamada sabit boyut dense R@5'te önde (0.955 / 0.940 / 0.925), ama fark çok maddeli parça kuralından geliyor; eski sette ve zor sette madde önde. Madde varsayılan kaldı
- Dikkat çeken soru:
  - kv48: KVKK Kurulunun nasıl toplandığı sorulmuş, cevap Kamu İhale Kurulunun kuralını veriyor. Hakem aynı kelimeleri görünce bunu konu dışı saymadı (kv30 da aynı tür). Hakem 100 cevapta hiç off_topic vermedi
  - kv27: cevap doğru ("ücretsiz, maliyet gerekirse ücret alınabilir"), hakem istisnayı eksik sayıp incorrect verdi; 14B hakem uzun cevapta var olanı göremeyebiliyor
- Yarın denenecek:
  - Faz 5: Docker Compose + seed script, `/documents` + `/ingest`
  - 4.6'nın cevap kısmı ve 4.9 güven puanı kesildi (PLAN, Kesilenler)
