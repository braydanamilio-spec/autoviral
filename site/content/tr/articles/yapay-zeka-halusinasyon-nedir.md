---
id: hallucination
title: Yapay Zeka Halüsinasyonu: 7 Sık Hata ve Çözümleri
description: Yapay zeka halüsinasyonu nedir, neden olur, risk nerede yüksektir ve uydurma yanıtları yakalayıp azaltmanıza yardım eden alışkanlıklar.
date: 2026-11-27
order: 10
resource: hallucination
related: rag, prompts, tokens
value: Halüsinasyon önerilerini bugün uygulayabileceğiniz bir rutine çeviren riske göre karar tablosu, alıntı doğrulama kodu ve 10 soruluk sınama seti.
verified: 2026-12-02
format: mistakes
opening: generic-you-situation
sources: Survey of Hallucination in Natural Language Generation (Ji ve ark.)|https://arxiv.org/abs/2202.03629;;Calibrated Language Models Must Hallucinate (Kalai ve Vempala)|https://arxiv.org/abs/2311.14648;;Reduce hallucinations (Anthropic belgeleri)|https://platform.claude.com/docs/en/test-and-evaluate/strengthen-guardrails/reduce-hallucinations;;OWASP Top 10 for LLM Applications|https://genai.owasp.org/llm-top-10/;;NIST AI Risk Management Framework|https://www.nist.gov/itl/ai-risk-management-framework
---

Bir yapay zeka asistanından kaynak istiyorsunuz ve size yazar, dergi ve yıl içeren derli toplu bir atıf veriyor. Aratıyorsunuz ve makale yok. İşte bu bir **halüsinasyon**: akıcı ve kendinden emin duran ama yanlış, desteksiz veya uydurma çıktı. Araştırmacılar bunu yıllardır inceliyor; örneğin [doğal dil üretiminde halüsinasyon taraması](https://arxiv.org/abs/2202.03629) bunlardan biri. Modelin kandırma niyeti yoktur; yalnızca doğru görünen bir metin üretmiştir.

Halüsinasyonların bir deseni vardır, onlarla uğraşırken yapılan hataların da. Aşağıda insanların tekrar tekrar düştüğü yedi hata var. Her birinde ne olduğunu, neden olduğunu ve çözümü bulacaksınız.

## Doğru görünene dair hatalar (1-3)

### Hata 1: Akıcı olanı doğru sanmak

**Ne olur:** düzgün ve kendinden emin bir paragraf, kontrol edilmeden rapora kopyalanır.

**Neden:** dil modeli, olası sonraki metni tahmin etmek üzere eğitilir. Asıl işi **inandırıcı** metin üretmektir, **doğru** metni denetlemek değil; iyi bildiği bir olguyu da yarım hatırladığı bir olguyu da aynı kendinden emin tonla yazar. Bilgi düzgün bir veri tabanı olarak değil, sıkıştırılmış biçimde tutulduğundan nadir ayrıntılar bulanık ya da eksik olabilir; ayrıca bir bilgi kesim tarihi vardır.

**Çözüm:** her çıktıyı doğrulanacak bir taslak sayın. Önce taklit edilmesi en kolay iddialardan başlayın: isimler, sayılar, tarihler, alıntılar ve bağlantılar.

### Hata 2: Atıf gibi göründüğü için atfa güvenmek

**Ne olur:** makul bir yazarı, dergisi ve DOI benzeri biçimi var diye bir kaynağı tutarsınız.

**Neden:** atıfın *biçimi*, arkasında gerçek bir makale olmadan da kolayca taklit edilir. Model bilgiye sahip olmadığında boşluğu, bir cevabın kalıbına uyan bir şeyle doldurur.

**Çözüm:** başlığı ve yazarı bir kütüphanede, veri tabanında ya da yayıncının sitesinde aratın. Bulamıyorsanız gerçek değildir deyin. Her bağlantıyı açın ve iddiayı destekleyeceği söylenen bölümü okuyun.

### Hata 3: Yönlendirici sorular sormak

**Ne olur:** "X'in 2019'da Y hakkındaki raporu ne diyordu?" diye sorarsınız ve hiç var olmamış bir raporun ayrıntılı özetini alırsınız.

**Neden:** soru raporun varlığını varsayar; model öncülü sorgulamak yerine onun üstüne kurar.

**Çözüm:** tarafsız sorun ("X'in 2019'da Y hakkında bir raporu var mı?") ve reddetme hakkı tanıyın: "Emin değilsen söyle. Kaynak uydurma."

## Takip soruları ve kaynaklara dair hatalar (4-5)

### Hata 4: "Emin misin?" sorusuna güvenmek

**Ne olur:** itiraz edersiniz; model özür dileyip doğru bir cevabı değiştirir ya da yanlış olanı savunur.

**Neden:** ikinci cevap, ilkinin denetimi değil, yine olası bir metnin yeniden üretilmesidir.

**Çözüm:** dayanağı sorun: "Bunu destekleyen cümleyi metinden alıntıla." Ya da soruyu farklı biçimde yeniden sorun. Cevap denemeler arasında değişiyorsa belirsiz sayın. Daha da iyisi, bağımsız bir kaynakla karşılaştırın.

### Hata 5: Modele kaynak metni vermemek

**Ne olur:** bir belgeyi ezbere sorarsınız ve belgenin söylemediği bir şeyi söyleyen kendinden emin bir özet alırsınız.

**Neden:** dayanacak materyal yoksa model genel kalıplara başvurur.

**Çözüm:** metni verin ve yalnızca ondan cevap vermesini söyleyin:

```
Yalnızca <document> etiketleri arasındaki metni kullanarak cevapla.
Cevap metinde yoksa "Belgede bulunamadı." yaz.
Kullandığın cümleyi alıntıla.

<document>
...metni buraya yapıştırın...
</document>
```

Kaynak yapıştırılamayacak kadar büyükse [RAG (getirmeyle desteklenen üretim)](@guide:rag) ilgili bölümleri kendisi getirir. Uzun yapıştırmalarda [bağlam penceresi](@guide:context) sınırını ve uzun girdilerin eşit kullanılmayabileceğini unutmayın. Belirsiz bir istek de dolgu metni davet eder; görevi [istem rehberimizde](@guide:prompts) anlatıldığı gibi daraltın.

## Ne kadar kontrol edileceğine dair hatalar (6-7)

### Hata 6: Web aramasını yeterli güvence saymak

**Ne olur:** asistan kaynak gösterir, siz de kontrolü bırakırsınız.

**Neden:** arama yapan bir asistan sayfayı yanlış okuyabilir, fazla özetleyebilir ya da iddiayı desteklemeyen bir kaynağı gösterebilir.

**Çözüm:** kaynakları açıp ilgili bölümü okuyun. Kaynaklarını gösteren cevapları tercih edin ve emeğinizi riske göre ayarlayın:

| Durum | Asgari rutin | Ödünleşim |
| --- | --- | --- |
| Fikir üretme, kendi metninizi yeniden yazma | Göz gezdirme | Hızlı, düşük koruma |
| İç not için olgular | Her kaynağı açın, sayıları örnekleyerek kontrol edin | Sayfa başına dakikalar |
| Uzun bir belge hakkında cevaplar | Önce alıntı isteyen istem artı dize kontrolü (aşağıda) | Daha uzun istemler, daha çok [token](@guide:tokens) |
| Yayımlanacak, hukuki, tıbbi, finansal | Birincil kaynak artı nitelikli bir insan | En yavaşı, tek güvenli yol |

### Hata 7: Yalnızca ilk iddiayı kontrol etmek

**Ne olur:** açılış cümlesi doğru çıkar, sonraki on cümle kontrolsüz geçer.

**Neden:** uzun, çok adımlı cevaplarda erken küçük hatalar sonrakilere taşınır; sayılar, istatistikler ve az bilinen ayrıntılar da tam olarak inandırıcı ama yanlış değerlerin saklandığı yerlerdir.

**Çözüm:** basit bir tur yapın. Kontrol edilebilir her iddiayı işaretleyin, her birini **kontrol edildi**, **kontrol edilmedi** ya da **çıkarıldı** diye etiketleyin, birincil kaynakla doğrulayın, doğrulayamadıklarınızı çekincelerle yumuşatın ya da silin ve kaynak notlarını saklayın.

## Derine inin: taban neden sıfır değil?

[Kalai ve Vempala](https://arxiv.org/abs/2311.14648) tarafından ortaya konan kuramsal bir sonuç, istatistiksel olarak kalibre edilmiş bir dil modelinin, eğitim verisinden türetilemeyen "keyfi" olgularda, bu olguların eğitimde yalnızca bir kez görünme oranına yakın bir sıklıkta halüsinasyon görmek zorunda olduğunu savunur. Sade söyleyelim: **tek seferlik olgular (küçük bir şirketin kuruluş tarihi, az bilinen bir makalenin sayfa numarası) tahminin işin doğasında olduğu yerlerdir.** Bunu bir ölçüm değil, temkin gerekçesi olarak alın; hiçbir ürünün ölçümü değildir.

Anthropic'in kendi [halüsinasyon rehberi](https://platform.claude.com/docs/en/test-and-evaluate/strengthen-guardrails/reduce-hallucinations) aynı temel hamleleri sıralar: "bilmiyorum" demeye izin vermek, önce kelimesi kelimesine alıntı çıkarmak ve her iddiayı bir alıntıya dayandırmak; bunların halüsinasyonu azalttığını ama ortadan kaldırmadığını da belirtir. [OWASP LLM Uygulamaları İlk 10](https://genai.owasp.org/llm-top-10/) listesi yanlış bilgiyi başlı başına bir risk kategorisi sayar; olguların ötesindeki güvenli alışkanlıklar için [güvenli kullanım rehberimize](@guide:safety) bakın.

### Hissi değil, alıntıyı doğrulayın

Model "alıntı" da uydurabilir. Bu küçük betik (düz Python, ek kitaplık gerektirmez), metninizde olmayan alıntıları işaretler:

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

Not: `lower()` Türkçede "I" ve "İ" harflerini kusursuz eşlemez; Türkçe alıntılarda büyük-küçük harf farkından yanlış "bulunamadı" çıkarsa, eşleşmeyen satırı elle kontrol edin.

### Kendi alanınız için 10 soruluk sınama seti

Cevabını zaten bildiğiniz on soru yazın: dört yaygın olgu, üç az bilinen olgu, ikisi yanlış öncüllü (var olmayan bir rapor) ve biri atıf isteyen. Kullandığınız asistanda çalıştırın, doğru, yanlış ve "bilmediğini kabul etti" sonuçlarını kaydedin, model değiştiğinde yineleyin. Bu sizin kendi ölçümünüzdür; başkasının puanına gerek yoktur.

**Bu öneriler ne zaman geçerli değil?** Yaratıcı yazıda, kurguda ve fikir üretmede "uydurma" içerik amacın kendisidir; doğrulamanın anlamı yoktur. Belirleyici bir denetleyicisi olan işlerde (testli kod, yeniden hesaplayabileceğiniz matematik) elle rutin yerine denetleyiciyi çalıştırın.

Yazdırılabilir bir sürüm ister misiniz? Aşağıdaki ücretsiz [yapay zeka doğrulama kontrol listesini](@res:hallucination) indirin.

## Önemli çıkarımlar

- Halüsinasyon, akıcı ve kendinden emin ama yanlış ya da desteksiz çıktıdır.
- Modeller olası metni tahmin ettiği için boşlukları uydurma ayrıntılarla doldurabilir.
- Risk; az bilinen olgularda, sayılarda, atıflarda ve yakın tarihli olaylarda artar.
- Ayrıntıları kontrol edin, kaynakları açın, önemli iddiaları çapraz doğrulayın.
- Kaynak metin vererek, "bilmiyorum" demeye izin vererek, görevi daraltarak ve doğrulamayı riske göre ayarlayarak riski azaltın.

**Kaynaklar (kontrol: 2026-12-02)**

- [Survey of Hallucination in Natural Language Generation, Ji ve ark.](https://arxiv.org/abs/2202.03629)
- [Calibrated Language Models Must Hallucinate, Kalai ve Vempala](https://arxiv.org/abs/2311.14648)
- [Reduce hallucinations, Anthropic belgeleri](https://platform.claude.com/docs/en/test-and-evaluate/strengthen-guardrails/reduce-hallucinations)
- [OWASP Top 10 for LLM Applications (LLM09 Misinformation)](https://genai.owasp.org/llm-top-10/)
- [NIST AI Risk Management Framework](https://www.nist.gov/itl/ai-risk-management-framework)

## Sık sorulan sorular

### Halüsinasyon, yapay zekanın yalan söylediği anlamına mı gelir?

Hayır. Yalan söylemek niyet gerektirir. Model kalıplara uyan metin üretir ve bazen bu metin yanlıştır. Size etkisi benzerdir, bu yüzden doğrulama yine de önemlidir.

### Yeni modeller halüsinasyonu tamamen ortadan kaldıracak mı?

Sağlayıcılar halüsinasyonu azaltmak için çalışıyor, ama bittiğini varsaymak akıllıca değil. Her modeli hata yapabilir sayın ve bilinen sınırlamalar için güncel belgelerine bakın.

### "Emin misin?" diye sormak yanlış yanıtı düzeltir mi?

Güvenilir biçimde değil. Model doğru bir cevabı değiştirebilir ya da yanlış olanı savunabilir. Kaynak metninizdeki ilgili bölümü alıntılamasını istemek ya da iddiayı bağımsız bir kaynakla kontrol etmek daha iyidir.

### Web araması kullanmak halüsinasyondan kaçınmak için yeterli mi?

Yardımcı olur ama garanti değildir. Asistan bir sayfayı yanlış okuyabilir ya da iddiayı desteklemeyen bir kaynak gösterebilir. Kaynakları açıp ilgili bölümü okuyun.

### Kendi belgelerimin özetleri için yapay zekaya güvenebilir miyim?

Verdiğiniz metnin özeti, ezberden cevap vermeye göre genellikle daha düşük risklidir; yine de nüans kaçırma ya da ayrıntı ekleme gibi hatalar olur. Önemli noktaları özgün metinle karşılaştırın.
