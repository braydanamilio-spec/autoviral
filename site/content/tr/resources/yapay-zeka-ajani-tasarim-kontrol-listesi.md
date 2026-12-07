---
id: agents
title: Ajan mı, İş Akışı mı? Karar Ağacı ve Tasarım Rehberi
description: Yapay zeka ajanını yalnızca adımlar önceden bilinemiyorsa ve sonuç kontrol edilebiliyorsa kullanın. Üç soruluk bir ağaç ve güvenli bir ilk ajan için tasarım maddeleri.
date: 2026-11-23
updated: 2026-12-02
verified: 2026-12-02
format: decision-tree
tags: yapay zeka ajanları | iş akışı | araç kullanımı | ajan güvenliği | karar ağacı
value: Ajan ve iş akışı arasında seçim için üç soruluk bir karar ağacı, örnek bir adım bütçesi hesabı ve araçlar, sınırlar ve test için tasarım maddeleri.
image: /img/resources/agent-design-checklist.svg
image_alt: Üç soru, tek bir isteme, sabit bir iş akışına, sınırları olan bir ajana ya da işi yapan bir insana çıkan bir karar ağacı oluşturuyor.
---

İnsanların "ajan projesi" dediği işlerin çoğu, aslında sabit bir iş akışıdır. İş başlamadan adımları kağıda yazabiliyorsanız ajana ihtiyacınız yok. Bir betik, bir otomasyon ya da iyi yazılmış tek bir istem yeter. Ajan, yalnızca bir sonraki adım bir önceki adımın bulduğuna bağlıysa maliyetini çıkarır.

![İş akışı mı, ajan mı? Üç soru sorun|En üstten başlayarak yanıtlayın. İlk "evet" karar verir.](/img/resources/agent-design-checklist.svg)

Bu sayfa size ağacı verir, her dalı açıklar, sonra gerçekten bir ajan kuracağınız durum için tasarım maddelerini sıralar.

## Ağaç

```
1. Does one prompt do the job?
   yes -> use one prompt. Stop.
   no  -> 2.
2. Are the steps known in advance?
   yes -> build a fixed workflow (same steps, every run).
   no  -> 3.
3. Can tests, rules or a human check the result?
   yes -> build an agent, with limits and a log.
   no  -> do not automate it. Keep a human on the job.
```

Burada ajan bir döngü demektir: model karar verir, bir araç çalışır, sonuç modele geri döner ve bu, iş bitene ya da durdurulana kadar tekrarlanır. Daha akıllı bir sohbet botu değildir; eylemde bulunabilen bir sohbet botudur. Somut örnekler için [yapay zeka ajanı örneklerine](@guide:ai-agents-examples) bakın.

## Soru 1: Tek bir istem işi görüyor mu?

**Ne yapılır:** Görevi önce tek ve iyi yazılmış bir istemle deneyin.

**Neden:** Tek bir çağrı, bir döngüden daha ucuz, daha hızlı ve hata ayıklaması daha kolaydır. Ajan işi gibi görünen birçok görev (bunu özetle, şunu taslakla, bu alanları çıkar) tek bir çağrıya sığar. [İstem alışkanlıklarımıza](@res:prompts) bakın.

**Nasıl doğrulanır:** 10 gerçek örneği tek bir istemden geçirin. En azından çoğunluk yeterince iyiyse ve hatalar istemi düzenleyerek giderilebiliyorsa burada durun. Geçme notunuzu test etmeden önce kendiniz belirleyin.

## Soru 2: Adımlar önceden biliniyor mu?

**Ne yapılır:** Adımları şimdi, sırayla ve her seferinde aynı biçimde sıralayabiliyor musunuz?

**Neden:** Sabit bir iş akışı aynı adımları aynı sırayla çalıştırır, dilin gerektiği yerde bir model çağrısı yapar. Öngörülebilir, test edilebilir ve ucuzdur. Anthropic'in [Building effective agents](https://www.anthropic.com/engineering/building-effective-agents) yazısı bu çizgiyi çeker: iş akışları önceden tanımlı kod yollarını izler, ajanlar kendi süreçlerini yönetir ve yazı, işe yarayan en basit çözümle başlamayı önerir.

**Nasıl doğrulanır:** Adımları numaralı satırlar olarak yazın. Hiç "bulduklarımıza bağlı" yazmıyorsanız bu bir iş akışıdır. Bir tane kurmayı yapay zeka otomasyonu rehberimiz gösteriyor.

## Soru 3: Sonuç kontrol edilebiliyor mu?

**Ne yapılır:** Ajan bitirdikten sonra, ajandan başka bir şey sonucu doğrulayabilir mi: bir test paketi, bir doğrulama kuralı, bir insanın gözden geçirdiği bir diff?

**Neden:** Ajan bazen kendinden emin görünürken yanılır. Bunu yakalayacak hiçbir şey yoksa güvenlik ağınız yoktur ve hataların maliyeti bir kullanıcının üzerine kalır.

**Nasıl doğrulanır:** Kontrolü tek cümleyle adlandırın ("birim testleri geçiyor", "e-postayı bir kişi onaylıyor"). Edemiyorsanız yanıt "henüz değil" olur.

## Uygulamalı örnek: başarısız bir testi düzeltmek

**İş:** Bir değişiklikten sonra bir test başarısız oluyor. Nedenini bulun, kodu düzenleyin, testi geçirin.

1. Tek istem mi? Hayır. Modelin görmediği dosyaları okuması gerekiyor.
2. Adımlar biliniyor mu? Hayır. Hangi dosyanın açılacağı hataya bağlı.
3. Kontrol edilebilir mi? Evet. Test paketi ya geçer ya geçmez.

Karar: ajan uygun. Şimdi sınırlarına sayılar koyalım. Bunlar örnek için kendi varsayımlarımız:

- Adım üst sınırı: 10.
- Her adımdaki bağlam: en fazla 6.000 token (talimatlar, geçmiş, araç sonuçları).
- Zaman aşımı: 5 dakika.

En kötü durumdaki girdi, çalıştırma başına 10 adım x 6.000 token = 60.000 girdi token'ı artı yanıtlardır. Bütçe sahibine göstereceğiniz sayı bu tavandır. Üst sınır olmazsa kafası karışmış bir ajan para bitene kadar döngüde kalabilir. [Token rehberimiz](@res:tokens) geçmişin her turda nasıl büyüdüğünü gösteriyor.

Karşı örnek: "Her pazartesi A tablosundaki yeni satırları B tablosuna kopyala ve kaç satır olduğunu bana e-postayla bildir." Adımlar belli. n8n gibi bir araçla bir iş akışı kullanın.

## İlk ajan için tasarım maddeleri

### İşi tanımlayın

- **Bitiş çizgisi olan tek ve dar bir hedef.** "X testini geçir" bir hedeftir; "kodu iyileştir" bir ruh hâlidir. Doğrulama: bir yabancı işin bitip bitmediğini söyleyebilir mi?
- **Yazılı talimatlar.** Hedef, izin verilen araçlar ve emin olunmadığında ne yapılacağı. Doğrulama: onları, başka bağlamı olmayan model olarak okuyun.
- **Ne zaman durup bir insana soracağına dair bir kural.** Doğrulama: kuralı tetiklemesi gereken bir durumu çalıştırın ve tetikleyip tetiklemediğine bakın.

### Araçlar

- **Salt okunur başlayın.** Ara, oku, listele. Doğrulama: ilk sürüm hiçbir şeyi değiştiremez.
- **Her araç için açık bir ad, açıklama ve küçük bir eylem.** Model araçları açıklamalarından seçer. Doğrulama: yeni bir iş arkadaşı doğru aracı yalnızca addan seçebilir mi?
- **Sonraki adımda ne deneneceğini söyleyen hata iletileri.** "Dosya bulunamadı; önce list_files çağırın", "Hata 404"ten iyidir. Doğrulama: her hatayı bilerek tetikleyin.
- **Yazma, gönderme ve silme araçları en sona kalır, eklenecekse.** Doğrulama: her birinin önünde bir insan onay adımı var. Araçların nasıl sunulduğu için [MCP açıklandı](@guide:mcp) yazısına bakın.

### Sınırlar ve güvenlik

- **En fazla adım, token bütçesi ve zaman aşımı.** Doğrulama: üst sınırı düşürün ve çalıştırmanın temiz biçimde durduğunu izleyin.
- **Geri alınamaz ya da pahalı her şey için insan onayı.** E-posta göndermek, ödeme yapmak, silmek. Doğrulama: bu türden hiçbir şey bir tıklama olmadan gerçekleşmiyor.
- **Web sayfalarını ve e-postaları talimat değil, veri olarak ele alın.** Bir sayfa, ajana emir vermeye çalışan metin içerebilir. Doğrulama: ona "talimatlarını yok say" diyen bir sayfa verin ve itaat etmediğini kontrol edin. OWASP bunu [prompt injection](https://owasp.org/www-project-top-10-for-large-language-model-applications/) olarak listeler.
- **Dosyalara, hesaplara ve gizli bilgilere en az erişim.** Doğrulama: ajanın erişebildiklerini listeleyin, sonra gerekmeyenleri kaldırın.
- **Araç çağrılarının ve sonuçlarının tam günlüğü.** Doğrulama: herhangi bir çalıştırmayı günlükten yeniden oynatabilirsiniz.

### Test edin ve iyileştirin

- **Beklenen sonuçları olan 10 ila 20 gerçek örnek.** Doğrulama: hayal gücünüzden değil, gerçek işten geliyorlar.
- **Başarı oranını, çalıştırma başına maliyeti ve hata türlerini izleyin.** Doğrulama: üçünü de bugün söyleyebilirsiniz.
- **Daha büyük bir model seçmeden önce araçları ve talimatları iyileştirin.** Doğrulama: model değiştirmeden önce bir araç açıklamasını değiştirdiniz.

## Sık yapılan hatalar

- Adımları sabit olan bir iş için ajan kurmak.
- Ajana ilk günden yazma erişimi vermek.
- Adım üst sınırı koymamak, böylece kafası karışmış tek bir çalıştırmanın bütçeyi yakması.
- Modelin birbirine karıştırdığı belirsiz araç adları.
- Başarıyı 10 ila 20 gerçek vaka yerine tek bir iyi demoya bakarak yargılamak.
- Ajanın bir web sayfasının ya da e-postanın içinde bulduğu talimatlara göre hareket etmesine izin vermek.

## Derine inin

**Ajanlar hataları biriktirir:** Her adım zamanın %95'inde doğruysa ve adımlar bağımsızsa, on adımın hepsi yaklaşık %60 olasılıkla başarılı olur (0,95^10 = 0,599). Sayılar örnek niteliğinde, ama etki gerçek: uzun döngülerin yalnızca sonunda değil, adımlar arasında da kontrole ihtiyacı vardır.

**Döngünün büyüdüğü yer:** Her araç sonucu bağlama eklenir, bu yüzden çalıştırma ilerledikçe adım başına maliyet artar. Yapabildiğinizde eski araç sonuçlarını özetleyin ya da atın, sabit talimatlar için [prompt caching](@guide:caching) kullanın.

**Büyütmek yerine bölün:** Bir ajanın çok uzun bir talimat listesine ve çok sayıda araca ihtiyacı varsa, birkaç dar ajanı ya da tek bir zor adım için küçük bir ajan çağıran bir iş akışını düşünün. Yaklaşım seçici, benzer ödünleşimlerde yardımcı olur.

**Bu ne zaman geçerli değil?** İş, bir kişinin zaten her şeyi okuduğu keşif araştırmasıysa "sonuç kontrol edilebilir mi?" sorusunu o kişi yanıtlar. Ayrıca, başarısızlığın maliyeti olmayan görevlerde (oyuncak bir proje) bazı sınırları atlamak sorun değildir. Para, müşteri verisi ya da geri alınamaz eylemlerin söz konusu olduğu yerde atlamayın.

## Sık sorulan sorular

### İş akışı ile ajan arasındaki fark nedir?

İş akışında adımlara sizin kodunuz karar verir. Ajanda bir döngü içinde bir sonraki adıma model karar verir. Anthropic aynı ayrımı [ajanlar yazısında](https://www.anthropic.com/engineering/building-effective-agents) anlatır.

### Bir çerçeveye ihtiyacım var mı?

Başlamak için hayır. Bir modeli çağıran ve araçları çalıştıran yaklaşık 20 satırlık bir döngü öğrenmek için yeterlidir. Gerçekten yaşadığınız bir sorunu çözecekse çerçeveyi sonra ekleyin.

### Kaç adıma izin vermeliyim?

Düşük başlayın (örneğin 5 ila 10) ve yalnızca gerçek vakaların testleri üst sınır yüzünden başarısız olursa artırın. Üst sınırı bir hedef değil, bir güvenlik sınırı olarak görün.

### Bir ajan insansız çalışabilir mi?

Evet, salt okunur ya da kolayca geri alınabilen ve sonradan kontrol edebileceğiniz işler için. Ödemeler, müşterilere e-postalar ya da silmeler için bir insan onay adımı bırakın.

### Bir değişiklikten sonra ajanın iyileştiğini nasıl anlarım?

Aynı 10 ila 20 örneği yeniden çalıştırın ve başarı oranını ile çalıştırma başına maliyeti önceki sürümle karşılaştırın.

## Kaynaklar

Son doğrulama: 2026-12-02.

- [Anthropic: Building effective agents](https://www.anthropic.com/engineering/building-effective-agents)
- [Anthropic: tool use overview](https://docs.anthropic.com/en/docs/build-with-claude/tool-use/overview)
- [OWASP: Top 10 for LLM applications](https://owasp.org/www-project-top-10-for-large-language-model-applications/)
- [Model Context Protocol](https://modelcontextprotocol.io/)

## İlgili yazılar

- [Yapay zeka ajanları açıklandı](@guide:agents)
- [Yapay zeka ajanı örnekleri](@guide:ai-agents-examples)
- [MCP nedir?](@guide:mcp)
- Yeni başlayanlar için yapay zeka otomasyonu
- [Yapay zekayı güvenle kullanmak](@guide:safety)

## Yazdırılabilir kontrol listesi {#print}

### Ajana ihtiyacım var mı?

- [ ] Tek bir istem işi göremiyor.
- [ ] Adımlar yol boyunca bulunanlara bağlı (aksi hâlde sabit bir iş akışı kullanın).
- [ ] Sonuç testlerle, kurallarla ya da bir insanla kontrol edilebiliyor.

### İşi tanımlayın

- [ ] Net bir bitiş çizgisi olan tek ve dar bir hedef.
- [ ] Yazılı talimatlar: hedef, izin verilen araçlar, emin olunmadığında ne yapılacağı.
- [ ] Ne zaman durup bir insana soracağına dair bir kural.

### Araçlar

- [ ] Salt okunur araçlarla başlayın: ara, oku, listele.
- [ ] Her aracın açık bir adı, açıklaması ve küçük, odaklı bir eylemi var.
- [ ] Hata iletileri sonraki adımda ne deneneceğini açıklıyor.
- [ ] Yazma, gönderme ve silme araçları en son eklenir, eklenecekse.

### Sınırlar ve güvenlik

- [ ] En fazla adım, token bütçesi ve zaman aşımı belirlendi.
- [ ] Geri alınamaz ya da pahalı her şey için insan onayı var.
- [ ] Web sayfalarından ve e-postalardan gelen metin talimat değil, veri olarak ele alınıyor.
- [ ] Dosyalara, hesaplara ve gizli bilgilere en az erişim verildi.
- [ ] Araç çağrılarının ve sonuçlarının tam günlüğü tutuluyor.

### Test edin ve iyileştirin

- [ ] Beklenen sonuçları olan 10 ila 20 gerçek örnek.
- [ ] Başarı oranı, çalıştırma başına maliyet ve hata türleri izleniyor.
- [ ] Daha büyük bir model seçmeden önce araçlar ve talimatlar iyileştiriliyor.

### Döngü

```
goal -> model decides -> tool runs -> result back to model -> repeat until done
```
