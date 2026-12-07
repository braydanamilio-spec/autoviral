---
id: spot-ai-images
title: Bir Görselin Yapay Zeka Ürünü Olduğu Nasıl Anlaşılır (ve Sınırlar)
seo_title: Görsel Yapay Zeka Ürünü mü, Nasıl Anlaşılır
description: Görselde yapay zeka kontrolü: kaynak, İçerik Kimlik Bilgileri, IPTC etiketleri, filigran dedektörleri, görsel ipuçları ve olumsuz sonucun sınırları.
order: 218
category: workflows
tags: yapay zeka görselleri|içerik kaynağı|doğrulama
tagkeys: ai-images|content-provenance|verification
flow: Kaynağı bulun>Köken bilgisini okuyun>Filigranı kontrol edin>Pikselleri inceleyin>Karar verin
glance: En iyi ilk adım=kaynağı bulmak|Bulamamak kanıtlar=çok az şey|Emin değilseniz=paylaşmayın
anchors: görselin yapay zeka olduğu nasıl anlaşılır|yapay zeka görseli tespit etme|bu fotoğraf yapay zeka mı|Content Credentials kontrolü
sources: C2PA: explainer|https://spec.c2pa.org/specifications/specifications/2.2/explainer/Explainer.html;;C2PA: FAQ|https://c2pa.org/faqs/;;Google: verify AI-generated content in Gemini|https://support.google.com/gemini/answer/16722517;;IPTC: photo metadata user guide|https://www.iptc.org/std/photometadata/documentation/userguide/;;FBI IC3: generative AI and fraud|https://www.ic3.gov/PSA/2024/PSA241203
related: safety, hallucination, ai-crawlers, free-ai-image-generators, ai-privacy-checklist, voice-clone-scams
level: Başlangıç
value: Her kontrol için bulgu ve bulgusuzluk tablosu ile köken işaretlerini arayan, sınırları açıkça yazılmış çevrimdışı bir betik.
format: checklist
opening: direct-answer
date: 2027-02-09
publish_at: 2027-02-09T06:00
verified: 2026-12-05
code_test: run
approved: 2026-12-05 owner standing rule 2026-12-04: web articles publish when QA passes; translation reviewed by a separate AI agent (owner decision 2026-12-05 relayed by coordinating session: no native review)
---

Bir görselin yapay zeka tarafından üretilip üretilmediğini yalnızca bakarak güvenilir biçimde söyleyemezsiniz. En yararlı yaklaşım dört kontrolü şu sırayla birleştirmektir: **görselin nereden geldiğini bulun**, dosyadaki **köken verilerini okuyun**, olası aracı kapsayan bir **filigran dedektörüne sorun** ve ancak sonra **görsel kusur arayın**. Güvenilir bir işaretten gelen olumlu sonuç size bir şey söyleyebilir. Olumsuz sonuç ise görselin gerçek olduğunu neredeyse hiçbir zaman kanıtlamaz.

Bu yüzden "bu yapay zeka mı?" sorusunun dürüst yanıtı çoğu zaman "bilemiyorum"dur. Bu yine de işe yarar: bir resim sizi ödeme yapmaya, paylaşmaya ya da paniğe itmek için hazırlanmışsa, doğrulayamamak beklemek için yeterli nedendir.

## Her kontrolün söyleyebildikleri ve söyleyemedikleri

| Kontrol | Bulgu ne demek | Bulgu çıkmaması ne demek |
| --- | --- | --- |
| Özgün kaynak | Hesap verebilir biri bağlamıyla yayımlamış | Henüz bulamadınız |
| İçerik Kimlik Bilgileri (Content Credentials) | Köken ve düzenlemelerin imzalı kaydı var | Hiçbir şey: isteğe bağlıdır ve silinebilir |
| IPTC kaynak etiketi | Dosya yapay zeka kaynağı beyan ediyor | Hiçbir şey: etiketler eksik ya da silinmiş olabilir |
| Filigran dedektörü | Bildiği filigran bulundu | Yalnızca o filigranın algılanmadığı |
| Görsel inceleme | Şüphe için bir neden | Hiçbir şey: temiz görünen resim de üretilmiş olabilir |

Sağ sütunu iki kez okuyun. Hataların çoğu orada yapılır.

## 1. adım: yakınlaştırmadan önce kaynağı bulun

Görseli ilk kimin, ne zaman paylaştığını ve ne iddia ettiğini sorun. Zaten kullandığınız bir arama motorunda ters görsel arama yapın. Daha eski bir kopya, daha büyük bir sürüm ya da sorumluluğunu üstlenen bir haber kuruluşu veya resmi hesap arayın.

Bu adım hiçbir yapay zeka dedektörünün yakalayamayacağı bir sorunu da yakalar: **yanlış açıklamalı gerçek fotoğraf**. Eski bir sel fotoğrafının bugünkü sel diye sunulması hiç de yapay değildir, yine de yanıltır.

İddia önemliyse metin yanıtlarında kullanacağınız alışkanlıkları uygulayın. [Yapay zeka doğrulama kontrol listesi](@res:hallucination) bunun için kısa bir listedir.

## 2. adım: köken verilerini okuyun

Bazı kameralar, düzenleyiciler ve üreticiler, C2PA standardına dayanan **İçerik Kimlik Bilgileri** ekler. [C2PA açıklayıcı belgesi](https://spec.c2pa.org/specifications/specifications/2.2/explainer/Explainer.html) bunları bir varlığın kökeninin kriptografik olarak bağlanmış kaydı olarak tanımlar. Kayıt ile dosya arasındaki bağı koparan değişiklikler tespit edilebilir.

Aynı belge sınırlar konusunda açıktır:

- Köken bilgisi tek başına içeriğin doğru ya da isabetli olup olmadığını söyleyemez.
- Geçmiş eksik olabilir; örneğin onu kaydetmeyen bir araçta düzenleme yapıldıktan sonra.
- Kimlik bilgileri isteğe bağlıdır, bu yüzden yokluğu bir resmi güvenilmez yapmaz.

[C2PA SSS](https://c2pa.org/faqs/) sayfası verinin dosyadan ayrılabileceğini de söyler. Görünmez filigranlar ya da parmak izleri onu geri bulmaya yardımcı olabilir, ama her resim için buna güvenmemelisiniz.

İkinci ve daha basit bir işaret, Digital Source Type adlı meta veri alanıdır. [IPTC fotoğraf meta verisi kılavuzu](https://www.iptc.org/std/photometadata/documentation/userguide/), yapay zeka ile üretilen medyada `trainedAlgorithmicMedia` değerinin kullanılması gerektiğini söyler. Bu, dosyaya yazılmış bir beyandır, adli bir bulgu değildir.

## Python ile hızlı yerel kontrol

Bu betik bir dosyada bu metin işaretlerinden birkaçını arar. Çevrimdışı çalışır, yalnızca standart kitaplığı kullanır ve hiçbir şey yüklemez. Resim özel olduğunda bu önemlidir.

```python
import sys
from pathlib import Path

# Byte strings worth noticing (compared in lower case).
MARKERS = {
    b"c2pa": "mentions c2pa",
    b"trainedalgorithmicmedia": "AI source label",
    b"compositewithtrainedalgorithmicmedia": "AI-composite label",
    b"compositesynthetic": "synthetic composite label",
}


def scan(data):
    low = data.lower()
    return [label for marker, label in MARKERS.items() if marker in low]


def report(name, data):
    found = scan(data)
    print(f"{name}: " + ("; ".join(found) if found else "no marker found (this proves nothing)"))
    return found


if len(sys.argv) > 1:
    for arg in sys.argv[1:]:
        report(arg, Path(arg).read_bytes())
else:
    # Self-test on made-up bytes. These are not real image files.
    a = report("demo-labelled", b"....Iptc4xmpExt:DigitalSourceType=trainedAlgorithmicMedia....")
    b = report("demo-credentials", b"....jumb....c2pa....")
    c = report("demo-stripped", b"....pixels only....")
    assert a == ["AI source label"] and b == ["mentions c2pa"] and c == []
```

`scan_marks.py` olarak kaydedin. Kendi dosyanız için `python3 scan_marks.py photo.jpg` çalıştırın ya da öz test için argümansız çalıştırın; öz test şunu yazdırır:

```text
demo-labelled: AI source label
demo-credentials: mentions c2pa
demo-stripped: no marker found (this proves nothing)
```

Bulgunun ne olduğu konusunda net olun. Betik **hiçbir imzayı doğrulamaz**. Yalnızca belirli harflerin dosyanın bir yerinde geçtiğini fark eder. Bu harfleri herkes bir dosyaya yazabilir; sıkıştırılmış ya da başka yerde saklanan veriler de gözden kaçar. Bulguyu, kimlik bilgilerini düzgün bir doğrulayıcıyla incelemek için neden sayın.

Mümkünse özgün dosya üzerinde çalışın. Ekran görüntüsü, ekranın yeni bir resmidir; özgün dosyanın meta verisini taşımasını beklemeyin. Gönderenden dosyanın kendisini isteyin.

## 3. adım: kapsamını bilerek filigran dedektörü kullanın

Google, yapay zeka modellerinden çıkan içeriğe SynthID adlı görünmez bir filigran ekler ve Gemini uygulaması bunu kontrol edebilir. [Google'ın yardım sayfasına](https://support.google.com/gemini/answer/16722517) göre:

- Filigran kontrolü yalnızca Google yapay zeka araçlarıyla yapılan içeriği tanır.
- SynthID algılanmazsa resmi yine de başka bir yapay zeka sistemi yapmış olabilir.
- Sonuç belirsiz olabilir; örneğin filigran taşıyacak kadar ayrıntı yoksa ya da düzenleme çok küçükse.
- Gemini ayrıca listelenen ürünlerden gelen 2.2 ve sonraki sürüm İçerik Kimlik Bilgilerini okuyabilir; uzakta saklanan meta veri desteklenmez.
- Dosya boyutu sınırları ve günlük bir kota vardır.

Dolayısıyla "Gemini SynthID bulamadı" dar bir ifadedir, temiz raporu değildir. Yüklemek dosyayı üçüncü bir tarafa da gönderir. Kimlik kartlarını, tıbbi görüntüleri ya da başkalarının özel fotoğraflarını düşünmeden yüklemeyin; [yapay zeka gizlilik ayarları kontrol listesine](@guide:ai-privacy-checklist) bakın.

Tek bir "yapay zeka olasılığı" puanı vaat eden sitelere temkinli yaklaşın. Hangi üreticilerle test edildiklerini, yeniden boyutlandırılmış ya da yeniden sıkıştırılmış dosyalarda ne yaptıklarını ve kanıtın nerede yayımlandığını sorun. Öğrenemiyorsanız puanı kanıt saymayın.

## 4. adım: resme bakın, en son adım olarak

[FBI'ın üretken yapay zeka dolandırıcılığına dair kamu duyurusu](https://www.ic3.gov/PSA/2024/PSA241203), bozuk eller ya da ayaklar, gerçekçi olmayan dişler veya gözler, tuhaf yüzler, gerçekçi olmayan aksesuarlar, hatalı gölgeler, filigranlar ve videoda garip hareket gibi kusurlara bakmayı önerir.

Durağan bir görsel için pratik bir sıra:

1. Eller, kulaklar, dişler ve gözler.
2. Tabelalardaki, yaka kartlarındaki ve ambalajlardaki yazılar.
3. Gölgeler ve yansımalar: ışığın yeri konusunda uyuşuyorlar mı?
4. Saç, gözlük ya da takının arka planla buluştuğu kenarlar.
5. Kalabalıklarda ve desenlerde yinelenen ya da erimiş ayrıntılar.

Bunlar ipucudur, test değil. Gerçek fotoğraflar hareket bulanıklığı, filtre, sıkıştırma ya da güzelleştirme ayarları yüzünden tuhaf görünebilir. Üreticiler değişir; bir zamanlar yaygın olan bir kusur bir sonraki resimde görünmeyebilir. Bu resimlerin nasıl üretildiğini anlamak isterseniz [ücretsiz yapay zeka görsel oluşturucuları](@guide:free-ai-image-generators) rehberini okuyun.

## Örnek bir karar

Kasabanızdaki çökmüş bir köprünün, hemen paylaşmanızı isteyen bir notla iletilmiş fotoğrafını düşünün.

- Arıyorsunuz; hiçbir yerel yetkilinin ya da haber kuruluşunun bunu bildirmediğini görüyorsunuz.
- Dosyada kimlik bilgisi yok; bu size hiçbir şey söylemez.
- Filigran kontrolü bir şey bildirmiyor; bu yalnızca o kontrolün görebildiklerini eler.
- Bir korkuluk tuhaf biçimde eğik görünüyor; bu hasar, sıkıştırma ya da üretim olabilir.

Doğru sonuç **doğrulanmamış** olduğudur. Paylaşmayın. İletmemek için sahte olduğunu kanıtlamanız gerekmez.

## Para ya da güvenlik söz konusuysa

Sahte bir resim çoğu zaman bir dolandırıcılığın parçalarından biridir: hastanedeki bir "akraba", hasar fotoğraflı bir "koli", hiç tanışmadığınız birinin profili. Böyle durumlarda pikselleri incelemeyi bırakın ve kişiyi zaten güvendiğiniz bir kanaldan doğrulayın. [Yapay zeka sesli ve deepfake dolandırıcılık aramaları](@guide:voice-clone-scams) rehberi, bunu ailenizle nasıl kuracağınızı anlatır.

Yapay zeka araçlarıyla ilgili günlük alışkanlıklar için [yapay zekayı güvenli kullanma rehberi](@guide:safety) ve yazdırılabilir [güvenli yapay zeka kullanımı kontrol listesi](@res:safety) iyi yardımcılardır. Kendiniz görsel yayımlıyorsanız yapay zekanın onu ne zaman ürettiğini ya da değiştirdiğini belirtin; [yapay zeka içerik açıklamamız](@page:ai) bunu belirtmenin bir yolunu gösterir.

## Derine inin: imza kontrolü ile tahmin

İki tür araç kolayca karıştırılır. **Köken doğrulayıcı** bir imzayı kontrol eder: bu kayıt imzalanmış mı ve hâlâ dosyayla eşleşiyor mu? **Dedektör** ise içerikten bir şey tahmin eder ya da gizli bir işaret arar. Birincisi kayıt hakkında kesin konuşabilir ama kaydı olmayan dosyalar için hiçbir şey söylemez. İkincisi meta verisiz dosyaları kapsayabilir, ama yalnızca yöntemi nereye kadar uzanıyorsa.

Geçerli bir imza bile bir soru bırakır: imzalayana güveniyor musunuz ve tam olarak neyi öne sürdü? C2PA açıklayıcı belgesi imzalayana yalnızca belirli, listelenmiş beyanları atfeder ve kimliğin çekirdek belirtim tarafından tek başına kapsanmadığını söyler. Bir rozette durmak yerine kaydın ne dediğini okuyun.

## Önemli çıkarımlar

- Piksellerden değil kaynaktan başlayın.
- Bulgu bilgi verebilir; bulgusuzluk çok az şey kanıtlar.
- Bir dedektörün hangi üreticileri kapsadığını bilin.
- Biri para ya da acil eylem istiyorsa resmi değil kişiyi doğrulayın.

## Sık sorulan sorular

### Herhangi bir araç bir fotoğrafın gerçek olduğunu kesin söyleyebilir mi?

İşaretlerin yokluğundan hayır. Güvendiğiniz bir imzalayandan gelen geçerli köken bilgisi, dosyanın nereden geldiğini destekleyebilir. Yine de sahnenin açıklamanın iddia ettiği anlama geldiğini kanıtlamaz.

### Meta verinin silinmesi birinin bir şey sakladığı anlamına mı gelir?

Şart değil. Meta veri sıradan kopyalama, ekran görüntüsü ya da işleme sırasında kaybolabilir. Eksik veri yalnızca eksiktir.

### Yüzlerde kendi gözüme güvenmeli miyim?

Onları karar vermek için değil, şüphe uyandırmak için kullanın. Kaynağı doğrulayın; tanıdıklarınızdan gelen isteklerde kayıtlı numaralarından arayın.

### Karar veremezsem ne yazmalıyım?

"Bu görseli doğrulayamadım" deyin ve neleri kontrol ettiğinizi sıralayın. Bu, kendinden emin bir tahminden daha yararlıdır.
