---
id: prompts
title: "Prompt Şablonu ve Parçalara Ayırma: Zayıf İstemden Güçlüye"
description: Zayıf bir istemi parçalarına ayırın, altı satırlık bir şablon ve yedi alışkanlıkla yeniden kurun, zayıf yapay zeka yanıtlarını belirti ve çözüm tablosuyla teşhis etmeyi öğrenin.
date: 2026-11-21
updated: 2026-12-02
verified: 2026-12-02
format: teardown
tags: istemler | istem şablonu | prompt mühendisliği | yapay zeka ile yazı | sorun giderme
value: Hangi değişikliğin hangi belirtiyi düzelttiğini gösteren gerçek bir öncesi-sonrası istem analizi ve yeniden kullanılabilir altı satırlık bir şablon.
image: /img/resources/prompt-template-cheat-sheet.svg
image_alt: Tek satırlık zayıf bir istemle geliştirilmiş bir istemin yan yana karşılaştırması ve en önemli dört değişiklik.
---

Zayıf yapay zeka yanıtlarının çoğu zayıf bir modelden değil, eksik bilgili bir istemden gelir. "Write a post about our new app" (Yeni uygulamamız hakkında bir gönderi yaz) yedi sözcüktür ve model hedef kitleyi, uzunluğu, tonu ve özellikleri tahmin etmek zorundadır. Bu sayfa o tek istemi parçalarına ayırıyor, dört hamlede yeniden kuruyor ve her hamlenin neyi düzelttiğini gösteriyor.

![Tek satırlık bir istem, dört hamlede yeniden kuruldu|Öncesi ve sonrası. Sağdaki istem olgular, hedef kitle, biçim ve eksik bilgi için bir çıkış yolu sağlıyor.](/img/resources/prompt-template-cheat-sheet.svg)

## Parçalara ayırma

### Öncesi

```
Write a post about our new app.
```

Modelin neleri tahmin etmesi gerekiyor: kimin okuyacağı, uygulamanın ne yaptığı, gönderinin ne kadar uzun olduğu, hangi tonun kullanılacağı, hangi iddialara izin verildiği. Tahmin etmek zorunda kalan bir model çoğu zaman uzun, genel geçer ve hiç yapmadığınız özellikleri içeren bir gönderi üretir. Bu bir istem sorunudur ve aracı değiştirmeden düzeltebilirsiniz.

### Sonrası

```
Role: You are a social media editor for a small software company.
Goal: Announce version 2 of our invoicing app to existing users.
Context: Our readers own small shops and are not technical.
Facts (use only these):
- New: invoices can be sent by email in one click.
- New: monthly sales report as a PDF.
- Fixed: the app crashed when the tax rate had decimals.
Task: Write one social media post.
Format: Maximum 90 words, three bullet points, friendly tone,
one call to action at the end.
Quality bar: Use only the facts above. If something you need is
missing, write UNKNOWN instead of guessing.
```

Bu, bu sayfa için yazdığımız kendi örneğimizdir. İstem yaklaşık 100 sözcük, yani tek satırlıktan birkaç yüz token daha pahalı. Bunu nasıl sayacağınız için [token rehberimize](@res:tokens) bakın.

### Ne değişti ve neden

| Değişiklik | Nerede görünüyor | Neden işe yarıyor |
| --- | --- | --- |
| Olgular verildi | "Facts" bloğu | Model ürününüzü bilemez. Olgu verilmezse bazılarını uydurur. |
| Hedef kitle belirtildi | "small shops, not technical" | Sözcük seçimi, uzunluk ve ayrıntı okura göre belirlenir. |
| Biçim ve sınır | "90 words, three bullets" | Saniyeler içinde kontrol edebileceğiniz bir çıktı elde edersiniz. |
| Eksik olgular için çıkış yolu | "write UNKNOWN" | Modelin, uydurmak dışında güvenli bir seçeneği olur. |

Rol satırı listedeki en küçük değişikliktir. Tona biraz yardımı olur. Asıl işi olgular ve çıkış yolu yapar.

## Şablon, satır satır

```
Role: You are [role] helping [audience].
Goal: [what the result is for].
Context: [facts, pasted material, constraints].
Task: [the specific thing to do].
Format: [structure, length, tone].
Quality bar: [rules to follow; say if unsure].
```

- **Rol (Role).** Nedir: modelin kim gibi davranacağını anlatan kısa bir tanım. Neden: sözcük dağarcığını ve düzeyi belirler. Nasıl doğrulanır: yanıtın ilk iki cümlesini okuyun; o kişi gibi mi konuşuyor?
- **Amaç (Goal).** Nedir: sonucun amacı. Neden: "duyurmak" ile "ikna etmek" farklı taslaklara yol açar. Nasıl doğrulanır: çıktının ne için olduğunu tek cümleyle söyleyebiliyor musunuz?
- **Bağlam (Context).** Nedir: modelin bilemeyeceği olgular ve materyal. Neden: tahminlerin yerine sizin verinizi koyar. Nasıl doğrulanır: yanıttaki her iddiayı işaretleyin ve bağlamınızda bulun.
- **Görev (Task).** Nedir: yapılacak tek iş. Neden: karışık görevler karışık sonuç verir. Nasıl doğrulanır: yanıt tam olarak tek bir iş yapıyor mu?
- **Biçim (Format).** Nedir: yapı, uzunluk, ton. Neden: çıktıyı kontrol edilebilir ve yeniden kullanılabilir yapar. Nasıl doğrulanır: sözcükleri ve madde işaretlerini sayın.
- **Kalite ölçütü (Quality bar).** Nedir: kurallar ve "bilinmiyor" deme izni. Neden: uydurma bilgiyi azaltır. Nasıl doğrulanır: bir olguyu bilerek çıkarıp deneyin ve yanıtın UNKNOWN dediğini kontrol edin.

## Yedi alışkanlık

1. **Amacı ve hedef kitleyi belirtin.** Bunlar olmadan model kimseye özel olmayan bir metin yazar.
2. **Modelin bilemeyeceği bağlamı ekleyin.** Adlar, sayılar, politikalar, yapıştırılan kaynak.
3. **Tam çıktı biçimini ve uzunluğunu tarif edin.** "Üç sütunlu tablo", "150 sözcük".
4. **Üslup önemliyse bir ya da iki örnek ekleyin.** Örnek bir cümle, tonu sıfatlardan daha hızlı öğretir.
5. **Büyük görevi adımlara bölün.** Önce ana hatları çıkarın, sonra taslağı yazın, sonra düzeltin. Her adımı bir sonrakinden önce kontrol edin.
6. **İyinin neye benzediğini tanımlayın.** "Emin değilsen söyle" ifadesini ekleyin.
7. **Belirli geri bildirimle yineleyin.** "İkinci maddeyi kısalt ve 'devrim niteliğinde' sözcüğünü çıkar", "tekrar dene"den daha iyidir. Prompt mühendisliği rehberimiz daha da ileri gider.

## Zayıf bir yanıtı teşhis edin

| Belirti | Çözüm |
| --- | --- |
| Çok genel | Hedef kitle ve somut bir senaryo ekleyin |
| Yanlış biçim | Yapıyı ve uzunluğu belirtin |
| Çok uzun | Sözcük sayısı veya madde sayısı belirleyin |
| Uydurma bilgi | Kaynak metin verin; "bilinmiyor" demeye izin verin |
| Bir kuralı yok sayıyor | Kuralı sona koyun, kısa ve açık yazın |
| Tutarsız | Bir örnek ve bir kontrol listesi ekleyin |

## Sık yapılan hatalar

- Uzun bir belge yapıştırıp onunla ilgili belirsiz bir şey sormak.
- Tek bir istemde beş amaç vermek.
- Üslubu yalnızca sıfatlarla ("profesyonel ama eğlenceli") ve örneksiz tarif etmek.
- Modelin bilemeyeceği olguları isteyip yanıta güvenmek.
- İstemi değiştirmek yerine aynı istemi tekrar tekrar denemek.
- Şanslı tek bir yanıtı kanıt saymak. Bir isteme güvenmeden önce onu birkaç kez çalıştırın.

## Derine inin

**Sıra önemlidir.** Uzun bir kaynak metni önce, soruyu ondan sonra koymak çoğu zaman tersinden daha iyi çalışır. Anthropic'in [prompt mühendisliği genel bakışı](https://docs.anthropic.com/en/docs/build-with-claude/prompt-engineering/overview), net talimatlar, örnekler ve yapılandırılmış etiketler gibi örüntüler için birincil kaynaktır.

**Yeniden kullanılabilir talimatlar sistem istemine aittir.** Aynı rolü ve kuralları her seferinde yapıştırıyorsanız, onları bir sistem istemine taşıyın. Bkz. sistem istemleri nedir. Sabit metin önbelleğe de alınabilir; bkz. [prompt caching](@guide:caching).

**İstemleri kod gibi test edin.** Beş gerçek girdiyi ve beklediğiniz çıktıyı saklayın. Her istem düzenlemesinden sonra yeniden çalıştırın. Bir vakayı düzelten değişiklik bir başkasını bozabilir ve bunu yalnızca sabit bir test kümesiyle görürsünüz.

**Bu ne zaman geçerli değil?** Kısa olgusal sorular şablon gerektirmez. Hızlı bir "bu hata ne demek?" için düz bir cümle yeterlidir. Aşırı ayrıntı vermek çıktıyı katılaştırabilir de, bu yüzden işe yaramayan satırları çıkarın.

## Sık sorulan sorular

### Her seferinde bir rol satırına ihtiyacım var mı?

Hayır. Çoğu zaman tona yardımcı olur, ama olgular, biçim ve eksik bilgi için çıkış yolu genellikle daha önemlidir.

### Bir istem ne kadar uzun olmalı?

Olguları ve kısıtları taşımaya yetecek kadar, daha uzun değil. Yukarıdaki örnek yaklaşık 100 sözcük.

### Model neden hâlâ vermediğim olguları ekliyor?

Modeller boşlukları varsayılan olarak doldurur. "Yalnızca yukarıdaki olguları kullan" deyin ve UNKNOWN'a izin verin. Sonra önemli iddiaları kendiniz doğrulayın. [Halüsinasyon rehberimiz](@guide:hallucination) bunun neden olduğunu açıklıyor.

### Aynı şablonu herhangi bir yapay zeka aracında kullanabilir miyim?

Evet, düz metindir. Farklı araçlar uzun girdilere ve talimatlara biraz farklı davranır, bu yüzden gerçek bir örnekle test edin.

### Şirket verilerini isteme yapıştırmak güvenli mi?

Her zaman değil. Özel bir şey yapıştırmadan önce aracınızın konuşmalarınızı nasıl kullandığını kontrol edin. [Güvenlik rehberimiz](@guide:safety) temelleri anlatıyor.

## Kaynaklar

Son doğrulama: 2026-12-02.

- [Anthropic: prompt engineering overview](https://docs.anthropic.com/en/docs/build-with-claude/prompt-engineering/overview)
- [Anthropic: be clear and direct](https://docs.anthropic.com/en/docs/build-with-claude/prompt-engineering/be-clear-and-direct)
- [Anthropic: use examples (multishot prompting)](https://docs.anthropic.com/en/docs/build-with-claude/prompt-engineering/multishot-prompting)
- [OpenAI: prompt engineering guide](https://platform.openai.com/docs/guides/prompt-engineering)

## İlgili

- [Daha iyi istemler yazın](@guide:prompts)
- Prompt mühendisliği rehberi
- Sistem istemleri nedir
- [Token efsaneleri ve sayma](@res:tokens)
- [Yapay zeka halüsinasyonu nedir?](@guide:hallucination)

## Yazdırılabilir kontrol listesi {#print}

### Doldurulabilir şablon

```
Role: You are [role] helping [audience].
Goal: [what the result is for].
Context: [facts, pasted material, constraints].
Task: [the specific thing to do].
Format: [structure, length, tone].
Quality bar: [rules to follow; say if unsure].
```

### Yedi alışkanlık

- [ ] Amacı ve hedef kitleyi belirttim.
- [ ] Modelin bilemeyeceği bağlamı ekledim.
- [ ] Tam çıktı biçimini ve uzunluğunu tarif ettim.
- [ ] Üslup önemliyse bir ya da iki örnek ekledim.
- [ ] Büyük görevi adımlara böldüm.
- [ ] İyinin neye benzediğini tanımladım, "emin değilsen söyle" dahil.
- [ ] Yalnızca "tekrar dene" demek yerine belirli geri bildirimle yineleyeceğim.

### Zayıf bir yanıtı teşhis edin

- [ ] Çok genel: hedef kitle ve somut bir senaryo ekledim.
- [ ] Yanlış biçim: yapıyı ve uzunluğu belirttim.
- [ ] Çok uzun: sözcük sayısı veya madde sayısı belirledim.
- [ ] Uydurma bilgi: kaynak metin verdim ve "bilinmiyor" demeye izin verdim.
- [ ] Bir kuralı yok sayıyor: kuralı sona koydum, kısa ve açık yazdım.
- [ ] Tutarsız: bir örnek ve bir kontrol listesi ekledim.

### Göndermeden önce

- [ ] Parola, özel müşteri verisi veya gizli dosya yok.
- [ ] Bu aracın konuşmalarımı nasıl kullandığını biliyorum.
- [ ] Önemli olguları kendim doğrulayacağım.
