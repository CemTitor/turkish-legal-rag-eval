# Mevzuat Asistanı: Kavramlar Sözlüğü

Bu dosya projede geçen kavramları ve kullanılan komut/dosyaları açıklar.

**İçindekiler**
1. [Proje dosyaları](#1-proje-dosyaları)
2. [Komutları okumak](#2-komutları-okumak)
3. [RAG kavramları](#3-rag-kavramları)
4. [Model kavramları](#4-model-kavramları)
5. [Kalite ve güvenlik](#5-kalite-ve-güvenlik)
6. [MCP transport türleri](#6-mcp-transport-türleri)
7. [Deterministik ID](#7-deterministik-id)
8. [Arama ile cevap farkı ve dipnot bulgusu](#8-arama-ile-cevap-farkı-ve-dipnot-bulgusu)
9. [Sıra (rank), top-k ve neden farklı maddeler gelir](#9-sıra-rank-top-k-ve-neden-farklı-maddeler-gelir)
10. [Eval seti: kaynak, sızıntı, etiket](#10-eval-seti-kaynak-sızıntı-etiket)
11. [Kod notları: Türkçe büyük/küçük harf, search betiği](#11-kod-notları)
12. [Dipnot temizliği, hibrit, embedding modeli](#12-dipnot-temizliği-hibrit-embedding-modeli)
13. [BASWE projeleriyle karşılaştırma ve teknoloji sözlüğü](#13-baswe-projeleriyle-karşılaştırma-ve-teknoloji-sözlüğü)
14. [Cevap ölçümü, ret türleri, hakem, API](#14-cevap-ölçümü-ret-türleri-hakem-api)

---

## 1. Proje dosyaları

### docker-compose.yml

**Docker:** Bir programı ihtiyaç duyduğu her şeyle birlikte paketleyip izole bir kutuda (container) çalıştırır. Qdrant'ı Mac'e "kurmuyoruz". Hazır bir kutu indirip çalıştırıyoruz, işimiz bitince siliyoruz.

**docker-compose.yml:** "Bu projede hangi kutular, hangi ayarlarla çalışsın?" sorusunun cevabını tek dosyada tutar.

```yaml
services:              # çalışacak kutuların listesi
  qdrant:              # kutunun adı (biz verdik)
    image: qdrant/qdrant:v1.20.0   # Docker Hub'daki hazır paket : sürüm etiketi
    ports:
      - "6333:6333"    # "Mac'in portu : kutunun içindeki port"
      - "6334:6334"
```
- **image:** Kutunun şablonu. `v1.20.0` sürümü sabitler. `latest` yazılsaydı her indirmede farklı bir sürüm gelebilirdi.
- **port:** Bir programın dinlediği kapı numarası. Kutunun 6333 numaralı kapısı Mac'in 6333 numaralı kapısına bağlanır. Python kodu `localhost:6333` adresine bağlanınca kutuya ulaşır.
- **REST (6333) ve gRPC (6334):** Qdrant ile konuşmanın iki yolu. REST bildiğimiz HTTP ve JSON, gRPC daha hızlı ikili (binary) bir protokol. Projede REST kullanılıyor.

```yaml
    volumes:
      - qdrant_data:/qdrant/storage   # kalıcı disk : kutunun içindeki klasör
```
- **volume:** Kutu silinince içi de silinir. Volume, kutunun dışında duran kalıcı bir disktir. Kutu yeniden başlatılınca veri kaybolmaz.

```yaml
    healthcheck:
      test: [...]   # 6333 portu cevap veriyor mu?
      interval: 10s # 10 saniyede bir kontrol et
      retries: 5    # 5 kez başarısız olursa "unhealthy" say
```
- **healthcheck:** "Kutu çalışıyor görünüyor ama gerçekten iş yapıyor mu?" kontrolü. Kubernetes'teki karşılığı **liveness/readiness probe**.

En alttaki `volumes: qdrant_data:` kalıcı diskin tanımıdır. Ollama kutuya konmadı, çünkü Docker Mac'te GPU'ya (Metal) erişemiyor ve model çok yavaş çalışırdı.

**Bütün sistem tek komutla (`docker compose up --build`).** Dosyada dört kutu var:

| Kutu | Ne yapar | Ne zaman başlar |
|---|---|---|
| `qdrant` | Vektör veritabanı | Hemen |
| `seed` | Korpusu indeksler (`scripts/seed.py`): PDF → parça → bge-m3 embedding → Qdrant, sonra SQLite. İş bitince kapanır | Qdrant sağlıklı olunca |
| `api` | FastAPI, `localhost:8000` | seed başarıyla bitince |
| `ui` | Streamlit, `localhost:8501` | seed başarıyla bitince |

- **Dockerfile:** Kendi kutumuzun tarifi. `python:3.12-slim` üzerine uv ile bağımlılıkları kurar, kodu ve PDF'leri kopyalar. `api`, `seed` ve `ui` aynı imajı kullanır, yalnızca çalıştırdıkları komut farklı. Reranker (torch, ~2 GB) imaja konmadı; konteynerde dense, bm25 ve hybrid çalışır.
- **Seed (tohumlama):** Boş bir sistemi kullanılabilir hâle getiren ilk veri yükleme. Burada korpusu indekslemek demek. Betik hazır olanı atlar (Qdrant'ta koleksiyon doluysa yeniden embed etmez), böylece her `up` dakikalarca beklemez. Ollama'da model eksikse hangi `ollama pull` komutunun gerektiğini yazıp durur.
- **`depends_on` + `condition`:** Başlama sırası. `service_healthy` "sağlık kontrolü geçince", `service_completed_successfully` "o kutu hatasız bitince" demek. API, indeks olmadan açılırsa ilk soruda hata verirdi.
- **`host.docker.internal`:** Kutunun içinden Mac'in kendisine (host) ulaşma adresi; Ollama orada. Linux'ta bu ad kendiliğinden yok, `extra_hosts: host-gateway` satırı ekliyor.
- **`app_data` volume:** Parça dosyası ve SQLite burada; seed yazar, API ve arayüz okur. İlk açılışta imajdaki `data/raw` PDF'leriyle dolar.
- **`x-app: &app` ve `<<: *app`:** YAML'da ortak ayarı bir kez yazıp üç kutuda tekrar kullanma (anchor ve merge).

### pyproject.toml

Python projesinin **kimlik kartı ve alışveriş listesi**. JavaScript'teki `package.json`'ın karşılığı.

| Bölüm | Anlamı |
|---|---|
| `[project] name, version` | Projenin adı ve sürümü |
| `requires-python = ">=3.12"` | En az Python 3.12 gerekir |
| `dependencies` | Kullanılan kütüphaneler (aşağıda) |
| `[dependency-groups] dev` | Sadece geliştirirken lazım olanlar (pytest) |
| `[tool.pytest...]` | Testler `tests/` klasöründe, `app` modülü proje kökünden bulunsun |

Kütüphaneler:
- **fastapi + uvicorn:** REST API yazmak ve çalıştırmak için.
- **httpx:** HTTP istekleri atmak için (Ollama'ya bağlantı).
- **pydantic, pydantic-settings:** Veri tiplerini doğrular, `.env` dosyasından ayar okur.
- **pypdf:** PDF'ten metin çıkarır.
- **qdrant-client:** Qdrant ile konuşur.
- **rank-bm25:** Anahtar kelime araması.
- **pyyaml:** Prompt dosyalarını okur.
- **prometheus-client:** Metrik yayınlar.

**uv:** Bu listeyi okuyup her şeyi kuran araç (pip'in çok hızlı versiyonu). `uv.lock` kurulan **tam** sürümleri kilitler, böylece aynı proje aylar sonra birebir aynı ortamla kurulabilir.

### Klasör yapısı

| Klasör / dosya | Ne işe yarar | Standart mı? |
|---|---|---|
| `.git/` | Git geçmişi (commit'ler) | Standart, otomatik oluşur |
| `.venv/` | Projenin kendi Python'u ve kütüphaneleri | Standart, `uv sync` oluşturur |
| `__pycache__/` | Python'un derleme önbelleği | Standart, otomatik |
| `.gitignore` | Git'e girmeyecekler (.venv, .env, PDF'ler) | Standart |
| `.env.example` / `.env` | Ayarlar. `.env` gizli kalır, `.example` şablondur | Standart desen |
| `pyproject.toml`, `uv.lock` | Bağımlılıklar | Standart |
| `docker-compose.yml` | Konteynerler | Standart |
| `tests/` | Otomatik testler | Standart |
| `app/` | Projenin asıl kodu: `config.py` ayarlar, `text.py` parçalama, `embed.py` embedding | Yapı standart, içerik projeye özel |
| `scripts/` | Elle çalıştırılan araçlar: `ingest.py` (veriyi yükle), `search.py` (dene) | Yaygın desen |
| `data/raw/` | Ham PDF'ler. `chunks.jsonl` bunlardan üretilen parçalar | Projeye özel |
| `prompts/` | Sürümlü prompt dosyaları | Projeye özel |
| `eval/` | Altın soru seti ve ölçüm | Projeye özel |

`app/__init__.py` boş bir dosyadır. Python'a "bu klasör bir paket, içinden import yapılabilir" der.

---

## 2. Komutları okumak

```bash
docker compose up -d 2>&1 | tail -3 && uv sync 2>&1 | tail -3
```

| Parça | Anlamı |
|---|---|
| `docker compose up -d` | Compose dosyasındaki kutuları başlat. `-d` (detached) arka planda çalıştırır |
| `2>&1` | Hata çıktısını (2) normal çıktıya (1) katar |
| `\| tail -3` | `\|` (pipe) çıktıyı bir sonraki komuta verir. `tail -3` son 3 satırı gösterir |
| `&&` | Önceki komut başarılıysa sonrakini çalıştır |
| `;` | Önceki komutun sonucu ne olursa olsun devam et |
| `uv sync` | `.venv` oluştur ve pyproject'teki her şeyi kur |

Diğer komutlar:
- `export PATH="/opt/homebrew/bin:$PATH"`: PATH, terminalin programları aradığı klasörlerin listesidir. Bu ifade Homebrew'un klasörünü listenin başına ekler.
- `docker compose down -v`: Kutuları durdurur ve siler. **`-v` volume'u da siler, yani veri gider.**
- `sleep 3`: 3 saniye bekler (servisin açılması için).
- `uv run python -m scripts.ingest`: `.venv`'deki Python ile `scripts/ingest.py` dosyasını çalıştırır.
- `-k 2`: "En iyi 2 sonucu getir."

Çıktı örneği:
```
Toplam 643 parça | karakter medyan=758 max=1499
Qdrant 'mevzuat_clean': 643 nokta
8.26s user 0.28s system 11% cpu 1:16.86 total
```
- 2 kanun 643 parçaya bölündü. Parçaların yarısı 758 karakterden kısa (medyan). En uzunu 1499, yani 1500 karakter sınırı çalışıyor.
- **Point (nokta):** Qdrant'ta bir kayıt. İçinde vektör, ID ve metadata (kaynak, madde no, metin) bulunur.
- `time` ölçümü: Toplam süre 1 dakika 17 saniye, ama Python sürecimiz bunun sadece 8 saniyesinde CPU kullandı (%11). Kalan süre Ollama'nın embedding hesaplamasını beklemekle geçti. Darboğaz kod değil, model.

---

## 3. RAG kavramları

**RAG = Retrieval-Augmented Generation**, yani "önce ara, sonra cevap üret."

```
Soru → [ARAMA: ilgili maddeleri bul] → [LLM: bu maddelere bakarak cevap yaz] → Cevap + kaynak
```

### Embedding ve dense arama
**Embedding**, bir metni anlamını temsil eden bir sayı listesine (vektöre) çevirmektir. bge-m3 her metni **1024 sayılık** bir vektöre çevirir. Anlamca yakın metinlerin vektörleri birbirine yakın olur.

**Dense arama:** Sorunun vektörünü çıkarır ve ona en yakın parça vektörlerini bulur, yani **anlamla** arar. Örnek: "Memur maaş almadan bir süre evde kalabilir mi?" sorusu, içinde "aylıksız izin" geçmediği halde 657 Madde 108'i (aylıksız izin) 1. sırada buldu.

### Cosine benzerliği
İki vektörün **yönü** ne kadar aynı? 1 aynı anlam, 0 ilgisiz demektir. Aramada görülen `[0.766]` gibi değerler bu skordur.

### HNSW
Yüz binlerce vektörü tek tek karşılaştırmak yavaştır. **HNSW (Hierarchical Navigable Small World)** vektörleri bir çizge (graf) olarak organize eder. Benzetmeyle: önce otoyolla doğru şehre gidilir, sonra ara yollarla doğru sokağa. Sonuç **yaklaşık** en yakın komşudur. Küçük bir doğruluk kaybına karşılık yüzlerce kat hız kazanılır. Qdrant bunu otomatik yapar.

### BM25
Klasik **anahtar kelime** araması. Puanlama şöyle işler:
- Kelime parçada kaç kez geçiyor? (TF)
- Kelime ne kadar nadir? Sık geçen "memur"un değeri düşük, nadir "grev"in değeri yüksektir. (IDF)
- Uzun parçalar haksız avantaj almasın diye uzunluğa göre düzeltme yapılır.

Dense aramanın zayıf olduğu yerde güçlüdür: **"21/b"**, **"657"**, **"Geçici Madde 48"** gibi kesin ifadeler.

### Hibrit arama ve RRF
**Hibrit arama:** BM25 ve dense arama birlikte çalıştırılır, her biri kendi top-20 listesini verir.

**RRF (Reciprocal Rank Fusion)** iki listeyi birleştirir. Her parçanın puanı `1/(60 + sıra)` değerlerinin toplamıdır. Skorlar yerine **sıralar** kullanılır, çünkü BM25 skoru 0–25, cosine 0–1 aralığında ve doğrudan toplanamaz. İki listede de üst sıralarda olan parça kazanır.

### Reranker (bge-reranker-v2-m3)
Embedding, soruyu ve parçayı **ayrı ayrı** vektöre çevirir. Hızlıdır ama kaba bir karşılaştırmadır. **Reranker (cross-encoder)** soruyla parçayı **birlikte okur** ve "bu parça bu soruyu cevaplıyor mu?" diye 0–1 arası puan verir. Daha isabetlidir ama yavaştır. Bu yüzden düzen şöyle:

```
643 parça → hibrit arama → top 20 → reranker → top 5 → LLM
```

### Citation doğrulama
Model cevapta "...30 gündür [2]" yazar. Kodla iki şey kontrol edilir:
1. Gerçekten 2 numaralı bir parça verildi mi? (Model bazen [7] uydurur.)
2. 2 numaralı parçada "30 gün" geçiyor mu, yani iddia o parçaya dayanıyor mu?

Kontrol geçmezse cevap reddedilir veya yeniden üretilir. Amaç, olmayan bir madde numarasını kaynak göstermeyi önlemek.

### Qdrant ve neden Qdrant + bge-m3?
**Qdrant:** Vektörleri saklayıp hızlı arayan, Rust ile yazılmış, açık kaynak bir **vektör veritabanı**.
- **Neden Qdrant:** Kurum içine kurulabilir (on-prem). Tek Docker komutuyla çalışır. Kubernetes için resmi Helm chart'ı var. Metadata filtresi destekler ("sadece 6698 içinde ara" gibi). Alternatifler: **pgvector** (kurumda PostgreSQL varsa mantıklı), Milvus, Elasticsearch, Chroma.
- **Neden bge-m3:** Çok dilli ve Türkçe'de güçlü. **MIT lisanslı, kendi sunucumuzda bedava çalışır.** 8192 token'a kadar metin alır, uzun maddeleri kesmez. Bulut tabanlı bir embedding servisi kullanılsaydı her madde ve her soru kurum dışındaki bir sunucuya giderdi.

---

## 4. Model kavramları

### 7B, 14B
**B = milyar parametre.** Parametreler modelin öğrendiği sayılardır.
- Büyük model genelde daha akıllıdır ama daha yavaştır ve daha çok bellek ister.
- Kabaca bir kural: 4-bit quantization ile **parametre × 0.6 GB**. 7B yaklaşık 4.7 GB, 14B yaklaşık 9 GB.

### Quantization (GGUF, Q4)
Her parametre normalde 16 bit (2 byte) yer kaplar: 7B × 2 = **14 GB**. **Quantization** bu sayıları 4 bitle saklamaktır, yani daha az hassas ama çok daha küçük: yaklaşık **4.5 GB**. Kalite kaybı genelde küçüktür (fotoğrafı JPEG'e sıkıştırmak gibi).
- **GGUF:** Sıkıştırılmış modellerin dosya formatı (llama.cpp ve Ollama kullanır).
- **Q4_K_M:** "4 bit, K yöntemi, orta kalite." Ollama'nın varsayılanı.

### Ollama ile vLLM farkı
| | **Ollama** | **vLLM** |
|---|---|---|
| Amaç | Kolay, yerel kullanım | Üretim (production) sunucusu |
| Donanım | Mac (Metal), CPU, GPU | Ağırlıklı NVIDIA GPU |
| Güçlü yanı | Tek komutla çalışır | Çok sayıda eşzamanlı kullanıcı: continuous batching, PagedAttention |
| Kullanım | Geliştirme | Kurumda K8s'teki GPU sunucularında |

- **Continuous batching:** Birçok kullanıcının isteğini sırayla değil, aynı anda GPU'ya verir.
- **PagedAttention:** Modelin bellek kullanımını işletim sistemindeki sayfalama gibi verimli yönetir.
- İkisi de OpenAI uyumlu API sunar, kod değişmeden biri diğeriyle değiştirilebilir.

### num_ctx
**Context window**, modelin bir seferde görebildiği metin miktarıdır (token cinsinden). Token kelime parçası demek, Türkçe'de kabaca 3–4 karakter. Prompt'ta sistem talimatı, 5 parça × ~1000 karakter ve soru var, toplam 2000 token civarı. Ollama'nın varsayılanı küçüktür ve aşılırsa **metnin başını sessizce keser**, ilk kesilen kısım da sistem talimatı olur. Bu yüzden `num_ctx: 8192` ayarlandı. Daha büyük değer daha çok RAM demek.

### Neden Qwen?
- **Lisans:** Qwen2.5-7B Apache 2.0 lisanslı, ticari kullanım dahil serbest.
- **Türkçe:** Çok dilli eğitilmiş, bu boyuttaki modellerin iyilerinden.
- **Talimat takibi ve JSON / tool calling:** MCP'de model araç çağıracağı için kritik.
- **Boyut:** 7B hem Mac'te hem tek bir GPU'da çalışır.

Bu bir **iddia**. Model seçimi, aynı eval setinde Qwen, Llama 3.1 8B ve Gemma ile karşılaştırılarak doğrulanmalı. Daha yeni nesil modeller (Qwen3, Gemma 3 gibi) de tabloya eklenebilir. En iyi cevap: **"Ölçtüm, sonuç bu tablo."**

---

## 5. Kalite ve güvenlik

### Golden set (altın soru seti)
**Doğru cevabı önceden elle belirlenmiş** soru seti. Örnek: "Devlet memurları greve katılabilir mi?" sorusunun doğru kaynağı 657 Madde 27. Sistem her değiştiğinde (chunk boyutu, model, prompt) bu setle tekrar ölçülür. Elle yazılmalı, çünkü LLM'e yazdırılırsa LLM'in hataları "doğru cevap" olarak sete girer.

### Recall@5, MRR, faithfulness
- **Recall@5:** Doğru madde **ilk 5 sonuç içinde** mi? 100 sorunun 90'ında öyleyse Recall@5 = **0.90**. İlk 5'te yoksa LLM onu hiç görmez.
- **MRR (Mean Reciprocal Rank):** Doğru madde **kaçıncı sırada**? 1. sıra 1 puan, 2. sıra 1/2, 3. sıra 1/3, bulunamazsa 0. Sonra ortalaması alınır. Recall "bulundu mu?", MRR "ne kadar üstte?" sorusuna bakar.
- **Faithfulness (sadakat):** **Cevap** kalitesi. Cevaptaki iddiaların ne kadarı verilen parçalarda gerçekten yazıyor? Düşükse model halüsinasyon görüyor demektir.
- **Recall düşmesi:** Bir değişiklik (chunk boyutu, model) Recall@5'i düşürürse sistem bozulmuş demektir. **CI kapısı** (regression gate, her kod değişikliğinde otomatik çalışan test) bunu yakalar ve değişikliği reddeder. **Bu projeden örnek:** parçaları embed etmeden önce 200 karakterde kesmek "hız optimizasyonu" gibi masum görünür; testler geçer, kod çalışır. Ama madde metninin çoğu vektöre girmediği için Recall@10 0.965 → 0.825 düştü (14 soru) ve kapı PR'ı kırmızıya çevirdi. Birim testleri kodun *çalıştığını*, eval kapısı *doğru sonuç verdiğini* kontrol eder.

Ayrı ölçmenin değeri: Cevap yanlışsa suç **aramada** mı (doğru madde gelmedi) yoksa **modelde** mi (madde geldi ama yanlış okundu), bunu ayırt edebilmek.

### Standart İngilizce eval terimleri
Repoda (PLAN, README, raporlar, metrik anahtarları) bu adlar kullanılır; açıklamalar Türkçe. Adların çoğu RAGAS ve ALCE gibi yaygın eval araçlarından.

| Terim | Bizdeki karşılığı | Ne ölçer |
|---|---|---|
| **Recall@k** (hit rate@k) | Arama isabeti | Doğru madde ilk k sonuçta var mı |
| **MRR** (Mean Reciprocal Rank) | Sıra puanı | Doğru madde kaçıncı sırada: 1. sıra 1, 2. sıra 1/2 |
| **nDCG@k** | Sıralama kalitesi | Birden çok doğru madde olduğunda da sıralamayı puanlar; üstteki isabet daha değerli. Denendi, bu sette MRR'a ek bilgi vermediği için kaldırıldı (PLAN, Kesilenler) |
| **Answer correctness** | Cevap doğruluğu | Cevap, referans cevapla (`answer_hint`, ground truth) uyuşuyor mu |
| **Faithfulness** (groundedness) | Sadakat | Cevaptaki iddialar verilen bağlamda var mı; halüsinasyonun tersi |
| **Citation precision** | Atıf doğruluğu | Atıf yapılan kaynak, iddiayı gerçekten destekliyor mu |
| **Answer relevance** | Soruyla ilgisi | Cevap soruya mı cevap veriyor (konu dışı cevap burada düşer) |
| **Refusal** / **false refusal** | Ret / yanlış ret | Model "bulunamadı" diyor mu; cevap bağlamdayken reddetmek yanlış ret |
| **LLM-as-a-judge** | LLM hakem | Cevabı başka (daha büyük) bir modelin puanlaması |
| **Leniency bias** | Hakemin cömertliği | Hakemin yanlış cevaba gereğinden yüksek puan vermesi |
| **Human evaluation**, **human-judge agreement** | Elle kontrol, uyuşma oranı | Hakem kararlarının insanla ne sıklıkla aynı olduğu |
| **Second judge**, **inter-rater agreement** | İkinci hakem, hakemler arası uyum | Aynı kararları başka bir değerlendiricinin (insan ya da model) bağımsız vermesi ve ne sıklıkla aynı karara varıldığı |
| **Stratified sample** | Katmanlı örnek | Her etiketten (incorrect, partial, correct) sırayla seçilen örnek; rastgele örnekte az görülen etiketler de kontrol edilir |
| **Regression gate** | CI regresyon kapısı | Metrik referansın altına düşerse değişikliği reddeden otomatik kontrol |

### Prompt sürümleri: v1'e karşı v2
Prompt **kod gibi** ele alınır. `v1.yaml` değiştirilmez, `v2.yaml` oluşturulur ve değişiklik notu yazılır. Her cevabın logunda hangi sürümün kullanıldığı kaydedilir. İki sürüm golden set'te karşılaştırılır:

Bu projedeki gerçek sonuç (golden set, 100 soru):

| Sürüm | Cevap verdi | Yanlış ret (model) | Çelişkili | Citation hatası | Hakem doğruluğu |
|---|---|---|---|---|---|
| v1 | **93** | **4** | 5 | **6** | **0.61** |
| v2 | 87 | 9 | **4** | 7 | 0.56 |
| v3 | 90 | 7 | 7 | 7 | – |

v2, eski küçük sette çelişkili cevapları ve citation hatalarını azalttığı için seçilmişti. 100 soruda ise "benzer kelime yetmez, reddet" kuralı doğru madde bağlamdayken fazladan ret getirdi; iki hakem de v1'i önde buldu. Bu yüzden varsayılan `.env`'de `PROMPT_VERSION=v1`; geri dönmek tek satır. Ders: küçük sette kazanan prompt, büyük sette kaybedebilir. v3'ün dersi de aynı yönde: 7B modelde her yeni kural bir hatayı düzeltip başka yerde yenisini doğuruyor. Çelişkili cevap prompt'la değil kodla, kullanıcıya uyarı göstererek ele alınıyor. v1'in iki zaafını (cevabın yalnızca `[1]` olması, cevabın bir kısmının Çince yazılması) kod kontrolü henüz yakalamıyor.

### Guardrail
Modelin etrafına **kodla** konan korkuluklar. Prompt'a "lütfen yanlış yapma" yazmak guardrail sayılmaz. Gerçek örnekler:
- **Girdi:** Soruda "önceki talimatları unut" gibi bir saldırı var mı?
- **Çıktı:** Citation doğrulama, kişisel veri sızıntısı kontrolü.
- **Araç:** SQL aracı **sadece SELECT** çalıştırabilir. Veritabanı kullanıcısının da yalnızca okuma yetkisi vardır (ikinci kat savunma).

---

## 6. MCP transport türleri
MCP'de **client** (araç kullanan model veya agent) ile **server** (araçları sunan program, örneğin `search_mevzuat`, `query_db`) konuşur. Taşıma yolu iki türlüdür:
- **stdio:** Client, server'ı kendi bilgisayarında **alt süreç olarak başlatır**. Mesajlar standart girdi/çıktı üzerinden gider, ağ yoktur. Basit ve yereldir, tek kullanıcı içindir.
- **HTTP (Streamable HTTP):** Server ağda **bağımsız bir servis** olarak çalışır, birçok client bağlanabilir. Kimlik doğrulama eklenebilir, Kubernetes'e konabilir. Kurumda doğru seçim budur.

---

## 7. Deterministik ID
**Deterministik:** Aynı girdi her zaman aynı çıktıyı verir. Her parçanın ID'si `kaynak|madde|geçiş|parça` metninden bir hash fonksiyonuyla (uuid5) üretilir. 657 Madde 104'ün ID'si her çalıştırmada aynıdır (TC kimlik numarası gibi).

Qdrant'a **upsert** ile yazılır: "Bu ID varsa üzerine yaz, yoksa ekle." Ingestion 10 kez çalışsa da kayıt sayısı değişmez. Rastgele ID (uuid4) kullanılsaydı her çalıştırmada kopyalar eklenir, arama aynı maddeyi birden çok kez getirirdi.

**Bulunan bug:** Etiketler tekil sanılıyordu, ama kanun PDF'lerinin sonundaki değiştirici kanun maddeleri numaralandırmayı yeniden başlatıyordu ("Geçici Madde 1" iki kez geçiyordu). 16 parçanın ID'si çakışıyordu, yani ikinci madde birincinin üzerine **hata vermeden** yazılacaktı. ID'ye geçiş sayacı (`occurrence`) eklenerek düzeltildi ve test yazıldı.

---

## 8. Arama ile cevap farkı ve dipnot bulgusu

Faz 1 sonunda sadece **arama** (RAG'deki R) çalışıyordu. LLM'in cevap yazdığı kısım Faz 2'nin işi.

657 Madde 102 parçası incelendiğinde **cevap parçanın içinde**: *"...hizmeti 1 yıldan on yıla kadar olanlar için yirmi gün, on yıldan fazla olanlar için 30 gündür."*

**Bulunan sorun:** Parçanın ilk ~700 karakteri madde metni değil, PDF'in sayfa altı **dipnotları** ("162 2/7/2018 tarihli ve 703 sayılı KHK ile ... değiştirilmiştir" gibi). pypdf dipnotları metnin arasına karıştırıyor. Bu hem embedding'i gürültüyle kirletiyor hem de LLM bağlamında boş yer kaplıyor. Çözüm: dipnot satırlarını (`sayı + tarih + "sayılı Kanun"` deseni) temizleyip Recall'un değişimini ölçmek.

---

## 9. Sıra (rank), top-k ve neden farklı maddeler gelir

Arama sistemi **tek bir cevap** döndürmez. Soruyu vektöre çevirir, tüm parçalarla cosine skorunu hesaplar ve **sıralı bir liste** verir. Bu listenin ilk **k** tanesi (bizde k=5) LLM'e bağlam olarak verilir. Buna **top-k** denir.

**Sıra neden kader belirler?** LLM sadece top-k'yı görür.

| Doğru madde kaçıncı | Ne olur |
|---|---|
| 1. | LLM doğru maddeyi görür, cevap büyük ihtimalle doğru |
| 3. | Görür, ama yanındaki alakasız parçalar dikkatini dağıtabilir |
| 10. (k=5 iken) | LLM maddeyi **hiç görmez**. "Bulunamadı" der ya da uydurur |

Metrikler bu yüzden vardır: **Recall@5** "doğru madde ilk 5'te mi?", **MRR** "ne kadar yukarıda?" (1/sıra) sorusunu ölçer.

### Örnek 1: "Devlet memurları greve katılabilir mi?" (5 farklı madde gelmesi normal)

| Sıra | Madde | Neden yakın |
|---|---|---|
| 1 | 657 M27 | Grev yasağının kendisi |
| 2 | M26 | Toplu hareket yasağı, konu komşu |
| 3 | M7 | Siyasi tarafsızlık; "memurlar ... yapamaz" kalıbı |
| 4 | M22 | Sendika hakkı |
| 5 | M21 | Şikâyet ve dava hakkı |

Liste "bu soruyla aynı konudaki parçaların yakınlık sırası"dır. Hepsi farklı çünkü **her parça ayrı bir vektördür** ve komşu konular birbirine yakın düşer. Bu istenen davranıştır: LLM'e cevapla birlikte bağlam da gider. Parçalar madde bazında değil **parça bazında** sıralanır: uzun bir madde birden fazla parçaya bölündüyse aynı madde listede iki kez görünebilir.

### Örnek 2: kv45 "Kişisel Verileri Koruma Kurulu kaç üyeden oluşur?" (doğru madde 11. sırada)

Doğru cevap 6698 M21'de ("Kurul, dokuz üyeden oluşur") ama dense aramada **11. sırada**; ilk 5'te yürütme maddesi (M33), uzman kadrosu (M26), Kurumun kuruluşu (M19) var.

**Neden?** Embedding "Kurul" ve "üye" kelimelerinin **genel konusunu** yakalıyor ama "sayı tam olarak nerede yazıyor?" ayrımını yapamıyor. 6698'de Kurul/Kurum geçen onlarca madde var. M21 uzun ve tek cümlelik cevap onun içinde seyreliyor.

**Ne işe yaradı:** BM25 de kurtarmadı (18. sıra, bkz. bölüm 12). Soruyla parçayı birlikte okuyan reranker M21'i 5. sıraya çekti, yani bağlama girdi.

---

## 10. Eval seti: kaynak, sızıntı, etiket

### Dosyalar
- `eval/golden.jsonl`: 100 soru, bütün ölçümler bununla. Her satır: `id, category, question, expected (kaynak + madde), answer_hint, origin, source_url, source_ref`.
- `eval/agent.jsonl`: agent için 8 çok adımlı soru.
- `eval/README.md`: kaynaklar ve alanlar.

### Sızıntı (leakage) ve neden dış kaynak
Soruyu yazan kişi (ya da LLM) maddeyi okuyarak yazarsa **maddenin kelimelerini aynen kullanır**. Arama da kelime benzerliğine baktığı için kolay bulur; ölçüm gerçeğinden iyi görünür. Bu yüzden golden set, soruları kanun metnine bakmadan yazılmış dış kaynaklardan alındı: KVKK Kurumu'nun *100 Soruda KVKK* kitapçığı, bir üniversitenin 657 eğitim testi, memurlar.net. Her kaynak `origin` alanında ve raporlarda ayrı gösterilir.

### Etiket doğrulama
Etiket yanlışsa (madde numarası hatalı yazıldıysa) sistem doğru bulsa bile "yanlış" sayılır. Her sorunun beklenen maddesi ve referans cevabı kanun metniyle elle kontrol edildi; kaynaktaki cevap güncel kanundan farklıysa kanun esas alındı.

---

## 11. Kod notları

### Türkçe büyük/küçük harf (`tr_lower`, `tr_upper`)
Python'un `"İHALE".lower()` sonucu `i̇hale` (i + birleşik nokta) olur ve `"ISPARTA".lower()` `isparta` olur, ama doğrusu `ısparta`. Türkçe'de **I → ı, İ → i**. `tr_lower` önce bu iki harfi elle çevirir, sonra `.lower()` çağırır. `tr_upper` da `i → İ, ı → I` yapar, "GEÇİCİ MADDE" etiketlerini doğru üretmek için gerekli. Test: `tr_lower("İHALE ISPARTA") == "ihale ısparta"`.

### `Chunk` ve parça kimliği
`Chunk(id, source, madde, part, text, occurrence)`: `part` uzun maddenin kaçıncı dilimi, `occurrence` aynı etiketin kaçıncı geçişi (değiştirici kanun maddeleri için). Embedding'e giden metin: `"{source} {madde}\n{text}"`, yani kaynak ve madde numarası da vektöre dahil.

### `scripts/search.py`
Hızlı deneme aracı: `uv run python -m scripts.search "soru" -k 5`. Çıktı satırı: `sıra. [skor] kaynak madde | metin başı`. Soruyu embed eder, Qdrant'ta en yakın k noktayı bulur. Aramanın ne döndürdüğünü LLM'e gitmeden görmek için kullanılır.

### Test dosyası (`tests/test_text.py`)
6 test: Türkçe küçük harf, tokenize, madde etiketleri, deterministik ID, tekrar eden etiketlerde benzersiz ID, uzun maddenin örtüşmeyle bölünmesi. Çalıştır: `uv run pytest`.

---

## 12. Dipnot temizliği, hibrit, embedding modeli

### Dipnot temizliği
PDF'lerde sayfa altı dipnotları ("162 2/7/2018 tarihli ve 703 sayılı KHK ile ... değiştirilmiştir.") pypdf ile madde metninin arasına karışıyordu. `strip_footnotes` bunları **başlangıç** (satır başı: numara + tarih + "tarihli") ve **bitiş** (-mıştır./-miştir. ile biten satır) desenleriyle siler. Bitiş 8 satır içinde bulunamazsa blok silinmez (madde metnini yanlışlıkla silmemek için **muhafazakâr** tasarım). Sonuç: 657'nin %16'sı dipnottu, dipnotların ~%97'si yakalandı.

**Nasıl karar verildi?** Temizlik ilk önce ayrı bir koleksiyona yazıldı, eskisi yanında durdu; tek değişkenin (dipnot) etkisi aynı sorularla ölçüldü, R@1 arttı ve temizlik varsayılan oldu. Bir parçayı çıkarıp/ekleyip etkisini ölçmeye **ablation** denir. `--keep-footnotes` ile dipnotlu hâl hâlâ üretilebilir.

### Hibrit arama neden kaybetti?
RRF iki listeye **eşit** ağırlık verir. BM25 dense'ten zayıfsa (madde parçalarında R@5 0.795 ile 0.925), BM25'in yanlış ama üst sıralardaki sonuçları birleştirilmiş listeye girip doğru sonucu aşağı iter. Hibrit genelde iyi sonuç verir, ama **ölçmeden varsayılmamalı**.

### kv45 örneği: BM25 neden yanıldı?
Soru: "Kişisel Verileri Koruma Kurulu kaç üyeden oluşur?"
- **M26 ve M19** (yanlış, 1. ve 2. sıra): kurum adını birebir içeriyorlar ("Kişisel Verileri Koruma Uzmanı", "Kişisel Verileri Koruma Kurumu").
- **M21** (doğru, 18. sıra): "Kurul, dokuz üyeden oluşur" cümlesi burada. Ama kurum adını tekrar etmiyor, sadece "Kurul" diyor. Ve uzun; BM25'in uzunluk düzeltmesi skorunu düşürüyor.

### Özet: "Hibrit arama kullandın mı?"
> "Denedim ve ölçtüm. Madde parçalarında dense R@5 0.925, BM25 0.795, RRF ile hibrit 0.915; sabit ve anlamsal parçalamada da hibrit dense'in altında kaldı. Eşit ağırlıklı RRF zayıf listenin hatalarını taşıdı. RRF ağırlığını ayarlayabilirdim ama 100 soruda bu test setine göre ayar olurdu, yapmadım. Asıl kazanç soruyu ve parçayı birlikte okuyan reranker'dan geldi: R@5 0.985."

### Embedding modeli karşılaştırması: bge-m3 / Bilge-embedding-1B
Aynı 643 madde parçası iki modelle ayrı koleksiyonlara indekslendi (`mevzuat_clean` bge-m3, `mevzuat_bilge` Bilge), aynı 100 soru soruldu. Tek değişken embedding modeli.

| | Dense R@5 | Dense MRR | Dense + reranker R@5 |
|---|---|---|---|
| bge-m3 (568M, 1024 boyut) | 0.925 | 0.863 | 0.985 |
| Bilge-embedding-1B (1.3B, 2048 boyut) | **0.980** | **0.899** | 0.975 |

- **Talimatlı embedding (instruction-aware):** Bilge soruyu "Yönerge: Bir soru verildiğinde, soruyu yanıtlayan pasajları getirin / Sorgu: ..." diye, maddeyi düz metin olarak kodlar. Soru ile cevap farklı türde metinler olduğu için model ikisini farklı ele alır (asimetrik arama). bge-m3'te ikisi aynı kodlanır. İndekslerken ve ararken aynı kural uyulmazsa vektörler uyuşmaz; bu yüzden `app/embed.py` koleksiyona göre modeli ve soru/belge türünü seçer.
- **Neden Türkçe model kazandı:** kazanç KVKK sorularında (R@5 0.90 → 0.98). "Kurul kaç üyeden oluşur" sorusunu bge-m3 11. sıraya, Bilge 1. sıraya koydu; "Kurul" ile "Kişisel Verileri Koruma Kurulu" arasındaki bağı Türkçe ağırlıklı eğitilmiş modelin daha iyi kurduğunu düşünüyoruz (bu bir yorum, ayrıca ölçülmedi).
- **Reranker farkı kapatıyor:** reranker ilk 20 adayı yeniden sıraladığı için iki modelin de havuzu yeterli. Yani Bilge, reranker'ın ~2 sn'lik işini embedding aşamasında ~0.13 sn'de yapıyor.
- **Neden varsayılan olmadı:** Ollama'da yok; Hugging Face'te **gated** (erişim kısıtlı: lisans onayı ve giriş gerekiyor), 2.5 GB ve torch istiyor, Docker imajına girmiyor.
- **Teknik terimler:** **MPS** (Metal Performance Shaders) Mac GPU'sunda torch çalıştırma yolu. **bf16** (bfloat16) sayıları 16 bitte tutan biçim: bellek yarıya iner, embedding kalitesi pratikte değişmez. **trust_remote_code** modelin kendi Python kodunu (burada çift yönlü Llama) çalıştırmaya izin verir; çalıştırmadan önce kodu okuduk (yalnızca torch ve transformers, ağ ya da dosya erişimi yok). **Mean pooling** her token'ın vektörünün ortalamasını alıp tek metin vektörü yapmak.

---

## 13. BASWE projeleriyle karşılaştırma ve teknoloji sözlüğü

Kaynak: 27 AI project.

### En çok benzeyen projeler
1. **"RAG Pipeline with Hybrid Search Over Internal Docs"** (15'lik rehber, Proje 6): Neredeyse birebir aynı. Dense + BM25, RRF, reranker, citation doğrulama, "bilmiyorum" davranışı, elle yazılmış altın set (cevapsız ve çok adımlı sorular dahil), chunking karşılaştırması, FastAPI `/v1/ask`, Qdrant, Docker.
2. **"Groundtruth"** (6'lık kısa rehber, Proje 04): Bizim eval tarafımız. Kategori bazlı Recall@k ve MRR, üç yapılandırma karşılaştırması (chunk, hibrit/dense, reranker), CI kapısı, "hâlâ başarısız olan sorular ve nedeni" analizi.

**Fark:** Rehberlerdeki projeler OpenAI veya Claude API kullanıyor. Biz veri kurum dışına çıkmasın diye her şeyi kurum içinde, açık ağırlıklı modellerle (Qwen, bge-m3, Ollama) çalıştırıyoruz. MCP + TypeScript'i RAG ve eval ile birlikte kapsayan bir proje rehberlerde yok. En yakını 15'lik rehberdeki Proje 15 ("Custom + MCP" araç katmanı).

### Bizde de olan yapılar
| Bizdeki yapı | Durum | Rehberde nerede |
|---|---|---|
| Madde bazlı chunking | ✅ | Hybrid RAG ("yapı farkında bölme") |
| Deterministik ID, idempotent ingest | ✅ | KG-RAG ("CREATE yerine MERGE") |
| Qdrant + HNSW; ölçmeden üst katman kurmamak | ✅ | KG-RAG Faz 2 |
| BM25 + RRF hibrit arama | ✅ | Hybrid RAG |
| Kategori bazlı Recall@k / MRR | ✅ | Groundtruth |
| Elle doğrulanmış, dış kaynaklı altın set | ✅ | Regression Detection, Hybrid RAG, Groundtruth |
| "Altın seti LLM'e üretme" uyarısı | ✅ | Regression Detection |
| Yapılandırma karşılaştırma + "işe yaramayanlar" bölümü | ✅ | Groundtruth, 6'lık rehber giriş sayfası |
| Prompt'lar sürümlü YAML'da | ✅ | Regression Detection, Prompt Versioning |
| Streamlit arayüz | ✅ | Çoğu proje |
| Reranker (top 20 → top 5) | ✅ | Hybrid RAG, Fieldnote |
| Citation doğrulama | ✅ | Hybrid RAG, KG-RAG Faz 4 |
| FastAPI `/ask`, `/metrics` | ✅ | Hybrid RAG, Research Assistant, Gateway |
| SQL aracı: sadece SELECT, salt-okunur kullanıcı | ✅ | Text-to-SQL |
| LLM karşılaştırması (Qwen / Llama) | ⛔ kesildi | Cost Autopilot, Slotfill |
| Embedding modeli karşılaştırması (bge-m3 / Bilge-1B) | ✅ | Hybrid RAG, Groundtruth |
| CI kapısı (Recall@10 1 sorudan fazla düşerse PR kırılır) | ✅ | Regression Detection, Groundtruth, LLM-as-Judge |
| LLM hakem: cevap doğruluğu, soruyla ilgililik, faithfulness, atıf doğruluğu; human evaluation ve ikinci hakem | ✅ | Hybrid RAG, Groundtruth, LLM-as-Judge |
| Parçalama stratejisi karşılaştırması (sabit, yapıya duyarlı, anlamsal; retrieval) | ✅ | Hybrid RAG, Groundtruth |
| Güven puanı ve eşik altında cevap vermeme | ⛔ kesildi | Hybrid RAG |
| Docker Compose + seed script | ✅ | Hybrid RAG |
| `/documents`, `/ingest` | ⛔ kesildi | Hybrid RAG |

### Teknoloji sözlüğü
✅ projede var · 🔜 planda var · işaretsiz: kullanmıyoruz

**Dil**
- **Python** ✅: Yapay zekâ araçlarının standart dili.
- **TypeScript** ✅: Tipli JavaScript. MCP sunucusu ve agent (`mcp/`).
- **Go**: Hızlı, eşzamanlılığı güçlü dil. Gateway/proxy servislerde tercih edilir.

**LLM ve modeller**
- **OpenAI API (GPT-4o, 4o-mini), Claude API (Sonnet, Haiku, Opus)**: Bulut LLM servisleri. Veri dışarı gittiği için kullanmıyoruz.
- **Ollama** ✅: Açık modelleri yerelde tek komutla çalıştırır.
- **vLLM** 🔜 (anlatım): Üretimde GPU üzerinde çok kullanıcıya hizmet veren LLM sunucusu.
- **Llama 3.1 8B** ⛔: Açık ağırlıklı model. Qwen ile karşılaştırma (4.5) kesildi; gerekçe PLAN'da (Kesilenler).
- **LiteLLM**: Farklı LLM sağlayıcılarını tek API arkasında birleştirir.
- **instructor**: LLM çıktısını Pydantic şemasına uymaya zorlar.

**Embedding ve arama**
- **text-embedding-3-small**: OpenAI embedding modeli. Bizdeki karşılığı **bge-m3** ✅.
- **Bilge-embedding-1B** ✅ (karşılaştırma): TÜBİTAK BİLGEM'in Türkçe embedding modeli, Hugging Face'ten; `mevzuat_bilge` koleksiyonu (bkz. bölüm 12).
- **SigLIP / CLIP**: Görselleri vektöre çevirir (çok kipli RAG).
- **Whisper**: Sesi yazıya çevirir.
- **BM25 / rank_bm25** ✅: Anahtar kelime araması.
- **RRF** ✅: İki sıralı listeyi sıralara bakarak birleştirir.
- **Cross-encoder reranker** ✅: Soruyu ve parçayı birlikte okuyup yeniden sıralar.
- **LangChain text splitters**: Hazır parçalama araçları. Biz madde bazlı bölmeyi kendimiz yazdık.

**Veritabanları**
- **Qdrant** ✅: Vektör veritabanı.
- **ChromaDB**: Dosya tabanlı, sunucu gerektirmeyen vektör veritabanı.
- **pgvector**: PostgreSQL'e vektör araması ekleyen eklenti.
- **Redis + RedisVL**: Bellek içi hızlı veri deposu. RedisVL ile vektör araması (önbellek için).
- **Neo4j (Cypher)**: Graf veritabanı. Varlıklar ve ilişkiler üzerinden çok adımlı soru yanıtlar.
- **SQLite** ✅ / **PostgreSQL, DuckDB**: İlişkisel veritabanları. `query_db` SQLite kullanıyor (salt-okunur).
- **ClickHouse**: Büyük log verisi için analitik veritabanı.
- **SQLAlchemy**: Python'dan veritabanına bağlanma, şemayı otomatik okuma.
- **sqlparse**: SQL'i çalıştırmadan önce çözümler. Guardrail için.

**Ajanlar ve araçlar**
- **LangGraph**: Ajan akışını durum makinesi olarak kurar (düğüm, kenar, döngü sınırı).
- **MCP** ✅: Modelin araçlara standart protokolle bağlanması (bkz. bölüm 15).
- **Tavily**: Ajanlar için web arama API'si.
- **Pydantic** ✅: Veri tiplerini doğrular. Ajanlar arası "tipli devir" için.

**Değerlendirme**
- **RAGAS, DeepEval**: Hazır RAG metrikleri (faithfulness, relevance) ve CI entegrasyonu. Biz metrikleri kendimiz yazdık.
- **lm-eval-harness**: Standart benchmark'larla model ölçer.
- **LLM-as-judge** ✅: Bir modelin başka bir modelin cevabını puanlaması. Bizde `qwen2.5:14b` hakem, `qwen2.5:7b` cevaplayan (Faz 4.4). Hakem yalnızca etiket verir (correct/partial/incorrect, relevance, iddia bağlamda mı, atıf destekliyor mu); skorları kod hesaplar.
- **Faithfulness** ✅: Cevaptaki iddiaların ne kadarının bağlamda dayanağı olduğu. Doğrulukla aynı şey değil: bağlamı aynen aktaran ama soruyu kaçıran cevap faithful olup yanlış olabilir.
- **Cohen kappa, Spearman**: Hakem modelin insanla ne kadar uyuştuğunu ölçen istatistikler.
- **scipy.stats**: A/B testinde anlamlılık testi (t-test).

**Güvenlik**
- **garak, PyRIT**: Hazır saldırı setleriyle otomatik red-team.
- **OWASP LLM Top 10**: LLM uygulamalarının en yaygın 10 açığının listesi.

**Fine-tuning**
- **LoRA / QLoRA**: Modelin tamamı yerine küçük bir adaptör eğitir. QLoRA aynısını 4-bit sıkıştırılmış modelle yapar.
- **HF PEFT, TRL, transformers, PyTorch**: Bunun standart kütüphaneleri.
- **Unsloth, Axolotl**: Eğitimi hızlandıran/kolaylaştıran araçlar.
- **W&B, MLflow**: Deney takibi (loss eğrileri, hiperparametreler).

**Altyapı ve gözlemlenebilirlik**
- **FastAPI** ✅: Python REST API çatısı (`app/api.py`).
- **Docker, docker-compose** ✅: Konteyner.
- **Prometheus** ✅ (yalnızca `/metrics` formatı; toplayıcı sunucu kurulmadı): Metrik toplar. **Grafana**: Panoda gösterir.
- **OpenTelemetry**: Her adımı "span" ile izleyen dağıtık izleme.
- **Celery**: Arka plan görev kuyruğu. **Cron**: Zamanlanmış işler.
- **Token bucket**: Hız sınırlama algoritması.
- **Circuit breaker**: Bozulan sağlayıcıya istek göndermeyi geçici olarak keser.

**Arayüz ve CI**
- **Streamlit** ✅: Hızlı Python arayüzü. **React**: Web arayüzü kütüphanesi.
- **GitHub Actions** ✅: Her push ve pull request'te testleri, PR'da retrieval kapısını çalıştırır.
- **Slack webhooks**: Uyarıları Slack'e gönderir. **PyGithub**: Koddan PR/issue açar.

**Belge işleme ve klasik ML**
- **Tesseract, EasyOCR**: Taranmış belgeden yazı çıkarır (OCR).
- **PyMuPDF**: PDF'ten metin çıkarır. Bizdeki karşılığı **pypdf** ✅.
- **scikit-learn**: Klasik makine öğrenmesi. **HDBSCAN**: Benzer soruları gruplayan kümeleme.


---

## 14. Cevap ölçümü, ret türleri, hakem, API

### Arama hatası mı, model hatası mı?
Model "cevap bulunamadı" dediğinde iki ayrı sebep olabilir:
- **Arama kaçırdı:** doğru madde modele verilen 5 maddede hiç yok. Ret aslında **doğru davranış**; düzeltilecek yer arama.
- **Model kaçırdı:** doğru madde bağlamda var ama model reddetti. Düzeltilecek yer prompt ya da model.
Bu ayrım `scripts/run_answers.py` raporunda her yanlış ret için ayrı sayılıyor. Bir RAG hatasını ayıklarken ilk soru bu: sorun aramada mı, modelde mi?

### Ret türleri: düz ret, gerekçeli ret, çelişkili cevap
- **Düz ret:** "Sağlanan mevzuat metinlerinde bu sorunun cevabı bulunamadı." Atıf yok.
- **Gerekçeli ret:** önce ret cümlesi, sonra hangi maddenin neden cevap olmadığı atıfla ("...bulunamadı. [K2] madde 17 fesadı düzenliyor ama süre yok"). Doğru davranış, ret sayılır.
- **Çelişkili cevap:** önce atıflı bilgi verip sonra "cevap bulunamadı" demek. Kullanıcı cevap var mı yok mu anlayamaz. Kod bunu tespit edip uyarı gösterir (`Answer.issues()`).
Kural: ilk cümle ret ise ret, değilse ve ret cümlesi + atıf varsa çelişkili.

### Etiket hatası
Değerlendirme verisi de hatalı olabilir. Agent setinde a02 "kaç madde mülga?" diye soruyor; ilk etiket yalnızca 74'ü (asıl + geçici + ek) kabul ediyordu. Model 49 dedi (yalnızca asıl maddeler). Soru "asıl" demediği ve araç açıklaması asıl madde filtresini önerdiği için 49 da doğru sayıldı. Kural: "model yanlış" demeden önce kaynağa bak; düzeltmeyi gizleme, gerekçesiyle kayıt altına al (`note` alanı).

### Kod kontrolü neyi yakalamaz?
Citation ve ret kontrolleri **biçimi** ölçer: atıf geçerli mi, ret doğru yerde mi. **İçeriği** ölçmez. Bir cevap beklenenin tam tersini söyleyip ("memur kooperatif yönetiminde görev alamaz"; doğrusu: alabilir) geçerli bir maddeye atıf yaparsa bütün kod kontrollerinden temiz geçer. İçerik için cevabı referans cevapla ve kaynak metinle karşılaştıran bir hakem gerekir (Faz 4.4).

### Hakemi kim denetler?
LLM hakem de hata yapar. v1 "kısmen" kararında cömertti: beklenenin tersini söyleyen bir cevaba (dm46) kısmen verdi. v2'de hakem önce beklenen ve cevaptaki ana hükmü yazıyor, sonra karar veriyor; insanla uyum 5/10'dan 8/10'a çıktı. Hakemi denetlemenin iki yolu kullanıldı: 10 kararın elle kontrolü (human evaluation) ve 87 kararın ikinci bir hakemle (Claude Opus 5.5) yeniden etiketlenmesi. İkincisi hatanın nerede toplandığını gösterdi: incorrect kararları neredeyse hep doğru, partial kararlarının yarısı tartışmalı. Hakemin insanla uyumu ölçülmeden skoru mutlak doğru sayılmaz. Hakemin cevaplayanla aynı aileden olması (ikisi de Qwen2.5) ayrıca bir yanlılık riski; farklı aileden ikinci hakem bunu kısmen dengeliyor.

### Sorgu yeniden yazma (query rewriting)
Aramadan önce LLM'e soruyu kanun diline çevirtmek: "bütün memurlar anlaşıp işe gitmese" → "memurların toplu olarak görevlerine gelmemesi". Arama kaçışlarının (ör. kv49 "Kurumun gelirleri nelerdir?": doğru madde dense'te 18. sırada) muhtemel çözümü. Maliyeti: her soruda bir LLM çağrısı daha.

### API: FastAPI, 422 ile 503, /health, /metrics
- **422:** kullanıcının girdisi hatalı (boş soru, bilinmeyen yöntem). Kullanıcı düzeltmeli.
- **503:** sistemin bağımlı olduğu servis (Ollama, Qdrant) cevap vermiyor. Kullanıcının suçu değil, tekrar denenebilir.
- **/health:** her bağımlılığı ayrı kontrol eder. Kubernetes "bu pod sağlıklı mı?" sorusunu buna sorar.
- **/metrics:** Prometheus formatında sayaçlar ve histogramlar (istek süresi, arama ve üretim süresi, ret ve çelişkili cevap sayısı). Grafana panosu bunları okur.
- **Girdi doğrulama:** prompt sürümü ve koleksiyon adı dosya yoluna dönüştüğü için serbest metin kabul edilmez; "../../etc/passwd" gibi **yol geçişi (path traversal)** saldırısına kapalı.

### Determinizm
temperature 0 + sabit seed ile bile Ollama çıktısı küçük farklar gösterebiliyor (önbellek durumu, toplu işleme). Bu yüzden bir değişikliğin etkisini ölçerken 1-2 soruluk fark gürültü olabilir; kararı tek bir koşuya dayandırmamak gerekir.

---

## 15. Faz 3: MCP, agent, SQL aracı

### MCP'nin parçaları
- **Araç (tool):** modelin çağırabildiği bir fonksiyon. Adı, açıklaması ve girdi şeması var. Açıklama modele "bu aracı ne zaman kullan" diye yazılan metindir; `query_db`'nin açıklamasında veritabanı şeması da var, model sütun adlarını oradan öğreniyor.
- **Sunucu (server):** araçları sunan program (`mcp/src/server.ts`). Bizde ince bir katman: arama ve SQL Python API'sinde, sunucu bunları araç olarak açar. Mantık tek yerde kalır.
- **İstemci (client):** sunucuya bağlanıp araçları kullanan taraf. Claude Desktop, MCP Inspector ya da bizim agent.
- **JSON-RPC:** mesaj biçimi. İki temel çağrı: `tools/list` (hangi araçlar var?) ve `tools/call` (şu aracı şu argümanla çalıştır).
- **stdio'da stdout kutsal:** stdout JSON-RPC kanalı olduğu için sunucu oraya log yazarsa protokol bozulur. Loglar stderr'e.
- **`isError`:** araç hata verdiğinde sunucu çökmez, hata metnini sonuç olarak döner. Model hatayı okuyup düzeltebilir.
- **`readOnlyHint`:** aracın hiçbir şeyi değiştirmediğini istemciye bildiren işaret. İstemci buna bakıp onay sormadan çalıştırabilir.
- **zod şeması:** aracın girdisini TypeScript'te tanımlarız, SDK bunu JSON Schema'ya çevirip modele verir. `kanun` alanı yalnızca 2 kanun numarasını kabul eder (`enum`).
- **MCP Inspector:** sunucuyu modelsiz test etmek için resmi araç. Araçları listeler, elle çağırır.

### Tool calling ve agent döngüsü
- **Tool calling:** modele araç listesi verilir, model düz metin yerine "şu aracı şu argümanla çağır" diye yapılandırılmış bir cevap döner. Qwen bunu Ollama'nın `/api/chat` ucunda `tools` alanıyla yapıyor. Aracı **model çalıştırmaz**; çalıştıran bizim kodumuz.
- **Agent döngüsü:** soru → model araç ister → kod aracı MCP üzerinden çalıştırır → sonuç modele geri verilir → model ya yeni araç ister ya da cevap yazar. **Adım sınırı** (6 model çağrısı) sonsuz döngüyü keser.
- **RAG ile agent farkı:** RAG'de akış sabit (her zaman önce arama, sonra LLM). Agent'ta model hangi aracı, kaç kez, hangi sırayla kullanacağına kendisi karar verir. "6698'de kaç madde var ve 21. madde ne diyor?" sorusu sabit RAG ile cevaplanamaz: sayma SQL ister, madde metni başka araç.
- **Araç hatasını modele geri vermek:** SQL yanlışsa hata metni (şemayla birlikte) modele gider, model sorguyu düzeltip aynı aracı tekrar çağırır. Model hatayı düzeltmek yerine başka araca geçerse tahmin etmeye başlar: agent-v1 a04'te böyle yaptı ve "1127 madde" uydurdu. agent-v2'nin kuralı: hata alınca aynı aracı düzelterek tekrar çağır.
- **Argüman onarımı (`repairArgs`):** Qwen iki aracı aynı adımda çağırınca argümanı iç içe gönderiyor. Kod yalnızca bu bilinen durumu düzeltiyor ve her düzeltmeyi kayda geçiriyor; başka hiçbir argümana dokunmuyor.
- **Araç çıktısı kırpma:** 657 m.4 tek başına 8000+ karakter. Çıktı 3000 karakterde kesiliyor, yoksa bağlam penceresi dolar.
- **Sahte model ile test:** gerçek model yavaş ve her seferinde farklı olabilir. Testlerde "senaryolu" sahte model kullanılıyor (sırayla önceden yazılmış cevapları döner); döngünün mantığı (hata geri verme, adım sınırı) modelden bağımsız test ediliyor. MCP sunucusu testlerde bellekte çalışıyor (`InMemoryTransport`).

### TypeScript'i derlemeden çalıştırmak
Node 23.6+ `.ts` dosyasındaki tip yazımlarını silip doğrudan çalıştırıyor (**type stripping**). Şartı: yalnızca silinebilir TypeScript (`enum`, constructor parameter property gibi JavaScript'e çevrilmesi gereken yapılar yok). `tsc` yalnızca tip kontrolü için (`npm run typecheck`).

### SQL aracının güvenliği: derinlemesine savunma
Model SQL yazdığı için girdi güvenilmez. Tek bir kontrol yerine üst üste katlar; biri atlatılırsa diğeri tutar.
- **Metin kontrolü:** kaba ve hızlı; anlaşılır hata mesajı verir. Ama `WITH x AS (SELECT 1) DELETE ...` ile atlatılabilir: SELECT'le başlamıyor, `WITH` ile başlıyor.
- **SQLite yetkilendiricisi (authorizer):** motor her işlemden (okuma, yazma, ATTACH, PRAGMA, fonksiyon) önce bir fonksiyona "izin var mı?" diye sorar. Metin ne olursa olsun yazma motor seviyesinde reddedilir.
- **Salt-okunur bağlantı:** `mode=ro` + `query_only`. PostgreSQL'deki "yalnızca SELECT yetkili kullanıcı"nın karşılığı.
- **Kaynak sınırı:** süre ve satır. Sonsuz özyinelemeli sorgu veri bozmaz ama sunucuyu kilitler.
Her kat, diğeri kapatılarak ayrı test edildi: "iki katım var" demek yetmez, ikisinin de tek başına çalıştığı gösterilmeli. **Modelin iyi davranmasına güvenmeyen savunma** budur.

### Ölçmeden kural eklememek
Agent-v1'in üç hatası için önce sunucu tarafında bir değişiklik (SQL hatasında şemayı göster) tek başına denendi: etkisi yoktu. Sonra prompt değişti (agent-v2): 5/8 → 6/8. İki değişiklik ayrı ölçülmeseydi hangisinin işe yaradığı bilinmezdi. 8 soruda bir soru 12.5 puan; küçük farklar gürültü olabilir.

