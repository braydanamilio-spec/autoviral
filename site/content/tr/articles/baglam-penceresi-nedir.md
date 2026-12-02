---
id: context
title: Bağlam Penceresi Nedir? Yapay Zekanın Çalışma Belleği
description: Bağlam penceresi nedir, neleri doldurur, uzun sohbetler neden kötüleşir? ChatGPT, Claude veya Gemini'de pratik yönetim yöntemleri.
date: 2026-11-19
order: 2
resource: context
related: tokens, caching, claude-code
---

Yapay zeka asistanına uzun bir belge yapıştırıyor, beş soru soruyorsunuz ve altıncı sorulara doğru cevaplar sapmaya başlıyor. Ya da uygulama konuşmanın çok uzadığını söylüyor. Neredeyse her zaman nedeni aynıdır: **bağlam penceresi**. Bu kavramı anlamak, kafa karıştıran bir sınırlamayı bilinçli olarak yönetebileceğiniz bir şeye dönüştürür.

## Bağlam penceresi nedir?

Bağlam penceresi, bir modelin aynı anda dikkate alabileceği en yüksek metin miktarıdır ve [token](@guide:tokens) cinsinden ölçülür. Bunu modelin **çalışma belleği** ya da sabit boyutlu bir çalışma masası gibi düşünebilirsiniz. Modelin o anki cevap için ihtiyaç duyduğu her şeyin masaya sığması gerekir. Sığmayan her şey model için görünmezdir.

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

Pencere boyutları yıllar içinde epey büyüdü: birkaç bin token'dan yüz binlerce token'a, bazı model ve planlarda ise yaklaşık bir milyon ve üzerine. Boyutlar model ve ürün katmanına göre değişir ve sık sık güncellenir; bu yüzden bir yazıda gördüğünüz sayıya güvenmek yerine kullandığınız modelin dokümantasyonuna bakın. Kaba bir fikir vermek gerekirse 100.000 token, İngilizce yaklaşık 75.000 sözcüğe denk gelir; bu da uzun bir kitap bölümü ya da birkaç uzun rapor demektir.

Büyük bir pencere işe yarar; ama sihirli değildir.

## Sınıra ulaşınca ne olur?

Farklı ürünler dolu bir pencereyi farklı biçimlerde ele alır:

1. **Reddederler** ve girdiyi kısaltmanızı ya da yeni bir sohbet açmanızı isterler.
2. **En eski mesajları sessizce atarlar**; böylece model konuşmanın başını unutur.
3. **Özetlerler**: konuşmanın eski kısımlarını özetleyip yerine özeti tutarlar.

İkinci seçenek yaygın bir şikâyeti açıklar: "Başta söylediğimi unuttu." Talimat büyük olasılıkla pencerenin dışına itilmiştir.

## Uzun konuşmalar sınırdan önce de neden kötüleşir?

Araştırmacılar, modellerin çok uzun girdilerin ortasına gömülü bilgiyi daha az güvenilir kullanabildiğini gözlemlemiştir; bu örüntü sıklıkla "lost in the middle" (ortada kaybolma) olarak anılır. Bu etki olmasa bile uzun bir sohbet, güncel sorunuzla dikkat için yarışan eski ve yarı ilgili metinlerle doludur. Dev bir bağlam ayrıca daha yavaş ve daha pahalı olabilir; çünkü her turda daha fazla token işlenmesi gerekir.

Yani pencerenin büyük olması, onu doldurmanız gerektiği anlamına gelmez. Onu bir bütçe olarak görün.

## Pencereyi yönetmenin pratik yolları

### En önemli talimatları görülecekleri yere koyun

Amacınızı, kısıtlarınızı ve çıktı biçimini açıkça yazın; sohbet uzunsa önemli kuralları sonraki bir mesajda tekrarlayın. Uzun bir belge işinde soruyu atıfta bulunduğu materyale yakın yerleştirin ya da sonda yeniden belirtin.

### Konu değişince temiz sayfa açın

Yeni görev, yeni sohbet. Önemli hiçbir şey kaybetmezsiniz ve model temiz bir masayla başlar. Süreklilik gerekiyorsa şimdiye kadarki kararların kısa bir özetini yazıp yeni sohbete yapıştırın.

### Her şeyi taşımak yerine özetleyin

Modele şunu söyleyin: "Kararlarımızı, açık sorularımızı ve kısıtlarımızı 200 sözcüğün altında özetle." Ardından bu özetle yeni bir sohbet başlatın. Bu, elle yapılan bir bağlam sıkıştırmasıdır ve her uygulamada çalışır.

### Dosyanın tamamını değil, ilgili kısmı gönderin

Yalnızca 3. bölüm önemliyse 3. bölümü yapıştırın. Kodda tüm depo yerine fonksiyonu ve doğrudan bağımlılıklarını paylaşın. Çok büyük belge koleksiyonları için ilgili pasajları otomatik bulan [getirme tabanlı yaklaşımı (RAG)](@guide:rag) düşünebilirsiniz.

### Tekrarlanan bağlamı ucuza kullanın

Her istekte aynı uzun talimatları ya da referans materyalini gönderiyorsanız, destekleyen sağlayıcılarda [prompt caching](@guide:caching) tekrarlanan kısmın maliyetini ve gecikmesini düşürebilir.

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

## Önemli çıkarımlar

- Bağlam penceresi, bir modelin aynı anda işleyebileceği en yüksek token sayısıdır; girdi ve çıktı birlikte sayılır.
- Talimatlar, geçmiş, dosyalar, araç sonuçları ve cevap aynı alanı paylaşır.
- Uzun sohbetler sınıra gelmeden de bozulabilir; bu yüzden onları odaklı tutun.
- Özetler, yeni sohbetler, hedefli alıntılar ve önbellekleme başlıca araçlardır.
- Pencere boyutları sık değişir; tam modelinizin dokümantasyonuna bakın.

Aşağıdaki ücretsiz [bağlam penceresi kontrol listesi](@res:context), büyük bir belge yapıştırmadan ya da uzun bir sohbeti sürdürmeden önce izleyebileceğiniz kısa bir rutin sunar.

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
