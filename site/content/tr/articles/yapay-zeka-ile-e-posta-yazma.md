---
id: ai-email-writer
title: Yapay Zeka ile E-posta Yazma: Kendi Sesinizle Taslak
description: Yapay zeka ile e-posta yazma: zor bir müşteri e-postasını taslaklayın, tonu ayarlayın, özel bilgi sızdırmadan kendi sesinizi koruyun.
date: 2026-12-24
publish_at: 2026-12-24T06:00
order: 112
category: prompting
tags: yapay zeka ile e-posta yazma|e-posta istemleri|profesyonel yazışma
tagkeys: email-writer|email-prompts|professional-writing
flow: Hedefi belirleyin>Bağlam verin>Taslak çıkarın>Tonu ayarlayın>Kontrol edip gönderin
glance: En iyi kullanım=Taslak ve ton ayarı|Asla paylaşmayın=Özel müşteri verisi|Son adım=Okuyup siz gönderirsiniz
anchors: yapay zeka ile e-posta yazma|yapay zeka e-posta yazıcı|yapay zeka e-posta asistanı|e-posta istemleri|yapay zeka ile mail yazma
sources: Anthropic: prompting best practices|https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices;;OpenAI Help: data controls FAQ|https://help.openai.com/en/articles/7730893-data-controls-faq;;Google Workspace Help: Help me write in Gmail|https://support.google.com/mail/answer/13955415;;Microsoft Support: Copilot in Outlook|https://support.microsoft.com/en-us/copilot-outlook
related: prompts, safety, prompt-engineering-guide, ai-resume-builder
level: Başlangıç
verified: 2026-12-02
value: Yapay zekanın yazdığı e-postalar için yeniden kullanılabilir bir üslup notu ve gönderim öncesi denetim istemi ikilisi, yapay zekayla taslak çıkarmanın ne zaman uygun olduğunu gösteren risk temelli bir karar tablosu ve çoğu rehberin atladığı ileti dizisi sızıntısı tuzakları.
format: teardown
opening: quote-from-docs
approved: 2026-12-05 owner standing rule 2026-12-04: web articles publish when QA passes; translation reviewed by a separate AI agent (owner decision 2026-12-05 relayed by coordinating session: no native review)
---

Anthropic'in istem yazma rehberi işin özünü zaten bildiğiniz bir alışkanlığa indirger: modele, projenizi hiç görmemiş yetenekli yeni bir iş arkadaşına bilgi verir gibi, açık talimatlar ve eksik olan bağlamla bilgi verin ([Anthropic: prompting best practices](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices), kendi sözlerimizle). **Yapay zeka ile e-posta yazma** hayal kırıklıklarının çoğu zayıf modelden değil, eksik bir bilgilendirmeden gelir.

Bunu görmenin en hızlı yolu gerçekçi bir isteği parçalarına ayırmaktır. Aşağıda örnek olarak etiketlenmiş tipik bir ilk deneme var; onu satır satır inceliyoruz: ne istiyor, model neyi tahmin etmek zorunda kalıyor ve her boşluğu kapatan yeniden yazım.

## İncelenen örnek: bir gecikme e-postası, ilk deneme

Açıklayıcı örnek (bu inceleme için uyduruldu; durum tipik, bir vaka çalışması değil). Serbest çalışan bir tasarımcı, uzun süredir çalıştığı bir müşteriye teslimatın iki hafta gecikeceğini bildirmek zorunda. İlk istem:

```text
Müşterime projenin geciktiğini söyleyen bir e-posta yaz. Profesyonel olsun.
```

Model boşlukları yalnızca en sıradan seçeneklerle doldurabilir. "Umarım iyisinizdir" ile başlayan, muğlak "öngörülemeyen koşullar" içeren, sorundan büyük duran bir özür taşıyan ve çoğu zaman uydurulmuş yeni bir tarih veya hiç yapmadığınız bir teklif içeren bir taslak bekleyin. Burada modelde bir sorun yok. İstem dört kararı açık bıraktı, model de onları sizin yerinize verdi.

## Satır satır inceleme

| İstemin parçası | Modelin tahmin etmek zorunda olduğu | Göreceğiniz hata |
| --- | --- | --- |
| "Bir e-posta yaz" | Uzunluk, yapı, konu satırı | Üç cümlenin yeteceği yerde beş paragraf |
| "müşterime" | İlişki, kıdem, ad mı soyad mı | İyi tanıdığınız birine resmi bir açılış |
| "projenin geciktiğini" | Neden, ne kadar, sonra ne olacak | Uydurma neden, uydurma tarih |
| "Profesyonel olsun" | Sıcak mı soğuk mu, özür dileyen mi kararlı mı | Sıradan kurumsal dolgu |
| (eksik) | Nelerin eklenmeyeceğine dair kurallar | Vaatler, indirimler, kusur kabulü |

Her satır iyi bir bilgilendirmenin beş parçasından birine denk gelir: kimin yazdığı ve kimin okuduğu, hedef, olgular ve yalnızca olgular, ton ve uzunluk, ve kurallar. Sistemin tamamı budur. Sayfanın geri kalanı açıklamalı yeniden yazımdır.

## Açıklamalı yeniden yazım

```text
Benden, serbest çalışan bir tasarımcıdan, iki yıldır birlikte         <- kim yazıyor, kim okuyor
çalıştığım bir müşteriye e-posta yaz.                                  <- ilişki
Hedef: teslimatın planlanandan iki hafta geç olacağını bildirmek       <- tek hedef
ve perşembe için bir görüşme önermek.
Olgular: geri bildirimleri bir hafta geç geldi. Yeni teslim tarihi: ayın 28'i. <- yalnızca olgular
Ton: sıcak, net, yalvarmadan. 150 kelimeden az.                        <- ton ve uzunluk
Yalnızca yukarıdaki olguları kullan. Vaat, indirim veya neden ekleme.  <- sizi kurtaran kural
Bilgiye ihtiyacın olursa bana sor. İki konu satırı seçeneği ver.
```

(İstemi göndermeden önce ok işaretli yorumları silin; onlar bu sayfa için açıklamadır.)

Çıktıyı neyin değiştirdiğine diff olarak bakın, öncesi ve sonrası:

```diff
- Müşterime projenin geciktiğini söyleyen bir e-posta yaz. Profesyonel olsun.
+ Benden, serbest çalışan bir tasarımcıdan, iki yıllık bir müşteriye e-posta yaz.
+ Hedef: teslimat iki hafta geç; perşembe görüşmesi öner.
+ Olgular: geri bildirim bir hafta geç geldi; yeni tarih ayın 28'i.
+ Ton: sıcak, net, 150 kelimeden az. Yalnızca bu olguları kullan; emin değilsen sor.
```

Değerin çoğunu son iki satır taşır. "Yalnızca yukarıdaki olguları kullan" uydurmayı durdurur, "bana sor" ise sessiz bir tahmini yanıtlayabileceğiniz bir soruya çevirir. Bu zanaatın genel rehberi için [daha iyi istem yazma rehberimize](@guide:prompts) ve [prompt mühendisliği rehberine](@guide:prompt-engineering-guide) bakın.

## Ses sorununun incelemesi

Yeniden yazılmış bilgilendirme bile yabancı biri gibi konuşan bir taslak üretebilir. Bir taslaktaki üç tipik belirtiye ve her birinin tek satırlık çözümüne bakın:

| Taslakta | Neden orada | İsteme eklenecek çözüm |
| --- | --- | --- |
| "Umarım bu e-posta sizi iyi bulur" | Eğitim metnindeki en yaygın açılış | "Asla kullanma: umarım iyisinizdir, tekrar döneriz, ünlem işaretleri" |
| Uzun, tekdüze cümleler | Ses örneği yok | Yazdığınız iki kısa e-postayı yapıştırın: "Cümle uzunluğunu ve sıcaklığı eşleştir" |
| Ağır özür | Modeller uyumlu olmaya meyillidir | "Olgulara dayan, kusur kabulü yok" (ve önemliyse hukuki ifadeyi yetkin birine kontrol ettirin) |

Sonra e-posta sizin parmak izinizi taşısın diye iki üç kelimeyi elle düzenleyin. Taslak birçok düzenlemeden sonra hâlâ kayıyorsa yamamak yerine kendi maddelerinizden yeniden başlayın.

## Ton bir parametredir, kumar değil

Olgular sabitlendikten sonra saniyeler içinde birkaç ton isteyip seçebilirsiniz. Kullanışlı bir başlangıç tablosu:

| Durum | Ton isteği | Dikkat edin |
| --- | --- | --- |
| Kötü haber | "Dürüst, sakin, çözüm odaklı" | Haberi gizlemek veya aşırı özür |
| Geciken ödeme | "Kibar ama kararlı, net sonraki adım" | Tehditkâr görünmek |
| Reddetme | "Nazik, kısa, boş umut yok" | Muğlak belki'ler |
| Amire yazmak | "Saygılı, öz, önce sor" | Fazla arka plan |
| Sessizliği takip | "Hafif, suçlamasız, yanıtlaması kolay" | Pasif agresif ifadeler |

Hukuki, mali veya insan kaynakları sonuçları olan her şeyde yapay zekayı yalnızca ifade için kullanın ve içeriği yetkin bir kişiye inceletin.

## Derine inin: denetim istemi, risk kuralı ve sızıntılar

Ayrı bir ikinci istem, yazma isteminin uydurduklarını yakalar. Yeni bir sohbette yalnızca taslağı ve olgu listenizi yapıştırarak çalıştırın:

```text
OLGULAR: [olgularınız]
TASLAK: [e-posta]
Taslaktaki her tarihi, tutarı, adı, taahhüdü ve talebi listele. Her birini OLGULARDA VAR veya OLGULARDA YOK olarak işaretle.
Sonra bir okuyucunun vaat olarak anlayabileceği her şeyi listele. Yeniden yazma.
```

Yeniden kullanılabilir bir üslup notu da saklayın ve her sohbetin başında yapıştırın: rolünüz, üslubunuz, asla kullanmadığınız ifadeler, imza kapanışınız ve "yalnızca verdiğim olguları kullan; bir olgu eksikse bana sor" kuralları. Bunun ne kadarını uygulayacağınız riske bağlıdır:

| Risk | Örnek | Yaklaşım |
| --- | --- | --- |
| Düşük | Toplantı erteleme | Taslak, göz at, gönder |
| Orta | Gecikme bildirimi | Sizin maddeleriniz, yapay zeka ifadesi, denetim istemi, siz gönderirsiniz |
| Yüksek | Sözleşme uyuşmazlığı, İK, hukuki veya düzenlemeye tabi bildirim | Kendiniz yazın; yapay zeka yalnızca tonu kontrol edebilir; inceleme alın |
| Duygusal | Başsağlığı, bir arkadaştan özür | Kendi sözleriniz |

**Gizlilik.** E-posta başkalarının bilgilerini barındırır. Parolaları, banka veya kart bilgilerini, kimlik numaralarını, sağlık bilgilerini ve gizli koşulları [MÜŞTERİ] ve [TUTAR] gibi yer tutucularla değiştirin ve zincirin tamamını değil yalnızca son iletiyi yapıştırın, çünkü eski alıntılanan metin ve başkalarının ayrıntıları da onunla birlikte gelir. Aracınızın veri ayarlarını kontrol edin; OpenAI seçeneklerini [veri denetimleri SSS'sinde](https://help.openai.com/en/articles/7730893-data-controls-faq) belgeliyor. İşvereninizin yapay zeka politikasına uyun ve [yapay zekayı güvenli kullanmak](@guide:safety) rehberimize bakın.

**Yerleşik yardımcılar.** Gmail'de [Help me write](https://support.google.com/mail/answer/13955415), Outlook'ta [Copilot](https://support.microsoft.com/en-us/copilot-outlook) var. Google'ın yardım sayfası, Help me write için uygun bir Google Workspace veya Google AI planı gerektiğini ve kişisel hesapların belirli bölgelerle sınırlı olduğunu söylüyor (2026-12-02'de kontrol edildi); size neyin uygulandığını görmek için sağlayıcınızın sayfasını okuyun.

**Diğer tuzaklar.** Herkese yanıtla ve yanlış alıcı hataları daha iyi ifadeyle düzelmez; Kime (To) ve Bilgi (Cc) alanlarını en son kontrol edin. İkinci bir dil için anlamı kontrol etmek üzere kendi dilinize geri çeviri isteyin. Sözleşmeniz veya proje durumunuz gibi modelin bilemeyeceği olgular, uydurduğu yerlerdir; bkz. [yapay zeka halüsinasyonları](@guide:hallucination).

**Bu ne zaman geçerli değil?** Çok kısa rutin yanıtlar ("Teşekkürler, aldım") bir sistem gerektirmez. Düzenlemeye tabi finans veya sağlık gibi sıkı iletişim kuralları olan ekipler yalnızca onaylı şablon ve araçları kullanmalıdır.

## Şablonu yanınıza alın

Ücretsiz [istem şablonu kopya kağıdımız](@res:prompts) e-postalar, özetler ve yanıtlar için uyarlayabileceğiniz hazır yapılar içerir. İş arama araç setinizi oluşturuyorsanız onu [yapay zeka ile CV hazırlama](@guide:ai-resume-builder) rehberimizle birlikte kullanın ve asistan seçmek için [en iyi ücretsiz yapay zeka araçlarına](@guide:best-free-ai-tools) göz atın.

## Önemli çıkarımlar

- Zayıf bir yapay zeka e-postası çoğu zaman zayıf bir bilgilendirmedir: her muğlak ifade modeli tahmine zorlar.
- Beş parça kullanın: kim, hedef, olgular, ton ve uzunluk, ve "yalnızca bu olguları kullan" gibi kurallar.
- Sıradan sesi, yazınızdan bir örnek ve yasaklı ifade listesiyle düzeltin.
- Taslakta ayrı bir denetim istemi çalıştırın, sonra okuyun, Kime ve Bilgi alanlarını kontrol edin ve kendiniz gönderin.
- Çabayı riske göre ayarlayın ve paylaşmayacağınız özel ayrıntıları asla yapıştırmayın.

## Sık sorulan sorular

### İşte e-posta yazmak için yapay zeka kullanabilir miyim?

Çoğu zaman evet, ancak özellikle e-posta müşteri veya şirket verisi içeriyorsa önce işvereninizin yapay zeka politikasını kontrol edin. Onaylı araçlar kullanın ve gizli ayrıntıları istemin dışında tutun.

### Yapay zeka e-postalarının robot gibi durmasını nasıl azaltırım?

Gerçek yazınızdan kısa bir örnek yapıştırın, tonu ve ilişkiyi belirtin, sevmediğiniz ifadeleri yasaklayın. Sonra birkaç kelimeyi elle düzenleyin. İki üç varyasyon isteyip en iyi kısımları birleştirmek de iyi sonuç verir.

### Bir müşterinin e-postasını ChatGPT'ye yapıştırmak güvenli mi?

Veriye ve aracınızın ayarlarına bağlıdır. Adları, numaraları ve gizli bilgileri çıkarın veya yer tutucularla değiştirin ve sağlayıcının veri denetimlerini inceleyin. Düzenlemeye tabi veya gizli materyal için yalnızca kuruluşunuzun onayladığı araçları kullanın.

### En iyi yapay zeka e-posta yazıcısı hangisi?

Tek bir en iyisi yok. ChatGPT, Claude ve Gemini gibi genel asistanlar e-posta taslaklarını iyi çıkarabilir, e-posta uygulamaları da yerleşik yardımcılar sunar. Özellikler, sınırlar ve fiyatlar sık değişir; bir ikisinde gerçek bir e-postayla deneyip tonu ve doğruluğu karşılaştırın.

### Bir e-postanın yapay zeka ile yazıldığını söylemeli miyim?

Evrensel bir kural yok. Pek çok kişi yapay zekayı editör olarak kullanır ve içerik doğru olduğu ve sorumluluğu üstlendiği sürece e-postayı kendisinin sayar. İşyeri veya okul politikalarınıza uyun ve sorulursa şeffaf olun.
