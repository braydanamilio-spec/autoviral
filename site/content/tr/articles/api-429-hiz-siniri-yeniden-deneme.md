---
id: rate-limit-429
title: API 429 hız sınırı: Python'da backoff ile yeniden deneme
description: Retry-After değerini bekleyin, yoksa rastgele jitter'lı backoff uygulayın, kota hatalarında durun. LLM API'leri için test edilmiş stdlib fonksiyonu.
order: 209
category: agents-tools
tags: rate limit|HTTP 429|yeniden deneme
tagkeys: rate-limit|http-429|retry
flow: Durumu ve gövdeyi okuyun>Yeniden denenebilir mi?>Retry-After kullanın>Yoksa jitter'lı backoff>Bir bütçede durun
glance: İlk tercih=Retry-After'a uyun|Yedek=jitter'lı üstel backoff|Asla yeniden denemeyin=harcama veya kota hataları
anchors: 429 hız sınırı|429 Too Many Requests API|exponential backoff Python|LLM API yeniden deneme backoff
sources: Claude: rate limits|https://platform.claude.com/docs/en/api/rate-limits;;Claude: errors and retries|https://platform.claude.com/docs/en/api/errors;;OpenAI: rate limits|https://developers.openai.com/api/docs/guides/rate-limits;;Gemini API: rate limits|https://aistudio.google.com/docs/rate-limits;;RFC 6585: status 429|https://www.rfc-editor.org/rfc/rfc6585#section-4;;RFC 9110: Retry-After|https://www.rfc-editor.org/rfc/rfc9110.html;;Python: urllib.error|https://docs.python.org/3/library/urllib.error.html
related: function-calling, caching, llm-tokens-per-second, agent-skills, tokens, agent-cost
level: Orta düzey
value: Retry-After ayrıştırma, jitter, zaman bütçesi ve harcama sınırı tespiti içeren test edilmiş bir yeniden deneme fonksiyonu ve 429 türlerini ayıran bir tablo.
format: decision-tree
opening: question
date: 2027-01-27
publish_at: 2027-01-27T06:00
verified: 2026-12-05
code_test: run
approved: 2026-12-05 owner standing rule 2026-12-04: web articles publish when QA passes; translation reviewed by a separate AI agent (owner decision 2026-12-05 relayed by coordinating session: no native review)
---

Bir API'den `429 Too Many Requests` mi aldınız? **Bekleyin, sonra sınırlı sayıda yeniden deneyin.** Yanıtta `Retry-After` başlığı varsa en az o kadar bekleyin. Yoksa her başarısızlıktan sonra temel gecikmeyi ikiye katlayın, rastgelelik ekleyin ve bir üst sınır koyun. Ama önce hata gövdesini okuyun: bazı 429'lar harcama veya kota sınırı anlamına gelir ve ne kadar yeniden denerseniz deneyin düzelmez.

## Durum kodu aslında ne diyor?

[RFC 6585](https://www.rfc-editor.org/rfc/rfc6585#section-4), 429'u kullanıcının belirli bir sürede çok fazla istek göndermesi olarak tanımlar. Yanıt `Retry-After` içerebilir. Standart, sunucunun istekleri nasıl saydığını veya sizi nasıl tanımladığını söylemez; dolayısıyla her API'nin kendi kuralları vardır.

Dil modeli API'lerinde "çok fazla" çoğu zaman istek sayısıyla ilgili değildir. [Claude API](https://platform.claude.com/docs/en/api/rate-limits) dakika başına istek, girdi token'ı ve çıktı token'ı ölçer. [OpenAI](https://developers.openai.com/api/docs/guides/rate-limits), diğerlerinin yanında dakika ve gün başına istek ve token sınırlarını listeler. [Gemini](https://aistudio.google.com/docs/rate-limits) genellikle dakika başına istek, dakika başına girdi token'ı ve gün başına istek ölçer ve bunlar API anahtarı başına değil proje başına uygulanır. Hangi sınıra önce ulaşırsanız o sizi durdurur.

Yani on çok uzun istek sınırlanırken yüz kısa istek geçebilir. [Token nedir](@guide:tokens) rehberi birimi açıklar; [yapay zeka token sayacı](/tr/apps/ai-token-counter/) istem boyutunu tahmin etmenize yardımcı olur.

## Yeniden denemeden önce karar verin

Listeyi sırayla okuyun ve ilk uyan maddede durun.

1. **Gövde bir harcama, kota veya faturalama sınırından mı söz ediyor?** Durun ve bir insana haber verin.
2. **Yanıtta `Retry-After` var mı?** En az o kadar bekleyin.
3. **Hata geçici mi (429, 500, 502, 503, 504 veya Claude'un 529'u)?** Jitter'lı backoff uygulayın.
4. **400, 401 veya 403 gibi başka bir şey mi?** İsteği veya anahtarı düzeltin. Yeniden denemek aynı hatayı tekrarlar.
5. **Deneme hakkı veya süre bitti mi?** Temiz biçimde vazgeçin ve işi sonrası için saklayın.

| Gördüğünüz | Anlamı | Eylem |
| --- | --- | --- |
| `Retry-After` ile 429 | Geçici hız sınırı | Bekleyin, sonra yeniden deneyin |
| Claude `enforced_spend_limit_reached` | Aylık kademe harcama tavanı | Durun; `retry-after` gönderilmez |
| OpenAI `insufficient_quota` veya `billing_hard_limit_reached` | Kota veya faturalama | Bir insanın işlem yapması gerekir |
| Claude `ramp_limit_exceeded` | Kullanım çok keskin yükseldi | Bekleyin, sonra kademeli artırın |
| OpenAI `slow_down` | İstek hızı çok çabuk yükseldi | Trafiği azaltın, yavaşça artırın |
| Claude 529 `overloaded_error` | Hizmet aşırı yüklü | Backoff uygulayın; sizin kotanız değil |

Bu adlar resmi sayfalardan 2026-12-05 tarihinde okunduğu haliyle alınmıştır. Claude'un harcama tavanı ile olağan hız sınırının aynı `rate_limit_error` hata türünü paylaştığını unutmayın; Messages API'de bunları `error.details.error_code` ayırır.

## Çalıştırabileceğiniz bir yeniden deneme fonksiyonu

Yalnızca standart kütüphane. Test taklitleri gerçek `urllib.error.HTTPError` nesneleri fırlatır ve zaman taklit edilir; bu yüzden çevrimdışı ve anında çalışır.

```python
import io
import json
import random
import time
import urllib.error
from datetime import timezone
from email.message import Message
from email.utils import parsedate_to_datetime

RETRY_STATUS = {429, 500, 502, 503, 504, 529}
HARD_CODES = {"enforced_spend_limit_reached", "insufficient_quota", "billing_hard_limit_reached"}

def retry_after(headers, now):
    value = (headers.get("Retry-After") or "").strip()
    if value.isascii() and value.isdigit():
        return float(value)
    try:
        when = parsedate_to_datetime(value)
    except (TypeError, ValueError):
        return None
    if when.tzinfo is None:
        when = when.replace(tzinfo=timezone.utc)
    return max(0.0, when.timestamp() - now)

def error_codes(error):
    try:
        info = json.loads(error.read())["error"]
        return {info.get("code"), info.get("type"), (info.get("details") or {}).get("error_code")}
    except (ValueError, KeyError, TypeError, AttributeError):
        return set()

def call_with_retry(send, max_attempts=5, budget=60.0, base=1.0, cap=20.0,
                    sleep=time.sleep, clock=time.time, rand=random.uniform):
    start = clock()
    for attempt in range(1, max_attempts + 1):
        try:
            return send()
        except urllib.error.HTTPError as error:
            hint = error.headers.get("x-should-retry")
            retryable = hint == "true" or (hint != "false" and error.code in RETRY_STATUS)
            if not retryable or error_codes(error) & HARD_CODES or attempt == max_attempts:
                raise
            wait = rand(0, min(cap, base * 2 ** (attempt - 1)))
            server = retry_after(error.headers, clock())
            if server is not None:
                wait = server + rand(0, 1)
            if clock() - start + wait > budget:
                raise
            print(f"attempt {attempt}: HTTP {error.code}, waiting {wait:.1f}s")
            sleep(wait)

# Offline test doubles: no network, no real waiting.
def failure(status, headers=None, body=None):
    head = Message()
    for key, value in (headers or {}).items():
        head[key] = value
    data = io.BytesIO(json.dumps(body or {}).encode())
    return urllib.error.HTTPError("https://api.example.test", status, "error", head, data)

def server(*outcomes):
    queue = list(outcomes)
    def send():
        item = queue.pop(0)
        if isinstance(item, Exception):
            raise item
        return item
    return send

now = [0.0]
def run(send, **options):
    now[0] = 0.0
    def sleep(seconds):
        now[0] += seconds
    return call_with_retry(send, sleep=sleep, clock=lambda: now[0],
                           rand=lambda low, high: high, **options)

print(run(server(failure(429, {"Retry-After": "7"}), failure(529), "ok")))

spent = failure(429, body={"error": {"type": "rate_limit_error",
                "details": {"error_code": "enforced_spend_limit_reached"}}})
for name, send, options in [
    ("spend limit", server(spent, "ok"), {}),
    ("bad request", server(failure(400), "ok"), {}),
    ("server says no", server(failure(500, {"x-should-retry": "false"}), "ok"), {}),
    ("wait too long", server(failure(429, {"Retry-After": "3600"}), "ok"), {}),
    ("attempts used up", server(*[failure(429)] * 3), {"max_attempts": 3}),
]:
    try:
        run(send, **options)
    except urllib.error.HTTPError as error:
        print(f"{name}: gave up with HTTP {error.code}")
    else:
        raise AssertionError(name)

assert retry_after({"Retry-After": "Thu, 01 Jan 1970 00:00:30 GMT"}, 10) == 20
assert retry_after({"Retry-After": "soon"}, 0) is None
```

`retry429.py` olarak kaydedin ve `python3 retry429.py` komutunu çalıştırın. 2026-12-05 tarihli çalıştırmamız şunu yazdırdı:

```text
attempt 1: HTTP 429, waiting 8.0s
attempt 2: HTTP 529, waiting 2.0s
ok
spend limit: gave up with HTTP 429
bad request: gave up with HTTP 400
server says no: gave up with HTTP 500
wait too long: gave up with HTTP 429
attempt 1: HTTP 429, waiting 1.0s
attempt 2: HTTP 429, waiting 2.0s
attempts used up: gave up with HTTP 429
```

Testte rastgele fonksiyon her zaman üst sınırı döndürür; bu nedenle sayılar tekrarlanır. Gerçek kullanımda her bekleme farklıdır.

Canlı bir API'yi çağırmak için `send`'i, `timeout` ile tek bir `urllib.request.urlopen` çağrısı yapan ve ayrıştırılmış gövdeyi döndüren bir fonksiyon yapın. Python, `code` ve `headers` içeren [`HTTPError`](https://docs.python.org/3/library/urllib.error.html) fırlatır; fonksiyonun okuduğu da budur. Ağ hataları ve zaman aşımları bu örneğin yakalamadığı başka istisnalar fırlatır; onları tekrarlamanın güvenli olup olmadığına kendiniz karar verin.

## Her satır neden orada?

- **`Retry-After` iki biçimde gelir.** [RFC 9110](https://www.rfc-editor.org/rfc/rfc9110.html) saniye sayısına veya bir HTTP tarihine izin verir. Ayrıştırıcı ikisini de ele alır ve anlamsız değerleri yok sayar.
- **Sunucu ipucu formülünüzden önce gelir.** Örnek, belirtilen süre artı küçük bir jitter kadar bekler, asla daha az değil.
- **Jitter istemcileri dağıtır.** Birçok işçi birlikte başarısız olup hepsi tam iki saniye uyursa yine birlikte çakışır.
- **Bir değil iki sınır.** Azami deneme sayısı ve toplam zaman bütçesi. Sunucu bir saat isterse bir web isteği bir saat asılı kalmamalıdır.
- **Son hata yeniden fırlatılır.** Çağıranlar muğlak bir "başarısız" yerine gerçek durumu görebilir. Gövdesi o ana kadar okunmuş olur; günlüğe yazmak istiyorsanız `error_codes` içinde saklayın.

## Döngü eklemeden önce SDK'nızı kontrol edin

Birçok SDK zaten yeniden dener. Anthropic, SDK'sının bağlantı hataları, zaman aşımları, 408, 409, 429 ve 500 veya üzeri için varsayılan olarak iki kez yeniden denediğini ve `retry-after` ile `x-should-retry` başlıklarına uyduğunu belgeler. Bunu kendi beş denemelik döngünüze sararsanız tek bir mantıksal istek on beşe dönüşebilir. OpenAI'ın rehberi aynı şeyi genel hatlarıyla söyler: SDK yeniden denemelerini kapatın veya sınırlarınızda hesaba katın.

Yeniden denemeler katmanlar arasında da birikir. Bir SDK'yı yeniden deneyen bir işçiyi yeniden deneyen bir iş kuyruğu, üçünü çarpar. Yeniden denemelerin sahibi olacak tek bir katman seçin.

## Sınıra çarpmayı bırakın

Backoff bir toparlanma yöntemidir, kapasite planlaması değil.

- **İstekleri zamana yayın.** Claude'un sayfası, dakikalık bir sınırın daha kısa aralıklarla uygulanabileceğini, dolayısıyla ani bir patlamanın başarısız olabileceğini söyler. İşi dağıtın.
- **Eşzamanlılığı sınırlayın.** Küçük ve sabit sayıda işçi kullanın ve bekleme durumunu ortak paylaşın.
- **Kalan kapasite başlıklarını okuyun.** Claude `anthropic-ratelimit-*`, OpenAI `x-ratelimit-*` başlıkları gönderir. Sıfıra ulaşmadan yavaşlayın.
- **Daha az token gönderin.** Geçmişi ve kullanılmayan belgeleri kırpın. Claude API'de, önbellekten okunan token'lar varsayılan sınırlarda girdi token sınırına sayılmaz; bkz. [prompt caching](@guide:caching) ve [önbellek kontrol listesi](@res:caching).
- **Toplu işleri canlı yoldan çıkarın.** Batch API'lerinin kendi sınırları vardır.
- Trafik gerçek ve düzgün olduğunda **daha yüksek bir sınır isteyin**.

Başarısız isteklerin bedava kapasite olmadığını unutmayın: OpenAI, başarısız isteklerin dakikalık sınırınıza sayıldığını belirtir; yani uç noktaya yüklenmek işleri kötüleştirir.

## Yeniden denemeler ve yan etkiler

Bir okumayı tekrarlamak zararsızdır. Bir eylemi tekrarlamak öyle olmayabilir. RFC 9110, PUT, DELETE ve güvenli yöntemleri idempotent olarak listeler; POST bunlar arasında değildir. 429 normalde isteğin reddedildiği anlamına gelir, ancak bir zaman aşımı işin yapılıp yapılmadığı konusunda sizi belirsizlikte bırakır.

Bu, ajan döngülerinde önemlidir. [Araç kullanan bir ajan](@guide:function-calling) zaten bir e-posta göndermişse ve sonraki model isteği 429 döndürürse yalnızca model isteğini yeniden deneyin. Tüm döngüyü baştan başlatıp e-postayı tekrar göndermeyin. Hedef hizmet destekliyorsa bir idempotency anahtarı kullanarak yapılanları kaydedin.

## Bu ne zaman geçerli değil?

Ekranda bekleyen bir insan varsa uzun uykular kötü hizmettir. Hizmetin meşgul olduğunu gösterin ve yeniden denemeyi önerin. Gözetimsiz işler çalıştırıyorsanız, örneğin ilk bir [otomasyon iş akışında](@guide:automation), başarısız öğeyi bir kuyruğa koyun ve başarısızlık sürerse birine uyarı gönderin.

## Derine inin

Claude'un belgeleri, API'sinin bir **token bucket** kullandığını söyler: kapasite sabit anlarda sıfırlanmak yerine azami değere kadar sürekli dolar. Dolum modeli düzenli trafiği ödüllendirir, patlamaları cezalandırır.

Claude ayrıca, kullanım keskin biçimde arttığı için dakikalık sınırlarınızın altındayken bile 429 döndürebilen **ramp limits** (artış hızı sınırları) tanımlar. Tavsiye, başarılı olan bir seviyede kalmak ve sonra adım adım yükseltmektir.

Çıktı token'ları için aynı sayfa, `max_tokens` değerinin Claude çıktı sınırına sayılmadığını; yalnızca gerçekten üretilen token'ların sayıldığını söyler. Diğer sağlayıcıların da böyle hesapladığını varsaymayın.

Son olarak her 429'u zaman, model, hata kodu, seçilen bekleme ve varsa istek kimliği ile günlüğe yazın. Saat başına sayın. Seyrek bir tanesi normaldir; sürekli bir akış, tasarımın daha fazla yeniden denemeye değil tempoya ihtiyacı olduğunu gösterir. [Yapay zeka ajanı maliyeti](@guide:agent-cost) yazısında gösterildiği gibi, geçmiş büyüdüğü için uzun ajan çalıştırmaları bunu daha olası kılar.

## Sık sorulan sorular

### 429'dan sonra ne kadar beklemeliyim?

Varsa `Retry-After` kullanın. Yoksa yaklaşık bir saniyeden başlayın, her seferinde ikiye katlayın, rastgele jitter ekleyin ve hem tek beklemeye hem toplama üst sınır koyun. Örnekteki sayılar örnektir, sağlayıcı kuralı değildir.

### Az istek gönderdiğim halde neden 429 alıyorum?

Bir token veya günlük sınıra, kısa süreli patlama sınırına, artış hızı sınırına ya da harcama veya kota sınırına takılmış olabilirsiniz. Hata gövdesi ve başlıklar genellikle hangisi olduğunu söyler.

### Yeni bir API anahtarı oluşturmak işe yarar mı?

Sınırların kuruluşa veya projeye uygulandığı yerlerde hayır. Claude sınırları kuruluş düzeyinde, Gemini proje başına, OpenAI ise kuruluş ve proje başına belirler.

### Sonsuza kadar yeniden denemeli miyim?

Hayır. Deneme sayısına ve toplam süreye sınır koyun, ardından işi kaydedin ve hatayı bildirin.

### 429 ile 503 veya 529 aynı şey mi?

Hayır. 429 sizin kullanımınızla ilgilidir. 503 ve Claude'un 529'u, geçici olarak hizmet veremeyen veya aşırı yüklü bir hizmete işaret eder. İkisi de backoff ile yeniden denenebilir.
