---
id: ai-interview-practice
title: AI के साथ जॉब इंटरव्यू का अभ्यास: एक Mini-Project
seo_title: AI के साथ जॉब इंटरव्यू अभ्यास: Mini-Project
description: AI के साथ इंटरव्यू का रिहर्सल करें: कहानियों का भंडार बनाएँ, एक-बार-एक-सवाल वाला mock चलाएँ और छोटी offline Python script से जवाब जाँचें।
order: 233
category: workflows
tags: इंटरव्यू अभ्यास|मॉक इंटरव्यू|नौकरी की तलाश
tagkeys: interview-practice|mock-interview|job-search
flow: जॉब पोस्ट पढ़ें>सच्ची कहानियाँ लिखें>mock चलाएँ>जवाब जाँचें>बोलकर दोहराएँ
glance: समय=लगभग एक शाम|आपको चाहिए=जॉब पोस्ट और 4 सच्ची कहानियाँ|जोखिम=रटे या गढ़े हुए जवाब
anchors: AI से इंटरव्यू अभ्यास|AI mock interview|इंटरव्यू अभ्यास प्रॉम्प्ट|STAR method अभ्यास
sources: National Careers Service: the STAR method|https://nationalcareers.service.gov.uk/careers-advice/interview-advice/the-star-method;;MIT CAPD: STAR method for behavioral interviews|https://capd.mit.edu/resources/the-star-method-for-behavioral-interviews;;Anthropic: prompting best practices|https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices;;OpenAI Help: data controls FAQ|https://help.openai.com/en/articles/7730893-data-controls-faq
related: ai-resume-builder, prompts, hallucination, ai-privacy-checklist
level: शुरुआती
value: कॉपी करने लायक mock-interviewer प्रॉम्प्ट और चलाने लायक offline checker, जो गायब STAR हिस्से, केवल "we" वाले जवाब और साबित न होने वाले आँकड़े पकड़ता है।
format: mini-project
opening: generic-you-situation
date: 2027-03-03
publish_at: 2027-03-03T04:00
verified: 2026-12-05
code_test: run
approved: 2026-12-05 owner standing rule 2026-12-04: web articles publish when QA passes; translation reviewed by a separate AI agent (owner decision 2026-12-05 relayed by coordinating session: no native review)
---

कुछ दिनों में आपका इंटरव्यू है, रिहर्सल के लिए कोई खाली नहीं, और लग रहा है कि जवाब उलटे-पुलटे क्रम में निकलेंगे। आप **AI के साथ जॉब इंटरव्यू का अभ्यास** ऐसे कर सकते हैं: उसे जॉब पोस्ट दें, उससे interviewer बनकर एक बार में एक सवाल पूछने को कहें, बोलकर जवाब दें, और उसके बाद ही प्रतिक्रिया माँगें। केवल सच्ची कहानियाँ इस्तेमाल करें। AI अभ्यास का साथी है, यह तय करने वाला जज नहीं कि आपको नौकरी मिलेगी या नहीं।

इस mini-project में लगभग एक शाम लगती है। अंत में आपके पास कहानियों का छोटा भंडार, mock इंटरव्यू का एक transcript और आपके लिखे जवाब जाँचने वाली script होती है।

## आप क्या बनाते हैं

| हिस्सा | यह क्या है | पूरा कब |
| --- | --- | --- |
| सवालों की सूची | जॉब पोस्ट से निकले सवाल | हर सवाल किसी शर्त से जुड़ा हो |
| कहानियों का भंडार | आपके जीवन के चार सच्चे उदाहरण | हर एक के चार छोटे हिस्से हों |
| Mock सत्र | एक बार में एक सवाल पूछने वाली चैट | आपने पाँच के जवाब बोलकर दिए |
| Checker | offline Python script | हर flag ठीक किया या समझाया गया |

आपका CV अलग काम है। अगर उस पर अभी काम बाकी है, तो पहले [AI से ईमानदार रिज़्यूमे संपादन](@guide:ai-resume-builder) वाली गाइड से करें। यहाँ हम केवल उसी के बारे में बोलने का अभ्यास करते हैं जो पहले से सच है।

## चरण 1: जॉब पोस्ट को सवालों में बदलें

जॉब पोस्ट को इस अनुरोध के साथ नई चैट में कॉपी करें:

```text
यह एक जॉब पोस्ट है। वे पाँच कौशल गिनाओ जो इसमें सबसे साफ़ माँगे गए हैं।
हर एक के लिए पोस्ट के शब्द उद्धृत करो, फिर उसे परखने वाला एक
इंटरव्यू सवाल दो। शर्तें गढ़ो मत।
```

उद्धरणों को खुद पोस्ट से मिलाएँ। model ऐसी शर्त जोड़ सकता है जो सामान्य लगती है पर वहाँ है नहीं, जो [AI hallucination](@guide:hallucination) का ही एक रूप है। सीधे सवाल भी जोड़ें: यही भूमिका क्यों, आप क्यों छोड़ रहे हैं या आपके पास खाली समय क्यों है, और आप उनसे क्या पूछना चाहेंगे।

## चरण 2: चैट से पहले कहानियों का भंडार लिखें

इंटरव्यू के कई सवाल उदाहरण माँगते हैं। एक आम ढाँचा STAR है। [National Careers Service](https://nationalcareers.service.gov.uk/careers-advice/interview-advice/the-star-method) इसे यूँ बताती है:

- **Situation (स्थिति):** वह संदर्भ जिसका आपने सामना किया।
- **Task (ज़िम्मेदारी):** आप किस बात के लिए ज़िम्मेदार थे।
- **Action (कार्रवाई):** आपने कौन से ठोस कदम उठाए।
- **Result (नतीजा):** क्या हुआ और आपने क्या सीखा।

वही पन्ना सलाह देता है कि उदाहरण job description से मिलाएँ और काम, घर या स्वयंसेवा से लें। [MIT का career office](https://capd.mit.edu/resources/the-star-method-for-behavioral-interviews) तीन से पाँच ढलने लायक कहानियाँ तैयार रखने की सलाह देता है। वह यह भी सुझाता है कि जवाब का ज़्यादातर हिस्सा आपकी कार्रवाई पर हो, मोटे तौर पर 60 प्रतिशत, और अपने हिस्से के लिए "मैंने" कहें।

हर कहानी को चार छोटे नोट के रूप में लिखें, पूरी पटकथा नहीं। अगर आपने वेतन वाला काम नहीं किया, तो कोर्स प्रोजेक्ट, क्लब या पारिवारिक ज़िम्मेदारी लें। अगर नतीजे में कोई संख्या नहीं, तो शब्दों में बताएँ कि क्या बदला। संख्या कभी न गढ़ें।

## चरण 3: mock इंटरव्यू चलाएँ

इसे नई चैट में चिपकाएँ, फिर जॉब पोस्ट और अपने नोट जोड़ें:

```text
नीचे दी गई जॉब पोस्ट के लिए interviewer बनो।
नियम:
1. एक ही सवाल पूछो, फिर रुको और मेरे जवाब का इंतज़ार करो।
2. मेरे जवाब के बाद कमज़ोर जगह टटोलने वाला एक follow-up पूछो।
3. जब तक मैं FEEDBACK न लिखूँ, तारीफ़, दोबारा लेखन या अंक मत दो।
4. मेरे अनुभव में कोई तथ्य कभी मत जोड़ो।
5. पाँच सवालों के बाद प्रतिक्रिया दो: मेरे शब्द उद्धृत करो,
   बताओ क्या अस्पष्ट था, और पूछो कि क्या छूटा है।
जॉब पोस्ट: [चिपकाएँ]
मेरी कहानी के नोट: [नाम हटाकर चिपकाएँ]
```

भूमिका देना और साफ़, ठोस निर्देश देना [Anthropic की prompting सलाह](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices) के अनुरूप है, और यह विचार दूसरे assistants पर भी लागू होता है। कोई भी chat assistant इसे आज़मा सकता है। अगर वह फिर भी एक साथ तीन सवाल पूछे, तो नियम 1 दोहराएँ। शब्द बदलने से व्यवहार क्यों बदलता है, यह समझने के लिए देखें [अच्छा प्रॉम्प्ट कैसे लिखें](@guide:prompts)।

टाइमर लगाकर बोलकर जवाब दें, फिर मोटे तौर पर जो कहा उसे टाइप या dictate करें। स्क्रीन से चमकाया हुआ जवाब पढ़ना गलत कौशल सिखाता है। आपके टूल में voice mode हो तो मदद करता है, पर उसकी privacy सेटिंग अलग से जाँचें।

## चरण 4: जवाब offline जाँचें

script यह नहीं बता सकती कि कहानी असरदार है या नहीं। वह कहीं कुछ भेजे बिना यांत्रिक कमियाँ पकड़ सकती है। इसे `interview_check.py` नाम से सहेजें और `python3 interview_check.py` चलाएँ। नमूना कहानी **कोड दिखाने के लिए गढ़ी गई** है। उसकी जगह अपनी रखें। ध्यान दें: यह script केवल अंग्रेज़ी अक्षरों वाला टेक्स्ट गिनती है।

```python
import re

PARTS = ("situation", "task", "action", "result")


def words(text):
    return re.findall(r"[a-z0-9']+", text.lower())


def check(story, facts, max_seconds=120, words_per_minute=130):
    """Return a list of things to look at. An empty list is not a pass mark."""
    flags = []
    for part in PARTS:
        if not story.get(part, "").strip():
            flags.append("missing " + part)
    text = " ".join(story.get(p, "") for p in PARTS)
    total = len(words(text))
    seconds = round(total * 60 / words_per_minute)
    if seconds > max_seconds:
        flags.append(f"too long: about {seconds} s")
    if total and len(words(story.get("action", ""))) / total < 0.4:
        flags.append("action part is thin")
    # "I'm" and "we've" count as "i" and "we", with straight or curly apostrophes
    action = [w.split("'")[0] for w in words(story.get("action", "").replace("\u2019", "'"))]
    if action.count("we") > action.count("i"):
        flags.append("more 'we' than 'I' in action")
    for number in re.findall(r"\d+(?:[.,]\d+)?", text):
        if number not in facts:
            flags.append("unconfirmed number: " + number)
    return flags


draft = {
    "situation": "Our club's sign-up sheet was on paper and names got lost before events.",
    "task": "I was asked to sort out sign-ups.",
    "action": "We made a form. We told people.",
    "result": "Complaints fell by 90 percent.",
}
revised = {
    "situation": "Our club's sign-up sheet was on paper and names got lost.",
    "task": "I had to fix sign-ups before the next event.",
    "action": ("I asked two organisers what information they needed. I built an online form, "
               "tested it with three members, removed a confusing question, and I wrote "
               "a short note explaining how to use it."),
    "result": "At the next event the organisers had one list. I learned to test before announcing.",
}
confirmed = set()  # numbers you can prove, as strings

for name, story in (("draft", draft), ("revised", revised)):
    print(name, check(story, confirmed))

assert "unconfirmed number: 90" in check(draft, confirmed)
assert "action part is thin" in check(draft, confirmed)
assert check(revised, confirmed) == []
assert check({}, set())[:4] == ["missing " + p for p in PARTS]
```

यह छापता है:

```text
draft ['action part is thin', "more 'we' than 'I' in action", 'unconfirmed number: 90']
revised []
```

130 शब्द प्रति मिनट की बोलने की रफ़्तार और दो मिनट की सीमा इस अभ्यास की मान्यताएँ हैं, मानक नहीं। एक बार अपना समय नापें और इन्हें बदलें। 40 प्रतिशत की रेखा MIT के सुझाव से जानबूझकर ढीली है, ताकि केवल साफ़ तौर पर पतले action हिस्से पकड़े जाएँ।

## चरण 5: काम आने वाली प्रतिक्रिया माँगें

FEEDBACK लिखें, फिर ठोस बातों पर ज़ोर दें:

```text
मेरे हर जवाब के लिए: एक अस्पष्ट वाक्य उद्धृत करो,
बताओ कि सवाल के किस हिस्से का जवाब मैंने नहीं दिया, और मुझसे
एक ऐसा सवाल पूछो जिसका जवाब उसे मज़बूत बनाए।
कोई आदर्श जवाब मत लिखो।
```

आदर्श जवाब के बजाय सवाल माँगने से शब्द आपके रहते हैं। अगर assistant फिर भी दोबारा लिख दे, तो पंक्ति-दर-पंक्ति मिलाएँ और हर वह दावा हटाएँ जो आपने नहीं दिया था।

लहज़े या आत्मविश्वास पर टिप्पणियों को सावधानी से लें। text chat ने आपकी आवाज़ नहीं सुनी। फ़ोन पर खुद को रिकॉर्ड करें और एक बार रफ़्तार, भराव वाले शब्द और दबते हुए वाक्यांत सुनें।

## चरण 6: कठिन रूप में दोहराएँ

बदलावों के साथ दूसरा दौर चलाएँ:

1. अपने नोट नज़र से हटा दें।
2. AI से सवालों का क्रम बदलने को कहें।
3. आपकी की हुई किसी गलती पर एक सवाल माँगें।
4. एक ऐसा सवाल माँगें जिसका जवाब आप न दे सकें, और ईमानदारी से यह कहने का अभ्यास करें।
5. अंत में भूमिका के बारे में अपने दो सवाल पूछें।

"मुझे नहीं पता" के लिए सीधा ढाँचा काम करता है: बताएँ कि क्या नहीं जानते, उससे मिलता-जुलता क्या जानते हैं, और पता कैसे करेंगे।

## अपनी privacy बचाएँ

चिपकाने से पहले अपना पता, फ़ोन नंबर, पहचान संख्याएँ और दूसरों के नाम हटाएँ। ऐसी कोई बात न डालें जिसे आपका मौजूदा या पिछला नियोक्ता गोपनीय मानेगा। ChatGPT में [OpenAI का data controls पन्ना](https://help.openai.com/en/articles/7730893-data-controls-faq) नई चैट को training में इस्तेमाल होने से रोकने की सेटिंग और temporary chat विकल्प बताता है। दूसरे टूल अलग हैं, इसलिए हर एक जाँचें। बाकी बातें [privacy settings चेकलिस्ट](@guide:ai-privacy-checklist) और [AI के सुरक्षित इस्तेमाल की चेकलिस्ट](@res:safety) में हैं।

## गहराई में

**शक्की interviewer माँगें।** दोस्ताना model धुंधले जवाब मान सकता है। उससे कहें कि जब भी कोई कार्रवाई अस्पष्ट हो, पूछे "आपने ठीक-ठीक क्या किया?"

**दो सत्रों की तुलना करें।** एक दिन के अंतर से वही पाँच सवाल रखें। लिखें कि कौन से follow-up अब भी आपको फँसाते हैं।

**इंटरव्यू की भाषा का अभ्यास करें।** अगर वह दूसरी भाषा में होगा, तो उसी भाषा में जवाब दें और सुधार दौर के बाद माँगें, बीच में नहीं।

**सीमाएँ जानें।** AI को इस नियोक्ता के अंक देने का तरीक़ा नहीं पता, और कंपनी के बारे में उसकी बताई सार्वजनिक जानकारी पुरानी या गलत हो सकती है। कंपनी के अपने पन्नों पर जाँचें। कोई दोस्त, mentor या career सलाहकार वे बातें पकड़ सकता है जो चैट नहीं पकड़ सकती।

## मुख्य बातें

- पहले सच्ची कहानियाँ लिखें, फिर AI से उन पर सवाल करवाएँ।
- एक बार में एक सवाल, बोलकर जवाब, प्रतिक्रिया बाद में।
- जिन संख्याओं को साबित नहीं कर सकते उन्हें हटाएँ।
- जवाब रटे हुए लगने से पहले रुक जाएँ।

अगर mock से कौशल की कोई कमी दिखी, तो [30 दिन के सीखने के रोडमैप](@guide:ai-learning-roadmap) से उसकी योजना बनाएँ। और दोबारा इस्तेमाल होने वाले प्रॉम्प्ट ढाँचों के लिए [प्रॉम्प्ट टेम्पलेट cheat sheet](@res:prompts) देखें।

## अक्सर पूछे जाने वाले सवाल

### क्या AI बता सकता है कि मैं इंटरव्यू पास करूँगा?

नहीं। वह दूसरे उम्मीदवारों को या नियोक्ता के फ़ैसले के तरीक़े को नहीं जानता। इसे अस्पष्ट जवाब खोजने के लिए इस्तेमाल करें।

### क्या AI के साथ अभ्यास करना धोखा है?

पहले से रिहर्सल करना तैयारी है। चल रहे इंटरव्यू में छिपी मदद लेना अलग बात है, इसलिए नियोक्ता के नियम मानें।

### क्या मुझे सबसे अच्छा जवाब रट लेना चाहिए?

नहीं। National Careers Service स्वाभाविक बोलने की सलाह देती है, और MIT रटी हुई पटकथा के ख़िलाफ़ सलाह देता है। बिंदु याद रखें, वाक्य नहीं।

### अगर मेरे पास काम का अनुभव कम हो?

पढ़ाई, स्वयंसेवा या घर के सच्चे उदाहरण लें, और साफ़ बताएँ कि वे कहाँ से हैं।
