---
id: function-calling
title: Function calling (araç çağırma): Python ile anlatım
description: Model fonksiyonunuzu çalıştırmaz. İster, kodunuz çalıştırır ve sonucu geri gönderir. Güvenlik kontrolleri olan, çalışan bir standart kütüphane araç döngüsü.
order: 208
category: agents-tools
tags: function calling|araç kullanımı|yapay zeka ajanı
tagkeys: function-calling|tool-use|ai-agent
flow: Araçları tanımlayın>Model çağrı ister>İsteği kontrol edin>Kodunuzu çalıştırın>Sonucu döndürün
glance: Kodu kim çalıştırır=uygulamanız|Çağrı ile sonuç arasındaki bağ=bir çağrı kimliği|Olmazsa olmaz=kontroller ve tur sınırı
anchors: function calling nedir|LLM araç kullanımı|function calling nasıl çalışır|yapay zeka fonksiyon çağırma
sources: Claude: tool use overview|https://platform.claude.com/docs/en/agents-and-tools/tool-use/overview;;Claude: define tools|https://platform.claude.com/docs/en/agents-and-tools/tool-use/define-tools;;Claude: handle tool calls|https://platform.claude.com/docs/en/agents-and-tools/tool-use/handle-tool-calls;;OpenAI: function calling|https://developers.openai.com/api/docs/guides/function-calling;;Gemini API: function calling|https://aistudio.google.com/docs/function-calling
related: agents, structured-output, mcp-config-errors, mcp, prompt-injection
level: Orta düzey
value: Paralel çağrıları, bilinmeyen araçları, başarısız sorguları ve reddedilen yazma işlemlerini ele alan, test edilmiş çevrimdışı bir araç döngüsü; ayrıca üç API'deki alan adlarının haritası.
format: explainer-deep
opening: definition-contrast
date: 2027-01-26
publish_at: 2027-01-26T06:00
verified: 2026-12-05
code_test: run
approved: 2026-12-05 owner standing rule 2026-12-04: web articles publish when QA passes; translation reviewed by a separate AI agent (owner decision 2026-12-05 relayed by coordinating session: no native review)
---

Function calling, diğer adıyla araç çağırma ya da araç kullanımı (tool use), bir dil modelinin programınızdan bir fonksiyonu çalıştırmasını **istemesine** olanak verir. Modelin fonksiyonu kendisinin çalıştırmasına olanak vermez. Fonksiyonları siz tanımlarsınız, model bir ad ve argümanlarla yanıt verir, kodunuz çalıştırıp çalıştırmayacağına karar verir ve modelin yanıtını tamamlayabilmesi için sonucu geri gönderirsiniz.

Bu fark önemlidir. Model önerir; uygulamanız eyleme geçer ve olanlardan uygulamanız sorumludur.

## Gidiş dönüşün sade anlatımı

Bir müşterinin destek botuna A100 numaralı siparişin nerede olduğunu sorduğunu düşünün. Model veritabanınızı hiç görmedi. Alışveriş şöyle ilerler:

1. Uygulamanız soruyu ve bir `get_order` aracının tanımını gönderir.
2. Model özetle "`get_order` aracını `order_id` A100 ile çağır" diye yanıt verir.
3. Kodunuz siparişi arar.
4. Uygulamanız önceki mesajları ve sonucu içeren yeni bir istek gönderir.
5. Model yanıtı yazar ya da başka bir araç ister.

2 ile 4 arasındaki adımlar tekrarlanabilir. Model istemeyi bırakana kadar süren bir döngü, çoğu [yapay zeka ajanının](@guide:agents) çekirdeğidir.

Bu, [yapılandırılmış JSON çıktısından](@guide:structured-output) farklıdır. Yapılandırılmış çıktı, aldığınız **yanıtı** biçimlendirir. Function calling ise konuşmanın ortasında bir **eylem isteğidir**.

## Bir araç tanımında neler bulunur?

Bir tanımın üç parçası vardır: ad, açıklama ve parametreler için bir şema. Claude API'de bunlar `name`, `description` ve `input_schema` alanlarıdır; [belgeler](https://platform.claude.com/docs/en/agents-and-tools/tool-use/define-tools) ayrıntılı açıklamaları araç performansındaki açık ara en önemli etken olarak niteler.

Zayıf bir açıklama "Bir siparişi getirir." der. İşe yarar bir açıklama aracın ne döndürdüğünü, ne zaman kullanılacağını, ne zaman kullanılmayacağını ve her argümanın neye benzediğini söyler. Örneğin:

```text
get_order: Bir siparişi kimliğiyle arar (bir harf ve ardından rakamlar).
Durumu ve varış şehrini döndürür. Kullanıcı belirli bir siparişi
sorduğunda kullanın. Müşteri adıyla arayamaz ve hiçbir şeyi değiştirmez.
```

Asistanın tamamına ilişkin davranış kurallarını [sistem istemine](@guide:system-prompts), tek bir fonksiyonla ilgili kuralları ise o fonksiyonun açıklamasına koyun.

## Aynı fikir, üç ayrı ad takımı

Bu adlar resmi sayfalardan 2026-12-05 tarihinde okundu. Kopyalamadan önce sayfayı kontrol edin.

| | [Claude API](https://platform.claude.com/docs/en/agents-and-tools/tool-use/handle-tool-calls) | [OpenAI Responses](https://developers.openai.com/api/docs/guides/function-calling) | [Gemini API](https://aistudio.google.com/docs/function-calling) |
| --- | --- | --- | --- |
| Model ister | `tool_use` bloğu | `function_call` öğesi | `function_call` adımı |
| Argümanlar | `input` nesnesi | `arguments`, ayrıştırılacak bir JSON dizesi | `arguments` |
| Çağrı kimliği | `id` | `call_id` | `id` |
| Yanıtınız | `tool_use_id` ile `tool_result` | `call_id` ile `function_call_output` | `call_id` ile `function_result` |

Claude API'de istemci aracı isteyen bir yanıtta `stop_reason: "tool_use"` bulunur. Sonuçlar, asistan mesajının hemen ardından gelen bir `user` mesajına konur; her çağrı için bir sonuç olmalı ve sonuç blokları her türlü metinden önce yerleştirilmelidir.

Claude ayrıca web araması gibi, Anthropic tarafında çalışan **sunucu araçları** da sunar. Bu yazı, kendi kodunuzda çalışan araçlarla ilgilidir.

## Çalıştırabileceğiniz bir araç döngüsü

Betik yalnızca Python standart kütüphanesini kullanır; anahtar ve ağ gerekmez. Modelin yerini, senaryoya bağlı bir taklit alır ve Claude tarzı bloklar kullanır. Aynı anda iki sorgu, ardından bir iptal, ardından da var olmayan bir araç ister.

```python
import json

ORDERS = {"A100": {"status": "shipped", "city": "Da Nang"}}
sent = []

def get_order(order_id):
    if order_id not in ORDERS:
        raise LookupError("no order with id " + order_id)
    return ORDERS[order_id]

def cancel_order(order_id):
    sent.append(order_id)
    return {"cancelled": order_id}

# name: (function, required string arguments, changes data?)
TOOLS = {
    "get_order": (get_order, ("order_id",), False),
    "cancel_order": (cancel_order, ("order_id",), True),
}

def run_tool(call, approve):
    def result(content, error=False):
        return {"type": "tool_result", "tool_use_id": call["id"],
                "content": content, "is_error": error}
    if call["name"] not in TOOLS:
        return result("unknown tool: " + call["name"], True)
    function, required, writes = TOOLS[call["name"]]
    args = call["input"]
    if (not isinstance(args, dict) or set(args) != set(required)
            or not all(isinstance(args[k], str) for k in required)):
        return result("expected string arguments: " + ", ".join(required), True)
    if writes and not approve(call["name"], args):
        return result("the user did not approve this action", True)
    try:
        return result(json.dumps(function(**args)))
    except LookupError as error:
        return result(str(error), True)

def agent(model, question, approve, max_turns=5):
    messages = [{"role": "user", "content": question}]
    for _ in range(max_turns):
        reply = model(messages)
        messages.append({"role": "assistant", "content": reply["content"]})
        if reply["stop_reason"] != "tool_use":
            return reply["content"][0]["text"], messages
        results = [run_tool(block, approve)
                   for block in reply["content"] if block["type"] == "tool_use"]
        messages.append({"role": "user", "content": results})
    raise RuntimeError("too many tool turns")

def use(call_id, name, **args):
    return {"type": "tool_use", "id": call_id, "name": name, "input": args}

# A scripted stand-in for the model, so the run is offline and repeatable.
script = iter([
    {"stop_reason": "tool_use", "content": [use("t1", "get_order", order_id="A100"),
                                            use("t2", "get_order", order_id="Z999")]},
    {"stop_reason": "tool_use", "content": [use("t3", "cancel_order", order_id="A100")]},
    {"stop_reason": "tool_use", "content": [use("t4", "delete_everything")]},
    {"stop_reason": "end_turn", "content": [
        {"type": "text", "text": "A100 has shipped. I did not cancel it."}]},
])

answer, history = agent(lambda messages: next(script), "Where is A100? And Z999?",
                        approve=lambda name, args: False)
for message in history:
    if message["role"] == "user" and isinstance(message["content"], list):
        for item in message["content"]:
            print(item["tool_use_id"], "error" if item["is_error"] else "ok", item["content"])
print(answer)
assert sent == []
```

`tool_loop.py` olarak kaydedin ve `python3 tool_loop.py` komutunu çalıştırın. 2026-12-05 tarihli çalıştırmamız şunu yazdırdı:

```text
t1 ok {"status": "shipped", "city": "Da Nang"}
t2 error no order with id Z999
t3 error the user did not approve this action
t4 error unknown tool: delete_everything
A100 has shipped. I did not cancel it.
```

Çıktıyı satır satır okuyun:

- `t1` başarılı oldu; veri normal bir sonuç olarak geri gider.
- `t2` başarısız oldu. Döngü çökmez; nedeni `is_error` ile döndürür, böylece model kendini düzeltebilir ya da kullanıcıya söyleyebilir.
- `t3` veriyi değiştirecekti ve `approve` fonksiyonu hayır dedi. Hiçbir şey iptal edilmedi; sondaki `assert` bunu kontrol eder.
- `t4` listede yok. Yalnızca kaydettiğiniz adlar çalışabilir.

Bu, döngüyü ve korumalarını test eder; herhangi bir modelin muhakemesini değil. Gerçek bir API kullanmak için `lambda` yerine `messages` ile araç tanımlarınızı gönderen ve yanıtın `content` ile `stop_reason` alanlarını döndüren bir fonksiyon koyun. Örnek, ilk bloğu nihai metin olarak okur ve yalnızca `LookupError` hatasını ele alır; gerçek kod metin bloklarını aramalı, diğer durma nedenlerini ele almalı ve fonksiyonlarınızın gerçekten fırlatabileceği hataları yakalamalıdır.

## Gerçek bir şeye dokunmasına izin vermeden önceki kurallar

Şema, modele ne göndereceğini söyler. Kodunuz yine de kontrol etmek zorundadır.

- **Adlar için izin listesi kullanın.** Fonksiyonu bir sözlükte arayın. Modelin seçtiği bir dizeyi asla `eval`'e, bir modül üzerinde `getattr`'a ya da kabuğa geçirmeyin.
- **Argümanları doğrulayın.** Türleri, aralıkları ve sahipliği kontrol edin. Biçimi doğru bir sipariş kimliği başka bir müşteriye ait olabilir.
- **Kimliği modelden değil oturumdan alın.** Kullanıcı kimliği giriş sisteminizden gelmeli, asla bir araç argümanından değil.
- **Yazma işlemlerini onaya bağlayın.** Silme, ödeme ve gönderme için insan onayı ya da kodda katı bir kural gerekir.
- **Turlara üst sınır koyun.** Örnek beş turdan sonra durur. Sınır olmazsa kafası karışmış bir döngü harcamayı sürdürür.
- **Sonuçları küçük tutun.** Tüm veritabanı satırını değil, modelin ihtiyaç duyduğu alanları döndürün.

Araç sonuçları çoğu zaman e-posta veya web sayfası gibi dışarıdan gelen metin taşır. Anthropic'in önerisi, bu içeriği güvenilmez saymaktır, çünkü modele yönelik talimatlar içerebilir. Başkalarının metnini okuyan bir aracı eylem yapabilen bir araca bağlamadan önce [prompt injection korumasını](@guide:prompt-injection) okuyun.

Tasarım sorularının yazdırılabilir bir sürümü için [ajan tasarımı kontrol listesine](@res:agents) bakın.

## Ne zaman kullanmamalısınız?

Programınız hangi fonksiyonu çağıracağını zaten biliyorsa onu çağırın. "Siparişi getir, sonra özetle" gibi sabit bir adım modelin karar vermesini gerektirmez: sorguyu kendiniz çalıştırın ve sonucu isteme koyun. Test etmesi daha ucuzdur ve daha az şekilde bozulur.

Araç kullanımı, seçim kişinin yazdığına bağlı olduğunda yerini hak eder. Aynı araçları birkaç yapay zeka uygulaması arasında paylaşmak istiyorsanız, onları sunmaya yönelik bir protokol olan [MCP](@guide:mcp)'ye bakın.

## Derine inin

**Tanımlar token harcar.** Adlar, açıklamalar ve şemalar girdi olarak gönderilir; çağrı ve sonuç blokları da öyle. [Token nedir](@guide:tokens) rehberine bakın ve geçmişi yeniden gönderen bir döngünün nasıl büyüdüğünü görmek için [ajan maliyeti hesaplayıcısını](/tr/apps/agent-cost-estimator/) kullanın.

**Çok fazla araç, doğru seçimi zorlaştırır.** OpenAI, esnek bir kılavuz olarak bir turun başında 20'den az fonksiyonun kullanılabilir tutulmasını önerir. Gemini'nin sayfası, aday sayısı arttıkça seçim doğruluğunun düştüğünü söyler. Birbirine çok benzeyenleri birleştirin ve nadir araçları yalnızca gerektiğinde yükleyin.

**Katı şemalar.** Claude ve OpenAI ikisi de `strict: true` sunar. OpenAI'da katı mod, her nesnede `additionalProperties: false` ve her özelliğin `required` içinde listelenmesini ister; isteğe bağlı bir değer `null`'a izin verilerek ifade edilir. Katı mod biçimi kısıtlar, değerlerin mantıklı olup olmadığını değil. Elle hata ayıklarken argümanlar bozuk bir dize olarak gelirse [JSON onarıcı](/tr/apps/llm-json-fixer/) nedenini görmenize yardımcı olabilir.

**Seçimi denetlemek.** Her API'de yazılışları farklı bir `tool_choice` ayarı vardır: otomatik, zorunlu ya da hiçbiri. Anthropic bazı modellerin zorunlu araç kullanımını reddettiğini belgeler; buna güvenmeden önce kontrol edin.

**Paralel çağrılar.** Tek bir yanıt birkaç çağrı içerebilir. Hepsini ele alın. İsterseniz okumaları birlikte çalıştırın, ancak yazmaları paralel çalıştırmadan önce sırayı düşünün.

**Yeniden denemeler.** Model API'si bir döngünün ortasında bir isteği reddedebilir. Daha önce çalışmış araçları değil, API isteğini yeniden deneyin; bkz. [429 hız sınırlarını ele alma](@guide:rate-limit-429). Yazma araçlarında hangi çağrı kimliklerini yürüttüğünüzü kaydedin ki yeniden başlatma onları tekrarlamasın.

**Ölçün.** Beklediğiniz araç ve argümanlarla bir soru listesi tutun; hiçbir aracın çağrılmaması gereken soruları da ekleyin. [Yeni başlayanlar için LLM değerlendirmesinde](@guide:llm-eval) olduğu gibi, açıklamalarda veya modellerde her değişiklikten sonra yeniden çalıştırın.

## Sık sorulan sorular

### Model kodumu çalıştırır mı?

Sizin tanımladığınız araçlar için hayır. Bir istek döndürür ve uygulamanız çalıştırır. Sağlayıcının sunduğu sunucu araçları istisnadır: sağlayıcının altyapısında çalışırlar.

### Function calling ile ajan aynı şey mi?

Hayır. Tek bir çağrı ve tek bir yanıt function calling'dir. Bir ajan genellikle döngüyü tekrarlar ve bir hedefe ya da sınıra ulaşana kadar sonraki adımı önceki sonuçlara göre seçer.

### Bir araç başarısız olduğunda ne döndürmeliyim?

Hangi kimliğin bulunamadığı gibi kısa ve belirli bir hata döndürün. Claude API'de `is_error` değerini true yapın. Yığın izlerini veya gizli bilgileri eklemeyin.

### API araç sonucumu neden reddediyor?

Claude API'de yaygın nedenler; çağrılardan biri için sonucun eksik olması, çağrı ile sonuç arasına başka bir mesaj konması veya sonuç bloklarından önce metin yerleştirilmesidir.

### Model argüman değerleri uydurabilir mi?

Evet. Anthropic, istekte zorunlu bir değer eksik olduğunda modelin onu tahmin edebileceğini belirtir. Doğrulayın ve önemli olduğunda kullanıcıya sorun.
