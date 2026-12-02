# RAG Nedir? Yapay Zekaya Kendi Belgelerinizi Verin

> RAG nedir, nasıl çalışır, ince ayara karşı ne zaman tercih edilir? Retrieval-augmented generation'ı sade anlatım ve ilk sürüm rehberiyle öğrenin.

Yapay zeka asistanları çok şey bilir; ama **sizin** belgelerinizi bilmez: şirket el kitabınızı, ürün kılavuzlarınızı, notlarınızı. Üstelik eğitim tarihlerinin bittiği bir noktada öğrenmeyi bırakmışlardır. **Retrieval-augmented generation**, neredeyse her zaman **RAG** diye kısaltılır ve Türkçede "getirmeyle zenginleştirilmiş üretim" diye karşılanabilir; bu boşluğu kapatmanın en yaygın yoludur. Bu rehber, [Lewis ve ark. (2020)](https://arxiv.org/abs/2005.11401) çalışmasına dayanan **RAG nedir** sorusunu yanıtlıyor: nasıl çalıştığını, parçalarını, nerede yanlış gidebileceğini ve küçük bir ilk sürümü nasıl kuracağınızı anlatıyor.

## Fikir tek cümlede

RAG şu demektir: **model cevap vermeden önce güvenilir bir kaynaktan ilgili bilgiyi bul ve isteme koy**; böylece model yalnızca belleğine güvenmek yerine bu materyali kullanarak cevaplasın.

Açık kitap sınavına benzer. Cevabı yazan yine öğrencidir (model); ama önce ders kitabına bakabilir ve hangi sayfaları kullandığını siz görebilirsiniz.

## Neden her şeyi isteme yapıştırmıyoruz?

Materyaliniz kısaysa yapıştırabilirsiniz ve yapıştırmalısınız. 3 sayfalık bir politika için yapıştırmak, bir şey kurmaktan daha basittir. Sorun materyal büyüdüğünde ortaya çıkar. Her modelin sınırlı bir [bağlam penceresi](https://aistepguide.com/tr/guides/baglam-penceresi-nedir/) vardır; büyük bir koleksiyon sığsa bile her soruyla birlikte hepsini göndermek yavaş ve pahalıdır, ayrıca ilgili kısmı gömebilir. RAG bunu her soru için yalnızca **en ilgili birkaç parçayı** göndererek çözer.

## RAG nasıl çalışır: işlem hattı

Tipik bir RAG sistemi iki aşamadan oluşur.

### Aşama 1: Bilgiyi hazırlama (önceden yapılır)

1. **Toplayın**: belgelerinizi bir araya getirin; PDF'ler, web sayfaları, wiki sayfaları, destek talepleri, notlar.
2. **Temizleyin**: menüleri, tekrarları ve bariz gürültüyü kaldırın.
3. **Parçalara bölün (chunking)**: her belgeyi, örneğin birkaç yüz sözcüklük pasajlara ayırın; fikirler ortadan bölünmesin diye genellikle küçük bir örtüşme bırakılır. Başlıklar ve paragraflar gibi doğal sınırlardan bölmek, genellikle sabit uzunlukta kesmekten daha iyi sonuç verir.
4. **Embedding oluşturun**: bir embedding modeli her parçayı, anlamını yakalayan bir sayı listesine dönüştürür. Benzer konulardaki parçalar benzer sayılara sahip olur.
5. **Saklayın**: embedding'leri ve özgün metni bir **vektör veritabanında** ya da arama dizininde tutun. Birçok genel amaçlı veritabanı artık vektör aramayı da destekliyor.

### Aşama 2: Bir soruyu cevaplama (her sorulduğunda)

1. **Soruyu**, parçalarda kullanılan aynı embedding modeliyle sayılara **dönüştürün**.
2. Embedding'leri soruya en yakın olan parçaları **getirin**. Buna benzerlik araması denir.
3. **İstemi oluşturun**: talimatlar, getirilen parçalar ve soru.
4. **Cevabı üretin**; ideal olarak hangi parçaların kullanıldığına atıf yaparak.

```
soru -> embedding -> dizinde ara -> en iyi parçalar
                                    |
   istem = talimatlar + parçalar + soru -> model -> cevap + kaynaklar
```

## Embedding'ler sade sözcüklerle

Embedding, metni devasa görünmez bir haritaya yerleştirmenin bir yoludur; anlamca benzer metinler birbirine yakın durur. "Parolamı nasıl sıfırlarım?" ile "Giriş bilgilerimi unuttum" cümleleri, ortak sözcükleri az olsa da birbirine yakındır. RAG'ın ifadeler farklı olsa bile ilgili pasajları bulabilmesinin nedeni budur; yalnızca anahtar sözcük araması çoğu zaman bunu kaçırır.

Birçok üretim sistemi ikisini birleştirir: ürün kodları gibi kesin terimler için anahtar sözcük araması, anlam için embedding araması. Buna sıklıkla **hibrit arama** denir.

## RAG ve ince ayar (fine-tuning)

İnsanlar sık sık "modeli kendi verimizle eğitmeli miyiz?" diye sorar. İnce ayar ve RAG farklı sorunları çözer.

| | RAG | İnce ayar |
| --- | --- | --- |
| En uygun olduğu alan | Olgular, belgeler, sık değişen bilgiler | Üslup, biçim, özelleşmiş davranış |
| Bilgiyi güncelleme | Belgeleri değiştirin ya da ekleyin | Modeli yeniden eğitin |
| Kaynak gösterebilir mi | Evet | Doğal olarak hayır |
| Kurulum çabası | Orta | Daha yüksek |
| Eskimiş cevap riski | Dizin yenilenirse düşük | Daha yüksek |

"Belgelerimizden soruları cevapla" için ilk tercih genellikle RAG'dır.

## RAG nerede yanlış gider?

RAG otomatik doğruluk değildir. Hataların çoğu birkaç nedenden gelir:

- **Kötü parçalar.** Bir parça tabloyu ortadan kesiyorsa ya da başlığını kaybediyorsa model kafa karıştırıcı metin görür.
- **Yanlış getirme.** Doğru pasaj vardır ama en iyi sonuçlar arasında değildir. Çözümler arasında daha iyi parçalama, hibrit arama ve sonuçları başka bir modelle yeniden sıralamak (re-ranking) bulunur.
- **Çok fazla ya da çok az bağlam.** Gevşek ilişkili on parça getirmek modelin dikkatini dağıtabilir. Tek parça getirmek ise cevabı kaçırabilir.
- **Model kaynakları yok sayar.** Açıkça söyleyin: yalnızca verilen pasajlardan cevapla ve cevap orada yoksa "bilmiyorum" de.
- **Eski veya çelişkili belgeler.** Dizindeki eski bir politika sürümü eski cevaplara yol açar. Dizini güncel tutun ve sürümleri etiketleyin.
- **Hassas verilerin ifşası.** Her kullanıcının soruları aynı dizinde arama yapıyorsa, erişim kurallarının gözetildiğinden emin olun; böylece insanlar yalnızca görmeye yetkili olduklarını getirebilir.

## Üretim adımı için basit bir talimat

```
Soruyu yalnızca aşağıdaki pasajları kullanarak cevapla.
Pasajlar cevabı içermiyorsa bulamadığını söyle.
Her iddiadan sonra pasaj numarasını [2] gibi belirt.

Pasajlar:
[1] ...
[2] ...

Soru: ...
```

Bu tek istem birçok halüsinasyonu önler ve cevapları denetlemeyi kolaylaştırır. Halüsinasyonlar hakkında daha fazlasını [yapay zeka halüsinasyonları rehberimizde](https://aistepguide.com/tr/guides/yapay-zeka-halusinasyon-nedir/) okuyabilirsiniz.

## İlk RAG'ınızı adım adım nasıl kurarsınız?

1. **Küçük, gerçek bir kullanım örneği seçin**: örneğin 30 sayfalık bir SSS ya da bir klasör dolusu ürün kılavuzu.
2. **Doğru cevapları ve bulundukları sayfaları içeren 20 test sorusu yazın.** Bu sizin değerlendirme setinizdir.
3. **Basit bir kurulumla başlayın**: başlıklara göre bölün, barındırılan bir embedding modeliyle embedding oluşturun, hafif bir vektör deposunda ya da prototip için yerel bir dosyada saklayın.
4. **En iyi 3 ila 5 parçayı getirin** ve yukarıdaki talimatı kullanın.
5. **20 sorunuzu çalıştırın** ve her cevabı doğru, kısmen doğru ya da yanlış olarak işaretleyin. Hatanın getirmeden mi üretimden mi kaynaklandığını not edin.
6. **Her seferinde tek bir şeyi iyileştirin**: parça boyutu, hibrit arama, yeniden sıralama, istem ifadesi.
7. **Kullanıcılara kaynakları gösterin** ve kötü cevapları bildirmeleri için bir yol ekleyin.

Bunun büyük kısmını otomatikleştiren çerçeveler ve yönetilen hizmetler vardır; ayrıca birçok yapay zeka ürünü yerleşik "dosyalarınla sohbet et" özellikleri içerir. Bunlar, kod yazmadan önce kavramı öğrenmenin iyi bir yoludur.

## RAG'a ne zaman ihtiyacınız yoktur?

- Materyaliniz rahatça isteme sığıyorsa; tekrarlanan okumaları ucuz tutmak için belki [prompt caching](https://aistepguide.com/tr/guides/prompt-caching-nedir/) ile birlikte.
- Görev olgu aramak değil, akıl yürütme ya da yazma gerektiriyorsa.
- Bilgi, talimatlara eklenecek kadar küçük ve sabitse.

## RAG ve ajanlar

Bir [yapay zeka ajanı](https://aistepguide.com/tr/guides/yapay-zeka-ajanlari/) getirmeyi araçlarından biri olarak kullanabilir: ne zaman arayacağına, neyi arayacağına ve ilk sonuçlar zayıfsa yeniden arayıp aramayacağına kendisi karar verir. Birçok modern sistem her iki fikrin karışımıdır.

## Derinlemesine: getirmeyi ölçülebilir yapın

Bu yazı kavram rehberidir; bu bölüm karar vermek ve doğrulamak içindir.

**Karar çerçevesi**

| Durumunuz | Önce şunu deneyin | Takas |
| --- | --- | --- |
| Birkaç düzine sayfanın altında, nadiren değişiyor | Hepsini yapıştırın, önbelleğe alın ([prompt caching](https://aistepguide.com/tr/guides/prompt-caching-nedir/)) | Basit, ama maliyet her soruyla büyür |
| Yüzlerce sayfa, haftalık değişiyor | Hibrit aramalı RAG | Parçalama, dizinleme ve değerlendirme sizin sorumluluğunuzda |
| Cevaplar olgu değil, kurum üslubu gerektiriyor | Önce daha iyi istemler, sonra ince ayar | İnce ayar güvenilir, atıf yapılabilir olgular eklemez |

**Asgari bir getirme testi (yaklaşık 15 satır).** `pip install sentence-transformers numpy` kurulu olduğunu varsayar; model adı yaygın küçük seçeneklerden biridir, güncel seçenekler için [Sentence Transformers dokümantasyonuna](https://www.sbert.net/) bakın.

```python
from sentence_transformers import SentenceTransformer
import numpy as np

chunks = ["...parça 0 metni...", "...parça 1 metni..."]   # kendi parçalarınız
tests = [("Parolamı nasıl sıfırlarım?", 0)]                # (soru, doğru parçanın indeksi)

model = SentenceTransformer("all-MiniLM-L6-v2")
emb = model.encode(chunks, normalize_embeddings=True)   # birim vektörler: nokta çarpımı = kosinüs

hits = 0
for question, right in tests:
    q = model.encode([question], normalize_embeddings=True)[0]
    top3 = np.argsort(-(emb @ q))[:3]
    hits += right in top3
print(f"isabet oranı@3: {hits}/{len(tests)}")
```

20 sorunuzla çalıştırın. Doğru parça ilk 3'te yoksa isteme dokunmadan önce getirmeyi düzeltin. Yazdırdığı sayı sizin sayınızdır, bir kıyaslama sonucu değildir. Not: all-MiniLM-L6-v2 ağırlıklı olarak İngilizce üzerine eğitilmiş küçük bir modeldir; Türkçe belgelerde çok dilli bir embedding modeli seçip aynı testi onunla da çalıştırın.

**Bilinmesi gereken hata biçimleri**

- **Yetim parçalar.** "Gelir yüzde 3 arttı" diyen bir parça şirketin adını içermez. Anthropic'in [contextual retrieval](https://www.anthropic.com/news/contextual-retrieval) yazısı her parçanın başına kısa bir açıklama ekler; kendi test setlerinde anahtar sözcük aramasıyla birleştirildiğinde ilk 20'de getirme hatalarının yüzde 5,7'den yüzde 2,9'a indiğini bildiriyor (sizin sonuçlarınız farklı olacaktır).
- **Konum yanlılığı.** Modeller uzun girdilerin ortasındaki bilgiyi başa ya da sona göre daha az güvenilir kullanır ([Liu ve ark.](https://arxiv.org/abs/2307.03172)). En iyi parçaları öne koyun ve sayıyı küçük tutun.
- **Zehirlenmiş belgeler.** Getirilen bir sayfa modele yönelik talimatlar içerebilir. Getirilen metni veri sayın ve [OWASP'ın prompt injection rehberini](https://genai.owasp.org/llmrisk/llm01-prompt-injection/) izleyin: en az ayrıcalık, güvenilmeyen içeriği etiketleme, riskli eylemler için insan onayı.
- **Erişim sızıntıları.** Yetkiye göre süzmeyi üretimden sonra değil, getirmeden önce yapın.

**Bu öneriler ne zaman geçerli değil?** Bütün derleminiz tek bir isteme sığıyorsa işlem hattını atlayın. Sorularınız birçok belge üzerinde birlikte akıl yürütmeyi gerektiriyorsa (örneğin "tüm sözleşmeleri özetle"), düz top-k getirme zayıf kalır; ajan tabanlı arama ya da önceden özetleme düşünün. Özgün fikir [Lewis ve ark. (2020)](https://arxiv.org/abs/2005.11401) çalışmasındadır; onu tarif değil, arka plan olarak okuyun.

## Önemli çıkarımlar

- RAG önce ilgili metni getirir, sonra modelden bu metne dayanarak cevap vermesini ister.
- İşlem hattı: parçala, embedding oluştur, sakla, getir, atıflarla üret.
- Değişen olgular için ince ayardan iyidir ve kaynak gösterebilir.
- Kalite çoğunlukla parçalamaya, getirmeye ve net talimatlara bağlıdır.
- Güvenmeden önce sabit bir soru setiyle test edin.

İlk projenizi planlarken aşağıdaki ücretsiz [RAG başlangıç kontrol listesini](https://aistepguide.com/tr/resources/rag-baslangic-kontrol-listesi/) kullanın.

**Kaynaklar (kontrol: 2026-12-02)**

- [Lewis ve ark., Retrieval-Augmented Generation for Knowledge-Intensive NLP Tasks (2020)](https://arxiv.org/abs/2005.11401)
- [Liu ve ark., Lost in the Middle](https://arxiv.org/abs/2307.03172)
- [Anthropic, Introducing Contextual Retrieval](https://www.anthropic.com/news/contextual-retrieval)
- [OWASP GenAI, LLM01 Prompt Injection](https://genai.owasp.org/llmrisk/llm01-prompt-injection/)
- [Sentence Transformers dokümantasyonu](https://www.sbert.net/)

## Sık sorulan sorular

### RAG ne anlama gelir?

Retrieval-augmented generation: modelin üretimi, getirilen bilgiyle zenginleştirilir.

### RAG halüsinasyonları tamamen önler mi?

Hayır. Cevapları verilen metne dayandırarak azaltır; ama modeller yine de yanlış okuyabilir ya da aşırı genelleme yapabilir. Atıflar, katı talimatlar ve değerlendirme yardımcı olur.

### Vektör veritabanına ihtiyacım var mı?

Küçük bir prototip için şart değil. Basit bir dosya ya da bellek içi bir dizin yeterli olabilir. Büyük veya sık güncellenen koleksiyonlar için vektör veritabanı ya da vektör aramalı bir veritabanı pratiktir.

### Parçalar ne kadar büyük olmalı?

Evrensel bir sayı yoktur. Birçok proje birkaç yüz sözcükle başlar ve testten sonra ayarlar. Başlıklar gibi doğal sınırlara saygı gösterin ve birkaç boyutu soru setinizde deneyin.

### RAG gizli midir?

Belgelerinizin ve embedding'lerinizin nerede saklandığına ve hangi hizmetlerin onları işlediğine bağlıdır. İlgili tüm sağlayıcıların veri politikalarını okuyun ve erişim kontrollerini yerinde tutun.

---
AI Step Guide · https://aistepguide.com/tr/guides/rag-nedir/
