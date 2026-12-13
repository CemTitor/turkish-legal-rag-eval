# Rapor: madde_dense

- **Tarih:** 2026-12-12
- **Retriever:** `dense`  |  **Koleksiyon:** `mevzuat_clean`
- **Soru seti:** 100 soru (hash `7159cb6dd5`)
- **Köken dağılımı:** web_kvkk_100_soru: 50, web_kvkk_100_soru_birlesik: 3, web_akdeniz_657_test: 37, web_memurlar_net_izinler: 10
- **Süre:** 7.6 s

## Arama kalitesi (kategori bazlı)

| Kategori | n | Recall@1 | Recall@3 | Recall@5 | Recall@10 | MRR |
|---|---|---|---|---|---|---|
| tek_madde | 96 | 0.79 | 0.92 | 0.93 | 0.97 | 0.86 |
| cok_madde | 4 | 0.50 | 0.75 | 0.88 | 0.88 | 0.88 |
| **TOPLAM** | 100 | 0.78 | 0.91 | 0.93 | 0.96 | 0.86 |

## Köken bazlı (sızıntı payı)

Soruyu kim yazdı? LLM maddeye bakarak yazdıysa maddenin kelimelerini kullanır ve arama kolaylaşır.

| Köken | n | Recall@1 | Recall@5 | MRR |
|---|---|---|---|---|
| web_kvkk_100_soru | 50 | 0.72 | 0.90 | 0.81 |
| web_kvkk_100_soru_birlesik | 3 | 0.50 | 0.83 | 0.83 |
| web_akdeniz_657_test | 37 | 0.85 | 0.97 | 0.92 |
| web_memurlar_net_izinler | 10 | 0.90 | 0.90 | 0.92 |

Not: cok_madde'de iki madde aynı anda 1. sırada olamaz, bu yüzden Recall@1 en fazla 0.50 olur ve TOPLAM Recall@1'i aşağı çeker. Fazlar arası karşılaştırmada Recall@5 ve MRR'a bak.

## İdeal sırada gelmeyen sorular

Tek maddeli soruda doğru madde 1. sırada değilse, çok maddeli soruda beklenen maddeler ilk sıraları kaplamıyorsa burada listelenir.

| id | Kategori | Soru | Beklenen | Sıra(lar) | 1. sıradaki |
|---|---|---|---|---|---|
| kv01 | tek_madde | Kişisel Verilerin Korunması Kanunu ne zaman yürürlüğe girdi? | 6698 MADDE 32 | >20 | 6698 MADDE 3 |
| kv49 | tek_madde | Kişisel Verileri Koruma Kurumunun gelirleri nelerdir? | 6698 MADDE 29 | 18 | 6698 MADDE 19 |
| kv53 | cok_madde | Hakkımdaki verilerin silinmesini kimden ve nasıl isteyebilirim? | 6698 MADDE 11, 6698 MADDE 13 | 2, 12 | 6698 MADDE 7 |
| kv45 | tek_madde | Kişisel Verileri Koruma Kurulu kaç üyeden oluşur? | 6698 MADDE 21 | 11 | 6698 MADDE 33 |
| kv03 | tek_madde | KVKK kimleri kapsar? | 6698 MADDE 2 | 7 | 6698 MADDE 33 |
| kv05 | tek_madde | KVKK'da kısmi istisna halleri nelerdir? | 6698 MADDE 28 | 7 | 657 GEÇİCİ MADDE 41 |
| dm31 | tek_madde | 657'ye göre geçici personel kimdir? | 657 MADDE 4 | 7 | 657 GEÇİCİ MADDE 4 |
| dm47 | tek_madde | Askere giden memurun durumu nedir? | 657 MADDE 108 | 6 | 657 MADDE 83 |
| kv22 | tek_madde | Veri sorumlusunun aydınlatma yükümlülüğü neleri kapsar? | 6698 MADDE 10 | 5 | 6698 MADDE 18 |
| dm19 | cok_madde | Memur görevden ayrıldıktan sonra kamu hizmetine ilişkin gizli bilgileri açıklayabilir mi, açıklarsa cezası nedir? | 657 MADDE 31, 657 MADDE 125 | 1, 4 | 657 MADDE 31 |
| kv20 | tek_madde | Kişisel verilerin yurt içinde üçüncü kişilere aktarılması nasıl düzenlenmiştir? | 6698 MADDE 8 | 3 | 6698 MADDE 3 |
| kv08 | tek_madde | Kişisel verilerin işlenmesi ne demektir? | 6698 MADDE 3 | 2 | 6698 MADDE 4 |
| kv12 | tek_madde | Kişisel verilerin anonim hale getirilmesi ne demektir? | 6698 MADDE 3 | 2 | 6698 MADDE 7 |
| kv15 | tek_madde | Kişisel verilerin işlenme şartları nelerdir? | 6698 MADDE 5 | 2 | 6698 MADDE 4 |
| kv18 | tek_madde | Özel nitelikli kişisel veriler hangi şartlarda işlenebilir? | 6698 MADDE 6 | 2 | 6698 MADDE 5 |
| kv31 | tek_madde | Veri sorumlusuna başvurmadan doğrudan Kurula şikâyette bulunulabilir mi? | 6698 MADDE 14 | 2 | 6698 MADDE 13 |
| kv34 | tek_madde | Veri sorumlusu Kurulun bilgi ve belge taleplerine ne kadar sürede cevap vermelidir? | 6698 MADDE 15 | 2 | 6698 MADDE 13 |
| kv40 | tek_madde | Kişisel verilere ilişkin suçlar KVKK'da nasıl düzenlenmiştir? | 6698 MADDE 17 | 2 | 6698 MADDE 1 |
| dm23 | tek_madde | Devlete ait araç ve gereçleri özel işinde kullanan memura hangi ceza verilir? | 657 MADDE 125 | 2 | 657 MADDE 16 |
| dm26 | tek_madde | Atandığı göreve süresinde başlamayan kişi kaç yıl memur olarak istihdam edilemez? | 657 MADDE 63 | 2 | 657 MADDE 4 |
| dm29 | tek_madde | Memurlara hangi görevler ikinci görev olarak verilebilir? | 657 MADDE 88 | 2 | 657 MADDE 87 |
| dm32 | tek_madde | Devlet memurluğu hangi hallerde sona erer? | 657 MADDE 98 | 2 | 657 MADDE 97 |

Cevap kalitesi ayrı ölçülür: `scripts/run_answers.py` (results/<ad>_answers/).

Notlar: `results/notlar/sonuclar.md`
