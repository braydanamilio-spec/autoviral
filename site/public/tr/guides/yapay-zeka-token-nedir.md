# Yapay Zeka Token Nedir? Sade ve Anlaşılır Rehber

> Yapay zeka token nedir? Modellerin okuduğu, yazdığı ve faturaladığı birimi öğrenin; sayıyı tahmin etmeyi ve daha az token harcamayı görün.

ChatGPT, Claude veya Gemini kullandıysanız **token** kelimesiyle mutlaka karşılaşmışsınızdır. Fiyat sayfalarında, kullanım limitlerinde ve "maximum context length exceeded" gibi hata mesajlarında karşınıza çıkar. Buna rağmen çoğu anlatım ya konuyu atlar ya da matematiğin içine gömer. Bu rehberde **yapay zeka token nedir** sorusunu sade bir Türkçeyle yanıtlıyor, hiçbir araç kullanmadan nasıl tahmin yürütebileceğinizi gösteriyor ve hem para hem zaman kazandıran pratik alışkanlıklar öneriyoruz.

## Token nedir?

Token, bir yapay zeka dil modelinin üzerinde çalıştığı en küçük metin parçasıdır. Model mesajınızı okumadan önce **tokenizer** (belirteçleyici) adlı bir program metni parçalara ayırır. Bu parçalar token'lardır. Model, harfleri ya da cümleleri sizin gördüğünüz gibi görmez; sabit bir sözlükteki kayıtlara işaret eden, yani yalnızca sayılardan oluşan bir token kimliği dizisi görür.

Bir token şunlardan biri olabilir:

- sık kullanılan bütün bir sözcük, örneğin `the` ya da `water`
- uzun veya nadir bir sözcüğün bir parçası, örneğin `un` + `believ` + `able`
- tek bir karakter ya da noktalama işareti
- bir boşluk ve onu izleyen sözcüğün birleşimi
- bir kod parçası, örneğin `def` ya da `();`

Bölünmenin tam biçimi modelin tokenizer'ına bağlıdır. Farklı model aileleri farklı tokenizer'lar kullandığı için aynı cümle farklı ürünlerde farklı sayıda token üretebilir.

## Token sayısını hızlıca tahmin etmek

Kaba bir tahmin için yazılıma ihtiyacınız yok. OpenAI'ın [token yardım makalesi](https://help.openai.com/en/articles/4936856-what-are-tokens-and-how-to-count-them), sıradan İngilizce metin için pratik bir kural verir: **bir token yaklaşık dört karakter ya da bir sözcüğün yaklaşık dörtte üçü** kadardır. Bu kurala göre:

| Metin | Yaklaşık token sayısı |
| --- | --- |
| Kısa bir cümle | 15 ile 25 arası |
| Yaklaşık 100 sözcüklük bir paragraf | 130 ile 140 arası |
| Yaklaşık 500 sözcüklük bir sayfa | 650 ile 700 arası |
| 5.000 sözcüklük bir makale | 6.500 ile 7.000 arası |

Bu rakamları yalnızca yaklaşık değerler olarak görün. Gerçek sayı sözcük dağarcığına, biçimlendirmeye ve dile göre değişir. Kesin bir sayıya ihtiyacınız varsa sağlayıcınızın sunduğu token sayacını kullanın. Anthropic bir [token sayma uç noktası](https://platform.claude.com/docs/en/build-with-claude/token-counting) sunuyor, OpenAI açık kaynak [tiktoken](https://github.com/openai/tiktoken) kütüphanesini yayımlıyor, Gemini API'sinde de bir [token sayma yöntemi](https://aistudio.google.com/docs/tokens) var.

## Türkçe ve kod neden çoğu zaman daha fazla token harcar?

Tokenizer'lar büyük metin koleksiyonlarından oluşturulur ve bu koleksiyonlarda genellikle İngilizce ağır basar. Sonuç olarak İngilizce sözcüklerin çoğu tek token olurken Türkçe, Portekizce, Almanca, Fransızca ya da Vietnamca sözcükler daha fazla parçaya bölünebilir. Türkçe gibi sondan eklemeli bir dilde bir kök sözcüğe birden çok ek geldiği için uzun sözcükler özellikle parçalanmaya yatkındır. Aynı fikri iki dilde yazdığınızda kullanılan token sayısı belirgin biçimde farklı çıkabilir. Fark tokenizer'a göre değiştiğinden güvenebileceğiniz tek bir çarpan yoktur.

Kod ve yapılandırılmış veriler de benzer davranır. Girinti, parantez, tırnak işareti ve uzun değişken adları token ekler. İç içe geçmiş, düzgün biçimlendirilmiş bir JSON dosyası, aynı bilginin kısa bir liste olarak yazılmış hâlinden çok daha ağır olabilir.

Pratik ders şu: **tahmin etmeyin, ölçün.** Özellikle birden fazla dilde çalışıyorsanız ya da çok kod yapıştırıyorsanız bunu unutmayın.

## Token'lar neden önemlidir?

### 1. Token fiyatı belirler

Çoğu yapay zeka API'si token başına ücret alır. Genellikle **girdi token'ları** (sizin gönderdikleriniz) için bir fiyat, **çıktı token'ları** (modelin yazdıkları) için çoğunlukla daha yüksek başka bir fiyat ödersiniz. Sohbet uygulamalarındaki abonelikler bunu aylık bir ücretin arkasına saklar; ama yine de ne kadar kullanabileceğinizi sınırlarlar ve bu sınırlar token tüketimine bağlıdır.

### 2. Token bellek sınırını belirler

Her modelin bir **bağlam penceresi** vardır: tek bir konuşmada işleyebileceği en yüksek token sayısı. İsteminiz, önceki mesajlar, eklediğiniz dosyalar ve modelin cevabı bu sınıra dahildir. Sınıra ulaşıldığında uygulama ya reddeder, ya eski mesajları keser ya da özetler. Konuyu ayrıntılı biçimde [bağlam penceresi rehberimizde](https://aistepguide.com/tr/guides/baglam-penceresi-nedir/) bulabilirsiniz.

### 3. Token hızı etkiler

Modeller metni token token üretir. Uzun bir cevap daha geç gelir, uzun bir girdi de daha geç işlenir. Daha hızlı yanıt istiyorsanız daha kısa çıktı isteyin.

### 4. Token kaliteyi etkiler

Daha çok token her zaman daha iyi demek değildir. Odağı dağınık, kocaman bir istem asıl talimatı gömebilir. Modele tam olarak ihtiyacı olanı vermek, çoğu zaman hem maliyeti düşürür hem de cevabı iyileştirir.

## Daha az token nasıl harcanır?

Aşağıdaki alışkanlıklar hemen her araçta işe yarar.

1. **Yeni konu için yeni sohbet açın.** Uzun bir konuşma her turda modele yeniden gönderilir; bu yüzden eski ve alakasız mesajlar size maliyet çıkarmaya devam eder.
2. **Çıktıyı net tarif edin.** "Beş madde hâlinde özetle" demek, açık uçlu bir istekten hem daha ucuz hem daha faydalıdır.
3. **Yalnızca gerekeni yapıştırın** ([istem alışkanlıklarımız](https://aistepguide.com/tr/guides/prompt-nasil-yazilir/) nasıl yapılacağını gösteriyor). Belgenin tamamı yerine ilgili bölümü yapıştırın ya da modelden sizin yazdığınız kısa bir özet üzerinden çalışmasını isteyin.
4. **Gereksiz kalıp metinleri silin.** E-posta imzaları, tekrar eden başlıklar ve uzun yasal uyarılar anlam katmadan token ekler.
5. **Yapıyı akıllıca kullanın.** Düzenli bir madde listesi genellikle uzun paragraflardan hafiftir; ama derin iç içe JSON düz metinden ağır olabilir.
6. **Sabit talimatları yeniden kullanın.** Her seferinde aynı uzun talimatları gönderiyorsanız, birçok sağlayıcının sunduğu ve tekrarlanan metnin maliyetini düşüren [prompt caching](https://aistepguide.com/tr/guides/prompt-caching-nedir/) özelliğine bakın.
7. **Doğru model boyutunu seçin.** Küçük modeller token başına daha ucuzdur ve sınıflandırma ya da biçimlendirme gibi basit işler için çoğu zaman yeterlidir.

## Sık yapılan yanlış anlamalar

**"Bir token bir sözcüktür."** Doğru değil. Kısa ve yaygın sözcükler çoğunlukla tek token'dır; ama uzun sözcükler, özel adlar ve sayılar birkaç token tutabilir.

**"Token yalnızca benim yazdıklarımla ilgili."** Bu da doğru değil. Sistem talimatları, önceki mesajlar, yüklenen dosyalar, araç sonuçları ve modelin cevabı da sayılır.

**"Cevap kısaysa fatura da küçüktür."** Bazı modeller cevap vermeden önce iç muhakeme için ek token harcar ve bu muhakeme token'ları çıktı olarak faturalanabilir. Kullandığınız modelde bunun nasıl işlediğini sağlayıcının dokümantasyonundan kontrol edin.

**"Bütün sağlayıcılar aynı şekilde sayar."** Saymazlar. Her zaman kullandığınız modelin kendi sayacına bakın.

## Küçük bir uygulamalı örnek

3.000 sözcüklük bir raporu yapıştırdığınızı ve özet istediğinizi düşünün. Pratik kurala göre rapor kabaca 4.000 token eder. Buna 50 sözcüklük bir talimat ekliyorsunuz; bu yaklaşık 70 token. Karşılığında 200 sözcüklük bir özet alıyorsunuz; bu da yaklaşık 270 token. Yani tek turda yaklaşık 4.070 girdi token'ı gönderdiniz ve yaklaşık 270 çıktı token'ı aldınız. Aynı sohbette bir takip sorusu sorarsanız birçok uygulama önceki yazışmanın tamamını yeniden gönderir; dolayısıyla tek kelime yazmadan sonraki tur 4.300'ün üzerinde token ile başlar. Yeni bir sohbet açmanın ya da modelden kısa bir özet üzerinden çalışmasını istemenin bu kadar tasarruf sağlamasının nedeni budur.

## Derinlemesine: sayım, maliyet ve tuzaklar

**Sayım gerçekte nasıl çalışır?** Çoğu tokenizer, bayt çifti kodlaması (byte pair encoding) benzeri bir yöntem kullanır: sık geçen karakter dizileri sözlükte tek kayıt olur, nadir olanlar parçalanır. `water` kelimesinin tek token, nadir bir özel adın birkaç token olmasının nedeni budur. Sözlükler model nesilleri arasında değişir. Anthropic'in dokümantasyonuna göre Claude 4.7 ve sonrası modeller yeni bir tokenizer kullanıyor ve aynı metin için yaklaşık yüzde 30 daha fazla token üretiyor; bütçe yaparken eski bir tahmini yeniden kullanmadan önce mutlaka yeniden sayın.

**Kendiniz sayın (yalnızca OpenAI kodlamaları).** `pip install tiktoken` ile kurun, sonra şunu çalıştırın:

```python
import tiktoken

enc = tiktoken.get_encoding("o200k_base")  # modelinizin kodlamasını tiktoken README'sinden kontrol edin
samples = {
    "en": "Where is the nearest train station?",
    "tr": "En yakın tren istasyonu nerede?",   # kendi metninizle değiştirin
    "kod": "def add(a, b):\n    return a + b",
}
for name, text in samples.items():
    print(name, len(text), "karakter ->", len(enc.encode(text)), "token")
```

Bu betik Claude ya da Gemini token'larını saymaz; onlar için aşağıdaki sağlayıcı uç noktalarını kullanın. Örnek cümlelerimizi değil, kendi gerçek istemlerinizi ölçün. Türkçe metinde karakter başına token oranının İngilizceden yüksek çıkması beklenir; ama oran modele göre değiştiği için sabit bir çarpan vermiyoruz.

**Maliyet hesabı (varsayımlar açık).** Bir sohbetin 1.000 token'lık bir sistem istemiyle başladığını ve her turun (mesajınız artı cevap) 500 token eklediğini varsayalım; önbellek yok. *n*. tur yaklaşık 1.000 + 500 x (n - 1) girdi token'ı gönderir. 10 turda, sohbetin kendisi yaklaşık 6.000 token'da bitse bile yaklaşık 32.500 girdi token'ı için ücretlendirilirsiniz. Maliyet formülü: `(girdi x girdi_fiyatı + çıktı x çıktı_fiyatı) / 1.000.000`; fiyatları sağlayıcınızın fiyat sayfasındaki milyon token başına değerlerden alın.

**Dikkat edilecek hata biçimleri:**

- Türkçe, Portekizce, kod ya da JSON için sözcük sayısından token tahmin etmek; oran kayar.
- Gizli girdiyi unutmak (özellikle [ajanlarda](https://aistepguide.com/tr/guides/yapay-zeka-ajanlari/) her turda geri gelen araç çıktıları): araç tanımları, sistem istemleri, getirilen belgeler.
- Muhakeme (reasoning) token'larının çıktı sayılabileceğini unutmak.
- Çıktı sınırını düşük tutup cevabın cümle ortasında kesilmesi.
- Token sayısını kesin sanmak. Anthropic kendi sayısına "tahmin" diyor.

**Bu öneriler ne zaman geçerli değil?** Sabit ücretli bir sohbet uygulaması kullanıyor ve hiç limite takılmıyorsanız token saymak zamanınıza değmez. Dört karakter kuralı da İngilizce odaklıdır; Türkçe için ölçün.

## Önemli çıkarımlar

- Token, İngilizce için kabaca dört karakterlik küçük bir metin parçasıdır.
- Hem girdi hem çıktı sayılır ve genellikle ikisi de faturalanır.
- Bağlam pencereleri token ile ölçülür; bu yüzden token, modelin bir seferde ne kadarını "hatırlayabileceğini" sınırlar.
- Dil, kod ve biçimlendirme sayıyı değiştirir; önemli olduğunda gerçek bir sayaç kullanın.
- Kısa ve odaklı istemler, yeni sohbetler ve önbellekleme en kolay tasarruf yollarıdır.

Tek sayfalık bir hatırlatıcı mı istiyorsunuz? Aşağıdaki ücretsiz [token hızlı rehberini](https://aistepguide.com/tr/resources/token-hizli-rehber/) indirip klavyenizin yanında tutabilirsiniz.

**Kaynaklar (kontrol: 2026-12-02)**

- [OpenAI: What are tokens and how to count them](https://help.openai.com/en/articles/4936856-what-are-tokens-and-how-to-count-them)
- [OpenAI tiktoken, GitHub](https://github.com/openai/tiktoken)
- [Anthropic: Token counting](https://platform.claude.com/docs/en/build-with-claude/token-counting)
- [Anthropic: Context windows](https://platform.claude.com/docs/en/build-with-claude/context-windows)
- [Google Gemini API: Tokens](https://aistudio.google.com/docs/tokens)

## Sık sorulan sorular

### 1.000 sözcükte kaç token vardır?

Sıradan İngilizce için, token başına sözcüğün dörtte üçü kuralına göre yaklaşık 1.300 ile 1.400 token. Başka diller ve kod daha yüksek sayılar üretebilir; kesin rakam için sağlayıcınızın sayacını kullanın.

### Boşluklar ve noktalama işaretleri de token olarak sayılır mı?

Evet, tokenizer'ın işlediği metnin parçasıdırlar. Boşluk genellikle kendisinden sonra gelen sözcüğe eklenir; noktalama işaretleri ise çoğu zaman ayrı birer token olur.

### Görseller ve dosyalar da token harcar mı?

Çoğu modern model görsel, PDF ve benzeri dosyaları kabul eder ve bunlar da token'a dönüştürülür. Miktar dosya türüne, boyutuna ve sağlayıcının kurallarına bağlıdır; modelinizin dokümantasyonuna bakın.

### Aynı metin neden farklı araçlarda farklı token sayısı verir?

Her model ailesinin kendi sözcük dağarcığına sahip kendi tokenizer'ı vardır. Farklı sözlükler aynı metni farklı biçimlerde böler; bu yüzden sayılar farklı çıkar.

### Bir sohbet uygulamasında token kullanımını görebilir miyim?

Bazı uygulamalar kullanımı gösterir ya da konuşma uzadığında uyarır. Sizinki göstermiyorsa dört karakter kuralıyla tahmin edin ya da metninizi sağlayıcının token sayacına yapıştırın.

---
AI Step Guide · https://aistepguide.com/tr/guides/yapay-zeka-token-nedir/
