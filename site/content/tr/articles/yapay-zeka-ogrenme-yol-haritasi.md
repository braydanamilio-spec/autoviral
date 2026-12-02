---
id: ai-learning-roadmap
title: Yapay Zeka Öğrenme Yol Haritası: 1 Saatte 30 Günlük Plan
description: Yapay zeka öğrenme yol haritanızı bir saatte kurun: altı kilometre taşıyla 30 günlük plan, öğrenme günlüğü ve ilk gününüz hazır olsun.
date: 2026-12-21
publish_at: 2026-12-21T06:00
order: 130
category: basics
tags: yol haritası|yeni başlayanlar|öğrenme planı
tagkeys: roadmap|beginners|learning-plan
flow: Temelleri öğren>İstem yaz>Araçları dene>Küçük proje yap>Güvenle kullan
glance: Süre=30 gün, günde kısa çalışma|Hedef=Meraktan işe yarar kullanıma|Yöntem=Hafta hafta, uygulamalı
anchors: yapay zeka öğrenme yol haritası|yapay zeka nasıl öğrenilir|yapay zeka öğrenme planı|yapay zekaya nereden başlanır|yeni başlayanlar için yapay zeka
sources: OpenAI istem mühendisliği rehberi|https://developers.openai.com/api/docs/guides/prompt-engineering;;Anthropic istem mühendisliği belgeleri|https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/overview;;Model Context Protocol resmî sitesi|https://modelcontextprotocol.io/;;NIST Yapay Zeka Risk Yönetimi Çerçevesi|https://www.nist.gov/itl/ai-risk-management-framework
related: tokens, prompts, agents, safety
level: Başlangıç
verified: 2026-12-02
value: A 30-day plan with a stated-assumption time calculation, a decision table for what to learn next by job type, and a copy-paste self-quiz prompt, plus honest limits on who this plan is not for.
format: mini-project
opening: question
---

Neden altı açık sekme, yarım izlenmiş üç kurs ve birikmiş bülten yığını, yapay zeka hakkında başladığınızdan daha az şey bildiğiniz hissini veriyor? Çünkü bilgi bir yol değildir. İşe yarayan şey, sırası olan kısa bir plan, öğrendiklerinizi yazacağınız bir yer ve işe yaradığını kanıtlayacağınız bir yöntemdir.

Bu mini proje tam olarak bunu 45 ila 60 dakikada kurar. Sonunda önümüzdeki 30 gün için tek sayfalık bir **yapay zeka öğrenme yol haritanız** (günde yaklaşık yirmi dakika, kodlama yok), bir öğrenme günlüğünüz ve bitmiş bir birinci gününüz olacak. Ay sonunda uzman olmayacaksınız; ama temel fikirleri anlayacak, işe yarar istemler yazacak, araçları güvenle kullanacak ve kendinize ait bir iş akışına sahip olacaksınız.

## Ne inşa edeceksiniz?

Bir not uygulaması ya da metin dosyası, bir takvim ve ücretsiz bir asistan hesabı yeter. Biten yol haritası dört parçalı tek bir nottur: zaman bütçesi, dört haftalık tablo, her gün dolduracağınız günlük ve 30. günden sonrası için seçilmiş bir yön.

Bu plan, bir sohbet asistanını birkaç kez kullanmış ve daha iyi kullanmak isteyen, bilgisayar mühendisliği diploması olmadan terimleri öğrenmek isteyen ve uzun derslerden çok küçük uygulamalı projeleri seven biri için. Sıfırdan makine öğrenmesi modeli kurmak istiyorsanız matematik ve programlamada daha derin bir yola ihtiyacınız var; Google'ın [Machine Learning Crash Course](https://developers.google.com/machine-learning/crash-course) kursu bunun için sonraya saklayabileceğiniz saygın bir başlangıç noktasıdır. Bu yol haritası yapay zekayı iyi **kullanmak** içindir.

## İnşa: altı kilometre taşı

### Kilometre taşı 1 (5 dakika): Zaman bütçenizi belirleyin

30 gün boyunca yirmi dakika, 600 dakika yani 10 saattir. Bu sayıyı notunuzun en üstüne yazın. Dört gün aksatırsanız 26 oturum, yaklaşık 8,7 saat eder; projeler küçük olduğu için yine yeter. Takviminiz haftada yalnızca iki yirmi dakikalık boşluğa izin veriyorsa planı acele etmek yerine yaklaşık 15 haftaya yayın, çünkü konuların sırası hızdan önemlidir.

**Beklenen sonuç:** notunuzda "20 dk x 30 gün = 600 dk" gibi tek bir satır ve gerçekten tutabileceğinize inandığınız oturum sayısı.

### Kilometre taşı 2 (10 dakika): Öğrenme günlüğünü açın

İkinci bir not açın ve şu başlığı yapıştırın:

```
tarih | ne yaptım (rehber / alıştırma) | artık anlatabildiğim tek şey | işe yaradığını nasıl kontrol ettim
[TARİH] | [örn. 5. gün halüsinasyon alıştırması] | [tek cümle] | [örn. 3 kaynağa baktım, 1'i yoktu]
```

Asıl önemli olan son sütundur. "Kontrol ettim" demek okumayı kanıta çevirir ve çıktıları doğrulama alışkanlığını yerleştirir.

**Beklenen sonuç:** dört sütunlu boş bir günlük, her gün göreceğiniz bir yerde duruyor.

### Kilometre taşı 3 (20 dakika): Dört haftayı doldurun

Aşağıdaki tabloyu yol haritası notunuza kopyalayın, her rehberi bir kez açıp doğru olduğundan emin olun ve atlamak istediğinizi silin. Devamsızlık dert değil: üç gün kaçırırsanız kaldığınız yerden devam edin.

| Hafta | Tema ve günlük adımlar | Hafta projesi |
| --- | --- | --- |
| 1 (1-7. gün) | Temeller. Bir sohbet asistanına işinizle ilgili beş soru sorun; [token nedir](@guide:tokens) rehberini okuyup bir e-postadaki token sayısını tahmin edin; [bağlam penceresini](@guide:context) okuyup uzun bir sohbette deneyin; [halüsinasyon rehberini](@guide:hallucination) okuyup asistanın verdiği üç kaynağı kontrol edin; bir konuyu iki asistana sorup karşılaştırın; tekrar | Bir sohbet botunu tek paragrafta anlatan tek sayfalık özet |
| 2 (8-14. gün) | İstem yazma. [İstem rehberini](@guide:prompts) okuyun; bir istemi rol, bağlam, görev ve çıktı biçimi olarak dört parçaya bölün; belirsiz bir istemi yeniden yazın; aynı soruyu üç farklı biçimde sorun; asistandan planınıza itiraz etmesini isteyin; en iyi beşini saklayın | Gerçekten yaptığınız işler için beş yeniden kullanılabilir istem |
| 3 (15-21. gün) | Araçlar ve güven. [Ücretsiz iş akışı rehberine](@guide:free-workflow) bakıp iki araç seçin; aynı işi ikisinde yapın ([karşılaştırma rehberimiz](@guide:compare) yöntem veriyor); gizlilik ayarlarını gözden geçirin; [güvenli kullanım rehberini](@guide:safety) okuyup "asla yapıştırmam" listenizi yazın; [ajan rehberini](@guide:agents) okuyun | Araçlar, güçlü yanlar, kontrol edilen ayarlar ve asla yapıştırılmayacak veriler: tek sayfalık "araç ve güven" notu |
| 4 (22-28. gün) | İş akışı. Haftalık bir iş seçin (örneğin toplantı notlarını eylem maddelerine çevirmek); girdi, istem, kontrol, çıktı ve insanın incelediği yeri çizin; elle çalıştırın; en zayıf adımı düzeltin; kısa bir yönerge yazın; eski yöntemle süresini kıyaslayın | Belgelenmiş tek bir iş akışı |

29. ve 30. günler değerlendirmedir (6. kilometre taşına bakın). Üretici belgeleri de değerli ikinci kaynaklardır: [OpenAI istem mühendisliği rehberi](https://developers.openai.com/api/docs/guides/prompt-engineering) ve [Anthropic istem mühendisliği belgeleri](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/overview). Belgeler güncellendiği için ayrıntıları orada kontrol edin.

**Beklenen sonuç:** her haftada bir tema ve bir proje olan, tıklanabilir bağlantılı bir yol haritası notu.

### Kilometre taşı 4 (5 dakika): Takvime koyun

Her gün aynı saate yirmi dakikalık 30 oturum (ya da 1. kilometre taşındaki sayı kadar) koyun. Her oturumu gün numarasıyla adlandırın. Kısa ve tekrarlı oturumlar hafta sonu maratonunu yener; e-posta, not ve elinizdeki planlar gibi gerçek işlerde pratik yapmak oyuncak örneklerden iyidir.

**Beklenen sonuç:** "YZ 1. gün"den "YZ 30. gün"e takvim girdileri; ilki yarın.

### Kilometre taşı 5 (15 dakika): Birinci günü şimdi yapın

Bir sohbet asistanı açın, kendi işinizle ilgili beş basit soru sorun ve her yanıtın doğru, şüpheli ya da yanlış olduğunu işaretleyin. Günlüğe ilk satırı, nasıl kontrol ettiğinizle birlikte ekleyin (örneğin "iki iddiayı bağımsız kaynakta aradım").

**Beklenen sonuç:** doldurulmuş tek bir günlük satırı. Bu yirmi dakikadan uzun sürdüyse günlük adımlarınız fazla büyük demektir: bölün.

### Kilometre taşı 6 (5 dakika): 30. günden sonrasını seçin

29. ve 30. günde geriye bakıp şunu soracaksınız: hangi fikirleri anlatabiliyorum, hangi istem ve araçları tekrar kullandım, yapay zeka nerede beni yanılttı ve nasıl yakaladım, sırada neyi otomatikleştirirdim, neyi hâlâ anlamıyorum? Yönü şimdiden seçin, sonra ayarlarsınız.

| Hedefiniz | Sonraki 30 gün | Ödünleşim |
| --- | --- | --- |
| İşte yapay zekayı daha iyi kullanmak | İstem yazımını derinleştirin, iki iş akışı daha kurun | En hızlı kazanç, az teknik derinlik |
| Belgelerinizle çalışmak | [RAG rehberi](@guide:rag) | Kaynağa dayalı yanıt öğretir; kurulum gerektirir |
| Tekrarlayan işleri otomatikleştirmek | [Ajan rehberi](@guide:agents) ve [MCP rehberi](@guide:mcp), [MCP resmî sitesi](https://modelcontextprotocol.io/) | İzin ve veriye dikkat ister |
| Kod yazmak ya da okumak | [Claude Code başlangıç rehberi](@guide:claude-code) | Kodlama ajanını güvenle kullanmayı öğretir |
| Ürün ya da model geliştirmek | Programlama ve Google Machine Learning Crash Course | Çok daha uzun; gerçek matematik ve kod |
| Yapay zeka kullanımını yönetmek | Risk ve politika okumaları, örneğin [NIST Yapay Zeka Risk Yönetimi Çerçevesi](https://www.nist.gov/itl/ai-risk-management-framework) | Daha az uygulama, daha çok muhakeme |

**Beklenen sonuç:** yol haritası notunuzun altına yazılmış tek bir seçili satır.

## İşe yaramadıysa

- **Üç gün aksattınız ve geride hissediyorsunuz.** Bir sonraki gün numarasından devam edin. Planda boşluk cezası yok; sıra tarihlerden önemli.
- **Yirmi dakika bir günün adımlarına yetmiyor.** Günü iki oturuma bölün ve planı 1. kilometre taşındaki gibi yaklaşık 15 haftaya yayın.
- **Sürekli yeni video ve araç ekliyorsunuz.** Önce bu haftanın projesini bitirin; araçları 3. haftada bir kez karşılaştırın. Her hafta araç değiştirmek öğrenmeyi sıfırlar.
- **Bir şeyi nasıl kontrol ettiğinizi söyleyemiyorsunuz.** Henüz günlüğe yazmayın. Akıcı bir yanıt doğrulanmış bir yanıt değildir; geri dönüp kontrol edin.
- **Neyi yapıştırmanın güvenli olduğundan emin değilsiniz.** "Asla yapıştırmam" listesini erken kurun ve sahte ya da herkese açık metinle pratik yapın.

## Daha derine: bu yapı neden böyle?

Sıra bilinçli. Önce söz dağarcığı: token, bağlam penceresi ve halüsinasyon, sonraki şaşırtıcı durumların çoğunu açıklar. Sonra istem yazma: diğer her adımı iyileştirdiği için en yüksek kaldıraçlı beceri. Sonra araçlar ve gizlilik. Sonra belgelediğiniz tek bir iş akışı.

Süre hesabına dair bir not: hafta içi 25 dakika, hafta sonu 45 dakika ayırırsanız haftada 5 × 25 + 2 × 45 = 215 dakika, yani yaklaşık 3,6 saat eder; dört haftada yaklaşık 14 saat. Bu bir hedef değil, bir varsayımdır.

Hafta sonunda kullanabileceğiniz kopyalanabilir bir öz-sınav istemi (köşeli parantezler sizin):

```
Bu hafta [konu] öğrendim. Notlarım aşağıda.
Beni sına: bir yeni başlayana göre 5 soru sor, cevaplarımı değerlendir,
yanlışlarımı açıkla. Notlarda olmayan bilgiyi doğru diye kabul etme.
Notlarım: [buraya yapıştırın]
```

### Bu plan ne zaman geçerli değil?

Makine öğrenmesi mühendisliğine kariyer değiştiriyorsanız 30 günlük araç kullanımı yalnızca ilk adımdır; matematik ve programlama gerekir. İşvereniniz yapay zeka araçlarını kısıtlıyorsa onların politikasına uyun ve yalnızca herkese açık metinle pratik yapın. İstem yazmayı zaten iyi biliyorsanız 2. haftayı atlayıp zamanı 4. haftaya ayırın.

## Birinci haftaya bugün başlayın

[Ücretsiz yapay zeka iş akışı kontrol listesini](@res:free-workflow) açın, şablonu günlüğünüzün yanında bir not uygulamasına kopyalayın ve ilk yirmi dakikalık oturumunuzu yarın için takvime koyun.

## Önemli çıkarımlar

- Kısa ve yapılandırılmış bir plan, bitmeyen bir içerik akışından iyidir.
- Önce temeller, sonra istem yazma, sonra araçlar ve güven, sonra belgelenmiş tek bir iş akışı.
- "İşe yaradığını nasıl kontrol ettim" sütunu olan bir günlük tutun; güvenmeden önce doğrulayın.
- Gizlilik alışkanlıklarını erken kurun; araçları her hafta değil bir kez karşılaştırın.
- 30. gün bitmeden sonraki yönünüzü seçin.

## Sık sorulan sorular

### Yeni başlayan biri yapay zekayı ne kadar sürede öğrenir?

Araçları iyi kullanmayı kısa günlük oturumlarla yaklaşık bir ayda öğrenebilirsiniz. Yapay zeka mühendisi ya da araştırmacı olmak çok daha uzun sürer ve daha fazla matematik ve programlama ister.

### Yapay zekayı öğrenmek için kodlama bilmem gerekir mi?

Asistanları kullanmak, istem yazmak ve basit iş akışları kurmak için gerekmez. Model ya da özel uygulama geliştirmek istiyorsanız kodlama önem kazanır.

### Yapay zekada önce neyi öğrenmeliyim?

Temel söz dağarcığıyla başlayın: token, bağlam penceresi ve halüsinasyon. Sonra neredeyse her işi iyileştiren istem yazmaya geçin.

### Başlangıçta hangi yapay zeka aracını seçmeliyim?

Ücretsiz katmanı olan büyük asistanlardan herhangi biri iyi bir başlangıçtır. İkisini deneyin, önemsediğiniz bir işte kıyaslayın ve karar vermeden önce güncel plan limitlerine ve gizlilik ayarlarına bakın.

### Hızlı akan yapay zeka haberlerini nasıl takip ederim?

Her gün takip etmeniz gerekmez. Temelleri öğrenin, araçlarınızı ayda bir gözden geçirin ve güncel özellik ile fiyatlar için resmî üretici belgelerini kullanın.
