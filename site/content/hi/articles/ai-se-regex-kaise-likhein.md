---
id: ai-regex
title: AI से Regex लिखें, फिर इस्तेमाल से पहले जाँचें
seo_title: AI से Regex लिखें और इस्तेमाल से पहले टेस्ट करें
description: AI से सही तरीक़े से regex माँगें, फिर stdlib Python harness से जाँचें: match और reject केस, छिपे जाल और धीमे pattern के लिए timeout।
order: 224
category: prompting
tags: रेगुलर एक्सप्रेशन|AI कोडिंग|AI गुणवत्ता
tagkeys: regex|ai-coding|ai-testing
flow: format बताएँ>उदाहरण लिखें>pattern माँगें>टेस्ट चलाएँ>सबसे बुरे केस का समय नापें
glance: क्या देकर पूछें=match और reject वाले उदाहरण|किससे जाँचें=re.fullmatch|किस पर नज़र=धीमी backtracking
anchors: AI से regex लिखें|AI regex generator|regex टेस्ट करें|प्रॉम्प्ट से regex
sources: Python docs: re module|https://docs.python.org/3/library/re.html;;OWASP: Regular expression Denial of Service|https://community.owasp.org/attacks/Regular_expression_Denial_of_Service_-_ReDoS;;Claude: prompting best practices|https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices
related: prompts, prompt-engineering-guide, vibe-coding-checklist, llm-eval, hallucination
level: शुरुआती
value: चलने लायक stdlib harness, जो दिखाता है कि सही लगने वाला regex दो ऐसे input स्वीकार करता है जिन्हें ठुकराना चाहिए था, और एक timeout टेस्ट जो बेकाबू pattern पकड़ता है।
format: mini-project
opening: command-or-code
date: 2027-02-17
publish_at: 2027-02-17T04:00
verified: 2026-12-05
code_test: run
approved: 2026-12-05 owner standing rule 2026-12-04: web articles publish when QA passes; translation reviewed by a separate AI agent (owner decision 2026-12-05 relayed by coordinating session: no native review)
---

```text
^ORD-\d{4}-\d{4}$
```

यह लाइन `ORD-2026-0042` जैसे order code के लिए सही pattern लगती है। Python में `re.match` के साथ यह उस code को भी स्वीकार करती है जिसके बाद newline हो, और Arabic-Indic अंकों में लिखे code को भी। तो **AI से regex कैसे लिखें** का छोटा जवाब यह है: AI को सटीक format के साथ ऐसे उदाहरण दें जो match होने चाहिए और जो नहीं होने चाहिए, अपनी भाषा के लिए pattern माँगें, फिर असली डेटा तक pattern पहुँचने से पहले उन उदाहरणों को टेस्ट की तरह चलाएँ। लगभग match होने वाले लंबे input पर समय भी नापें।

यह गाइड वह टेस्ट एक Python फ़ाइल में बनाती है। इसमें सिर्फ़ standard लाइब्रेरी है और नेटवर्क की ज़रूरत नहीं।

## AI के बनाए regex को टेस्ट क्यों करें

Regular expression घना होता है। एक अक्षर बदलने से वह क्या स्वीकार करता है, बदल जाता है, और गलत pattern आम तौर पर कोई error नहीं देता। वह बस खराब डेटा अंदर आने देता है या अच्छा डेटा गिरा देता है। AI असिस्टेंट ऐसा pattern बना सकता है जो पढ़ने में अच्छा लगे पर आपके नियम चूक जाए, वैसे ही जैसे वह [गलत तथ्य पूरे भरोसे से](@guide:hallucination) कह सकता है। जो नियम आपने बताए ही नहीं, वह उन्हें जान नहीं सकता।

अच्छी ख़बर यह है कि regex जाँचने में सबसे आसान चीज़ों में से है। किसी भी input पर जवाब हाँ या ना होता है। आपको pattern के साथ आई व्याख्या पर भरोसा करने की ज़रूरत नहीं। आपको टेस्ट केस चाहिए।

## चरण 1: प्रॉम्प्ट से पहले नियम लिखें

एक मिनट लेकर format को सीधे वाक्यों में लिखें। order code के लिए:

- यह capital अक्षरों `ORD` से शुरू होता है।
- फिर एक hyphen, चार अंक, एक hyphen और चार अंक।
- अंक का मतलब सिर्फ़ 0 से 9।
- आगे या पीछे कुछ नहीं हो सकता, spaces और newlines भी नहीं।

फिर दोनों तरफ़ के उदाहरण लिखें। अस्वीकार वाले सबसे अहम हैं, क्योंकि सब कुछ स्वीकार करने वाला pattern हर सकारात्मक उदाहरण पास कर लेता है।

| Input | match होना चाहिए | कौन सा नियम परखता है |
| --- | --- | --- |
| `ORD-2026-0042` | हाँ | सामान्य केस |
| खाली टेक्स्ट | नहीं | कुछ नहीं लिखा |
| `ORD-2026-42` | नहीं | अंक कम |
| `ORD-2026-00421` | नहीं | अंक ज़्यादा |
| `ord-2026-0042` | नहीं | छोटे अक्षर |
| `ORD-2026-0042` और एक space | नहीं | पीछे के अक्षर |
| `ORD-2026-0042` और एक newline | नहीं | पीछे का line break |
| Arabic-Indic अंक | नहीं | "अंक" 0-9 से चौड़ा |

## चरण 2: AI से पूछें

बताएँ कि pattern किस भाषा या टूल में चलेगा, क्योंकि regex की बोलियाँ अलग होती हैं। JavaScript के लिए लिखा pattern Python, डेटाबेस या text एडिटर में अलग व्यवहार कर सकता है।

```text
Python 3 के लिए एक regular expression लिखिए, जिसे re.fullmatch के साथ इस्तेमाल करना है।
Format: ORD, hyphen, 4 अंक, hyphen, 4 अंक। अंक सिर्फ़ ASCII 0-9।
match होने चाहिए: ORD-2026-0042, ORD-1999-0000
match नहीं होने चाहिए: ORD-2026-42, ord-2026-0042, "ORD-2026-0042 " (पीछे space)
nested repetition से बचें। हर हिस्से को एक लाइन में समझाइए।
फिर पाँच और input बताइए जो आपके pattern को तोड़ सकते हैं।
```

[Anthropic की प्रॉम्प्ट गाइड](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices) उदाहरणों को आउटपुट को दिशा देने के सबसे भरोसेमंद तरीक़ों में गिनती है, और सुझाती है कि मॉडल से टेस्ट मानदंडों पर अपना जवाब जाँचने को कहें। इससे मदद मिलती है, पर मॉडल का ख़ुद को जाँचना टेस्ट नहीं है। प्रॉम्प्ट की आख़िरी लाइन सिर्फ़ और केस के विचार देती है। हर एक का अपेक्षित जवाब आप ख़ुद तय करें। अनुरोध को ढंग से बनाने के लिए देखें [बेहतर प्रॉम्प्ट कैसे लिखें](@guide:prompts), या [AI प्रॉम्प्ट बिल्डर](/hi/apps/prompt-builder/) में मसौदा बनाएँ।

असली ग्राहक रिकॉर्ड उदाहरण के रूप में न चिपकाएँ। उसी आकार के मनगढ़ंत मान बनाएँ, जैसा निजी डेटा के लिए [सुरक्षित AI इस्तेमाल चेकलिस्ट](@res:safety) सलाह देती है।

## चरण 3: टेस्ट चलाएँ

नीचे की फ़ाइल में `DRAFT` एक pattern है जिसे **एक सही-सा लगने वाला पहला जवाब दिखाने के लिए हाथ से लिखा गया है**। इसे किसी मॉडल ने नहीं बनाया, और यह किसी प्रोडक्ट के बारे में कुछ नहीं कहता। इसकी जगह वह रखें जो आपका असिस्टेंट लौटाए। फ़ाइल को `regex_test.py` नाम से सहेजें और `python3 regex_test.py` चलाएँ।

```python
import re
import subprocess
import sys

# DRAFT is a hand-written example of a plausible first answer, not real model output.
DRAFT = r"^ORD-\d{4}-\d{4}$"
FIXED = r"ORD-[0-9]{4}-[0-9]{4}"

# (text, should_match)
CASES = [
    ("ORD-2026-0042", True),
    ("ORD-1999-0000", True),
    ("", False),
    ("ORD-2026-42", False),
    ("ORD-2026-00421", False),
    ("ord-2026-0042", False),
    ("ORD-2026-0042 ", False),
    ("ORD-2026-0042\n", False),
    ("ORD-٢٠٢٦-0042", False),  # Arabic-Indic digits
    ("xORD-2026-0042", False),
]


def failures(pattern, whole=False):
    rx = re.compile(pattern)
    check = rx.fullmatch if whole else rx.match
    return [text for text, want in CASES if bool(check(text)) != want]


def finishes(pattern, text, seconds=2.0):
    """Run the match in a child process so a runaway pattern can be stopped."""
    child = "import re, sys; re.fullmatch(sys.argv[1], sys.argv[2])"
    try:
        subprocess.run([sys.executable, "-c", child, pattern, text],
                       check=True, timeout=seconds)
        return True
    except subprocess.TimeoutExpired:
        return False


print("draft fails on:", [ascii(t) for t in failures(DRAFT)])
print("fixed fails on:", [ascii(t) for t in failures(FIXED, whole=True)])

RISKY = r"(\w+\s?)+"
SAFER = r"\w+(?:\s\w+)*"
attack = "a" * 40 + "!"
print("risky finishes:", finishes(RISKY, attack))
print("safer finishes:", finishes(SAFER, attack))

assert len(failures(DRAFT)) == 2
assert failures(FIXED, whole=True) == []
assert not finishes(RISKY, attack)
assert finishes(SAFER, attack)
assert re.fullmatch(SAFER, "red blue green")
assert not re.fullmatch(SAFER, "red  blue")
assert not re.fullmatch(SAFER, "red ")
```

यह छापता है:

```text
draft fails on: ["'ORD-2026-0042\\n'", "'ORD-\\u0662\\u0660\\u0662\\u0666-0042'"]
fixed fails on: []
risky finishes: False
safer finishes: True
```

चलने में लगभग दो सेकंड लगते हैं क्योंकि जोखिम वाला pattern timeout से रोका जाता है।

## चरण 4: दोनों विफलताएँ पढ़ें

**Newline।** [Python दस्तावेज़](https://docs.python.org/3/library/re.html) कहता है कि `$` string के अंत पर, या अंत की newline से ठीक पहले match होता है। इसलिए `re.match` के साथ `^...$` line break वाला code स्वीकार कर लेता है। `re.fullmatch` पूरी string के match होने की माँग करता है, और validator को यही चाहिए।

**अंक।** यही दस्तावेज़ कहता है कि text patterns में `\d` किसी भी Unicode दशमलव अंक से match होता है, सिर्फ़ 0 से 9 से नहीं। जब आगे का सिस्टम सादे अंक चाहता हो, तो `[0-9]` लिखें या `re.ASCII` flag दें।

सिर्फ़ सामान्य केस आज़माने पर दोनों विफलताएँ नहीं दिखतीं। ये इसलिए सामने आती हैं क्योंकि केस की सूची नियमों से बनी थी, pattern से नहीं।

अगर आप वाक़ई Unicode अंक चाहते हैं, तो केस सूची में अपेक्षित मान बदलें। टेस्ट आपका फ़ैसला दर्ज करता है; आपके लिए फ़ैसला नहीं करता।

## चरण 5: सबसे बुरे केस का समय नापें

कुछ pattern सही होकर भी ख़तरनाक होते हैं। कई regex engine backtracking से काम करते हैं: match विफल होने पर वे टेक्स्ट को बाँटने के दूसरे तरीक़े आज़माते हैं। [ReDoS पर OWASP का पेज](https://community.owasp.org/attacks/Regular_expression_Denial_of_Service_-_ReDoS) बताता है कि कुछ patterns में रास्तों की संख्या input की लंबाई के साथ exponential रूप से बढ़ती है। ख़तरे का संकेत है ऐसा दोहराया गया group जिसमें और दोहराव हो, या एक-दूसरे पर चढ़ने वाले विकल्प, जैसे `(a+)+$`।

`(\w+\s?)+` का आकार ऐसा ही है। space वैकल्पिक है, इसलिए अक्षरों की लड़ी को group के चक्करों में बहुत बड़ी संख्या में तरीक़ों से बाँटा जा सकता है। 40 अक्षरों के बाद `!` देने पर match दिए गए दो सेकंड में पूरा नहीं हुआ। दोबारा लिखा `\w+(?:\s\w+)*` हर नए शब्द से पहले separator माँगता है, जिससे अस्पष्टता हट जाती है।

दोनों pattern एक जैसे नहीं हैं। जोखिम वाला पीछे का space स्वीकार करता है, सुरक्षित वाला नहीं। जब भी आप रफ़्तार के लिए pattern बदलें, match और reject केस दोबारा चलाएँ और देखें कि और क्या बदला।

timeout टेस्ट उन inputs के बारे में सबूत है जो आपने आज़माए, प्रमाण नहीं। अपने pattern में दोहराए जाने वाले हर character class की लंबी लड़ियाँ आज़माएँ, हर एक के अंत में ऐसा अक्षर रखें जो विफलता मजबूर करे।

## नया अंदाज़ा नहीं, मरम्मत माँगें

जब कोई केस विफल हो, तो pattern, विफल input, क्या हुआ और आपको क्या अपेक्षा थी, वापस भेजें:

```text
Pattern: ^ORD-\d{4}-\d{4}$  re.match के साथ इस्तेमाल
Input: "ORD-2026-0042\n"  मिला: match  अपेक्षित: match नहीं
सिर्फ़ इसे ठीक करें, और बताएँ कि किस हिस्से से यह हुआ।
```

मरम्मत के बाद **सारे** केस दोबारा चलाएँ। एक input का सुधार दूसरे को तोड़ सकता है। यह वही आदत है जो [प्रॉम्प्ट बदलने से पहले उसे परखने](@guide:llm-eval) में है, बस सस्ती, क्योंकि यहाँ जाँच बिलकुल सटीक है।

केस code के साथ रखें। बाद में कोई pattern बदले, तो पुराने नियम फिर भी जाँचे जाएँगे। अगर आप अपने प्रोजेक्ट में कोडिंग असिस्टेंट इस्तेमाल करते हैं, तो [Claude Code शुरुआती गाइड](@guide:claude-code) बताती है कि उससे ऐसी फ़ाइल कैसे चलवाएँ; केस में उसके बदलाव उतनी ही सावधानी से पढ़ें जितनी pattern के बदलाव।

## जब regex गलत औज़ार हो

जब input में nesting हो या कोई प्रकाशित grammar हो, जैसे HTML, JSON या quote वाले fields वाली CSV, तो parser या लाइब्रेरी इस्तेमाल करें। तारीख़ के लिए pattern आकार जाँच सकता है, पर यह नहीं कि 30 फ़रवरी होती ही नहीं; मान को `datetime` से parse करें। ईमेल पते के लिए ढीली आकार-जाँच और एक पुष्टि संदेश आपको बहुत लंबे pattern से ज़्यादा बताते हैं।

## गहराई में

**Escaping।** Python patterns को raw string `r"..."` में लिखें ताकि backslash बिना बदले regex engine तक पहुँचें। अगर आप user के टेक्स्ट से pattern बनाते हैं, तो उसे `re.escape` से गुज़ारें।

**लंबाई की सीमा।** match से पहले input की लंबाई जाँचें। यह सस्ती सीमा तय करती है कि धीमा pattern कितना बुरा हो सकता है, हालाँकि exponential pattern छोटे inputs पर भी अटक सकते हैं, जैसा 40 अक्षरों वाला केस दिखाता है।

**Random inputs।** हाथ से चुने केसों के अलावा, अपने format के अक्षरों से बहुत सी strings बनाएँ और regex की तुलना `split` और `isdigit` से लिखी एक दूसरी, सादी जाँच से करें। याद रखें कि `isdigit` गैर-ASCII अंक भी स्वीकार करता है, इसलिए `isascii` भी जाँचें।

**दूसरे engine।** यह harness सिर्फ़ Python का व्यवहार जाँचता है। अगर pattern ब्राउज़र या डेटाबेस में चलेगा, तो वही केस वहाँ चलाएँ।

## मुख्य बातें

- AI का pattern पढ़ने से पहले नियम और reject केस लिखें।
- `re.fullmatch` से validate करें, और ASCII अंक चाहिए तो `[0-9]` लिखें।
- nested या overlapping दोहराव को timeout टेस्ट चलाने का कारण मानें।
- कितना भी छोटा बदलाव हो, हर केस दोबारा चलाएँ।
- टेस्ट फ़ाइल उस code के साथ रखें जो pattern इस्तेमाल करता है।

## अक्सर पूछे जाने वाले सवाल

### क्या AI के साफ़ समझाए regex पर भरोसा कर सकता हूँ?

सिर्फ़ व्याख्या के आधार पर नहीं। साफ़ व्याख्या यह बता सकती है कि लिखने वाले का इरादा क्या था, यह नहीं कि engine क्या करता है। केस चलाएँ।

### कितने टेस्ट केस काफ़ी हैं?

कोई तय संख्या नहीं। हर नियम को कम से कम एक ऐसे input से परखें जो सिर्फ़ वही नियम तोड़े, साथ में खाली input, दोनों सिरों पर फ़ालतू अक्षर और एक लंबा लगभग-match।

### क्या अपना डेटा प्रॉम्प्ट में चिपकाना सुरक्षित है?

उसी आकार के मनगढ़ंत मान इस्तेमाल करें। कुछ भी असली साझा करने से पहले सेवा की डेटा शर्तें पढ़ें, और देखें कि यह साइट AI कैसे इस्तेमाल करती है, [AI सामग्री पेज](@page:ai) पर।

### अगर मैं Python इस्तेमाल नहीं करता तो?

तरीक़ा वही है: अपेक्षित नतीजों वाले inputs की सूची, उसी engine में चलाई जाए जो pattern इस्तेमाल करेगा।

अगला कदम: अपने काम के किसी एक format पर अभ्यास करें। आप तब पूरे हुए जब बता सकें कि हर अस्वीकृत केस किस नियम की रक्षा करता है।
