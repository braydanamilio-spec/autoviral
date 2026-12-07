---
id: ai-learning-roadmap
title: Yapay Zeka Öğrenme Yol Haritası: 1 Saatte 30 Günlük Plan
description: Yapay zeka öğrenme yol haritanızı bir saatten kısa sürede kurun: altı kilometre taşıyla 30 günlük plan, öğrenme günlüğü ve atılmış ilk adım hazır olsun.
date: 2026-12-21
publish_at: 2026-12-21T06:00
order: 130
category: basics
tags: yol haritası|öğrenme|yeni başlayanlar
tagkeys: roadmap|learning|beginners
flow: 1. hafta temeller>2. hafta istem yazma>3. hafta araçlar>4. hafta iş akışı>Pratiğe devam
glance: Süre=30 gün, günde yaklaşık 20 dakika|Sonuç=Çalışan bir kişisel iş akışı|Düzey=Kodlama gerekmez
anchors: yapay zeka öğrenme yol haritası|yeni başlayanlar için yapay zeka öğrenme yol haritası|yapay zeka adım adım nasıl öğrenilir|yapay zeka sıfırdan nasıl öğrenilir
sources: Google Machine Learning Crash Course|https://developers.google.com/machine-learning/crash-course;;Google Machine Learning Glossary|https://developers.google.com/machine-learning/glossary;;OpenAI Docs: Prompt engineering|https://developers.openai.com/api/docs/guides/prompt-engineering;;NIST Yapay Zeka Risk Yönetimi Çerçevesi|https://www.nist.gov/itl/ai-risk-management-framework
related: tokens, prompts, agents, safety
level: Başlangıç
verified: 2026-12-02
value: Bir zaman bütçesi hesabı, "işe yaradığını nasıl kontrol ettim" sütunlu kopyalanabilir bir öğrenme günlüğü ve sonraki 30 günü seçmek için karar tablosu (kullanmak, otomatikleştirmek ya da geliştirmek).
format: mini-project
opening: question
---

Neden altı açık sekme, yarım izlenmiş üç kurs ve birikmiş bülten yığını, yapay zeka hakkında başladığınızdan daha az şey bildiğiniz hissini veriyor? Çünkü bilgi bir yol değildir. İşe yarayan şey, sırası olan kısa bir plan, öğrendiklerinizi yazacağınız bir yer ve işe yaradığını kanıtlayacağınız bir yöntemdir.

Bu mini proje tam olarak bunu 45 ila 60 dakikada kurar. Sonunda önümüzdeki 30 gün için tek sayfalık bir **yapay zeka öğrenme yol haritanız** (günde yaklaşık yirmi dakika, kodlama yok), bir öğrenme günlüğünüz ve bitmiş bir birinci gününüz olacak. Ay sonunda uzman olmayacaksınız; ama temel fikirleri anlayacak, işe yarar istemler yazacak, araçları güvenle kullanacak ve kendinize ait bir iş akışına sahip olacaksınız.

## Ne inşa edeceksiniz?

Bir not uygulaması ya da metin dosyası, bir takvim ve ücretsiz bir asistan hesabı yeter. Biten yol haritası dört parçalı tek bir nottur: zaman bütçesi, dört haftalık tablo, her gün dolduracağınız günlük ve 30. günden sonrası için seçilmiş bir yön.

Bu plan şu durumda size uygun: bir sohbet asistanını birkaç kez kullandınız ve daha iyi kullanmak istiyorsunuz, bilgisayar mühendisliği diploması olmadan terimleri öğrenmek istiyorsunuz ve uzun derslerden çok küçük uygulamalı projeleri seviyorsunuz. Sıfırdan makine öğrenmesi modeli kurmak istiyorsanız matematik ve programlamada daha derin bir yola ihtiyacınız var; Google'ın [Machine Learning Crash Course](https://developers.google.com/machine-learning/crash-course) kursu bunun için sonraya saklayabileceğiniz saygın bir başlangıç noktasıdır. Bu yol haritası yapay zekayı iyi **kullanmak** içindir.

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
| 1 (1-7. gün) | Temeller. [Yapay zeka sözlüğüne](@guide:ai-glossary) göz atıp bilmediğiniz on terimi işaretleyin; [token nedir](@guide:tokens) rehberini okuyup bir e-postadaki token sayısını tahmin edin; [bir LLM nasıl çalışır](@guide:llm-explained) rehberini okuyun; [bağlam penceresini](@guide:context) okuyup uzun bir sohbette deneyin; [halüsinasyon rehberini](@guide:hallucination) okuyup asistanın verdiği üç kaynağı kontrol edin; bir sohbet botunu tek paragrafta anlatın; tekrar | On terimlik tek sayfalık kopya kağıdı |
| 2 (8-14. gün) | İstem yazma. [Prompt mühendisliği rehberini](@guide:prompt-engineering-guide) okuyup hedef, bağlam, kısıtlar ve biçimi not edin; belirsiz bir istemi dördüyle birlikte yeniden yazın; aynı soruyu üç farklı biçimde sorun; [yeni başlayanlar için istem rehberini](@guide:prompts) deneyin; [iş için istem şablonlarından](@guide:prompt-templates-for-work) bir iskelet kurun; asistandan planınıza itiraz etmesini isteyin; en iyi beşini saklayın | Gerçekten yaptığınız işler için beş yeniden kullanılabilir istem (biri zayıf kalırsa OpenAI'ın [prompt mühendisliği rehberi](https://developers.openai.com/api/docs/guides/prompt-engineering) yardımcı olur) |
| 3 (15-21. gün) | Araçlar ve güven. [En iyi ücretsiz yapay zeka araçları](@guide:best-free-ai-tools) rehberini okuyup iki araç seçin; aynı işi ikisinde yapın ([model seçme rehberimiz](@guide:choosing-an-ai-model) yöntem veriyor); [yapay zeka gizlilik kontrol listesiyle](@guide:ai-privacy-checklist) gizlilik ayarlarını gözden geçirin; [güvenli kullanım rehberini](@guide:safety) okuyup "asla yapıştırmam" listenizi yazın; tek işte araçları birlikte kullanın; [yapay zeka ajanlarını](@guide:agents) okuyun; notları toparlayın | Araçlar, güçlü yanlar, kontrol edilen ayarlar ve asla yapıştırılmayacak veriler: tek sayfalık "araç ve güven" notu |
| 4 (22-28. gün) | İş akışı. Haftalık bir iş seçin (örneğin toplantı notlarını eylem maddelerine çevirmek); girdi, istem, kontrol, çıktı ve insanın incelediği yeri çizin; elle çalıştırın; en zayıf adımı düzeltin; kısa bir yönerge yazın; isterseniz [yeni başlayanlar için n8n](@guide:n8n-tutorial-beginners) ile bir adımı nasıl otomatikleştirebileceğinize bakın; eski yöntemle süresini kıyaslayın | Belgelenmiş tek bir iş akışı |

29. ve 30. günler değerlendirmedir (6. kilometre taşına bakın).

**Beklenen sonuç:** her haftada bir tema ve bir proje olan, tıklanabilir bağlantılı bir yol haritası notu.

### Kilometre taşı 4 (5 dakika): Takvime koyun

Her gün aynı saate yirmi dakikalık 30 oturum (ya da 1. kilometre taşındaki sayı kadar) koyun. Her oturumu gün numarasıyla adlandırın. Kısa ve tekrarlı oturumlar hafta sonu maratonunu yener; e-posta, not ve elinizdeki planlar gibi gerçek işlerde pratik yapmak oyuncak örneklerden iyidir.

**Beklenen sonuç:** "Yapay zeka 1. gün"den "Yapay zeka 30. gün"e takvim girdileri; ilki yarın.

### Kilometre taşı 5 (15 dakika): Birinci günü şimdi yapın

Sözlüğü açın, bilmediğiniz on terimi işaretleyin ve günlüğe ilk satırı, nasıl kontrol ettiğinizle birlikte ekleyin (örneğin "üç terimi bakmadan yüksek sesle yeniden anlattım").

**Beklenen sonuç:** doldurulmuş tek bir günlük satırı ve on terimlik bir liste. Bu yirmi dakikadan uzun sürdüyse günlük adımlarınız fazla büyük demektir: bölün.

### Kilometre taşı 6 (5 dakika): 30. günden sonrasını seçin

29. ve 30. günde geriye bakıp şunu soracaksınız: hangi fikirleri anlatabiliyorum, hangi istem ve araçları tekrar kullandım, yapay zeka nerede beni yanılttı ve nasıl yakaladım, sırada neyi otomatikleştirirdim, neyi hâlâ anlamıyorum? Yönü şimdiden seçin, sonra ayarlarsınız.

| Hedefiniz | Sonraki 30 gün | Ödünleşim |
| --- | --- | --- |
| İşte yapay zekayı daha iyi kullanmak | İstem yazımını derinleştirin, iki iş akışı daha kurun | En hızlı kazanç, az teknik derinlik |
| İçerik üretmek | [YouTube içerik üreticileri için yapay zeka](@guide:ai-for-youtube-creators) ya da [içerik yazım iş akışı](@guide:ai-content-writing-workflow) | Pratik, ama doğrulama alışkanlığı ister |
| Tekrarlayan işleri otomatikleştirmek | n8n gibi kodsuz bir araç, her seferinde tek otomasyon | İzin ve veriye dikkat ister |
| Ürün ya da model geliştirmek | Programlama ve Google Machine Learning Crash Course | Çok daha uzun; gerçek matematik ve kod |
| Yapay zeka kullanımını yönetmek ya da denetlemek | Risk ve politika okumaları, örneğin [NIST Yapay Zeka Risk Yönetimi Çerçevesi](https://www.nist.gov/itl/ai-risk-management-framework) | Daha az uygulama, daha çok muhakeme |

**Beklenen sonuç:** yol haritası notunuzun altına yazılmış tek bir seçili satır.

## İşe yaramadıysa

- **Üç gün aksattınız ve geride hissediyorsunuz.** Bir sonraki gün numarasından devam edin. Planda boşluk cezası yok; sıra tarihlerden önemli.
- **Yirmi dakika bir günün adımlarına yetmiyor.** Günü iki oturuma bölün ve planı 1. kilometre taşındaki gibi yaklaşık 15 haftaya yayın.
- **Sürekli yeni video ve araç ekliyorsunuz.** Önce bu haftanın projesini bitirin; araçları 3. haftada bir kez karşılaştırın. Sürekli araç değiştirmenin kazandırdığından fazlasına mal olduğunu [model seçme rehberimiz](@guide:choosing-an-ai-model) anlatıyor.
- **Bir şeyi nasıl kontrol ettiğinizi söyleyemiyorsunuz.** Henüz günlüğe yazmayın. Akıcı bir yanıt doğrulanmış bir yanıt değildir; geri dönüp kontrol edin.
- **Neyi yapıştırmanın güvenli olduğundan emin değilsiniz.** "Asla yapıştırmam" listesini erken kurun ve sahte ya da herkese açık metinle pratik yapın.

## Daha derine: bu yapı neden böyle?

Sıra bilinçli. Önce söz dağarcığı, böylece token, bağlam penceresi ve halüsinasyon sonraki şaşırtıcı durumların çoğunu açıklar. Sonra istem yazma: diğer her adımı iyileştirdiği için en yüksek etkili beceri. Sonra araçlar ve gizlilik. Sonra belgelediğiniz tek bir iş akışı.

Google'ın [Machine Learning Glossary](https://developers.google.com/machine-learning/glossary) sayfası, herhangi bir rehberde tanımadığınız bir terimle karşılaştığınızda iyi bir başvuru kaynağıdır.

### Bu ne zaman geçerli değil?

Makine öğrenmesi mühendisliğine kariyer değiştiriyorsanız 30 günlük araç kullanımı yalnızca ilk adımdır; matematik ve programlama gerekir. İşvereniniz yapay zeka araçlarını kısıtlıyorsa onların politikasına uyun ve yalnızca herkese açık metinle pratik yapın. İstem yazmayı zaten iyi biliyorsanız 2. haftayı atlayıp zamanı 4. haftaya ayırın.

## Birinci haftaya bugün başlayın

Ücretsiz [iş akışı kaynağını](@res:free-workflow) açın, şablonu günlüğünüzün yanında bir not uygulamasına kopyalayın ve ilk yirmi dakikalık oturumunuzu yarın için takvime koyun.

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

Ücretsiz planı olan büyük asistanlardan herhangi biri iyi bir başlangıçtır. İkisini deneyin, önemsediğiniz bir işte kıyaslayın ve karar vermeden önce güncel plan limitlerine ve gizlilik ayarlarına bakın.

### Hızlı akan yapay zeka haberlerini nasıl takip ederim?

Her gün takip etmeniz gerekmez. Temelleri öğrenin, araçlarınızı ayda bir gözden geçirin ve güncel özellik ile fiyatlar için resmî üretici belgelerini kullanın.
