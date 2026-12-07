---
id: text-to-speech
title: Ücretsiz Metinden Sese: Seçenekleriniz ve Lisans Kontrolleri
seo_title: Ücretsiz Metinden Sese: Seçenekler ve Lisans Kontrolü
description: Cihazınızdan, açık kaynaklı bir motordan veya bulut hizmetinden ücretsiz metinden sese ve sesi yayımlamadan önce lisansta kontrol etmeniz gerekenler.
order: 236
category: workflows
tags: metinden sese|yapay zeka sesi|lisanslama
tagkeys: text-to-speech|ai-voice|licensing
flow: Kullanımı belirleyin>Yol seçin>Koşulları okuyun>Bir paragraf deneyin>Kayıt tutun
glance: Yalnızca dinleme=cihaz sesi|Yayımlama=önce lisansı okuyun|Ücretsiz olması=serbestçe kullanılabilir demek değil
anchors: ücretsiz metinden sese|metinden sese lisansı|videolar için ücretsiz yapay zeka sesi|yazıyı sese çevirme
sources: Apple: macOS Tahoe software license agreement|https://www.apple.com/legal/sla/docs/macOSTahoe.pdf;;ElevenLabs: can I publish the content I generate|https://elevenlabs.io/docs/help-center/legal/can-i-publish-the-content-i-generate-on-the-platform;;Google: Gemini API Additional Terms of Service|https://aistudio.google.com/docs/terms;;Piper: open-source speech engine|https://github.com/OHF-Voice/piper1-gpl;;Piper: voices and model cards|https://github.com/OHF-Voice/piper1-gpl/blob/main/docs/VOICES.md;;Piper: command-line guide|https://github.com/OHF-Voice/piper1-gpl/blob/main/docs/CLI.md;;MDN: SpeechSynthesis|https://developer.mozilla.org/en-US/docs/Web/API/SpeechSynthesis
related: transcribe-audio, audio-loudness, sharpen-photo, ai-for-youtube-creators, voice-clone-scams
level: Başlangıç
value: Dinleme ile yayımlamayı ayırır, dört ücretsiz yolu dosya alıp alamadığınıza göre karşılaştırır ve resmi koşulların sesin yeniden kullanımı hakkında dediklerini aktarır.
format: decision-tree
opening: question
date: 2027-03-08
publish_at: 2027-03-08T06:00
verified: 2026-12-05
approved: 2026-12-05 owner standing rule 2026-12-04: web articles publish when QA passes; translation reviewed by a separate AI agent (owner decision 2026-12-05 relayed by coordinating session: no native review)
---

Hangi **ücretsiz metinden sese** seçeneğini kullanmalısınız? Bu tek bir soruya bağlı: sonucu sizden başka biri duyacak mı? Yalnızca metnin size sesli okunmasını istiyorsanız, telefonunuzda ya da bilgisayarınızda zaten bulunan ses genellikle yeterlidir. Bir video, kurs, mağaza ya da podcast için ses dosyası istiyorsanız aracı önce lisansına, sonra sesine göre seçin.

"Kullanımı ücretsiz" ile "yayımlaması ücretsiz" farklı vaatlerdir. Ücretsiz sesli okuyan bir düğme, onun kaydıyla neler yapabileceğinizi yine de sınırlayabilir. Bu rehber seçimi adım adım anlatır, sonra neyi kontrol etmeniz gerektiğini gösterir. Yukarıdaki tarihte resmi sayfaların ne dediğini aktarır. Hukuki tavsiye değildir.

## Buradan başlayın: ses ne için?

Soruları sırayla yanıtlayın ve ilk uyanda durun.

1. **Yalnızca kendi metnimi dinlemek istiyorum**; düzelti, çalışma ya da erişilebilirlik için. Cihazınızın sesli okuma özelliğini veya tarayıcınızın seslerini kullanın. Dosyaya ihtiyacınız yok.
2. **Özel bir proje için dosyaya ihtiyacım var.** Bilgisayarınızda çalışan bir motor ya da bir bulut hizmetinin ücretsiz planı işinizi görebilir. Planlar değişebildiği için koşulları yine de kontrol edin.
3. **Yayımlayacağım, para işin içinde değil.** Paylaşıma izin verilip verilmediğini ve sağlayıcıya atıf yapmanız gerekip gerekmediğini kontrol edin.
4. **İş için ya da para kazandıran içerikte yayımlayacağım.** Ticari kullanıma açıkça izin veren koşullara ihtiyacınız var. O cümleyi bulamıyorsanız var saymayın.
5. **Belirli, gerçek bir kişi gibi ses çıkarsın istiyorum.** Durun. Bu o kişinin iznini gerektirir ve taklit sesler dolandırıcılıkta da kullanılır. Bkz. [yapay zeka ses klonlama dolandırıcılığı nasıl işler](@guide:voice-clone-scams).

## Dört ücretsiz yolun karşılaştırması

| Yol | Dosya alıyor musunuz? | Metin cihazınızdan çıkıyor mu? | Okunacak lisans |
| --- | --- | --- | --- |
| İşletim sistemi sesi | Sisteme bağlı | Sisteme ve sese bağlı | Sistemin lisans sözleşmesi |
| Tarayıcı konuşma özelliği | Web API ile hayır | Sese bağlı | Tarayıcı ve sistem koşulları |
| Bilgisayarınızda Piper | Evet, WAV dosyası | Hayır, kurulup indirildikten sonra | Motor lisansı ve her sesin model kartı |
| Bulut hizmetinin ücretsiz planı | Genellikle | Evet | Hizmetin koşulları ve plan kuralları |

### İşletim sistemi sesleri

Dinlemenin en hızlı yolu bunlardır. İnsanların takıldığı yer yeniden kullanımdır. Apple'ın macOS Tahoe lisansı açık bir örnek. Seslerle ilgili bölümü, sistem seslerine kendi içeriğiniz için "personal, non-commercial use" (kişisel, ticari olmayan kullanım) kapsamında izin veriyor. Başka hiçbir kullanıma izin verilmediğini de söylüyor ve kâr amaçlı, kâr amacı gütmeyen, kamuya açık paylaşım veya ticari bağlamlarda kayıt, yayımlama ve yeniden dağıtımı sayıyor.

Dolayısıyla bir Mac sesinin ürün açıklamanızı okuduğu bir ekran kaydı, bu temelde yayımlanacak bir şey değildir. Diğer sistemlerin kendi sözleşmeleri var. Apple'ın kuralını başka yere taşımak yerine kendi cihazınızınkini okuyun.

### Tarayıcı sesleri

Web sayfaları, SpeechSynthesis arayüzü üzerinden tarayıcıdan konuşmasını isteyebilir. [MDN başvurusu](https://developer.mozilla.org/en-US/docs/Web/API/SpeechSynthesis) konuşma, duraklatma, sürdürme, iptal etme ve sesleri listelemeyi belgeliyor. Ses dosyası döndüren hiçbir yöntem belgelemiyor. Ses listesi de cihazdan cihaza değişir; aynı sayfa iki ziyaretçiye farklı gelebilir.

### Yerelde çalışan Piper

[Piper](https://github.com/OHF-Voice/piper1-gpl) kendini hızlı, yerel bir sinirsel metinden sese motoru olarak tanımlıyor ve deposu GPL-3.0 lisansı gösteriyor. Ses listesinde Vietnamca dahil birçok dil var. Önemli satır [sesler sayfasında](https://github.com/OHF-Voice/piper1-gpl/blob/main/docs/VOICES.md): her sesin lisans bilgisi içeren bir MODEL_CARD dosyası vardır ve bazı seslerin lisansı kısıtlayıcı olabilir. Motorun açık kaynak olması, belirli bir sesin neye izin verdiğini belirlemez.

Terminalde rahatsanız kurulum komutu `pip install piper-tts`. [Komut satırı rehberi](https://github.com/OHF-Voice/piper1-gpl/blob/main/docs/CLI.md) zamanla değişebilecek şu iki adımı gösteriyor:

```sh
python3 -m piper_tts.download_voices en_US-lessac-medium
python3 -m piper_tts -m en_US-lessac-medium -f test.wav -- 'This is a test.'
```

Burada adı geçen ses yalnızca belgelerdeki örnek. Sonucu herkese açık bir yerde kullanmadan önce model kartını okuyun. Bir [Python sanal ortamı](@guide:python-venv) kurulumu diğer projelerden ayrı tutar.

### Bulut hizmetleri

Çoğu zaman daha doğal duyulurlar ve koşulları en dikkatli okumayı hak eder. İki örnek, yanıtların ne kadar farklı olabileceğini gösteriyor.

ElevenLabs, [yardım makalesinde](https://elevenlabs.io/docs/help-center/legal/can-i-publish-the-content-i-generate-on-the-platform) ücretsiz planın ticari kullanıma izin vermediğini belirtiyor. Ücretsiz plan içeriği yayımlarsanız, başlığa "elevenlabs.io" veya "11.ai" yazarak şirkete atıf yapmalısınız. Ayrıca ücretli abonelik dışında oluşturulan içeriğin, sonradan abone olsanız bile ticari olarak kullanılamayacağını söylüyor. Ücretli planlar ticari lisans içeriyor, ancak beta hizmetleriyle yapılan içerik için değil; diğer koşullar da geçerli olmaya devam ediyor.

Google'ın [Gemini API koşulları](https://aistudio.google.com/docs/terms), Google'ın üretilen içerik üzerinde sahiplik iddia etmeyeceğini söylüyor. Ücretsiz hizmetler için, Google'ın gönderilen içeriği ve yanıtları ürünlerini sunmak ve geliştirmek için kullandığını da belirtiyor ve hassas, gizli ya da kişisel bilgi göndermemenizi istiyor. Sahiplik iddia etmemek, kullanımınızın hukuka uygun olduğunu vaat etmekle aynı şey değildir.

## Kendi aracımız neyi yapar, neyi yapmaz

Bağımsız bir metinden sese dönüştürücümüz yok. En yakın olan, ses özellikleri bulunan bir video oluşturucu olan [Senaryodan Videoya Stüdyo](/tr/apps/script-to-video-studio/):

- Metni tarayıcınıza yerleşik bir sesle önizleyebilirsiniz. Bu önizleme sesi videoya kaydedilmez ve dosya olarak **saklanmaz**.
- Kendi Gemini veya ElevenLabs API anahtarınızla araç yapay zeka sesi üretebilir ve videoya kaydedebilir; bu sesi WAV dosyası olarak indirebilirsiniz.
- Bu durumda metin, tarayıcınızdan o sağlayıcıya, sağlayıcının koşulları ve sizin planınız altında gider.
- Bunun yerine kendi ses kaydınızı da yükleyebilirsiniz.

Araç size ses üzerinde ek bir hak vermez. Buna yine sağlayıcının koşulları karar verir. API anahtarını [API anahtarları güvenle nasıl saklanır](@guide:api-key-safety) yazısında anlatıldığı gibi parola muamelesiyle koruyun.

## Beş soruda lisans kontrolü

Yayımlamadan önce her biri için sağlayıcının kendi sayfalarında yazılı bir yanıt bulun.

- **Ticari kullanım:** gerçekten kullandığınız planda izinli mi?
- **Atıf:** sağlayıcıya atıf yapmanız gerekiyor mu, tam olarak nerede?
- **Zamanlama:** sonradan yükseltme, önceden yaptığınız sesi kapsıyor mu?
- **Sesin kaynağı:** hazır bir ses mi, topluluk sesi mi, klonlanmış mı; kendi koşulları var mı?
- **Metniniz:** onu sesli okutma hakkınız var mı? Ses lisansı başkasının makalesi ya da kitabı üzerinde size hak vermez.

Sonra küçük bir kayıt tutun. Bu bloğu sesin yanındaki bir metin dosyasına kopyalayın:

```text
Ses dosyası:
Araç ve plan:
Ses adı:
Koşullar sayfası (URL):
Okuduğum tarih:
Ticari kullanım izinli mi? (cümleyi alıntıla)
Atıf gerekli mi? (tam ifade)
Metni kim yazdı:
```

Koşullar sonradan değişirse, en azından neye ve ne zaman dayandığınızı bilirsiniz. Bir nokta belirsizse ve işin ucunda para varsa, sağlayıcıya yazılı olarak sorun ya da yetkin bir uzmana danışın. Bu sitenin telif bildirimlerini nasıl ele aldığı için [telif hakkı ve içerik kaldırma](@page:dmca) sayfasına bakın.

## Sesin doğru duyulmasını sağlayın

Her şeyi dönüştürmeden önce zor bir paragrafı deneyin. İçine bir isim, bir sayı, bir tarih, bir kısaltma ve yabancı bir kelime koyun. Dikkatle dinlenecek yerler bunlardır.

Bir şey yanlış okunduğunda ayarlarla boğuşmak yerine girdi metnini değiştirin. Kısaltma yerine "örneğin" yazın. Bir sembolü sözle yazın. Uzun cümleyi ikiye bölün. Duraklama istediğiniz yere nokta koyun. Yazım hileleriniz altyazılara ya da sayfaya sızmasın diye orijinal metni ayrı saklayın.

Dosyanın tamamını baştan sona bir kez dinleyin. Yalnızca açılışı kontrol ederseniz atlanan bir satır ya da yanlış söylenen bir marka kolayca gözden kaçar. Ses düzeyi diğer kliplerinizden çok daha kısık ya da yüksekse, [ses yüksekliği normalleştirme rehberini](@guide:audio-loudness) izleyin.

## Önemli olduğunda dinleyicilere söyleyin

Sentetik bir ses insan sesi sanılabilir. Dinleyiciler yanılabilecekse anlatımın bilgisayarla üretildiğini söyleyin. Platformların kendi açıklama kuralları olabilir; yüklediğiniz yerde güncel olanları okuyun. İçerik üreticileri ilgili alışkanlıkları [YouTube üreticileri için yapay zeka](@guide:ai-for-youtube-creators) yazısında bulabilir. Ters yön, yani sesten yazıya, [bir kaydı ücretsiz yazıya dökme](@guide:transcribe-audio) yazısında anlatılıyor.

## Derine inin

**Üç katmanın her biri koşul taşıyabilir.** Modeli çalıştıran yazılım, ses modelinin kendisi ve onu barındıran hizmet ayrı şeylerdir. Piper'da bunu doğrudan görebilirsiniz: depoda bir lisans, her ses için ayrı bilgi.

**Yerel olmak otomatik olarak kısıtsız demek değildir.** Kendi makinenizde çalıştırmak metni gizli tutar; bu, sözleşmeler ya da kişisel mektuplar için önemlidir. Bir sese bağlı lisansı değiştirmez. Daha geniş alışkanlıklar için [yapay zeka gizlilik kontrol listesine](@guide:ai-privacy-checklist) bakın.

**Hoparlör çıkışını kaydetmek hiçbir şeyi değiştirmez.** Koşullar bir sesin kullanımını sınırlıyorsa, onu ekran kaydediciyle yakalamak sınırı ortadan kaldırmaz.

**Kanıtı arşivleyin.** Koşullar sayfasının okuduğunuz halinin bir kopyasını saklayın. Bağlantı tek başına yalnızca güncel sürümü gösterir.

## Sık sorulan sorular

### Ücretsiz metinden sese çıktısını para kazanan bir videoda kullanabilir miyim?

Yalnızca o sesin ve planın koşulları ticari kullanıma izin veriyorsa. ElevenLabs ücretsiz planının izin vermediğini söylüyor. Apple'ın macOS lisansı sistem seslerini kişisel, ticari olmayan kullanımla sınırlıyor. Kendi aracınızı kontrol edin.

### Yazıyı ücretsiz olarak ses dosyasına nasıl çeviririm?

Piper kendi bilgisayarınızda WAV dosyaları yazar. Bazı bulut hizmetleri ücretsiz planda ses indirmenize izin verir. MDN'in belgelediği tarayıcı konuşma arayüzü konuşmayı çalar ama dosya vermez.

### Atıf yapmak ticari kullanıma izin verir mi?

Tek başına hayır. Atıf ve ticari izin ayrı koşullardır. ElevenLabs makalesine göre ücretsiz plan içeriği atıf gerektirir ve yine de ticari olarak kullanılamaz.

### Metnim gizli kalır mı?

Yola bağlı. Yerel bir motor metni dışarı göndermeden çalışabilir. Bulut hizmeti yapıştırdığınızı alır, bu yüzden hassas hiçbir şey koymayın.
