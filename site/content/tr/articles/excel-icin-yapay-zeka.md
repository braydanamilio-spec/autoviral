---
id: ai-for-excel
title: Excel İçin Yapay Zeka: Formülleri Düzeltin ve Doğrulayın
description: Excel tablolarında yapay zekayla formülleri açıklayın, düzeltin ve yazın; sonra kendinden emin yanlış bir cevap rapora girmesin diye sonucu doğrulayın.
date: 2026-12-30
publish_at: 2026-12-30T06:00
order: 114
category: workflows
tags: Excel için yapay zeka|tablo formülleri|veri kontrolü
tagkeys: ai-excel|spreadsheet-formulas|data-checking
flow: Sorunu anlatın>Güvenli bir örnek paylaşın>Formülü ve açıklamasını alın>Bilinen satırlarda deneyin>Belgeleyip yeniden kullanın
glance: En iyi kullanım=Formül açıklamak ve düzeltmek|Asla paylaşmayın=Gerçek kişisel ya da müşteri verisi|Her zaman=Elle kontrol edebileceğiniz satırlarda deneyin
anchors: Excel için yapay zeka|Excel formülü yapay zeka|ChatGPT Excel|yapay zeka ile Excel formülü düzeltme|Excel yapay zeka
sources: Microsoft Support: Get started with Copilot in Excel|https://support.microsoft.com/en-us/copilot-excel;;Microsoft Support: Evaluate a nested formula one step at a time|https://support.microsoft.com/en-us/excel/evaluate-a-nested-formula-one-step-at-a-time;;Anthropic: prompting best practices|https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices;;OpenAI Help: data controls FAQ|https://help.openai.com/en/articles/7730893-data-controls-faq
related: prompts, hallucination, best-free-ai-tools, ai-for-research-papers
level: Başlangıç
verified: 2026-12-02
value: Formül hataları için bir müdahale kılavuzu (boş metin çarpımında #VALUE! tuzağı, metin olarak saklanan sayılar, sondaki boşluklar, sürüm farkları) ve yapay zekanın yazdığı formülün doğruluğunu kanıtlayan kopyalanabilir kontrol formülleri.
format: troubleshooting
opening: myth
approved: 2026-12-05 owner standing rule 2026-12-04: web articles publish when QA passes; translation reviewed by a separate AI agent (owner decision 2026-12-05 relayed by coordinating session: no native review)
---

**Efsane: formülü yapay zeka yazdıysa ve Excel bir sayı gösteriyorsa, sayı doğrudur.** Değildir. Excel yalnızca formülün geçerli olduğunu denetler, sizin kastettiğiniz anlama geldiğini değil. Bir formül hata vermeden çalışıp yine de yanlış satırları toplayabilir, sonunda boşluk olan adları atlayabilir ya da çok erken yuvarlayabilir. **Excel tablolarında yapay zeka**, açıklamakta ve taslak çıkarmakta mükemmel, kendi kendinin hakemi olarak ise güvenilmezdir.

Bu yüzden sayfa, sorunun gerçekte karşınıza çıktığı biçimde, yani belirtiye göre düzenlendi. Gördüğünüzü bulun, olası nedenleri sırayla işleyin, her birini hızlı bir kontrolle doğrulayın, sonra çözümü uygulayın. Fikirler Excel, Google E-Tablolar ve benzeri araçlar için geçerlidir.

**Türkçe Excel notu.** Bu sayfadaki formüller ve hata kodları İngilizce adlarıyla yazılmıştır. Türkçe Excel'de adlar farklıdır (örneğin SUMIFS yerine ÇOKETOPLA, IF yerine EĞER, TRIM yerine KIRP, ISNUMBER yerine ESAYIYSA, #VALUE! yerine #DEĞER!) ve bağımsız değişkenler genellikle noktalı virgülle ayrılır. Asistana Excel'inizin dilini de söyleyin.

| Gördüğünüz | Gidin |
| --- | --- |
| Birçok satırda #VALUE! | Belirti 1 |
| Sessizce yanlış toplam ya da yalnız 2. satırda doğru | Belirti 2 |
| #N/A, #NAME? ya da reddedilen yapıştırılmış formül | Belirti 3 |
| Hata yok ama güvenmiyorsunuz | Çözümü kanıtlayın |

## Buradan başlayın: asistana ne vermeli

Model, göstermediğiniz sürece çalışma kitabınızı göremez; sütunları, aralıkları ve veri türlerini tahmin eder. Gerçek değerlerin yerine uydurma değerler koyarak ona şunu verin:

```text
Windows'ta Microsoft 365 için Excel kullanıyorum. A sütunu: ürün kodları (metin). B sütunu: miktarlar
(sayı, bazıları boş). "Prices" sayfası: A'da kodlar, B'de birim fiyatlar. C sütunu miktar x fiyatı
göstermeli, miktar boşsa hiçbir şey göstermemeli.
Formül: [formül]. Hata: [tam hata iletisi].
Neyin yanlış olduğunu açıkla, 2. satır için düzeltilmiş bir formül ver ve elle kontrol edebileceğim üç test durumu ver.
```

En önemlisi son cümledir: asistanı doğru cevabın nasıl görüneceğini söylemeye zorlar. On ya da daha az anonimleştirilmiş satır kullanın. Adları, e-postaları ve tutarları değiştirin, aracınızın veri denetimlerine bakın (OpenAI seçeneklerini [veri denetimleri SSS](https://help.openai.com/en/articles/7730893-data-controls-faq) sayfasında anlatır) ve işvereninizin kurallarına uyun; [yapay zekayı güvenli kullanma](@guide:safety) rehberine bakın. [İstem yazma rehberimiz](@guide:prompts) ve [Anthropic'in istem yazma önerileri](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices) bağlamın sonucu neden değiştirdiğini açıklar. Microsoft'un kendi asistanı [Excel'de Copilot'u kullanmaya başlama](https://support.microsoft.com/en-us/copilot-excel) sayfasında anlatılır; neye erişebileceğiniz planınıza, platformunuza ve ayarlarınıza bağlıdır.

## Belirti 1: birçok satırda #VALUE!

**Olası nedenler, en yaygından başlayarak**

1. Üstteki bir formül `""` (boş metin) döndürüyor. Bu metindir ve metni çarpmak #VALUE! verir. Bir sütunda kırk hata bulunan tipik bir aylık rapor çoğu zaman tam olarak buna dayanır.
2. Metin olarak saklanan sayılar, örneğin CSV içe aktarımından gelenler.
3. Bir sayı hücresinde fazladan bir boşluk ya da bölünemez boşluk.
4. Tek değer beklenen yere aralık verilmesi.

**Doğrulayın.** Hata veren bir hücreye tıklayın, sonra Formulas > Evaluate Formula yolunu kullanın; Microsoft bunu [iç içe bir formülü adım adım değerlendirme](https://support.microsoft.com/en-us/excel/evaluate-a-nested-formula-one-step-at-a-time) sayfasında anlatır. Hataya ya da metne dönüşen ilk parçaya kadar adım adım ilerleyin. Metin olarak saklanan sayıları saymak için (aralığı uyarlayın):

```excel
=SUMPRODUCT(NOT(ISNUMBER(B2:B100))*(B2:B100<>""))
```

0'dan büyük her sonuç, bazı girişlerin metin olduğu anlamına gelir.

**Çözüm.** 1. neden için `""` yerine 0 döndürün ve sıfırları sayı biçimiyle gizleyin ya da kullanan formülü koruyun: `=IF(C2="", "", C2*D2)`. 2. ve 3. nedenler için yardımcı bir sütunda dönüştürün ve formülü ona yönlendirin.

## Belirti 2: toplam yanlış ya da yalnız 2. satır doğru görünüyor

Hata gösterilmez; tehlikeli olan da budur.

**Olası nedenler**

1. Sonunda boşluk olan adlar: SUMIFS, "Acme " ile "Acme" metnini eşleştirmez.
2. Yeni satırlara yetişmeyen bir aralık ya da sabit aralıklarla karışmış tüm sütun başvuruları.
3. Çok erken uygulanan yuvarlama; küçük farklar birikir.
4. İki kez sayılan yinelenen kayıtlar ya da atlanması gerekirken sıfır sayılan boşluklar.

**Doğrulayın.** Tek bir müşteriyi filtreleyin ve tutarları elle toplayın. Sonra uç satırları sınayın: boş, yinelenen, negatif, metin değeri ve siparişi olmayan bir müşteri (hata yerine 0 mı gösteriyor?).

**Çözüm.** Adları yardımcı sütunda `=TRIM(A2)` ile temizleyin, yeni satırlar otomatik katılsın diye tablo kullanın ve yalnızca en sonda bir kez yuvarlayın. Asistandan zekice yazılmış tek satır yerine "yeni başlayan birinin bakımını yapabileceği bir sürüm" isteyin.

## Belirti 3: #N/A, #NAME? ya da formül reddediliyor

**Olası nedenler**

1. Sürümünüzde olmayan bir işlev yüzünden **#NAME?** ya da ret. `XLOOKUP`, Microsoft 365 ve Excel 2021'de vardır; Excel 2016 veya 2019 gibi eski sürümlerde yoktur.
2. **Bölge ayarı.** Bazı bölge ayarları bağımsız değişkenler arasında virgül yerine noktalı virgül kullanır; yapıştırılan formül yalnızca bu yüzden reddedilir.
3. Anahtarı bulamayan tam eşleşmeli aramadan **#N/A**: yine sondaki boşluklar ya da bir tarafta sayı, öbür tarafta metin.
4. Modellerin bazen ürettiği, yer değiştirmiş bağımsız değişken sırası.

**Doğrulayın.** Asistana sürümünüzü ve bölge ayarınızı söyleyin; sorun XLOOKUP ise INDEX/MATCH alternatifi isteyin. Arama anahtarını iki tarafta da `=ISNUMBER(A2)` ile kontrol edin.

**Çözüm.** Uyumlu işlevi kullanın, bölge ayarınız gerektiriyorsa virgülleri noktalı virgülle değiştirin ve anahtar sütunları temizleyin.

## Çözümü kanıtlayın: yazara güvenmeyen kontrol hücreleri

Formülü kim yazmış olursa olsun, bağımsız ikinci bir yöntem ekleyin. F sütununda, bir Orders sayfasından SUMIFS ile hesaplanan müşteri bazlı toplamlar varsa:

```excel
=IF(ROUND(SUM(Orders!C:C)-SUM(F2:F50),2)=0, "OK", "MISMATCH")
```

Listede eksik bir müşteri ya da fazladan boşluk içeren bir ad, bu hücrede MISMATCH gösterir. Hiç düzenlemediğiniz bir ham veri sayfası tutun, formülleri başka bir sayfada kurun, girdileri formüllerden farklı renklendirin ve karmaşık formüllerin amacını bir açıklama notuna yazın. Yapay zeka size açıkladıktan sonra bir formülü iş arkadaşınıza anlatamıyorsanız, onu sadeleştirin.

## Derine inin: hangi araç ve ne zaman geçerli değil

400 karakterlik bir formül yazdırmadan önce asistana hangi yaklaşımın uygun olduğunu sorun.

| İhtiyaç | Kullanın | Bedeli |
| --- | --- | --- |
| Tek seferlik hesap | Formül | Hızlı, ama mantık hücrelerde gizli |
| Dağınık içe aktarımları tekrar tekrar temizlemek | Power Query (Get & Transform) | Yinelenebilir adımlar; öğrenme eğrisi var |
| Büyük ya da düzenli veri akışları | Betik ya da veritabanı | Daha çok kurulum, daha kolay test |

İlgili tuzaklar: büyük dosyaları yavaşlatan uçucu (volatile) işlevler ve bir aralığı ya da yuvarlamayı sessizce değiştiren yapay zeka "düzeltmeleri". Güvenmeden önce doğrulama alışkanlığı, [yapay zeka ile makale okumada](@guide:ai-for-research-papers) olduğu gibi araştırma verisine de uygulanır. Kendinden emin yanlış cevaplar, [yapay zeka halüsinasyonları](@guide:hallucination) rehberinde anlatılan örüntüdür; ücretsiz bir asistanı da [en iyi ücretsiz yapay zeka araçları](@guide:best-free-ai-tools) listemizde kolayca bulursunuz.

**Bu ne zaman geçerli değil?** Tablo finansal raporlamayı, denetimleri ya da düzenlemeye tabi rakamları besliyorsa, önce kurumunuzun inceleme ve değişiklik kontrol süreci gelir; yapay zeka önerileri yalnızca taslaktır. Tek seferlik kişisel bir liste için bu kadar kontrol gereğinden fazladır.

## Sonraki adımı atın

Ücretsiz [yapay zeka doğrulama kontrol listemizi](@res:hallucination) yazdırın ya da kaydedin ve üzerinde çalıştığınız tablonun yanında tutun. Sorular, yapay zeka destekli formülleri dürüst tutan sorularla aynıdır: bu nereden geldi, ikinci bir yöntemle doğrulayabilir miyim ve uç durumlarda ne oluyor? Her tabloda yeniden kullanabileceğiniz bir rutin için bunu [prompt mühendisliği rehberiyle](@guide:prompt-engineering-guide) birlikte kullanın.

## Önemli çıkarımlar

- Sayı döndüren bir formül, sayının doğru olduğunun kanıtı değildir.
- Belirtiden başlayın, nedenleri sırayla işleyin ve her birini hızlı bir kontrolle doğrulayın.
- Asistana sürümünüzü, sütun içeriklerini ve tam hatayı verin; test durumları isteyin.
- Bir mutabakat kontrol hücresi ekleyin ve paylaştığınız verileri anonimleştirin.

## Sık sorulan sorular

### ChatGPT Excel formüllerini düzeltebilir mi?

Evet. Formülü, hatayı ve sütunlarınızın açıklamasını verdiğinizde çoğu zaman neden başarısız olduğunu açıklayıp düzeltilmiş bir formül önerebilir. Dosyanızı göremez; bu yüzden sonucu elle hesaplayabileceğiniz satırlarda deneyin.

### Tablomu bir yapay zeka aracına yüklemek güvenli mi?

Düşünmeden değil. Tablolar çoğu zaman kişisel ya da gizli bilgi içerir. Anonimleştirilmiş örnekler kullanın, aracın veri ayarlarını kontrol edin ve işvereninizin politikasına uyun. Hassas dosyalar için yalnızca kurumunuzun onayladığı araçları kullanın.

### Excel için en iyi yapay zeka hangisi?

Kurulumunuza bağlıdır. Copilot gibi yerleşik asistanlar, sunulduğu yerde gerçek çalışma kitabınız üzerinde çalışır. Genel sohbet botları ise esnektir ve formül açıklamakta işe yarar. Kullanılabilirlik ve sınırlar değişir; güncel yardım sayfalarına bakın ve küçük bir örnek deneyin.

### Yapay zeka neden çalışmayan bir formül veriyor?

Yaygın nedenler şunlardır: düzeninizle ilgili eksik bağlam, Excel sürümünüzde olmayan bir işlev, karışmış bağımsız değişken sırası ya da sayı yerine metin olarak saklanan veriler. Daha çok ayrıntı verin ve sorunu yakalamak için test durumları isteyin.

### Yapay zeka Excel'deki dağınık veriyi temizleyebilir mi?

Sütunları bölme, kırpma ve standartlaştırma için formüller, metin işlevleri ya da adımlar önerebilir. Bunları önce verinizin bir kopyasına uygulayın ve herhangi bir şeyi değiştirmeden önce sonuçlardan bir örneği asılla karşılaştırın.
