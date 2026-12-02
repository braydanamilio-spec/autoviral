# Bağlam Penceresi Nedir? Yapay Zekanın Çalışma Belleği

> Bağlam penceresi nedir, neleri doldurur, uzun sohbetler neden kötüleşir? ChatGPT, Claude veya Gemini'de pratik yönetim yöntemleri.

Yapay zeka asistanına uzun bir belge yapıştırıyor, beş soru soruyorsunuz ve altıncı sorulara doğru cevaplar sapmaya başlıyor. Ya da uygulama konuşmanın çok uzadığını söylüyor. Neredeyse her zaman nedeni aynıdır: **bağlam penceresi**. Bu kavramı anlamak, kafa karıştıran bir sınırlamayı bilinçli olarak yönetebileceğiniz bir şeye dönüştürür.

## Bağlam penceresi nedir?

Bağlam penceresi, bir modelin aynı anda dikkate alabileceği en yüksek metin miktarıdır ve [token](https://aistepguide.com/tr/guides/yapay-zeka-token-nedir/) cinsinden ölçülür. Bunu modelin **çalışma belleği** ya da sabit boyutlu bir çalışma masası gibi düşünebilirsiniz. Modelin o anki cevap için ihtiyaç duyduğu her şeyin masaya sığması gerekir. Sığmayan her şey model için görünmezdir.

Bir dil modeli, bir insanın yaptığı gibi konuşmalar arasında sizi hatırlamaz. Her cevap verişinde ilgili metin girdi olarak ona yeniden verilir; bağlam penceresi de bu girdinin ve yazılmak üzere olan cevabın toplam boyut sınırıdır.

## Pencereye neler dahildir?

İnsanlar çoğunlukla yalnızca son mesajlarının sayıldığını sanır. Gerçekte pencere genellikle şunların hepsini barındırır:

- Uygulamanın ya da sizin belirlediğiniz **sistem talimatları**, örneğin "Sen yardımsever bir öğretmensin."
- **Şimdiye kadarki bütün konuşma**: sizin mesajlarınız ve modelin önceki cevapları.
- **Eklenen ya da yapıştırılan materyal**: belgeler, kod, tablolar, web sayfaları, görseller.
- Uygulamanın sizin adınıza getirdiği **araç ve arama sonuçları**.
- Yazılmakta olan **cevabın kendisi**; onun da yere ihtiyacı vardır.

Bir sohbetin on tur boyunca sorunsuz gidip sonra birden sınıra dayanmasının nedeni budur. Her tur yığına bir şey ekler.

## Bağlam pencereleri ne kadar büyüktür?

Pencere boyutları yıllar içinde epey büyüdü: birkaç bin token'dan yüz binlerce token'a. Anthropic'in [bağlam penceresi dokümantasyonu](https://platform.claude.com/docs/en/build-with-claude/context-windows), modele göre pencerenin 1 milyon token'a kadar çıktığını, diğer modellerde ise 200.000 olduğunu belirtiyor. Boyutlar model ve ürün katmanına göre değişir ve sık sık güncellenir; bu yüzden bir yazıda gördüğünüz sayıya güvenmek yerine kullandığınız modelin dokümantasyonuna bakın. Kaba bir fikir vermek gerekirse OpenAI'ın [token yardım makalesi](https://help.openai.com/en/articles/4936856-what-are-tokens-and-how-to-count-them) 100 token'ı yaklaşık 75 İngilizce sözcük olarak veriyor; yani 100.000 token, yaklaşık 75.000 sözcüğe denk gelir; bu da uzun bir kitap bölümü ya da birkaç uzun rapor demektir.

Büyük bir pencere işe yarar; ama sihirli değildir.

## Sınıra ulaşınca ne olur?

Farklı ürünler dolu bir pencereyi farklı biçimlerde ele alır:

1. **Reddederler** ve girdiyi kısaltmanızı ya da yeni bir sohbet açmanızı isterler.
2. **En eski mesajları sessizce atarlar**; böylece model konuşmanın başını unutur.
3. **Özetlerler**: konuşmanın eski kısımlarını özetleyip yerine özeti tutarlar.

İkinci seçenek yaygın bir şikâyeti açıklar: "Başta söylediğimi unuttu." Talimat büyük olasılıkla pencerenin dışına itilmiştir.

## Uzun konuşmalar sınırdan önce de neden kötüleşir?

Araştırmacılar (Liu ve ark., ["Lost in the Middle"](https://arxiv.org/abs/2307.03172)), modellerin çok uzun girdilerin ortasına gömülü bilgiyi daha az güvenilir kullanabildiğini gözlemlemiştir; bu örüntü sıklıkla "lost in the middle" (ortada kaybolma) olarak anılır. Bu etki olmasa bile uzun bir sohbet, güncel sorunuzla dikkat için yarışan eski ve yarı ilgili metinlerle doludur. Anthropic'in dokümantasyonu benzer bir etkiyi "context rot" olarak tanımlıyor: token sayısı arttıkça doğruluk ve hatırlama düşüyor. Dev bir bağlam ayrıca daha yavaş ve daha pahalı olabilir; çünkü her turda daha fazla token işlenmesi gerekir.

Yani pencerenin büyük olması, onu doldurmanız gerektiği anlamına gelmez. Onu bir bütçe olarak görün.

## Pencereyi yönetmenin pratik yolları

### En önemli talimatları görülecekleri yere koyun

Amacınızı, kısıtlarınızı ve çıktı biçimini açıkça yazın; sohbet uzunsa önemli kuralları sonraki bir mesajda tekrarlayın. Uzun bir belge işinde soruyu atıfta bulunduğu materyale yakın yerleştirin ya da sonda yeniden belirtin.

### Konu değişince temiz sayfa açın

Yeni görev, yeni sohbet. Önemli hiçbir şey kaybetmezsiniz ve model temiz bir masayla başlar. Süreklilik gerekiyorsa şimdiye kadarki kararların kısa bir özetini yazıp yeni sohbete yapıştırın.

### Her şeyi taşımak yerine özetleyin

Modele şunu söyleyin: "Kararlarımızı, açık sorularımızı ve kısıtlarımızı 200 sözcüğün altında özetle." Ardından bu özetle yeni bir sohbet başlatın. Bu, elle yapılan bir bağlam sıkıştırmasıdır ve her uygulamada çalışır.

### Dosyanın tamamını değil, ilgili kısmı gönderin

Yalnızca 3. bölüm önemliyse 3. bölümü yapıştırın. Kodda tüm depo yerine fonksiyonu ve doğrudan bağımlılıklarını paylaşın. Çok büyük belge koleksiyonları için ilgili pasajları otomatik bulan [getirme tabanlı yaklaşımı (RAG)](https://aistepguide.com/tr/guides/rag-nedir/) düşünebilirsiniz.

### Tekrarlanan bağlamı ucuza kullanın

Her istekte aynı uzun talimatları ya da referans materyalini gönderiyorsanız, destekleyen sağlayıcılarda [prompt caching](https://aistepguide.com/tr/guides/prompt-caching-nedir/) tekrarlanan kısmın maliyetini ve gecikmesini düşürebilir.

### Çıktı bütçesini unutmayın

Cevabın da yere ihtiyacı vardır. Çok uzun bir girdi yapıştırıp çok uzun bir çıktı isterseniz, girdi tek başına sığsa bile toplam sınırı aşabilir.

## Bağlam penceresi ile bellek özellikleri

Birçok asistan artık sohbetler arasında sizinle ilgili bilgileri saklayan bir "bellek" özelliği sunuyor. Bu, bağlam penceresinden ayrı bir şeydir. Bellek özellikleri seçilmiş bilgileri kaydeder ve gelecek konuşmalara ekler; yani her seferinde pencerenin bir kısmını yeniden tüketir. Modele sınırsız hatırlama gücü vermez. Tek bir cevap için sert sınır yine bağlam penceresidir.

## Basit bir zihinsel model

Sabit boyutlu bir beyaz tahta düşünün. Her turda siz ve uygulama tahtaya yazıyorsunuz. Tahta dolunca birinin bir şeyi silmesi ya da yeni bir tahtaya geçilmesi gerekir. Model yalnızca o anda tahtada olanlar üzerinde akıl yürütebilir. Sizin işiniz tahtayı derli toplu tutmaktır: önemli olanı yazın, olmayanı silin ve kilit bilgileri kolay bulunacak yere koyun.

## Küçük bir uygulamalı örnek

Diyelim ki 40 sayfalık bir sözleşmeyi yapıştırdınız ve hakkında on soru soracaksınız. Sözleşme tek başına pencerenin önemli bir kısmını kaplar ve her yeni soru, önceki cevapların da pencerede kalması demektir. Daha akıllı bir yol şudur: önce "Bu sözleşmenin ödeme ve fesih maddelerini listele" gibi dar bir istekle ilgili bölümleri bulun, sonra yalnızca o bölümleri yeni bir sohbete taşıyıp sorularınızı orada sorun. Böylece model daha az metne odaklanır, cevaplar daha hızlı gelir ve talimatlarınızın pencerenin dışına itilme ihtimali azalır. Konuşma yine uzarsa, yukarıdaki özet yöntemiyle kararları taşıyıp temiz bir masayla devam edebilirsiniz.

## Sık yapılan hatalar

- **Her şeyi tek sohbette yapmak.** Farklı görevleri aynı konuşmada üst üste yığmak hem pencereyi doldurur hem de modelin dikkatini böler.
- **Talimatları yalnızca başta vermek.** Konuşma uzadıkça ilk mesajlar etkisini yitirebilir; kritik kuralları gerektiğinde yeniden yazın.
- **Pencerenin büyüklüğüne güvenip dosyaları olduğu gibi yüklemek.** Sığması, iyi kullanılacağı anlamına gelmez.
- **Cevap için yer bırakmamak.** Girdiyi sınırın hemen altına kadar doldurmak, uzun bir cevabın yarıda kesilmesine yol açabilir.

## Derinlemesine: bütçe formülü, şablon ve kendi testiniz

**Bütçe formülü.** Kullanılabilir girdi = pencere - ayrılan çıktı payı - sistem istemi - araç tanımları. İstekteki her şey sayılır: araç sonuçları, görseller ve birçok modelde düşünme (thinking) token'ları da. Önbelleğe alınmış önekler de pencerede yer kaplar; önbellek ne ödediğinizi değiştirir, sayılıp sayılmadığını değil. Varsayımsal bir örnek: 200.000'lik pencere, cevap için ayrılan 8.000, sistem istemi 2.000, araçlar 3.000 token ise belgeler ve geçmiş için yaklaşık 187.000 token kalır. Tahmin yürütmek yerine sağlayıcının sayacıyla ölçün.

**Sınır davranışı (Anthropic API, kendi dokümantasyonuna göre).** Yalnızca girdi bile pencereyi aşarsa API 400 hatası döndürür. Daha yeni modellerde girdi artı en yüksek çıktı pencereyi aşabilir ve üretim ayrı bir durdurma nedeniyle sonlanır. Diğer sağlayıcılar farklı davranır; kendiniz deneyin.

**Uzun belgeler için şablon.** Materyali başa, soruyu sona koyun:

```
<documents>
  <document><source>[dosya adı]</source><document_content>[metin]</document_content></document>
</documents>
<instructions>[kurallar, çıktı biçimi, "dayandığın pasajı alıntıla"]</instructions>
<question>[sorunuz, burada sonda yeniden yazılmış]</question>
```

Anthropic'in [istem yazma rehberi](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices), 20.000 token ve üzeri girdiler için bu sırayı öneriyor ve kendi testlerinde sorunun sonda olmasının kaliteyi artırabildiğini bildiriyor. Bunu kendi işinizde doğrulamanız gereken bir ipucu olarak alın.

**Kendi testiniz (10 dakika).** Uzun bir belge ve doğru cevabını bildiğiniz bir bilgi seçin. Aynı soruyu bilgi başta, ortada ve sonda olacak şekilde sorun. Her birini üç kez çalıştırıp isabetleri not edin. Bu, kendi modeliniz için kendi kanıtınızdır; yazımızda bir kıyaslama sonucu yayımlamıyoruz.

**Hata biçimleri:**

- Sohbet uygulamalarında sessiz kırpma yüzünden kuralların kaybolması.
- Bir ajanda dev araç çıktılarının her turda yeniden gönderilmesi.
- Doldurabildiğiniz için pencereyi doldurup yavaş ve sulanmış cevaplara para ödemek.
- Bellek özelliklerinin gizlice metin eklemesi.

**Bu öneriler ne zaman geçerli değil?** Kısa sohbetlerde ve küçük dosyalarda bunların hiçbiri önemli değildir. Sağlayıcınız eski turları sunucu tarafında özetliyorsa, kendi çözümünüzü kurmadan önce bunun nasıl çalıştığını kontrol edin.

## Önemli çıkarımlar

- Bağlam penceresi, bir modelin aynı anda işleyebileceği en yüksek token sayısıdır; girdi ve çıktı birlikte sayılır.
- Talimatlar, geçmiş, dosyalar, araç sonuçları ve cevap aynı alanı paylaşır.
- Uzun sohbetler sınıra gelmeden de bozulabilir; bu yüzden onları odaklı tutun.
- Özetler, yeni sohbetler, hedefli alıntılar ve önbellekleme başlıca araçlardır.
- Pencere boyutları sık değişir; tam modelinizin dokümantasyonuna bakın.

Aşağıdaki ücretsiz [bağlam penceresi kontrol listesi](https://aistepguide.com/tr/resources/baglam-penceresi-kontrol-listesi/), büyük bir belge yapıştırmadan ya da uzun bir sohbeti sürdürmeden önce izleyebileceğiniz kısa bir rutin sunar. Kodlama oturumları için [Claude Code](https://aistepguide.com/tr/guides/claude-code-baslangic-rehberi/) rehberine, istem yapısı için [istem alışkanlıklarımıza](https://aistepguide.com/tr/guides/prompt-nasil-yazilir/) bakabilirsiniz.

**Kaynaklar (kontrol: 2026-12-02)**

- [Anthropic: Context windows](https://platform.claude.com/docs/en/build-with-claude/context-windows)
- [Anthropic: Prompting best practices (uzun bağlam)](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices)
- [Liu ve ark., Lost in the Middle (arXiv 2307.03172)](https://arxiv.org/abs/2307.03172)
- [OpenAI: What are tokens and how to count them](https://help.openai.com/en/articles/4936856-what-are-tokens-and-how-to-count-them)

## Sık sorulan sorular

### Bağlam penceresi, modelin belleğiyle aynı şey mi?

Kabaca, o anki cevap için modelin kısa süreli çalışma belleğidir. Uzun süreli depolama değildir. Bazı uygulamalardaki bellek özellikleri ise kaydedilmiş bilgileri pencereye yeniden ekleyen ayrı bir katmandır.

### Daha büyük bağlam penceresi her zaman daha iyi cevap verir mi?

Hayır. Büyük pencere daha fazla materyal eklemenize izin verir; ama çok uzun girdiler daha yavaş, daha pahalı olabilir ve bazen ortadaki ayrıntıları kullanmada daha az güvenilirdir. Odaklı bağlam genellikle kazanır.

### Yapay zeka ilk talimatımı neden unuttu?

Ya konuşma pencereyi aştı ve en eski mesajlar atıldı ya da talimat sonraki birçok mesajın arasında kayboldu. Önemli kuralları yeniden belirtin ve sohbetleri kısa tutun.

### Pencerenin ne kadarını kullandığımı nasıl kontrol edebilirim?

Bazı uygulamalar ve API'ler kullanımı gösterir. Göstermiyorsa token başına yaklaşık dört karakter kuralıyla tahmin edin ya da sağlayıcınızın token sayacını kullanın.

### Pencereyi büyütebilir miyim?

Kendi başınıza hayır. Bu, modelin ve bazen planınızın bir özelliğidir. Yapabileceğiniz şey, onu daha verimli kullanmak ya da daha büyük pencereli bir model seçmektir.

---
AI Step Guide · https://aistepguide.com/tr/guides/baglam-penceresi-nedir/
