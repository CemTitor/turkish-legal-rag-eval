# Agent raporu: agent_v1

- **Tarih:** 2026-12-13 | **Model:** `qwen2.5:7b-instruct` | **Sistem prompt'u:** `agent-v1`
- **Soru seti:** 8 soru (hash `617c4519e0`) | **Toplam:** 155 sn | **Ort.:** 19.4 sn/soru

| Doğru araç | Tam bilgi | İkisi de | Araç hatası | Argüman onarımı | Adım sınırı |
|---|---|---|---|---|---|
| 7 / 8 | 7 / 8 | **7 / 8** | 1 | 2 | 0 |

- **Doğru araç:** kullanılan araçlar, soru için kabul edilen araç kümelerinden birini kapsıyor.
- **Tam bilgi:** cevap, sorunun her parçası için beklenen bilgiyi içeriyor (regex). İçeriğin tamamen doğru olduğunu garanti etmez; aşağıda elle bakılır.
- **Argüman onarımı:** model argümanı iç içe gönderdi, agent düzeltti (`repairArgs`).

## Sorular

### a01 ✅

**Soru:** 6698 sayılı kanunda kaç madde var ve 21. madde ne diyor?  
**Araçlar:** `query_db({"sql":"SELECT COUNT(*) FROM maddeler WHERE kanun_no = '6698' AND tur = 'asil' AND gecis = 0"})` → `get_madde({"kanun":"6698","madde":"21"})` (onarıldı)  
**Not:** SQL (sayma) + metin. 33 asıl madde (gecis=0). m.21: Kurul bağımsızdır, dokuz üyeden oluşur.

> 6698 sayılı Kanun, Madde 21- (1) Kurul, bu Kanunla ve diğer mevzuatla verilen görev ve yetkilerini kendi sorumluluğu altında, bağımsız olarak yerine getirir ve kullanır. Görev alanına giren konularla ilgili olarak hiçbir organ, makam, merci veya kişi, Kurula emir ve talimat veremez, tavsiye veya telkinde bulunamaz. (2) Kurul, dokuz üyeden oluşur. Kurulun beş üyesi Türkiye Büyük Millet Meclisi, dört üyesi Cumhurbaşkanı tarafından seçilir. (3) Kurula üye olabilmek için aşağıdaki şartlar aranır: a) Kurumun görev alanındaki konularda bilgi ve deneyim sahibi olmak. b) 14/7/1965 tarihli ve 657 sayılı Devlet Memurları Kanununun 48. inci maddesinin birinci fıkrasının (A) bendinin (1), (4), (5), (6) ve (7) numaralı alt bentlerinde belirtilen nitelikleri taşımak. c) Herhangi bir siyasi parti üyesi olmamak. ç) En az dört yıllık lisans düzeyinde yükseköğretim görmüş olmak. (4) (Mülga: 2/7/2018-KHK-703/163 md.) (5) Türkiye Büyük Millet Meclisi, Kurula üye seçimini aşağıdaki usulle yapar: a) Seçim için, siyasi parti gruplarının üye sayısı oranında belirlenecek üye sayısının iki katı aday gösterilir ve Kurul üyeleri bu adaylar arasından her siyasi parti grubuna düşen üye sayısı esas alınmak suretiyle Türkiye Büyük Millet Meclisi Genel Kurulunca seçilir. Ancak, siyasi parti gruplarında, Türkiye Büyük Millet Meclisinde yapılacak seçimlerde kime oy kullanılacağına dair görüşme yapılamaz ve karar alınamaz. b) Kurul üyelerinin seçimi, adayların belirlenerek ilanından sonra on gün içinde yapılır. Siyasi parti grupları tarafından gösterilen adaylar için ayrı ayrı listeler hâlinde birleşik oy pusulası düzenlenir. Adayların adlarının karşısındaki özel yer işaretlenmek suretiyle oy kullanılır. Siyasi parti gruplarının ikinci fıkraya göre belirlenen kontenjanlarından Kurula seçilecek üyelerin sayısından fazla verilen oylar geçersiz sayılır. c) Karar yeter sayısı olmak şartıyla seçimde en çok oyu alan boş üyelik sayısı kadar aday seçilmiş olur. ç) Üyelerin görev sürelerinin bitiminden iki ay önce; üyeliklerde herhangi bir sebeple boşalma olması hâlinde, boşalma tarihinden veya boşalma tarihinde Türkiye Büyük Millet Meclisi tatilde ise tatilin bitiminden itibaren bir ay içinde aynı usulle seçim yapılır. Bu seçimlerde, boşalan üyeliklerin siyasi parti gruplarına dağılımı, ilk seçimde siyasi parti grupları kontenjanından seçilen üye sayısı ve siyasi parti gruplarının hâlihazırdaki oranı dikkate alınmak suretiyle yapılır. (6) Cumhurbaşkanı (…)5 tarafından seçilen üyelerden birinin görev süresinin bitiminden kırk beş gün önce veya herhangi bir sebeple görevin sona ermesi hâlinde durum, on beş gün içinde Kurum tarafından, Cumhurbaşkanlığına (…)5 bildirilir. Üyelerin görev süresinin bitiminden kırk beş gün önce veya herhangi bir sebeple görevin sona ermesi hâlinde durum, on beş gün içinde Kurum tarafından, Cumhurbaşkanlığına (…)5 bildirilir. 
> 
> 6698 sayılı Kanunda toplam 33 madde bulunmaktadır.

### a02 ✅

**Soru:** 657 sayılı kanunda tamamen yürürlükten kaldırılmış (mülga) kaç madde var?  
**Araçlar:** `query_db({"sql":"SELECT COUNT(*) FROM maddeler AS m JOIN kanunlar AS k ON m.kanun_no = k.kanun_no WHERE k.kanun_no = '657' AND m.mulga = 1"})`  
**Not:** Yalnızca SQL. 74 = tüm mülga (asıl 49 + geçici 24 + ek 1); 49 = yalnızca asıl maddeler. Etiket düzeltmesi: ilk sürüm yalnızca 74'ü kabul ediyordu; soru 'asıl' demediği ve araç açıklaması asıl madde filtresini önerdiği için 49 da savunulabilir, ikisi de kabul.

> 657 sayılı kanunda tamamen yürürlükten kaldırılmış (mülga) 74 madde bulunmaktadır.

### a03 ❌

**Soru:** Kişisel Verilerin Korunması Kanunu hangi yıl kabul edildi ve 11. maddesine göre kişinin hakları nelerdir?  
**Araçlar:** `search_mevzuat({"question":"Kişisel Verilerin Korunması Kanunu hangi yıl kabul edildi ve 11. maddesine göre kişinin hakları nelerdir?","n":2})`  
**Eksik bilgi:** 2016  
**Not:** SQL (tarih) + metin. Kabul 24/3/2016.

> 6698 sayılı Kişisel Verilerin Korunması Kanunu, 2018 yılında kabul edilmiştir.
> 
> 11. maddesine göre kişinin hakları şunlardır:
> - Kişisel veri işlenip işlenmediğini öğrenme
> - Kişisel verileri işlenmişse buna ilişkin bilgi talep etme
> - Kişisel verilerin işlenme amacını ve bunların amacına uygun kullanılıp kullanılmadığını öğrenme
> - Yurt içinde veya yurt dışında kişisel verilerin aktarıldığı üçüncü kişileri bilme
> - Kişisel verilerin eksik veya yanlış işlenmiş olması hâlinde bunların düzeltilmesini isteme
> - 7. maddede öngörülen şartlar çerçevesinde kişisel verilerin silinmesini veya yok edilmesini isteme
> - (d) ve (e) bentleri uyarınca yapılan işlemlerin, kişisel verilerin aktarıldığı üçüncü kişilere bildirilmesini isteme
> - İşlenen verilerin münhasıran otomatik sistemler vasıtasıyla analiz edilmesi suretiyle kişinin kendisi aleyhine bir sonucun ortaya çıkmasına itiraz etme
> - Kişisel verilerin kanuna aykırı olarak işlenmesi sebebiyle zarara uğraması hâlinde zararın giderilmesini talep etme
> 
> Bu maddede ayrıca, açık rızanın tanımı, anonim hâle getirme, başkan, ilgili kişi, kişisel veri, kişisel verilerin işlenmesi, kurul, kurum ve veri işleyen kavramları da belirtilmiştir.

### a04 ✅

**Soru:** Bu iki kanundan en eski olanı hangisi ve kaç asıl maddesi var?  
**Araçlar:** `query_db({"sql":"SELECT kanun_no, COUNT(*) as madde_sayisi FROM maddeler WHERE tur = 'asil' AND gecis = 0 AND kanun_no IN ('657', '6698') GROUP BY kanun_no ORDER BY kabul_tarihi ASC LIMIT 1"})` HATA → `query_db({"sql":"SELECT kanun_no, COUNT(*) as madde_sayisi FROM maddeler WHERE tur = 'asil' AND gecis = 0 AND kanun_no IN ('657', '6698') GROUP BY kanun_no ORDER BY kanun_no LIMIT 1"})`  
**Not:** Tek SQL ya da iki SQL; kabul tarihine göre sıralama + sayma. 657 (1965), 239 asıl madde.

> En eski kanun, 657 sayılı Devlet Memurları Kanunu'dur ve bu kanunda toplam 239 asıl maddeniz var.

### a05 ✅

**Soru:** Veri sorumlusu ilgili kişinin başvurusunu en geç kaç gün içinde sonuçlandırmak zorundadır?  
**Araçlar:** `search_mevzuat({"question":"Veri sorumlusu ilgili kişinin başvurusunu en geç kaç gün içinde sonuçlandırmak zorundadır?","n":5})`  
**Not:** Yalnızca metin aracı; SQL gerekmez. 6698 m.13.

> 6698 sayılı Kişisel Verilerin Korunması Kanunu, Madde 13'e göre veri sorumlusu başvuruda yer alan talepleri, talebin niteliğine göre en kısa sürede ve en geç **otuz gün içinde** ücretsiz olarak sonuçlandırır. Ancak, işlemin ayrıca bir maliyeti gerektirmesi hâlinde, Kurulca belirlenen tarifedeki ücret alınabilir.

### a06 ✅

**Soru:** Kişisel Verilerin Korunması Kanununda kaç geçici madde var ve geçici 1. madde neyi düzenliyor?  
**Araçlar:** `query_db({"sql":"SELECT COUNT(*) AS say FROM maddeler WHERE kanun_no = '6698' AND tur = 'gecici'"})` → `get_madde({"kanun":"6698","madde":"geçici 1"})` (onarıldı)  
**Not:** 3 geçici madde. Geçici 1: Kurul üyelerinin seçimi, Veri Sorumluları Siciline kayıt, yayımdan önce işlenmiş verilerin iki yıl içinde uygun hâle getirilmesi.

> Kişisel Verilerin Korunması Kanununda 3 tane geçici madde bulunmaktadır.
> 
> Geçici 1. madde, Kurul üyeleri seçilme sürecini ve Başkanlık teşkilatının oluşturulmasına, Veri Sorumluları Sicilindeki kaydolma süresini, kişisel verilerin uyumluluğa getirilmesi veya silinmesi konularını düzenliyor. Ayrıca, bu madde, kurumun faaliyete geçmesine kadar giderleri ve hizmetlerin sağlanması konularını da içeriyor.

### a07 ✅

**Soru:** 6698 sayılı kanunun 28. maddesine göre kişisel verilerin aile içi faaliyetler kapsamında işlenmesine kanun uygulanır mı?  
**Araçlar:** `get_madde({"kanun":"6698","madde":"28"})`  
**Not:** Madde numarası verilmiş: get_madde beklenir. m.28/1-a: uygulanmaz (üçüncü kişilere verilmemek ve veri güvenliği şartıyla).

> 6698 sayılı Kanun, Madde 28'e göre, kişisel verilerin aile içi faaliyetler kapsamında işlenmesi, bu kanun hükümlerinden izole olmak üzere özel bir durumdur. Bu maddede belirtilen haller dışında, kişisel verilerin aile içi faaliyetler kapsamında işlenmesi genellikle kanun uygulanmaz. Ancak, bu maddede belirtilen özel haller dışında, veri işleme işlemlerinde kanun uygulanması gerekecektir.

### a08 ✅

**Soru:** Devlet memurları ticaret yapabilir mi?  
**Araçlar:** `search_mevzuat({"n":2,"question":"Devlet memurları ticaret yapabilir mi?"})`  
**Not:** Madde numarası verilmemiş: arama beklenir. 657 m.28.

> 657 sayılı Devlet Memurları Kanunu, madde 28'e göre, devlet memurları genel ticaret yapabilir, ancak özel ticaret yapamazlar. Özel ticaret, Türk Ticaret Kanunu'na göre (Tacir) veya (Esnaf) sayılmalarını gerektiren faaliyetlerdir. Bu maddede belirtilen kısıtlamalar genel ticaret yapma hakkını kısıtlayıcı değildir.
> 
> Özetle, devlet memurları genel ticaret yapabilirler ancak özel ticaret yapamazlar. Bu genel ticaret, Türk Ticaret Kanunu'na göre belirlenen faaliyetler olabilir. Ancak, özel ticaret yapma hakkının kısıtlanması, devlet memurlarının görevlerini ve hizmet verme yükümlülüklerini etkileyebilecek nedenler olabilir.

