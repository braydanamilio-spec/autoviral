---
id: ai-privacy-checklist
title: Yapay Zeka Gizlilik Ayarları Kontrol Listesi: 10 Dakika
description: Yapay zeka gizlilik ayarları kontrol listesi: ChatGPT, Claude ve Gemini'de eğitim, geçmiş ve bellek ayarlarını 10 dakikada gözden geçirin.
date: 2026-12-16
publish_at: 2026-12-16T06:00
order: 126
category: basics
tags: gizlilik|ayarlar|veri koruma
tagkeys: privacy|settings|data-protection
flow: Hesapları listele>Eğitim ayarına bak>Geçmişi ve belleği temizle>Bağlantıları denetle>Alışkanlık kur
glance: Süre=Yaklaşık 10 dakika|Kapsam=Eğitim, geçmiş, bellek, bağlantılar|Kural=Ayarlar değişir, resmî sayfaya bakın
anchors: yapay zeka gizlilik ayarları|gizlilik ayarları kontrol listesi|yapay zeka gizlilik|yapay zekada veri gizliliği|sohbet geçmişi ayarları
sources: OpenAI veri denetimleri SSS|https://help.openai.com/en/articles/7730893-data-controls-faq;;OpenAI bellek SSS|https://help.openai.com/en/articles/8590148-memory-faq;;Claude gizlilik ayarlarını değiştirme|https://privacy.claude.com/en/articles/12109829-how-do-i-change-my-privacy-settings;;Gemini Uygulamaları etkinliği|https://support.google.com/gemini/answer/13594961;;Kişisel Verileri Koruma Kurumu|https://www.kvkk.gov.tr/
related: safety, hallucination, context, prompts
level: Başlangıç
verified: 2026-12-02
value: A data-sensitivity decision table plus a copy-paste account inventory, with provider retention periods (Gemini, OpenAI) checked against official pages and a list of settings people confuse (training vs deletion vs memory).
---

Cumartesi sabahı bir kahve alın, bilgisayarı açın ve yıllardır kullandığınız yapay zeka hesaplarını sayın. Büyük ihtimalle birden fazla var: bir sohbet asistanı, belki iş için ikincisi, bir de telefonda ses asistanı. Hiçbirinin ayarlarına bakmadınız çünkü "zaten çalışıyor". Oysa bu ayarlarda sohbet geçmişinizin ne kadar tutulacağı, konuşmalarınızın modelleri geliştirmek için kullanılıp kullanılmayacağı ve sistemin hakkınızda neleri hatırlayacağı gibi önemli kararlar var.

Bu yazıdaki **yapay zeka gizlilik ayarları kontrol listesi** yaklaşık on dakikanızı alır. Her adımda ne aradığınızı ve nerede bulacağınızı anlatıyoruz. Önemli uyarı: arayüzler ve ayar adları sık değişir. Menü yeri farklıysa panik yapmayın; her bölümün sonundaki resmî yardım sayfasına bakın.

## Başlamadan önce: üç ilke

Ayarlara girmeden bu üç ilkeyi aklınızda tutun:

- **Ayar bir sigorta, güvenlik duvarı değil.** Eğitim ayarını kapatmak, yazdığınız metnin sağlayıcıya gitmediği anlamına gelmez; yalnızca nasıl kullanılabileceğini etkiler. Hassas veriyi hâlâ yapıştırmamalısınız.
- **Hesap türü kuralları değiştirir.** Bireysel ücretsiz hesaplarla kurumsal, eğitim ve API planlarının veri koşulları genellikle farklıdır. Kendi planınızın koşullarını okuyun.
- **Rakamlara değil kaynağa güvenin.** Saklama süreleri ve politikalar değişir; bu yazıda bilerek az sayı veriyoruz. Güncel değerler için sağlayıcıların resmî sayfalarına bakın.

Genel bir çerçeve için [yapay zeka güvenli kullanım rehberimiz](@guide:safety) iyi bir tamamlayıcı.

## Adım 1: Hesap envanterinizi çıkarın

Önce hangi hesaplarınızın olduğunu bilmelisiniz. Bir kâğıda veya not defterine şunları yazın:

1. Kullandığınız sohbet asistanları ve hangi e-posta adresiyle açıldıkları.
2. İş, okul ve kişisel hesapların ayrımı.
3. Telefon uygulamalarında oturum açık olanlar ve ses asistanı özellikleri.
4. Tarayıcı eklentileri veya e-posta, takvim gibi servislere bağlı yapay zeka özellikleri.

Eski, artık kullanmadığınız hesaplar en büyük sessiz risktir. Kullanmadığınız bir hesabı kapatmak ya da geçmişini silmek, savunma yüzeyinizi küçültür.

## Adım 2: Model eğitimi ayarını bulun

En önemli anahtar genellikle konuşmalarınızın modelleri geliştirmek için kullanılıp kullanılmayacağını belirleyen ayardır.

- **ChatGPT:** OpenAI'nin [veri denetimleri sayfasına](https://help.openai.com/en/articles/7730893-data-controls-faq) göre profil menüsünden Ayarlar, sonra Veri denetimleri bölümüne girip "Modeli herkes için geliştir" ayarını kapatabilirsiniz. Aynı sayfa, bir yanıta beğen veya beğenme verdiğinizde ilgili tüm konuşmanın eğitimde kullanılabileceği konusunda uyarıyor. Ayrıca sayfa, eğitim ayarını kapatmanın kayıtlı sohbetlerinizi silmediğini de belirtiyor.
- **Claude:** Anthropic'in [gizlilik ayarlarını değiştirme sayfasına](https://privacy.claude.com/en/articles/12109829-how-do-i-change-my-privacy-settings) göre Ayarlar, Gizlilik yolundaki "Help Improve our AI models" (yapay zeka modellerimizi geliştirmeye yardım et) anahtarını istediğiniz zaman açıp kapatabilirsiniz. Sayfaya göre kapatmak yeni sohbetlerin gelecekteki eğitimde kullanılmasını önler; eğitimi zaten başlamış veriler ve eğitilmiş modeller etkilenmez, güvenlik sınıflandırıcılarının işaretlediği konuşmalar ise güvenlik çalışmaları için yine kullanılabilir. Tüketici planları (Free, Pro, Max) ile ticari planların koşulları farklıdır; kendi planınızı kontrol edin.
- **Gemini:** Google'ın [Gemini Uygulamaları yardım sayfasına](https://support.google.com/gemini/answer/13594961) göre etkinlik/geçmiş ayarı, sohbetlerinizin kaydedilip kaydedilmeyeceğini ve hizmetlerin geliştirilmesinde kullanılıp kullanılamayacağını etkiler. Aynı sayfa, geçmiş kapalı olsa bile sohbetlerin bir süre daha tutulabildiğini ve incelemeye alınmış sohbetlerin silseniz de uzun süre saklanabildiğini belirtiyor. Ayrıntıyı oradan okuyun.

Bu üç sağlayıcıdaki ayarın adı ve konumu zamanla değişebilir. Önemli olan, "Bu konuşmalar modeli geliştirmek için kullanılabilir mi?" sorusunun cevabını bilmenizdir.

## Adım 3: Sohbet geçmişini ve geçici sohbetleri yönetin

Geçmiş, kullanışlıdır ama aynı zamanda hesabınız ele geçirilirse okunabilecek bir arşivdir. Şunları yapın:

- Artık ihtiyacınız olmayan hassas konuşmaları silin. Silmenin ne anlama geldiğini sağlayıcının sayfasından okuyun; bazı servislerde kayıtlar bir süre daha tutulabilir.
- Ara sıra gelen hassas sorular için **geçici sohbet** modunu kullanın. OpenAI'nin açıklamasına göre geçici sohbet geçmişte görünmez, bellek oluşturmaz ve model geliştirmede kullanılmaz; ancak güvenlik amacıyla sınırlı bir süre tutulabilir. Gemini'de de geçici sohbet seçeneği var.
- Geçici sohbeti kaydederseniz normal sohbete dönüşebileceğini unutmayın.

Silme ile eğitim ayarı farklı şeylerdir. Eğitimi kapatmak mevcut sohbetleri silmez; sohbetleri silmek de başka bir adımdır.

## Adım 4: Belleği gözden geçirin

Bazı asistanlar sizinle ilgili bilgileri sohbetler arasında hatırlar. Bu, kişiselleştirme için faydalı ama sizin düşündüğünüzden fazlasını kaydetmiş olabilir. OpenAI'nin [bellek SSS](https://help.openai.com/en/articles/8590148-memory-faq) sayfasına göre Ayarlar, Kişiselleştirme, Bellek yolundan bellek özetini görebilir, tek tek öğeleri silebilir, belleği tümden kapatabilir ve geçmiş sohbetlere başvurmayı ayrıca durdurabilirsiniz. Ayrıca bir anıyı silmek, geldiği sohbeti silmez; ikisini ayrı ayrı temizlemeniz gerekebilir.

Kontrol listesi:

- Belleğe kaydedilmiş sağlık, finans, aile veya iş sırrı var mı?
- Yanlış veya eski bir bilgi mi hatırlanıyor? Yanlış bellek, yanıt kalitesini de bozar; bu yüzden temizlemek hem gizlilik hem doğruluk için iyidir. Doğruluk konusunu [halüsinasyon rehberimizde](@guide:hallucination) bulabilirsiniz.
- Bu özelliğe gerçekten ihtiyacınız var mı? İhtiyacınız yoksa kapatın.

## Adım 5: Bağlı uygulamaları ve izinleri denetleyin

Birçok asistan e-posta, takvim, dosya depolama ve diğer servislere bağlanabilir. Her bağlantı, asistana yeni bir erişim kapısı açar.

1. Ayarlardaki bağlı uygulamalar veya bağlayıcılar listesini açın.
2. Kullanmadığınız her bağlantıyı kaldırın.
3. Kalan bağlantılar için erişimin sadece okuma mı yoksa yazma izni mi verdiğine bakın.
4. Tarayıcı eklentilerini ve mobil uygulama izinlerini (mikrofon, kamera, konum, fotoğraflar) gözden geçirin.

Bir asistan size ait belgeleri okuyabiliyorsa, o belgelerdeki gizli talimatlar da asistanı yanıltabilir. Bu risk, [bağlam penceresinin nasıl çalıştığını](@guide:context) anlayınca daha net görülür: modele giren her metin aynı havuzda buluşur.

## Adım 6: Hesap güvenliğini sıkılaştırın

Gizlilik ayarları kadar hesabın kendisinin güvenliği de önemlidir:

- Her hesap için benzersiz ve uzun bir parola kullanın; parola yöneticisi bunu kolaylaştırır.
- Mümkün olan her yerde iki adımlı doğrulamayı açın.
- Açık oturumlar ve cihaz listesini gözden geçirip tanımadığınız cihazları çıkarın.
- Paylaşılan bağlantıları kontrol edin: bazı servisler sohbetleri bağlantıyla paylaşmaya izin verir ve bu bağlantılar sizin silmenize kadar erişilebilir kalabilir. Gereksiz paylaşımları kaldırın.

## Sonraki aylar için küçük alışkanlıklar

Bu kontrolü yılda iki kez tekrarlayın. Ayrıca her istemden önce şu kısa soruyu sorun: "Bu metin bir ekran görüntüsü olarak herkese açık bir yerde görünse sorun olur muydu?" Cevap "evet" ise metni sadeleştirin, isimleri ve rakamları yer tutucuyla değiştirin. Daha iyi istemler yazmayı da öğrenmek isterseniz [istem yazma rehberimiz](@guide:prompts) yardımcı olur.

Türkiye'de yaşıyorsanız kişisel verilerin işlenmesiyle ilgili haklarınız ve yükümlülükleriniz için [Kişisel Verileri Koruma Kurumu](https://www.kvkk.gov.tr/) sayfalarına göz atabilirsiniz. Hukuki bir durumda uzmandan destek alın; bu yazı hukuki tavsiye değildir.

## Daha derine: veri hassasiyetine göre karar çerçevesi

Aynı ayar her veri için yeterli değildir. Şu tabloyu kendi hesaplarınıza uygulayın:

| Veri türü | Ayar yeterli mi? | Önerilen davranış |
| --- | --- | --- |
| Genel sorular, öğrenme | Evet | Varsayılan ayarlar yeterli olabilir |
| İş taslağı, kendi metniniz | Kısmen | Eğitim ayarını kapatın, geçici sohbet kullanın |
| Müşteri verisi, kişisel veri | Hayır | Anonimleştirin ya da onaylı kurumsal araç kullanın |
| Parola, kimlik, sağlık, hukuk | Hayır | Hiç yapıştırmayın |

Saklama süreleri sağlayıcıya göre farklıdır ve değişir. Kontrol tarihimiz 2026-12-02: Google'ın Gemini sayfasına göre geçmiş açıkken sohbetler varsayılan olarak 18 ay sonra silinir (3, 36 ay veya süresiz olarak değiştirilebilir); geçmiş kapalıyken ve geçici sohbetlerde kayıtlar hesabınızla yaklaşık iki ay tutulur; insan incelemesine giren sohbetler hesabınızdan ayrılsa da 3 yıla kadar saklanabilir ve geçmişi silmek bunları kaldırmaz. OpenAI'ye göre geçici sohbetler en fazla 30 gün tutulabilir ve silinen kayıtlı belleklere ait günlükler 30 güne kadar saklanabilir.

**Kopyalanabilir hesap envanteri** (tabloya yapıştırın, köşeli parantezleri doldurun):

```
Hesap | E-posta | Plan türü | Eğitim ayarı (A/K) | Bellek (A/K) | Bağlı uygulamalar | 2 adımlı doğrulama (E/H) | Son kontrol
[ChatGPT] | [adres] | [Free/İş] | [ ] | [ ] | [liste] | [ ] | [gg.aa.yyyy]
```

**Sık yapılan hatalar**

- Eğitimi kapatıp geçmişi silmemek: iki ayrı ayardır.
- Beğen/beğenme düğmesine basmak: OpenAI'ye göre ilgili konuşmanın tamamı eğitim için kullanılabilir.
- Bellekteki bir kaydı silip geldiği sohbeti bırakmak.
- Kişisel hesabı işte kullanmak.

**Bu öneriler ne zaman geçerli değil?** Yöneticisi olan iş, okul ve kurumsal hesaplarda bu ayarların çoğu kilitli ya da sözleşmeyle belirlenmiş olabilir; orada tek yetkili kaynak BT ekibinin politikasıdır.

## İş ve okul hesapları için ek notlar

Çalışıyorsanız veya öğrenciyseniz kişisel ve kurumsal hesaplarınızı kesinlikle karıştırmayın. Kurumun onayladığı bir asistan varsa onu kullanın; onaysız bir kişisel hesaba iş belgesi yüklemek hem şirket politikasını ihlal edebilir hem de verinin kontrolünü kaybetmenize yol açar. Yöneticinin yönettiği hesaplarda ayarların çoğu kilitli olabilir; bu normaldir ve çoğu zaman sizi korumak için vardır. Hangi verilerin paylaşılabileceğinden emin değilseniz BT veya veri koruma sorumlusuna sorun, sonra sohbete yapıştırın; tersi değil.

Ailenizdeki çocuklar veya yaşlılar için de aynı listeyi bir kez birlikte yapmak iyi bir fikirdir. Özellikle ses asistanı, fotoğraf yükleme ve bağlı uygulama izinleri herkesin gözünden kaçar.

## Bir istem yazmadan önce kendinize sorun

Ayarlar önemli, ama günlük davranışınız daha da önemli; bu yüzden iyi istem alışkanlıkları için [istem rehberimize](@guide:prompts) da bakın. İstem göndermeden önce şu üç soruyu sorun: Bu metinde bir kişiyi tanımlayan bilgi var mı? Paylaşma iznim var mı? Aynı sonucu isimsiz ve rakamsız bir örnekle alabilir miyim? Üçüncü sorunun cevabı çoğu zaman evettir; çünkü model, "Müşteri A" ile "Ayşe Yılmaz" arasındaki farkı yazım kalitesi açısından ayırt etmez.

Bu listeyi yazdırıp hesaplarınızı tek tek işaretlemek isterseniz [güvenli yapay zeka kullanımı kontrol listesini](@res:safety) indirin.

## Önemli çıkarımlar

- Önce hesapları sayın; unutulmuş hesaplar en büyük risktir.
- Model eğitimi ayarını bulun ve bilinçli bir seçim yapın; bu ayar mevcut sohbetleri silmez.
- Geçici sohbetleri hassas sorular için kullanın, ama ne vaat ettiklerini resmî sayfadan okuyun.
- Belleği gözden geçirin; yanlış veya gereksiz bilgileri silin.
- Bağlı uygulamaları ve izinleri en aza indirin; iki adımlı doğrulamayı açın.
- Hiçbir ayar, hassas veriyi paylaşmama alışkanlığının yerini tutmaz.

## Sık sorulan sorular

### Eğitim ayarını kapatırsam verilerim tamamen güvende olur mu?

Hayır. Bu ayar, konuşmalarınızın model geliştirmede kullanılıp kullanılmayacağını etkiler; ancak verileriniz yine de sağlayıcının sistemlerinde işlenir ve belirli amaçlarla bir süre saklanabilir. Hassas veriyi paylaşmamak en güvenli yoldur.

### Sohbetlerimi silersem gerçekten kalıcı olarak silinir mi?

Silme davranışı sağlayıcıya göre değişir. Bazı servisler güvenlik veya yasal nedenlerle kayıtları sınırlı bir süre daha tutabilir. Kesin bilgi için sağlayıcının veri saklama ve silme sayfasını okuyun.

### Geçici sohbet tam gizlilik sağlar mı?

Hayır. Geçici sohbetler genellikle geçmişe kaydedilmez ve model geliştirmede kullanılmaz, ama güvenlik amacıyla bir süre tutulabilir. Sağlayıcının açıklamasını okuyun ve çok hassas verileri yine de paylaşmayın.

### İş hesabımdaki ayarları kendim değiştirebilir miyim?

Çoğu zaman hayır; kurumsal hesapların veri ayarlarını genellikle yöneticiler belirler. Hangi verileri paylaşabileceğiniz konusunda şirketinizin politikasına ve BT ekibine danışın.

### Bu kontrolü ne sıklıkla yapmalıyım?

Yılda iki kez yeterlidir. Ayrıca bir servisin gizlilik politikasında veya arayüzünde büyük bir değişiklik duyurulduğunda ya da yeni bir hesap açtığınızda tekrar bakın.
