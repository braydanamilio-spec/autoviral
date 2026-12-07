---
id: ai-translation
title: AI से दस्तावेज़ अनुवाद: शब्दावली एक जैसी रखें
description: पहले शब्दावली तय करें, उसे साथ जोड़कर खंडों में अनुवाद करें, फिर कोड से शब्द और संख्याएँ जाँचें। चलने वाला ऑफ़लाइन चेकर साथ में।
order: 222
category: workflows
tags: AI अनुवाद|शब्दावली|दस्तावेज़
tagkeys: ai-translation|glossary|documents
flow: टेक्स्ट निकालें>शब्दावली तय करें>खंडवार अनुवाद>कोड से जाँचें>इंसानी समीक्षा
glance: मुख्य औज़ार=स्वीकृत शब्दावली|जाँच=शब्द, संख्याएँ, placeholders|फिर भी ज़रूरी=लक्ष्य भाषा का पाठक
anchors: AI से दस्तावेज़ अनुवाद|AI अनुवाद शब्दावली|एक जैसी शब्दावली वाला अनुवाद|AI document translation
sources: DeepL API: glossaries|https://developers.deepl.com/api-reference/multilingual-glossaries;;Google Cloud Translation: glossaries|https://docs.cloud.google.com/translate/docs/advanced/glossary;;Claude: prompting best practices|https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices;;Python: unicodedata|https://docs.python.org/3/library/unicodedata.html
related: prompts, ai-summarize-documents, hallucination, safety
level: शुरुआती
value: शब्दावली से शुरू होने वाली दिनचर्या और परखा हुआ stdlib चेकर जो एक-दूसरे के भीतर आने वाले शब्द संभालता है और गायब शब्द, बदली संख्याएँ व खोए placeholders बताता है।
format: mistakes
opening: mistake
date: 2027-02-15
publish_at: 2027-02-15T04:00
verified: 2026-12-05
code_test: run
approved: 2026-12-05 owner standing rule 2026-12-04: web articles publish when QA passes; translation reviewed by a separate AI agent (owner decision 2026-12-05 relayed by coordinating session: no native review)
---
सबसे आम गलती है लंबा दस्तावेज़ चैट विंडो में चिपकाकर अनुवाद माँग लेना, बिना किसी शब्द-सूची के। **AI से दस्तावेज़ अनुवाद** करते हुए शब्दावली एक जैसी रखने के लिए चार काम करें: शुरू करने से पहले शब्दावली तय करें, हर खंड के साथ संबंधित शब्दावली भेजें, आउटपुट में शब्द और संख्याएँ कोड से जाँचें, और लक्ष्य भाषा पढ़ने वाले किसी व्यक्ति से समीक्षा कराएँ। लोग शब्दावली वाला हिस्सा छोड़ देते हैं, और वही हिस्सा किसी एक प्रोडक्ट फ़ीचर को तीन नामों से आने से रोकता है।

## गलती 1: शब्दावली के बिना शुरू करना

मॉडल हर बार एक उचित शब्द चुनता है। उचित होना और एक जैसा होना अलग बात है, ख़ासकर जब दस्तावेज़ कई अनुरोधों में अनुवाद हो। वे शब्द लिख लें जो बदलने नहीं चाहिए:

- प्रोडक्ट, फ़ीचर और मेनू के नाम, वे भी जो मूल भाषा में ही रहते हैं;
- पद और भूमिकाएँ, जैसे "owner" बनाम "administrator";
- कानूनी, चिकित्सकीय या तकनीकी शब्द जिनका आपकी संस्था में तय समकक्ष है;
- दोहरे अर्थ वाले शब्द, आपके चाहे अर्थ के साथ।

दो कॉलम काफ़ी हैं: स्रोत शब्द, लक्ष्य शब्द। फ़ाइल को CSV रखें ताकि लोग और प्रोग्राम दोनों पढ़ सकें। आप मॉडल से स्रोत से संभावित शब्द सुझाने को कह सकते हैं, पर हर पंक्ति विषय जानने वाला व्यक्ति मंज़ूर करे। गलत शब्दावली प्रविष्टि हर जगह ज्यों की त्यों दोहराई जाती है।

| स्रोत शब्द | स्वीकृत फ़्रेंच | टिप्पणी |
| --- | --- | --- |
| workspace | espace de travail | साझा क्षेत्र, मेज़ नहीं |
| billing account | compte de facturation | इसे "compte" तक छोटा न करें |
| workspace owner | propriétaire de l'espace de travail | अतिरिक्त अधिकारों वाली भूमिका |

## गलती 2: एक विशाल अनुरोध, या अलग-थलग वाक्य भेजना

एक विशाल अनुरोध जाँचना कठिन है और आउटपुट सीमा से टकरा सकता है; देखें [AI में टोकन](@guide:tokens) और [कॉन्टेक्स्ट विंडो](@guide:context)। अकेले वाक्य वह संदर्भ खो देते हैं जो तय करता है कि "it" या "charge" का क्या मतलब है। शीर्षक या खंड के हिसाब से बाँटें, पैराग्राफ़ ब्रेक रखें और फ़ाइलों को क्रमांक दें।

एक प्रॉम्प्ट जिसे आप ढाल सकते हैं:

```text
<glossary>
workspace => espace de travail
billing account => compte de facturation
</glossary>
<document>
[one section of the source]
</document>
Translate the document into French for business customers.
Use the glossary target for every source term, adjusting only grammar such as agreement.
Keep paragraph breaks, numbers, dates and text in {curly braces} unchanged in meaning.
If a sentence is ambiguous or a term is missing from the glossary, list it after the translation.
```

[Anthropic की प्रॉम्प्ट गाइड](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices) निर्देशों को इनपुट से अलग करने के लिए XML-शैली के टैग, लंबे दस्तावेज़ ऊपर की ओर रखने, और निर्देश का कारण समझाने की सलाह देती है। इस पर और जानकारी [अच्छा प्रॉम्प्ट कैसे लिखें](@guide:prompts) में। अगर आप API से मॉडल कॉल करते हैं, तो स्थायी नियम [सिस्टम प्रॉम्प्ट](@guide:system-prompts) में रखें।

## गलती 3: मान लेना कि टूल की शब्दावली वैसे चलती है जैसा आप सोचते हैं

समर्पित अनुवाद सेवाओं में शब्दावली फ़ीचर होते हैं, जिनके नियम पहले पढ़ने लायक़ हैं। ये बातें 2026-12-05 को आधिकारिक पेजों पर थीं।

| सेवा | उसका पेज क्या कहता है |
| --- | --- |
| [DeepL API](https://developers.deepl.com/api-reference/multilingual-glossaries) | एक glossary में हर भाषा-जोड़े की एक dictionary होती है और उसे `glossary_id` से चुना जाता है। glossary के साथ दस्तावेज़ अनुवाद के लिए `source_lang` ज़रूरी है। अधिकतम आकार 10 MiB; glossaries के लिए थाई समर्थित नहीं। |
| [Google Cloud Translation](https://docs.cloud.google.com/translate/docs/advanced/glossary) | मिलान डिफ़ॉल्ट रूप से case sensitive है, और इसे बंद किया जा सकता है। एक-दिशा वाली CSV या TSV glossary में दो कॉलम होते हैं और कोई header पंक्ति नहीं। 1024 बाइट से लंबे शब्द अनदेखे होते हैं, और कुछ stopwords भी। |

ये developer API हैं। उसी कंपनी का उपभोक्ता ऐप या वेबसाइट अलग फ़ीचर दे सकता है, इसलिए जिस प्रोडक्ट का आप सच में इस्तेमाल करते हैं उसका help पेज देखें। प्लान, कीमतें और समर्थित भाषाएँ बदलती हैं।

## गलती 4: सिर्फ़ पढ़कर जाँचना

धाराप्रवाह लगने वाला अनुवाद भी कोई वाक्य छोड़ सकता है, 30 दिन को 60 कर सकता है, या भूमिका का नाम बदल सकता है। स्क्रिप्ट शैली नहीं परख सकती, पर गिनी जा सकने वाली चीज़ों की तुलना कर सकती है। नीचे वाली को सिर्फ़ Python 3.9 या नया चाहिए, न नेटवर्क, न key। यह:

1. दो कॉलम वाली शब्दावली लोड करती है और दोहराव या खाली खानों को अस्वीकार करती है;
2. लंबे शब्द पहले गिनती है, ताकि "workspace owner" के अंदर का "workspace" दोबारा न गिना जाए;
3. संख्याओं और `{placeholders}` की तुलना करती है;
4. पैराग्राफ़ संख्या मिलने की पुष्टि के बाद पैराग्राफ़-दर-पैराग्राफ़ जाँचती है।

पहले टेक्स्ट normalize किया जाता है, क्योंकि उच्चारण-चिह्न (accent) वाला अक्षर एक character के रूप में या अक्षर और चिह्न के रूप में सहेजा जा सकता है; यहाँ इस्तेमाल NFC रूप [Python का unicodedata पेज](https://docs.python.org/3/library/unicodedata.html) समझाता है।

```python
import csv, io, re, unicodedata
from collections import Counter

def norm(text):
    return unicodedata.normalize("NFC", text).casefold()

def load_glossary(csv_text):
    terms = {}
    for row in csv.reader(io.StringIO(csv_text.lstrip("\ufeff")), strict=True):
        if not row:
            continue
        if len(row) != 2 or not row[0].strip() or not row[1].strip():
            raise ValueError(f"bad glossary row: {row}")
        source, target = norm(row[0].strip()), row[1].strip()
        if source in terms:
            raise ValueError(f"term listed twice: {row[0]}")
        terms[source] = target
    return terms

def find(term, text):
    pattern = r"(?<!\w)" + re.escape(norm(term)) + r"(?!\w)"
    return [m.span() for m in re.finditer(pattern, text)]

def count_terms(terms, text):
    """Count longest terms first, so a short term inside a long one is not counted again."""
    text, counts = norm(text), {}
    for term in sorted(terms, key=lambda t: len(norm(t)), reverse=True):
        spans = find(term, text)
        counts[term] = len(spans)
        for start, end in reversed(spans):
            text = text[:start] + "|" * (end - start) + text[end:]
    return counts

def numbers(text):
    return Counter(re.sub(r"[.,]", "", n) for n in re.findall(r"[0-9]+(?:[.,][0-9]+)*", text))

def check(glossary, source, target):
    problems = []
    if not target.strip():
        return ["empty translation"]
    wanted = count_terms(glossary, source)
    found = count_terms({norm(v) for v in glossary.values()}, target)
    need = Counter()
    for term, n in wanted.items():
        need[norm(glossary[term])] += n
    for translated, n in need.items():
        if found[translated] < n:
            problems.append(f"term '{translated}': expected {n}, found {found[translated]}")
    if numbers(source) != numbers(target):
        problems.append("numbers differ")
    if Counter(re.findall(r"\{[^{}]*\}", source)) != Counter(re.findall(r"\{[^{}]*\}", target)):
        problems.append("placeholders differ")
    return problems

def check_document(glossary, source_doc, target_doc):
    split = lambda doc: [p.strip() for p in re.split(r"\n\s*\n", doc) if p.strip()]
    source, target = split(source_doc), split(target_doc)
    if not source:
        return ["empty source"]
    if len(source) != len(target):
        return [f"paragraph count: source {len(source)}, translation {len(target)}"]
    return [f"paragraph {i}: {p}" for i, (s, t) in enumerate(zip(source, target), 1) for p in check(glossary, s, t)]

GLOSSARY = """workspace,espace de travail
billing account,compte de facturation
workspace owner,propriétaire de l'espace de travail"""
SOURCE = """Each workspace has one billing account.

The workspace owner can export {count} invoices within 30 days."""
GOOD = """Chaque espace de travail dispose d'un compte de facturation.

Le propriétaire de l'espace de travail peut exporter {count} factures sous 30 jours."""
BAD = """Chaque espace de travail dispose d'un compte client.

L'administrateur peut exporter {count} factures sous 60 jours."""

terms = load_glossary(GLOSSARY)
print("good:", check_document(terms, SOURCE, GOOD))
for line in check_document(terms, SOURCE, BAD):
    print("bad:", line)
assert check_document(terms, SOURCE, GOOD) == []
assert len(check_document(terms, SOURCE, BAD)) == 3

```

इसे `check_terms.py` नाम से सेव करें और `python3 check_terms.py` चलाएँ। 2026-12-05 के रन का आउटपुट:

```text
good: []
bad: paragraph 1: term 'compte de facturation': expected 1, found 0
bad: paragraph 2: term 'propriétaire de l'espace de travail': expected 1, found 0
bad: paragraph 2: numbers differ
```

अपनी फ़ाइलों पर इस्तेमाल के लिए तीनों उदाहरण strings की जगह अपनी शब्दावली, स्रोत खंड और अनूदित खंड रखें, और दोनों `assert` पंक्तियाँ हटा दें, जो सिर्फ़ नमूने को परखती हैं।

### स्क्रिप्ट क्या नहीं पकड़ती

यह शब्दों के ठीक वही रूप मिलाती है। बहुवचन, कारक के प्रत्यय और दूसरे रूप सही होने पर भी गायब बताए जाएँगे, इसलिए या तो अपेक्षित रूप सूची में डालें या रिपोर्ट को जाँचने की सूची मानें। यह उन भाषाओं में काम नहीं करती जो शब्दों के बीच खाली जगह के बिना लिखी जाती हैं, जैसे जापानी, चीनी या थाई। संख्या तुलना बिंदु और कॉमा को अनदेखा करती है ताकि 1,000.5 और 1.000,5 मिल जाएँ, जिसका यह भी मतलब है कि 1.5 और 15 एक जैसे दिखते हैं। शब्दों में लिखी संख्याएँ, बदली गई इकाइयाँ और नए ढंग की तारीख़ें किसी व्यक्ति को जाँचनी होंगी।

## गलती 5: इंसानी समीक्षा और निजता का सवाल छोड़ देना

समीक्षक से कहें कि वह उन जगहों को देखे जहाँ गलती सबसे महँगी पड़ती है: निषेध वाले वाक्य, रकम, समय-सीमा, दायित्व ("may" बनाम "must"), नाम और शीर्षक। मॉडल से अनुवाद वापस मूल भाषा में कराने से खोया हुआ "नहीं" सामने आ सकता है, पर अच्छा पढ़ने वाला back-translation यह साबित नहीं करता कि अनुवाद सही है। मॉडल अपनी ओर से सामग्री जोड़ भी सकते हैं या उसे सँवारकर बदल सकते हैं, यह समस्या [AI हैलुसिनेशन](@guide:hallucination) में बताई है। इस दौर के लिए हमारी [AI फ़ैक्ट-चेक चेकलिस्ट](@res:hallucination) काम आती है।

कुछ भी अपलोड करने से पहले पूछें कि क्या दस्तावेज़ आपकी संस्था से बाहर जा सकता है। अनुबंध, HR फ़ाइलें और मरीज़ की जानकारी अक्सर नहीं जा सकतीं। देखें [AI का सुरक्षित इस्तेमाल](@guide:safety) और [सुरक्षित AI इस्तेमाल चेकलिस्ट](@res:safety) पास रखें।

अगर आपका स्रोत स्कैन है, तो पहले [तस्वीर को टेक्स्ट में बदलें](@guide:ocr-text) और उस टेक्स्ट को प्रूफ़रीड करें। अगर आपको अनुवाद नहीं सिर्फ़ सार चाहिए, तो [दस्तावेज़ का सारांश](@guide:ai-summarize-documents) एक अलग और छोटा काम है।

## गहराई में: संस्करणों के बीच एकरूपता बनाए रखना

शब्दावली को सोर्स कोड की तरह रखें। उसे संस्करण दें, दर्ज करें कि हर बदलाव किसने मंज़ूर किया, और हर अनूदित फ़ाइल के लिए कौन-सा संस्करण इस्तेमाल हुआ, यह सहेजें। स्रोत दस्तावेज़ बदले तो सिर्फ़ बदले खंड अनुवाद करें, पर चेकर पूरे दस्तावेज़ पर चलाएँ ताकि पुराने खंड नई शब्दावली से मिलें।

कई फ़ाइलों के लिए सिर्फ़ वही शब्दावली पंक्तियाँ भेजें जिनका स्रोत शब्द मौजूदा खंड में है। इससे अनुरोध छोटे रहते हैं और समीक्षक को देखना आसान होता है कि कौन-से नियम लागू हुए। कुछ कठिन पैराग्राफ़ों के स्वीकृत अनुवाद-जोड़े रखें और मॉडल या प्रॉम्प्ट बदलने पर उन्हें दोबारा चलाएँ, जैसा [AI जवाबों की जाँच](@guide:llm-eval) में बताया है।

यह तरीक़ा कब काफ़ी नहीं: प्रमाणित, शपथ-आधारित या नियमन वाले अनुवादों की अपनी शर्तें हैं, और AI का मसौदा अकेले उन्हें पूरा नहीं करता। पूछें कि प्राप्त करने वाली संस्था क्या स्वीकार करती है।

## अक्सर पूछे जाने वाले सवाल

### क्या AI पूरी PDF का लेआउट रखते हुए अनुवाद कर सकता है?

कुछ सेवाएँ दस्तावेज़ फ़ाइलें सीधे अनुवाद करती हैं, पर नतीजे फ़ॉर्मैट और प्रोडक्ट पर निर्भर हैं। भरोसा करने से पहले तालिकाओं, फ़ुटनोट और हेडर वाले कुछ पेज जाँचें, और संख्याएँ मूल से मिलाएँ।

### मेरी शब्दावली कितनी बड़ी होनी चाहिए?

उन शब्दों से शुरू करें जिनके बदलने से सच में भ्रम होगा। लोगों द्वारा संभाली जाने वाली छोटी स्वीकृत सूची उस लंबी सूची से ज़्यादा काम की है जिसे किसी ने जाँचा नहीं।

### मॉडल शब्दावली का शब्द क्यों अनदेखा करता है?

शब्दावली लंबे प्रॉम्प्ट में दब गई हो सकती है, शब्द किसी और व्याकरणिक रूप में आया हो, या दो प्रविष्टियाँ टकरा रही हों। कम और प्रासंगिक प्रविष्टियाँ भेजें, बताएँ कि वे अनिवार्य हैं, और आउटपुट कोड से जाँचें।

### आम चैटबॉट बेहतर है या अनुवाद सेवा?

यह भाषा-जोड़े और टेक्स्ट पर निर्भर है। एक ही प्रतिनिधि पेज दोनों से अनुवाद कराएँ, फिर लक्ष्य भाषा के पाठक से बिना बताए कि कौन-सा किसका है, तुलना कराएँ।
