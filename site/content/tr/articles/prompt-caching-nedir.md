---
id: caching
title: Prompt Caching Nedir? Tekrarlanan Metne Daha Az Ödeyin
description: Prompt caching nedir? Sağlayıcıların tekrar eden girdiyi nasıl yeniden kullandığını, maliyet ve gecikmeyi nasıl düşürdüğünü öğrenin.
date: 2026-11-20
order: 3
resource: caching
related: tokens, context, claude-code
---

Yapay zeka API'leriyle bir şeyler geliştiriyorsanız ya da bunların üzerine kurulu araçları kullanıyorsanız, isteklerin çoğunun aynı büyük metin bloğunu tekrarladığını fark etmiş olabilirsiniz: uzun talimatlar, bir stil rehberi, bir kod tabanı özeti, bir referans belge. Aynı metni defalarca işlemek için ödeme yaparsınız. **Prompt caching** (istem önbellekleme), birkaç sağlayıcının sunduğu bir özelliktir; tekrarlanan kısmın yeniden hesaplanmak yerine yeniden kullanılmasını sağlar ve hem maliyeti hem de bekleme süresini düşürebilir.

Bu rehber, geliştirici olduğunuzu varsaymadan fikri anlatıyor; ardından geliştiriciyseniz neyin değiştiğini gösteriyor.

## Önbelleklemenin çözdüğü sorun

Bir dil modeli, her istek gönderdiğinizde girdinin tamamını okur. Talimatları 6.000 token uzunluğunda olan, ardından 50 token'lık bir müşteri sorusu gelen bir destek botu düşünün. Önbellekleme olmadan, günlük bin sorunun her biri için model kabaca 6.050 token işler ve bunun yüzde 99'u her seferinde aynıdır.

Bu tekrar para harcatır, çünkü girdi [token](@guide:tokens) başına faturalanır; zaman da harcatır, çünkü uzun girdiyi işlemek kısa girdiyi işlemekten daha uzun sürer.

## Prompt caching tam olarak ne yapar?

Sağlayıcı isteminizi işlediğinde o metnin içsel bir temsilini oluşturur. Önbellekleme ile sağlayıcı, isteminizin başlangıç kısmı için **işlenmiş durumu kısa bir süre saklayabilir**. Bir sonraki isteğiniz tam olarak aynı metinle başlıyorsa sağlayıcı yeniden hesaplamak yerine saklanan durumu yükler ve yalnızca yeni kısmı işler.

Önemli noktalar:

- Eşleşme isteminizin **başında** olmalı ve karakter karakter **aynı** olmalıdır. Buna önek (prefix) eşleşmesi denir.
- Saklanan durum geçicidir. Sağlayıcılar onu sınırlı bir süre, çoğunlukla dakikalarca tutar ve yeniden kullanıldıkça süreyi tazeler. Kesin süreler değişir ve yapılandırılabilir olabilir; dokümantasyonu okuyun.
- Aldığınız cevap, önbellek olmadan alacağınız türden bir cevaptır. Önbellekleme girdinin nasıl işlendiğine dair bir optimizasyondur; modelin davranışını değiştirmez.

## Fiyatlandırma genellikle nasıl işler?

Fiyat ayrıntıları değişir; bu yüzden bunu bir örüntü olarak ele alın ve rakamları sağlayıcınızın fiyat sayfasından doğrulayın.

- Anthropic'in dokümantasyonu, bir istem önekini önbelleğe **yazmak için ek bir ücret**, önbellekten **okumak için ise çok daha düşük bir fiyat** tanımlar. Önbellek okumaları normal girdi fiyatının küçük bir kesri olarak fiyatlandırılır.
- OpenAI, desteklenen modellerde yeterince uzun istemler için önbelleklemeyi otomatik uygular ve girdinin önbelleğe alınan kısmında indirim verir.
- Google, Gemini için kendi depolama ve fiyat kuralları olan bağlam önbellekleme sunar.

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

Bundan yararlanmak için API çağırmanız gerekmez. Birçok kodlama asistanı ve sohbet tabanlı araç, uzun konuşmaların ve büyük proje bağlamlarının ucuz ve hızlı kalması için perde arkasında önbellekleme kullanır. Bu durumda bile alışkanlıklarınız önemlidir: bağlamınızın başında sabit bir proje açıklaması tutmak ve onu gereksiz yere değiştirmemek, bu sistemlerin zaten işlediği şeyi yeniden kullanmasına yardım eder. Claude Code gibi bir asistan kullanıyorsanız [başlangıç rehberimiz](@guide:claude-code), proje dosyalarının ve oturumların bu işe nasıl oturduğunu anlatıyor.

## Önbellekleme ve diğer tasarruf fikirleri

| Teknik | Neyi tasarruf eder | Dezavantaj |
| --- | --- | --- |
| Prompt caching | Tekrarlanan girdinin maliyeti ve süresi | Sabit önekler gerekir, geçici depolama kullanır |
| Daha kısa istemler | Her türden token | Model için daha az ayrıntı |
| Daha küçük modeller | Token başına fiyat | Zor işlerde kaliteyi düşürebilir |
| [RAG](@guide:rag) | Belgelerin tamamını göndermeyi önler | Bir getirme altyapısı gerektirir |
| Geçmişi özetlemek | Uzun sohbetlerdeki token'lar | Bir miktar ayrıntı kaybolur |

Bu yaklaşımlar birbiriyle iyi birleşir. Yaygın bir tasarım; önbelleğe alınmış bir sistem istemi, ilgili belgeler için getirme ve önceki turların kısa bir özetinden oluşur.

## Çalıştığını nasıl kontrol edersiniz?

API kullanıyorsanız her cevapla birlikte dönen kullanım bilgisini okuyun. Sağlayıcılar kaç girdi token'ının önbelleğe yazıldığını, önbellekten okunduğunu ve normal şekilde işlendiğini bildirir. Beklediğiniz hâlde "okuma" sayısı sıfırda kalıyorsa, öneki büyük olasılıkla istekler arasında değişiyordur ya da istem asgari uzunluktan kısadır.

## Küçük bir uygulamalı örnek

Bir şirketin, politikaları ve üslup kurallarını içeren uzun bir sistem istemiyle çalışan bir müşteri asistanı olduğunu düşünün. İstem şu sırayla kurulursa önbellekleme işe yarar: önce politikalar, sonra üslup kuralları, sonra örnek cevaplar, en sonda müşterinin sorusu. Geliştirici bir gün istemin en başına "Bugünün tarihi: ..." satırı eklerse, her gün öneki değişir ve önbellek o gün ilk istekten itibaren yeniden yazılır; tarihi isteğin sonuna, müşterinin sorusunun yanına taşımak sorunu çözer. Bu tür küçük bir sıra değişikliği, kullanım raporunda önbellek okuma sayısının sıfırdan anlamlı bir değere çıkmasını sağlayabilir. Kesin tasarruf miktarı sağlayıcıya, modele ve istek sıklığına bağlıdır; bu yüzden kendi kullanım raporunuzla ölçün.

Bu yüzden önbellek dostu bir istem, iyi düzenlenmiş bir dosya dolabına benzer: değişmeyen belgeler hep aynı rafta ve aynı sırada durur, günlük evrak ise en öne konur.

## Önemli çıkarımlar

- Prompt caching, birebir aynı istem önekinin işlenmiş hâlini yeniden kullanır.
- Tekrarlanan içerikte maliyeti ve gecikmeyi düşürür; tek seferlik istemlerde işe yaramaz.
- Sabit içeriği başa, değişken içeriği sona koyun.
- Kesin fiyat ya da süre sınırları için bir yazıya güvenmeyin; sağlayıcının güncel dokümantasyonuna bakın.
- Önbellek isabetlerinin gerçekten gerçekleştiğini kullanım raporlarından doğrulayın.

İstemlerinizi yayına almadan önce denetlemek için aşağıdaki ücretsiz [prompt caching kontrol listesini](@res:caching) edinin.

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
