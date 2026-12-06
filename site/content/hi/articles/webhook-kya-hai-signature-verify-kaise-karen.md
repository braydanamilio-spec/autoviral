---
id: webhook
title: Webhook क्या है? उसका Signature सुरक्षित ढंग से जाँचें
description: webhook में कोई सेवा कुछ होने पर आपका URL बुलाती है। Python में सुरक्षित receiver बनाएँ: HMAC signature, raw body, replay और duplicate जाँच।
order: 229
category: workflows
tags: वेबहुक|HMAC सिग्नेचर|सुरक्षा
tagkeys: webhook|hmac|security
flow: घटना होती है>भेजने वाला body पर दस्तख़त करता है>आप raw bytes जाँचते हैं>उम्र और event ID देखें>कतार में डालें, फिर 2xx दें
glance: पहले जाँचें=parse या कार्रवाई से पहले|तुलना करें=hmac.compare_digest से|यह भी सँभालें=replay और duplicate
anchors: webhook क्या है|webhook signature verify करना|webhook HMAC Python|webhook replay attack
sources: GitHub: validating webhook deliveries|https://docs.github.com/en/webhooks/using-webhooks/validating-webhook-deliveries;;GitHub: best practices for webhooks|https://docs.github.com/en/webhooks/using-webhooks/best-practices-for-using-webhooks;;Stripe: receive events in your webhook endpoint|https://docs.stripe.com/webhooks;;Python: hmac module|https://docs.python.org/3/library/hmac.html;;Python: http.server module|https://docs.python.org/3/library/http.server.html
related: api-key-safety, automation, n8n-pricing-api-community, rate-limit-429, prompt-injection
level: मध्यम
value: जाँचा हुआ stdlib receiver जो GitHub के प्रकाशित test vector को परखता है और फिर छेड़छाड़, replay, duplicate, बिगड़े header और key rotation के मामले offline आज़माता है।
format: mini-project
opening: situation
date: 2027-03-02
publish_at: 2027-03-02T04:00
verified: 2026-12-05
code_test: run
approved: 2026-12-05 owner standing rule 2026-12-04: web articles publish when QA passes; translation reviewed by a separate AI agent (owner decision 2026-12-05 relayed by coordinating session: no native review)
---

आपकी दुकान के order सिस्टम को भुगतान पूरा होते ही जानना है, इसलिए आप payment सेवा को अपने सर्वर का एक URL देते हैं। उसके बाद जिस किसी को वह URL पता चल जाए, वह भी उस पर "paid" कहने वाला संदेश भेज सकता है। webhook की पूरी समस्या इसी एक दृश्य में है।

**webhook** एक HTTP request है, आम तौर पर `POST`, जिसे कोई सेवा कुछ होने पर आपके URL पर भेजती है। उसे सुरक्षित स्वीकार करने के लिए: भेजने वाले के साथ साझा secret से **raw request body** का HMAC निकालें, उसे signature header से constant time में मिलाएँ, पुरानी या दोहराई गई delivery ठुकराएँ, और तभी कार्रवाई करें। इस mini-project में आप ये जाँचें बनाते हैं और खुद उन पर हमला करते हैं।

## Webhook या polling?

साधारण [API](@guide:what-is-api) call में आपका program पूछता है और सेवा जवाब देती है। इस तरह नई घटनाएँ जानने के लिए आपको बार-बार पूछना पड़ता है, जिसे polling कहते हैं। webhook दिशा उलट देता है।

| | API को poll करना | webhook पाना |
| --- | --- | --- |
| शुरुआत कौन करता है | आप | भेजने वाला |
| आपको चाहिए | एक शेड्यूलर | एक सार्वजनिक HTTPS पता |
| मुख्य जोखिम | बेकार calls, [rate limit](@guide:rate-limit-429) | जाली, दोहराई या छूटी delivery |
| पीछे रह जाएँ तो | अगला poll | भेजने वाले का retry या redelivery टूल, अगर हो |

no-code टूल में webhook अक्सर वह trigger होता है जो workflow शुरू करता है। अगर आपका मामला यही है, तो AI automation की बुनियाद और पहला automation planner से शुरू करें, और देखें कि आपका टूल कौन सी signature जाँच करता है।

## Signature कैसे काम करता है

आपके और भेजने वाले के पास एक साझा secret होता है। भेजने वाला उस secret को key बनाकर body को SHA-256 वाले HMAC से गुज़ारता है और नतीजा header में रखता है। आप वही गणना दोहराते हैं। मेल होने का मतलब है कि भेजने वाला secret जानता था और दस्तख़त वाले bytes बदले नहीं गए। यह सामग्री को छिपाता नहीं; वह काम HTTPS करता है।

हर provider अलग है, इसलिए ठीक विधि अपने provider के पन्ने से लें:

| Provider | Header | किस पर दस्तख़त |
| --- | --- | --- |
| [GitHub](https://docs.github.com/en/webhooks/using-webhooks/validating-webhook-deliveries) | `X-Hub-Signature-256`, मान `sha256=` से शुरू | Payload |
| [Stripe](https://docs.stripe.com/webhooks) | `Stripe-Signature`, जिसमें `t=` और `v1=` प्रविष्टियाँ | Timestamp, एक बिंदु, फिर raw body |

जहाँ provider आधिकारिक library देता है, उसे तरजीह दें। Stripe हाथ से जाँच के बजाय अपनी libraries की सलाह देता है। फिर भी, एक बार जाँच हाथ से लिखना यह समझने का सबसे तेज़ तरीक़ा है कि क्या गड़बड़ हो सकती है।

## Project: आप क्या बनाएँगे

हमारा demo अपना header इस्तेमाल करता है, `t=<seconds>,v1=<hex>`, जो Stripe के विचार जैसा है। यह किसी provider के लिए **सीधे लगाने लायक verifier नहीं** है। चरण क्रम से:

1. गायब secret और बहुत बड़ी body को ठुकराएँ।
2. header को सख़्ती से parse करें: एक timestamp, कम से कम एक signature।
3. bytes पर HMAC ठीक वैसे निकालें जैसे वे मिले।
4. `hmac.compare_digest` से तुलना करें।
5. जाँचें कि timestamp पाँच मिनट के भीतर है।
6. अब जाकर JSON parse करें और event ID पढ़ें।
7. नए event एक ही बार कतार में डालें और जल्दी जवाब दें।

## कोड (चलाने लायक)

Python 3.9 या नया, केवल standard library, कोई नेटवर्क नहीं। घड़ी एक संख्या के रूप में दी जाती है, ताकि हर रन एक-सा चले। पहली जाँच GitHub के प्रकाशित test secret, payload और signature को दोहराती है।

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

इसे `hook.py` नाम से सहेजें और `python3 hook.py` चलाएँ। 2026-12-05 को हमारे रन का आउटपुट:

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

## नतीजे पढ़ें

**Body changed.** रक़म बदलने से signature टूट जाता है।

**Re-serialised JSON.** डेटा हूबहू है, पर spacing अलग है, इसलिए bytes अलग हैं। web frameworks में इसी गलती पर नज़र रखें: वे आपके लिए body parse कर देते हैं, और फिर आप अपने ही दोबारा लिखे संस्करण पर दस्तख़त जाँचते हैं। Stripe का पन्ना साफ़ कहता है कि उसे raw body चाहिए। पहले bytes पढ़ें, जाँचें, फिर parse करें।

**Non-ASCII signature.** [hmac दस्तावेज़](https://docs.python.org/3/library/hmac.html) के अनुसार, `compare_digest` टेक्स्ट तभी स्वीकारता है जब वह ASCII हो। दोनों ओर bytes में encode करने से अजीब header error उठाने के बजाय ठुकराया जाता है। `==` इस्तेमाल न करें, वह timing जानकारी लीक कर सकता है।

**Old key plus new key.** header में कई signature हो सकते हैं, और एक का मिलना काफ़ी है। Stripe इसे secret rotation के दौरान बताता है।

**Same delivery again.** यह 200 लौटाता है पर कतार में कुछ नहीं डालता। duplicate अपने आप में हमला नहीं; error से जवाब देना बस और retry बुला सकता है।

## Replay और duplicate

वैध signature वाला पकड़ा गया संदेश तब तक वैध रहता है जब तक आप सीमा न लगाएँ। दो औज़ार मदद करते हैं। **दस्तख़त वाला timestamp** पुराने संदेश ठुकराने देता है; Stripe की libraries में डिफ़ॉल्ट पाँच मिनट की छूट है, और retry को नया timestamp मिलता है। **process हो चुकी ID का रिकॉर्ड** एक ही event को दो बार कार्रवाई करने से रोकता है।

GitHub की योजना timestamp के बिना payload पर दस्तख़त करती है। उसकी [best practices](https://docs.github.com/en/webhooks/using-webhooks/best-practices-for-using-webhooks) `X-GitHub-Delivery` header की ओर इशारा करती हैं, जो redelivery पर वही रहता है। हमारा निष्कर्ष: चूँकि signature payload को ढकता है, उस header को नहीं, इसलिए header को duplicate के विरुद्ध मदद मानें, और कार्रवाई को भी दोहराने के लिए सुरक्षित बनाएँ, जैसे यह जाँचकर कि order पहले ही paid चिह्नित है या नहीं।

## इसे असली सर्वर पर लगाएँ

`receive` केवल ऊपर वाला demo header समझता है। GitHub, Stripe या किसी और असली भेजने वाले के लिए `verify` को उस provider की विधि या आधिकारिक library से बदलें, वरना हर असली delivery ठुकरा दी जाएगी। उसे header string और बिना छुए body bytes दें, साथ में `int(time.time())` से मौजूदा समय। फिर:

- केवल HTTPS पर सेवा दें, और भेजने वाले की ओर certificate जाँच चालू रखें।
- secret को environment या secret store से लें, कोड से कभी नहीं। देखें [keys सुरक्षित रखना](@guide:api-key-safety)।
- body का आकार पढ़ते समय ही सीमित करें, सब कुछ memory में भरने के बाद नहीं।
- memory वाले set और list की जगह database और असली queue रखें। "ID दर्ज करना" और "कतार में डालना" साथ सफल या विफल हों, ID पर unique constraint के साथ।
- जल्दी जवाब दें। GitHub 10 सेकंड के भीतर 2xx जवाब चाहता है; Stripe धीमे काम से पहले माँगता है।
- सार्वजनिक receiver `http.server` पर न बनाएँ; उसका [दस्तावेज़](https://docs.python.org/3/library/http.server.html) कहता है कि production के लिए इसकी सलाह नहीं है।
- ठुकराने को कारण के साथ log करें, पर secret या पूरा payload नहीं।

कुछ frameworks बाहरी `POST` requests को cross-site request forgery सुरक्षा से रोकते हैं। Stripe बताता है कि webhook route को छूट देनी पड़ सकती है। यह केवल इसी route के लिए करें, और केवल signature जाँच लगी होने पर।

## वैध signature क्या साबित नहीं करता

वह सामग्री को हानिरहित नहीं बनाता। असली event के भीतर ग्राहक का नोट भी किसी अजनबी का लिखा टेक्स्ट ही है। अगर उसे model को देते हैं, तो [prompt injection](@guide:prompt-injection) के बारे में पढ़ें और जोखिम वाले काम इंसानी जाँच के पीछे रखें। [AI के सुरक्षित इस्तेमाल की चेकलिस्ट](@res:safety) दूसरी नज़र के लिए काम की है। अगर डेटा निजी है, तो तय करें कि उसे कब तक रखेंगे और अपने privacy notice में बताएँ।

अगर इस गाइड में कोई गलती मिले, तो कृपया [हमें बताएँ](@page:contact)।

## गहराई में

**क्रम की गारंटी नहीं।** Stripe कहता है कि event उस क्रम में न पहुँचें जिसमें बने थे। देर से आया "created" event नई "paid" स्थिति को मिटा न पाए। शक हो तो मौजूदा object API से लें।

**delivery छूटती भी है।** retry का व्यवहार अलग-अलग है। Stripe के दस्तावेज़ में live mode में तीन दिन तक exponential backoff के साथ अपने आप retry लिखा है; GitHub का पन्ना outage के बाद छूटे webhook दोबारा भेजने को कहता है। जब तक पन्ना न पढ़ लें, यह न मानें कि आपका provider retry करता भी है। आपके रिकॉर्ड को provider के रिकॉर्ड से मिलाने वाला नियमित reconciliation job एक समझदार सहारा है।

**साधारण hash के बजाय HMAC क्यों?** body का hash कोई भी निकाल सकता है। मेल खाता HMAC केवल secret रखने वाला बना सकता है। इसका मतलब यह भी है कि आप भी उसे बना सकते हैं, इसलिए यह दो पक्षों के बीच स्रोत साबित करता है, किसी बाहरी को नहीं।

## अक्सर पूछे जाने वाले सवाल

### क्या URL में एक secret token काफ़ी है?

यह कमज़ोर है। URL अक्सर logs और screenshots में पहुँच जाते हैं, और token यह नहीं बताता कि body बदली गई या नहीं। भेजने वाला signature देता हो तो वही लें।

### अगर मेरा provider webhook पर दस्तख़त नहीं करता?

call को केवल इशारा मानें। कार्रवाई से पहले अपने credentials से provider के API से असली object लें, और provider के दस्तावेज़ में बताए दूसरे तरीक़ों से पहुँच सीमित करें।

### secret सही होने पर भी जाँच विफल क्यों होती है?

देखें कि आप raw bytes पर दस्तख़त निकाल रहे हैं, इसी endpoint और mode का secret ले रहे हैं, timestamp या prefix provider के बताए ढंग से जोड़ रहे हैं, और hex को hex से मिला रहे हैं।

### क्या बिना सार्वजनिक URL के परीक्षण हो सकता है?

हाँ। ऊपर की script को किसी की ज़रूरत नहीं। असली event के लिए कुछ provider forwarding टूल देते हैं, जैसे Stripe CLI, और tunnelling सेवाएँ अस्थायी परीक्षण के लिए local port खोल सकती हैं।
