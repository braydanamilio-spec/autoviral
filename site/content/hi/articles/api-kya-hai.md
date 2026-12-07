---
id: what-is-api
title: API क्या है? AI टूल इस्तेमाल करने वालों के लिए आसान गाइड
description: API से एक प्रोग्राम दूसरे से कुछ माँगता है। अनुरोध, key, स्टेटस कोड और खर्च समझें, साथ में ऑफ़लाइन चलने वाला Python डेमो देखें।
order: 228
category: basics
tags: API की बुनियाद|HTTP प्रोटोकॉल|AI टूल
tagkeys: api|http|ai-tools
flow: आपका प्रोग्राम>key के साथ अनुरोध>सर्वर जाँचता है>स्टेटस के साथ जवाब>आपका कोड उसे पढ़ता है
glance: API=प्रोग्रामों के बीच अनुबंध|अनुरोध=method, पता, header, body|Key=इसे पासवर्ड की तरह रखें
anchors: API क्या है|शुरुआती लोगों के लिए API|AI API key|API कैसे काम करता है
sources: MDN: API (glossary)|https://developer.mozilla.org/en-US/docs/Glossary/API;;MDN: Overview of HTTP|https://developer.mozilla.org/en-US/docs/Web/HTTP/Guides/Overview;;MDN: HTTP status codes|https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Status;;Claude API overview|https://platform.claude.com/docs/en/api/overview;;Claude Help Center: why the API is billed separately|https://support.claude.com/en/articles/9876003-i-have-a-paid-claude-subscription-pro-max-team-or-enterprise-plans-why-do-i-have-to-pay-separately-to-use-the-claude-api-and-console
related: api-key-safety, tokens, n8n-pricing-api-community, function-calling, automation
level: शुरुआती
value: AI टूल यूज़र के सामने आने वाले फ़ैसलों (चैट ऐप या API, key, बिलिंग) के ज़रिए API समझाता है, साथ में नौ विफलता-मामलों वाला ऑफ़लाइन अनुरोध और जवाब डेमो।
format: explainer-deep
opening: question
date: 2027-02-22
publish_at: 2027-02-22T04:00
verified: 2026-12-05
code_test: run
approved: 2026-12-05 owner standing rule 2026-12-04: web articles publish when QA passes; translation reviewed by a separate AI agent (owner decision 2026-12-05 relayed by coordinating session: no native review)
---

जब आपके पास पहले से काम करने वाला चैट अकाउंट है, तो कोई टूल आपसे "API key" पेस्ट करने को क्यों कहता है? क्योंकि ये दो अलग दरवाज़े हैं। **API** (application programming interface) सॉफ़्टवेयर का दरवाज़ा है: नियमों का एक समूह जिससे एक प्रोग्राम दूसरे प्रोग्राम से कुछ माँगता है और एक अनुमान के लायक जवाब पाता है। चैट विंडो इंसानों का दरवाज़ा है। Key सेवा को बताती है कि सॉफ़्टवेयर वाले दरवाज़े पर कौन-सा अकाउंट दस्तक दे रहा है।

व्यवहार में, AI API इस्तेमाल करने का मतलब है कि आपका प्रोग्राम वेब पर एक **अनुरोध** भेजता है, सेवा key जाँचती है, काम करती है और स्टेटस कोड तथा डेटा के साथ **जवाब (response)** लौटाती है। इस गाइड का बाकी हिस्सा इसी वाक्य को खोलकर समझाता है।

## बिना तकनीकी भाषा के मूल विचार

[MDN की शब्दावली](https://developer.mozilla.org/en-US/docs/Glossary/API) API को किसी प्रोग्राम के भीतर की ऐसी सुविधाएँ और नियम बताती है जिनसे दूसरा सॉफ़्टवेयर उससे बातचीत कर सके, न कि कोई व्यक्ति स्क्रीन के ज़रिए। वह इसे एक सरल अनुबंध भी कहती है।

"अनुबंध" काम का शब्द है। सेवा देने वाला बताता है कि आप क्या माँग सकते हैं, किस रूप में, और बदले में क्या मिलेगा। अंदर काम कैसे होता है, यह जानना ज़रूरी नहीं। जब तक दोनों पक्ष अनुबंध निभाते हैं, सेवा देने वाला अपना अंदरूनी ढाँचा बदल सकता है और आपका प्रोग्राम चलता रहता है।

यह शब्द वेब सेवाओं से कहीं चौड़ा है। ब्राउज़र आपके कैमरे या लोकेशन के लिए API देता है। जब AI टूल "API" कहते हैं तो आम तौर पर मतलब **web API** होता है: अनुबंध को HTTP पर संदेश भेजकर इस्तेमाल किया जाता है, वही प्रोटोकॉल जिससे आपका ब्राउज़र पेज लोड करता है।

## चैट ऐप या API?

| सवाल | चैट ऐप | API |
| --- | --- | --- |
| इसे कौन चलाता है | आप, टाइप करके | आपका प्रोग्राम, या आपकी ओर से काम करने वाला टूल |
| आप क्या भेजते हैं | एक संदेश | संरचित डेटा, आम तौर पर JSON |
| वापस क्या आता है | स्क्रीन पर टेक्स्ट | डेटा जिसे आपका कोड पढ़ सके |
| आपकी पहचान किससे होती है | लॉगिन | key या access टोकन |
| किस काम के लिए अच्छा | सोचना, ड्राफ़्ट बनाना, एक बार के सवाल | एक ही काम बार-बार, सिस्टम जोड़ना |

यह मान न लें कि चैट सदस्यता में API का इस्तेमाल शामिल है। Claude के लिए [Anthropic का सहायता लेख](https://support.claude.com/en/articles/9876003-i-have-a-paid-claude-subscription-pro-max-team-or-enterprise-plans-why-do-i-have-to-pay-separately-to-use-the-claude-api-and-console) कहता है कि भुगतान वाले प्लान और Console अलग-अलग प्रोडक्ट हैं और API का बिल अलग बनता है; वह यह भी कहता है कि कुछ प्लान में मासिक API क्रेडिट शामिल हैं। दूसरे प्रदाता अपनी शर्तें तय करते हैं, इसलिए कुछ भी जोड़ने से पहले कीमत वाला पेज पढ़ें।

## अनुरोध के अंदर क्या होता है

[MDN का HTTP परिचय](https://developer.mozilla.org/en-US/docs/Web/HTTP/Guides/Overview) इसके हिस्से गिनाता है। रोज़मर्रा की भाषा में:

- **Method:** किस तरह की क्रिया। `GET` आम तौर पर कुछ पढ़ता है; `POST` प्रोसेस करने के लिए डेटा भेजता है।
- **पता (URL):** कौन-सी सेवा और कौन-सा फ़ंक्शन। हर फ़ंक्शन के पते को अक्सर endpoint कहते हैं।
- **Headers:** लिफ़ाफ़े पर लगे लेबल, जैसे आप कौन हैं और सामग्री किस format में है।
- **Body:** खुद सामग्री, जैसे आपका टेक्स्ट और सेटिंग्स, JSON में लिखी हुई।

अनुबंध का एक असली उदाहरण: [Claude API का परिचय](https://platform.claude.com/docs/en/api/overview) आधार पता `api.anthropic.com` देता है, संदेश भेजने के लिए `POST /v1/messages` बताता है, और उन headers के नाम देता है जो सीधे HTTP अनुरोध को चाहिए, जिनमें एक credential, `anthropic-version` और `content-type` शामिल हैं। आधिकारिक client लाइब्रेरी (SDK) इनमें से ज़्यादातर आपके लिए जोड़ देती हैं।

JSON बस नाम वाले खानों का टेक्स्ट है, जैसे `{"text": "hello"}`। अगर आप चाहते हैं कि मॉडल का जवाब खुद एक तय आकार में आए, तो वह अलग विषय है: [LLM से भरोसेमंद JSON](@guide:structured-output) देखें।

## वापस क्या आता है

जवाब (response) में एक **स्टेटस कोड**, headers और आम तौर पर body होती है। पहले कोड पढ़ें। ये अर्थ [MDN के स्टेटस कोड संदर्भ](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Status) के अनुसार हैं:

| कोड | अर्थ | आपकी पहली कार्रवाई |
| --- | --- | --- |
| 200 | अनुरोध सफल रहा | body पढ़ें |
| 400 | सर्वर बिगड़ा हुआ अनुरोध प्रोसेस नहीं करेगा | body और उसके खाने जाँचें |
| 401 | पहचान प्रमाणित नहीं हुई | जाँचें कि key मौजूद और सही है |
| 403 | पहचान हो गई, पर अनुमति नहीं | अकाउंट की अनुमतियाँ जाँचें |
| 404 | रिसोर्स नहीं मिला | पता जाँचें |
| 429 | एक अवधि में बहुत ज़्यादा अनुरोध | रफ़्तार घटाएँ; [429 त्रुटियाँ सँभालना](@guide:rate-limit-429) देखें |
| 500 | सर्वर में अप्रत्याशित दिक्कत आई | रुकें, फिर सीमित बार दोबारा कोशिश करें |

200 का मतलब है कि आदान-प्रदान काम कर गया। इसका मतलब यह नहीं कि AI का जवाब सच है। अहम दावे जाँचें, क्योंकि मॉडल [बातें गढ़ सकते हैं](@guide:hallucination)।

## ऑफ़लाइन आज़माएँ (चलाने योग्य)

इस स्क्रिप्ट को Python 3.9 या उससे नया चाहिए, न नेटवर्क न असली key। यह एक असली request object बनाती है पर कभी भेजती नहीं। `fake_server` नाम का फ़ंक्शन दूसरी तरफ़ का किरदार निभाता है और पहला वाक्य लौटाकर "सारांश" देता है। इसमें कोई AI नहीं है: मकसद अनुबंध को देखना है।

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

इसे `try_api.py` नाम से सहेजें और `python3 try_api.py` चलाएँ। 2026-12-05 को हमारे रन का आउटपुट:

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

एक बार में एक चीज़ बदलें और चलाने से पहले कोड का अनुमान लगाएँ। अगर कोई मामला बताए गए तरीके से व्यवहार करना बंद कर दे तो assertion स्क्रिप्ट को रोक देंगे। जाँच का क्रम देखें: पता, method, key, आकार, फिर सामग्री। असली सेवाएँ अपना क्रम और अपने कोड चुनती हैं, इसलिए उनके दस्तावेज़ मानें।

## Key, खर्च और सीमाएँ

API key ऐसे पासवर्ड की तरह है जो पैसे खर्च कर सकता है। इसे स्क्रीनशॉट, साझा दस्तावेज़, front-end कोड और Git से दूर रखें। [API key सुरक्षित रखने](@guide:api-key-safety) वाली हमारी गाइड बताती है कि इसे कहाँ रखें और लीक होने के बाद क्या करें।

AI API का बिल आम तौर पर प्रोसेस हुए टेक्स्ट की मात्रा पर बनता है, जिसे [टोकन](@guide:tokens) में गिनते हैं। [टोकन चीट-शीट](@res:tokens) अंदाज़ा लगाने में मदद करती है। प्रदाता यह भी सीमित करते हैं कि आप कितनी तेज़ी से कॉल कर सकते हैं और कुछ यह भी कि कितना खर्च कर सकते हैं; ऊपर लिंक किया Claude परिचय दोनों तरह की सीमाओं का ज़िक्र करता है।

अनुरोध में आप जो भी डालते हैं, वह आपके कंप्यूटर से बाहर जाता है। ग्राहक या निजी डेटा भेजने से पहले प्रदाता की डेटा शर्तें पढ़ें और [सुरक्षित AI इस्तेमाल की चेकलिस्ट](@res:safety) से गुज़रें।

## बिना कोड लिखे API से कहाँ सामना होता है

ऑटोमेशन टूल अपने APIs के ज़रिए ऐप्स जोड़ते हैं और अनुरोध को एक फ़ॉर्म के पीछे छिपा देते हैं। जब ऐसा टूल key माँगता है, तो वह आपके अकाउंट पर सेवा को कॉल करेगा। [AI ऑटोमेशन की शुरुआती गाइड](@guide:automation) दिखाती है कि चरण आपस में कैसे जुड़ते हैं।

AI मॉडल आपके प्रोग्राम से कोई फ़ंक्शन चलाने को भी कह सकते हैं, जो आगे किसी API को कॉल कर सकता है। यही [function calling](@guide:function-calling) है। और [MCP](@guide:mcp) AI ऐप्स को टूल और डेटा से जोड़ने का एक साझा प्रोटोकॉल है, ताकि हर कनेक्शन शून्य से न गढ़ना पड़े।

उलटी दिशा भी होती है। API में आपका प्रोग्राम पूछता है। [webhook](@guide:webhook) में कुछ होने पर दूसरी सेवा आपको कॉल करती है।

## कब API की ज़रूरत नहीं होती

अगर आप कोई काम महीने में कुछ ही बार करते हैं और हर जवाब खुद पढ़ते हैं, तो आम तौर पर चैट ऐप काफ़ी है। API के साथ सँभालने के लिए एक key, नज़र रखने के लिए एक बिल और निपटने के लिए त्रुटियाँ जुड़ जाती हैं। यह तब फ़ायदा देने लगता है जब एक ही आकार का इनपुट बार-बार आए, या नतीजा सीधे किसी दूसरे सिस्टम में जाना हो।

## गहराई में

कई web APIs को REST या RESTful कहा जाता है, जैसे Anthropic अपने API को कहता है। अनौपचारिक रूप से इसका मतलब है कि रिसोर्स के पते होते हैं और आप HTTP methods से उन पर काम करते हैं। यह एक डिज़ाइन शैली है, इस बात की गारंटी नहीं कि दो APIs एक जैसे दिखेंगे।

जब कोड बिना निगरानी के चलने लगे तो तीन बातें अहम हो जाती हैं। **Timeouts:** तय करें कि कितनी देर इंतज़ार करना है। **Retries:** पढ़ने वाली क्रिया दोहराना आम तौर पर हानिरहित है, पर `POST` दोहराने से काम, और उसका बिल, दो बार हो सकता है। देखें कि प्रदाता दोहराव को चिह्नित करने का कोई तरीका बताता है या नहीं। **Versions:** कुछ APIs आपसे version बताने को कहते हैं, जैसे `anthropic-version` header, ताकि आपकी जानकारी के बिना व्यवहार न बदले।

बड़े नतीजे अक्सर पेजों में बँटे होते हैं। Claude का परिचय ऐसे list endpoints बताता है जो एक पेज और अगले के लिए cursor लौटाते हैं। अगर आपकी रिपोर्ट में पंक्तियाँ गायब लगें, तो डेटा पर शक करने से पहले pagination देखें।

## अक्सर पूछे जाने वाले सवाल

### क्या API और वेबसाइट एक ही चीज़ है?

नहीं। वेबसाइट लोगों के पढ़ने के लिए पेज लौटाती है। web API प्रोग्रामों के लिए डेटा लौटाता है। एक कंपनी अक्सर दोनों देती है, अलग-अलग नियमों के साथ।

### क्या API इस्तेमाल करने के लिए कोडिंग आनी चाहिए?

हमेशा नहीं। कई टूल में बस key पेस्ट करनी होती है। फिर भी कुछ विफल हो तो स्टेटस कोड पढ़ पाना और यह जानना कि आप कौन-सा डेटा भेज रहे हैं, मदद करता है।

### क्या API key सहकर्मी के साथ साझा करना सुरक्षित है?

बेहतर है न करें। जहाँ प्रदाता अनुमति दे, हर व्यक्ति या टूल को अलग key दें, ताकि एक को रद्द करने से बाकी न टूटें।

### मेरा अनुरोध कल चला था और आज क्यों विफल हुआ?

पहले स्टेटस कोड और त्रुटि संदेश पढ़ें। आम तौर पर देखने की जगहें हैं: समाप्त या रद्द हुई key, rate या खर्च की सीमा, बदला हुआ पता या मॉडल का नाम, और प्रदाता की तरफ़ कोई समस्या।
