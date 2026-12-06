---
id: ai-agents-examples
title: Yapay Zeka Ajanı Örnekleri: 3 Gerçekçi, 1 Uzak Durulacak
description: Günlük işler için pratik yapay zeka ajanı örnekleri, her birinin adım adım nasıl çalıştığı ve popüler bir fikrin neden asla kurulmaması gerektiği.
date: 2027-01-04
publish_at: 2027-01-04T06:00
order: 115
category: agents-tools
tags: yapay zeka ajanı|örnekler|otomasyon
tagkeys: ai-agents|examples|automation
flow: Bir iş seçin>Araç verin>Sınır koyun>Çıktıyı inceleyin>Yavaşça genişletin
glance: En uygun=Tekrarlanan işler|Ana risk=Fazla özerklik|Başlangıç=Tek araç, salt okunur
anchors: yapay zeka ajanı örnekleri|AI ajan örnekleri|küçük yapay zeka ajanları|gerçek AI ajanları
sources: Building effective agents (Anthropic)|https://www.anthropic.com/research/building-effective-agents;;Model Context Protocol|https://modelcontextprotocol.io;;Human-in-the-loop for AI tool calls (n8n docs)|https://docs.n8n.io/advanced-ai/human-in-the-loop-tools;;Claude Code overview|https://code.claude.com/docs/en/overview
related: agents, mcp, agent-skills, mcp-server-tutorial, n8n-tutorial-beginners
level: Başlangıç
verified: 2026-12-02
value: İş akışı mı ajan mı karar kuralı, UNKNOWN kuralı içeren kopyalanabilir salt okunur bir ajan sözleşmesi ve bir öğleden sonrada yapabileceğiniz kendinden emin hata testi.
format: story-case
opening: question
approved: 2026-12-05 owner standing rule 2026-12-04: web articles publish when QA passes; translation reviewed by a separate AI agent (owner decision 2026-12-05 relayed by coordinating session: no native review)
---

Haftalık işlerinizden hangisini bir yapay zeka ajanı bugün devralabilir, hangisini devrettiğinize pişman olursunuz? İnternetteki çoğu **yapay zeka ajanı örneği** sorunun yalnızca ilk yarısını cevaplar. Bu yazı, tek bir senaryo ve sonucun neden böyle çıktığına dair sade bir analizle ikisini de cevaplıyor.

Önce tanımları istiyorsanız [yapay zeka ajanları için sade rehberimizi](@guide:agents) okuyup geri dönün. Kısa hali, Anthropic'in [etkili ajanlar kurma](https://www.anthropic.com/research/building-effective-agents) başlıklı mühendislik yazısını izler: iş akışları önceden yazdığınız yolları takip eder, ajanlar ise adımlarına kendileri karar verir. Aynı yazı, işe yarayan en basit şeyle başlamayı ve özerkliği yalnızca açıkça fayda sağladığında eklemeyi öğütler.

## Senaryo (temsili)

Bu uydurma bir vakadır, ölçtüğümüz bir şey değil. Küçük bir tasarım stüdyosunun sahibi, ona Mara diyelim, bir ajan için dört fikre sahip:

1. Haftanın fişlerini bir tabloya dökmek.
2. Dağınık toplantı notlarını görev listesine çevirmek.
3. Bir taslak klasöründeki kırık bağlantıları kontrol etmek.
4. Gelen her müşteri e-postasını kendi başına yanıtlamak.

Bunlardan üçü iyi küçük ajanlar olur. Biri ise onun hayal ettiği biçimde asla kurulmamalı. Aşağıdaki her şey bu ayrımın analizi ve kopyalayabileceklerinizdir.

## Analiz 1: üç iyi fikrin ortak noktası

Dört fikri yan yana koyunca örüntü kolayca görülür.

| Fikir | Girdi | Yanlışsa risk | Karar |
| --- | --- | --- | --- |
| Fiş düzenleyici | Sizin denetiminizdeki dosyalar | Tabloda yanlış sayı | İyi bir ilk ajan |
| Notlardan görevler | Kendi metniniz | Atlanan ya da uydurulan görev | İyi, kaynak alıntısıyla |
| Bağlantı denetleyici | Taslaklarınız | Boşa giden zaman | İyi, salt okunur kalsın |
| Müşterilere otomatik yanıt | Dışarıdan gelen mesajlar | Güven kaybı, veri sızıntısı | Vazgeçin, yalnız taslak |

Testi geçen her ajanın aynı dört parçası vardır: tek sade cümleyle bir hedef, kısa bir araç listesi, neye dokunabileceğine dair sınırlar ve geri alınamaz her şeyden önce bir insan kontrol noktası. Üç güvenli fikir ayrıca kendi materyalinizi okur ve başkasından önce sizin bakacağınız bir yere yazar.

## Analiz 2: güvenli ajanların her biri nasıl kurulur

**Fiş düzenleyici.** Ayrılmış bir klasördeki her dosyayı okur; tarih, satıcı, tutar ve önerilen kategoriyi çıkarır ve her fiş için bir satır yazar. Ona yalnızca o klasöre erişim, sabit bir sütun kümesi ve bir alan net olmadığında doldurduğu "inceleme gerekli" sütunu verin. Bulanık fotoğraflarda, alışılmadık para birimlerinde ve bahşiş içeren toplamlarda bozulur, çünkü model şüphesini itiraf etmek yerine tahmin edebilir. Çözüm bir kuraldır: bir değer okunamıyorsa UNKNOWN yaz ve asla tahmin etme. Bu kuralın neden önemli olduğunu [yapay zeka halüsinasyonları](@guide:hallucination) yazımız açıklar.

**Notlardan görevler.** Bir transkripti eylem maddelerine çevirir; sorumlu ve bitiş tarihini yalnızca gerçekten söylenmişse yazar. İyi bir ilk ajandır, çünkü girdi zaten elinizdeki metindir ve çıktıyı kaynakla karşılaştırmak kolaydır. Her görevin çıktığı cümleyi alıntılamasını ve söylenmemiş sorumluları "belirtilmedi" diye işaretlemesini isteyin; başlangıçta görevleri ekip arkadaşlarınıza kendiniz iletin. Uzun transkriptlerde girdinin ne zaman bölünmesi gerektiğini [bağlam penceresi](@guide:context) rehberi açıklar.

**Bağlantı ve dosya denetleyici.** Bir taslak klasörünü açar, her bağlantıyı bulur, yanıt verip vermediğini sınar ve kırık olanları raporlar. [Claude Code](@guide:claude-code) gibi araçlar bu oku, çalıştır, raporla döngüsü için yapılmıştır; resmi [Claude Code genel bakışı](https://code.claude.com/docs/en/overview) makinenizdeki dosya ve komutlarla nasıl çalıştığını anlatır. Bu örnek ana güvenlik fikrini öğretir: salt okunur başlayın. Önce raporlasın, sonra düzeltme önersin ve herhangi bir şeyi kabul etmeden önce farkı (diff) inceleyin.

## Analiz 3: dördüncü fikir neden başarısız

Her müşteri mesajını okuyup kendi başına yanıtlayan ajan, en riskli üç özelliği aynı anda birleştirir:

- **Geri alınamaz eylemler**: gönderilen e-posta geri alınamaz.
- **Açık uçlu girdi**: müşteriler her şeyi yazabilir; modeli yönlendirmeye çalışan metin dahil.
- **Yüksek bahis**: yanlış bir fiyat, söz ya da ton ilişkiye zarar verebilir.

Bir ajan güvenilmeyen metin okuyup ona göre hareket edebiliyorsa istem enjeksiyonu (prompt injection) gerçek bir kaygıdır. [Yapay zekayı güvenli kullanma](@guide:safety) rehberimiz bunu ele alır. Daha iyi tasarım, yanıtları taslak klasörünüze yazar, acil mesajları işaretler ve sizin gönder düğmesine basmanızı bekler. n8n belgeleri bu örüntüyü [yapay zeka araç çağrıları için insan onaylı inceleme](https://docs.n8n.io/advanced-ai/human-in-the-loop-tools) olarak anlatır: bir kişi, belirli bir araç çağrısını çalışmadan önce Slack, Gmail ya da Telegram gibi kanallardan onaylar ya da reddeder.

## Derine inin: iş akışı mı ajan mı, ve yapıştırılabilir bir sözleşme

Çoğu iş serbest dolaşan bir ajan gerektirmez. Anthropic yazısındaki ayrımı izleyen şu pratik kuralı kullanın.

| Adımlar şöyleyse... | Şunu kurun... | Neden |
| --- | --- | --- |
| Hep aynı sırada (dosya oku, çıkar, satır yaz) | İçinde tek model çağrısı olan sabit iş akışı | Daha ucuz, yinelenebilir, hata ayıklaması kolay |
| Aynı hedef, ama yol bulduklarına bağlı | Kısa araç listesi ve adım sınırı olan ajan | Esneklik fazladan maliyet ve değişkenliğe değer |
| Para, müşteri ya da silme işine dokunuyor | Yalnızca taslak çıkaran iş akışı ya da ajan, artı onay adımı | Yanlış eylem geri alınamaz |

Fiş düzenleyici için yeniden kullanılabilir bir sözleşme. Sistem istemi olarak yapıştırın ve açılı ayraçlı yerleri değiştirin.

```text
Hedef: <FOLDER> içindeki her fişi oku ve bir CSV satırı çıktıla.
Sütunlar: date (YYYY-MM-DD), vendor, total, currency, category, needs_review.
Kurallar:
- Yalnızca dosya içeriğini kullan. Asla tahmin etme veya çıkarım yapma.
- Bir değer okunamıyorsa ya da yoksa UNKNOWN yaz ve needs_review=yes yap.
- Hiçbir dosyayı taşıma, yeniden adlandırma ya da silme.
- <20> dosyadan sonra dur ve kaç satır yazdığını bildir.
```

Tekrar tekrar karşılaşılan tuzaklar:

- **Adım sınırı yok.** Başarısız bir araçta döngüye giren ajan zaman ve ücretli kullanım yakabilir. En fazla adım sayısı belirleyin.
- **"Her ihtimale karşı" geniş araçlar.** Her fazladan araç, fazladan saldırı yüzeyidir.
- **Özet satırına güvenmek.** "Hepsi tamam" bir iddiadır, kanıt değil. Satırları asıllarıyla örnekleyerek kontrol edin.
- **Güçlü araçların yanında güvenilmeyen metin.** E-postalar, web sayfaları ve paylaşılan belgeler modele yönelik talimatlar içerebilir. Denetiminizde olmayan içeriği asla gönderme, silme ya da ödeme aracı olan ajanla aynı yere koymayın.

**Bu tavsiye ne zaman geçerli DEĞİL.** Bir görev tamamen belirlenimciyse, örneğin dosyaları sabit bir kalıba göre yeniden adlandırmaksa, normal bir betik her ajandan güvenlidir. Bordro ya da tıbbi kayıtlar gibi düzenlemeye tabi alanlarda ise kurumunuzun politikası buradaki her ipucundan önce gelir.

## Ajana araçlarını vermek

Ajanlar gerçek sistemlere ulaşabildiğinde daha yararlı olur; standartlar da yardımcı olur. [Model Context Protocol](https://modelcontextprotocol.io), yapay zeka uygulamalarını araçlara ve verilere bağlamak için açık bir standarttır. [MCP](@guide:mcp) yazımız sunucuların eylemleri nasıl sunduğunu gösterir; [MCP sunucusu eğitimi](@guide:mcp-server-tutorial) de bir tane kurmayı adım adım anlatır. Görsel bir kurucu tercih ederseniz, yeni başlayanlara da uygun olan n8n, bir modeli az kodla uygulamalara bağlar. Hangi yolu seçerseniz seçin:

1. Mümkünse salt okunur, gereken en az erişimi verin.
2. Dar yetkili ayrı bir hesap ya da belirteç (token) kullanın.
3. Ne olduğunu görebilmek için her eylemi kaydedin.
4. Gönderen, silen ya da ödeyen her şeyden önce insan onayı adımı tutun.

Araç listeleri ve özellikler sık değişir; bir yeteneğe güvenmeden önce her ürünün güncel belgelerine bakın.

## Güvenmeden önce test edin

Ajanı, cevaplarını zaten bildiğiniz on gerçek örnekte çalıştırın. Kaç kez doğru olduğunu, kaç kez "emin değilim" dediğini ve kaç kez kendinden emin biçimde yanlış olduğunu sayın. Önemli olan son sayıdır: kendinden emin tek bir yanlış toplam, on dürüst UNKNOWN hücresinden daha çok zarar verir. Denetimin size neye mal olduğunu da yazın. On dakika kazandıran ama on dakika kontrol isteyen bir ajan henüz kazanç değildir. Belirsiz bir hedefi net talimatlara dönüştürmek için [prompt yazma rehberi](@guide:prompts) yardımcı olur; iyi bir ajanda işin çoğu budur.

Kendinizinkini tasarlamaya hazır mısınız? Ücretsiz [ajan tasarım kontrol listemizi](@res:agents) alın; herhangi bir şey kurmadan önce hedef, araçlar, sınırlar ve inceleme noktalarını tek tek gözden geçirin.

## Önemli çıkarımlar

- İyi küçük ajanların tek net hedefi, az sayıda aracı ve sıkı sınırları vardır.
- Önce salt okunur başlayın, sonra taslağa, sonra eyleme izin verin; bu sırayla.
- Gönderme, silme ya da ödemeden önce insan onayı adımı tutun.
- Ajandan tahmin etmek yerine "bilinmiyor" demesini isteyin ve kaynaklarla doğrulayın.
- Dış mesajlara tamamen özerk yanıttan vazgeçin; taslak çıkarıp inceleyin.
- Yalnızca ortalama doğruluğu değil, kendinden emin hataları da ölçün.

## Sık sorulan sorular

### Basit yapay zeka ajanı örnekleri nelerdir?

Basit örnekler: tabloyu dolduran bir fiş düzenleyici, toplantı notlarını alıntılı kaynaklarla görevlere çeviren bir araç ve taslak klasöründeki kırık bağlantıları bulan bir denetleyici. Her birinin tek hedefi, sınırlı erişimi ve sonucu doğrulamanın kolay bir yolu vardır.

### Sohbet botu ile yapay zeka ajanı aynı şey mi?

Tam olarak değil. Sohbet botu bir isteme yanıt verir; ajan ise bir hedefe doğru birkaç adım atabilir, araç kullanabilir ve sonuçlara göre tepki verebilir. Pek çok ürün ikisini harmanlar; sistemin yalnızca konuşmak yerine kendi başına eyleme geçip geçemediğine bakın.

### Kod yazmadan yapay zeka ajanı kurabilir miyim?

Çoğu zaman evet. n8n gibi görsel otomasyon araçları, bir modeli uygulamalara bağlayıp onay adımlarını az kodla ya da kodsuz eklemenizi sağlar. Daha esnek işler için ileride biraz betik yazmayı öğrenmek isteyebilirsiniz, ama önce kodsuz araçlarla çok şey öğrenebilirsiniz.

### Yapay zeka ajanları hesaplarımla kullanmak için güvenli mi?

Neye ulaşabileceklerini sınırlarsanız olabilir. Dar yetkiler, ayrı belirteçler, mümkün olduğunda salt okunur erişim ve hassas eylemler için insan onayı kullanın. Bir ajana asla ana yönetici girişinizi vermeyin.

### Yeni başlayan biri önce hangi ajanı kurmalı?

Sizin denetiminizdeki dosyalar üzerinde salt okunur bir iş seçin; örneğin notları görevlere özetlemek ya da kırık bağlantıları listelemek. Girdi sizindir, çıktıyı kontrol etmek kolaydır ve hata az şeye mal olur. Güvenilir olduğu kanıtlanınca yetki ekleyin.
