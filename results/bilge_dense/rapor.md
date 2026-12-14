# Rapor: bilge_dense

- **Tarih:** 2026-12-14
- **Retriever:** `dense`  |  **Koleksiyon:** `mevzuat_bilge`
- **Soru seti:** 100 soru (hash `7159cb6dd5`)
- **Köken dağılımı:** web_kvkk_100_soru: 50, web_kvkk_100_soru_birlesik: 3, web_akdeniz_657_test: 37, web_memurlar_net_izinler: 10
- **Süre:** 12.8 s

## Arama kalitesi (kategori bazlı)

| Kategori | n | Recall@1 | Recall@3 | Recall@5 | Recall@10 | MRR |
|---|---|---|---|---|---|---|
| tek_madde | 96 | 0.83 | 0.97 | 0.98 | 0.99 | 0.90 |
| cok_madde | 4 | 0.50 | 0.88 | 1.00 | 1.00 | 0.88 |
| **TOPLAM** | 100 | 0.82 | 0.96 | 0.98 | 0.99 | 0.90 |

## Köken bazlı (sızıntı payı)

Soruyu kim yazdı? LLM maddeye bakarak yazdıysa maddenin kelimelerini kullanır ve arama kolaylaşır.

| Köken | n | Recall@1 | Recall@5 | MRR |
|---|---|---|---|---|
| web_kvkk_100_soru | 50 | 0.78 | 0.98 | 0.87 |
| web_kvkk_100_soru_birlesik | 3 | 0.50 | 1.00 | 0.83 |
| web_akdeniz_657_test | 37 | 0.85 | 0.97 | 0.91 |
| web_memurlar_net_izinler | 10 | 1.00 | 1.00 | 1.00 |

Not: cok_madde'de iki madde aynı anda 1. sırada olamaz, bu yüzden Recall@1 en fazla 0.50 olur ve TOPLAM Recall@1'i aşağı çeker. Fazlar arası karşılaştırmada Recall@5 ve MRR'a bak.

## İdeal sırada gelmeyen sorular

Tek maddeli soruda doğru madde 1. sırada değilse, çok maddeli soruda beklenen maddeler ilk sıraları kaplamıyorsa burada listelenir.

| id | Kategori | Soru | Beklenen | Sıra(lar) | 1. sıradaki |
|---|---|---|---|---|---|
| dm31 | tek_madde | 657'ye göre geçici personel kimdir? | 657 MADDE 4 | >20 | 657 GEÇİCİ MADDE 37 |
| kv14 | tek_madde | Kişisel veriler ne kadar süre saklanabilir? | 6698 MADDE 4 | 7 | 6698 MADDE 14 |
| kv22 | tek_madde | Veri sorumlusunun aydınlatma yükümlülüğü neleri kapsar? | 6698 MADDE 10 | 4 | 6698 MADDE 18 |
| dm19 | cok_madde | Memur görevden ayrıldıktan sonra kamu hizmetine ilişkin gizli bilgileri açıklayabilir mi, açıklarsa cezası nedir? | 657 MADDE 31, 657 MADDE 125 | 1, 4 | 657 MADDE 31 |
| kv08 | tek_madde | Kişisel verilerin işlenmesi ne demektir? | 6698 MADDE 3 | 3 | 6698 MADDE 4 |
| kv50 | tek_madde | Kanunun yayımından önce işlenmiş kişisel veriler için geçiş süresi var mıdır? | 6698 GEÇİCİ MADDE 1 | 3 | 6698 MADDE 32 |
| kv53 | cok_madde | Hakkımdaki verilerin silinmesini kimden ve nasıl isteyebilirim? | 6698 MADDE 11, 6698 MADDE 13 | 3, 2 | 6698 MADDE 7 |
| dm29 | tek_madde | Memurlara hangi görevler ikinci görev olarak verilebilir? | 657 MADDE 88 | 3 | 657 MADDE 90 |
| kv01 | tek_madde | Kişisel Verilerin Korunması Kanunu ne zaman yürürlüğe girdi? | 6698 MADDE 32 | 2 | 6698 GİRİŞ |
| kv06 | tek_madde | Kişisel veri nedir? | 6698 MADDE 3 | 2 | 6698 MADDE 6 |
| kv15 | tek_madde | Kişisel verilerin işlenme şartları nelerdir? | 6698 MADDE 5 | 2 | 6698 MADDE 4 |
| kv18 | tek_madde | Özel nitelikli kişisel veriler hangi şartlarda işlenebilir? | 6698 MADDE 6 | 2 | 6698 MADDE 5 |
| kv20 | tek_madde | Kişisel verilerin yurt içinde üçüncü kişilere aktarılması nasıl düzenlenmiştir? | 6698 MADDE 8 | 2 | 6698 MADDE 9 |
| kv34 | tek_madde | Veri sorumlusu Kurulun bilgi ve belge taleplerine ne kadar sürede cevap vermelidir? | 6698 MADDE 15 | 2 | 6698 MADDE 13 |
| kv35 | tek_madde | Kurul şikâyete ne kadar sürede cevap vermek zorundadır? | 6698 MADDE 15 | 2 | 6698 MADDE 14 |
| dm06 | tek_madde | Memur tüketim kooperatifinin yönetim kurulunda görev alabilir mi? | 657 MADDE 28 | 2 | 6698 MADDE 21 |
| dm08 | tek_madde | Üç kez başarı belgesi alan memura ne verilir? | 657 MADDE 122 | 2 | 657 MADDE 121 |
| dm16 | tek_madde | Memurun derece yükselmesi için hangi şartlar aranır? | 657 MADDE 68 | 2 | 657 MADDE 67 |

Cevap kalitesi ayrı ölçülür: `scripts/run_answers.py` (results/<ad>_answers/).

Notlar: `results/notlar/sonuclar.md`
