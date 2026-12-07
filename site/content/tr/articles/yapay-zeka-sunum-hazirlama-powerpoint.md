---
id: ai-presentations
title: Yapay Zeka ile PowerPoint Sunumu: Taslaktan Slayta
description: Yapay zeka sunum aracıyla PowerPoint'te konuşma taslağından temiz bir slayt destesine hızlıca geçin: istemler, tasarım kontrolleri ve dürüst sınırlar.
date: 2027-01-13
publish_at: 2027-01-13T06:00
order: 121
category: workflows
tags: sunum|PowerPoint|verimlilik
tagkeys: presentations|powerpoint|productivity
flow: Mesajı yazın>Slaytları taslaklayın>Taslak üretin>Düzenleyip sadeleştirin>Prova yapın
glance: En uygun=İlk taslak ve yapı|Başlangıç=Şablon değil, kendi taslağınız|İnsanda kalan=Mesaj, gerçekler, sunuş
anchors: yapay zeka sunum hazırlama|PowerPoint için yapay zeka sunum|yapay zeka ile slayt|yapay zeka PowerPoint
sources: Create a new presentation with Copilot in PowerPoint (Microsoft Support)|https://support.microsoft.com/en-us/copilot-powerpoint;;Welcome to Copilot in PowerPoint (Microsoft Support)|https://support.microsoft.com/en-us/powerpoint/welcome-to-copilot-in-powerpoint;;Gemini Apps Help|https://support.google.com/gemini/answer/13275745;;Learn about Gemini Notebook (formerly NotebookLM)|https://support.google.com/notebooklm/answer/16164461
related: prompts, free-workflow, canva-ai-slides, markdown-for-ai, best-free-ai-tools, ai-summarize-documents
level: Başlangıç
verified: 2026-12-02
format: mini-project
opening: quote-from-docs
value: Kopyalayıp yapıştırılabilen, "kaynak gerekli" kuralı içeren taslaktan slayta istemi; Copilot ile sohbet taslağı artı elle hazırlama arasında karar tablosu ve on beş dakikalık deste denetimi.
approved: 2026-12-05 owner standing rule 2026-12-04: web articles publish when QA passes; translation reviewed by a separate AI agent (owner decision 2026-12-05 relayed by coordinating session: no native review)
---

Microsoft'un destek sayfaları, kendi sözlerimizle aktarırsak, PowerPoint'teki Copilot'un bir istemden veya bir Word belgesinden ilk taslak sunumu oluşturabildiğini ve bir desteyi özetleyebildiğini söylüyor ([karşılama sayfası](https://support.microsoft.com/en-us/powerpoint/welcome-to-copilot-in-powerpoint)). Anahtar ifade "ilk taslak". **PowerPoint için bir yapay zeka sunum aracı** size hızlıca yapı verir; mesajı, kanıtı ve sunuşu size bırakır.

Bu, 30 ila 60 dakikada bitirebileceğiniz bir mini proje: gerçek bir konuşmayı provası yapılmış bir desteye dönüştürün. Sonunda tek cümlelik bir mesajınız, düzenlenmiş bir taslağınız, üretilmiş bir ilk desteniz, kırpılmış bir desteniz ve süresi ölçülmüş bir provanız olacak. Yaklaşan gerçek bir konuşmanızı kullanın; uydurma bir konu, bulmak istediğiniz sorunları gizler.

## Başlamadan önce gerekenler

- Tarihi, dinleyicisi ve süresi belli bir konuşma.
- Dağınık olsa bile ham notlarınız.
- Herhangi bir sohbet asistanı ve PowerPoint (lisansınız içeriyorsa Copilot ile) ya da başka bir slayt aracı.

Planlar ve özellikler hızla değişir, bu yüzden aracınızın güncel yardım sayfalarını okuyun. Microsoft'un [sunum oluşturma destek sayfası](https://support.microsoft.com/en-us/copilot-powerpoint), Copilot'un Microsoft 365 aboneliğinize dahil olmayabileceğini veya kuruluşunuz tarafından kapatılmış olabileceğini, Word dosyasından oluşturmanın en iyi net Word Stilleriyle ve 2026-12-02'de kontrol ettiğimizdeki sayfaya göre 24 MB'tan küçük dosyalarla çalıştığını belirtiyor. Google'ın [Gemini Uygulamaları Yardımı](https://support.google.com/gemini/answer/13275745) konu taslakları, özetler ve metin taslakları konusunda yardımı anlatıyor. [Ücretsiz yapay zeka araçları](@guide:best-free-ai-tools) derlememiz ödemeden deneyebileceğiniz seçenekleri listeliyor.

## Aşamalar

### Aşama 1: Mesajı yazın (10 dakika)

Dört soruyu düz cümlelerle yanıtlayın: dinleyici kim ve ne biliyor; hatırlaması veya yapması gereken tek şey ne; ne kadar süreniz var; görüşünüzü hangi kanıt destekliyor. Ardından konuşmanın mesajını üç cümleyle yazın.

**Beklenen sonuç:** bir meslektaşınıza okuyabileceğiniz yarım sayfalık not. Slayt başına yaklaşık bir ana fikir planlayın ve slayt sayısını sürenize göre hesaplayın; böylece on dakikaya kırk slayt hazırlamazsınız.

### Aşama 2: Sohbet asistanından taslak alın (5 dakika)

Dört yanıtınızı ve notlarınızı yapıştırın. Zayıf ve güçlü bir isteği karşılaştırın:

| Zayıf | Güçlü |
| --- | --- |
| "Uzaktan çalışma hakkında sunum yap" | "Yöneticilerden oluşan bir ekibe etkili uzaktan toplantı yürütme üzerine 15 dakikalık konuşma için 10 slaytlık taslak oluştur. Her slayt için 10 kelimeden kısa bir başlık, üç kısa madde ve bir konuşmacı notu ver. Yalnızca aşağıya yapıştırdığım noktaları kullan." |

Ayrıca çıkarımı söyleyen tam cümle başlıklar, her slayt için bir görsel önerisi (görseli gerçek veriden siz yapacaksınız) ve kanıt gerektiren her iddiada "kaynak gerekli" ifadesini isteyin. [Daha iyi istem yazma](@guide:prompts) ve [prompt mühendisliği](@guide:prompt-engineering-guide) rehberlerimiz bağlam ve kısıt eklemeyi gösterir.

**Beklenen sonuç:** her slayt için başlık, maddeler ve not içeren numaralı bir taslak.

### Aşama 3: Taslağı kendiniz düzenleyin (10 dakika)

Zayıf slaytları kesin, sırayı değiştirin, yeniden adlandırın. Yapıyı burada düzeltmek, bitmiş bir destede düzeltmekten çok daha ucuzdur.

**Beklenen sonuç:** yalnızca başlıkları sırayla okumanın hikayeyi anlattığı bir taslak.

### Aşama 4: İlk taslak desteyi üretin (5 dakika)

Araca muğlak bir konu değil, düzenlenmiş taslağınızı verin. Seçenekler arasında sunum yazılımınızın içindeki yapay zeka özellikleri, özel sunum araçları ya da taslağı slaytlara aktarmak üzere dışa aktarmak vardır. Konuşmanız uzun kaynaklara dayanıyorsa önce [yapay zeka ile belge özetleme](@guide:ai-summarize-documents) rehberimizle özetleyip doğrulayın; Gemini Notebook (eski adıyla NotebookLM, [yardım sayfasına](https://support.google.com/notebooklm/answer/16164461) bakın) gibi kendi kaynaklarınız etrafında kurulmuş araçlar materyali düzenlemeye yardımcı olabilir. Öğrenciler [öğrenciler için yapay zeka araçları](@guide:ai-tools-for-students) yazısına da bakabilir.

**Beklenen sonuç:** taslaktaki her satıra bir slayt düşen kaba bir deste. Düzenli ve sıradan görünecek. Bu normal.

### Aşama 5: Sadeleştirin ve kontrol edin (15 dakika)

Denetimi sırayla yapın:

1. Yalnızca başlıkları okuyun; hikayeyi tek başlarına anlatmalılar.
2. Başlığını tek nefeste söyleyemediğiniz slaytı silin.
3. Her sayıyı işaretleyip kaynağını açın.
4. Önemli görsellerde alternatif metni kontrol edin.
5. Kelimelerin yaklaşık üçte birini silin.

Sonra tasarımı kontrol edin: slayt başına tek fikir (başlıkta "ve" gerekiyorsa iki slayt düşünün), odanın arkasından okunabilen metin, temanızdan tutarlı yazı tipi ve renkler, hiçbir şey söylemeyen süs görseli yok, biraz boşluk ve anlam yalnızca renkle taşınmıyor.

**Beklenen sonuç:** daha az slayt, daha az kelime, her rakam bir kaynağa bağlı.

### Aşama 6: Sesli prova yapın (10 dakika)

Konuşmacı notlarını sesli okuyun, bir slaytın süresini ölçün ve slayt sayısıyla çarpın. Sürenizi aşıyorsa konuşma hızını değil slayt sayısını azaltın. Bir meslektaşınızdan veya yapay zeka asistanından şüpheci bir dinleyiciyi canlandırıp en zor üç soruyu listelemesini isteyin, ardından kısa yanıtlar hazırlayın.

**Beklenen sonuç:** süresi ölçülmüş bir prova ve hazır üç yanıt.

## Olmadıysa

| Gördüğünüz | Olası neden | Çözüm |
| --- | --- | --- |
| Copilot seçeneği yok | Aboneliğinizde yok veya kuruluşunuz kapatmış | Destek sayfasına ve yöneticinize bakın; sohbet taslağı artı elle slayta dönün |
| Slaytlar sıradan "faydalar" dolgusu | Girdi taslak değil konuydu | Dolguyu silin, düzenlenmiş taslaktan yeniden üretin |
| Grafik ikna edici ama sayılar uydurma | Görsel önerisi veri değildir | Grafiği kontrol ettiğiniz rakamlarla yeniden kurun |
| Yazı tipi ve renkler markanıza uymuyor | Tema üretimden sonra uygulanmış | Önce temayı uygulayın, sonra düzenleyin |
| Konuşmacı notları makale gibi | İstem tam metin istedi | 2-3 cümlelik hatırlatma notu isteyin |
| Word dosyası aktarımı kötü | Zayıf Word Stilleri veya aşırı büyük dosya | Başlık stillerini uygulayın, dosyayı belirtilen sınırın altında tutun |

## Perde arkası: slayt şartnamesi istemi ve hangi yolu seçmeli

Şartname, konudan iyidir. Açılı parantezli kısımları değiştirerek bunu düzenlenmiş taslağınızdan sonra yapıştırın.

```text
Dinleyici: <kim>. Konuşma süresi: <15 dk>. Hedef: <dinleyicinin hatırlaması gereken tek cümle>.
Aşağıdaki taslaktan <10> slayt hazırla. Her slayt için şunları ver:
1. Başlık (çıkarımı söyleyen tam cümle, 10 kelimeden kısa)
2. En fazla 3 madde, her biri 12 kelimeden kısa
3. Konuşmacı notu (ne söyleyeceğim, 2-3 cümle)
4. Görsel önerisi (grafik türü veya diyagram; uydurma veri yok)
Kurallar: YALNIZCA taslaktaki bilgileri kullan. Bir iddia kanıt gerektiriyorsa "kaynak gerekli" yaz.
TASLAK: <yapıştırın>
```

| Durum | Yol | Ödünleşim |
| --- | --- | --- |
| Copilot'unuz ve marka şablonunuz var | Taslağınız veya Word dosyanızdan PowerPoint'te üretin | Hızlı ve markaya uygun, yine de düzenlersiniz; erişim lisansınıza bağlı |
| Copilot yok | Şartname için sohbet asistanı, slaytlar elle | Daha çok tıklama, tam kontrol, her ücretsiz araçla çalışır |
| Konuşma uzun kaynaklara dayanıyor | Önce özetleyip doğrulayın, sonra şartname | Daha yavaş başlangıç, çok daha az yanlış slayt |
| Kritik veya halka açık konuşma | Yapay zeka yalnızca taslak için, slaytları siz yazın | En yavaş, en düşük risk |

Yapay zeka taslakları uydurma istatistik, eskimiş iddia veya kurgu kaynak içerebilir; bu sorunu [yapay zeka halüsinasyonu](@guide:hallucination) yazısında anlatıyoruz. Her sayıyı aslıyla karşılaştırana kadar doğrulanmamış sayın ve slaytta veya notlarda kaynağını belirtin. Stok ya da üretilmiş görsellerin lisansını kontrol edin ve gerçek kişilerin gerçekçi sentetik görüntülerinden kaçının. Akademik veya mesleki ortamlarda, kuralların yapay zeka yardımını belirtmenizi gerektirip gerektirmediğini düşünün. Gizlilik şartlarını okumadan ve kuruluşunuz izin vermeden gizli materyali bir araca yapıştırmayın; bkz. [yapay zekayı güvenli kullanmak](@guide:safety).

**Bu ne zaman geçerli değil?** Desteniz çoğunlukla ekran görüntüsü veya veri tablosuysa ya da sıkı ifadeli bir hukuk veya finans sunumuysa elle hazırlayın ve yapay zekayı yalnızca prova soruları için kullanın. Beş dakikalık samimi bir konuşmada düz bir tek sayfalık taslak her desteyi geçebilir.

Bu rutini tekrarlanabilir tutmak için ücretsiz [yapay zeka iş akışı kontrol listemizi](@res:free-workflow) indirin ve her konuşmada yeniden kullanın.

## Önemli çıkarımlar

- Bir araca dokunmadan önce mesajı, dinleyiciyi ve süre sınırını yazın.
- Önce net bir taslak üretin, kendiniz düzenleyin, sonra slayta çevirin.
- İstemde kısa başlıklar, sınırlı madde ve uydurma yerine "kaynak gerekli" isteyin.
- Özellikler, dosya türleri ve lisans şartları için güncel yardım sayfalarına bakın.
- Taslağı sadeleştirin: slayt başına tek fikir, okunur metin, anlamlı görsel.
- Her istatistiği ve görseli doğrulayın, sonra sesli prova yapın.

## Sık sorulan sorular

### PowerPoint için en iyi yapay zeka sunum aracı hangisi?

Kurulumunuza bağlı. Zaten Microsoft 365 kullanıyorsanız, lisansa tabi olarak yerleşik Copilot özellikleri bir istem veya dosyadan slayt taslağı çıkarabilir. Aksi hâlde bir sohbet asistanı taslağı hazırlayabilir. Ödeme yapmadan önce birini gerçek bir konuşmada deneyin.

### Yapay zeka tüm sunumu benim için yapabilir mi?

Sağlam bir ilk taslak oluşturabilir, ama mesaj, kanıt ve sunuş sizde kalmalı. Kendi taslağınız ve gerçekleriniz olmadan sonuç genellikle sıradan olur veya destekleyemeyeceğiniz iddialar içerir.

### Yapay zeka ile slayt yapmak ücretsiz mi?

Bazı araçlar ücretsiz plan veya deneme sunar, bazıları ücretli plan ya da lisans ister. Fiyat ve sınırlar sık değişir, her sağlayıcının güncel sayfalarına bakın. Ücretsiz bir sohbet asistanı yine de her slayt aracı için taslağı kurmanıza yardım eder.

### Yapay zeka slaytlarının sıradan görünmesini nasıl önlerim?

Araca kendi taslağınızı, örneklerinizi ve tonunuzu verin, sonra taslağı düzenleyin: metni kısaltın, kalıp ifadeleri değiştirin, kendi veri ve hikayelerinizi ekleyin. Kuruluşunuzun temasını veya şablonunu kullanmak desteyi tutarlı tutar.

### Yapay zekanın ürettiği sunumlar doğru mu?

Kendiliğinden değil. Yapay zeka yanlış veya uydurma sayılar ve kaynaklar ekleyebilir. Her rakamı aslıyla doğrulayın, kaynaklarınızı belirtin ve teyit edemediğiniz iddiaları çıkarın.
