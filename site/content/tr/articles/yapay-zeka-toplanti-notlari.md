---
id: ai-meeting-notes
title: Yapay Zeka ile Toplantı Notları: Karar ve Sorumlu Çıkarın
description: Yapay zeka ile toplantı notu almak: transkriptten karar, sorumlu ve tarih listesi çıkarma adımları, araç türleri, izin ve gizlilik uyarıları.
date: 2026-12-26
publish_at: 2026-12-26T06:00
order: 105
category: workflows
tags: toplantı notları|verimlilik|ücretsiz araçlar
tagkeys: meeting-notes|productivity|free-tools
flow: Toplantıyı kaydet>Transkript al>Yapay zekaya işlet>Kararları doğrula>Paylaş
glance: Çıktı=Karar, sorumlu, tarih|Risk=Yanlış atama ve eksik bağlam|Kural=Önce katılımcılardan izin al
anchors: yapay zeka ile toplantı notları|toplantı notu alma|yapay zeka toplantı özeti|toplantı notları|toplantı özeti
sources: Google Meet notları yardım sayfası|https://support.google.com/meet/answer/14754931;;Teams'te Copilot ile toplantılara yetişme|https://support.microsoft.com/en-us/copilot-teams;;OpenAI veri denetimleri SSS|https://help.openai.com/en/articles/7730893-data-controls-faq;;Kişisel Verileri Koruma Kurumu|https://www.kvkk.gov.tr/
related: safety, prompts, free-workflow, hallucination
level: Başlangıç
verified: 2026-12-02
value: A two-pass chunked extraction prompt with mandatory transcript quotes for verification, plus a Turkish-specific check that Google Meet's note-taking does not list Turkish as a supported language (checked 2026-12-02).
---

Cuma öğleden sonra, bir saat süren proje toplantısı yeni bitti. Beş kişi konuştu, iki kişi bölündü, biri "bunu ben alırım" dedi ama kimse hangi tarihe kadar olduğunu hatırlamıyor. Ertesi sabah herkesin kafasında farklı bir sürüm var. Bu tanıdık geliyorsa, toplantının asıl sorunu konuşulanlar değil; konuşulanların karara ve sorumluya dönüşmemesidir.

Bu yazıda **yapay zeka ile toplantı notları** nasıl alınır, hangi araç türleri işe yarar, bir transkriptten karar ve sorumlu listesi çıkarmak için hangi istemi kullanmalısınız ve en önemlisi, hangi hatalara ve gizlilik risklerine dikkat etmelisiniz, bunları ele alıyoruz. Amaç, not tutmayı otomatikleştirmek ama sorumluluğu devretmemek.

## Toplantı notu aracı türleri

Piyasada çok sayıda ürün var ve özellikleri sürekli değişiyor; bu yüzden markadan çok türe bakmak daha doğru. Üç temel yaklaşım var:

| Yaklaşım | Nasıl çalışır | Artıları | Eksileri |
| --- | --- | --- | --- |
| Toplantı platformunun yerleşik özelliği | Platform kaydı veya transkripti alıp özet üretir | Kurulum kolay, katılımcılar bilgilendirilir | Plan ve yönetici ayarlarına bağlı |
| Bağımsız not alma uygulaması | Toplantıya katılır veya sesi dinler | Platformdan bağımsız çalışabilir | Üçüncü tarafa veri gider, izin gerekir |
| Kendi transkriptinizi sohbet asistanına vermek | Transkripti siz yapıştırır veya yüklersiniz | Çıktıyı kendi istemlerinizle şekillendirirsiniz | Elle adım gerekir, veri gizliliğine dikkat |

Örneğin Google Meet'in [yardım sayfasına](https://support.google.com/meet/answer/14754931) göre "Benim için not al" özelliği notları bir Google Dokümanı'nda toplayabiliyor, geç katılanlar için "şimdiye kadarki özet" sunabiliyor ve organizatöre toplantı sonrasında özet bağlantısı gönderebiliyor. Aynı sayfa, özelliğin uygun bir Google Workspace sürümü veya Google yapay zeka planı gerektirdiğini, yöneticinin kapatabileceğini veya katılımcı onayı isteyebileceğini ve özetlerin eksik ya da hatalı olabileceğini de belirtiyor. Ayrıca toplantıda aynı anda birden fazla dilin konuşulmasının şu an desteklenmediği not ediliyor. Microsoft tarafında da Teams'te Copilot ile toplantılara yetişme özellikleri var; kapsam ve lisans koşulları için [Microsoft destek sayfasına](https://support.microsoft.com/en-us/copilot-teams) bakın. Zoom ve benzeri platformlarda da yerleşik özet özellikleri bulunuyor; kendi planınızda neyin açık olduğunu platformun resmî yardım sayfasından kontrol edin.

Bu özellikler plana, bölgeye, dile ve yönetici ayarlarına bağlı olarak değişir. Kendi hesabınızda var olup olmadığını denemeden varsaymayın.

## Başlamadan önce: izin ve gizlilik

Toplantı kaydetmek ve yapay zekaya işletmek, sıradan bir not tutmaktan farklı sorumluluklar getirir.

- **Katılımcıları önceden bilgilendirin.** Kayıt veya yapay zeka özetinin kullanılacağını toplantı başında söyleyin. Yazılı bir not iyidir.
- **Kurum politikasını kontrol edin.** Şirketiniz hangi araçları onayladı? Onaylanmamış bir araca müşteri toplantısını yüklemeyin.
- **Hassas konuları dışarıda bırakın.** İnsan kaynakları, hukuk ve finans toplantılarını genel amaçlı araçlara vermeyin.
- **Verinin nereye gittiğini bilin.** Sohbet asistanına transkript yapıştırıyorsanız, sağlayıcının eğitim ve saklama ayarlarını kontrol edin; OpenAI'nin [veri denetimleri sayfası](https://help.openai.com/en/articles/7730893-data-controls-faq) bu ayarın nasıl yönetildiğini anlatıyor.

Türkiye'de kişisel verilerin işlenmesiyle ilgili yükümlülükler için [Kişisel Verileri Koruma Kurumu](https://www.kvkk.gov.tr/) sayfaları başvurulacak bir kaynaktır; bu yazı hukuki tavsiye değildir. Genel güvenlik alışkanlıkları için [güvenli kullanım rehberimize](@guide:safety) göz atın.

## Adım adım: dağınık bir toplantıdan net karar listesine

Aşağıdaki akış, hangi aracı kullanırsanız kullanın işe yarar.

1. **Toplantıdan önce gündemi yazın.** Üç ila beş madde yeterli. Yapay zeka, gündem varsa konuşulanları o başlıklara daha iyi yerleştirir.
2. **Kaydı ve transkripti alın.** Platformun yerleşik özelliğini veya kendi aracınızı kullanın. Ses kalitesi sonucu doğrudan etkiler: herkesin sırayla konuşması ve isimlerin söylenmesi yararlıdır.
3. **Transkripti temizleyin.** Yanlış duyulmuş özel isimleri, ürün adlarını ve kısaltmaları düzeltin. Türkçede özel isimler ve ek almış yabancı sözcükler sık yanlış yazılır.
4. **Yapılandırılmış bir istemle işletin.** Aşağıdaki örneği kendi işinize uyarlayın.
5. **Çıktıyı insan olarak doğrulayın.** Özellikle sorumlu isimlerini ve tarihleri toplantıdaki gerçek konuşmayla karşılaştırın.
6. **Hemen paylaşın.** En geç aynı gün, katılımcılara gönderin ve itiraz için kısa bir süre tanıyın.

### Örnek istem

> Aşağıdaki toplantı transkriptini oku. Şu başlıklar altında Türkçe, kısa maddeler halinde yaz: 1) Alınan kararlar, 2) Görev, sorumlu kişi ve söylenmişse tarih (tablo olarak), 3) Açık kalan sorular, 4) Bir sonraki toplantıya taşınanlar. Transkriptte açıkça geçmeyen hiçbir kişi, tarih veya karar ekleme. Emin olmadığın yere "belirtilmedi" yaz.

Bu istemdeki en önemli cümle son ikisidir. Modelin boşlukları kendiliğinden doldurmasını engellerler. Daha iyi istemler yazmak için [istem yazma rehberimizi](@guide:prompts) kullanabilirsiniz.

## Yapay zekanın toplantı notlarında sık yaptığı hatalar

Araçlar çok işe yarar ama kusursuz değildir. Şunlara dikkat edin:

- **Yanlış kişiye görev atama.** "Ben bakarım" diyen kişiyi yanlış eşleştirebilir. Sorumluları her zaman kontrol edin.
- **Uydurulmuş ayrıntı.** Dil modelleri, boşluk gördüklerinde makul görünen ama doğru olmayan ayrıntılar üretebilir. Bu davranışı [halüsinasyon rehberimizde](@guide:hallucination) anlattık.
- **Ton ve ironinin kaybolması.** "Harika, yine mi?" gibi bir cümle ciddiye alınıp yanlış yorumlanabilir.
- **Birden fazla dil karışınca bozulma.** Aynı toplantıda Türkçe ve İngilizce karışıyorsa transkript ve özet kalitesi düşebilir; bazı araçlar aynı anda tek dili destekler.
- **Uzun transkriptlerde detay kaybı.** Çok uzun metinlerde modelin işleyebileceği miktar sınırlıdır. [Bağlam penceresi rehberimiz](@guide:context) bunu açıklıyor; çözüm olarak toplantıyı bölümlere ayırıp önce her bölümü özetleyin.
- **Kısa toplantılarda zayıf özet.** Bazı araçlar çok kısa toplantılarda eksik veya hatalı özet üretebilir.

## Ücretsiz veya düşük bütçeli bir akış

Bütçeniz sınırlıysa şu basit düzeni deneyebilirsiniz:

- Toplantıyı yerleşik kayıt veya transkript özelliğiyle ya da telefonunuzun ses kaydıyla kaydedin; kayıt için izin almayı unutmayın.
- Transkripti kendiniz temizleyin ve hassas bilgileri çıkarın.
- Bir sohbet asistanına yukarıdaki istemle işletin.
- Çıktıyı ortak bir belgede (karar günlüğü) saklayın.

Ücretsiz planların sınırları değişir; güncel durum için sağlayıcıların sayfalarına bakın. Daha geniş bir ücretsiz araç düzeni için [ücretsiz yapay zeka araçları iş akışı rehberimize](@guide:free-workflow) göz atabilirsiniz.

## Daha derine: uzun transkript ve Türkçe için sağlamlaştırma

**Önce dil kontrolü.** Google Meet'in yardım sayfasına göre (2026-12-02'de kontrol edildi) "Benim için not al" özelliğinin desteklediği konuşma dilleri arasında Türkçe yok; liste İngilizce, Fransızca, Almanca, İtalyanca, Japonca, Korece, Portekizce ve İspanyolca ile sınırlı ve toplantı başına tek dil destekleniyor. Türkçe toplantılarda bu yüzden kayıt ve transkripti başka bir araçla almak ya da kendi transkriptinizi işletmek gerekebilir. Liste değişebilir; önce kısa bir deneme yapın.

**Karar çerçevesi**

| Durum | Tercih |
| --- | --- |
| Hassas konu (İK, hukuk, finans) | Elle not; ya da yalnızca kurumun onayladığı araç |
| Rutin ekip toplantısı, desteklenen dil | Platformun yerleşik özelliği |
| Türkçe, platform desteklemiyor | Kendi transkriptiniz, isimler çıkarılmış hâlde |

**Uzun transkript için iki aşamalı yöntem.** Modelin bir seferde işleyebileceği metin sınırlıdır ve uzun metinlerde ayrıntı kaybolabilir. Transkripti 15-20 dakikalık bölümlere ayırın; her bölüme şu istemi verin (köşeli parantezler sizin):

```
Aşağıdaki toplantı bölümünden yalnızca şunları çıkar:
KARAR: [metinde açıkça verilen kararlar]
GÖREV: ne | kim | ne zamana kadar (yoksa "belirtilmedi")
AÇIK SORU: [cevaplanmamış sorular]
Her madde için transkriptten kısa bir alıntı ver. Metinde olmayanı ekleme.
Bölüm: [metin]
```

Sonra bütün bölüm çıktılarını tek mesajda birleştirip "Çelişen veya tekrarlanan maddeleri birleştir, alıntıları koru" deyin. Alıntı zorunluluğu doğrulamayı hızlandırır: göreve bakıp transkriptte o cümleyi bulursunuz.

**Doğrulama kuralı:** her görev satırını, alıntısıyla toplantıdaki konuşmaya karşı kontrol edin; sorumlu kişi ve tarih alanlarında "belirtilmedi" görürseniz boşluğu kendiniz toplantıdan sonra doldurmayın, kişiye sorun.

**Sık hatalar:** özel isimlerin ve ek almış sözcüklerin yanlış duyulması; ironinin ciddiye alınması; transkripte kişisel veri girdiği hâlde onu temizlemeden sohbet asistanına yapıştırmak; modelin "belirtilmedi" yerine tahmin yürütmesi.

**Bu yöntem ne zaman geçerli değil?** Toplantı çok kısaysa (birkaç dakika) ya da zaten yazılı gündem ve karar maddeleri varsa elle not almak daha hızlıdır. Kayıt iznini alamıyorsanız ya da kurum kaydı yasaklıyorsa yöntemi hiç uygulamayın.

## Karar günlüğü: asıl kazanç

Toplantı özetlerinin en büyük faydası, her toplantının sonunda aynı biçimde bir **karar günlüğü** üretmektir. Basit bir şablon:

- Tarih ve toplantı adı
- Alınan kararlar (her biri tek cümle)
- Görevler: ne, kim, ne zamana kadar
- Açık sorular
- Bir sonraki adım

Üç ay sonra "Bunu neden böyle yapmıştık?" diye sorulduğunda cevabı bulmak dakikalar sürer. İnsanlar bu günlüğe güvendikçe toplantılarda "kim yapacak?" sorusunu o an sormaya başlar; asıl kültürel değişim burada.

## Küçük bir ekip için örnek akış

Üç kişilik bir ajansı düşünün. Her pazartesi bir planlama toplantısı yapıyorlar. Toplantı başında biri "Bu görüşmeyi not için kaydediyoruz, itiraz eden var mı?" diyor. Kayıt sonrası transkript çıkıyor, isimler düzeltiliyor ve yukarıdaki istemle işletiliyor. Çıktıdaki her görevi toplantıdan hemen sonra herkes kendi adına bakıp "Evet, bu benim" diye onaylıyor. Böylece hata bir gün içinde yakalanıyor, bir hafta sonra değil. Bu küçük onay adımı, yapay zekanın toplantı notlarını güvenilir kılan şeydir.

Bu akışı ekibinize uyarlayıp kullanmak için [ücretsiz yapay zeka iş akışı kontrol listesini](@res:free-workflow) indirebilirsiniz.

## Önemli çıkarımlar

- Yapay zeka notu çıkarır; karar ve sorumluluk doğrulaması insanın işidir.
- Toplantı kaydetmeden önce katılımcılardan izin alın ve kurum politikasına uyun.
- Önce yerleşik platform özelliklerini deneyin; planınızda olup olmadığını resmî sayfadan kontrol edin.
- İstemde "transkriptte olmayanı ekleme" demek, uydurma riskini azaltır.
- Hassas toplantıları genel amaçlı araçlara vermeyin.
- Her toplantı sonunda aynı biçimde bir karar günlüğü tutun.

## Sık sorulan sorular

### Yapay zeka toplantı notları ne kadar doğru?

Ses kalitesine, dile ve toplantı yapısına göre değişir. Özetler eksik veya hatalı olabilir; özellikle isimler, tarihler ve görev atamaları elle doğrulanmalıdır. Kesin bir doğruluk oranı vaat eden iddialara temkinli yaklaşın.

### Toplantıyı kaydetmek için izin gerekir mi?

Genellikle katılımcıları bilgilendirmek ve gerekli izinleri almak iyi uygulamadır; bazı kurumlarda ve ülkelerde zorunludur. Kurumunuzun politikasına ve yerel mevzuata bakın, emin değilseniz hukuk veya veri koruma sorumlusuna danışın.

### Türkçe toplantılarda yapay zeka iyi çalışır mı?

Araca göre değişir. Örneğin Google Meet'in not alma özelliğinin desteklediği diller arasında 2026-12-02 itibarıyla Türkçe görünmüyor; başka araçlarda Türkçe desteği olabilir ama kalite ses koşullarına bağlıdır. Kullandığınız aracın güncel dil listesini kontrol edin ve önce kısa bir deneme toplantısı yapın.

### Transkripti sohbet asistanına yapıştırmak güvenli mi?

Transkript hassas bilgi içeriyorsa riskli olabilir. Önce isimleri ve gizli ayrıntıları çıkarın, sağlayıcının veri ve eğitim ayarlarını kontrol edin. Kurumsal toplantılarda onaylı araçları tercih edin.

### Ücretsiz bir araç yeterli olur mu?

Düzenli ve kısa toplantılar için çoğu zaman yeterlidir. Uzun, çok katılımcılı veya çok dilli toplantılarda sınırlara takılabilirsiniz. İhtiyacınız arttıkça planları resmî fiyat sayfalarından karşılaştırın.
