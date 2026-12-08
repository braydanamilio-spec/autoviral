---
id: tokens
title: Yapay Zeka Token Nedir? 6 Yanlış İnanış
description: Yapay zeka token nedir? Token hakkındaki altı yaygın yanlış inanışı, doğrusunu ve resmî kaynaklardaki kanıtı görün; kendi metninizi de ölçün.
date: 2026-11-18
order: 1
resource: tokens
related: context, caching, prompts
value: Doğrulanmış bir token sayma kodu, büyüyen sohbetler için adım adım maliyet hesabı ve birincil kaynak bağlantılarıyla bir hata biçimleri listesi ekler.
verified: 2026-12-04
code_test: run
updated: 2026-12-04
sources: OpenAI: What are tokens and how to count them|https://help.openai.com/en/articles/4936856-what-are-tokens-and-how-to-count-them;;OpenAI tiktoken|https://github.com/openai/tiktoken;;Anthropic: Token counting|https://platform.claude.com/docs/en/build-with-claude/token-counting;;Anthropic: Context windows|https://platform.claude.com/docs/en/build-with-claude/context-windows;;Google Gemini API: Tokens|https://aistudio.google.com/docs/tokens
format: myth-fact
quiz: Bir sohbet isteğinin token'ları arasında hangisi sayılır?|3|Yazdığınız mesajın yanı sıra önceki mesajlar, sistem talimatları, eklenen dosyalar, araç sonuçları ve cevabın kendisi de sayılır.|Yalnızca az önce yazdığınız mesaj|Yalnızca mesajınız ve cevap|Talimatlar, önceki mesajlar, dosyalar, araç sonuçları ve cevap;;İki satırlık bir cevap neden yine de pahalı olabilir?|1|Bazı modeller cevap vermeden önce muhakeme (thinking) token'ı harcar ve bunlar çıktıya sayılabilir.|Gizli muhakeme token'ları çıktı sayılabilir|Tokenizer satır başına ücret alır|Kısa cevaplar daha yüksek fiyattan faturalanır;;Tek bir token sayısına her sağlayıcı için güvenilebilir mi?|2|Hayır: her model ailesinin kendi tokenizer'ı ve sözlüğü vardır, bu yüzden aynı metin farklı sayı verir.|Evet, token standart bir birimdir|Hayır, her aile farklı böler|Yalnızca İngilizce metinde
opening: generic-you-situation
---

Uzun bir raporu sohbet penceresine yapıştırıyor, özet istiyor, kısa bir cevap alıyorsunuz ve işin ucuz geçtiğini varsayıyorsunuz. Sonra bir kullanım uyarısı, beklediğinizden yüksek bir API faturası ya da "maximum context length exceeded" hatası görüyorsunuz. Hiçbir şey bozulmadı. Siz sözcükle sayıyorsunuz, model ise **token** ile sayıyor.

Token, modelin okuyup yazdığı küçük bir metin parçasıdır; metni bu parçalara **tokenizer** (belirteçleyici) adlı bir program ayırır (bunun nereye oturduğunu [sade anlatımlı LLM rehberimizde](@guide:llm-explained) görebilirsiniz). Aşağıda kontrol etmeye değer altı yaygın varsayımı sıraladık. Her birinin ardından doğrusunu ve nereden kontrol edebileceğinizi yazdık.

## Token hakkında altı yanlış inanış

### Yanlış 1: "Bir token bir sözcüktür"

**Doğrusu.** Kısa ve yaygın sözcükler çoğu zaman tek token olur; uzun sözcükler, nadir özel adlar, sayılar ve noktalama birkaç token tutabilir. OpenAI'ın sıradan İngilizce için verdiği kaba kural, token başına yaklaşık dört karakter ya da sözcüğün yaklaşık dörtte üçüdür.

**Kanıt.** [OpenAI: What are tokens and how to count them](https://help.openai.com/en/articles/4936856-what-are-tokens-and-how-to-count-them) bu kuralı verir ve sayıların değişebileceğini söyler. Aşağıdaki boyutlar bu kuraldan çıkardığımız hesaptır, ölçüm değildir; yalnızca kaba tahmin olarak kullanın:

| İngilizce metin | Yaklaşık token |
| --- | --- |
| 100 sözcüklük bir paragraf | 130 ile 140 |
| 500 sözcüklük bir sayfa | 650 ile 700 |
| 5.000 sözcüklük bir makale | 6.500 ile 7.000 |

### Yanlış 2: "Token yalnızca benim yazdıklarımdır"

**Doğrusu.** Sayıma sistem talimatları, önceki mesajlar, eklediğiniz dosyalar, araç sonuçları ve modelin cevabı da girer. API'ler çoğunlukla girdiyi ve çıktıyı ayrı faturalar; çıktının token başı fiyatı genelde daha yüksektir.

**Kanıt.** Anthropic'in [bağlam pencereleri belgeleri](https://platform.claude.com/docs/en/build-with-claude/context-windows) pencereyi neyin doldurduğunu sıralar; sağlayıcınızın fiyat sayfasında da girdi ve çıktı oranları ayrı yazar. [Bağlam penceresinin](@guide:context) beklediğinizden hızlı dolmasının nedeni de budur.

### Yanlış 3: "Kısa cevap, küçük fatura demektir"

**Doğrusu.** Bazı modeller cevap vermeden önce iç muhakemeye (thinking) token harcar; bu token'lar çıktıya ve pencereye sayılabilir. İki satırlık bir cevabın arkasında epey gizli iş olabilir.

**Kanıt.** Yukarıdaki Anthropic sayfası, düşünme token'larının pencerede nasıl ele alındığını anlatır. Faturalama kuralları sağlayıcıya ve modele göre değiştiği için varsaymayın, kullandığınız modelin fiyat notlarını okuyun.

### Yanlış 4: "Her sağlayıcı aynı şekilde sayar"

**Doğrusu.** Her model ailesinin kendi tokenizer'ı ve sözlüğü vardır; aynı metin farklı sayı verir. Aynı ailenin nesilleri arasında da sözlük değişir.

**Kanıt.** Anthropic'in [token sayma sayfası](https://platform.claude.com/docs/en/build-with-claude/token-counting) Claude sayımlarını, açık kaynak [tiktoken](https://github.com/openai/tiktoken) OpenAI kodlamalarını kapsar; Google ise [Gemini token'larını](https://aistudio.google.com/docs/tokens) ayrıca belgeler. Anthropic'e göre Claude 4.7 ve sonrası yeni bir tokenizer kullanıyor ve aynı metin için yaklaşık yüzde 30 daha fazla token üretiyor; yani model yükseltmesinden sonra eski bir tahmin yanlış çıkabilir.

### Yanlış 5: "Diğer diller ve kod, İngilizce ile aynı maliyetlidir"

**Doğrusu.** Tokenizer'lar büyük metin koleksiyonlarından kurulur ve bunlarda genellikle İngilizce baskındır; bu yüzden Vietnamca ve diğer birçok dil çoğu zaman daha çok parçaya bölünür. Kod ve düzgün girintili JSON ise girinti, parantez, tırnak ve uzun adlarla token ekler. Güvenebileceğiniz tek bir çarpan yoktur.

**Kanıt.** Aynı anlama gelen 5 İngilizce ve Vietnamca cümle çifti yazdık ve tiktoken 0.14.0 ile saydık (2026-12-03). Toplamlar:

| Aynı 5 cümle | cl100k_base | o200k_base |
| --- | --- | --- |
| İngilizce | 53 | 53 |
| Vietnamca (NFC, olağan biçim) | 111 (2,09 kat) | 77 (1,45 kat) |
| Vietnamca (NFD, ayrı vurgu işaretleri) | 227 (4,28 kat) | 191 (3,60 kat) |

Cümleler ve betik [sitenin kaynak kodunda](https://github.com/braydanamilio-spec/autoviral/blob/main/scripts/measure_vi_tokens.py) var. Bu, yalnızca iki OpenAI kodlamasında yapılmış küçük bir örneklemdir; örnek olarak okuyun ve kendi metninizi ölçün (sonraki bölüm). Bir sayı olağandışı yüksek görünüyorsa `unicodedata.normalize("NFC", text)` ile NFC biçimine çevirmeyi deneyin.

### Yanlış 6: "Token sayısı kesindir"

**Doğrusu.** Sayaçlar planlama için çok işe yarar ama fatura tahmininde mükemmel değildir. Anthropic kendi sayısını tahmin olarak tanımlar; gerçek değer biraz farklı çıkabilir.

**Kanıt.** [Anthropic token sayma sayfası](https://platform.claude.com/docs/en/build-with-claude/token-counting) bunu açıkça söyler. Planlama için sayacı, gerçek rakam için her cevapla dönen kullanım alanlarını kullanın.

## Beş dakikada kendiniz deneyin

`pip install tiktoken` ile kurun, sonra kendi metninizle çalıştırın. Yalnızca OpenAI kodlamalarını sayar.

```python
import tiktoken

enc = tiktoken.get_encoding("o200k_base")  # ya da tiktoken.encoding_for_model("gpt-4o")
samples = {
    "en": "Where is the nearest train station?",
    "tr": "En yakın tren istasyonu nerede?",   # kendi metninizle değiştirin
    "kod": "def add(a, b):\n    return a + b",
}
for name, text in samples.items():
    print(name, len(text), "karakter ->", len(enc.encode(text)), "token")
```

Nasıl okunur: örneklerinizde token başına düşen karakter sayısını karşılaştırın. Türkçe ya da kod satırı İngilizce satırdan token başına daha az karakter veriyorsa, 5. yanlış inanışın o kodlama için doğru olduğunu kendi verinizle görmüş olursunuz. Claude ya da Gemini için yukarıdaki sağlayıcı uç noktalarını kullanın. Bizim örneklerimizi değil, gerçek istemlerinizi ölçün.

## Büyüyen bir sohbetin gerçek maliyeti

Varsayımları açık bir örnek alalım. 3.000 sözcüklük bir rapor yapıştırıyorsunuz; kural gereği yaklaşık 4.000 token. 50 sözcüklük talimatınız yaklaşık 70, 200 sözcüklük özet yaklaşık 270 token. İlk tur yaklaşık 4.070 girdi token'ı gönderir, yaklaşık 270 çıktı token'ı alır.

Aynı sohbette bir soru daha sorarsanız birçok uygulama önceki yazışmanın tamamını yeniden gönderir; yani siz tek harf yazmadan sonraki tur 4.300 token'ın üzerinde başlar. Yeni bir sohbet açmak ya da kendi yazdığınız kısa bir özetle devam etmek bu tekrarı önler. Aynı uzun talimatı her istekte gönderiyorsanız [istem önbellekleme](@guide:caching) tekrar eden kısmın fiyatını düşürebilir. Net ve odaklı istekler ([istem alışkanlıklarımız](@guide:prompts)) iki yönü de kısa tutar; [RAG](@guide:rag) ise raporun tamamı yerine yalnızca ilgili pasajları gönderir.

## Derine inin

**Sayım nasıl işler?** Çoğu tokenizer bayt çifti kodlaması (byte pair encoding) benzeri bir yöntem kullanır: sık geçen karakter dizileri sözlükte tek kayıt olur, nadir olanlar parçalanır. `water` kelimesinin tek token, alışılmadık bir özel adın birkaç token olmasının nedeni budur.

**Uzun sohbetin maliyeti (varsayımlar açık).** Sohbetin 1.000 token'lık bir sistem istemiyle başladığını, her turun (mesajınız artı cevap) 500 token eklediğini ve önbellek olmadığını varsayalım. *n*. tur yaklaşık 1.000 + 500 x (n - 1) girdi token'ı gönderir. (Bu sadeleştirme, gönderilen turdaki yeni mesajınızı hesaba katmaz.) 10 turda sohbet yaklaşık 6.000 token'da bitse bile yaklaşık 32.500 girdi token'ı için ücretlendirilirsiniz. Maliyet: `(girdi x girdi_fiyatı + çıktı x çıktı_fiyatı) / 1.000.000`; fiyatları sağlayıcınızın sayfasındaki milyon token başına değerlerden alın.

**Dikkat edilecek hata biçimleri:**

- Vietnamca, Portekizce, kod ya da JSON için sözcük sayısından token tahmin etmek.
- Gizli girdiyi unutmak: araç tanımları, sistem istemleri ve getirilen belgeler.
- Çıktı sınırını düşük tutup cevabın cümle ortasında kesilmesine yol açmak.
- Sağlayıcı tokenizer'ı değiştirdikten sonra eski tahmini kullanmak.

**Bu ne zaman geçerli değil?** Sabit ücretli bir sohbet uygulaması kullanıyor ve hiç limite takılmıyorsanız token saymak zamanınıza değmez. Dört karakter kuralı da İngilizce odaklıdır. Başka diller için ölçün.

## Önemli çıkarımlar

- Token, İngilizce için kabaca dört karakterlik bir metin parçasıdır; hiçbir zaman tam olarak bir sözcük değildir.
- Girdi de çıktı da sayılır ve genellikle ikisi de faturalanır.
- Dil, kod, biçimlendirme ve modelin tokenizer'ı sayıyı değiştirir; önemli olduğunda gerçek bir sayaç kullanın.
- Yeni sohbetler, odaklı istemler ve önbellekleme en kolay tasarruf yollarıdır.

Tek sayfalık bir hatırlatıcı mı istiyorsunuz? Aşağıdaki ücretsiz [token kopya kağıdını](@res:tokens) indirip klavyenizin yanında tutabilirsiniz.

*Güncelleme 2026-12-04: Vietnamca ölçümümüz eklendi, kaynaksız bir tahmin çıkarıldı.*

**Kaynaklar (2026-12-04'te kontrol edildi)**

- [OpenAI: What are tokens and how to count them](https://help.openai.com/en/articles/4936856-what-are-tokens-and-how-to-count-them)
- [OpenAI tiktoken, GitHub](https://github.com/openai/tiktoken)
- [Anthropic: Token counting](https://platform.claude.com/docs/en/build-with-claude/token-counting)
- [Anthropic: Context windows](https://platform.claude.com/docs/en/build-with-claude/context-windows)
- [Google Gemini API: Tokens](https://aistudio.google.com/docs/tokens)

## Sık sorulan sorular

### 1.000 sözcükte kaç token vardır?

Sıradan İngilizce için, token başına sözcüğün dörtte üçü kuralına göre yaklaşık 1.300 ile 1.400 token. Türkçe ve kod daha yüksek sayılar üretebilir; kesin rakam için sağlayıcınızın sayacını kullanın.

### Boşluklar ve noktalama işaretleri de token olarak sayılır mı?

Evet, tokenizer'ın işlediği metnin parçasıdırlar. Boşluk genellikle kendisinden sonra gelen sözcüğe eklenir; noktalama işaretleri ise çoğu zaman ayrı birer token olur.

### Görseller ve dosyalar da token harcar mı?

Çoğu modern model görsel, PDF ve benzeri dosyaları kabul eder ve bunlar da token'a dönüştürülür. Miktar dosya türüne, boyutuna ve sağlayıcının kurallarına bağlıdır; modelinizin belgelerine bakın.

### Aynı metin neden farklı araçlarda farklı token sayısı verir?

Her model ailesinin kendi sözlüğüne sahip kendi tokenizer'ı vardır. Farklı sözlükler aynı metni farklı böler; bu yüzden sayılar farklı çıkar.

### Bir sohbet uygulamasında token kullanımını görebilir miyim?

Bazı uygulamalar kullanımı gösterir ya da konuşma uzadığında uyarır. Sizinki göstermiyorsa dört karakter kuralıyla tahmin edin ya da metninizi sağlayıcının token sayacına yapıştırın.
