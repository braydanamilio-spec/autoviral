---
id: tokens
title: "Yapay Zeka Token'ları Açıklandı: Mitler, Gerçekler ve Nasıl Sayılır"
description: "Yapay zeka token'ı nedir, nasıl tahmin edilir (yaklaşık 4 karakter ya da 0,75 sözcük) ve sohbetleri pahalılaştıran altı mit; örnekli sayımlarla."
date: 2026-11-18
updated: 2026-12-02
verified: 2026-12-02
format: myth-fact
tags: token | bağlam penceresi | maliyet | prompt caching | sayım
value: "Her biri tekrarlayabileceğiniz örnekli bir sayımla gelen altı yaygın token miti ve on maddelik bir tasarruf kontrol listesi."
image: /img/resources/tokens-cheat-sheet.svg
image_alt: "Bir sohbetin üç turunda girdi token'larının 3.050'den 3.750'ye çıktığını ve İngilizce için token pratik kuralını gösteren çubuk grafik."
---

Bir arkadaşınız üç sayfalık bir raporu sohbete yapıştırıyor ve üç kısa soru soruyor. Birkaç yüz token harcadığını sanıyor. Pek çok sohbet kurulumunda yaklaşık 10.200 girdi token'ı göndermiştir, çünkü her tur raporu yeniden taşıdı. Aşağıdaki sayılar, varsayımları belirtilmiş bir örnektir; herhangi bir ürünün ölçümü değildir.

![Girdi token'ları bir sohbetin her turunda büyür|Örnek: 3.000 token'lık bir rapor ve üç kısa soru. Çizimdir, ölçüm değil.](/img/resources/tokens-cheat-sheet.svg)

Bu sayfa token'larla ilgili altı mitten geçer. Her birinde gerçek, tekrarlayabileceğiniz bir sayım ve kendi başınıza nasıl kontrol edeceğiniz var. Sonda yazdırılabilir bir kontrol listesi bulunur.

## Önce token nedir

Token, modelin okuduğu ya da yazdığı bir metin parçasıdır. Bütün bir sözcük, sözcüğün bir kısmı, bir noktalama işareti ya da bir parça kod olabilir. Tokenizer denen bir program, model görmeden önce metninizi bu parçalara böler. Bunun nereye oturduğu için [sade dille LLM rehberimize](@guide:llm-explained) bakın.

Sıradan İngilizce için planlamaya yetecek kaba bir kural var:

| Öğe | Yaklaşık token |
| --- | --- |
| 1 token | yaklaşık 4 karakter ya da 0,75 sözcük |
| 100 sözcük | 130 ile 140 arası |
| 1 sayfa (500 sözcük) | 650 ile 700 arası |
| 1.000 sözcük | 1.300 ile 1.400 arası |

Bunlar tahmindir. Kesin sayılar modele bağlıdır, çünkü her model ailesinin kendi tokenizer'ı vardır.

## Mit 1: "Token bir sözcüktür"

**Gerçek:** Token çoğu zaman sözcükten küçük ya da büyüktür. Yaygın kısa sözcükler genellikle tek token'dır. Uzun ya da nadir sözcükler birkaç parçaya bölünür. Sayılar, emoji ve kod çoğu zaman çok bölünür.

**Sayın:** 1.000 İngilizce sözcük alın. Token başına 0,75 sözcükle bölün: 1.000 / 0,75 = yaklaşık 1.333 token. Bu tabloyla uyuşuyor.

**Doğrulayın:** Kendi metninizi sağlayıcınızın token sayacına yapıştırın. Anthropic [token sayımını](https://docs.anthropic.com/en/docs/build-with-claude/token-counting) belgeliyor, OpenAI ise kendi modelleri için bir [tokenizer sayfası](https://platform.openai.com/tokenizer) sunuyor.

## Mit 2: "Yalnızca yazdığım sayılır"

**Gerçek:** İki taraf da sayılır: girdi token'ları (gönderdiğiniz) ve çıktı token'ları (modelin yazdığı). Sağlayıcılar bunları genellikle ayrı fiyatlandırır. Gerçek fiyatlar için sağlayıcınızın güncel fiyat sayfasına bakın.

**Sayın:** 500 sözcüklük bir özet gönderiyorsunuz (yaklaşık 675 token) ve 800 sözcüklük bir yanıt alıyorsunuz (yaklaşık 1.075 token). Bu tur toplamda yaklaşık 1.750 token kullandı ve yarıdan fazlası yanıttı.

**Doğrulayın:** Çoğu API, her çağrı için girdi ve çıktı sayılarını içeren bir kullanım alanı döndürür. Bir sohbet uygulamasında, varsa bir kullanım ya da bağlam göstergesine bakın.

## Mit 3: "Her yeni mesaj sıfırdan başlar"

**Gerçek:** Modelin çağrılar arasında belleği yoktur. Bir konuşmayı sürdürmek için uygulama önceki mesajları yeniden gönderir. Bu yüzden her tur bir öncekinden daha büyük olma eğilimindedir.

**Uygulamalı örnek (bizim varsayımlarımız):** 3.000 token'lık bir rapor. Her soru 50 token. Her yanıt 300 token. Uygulama her turda her şeyi yeniden gönderiyor ve geçmişi kısaltmıyor.

| Tur | Ne gönderiliyor | Girdi token'ları | Çıktı |
| --- | --- | --- | --- |
| 1 | rapor + soru | 3.050 | 300 |
| 2 | 1. tur (girdi + yanıt) + yeni soru | 3.400 | 300 |
| 3 | 2. tur (girdi + yanıt) + yeni soru | 3.750 | 300 |
| Toplam | | 10.200 | 900 |

Yalnızca ihtiyacınız olan bölümle (diyelim 500 token) yeni bir sohbet başlatsaydınız, üç tur çok daha ucuza gelirdi. Bazı uygulamalar eski mesajları kırpar ya da sıkıştırır, bu yüzden gerçek toplamlarınız farklı olabilir.

**Doğrulayın:** API'yi iki kez çağırıp bildirilen girdi sayılarını karşılaştırın ya da uygulamanızda varsa bağlam göstergesini izleyin.

## Mit 4: "Bağlam penceresi büyükse doldurmalıyım"

**Gerçek:** Bağlam penceresi, bir modelin tek bir konuşmada işleyebileceği azami miktardır; girdi ve çıktı birlikte. Bir sınırdır, hedef değil. Daha dolu bir pencere daha pahalıdır ve daha yavaştır; ilgili pasaj geri kalanın arasında kaybolabilir. Anthropic'in [bağlam pencereleri belgeleri](https://platform.claude.com/docs/en/build-with-claude/context-windows) pencereyi neyin doldurduğunu açıklar. [Bağlam penceresi rehberimiz](@guide:context) pratik tarafı ele alır.

**Sayın:** Pencerenizin 200.000 token olduğunu varsayın. Sayfa başına yaklaşık 650 token ile 600 sayfalık bir kitap yaklaşık 390.000 token eder. Sığmaz. 10 sayfalık bir bölüm (yaklaşık 6.500 token) rahatça sığar ve genellikle daha keskin bir yanıt verir.

**Doğrulayın:** Yanıtı uzun bir yapıştırmanın ortasında olan bir soru sorun ve modelin bulup bulmadığına bakın. Sonra yalnızca ilgili kısımla tekrarlayın.

## Mit 5: "Diğer diller ve kod aynı maliyete gelir"

**Gerçek:** 4 karakter kuralı İngilizce düz yazı içindir. Birçok başka dil, kaynak kodu, JSON ve tablolar aynı anlam için genellikle daha çok token ister. Farkın büyüklüğü tokenizer'a bağlıdır, bu yüzden sabit bir çarpan vermiyoruz.

**Sayın:** Tahmin etmeyin. Aynı paragrafı iki dilde alın ve ikisini de sayaçtan geçirin. Toplamları karşılaştırın.

**Doğrulayın:** İş büyükse ya da tekrarlanıyorsa her zaman kendi gerçek verinizi sayın.

## Mit 6: "Akıl yürütme ve araçlar bedava"

**Gerçek:** Bazı modeller, görünen yanıttan önce iç akıl yürütmeye token harcar. Araç çağrıları ve sonuçları da bağlama girer. Kullandığınız model için bunların nasıl faturalandığını ve sayıldığını görmek için sağlayıcınızın belgelerine bakın.

**Sayın:** Bir arama aracını beş kez çağıran, her sonucu yaklaşık 800 token olan bir ajan, daha bir şey yazmadan yaklaşık 4.000 token ekler. Döngülerin nasıl büyüdüğü için [yapay zeka ajanları rehberimize](@guide:agents) bakın.

**Doğrulayın:** Araç kullanan bir çalıştırmadan sonra yalnızca görünen metni değil, kullanım alanlarını okuyun.

## Sık yapılan hatalar

- Yalnızca görünen yanıttan tahmin yapıp yeniden gönderilen geçmişi unutmak.
- Bir bölüm yeterliyken belgenin tamamını yapıştırmak.
- Bir sohbeti, birbiriyle ilgisiz konular boyunca günlerce açık tutmak.
- 4 karakter kuralına kod, tablo ya da İngilizce olmayan metin için güvenmek.
- Token'ları, istemin modelin ihtiyaç duyduğu bağlamı kaybedeceği kadar sert kısmak. Daha az token her zaman daha iyi değildir; daha az ve daha iyi token daha iyidir.

## Derine inin

**Tokenizer'lar farklıdır.** Aynı metin farklı modellerde farklı sayılar verir, bu yüzden bir tokenizer'a göre kurulan bütçe başka birinde sapabilir. Çağıracağınız modelin tokenizer'ıyla sayın.

**Önbellekleme, tekrarlanan girdinin fiyatını değiştirir.** Her çağrıda aynı uzun yönergeleri ya da belgeyi gönderiyorsanız, [prompt caching](@guide:caching) tekrarlanan kısmın maliyetini düşürebilir. Destek, asgari boyutlar ve süre sınırları sağlayıcıya göre değişir; güncel belgeleri okuyun. Bkz. [Anthropic'in prompt caching belgeleri](https://docs.anthropic.com/en/docs/build-with-claude/prompt-caching).

**Yapıştırmak yerine getirme.** Kaynak büyükse, [getirme (RAG)](@guide:rag) her soru için yalnızca önemli pasajları gönderir.

**Model seçimi.** Basit görevler için çoğu zaman daha küçük bir model yeter. [Model seçimi rehberimizde](@guide:choosing-an-ai-model) bir karar yöntemi var.

**Bu tavsiye ne zaman geçerli değil?** Sabit ücretli bir sohbet planı kullanıyor ve hiç API çağırmıyorsanız token başına ödemiyor olabilirsiniz. Bağlam sınırı ve hız yine de geçerlidir.

## Sık sorulan sorular

### 1.000 sözcük kaç token eder?

İngilizce düz yazı için yaklaşık 1.300 ile 1.400. Bunu tahmin sayın; önemli olduğunda sağlayıcınızın aracıyla sayın.

### Görmediğim token'lar için de ödüyor muyum?

Olabilir. Yeniden gönderilen geçmiş, sistem yönergeleri, araç sonuçları ve akıl yürütmenin hepsi sayılabilir. Sağlayıcınızın döndürdüğü kullanım alanlarına bakın.

### Daha kısa bir istem her zaman daha iyi yanıt verir mi?

Hayır. Tekrar eden ve ilgisiz metni çıkarın ama modelin bilemeyeceği olguları koruyun. [İstem alışkanlıkları rehberimiz](@guide:prompts) neyin tutulacağını gösterir.

### Uzun sohbetim zamanla neden kötüleşiyor?

Bağlam eski malzemeyle dolar ve önemli olgular kaybolabilir. Konuşmayı özetleyin, sonra özetle yeni bir sohbet başlatın.

### Token her modelde aynı mı?

Hayır. Her model ailesinin kendi tokenizer'ı ve kendi sayım kuralları vardır.

## Kaynaklar

Son doğrulama: 2026-12-02.

- [Anthropic: token counting](https://docs.anthropic.com/en/docs/build-with-claude/token-counting)
- [Anthropic: context windows](https://platform.claude.com/docs/en/build-with-claude/context-windows)
- [Anthropic: prompt caching](https://docs.anthropic.com/en/docs/build-with-claude/prompt-caching)
- [OpenAI: tokenizer tool](https://platform.openai.com/tokenizer)

## İlgili

- [Token nedir? Tam makale](@guide:tokens)
- [Bağlam penceresi açıklandı](@guide:context)
- [Prompt caching açıklandı](@guide:caching)
- [İstem incelemesi: kötüden iyiye](@res:prompts)
- [Yeni başlayanlar için RAG](@guide:rag)

## Yazdırılabilir kontrol listesi {#print}

### Token nedir

- [ ] Token bir metin parçasıdır: bir sözcük, sözcüğün bir kısmı, bir noktalama işareti ya da bir parça kod.
- [ ] Girdi token'ları (gönderdiklerim) ve çıktı token'ları (modelin yazdıkları) ikisi de sayılır.
- [ ] Bağlam penceresi = bir konuşmadaki azami token sayısı, girdi ve çıktı birlikte.

### Pratik kural (İngilizce metin)

- [ ] 1 token yaklaşık 4 karakter ya da 0,75 sözcüktür.
- [ ] 100 sözcük 130 ile 140 token; 1 sayfa (500 sözcük) 650 ile 700; 1.000 sözcük 1.300 ile 1.400 token eder.
- [ ] Diğer diller, kod ve yoğun biçimlendirilmiş veri genellikle daha fazlasını gerektirir; kesin sayılar için sağlayıcımın token sayacını kullanırım.

### Tasarruf

- [ ] Konu değiştiğinde yeni bir sohbet başlatırım.
- [ ] Belirli bir çıktı biçimi ve uzunluğu isterim.
- [ ] Belgenin yalnızca ilgili kısmını yapıştırırım.
- [ ] İmzaları, tekrarlanan başlıkları ve kalıp metni çıkardım.
- [ ] Uzun açıklamaları kısa bir madde listesiyle değiştirdim.
- [ ] Sağlayıcım destekliyorsa sabit yönergeleri prompt caching ile yeniden kullanırım.
- [ ] Basit görevler için daha küçük bir model kullanırım.
- [ ] Önemli ya da pahalı işler için gerçek token sayısını kontrol ettim.
- [ ] Akıl yürütmenin ve araç sonuçlarının token ekleyebileceğini biliyorum.
- [ ] Devam etmeden önce modelden uzun konuşmaları özetlemesini istedim.

### Unutmayın

- [ ] Daha az ve daha iyi token: odaklı bir istem genellikle daha ucuza gelir ve daha iyi yanıt verir.
