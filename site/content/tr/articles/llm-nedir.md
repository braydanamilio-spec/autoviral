---
id: llm-explained
title: LLM Nedir? Büyük Dil Modelleri Basitçe Anlatıldı
description: LLM nedir? Büyük bir dil modelinin sonraki kelimeyi nasıl tahmin ettiğini, metinden nasıl öğrendiğini ve nasıl yazı ve kod ürettiğini öğrenin.
date: 2026-12-29
publish_at: 2026-12-29T06:00
order: 113
category: basics
tags: LLM nedir|büyük dil modelleri|yapay zeka nasıl çalışır
tagkeys: llm|language-models|how-ai-works
flow: Metin token'lara dönüşür>Model sonraki token'ı tahmin eder>Defalarca tekrarlanır>Eğitim tahminleri biçimlendirir>Araçlar ve kontroller
glance: Temel numara=Sonraki token'ı tahmin etmek|Nereden öğrendi=Devasa miktarda metin|Ana sınır=Akıcı olmak doğru olmak değildir
anchors: LLM nedir|büyük dil modeli|LLM açıklaması|LLM nasıl çalışır|büyük dil modelleri
sources: Vaswani et al., Attention Is All You Need (arXiv)|https://arxiv.org/abs/1706.03762;;Ouyang et al., Training language models to follow instructions with human feedback (arXiv)|https://arxiv.org/abs/2203.02155;;Google for Developers: Machine Learning Crash Course|https://developers.google.com/machine-learning/crash-course;;Anthropic: prompting best practices|https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices
related: tokens, context, hallucination, prompts
level: Başlangıç
verified: 2026-12-02
value: Sonraki token örneklemesini elle tutulur hale getiren 15 satırlık çalıştırılabilir bir softmax ve sıcaklık denemesi, ayrıca LLM, arama motoru ya da sıradan kodun ne zaman doğru araç olduğunu gösteren bir karar tablosu.
format: explainer-deep
opening: question
approved: 2026-12-05 owner standing rule 2026-12-04: web articles publish when QA passes; translation reviewed by a separate AI agent (owner decision 2026-12-05 relayed by coordinating session: no native review)
---

Büyük bir dil modeli yalnızca sonraki kelimeyi tahmin ediyorsa, koca bir kompozisyonu nasıl yazabiliyor? Dürüst cevap şu: "sonraki kelimeyi tahmin etmek" kulağa geldiğinden çok daha zengin bir iştir. Bu rehber, makineyi katman katman sökerek **LLM nedir** sorusunu açıklıyor. LLM, yani büyük dil modeli, ChatGPT, Claude, Gemini ve daha pek çok asistanın arkasındaki teknolojidir. Matematik bilmeniz gerekmiyor, ama çalıştırılabilir bir denemeye kadar iniyoruz.

## Bir benzetme: kütüphane okumuş otomatik tamamlama

Telefon klavyenizin üstündeki öneri çubuğunu düşünün. "Görüşmek" yazdıktan sonra üç kelime önerir. Şimdi bunun, sizin mesajlarınızla değil, devasa bir kitap, makale, kod ve sohbet koleksiyonuyla eğitilmiş bir sürümünü hayal edin. Üstelik yalnızca cümle sürdürmek için değil, talimatlara uymak için de eğitilmiş olsun. Ona "Kedi şunun üstüne oturdu:" derseniz "paspas" ya da "zemin" kelimelerini kayırır. Bir paragraf verip devam etmesini isterseniz, tekrar tekrar sonraki parçayı seçmeyi sürdürür.

Benzetmenin sınırları var; ilerledikçe bunları işaretleyeceğiz. Telefon klavyesi son bir iki kelimeye bakar. LLM ise o ana kadar sohbette olan her şeye bakar. Kompozisyon işte bu farktan doğar.

## Bütün makine tek bir şemada

```text
metniniz
   |
   v
[ 1. Tokenizer ]    "The cat sat" -> [The][ cat][ sat]  -> sayılar
   |
   v
[ 2. Transformer ]  çok sayıda katman; dikkat mekanizması hangi
   |                önceki token'ın sonraki için önemli olduğuna karar verir
   v
[ 3. Puanlar ]      olası her sonraki token için bir puan
   |
   v
[ 4. Örnekleme ]    softmax -> olasılıklar -> birini seç (sıcaklık)
   |
   v
yeni token --> metne eklenir --> 1. adıma dön (tekrarla)
```

Her yanıt, bu döngünün defalarca çalıştırılmasıdır. Eğitim, 2. adımın içindeki sayıları belirler. Geri kalan her şey defter tutma işidir.

## İç yapı, katman katman

### Token'lar: model aslında neyi okur

Modeller kelimeleri sizin gibi okumaz. Metin **token**'lara bölünür: bazen tam bir kelime, bazen kelimenin bir parçası, bir noktalama işareti ya da bir boşluk. Her token bir sayı listesine dönüşür. Sınırlar, hız ve faturalama genellikle kelimeyle değil token'la sayılır. [Token nedir](@guide:tokens) rehberimizde örnekler var; ücretsiz [token hızlı rehberi](@res:tokens) de maliyet ve sınırları tahmin etmenize yardımcı olur.

### Dikkat mekanizması: bir zamir ismini nasıl bulur

Kilit buluş, 2017 tarihli [Attention Is All You Need](https://arxiv.org/abs/1706.03762) makalesiyle tanıtılan **transformer** mimarisidir. Dikkat (attention) mekanizması, modelin sonraki token için hangi önceki token'ların en önemli olduğunu tartmasını sağlar. İngilizce "The trophy did not fit in the suitcase because it was too big" cümlesinde dikkat, "it" sözcüğünü "suitcase" (bavul) yerine "trophy" (kupa) ile ilişkilendirmeye yardım eder. Bu tür katmanların üst üste yığılması, modelin bir yazının ipini paragraflar boyunca elinde tutmasını sağlar. Telefon klavyesi benzetmesinin açıklayamadığı kısım budur.

### Eğitim: sayılar nereden geliyor

Eğitim aşamalar halinde yapılır; ayrıntılar şirketten şirkete değişir.

| Aşama | Ne olur | Etkisi |
| --- | --- | --- |
| Ön eğitim | Çok büyük bir metin yığınını okur ve sonraki token'ı tahmin etmeyi öğrenir | Dil becerisi, geniş bilgi |
| Talimat ayarı | Soru ve iyi cevap örnekleriyle eğitilir | Metni yalnızca sürdürmek yerine isteklere uyar |
| Geri bildirim eğitimi | İnsan ya da otomatik geri bildirim cevapları sıralar; model tercih edilenlere doğru itilir | Daha yararlı, daha güvenli, daha iyi biçimlenmiş |
| Değerlendirme | Ekipler hata, önyargı ve kötüye kullanım testleri yapar | Düzeltmeler ve yeni sürümler |

[Dil modellerini insan geri bildirimiyle talimatlara uymaya eğitme](https://arxiv.org/abs/2203.02155) makalesi, geri bildirim aşamasını yapmanın etkili yollarından birini anlatır. Google'ın ücretsiz [Machine Learning Crash Course](https://developers.google.com/machine-learning/crash-course) kursu, bir sonraki adım olarak izleyebileceğiniz düzenli bir kurstur.

### Kompozisyon neden ortaya çıkıyor

Milyarlarca cümlede sonraki token'ı iyi tahmin etmek için model dilbilgisini, üslubu, yaygın gerçekleri, argümanların nasıl kurulduğunu ve kodun nasıl biçimlendiğini kapmak zorundadır. Kompozisyon, insanın yaptığı gibi bir planla tasarlanmaz. Her biri öncesindeki her şeye bağlı olan binlerce bilgili token seçiminden doğar. Bir modelin neden bir cümleye kendinden emin başlayıp kendini köşeye sıkıştırabildiğini de bu açıklar: başlangıcı yazarken sonu her zaman bilmez.

## Örneklemeyi kendi gözünüzle görün

Model, olası her sonraki token için bir puan (logit) üretir. Softmax puanları olasılıklara çevirir; sıcaklık da bir token seçilmeden önce bunları yeniden ölçekler. Aşağıdaki kod herhangi bir Python 3 ile çalışır. Puanlar örnek olsun diye uydurulmuştur, gerçek bir modelden alınmamıştır:

```python
import math, random

def softmax(logits, temperature=1.0):
    scaled = [x / temperature for x in logits]
    m = max(scaled)                      # sayısal kararlılık için en büyüğü çıkar
    exps = [math.exp(x - m) for x in scaled]
    total = sum(exps)
    return [e / total for e in exps]

tokens = ["mat", "floor", "sofa", "democracy"]
logits = [4.0, 3.0, 2.5, -2.0]          # uydurma puanlar
for t in (0.2, 1.0, 2.0):
    print(t, [f"{w}:{p:.2f}" for w, p in zip(tokens, softmax(logits, t))])
print(random.choices(tokens, weights=softmax(logits, 1.0))[0])
```

Sıcaklık 0,2 iken "mat" yaklaşık 0,99 alır; 2,0 iken yaklaşık 0,47'ye düşer ve olası olmayan kelimelerin payı artar. Düşük sıcaklık çıktıyı daha istikrarlı, yüksek sıcaklık daha çeşitli yapar. Çok düşük ayarlarda bile barındırılan modeller çoğu zaman birebir yinelenebilir değildir. Bu yüzden iki kez aynı metni gerektiren bir test kurmayın. [İstem yazma rehberimiz](@guide:prompts) bu ayarlarla nasıl deney yapılacağını gösterir. Talimat tarafını ise [Anthropic'in istem yazma önerileri](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices) ele alır.

## Benzetmenin bozulduğu yer: sınırlar ve doğru araç

**LLM ne değildir.** Arama motoru değildir: bir arama ya da belge aracına bağlı değilse, bir şeyleri arayıp bulmak yerine kalıplardan metin üretir. Bir gerçekler veritabanı değildir: istatistiksel kalıplar saklar, bu yüzden ayrıntıları karıştırabilir ya da uydurabilir. Akıcılığı da yazının bir özelliğidir, doğruluk garantisi değil.

**Neden uydurur.** Amaç akla yatkın bir devam üretmektir; güvenilir bilgi eksik olduğunda en akla yatkın metin yanlış olabilir. Bu, az bilinen gerçeklerde, yakın tarihli olaylarda, birebir alıntılarda, sayılarda ve kaynakçalarda daha olasıdır. Bkz. [yapay zeka halüsinasyonları](@guide:hallucination).

**Hafıza bağlam penceresidir.** Model yalnızca penceresinin içindeki token'ları "görür": mesajlarınız, kendi yanıtları ve varsa dosyalar ya da araç sonuçları. Bir hafıza özelliği açık değilse geçmiş sohbetlerin gizli bir anısını taşımaz. [Bağlam penceresi rehberine](@guide:context) bakın.

**Maliyet ve bilgi sınırı.** Standart transformer tasarımında dikkat mekanizmasının işi, girdi uzunluğuyla doğrusaldan hızlı büyür; uzun girdilerin daha pahalı ve yavaş olmasının nedenlerinden biri budur. Sağlayıcılar token başına faturalandırır ve güncel fiyatlarını yayımlar. Model ayrıca, bir araç sağlamadıkça, eğitim verisinin bittiği tarihten sonrasını bilmez.

| İş | En uygun | Neden |
| --- | --- | --- |
| Verilen metni taslaklamak, yeniden yazmak, özetlemek | LLM | Güçlü yanı dildir |
| Güncel bir bilgiyi aramak | Arama motoru ya da aramalı LLM | Taze, atıf yapılabilir kaynak gerekir |
| Kesin aritmetik, tarih, sayım | Kod ya da hesap makinesi | Belirlenimci ve test edilebilir |
| Kendi belgelerinizden cevap | LLM ve geri getirme (retrieval) | Okuyacağı doğru metni verir |

Pratik alışkanlıklar mekanizmadan çıkar: net olun (bkz. [daha iyi istem yazmak](@guide:prompts) ve prompt mühendisliği rehberi), gerçekler önemliyse kaynak metni verin, adları, sayıları, tarihleri ve alıntıları doğrulayın ve ilk cevabı taslak sayın. [En iyi ücretsiz yapay zeka araçları](@guide:best-free-ai-tools) listemiz asistanların nasıl ayrıştığını gösterir.

**Bu ne zaman geçerli değil?** "Sonraki token'ı tahmin eder" resmi çekirdek mekanizma için doğrudur; ancak gerçek ürünler ek eğitim aşamaları, araçlar, arama ve bazen fazladan akıl yürütme adımları ekler. Bu sistemler için "yalnızca sonraki kelimeyi tahmin ediyor" demek ürünün tamamının yaptığını küçümser, "anlıyor" demek ise abartır. Model boyutları çoğu zaman yayımlanmaz; bu yüzden alıntılanan tek bir parametre sayısına şüpheyle bakın.

## Token'larla alıştırma yapın

Bir LLM'nin nasıl çalıştığını hissetmenin en hızlı yolu, token ve bağlama uygulamada bakmaktır. Ücretsiz [token hızlı rehberimizi](@res:tokens) açın, kendi istemlerinizden birini deneyin ve uzun bir mesajın pencereyi nasıl daha çok doldurduğunu görün. Bunu bir kez gördükten sonra sonraki token tahmini soyut olmaktan çıkar.

## Önemli çıkarımlar

- LLM, metindeki sonraki token'ı tahmin etmek üzere eğitilmiş büyük bir dil modelidir.
- Önceki token'lara dikkat, bir döngü içinde tekrarlanınca tahmini kompozisyona, koda ve sohbete dönüştürür.
- Eğitim, büyük miktarda metin okumayı talimat örnekleri ve geri bildirimle birleştirir.
- Arama motoru ya da veritabanı değildir; akıcı metin yine de yanlış olabilir.
- Bağlam ve kaynak metin verin, önemli ayrıntıları doğrulayın.

## Sık sorulan sorular

### LLM basitçe nedir?

LLM, bir cümlede sırada ne geleceğini tahmin etmek için devasa miktarda metinle eğitilmiş bir bilgisayar programıdır. Bunu defalarca yaparak soru cevaplayabilir, özetleyebilir, çevirebilir ve yazabilir. Araçlara bağlı olmadıkça cevapları arayıp bulmaz.

### ChatGPT bir LLM mi?

ChatGPT, büyük dil modelleri üzerine kurulu bir sohbet ürünüdür. Model motordur; uygulama sohbet arayüzünü, güvenlik kurallarını ve bazen arama ya da dosya okuma gibi araçları ekler. Claude ve Gemini de benzer biçimde çalışır.

### LLM'ler nasıl öğrenir?

Önce çok büyük veri kümelerindeki metni tahmin ederek dil kalıplarını öğrenirler. Ardından talimatlara uymaları ve daha yararlı davranmaları için iyi cevap örnekleri ve geri bildirimle ayarlanırlar. Yöntemler şirketten şirkete değişir ve nadiren tüm ayrıntılar yayımlanır.

### LLM'ler bilgileri neden yanlış verir?

Doğrulanmış gerçekleri geri getirmek yerine akla yatkın metin üretirler. Bilgi nadir, eksik ya da belirsizse en akla yatkın devam yanlış olabilir. Modele kaynak materyal verin ve önemli her şeyi doğrulayın.

### LLM düşünür ya da anlar mı?

Bu tartışmalıdır. Akıl yürütmeye benzeyen görevleri yapabilir; ama metinden öğrenilmiş sayıları işleyerek çalışır ve şaşırtıcı biçimlerde hata yapabilir. En güvenlisi, onu yanılmaz bir zihin değil, çıktısını gözden geçirdiğiniz güçlü bir metin aracı saymaktır.
