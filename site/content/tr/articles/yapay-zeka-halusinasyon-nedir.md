---
id: hallucination
title: Yapay Zeka Halüsinasyonu Nedir? Modeller Neden Uydurur?
description: Yapay zeka halüsinasyonu nedir, neden olur, risk nerede yüksektir ve uydurma yanıtları yakalayıp azaltmanıza yardım eden alışkanlıklar.
date: 2026-11-27
order: 10
resource: hallucination
related: rag, prompts, tokens
value: A stakes-based decision table, a quote-verification snippet and a 10-question probe set that turn hallucination advice into a routine you can run today.
verified: 2026-12-02
sources: Survey of Hallucination in Natural Language Generation (Ji ve ark.)|https://arxiv.org/abs/2202.03629;;Calibrated Language Models Must Hallucinate (Kalai ve Vempala)|https://arxiv.org/abs/2311.14648;;Reduce hallucinations (Anthropic dokümanları)|https://platform.claude.com/docs/en/test-and-evaluate/strengthen-guardrails/reduce-hallucinations;;OWASP Top 10 for LLM Applications|https://genai.owasp.org/llm-top-10/;;NIST AI Risk Management Framework|https://www.nist.gov/itl/ai-risk-management-framework
---

Bir yapay zeka asistanından kaynak istiyorsunuz ve size yazar, dergi ve yıl içeren derli toplu bir atıf veriyor. Aratıyorsunuz ve makale yok. İşte bu bir **halüsinasyon**: akıcı ve kendinden emin duran ama yanlış, desteksiz veya uydurma çıktı. Araştırmacılar bunu yıllardır inceliyor; örneğin [doğal dil üretiminde halüsinasyon taraması](https://arxiv.org/abs/2202.03629) bunlardan biri. Yapay zekayı önemli bir iş için kullanıyorsanız anlamanız gereken en önemli sınırlardan biri.

İyi haber şu: **yapay zeka halüsinasyonu** rastgele bir sihir değil. Belirli örüntüleri izler ve birkaç alışkanlık çoğunu yakalamanızı sağlar. Bu rehber ne olup bittiğini sade bir dille açıklıyor ve halüsinasyonları tespit etmek ile azaltmak için pratik bir rutin sunuyor.

## Yapay zeka halüsinasyonu nedir?

Halüsinasyon, gerçeğe veya sizin verdiğiniz materyale dayanmayan ama sanki doğruymuş gibi sunulan yanıttır. Yaygın biçimleri:

- uydurulmuş bir bilgi, tarih veya isim
- sahte ya da yanlış bir atıf, bağlantı veya alıntı
- yazılımda var olmayan bir fonksiyon, ayar veya komut
- bir belgenin söylemediği bir şeyi söylüyormuş gibi gösteren kendinden emin özet
- modelin bilemeyeceği bir olay hakkında iddia

Halüsinasyonlar insan anlamında yalan değildir. Modelin kandırma niyeti yoktur. Sadece doğru görünen bir metin üretmiştir.

Halüsinasyon günlük kullanımda şöyle karşınıza çıkabilir: var olmayan bir yasa maddesine atıf yapılır, gerçekte yayımlanmamış bir kitabın özeti sunulur ya da bir yazılım kütüphanesinde hiç bulunmayan bir fonksiyon önerilir. Hepsinde ortak olan, yanıtın ikna edici görünmesidir.

## Halüsinasyonlar neden olur?

Kavramsal düzeyde bir dil modeli, sonraki metnin ne olması muhtemel olduğunu tahmin etmek üzere eğitilir. Devasa miktarda metinden dil örüntülerini ve çok sayıda genel bilgiyi öğrenir. Ancak temel işi **doğru** metni denetlemek değil, **makul** metin üretmektir.

Bunun birkaç sonucu var:

- **Akıcılık kanıt değildir.** Düzgün bir cümle yanlış olabilir. Model iyi bildiği gerçekler için de yarım hatırladığı gerçekler için de aynı özgüvenli üslubu kullanır.
- **Boşluklar doldurulur.** Model bilgiye sahip değilse bile bir yanıt kalıbına uyan bir şey üretebilir; örneğin atıf gibi görünen bir atıf.
- **Bilgi sıkıştırılmıştır.** Eğitim, düzenli bir gerçekler veritabanı saklamaz. Nadir ayrıntılar bulanık olabilir ya da eksik kalır.
- **Bilginin bir kesim tarihi vardır.** Model, arama yapamıyorsa veya siz bilgiyi vermiyorsanız son olaylardan haberdar olmayabilir.
- **Yönlendirici sorular uydurmaya iter.** "X'in 2019'daki Y raporu ne diyordu?" diye sorarsanız model raporun var olduğunu varsayıp ayrıntıları doldurabilir.

Bunların hiçbiri modellerin işe yaramaz olduğu anlamına gelmez. Özellikle riskin yüksek olduğu yerlerde çıktıyı **doğrulanacak bir taslak** olarak görmeniz gerektiği anlamına gelir.

## Risk nerede daha yüksek?

Halüsinasyon her yerde eşit olasılıkta değildir. Şunlarda ekstra dikkatli olun:

| Yüksek riskli alan | Neden? |
| --- | --- |
| Az bilinen gerçekler | Eğitim materyali az, model tahmin ediyor |
| Sayılar, istatistikler ve tarihler | Makul ama yanlış değerler üretmek kolay |
| Atıflar, bağlantılar ve alıntılar | Biçimi taklit etmek kolay, gerçek olması şart değil |
| Son olaylar | Bilgi güncel olmayabilir |
| Niş teknik ayrıntılar | Tam isimler, parametreler ve sürümler kolayca bulanıklaşır |
| Hukuki, tıbbi ve finansal ayrıntılar | Hatalar gerçek zarar verebilir |
| Uzun, çok adımlı akıl yürütme | Erken küçük hatalar sona taşınır |

Riski daha düşük (ama asla sıfır olmayan) işler arasında sizin verdiğiniz metni yeniden yazmak, beyin fırtınası, biçimlendirme ve yaygın bilinen kavramları açıklamak vardır.

Ayrıca halüsinasyonun her zaman büyük bir yanlış olarak gelmediğini unutmayın. Çoğu zaman doğru bir cümlenin içine sıkışmış küçük bir ayrıntıdır: yanlış bir yıl, biraz değiştirilmiş bir isim ya da var olan bir kitaba yakıştırılmış var olmayan bir bölüm. Bu yüzden yalnızca genel anlama değil, ayrıntılara da bakmak gerekir.

## Halüsinasyonlar nasıl tespit edilir?

Bu alışkanlıkları rutininize ekleyin:

1. **Ayrıntılara bakın.** İsimler, sayılar, tarihler, alıntılar ve bağlantılar ilk kontrol edilecek iddialardır.
2. **Atıfları kendiniz doğrulayın.** Başlığı ve yazarı bir kütüphanede, veritabanında veya yayıncının sitesinde arayın. Bulamazsanız gerçek olmadığını varsayın.
3. **Bağlantıları açın.** Sayfanın var olduğunu ve yanıtın iddia ettiği şeyi gerçekten söylediğini kontrol edin.
4. **İkinci bir kaynakla çapraz kontrol yapın.** Güvenilir bir referans, resmî belge veya uzman kullanın.
5. **Modelden dayanağını göstermesini isteyin.** "Metnin hangi kısmı bunu destekliyor?" sorusu desteksiz bir iddiayı açığa çıkarabilir.
6. **Soruyu farklı biçimde yeniden sorun.** Yanıt denemeler arasında değişiyorsa belirsiz sayın.
7. **Fazla kusursuz yanıtlardan şüphelenin.** Belirsiz veya az bilinen bir soruya verilen derli toplu bir yanıt şüpheyi hak eder.

Yazdırılabilir bir rutin için bu rehberin sonundaki ücretsiz doğrulama kontrol listesini kullanın.

## Halüsinasyonlar nasıl azaltılır?

Tamamen ortadan kaldıramazsınız ama olasılığı düşürebilirsiniz.

### Modele kaynak metni verin

En güçlü teknik, materyali sağlamak ve modelden **yalnızca ondan** yanıt vermesini istemektir. Örneğin:

```
Yalnızca <document> etiketleri arasındaki metni kullanarak yanıt ver.
Yanıt metinde yoksa "Belgede bulunamadı." de.
Kullandığın cümleyi alıntıla.

<document>
...metni buraya yapıştırın...
</document>
```

Kaynak yapıştırılamayacak kadar büyükse **bilgi getirmeyle güçlendirilmiş üretim** (retrieval-augmented generation) adlı bir teknik ilgili bölümleri otomatik getirir. [Yeni başlayanlar için RAG](@guide:rag) rehberimiz bunu anlatıyor.

### Belirsizliği ve "bilmiyorum" deme iznini isteyin

Modeller yardımcı olmaya çalışarak hep yanıt verme eğilimindedir. Bunu değiştirebilirsiniz:

- "Emin değilsen bunu söyle ve neyin belirsiz olduğunu açıkla."
- "Emin olduklarınla tahmin ettiklerini ayır."
- "Kaynak uydurma. Gerçek bir kaynak söyleyemiyorsan bunu belirt."

Bu, modeli kusursuz yapmaz ama zorunlu tahmini azaltır.

### Görevi daraltın

Belirsiz istemler dolguya yol açar. [Daha iyi istem yazma](@guide:prompts) rehberimizde anlatıldığı gibi net ve özel istekler yardımcı olur. Uzun işleri adımlara bölün ve her adımı kontrol edin.

### Arama yapan araçları kullanın

Bazı asistanlar web'de arama yapabilir veya dosya açabilir. Bu yanıtlar daha iyi temellendirilebilir, ancak yine kontrol edin: model bir sayfayı yanlış okuyabilir veya fazla özetleyebilir. Kaynaklarını gösteren yanıtları tercih edin ve o kaynakları açın.

### Doğrulamayı riske göre ayarlayın

Sıradan bir fikir üretme çok az kontrol gerektirir. Tıbbi, hukuki, finansal veya yayımlanacak bir iddia tam doğrulama ve çoğu zaman nitelikli bir insan gerektirir.

Burada amaç her cümleyi kuşkuyla okumak değil, önemli olanları seçmek ve onlara zaman ayırmaktır. Riskin düşük olduğu yerde hızlı, yüksek olduğu yerde yavaş ve titiz olmak, hem zamanınızı hem de güvenilirliğinizi korur.

## Hızlı bir doğrulama iş akışı

1. Kontrol edilebilecek her iddiayı işaretleyin: isimler, sayılar, tarihler, alıntılar, bağlantılar.
2. Her birini **kontrol edildi**, **kontrol edilmedi** veya **çıkarıldı** olarak etiketleyin.
3. Birincil veya yetkili bir kaynakla doğrulayın.
4. Doğrulayamadığınız her şeyi temkinli bir ifadeyle değiştirin veya silin.
5. Kullandığınız kaynakların notunu tutun.

Bu rutin birkaç kez uygulandığında doğal bir refleks olur. Zamanla hangi tür iddiaların sizin alanınızda sık hata ürettiğini de öğrenir ve kontrolünüzü oraya yoğunlaştırırsınız.

Çalışma ortamınızda birden fazla kişi yapay zeka kullanıyorsa, bu doğrulama adımlarını ortak bir kural olarak yazmak faydalıdır. Böylece "kim neyi kontrol etti" sorusu belirsiz kalmaz ve hatalı bir bilgi bir raporun ya da müşteri yazışmasının içine sessizce girmez.

## Derinlemesine: taban neden sıfır değil ve onunla nasıl çalışılır

[Kalai ve Vempala](https://arxiv.org/abs/2311.14648) tarafından ortaya konan kuramsal bir sonuç, istatistiksel olarak kalibre edilmiş bir dil modelinin, eğitim verisinden türetilemeyen "keyfi" olgularda, bu olguların eğitimde yalnızca bir kez görünme oranına yakın bir sıklıkta halüsinasyon görmek zorunda olduğunu savunur. Sade söyleyelim: **tek seferlik olgular (küçük bir şirketin kuruluş tarihi, ikinci planda bir makalenin sayfa numarası) tahminin yapıya gömülü olduğu yerlerdir.** Bunu bir ölçüm değil, temkin gerekçesi olarak alın; hiçbir ürünün ölçümü değildir.

### Tekniği riske göre seçin

| Durum | Asgari rutin | Takas |
| --- | --- | --- |
| Fikir üretme, kendi metninizi yeniden yazma | Göz gezdirme | Hızlı, düşük koruma |
| İç not için olgular | Her kaynağı açın, sayıları örnekleyerek kontrol edin | Sayfa başına dakikalar |
| Uzun bir belge hakkında cevaplar | Önce alıntı isteyen istem artı dize kontrolü (aşağıda) | Daha uzun istemler, daha çok token |
| Yayımlanacak, hukuki, tıbbi, finansal | Birincil kaynak artı nitelikli bir insan | En yavaşı, tek güvenli yol |

Anthropic'in kendi [halüsinasyon rehberi](https://platform.claude.com/docs/en/test-and-evaluate/strengthen-guardrails/reduce-hallucinations) aynı temel hamleleri sıralar: "bilmiyorum" demeye izin vermek, önce kelimesi kelimesine alıntı çıkarmak ve her iddiayı bir alıntıya dayandırmak; bunların halüsinasyonu azalttığını ama ortadan kaldırmadığını da belirtir.

### Hissi değil, alıntıyı doğrulayın

Model "alıntı" da uydurabilir. Belgeden alıntı istediyseniz bunların gerçekten var olup olmadığını kontrol edin. Bu küçük betik (düz Python, kütüphanesiz), metninizde olmayan alıntıları işaretler:

```python
# Yer tutucular: document.txt dosyasını ve quotes listesini değiştirin.
document = open("document.txt", encoding="utf-8").read()
norm = lambda t: " ".join(t.split()).lower()   # boşluk ve harf büyüklüğünü yok say

quotes = [
    "yapay zeka cevabındaki 1. alıntıyı yapıştırın",
    "yapay zeka cevabındaki 2. alıntıyı yapıştırın",
]
for q in quotes:
    status = "BULUNDU" if norm(q) in norm(document) else "BULUNAMADI - uydurma say"
    print(f"{status}: {q[:60]}")
```

Not: `lower()` Türkçede "I" ve "İ" harflerini kusursuz eşlemez; Türkçe alıntılarda büyük-küçük harf farkından yanlış "bulunamadı" çıkarsa, karşılaştırmayı harf büyüklüğünü yok saymadan yapın ve eşleşmeyen satırı elle kontrol edin.

### Kendi alanınız için 10 soruluk sınama seti

Cevabını zaten bildiğiniz on soru yazın: dört yaygın olgu, üç az bilinen olgu, ikisi yanlış öncüllü ("X'in 2019'daki raporu ne diyordu?" ama böyle bir rapor yok) ve biri atıf isteyen. Kullandığınız asistanda çalıştırın, doğru, yanlış ve "bilmediğini kabul etti" sonuçlarını kaydedin, model değiştiğinde yineleyin. Bu sizin kendi ölçümünüzdür; başkasının puanına gerek yoktur. Yoğun kullanım için [güvenli yapay zeka alışkanlıkları](@guide:safety) ve uzun belgeleri etkileyen [bağlam penceresi](@guide:context) sınırlarına bakın.

### Sık görülen hata biçimleri

- Bir atıfa DOI benzeri biçimi var diye güvenmek.
- "Emin misin?" diye sorup yeni cevabı doğrulanmış saymak.
- Dev bir belge yapıştırıp her bölümün eşit kullanıldığını varsaymak.
- Uzun bir cevapta yalnızca ilk iddiayı kontrol etmek.

**Bu öneriler ne zaman geçerli değil?** Yaratıcı yazıda, kurguda ve fikir üretmede "uydurma" içerik amacın kendisidir; doğrulamanın anlamı yoktur. Belirleyici bir denetleyicisi olan işlerde (testli kod, yeniden hesaplayabileceğiniz matematik) elle rutin yerine denetleyiciyi çalıştırın.

## Önemli çıkarımlar

- Halüsinasyon, akıcı ve kendinden emin ama yanlış veya desteksiz çıktıdır.
- Modeller makul metin tahmin eder; bu yüzden boşlukları uydurma ayrıntılarla doldurabilir.
- Risk; az bilinen gerçeklerde, sayılarda, atıflarda ve son olaylarda artar.
- Ayrıntıları kontrol edin, kaynakları açın, önemli iddiaları çapraz doğrulayın.
- Kaynak metin vererek, "bilmiyorum" demeye izin vererek, görevi daraltarak ve riske göre doğrulayarak azaltın.

Yazdırılabilir sürüm mü istiyorsunuz? Aşağıdaki ücretsiz [yapay zeka doğrulama kontrol listesini](@res:hallucination) indirin.

**Kaynaklar (kontrol: 2026-12-02)**

- [Survey of Hallucination in Natural Language Generation, Ji ve ark.](https://arxiv.org/abs/2202.03629)
- [Calibrated Language Models Must Hallucinate, Kalai ve Vempala](https://arxiv.org/abs/2311.14648)
- [Reduce hallucinations, Anthropic dokümanları](https://platform.claude.com/docs/en/test-and-evaluate/strengthen-guardrails/reduce-hallucinations)
- [OWASP Top 10 for LLM Applications (LLM09 Misinformation)](https://genai.owasp.org/llm-top-10/)
- [NIST AI Risk Management Framework](https://www.nist.gov/itl/ai-risk-management-framework)

## Sık sorulan sorular

### Halüsinasyon, yapay zekanın yalan söylediği anlamına mı gelir?

Hayır. Yalan söylemek niyet gerektirir. Model örüntülere uyan metin üretir ve bazen bu metin yanlıştır. Yine de size etkisi benzerdir; bu yüzden doğrulama önemlidir.

### Yeni modeller halüsinasyonu tamamen ortadan kaldıracak mı?

Sağlayıcılar halüsinasyonları azaltmak için çalışıyor, ama sorunun bittiğini varsaymak akıllıca değil. Her modelin hata yapabileceğini varsayın ve bilinen sınırlamalar için güncel belgelerine bakın.

### "Emin misin?" diye sormak yanlış yanıtı düzeltir mi?

Güvenilir biçimde değil. Model doğru bir yanıtı değiştirebilir veya yanlış olanı savunabilir. Daha iyisi, kaynak metninizden ilgili bölümü alıntılamasını istemek veya iddiayı bağımsız bir kaynakla kontrol etmektir.

### Web araması kullanmak halüsinasyondan kaçınmak için yeterli mi?

Yardımcı olur ama garanti değildir. Asistan bir sayfayı yanlış okuyabilir ya da iddiayı desteklemeyen bir kaynağı gösterebilir. Kaynakları açın ve ilgili bölümü okuyun.

### Kendi belgelerimin özetleri için yapay zekaya güvenebilir miyim?

Sizin verdiğiniz metnin özeti, bellekten yanıt vermeye göre genelde daha düşük risklidir, ancak yine de nüans kaçırma veya ayrıntı ekleme gibi hatalar olur. Ana noktaları orijinalle karşılaştırarak kontrol edin.
