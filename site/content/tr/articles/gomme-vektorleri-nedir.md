---
id: embeddings
title: Embedding (Gömme Vektörü) Nedir? Çalıştırabileceğiniz Küçük Bir Benzerlik Araması
seo_title: Embedding Nedir? Çalıştırılabilir Benzerlik Araması
description: Gömme vektörleri metni sayılara çevirip anlamı karşılaştırır. Düz Python ile kosinüs benzerliği, nerede yanıldığı ve nasıl test edileceği.
order: 215
category: basics
tags: gömme vektörleri|anlamsal arama|kosinüs benzerliği
tagkeys: embeddings|semantic-search|how-ai-works
flow: Metin>Embedding modeli>Vektör>Vektörleri karşılaştırın>Sıralı sonuçlar
glance: Embedding=bir sayı listesi|Karşılaştırma=kosinüs benzerliği|Kural=tüm vektörler için aynı model
anchors: embedding nedir|gömme vektörleri anlatımı|kosinüs benzerliği örneği|yeni başlayanlar için anlamsal arama
sources: Google ML Crash Course: embedding space|https://developers.google.com/machine-learning/crash-course/embeddings/embedding-space;;OpenAI API docs: vector embeddings|https://developers.openai.com/api/docs/guides/embeddings;;Claude docs: embeddings|https://platform.claude.com/docs/en/build-with-claude/embeddings;;Sentence Transformers: semantic search|https://www.sbert.net/examples/sentence_transformer/applications/semantic-search/README.html;;Sentence Transformers: pretrained models|https://www.sbert.net/docs/sentence_transformer/pretrained_models.html
related: llm-explained, tokens, rag, rag-hands-on-tutorial
level: Başlangıç
value: Anlam tarzı vektörlerle yalnızca yazıma dayalı vektörleri karşılaştıran, sözcük örtüşmesinin neden anlam olmadığını gösteren çalıştırılabilir bir deney ve gerçek bir modeli test etme yöntemi.
format: experiment
opening: definition-contrast
date: 2027-02-03
publish_at: 2027-02-03T06:00
verified: 2026-12-05
code_test: run
approved: 2026-12-05 owner standing rule 2026-12-04: web articles publish when QA passes; translation reviewed by a separate AI agent (owner decision 2026-12-05 relayed by coordinating session: no native review)
---

**Embedding** (gömme vektörü), bir metin parçasını (veya bir resmi ya da başka bir öğeyi) temsil eden bir sayı listesidir; bir model tarafından, anlamca ilişkili öğeler birbirine yakın listeler alacak şekilde üretilir. Özet değildir, sözcüklerin kendisi de değildir. İki listeyi biraz aritmetikle karşılaştırırsınız ve puan, modelin onları ne kadar ilişkili saydığını söyler. Anlama göre aramanın motoru budur.

Asıl mesele sıradan aramayla olan karşıtlıktır. Anahtar sözcük araması "bu metinlerde ortak sözcük var mı?" diye sorar. Embedding araması "model bu metinleri birbirine yakın mı yerleştirdi?" diye sorar. "I cannot log in" (giriş yapamıyorum) ve "Reset your password" (parolanızı sıfırlayın) anlamlı hiçbir sözcüğü paylaşmaz, ama bir insan bağlantıyı hemen görür.

## Sade sözlerle bir harita

Cümleleri bir haritaya iğnelediğinizi düşünün. Parolalarla ilgili cümleler bir köşede, iadelerle ilgili cümleler başka köşede toplanır. Embedding, bir iğnenin koordinatlarıdır. Gerçek haritalarda iki koordinat vardır; embedding'lerde çok daha fazla, çoğu zaman yüzlerce veya binlerce.

[Google'ın Machine Learning Crash Course dersi](https://developers.google.com/machine-learning/crash-course/embeddings/embedding-space) embedding'i, bir gömme uzayındaki vektör olarak tanımlar; iki öğe arasındaki mesafe göreli benzerlikleri olarak okunabilir. Ayrıca tek tek boyutların "tatlılık" gibi etiketler kadar anlaşılır olmasının nadir olduğu konusunda uyarır. Yani 17. konumun "para" anlamına gelmesini beklemeyin.

Embedding modelleri [büyük dil modellerinin](@guide:llm-explained) akrabasıdır, ama çıktıları farklıdır. Sohbet modeli metin yazar. Embedding modeli sayı döndürür. İkisi de metni önce [token](@guide:tokens) olarak okur.

## İnsanlar bunları ne için kullanır

[OpenAI'ın embedding kılavuzu](https://developers.openai.com/api/docs/guides/embeddings) şu tür kullanımları sıralar:

| Kullanım | Yanıtladığı soru |
| --- | --- |
| Arama | Sorgumla en ilişkili metinler hangileri? |
| Kümeleme | Hangi mesajlar grup oluşturuyor? |
| Öneri | Bu öğeye başka ne benziyor? |
| Anomali tespiti | Hangi öğe diğerlerine benzemiyor? |
| Sınıflandırma | Bu metin hangi etikete en yakın? |

Beşi de aynı adımdır: şeyleri vektöre çevirin, sonra mesafeleri karşılaştırın.

## Kosinüs benzerliği, kısaca

Yaygın puan **kosinüs benzerliğidir**: iki okun ne ölçüde aynı yönü gösterdiği. Karşılıklı konumları çarpın, toplayın, sonra iki uzunluğa bölün. Aynı yön 1 verir. Dik açı 0 verir. Uzunluk yok sayılır; bu yüzden `[1, 2]` ve `[10, 20]` 1 puan alır.

İki konumlu işlenmiş bir örnek: `a = [3, 4]` ve `b = [4, 3]` alın. Karşılıklı çarpımlar 12 ve 12, toplam 24'tür. Her okun uzunluğu 5'tir. Yani puan 24 bölü 25, yani 0,96'dır.

OpenAI, kendi embedding'leri için kosinüs benzerliğini önerir ve bunların uzunluğu 1 olacak şekilde normalleştirildiğini, dolayısıyla düz iç çarpımın aynı değeri verdiğini belirtir. [Claude'un belgeleri](https://platform.claude.com/docs/en/build-with-claude/embeddings) Voyage AI embedding'leri için aynısını söyler ve Anthropic'in kendi embedding modelini sunmadığını belirtir.

## Deney: anlama karşı yazım

Yalnızca Python ile çalıştırabileceğiniz küçük bir arama. İki bölümü var:

- Elle belirlediğim, üç etiketli konumlu **anlam tarzı vektörler**. Hiçbir model üretmedi. İyi bir embedding modelinin neyi hedeflediğini gösterirler.
- Metinden hesaplanan **yalnızca yazıma dayalı vektörler**: üç harflik parçaların sayıları. Bunlar gerçek hesaplamalardır ve anlam hakkında hiçbir şey bilmezler.

`embed_demo.py` adıyla kaydedip `python3 embed_demo.py` çalıştırın.

```python
from math import sqrt

# Hand-made teaching vectors, NOT output of any model. Real embeddings are
# produced by a model, are much longer, and their positions have no labels.
# Positions here: [account access, payment, delivery]
DOCS = {
    "Reset your password from the sign-in page.": [0.9, 0.1, 0.0],
    "Refunds go back to the card you paid with.": [0.1, 0.9, 0.2],
    "Parcels can be tracked with your order code.": [0.0, 0.2, 0.9],
}
QUERIES = {
    "I cannot log in": [0.8, 0.0, 0.1],
    "Where is my package?": [0.1, 0.1, 0.8],
    "I want my money back": [0.0, 0.8, 0.1],
}


def cosine(a, b):
    dot = sum(x * y for x, y in zip(a, b))
    return dot / (sqrt(sum(x * x for x in a)) * sqrt(sum(y * y for y in b)))


def search(vector, index):
    return sorted(((cosine(vector, v), text) for text, v in index.items()), reverse=True)


def trigrams(text):
    """Spelling-only vector: counts of 3-character pieces."""
    t = f"  {text.lower()}  "
    counts = {}
    for i in range(len(t) - 2):
        counts[t[i:i + 3]] = counts.get(t[i:i + 3], 0) + 1
    return counts


def sparse_cosine(a, b):
    keys = sorted(set(a) | set(b))
    return cosine([a.get(k, 0) for k in keys], [b.get(k, 0) for k in keys])


print("meaning-style vectors (hand-made):")
for query, vector in QUERIES.items():
    score, best = search(vector, DOCS)[0]
    print(f"  {query!r} -> {best!r} ({score:.2f})")

print("spelling-only vectors (computed):")
for query in QUERIES:
    ranked = sorted(((sparse_cosine(trigrams(query), trigrams(d)), d) for d in DOCS), reverse=True)
    print(f"  {query!r} -> {ranked[0][1]!r} ({ranked[0][0]:.2f})")

assert round(cosine([1, 0], [0, 1]), 6) == 0
assert round(cosine([1, 2], [10, 20]), 6) == 1
assert search(QUERIES["I cannot log in"], DOCS)[0][1].startswith("Reset")
assert search(QUERIES["Where is my package?"], DOCS)[0][1].startswith("Parcels")
assert search(QUERIES["I want my money back"], DOCS)[0][1].startswith("Refunds")
```

Şunu yazdırır:

```text
meaning-style vectors (hand-made):
  'I cannot log in' -> 'Reset your password from the sign-in page.' (0.99)
  'Where is my package?' -> 'Parcels can be tracked with your order code.' (0.99)
  'I want my money back' -> 'Refunds go back to the card you paid with.' (0.99)
spelling-only vectors (computed):
  'I cannot log in' -> 'Parcels can be tracked with your order code.' (0.07)
  'Where is my package?' -> 'Reset your password from the sign-in page.' (0.09)
  'I want my money back' -> 'Refunds go back to the card you paid with.' (0.13)
```

## Sonuç ne gösteriyor

İlk blok başarılı, çünkü yanıtı sayıların içine ben yazdım. Bu, herhangi bir model hakkında kanıt değildir. Yalnızca işleyişi gösterir: ilişkili metinlerin vektörleri yakın olduğunda arama, puana göre bir sıralamadır.

Asıl ders ikinci bloktur. Yalnızca yazımla, üç sorgunun üçü de sıfıra yakın puanlarla yanlış cümleyi seçiyor. Birbirine ait çiftler çok az üç harflik parça paylaşıyor. Bu açığı kapatmak eğitilmiş bir embedding modelinin işidir: büyük miktarda metinden hangi ifadelerin birlikte geçtiğini öğrenir, böylece konumları siz etiketlemezsiniz.

Ayrıca her aramanın bir şey döndürdüğüne dikkat edin. 0,07 puanı bile bir "en iyi eşleşme" üretir. "İlgili bir şey yok" demeyen bir sistem, güvenle saçmalık gösterir. Bir alt puan eşiği belirleyin ve onu kendi test sorularınızdan seçin, çünkü puan aralıkları modeller arasında farklılaşır.

## Gerçek bir model takın

Elle yazılmış vektörleri bir model çağrısıyla değiştirin. Geri kalan her şey (`cosine` ve `search`) aynı kalır. İki genel seçeneğiniz var:

- **Barındırılan bir API.** Metin gönderir, vektör alırsınız. Özel bir şey göndermeden önce sağlayıcının veri koşullarını ve güncel ücretlerini kontrol edin.
- Sentence Transformers gibi **yerel bir kütüphane**. [Anlamsal arama sayfası](https://www.sbert.net/examples/sentence_transformer/applications/semantic-search/README.html), bir koleksiyon ile sorgunun aynı uzaya nasıl gömüleceğini açıklar. Model dosyaları bir kez indirilmelidir ve kalite değişkendir.

İngilizce dışındaki diller için çok dilli bir model arayın. [Hazır eğitilmiş modeller sayfası](https://www.sbert.net/docs/sentence_transformer/pretrained_models.html), birçok dil arasında Vietnamcayı da kapsayan bazı modelleri listeler ve bir sıralama tablosuna güvenmek yerine adayları kendi görevinizde test etmenizi önerir.

Bir kural asla esnemez: belgeleri ve sorguyu **aynı modelle** gömün. Farklı modellerin vektörleri farklı haritalarda yaşar. Model değiştirirseniz her şeyi yeniden gömün.

Bazı modeller bir metnin sorgu mu belge mi olduğunu bilmek ister. [Sentence Transformers sayfası](https://www.sbert.net/examples/sentence_transformer/applications/semantic-search/README.html) kısa sorudan uzun pasaja aramayı "asimetrik" diye adlandırır ve sorgu ile belge için ayrı yöntemler sunar. Voyage'ın `input_type` parametresi benzer bir amaca hizmet eder.

## Güvenmeden önce test edin

20 gerçek sorgu yazın ve her biri için ilk hangi metnin gelmesi gerektiğini işaretleyin. Aramayı çalıştırın; doğru metnin kaç kez ilk sırada, kaç kez ilk üçte olduğunu sayın. Hiçbir şeyle eşleşmemesi gereken birkaç sorgu ekleyin. Sonra aynı listede iki modeli karşılaştırın. Bu, her [küçük değerlendirmedeki](@guide:llm-eval) alışkanlığın aynısıdır.

Hatalı sonuçları inceleyin. Tipik nedenler çok kısa metinler, birkaç konuyu karıştıran uzun metinler, kurum içi jargon ve birebir kodlardır. `ERR-4012` gibi kodlar için yanına sıradan anahtar sözcük araması ekleyin.

## RAG ile ilişkisi

Retrieval-augmented generation (RAG), pasajları bulmak için embedding araması kullanır ve bunları bir sohbet modeline verir. Bu sayfa arama adımında duruyor. Tüm hat için [yeni başlayanlar için RAG](@guide:rag) yazısını okuyun, sonra [uygulamalı RAG eğitimini](@guide:rag-hands-on-tutorial) kurun. Getirmeye (retrieval) gerçekten ihtiyacınız olup olmadığından emin değilseniz, bunu istem yazma, RAG veya ince ayar seçenekleriyle karşılaştırın. [RAG başlangıç kontrol listesi](@res:rag) ilk projeyi planlamaya yardımcı olur.

Birçok yararlı embedding projesi sohbet modeli gerektirmez: destek taleplerini gruplamak, neredeyse yinelenen soruları saptamak veya ilgili makaleler önermek. Bunların her biri inceleyebileceğiniz bir liste çıkarır.

## Derine inin

**Bir kez normalleştirin.** Her vektörü saklarken uzunluğuna bölün. Sonrasında kosinüs benzerliği yalnızca bir iç çarpımdır ve daha ucuzdur.

**Boyutlar bellek tutar.** Basit bir hesap: 100.000 vektör çarpı 1.024 sayı çarpı 4 bayt, herhangi bir dizin olmadan yaklaşık 410 megabayttır. Daha kısa vektörler yer kazandırır; ne kadar doğruluk kaybettiğinizi ölçün. OpenAI vektörlerini kendiniz kısaltırsanız, kılavuzu yeniden normalleştirmenizi söyler.

**Büyük ölçekte arama.** Sorguyu her vektörle karşılaştırmak basit ve kesindir. Sentence Transformers sayfası bu yaklaşımı yaklaşık bir milyon girdiye kadar olan koleksiyonlar için önerir; ötesinde, biraz doğruluk karşılığında hız veren yaklaşık en yakın komşu dizinlerine bakın.

**Benzer, doğru demek değildir.** "Dükkan pazar günü açık" ile "Dükkan pazar günü kapalı" aynı şey hakkındadır ve yakın puan alabilir. Benzerlik, uzlaşma veya doğruluk kontrolü değildir.

**Saklanan vektörler veridir.** Onlara, geldikleri metinle aynı özeni ve erişim kurallarını uygulayın.

## Bu sayfanın sınırları

Elle belirlenen vektörler yalnızca geometriyi gösterir. Burada gerçek bir embedding modeli çalıştırmadım; bu yüzden bu sayfa herhangi bir modelin cümlelerinizi nasıl puanlayacağı konusunda bir iddiada bulunmuyor. Birine güvenmeden önce kendi test listenizi çalıştırın.

## Temel çıkarımlar

- Embedding, ilişkili öğeler yakın duracak şekilde yerleştirilmiş bir sayı listesidir.
- Kosinüs benzerliği uzunluğu değil yönü karşılaştırır.
- Belgeler ve sorgular için tek model kullanın.
- Her arama bir en üst sonuç döndürür; bu yüzden bir eşik belirleyip test edin.
- Benzer, doğru anlamına gelmez.

## Sık sorulan sorular

### Embedding ile token aynı şey mi?

Hayır. Token, modelin okuduğu bir metin parçasıdır. Embedding, bir öğeyi tanımlayan vektördür; bu öğe tüm bir cümle veya belge olabilir.

### Vektör veritabanına ihtiyacım var mı?

Küçük bir koleksiyon için hayır. Öğrenmek ve test etmek için bellekteki bir liste ve yukarıdaki `search` işlevi yeterlidir.

### Embedding'den metni geri elde edebilir miyim?

Embedding çözülmek üzere tasarlanmamıştır, ama onu anonim saymayın. Kaynak metin gibi koruyun.

### En iyi eşleşmem neden yanlış?

Çoğu zaman metin parçası birkaç konuyu kapsar, model dilinizde zayıftır veya sorgu tam bir kod kullanır. Hatalı sonuçlara bakın ve terimlerin birebir eşleşmesi gereken yerde anahtar sözcük araması ekleyin.

Sıradaki adım: [RAG bu aramayı nasıl kullanır](@guide:rag).
