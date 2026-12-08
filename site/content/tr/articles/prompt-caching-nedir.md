---
id: caching
title: Prompt Caching Mini Projesi: 45 Dakikada Önbellek İsabeti
description: Prompt önbelleğini çevrimdışı simüle edin, öneki bozan şeyi bulun, başa baş noktanızı hesaplayın, isabetleri gerçek API'nin usage alanlarıyla doğrulayın.
date: 2026-11-20
order: 3
resource: caching
related: tokens, context, claude-code
value: Çevrimdışı bir önek önbelleği faturalama simülatörü (5 dakikalık ve 1 saatlik ömür, dört trafik örüntüsü), okuma çarpanlarına göre başa baş tablosu ve bir önek karşılaştırma aracı; hepsini biz çalıştırdık.
verified: 2026-12-04
updated: 2026-12-08
code_test: run
sources: Anthropic, Prompt caching|https://platform.claude.com/docs/en/build-with-claude/prompt-caching;;OpenAI, Prompt caching|https://developers.openai.com/api/docs/guides/prompt-caching;;Google Gemini API, Context caching|https://aistudio.google.com/docs/caching;;Anthropic, Context windows|https://platform.claude.com/docs/en/build-with-claude/context-windows
format: mini-project
opening: quote-from-docs
---

Anthropic'in belgeleri, kendi cümlelerimizle özetlersek, API'nin isteminizin saklanmış bir önekinden yeniden işlemeden devam edebildiğini ve kullanım raporunun ne kadarının yazıldığını, ne kadarının okunduğunu gösterdiğini söylüyor. Bunu okuyup onaylamak kolay. Asıl zor soru, *sizin* trafiğinizin bundan gerçekten yararlanıp yararlanmayacağıdır; çünkü aynı özellik faturayı hem düşürebilir hem artırabilir.

Bu yüzden mini proje çevrimdışı başlıyor. Yaklaşık 45 dakikada bir önbelleği simüle edecek, başa baş noktanızı hesaplayacak, isabeti neyin bozduğunu bulan küçük bir araç yazacak ve ancak ondan sonra (isteğe bağlı) gerçek bir API'de doğrulamak için birkaç kuruş harcayacaksınız. 1'den 3'e kadar olan adımlar yalnızca Python 3 gerektirir. Yalnızca sohbet uygulamaları kullanıyorsanız önbelleği kendiniz yönetemezsiniz; yine de düzen kuralı uzun istemlerinizi yapılandırmanıza yardım eder.

## Zihinsel model tek paragrafta

Bir model girdisini her istekte yeniden işler. Binlerce [token](@guide:tokens)'lık uzun bir talimat bloğu günde bin soruda birebir aynıysa, bu iş bin kez tekrarlanır. Prompt caching, işlenmiş **öneki** sınırlı bir süre saklar. Birebir aynı içerikle başlayan sonraki istek onu daha düşük bir oranla geri okur. Kaydı yazmak sıradan girdiden pahalı olabilir; bu yüzden kimsenin okumadığı bir önbellek zarardır. Cevap aynı şekilde üretilir; yalnızca işleme ve faturalama değişir.

## Adım 1: başa baş noktası, sunucuda tek satır koddan önce

Önek fiyatını temel girdi oranında 1 kabul edin. Anthropic'in yayımladığı çarpanlar (2026-12-04'te kontrol edildi) 5 dakikalık yazma için 1,25, 1 saatlik yazma için 2 ve okuma için 0,1'dir; bazı yeni modellerde okuma oranları daha düşüktür (0,05 ve 0,025). İlk isteğin ardından her isteğin isabet aldığını varsayarak önbelleğin kaç istekten sonra daha ucuz olduğunu sayın.

```python
def cached_cost(n, write, read):
    return write + read * (n - 1)

print("write  read    cheaper from request #   cost of 10 requests (no cache = 10)")
for write in (1.25, 2.0):
    for read in (0.1, 0.05, 0.025):
        first = next(n for n in range(1, 100) if cached_cost(n, write, read) < n)
        print(f"{write:<6} {read:<7} {first:<24} {cached_cost(10, write, read):.3f}")
```

```text
write  read    cheaper from request #   cost of 10 requests (no cache = 10)
1.25   0.1     2                        2.150
1.25   0.05    2                        1.700
1.25   0.025   2                        1.475
2.0    0.1     3                        2.900
2.0    0.05    3                        2.450
2.0    0.025   3                        2.225
```

5 dakikalık yazmada ikinci istek bedeli zaten çıkarır. 1 saatlik yazmada üçüncü istek gerekir. Bu yalnızca önbelleğe alınan öneği kapsar; değişen kısmı ya da çıktıyı kapsamaz.

## Adım 2: trafiğinizi simüle edin

Başa baş noktası isabet olduğunu varsayar. Gerçek isabetler istekler arasındaki aralıklara bağlıdır. Bu **simülasyon**, Anthropic belgelerindeki kuralları izler: ömür kayıt her kullanıldığında yenilenir ve isteğin başlangıcından itibaren ölçülür. Varsayımlar: tek bir sabit önek, başlangıçtan itibaren dakika olarak verilen istekler, her istek listedeki saatte tam olarak başlar ve başka nedenlerle kayıt silinmez.

```python
def bill(arrivals, ttl, write, read=0.1):
    expires, cost, hits = -1, 0.0, 0
    for t in arrivals:
        if t <= expires:
            cost += read
            hits += 1
        else:
            cost += write
        expires = t + ttl           # refreshed on write and on read
    return hits, round(cost, 2)

traffic = {
    "burst: 20 requests, 1 min apart": [i * 1 for i in range(20)],
    "steady: every 4 min":             [i * 4 for i in range(20)],
    "slow: every 8 min":               [i * 8 for i in range(20)],
    "rare: every 90 min":              [i * 90 for i in range(20)],
}
print(f"{'traffic':<33}{'no cache':>9}{'5 min':>14}{'1 hour':>14}")
for name, a in traffic.items():
    h5, c5 = bill(a, 5, 1.25)
    h60, c60 = bill(a, 60, 2.0)
    print(f"{name:<33}{len(a):>9}{c5:>8} ({h5:>2}h){c60:>8} ({h60:>2}h)")
```

```text
traffic                           no cache         5 min        1 hour
burst: 20 requests, 1 min apart         20    3.15 (19h)     3.9 (19h)
steady: every 4 min                     20    3.15 (19h)     3.9 (19h)
slow: every 8 min                       20    25.0 ( 0h)     3.9 (19h)
rare: every 90 min                      20    25.0 ( 0h)    40.0 ( 0h)
```

Bu tablo kararın tamamıdır. Yoğun trafikte iki ömür de işe yarar ve daha ucuz yazma kazanır. 8 dakikada bir istekte 5 dakikalık önbellek 20 kez yazılır ve **önbelleksiz kullanımdan daha pahalıya** gelir; 1 saatlik önbellek ise çok daha ucuzdur. 90 dakikada bir istekte ikisi de kaybeder. Listeleri kendi günlüklerinizdeki zaman damgalarıyla değiştirin.

## Adım 3: önekteki bozulmayı bulun

Eşleşme en baştan başlar ve Anthropic öneki şu sırayla kurar: önce tools, sonra system, sonra messages. Başta tek bir fark, ondan sonraki her şeyi bozar. Bu yardımcı iki isteği karşılaştırır ve nerede ayrıldıklarını gösterir.

```python
import json

def first_difference(a, b):
    x, y = (json.dumps(r, ensure_ascii=False) for r in (a, b))
    i = next((i for i, (p, q) in enumerate(zip(x, y)) if p != q), min(len(x), len(y)))
    return i, len(x), x[max(0, i - 20): i + 20]

policy = "Refunds are reviewed by the support team. " * 40
good_a = {"system": policy, "question": "Where is my order?"}
good_b = {"system": policy, "question": "Can I get a refund?"}
bad_a = {"system": "Time 09:00:01. " + policy, "question": "Where is my order?"}
bad_b = {"system": "Time 09:00:07. " + policy, "question": "Where is my order?"}

for label, a, b in (("stable first", good_a, good_b), ("timestamp first", bad_a, bad_b)):
    i, total, around = first_difference(a, b)
    print(f"{label:<16} shared {i:>5} of {total} characters; differs at: {around!r}")
```

```text
stable first     shared  1708 of 1728 characters; differs at: 'am. ", "question": "Where is my order?"}'
timestamp first  shared    24 of 1743 characters; differs at: 'stem": "Time 09:00:01. Refunds are revie'
```

Karakterler yalnızca bir vekildir; sağlayıcılar karakterleri değil, token'ları ya da içerik bloklarını eşleştirir. Önemli olan sonucun biçimidir. Gerçek projelerde şu sırayı koruyun:

```
[ stable ]   tool definitions
[ stable ]   system instructions, reference documents, examples
[ changing ] timestamps, user data, the current question
```

## Adım 4 (isteğe bağlı): gerçek bir API'de doğrulayın

Bu bölümü **çalıştırmadık** (kendi API anahtarınızı gerektirir). Anthropic belgelerindeki istek biçimini izler. `anthropic` paketini kurun, ortamda `ANTHROPIC_API_KEY` değişkenini ayarlayın, yer tutucunun yerine güncel bir model adı yazın ve beş dakika içinde iki kez çalıştırın.

```py
import anthropic

client = anthropic.Anthropic()
STABLE = "You are a support assistant. " + "Refunds are reviewed by the support team. " * 600
resp = client.messages.create(
    model="MODEL_ID_HERE",
    max_tokens=100,
    system=[{"type": "text", "text": STABLE, "cache_control": {"type": "ephemeral"}}],
    messages=[{"role": "user", "content": "Summarize the policy."}],
)
u = resp.usage
print(u.cache_creation_input_tokens, u.cache_read_input_tokens, u.input_tokens)
```

İlk çalıştırmada büyük bir ilk sayı, sonrakinde büyük bir ikinci sayı bekleyin. Belgelere göre `input_tokens` yalnızca son kesme noktasından sonra gelen kısmı sayar; dolayısıyla gerçek girdi toplamı üç değerin toplamıdır.

Okumalar sıfırda kalıyorsa:

1. Önek modelin asgari değerinin üzerinde mi? Anthropic modele göre 512 ile 4.096 token arasında değerler listeler; daha kısa istemler önbelleksiz ve hatasız işlenir.
2. 3. adımdaki karşılaştırmayı iki gerçek istek üzerinde çalıştırın.
3. Araç adları, açıklamaları ya da parametreleri değişti mi? Bu, önbelleğin tamamını geçersiz kılar.
4. Çağrılar arasında ömürden uzun bir süre geçti mi?
5. İstekleri paralel mi gönderdiniz? Bir kayıt ancak ilk yanıt başladıktan sonra kullanılabilir olur.
6. `cache_control`, aynı kalan son blokta mı duruyor, yoksa değişen bir blokta mı?

## Derine inin

**Şaşırtan sınırlar.** Anthropic'te en fazla 4 kesme noktası koyabilirsiniz ve arama her birinden en çok 20 blok geriye gider; bu yüzden yazmalar arasında bundan fazla büyüyen bir sohbet isabeti kaçırabilir. Önbellekler kuruluşlar arasında paylaşılmaz.

**Diğer sağlayıcılar (2026-12-04'te kontrol edildi).** OpenAI'nin [rehberi](https://developers.openai.com/api/docs/guides/prompt-caching), GPT-5.6 ve sonrası için 1.024 token asgari değeri, varsayılan 30 dakikalık ömür için 1,25 kat yazma oranını, modele göre 0,1 kat ya da 0,05 kat okumayı ve kullanımda `cached_tokens` alanını anlatır. Google'ın [Gemini belgeleri](https://aistudio.google.com/docs/caching) yazma ek ücreti olmayan örtük önbelleklemeyi, Gemini 3 ve 4 modellerinde 4.096 token asgari değeri anlatır ve saklamanın en iyi çaba esasına dayandığını, tasarruf garantisi olmadığını belirtir.

**Nereye oturur.** Önbellekleme tek bir kaldıraçtır. Daha kısa istemler, tüm belgeler yerine [getirme](@guide:rag) ve özetlenmiş geçmiş, gönderdiğinizi azaltır. Önbelleğe alınmış token'lar yine de [bağlam penceresini](@guide:context) doldurur. Sık görülen düzen, önbelleğe alınmış bir [sistem istemi](@guide:system-prompts) ve ardından değişen içeriktir. [Claude Code](@guide:claude-code) gibi kodlama araçları da sabit bir başlangıca dayanır.

**Gizlilik.** Önbelleğe alınan içerik yine sizin verinizdir. Saklama koşullarını okuyun ve paylaşılan önekin içine kullanıcıya özel sırları asla koymayın.

**Bu ne zaman geçerli değil?** Asgari değerin altındaki istemler, tek seferlik istekler ve birbirinden çok uzak trafik. Gecikmeyi ölçmedik; bu yüzden gecikme konusunda kendi başımıza bir iddiada bulunmuyoruz.

İstemlerinizi yayına almadan önce denetlemek için ücretsiz [prompt caching kontrol listesini](@res:caching) kullanın.

## Kaynaklar

**Son doğrulama: 2026-12-04.**

- [Anthropic: Prompt caching](https://platform.claude.com/docs/en/build-with-claude/prompt-caching)
- [OpenAI: Prompt caching](https://developers.openai.com/api/docs/guides/prompt-caching)
- [Google Gemini API: Context caching](https://aistudio.google.com/docs/caching)
- [Anthropic: Context windows](https://platform.claude.com/docs/en/build-with-claude/context-windows)

## Sık sorulan sorular

### Prompt caching aldığım cevapları değiştirir mi?

Girdinin nasıl işlendiğini ve faturalandığını değiştirir, modele sorulan şeyi değil.

### Önbelleğe alınmış bir istem ne kadar kalır?

Sağlayıcıya ve modele göre değişir: Anthropic'te 5 dakika ya da 1 saat, başka yerlerde farklı varsayılanlar. Güncel belgelere bakın.

### Önbellek, modelin beni hatırlaması mıdır?

Hayır. Önbellek, birebir aynı içerik için geçici bir iyileştirmedir; sizin hakkınızda bir bellek değildir.

### Önbellekleme faturamı büyütebilir mi?

Evet; yazmaların ek maliyetli olduğu ve kayıtların kimse okumadan süresinin dolduğu durumlarda, yukarıdaki 8 dakikalık satırın gösterdiği gibi.
