# Cevap raporu: answers_v3

- **Tarih:** 2026-12-13  |  **Retriever:** `dense`  |  **Koleksiyon:** `mevzuat_clean`
- **Model:** `qwen2.5:7b-instruct`  |  **Prompt:** `v3`
- **Soru seti:** 100 soru (hash `7159cb6dd5`)  |  **Toplam süre:** 1937.6 sn  |  **Ort. üretim:** 19.3 sn/soru

## Cevaplı sorular

| Kategori | n | Cevap verdi | Yanlış ret (model) | Yanlış ret (arama) | Çelişkili | Citation hatası | Citation uyarısı | Beklenen maddeye atıf |
|---|---|---|---|---|---|---|---|---|
| tek_madde | 96 | 86 | 7 | 3 | 6 | 7 / 86 | 15 / 86 | 67 / 86 |
| cok_madde | 4 | 4 | 0 | 0 | 1 | 0 / 4 | 1 / 4 | 4 / 4 |
| **TOPLAM** | 100 | 90 | 7 | 3 | 7 | 7 / 90 | 16 / 90 | 71 / 90 |

### Nasıl okunur

- **Yanlış ret (model):** beklenen madde modele verilen 5 maddede vardı ama model reddetti. Prompt sorunu.
- **Yanlış ret (arama):** beklenen madde 5 maddeye hiç girmedi. Model doğru davranıp reddetti, sorun aramada.
- **Çelişkili:** atıflı bir cevap verip bir yerde ret cümlesi de yazmış. Cevap verdi sayılır, ama kullanıcı için kafa karıştırıcı.
- **Citation hatası:** bağlamda olmayan `[n]` ya da hiç atıf yok. **Uyarı:** anılan maddeye atıf yok ya da bağlam dışı bir madde anılıyor (masum olabilir, elle bak).
- İçerik doğruluğu (cevap `answer_hint` ile uyuşuyor mu) henüz ölçülmüyor. Aşağıdaki cevaplara elle bak.

## Sorunlu cevaplar

### kv03 (tek_madde) çelişkili

**Soru:** KVKK kimleri kapsar?  
**Beklenen:** 6698 MADDE 2  
**Bağlam:** [1] 6698 MADDE 33, [2] 6698 MADDE 21, [3] 6698 MADDE 25, [4] 6698 MADDE 27, [5] 6698 GEÇİCİ MADDE 2  

> KVKK (Kişisel Veriler Koruma Kanunu) 6698 sayılı KVKK mevzuatının kapsamını belirler. Bu mevzuat, Türkiye Büyük Millet Meclisi ve Cumhurbaşkanı tarafından kurulan Kişisel Verileri Koruma Kurulu (GİH) ve bu kurumun personeline uygulanır [K1, K3, K4, K5].
> 
> Bağlamda KVKK'nin kapsamı hakkında açık bir hüküm bulunmadığından, KVKK'ye göre Kişisel Verileri Koruma Kurulu ve personelinin kurumun personeli olma durumları hakkında hüküm verilemez. Bu nedenle:
> 
> Sağlanan mevzuat metinlerinde bu sorunun cevabı bulunamadı.

### kv05 (tek_madde) 

**Soru:** KVKK'da kısmi istisna halleri nelerdir?  
**Beklenen:** 6698 MADDE 28  
**Bağlam:** [1] 657 GEÇİCİ MADDE 41, [2] 6698 MADDE 27, [3] 657 GEÇİCİ MADDE 52, [4] 657 GEÇİCİ MADDE 37, [5] 657 MADDE 86  
**Hata:** Cevapta hiç [n] atfı yok  
**Uyarı:** Cevap Madde 27'den söz ediyor ama [2] atfı yok  
**Uyarı:** Bağlamda olmayan maddeden söz ediliyor: Madde 4  

> KVKK'da kısmi istisna halleri, madde 27'de belirtilen bazı özel durumlar içermektedir. Bu madde, geçici 4. maddesinin kapsamına girenlerin görevlerinde geçen sürelerin tazminat olarak değerlendirilmesini ve bazı özel durumların muvaffakiyetle geçici olarak kurumda görevlendirilebilirliğini belirtmektedir.
> 
> Bağlamda KVKK'da belirtilen kısmi istisna halleri şunlardır:
> 
> 1. **Sigortalı ve Kurul Başkanı/Kayıp Üyelere Atananlar**:
>    - Sigortalı iken Kurul Başkanı ve üyeliklerine atananların, önceki kurum ve kuruluşları ile ilişkilerinin kesilmesi, kıdem tazminatı veya iş sonu tazminatı ödenmesini gerektirmez. Bu süreler, emeklilik ikramiyesi ödenecek süre olarak değerlendirilir.
> 
> 2. **Geçici Görevlendirme**:
>    - Merkezi yönetim kapsamındaki kamu idarelerinde, sosyal güvenlik kurumlarında, mahalle idarelerinde, döner sermayeli kuruluşlarda, kanunlarla kurulan fonlarda, kamu tüzel kişiliğini haiz kuruluşlarda, sermayesinin yüzde ellisinden fazlası kamuya ait kuruluşlarda, iktisadi devlet teşekkülleri ve kamu iktisadi kuruluşları ile bunlara bağlı ortaklıklar ve müesseselerde görevli memurlar ile diğer kamu görevlileri, kurumun taleplerine ve hâkimlerin ve savcıların muvaffakiyeti ile aylık, ödenek, her türlü zam ve tazminatlar ile diğer mali ve sosyal hak ve yardımlarla geçici olarak kurumda görevlendirilebilirler.
> 
> Bu haller KVKK'nın 27. madde kapsamında belirtilmiştir ve bu özel durumlar genel kurallara özel olarak uygulanmaktadır.

### kv09 (tek_madde) çelişkili

**Soru:** Veri kayıt sistemi nedir?  
**Beklenen:** 6698 MADDE 3  
**Bağlam:** [1] 6698 MADDE 3, [2] 6698 MADDE 16, [3] 6698 MADDE 12, [4] 6698 MADDE 2, [5] 6698 GEÇİCİ MADDE 1  

> Veri kayıt sistemi, kişisel verilerin belirli kriterlere göre yapılandırılarak işlendiği kayıt sistemini ifade eder ([K1], Madde h).
> 
> Bağlamda bu konu hakkında başka bir hüküm bulunmadığından, cevap verilemedi.

### kv11 (tek_madde) 

**Soru:** Veri işleyen kimdir?  
**Beklenen:** 6698 MADDE 3  
**Bağlam:** [1] 6698 MADDE 3, [2] 6698 MADDE 12, [3] 6698 MADDE 2, [4] 6698 MADDE 11, [5] 6698 MADDE 16  
**Hata:** Cevapta hiç [n] atfı yok  

> Veri işleyen, Veri sorumlusunun verdiği yetkiye dayanarak onun adına kişisel verileri işleyen gerçek veya tüzel kişiyi ifade eder [ı).

### kv14 (tek_madde) model kaçırdı

**Soru:** Kişisel veriler ne kadar süre saklanabilir?  
**Beklenen:** 6698 MADDE 4  
**Bağlam:** [1] 6698 MADDE 4, [2] 6698 MADDE 17, [3] 6698 MADDE 9, [4] 6698 MADDE 7, [5] 6698 MADDE 28  

> Bağlamda [K1] maddeden, kişisel verilerin saklanma süresi hakkında açık bir hüküm bulunmamaktadır. Saklama süresi, verilen amaçla ve gerekli olan süre kadar olmalıdır (Madde 4 ç), ancak bu maddeden ne kadar süre boyunca saklanabileceğini belirleyen bir belirli süre bulunmamaktadır.
> 
> Sağlanan mevzuat metinlerinde bu sorunun cevabı bulunamadı. [K1]

### kv15 (tek_madde) 

**Soru:** Kişisel verilerin işlenme şartları nelerdir?  
**Beklenen:** 6698 MADDE 5  
**Bağlam:** [1] 6698 MADDE 4, [2] 6698 MADDE 5, [3] 6698 MADDE 28, [4] 6698 MADDE 3, [5] 6698 MADDE 11  
**Uyarı:** Bağlamda olmayan maddeden söz ediliyor: Madde 51, Madde 52  

> Kişisel verilerin işlenme şartları, [K1] ve [K2] maddelerine göre aşağıdaki ilkelere dayanır:
> 
> 1. Hukuka ve dürüstlük kurallarına uygun olma (Madde 4a) [K1].
> 2. Doğru ve gerektiğinde güncel olma (Madde 4b).
> 3. Belirli, açık ve meşru amaçlar için işlenme (Madde 4c).
> 4. İşlendikleri amaçla bağlantılı, sınırlı ve ölçülü olma (Madde 4ç).
> 5. İlgili mevzuatta öngörülen veya işlendikleri amaç için gerekli olan süre kadar muhafaza edilme (Madde 4d).
> 6. Açık rızası olmaksızın işlenemez (Madde 51) [K2].
> 7. Rızanın olmaması durumunda kanunlarda açıkça öngörülen, fiili imkânsızlık nedeniyle rızasını açıklayamayacak durumda bulunan veya rızasına hukuki geçerlilik tanınmayan kişinin hayat veya beden bütünlüğünün korunması için, sözleşmenin taraflarına ait verilerin işlenmesinin gerekli olması, veri sorumlusunun hukuki yükümlülüğünü yerine getirebilmesi, meşru menfaatlerine yönelik veri işleme gibi durumlarda rızanın aranmaması mümkündür (Madde 52-56) [K2].
> 
> Bağlamda belirtilen özel nitelikli kişisel verilerin işlenme şartları [K3] ve [K4] maddelerinde belirtilen genel ilkelerle birlikte değerlendirilmelidir.

### kv19 (tek_madde) çelişkili

**Soru:** Kişisel veriler hangi durumda silinmeli, yok edilmeli veya anonim hale getirilmelidir?  
**Beklenen:** 6698 MADDE 7  
**Bağlam:** [1] 6698 MADDE 7, [2] 6698 MADDE 3, [3] 6698 MADDE 28, [4] 6698 MADDE 4, [5] 6698 MADDE 6  

> Kişisel veriler, üçüncü kişilere verilmemek ve veri güvenliğine ilişkin yükümlülüklerin sağlanması hâlinde tamamen kendisiyle veya aynı konutta yaşayan aile fertleriyle ilgili faaliyetler kapsamında işlenmemektedir [K2].
> 
> Bağlamda [K1]-[K5] kaynaklarda belirtilen durumlar dışındaki başka bir durum için, kişisel verilerin silinmesi, yok edilmesi veya anonim hâle getirilmesi konusunda hüküm bulunmamaktadır.
> 
> Sağlanan mevzuat metinlerinde bu sorunun cevabı bulunamadı.

### kv20 (tek_madde) model kaçırdı

**Soru:** Kişisel verilerin yurt içinde üçüncü kişilere aktarılması nasıl düzenlenmiştir?  
**Beklenen:** 6698 MADDE 8  
**Bağlam:** [1] 6698 MADDE 3, [2] 6698 MADDE 9, [3] 6698 MADDE 8, [4] 6698 MADDE 28, [5] 6698 MADDE 1  

> Sağlanan mevzuat metinlerinde bu sorunun cevabı bulunamadı.

### kv21 (tek_madde) 

**Soru:** Kişisel veriler yurt dışına hangi durumlarda aktarılabilir?  
**Beklenen:** 6698 MADDE 9  
**Bağlam:** [1] 6698 MADDE 9, [2] 6698 MADDE 8, [3] 6698 MADDE 28, [4] 6698 MADDE 3, [5] 6698 MADDE 15  
**Hata:** Cevapta hiç [n] atfı yok  
**Uyarı:** Cevap Madde 9'den söz ediyor ama [1] atfı yok  
**Uyarı:** Cevap Madde 8'den söz ediyor ama [2] atfı yok  
**Uyarı:** Bağlamda olmayan maddeden söz ediliyor: Madde 6, Madde 5, Madde 10  

> Kişisel veriler yurt dışına aktarılabilir durumlar:
> 
> 1. **Mevzuat Belirtilen Şartların Varlığı**: Madde 9 ve 6 belirtir ki, yurt dışına aktarımın yapılabilmesi için 5. ve 6. maddelerde belirtilen şartlardan birinin varlığı gereklidir. Bu şartlar genellikle yeterlilik kararı, veri koruma güvenceleri, açık rızanın olmaması durumları gibi olabilir.
> 
> 2. **Yeterlilik Kararının Verilmesi**: Madde 9, yeterlilik kararı, Kurul tarafından verilir ve Resmî Gazete’de yayımlanır. Bu kararı verirken, Kurul, ilgili kurum ve kuruluşların görüşünü alabilir. Yeterlilik kararı en geç dört yılda bir değerlendirilir ve gerekli durumlarda değiştirilebilir, askıya alınabilir veya kaldırılabilir.
> 
> 3. **Güvencelerin Sağlanması**: Madde 9, yurt dışına aktarım için aşağıdaki güvencelerden birinin sağlanması gerektiğini belirtir:
>    - Yurt dışındaki kamu kurum ve kuruluşları ile Türkiye’deki kamu kurum ve kuruluşları veya kamu kurumu niteliğindeki meslek kuruluşları arasında yapılan uluslararası anlaşma.
>    - Ortak ekonomik faaliyette bulunan teşebbüs grubu bünyesindeki şirketlerin uymakla yükümlü oldukları, kişisel verilerin korunmasına ilişkin hükümler ihtiva eden ve Kurul tarafından onaylanan bağlayıcı şirket kuralları.
>    - Kurul tarafından ilan edilen, veri kategorileri, veri aktarımının amaçları, alıcı ve alıcı grupları, veri alıcısı tarafından alınacak teknik ve idari tedbirler, özel nitelikli kişisel veriler için alınan ek önlemler gibi hususlar.
> 
> 4. **Açık Rızanın Olmaması**: Madde 8, açık rızanın olmaması durumunda, 5. maddenin ikinci fıkrasında belirtilen şartlardan birinin varlığı hâlinde kişisel veriler yurt dışına aktarılabilir.
> 
> 5. **Diğer Kanunlarda Saklı Kalmak**: Madde 10, diğer kanunlarda yer alan hükümlerin saklı kalabileceğini belirtir.
> 
> Sağlanan mevzuat metinlerinde bu sorunun cevabı bulunmuştur.

### kv22 (tek_madde) 

**Soru:** Veri sorumlusunun aydınlatma yükümlülüğü neleri kapsar?  
**Beklenen:** 6698 MADDE 10  
**Bağlam:** [1] 6698 MADDE 18, [2] 6698 MADDE 28, [3] 6698 MADDE 9, [4] 6698 MADDE 12, [5] 6698 MADDE 10  
**Uyarı:** Cevap Madde 28'den söz ediyor ama [2] atfı yok  
**Uyarı:** Cevap Madde 10'den söz ediyor ama [5] atfı yok  

> Veri sorumlusunun aydınlatma yükümlülüğü, 6698 KVKK'nın 28. Maddesine göre aşağıdaki konuları kapsar:
> 
> - 10. Maddede öngörülen aydınlatma yükümlülüğünü yerine getirmeyenler hakkında 5.000 Türk lirasından 100.000 Türk lirasına kadar idari para cezası verilir. [K1]
> 
> Bu ceza, 10. Maddede belirtilen aydınlatma yükümlülüğünü yerine getirmeyenler için uygulanır. [K1]

### kv23 (tek_madde) 

**Soru:** KVKK'ya göre ilgili kişinin hakları nelerdir?  
**Beklenen:** 6698 MADDE 11  
**Bağlam:** [1] 6698 MADDE 11, [2] 6698 MADDE 14, [3] 6698 MADDE 1, [4] 6698 MADDE 22, [5] 6698 MADDE 10  
**Uyarı:** Bağlamda olmayan maddeden söz ediliyor: Madde 7  

> KVKK'ya göre ilgili kişinin hakları şunlardır:
> 
> a) Kişisel veri işlenip işlenmediğini öğrenme, [K1]
> b) Kişisel verileri işlenmişse buna ilişkin bilgi talep etme, [K1]
> c) Kişisel verilerin işlenme amacını ve bunların amacına uygun kullanılıp kullanılmadığını öğrenme, [K1]
> d) Yurt içinde veya yurt dışında kişisel verilerin aktarıldığı üçüncü kişileri bilme, [K1]
> e) Kişisel verilerin eksik veya yanlış işlenmiş olması hâlinde bunların düzeltilmesini isteme, [K1]
> f) 7. maddede öngörülen şartlar çerçevesinde kişisel verilerin silinmesini veya yok edilmesini isteme, [K1]
> g) Kişisel verilerin eksik veya yanlış işlenmiş olması hâlinde bunların düzeltilmesini isteme, [K1]
> h) İşlenen verilerin münhasıran otomatik sistemler vasıtasıyla analiz edilmesi suretiyle kişinin kendisi aleyhine bir sonucun ortaya çıkmasına itiraz etme, [K1]
> i) Kişisel verilerin kanuna aykırı olarak işlenmesi sebebiyle zarara uğraması hâlinde zararın giderilmesini talep etme. [K1]

### kv34 (tek_madde) 

**Soru:** Veri sorumlusu Kurulun bilgi ve belge taleplerine ne kadar sürede cevap vermelidir?  
**Beklenen:** 6698 MADDE 15  
**Bağlam:** [1] 6698 MADDE 13, [2] 6698 MADDE 15, [3] 6698 GEÇİCİ MADDE 1, [4] 6698 MADDE 12, [5] 6698 MADDE 22  
**Uyarı:** Bağlamda olmayan maddeden söz ediliyor: Madde 3  

> Veri sorumlusu, Kurulun bilgi ve belge taleplerine on beş gün içinde cevap vermelidir. Bu süre, [K3] madde 3'de belirtilmiştir.

### kv36 (tek_madde) 

**Soru:** Kurulun ihlal kararlarını kim, ne kadar sürede yerine getirir?  
**Beklenen:** 6698 MADDE 15  
**Bağlam:** [1] 6698 MADDE 15, [2] 657 MADDE 135, [3] 657 MADDE 128, [4] 657 MADDE 127, [5] 6698 MADDE 21  
**Uyarı:** Bağlamda olmayan maddeden söz ediliyor: Madde 5  

> Kurulun ihlal kararlarını, ihlalin tespit edildiği sonucunda tespit edilen hukuka aykırılıkların veri sorumlusu tarafından giderilmesine karar verilir ve bu kararı tebliğ edilir. Bu karar, tebliğden itibaren gecikmeksizin ve en geç otuz gün içinde yerine getirilir (Madde 5 [K1]).
> 
> Bağlamda, Kurulun ihlal kararlarını veri sorumlusu tarafından giderilmesine ilişkin süre belirtilmiştir.

### kv40 (tek_madde) 

**Soru:** Kişisel verilere ilişkin suçlar KVKK'da nasıl düzenlenmiştir?  
**Beklenen:** 6698 MADDE 17  
**Bağlam:** [1] 6698 MADDE 1, [2] 6698 MADDE 17, [3] 6698 MADDE 28, [4] 6698 MADDE 3, [5] 6698 MADDE 22  
**Uyarı:** Bağlamda olmayan maddeden söz ediliyor: Madde 140  

> Bağlamda [K2] madde 17 hükümleri KVKK'da kişisel verilere ilişkin sufların düzenlenmesini açıklamaktadır. Bu hükmü dayanarak cevap verilir:
> 
> Evet, KVKK'da kişisel verilere ilişkin suflar düzenlenmiştir. Bu suflar, 26/9/2004 tarihli ve 5237 sayılı Türk Ceza Kanununun 135 ile 140. maddelerinin hükümlerine dayanmaktadır. [K2]

### kv41 (tek_madde) 

**Soru:** KVKK'da hangi ihlaller için idari para cezası öngörülmüştür?  
**Beklenen:** 6698 MADDE 18  
**Bağlam:** [1] 6698 MADDE 18, [2] 6698 MADDE 21, [3] 6698 GEÇİCİ MADDE 1, [4] 6698 MADDE 25, [5] 657 MADDE 125  
**Uyarı:** Bağlamda olmayan maddeden söz ediliyor: Madde 10, Madde 12, Madde 15, Madde 16, Madde 9  

> KVKK'da idari para cezası aşağıdaki ihlaller için öngörülmüştür:
> 
> - 10. maddesinde aydınlatma yükümlülüğünü yerine getirmeyenler [K1].
> - 12. maddesinde veri güvenliğine ilişkin yükümlülükleri yerine getirmeyenler [K1].
> - 15. maddesinde Kurul tarafından verilen kararları yerine getirmeyenler [K1].
> - 16. maddesinde Veri Sorumluları Siciline kayıt ve bildirim yükümlülüğüne aykırı hareket edenler [K1].
> - 9. maddenin beşinci fıkrasında öngörülen bildirim yükümlülüğünü yerine getirmeyenler [K1].

### kv42 (tek_madde) 

**Soru:** Kamu kurumları KVKK'yı ihlal ederse ne olur?  
**Beklenen:** 6698 MADDE 18  
**Bağlam:** [1] 6698 MADDE 18, [2] 6698 MADDE 21, [3] 6698 MADDE 33, [4] 6698 MADDE 19, [5] 657 MADDE 4  
**Uyarı:** Bağlamda olmayan maddeden söz ediliyor: Madde 10, Madde 12, Madde 15, Madde 16, Madde 9  

> Kamu kurumları KVKK'yi ihlal ederse, Kurul tarafından idari para cezaları verilebilir. Bu cezaların miktarları, ihlal edilen maddelerin türüne göre değişir. Örneğin:
> 
> - 10. maddesinde aydınlatma yükümlülüğünü yerine getirmeyenler için 5.000 TL'den 100.000 TL'ye kadar ceza verilebilir.
> - 12. maddesinde veri güvenliğine ilişkin yükümlülükleri yerine getirmeyenler için 15.000 TL'den 1.000.000 TL'ye kadar ceza verilebilir.
> - 15. maddesinde Kurul tarafından verilen kararları yerine getirmeyenler için 25.000 TL'den 1.000.000 TL'ye kadar ceza verilebilir.
> - 16. maddesinde Veri Sorumluları Siciline kayıt ve bildirim yükümlülüğüne aykırı hareket edenler için 20.000 TL'den 1.000.000 TL'ye kadar ceza verilebilir.
> - 9. maddesinin beşinci fıkrasında bildirim yükümlülüğünü yerine getirmeyenler için 50.000 TL'den 1.000.000 TL'ye kadar ceza verilebilir.
> 
> Bu cezalar, Kurul tarafından uygulanır ve idare mahkemelerinde dava açılabilir. [K1]

### kv43 (tek_madde) model kaçırdı

**Soru:** Kişisel Verileri Koruma Kurumunun hukuki statüsü nedir?  
**Beklenen:** 6698 MADDE 19  
**Bağlam:** [1] 6698 MADDE 19, [2] 6698 MADDE 26, [3] 6698 MADDE 20, [4] 6698 MADDE 22, [5] 6698 MADDE 33  

> Sağlanan mevzuat metinlerinde bu sorunun cevabı bulunamadı.

### kv44 (tek_madde) çelişkili

**Soru:** Kişisel Verileri Koruma Kurumunun görevleri nelerdir?  
**Beklenen:** 6698 MADDE 20  
**Bağlam:** [1] 6698 MADDE 20, [2] 6698 MADDE 19, [3] 6698 MADDE 22, [4] 6698 MADDE 26, [5] 6698 MADDE 25  

> Kişisel Verileri Koruma Kurumunun görevleri şunlardır:
> 
> a) Kişisel verilerin, temel hak ve özgürlüklere uygun şekilde işlenmesini sağlamak [K3].
> 
> b) Kişisel verilerle ilgili haklarının ihlal edildiğini ileri sürenlerin şikâyetlerini karara bağlamak [K3].
> 
> c) Şikâyet üzerine veya ihlal iddiasını öğrenmesi durumunda görev alanına giren konularda kişisel verilerin kanunlara uygun olarak işlenip işlenmediğini incelemek ve gerektiğinde bu konuda geçici önlemler almak [K3].
> 
> d) Özel nitelikli kişisel verilerin işlenmesi için aranan yeterli önlemleri belirlemek [K3].
> 
> e) Veri Sorumluları Sicilinin tutulmasını sağlamak [K3].
> 
> f) Kurulun görev alanı ile Kurumun işleyişine ilişkin konularda gerekli düzenleyici işlemler yapmak [K3].
> 
> g) Veri güvenliğine ilişkin yükümlülükleri belirlemek amacıyla düzenleyici işlem yapmak [K3].
> 
> h) Veri sorumlusunun ve temsilcisinin görev, yetki ve sorumluluklarına ilişkin düzenleyici işlem yapmak [K3].
> 
> i) Bu Kanunda öngörülen idari yaptırımlara karar vermek [K3].
> 
> j) Diğer kurum ve kuruluşlarca hazırlanan ve kişisel verilere ilişkin hüküm içeren mevzuat taslakları hakkında görüş bildirmek [K3].
> 
> k) Kurumun stratejik planını karara bağlamak, amaç ve hedeflerini, hizmet kalite standartlarını ve performans kriterlerini belirlemek [K3].
> 
> l) Kurumun stratejik planı ile amaç ve hedeflerine uygun olarak hazırlanan bütçe teklifini görüşmek ve karara bağlamak [K3].
> 
> m) Kurumun performansı, mali durumu, yıllık faaliyetleri ve ihtiyaç duyulan konular hakkında rapor hazırlamak [K3].
> 
> Sağlanan mevzuat metinlerinde bu sorunun cevabı bulunamadı.

### kv45 (tek_madde) arama kaçırdı

**Soru:** Kişisel Verileri Koruma Kurulu kaç üyeden oluşur?  
**Beklenen:** 6698 MADDE 21  
**Bağlam:** [1] 6698 MADDE 33, [2] 6698 MADDE 26, [3] 6698 MADDE 19, [4] 6698 MADDE 27, [5] 6698 GEÇİCİ MADDE 1  

> Bağlamda Kişisel Verileri Koruma Kurulu'nun tam üyeliği hakkında belirtilmemiş. Bu nedenle, cevap:
> 
> Bağlamda Kişisel Verileri Koruma Kurulu'nun üyeliği hakkında hüküm yok.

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

> Evet, geçiş süresi var. [K1] madde 3 numaralı geçici madde 3'e göre, Kanunun yayımı tarihinden önce işlenmiş kişisel veriler, Kanunun yayımı tarihinden itibaren iki yıl içinde bu Kanun hükümlerine uygun hâle getirilir. Bu süre sonuna kadar, verilerin Kanun hükümlerine uygun hâle getirilmesi gerekmektedir. [K1] [K3]

### dm02 (tek_madde) çelişkili

**Soru:** Muvazzaf askerliğini bitiren memur kurumuna kaç gün içinde başvurmalı, kurum onu kaç gün içinde göreve başlatmalıdır?  
**Beklenen:** 657 MADDE 83  
**Bağlam:** [1] 657 MADDE 83, [2] 657 MADDE 108, [3] 657 GEÇİCİ MADDE 48, [4] 657 MADDE 225, [5] 657 MADDE 92  

> Bağlamda bu sorunun cevabı bulunmamaktadır. [K1] maddesi muvazzaf askerlik hizmetinin tamamlanmış olanların kurumlarına başvurma süresini ve kurumun göreve başlatma süresini belirtmektedir, ancak soru kurumun memurun göreve başlatma süresini soruyor. Bu maddeden sonraki maddelerde de bu konu hakkında herhangi bir hüküm bulunmamaktadır.
> 
> Cevap: Sağlanan mevzuat metinlerinde bu sorunun cevabı bulunamadı.

### dm07 (tek_madde) model kaçırdı

**Soru:** Memurlar ticaret yapabilir mi?  
**Beklenen:** 657 MADDE 28  
**Bağlam:** [1] 657 MADDE 28, [2] 657 MADDE 29, [3] 657 MADDE 27, [4] 657 MADDE 218, [5] 657 MADDE 10  

> Sağlanan mevzuat metinlerinde bu sorunun cevabı bulunamadı.

### dm11 (tek_madde) 

**Soru:** Devlet memurlarına verilebilecek disiplin cezaları nelerdir?  
**Beklenen:** 657 MADDE 125  
**Bağlam:** [1] 657 MADDE 125, [2] 657 MADDE 126, [3] 657 MADDE 124, [4] 657 MADDE 133, [5] 657 MADDE 131  
**Hata:** Cevapta hiç [n] atfı yok  
**Uyarı:** Cevap Madde 125'den söz ediyor ama [1] atfı yok  

> Devlet memurlarına verilebilecek disiplin cezaları şunlardır:
> 
> - Uyarma: Görevinde ve davranışlarında daha dikkatli olması gerektiğinin yazılı bildirilmesidir. (Madde 125 A)
> - Kınama: Görevinde ve davranışlarında kusurlu olduğunun yazılı bildirilmesidir. (Madde 125 B)
> - Aylıktan kesme: Brüt aylık maaşından 1/30 - 1/8 arasında kesinti yapmasıdır. (Madde 125 C)
> - Kademe ilerlemesinin durdurulması: Bulunduğu kademede ilerlemesinin 1 - 3 yıl durdurulmasıdır. (Madde 125 D)
> - Devlet memurluğundan çıkarma: Bir daha Devlet memurluğuna atanmamak üzere memurluktan çıkarmaktır. (Madde 125 E)
> 
> Sağlanan mevzuat metinlerinde bu sorunun cevabı bulunmuştur.

### dm12 (tek_madde) 

**Soru:** Memurluktan çıkarma cezasını kim verir?  
**Beklenen:** 657 MADDE 126  
**Bağlam:** [1] 657 MADDE 126, [2] 657 MADDE 128, [3] 657 MADDE 125, [4] 657 MADDE 132, [5] 657 MADDE 133  
**Uyarı:** Cevap Madde 126'den söz ediyor ama [1] atfı yok  

> Memurluktan çıkarma cezası, memurun bağlı bulunduğu kurumun yüksek disiplin kurulu kararı ile verilir ([K3], Madde 126).

### dm16 (tek_madde) çelişkili

**Soru:** Memurun derece yükselmesi için hangi şartlar aranır?  
**Beklenen:** 657 MADDE 68  
**Bağlam:** [1] 657 MADDE 68, [2] 657 MADDE 67, [3] 657 MADDE 64, [4] 657 MADDE 36, [5] 657 MADDE 37  

> Derece yükselmesi için aşağıdaki şartlar aranır:
> 
> 1. Üst derecelerden boş bir kadronun bulunması (A Bendsi, [K1] Madde 68 A a).
> 
> 2. Derecesi içinde en az 3 yıl ve bu derecenin 3 üncü kademesinde 1 yıl bulunması (A Bendsi, [K1] Madde 68 A b).
> 
> 3. Kadronun tahsis edildiği görev için öngörülen nitelikleri elde etmesi (A Bendsi, [K1] Madde 68 A c).
> 
> 4. Derece yükselmesindeki süre kaydı aranmaksızın, daha aşağıdaki derecelerden atama yapılabilir (B Bendsi, [K1] Madde 68 B).
> 
> 5. Atandıkları kadro aylıkları, başka görevlere atanma halinde kazanılmış hak sayılmaz (B Bendsi, [K1] Madde 68 B).
> 
> Sağlanan mevzuat metinlerinde bu sorunun cevabı bulunamadı.

### dm19 (cok_madde) çelişkili

**Soru:** Memur görevden ayrıldıktan sonra kamu hizmetine ilişkin gizli bilgileri açıklayabilir mi, açıklarsa cezası nedir?  
**Beklenen:** 657 MADDE 31, 657 MADDE 125  
**Bağlam:** [1] 657 MADDE 31, [2] 657 MADDE 15, [3] 657 MADDE 30, [4] 657 MADDE 125, [5] 657 MADDE 97  
**Uyarı:** Cevap Madde 125'den söz ediyor ama [4] atfı yok  

> Hayır, memur görevden ayrıldıktan sonra kamu hizmetine ilişkin gizli bilgileri açıklayamaz. Bu durumda, Madde 125 (K1) "Yetki almadan gizli bilgileri açıklamak" fiili cezai olarak değerlendirilir ve aylıktan kesme cezası uygulanır [K1, K5].
> 
> Bağlamda bu konu hakkında başka bir hüküm bulunmadığından, ret cümlesi yazılmalıdır: "Bağlamda memurun görevden ayrıldıktan sonra gizli bilgileri açıklayabileceğine dair hüküm bulunmadığı için, bu durumda memur gizli bilgileri açıklayamaz."

### dm25 (tek_madde) 

**Soru:** Gerçeğe aykırı rapor ve belge düzenleyen memura hangi ceza verilir?  
**Beklenen:** 657 MADDE 125  
**Bağlam:** [1] 657 MADDE 125, [2] 657 MADDE 11, [3] 657 MADDE 126, [4] 657 MADDE 128, [5] 657 MADDE 13  
**Hata:** Cevapta hiç [n] atfı yok  
**Uyarı:** Cevap Madde 125'den söz ediyor ama [1] atfı yok  

> Uyarma cezası verilir. (Madde 125 A-a)
> 
> Bu durum, memurun görevinde ve davranışlarında daha dikkatli olması gerektiğinin yazı ile bildirilmesine (uyarma) denktir. Bağımsız bir ceza türü olarak belirtilmiş olup, rapor ve belge düzenlemelerinde gerçekçi olmayan davranışlar için uygulanabilir.

### dm28 (tek_madde) 

**Soru:** Memurluğa giriş, ilerleme ve görevin sona ermesi 657'de hangi ilkeye dayandırılmıştır?  
**Beklenen:** 657 MADDE 3  
**Bağlam:** [1] 657 MADDE 3, [2] 657 MADDE 92, [3] 657 GEÇİCİ MADDE 52, [4] 657 GEÇİCİ MADDE 4, [5] 657 GİRİŞ  
**Hata:** Cevapta hiç [n] atfı yok  

> 657 sayılı Devlet Memurları Kanunu'nda memurluğa giriş, ilerleme ve görevin sona ermesi konularında kullanılan temel ilkeye göre:
> 
> 1. Memurluğa Giriş:
> - "İşgücü ve yeteneklerin en uygun şekilde kullanılması" ilkesine dayanmaktadır.
> 
> 2. İlerleme:
> - "İşverenin memurlarına en uygun olanı seçme" ilkesine dayanmaktadır.
> 
> 3. Görevin Sona Ermesi:
> - "İşverenin memurlarından en uygun olanı seçme" ilkesine dayanmaktadır.
> 
> Bu ilkelere dayanarak kanun, memurluğunun organizasyonu, istihdam şekilleri ve memurların görevlerinin ataması konularında karar vermektedir.

### dm31 (tek_madde) 

**Soru:** 657'ye göre geçici personel kimdir?  
**Beklenen:** 657 MADDE 4  
**Bağlam:** [1] 657 GEÇİCİ MADDE 4, [2] 657 GEÇİCİ MADDE 2, [3] 657 GEÇİCİ MADDE 52, [4] 657 MADDE 239, [5] 657 MADDE 1  
**Hata:** Cevapta hiç [n] atfı yok  

> 657 sayılı Devlet Memurları Kanunu'nda geçici personel terimi genel anlamda şu grupları kapsar:
> 
> 1. Geçici görevliler: Genel olarak belirli bir süre için atanan personeller.
> 
> 2. İstisnai memuriyet kadrolarında olanlar: Belirli durumlarda memuriyet kadrolarına alınmış, ancak normal memur olmayan personeller.
> 
> 3. Sonsuz izinli cami görevlileri: Cami görevlerinde sonsuz izinli olarak görev yapan personeller.
> 
> 4. Hakimler, hakim yardımcıları, savcılar, savcı yardımcıları, Danıştay ve Sayıştay meslek mensupları gibi özel kadrolarda çalışan personeller.
> 
> 5. Ek Geçici Maddeler: 657 sayılı Kanunun çeşitli ek geçici maddeleri tarafından belirlenen özel durumlar altında çalışan personeller.
> 
> 6. İptal Kararlarına Tabi Personel: Anayasa Mahkemesi kararıyla geçici olarak yürürlüğe giren bazı kanun maddelerinin yürürlüğünden kaldırıldığı durumlarda, o maddelerin yürürlüğünden kaldırıldığı tarih itibariyle hala görevde olan personeller.
> 
> Bu gruplar genel olarak Kanunun yürürlüğe girdiği tarihten itibaren, belirli geçici durumlar veya özel durumlar altında çalışan ve normal memur olmayan personelleri ifade eder. Ancak, kesin tanımlama için belirli geçici maddelerin içeriği dikkatlice incelenebilir.

### dm41 (tek_madde) 

**Soru:** Eşi doğum yapan memura kaç gün babalık izni verilir?  
**Beklenen:** 657 MADDE 104  
**Bağlam:** [1] 657 MADDE 104, [2] 657 MADDE 108, [3] 657 EK MADDE 43, [4] 657 MADDE 105, [5] 657 MADDE 101  
**Uyarı:** Cevap Madde 104'den söz ediyor ama [1] atfı yok  

> Eşi doğum yapan memura on gün babalık izni verilir. Bu bilgi, BAĞLAM'daki [K2] madde 108B kısım'ına dayanır: "Doğum yapan memura, 104 üncü madde uyarınca verilen doğum sonrası analık izni süresinin veya aynı maddenin (F) fıkrası uyarınca verilen izin süresinin bitiminden; eşi doğum yapan memura ise, doğum tarihinden itibaren istekleri üzerine yirmidört aya kadar aylıksız izin verilir." Ancak soruda sadece babalık izni sorulduğu için, bu iznin gün sayısını veren [K2] madde 108B kısım'ına dayanarak cevap verilmiştir.

### dm42 (tek_madde) model kaçırdı

**Soru:** Memur evlenince veya yakını vefat edince kaç gün izin alır?  
**Beklenen:** 657 MADDE 104  
**Bağlam:** [1] 657 MADDE 104, [2] 657 MADDE 108, [3] 657 EK MADDE 43, [4] 657 MADDE 105, [5] 657 MADDE 102  

> Sağlanan mevzuat metinlerinde bu sorunun cevabı bulunamadı.

### dm43 (tek_madde) model kaçırdı

**Soru:** Memura başka mazeretler için ne kadar izin verilebilir?  
**Beklenen:** 657 MADDE 104  
**Bağlam:** [1] 657 MADDE 104, [2] 657 MADDE 105, [3] 657 MADDE 108, [4] 657 MADDE 72, [5] 657 MADDE 103  

> Bağlamda, memura başka mazeretler için verilebilecek izin miktarı konusunda açık bir hüküm bulunmamaktadır. Bu nedenle, sorunun cevabı bulunamadı.
> 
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


Notlar: `results/notlar/sonuclar.md`
