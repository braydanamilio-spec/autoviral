---
id: notebooklm-guide
title: NotebookLM Kullanımı: PDF'leri Çalışma Arkadaşına Çevirin
description: Yeni başlayanlar için NotebookLM rehberi: PDF ve notları kaynak ekleyin, atıflı sorular sorun, çalışma kılavuzu üretin ve cevapları kendiniz doğrulayın.
date: 2026-12-14
publish_at: 2026-12-14T06:00
order: 103
category: workflows
tags: NotebookLM|Araştırma|Ücretsiz araçlar
tagkeys: notebooklm|research|free-tools
flow: Kaynakları toplayın>Not defterine yükleyin>Atıflı sorular sorun>Çalışma materyali üretin>Atıfları doğrulayın
glance: En uygun=Kendi dosyalarınız hakkında sorular|Temel özellik=Satır içi atıflar|Dikkat=Her atfı kontrol edin
anchors: NotebookLM kullanımı|NotebookLM|NotebookLM rehberi|kaynağa dayalı not defteri|PDF ile sohbet
sources: NotebookLM Help|https://support.google.com/notebooklm/answer/16164461;;Google: NotebookLM is now Gemini Notebook|https://blog.google/innovation-and-ai/products/gemini-notebook/notebooklm-gemini-notebook/;;Google Workspace Updates: NotebookLM now Gemini Notebook|https://workspaceupdates.googleblog.com/2026/07/notebooklm-now-gemini-notebook.html
related: rag, context, hallucination, best-free-ai-tools
level: Başlangıç
value: Kaynağa dayalı cevapları yalnızca atıflı değil, doğrulanabilir kılan bir iddia defteri şablonu ve atıf kayması hata listesi.
format: story-case
opening: definition-contrast
verified: 2026-12-02
approved: 2026-12-05 owner standing rule 2026-12-04: web articles publish when QA passes; translation reviewed by a separate AI agent (owner decision 2026-12-05 relayed by coordinating session: no native review)
---

NotebookLM bir şeyler bilen bir sohbet botu değildir. Yalnızca eline verdiğinizi bilen bir okuyucudur. Bu fark onu nasıl kullanmanız gerektiğini, ona ne kadar güvenmeniz gerektiğini ve nelerin hâlâ ters gidebileceğini belirler. Bu **NotebookLM kullanımı** rehberi, üçünü de gösteren örnek bir vaka etrafında kuruldu.

Önce adla ilgili bir not. Google, Temmuz 2026'da NotebookLM'in artık Gemini Notebook adını taşıdığını duyurdu. Eski yazılar, videolar ve bazı yardım sayfaları hâlâ NotebookLM diyor; bu rehber aynı ürün ailesi için iki adı da kullanıyor.

## Nedir, ne değildir?

Google'ın [yardım sayfası](https://support.google.com/notebooklm/answer/16164461), bir not defterine PDF, web sitesi, YouTube videosu, ses dosyası, Google Dokümanlar ve Google Slaytlar gibi kaynaklar eklemeyi ve sohbet cevaplarının bu kaynaklara dayanıp satır içi atıflarla gösterilmesini anlatır. Yani bu, yükleme de kabul eden genel bir asistan değil, kaynağa dayalı bir not defteridir.

Ad değişikliği Google'ın kendi yazısında, [NotebookLM is now Gemini Notebook](https://blog.google/innovation-and-ai/products/gemini-notebook/notebooklm-gemini-notebook/), ve mevcut paylaşılan not defterleriyle bağlantıların çalışmaya devam edeceğini söyleyen bir [Workspace Updates notunda](https://workspaceupdates.googleblog.com/2026/07/notebooklm-now-gemini-notebook.html) ele alınıyor. Menüler, planlar ve erişilebilirlik hesaba ve bölgeye göre değişir; bizimki dahil her adım listesini bir kalıp olarak görün ve ekranınızın gösterdiğini izleyin.

Alttaki mekanizma geri getirmedir (retrieval): dosyalarınızda ilgili pasajları bulur, onlardan cevap verir. Fikri [RAG rehberimiz](@guide:rag) anlatıyor; bir modelin neden aynı anda sınırsız metin okuyamadığını ise [bağlam penceresi rehberi](@guide:context) açıklıyor.

## Örnek vaka: on iki PDF ve bir literatür taraması

Bu senaryo örnek amaçlıdır, gerçek bir testin raporu değildir. Bir öğrencinin literatür taraması için on iki dosyası var: üç dergi makalesi, bir politika raporu, ders slaytları ve taranmış birkaç ders notu. İkisini okumuş. Genel bir sohbet botu dosyaları göremiyor; hatırladığı tek bir istatistik için on dosya daha kaydırmak da yavaş.

Hikâyenin zaman çizelgesi:

```text
1. Yalnızca bu tarama için bir not defteri açın. On iki dosyayı ekleyin. Yeniden adlandırın ("scan_0034" değil, "Smith 2023 anket").
2. Geniş sorun: "Bu kaynaklardaki ana argümanlar neler ve nerede ayrışıyorlar?"
3. Cevap:       her biri atıflı dört tema.
4. 2. temanın atfına tıklayın. Pasaj KARŞIT bir görüşü anlatıyor.
   -> cevap uzlaşmayı olduğundan fazla göstermiş.
5. Yeniden sorun: "2. temayı yalnızca onu destekleyen kaynaklarla yeniden yaz ve karşısını savunan kaynakları listele."
6. Sorun:       "<anahtar terim> her kaynakta nasıl tanımlanıyor? İfadeyi aynen alıntıla."
   -> iki yazar terimi farklı kullanıyor. Bu, taramada bir paragrafa dönüşür.
7. Öğrenci kendi analizini yazar ve özgün çalışmalara atıf yapar. Araç ona nereyi okuyacağını söyledi; makaleyi yazmadı.
```

## Vaka neyi gösteriyor?

Üç şey kendi işinize taşınır.

**İlk cevap bir bulgu değil, haritadır.** Dersin tamamı 4. adımda: bir cümlenin yanında duran atıf o cümleyi kanıtlamaz. İlk cevabı okunacak yerlerin listesi olarak görün.

**Daraltmak, yeniden sormaktan iyidir.** 5. adım yalnızca sözcükleri değil talimatı değiştirdi. Karşıt kaynakları istemek, aracı dışarıda bıraktığını göstermeye zorlar. Kanıt arayan iyi istemler şöyle görünür:

- "X hakkındaki her iddiayı, kaynağıyla birlikte listele."
- "A kaynağı ile B kaynağının Y'yi nasıl tanımladığını karşılaştır. İfadeyi aynen alıntıla."
- "Bu belge Z hakkında ne diyor? Bir şey demiyorsa bana söyle."

En önemlisi sonuncusu. Kaynağa dayalı bir araç uydurma bilgi riskini azaltır ama ortadan kaldıramaz. Daha keskin istekler hakkında daha fazlası için [istem yazma yazımıza](@guide:prompts) bakın.

**Üretilen materyaller taslaktır.** Yardım sayfası çalışma kılavuzu, brifing, Sesli Genel Bakış ve zihin haritası gibi çıktı türlerini sayar; ilgili sayfalar bilgi kartlarını ve testleri anlatır. Erişilebilirlik değiştiği için kendi not defterinizdeki seçeneklere bakın.

| Çıktı | Güvenmeden önce kontrol edin |
| --- | --- |
| Çalışma kılavuzu | Eksik ya da çarpıtılmış noktalar |
| Bilgi kartları ve testler | Yanlış ya da muğlak sorular |
| Sesli genel bakış | Sözlü özet nüansları düzleştirebilir |
| Brifing ya da rapor | Atıflar ve tarihler |
| Zihin haritası | Fikirler arasındaki bağlantılar gerçek mi |

## Vaka nerede ters gidebilirdi?

Bunlardan biri öğrenci için geçerli olsaydı aynı iş akışı sessizce başarısız olurdu.

- Eksik, eski ya da yanlış bir kaynak eksik, eski ya da yanlış cevap verir. Araç daha yeni bir baskının var olduğunu bilemez.
- Sütunlu, tablolu ya da dipnotlu taranmış notlar kötü okunabilir. Örnek olarak bir tabloyu seçip PDF ile karşılaştırın.
- Gizli ya da kişisel belgeler önce politika kontrolü ister. Google'ın koşullarını ve kurumunuzun kurallarını okuyun; [yapay zekayı güvenli kullanma](@guide:safety) rehberimize bakın.
- Ders işlerinin kendi kuralları vardır. Okulunuzun politikasına uyun; [öğrenciler için yapay zeka araçları](@guide:ai-tools-for-students) rehberimiz bunu ele alıyor.

Ücretsiz alternatifler ve tamamlayıcılar için [en iyi ücretsiz yapay zeka araçlarına](@guide:best-free-ai-tools) bakın. Kaynak sayısı ya da dosya boyutu sınırına takılırsanız Google'ın güncel yardım sayfalarını kontrol edin; sınırlar ve plan özellikleri değişir.

## Derine inin: iddia defteri ve atıf kayması

Araç çıktısını asla doğrudan işinize kopyalamayın. Gerçekten kullandığınız her iddiayı kaydedin.

```text
| İddia (kendi sözlerimle) | Kaynak dosya | Sayfa / bölüm | Pasaj açılarak doğrulandı mı? | Notlar |
| ------------------------ | ------------ | ------------- | ----------------------------- | ------ |
| <iddia>                  | <dosya>      | <s. 12>       | evet / hayır                  |        |
```

Defteri besleyen bir istem:

```text
<konu> hakkındaki en önemli beş iddiayı listele. Her biri için: iddiayı tek cümleyle,
kaynağın adını ve destekleyen cümleyi aynen ver. Bir iddianın doğrudan dayanağı yoksa "doğrudan dayanak yok" de.
```

Dikkat edilecek hata **atıf kaymasıdır**: atıf yapılan pasaj iddiaya yakındır ama onu desteklemez. Yalnızca sayfa numarasını değil, cümleyi okuyun. Geri getirmenin bir kör noktası da vardır: doğru pasaj hiç getirilmezse cevap size haber vermeden onu atlayabilir; bu yüzden not defterinden neyi bulamadığını listelemesini isteyin.

Hangi araç hangi duruma uyar:

| Durum | En uygun | Bedeli |
| --- | --- | --- |
| Çok dosya, atıflı cevap gerekli | Kaynağa dayalı not defteri | Planın güncel kaynak sınırını kontrol edin |
| Tek kısa belge | Herhangi bir asistana yapıştırın | Hızlı ama atıf arayüzü yok |
| Dosyalarınızın ötesinde bilgi | Genel asistan artı web kontrolü | Uydurma ayrıntı riski daha yüksek |
| Gizli materyal | Politika kontrol edilene kadar hiçbiri | Anonimleştirin ya da vazgeçin |

**Bu tavsiyenin geçerli OLMADIĞI durumlar.** Kaynaklarınız çok küçükse ya da içlerinde olmayan bir cevaba ihtiyacınız varsa not defteri yalnızca zahmet ekler. Rahat okumalar için iddia defteri de fazladır; sonucu alıntılayacağınız, atıf yapacağınız ya da ona göre karar vereceğiniz zaman kullanın.

Herhangi bir cevaba güvenmeden önce [halüsinasyon kontrol listesini](@res:hallucination) uygulayın; kendinden emin ama yanlış ifadeleri yakalamak için basit bir rutin verir.

## Öne çıkanlar

- Artık Gemini Notebook adını taşıyan NotebookLM, eklediğiniz kaynaklardan cevap verir ve satır içi atıf gösterir.
- Her not defterinde tek konu tutmak, karışık bir dosya yığınına göre daha net cevaplar sağlar.
- Kanıt isteyin, neyin eksik olduğunu sorun, sonra atıfları kendiniz açın.
- Çalışma kılavuzları, testler ve sesli özetler kontrol edilecek taslaklardır, bitmiş gerçekler değil.
- Sınırlar, özellikler ve adlar değişir; başvuru olarak Google'ın güncel yardım sayfalarını kullanın.

## Sık sorulan sorular

### NotebookLM ne için kullanılır?

PDF, web sayfası ve not gibi kendi belgeleriniz hakkında soru sormak, onları özetlemek ve düzenlemek için kullanılır. Cevaplar kaynaklarınızdan gelir ve atıf içerir. Öğrenciler, araştırmacılar ve profesyoneller büyük okuma yığınlarını daha hızlı anlamak için kullanır.

### NotebookLM ile Gemini Notebook aynı şey mi?

Google, Temmuz 2026'da NotebookLM'in artık Gemini Notebook adını taşıdığını duyurdu. Mevcut not defterleri ve bağlantıların çalışmaya devam edeceği belirtiliyor; bazı yardım sayfaları ve anlatımlar hâlâ eski adı kullanıyor. Hesabınıza ilişkin ayrıntılar için Google'ın güncel sayfalarına bakın.

### NotebookLM ücretsiz mi?

Erişilebilirlik ve sınırlar Google hesap türünüze bağlıdır ve zamanla değişir; bu yüzden burada hiçbir rakam vermiyoruz. Nelerin dahil olduğunu görmek için Google'ın güncel yardım sayfalarına ve hesabınızın plan ayrıntılarına bakın.

### NotebookLM hata yapabilir mi?

Evet. Kaynağa dayanmak uydurma cevapları azaltır ama yanlış okumaları, eksik bağlamı ya da kötü çıkarılmış metinden doğan hataları ortadan kaldırmaz. Atıfları açın ve özgün belgeyle karşılaştırın.

### Özel ya da gizli belge yükleyebilir miyim?

Yalnızca paylaşma hakkınız varsa ve ürünün gizlilik koşullarıyla kurumunuzun politikalarını okuduysanız. Emin değilseniz dosyayı yüklemeyin. Aracı öğrenirken herkese açık ya da anonimleştirilmiş materyal kullanın.
