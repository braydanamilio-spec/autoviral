---
id: structured-output
title: LLM से भरोसेमंद JSON कैसे पाएँ
description: स्कीमा से बँधा structured output इस्तेमाल करें, फिर कोड में जाँचें। चलने वाला Python वैलिडेटर, दोबारा कोशिश और संभालने लायक़ विफलताएँ।
order: 204
category: prompting
tags: structured output|JSON|प्रॉम्प्ट लिखना
tagkeys: structured-output|json|prompting
flow: स्कीमा तय करें>structured output लें>stop reason जाँचें>कोड में सत्यापन>त्रुटि के साथ दोबारा कोशिश
glance: सबसे अच्छा विकल्प=API द्वारा लागू स्कीमा|फिर भी ज़रूरी=आपके कोड में जाँच|नज़र रखें=इनकार और कटे जवाब
anchors: LLM structured output|LLM से JSON पाना|JSON schema LLM|AI से JSON लौटवाना
sources: Claude: structured outputs|https://platform.claude.com/docs/en/build-with-claude/structured-outputs;;OpenAI: structured outputs|https://developers.openai.com/api/docs/guides/structured-outputs;;Gemini API: structured output|https://aistudio.google.com/docs/structured-output;;Python: json module|https://docs.python.org/3/library/json.html
related: prompts, system-prompts, system-vs-user-prompt, ai-regex, agents, prompt-injection
level: मध्यम
value: परखा हुआ stdlib वैलिडेटर और दोबारा कोशिश वाला लूप, जो वे इनपुट ठुकराता है जिन्हें Python डिफ़ॉल्ट रूप से मान लेता है, साथ में लक्षण से हल वाली तालिका।
format: troubleshooting
opening: answer-first
date: 2027-01-06
publish_at: 2027-01-06T04:00
verified: 2026-12-05
code_test: run
approved: 2026-12-05 owner standing rule 2026-12-04: web articles publish when QA passes; translation reviewed by a separate AI agent (owner decision 2026-12-05 relayed by coordinating session: no native review)
---

LLM से भरोसेमंद JSON पाने के लिए तीन काम करें। पहला, अपने प्रदाता का **structured output** फ़ीचर JSON Schema के साथ इस्तेमाल करें, सिर्फ़ "JSON में जवाब दो" वाक्य नहीं। दूसरा, जाँचें कि जवाब रुका क्यों। तीसरा, **नतीजे को अपने कोड में सत्यापित करें** और सीमित बार दोबारा कोशिश करें, सटीक त्रुटि वापस भेजकर। स्कीमा जवाब का आकार तय करता है। वह यह साबित नहीं करता कि मान सही हैं।

## "कृपया JSON लौटाएँ" क्यों टूटता है

प्रॉम्प्ट एक अनुरोध है, बंधन नहीं। जवाब चैट विंडो में ठीक दिखे और फिर भी आपका पार्सर गिरा दे, ऐसा हो सकता है। आम लक्षण और हल:

| लक्षण | संभावित कारण | हल |
| --- | --- | --- |
| JSON से पहले टेक्स्ट | मॉडल बातूनी हो रहा है | structured output; वरना ठुकराएँ और दोबारा कोशिश करें |
| code fence में लिपटा JSON | चैट फ़ॉर्मैटिंग की आदत | बाहर की एक fence हटाएँ, और कुछ नहीं |
| बीच में ही ख़त्म | आउटपुट टोकन सीमा | stop reason जाँचें, सीमा बढ़ाएँ |
| संख्या स्ट्रिंग बनकर आती है | प्रकार कभी बताया ही नहीं | स्कीमा में प्रकार रखें और जाँचें |
| गढ़ी हुई श्रेणी | खुला फ़ील्ड | `enum` इस्तेमाल करें |
| आकार सही, मान ग़लत | मॉडल ने अंदाज़ा लगाया | कारोबारी जाँच, इंसानी समीक्षा |

शुरू की पंक्तियाँ फ़ॉर्मैट की समस्याएँ हैं। आख़िरी पंक्ति [हैलुसिनेशन](@guide:hallucination) की समस्या है, और कोई पार्सर उसे हल नहीं कर सकता।

## नियंत्रण के तीन स्तर

**स्तर 1: सिर्फ़ प्रॉम्प्ट।** फ़ील्ड बताएँ, एक उदाहरण दें, और कहें कि सिर्फ़ ऑब्जेक्ट लौटाए। यह कहीं भी चलता है, चैट ऐप में भी, पर कोई गारंटी नहीं देता। [साफ़ प्रॉम्प्ट लिखना](@guide:prompts) मदद करता है, और [Prompt Builder](/hi/apps/prompt-builder/) निर्देश का मसौदा बनाने की जगह है।

**स्तर 2: JSON mode.** कुछ API ऐसा मोड देती हैं जो आपका स्कीमा लागू किए बिना वैध JSON बनाता है। [OpenAI की गाइड](https://developers.openai.com/api/docs/guides/structured-outputs) यह रेखा खींचती है: JSON mode और Structured Outputs दोनों वैध JSON देते हैं, पर सिर्फ़ बाद वाला आपके स्कीमा का पालन करता है, और वह जहाँ भी संभव हो Structured Outputs की सलाह देती है।

**स्तर 3: स्कीमा से बँधा आउटपुट।** आप अनुरोध के साथ JSON Schema भेजते हैं। यही डिफ़ॉल्ट चुनाव होना चाहिए।

## हर प्रदाता इसे क्या कहता है

नीचे के नाम 2026-12-05 को आधिकारिक पेजों से पढ़े गए। ये बदलते हैं, इसलिए कॉपी करने से पहले पेज खोलें।

| प्रदाता | स्कीमा कहाँ जाता है | जानने लायक़ |
| --- | --- | --- |
| [Claude API](https://platform.claude.com/docs/en/build-with-claude/structured-outputs) | `output_config.format`, type `json_schema` | ऑब्जेक्ट को `additionalProperties: false` चाहिए; कच्चे स्कीमा में संख्या और स्ट्रिंग लंबाई की सीमाएँ समर्थित नहीं |
| [OpenAI](https://developers.openai.com/api/docs/guides/structured-outputs) | `text.format`, type `json_schema`, `strict: true` | इनकार और अधूरे जवाब अलग से संभालने होंगे |
| [Gemini API](https://aistudio.google.com/docs/structured-output) | `response_format` के साथ `mime_type: application/json` और `schema` | JSON Schema का सिर्फ़ एक हिस्सा; कुछ keyword लागू नहीं होते |

हर प्रदाता JSON Schema का एक **उपसमूह** समर्थन करता है, और ये उपसमूह अलग-अलग हैं। Claude API में SDK हेल्पर असमर्थित बंधनों को भेजी जाने वाली चीज़ से हटा सकते हैं और फिर भी मूल बंधनों को जाँच सकते हैं; कच्चे स्कीमा में असमर्थित फ़ीचर 400 त्रुटि देता है।

अगर मॉडल को आपको जवाब देने के बजाय आपका फ़ंक्शन बुलाना है, तो tool calling इस्तेमाल करें। [AI agent](@guide:agents) और [MCP](@guide:mcp) सेटअप में आम तौर पर यही मामला होता है।

## ऐसा स्कीमा बनाएँ जिसे मॉडल भर सके

- फ़ील्ड के नाम उनके अर्थ पर रखें: `delivery_date`, `d1` नहीं।
- बंद विकल्पों के लिए `enum` लें। `other` या `unknown` मान जोड़ें ताकि मॉडल झूठ बोलने पर मजबूर न हो।
- जो जानकारी इनपुट में न हो सकती है उसके लिए `null` की अनुमति दें।
- नेस्टिंग उथली रखें। Gemini का पेज चेताता है कि बहुत बड़े या गहरे नेस्टेड स्कीमा ठुकराए जा सकते हैं।
- जहाँ फ़ील्ड अस्पष्ट हो वहाँ `description` टेक्स्ट जोड़ें।

काम के नियम system prompt में रखें और आकार स्कीमा में। एक ही फ़ील्ड के दो अलग विवरण न बनाए रखें।

## सत्यापन और दोबारा कोशिश (चलने वाला)

इस स्क्रिप्ट को सिर्फ़ Python 3.9 या बाद का संस्करण चाहिए। न नेटवर्क, न key। एक नक़ली मॉडल तीन तय जवाब लौटाता है: एक बातचीत वाला, एक ग़लत प्रकार वाला, एक fence में पर सही।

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

इसे `check_json.py` के नाम से सेव करें और `python3 check_json.py` चलाएँ। 2026-12-05 को हमारी रन का आउटपुट:

```text
attempt 1 rejected: Expecting value: line 1 column 1 (char 0)
attempt 2 rejected: quantity must be an integer >= 1
accepted on attempt 3 {'name': 'keyboard', 'priority': 'high', 'quantity': 2, 'price': 19.5}
all 9 bad inputs rejected
```

यह वैलिडेटर और लूप को परखता है, किसी मॉडल को नहीं। असल इस्तेमाल के लिए lambda की जगह ऐसा फ़ंक्शन रखें जो आपके प्रदाता को बुलाए और `(text, stop_reason)` लौटाए। कारण वाली स्ट्रिंग `refusal` और `max_tokens` वही हैं जो Claude इस्तेमाल करता है; दूसरे प्रदाताओं के मान इन पर मैप करें।

कटे जवाब पर उसी सीमा के साथ दोबारा कोशिश शायद फिर विफल होगी। अपने `ask` फ़ंक्शन के अंदर आउटपुट सीमा बढ़ाएँ। सीमाएँ कैसे गिनी जाती हैं, इसके लिए [टोकन क्या हैं](@guide:tokens) देखें।

## वे जाल जो स्कीमा के बाद भी बचते हैं

**इनकार और कटना।** [Anthropic का पेज](https://platform.claude.com/docs/en/build-with-claude/structured-outputs) कहता है कि इनकार status 200 और `stop_reason: "refusal"` के साथ लौटता है, और टेक्स्ट स्कीमा से मेल न भी खाए। `max_tokens` पर रुकना उसे अधूरा छोड़ सकता है। OpenAI एक `refusal` फ़ील्ड और `incomplete` status बताता है।

**enum के बड़े-छोटे अक्षर।** वही Claude पेज कहता है कि `enum` और `const` स्ट्रिंग के बड़े-छोटे अक्षरों की गारंटी नहीं है। वहाँ case अनदेखा करके मिलाएँ, फिर अपने मानक मान पर मैप करें। ऊपर का नमूना जान-बूझकर सख़्त है।

**Python ढीला है।** [json module के दस्तावेज़](https://docs.python.org/3/library/json.html) के अनुसार `json.loads` `NaN` और `Infinity` स्वीकार करता है, और दोहराई गई key का सिर्फ़ आख़िरी मान रखता है। स्क्रिप्ट के दो hook दोनों को ठुकराते हैं। `1e999` जैसा विशाल literal फिर भी infinity बनकर पार्स होता है, और 400 अंकों का पूर्णांक स्वीकार हो जाता है पर float में बदलने के लिए बहुत बड़ा है, इसलिए `price` पर ऊपरी सीमा है (अपनी रखें)।

**Python में `True` पूर्णांक है।** `isinstance(True, int)` सच होता है, इसलिए स्क्रिप्ट `type(...) is int` इस्तेमाल करती है।

**अविश्वसनीय इनपुट।** किसी ईमेल से निकाला गया वैध JSON भी हमलावर के मान ला सकता है। उस पर अपने आप कार्रवाई से पहले [prompt injection से बचाव](@guide:prompt-injection) पढ़ें।

## यह सलाह कब नहीं बैठती

अगर जवाब कोई इंसान पढ़ेगा, तो सादा टेक्स्ट आम तौर पर बेहतर है। अगर आउटपुट लंबा गद्य है, तो सब कुछ एक JSON स्ट्रिंग में ठूँसने से escaping का जोखिम बढ़ता है और फ़ायदा कम। और अगर कोई नियम या regular expression फ़ील्ड को हूबहू निकाल सकता है, तो शायद आपको मॉडल की ज़रूरत ही न हो।

## गहराई में

Constrained decoding यह सीमित करती है कि मॉडल कौन से टोकन बना सकता है, ताकि आउटपुट आपके स्कीमा से बनी grammar में फ़िट हो। Anthropic वे नतीजे दर्ज करता है जिनकी योजना बनानी चाहिए: किसी स्कीमा के पहले इस्तेमाल पर compile latency जुड़ती है, compile हुई grammar आख़िरी इस्तेमाल से 24 घंटे तक cache रहती है, और जटिल स्कीमा 400 त्रुटि के साथ ठुकराए जा सकते हैं। वैकल्पिक फ़ील्ड और union type जटिलता बढ़ाते हैं।

क्रम भी मायने रख सकता है। Claude API में ज़रूरी property पहले निकलती हैं, फिर वैकल्पिक। अपने पार्सर में key के क्रम पर निर्भर न रहें।

JSON schema खुद आपके संदेशों से अलग cache हो सकता है, इसलिए property के नामों या enum मानों में निजी या गोपनीय डेटा न रखें।

आख़िर में, अपने डेटा पर मापें। असली इनपुट और अपेक्षित आउटपुट की फ़ाइल रखें, हर प्रॉम्प्ट, स्कीमा या मॉडल बदलाव के बाद उसे चलाएँ, और दो संख्याएँ अलग-अलग गिनें: वे जवाब जो सत्यापन में विफल हुए, और वे जो पास हुए पर ग़लत हैं।

## अक्सर पूछे जाने वाले सवाल

### क्या structured output सही जवाब की गारंटी देता है?

नहीं। यह आकार को बाँधता है। Gemini का दस्तावेज़ भी सलाह देता है कि अपने एप्लिकेशन में मान हमेशा जाँचें।

### क्या API के बिना चैट ऐप से JSON मिल सकता है?

फ़ील्ड सूची और उदाहरण देकर माँग सकते हैं। नतीजे को असत्यापित मानें और इस्तेमाल से पहले पार्सर से गुज़ारें।

### क्या मेरा कोड टूटा JSON अपने आप ठीक करे?

सावधान रहें। बाहर की एक code fence हटाना कम जोखिम वाला है। गायब कोष्ठकों का अंदाज़ा लगाना कटे जवाब को पूरा दिखने वाले ग़लत डेटा में बदल सकता है। इसके बजाय दोबारा कोशिश करें।

### कितनी बार दोबारा कोशिश करने दूँ?

एक छोटी तय संख्या चुनें; नमूना तीन बार करता है। फिर भी विफल हो, तो इनपुट को log करें और किसी इंसान को भेजें, क्योंकि शायद स्कीमा या प्रॉम्प्ट पर काम चाहिए।
