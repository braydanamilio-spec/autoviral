---
id: prompts
title: Prompt Nasıl Yazılır? Zayıf Bir İstemin Satır Satır Analizi
description: Zayıf bir yapay zeka isteminin satır satır analizi: her satırın size neye mal olduğunu, yeniden yazımı, şablonu ve test rutinini görün.
date: 2026-11-21
order: 4
resource: prompts
related: tokens, agents, free-workflow
value: Hangi alışkanlığın önce uygulanacağını gösteren hızlı bir karar çerçevesi, yapıştırılan metin için sınırlayıcılı bir şablon, beş vakalı bir test rutini ve sağlayıcı rehberi bağlantılarıyla hata biçimleri listesi.
verified: 2026-12-06
sources: Anthropic, Prompting best practices|https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices;;OpenAI, Prompt engineering guide|https://developers.openai.com/api/docs/guides/prompt-engineering;;OWASP GenAI, LLM01 Prompt Injection|https://genai.owasp.org/llmrisk/llm01-prompt-injection/;;OpenAI Help, What are tokens and how to count them|https://help.openai.com/en/articles/4936856-what-are-tokens-and-how-to-count-them
format: teardown
opening: question
---

Aynı yapay zeka neden birine keskin ve kullanışlı, diğerine soluk bir cevap veriyor? Çoğu zaman model aynıdır; fark istemdedir. Prompt (istem), bir yapay zeka modeline ne istediğinizi söylemek için verdiğiniz metindir. İyi istemler sihirli büyüler değildir; **yeterli bağlamla verilmiş net talimatlardır**. Durumunuz hakkında hiçbir şey bilmeyen yetkin bir yeni iş arkadaşına söyleyeceğiniz şeylerin aynısı.

Kural listesi vermek yerine bu rehberde **gerçekçi tek bir zayıf istemi** alıp satır satır parçalıyor ve yeniden kuruyoruz. Her düzeltme, tekrar kullanabileceğiniz bir alışkanlığa karşılık gelir. Bu, gündelik kullanıcılar için bir rehber; ürün geliştiriyorsanız ya da teknik kataloğu (düşünce zinciri, değerlendirme, yapılandırılmış çıktı) merak ediyorsanız sağlayıcıların kendi rehberlerini okuyun.

## Hasta: zayıf bir istem (örnek)

Aşağıdaki istem, bu analiz için **bizim yazdığımız bir örnektir**. İnsanların sık gönderdiği türden bir istemdir; gerçek birinden alıntı ya da kıyaslama değildir.

```
1  Sen dünyanın en iyi pazarlama uzmanısın. Derin bir nefes al.
2  Bülten için yeni kahve aboneliğimiz hakkında bir şeyler yaz.
3  İyi olsun, çok uzun olmasın, yaratıcı ama profesyonel olsun.
4  İşte notlarım: [yapıştırılmış üç sayfa not]
5  Hiç hata yapma.
```

Genelde dönen cevap: genel geçer, coşkulu bir paragraf, uydurma ayrıntılar, yanlış uzunluk ve herhangi bir ürün için yazılabilecek bir ton. Şimdi nedenini satır satır görelim.

## Analiz: her satır ne yapıyor?

Aşağıdaki alışkanlık numaraları: 1 amaç ve hedef kitle, 2 eksik bağlam, 3 çıktı biçimi, 4 örnekler, 5 küçük adımlar, 6 "iyi"nin tanımı, 7 editör gibi yinelemek.

**Satır 1: "dünyanın en iyi pazarlama uzmanı... derin bir nefes al."** Çoğunlukla halk inancı. Bir rol, modelin sözcük dağarcığını ve seviyeyi seçmesine yardım edebilir; ama pohpohlama ve ritüel sözler bilgi eklemez. Viral bir ipucuna güvenmek yerine değişiklikleri kendi işinizde deneyin. Satır ayrıca okurun kim olduğunu da söylemiyor. *Çözüm: yerine amaç ve hedef kitle yazın (alışkanlık 1).* Okuru adlandırmak modele neyi ekleyeceğini, neyi atlayacağını ve hangi tonu kullanacağını söyler.

> Zayıf: "Token'ı anlat."
> Daha iyi: "Token'ın ne olduğunu, yapay zeka API'si hiç kullanmamış bir esnafa anlat. Faturasının neden arttığını anlamak istiyor."

**Satır 2: "Yeni kahve aboneliğimiz hakkında bir şeyler yaz."** "Bir şeyler" türü, amacı ve harekete çağrıyı şansa bırakır. Model tahmin etmek zorunda kalır ve tahminleri sıklıkla sizinkinden farklıdır. *Çözüm: sonucun ne için olduğunu ve görevin tek bir işi olduğunu yazın (alışkanlık 1 ve 3).*

**Satır 3: "İyi olsun, çok uzun olmasın, yaratıcı ama profesyonel olsun."** Her sıfat ölçülemez. "Çok uzun olmasın"ın sayısı, "iyi"nin testi yok; "yaratıcı ama profesyonel" iki ayrı yöne çekiyor. *Çözüm: biçimi tarif edin ve kontrol edilebilir sınırlar verin: bir tablo, beş madde, 150 sözcüklük e-posta, adlandırılmış alanlar (alışkanlık 3).* Daha da iyisi bir örnek gösterin (alışkanlık 4). Anthropic'in [istem yazma rehberi](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices) örnekleri biçimi, tonu ve yapıyı yönlendirmenin en güvenilir yollarından biri olarak anar ve 3 ila 5 örnek önerir. OpenAI'ın [prompt mühendisliği rehberi](https://developers.openai.com/api/docs/guides/prompt-engineering) de birkaç çeşitli girdi-çıktı çifti önerir.

```
Ürün adlarını bu tarzda yeniden yaz:
Girdi: "Süper Mega Blender 3000"
Çıktı: "Blender 3000 - sessiz, 1,5 L hazne"
Girdi: "Ultra Temiz Süpürge X"
Çıktı:
```

Örneklerinizin gerçekten istediğinizi yansıttığından emin olun; model, tesadüfi olanlar dahil kalıpları kopyalar.

**Satır 4: yapıştırılmış notlar.** İçgüdü doğru (alışkanlık 2: modelin bilemeyeceği bağlamı verin) ama iki kusur var. Üç sayfa [token](@guide:tokens) harcar (OpenAI'ın [token yardım makalesi](https://help.openai.com/en/articles/4936856-what-are-tokens-and-how-to-count-them) nasıl sayılacağını anlatır) ve talimatı gömebilir; ayrıca veriyi talimattan ayıran hiçbir şey yok. *Çözüm: yalnızca zeki bir yabancının ihtiyaç duyacağı bilgiyi koyun ve yapıştırdığınız metni etiketlerle çevreleyin.* Görevin tek adım mı çok adım mı olduğuna da karar verin (alışkanlık 5): büyük işlerde önce bir taslak isteyin, inceleyin, sonra her bölümü ayrı isteyin.

**Satır 5: "Hiç hata yapma."** Kontrol edilemez, dolayısıyla hiçbir şeyi değiştirmez. İşe yarayan, modelin uyabileceği bir kuraldır: "Yalnızca notlardaki bilgiyi kullan", "Bir şey eksikse tahmin etmek yerine eksik olduğunu söyle" (alışkanlık 6). Dil modelleri kendinden emin ama yanlış metin üretebilir; bu yüzden olguları varsayımlardan ayırmalarını istemek ve önemli iddiaları kendiniz doğrulamak sorumlu kullanımın parçasıdır. [Halüsinasyon rehberimiz](@guide:hallucination) bunu daha da açıyor.

## Yeniden kuruluş: önce ve sonra

```diff
- Sen dünyanın en iyi pazarlama uzmanısın. Derin bir nefes al.
- Bülten için yeni kahve aboneliğimiz hakkında bir şeyler yaz.
- İyi olsun, çok uzun olmasın, yaratıcı ama profesyonel olsun.
- İşte notlarım: [yapıştırılmış üç sayfa not]
- Hiç hata yapma.
+ Rol: Küçük bir kahve kavurmahanesine yardım eden bir metin yazarısın.
+ Amaç: Yeni aboneliği mevcut müşterilere duyur; denemeye başlasınlar.
+ Hedef kitle: çekirdeklerimizi zaten alan ev baristaları; samimi ton, jargon yok.
+ Görev: Bülten için kısa bir tanıtım metni yaz.
+ Biçim: bir konu satırı, ardından 90 ile 110 sözcük, tek bir harekete çağrı cümlesiyle bitsin.
+ Kalite çıtası: Yalnızca <notlar> içindeki bilgiyi kullan. Fiyat ya da teslim tarihi yoksa "belirtilmemiş" yaz.
+ <notlar>
+ [üç sayfa değil, yalnızca ilgili paragraflar]
+ </notlar>
```

Neyin değiştiğine bakın: belirsiz beş satır, etiketli altı satıra ve çevrelenmiş bir bloğa dönüştü. Her etiket, modelin aksi hâlde tahmin edeceği bir soruyu yanıtlar. İstem biraz daha uzun, yani birkaç token daha pahalı; ama ikinci ve üçüncü düzeltme turlarına yol açan tahmini ortadan kaldırıyor.

## İlk cevaptan sonra: editör gibi düzeltin (alışkanlık 7)

İlk isteminiz bir taslaktır. Cevabı okuyun, boşluğu bulun, hedefli bir düzeltmeyle yanıt verin: "Daha kısa ve jargonsuz olsun." "Konu satırı kalsın, gövdeyi yeni başlayanlar için yeniden yaz." "Okurların ABD'de olduğunu varsaydın; okurlar Türkiye'de." Belirli geri bildirim, "tekrar dene"den iyidir. Sohbet uzayıp dağılırsa öğrendiklerinizin kısa özetiyle yeni bir sohbet açın; nedenini [bağlam penceresi rehberimiz](@guide:context) anlatıyor.

Cevap hâlâ zayıfsa nedenini bu tabloyla bulun:

| Belirti | Olası neden | Çözüm |
| --- | --- | --- |
| Çok genel | Hedef kitle ya da bağlam eksik | Kimin için olduğunu ve somut bir durumu ekleyin |
| Yanlış biçim | Biçim belirtilmemiş | Yapıyı ve uzunluğu belirtin |
| Çok uzun | Uzunluk sınırı yok | Sözcük sayısı ya da madde sayısı koyun |
| Uydurma bilgi | Model tahmin ediyor | Kaynak metin verin, emin değilse "bilinmiyor" desin |
| Bir kuralı yok sayıyor | Kural uzun istemde gömülü | Sona taşıyın, kısa ve açık yazın |
| Çalıştırmalar arasında tutarsız | Belirsiz talimat | Örnek ve kontrol listesi ekleyin |

## Tekrar kullanılabilir şablon

Kopyalayıp parantezleri doldurun. Her seferinde her satır gerekmez; net amaçlı ve biçimli kısa bir istek bile tek satırlık çoğu istemi geçer.

```
Rol: Sen [rol] olarak [hedef kitle] için yardım ediyorsun.
Amaç: [sonuç ne işe yarayacak].
Bağlam: [olgular, yapıştırılan materyal, kısıtlar].
Görev: [yapılacak somut iş].
Biçim: [yapı, uzunluk, ton].
Kalite çıtası: [uyulacak kurallar; emin değilsen söyle].
```

Her sohbette geçerli sürekli kurallar, bir sistem istemine konur; o da kendi mesajınız gibi bağlam penceresine sayılır.

## Derine inin

**Karar çerçevesi: önce hangi düzeltme?**

| Sorununuz | Önce deneyin | Ödünleşim |
| --- | --- | --- |
| Çıktı genel | Hedef kitle ve bağlam (alışkanlık 1 ve 2) | Daha uzun istem, daha çok token |
| Biçim sürekli kayıyor | Biçim, sonra örnek (alışkanlık 3 ve 4) | Model örneğinizdeki tesadüfi ayrıntıları kopyalayabilir |
| Muhakeme ya da çok parçalı görev bozuluyor | Adımlar (alışkanlık 5) | Daha çok tur, daha çok maliyet |
| Olgular yanlış | Kaynak metni yapıştırın, "bilinmiyor"a izin verin | Kaynağı sizin sağlamanız ve kontrol etmeniz gerekir |
| Her gün aynı sonuç lazım | Şablonu kaydedin ve test edin | Model değişince bakım |
| Cevaplar kendi belgelerinize dayanmalı | [RAG](@guide:rag) ya da kaynak metni yapıştırma | Getirme kalitesini ölçmeniz gerekir |

**Yapıştırılan materyal için şablon.** Güvenilmeyen metni çevreleyin ki model veriyi talimattan ayırabilsin. Hem OpenAI hem Anthropic rehberleri bunun için sınırlayıcılar ya da XML tarzı etiketler önerir:

```
<talimat>
<kaynak> içindeki metni [hedef kitle] için 5 maddede özetle.
Yalnızca <kaynak> içindeki bilgiyi kullan. Eksik bir şey varsa "belirtilmemiş" yaz.
</talimat>
<kaynak>
[metni buraya yapıştırın]
</kaynak>
```

Bu yardımcı olur ama sizi güvende kılmaz. Yapıştırılan metin bir web sayfasından ya da e-postadan geliyorsa kendi talimatlarını taşıyabilir. Modele herhangi bir araç vermeden önce OWASP'ın [prompt injection maddesini](https://genai.owasp.org/llmrisk/llm01-prompt-injection/) okuyun; araçların neyi değiştirdiği için [ajan rehberimize](@guide:agents) bakın.

**Beş vakalı test rutini (15 dakika).** Bir isteme güvenmeden önce beş gerçek girdide çalıştırın: ikisi tipik, biri çok kısa, biri dağınık, biri reddedilmesi ya da "bilinmiyor" denmesi gereken. Önce beklentinizi yazın, sonra karşılaştırın. OpenAI'ın rehberi, üretimdeki istemler için model sürümünü sabitlemeyi ve değerlendirme (eval) kurmayı da önerir.

**Hata biçimleri:**

- Kendiyle çelişmek ("kısa ol" ve "her şeyi kapsa").
- Aynı kuralı farklı sözcüklerle üç kez yapıştırmak.
- Hepsi birbirine benzeyen örnekler; model aşırı uyum sağlar.
- Bir kez işe yarayan isteme güvenmek. Girdiyi değiştirin.

**Gizlilik.** Veri politikasını anlayıp kabul etmediyseniz parolaları, özel müşteri verilerini ya da gizli belgeleri bir araca yapıştırmayın; konuşmaların modelleri geliştirmek için kullanılıp kullanılamayacağını da kontrol edin.

**Bu ne zaman geçerli değil?** Her istek aynı uzun talimatı taşıyorsa [istem önbellekleme](@guide:caching) maliyeti düşürebilir. Tek seferlik gündelik sorularda düz bir cümle yeterlidir. Otomatik hatlarda yapılandırılmış çıktı ve değerlendirme ekleyin. Muhakeme modelleri adım adım yönlendirmeye daha az ihtiyaç duyabilir; sağlayıcının güncel rehberine bakın. Bu alışkanlıkları kendimiz kıyaslamadık; sağlayıcı rehberlerinden ve pratikten geliyorlar, yukarıdaki istem de örnek niteliğindedir.

## Önemli çıkarımlar

- Zekice olan değil, belirli olan kazanır: amaç, hedef kitle, bağlam, biçim ve kalite çıtası.
- Sıfatları kontrol edilebilir sınırlarla değiştirin.
- Örnekler, üslubu tariften hızlı öğretir.
- Büyük işleri adımlara bölün ve hedefli geri bildirimle yineleyin.
- Modelden belirsizliği işaretlemesini isteyin, önemli olguları doğrulayın.
- İşe yarayan istemleri şablon olarak kaydedin.

Aşağıdaki ücretsiz [istem şablonu ve teşhis kopya kağıdını](@res:prompts) indirip bu alışkanlıkları elinizin altında tutabilirsiniz.

## Kaynaklar

**Son doğrulama: 2026-12-06.**

- [Anthropic: Prompting best practices](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices)
- [OpenAI: Prompt engineering guide](https://developers.openai.com/api/docs/guides/prompt-engineering)
- [OWASP GenAI: LLM01 Prompt Injection](https://genai.owasp.org/llmrisk/llm01-prompt-injection/)
- [OpenAI: What are tokens and how to count them](https://help.openai.com/en/articles/4936856-what-are-tokens-and-how-to-count-them)

## Sık sorulan sorular

### Bir istem ne kadar uzun olmalı?

Amacı, temel bağlamı ve biçimi içerecek kadar; fazlası değil. Kısa ve kesin bir istem, uzun ve belirsiz olandan iyidir.

### Yapay zekaya nazik olmalı mıyım?

Nezaket sonuç için isteğe bağlıdır; net talimatlar daha önemlidir. Sizi ve ekibinizi tutarlı ve rahat tutan tonu kullanın.

### İstemler her modelde aynı çalışır mı?

Alışkanlıklar iyi aktarılır ama modellerin üslubu ve güçlü yanları farklıdır. Bir istem zayıf kalırsa küçük değişiklikleri kullandığınız modelde deneyin.

### Sistem istemi ile kullanıcı istemi arasındaki fark nedir?

Sistem istemi, tüm konuşma için sürekli kuralları ve rolü belirler ve çoğu zaman uygulama ya da geliştirici tarafından konur. Kullanıcı istemi, o andaki isteğinizdir. İkisi de bağlam penceresine sayılır.

### Yapay zeka benim için istem yazabilir mi?

Evet. Modelden kaba bir fikri yapılandırılmış bir isteme çevirmesini ya da önce size açıklayıcı sorular sormasını isteyebilirsiniz. Güvenmeden önce sonucu gözden geçirin ve test edin.
