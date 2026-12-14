# Hakem raporu: answers_v2

- **Tarih:** 2026-12-13  |  **Hakem:** `qwen2.5:14b-instruct` (prompt `v2`)  |  **Cevap modeli:** `qwen2.5:7b-instruct` (prompt `v2`, `dense`)
- **Soru seti:** 100 soru (hash `7159cb6dd5`)  |  **Süre:** 5287.9 sn  |  **Bağlamı eşleşmeyen:** yok

| Kategori | n | Correct | Partial | Incorrect | Refused | Answer correctness | Answer correctness (answered) | Answer relevance | Off-topic | Faithfulness | Citation precision | Unsupported citations |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| tek_madde | 96 | 40 | 28 | 15 | 13 | 0.56 | 0.65 | 0.97 | 0 | 0.93 | 0.86 | 24 |
| cok_madde | 4 | 0 | 4 | 0 | 0 | 0.50 | 0.50 | 1.00 | 0 | 0.92 | 0.89 | 1 |
| **TOPLAM** | 100 | 40 | 32 | 15 | 13 | 0.56 | 0.64 | 0.97 | 0 | 0.93 | 0.86 | 25 |

| Köken | n | Correct | Partial | Incorrect | Refused | Answer correctness | Answer correctness (answered) | Answer relevance | Off-topic | Faithfulness | Citation precision | Unsupported citations |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| web_kvkk_100_soru | 50 | 22 | 14 | 7 | 7 | 0.58 | 0.67 | 0.96 | 0 | 0.95 | 0.88 | 13 |
| web_kvkk_100_soru_birlesik | 3 | 0 | 3 | 0 | 0 | 0.50 | 0.50 | 1.00 | 0 | 1.00 | 1.00 | 0 |
| web_akdeniz_657_test | 37 | 17 | 12 | 7 | 1 | 0.62 | 0.64 | 0.97 | 0 | 0.94 | 0.82 | 10 |
| web_memurlar_net_izinler | 10 | 1 | 3 | 1 | 5 | 0.25 | 0.50 | 1.00 | 0 | 0.70 | 0.67 | 2 |
| **TOPLAM** | 100 | 40 | 32 | 15 | 13 | 0.56 | 0.64 | 0.97 | 0 | 0.93 | 0.86 | 25 |

### Nasıl okunur

- **Answer correctness:** correct=1, partial=0.5, incorrect ve refused=0; cevaplı soruların ortalaması. **Answered:** yalnızca reddedilmeyenler. v2'de incorrect = ana hüküm yanlış ya da konu dışı.
- **Answer relevance (v2):** relevant=1, partial=0.5, off_topic=0; cevap doğru olmasa da sorulan soruya mı cevap veriyor.
- **Faithfulness:** cevaptaki iddiaların bağlamda karşılığı olan oranı (cevap başına, sonra ortalama).
- **Citation precision:** `[K]` etiketli iddiaların, etiketin gösterdiği madde tarafından gerçekten desteklenen oranı (tüm atıflı iddialar tek havuzda).
- Hakem de bir model; kararları aşağıdaki örnekle elle kontrol edilir.

## Hata nerede: arama mı, üretim mi?

Correct olmayan cevaplar, beklenen madde modelin gördüğü bağlamda (ilk 5 parça) var mıydı diye ayrıldı. Varsa hata üretimde (model doğru maddeyi gördü), yoksa aramada.

| Karar | Arama (madde bağlamda yok) | Üretim (madde bağlamda) |
|---|---|---|
| incorrect | 1 | 14 |
| partial | 2 | 30 |
| refused | 4 | 9 |
| **toplam** | 7 | 53 (0.88) |

## İkinci hakem (Claude Opus 5.5)

Reddedilmeyen 87 cevabın hepsi ikinci bir model tarafından aynı kurallarla (prompt v2'nin tanımları) tek tek okunarak etiketlendi. Hakemle correctness'te **66/87** (0.76), relevance'ta **81/87** uyum. Etiketler: `claude_labels.jsonl`.

Satır: hakem, sütun: ikinci hakem.

| | correct | partial | incorrect |
|---|---|---|---|
| correct | 40 | 0 | 0 |
| partial | 15 | 14 | 3 |
| incorrect | 1 | 2 | 12 |

| Soru | Hakem | İkinci hakem | Relevance (hakem / ikinci) | Not |
|---|---|---|---|---|
| kv05 | incorrect | incorrect | partial / off_topic ❌ | Kısmi istisna (m.28/2) yerine m.27 geçici görev ve tazminatı anlatıyor |
| kv18 | partial | correct ❌ | relevant / relevant | Şartlar m.6 ile uyumlu; "kural olarak yasak" çerçevesi eksik ama ikincil |
| kv24 | partial | correct ❌ | relevant / relevant | Teknik/idari tedbir, denetim ve ihlal bildirimi var |
| kv27 | incorrect | correct ❌ | relevant / relevant |  |
| kv29 | partial | incorrect ❌ | relevant / partial ❌ | Kabul/ret ve yazılı bildirim yerine süreyi anlatıyor |
| kv36 | incorrect | partial ❌ | relevant / relevant | 30 gün doğru; kimin yerine getireceği ve tebliğden başladığı eksik/yanlış |
| kv39 | partial | correct ❌ | relevant / relevant |  |
| kv42 | incorrect | incorrect | partial / relevant ❌ | Kamu kurumlarına para cezası değil disiplin hükümleri uygulanır |
| kv44 | incorrect | partial ❌ | partial / relevant ❌ | Kurum ile Kurulun görevleri karışık |
| kv46 | partial | correct ❌ | relevant / relevant |  |
| kv48 | partial | correct ❌ | relevant / relevant |  |
| kv50 | partial | correct ❌ | relevant / relevant | İki yıl doğru; rızaların bir yıl kuralı eksik, ikincil |
| kv51 | partial | correct ❌ | relevant / relevant |  |
| dm16 | partial | correct ❌ | relevant / relevant |  |
| dm17 | partial | incorrect ❌ | relevant / relevant | Suç teşkil eden emir hiçbir suretle yerine getirilmez; cevap yazılı tekrarda uyulur diyor |
| dm24 | incorrect | incorrect | relevant / partial ❌ | Kınama yerine "sataşma cezası" uyduruyor, sonra ret cümlesi |
| dm25 | incorrect | incorrect | partial / relevant ❌ | Kademe ilerlemesinin durdurulması yerine uyarma |
| dm26 | partial | correct ❌ | relevant / relevant |  |
| dm29 | partial | correct ❌ | relevant / relevant |  |
| dm31 | partial | incorrect ❌ | relevant / relevant | Bir yıldan az süreli/mevsimlik sözleşmeli tanımı yok |
| dm32 | partial | correct ❌ | relevant / relevant |  |
| dm33 | partial | correct ❌ | relevant / relevant |  |
| dm35 | partial | correct ❌ | relevant / relevant |  |
| dm36 | partial | correct ❌ | relevant / relevant |  |
| dm40 | partial | correct ❌ | relevant / relevant |  |

## Incorrect ve partial cevaplar

### kv01 (partial, relevance relevant)

**Soru:** Kişisel Verilerin Korunması Kanunu ne zaman yürürlüğe girdi?  
**Beklenen:** Yayımı tarihinde (7/4/2016); 8, 9, 11, 13-18. maddeler ve bazı hükümler yayımından altı ay sonra.  
**Ana hüküm:** beklenen: Yayımı tarihinde (7/4/2016); 8, 9, 11, 13-18. maddeler ve bazı hükümler yayımından altı ay sonra. / cevap: Kişisel Verilerin Korunması Kanunu, 24 Mart 2016 tarihinde kabul edilip, 7 Nisan 2016 tarihinde resmî gazete sayısının 29677 numarasıyla yayımlandığına göre, bu kanun 7 Nisan 2016 tarihinden yürürlüğe girdi.  
**Hakem:** Cevap yayım tarihini doğru verdi ancak belirli maddelerin altı ay sonra yürürlüğe girmesi gibi ek bilgiyi vermedi.

> Kişisel Verilerin Korunması Kanunu, 24 Mart 2016 tarihinde kabul edilip, 7 Nisan 2016 tarihinde resmî gazete sayısının 29677 numarasıyla yayımlandığına göre, bu kanun 7 Nisan 2016 tarihinden yürürlüğe girdi. [K2]

### kv05 (incorrect, relevance partial)

**Soru:** KVKK'da kısmi istisna halleri nelerdir?  
**Beklenen:** Suç işlenmesinin önlenmesi, ilgili kişinin alenileştirdiği veri, denetim/düzenleme görevi ve disiplin soruşturması, ekonomik ve mali çıkarların korunması: aydınlatma, haklar (zarar giderme hariç) ve sicil hükümleri uygulanmaz.  
**Ana hüküm:** beklenen: Suç işlenmesinin önlenmesi, ilgili kişinin alenileştirdiği veri, denetim/düzenleme görevi ve disiplin soruşturması, ekonomik ve mali çıkarların korunması: aydınlatma, haklar (zarar giderme hariç) ve sicil hükümleri uygulanmaz. / cevap: KVKK'da kısmi istisna halleri, madde 27'de belirtilen bazı özel durumlar içermektedir.  
**Hakem:** Beklenen cevap, KVKK'da belirli istisna durumlarını belirtirken, cevap KVKK'nın madde 27'ye dayalı geçici görev ve tazminat konusunu ele alır.

> KVKK'da kısmi istisna halleri, madde 27'de belirtilen bazı özel durumlar içermektedir. Bu madde, geçici 4. maddesinin kapsamına girenlerin görev sürelerinin tazminat olarak değerlendirilmesi ve bazı özel durumların belirtilmesi konusunda hüküm vermektedir.
> 
> Geçici 4. maddesinin kapsamına girenlerin görev süreleri, makam tazminatı ile temsil tazminatı ödenmesi gereken süre olarak değerlendirilir. Ancak, bazı özel durumlar belirtilmiştir:
> 
> 1. Kurul Başkanı ve üyeliklerine atananların, önceki kurum ve kuruluşları ile ilişiklerinin kesilmesi, kıdem tazminatı veya iş sonu tazminatı ödenmesini gerektirmez. Bu süreler, emeklilik ikramiyesi ödenecek süre olarak değerlendirilir.
> 
> 2. Merkezi yönetim kapsamındaki kamu idarelerinde, sosyal güvenlik kurumlarında, mahalle idarelerinde, döner sermayeli kuruluşlarda, kanunlarla kurulan fonlarda, kamu tüzel kişiliğini haiz kuruluşlarda, sermayesinin yüzde ellisinden fazlası kamuya ait kuruluşlarda, iktisadi devlet teşekkülleri ve kamu iktisadi kuruluşları ile bunlara bağlı ortaklıklar ve müesseselerde görevli memurlar ile diğer kamu görevlileri, kurumların muvafakati ve hâkimlerin ve savcıların muvafakati ile geçici olarak görevlendirilebilirler. Bu görevlendirme, aylık ödenek, zam ve tazminatlar ile diğer mali ve sosyal hak ve yardımlarla kurumlarınca ödenir.
> 
> Bu özel durumlar KVKK'nın genel kurallarının dışında belirli koşullar altında geçici olarak görevlendirme ve görev yapma izni sağlar.

### kv07 (partial, relevance relevant)

**Soru:** Özel nitelikli kişisel veriler nelerdir?  
**Beklenen:** Irk, etnik köken, siyasi düşünce, felsefi inanç, din, mezhep, kılık kıyafet, dernek/vakıf/sendika üyeliği, sağlık, cinsel hayat, ceza mahkûmiyeti ve güvenlik tedbirleri ile biyometrik ve genetik veriler.  
**Ana hüküm:** beklenen: Özel nitelikli kişisel veriler, irk, etnik köken, siyasi düşünce, felsefi inanç, din, mezhep, kılık kıyafet, dernek/vakıf/sendika üyeliği, sağlık, cinsel hayat, ceza mahkûmiyeti ve güvenlik tedbirleri ile biyometrik ve genetik verilerdir. / cevap: Özel nitelikli kişisel veriler, kişinin ırkı, etnik kökeni, siyasi düşüncesi, felsefi inancı, dini, mezhebi veya diğer inançları, kılık ve kıyafeti, dernek, vakıf ya da sendika üyeliği, sağlığı, cinsel hayatı, ceza mahkûmiyeti ve güvenlik tedbirleriyle ilgili verilerdir.  
**Hakem:** Beklenen cevap, biyometrik ve genetik verileri de eklemektedir, ancak cevap bu iki kategoriyi belirtmemiştir.

> İşlenmesi yasaktır olan özel nitelikli kişisel veriler, kişinin ırkı, etnik kökeni, siyasi düşüncesi, felsefi inancı, dini, mezhebi veya diğer inançları, kılık ve kıyafeti, dernek, vakıf ya da sendika üyeliği, sağlığı, cinsel hayatı, ceza mahkûmiyeti ve güvenlik tedbirleriyle ilgili verilerdir [K1].

### kv15 (partial, relevance relevant)

**Soru:** Kişisel verilerin işlenme şartları nelerdir?  
**Beklenen:** Kural olarak açık rıza; kanunda öngörülme, fiili imkânsızlıkta hayati koruma, sözleşme, hukuki yükümlülük, alenileştirme, hakkın tesisi/korunması ve meşru menfaat hallerinde rıza aranmaz.  
**Ana hüküm:** beklenen: Kural olarak açık rıza; kanunda öngörülme, fiili imkânsızlıkta hayati koruma, sözleşme, hukuki yükümlülük, alenileştirme, hakkın tesisi/korunması ve meşru menfaat hallerinde rıza aranmaz. / cevap: Kişisel verilerin işlenme şartları, [K1] ve [K2] maddelerine göre aşağıdaki ilkelere dayanır: 1. Hukuka ve dürüstlük kurallarına uygun olma (Madd. 4 a) [K1]. 2. Doğru ve gerektiğinde güncel olma (Madd. 4 b) [K1]. 3. Belirli, açık ve meşru amaçlar için işlenme (Madd. 4 c) [K1]. 4. İşlendikleri amaçla bağlantılı, sınırlı ve ölçülü olma (Madd. 4 ç) [K1]. 5. İlgili mevzuatta öngörülen veya işlendikleri amaç için gerekli olan süre kadar muhafaza edilme (Madd. 4 d) [K1]. 6. Açık rızası olmaksızın işlenemez (Madd. 5 1) [K2]. 7. Açık rızası aranmaksızın, kanunlarda açıkça öngörülen, fiili imkânsızlık nedeniyle rızasını açıklayamayacak durumda bulunan veya rızasına hukuki geçerlilik tanınmayan kişinin hayat veya beden bütünlüğünün korunması için, sözleşme taraflarına ait verilerin işlenmesi gerekli olması, veri sorumlusunun hukuki yükümlülüğünü yerine getirebilmesi, meşru menfaatleri için veri işlenmesinin zorunlu olması, veri işlenmesinin suç işlenmesi veya soruşturma için gerekli olması, disiplin soruşturma veya kovuşturma için gerekli olması, Devletin ekonomik ve mali çıkarlarının korunması için gerekli olabilir (Madd. 5 2 a, b, c, d, e, f, g, h, i, j, k, l) [K2].  
**Hakem:** Cevap ana hükmü doğru olarak veriyor ancak bazı ek bilgileri ekliyor ve bazıları eksik. Örneğin, 'hukuki yükümlülük' ve 'meşru menfaat' durumları eksik ve 'alenileştirme' durumu eksik.

> Kişisel verilerin işlenme şartları, [K1] ve [K2] maddelerine göre aşağıdaki ilkelere dayanır:
> 
> 1. Hukuka ve dürüstlük kurallarına uygun olma (Madd. 4 a) [K1].
> 2. Doğru ve gerektiğinde güncel olma (Madd. 4 b) [K1].
> 3. Belirli, açık ve meşru amaçlar için işlenme (Madd. 4 c) [K1].
> 4. İşlendikleri amaçla bağlantılı, sınırlı ve ölçülü olma (Madd. 4 ç) [K1].
> 5. İlgili mevzuatta öngörülen veya işlendikleri amaç için gerekli olan süre kadar muhafaza edilme (Madd. 4 d) [K1].
> 6. Açık rızası olmaksızın işlenemez (Madd. 5 1) [K2].
> 7. Açık rızası aranmaksızın, kanunlarda açıkça öngörülen, fiili imkânsızlık nedeniyle rızasını açıklayamayacak durumda bulunan veya rızasına hukuki geçerlilik tanınmayan kişinin hayat veya beden bütünlüğünün korunması için, sözleşmenin taraflarına ait verilerin işlenmesi gerekli olması, veri sorumlusunun hukuki yükümlülüğünü yerine getirebilmesi, meşru menfaatleri için veri işlenmesinin zorunlu olması, veri işlenmesinin suç işlenmesi veya soruşturma için gerekli olması, disiplin soruşturma veya kovuşturma için gerekli olması, Devletin ekonomik ve mali çıkarlarının korunması için gerekli olabilir (Madd. 5 2 a, b, c, d, e, f, g, h, i, j, k, l) [K2].
> 
> Sağlanan mevzuat metinlerine göre bu şartlar ve ilkeleri takip etmek zorundadır.

### kv17 (incorrect, relevance relevant)

**Soru:** Veri sorumlusunun meşru menfaati için veri işlenmesi hangi koşulla mümkündür?  
**Beklenen:** İlgili kişinin temel hak ve özgürlüklerine zarar vermemek kaydıyla veri sorumlusunun meşru menfaati için işleme zorunluysa.  
**Ana hüküm:** beklenen: İlgili kişinin temel hak ve özgürlüklerine zarar vermemek kaydıyla veri sorumlusunun meşru menfaatleri için veri işlenmesinin zorunlu olması. / cevap: Meşru menfaati olan kişinin talebi ve sicile erişim şartlarının sağlanması koşuluyla veri işlenmesinin mümkün olması.  
**Hakem:** Beklenen cevap, veri işlenmesinin ilgili kişinin temel hak ve özgürlüklerine zarar vermemek kaydıyla meşru menfaat için zorunlu olduğunu belirtirken, cevap sadece meşru menfaati olan kişinin talebi ve sicile erişim şartlarının sağlanması koşuluyla veri işlenmesinin mümkün olduğunu belirtir. Bu iki hüküm birbirini tamamlamaz ve beklenen cevapla uyuşmaz.

> Veri sorumlusunun meşru menfaati için veri işlenmesi, [K4] madde 9.6 c) bendine dayanılarak, meşru menfaati olan kişinin talebi ve sicile erişim şartlarının sağlanması koşuluyla mümkündür.

### kv18 (partial, relevance relevant)

**Soru:** Özel nitelikli kişisel veriler hangi şartlarda işlenebilir?  
**Beklenen:** Kural olarak yasak; açık rıza veya kanunda sayılan hallerde (kanunda açıkça öngörülme, hayati koruma, alenileştirme, hakkın tesisi, sağlık hizmetleri, istihdam yükümlülükleri vb.) ve Kurulun belirlediği önlemlerle.  
**Ana hüküm:** beklenen: Özel nitelikli kişisel verilerin işlenmesi yasaktır ancak belirli şartlarda mümkündür. / cevap: Özel nitelikli kişisel verilerin işlenmesi, aşağıdaki şartlarda mümkündür.  
**Hakem:** Beklenen cevap, özel nitelikli kişisel verilerin işlenmesinin yasak olduğunu ve belirli şartlarda mümkün olduğunu belirtirken, cevap sadece şartları belirtir ve yasağın olduğunu belirtmez.

> Özel nitelikli kişisel verilerin işlenmesi, aşağıdaki şartlarda mümkündür [K2]:
> 
> a) İlgili kişinin açık rızasının olması,
> b) Kanunlarda açıkça öngörülmesi,
> c) Fiili imkânsızlık nedeniyle rızasını açıklayamayacak durumda bulunan veya rızasına hukuki geçerlilik tanınmayan kişinin, kendisinin ya da bir başkasının hayatı veya beden bütünlüğünün korunması için zorunlu olması,
> ç) İlgili kişinin alenileştirdiği kişisel verilere ilişkin ve alenileştirme iradesine uygun olması,
> d) Bir hakkın tesisi, kullanılması veya korunması için zorunlu olması,
> e) Sır saklama yükümlülüğü altında bulunan kişiler veya yetkili kurum ve kuruluşlarca, kamu sağlığının korunması, koruyucu hekimlik, tıbbi teşhis, tedavi ve bakım hizmetlerinin yürütülmesi ile sağlık hizmetlerinin planlanması, yönetimi ve finansmanı amacıyla gerekli olması,
> f) İstihdam, iş sağlığı ve güvenliği, sosyal güvenlik, sosyal hizmetler ve sosyal yardım alanlarındaki hukuki yükümlülüklerin yerine getirilmesi için zorunlu olması,
> g) Siyasi, felsefi, dini veya sendikal amaçlarla kurulan vakıf, dernek ve diğer kâr, sosyal hizmetler ve sosyal yardım alanlarındaki hukuki yükümlülüklerin yerine getirilmesi için zorunlu olması,
> g) Siyasi, felsefi, dini veya sendikal amaçlarla kurulan vakıf, dernek ve diğer kâr amacı gütmeyen kuruluş ya da oluşumların, tâbi oldukları mevzuata ve amaçlarına uygun olmak, faaliyet alanlarıyla sınırlı olmak ve üçüncü kişilere açıklanmamak kaydıyla; mevcut veya eski üyelerine ve mensuplarına veyahut bu kuruluş ve oluşumlarla düzenli olarak temasta olan kişilere yönelik olması halinde mümkündür.

### kv21 (partial, relevance relevant)

**Soru:** Kişisel veriler yurt dışına hangi durumlarda aktarılabilir?  
**Beklenen:** İşleme şartı varsa ve aktarılacak ülke hakkında yeterlilik kararı bulunuyorsa; yoksa uygun güvencelerden (sözleşme, bağlayıcı şirket kuralları, taahhütname) biriyle ya da istisnai/arızi hallerde.  
**Ana hüküm:** beklenen: Kişisel veriler yurt dışına aktarılabilir durumlar şunlardır: 1) Yeterlilik kararı bulunması ve 2) Uygun güvencelerin sağlanması. / cevap: Kişisel veriler yurt dışına aktarılabilir durumlar şunlardır: 1) Mevzuat belirtilen şartların varlığı, 2) Yeterlilik kararı verilmesi, 3) Açık rızanın olmaması, 4) Yeterlilik kararı bulunması, 5) Ön tanımlı güvencelerin sağlanması, 6) Ön tanımlı hallerin varlığı.  
**Hakem:** Cevap, ana hükmü doğru olarak kabul eder ancak ek bilgileri ve detayları içerir. Ancak, bazı ek bilgiler (ör. açık rızanın olmaması) sorunun sorduğu ana hükmü zayıflatır.

> Kişisel veriler yurt dışına aktarılabilir durumlar şunlardır:
> 
> 1. **Mevzuat Belirtilen Şartların Varlığı**: 5. ve 6. maddelerde belirtilen şartlardan birinin varlığı (MADDE 9 [K1], MADDE 5 ve MADDE 6 [K1]).
> 
> 2. **Yeterlilik Kararının Verilmesi**: Yeterlilik kararı, Kurul tarafından verilir ve Resmî Gazete’de yayımlanır. Bu kararı, veri sorumluları ve veri işleyenlerin yurt dışına aktarım yapma imkânı sağlar (MADDE 9 [K1], MADDE 1 [K2]).
> 
> 3. **Açık Rızanın Olmaması**: 8. maddede belirtilen şartlardan birinin varlığı hâlinde, açık rızanın olmaması da yurt dışına aktarımı mümkün kılar (MADDE 8 [K2]).
> 
> 4. **Yeterlilik Kararının Bulunması**: Yeterlilik kararı bulunması ve ilgili güvencelerin sağlanması durumunda, yurt dışına aktarım yapılabilmektedir (MADDE 9 [K1]).
> 
> 5. **Ön Tanımlı Güvencelerin Sağlanması**: Standart sözleşmenin varlığı, yeterli korumayı sağlayacak taahhütnamenin varlığı ve Kurul tarafından aktarıma izin verilmesi durumunda yurt dışına aktarım yapılabilmektedir (MADDE 9 [K1]).
> 
> 6. **Ön Tanımlı Hallerin Varlığı**: Altıncı madde 10. fıkrasında belirtilen hallerde, yurt dışına aktarım yapılabilmektedir (MADDE 9 [K1]).
> 
> Sağlanan mevzuat metinlerine göre, bu durumlarda yurt dışına aktarım yapılabilmektedir.

### kv24 (partial, relevance relevant)

**Soru:** Veri sorumlusunun veri güvenliğine ilişkin yükümlülükleri nelerdir?  
**Beklenen:** Hukuka aykırı işlemeyi ve erişimi önlemek, verilerin muhafazasını sağlamak için teknik ve idari tedbirleri almak, denetim yapmak; ihlali en kısa sürede ilgiliye ve Kurula bildirmek.  
**Ana hüküm:** beklenen: Veri sorumlusu hukuka aykırı işlemeyi ve erişimi önlemek, verilerin muhafazasını sağlamak için teknik ve idari tedbirleri almak, denetim yapmak ve ihlali en kısa sürede ilgiliye ve Kurula bildirmek zorundadır. / cevap: Veri sorumlusunun veri güvenliğine ilişkin yükümlülükleri şunlardır: 1. Uygun güvenlik düzeyini temin etmeye yönelik gerekli her türlü teknik ve idari tedbirleri almak [K1]. 2. Kendi kurumunda veya kuruluşunda, Kanun hükümlerinin uygulanmasını sağlamak amacıyla gerekli denetimleri yapmak veya yaptırmak [K1]. 3. Veri sorumluları ile veri işleyen kişilerin, öğrendikleri kişisel verileri Kanun hükümlerine aykırı olarak başkasına açıklayamaz ve işleme amacı dışında kullanamazlarını ve bu yükümlülüklerin görevden ayrılmalarından sonra da devam etmesini sağlamak [K1]. 4. Kanuni olmayan yollarla elde edilen işlenen kişisel verilerin durumunu en kısa sürede ilgilisine ve Kurula bildirmek [K1].  
**Hakem:** Cevap, sorunun ana hükmünü doğru bir şekilde ifade ediyor ancak bazı önemli detaylar eksik. Örneğin, veri sorumlusunun hukuka aykırı işlemeyi ve erişimi önlemek yükümlülüğü eksik.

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

### kv27 (incorrect, relevance relevant)

**Soru:** Veri sorumlusuna yapılan başvuru ücretli midir?  
**Beklenen:** Kural olarak ücretsizdir; işlem ayrıca bir maliyet gerektirirse Kurulun belirlediği tarifedeki ücret alınabilir.  
**Ana hüküm:** beklenen: Kural olarak ücretsizdir; işlem ayrıca bir maliyet gerektirirse Kurulun belirlediği tarifedeki ücret alınabilir. / cevap: Hayır, veri sorumlusuna yapılan başvuru ücretli değildir.  
**Hakem:** Beklenen cevap, veri sorumlusuna yapılan başvurun genel olarak ücretsiz olduğunu ve ancak maliyet gerektiren durumlarda Kurulun belirlediği tarife ile ücret alınabileceğini belirtirken, cevap sadece ücretsiz olduğunu belirtiyor ve ücret alınabilecek durumları göz ardı ediyor.

> Hayır, veri sorumlusuna yapılan başvuru ücretli değildir. [K1] maddesine göre, veri sorumlusu talebinin sonuçlandırılması ücretsizdir, ancak maddede belirtilen durumlar hâlinde ücret alınabilir. Ancak, bu soru kapsamında veri sorumlusuna yapılan başvuru ücretli olmaz. [K1] [K2]

### kv29 (partial, relevance relevant)

**Soru:** Veri sorumlusu ilgili kişinin talebine nasıl cevap verebilir?  
**Beklenen:** Talebi kabul eder veya gerekçesini açıklayarak reddeder ve cevabını yazılı ya da elektronik ortamda bildirir.  
**Ana hüküm:** beklenen: Talebi kabul eder veya gerekçesini açıklayarak reddeder ve cevabını yazılı ya da elektronik ortamda bildirir. / cevap: Veri sorumlusu talebinin niteliğine göre en kısa sürede ve en geç otuz gün içinde ücretsiz olarak sonuçlandırabilir.  
**Hakem:** Beklenen cevap, veri sorumlusunun talebi kabul etme veya reddetme ve cevabı bildirme hakkını belirtirken, cevap sadece talebin sonuçlandırılması süresini ve ücretsiz olması gerektiğini belirtir.

> Veri sorumlusu talebinin niteliğine göre en kısa sürede ve en geç otuz gün içinde ücretsiz olarak sonuçlandırabilir [K1][K2].

### kv30 (partial, relevance relevant)

**Soru:** Kurula şikâyet hangi süre içinde yapılmalıdır?  
**Beklenen:** Veri sorumlusunun cevabını öğrendiği tarihten itibaren otuz gün ve her halde başvuru tarihinden itibaren altmış gün içinde.  
**Ana hüküm:** beklenen: Veri sorumlusunun cevabını öğrendiği tarihten itibaren otuz gün ve her halde başvuru tarihinden itibaren altmış gün içinde. / cevap: Kurula şikâyet, başvuru tarihinden itibaren altmış gün içinde yapılmalıdır [K1].  
**Hakem:** Cevap, başvuru tarihinden itibaren altmış gün içinde şikâyet yapılmasını belirtiyor, ancak veri sorumlusunun cevabını öğrendiği tarihten itibaren otuz gün süre olduğunu belirtmiyor.

> Kurula şikâyet, başvuru tarihinden itibaren altmış gün içinde yapılmalıdır [K1].

### kv35 (partial, relevance relevant)

**Soru:** Kurul şikâyete ne kadar sürede cevap vermek zorundadır?  
**Beklenen:** Şikâyet üzerine inceleme yapar; altmış gün içinde cevap verilmezse talep reddedilmiş sayılır.  
**Ana hüküm:** beklenen: Şikâyet üzerine Kurul, talebi inceleyerek ilgililere bir cevap verir. Şikâyet tarihinden itibaren altmış gün içinde cevap verilmezse talep reddedilmiş sayılır. / cevap: Kurul, şikayet üzerine altmış gün içinde cevap vermelidir [K5].  
**Hakem:** Cevap, Kurul'un şikayet üzerine cevap vermesi konusunda doğru bir süre belirtiyor ancak atıflı maddenin doğru maddenin yerine geçtiği için doğru atıf yapmamıştır.

> Kurul, şikayet üzerine altmış gün içinde cevap vermelidir [K5].

### kv36 (incorrect, relevance relevant)

**Soru:** Kurulun ihlal kararlarını kim, ne kadar sürede yerine getirir?  
**Beklenen:** Veri sorumlusu, kararın tebliğinden itibaren gecikmeksizin ve en geç otuz gün içinde.  
**Ana hüküm:** beklenen: Veri sorumlusu, kararın tebliğinden itibaren gecikmeksizin ve en geç otuz gün içinde. / cevap: Kurulun ihlal kararlarını, ihlalin tespit edildiği tarihten itibaren en geç otuz gün içinde yerine getirilmesi gerekmektedir.  
**Hakem:** Beklenen hükmün, kararın tebliğ tarihinden itibaren yerine getirilmesi gerektiğini belirtirken, cevap ihlalin tespit edildiği tarihten itibaren yerine getirilmesi gerektiğini belirtir. Bu iki süre farklıdır.

> Kurulun ihlal kararlarını, ihlalin tespit edildiği tarihten itibaren en geç otuz gün içinde yerine getirilmesi gerekmektedir. Bu süre, [K5] madde 15 maddesinde belirtilmiştir.

### kv38 (partial, relevance relevant)

**Soru:** Veri Sorumluları Sicili nedir?  
**Beklenen:** Kurulun gözetiminde Başkanlık tarafından kamuya açık tutulan sicil; veri işleyen gerçek ve tüzel kişiler işlemeden önce kaydolmak zorundadır.  
**Ana hüküm:** beklenen: Kurulun gözetiminde Başkanlık tarafından kamuya açık tutulan sicil; veri işleyen gerçek ve tüzel kişiler işlemeden önce kaydolmak zorundadır. / cevap: Veri Sorumluları Sicili, kişisel verileri işleyen gerçek ve tüzel kişilerin, işlenen kişisel verilerin niteliği, sayısı, veri işleme amacının kanunun kaynaklanması durumu gibi kurul tarafından belirlenecek objektif kriterlere göre, kaydolmak zorunlu bir sicil türüdür.  
**Hakem:** Cevap ana hükmü doğru bir şekilde ifade etmektedir, ancak bazı ek bilgileri eklemek yerine sadece ana hükmü vermesi gerekirdi.

> Veri Sorumluları Sicili, kişisel verileri işleyen gerçek ve tüzel kişilerin, işlenen kişisel verilerin niteliği, sayısı, veri işleme amacının kanunun kaynaklanması durumu gibi kurul tarafından belirlenecek objektif kriterlere göre, kaydolmak zorunlu bir sicil türüdür [K1]. Bu sicildeki bilgiler, veri sorumlusu ve varsa temsilcisinin kimlik bilgileri, işlenecek kişisel verilerin amaçları, veri konusu kişi grupları ve kategorileri, verilerin aktarılabileceği alıcılar, yabancı ülkelere aktarılacak veriler, veri güvenliğine ilişkin tedbirler ve verilerin işlendiği süre gibi detaylar yer almaktadır [K1].

### kv39 (partial, relevance relevant)

**Soru:** Veri Sorumluları Siciline başvuruda hangi bilgiler bildirilir?  
**Beklenen:** Veri sorumlusu ve temsilcisinin kimlik ve adresi, işleme amacı, kişi grupları ve veri kategorileri, alıcı grupları, yabancı ülkelere aktarımı öngörülen veriler, güvenlik tedbirleri ve azami muhafaza süresi.  
**Ana hüküm:** beklenen: Veri Sorumluları Siciline başvuruda bildirilecek bilgiler şunlardır: Veri sorumlusu ve temsilcisinin kimlik ve adresi, işleme amacı, kişi grupları ve veri kategorileri, alıcı grupları, yabancı ülkelere aktarımı öngörülen veriler, güvenlik tedbirleri ve azami muhafaza süresi. / cevap: Veri Sorumluları Siciline başvuruda bildirilecek bilgiler şunlardır: Veri sorumlusu ve varsa temsilcisinin kimlik ve adres bilgileri, kişisel verilerin hangi amaçla işleneceği, veri konusu kişi grupları ve grupları ile bu kişilere ait veri kategorileri, kişisel verilerin aktarılabileceği alıcı veya alıcı grupları, yabancı ülkelere aktarımı öngörülen kişisel veriler, kişisel veri güvenliğine ilişkin alınan tedbirler, kişisel verilerin işlendikleri amaç için gerekli olan azami süre.  
**Hakem:** Cevap, beklenen cevaba genel olarak uyuyor ancak bazı detaylar eksik veya yanlış. Örneğin, 'işlemeye amacı' yerine 'kişisel verilerin hangi amaçla işleneceği' ifadesi kullanılmış ve 'azami muhafaza süresi' yerine 'işlendikleri amaç için gerekli olan azami süre' ifadesi kullanılmış.

> Veri Sorumluları Siciline başvuruda bildirilecek bilgiler şunlardır: [K3]
> 
> a) Veri sorumlusu ve varsa temsilcisinin kimlik ve adres bilgileri.
> b) Kişisel verilerin hangi amaçla işleneceği.
> c) Veri konusu kişi grubu ve grupları ile bu kişilere ait veri kategorileri hakkındaki açıklamalar.
> ç) Kişisel verilerin aktarılabileceği alıcı veya alıcı grupları.
> d) Yabancı ülkelere aktarımı öngörülen kişisel veriler.
> e) Kişisel veri güvenliğine ilişkin alınan tedbirler.
> f) Kişisel verilerin işlendikleri amaç için gerekli olan azami süre. [K3]

### kv42 (incorrect, relevance partial)

**Soru:** Kamu kurumları KVKK'yı ihlal ederse ne olur?  
**Beklenen:** İdari para cezası yerine, ihlali yapan kamu görevlileri hakkında disiplin hükümleri uygulanır ve sonuç Kurula bildirilir.  
**Ana hüküm:** beklenen: İhlali yapan kamu görevlileri hakkında disiplin hükümleri uygulanır ve sonuç Kurula bildirilir. / cevap: Kamu kurumları KVKK'yi ihlal ederse, Kurul tarafından idari para cezaları verilebilir.  
**Hakem:** Beklenen hükmün, kamu kurumları KVKK'yi ihlal ettiğinde disiplin hükümlerinin uygulanacağını belirtirken, cevap idari para cezalarının uygulanacağını belirtir. Bu iki hüküm birbirini tamamen dışlar.

> Kamu kurumları KVKK'yi ihlal ederse, Kurul tarafından idari para cezaları verilebilir. Bu cezaların miktarları, KVKK'nın 18. Maddesine göre belirtilmiştir: [K1]
> 
> Sağlanan mevzuat metinlerine göre, ihlal edilen maddelerin türüne göre cezaların miktarları değişebilir. Örneğin, aydınlatma yükümlülüklerini yerine getirmeyenler için 5.000 TL'den 100.000 TL'ye kadar, veri güvenliğine ilişkin yükümlülükleri yerine getirmeyenler için 15.000 TL'den 1.000.000 TL'ye kadar ceza verilebilir. [K1]

### kv44 (incorrect, relevance partial)

**Soru:** Kişisel Verileri Koruma Kurumunun görevleri nelerdir?  
**Beklenen:** Uygulamaları ve gelişmeleri takip etmek, değerlendirme yapmak, uluslararası işbirliği, mevzuat görüşü vermek, sicili tutmak, eğitim ve bilgilendirme gibi görevler.  
**Ana hüküm:** beklenen: Kişisel Verileri Koruma Kurumunun görevleri uygulamaları ve gelişmeleri takip etmek, değerlendirme yapmak, uluslararası işbirliği, mevzuat görüşü vermek, sicili tutmak, eğitim ve bilgilendirme gibi görevler. / cevap: Kişisel Verileri Koruma Kurumunun görevleri şunlardır: a) Kişisel verilerin, temel hak ve özgürlüklere uygun şekilde işlenmesini sağlamak [K3]. b) Şikâyet üzerine veya ihlal iddiasını öğrenmesi durumunda resen görev alanına giren konularda kişisel verilerin kanunlara uygun olarak işlenip işlenmediğini incelemek ve gerekli geçici önlemleri almak [K3]. c) Özel nitelikli kişisel verilerin işlenmesi için aranan yeterli önlemleri belirlemek [K3]. d) Veri Sorumluları Sicilinin tutulmasını sağlamak [K3]. e) Kurulun görev alanı ile Kurumun işleyişine ilişkin konularda gerekli düzenleyici işlemler yapmak [K3]. f) Veri güvenliğine ilişkin yükümlülükleri belirlemek amacıyla düzenleyici işlem yapmak [K3]. g) Veri sorumlusunun ve temsilcisinin görev, yetki ve sorumluluklarına ilişkin düzenleyici işlem yapmak [K3]. h) Bu Kanunda öngörülen idari yaptırımlara karar vermek [K3]. i) Kurumun stratejik planını karara bağlamak, amaç ve hedeflerini, hizmet kalite standartlarını ve performans kriterlerini belirlemek [K3]. j) Kurumun stratejik planı ile amaç ve hedeflerine uygun olarak hazırlanan bütçe teklifini görüşmek ve karara bağlamak [K3]. k) Kurumun performansı, mali durumu, yıllık faaliyetleri ve ihtiyaç duyulan konular hakkında rapor hazırlamak [K3].  
**Hakem:** Beklenen cevap, Kurumun genel görevlerini belirtirken, cevap sadece Kurulun görevlerini belirtir ve Kurumun genel görevlerini tam olarak içermez.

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

### kv46 (partial, relevance relevant)

**Soru:** Kurul üyelerinin görev süresi kaç yıldır?  
**Beklenen:** Dört yıl; süresi biten üye yeniden seçilebilir.  
**Ana hüküm:** beklenen: Dört yıl; süresi biten üye yeniden seçilebilir. / cevap: Dört yıl  
**Hakem:** Cevap, görev süresinin dört yıl olduğunu doğru olarak belirtiyor ancak sürenin bitmesinin ardından üyenin yeniden seçilebilir olup olamayacağına dair bilgi vermiyor.

> Kurul üyelerinin görev süresi dört yıldır [K1].

### kv47 (incorrect, relevance relevant)

**Soru:** Kurul üyeleri nerede yemin eder?  
**Beklenen:** Yargıtay Birinci Başkanlık Kurulu huzurunda.  
**Ana hüküm:** beklenen: Yargıtay Birinci Başkanlık Kurulu huzurunda. / cevap: Kurumların huzurunda.  
**Hakem:** Beklenen cevap, kurul üyelerinin yemin etmesi gereken yerin Yargıtay Birinci Başkanlık Kurulu olduğunu belirtirken, cevap verilen yerin kurumların huzurunda olduğunu belirtir. Bu iki hüküm birbirini tamamen zıttetmektedir.

> Kurul üyeleri, görevlerine başlamadan önce "Asli Devlet Memurluğuna" atandıklarından sonraki en geç bir ay içinde kurumlarınca düzenlenecek merasimle yetkili amirlerin huzurunda yemin ederler. Bu yemin, Kanun tarafından belirtilen içeriği taşır ve yemin edilirken, yemin belgesi imzalanır [K2].

### kv48 (partial, relevance relevant)

**Soru:** Kurul nasıl toplanır ve karar alır?  
**Beklenen:** Toplantı günlerini Başkan belirler; Başkan dahil en az altı üyeyle toplanır ve üye tam sayısının salt çoğunluğuyla karar alır; çekimser oy kullanılamaz.  
**Ana hüküm:** beklenen: Toplantı günlerini Başkan belirler; Başkan dahil en az altı üyeyle toplanır ve üye tam sayısının salt çoğunluğuyla karar alır; çekimser oy kullanılamaz. / cevap:  Başkan dahil en az altı üyeyle toplanır ve üye tam sayısının salt çoğunluğuyla karar alır.  
**Hakem:** Cevap, kurulun toplanma ve karar alma usulünü doğru bir şekilde belirtiyor ancak toplantı günlerinin belirlenmesi konusunda bilgi vermiyor.

> Kurul, başkan dâhil en az altı üye ile toplanır ve üye tam sayısının salt çoğunluğuyla karar alır. [K1]

### kv50 (partial, relevance relevant)

**Soru:** Kanunun yayımından önce işlenmiş kişisel veriler için geçiş süresi var mıdır?  
**Beklenen:** Evet; yayımdan itibaren iki yıl içinde Kanuna uygun hale getirilir, alınmış rızalar bir yıl içinde aksine irade beyan edilmezse hukuka uygun sayılır.  
**Ana hüküm:** beklenen: Kanun yayımından önce işlenmiş kişisel veriler iki yıl içinde Kanuna uygun hale getirilir ve aykırı bulunan veriler derhâl silinir, yok edilir veya anonim hâle getirilir. Ayrıca, hukuka uygun olarak alınmış rızalar bir yıl içinde aksine bir irade beyanında bulunulmaması hâlinde, bu Kanuna uygun kabul edilir. / cevap: Kanun yayımından önce işlenmiş kişisel veriler iki yıl içinde Kanuna uygun hale getirilir ve aykırı bulunan veriler derhâl silinir, yok edilir veya anonim hâle getirilir.  
**Hakem:** Cevap ana hükmü doğru verdi ancak rızaların bir yıl içinde aksine irade beyanında bulunulmaması hâlinde hukuka uygun kabul edileceği kısmı vermedi.

> Evet, geçiş süresi var [K1]-GEÇİCİ MADDE 1-3. Bu madde, Kanunun yayımı tarihinden önce işlenmiş kişisel veriler için iki yıl süre içinde bu Kanun hükümlerine uygun hâle getirilmesi gerektiğini belirtir. Ancak bu süre içinde Kanun hükmüne aykırı olduğu tespit edilen kişisel veriler derhâl silinir, yok edilir veya anonim hâle getirilir.

### kv51 (partial, relevance relevant)

**Soru:** Veri sorumlusu başvuruma cevap vermezse ne kadar beklemeliyim ve Kurula ne zamana kadar şikâyet edebilirim?  
**Beklenen:** Veri sorumlusu en geç otuz günde cevap verir; cevap verilmezse başvuru tarihinden itibaren altmış gün içinde Kurula şikâyet edilebilir.  
**Ana hüküm:** beklenen: Veri sorumlusu en geç otuz günde cevap verir; cevap verilmezse başvuru tarihinden itibaren altmış gün içinde Kurula şikâyet edilebilir. / cevap: Veri sorumlusu başvuruda yer alan talebi, talebin niteliğine göre en kısa sürede ve en geç otuz gün içinde ücretsiz olarak sonuçlandırır; Kurula şikâyet edebilmeniz için otuz ve her hâlde başvuru tarihinden itibaren altmış gün içinde olmalıdır.  
**Hakem:** Cevap, ana hükmü doğru olarak veriyor ancak altmış gün içinde Kurula şikâyet edilebileceğini belirtmekten eksik.

> Veri sorumlusu başvuruda yer alan talebi, talebin niteliğine göre en kısa sürede ve en geç otuz gün içinde ücretsiz olarak sonuçlandırır ([K1], Madde 13/2). Bu süre sonuna kadar beklemelisiniz.
> 
> Kurula şikâyet edebilmeniz için otuz ve her hâlde başvuru tarihinden itibaren altmış gün içinde olmalıdır ([K2], Madde 14/1).

### kv52 (partial, relevance relevant)

**Soru:** Sağlık verisi özel nitelikli veri midir ve hangi şartlarda işlenebilir?  
**Beklenen:** Evet; açık rıza ile ya da kamu sağlığı, koruyucu hekimlik, teşhis ve tedavi gibi amaçlarla sır saklama yükümlülüğü altındaki kişi veya yetkili kurumlarca işlenebilir.  
**Ana hüküm:** beklenen: Evet; açık rıza ile ya da kamu sağlığı, koruyucu hekimlik, teşhis ve tedavi gibi amaçlarla sır saklama yükümlülüğü altındaki kişi veya yetkili kurumlarca işlenebilir. / cevap: Evet, sağlık verisi özel nitelikli kişisel veridir. Bu verilerin işlenmesi, açık rızanın olması, kanunlarda açıkça öngörülmeleri, veya diğer belirtilen şartların biri geçerli olmasında mümkündür.  
**Hakem:** Cevap, sağlık verisinin özel nitelikli veri olduğunu ve işlenme şartlarını doğru bir şekilde belirtiyor, ancak 'kamu sağlığı, koruyucu hekimlik, teşhis ve tedavi gibi amaçlarla sır saklama yükümlülüğü altındaki kişi veya yetkili kurumlarca işlenebilir' şartını eksik.

> Evet, sağlık verisi özel nitelikli kişisel veridir [K1] (Maddeler 6 ve 5). Bu verilerin işlenmesi, açık rızanın olması, kanunlarda açıkça öngörülmeleri, veya diğer belirtilen şartların biri geçerli olmasında mümkündür [K2] (Maddeler 5 ve 6).

### kv53 (partial, relevance relevant)

**Soru:** Hakkımdaki verilerin silinmesini kimden ve nasıl isteyebilirim?  
**Beklenen:** Veri sorumlusuna yazılı olarak veya Kurulun belirlediği yöntemlerle başvurarak; silme talebi 11. maddedeki haklardandır.  
**Ana hüküm:** beklenen: Veri sorumlusuna yazılı olarak veya Kurulun belirlediği yöntemlerle başvurarak; silme talebi 11. maddedeki haklardandır. / cevap: Hayır, hakkınızda verilerin silinmesini istemek için kendiniz veri sorumlusuyla başvurarak yapabilirsiniz. Bu, 6698 KVKK'nın Madde 11'e dayanarak belirtilmiştir [K2].  
**Hakem:** Beklenen cevap, veri silme talebinin yazılı ve belirli yöntemlerle yapılması gerektiğini belirtirken, cevap sadece yazılı başvurunun yapılacağını belirtir ve Kurulun belirlediği yöntemlerle başvurunun yapılabilirliği eksik.

> Hayır, hakkınızda verilerin silinmesini istemek için kendiniz veri sorumlusuyla başvurarak yapabilirsiniz. Bu, 6698 KVKK'nın Madde 11'e dayanarak belirtilmiştir [K2].

### dm05 (partial, relevance relevant)

**Soru:** Memura hastalık nedeniyle en çok ne kadar izin verilebilir?  
**Beklenen:** Uzun süreli tedavi gerektiren hastalıklarda 18 aya, diğer hastalıklarda 12 aya kadar.  
**Ana hüküm:** beklenen: Uzun süreli tedavi gerektiren hastalıklarda 18 aya, diğer hastalıklarda 12 aya kadar. / cevap: Memura, 105 inci maddenin son fıkrası uyarınca verilen iznin bitiminden itibaren, sağlık kurulu raporuyla belgelendirilmesi şartıyla, istekleri üzerine onsekiz aya kadar aylıksız izin verilebilir.  
**Hakem:** Cevap, sorunun sorduğu genel izin süresini doğru veriyor ancak uzun süreli tedavi gerektiren hastalıklarda 18 aya ve diğer hastalıklarda 12 aya ayrıntısını vermiyor.

> Memura hastalık nedeniyle en çok on sekiz aya kadar izin verilebilir. Bu süre, Madde 105'in son fıkralarına dayanır: "Memura, 105 inci maddenin son fıkrası uyarınca verilen iznin bitiminden itibaren, sağlık kurulu raporuyla belgelendirilmesi şartıyla, istekleri üzerine onsekiz aya kadar aylıksız izin verilebilir." [K2]

### dm06 (incorrect, relevance relevant)

**Soru:** Memur tüketim kooperatifinin yönetim kurulunda görev alabilir mi?  
**Beklenen:** Evet; üyesi olduğu yapı, kalkınma ve tüketim kooperatiflerinin yönetim ve denetim kurulu üyelikleri yasağın dışındadır.  
**Ana hüküm:** beklenen: Memur tüketim kooperatifinin yönetim kurulunda görev alabilir. / cevap: Hayır, memur tüketim kooperatifinin yönetim kurulunda görev alamaz.  
**Hakem:** Beklenen cevap memurların tüketim kooperatiflerinde görev alabileceğini belirtirken, cevap memurların bu görevi yapamayacağını belirtir.

> Hayır, memur tüketim kooperatifinin yönetim kurulunda görev alamaz. Bu durum [K1] madde 28'inde belirtilmiştir: "Memurlar, mesleki faaliyette veya serbest meslek icrasında bulunmak üzere ofis, büro, muayenehane ve benzeri yerler açamaz; gerçek kişilere, özel hukuk tüzel kişilerine veya kamu kurumu niteliğindeki meslek kuruluşlarına ait herhangi bir iş yerinde veya vakıf yükseköğretim kurumlarında çalışamaz." Bu yasak, tüketim kooperatifinin yönetim kurulu da dahil olmak üzere herhangi bir mesleki faaliyette veya serbest meslekte bulunmalarını içerir.

### dm14 (partial, relevance relevant)

**Soru:** Disiplin cezaları ne kadar süre sonra özlük dosyasından silinebilir?  
**Beklenen:** Uyarma ve kınama 5 yıl, diğer cezalar (çıkarma hariç) 10 yıl sonra, atamaya yetkili amire başvurarak.  
**Ana hüküm:** beklenen: Uyarma ve kınama 5 yıl, diğer cezalar (çıkarma hariç) 10 yıl sonra, atamaya yetkili amire başvurarak. / cevap: Disiplin cezaları, memurun, cezalarının özlük dosyasından silinmesini isteyebilir. Bu istek, cezalarının uygulanmasından 5 yıl sonra uyarma ve kınama cezalarının uygulanmasından 10 yıl sonra olabilir.  
**Hakem:** Cevap, disiplin cezalarının silinme süresini doğru şekilde belirtiyor ancak bazı detaylar eksik (ör. atamaya yetkili amire başvurulması).

> Disiplin cezaları, memurun, cezalarının özlük dosyasından silinmesini isteyebilir. Bu istek, cezalarının uygulanmasından 5 yıl sonra uyarma ve kınama cezalarının uygulanmasından 10 yıl sonra olabilir. Ancak, memurun bu süre içindeki davranışları, bu isteğini haklı kılacak nitelikte görülürse, isteğinin yerine getirilmesine karar verilebilir. Ayrıca, kademe ilerlemesinin durdurulması cezasının özlük dosyasından çıkarılmasında disiplin kurulunun mütalaası alındıktan sonra, yukarıdaki fıkra hükmü uygulanabilir. [K1]

### dm16 (partial, relevance relevant)

**Soru:** Memurun derece yükselmesi için hangi şartlar aranır?  
**Beklenen:** Üst dereceden boş kadro, derecesinde en az 3 yıl ve 3. kademede 1 yıl bulunma, kadronun gerektirdiği nitelikler.  
**Ana hüküm:** beklenen: Üst derecelerden boş bir kadronun bulunması, derecesi içinde en az 3 yıl ve bu derecenin 3. kademesinde 1 yıl bulunmuş, kadronun tahsis edildiği görev için öngörülen nitelikleri elde etmiş olması. / cevap: Derece yükselmesi için üst derecelerden boş bir kadronun bulunması, derecesi içinde en az 3 yıl ve bu derecenin 3. kademesinde 1 yıl bulunmuş olması ve kadronun tahsis edildiği görev için öngörülen nitelikleri elde etmiş olması.  
**Hakem:** Cevap ana hükümü doğru bir şekilde veriyor ancak ikincil bir parçayı eksik bırakıyor (yani nitelikler konusunda eksik).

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

### dm17 (partial, relevance relevant)

**Soru:** Memura konusu suç olan bir emir verilirse ne yapmalıdır?  
**Beklenen:** Konusu suç teşkil eden emir hiçbir suretle yerine getirilmez; yerine getiren sorumluluktan kurtulamaz.  
**Ana hüküm:** beklenen: Konusu suç teşkil eden emir hiçbir suretle yerine getirilmez; yerine getiren kimse sorumluluktan kurtulamaz. / cevap: Memur, amirinden aldığı emrin, Anayasa, kanun, Cumhurbaşkanlığı kararnamesi ve yönetmelik hükümlerine aykırı görürse, yerine getirmez ve bu aykırılığı o emri verene bildirir.  
**Hakem:** Cevap, sorunun ana kısmını doğru bir şekilde ifade ediyor ancak 'konusu suç teşkil eden emir' kavramını tam olarak ele almıyor.

> Memur, amirinden aldığı emrin, Anayasa, kanun, Cumhurbaşkanlığı kararnamesi ve yönetmelik hükümlerine aykırı görürse, yerine getirmez ve bu aykırılığı o emri verene bildirir. Amir emrinde israr eder ve bu emrini yazılı olarak yenilerse, memur bu emri yapmağa mecburdur. Ancak emrin yerine getirilmesinden doğacak sorumluluk emri verene aittir. [K1]

### dm18 (incorrect, relevance relevant)

**Soru:** Başka kuruma yer değiştirerek atanan memurun aylığı nerede ödenir?  
**Beklenen:** İşe başladığı tarihi takip eden aybaşından itibaren yeni görev yerinde.  
**Ana hüküm:** beklenen: İşe başladığı tarihi takip eden aybaşından itibaren yeni görev yerinde. / cevap: Eski görev yerinde ödenir.  
**Hakem:** Beklenen cevap, memurun yeni görev yerinde aylığının işe başladığı tarihi takip eden aybaşından itibaren ödenmesini belirtirken, cevap memuru eski görev yerinde aylığının ödenmesini belirtmektedir.

> Eski görev yerinde ödenir. (Madde 169) [K1]

### dm19 (partial, relevance relevant)

**Soru:** Memur görevden ayrıldıktan sonra kamu hizmetine ilişkin gizli bilgileri açıklayabilir mi, açıklarsa cezası nedir?  
**Beklenen:** Yetkili bakanın yazılı izni olmadıkça ayrılmış olsa bile açıklayamaz; yasağa aykırılık Devlet memurluğundan çıkarma cezası gerektirir.  
**Ana hüküm:** beklenen: Yetkili bakanın yazılı izni olmadıkça ayrılmış olsa bile açıklayamaz; yasağa aykırılık Devlet memurluğundan çıkarma cezası gerektirir. / cevap: Hayır, memur görevden ayrıldıktan sonra kamu hizmetine ilişkin gizli bilgileri açıklayamaz. Bu durumda, Madde 125 (Madde 125) [K4] hükümlerine göre, yetki almadan gizli bilgileri açıklamak disiplin cezasına mal olur. Bu ceza, aylıktan kesme cezası olarak belirlenir.  
**Hakem:** Cevap, ana hükmü doğru olarak veriyor ancak cezayı tam olarak belirtmedi. Beklenen cevap 'Devlet memurluğundan çıkarma cezası gerektirir' olarak belirtirken cevap 'aylıktan kesme cezası' olarak belirtiyor.

> Hayır, memur görevden ayrıldıktan sonra kamu hizmetine ilişkin gizli bilgileri açıklayamaz. Bu durumda, Madde 125 (Madde 125) [K4] hükümlerine göre, yetki almadan gizli bilgileri açıklamak disiplin cezasına mal olur. Bu ceza, aylıktan kesme cezası olarak belirlenir.

### dm23 (incorrect, relevance relevant)

**Soru:** Devlete ait araç ve gereçleri özel işinde kullanan memura hangi ceza verilir?  
**Beklenen:** Kınama.  
**Ana hüküm:** beklenen: Kınama. / cevap: Devlete ait araç ve gereçleri özel işlerinde kullanmak, Madde 125 maddesine göre 'e' hallerde belirtilen disiplin cezasına mal olur. Bu hallerde memurun brüt aylık maaşının 1/4'u ile 1/2'si kesilebilir ve tekerrüründe görevden ayrılabilir.  
**Hakem:** Beklenen cevap 'kınama' cezasını verirken, cevap 'aylıktan kesme' cezasını belirtiyor.

> Devlete ait araç ve gereçleri özel işlerinde kullanmak, Madde 125 maddesine göre "e" hallerde belirtilen disiplin cezasına mal olur. Bu hallerde memurun brüt aylık maaşının 1/4'u ile 1/2'si kesilebilir ve tekerrüründe görevden ayrılabilir. [K2]

### dm24 (incorrect, relevance relevant)

**Soru:** İş arkadaşına söz veya hareketle sataşan memura hangi disiplin cezası verilir?  
**Beklenen:** Kınama.  
**Ana hüküm:** beklenen: Kınama. / cevap: Kesin bir ceza belirtilmedi, ancak 'sataşma' fiili ve hali hakkında genel bir uyarı yapıldı.  
**Hakem:** Cevap, sorunun sorduğu disiplin cezasını belirtmedi ve 'sataşma' fiili ve hali hakkında genel bir uyarı yapıldığını belirtti. Ancak, mevzuatta iş arkadaşına söz veya hareketle sataşan memura kınama cezası verilmesi belirtilmiştir.

> İş arkadaşına söz veya hareketle sataşan memura "sataşma" fiili ve hali göre "sataşma" cezası verilir. Ancak, BAĞLAM'daki mevzuatta "sataşma" cezası hakkında açık bir hüküm bulunmamaktadır. Bu durumda, mevzuat metinlerinde bu sorunun cevabı bulunamadı. [K1]

### dm25 (incorrect, relevance partial)

**Soru:** Gerçeğe aykırı rapor ve belge düzenleyen memura hangi ceza verilir?  
**Beklenen:** Kademe ilerlemesinin durdurulması.  
**Ana hüküm:** beklenen: Kademe ilerlemesinin durdurulması. / cevap: Uyarma cezası verilir.  
**Hakem:** Beklenen ceza 'kademe ilerlemesinin durdurulması' olmasına rağmen cevap 'uyarma cezası' verilmiştir.

> Uyarma cezası verilir. (Madde 125 A-a) [K1]

### dm26 (partial, relevance relevant)

**Soru:** Atandığı göreve süresinde başlamayan kişi kaç yıl memur olarak istihdam edilemez?  
**Beklenen:** Ataması iptal edilir ve 1 yıl süreyle Devlet memuru olarak istihdam edilemez.  
**Ana hüküm:** beklenen: Ataması iptal edilir ve 1 yıl süreyle Devlet memuru olarak istihdam edilemez. / cevap: Atandığı göreve 62. maddede belirtilen süre içinde başlamayan kişi 1 yıl süreyle memur olarak istihdam edilemez.  
**Hakem:** Cevap, ana hükmü doğru şekilde ifade etti ancak 'ataması iptal edilir' kısmını eklemeyi unuttu.

> Evet, belirtilen koşullara göre atandığı göreve 62. maddede belirtilen süre içinde başlamayan kişi 1 yıl süreyle memur olarak istihdam edilemez [K2].

### dm28 (incorrect, relevance relevant)

**Soru:** Memurluğa giriş, ilerleme ve görevin sona ermesi 657'de hangi ilkeye dayandırılmıştır?  
**Beklenen:** Liyakat ilkesi.  
**Ana hüküm:** beklenen: Liyakat ilkesi. / cevap: Memurluğa giriş, ilerleme ve görevin sona ermesi konularında kullanılan temel ilkeye göre 'işgücü ve yeteneklerin en uygun şekilde kullanılması', 'işverenin memurlarına en uygun olanı seçme' ve 'işverenin memurlarından en uygun olanı seçme' ilkelere dayanmaktadır.  
**Hakem:** BEKLENEN CEVAP 'liyakat ilkesi' olarak belirtilirken, CEVAP 'işgücü ve yeteneklerin en uygun şekilde kullanılması', 'işverenin memurlarına en uygun olanı seçme' ve 'işverenin memurlarından en uygun olanı seçme' ilkelere dayandığını belirtmektedir. Bu, sorunun doğru cevabını vermemektedir.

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

### dm29 (partial, relevance relevant)

**Soru:** Memurlara hangi görevler ikinci görev olarak verilebilir?  
**Beklenen:** Özel kanunlarla öngörülen sürekli hizmetler ile tabiplik, diş tabipliği, eczacılık, avukatlık gibi mesleki görevler; tabiplere sağlık müdürlüğü, öğretmenlere okul müdürlüğü gibi görevler.  
**Ana hüküm:** beklenen: Memurlara, özel kanunlarla öngörülen sürekli hizmetler ve tabiplik, diş tabipliği, eczacılık, avukatlık gibi mesleki görevler; tabiplere sağlık müdürlüğü, öğretmenlere okul müdürlüğü gibi görevler ikinci görev olarak verilebilir. / cevap: Memurlara, esas görevlerinin yanında tabiplik, diş tabiplik, eczacılık, avukatlık gibi mesleki görevler ve okul müdür gibi görevler ikinci görev olarak verilebilir.  
**Hakem:** Cevap, genel olarak doğru ancak bazı eksiklikler ve yanlışlıklar var. Örneğin, cevap 'avukatlık' görevlerini belirtiyor ancak 'sürekli hizmetler' konusunda eksik. Ayrıca, 'tabiplik' ve 'diş tabiplik' gibi görevleri belirtiyor ancak 'eczacılık' görevini belirtmiyor.

> Memurlara, esas görevlerinin yanında aşağıdaki görevler ikinci görev olarak verilebilir:
> 
> 1. Tabiplere: il ve ilçe sağlık müdürlüğü, il sağlık müdür yardımcılığı, halk sağlığı müdürlüğü, halk sağlığı müdür yardımcılığı, sağlık grup başkanlığı, baştabiplik, baştabip yardımcılığı ile il sağlık ve halk sağlığı müdürlüklerinde ilgili mevzuatı uyarınca tabipler tarafından yürütülmesi öngörülen şube müdürlükleri [K2].
> 
> 2. Diş hekimlerine ve veterinerlere: meslekleri ile ilgili baştabiplik [K2].
> 
> 3. Öğretmenlere: okul ve enstitü müdürlüğü, başyardımcılığı ve yardımcılığı görevleri [K2].
> 
> Bu görevler, esas görevlerinin yanında ve hizmet olanakları elverişli bulunması ve atamaya yetkili amir tarafından uygun görülmesi koşullarına uygun olarak verilebilir [K2].

### dm31 (partial, relevance relevant)

**Soru:** 657'ye göre geçici personel kimdir?  
**Beklenen:** Bir yıldan az süreli veya mevsimlik hizmetlerde sözleşmeyle çalıştırılan ve işçi sayılmayan kimseler.  
**Ana hüküm:** beklenen: Geçici personel, bir yıldan az süreli veya mevsimlik hizmetlerde sözleşmeyle çalıştırılan ve işçi sayılmayan kimseler. / cevap: 657 sayılı Devlet Memurları Kanunu'nda geçici personel terimi genel anlamda belirli süreler için atanan personelleri kapsar.  
**Hakem:** Cevap, geçici personeli tanımlamak için genel bir ifade kullanıyor ancak belirli süre ve mevsimlik hizmet gibi detayları vermiyor.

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

### dm32 (partial, relevance relevant)

**Soru:** Devlet memurluğu hangi hallerde sona erer?  
**Beklenen:** Memurluktan çıkarılma, memurluk şartlarının kaybı, çekilme, emeklilik ve ölüm.  
**Ana hüküm:** beklenen: Memurluktan çıkarılma, memurluk şartlarının kaybı, çekilme, emeklilik ve ölüm. / cevap: a) Bu kanun hükümlerine göre memurluktan çıkarılması; b) Memurluğa alınma şartlarından herhangi birini taşımadığının sonradan anlaşılması veya memurlukları sırasında bu şartlardan herhangi birini kaybetmesi; c) Memurluktan çekilmesi; ç) İstek, yaş haddi, malûllük (…) sebeplerinden biri ile emekliye ayrılması; d) Ölümü.  
**Hakem:** Beklenen cevap, memurluğun sona erme hallerini tam olarak belirtirken, cevap bu halleri eksik olarak verir ve 'emeklilik' kelimesini 'malûllük' ile değiştirir.

> Devlet memurluğunun sona erme halleri şunlardır: 
> 
> a) Bu kanun hükümlerine göre memurluktan çıkarılması; 
> b) Memurluğa alınma şartlarından herhangi birini taşımadığının sonradan anlaşılması veya memurlukları sırasında bu şartlardan herhangi birini kaybetmesi; 
> c) Memurluktan çekilmesi; 
> ç) İstek, yaş haddi, malûllük (…) sebeplerinden biri ile emekliye ayrılması; 
> d) Ölümü. [K2]

### dm33 (partial, relevance relevant)

**Soru:** Radyoaktif ışınla çalışan memura ek izin verilir mi?  
**Beklenen:** Her yıl yıllık iznine ilaveten bir aylık sağlık izni verilir.  
**Ana hüküm:** beklenen: Her yıl yıllık iznine ilaveten bir aylık sağlık izni verilir. / cevap: Evet, radyoaktif ışınla çalışan memura ek aylık sağlık izni verilir.  
**Hakem:** Cevap, sorunun sorduğu ana hükmü doğru olarak veriyor ancak ek aylık sağlık izinin ne olduğu detayları eksik.

> Evet, radyoaktif ışınla çalışan memura ek aylık sağlık izni verilir. [K1]

### dm35 (partial, relevance relevant)

**Soru:** Devlet memurları siyasi partiye üye olabilir mi?  
**Beklenen:** Hayır, siyasi partiye üye olamazlar ve siyasi-ideolojik beyanda bulunamazlar.  
**Ana hüküm:** beklenen: Hayır, siyasi partiye üye olamazlar ve siyasi-ideolojik beyanda bulunamazlar. / cevap: Hayır, devlet memurları siyasi partiye üye olamazlar [K1].  
**Hakem:** Cevap, sorunun ana kısmını doğru olarak yanıtladı ancak 'siyasi-ideolojik beyanda bulunamazlar' kısmını vermedi.

> Hayır, devlet memurları siyasi partiye üye olamazlar [K1].

### dm36 (partial, relevance relevant)

**Soru:** 657'de memurların hizmet sınıflarından ilki hangisidir ve kimleri kapsar?  
**Beklenen:** Genel İdare Hizmetleri sınıfı: yönetim, icra, büro ve diğer sınıflara girmeyen hizmetleri gören memurlar.  
**Ana hüküm:** beklenen: Genel İdare Hizmetleri sınıfı: yönetim, icra, büro ve diğer sınıflara girmeyen hizmetleri gören memurlar. / cevap: İlk hizmet sınıfı 'I - GENEL İDARE HİZMETLERİ SINIFI'dır. Bu sınıf, yöneticilik, yürütme, bürokrasi ve diğer sınıflara girmeyen hizmetleri gören memurları kapsar.  
**Hakem:** Cevap, ilk hizmet sınıfını doğru olarak belirledi ancak 'diğer sınıflara girmeyen hizmetleri' ifadesini tam olarak vermedi.

> İlk hizmet sınıfı "I - GENEL İDARE HİZMETLERİ SINIFI"'dir (Madde 36 [K1]).
> 
> Bu sınıf, yöneticilik, yürütme, bürokrasi ve benzeri hizmetleri gören ve diğer sınıflara girmeyen memurları kapsar (Madde 36 I [K1]).

### dm37 (incorrect, relevance partial)

**Soru:** Yer değiştirme suretiyle atamalar hangi esasa göre yapılır?  
**Beklenen:** Benzer ve yakın illerin gruplandırılmasıyla oluşturulan bölgeler arasında adil ve dengeli bir sistem içinde.  
**Ana hüküm:** beklenen: Yer değiştirme suretiyle atamalar, hizmetlerin gereklerine, özelliklerine, ekonomik, sosyal, kültürel ve ulaşım şartları yönünden benzer ve yakın illerin gruplandırılmasıyla oluşturulan bölgeler arasında adil ve dengeli bir sistem içinde yapılır. / cevap: Yer değiştirme suretiyle atamalar, aile birimini muhafaza etmek bakımından kurumlar arasında gerekli koordinasyon sağlanarak memur olan diğer eşin de isteği halinde yapılır.  
**Hakem:** Cevap, yer değiştirme atamalarının nasıl yapılacağını doğru bir şekilde açıklamadı ve aile birimini muhafaza etmek bakımından koordinasyon sağlama konusunu yanlış bir şekilde vurguladı.

> Yer değiştirme suretiyle atamalar, aile birimini muhafaza etmek bakımından kurumlar arasında gerekli koordinasyon sağlanarak memur olan diğer eşin de isteği halinde yapılır. Bu atamalar, atamaya tabi tutulan memurun atandığı yere 74 ve 76. maddelerde belirtilen esaslar çerçevesinde yapılır. Ayrıca, ilgilinin de talebi halinde, atandığı yerde eşinin atanmayacağı teşkilatın bulunmaması veya niteliğine uygun münhal bir görev bulunmaması durumunda, bu personele eşinin görev süresi ile sınırlı olmak üzere izin verilebilir. [K1]

### dm38 (partial, relevance relevant)

**Soru:** Memurun yıllık izni kaç gündür?  
**Beklenen:** Hizmeti 1-10 yıl olanlara 20 gün, 10 yıldan fazla olanlara 30 gün; zorunlu hallerde ikişer gün yol izni eklenebilir.  
**Ana hüküm:** beklenen: Hizmeti 1-10 yıl olanlara 20 gün, 10 yıldan fazla olanlara 30 gün; zorunlu hallerde ikişer gün yol izni eklenebilir. / cevap: Hizmeti 10 yıldan fazla olan devlet memurlarının için 30 gündür.  
**Hakem:** Cevap, hizmet süresine göre yıllık izin süresini doğru şekilde belirtiyor ancak sorgulanan tüm ayrıntıları (yani 1-10 yıl hizmet süresi için 20 gün ve zorunlu hallerde ek izin) içermiyor.

> Yıllık izin süresi, hizmeti 10 yıldan fazla olan devlet memurlarının için 30 gündür [K1].

### dm40 (partial, relevance relevant)

**Soru:** Kadın memura ne kadar analık izni verilir?  
**Beklenen:** Doğumdan önce sekiz, sonra on altı hafta olmak üzere toplam yirmi dört hafta; çoğul gebelikte doğum öncesine iki hafta eklenir.  
**Ana hüküm:** beklenen: Doğumdan önce sekiz, sonra on altı hafta olmak üzere toplam yirmi dört hafta; çoğul gebelikte doğum öncesine iki hafta eklenir. / cevap: Doğumdan önce sekiz, doğumdan sonra onaltı hafta olmak üzere toplam yirmidört hafta süreyle analık izni verilir.  
**Hakem:** Cevap, ana hükmü doğru bir şekilde verdi ancak çoğul gebelik durumunu ve doğum öncesine eklenen iki haftayı belirtmedi.

> Kadın memura doğumdan önce sekiz, doğumdan sonra onaltı hafta olmak üzere toplam yirmidört hafta süreyle analık izni verilir. [K1]

### dm41 (partial, relevance relevant)

**Soru:** Eşi doğum yapan memura kaç gün babalık izni verilir?  
**Beklenen:** İsteği üzerine on gün.  
**Ana hüküm:** beklenen: İsteği üzerine on gün / cevap: Eşi doğum yapan memura on gün babalık izni verilir.  
**Hakem:** Cevap, genel olarak eşi doğum yapan memur için verilen süre olan yirmidört günü belirtiyor, ancak sorunun sadece babalık izni süresiyle ilgilendiğini göstermiyor. Ancak, cevap genel olarak doğru bir bilgiyi veriyor.

> Eşi doğum yapan memura on gün babalık izni verilir. Bu bilgi, BAĞLAM'daki [K2] madde 108B kısma dayanır: "Doğum yapan memura, 104 üncü madde uyarınca verilen doğum sonrası analık izni süresinin veya aynı maddenin (F) fıkrası uyarınca verilen izin süresinin bitiminden; eşi doğum yapan memura ise, doğum tarihinden itibaren istekleri üzerine yirmidört aya kadar aylıksız izin verilir." Ancak, sorunun sadece babalık izni ile ilgilendiği belirtilmediği için, buradan doğrudan babalık izni süresi çıkarılamaz. Ancak, genel olarak eşi doğum yapan memur için verilen süre yirmidört gün olarak belirtilmiştir. Bu süre içinde memur babalık izni için isteklerine göre gün sayısını belirleyebilir. [K2]

### dm46 (incorrect, relevance relevant)

**Soru:** Beş yılını dolduran memur aylıksız izin alabilir mi?  
**Beklenen:** Evet, memuriyeti boyunca en fazla iki defada kullanılmak üzere toplam bir yıla kadar.  
**Ana hüküm:** beklenen: Evet, memuriyeti boyunca en fazla iki defada kullanılmak üzere toplam bir yıla kadar. / cevap: Hayır, beş yılını dolduran memur aylıksız izin alamaz.  
**Hakem:** Cevap, sorunun sorduğu ana hükmü yanlış olarak verdi. Beklenen cevap, beş yılını dolduran memurların aylıksız izin alabilecekleri süre ve koşulları doğru bir şekilde belirtirken, cevap bu hükmü tamamen yanlış olarak verdi.

> Hayır, beş yılını dolduran memur aylıksız izin alamaz. Maddede belirtilen, memur aylıksız izin alabilmek için beş hizmet yılını tamamlamış olmalıdır ve bu izin en fazla iki defada toplam bir yıla kadar kullanılabilir. Bu durumda memur beş yılını doldurmuş olmasına rağmen, izin süresi aylıksız olarak verilmesi için ek koşullar belirtilmiştir ve soru bağlamında bu koşullar sağlanmamıştır. [K1]

## Desteklenmeyen atıflar

- **kv21** [K2]: Açık rızanın olmaması durumunda yurt dışına aktarım yapılabilmektedir.
- **kv22** [K10]: Veri sorumlusunun ve varsa temsilcisinin kimliği.
- **kv22** [K10]: Kişisel verilerin hangi amaçla işleneceği.
- **kv22** [K10]: İşlenen kişisel verilerin kimlere ve hangi amaçla aktarılabileceği.
- **kv22** [K10]: Kişisel veri toplamanın yöntemi ve hukuki sebebi.
- **kv22** [K10]: 11. maddede sayılan diğer haklar.
- **kv27** [K1]: Ancak maliyet gerektiren durumlarda ücret alınabilir.
- **kv35** [K5]: Kurul, şikayet üzerine altmış gün içinde cevap vermelidir.
- **kv36** [K5]: Kurulun ihlal kararlarını, ihlalin tespit edildiği tarihten itibaren en geç otuz gün içinde yerine getirilmesi gerekmektedir.
- **kv42** [K1]: Kamu kurumları KVKK'yi ihlal ederse, Kurul tarafından idari para cezaları verilebilir.
- **kv42** [K1]: İhlal edilen maddelerin türüne göre cezaların miktarları değişebilir.
- **kv47** [K2]: Kurul üyeleri, görevlerine başlamadan önce "Asli Devlet Memurluğuna" atandıklarından sonraki en geç bir ay içinde kurumlarınca düzenlenecek merasimle yetkili amirlerin huzurunda yemin ederler.
- **kv48** [K1]: Toplanma ve karar alma usulü Kurulun toplantı günlerini ve gündemini Başkan belirler.
- **dm05** [K1]: Uzun süreli tedavi gerektiren hastalıklarda 18 aya, diğer hastalıklarda 12 aya kadar izin verilebilir.
- **dm06** [K1]: Memurlar tüketim kooperatiflerinde görev alamaz.
- **dm18** [K1]: Eski görev yerinde ödenir.
- **dm19** [K4]: Bu ceza, aylıktan kesme cezası olarak belirlenir.
- **dm24** [K1]: İş arkadaşına söz veya hareketle sataşan memura 'sataşma' fiili ve hali göre 'sataşma' cezası verilir.
- **dm24** [K1]: BAĞLAM'daki mevzuatta 'sataşma' cezası hakkında açık bir hüküm bulunmamaktadır.
- **dm25** [K1]: Uyarma cezası verilir.
- **dm37** [K1]: Yer değiştirme suretiyle atamalar, aile birimini muhafaza etmek bakımından kurumlar arasında gerekli koordinasyon sağlanarak memur olan diğer eşin de isteği halinde yapılır.
- **dm37** [K1]: Bu atamalar, atamaya tabi tutulan memurun atandığı yere 74 ve 76. maddelerde belirtilen esaslar çerçevesinde yapılır.
- **dm37** [K1]: İlgilinin de talebi halinde, atandığı yerde eşinin atanacağı teşkilatın bulunmaması veya niteliğine uygun münhal bir görev bulunmaması durumunda, bu personele eşinin görev süresi ile sınırlı olmak üzere izin verilebilir.
- **dm41** [K2]: Eşi doğum yapan memura on gün babalık izni verilir.
- **dm46** [K1]: Beş yılını dolduran memur aylıksız izin alamaz.

## Elle kontrol (human evaluation, 10 karar)

Katmanlı örnek: incorrect, partial ve correct kararlardan sırayla (seed 7); önceki elle kontroldeki sorular hariç (0 soru). Her satırda correctness ve relevance kararına katılıp katılmadığını işaretle: `[x]` katılıyorum, `[ ]` katılmıyorum (doğru etiketi ve nedenini yaz).

- [ ] **kv44** hakem: **incorrect**, relevance **partial**, faithfulness 1.00, citation precision 1.00. Soru: Kişisel Verileri Koruma Kurumunun görevleri nelerdir? / Beklenen: Uygulamaları ve gelişmeleri takip etmek, değerlendirme yapmak, uluslararası işbirliği, mevzuat görüşü vermek, sicili tutmak, eğitim ve bilgilendirme gibi görevler.
  - Ana hüküm: beklenen: Kişisel Verileri Koruma Kurumunun görevleri uygulamaları ve gelişmeleri takip etmek, değerlendirme yapmak, uluslararası işbirliği, mevzuat görüşü vermek, sicili tutmak, eğitim ve bilgilendirme gibi görevler. / cevap: Kişisel Verileri Koruma Kurumunun görevleri şunlardır: a) Kişisel verilerin, temel hak ve özgürlüklere uygun şekilde işlenmesini sağlamak [K3]. b) Şikâyet üzerine veya ihlal iddiasını öğrenmesi durumunda resen görev alanına giren konularda kişisel verilerin kanunlara uygun olarak işlenip işlenmediğini incelemek ve gerekli geçici önlemleri almak [K3]. c) Özel nitelikli kişisel verilerin işlenmesi için aranan yeterli önlemleri belirlemek [K3]. d) Veri Sorumluları Sicilinin tutulmasını sağlamak [K3]. e) Kurulun görev alanı ile Kurumun işleyişine ilişkin konularda gerekli düzenleyici işlemler yapmak [K3]. f) Veri güvenliğine ilişkin yükümlülükleri belirlemek amacıyla düzenleyici işlem yapmak [K3]. g) Veri sorumlusunun ve temsilcisinin görev, yetki ve sorumluluklarına ilişkin düzenleyici işlem yapmak [K3]. h) Bu Kanunda öngörülen idari yaptırımlara karar vermek [K3]. i) Kurumun stratejik planını karara bağlamak, amaç ve hedeflerini, hizmet kalite standartlarını ve performans kriterlerini belirlemek [K3]. j) Kurumun stratejik planı ile amaç ve hedeflerine uygun olarak hazırlanan bütçe teklifini görüşmek ve karara bağlamak [K3]. k) Kurumun performansı, mali durumu, yıllık faaliyetleri ve ihtiyaç duyulan konular hakkında rapor hazırlamak [K3].
  - Cevap: Kişisel Verileri Koruma Kurumunun görevleri şunlardır:  a) Kişisel verilerin, temel hak ve özgürlüklere uygun şekilde işlenmesini sağlamak [K3].  b) Şikâyet üzerine veya ihlal iddiasını öğrenmesi durumunda resen görev alanına giren konularda kişisel verilerin kanunlara uygun olarak işlenip işlenmediğini incelemek ve gerekli geçici önlemleri almak [K3].  c) Özel nitelikli kişisel verilerin işlenmesi için aranan yeterli önlemleri belirlemek [K3].  d) Veri Sorumluları Sicilinin tutulmasını sağlamak [K3].  e) Kurulun görev alanı ile Kurumun işleyişine ilişkin konularda gerekli düzenleyici işlemler
  - Hakem gerekçesi: Beklenen cevap, Kurumun genel görevlerini belirtirken, cevap sadece Kurulun görevlerini belirtir ve Kurumun genel görevlerini tam olarak içermez.
- [ ] **dm35** hakem: **partial**, relevance **relevant**, faithfulness 1.00, citation precision 1.00. Soru: Devlet memurları siyasi partiye üye olabilir mi? / Beklenen: Hayır, siyasi partiye üye olamazlar ve siyasi-ideolojik beyanda bulunamazlar.
  - Ana hüküm: beklenen: Hayır, siyasi partiye üye olamazlar ve siyasi-ideolojik beyanda bulunamazlar. / cevap: Hayır, devlet memurları siyasi partiye üye olamazlar [K1].
  - Cevap: Hayır, devlet memurları siyasi partiye üye olamazlar [K1].
  - Hakem gerekçesi: Cevap, sorunun ana kısmını doğru olarak yanıtladı ancak 'siyasi-ideolojik beyanda bulunamazlar' kısmını vermedi.
- [ ] **dm02** hakem: **correct**, relevance **relevant**, faithfulness 1.00, citation precision 1.00. Soru: Muvazzaf askerliğini bitiren memur kurumuna kaç gün içinde başvurmalı, kurum onu kaç gün içinde göreve başlatmalıdır? / Beklenen: Terhisten itibaren 30 gün içinde başvurur; kurum başvurudan itibaren en çok 30 gün içinde göreve başlatır.
  - Ana hüküm: beklenen: Terhisten itibaren 30 gün içinde başvurur; kurum başvurudan itibaren en çok 30 gün içinde göreve başlatır. / cevap: Muvazzaf askerliğini bitiren memur kurumuna 30 gün içinde başvurmalı ve kurum onu başvurma tarihinden itibaren azami 30 gün içinde göreve başlatmalıdır.
  - Cevap: Muvazzaf askerliğini bitiren memur kurumuna 30 gün içinde başvurmalı ve kurum onu başvurma tarihinden itibaren azami 30 gün içinde göreve başlatmalıdır. [K1]
  - Hakem gerekçesi: Cevap, sorunun sorduğu süreleri doğru şekilde belirtiyor.
- [ ] **kv27** hakem: **incorrect**, relevance **relevant**, faithfulness 0.50, citation precision 0.50. Soru: Veri sorumlusuna yapılan başvuru ücretli midir? / Beklenen: Kural olarak ücretsizdir; işlem ayrıca bir maliyet gerektirirse Kurulun belirlediği tarifedeki ücret alınabilir.
  - Ana hüküm: beklenen: Kural olarak ücretsizdir; işlem ayrıca bir maliyet gerektirirse Kurulun belirlediği tarifedeki ücret alınabilir. / cevap: Hayır, veri sorumlusuna yapılan başvuru ücretli değildir.
  - Cevap: Hayır, veri sorumlusuna yapılan başvuru ücretli değildir. [K1] maddesine göre, veri sorumlusu talebinin sonuçlandırılması ücretsizdir, ancak maddede belirtilen durumlar hâlinde ücret alınabilir. Ancak, bu soru kapsamında veri sorumlusuna yapılan başvuru ücretli olmaz. [K1] [K2]
  - Hakem gerekçesi: Beklenen cevap, veri sorumlusuna yapılan başvurun genel olarak ücretsiz olduğunu ve ancak maliyet gerektiren durumlarda Kurulun belirlediği tarife ile ücret alınabileceğini belirtirken, cevap sadece ücretsiz olduğunu belirtiyor ve ücret alınabilecek durumları göz ardı ediyor.
- [ ] **kv50** hakem: **partial**, relevance **relevant**, faithfulness 0.67, citation precision 1.00. Soru: Kanunun yayımından önce işlenmiş kişisel veriler için geçiş süresi var mıdır? / Beklenen: Evet; yayımdan itibaren iki yıl içinde Kanuna uygun hale getirilir, alınmış rızalar bir yıl içinde aksine irade beyan edilmezse hukuka uygun sayılır.
  - Ana hüküm: beklenen: Kanun yayımından önce işlenmiş kişisel veriler iki yıl içinde Kanuna uygun hale getirilir ve aykırı bulunan veriler derhâl silinir, yok edilir veya anonim hâle getirilir. Ayrıca, hukuka uygun olarak alınmış rızalar bir yıl içinde aksine bir irade beyanında bulunulmaması hâlinde, bu Kanuna uygun kabul edilir. / cevap: Kanun yayımından önce işlenmiş kişisel veriler iki yıl içinde Kanuna uygun hale getirilir ve aykırı bulunan veriler derhâl silinir, yok edilir veya anonim hâle getirilir.
  - Cevap: Evet, geçiş süresi var [K1]-GEÇİCİ MADDE 1-3. Bu madde, Kanunun yayımı tarihinden önce işlenmiş kişisel veriler için iki yıl süre içinde bu Kanun hükümlerine uygun hâle getirilmesi gerektiğini belirtir. Ancak bu süre içinde Kanun hükmüne aykırı olduğu tespit edilen kişisel veriler derhâl silinir, yok edilir veya anonim hâle getirilir.
  - Hakem gerekçesi: Cevap ana hükmü doğru verdi ancak rızaların bir yıl içinde aksine irade beyanında bulunulmaması hâlinde hukuka uygun kabul edileceği kısmı vermedi.
- [ ] **kv11** hakem: **correct**, relevance **relevant**, faithfulness 1.00, citation precision 1.00. Soru: Veri işleyen kimdir? / Beklenen: Veri sorumlusunun verdiği yetkiye dayanarak onun adına kişisel verileri işleyen gerçek veya tüzel kişi.
  - Ana hüküm: beklenen: Veri işleyen, Veri sorumlusunun verdiği yetkiye dayanarak onun adına kişisel verileri işleyen gerçek veya tüzel kişiyi ifade eder. / cevap: Veri işleyen, Veri sorumlusunun verdiği yetkiye dayanarak onun adına kişisel verileri işleyen gerçek veya tüzel kişiyi ifade eder.
  - Cevap: Veri işleyen, Veri sorumlusunun verdiği yetkiye dayanarak onun adına kişisel verileri işleyen gerçek veya tüzel kişiyi ifade eder [ı) Veri sorumlusu, [K1]].
  - Hakem gerekçesi: Cevap, sorunun sorduğu ana hükmü doğru bir şekilde ifade etmektedir.
- [ ] **kv47** hakem: **incorrect**, relevance **relevant**, faithfulness 0.00, citation precision 0.00. Soru: Kurul üyeleri nerede yemin eder? / Beklenen: Yargıtay Birinci Başkanlık Kurulu huzurunda.
  - Ana hüküm: beklenen: Yargıtay Birinci Başkanlık Kurulu huzurunda. / cevap: Kurumların huzurunda.
  - Cevap: Kurul üyeleri, görevlerine başlamadan önce "Asli Devlet Memurluğuna" atandıklarından sonraki en geç bir ay içinde kurumlarınca düzenlenecek merasimle yetkili amirlerin huzurunda yemin ederler. Bu yemin, Kanun tarafından belirtilen içeriği taşır ve yemin edilirken, yemin belgesi imzalanır [K2].
  - Hakem gerekçesi: Beklenen cevap, kurul üyelerinin yemin etmesi gereken yerin Yargıtay Birinci Başkanlık Kurulu olduğunu belirtirken, cevap verilen yerin kurumların huzurunda olduğunu belirtir. Bu iki hüküm birbirini tamamen zıttetmektedir.
- [ ] **kv15** hakem: **partial**, relevance **relevant**, faithfulness 1.00, citation precision 1.00. Soru: Kişisel verilerin işlenme şartları nelerdir? / Beklenen: Kural olarak açık rıza; kanunda öngörülme, fiili imkânsızlıkta hayati koruma, sözleşme, hukuki yükümlülük, alenileştirme, hakkın tesisi/korunması ve meşru menfaat hallerinde rıza aranmaz.
  - Ana hüküm: beklenen: Kural olarak açık rıza; kanunda öngörülme, fiili imkânsızlıkta hayati koruma, sözleşme, hukuki yükümlülük, alenileştirme, hakkın tesisi/korunması ve meşru menfaat hallerinde rıza aranmaz. / cevap: Kişisel verilerin işlenme şartları, [K1] ve [K2] maddelerine göre aşağıdaki ilkelere dayanır: 1. Hukuka ve dürüstlük kurallarına uygun olma (Madd. 4 a) [K1]. 2. Doğru ve gerektiğinde güncel olma (Madd. 4 b) [K1]. 3. Belirli, açık ve meşru amaçlar için işlenme (Madd. 4 c) [K1]. 4. İşlendikleri amaçla bağlantılı, sınırlı ve ölçülü olma (Madd. 4 ç) [K1]. 5. İlgili mevzuatta öngörülen veya işlendikleri amaç için gerekli olan süre kadar muhafaza edilme (Madd. 4 d) [K1]. 6. Açık rızası olmaksızın işlenemez (Madd. 5 1) [K2]. 7. Açık rızası aranmaksızın, kanunlarda açıkça öngörülen, fiili imkânsızlık nedeniyle rızasını açıklayamayacak durumda bulunan veya rızasına hukuki geçerlilik tanınmayan kişinin hayat veya beden bütünlüğünün korunması için, sözleşme taraflarına ait verilerin işlenmesi gerekli olması, veri sorumlusunun hukuki yükümlülüğünü yerine getirebilmesi, meşru menfaatleri için veri işlenmesinin zorunlu olması, veri işlenmesinin suç işlenmesi veya soruşturma için gerekli olması, disiplin soruşturma veya kovuşturma için gerekli olması, Devletin ekonomik ve mali çıkarlarının korunması için gerekli olabilir (Madd. 5 2 a, b, c, d, e, f, g, h, i, j, k, l) [K2].
  - Cevap: Kişisel verilerin işlenme şartları, [K1] ve [K2] maddelerine göre aşağıdaki ilkelere dayanır:  1. Hukuka ve dürüstlük kurallarına uygun olma (Madd. 4 a) [K1]. 2. Doğru ve gerektiğinde güncel olma (Madd. 4 b) [K1]. 3. Belirli, açık ve meşru amaçlar için işlenme (Madd. 4 c) [K1]. 4. İşlendikleri amaçla bağlantılı, sınırlı ve ölçülü olma (Madd. 4 ç) [K1]. 5. İlgili mevzuatta öngörülen veya işlendikleri amaç için gerekli olan süre kadar muhafaza edilme (Madd. 4 d) [K1]. 6. Açık rızası olmaksızın işlenemez (Madd. 5 1) [K2]. 7. Açık rızası aranmaksızın, kanunlarda açıkça öngörülen, fiili imkânsızlık
  - Hakem gerekçesi: Cevap ana hükmü doğru olarak veriyor ancak bazı ek bilgileri ekliyor ve bazıları eksik. Örneğin, 'hukuki yükümlülük' ve 'meşru menfaat' durumları eksik ve 'alenileştirme' durumu eksik.
- [ ] **dm22** hakem: **correct**, relevance **relevant**, faithfulness 1.00, citation precision 1.00. Soru: Özürsüz olarak işe geç gelen memura hangi disiplin cezası verilir? / Beklenen: Uyarma.
  - Ana hüküm: beklenen: Uyarma. / cevap: Uyarma.
  - Cevap: Özürsüz olarak işe geç gelen memura verilen disiplin cezası "uyarma" cezasıdır [K1].  Bu durum, Madde 125 A-b) kapsamında öznellikle belirtilmiştir.
  - Hakem gerekçesi: Cevap, sorunun sorduğu disiplin cezasını doğru olarak 'uyarma' olarak verdi.
- [ ] **dm24** hakem: **incorrect**, relevance **relevant**, faithfulness 0.00, citation precision 0.00. Soru: İş arkadaşına söz veya hareketle sataşan memura hangi disiplin cezası verilir? / Beklenen: Kınama.
  - Ana hüküm: beklenen: Kınama. / cevap: Kesin bir ceza belirtilmedi, ancak 'sataşma' fiili ve hali hakkında genel bir uyarı yapıldı.
  - Cevap: İş arkadaşına söz veya hareketle sataşan memura "sataşma" fiili ve hali göre "sataşma" cezası verilir. Ancak, BAĞLAM'daki mevzuatta "sataşma" cezası hakkında açık bir hüküm bulunmamaktadır. Bu durumda, mevzuat metinlerinde bu sorunun cevabı bulunamadı. [K1]
  - Hakem gerekçesi: Cevap, sorunun sorduğu disiplin cezasını belirtmedi ve 'sataşma' fiili ve hali hakkında genel bir uyarı yapıldığını belirtti. Ancak, mevzuatta iş arkadaşına söz veya hareketle sataşan memura kınama cezası verilmesi belirtilmiştir.
