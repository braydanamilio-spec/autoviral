---
id: ai-flashcards
title: AI से फ़्लैशकार्ड और स्टडी प्लान कैसे बनाएँ
description: अपने नोट्स से जाँचे हुए AI फ़्लैशकार्ड बनाएँ, Anki के लिए निर्यात करें और ऑफ़लाइन Python script से अंतराल वाला दोहराव प्लान तैयार करें।
order: 225
category: workflows
tags: फ़्लैशकार्ड|पढ़ाई|स्टूडेंट्स
tagkeys: flashcards|study|students
flow: अपने नोट्स चुनें>उद्धरण वाले कार्ड माँगें>हर कार्ड जाँचें>इम्पोर्ट करें>दोहराव तय करें
glance: हर कार्ड को चाहिए=आपके नोट्स का एक उद्धरण|फ़ॉर्मैट=tab से अलग टेक्स्ट|प्लान=दोहराव फैलाएँ, फिर याद करें
anchors: AI से फ़्लैशकार्ड बनाएँ|AI फ़्लैशकार्ड मेकर|AI से स्टडी प्लान|नोट्स से Anki कार्ड
sources: Anki Manual: importing text files|https://docs.ankiweb.net/importing/text-files.html;;Anki Manual: background|https://docs.ankiweb.net/background.html;;Dunlosky: Strengthening the Student Toolbox (American Educator)|https://www.aft.org/ae/fall2013/dunlosky;;Gemini Notebook Help: flashcards and quizzes|https://support.google.com/gemininotebook/answer/16958963?hl=en
related: ai-tools-for-students, notebooklm-guide, ai-essay-rules, ai-music-rights, hallucination, ai-summarize-documents
level: शुरुआती
value: चलाने योग्य स्क्रिप्ट जो नोट्स में आधार न रखने वाले AI कार्ड खारिज करती है, Anki टेक्स्ट फ़ाइल निर्यात करती है और परीक्षा से पहले दोहराव के दौर बैठाती है।
format: checklist
opening: question
date: 2027-02-23
publish_at: 2027-02-23T04:00
verified: 2026-12-05
code_test: run
approved: 2026-12-05 owner standing rule 2026-12-04: web articles publish when QA passes; translation reviewed by a separate AI agent (owner decision 2026-12-05 relayed by coordinating session: no native review)
---

क्या AI नोट्स के ढेर को ऐसे फ़्लैशकार्ड में बदल सकता है जिन पर भरोसा हो सके? हाँ, अगर आप उसके आउटपुट को ड्राफ़्ट मानें। **AI से फ़्लैशकार्ड बनाने** का छोटा तरीका यह है: उसे सिर्फ़ अपने नोट्स दें, हर कार्ड पर एक तथ्य और उसे सहारा देने वाला हूबहू वाक्य माँगें, जिस कार्ड का वाक्य आपके नोट्स में न हो उसे खारिज करें, बाकी खुद पढ़ें, फिर परीक्षा से पहले के दिनों में दोहराव फैला दें। AI टाइपिंग बचाता है। याद रखना अब भी आपका काम है।

यह गाइड सिर्फ़ कार्ड और दोहराव कैलेंडर के बारे में है। स्कूल में क्या अनुमति है और कहाँ AI को आपकी जगह सोचना नहीं चाहिए, इसके लिए पहले [स्टूडेंट्स के लिए AI टूल्स](@guide:ai-tools-for-students) पढ़ें।

## कार्ड से पढ़ने पर रिसर्च क्या कहती है

फ़्लैशकार्ड इसलिए काम के हैं कि वे आपको जवाब दोबारा पढ़ने के बजाय याददाश्त से निकालने पर मजबूर करते हैं। [रिसर्च समीक्षा का सार देने वाले American Educator लेख](https://www.aft.org/ae/fall2013/dunlosky) में John Dunlosky अभ्यास-परीक्षा और बँटे हुए अभ्यास (पढ़ाई को समय में फैलाना) को सबसे असरदार रणनीतियों में गिनते हैं, और बताते हैं कि दोबारा पढ़ने का असर एक जैसा नहीं रहता। [Anki manual](https://docs.ankiweb.net/background.html) इन्हीं दो विचारों पर टिका है, जिन्हें वह active recall और spaced repetition कहता है।

वह रिसर्च इस बारे में है कि लोग कैसे पढ़ते हैं। वह AI के लिखे कार्ड के बारे में नहीं है, और किसी ग्रेड का वादा नहीं करती।

## चरण 1: एक छोटा स्रोत चुनें

एक लेक्चर या अध्याय का एक हिस्सा चुनें। छोटा स्रोत जाँचना आसान है, और जाँचना ही धीमा हिस्सा है। अपने नोट्स या वह सामग्री लें जिसे अपलोड करने की आपको अनुमति है। नाम, रोल नंबर और दूसरों के विवरण हटा दें; [सुरक्षित AI इस्तेमाल की चेकलिस्ट](@res:safety) में यह शामिल है। कोई साइट निजी डेटा कैसे सँभालती है, यह उसकी नीति में लिखा होता है, जैसे हमारी नीति [गोपनीयता पेज](@page:privacy) पर है।

अगर स्रोत लंबी PDF है, तो [AI से उसका सारांश](@guide:ai-summarize-documents) बनाकर तय कर सकते हैं कि कौन-सा हिस्सा अहम है। कार्ड मूल टेक्स्ट से बनाएँ, सारांश से नहीं, ताकि गलतियाँ एक के ऊपर एक न चढ़ें।

## चरण 2: ऐसे कार्ड माँगें जिन्हें आप जाँच सकें

```text
निशानों के बीच दिए नोट्स से फ़्लैशकार्ड बनाओ। और कुछ इस्तेमाल मत करो।
नियम:
- हर कार्ड पर एक तथ्य। जवाब 15 शब्द या उससे कम।
- तीसरा खाना जोड़ो: नोट्स से हूबहू उद्धरण जो जवाब को सहारा दे।
- जो नोट्स में न लिखा हो, उसे छोड़ो। खाली जगहें खुद मत भरो।
- पंक्तियाँ इस तरह दो: सवाल | जवाब | उद्धरण
नोट्स शुरू
(अपने नोट्स चिपकाएँ)
नोट्स खत्म
```

उद्धरण सबसे अहम हिस्सा है। वह "क्या यह सच है?" को "क्या यह वाक्य मेरे नोट्स में है, और क्या वह यही कहता है?" में बदल देता है। पहला आधा हिस्सा स्क्रिप्ट जाँच सकती है। दूसरे आधे के लिए आपकी ज़रूरत है।

स्रोत पर आधारित टूल एक और रास्ता है। [Google के सहायता पेज](https://support.google.com/gemininotebook/answer/16958963?hl=en) के अनुसार Gemini Notebook (पहले NotebookLM) आपके अपलोड किए स्रोतों से फ़्लैशकार्ड बना सकता है, कठिनाई तय करने और कार्ड हटाने देता है, और CSV डाउनलोड देता है। कुछ प्रतिबंधित स्रोतों के लिए डाउनलोड रोका जा सकता है। [NotebookLM गाइड](@guide:notebooklm-guide) देखें। स्रोत से जुड़े रहना [गढ़ी हुई सामग्री](@guide:hallucination) का जोखिम घटाता है; आपकी जाँच की ज़रूरत खत्म नहीं करता।

## चरण 3: कार्ड जाँचें, निर्यात करें, दोहराव तय करें

इसे `cards.py` नाम से सहेजें और `python3 cards.py` चलाएँ। यह सिर्फ़ standard library इस्तेमाल करती है। नोट्स और छह ड्राफ़्ट कार्ड **मेरे हाथ से लिखा नमूना डेटा** हैं; किसी मॉडल ने इन्हें नहीं बनाया। अपना जवाब सवाल, जवाब और उद्धरण के tuples के रूप में `DRAFT` में कॉपी करें।

```python
import csv
import io
from datetime import date, timedelta
from unicodedata import normalize

# Your own study notes. These three lines are sample data.
NOTES = """A token is a piece of text that a model reads and writes.
The context window is the limit on how much a model can handle at once.
An embedding is a list of numbers that represents a piece of text."""

# Hand-written sample of an AI reply: (question, answer, quote). Not model output.
DRAFT = [
    ("What is a token?", "A piece of text a model reads and writes",
     "A token is a piece of text"),
    ("What does the context window limit?", "How much a model can handle at once",
     "limit on how much a model can handle at once"),
    ("What is an embedding?", "A list of numbers representing text",
     "An embedding is a list of numbers"),
    ("How many letters is one token?", "Always four", "one token is four letters"),
    ("What is a token?", "A unit of text", "A token is a piece of text"),
    ("Describe embeddings.", "An embedding is a list of numbers that represents a piece of text and is used for many things such as search",
     "An embedding is a list of numbers"),
]
MAX_ANSWER_WORDS = 15


def fold(s):
    return " ".join(normalize("NFC", s).casefold().split())


def check(cards, notes):
    good, bad, seen = [], [], set()
    for number, card in enumerate(cards, 1):
        question, answer, quote = (part.strip() for part in card)
        if not (question and answer and quote):
            bad.append((number, "empty field"))
        elif fold(quote) not in fold(notes):
            bad.append((number, "quote not in notes"))
        elif fold(question) in seen:
            bad.append((number, "duplicate question"))
        elif len(answer.split()) > MAX_ANSWER_WORDS:
            bad.append((number, "answer too long"))
        else:
            seen.add(fold(question))
            good.append((question, answer))
    return good, bad


def to_anki(cards):
    out = io.StringIO()
    out.write("#separator:tab\n#html:false\n")
    csv.writer(out, delimiter="\t", lineterminator="\n").writerows(cards)
    return out.getvalue()


def plan(topics, start, exam, gaps=(0, 1, 3, 7), per_day=3):
    """Put each review round on the first day with room, before the exam day."""
    days = {start + timedelta(d): [] for d in range((exam - start).days)}
    missed = []
    for topic in topics:
        earliest = start
        for round_number, gap in enumerate(gaps, 1):
            if round_number > 1:
                earliest = previous + timedelta(gap)
            day = earliest
            while day in days and len(days[day]) >= per_day:
                day += timedelta(1)
            if day not in days:
                missed.append((topic, round_number))
                break
            days[day].append(f"{topic} #{round_number}")
            previous = day
    return days, missed


good, bad = check(DRAFT, NOTES)
print("kept:", len(good), "rejected:", bad)
print(to_anki(good), end="")

topics = ["tokens", "context", "embeddings", "prompts"]
days, missed = plan(topics, date(2027, 3, 1), date(2027, 3, 15))
for day, work in days.items():
    if work:
        print(day.isoformat(), ", ".join(work))
print("does not fit:", missed)

assert len(good) == 3 and [n for n, _ in bad] == [4, 5, 6]
assert missed == []
assert all(len(work) <= 3 for work in days.values())
assert plan(topics, date(2027, 3, 1), date(2027, 3, 3))[1]
assert plan(topics, date(2027, 3, 1), date(2027, 3, 1))[0] == {}
```

यह छापती है (सवाल और जवाब के बीच के tab स्पेस के रूप में दिखाए गए हैं):

```text
kept: 3 rejected: [(4, 'quote not in notes'), (5, 'duplicate question'), (6, 'answer too long')]
#separator:tab
#html:false
What is a token?    A piece of text a model reads and writes
What does the context window limit? How much a model can handle at once
What is an embedding?   A list of numbers representing text
2027-03-01 tokens #1, context #1, embeddings #1
2027-03-02 tokens #2, context #2, embeddings #2
2027-03-03 prompts #1
2027-03-04 prompts #2
2027-03-05 tokens #3, context #3, embeddings #3
2027-03-07 prompts #3
2027-03-12 tokens #4, context #4, embeddings #4
2027-03-14 prompts #4
does not fit: []
```

तीन कार्ड बचते हैं। कार्ड 4 ऐसा वाक्य उद्धृत करता है जो नोट्स में है ही नहीं। कार्ड 5 एक सवाल दोहराता है। कार्ड 6 एक जवाब में बहुत कुछ ठूँस देता है।

## स्क्रिप्ट क्या नहीं पकड़ सकती

कोई कार्ड आपके नोट्स को बिल्कुल सही उद्धृत करके भी गलत हो सकता है। हो सकता है उद्धरण जवाब को सहारा न देता हो, सवाल अस्पष्ट हो, या आपके नोट्स में ही गलती हो। हर बचा कार्ड पढ़ें और यह चेकलिस्ट चलाएँ:

- क्या उद्धरण सच में इसी सवाल का जवाब देता है?
- क्या सिर्फ़ एक ही उचित जवाब है?
- क्या एक महीने बाद, लेक्चर खोले बिना, आप सवाल समझ पाएँगे?
- क्या यह एक तथ्य है, पाँच की सूची नहीं?
- क्या सूत्र, तारीख या नाम आपकी पाठ्यपुस्तक से मिलता है?

| कमज़ोर कार्ड | समस्या | बेहतर कार्ड |
| --- | --- | --- |
| "टोकन के बारे में बताओ" | कोई साफ़ जवाब नहीं | "टोकन क्या है?" |
| "क्या embedding संख्याओं की सूची है?" | हाँ या ना का अंदाज़ा लग सकता है | "embedding किससे बनता है?" |
| "कॉन्टेक्स्ट विंडो के सारे गुण गिनाओ" | बहुत ज़्यादा तथ्य | हर गुण पर एक कार्ड |

## चरण 4: फ़्लैशकार्ड ऐप में इम्पोर्ट करें

स्क्रिप्ट का आउटपुट tab से अलग टेक्स्ट फ़ाइल है जिसमें दो header पंक्तियाँ हैं। इसे डिस्क पर लिखने के लिए `to_anki(good)` का नतीजा UTF-8 encoding में सहेजें, उदाहरण के लिए `open("cards.txt", "w", encoding="utf-8").write(to_anki(good))`।

[टेक्स्ट इम्पोर्ट पर Anki manual](https://docs.ankiweb.net/importing/text-files.html) सादी UTF-8 टेक्स्ट फ़ाइल इस्तेमाल करने को कहता है, और Anki 2.1.54 तथा बाद के लिए `#separator` और `#html` जैसी header पंक्तियाँ बताता है। वह यह भी कहता है कि Anki डुप्लिकेट ढूँढने के लिए पहला खाना देखता है और डिफ़ॉल्ट रूप से उसी प्रकार के मिलते note को अपडेट करता है। पुष्टि करने से पहले इम्पोर्ट विकल्प जाँचें, खासकर अगर आपके पास पहले से deck है।

कागज़ भी चलता है। एक तरफ़ सवाल और दूसरी तरफ़ जवाब लिखें।

## चरण 5: स्टडी प्लान बनाएँ

`plan` फ़ंक्शन हर विषय को चार दौर देता है। हर अगला दौर पिछले के कम से कम 1, फिर 3, फिर 7 दिन बाद आता है, और एक दिन में अधिकतम तीन आइटम होते हैं। **ये अंतराल मेरा चुना हुआ उदाहरण हैं, रिसर्च का नतीजा नहीं।** इन्हें अपने कैलेंडर के हिसाब से बदलें। ऊपर के स्रोत जिस बात का समर्थन करते हैं वह यह है कि दोहराव फैला हुआ हो और उसमें याद से निकालना शामिल हो।

अगर परीक्षा बहुत पास हो, तो फ़ंक्शन जो नहीं समाता उसे छिपाने के बजाय सूची में दिखाता है। फिर तय करें: कम विषय, कम दौर, या एक दिन में ज़्यादा आइटम। यह आपकी विषय सूची के क्रम में दिन भरता है, इसलिए सबसे कठिन या सबसे ज़्यादा अंक वाले विषय पहले रखें।

अगर आप अपने spaced repetition scheduler वाली ऐप इस्तेमाल करते हैं, तो अलग-अलग कार्ड का समय ऐप को तय करने दें। कैलेंडर सिर्फ़ नई सामग्री और पुराने प्रश्नपत्रों के लिए इस्तेमाल करें।

आप किसी assistant से प्लान का ड्राफ़्ट भी माँग सकते हैं, पर उसे तथ्य दें और फिर हिसाब जाँचें:

```text
परीक्षा की तारीख: <तारीख>। पढ़ाई के दिन और मिनट: <सूची>।
विषय और मेरी खुद की 1-5 रेटिंग: <सूची>।
ऐसा प्लान बनाओ जो हर विषय पर अलग-अलग दिनों में लौटे और याद से निकालने से शुरू हो।
जो कुछ न समाए, उसे सूची में लिखो। अतिरिक्त समय मत मान लो।
```

## ऐसा सत्र जो कार्ड का अच्छा इस्तेमाल करे

1. सवाल पढ़ें और कार्ड पलटने से पहले जवाब बोलें या लिखें।
2. ईमानदारी से अंक दें। "मुझे आ ही जाता" को चूक गिनें।
3. चूक होने पर मूल नोट्स में उद्धृत वाक्य खोलें।
4. जिस कार्ड ने उलझाया उसके शब्द रटने के बजाय उसे दोबारा लिखें।
5. आखिर में बिना किसी कार्ड के एक सवाल हल करें या एक विचार समझाएँ।

आखिरी चरण मायने रखता है क्योंकि कार्ड छोटे तथ्य ही कवर करते हैं। निबंध, प्रमाण और समस्या हल करने का अभ्यास उनके अपने रूप में करना पड़ता है।

## गहराई में

**Unicode और स्पेसिंग।** उद्धरण मिलाने से पहले स्क्रिप्ट टेक्स्ट को normalize करती है और बड़े-छोटे अक्षर तथा दोहरे स्पेस को अनदेखा करती है। बदले हुए विराम-चिह्न वाला उद्धरण वह फिर भी खारिज करेगी। यह जान-बूझकर है: जाँच ढीली करने के बजाय उस उद्धरण को देखें।

**शुरुआत में `#`।** Anki manual कहता है कि `#` से शुरू होने वाली पंक्तियाँ टिप्पणी मानी जाती हैं। अगर कोई सवाल इस चिह्न से शुरू हो तो निर्यात से पहले उसके शब्द बदलें।

**छोटे उद्धरण।** एक शब्द का उद्धरण परीक्षा पास कर लेता है पर बहुत कम साबित करता है। अगर यह बार-बार दिखे तो न्यूनतम लंबाई तय करें।

**दोनों दिशाएँ।** शब्दावली के लिए आप शब्द से परिभाषा और परिभाषा से शब्द दोनों चाह सकते हैं। जाँचने के बाद उलटे जोड़े जोड़ें, और पक्का करें कि हर उलटे सवाल का जवाब अब भी एक ही हो।

**स्रोत का निशान रखें।** हर कार्ड पर अध्याय या पेज लिखें ताकि बाद में वह अंश मिल सके।

**कोर्स के नियम।** कुछ कोर्स लेक्चर सामग्री को ऑनलाइन सेवाओं पर अपलोड करने पर रोक लगाते हैं। अपलोड से पहले पूछें, और हम अपने AI इस्तेमाल को कैसे लेबल करते हैं, इसके लिए इस साइट का [AI सामग्री प्रकटीकरण](@page:ai) देखें।

## मुख्य बातें

- AI को सिर्फ़ अपने नोट्स दें और हर कार्ड पर सहारा देने वाला उद्धरण माँगें।
- बिना आधार वाले कार्ड स्क्रिप्ट से खारिज करें, फिर बाकी खुद पढ़ें।
- हर कार्ड पर एक तथ्य और एक साफ़ जवाब रखें।
- दोहराव कई दिनों में फैलाएँ और देखने से पहले जवाब दें।
- दोहराव के अंतराल को बदलने योग्य मानें, नियम नहीं।

## अक्सर पूछे जाने वाले सवाल

### क्या AI के बनाए फ़्लैशकार्ड सही होते हैं?

अपने आप नहीं। वे स्रोत को गलत बता सकते हैं या ऐसी बातें जोड़ सकते हैं जो उसमें कभी थीं ही नहीं। उद्धरण की जाँच गायब स्रोत पकड़ती है, और आपका पढ़ना गलत बातें।

### मुझे कितने कार्ड बनाने चाहिए?

कोई सार्वभौमिक संख्या नहीं है। उतने बनाएँ जितने आप जाँच सकें और सच में दोहरा सकें। ऐसे कार्ड हटा दें जो आपके कोर्स के लिए गैर-ज़रूरी बारीकियाँ पूछते हों।

### क्या Anki ज़रूरी है?

नहीं। कोई भी फ़्लैशकार्ड ऐप, spreadsheet या कागज़ चलेगा। यहाँ की टेक्स्ट फ़ाइल Anki के दस्तावेज़ में बताए इम्पोर्ट format का पालन करती है।

### क्या AI मेरी पूरी रिवीज़न प्लान कर सकता है?

वह ड्राफ़्ट बना सकता है। असली घंटे और कमज़ोर विषय आप जानते हैं, इसलिए उसे बदलें और हर अभ्यास-परीक्षा के बाद दोबारा बनाएँ।

अगला कदम: अपने ताज़ा नोट्स से दस वाक्य लें और पाँच कार्ड बनाएँ। अगर छापने लायक शीट भी चाहिए, तो [पाठ योजना और वर्कशीट मेकर](/hi/apps/worksheet-maker/) में जाँचे हुए सवाल टाइप करके दस्तावेज़ बना सकते हैं।
