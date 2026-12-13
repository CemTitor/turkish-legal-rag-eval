# Soru setleri

## Golden set (`golden.jsonl`, 100 soru)

Arama, cevap ve hakem ölçümlerinin hepsi bu setle yapılır. Sorular internetteki hazır soru-cevap kaynaklarından seçildi; kanun metninden cevaplanabilenler alındı, cevaplar ve beklenen maddeler kanun metnine göre kontrol edildi. Sorular iki kanunu kapsar: 657 (Devlet Memurları) ve 6698 (KVKK).

| Köken (`origin`) | Soru | Kaynak |
|---|---|---|
| `web_kvkk_100_soru` | 50 | Kişisel Verileri Koruma Kurumu, *100 Soruda Kişisel Verilerin Korunması Kanunu* |
| `web_kvkk_100_soru_birlesik` | 3 | Aynı kitapçıktan iki sorunun birleşimi (çok maddeli) |
| `web_akdeniz_657_test` | 37 | Akdeniz Üniversitesi, 657 sayılı DMK hizmet içi eğitim soruları (çoktan seçmeli, açık soruya çevrildi) |
| `web_memurlar_net_izinler` | 10 | memurlar.net, "Topluca Memur İzinleri" |

Her satırda `expected` (beklenen kaynak ve madde), `answer_hint` (referans cevap), `source_url` ve `source_ref` (kaynaktaki soru numarası) var. Cevap metinleri kaynaktan kopyalanmadı, kanun metnine göre yeniden yazıldı. Kaynaktaki cevapla güncel kanun farklıysa kanun esas alındı (ör. süt izni: eski testte 2 saat, güncel 104. madde 3 saat).

## Agent soruları (`agent.jsonl`, 8 soru)

Çok adımlı sorular: SQL + madde metni ("6698'de kaç madde var ve 21. madde ne diyor?"), yalnızca SQL, yalnızca arama. Alanlar:

- `tools_any_of`: kabul edilen araç kümeleri; kullanılan araçlar bunlardan birini kapsamalı.
- `facts`: cevapta bulunması gereken bilgiler (regex, büyük/küçük harf duyarsız). Sorunun her parçası için en az bir tane.
- Beklenen sayılar veritabanında, metinler kanun metninde doğrulandı; sorular agent çalıştırılmadan yazıldı. Etiket düzeltmeleri `note` alanında (ör. a02).

## CI referansı (`ci_baseline.json`)

Retrieval kapısının karşılaştırdığı referans: golden setin CI'da dense aramayla ölçülen sonucu. Nasıl güncelleneceği `.github/workflows/retrieval-gate.yml` başında.
