---
id: ai-learning-roadmap
title: Yapay Zeka Öğrenme Yol Haritası: Yeni Başlayanlar İçin
description: Yeni başlayanlar için yapay zeka öğrenme yol haritası: 30 günde meraktan işe yarar becerilere, her hafta için net hedefler ve uygulamalar.
date: 2026-12-21
publish_at: 2026-12-21T06:00
order: 130
category: basics
tags: yol haritası|yeni başlayanlar|öğrenme planı
tagkeys: roadmap|beginners|learning-plan
flow: Temelleri öğren>İstem yaz>Araçları dene>Küçük proje yap>Güvenle kullan
glance: Süre=30 gün, günde kısa çalışma|Hedef=Meraktan işe yarar kullanıma|Yöntem=Hafta hafta, uygulamalı
anchors: yapay zeka öğrenme yol haritası|yapay zeka nasıl öğrenilir|yapay zeka öğrenme planı|yapay zekaya nereden başlanır|yeni başlayanlar için yapay zeka
sources: OpenAI istem mühendisliği rehberi|https://developers.openai.com/api/docs/guides/prompt-engineering;;Anthropic istem mühendisliği belgeleri|https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/overview;;Model Context Protocol resmî sitesi|https://modelcontextprotocol.io/;;NIST Yapay Zeka Risk Yönetimi Çerçevesi|https://www.nist.gov/itl/ai-risk-management-framework
related: tokens, prompts, agents, safety
level: Başlangıç
verified: 2026-12-02
value: A 30-day plan with a stated-assumption time calculation, a decision table for what to learn next by job type, and a copy-paste self-quiz prompt, plus honest limits on who this plan is not for.
---

Murat bir muhasebe uzmanı. Son bir yıldır "yapay zekayı öğrenmem lazım" diyor ama her seferinde on farklı video, yirmi farklı araç ve yüzlerce terimle karşılaşıp bırakıyor. Sorun merakının az olması değil; önünde sakin, sıralı bir yol olmaması. Bu yazıda Murat'ın yerine sizi koyuyoruz ve o yolu çiziyoruz.

Aşağıdaki **yapay zeka öğrenme yol haritası**, kodlama bilmeyen biri için tasarlandı ve 30 gün sürüyor. Günde yarım saat bile ayırsanız ilerleyebilirsiniz. Her hafta tek bir hedef var, her hedefin sonunda küçük bir uygulama var. Bu ayki rehberlerimizi sırayla kullanacağız; böylece her kavramı ilk görüşte değil, ihtiyaç duyduğunuzda öğrenirsiniz.

## Yol haritasından önce: doğru beklenti

Üç şeyi baştan kabul edin; yoksa sabrınız tükenir.

- **Hepsini öğrenemezsiniz ve gerek de yok.** Alan çok hızlı değişiyor. Amaç, araç adlarını ezberlemek değil, ilkeleri anlamak.
- **Öğrenmenin en hızlı yolu yapmaktır.** Okuduğunuz her kavramı hemen kendi işinizde deneyin.
- **Araçlar yanılır.** Modeller akıcı ama bazen yanlış yazar. Bu, öğrenmenin bir parçası; [halüsinasyon rehberimiz](@guide:hallucination) bunu ayrıntılı anlatıyor.

Kendinize bir not defteri açın. Her gün tek satır yazın: "Bugün ne denedim, ne öğrendim, neyi anlamadım?" Otuz günün sonunda elinizde kendi kişisel kılavuzunuz olacak.

## Hafta 1: Temelleri sakince kavrayın (1. ila 7. gün)

Bu haftanın hedefi, bir dil modelinin kabaca nasıl çalıştığını ve neden bazen yanıldığını anlamak.

1. **1. ve 2. gün:** Bir sohbet asistanı açın ve ona kendi işinizle ilgili beş basit soru sorun. Yanıtları dikkatle okuyun; hangileri doğru, hangileri şüpheli?
2. **3. gün:** Token kavramını öğrenin. [Token rehberimiz](@guide:tokens) modelin metni nasıl parçalara böldüğünü, neden uzun metinlerin pahalı veya sınırlı olduğunu anlatıyor.
3. **4. gün:** Bağlam penceresini öğrenin. [Bağlam penceresi rehberimiz](@guide:context) modelin neden uzun sohbetlerde "unuttuğunu" açıklıyor.
4. **5. gün:** Bir konuyu iki farklı asistana sorun ve yanıtları karşılaştırın.
5. **6. ve 7. gün:** Not defterinize, "Bir dil modeli kısaca ne yapar, neyi yapamaz?" sorusunun cevabını kendi cümlelerinizle yazın.

Hafta sonu kontrolü: Bir arkadaşınıza token ve bağlam penceresini iki cümleyle anlatabiliyor musunuz? Anlatabiliyorsanız hazırsınız.

## Hafta 2: İstem yazmayı alışkanlık yapın (8. ila 14. gün)

İkinci haftada en yüksek getiriyi sağlayan beceriye odaklanıyoruz: iyi istem yazmak. Aynı model, iyi yazılmış bir istemle çok daha yararlı olur.

- Bir istemi dört parçaya bölün: **rol, bağlam, görev, çıktı biçimi**.
- Yanıt kötüyse modeli suçlamadan önce isteminize bakın; hedef kitle, uzunluk ve ton belirtildi mi?
- Aynı görevi üç farklı istemle deneyin ve farkı not edin.
- Örnek verin: "Şu stile benzer yaz" demek çoğu zaman uzun açıklamadan iyidir.

Bu hafta [istem yazma rehberimizi](@guide:prompts) okuyun ve kendi işinizden üç tekrarlayan görev seçin; örneğin e-posta taslağı, toplantı özeti, rapor özeti. Her biri için bir "istem şablonu" kaydedin. Üretici sağlayıcıların kendi belgeleri de değerli: [OpenAI istem mühendisliği rehberi](https://developers.openai.com/api/docs/guides/prompt-engineering) ve [Anthropic istem mühendisliği belgeleri](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/overview) iyi bir ikinci kaynak. Belgeler güncellendiği için ayrıntıları orada kontrol edin.

## Hafta 3: Araçları ve iş akışlarını tanıyın (15. ila 21. gün)

Bu hafta yalnızca sohbet etmeyi bırakıp yapay zekayı bir iş akışının parçası yapıyoruz.

| Gün | Konu | Küçük uygulama |
| --- | --- | --- |
| 15-16 | Ücretsiz araçlar ve limitler | Bir göreve uygun iki aracı deneyin |
| 17-18 | Belge ve kaynak kullanımı | Bir raporu yükleyip kaynaklı özet isteyin |
| 19 | Yanıt doğrulama | Üç iddiayı bağımsız kaynaktan kontrol edin |
| 20-21 | Ajan kavramı | Bir ajanın sohbetten farkını yazın |

Ücretsiz seçenekleri tanımak için [ücretsiz yapay zeka araçları iş akışı rehberimize](@guide:free-workflow) bakın. Hangi sohbet asistanının size uyduğunu bulmak için [karşılaştırma rehberimiz](@guide:compare) yardımcı olur. Ajanlar ve araç kullanımını anlamak içinse [yapay zeka ajanları rehberimizi](@guide:agents) okuyun. Araçların dış sistemlerle nasıl konuştuğunu merak ediyorsanız [MCP rehberimiz](@guide:mcp) ve [Model Context Protocol resmî sitesi](https://modelcontextprotocol.io/) iyi bir başlangıç.

## Hafta 4: Küçük bir proje yapın ve güvenli kullanın (22. ila 30. gün)

Son haftanın hedefi, öğrendiklerinizi tek bir gerçek işte birleştirmek.

1. **Projenizi seçin.** Küçük, tekrarlayan ve riski düşük olsun: haftalık rapor özeti, e-posta taslakları, çalışma notları gibi.
2. **Süreci yazın.** Girdi nedir, hangi istemi kullanacaksınız, çıktıyı kim kontrol edecek?
3. **Üç kez deneyin.** Her denemeden sonra isteminizi iyileştirin.
4. **Güvenlik kontrolü yapın.** Projede hassas veri var mı? Varsa anonimleştirin ya da projeyi değiştirin. [Güvenli kullanım rehberimiz](@guide:safety) bu aşamada rehberiniz.
5. **Sonuçları ölçün.** İşin ne kadar sürdüğünü önce ve sonra not edin; ölçmediğiniz iyileşmeyi iddia etmeyin.
6. **Belgeleyin.** Başkasının da kullanabileceği tek sayfalık bir yönerge yazın.

Gizlilik ayarlarınızı gözden geçirmek için hesaplarınıza bu hafta bir kez bakın. Kapsamlı çerçeveler için kurumların sorumlu kullanım yaklaşımlarına da göz atabilirsiniz; örneğin [NIST Yapay Zeka Risk Yönetimi Çerçevesi](https://www.nist.gov/itl/ai-risk-management-framework) risk kavramlarına genel bir bakış sunuyor.

## Takıldığınızda ne yapmalısınız?

Her öğrenme planında tıkanma anları olur. İşte kısa bir kurtarma listesi:

- **Terimler çok karışık geliyorsa:** Terimi bir kenara yazın, uygulamaya devam edin. Anlam çoğu zaman uygulama sırasında oturur.
- **Yanıtlar hep kötüyse:** İstemi kısaltmak yerine bağlamı artırın; kim için, ne amaçla, hangi biçimde?
- **Zaman bulamıyorsanız:** Günde on dakikalık bir hedef belirleyin; süreklilik süreden önemlidir.
- **Çok araç görüp bunalıyorsanız:** Bir ay boyunca tek bir sohbet asistanı kullanın. Araç değiştirmek ilerleme değildir.
- **Yanlış bilgiyle karşılaşırsanız:** Bunu başarısızlık değil, bir ders sayın; kaynağı kontrol etme alışkanlığı en değerli becerinizdir.

## Daha derine: planı kendi hayatınıza göre ayarlayın

**Zaman hesabı (varsayımlarımız belli):** hafta içi günde 25 dakika, hafta sonu 45 dakika ayırırsanız bir haftada 5 × 25 + 2 × 45 = 215 dakika, yani yaklaşık 3,6 saat eder. Dört hafta için bu yaklaşık 14 saat yapar. Bu rakam bir hedef değil, bir varsayımdır; günde 10 dakika ayırabiliyorsanız aynı hafta başlıklarını sekiz haftaya yayın ve sırayı değiştirmeyin.

**Otuz günden sonra hangi yöne gidilir?**

| Günlük işiniz | Sonraki adım | Neden |
| --- | --- | --- |
| Çok belge okuyor, rapor yazıyorsunuz | [RAG rehberi](@guide:rag) | Kendi belgelerinize dayalı yanıt almayı öğretir |
| Tekrarlayan görevleri otomatikleştirmek istiyorsunuz | [Ajan rehberi](@guide:agents) ve [MCP rehberi](@guide:mcp) | Araç kullanımı ve onay adımlarını gösterir |
| Kod yazıyor ya da okuyorsunuz | [Claude Code başlangıç rehberi](@guide:claude-code) | Kodlama ajanını güvenle kullanmayı anlatır |

**Kopyalanabilir öz-sınav istemi** (hafta sonunda kullanın; köşeli parantezler sizin):

```
Bu hafta [konu] öğrendim. Notlarım aşağıda.
Beni sına: bir yeni başlayana göre 5 soru sor, cevaplarımı değerlendir,
yanlışlarımı açıkla. Notlarda olmayan bilgiyi doğru diye kabul etme.
Notlarım: [buraya yapıştırın]
```

**Planı bozan hatalar**

- Her hafta yeni bir araca geçmek; ilerleme sanılır ama öğrenme sıfırlanır.
- Yalnızca video izlemek; her kavramı kendi işinizde deneyin.
- Modelin öğretmen olarak verdiği her şeye güvenmek: kritik bir kavramı resmî belgeyle karşılaştırın.
- Notları tutmamak; bir ay sonra neyi denediğinizi hatırlamazsınız.

**Bu plan ne zaman uygun değildir?** Hedefiniz model eğitmek, araştırma yapmak ya da veri bilimi kariyeri kurmaksa, bu plan yalnızca bir kullanıcı girişidir; matematik, programlama ve veri bilgisi gerektiren ayrı bir müfredat gerekir.

## Otuz günden sonra

Haritanın sonunda uzman olmayacaksınız; ama bir şeyi artık biliyor olacaksınız: yapay zeka sizin için bir asistan, sizin yerinize karar veren bir kâhin değil. Sonraki adım olarak daha ileri konulara geçebilirsiniz: aramaya dayalı üretim (RAG), ajan tasarımı, otomasyon ya da kodlama araçları. Hangisini seçeceğiniz, kendi işinizin ihtiyacına bağlı.

## Haftalık ritim önerisi

Planın işlemesi için gün gün bir ritim kurun. Hafta içi her gün yirmi ila otuz dakika, hafta sonu ise bir saatlik uygulama deneyin. Sabah okuma, akşam deneme ayrımı yapmak da iyidir: sabah kısa bir rehber bölümü okuyun, akşam o bölümü kendi işinize uygulayın. Haftanın sonunda kendinize üç soru sorun: Bu hafta ne öğrendim? Hangi aracı veya istemi tekrar kullanacağım? Neyi hâlâ anlamıyorum? Bu soruların cevapları bir sonraki haftanın odağını belirler.

Bir de sosyal destek ekleyin: aynı yolculuktaki bir arkadaşla veya iş arkadaşıyla haftada bir kez beş dakikalık bir paylaşım yapın. Başkasına anlatmak, öğrenmenin en güçlü yollarından biridir ve takıldığınız yerleri hızla gösterir.

Planı elinizin altında tutmak için [ücretsiz yapay zeka iş akışı kontrol listesini](@res:free-workflow) indirip günlük notlarınızla birlikte kullanın.

## Önemli çıkarımlar

- Her şeyi öğrenmeye çalışmayın; ilkeleri ve bir iş akışını öğrenin.
- Sıra şu: temel kavramlar, istem yazma, araçlar ve iş akışı, küçük proje.
- Her haftaya tek bir hedef ve tek bir küçük uygulama koyun.
- Yanıtları doğrulama alışkanlığı, en değerli ve en kalıcı beceridir.
- Günde kısa ama düzenli çalışmak, hafta sonu maratonlarından iyidir.
- Güvenlik ve gizlilik, planın sonunda değil, her haftanın içinde yer almalı.

## Sık sorulan sorular

### Yapay zekayı öğrenmeye nereden başlamalıyım?

Bir sohbet asistanıyla kendi işinize dair sorular sorarak başlayın, sonra token ve bağlam penceresi gibi temel kavramlara geçin. Önce uygulama, sonra teori sırası yeni başlayanlar için daha motive edicidir. Bu yazıdaki ilk hafta tam olarak bunu öneriyor.

### Yapay zeka öğrenmek için kodlama bilmem gerekir mi?

Günlük kullanım ve istem yazımı için gerekmez. Otomasyon veya uygulama geliştirmeye yönelirseniz kodlama ya da düşük kodlu araçlar işinize yarar. Önce kodsuz becerileri oturtmak iyi bir temel sağlar.

### 30 gün gerçekten yeterli mi?

Uzman olmak için değil, işe yarar bir başlangıç için yeterli. Otuz günün sonunda araçları kendi işinizde güvenle kullanabilir ve neyi öğrenmek istediğinizi bilirsiniz. Sonrası devam eden bir yolculuktur.

### Hangi aracı seçmeliyim?

Başlangıçta bir sohbet asistanı yeterlidir. Seçim, ücretsiz kapsamlar ve kullanım kolaylığına göre değişir; kapsamlar sık güncellendiği için resmî sayfalara bakın. Önemli olan aracı sık değiştirmemek ve onu iyi tanımaktır.

### Yapay zeka işimi elimden alır mı?

Bu, mesleğe ve görevlere göre değişir ve kimse kesin bir tahmin yapamaz. Yapay zekayı bilen ve çıktıları doğrulayabilen kişilerin işlerinde daha esnek olması makul bir beklentidir. Güvenilir bir cevap arıyorsanız kendi mesleğinizin meslek kuruluşlarının yayınlarına bakın.
