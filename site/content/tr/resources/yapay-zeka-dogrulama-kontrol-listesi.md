---
id: hallucination
title: "Yapay Zeka Doğrulama Kontrol Listesi: Bir Yapay Zeka Yanıtı Nasıl Doğrulanır"
description: "Yapay zeka yanıtını 20 dakikada nasıl doğrularsınız: altı iddialık uygulamalı bir örnek, her zaman kontrol edilmesi gereken sekiz iddia türü ve yazdırılabilir bir kontrol listesi."
date: 2026-11-27
updated: 2026-12-02
verified: 2026-12-02
format: case-study
tags: yapay zeka halüsinasyonları | bilgi doğrulama | yapay zeka yanıtlarını doğrulama | atıflar | doğruluk için istem yazma
value: "Bir yapay zeka yanıtındaki altı iddianın nasıl kontrol edildiğini, düzeltildiğini ya da çıkarıldığını adım adım gösteren uygulamalı bir örnek; ayrıca her seferinde kontrol edilmeyi hak eden iddia türleri."
image: /img/resources/ai-fact-check-checklist.svg
image_alt: "Bir yapay zeka yanıtındaki altı iddiayı, yapılan kontrolü ve sonucu gösteren tablo: ikisi korundu, ikisi düzeltildi, ikisi çıkarıldı."
---

İçinde altı olgu bulunan bir yapay zeka yanıtında çoğu zaman ikisi yanlıştır ya da bulunamaz. Bu, herhangi bir modelle ilgili bir vaat değil; yayımlamadan önce kontrol etmeniz için bir gerekçedir. Aşağıda önce uygulamalı bir örnek, ardından arkasındaki kontrol listesi var.

![Bir yapay zeka yanıtındaki altı iddia ve kontrolün bulduğu sonuçlar|Örnek senaryo: uydurma sayılar, gerçek yöntem.](/img/resources/ai-fact-check-checklist.svg)

## Örnek: altı "olgu" içeren bir sunum

**Açıkça belirtelim: bu, gerçek bir olay değil, örnek bir senaryodur. Şirket, adlar ve sayılar yöntemi göstermek için uydurulmuştur.**

Ayşe, elektrikli bisiklet satan küçük bir dükkân işletiyor. Cuma günü bankayla toplantısı var. Çarşamba akşamı bir yapay zeka asistanına şunu soruyor: "Elektrikli bisikletler için istatistikli kısa bir pazar özeti, bir akademik kaynak ve bir uzman alıntısı ver."

Yanıt saniyeler içinde geliyor. Derli toplu görünüyor. İçinde kontrol edilebilir altı iddia var:

1. Elektrikli bisiklet pazarı 2023'te %38 büyüdü.
2. "Chen ve Ruiz" imzalı 2022 tarihli bir makale, elektrikli bisikletlerin işe gidiş-geliş sırasındaki araba yolculuklarını azalttığını gösteriyor.
3. Tanınmış bir markanın CEO'sundan alıntı: "Sürücüler her şeyin üstünde menzil istiyor."
4. Bir sektör raporuna giden bağlantı.
5. Lider marka 2015'te kurulmuş.
6. Tipik bir pil 80 km dayanıyor.

Ayşe üsluba güvenmiyor. Kontrol listesinin söylediğini yapıyor: kontrol edilebilecek her iddiayı vurguluyor, sonra her kaynağı açıyor.

### Bulduğu sonuçlar (yaklaşık 20 dakika)

| # | İddia | Ne yaptı | Sonuç |
| --- | --- | --- | --- |
| 1 | %38 büyüme | Özgün pazar raporunu aradı | Rapor %12 diyor. **Düzeltildi.** |
| 2 | Chen ve Ruiz, 2022 | Başlığı ve yazarları bir makale veritabanında aradı | Böyle bir makale yok. **Çıkarıldı.** |
| 3 | CEO alıntısı | Röportaj metnini aradı | Orada yok. **Çıkarıldı.** |
| 4 | Sektör raporu bağlantısı | Açtı, ilgili sayfayı okudu | Çalışıyor, yanıtta yazanı söylüyor. **Korundu.** |
| 5 | 2015'te kuruldu | Markanın resmi sitesine baktı | Doğru. **Korundu.** |
| 6 | 80 km pil | Üreticinin özellik tablosunu okudu | O model için 60 km. **Düzeltildi.** |

İkisi korundu, ikisi düzeltildi, ikisi çıkarıldı. Örüntüye dikkat edin. Yanıt *genel* olduğu yerde doğruydu (kuruluş yılı, kolay bir bağlantı). *Kesin ve araştırması zor* olduğu yerde yanlıştı: bir yüzde, bir makale, bir alıntı.

Ayşe, her birinin nereden geldiğini belirten bir notla birlikte üç sağlam olgu içeren daha temiz bir özet gönderdi. Banka %12'yi sordu. Rapor elinin altında açıktı.

## Bu neden hep yaşanıyor

Bir dil modeli en olası sonraki sözcükleri yazar. Ona bir arama aracı ya da kendi metninizi vermediyseniz olguları aramaz. Bilmediği zaman akıcı bir tahmin üretmek, doğru bir ifade üretmek kadar kolaydır. Bu yüzden yanlış bir yanıt kulağa tıpkı doğru bir yanıt gibi gelir. İşte bu nedenle şunu söylüyoruz: akıcı olması doğru olduğu anlamına gelmez.

## 1. adım: sormadan önce

Bu dört alışkanlık, birçok hatayı daha oluşmadan ortadan kaldırır.

- **Yanıt bir belgeden gelmeliyse kaynak metni yapıştırın.** Model o zaman belleğinden değil, sizin metninizden özet çıkarır. Doğrulama: "Bunu hangi cümle destekliyor?" diye sorun ve o cümleyi bulun.
- **"Emin değilsen bunu söyle" deyin.** Modele güvenli bir çıkış yolu verir. Doğrulama: yanıtı olmadığını bildiğiniz bir soruda deneyin; iyi bir yanıt bilmediğini kabul eder.
- **Kaynak, bağlantı ya da alıntı uydurmamasını isteyin.** Hepsini durdurmaz ama sahte öğelerin sayısı düşer. Doğrulama: her bağlantının açıldığını kontrol edin.
- **Görevi dar tutun.** "Bu sayfayı beş maddede özetle", "elektrikli bisikletler hakkında her şeyi anlat" isteğinden daha güvenlidir. Doğrulama: artık kaç iddiayı kontrol etmeniz gerektiğini sayın; ne kadar azsa o kadar iyi.

## 2. adım: her zaman kontrol edilecek sekiz iddia türü

| İddia türü | Neden yanlış çıkar | Nasıl doğrulanır |
| --- | --- | --- |
| Adlar, unvanlar, görevler | İnsanların görevi değişir; adlar karışır | Resmi web sitesi ya da güvenilir bir rehber |
| Sayılar ve istatistikler | Akla yatkın rakamlar üretmek kolaydır | Özgün rapor ya da veri kümesi |
| Tarihler ve güncel olaylar | Eğitim verisinin bir kesim tarihi vardır | Güvenilir haber ya da resmi duyuru |
| Atıflar ve makaleler | Başlıklar gerçek sözcüklerden birleştirilebilir | Başlığı ve yazarı bir kütüphanede ya da veritabanında arayın |
| Bağlantılar | Adresler doğru görünüp hiçbir yere gitmeyebilir | Açın ve ilgili bölümü okuyun |
| Alıntılar | Model başka sözcüklerle anlatır, sonra tırnak işareti ekler | Özgün metni bulun |
| Kod, komutlar, ayarlar | Seçenekler sürüme göre değişir | Resmi belgeler ve bir deneme çalıştırması |
| Hukuki, tıbbi, finansal noktalar | Kurallar yere ve kişiye bağlıdır | Yetkin bir uzman ya da resmi kaynak |

## 3. adım: yanıttan sonra

Bu sırayı izleyin. Ayşe'nin kullandığı sıranın aynısı.

1. **Kontrol edilebilecek her iddiayı vurgulayın.** Neyin onu çürüteceğini söyleyemiyorsanız, o bir olgu değil, görüştür.
2. **Her kaynağı açın ve yanıtın iddia ettiğini söylediğini doğrulayın.** Gerçek bir kaynak da yanlış alıntılanabilir.
3. **Önemli noktaları ikinci, bağımsız bir kaynakla çapraz kontrol edin.** Birbirinden kopyalayan iki sayfa tek kaynaktır.
4. **Belgeye dayalı yanıtlarda "Metnimin hangi bölümü bunu destekliyor?" diye sorun.** Sonra o bölümü kendiniz bulun.
5. **Soruyu farklı biçimde yeniden sorun ve karşılaştırın.** Yanıtlar çelişiyorsa ikisini de doğrulanmamış sayın.
6. **Doğrulayamadığınız her şeyi çıkarın ya da yumuşatın.** "Raporlar gösteriyor ki" ancak ortada bir rapor varsa dürüsttür.
7. **Kullandığınız kaynakları not edin.** Gelecek hafta hatırlamayacaksınız.
8. **Riski yüksek içeriği yetkin birine inceletin.** Sağlık, hukuk, para ve güvenlik buraya girer.

## Sık yapılan hatalar

- **Yalnızca tuhaf görünen iddiayı kontrol etmek.** Halüsinasyonlar çoğu zaman sıradan görünür.
- **Aynı modele "emin misin?" diye sormak.** Yeni bir kanıt olmadan onaylayabilir ya da fikrini değiştirebilir. Dış bir kaynak kullanın.
- **Bir kaynağa var olduğu için güvenmek.** Sayfayı okuyun; yanlış iddiaların çoğu gerçek belgelere atıf yapar.
- **Araçta web araması var diye kontrolü atlamak.** Arama yardımcı olur, ama bulduğunun özeti yine de yanlış olabilir.

## Derine inin

Araştırmacılar iki geniş halüsinasyon türü tanımlıyor: verilen kaynakla çelişen çıktı ve hiçbir kaynakla desteklenemeyen çıktı. İlk düzeltmeniz farklıdır. İlk tür için bağlamı ve yönergeleri sıkılaştırın. İkincisi için getirme ya da doğrulama ekleyin. Bu alandaki bir derleme sınıflandırmayı veriyor; OpenAI ise eğitimin ve değerlendirmenin belirsizliği kabul etmek yerine tahmin etmeyi ödüllendirdiğini savunan bir analiz yayımladı. Bu analiz, modellerin neden kendinden emin biçimde tahmin yürüttüğünü açıklamaya yardımcı oluyor.

RAG (retrieval-augmented generation; bkz. [Yeni başlayanlar için RAG](@guide:rag)) desteklenmeyen yanıtları azaltır ama ortadan kaldırmaz: model getirilen metni yok sayabilir, yanlış okuyabilir ya da ona fazla güvenebilir. Kendi hattınızda her iddiayı kaynağıyla birlikte günlüğe kaydedin ve her değişiklikten sonra sabit bir soru kümesini test edin.

**Bu ne zaman geçerli değil?** Beyin fırtınası, isim bulma ya da ilk taslaklarda tam bir doğrulama zaman kaybıdır. Emeği riskle orantılı tutun. Yanlış bir şaka ucuzdur; yanlış bir doz değildir.

## Sık sorulan sorular

### Bir yapay zekanın halüsinasyon görmesini durdurabilir miyim?

Hayır. Kaynak metinle, dar görevlerle ve "bilmiyorum" deme izniyle azaltabilirsiniz ama ortadan kaldıramazsınız. Önemli olan her şeyi doğrulamayı planlayın.

### Web aramalı bir yapay zekanın atıfları doğrulanmış sayılır mı?

Hayır. Bağlantıyı açın ve ilgili pasajı okuyun. Atıf, aracın nereye baktığını gösterir; özetin doğru olduğunu değil.

### Kontrol ne kadar sürmeli?

Riske göre ayarlayın. Yukarıdaki örnekte altı iddia yaklaşık 20 dakika sürdü. Gündelik bir taslak için iki dakikalık göz gezdirme yeterli olabilir.

## Kaynaklar

Son doğrulama: 2026-12-02.

- [Why language models hallucinate (OpenAI)](https://openai.com/index/why-language-models-hallucinate/)
- [Survey of Hallucination in Natural Language Generation (Ji et al.)](https://arxiv.org/abs/2202.03629)
- [Retrieval-Augmented Generation for Knowledge-Intensive NLP Tasks (Lewis et al.)](https://arxiv.org/abs/2005.11401)
- [Reduce hallucinations (Anthropic belgeleri)](https://docs.anthropic.com/en/docs/test-and-evaluate/strengthen-guardrails/reduce-hallucinations)

## İlgili

- [Yapay zeka halüsinasyonları açıklandı](@guide:hallucination)
- [Yapay zekayı güvenle kullanma](@guide:safety)
- [Yeni başlayanlar için RAG](@guide:rag)
- [Güvenli yapay zeka kullanımı kontrol listesi](@res:safety)
- [Daha iyi istemler yazın](@guide:prompts)

## Yazdırılabilir kontrol listesi {#print}

### Sormadan önce

- [ ] Yanıt bir belgeden gelmeliyse kaynak metni yapıştırdım.
- [ ] Modele "Emin değilsen bunu söyle" dedim.
- [ ] Kaynak, bağlantı veya alıntı uydurmamasını istedim.
- [ ] Görevi dar ve belirli tuttum.

### Yüksek riskli iddialar: her zaman kontrol edin

| İddia türü | Nasıl doğrulanır |
| --- | --- |
| Adlar, unvanlar, görevler | Resmi web sitesi ya da güvenilir bir rehber |
| Sayılar ve istatistikler | Özgün rapor ya da veri kümesi |
| Tarihler ve güncel olaylar | Güvenilir haber ya da resmi duyuru |
| Atıflar ve makaleler | Başlığı ve yazarı bir kütüphanede ya da veritabanında arayın |
| Bağlantılar | Açın ve ilgili bölümü okuyun |
| Alıntılar | Özgün metni bulun |
| Kod, komutlar, ayarlar | Resmi belgeler ve bir deneme çalıştırması |
| Hukuki, tıbbi, finansal noktalar | Yetkin bir uzman ya da resmi kaynak |

### Yanıttan sonra

- [ ] Kontrol edilebilecek her iddiayı vurguladım.
- [ ] Her kaynağı açtım ve yanıtın iddia ettiğini söylediğini doğruladım.
- [ ] Önemli noktaları ikinci, bağımsız bir kaynakla çapraz kontrol ettim.
- [ ] Belgeye dayalı yanıtlarda "Metnimin hangi bölümü bunu destekliyor?" diye sordum.
- [ ] Soruyu farklı biçimde yeniden sordum ve yanıtları karşılaştırdım.
- [ ] Doğrulayamadığım her şeyi çıkardım ya da yumuşattım.
- [ ] Kullandığım kaynakları not ettim.
- [ ] Riski yüksek içeriği yetkin birine incelettim.

### Kırmızı bayraklar

- Az bilinen bir konuda çok kesin ayrıntılar
- Bulamadığınız kaynaklar
- Yeniden sorduğunuzda değişen yanıtlar
- Dayanağı belirtilmeyen kendinden emin bir ton

### Unutmayın

Yapay zeka çıktısı bir taslaktır. Akıcı olması doğru olduğu anlamına gelmez.
