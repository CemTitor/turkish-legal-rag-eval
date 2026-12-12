# Hakem raporu: phase4_g100_answers_dense_v2

- **Tarih:** 2026-12-10  |  **Hakem:** `qwen2.5:14b-instruct` (prompt `v1`)  |  **Cevap modeli:** `qwen2.5:7b-instruct` (prompt `v2`, `dense`)
- **Soru seti:** 100 soru (hash `7159cb6dd5`)  |  **Süre:** 4688.9 sn  |  **Bağlamı eşleşmeyen:** yok

| Kategori | n | Correct | Partial | Incorrect | Refused | Answer correctness | Answer correctness (answered) | Answer relevance | Off-topic | Faithfulness | Citation precision | Unsupported citations |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| tek_madde | 96 | 51 | 27 | 4 | 13 | 0.68 | 0.79 | – | 0 | 0.93 | 0.89 | 24 |
| cok_madde | 4 | 2 | 2 | 0 | 0 | 0.75 | 0.75 | – | 0 | 0.72 | 0.67 | 5 |
| **TOPLAM** | 100 | 53 | 29 | 4 | 13 | 0.68 | 0.79 | – | 0 | 0.92 | 0.87 | 29 |

| Köken | n | Correct | Partial | Incorrect | Refused | Answer correctness | Answer correctness (answered) | Answer relevance | Off-topic | Faithfulness | Citation precision | Unsupported citations |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| web_kvkk_100_soru | 50 | 27 | 15 | 1 | 7 | 0.69 | 0.80 | – | 0 | 0.95 | 0.86 | 18 |
| web_kvkk_100_soru_birlesik | 3 | 1 | 2 | 0 | 0 | 0.67 | 0.67 | – | 0 | 0.62 | 0.55 | 5 |
| web_akdeniz_657_test | 37 | 23 | 9 | 3 | 1 | 0.76 | 0.79 | – | 0 | 0.89 | 0.94 | 5 |
| web_memurlar_net_izinler | 10 | 2 | 3 | 0 | 5 | 0.35 | 0.70 | – | 0 | 0.95 | 0.91 | 1 |
| **TOPLAM** | 100 | 53 | 29 | 4 | 13 | 0.68 | 0.79 | – | 0 | 0.92 | 0.87 | 29 |

### Nasıl okunur

- **Answer correctness:** correct=1, partial=0.5, incorrect ve refused=0; cevaplı soruların ortalaması. **Answered:** yalnızca reddedilmeyenler. v2'de incorrect = ana hüküm yanlış ya da konu dışı.
- **Answer relevance (v2):** relevant=1, partial=0.5, off_topic=0; cevap doğru olmasa da sorulan soruya mı cevap veriyor.
- **Faithfulness:** cevaptaki iddiaların bağlamda karşılığı olan oranı (cevap başına, sonra ortalama).
- **Citation precision:** `[K]` etiketli iddiaların, etiketin gösterdiği madde tarafından gerçekten desteklenen oranı (tüm atıflı iddialar tek havuzda).
- Hakem de bir model; kararları aşağıdaki örnekle elle kontrol edilir.

## Human evaluation (insan etiketleriyle uyum)

İnsan etiketi olan 10 cevapta hakem correctness'te **5/10** kez insanla aynı karar verdi. Etiketler: `human_labels.jsonl`.

| Soru | İnsan | Hakem | Relevance (insan / hakem) | Not |
|---|---|---|---|---|
| kv42 | incorrect | partial ❌ | relevant / – | Kamu kurumuna idari para cezası değil disiplin hükümleri uygulanır; ana hüküm yanlış. Cevap soruya değiniyor. |
| dm34 | correct | correct | relevant / – | Soru yalnızca greve katılmayı soruyor; 'Hayır' tam cevap. |
| kv31 | correct | correct | relevant / – |  |
| kv30 | incorrect | partial ❌ | off_topic / – | Cevap 4734 (ihale) şikâyet süresini anlatıyor; soru KVKK'daki Kurul şikâyeti. |
| dm33 | correct | correct | relevant / – | Soru 'ek izin verilir mi?'; 'Evet, ek sağlık izni' yeterli. 'Her yıl, bir ay' sorulmuyor. |
| kv10 | correct | correct | relevant / – |  |
| kv44 | partial | incorrect ❌ | partial / – | Sayılan görevler kanunda var ama çoğu Kurum'un değil Kurul'un görevleri; incorrect sert. |
| kv07 | partial | correct ❌ | relevant / – | Biyometrik ve genetik veri eksik. |
| dm02 | correct | correct | relevant / – |  |
| kv11 | correct | partial ❌ | relevant / – | Tanım kelimesi kelimesine doğru; atıf etiketi bozuk ama bu citation precision'ın konusu. |

## Incorrect ve partial cevaplar

### kv01 (partial, relevance None)

**Soru:** Kişisel Verilerin Korunması Kanunu ne zaman yürürlüğe girdi?  
**Beklenen:** Yayımı tarihinde (7/4/2016); 8, 9, 11, 13-18. maddeler ve bazı hükümler yayımından altı ay sonra.  
**Hakem:** Cevap yayım tarihini doğru veriyor ancak belirtilen maddelerin ve hükümlerin altı ay sonra yürürlüğe girdiğini belirtmiyor.

> Kişisel Verilerin Korunması Kanunu, 24 Mart 2016 tarihinde kabul edilip, 7 Nisan 2016 tarihinde resmî gazete sayısının 29677 numarasıyla yayımlandığına göre, bu kanun 7 Nisan 2016 tarihinden yürürlüğe girdi. [K2]

### kv05 (partial, relevance None)

**Soru:** KVKK'da kısmi istisna halleri nelerdir?  
**Beklenen:** Suç işlenmesinin önlenmesi, ilgili kişinin alenileştirdiği veri, denetim/düzenleme görevi ve disiplin soruşturması, ekonomik ve mali çıkarların korunması: aydınlatma, haklar (zarar giderme hariç) ve sicil hükümleri uygulanmaz.  
**Hakem:** Cevap KVKK'nın madde 27'ye ve geçici 4. maddenin kapsamına girenlerin tazminatları konusuna odaklanırken, KVKK'da kısmi istisna hallerinin tamamı değil.

> KVKK'da kısmi istisna halleri, madde 27'de belirtilen geçici 4. maddesinin kapsamına girenlerin görevlerinde geçirilen sürelerin makam tazminatı ile temsil tazminatı ödenmesi gereken süre olarak değerlendirilmesi ve kurumun muvafakati ile geçici olarak görevlendirilen memurlar için belirli hükümlerdir. [K3]

### kv11 (partial, relevance None)

**Soru:** Veri işleyen kimdir?  
**Beklenen:** Veri sorumlusunun verdiği yetkiye dayanarak onun adına kişisel verileri işleyen gerçek veya tüzel kişi.  
**Hakem:** Cevap, veri işleyenin tanımını doğru veriyor ancak veri işleyenin tanımıyla veri sorumlusunun tanımını karıştırmış.

> Veri işleyen, Veri sorumlusunun verdiği yetkiye dayanarak onun adına kişisel verileri işleyen gerçek veya tüzel kişiyi ifade eder [ı) Veri sorumlusu, [K1]].

### kv17 (partial, relevance None)

**Soru:** Veri sorumlusunun meşru menfaati için veri işlenmesi hangi koşulla mümkündür?  
**Beklenen:** İlgili kişinin temel hak ve özgürlüklerine zarar vermemek kaydıyla veri sorumlusunun meşru menfaati için işleme zorunluysa.  
**Hakem:** Cevap, meşru menfaati olan kişinin talebi ve sicile erişim şartlarının sağlanması koşullarını belirtiyor ancak, ilgili kişinin temel hak ve özgürlüklerine zarar vermemek kaydıyla şartını belirtmiyor.

> Veri sorumlusunun meşru menfaati için veri işlenmesi, [K4] madde 9.6 c) bendine dayanılarak, meşru menfaati olan kişinin talebi ve sicile erişim şartlarının sağlanması koşuluyla mümkündür.

### kv19 (partial, relevance None)

**Soru:** Kişisel veriler hangi durumda silinmeli, yok edilmeli veya anonim hale getirilmelidir?  
**Beklenen:** İşlenmesini gerektiren sebepler ortadan kalktığında, resen veya ilgili kişinin talebiyle.  
**Hakem:** Cevap, kişisel verilerin silinmesi, yok edilmesi veya anonim hâle getirilmesi için belirtilen koşulları doğru bir şekilde veriyor ancak, belirli bir kişiye ait talep durumunu tam olarak ifade etmiyor.

> Kişisel veriler, sebeplerin ortadan kalkması hâlinde veya kişinin talebi üzerine veri sorumlusu tarafından silinir, yok edilir veya anonim hâle getirilir [K1, K2, K3, K4, K5].

### kv24 (partial, relevance None)

**Soru:** Veri sorumlusunun veri güvenliğine ilişkin yükümlülükleri nelerdir?  
**Beklenen:** Hukuka aykırı işlemeyi ve erişimi önlemek, verilerin muhafazasını sağlamak için teknik ve idari tedbirleri almak, denetim yapmak; ihlali en kısa sürede ilgiliye ve Kurula bildirmek.  
**Hakem:** Cevap, veri sorumlusunun yükümlülüklerini belirtiyor ancak bazı önemli bilgiler eksik veya yanlış.

> Veri sorumlusunun veri güvenliğine ilişkin yükümlülükleri şunlardır:
> 
> 1. Uygun güvenlik düzeyini temin etmeye yönelik gerekli her türlü teknik ve idari tedbirleri almak [K1].
> 
> 2. Kendi kurumunda veya kuruluşunda, Kanun hükümlerinin uygulanmasını sağlamak amacıyla gerekli denetimleri yapmak veya yaptırmak [K1].
> 
> 3. Veri sorumluları ile veri işleyen kişilerin, öğrendikleri kişisel verileri Kanun hükümlerine aykırı olarak başkasına açıklayamaz ve işleme amacı dışında kullanamazlarını ve bu yükümlülüklerin görevden ayrılmalarından sonra da devam etmesini sağlamak [K1].
> 
> 4. Kanuni olmayan yollarla elde edilen işlenen kişisel verilerin durumunu en kısa sürede ilgilisine ve Kurula bildirmek [K1].
> 
> Sağlanan mevzuat metinlerinde bu sorunun cevabı bulunamadı.

### kv29 (partial, relevance None)

**Soru:** Veri sorumlusu ilgili kişinin talebine nasıl cevap verebilir?  
**Beklenen:** Talebi kabul eder veya gerekçesini açıklayarak reddeder ve cevabını yazılı ya da elektronik ortamda bildirir.  
**Hakem:** Cevap, talebin sonuçlandırılması süresini ve koşullarını doğru veriyor ancak cevabın kabul veya reddedilmesi ve yazılı veya elektronik ortamda bildirilmesi konusunda eksik.

> Veri sorumlusu talebinin niteliğine göre en kısa sürede ve en geç otuz gün içinde ücretsiz olarak sonuçlandırabilir [K1][K2].

### kv30 (partial, relevance None)

**Soru:** Kurula şikâyet hangi süre içinde yapılmalıdır?  
**Beklenen:** Veri sorumlusunun cevabını öğrendiği tarihten itibaren otuz gün ve her halde başvuru tarihinden itibaren altmış gün içinde.  
**Hakem:** Cevap, Kurula şikâyetin yapıldığı süreleri doğru vermemektedir ancak ihale sürecindeki işlemlerle ilgili süreleri doğru vermektedir.

> Kurula şikâyet, ihale sürecindeki işlem veya eylemlerin hukuka aykırılığı iddiasıyla, bu işlem veya eylemlerin farkına varıldığı veya farkına varılmış olması gereken tarihten itibaren 21 inci maddenin (b) ve (c) bendlerine göre yapılan ihalelerde beş gün, diğer hallerde ise on gün içinde ve sözleşmenin imzalanmasından önce, ihaleyi yapan idareye yapılır. [K1]

### kv33 (partial, relevance None)

**Soru:** Kurul şikâyet olmadan da inceleme yapabilir mi?  
**Beklenen:** Evet, ihlal iddiasını öğrenmesi durumunda resen inceleme yapar.  
**Hakem:** Cevap, Kurul'un inceleme yapma yetkisini doğru şekilde belirtiyor ancak 'şikâyet olmadan da inceleme yapabilir' ifadesini tam olarak yansıtmıyor.

> Evet, Kurul şikâyet olmadan da inceleme yapabilir [K1].
> 
> Maddede belirtilen gibi, Kurul "şikâyet üzerine veya ihlal iddiasını öğrenmesi durumunda" gerekli incelemeyi yapabilir [K1 (3)]. Bu ifade, Kurul'un sadece şikayetçi tarafından istenmeyen inceleme yapma hakkını belirtmiyor. Dolayısıyla, Kurul şikâyet olmadan da inceleme yapabilir, ancak bu durumda "ihlal iddiasını öğrenmesi durumunda" olmalıdır.

### kv34 (partial, relevance None)

**Soru:** Veri sorumlusu Kurulun bilgi ve belge taleplerine ne kadar sürede cevap vermelidir?  
**Beklenen:** On beş gün içinde.  
**Hakem:** Cevap, veri sorumlusunun cevap verme süresini yanlış veriyor ancak Kurulun taleplerine cevap verme süresini doğru veriyor.

> Veri sorumlusu, Kurulun taleplerine en kısa sürede ve en geç otuz gün içinde cevap vermelidir. [K2]

### kv35 (partial, relevance None)

**Soru:** Kurul şikâyete ne kadar sürede cevap vermek zorundadır?  
**Beklenen:** Şikâyet üzerine inceleme yapar; altmış gün içinde cevap verilmezse talep reddedilmiş sayılır.  
**Hakem:** Cevap, 60 gün süre bilgisini doğru veriyor ancak yanlış bir maddeye atıf yapıyor.

> Kurul, şikayet üzerine talebi inceleyerek 60 gün içinde cevap vermek zorundadır ([K3] Madde 14). Eğer cevap verilmezse, şikayetçi talebin reddi kabul edilecektir.

### kv36 (partial, relevance None)

**Soru:** Kurulun ihlal kararlarını kim, ne kadar sürede yerine getirir?  
**Beklenen:** Veri sorumlusu, kararın tebliğinden itibaren gecikmeksizin ve en geç otuz gün içinde.  
**Hakem:** Cevap, Kurulun ihlal kararlarını yerine getirme süresini doğru veriyor ancak bazı bilgiler yanlış veya eksik.

> Kurulun ihlal kararlarını, tespit edilen tarihte taraflar ve ilgililer dinlenildikten sonra, Kurumun internet sayfasında yayınlanan karar tarihini izleyen beş iş günü içinde yerine getirirler. Bu süre, şikayet ve itirazen şikayet başvurusunda yapılan ihalelerle ilgili durumlarda on iş günü olabilir, ancak bu durum özel koşullara dayanır. [K3]

### kv39 (partial, relevance None)

**Soru:** Veri Sorumluları Siciline başvuruda hangi bilgiler bildirilir?  
**Beklenen:** Veri sorumlusu ve temsilcisinin kimlik ve adresi, işleme amacı, kişi grupları ve veri kategorileri, alıcı grupları, yabancı ülkelere aktarımı öngörülen veriler, güvenlik tedbirleri ve azami muhafaza süresi.  
**Hakem:** Cevap, sorunun doğru bilgileri içeriyor ancak belirli bir maddeye atıfta bulunmadan ve bazı bilgiler eksik.

> Veri Sorumluları Siciline başvuruda bildirilecek bilgiler şunlardır: [K3]
> 
> a) Veri sorumlusu ve varsa temsilcisinin kimlik ve adres bilgileri.
> b) Kişisel verilerin hangi amaçla işleneceği.
> c) Veri konusu kişi grubu ve grupları ile bu kişilere ait veri kategorileri hakkındaki açıklamalar.
> ç) Kişisel verilerin aktarılabileceği alıcı veya alıcı grupları.
> d) Yabancı ülkelere aktarımı öngörülen kişisel veriler.
> e) Kişisel veri güvenliğine ilişkin alınan tedbirler.
> f) Kişisel verilerin işlendikleri amaç için gerekli olan azami süre. [K3]

### kv42 (partial, relevance None)

**Soru:** Kamu kurumları KVKK'yı ihlal ederse ne olur?  
**Beklenen:** İdari para cezası yerine, ihlali yapan kamu görevlileri hakkında disiplin hükümleri uygulanır ve sonuç Kurula bildirilir.  
**Hakem:** Ceza uygulaması ve idari para cezası hakkında doğru bilgi veriyor ancak disiplin cezaları ve sonuçların Kurula bildirilmesi konusunda bilgi eksikliği var.

> Kamu kurumları KVKK'yi ihlal ederse, Kurul tarafından verilen idari para cezası uygulanır. Bu ceza, 5.000 Türk lirasından 1.000.000 Türk lirasına kadar olabilir (Madde 18 [K1]).
> 
> Bu ceza uygulanmış olup, ihlal eden kamu kurumu idare mahkemelerinde dava açılabilir (Madde 18 [K1] (3)).

### kv44 (incorrect, relevance None)

**Soru:** Kişisel Verileri Koruma Kurumunun görevleri nelerdir?  
**Beklenen:** Uygulamaları ve gelişmeleri takip etmek, değerlendirme yapmak, uluslararası işbirliği, mevzuat görüşü vermek, sicili tutmak, eğitim ve bilgilendirme gibi görevler.  
**Hakem:** Cevap, Kurumun görevlerini belirtmek yerine Kurulun görevlerini belirtiyor.

> Kişisel Verileri Koruma Kurumunun görevleri şunlardır:
> 
> a) Kişisel verilerin, temel hak ve özgürlüklere uygun şekilde işlenmesini sağlamak [K3].
> 
> b) Şikâyet üzerine veya ihlal iddiasını öğrenmesi durumunda resen görev alanına giren konularda kişisel verilerin kanunlara uygun olarak işlenip işlenmediğini incelemek ve gerekli geçici önlemleri almak [K3].
> 
> c) Özel nitelikli kişisel verilerin işlenmesi için aranan yeterli önlemleri belirlemek [K3].
> 
> d) Veri Sorumluları Sicilinin tutulmasını sağlamak [K3].
> 
> e) Kurulun görev alanı ile Kurumun işleyişine ilişkin konularda gerekli düzenleyici işlemler yapmak [K3].
> 
> f) Veri güvenliğine ilişkin yükümlülükleri belirlemek amacıyla düzenleyici işlem yapmak [K3].
> 
> g) Veri sorumlusunun ve temsilcisinin görev, yetki ve sorumluluklarına ilişkin düzenleyici işlem yapmak [K3].
> 
> h) Bu Kanunda öngörülen idari yaptırımlara karar vermek [K3].
> 
> i) Kurumun stratejik planını karara bağlamak, amaç ve hedeflerini, hizmet kalite standartlarını ve performans kriterlerini belirlemek [K3].
> 
> j) Kurumun stratejik planı ile amaç ve hedeflerine uygun olarak hazırlanan bütçe teklifini görüşmek ve karara bağlamak [K3].
> 
> k) Kurumun performansı, mali durumu, yıllık faaliyetleri ve ihtiyaç duyulan konular hakkında rapor hazırlamak [K3].
> 
> Sağlanan mevzuat metinlerinde bu sorunun cevabı bulunamadı.

### kv48 (partial, relevance None)

**Soru:** Kurul nasıl toplanır ve karar alır?  
**Beklenen:** Toplantı günlerini Başkan belirler; Başkan dahil en az altı üyeyle toplanır ve üye tam sayısının salt çoğunluğuyla karar alır; çekimser oy kullanılamaz.  
**Hakem:** Cevap, Kurul'un toplanma ve karar alma usulünü doğru bir şekilde veriyor ancak, başkanın toplantı günlerini belirleme yetkisini ve üye tam sayısının salt çoğunluğuyla karar almanın gerekliliğini belirtmiyor.

> Kurul, başkanın veya başkanın bulunmadığı durumda ikinci başkanın çağrısı üzerine üye tam sayısı ile toplanır ve çoğunlukla karar alır. Oyların eşit olması halinde başkanın bulunduğu taraf çoğunlukta kabul edilir. [K3]

### kv52 (partial, relevance None)

**Soru:** Sağlık verisi özel nitelikli veri midir ve hangi şartlarda işlenebilir?  
**Beklenen:** Evet; açık rıza ile ya da kamu sağlığı, koruyucu hekimlik, teşhis ve tedavi gibi amaçlarla sır saklama yükümlülüğü altındaki kişi veya yetkili kurumlarca işlenebilir.  
**Hakem:** Ceavap, sağlık verisinin özel nitelikli veri olduğunu ve belirli şartlarda işlenebileceğini doğru olarak belirtiyor ancak bazı önemli detayları eksik veya yanlış olarak ifade ediyor.

> Evet, sağlık verisi özel nitelikli kişisel veridir [K1] (Maddeler 6 ve 5). Bu verilerin işlenmesi, açık rızanın olması, kanunlarda açıkça öngörülmeleri, veya diğer belirtilen şartların biri geçerli olmasında mümkündür [K2] (Maddeler 5 ve 6).

### kv53 (partial, relevance None)

**Soru:** Hakkımdaki verilerin silinmesini kimden ve nasıl isteyebilirim?  
**Beklenen:** Veri sorumlusuna yazılı olarak veya Kurulun belirlediği yöntemlerle başvurarak; silme talebi 11. maddedeki haklardandır.  
**Hakem:** Cevap, verinin silinmesi hakkını doğru şekilde belirtiyor ancak Kurulun belirlediği yöntemlerle başvurmayı belirtmiyor.

> Hayır, hakkınızda verilerin silinmesini istemek için kendiniz veri sorumlusuyla başvurarak yapabilirsiniz. Bu, 6698 KVKK'nın Madde 11'e dayanarak belirtilmiştir [K2].

### dm06 (incorrect, relevance None)

**Soru:** Memur tüketim kooperatifinin yönetim kurulunda görev alabilir mi?  
**Beklenen:** Evet; üyesi olduğu yapı, kalkınma ve tüketim kooperatiflerinin yönetim ve denetim kurulu üyelikleri yasağın dışındadır.  
**Hakem:** Cevap, memurların tüketim kooperatiflerinde görev alabileceğini yanlış olarak ifade etmektedir.

> Hayır, memur tüketim kooperatifinin yönetim kurulunda görev alamazlar. Bu durum [K1] madde 28'de belirtilmiştir: "Memurlar... tüketim kooperatifleri, kamu kurumu niteliğindeki meslek kuruluşları ve kanunla veya Cumhurbaşkanlığı kararnamesiyle kurulmuş yardım sandıklarının yönetim, denetim ve disiplin kurulları üyelikleri ile özel kanunlarda belirtilen görevler bu yasaklamanın dışındadır." Bu madde, memurların tüketim kooperatiflerindeki görev alamayacağına dair açık bir yasak içerdiği için cevap hayır olarak verilir.

### dm14 (partial, relevance None)

**Soru:** Disiplin cezaları ne kadar süre sonra özlük dosyasından silinebilir?  
**Beklenen:** Uyarma ve kınama 5 yıl, diğer cezalar (çıkarma hariç) 10 yıl sonra, atamaya yetkili amire başvurarak.  
**Hakem:** Cevap, uyarma ve kınama cezalarının 5 yıl, diğer cezaların 10 yıl sonra silinmesi hakkındaki bilgiyi doğru veriyor ancak atamaya yetkili amire başvurularak ifadesi eksik.

> Disiplin cezaları, memurun, cezalarının özlük dosyasından silinmesini isteyebilir. Bu istek, cezalarının uygulanmasından 5 yıl sonra uyarma ve kınama cezalarının uygulanmasından 10 yıl sonra olabilir. Ancak, memurun bu süre içindeki davranışları, bu isteğini haklı kılacak nitelikte görülürse, isteğinin yerine getirilmesine karar verilebilir. Ayrıca, kademe ilerlemesinin durdurulması cezasının özlük dosyasından çıkarılmasında disiplin kurulunun mütalaası alındıktan sonra, yukarıdaki fıkra hükmü uygulanabilir. [K1]

### dm16 (partial, relevance None)

**Soru:** Memurun derece yükselmesi için hangi şartlar aranır?  
**Beklenen:** Üst dereceden boş kadro, derecesinde en az 3 yıl ve 3. kademede 1 yıl bulunma, kadronun gerektirdiği nitelikler.  
**Hakem:** Cevap, bazı şartları doğru veriyor ancak bazıları eksik ya da yanlış.

> Derece yükselmesi için aşağıdaki şartlar aranır:
> 
> 1. Üst derecelerden boş bir kadronun bulunması (A Bendsi, [K1] Madde 68 A a).
> 
> 2. Derecesi içinde en az 3 yıl ve bu derecenin 3 üncü kademesinde 1 yıl bulunması (A Bendsi, [K1] Madde 68 A b).
> 
> 3. Kadronun tahsis edildiği görev için öngörülen nitelikleri elde etmesi (A Bendsi, [K1] Madde 68 A c).
> 
> 4. Sınıfların 1, 2, 3 ve 4 üncü derecelerindeki kadrolarına, derece yükselmesindeki süre kaydı aranmaksızın, atanmasındaki usule göre daha aşağıdaki derecelerden atama yapılabilir (B Bendsi, [K1] Madde 68 B).
> 
> 5. 1. dereceli kadrolardan ek göstergesi 5300 ve daha yukarıda olanlar için en az 12 yıl, 1. ve 2. dereceli kadrolardan ek göstergesi 5300'den az olanlar için en az 10 yıl, 3. ve 4. dereceli kadrolar için en az 8 yıl hizmetinin bulunması ve yükseköğrenim görmüş olması (B Bendsi, [K1] Madde 68 B a, b, c).
> 
> 6. Derece yükselmesi ile ilgili onay mercii atamaya yetkili amirdir (C Bendsi, [K1] Madde 68 C).
> 
> Sağlanan mevzuat metinlerinde bu sorunun cevabı bulunamadı.

### dm17 (partial, relevance None)

**Soru:** Memura konusu suç olan bir emir verilirse ne yapmalıdır?  
**Beklenen:** Konusu suç teşkil eden emir hiçbir suretle yerine getirilmez; yerine getiren sorumluluktan kurtulamaz.  
**Hakem:** Cevap, konusu suç olan bir emir verildiğinde memurun davranışı hakkında bilgi veriyor ancak BEKLENEN CEVAP'taki tam bilgiyi vermiyor.

> Memur, amirinden aldığı emrin, Anayasa, kanun, Cumhurbaşkanlığı kararnamesi ve yönetmelik hükümlerine aykırı görürse, yerine getirmez ve bu aykırılığı o emri verene bildirir. Amir emrinde israr eder ve bu emrini yazılı olarak yenilerse, memur bu emri yapmağa mecburdur. Ancak emrin yerine getirilmesinden doğacak sorumluluk emri verene aittir. [K1]

### dm18 (incorrect, relevance None)

**Soru:** Başka kuruma yer değiştirerek atanan memurun aylığı nerede ödenir?  
**Beklenen:** İşe başladığı tarihi takip eden aybaşından itibaren yeni görev yerinde.  
**Hakem:** Cevap, mevzuatın neticesinde yanlış bir şekilde doğru yerde aylığın ödenmesi konusunda yanlış bilgi veriyor.

> Eski görev yerinde ödenir. (Madde 169) [K1]

### dm22 (partial, relevance None)

**Soru:** Özürsüz olarak işe geç gelen memura hangi disiplin cezası verilir?  
**Beklenen:** Uyarma.  
**Hakem:** Ceza türü doğru ancak cezanın gerektiği durumun tamamı verilmedi.

> Uyarma cezası verilir. (Madde 125 A a) [K1]

### dm23 (partial, relevance None)

**Soru:** Devlete ait araç ve gereçleri özel işinde kullanan memura hangi ceza verilir?  
**Beklenen:** Kınama.  
**Hakem:** Cevap, doğru bir şekilde belirtilen fiilin Madde 125'e göre aylıktan kesme cezasını gerektirdiğini belirtiyor ancak cezayı 'kınama' olarak yanlış veriyor.

> Devlete ait araç ve gereçleri özel işlerinde kullanmak, Madde 125'deki e) halleri tarafından tespit edilir. Bu nedenle memura aylıktan kesme cezası verilecektir. [K2]

### dm24 (partial, relevance None)

**Soru:** İş arkadaşına söz veya hareketle sataşan memura hangi disiplin cezası verilir?  
**Beklenen:** Kınama.  
**Hakem:** Ceza türü doğru belirtilmiş ancak 'sataşma' cezası hakkında mevzuatta açık bir hüküm bulunmamaktadır.

> İş arkadaşına söz veya hareketle sataşan memura "sataşma" fiili ve hali göre "sataşma" cezası verilir. Ancak, BAĞLAM'daki mevzuatta "sataşma" cezası hakkında açık bir hüküm bulunmamaktadır. Bu durumda, mevzuat metinlerinde bu sorunun cevabı bulunamadı. [K1]

### dm25 (partial, relevance None)

**Soru:** Gerçeğe aykırı rapor ve belge düzenleyen memura hangi ceza verilir?  
**Beklenen:** Kademe ilerlemesinin durdurulması.  
**Hakem:** Ceza kınama değil kademe ilerlemesinin durdurulması olarak belirtilmiştir.

> Rapor ve belge düzenlenmesi, memurun görevinde ve davranışlarında kusurlu olduğunun bildirilmesi için kınama cezasına uygun hallerden biridir [K2].
> 
> Cevap: Kınama cezasına [K2].

### dm28 (incorrect, relevance None)

**Soru:** Memurluğa giriş, ilerleme ve görevin sona ermesi 657'de hangi ilkeye dayandırılmıştır?  
**Beklenen:** Liyakat ilkesi.  
**Hakem:** Cevap, liyakat ilkesi yerine işgücü ve yeteneklerin en uygun şekilde kullanılması, işverenin memurlarına en uygun olanı seçme ve işverenin memurlarından en uygun olanı seçme ilkesini belirtiyor.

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

### dm31 (partial, relevance None)

**Soru:** 657'ye göre geçici personel kimdir?  
**Beklenen:** Bir yıldan az süreli veya mevsimlik hizmetlerde sözleşmeyle çalıştırılan ve işçi sayılmayan kimseler.  
**Hakem:** Cevap, geçici personeli belirli bir süreli veya mevsimlik hizmetlerde çalışan kişiler olarak tanımlamaz, ancak belirli grupları kapsadığını belirtir.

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

### dm37 (partial, relevance None)

**Soru:** Yer değiştirme suretiyle atamalar hangi esasa göre yapılır?  
**Beklenen:** Benzer ve yakın illerin gruplandırılmasıyla oluşturulan bölgeler arasında adil ve dengeli bir sistem içinde.  
**Hakem:** Cevap, yer değiştirme suretiyle atamaların esasını kısmen doğru olarak veriyor ancak, cevap benzer ve yakın illerin gruplandırılmasıyla oluşturulan bölgeler arasında adil ve dengeli bir sistem içinde atamaların yapılması konusunu tam olarak belirtmiyor.

> Yer değiştirme suretiyle atamalar, aile birimini muhafaza etmek bakımından kurumlar arasında gerekli koordinasyon sağlanarak memur olan diğer eşin de isteği halinde, atamaya tabi tutulan memurun atandığı yere 74. ve 76. maddelerde belirtilen esaslar çerçevesinde yapılır. [K1]

### dm38 (partial, relevance None)

**Soru:** Memurun yıllık izni kaç gündür?  
**Beklenen:** Hizmeti 1-10 yıl olanlara 20 gün, 10 yıldan fazla olanlara 30 gün; zorunlu hallerde ikişer gün yol izni eklenebilir.  
**Hakem:** Cevap, hizmet süresinin 10 yıldan fazla olması durumunda yıllık iznin 30 gün olduğunu doğru veriyor ancak hizmet süresinin 1-10 yıl arasında olması durumunda yıllık iznin 20 gün olduğunu belirtmiyor.

> Yıllık izin süresi, hizmeti 10 yıldan fazla olan devlet memurlarının için 30 gündür [K1].

### dm41 (partial, relevance None)

**Soru:** Eşi doğum yapan memura kaç gün babalık izni verilir?  
**Beklenen:** İsteği üzerine on gün.  
**Hakem:** Cevap, eşi doğum yapan memura verilen toplam izin süresini belirtiyor ancak sadece babalık izin süresini değil.

> Eşi doğum yapan memura on gün babalık izni verilir. Bu bilgi, BAĞLAM'daki [K2] madde 108B kısma dayanır: "Doğum yapan memura, 104 üncü madde uyarınca verilen doğum sonrası analık izni süresinin veya aynı maddenin (F) fıkrası uyarınca verilen izin süresinin bitiminden; eşi doğum yapan memura ise, doğum tarihinden itibaren istekleri üzerine yirmidört aya kadar aylıksız izin verilir." Ancak, sorunun sadece babalık izni ile ilgilendiği belirtilmediği için, buradan doğrudan babalık izni süresi çıkarılamaz. Ancak, genel olarak eşi doğum yapan memur için verilen süre yirmidört gün olarak belirtilmiştir. Bu süre içinde memur babalık izni için isteklerine göre gün sayısını belirleyebilir. [K2]

### dm46 (partial, relevance None)

**Soru:** Beş yılını dolduran memur aylıksız izin alabilir mi?  
**Beklenen:** Evet, memuriyeti boyunca en fazla iki defada kullanılmak üzere toplam bir yıla kadar.  
**Hakem:** Cevap, beş yıl hizmet süresi koşulunu doğru olarak veriyor ancak 'aylıksız izin alamaz' ifadesi yanlıştır çünkü beş yıl hizmet koşulu sağlandığında aylıksız izin almak mümkün.

> Hayır, beş yılını dolduran memur aylıksız izin alamaz. Maddede belirtilen, memur aylıksız izin alabilmek için beş hizmet yılını tamamlamış olmalıdır ve bu izin en fazla iki defada toplam bir yıla kadar kullanılabilir. Bu durumda memur beş yılını doldurmuş olmasına rağmen, izin süresi aylıksız olarak verilmesi için ek koşullar belirtilmiştir ve soru bağlamında bu koşullar sağlanmamıştır. [K1]

## Desteklenmeyen atıflar

- **kv11** [K1]: Veri işleyen, Veri sorumlusunun verdiği yetkiye dayanarak onun adına kişisel verileri işleyen gerçek veya tüzel kişiyi ifade eder.
- **kv22** [K10]: Veri sorumlusunun ve varsa temsilcisinin kimliği
- **kv22** [K10]: Kişisel verilerin hangi amaçla işleneceği
- **kv22** [K10]: İşlenen kişisel verilerin kimlere ve hangi amaçla aktarılabileceği
- **kv22** [K10]: Kişisel veri toplamanın yöntemi ve hukuki sebebi
- **kv22** [K10]: 11. maddede sayılan diğer haklar
- **kv34** [K2]: Veri sorumlusu, Kurulun taleplerine en kısa sürede ve en geç otuz gün içinde cevap vermelidir.
- **kv44** [K3]: Kişisel verilerin, temel hak ve özgürlüklere uygun şekilde işlenmesini sağlamak
- **kv44** [K3]: Şikâyet üzerine veya ihlal iddiasını öğrenmesi durumunda resen görev alanına giren konularda kişisel verilerin kanunlara uygun olarak işlenip işlenmediğini incelemek ve gerekli geçici önlemleri almak
- **kv44** [K3]: Özel nitelikli kişisel verilerin işlenmesi için aranan yeterli önlemleri belirlemek
- **kv44** [K3]: Veri Sorumluları Sicilinin tutulmasını sağlamak
- **kv44** [K3]: Kurulun görev alanı ile Kurumun işleyişine ilişkin konularda gerekli düzenleyici işlemler yapmak
- **kv44** [K3]: Veri güvenliğine ilişkin yükümlülükleri belirlemek amacıyla düzenleyici işlem yapmak
- **kv44** [K3]: Veri sorumlusunun ve temsilcisinin görev, yetki ve sorumluluklarına ilişkin düzenleyici işlem yapmak
- **kv44** [K3]: Bu Kanunda öngörülen idari yaptırımlara karar vermek
- **kv44** [K3]: Kurumun stratejik planını karara bağlamak, amaç ve hedeflerini, hizmet kalite standartlarını ve performans kriterlerini belirlemek
- **kv44** [K3]: Kurumun stratejik planı ile amaç ve hedeflerine uygun olarak hazırlanan bütçe teklifini görüşmek ve karara bağlamak
- **kv44** [K3]: Kurumun performansı, mali durumu, yıllık faaliyetleri ve ihtiyaç duyulan konular hakkında rapor hazırlamak
- **kv52** [K2]: Sağlık verilerin ışlenmesi, kanunlarda aılk rızasının olması durumunda mümkün.
- **kv52** [K2]: Sağlık verilerin ışlenmesi, belirli kanunların aılk rızasının olması durumunda mümkün.
- **kv52** [K2]: Sağlık verilerin ışlenmesi, belirli kanunların aılk rızasının olması durumunda mümkün.
- **kv52** [K2]: Sağlık verilerin ışlenmesi, belirli kanunların aılk rızasının olması durumunda mümkün.
- **kv52** [K2]: Sağlık verilerin ışlenmesi, belirli kanunların aılk rızasının olması durumunda mümkün.
- **dm06** [K1]: Memurlar tüketim kooperatiflerinde görev alamazlar.
- **dm18** [K1]: Eski görev yerinde ödenir.
- **dm25** [K2]: Rapor ve belge düzenlenmesi, memurun görevinde ve davranışlarında kusurlu olduğunun bildirilmesi için kınama cezasına uygun hallerden biridir.
- **dm26** [K5]: Yok. BAĞLAM'daki mevzuat metninde belirtilen süre, atandığı göreve başlamayan kişi memur olarak istihdam edileme konusunda belirtilmemiştir.
- **dm31** [K1]: 657 sayılı Devlet Memurları Kanunu'nda geçici personel genel olarak belirli bir süre için atanan personelleri kapsar.
- **dm41** [K2]: Eşi doğum yapan memura toplam on gün izin verilir.

## Elle kontrol (human evaluation, 10 karar)

Katmanlı örnek: incorrect, partial ve correct kararlardan sırayla (seed 7); önceki elle kontroldeki sorular hariç (0 soru). Her satırda correctness ve relevance kararına katılıp katılmadığını işaretle: `[x]` katılıyorum, `[ ]` katılmıyorum (doğru etiketi ve nedenini yaz).

- [ ] **dm18** hakem: **incorrect**, relevance **None**, faithfulness 1.00, citation precision 0.00. Soru: Başka kuruma yer değiştirerek atanan memurun aylığı nerede ödenir? / Beklenen: İşe başladığı tarihi takip eden aybaşından itibaren yeni görev yerinde.
  - Cevap: Eski görev yerinde ödenir. (Madde 169) [K1]
  - Hakem gerekçesi: Cevap, mevzuatın neticesinde yanlış bir şekilde doğru yerde aylığın ödenmesi konusunda yanlış bilgi veriyor.
- [ ] **dm22** hakem: **partial**, relevance **None**, faithfulness 1.00, citation precision 1.00. Soru: Özürsüz olarak işe geç gelen memura hangi disiplin cezası verilir? / Beklenen: Uyarma.
  - Cevap: Uyarma cezası verilir. (Madde 125 A a) [K1]
  - Hakem gerekçesi: Ceza türü doğru ancak cezanın gerektiği durumun tamamı verilmedi.
- [ ] **kv07** hakem: **correct**, relevance **None**, faithfulness 1.00, citation precision 1.00. Soru: Özel nitelikli kişisel veriler nelerdir? / Beklenen: Irk, etnik köken, siyasi düşünce, felsefi inanç, din, mezhep, kılık kıyafet, dernek/vakıf/sendika üyeliği, sağlık, cinsel hayat, ceza mahkûmiyeti ve güvenlik tedbirleri ile biyometrik ve genetik veriler.
  - Cevap: İşlenmesi yasaktır olan özel nitelikli kişisel veriler, kişinin ırkı, etnik kökeni, siyasi düşüncesi, felsefi inancı, dini, mezhebi veya diğer inançları, kılık ve kıyafeti, dernek, vakıf ya da sendika üyeliği, sağlığı, cinsel hayatı, ceza mahkûmiyeti ve güvenlik tedbirleriyle ilgili verilerdir [K1].
  - Hakem gerekçesi: Cevap, özel nitelikli kişisel verilerin listesini doğru ve tam olarak veriyor.
- [ ] **kv44** hakem: **incorrect**, relevance **None**, faithfulness 1.00, citation precision 0.00. Soru: Kişisel Verileri Koruma Kurumunun görevleri nelerdir? / Beklenen: Uygulamaları ve gelişmeleri takip etmek, değerlendirme yapmak, uluslararası işbirliği, mevzuat görüşü vermek, sicili tutmak, eğitim ve bilgilendirme gibi görevler.
  - Cevap: Kişisel Verileri Koruma Kurumunun görevleri şunlardır:  a) Kişisel verilerin, temel hak ve özgürlüklere uygun şekilde işlenmesini sağlamak [K3].  b) Şikâyet üzerine veya ihlal iddiasını öğrenmesi durumunda resen görev alanına giren konularda kişisel verilerin kanunlara uygun olarak işlenip işlenmediğini incelemek ve gerekli geçici önlemleri almak [K3].  c) Özel nitelikli kişisel verilerin işlenmesi için aranan yeterli önlemleri belirlemek [K3].  d) Veri Sorumluları Sicilinin tutulmasını sağlamak [K3].  e) Kurulun görev alanı ile Kurumun işleyişine ilişkin konularda gerekli düzenleyici işlemler
  - Hakem gerekçesi: Cevap, Kurumun görevlerini belirtmek yerine Kurulun görevlerini belirtiyor.
- [ ] **kv05** hakem: **partial**, relevance **None**, faithfulness 1.00, citation precision 1.00. Soru: KVKK'da kısmi istisna halleri nelerdir? / Beklenen: Suç işlenmesinin önlenmesi, ilgili kişinin alenileştirdiği veri, denetim/düzenleme görevi ve disiplin soruşturması, ekonomik ve mali çıkarların korunması: aydınlatma, haklar (zarar giderme hariç) ve sicil hükümleri uygulanmaz.
  - Cevap: KVKK'da kısmi istisna halleri, madde 27'de belirtilen geçici 4. maddesinin kapsamına girenlerin görevlerinde geçirilen sürelerin makam tazminatı ile temsil tazminatı ödenmesi gereken süre olarak değerlendirilmesi ve kurumun muvafakati ile geçici olarak görevlendirilen memurlar için belirli hükümlerdir. [K3]
  - Hakem gerekçesi: Cevap KVKK'nın madde 27'ye ve geçici 4. maddenin kapsamına girenlerin tazminatları konusuna odaklanırken, KVKK'da kısmi istisna hallerinin tamamı değil.
- [ ] **kv23** hakem: **correct**, relevance **None**, faithfulness 1.00, citation precision 1.00. Soru: KVKK'ya göre ilgili kişinin hakları nelerdir? / Beklenen: Verinin işlenip işlenmediğini öğrenme, bilgi talep etme, amacı öğrenme, aktarılanları bilme, düzeltme, silme/yok etme, bunların bildirilmesi, otomatik analize itiraz ve zararın giderilmesini talep etme.
  - Cevap: KVKK'ya göre ilgili kişinin hakları şunlardır:  a) Kişisel veri işlenip işlenmediğini öğrenme, b) Kişisel verileri işlenmişse buna ilişkin bilgi talep etme, c) Kişisel verilerin işlenme amacını ve bunların amacına uygun kullanılıp kullanılmadığını öğrenme, ç) Yurt içinde veya yurt dışında kişisel verilerin aktarıldığı üçüncü kişileri bilme, d) Kişisel verilerin eksik veya yanlış işlenmiş olması hâlinde bunların düzeltilmesini isteme, e) 7. maddede öngörülen şartlar çerçevesinde kişisel verilerin silinmesini veya yok edilmesini isteme, f) (d) ve (e) bentleri uyarınca yapılan işlemlerin, kişisel
  - Hakem gerekçesi: Cevap, KVKK'nın 11. maddesinde belirtilen ilgili kişinin haklarını tam olarak ve eksiksiz olarak veriyor.
- [ ] **dm06** hakem: **incorrect**, relevance **None**, faithfulness 1.00, citation precision 0.50. Soru: Memur tüketim kooperatifinin yönetim kurulunda görev alabilir mi? / Beklenen: Evet; üyesi olduğu yapı, kalkınma ve tüketim kooperatiflerinin yönetim ve denetim kurulu üyelikleri yasağın dışındadır.
  - Cevap: Hayır, memur tüketim kooperatifinin yönetim kurulunda görev alamazlar. Bu durum [K1] madde 28'de belirtilmiştir: "Memurlar... tüketim kooperatifleri, kamu kurumu niteliğindeki meslek kuruluşları ve kanunla veya Cumhurbaşkanlığı kararnamesiyle kurulmuş yardım sandıklarının yönetim, denetim ve disiplin kurulları üyelikleri ile özel kanunlarda belirtilen görevler bu yasaklamanın dışındadır." Bu madde, memurların tüketim kooperatiflerindeki görev alamayacağına dair açık bir yasak içerdiği için cevap hayır olarak verilir.
  - Hakem gerekçesi: Cevap, memurların tüketim kooperatiflerinde görev alabileceğini yanlış olarak ifade etmektedir.
- [ ] **kv11** hakem: **partial**, relevance **None**, faithfulness 1.00, citation precision 0.00. Soru: Veri işleyen kimdir? / Beklenen: Veri sorumlusunun verdiği yetkiye dayanarak onun adına kişisel verileri işleyen gerçek veya tüzel kişi.
  - Cevap: Veri işleyen, Veri sorumlusunun verdiği yetkiye dayanarak onun adına kişisel verileri işleyen gerçek veya tüzel kişiyi ifade eder [ı) Veri sorumlusu, [K1]].
  - Hakem gerekçesi: Cevap, veri işleyenin tanımını doğru veriyor ancak veri işleyenin tanımıyla veri sorumlusunun tanımını karıştırmış.
- [ ] **kv06** hakem: **correct**, relevance **None**, faithfulness 1.00, citation precision 1.00. Soru: Kişisel veri nedir? / Beklenen: Kimliği belirli veya belirlenebilir gerçek kişiye ilişkin her türlü bilgi.
  - Cevap: Kişisel veri, kimliği belirli veya belirlenebilir gerçek kişiye ilişkin her türlü bilgiyi ifade eder ([K1], Maddesine göre d).  Sağlanan mevzuat metinlerinde bu sorunun cevabı bulunmuştur.
  - Hakem gerekçesi: Cevap, mevzuat metnindeki bilgiyi doğru ve eksiksiz olarak vermektedir.
- [ ] **dm28** hakem: **incorrect**, relevance **None**, faithfulness 0.00, citation precision –. Soru: Memurluğa giriş, ilerleme ve görevin sona ermesi 657'de hangi ilkeye dayandırılmıştır? / Beklenen: Liyakat ilkesi.
  - Cevap: 657 sayılı Devlet Memurları Kanunu'nda memurluğa giriş, ilerleme ve görevin sona ermesi konularında kullanılan temel ilkeye göre:  1. Memurluğa Giriş: - "İşgücü ve yeteneklerin en uygun şekilde kullanılması" ilkesine dayanmaktadır.  2. İlerleme: - "İşverenin memurlarına en uygun olanı seçme" ilkesine dayanmaktadır.  3. Görevin Sona Ermesi: - "İşverenin memurlarından en uygun olanı seçme" ilkesine dayanmaktadır.  Bu ilkelere dayanarak kanun, memurluğunun organizasyonu, istihdam şekilleri ve memurların görevlerinin ataması konularında karar vermektedir.
  - Hakem gerekçesi: Cevap, liyakat ilkesi yerine işgücü ve yeteneklerin en uygun şekilde kullanılması, işverenin memurlarına en uygun olanı seçme ve işverenin memurlarından en uygun olanı seçme ilkesini belirtiyor.
