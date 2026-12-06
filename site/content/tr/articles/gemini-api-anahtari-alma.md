---
id: get-api-key
title: Gemini API Anahtarı veya Claude Anahtarı Güvenle Nasıl Alınır
seo_title: Gemini API Anahtarı Nasıl Alınır (ve Claude Anahtarı)
description: Google AI Studio'da Gemini API anahtarı ya da Console'da Claude anahtarı alma: resmi adımlar, faturalama ve veri koşulları, sınırlar, ilk kontroller.
order: 239
category: workflows
tags: API anahtarları|AI güvenliği|Gemini API
tagkeys: api-keys|ai-security
flow: Sağlayıcıyı seçin>Koşulları okuyun>Anahtarı oluşturun>Kısıtlayın>Değişkeni ayarlayın
glance: Nerede=yalnızca resmi konsol|Claude sohbet planı=API'den ayrı faturalanır|İlk kural=anahtarı asla sohbete yapıştırmayın
anchors: Gemini API anahtarı nasıl alınır|Gemini API anahtarı|Claude API anahtarı|API anahtarı oluşturma
sources: Gemini API: using API keys|https://aistudio.google.com/docs/api-key;;Gemini API: billing|https://aistudio.google.com/docs/billing;;Gemini API additional terms|https://aistudio.google.com/docs/terms;;Claude docs: get your API key|https://platform.claude.com/docs/en/get-api-key;;Claude docs: authentication|https://platform.claude.com/docs/en/manage-claude/authentication;;Claude docs: developer API keys|https://platform.claude.com/docs/en/manage-claude/api-keys;;Claude Help: paid plans and the API are billed separately|https://support.claude.com/en/articles/9876003-i-have-a-paid-claude-subscription-pro-max-team-or-enterprise-plans-why-do-i-have-to-pay-separately-to-use-the-claude-api-and-console;;Claude Help: API key best practices|https://support.claude.com/en/articles/9767949-api-key-best-practices-keeping-your-keys-safe-and-secure
related: api-key-safety, what-is-api, ai-on-phone, gemini-beginner-guide, rate-limit-429
level: Başlangıç
value: İki sağlayıcının oluşturma adımları yan yana; anahtarı oluşturmadan önce ve hemen sonra verilecek kararlarla birlikte.
format: mini-project-walkthrough
opening: direct-answer
date: 2027-03-10
publish_at: 2027-03-10T06:00
verified: 2026-12-05
approved: 2026-12-05 owner standing rule 2026-12-04: web articles publish when QA passes; translation reviewed by a separate AI agent (owner decision 2026-12-05 relayed by coordinating session: no native review)
---

Gemini API anahtarı şöyle alınır: **Google AI Studio'da oturum açın, [API anahtarları sayfasını](https://aistudio.google.com/apikey) açın, bir anahtar oluşturun, kısıtlayın ve kodunuzun dışında saklayın**. Claude için Claude Console'da oturum açın, API anahtarları sayfasını açın, Create key seçeneğini seçin, süresini ve kapsamını belirleyin ve hemen kopyalayın, çünkü yalnızca bir kez gösterilir. Aşağıdaki bölümler, anahtar sonradan sürpriz yapmasın diye yol boyunca neye karar vermeniz gerektiğini anlatır.

Düğme adları ve ekranlar değişir. Bu sayfa ile sağlayıcının sayfası çelişirse sağlayıcıyı esas alın.

## Anahtara gerçekten ihtiyacınız var mı?

Anahtar, bir programın modeli çağırmasını sağlar. Kendi betiğinizi çalıştırmak ya da anahtar isteyen bir aracı bağlamak için gerekir. Bir uygulamada veya web sitesinde sohbet etmek için gerekmez. Konu size yeniyse önce [API'nin ne olduğunu](@guide:what-is-api) okuyun. Gemini'yi yalnızca sohbette denemek istiyorsanız [Gemini yeni başlayanlar rehberi](@guide:gemini-beginner-guide) daha kolay bir başlangıçtır.

| Soru | Gemini API | Claude API |
| --- | --- | --- |
| Anahtarlar nerede oluşturulur | Google AI Studio | Claude Console |
| Araçların okuduğu değişken | `GEMINI_API_KEY` veya `GOOGLE_API_KEY` | `ANTHROPIC_API_KEY` |
| Faturalama | Ücretsiz katman var; ücretli katman faturalama gerektirir | Claude sohbet planlarından ayrı |
| Anahtarı sınırlama | Gemini API ile ve kaynağa göre kısıtlama | Son kullanma süresi ve çalışma alanı kapsamı |

## Tıklamadan önce şunları kontrol edin

- **Yaş ve koşullar.** Google'ın [Gemini API koşulları](https://aistudio.google.com/docs/terms), kullanıcıların 18 yaşında veya daha büyük olmasını şart koşar. Hangi sağlayıcıyı seçerseniz seçin, güncel koşullarını okuyun.
- **İstemlerinize ne olur.** Google, ücretsiz Gemini hizmetlerinde istemleri ve yanıtları ürünlerini geliştirmek için kullandığını, insan inceleyicilerin bunları okuyabileceğini ve hassas, gizli ya da kişisel bilgi göndermemeniz gerektiğini belirtir. Ücretli hizmetler farklı işlenir ve koşulların AEA, İsviçre ve Birleşik Krallık'taki kullanıcılar için ayrı kuralları vardır. Koşullar ayrıca, bir uygulamayı veya API istemcisini oradaki kullanıcılara sunuyorsanız yalnızca ücretli hizmetlerin kullanılabileceğini söyler.
- **Kim ödüyor.** [Claude yardım merkezi](https://support.claude.com/en/articles/9876003-i-have-a-paid-claude-subscription-pro-max-team-or-enterprise-plans-why-do-i-have-to-pay-separately-to-use-the-claude-api-and-console), API kullanımının ücretli sohbet planlarından ayrı faturalandığını söyler. Bazı planlar API kredisi içerebilir; kendi planınızda ne yazdığını kontrol edin.
- **Kimin hesabı.** İş veya okul hesabı anahtar oluşturmayı engelleyebilir ya da onay isteyebilir. İş verisi için kişisel anahtar kullanmak yerine önce sorun.

## Gemini API anahtarı alın

1. Adresi yazarak veya yer imiyle Google AI Studio'ya gidin ve oturum açın.
2. API anahtarları sayfasını açın. [Resmi anahtar rehberine](https://aistudio.google.com/docs/api-key) göre anahtarlar burada oluşturulur. Zaten bir Google Cloud projeniz varsa önce onu AI Studio'ya içe aktarmanız gerekebilir.
3. Bir anahtar oluşturun ve projeyi seçin veya onaylayın. Ekran izin veriyorsa ne işe yaradığını anlatan bir ad verin.
4. Anahtarı bir parola yöneticisine veya gizli bilgi yöneticisine kopyalayın. Not uygulamasında, e-posta taslağında veya kendinizle yaptığınız bir sohbette bırakmayın.
5. Kısıtlamalarını kontrol edin.

Google'ın rehberi, AI Studio'da oluşturulan yeni anahtarların "auth key" olduğunu, bir hizmet hesabına bağlı olduğunu ve varsayılan olarak Gemini API ile sınırlandığını söyler. Ayrıca kısıtlanmamış eski tarz anahtarların reddedildiğini belirtir. Eski bir anahtarı yeniden kullanıyor ve çağrılarınız başarısız oluyorsa her şeyden önce buna bakın. Kısıtlanmamış bir anahtar için rehber, onu yalnızca Gemini API ile sınırlamayı gösterir. Google Cloud kimlik bilgileri sayfasından, anahtarı hangi IP adreslerinin veya uygulamaların kullanabileceğini de sınırlayabilirsiniz.

Maliyete gelince, [faturalama sayfası](https://aistudio.google.com/docs/billing) yeni hesapların belirli modeller ve sınırlarla ücretsiz katmanda başladığını söyler. Ücretli katmana geçmek bir faturalama hesabı bağlamak demektir; kontrol edildiği sırada sayfada en az 5 ABD doları veya eşdeğeri bir ön ödeme anlatılıyordu. Sayfa harcama tavanlarını da açıklar ve faturalama verisi gecikmeli geldiği için ücretlerin proje tavanını aşabileceğini belirtir. Tavan, duvar değil, gecikmeli bir frendir.

## Claude API anahtarı alın

1. [Claude Console](https://platform.claude.com/)'da oturum açın veya orada hesap oluşturun.
2. API anahtarları sayfasını açın.
3. **Create key** seçeneğini seçin. [Resmi adımlar](https://platform.claude.com/docs/en/get-api-key), iletişim kutusunun önce başka bağlanma yolları sunabileceğini belirtir.
4. Anahtara ad verin, ardından ne kadar süre geçerli olacağını, kimin adına işlem yapacağını ve hangi çalışma alanını kapsayacağını seçin.
5. Hemen kopyalayın. Console tam anahtarı yalnızca bir kez gösterir. Kaybederseniz yenisini oluşturun.

[Anahtar başvuru sayfasına](https://platform.claude.com/docs/en/manage-claude/api-keys) göre son kullanma süresi oluşturulduktan sonra değiştirilemez. Hafta sonu denemesi için kısa bir süre seçin. Gözetimsiz çalışacak bir şey için, süresiz seçeneğini seçmeden önce anahtarı kimin yenileyeceğine karar verin. Aynı başvuru sayfası, yalnızca sizin çalıştırdığınız bir araç için kişisel anahtar, paylaşılan veya gözetimsiz işler için hizmet hesabı anahtarı önerir.

Create key düğmesi yoksa ya da gri görünüyorsa rolünüz buna izin vermiyor veya bir kuruluş yöneticisi anahtar oluşturmayı kapatmış olabilir. Onlara sorun. Bir iş arkadaşınızın anahtarını ödünç almayın.

Uzun ömürlü bir anahtara hiç ihtiyacınız olmayabilir de. [Anthropic'in kimlik doğrulama sayfası](https://platform.claude.com/docs/en/manage-claude/authentication), kendi bilgisayarınızda anahtar oluşturmak yerine komut satırı aracıyla oturum açabileceğinizi söyler. Ayarlanmış bir `ANTHROPIC_API_KEY` değerinin bu oturum açmaya göre öncelikli olduğunu unutmayın.

## Anahtarı programınıza verin

İki sağlayıcı da ortam değişkenlerini belgeler. bash veya zsh'de şu, değeri ekranda göstermeden ve komut geçmişine yazmadan okur:

```bash
read -rs GEMINI_API_KEY
export GEMINI_API_KEY
```

İlk satırdan sonra anahtarı yapıştırıp Enter'a basın. Claude için iki satırda da `ANTHROPIC_API_KEY` kullanın. Değişken yalnızca o terminal oturumu boyunca yaşar; deneme yaparken bu iyi bir şeydir. Windows'ta ortam değişkenleri ayarlarından tanımlayın ve yeni bir terminal açın.

Gemini tarafında bir tuzak: Google, hem `GOOGLE_API_KEY` hem de `GEMINI_API_KEY` ayarlıysa `GOOGLE_API_KEY`'in kazandığını söyler. Orada kalmış eski bir değer, yeni anahtarı bozuk gibi gösterebilir.

Değişkenin var olduğunu yazdırmadan doğrulamak için şunu çalıştırın:

```bash
test -n "$GEMINI_API_KEY" && echo "set" || echo "missing"
```

Bu yalnızca değişkenin boş olmadığını kanıtlar. Anahtarın geçerli olduğunu kanıtlamaz. Bunun için sağlayıcının kendi hızlı başlangıcını, örneğin [Claude ile başlangıç](https://platform.claude.com/docs/en/get-started) sayfasını, çok küçük bir istekle izleyin. Sisteminiz temiz kalsın diye her kütüphaneyi bir [Python sanal ortamının](@guide:python-venv) içine kurun.

Anahtarı bir oturumdan uzun süre saklamak, `.env` dosyası kullanmak, Git'in dışında tutmak ve sızıntıyı yönetmek ayrı konulardır. Bunlar [API anahtarları güvenle nasıl saklanır](@guide:api-key-safety) yazısında adım adım ele alınıyor. İlk commit'inizden önce okuyun.

## İlk çağrı başarısız olduğunda

| Gördüğünüz | Bakılacak yer |
| --- | --- |
| Kimlik doğrulama hatası | Değişken boş, adı yanlış, fazladan boşluk, süresi dolmuş veya devre dışı anahtar |
| İzin hatası | Rol, çalışma alanı veya anahtar kısıtlamaları |
| Çalışma alanı başlığını anan hata | Kapsamı tüm kuruluş olan bir Claude anahtarı |
| Çok fazla istek | Katmanınızın hız sınırı veya kotası |
| Faturalama veya kredi mesajı | O proje veya hesabın faturalama ayarı |

"Too many requests" (çok fazla istek) yanıtları tekrarlanıyorsa [429 hız sınırı ve backoff](@guide:rate-limit-429) yazısına bakın. Yardım isterken hata türünü ve istek kimliğini gönderin, anahtarı asla.

## Derine inin

**Her kullanım için bir anahtar.** Test ve gerçek işler için ayrı anahtarlar, birini kapatırken diğerini bozmamanızı sağlar. Anthropic'in [en iyi uygulamalar yazısı](https://support.claude.com/en/articles/9767949-api-key-best-practices-keeping-your-keys-safe-and-secure) bunu, kullanım ve günlük sayfalarını izlemekle birlikte önerir.

**Üçüncü taraf araçlar.** Anahtarı başkasının web sitesine veya uygulamasına yapıştırmak, ona hesabınızdan harcama yapma imkânı verir. Anthropic bunu yalnızca geliştiriciye güveniyorsanız yapmanızı öğütler. Yabancıların ücretsiz veya ucuz anahtar teklifleri uzaklaşmak için bir nedendir.

**Anahtarı asla bir uygulamayla birlikte dağıtmayın.** Google'ın rehberi, anahtarları web veya mobil uygulamalara sabit olarak gömmemeyi söyler. Uygulama ile sağlayıcı arasına kendi sunucunuzu koyun.

**Döngüye sokmadan önce tahmin edin.** Yeniden deneyen veya zamanlanmış çalışan bir betik, tek bir testten çok daha fazlasını kullanabilir. [Tokenların nasıl sayıldığını](@guide:tokens) ve [ajan maliyetlerinin neden büyüdüğünü](@guide:agent-cost) öğrenin. Bir şeyi gözetimsiz bırakmadan önce hesabınızın sunduğu harcama sınırını ayarlayın.

**Kullanmadığınızı kaldırın.** Claude Console, bir anahtarı devre dışı bırakmanıza (geri alınabilir) veya silmenize (kalıcıdır) izin verir. Google, hâlâ kullanımda olan eski anahtarı devre dışı bırakmadan önce yenisini oluşturup dağıtmanızı öğütler. Bir anahtar sızdıysa hızı kesintisizlikten daha önemli sayın.

## Sık sorulan sorular

### Gemini API anahtarı ücretsiz mi?

Google, sınırlı modeller ve hız sınırlarıyla bir ücretsiz katman anlatır. Sınırlar ve uygunluk değişebilir; güvenmeden önce hesabınız için faturalama sayfasını okuyun.

### Ücretli Claude sohbet planı API anahtarı içerir mi?

API, ücretli sohbet planlarından ayrı faturalanır. Anahtarları Claude Console'da oluşturursunuz. Planınızın API kredisi içerip içermediğini kontrol edin.

### Claude anahtarını kopyalamadan pencereyi kapattım. Yeniden görebilir miyim?

Hayır. Tam anahtar bir kez gösterilir. Kullanılmayanı silip yenisini oluşturun.

### Aynı anahtarı iki bilgisayarda kullanabilir miyim?

Teknik olarak çalışır, ama ayrı anahtarları izlemek ve kapatmak daha kolaydır. Her kişiye kendi anahtarını verin.

### Kodumda hata ayıklamak için anahtarımı bir sohbet botuna yapıştırmalı mıyım?

Hayır. Yerine bir yer tutucu koyun. Zaten yapıştırdıysanız yeni bir anahtar oluşturup eskisini emekliye ayırın.
