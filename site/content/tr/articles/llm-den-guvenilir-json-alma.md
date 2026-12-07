---
id: structured-output
title: Bir LLM'den Güvenilir JSON Nasıl Alınır?
description: Şema kısıtlı yapılandırılmış çıktı kullanın, kodda doğrulayın. Yeniden denemeli, çalıştırılabilir bir Python doğrulayıcı ve hata durumları.
order: 204
category: prompting
tags: yapılandırılmış çıktı|JSON|istem yazımı
tagkeys: structured-output|json|prompting
flow: Şema tanımlayın>Yapılandırılmış çıktı kullanın>Durma nedenine bakın>Kodda doğrulayın>Hatayla yeniden deneyin
glance: En iyi seçenek=API'nin zorladığı şema|Yine gerekli=kodunuzdaki kontroller|Dikkat=retler ve yarıda kesilmeler
anchors: LLM yapılandırılmış çıktı|LLM'den JSON alma|JSON schema LLM|yapay zekadan JSON döndürme
sources: Claude: structured outputs|https://platform.claude.com/docs/en/build-with-claude/structured-outputs;;OpenAI: structured outputs|https://developers.openai.com/api/docs/guides/structured-outputs;;Gemini API: structured output|https://aistudio.google.com/docs/structured-output;;Python: json module|https://docs.python.org/3/library/json.html
related: prompts, system-prompts, system-vs-user-prompt, ai-regex, agents, prompt-injection
level: Orta düzey
value: Python'un varsayılan olarak kabul ettiği girdileri reddeden, test edilmiş bir standart kütüphane doğrulayıcısı ve yeniden deneme döngüsü, ayrıca belirtiden çözüme giden bir tablo.
format: troubleshooting
opening: answer-first
date: 2027-01-11
publish_at: 2027-01-11T06:00
verified: 2026-12-05
code_test: run
approved: 2026-12-05 owner standing rule 2026-12-04: web articles publish when QA passes; translation reviewed by a separate AI agent (owner decision 2026-12-05 relayed by coordinating session: no native review)
---

Bir LLM'den güvenilir JSON almak için üç şey yapın. Birincisi, yalnızca "JSON olarak yanıtla" cümlesini değil, sağlayıcınızın JSON Schema ile çalışan **yapılandırılmış çıktı** özelliğini kullanın. İkincisi, yanıtın neden durduğunu kontrol edin. Üçüncüsü, **sonucu kendi kodunuzda doğrulayın** ve tam hata iletisini geri göndererek sınırlı sayıda yeniden deneyin. Şema yanıtın biçimini sabitler. Değerlerin doğru olduğunu kanıtlamaz.

## "Lütfen JSON döndür" neden bozulur

İstem bir ricadır, kısıt değil. Yanıt sohbet penceresinde düzgün görünebilir ve yine de ayrıştırıcınızı çökertebilir. Tipik belirtiler ve çözümler:

| Belirti | Olası neden | Çözüm |
| --- | --- | --- |
| JSON'dan önce metin | Model sohbet ediyor | Yapılandırılmış çıktı; yoksa reddedip yeniden deneyin |
| Kod bloğu içine sarılmış JSON | Sohbet biçimlendirme alışkanlığı | Dıştaki tek bloğu sökün, fazlasını değil |
| Ortada bitiyor | Çıktı token sınırı | Durma nedenine bakın, sınırı yükseltin |
| Sayı metin olarak geliyor | Tür hiç belirtilmedi | Türleri şemaya yazın, kontrol edin |
| Uydurulmuş kategori | Açık uçlu alan | `enum` kullanın |
| Geçerli biçim, yanlış değer | Model tahmin etti | İş kuralı kontrolleri, insan incelemesi |

İlk satırlar biçim sorunudur. Sonuncusu bir [halüsinasyon](@guide:hallucination) sorunudur ve hiçbir ayrıştırıcı onu çözemez.

## Üç denetim düzeyi

**1. düzey: yalnızca istem.** Alanları anlatın, bir örnek verin ve yalnızca nesneyi döndürmesini söyleyin. Sohbet uygulaması dahil her yerde işler ama hiçbir garanti vermez. [Daha net istem yazmak](@guide:prompts) yardımcı olur; [Prompt Builder](/tr/apps/prompt-builder/) de talimatı taslaklayabileceğiniz bir yerdir.

**2. düzey: JSON modu.** Bazı API'ler, şemanızı zorlamadan geçerli JSON üreten bir mod sunar. [OpenAI rehberi](https://developers.openai.com/api/docs/guides/structured-outputs) bu çizgiyi çeker: hem JSON modu hem Structured Outputs geçerli JSON verir, ama yalnızca ikincisi şemanıza uyar ve rehber mümkün olan her yerde Structured Outputs kullanmayı önerir.

**3. düzey: şema kısıtlı çıktı.** İstekle birlikte bir JSON Schema gönderirsiniz. Varsayılan olarak başvurmanız gereken budur.

## Her sağlayıcı buna ne diyor

Aşağıdaki adlar 2026-12-05'te resmi sayfalardan okundu. Değişirler; kopyalamadan önce sayfayı açın.

| Sağlayıcı | Şema nereye yazılır | Bilmeye değer |
| --- | --- | --- |
| [Claude API](https://platform.claude.com/docs/en/build-with-claude/structured-outputs) | `output_config.format`, tür `json_schema` | Nesneler `additionalProperties: false` ister; ham şemada sayısal ve metin uzunluğu sınırları desteklenmez |
| [OpenAI](https://developers.openai.com/api/docs/guides/structured-outputs) | `text.format`, tür `json_schema`, `strict: true` | Retler ve tamamlanmamış yanıtlar ayrıca ele alınmalıdır |
| [Gemini API](https://aistudio.google.com/docs/structured-output) | `mime_type: application/json` ve `schema` içeren `response_format` | JSON Schema'nın yalnızca bir alt kümesi; bazı anahtar sözcükler zorlanmaz |

Her biri JSON Schema'nın bir **alt kümesini** destekler ve alt kümeler farklıdır. Claude API'de SDK yardımcıları desteklenmeyen kısıtları gönderilen içerikten çıkarıp özgün kısıtları yine de doğrulayabilir; ham şemada desteklenmeyen bir özellik 400 hatası döndürür.

Modelin size yanıt vermek yerine fonksiyonunuzu çağırması gerekiyorsa araç çağırmayı (tool calling) kullanın. [Yapay zeka ajanı](@guide:agents) ve [MCP](@guide:mcp) kurulumlarında olağan durum budur.

## Modelin doldurabileceği bir şema tasarlayın

- Alanları anlamlarına göre adlandırın: `d1` değil, `delivery_date`.
- Kapalı seçenekler için `enum` kullanın. Model yalan söylemek zorunda kalmasın diye bir `other` ya da `unknown` değeri ekleyin.
- Girdide bulunmayabilecek bilgiler için `null` izni verin.
- İç içe yapıyı sığ tutun. Gemini sayfası çok büyük ya da derin iç içe şemaların reddedilebileceği konusunda uyarır.
- Bir alan belirsizse `description` metni ekleyin.

Görev kurallarını sistem isteminize, biçimi şemaya koyun. Aynı alanların iki farklı açıklamasını sürdürmeyin.

## Doğrulayın ve yeniden deneyin (çalıştırılabilir)

Bu betik yalnızca Python 3.9 veya üstünü gerektirir. Ağ ve anahtar kullanmaz. Sahte bir model üç sabit yanıt döndürür: biri gevezelikli, biri yanlış türde, biri kod bloğuna sarılmış ama doğru.

```python
import json

SCHEMA = {"name": str, "priority": ("low", "medium", "high"), "quantity": int, "price": float}

def no_duplicates(pairs):
    keys = [k for k, _ in pairs]
    if len(keys) != len(set(keys)):
        raise ValueError("duplicate key")
    return dict(pairs)

def no_constants(name):
    raise ValueError("not valid JSON: " + name)

def parse(text):
    text = text.strip()
    fence = "`" * 3
    if text.startswith(fence) and text.endswith(fence):
        text = text[3:-3].removeprefix("json").strip()
    try:
        data = json.loads(text, object_pairs_hook=no_duplicates, parse_constant=no_constants)
    except RecursionError:
        raise ValueError("nested too deeply")
    if not isinstance(data, dict):
        raise ValueError("top level must be an object")
    if set(data) != set(SCHEMA):
        raise ValueError("missing or extra keys: " + ", ".join(sorted(set(data) ^ set(SCHEMA))))
    if not isinstance(data["name"], str) or not data["name"].strip():
        raise ValueError("name must be a non-empty string")
    if data["priority"] not in SCHEMA["priority"]:
        raise ValueError("priority must be low, medium or high")
    if type(data["quantity"]) is not int or data["quantity"] < 1:
        raise ValueError("quantity must be an integer >= 1")
    price = data["price"]
    if type(price) not in (int, float) or not 0 <= price <= 1e9:
        raise ValueError("price must be a number from 0 to 1e9")
    return data

def get_json(ask, prompt, max_tries=3):
    message = prompt
    for attempt in range(1, max_tries + 1):
        reply, stop = ask(message)
        if stop == "refusal":
            raise RuntimeError("model refused")
        try:
            if stop == "max_tokens":
                raise ValueError("reply was cut off")
            return parse(reply), attempt
        except ValueError as error:
            print(f"attempt {attempt} rejected: {error}")
            message = f"{prompt}\nYour last reply was rejected: {error}. Return only the JSON object."
    raise RuntimeError("no valid JSON after retries")

# A fake model with fixed replies, so the run is repeatable and offline.
good = '{"name": "keyboard", "priority": "high", "quantity": 2, "price": 19.5}'
fence = "`" * 3
replies = iter([
    ("Sure! Here is your JSON: " + good, "end_turn"),
    (good.replace("2,", '"2",'), "end_turn"),
    (fence + "json\n" + good + "\n" + fence, "end_turn"),
])
data, attempts = get_json(lambda message: next(replies), "Extract the order as JSON.")
print("accepted on attempt", attempts, data)

assert attempts == 3 and data["quantity"] == 2
bad = [
    good[:-10],
    good.replace("19.5", "NaN"),
    good.replace("19.5", "1e999"),
    good.replace("19.5", "1" + "0" * 400),
    "[" * 100000,
    good.replace('"quantity": 2', '"quantity": true'),
    good.replace('"name"', '"price": 1, "name"'),
    good.replace("high", "urgent"),
    "[" + good + "]",
]
for text in bad:
    try:
        parse(text)
    except ValueError:
        continue
    raise AssertionError("should have been rejected: " + text)
print("all", len(bad), "bad inputs rejected")
```

`check_json.py` olarak kaydedin ve `python3 check_json.py` çalıştırın. 2026-12-05'teki çalıştırmamızın çıktısı:

```text
attempt 1 rejected: Expecting value: line 1 column 1 (char 0)
attempt 2 rejected: quantity must be an integer >= 1
accepted on attempt 3 {'name': 'keyboard', 'priority': 'high', 'quantity': 2, 'price': 19.5}
all 9 bad inputs rejected
```

Bu, herhangi bir modeli değil doğrulayıcıyı ve döngüyü test eder. Gerçekten kullanmak için lambda yerine sağlayıcınızı çağıran ve `(text, stop_reason)` döndüren bir fonksiyon koyun. `refusal` ve `max_tokens` neden dizeleri Claude'un kullandıklarıdır; diğer sağlayıcıların değerlerini bunlara eşleyin.

Yarıda kesilen bir yanıtta aynı sınırla yeniden denemek büyük olasılıkla yine başarısız olur. Çıktı sınırını `ask` fonksiyonunuzun içinde yükseltin. Sınırların nasıl sayıldığını görmek için [token nedir](@guide:tokens) yazısına bakın.

## Şemaya rağmen kalan tuzaklar

**Retler ve kesilmeler.** [Anthropic'in sayfası](https://platform.claude.com/docs/en/build-with-claude/structured-outputs), bir reddin `stop_reason: "refusal"` ile 200 durum kodu döndürdüğünü ve metnin şemaya uymayabileceğini söyler. `max_tokens` ile duran yanıt eksik kalabilir. OpenAI bir `refusal` alanı ve `incomplete` durumu tanımlar.

**Enum büyük-küçük harfi.** Aynı Claude sayfası, `enum` ve `const` dizelerinin harf büyüklüğünün garanti edilmediğini söyler. Orada büyük-küçük harfe duyarsız karşılaştırın, sonra kendi standart değerinize eşleyin. Yukarıdaki örnek bilerek katıdır.

**Python hoşgörülüdür.** [json modülü belgelerine](https://docs.python.org/3/library/json.html) göre `json.loads` `NaN` ve `Infinity` değerlerini kabul eder ve yinelenen bir anahtarın yalnızca son değerini tutar. Betikteki iki kanca ikisini de reddeder. `1e999` gibi devasa bir sabit yine sonsuz olarak ayrıştırılır; 400 basamaklı bir tamsayı kabul edilir ama float'a çevrilemeyecek kadar büyüktür; `price` için üst sınır bu yüzden vardır (kendinizinkini belirleyin).

**Python'da `True` bir tamsayıdır.** `isinstance(True, int)` doğrudur; bu yüzden betik `type(...) is int` kullanır.

**Güvenilmeyen girdi.** Bir e-postadan çıkarılan geçerli JSON yine de saldırganın değerlerini taşıyabilir. Üzerinde otomatik işlem yapmadan önce [prompt injection savunması](@guide:prompt-injection) yazısını okuyun.

## Bu ne zaman geçerli değil?

Yanıtı bir insan okuyacaksa düz metin genellikle daha iyidir. Çıktı uzun bir yazıysa hepsini tek bir JSON dizesine koymak kaçış karakteri riski ekler ve pek değer katmaz. Bir kural ya da düzenli ifade alanı tam olarak çıkarabiliyorsa bir modele hiç ihtiyacınız olmayabilir.

## Derine inin

Kısıtlı kod çözme (constrained decoding), modelin üretebileceği token'ları sınırlar; böylece çıktı şemanızdan oluşturulan bir dilbilgisine uyar. Anthropic planlamaya değer sonuçları belgeler: bir şemanın ilk kullanımı derleme gecikmesi ekler, derlenen dilbilgileri son kullanımdan itibaren 24 saat önbellekte tutulur ve karmaşık şemalar 400 hatasıyla reddedilebilir. İsteğe bağlı alanlar ve birleşim türleri karmaşıklık ekler.

Sıra da önemli olabilir. Claude API'de önce zorunlu özellikler, sonra isteğe bağlı olanlar üretilir. Ayrıştırıcınızda anahtar sırasına güvenmeyin.

JSON şemasının kendisi iletilerinizden ayrı olarak önbelleğe alınabilir; bu yüzden özellik adlarına ya da enum değerlerine kişisel veya gizli veri koymayın.

Son olarak kendi verinizde ölçün. Beklenen çıktılarıyla gerçek girdilerden oluşan bir dosya tutun, her istem, şema ya da model değişikliğinden sonra çalıştırın ve iki sayıyı ayrı ayrı sayın: doğrulamadan geçemeyen yanıtlar ile geçen ama yanlış olan yanıtlar.

## Sık sorulan sorular

### Yapılandırılmış çıktı doğru yanıtı garanti eder mi?

Hayır. Biçimi kısıtlar. Gemini belgeleri de değerleri uygulamanızda her zaman doğrulamanızı önerir.

### API olmadan bir sohbet uygulamasından JSON alabilir miyim?

Alan listesi ve örnekle isteyebilirsiniz. Sonucu doğrulanmamış sayın ve kullanmadan önce bir ayrıştırıcıdan geçirin.

### Kodum bozuk JSON'u otomatik onarmalı mı?

Dikkatli olun. Dıştaki tek bir kod bloğunu kaldırmak düşük risklidir. Eksik parantezleri tahmin etmek, kesilmiş bir yanıtı tam görünen yanlış veriye dönüştürebilir. Bunun yerine yeniden deneyin.

### Kaç yeniden denemeye izin vermeliyim?

Küçük ve sabit bir sayı seçin; örnek üç kullanıyor. Başarısız olmayı sürdürürse girdiyi kaydedip bir insana iletin, çünkü büyük olasılıkla şema ya da istem üzerinde çalışmak gerekiyor.
