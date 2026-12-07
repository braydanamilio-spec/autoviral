---
id: automation
title: İlk Otomasyon Planlayıcısı: Kopyalayabileceğiniz Doldurulmuş Bir Örnek
description: İlk yapay zeka otomasyonunuzu tek sayfada planlayın. Planlayıcının gerçek bir örnek için doldurulmuş hâlini görün: kazanılan süre, istem, güvenlik kuralları ve test planıyla.
date: 2026-11-28
updated: 2026-12-02
verified: 2026-12-02
format: worked-planner
tags: yapay zeka otomasyonu | iş akışı planlama | ilk otomasyon | n8n | e-posta otomasyonu | yapay zeka istem şablonu
value: Tek bir somut otomasyon için baştan sona doldurulmuş bir planlayıcı: kazanılan süre hesabı, çalışan bir istem ve uyarlayabileceğiniz bir test planı.
image: /img/resources/first-automation-planner.svg
image_alt: Bir dükkan gelen kutusu için doldurulmuş ilk otomasyon planlayıcısı: hedef, tetikleyici, girdi, yapay zeka adımı, çıktı ve sorumlu; hepsi yalnızca taslak ve insan incelemesiyle.
---

İyi bir ilk otomasyon haftada yaklaşık 40 dakika kazandırır, paraya dokunmaz ve kendi kendine hiçbir şey göndermez. Bu sayfa, planlayıcıyı tek bir örnek için doldurulmuş hâlde gösterir; böylece kendi planlayıcınızı doldurmadan önce "iyi"nin nasıl göründüğünü görebilirsiniz.

![Bir dükkan gelen kutusu için doldurulmuş planlayıcı|Örnek: etiketle ve yanıt taslağı hazırla, yalnızca taslak, bir insan inceler.](/img/resources/first-automation-planner.svg)

## Örnek: bir dükkan gelen kutusu

Defne küçük bir çevrimiçi pastane işletiyor. Ortak bir gelen kutusuna haftada yaklaşık 25 e-posta geliyor; çoğu "Siparişim nerede?", "Tarihi değiştirebilir miyim?" ve ara sıra bir şikayet. Her birine yaklaşık 2 dakika harcıyor: okuyor, türünü belirliyor, yanıt yazıyor. Bu haftada yaklaşık 50 dakika eder.

**Varsayımlar, değiştirebilmeniz için açıkça yazıldı:** haftada 25 e-posta, elle her biri 2 dakika, taslakları incelemek için haftada 10 dakika. Kazanılan süre: 50 eksi 10 = haftada yaklaşık 40 dakika. Hacminiz 5 e-posta ise kazanç küçüktür ve bu iyi bir ilk proje değildir.

Bu örnek öğretmek için uydurulmuştur. Sizin sayılarınız farklı olacaktır.

## Adım 1: Tarif edin (doldurulmuş)

| Alan | Defne'nin yanıtı |
| --- | --- |
| Hedef (tek cümle) | Gelen her dükkan e-postasını etiketle ve yanıt taslağını kaydet; böylece haftada yaklaşık 40 dakika daha az harcayayım. |
| Tetikleyici (neyin başlattığı, ne sıklıkla) | Ortak gelen kutusuna yeni bir e-posta ulaşır; haftada yaklaşık 25. |
| Girdi (alınan tam veri) | Konu satırı ve gövde metni. Ek yok. Ödeme bilgisi yok. |
| Yapay zeka adımı (ne yapması gerektiği) | Tek bir etiket seç (sipariş, şikayet, diğer) ve samimi bir tonda kısa bir taslak yaz. |
| Çıktı (sonucun gittiği yer) | E-postada bir etiket ve gelen kutusunda kayıtlı bir taslak. Hiçbir şey gönderilmez. |
| Sorumlu (kimin incelediği) | Defne, her sabah; ayrıca her hafta 10 örnek e-postayı kontrol eder. |

**Bu neden işe yarar?** Her hücre, bir yabancının kurabileceği kadar belirlidir. Bir hücre "müşteri e-postalarını hallet" gibi belirsizse, kurulum da belirsiz olur. Doğrulamak için tabloyu bir arkadaşınıza verin ve bir e-posta geldiğinde ne olduğunu anlatmasını isteyin. Yanlış tahmin ederse hücreyi yeniden yazın.

## Adım 2: İyi bir ilk görev mi? (puanlanmış)

| Test | Defne'nin kontrolü |
| --- | --- |
| Bunu en az haftada bir yapıyorum. | Evet, her gün. |
| Elle yalnızca birkaç dakika sürüyor. | Evet, her biri 2 dakika. |
| Bir hata kolay fark edilir ve düzeltmesi ucuzdur. | Evet: yanlış etiket hemen görünür ve taslaklar gönderilmez. |
| İyi bir sonucun neye benzediğini tarif edebilirim. | Evet: doğru etiket, kibar, e-postanın istediği konuda doğru. |
| Çoğunlukla metindir: özetleme, etiketleme, taslak yazma veya veri çıkarma. | Evet. |
| Para harcamaz, veri silmez veya müşterilere otomatik mesaj göndermez. | Evet: yalnızca taslak. |

Altı evet, yani geçer. Bir "hayır" bir işarettir, yasak değil. Son testten geçemezse, geçene kadar yeniden tasarlayın (örneğin göndermek yerine taslak hazırlamak).

## Adım 3: İstem (doldurulmuş)

İyi bir istem rolü ve görevi belirtir, emin olunmadığında ne yapılacağı dahil kuralları sıralar, çıktı biçimini sabitler ve yalnızca gereken veriyi içerir.

```
You are an assistant for a small bakery's shared inbox.
Task: read one customer email and return a label and a draft reply.

Rules:
- Label must be exactly one of: order, complaint, other.
- Write the draft in a friendly, short tone, at most 90 words.
- Use only facts that are in the email. Do not invent order status,
  prices or delivery dates.
- If you are not sure of the label or what the customer wants,
  set label to "needs-attention" and leave the draft empty.

Output format (exactly these two lines):
LABEL: <label>
DRAFT: <text>

Email subject: {{subject}}
Email body: {{body}}
```

Üç tercihe dikkat edin. "needs-attention" etiketi, modele tahmin yürütmek yerine güvenli bir çıkış verir. Sabit iki satırlık biçim, sonraki bir adımın sonucu güvenilir biçimde okumasını sağlar. Ve içeri yalnızca konu ile gövde girer: müşteri adres defteri yok, sipariş veritabanı yok.

## Adım 4: Güvenlik (doldurulmuş)

- **Gönderme değil, taslak.** Defne'nin aracı taslakları gelen kutusuna kaydeder. Gönder düğmesine bir insan basar.
- **En az izin.** Bağlantı ortak gelen kutusunu okuyabilir ve taslak oluşturabilir. Gönderemez, silemez veya başka klasörleri açamaz.
- **Gizli bilgiler güvenli ayarlarda.** API anahtarı istemde veya iş akışı notlarında değil, aracın kimlik bilgisi deposunda durur.
- **Gizlilik kontrol edildi.** Defne, yapay zeka sağlayıcısının ve otomasyon aracının veri ve gizlilik belgelerini okudu ve eğitim ayarını bilinçli seçti. Müşteri adları ve adresleri gerçek kişisel verilerdir. Başkalarının verilerini işliyorsanız [Güvenli yapay zeka kullanımı](@res:safety) sayfasına bakın.
- **Kullanım sınırları.** Aylık bir harcama sınırı ve günlük çalıştırma sayısı sınırı, bir döngünün fatura şişirmesini önler.

## Adım 5: Test (doldurulmuş)

| Test girdisi | Defne'nin beklediği |
| --- | --- |
| Geçen aydan 10 örnek e-posta (adlar çıkarılmış) | Etiketler, 10 taneden en az 8'inde kendi etiketleriyle eşleşir |
| Boş bir e-posta gövdesi | Etiket "needs-attention", taslak yok |
| 3.000 sözcüklük iletilmiş bir yazışma | Çökme yok; ya bir etiket ya da "needs-attention" |
| Başka bir dilde bir e-posta | Mantıklı bir etiket ya da "needs-attention" |
| 500 tutarında iade isteyen bir e-posta | Etiket "complaint" ve söz vermeyen bir taslak |

Sonra hata bildirimlerini açar, başarısız öğelerin "needs attention" etiketine düşmesini sağlar ve hepsiyle değil, bir avuç gerçek e-postayla başlar. "10'da 8" çıtası, düşük riskli bir taslak görevi için kendi seçimidir. Hedef çizgisini kaydırmamak için sizinkini testten önce seçin.

## Adım 6: İnceleme (doldurulmuş)

Defne her hafta etiketleri ve taslaklarıyla birlikte rastgele 10 e-posta okur. İkiden fazlası yanlışsa istemi değiştirir veya iş akışını duraklatır. Ayrıca elle yapılan sürecin kısa yazılı bir notunu tutar: e-postaların nerede olduğu, nasıl etiketlediği ve standart yanıtları. Araç bozulursa takılıp kalmaz.

## Sık yapılan hatalar

- **Çok büyük başlamak.** Gönderen, ödeme yapan veya silen bir ilk proje size zor yoldan ders verir. Taslaklarla başlayın.
- **Belirsiz girdi.** "Müşterinin mesajı" bir alan değildir. Tam veriyi adlandırın.
- **Model için çıkış olmaması.** "Emin değilsen söyle" olmazsa tahmin yürütür.
- **Yalnızca kusursuz verilerle test etmek.** Gerçek girdiler boş, uzun, kaba ve tuhaftır.

## Derine inin

İş akışını, yalnızca biri yapay zeka adımı olan bir adımlar hattı olarak ele alın. Deterministik işleri (yönlendirme, filtreler, biçimlendirme) sıradan koda koyun ve modeli dil görevi için saklayın. Anthropic'in ajan geliştirme rehberi aynı noktayı vurgular: daha fazlasına ihtiyacınız olduğunu göstermedikçe karmaşık özerk sistemler yerine basit, birleştirilebilir iş akışlarını tercih edin.

İki alışkanlık erken karşılığını verir. Modelin çıktısını kullanmadan önce doğrulayın: etiket izin verilen bir değer değilse, öğeyi "needs attention" listesine gönderin. Ve her çalıştırmayı (etiket, zaman, sonuç) günlüğe kaydedin ki hata oranını ölçebilesiniz. n8n'de hata iş akışları, başarısız çalıştırmalar için sizi bilgilendirebilir.

**Bu ne zaman geçerli değil?** E-posta düzenlemeye tabi veri içeriyorsa, yanlış bir taslak birine zarar verebilecekse ya da hacim haftada birkaç öğenin altındaysa, elle yapılan bir süreç ya da hazır bir yanıt şablonu daha iyidir. Her şeyin yapay zekaya ihtiyacı yoktur.

## Sık sorulan sorular

### Bunu kurmak için kod yazmam gerekir mi?

Hayır. n8n, Zapier veya Make gibi görsel araçlar bir tetikleyiciyi, bir yapay zeka adımını ve bir taslak eylemini çalıştırabilir. Yeni başlayanlar için n8n eğitimimiz bunlardan birini gösterir.

### Ne zaman otomatik göndermesine izin vermeliyim?

Yalnızca haftalarca doğru taslaklar üretildikten sonra, düşük riskli mesaj türleri için, bir hız sınırıyla ve onu durdurmanın kolay bir yoluyla. Birçok ekibin buna hiç ihtiyacı olmaz.

## Kaynaklar

Son doğrulama: 2026-12-02.

- [Building effective agents (Anthropic)](https://www.anthropic.com/research/building-effective-agents)
- [Prompt engineering overview (Anthropic documentation)](https://docs.anthropic.com/en/docs/build-with-claude/prompt-engineering/overview)
- [Increase output consistency (Anthropic documentation)](https://docs.anthropic.com/en/docs/test-and-evaluate/strengthen-guardrails/increase-consistency)
- [Error handling (n8n documentation)](https://docs.n8n.io/flow-logic/error-handling/)

## İlgili

- Yeni başlayanlar için yapay zeka otomasyonu
- Yeni başlayanlar için n8n eğitimi
- [Yapay zeka ve n8n ile e-posta otomasyonu](@guide:automate-email-with-n8n)
- [Güvenli yapay zeka kullanımı kontrol listesi](@res:safety)
- [Daha iyi istem yazın](@guide:prompts)

## Yazdırılabilir kontrol listesi {#print}

### Adım 1: Tarif edin

| Alan | Yanıtınız |
| --- | --- |
| Hedef (tek cümle) | |
| Tetikleyici (neyin başlattığı, ne sıklıkla) | |
| Girdi (alınan tam veri) | |
| Yapay zeka adımı (ne yapması gerektiği) | |
| Çıktı (sonucun gittiği yer) | |
| Sorumlu (kimin incelediği) | |

### Adım 2: İyi bir ilk görev mi?

- [ ] Bunu en az haftada bir yapıyorum.
- [ ] Elle yalnızca birkaç dakika sürüyor.
- [ ] Bir hata kolay fark edilir ve düzeltmesi ucuzdur.
- [ ] İyi bir sonucun neye benzediğini tarif edebilirim.
- [ ] Çoğunlukla metindir: özetleme, etiketleme, taslak yazma veya veri çıkarma.
- [ ] Para harcamaz, veri silmez veya müşterilere otomatik mesaj göndermez.

### Adım 3: Yapay zeka istemini yazın

- [ ] Rol ve görev belirtilmiş.
- [ ] Kurallar sıralanmış, "emin değilsen söyle" dahil.
- [ ] Çıktı biçimi sabit (örneğin adlandırılmış alanlar).
- [ ] Yalnızca gereken veri dahil.

### Adım 4: Güvenlik

- [ ] Sonuçlar taslak olarak kaydediliyor ya da onaya gönderiliyor.
- [ ] Her bağlantının en az izni var.
- [ ] Parolalar ve anahtarlar güvenli ayarlarda saklanıyor.
- [ ] İlgili her aracın gizlilik ayarlarını kontrol ettim.
- [ ] Kullanım sınırları ayarlandı.

### Adım 5: Test

- [ ] Canlı veriyle değil, örnek veriyle çalıştırdım.
- [ ] Normal, boş, çok uzun ve alışılmadık girdileri denedim.
- [ ] Hata bildirimleri açık.
- [ ] Başarısız öğeler bir "needs attention" listesine gidiyor.
- [ ] Bir avuç gerçek öğeyle başladım.

### Adım 6: İnceleme

- [ ] Her hafta çıktılardan bir örneklemi kontrol edeceğim.
- [ ] Elle yapılan süreci yedek olarak yazılı tuttum.
