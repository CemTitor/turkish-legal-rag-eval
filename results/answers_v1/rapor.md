# Cevap raporu: answers_v1

- **Tarih:** 2026-12-13  |  **Retriever:** `dense`  |  **Koleksiyon:** `mevzuat_clean`
- **Model:** `qwen2.5:7b-instruct`  |  **Prompt:** `v1`
- **Soru seti:** 100 soru (hash `7159cb6dd5`)  |  **Toplam süre:** 1821.0 sn  |  **Ort. üretim:** 18.1 sn/soru

## Cevaplı sorular

| Kategori | n | Cevap verdi | Yanlış ret (model) | Yanlış ret (arama) | Çelişkili | Citation hatası | Citation uyarısı | Beklenen maddeye atıf |
|---|---|---|---|---|---|---|---|---|
| tek_madde | 96 | 89 | 4 | 3 | 5 | 6 / 89 | 13 / 89 | 64 / 89 |
| cok_madde | 4 | 4 | 0 | 0 | 0 | 0 / 4 | 0 / 4 | 4 / 4 |
| **TOPLAM** | 100 | 93 | 4 | 3 | 5 | 6 / 93 | 13 / 93 | 68 / 93 |

### Nasıl okunur

- **Yanlış ret (model):** beklenen madde modele verilen 5 maddede vardı ama model reddetti. Prompt sorunu.
- **Yanlış ret (arama):** beklenen madde 5 maddeye hiç girmedi. Model doğru davranıp reddetti, sorun aramada.
- **Çelişkili:** atıflı bir cevap verip bir yerde ret cümlesi de yazmış. Cevap verdi sayılır, ama kullanıcı için kafa karıştırıcı.
- **Citation hatası:** bağlamda olmayan `[n]` ya da hiç atıf yok. **Uyarı:** anılan maddeye atıf yok ya da bağlam dışı bir madde anılıyor (masum olabilir, elle bak).
- İçerik doğruluğu (cevap `answer_hint` ile uyuşuyor mu) henüz ölçülmüyor. Aşağıdaki cevaplara elle bak.

## Sorunlu cevaplar

### kv05 (tek_madde) 

**Soru:** KVKK'da kısmi istisna halleri nelerdir?  
**Beklenen:** 6698 MADDE 28  
**Bağlam:** [1] 657 GEÇİCİ MADDE 41, [2] 6698 MADDE 27, [3] 657 GEÇİCİ MADDE 52, [4] 657 GEÇİCİ MADDE 37, [5] 657 MADDE 86  
**Uyarı:** Bağlamda olmayan maddeden söz ediliyor: Madde 4  

> KVKK'da kısmi istisna halleri, madde 27'de belirtilmiştir. Bu madde, geçici 4. maddesinin kapsamına girenlerin görev sürelerinin tazminat süreleri olarak değerlendirilmesi ve bazı özel durumların belirtilmesi içermektedir. Öncelikle, bu madde, geçici görevlendirilen personelin aylık ödenekleri, zam ve tazminatları gibi mali ve sosyal haklarını korumaktadır. Ayrıca, görev süresinin emeklilik ikramiyesi olarak değerlendirilmesi ve görev süresinin yükselmelerde hesaba katılması gibi özel durumlar da belirtilmiştir. [2]

### kv12 (tek_madde) çelişkili

**Soru:** Kişisel verilerin anonim hale getirilmesi ne demektir?  
**Beklenen:** 6698 MADDE 3  
**Bağlam:** [1] 6698 MADDE 7, [2] 6698 MADDE 3, [3] 6698 MADDE 28, [4] 6698 MADDE 17, [5] 6698 MADDE 1  

> Kişisel verilerin anonim hale getirilmesi, Kişisel Verileri Koruma Kanunu'nda tanımlanmış bir kavramdır ve genellikle Kişisel Verileri Koruma Kurumu'nun Yönetmelikleri'nde daha spesifik olarak açıklanır. Ancak, mevcut metinlerde bu kavramın tam tanımlaması bulunmamaktadır. Bu durumda, mevzuat metinlerinde bu sorunun cevabı bulunamadı. [3]

### kv17 (tek_madde) çelişkili

**Soru:** Veri sorumlusunun meşru menfaati için veri işlenmesi hangi koşulla mümkündür?  
**Beklenen:** 6698 MADDE 5  
**Bağlam:** [1] 6698 MADDE 5, [2] 6698 MADDE 28, [3] 6698 MADDE 4, [4] 6698 MADDE 9, [5] 6698 MADDE 12  
**Uyarı:** Cevap Madde 4'den söz ediyor ama [3] atfı yok  

> Veri sorumlusunun meşru menfaati için veri işlenmesi, MADDE 28 ve MADDE 4 gereğince aşağıdaki koşulların her biri geçerse mümkündür:
> 
> - Veri işlenmesinin, kanunun veri sorumlularının meşru menfaatlerini koruması için gerekli olduğuna dayanması [2][4].
> 
> Sağlanan mevzuat metinlerinde bu sorunun cevabı bulunamadı.

### kv18 (tek_madde) 

**Soru:** Özel nitelikli kişisel veriler hangi şartlarda işlenebilir?  
**Beklenen:** 6698 MADDE 6  
**Bağlam:** [1] 6698 MADDE 5, [2] 6698 MADDE 6, [3] 6698 MADDE 4, [4] 6698 MADDE 28, [5] 6698 MADDE 3  
**Hata:** Cevapta hiç [n] atfı yok  
**Uyarı:** Cevap Madde 6'den söz ediyor ama [2] atfı yok  

> Özel nitelikli kişisel verilerin işlenmesi, aşağıdaki şartlarda mümkündür:
> 
> - Açık rızasının olması [6698_kvkk MADDE 6(1)(a)]
> - Kanunlarda açıkça öngörülmesi [6698_kvkk MADDE 6(1)(b)]
> - Fiili imkânsızlık nedeniyle rızasını açıklayamayacak durumda bulunan veya rızasına hukuki geçerlilik tanınmayan kişinin, kendisinin ya da bir başkasının hayatı veya beden bütünlüğünün korunması için zorunlu olması [6698_kvkk MADDE 6(1)(b)]
> - İlgili kişinin alenileştirdiği kişisel verilere ilişkin ve alenileştirme iradesine uygun olması [6698_kvkk MADDE 6(1)(d)]
> - Sır saklama yükümlülüğü altında bulunan kişiler veya yetkili kurum ve kuruluşlarca, kamu sağlığının korunması, koruyucu hekimlik, tıbbi teşhis, tedavi ve bakım hizmetlerinin yürütülmesi ile sağlık hizmetlerinin planlanması, yönetimi ve finansmanı amacıyla gerekli olması [6698_kvkk MADDE 6(1)(e)]
> - İstihdam, iş sağlığı ve güvenliği, sosyal güvenlik, sosyal hizmetler ve sosyal yardım alanlarındaki hukuki yükümlülüklerin yerine getirilmesi için zorunlu olması [6698_kvkk MADDE 6(1)(f)]
> - Siyasi, felsefi, dini veya sendikal amaçlarla kurulan vakıf, dernek ve diğer kâr amacı gütmeyen kuruluş ya da oluşumların, tâbi oldukları mevzuata ve amaçlarına uygun olmak, faaliyet alanlarıyla sınırlı olmak ve üçüncü kişilere açıklanmamak kaydıyla; mevcut veya eski üyelerine ve mensuplarına veyahut bu kuruluş ve oluşumlarla düzenli olarak temasta olan kişilere yönelik olması [6698_kvkk MADDE 6(1)(g)]
> - Kurul tarafından belirlenen yeterli önlemlerin alınması [6698_kvkk MADDE 6(4)]

### kv21 (tek_madde) çelişkili

**Soru:** Kişisel veriler yurt dışına hangi durumlarda aktarılabilir?  
**Beklenen:** 6698 MADDE 9  
**Bağlam:** [1] 6698 MADDE 9, [2] 6698 MADDE 8, [3] 6698 MADDE 28, [4] 6698 MADDE 3, [5] 6698 MADDE 15  
**Uyarı:** Bağlamda olmayan maddeden söz ediliyor: Madde 5  

> Kişisel veriler yurt dışına aktarılabilir durumlar:
> 
> - 5. Maddede belirtilen şartlardan birinin varlığı ve yeterlilik kararı verilmesi [1].
> - 9. Maddede belirtilen uygun güvencelerden birinin sağlanması [1].
> - Açık rızası aranmaksızın, 8. Maddede belirtilen şartlardan birinin varlığı [2].
> 
> Sağlanan mevzuat metinlerinde bu sorunun cevabı bulunamadı.

### kv22 (tek_madde) 

**Soru:** Veri sorumlusunun aydınlatma yükümlülüğü neleri kapsar?  
**Beklenen:** 6698 MADDE 10  
**Bağlam:** [1] 6698 MADDE 18, [2] 6698 MADDE 28, [3] 6698 MADDE 9, [4] 6698 MADDE 12, [5] 6698 MADDE 10  
**Hata:** Bağlamda olmayan atıf: [10, 18]  
**Uyarı:** Cevap Madde 10'den söz ediyor ama [5] atfı yok  
**Uyarı:** Cevap Madde 18'den söz ediyor ama [1] atfı yok  
**Uyarı:** Bağlamda olmayan maddeden söz ediliyor: Madde 11  

> Veri sorumlusunun aydınlatma yükümlülüğü, 6698 sayılı Kişisel Veriler Korunması Kanunu'nun MADDE 10 ve MADDE 18 kapsamında belirtilen bilgileri ile ilgilidir. Bu yükümlülük, veri sorumlusu veya yetkilendirdiği kişi, kişisel verilerin elde edilmesi sırasında aşağıdaki bilgileri ilgili kişilere bildirmek suretiyle yerine getirilmelidir:
> 
> - Veri sorumlusunun ve varsa temsilcisinin kimliği [10].
> - Kişisel verilerin hangi amaçla işleneceği [10].
> - İşlenen kişisel verilerin kimlere ve hangi amaçla aktarılabileceği [10].
> - Kişisel veri toplamanın yöntemi ve hukuki sebebi [10].
> - 11. maddede sayılan diğer hakları [10].
> 
> Bu yükümlülük, 18. maddede de vurgulanmış, 10. maddede belirtilen bilgileri yerine getirmeyenler için idari para cezalarına tabi tutulmuştur [18].

### kv23 (tek_madde) 

**Soru:** KVKK'ya göre ilgili kişinin hakları nelerdir?  
**Beklenen:** 6698 MADDE 11  
**Bağlam:** [1] 6698 MADDE 11, [2] 6698 MADDE 14, [3] 6698 MADDE 1, [4] 6698 MADDE 22, [5] 6698 MADDE 10  
**Uyarı:** Bağlamda olmayan maddeden söz ediliyor: Madde 7  

> KVKK'ya göre ilgili kişinin hakları şunlardır:
> 
> a) Kişisel veri işlenip işlenmediğini öğrenme, [1]
> b) Kişisel verileri işlenmişse buna ilişkin bilgi talep etme, [1]
> c) Kişisel verilerin işlenme amacını ve bunların amacına uygun kullanılıp kullanılmadığını öğrenme, [1]
> d) Yurt içinde veya yurt dışında kişisel verilerin aktarıldığı üçüncü kişileri bilme, [1]
> e) Kişisel verilerin eksik veya yanlış işlenmiş olması hâlinde bunların düzeltilmesini isteme, [1]
> f) 7. maddede öngörülen şartlar çerçevesinde kişisel verilerin silinmesini veya yok edilmesini isteme, [1]
> g) Kişisel verilerin eksik veya yanlış işlenmiş olması hâlinde bunların düzeltilmesini isteme, [1]
> h) İşlenen verilerin münhasıran otomatik sistemler vasıtasıyla analiz edilmesi suretiyle kişinin kendisi aleyhine bir sonucun ortaya çıkmasına itiraz etme, [1]
> i) Kişisel verilerin kanuna aykırı olarak işlenmesi sebebiyle zarara uğraması hâlinde zararın giderilmesini talep etme. [1]

### kv41 (tek_madde) 

**Soru:** KVKK'da hangi ihlaller için idari para cezası öngörülmüştür?  
**Beklenen:** 6698 MADDE 18  
**Bağlam:** [1] 6698 MADDE 18, [2] 6698 MADDE 21, [3] 6698 GEÇİCİ MADDE 1, [4] 6698 MADDE 25, [5] 657 MADDE 125  
**Uyarı:** Bağlamda olmayan maddeden söz ediliyor: Madde 10, Madde 9  

> KVKK'da idari para cezası öngörülen ihlaller şunlardır:
> 
> a) Madd. 18 a) - 10uncu maddesinde öngörülen aydınlatma yükümlülüğünü yerine getirmeyenler [1]
> b) Madd. 18 b) - 12nci maddesinde öngörülen veri güvenliğine ilişkin yükümlülükleri yerine getirmeyenler [1]
> c) Madd. 18 c) - Kurul tarafından verilen kararları yerine getirmeyenler [1]
> d) Madd. 18 d) - 16ncı maddesinde öngörülen Veri Sorumluları Siciline kayıt ve bildirim yükümlülüğüne aykırı hareket edenler [1]
> e) Madd. 18 d) - 9uncu maddenin beşinci fıkrasında öngörülen bildirim yükümlülüğünü yerine getirmeyenler [1]

### kv43 (tek_madde) model kaçırdı

**Soru:** Kişisel Verileri Koruma Kurumunun hukuki statüsü nedir?  
**Beklenen:** 6698 MADDE 19  
**Bağlam:** [1] 6698 MADDE 19, [2] 6698 MADDE 26, [3] 6698 MADDE 20, [4] 6698 MADDE 22, [5] 6698 MADDE 33  

> Sağlanan mevzuat metinlerinde bu sorunun cevabı bulunamadı.

### kv44 (tek_madde) 

**Soru:** Kişisel Verileri Koruma Kurumunun görevleri nelerdir?  
**Beklenen:** 6698 MADDE 20  
**Bağlam:** [1] 6698 MADDE 20, [2] 6698 MADDE 19, [3] 6698 MADDE 22, [4] 6698 MADDE 26, [5] 6698 MADDE 25  
**Hata:** Cevapta hiç [n] atfı yok  

> Kişisel Verileri Koruma Kurumunun görevleri şunlardır:
> 
> a) Kişisel verilerin, temel hak ve özgürlüklere uygun şekilde işlenmesini sağlamak. [22.1.a]
> b) Şikâyet üzerine veya ihlal iddiasını öğrenmesi durumunda resen görev alanına giren konularda kişisel verilerin kanunlara uygun olarak işlenip işlenmediğini incelemek ve gerektiğinde bu konuda geçici önlemler almak. [22.1.c]
> c) Veri Sorumluları Sicilinin tutulmasını sağlamak. [22.1.d]
> d) Kurulun görev alanı ile Kurumun işleyişine ilişkin konularda gerekli düzenleyici işlemler yapmak. [22.1.e]
> e) Veri güvenliğine ilişkin yükümlülükleri belirlemek amacıyla düzenleyici işlem yapmak. [22.1.f]
> f) Veri sorumlusunun ve temsilcisinin görev, yetki ve sorumluluklarına ilişkin düzenleyici işlem yapmak. [22.1.g]
> g) Bu Kanunda öngörülen idari yaptırımlara karar vermek. [22.1.ğ]
> h) Diğer kurum ve kuruluşlarca hazırlanan ve kişisel verilere ilişkin hüküm içeren mevzuat taslakları hakkında görüş bildirmek. [22.1.h]
> i) Kurumun stratejik planını karara bağlamak, amaç ve hedeflerini, hizmet kalite standartlarını ve performans kriterlerini belirlemek. [22.1.i]
> j) Kurumun stratejik planı ile amaç ve hedeflerine uygun olarak hazırlanan bütçe teklifini görüşmek ve karara bağlamak. [22.1.j]
> k) Kurumun performansı, mali durumu, yıllık faaliyetleri ve ihtiyaç duyulan konular hakkında rapor hazırlamak. [22.1.j]

### kv45 (tek_madde) arama kaçırdı

**Soru:** Kişisel Verileri Koruma Kurulu kaç üyeden oluşur?  
**Beklenen:** 6698 MADDE 21  
**Bağlam:** [1] 6698 MADDE 33, [2] 6698 MADDE 26, [3] 6698 MADDE 19, [4] 6698 MADDE 27, [5] 6698 GEÇİCİ MADDE 1  

> Kurumun görevleri hakkında bilgi verilen madde 19'ta Kurumun "Kurul ve Başkanlıktan oluşur" denildiği için Kurulu, Kurumun bir parçası olup, en az 1 üyesi olmalıdır. Ancak belirtilen metnede Kurumun tamamen kaç üyeden oluştuğu belirtilmemiştir. Bu nedenle, Kurulu en az 1 üyesi olabilir.
> 
> Cevap: Sağlanan mevzuat metinlerinde bu sorunun cevabı bulunamadı.

### kv49 (tek_madde) arama kaçırdı

**Soru:** Kişisel Verileri Koruma Kurumunun gelirleri nelerdir?  
**Beklenen:** 6698 MADDE 29  
**Bağlam:** [1] 6698 MADDE 19, [2] 6698 MADDE 20, [3] 6698 MADDE 22, [4] 6698 MADDE 26, [5] 6698 MADDE 33  

> Sağlanan mevzuat metinlerinde bu sorunun cevabı bulunamadı.

### kv50 (tek_madde) 

**Soru:** Kanunun yayımından önce işlenmiş kişisel veriler için geçiş süresi var mıdır?  
**Beklenen:** 6698 GEÇİCİ MADDE 1  
**Bağlam:** [1] 6698 GEÇİCİ MADDE 1, [2] 6698 MADDE 3, [3] 6698 MADDE 1, [4] 6698 MADDE 28, [5] 6698 MADDE 9  
**Uyarı:** Cevap Madde 3'den söz ediyor ama [2] atfı yok  

> Evet, Kanunun yayımından önce işlenmiş kişisel veriler için geçiş süresi var. [3] madde 3(3) paragrafına göre, Kanunun yayımı tarihinden önce işlenmiş kişisel veriler, yayımı tarihinden itibaren iki yıl içinde bu Kanun hükümlerine uygun hâle getirilir. Bu süre sonunda, Kanun hükümlerine aykırı olduğu tespit edilen kişisel veriler derhâl silinir, yok edilir veya anonim hâle getirilir.

### dm10 (tek_madde) 

**Soru:** Hiç disiplin cezası almayan memura ek kademe ilerlemesi uygulanır mı?  
**Beklenen:** 657 MADDE 64  
**Bağlam:** [1] 657 MADDE 64, [2] 657 MADDE 37, [3] 657 GEÇİCİ MADDE 37, [4] 657 MADDE 68, [5] 657 MADDE 36  
**Uyarı:** Bağlamda olmayan maddeden söz ediliyor: Madde 72  

> Evet, hiçbir disiplin cezası almamış memura aylık derecelerinin yükseltilmesinde dikkate alınan ek kademe ilerlemesi uygulanabilir. Bu durum [1] madde 72 numaralı tarafından belirlenmiştir.

### dm16 (tek_madde) çelişkili

**Soru:** Memurun derece yükselmesi için hangi şartlar aranır?  
**Beklenen:** 657 MADDE 68  
**Bağlam:** [1] 657 MADDE 68, [2] 657 MADDE 67, [3] 657 MADDE 64, [4] 657 MADDE 36, [5] 657 MADDE 37  

> Memurun derece yükselmesi için aşağıdaki şartlar aranır:
> 
> - Üst derecelerden boş bir kadronun bulunması [1]
> - Derecesi içinde en az 3 yıl ve bu derecenin 3 üncü kademesinde 1 yıl bulunması [1]
> - Kadronun tahsis edildiği görev için öngörülen nitelikleri elde etmesi [1]
> - 1. derece kadrolardan en az 12 yıl, 1. ve 2. derece kadrolardan 5300 ve daha düşük ek göstergelerden en az 10 yıl, 3. ve 4. derece kadrolardan en az 8 yıl hizmetinin bulunması ve yükseköğrenim görmüş olması [1]
> - Atandıkları kadro aylıkları, başka görevlere atanma halinde kazanılmış hak sayılmaması [1]
> 
> Sağlanan mevzuat metinlerinde bu sorunun cevabı bulunamadı.

### dm26 (tek_madde) 

**Soru:** Atandığı göreve süresinde başlamayan kişi kaç yıl memur olarak istihdam edilemez?  
**Beklenen:** 657 MADDE 63  
**Bağlam:** [1] 657 MADDE 4, [2] 657 MADDE 63, [3] 657 GEÇİCİ MADDE 48, [4] 657 GEÇİCİ MADDE 37, [5] 657 MADDE 97  
**Uyarı:** Bağlamda olmayan maddeden söz ediliyor: Madde 62  

> 62. maddede belirtilen süre içinde işe başlamayan kişi 1 yıl süreyle Devlet memuru olarak istihdam edilemez. [2]

### dm27 (tek_madde) model kaçırdı

**Soru:** Kurum memurunu kendi isteği olmadan daha aşağı dereceli bir kadroya naklen atayabilir mi?  
**Beklenen:** 657 MADDE 76  
**Bağlam:** [1] 657 MADDE 76, [2] 657 MADDE 74, [3] 657 MADDE 45, [4] 657 MADDE 92, [5] 657 EK MADDE 39  

> Sağlanan mevzuat metinlerinde bu sorunun cevabı bulunamadı.

### dm28 (tek_madde) 

**Soru:** Memurluğa giriş, ilerleme ve görevin sona ermesi 657'de hangi ilkeye dayandırılmıştır?  
**Beklenen:** 657 MADDE 3  
**Bağlam:** [1] 657 MADDE 3, [2] 657 MADDE 92, [3] 657 GEÇİCİ MADDE 52, [4] 657 GEÇİCİ MADDE 4, [5] 657 GİRİŞ  
**Hata:** Cevapta hiç [n] atfı yok  

> 657 sayılı Devlet Memurları Kanununda memurluğa giriş, ilerleme ve görevin sona ermesi konularında kullanılan temel ilkeye göre:
> 
> 1. Memurluğa Giriş:
> - "İşgücü ve yeteneklerin en uygun şekilde kullanılması" ilkesine dayanmaktadır.
> 
> 2. İlerleme:
> - "İşverenlerin, memurların yeteneklerine ve işe verilen hizmetlere göre en uygun şekilde ilerleme sağlanması" ilkesine dayanmaktadır.
> 
> 3. Görevin Sona Ermesi:
> - "İşgücü ve yeteneklerin en uygun şekilde kullanılması" ve "İşverenlerin, memurların yeteneklerine ve işe verilen hizmetlere göre en uygun şekilde ilerleme sağlanması" ilkesine dayanmaktadır.
> 
> Bu ilkelere dayanarak Kanun, memurluğunun organizasyonu, istihdam şekilleri, memurun yeteneklerine ve hizmetine göre ilerleme mekanizması, görevin sona erme durumları gibi konuları düzenlemiştir.

### dm29 (tek_madde) çelişkili

**Soru:** Memurlara hangi görevler ikinci görev olarak verilebilir?  
**Beklenen:** 657 MADDE 88  
**Bağlam:** [1] 657 MADDE 87, [2] 657 MADDE 88, [3] 657 MADDE 90, [4] 657 GEÇİCİ MADDE 52, [5] 657 MADDE 86  

> Memurlara, esas görevlerinin yanında aşağıdaki görevler ikinci görev olarak verilebilir:
> 
> a) Tabiplere: il ve ilçe sağlık müdürlüğü, il sağlık müdür yardımcılığı, halk sağlığı müdürlüğü, halk sağlığı müdür yardımcılığı, sağlık grup başkanlığı, baştabiplik, baştabip yardımcılığı ile il sağlık ve halk sağlığı müdürlüklerinde ilgili mevzuatı uyarınca tabipler tarafından yürütülmesi öngörülen şube müdürlükleri [2].
> 
> b) Diş hekimlerine ve veterinerlere: meslekleri ile ilgili baştabiplik [2].
> 
> c) Öğretmenlere: okul ve enstitü müdürlüğü, başyardımcılığı ve yardımcılığı görevleri [2].
> 
> Sağlanan mevzuat metinlerinde bu sorunun cevabı bulunamadı.

### dm31 (tek_madde) 

**Soru:** 657'ye göre geçici personel kimdir?  
**Beklenen:** 657 MADDE 4  
**Bağlam:** [1] 657 GEÇİCİ MADDE 4, [2] 657 GEÇİCİ MADDE 2, [3] 657 GEÇİCİ MADDE 52, [4] 657 MADDE 239, [5] 657 MADDE 1  
**Hata:** Cevapta hiç [n] atfı yok  
**Uyarı:** Cevap Madde 239'den söz ediyor ama [4] atfı yok  

> 657 Devlet Memurları Kanunu'nda geçici personel terimi genel olarak şu grupları kapsar:
> 
> 1. Geçici görevliler: Genel olarak belirli bir süre için atanan personeller.
> 
> 2. Sürekli görevli yurt dışında çalışan memurlar: Bu memurların aylıklarının hesaplanmasında özel dikkat edilmesi gereken durumlar.
> 
> 3. İstisnai memuriyet kadrolarında olanlar: Belirli durumlarda özel kurumlar veya görevlerde çalışan personeller.
> 
> 4. Sonsuz izinli cami görevlileri: Cami görevlilerinin özel durumu.
> 
> 5. Hakimler, hakim yardımcıları, savcılar, savcı yardımcıları, Danıştay ve Sayıştay meslek mensupları: Bu mesleklerde çalışan personellerin özel durumu.
> 
> 6. Ek Geçici Maddeler: 657 Kanunun çeşitli geçici maddeleri, özel durumlar ve geçici statü personelleri için özel hükümler belirlemektedir.
> 
> Bu gruplar genel olarak Kanunun 239. Maddesine ve Ek Geçici Maddelere atıfta bulunur. Ancak, tam ve güncel bir tanımlama için 657 Kanunun 239. Maddesine ve Ek Geçici Maddelere başvurmanızı öneririm, çünkü bu belgelerde en doğru ve güncel bilgiler bulunmaktadır.

### dm32 (tek_madde) 

**Soru:** Devlet memurluğu hangi hallerde sona erer?  
**Beklenen:** 657 MADDE 98  
**Bağlam:** [1] 657 MADDE 97, [2] 657 MADDE 98, [3] 657 MADDE 125, [4] 657 MADDE 56, [5] 657 MADDE 48  
**Uyarı:** Cevap Madde 98'den söz ediyor ama [2] atfı yok  

> Devlet memurluğunun sona erme halleri, 657 Devlet Memurları Kanunu'nun Madde 98'sine göre şunlardır:
> 
> a) Bu kanun hükümlerine göre memurluktan çıkarılması;
> b) Memurluğa alınma şartlarından herhangi birini taşımadığının sonradan anlaşılması veya memurlukları sırasında bu şartlardan herhangi birini kaybetmesi;
> c) Memurluktan çekilmesi;
> ç) İstek, yaş haddi, malûllük (…)160 sebeplerinden biri ile emekliye ayrılması;
> d) Ölümü. [1]

### dm41 (tek_madde) 

**Soru:** Eşi doğum yapan memura kaç gün babalık izni verilir?  
**Beklenen:** 657 MADDE 104  
**Bağlam:** [1] 657 MADDE 104, [2] 657 MADDE 108, [3] 657 EK MADDE 43, [4] 657 MADDE 105, [5] 657 MADDE 101  
**Hata:** Cevapta hiç [n] atfı yok  
**Uyarı:** Cevap Madde 108'den söz ediyor ama [2] atfı yok  

> Babalık izni verilme süresi, eşi doğum yapan memurun durumuna göre değişkenlik gösterir. Eşinin doğum tarihinden itibaren yirmidört gün izin verilebilir [2, MADDE 108 B].

### dm42 (tek_madde) model kaçırdı

**Soru:** Memur evlenince veya yakını vefat edince kaç gün izin alır?  
**Beklenen:** 657 MADDE 104  
**Bağlam:** [1] 657 MADDE 104, [2] 657 MADDE 108, [3] 657 EK MADDE 43, [4] 657 MADDE 105, [5] 657 MADDE 102  

> Sağlanan mevzuat metinlerinde bu sorunun cevabı bulunamadı.

### dm45 (tek_madde) model kaçırdı

**Soru:** Ağır hastalığı olan yakınına bakan memura refakat izni verilir mi?  
**Beklenen:** 657 MADDE 105  
**Bağlam:** [1] 657 MADDE 105, [2] 657 MADDE 104, [3] 657 MADDE 188, [4] 657 MADDE 108, [5] 657 MADDE 208  

> Sağlanan mevzuat metinlerinde bu sorunun cevabı bulunamadı.

### dm47 (tek_madde) arama kaçırdı

**Soru:** Askere giden memurun durumu nedir?  
**Beklenen:** 657 MADDE 108  
**Bağlam:** [1] 657 MADDE 83, [2] 657 MADDE 84, [3] 657 MADDE 105, [4] 657 GEÇİCİ MADDE 52, [5] 657 MADDE 82  

> Sağlanan mevzuat metinlerinde bu sorunun cevabı bulunamadı.


Notlar faz dosyasında: `results/notlar/answers.md`
