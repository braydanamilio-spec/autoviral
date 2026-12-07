---
id: webhook
title: Webhook nedir? İmzasını güvenle doğrulayın
description: Webhook, bir olay olduğunda bir servisin URL'nizi çağırmasıdır. Python'da HMAC imzası, ham gövde, tekrar ve yineleme denetimli güvenli bir alıcı kurun.
order: 229
category: workflows
tags: webhook|HMAC|bilgi güvenliği
tagkeys: webhook|hmac|security
flow: Olay gerçekleşir>Gönderen gövdeyi imzalar>Ham baytları doğrularsınız>Yaşı ve olay kimliğini kontrol edin>Kuyruğa alıp 2xx dönün
glance: Önce doğrulayın=ayrıştırmadan ve işlem yapmadan önce|Karşılaştırma=hmac.compare_digest|Ayrıca ele alın=tekrar saldırıları ve yinelemeler
anchors: webhook nedir|webhook imzası doğrulama|Python webhook HMAC|webhook tekrar saldırısı
sources: GitHub: validating webhook deliveries|https://docs.github.com/en/webhooks/using-webhooks/validating-webhook-deliveries;;GitHub: best practices for webhooks|https://docs.github.com/en/webhooks/using-webhooks/best-practices-for-using-webhooks;;Stripe: receive events in your webhook endpoint|https://docs.stripe.com/webhooks;;Python: hmac module|https://docs.python.org/3/library/hmac.html;;Python: http.server module|https://docs.python.org/3/library/http.server.html
related: api-key-safety, automation, n8n-pricing-api-community, rate-limit-429, prompt-injection
level: Orta düzey
value: GitHub'ın yayımladığı test vektörünü kontrol eden, ardından kurcalama, tekrar, yineleme, bozuk başlık ve anahtar döndürme durumlarını çevrimdışı sınayan, test edilmiş bir standart kütüphane alıcısı.
format: mini-project
opening: situation
date: 2027-03-02
publish_at: 2027-03-02T06:00
verified: 2026-12-05
code_test: run
approved: 2026-12-05 owner standing rule 2026-12-04: web articles publish when QA passes; translation reviewed by a separate AI agent (owner decision 2026-12-05 relayed by coordinating session: no native review)
---

Dükkânınızın sipariş sistemi bir ödemenin ne zaman gerçekleştiğini anında bilmek zorunda, bu yüzden ödeme servisine sunucunuzdaki bir URL'yi veriyorsunuz. O andan sonra o URL'yi öğrenen herkes de ona "ödendi" diyen bir mesaj gönderebilir. Webhook sorununun tamamı bu tek sahnededir.

**Webhook**, bir şey olduğunda bir servisin URL'nize gönderdiği HTTP isteğidir, genellikle bir `POST`. Onu güvenle kabul etmek için: gönderenle paylaştığınız sırla **ham istek gövdesinin** HMAC'ini hesaplayın, imza başlığıyla sabit sürede karşılaştırın, eski veya yinelenen teslimatları reddedin ve ancak ondan sonra harekete geçin. Bu mini projede bu denetimleri kurup onlara kendiniz saldıracaksınız.

## Webhook mu, sorgulama (polling) mı?

Normal bir [API](@guide:what-is-api) çağrısında programınız sorar, servis yanıtlar. Yeni olayları bu yolla öğrenmek için sormayı sürdürmeniz gerekir; buna polling denir. Webhook yönü tersine çevirir.

| | Bir API'yi sorgulamak | Webhook almak |
| --- | --- | --- |
| Kim başlatır | Siz | Gönderen |
| Gerekenler | Bir zamanlayıcı | Herkese açık bir HTTPS adresi |
| Ana risk | Boşa çağrılar, [hız sınırları](@guide:rate-limit-429) | Sahte, yinelenen veya kaçırılan teslimatlar |
| Nasıl yetişirsiniz | Sonraki sorgu | Sunuluyorsa gönderenin yeniden denemesi veya yeniden teslim aracı |

Kodsuz araçlarda webhook çoğu zaman bir iş akışını başlatan tetikleyicidir. Durumunuz buysa [yapay zeka otomasyonu temelleri](@guide:automation) ve [ilk otomasyon planlayıcısıyla](@res:automation) başlayın ve aracınızın hangi imza denetimlerini yaptığına bakın.

## İmza nasıl çalışır

Siz ve gönderen bir sırrı paylaşırsınız. Gönderen, o sırrı anahtar olarak kullanarak gövdeyi SHA-256 ile HMAC'ten geçirir ve sonucu bir başlığa koyar. Siz aynı hesabı tekrarlarsınız. Eşleşme, gönderenin sırrı bildiğini ve imzalanan baytların değiştirilmediğini gösterir. İçeriği gizlemez; o işi HTTPS yapar.

Sağlayıcılar farklıdır, bu yüzden tam tarifi sağlayıcınızın sayfasından kopyalayın:

| Sağlayıcı | Başlık | İmzalanan |
| --- | --- | --- |
| [GitHub](https://docs.github.com/en/webhooks/using-webhooks/validating-webhook-deliveries) | `X-Hub-Signature-256`, değer `sha256=` ile başlar | Yük (payload) |
| [Stripe](https://docs.stripe.com/webhooks) | `Stripe-Signature`, `t=` ve `v1=` girdileriyle | Zaman damgası, bir nokta, sonra ham gövde |

Sağlayıcı resmi bir kütüphane sunuyorsa onu tercih edin. Stripe, elle denetim yerine kendi kütüphanelerini önerir. Yine de denetimi bir kez elle yazmak, neyin ters gidebileceğini anlamanın en hızlı yoludur.

## Proje: ne kuracaksınız

Demomuz, Stripe'ın fikrine benzer biçimde `t=<seconds>,v1=<hex>` şeklinde kendi başlığını kullanır. Hiçbir sağlayıcı için doğrudan takılıp kullanılacak bir doğrulayıcı **değildir**. Adımlar sırasıyla:

1. Eksik sırrı ve aşırı büyük gövdeyi reddedin.
2. Başlığı katı biçimde ayrıştırın: bir zaman damgası, en az bir imza.
3. HMAC'i tam olarak alındığı haliyle baytlar üzerinden hesaplayın.
4. `hmac.compare_digest` ile karşılaştırın.
5. Zaman damgasının beş dakika içinde olduğunu kontrol edin.
6. Ancak şimdi JSON'u ayrıştırıp olay kimliğini okuyun.
7. Yeni olayları bir kez kuyruğa alın ve hızlı yanıt verin.

## Kod (çalıştırılabilir)

Python 3.9 veya üstü, yalnızca standart kütüphane, ağ yok. Saat sayı olarak dışarıdan verilir, böylece her çalışma aynı davranır. İlk denetim, GitHub'ın yayımladığı test sırrını, yükü ve imzayı yeniden üretir.

```python
import hashlib
import hmac
import json
import re

TOLERANCE = 300          # seconds
MAX_BODY = 100_000       # bytes
SECRET = b"test-secret-only-for-this-demo"

def sign(secret, timestamp, body):
    message = str(timestamp).encode("ascii") + b"." + body
    return hmac.new(secret, message, hashlib.sha256).hexdigest()

def verify(secret, header, body, now):
    """Return None if the signature and age are fine, else the reason."""
    if not secret:
        return "server has no secret"
    if len(body) > MAX_BODY:
        return "body too large"
    stamps, signatures = [], []
    for part in (header or "")[:1000].split(","):
        name, _, value = part.strip().partition("=")
        if name == "t":
            stamps.append(value)
        elif name == "v1":
            signatures.append(value)
    if len(stamps) != 1 or not re.fullmatch(r"[0-9]{1,12}", stamps[0]) or not signatures:
        return "malformed header"
    expected = sign(secret, stamps[0], body).encode("ascii")
    if not any(hmac.compare_digest(expected, s.encode("utf-8", "replace")) for s in signatures):
        return "bad signature"
    if abs(now - int(stamps[0])) > TOLERANCE:
        return "timestamp outside tolerance"
    return None

def receive(header, body, now, seen, queue):
    """Return an HTTP status code. Slow work happens later, from the queue."""
    problem = verify(SECRET, header, body, now)
    if problem:
        print("  rejected:", problem)
        return 413 if problem == "body too large" else 401
    try:
        event = json.loads(body)
        event_id = event["id"]
    except (ValueError, KeyError, TypeError, RecursionError):
        return 400
    if not isinstance(event_id, str) or not event_id:
        return 400
    if event_id in seen:
        return 200               # already accepted: say OK, do nothing
    queue.append(event)
    seen.add(event_id)
    return 200

# Check the HMAC itself against the test values GitHub publishes.
github = hmac.new(b"It's a Secret to Everybody", b"Hello, World!", hashlib.sha256).hexdigest()
assert github == "757107ea0eb2509fc211221cce984b8a37570b6d7586c22c46f4379c8b043e17"
print("GitHub test vector: ok")

NOW = 1_800_000_000          # a fixed clock, so every run is the same
body = b'{"id": "evt_1", "type": "order.paid", "amount": 25}'
header = f"t={NOW},v1={sign(SECRET, NOW, body)}"
seen, queue = set(), []

def check(label, expected, head, data, now=NOW):
    status = receive(head, data, now, seen, queue)
    print(label, status)
    assert status == expected, label

def signed(data, stamp=NOW):
    return f"t={stamp},v1={sign(SECRET, stamp, data)}"

check("valid delivery", 200, header, body)
check("same delivery again", 200, header, body)
check("body changed", 401, header, body.replace(b"25", b"2500"))
check("re-serialised JSON", 401, header, json.dumps(json.loads(body), indent=2).encode())
check("old delivery replayed", 401, header, body, now=NOW + 301)
check("no header", 401, None, body)
check("non-ASCII signature", 401, f"t={NOW},v1=chữ-ký", body)
check("timestamp not a number", 401, "t=abc,v1=00", body)
check("two timestamps", 401, "t=1," + header, body)
check("old key plus new key", 200, f"t={NOW},v1=00,v1={sign(SECRET, NOW, body)}", body)
check("signed but not JSON", 400, signed(b"hello"), b"hello")
check("signed but no id", 400, signed(b"[1]"), b"[1]")
check("body too large", 413, header, b"x" * 100_001)
assert verify(b"", header, body, NOW) == "server has no secret"
assert len(queue) == 1
print("events queued:", len(queue))
```

`hook.py` olarak kaydedip `python3 hook.py` çalıştırın. 2026-12-05 tarihli çalıştırmamızın çıktısı:

```text
GitHub test vector: ok
valid delivery 200
same delivery again 200
  rejected: bad signature
body changed 401
  rejected: bad signature
re-serialised JSON 401
  rejected: timestamp outside tolerance
old delivery replayed 401
  rejected: malformed header
no header 401
  rejected: bad signature
non-ASCII signature 401
  rejected: malformed header
timestamp not a number 401
  rejected: malformed header
two timestamps 401
old key plus new key 200
signed but not JSON 400
signed but no id 400
  rejected: body too large
body too large 413
events queued: 1
```

## Sonuçları okuyun

**Gövde değişti.** Tutarı değiştirmek imzayı bozar.

**Yeniden serileştirilmiş JSON.** Veri aynıdır ama boşluklar farklıdır, dolayısıyla baytlar farklıdır. Web çatılarında dikkat etmeniz gereken hata budur: gövdeyi sizin için ayrıştırırlar ve siz de kendi yeniden yazdığınız sürümü imzalarsınız. Stripe'ın sayfası ham gövdeye ihtiyaç duyduğunu açıkça söyler. Önce baytları okuyun, doğrulayın, sonra ayrıştırın.

**ASCII olmayan imza.** [hmac belgelerine](https://docs.python.org/3/library/hmac.html) göre `compare_digest` metni yalnızca ASCII ise kabul eder. İki tarafı da bayta kodlamak, tuhaf bir başlığın hata fırlatmak yerine reddedilmesi demektir. Zamanlama bilgisi sızdırabileceği için `==` kullanmayın.

**Eski anahtar artı yeni anahtar.** Başlık birkaç imza taşıyabilir ve tek eşleşme yeterlidir. Stripe bunu sır döndürme sırasında anlatır.

**Aynı teslimat yeniden.** 200 döner ama hiçbir şeyi kuyruğa almaz. Yineleme tek başına saldırı değildir; hata ile yanıtlamak yalnızca daha fazla yeniden denemeye yol açabilir.

## Tekrar saldırıları ve yinelemeler

Geçerli imzalı, ele geçirilmiş bir mesaj, siz sınır koymadıkça geçerli kalır. İki araç yardımcı olur. **İmzalı zaman damgası** eski mesajları reddetmenizi sağlar; Stripe'ın kütüphaneleri varsayılan olarak beş dakikalık tolerans kullanır ve yeniden denemeye yeni bir zaman damgası verilir. **İşlenen kimliklerin kaydı** aynı olayın iki kez işlem yapmasını engeller.

GitHub'ın şeması yükü zaman damgası olmadan imzalar. [En iyi uygulamalar](https://docs.github.com/en/webhooks/using-webhooks/best-practices-for-using-webhooks) sayfası, yeniden teslimde aynı kalan `X-GitHub-Delivery` başlığını işaret eder. Bizim çıkarımımız: imza o başlığı değil yükü kapsadığından, başlığı yinelemelere karşı bir yardımcı sayın ve eylemin kendisini de tekrarlanması güvenli hale getirin; örneğin siparişin zaten ödendi olarak işaretlenip işaretlenmediğini kontrol edin.

## Gerçek bir sunucuya koyun

`receive` yalnızca yukarıdaki demo başlığını anlar. GitHub, Stripe veya başka bir gerçek gönderen için `verify` işlevini o sağlayıcının tarifi veya resmi kütüphanesiyle değiştirin; yoksa her gerçek teslimat reddedilir. Ona başlık dizesini, dokunulmamış gövde baytlarını ve `int(time.time())` ile alınan şimdiki zamanı verin. Sonra:

- Yalnızca HTTPS üzerinden hizmet verin ve gönderende sertifika denetimlerini açık tutun.
- Sırrı koddan değil, ortamdan veya bir sır deposundan yükleyin. Bkz. [anahtarları güvenle saklama](@guide:api-key-safety).
- Gövde boyutunu her şeyi belleğe yükledikten sonra değil, okurken sınırlayın.
- Bellekteki küme ve listeyi bir veritabanı ve gerçek bir kuyrukla değiştirin. "Kimliği kaydet" ile "kuyruğa al" işlemlerinin, kimlik üzerinde benzersizlik kısıtıyla birlikte başarılı veya başarısız olmasını sağlayın.
- Hızlı yanıt verin. GitHub 10 saniye içinde 2xx yanıtı bekler; Stripe yavaş işlerden önce yanıt ister.
- Herkese açık bir alıcıyı `http.server` üzerine kurmayın; [belgeleri](https://docs.python.org/3/library/http.server.html) üretim için önerilmediğini söyler.
- Reddedilen istekleri nedenleriyle birlikte günlüğe yazın, ama sırrı veya yükün tamamını değil.

Bazı çatılar, siteler arası istek sahteciliği (CSRF) korumasıyla dışarıdan gelen `POST` isteklerini engeller. Stripe, webhook rotasını muaf tutmanız gerekebileceğini belirtir. Bunu yalnızca bu rota için ve yalnızca imza denetimi yerindeyken yapın.

## Geçerli imza neyi kanıtlamaz

İçeriği zararsız yapmaz. Gerçek bir olayın içindeki müşteri notu hâlâ bir yabancının yazdığı metindir. Onu bir modele verecekseniz [prompt injection](@guide:prompt-injection) konusunu okuyun ve riskli eylemleri bir insan onayının arkasında tutun. [Güvenli yapay zeka kullanımı kontrol listesi](@res:safety) yararlı bir ikinci geçiştir. Veri kişiselse ne kadar saklayacağınıza karar verin ve bunu gizlilik bildiriminizde belirtin.

Bu rehberde bir hata bulursanız lütfen [bize bildirin](@page:contact).

## Derine inin

**Sıra garanti değildir.** Stripe, olayların üretildikleri sırayla gelmeyebileceğini söyler. Geç gelen bir "oluşturuldu" olayının daha yeni bir "ödendi" durumunun üzerine yazmasına izin vermeyin. Emin değilseniz güncel nesneyi API'den çekin.

**Teslimatlar kaçabilir.** Yeniden deneme davranışı değişir. Stripe, canlı modda üç güne kadar üstel geri çekilmeyle otomatik yeniden denemeyi belgeler; GitHub'ın sayfası bir kesintiden sonra kaçırılan webhook'ları yeniden teslim etmenizi söyler. Sayfasını okumadan sağlayıcınızın yeniden deneme yaptığını hiç varsaymayın. Kayıtlarınızı sağlayıcınınkilerle karşılaştıran periyodik bir mutabakat işi mantıklı bir güvencedir.

**Neden düz özet değil de HMAC?** Bir gövdenin özetini herkes alabilir. Eşleşen HMAC'i yalnızca sırrı bilen üretebilir. Bu aynı zamanda onu sizin de üretebileceğiniz anlamına gelir; yani kökeni iki taraf arasında kanıtlar, dışarıdaki birine karşı değil.

→ [Yapay Zekanın Yazdığı Koda Güvenmeden Önce İnceleme Rehberi](@guide:review-ai-code)

## Sık sorulan sorular

### URL'deki gizli bir token yeterli mi?

Daha zayıftır. URL'ler günlüklere ve ekran görüntülerine düşme eğilimindedir ve token, gövdenin değiştirilip değiştirilmediği hakkında hiçbir şey söylemez. Gönderen imza sunuyorsa imza kullanın.

### Sağlayıcım webhook'ları imzalamıyorsa ne yapmalıyım?

Çağrıyı yalnızca bir ipucu sayın. İşlem yapmadan önce gerçek nesneyi kendi kimlik bilgilerinizle sağlayıcının API'sinden çekin ve erişimi sağlayıcının belgelediği diğer yollarla kısıtlayın.

### Sır doğru olduğu hâlde doğrulama neden başarısız oluyor?

Ham baytları imzaladığınızı, tam bu uç nokta ve moda ait sırrı kullandığınızı, zaman damgasını veya öneki sağlayıcının anlattığı gibi eklediğinizi ve hex'i hex ile karşılaştırdığınızı kontrol edin.

### Herkese açık bir URL olmadan test edebilir miyim?

Evet. Yukarıdaki betik hiçbirine ihtiyaç duymaz. Gerçek olaylar için bazı sağlayıcılar Stripe CLI gibi yönlendirme araçları sunar; tünelleme servisleri de geçici test için yerel bir portu açabilir.
