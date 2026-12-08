---
id: caching
title: Prompt Caching मिनी-प्रोजेक्ट: 45 मिनट में कैश हिट देखें
description: Prompt cache को ऑफ़लाइन सिमुलेट करें, प्रीफ़िक्स तोड़ने वाली चीज़ें खोजें, अपना ब्रेक-ईवन निकालें, फिर असली API कॉल के usage फ़ील्ड से हिट पक्का करें।
date: 2026-11-20
order: 3
resource: caching
related: tokens, context, claude-code
value: एक ऑफ़लाइन प्रीफ़िक्स-कैश बिलिंग सिमुलेटर (5 मिनट बनाम 1 घंटे की अवधि, चार ट्रैफ़िक पैटर्न), रीड-गुणकों पर ब्रेक-ईवन तालिका और प्रीफ़िक्स-डिफ़ टूल, सब हमारे चलाए हुए।
verified: 2026-12-04
updated: 2026-12-08
code_test: run
sources: Anthropic, Prompt caching|https://platform.claude.com/docs/en/build-with-claude/prompt-caching;;OpenAI, Prompt caching|https://developers.openai.com/api/docs/guides/prompt-caching;;Google Gemini API, Caching|https://aistudio.google.com/docs/caching;;Anthropic, Context windows|https://platform.claude.com/docs/en/build-with-claude/context-windows
format: mini-project
opening: quote-from-docs
---

Anthropic का दस्तावेज़ मोटे तौर पर (यह हमारा भावानुवाद है) कहता है कि API आपके प्रॉम्प्ट के सहेजे हुए शुरुआती हिस्से से दोबारा आगे बढ़ सकती है, उसे फिर से प्रोसेस किए बिना, और उपयोग-रिपोर्ट बताती है कि कितना लिखा गया और कितना पढ़ा गया। यह पढ़कर सिर हिलाना आसान है। मुश्किल सवाल यह है कि क्या *आपके* ट्रैफ़िक को सच में फ़ायदा होगा, क्योंकि यही फ़ीचर बिल घटा भी सकता है और बढ़ा भी सकता है।

इसलिए यह मिनी-प्रोजेक्ट ऑफ़लाइन शुरू होता है। लगभग 45 मिनट में आप एक कैश सिमुलेट करेंगे, अपना ब्रेक-ईवन निकालेंगे, एक छोटा टूल बनाएँगे जो हिट तोड़ने वाली चीज़ें खोजता है, और उसके बाद ही (वैकल्पिक रूप से) कुछ सेंट ख़र्च करके असली API पर पक्का करेंगे। चरण 1 से 3 के लिए सिर्फ़ Python 3 चाहिए। अगर आप सिर्फ़ चैट ऐप इस्तेमाल करते हैं, तो कैशिंग ख़ुद नियंत्रित नहीं कर सकते, पर लेआउट का नियम लंबे प्रॉम्प्ट सजाने में फिर भी काम आता है।

## मानसिक मॉडल एक अनुच्छेद में

मॉडल हर अनुरोध पर अपना इनपुट प्रोसेस करता है। अगर निर्देशों का कोई लंबा हिस्सा, हज़ारों [टोकन](@guide:tokens), रोज़ के हज़ार सवालों में एक जैसा है, तो वही काम हज़ार बार दोहराया जाता है। Prompt caching प्रोसेस किया हुआ **शुरुआती हिस्सा (प्रीफ़िक्स)** सीमित समय तक सँभालकर रखती है। बाद का जो अनुरोध ठीक उसी सामग्री से शुरू होता है, वह उसे कम दर पर वापस पढ़ लेता है। एंट्री लिखना सामान्य इनपुट से महँगा पड़ सकता है, इसलिए जिस कैश को कोई पढ़ता ही नहीं, वह घाटे का सौदा है। उत्तर उसी तरह बनता है; सिर्फ़ प्रोसेसिंग और बिलिंग बदलती है।

## चरण 1: ब्रेक-ईवन, सर्वर पर कोई कोड चलाने से पहले

प्रीफ़िक्स की क़ीमत को बेस इनपुट दर पर 1 मानिए। Anthropic के प्रकाशित गुणक (2026-12-04 को जाँचे गए) हैं: 5 मिनट की राइट के लिए 1.25, 1 घंटे की राइट के लिए 2 और रीड के लिए 0.1, जबकि कुछ नए मॉडलों पर रीड दरें और कम हैं (0.05 और 0.025)। गिनिए कि कैशिंग के सस्ता होने तक कितने अनुरोध चाहिए, यह मानकर कि पहले के बाद हर अनुरोध पर हिट मिलता है।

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

5 मिनट वाली राइट के साथ दूसरा अनुरोध ही उसकी भरपाई कर देता है। 1 घंटे वाली राइट के साथ तीसरा चाहिए। यह सिर्फ़ कैश किए गए प्रीफ़िक्स को गिनता है, बदलने वाले हिस्से या आउटपुट को नहीं।

## चरण 2: अपने ट्रैफ़िक का सिमुलेशन

ब्रेक-ईवन मानकर चलता है कि हिट मिलेंगे। असली हिट अनुरोधों के बीच के अंतराल पर निर्भर करते हैं। यह **सिमुलेशन** Anthropic दस्तावेज़ों के नियमों पर चलता है: अवधि हर बार एंट्री इस्तेमाल होने पर ताज़ा होती है और अनुरोध की शुरुआत से गिनी जाती है। मान्यताएँ: एक स्थिर प्रीफ़िक्स, अनुरोध शुरू से बीते मिनटों में दिए गए, हर अनुरोध ठीक सूचीबद्ध समय पर शुरू होता है, और किसी और कारण से एंट्री हटाई नहीं जाती।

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

यह तालिका ही पूरा फ़ैसला है। घने ट्रैफ़िक में दोनों अवधियाँ काम करती हैं और सस्ती राइट जीतती है। हर 8 मिनट में एक अनुरोध पर 5 मिनट वाला कैश 20 बार लिखा जाता है और **बिना कैश से भी महँगा** पड़ता है, जबकि 1 घंटे वाला कैश कहीं सस्ता रहता है। हर 90 मिनट में एक अनुरोध पर दोनों हारते हैं। सूचियों की जगह अपने लॉग के टाइमस्टैम्प रखिए।

## चरण 3: प्रीफ़िक्स तोड़ने वाली चीज़ें खोजें

मिलान बिल्कुल शुरुआत से चलता है, और Anthropic प्रीफ़िक्स को इस क्रम में बनाता है: पहले tools, फिर system, फिर messages। शुरू का एक अंतर उसके बाद की हर चीज़ बिगाड़ देता है। यह हेल्पर दो अनुरोधों की तुलना करता है और दिखाता है कि वे कहाँ अलग होते हैं।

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

अक्षर बस एक स्थानापन्न हैं: प्रोवाइडर टोकन या कंटेंट ब्लॉक मिलाते हैं, अक्षर नहीं। नतीजे का आकार मायने रखता है। असली प्रोजेक्टों में यही क्रम रखिए:

```
[ stable ]   tool definitions
[ stable ]   system instructions, reference documents, examples
[ changing ] timestamps, user data, the current question
```

## चरण 4 (वैकल्पिक): असली API पर पक्का करें

हमने यह हिस्सा **नहीं** चलाया (इसके लिए आपकी अपनी API key चाहिए)। यह Anthropic दस्तावेज़ों के अनुरोध-ढाँचे पर चलता है। `anthropic` इंस्टॉल कीजिए, एनवायरनमेंट में `ANTHROPIC_API_KEY` सेट कीजिए, प्लेसहोल्डर की जगह किसी मौजूदा मॉडल का नाम रखिए, और इसे पाँच मिनट के भीतर दो बार चलाइए।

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

पहली बार में पहली संख्या बड़ी और अगली बार में दूसरी संख्या बड़ी दिखनी चाहिए। दस्तावेज़ों के अनुसार `input_tokens` सिर्फ़ आख़िरी ब्रेकपॉइंट के बाद वाले हिस्से को गिनता है, इसलिए असली कुल इनपुट तीनों का जोड़ है।

अगर रीड शून्य ही रहें:

1. क्या प्रीफ़िक्स मॉडल के न्यूनतम से ऊपर है? Anthropic मॉडल के हिसाब से 512 से 4,096 टोकन बताता है, और छोटे प्रॉम्प्ट बिना कैशिंग और बिना किसी त्रुटि के प्रोसेस होते हैं।
2. चरण 3 का डिफ़ दो असली अनुरोधों पर चलाइए।
3. क्या टूल के नाम, विवरण या पैरामीटर बदले? इससे पूरा कैश अमान्य हो जाता है।
4. क्या कॉलों के बीच अवधि से ज़्यादा समय बीत गया?
5. क्या आपने अनुरोध समानांतर भेजे? एंट्री पहला उत्तर शुरू होने के बाद ही उपलब्ध होती है।
6. क्या `cache_control` उस आख़िरी ब्लॉक पर है जो एक जैसा रहता है, उस पर नहीं जो बदलता है?

## गहराई में

**जो सीमाएँ चौंकाती हैं।** Anthropic पर आप 4 तक ब्रेकपॉइंट रख सकते हैं, और खोज हर एक से ज़्यादा से ज़्यादा 20 ब्लॉक पीछे जाती है, इसलिए दो राइट के बीच इससे ज़्यादा बढ़ने वाली बातचीत कैश चूक सकती है। कैश संगठनों के बीच साझा नहीं होते।

**दूसरे प्रोवाइडर (2026-12-04 को जाँचे गए)।** OpenAI की [गाइड](https://developers.openai.com/api/docs/guides/prompt-caching) GPT-5.6 और बाद के मॉडलों के लिए 1,024 टोकन के न्यूनतम, डिफ़ॉल्ट 30 मिनट की अवधि के लिए 1.25x राइट दर, मॉडल के हिसाब से 0.1x या 0.05x पर रीड, और usage में `cached_tokens` का वर्णन करती है। Google के [Gemini दस्तावेज़](https://aistudio.google.com/docs/caching) बिना राइट अधिभार वाली implicit caching, Gemini 3 और 4 मॉडलों पर 4,096 टोकन के न्यूनतम का वर्णन करते हैं, और बताते हैं कि प्रतिधारण यथासंभव (best-effort) है, बचत की कोई गारंटी नहीं।

**कैशिंग कहाँ बैठती है।** कैशिंग कई लागत-उपायों में से एक है। छोटे प्रॉम्प्ट, पूरे दस्तावेज़ों की जगह [retrieval](@guide:rag), और सारांशित इतिहास, सब भेजी जाने वाली सामग्री घटाते हैं। कैश किए गए टोकन फिर भी [कॉन्टेक्स्ट विंडो](@guide:context) में जगह घेरते हैं। एक आम ढाँचा है कैश किया हुआ [सिस्टम प्रॉम्प्ट](@guide:system-prompts) और उसके बाद बदलने वाली सामग्री। [Claude Code](@guide:claude-code) जैसे कोडिंग टूल भी स्थिर शुरुआत पर निर्भर करते हैं।

**निजता।** कैश किया हुआ कंटेंट भी आपका डेटा है। प्रतिधारण की शर्तें पढ़िए, और साझा प्रीफ़िक्स में हर उपयोगकर्ता के गोपनीय डेटा कभी न रखिए।

**यह सलाह कब लागू नहीं होती।** न्यूनतम सीमा से छोटे प्रॉम्प्ट, एक बार वाले अनुरोध और दूर-दूर फैला ट्रैफ़िक। हमने देरी (latency) नहीं मापी, इसलिए हम अपनी ओर से latency का कोई दावा नहीं करते।

प्रॉम्प्ट भेजने से पहले उसकी जाँच के लिए मुफ़्त [prompt caching चेकलिस्ट](@res:caching) इस्तेमाल कीजिए।

**जाँचे गए स्रोत (2026-12-04)**

- [Anthropic: Prompt caching](https://platform.claude.com/docs/en/build-with-claude/prompt-caching)
- [OpenAI: Prompt caching](https://developers.openai.com/api/docs/guides/prompt-caching)
- [Google Gemini API: Context caching](https://aistudio.google.com/docs/caching)
- [Anthropic: Context windows](https://platform.claude.com/docs/en/build-with-claude/context-windows)

## अक्सर पूछे जाने वाले सवाल

### क्या prompt caching से मिलने वाले उत्तर बदल जाते हैं?

यह इनपुट की प्रोसेसिंग और बिलिंग बदलती है, इससे यह नहीं बदलता कि मॉडल से क्या पूछा गया है।

### कैश किया हुआ प्रॉम्प्ट कितनी देर टिकता है?

यह प्रोवाइडर और मॉडल पर निर्भर है: Anthropic पर 5 मिनट या 1 घंटा, और दूसरी जगह दूसरी डिफ़ॉल्ट अवधियाँ। ताज़ा दस्तावेज़ देखिए।

### क्या कैशिंग का मतलब है कि मॉडल मुझे याद रखता है?

नहीं। यह एक जैसी सामग्री के लिए अस्थायी अनुकूलन है, आपकी याददाश्त नहीं।

### क्या कैशिंग मेरा बिल बढ़ा सकती है?

हाँ, जहाँ राइट पर अतिरिक्त लागत लगती है और एंट्री किसी के पढ़ने से पहले ही ख़त्म हो जाती हैं, जैसा ऊपर 8 मिनट वाली पंक्ति दिखाती है।
