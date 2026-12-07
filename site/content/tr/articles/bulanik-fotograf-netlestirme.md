---
id: sharpen-photo
title: Bulanık Bir Fotoğraf Yapay Zekayla Nasıl Netleştirilir ve Nerede Başarısız Olur
seo_title: Bulanık Fotoğraf Netleştirme: Yapay Zeka ve Sınırları
description: Bulanık fotoğraf nasıl netleştirilir: bulanıklığı tanıyın, filtre ya da yapay zeka onarımı seçin ve yazılımın uydurmuş olabileceği ayrıntıları denetleyin.
order: 237
category: workflows
tags: fotoğraf netleştirme|yapay zeka ile büyütme|görsel düzenleme
tagkeys: photo-sharpening|ai-upscaling|image-editing
flow: Orijinali bulun>Bulanıklığı adlandırın>Yöntem seçin>Tam boyutta karşılaştırın>Sonucu etiketleyin
glance: Hafif yumuşaklık=filtre deneyin|Yapay zeka sonucu=kurtarma değil, tahmin|Asla güvenmeyin=yüzler, plakalar, belgeler
anchors: bulanık fotoğraf netleştirme|yapay zeka ile bulanıklık giderme|yapay zeka fotoğraf büyütme sınırları|odak dışı fotoğrafı düzeltme
sources: Google Photos: editing features|https://www.google.com/photos/editing/;;Pillow: ImageFilter reference|https://pillow.readthedocs.io/en/stable/reference/ImageFilter.html;;Real-ESRGAN repository|https://github.com/xinntao/Real-ESRGAN;;PULSE repository and note|https://github.com/adamian98/pulse;;Google: image generation and editing with Gemini|https://aistudio.google.com/docs/image-generation
related: free-ai-image-generators, spot-ai-images, ocr-text, ai-privacy-checklist
level: Başlangıç
value: İki farklı sinyalin bulanıklaşınca aynı değerlere dönüşebildiğini gösteren çalıştırılabilir bir örnek, çözüm seçmek için belirti tablosu ve uydurulmuş ayrıntı kontrolleri.
format: troubleshooting
opening: myth
date: 2027-03-05
publish_at: 2027-03-05T06:00
verified: 2026-12-05
code_test: run
approved: 2026-12-05 owner standing rule 2026-12-04: web articles publish when QA passes; translation reviewed by a separate AI agent (owner decision 2026-12-05 relayed by coordinating session: no native review)
---

Filmler, lekeli bir görüntüye yakınlaşıp gerçek ortaya çıkana kadar "iyileştir"e basabileceğinizi düşündürür. Gerçek yazılım bunu vaat edemez. **Bulanık bir fotoğrafı netleştirmek** için önce daha iyi bir orijinal arayın, sonra elinizdeki bulanıklığın türünü belirleyin, ardından işe yarayan en yumuşak düzeltmeyi deneyin. Yapay zeka araçları bir resmi çok daha keskin gösterebilir, ama bu keskinliğin bir kısmı modelin tahmini olabilir.

Yazdırmak istediğiniz bir tatil fotoğrafı için bu sorun değildir. Biri o resme bakarak bir kişinin kim olduğuna, bir sayının ne yazdığına ya da ne olduğuna karar verecekse sorundur.

## Her araçtan önce: daha iyi bir dosya bulun

Birçok "bulanık" fotoğraf aslında yalnızca küçük ya da aşırı sıkıştırılmış kopyadır.

- Sohbet uygulamasından gönderilen kopyaya değil, telefonun galerisindeki ya da bulut arşivindeki orijinale bakın.
- Gönderenden ekran görüntüsü yerine dosyanın kendisini isteyin.
- Hemen önce ya da sonra çekilmiş karelere bakın. Seri çekim ya da ikinci bir deneme net olabilir.
- Basılı bir fotoğrafta eski taramayı büyütmek yerine, tarayıcı camını temizleyip baskıyı yeniden tarayın.
- Orijinale dokunmayın, bir kopyayı düzenleyin.

Gerçekten daha net bir kare her yeniden oluşturmayı yener, çünkü gerçekten kaydedilmiş bilgi taşır.

## Sorunu adlandırın

Tam boyuta yakınlaşın ve küçük kenarlara bakın.

| Gördüğünüz | Olası neden | Önce ne denenmeli |
| --- | --- | --- |
| Her yer hafif yumuşak | Küçük odak kaçırma ya da yeniden boyutlandırma | Düşük güçte netleştirme filtresi |
| Kenarlar çift ya da tek yöne sürülmüş | Kamera sarsıntısı veya hareketli konu | Bulanıklık giderme özelliği, mütevazı beklenti |
| Konu yumuşak, arka plan keskin | Odak konunun arkasına düşmüş | Yapay zeka ile bulanıklık giderme, sonra yüzleri dikkatle kontrol |
| Kare bloklar ve haleler | Ağır sıkıştırma | Orijinal dosyayı bulun |
| Keskin ama minik | Düşük çözünürlük | Bir büyütme aracı |
| Kumlanma ve renkli benekler | Düşük ışık gürültüsü | Netleştirmeden önce gürültüyü azaltın |

Büyütme ve netleştirme farklı işlerdir. Büyütme piksel ekler. Netleştirme ya da bulanıklık giderme kenarların görünüşünü değiştirir. Bir araç birini iyi, diğerini kötü yapabilir.

## Çözüm 1: sıradan bir netleştirme filtresi

Klasik bir filtre nesne uydurmaz. Zaten var olan kenarların çevresindeki kontrastı artırır. Python'un Pillow kütüphanesinde [ImageFilter başvurusu](https://pillow.readthedocs.io/en/stable/reference/ImageFilter.html), üç ayarlı `UnsharpMask`'i listeler: yarıçap (radius), yüzde (percent, yani güç) ve netleştirilecek en küçük parlaklık farkı için eşik (threshold). Fotoğraf düzenleyiciler, adları değişse de benzer denetimler sunar.

Düşükten başlayın. Koyu kenarların çevresinde parlak hatlar, pütürlü cilt ve artan gren arayın. Bunlar fazla ileri gittiğinizi gösterir. Önce tam boyutta, sonra insanların gerçekten göreceği boyutta değerlendirin.

## Çözüm 2: fotoğraf uygulamasında bulanıklık giderme düğmesi

Google, [Photos düzenleme sayfasında](https://www.google.com/photos/editing/) Photo Unblur'u yeni ve eski odak dışı fotoğrafları iyileştiren bir özellik olarak tanımlıyor ve sorular bölümünde hareket bulanıklığı ile kamera sarsıntısını gidermek için tasarlandığını söylüyor. Orada gösterilen adımlar: bulanık fotoğrafı açın, Edit'e dokunun, Actions'a dokunun, Unblur'u seçin. Menüler değişir ve bir özellik her cihazda ya da hesapta görünmeyebilir; sizinki farklıysa güncel sayfayı izleyin.

Bir kopya üzerinde deneyin, sonra orijinalle yan yana karşılaştırın.

## Çözüm 3: yapay zeka onarım veya büyütme modeli

[Real-ESRGAN](https://github.com/xinntao/Real-ESRGAN), görüntü ve videoları onarıp büyütmeye yönelik açık kaynaklı bir projedir. Deposu, modellerin sentetik veriyle eğitildiğini söyler ve anime resimlerine yönelik modeller içerir. Bir Python betiği ile taşınabilir bir program sunar; taşınabilir sürümün biraz farklı olabileceğini ve resmi parçalar halinde işlediği için bloklar arasında tutarsızlık gösterebileceğini not eder.

Resminizin türüne uygun bir model seçin. Çizimlere uygun bir model, bir fotoğraftaki dokuyu düzleştirebilir. Betik çalıştırıyorsanız, bir [Python sanal ortamı](@guide:python-venv) paketlerini diğer işlerinizden ayrı tutar.

## Çözüm 4: sohbet tabanlı görsel düzenleyiciden istemek

Bazı asistanlar yüklenen bir resmi metin talimatıyla düzenleyebilir. Google bunu [Gemini görsel düzenleme](https://aistudio.google.com/docs/image-generation) için belgeliyor, üretilen görsellerin SynthID filigranı taşıdığını belirtiyor ve kullanıcılara yükledikleri üzerinde haklara sahip olmaları gerektiğini hatırlatıyor. Bu yol içeriği yeniden çizer, bu yüzden dar bir şey isteyin:

```text
Bu fotoğraftaki bulanıklığı azalt, bunun dışında fotoğrafı değiştirme.
Yüzleri, ifadeleri, yazıları, logoları, renkleri ve kadrajı değiştirme.
Nesne ekleme veya çıkarma.
Bir ayrıntı okunamıyorsa tahmin etmek yerine yumuşak bırak.
```

Talimat değişiklik olasılığını azaltır. Hiçbir şeyi garanti etmez, yani yine karşılaştırmanız gerekir. Bu tür düzenleyicilerin ne olduğunu öğrenmek için [ücretsiz yapay zeka görsel oluşturucular](@guide:free-ai-image-generators) yazısına bakın.

## Kaybolan ayrıntı neden öylece geri gelemez

Bulanıklık komşu değerleri birbirine karıştırır. Farklı orijinaller tam olarak aynı bulanık sonucu verebilir; o zaman hiçbir yöntem yalnızca o sonuca bakarak hangisinden yola çıktığınızı söyleyemez. Bu küçük betik bunu tek bir piksel parlaklık satırında gösterir:

```python
def blur(row):
    """Average each group of three neighbouring pixels."""
    return [sum(row[i:i + 3]) // 3 for i in range(len(row) - 2)]

flat = [100] * 9              # plain grey
striped = [160, 40, 100] * 3  # strong fine detail

assert flat != striped
assert blur(flat) == blur(striped) == [100] * 7
print("original A:", flat)
print("original B:", striped)
print("both blur to:", blur(flat))
```

Düz gri bir satır ile güçlü çizgili bir satır aynı hale gelir. Gerçek kamera bulanıklığı daha karmaşıktır ve bir kısmı, özellikle bulanıklık hafif ve iyi anlaşılmışsa, kısmen geri çevrilebilir. Ana fikir geçerli: ayrıntının kaybolduğu yerde size ayrıntı gösteren araç onu başka bir yerden, örneğin eğitim verisinden getirmiştir.

[PULSE](https://github.com/adamian98/pulse) yüz büyütme projesi bunu açıkça söyler. Notunda, var olmayan insanların hayali yüzlerini ürettiğini ve orijinal görüntüyü tanımlamaya ya da yeniden oluşturmaya yardımcı olmayacağını belirtir. Bu not her ürün için değil, PULSE hakkındadır. Yine de herhangi bir yüz iyileştiriciye taşınacak iyi bir uyarıdır.

## Sonuçta uydurulmuş ayrıntı arayın

İki sürümü aynı yakınlaştırmada yan yana koyun ve bu listeyi tek tek gözden geçirin.

- **Yüzler:** göz biçimi, dişler, benler, kırışıklıklar. Kişiyi tanıyan birine hâlâ ona benzeyip benzemediğini sorun.
- **Yazı:** tabelalar, etiketler, plakalar. Net görünen bir harf yanlış harf olabilir.
- **Desenler:** kumaş, saç, yaprak, tuğla örgüsü. Tekrarlayan ya da mumsu dokuya dikkat edin.
- **Eller ve küçük nesneler:** parmakları, düğmeleri ve pencere camlarını sayın.
- **Kenarlar:** haleleri ve yer değiştirmiş hatları arayın.

Bir ayrıntı yalnızca işlenmiş sürümde varsa, onu doğrulanmamış sayın. Bir resimdeki yazıyı okumak için orijinalden çalışın ve gözle doğrulayın; [fotoğraf ve taramalar için ücretsiz OCR](@guide:ocr-text) yazısında anlatıldığı gibi.

## Ne zaman durmalı

Her yeni geçiş doğrulayabileceğiniz bir şey eklemeden yalnızca sertlik eklediğinde durun. Birkaç aracı art arda çalıştırmak tahminlerini üst üste yığma eğilimindedir. Bazen dürüst sonuç daha küçük bir baskıdır: küçük boyutta gösterilen yumuşak bir fotoğraf, plastik yüzlü büyük bir fotoğraftan çoğu zaman daha iyi görünür.

Yapay zekayla iyileştirilmiş bir görüntüyü bir şüphelinin kimliğini belirlemek, bir anlaşmazlığı çözmek, tıbbi görüntü okumak ya da bir belgeyi doğrulamak için kullanmayın. Orijinali saklayın ve incelemeye yetkin kişiye verin.

## Gizlilik ve dürüstlük

Birçok araç resminizi sunucusuna yükler. Aile fotoğrafları, çocuklar, kimlik belgeleri ya da iş materyali göndermeden önce hizmetin yüklemeleri nasıl işlediğini okuyun. [Yapay zeka gizlilik kontrol listesi](@guide:ai-privacy-checklist) yardımcı olur; bu sitenin [gizlilik politikası](@page:privacy) ise kendi sayfalarımızı kapsar. Şu anda bir fotoğraf netleştirme aracı sunmuyoruz. [Görsel sıkıştırıcımız](/tr/apps/image-compressor/) dosyaları yeniden boyutlandırıp küçültmek içindir. Ayrıntı geri getirmez.

Doğruluğun önemli olduğu bir yerde iyileştirilmiş bir resim paylaşırken yapay zekayla işlendiğini söyleyin ve orijinali saklayın. Okurlar bu sorunun diğer yüzünü [bir görselin yapay zeka üretimi olup olmadığı nasıl anlaşılır](@guide:spot-ai-images) yazısında öğrenebilir.

## Derine inin

**İşlem sırası.** Mantıklı sıra şudur: kırpın, gürültüyü azaltın, bulanıklığı giderin ya da büyütün, sonra son boyut için hafif netleştirme uygulayın. Önce gürültüyü netleştirmek, gürültüyü ayrıntı gibi gösterir.

**Yeni hasar vermeden kaydedin.** Kayıpsız bir çalışma kopyası tutun ve sıkıştırılmış sürümü yalnızca en sonda dışa aktarın.

**Hareket ve odak farkı.** Hareket bulanıklığının bir yönü vardır. Kaçan odak daha eşit yayılır. Biri için yapılan araç diğerinde pek işe yaramayabilir.

**Adil karşılaştırın.** Küçük bir orijinalin yanındaki büyütülmüş sonuç her zaman etkileyici görünür. İkisini de aynı görüntüleme boyutunda inceleyin.

**Yaptığınızı kaydedin.** Aracı, modeli ve ayarları dışa aktarılan dosyanın yanına not edin; böylece siz ya da başkası sonucu tekrarlayabilir veya sorgulayabilir.

## Sık sorulan sorular

### Yapay zeka bulanık bir fotoğrafı kusursuz net yapabilir mi?

Güvenilir biçimde hayır. Hafif yumuşak bir resmi çoğu zaman daha iyi gösterebilir. Bilginin eksik olduğu yerde tahmin yürütür ve bu tahmin ikna edici görünürken yanlış olabilir.

### Yapay zeka olmadan bulanık fotoğraf netleştirebilir miyim?

Evet, yumuşaklık hafifse. Unsharp mask, üretken bir model olmadan kenar kontrastını artırır. Hiç kaydedilmemiş ayrıntıyı geri getiremez.

### Büyütme aracı ile bulanıklık giderme aracı aynı şey mi?

Hayır. Büyütme aracı piksel boyutlarını artırır. Bulanıklık giderme, yumuşaklığı ya da sürünmeyi düzeltmeye çalışır. Bazı ürünler ikisini birleştirir.

### İyileştirilmiş bir fotoğrafla birini teşhis edebilir miyim?

Buna güvenmeyin. İyileştirme yüz hatlarını değiştirebilir. Orijinal dosyayı kullanın ve yetkin bir uzmana danışın.
