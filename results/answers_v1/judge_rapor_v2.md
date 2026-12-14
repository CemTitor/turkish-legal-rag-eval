# Hakem raporu: answers_v1

- **Tarih:** 2026-12-13  |  **Hakem:** `qwen2.5:14b-instruct` (prompt `v2`)  |  **Cevap modeli:** `qwen2.5:7b-instruct` (prompt `v1`, `dense`)
- **Soru seti:** 100 soru (hash `7159cb6dd5`)  |  **Süre:** 5549.7 sn  |  **Bağlamı eşleşmeyen:** yok

| Kategori | n | Correct | Partial | Incorrect | Refused | Answer correctness | Answer correctness (answered) | Answer relevance | Off-topic | Faithfulness | Citation precision | Unsupported citations |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| tek_madde | 96 | 42 | 32 | 14 | 7 | 0.61 | 0.66 | 0.96 | 0 | 0.93 | 0.83 | 29 |
| cok_madde | 4 | 1 | 3 | 0 | 0 | 0.62 | 0.62 | 1.00 | 0 | 1.00 | 1.00 | 0 |
| **TOPLAM** | 100 | 43 | 35 | 14 | 7 | 0.61 | 0.66 | 0.96 | 0 | 0.93 | 0.83 | 29 |

| Köken | n | Correct | Partial | Incorrect | Refused | Answer correctness | Answer correctness (answered) | Answer relevance | Off-topic | Faithfulness | Citation precision | Unsupported citations |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| web_kvkk_100_soru | 50 | 24 | 16 | 7 | 3 | 0.64 | 0.68 | 0.95 | 0 | 0.92 | 0.81 | 21 |
| web_kvkk_100_soru_birlesik | 3 | 1 | 2 | 0 | 0 | 0.67 | 0.67 | 1.00 | 0 | 1.00 | 1.00 | 0 |
| web_akdeniz_657_test | 37 | 15 | 14 | 6 | 1 | 0.61 | 0.63 | 0.97 | 0 | 0.92 | 0.86 | 7 |
| web_memurlar_net_izinler | 10 | 3 | 3 | 1 | 3 | 0.45 | 0.64 | 1.00 | 0 | 1.00 | 0.89 | 1 |
| **TOPLAM** | 100 | 43 | 35 | 14 | 7 | 0.61 | 0.66 | 0.96 | 0 | 0.93 | 0.83 | 29 |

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
| incorrect | 2 | 12 |
| partial | 2 | 33 |
| refused | 3 | 4 |
| **toplam** | 7 | 49 (0.88) |

## İkinci hakem (Claude Opus 5.5)

Reddedilmeyen 93 cevabın hepsi ikinci bir model tarafından aynı kurallarla (prompt v2'nin tanımları) tek tek okunarak etiketlendi. Hakemle correctness'te **68/93** (0.73), relevance'ta **86/93** uyum. Etiketler: `claude_labels.jsonl`.

Satır: hakem, sütun: ikinci hakem.

| | correct | partial | incorrect |
|---|---|---|---|
| correct | 41 | 1 | 1 |
| partial | 19 | 14 | 2 |
| incorrect | 1 | 0 | 13 |

| Soru | Hakem | İkinci hakem | Relevance (hakem / ikinci) | Not |
|---|---|---|---|---|
| kv08 | partial | correct ❌ | relevant / relevant |  |
| kv12 | incorrect | incorrect | partial / relevant ❌ | Tanım bağlamda var, cevap bulunamadı diyor |
| kv17 | incorrect | incorrect | partial / relevant ❌ | Meşru menfaat koşulu yok, sonra ret cümlesi |
| kv18 | partial | correct ❌ | relevant / relevant | Şartlar m.6 ile uyumlu; "kural olarak yasak" çerçevesi eksik ama ikincil |
| kv22 | partial | correct ❌ | relevant / relevant |  |
| kv23 | partial | correct ❌ | relevant / relevant |  |
| kv24 | partial | correct ❌ | relevant / relevant |  |
| kv27 | partial | correct ❌ | relevant / relevant |  |
| kv29 | partial | incorrect ❌ | relevant / relevant | Kabul/ret ve yazılı bildirim yerine süreyi anlatıyor |
| kv48 | partial | correct ❌ | relevant / relevant |  |
| dm02 | unknown | incorrect ❌ | partial / off_topic ❌ | Cevap yalnızca [1] |
| dm04 | incorrect | correct ❌ | relevant / relevant |  |
| dm07 | partial | correct ❌ | relevant / relevant |  |
| dm09 | partial | correct ❌ | relevant / relevant |  |
| dm10 | partial | correct ❌ | relevant / relevant |  |
| dm14 | correct | partial ❌ | relevant / relevant | 5 ve 10 yıl geçiyor ama hangi cezaya ait olduğu karışık |
| dm16 | partial | correct ❌ | relevant / relevant | Şartlar doğru; sonunda gereksiz ret cümlesi |
| dm18 | correct | incorrect ❌ | relevant / off_topic ❌ | Cevap yalnızca [1] |
| dm25 | incorrect | incorrect | partial / relevant ❌ | Kademe ilerlemesinin durdurulması yerine uyarma |
| dm26 | partial | correct ❌ | relevant / relevant |  |
| dm28 | incorrect | incorrect | relevant / partial ❌ | Liyakat ilkesi yok, uydurma ilkeler |
| dm29 | partial | correct ❌ | relevant / relevant |  |
| dm31 | partial | incorrect ❌ | relevant / partial ❌ | Bir yıldan az süreli/mevsimlik sözleşmeli tanımı yok |
| dm32 | partial | correct ❌ | relevant / relevant |  |
| dm33 | partial | correct ❌ | relevant / relevant |  |
| dm34 | partial | correct ❌ | relevant / relevant |  |
| dm35 | partial | correct ❌ | relevant / relevant |  |
| dm40 | partial | correct ❌ | relevant / relevant |  |
| dm43 | partial | correct ❌ | relevant / relevant |  |

## Incorrect ve partial cevaplar

### kv01 (partial, relevance relevant)

**Soru:** Kişisel Verilerin Korunması Kanunu ne zaman yürürlüğe girdi?  
**Beklenen:** Yayımı tarihinde (7/4/2016); 8, 9, 11, 13-18. maddeler ve bazı hükümler yayımından altı ay sonra.  
**Ana hüküm:** beklenen: Yayımı tarihinde (7/4/2016); 8, 9, 11, 13-18. maddeler ve bazı hükümler yayımından altı ay sonra. / cevap: Bu kanun 7/4/2016 tarihinde yürürlüğe girdi.  
**Hakem:** Cevap yayım tarihini doğru verdi ancak bazı maddelerin altı ay sonra yürürlüğe girmesi konusunda bilgi vermedi.

> KİŞİSEL VERİLERİN KORUNMASI KANUNU, 24/3/2016 tarihinde kabul edilip, 7/4/2016 tarihinde resmî gazete sayısının 29677 numarasında yayımlandığına göre, bu kanun 7/4/2016 tarihinde yürürlüğe girdi. [2]

### kv03 (incorrect, relevance partial)

**Soru:** KVKK kimleri kapsar?  
**Beklenen:** Kişisel verileri işlenen gerçek kişiler ile bu verileri otomatik olan veya veri kayıt sisteminin parçası olarak otomatik olmayan yollarla işleyen gerçek ve tüzel kişiler.  
**Ana hüküm:** beklenen: Kişisel verileri işlenen gerçek kişiler ile bu verileri otomatik olan veya veri kayıt sisteminin parçası olarak otomatik olmayan yollarla işleyen gerçek ve tüzel kişiler. / cevap: KVKK, 6698 sayılı Veri Koruma Kanunu'nun kapsamını içeren kurum personelinin ve Kurul üyeleri ile ilgili hükümleri kapsar.  
**Hakem:** Beklenen cevap, KVKK'nın kapsadığı kişilere ve kurumlara dair genel bir tanım verirken, cevap sadece KVKK'nın iç细则太多，简单总结如下：根据问题和预期答案，正确答案应明确说明《KVKK》涵盖的主体是处理个人数据的自然人和通过自动化手段或作为数据记录系统的一部分处理数据的自然人和法人。而提供的答案偏离了问题核心，主要描述了《KVKK》的适用范围和相关条款，但没有直接回答问题所问的涵盖主体。因此，答案的正确性为

> KVKK, 6698 sayılı Veri Koruma Kanunu'nun kapsamını içeren kurum personelinin ve Kurul üyeleri ile ilgili hükümleri kapsar. [1], [2], [3], [4], [5]

### kv05 (incorrect, relevance partial)

**Soru:** KVKK'da kısmi istisna halleri nelerdir?  
**Beklenen:** Suç işlenmesinin önlenmesi, ilgili kişinin alenileştirdiği veri, denetim/düzenleme görevi ve disiplin soruşturması, ekonomik ve mali çıkarların korunması: aydınlatma, haklar (zarar giderme hariç) ve sicil hükümleri uygulanmaz.  
**Ana hüküm:** beklenen: Suç işlenmesinin önlenmesi, ilgili kişinin alenileştirdiği veri, denetim/düzenleme görevi ve disiplin soruşturması, ekonomik ve mali çıkarların korunması: aydınlatma, haklar (zarar giderme hariç) ve sicil hükümleri uygulanmaz. / cevap: KVKK'da kısmi istisna halleri, madde 27'de belirtilmiştir. Bu madde, geçici 4. maddesinin kapsamına girenlerin görev sürelerinin tazminat süreleri olarak değerlendirilmesi ve bazı özel durumların belirtilmesi içermektedir.  
**Hakem:** Beklenen cevap, KVKK'da belirtilen kısmi istisna hallerini verirken, cevap KVKK'nın madde 27'ye odaklanır ve belirli istisna durumlarını değil, genel görev süreleri ve tazminatları hakkında bilgi verir.

> KVKK'da kısmi istisna halleri, madde 27'de belirtilmiştir. Bu madde, geçici 4. maddesinin kapsamına girenlerin görev sürelerinin tazminat süreleri olarak değerlendirilmesi ve bazı özel durumların belirtilmesi içermektedir. Öncelikle, bu madde, geçici görevlendirilen personelin aylık ödenekleri, zam ve tazminatları gibi mali ve sosyal haklarını korumaktadır. Ayrıca, görev süresinin emeklilik ikramiyesi olarak değerlendirilmesi ve görev süresinin yükselmelerde hesaba katılması gibi özel durumlar da belirtilmiştir. [2]

### kv07 (partial, relevance relevant)

**Soru:** Özel nitelikli kişisel veriler nelerdir?  
**Beklenen:** Irk, etnik köken, siyasi düşünce, felsefi inanç, din, mezhep, kılık kıyafet, dernek/vakıf/sendika üyeliği, sağlık, cinsel hayat, ceza mahkûmiyeti ve güvenlik tedbirleri ile biyometrik ve genetik veriler.  
**Ana hüküm:** beklenen: Özel nitelikli kişisel veriler, irk, etnik köken, siyasi düşünce, felsefi inanç, din, mezhep, kılık kıyafet, dernek/vakıf/sendika üyeliği, sağlık, cinsel hayat, ceza mahkûmiyeti ve güvenlik tedbirleri ile biyometrik ve genetik verilerdir. / cevap: Özel nitelikli kişisel veriler, kişinin ırkı, etnik kökeni, siyasi düşüncesi, felsefi inancı, dini, mezhebi veya diğer inançları, kılık ve kıyafeti, dernek, vakıf ya da sendika üyeliği, sağlığı, cinsel hayatı, ceza mahkûmiyeti ve güvenlik tedbirleriyle ilgili verilerdir.  
**Hakem:** Beklenen cevap, biyometrik ve genetik verileri de eklemektedir, ancak cevap bu iki kategoriyi belirtmemiştir.

> İşlenmesi yasaktır olan özel nitelikli kişisel veriler, kişinin ırkı, etnik kökeni, siyasi düşüncesi, felsefi inancı, dini, mezhebi veya diğer inançları, kılık ve kıyafeti, dernek, vakıf ya da sendika üyeliği, sağlığı, cinsel hayatı, ceza mahkûmiyeti ve güvenlik tedbirleriyle ilgili verilerdir. [1]

### kv08 (partial, relevance relevant)

**Soru:** Kişisel verilerin işlenmesi ne demektir?  
**Beklenen:** Verilerin elde edilmesi, kaydedilmesi, depolanması, değiştirilmesi, aktarılması, sınıflandırılması gibi veriler üzerinde gerçekleştirilen her türlü işlem.  
**Ana hüküm:** beklenen: Verilerin elde edilmesi, kaydedilmesi, depolanması, değiştirilmesi, aktarılması, sınıflandırılması gibi veriler üzerinde gerçekleştirilen her türlü işlem. / cevap: Kişisel verilerin işlenmesi, Kanunda belirtilen usul ve esaslara uygun olarak, belirli bir amaçla otomatik olmayan yollarla elde edilmesi, kaydedilmesi, depolanması, muhafaza edilmesi, değiştirilmesi, yeniden düzenlenmesi, açıklanması, aktarılması, devralınması, elde edilebilir hâle getirilmesi, sınıflandırılması veya kullanılması gibi işlemlerin genel adıdir.  
**Hakem:** Beklenen cevap, kişisel verilerin işlenmesinin genel tanımını verirken, cevap daha detaylı bir açıklama yapar ve belirli bir amaç ve usul ve esaslar şartını ekler. Ancak, cevap belirli bir maddenin tam metnini vermez ve bazı önemli detayları eksik bırakır.

> Kişisel verilerin işlenmesi, Kanunda belirtilen usul ve esaslara uygun olarak, belirli bir amaçla otomatik olmayan yollarla elde edilmesi, kaydedilmesi, depolanması, muhafaza edilmesi, değiştirilmesi, yeniden düzenlenmesi, açıklanması, aktarılması, devralınması, elde edilebilir hâle getirilmesi, sınıflandırılması veya kullanılması gibi işlemlerin genel adıdir.[3]

### kv12 (incorrect, relevance partial)

**Soru:** Kişisel verilerin anonim hale getirilmesi ne demektir?  
**Beklenen:** Verilerin başka verilerle eşleştirilerek dahi kimliği belirli veya belirlenebilir bir kişiyle ilişkilendirilemeyecek hale getirilmesi.  
**Ana hüküm:** beklenen: Kişisel verilerin başka verilerle eşleştirilerek dahi kimliği belirli veya belirlenebilir bir kişiyle ilişkilendirilemeyecek hale getirilmesi. / cevap: Kişisel verilerin anonim hale getirilmesi, Kişisel Verileri Koruma Kanunu'nda tanımlanmış bir kavramdır ve genellikle Kişisel Verileri Koruma Kurumu'nun Yönetmelikleri'nde daha spesifik olarak açıklanır.  
**Hakem:** Beklenen cevap, kişisel verilerin anonim hale getirilmesinin tam tanımını verirken, cevap bu tanımı vermez ve genel bir açıklama yapar.

> Kişisel verilerin anonim hale getirilmesi, Kişisel Verileri Koruma Kanunu'nda tanımlanmış bir kavramdır ve genellikle Kişisel Verileri Koruma Kurumu'nun Yönetmelikleri'nde daha spesifik olarak açıklanır. Ancak, mevcut metinlerde bu kavramın tam tanımlaması bulunmamaktadır. Bu durumda, mevzuat metinlerinde bu sorunun cevabı bulunamadı. [3]

### kv15 (partial, relevance relevant)

**Soru:** Kişisel verilerin işlenme şartları nelerdir?  
**Beklenen:** Kural olarak açık rıza; kanunda öngörülme, fiili imkânsızlıkta hayati koruma, sözleşme, hukuki yükümlülük, alenileştirme, hakkın tesisi/korunması ve meşru menfaat hallerinde rıza aranmaz.  
**Ana hüküm:** beklenen: Kural olarak açık rıza; kanunda öngörülme, fiili imkânsızlıkta hayati koruma, sözleşme, hukuki yükümlülük, alenileştirme, hakkın tesisi/korunması ve meşru menfaat hallerinde rıza aranmaz. / cevap: Kişisel verilerin işlenme şartları şunlardır: Hukuka ve dürüstlük kurallarına uygun olma, doğru ve güncel olma, belirli ve meşru amaçlar için işlenme, işlendikleri amaçla bağlantılı, sınırlı ve ölçülü olma, ilgili mevzuatta öngörülen veya işlendikleri amaç için gerekli olan süre kadar muhafaza edilme. Özel nitelikli kişisel verilerin işlenme şartları ise kanunlarda açıkça öngörülme, fiili imkânsızlıkta hayati koruma, sözleşme, hukuki yükümlülük, alenileştirme, hakkın tesisi/korunması ve meşru menfaat hallerinde rıza aranmaz.  
**Hakem:** Cevap, genel ve özel nitelikli kişisel verilerin işlenme şartlarını doğru bir şekilde belirtiyor ancak bazı önemli ayrıntılar eksik. Örneğin, 'açık rıza' şartı eksik ve 'hayati koruma' şartı tam olarak belirtilmemiş.

> Kişisel verilerin işlenme şartları şunlardır:
> 
> - Hukuka ve dürüstlük kurallarına uygun olma [1a]
> - Doğru ve gerektiğinde güncel olma [1b]
> - Belirli, açık ve meşru amaçlar için işlenme [1c]
> - İşlendikleri amaçla bağlantılı, sınırlı ve ölçülü olma [1d]
> - İlgili mevzuatta öngörülen veya işlendikleri amaç için gerekli olan süre kadar muhafaza edilme [1d]
> 
> Özel nitelikli kişisel verilerin işlenme şartları ise:
> 
> - Kanunlarda açıkça öngörülmesi [2a]
> - Fiili imkânsızlık nedeniyle rızasını açıklayamayacak durumda bulunan veya rızasına hukuki geçerlilik tanınmayan kişinin korunması için [2b]
> - Sözleşmenin taraflarına ait kişisel verilerin işlenmesinin gerekli olması [2c]
> - Veri sorumlusunun hukuki yükümlülüğünü yerine getirebilmesi için [2d]
> - Kişinin kendisi tarafından alenileştirilmiş olması [2e]
> - Hakkın tesisi, kullanılması veya korunması için veri işlemenin zorunlu olması [2f]
> - Temel hak ve özgürlüklerine zarar vermemek kaydıyla veri sorumlusunun meşru menfaatleri için veri işlenmesinin zorunlu olması [2f]

### kv17 (incorrect, relevance partial)

**Soru:** Veri sorumlusunun meşru menfaati için veri işlenmesi hangi koşulla mümkündür?  
**Beklenen:** İlgili kişinin temel hak ve özgürlüklerine zarar vermemek kaydıyla veri sorumlusunun meşru menfaati için işleme zorunluysa.  
**Ana hüküm:** beklenen: İlgili kişinin temel hak ve özgürlüklerine zarar vermemek kaydıyla veri sorumlusunun meşru menfaatleri için veri işlenmesinin zorunlu olması. / cevap: Veri işlenmesinin, kanunun veri sorumlularının meşru menfaatlerini koruması için gerekli olduğuna dayanması.  
**Hakem:** Beklenen hükmün ana kuralı 'ilgili kişinin temel hak ve özgürlüklerine zarar vermemek kaydıyla veri sorumlusunun meşru menfaati için veri işlenmesinin zorunlu olması' olmasına rağmen, cevap bu kuralı tam olarak ifade etmedi ve farklı bir hüküm verdi.

> Veri sorumlusunun meşru menfaati için veri işlenmesi, MADDE 28 ve MADDE 4 gereğince aşağıdaki koşulların her biri geçerse mümkündür:
> 
> - Veri işlenmesinin, kanunun veri sorumlularının meşru menfaatlerini koruması için gerekli olduğuna dayanması [2][4].
> 
> Sağlanan mevzuat metinlerinde bu sorunun cevabı bulunamadı.

### kv18 (partial, relevance relevant)

**Soru:** Özel nitelikli kişisel veriler hangi şartlarda işlenebilir?  
**Beklenen:** Kural olarak yasak; açık rıza veya kanunda sayılan hallerde (kanunda açıkça öngörülme, hayati koruma, alenileştirme, hakkın tesisi, sağlık hizmetleri, istihdam yükümlülükleri vb.) ve Kurulun belirlediği önlemlerle.  
**Ana hüküm:** beklenen: Özel nitelikli kişisel verilerin işlenmesi yasaktır ancak belirli şartlarda mümkündür. / cevap: Özel nitelikli kişisel verilerin işlenmesi, aşağıdaki şartlarda mümkündür:  
**Hakem:** Beklenen cevap, özel nitelikli kişisel verilerin işlenmesinin genel olarak yasak olduğunu belirtir ve belirli şartlarda mümkün olduğunu eklemektedir. Cevap, belirli şartları doğru bir şekilde listelese de, genel yasak konusunu belirtmemiştir.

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

### kv20 (incorrect, relevance partial)

**Soru:** Kişisel verilerin yurt içinde üçüncü kişilere aktarılması nasıl düzenlenmiştir?  
**Beklenen:** Kural olarak açık rıza gerekir; 5. maddedeki ve özel nitelikli veriler için 6. maddedeki şartlardan birinin varlığında rıza aranmaz.  
**Ana hüküm:** beklenen: Kural olarak açık rıza gerekir; 5. maddedeki ve özel nitelikli veriler için 6. maddedeki şartlardan birinin varlığında rıza aranmaz. / cevap: Kişisel verilerin yurt içinde üçüncü kişilere aktarılması, 6698 sayılı Kişisel Verilerin Korunması Kanunu'nun [4] madde 28'de belirtilen durumlarda uygulanabilir.  
**Hakem:** Beklenen cevap, 5. ve 6. maddelerin şartlarını belirtirken, cevap sadece 28. maddenin belirttiği özel durumları anlatır.

> Kişisel verilerin yurt içinde üçüncü kişilere aktarılması, 6698 sayılı Kişisel Verilerin Korunması Kanunu'nun [4] madde 28条款规定了在特定情况下，个人数据可以在国内传输给第三方。具体来说：
> 
> [4] 6698_kvkk MADDE 28
> MADDE 28- (1) Bu Kanun hükümleri aşağıdaki hâllerde uygulanmaz: 
> a) Kişisel verilerin, üçüncü kişilere verilmemek ve veri güvenliğine ilişkin 
> yükümlülüklere uyulmak kaydıyla gerçek kişiler tarafından tamamen kendisiyle veya aynı 
> konutta yaşayan aile fertleriyle ilgili faaliyetler kapsamında işlenmesi.
> 
> 根据上述规定，个人数据在以下情况下可以在国内传输给第三方：
> 
> a) 当个人数据在与个人或与其同住的家庭成员相关的活动中处理时，且不向第三方披露，并遵守数据安全义务。
> 
> 因此，个人数据可以在国内传输给第三方，前提是这些数据是在与个人或与其同住的家庭成员相关的活动中处理的，并且不向第三方披露，同时遵守相关数据安全义务。[1]

### kv21 (partial, relevance relevant)

**Soru:** Kişisel veriler yurt dışına hangi durumlarda aktarılabilir?  
**Beklenen:** İşleme şartı varsa ve aktarılacak ülke hakkında yeterlilik kararı bulunuyorsa; yoksa uygun güvencelerden (sözleşme, bağlayıcı şirket kuralları, taahhütname) biriyle ya da istisnai/arızi hallerde.  
**Ana hüküm:** beklenen: İşleme şartı varsa ve aktarılacak ülke hakkında yeterlilik kararı bulunuyorsa; yoksa uygun güvencelerden (sözleşme, bağlayıcı şirket kuralları, taahhütname) biriyle ya da istisnai/arızi hallerde. / cevap: Kişisel veriler yurt dışına aktarılabilir durumlar: 5. Maddede belirtilen şartlardan birinin varlığı ve yeterlilik kararı verilmesi; 9. Maddede belirtilen uygun güvencelerden birinin sağlanması; Açık rızası aranmaksızın, 8. Maddede belirtilen şartlardan birinin varlığı.  
**Hakem:** Cevap, ana hükmü doğru bir şekilde özetler ancak bazı önemli detayları eksik bırakır. Örneğin, 'uygun güvenceler' ve 'istisnai/arızi' durumları tam olarak belirtilmemiştir.

> Kişisel veriler yurt dışına aktarılabilir durumlar:
> 
> - 5. Maddede belirtilen şartlardan birinin varlığı ve yeterlilik kararı verilmesi [1].
> - 9. Maddede belirtilen uygun güvencelerden birinin sağlanması [1].
> - Açık rızası aranmaksızın, 8. Maddede belirtilen şartlardan birinin varlığı [2].
> 
> Sağlanan mevzuat metinlerinde bu sorunun cevabı bulunamadı.

### kv22 (partial, relevance relevant)

**Soru:** Veri sorumlusunun aydınlatma yükümlülüğü neleri kapsar?  
**Beklenen:** Veri sorumlusunun kimliği, işleme amacı, kimlere ve hangi amaçla aktarılabileceği, toplama yöntemi ve hukuki sebebi ile ilgili kişinin 11. maddedeki hakları.  
**Ana hüküm:** beklenen: Veri sorumlusunun aydınlatma yükümlülüğü, kişinin 11. maddesindeki hakları, veri sorumlusunun kimliği, işleme amacı, kimlere ve hangi amaçla aktarılabileceği, toplama yöntemi ve hukuki sebebi ile ilgili bilgi vermek. / cevap: Veri sorumlusunun aydınlatma yükümlülüğü, 6698 sayılı Kişisel Veriler Korunması Kanunu'nun MADDE 10 ve MADDE 18 kapsamında belirtilen bilgileri ile ilgilidir.  
**Hakem:** Cevap, ana hükmü doğru bir şekilde ifade etmektedir ancak 11. maddenin içerdiği hakları belirtmemiştir.

> Veri sorumlusunun aydınlatma yükümlülüğü, 6698 sayılı Kişisel Veriler Korunması Kanunu'nun MADDE 10 ve MADDE 18 kapsamında belirtilen bilgileri ile ilgilidir. Bu yükümlülük, veri sorumlusu veya yetkilendirdiği kişi, kişisel verilerin elde edilmesi sırasında aşağıdaki bilgileri ilgili kişilere bildirmek suretiyle yerine getirilmelidir:
> 
> - Veri sorumlusunun ve varsa temsilcisinin kimliği [10].
> - Kişisel verilerin hangi amaçla işleneceği [10].
> - İşlenen kişisel verilerin kimlere ve hangi amaçla aktarılabileceği [10].
> - Kişisel veri toplamanın yöntemi ve hukuki sebebi [10].
> - 11. maddede sayılan diğer hakları [10].
> 
> Bu yükümlülük, 18. maddede de vurgulanmış, 10. maddede belirtilen bilgileri yerine getirmeyenler için idari para cezalarına tabi tutulmuştur [18].

### kv23 (partial, relevance relevant)

**Soru:** KVKK'ya göre ilgili kişinin hakları nelerdir?  
**Beklenen:** Verinin işlenip işlenmediğini öğrenme, bilgi talep etme, amacı öğrenme, aktarılanları bilme, düzeltme, silme/yok etme, bunların bildirilmesi, otomatik analize itiraz ve zararın giderilmesini talep etme.  
**Ana hüküm:** beklenen: Verinin işlenip işlenmediğini öğrenme, bilgi talep etme, amacı öğrenme, aktarılanları bilme, düzeltme, silme/yok etme, bunların bildirilmesi, otomatik analize itiraz ve zararın giderilmesini talep etme. / cevap: Verinin işlenip işlenmediğini öğrenme, bilgi talep etme, amacı öğrenme, aktarılanları bilme, düzeltme, silme/yok etme, bunların bildirilmesi, otomatik analize itiraz ve zararın giderilmesini talep etme.  
**Hakem:** Cevap, beklenen hükmü tam olarak vermedi, çünkü 'düzeltme' ve 'silme/yok etme' hakları bir kez tekrar edildi ve 'bunların bildirilmesi' hakkının iki farklı şekilde ifade edildiği görüldü.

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

### kv24 (partial, relevance relevant)

**Soru:** Veri sorumlusunun veri güvenliğine ilişkin yükümlülükleri nelerdir?  
**Beklenen:** Hukuka aykırı işlemeyi ve erişimi önlemek, verilerin muhafazasını sağlamak için teknik ve idari tedbirleri almak, denetim yapmak; ihlali en kısa sürede ilgiliye ve Kurula bildirmek.  
**Ana hüküm:** beklenen: Veri sorumlusu hukuka aykırı işlemeyi ve erişimi önlemek, verilerin muhafazasını sağlamak için teknik ve idari tedbirleri almak, denetim yapmak ve ihlali en kısa sürede ilgiliye ve Kurula bildirmek zorundadır. / cevap: Veri sorumlusu uygun güvenlik düzeyini temin etmeye yönelik gerekli her türlü teknik ve idari tedbirleri almak, denetimleri yapmak ve kanuni olmayan yollarla elde edilen kişisel verilerin hâlinde bu durumu en kısa sürede ilgilisine ve Kurula bildirmek zorundadır.  
**Hakem:** Beklenen cevap ve cevap arasındaki farklar, 'denetim yapmak' ve 'verilerin muhafazasını sağlamak için teknik ve idari tedbirleri almak' ifadelerinin eksikliği ve 'veri sorumluları ile veri işleyen kişilerin yükümlülüklerini garantetmek' ifadesinin eklenmesidir.

> Veri sorumlusunun veri güvenliğine ilişkin yükümlülükleri şunlardır:
> 
> - Uygun güvenlik düzeyini temin etmeye yönelik gerekli her türlü teknik ve idari tedbirleri almak [1].
> - Kendi kurumunda veya kuruluşunda, Kanun hükümlerinin uygulanmasını sağlamak amacıyla gerekli denetimleri yapmak veya yaptırımlarını gerçekleştirmek [1].
> - Veri sorumluları ile veri işleyen kişilerin, öğrendikleri kişisel verileri Kanun hükümlerine aykırı olarak başkasına açıklayamaz ve işleme amacı dışında kullanamazlarını ve bu yükümlülüklerin görevden ayrılmalarından sonra da devam edeceğini garantetmek [1].
> - Kanuni olmayan yollarla elde edilen işlenen kişisel verilerin hâlinde, bu durumu en kısa sürede ilgilisine ve Kurula bildirmek [1].
> 
> Bu yükümlülükler, Veri Sorumluları Sicilinde kayıtlı kişilerin ve veri işleyen kişilerin kişisel verilerin güvenliğini sağlamak için gerekli tedbirleri almalarını gerektirir.

### kv27 (partial, relevance relevant)

**Soru:** Veri sorumlusuna yapılan başvuru ücretli midir?  
**Beklenen:** Kural olarak ücretsizdir; işlem ayrıca bir maliyet gerektirirse Kurulun belirlediği tarifedeki ücret alınabilir.  
**Ana hüküm:** beklenen: Kural olarak ücretsizdir; işlem ayrıca bir maliyet gerektirirse Kurulun belirlediği tarifedeki ücret alınabilir. / cevap: Veri sorumlusuna yapılan başvuru ücretli değildir. Ancak, işlemin maliyeti gerektirmesi durumunda, Kurulca belirlenen ücret alınabilir.  
**Hakem:** Cevap ana hükmüne uymaktadır ancak 'kural olarak ücretsizdir' ifadesi eksik.

> Veri sorumlusuna yapılan başvuru ücretli değildir. Maddede belirtilen gibi, talebin niteliğine göre en kısa sürede ve en geç otuz gün içinde ücretsiz olarak sonuçlandırılmalıdır [1]. Ancak, işlemin maliyeti gerektirmesi durumunda, Kurulca belirlenen ücret alınabilir [1].

### kv29 (partial, relevance relevant)

**Soru:** Veri sorumlusu ilgili kişinin talebine nasıl cevap verebilir?  
**Beklenen:** Talebi kabul eder veya gerekçesini açıklayarak reddeder ve cevabını yazılı ya da elektronik ortamda bildirir.  
**Ana hüküm:** beklenen: Talebi kabul eder veya gerekçesini açıklayarak reddeder ve cevabını yazılı ya da elektronik ortamda bildirir. / cevap: Veri sorumlusu, ilgili kişinin talebine en kısa sürede ve en geç otuz gün içinde ücretsiz olarak sonuçlandırır. Ancak, işlemin maliyeti gerektirmesi durumunda, Kurulca belirlenen ücret alınabilir.  
**Hakem:** Cevap, veri sorumlusunun talebe nasıl cevap vereceğini belirtiyor ancak talebi kabul etme veya reddetme ve cevabı yazılı veya elektronik ortamda bildirme kısmını belirtmiyor.

> Veri sorumlusu, ilgili kişinin talebine en kısa sürede ve en geç otuz gün içinde ücretsiz olarak sonuçlandırır. Ancak, işlemin maliyeti gerektirmesi durumunda, Kurulca belirlenen ücret alınabilir. [2]

### kv30 (partial, relevance relevant)

**Soru:** Kurula şikâyet hangi süre içinde yapılmalıdır?  
**Beklenen:** Veri sorumlusunun cevabını öğrendiği tarihten itibaren otuz gün ve her halde başvuru tarihinden itibaren altmış gün içinde.  
**Ana hüküm:** beklenen: Veri sorumlusunun cevabını öğrendiği tarihten itibaren otuz gün ve her halde başvuru tarihinden itibaren altmış gün içinde. / cevap: Kurula şikâyet, başvuru tarihinden itibaren altmış gün içinde yapılmalıdır.  
**Hakem:** Cevap, başvuru tarihinden itibaren altmış gün içinde şikâyet yapılmalıdır kısmını doğru verdi ancak veri sorumlusunun cevabını öğrendiği tarihten itibaren otuz gün içinde yapması gerektiğini belirtmedi.

> Kurula şikâyet, başvuru tarihinden itibaren altmış gün içinde yapılmalıdır. [1]

### kv31 (incorrect, relevance relevant)

**Soru:** Veri sorumlusuna başvurmadan doğrudan Kurula şikâyette bulunulabilir mi?  
**Beklenen:** Hayır, veri sorumlusuna başvuru yolu tüketilmeden şikâyet yoluna gidilemez.  
**Ana hüküm:** beklenen: Hayır, veri sorumlusuna başvuru yolu tüketilmeden şikâyet yoluna gidilemez. / cevap: Evet, Madde 14-2'ye göre başvurmadan doğrudan Kurula şikâyette bulunulabilir.  
**Hakem:** Beklenen cevap, veri sorumlusuna başvuru yolu tüketilmeden doğrudan Kurula şikâyette bulunulamayacağını belirtirken, cevap bu hükmü tersine çeviriyor.

> Evet, Madde 14-2'ye göre başvurmadan doğrudan Kurula şikâyette bulunulabilir. [2]

### kv38 (partial, relevance relevant)

**Soru:** Veri Sorumluları Sicili nedir?  
**Beklenen:** Kurulun gözetiminde Başkanlık tarafından kamuya açık tutulan sicil; veri işleyen gerçek ve tüzel kişiler işlemeden önce kaydolmak zorundadır.  
**Ana hüküm:** beklenen: Kurulun gözetiminde Başkanlık tarafından kamuya açık tutulan sicil; veri işleyen gerçek ve tüzel kişiler işlemeden önce kaydolmak zorundadır. / cevap: Veri Sorumluları Sicili, kişisel verileri işleyen kişilerin veri işleme amaçlarını ve vasıtalarını belirleyen kurumun, kamuya açık olarak tutulan bir kayıtdır. Bu sicil, veri sorumlusu ve veri işleyen kişilerin kaydolmak zorunda kalacakları bilgileri içerir.  
**Hakem:** Cevap ana hükmü doğru bir şekilde ifade etmektedir ancak tam olarak eksik bilgi içeriyor. Örneğin, cevapta 'veri işleyen kişilerin kaydolmak zorunda kalacakları bilgileri içerir' ifadesi veri işleyen kişilerin kaydolma zorunluluğunu tam olarak belirtmemektedir.

> Veri Sorumluları Sicili, kişisel verileri işleyen kişilerin veri işleme amaçlarını ve vasıtalarını belirleyen kurumun, kamuya açık olarak tutulan bir kayıtdır. Bu sicil, veri sorumlusu ve veri işleyen kişilerin kaydolmak zorunda kalacakları bilgileri içerir. [1]

### kv40 (partial, relevance relevant)

**Soru:** Kişisel verilere ilişkin suçlar KVKK'da nasıl düzenlenmiştir?  
**Beklenen:** Türk Ceza Kanununun 135-140. maddelerine atıf yapılır; silme yükümlülüğüne aykırılık TCK 138'e göre cezalandırılır.  
**Ana hüküm:** beklenen: Türk Ceza Kanununun 135-140. maddelerine atıf yapılır; silme yükümlülüğüne aykırılık TCK 138'e göre cezalandırılır. / cevap: Kişisel verilere ilişkin suçlar, 6698 sayılı Kişisel Verilerin Korunması Kanunu'nun Madde 17'sinde düzenlenmiştir.  
**Hakem:** Cevap KVKK'nın 17. maddesini doğru bir şekilde belirtiyor ancak TCK'nin 135-140. maddelerine ve 138. maddesine atıfı eksik.

> Kişisel verilere ilişkin suçlar, 6698 sayılı Kişisel Verilerin Korunması Kanunu'nun Madde 17'sinde düzenlenmiştir.[2]

### kv44 (partial, relevance relevant)

**Soru:** Kişisel Verileri Koruma Kurumunun görevleri nelerdir?  
**Beklenen:** Uygulamaları ve gelişmeleri takip etmek, değerlendirme yapmak, uluslararası işbirliği, mevzuat görüşü vermek, sicili tutmak, eğitim ve bilgilendirme gibi görevler.  
**Ana hüküm:** beklenen: Kişisel Verileri Koruma Kurumunun görevleri uygulamaları ve gelişmeleri takip etmek, değerlendirme yapmak, uluslararası işbirliği, mevzuat görüşü vermek, sicili tutmak, eğitim ve bilgilendirme gibi görevler. / cevap: Kişisel Verileri Koruma Kurumunun görevleri kişisel verilerin uygun şekilde işlenmesini sağlamak, şikayetlerini karara bağlamak, veri sorumluları sicilini tutmak, düzenleyici işlemler yapmak, idari yaptırımlara karar vermek, mevzuat taslakları hakkında görüş bildirmek, stratejik planı ve bütçe teklifini karara bağlamak, performans ve mali durumu raporlamak gibi görevler.  
**Hakem:** Beklenen cevap, Kurum'un genel görevlerini ve faaliyet alanını belirtirken, cevap sadece Kurum'un Kurul'un görevlerini belirtir. Ancak Kurum'un genel görevleri ve faaliyet alanları hakkında bilgi vermez.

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

### kv47 (incorrect, relevance relevant)

**Soru:** Kurul üyeleri nerede yemin eder?  
**Beklenen:** Yargıtay Birinci Başkanlık Kurulu huzurunda.  
**Ana hüküm:** beklenen: Yargıtay Birinci Başkanlık Kurulu huzurunda. / cevap: kurumlarınca yetkili amirlerin huzurunda  
**Hakem:** Beklenen cevap, kurul üyelerinin Yargıtay Birinci Başkanlık Kurulu huzurunda yemin etmesini belirtirken, cevap verilen cevap kurumların yetkili amirlerinin huzurunda yemin etmeyi belirtir.

> Kurul üyeleri, "Asli Devlet Memurluğuna" atandıklarından sonraki en geç bir ay içinde kurumlarınca düzenlenecek merasimle yetkili amirlerin huzurunda yemin ederler. [2]

### kv48 (partial, relevance relevant)

**Soru:** Kurul nasıl toplanır ve karar alır?  
**Beklenen:** Toplantı günlerini Başkan belirler; Başkan dahil en az altı üyeyle toplanır ve üye tam sayısının salt çoğunluğuyla karar alır; çekimser oy kullanılamaz.  
**Ana hüküm:** beklenen: Toplantı günlerini Başkan belirler; Başkan dahil en az altı üyeyle toplanır ve üye tam sayısının salt çoğunluğuyla karar alır; çekimser oy kullanılamaz. / cevap: Kurul, başkan dâhil en az altı üye ile toplanır ve üye tam sayısının salt çoğunluğuyla karar alır.  
**Hakem:** Cevap, kurulun toplanma ve karar alma usulünü doğru bir şekilde belirtiyor ancak toplantı günlerinin başkan tarafından belirlendiği bilgi eksik.

> Kurul, başkan dâhil en az altı üye ile toplanır ve üye tam sayısının salt çoğunluğuyla karar alır. [1]

### kv52 (partial, relevance relevant)

**Soru:** Sağlık verisi özel nitelikli veri midir ve hangi şartlarda işlenebilir?  
**Beklenen:** Evet; açık rıza ile ya da kamu sağlığı, koruyucu hekimlik, teşhis ve tedavi gibi amaçlarla sır saklama yükümlülüğü altındaki kişi veya yetkili kurumlarca işlenebilir.  
**Ana hüküm:** beklenen: Evet; açık rıza ile ya da kamu sağlığı, koruyucu hekimlik, teşhis ve tedavi gibi amaçlarla sır saklama yükümlülüğü altındaki kişi veya yetkili kurumlarca işlenebilir. / cevap: Evet, sağlık verisi özel nitelikli kişisel veridir [1]. Bu verilerin işlenmesi, aşağıdaki şartlardan birinin varlığı hâlinde mümkündür:  
**Hakem:** Cevap, sağlık verisinin özel nitelikli veri olduğunu ve işlenme şartlarını belirtiyor, ancak beklenen cevapta belirtilen 'kamu sağlığı, koruyucu hekimlik, teşhis ve tedavi gibi amaçlarla' şartı eksik.

> Evet, sağlık verisi özel nitelikli kişisel veridir [1]. Bu verilerin işlenmesi, aşağıdaki şartlardan birinin varlığı hâlinde mümkündür:
> 
> - Açık rızasının olması [2].
> - Kanunlarda açıkça öngörülmesi.
> - Fiili imkânsızlık nedeniyle rızasını açıklayamayacak durumda bulunan veya rızasına hukuki geçerlilik tanınmayan kişinin, kendisinin ya da bir başkasının hayatı veya beden bütünlüğünün korunması için zorunlu olması.
> - Sır saklama yükümlülüğü altında bulunan kişiler veya yetkili kurum ve kuruluşlarca, kamu sağlığının korunması, koruyucu hekimlik, tıbbi teşhis, tedavi ve bakım hizmetlerinin yürütülmesi ile sağlık hizmetlerinin planlanması, yönetimi ve finansmanı amacına gerekli olması.
> - İstihdam, iş sağlığı ve güvenliği, sosyal güvenlik, sosyal hizmetler ve sosyal yardım alanlarındaki hukuki yükümlülüklerin yerine getirilmesi için zorunlu olması.
> - Siyasi, felsefi, dini veya sendikal amaçlarla kurulan vakıf, dernek ve diğer kâr, sosyal hizmetler ve sosyal yardım alanlarındaki hukuki yükümlülüklerin yerine getirilmesi için zorunlu olması.

### kv53 (partial, relevance relevant)

**Soru:** Hakkımdaki verilerin silinmesini kimden ve nasıl isteyebilirim?  
**Beklenen:** Veri sorumlusuna yazılı olarak veya Kurulun belirlediği yöntemlerle başvurarak; silme talebi 11. maddedeki haklardandır.  
**Ana hüküm:** beklenen: Veri sorumlusuna başvurarak; silme talebi 11. maddedeki haklardandır. / cevap: Kişisel verilerin silinmesini istemek için veri sorumlusu ile başvurarak yapabilirsiniz.  
**Hakem:** Cevap, ana hükmü doğru olarak verdi ancak 11. maddenin tamamı değil, sadece e) bendini belirtmedi.

> Kişisel verilerin silinmesini istemek için veri sorumlusu ile başvurarak e) bendinde belirtilen şartlar çerçevesinde yapabilirsiniz [2]. Bu başvurunun yapımına ilişkin detaylar ve süreç hakkında daha fazla bilgi almak için veri sorumlusu ile iletişime geçebilirsiniz.

### dm04 (incorrect, relevance relevant)

**Soru:** Göreve yeni başlayan aday memurun ilk aylığı ne zaman ödenir?  
**Beklenen:** Gün hesabıyla ay sonunda.  
**Ana hüküm:** beklenen: Göreve başlamada ilk aylık, gün hesabiyle ay sonunda ödenir. / cevap: Göreve yeni başlayan aday memurun ilk aylığı, göreve başladıkları günde gün hesabiyle ay sonunda ödenir.  
**Hakem:** Beklenen cevap, göreve başlamış memurların ilk aylığının gün hesaplarıyla ay sonunda ödenmesini belirtirken, cevap bu tarihin 'göreve başladıkları günde' olduğunu yanlışça belirtmektedir.

> Göreve yeni başlayan aday memurun ilk aylığı, göreve başladıkları günde gün hesabiyle ay sonunda ödenir. [1]

### dm05 (partial, relevance relevant)

**Soru:** Memura hastalık nedeniyle en çok ne kadar izin verilebilir?  
**Beklenen:** Uzun süreli tedavi gerektiren hastalıklarda 18 aya, diğer hastalıklarda 12 aya kadar.  
**Ana hüküm:** beklenen: Memura, uzun süreli tedavi gerektiren hastalıklarda 18 aya, diğer hastalıklarda 12 aya kadar izin verilebilir. / cevap: Memura hastalık nedeniyle en çok onsekiz aya kadar izin verilebilir.  
**Hakem:** Cevap, uzun süreli tedavi gerektiren hastalıklarda 18 aya izin verilebileceğini doğru olarak belirtiyor, ancak diğer hastalıklarda 12 aya izin verilebileceğini belirtmiyor.

> Memura hastalık nedeniyle en çok onsekiz aya kadar izin verilebilir. [1]

### dm06 (incorrect, relevance relevant)

**Soru:** Memur tüketim kooperatifinin yönetim kurulunda görev alabilir mi?  
**Beklenen:** Evet; üyesi olduğu yapı, kalkınma ve tüketim kooperatiflerinin yönetim ve denetim kurulu üyelikleri yasağın dışındadır.  
**Ana hüküm:** beklenen: Memurlar, üyesi oldukları yapı, kalkınma ve tüketim kooperatiflerinin yönetim ve denetim kurulları üyelikleri yasağın dışındadır. / cevap: Memurlar, ticari faaliyetlere ve mesleki faaliyetlere katılmalarını yasaklıyor. Tüketim kooperatifinin yönetim kurulu ticari bir faaliyet grubuna dahildir. Bu nedenle, memur tüketim kooperatifinin yönetim kurulunda görev alamaz.  
**Hakem:** Cevap, memurların ticari faaliyetlere ve mesleki faaliyetlere katılmasını yasakladığını belirtiyor ancak, sorunun doğru cevabı memurların üyesi oldukları yapı, kalkınma ve tüketim kooperatiflerinin yönetim ve denetim kurulları üyelikleri yasağın dışındadır.

> [1] 
> 
> Bu soru cevaplanırken, Madde 28'deki yasaklar göz önünde bulundurulmalıdır. Madde 28, memurların ticari faaliyetlere ve mesleki faaliyetlere katılmalarını yasaklıyor. Tüketim kooperatifinin yönetim kurulu ticari bir faaliyet grubuna dahildir. Bu nedenle, memur tüketim kooperatifinin yönetim kurulunda görev alamaz.

### dm07 (partial, relevance relevant)

**Soru:** Memurlar ticaret yapabilir mi?  
**Beklenen:** Hayır; tacir veya esnaf sayılmalarını gerektiren faaliyette bulunamaz, ticari mümessil, kolektif şirkette ortak veya komandite ortak olamazlar.  
**Ana hüküm:** beklenen: Hayır; tacir veya esnaf sayılmalarını gerektiren faaliyette bulunamaz, ticari mümessil, kolektif şirkette ortak veya komandite ortak olamazlar. / cevap: Memurlar ticaret yapamazlar. Bu yasaktan bahsetmektedir: [1] Madde 28.  
**Hakem:** Cevap, memurların ticaret yapamayacakları konusunda doğru bir hüküm veriyor ancak beklenen cevapta belirtilen ek kısıtlamalar (mesleki faaliyetler, serbest meslek icatları vb.) eksik.

> Memurlar ticaret yapamazlar. Bu yasaktan bahsetmektedir: [1] Madde 28.

### dm09 (partial, relevance relevant)

**Soru:** Memurlara başarı belgesini kim verir?  
**Beklenen:** Merkezde bağlı veya ilgili bakan, illerde valiler, ilçelerde kaymakamlar.  
**Ana hüküm:** beklenen: Merkezde bağlı veya ilgili bakan, illerde valiler, ilçelerde kaymakamlar tarafından başarı belgesi verilebilir. / cevap: Memurlara başarı belgesini veren kişi veya kurum, görevli oldukları kurumlarda valiler, kaymakamlar veya Türk Silahlı Kuvvetlerinde Millî Savunma Bakanı tarafından verilebilir.  
**Hakem:** Cevap, genel olarak doğru ancak "merkezde bağlı veya ilgili bakan" ifadesini "görevli oldukları kurumlarda valiler" olarak yanlış ifade etti.

> Memurlara başarı belgesini veren kişi veya kurum, görevli oldukları kurumlarda valiler, kaymakamlar veya Türk Silahlı Kuvvetlerinde Millî Savunma Bakanı tarafından verilebilir [1].

### dm10 (partial, relevance relevant)

**Soru:** Hiç disiplin cezası almayan memura ek kademe ilerlemesi uygulanır mı?  
**Beklenen:** Evet, son sekiz yıl içinde disiplin cezası almayan memura bir kademe ilerlemesi uygulanır.  
**Ana hüküm:** beklenen: Son sekiz yıl içinde herhangi bir disiplin cezası almayan memurlara, aylık derecelerinin yükseltilmesinde dikkate alınmak üzere bir kademe ilerlemesi uygulanır. / cevap: Son sekiz yıl içinde herhangi bir disiplin cezası almayan memurlara, aylık derecelerinin yükseltilmesinde dikkate alınmak üzere bir kademe ilerlemesi uygulanabilir.  
**Hakem:** Cevap, genel olarak doğru bir hüküm veriyor ancak 'son sekiz yıl içinde' kısımları eksik.

> Evet, hiçbir disiplin cezası almamış memura aylık derecelerinin yükseltilmesinde dikkate alınan ek kademe ilerlemesi uygulanabilir. Bu durum [1] madde 72 numaralı tarafından belirlenmiştir.

### dm16 (partial, relevance relevant)

**Soru:** Memurun derece yükselmesi için hangi şartlar aranır?  
**Beklenen:** Üst dereceden boş kadro, derecesinde en az 3 yıl ve 3. kademede 1 yıl bulunma, kadronun gerektirdiği nitelikler.  
**Ana hüküm:** beklenen: Üst derecelerden boş bir kadronun, derecesi içinde en az 3 yıl ve bu derecenin 3. kademesinde 1 yıl bulunmuş, kadronun tahsis edildiği görev için öngörülen nitelikleri elde etmiş olması şarttır. / cevap: Memurun derece yükselmesi için üst derecelerden boş bir kadronun, derecesi içinde en az 3 yıl ve bu derecenin 3 üncü kademesinde 1 yıl bulunmuş, kadronun tahsis edildiği görev için öngörülen nitelikleri elde etmiş olması şarttır.  
**Hakem:** Cevap ana hükümü doğru şekilde veriyor ancak ek süre şartı (1. derece kadrolardan en az 12 yıl, 1. ve 2. derece kadrolardan 5300 ve daha düşük ek göstergelerden en az 10 yıl, 3. ve 4. derece kadrolardan en az 8 yıl hizmetinin bulunması ve yükseköğrenim görmüş olması) eksik.

> Memurun derece yükselmesi için aşağıdaki şartlar aranır:
> 
> - Üst derecelerden boş bir kadronun bulunması [1]
> - Derecesi içinde en az 3 yıl ve bu derecenin 3 üncü kademesinde 1 yıl bulunması [1]
> - Kadronun tahsis edildiği görev için öngörülen nitelikleri elde etmesi [1]
> - 1. derece kadrolardan en az 12 yıl, 1. ve 2. derece kadrolardan 5300 ve daha düşük ek göstergelerden en az 10 yıl, 3. ve 4. derece kadrolardan en az 8 yıl hizmetinin bulunması ve yükseköğrenim görmüş olması [1]
> - Atandıkları kadro aylıkları, başka görevlere atanma halinde kazanılmış hak sayılmaması [1]
> 
> Sağlanan mevzuat metinlerinde bu sorunun cevabı bulunamadı.

### dm17 (partial, relevance relevant)

**Soru:** Memura konusu suç olan bir emir verilirse ne yapmalıdır?  
**Beklenen:** Konusu suç teşkil eden emir hiçbir suretle yerine getirilmez; yerine getiren sorumluluktan kurtulamaz.  
**Ana hüküm:** beklenen: Konusu suç teşkil eden emir hiçbir suretle yerine getirilmez; yerine getiren sorumluluktan kurtulamaz. / cevap: Memur, amirinden aldığı emrin, Anayasa, kanun, Cumhurbaşkanlığı kararnamesi ve yönetmelik hükümlerine aykırı görürse, yerine getirmez ve bu aykırılığı o emri verene bildirir.  
**Hakem:** Cevap, sorunun sorduğu ana hükmü tam olarak vermedi, ancak doğru bir bilgi içeriyor. Soru 'konusu suç olan bir emir' için belirli bir eylemi sordu, ancak cevap genel bir emir aykırılığı durumunu açıkladı.

> Memur, amirinden aldığı emrin, Anayasa, kanun, Cumhurbaşkanlığı kararnamesi ve yönetmelik hükümlerine aykırı görürse, yerine getirmez ve bu aykırılığı o emri verene bildirir. [1]

### dm19 (partial, relevance relevant)

**Soru:** Memur görevden ayrıldıktan sonra kamu hizmetine ilişkin gizli bilgileri açıklayabilir mi, açıklarsa cezası nedir?  
**Beklenen:** Yetkili bakanın yazılı izni olmadıkça ayrılmış olsa bile açıklayamaz; yasağa aykırılık Devlet memurluğundan çıkarma cezası gerektirir.  
**Ana hüküm:** beklenen: Yetkili bakanın yazılı izni olmadıkça ayrılmış olsa bile açıklayamaz; yasağa aykırılık Devlet memurluğundan çıkarma cezası gerektirir. / cevap: Hayır, memur görevden ayrıldıktan sonra kamu hizmetine ilişkin gizli bilgileri açıklayamaz. Bu durumda yetkili bakanın yazılı izni olmadıkça açıklamaları yasaktır [1]. Eğer memur gizli bilgileri açıklarsa, disiplin cezası verilmesine sebep olabilir. Özellikle Madde 125 halleri içinde belirtilen 'yetki almadan gizli bilgileri açıklamak' cezasını gerektiren bir fiil olabilir [1][4].  
**Hakem:** Cevap, ana hükmü doğru olarak veriyor ancak cezayı tam olarak belirtmiyor. CEVAP, cezayı 'disiplin cezası' olarak sınıflandırırken BEKLENEN CEVAP 'Devlet memurluğundan çıkarma cezası' olarak belirtiyor.

> Hayır, memur görevden ayrıldıktan sonra kamu hizmetine ilişkin gizli bilgileri açıklayamaz. Bu durumda yetkili bakanın yazılı izni olmadıkça açıklamaları yasaktır [1].
> 
> Eğer memur gizli bilgileri açıklarsa, disiplin cezası verilmesine sebep olabilir. Özellikle Madde 125 halleri içinde belirtilen "yetki almadan gizli bilgileri açıklamak" cezasını gerektiren bir fiil olabilir [1][4].

### dm23 (incorrect, relevance relevant)

**Soru:** Devlete ait araç ve gereçleri özel işinde kullanan memura hangi ceza verilir?  
**Beklenen:** Kınama.  
**Ana hüküm:** beklenen: Kınama. / cevap: Aylıktan kesme cezasına mal olur.  
**Hakem:** Beklenen cevap 'kınama' olmalıken cevap 'aylıktan kesme cezasına mal olur' olarak yanlış ceza türünü belirtmiştir.

> Devlete ait araç ve gereçleri özel işlerinde kullanmak, Madde 125'e göre aylıktan kesme cezasına mal olur. [2]

### dm24 (incorrect, relevance relevant)

**Soru:** İş arkadaşına söz veya hareketle sataşan memura hangi disiplin cezası verilir?  
**Beklenen:** Kınama.  
**Ana hüküm:** beklenen: Kınama. / cevap: Aylıktan kesme cezası verilebilir.  
**Hakem:** Beklenen cevap kınama cezasını belirtirken, cevap aylıktan kesme cezasını belirtir. Bu iki hüküm birbirine uymaz.

> İş arkadaşına söz veya hareketle sataşan memura disiplin cezası verilmesi için Madde 125 A h) ve Madde 125 D h) paragraflarına bakılmalıdır.
> 
> Madde 125 A h) [1] paragrafına göre:
> 
> "Yetkili olmadığı halde basına, haber ajanslarına veya radyo ve televizyon kurumlarına bilgi veya demeç vermek."
> 
> Madde 125 D h) [1] paragrafına göre:
> 
> "İş arkadaşlarına ve iş sahiplerine söz veya hareketle sataşmak,"
> 
> Bu iki paragraf, iş arkadaşına söz veya hareketle sataşan memura uygulanabilecek disiplin cezalarını belirtmektedir. Ancak en doğrudan uygulanabilecek ceza, Madde 125 D h) paragrafına göre aylıktan kesme cezasıdır.
> 
> Cevap: İş arkadaşına söz veya hareketle sataşan memura aylıktan kesme cezası verilebilir. [1]

### dm25 (incorrect, relevance partial)

**Soru:** Gerçeğe aykırı rapor ve belge düzenleyen memura hangi ceza verilir?  
**Beklenen:** Kademe ilerlemesinin durdurulması.  
**Ana hüküm:** beklenen: Kademe ilerlemesinin durdurulması. / cevap: Uyarma cezası verilir.  
**Hakem:** Beklenen ceza 'kademe ilerlemesinin durdurulması' olmasına rağmen cevap 'uyarma' cezasını veriyor. Bu ceza, sorunun belirttiği 'gerçeğe aykırı rapor ve belge düzenleyen' duruma uygun değil.

> Uyarma cezası verilir. [1] Görev ve davranışlarında daha dikkatli olması gerektiğinin yazı ile bildirilmesidir. Bu durum, verilen emir ve görevlerin yerine getirilmesi, görev mahallinde kurumlarca belirlenen usul ve esasların yerine getirilmesi, görevle ilgili resmi belge, araç ve gereçlerin korunması, kullanılması ve bakımında kayıtsızlık göstermek veya düzensiz davranmak gibi durumlara denktir.

### dm26 (partial, relevance relevant)

**Soru:** Atandığı göreve süresinde başlamayan kişi kaç yıl memur olarak istihdam edilemez?  
**Beklenen:** Ataması iptal edilir ve 1 yıl süreyle Devlet memuru olarak istihdam edilemez.  
**Ana hüküm:** beklenen: Ataması iptal edilir ve 1 yıl süreyle Devlet memuru olarak istihdam edilemez. / cevap: 62. maddede belirtilen süre içinde işe başlamayan kişi 1 yıl süreyle Devlet memuru olarak istihdam edilemez.  
**Hakem:** Cevap, sorunun sorduğu ana hükmü doğru şekilde verdi ancak atamanın iptal edileceğini belirtmedi.

> 62. maddede belirtilen süre içinde işe başlamayan kişi 1 yıl süreyle Devlet memuru olarak istihdam edilemez. [2]

### dm28 (incorrect, relevance relevant)

**Soru:** Memurluğa giriş, ilerleme ve görevin sona ermesi 657'de hangi ilkeye dayandırılmıştır?  
**Beklenen:** Liyakat ilkesi.  
**Ana hüküm:** beklenen: Liyakat ilkesi. / cevap: Memurluğa giriş, ilerleme ve görevin sona ermesi konularında kullanılan temel ilke "işgücü ve yeteneklerin en uygun şekilde kullanılması" ilkesine dayanmaktadır.  
**Hakem:** BEKLENEN CEVAP 'liyakat ilkesi' olarak belirtilirken, CEVAP 'işgücü ve yeteneklerin en uygun şekilde kullanılması' ilkesine dayandığını belirtmektedir. Bu iki hükmü karşılaştırmak gerekirse, CEVAP BEKLENEN CEVAP ile uyuşmuyor.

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

### dm29 (partial, relevance relevant)

**Soru:** Memurlara hangi görevler ikinci görev olarak verilebilir?  
**Beklenen:** Özel kanunlarla öngörülen sürekli hizmetler ile tabiplik, diş tabipliği, eczacılık, avukatlık gibi mesleki görevler; tabiplere sağlık müdürlüğü, öğretmenlere okul müdürlüğü gibi görevler.  
**Ana hüküm:** beklenen: Memurlara, özel kanunlarla öngörülen sürekli hizmetler ve tabiplik, diş tabipliği, eczacılık, avukatlık gibi mesleki görevler; tabiplere sağlık müdürlüğü, öğretmenlere okul müdürlüğü gibi görevler ikinci görev olarak verilebilir. / cevap: Memurlara, esas görevlerinin yanında belirli ikinci görevler verilebilir.  
**Hakem:** Cevap, memurlara ikinci görev verilebilirliği hakkındaki genel hükmü doğru verdi ancak belirli görevlerin listesi eksik.

> Memurlara, esas görevlerinin yanında aşağıdaki görevler ikinci görev olarak verilebilir:
> 
> a) Tabiplere: il ve ilçe sağlık müdürlüğü, il sağlık müdür yardımcılığı, halk sağlığı müdürlüğü, halk sağlığı müdür yardımcılığı, sağlık grup başkanlığı, baştabiplik, baştabip yardımcılığı ile il sağlık ve halk sağlığı müdürlüklerinde ilgili mevzuatı uyarınca tabipler tarafından yürütülmesi öngörülen şube müdürlükleri [2].
> 
> b) Diş hekimlerine ve veterinerlere: meslekleri ile ilgili baştabiplik [2].
> 
> c) Öğretmenlere: okul ve enstitü müdürlüğü, başyardımcılığı ve yardımcılığı görevleri [2].
> 
> Sağlanan mevzuat metinlerinde bu sorunun cevabı bulunamadı.

### dm31 (partial, relevance relevant)

**Soru:** 657'ye göre geçici personel kimdir?  
**Beklenen:** Bir yıldan az süreli veya mevsimlik hizmetlerde sözleşmeyle çalıştırılan ve işçi sayılmayan kimseler.  
**Ana hüküm:** beklenen: Geçici personel, bir yıldan az süreli veya mevsimlik hizmetlerde sözleşmeyle çalıştırılan ve işçi sayılmayan kimseler. / cevap: 657 Devlet Memurları Kanunu'nda geçici personel terimi genel olarak belirli süreler için atanan personelleri kapsar.  
**Hakem:** Cevap, geçici personeli tanımlamak için genel bir ifade kullanıyor ancak belirli süre ve sözleşme koşullarını belirtmiyor.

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

### dm32 (partial, relevance relevant)

**Soru:** Devlet memurluğu hangi hallerde sona erer?  
**Beklenen:** Memurluktan çıkarılma, memurluk şartlarının kaybı, çekilme, emeklilik ve ölüm.  
**Ana hüküm:** beklenen: Memurluktan çıkarılma, memurluk şartlarının kaybı, çekilme, emeklilik ve ölüm. / cevap: a) Bu kanun hükümlerine göre memurluktan çıkarılması;
b) Memurluğa alınma şartlarından herhangi birini taşımadığının sonradan anlaşılması veya memurlukları sırasında bu şartlardan herhangi birini kaybetmesi;
c) Memurluktan çekilmesi;
ç) İstek, yaş haddi, malûllük (…)160 sebeplerinden biri ile emekliye ayrılması;
d) Ölümü.  
**Hakem:** Beklenen cevap, memurluğun sona erme hallerini belirtirken, cevap bu halleri belirtir ancak "memurluk şartlarının kaybı" yerine "memurluğa alınma şartlarından herhangi birini taşımadığının sonradan anlaşılması veya memurlukları sırasında bu şartlardan herhangi birini kaybetmesi" ifadesini kullanır.

> Devlet memurluğunun sona erme halleri, 657 Devlet Memurları Kanunu'nun Madde 98'sine göre şunlardır:
> 
> a) Bu kanun hükümlerine göre memurluktan çıkarılması;
> b) Memurluğa alınma şartlarından herhangi birini taşımadığının sonradan anlaşılması veya memurlukları sırasında bu şartlardan herhangi birini kaybetmesi;
> c) Memurluktan çekilmesi;
> ç) İstek, yaş haddi, malûllük (…)160 sebeplerinden biri ile emekliye ayrılması;
> d) Ölümü. [1]

### dm33 (partial, relevance relevant)

**Soru:** Radyoaktif ışınla çalışan memura ek izin verilir mi?  
**Beklenen:** Her yıl yıllık iznine ilaveten bir aylık sağlık izni verilir.  
**Ana hüküm:** beklenen: Her yıl yıllık iznine ilaveten bir aylık sağlık izni verilir. / cevap: Evet, radyoaktif ışınla çalışan memura ek bir aylık sağlık izni verilir.  
**Hakem:** Cevap, sorunun ana kısmını doğru olarak yanıtladı ancak ek bilgi eksik.

> Evet, radyoaktif ışınla çalışan memura ek bir aylık sağlık izni verilir. [3]

### dm34 (partial, relevance relevant)

**Soru:** Devlet memurları greve katılabilir mi?  
**Beklenen:** Hayır; grev kararı, tertibi, propagandası ve greve katılmak yasaktır.  
**Ana hüküm:** beklenen: Hayır; grev kararı, tertibi, propagandası ve greve katılmak yasaktır. / cevap: Devlet memurları greve katılamazlar.  
**Hakem:** Beklenen hükmün tamamı verilmemiştir, ancak cevap greve katılma yasağını doğru bir şekilde belirtmiştir.

> Devlet memurları greve katılamazlar. Bu yasağın nedeni, Madde 27'de belirtilmiştir: [1]

### dm35 (partial, relevance relevant)

**Soru:** Devlet memurları siyasi partiye üye olabilir mi?  
**Beklenen:** Hayır, siyasi partiye üye olamazlar ve siyasi-ideolojik beyanda bulunamazlar.  
**Ana hüküm:** beklenen: Hayır, siyasi partiye üye olamazlar ve siyasi-ideolojik beyanda bulunamazlar. / cevap: Hayır, devlet memurları siyasi partiye üye olamazlar.  
**Hakem:** Beklenen cevap, sadece üyelik yasakını değil, siyasi-ideolojik beyan yasakını da içerirken, cevap sadece üyelik yasakını belirtiyor.

> Hayır, devlet memurları siyasi partiye üye olamazlar. Bu madde 7'de belirtilmiştir: [1]

### dm38 (partial, relevance relevant)

**Soru:** Memurun yıllık izni kaç gündür?  
**Beklenen:** Hizmeti 1-10 yıl olanlara 20 gün, 10 yıldan fazla olanlara 30 gün; zorunlu hallerde ikişer gün yol izni eklenebilir.  
**Ana hüküm:** beklenen: Hizmeti 1-10 yıl olanlara 20 gün, 10 yıldan fazla olanlara 30 gün; zorunlu hallerde ikişer gün yol izni eklenebilir. / cevap: Hizmeti 10 yıldan fazla olanlar için 30 gündür.  
**Hakem:** Cevap, hizmet süresine göre yıllık izin süresini doğru veriyor ancak zorunlu hallerde ek izin hakkını ve 1-10 yıl hizmet süresi için izin süresini belirtmiyor.

> Devlet memurlarının yıllık izin süresi, hizmeti 10 yıldan fazla olanlar için 30 gündür [1].

### dm40 (partial, relevance relevant)

**Soru:** Kadın memura ne kadar analık izni verilir?  
**Beklenen:** Doğumdan önce sekiz, sonra on altı hafta olmak üzere toplam yirmi dört hafta; çoğul gebelikte doğum öncesine iki hafta eklenir.  
**Ana hüküm:** beklenen: Doğumdan önce sekiz, sonra on altı hafta olmak üzere toplam yirmi dört hafta; çoğul gebelikte doğum öncesine iki hafta eklenir. / cevap: Doğumdan önce sekiz, doğumdan sonra onaltı hafta olmak üzere toplam yirmidört hafta süreyle analık izni verilir.  
**Hakem:** Cevap, ana hükmü doğru bir şekilde verdi ancak çoğul gebelik durumunu ve doğum sonrası analık izinin ek süreleri hakkında bilgi vermedi.

> Kadın memura doğumdan önce sekiz, doğumdan sonra onaltı hafta olmak üzere toplam yirmidört hafta süreyle analık izni verilir. [1]

### dm41 (incorrect, relevance relevant)

**Soru:** Eşi doğum yapan memura kaç gün babalık izni verilir?  
**Beklenen:** İsteği üzerine on gün.  
**Ana hüküm:** beklenen: İsteği üzerine on gün / cevap: Eşinin doğum tarihinden itibaren yirmidört gün izin verilebilir  
**Hakem:** Beklenen cevap 'isteği üzerine on gün' olmasına rağmen, cevap 'eşinin doğum tarihinden itibaren yirmidört gün izin verilebilir' olarak yanlış bir süre belirtmiştir.

> Babalık izni verilme süresi, eşi doğum yapan memurun durumuna göre değişkenlik gösterir. Eşinin doğum tarihinden itibaren yirmidört gün izin verilebilir [2, MADDE 108 B].

### dm43 (partial, relevance relevant)

**Soru:** Memura başka mazeretler için ne kadar izin verilebilir?  
**Beklenen:** Yılda toptan veya bölümler halinde on gün; zaruret halinde on gün daha verilebilir ve bu ikinci izin yıllık izinden düşülür.  
**Ana hüküm:** beklenen: Yılda toptan veya bölümler halinde on gün; zaruret halinde on gün daha verilebilir ve bu ikinci izin yıllık izinden düşülür. / cevap: Memura, başka mazeretler için toplam on gün izin verilebilir. Bu izin, mazeret sebebiyle verilen izinlerin sonunda verilebilir ve ikinci kez verildiğinde yıllık izinden düşülür.  
**Hakem:** Cevap, genel izin süresini doğru veriyor ancak zaruret durumunda ek izin hakkını belirtmiyor.

> Memura, başka mazeretler için toplam on gün izin verilebilir. Bu izin, mazeret sebebiyle verilen izinlerin sonunda verilebilir ve ikinci kez verildiğinde yıllık izinden düşülür.[5]

## Desteklenmeyen atıflar

- **kv05** [K2]: KVKK'nın madde 27 belirli istisna durumlarını içerir.
- **kv12** [K3]: Kişisel verilerin anonim hale getirilmesi, Kişisel Verileri Koruma Kanunu'nda tanımlanmış bir kavramdır.
- **kv12** [K3]: Ancak, mevcut metinlerde bu kavramın tam tanımlaması bulunmamaktadır.
- **kv17** [K2], [K4]: Veri işlenmesinin, kanunun veri sorumlularının meşru menfaatlerini koruması için gerekli olduğuna dayanması.
- **kv22** [K10]: Veri sorumlusunun aydınlatma yükümlülüğü, 6698 sayılı Kişisel Veriler Korunması Kanunu'nun MADDE 10 kapsamında belirtilen bilgileri ile ilgilidir.
- **kv22** [K10]: Veri sorumlusunun aydınlatma yükümlülüğü, 10. maddenin belirtilen bilgileri ile yerine getirilmelidir.
- **kv22** [K18]: 10. maddenin belirtilen bilgileri yerine getirmeyenler için idari para cezalarına tabi tutulmuştur.
- **kv31** [K2]: Evet, Madde 14-2'ye göre başvurmadan doğrudan Kurula şikâyette bulunulabilir.
- **kv35** [K4]: Şikâyet üzerine Kurul, talebi inceleyerek ilgililere bir cevap verir. Şikâyet tarihinden itibaren altmış gün içinde cevap verilmezse talep reddedilmiş sayılır.
- **kv44** [K22]: Kişisel verilerin, temel hak ve özgürlüklere uygun şekilde işlenmesini sağlamak.
- **kv44** [K22]: Şikâyet üzerine veya ihlal iddiasını öğrenmesi durumunda resen görev alanına giren konularda kişisel verilerin kanunlara uygun olarak işlenip işlenmediğini incelemek ve gerektiğinde bu konuda geçici önlemler almak.
- **kv44** [K22]: Veri Sorumluları Sicilinin tutulmasını sağlamak.
- **kv44** [K22]: Kurulun görev alanı ile Kurumun işleyişine ilişkin konularda gerekli düzenleyici işlemler yapmak.
- **kv44** [K22]: Veri güvenliğine ilişkin yükümlülükleri belirlemek amacıyla düzenleyici işlem yapmak.
- **kv44** [K22]: Veri sorumlusunun ve temsilcisinin görev, yetki ve sorumluluklarına ilişkin düzenleyici işlem yapmak.
- **kv44** [K22]: Bu Kanunda öngörülen idari yaptırımlara karar vermek.
- **kv44** [K22]: Diğer kurum ve kuruluşlarca hazırlanan ve kişisel verilere ilişkin hüküm içeren mevzuat taslakları hakkında görüş bildirmek.
- **kv44** [K22]: Kurumun stratejik planını karara bağlamak, amaç ve hedeflerini, hizmet kalite standartlarını ve performans kriterlerini belirlemek.
- **kv44** [K22]: Kurumun stratejik planı ile amaç ve hedeflerine uygun olarak hazırlanan bütçe teklifini görüşmek ve karara bağlamak.
- **kv44** [K22]: Kurumun performansı, mali durumu, yıllık faaliyetleri ve ihtiyaç duyulan konular hakkında rapor hazırlamak.
- **kv47** [K2]: Kurul üyeleri, 'Asli Devlet Memurluğuna' atandıklarından sonraki en geç bir ay içinde kurumlarınca yetkili amirlerin huzurunda yemin ederler.
- **dm04** [K1]: Göreve yeni başlayan aday memurun ilk aylığı, göreve başladıkları günde gün hesabiyle ay sonunda ödenir.
- **dm06** [K1]: Tüketim kooperatifinin yönetim kurulu ticari bir faaliyet grubuna dahildir.
- **dm23** [K2]: Devlete ait araç ve gereçleri özel işlerinde kullanmak, Madde 125'e göre aylıktan kesme cezasına mal olur.
- **dm24** [K1]: İş arkadaşına söz veya hareketle sataşan memura aylıktan kesme cezası verilebilir.
- **dm24** [K1]: İş arkadaşlarına ve iş sahiplerine söz veya hareketle sataşmak iş arkadaşına söz veya hareketle sataşan memura uygulanabilir.
- **dm25** [K1]: Uyarma cezası verilir.
- **dm33** [K3]: Evet, radyoaktif ışınla çalışan memura ek bir aylık sağlık izni verilir.
- **dm41** [K2]: Eşinin doğum tarihinden itibaren yirmidört gün izin verilebilir

## Elle kontrol (human evaluation, 10 karar)

Katmanlı örnek: incorrect, partial ve correct kararlardan sırayla (seed 7); önceki elle kontroldeki sorular hariç (0 soru). Her satırda correctness ve relevance kararına katılıp katılmadığını işaretle: `[x]` katılıyorum, `[ ]` katılmıyorum (doğru etiketi ve nedenini yaz).

- [ ] **kv31** hakem: **incorrect**, relevance **relevant**, faithfulness 1.00, citation precision 0.00. Soru: Veri sorumlusuna başvurmadan doğrudan Kurula şikâyette bulunulabilir mi? / Beklenen: Hayır, veri sorumlusuna başvuru yolu tüketilmeden şikâyet yoluna gidilemez.
  - Ana hüküm: beklenen: Hayır, veri sorumlusuna başvuru yolu tüketilmeden şikâyet yoluna gidilemez. / cevap: Evet, Madde 14-2'ye göre başvurmadan doğrudan Kurula şikâyette bulunulabilir.
  - Cevap: Evet, Madde 14-2'ye göre başvurmadan doğrudan Kurula şikâyette bulunulabilir. [2]
  - Hakem gerekçesi: Beklenen cevap, veri sorumlusuna başvuru yolu tüketilmeden doğrudan Kurula şikâyette bulunulamayacağını belirtirken, cevap bu hükmü tersine çeviriyor.
- [ ] **dm31** hakem: **partial**, relevance **relevant**, faithfulness 1.00, citation precision 1.00. Soru: 657'ye göre geçici personel kimdir? / Beklenen: Bir yıldan az süreli veya mevsimlik hizmetlerde sözleşmeyle çalıştırılan ve işçi sayılmayan kimseler.
  - Ana hüküm: beklenen: Geçici personel, bir yıldan az süreli veya mevsimlik hizmetlerde sözleşmeyle çalıştırılan ve işçi sayılmayan kimseler. / cevap: 657 Devlet Memurları Kanunu'nda geçici personel terimi genel olarak belirli süreler için atanan personelleri kapsar.
  - Cevap: 657 Devlet Memurları Kanunu'nda geçici personel terimi genel olarak şu grupları kapsar:  1. Geçici görevliler: Genel olarak belirli bir süre için atanan personeller.  2. Sürekli görevli yurt dışında çalışan memurlar: Bu memurların aylıklarının hesaplanmasında özel dikkat edilmesi gereken durumlar.  3. İstisnai memuriyet kadrolarında olanlar: Belirli durumlarda özel kurumlar veya görevlerde çalışan personeller.  4. Sonsuz izinli cami görevlileri: Cami görevlilerinin özel durumu.  5. Hakimler, hakim yardımcıları, savcılar, savcı yardımcıları, Danıştay ve Sayıştay meslek mensupları: Bu mesleklerd
  - Hakem gerekçesi: Cevap, geçici personeli tanımlamak için genel bir ifade kullanıyor ancak belirli süre ve sözleşme koşullarını belirtmiyor.
- [ ] **kv50** hakem: **correct**, relevance **relevant**, faithfulness 1.00, citation precision 1.00. Soru: Kanunun yayımından önce işlenmiş kişisel veriler için geçiş süresi var mıdır? / Beklenen: Evet; yayımdan itibaren iki yıl içinde Kanuna uygun hale getirilir, alınmış rızalar bir yıl içinde aksine irade beyan edilmezse hukuka uygun sayılır.
  - Ana hüküm: beklenen: Kanunun yayımı tarihinden önce işlenmiş kişisel veriler, yayımı tarihinden itibaren iki yıl içinde bu Kanun hükümlerine uygun hâle getirilir. Bu süre sonunda, Kanun hükümlerine aykırı olduğu tespit edilen kişisel veriler derhâl silinir, yok edilir veya anonim hâle getirilir. / cevap: Kanunun yayımı tarihinden önce işlenmiş kişisel veriler için geçiş süresi var. Kanunun yayımı tarihinden önce işlenmiş kişisel veriler, yayımı tarihinden itibaren iki yıl içinde bu Kanun hükümlerine uygun hâle getirilir.
  - Cevap: Evet, Kanunun yayımından önce işlenmiş kişisel veriler için geçiş süresi var. [3] madde 3(3) paragrafına göre, Kanunun yayımı tarihinden önce işlenmiş kişisel veriler, yayımı tarihinden itibaren iki yıl içinde bu Kanun hükümlerine uygun hâle getirilir. Bu süre sonunda, Kanun hükümlerine aykırı olduğu tespit edilen kişisel veriler derhâl silinir, yok edilir veya anonim hâle getirilir.
  - Hakem gerekçesi: Cevap, sorunun sorduğu ana hükmü doğru bir şekilde verdi ve geçiş süresini doğru şekilde belirtti.
- [ ] **kv12** hakem: **incorrect**, relevance **partial**, faithfulness 0.50, citation precision 0.00. Soru: Kişisel verilerin anonim hale getirilmesi ne demektir? / Beklenen: Verilerin başka verilerle eşleştirilerek dahi kimliği belirli veya belirlenebilir bir kişiyle ilişkilendirilemeyecek hale getirilmesi.
  - Ana hüküm: beklenen: Kişisel verilerin başka verilerle eşleştirilerek dahi kimliği belirli veya belirlenebilir bir kişiyle ilişkilendirilemeyecek hale getirilmesi. / cevap: Kişisel verilerin anonim hale getirilmesi, Kişisel Verileri Koruma Kanunu'nda tanımlanmış bir kavramdır ve genellikle Kişisel Verileri Koruma Kurumu'nun Yönetmelikleri'nde daha spesifik olarak açıklanır.
  - Cevap: Kişisel verilerin anonim hale getirilmesi, Kişisel Verileri Koruma Kanunu'nda tanımlanmış bir kavramdır ve genellikle Kişisel Verileri Koruma Kurumu'nun Yönetmelikleri'nde daha spesifik olarak açıklanır. Ancak, mevcut metinlerde bu kavramın tam tanımlaması bulunmamaktadır. Bu durumda, mevzuat metinlerinde bu sorunun cevabı bulunamadı. [3]
  - Hakem gerekçesi: Beklenen cevap, kişisel verilerin anonim hale getirilmesinin tam tanımını verirken, cevap bu tanımı vermez ve genel bir açıklama yapar.
- [ ] **dm29** hakem: **partial**, relevance **relevant**, faithfulness 1.00, citation precision 1.00. Soru: Memurlara hangi görevler ikinci görev olarak verilebilir? / Beklenen: Özel kanunlarla öngörülen sürekli hizmetler ile tabiplik, diş tabipliği, eczacılık, avukatlık gibi mesleki görevler; tabiplere sağlık müdürlüğü, öğretmenlere okul müdürlüğü gibi görevler.
  - Ana hüküm: beklenen: Memurlara, özel kanunlarla öngörülen sürekli hizmetler ve tabiplik, diş tabipliği, eczacılık, avukatlık gibi mesleki görevler; tabiplere sağlık müdürlüğü, öğretmenlere okul müdürlüğü gibi görevler ikinci görev olarak verilebilir. / cevap: Memurlara, esas görevlerinin yanında belirli ikinci görevler verilebilir.
  - Cevap: Memurlara, esas görevlerinin yanında aşağıdaki görevler ikinci görev olarak verilebilir:  a) Tabiplere: il ve ilçe sağlık müdürlüğü, il sağlık müdür yardımcılığı, halk sağlığı müdürlüğü, halk sağlığı müdür yardımcılığı, sağlık grup başkanlığı, baştabiplik, baştabip yardımcılığı ile il sağlık ve halk sağlığı müdürlüklerinde ilgili mevzuatı uyarınca tabipler tarafından yürütülmesi öngörülen şube müdürlükleri [2].  b) Diş hekimlerine ve veterinerlere: meslekleri ile ilgili baştabiplik [2].  c) Öğretmenlere: okul ve enstitü müdürlüğü, başyardımcılığı ve yardımcılığı görevleri [2].  Sağlanan mevzua
  - Hakem gerekçesi: Cevap, memurlara ikinci görev verilebilirliği hakkındaki genel hükmü doğru verdi ancak belirli görevlerin listesi eksik.
- [ ] **kv13** hakem: **correct**, relevance **relevant**, faithfulness 1.00, citation precision 1.00. Soru: Kişisel verilerin işlenmesinde uyulması gereken genel ilkeler nelerdir? / Beklenen: Hukuka ve dürüstlük kurallarına uygunluk, doğruluk ve güncellik, belirli-açık-meşru amaç, amaçla bağlantılı-sınırlı-ölçülü olma, gerekli süre kadar muhafaza.
  - Ana hüküm: beklenen: Kişisel verilerin işlenmesinde hukuka ve dürüstlük kurallarına uygunluk, doğruluk ve güncellik, belirli-açık-meşru amaç, amaçla bağlantılı-sınırlı-ölçülü olma, gerekli süre kadar muhafaza. / cevap: Kişisel verilerin işlenmesinde hukuka ve dürüstlük kurallarına uygunluk, doğruluk ve güncellik, belirli-açık-meşru amaç, amaçla bağlantılı-sınırlı-ölçülü olma, gerekli süre kadar muhafaza.
  - Cevap: Kişisel verilerin işlenmesinde uyulması gereken genel ilkeler şunlardır:  - Hukuka ve dürüstlük kurallarına uygun olma [1]. - Doğru ve gerektiğinde güncel olma [1]. - Belirli, açık ve meşru amaçlar için işlenme [1]. - İşlendikleri amaçla bağlantılı, sınırlı ve ölçülü olma [1]. - İşlendikleri amaç için gerekli olan süre kadar muhafaza edilme [1].  Bu ilkeler, Madde 4-2 numaralı paragrafta belirtilmiştir.
  - Hakem gerekçesi: Cevap, sorunun sorduğu genel ilkeleri doğru ve eksiksiz olarak verdi.
- [ ] **kv47** hakem: **incorrect**, relevance **relevant**, faithfulness 0.00, citation precision 0.00. Soru: Kurul üyeleri nerede yemin eder? / Beklenen: Yargıtay Birinci Başkanlık Kurulu huzurunda.
  - Ana hüküm: beklenen: Yargıtay Birinci Başkanlık Kurulu huzurunda. / cevap: kurumlarınca yetkili amirlerin huzurunda
  - Cevap: Kurul üyeleri, "Asli Devlet Memurluğuna" atandıklarından sonraki en geç bir ay içinde kurumlarınca düzenlenecek merasimle yetkili amirlerin huzurunda yemin ederler. [2]
  - Hakem gerekçesi: Beklenen cevap, kurul üyelerinin Yargıtay Birinci Başkanlık Kurulu huzurunda yemin etmesini belirtirken, cevap verilen cevap kurumların yetkili amirlerinin huzurunda yemin etmeyi belirtir.
- [ ] **kv18** hakem: **partial**, relevance **relevant**, faithfulness 1.00, citation precision 1.00. Soru: Özel nitelikli kişisel veriler hangi şartlarda işlenebilir? / Beklenen: Kural olarak yasak; açık rıza veya kanunda sayılan hallerde (kanunda açıkça öngörülme, hayati koruma, alenileştirme, hakkın tesisi, sağlık hizmetleri, istihdam yükümlülükleri vb.) ve Kurulun belirlediği önlemlerle.
  - Ana hüküm: beklenen: Özel nitelikli kişisel verilerin işlenmesi yasaktır ancak belirli şartlarda mümkündür. / cevap: Özel nitelikli kişisel verilerin işlenmesi, aşağıdaki şartlarda mümkündür:
  - Cevap: Özel nitelikli kişisel verilerin işlenmesi, aşağıdaki şartlarda mümkündür:  - Açık rızasının olması [6698_kvkk MADDE 6(1)(a)] - Kanunlarda açıkça öngörülmesi [6698_kvkk MADDE 6(1)(b)] - Fiili imkânsızlık nedeniyle rızasını açıklayamayacak durumda bulunan veya rızasına hukuki geçerlilik tanınmayan kişinin, kendisinin ya da bir başkasının hayatı veya beden bütünlüğünün korunması için zorunlu olması [6698_kvkk MADDE 6(1)(b)] - İlgili kişinin alenileştirdiği kişisel verilere ilişkin ve alenileştirme iradesine uygun olması [6698_kvkk MADDE 6(1)(d)] - Sır saklama yükümlülüğü altında bulunan kişiler 
  - Hakem gerekçesi: Beklenen cevap, özel nitelikli kişisel verilerin işlenmesinin genel olarak yasak olduğunu belirtir ve belirli şartlarda mümkün olduğunu eklemektedir. Cevap, belirli şartları doğru bir şekilde listelese de, genel yasak konusunu belirtmemiştir.
- [ ] **dm21** hakem: **correct**, relevance **relevant**, faithfulness 1.00, citation precision 1.00. Soru: Uyarma cezası nedir? / Beklenen: Memura görevinde ve davranışlarında daha dikkatli olması gerektiğinin yazı ile bildirilmesi.
  - Ana hüküm: beklenen: Memura görevinde ve davranışlarında daha dikkatli olması gerektiğinin yazı ile bildirilmesi. / cevap: Memura görevinde ve davranışlarında daha dikkatli olması gerektiğinin yazı ile bildirilmesi.
  - Cevap: Uyarma cezası, memura görevinde ve davranışlarında daha dikkatli olması gerektiğinin yazı ile bildirilmesidir. [1]
  - Hakem gerekçesi: Cevap, sorunun sorduğu ana hükmü doğru bir şekilde verdi.
- [ ] **dm24** hakem: **incorrect**, relevance **relevant**, faithfulness 1.00, citation precision 0.00. Soru: İş arkadaşına söz veya hareketle sataşan memura hangi disiplin cezası verilir? / Beklenen: Kınama.
  - Ana hüküm: beklenen: Kınama. / cevap: Aylıktan kesme cezası verilebilir.
  - Cevap: İş arkadaşına söz veya hareketle sataşan memura disiplin cezası verilmesi için Madde 125 A h) ve Madde 125 D h) paragraflarına bakılmalıdır.  Madde 125 A h) [1] paragrafına göre:  "Yetkili olmadığı halde basına, haber ajanslarına veya radyo ve televizyon kurumlarına bilgi veya demeç vermek."  Madde 125 D h) [1] paragrafına göre:  "İş arkadaşlarına ve iş sahiplerine söz veya hareketle sataşmak,"  Bu iki paragraf, iş arkadaşına söz veya hareketle sataşan memura uygulanabilecek disiplin cezalarını belirtmektedir. Ancak en doğrudan uygulanabilecek ceza, Madde 125 D h) paragrafına göre aylıktan kes
  - Hakem gerekçesi: Beklenen cevap kınama cezasını belirtirken, cevap aylıktan kesme cezasını belirtir. Bu iki hüküm birbirine uymaz.
