---
id: agent-cost
title: AI एजेंट का खर्च: क्यों बढ़ता है और अनुमान कैसे लगाएँ
description: एक सूत्र और Python स्क्रिप्ट जो चरण की संख्या से एक एजेंट रन की लागत निकालती है, 6 दिसंबर 2026 के Claude API दामों पर, prompt caching के साथ और बिना।
order: 202
category: agents-tools
tags: AI एजेंट|API लागत|प्रॉम्प्ट कैशिंग
tagkeys: ai-agent|cost|prompt-caching
flow: स्थिर टोकन गिनें>हर चरण के टोकन गिनें>चरण संख्या चुनें>cache के साथ और बिना दाम लगाएँ>सीमाएँ तय करें
glance: मूल कारण=हर चरण पर पूरा इतिहास दोबारा जाता है|20 चरण=595,000 इनपुट टोकन (अनुमानित)|पहला उपाय=चरण संख्या पर सीमा लगाएँ
anchors: AI एजेंट का खर्च|AI एजेंट चलाने की लागत|Claude API लागत कैलकुलेटर|prompt caching से बचत
sources: Claude API के दाम|https://platform.claude.com/docs/en/about-claude/pricing;;Claude: prompt caching|https://platform.claude.com/docs/en/build-with-claude/prompt-caching;;Claude: tool use का परिचय|https://platform.claude.com/docs/en/agents-and-tools/tool-use/overview;;Claude: टोकन गिनना|https://platform.claude.com/docs/en/build-with-claude/token-counting
related: agents, caching, claude-api-errors-and-cost, context, tokens
level: मध्यम
value: चरण संख्या पर आधारित चलाने लायक लागत मॉडल, caching के साथ और बिना तीन Claude मॉडलों की तालिका, और असर के क्रम में उपाय।
format: experiment
opening: number-from-a-source
date: 2026-12-07
publish_at: 2026-12-07T04:00
verified: 2026-12-05
code_test: run
approved: 2026-12-05 owner standing rule 2026-12-04: web articles publish when QA passes; translation reviewed by a separate AI agent (owner decision 2026-12-05 relayed by coordinating session: no native review)
---

Claude Sonnet 5.5 की कीमत 2 डॉलर प्रति दस लाख इनपुट टोकन और 10 डॉलर प्रति दस लाख आउटपुट टोकन है ([दाम वाला पेज](https://platform.claude.com/docs/en/about-claude/pricing), 2026-12-06 को जाँचा गया)। यह सस्ता लगता है। फिर भी नीचे की मान्यताओं पर 20 चरण का एक एजेंट रन **595,000 इनपुट टोकन** पढ़ता है और caching के बिना लगभग **1.29 डॉलर** का पड़ता है, या caching के साथ **0.29 डॉलर** का। दिन में सौ रन हों तो यह अंतर लगभग 100 डॉलर है।

यह तय मान्यताओं से निकली गणना है, असली बिल नहीं। नीचे सूत्र दिया है ताकि आप अपने आँकड़े डाल सकें। झटपट फ़ॉर्म के लिए [एजेंट लागत अनुमानक](/hi/apps/agent-cost-estimator/) इस्तेमाल करें।

## बिल चरण की संख्या से तेज़ क्यों बढ़ता है

API आपके लिए कुछ याद नहीं रखता। हर चरण पर [एजेंट](@guide:agents) सिस्टम प्रॉम्प्ट, टूल परिभाषाएँ, और पिछला हर टूल कॉल और नतीजा दोबारा भेजता है। चरण 20 पहले के 19 चरण की हर चीज़ का दाम चुकाता है।

मान लें `S` स्थिर हिस्सा है, `H` वह जो हर चरण इतिहास में जोड़ता है, और `n` चरण की संख्या। कुल इनपुट टोकन:

```text
n × S + H × n × (n − 1) / 2
```

दूसरा पद वर्ग के हिसाब से बढ़ता है। `S` = 6,000 और `H` = 2,500 पर: 5 चरण 55,000 टोकन पढ़ते हैं, 20 चरण 595,000, और 40 चरण 2,190,000। चरण 20 से 40 करने पर इनपुट लगभग 3.7 गुना हो जाता है।

## मान्यताएँ

| सेटिंग | मान | आपका असली आँकड़ा कहाँ से आए |
| --- | --- | --- |
| सिस्टम प्रॉम्प्ट और टूल | 6,000 टोकन | भेजने से पहले [टोकन गिनती](https://platform.claude.com/docs/en/build-with-claude/token-counting) |
| हर चरण का टूल नतीजा | 2,000 टोकन | टोकन गिनती, या चरण के बीच कुल इनपुट की बढ़त घटा पिछला आउटपुट |
| हर चरण का आउटपुट | 500 टोकन | `usage` फ़ील्ड |
| Cache | 5 मिनट वाले write, हर चरण 5 मिनट के भीतर | `usage` में cache read और write फ़ील्ड |

टूल परिभाषाएँ भी इनपुट टोकन हैं। दाम वाले पेज पर एक tool-use सिस्टम प्रॉम्प्ट भी दर्ज है जिसे API जोड़ता है, जैसे Sonnet 5.5 पर `auto` के साथ 286 टोकन। हमने उसे 6,000 के अंदर गिना है।

## यहाँ इस्तेमाल हुए दाम

USD प्रति दस लाख टोकन, 2026-12-06 को [Anthropic के दाम वाले पेज](https://platform.claude.com/docs/en/about-claude/pricing) से:

| मॉडल | इनपुट | 5 मिनट cache write | Cache read | आउटपुट |
| --- | --- | --- | --- | --- |
| Claude Haiku 5.5 (100,000 टोकन तक के प्रॉम्प्ट) | 0.10 | 0.125 | 0.01 | 0.50 |
| Claude Sonnet 5.5 | 2 | 2.50 | 0.10 | 10 |
| Claude Opus 5.5 | 4 | 5 | 0.20 | 20 |

Sonnet 5.5 और Opus 5.5 पर cache read की कीमत इनपुट कीमत की 0.05 गुना है और Haiku 5.5 पर 0.1 गुना, जैसा दाम वाले पेज पर दर्ज है। Haiku 5.5 में 100,000 टोकन से बड़े प्रॉम्प्ट के लिए ऊँचा स्तर है (0.50 डॉलर इनपुट, 2.50 डॉलर आउटपुट)। लंबा एजेंट रन आसानी से इसे पार कर सकता है।

## आँकड़े चलाएँ

इसे `agent_cost.py` नाम से सेव करें, `SYSTEM`, `PER_STEP`, `OUT` और `(5, 20, 40)` लूप की चरण संख्याएँ बदलें, फिर `python3 agent_cost.py` चलाएँ।

```python
PRICES = {  # USD per 1M tokens: input, 5-minute cache write, cache read, output
    "Claude Haiku 5.5": (0.10, 0.125, 0.01, 0.50),
    "Claude Sonnet 5.5": (2.00, 2.50, 0.10, 10.00),
    "Claude Opus 5.5": (4.00, 5.00, 0.20, 20.00),
}

SYSTEM, PER_STEP, OUT = 6000, 2000, 500

def run(model, steps, system=SYSTEM, per_step=PER_STEP, out=OUT, cache=False):
    price_in, price_write, price_read, price_out = PRICES[model]
    total = tokens_in = 0
    history = 0
    for step in range(steps):
        prompt = system + history
        tokens_in += prompt
        if not cache:
            total += prompt * price_in
        else:
            new = prompt if step == 0 else per_step + out
            total += new * price_write + (prompt - new) * price_read
        total += out * price_out
        history += out + per_step
    return total / 1_000_000, tokens_in

for model in PRICES:
    for steps in (5, 20, 40):
        plain, tokens = run(model, steps)
        cached, _ = run(model, steps, cache=True)
        if model == "Claude Haiku 5.5" and SYSTEM + (steps - 1) * (PER_STEP + OUT) > 100_000:
            print(f"{model:18} {steps:2} steps: prompt passes 100k tokens, higher Haiku tier applies")
            continue
        print(f"{model:18} {steps:2} steps: {tokens:>9,} input tokens  no cache ${plain:.4f}  cache ${cached:.4f}")
```

हमारा आउटपुट, USD प्रति रन:

| मॉडल | 5 चरण | 20 चरण | 40 चरण |
| --- | --- | --- | --- |
| Haiku 5.5, बिना cache / cache | 0.0067 / 0.0036 | 0.0645 / 0.0171 | 100,000 टोकन से ऊपर, दूसरा स्तर |
| Sonnet 5.5, बिना cache / cache | 0.135 / 0.069 | 1.290 / 0.288 | 4.580 / 0.667 |
| Opus 5.5, बिना cache / cache | 0.270 / 0.138 | 2.580 / 0.576 | 9.160 / 1.335 |

Sonnet 5.5 पर 40 चरण वाला रन caching से लगभग 7 गुना सस्ता पड़ता है। 5 चरण में यह अंतर केवल करीब 2 गुना है, क्योंकि दोबारा पढ़ने को बहुत कम होता है।

## उपाय, क्रम से

1. **चरण पर सीमा लगाएँ।** अपने लूप में `max_steps` रखें। इससे अटका हुआ एजेंट रुक जाता है।
2. **[prompt caching](@guide:caching) चालू करें।** प्रॉम्प्ट की शुरुआत न बदलें: निर्देशों के ऊपर लगा timestamp इसे तोड़ने के लिए काफ़ी है। न्यूनतम लंबाई और आयु के लिए [दस्तावेज़](https://platform.claude.com/docs/en/build-with-claude/prompt-caching) देखें।
3. **टूल नतीजे छोटे करें।** पूरी फ़ाइल नहीं, काम की 20 पंक्तियाँ लौटाएँ। `H` वर्ग वाले पद में बैठता है।
4. **पुराने इतिहास का सारांश बनाएँ** जब [कॉन्टेक्स्ट विंडो](@guide:context) भरने लगे, और मान लें कि उसके बाद cache फिर से लिखा जाएगा।
5. **काम के हिसाब से मॉडल चुनें।** वर्गीकरण या जानकारी निकालने का काम सस्ते मॉडल को दिया जा सकता है, गुणवत्ता नाप लेने के बाद। [मॉडल कैसे चुनें](@guide:choosing-an-ai-model) भी देखें।

सूत्र से उपाय 3 की झटपट जाँच: 20 चरण पर टूल नतीजे 2,000 से 500 टोकन करने पर इनपुट 595,000 से घटकर 310,000 रह जाता है, यानी लगभग आधा।

## भरोसा करने से पहले नापें

हर API जवाब में `usage` फ़ील्ड होता है। हर रन के लिए लॉग करें: चरण, इनपुट टोकन, cache write, cache read, आउटपुट टोकन। अगर दूसरे चरण से आगे cache read शून्य हैं, तो caching काम नहीं कर रही।

20 से 50 असली रन के बाद अनुमान को लॉग से मिलाएँ। औसत से ज़्यादा फैलाव मायने रखता है: 60 चरण वाले कुछ रन बिल का ज़्यादातर हिस्सा हो सकते हैं।

## गहराई में

यह लागत मॉडल कुछ बातें छोड़ता है: 1 घंटे वाले cache write महंगे हैं, सर्वर-साइड टूल अलग शुल्क जोड़ते हैं (दाम वाला पेज web search को 10 डॉलर प्रति 1,000 सर्च, साथ में टोकन, बताता है), त्रुटि के बाद retry, और [thinking टोकन](https://platform.claude.com/docs/en/build-with-claude/thinking), जो इन तीनों मॉडलों पर डिफ़ॉल्ट रूप से चालू हैं और आउटपुट के रूप में बिल होते हैं (हर चरण के 500 आउटपुट टोकन में वे शामिल होने चाहिए)। अगर चरण के बीच का अंतर cache की आयु से ज़्यादा हो, तो आप write का दाम दोबारा देते हैं।

आगे पढ़ें: [टोकन क्या हैं](@guide:tokens), [क्या आपको एजेंट चाहिए](@guide:agents) और [prompt caching कैलकुलेटर](/hi/apps/prompt-caching-calculator/)।

## अक्सर पूछे जाने वाले सवाल

### क्या सब्सक्रिप्शन ऐप के अंदर के एजेंट की लागत भी ऐसे ही होती है?

नहीं। यह लेख प्रति टोकन भुगतान वाले API का दाम लगाता है। सब्सक्रिप्शन प्लान की अपनी सीमाएँ और नियम होते हैं।

### इनपुट ज़्यादा मायने रखता है या आउटपुट?

ऊपर के मॉडलों पर आउटपुट प्रति टोकन 5 गुना महंगा है, पर कई चरण वाला एजेंट बहुत पढ़ता है। बिना cache वाले 20 चरण के Sonnet रन में इनपुट 1.19 डॉलर और आउटपुट 0.10 डॉलर है।

### क्या caching से जवाब खराब होते हैं?

Caching संसाधित हो चुके प्रॉम्प्ट टेक्स्ट को दोबारा इस्तेमाल करती है और आप जो भेजते हैं उसे नहीं बदलती। आपका काम prefix को एक जैसा रखना है।

### अचानक बड़े बिल से कैसे बचूँ?

कोड में चरण और टोकन सीमाएँ लगाएँ, API console में खर्च की सीमा तय करें, और किसी एक रन के आपकी चुनी हुई हद पार करने पर अलर्ट रखें।
