---
id: ai-resume-builder
title: Yapay Zeka ile CV Hazırlama: CV'nizi Gerçeklikten Uzaklaştıran 7 Hata
description: Yapay zeka ile CV hazırlamanın dürüst yolu: uydurma beceri ya da bilgi eklemeden, işe alımcının da tarama yazılımının da anlayacağı şekilde yeniden yazın.
date: 2026-12-17
publish_at: 2026-12-17T06:00
order: 107
category: workflows
tags: yapay zeka ile CV hazırlama|iş arama|CV yazımı
tagkeys: resume-builder|job-search|cv-writing
flow: Gerçekleri toplayın>İlanı yapıştırın>Yeniden yazın>Doğrulayın>Biçimlendirip dışa aktarın
glance: Süre=Yaklaşık bir akşam|Maliyet=Ücretsiz sürümler yeter|Risk=Uydurma beceriler ve tarihler
anchors: yapay zeka ile CV hazırlama|yapay zeka CV oluşturucu|CV'yi yapay zeka ile yeniden yazma|yapay zeka özgeçmiş araçları|ATS uyumlu CV
sources: İşe Alımda Sorumlu Yapay Zeka (Birleşik Krallık Hükümeti)|https://www.gov.uk/government/publications/responsible-ai-in-recruitment-guide/responsible-ai-in-recruitment;;ICO: işe alımda otomatik karar verme ve profil çıkarma|https://ico.org.uk/for-organisations/uk-gdpr-guidance-and-resources/employment/recruitment-and-selection/automated-decision-making-and-profiling-for-recruitment-and-selection;;Santa Clara Üniversitesi Kariyer Merkezi: yaygın ATS biçim hataları|https://www.scu.edu/careercenter/toolkit/job-scan-common-ats-resume-formatting-mistakes/;;Anthropic istem yazımı belgeleri|https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices
related: prompts, hallucination, ai-interview-practice, prompt-engineering-guide, best-free-ai-tools
level: Başlangıç
verified: 2026-12-02
value: Yapay zekayla düzenlenen CV'ler için bir iddia denetimi akışı (kanıt defteri, [NUMBER?] yer tutucuları, desteksiz iddiaları arayan ikinci tur istemi) ve ana CV tutmak mı uyarlamak mı sorusu için karar tablosu.
format: mistakes
opening: command-or-code
approved: 2026-12-05 owner standing rule 2026-12-04: web articles publish when QA passes; translation reviewed by a separate AI agent (owner decision 2026-12-05 relayed by coordinating session: no native review)
---

```text
CV'mi yeniden yaz. Harika olsun.
```

Bu tek satırlık istem en yaygın ilk hatadır ve diğerlerinin çoğunu açıklar. Hiç gerçek bilgi ve kural verilmeyen bir model, yazabildiği en iyi görünen kişiyi yazar; o kişi, siz ikisini de yapmamışken "on iki kişilik bir ekibi yönetmiş" ve "Kubernetes'e hâkim olmuş" olabilir. **Yapay zeka ile CV hazırlama** aracı bir doğruluk makinesi değildir. Verdiğiniz bilgiden yola çıkıp akıcı metin tahmin eden bir editördür.

Bu sayfa, insanların yaptığı hataların bir listesi olarak düzenlendi; her birinde ne olduğu, neden olduğu ve çözümü var. Sırayla düzeltin; hem işe alımcının hem de tarama aracının okuyabildiği ve görüşmede satır satır savunabileceğiniz bir CV'ye ulaşırsınız. İster resume ister CV deyin, ister ücretsiz bir sohbet botu ister özel bir oluşturucu kullanın, aynı tavsiyeler geçerlidir.

## Yapay zeka ile CV hazırlama nerede yardım eder, nerede zarar verir

ChatGPT, Claude ve Gemini gibi genel sohbet botlarından, şablonu ve indirme düğmesi olan özel sitelere kadar çoğu araç arka planda aynı işi yapar: metni devam ettirir. Bu onları uzun cümleleri sıkılaştırmada, görev listesini başarı ifadesine dönüştürmede, dilinizi iş ilanıyla eşleştirmede ve tutarsızlıkları fark etmede iyi kılar. Aynı özellik onları sayı, unvan ve araç uydurmada, istihdam boşluklarını sahte tarihlerle düzleştirmede ve diğer her adayın da kullandığı kalıp ifadeleri tekrarlamada riskli kılar.

Bir modelin neden yanlış şeyleri güvenle söylediğini [yapay zeka halüsinasyonları](@guide:hallucination) rehberimizde anlattık. Bir CV'deki halüsinasyon komik bir sürçme değildir. Bir iş teklifine, ortaya çıkarsa sonradan işinize bile mal olabilir.

## Girdiyle ilgili hatalar

### 1. hata: yapay zekaya çalışacak malzeme vermemek

**Ne olur:** zayıf, eski bir CV'yi yapıştırıp iyileştirmesini istersiniz; model boşlukları akla yatkın dolgu ile doldurur.
**Neden:** bir dil modeli bir şey üretmek zorundadır ve gerçek bilgi yoksa en olası metin geneldir.
**Çözüm:** herhangi bir aracı açmadan önce "kaynak gerçekler" adlı düz bir belge yazın. Her iş için işvereni, unvanınızı, başlangıç ve bitiş ayını ve nelerden sorumlu olduğunuzu yazın. Kanıtlayabileceğiniz sonuçları, "her gün", "bazen" ve "çok az" diye ayırdığınız araçları ve eğitiminizi tarihleriyle ekleyin. Emin olmadığınız her şeyin yanına soru işareti koyun. Bir sayıyı bilmiyorsanız onu dışarıda bırakın ya da eski bir rapor veya panoda bulun. Rakamsız ama inandırıcı bir cümle, kesin görünümlü bir uydurmadan iyidir.

### 2. hata: iş ilanını atlamak

**Ne olur:** yeniden yazım cilalı görünür ama işverenin dilinden hiçbir şey kullanmaz; yorgun bir işe alımcı ya da anahtar sözcük araması eşleşen bir şey bulamaz.
**Neden:** ilan "paydaş yönetimi" diyor, CV'niz "insanlarla ilgilenme" diyorsa aynı beceriyi farklı sözcüklerle anlatıyor olabilirsiniz.
**Çözüm:** ilanı yeni bir sohbete yapıştırın ve henüz yeniden yazım istemeden yalnızca bir liste isteyin:

```text
İşte bir iş ilanı. Şunları listele: (1) olmazsa olmaz gereklilikler,
(2) olsa iyi olur denenler, (3) kullanılan anahtar sözcükler ve ifadeler, birebir.
Henüz hiçbir şeyi yeniden yazma.
```

Sonra hangi maddelerin sizin için doğru olduğuna siz karar verin. Gerçekten yaptığınız şeyler için işverenin sözcüklerini kullanmak çeviridir. Yapmadığınız şeyler için kullanmak uydurmadır.

### 3. hata: CV'nin tamamını tek seferde yeniden yazdırmak

**Ne olur:** bir işin ayrıntıları diğerine sızar ve hangi satırın nereden geldiğini bilemezsiniz.
**Neden:** çok sayıda pozisyon içeren uzun bir istem, modele karıştırmak ve yumuşatmak için daha fazla alan verir.
**Çözüm:** her seferinde tek bir pozisyonu yeniden yazdırın. Modele o işin kaynak gerçeklerini, anahtar sözcük listesini ve katı kuralları verin: "Sen bir editörsün. Bilgi eklemezsin. Yalnızca verdiğim bilgileri kullan. Bir sayı eksikse tahmin etmek yerine [NUMBER?] yaz. Her maddeye güçlü bir fiille başla, en fazla 20 sözcük. 4 ila 6 madde ver ve emin olmadığın her şeyi listele." [İstem yazma rehberimiz](@guide:prompts) kuralların muğlak isteklerden neden üstün olduğunu anlatır; [prompt mühendisliği rehberi](@guide:prompt-engineering-guide) daha derine iner. En yararlı kısım yer tutucudur: her [NUMBER?], modelin uydurmak istediği bir yeri işaretler; böylece gerçek bir rakam verir ya da iddiayı silersiniz.

## Çıktıyla ilgili hatalar

### 4. hata: taslağa doğrulamadan güvenmek

**Ne olur:** sessiz yükseltmeler gözden kaçar. İnsanların atladığı adım budur ve sizi koruyan da budur.
**Neden:** fiiller yukarı kayar, çünkü güçlü fiiller kulağa daha iyi gelir.
**Çözüm:** taslağı kaynak gerçeklerinizin yanına koyun ve her maddeyi yeşil, sarı ya da kırmızı olarak işaretleyin. Yeşil gerçeklerinizle birebir uyuşur, kalsın. Sarı gerçekten daha güçlü ya da daha muğlaktır; fiili yumuşatın ya da gerçek ayrıntıyı ekleyin. Kırmızı gerçeklerinizde hiç yoktur; silin. Tarihleri, unvanları, ekip büyüklüklerini ve araç adlarını da kontrol edin. [Doğrulama kontrol listemiz](@res:hallucination) bunun yazdırılabilir bir yoludur. Tipik bir sarı şöyle görünür:

```diff
- On iki kişilik ekibi yöneterek geçişi tamamladım
+ On iki kişilik ekibin geçişi tamamlamasına yardım ettim (benim payım: veri kontrolleri)
- Kubernetes'e hâkimim
+ Kubernetes'i dağıtımlar için ayda birkaç kez kullandım
```

Yaygın sessiz yalanlar, "yardım ettim"in "yönettim"e, "kullandım"ın "hâkimim"e ve "katıldım"ın "idare ettim"e dönüşmesidir.

### 5. hata: yazılımın dosyayı nasıl okuduğunu görmezden gelmek

**Ne olur:** güzel bir tasarım, bir aday takip sistemi (ATS) onu ayrıştırırken içerik kaybeder.
**Neden:** sistemler şirketten şirkete değişir ve dışarıdan kimse birinin sizi nasıl puanlayacağına söz veremez; bu yüzden tavsiyeyi sihirli bir formül değil, bozulmayı önleme yolu olarak görün.
**Çözüm:** kariyer merkezi rehberleriyle başlayın. [Santa Clara Üniversitesi kariyer merkezi](https://www.scu.edu/careercenter/toolkit/job-scan-common-ats-resume-formatting-mistakes/), üstbilgi, altbilgi ve tabloların doğru ayrıştırılmayabileceği konusunda uyarır ve tutarlı tarih biçimleri ister. O sayfanın mutlaka kapsamadığı diğer yaygın öneriler şunlardır: sade başlıklarla tek sütunlu basit bir düzen, metin kutularında ya da görsellerde kritik hiçbir şey bulunmaması ve bir kelime işlemciden alınmış metin tabanlı bir dosya. Hızlı bir kendi kendine test: CV'yi düz metin olarak kaydedip okuyun. Sıra karışmışsa ya da içerik kaybolmuşsa bir ayrıştırıcı da zorlanabilir. Anahtar sözcüklerle dolu beyaz yazı gizleme gibi tüyoları görmezden gelin; güvenilir değildirler ve insan okuyucunun size güvenini kaybettirir.

### 6. hata: kendi sesinizi kaybetmek

**Ne olur:** özet bölümü broşür gibi okunur; işe alım yöneticilerinin pek çok CV'de gördüğü "sonuç odaklı profesyonel" gibi ifadelerle doludur.
**Neden:** model en yaygın ifade biçimine uzanır.
**Çözüm:** özeti yüksek sesle okuyun. Reklam gibi geliyorsa sade biçimde yeniden yazın: ne yapıyorsunuz ve kimin için. Üç seçenek isteyip beğendiğiniz kısımları birleştirin ya da doğal biçimde yazdığınız iki paragrafı yapıştırıp modelden o tonu yakalamasını isteyin. Yazar siz kalırsınız; araç editördür.

### 7. hata: gizlilik ve adaleti düşünmeden her şeyi yüklemek

**Ne olur:** adresiniz, telefon numaranız ve iş geçmişiniz, veri politikasını hiç okumadığınız bir siteye gider.
**Neden:** özel oluşturuculara başlamak kolaydır, gizlilik sayfasını atlamak da.
**Çözüm:** politikayı okuyun, taslak aşamasında gerekmeyen ayrıntıları çıkarın ve [yapay zekayı güvenli kullanma](@guide:safety) rehberimize bakın. Adalet tarafında, işverenler başvuruları ayıklamak için giderek daha fazla otomatik araç kullanıyor. Birleşik Krallık Bilgi Komiserliği (ICO), [işe alımda otomatik karar verme rehberi](https://ico.org.uk/for-organisations/uk-gdpr-guidance-and-resources/employment/recruitment-and-selection/automated-decision-making-and-profiling-for-recruitment-and-selection) yayımlıyor (sayfa, 2025'teki bir yasa değişikliğinden sonra gözden geçirildiğini not ediyor, durumunu kontrol edin) ve Birleşik Krallık hükümeti önyargı risklerini tartışan [İşe Alımda Sorumlu Yapay Zeka](https://www.gov.uk/government/publications/responsible-ai-in-recruitment-guide/responsible-ai-in-recruitment) rehberini yayımladı. Kurallar ülkeye göre değişir; otomatik bir kararın başvurunuzu etkilediğini düşünüyorsanız yaşadığınız yerin kurallarına bakın.

## Derine inin: her iddia için denetim izi

Yeşil-sarı-kırmızı kontrolü tek bir akşam için yeterlidir. Çok sayıda işe başvuruyorsanız daha sağlam bir şeye ihtiyacınız var, çünkü her uyarlanmış sürüm küçük bir yalanın sızması için yeni bir fırsattır.

**Bir kanıt defteri tutun.** Tek dosya, iddia başına bir satır: madde metni, gerçek kaynak (eski bir rapor, bir performans değerlendirmesi, bir kod deposu, doğrulayabilecek bir iş arkadaşı) ve bir güven notu. Kaynak satırı olmayan madde dışarı çıkmaz. İşe alımcı "bunu nasıl ölçtünüz?" diye sorduğunda cevabınız bu defterdir.

**İkinci tur denetim istemi çalıştırın.** Yeniden yazımdan sonra yeni bir sohbet açıp yalnızca gerçekleri ve son maddeleri yapıştırın:

```text
Sen katı bir doğrulayıcısın, editör değil.
GERÇEKLER: <kaynak gerçekleri yapıştırın>
TASLAK MADDELER: <son maddeleri yapıştırın>
Her madde için SUPPORTED (destekleniyor), STRETCHED (abartılmış) ya da UNSUPPORTED (desteksiz) yanıtı ver ve dayandığı gerçeği alıntıla.
Hiçbir şeyi yeniden yazma. Hiçbir gerçek desteklemiyorsa UNSUPPORTED de.
```

Bunu kanıt değil, hızlı bir ön kontrol sayın. Bir modeli denetleyen model ince yükseltmeleri kaçırabilir; son kapı yine sizin okumanızdır.

**Ana CV mi, uyarlanmış CV mi?**

| Durum | Daha iyi seçenek | Neden |
| --- | --- | --- |
| Tek tür role başvuruyorsunuz | Hafif düzeltmeli tek bir ana CV | Daha az sürüm, takip edilecek daha az hata |
| Farklı becerilere değer veren roller | Uyarlanmış özet ve beceriler, aynı gerçekler | İfade değişir, gerçekler değişmez |
| Yüzlerce başvuru | Ana CV artı kısa, uyarlanmış bir ön yazı | Tam yeniden yazımlar ölçeklenmez ve hataya davet çıkarır |

Diğer hata biçimleri: maddeleri okunmaz yapan anahtar sözcük yığma, bir boşluğu gizlemek için "düzleştirilen" tarihler, günlük kullanımı tek bir eğitimle karıştıran araç listeleri ve istem öyle dediği için aynı fiille başlayan bütün maddeler. Şişirilmiş bir iddiayı görüşmede ya da teknik elemede sınamak da kolaydır.

**Bu ne zaman geçerli değil?** Akademik CV'ler, tıp, hukuk ve kamu başvuruları ile sabit biçimleri ve doğrulanmış yeterlilikleri olan her ülke ya da sektör kendi kurallarını izler; bazıları belirli formlar ister. Referanslar ve kişisel ağlar da tabloyu değiştirir, çünkü CV'nizi önce bir insan okur. Bu durumlarda yapay zekayı yalnızca dil düzeltmesi için kullanın ve resmi şablonu izleyin.

## Yeniden kullanılabilir bir istemle deneyin

Bu istemleri sıfırdan uydurmak zorunda değilsiniz. Uyarlayabileceğiniz, "bilgi ekleme" kuralı olan editör tarzı bir istem içeren ücretsiz kopya kağıdımızı alın. [İstem şablonu kopya kağıdını](@res:prompts) indirin, kaynak gerçeklerinizi yapıştırın ve pozisyonları tek tek işleyin. Bunu çalıştıracağınız araçları karşılaştırıyorsanız [en iyi ücretsiz yapay zeka araçları](@guide:best-free-ai-tools) listemiz iyi bir başlangıçtır; ileride tekrarlayan iş arama görevlerini otomatikleştirmek isterseniz [yeni başlayanlar için n8n eğitimimiz](@guide:n8n-tutorial-beginners) basit bir iş akışının nasıl kurulduğunu gösterir.

## Önemli çıkarımlar

- Yapay zeka ile CV hazırlama aracı, yeni gerçekler yazan biri olarak değil, sizin verdiğiniz gerçeklerin editörü olarak en iyi çalışır.
- Bir "kaynak gerçekler" belgesiyle başlayın ve modelin bunun dışındaki hiçbir şeyi kullanmasını yasaklayın.
- Her tahminin görünür ve denetlenebilir olması için [NUMBER?] gibi yer tutucular kullanın.
- Her satırı yeşil, sarı ya da kırmızı işaretleyin ve destekleyemediğiniz her şeyi silin.
- Sade biçimlendirme kullanın ve gerçekten var olan becerileriniz için işverenin ifadelerini kullanın; hiçbir araç belirli bir tarama sisteminin CV'nize nasıl davranacağını garanti edemez.

## Sık sorulan sorular

### Yapay zeka ile CV hazırlama aracı kullanmak sorun olur mu?

Son belge doğru olduğu ve görüşmede her satırı açıklayabildiğiniz sürece sorun yok. İfadeyi iyileştirmek için yapay zeka kullanmak, bir arkadaştan okumasını istemeye benzer. Deneyim uydurmak için kullanmak dürüst değildir ve geri tepebilecek kısım budur.

### ATS, yapay zekayla yazılmış CV'mi reddeder mi?

Sistemlerin bir metni yalnızca yapay zeka yardımıyla yazıldığı için otomatik reddettiğine dair güvenilir bir kanıt yok; üstelik sistemler işverene göre değişir. Sorunlar genellikle dağınık biçimlendirmeden ya da ilgili ifadelerin eksikliğinden kaynaklanır. Düzeni sade, içeriği doğru ve somut tutun.

### CV yazmak için hangi yapay zeka en iyisi?

ChatGPT, Claude ve Gemini gibi birkaç genel asistan bu işi yapabilir; özel oluşturucular ise şablon ve dışa aktarma ekler. Özellikler ve ücretsiz sınırlar sık değişir; bir ikisinin ücretsiz sürümünü deneyip "bilgi ekleme" kuralınıza ne kadar uyduklarını karşılaştırın.

### İş ilanındaki anahtar sözcükleri CV'me koymalı mıyım?

Evet, gerçekten yaptığınız şeyleri anlatıyorlarsa. İlanın ifadelerini maddelerinize ve beceriler bölümünüze yansıtın. İlanın tamamını yapıştırmayın ya da anahtar sözcükleri beyaz yazıyla gizlemeyin; kolayca fark edilir ve dürüst görünmez.

### CV'mi bir yapay zeka aracına yüklemek güvenli mi?

Araca bağlıdır. CV kişisel bilgi içerir; önce sağlayıcının gizlilik ve veri ayarlarını okuyun, paylaşmanız gerekmeyenleri çıkarın ve taslak aşamasında tam adresinizi ve telefonunuzu dışarıda bırakmayı düşünün. Bunları son belgenize geri ekleyebilirsiniz.
