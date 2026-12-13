# Rapor: fixed_hybrid_rerank

- **Tarih:** 2026-12-13
- **Retriever:** `hybrid_rerank`  |  **Koleksiyon:** `mevzuat_fixed`
- **Soru seti:** 100 soru (hash `7159cb6dd5`)
- **Köken dağılımı:** web_kvkk_100_soru: 50, web_kvkk_100_soru_birlesik: 3, web_akdeniz_657_test: 37, web_memurlar_net_izinler: 10
- **Süre:** 118.8 s

## Arama kalitesi (kategori bazlı)

| Kategori | n | Recall@1 | Recall@3 | Recall@5 | Recall@10 | MRR |
|---|---|---|---|---|---|---|
| tek_madde | 96 | 0.89 | 0.97 | 0.97 | 0.97 | 0.92 |
| cok_madde | 4 | 0.75 | 0.88 | 1.00 | 1.00 | 1.00 |
| **TOPLAM** | 100 | 0.88 | 0.96 | 0.97 | 0.97 | 0.93 |

## Köken bazlı (sızıntı payı)

Soruyu kim yazdı? LLM maddeye bakarak yazdıysa maddenin kelimelerini kullanır ve arama kolaylaşır.

| Köken | n | Recall@1 | Recall@5 | MRR |
|---|---|---|---|---|
| web_kvkk_100_soru | 50 | 0.86 | 0.96 | 0.91 |
| web_kvkk_100_soru_birlesik | 3 | 0.83 | 1.00 | 1.00 |
| web_akdeniz_657_test | 37 | 0.91 | 0.97 | 0.94 |
| web_memurlar_net_izinler | 10 | 0.90 | 1.00 | 0.95 |

Not: cok_madde'de iki madde aynı anda 1. sırada olamaz, bu yüzden Recall@1 en fazla 0.50 olur ve TOPLAM Recall@1'i aşağı çeker. Fazlar arası karşılaştırmada Recall@5 ve MRR'a bak.

## İdeal sırada gelmeyen sorular

Tek maddeli soruda doğru madde 1. sırada değilse, çok maddeli soruda beklenen maddeler ilk sıraları kaplamıyorsa burada listelenir.

| id | Kategori | Soru | Beklenen | Sıra(lar) | 1. sıradaki |
|---|---|---|---|---|---|
| kv01 | tek_madde | Kişisel Verilerin Korunması Kanunu ne zaman yürürlüğe girdi? | 6698 MADDE 32 | >20 | 6698 GİRİŞ |
| kv49 | tek_madde | Kişisel Verileri Koruma Kurumunun gelirleri nelerdir? | 6698 MADDE 29 | >20 | 6698 MADDE 28 |
| dm31 | tek_madde | 657'ye göre geçici personel kimdir? | 657 MADDE 4 | >20 | 657 GEÇİCİ MADDE 2 |
| kv53 | cok_madde | Hakkımdaki verilerin silinmesini kimden ve nasıl isteyebilirim? | 6698 MADDE 11, 6698 MADDE 13 | 1, 5 | 6698 MADDE 10 |
| kv14 | tek_madde | Kişisel veriler ne kadar süre saklanabilir? | 6698 MADDE 4 | 3 | 6698 GEÇİCİ MADDE 1 |
| dm16 | tek_madde | Memurun derece yükselmesi için hangi şartlar aranır? | 657 MADDE 68 | 3 | 657 MADDE 74 |
| kv02 | tek_madde | KVKK'nın amacı nedir? | 6698 MADDE 1 | 2 | 6698 MADDE 22 |
| kv12 | tek_madde | Kişisel verilerin anonim hale getirilmesi ne demektir? | 6698 MADDE 3 | 2 | 6698 MADDE 6 |
| kv16 | tek_madde | İlgili kişinin kendisi tarafından alenileştirilen veriler açık rıza olmadan işlenebilir mi? | 6698 MADDE 5 | 2 | 6698 MADDE 6 |
| kv20 | tek_madde | Kişisel verilerin yurt içinde üçüncü kişilere aktarılması nasıl düzenlenmiştir? | 6698 MADDE 8 | 2 | 6698 MADDE 9 |
| dm12 | tek_madde | Memurluktan çıkarma cezasını kim verir? | 657 MADDE 126 | 2 | 657 MADDE 127 |
| dm47 | tek_madde | Askere giden memurun durumu nedir? | 657 MADDE 108 | 2 | 657 MADDE 48 |

Cevap kalitesi ayrı ölçülür: `scripts/run_answers.py` (results/<ad>_answers/).

Notlar: `results/notlar/sonuclar.md`
