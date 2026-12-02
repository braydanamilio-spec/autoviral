# Prompt Caching Nedir? Tekrarlanan Metne Daha Az Ödeyin

> Prompt caching nedir? Sağlayıcıların tekrar eden girdiyi nasıl yeniden kullandığını, maliyet ve gecikmeyi nasıl düşürdüğünü öğrenin.

Yapay zeka API'leriyle bir şeyler geliştiriyorsanız ya da bunların üzerine kurulu araçları kullanıyorsanız, isteklerin çoğunun aynı büyük metin bloğunu tekrarladığını fark etmiş olabilirsiniz: uzun talimatlar, bir stil rehberi, bir kod tabanı özeti, bir referans belge. Aynı metni defalarca işlemek için ödeme yaparsınız. **Prompt caching** (istem önbellekleme), birkaç sağlayıcının sunduğu bir özelliktir; tekrarlanan kısmın yeniden hesaplanmak yerine yeniden kullanılmasını sağlar ve hem maliyeti hem de bekleme süresini düşürebilir.

Bu rehber, geliştirici olduğunuzu varsaymadan fikri anlatıyor; ardından geliştiriciyseniz neyin değiştiğini gösteriyor.

## Önbelleklemenin çözdüğü sorun

Bir dil modeli, her istek gönderdiğinizde girdinin tamamını okur. Talimatları 6.000 token uzunluğunda olan, ardından 50 token'lık bir müşteri sorusu gelen bir destek botu düşünün. Önbellekleme olmadan, günlük bin sorunun her biri için model kabaca 6.050 token işler ve bunun yüzde 99'u her seferinde aynıdır.

Bu tekrar para harcatır, çünkü girdi [token](https://aistepguide.com/tr/guides/yapay-zeka-token-nedir/) başına faturalanır; zaman da harcatır, çünkü uzun girdiyi işlemek kısa girdiyi işlemekten daha uzun sürer.

## Prompt caching tam olarak ne yapar?

Sağlayıcı isteminizi işlediğinde o metnin içsel bir temsilini oluşturur. Önbellekleme ile sağlayıcı, isteminizin başlangıç kısmı için **işlenmiş durumu kısa bir süre saklayabilir**. Bir sonraki isteğiniz tam olarak aynı metinle başlıyorsa sağlayıcı yeniden hesaplamak yerine saklanan durumu yükler ve yalnızca yeni kısmı işler.

Önemli noktalar:

- Eşleşme isteminizin **başında** olmalı ve karakter karakter **aynı** olmalıdır. Buna önek (prefix) eşleşmesi denir.
- Saklanan durum geçicidir. Sağlayıcılar onu sınırlı bir süre, çoğunlukla dakikalarca tutar ve yeniden kullanıldıkça süreyi tazeler. Kesin süreler değişir ve yapılandırılabilir olabilir; dokümantasyonu okuyun.
- Aldığınız cevap, önbellek olmadan alacağınız türden bir cevaptır. Önbellekleme girdinin nasıl işlendiğine dair bir optimizasyondur; modelin davranışını değiştirmez.

## Fiyatlandırma genellikle nasıl işler?

Fiyat ayrıntıları değişir; bu yüzden bunu bir örüntü olarak ele alın ve rakamları sağlayıcınızın fiyat sayfasından doğrulayın.

- Anthropic'in [prompt caching dokümantasyonu](https://platform.claude.com/docs/en/build-with-claude/prompt-caching), bir önekin önbelleğe **yazılması için ek ücret** (varsayılan 5 dakikalık ömürde taban girdi fiyatının 1,25 katı, 1 saatlik seçenekte 2 katı) ve **okuma için çok daha düşük bir fiyat** (varsayılan olarak 0,1 kat, bazı modellerde daha da düşük) tanımlar; 2026-12-02 tarihinde kontrol edildi.
- OpenAI'ın [prompt caching rehberi](https://developers.openai.com/api/docs/guides/prompt-caching), önbelleklemenin desteklenen modellerde varsayılan olarak açık olduğunu ve önbelleğe alınan girdide modele göre yüzde 95'e varan indirim uygulandığını söylüyor.
- Google'ın [Gemini önbellekleme dokümanları](https://aistudio.google.com/docs/caching), örtük önbelleklemeyi (varsayılan açık, yazma ek ücreti yok) ve kendinizin yönettiği açık önbelleklemeyi anlatır; önbellek isabetlerinde indirimli fiyat uygulanır.

Yazma biraz daha pahalı olabileceğinden, önbellekleme aynı önek önbellek ömrü içinde birkaç kez yeniden kullanıldığında karşılığını verir. Yalnızca bir kez göndereceğiniz bir istem için faydası yoktur.

## Önbellekleme ne zaman değer?

İyi adaylar:

1. **Uzun sistem istemleri**: her kullanıcı için ortak olan politikalar, üslup rehberleri ve araç tanımları.
2. **Referans belgeler**: hakkında çok soru sorulan bir kılavuz, sözleşme ya da araştırma makalesi.
3. **Few-shot örnekleri**: bir biçimi öğretmek için eklediğiniz örnek girdi ve çıktılar.
4. **Çok turlu konuşmalar ve ajanlar**: konuşmanın önceki kısmının her turda tekrarlandığı durumlar.
5. **Büyük kod tabanları veya bilgi tabanları**: bir kodlama asistanına bağlam olarak verilenler.

Zayıf adaylar: kısa istemler, her istekte tamamen değişen istemler ve tek seferlik işler.

## Önbellekleme için istemi nasıl yapılandırmalı?

Yalnızca birebir aynı **önek** yeniden kullanılabildiği için sıra önemlidir.

**Sabit içeriği başa, değişen içeriği sona koyun.**

```
[ sabit ] sistem talimatları
[ sabit ] referans belgeler
[ sabit ] örnekler
[ değişen ] kullanıcının güncel sorusu
```

Önbelleği bozan yaygın hatalar:

- İstemin en başına zaman damgası, kullanıcı adı ya da rastgele bir kimlik koymak.
- İstekler arasında örneklerin veya araçların sırasını değiştirmek.
- Talimatlarda küçücük düzenlemeler yapmak; bu, öneki değiştirir ve yeni bir önbellek kaydı başlatır.
- Ortaya değişen bir öğe ekleyip ondan sonraki metnin yeniden kullanılmasını beklemek. İlk farktan sonraki her şey yeniden hesaplanır.

## Asgari uzunluk ve diğer sınırlar

Sağlayıcılar genellikle önbelleklemenin devreye girmesi için asgari bir istem uzunluğu ister; bu asgari değer sağlayıcıya ve modele göre değişir. Çok kısa istemler önbelleğe alınmaz. Sağlayıcılar ayrıca işaretleyebileceğiniz ayrı önbellek noktası sayısını ve kayıtların ömrünü de sınırlar. Bu ayrıntılar sık güncellendiğinden kullandığınız model için güncel dokümantasyona mutlaka bakın.

## Zaten kullandığınız araçlarda önbellekleme

Bundan yararlanmak için API çağırmanız gerekmez. Birçok kodlama asistanı ve sohbet tabanlı araç, uzun konuşmaların ve büyük proje bağlamlarının ucuz ve hızlı kalması için perde arkasında önbellekleme kullanır. Bu durumda bile alışkanlıklarınız önemlidir: bağlamınızın başında sabit bir proje açıklaması tutmak ve onu gereksiz yere değiştirmemek, bu sistemlerin zaten işlediği şeyi yeniden kullanmasına yardım eder. Claude Code gibi bir asistan kullanıyorsanız [başlangıç rehberimiz](https://aistepguide.com/tr/guides/claude-code-baslangic-rehberi/), proje dosyalarının ve oturumların bu işe nasıl oturduğunu anlatıyor.

## Önbellekleme ve diğer tasarruf fikirleri

| Teknik | Neyi tasarruf eder | Dezavantaj |
| --- | --- | --- |
| Prompt caching | Tekrarlanan girdinin maliyeti ve süresi | Sabit önekler gerekir, geçici depolama kullanır |
| Daha kısa istemler | Her türden token | Model için daha az ayrıntı |
| Daha küçük modeller | Token başına fiyat | Zor işlerde kaliteyi düşürebilir |
| [RAG](https://aistepguide.com/tr/guides/rag-nedir/) | Belgelerin tamamını göndermeyi önler | Bir getirme altyapısı gerektirir |
| Geçmişi özetlemek | Uzun sohbetlerdeki token'lar | Bir miktar ayrıntı kaybolur |

Bu yaklaşımlar birbiriyle iyi birleşir. Yaygın bir tasarım; önbelleğe alınmış bir sistem istemi, ilgili belgeler için getirme ve önceki turların kısa bir özetinden oluşur.

## Çalıştığını nasıl kontrol edersiniz?

API kullanıyorsanız her cevapla birlikte dönen kullanım bilgisini okuyun. Sağlayıcılar kaç girdi token'ının önbelleğe yazıldığını, önbellekten okunduğunu ve normal şekilde işlendiğini bildirir. Beklediğiniz hâlde "okuma" sayısı sıfırda kalıyorsa, öneki büyük olasılıkla istekler arasında değişiyordur ya da istem asgari uzunluktan kısadır.

## Küçük bir uygulamalı örnek

Bir şirketin, politikaları ve üslup kurallarını içeren uzun bir sistem istemiyle çalışan bir müşteri asistanı olduğunu düşünün. İstem şu sırayla kurulursa önbellekleme işe yarar: önce politikalar, sonra üslup kuralları, sonra örnek cevaplar, en sonda müşterinin sorusu. Geliştirici bir gün istemin en başına "Bugünün tarihi: ..." satırı eklerse, her gün öneki değişir ve önbellek o gün ilk istekten itibaren yeniden yazılır; tarihi isteğin sonuna, müşterinin sorusunun yanına taşımak sorunu çözer. Bu tür küçük bir sıra değişikliği, kullanım raporunda önbellek okuma sayısının sıfırdan anlamlı bir değere çıkmasını sağlayabilir. Kesin tasarruf miktarı sağlayıcıya, modele ve istek sıklığına bağlıdır; bu yüzden kendi kullanım raporunuzla ölçün.

Bu yüzden önbellek dostu bir istem, iyi düzenlenmiş bir dosya dolabına benzer: değişmeyen belgeler hep aynı rafta ve aynı sırada durur, günlük evrak ise en öne konur.

## Derinlemesine: başa baş hesabı, kod ve hata ayıklama

**Başa baş hesabı.** Varsayımlar: Anthropic'in varsayılan 5 dakikalık önbelleği, yazma taban girdi fiyatının 1,25 katı, okuma 0,1 katı (bazı modellerde okuma daha ucuz); önek P token, önbellek ömrü içinde N istek, her istek isabet alıyor. Maliyeti P x taban fiyat biriminde ifade edersek: önbelleksiz N; önbellekle 1,25 + 0,1 x (N - 1). N = 2 için 1,35 karşı 2; N = 10 için 2,15 karşı 10. N = 1 için önbellekle 1,25 karşı 1 olduğundan kaybedersiniz. İstekler arasında 5 dakikadan fazla geçiyorsa her biri yazma bedelini yeniden öder; o durumda 1 saatlik seçenek (2 kat yazma) daha uygun olabilir. Hesabı sağlayıcınızın güncel fiyat listesiyle yeniden yapın.

**Kopyala-yapıştır örnek (Anthropic Messages API, Python SDK; model adları ve sürümler için güncel dokümantasyona bakın).**

```python
import anthropic

client = anthropic.Anthropic()  # ANTHROPIC_API_KEY ortam değişkeninden okunur
resp = client.messages.create(
    model="MODEL_ID_HERE",  # yer tutucu: güncel bir model seçin
    max_tokens=300,
    system=[{
        "type": "text",
        "text": LONG_STABLE_INSTRUCTIONS,           # sabit önekiniz
        "cache_control": {"type": "ephemeral"},     # bu bloktan sonra önbellek noktası
    }],
    messages=[{"role": "user", "content": "Değişen soru buraya gelir"}],
)
print(resp.usage.cache_creation_input_tokens, resp.usage.cache_read_input_tokens, resp.usage.input_tokens)
```

Beş dakika içinde iki kez çalıştırın. İlk çağrıda önbellek oluşturma token'ları, ikincisinde önbellek okuma token'ları görünmelidir. Dokümantasyona göre toplam girdi = okunan + oluşturulan + önbelleksiz token'lardır.

**İsabet sıfırda kalıyorsa kontrol listesi:**

1. Önek, modelin asgari uzunluğunun üstünde mi? Anthropic modele göre 512 ile 4.096 token arasında asgari değerler listeliyor; daha kısa istemler sessizce önbelleksiz işlenir.
2. İki isteğin ilk 500 karakterini karşılaştırın (diff). Zaman damgaları ve kimlikler genellikle suçludur.
3. Araç tanımları ya da sıraları değişiyor mu?
4. Çağrılar arasında önbellek ömründen fazla süre geçti mi?
5. OpenAI'da kullanım ayrıntılarındaki `cached_tokens` değerini okuyun ve sabit bir `prompt_cache_key` kullanmayı düşünün; anahtarlar yönlendirmeyi etkiler ama isabeti garanti etmez.

**Güvenlik ve gizlilik.** Önbelleğe alınan içerik hâlâ sizin verinizdir. Sağlayıcının veri saklama koşullarını okuyun ve paylaşılan bir öneke asla kullanıcıya özel sırlar koymayın.

**Bu öneriler ne zaman geçerli değil?** Düşük hacimli uygulamalar, asgari uzunluğun altındaki istemler ve trafiği saatlere yayılmış sistemler çok az fayda görür. Sohbet uygulaması kullanıcıları bunların hiçbirini kontrol edemez. Önbelleğe alınmış token'ların pencereye göre yeri için [bağlam penceresi rehberimize](https://aistepguide.com/tr/guides/baglam-penceresi-nedir/) bakın.

## Önemli çıkarımlar

- Prompt caching, birebir aynı istem önekinin işlenmiş hâlini yeniden kullanır.
- Tekrarlanan içerikte maliyeti ve gecikmeyi düşürür; tek seferlik istemlerde işe yaramaz.
- Sabit içeriği başa, değişken içeriği sona koyun.
- Kesin fiyat ya da süre sınırları için bir yazıya güvenmeyin; sağlayıcının güncel dokümantasyonuna bakın.
- Önbellek isabetlerinin gerçekten gerçekleştiğini kullanım raporlarından doğrulayın.

İstemlerinizi yayına almadan önce denetlemek için aşağıdaki ücretsiz [prompt caching kontrol listesini](https://aistepguide.com/tr/resources/prompt-caching-kontrol-listesi/) edinin.

**Kaynaklar (kontrol: 2026-12-02)**

- [Anthropic: Prompt caching](https://platform.claude.com/docs/en/build-with-claude/prompt-caching)
- [OpenAI: Prompt caching](https://developers.openai.com/api/docs/guides/prompt-caching)
- [Google Gemini API: Context caching](https://aistudio.google.com/docs/caching)
- [Anthropic: Context windows](https://platform.claude.com/docs/en/build-with-claude/context-windows)

## Sık sorulan sorular

### Prompt caching aldığım cevapları değiştirir mi?

Hayır. Girdinin nasıl işlendiğini ve faturalandığını değiştirir; modele ne sorulduğunu değiştirmez. Çıktı kalitesinin etkilenmemesi amaçlanır.

### Önbelleğe alınan bir istem ne kadar süre kalır?

Sağlayıcıya ve ayarlara göre değişir. Birçok önbellek birkaç dakika sürer ve her kullanımda tazelenir; bazı sağlayıcılar daha uzun seçenekler de sunar. Kesin rakamlar için dokümantasyona bakın.

### Kullanmak için geliştirici olmam gerekir mi?

Doğrudan kontrol API erişimi gerektirir. Geliştirici olmayanlar dolaylı olarak yararlanır, çünkü birçok yapay zeka ürünü önbellekleme kullanır.

### Önbellekleme, modelin beni hatırlaması mıdır?

Hayır. Önbellekleme, birebir aynı metin üzerinde geçici bir performans optimizasyonudur. Sizin ya da geçmiş sohbetlerinizin belleği değildir.

### Önbellek isabetini ne bozar?

Önekteki her değişiklik: farklı bir ifade, değişen sıra, yeni bir zaman damgası ya da farklı bir model veya araç listesi. İstemin başlangıcını sabit tutun.

---
AI Step Guide · https://aistepguide.com/tr/guides/prompt-caching-nedir/
