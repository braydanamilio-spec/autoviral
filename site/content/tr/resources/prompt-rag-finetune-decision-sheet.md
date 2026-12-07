---
id: choose-approach
title: "İstem mi, RAG mi, ince ayar mı: Nasıl seçilir?"
description: İstem, RAG ve ince ayar baş başa karşılaştırıldı: puanlı bir karar tablosu, belirtiye göre rehber ve para harcamadan önce çalıştırabileceğiniz 30 vakalık bir test.
date: 2026-12-02
updated: 2026-12-02
verified: 2026-12-02
format: head-to-head
tags: istem | rag | ince ayar | değerlendirme | karar rehberi
value: Ağırlıklı bir puan tablosu ve küçük bir test kümesi yöntemi: istem, RAG ve ince ayar arasında alışkanlıkla değil kanıtla seçim yapmanızı sağlar.
image: /img/resources/prompt-rag-finetune-decision-sheet.svg
image_alt: Örnek bir destek botu projesinde istem, RAG ve ince ayar için ağırlıklı puanları gösteren çubuk grafik
---

Bir ekip destek botu kuruyor. Yanıtlar kibar ama iade politikası konusunda yanlış. Biri "ince ayar lazım" diyor. Bir başkası "vektör veritabanı lazım" diyor. İkisi de tahmin yürütüyor. Yanlış yanıtların kaynağı eksik bilgi ve üç seçenekten biri bunu diğerlerinden çok daha iyi çözüyor. Bu sayfa üç seçeneği yan yana koyuyor, sonra kendi sayılarınızla nasıl puanlayacağınızı gösteriyor.

![Örnek ağırlıklı puanlar: istem 33, RAG 45, ince ayar 20 (varsayımsal proje)|Tek bir örnek proje için ağırlıklı puan. Sizin ağırlıklarınız farklı olacaktır.](/img/resources/prompt-rag-finetune-decision-sheet.svg)

## Üç seçenek tek nefeste

- **İstem yazmak**, ne sorduğunuzu değiştirir. Daha net talimatlar yazarsınız, örnekler eklersiniz, bir biçim belirlersiniz.
- **RAG** (retrieval-augmented generation), modelin ne gördüğünü değiştirir. Yazılımınız doğru metni bulur ve istemin içine koyar. Bkz. [Yeni başlayanlar için RAG](@guide:rag).
- **İnce ayar (fine-tuning)**, modelin nasıl davrandığını değiştirir. Modeli, istediğiniz çıktının örnekleriyle ek olarak eğitirsiniz.

OpenAI'ın doğruluk rehberinden yararlı bir kural: sorunları **bağlam sorunları** (modelde bilgi eksik) ve **davranış sorunları** (biçim, ton ve akıl yürütme tutarsız) diye ayırın. Bağlam sorunları RAG'a işaret eder. Davranış sorunları ince ayara işaret eder. İkisi de istemle başlar, çünkü iyi bir istem yazmak "iyi"nin ne demek olduğunu tanımlamaya zorlar.

## Baş başa karşılaştırma

| Ölçüt | İstem | RAG | İnce ayar |
| --- | --- | --- | --- |
| Neyi değiştirir | Soruyu | İstemdeki kanıtı | Modelin alışkanlıklarını |
| Eksik bilgiyi giderir | Yalnızca siz yapıştırırsanız | Evet, asıl işi bu | Zayıf biçimde; bilgiler eskir |
| Haftalık değişen bilgilerle başa çıkar | Yeniden yapıştırın | Belgeyi yeniden dizinleyin | Yeniden eğitin |
| Kaynak gösterebilir | Yalnızca yapıştırılmışsa | Evet, hangi parçanın kullanıldığını bilirsiniz | Hayır |
| Ton, biçim ve katı üslubu düzeltir | Çoğu zaman, örneklerle | İşi bu değil | Evet, ölçekte |
| Denemek için gereken süre | Dakikalar | Saatler ile günler arası | Günler veya daha fazlası |
| Bakımını kim yapar | İstemin sahibi | Belgelerin sahibi | Eğitim verisinin sahibi |
| Tipik hata | İstem kocaman ve kırılgan hale gelir | Getirici yanlış parçayı döndürür | Eğitim verisi çok az ya da gerçek girdiye benzemiyor |

Bu tabloyu bir başlangıç noktası sayın. Sağlayıcıların özellikleri ve sınırları değişir, bu yüzden karar vermeden önce güncel belgelere bakın (bkz. Kaynaklar).

## Kendi projeniz için puanlayın

Sizin için önemli olan 4 ile 6 ölçüt seçin. Her birine 1 ile 3 arasında bir ağırlık verin. Her seçeneği 1 (kötü) ile 5 (iyi) arasında puanlayın. Çarpın, toplayın.

Varsayımsal bir destek botu örneği şöyle. Ağırlıklar ve puanlar açıklama amaçlı varsayımlardır, ölçüm değildir.

| Ölçüt | Ağırlık | İstem | RAG | İnce ayar |
| --- | --- | --- | --- | --- |
| Yanıtlar güncel kalır | 3 | 2 | 5 | 1 |
| Kaynak göstermek zorunlu | 3 | 2 | 5 | 1 |
| Tutarlı kurumsal üslup | 2 | 3 | 3 | 5 |
| Düşük kurulum çabası | 2 | 5 | 3 | 1 |
| Düşük bakım | 1 | 5 | 3 | 2 |

Ağırlıklı toplamlar: istem = 3x2 + 3x2 + 2x3 + 2x5 + 1x5 = **33**. RAG = 15 + 15 + 6 + 6 + 3 = **45**. İnce ayar = 3 + 3 + 10 + 2 + 2 = **20**.

Burada RAG kazanıyor, çünkü güncellik ve kaynak gösterme en ağır basan ölçütler. Ağırlıkları değiştirirseniz sonuç da değişir. Bu bot milyonlarca yanıt için tek ve katı bir sese ihtiyaç duysaydı ve bilgileri sabit olsaydı, ince ayar yükselirdi. Mesele kazananı bulmak değil. Mesele, seçimin artık yazılı olması ve tartışılabilmesi.

## Hangi belirtiyi görüyorsunuz?

| Gördüğünüz | Olası neden | İlk adım |
| --- | --- | --- |
| Belirsiz yanıtlar veya yanlış biçim | Net olmayan istek | Daha iyi istem, 2 veya 3 örnek |
| Belgelerinizi bilmiyor | Eksik bağlam | RAG, ya da sığıyorlarsa belgeleri yapıştırın |
| Bilgiler sık değişiyor | Eskimiş bilgi | RAG |
| Yanıtın nereden geldiğini göstermesi gerekiyor | İzlenebilirlik yok | Kaynak adlarıyla RAG |
| Yüksek hacimde aynı katı ses, istem de büyümeye devam ediyor | Davranış | İnce ayar, ya da önce istemi sadeleştirin |

## Bu hafta çalıştırabileceğiniz 30 vakalık test

Masraflı herhangi bir adımdan önce ölçün. OpenAI'ın rehberi, doğru yanıtları bilinen 20 veya daha fazla soruluk bir değerlendirme kümesi öneriyor. Anthropic belgeleri ise değerlendirmelerin gerçek görevi yansıtması ve uç durumları içermesi gerektiğini ekliyor.

1. Gerçek destek taleplerinden veya e-postalardan **30 gerçekçi soru** yazın. 5 zor soru ve doğru yanıtın "bilmiyorum" olduğu 3 soru ekleyin.
2. Her biri için beklenen yanıtı tek satırda yazın.
3. Her biri 1 puan değerinde üç kontrol tanımlayın: **doğru**, **doğru biçim**, **doğru ton**. En yüksek puan = 90.
4. 10 vakayı kenara ayırın. Bunlara göre ayar yapmayın. Son kontrolünüz onlar olacak.
5. Mevcut istemi çalıştırın. Puanı ve her hata için nedenini kaydedin: eksik bilgi, yanlış biçim, yanlış ton, uydurma ayrıntı.
6. **Tek** şeyi değiştirin. Aynı 30 vakayı yeniden çalıştırın.

Uydurma sayılarla örnek bir tur: temel istem doğru 18/30, biçim 21/30, ton 27/30 = 66/90 (%73) puan alıyor. 12 yanlış yanıtın 10'u eksik bilgiden kaynaklanıyor. Bu bir bağlam sorunu, bu yüzden politika belgeleri üzerine bir getirme (retrieval) katmanı ekliyorsunuz. Yeniden çalıştırma doğru 27/30, biçim 21/30, ton 27/30 = 75/90 (%83) veriyor. Biçim kıpırdamadı, yani o 9 hata için getirme çözüm değildi. Sıradaki ucuz adım ince ayar değil, iki örnekli daha sıkı bir istem.

## Sık yapılan hatalar

- **Bilgi eklemek için ince ayar yapmak.** Alışkanlıkları iyi öğretir, değişen bilgileri kötü tutar. Bilgi için getirme kullanın.
- **Üç sayfa için RAG kurmak.** Metin isteme sığıyorsa yapıştırın.
- **Temel ölçüm olmaması.** İlk bir puan olmadan bir değişikliğin işe yarayıp yaramadığını anlayamazsınız.
- **Ayar yaptığınız vakalarda test etmek.** Ayrı tutulan bir küme saklayın.
- **Aynı anda üç şeyi değiştirmek.** Neyin işe yaradığını bilemezsiniz.

## Derine inin

**Getirmenin kendi puanı olmalı.** Doğru parça modele hiç ulaşmıyorsa hiçbir istem sizi kurtaramaz. Her test sorusu için doğru pasajın ilk sonuçlar arasında olup olmadığını kaydedin. Üretici modele dokunmadan önce parçalamayı ve aramayı düzeltin.

**Birleştirmek olağan.** Olgun bir kurulumda sık görülen düzen şöyle: iyi bir istem, bilgi için getirme ve bazen biçim ya da üslup için küçük bir ince ayar. OpenAI'ın rehberi, ince ayarı RAG ile yalnızca hem bağlamın hem de davranışın düzeltilmesi gerektiğinde birleştirmenizi söylüyor.

**İnce ayarda veri kalitesi hacimden önemli.** Eğitim örnekleri üretimdeki girdiye benzemeli ve ayrı tutulmuş bir doğrulama kümesine ihtiyacınız var. Ürününüz değiştiğinde verileri kimin yenileyeceğini planlayın.

**Maliyet sabit değil, bir varsayımdır.** İstek başına maliyeti (getirmeyle uzayan istemler), tek seferlik eğitim maliyeti ve sağlayıcınızın barındırma kurallarıyla karşılaştırın. Bu rehberdeki bir sayıyı değil, sağlayıcınızın güncel fiyat sayfasını kullanın.

**Bu ne zaman geçerli değil?** Güvenliğin kritik olduğu alanlar, bu testlerin ötesinde alan uzmanı incelemesi gerektirir. Çok küçük görevler bunların hiçbirine ihtiyaç duymaz: istemi yazın ve yayına alın.

## Sık sorulan sorular

### Her zaman istemle mi başlamalıyım?

Evet, neredeyse her durumda. Ucuz, hızlı ve başarının tanımını yapmaya zorluyor. Ancak testiniz, istemin kapatamadığı bir boşluk gösterdiğinde ilerleyin.

### RAG ince ayardan daha mı iyi?

Farklı sorunları çözerler. RAG, soru anında bilgi sağlar. İnce ayar davranışı şekillendirir. Moda göre değil, belirtiye göre seçin.

### Kaç test vakası yeterli?

Yirmi ile elli arası gerçekçi vaka, OpenAI rehberindeki gibi, pratik bir başlangıçtır. Elinizde varsa daha fazlası daha iyidir. Zor vakaları ve "bilmiyorum" vakalarını da kapsayın.

### Bir modele belgelerimi öğretmek için ince ayar yapabilir miyim?

Bir miktar içeriği öğrenebilir, ama güncellemeler yavaştır ve bir kaynağı gösteremezsiniz. Değişen belgeler için getirme daha güvenli bir seçimdir.

### Test, istemin zaten yettiğini gösterirse?

O zaman durun. Testinizi geçen en ucuz seçenek doğru olandır.

## Kaynaklar

Son doğrulama: 2026-12-02.

- [OpenAI: Optimizing LLM accuracy](https://developers.openai.com/api/docs/guides/optimizing-llm-accuracy)
- [Anthropic: Define success criteria and build evaluations](https://platform.claude.com/docs/en/test-and-evaluate/develop-tests)
- [Lewis et al., Retrieval-Augmented Generation for Knowledge-Intensive NLP Tasks (arXiv 2005.11401)](https://arxiv.org/abs/2005.11401)

## İlgili

- [Yeni başlayanlar için RAG](@guide:rag)
- [RAG uygulamalı eğitim](@guide:rag-hands-on-tutorial)
- Prompt mühendisliği rehberi
- [Yapay zeka neden uydurur?](@guide:hallucination)
- [Bağlam penceresi nedir?](@guide:context)

## Yazdırılabilir kontrol listesi {#print}

### İzlenecek sıra

- [ ] İyi bir yanıtın neye benzediğini tanımlayın.
- [ ] Önce istemi deneyin.
- [ ] Modelde bilgi eksikse RAG ekleyin.
- [ ] Ölçekte davranış, üslup veya biçim için ince ayarı düşünün.

### Değerlendirme

- [ ] 20 ile 50 arası gerçekçi test vakası yazdım.
- [ ] Zor vakaları ve "bilmiyorum" vakalarını ekledim.
- [ ] Puanlamayı tanımladım: doğru, doğru biçim, doğru ton.
- [ ] Bazı vakaları son kontrol için kenara ayırdım.
- [ ] Herhangi bir değişiklik yapmadan önce ölçtüm.
- [ ] Her seferinde tek şeyi değiştirdim ve aynı vakaları yeniden çalıştırdım.

### Masraflı bir seçeneği seçmeden önce

- [ ] İstemin yetmediğini kanıtladım.
- [ ] Belgelerin veya eğitim verisinin bakımını kimin yapacağını biliyorum.
- [ ] Destek ve sınırlar için sağlayıcının güncel belgelerine baktım.

Önce istem, bilgi için getirme, davranış için ince ayar; kararı kanıt versin.
