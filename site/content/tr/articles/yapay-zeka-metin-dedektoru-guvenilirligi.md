---
id: ai-writing-detectors
title: Yapay Zeka Metin Dedektörü Güvenilirliği: Bir Skor Neyi Kanıtlar
seo_title: Yapay Zeka Metin Dedektörü Ne Kadar Güvenilir?
description: Yapay zeka metin dedektörü kanıt değil, tahmin verir. Yayımlanmış testler ne buldu, yanlış pozitifler neden önemli, işaretlenen metin nasıl incelenir.
order: 235
category: basics
tags: yapay zeka dedektörleri|yanlış pozitifler|akademik dürüstlük
tagkeys: ai-detectors|false-positives|academic-integrity
flow: Bir skor alın>İpucu sayın>Başka kanıt toplayın>Yazarla konuşun>Adil karar verin
glance: Skor nedir=tahmin, kanıt değil|Asıl risk=gerçek bir yazarı suçlamak|Daha iyi kanıt=taslaklar, kaynaklar, görüşme
anchors: yapay zeka dedektörü|yapay zeka dedektörleri ne kadar doğru|yapay zeka dedektörü yanlış pozitif|yapay zeka metin tespiti güvenilirliği
sources: OpenAI: AI classifier for indicating AI-written text|https://openai.com/index/new-ai-classifier-for-indicating-ai-written-text/;;OpenAI Help: educators and AI-generated content|https://help.openai.com/en/articles/8313351-how-can-educators-respond-to-students-presenting-ai-generated-content-as-their-own;;Weber-Wulff et al.: testing of detection tools|https://arxiv.org/abs/2306.15666;;Liang et al.: GPT detectors and non-native writers|https://arxiv.org/abs/2304.02819;;University of Sydney: responsible AI use for students|https://www.sydney.edu.au/students/exams-assessments/responsible-ai-use.html;;Vanderbilt University: disabling Turnitin's AI detector|https://www.vanderbilt.edu/brightspace/2023/08/16/guidance-on-ai-detection-and-why-were-disabling-turnitins-ai-detector/
related: ai-essay-rules, hallucination, spot-ai-images, safety
level: Başlangıç
value: Varsayılan hata oranlarında kaç işaretin gerçek yazarlara denk geldiğini gösteren çalıştırılabilir bir taban oran hesaplayıcı ve adil bir inceleme listesi.
format: explainer-deep
opening: number-from-a-source
date: 2027-03-04
publish_at: 2027-03-04T06:00
verified: 2026-12-05
code_test: run
approved: 2026-12-05 owner standing rule 2026-12-04: web articles publish when QA passes; translation reviewed by a separate AI agent (owner decision 2026-12-05 relayed by coordinating session: no native review)
---

%26 ve %9. Bunlar, OpenAI'ın kendi sınıflandırıcısı için İngilizce bir test kümesinde yayımladığı rakamlar. Sınıflandırıcı, yapay zekanın yazdığı metinlerin %26'sını "likely AI-written" (muhtemelen yapay zeka yazımı) olarak etiketledi ve aynı etiketi insan yazımı metinlerin %9'una da verdi. OpenAI, düşük doğruluk oranını gerekçe göstererek aracı 20 Temmuz 2023'te geri çekti.

Bu, eski bir araçtı; dolayısıyla rakamlar bugünkü her ürünü anlatmaz. Yine de ders geçerli: bir **yapay zeka metin dedektörü** metin hakkında bir tahmin döndürür. Metni kimin yazdığını gözlemlemez. Skoru daha yakından bakmak için bir gerekçe olarak kullanın, asla kanıtın kendisi olarak değil.

## Bir dedektör neyi bilebilir, neyi bilemez

Dedektör bitmiş metni okur ve metnin örüntülerini örneklerden öğrendiği örüntülerle karşılaştırır. Metin yazılırken orada değildi. Taslakları, notları ya da yazarı göremez.

| Bir sonuç şunu düşündürebilir | Bir sonuç şunu göstermez |
|---|---|
| İfadeler, aracın makine üretimi saydığı metinlere benziyor | Kelimeleri kimin yazdığını |
| Bu bölüm ikinci bir bakışı hak ediyor olabilir | Bir kuralın çiğnendiğini |
| Aracın, metnin bu sürümü için tahmini | Bu görevde yapay zeka yardımına izin verilip verilmediğini |
| Skor düşükse kesin hiçbir şey | Metni bir insanın yazdığını |

Son iki satır kolayca unutulur. Bir öğrenci izin verilen bir aracı kullanmış ve bunu beyan etmiş olabilir. Düşük skor da bir sertifika değildir.

## Yayımlanmış testler ne buldu

- **Çok araçlı bir test.** Weber-Wulff ve meslektaşları, ChatGPT dönemi metinleri üzerinde 12 herkese açık aracı ve iki ticari sistemi test etti. Araçların ne doğru ne de güvenilir olduğu ve metinleri insan yazımı diye etiketlemeye eğilimli olduğu sonucuna vardılar.
- **Ana dili İngilizce olmayan yazarlar.** Liang ve meslektaşları yaygın kullanılan birkaç dedektörü test etti. Ana dili İngilizce olmayanların yazıları tutarlı biçimde yapay zeka üretimi olarak yanlış sınıflandırıldı; ana dili İngilizce olanların yazıları ise doğru tanındı. Yazarlar, değerlendirme ve eğitim ortamlarında dikkatli olunmasını istedi.
- **ChatGPT'nin geliştiricisi.** OpenAI'ın eğitimcilere yönelik bir yardım makalesi, araştırmalarının dedektörleri öğrenciler hakkında yargıya varacak kadar güvenilir bulmadığını söylüyor. İnsan yazısının bazen yapay zeka üretimi diye işaretlendiği konusunda da uyarıyor.
- **Kısa ve alışılmadık girdi.** OpenAI, sınıflandırıcısının kısa metinde güvenilmez, İngilizce dışında daha kötü ve kodda güvenilmez olduğunu bildirdi.

Bu çalışmalar 2023 tarihli. O zamandan beri araçlar ve modeller her iki yönde de değişti. Sonuçları güncel bir sıralama değil, bilinen hata türlerinin kanıtı olarak değerlendirin. Düşündüğünüz her araç için doğruluk iddiasının hangi dillerde, metin uzunluklarında ve yazar gruplarında test edildiğini sorun.

## Küçük bir hata oranı neden yine de insanlara zarar verir

İki sayı önemli. **Yanlış pozitif oranı**, işaretlenen insan metinlerinin payıdır. **Tespit oranı**, işaretlenen yapay zeka metinlerinin payıdır. İkisi de belirli bir işaretli metnin gerçekten yapay zeka yazımı olma olasılığını söylemez. Bu, yığında yapay zeka metninin ne kadar yaygın olduğuna da bağlıdır.

Vanderbilt Üniversitesi, 2023'te Turnitin'in yapay zeka dedektörünü kapatırken bu noktaya değindi. Turnitin'in iddia ettiği %1'lik yanlış pozitif oranına dikkat çekti. Üniversitenin 2022'de gönderdiği 75.000 ödeve uygulandığında bu oran, yaklaşık 750 ödevin yanlış etiketlenmesi anlamına gelebilirdi.

Kendi varsayımlarınızı bu kısa betikle deneyebilirsiniz. Tüm girdiler örnek amaçlı uydurulmuştur. Hiçbiri herhangi bir ürünü ölçmez.

```python
def review(total, ai_share, detection_rate, false_positive_rate):
    ai = total * ai_share
    human = total - ai
    true_flags = ai * detection_rate
    false_flags = human * false_positive_rate
    flagged = true_flags + false_flags
    wrong_share = false_flags / flagged if flagged else 0.0
    return round(flagged), round(false_flags), wrong_share

# Assumed values only, not measurements of a real tool
for ai_share in (0.50, 0.10, 0.02):
    flagged, wrong, share = review(1000, ai_share, 0.80, 0.02)
    print(f"AI share {ai_share:>4.0%}: {flagged:>3} flagged, "
          f"{wrong:>2} are human ({share:.0%} of flags)")
```

Çıktı şöyle:

```text
AI share  50%: 410 flagged, 10 are human (2% of flags)
AI share  10%:  98 flagged, 18 are human (18% of flags)
AI share   2%:  36 flagged, 20 are human (55% of flags)
```

Araç üç satırda da aynı. Yalnızca yapay zeka metninin payı değişti. Son satırda işaretlenen yazarların yarısından fazlası böyle bir şey yapmadı. Gerçek hayatta bu payı nadiren bilirsiniz, bu yüzden tek bir kişi için olasılığı hesaplayamazsınız.

## Bir işareti ele almanın adil yolu

Öğretmenler, editörler ve yöneticiler için bir işaret süreci bitirmemeli, başlatmalıdır.

1. Aracı, tarihi, kontrol edilen metni ve sonucun tam ifadesini yazın.
2. Geçerli kuralı kontrol edin. Yapay zeka yardımı yasak mıydı, sınırlı mıydı, yoksa beyan edilmek şartıyla serbest miydi?
3. Gösterilen kaynakları açın. Uydurma kaynaklar doğrudan doğrulayabileceğiniz bir şeydir. Bkz. [yapay zeka neden bir şeyler uydurur](@guide:hallucination).
4. Taslak, not veya sürüm geçmişi isteyin; herkesin bunları saklamadığını da unutmayın.
5. Yazarla argümanı ve onu nasıl kurduğunu konuşun. Herhangi bir karardan önce yanıt vermesine izin verin.
6. İtiraz dahil, yayımlanmış prosedürü izleyin. Bulguyu yalnızca skora dayandırmayın.

Sydney Üniversitesi'nin öğrenci sayfası, dürüstlük vakalarında dedektör skorunun tek kanıt olarak kullanılmadığını söylüyor. Başka kurumların kendi prosedürleri vardır, bu yüzden kendi kurumunuzunkini okuyun.

Gizliliği de düşünün. Birinin çalışmasını üçüncü taraf bir web sitesine yapıştırmak, onu o şirkete göndermek demektir. Vanderbilt, belirsiz veri işlemeyi kaygıları arasında saydı. Önce kurumunuzun onayladığı araçlara ve [yapay zeka gizlilik kontrol listesine](@guide:ai-privacy-checklist) bakın.

## Kendi yazınız işaretlendiyse

Paniğe kapılmayın ve hiçbir şey uydurmayın. Hangi aracın kullanıldığını, sonucun ne dediğini ve başka hangi kanıtların olduğunu sorun. Taslaklarınızı, notlarınızı, kaynaklarınızı ve dosya geçmişinizi toplayın. Gerekçenizi sözlü olarak anlatın. Yapay zekayı herhangi bir biçimde kullandıysanız, tam olarak nasıl kullandığınızı söyleyin.

Metninizi dedektör üstüne dedektörden geçirip skor düşene kadar yeniden yazmayın. Bu, kanıtı değiştirir ve yazarlık hakkında hiçbir şey öğretmez. Gelecekteki çalışmalar için ders kurallarınızı öğrenin ve kayıt tutun; [okul kuralları içinde ödevde yapay zeka kullanımı](@guide:ai-essay-rules) yazısında anlatıldığı gibi.

## Derine inin

**Doğruluk tek bir sayı değildir.** Bir araç daha az işaretleyecek şekilde ayarlanabilir. O zaman daha az gerçek yazarı suçlar ve daha çok yapay zeka metnini kaçırır. Yalnızca bir tarafı söyleyen satıcı, hikayenin yarısını anlatır.

**Karma yazarlık.** Birçok metnin bir kısmı insan, bir kısmı araç ürünüdür: burada bir dilbilgisi önerisi, orada çevrilmiş bir cümle. "Bunu yapay zeka mı yazdı?" sorusunun evet ya da hayır cevabı olmayabilir. İzin verilen yardıma dair açık bir politika, üslup üzerine verilen bir hükümden daha iyi işler.

**Değerlendirme tasarımı.** Aşamalı taslaklar, kısa sözlü takip görüşmeleri ve ders çalışmasına bağlı sorular öğrenmenin doğrudan kanıtını verir. Öğrencilere bunlar önceden bildirilebilir.

**Hakem olarak sohbet botları.** ChatGPT'ye bir bölümü kendisinin yazıp yazmadığını sormak bir test değildir. OpenAI, bu tür yanıtların güvenilir bir dayanağı olmadığını ve uydurulabileceğini söylüyor.

**Görseller ayrı bir sorun.** Metin dedektörleri resimler hakkında hiçbir şey söylemez. Bkz. [bir görselin yapay zeka üretimi olup olmadığı nasıl anlaşılır](@guide:spot-ai-images). Günlük alışkanlıklar için [yapay zekayı güvenli kullanmak](@guide:safety), ders desteği için [öğrenciler için yapay zeka araçları](@guide:ai-tools-for-students) yazılarını okuyun.

## Sık sorulan sorular

### Yapay zeka dedektörü birinin yapay zeka kullandığını kanıtlayabilir mi?

Hayır. Yalnızca metinden tahmin yürütür. Kanıt ya da adil bir bulgu için, yayımlanmış bir prosedür altında kişinin kendi anlatımı, taslaklar veya doğrulanabilir hatalar gibi başka kanıtlar gerekir.

### Kendi yazım neden işaretlendi?

Genellikle bilemezsiniz, çünkü birçok araç sonucunu açıklamaz. Yayımlanmış araştırmalar, ana dili İngilizce olmayanların İngilizce yazılarının daha sık yanlış sınıflandırıldığını buldu. OpenAI, kalıplaşmış ya da çok kısa ve öz yazımı da olası bir etken olarak anıyor.

### Ücretli dedektörler ücretsizlerden daha mı doğru?

Fiyat tek başına bunu söylemez. 2023 tarihli çok araçlı çalışma iki ticari sistemi de içeriyordu ve yine de eleştirel bir genel sonuca ulaştı. Sizinkine benzer metinler üzerinde bağımsız test isteyin.

### Dedektör Türkçe ya da başka dillerde çalışır mı?

Öyle varsaymayın. OpenAI, kendi sınıflandırıcısının İngilizce dışında daha zayıf performans gösterdiğini bildirdi. Başka bir araç için, ona güvenmeden önce kendi dilinizde yapılmış testler arayın.
