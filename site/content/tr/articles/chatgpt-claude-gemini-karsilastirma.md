---
id: compare
title: ChatGPT, Claude ve Gemini Karşılaştırma: Nasıl Seçilir?
description: Yapay zeka asistanı seçmek için ölçütler: görev uyumu, bağlam boyutu, gizlilik, fiyatlandırma ve ekosistem; 3 görevlik kendi testiniz.
date: 2026-11-26
order: 9
related: context, prompts, free-workflow
value: 3 görevlik testi hızlandıran ve yanlılığa karşı koruyan bir yönlendirme tablosu, varsayımları açık bir token maliyeti hesabı ve tuzak listesi.
verified: 2026-12-02
format: head-to-head
opening: question
sources: Claude modellerine genel bakış ve fiyatlar (Anthropic belgeleri)|https://platform.claude.com/docs/en/about-claude/models/overview;;OpenAI modelleri (API belgeleri)|https://developers.openai.com/api/docs/models;;Gemini modelleri|https://aistudio.google.com/docs/models;;Veri kontrolleri SSS (OpenAI Help)|https://help.openai.com/en/articles/7730893-data-controls-faq;;Verilerim model eğitimi için kullanılıyor mu? (Anthropic gizlilik merkezi)|https://privacy.claude.com/en/articles/10023580-is-my-data-used-for-model-training;;NIST AI Risk Management Framework|https://www.nist.gov/itl/ai-risk-management-framework;;Claude planları ve fiyatlar|https://claude.com/pricing;;Claude API fiyatları|https://platform.claude.com/docs/en/about-claude/pricing;;ChatGPT planları|https://chatgpt.com/pricing;;Google yapay zeka planları (Gemini)|https://gemini.google/us/subscriptions/?hl=en
---

Üç asistan da sorunuza akıcı bir cevap veriyorsa, tam olarak neyi karşılaştırıyorsunuz? Akıcılığı değil: üçünde de var. Önemli farklar beş yerde ortaya çıkar ve çoğu ürüne değil, size bağlıdır. OpenAI, Anthropic ve Google'ın modelleri, sınırları ve planları da sık değişir; bu yüzden bizimki dahil her sabit sıralama eskir. Bu sayfa önce ölçütleri, sonra her ölçüt için nasıl hüküm vereceğinizi ve kısa bir "şunu seç" rehberini sunuyor. Ardından son kararı kendi kanıtlarınıza dayandırmanız için bir saatlik bir test veriyor.

## Ölçütler tek bakışta

| Ölçüt | Neyi karşılaştırmalı? | Cevap nerede? | Kim karar verir? |
| --- | --- | --- | --- |
| Görev uyumu | Kendi işlerinizde ton, yapı, talimata uyma | Kendi yan yana testiniz | Siz |
| Bağlam ve dosyalar | Girdi boyutu, dosya kuralları, sınır aşılınca davranış | [Anthropic](https://platform.claude.com/docs/en/about-claude/models/overview), [OpenAI](https://developers.openai.com/api/docs/models) ve [Gemini](https://aistudio.google.com/docs/models) model sayfaları | Belgeleriniz |
| Gizlilik ve veri | Eğitim ayarı, saklama süresi, geçici sohbetler, plan farkları | [OpenAI veri kontrolleri](https://help.openai.com/en/articles/7730893-data-controls-faq), [Anthropic eğitim verisi makalesi](https://privacy.claude.com/en/articles/10023580-is-my-data-used-for-model-training) | Verileriniz ve işvereniniz |
| Fiyat modeli | Ücretsiz plan sınırı, sabit ya da kullanım bazlı, sohbet ve API faturası | Her sağlayıcının güncel fiyat sayfası | Kullanım hacminiz |
| Ekosistem | Bağlayıcılar, uygulamalar, API, içinde yaşadığınız paket | Her ürünün entegrasyon belgeleri | Günlük araçlarınız |

Tabloyu puan tablosu değil, harita olarak okuyun. Beş satırın hiçbirinde kalıcı bir kazanan yok.

## Ölçüt ölçüt hüküm

**Görev uyumu: evrensel kazanan yok ve varmış gibi yapmayacağız.** Asistanlar üslupta, talimatlara ne kadar sıkı uydukları ve sizin türünüzdeki materyali nasıl ele aldıklarında ayrışır. Bu farklar gerçek ama kişiseldir. Bulmacalar üzerine bir kıyaslama, birinin e-postaları sizin tonunuzda yazıp yazmadığı hakkında çok az şey söyler. Hüküm: yalnızca kendi görevleriniz belirler (aşağıdaki teste bakın).

**Bağlam ve dosyalar: sayıyı belgelerinize göre seçin.** [Bağlam penceresi](@guide:context), modelin aynı anda değerlendirebildiği metin miktarıdır. Daha büyük pencere kendiliğinden daha iyi değildir: uzun girdiler daha çok [token](@guide:tokens) harcar, yanıtı yavaşlatabilir ve model çok uzun bir girdideki bilgiyi daha az güvenilir kullanabilir. Sohbet uygulaması ile geliştirici API'sinin farklı sınırları olup olmadığına da bakın. Hüküm: sayfadaki en büyük rakamı değil, gerçek belgelerinizin gerektirdiği boyutu seçin.

**Gizlilik: ilkede berabere, ayarlarda farklı.** Her sağlayıcı model eğitimi ayarını ve geçici sohbet davranışını kendi belgelerinde açıklar; kurallar ücretsiz, ücretli, ekip ve kurumsal planlar arasında çoğu zaman değişir. İş ya da okul hesapları genellikle kişisel hesaplardan daha katıdır. Hüküm: daha iyi ürün, güncel belgesini okuduğunuz ve ayarlarını yaptığınız üründür. Kurumunuzun bir politikası varsa o önce gelir.

**Fiyat: başlıktaki fiyatı değil, ödeme modelini karşılaştırın.** Sabit abonelik öngörülebilirdir. Kullanım bazlı faturalama hafif ya da otomatik kullanımda daha ucuz olabilir. Sohbet aboneliği çoğu zaman API kullanımını kapsamaz. Hüküm: hesabı kendi hacminizle yapın (uzmanlar bölümünde örnek var).

**Ekosistem: çoğu zaman asıl belirleyici.** Beş kez kopyalayıp yapıştırmanız gerekiyorsa en iyi cevap bile işe yaramaz. Tek bir şirketin çalışma paketinde yaşıyorsanız oradaki asistanın yerleşik olup olmadığına bakın. Bir şey geliştiriyorsanız API'yi, SDK'ları ve [MCP](@guide:mcp) gibi standartları karşılaştırın. Hüküm: günlük konforu çoğu zaman ham model kalitesinden çok, kullandığınız araçlarla entegrasyon belirler.

## A'yı, B'yi ya da C'yi seçin eğer...

Tablo, durumları tartılacak şeylerle eşleştirir. Marka adı vermez; böylece ürünler değişse de işe yarar. Tarihli marka önerileri için hemen ardından gelen "İhtiyaca göre öneriler" bölümüne bakın.

| Durumunuz... | Şunu öne çıkarın: asistan... | Ödünleşim |
| --- | --- | --- |
| Ara sıra yazı ve soru | Cömert bir ücretsiz planı ve size en kolay gelen arayüzü olan | Mesaj sınırları, yoğun saatlerde yavaş erişim |
| Uzun raporlar, sözleşmeler, döküm metinleri | En uzun gerçek dosyanızı kırpmadan kabul eden | Daha çok token daha pahalı ve eşit kullanılmayabilir |
| Gününüzün çoğu tek bir ofis paketinde geçiyor | O pakete yerleşik olan | Tek bir ekosisteme bağlanırsınız |
| Hassas ya da düzenlemeye tabi veri | Doğrulayabileceğiniz plan düzeyinde veri koşulları ve yönetici denetimleri sunan | İş planları daha pahalı |
| Uygulama geliştiriyorsunuz | Token başına API fiyatı ve dilinize uygun SDK'sı daha iyi olan | Sohbet aboneliği API kullanımını kapsamaz |
| Önemli sorularda ikinci görüş istiyorsunuz | Ana asistanınızdan farklı bir sağlayıcıya ait olan | İki hesap ve hangi verinin nereye gireceğine dair kural |

Birden fazlasını kullanmak meşrudur. Pek çok kişi bir ana asistan ve belirli işler için ikincisini tutar; ücretsiz planlar bunu denemeyi ucuz kılar. [Ücretsiz yapay zeka araçları iş akışımız](@guide:free-workflow) bunları birleştirmenin bir yolunu gösteriyor. Kodlamaya özgü bir bakış için [kodlamada ChatGPT mi Claude mu](@guide:chatgpt-vs-claude-coding) yazısına, aynı sağlayıcı içinde model boyutu seçmek için [hangi yapay zeka modelini kullanmalı](@guide:choosing-an-ai-model) yazısına bakın.

## İhtiyaca göre öneriler

Birçok okurun istediği net cevap burada. Önce etiketi okuyun: **üç asistanı birebir karşılaştıran bir test yapmadık.** Aşağıdaki her öneri yalnızca 2026-12-06 tarihinde okuduğumuz sağlayıcıların kendi plan ve fiyat sayfalarına ve bu sayfada zaten kaynak verilmiş bilgilere dayanır. Öneri, "yayımlanan teklif bu ihtiyaca kağıt üzerinde en iyi uyuyor" demektir; "daha iyi cevap yazdı" demek değildir. Fiyatlar ve plan içerikleri sık değişir, ödeme yapmadan önce bağlantılı sayfaya bakın.

| İhtiyaç | Öneri | Neden (sağlayıcı sayfası, kontrol: 2026-12-06) | Ödünleşim |
| --- | --- | --- | --- |
| Ücretsiz plan | Kağıt üzerinde net bir seçenek yok: üçünü de deneyin | [Gemini planları sayfası](https://gemini.google/us/subscriptions/?hl=en) Free için yalnızca "Access to Gemini" ve 15 GB depolama listeler, model adı vermez. [Claude Free](https://claude.com/pricing) Opus'u ve Claude Code'u dışarıda bırakır, her 5 saatte ve her hafta "limited usage" sunar; [ChatGPT Free](https://chatgpt.com/pricing) Instant için 27K bağlamla GPT-6 Luna'yı ve sınırlı Codex'i listeler. | Üçü de Free için bir mesaj sınırı yayımlamıyor; sınırı ona çarparak öğrenirsiniz. |
| Kodlama | Claude Pro | [Claude Pro](https://claude.com/pricing) (aylık faturalamayla 20 dolar) Claude Code'u içerir; Claude Free içermez. ChatGPT Plus de Codex'i içerir, ancak fiyatı aldığımız sayfada görünmedi. | ChatGPT (Codex, Free'de sınırlı) ve Google (Antigravity, Free ve AI Plus'ta sınırlı) da kodlama ajanları sunar; düzenleyicinize ve deponuza göre seçin. Bkz. [kodlamada ChatGPT mi Claude mu](@guide:chatgpt-vs-claude-coding). |
| Uzun belgeler | Claude | [Claude planları sayfası](https://claude.com/pricing), Free dahil her planda 1 milyona kadar bağlam penceresi listeler (modele göre değişir). ChatGPT, akıl yürütme için 256K (Plus) ile 400K (Pro) arasını listeler; Gemini'nin planlar sayfası 1 milyon token'lık bağlam penceresi listeler ama hangi planların bunu aldığını açıkça belirtmez. | Büyük pencere yine de token ve dikkat harcar; yapıştırdığınızı kırpın. |
| Gizlilik ve veri denetimi | Claude Team ya da işvereninizin onayladığı plan | [Claude planları sayfası](https://claude.com/pricing), Team ve Enterprise'ın verilerinizle varsayılan olarak eğitim yapmadığını söyler. Claude ve ChatGPT'nin kişisel planlarının ikisi de eğitim için vazgeçme (opt-out) modelini kullanır. | Kişisel planlarda eğitimi kendiniz kapatmanız gerekir; iş planı kullanıcı başına daha pahalıdır. |
| Ekosistem | Google Workspace kullananlar için Gemini | [Google AI Pro](https://gemini.google/us/subscriptions/?hl=en), Docs, Sheets, Drive ve Slides içinde Gemini'yi listeler. Claude Pro bir Microsoft 365 entegrasyonu listeler; bu yüzden Microsoft kullanan kurumlar Claude'u da denemeli. | Derin paket entegrasyonu sizi tek bir sağlayıcıya bağlar. |
| Fiyat | En düşük ücretli giriş için Google AI Plus; yaklaşık 20 dolarda Claude Pro veya Google AI Pro | Google, AI Plus'ı ayda 4,99 dolar, AI Pro'yu ayda 19,99 dolar olarak listeler (ABD sayfası); Claude, Pro'yu aylık 20 dolar ya da yıllık faturalamayla ayda 17 dolar olarak listeler. | ChatGPT fiyatları aldığımız sayfada görünmedi, bu yüzden onu fiyatta sıralayamayız; bölgesel fiyatlar farklıdır (Google'ın bölgesiz planlar sayfası [gemini.google/subscriptions](https://gemini.google/subscriptions/) açtığımızda VND fiyatları gösterdi). |

Tablo nasıl kullanılır: en önemli ihtiyacınızı bulun, o önerinin ücretsiz ya da aylık planını başlatın ve yıllık plana geçmeden önce aşağıdaki 3 görevlik testi yapın. İki ihtiyaç farklı yönlere çekiyorsa günlük kullanımda genellikle ekosistem satırı kazanır.

## 3 görevlik yan yana test

Yaklaşık bir saat sürer ve fikirlerin yerine kanıt koyar.

1. Kendi işinizden üç gerçek görev seçin: bir yazı görevi, bir analiz ya da özet görevi ve dosyalarınızı ya da daha uzun bir girdiyi kullanan bir görev.
2. Görev başına bir istem yazın ve asistanlar arasında aynı tutun ([daha iyi istem yazma](@guide:prompts) rehberine bakın).
3. Her istemi her asistanda, gerçekten ödeyeceğiniz plan üzerinde çalıştırın. Çıktıları kaydedin.
4. Her sonucu 1'den 5'e puanlayın; mümkünse kör olarak: bir arkadaşınız dosyaları karıştırsın ki hangisinin hangi asistandan geldiğini bilmeyin.
5. Bir kez daha, "daha kısa ve daha resmî yap" gibi bir takip isteğiyle tekrarlayın; düzenlemeyi nasıl ele aldıklarını görün.

| Ölçüt (1-5) | Asistan A | Asistan B | Asistan C |
| --- | --- | --- | --- |
| İçeriğin doğruluğu | | | |
| Talimatlarıma uyma | | | |
| Üslup ve ton uyumu | | | |
| Dosyalarımı veya uzunluğu işleme | | | |
| Hız ve kullanım kolaylığı | | | |
| Gizlilik rahatlığı | | | |
| Maliyet uyumu | | | |

Her çıktıdaki gerçekleri kontrol edin. Kendinden emin bir cevap mutlaka doğru değildir; bunu [yapay zeka halüsinasyonları](@guide:hallucination) yazımızda anlattık.

## Derine inin: maliyet hesabı ve yanlılık tuzakları

### Maliyet hesabı (varsayımlar açık)

Raporları bir API üzerinden özetlediğinizi varsayalım. Varsayımlar: rapor başına 15.000 girdi ve 1.000 çıktı token'ı, ayda 100 rapor ve milyon token başına 2 dolar girdi, 10 dolar çıktı fiyatı; Anthropic'in [fiyat sayfası](https://platform.claude.com/docs/en/about-claude/pricing) Claude Sonnet 5.5 için bunu listeliyor (kontrol: 2026-12-06). Girdi: 15.000 x 100 = 1,5 milyon token = 3,00 dolar. Çıktı: 1.000 x 100 = 0,1 milyon token = 1,00 dolar. Toplam ayda yaklaşık 4 dolar. Her aday için kendi sayfasındaki güncel fiyatı ve gerçek token sayılarınızı koyun ([token nedir](@guide:tokens) rehberine bakın). Hafif kullanımda API bir abonelikten ucuz olabilir; yoğun etkileşimli kullanımda sabit plan kazanabilir.

### Karşılaştırmayı çarpıtan tuzaklar

- Asistan başına farklı istem ya da farklı model katmanı denemek.
- Yalnızca ilk cevaba bakıp takip düzenlemesini değerlendirmemek.
- Cevap uzunluğunu kalite sanmak.
- Bir ürünün ücretsiz planını başka bir ürünün ücretli planıyla kıyaslamak.
- Ürünlerin değiştiğini unutmak: her puanın yanına tarih ve planı yazın.

İşyeriniz neden bir aracı seçtiğinizi sorarsa, gönüllü [NIST AI Risk Management Framework](https://www.nist.gov/itl/ai-risk-management-framework) size bunun için ortak bir sözlük sağlar.

**Bu ne zaman geçerli değil?** İşvereniniz bir aracı zorunlu kılıyorsa ya da verileriniz için yalnızca tek bir ürün onaylıysa karşılaştırma anlamsızdır. Haftada birkaç kez sohbet ediyorsanız, bir saatlik test seçimin hak ettiğinden fazla emektir.

Yan yana kullanabileceğiniz yeniden kullanılabilir bir puan kartı ister misiniz? Ücretsiz [karşılaştırma kontrol listemizi](@res:free-workflow) indirin ve iki asistanı aynı istemlerle deneyin.

## Önemli çıkarımlar

- Sıralamalar ve özellik tabloları çabuk eskir; ölçütler ve kendi testleriniz eskimez.
- Beş şeyi değerlendirin: görev uyumu, bağlam boyutu, gizlilik ayarları, fiyat modeli ve ekosistem.
- Aynı istemlerle kendi gerçek görevlerinizden üçünü yan yana test edin ve puanlayın.
- Limitler, planlar ve veri politikaları için her sağlayıcının güncel belgelerini okuyun.
- Hangi asistanı seçerseniz seçin gerçekleri doğrulayın; ayarları anlamadan hassas veri yapıştırmayın.

**Kaynaklar (kontrol: 2026-12-02; plan ve fiyat sayfaları: 2026-12-06)**

- [Claude planları ve fiyatlar](https://claude.com/pricing)
- [Claude API fiyatları, Anthropic belgeleri](https://platform.claude.com/docs/en/about-claude/pricing)
- [ChatGPT planları](https://chatgpt.com/pricing)
- [Google yapay zeka planları (Gemini)](https://gemini.google/us/subscriptions/?hl=en)

- [Claude modellerine genel bakış ve fiyatlar, Anthropic belgeleri](https://platform.claude.com/docs/en/about-claude/models/overview)
- [OpenAI modelleri, API belgeleri](https://developers.openai.com/api/docs/models)
- [Gemini modelleri](https://aistudio.google.com/docs/models)
- [Veri kontrolleri SSS, OpenAI Help](https://help.openai.com/en/articles/7730893-data-controls-faq)
- [Verilerim model eğitimi için kullanılıyor mu? Anthropic gizlilik merkezi](https://privacy.claude.com/en/articles/10023580-is-my-data-used-for-model-training)
- [NIST AI Risk Management Framework](https://www.nist.gov/itl/ai-risk-management-framework)

## Sık sorulan sorular

### En iyi asistan hangisi?

Tek bir cevap yok, çünkü "en iyi" görevlerinize, bütçenize ve gizlilik ihtiyaçlarınıza bağlı. "İhtiyaca göre öneriler" tablosu, sağlayıcıların kendi sayfalarından yola çıkarak her ihtiyaç için bir başlangıç önerisi verir; sonra kendi işinizle 3 görevlik testi yapın ve puanlar karar versin.

### Ücretli plan buna değer mi?

Önce ücretsiz planı deneyin ve sizi nerede sınırladığını not edin; örneğin mesaj sınırı veya dosya boyutu. Bu sınırlar gerçek işi engelliyorsa ücretli plan mantıklı olabilir. Karar vermeden önce sağlayıcının güncel plan ayrıntılarına bakın.

### Daha sonra asistan değiştirebilir miyim?

Evet. En iyi istemlerinizi bir belgede tutun; böylece her yerde yeniden kullanabilirsiniz. Eski sohbetleri dışa aktarmak veya silmek her ürüne göre değişir, ayarlarına bakın.

### Daha büyük bağlam penceresi daha iyi yanıt demek midir?

Her zaman değil. Daha fazla materyal eklemenizi sağlar, ancak çok uzun girdiler daha pahalıdır ve daha az güvenilir işlenebilir. Görevinizin gerektirdiği boyutu kullanın.

### İş belgelerimi yapıştırmak güvenli mi?

Ürüne, plana ve kurumunuzun kurallarına bağlı. Veri ve gizlilik ayarlarını okuyun, işyeri politikanıza uyun ve emin değilseniz hassas ayrıntıları çıkarın.
