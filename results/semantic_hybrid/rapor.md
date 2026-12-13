# Rapor: semantic_hybrid

- **Tarih:** 2026-12-13
- **Retriever:** `hybrid`  |  **Koleksiyon:** `mevzuat_semantic`
- **Soru seti:** 100 soru (hash `7159cb6dd5`)
- **Köken dağılımı:** web_kvkk_100_soru: 50, web_kvkk_100_soru_birlesik: 3, web_akdeniz_657_test: 37, web_memurlar_net_izinler: 10
- **Süre:** 6.7 s

## Arama kalitesi (kategori bazlı)

| Kategori | n | Recall@1 | Recall@3 | Recall@5 | Recall@10 | MRR |
|---|---|---|---|---|---|---|
| tek_madde | 96 | 0.74 | 0.84 | 0.92 | 0.95 | 0.81 |
| cok_madde | 4 | 0.75 | 0.75 | 0.88 | 0.88 | 1.00 |
| **TOPLAM** | 100 | 0.74 | 0.84 | 0.92 | 0.94 | 0.82 |

## Köken bazlı (sızıntı payı)

Soruyu kim yazdı? LLM maddeye bakarak yazdıysa maddenin kelimelerini kullanır ve arama kolaylaşır.

| Köken | n | Recall@1 | Recall@5 | MRR |
|---|---|---|---|---|
| web_kvkk_100_soru | 50 | 0.70 | 0.92 | 0.78 |
| web_kvkk_100_soru_birlesik | 3 | 0.83 | 0.83 | 1.00 |
| web_akdeniz_657_test | 37 | 0.77 | 0.92 | 0.84 |
| web_memurlar_net_izinler | 10 | 0.80 | 0.90 | 0.86 |

Not: cok_madde'de iki madde aynı anda 1. sırada olamaz, bu yüzden Recall@1 en fazla 0.50 olur ve TOPLAM Recall@1'i aşağı çeker. Fazlar arası karşılaştırmada Recall@5 ve MRR'a bak.

## İdeal sırada gelmeyen sorular

Tek maddeli soruda doğru madde 1. sırada değilse, çok maddeli soruda beklenen maddeler ilk sıraları kaplamıyorsa burada listelenir.

| id | Kategori | Soru | Beklenen | Sıra(lar) | 1. sıradaki |
|---|---|---|---|---|---|
| kv01 | tek_madde | Kişisel Verilerin Korunması Kanunu ne zaman yürürlüğe girdi? | 6698 MADDE 32 | >20 | 6698 GİRİŞ |
| kv53 | cok_madde | Hakkımdaki verilerin silinmesini kimden ve nasıl isteyebilirim? | 6698 MADDE 11, 6698 MADDE 13 | 1, >20 | 6698 MADDE 11 |
| dm31 | tek_madde | 657'ye göre geçici personel kimdir? | 657 MADDE 4 | >20 | 657 MADDE 164 |
| dm47 | tek_madde | Askere giden memurun durumu nedir? | 657 MADDE 108 | 17 | 657 MADDE 105 |
| kv49 | tek_madde | Kişisel Verileri Koruma Kurumunun gelirleri nelerdir? | 6698 MADDE 29 | 15 | 6698 MADDE 25 |
| dm01 | tek_madde | Devlet memurları şikâyetlerini hangi yolla yapar? | 657 MADDE 21 | 15 | 657 MADDE 22 |
| kv23 | tek_madde | KVKK'ya göre ilgili kişinin hakları nelerdir? | 6698 MADDE 11 | 7 | 6698 MADDE 9 |
| kv03 | tek_madde | KVKK kimleri kapsar? | 6698 MADDE 2 | 6 | 657 MADDE 36 |
| dm12 | tek_madde | Memurluktan çıkarma cezasını kim verir? | 657 MADDE 126 | 6 | 657 MADDE 128 |
| kv08 | tek_madde | Kişisel verilerin işlenmesi ne demektir? | 6698 MADDE 3 | 5 | 6698 MADDE 4 |
| kv14 | tek_madde | Kişisel veriler ne kadar süre saklanabilir? | 6698 MADDE 4 | 5 | 6698 GEÇİCİ MADDE 1 |
| dm19 | cok_madde | Memur görevden ayrıldıktan sonra kamu hizmetine ilişkin gizli bilgileri açıklayabilir mi, açıklarsa cezası nedir? | 657 MADDE 31, 657 MADDE 125 | 1, 5 | 657 MADDE 30 |
| dm28 | tek_madde | Memurluğa giriş, ilerleme ve görevin sona ermesi 657'de hangi ilkeye dayandırılmıştır? | 657 MADDE 3 | 5 | 657 GEÇİCİ MADDE 3 |
| kv04 | tek_madde | KVKK hangi durumlarda hiç uygulanmaz (tam istisna halleri)? | 6698 MADDE 28 | 4 | 6698 MADDE 9 |
| kv05 | tek_madde | KVKK'da kısmi istisna halleri nelerdir? | 6698 MADDE 28 | 4 | 657 GEÇİCİ MADDE 48 |
| kv24 | tek_madde | Veri sorumlusunun veri güvenliğine ilişkin yükümlülükleri nelerdir? | 6698 MADDE 12 | 4 | 6698 MADDE 9 |
| kv45 | tek_madde | Kişisel Verileri Koruma Kurulu kaç üyeden oluşur? | 6698 MADDE 21 | 4 | 6698 MADDE 27 |
| kv11 | tek_madde | Veri işleyen kimdir? | 6698 MADDE 3 | 3 | 6698 MADDE 12 |
| kv20 | tek_madde | Kişisel verilerin yurt içinde üçüncü kişilere aktarılması nasıl düzenlenmiştir? | 6698 MADDE 8 | 3 | 6698 MADDE 9 |
| kv36 | tek_madde | Kurulun ihlal kararlarını kim, ne kadar sürede yerine getirir? | 6698 MADDE 15 | 3 | 6698 MADDE 22 |
| dm21 | tek_madde | Uyarma cezası nedir? | 657 MADDE 125 | 3 | 657 MADDE 126 |
| kv12 | tek_madde | Kişisel verilerin anonim hale getirilmesi ne demektir? | 6698 MADDE 3 | 2 | 6698 MADDE 6 |
| kv30 | tek_madde | Kurula şikâyet hangi süre içinde yapılmalıdır? | 6698 MADDE 14 | 2 | 6698 MADDE 15 |
| dm16 | tek_madde | Memurun derece yükselmesi için hangi şartlar aranır? | 657 MADDE 68 | 2 | 657 MADDE 64 |
| dm18 | tek_madde | Başka kuruma yer değiştirerek atanan memurun aylığı nerede ödenir? | 657 MADDE 169 | 2 | 657 MADDE 180 |
| dm20 | tek_madde | Memura hangi hallerde fazla çalışma yaptırılabilir? | 657 MADDE 178 | 2 | 657 MADDE 104 |
| dm45 | tek_madde | Ağır hastalığı olan yakınına bakan memura refakat izni verilir mi? | 657 MADDE 105 | 2 | 657 MADDE 104 |

Cevap kalitesi ayrı ölçülür: `scripts/run_answers.py` (results/<ad>_answers/).

Notlar: `results/notlar/sonuclar.md`
