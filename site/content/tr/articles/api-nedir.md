---
id: what-is-api
title: API Nedir? Yapay Zeka Aracı Kullananlar İçin Sade Rehber
description: API, bir programın başka bir programdan bir şey istemesini sağlar. İstek, anahtar, durum kodu ve maliyeti çevrimdışı Python demosuyla görün.
order: 228
category: basics
tags: API|HTTP|yapay zeka araçları
tagkeys: api|http|ai-tools
flow: Programınız>Anahtarlı istek>Sunucu kontrol eder>Durum kodlu yanıt>Kodunuz okur
glance: API=programlar arası sözleşme|İstek=yöntem, adres, başlıklar, gövde|Anahtar=parola gibi davranın
anchors: API nedir|yeni başlayanlar için API|yapay zeka API anahtarı|API nasıl çalışır
sources: MDN: API (glossary)|https://developer.mozilla.org/en-US/docs/Glossary/API;;MDN: Overview of HTTP|https://developer.mozilla.org/en-US/docs/Web/HTTP/Guides/Overview;;MDN: HTTP status codes|https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Status;;Claude API overview|https://platform.claude.com/docs/en/api/overview;;Claude Help Center: why the API is billed separately|https://support.claude.com/en/articles/9876003-i-have-a-paid-claude-subscription-pro-max-team-or-enterprise-plans-why-do-i-have-to-pay-separately-to-use-the-claude-api-and-console
related: api-key-safety, tokens, n8n-pricing-api-community, function-calling, automation
level: Başlangıç
value: API'yi yapay zeka aracı kullanıcısının karşılaştığı seçimler (sohbet uygulaması mı API mi, anahtarlar, faturalama) üzerinden anlatır; dokuz hata durumunu kapsayan çevrimdışı bir istek-yanıt demosu içerir.
format: explainer-deep
opening: question
date: 2027-02-22
publish_at: 2027-02-22T06:00
verified: 2026-12-05
code_test: run
approved: 2026-12-05 owner standing rule 2026-12-04: web articles publish when QA passes; translation reviewed by a separate AI agent (owner decision 2026-12-05 relayed by coordinating session: no native review)
---

Zaten çalışan bir sohbet hesabınız varken bir araç neden "API anahtarı" yapıştırmanızı ister? Çünkü bunlar iki farklı kapıdır. **API** (uygulama programlama arayüzü) yazılımlara ayrılmış kapıdır: bir programın başka bir programdan bir şey istemesini ve öngörülebilir bir yanıt almasını sağlayan kurallar bütünü. Sohbet penceresi ise insanların kapısıdır. Anahtar, yazılım kapısını hangi hesabın çaldığını hizmete bildirir.

Uygulamada bir yapay zeka API'si kullanmak şu demektir: programınız web üzerinden bir **istek** gönderir, hizmet anahtarı kontrol eder, işi yapar ve durum kodu ile veri içeren bir **yanıt** döndürür. Rehberin geri kalanı bu cümleyi parçalarına ayırıyor.

## Jargonsuz anlatımla ana fikir

[MDN sözlüğü](https://developer.mozilla.org/en-US/docs/Glossary/API), API'yi bir programın içinde, ekranı kullanan bir kişinin aksine başka yazılımların onunla etkileşmesine izin veren özellikler ve kurallar olarak tanımlar. Ona basit bir sözleşme de der.

İşe yarayan sözcük "sözleşme"dir. Sağlayıcı neyi, hangi biçimde isteyebileceğinizi ve neyin geri döneceğini belirtir. İşin içeride nasıl yapıldığını bilmeniz gerekmez. İki taraf da sözleşmeye uyduğu sürece sağlayıcı iç yapısını değiştirebilir ve programınız çalışmaya devam eder.

Bu terim web hizmetlerinden daha geniştir. Tarayıcı, kamera ya da konumunuz için API'ler sunar. Yapay zeka araçları "API" dediğinde genellikle **web API**'sini kasteder: sözleşme, tarayıcınızın sayfa yüklemek için kullandığı protokol olan HTTP üzerinden mesaj gönderilerek kullanılır.

## Sohbet uygulaması mı, API mi?

| Soru | Sohbet uygulaması | API |
| --- | --- | --- |
| Kim kullanır | Siz, yazarak | Programınız ya da sizin adınıza çalışan bir araç |
| Ne gönderirsiniz | Bir mesaj | Yapılandırılmış veri, genellikle JSON |
| Ne geri gelir | Ekranda metin | Kodunuzun okuyabileceği veri |
| Sizi ne tanımlar | Oturum açma | Anahtar ya da erişim belirteci |
| Neye uygundur | Düşünme, taslak, tek seferlik sorular | Aynı işi tekrarlama, sistemleri bağlama |

Sohbet aboneliğinin API kullanımını da kapsadığını varsaymayın. Claude için [Anthropic'in yardım makalesi](https://support.claude.com/en/articles/9876003-i-have-a-paid-claude-subscription-pro-max-team-or-enterprise-plans-why-do-i-have-to-pay-separately-to-use-the-claude-api-and-console), ücretli planlar ile Console'un ayrı ürünler olduğunu ve API'nin ayrıca faturalandırıldığını söyler; bazı planların aylık API kredisi içerdiğini de belirtir. Diğer sağlayıcıların kendi koşulları vardır; bir şey bağlamadan önce fiyatlandırma sayfasını okuyun.

## Bir isteğin içinde ne var

[MDN'in HTTP genel bakışı](https://developer.mozilla.org/en-US/docs/Web/HTTP/Guides/Overview) parçaları listeler. Gündelik dille:

- **Yöntem:** işlemin türü. `GET` genellikle bir şey okur; `POST` işlenmek üzere veri gönderir.
- **Adres (URL):** hangi hizmet ve hangi işlev. Her işlevin adresine çoğunlukla uç nokta (endpoint) denir.
- **Başlıklar:** zarfın üstündeki etiketler; örneğin kim olduğunuz ve içeriğin hangi biçimde olduğu.
- **Gövde:** içeriğin kendisi; örneğin JSON olarak yazılmış metniniz ve ayarlar.

Sözleşmeye gerçek bir örnek: [Claude API genel bakışı](https://platform.claude.com/docs/en/api/overview) temel adresi `api.anthropic.com` olarak verir, mesaj göndermek için `POST /v1/messages` yolunu listeler ve doğrudan bir HTTP isteğinin ihtiyaç duyduğu başlıkları adlandırır; bunlar arasında bir kimlik bilgisi, `anthropic-version` ve `content-type` vardır. Resmi istemci kitaplıkları (SDK'ler) bunların çoğunu sizin için ekler.

JSON, `{"text": "hello"}` gibi adlandırılmış alanları olan düz metinden ibarettir. Modelin yanıtının kendisinin sabit bir yapıya uymasını istiyorsanız bu ayrı bir konudur: [bir LLM'den güvenilir JSON alma](@guide:structured-output) rehberine bakın.

## Ne geri gelir

Yanıt bir **durum kodu**, başlıklar ve genellikle bir gövde taşır. Önce kodu okuyun. Aşağıdaki anlamlar [MDN'in durum kodu başvurusuna](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Status) dayanır:

| Kod | Anlamı | İlk hamleniz |
| --- | --- | --- |
| 200 | İstek başarılı | Gövdeyi okuyun |
| 400 | Sunucu bozuk biçimli isteği işlemez | Gövdeyi ve alanları kontrol edin |
| 401 | Kimlik doğrulanmadı | Anahtarın var ve doğru olduğunu kontrol edin |
| 403 | Tanınıyorsunuz ama izniniz yok | Hesabın izinlerini kontrol edin |
| 404 | Kaynak bulunamadı | Adresi kontrol edin |
| 429 | Belirli sürede çok fazla istek | Yavaşlayın; [429 hatalarını yönetme](@guide:rate-limit-429) rehberine bakın |
| 500 | Sunucu beklenmedik bir sorunla karşılaştı | Bekleyin, sonra sınırlı sayıda yeniden deneyin |

200, alışverişin yürüdüğü anlamına gelir. Yapay zeka yanıtının doğru olduğu anlamına gelmez. Önemli iddiaları kontrol edin, çünkü modeller [bir şeyleri uydurabilir](@guide:hallucination).

## Çevrimdışı deneyin (çalıştırılabilir)

Bu betik Python 3.9 veya üstünü gerektirir; ağ ve gerçek anahtar gerekmez. Gerçek bir istek nesnesi oluşturur ama asla göndermez. `fake_server` adlı bir işlev karşı tarafı oynar ve ilk cümleyi döndürerek "özetler". İşin içinde yapay zeka yoktur: amaç sözleşmeyi görmektir.

```python
import json
from urllib.parse import urlsplit
from urllib.request import Request

DEMO_KEY = "demo-key-not-real"
MAX_BODY = 10_000

def fake_server(request):
    """Plays the server: reads one request, returns (status, dict). No network."""
    url = urlsplit(request.full_url)
    if url.path != "/v1/summaries":
        return 404, {"error": "no such endpoint"}
    if request.get_method() != "POST":
        return 405, {"error": "use POST"}
    if request.get_header("Authorization") != "Bearer " + DEMO_KEY:
        return 401, {"error": "missing or wrong key"}
    raw = request.data or b""
    if len(raw) > MAX_BODY:
        return 413, {"error": "body too large"}
    try:
        body = json.loads(raw)
    except (ValueError, RecursionError):
        return 400, {"error": "body is not valid JSON"}
    text = body.get("text") if isinstance(body, dict) else None
    if not isinstance(text, str) or not text.strip():
        return 400, {"error": "field 'text' must be a non-empty string"}
    first = text.strip().split(".")[0]
    return 200, {"summary": first, "characters_in": len(text)}

def build(text, key=DEMO_KEY, path="/v1/summaries", method="POST", raw=None):
    data = raw if raw is not None else json.dumps({"text": text}).encode("utf-8")
    headers = {"Authorization": "Bearer " + key, "Content-Type": "application/json"}
    return Request("https://api.example.com" + path, data=data, headers=headers, method=method)

request = build("An API is a contract. The rest is detail.")
print(request.get_method(), request.full_url)
status, reply = fake_server(request)
print(status, reply)
assert status == 200 and reply["summary"] == "An API is a contract"

cases = [
    ("wrong key", build("hi", key="oops"), 401),
    ("wrong path", build("hi", path="/v1/summary"), 404),
    ("wrong method", build("hi", method="GET"), 405),
    ("broken JSON", build("", raw=b'{"text": '), 400),
    ("not an object", build("", raw=b'["hi"]'), 400),
    ("empty text", build("   "), 400),
    ("number as text", build(42), 400),
    ("bad bytes", build("", raw=b"\xff\xfe\x00"), 400),
    ("too large", build("x" * 20_000), 413),
]
for name, bad_request, expected in cases:
    status, reply = fake_server(bad_request)
    assert status == expected, (name, status, reply)
    print(f"{name}: {status} {reply['error']}")
```

Dosyayı `try_api.py` olarak kaydedin ve `python3 try_api.py` komutunu çalıştırın. 2026-12-05 tarihli çalıştırmamızın çıktısı:

```text
POST https://api.example.com/v1/summaries
200 {'summary': 'An API is a contract', 'characters_in': 41}
wrong key: 401 missing or wrong key
wrong path: 404 no such endpoint
wrong method: 405 use POST
broken JSON: 400 body is not valid JSON
not an object: 400 field 'text' must be a non-empty string
empty text: 400 field 'text' must be a non-empty string
number as text: 400 field 'text' must be a non-empty string
bad bytes: 400 body is not valid JSON
too large: 413 body too large
```

Her seferinde tek bir şeyi değiştirin ve çalıştırmadan önce kodu tahmin edin. Bir durum anlatıldığı gibi davranmayı bırakırsa assert ifadeleri betiği durdurur. Kontrol sırasına dikkat edin: adres, yöntem, anahtar, boyut, sonra içerik. Gerçek hizmetler kendi sıralarını ve kodlarını seçer; onların belgelerini izleyin.

## Anahtarlar, maliyet ve sınırlar

API anahtarı, para harcayabilen bir parola gibidir. Onu ekran görüntülerinden, paylaşılan belgelerden, ön yüz kodundan ve Git'ten uzak tutun. [API anahtarlarını güvenle saklama](@guide:api-key-safety) rehberimiz onu nereye koyacağınızı ve sızıntıdan sonra ne yapacağınızı anlatır.

Yapay zeka API'leri genellikle işlenen metin miktarına göre faturalandırılır; bu miktar [token](@guide:tokens) olarak sayılır. [Token kopya kağıdı](@res:tokens) tahmin yapmanıza yardımcı olur. Sağlayıcılar ne kadar hızlı çağrı yapabileceğinizi, bazılarında da ne kadar harcayabileceğinizi sınırlar; yukarıda bağlantısı verilen Claude genel bakışı iki sınır türünden de söz eder.

Bir isteğe koyduğunuz her şey bilgisayarınızdan çıkar. Müşteri verisi veya kişisel veri göndermeden önce sağlayıcının veri koşullarını okuyun ve [güvenli yapay zeka kullanımı kontrol listesini](@res:safety) gözden geçirin.

## Kod yazmadan API'lerle nerede karşılaşırsınız

Otomasyon araçları uygulamaları API'leri üzerinden bağlar ve isteği bir formun arkasına gizler. Böyle bir araç anahtar istediğinde, hizmeti sizin hesabınızla çağıracaktır. [Yeni başlayanlar için yapay zeka otomasyonu](@guide:automation) rehberi, adımların nasıl birleştiğini gösterir.

Yapay zeka modelleri de programınızdan bir işlev çalıştırmasını isteyebilir; bu işlev de bir API çağırabilir. Buna [function calling](@guide:function-calling) denir. [MCP](@guide:mcp) ise yapay zeka uygulamalarını araçlara ve verilere bağlamak için ortak bir protokoldür; böylece her bağlantıyı sıfırdan icat etmek gerekmez.

Bir de ters yön vardır. API'de soran sizin programınızdır. [Webhook](@guide:webhook)'ta ise bir şey olduğunda diğer hizmet sizin programınızı çağırır.

## API'ye ne zaman ihtiyacınız yoktur

Bir işi ayda birkaç kez yapıyor ve her yanıtı kendiniz okuyorsanız sohbet uygulaması genellikle yeterlidir. API; korunacak bir anahtar, izlenecek bir fatura ve ele alınacak hatalar ekler. Aynı biçimdeki girdi tekrar tekrar geldiğinde ya da sonucun doğrudan başka bir sisteme gitmesi gerektiğinde karşılığını vermeye başlar.

## Derine inin

Birçok web API'si, Anthropic'in kendisininkini tanımladığı gibi REST veya RESTful olarak tanımlanır. Kabaca bu, kaynakların adresleri olduğu ve onlar üzerinde HTTP yöntemleriyle işlem yaptığınız anlamına gelir. Bu bir tasarım tarzıdır; iki API'nin birbirine benzeyeceğinin garantisi değildir.

Kodunuz gözetimsiz çalışmaya başladığında üç ayrıntı önem kazanır. **Zaman aşımı:** ne kadar bekleyeceğinize karar verin. **Yeniden deneme:** bir okumayı tekrarlamak genellikle zararsızdır, ama `POST` tekrarlamak işi iki kez yaptırabilir ve iki kez faturalandırabilir. Sağlayıcının tekrarı işaretlemek için belgelediği bir yol olup olmadığını kontrol edin. **Sürümler:** bazı API'ler, `anthropic-version` başlığında olduğu gibi bir sürüm belirtmenizi ister; böylece davranış haberiniz olmadan değişmez.

Büyük sonuçlar çoğunlukla sayfalara bölünür. Claude genel bakışı, tek bir sayfa ve sonraki sayfa için bir imleç döndüren liste uç noktalarını anlatır. Raporunuzda satırlar eksik görünüyorsa veriden şüphelenmeden önce sayfalamayı arayın.

## Sık sorulan sorular

### API ile web sitesi aynı şey mi?

Hayır. Web sitesi insanların okuması için sayfa döndürür. Web API'si programlar için veri döndürür. Bir şirket çoğu zaman ikisini de, ayrı kurallarla sunar.

### API kullanmak için kod yazmayı bilmem gerekir mi?

Her zaman değil. Birçok araçta yalnızca bir anahtar yapıştırmanız yeterlidir. Yine de bir şey ters gittiğinde durum kodlarını okumak ve hangi veriyi gönderdiğinizi bilmek işe yarar.

### API anahtarını bir iş arkadaşımla paylaşmak güvenli mi?

Paylaşmasanız daha iyi. Sağlayıcı izin veriyorsa her kişiye veya araca ayrı anahtar verin; böylece diğerlerini bozmadan birini iptal edebilirsiniz.

### İsteğim dün çalışıp bugün neden başarısız oldu?

Önce durum kodunu ve hata mesajını okuyun. Sık bakılacak yerler: süresi dolmuş veya iptal edilmiş bir anahtar, hız ya da harcama sınırı, değişmiş bir adres veya model adı ve sağlayıcı tarafındaki bir sorun.
