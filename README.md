# turkish-legal-rag-eval

**Türk mevzuatı üzerinde hibrit aramalı, kaynak gösteren RAG asistanı ve onu ölçen eval altyapısı.**

*A citation-grounded RAG assistant over Turkish law with hybrid search, and the evaluation harness that measures it: retrieval, generation, LLM-as-a-judge and agent tool use on a 100-question golden set, including TÜBİTAK BİLGEM's Turkish embedding model Bilge-embedding-1B against bge-m3.*

**Canlı demo (live demo): [turkish-legal-rag.streamlit.app](https://turkish-legal-rag.streamlit.app)**: kayıtlı eval sonuçları (Comparison, Eval results, Question set). Canlı soru-cevap (Ask, Search, Agent) yerel model istediği için orada çalışmaz; yerelde [Docker Compose ile](#docker-ile-denemek-tek-komut) açılır.

- **RAG:** 2 kanun (657 Devlet Memurları, 6698 KVKK), üç parçalama (chunking) stratejisi (madde bazlı / structural (her kanun maddesi bir parça), sabit boyut / fixed-size, anlamsal / semantic), iki embedding modeli (bge-m3 ve TÜBİTAK BİLGEM'in Türkçe modeli [Bilge-embedding-1B](https://huggingface.co/BILGEM-AI/Bilge-embedding-1B)), dense + BM25 + RRF hibrit arama (hybrid search), cross-encoder reranker, her iddiaya `[K1]` atıfı (citation) ve kodla atıf doğrulama, kanıt yoksa "bilmiyorum" (refusal).
- **Eval:** 100 soruluk golden set, gerçek soru-cevap kaynaklarından (KVKK Kurumu'nun *100 Soruda KVKK* kitapçığı, Akdeniz Üniversitesi 657 eğitim soruları, memurlar.net izin rehberi), cevaplar kanun metnine göre kontrol edildi ([eval/README.md](eval/README.md)); arama / retrieval (Recall@k, MRR), cevap üretimi / generation (ret, atıf hatası) ve LLM hakem (LLM-as-a-judge: answer correctness, faithfulness, citation precision) ölçümü; hakem insanla (human evaluation) ve ikinci bir hakemle (second judge) denetleniyor; CI'da arama regresyon kapısı (regression gate).
- **Servis:** FastAPI (`/ask`, `/search`, `/metrics`), TypeScript MCP sunucusu + agent, salt-okunur SQL aracı, Streamlit arayüzü. Her şey yerelde (Ollama, Qdrant).

![Arayüz tanıtımı: aynı soru Search, Ask ve Agent sekmelerinde; ardından Comparison ve Question set](docs/demo.gif)

https://github.com/user-attachments/assets/32e819df-51cc-40b0-84cb-632e297ccf6c


*Arayüz tanıtımı (~1,5 dk; model beklemeleri 6x hızlı, ekranda ⏩): aynı KVKK sorusu önce Search'te (yalnızca arama), sonra Ask'te (arama + LLM, kaynaklı cevap); Agent'ta eval setinden iki soru (tek araç, SQL + madde metni); sonra Comparison ve Question set. Net sürüm: [docs/demo.mp4](docs/demo.mp4). Yeniden üretmek: `scripts/demo_video.py`.*

Amaç sadece çalışan bir demo değil: her tekniğin (parçalama, hibrit arama, reranker, embedding modeli, prompt sürümü) arama ve cevap kalitesine **ne kadar** katkı yaptığını aynı soru setiyle ölçmek.

**Öne çıkanlar (highlights, 100 soru):**

| Ne ölçüldü | Sonuç |
|---|---|
| Arama, doğru madde ilk 5'te (Recall@5) | dense 0.925 → reranker ile **0.985** |
| Türkçe embedding: Bilge-embedding-1B (TÜBİTAK BİLGEM) / bge-m3, aynı parçalarla | Bilge reranker'sız R@5 **0.980** (bge-m3 0.925; KVKK sorularında 0.90 → 0.98); R@1'de dört arama yönteminin dördünde de önde (dense 0.78 → **0.82**); reranker eklenince fark kapanıyor |
| Hibrit arama (BM25 + dense) | dense'i **geçmedi** (0.915) |
| Cevap doğruluğu / answer correctness (LLM hakem / ikinci hakem) | **0.61 / 0.69**; cevap verilen sorularda 0.66 / 0.74 |
| Faithfulness / citation precision (LLM hakem) | **0.93 / 0.83**: iddiaların %93'ü bağlamda var, atıfların %83'ü gösterdiği maddece destekleniyor |
| Hata nerede: arama mı, üretim mi (retrieval vs generation failure) | Doğru olmayan cevapların **%88'inde doğru madde bağlamdaydı**: darboğaz arama değil, 7B model |
| Kod kontrolünün (rule-based check) kaçırdığı yanlış | 15 yanlış cevabın 9'u kod kontrolünden temiz geçiyor; hakem yakalıyor |
| Agent, doğru araç seçimi (tool selection) + tam bilgi | **8 / 8** (agent-v2), 7 / 8 (agent-v1) |
| CI kapısı (regression gate) | Recall@10 1 sorudan fazla düşerse PR kırmızı |

![Ask sekmesi: soru, kaynak etiketli cevap, kod doğrulaması ve modele verilen 5 madde](docs/ask_answer.png)

*Streamlit arayüzü (EN; sorular, cevaplar ve kanun metni Türkçe): "Veri sorumlusuna başvurmadan doğrudan Kurula şikâyette bulunulabilir mi?" sorusuna cevap `[K2]` ile beklenen maddeye (6698 MADDE 14) atıf yapıyor, kod doğrulaması temiz; altta cevabın hangi parçalama, embedding, koleksiyon, arama yöntemi ve prompt ile üretildiği. Burada prompt v2 seçili: varsayılan v1 bu soruya yanlışlıkla "Evet" diyor (iki hakem de incorrect).*

## Sonuçlar (results)

Bütün tablolar aynı 100 soruyla (`eval/golden.jsonl`, hash `7159cb6dd5`) ölçüldü. Ayrıntı ve köken (soru kaynağı) kırılımı: [results/README.md](results/README.md).

### 1. Parçalama (chunking) × arama yöntemi (retrieval method)

Recall@5 / MRR. LLM bağlamda (context) ilk 5 parçayı gördüğü için en önemli sayı Recall@5.

| Parçalama | Dense | BM25 | Hibrit (RRF) | Dense + reranker | Hibrit + reranker |
|---|---|---|---|---|---|
| Madde bazlı / structural (643 parça) | 0.925 / 0.863 | 0.795 / 0.661 | 0.915 / 0.784 | **0.985** / 0.902 | **0.985** / 0.903 |
| Sabit boyut / fixed-size, 800 karakter (768) | 0.960 / 0.860 | 0.845 / 0.723 | 0.945 / 0.851 | **0.985 / 0.935** | 0.970 / 0.927 |
| Anlamsal / semantic (535) | 0.945 / 0.850 | 0.825 / 0.697 | 0.915 / 0.816 | 0.970 / 0.913 | 0.965 / 0.919 |

- **Reranker (yeniden sıralama) en büyük kazanç:** üç stratejide de R@5 0.97-0.985'e, R@1 0.78'den 0.83-0.88'e çıkıyor.
- **Hibrit dense'i geçmedi:** üç stratejide de BM25 eklemek dense'ten kötü. Sorular günlük dilde, kanun resmi dilde: "Kamu kurumları KVKK'yı ihlal ederse ne olur?" sorusunun cevabı 18. maddede "eylemlerin kamu kurum ve kuruluşları ... bünyesinde işlenmesi hâlinde ... disiplin hükümlerine göre işlem yapılır" diye geçiyor. Dense bu maddeyi 1. sırada buluyor, BM25 ilk 10'da bulamıyor, hibrit 3. sıraya düşürüyor. BM25 tek başına R@5 0.795'te kaldığı için RRF iyi sıralamayı zayıf listeyle eşit ağırlıkta karıştırıp bozuyor. Hibrit, ürün kodu, hata kodu gibi birebir terimlerin belirleyici olduğu teknik belgelerde kazanır; bu veride sorudaki kelime çoğu zaman metinde yok.
- **Sabit boyut biraz önde, ama kural yüzünden:** bir sabit parça birden çok maddeyi kapsayabiliyor ve kapsadığı her madde isabet sayılıyor. İlk 5 sırada sabit parça 6.0, anlamsal 7.0, madde 4.3 madde kapsıyor. Yalnızca parçanın ilk maddesi sayılırsa dense R@5: madde 0.925, sabit 0.755, anlamsal 0.765. **Karar:** varsayılan madde + dense (kesin "MADDE X" atıfı yalnızca onunla mümkün); reranker seçenek olarak açık.

![Comparison sekmesi, Chunking görünümü: parçalama × arama yöntemi, Recall@5; en iyi hücre ★](docs/compare_chunking_r5.png)

*Arayüzün Comparison sekmesi: aynı tablo; bir eksen değişirken diğerleri sabit (arama yöntemi, parçalama ya da embedding modeli). Yukarıda Chunking görünümü, R@5; aşağıda Retrieval method görünümü (madde + bge-m3 sabit, dört metrik).*

![Comparison sekmesi, Retrieval method görünümü: madde + bge-m3 ile beş arama yöntemi, R@1 / R@5 / R@10 / MRR](docs/compare_method.png)

### 1b. Embedding modeli: bge-m3 / Bilge-embedding-1B

Aynı madde bazlı parçalar (643, `mevzuat_clean` ile aynı parçalama), yalnızca embedding modeli değişiyor. [Bilge-embedding-1B](https://huggingface.co/BILGEM-AI/Bilge-embedding-1B) TÜBİTAK BİLGEM'in Türkçe modeli (1.3B parametre, 2048 boyut); soruyu bir talimat önekiyle (instruction prefix), maddeyi düz metin olarak kodluyor.

| Embedding | Dense R@1 | Dense R@5 | Dense MRR | Dense + reranker R@5 / MRR | 100 soru (dense) |
|---|---|---|---|---|---|
| bge-m3 (Ollama) | 0.780 | 0.925 | 0.863 | **0.985** / 0.902 | 7.6 sn |
| Bilge-embedding-1B (MPS) | **0.820** | **0.980** | **0.899** | 0.975 / **0.905** | 12.8 sn |

- **Bilge tek başına reranker'a yaklaşıyor:** dense R@5 0.925 → 0.980; bge-m3 + reranker 0.985, ama soru başına ~2 sn yerine ~0.13 sn.
- **Kazanç KVKK sorularında:** KVKK R@5 0.90 → 0.98; bge-m3'ün kaçırdığı "Kurul kaç üyeden oluşur" (sıra 11 → 1) ve "Kurumun gelirleri" (18 → 1) ilk sıraya çıkıyor. 657 sorularında fark yok (0.973).
- **R@1'de dört yöntemin dördünde de Bilge önde:** dense 0.780 → 0.820, hybrid 0.665 → 0.725, dense + reranker ve hybrid + reranker 0.830 → 0.840. Doğru madde daha sık ilk sırada geliyor.

![Comparison sekmesi, Embedding model görünümü: aynı madde parçalarıyla bge-m3 / Bilge-embedding-1B, R@1](docs/compare_embedding_r1.png)

- **Reranker'dan sonra R@5 farkı kalmıyor:** iki model de 0.975-0.985. Hibritte de Bilge önde değil (R@5 0.905 / 0.915).
- **Varsayılan bge-m3 kaldı:** Bilge Ollama'da yok, erişimi lisans onayı ve Hugging Face girişi istiyor, 2.5 GB ve torch gerektiriyor; Docker imajına girmiyor. Koleksiyon `mevzuat_bilge` olarak seçilebilir.

### 2. Cevap üretimi (generation): prompt v1 / v2 / v3

Aynı arama (madde + dense), aynı model (`qwen2.5:7b-instruct`); yalnızca sistem prompt'u değişiyor. Ölçüm kodla (rule-based).

| Prompt | Cevap verdi | Yanlış ret / false refusal (model) | Yanlış ret (arama) | Çelişkili | Atıf hatası (citation error) | Beklenen maddeye atıf |
|---|---|---|---|---|---|---|
| v1: yalnızca bağlam, her iddiaya atıf | **93** | **4** | 3 | 5 | **6** | 68 / 93 |
| v2: günlük dili kanun diline eşle, benzer kelime yetmez | 87 | 9 | 4 | **4** | 7 | 70 / 87 |
| v3: v2 + atıf biçimi ve ret kuralları ayrıntılı | 90 | 7 | 3 | 7 | 7 | 71 / 90 |

- **v2'nin katı ret kuralı bu sette pahalı:** "benzer kelime geçmesi yetmez, reddet" kuralı, v1'in cevapladığı 7 soruyu reddetti, 6'sında doğru madde bağlamdaydı (ör. "Memurlar ticaret yapabilir mi?", "Kullanılmayan yıllık izin devreder mi?").
- **v3 bir şeyi düzeltmeden yenisini bozdu:** v2'den az ret, ama en çok çelişkili cevap. 7B modelde her yeni kural başka bir yerde hata doğuruyor.
- **Hakem v1'i öne koyuyor:** answer correctness v1 0.61, v2 0.56; cevaplananda neredeyse eşit (0.66 / 0.64). Fark retten geliyor: v2'nin fazladan reddettiği 7 soruya v1 cevap verdi, bunların 2'si correct, 3'ü partial, 2'si incorrect. Yani katı kural 2 yanlış cevabı engelliyor, 5 doğru ya da yarı doğru cevabı da engelliyor. Bedeli citation precision'da küçük bir düşüş (0.86 → 0.83).
- **İkinci hakem de aynı yönde:** v1 0.69, v2 0.64; cevaplananda eşit (0.74 / 0.74). İki hakem de v1'i önde bulduğu için **varsayılan prompt v1**. v1'in bilinen zaafı: 2 soruda cevap yalnızca `[1]`, 2 soruda yer yer Çince; kod kontrolü bunları yakalamıyor (atıf geçerli görünüyor).

### 3. Cevap doğruluğu: LLM hakem (LLM-as-a-judge)

Hakem `qwen2.5:14b-instruct` (prompt `judge/v2`), cevaplar madde + dense ile.

| | Answer correctness | Cevaplananda | Answer relevance | Faithfulness | Citation precision |
|---|---|---|---|---|---|
| Hakem (Qwen 14B), prompt v2 cevapları | 0.56 | 0.64 | 0.97 | 0.93 | 0.86 |
| Hakem (Qwen 14B), prompt v1 cevapları | 0.61 | 0.66 | 0.96 | 0.93 | 0.83 |
| İkinci hakem (Claude Opus 5.5), prompt v2 cevapları | 0.64 | 0.74 | – | – | – |
| İkinci hakem (Claude Opus 5.5), prompt v1 cevapları | 0.69 | 0.74 | – | – | – |

Prompt v2 ile 100 sorunun 40'ı correct, 32'si partial, 15'i incorrect, 13'ü ret; v1 ile 43 / 35 / 14 / 7 (dm02'de v1 yalnızca `[1]` yazdı, hakem etiket veremedi; skor 99 soru üzerinden). Aşağıdaki notlar v2 cevapları üzerine.

- **Kod kontrolünün (rule-based check) kaçırdığını hakem yakalıyor:** 15 incorrect cevabın 9'u kod kontrolünden hiçbir hata, uyarı ya da çelişki işareti almadan geçiyor: atıf geçerli, içerik yanlış. Örnek: "Memur tüketim kooperatifinin yönetim kurulunda görev alabilir mi?" sorusuna cevap "alamaz" diyor, doğrusu "alabilir" (yasağın istisnası).
- **Hakemi denetlemek (judge validation):** 87 cevabın hepsi ikinci bir hakemle yeniden etiketlendi. İki hakem 66/87 kararda aynı. Hakemin incorrect dediği 15 cevabın 12'sinde ikinci hakem de incorrect diyor. Ayrışma partial'da toplanıyor: hakemin partial dediği 32 cevabın 15'ini ikinci hakem correct buluyor (sorulmayan ikincil bir ayrıntı eksik diye partial). Hakem skoru biraz katı; yanlış cevabı yakalamada güvenilir.
- **Zayıf köken:** memurlar.net izin soruları (10 soru) v2 ile 0.25, bunların 5'i ret; v1 ile 0.45 (3 ret).

### 3b. Hata nerede: arama mı, üretim mi? (retrieval vs generation failure)

Doğru olmayan her cevapta beklenen madde, modelin gördüğü ilk 5 parçada var mıydı? Varsa hata üretimde, yoksa aramada.

| Prompt v1 cevapları | Arama hatası (madde bağlamda yok) | Üretim hatası (madde bağlamda) |
|---|---|---|
| Incorrect | 2 | 12 |
| Partial | 2 | 33 |
| Ret | 3 | 4 |
| **Toplam** | 7 | **49 (%88)** |

- **Darboğaz model:** arama iyileştirmesi (reranker R@5 0.925 → 0.985) en fazla 7 cevabı düzeltebilir; kalan 49'u model doğru maddeyi görüp yanlış ya da eksik cevapladı. Bir sonraki adım arama değil, daha güçlü bir cevap modeli.
- **İkinci hakemle de aynı sonuç** (%82), prompt v2 ile de (%88). Ayrıntı ve v2 tablosu: [results/README.md](results/README.md#3-cevap-doğruluğu-llm-hakem).

### 4. Agent (MCP üzerinden araç seçimi / tool calling)

8 çok adımlı soru (`eval/agent.jsonl`): sayma (SQL), madde metni ve arama araçlarından ikisini birlikte gerektiren sorular. Ölçüm kodla.

| Sistem prompt'u | Doğru araç | Tam bilgi | İkisi de |
|---|---|---|---|
| agent-v1: araç listesi + genel kurallar | 7 / 8 | 7 / 8 | 7 / 8 |
| agent-v2: soruyu parçala, sayı/tarihi yalnızca araçtan al, hatada aynı aracı düzelt | **8 / 8** | **8 / 8** | **8 / 8** |

v1'in kaçırdığı a03 ("KVKK hangi yıl kabul edildi ve 11. maddeye göre haklar nelerdir?"): SQL'i hiç çağırmadan tek aramayla cevapladı, kabul yılı eksik kaldı. Uyarı: a04'te iki sürüm de doğru kanunu tarih yerine kanun numarasının metin sıralamasıyla buldu; kod cevaptaki bilgiyi kontrol ediyor, akıl yürütmeyi değil (ayrıntı results/README).

### CI regresyon kapısı (regression gate)

Her PR'da korpus sıfırdan indekslenip 100 soru dense aramayla koşuluyor; Recall@10 referanstan 1 sorudan fazla düşerse PR kırmızı. Kasıtlı kötü bir değişiklik (parçayı 200 karakterde kesmek) yakalandı ([demo PR](https://github.com/CemTitor/turkish-legal-rag-eval/pull/1)).

### İşe yaramayanlar (what did not work)

- **Hibrit arama (BM25 + dense, RRF):** üç parçalama stratejisinde de dense'in altında.
- **Anlamsal parçalama:** sabit boyuttan iyi değil, madde bazlıdan da kesin atıf avantajını götürüyor.
- **Prompt v3:** ret kurallarını ayrıntılandırmak yanlış reti azaltmadı, çelişkili cevabı artırdı.
- **Prompt v2'nin katı ret kuralı:** bu sette v1'den 6 soru fazla reddediyor ve iki hakemde de v1'in gerisinde.

### Bilinçli olarak yapılmayanlar (out of scope)

LLM karşılaştırması (Qwen / Llama), nDCG, güven puanı (abstention), parçalamanın cevap tarafı, Kubernetes ve belge yükleme API'si; gerekçeleri [PLAN.md](PLAN.md#kesilenler-).

## Sonuç (conclusion)

- **Arama çözülmüş durumda, darboğaz üretim:** reranker ile Recall@5 0.985: beklenen maddeler neredeyse her soruda modelin gördüğü ilk 5 parçada. Doğru olmayan cevapların %88'inde model doğru maddeyi gördü ve yine de yanlış ya da eksik cevapladı. Arama tarafında kazanılacak en fazla 7 cevap var.
- **Tekniklerin değeri veriye bağlı:** hibrit arama genel bir iyileştirme değil; günlük dille sorulan, resmi dille yazılmış metinde dense'in gerisinde kaldı. Türkçe embedding modeli (Bilge) R@1'i yükseltti, ama reranker eklenince fark kapandı.
- **Kod kontrolü yetmez, hakem de denetlenmeli:** atıf biçimi doğru, içeriği yanlış cevapları yalnızca LLM hakem yakaladı; hakemin kendisi ikinci bir hakemle karşılaştırıldı (66/87 aynı karar, yanlışı yakalamada tutarlı).
- **7B modelde prompt mühendisliği sınırlı:** her yeni kural (v2, v3) bir hatayı azaltıp başka bir hatayı artırdı; en sade prompt (v1) iki hakemde de önde.
- **Sıradaki adım:** daha güçlü bir cevap modeli (14B+ ya da API modeli) aynı eval setiyle ölçülmeli; arama, değerlendirme ve CI kapısı bunun için hazır.

## Mimari (architecture)

```
Soru → /ask (FastAPI)
        └─ Arama   varsayılan: madde parçaları + dense (bge-m3 + Qdrant) → ilk 5 parça
                   seçenek:   bm25 · hybrid (RRF) · dense_rerank · hybrid_rerank; sabit / anlamsal koleksiyonlar
             → LLM (qwen2.5:7b, prompt v1) → Cevap + [K1]..[K5] kaynak etiketleri
             → Doğrulama (kodla): citation hatası / uyarı, ret, çelişkili cevap
             → (isteğe bağlı) LLM hakem (qwen2.5:14b): her atıf kaynağı destekliyor mu
Agent (MCP client) ──→ MCP server (TS, stdio): search_mevzuat · get_madde · query_db (sadece SELECT)
```

Parçalama ve maddelerin embedding'i indekslemede bir kez yapılır (`scripts/ingest.py` → Qdrant). Arayüzün her sekmesi akışın bir ya da birkaç aşamasını gösterir:

![Arayüzün tamamı: sekmeler, her birinin RAG aşaması ve Agent sekmesi](docs/ui_overview.png)

## Teknolojiler (tech stack)

| Alan | Kullanılan |
|---|---|
| Dil / araçlar | Python 3.12+, uv, pytest; TypeScript (Node 23.6+, derlemesiz), `node:test` |
| Embedding ve LLM | Ollama: `bge-m3` (embedding; karşılaştırma için Hugging Face `Bilge-embedding-1B`), `qwen2.5:7b-instruct` (cevap), `qwen2.5:14b-instruct` (hakem); `bge-reranker-v2-m3` (transformers + torch, MPS) |
| Vektör DB / arama | Qdrant dense, BM25 (`rank-bm25`), RRF hibrit, cross-encoder reranker |
| Veri hazırlama | `pypdf`, dipnot temizliği; madde bazlı (`app/text.py`), sabit boyutlu ve anlamsal parçalama (`app/chunking.py`) |
| Eval | Kendi runner'ları: arama, cevap, LLM hakem; CI kapısı (GitHub Actions) |
| Servis | FastAPI, Prometheus formatında metrikler, Docker Compose (Qdrant, seed, API, arayüz) |
| MCP ve agent | `@modelcontextprotocol/sdk` (stdio), `zod`, Ollama tool calling |
| SQL / arayüz | SQLite (salt-okunur, yetkilendiricili); Streamlit |

## Kurulum (setup)

### Docker ile denemek (tek komut)

Gerekenler: Docker ve host'ta [Ollama](https://ollama.com/) (Mac'te Metal GPU'yu kullanır, bu yüzden konteynerde değil).

```bash
ollama pull bge-m3
ollama pull qwen2.5:7b-instruct
docker compose up --build
```

Sırası: Qdrant → `seed` (iki kanunu parçalar, embed eder, Qdrant'a ve SQLite'a yazar; ilk seferde birkaç dakika, sonra hazır olanı atlar) → API `localhost:8000` ve arayüz `localhost:8501`.

```bash
curl localhost:8000/health
curl -X POST localhost:8000/ask -H 'content-type: application/json' -d '{"question": "Devlet memurları greve katılabilir mi?"}'
```

Konteynerde reranker (torch) ve arayüzün Agent sekmesi (Node) yok; ikisi için aşağıdaki geliştirme kurulumu. Portlar dolu ise: `API_PORT=8001 UI_PORT=8502 QDRANT_PORT=6334 docker compose up --build`.

### Geliştirme kurulumu

Gerekenler: [uv](https://docs.astral.sh/uv/), Docker, Ollama (yukarıdaki iki model), MCP için Node.

```bash
cp .env.example .env
docker compose up -d qdrant          # yalnızca Qdrant
uv sync --all-groups                 # ui (Streamlit) ve rerank (torch) grupları dahil
uv run python -m scripts.seed        # indeks + SQLite (hazırsa atlar)
```

Reranker ilk kullanımda Hugging Face'ten `BAAI/bge-reranker-v2-m3` modelini indirir (~2.2 GB). Mevzuat PDF'leri `data/raw/` altında (kamuya açık, mevzuat.gov.tr): `657_devlet_memurlari_kanunu.pdf` · `6698_kvkk.pdf`

## Kullanım (usage)

```bash
uv run python -m scripts.ingest                                              # madde parçaları → Qdrant (mevzuat_clean)
uv run python -m scripts.ingest --strategy fixed --collection mevzuat_fixed  # sabit boyut
uv run python -m scripts.search "Memurlar greve katılabilir mi?" -k 5
uv run python -m scripts.ask "Memura kaç gün yıllık izin verilir?"
uv run python -m scripts.run_eval --name madde_dense --retriever dense       # arama eval'i
uv run python -m scripts.run_answers --name answers_v1 --prompt v1           # cevap eval'i
uv run python -m scripts.run_judge --answers answers_v1                      # LLM hakem
uv run --group ui streamlit run ui/app.py                                    # arayüz
uv run uvicorn app.api:app --port 8000                                       # HTTP API, belgeler: /docs
uv run pytest
```

| Uç nokta | Ne yapar |
|---|---|
| `GET /health` | Ollama ve Qdrant'a erişimi tek tek kontrol eder; biri bozuksa 503 |
| `POST /search` | Soruya en yakın `n` parçayı döner (`retriever`: dense, bm25, hybrid, *_rerank) |
| `POST /ask` | Cevap + kaynaklar + doğrulama uyarıları (`issues`). `"verify_citations": true` ile LLM hakem her atfı kontrol eder (~20-30 sn ek süre) |
| `GET /madde` | Bir maddenin tam metni (`kanun=657&madde=104`, `madde=geçici 1`); yoksa 404 |
| `POST /sql` | Salt-okunur SQL (`kanunlar`, `maddeler`); yalnızca tek SELECT, reddedilen sorgu 400 |
| `GET /metrics` | Prometheus: istek sayısı/süresi, arama ve üretim süreleri, ret / çelişkili / citation hatası sayaçları |

### MCP sunucusu ve agent (`mcp/`, TypeScript)

Python API'sinin üzerinde ince bir katman; araçlar `search_mevzuat`, `get_madde`, `query_db`, üçü de salt-okunur. Agent araç listesini sunucudan öğrenir, Qwen'in tool calling'iyle hangi aracı çağıracağına modele karar verdirir, araç hatasını modele geri verir.

```bash
uv run python -m scripts.build_db           # SQL aracının veritabanı (data/mevzuat.db)
uv run uvicorn app.api:app --port 8000      # önce Python API
cd mcp && npm install
npm run agent -- "6698 sayılı kanunda kaç madde var ve 21. madde ne diyor?"
npm run agent:eval -- --name agent_v2       # 8 çok adımlı soru
npm test && npm run typecheck
```

**SQL güvenliği** (`app/db.py`): model SQL yazdığı için sorgu güvenilmez kabul edilir. Dört kat savunma: metin kontrolü (tek SELECT, yorum yok), SQLite yetkilendiricisi (yalnızca okuma), salt-okunur bağlantı (`mode=ro` + `query_only`), süre ve satır sınırı. 2. ve 3. katın her biri diğeri kapatılarak ayrı test ediliyor (`tests/test_db.py`).

## Proje yapısı (project structure)

| Yol | İçerik |
|---|---|
| `app/` | Ayarlar, embedding, parçalama (`text`, `chunking`), arama (`retrieval`, `rerank`), cevap (`answer`), atıf doğrulama (`citations`), hakem (`judge`), SQL (`db`), API (`api`) |
| `scripts/` | `seed`, `ingest`, `search`, `ask`, `run_eval`, `run_answers`, `run_judge`, `build_db`, `ci_gate`, `difficulty` |
| `eval/` | `golden.jsonl` (100 soru), `agent.jsonl` (8 agent sorusu), `ci_baseline.json` |
| `results/` | Her çalıştırmanın raporu; özet tablolar [results/README.md](results/README.md) |
| `prompts/` | Sürümlenmiş prompt'lar: cevap `answer/v1-v3.yaml`, hakem `judge/v2.yaml` |
| `ui/` | Streamlit arayüzü; arayüz dili EN / TR (sağ üstteki seçici), sorular, cevaplar ve madde metinleri Türkçe kalır. Parça dosyaları yoksa (Streamlit Community Cloud) demo modu: yalnızca kayıtlı sonuç sekmeleri çalışır; bağımlılıklar `ui/requirements.txt` |
| `mcp/` | TypeScript MCP sunucusu, agent, testler |
| `Dockerfile`, `docker-compose.yml` | API, seed ve arayüz imajı; Qdrant + seed + API + arayüz |
| `docs/` | README görselleri ve tanıtım videosu (`scripts/screenshots.py`, `scripts/demo_video.py` ile üretilir) |
| `tests/` | Python birim testleri (Ollama ve Qdrant gerektirmez) |
| [SOZLUK.md](SOZLUK.md) | Kavramlar sözlüğü |
