---
id: rag
title: RAG Nedir? Şüpheci Meslektaşın Sorularına Yanıtlar
description: RAG nedir, ne zaman gereksizdir, nasıl başarısız olur ve nasıl test edilir? Şüpheci bir meslektaşın sorduğu sorular üzerinden kısa yanıtlar.
date: 2026-11-22
order: 5
resource: rag
related: context, caching, settings, choose-approach, agents
value: Ölçülebilir bir getirme testi, yapıştırma, RAG ve ince ayar için karar tablosu ve kaynaklı hata biçimleri.
verified: 2026-12-06
sources: Lewis et al., Retrieval-Augmented Generation (2020)|https://arxiv.org/abs/2005.11401;;Liu et al., Lost in the Middle|https://arxiv.org/abs/2307.03172;;Anthropic, Introducing Contextual Retrieval|https://www.anthropic.com/news/contextual-retrieval;;OWASP GenAI, LLM01 Prompt Injection|https://genai.owasp.org/llmrisk/llm01-prompt-injection/;;Sentence Transformers documentation|https://www.sbert.net/
format: qa-interview
opening: mistake
---

RAG'de en sık yapılan hata, onu çok erken kurmaktır: bir ekip, isteme rahatça sığacak üç sayfalık bir yönerge için vektör veritabanı, gömme (embedding) hattı ve bölümleme betiği kurar. Ters hata da aynı ölçüde yaygındır: her isteğe bin sayfa yapıştırıp neden yavaş, pahalı ve bulanık olduğunu merak etmek. Bu sayfa, bir RAG projesini onaylamadan önce şüpheci bir meslektaşın sormaya meyilli olduğu sorulardan oluşan bir soru-cevap. Yanıtlar bilerek kısa.

## Temeller

**S: RAG tek cümleyle nedir?**
Model cevap vermeden önce yazılımınız güvenilir bir kaynaktan ilgili metni bulur ve isteme koyar; böylece model yalnızca belleğinden değil, o materyalden yanıt verir. Adı retrieval-augmented generation, yani getirmeyle desteklenen üretim.

**S: Neden tüm belgelerimizi isteme yapıştırmıyoruz?**
Sığıyorsa tam olarak bunu yapın. Her modelin sınırlı bir [bağlam penceresi](@guide:context) vardır; büyük bir koleksiyon sığsa bile her soruyla hepsini göndermek yavaş, pahalıdır ve ilgili pasajı gömebilir. RAG her soru için yalnızca en ilgili birkaç parçayı gönderir.

**S: Hareketli parçalar neler?**
İki aşama. Önceden belgeleri toplar, temizler, parçalara (chunk) böler, gömer ve saklarsınız. Her soruda soruyu gömer, en yakın parçaları getirir, istemi kurar ve cevabı üretirsiniz.

```
soru -> göm -> dizinde ara -> en iyi parçalar
                                   |
   istem = talimat + parçalar + soru -> model -> cevap + kaynaklar
```

**S: Embedding aslında nedir?**
Bir metin parçasını anlam haritasında konumlandıran bir sayı listesi. "Parolamı nasıl sıfırlarım?" ile "Giriş bilgimi unuttum" az ortak sözcüğe rağmen birbirine yakın düşer. Arama motorunun kaçırdığı pasajları getirme adımının bulmasının nedeni budur. Birçok üretim sistemi ikisini birleştirir (hibrit arama); böylece ürün kodu gibi birebir terimler de eşleşir.

## Şüphecinin itirazları

**S: Verimizi modele öğretmenin "doğru" yolu ince ayar (fine-tuning) değil mi?**
Olgular için genellikle hayır. İnce ayar davranışı ve üslubu değiştirir; güvenilir, alıntılanabilir ve kolay güncellenen bilgi vermez.

| | RAG | İnce ayar |
| --- | --- | --- |
| En uygun | Olgular, belgeler, değişen bilgi | Üslup, biçim, özelleşmiş davranış |
| Bilgiyi güncelleme | Belgeleri değiştirin ya da ekleyin | Modeli yeniden eğitin |
| Kaynak gösterebilir mi | Evet | Doğal olarak hayır |
| Kurulum eforu | Orta | Daha yüksek |

**S: RAG halüsinasyonu durdurur mu?**
Hayır; cevabı verilen metne dayandırarak azaltır. Modeller yine de bir pasajı yanlış okuyabilir, iki pasajı hatalı birleştirebilir ya da metnin söylediğinin ötesine geçebilir. Genel tablo için [halüsinasyon rehberimize](@guide:hallucination) bakın.

**S: Kaynak gösteriyorsa cevaba güvenebilir miyim?**
Yalnızca alıntılanan pasajın iddiayı desteklediğini kontrol ederseniz. Alıntı neyin getirildiğini kanıtlar, modelin onu doğru okuduğunu değil. Alıntılardan elle örnek alın.

**S: Üretim adımı hangi talimatı kullanmalı?**
Açık sözlü bir şey:

```
Soruyu yalnızca aşağıdaki pasajları kullanarak yanıtla.
Pasajlar cevabı içermiyorsa bulamadığını söyle.
Her iddiadan sonra pasaj numarasını [2] gibi belirt.

Pasajlar:
[1] ...
[2] ...

Soru: ...
```

**S: Gizli mi kalır?**
Belgelerin ve gömmelerin nerede saklandığına ve hangi hizmetlerin işlediğine bağlı. Her sağlayıcının veri politikasını okuyun ve erişim denetimlerini koruyun. Daha geniş çerçeve için [güvenli kullanım rehberimize](@guide:safety) bakın.

## Karar noktaları

**S: RAG'i ne zaman atlamalıyım?**
Materyal isteme rahatça sığıyorsa (tekrarlayan okumaları ucuz tutmak için [istem önbellekleme](@guide:caching) ile birlikte), görev olgu aramak değil muhakeme ya da yazmaksa ya da bilgi talimatlara sığacak kadar küçük ve sabitse.

**S: Yapıştırma, RAG ve ince ayar arasında nasıl seçerim?**

| Durumunuz | Önce deneyin | Ödünleşim |
| --- | --- | --- |
| Birkaç düzine sayfanın altında, nadiren değişiyor | Hepsini yapıştırın, önbelleğe alın | Basit ama maliyet her soruyla büyür |
| Yüzlerce sayfa, haftalık değişiyor | Hibrit aramalı RAG | Bölümleme, dizinleme ve değerlendirme size ait |
| Cevaplar olgu değil kurumsal üslup istiyor | Daha iyi istemler, sonra ince ayar | İnce ayar güvenilir, alıntılanabilir olgu eklemez |

**S: RAG ajanlarla nasıl ilişkili?**
Bir [yapay zeka ajanı](@guide:agents) getirmeyi araçlarından biri olarak kullanabilir: ne zaman arayacağına, neyi arayacağına ve sonuçlar zayıfsa yeniden arayıp aramayacağına kendisi karar verir. Birçok modern sistem ikisini karıştırır.

## Nasıl başarısız olur?

**S: RAG sistemleri neden kötü cevap verir?**
Çoğunlukla beş nedenle; kontrol sırası kabaca şöyle:

- Kötü parçalar: bir parça tabloyu ikiye böler ya da başlığını kaybeder.
- Yanlış getirme: doğru pasaj var ama ilk sonuçlarda değil. Daha iyi bölümleme, hibrit arama ve yeniden sıralama yardımcı olur.
- Yanlış miktarda bağlam: gevşek ilgili on parça dikkati dağıtır; tek parça cevabı kaçırabilir.
- Model kaynakları yok sayıyor: yalnızca onlardan yanıt vermesini açıkça söyleyin.
- Eski ya da çelişen belgeler: dizindeki eski yönerge sürümleri eski cevap üretir.

**S: Erişim denetimi ne olacak?**
Üretimden sonra değil, getirmeden önce soran kişinin yetkilerine göre süzün. Aksi hâlde kullanıcı hiç görmemesi gereken metni alabilir.

## Derine inin: getirmeyi ölçülebilir kılın

**S: Getirmem iyi mi, nasıl bilirim?**
İstemi kurcalamadan önce ölçün. Aşağıdaki taslak `pip install sentence-transformers numpy` kurulu olduğunu varsayar; model adı bu sayfanın belgelerde doğrulamadığı yaygın küçük bir seçenektir, güncel seçenekler için [Sentence Transformers belgelerine](https://www.sbert.net/) bakın.

```python
from sentence_transformers import SentenceTransformer
import numpy as np

chunks = ["...parça 0 metni...", "...parça 1 metni..."]   # kendi parçalarınız
tests = [("Parolamı nasıl sıfırlarım?", 0)]               # (soru, doğru parçanın indeksi)

model = SentenceTransformer("all-MiniLM-L6-v2")
emb = model.encode(chunks, normalize_embeddings=True)   # birim vektörler, yani nokta çarpımı = kosinüs

hits = 0
for question, right in tests:
    q = model.encode([question], normalize_embeddings=True)[0]
    top3 = np.argsort(-(emb @ q))[:3]
    hits += right in top3
print(f"isabet oranı@3: {hits}/{len(tests)}")
```

Kendi yazdığınız 20 soruyla çalıştırın. Doğru parça ilk 3'te yoksa önce getirmeyi düzeltin. Yazdırdığı sayı sizindir, bir kıyaslama değildir.

**S: Uzmanların endişelendiği hata biçimleri neler?**

- **Yetim parçalar.** "Gelir yüzde 3 arttı" diyen bir parça şirketin adını söylemez. Anthropic'in [contextual retrieval](https://www.anthropic.com/news/contextual-retrieval) yazısı her parçanın başına kısa bir açıklama ekler; kendi test kümelerinde anahtar kelime aramasıyla birleştirildiğinde ilk 20'deki getirme başarısızlıklarının yüzde 5,7'den yüzde 2,9'a indiğini bildirir (sizin sonuçlarınız farklı olacaktır).
- **Konum yanlılığı.** Modeller uzun girdinin ortasındaki bilgiyi başındakinden ya da sonundakinden daha az güvenilir kullanır ([Liu ve ark.](https://arxiv.org/abs/2307.03172)). En iyi parçaları öne koyun ve sayıyı küçük tutun.
- **Zehirli belgeler.** Getirilen bir sayfa modele yönelik talimatlar içerebilir. Getirilen metni veri sayın ve [OWASP'ın prompt injection rehberini](https://genai.owasp.org/llmrisk/llm01-prompt-injection/) izleyin: asgari yetki, güvenilmez içerik etiketi, riskli eylemlerde insan onayı.

**S: Bunların hiçbiri ne zaman geçerli değil?**
Tüm derleminiz tek isteme sığıyorsa hattı atlayın. Sorular birçok belge üzerinde birden muhakeme gerektiriyorsa (örneğin "tüm sözleşmeleri özetle") düz top-k getirme zayıf kalır; ajanlı arama ya da önceden özetlemeyi düşünün. Özgün fikir [Lewis ve ark. (2020)](https://arxiv.org/abs/2005.11401) çalışmasındadır; arka plan bilgisi sayın, tarif değil.

## İlk kurulumunuz, yedi adımda

1. 30 sayfalık bir SSS gibi küçük, gerçek bir kullanım durumu seçin.
2. Doğru cevapları ve bulundukları sayfalarla 20 test sorusu yazın.
3. Başlıklara göre bölün, gömün, hafif bir dizinde saklayın.
4. İlk 3 ile 5 parçayı getirin ve yukarıdaki talimatı kullanın.
5. Her cevabı doğru, kısmen doğru ya da yanlış diye işaretleyin; getirmenin mi üretimin mi başarısız olduğunu not edin.
6. Her seferinde tek şeyi değiştirin: parça boyutu, hibrit arama, yeniden sıralama, ifade.
7. Kullanıcılara kaynakları gösterin ve kötü cevabı bildirme yolu verin.

İlk projenizi planlarken aşağıdaki ücretsiz [RAG başlangıç kontrol listesini](@res:rag) kullanın.

## Önemli çıkarımlar

- RAG önce ilgili metni getirir, sonra modelden ona dayanarak yanıt vermesini ister.
- Materyal isteme sığıyorsa atlayın.
- Değişen olgularda ince ayardan iyidir ve kaynak gösterebilir.
- Kalite çoğunlukla bölümlemeye, getirmeye ve açık sözlü talimatlara bağlıdır.
- Güvenmeden önce sabit bir soru kümesiyle test edin.

## Kaynaklar

**Son doğrulama: 2026-12-06.**

- [Lewis ve ark., Retrieval-Augmented Generation for Knowledge-Intensive NLP Tasks (2020)](https://arxiv.org/abs/2005.11401)
- [Liu ve ark., Lost in the Middle](https://arxiv.org/abs/2307.03172)
- [Anthropic, Introducing Contextual Retrieval](https://www.anthropic.com/news/contextual-retrieval)
- [OWASP GenAI, LLM01 Prompt Injection](https://genai.owasp.org/llmrisk/llm01-prompt-injection/)
- [Sentence Transformers belgeleri](https://www.sbert.net/)

## Sık sorulan sorular

### RAG neyin kısaltması?

Retrieval-augmented generation: modelin üretimi, getirilen bilgiyle zenginleştirilir.

### RAG halüsinasyonu tamamen durdurur mu?

Hayır. Cevapları verilen metne dayandırarak azaltır ama modeller yine de yanlış okuyabilir ya da aşırı genelleyebilir. Alıntılar, katı talimatlar ve değerlendirme yardımcı olur.

### Vektör veritabanına ihtiyacım var mı?

Küçük bir prototip için şart değil; basit bir dosya ya da bellek içi dizin yetebilir. Büyük ya da sık güncellenen koleksiyonlarda vektör veritabanı ya da vektör aramalı bir veritabanı pratiktir.

### Parçalar ne kadar büyük olmalı?

Evrensel bir sayı yok. Birçok proje birkaç yüz sözcükle başlar ve test sonrası ayarlar. Başlık gibi doğal sınırlara uyun ve birkaç boyutu kendi soru kümenizle deneyin.

### RAG gizli mi?

Belgelerin ve gömmelerin nerede saklandığına ve hangi hizmetlerin işlediğine bağlıdır. İlgili tüm sağlayıcıların veri politikalarını okuyun ve erişim denetimlerini koruyun.
