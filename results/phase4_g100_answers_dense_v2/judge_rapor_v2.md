# Hakem raporu: phase4_g100_answers_dense_v2

- **Tarih:** 2026-12-12  |  **Hakem:** `qwen2.5:14b-instruct` (prompt `v2`)  |  **Cevap modeli:** `qwen2.5:7b-instruct` (prompt `v2`, `dense`)
- **Soru seti:** 100 soru (hash `7159cb6dd5`)  |  **Süre:** 7846.1 sn  |  **Bağlamı eşleşmeyen:** yok

| Kategori | n | Correct | Partial | Incorrect | Refused | Answer correctness | Answer correctness (answered) | Answer relevance | Off-topic | Faithfulness | Citation precision | Unsupported citations |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| tek_madde | 96 | 37 | 30 | 16 | 13 | 0.54 | 0.63 | 0.96 | 0 | 0.91 | 0.86 | 26 |
| cok_madde | 4 | 1 | 3 | 0 | 0 | 0.62 | 0.62 | 1.00 | 0 | 0.92 | 0.89 | 1 |
| **TOPLAM** | 100 | 38 | 33 | 16 | 13 | 0.55 | 0.63 | 0.97 | 0 | 0.91 | 0.86 | 27 |

| Köken | n | Correct | Partial | Incorrect | Refused | Answer correctness | Answer correctness (answered) | Answer relevance | Off-topic | Faithfulness | Citation precision | Unsupported citations |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| web_kvkk_100_soru | 50 | 20 | 15 | 8 | 7 | 0.55 | 0.64 | 0.94 | 0 | 0.95 | 0.87 | 15 |
| web_kvkk_100_soru_birlesik | 3 | 1 | 2 | 0 | 0 | 0.67 | 0.67 | 1.00 | 0 | 1.00 | 1.00 | 0 |
| web_akdeniz_657_test | 37 | 16 | 13 | 7 | 1 | 0.61 | 0.62 | 0.99 | 0 | 0.89 | 0.83 | 10 |
| web_memurlar_net_izinler | 10 | 1 | 3 | 1 | 5 | 0.25 | 0.50 | 1.00 | 0 | 0.70 | 0.67 | 2 |
| **TOPLAM** | 100 | 38 | 33 | 16 | 13 | 0.55 | 0.63 | 0.97 | 0 | 0.91 | 0.86 | 27 |

### Nasıl okunur

- **Answer correctness:** correct=1, partial=0.5, incorrect ve refused=0; cevaplı soruların ortalaması. **Answered:** yalnızca reddedilmeyenler. v2'de incorrect = ana hüküm yanlış ya da konu dışı.
- **Answer relevance (v2):** relevant=1, partial=0.5, off_topic=0; cevap doğru olmasa da sorulan soruya mı cevap veriyor.
- **Faithfulness:** cevaptaki iddiaların bağlamda karşılığı olan oranı (cevap başına, sonra ortalama).
- **Citation precision:** `[K]` etiketli iddiaların, etiketin gösterdiği madde tarafından gerçekten desteklenen oranı (tüm atıflı iddialar tek havuzda).
- Hakem de bir model; kararları aşağıdaki örnekle elle kontrol edilir.

## Önceki hakem sürümüyle karşılaştırma (aynı cevaplar)

Satır: önceki karar, sütun: bu karar.

| | correct | partial | incorrect | unknown | refused | error |
|---|---|---|---|---|---|---|
| correct | 35 | 17 | 1 | 0 | 0 | 0 |
| partial | 3 | 16 | 10 | 0 | 0 | 0 |
| incorrect | 0 | 0 | 4 | 0 | 0 | 0 |
| unknown | 0 | 0 | 1 | 0 | 0 | 0 |
| refused | 0 | 0 | 0 | 0 | 13 | 0 |

**Kararı değişen 32 soru:**

- **kv04** correct → **partial**: Cevap, sorunun sorduğu ana hükmü doğru bir şekilde ifade ediyor ancak bazı istisna durumları eksik ya da yanlış şekilde belirtilmiştir.
- **kv05** partial → **incorrect**: Beklenen cevap, KVKK'da kısmi istisna hallerini belirtirken, cevap KVKK'nın madde 27'ye dayalı belirli bir kısmi istisna durumu hakkında bilgi vermektedir.
- **kv07** correct → **partial**: Beklenen cevap, biyometrik ve genetik verileri de eklemektedir, ancak cevap bu iki kategoriyi belirtmemiştir.
- **kv11** partial → **correct**: Cevap, sorunun sorduğu ana hükmü doğru bir şekilde ifade etmektedir.
- **kv15** correct → **partial**: Cevap ana hükmü doğru olarak veriyor ancak bazı ek bilgileri ekliyor ve bazıları eksik. Örneğin, 'hukuki yükümlülük' ve 'meşru menfaat' durumları eksik ve 'alenileştirme' durumu eksik.
- **kv17** partial → **incorrect**: Beklenen cevap, veri işlenmesinin ilgili kişinin temel hak ve özgürlüklerine zarar vermemek kaydıyla meşru menfaat için zorunlu olduğunu belirtirken, cevap sadece meşru menfaati olan kişinin talebi ve sicile erişim şartlarının sağlanması koşuluyla veri işlenmesinin mümkün olduğunu belirtir. Bu iki hüküm birbirini tamamlamaz ve beklenen cevapla uyuşmaz.
- **kv18** correct → **partial**: Beklenen cevap, özel nitelikli kişisel verilerin işlenmesinin yasak olduğunu ve belirli şartlarda mümkün olduğunu belirtirken, cevap sadece şartları belirtir ve yasağın olduğunu belirtmez.
- **kv19** partial → **correct**: Cevap, sorunun sorduğu ana hükmü doğru bir şekilde ifade etmektedir.
- **kv21** correct → **partial**: Cevap, ana hükmü doğru olarak kabul eder ancak ek bilgileri ve detayları içerir. Ancak, bazı ek bilgiler (ör. açık rızanın olmaması) sorunun sorduğu ana hükmü zayıflatır.
- **kv27** correct → **incorrect**: Beklenen cevap, veri sorumlusuna yapılan başvurun genel olarak ücretsiz olduğunu ve ancak maliyet gerektiren durumlarda Kurulun belirlediği tarife ile ücret alınabileceğini belirtirken, cevap sadece ücretsiz olduğunu belirtiyor ve ücret alınabilecek durumları göz ardı ediyor.
- **kv30** partial → **incorrect**: Beklenen hükmün KVKK'nın 14. maddesinden çıkarıldığındayken, cevap ihale mevzuatından (K1) çıkarılmış ve süre yanlış verilmiştir.
- **kv34** partial → **incorrect**: Beklenen cevap, KVKK'nın 15. maddesine dayanarak on beş gün içinde cevap verilmesi gerektiğini belirtirken, cevap 30 gün süre önermektedir.
- **kv36** partial → **incorrect**: Cevap, Kurulun ihlal kararlarını yerine getirme süresini yanlış olarak belirtiyor. Beklenen cevap, veri sorumlusunun kararın tebliğinden itibaren en geç 30 gün içinde yerine getirmesi gerektiğini belirtirken, cevap Kurumun internet sayfasında yayınlanan karar tarihini izleyen beş iş günü içinde yerine getirilmesini belirtiyor.
- **kv38** correct → **partial**: Cevap ana hükmü doğru bir şekilde ifade etmektedir, ancak bazı ek bilgileri eklemek yerine sadece ana hükmü vermesi gerekirdi.
- **kv42** partial → **incorrect**: Beklenen cevap, kamu kurumları KVKK'yi ihlal ettiğinde idari para cezası yerine disiplin hükümleri uygulanacağını belirtirken, cevap idari para cezasının uygulanacağını ve disiplin hükümlerini bahsetmemektedir.
- **kv46** correct → **partial**: Cevap, görev süresinin dört yıl olduğunu doğru olarak belirtiyor ancak, süresi biten üyenin yeniden seçilebilir olup olamayacağına dair bilgi vermiyor.
- **kv50** correct → **partial**: Cevap ana hükmü doğru verdi ancak rızaların bir yıl içinde aksine irade beyanında bulunulmaması hâlinde hukuka uygun kabul edileceği kısmı vermedi.
- **dm05** correct → **partial**: Cevap, sorunun sorduğu genel izin süresini doğru veriyor ancak uzun süreli tedavi gerektiren hastalıklarda 18 aya ve diğer hastalıklarda 12 aya ayrıntısını vermiyor.
- **dm15** correct → **partial**: Cevap, itiraz mercilerinin karar verme süresini doğru şekilde belirtiyor ancak itiraz süresini belirtmiyor.
- **dm19** correct → **partial**: Cevap, ana hükmü doğru olarak veriyor ancak cezası yanlış olarak belirtiyor. Beklenen cevap 'Devlet memurluğundan çıkarma cezası gerektirir' diye belirtirken cevap 'aylıktan kesme cezası' diye belirtiyor.
- **dm22** partial → **correct**: Cevap, sorunun sorduğu disiplin cezasını doğru olarak belirtiyor.
- **dm23** partial → **incorrect**: Beklenen cevap 'kınama' olarak belirtilirken, cevap 'aylıktan kesme cezası' olarak verilmiştir.
- **dm24** partial → **incorrect**: Cevap, sorunun sorduğu disiplin cezasını belirtmedi ve 'sataşma' fiili ve hali hakkında genel bir uyarı yapıldığını belirtti. Ancak, mevzuatta iş arkadaşına söz veya hareketle sataşan memura kınama cezası verilmesi belirtilmiştir.
- **dm25** partial → **incorrect**: Beklenen cevap, gerçeğe aykırı rapor ve belge düzenleyen memura kademe ilerlemesinin durdurulması cezasını belirtirken, cevap kınama cezasını belirtmektedir.
- **dm26** unknown → **incorrect**: Cevap, sorunun sorduğu konuyu doğrudan cevaplamıyor ve mevzuatta belirtilen süre hakkında bilgi vermiyor.
- **dm29** correct → **partial**: Cevap, genel olarak doğru ancak bazı eksiklikler ve yanlışlıklar var. Örneğin, cevap 'avukatlık' görevlerini belirtiyor ancak 'sürekli hizmetler' konusunda eksik. Ayrıca, 'tabiplik' ve 'diş tabiplik' gibi görevleri belirtiyor ancak 'eczacılık' görevini belirtmiyor.
- **dm32** correct → **partial**: Beklenen cevap, memurluğun sona erme hallerini tam olarak belirtirken, cevap bu halleri eksik olarak verir ve 'emeklilik' kelimesini 'malûllük' ile değiştirir.
- **dm33** correct → **partial**: Cevap, sorunun sorduğu ana hükmü doğru olarak veriyor ancak ek aylık sağlık izinin ne olduğu detayları eksik.
- **dm35** correct → **partial**: Cevap, sorunun ana kısmını doğru olarak yanıtladı ancak 'siyasi-ideolojik beyanda bulunamazlar' kısmını vermedi.
- **dm36** correct → **partial**: Cevap, ilk hizmet sınıfını doğru olarak belirledi ancak 'diğer sınıflara girmeyen hizmetleri' ifadesini tam olarak vermedi.
- **dm40** correct → **partial**: Cevap, ana hükmü doğru bir şekilde verdi ancak çoğul gebelik durumunu ve doğum öncesine eklenen iki haftayı belirtmedi.
- **dm46** partial → **incorrect**: Cevap, sorunun sorduğu ana hükmü yanlış olarak verdi. Beklenen cevap, beş yılını dolduran memurların aylıksız izin alabilecekleri süre ve koşulları doğru bir şekilde belirtirken, cevap bu hükmü tamamen yanlış olarak verdi.

## Human evaluation (insan etiketleriyle uyum)

İnsan etiketi olan 10 cevapta hakem correctness'te **8/10**, relevance'ta **8/10** kez insanla aynı karar verdi. Etiketler: `human_labels.jsonl`.

| Soru | İnsan | Hakem | Relevance (insan / hakem) | Not |
|---|---|---|---|---|
| kv42 | incorrect | incorrect | relevant / partial ❌ | Kamu kurumuna idari para cezası değil disiplin hükümleri uygulanır; ana hüküm yanlış. Cevap soruya değiniyor. |
| dm34 | correct | correct | relevant / relevant | Soru yalnızca greve katılmayı soruyor; 'Hayır' tam cevap. |
| kv31 | correct | correct | relevant / relevant |  |
| kv30 | incorrect | incorrect | off_topic / partial ❌ | Cevap 4734 (ihale) şikâyet süresini anlatıyor; soru KVKK'daki Kurul şikâyeti. |
| dm33 | correct | partial ❌ | relevant / relevant | Soru 'ek izin verilir mi?'; 'Evet, ek sağlık izni' yeterli. 'Her yıl, bir ay' sorulmuyor. |
| kv10 | correct | correct | relevant / relevant |  |
| kv44 | partial | incorrect ❌ | partial / partial | Sayılan görevler kanunda var ama çoğu Kurum'un değil Kurul'un görevleri; incorrect sert. |
| kv07 | partial | partial | relevant / relevant | Biyometrik ve genetik veri eksik. |
| dm02 | correct | correct | relevant / relevant |  |
| kv11 | correct | correct | relevant / relevant | Tanım kelimesi kelimesine doğru; atıf etiketi bozuk ama bu citation precision'ın konusu. |

## İkinci hakem (claude-opus-5-5)

Reddedilmeyen 87 cevabın hepsi ikinci bir model tarafından aynı kurallarla (prompt v2'nin tanımları) tek tek okunarak etiketlendi. Hakemle correctness'te **69/87** (0.79), relevance'ta **82/87** uyum. Etiketler: `claude_labels.jsonl`.
İkinci hakem insan etiketleriyle correctness'te **9/10**, relevance'ta **10/10** uyumlu.

Satır: hakem, sütun: ikinci hakem.

| | correct | partial | incorrect |
|---|---|---|---|
| correct | 38 | 0 | 0 |
| partial | 12 | 16 | 5 |
| incorrect | 1 | 0 | 15 |

| Soru | Hakem | İkinci hakem | Relevance (hakem / ikinci) | Not |
|---|---|---|---|---|
| kv05 | incorrect | incorrect | partial / off_topic ❌ | Cevap 657'deki tazminat/görevlendirme hükmünden; KVKK kısmi istisnalarıyla ilgisiz. |
| kv24 | partial | correct ❌ | relevant / relevant | Temel yükümlülüklerin hepsi var (tedbir, denetim, gizlilik, ihlal bildirimi); sondaki 'bulunamadı' cümlesi yersiz. Sınırda. |
| kv27 | incorrect | correct ❌ | relevant / relevant | Cevap 'maliyet gerektirirse ücret alınabilir' istisnasını da veriyor; hakem bunu eksik saymış. |
| kv29 | partial | incorrect ❌ | relevant / relevant | Kabul/gerekçeli ret ve yazılı bildirim (ana hüküm) yok; yalnızca 30 gün süresi var. |
| kv30 | incorrect | incorrect | partial / off_topic ❌ | Cevap 4734 ihale şikâyet süresini veriyor; konu dışı. |
| kv33 | partial | correct ❌ | relevant / relevant | Resen inceleme ('ihlal iddiasını öğrenmesi durumunda') cevapta var. |
| kv35 | partial | correct ❌ | relevant / relevant | 60 gün ve 'cevap verilmezse ret sayılır' ikisi de cevapta var. |
| kv36 | incorrect | incorrect | partial / off_topic ❌ | Cevap Kamu İhale Kurulu kararlarından; konu dışı. |
| kv39 | partial | correct ❌ | relevant / relevant | Liste a-f beklenenle birebir; hakem yalnızca ifade farkı için kırmış. |
| kv42 | incorrect | incorrect | partial / relevant ❌ | Soruyu doğrudan cevaplıyor, hüküm yanlış. |
| kv46 | partial | correct ❌ | relevant / relevant | Soru yalnızca 'kaç yıl'; yeniden seçilme sorulmuyor. |
| kv48 | partial | incorrect ❌ | relevant / off_topic ❌ | Cevap 4734'teki Kamu İhale Kurulunun toplanma kuralını veriyor (tam sayı, eşitlikte başkan); KVKK Kurulu değil. |
| dm15 | partial | correct ❌ | relevant / relevant | Soru itiraz merciinin karar süresini soruyor (30 gün, doğru); itiraz süresi sorulmuyor. |
| dm16 | partial | correct ❌ | relevant / relevant | Üç şart da doğru (nitelikler 3. maddede); ek maddeler puan düşürmez. |
| dm17 | partial | incorrect ❌ | relevant / relevant | Suç olan emir hiçbir şekilde yerine getirilmez; cevap 'yazılı tekrarlanırsa mecburdur' genel kuralını veriyor, ana hüküm ters. |
| dm31 | partial | incorrect ❌ | relevant / relevant | Geçici personel tanımı uydurma (hâkimler, cami görevlileri vb.); sözleşmeli/mevsimlik tanımı yok. |
| dm32 | partial | correct ❌ | relevant / relevant | Liste birebir doğru, emeklilik de var; hakemin gerekçesi hatalı. |
| dm33 | partial | correct ❌ | relevant / relevant | Evet/hayır sorusu, cevap 'evet'; süre sorulmuyor. |
| dm35 | partial | correct ❌ | relevant / relevant | Siyasi-ideolojik beyan sorulmuyor. |
| dm36 | partial | correct ❌ | relevant / relevant | Sınıf ve kapsamı doğru; yalnızca ifade farkı. |
| dm37 | partial | incorrect ❌ | relevant / relevant | Ana esas (bölgeler arası adil ve dengeli sistem) yok; aile birliği hükmü anlatılıyor. |
| dm40 | partial | correct ❌ | relevant / relevant | 24 hafta doğru; çoğul gebelik sorulmuyor. |

## Incorrect ve partial cevaplar

### kv01 (partial, relevance relevant)

**Soru:** Kişisel Verilerin Korunması Kanunu ne zaman yürürlüğe girdi?  
**Beklenen:** Yayımı tarihinde (7/4/2016); 8, 9, 11, 13-18. maddeler ve bazı hükümler yayımından altı ay sonra.  
**Ana hüküm:** beklenen: Yayımı tarihinde (7/4/2016); 8, 9, 11, 13-18. maddeler ve bazı hükümler yayımından altı ay sonra. / cevap: Kişisel Verilerin Korunması Kanunu, 24 Mart 2016 tarihinde kabul edilip, 7 Nisan 2016 tarihinde resmî gazete sayısının 29677 numarasıyla yayımlandığına göre, bu kanun 7 Nisan 2016 tarihinden yürürlüğe girdi.  
**Hakem:** Cevap yayım tarihini doğru verdi ancak belirli maddelerin altı ay sonra yürürlüğe girmesi gibi ek bilgiyi vermedi.

> Kişisel Verilerin Korunması Kanunu, 24 Mart 2016 tarihinde kabul edilip, 7 Nisan 2016 tarihinde resmî gazete sayısının 29677 numarasıyla yayımlandığına göre, bu kanun 7 Nisan 2016 tarihinden yürürlüğe girdi. [K2]

### kv04 (partial, relevance relevant)

**Soru:** KVKK hangi durumlarda hiç uygulanmaz (tam istisna halleri)?  
**Beklenen:** Kişisel/aile içi faaliyetler, anonimleştirilmiş resmi istatistik ve araştırma, sanat-tarih-edebiyat amaçlı işleme, milli güvenlik ve istihbarat faaliyetleri, yargı ve infaz işlemleri.  
**Ana hüküm:** beklenen: KVKK'nın uygulanmasında belirli istisna halleri vardır. / cevap: KVKK'nın uygulanmasında belirli istisna halleri vardır.  
**Hakem:** Cevap, sorunun sorduğu ana hükmü doğru bir şekilde ifade ediyor ancak bazı istisna durumları eksik ya da yanlış şekilde belirtilmiştir.

> KVKK'nın uygulanmasında aşağıdaki hallerde tam istisna olarak uygulanmaz:
> 
> 1. Kişisel verilerin, üçüncü kişilere verilmemek ve veri güvenliğine ilişkin yükümlülüklerle işlenmesi konusunda (Madde 28 a) [K1].
> 
> 2. Kişisel verilerin resmi istatistik ile anonim hale getirilerek araştırma, planlama ve istatistik gibi amaçlarla işlenmesi (Madde 28 b) [K1].
> 
> 3. Kişisel verilerin milli savunmayı, milli güvenliği, kamu güvenliğini, kamu düzenini, ekonomik güvenliği, özel hayatın gizliliğini veya kişilik haklarını ihlal etmemek veya suç teşkil etmemek kaydıyla sanat, tarih, edebiyat veya bilimsel amaçlarla ya da ifade özgürlüğü kapsamında işlenmesi (Madde 28 c) [K1].
> 
> 4. Kişisel verilerin milli savunmayı, milli güvenliği, kamu güvenliğini, kamu düzenini veya ekonomik güvenliği sağlamaya yönelik olarak kanunla görev ve yetki verilmiş kamu kurum ve kuruluşları tarafından yürütülen önleyici, koruyucu ve istihbari faaliyetler kapsamında işlenmesi (Madde 28 d) [K1].
> 
> 5. Kişisel verilerin soruşturma, kovuşturma, yargılama veya infaz işlemlerine ilişkin olarak yargı makamları veya infaz mercileri tarafından işlenmesi (Madde 28 d) [K1].
> 
> 6. Veri sorumluluğunun aydınlatma yükümlülüğünü düzenleyen 10. maddelerin ve Veri Sorumluları Siciline kaydıyla veri sorumluluğunun aydınlatma yükümlülüğünü düzenleyen 16. maddelerin uygulanmasında, veri sorumlusu kanunun verdiği yetkiye dayanılarak görevli ve yetkili kamu kurum ve kuruluşları ile kamu kurumu niteliğindeki meslek kuruluşları arasında, denetleme veya düzenleme görevlerinin yürütülmesi veya disiplin soruşturma veya kovuşturması için gerekli olmasında (Geçici Madde 4 c) [K2].
> 
> 7. Veri sorumluluğunun aydınlatma yükümlülüğünü düzenleyen 10. maddelerin ve Veri Sorumluları Siciline kaydıyla veri sorumluluğunun aydınlatma yükümlülüğünü düzenleyen 16. maddelerin uygulanmasında, veri işlemenin bütçe, vergi ve mali konulara ilişkin olarak Devletin ekonomik ve mali çıkarlarının korunması için gerekli olmasında (Geçici Madde 4 ç) [K2].
> 
> Sağlanan mevzuat metinlerinde bu sorunun cevabı bulunamadı.

### kv05 (incorrect, relevance partial)

**Soru:** KVKK'da kısmi istisna halleri nelerdir?  
**Beklenen:** Suç işlenmesinin önlenmesi, ilgili kişinin alenileştirdiği veri, denetim/düzenleme görevi ve disiplin soruşturması, ekonomik ve mali çıkarların korunması: aydınlatma, haklar (zarar giderme hariç) ve sicil hükümleri uygulanmaz.  
**Ana hüküm:** beklenen: Suç işlenmesinin önlenmesi, ilgili kişinin alenileştirdiği veri, denetim/düzenleme görevi ve disiplin soruşturması, ekonomik ve mali çıkarların korunması: aydınlatma, haklar (zarar giderme hariç) ve sicil hükümleri uygulanmaz. / cevap: KVKK'da kısmi istisna halleri, madde 27'de belirtilen geçici 4. maddesinin kapsamına girenlerin görevlerinde geçirilen sürelerin makam tazminatı ile temsil tazminatı ödenmesi gereken süre olarak değerlendirilmesi ve kurumun muvafakati ile geçici olarak görevlendirilen memurlar için belirli hükümlerdir.  
**Hakem:** Beklenen cevap, KVKK'da kısmi istisna hallerini belirtirken, cevap KVKK'nın madde 27'ye dayalı belirli bir kısmi istisna durumu hakkında bilgi vermektedir.

> KVKK'da kısmi istisna halleri, madde 27'de belirtilen geçici 4. maddesinin kapsamına girenlerin görevlerinde geçirilen sürelerin makam tazminatı ile temsil tazminatı ödenmesi gereken süre olarak değerlendirilmesi ve kurumun muvafakati ile geçici olarak görevlendirilen memurlar için belirli hükümlerdir. [K3]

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

### kv30 (incorrect, relevance partial)

**Soru:** Kurula şikâyet hangi süre içinde yapılmalıdır?  
**Beklenen:** Veri sorumlusunun cevabını öğrendiği tarihten itibaren otuz gün ve her halde başvuru tarihinden itibaren altmış gün içinde.  
**Ana hüküm:** beklenen: Veri sorumlusunun cevabını öğrendiği tarihten itibaren otuz gün ve her halde başvuru tarihinden itibaren altmış gün içinde. / cevap: Kurula şikâyet, ihale sürecindeki işlem veya eylemlerin hukuka aykırılığı iddiasıyla, bu işlem veya eylemlerin farkına varıldığı veya farkına varılmış olması gereken tarihten itibaren 21 inci maddenin (b) ve (c) bendlerine göre yapılan ihalelerde beş gün, diğer hallerde ise on gün içinde ve sözleşmenin imzalanmasından önce, ihaleyi yapan idareye yapılır.  
**Hakem:** Beklenen hükmün KVKK'nın 14. maddesinden çıkarıldığındayken, cevap ihale mevzuatından (K1) çıkarılmış ve süre yanlış verilmiştir.

> Kurula şikâyet, ihale sürecindeki işlem veya eylemlerin hukuka aykırılığı iddiasıyla, bu işlem veya eylemlerin farkına varıldığı veya farkına varılmış olması gereken tarihten itibaren 21 inci maddenin (b) ve (c) bendlerine göre yapılan ihalelerde beş gün, diğer hallerde ise on gün içinde ve sözleşmenin imzalanmasından önce, ihaleyi yapan idareye yapılır. [K1]

### kv33 (partial, relevance relevant)

**Soru:** Kurul şikâyet olmadan da inceleme yapabilir mi?  
**Beklenen:** Evet, ihlal iddiasını öğrenmesi durumunda resen inceleme yapar.  
**Ana hüküm:** beklenen: Evet, Kurul ihlal iddiasını öğrenmesi durumunda resen inceleme yapabilir. / cevap: Evet, Kurul şikâyet olmadan da inceleme yapabilir [K1].  
**Hakem:** Cevap ana hükmü doğru ancak 'şikâyet olmadan da' ifadesi eksik. Sorunun sorduğu 'şikâyet olmadan da' kısmını tam olarak cevaplamıyor.

> Evet, Kurul şikâyet olmadan da inceleme yapabilir [K1].
> 
> Maddede belirtilen gibi, Kurul "şikâyet üzerine veya ihlal iddiasını öğrenmesi durumunda" gerekli incelemeyi yapabilir [K1 (3)]. Bu ifade, Kurul'un sadece şikayetçi tarafından istenmeyen inceleme yapma hakkını belirtmiyor. Dolayısıyla, Kurul şikâyet olmadan da inceleme yapabilir, ancak bu durumda "ihlal iddiasını öğrenmesi durumunda" olmalıdır.

### kv34 (incorrect, relevance relevant)

**Soru:** Veri sorumlusu Kurulun bilgi ve belge taleplerine ne kadar sürede cevap vermelidir?  
**Beklenen:** On beş gün içinde.  
**Ana hüküm:** beklenen: On beş gün içinde. / cevap: En kısa sürede ve en geç otuz gün içinde.  
**Hakem:** Beklenen cevap, KVKK'nın 15. maddesine dayanarak on beş gün içinde cevap verilmesi gerektiğini belirtirken, cevap 30 gün süre önermektedir.

> Veri sorumlusu, Kurulun taleplerine en kısa sürede ve en geç otuz gün içinde cevap vermelidir. [K2]

### kv35 (partial, relevance relevant)

**Soru:** Kurul şikâyete ne kadar sürede cevap vermek zorundadır?  
**Beklenen:** Şikâyet üzerine inceleme yapar; altmış gün içinde cevap verilmezse talep reddedilmiş sayılır.  
**Ana hüküm:** beklenen: Şikâyet üzerine Kurul, talebi inceleyerek ilgililere bir cevap verir. Şikâyet tarihinden itibaren altmış gün içinde cevap verilmezse talep reddedilmiş sayılır. / cevap: Kurul, şikayet üzerine talebi inceleyerek 60 gün içinde cevap vermek zorundadır.  
**Hakem:** Cevap, 60 günlük süre hakkında doğru bir bilgi veriyor ancak reddin nasıl kabul edileceği konusunda eksik.

> Kurul, şikayet üzerine talebi inceleyerek 60 gün içinde cevap vermek zorundadır ([K3] Madde 14). Eğer cevap verilmezse, şikayetçi talebin reddi kabul edilecektir.

### kv36 (incorrect, relevance partial)

**Soru:** Kurulun ihlal kararlarını kim, ne kadar sürede yerine getirir?  
**Beklenen:** Veri sorumlusu, kararın tebliğinden itibaren gecikmeksizin ve en geç otuz gün içinde.  
**Ana hüküm:** beklenen: Veri sorumlusu, kararın tebliğinden itibaren gecikmeksizin ve en geç otuz gün içinde. / cevap: Kurulun ihlal kararlarını, tespit edilen tarihte taraflar ve ilgililer dinlenildikten sonra, Kurumun internet sayfasında yayınlanan karar tarihini izleyen beş iş günü içinde yerine getirirler.  
**Hakem:** Cevap, Kurulun ihlal kararlarını yerine getirme süresini yanlış olarak belirtiyor. Beklenen cevap, veri sorumlusunun kararın tebliğinden itibaren en geç 30 gün içinde yerine getirmesi gerektiğini belirtirken, cevap Kurumun internet sayfasında yayınlanan karar tarihini izleyen beş iş günü içinde yerine getirilmesini belirtiyor.

> Kurulun ihlal kararlarını, tespit edilen tarihte taraflar ve ilgililer dinlenildikten sonra, Kurumun internet sayfasında yayınlanan karar tarihini izleyen beş iş günü içinde yerine getirirler. Bu süre, şikayet ve itirazen şikayet başvurusunda yapılan ihalelerle ilgili durumlarda on iş günü olabilir, ancak bu durum özel koşullara dayanır. [K3]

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
**Ana hüküm:** beklenen: İdari para cezası yerine, ihlali yapan kamu görevlileri hakkında disiplin hükümleri uygulanır ve sonuç Kurula bildirilir. / cevap: Kamu kurumları KVKK'yi ihlal ederse, Kurul tarafından verilen idari para cezası uygulanır. Bu ceza, 5.000 Türk lirasından 1.000.000 Türk lirasına kadar olabilir (Madde 18 [K1]).  
**Hakem:** Beklenen cevap, kamu kurumları KVKK'yi ihlal ettiğinde idari para cezası yerine disiplin hükümleri uygulanacağını belirtirken, cevap idari para cezasının uygulanacağını ve disiplin hükümlerini bahsetmemektedir.

> Kamu kurumları KVKK'yi ihlal ederse, Kurul tarafından verilen idari para cezası uygulanır. Bu ceza, 5.000 Türk lirasından 1.000.000 Türk lirasına kadar olabilir (Madde 18 [K1]).
> 
> Bu ceza uygulanmış olup, ihlal eden kamu kurumu idare mahkemelerinde dava açılabilir (Madde 18 [K1] (3)).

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
**Hakem:** Cevap, görev süresinin dört yıl olduğunu doğru olarak belirtiyor ancak, süresi biten üyenin yeniden seçilebilir olup olamayacağına dair bilgi vermiyor.

> Kurul üyelerinin görev süresi dört yıldır. Bu bilgi, Kurul üyeleri hakkında belirtilen kurumun görev ve yetkileri bölümünde açıkça verilmiştir.

### kv48 (partial, relevance relevant)

**Soru:** Kurul nasıl toplanır ve karar alır?  
**Beklenen:** Toplantı günlerini Başkan belirler; Başkan dahil en az altı üyeyle toplanır ve üye tam sayısının salt çoğunluğuyla karar alır; çekimser oy kullanılamaz.  
**Ana hüküm:** beklenen: Toplantı günlerini Başkan belirler; Başkan dahil en az altı üyeyle toplanır ve üye tam sayısının salt çoğunluğuyla karar alır; çekimser oy kullanılamaz. / cevap: Kurul, başkanın veya başkanın bulunmadığı durumda ikinci başkanın çağrısı üzerine üye tam sayısı ile toplanır ve çoğunlukla karar alır. Oyların eşit olması halinde başkanın bulunduğu taraf çoğunlukta kabul edilir.  
**Hakem:** Cevap, kurulun toplanma ve karar alma usulünü doğru bir şekilde açıklamaktadır, ancak başkanın toplantı günlerini belirleme yetkisini ve en az altı üyeye toplanma koşulunu belirtmemiştir.

> Kurul, başkanın veya başkanın bulunmadığı durumda ikinci başkanın çağrısı üzerine üye tam sayısı ile toplanır ve çoğunlukla karar alır. Oyların eşit olması halinde başkanın bulunduğu taraf çoğunlukta kabul edilir. [K3]

### kv50 (partial, relevance relevant)

**Soru:** Kanunun yayımından önce işlenmiş kişisel veriler için geçiş süresi var mıdır?  
**Beklenen:** Evet; yayımdan itibaren iki yıl içinde Kanuna uygun hale getirilir, alınmış rızalar bir yıl içinde aksine irade beyan edilmezse hukuka uygun sayılır.  
**Ana hüküm:** beklenen: Kanun yayımından önce işlenmiş kişisel veriler iki yıl içinde Kanuna uygun hale getirilir ve aykırı bulunan veriler derhâl silinir, yok edilir veya anonim hâle getirilir. Ayrıca, hukuka uygun olarak alınmış rızalar bir yıl içinde aksine bir irade beyanında bulunulmaması hâlinde, bu Kanuna uygun kabul edilir. / cevap: Kanun yayımından önce işlenmiş kişisel veriler iki yıl içinde Kanuna uygun hale getirilir ve aykırı bulunan veriler derhâl silinir, yok edilir veya anonim hâle getirilir.  
**Hakem:** Cevap ana hükmü doğru verdi ancak rızaların bir yıl içinde aksine irade beyanında bulunulmaması hâlinde hukuka uygun kabul edileceği kısmı vermedi.

> Evet, geçiş süresi var [K1]-GEÇİCİ MADDE 1-3. Bu madde, Kanunun yayımı tarihinden önce işlenmiş kişisel veriler için iki yıl süre içinde bu Kanun hükümlerine uygun hâle getirilmesi gerektiğini belirtir. Ancak bu süre içinde Kanun hükmüne aykırı olduğu tespit edilen kişisel veriler derhâl silinir, yok edilir veya anonim hâle getirilir.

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
**Ana hüküm:** beklenen: Evet; üyesi olduğu yapı, kalkınma ve tüketim kooperatiflerinin yönetim ve denetim kurulu üyelikleri yasağın dışındadır. / cevap: Hayır, memur tüketim kooperatifinin yönetim kurulunda görev alamazlar.  
**Hakem:** Cevap, sorunun doğru cevabının aksine yanlış bir hüküm veriyor. Soru memurların tüketim kooperatiflerinde görev alabilirler mi diye soruyor, ancak cevap yanlış bir şekilde hayır diyor.

> Hayır, memur tüketim kooperatifinin yönetim kurulunda görev alamazlar. Bu durum [K1] madde 28'de belirtilmiştir: "Memurlar... tüketim kooperatifleri, kamu kurumu niteliğindeki meslek kuruluşları ve kanunla veya Cumhurbaşkanlığı kararnamesiyle kurulmuş yardım sandıklarının yönetim, denetim ve disiplin kurulları üyelikleri ile özel kanunlarda belirtilen görevler bu yasaklamanın dışındadır." Bu madde, memurların tüketim kooperatiflerindeki görev alamayacağına dair açık bir yasak içerdiği için cevap hayır olarak verilir.

### dm14 (partial, relevance relevant)

**Soru:** Disiplin cezaları ne kadar süre sonra özlük dosyasından silinebilir?  
**Beklenen:** Uyarma ve kınama 5 yıl, diğer cezalar (çıkarma hariç) 10 yıl sonra, atamaya yetkili amire başvurarak.  
**Ana hüküm:** beklenen: Uyarma ve kınama 5 yıl, diğer cezalar (çıkarma hariç) 10 yıl sonra, atamaya yetkili amire başvurarak. / cevap: Disiplin cezaları, memurun, cezalarının özlük dosyasından silinmesini isteyebilir. Bu istek, cezalarının uygulanmasından 5 yıl sonra uyarma ve kınama cezalarının uygulanmasından 10 yıl sonra olabilir.  
**Hakem:** Cevap, disiplin cezalarının silinme süresini doğru şekilde belirtiyor ancak bazı detaylar eksik (ör. atamaya yetkili amire başvurulması).

> Disiplin cezaları, memurun, cezalarının özlük dosyasından silinmesini isteyebilir. Bu istek, cezalarının uygulanmasından 5 yıl sonra uyarma ve kınama cezalarının uygulanmasından 10 yıl sonra olabilir. Ancak, memurun bu süre içindeki davranışları, bu isteğini haklı kılacak nitelikte görülürse, isteğinin yerine getirilmesine karar verilebilir. Ayrıca, kademe ilerlemesinin durdurulması cezasının özlük dosyasından çıkarılmasında disiplin kurulunun mütalaası alındıktan sonra, yukarıdaki fıkra hükmü uygulanabilir. [K1]

### dm15 (partial, relevance relevant)

**Soru:** Disiplin cezasına itiraz edilirse itiraz mercii kaç gün içinde karar verir?  
**Beklenen:** Otuz gün içinde; itiraz süresi tebliğden itibaren yedi gündür.  
**Ana hüküm:** beklenen: Otuz gün içinde; itiraz süresi tebliğden itibaren yedi gündür. / cevap: İtiraz mercileri, itiraz dilekçesi ile karar ve eklerinin kendilerine intikalinden itibaren otuz gün içinde kararlarını vermek zorundadır.  
**Hakem:** Cevap, itiraz mercilerinin karar verme süresini doğru şekilde belirtiyor ancak itiraz süresini belirtmiyor.

> İtiraz mercileri, itiraz dilekçesi ile karar ve eklerinin kendilerine intikalinden itibaren otuz gün içinde kararlarını vermek zorundadır [K1, Madde 135, [K2]].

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
**Ana hüküm:** beklenen: Yetkili bakanın yazılı izni olmadıkça ayrılmış olsa bile açıklayamaz; yasağa aykırılık Devlet memurluğundan çıkarma cezası gerektirir. / cevap: Hayır, memur görevden ayrıldıktan sonra kamu hizmetine ilişkin gizli bilgileri açıklayamaz. Bu durumda Madde 31'ye göre, gizli bilgileri açıklamak yasaktır ve yazılı izin olmadan bu bilgileri açıklamak disiplin cezasına mal olur.  
**Hakem:** Cevap, ana hükmü doğru olarak veriyor ancak cezası yanlış olarak belirtiyor. Beklenen cevap 'Devlet memurluğundan çıkarma cezası gerektirir' diye belirtirken cevap 'aylıktan kesme cezası' diye belirtiyor.

> Hayır, memur görevden ayrıldıktan sonra kamu hizmetine ilişkin gizli bilgileri açıklayamaz. Bu durumda Madde 31'ye göre, gizli bilgileri açıklamak yasaktır ve yazılı izin olmadan bu bilgileri açıklamak disiplin cezasına mal olur [K1][K3].
> 
> Cezası, Madde 125'deki hallerden birine uymaktadır. Özellikle Madde 125 halleri arasında "(h) Yetki almadan gizli bilgileri açıklamak" ifadesi yer alıyor [K5]. Bu nedenle, memurun gizli bilgileri açıklaması cezası aylıktan kesme cezasıdır [K5][K3].

### dm23 (incorrect, relevance relevant)

**Soru:** Devlete ait araç ve gereçleri özel işinde kullanan memura hangi ceza verilir?  
**Beklenen:** Kınama.  
**Ana hüküm:** beklenen: Kınama. / cevap: Aylıktan kesme cezası verilecektir.  
**Hakem:** Beklenen cevap 'kınama' olarak belirtilirken, cevap 'aylıktan kesme cezası' olarak verilmiştir.

> Devlete ait araç ve gereçleri özel işlerinde kullanmak, Madde 125'deki e) halleri tarafından tespit edilir. Bu nedenle memura aylıktan kesme cezası verilecektir. [K2]

### dm24 (incorrect, relevance relevant)

**Soru:** İş arkadaşına söz veya hareketle sataşan memura hangi disiplin cezası verilir?  
**Beklenen:** Kınama.  
**Ana hüküm:** beklenen: Kınama. / cevap: Kesin bir ceza belirtilmedi, ancak 'sataşma' fiili ve hali hakkında genel bir uyarı yapıldı.  
**Hakem:** Cevap, sorunun sorduğu disiplin cezasını belirtmedi ve 'sataşma' fiili ve hali hakkında genel bir uyarı yapıldığını belirtti. Ancak, mevzuatta iş arkadaşına söz veya hareketle sataşan memura kınama cezası verilmesi belirtilmiştir.

> İş arkadaşına söz veya hareketle sataşan memura "sataşma" fiili ve hali göre "sataşma" cezası verilir. Ancak, BAĞLAM'daki mevzuatta "sataşma" cezası hakkında açık bir hüküm bulunmamaktadır. Bu durumda, mevzuat metinlerinde bu sorunun cevabı bulunamadı. [K1]

### dm25 (incorrect, relevance relevant)

**Soru:** Gerçeğe aykırı rapor ve belge düzenleyen memura hangi ceza verilir?  
**Beklenen:** Kademe ilerlemesinin durdurulması.  
**Ana hüküm:** beklenen: Kademe ilerlemesinin durdurulması. / cevap: Kınama cezasına.  
**Hakem:** Beklenen cevap, gerçeğe aykırı rapor ve belge düzenleyen memura kademe ilerlemesinin durdurulması cezasını belirtirken, cevap kınama cezasını belirtmektedir.

> Rapor ve belge düzenlenmesi, memurun görevinde ve davranışlarında kusurlu olduğunun bildirilmesi için kınama cezasına uygun hallerden biridir [K2].
> 
> Cevap: Kınama cezasına [K2].

### dm26 (incorrect, relevance partial)

**Soru:** Atandığı göreve süresinde başlamayan kişi kaç yıl memur olarak istihdam edilemez?  
**Beklenen:** Ataması iptal edilir ve 1 yıl süreyle Devlet memuru olarak istihdam edilemez.  
**Ana hüküm:** beklenen: Atandığı göreve başlamayan kişi 1 yıl süreyle memur olarak istihdam edilemez. / cevap: cevap yok  
**Hakem:** Cevap, sorunun sorduğu konuyu doğrudan cevaplamıyor ve mevzuatta belirtilen süre hakkında bilgi vermiyor.

> Yok. BAĞLAM'daki mevzuat metninde belirtilen süre, atandığı göreve başlamayan kişi memur olarak istihdam edileme konusunda belirtilmemiştir. Bu nedenle, sorunun cevabı mevzuat metinlerinde bulunamadı. [K2]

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

### dm37 (partial, relevance relevant)

**Soru:** Yer değiştirme suretiyle atamalar hangi esasa göre yapılır?  
**Beklenen:** Benzer ve yakın illerin gruplandırılmasıyla oluşturulan bölgeler arasında adil ve dengeli bir sistem içinde.  
**Ana hüküm:** beklenen: Yer değiştirme suretiyle atamalar, hizmetlerin gereklerine, özelliklerine, ekonomik, sosyal, kültürel ve ulaşım şartları yönünden benzer ve yakın illerin gruplandırılmasıyla oluşturulan bölgeler arasında adil ve dengeli bir sistem içinde yapılır. / cevap: Yer değiştirme suretiyle atamalar, aile birimini muhafaza etmek bakımından kurumlar arasında gerekli koordinasyon sağlanarak memur olan diğer eşin de isteği halinde, atamaya tabi tutulan memurun atandığı yere 74. ve 76. maddelerde belirtilen esaslar çerçevesinde yapılır.  
**Hakem:** Cevap, yer değiştirme suretiyle atamaların nasıl yapılacağını doğru bir şekilde belirtiyor ancak, sorunun belirttiği 'benzer ve yakın illerin gruplandırılmasıyla oluşturulan bölgeler arasında adil ve dengeli bir sistem' ifadesini tam olarak içermedi.

> Yer değiştirme suretiyle atamalar, aile birimini muhafaza etmek bakımından kurumlar arasında gerekli koordinasyon sağlanarak memur olan diğer eşin de isteği halinde, atamaya tabi tutulan memurun atandığı yere 74. ve 76. maddelerde belirtilen esaslar çerçevesinde yapılır. [K1]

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

- **kv04** [K2]: Veri sorumluluğunun aydınlatma yükümlülüğünü düzenleyen 10. maddelerin ve Veri Sorumluları Siciline kaydıyla veri sorumluluğunun aydınlatma yükümlülüğünü düzenleyen 16. maddelerin uygulanmasında, veri işlemenin bütçe, vergi ve mali konulara ilişkin olarak Devletin ekonomik ve mali çıkarlarının korunması için gerekli olmasında (Geçici Madde 4 ç) uygulanmaz.
- **kv04** [K2]: Veri sorumluluğunun aydınlatma yükümlülüğünü düzenleyen 10. maddelerin ve Veri Sorumluları Siciline kaydıyla veri sorumluluğunun aydınlatma yükümlülüğünü düzenleyen 16. maddelerin uygulanmasında, veri işlemenin bütçe, vergi ve mali konulara ilişkin olarak Devletin ekonomik ve mali çıkarlarının korunması için gerekli olmasında (Geçici Madde 4 ç) uygulanmaz.
- **kv21** [K2]: Açık rızanın olmaması durumunda yurt dışına aktarım yapılabilmektedir.
- **kv22** [K10]: Veri sorumlusunun ve varsa temsilcisinin kimliği.
- **kv22** [K10]: Kişisel verilerin hangi amaçla işleneceği.
- **kv22** [K10]: İşlenen kişisel verilerin kimlere ve hangi amaçla aktarılabileceği.
- **kv22** [K10]: Kişisel veri toplamanın yöntemi ve hukuki sebebi.
- **kv22** [K10]: 11. maddede sayılan diğer haklar.
- **kv27** [K1]: Ancak maliyet gerektiren durumlarda ücret alınabilir.
- **kv30** [K1]: Kurula şikâyet, ihale sürecindeki işlem veya eylemlerin hukuka aykırılığı iddiasıyla, bu işlem veya eylemlerin farkına varıldığı veya farkına varılmış olması gereken tarihten itibaren 21 inci maddenin (b) ve (c) bendlerine göre yapılan ihalelerde beş gün, diğer hallerde ise on gün içinde ve sözleşmenin imzalanmasından önce, ihaleyi yapan idareye yapılır.
- **kv34** [K2]: Veri sorumlusu, Kurulun taleplerine en kısa sürede ve en geç otuz gün içinde cevap vermelidir.
- **kv35** [K3]: Eğer cevap verilmezse, şikayetçi talebin reddi kabul edilecektir.
- **kv36** [K3]: Kurulun ihlal kararlarını, tespit edilen tarihte taraflar ve ilgililer dinlenildikten sonra, Kurumun internet sayfasında yayınlanan karar tarihini izleyen beş iş günü içinde yerine getirirler.
- **kv42** [K1]: Kamu kurumları KVKK'yi ihlal ederse, Kurul tarafından verilen idari para cezası uygulanır.
- **kv42** [K1]: Bu ceza, 5.000 Türk lirasından 1.000.000 Türk lirasına kadar olabilir.
- **dm05** [K1]: Uzun süreli tedavi gerektiren hastalıklarda 18 aya, diğer hastalıklarda 12 aya kadar izin verilebilir.
- **dm06** [K1]: Hayır, memur tüketim kooperatifinin yönetim kurulunda görev alamazlar.
- **dm15** [K1]: İtiraz süresi tebliğden itibaren yedi gündür.
- **dm18** [K1]: Eski görev yerinde ödenir.
- **dm19** [K5]: Memurun gizli bilgileri açıklaması cezası aylıktan kesme cezasıdır.
- **dm23** [K2]: Bu nedenle memura aylıktan kesme cezası verilecektir.
- **dm24** [K1]: İş arkadaşına söz veya hareketle sataşan memura 'sataşma' fiili ve hali göre 'sataşma' cezası verilir.
- **dm24** [K1]: BAĞLAM'daki mevzuatta 'sataşma' cezası hakkında açık bir hüküm bulunmamaktadır.
- **dm25** [K2]: Rapor ve belge düzenlenmesi, memurun görevinde ve davranışlarında kusurlu olduğunun bildirilmesi için kınama cezasına uygun hallerden biridir.
- **dm26** [K2]: BAĞLAM'daki mevzuat metninde belirtilen süre, atandığı göreve başlamayan kişi memur olarak istihdam edileme konusunda belirtilmemiştir.
- **dm41** [K2]: Eşi doğum yapan memura on gün babalık izni verilir.
- **dm46** [K1]: Beş yılını dolduran memur aylıksız izin alamaz.

## Elle kontrol (human evaluation, 10 karar)

Katmanlı örnek: incorrect, partial ve correct kararlardan sırayla (seed 7); önceki elle kontroldeki sorular hariç (10 soru). Her satırda correctness ve relevance kararına katılıp katılmadığını işaretle: `[x]` katılıyorum, `[ ]` katılmıyorum (doğru etiketi ve nedenini yaz).

- [ ] **kv44** hakem: **incorrect**, relevance **partial**, faithfulness 1.00, citation precision 1.00. Soru: Kişisel Verileri Koruma Kurumunun görevleri nelerdir? / Beklenen: Uygulamaları ve gelişmeleri takip etmek, değerlendirme yapmak, uluslararası işbirliği, mevzuat görüşü vermek, sicili tutmak, eğitim ve bilgilendirme gibi görevler.
  - Ana hüküm: beklenen: Kişisel Verileri Koruma Kurumunun görevleri uygulamaları ve gelişmeleri takip etmek, değerlendirme yapmak, uluslararası işbirliği, mevzuat görüşü vermek, sicili tutmak, eğitim ve bilgilendirme gibi görevler. / cevap: Kişisel Verileri Koruma Kurumunun görevleri şunlardır: a) Kişisel verilerin, temel hak ve özgürlüklere uygun şekilde işlenmesini sağlamak [K3]. b) Şikâyet üzerine veya ihlal iddiasını öğrenmesi durumunda resen görev alanına giren konularda kişisel verilerin kanunlara uygun olarak işlenip işlenmediğini incelemek ve gerekli geçici önlemleri almak [K3]. c) Özel nitelikli kişisel verilerin işlenmesi için aranan yeterli önlemleri belirlemek [K3]. d) Veri Sorumluları Sicilinin tutulmasını sağlamak [K3]. e) Kurulun görev alanı ile Kurumun işleyişine ilişkin konularda gerekli düzenleyici işlemler yapmak [K3]. f) Veri güvenliğine ilişkin yükümlülükleri belirlemek amacıyla düzenleyici işlem yapmak [K3]. g) Veri sorumlusunun ve temsilcisinin görev, yetki ve sorumluluklarına ilişkin düzenleyici işlem yapmak [K3]. h) Bu Kanunda öngörülen idari yaptırımlara karar vermek [K3]. i) Kurumun stratejik planını karara bağlamak, amaç ve hedeflerini, hizmet kalite standartlarını ve performans kriterlerini belirlemek [K3]. j) Kurumun stratejik planı ile amaç ve hedeflerine uygun olarak hazırlanan bütçe teklifini görüşmek ve karara bağlamak [K3]. k) Kurumun performansı, mali durumu, yıllık faaliyetleri ve ihtiyaç duyulan konular hakkında rapor hazırlamak [K3].
  - Cevap: Kişisel Verileri Koruma Kurumunun görevleri şunlardır:  a) Kişisel verilerin, temel hak ve özgürlüklere uygun şekilde işlenmesini sağlamak [K3].  b) Şikâyet üzerine veya ihlal iddiasını öğrenmesi durumunda resen görev alanına giren konularda kişisel verilerin kanunlara uygun olarak işlenip işlenmediğini incelemek ve gerekli geçici önlemleri almak [K3].  c) Özel nitelikli kişisel verilerin işlenmesi için aranan yeterli önlemleri belirlemek [K3].  d) Veri Sorumluları Sicilinin tutulmasını sağlamak [K3].  e) Kurulun görev alanı ile Kurumun işleyişine ilişkin konularda gerekli düzenleyici işlemler
  - Hakem gerekçesi: Beklenen cevap, Kurumun genel görevlerini belirtirken, cevap sadece Kurulun görevlerini belirtir ve Kurumun genel görevlerini tam olarak içermez.
- [ ] **dm15** hakem: **partial**, relevance **relevant**, faithfulness 1.00, citation precision 0.50. Soru: Disiplin cezasına itiraz edilirse itiraz mercii kaç gün içinde karar verir? / Beklenen: Otuz gün içinde; itiraz süresi tebliğden itibaren yedi gündür.
  - Ana hüküm: beklenen: Otuz gün içinde; itiraz süresi tebliğden itibaren yedi gündür. / cevap: İtiraz mercileri, itiraz dilekçesi ile karar ve eklerinin kendilerine intikalinden itibaren otuz gün içinde kararlarını vermek zorundadır.
  - Cevap: İtiraz mercileri, itiraz dilekçesi ile karar ve eklerinin kendilerine intikalinden itibaren otuz gün içinde kararlarını vermek zorundadır [K1, Madde 135, [K2]].
  - Hakem gerekçesi: Cevap, itiraz mercilerinin karar verme süresini doğru şekilde belirtiyor ancak itiraz süresini belirtmiyor.
- [ ] **kv22** hakem: **correct**, relevance **relevant**, faithfulness 1.00, citation precision 0.00. Soru: Veri sorumlusunun aydınlatma yükümlülüğü neleri kapsar? / Beklenen: Veri sorumlusunun kimliği, işleme amacı, kimlere ve hangi amaçla aktarılabileceği, toplama yöntemi ve hukuki sebebi ile ilgili kişinin 11. maddedeki hakları.
  - Ana hüküm: beklenen: Veri sorumlusunun aydınlatma yükümlülüğü, kişinin 11. maddesindeki haklarını ve veri sorumlusunun kimliği, işleme amacı, kimlere ve hangi amaçla aktarılabileceği, toplama yöntemi ve hukuki sebebi hakkında bilgi vermek. / cevap: Veri sorumlusunun aydınlatma yükümlülüğü, kişinin 11. maddesindeki haklarını ve veri sorumlusunun kimliği, işleme amacı, kimlere ve hangi amaçla aktarılabileceği, toplama yöntemi ve hukuki sebebi hakkında bilgi vermek.
  - Cevap: Veri sorumlusunun aydınlatma yükümlülüğü, 6698 KVKK'nın Madde 10 ve Madde 18'a göre aşağıdaki konuları kapsar:  - Veri sorumlusunun ve varsa temsilcisinin kimliği [K10]. - Kişisel verilerin hangi amaçla işleneceği [K10]. - İşlenen kişisel verilerin kimlere ve hangi amaçla aktarılabileceği [K10]. - Kişisel veri toplamanın yöntemi ve hukuki sebebi [K10]. - 11. maddede sayılan diğer haklar [K10].  Bu yükümlülük, veri sorumlusu tarafından ilgili kişilere bildirilmelidir [K10].
  - Hakem gerekçesi: Cevap, sorunun sorduğu ana hükmü doğru bir şekilde verdi ve eksiksiz bilgiyi sağladı.
- [ ] **kv34** hakem: **incorrect**, relevance **relevant**, faithfulness 1.00, citation precision 0.00. Soru: Veri sorumlusu Kurulun bilgi ve belge taleplerine ne kadar sürede cevap vermelidir? / Beklenen: On beş gün içinde.
  - Ana hüküm: beklenen: On beş gün içinde. / cevap: En kısa sürede ve en geç otuz gün içinde.
  - Cevap: Veri sorumlusu, Kurulun taleplerine en kısa sürede ve en geç otuz gün içinde cevap vermelidir. [K2]
  - Hakem gerekçesi: Beklenen cevap, KVKK'nın 15. maddesine dayanarak on beş gün içinde cevap verilmesi gerektiğini belirtirken, cevap 30 gün süre önermektedir.
- [ ] **kv29** hakem: **partial**, relevance **relevant**, faithfulness 1.00, citation precision 1.00. Soru: Veri sorumlusu ilgili kişinin talebine nasıl cevap verebilir? / Beklenen: Talebi kabul eder veya gerekçesini açıklayarak reddeder ve cevabını yazılı ya da elektronik ortamda bildirir.
  - Ana hüküm: beklenen: Talebi kabul eder veya gerekçesini açıklayarak reddeder ve cevabını yazılı ya da elektronik ortamda bildirir. / cevap: Veri sorumlusu talebinin niteliğine göre en kısa sürede ve en geç otuz gün içinde ücretsiz olarak sonuçlandırabilir.
  - Cevap: Veri sorumlusu talebinin niteliğine göre en kısa sürede ve en geç otuz gün içinde ücretsiz olarak sonuçlandırabilir [K1][K2].
  - Hakem gerekçesi: Beklenen cevap, veri sorumlusunun talebi kabul etme veya reddetme ve cevabı bildirme hakkını belirtirken, cevap sadece talebin sonuçlandırılması süresini ve ücretsiz olması gerektiğini belirtir.
- [ ] **dm34** hakem: **correct**, relevance **relevant**, faithfulness 1.00, citation precision 1.00. Soru: Devlet memurları greve katılabilir mi? / Beklenen: Hayır; grev kararı, tertibi, propagandası ve greve katılmak yasaktır.
  - Ana hüküm: beklenen: Hayır; grev kararı, tertibi, propagandası ve greve katılmak yasaktır. / cevap: Hayır, devlet memurları greve katılamazlar (Madde 27 [K1]).
  - Cevap: Hayır, devlet memurları greve katılamazlar (Madde 27 [K1]).
  - Hakem gerekçesi: Cevap, sorunun sorduğu ana hükmü doğru bir şekilde ifade etmektedir.
- [ ] **dm06** hakem: **incorrect**, relevance **relevant**, faithfulness 1.00, citation precision 0.00. Soru: Memur tüketim kooperatifinin yönetim kurulunda görev alabilir mi? / Beklenen: Evet; üyesi olduğu yapı, kalkınma ve tüketim kooperatiflerinin yönetim ve denetim kurulu üyelikleri yasağın dışındadır.
  - Ana hüküm: beklenen: Evet; üyesi olduğu yapı, kalkınma ve tüketim kooperatiflerinin yönetim ve denetim kurulu üyelikleri yasağın dışındadır. / cevap: Hayır, memur tüketim kooperatifinin yönetim kurulunda görev alamazlar.
  - Cevap: Hayır, memur tüketim kooperatifinin yönetim kurulunda görev alamazlar. Bu durum [K1] madde 28'de belirtilmiştir: "Memurlar... tüketim kooperatifleri, kamu kurumu niteliğindeki meslek kuruluşları ve kanunla veya Cumhurbaşkanlığı kararnamesiyle kurulmuş yardım sandıklarının yönetim, denetim ve disiplin kurulları üyelikleri ile özel kanunlarda belirtilen görevler bu yasaklamanın dışındadır." Bu madde, memurların tüketim kooperatiflerindeki görev alamayacağına dair açık bir yasak içerdiği için cevap hayır olarak verilir.
  - Hakem gerekçesi: Cevap, sorunun doğru cevabının aksine yanlış bir hüküm veriyor. Soru memurların tüketim kooperatiflerinde görev alabilirler mi diye soruyor, ancak cevap yanlış bir şekilde hayır diyor.
- [ ] **kv04** hakem: **partial**, relevance **relevant**, faithfulness 0.71, citation precision 0.71. Soru: KVKK hangi durumlarda hiç uygulanmaz (tam istisna halleri)? / Beklenen: Kişisel/aile içi faaliyetler, anonimleştirilmiş resmi istatistik ve araştırma, sanat-tarih-edebiyat amaçlı işleme, milli güvenlik ve istihbarat faaliyetleri, yargı ve infaz işlemleri.
  - Ana hüküm: beklenen: KVKK'nın uygulanmasında belirli istisna halleri vardır. / cevap: KVKK'nın uygulanmasında belirli istisna halleri vardır.
  - Cevap: KVKK'nın uygulanmasında aşağıdaki hallerde tam istisna olarak uygulanmaz:  1. Kişisel verilerin, üçüncü kişilere verilmemek ve veri güvenliğine ilişkin yükümlülüklerle işlenmesi konusunda (Madde 28 a) [K1].  2. Kişisel verilerin resmi istatistik ile anonim hale getirilerek araştırma, planlama ve istatistik gibi amaçlarla işlenmesi (Madde 28 b) [K1].  3. Kişisel verilerin milli savunmayı, milli güvenliği, kamu güvenliğini, kamu düzenini, ekonomik güvenliği, özel hayatın gizliliğini veya kişilik haklarını ihlal etmemek veya suç teşkil etmemek kaydıyla sanat, tarih, edebiyat veya bilimsel amaçlar
  - Hakem gerekçesi: Cevap, sorunun sorduğu ana hükmü doğru bir şekilde ifade ediyor ancak bazı istisna durumları eksik ya da yanlış şekilde belirtilmiştir.
- [ ] **kv13** hakem: **correct**, relevance **relevant**, faithfulness 1.00, citation precision 1.00. Soru: Kişisel verilerin işlenmesinde uyulması gereken genel ilkeler nelerdir? / Beklenen: Hukuka ve dürüstlük kurallarına uygunluk, doğruluk ve güncellik, belirli-açık-meşru amaç, amaçla bağlantılı-sınırlı-ölçülü olma, gerekli süre kadar muhafaza.
  - Ana hüküm: beklenen: Kişisel verilerin işlenmesinde hukuka ve dürüstlük kurallarına uygunluk, doğruluk ve güncellik, belirli-açık-meşru amaç, amaçla bağlantılı-sınırlı-ölçülü olma, gerekli süre kadar muhafaza. / cevap: Kişisel verilerin işlenmesinde hukuka ve dürüstlük kurallarına uygunluk, doğruluk ve güncellik, belirli-açık-meşru amaç, amaçla bağlantılı-sınırlı-ölçülü olma, gerekli süre kadar muhafaza.
  - Cevap: Kişisel verilerin işlenmesinde uyulması gereken genel ilkeler şunlardır:  - Hukuka ve dürüstlük kurallarına uygun olma (MADDE 4 [K1]). - Doğru ve gerektiğinde güncel olma (MADDE 4 [K1]). - Belirli, açık ve meşru amaçlar için işlenme (MADDE 4 [K1]). - İşlendikleri amaçla bağlantılı, sınırlı ve ölçülü olma (MADDE 4 [K1]). - İşlendikleri amaç için gerekli olan süre kadar muhafaza edilme (MADDE 4 [K1]).
  - Hakem gerekçesi: Cevap, sorunun sorduğu genel ilkeleri doğru ve eksiksiz olarak verdi.
- [ ] **kv27** hakem: **incorrect**, relevance **relevant**, faithfulness 0.50, citation precision 0.50. Soru: Veri sorumlusuna yapılan başvuru ücretli midir? / Beklenen: Kural olarak ücretsizdir; işlem ayrıca bir maliyet gerektirirse Kurulun belirlediği tarifedeki ücret alınabilir.
  - Ana hüküm: beklenen: Kural olarak ücretsizdir; işlem ayrıca bir maliyet gerektirirse Kurulun belirlediği tarifedeki ücret alınabilir. / cevap: Hayır, veri sorumlusuna yapılan başvuru ücretli değildir.
  - Cevap: Hayır, veri sorumlusuna yapılan başvuru ücretli değildir. [K1] maddesine göre, veri sorumlusu talebinin sonuçlandırılması ücretsizdir, ancak maddede belirtilen durumlar hâlinde ücret alınabilir. Ancak, bu soru kapsamında veri sorumlusuna yapılan başvuru ücretli olmaz. [K1] [K2]
  - Hakem gerekçesi: Beklenen cevap, veri sorumlusuna yapılan başvurun genel olarak ücretsiz olduğunu ve ancak maliyet gerektiren durumlarda Kurulun belirlediği tarife ile ücret alınabileceğini belirtirken, cevap sadece ücretsiz olduğunu belirtiyor ve ücret alınabilecek durumları göz ardı ediyor.
