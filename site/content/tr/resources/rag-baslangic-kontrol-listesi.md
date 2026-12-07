---
id: rag
title: Kendi Belgelerinizle Küçük Bir RAG Kurun ve Test Edin
description: Yaklaşık 25 satır Python ile küçük bir RAG kurun, 17 soruluk bir test setini çalıştırın ve getirme adımının nerede başarısız olduğunu görün: 12 birebir sorunun 11'i isabet etti, 5 yeniden ifadenin hiçbiri etmedi.
date: 2026-11-22
updated: 2026-12-02
verified: 2026-12-02
format: mini-project
tags: rag | getirme | test seti | parçalara bölme | embedding'ler | değerlendirme
value: Çalışan 25 satırlık bir getirici, gerçek sonuçlarımızla 17 soruluk bir test seti ve getirme hatalarını üretim hatalarından ayırmanın bir yolu.
image: /img/resources/rag-starter-checklist.svg
image_alt: Belgelerden parçalara, dizine ve en iyi sonuçlara giden akış; birebir sorularda 12'de 11, yeniden ifade edilen sorularda 5'te 0 test puanıyla.
---

Üç kısa belge üzerinde küçük bir RAG kurduk ve ona 17 soru sorduk. Belgelerin kendi sözcüklerini kullanan 12 soruda doğru parça 11 kez ilk sıraya geldi. Aynı şeyi başka sözcüklerle söyleyen 5 soruda ise **0 kez** ilk sıraya geldi. RAG'ın gerçek dersi bu fark: işlem hattını kurmak kolaydır, işe yarayıp yaramadığını söyleyen şey test setidir.

![Küçük RAG işlem hattı ve test sonuçlarımız|Belgeler, parçalar, dizin, en iyi sonuçlar ve 17 soruluk skor](/img/resources/rag-starter-checklist.svg)

Bu bir mini projedir. Getiriciyi kuracak, bir test seti yazacak, sonuçları okuyacak ve neyi değiştireceğinize karar vereceksiniz. Önce kavramı öğrenmek istiyorsanız [yeni başlayanlar için RAG](@guide:rag) yazısını okuyun. El kitabıyla birlikte tam bir eğitim istiyorsanız [adım adım RAG eğitimine](@guide:rag-hands-on-tutorial) bakın.

## Neden küçük bir sürümle başlamalı

RAG şu demektir: model yanıt vermeden önce kodunuz en ilgili metni bulur ve istemin içine koyar. Hataların çoğu modelde değil, bu arama adımında olur. Küçük bir sürüm, aramanın nasıl başarısız olduğunu kendi gözlerinizle okuyabileceğiniz kadar küçük bir veride izlemenizi sağlar.

**Belge setimiz:** Bu kaynak ailesinin üç özgün kontrol listesi (RAG, bağlam penceresi, prompt caching), bu yeniden yazımdan önceki hâlleriyle. `##` başlıklarında bölüp 8 sözcükten kısa bölümleri attıktan sonra **16 parça** ve yaklaşık 450 içerik sözcüğü kaldı. Küçük, ama konular arasında gerçek örtüşme olan gerçek bir metin (üçü de "istem", "soru" ve "yanıt" sözcüklerini geçiriyor) ve aramayı zorlaştıran da bu.

## Adım 1: Önce RAG'a gerçekten ihtiyacınız olup olmadığına karar verin

- **Materyal, her isteme yapıştırılamayacak kadar büyük.** Neden: yapıştırmak daha basittir ve çoğu zaman daha iyidir. Doğrulama: token sayın (İngilizcede yaklaşık 75 sözcük 100 token eder, [OpenAI'ın yardım makalesine](https://help.openai.com/en/articles/4936856-what-are-tokens-and-how-to-count-them) göre). Her şey, yanıta yer bırakacak şekilde modelinizin penceresine sığıyorsa yapıştırın ve orada durun. Bkz. istem verme, RAG ve ince ayar karşılaştırması.
- **Küçük ve gerçek tek bir kullanım örneği.** Neden: "tüm belgelerimizle sohbet" test edilemez. Doğrulama: bu örnek için 20 soru yazabiliyorsunuz.
- **Hangi belgeleri kimin görebileceği.** Neden: siz eklemedikçe getirme adımı izinleri yok sayar. Doğrulama: farklı yetkilere sahip iki kullanıcı seçin ve kısıtlı bir dosyadan gelen parçanın diğer kullanıcının istemine hiç ulaşmadığını kontrol edin.

## Adım 2: Hazırlayın ve bölün

Önce temizleyin: menüleri, tekrarları ve eski sürümleri kaldırın. Ardından başlıklara ve paragraflara göre bölün; bölümler uzunsa küçük bir örtüşme bırakın. Her parça dosya adını ve başlığını korusun ki bir yanıt ona atıf yapabilsin. Betiğimiz bunu birkaç satırda yapıyor.

```python
import re, math, glob, os, sys
from collections import Counter

STOP = set("the a an of to and or in is it for on do i my are be with that this at as by from".split())
tok = lambda s: [w for w in re.findall(r"[a-z0-9]+", s.lower()) if w not in STOP]

chunks = []
for f in sorted(glob.glob(sys.argv[1] + "/*.md")):
    body = open(f).read().split("---", 2)[2]          # skip front matter
    for sec in re.split(r"\n(?=## )", body):
        sec = sec.strip()
        if len(sec.split()) >= 8:
            chunks.append((os.path.basename(f), sec.splitlines()[0].lstrip("# "), tok(sec)))

N = len(chunks)
df = Counter(w for _, _, d in chunks for w in set(d))

def score(q, d):
    c = Counter(d)
    s = sum((1 + math.log(c[w])) * math.log(1 + N / df[w]) for w in set(q) if w in c)
    return s / math.sqrt(len(d) + 1)

def retrieve(question, k=3):
    q = tok(question)
    ranked = sorted(chunks, key=lambda ch: -score(q, ch[2]))
    return [(f, h) for f, h, _ in ranked[:k]]
```

Bunu 2026-12-02'de Python 3 ile çalıştırdık. Parçaları, ortak sözcüklere göre ve sözcüklerin nadirliğiyle ağırlıklandırarak puanlar (TF-IDF tarzı bir puan). **Hiç embedding kullanmaz**, yani bir anahtar sözcük getiricisidir. Bu bilinçli bir tercih: bir embedding modelinin geçmesi gereken taban çizgisi budur.

## Adım 3: Embedding üretin ve saklayın (gerçek sürüm)

Üretim ortamındaki bir RAG'da `score` yerine şunu koyarsınız: her parçayı bir embedding modeliyle bir kez gömün, vektörleri bir dizinde saklayın, her soruyu **aynı modelle** gömün ve en yakın parçaları alın. İki farklı modeli karıştırmak anlamsız mesafeler verir. Doğrulama: model adını dizinin yanında saklayın ve farklı bir modelle sorgulamayı reddedin.

## Adım 4: Pasajlara dayanarak yanıtlayın

İlk 3 ila 5 parçayı modele katı talimatlarla gönderin. Ürün kodları gibi kesin terimler önemliyse karma arama kullanın (anahtar sözcükler artı vektörler). İstem:

```text
Answer the question using only the passages below.
If the passages do not contain the answer, say you could not find it.
After each claim, cite the passage number like [2].
```

Doğrulama: yanıtı belgelerinizde olmayan bir soru sorun. Doğru yanıt "Bulamadım" olmalı. Model yine de yanıt veriyorsa başka bir şeye dokunmadan önce istemi sıkılaştırın.

## Adım 5: Test seti ve sonuçlarımız

Yanıtı ve kaynağı bilinen 20 soru yazın. Biz 17 yazdık: belgelerin sözcüklerini kullanan 12 soru ve 5 yeniden ifade. Her biri için doğru parçanın sırasını kaydettik.

| Soru seti | Soru sayısı | Doğru parça 1. sırada | Doğru parça ilk 3'te |
| --- | --- | --- | --- |
| Birebir (belge sözcüklerini kullanır) | 12 | 11 | 12 |
| Yeniden ifade (aynı anlam, başka sözcükler) | 5 | 0 | 1 |

Yeniden ifadelerden dördü ve düştükleri yerler:

| Soru | Doğru parça | Aldığımız sıra (16 içinde) |
| --- | --- | --- |
| Token bütçemden hangi şeyler düşüyor? | Pencereyi dolduran şeyler | 6 |
| Değişiklikten sonra faturam düşmedi, şimdi ne yapmalı? | Doğrulama (önbellekleme) | 12 |
| Botun bir şeyleri uydurmasını nasıl engellerim? | Üretim adımı için istem | 16 |
| Bunu müşterilere sunmak güvenli mi? | Yayına alma | 15 |

16 içinde 16. sıra: doğru parça sona kaldı. Bunlar **getirme sorunlarıdır**: doğru pasaj modele hiç ulaşmadı, dolayısıyla hiçbir istem değişikliği bunları düzeltemez. Her hatayı getirme (yanlış parçalar) ya da üretim (doğru parçalar, kötü yanıt) olarak işaretleyin. Çözüm hangisi olduğuna bağlıdır.

**Uyarı:** 12 birebir soruyu parçaları okuduktan sonra yazdık, bu yüzden o skor iyimser. Gerçek kullanıcılar yeniden ifadelere daha çok benzer konuşur.

## Adım 6: Her seferinde yalnızca bir şeyi değiştirin

Sıradaki denemeler, bu sırayla ve her biri aynı 17 soruyla yeniden çalıştırılarak:

1. Anahtar sözcük puanını embedding'lerle değiştirin. Yeniden ifadeler iyileşmeli.
2. Karma arama ekleyin, böylece kesin terimler yine eşleşir.
3. Parça boyutlarını deneyin. Çok küçük olan bağlamı kaybeder, çok büyük olan eşleşmeyi sulandırır.
4. İlk 10 sonucun üzerine, en iyi 3'ü seçecek bir yeniden sıralayıcı ekleyin.
5. İstemi ancak bundan sonra düzenleyin.

Bir değişiklik bir seti iyileştirip diğerini kötüleştiriyorsa eski ayarı koruyun. İki şeyi aynı anda değiştirirseniz hangisinin işe yaradığını bilemezsiniz.

## Yayına almadan önce

Kaynakları kullanıcılara gösterin, kötü bir yanıtı bildirmeleri için bir yol sunun, eski belge sürümlerini kaldırın ya da etiketleyin ve işin içindeki her sağlayıcının gizlilik politikasını kontrol edin. Aşağıdaki yazdırılabilir listede tam küme var.

## Sık yapılan hatalar

- Belgelerden kopyalanan sorularla test edip skora güvenmek.
- Parçalara bölmeyi ve istemi aynı çalıştırmada değiştirmek.
- Eski belge sürümlerini dizinde bırakmak.
- Kaynakları gizlemek: atıf olmadan kimse bir yanıtı kontrol edemez.
- "Bulunamadı" testini atlamak, böylece botun yanıt uydurmaya başlaması.

## Derine inin

**Metrikler:** Yukarıdaki sayılar k'da isabet oranıdır (doğru parça ilk k içinde mi). Soru başına birden çok ilgili parça varsa k'da geri çağırmayı ve sırayı gözeten bir puanı ekleyin. Bunları, insan ya da rubrik değerlendirmesi gerektiren yanıt kalitesinden ayrı tutun.

**Bağlamsal getirme:** Anthropic'in [contextual retrieval yazısı](https://www.anthropic.com/news/contextual-retrieval), bağlam kaybından doğan ıskaları azaltmak için embedding'den önce parçaya özgü kısa bir bağlam eklemeyi anlatır. Kendi setinizde deneyin; kazançların sizin verinize de aktarılacağını varsaymayın.

**Güvenlik:** Getirilen metin güvenilmeyen girdidir. Bir belge modele yönelik talimatlar içerebilir ve kısıtlı dosyalardan gelen parçalar isteme ulaşmadan önce süzülmelidir.

**Bu ne zaman geçerli değil?** Verileriniz pencereye sığıyorsa, veritabanından kesin yanıtlar gerekiyorsa (SQL kullanın) ya da yeni bilgi yerine yeni bir beceri gerekiyorsa RAG büyük olasılıkla yanlış araçtır.

## Sık sorulan sorular

### Kaç test sorusuna ihtiyacım var?

20 ile başlayın: bir örüntüyü görmeye yetecek kadar, elle notlandırılabilecek kadar az. Daha sonra her gerçek kullanıcı hatasını sete ekleyin.

### Anahtar sözcük getiricisi "gerçek" RAG sayılır mı?

Getirme adımı anahtar sözcük, vektör ya da karma olabilir. Bizim anahtar sözcük sürümümüz geçilmesi gereken bir taban çizgisidir, bir öneri değil.

### Yanıt belgelerde olduğu hâlde getirme neden başarısız oldu?

Soru ile pasaj anlamı paylaşıyor ama sözcükleri paylaşmıyor. Embedding'ler, karma arama ve daha iyi parça başlıkları genellikle yardımcı olur. Tahmin etmek yerine ölçün.

### Vektör veritabanına ihtiyacım var mı?

Birkaç yüz parça için bir dosya ve bellekte bir dizin yeterlidir. Boyut ya da hız sizi zorlayınca bir vektör veritabanına geçin.

### RAG halüsinasyonları tamamen durdurabilir mi?

Hayır. Modele kaynak vererek halüsinasyonları azaltır, ama model pasajları yine yanlış okuyabilir. Atıflar okurun kontrol etmesini sağlar. Bkz. [yapay zeka halüsinasyonları açıklandı](@guide:hallucination).

## Kaynaklar

Son doğrulama: 2026-12-02.

- [Lewis et al., Retrieval-Augmented Generation for Knowledge-Intensive NLP Tasks](https://arxiv.org/abs/2005.11401)
- [Anthropic: Introducing Contextual Retrieval](https://www.anthropic.com/news/contextual-retrieval)
- [OpenAI API docs: vector embeddings](https://developers.openai.com/api/docs/guides/embeddings)
- [OpenAI: What are tokens and how to count them](https://help.openai.com/en/articles/4936856-what-are-tokens-and-how-to-count-them)

Test sayılarımız, yukarıdaki betiği 2026-12-02'de kendi çalıştırmamızdan geliyor. Yalnızca o küçük belge seti için geçerlidir.

## İlgili yazılar

- [Yeni başlayanlar için RAG: kuşkucunun sorularına yanıtlar](@guide:rag)
- [Adım adım RAG eğitimi](@guide:rag-hands-on-tutorial)
- İstem verme, RAG ve ince ayar karşılaştırması
- [Bağlam penceresi açıklandı](@guide:context)
- [Bağlam penceresi sorun giderme](@res:context)

## Yazdırılabilir kontrol listesi {#print}

### Karar verin

- [ ] Materyal, her isteme yapıştırılamayacak kadar büyük.
- [ ] Küçük, gerçek bir kullanım örneği seçtim (örneğin bir SSS ya da bir kılavuz).
- [ ] Hangi belgeleri kimin görebileceğini biliyorum (erişim kuralları).

### Bilgiyi hazırlayın

- [ ] Belgeler toplandı ve temizlendi (menüler, tekrarlar kaldırıldı).
- [ ] Başlıklara ve paragraflara göre, küçük bir örtüşmeyle parçalara bölündü.
- [ ] Her parça, atıf yapılabilsin diye başlığını ve kaynağını koruyor.
- [ ] Embedding'ler, hem parçalar hem sorular için kullanılan tek bir embedding modeliyle oluşturuldu.
- [ ] Parçalar ve embedding'ler bir dizinde saklandı (vektör deposu ya da vektör aramalı veritabanı).

### Yanıtlayın

- [ ] Soru aynı modelle gömüldü.
- [ ] İlk 3 ila 5 parça getirildi (kesin terimler için karma aramayı deneyin).
- [ ] İstem şunu söylüyor: yalnızca pasajlara dayanarak yanıtla, [n] biçiminde atıf yap, bulamazsan söyle.

### Test edin

- [ ] Yanıtları ve kaynak sayfaları bilinen 20 test sorusu.
- [ ] Her sonuç doğru, kısmen doğru ya da yanlış olarak işaretlendi.
- [ ] Her hata için not aldım: getirme sorunu mu, üretim sorunu mu.
- [ ] Her seferinde yalnızca bir şeyi değiştiriyorum: parça boyutu, karma arama, yeniden sıralama, istem.

### Yayına alın

- [ ] Kaynaklar kullanıcılara görünür.
- [ ] Kötü bir yanıtı bildirmek için bir yol var.
- [ ] Eski belge sürümleri kaldırıldı ya da etiketlendi.
- [ ] İşin içindeki tüm sağlayıcıların gizlilik politikaları kontrol edildi.
