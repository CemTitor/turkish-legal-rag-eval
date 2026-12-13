# Rapor: fixed_bm25

- **Tarih:** 2026-12-13
- **Retriever:** `bm25`  |  **Koleksiyon:** `mevzuat_fixed`
- **Soru seti:** 100 soru (hash `7159cb6dd5`)
- **Köken dağılımı:** web_kvkk_100_soru: 50, web_kvkk_100_soru_birlesik: 3, web_akdeniz_657_test: 37, web_memurlar_net_izinler: 10
- **Süre:** 0.1 s

## Arama kalitesi (kategori bazlı)

| Kategori | n | Recall@1 | Recall@3 | Recall@5 | Recall@10 | MRR |
|---|---|---|---|---|---|---|
| tek_madde | 96 | 0.60 | 0.80 | 0.84 | 0.91 | 0.72 |
| cok_madde | 4 | 0.50 | 0.75 | 0.88 | 0.88 | 0.88 |
| **TOPLAM** | 100 | 0.60 | 0.80 | 0.84 | 0.91 | 0.72 |

## Köken bazlı (sızıntı payı)

Soruyu kim yazdı? LLM maddeye bakarak yazdıysa maddenin kelimelerini kullanır ve arama kolaylaşır.

| Köken | n | Recall@1 | Recall@5 | MRR |
|---|---|---|---|---|
| web_kvkk_100_soru | 50 | 0.54 | 0.80 | 0.66 |
| web_kvkk_100_soru_birlesik | 3 | 0.50 | 0.83 | 0.83 |
| web_akdeniz_657_test | 37 | 0.69 | 0.89 | 0.80 |
| web_memurlar_net_izinler | 10 | 0.60 | 0.90 | 0.75 |

Not: cok_madde'de iki madde aynı anda 1. sırada olamaz, bu yüzden Recall@1 en fazla 0.50 olur ve TOPLAM Recall@1'i aşağı çeker. Fazlar arası karşılaştırmada Recall@5 ve MRR'a bak.

## İdeal sırada gelmeyen sorular

Tek maddeli soruda doğru madde 1. sırada değilse, çok maddeli soruda beklenen maddeler ilk sıraları kaplamıyorsa burada listelenir.

| id | Kategori | Soru | Beklenen | Sıra(lar) | 1. sıradaki |
|---|---|---|---|---|---|
| kv01 | tek_madde | Kişisel Verilerin Korunması Kanunu ne zaman yürürlüğe girdi? | 6698 MADDE 32 | >20 | 6698 GİRİŞ |
| kv03 | tek_madde | KVKK kimleri kapsar? | 6698 MADDE 2 | >20 | 657 MADDE 36 |
| kv04 | tek_madde | KVKK hangi durumlarda hiç uygulanmaz (tam istisna halleri)? | 6698 MADDE 28 | >20 | 657 MADDE 152 |
| kv42 | tek_madde | Kamu kurumları KVKK'yı ihlal ederse ne olur? | 6698 MADDE 18 | >20 | 6698 MADDE 28 |
| kv49 | tek_madde | Kişisel Verileri Koruma Kurumunun gelirleri nelerdir? | 6698 MADDE 29 | >20 | 6698 MADDE 33 |
| kv53 | cok_madde | Hakkımdaki verilerin silinmesini kimden ve nasıl isteyebilirim? | 6698 MADDE 11, 6698 MADDE 13 | 1, >20 | 6698 MADDE 10 |
| dm31 | tek_madde | 657'ye göre geçici personel kimdir? | 657 MADDE 4 | >20 | 657 MADDE 48 |
| dm47 | tek_madde | Askere giden memurun durumu nedir? | 657 MADDE 108 | >20 | 657 MADDE 161 |
| kv05 | tek_madde | KVKK'da kısmi istisna halleri nelerdir? | 6698 MADDE 28 | 14 | 657 GEÇİCİ MADDE 47 |
| dm01 | tek_madde | Devlet memurları şikâyetlerini hangi yolla yapar? | 657 MADDE 21 | 11 | 657 GEÇİCİ MADDE 3 |
| kv24 | tek_madde | Veri sorumlusunun veri güvenliğine ilişkin yükümlülükleri nelerdir? | 6698 MADDE 12 | 10 | 6698 MADDE 22 |
| dm16 | tek_madde | Memurun derece yükselmesi için hangi şartlar aranır? | 657 MADDE 68 | 10 | 657 GEÇİCİ MADDE 5 |
| kv36 | tek_madde | Kurulun ihlal kararlarını kim, ne kadar sürede yerine getirir? | 6698 MADDE 15 | 8 | 6698 MADDE 21 |
| kv02 | tek_madde | KVKK'nın amacı nedir? | 6698 MADDE 1 | 6 | 657 MADDE 124 |
| kv44 | tek_madde | Kişisel Verileri Koruma Kurumunun görevleri nelerdir? | 6698 MADDE 20 | 6 | 6698 MADDE 18 |
| dm12 | tek_madde | Memurluktan çıkarma cezasını kim verir? | 657 MADDE 126 | 6 | 657 MADDE 125 |
| kv23 | tek_madde | KVKK'ya göre ilgili kişinin hakları nelerdir? | 6698 MADDE 11 | 5 | 6698 MADDE 5 |
| kv08 | tek_madde | Kişisel verilerin işlenmesi ne demektir? | 6698 MADDE 3 | 4 | 6698 MADDE 28 |
| kv29 | tek_madde | Veri sorumlusu ilgili kişinin talebine nasıl cevap verebilir? | 6698 MADDE 13 | 4 | 6698 MADDE 9 |
| kv43 | tek_madde | Kişisel Verileri Koruma Kurumunun hukuki statüsü nedir? | 6698 MADDE 19 | 4 | 6698 MADDE 33 |
| dm19 | cok_madde | Memur görevden ayrıldıktan sonra kamu hizmetine ilişkin gizli bilgileri açıklayabilir mi, açıklarsa cezası nedir? | 657 MADDE 31, 657 MADDE 125 | 1, 4 | 657 MADDE 29 |
| kv06 | tek_madde | Kişisel veri nedir? | 6698 MADDE 3 | 3 | 6698 MADDE 16 |
| kv12 | tek_madde | Kişisel verilerin anonim hale getirilmesi ne demektir? | 6698 MADDE 3 | 3 | 6698 MADDE 6 |
| dm05 | tek_madde | Memura hastalık nedeniyle en çok ne kadar izin verilebilir? | 657 MADDE 105 | 3 | 657 MADDE 102 |
| dm18 | tek_madde | Başka kuruma yer değiştirerek atanan memurun aylığı nerede ödenir? | 657 MADDE 169 | 3 | 657 MADDE 161 |
| kv10 | tek_madde | Açık rıza nedir? | 6698 MADDE 3 | 2 | 6698 MADDE 9 |
| kv14 | tek_madde | Kişisel veriler ne kadar süre saklanabilir? | 6698 MADDE 4 | 2 | 6698 MADDE 7 |
| kv16 | tek_madde | İlgili kişinin kendisi tarafından alenileştirilen veriler açık rıza olmadan işlenebilir mi? | 6698 MADDE 5 | 2 | 6698 MADDE 7 |
| kv17 | tek_madde | Veri sorumlusunun meşru menfaati için veri işlenmesi hangi koşulla mümkündür? | 6698 MADDE 5 | 2 | 6698 MADDE 3 |
| kv18 | tek_madde | Özel nitelikli kişisel veriler hangi şartlarda işlenebilir? | 6698 MADDE 6 | 2 | 6698 MADDE 3 |
| kv28 | tek_madde | Veri sorumlusu ilgili kişinin başvurusunu ne kadar sürede sonuçlandırmalıdır? | 6698 MADDE 13 | 2 | 6698 MADDE 9 |
| kv37 | tek_madde | Kurul veri işlemeyi durdurabilir mi? | 6698 MADDE 15 | 2 | 6698 MADDE 9 |
| dm04 | tek_madde | Göreve yeni başlayan aday memurun ilk aylığı ne zaman ödenir? | 657 MADDE 165 | 2 | 657 MADDE 62 |
| dm07 | tek_madde | Memurlar ticaret yapabilir mi? | 657 MADDE 28 | 2 | 6698 MADDE 21 |
| dm26 | tek_madde | Atandığı göreve süresinde başlamayan kişi kaç yıl memur olarak istihdam edilemez? | 657 MADDE 63 | 2 | 657 MADDE 104 |
| dm27 | tek_madde | Kurum memurunu kendi isteği olmadan daha aşağı dereceli bir kadroya naklen atayabilir mi? | 657 MADDE 76 | 2 | 657 MADDE 74 |
| dm28 | tek_madde | Memurluğa giriş, ilerleme ve görevin sona ermesi 657'de hangi ilkeye dayandırılmıştır? | 657 MADDE 3 | 2 | 657 MADDE 97 |
| dm38 | tek_madde | Memurun yıllık izni kaç gündür? | 657 MADDE 102 | 2 | 657 MADDE 104 |
| dm41 | tek_madde | Eşi doğum yapan memura kaç gün babalık izni verilir? | 657 MADDE 104 | 2 | 657 MADDE 107 |
| dm43 | tek_madde | Memura başka mazeretler için ne kadar izin verilebilir? | 657 MADDE 104 | 2 | 657 MADDE 107 |

Cevap kalitesi ayrı ölçülür: `scripts/run_answers.py` (results/<ad>_answers/).

Notlar: `results/notlar/sonuclar.md`
