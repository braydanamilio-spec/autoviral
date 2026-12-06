---
id: privacy
title: Gizlilik Politikası
short: Gizlilik
description: AI Step Guide kişisel verileri nasıl işler: topladığımız az miktardaki veri, amaçları, alıcıları, saklama süreleri ve haklarınız.
effective: 2026-12-02
updated: 2026-12-02
---

Bu Gizlilik Politikası, {{operator}} ("biz", "bizim") tarafından işletilen AI Step Guide'ı ("Site") ziyaret ettiğinizde kişisel verilerinizin nasıl işlendiğini açıklar. Site, aynı zamanda YouTube ve Facebook kanallarımız için bir merkez görevi gören, statik ve eğitim amaçlı bir web sitesidir. Siteyi mümkün olan en az kişisel veri toplayacak şekilde tasarladık; bu politika bunun pratikte ne anlama geldiğini sade bir dille anlatır.

Kısaca: kullanıcı hesabı, yorum, reklam veya reklam takibi işletmiyoruz, takip çerezleri kullanmıyoruz ve kişisel bilgilerinizi satmıyoruz ya da paylaşmıyoruz. İşlediğimiz tek veriler; Site'nin size ulaştırılması için gereken teknik veriler, kendi tarayıcınızda saklanan küçük bir dil tercihi ve bize göndermeyi seçtiğiniz mesajlardır. Ziyaretleri yalnızca gizlilik dostu Cloudflare Web Analytics ile ölçüyoruz (çerez yok, siteler arası takip yok).

## 1. Biz kimiz

Site, {{country}} merkezli {{operator}} tarafından işletilir. AB Genel Veri Koruma Tüzüğü ("GDPR"), Birleşik Krallık GDPR'ı ve benzeri yasalar bakımından, aşağıda açıklanan sınırlı kişisel veriler için "veri sorumlusu" {{operator}}'dır (Brezilya LGPD'sinde "controlador", Kaliforniya CCPA/CPRA'sında "business"). Türkiye'de uygulanabildiği ölçüde, 6698 sayılı Kişisel Verilerin Korunması Kanunu ("KVKK") bakımından da veri sorumlusu {{operator}}'dır.

Bu politikayla ilgili her konuda bize şu yoldan ulaşabilirsiniz: {{contact}}.

## 2. Topladığımız veriler

Bu listeyi bilerek kısa tuttuk. Yalnızca aşağıdaki veri kategorilerini işliyoruz.

### 2.1 Sunucu ve CDN kayıtları

Bir sayfayı yüklediğinizde tarayıcınız barındırma sağlayıcımıza bir istek gönderir. Hemen her web sitesinde olduğu gibi, barındırma altyapısı bu isteğe ilişkin teknik bilgileri otomatik olarak kaydeder. Bunlar genellikle şunlardır:

- IP adresiniz;
- tarayıcı ve cihaz türünüz ("user agent");
- istenen sayfanın veya dosyanın adresi (URL);
- isteğin tarihi ve saati ile yanıt durumu.

Site, Google'ın bir hizmeti olan Firebase Hosting üzerinde barındırılır. Bu kayıtlar, Site'nin size ulaştırılabilmesi, güvenli tutulabilmesi ve kötüye kullanıma karşı korunabilmesi için barındırma sağlayıcısı tarafından oluşturulur ve işlenir. Bu kayıtlardan ziyaretçi profili çıkarmıyoruz.

### 2.2 Yazışmalar

Bizimle örneğin e-posta ya da iletişim formu aracılığıyla iletişime geçerseniz, mesajınızın içeriğini ve paylaşmayı seçtiğiniz bilgileri alırız. [İletişim](@page:contact) ve [Bizimle çalışın](@page:partnerships) sayfalarındaki iletişim formu; adınızı, e-posta adresinizi, konunuzu, mesaj başlığını, mesajınızı ve sayfanın arayüz dilini toplar. Bu bilgileri yalnızca size yanıt vermek için kullanırız: pazarlama veya bülten için, profil çıkarmak için kullanmayız; satmaz ve paylaşmayız. Formu botlara ve kötüye kullanıma karşı korumak için IP adresiniz, Cloudflare Turnstile (bot koruması, reklam çerezi yok) ve hız sınırlaması uygulayan bir Cloudflare Worker tarafından teknik olarak işlenir (bizim tarafımızdan saklanmaz). Mesajınız, Cloudflare Email Routing aracılığıyla site işletmecisinin posta kutusuna (Google mail) e-posta olarak iletilir. Kendi sunucularımızda bir veritabanı veya mesaj kopyası tutmuyoruz. Cloudflare ve Google, veri işleyen veya alıcı olarak hareket eder (bkz. 7. bölüm).

### 2.3 Yalnızca site sahibine açık yönetim alanı

İşletmecinin kullandığı, yalnızca site sahibine açık bir alan vardır. Google ile oturum açmayı kullanır ve yalnızca işletmeci için vardır. Ziyaretçilere yönelik değildir, sizin oturum açabileceğiniz bir şey yoktur ve ziyaretçiler için hesap oluşturmuyoruz.

### 2.4 Tarayıcınızda olanlar (dil tercihi)

Bazı işlemler yalnızca tarayıcınızın içinde gerçekleşir ve bize ya da herhangi bir sunucuya asla gönderilmez:

- **Dil seçimi:** dil değiştiriciden elle bir dil seçerseniz, Site tarayıcınızın localStorage alanında `lang` anahtarı altında tek bir işlevsel öğe saklar (değeri en, vi, pt, de, fr, es, id, hi, ja, ko, ru, tr, it, ar veya th olur); böylece seçiminiz sonraki ziyaretlerde hatırlanır. Dil önerisi bandını kapatırsanız, bandın tekrar görünmemesi için `langbar` anahtarı 1 değeriyle saklanır. Bu öğeler çerez değildir, izleme amacıyla kullanılmaz, tarayıcınızdan asla çıkmaz ve tarayıcı ayarlarınızdan istediğiniz zaman silebilirsiniz. Siz seçim yapmadıkça hiçbir şey saklanmaz.
- **Dil önerisi:** İngilizce ana sayfaya ve rehber sayfalarına ilk ziyaretinizde Site, eşleşen dili önermek veya açmak için tarayıcınızın dil ayarını (navigator.languages) ve saat diliminizi tarayıcınızın içinde yerel olarak okur. Bu bilgi hiçbir sunucuya gönderilmez ve IP tabanlı konum hizmeti kullanılmaz.
- **Arama ve token tahmin aracı:** arama sayfası ve token tahmin aracı tarayıcınızda çalışır. Bunlara yazdıklarınız cihazınızda işlenir ve bize gönderilmez.
- **Ücretsiz araçlar ve video oluşturucu:** bu sitedeki ücretsiz araçlar, video oluşturucu dahil, tamamen tarayıcınızda çalışır. Oluşturduğunuz metinler, ayarlar ve videolar sunucularımıza yüklenmez. İleride isteğe bağlı bir yapay zeka senaryo yardımcısını etkinleştirirsek, yazdığınız konu bir taslak oluşturmak üzere sunucumuza ve üçüncü taraf bir yapay zeka sağlayıcısına gönderilir; bu durumda önce bu politikayı güncelleriz.

Bu veriler cihazınızda kaldığı için bunları almayız ve bunlara erişemeyiz.

### 2.5 Başka hiçbir şey

Ziyaretçilerden başka hiçbir kişisel veri toplamıyoruz. Özellikle 3. bölüme bakın.

## 3. Toplamadığımız veriler

Hiçbir tereddüt kalmaması için, bu politikanın tarihi itibarıyla Site:

- ziyaretçiler için **kullanıcı hesabı**, kayıt veya oturum açma imkânı **sunmaz**;
- **yorum**, forum veya kullanıcı tarafından oluşturulan içerik **içermez**;
- 2.2 bölümünde açıklanan iletişim formu dışında kişisel veri toplayan **hiçbir form içermez**;
- **reklam** içermez; reklam çerezi veya reklam kimliği kullanmaz;
- yalnızca gizlilik dostu Cloudflare Web Analytics kullanır (çerez yok, siteler arası takip yok); başka takip çerezi veya piksel kullanmaz;
- **parmak izi (fingerprinting)** veya siteler arası izleme **kullanmaz**;
- **IP tabanlı konum hizmetleri kullanmaz**;
- hassas kişisel verileri (sağlık, biyometrik veya finansal veriler gibi) ya da çocuklara ait verileri **bilerek toplamaz**.

İleride analiz, reklam, yorum ya da kişisel veri işleyen başka bir özellik eklersek, özellik yayına girmeden önce bu politikayı güncelleriz. Ücretsiz bir analiz aracı eklersek aracın adını belirtir, neyi topladığını açıklar ve hukuken gerektiğinde önce açık rızanızı isteriz.

## 4. İşlemenin hukuki dayanakları

GDPR, Birleşik Krallık GDPR'ı veya benzeri yasaların uygulandığı durumlarda, kişisel verilerin her kullanımı için bir hukuki dayanağımız olmalıdır. Bizim dayanaklarımız şunlardır:

- **Meşru menfaat** (GDPR m. 6(1)(f)): sunucu kayıtları, güvenlik ve kötüye kullanımın önlenmesi ile Site'nin erişilebilir ve çalışır durumda tutulması için. Bu menfaatleri haklarınızla dengeler ve veriyi asgari düzeyde tutarız.
- **Rıza**: dayandığımız durumlarda, örneğin ileride ekleyebileceğimiz isteğe bağlı analiz veya çerezler için. Rızanızı istediğiniz zaman geri çekebilirsiniz; geri çekme, öncesinde yapılan işlemeyi etkilemez.
- **Hukuki yükümlülük**: yasaya, bir mahkeme kararına veya bir makamın geçerli talebine uymak için bilgi saklamamız ya da ifşa etmemiz gerektiğinde.
- **Talebiniz üzerine adım atma / meşru menfaat**: bize yazdığınızda mesajınızı okumamız ve yanıtlamamız gerektiğinde.

Tarayıcınızda saklanan dil tercihi işlevseldir ve yalnızca siz bir dil seçtiğinizde, kendi talebiniz üzerine kaydedilir. Brezilya LGPD'si kapsamında eşdeğer dayanaklara (meşru menfaat, rıza ve hukuki yükümlülüğe uyum) dayanırız. Vietnam hukuku kapsamında, uygulandığı ölçüde, 13/2023/ND-CP sayılı Kararname ve Kişisel Verilerin Korunması Kanunu'nun izin verdiği rıza veya diğer dayanaklara göre veri işleriz.

Türkiye'de uygulanabildiği ölçüde, KVKK madde 5 ve madde 6 kapsamındaki işleme şartlarına dayanırız: kanunlarda açıkça öngörülmesi, veri sorumlusunun hukuki yükümlülüğünü yerine getirebilmesi için zorunlu olması, ilgili kişinin temel hak ve özgürlüklerine zarar vermemek kaydıyla veri sorumlusunun meşru menfaati için zorunlu olması ve gerektiğinde açık rıza. Sunucu kayıtları ve iletişim formu bakımından esas dayanak meşru menfaat ile mesajınıza yanıt verme gereğidir.

## 5. Verileri neden kullanıyoruz

Yukarıda açıklanan sınırlı verileri yalnızca şu amaçlarla kullanırız:

1. Site'yi tarayıcınıza ulaştırmak ve güvenilir ile güvenli tutmak;
2. dil seçiminizi hatırlamak ve ilgili bir dil sunmak;
3. kötüye kullanımı, saldırıları ve teknik sorunları tespit etmek, önlemek ve incelemek;
4. bize gönderdiğiniz mesajları okumak ve yanıtlamak;
5. yasanın gerektirdiği kayıtları tutmak;
6. haklarımızı korumak, hukuki taleplere karşı savunma yapmak ve [Kullanım Koşulları](@page:terms)'mızı uygulamak.

Verilerinizi reklam, profilleme veya otomatik karar verme için kullanmıyoruz ve satmıyoruz.

## 6. Çerezler ve benzeri teknolojiler

Site şu anda kendi çerezlerini ayarlamaz ve hiçbir izleme teknolojisi kullanmaz. Yalnızca dil tercihiniz için 2.4 bölümünde açıklanan tarayıcı localStorage öğelerini kullanır. Üçüncü taraf sitelere verdiğiniz bağlantıları izlediğinizde olanlar da dahil tüm ayrıntılar [Çerez Politikası](@page:cookies)'mızdadır. İletişim formunun bulunduğu sayfalarda bot koruması için Cloudflare Turnstile yüklenir; reklam veya izleme çerezi ayarlamaz (bkz. [Çerez Politikası](@page:cookies)).

## 7. Verileri kimler alır (veri işleyenler ve alıcılar)

Kişisel verileri satmıyor ya da kiralamıyoruz. Veriler şu taraflarca işlenebilir:

- **Google (Firebase Hosting ve ilgili altyapı):** Site'yi barındırır ve hizmet sağlayıcımız olarak sunucu ile CDN kayıtlarını işler. Yalnızca site sahibine açık yönetim alanı için kullanılan Google ile oturum açma da Google tarafından sağlanır. Google, verileri kendi koşulları ve gizlilik politikası çerçevesinde işler.
- **Cloudflare:** Turnstile'ı (iletişim formunda bot koruması), formu işleyen ve hız sınırlaması uygulayan bir Worker'ı ve mesajınızı ileten Email Routing hizmetini sağlar. Cloudflare, IP adresinizi ve mesajınızın içeriğini veri işleyenimiz olarak adımıza işler.
- **Google (mail):** mesajınızı e-posta hizmet sağlayıcımız ve alıcı olarak site işletmecisinin posta kutusunda alır.
- **YouTube (Google) ve Meta (Facebook):** Site, kanallarımıza bağlantı verir. Bir bağlantıya tıklayıp Site'den ayrıldığınızda, YouTube veya Meta verilerinizi kendi politikaları çerçevesinde alır ve çerez ayarlayabilir (bkz. 11. bölüm). Şu anda bu platformların oynatıcılarını veya eklentilerini Site'ye gömmüyoruz.
- **Bağlantı verilen diğer web siteleri:** makaleler ve kaynaklar, yapay zeka aracı sağlayıcıları gibi harici sitelere bağlantı verebilir. Site'den ayrıldıktan sonra o sitenin kendi gizlilik uygulamaları geçerlidir.
- **Profesyonel danışmanlar ve yetkili makamlar:** yasaya uymak, haklarımızı korumak veya hukuka uygun bir talebi yanıtlamak için gerektiğinde.
- **Halef işletmeciler:** Site başka bir işletmeciye devredilirse, veriler bu politikaya tabi olarak devredilir.

## 8. Yurt dışına aktarımlar

Barındırma sağlayıcımız küresel bir altyapı işletir; bu nedenle ziyaretinize ilişkin kayıtlar, Amerika Birleşik Devletleri dahil, bulunduğunuz ülke dışındaki ülkelerde işlenebilir. GDPR, Birleşik Krallık GDPR'ı veya benzeri yasaların uygulandığı durumlarda bu aktarımlar, sağlayıcının oluşturduğu güvencelere dayanır; örneğin yeterlilik kararı, Avrupa Komisyonu'nun Standart Sözleşme Hükümleri (ve gerektiğinde Birleşik Krallık eki veya IDTA) ya da hukuka uygun diğer aktarım mekanizmaları. Bu güvenceler hakkında bilgiyi yukarıdaki iletişim yoluyla bizden isteyebilirsiniz. İletişim formu da küresel olarak faaliyet gösteren Cloudflare ve Google mail'e dayanır; bu nedenle form aracılığıyla gönderdikleriniz Amerika Birleşik Devletleri'nde veya başka ülkelerde işlenebilir. GDPR, Birleşik Krallık GDPR'ı veya benzeri yasaların uygulandığı durumlarda, bu sağlayıcılar için de yukarıda açıklanan türde güvencelere dayanılır.

Türkiye'de uygulanabildiği ölçüde, kişisel verilerin yurt dışına aktarımı KVKK madde 9 hükümlerine tabidir. Bu kapsamda aktarım; açık rıza, yeterlilik kararı veya KVKK'da öngörülen uygun güvencelerden (standart sözleşme gibi) birine dayanılarak yapılır. Aktarım güvenceleri hakkında bilgi için bize {{contact}} üzerinden yazabilirsiniz.

## 9. Verileri ne kadar süre saklıyoruz

- **Sunucu kayıtları:** barındırma sağlayıcısı tarafından kendi politikalarında belirtilen süre boyunca saklanır. Bu süreyi biz kontrol edemez veya uzatamayız.
- **Dil tercihi:** siz silene kadar tarayıcınızda kalır; bunu sizin yerinize göremeyiz veya kaldıramayız.
- **Yazışmalar:** yalnızca talebinizi ve olası devam yazışmalarını yürütmek için gerektiği kadar saklanır, ardından silinir. İletişim formundan gelen mesajlar bir veritabanında saklanmaz ve sunucularımızda kopyalanmaz; yalnızca işletmecinin posta kutusunda bulunurlar. Mesajınızın silinmesini istediğiniz zaman {{contact}} adresine yazarak talep edebilirsiniz. Yasanın gerektirdiği durumlarda veya hukuki taleplere karşı savunma için gerektiğinde daha uzun saklayabiliriz.
- **İletişim formu teknik verileri:** IP adresiniz yalnızca doğrulamayı yürütmek için Cloudflare (Turnstile ve hız sınırlayan Worker) tarafından işlenir ve bizim tarafımızdan saklanmaz; Cloudflare'in kendi saklama kuralları geçerlidir.
- **Diğer her şey:** başka hiçbir ziyaretçi kişisel verisi saklamıyoruz.

## 10. Güvenlik

Barındırma sağlayıcısının güvenlik önlemlerine (şifreli HTTPS aktarımı dahil) güveniyor ve Site'yi basit tutuyoruz: statiktir, ziyaretçi verisi içeren bir veritabanı ve ziyaretçi hesabı yoktur; bu da riski azaltır. Yönetim alanı, Google ile oturum açma yoluyla yalnızca işletmeciyle sınırlıdır. Hiçbir sistem mükemmel ölçüde güvenli değildir ve mutlak güvenliği garanti edemeyiz. Bir kişisel veri ihlali sizi etkilerse ve yasa gerektiriyorsa, sizi ve ilgili makamı gereken şekilde bilgilendiririz.

## 11. Üçüncü taraf bağlantıları ve platformlar

Site; YouTube, Facebook ve diğer harici web sitelerine bağlantılar içerir. Bu sitelerin içeriğini, çerezlerini ve veri uygulamalarını kontrol etmiyoruz. Bir bağlantıya tıklamak, YouTube'da video izlemek veya Facebook sayfamızı takip etmek, ilgili platformun politikalarına tabidir. Bu politikaları okumanızı öneririz. Bir ortaklık (affiliate) ilişkisi kullanılırsa, [Ortaklık ve Kazanç Açıklaması](@page:affiliate)'mızda etiketlenir ve açıklanır.

## 12. Haklarınız

Yaşadığınız yere bağlı olarak aşağıdaki haklarınızın bir kısmına veya tamamına sahip olabilirsiniz. Yasa kesin olarak gerektirmese bile, makul olduğumuz her durumda bu hakları tüm ziyaretçiler için gözetiriz.

### 12.1 AB ve Birleşik Krallık (GDPR ve UK GDPR)

Kişisel verilerinize erişme; bunların düzeltilmesini (rektifikasyon), silinmesini ("unutulma hakkı") veya işlenmesinin kısıtlanmasını isteme; bunları taşınabilir biçimde alma; meşru menfaate dayalı işlemeye itiraz etme ve işlemenin rızaya dayandığı durumlarda rızanızı istediğiniz zaman geri çekme hakkına sahipsiniz. Ayrıca AB'deki yerel veri koruma otoriteniz veya Birleşik Krallık'taki Information Commissioner's Office (ICO) gibi bir denetim makamına şikâyette bulunma hakkınız vardır.

### 12.2 Kaliforniya (CCPA/CPRA)

Kaliforniya sakinleri; hangi kişisel bilgilerin toplandığını, kullanıldığını ve ifşa edildiğini öğrenme, silinmesini talep etme, hatalı bilgilerin düzeltilmesini talep etme, kişisel bilgilerin "satışından" veya "paylaşımından" vazgeçme (opt-out) ve bu hakları kullandıkları için ayrımcılığa uğramama haklarına sahiptir. **Kaliforniya hukukunda tanımlandığı biçimiyle kişisel bilgileri satmıyor veya paylaşmıyoruz** ve bunları bağlamlar arası davranışsal reklamcılık için kullanmıyoruz.

### 12.3 Brezilya (LGPD)

LGPD madde 18 uyarınca; verilerinizi işleyip işlemediğimizin teyidini, bunlara erişimi, eksik, hatalı veya güncel olmayan verilerin düzeltilmesini, gereksiz veya aşırı verilerin anonimleştirilmesini, engellenmesini veya silinmesini, veri taşınabilirliğini, verileri paylaştığımız kurumlar hakkında bilgiyi, rızayı reddetme olasılığı ve sonuçları hakkında bilgiyi ve rızanın geri alınmasını talep edebilirsiniz. Ayrıca Brezilya Ulusal Veri Koruma Otoritesi'ne (ANPD) şikâyette bulunabilirsiniz.

### 12.4 Vietnam

Kişisel verilerin korunmasına ilişkin 13/2023/ND-CP sayılı Kararname ve Kişisel Verilerin Korunması Kanunu uyarınca; bilgilendirilme, rıza verme veya rızayı geri çekme, verilerinize erişme, bunları düzeltme ve silme, işlemeyi kısıtlama veya itiraz etme, verilerin sağlanmasını talep etme ve şikâyette bulunma gibi haklara sahipsiniz. Rızaya dayalı işleme, açık, gönüllü ve belirli bir rıza gerektirir; 16 yaşın altındaki çocukların verileri için ebeveynin veya vasinin rızası gerekir.

### 12.5 Türkiye (KVKK) ve diğer ülkeler

Türkiye'de uygulanabildiği ölçüde, KVKK madde 10 uyarınca veri sorumlusunun aydınlatma yükümlülüğü bu politika ile yerine getirilmek istenmiştir: veri sorumlusunun kimliği, verilerin işlenme amaçları, kimlere ve hangi amaçla aktarılabileceği, toplanma yöntemi ve hukuki sebebi ile ilgili kişinin hakları bu politikada açıklanmıştır. KVKK madde 11 uyarınca ilgili kişi olarak şu haklara sahipsiniz:

- kişisel verilerinizin işlenip işlenmediğini öğrenme;
- işlenmişse buna ilişkin bilgi talep etme;
- işlenme amacını ve amacına uygun kullanılıp kullanılmadığını öğrenme;
- yurt içinde veya yurt dışında verilerin aktarıldığı üçüncü kişileri bilme;
- eksik veya yanlış işlenmişse düzeltilmesini isteme;
- KVKK ve ilgili diğer kanun hükümleri çerçevesinde silinmesini veya yok edilmesini isteme, ayrıca düzeltme, silme ve yok edilme işlemlerinin verilerin aktarıldığı üçüncü kişilere bildirilmesini isteme;
- işlenen verilerin münhasıran otomatik sistemler vasıtasıyla analiz edilmesi suretiyle aleyhinize bir sonuç ortaya çıkmasına itiraz etme;
- kanuna aykırı işleme nedeniyle zarara uğramanız hâlinde zararın giderilmesini talep etme.

Başvurularınızı bize {{contact}} üzerinden iletebilirsiniz. KVKK madde 13 uyarınca başvurunuzu, talebin niteliğine göre en kısa sürede ve en geç otuz gün içinde sonuçlandırırız; işlemin ayrıca bir maliyet gerektirmesi hâlinde mevzuatta öngörülen ücret talep edilebilir. Başvurunuza verilen yanıtı yetersiz bulursanız, yanıtı öğrendiğiniz tarihten itibaren otuz gün ve her hâlde başvuru tarihinden itibaren altmış gün içinde Kişisel Verileri Koruma Kurulu'na (KVKK Kurulu) şikâyette bulunabilirsiniz.

Yerel hukukunuz size başka haklar tanıyorsa, uygulandıkları ölçüde bunlara saygı gösteririz.

## 13. Haklarınızı nasıl kullanabilirsiniz

Talebinizi şu iletişim yoluyla gönderin: {{contact}}. Size yanıt verebilmemiz için hangi hakkı kullanmak istediğinizi ve hangi ülkenin hukukunun uygulanacağını belirtin; bilgilerinizi bulabilmemiz için yeterli ayrıntı verin. Çok az veri tuttuğumuz için (esas olarak yazışmalar), bir talebi işleme almadan önce kimliğinizi doğrulamanızı isteyebiliriz; gerekenden fazla bilgi istemeyiz.

Bir ay içinde (veya CCPA kapsamındaki 45 gün gibi, uygulanan hukukun öngördüğü sürede) yanıt vermeyi hedefleriz ve daha fazla zamana ihtiyaç duyarsak size bildiririz. Bir talep açıkça dayanaksız veya aşırı değilse ücret almayız. Barındırma sağlayıcısında tutulan sunucu kayıtlarına erişemediğimizi veya bunları silemediğimizi unutmayın; ancak onlara doğrudan başvurabilirsiniz. Kaliforniya sakinleri, talebi kendi adlarına iletmesi için yetkilendirilmiş bir temsilci kullanabilir. Yanıtımızdan memnun kalmazsanız, veri koruma otoritenize şikâyette bulunabilirsiniz.

## 14. Çocuklar

Site genel bir kitleye yöneliktir ve çocuklara yönelik değildir. 13 yaşın altındaki çocuklardan (Amerika Birleşik Devletleri'nde COPPA), ülkenizdeki dijital rıza yaşının altındaki çocuklardan (GDPR kapsamında üye devlete göre 13 ila 16 arasında) veya ebeveyn rızası olmaksızın Vietnam'da 16 yaşın altındaki çocuklardan bilerek kişisel veri toplamıyoruz. Türkiye'de uygulanabildiği ölçüde, küçüklerin verilerinin işlenmesinde KVKK ve ilgili mevzuatın aradığı şartlar gözetilir. Bir çocuğun bize kişisel veri gönderdiğini düşünüyorsanız lütfen bizimle iletişime geçin; bu verileri sileriz.

## 15. Otomatik kararlar ve profilleme

Hakkınızda hukuki veya benzer şekilde önemli sonuçlar doğuran otomatik karar verme veya profilleme yapmıyoruz. Site, içeriği davranışlarınıza göre kişiselleştirmez; tek uyarlama, 2.4 bölümünde açıklanan ve tarayıcınızda yerel olarak çalışan dil önerisidir.

## 16. Yapay zeka ile oluşturulan içerik

İçeriklerimizin bir kısmı yapay zeka desteğiyle taslak hâline getirilir ve yapay zeka ile otomatik testlerle kontrol edilir; video anlatımlarımız ise yapay zeka tarafından üretilir. Bu, ziyaretçilerin kişisel verilerinin işlenmesini içermez. Ayrıntılar için [Yapay Zeka İçerik Açıklaması](@page:ai) sayfamıza bakın.

## 17. Bu politikadaki değişiklikler

Bu politikayı zaman zaman, örneğin kişisel veri işleyen bir özellik eklediğimizde güncelleyebiliriz. Sayfanın üstündeki "güncelleme" tarihini değiştiririz ve önemli değişiklikleri, yürürlüğe girmeden önce veya girdiği anda Site'de görünür kılarız. Lütfen politikayı düzenli aralıklarla gözden geçirin.

## 18. İletişim

Bu politikayla ilgili sorularınız veya haklarınızı kullanmak için {{operator}} ile şu yoldan iletişime geçin: {{contact}}.

İlgili sayfalar: [Çerez Politikası](@page:cookies), [Kullanım Koşulları](@page:terms), [Sorumluluk Reddi](@page:disclaimer), [Künye](@page:imprint), [İletişim](@page:contact).
