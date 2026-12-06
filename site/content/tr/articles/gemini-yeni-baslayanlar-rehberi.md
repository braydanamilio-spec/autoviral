---
id: gemini-beginner-guide
title: Gemini Yeni Başlayanlar Rehberi: Ücretsiz Hesapla Başlayın
description: Ücretsiz hesapla günlük işler için Gemini yeni başlayanlar rehberi: yazma, dosyalar, Gem'ler, sınırlar ve yanıtları denetlemeye dair dürüst ipuçları.
date: 2027-01-06
publish_at: 2027-01-06T06:00
order: 117
category: basics
tags: Gemini|yeni başlayanlar|ücretsiz araçlar
tagkeys: gemini|beginners|free-tools
flow: Oturum açın>Günlük işleri deneyin>Dosya ekleyin>Bir Gem oluşturun>Yanıtları denetleyin
glance: En uygun=Günlük yazılar ve Google uygulamaları|Gerekli=Bir Google hesabı|Dikkat=Bilgileri ve sınırları kontrol edin
anchors: Gemini yeni başlayanlar rehberi|Gemini nasıl kullanılır|yeni başlayanlar için Google Gemini|yeni başlayanlar için Gemini
sources: Gemini Apps Help|https://support.google.com/gemini/answer/13275745;;Use Gems in Gemini Apps|https://support.google.com/gemini/answer/15146780;;File upload limits in Gemini Apps|https://support.google.com/gemini/answer/14903178;;NIST AI Risk Management Framework|https://www.nist.gov/itl/ai-risk-management-framework
related: compare, context, markdown-for-ai, best-free-ai-tools, chatgpt-vs-claude-coding
level: Başlangıç
verified: 2026-12-02
value: Gemini'nin ücretsiz hesap sınırlarının ve Gem'lerden becerilere (skills) geçişin sade bir haritası, kopyalayıp yapıştırılabilen bir dosya sorusu istemi ve sayılar ile alıntılar için güvenmeden önce denetleme rutini.
format: qa-interview
opening: definition-contrast
approved: 2026-12-05 owner standing rule 2026-12-04: web articles publish when QA passes; translation reviewed by a separate AI agent (owner decision 2026-12-05 relayed by coordinating session: no native review)
---

Gemini bir arama motoru değildir, bir bilgi veritabanı da değildir. Google'ın yapay zeka model ailesidir; Gemini uygulaması da bu modeller üzerine kurulu sohbet asistanıdır. Siz sorarsınız, o yazar. Aşağıdakilerin çoğunu bu fark açıklar.

Devamı, şüpheci bir meslektaşın yeni bir araca dokunmadan önce soracağı sorulardan oluşan bir soru-cevap bölümüdür. Yanıtlar bilerek kısa tutuldu. Özellikler ve sınırlar değişir; son söz aşağıda bağlantısı verilen Google yardım sayfalarınındır.

## Temel bilgiler

**S: Gemini aslında ne yapar?**
Google'ın [Gemini Apps Help](https://support.google.com/gemini/answer/13275745) sayfasına göre beyin fırtınasında, taslak ana hatları ve e-posta yazmada, karmaşık konuları özetlemede ve plan yapmada yardımcı olur. Bir istek yazar ya da söylersiniz; o da metin, plan, kod veya başka içerikle yanıt verir.

**S: Hangi modelle konuşuyorum?**
Aynı yardım sayfası, Gemini'nin her istem için otomatik olarak bir model seçtiğini, oturum açmış kullanıcıların ise modeli elle değiştirebildiğini belirtir.

**S: Peki söylediklerine güvenebilir miyim?**
Körü körüne değil. Bilgileri arayıp bulmak yerine işe yarar metni tahmin eder; bu yüzden kendinden emin görünüp yine de yanılabilir. Google'ın kendi yardım sayfası kullanıcılara yanıtları iki kez kontrol etmelerini ve profesyonel tavsiye için onlara dayanmamalarını hatırlatır.

**S: Hesap gerekiyor mu?**
Düz metin sohbetinin ötesindeki her şey için evet. Yardım sayfası, oturum açmadan kullanımın çoğunlukla metin konuşmalarıyla sınırlı olduğunu, dosya yükleme, Gem'ler, geçmiş sohbetler ve kişiselleştirme için ise oturum açmanız gerektiğini açıklar. Özellikler ülkeye, yaşa ve plana göre de değişir; dolayısıyla ekranınız internetteki ekran görüntülerinden farklı olabilir.

## Önce neyi denemeli

**S: Makul bir ilk oturum nasıl olur?**
Oturum açın, bir paragrafı daha kibar biçimde yeniden yazdırmak gibi riski düşük bir iş seçin, yanıtı okuyun, sonra "daha kısa, daha samimi, ünlem işareti olmasın" gibi bir düzeltmeyle karşılık verin. İkinci yanıt genellikle daha iyidir. Asıl beceri sohbet etmektir.

**S: Neleri iyi yapar?**
Kendiniz doğrulayabileceğiniz metin işlerini: e-posta ve gönderileri yeniden yazmak, gezi planı veya çalışma takvimi hazırlamak, bir fikri "bu konuda yeniymişim gibi" açıklamak, dağınık notları başlıklara veya kontrol listelerine dönüştürmek, isim ya da soru üretmek için beyin fırtınası yapmak.

**S: Yanıtlarım neden muğlak?**
Çünkü istek muğlaktı. Karşılaştırın:

| Zayıf istem | Daha güçlü istem |
| --- | --- |
| "Gezimi planla" | "Sahil kasabasına iki günlük, sakin bir gezi planla; orta bütçeli, araba kullanmadan, bir de yağmurlu gün seçeneği olsun" |
| "Bu e-postayı düzelt" | "Ev sahibime yazdığım bu e-postayı yeniden yaz: kibar, kararlı, 120 kelimenin altında, tarihler kalsın" |

[Daha iyi istem yazma](@guide:prompts) rehberimiz ayrıntının neden kazandığını anlatır; prompt engineering rehberi ise daha ileri gider.

## Dosyalar ve uzun belgeler

**S: PDF'imi okuyabilir mi?**
Oturum açtığınızda "Add files" (dosya ekle) seçeneğini kullanın. Google sınırları [dosya sınırları yardım sayfasında](https://support.google.com/gemini/answer/14903178) listeler. 2026-12-02 tarihinde baktığımızda istem başına en fazla 10 dosya, çoğu tür için dosya başına en fazla 100 MB ve video başına en fazla 2 GB, ayrıca temel katmanda daha kısa ses ve video uzunluk üst sınırları ile sayıları yayımlanmamış, dönemsel olarak yenilenen kullanım sınırları yazıyordu. Bunlar değişebilir; bu yazı dahil bir blog yazısına güvenmek yerine o sayfayı okuyun.

**S: Bir dosyadan güvenilir yanıtları nasıl alırım?**
Önce dar bir soru sorun, örneğin "bu belgedeki son tarihleri listele". Her yanıtın nereden geldiğini göstermesini isteyin. Uzun belgelerde bölüm bölüm ilerleyin, çünkü güçlü modellerin bile çalışma belleği sınırlıdır; [bağlam penceresi](@guide:context) açıklamamız bunun nedenini anlatır.

**S: Karşılığında dosya üretebilir mi?**
Yardım sayfası, Gemini'nin Docs, Sheets, PDF, DOCX ve CSV gibi çeşitli biçimlerde dosya oluşturabildiğini ve çoğunun indirilebildiğini ya da Google Drive'a aktarılabildiğini söyler. Kullanılabilirlik hesabınıza ve planınıza bağlıdır.

**S: Yüklememem gereken bir şey var mı?**
Gizlilik ayarlarınızı ve koşulları kontrol etmediyseniz sırları ve başkalarının özel verilerini yüklemeyin.

## Gem'ler ve bilmeniz gereken değişiklik

**S: Gem nedir?**
Google [Gem'leri](https://support.google.com/gemini/answer/15146780), belirli ihtiyaçlar için oluşturup kaydettiğiniz özelleştirilmiş Gemini sürümleri olarak tanımlar. Bilgisayarda: Gemini'yi açın, Settings (Ayarlar), ardından Gems seçeneğini seçin, New Gem'e tıklayın, bir ad ve talimatlar ekleyin, isterseniz Knowledge altına dosya ekleyin ve kaydedin.

**S: Hâlâ böyle mi çalışıyor?**
Belki de hayır. 2026-12-02 tarihinde kontrol ettiğimizde aynı yardım sayfası, Kasım 2026'dan itibaren kişisel Google hesaplarındaki Gem'lerin kaldırılıp otomatik olarak becerilere (skills) dönüştürüldüğünü söylüyordu. Düğme adları ve ekranlar bu rehberden farklı olabilir. Altındaki fikir aynı kalır: iyi ve yeniden kullanılabilir talimatları bir kez yazın.

**S: İlk Gem ya da beceri olarak ne kaydetmeye değer?**
Üç başlangıç örneği: e-posta parlatıcı ("Taslaklarımı sıcak ve kısa bir tonla yeniden yaz. Tüm tarih ve sayıları değiştirmeden bırak."), ders arkadaşı ("Verdiğim konuda bana her seferinde tek soru sor. Yanıtımı bekle.") ve toplantı özetleyici ("Notlarımı kararlar, görevler ve açık sorular haline getir. Sorumlu belirtilmemişse 'belirtilmemiş' yaz."). Ona yeni bir asistana anlatır gibi anlatın: amaç, ton, biçim ve emin olmadığında ne yapacağı.

## Güven ve karşılaştırma

**S: Asgari denetim rutini nedir?**
Üç kontrol. Kaynak isteyin, sonra açın; kaynak yoksa ya da söylenen şeyi söylemiyorsa iddiayı atın. Sayıları, tarihleri ve alıntıları özgün bir sayfadan doğrulayın. Yanıta dayanmadan önce emin olmadığı noktaları listelemesini isteyin. [Yapay zeka halüsinasyonları](@guide:hallucination) rehberimiz hataların neden oluştuğunu açıklar. Sağlık, hukuk veya para konularında resmi kaynakları ve yetkin bir uzmanı kullanın; [NIST AI Risk Management Framework](https://www.nist.gov/itl/ai-risk-management-framework) risk konusunda ücretsiz ve herkese açık bir başvuru kaynağıdır.

**S: Gemini mi, ChatGPT mi, Claude mu?**
Büyük ölçüde örtüşürler, üslupları farklıdır ve değişmeye devam ederler. Zaten Google uygulamaları içinde yaşıyorsanız Gemini doğal biçimde uyar. İki asistanda aynı üç gerçek işi çalıştırıp karşılaştırın; [ChatGPT, Claude ve Gemini karşılaştırmamız](@guide:compare) bunun nasıl yapılacağını gösterir. Kodlama için [ChatGPT ile Claude kodlama karşılaştırmasına](@guide:chatgpt-vs-claude-coding), ücretsiz seçenekler için [ücretsiz yapay zeka araçları derlemesine](@guide:best-free-ai-tools) bakın.

## Daha derine: dosya sorusu istemi ve Gemini'nin yanlış tercih olduğu durumlar

Belgelerle ilgili kötü yanıtların çoğu muğlak sorulardan gelir. Bu şablon kanıt zorunluluğu getirir. Bir dosya ekledikten sonra yapıştırın ve köşeli parantezli kısımları değiştirin.

```text
YALNIZCA ekteki dosyayı kullan. Soru: <sorunuz>.
Her iddia için sayfa ya da bölümü ve kısa bir alıntı ver (15 kelimenin altında).
Dosya bunu söylemiyorsa "dosyada yok" diye yanıtla. Tahmin etme.
Sonunda emin olmadığın her şeyi listele.
```

Yanıtını zaten bildiğiniz bir şey sorarak test edin ve dosyanın bir noktayı kapsamadığını kabul edip etmediğine bakın.

| Durum | Daha iyi seçim | Neden |
| --- | --- | --- |
| Nasılsa düzenleyeceğiniz bir metni taslaklamak ya da yeniden yazmak | Ücretsiz hesapla Gemini | Düşük risk, hızlı geri bildirim |
| Dosyalarınız zaten Google Drive veya Docs'ta | Gemini | Daha az kopyalama |
| Kelimesi kelimesine atıf vermeniz gereken çok sayıda uzun kaynak | [Gemini Notebook](https://blog.google/innovation-and-ai/products/gemini-notebook/notebooklm-gemini-notebook/) (eski adıyla NotebookLM) gibi kaynağa dayalı bir araç | Yanıtlar yüklediklerinize bağlı kalır |
| Özel ya da düzenlemeye tabi veri | Önce kuruluşunuzun kurallarını kontrol edin | Ücretsiz bir tüketici hesabı doğru yer olmayabilir |

Tuzaklar: sınırlar plana göre farklılaşır ve değişir, dönemsel sınırların yayımlanmış sayıları yoktur; uzun bir iş yarıda kalırsa bekleyin ya da bölün. Taranmış PDF'lerin özetleri kötü taramada kaybolan metni atlayabilir; bu yüzden üç bilgiyi rastgele kontrol edin. İlgisiz bir iş için yeni sohbet açın ki önceki bağlam sızmasın. Ayrıca Google ayarlarınızda hesabınızın kişiselleştirme altında neleri kaydettiğini kontrol edin.

**Bu tavsiyenin GEÇERLİ OLMADIĞI durumlar.** İş veya okul hesabı kullanıyorsanız yöneticiniz farklı özellik ve sınırlar tanımlamış olabilir. İşin hukuki, tıbbi ya da mali ağırlığı varsa Gemini en fazla bir uzmana soracağınız soruları hazırlama aracıdır.

Kendi işleriniz için yan yana puan tablosu ister misiniz? Ücretsiz [karşılaştırma kontrol listemizi](@res:free-workflow) indirin ve iki asistanı aynı istemlerle test edin.

## Önemli noktalar

- Dosyaların, Gem'lerin ve kayıtlı sohbetlerin kilidini açmak için bir Google hesabıyla oturum açın.
- Riski düşük günlük işlerle başlayın ve yanıtları takip mesajlarıyla iyileştirin.
- Bağlam ve kısıt içeren ayrıntılı istemler muğlak olanlardan iyidir.
- Güncel dosya ve kullanım sınırları için Google yardım sayfalarına bakın, çünkü değişirler.
- Sürekli tekrarladığınız talimatı, hesabınızın izin verdiği biçimde Gem ya da beceri olarak kaydedin.
- Bir yanıta dayanmadan önce bilgileri, sayıları ve kaynakları doğrulayın.

## Sık sorulan sorular

### Gemini ücretsiz mi?

Gemini uygulamasını ücretsiz bir Google hesabıyla kullanabilirsiniz; bazı özellikler sınırlıdır ya da plana, ülkeye ve yaşa göre değişir. Google ayrıca genişletilmiş sınırlara sahip ücretli planlar sunar. Hesabınızın neleri kapsadığını görmek için Google'ın güncel yardım ve fiyatlandırma sayfalarına bakın.

### Yeni başlayan biri olarak Gemini ile neler yapabilirim?

Yazma, yeniden yazma, planlama ve açıklama işleriyle başlayın. Sonra bir belge yükleyip dar sorular sormayı deneyin ve son olarak tekrarladığınız bir iş için Gem oluşturun. Önemli bilgileri her zaman kendiniz kontrol edin.

### Gemini PDF ve diğer dosyaları okuyabilir mi?

Oturum açtığınızda bir isteme dosya ekleyebilirsiniz. Google dosya sayısı, boyutu, ses veya video uzunluğu ve dönemsel kullanım sınırlarını yayımlar; güncel yardım sayfasını okuyun. Belirli sorular sorun ve her yanıtın nereden geldiğini isteyin.

### Gemini'de Gem nedir?

Gem, e-posta parlatmak ya da bir konuda sizi sınamak gibi belirli bir amaç için kendi talimatlarınızla kaydettiğiniz özelleştirilmiş bir Gemini sürümüdür. Google'ın yardım sayfası, kişisel hesaplardaki Gem'lerin Kasım 2026'dan itibaren becerilere dönüştüğünü söyler; hesabınızın şu an ne gösterdiğini kontrol edin.

### Gemini doğru yanıt verir mi?

Çoğu zaman işe yarar, ama hata yapabilir ve bunu yaparken kendinden emin görünebilir. Google'ın kendisi de yanıtları iki kez kontrol etmeyi önerir. Sayıları, tarihleri ve alıntıları doğrulayın; sağlık, hukuk veya mali kararlar için resmi kaynakları kullanın.
