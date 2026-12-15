# Sonuçlar

Bütün ölçümler aynı 100 soruyla (`eval/golden.jsonl`, hash `7159cb6dd5`) ve aynı korpusla (657 Devlet Memurları, 6698 KVKK) yapıldı. Satırlar bu yüzden doğrudan karşılaştırılabilir. Notlar: [notlar/sonuclar.md](notlar/sonuclar.md).

## 1. Parçalama × arama yöntemi

```bash
uv run python -m scripts.ingest                                                   # madde → mevzuat_clean
uv run python -m scripts.ingest --strategy fixed --collection mevzuat_fixed       # sabit boyut
uv run python -m scripts.ingest --strategy semantic --collection mevzuat_semantic # anlamsal, cümleleri embed eder
uv run python -m scripts.run_eval --name fixed_dense --retriever dense --collection mevzuat_fixed
```

Reranker'lı yöntemler torch ister (`uv sync --group rerank`). Her çalıştırma `results/<parçalama>_<yöntem>/` altına `rapor.md`, `metrics.json` (köken kırılımıyla) ve `per_question.jsonl` (her sorunun sırası ve ilk 5 sonucu) yazar.

| Parçalama | Yöntem | R@1 | R@5 | R@10 | MRR |
|---|---|---|---|---|---|
| Madde (643 parça) | dense | 0.780 | 0.925 | 0.965 | 0.863 |
| | BM25 | 0.540 | 0.795 | 0.865 | 0.661 |
| | hibrit (RRF) | 0.665 | 0.915 | 0.945 | 0.784 |
| | dense + reranker | 0.830 | **0.985** | 0.990 | 0.902 |
| | hibrit + reranker | 0.830 | **0.985** | 0.985 | 0.903 |
| Sabit boyut (768 parça) | dense | 0.775 | 0.960 | 0.980 | 0.860 |
| | BM25 | 0.600 | 0.845 | 0.905 | 0.723 |
| | hibrit (RRF) | 0.760 | 0.945 | 0.970 | 0.851 |
| | dense + reranker | **0.880** | **0.985** | **0.990** | **0.935** |
| | hibrit + reranker | **0.880** | 0.970 | 0.970 | 0.927 |
| Anlamsal (535 parça) | dense | 0.765 | 0.945 | 0.970 | 0.850 |
| | BM25 | 0.580 | 0.825 | 0.885 | 0.697 |
| | hibrit (RRF) | 0.740 | 0.915 | 0.945 | 0.816 |
| | dense + reranker | 0.865 | 0.970 | 0.980 | 0.913 |
| | hibrit + reranker | 0.875 | 0.965 | 0.975 | 0.919 |

Köken kırılımı (madde, R@5 dense → dense + reranker): `web_kvkk_100_soru` (50) 0.90 → 0.98, `web_akdeniz_657_test` (37) 0.97 → 1.00, `web_memurlar_net_izinler` (10) 0.90 → 1.00, `web_kvkk_100_soru_birlesik` (3, çok maddeli) 0.83 → 0.83.

**Stratejiler:**
- **Madde:** kanun madde sınırından bölünür, uzun madde parçalara ayrılır; dipnotlar temizlenir. Parçanın etiketi kesin (`657 MADDE 104`).
- **Sabit boyut:** 800 karakter, 160 örtüşme; madde sınırına bakmaz.
- **Anlamsal:** ardışık cümlelerin embedding'leri arasındaki uzaklık 75. yüzdeliği aşınca bölünür (200-1500 karakter). Eşik recall'a bakılmadan, parça boyutu madde stratejisine yakın olsun diye seçildi (medyan 758 / 795 / 889 karakter).

**Kural ve sınırı:** sabit ve anlamsal parça birden çok maddeyi kapsayabilir. Parça bir maddeyle en az 100 karakter (madde daha kısaysa tamamı) örtüşüyorsa o maddeyi kapsar ve kapsadığı her madde için isabet sayılır; parça tek sıra sayılır. Bu kural çok maddeli parçayı kayırıyor:

| Dense, ilk 5 parça | Madde | Sabit | Anlamsal |
|---|---|---|---|
| Kapsanan madde sayısı (ortalama) | 4.3 | 6.0 | 7.0 |
| R@5 (kural) | 0.925 | 0.960 | 0.945 |
| R@5 (yalnızca parçanın ilk maddesi) | 0.925 | 0.755 | 0.765 |

Gerçek değer iki satır arasında. **Karar:** varsayılan madde + dense; kesin `MADDE X` atıfı yalnızca madde parçalarıyla mümkün. Reranker en büyük kazancı veriyor (R@1 +5-11 puan) ama soru başına ~2 sn ekliyor; seçenek olarak açık. Hibrit üç stratejide de dense'in altında.

**Not: BM25 neden zayıf?** BM25 yalnızca birebir aynı kelimeyi eşleştirir; tokenizer'da (`app/text.py`) Türkçe kök bulma yok, "izni" ile "izin" eşleşmiyor. Bunu düzeltmek de farkı tam kapatmaz: sorular günlük dille, kanun resmî dille yazılmış.

### Embedding modeli: bge-m3 / Bilge-embedding-1B

```bash
uv run --group rerank hf auth login                                         # model lisans onaylı ve erişimi kısıtlı (gated)
uv run --group rerank python -m scripts.ingest --collection mevzuat_bilge   # 643 madde parçası, MPS'te ~3 dk
uv run --group rerank python -m scripts.run_eval --name bilge_dense --retriever dense --collection mevzuat_bilge
```

Koleksiyon → model eşlemesi `app/embed.py` (`EMBED_MODELS`); `mevzuat_bilge` Bilge ile, diğerleri bge-m3 ile kodlanır. Bilge soruya model kartındaki talimatı ekler ("Yönerge: Bir soru verildiğinde, soruyu yanıtlayan pasajları getirin / Sorgu: "), maddeye eklemez; mean pooling + L2 normalize, bf16.

| Embedding | Yöntem | R@1 | R@5 | R@10 | MRR | 100 soru |
|---|---|---|---|---|---|---|
| bge-m3 | dense | 0.780 | 0.925 | 0.965 | 0.863 | 7.6 sn |
| Bilge-1B | dense | **0.820** | **0.980** | **0.990** | 0.899 | 12.8 sn |
| bge-m3 | hibrit (RRF) | 0.665 | 0.915 | 0.945 | 0.784 | 7.3 sn |
| Bilge-1B | hibrit (RRF) | 0.725 | 0.905 | 0.965 | 0.823 | 12.9 sn |
| bge-m3 | dense + reranker | 0.830 | **0.985** | **0.990** | 0.902 | 200 sn |
| Bilge-1B | dense + reranker | **0.840** | 0.975 | **0.990** | **0.905** | 195 sn |
| bge-m3 | hibrit + reranker | 0.830 | **0.985** | 0.985 | 0.903 | 194 sn |
| Bilge-1B | hibrit + reranker | **0.840** | **0.985** | 0.985 | **0.905** | 196 sn |

Köken kırılımı (dense R@5, bge-m3 → Bilge): KVKK 100 soru (50) 0.90 → 0.98, KVKK birleşik (3) 0.83 → 1.00, 657 testi (37) 0.97 → 0.97, memurlar.net (10) 0.90 → 1.00.

- **Soru soru (dense, 26 soruda sıra değişti):** Bilge'nin öne çıkardıkları kv45 "Kurul kaç üyeden oluşur" 11 → 1, kv49 "Kurumun gelirleri" 18 → 1, kv03 "KVKK kimleri kapsar" 7 → 1, kv05 "kısmi istisna" 7 → 1, dm47 "askere giden memur" 6 → 1, kv01 yok → 2. Geriye düşürdükleri kv14 "ne kadar saklanabilir" 1 → 7, dm31 "geçici personel" 7 → ilk 10'da yok. Kalan değişimler 1 ↔ 2-3 arası.
- **Reranker farkı kapatıyor:** reranker ilk 20 adayı yeniden sıraladığı için iki modelin aday havuzu yeterince iyi; sonuç 0.975-0.985.
- **Maliyet:** Bilge 2.5 GB (bf16), torch + transformers ister, Ollama'da yok; ilk indeksleme MPS'te 3 dk 16 sn. Sorgu başına embedding ~0.13 sn (bge-m3 ~0.08 sn).
- **Karar:** varsayılan bge-m3 kalıyor (Ollama ile tek kurulum, Docker'da çalışıyor). Reranker kullanılamayan bir ortamda Bilge, dense aramayı reranker seviyesine en ucuz yoldan çıkarıyor.

## 2. Cevap üretimi: prompt v1 / v2 / v3

```bash
uv run python -m scripts.run_answers --name answers_v1 --prompt v1         # 100 soru, dense, madde (varsayılan prompt v1)
uv run python -m scripts.run_answers --name deneme --only kv01,dm07        # hızlı deneme
uv run python -m scripts.run_answers --rescore answers_v2                  # LLM'siz yeniden puanla
```

`results/answers_vN/` altına `rapor.md`, `metrics.json`, `answers.jsonl` (her sorunun cevabı, bağlamı, atıfları) yazar. Ölçüm kodla: ret, yanlış ret (model mi arama mı), citation hatası ve uyarısı, çelişkili cevap (hem bilgi hem ret cümlesi).

| Prompt | Cevap verdi | Yanlış ret (model) | Yanlış ret (arama) | Çelişkili | Citation hatası | Citation uyarısı | Beklenen maddeye atıf | Ort. üretim |
|---|---|---|---|---|---|---|---|---|
| v1 | 93 | 4 | 3 | 5 | 6 | 13 | 68 / 93 | 18.1 sn |
| v2 | 87 | 9 | 4 | 4 | 7 | 14 | 70 / 87 | 18.6 sn |
| v3 | 90 | 7 | 3 | 7 | 7 | 16 | 71 / 90 | 19.3 sn |

Promptların farkı ve neden yazıldıkları dosyaların `change_note` alanında (`prompts/answer/`).

- **Hangi sorularda ayrıştılar:** 8 soruda en az bir sürüm reddetti, diğeri cevap verdi. v2 bunların 7'sini reddetti (kv03, kv14, kv20, kv40, dm07, dm39, dm43); v1 yalnızca dm27'yi. 7 sorudan 6'sında doğru madde bağlamdaydı, yani ret modelden.
- **Arama kaçırdı (3-4 soru):** doğru madde ilk 5'te yok (ör. kv01 yürürlük maddesi, kv49 Kurumun gelirleri); ret doğru davranış, düzeltilecek yer arama (reranker bu soruların çoğunu bağlama sokuyor, bkz. bölüm 1).
- **Citation hatası:** bağlamda olmayan `[K6]` gibi bir etiket ya da hiç atıf olmaması. Üç sürümde de 6-7; prompt bunu düzeltmiyor, kod yakalayıp kullanıcıya uyarı gösteriyor.


## 3. Cevap doğruluğu: LLM hakem

```bash
uv run python -m scripts.run_judge --answers answers_v2                    # ~80-130 dk
uv run python -m scripts.run_judge --answers answers_v2 --report-only      # hakemi koşmadan raporu yeniden yaz
uv run python -m scripts.run_judge --answers answers_v2 --only kv01        # deneme, dosya yazmaz
```

Hakem `qwen2.5:14b-instruct`, prompt `prompts/judge/v2.yaml`, temperature 0. Her cevap için önce beklenen ve cevaptaki ana hükmü yazar, sonra etiket verir; skorları kod hesaplar:

- **Answer correctness:** correct = 1 (ana hüküm doğru), partial = 0.5 (yalnızca ikincil kısım eksik/yanlış), incorrect = 0 (ana hüküm yanlış ya da konu dışı). Reddedilen soru hakeme gitmez, 0 sayılır. "Cevaplananda" retleri dışarıda bırakır. Sorulmayan ayrıntı ve atıf biçimi doğruluğu etkilemez.
- **Answer relevance:** relevant 1, partial 0.5, off_topic 0.
- **Faithfulness:** cevaptaki iddiaların yüzde kaçı bağlamda var (soru başına, sonra ortalama).
- **Citation precision:** `[K]` etiketli iddiaların yüzde kaçında etiketin gösterdiği madde iddiayı gerçekten destekliyor (tek havuz).

Hakem de bir model; iki yolla denetlenir: **human evaluation** (katmanlı 10 kararlık örnek, `human_labels.jsonl`) ve **ikinci hakem** (reddedilmeyen bütün cevaplar Claude Opus 5.5 ile aynı tanımlarla etiketlenir, `claude_labels.jsonl`). Klasörde bu dosyalar varsa raporda uyum bölümleri çıkar.

| Kategori / köken | n | Correct | Partial | Incorrect | Ret | Answer correctness | Cevaplananda | Relevance | Faithfulness | Citation precision |
|---|---|---|---|---|---|---|---|---|---|---|
| **TOPLAM** | 100 | 40 | 32 | 15 | 13 | 0.56 | 0.64 | 0.97 | 0.93 | 0.86 |
| KVKK 100 soru | 50 | 22 | 14 | 7 | 7 | 0.58 | 0.67 | 0.96 | 0.95 | 0.88 |
| KVKK birleşik | 3 | 0 | 3 | 0 | 0 | 0.50 | 0.50 | 1.00 | 1.00 | 1.00 |
| 657 eğitim testi | 37 | 17 | 12 | 7 | 1 | 0.62 | 0.64 | 0.97 | 0.94 | 0.82 |
| memurlar.net izinler | 10 | 1 | 3 | 1 | 5 | 0.25 | 0.50 | 1.00 | 0.70 | 0.67 |

Rapor: `results/answers_v2/judge_rapor_v2.md` (her incorrect/partial cevap gerekçesiyle, desteklenmeyen atıflar, elle kontrol listesi).

**İkinci hakem (Claude Opus 5.5, `claude_labels.jsonl`):** reddedilmeyen 87 cevap aynı tanımlarla tek tek etiketlendi; 56 correct, 16 partial, 15 incorrect (answer correctness 0.64, cevaplananda 0.74). Hakemle uyum correctness'te 66/87, relevance'ta 81/87.

| Hakem ↓ / ikinci hakem → | correct | partial | incorrect |
|---|---|---|---|
| correct | 40 | 0 | 0 |
| partial | 15 | 14 | 3 |
| incorrect | 1 | 2 | 12 |

- Hakemin correct dediği hiçbir cevap ikinci hakemde partial ya da incorrect değil: hakem cömert değil.
- Ayrışma partial satırında: sorulmayan ikincil bir ayrıntı eksik diye partial verilen 15 cevap (ör. dm35 "siyasi partiye üye olamaz" doğru, "ideolojik beyan" eksik diye partial). Prompt bunu açıkça istemiyor ("sorulmayan ayrıntı doğruluğu etkilemez"), 14B model yine de uyguluyor.
- Elle kontrol (human evaluation): ⏳ 10 kararlık katmanlı liste raporun sonunda, etiketlenmeyi bekliyor.

**Prompt v1 cevapları (`results/answers_v1/judge_rapor_v2.md`):** aynı hakem, aynı prompt.

| Cevap prompt'u | Correct | Partial | Incorrect | Ret | Answer correctness | Cevaplananda | Relevance | Faithfulness | Citation precision | Desteklenmeyen atıf |
|---|---|---|---|---|---|---|---|---|---|---|
| v1 | 43 | 35 | 14 | 7 | 0.61 | 0.66 | 0.96 | 0.93 | 0.83 | 29 |
| v2 | 40 | 32 | 15 | 13 | 0.56 | 0.64 | 0.97 | 0.93 | 0.86 | 25 |

- v1'de 1 soru etiketsiz: dm02'nin cevabı yalnızca `[1]`, hakem `unknown` verdi; skorlar bu soruyu paydan çıkarıyor (99 soru üzerinden).
- **Ret farkı:** v2'nin reddedip v1'in cevapladığı 7 soru: kv14, dm39 correct; kv40, dm07, dm43 partial; kv03, kv20 incorrect. Tersi tek soru: dm27 (v1 ret, v2 correct). Katı ret kuralı 2 yanlış cevabı engelliyor, karşılığında 5 doğru/yarı doğru cevabı da engelliyor.
- **Köken:** fark en çok memurlar.net'te (v1 0.45, v2 0.25) ve KVKK 100 soruda (0.64 / 0.58); 657 testinde v2 biraz önde (0.61 / 0.62).
- **İkinci hakem (Claude Opus 5.5, `results/answers_v1/claude_labels.jsonl`):** reddedilmeyen 93 cevap aynı tanımlarla etiketlendi; 61 correct, 15 partial, 17 incorrect (answer correctness 0.69, cevaplananda 0.74; v2'de 0.64 / 0.74). Hakemle uyum 68/93 (v2'de 66/87). İki hakem de v1'i önde bulduğu için varsayılan prompt v1 oldu.
- İkinci hakemin v1/v2 farkı: ikisinin de cevapladığı 86 soruda 76'sı aynı etiket; v1 lehine 6 (kv35, kv36, kv42, dm17, dm37, dm46), v2 lehine 4 (kv12, kv31, dm02, dm41). Farkın çoğu v2'nin fazladan reddettiği 7 sorudan: v1 bunların 4'ünü doğru (kv14, dm07, dm39, dm43), 1'ini yarı doğru (kv40), 2'sini yanlış (kv03, kv20) cevaplıyor.
- **v1'in zaafları:** dm02 ve dm18'de cevap yalnızca `[1]` (hakem dm18'e yine de correct dedi: hakem hatası); kv20 ve kv32'de cevabın bir kısmı Çince. Kod kontrolü bunları yakalamıyor: `[1]` geçerli bir atıf sayılıyor, dil kontrolü yok.
- İki sürümün ikisi de cevap verdiğinde (Qwen hakem) etiket 61/86 soruda aynı; geri kalan değişimler iki yöne de (ör. 5 soruda v1 correct, v2 incorrect; 3 soruda tersi): 7B modelin aynı bağlamla farklı cevap üretmesi.

**Hata nerede: arama mı, üretim mi?** Correct olmayan her cevapta beklenen madde, modelin gördüğü ilk 5 parçada var mıydı? Varsa hata üretimde, yoksa aramada (raporlarda "Hata nerede" bölümü, `failure_split`).

| Cevap prompt'u | Karar | Arama (madde bağlamda yok) | Üretim (madde bağlamda) |
|---|---|---|---|
| v1 | incorrect / partial / ret | 2 / 2 / 3 | 12 / 33 / 4 |
| v1 | **toplam** | 7 | **49 (0.875)** |
| v2 | incorrect / partial / ret | 1 / 2 / 4 | 14 / 30 / 9 |
| v2 | **toplam** | 7 | **53 (0.883)** |

- **Darboğaz model, arama değil:** correct olmayan cevapların ~%88'inde doğru madde bağlamdaydı. Arama tarafında bu cevaplar dense ile (R@5 0.925) üretildi; reranker'la R@5 0.985'e çıkıyor, ama bu en fazla 7 soruyu kurtarabilir.
- **İkinci hakemle de aynı:** Claude etiketleriyle v1'de incorrect + partial 32 cevabın 28'inde, retlerle birlikte 39'un 32'sinde (0.82) madde bağlamdaydı.
- **Prompt v2 üretim hatasını azaltmıyor (49 → 53):** artan retler çoğunlukla doğru madde bağlamdayken geliyor (ret: üretim 4 → 9, arama 3 → 4).


## 4. Agent

```bash
uv run uvicorn app.api:app --port 8000          # önce Python API
cd mcp && npm run agent:eval -- --name agent_v2 # 8 çok adımlı soru (eval/agent.jsonl)
```

Agent bir MCP istemcisi (`mcp/src/agent.ts`): sunucudan araç listesini alır, Qwen'e (Ollama tool calling) verir, modelin çağırdığı araçları MCP üzerinden çalıştırır. Ölçüm kodla: **doğru araç** (kullanılan araçlar kabul edilen kümelerden birini kapsıyor) ve **tam bilgi** (cevap, sorunun her parçası için beklenen bilgiyi içeriyor).

- **agent-v1:** araç listesi + genel kurallar.
- **agent-v2:** soruyu parçalara ayır, sayı/tarihi yalnızca araçtan al, hata alınca aynı aracı düzelterek tekrar çağır, son cevapta her parçayı yanıtla. Kurallar genel, belirli bir soruya göre yazılmadı.
- **Argüman onarımı:** Qwen iki aracı aynı adımda çağırınca argümanı iç içe gönderebiliyor (`{"kanun madde": {...}}`). Agent zorunlu alanların hepsi iç nesnedeyse onu kullanıyor (`repairArgs`), her onarım kayda geçiyor.

| Sistem prompt'u | Doğru araç | Tam bilgi | İkisi de | Araç hatası | Onarım | Ort. süre |
|---|---|---|---|---|---|---|
| agent-v1 | 7 / 8 | 7 / 8 | 7 / 8 | 1 | 2 | 19.4 sn |
| agent-v2 | 8 / 8 | 8 / 8 | 8 / 8 | 1 | 1 | 19.2 sn |

- **a03 (v1 ❌):** "KVKK hangi yıl kabul edildi ve 11. maddeye göre haklar nelerdir?" v1 soruyu olduğu gibi tek `search_mevzuat` çağrısına verdi; kabul yılı SQL'de, cevapta eksik kaldı. v2 soruyu parçalayıp `query_db` + `get_madde` çağırdı.
- **a04 şans eseri doğru (ikisinde de):** "En eski kanun hangisi ve kaç asıl maddesi var?" Model ilk SQL'de `maddeler` tablosunda olmayan `kabul_tarihi` sütununa göre sıraladı, hata aldı. Düzeltirken tabloları birleştirmek yerine `ORDER BY kanun_no` yazdı; metin sıralamasında '657' '6698'den önce geldiği için doğru kanun çıktı. Kod kontrolü cevaptaki bilgiye bakıyor (657, 239), akıl yürütmeye bakmıyor. Bu sette 8/8, ajanın tarih sıralamasını doğru yaptığını göstermiyor.
- **Onarım:** iç içe gönderilen argümanın düzeltilmesi (`repairArgs`), sonuç değişmeden kayda geçiyor.


## CI regresyon kapısı

Her PR'da (ve main'e push'ta) aramayı etkileyen bir dosya değiştiyse (parçalama, embedding, arama, ayarlar, ingest, eval, golden set, PDF'ler, bağımlılıklar) GitHub Actions korpusu sıfırdan indeksler, 100 soruyu dense ile koşar ve `scripts/ci_gate.py` ile `eval/ci_baseline.json`'a karşılaştırır.

- **Kural:** Recall@10 referansa göre **1 sorudan fazla** düşerse kırmızı. Çok maddeli sorudaki yarım kayıp yarım soru sayılır.
- **Rapor:** PR'a yorum ve job summary: metrik tablosu, düşen ve yükselen sorular id'leriyle.
- **Karşılaştırılamaz durum:** soru seti hash'i, arama yöntemi ya da koleksiyon referanstakinden farklıysa kapı karşılaştırma yapmadan kırılır ve "referansı güncelle" der.
- **Referans neden CI'ın sonucu:** embedding CI'da CPU'da, geliştirmede GPU'da hesaplanıyor; sıralar çok az farklı çıkabilir.
- **Kanıt:** [demo PR](https://github.com/CemTitor/turkish-legal-rag-eval/pull/1): parçayı 200 karakterde kesen değişiklik Recall@10'u 0.965 → 0.825 düşürdü, kapı kırıldı.

Referansı bilerek güncellemek: workflow'u GitHub'da elle çalıştır (Actions → retrieval-gate → Run workflow), sonra

```bash
gh run download <run-id> -n ci_dense -D results/ci_dense
uv run python -m scripts.ci_gate --run ci_dense --write-baseline   # eval/ci_baseline.json
```

## Arayüzden görmek

```bash
uv run --group ui streamlit run ui/app.py
```

Sonuçları tablo olarak gezmek, yöntemleri karşılaştırmak, arama denemek ve agent'ı çalıştırmak için. Aynı dosyaları okur, yeni veri üretmez.

## Okuma notları

- **R@5 (Recall@5):** doğru madde ilk 5 parçada mı? LLM yalnızca ilk 5'i gördüğü için en önemli sayı.
- **MRR:** doğru madde ne kadar üstte (1. sıra = 1, 2. sıra = 0.5, ...).
- **R@1 sınırı:** çok maddeli 4 soruda iki madde aynı anda 1. sırada olamaz; R@1 karşılaştırmasında R@5 ve MRR'a da bak.
- **Köken:** sorular dört dış kaynaktan (bkz. `eval/README.md`); raporlar her kökeni ayrı gösterir.
