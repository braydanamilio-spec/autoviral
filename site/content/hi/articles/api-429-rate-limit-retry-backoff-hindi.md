---
id: rate-limit-429
title: API 429 Rate Limit: Python में Backoff के साथ Retry
description: Retry-After का इंतज़ार करें, वरना random jitter के साथ back off करें, और quota त्रुटि पर रुकें। LLM API के लिए परखा हुआ retry फ़ंक्शन।
order: 209
category: agents-tools
tags: rate limit|HTTP 429|दोबारा कोशिश
tagkeys: rate-limit|http-429|retry
flow: status और body पढ़ें>क्या retry हो सकता है>Retry-After लें>वरना jitter के साथ back off>बजट पर रुकें
glance: पहली पसंद=Retry-After मानें|विकल्प=jitter के साथ exponential backoff|कभी retry नहीं=खर्च या quota त्रुटि
anchors: 429 rate limit|429 Too Many Requests API|exponential backoff Python|LLM API retry with backoff
sources: Claude: rate limits|https://platform.claude.com/docs/en/api/rate-limits;;Claude: errors and retries|https://platform.claude.com/docs/en/api/errors;;OpenAI: rate limits|https://developers.openai.com/api/docs/guides/rate-limits;;Gemini API: rate limits|https://aistudio.google.com/docs/rate-limits;;RFC 6585: status 429|https://www.rfc-editor.org/rfc/rfc6585#section-4;;RFC 9110: Retry-After|https://www.rfc-editor.org/rfc/rfc9110.html;;Python: urllib.error|https://docs.python.org/3/library/urllib.error.html
related: function-calling, caching, llm-tokens-per-second, agent-skills, tokens, agent-cost
level: मध्यम
value: परखा हुआ retry फ़ंक्शन जिसमें Retry-After parsing, jitter, समय बजट और spend-limit पहचान है, साथ में 429 के प्रकार अलग करने वाली तालिका।
format: decision-tree
opening: question
date: 2027-01-27
publish_at: 2027-01-27T04:00
verified: 2026-12-05
code_test: run
approved: 2026-12-05 owner standing rule 2026-12-04: web articles publish when QA passes; translation reviewed by a separate AI agent (owner decision 2026-12-05 relayed by coordinating session: no native review)
---

किसी API से `429 Too Many Requests` मिला? **रुकें, फिर सीमित बार दोबारा कोशिश करें।** अगर जवाब में `Retry-After` header है, तो कम से कम उतना रुकें। अगर नहीं है, तो हर विफलता के बाद मूल देरी दोगुनी करें, थोड़ी बेतरतीबी जोड़ें और ऊपरी सीमा रखें। पर पहले error body पढ़ें: कुछ 429 का मतलब खर्च या quota की सीमा होता है, और कितनी भी retry उन्हें ठीक नहीं करती।

## यह code असल में क्या कहता है

[RFC 6585](https://www.rfc-editor.org/rfc/rfc6585#section-4) के अनुसार 429 का अर्थ है कि उपयोगकर्ता ने तय समय में बहुत ज़्यादा अनुरोध भेजे। जवाब में `Retry-After` हो सकता है। मानक यह नहीं बताता कि server अनुरोध कैसे गिनता है या आपको कैसे पहचानता है, इसलिए हर API के अपने नियम हैं।

भाषा मॉडल API में "बहुत ज़्यादा" अक्सर अनुरोधों की गिनती के बारे में नहीं होता। [Claude API](https://platform.claude.com/docs/en/api/rate-limits) प्रति मिनट अनुरोध, input टोकन और output टोकन मापता है। [OpenAI](https://developers.openai.com/api/docs/guides/rate-limits) प्रति मिनट और प्रति दिन अनुरोध व टोकन सहित कई माप गिनाता है। [Gemini](https://aistudio.google.com/docs/rate-limits) आमतौर पर प्रति मिनट अनुरोध, प्रति मिनट input टोकन और प्रति दिन अनुरोध मापता है, जो प्रति API key नहीं बल्कि प्रति project लागू होते हैं। जो सीमा पहले छुए, वही आपको रोकती है।

इसलिए दस बहुत लंबे अनुरोध रुक सकते हैं जबकि सौ छोटे निकल जाएँ। [टोकन क्या होते हैं](@guide:tokens) यह इकाई समझाता है, और [AI टोकन काउंटर](/hi/apps/ai-token-counter/) प्रॉम्प्ट के आकार का अनुमान देता है।

## retry से पहले फ़ैसला करें

यह सूची ऊपर से देखें और पहले मेल पर रुक जाएँ।

1. **body में खर्च, quota या billing सीमा का नाम है?** रुकें और किसी व्यक्ति को बताएँ।
2. **जवाब में `Retry-After` है?** कम से कम उतना रुकें।
3. **त्रुटि अस्थायी है (429, 500, 502, 503, 504 या Claude का 529)?** jitter के साथ back off करें।
4. **कुछ और, जैसे 400, 401 या 403?** अनुरोध या key ठीक करें। retry वही गलती दोहराती है।
5. **कोशिशें या समय खत्म?** सलीके से हार मानें और काम बाद के लिए रखें।

| आप क्या देखते हैं | मतलब | कार्रवाई |
| --- | --- | --- |
| `Retry-After` के साथ 429 | अस्थायी rate limit | रुकें, फिर retry |
| Claude `enforced_spend_limit_reached` | tier की मासिक खर्च सीमा | रुकें; कोई `retry-after` नहीं भेजा जाता |
| OpenAI `insufficient_quota` या `billing_hard_limit_reached` | quota या billing | किसी व्यक्ति को कार्रवाई करनी होगी |
| Claude `ramp_limit_exceeded` | इस्तेमाल बहुत तेज़ बढ़ा | रुकें, फिर धीरे बढ़ाएँ |
| OpenAI `slow_down` | अनुरोध दर बहुत तेज़ बढ़ी | ट्रैफ़िक घटाएँ, धीरे चढ़ाएँ |
| Claude 529 `overloaded_error` | सेवा पर ज़्यादा भार | back off करें; यह आपका quota नहीं |

ये नाम आधिकारिक पन्नों से हैं, जैसे 2026-12-05 को पढ़े गए। ध्यान दें कि Claude की खर्च सीमा और सामान्य rate limit का error type `rate_limit_error` एक ही है; Messages API पर `error.details.error_code` इन्हें अलग करता है।

## एक retry फ़ंक्शन जिसे आप चला सकते हैं

सिर्फ़ मानक लाइब्रेरी। परीक्षण के नकली हिस्से असली `urllib.error.HTTPError` ऑब्जेक्ट उठाते हैं, और समय नकली है, इसलिए यह ऑफ़लाइन और तुरंत चलता है।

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

इसे `retry429.py` नाम से सहेजें और `python3 retry429.py` चलाएँ। 2026-12-05 के हमारे रन ने यह छापा:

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

परीक्षण में random फ़ंक्शन हमेशा ऊपरी सीमा लौटाता है, इसलिए संख्याएँ दोहराती हैं। असली इस्तेमाल में हर इंतज़ार अलग होगा।

असली API बुलाने के लिए `send` को ऐसा फ़ंक्शन बनाएँ जो `timeout` के साथ एक `urllib.request.urlopen` कॉल करे और parse की हुई body लौटाए। Python `code` और `headers` वाला [`HTTPError`](https://docs.python.org/3/library/urllib.error.html) उठाता है, और फ़ंक्शन वही पढ़ता है। नेटवर्क विफलता और timeout दूसरे exception उठाते हैं जिन्हें यह नमूना नहीं पकड़ता; खुद तय करें कि उन्हें दोहराना सुरक्षित है या नहीं।

## हर पंक्ति क्यों है

- **`Retry-After` दो रूपों में आता है।** [RFC 9110](https://www.rfc-editor.org/rfc/rfc9110.html) सेकंड की संख्या या HTTP तारीख़ की अनुमति देता है। parser दोनों संभालता है और बेकार मान अनदेखा करता है।
- **server का संकेत आपके फ़ॉर्मूले से ऊपर है।** नमूना बताया गया समय और थोड़ा jitter रुकता है, उससे कम कभी नहीं।
- **jitter clients को फैला देता है।** अगर कई worker साथ विफल हों और सब ठीक दो सेकंड सोएँ, तो फिर साथ टकराएँगे।
- **सीमाएँ दो हैं, एक नहीं।** अधिकतम कोशिशें और कुल समय बजट। server एक घंटा माँगे तो वेब अनुरोध एक घंटा अटका न रहे।
- **आख़िरी त्रुटि दोबारा उठाई जाती है।** बुलाने वाले को धुँधले "विफल" के बजाय असली status दिखता है। तब तक body पढ़ी जा चुकी होती है, इसलिए log करना हो तो `error_codes` के अंदर सहेजें।

## लूप जोड़ने से पहले अपना SDK जाँचें

कई SDK पहले से retry करते हैं। Anthropic ने दर्ज किया है कि उसका SDK डिफ़ॉल्ट रूप से दो बार retry करता है। इसमें connection त्रुटियाँ, timeout, 408, 409, 429 और 500 या ऊपर आते हैं, और वह `retry-after` व `x-should-retry` मानता है। इसे अपने पाँच वाले लूप में लपेटें तो एक तार्किक अनुरोध पंद्रह बन सकता है। OpenAI की गाइड सामान्य शब्दों में यही कहती है: SDK retry बंद करें या अपनी सीमा में गिनें।

retry परतों में भी जुड़ती है। job queue जो worker को retry करे, और worker जो SDK को, तीनों गुणा हो जाते हैं। retry की ज़िम्मेदारी एक ही परत को दें।

## सीमा से टकराना बंद करें

backoff संभलने का तरीका है, क्षमता की योजना नहीं।

- **अनुरोधों की रफ़्तार तय करें।** Claude का पन्ना कहता है कि प्रति मिनट सीमा छोटे अंतरालों पर भी लागू हो सकती है, इसलिए अचानक झोंका विफल हो सकता है। काम फैलाएँ।
- **एक साथ चलने वाले काम सीमित करें।** कम, तय संख्या में worker रखें और कूलडाउन की साझा जानकारी रखें।
- **बची क्षमता वाले headers पढ़ें।** Claude `anthropic-ratelimit-*` headers भेजता है; OpenAI `x-ratelimit-*`। शून्य से पहले धीमे हों।
- **कम टोकन भेजें।** इतिहास और बेकार दस्तावेज़ छाँटें। Claude API पर cache से पढ़े टोकन डिफ़ॉल्ट सीमाओं में input-token सीमा में नहीं गिने जाते; [prompt caching](@guide:caching) और [caching चेकलिस्ट](@res:caching) देखें।
- **थोक काम को live रास्ते से हटाएँ।** Batch API की अपनी सीमाएँ हैं।
- **ऊँची सीमा माँगें** जब ट्रैफ़िक असली और स्थिर हो।

याद रखें, विफल अनुरोध मुफ़्त क्षमता नहीं: OpenAI कहता है कि असफल अनुरोध भी प्रति मिनट सीमा में गिने जाते हैं, इसलिए endpoint पर बार-बार चोट हालत बिगाड़ती है।

## retry और side effects

पढ़ना दोहराना नुकसानरहित है। कार्रवाई दोहराना शायद नहीं। RFC 9110 PUT, DELETE और safe methods को idempotent बताता है; POST उनमें नहीं। 429 का आमतौर पर मतलब है कि अनुरोध ठुकराया गया, पर timeout में पता नहीं रहता कि काम हुआ या नहीं।

एजेंट लूप में यह अहम है। अगर [टूल इस्तेमाल करने वाला एजेंट](@guide:function-calling) ईमेल भेज चुका है और अगला मॉडल अनुरोध 429 लौटाता है, तो सिर्फ़ मॉडल अनुरोध retry करें। पूरा लूप दोबारा शुरू करके ईमेल फिर न भेजें। जो हो चुका है उसे दर्ज करें, और लक्ष्य सेवा समर्थन दे तो idempotency key इस्तेमाल करें।

## यह सलाह कब ठीक नहीं बैठती

अगर कोई व्यक्ति स्क्रीन पर इंतज़ार कर रहा है, तो लंबी नींद खराब सेवा है। बताएँ कि सेवा व्यस्त है और दोबारा कोशिश का विकल्प दें। बिना निगरानी वाले काम चलाते हैं, जैसे अपने पहले [ऑटोमेशन वर्कफ़्लो](@guide:automation) में, तो विफल item को queue में डालें और लगातार विफल होने पर किसी को सूचना दें।

## गहराई में

Claude के दस्तावेज़ कहते हैं कि उसका API **token bucket** इस्तेमाल करता है: क्षमता तय क्षणों पर reset होने के बजाय अधिकतम तक लगातार भरती है। ऐसा भराव मॉडल स्थिर ट्रैफ़िक को इनाम और झोंकों को सज़ा देता है।

Claude **ramp limits** भी बताता है। इनमें प्रति मिनट सीमा के अंदर रहते हुए भी 429 आ सकता है, क्योंकि इस्तेमाल तेज़ी से बढ़ा। सलाह है कि सफल स्तर पर टिकें और फिर चरण-दर-चरण बढ़ाएँ।

output टोकन के लिए वही पन्ना कहता है कि `max_tokens` Claude की output सीमा में नहीं गिना जाता; सिर्फ़ असल में बने टोकन गिने जाते हैं। यह न मानें कि दूसरे प्रदाता भी ऐसे ही गिनते हैं।

आख़िर में, हर 429 को समय, मॉडल, error code, चुना गया इंतज़ार और request id (हो तो) के साथ log करें। प्रति घंटा गिनें। कभी-कभार आना सामान्य है; लगातार धारा का मतलब है कि डिज़ाइन को रफ़्तार नियंत्रण चाहिए, ज़्यादा retry नहीं। लंबे एजेंट रन में इसकी संभावना बढ़ती है क्योंकि इतिहास बढ़ता है, जैसा [AI एजेंट का खर्च](@guide:agent-cost) में दिखाया गया है।

## अक्सर पूछे जाने वाले सवाल

### 429 के बाद कितना रुकूँ?

`Retry-After` हो तो वही लें। न हो तो लगभग एक सेकंड से शुरू करें, हर बार दोगुना करें, random jitter जोड़ें, और एक इंतज़ार व कुल समय दोनों पर सीमा रखें। नमूने की संख्याएँ उदाहरण हैं, प्रदाता के नियम नहीं।

### कम अनुरोध भेजने पर भी 429 क्यों?

हो सकता है आपने टोकन या दैनिक सीमा, छोटे झोंके की सीमा, ramp limit, या खर्च/quota सीमा छुई हो। error body और headers आमतौर पर बताते हैं कि कौन सी।

### क्या नई API key बनाने से मदद मिलेगी?

वहाँ नहीं जहाँ सीमा संगठन या project पर लागू है। Claude इन्हें संगठन स्तर पर, Gemini प्रति project, और OpenAI प्रति संगठन और project तय करता है।

### क्या हमेशा retry करता रहूँ?

नहीं। कोशिशों और कुल समय पर सीमा रखें, फिर काम सहेजें और विफलता की रिपोर्ट करें।

### क्या 429 वही है जो 503 या 529?

नहीं। 429 आपके इस्तेमाल के बारे में है। 503 और Claude का 529 ऐसी सेवा की ओर इशारा करते हैं जो अस्थायी रूप से असमर्थ या अधिभारित है। दोनों को backoff के साथ retry किया जा सकता है।
