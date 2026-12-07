---
id: caching
title: "Prompt Caching Deneyi: Maliyet Hesabı ve Kendi Çalıştırabileceğiniz Bir Test"
description: "Prompt caching karşılığını verir mi? 8.000 token'lık bir istem için örnekli maliyet hesabı: 10 istek 82.000 yerine 19.200 birime mal olur, ama aralıklı isteklerde maliyet %24 artar."
date: 2026-11-20
updated: 2026-12-02
verified: 2026-12-02
format: experiment
tags: prompt caching | maliyet | deney | başa baş noktası | llm api | önek
value: "Varsayımları açık ve fiyatları sembolik bir maliyet hesabı, başa baş noktası, önbelleklemenin kaybettirdiği durum ve önbellek isabetlerini kendiniz doğrulamak için üç çalıştırmalık bir test."
image: /img/resources/prompt-caching-checklist.svg
image_alt: "10 istek için göreli maliyetin çubuk karşılaştırması: önbelleklemesiz 82.000 birim, beş dakika içinde önbellekle 19.200, istekler birbirinden çok uzak aralıklıysa 102.000."
---

Önbellekleme bedava para değildir. Anthropic'in belgelediği çarpanlarla, 8.000 token'lık bir öneki paylaşan on istek, önbellek ömrü içinde gelirse **82.000 yerine yaklaşık 19.200 birime** mal olur. Aynı on istek beş dakikadan fazla aralıklı gelirse maliyet **102.000** olur; bu, hiç önbellekleme kullanmamaktan yüzde 24 fazladır. Bu sayfa önce hesabı gösterir, sonra kendi istemlerinizde doğrulamanız için üç çalıştırmalık bir deney verir.

![Önbellekli ve önbelleksiz on isteğin göreli maliyeti|Önbelleksiz 82.000, pencere içinde önbellekle 19.200, istekler çok aralıklıysa 102.000](/img/resources/prompt-caching-checklist.svg)

## Soru ve hipotez

**Soru:** Uzun ve sabit bir öneki olan bir istemde, hangi istek örüntüsünde önbellekleme faturayı düşürür, hangisinde yükseltir?

**Hipotez:** Önbellekleme, aynı önek önbellek süresi dolmadan en az iki istekte yeniden kullanılırsa kazandırır; her istek yazma ek ücretini ödeyip hiç isabet almazsa kaybettirir.

Bunu sınamak için bir API çağırmadık. Aşağıdaki sayılar, belgelenmiş çarpanlardan çıkan aritmetiktir. Üçüncü bölüm, bunu kendiniz ölçmeniz için çalıştırmaları veriyor.

## Varsayımlar (hepsi açık, hepsi değiştirilebilir)

Anthropic'in [prompt caching belgelerinden](https://platform.claude.com/docs/en/build-with-claude/prompt-caching), 2026-12-02'de okuduğumuz haliyle:

- Varsayılan 5 dakikalık önbelleği yazmak, temel girdi fiyatının **1,25 katına** mal olur. 1 saatlik seçenek **2 katına** mal olur.
- Önbellekten okumak, çoğu model için temel girdi fiyatının **0,1 katına** mal olur. Bazı modellerde daha düşük bir okuma çarpanı (0,05 ya da 0,025) yazar; kendi modelinizinkine bakın.
- Varsayılan ömür 5 dakikadır; önbellekteki içerik her kullanıldığında ek ücret olmadan yenilenir.
- Belirli bir uzunluğun altındaki istemler önbelleğe alınmaz ve hata döndürülmez. Asgari uzunluk modele bağlıdır (sayfada farklı modeller için 512, 1.024, 2.048 ve 4.096 token yazıyor).

Senaryomuz (örnek niteliğinde, bir kıyaslama değil):

- Sabit önek: T = 8.000 token (yönergeler, başvuru metni, örnekler).
- İstek başına yeni kısım: 200 token (kullanıcının sorusu).
- Önbellekleme çıktı token'larını değiştirmediği için çıktı token'ları yok sayılıyor.
- Maliyeti, temel girdi fiyatından **token birimi** olarak ölçüyoruz. Para tutarını bulmak için token başına fiyatınızla çarpın. Fiyatlar bilerek sembolik bırakıldı: bunları sağlayıcınızın güncel fiyat sayfasından alın.

## Deney 1: önbelleksiz ile pencere içinde önbellekli

On istek, hepsi 5 dakika içinde.

| Durum | Hesap | Token birimi |
| --- | --- | --- |
| Önbelleksiz | 10 x (8.000 + 200) | 82.000 |
| Önbellekli, okuma 0,1 | yazma 8.000 x 1,25 + 200, sonra 9 x (8.000 x 0,1 + 200) | 10.200 + 9.000 = 19.200 |
| Önbellekli, okuma 0,05 | 10.200 + 9 x (400 + 200) | 15.600 |

Tasarruf: 19.200 / 82.000 = özgün maliyetin yüzde 23,4'ü, yani **yüzde 76,6 daha az**. 0,05 okuma oranıyla yüzde 81 daha az.

**Başa baş noktası.** N istekten sonra önbellekli önek maliyeti `T x (1.25 + 0.1 x (N - 1))`, önbelleksiz maliyet `T x N` olur. `1.25 + 0.1 (N - 1) < N` eşitsizliğini çözün: N > 1,22. Yani isabet alırsa **ikinci istek zaten karşılığını verir**.

## Deney 2: önbelleklemenin kaybettirdiği durum

İstekler 5 dakikadan fazla aralıklı gelirse her biri süresi dolmuş bir önbellek bulur ve yazma ücretini yeniden öder.

| Durum | Hesap | Token birimi |
| --- | --- | --- |
| Önbelleksiz | 10 x 8.200 | 82.000 |
| Önbellekli, her istek ıskalıyor | 10 x (8.000 x 1,25 + 200) | 102.000 |
| 1 saatlik önbellek, aralıklar 1 saatin altında | 8.000 x 2 + 200, sonra 9 x (800 + 200) | 16.200 + 9.000 = 25.200 |

Varsayılan önbellekle aralıklı trafik: önbelleksizden **yüzde 24,4 daha pahalı**. 1 saatlik seçeneğin yazma maliyeti daha yüksektir, ama aralıklar 5 ile 60 dakika arasındaysa kazandırır. Seçmeden önce gerçek aralıklarınızı günlüklerden hesaplayın.

**Günlük toplam.** Günde on isteklik beş dalga: önbelleksiz 5 x 82.000 = 410.000 birim; önbellekli 5 x 19.200 = 96.000 birim. Bu, fiyatınızla ölçeklenmiş aynı yüzde 76,6'dır.

## Deney 3: üç çağrıda kendiniz çalıştırın

Bu taslak Anthropic'in Messages API'sini kullanır. Bu kodun aynısını burada çalıştırmadık; alan adlarını belgelerle karşılaştırın. Modelinizin asgari uzunluğundan uzun bir önek kullanın.

```python
import anthropic
client = anthropic.Anthropic()
LONG_TEXT = open("reference.txt").read()   # your stable prefix

def ask(question, prefix=LONG_TEXT):
    r = client.messages.create(
        model="YOUR-MODEL", max_tokens=100,
        system=[{"type": "text", "text": prefix,
                 "cache_control": {"type": "ephemeral"}}],
        messages=[{"role": "user", "content": question}],
    )
    u = r.usage
    print(u.cache_creation_input_tokens, u.cache_read_input_tokens, u.input_tokens)

ask("Question one?")   # expect: write > 0, read = 0
ask("Question two?")   # expect: write = 0, read > 0
```

Üç sayı sırasıyla önbellek yazma, önbellek okuma ve normal girdi token'larıdır. Belgelere göre toplam girdi bu üçünün toplamıdır. Yazma ve okuma ikisi de 0 ise istem önbelleğe alınmamıştır.

Sonuç tablosunun beklenen biçimi (kendi sayılarınızla doldurun):

| Çalıştırma | Yazma | Okuma | Normal girdi |
| --- | --- | --- | --- |
| 1: ilk çağrı | yaklaşık T | 0 | yaklaşık 200 |
| 2: ikinci çağrı, aynı önek | 0 | yaklaşık T | yaklaşık 200 |
| 3: ikinci çağrı, en üste bir zaman damgası eklendi | yaklaşık T | 0 | yaklaşık 200 |

3. çalıştırma klasik hatayı gösterir: önekteki herhangi bir değişiklik, ilk farktan sonraki her şeyi yeniden hesaplatır.

## Yapı kuralları ve her birinin neden işe yaradığı

Önbellekleme bir istemin **önekini** yeniden kullanır, bu yüzden sıra önemlidir.

```text
[ stable ]   system instructions
[ stable ]   reference documents
[ stable ]   examples
[ changing ] current question   <- only this part is new
```

- **Sabit içerik önce gelsin.** Neden: önbellek baştan itibaren eşleşir. Doğrulama: okuma sayınız sabit kısmın boyutuna eşittir.
- **Değişen içerik en sona.** Neden: kullanıcının sorusu her seferinde farklıdır, bu yüzden önbelleğe alınan kısmın arkasında durmalıdır.
- **Üst kısımlara yakın yerde zaman damgası, kullanıcı adı ya da rastgele kimlik olmasın.** Neden: başlarda değişen tek bir karakter eşleşmeyi bozar. Doğrulama: iki isteğin ilk 500 karakterini karşılaştırın.
- **Araçlar, örnekler ve belgeler her zaman aynı sırada olsun.** Neden: yeniden sıralamak bir değişikliktir.
- **Sabit kısımda küçük ifade düzeltmelerinden kaçının.** Neden: her düzenleme, ek ücretli yeni bir yazmayı zorunlu kılar.

## Sık yapılan hatalar

- Tek seferlik istemler için önbelleklemeyi açmak.
- Yazma ve okuma sayılarına ayrı ayrı bakmadan yalnızca toplam girdi sayısını okumak.
- İstem asgari uzunluğun altındayken isabet olduğunu varsaymak.
- Geçerli tarihi sistem istemine koymak.
- Sağlayıcıları, yazma maliyetlerine ve ömürlerine bakmadan manşetteki indirime göre karşılaştırmak.

## Derine inin

**Diğer sağlayıcılar.** OpenAI'ın [prompt caching kılavuzu](https://developers.openai.com/api/docs/guides/prompt-caching), önbelleklemeyi desteklenen modellerde varsayılan olarak açık biçimde anlatır; önbellekteki girdiye modele bağlı bir indirim uygulanır. Google'ın [Gemini önbellekleme belgeleri](https://aistudio.google.com/docs/caching) örtük önbelleklemeyi ve kendinizin yönettiği açık önbelleklemeyi anlatır. Başa baş mantığı aynıdır; sayılar farklıdır.

**Gecikme.** Önbellekleme, uzun öneklerde ilk token'a kadar geçen süreyi de azaltabilir. Varsaymayın, ölçün.

**Paralel dalgalar.** Aynı anda çok sayıda özdeş istek gönderirseniz, diğerleri başlarken ilki önbelleği hâlâ yazıyor olabilir. Bunu test etmedik; buna güvenmeden önce üç çağrılık testle ölçün.

**Bu ne zaman geçerli değil?** Kısa istemler, tek seferlik görevler ve üst kısmı değişen istemler hiçbir şey kazanmaz. Ayrıca önbellekleme faturayı ve hızı değiştirir, yanıtları değil.

## Sık sorulan sorular

### Önbellekleme modelin yanıtlarını değiştirir mi?

Hayır. Tekrarlanan girdinin nasıl işlendiğini ve faturalandığını değiştirir.

### İşe yaradığını nasıl anlarım?

Kullanım alanlarını okuyun: ikinci ve sonraki isteklerde sıfırdan büyük bir önbellek okuması olmalı. Okumalar sıfırda kalıyorsa art arda iki istemi karşılaştırın ve ilk farka bakın.

### İsteklerim birbirinden dakikalarca aralıklıysa?

Deney 2'deki gibi, gerçek aralıklarınızla varsayılan 5 dakikalık önbelleği 1 saatlik seçenekle karşılaştırın.

### Önek çok mu kısa?

Modellerin önbelleğe alınabilir asgari bir uzunluğu vardır. Altında hiçbir şey önbelleğe alınmaz ve hata görünmez.

### Aynı sayıları başka sağlayıcılar için kullanabilir miyim?

Hayır. Çarpanlar, asgari uzunluklar ve ömürler farklıdır. Tabloyu onların güncel fiyat listesiyle yeniden hesaplayın.

## Kaynaklar

Son doğrulama: 2026-12-02.

- [Anthropic: Prompt caching](https://platform.claude.com/docs/en/build-with-claude/prompt-caching)
- [OpenAI: Prompt caching](https://developers.openai.com/api/docs/guides/prompt-caching)
- [Google Gemini API: Context caching](https://aistudio.google.com/docs/caching)
- [Anthropic: Context windows](https://platform.claude.com/docs/en/build-with-claude/context-windows)

Fiyatlar, asgari uzunluklar ve ömürler değişir; buradaki herhangi bir rakama güvenmeden önce yeniden kontrol edin.

## İlgili

- [Prompt caching açıklandı](@guide:caching)
- [Token nedir](@guide:tokens)
- [Bağlam penceresi açıklandı](@guide:context)
- Sistem istemleri açıklandı
- [Yapay zeka neden unuttu: bağlam sorun giderme](@res:context)

## Yazdırılabilir kontrol listesi {#print}

### Önbellekleme bu istem için doğru mu?

- [ ] Aynı uzun metin (yönergeler, belgeler, örnekler) çok kez gönderiliyor.
- [ ] İstekler, önbelleğin süresi dolmadan onu yeniden kullanacak kadar sık geliyor.
- [ ] İstem, sağlayıcının önbelleğe alınabilir asgari uzunluğundan uzun.

Üçü de doğruysa önbellekleme büyük olasılıkla yardımcı olur.

### Yapı

- [ ] Sabit içerik önce geliyor: yönergeler, başvuru malzemesi, örnekler.
- [ ] Değişen içerik en sonda: kullanıcının geçerli sorusu.
- [ ] Üst kısımlara yakın yerde zaman damgası, kullanıcı adı ya da rastgele kimlik yok.
- [ ] Araçlar, örnekler ve belgeler her zaman aynı sırada.
- [ ] Sabit kısımda küçük ifade düzeltmelerinden kaçınıyorum.

### Doğrulayın

- [ ] Kullanım raporunu okudum: önbellek yazma, önbellek okuma ve normal girdi token'ları.
- [ ] İkinci ve sonraki isteklerde önbellek okumaları sıfırdan büyük.
- [ ] Okumalar sıfırsa, ilk farkı bulmak için art arda iki istemi karşılaştırıyorum.

### Hatırlatmalar

- [ ] Fiyatlar, asgari uzunluklar ve ömürler için sağlayıcımın güncel belgelerine baktım.
- [ ] Önbelleklemenin yanıtları değiştirmediğini, yalnızca tekrarlanan girdinin nasıl işlendiğini ve faturalandığını değiştirdiğini hatırlıyorum.
