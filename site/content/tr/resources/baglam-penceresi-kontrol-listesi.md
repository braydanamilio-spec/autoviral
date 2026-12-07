---
id: context
title: "Yapay Zeka Talimatlarınızı Neden Unuttu: Bağlam Penceresi Sorun Giderme"
description: Uzun bir sohbet neden kötüleşir: beş belirti, nedenleri ve çözümleri, ayrıca 200 sözcüklük bir devir istemi ve tipik 20 turluk bir sohbet için token hesabı.
date: 2026-11-19
updated: 2026-12-02
verified: 2026-12-02
format: troubleshooting
tags: bağlam penceresi | uzun sohbet | unutma | devir özeti | token'lar | uzun belgeler
value: Uzun sohbetler ve büyük yapıştırmalar için belirtiden çözüme tablo, kopyalamaya hazır bir devir istemi ve "unutmanın" çoğunun dolu bir pencere olmadığını gösteren token hesabı.
image: /img/resources/context-window-checklist.svg
image_alt: Uzun bir yapay zeka sohbetinin beş belirtisini (yok sayılan kural veya yarıda kesilen yanıt gibi) olası nedenlerine ve çözümlerine eşleyen tablo.
---

Sohbetiniz on dakika boyunca harikaydı. Sonra yapay zeka biçiminizi izlemeyi bıraktı, kendini tekrar etti ya da belgenizin son sayfasını yok saydı. Her zamanki tahmin "pencere doldu" olur. Çoğu zaman dolmamıştır. İçine 6.000 sözcüklük bir belge yapıştırılmış 20 turluk bir sohbet yaklaşık 17.000 token eder (hesabı aşağıda gösteriyoruz), bu da çoğu güncel modelin sınırlarının çok altındadır. Neden genellikle dağınıklık, konum ya da sapmadır ve her birinin çözümü farklıdır.

![Uzun bir sohbetin belirtileri, nedenleri ve çözümleri|Beş belirti, neden ve çözümle eşlendi](/img/resources/context-window-checklist.svg)

Bu sayfayı bir onarım kılavuzu gibi kullanın: belirtiyi bulun, nedeni kontrol edin, çözümü uygulayın, sonra doğrulayın. Arka plan için [bağlam penceresi nedir](@guide:context) yazısını okuyun.

## Önce, pencerenin içinde ne var

Bağlam penceresi, modelin tek bir yanıt için okuduğu her şeydir. Aşağıdaki her parça sayılır ve beklediğiniz yanıt da yer kaplar.

| Parça | Sayılır mı? |
| --- | --- |
| Sistem talimatları | Evet |
| Önceki tüm mesajlar | Evet |
| Yapıştırılan veya eklenen dosyalar | Evet |
| Araç ve arama sonuçları | Evet |
| Yazılmakta olan yanıt | Evet |

Pencere boyutları modele ve plana göre farklılık gösterir ve sık sık değişir. Anthropic'in [bağlam penceresi belgeleri](https://platform.claude.com/docs/en/build-with-claude/context-windows) farklı modeller için farklı sınırlar listeliyor, bu yüzden kullandığınız modelin tam değerine bakın. Bazı uygulamalar eski mesajları size söylemeden kırpar veya özetler de; davranış birdenbire değişirse bundan da şüphelenin.

## Belirti 1: "Belgemin son bölümünü yok saydı"

**Olası neden:** Görevin gerektirdiğinden çok daha fazlasını yapıştırdınız, bu yüzden işe yarayan kısım uzun bir girdinin ortasında kalıyor. Liu ve arkadaşları ([Lost in the Middle](https://arxiv.org/abs/2307.03172)), modellerin, uzun bir girdinin ortasındaki bilgiyi baştaki veya sondaki bilgiye göre daha az güvenilir biçimde kullandığını buldu.

**Çözüm:**

- Sorun: belgenin tamamına mı ihtiyacım var, yoksa tek bir bölüme mi? Bölümü yapıştırın.
- Kalıp metinleri kaldırın: başlıklar, imzalar, tekrar eden metin.
- Amacı ve çıktı biçimini bir ya da iki cümleyle yazın.
- Soruyu materyalin yanına koyun ya da sonrasında tekrarlayın. Anthropic'in [istem rehberi](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices), uzun girdilerde uzun belgeleri başa, sorguyu sona koymayı öneriyor ve kendi testlerinde bunun kaliteyi artırabildiğini söylüyor. Bunu kendi görevinizde doğrulayacağınız bir ipucu olarak değerlendirin.

**Doğrulama:** Yanıtı yalnızca orta bölümde olan bir soru sorun. Yine de kaçırıyorsa belgeyi bölün ve her bölüm için bir kez sorun.

## Belirti 2: "Başta verdiğim talimatı izlemeyi bıraktı"

**Olası neden:** 1. turdaki talimatlar, o günden beri söylenen her şeyle yarışır. Bir kez, hem de çok geride verilmiş bir kuralı kaybetmek kolaydır.

**Çözüm:** Kuralı bir sonraki mesajınızın başında kısa bir satırla yeniden belirtin. Her zaman gereken kurallar için onları sohbete değil, bir sistem istemine veya proje talimatına koyun. Bkz. sistem istemleri nedir.

**Doğrulama:** Yeniden belirttikten sonra tek bir test çıktısı isteyin ve kontrol edin. Kural birkaç tur boyunca yeniden işliyorsa neden sapmaydı.

## Belirti 3: "Sohbet uzadı ve kalite düştü"

**Olası neden:** Konu sapması. Sohbette üç konu var ve eski ayrıntılar yanıtları yan yöne çekiyor.

**Çözüm:**

- Konu hâlâ aynı mı? Değilse yeni bir sohbet başlatın.
- Yaklaşık 20 turu geçtiniz mi? Bir özet isteyin ve yeni bir sohbette devam edin. 20, belgelenmiş bir sınır değil, bizim pratik kuralımız.
- Aşağıdaki devir istemini kullanın.

**Doğrulama:** Yeni sohbette eski kararlara ihtiyaç duyan bir soru sorun. Özet iyiyse yanıt örtüşür.

### 200 sözcüklük devir özeti

```text
Summarize our conversation in under 200 words:
1. Goal
2. Decisions made
3. Constraints and preferences
4. Open questions
5. Next step
```

Sonucu yeni bir sohbetin ilk mesajı olarak yapıştırın. Yapıştırmadan önce okuyun: yanlış bir özet, yanlış bir olguyu yeni sohbete taşır.

## Belirti 4: "Yanıt ortada kesildi"

**Olası neden:** Girdi ve çıktı aynı pencereyi paylaşır. Kocaman bir yapıştırma, uzun bir yanıta az yer bırakır.

**Çözüm:** Uzun bir yanıta yer bırakın: girdiyi kısaltın ya da çıktıyı parçalar halinde isteyin ("önce 1'den 3'e kadar bölümleri yaz"). **Doğrulama:** Yanıt artık cümlenin ortasında değil, normal bir bitişle sona eriyor.

## Belirti 5: "Kendini tekrar ediyor veya çelişiyor"

**Olası neden:** Önceki mesajlar bir kararın her iki sürümünü de içeriyor (birinci taslak ve ikinci taslak) ve modelin sonuncuyu tercih etmesi için bir nedeni yok.

**Çözüm:** Hangisinin nihai olduğunu söyleyin: "1. taslağı yok say. Güncel olan 3. sürüm." Ya da yalnızca nihai metinle yeni bir sohbet başlatın.

## Uygulamalı örnek: 20 turluk bir sohbet ne kadar büyük?

Varsayımlar (bize ait, açıklama amaçlı): mesajlarınız ortalama 80 sözcük, yanıtlar ortalama 250 sözcük, 6.000 sözcüklük bir belge yapıştırdınız ve 100 token yaklaşık 75 İngilizce sözcüktür (OpenAI'ın [yardım makalesi](https://help.openai.com/en/articles/4936856-what-are-tokens-and-how-to-count-them)). Gerçek tokenizer'lar değişir, bu yüzden bunu bir tahmin olarak değerlendirin.

- Tur başına sözcük: 80 + 250 = 330, yani 20 tur 6.600 sözcük eder.
- Belgeyi ekleyin: 6.600 + 6.000 = 12.600 sözcük.
- Token: 12.600 / 0,75 = **16.800 token**.

Modelinizin penceresi 200.000 token ise bu %8,4 eder. Pencereden hiçbir şey düşmedi. Yani buradaki "unuttu", kapasiteyle değil dikkatle ve dağınıklıkla ilgili. Belgeyi ilgili 1.500 sözcüklük tek bir bölüme kırpmak toplamı 8.100 sözcüğe, yani yaklaşık 10.800 token'a indirirdi.

## Sık yapılan hatalar

- Ölçmeden "pencere doldu" teşhisine atlamak.
- Birkaç işi karıştıran bir sohbeti sürdürmek.
- Tek bir tablo hakkındaki bir soru için bütün bir raporu yapıştırmak.
- Bir devir özetini okumadan ona güvenmek.
- Reklamı yapılan büyük bir pencerenin, tamamında eşit kalite anlamına geldiğini varsaymak.

## Derine inin

**Maliyet ve hız.** Her tur tüm geçmişi yeniden gönderir, bu yüzden uzun bir sohbet her turda daha pahalıya gelir ve daha yavaş yanıt verir. Açılış kısmı istekler arasında aynıysa [prompt caching](@guide:caching) bu tekrar eden öneki daha ucuz hale getirebilir.

**Araçlar ve arama sonuçları.** Ajanlar pencereyi araç çıktısıyla doldurur. Araçlardan küçük sonuçlar isteyin, eski sonuçları temizleyin veya özetleyin.

**Yapıştırmak yerine getirme.** Büyük bir derlemin parçalarına sürekli ihtiyaç duyuyorsanız, [RAG](@guide:rag) her seferinde yalnızca ilgili parçaları gönderir.

**Bu ne zaman geçerli değil?** Aracınız bağlamı sizin yerinize yönetiyorsa (otomatik özetler, bellek özellikleri), bazı adımlar zaten yapılmıştır. Belgelerine bakın. 20 tur rakamı ve 200 sözcük sınırı bizim için işe yarayan alışkanlıklardır, belirtim değildir.

## Sık sorulan sorular

### Kaç token kullandığımı nasıl anlarım?

Sağlayıcınızın token sayacını ya da API yanıtındaki kullanım alanını kullanın. Sohbet uygulamaları çoğu zaman hiçbir şey göstermez, bu yüzden tahmin edin: 100 token yaklaşık 75 İngilizce sözcüktür.

### Her görev için her zaman yeni bir sohbet mi başlatmalıyım?

İlgisiz görevler için evet. Birbirine bağlı tek bir görev için tek sohbet tutun ve uzadığında özetleyin.

### Daha büyük bir pencere unutmayı çözer mi?

Kesin sınırı kaldırır, dikkat sorunlarını kaldırmaz. Konum ve dağınıklık hâlâ önemlidir, bu yüzden girdileri odaklı tutun.

### Uzun bir istemde sorumu nereye koymalıyım?

Materyalin yanına ya da sonrasında tekrarlayarak. Kendi görevinizde hangisinin daha iyi çalıştığını kontrol edin.

### Devir özeti özel veriler için güvenli mi?

Sohbetin içerdiği her şeyi kopyalar. Yeni bir araca yapıştırmayacağınız her şeyi çıkarın. Bkz. [yapay zekayı güvenle kullanmak](@guide:safety).

## Kaynaklar

Son doğrulama: 2026-12-02.

- [Anthropic: Context windows](https://platform.claude.com/docs/en/build-with-claude/context-windows)
- [Anthropic: Prompting best practices (long context)](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices)
- [Liu et al., Lost in the Middle (arXiv 2307.03172)](https://arxiv.org/abs/2307.03172)
- [OpenAI: What are tokens and how to count them](https://help.openai.com/en/articles/4936856-what-are-tokens-and-how-to-count-them)

Token hesabı, belirtilen varsayımlardan çıkardığımız kendi tahminimizdir, bir ölçüm değildir.

## İlgili

- [Bağlam penceresi nedir?](@guide:context)
- [Token nedir?](@guide:tokens)
- [Prompt caching nedir?](@guide:caching)
- [Yeni başlayanlar için RAG](@guide:rag)
- [Küçük bir RAG kurun ve test edin](@res:rag)

## Yazdırılabilir kontrol listesi {#print}

### Yapıştırmadan önce

- [ ] Belgenin tamamına mı ihtiyacım var, yoksa yalnızca bir bölüme mi?
- [ ] Kalıp metinleri (başlıklar, imzalar, tekrar eden metin) sildim mi?
- [ ] Amacı ve çıktı biçimini bir iki cümleyle yazdım mı?
- [ ] Soru materyalin yanında mı, ya da sonrasında tekrarlandı mı?

### Uzun bir sohbet sırasında

- [ ] Konu hâlâ aynı mı? Değilse yeni bir sohbet başlatın.
- [ ] Model baştaki bir talimatı izlemeyi bıraktı mı? Yeniden belirtin.
- [ ] Yaklaşık 20 turdan fazla kullandım mı? Bir özet isteyin.
- [ ] Uzun bir yanıta yer bırakıyor muyum?

### Uzadığında

- [ ] 200 sözcüklük devir özetini kullandım ve yeni bir sohbetin ilk mesajı olarak yapıştırdım.
- [ ] Pencereyi neyin doldurduğunu hatırlıyorum: talimatlar, önceki mesajlar, dosyalar, araç sonuçları ve yanıt.
- [ ] Modelimin belgelerine baktım, çünkü pencere boyutları farklıdır ve sık değişir.
