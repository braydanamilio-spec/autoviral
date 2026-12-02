# Prompt Nasıl Yazılır? İşe Yarayan 7 Alışkanlık

> Prompt nasıl yazılır? Öncesi-sonrası örneklerle yedi pratik alışkanlık, yeniden kullanılabilir bir şablon ve zayıf cevapları düzeltme yöntemi.

Prompt (istem), bir yapay zeka modeline ne istediğinizi söylemek için verdiğiniz metindir. Bu yazı gündelik kullanıcılar içindir. İyi istemler sihirli büyüler ya da gizli kalıplar değildir. Onlar, **yeterli bağlamla verilmiş net talimatlardır**; durumunuz hakkında hiçbir şey bilmeyen yetkin bir yeni iş arkadaşına vereceğiniz şeylerin aynısı. Bu rehber, büyük asistanların hepsinde sonuçları iyileştiren yedi alışkanlığı, yeniden kullanabileceğiniz bir şablonu ve hayal kırıklığı yaratan bir cevabı onarmanın basit bir yolunu veriyor. Yani **prompt nasıl yazılır** sorusuna uygulamalı bir yanıt.

## İstemler neden önemlidir?

Bir model, aldığı metinden yararlı bir cevap tahmin eder. İsteğiniz belirsizse model hedef kitleyi, uzunluğu, biçimi ve amacı tahmin etmek zorunda kalır ve tahminleri sıklıkla sizin aklınızdakinden farklı olur. Çözüm nadiren "daha zekice bir ifade"dir. Genellikle **daha belirli bilgidir**.

## Alışkanlık 1: Amacı ve hedef kitleyi belirtin

Zayıf: "Token'ı açıkla."

Daha iyi: "Token'ın ne olduğunu, hiç yapay zeka API'si kullanmamış bir küçük işletme sahibine açıkla. Faturasının neden arttığını anlamak istiyor."

Okuyucuyu belirtmek, modele neyi dahil edeceğini, neyi atlayacağını ve hangi tonu kullanacağını söyler. Amacı belirtmek, iyi bir cevabın nasıl göründüğünü anlatır.

## Alışkanlık 2: Modelin bilemeyeceği bağlamı verin

Model şirketinizi, dosyalarınızı, kısıtlarınızı ya da dün neyi denediğinizi bilmez. Önemli olguları ekleyin:

- kim olduğunuz ve görevin ne için olduğu
- ilgili arka plan; yapıştırılmış ya da özetlenmiş
- bütçe, son tarih, araçlar veya sözcük sınırı gibi kısıtlar
- şimdiye kadar denedikleriniz

Yine de her şeyi yapıştırmayın. Fazladan metin [token](https://aistepguide.com/tr/guides/yapay-zeka-token-nedir/) harcatır ve dikkati dağıtabilir. Zeki bir yabancının ihtiyaç duyacağı kadarını ekleyin.

## Alışkanlık 3: Çıktının tam olarak nasıl görüneceğini söyleyin

Biçimi tarif edin: bir tablo, beş madde, 150 sözcüklük bir e-posta, adlandırılmış alanları olan JSON, numaralı bir plan. Belirli bir sıra ya da başlık istiyorsanız onları sıralayın.

Zayıf: "Bülten için fikirler ver."

Daha iyi: "Yeni başlayan fotoğrafçılar için 8 bülten konusu öner. Çıktıyı üç sütunlu bir tablo olarak ver: başlık, tek cümlelik yaklaşım ve okurların neden açacağı."

## Alışkanlık 4: Bir örnek gösterin

İstediğiniz üslubun ya da yapının bir iki örneği, çoğu zaman paragraflarca açıklamadan daha iyidir. Buna **few-shot prompting** (birkaç örnekle istem) denir. Anthropic'in [istem rehberi](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices) örnekleri biçimi, tonu ve yapıyı yönlendirmenin en güvenilir yollarından biri sayıyor ve birkaç çeşitli örnek öneriyor; OpenAI'ın [istem mühendisliği rehberi](https://developers.openai.com/api/docs/guides/prompt-engineering) de birkaç farklı girdi-çıktı çifti tavsiye ediyor.

```
Ürün adlarını bu tarzda yeniden yaz:
Girdi: "Süper Mega Blender 3000"
Çıktı: "Blender 3000 - sessiz, 1,5 L hazne"
Girdi: "Ultra Temiz Süpürge X"
Çıktı:
```

Örneklerinizin gerçekten istediğinizle uyuştuğundan emin olun; çünkü model tesadüfi olanlar dahil örneklerin örüntülerini kopyalar.

## Alışkanlık 5: Büyük işleri adımlara bölün

Büyük ve karmaşık istekler karışık cevaplar üretir. İşi bölün:

1. Bir taslak (iskelet) isteyin.
2. İnceleyin ve düzeltin.
3. Her bölümü sırayla isteyin.
4. Son olarak bir kontrol listesine göre nihai düzenleme isteyin.

Modelden önce plan yapmasını da isteyebilirsiniz: "Yazmadan önce atacağın adımları ve eksik olan bilgileri listele." Modelin soru sormasına izin vermek çoğu zaman birkaç tur düzeltmeden kurtarır.

## Alışkanlık 6: "İyi"nin ne demek olduğunu tanımlayın

Modele karşılaştırabileceği ölçütler verin: "Yalnızca aşağıdaki metindeki olguları kullan", "Cümleleri 20 sözcüğün altında tut", "Her iddia için paragraf numarasını belirt", "Emin değilsen tahmin etmek yerine öyle söyle."

Son talimat önemlidir. Dil modelleri kendinden emin ama yanlış metin üretebilir. Onlardan olguları varsayımlardan ayırmalarını istemek ve önemli iddiaları kendiniz doğrulamak, bunları sorumlu kullanmanın bir parçasıdır.

## Alışkanlık 7: Bir editör gibi yineleyin

İlk isteminiz bir taslaktır. Cevabı okuyun, boşluğu bulun ve hedefli bir düzeltmeyle yanıtlayın:

- "Daha kısa olsun ve jargonu çıkar."
- "1. ve 3. bölümleri koru, 2. bölümü yeni başlayanlar için yeniden yaz."
- "ABD'li bir kitle varsaydın. Okurlar Türkiye'de."

Belirli geri bildirim, "tekrar dene"den iyidir. Konuşma uzayıp dağılırsa, öğrendiklerinizin kısa bir özetiyle yeni bir sohbet başlatın. Bunun neden işe yaradığını [bağlam penceresi rehberimizde](https://aistepguide.com/tr/guides/baglam-penceresi-nedir/) bulabilirsiniz.

## Yeniden kullanılabilir bir istem şablonu

Bunu kopyalayın ve köşeli parantezleri doldurun:

```
Rol: Sen [hedef kitleye] yardım eden bir [rol]sün.
Amaç: [sonucun ne için kullanılacağı].
Bağlam: [olgular, yapıştırılan materyal, kısıtlar].
Görev: [yapılacak somut iş].
Biçim: [yapı, uzunluk, ton].
Kalite ölçütü: [uyulacak kurallar; emin değilsen söyle].
```

Her satıra her seferinde ihtiyacınız yok. Net bir amacı ve biçimi olan kısa bir istek bile tek satırlık çoğu istemi geride bırakır.

## Zayıf bir cevabı düzeltme: hızlı teşhis

| Belirti | Olası neden | Çözüm |
| --- | --- | --- |
| Çok genel | Hedef kitle ya da bağlam eksik | Kimin için olduğunu ve somut bir senaryoyu ekleyin |
| Yanlış biçim | Biçim belirtilmemiş | Yapıyı ve uzunluğu belirtin |
| Çok uzun | Uzunluk sınırı yok | Sözcük sayısı ya da madde sayısı belirleyin |
| Uydurma bilgiler | Model tahmin yürütüyor | Kaynak metin verin, emin değilse "bilinmiyor" demesini isteyin |
| Bir kuralı yok sayıyor | Kural uzun istemin içinde kaybolmuş | Kuralı sona taşıyın, kısa ve açık yazın |
| Çalıştırmalar arası tutarsız | Belirsiz talimat | Bir örnek ve bir kontrol listesi ekleyin |

## "Sihirli sözcükler" işe yarar mı?

"Derin bir nefes al" ya da "dünyanın en iyi uzmanısın" gibi ifadeler çoğunlukla halk inanışıdır. Rol talimatları, modelin sözcük dağarcığını ve düzeyi seçmesine yardımcı olabilir; ama somut bir görev, bağlam ve biçim çok daha önemlidir. Viral bir ipucuna güvenmek yerine değişiklikleri kendi göreviniz üzerinde test edin.

## Güvenlik ve gizlilik temelleri

Bir aracın veri politikasını anlayıp kabul etmediğiniz sürece parolaları, özel müşteri verilerini ya da gizli belgeleri o araca yapıştırmayın. Kullandığınız uygulamanın ayarlarında, konuşmaların modelleri iyileştirmek için kullanılıp kullanılamayacağını kontrol edin. Daha geniş bir çerçeve için [güvenli yapay zeka kullanımı rehberimize](https://aistepguide.com/tr/guides/yapay-zeka-guvenli-kullanim/) göz atabilirsiniz.

## Örnek: zayıf bir istemin güçlü bir isteme dönüşmesi

Zayıf istem: "Toplantı notlarını özetle."

Güçlü istem: "Aşağıdaki toplantı notlarını, toplantıya katılmamış bir proje yöneticisi için özetle. Çıktıyı üç başlıkta ver: alınan kararlar, açık kalan sorular, kişi bazında sonraki adımlar. Her başlık en fazla beş madde olsun. Notlarda geçmeyen bir bilgiyi ekleme; emin olmadığın yerde 'notlarda belirtilmemiş' yaz."

İkinci istem hedef kitleyi, biçimi, uzunluğu ve kalite ölçütünü içerir; hepsi yukarıdaki alışkanlıkların doğrudan uygulamasıdır. Cevap yine de sizi tatmin etmezse, tek bir noktayı hedefleyen kısa bir düzeltme yapın: "Kararları tarihleriyle birlikte yaz."

## Derinlemesine: hangi alışkanlıkla başlamalı?

**Karar çerçevesi.**

| Sorununuz | Önce şunu deneyin | Takas |
| --- | --- | --- |
| Çıktı genel ve sıradan | Alışkanlık 1 ve 2 (hedef kitle, bağlam) | Daha uzun istem, daha çok token |
| Biçim sürekli kayıyor | Alışkanlık 3, sonra 4 (örnek) | Model örneğinizdeki tesadüfi ayrıntıları kopyalayabilir |
| Muhakeme ya da çok parçalı görev bozuluyor | Alışkanlık 5 (adımlar) | Daha çok tur, daha çok maliyet |
| Olgular yanlış | Kaynak metni yapıştırın, "bilinmiyor" demeye izin verin | Kaynağı sizin sağlamanız ve kontrol etmeniz gerekir |
| Her gün aynı sonuç lazım | Şablon kaydedin ve test edin | Model değişince bakım gerekir |

**Yapıştırılan metin için şablon.** Güvenilmeyen metni sınırlayın ki model veriyi talimattan ayırabilsin. Hem OpenAI hem Anthropic rehberleri bunun için ayraçlar ya da XML tarzı etiketler öneriyor:

```
<instructions>
<source> içindeki metni [hedef kitle] için 5 maddede özetle.
Yalnızca <source> içindeki olguları kullan. Bir şey eksikse "belirtilmemiş" yaz.
</instructions>
<source>
[metni buraya yapıştırın]
</source>
```

Bu yardımcı olur ama sizi güvende kılmaz. Yapıştırdığınız metin bir web sayfasından ya da e-postadan geliyorsa kendi talimatlarını içerebilir; modele herhangi bir araç vermeden önce OWASP'ın [prompt injection maddesine](https://genai.owasp.org/llmrisk/llm01-prompt-injection/) bakın.

**Beş vakalı test rutini (15 dakika).** Bir isteme güvenmeden önce onu beş gerçek girdide çalıştırın: ikisi tipik, biri çok kısa, biri dağınık, biri de reddedilmesi ya da "bilinmiyor" diye yanıtlanması gereken. Önce ne beklediğinizi yazın, sonra karşılaştırın. OpenAI rehberi ayrıca üretimdeki istemler için model sürümünü sabitlemeyi ve değerlendirme (eval) kurmayı öneriyor.

**Hata biçimleri:**

- Kendiyle çelişmek ("kısa ol" ve "her şeyi kapsa").
- Aynı kuralı üç kez, farklı sözcüklerle yapıştırmak.
- Hepsi birbirinin aynısı örnekler; model ezberler.
- Bir kez işe yarayan isteme güvenmek. Girdiyi çeşitlendirin.
- Viral bir istemi kanıtlanmış saymak. Yedi alışkanlığı biz ayrıca kıyaslamadık; satıcı rehberlerinden ve uygulamadan geliyorlar.

**Bu öneriler ne zaman geçerli değil?** Tek seferlik, gündelik sorularda düz bir cümle yeterlidir. Otomatik süreçlerde yapılandırılmış çıktı ve değerlendirme eklemeniz gerekir. Muhakeme modelleri adım adım yönlendirmeye daha az ihtiyaç duyabilir; satıcınızın güncel rehberine bakın.

## Önemli çıkarımlar

- Zekice olan değil, belirli olan kazanır: amaç, hedef kitle, bağlam, biçim ve kalite ölçütü.
- Örnekler, üslubu açıklamalardan daha hızlı öğretir.
- Büyük işleri adımlara bölün ve hedefli geri bildirimle yineleyin.
- Modelden belirsizliği belirtmesini isteyin ve önemli olguları doğrulayın.
- İşe yarayan istemleri şablon olarak kaydedin.

Bu alışkanlıkları elinizin altında tutmak için aşağıdaki ücretsiz [prompt şablonu ve teşhis kopya kağıdını](https://aistepguide.com/tr/resources/prompt-sablonu-kopya-kagidi/) indirin. İlgili okuma: uydurma cevaplar için [halüsinasyon rehberi](https://aistepguide.com/tr/guides/yapay-zeka-halusinasyon-nedir/), ajanlar için [yapay zeka ajanları](https://aistepguide.com/tr/guides/yapay-zeka-ajanlari/).

**Kaynaklar (kontrol: 2026-12-02)**

- [Anthropic: Prompting best practices](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices)
- [OpenAI: Prompt engineering guide](https://developers.openai.com/api/docs/guides/prompt-engineering)
- [OWASP GenAI: LLM01 Prompt Injection](https://genai.owasp.org/llmrisk/llm01-prompt-injection/)

## Sık sorulan sorular

### Bir istem ne kadar uzun olmalı?

Amacı, temel bağlamı ve biçimi içerecek kadar uzun, fazlası değil. Kısa ve kesin bir istem, uzun ve belirsiz olandan iyidir.

### Yapay zekaya nazik davranmalı mıyım?

Sonuç için nezaket şart değildir; net talimatlar daha önemlidir. Sizi tutarlı kılan ve ekibinizi rahat ettiren tonu kullanın.

### İstemler her modelde aynı şekilde çalışır mı?

Alışkanlıklar iyi aktarılır; ama modellerin üslupları ve güçlü yanları farklıdır. Bir istem beklenenin altında kalırsa, kullandığınız model üzerinde küçük değişiklikleri test edin.

### Sistem istemi ile kullanıcı istemi arasındaki fark nedir?

Sistem istemi, tüm konuşma için kalıcı kuralları ve rolü belirler; çoğunlukla uygulama ya da geliştirici tarafından yerleştirilir. Kullanıcı istemi, o anki isteğinizdir. İkisi de bağlam penceresine dahildir.

### Yapay zeka istemlerimi yazabilir mi?

Evet. Bir modelden kaba bir fikri yapılandırılmış bir isteme dönüştürmesini ya da önce size açıklayıcı sorular sormasını isteyebilirsiniz. Sonucu gözden geçirin ve güvenmeden önce test edin.

---
AI Step Guide · https://aistepguide.com/tr/guides/prompt-nasil-yazilir/
