---
id: ai-privacy-checklist
title: AI privacy settings चेकलिस्ट: 10 मिनट की जाँच
description: ChatGPT, Claude और Gemini के लिए AI privacy settings चेकलिस्ट। लगभग दस मिनट में training, memory, history और sharing की समीक्षा करें।
date: 2027-01-15
publish_at: 2027-01-15T04:00
order: 126
category: basics
tags: निजता|सेटिंग्स|सुरक्षा
tagkeys: privacy|settings|safety
flow: सेटिंग खोलें>training जाँचें>memory देखें>history साफ़ करें>आदतें बनाएँ
glance: समय=लगभग दस मिनट|शामिल=ChatGPT, Claude, Gemini|मुख्य विचार=सेटिंग और आदतें
anchors: AI privacy settings चेकलिस्ट|AI privacy settings|ChatGPT privacy settings|AI निजता चेकलिस्ट
sources: OpenAI Help: Data controls in ChatGPT|https://help.openai.com/en/articles/7730893-data-controls-in-chatgpt;;Claude Privacy Center: Is my data used for model training?|https://privacy.claude.com/en/articles/10023580-is-my-data-used-for-model-training;;Google Gemini Help: Gemini Apps Activity|https://support.google.com/gemini/answer/13278892;;NIST AI Risk Management Framework|https://www.nist.gov/itl/ai-risk-management-framework
related: safety, hallucination, context, prompts
level: शुरुआती
verified: 2026-12-02
value: कॉपी-पेस्ट करने लायक local redaction स्क्रिप्ट और green/amber/red डेटा वर्गीकरण तालिका, उन सेटिंग विवरणों पर आधारित जिन्हें हमने 2026-12-02 को प्रदाताओं के help पन्नों से दोबारा जाँचा।
format: checklist
opening: myth
approved: 2026-12-05 owner standing rule 2026-12-04: web articles publish when QA passes; translation reviewed by a separate AI agent (owner decision 2026-12-05 relayed by coordinating session: no native review)
---

मिथक: "मैंने training बंद कर दी, इसलिए मेरी chats निजी हैं।" model improvement बंद करने से बस यह बदलता है कि आगे की बातचीत कैसे इस्तेमाल हो सकती है। इससे सहेजी chats मिटती नहीं, हर system से छिपती नहीं, और जिस खाते में कोई और login कर सकता है उसकी रक्षा नहीं होती। यह **AI privacy settings चेकलिस्ट** आपके मौजूदा खातों की दस मिनट की जाँच है, समूहों में बँटी ताकि आप टिक करते जाएँ। menu के नाम और defaults बदलते हैं, इसलिए कदमों को खोज के शब्द मानें और हर एक को प्रदाता के मौजूदा help पन्ने पर पक्का करें।

कोई सेटिंग संवेदनशील डेटा साझा करने को जोखिम-मुक्त नहीं बनाती। निजता का सबसे अच्छा कदम अब भी यह है कि वह चीज़ पेस्ट ही न करें जिसका रिसना आप झेल न सकें। [AI का सुरक्षित इस्तेमाल](@guide:safety) वाली गाइड और लेख [क्या ChatGPT सुरक्षित है](@guide:is-chatgpt-safe) इसी सोच पर हैं।

## चेकलिस्ट

timer लगाएँ और अपने हर assistant के लिए एक-एक समूह निपटाएँ।

### समूह 1: खाता

- [ ] मुझे पता है कि यह निजी, काम का या स्कूल का खाता है। business और enterprise plans पर अक्सर अलग शर्तें लागू होती हैं, और administrator कुछ सेटिंग नियंत्रित कर सकता है।
- [ ] खाते का password मज़बूत और अलग है और two-step verification चालू है।
- [ ] मैंने वे shared links हटा दिए जिनकी अब ज़रूरत नहीं।
- [ ] मैंने जुड़े apps, plugins और browser extensions देखे और अनुपयोगी हटाए।

### समूह 2: Training और memory

- [ ] मैंने training या "improve the model" सेटिंग ढूँढ ली और सोचकर चुनी।
- [ ] मैंने memory सेटिंग ढूँढी और तय किया कि chats के बीच personalization चाहिए या नहीं।
- [ ] मुझे पता है कौन-सा chat mode temporary या incognito है, और एक बार के संवेदनशील सवालों में उसे लेता हूँ।

### समूह 3: History

- [ ] मैंने तय किया कि chats कितने समय रहें, और जहाँ उपलब्ध हो वहाँ auto-delete लगाया।
- [ ] मैंने निजी विवरण वाली पुरानी chats मिटाईं।
- [ ] मैं समझता हूँ कि chat मिटाने से वह मेरे दृश्य से हटती है, ज़रूरी नहीं कि हर जगह से तुरंत।

### समूह 4: आदतें

- [ ] मैंने अपनी "पेस्ट न करें" सूची लिखी: passwords, card और ID नंबर, स्वास्थ्य डेटा, और हर वह चीज़ जिसकी रक्षा मेरी ज़िम्मेदारी है।
- [ ] पेस्ट करने से पहले नाम, पते और account नंबर छिपाता हूँ (नीचे स्क्रिप्ट)।
- [ ] पूरी फ़ाइल नहीं, सिर्फ़ ज़रूरी अनुच्छेद पेस्ट करता हूँ।
- [ ] कुछ महीनों बाद इसे दोहराने का reminder लगाया है।

## किस assistant में सेटिंग कहाँ हैं

ये नाम लिखते समय के प्रदाताओं के help पन्नों से हैं, पर पहले भी बदले जा चुके हैं।

| Assistant | कहाँ देखें | help पन्ना क्या कहता है | स्रोत |
| --- | --- | --- | --- |
| ChatGPT | Settings, Data controls | निजी Free, Plus और Pro workspaces पर model improvement के लिए साझा करना default रूप से चालू है; "Improve the model for everyone" बंद करें और history बनी रहती है। Memory अलग नियंत्रण है। Temporary chats history, memories और model improvement छोड़ती हैं, पर सुरक्षा के लिए 30 दिन तक रखी जा सकती हैं। | [OpenAI](https://help.openai.com/en/articles/7730893-data-controls-in-chatgpt) |
| Claude | Privacy settings | consumer plans (Free, Pro, Max) पर आप चुनते हैं कि chats और coding sessions Claude को बेहतर बनाएँ या नहीं (इसे Model Improvement कहते हैं)। यह चालू होने पर भी Incognito chats इस्तेमाल नहीं होतीं। flag की गई बातचीत फिर भी सुरक्षा कार्य में लग सकती है। Claude for Work और API की अलग शर्तें हैं। | [Anthropic](https://privacy.claude.com/en/articles/10023580-is-my-data-used-for-model-training) |
| Gemini | Gemini Apps Activity (Keep Activity) | तय करता है कि बातचीत आपके Google खाते में सहेजी जाए या नहीं। defaults खाते और क्षेत्र पर निर्भर हैं। बंद होने पर भी बातचीत सीमित समय तक रखी जा सकती है। auto-delete और "turn off and delete" मौजूद हैं। काम और स्कूल के खाते बदलाव की अनुमति न भी दें। | [Google](https://support.google.com/gemini/answer/13278892) |

## हर नियंत्रण क्या करता है और क्या नहीं

| नियंत्रण | आम तौर पर क्या करता है | क्या नहीं करता |
| --- | --- | --- |
| Training opt-out | आगे की chats से models सुधारना रोकता है | पहले इस्तेमाल या सहेजा डेटा हटाना |
| Memory बंद | chats के बीच personalization रोकता है | अपने आप पुरानी chats मिटाना |
| Temporary या incognito chat | memory और training उपयोग छोड़ती है | सामग्री को हर system से अदृश्य करना |
| Chat मिटाना | आपके दृश्य और history से हटाता है | हर जगह तुरंत मिटने की गारंटी |
| मज़बूत खाता सुरक्षा | किसी को आपके रूप में login से बचाती है | प्रदाता डेटा के साथ क्या करे, यह नियंत्रित करना |

## गहराई में: पहले वर्गीकरण, फिर सफ़ाई

सेटिंग तभी मदद करती हैं जब आपको पता हो कि आप क्या बचा रहे हैं। तीन रंगों का नियम सेकंडों में फ़ैसला करा देता है।

| रंग | उदाहरण | नियम |
| --- | --- | --- |
| हरा | सार्वजनिक पाठ, आपका अपना प्रकाशित लेखन | बेझिझक पेस्ट करें |
| अंबर | आंतरिक नोट्स, नाम, ड्राफ़्ट, ग्राहकों से जुड़ी कोई भी चीज़ | छिपाएँ, temporary mode लें, या मंज़ूर काम का खाता इस्तेमाल करें |
| लाल | Passwords, card और ID नंबर, स्वास्थ्य डेटा, विनियमित या अनुबंध से सुरक्षित डेटा | consumer chat में कभी पेस्ट न करें |

यह Python स्क्रिप्ट पेस्ट करने से पहले आपके अपने कंप्यूटर पर साफ़ दिखने वाले पैटर्न छिपाती है। इसे `scrub.py` नाम से सहेजें और `python3 scrub.py < draft.txt` चलाएँ।

```python
import re, sys

# Order matters: card numbers first, so the phone pattern does not eat them.
PATTERNS = [
    ("EMAIL", r"[\w.+-]+@[\w-]+\.[\w.-]+"),
    ("CARD", r"\b(?:\d[ -]?){13,19}\b"),
    ("IBAN", r"\b[A-Z]{2}\d{2}[A-Z0-9]{11,30}\b"),
    ("PHONE", r"\+?\d[\d\s().-]{7,}\d"),
]

text = sys.stdin.read()
for label, pattern in PATTERNS:
    text = re.sub(pattern, f"[{label}]", text)
print(text, end="")
```

यह नाम, सड़क के पते या मुक्त पाठ में लिखे रहस्य नहीं पकड़ती, इसलिए पेस्ट करने से पहले नतीजा पढ़ें। यह सुरक्षा जाल है, गारंटी नहीं।

लोगों को चौंकाने वाले विवरण, ऊपर के प्रदाता पन्नों से, 2026-12-02 को जाँचे गए (शर्तें बदलती हैं):

- **Temporary का मतलब शून्य retention नहीं।** OpenAI कहता है कि temporary chats सुरक्षा के लिए 30 दिन तक रखी जा सकती हैं, हालाँकि models सुधारने में नहीं लगतीं।
- **Feedback बटन पूरी बातचीत कॉपी कर सकते हैं।** Anthropic का पन्ना कहता है कि thumbs up या down से संबंधित बातचीत पाँच साल तक सहेजी जाती है।
- **Temporary chat सहेजने से उसकी स्थिति बदलती है।** OpenAI के अनुसार सहेजी गई temporary chat आपकी सामान्य सेटिंग मानती है।
- **पेस्ट की सामग्री में निर्देश छिपे हो सकते हैं।** दस्तावेज़ या web पन्नों का छिपा पाठ assistant को मोड़ सकता है, इस जोखिम को prompt injection कहते हैं। जवाब भी जाँचें; [hallucination गाइड](@guide:hallucination) तरीका दिखाती है, और आपने पहले जो लिखा वह बातचीत के context में बना रहता है ([context window गाइड](@guide:context))।

अगर आप काम पर AI इस्तेमाल करते हैं तो पहले नियोक्ता की नीति मानें। निजी विवरण से पूरी तरह बचने वाले प्रॉम्प्ट के लिए [prompting गाइड](@guide:prompts) देखें; prompt engineering की व्यापक गाइड भी उपयोगी है। सबसे अच्छे मुफ़्त AI टूल्स वाला लेख बताता है कि free tiers में आम तौर पर क्या समझौता करना पड़ता है। [NIST AI Risk Management Framework](https://www.nist.gov/itl/ai-risk-management-framework) जोखिम पर सोचने का एक तटस्थ संदर्भ है।

**कब यह लागू नहीं होता।** managed काम या स्कूल खाते पर administrator की नीति और अनुबंध निजी toggles से ऊपर हैं, इसलिए पहले उनसे पूछें। और अगर कोई और आपके खाते में घुस जाए तो कोई सेटिंग नहीं बचाती, इसलिए two-step verification सबसे पहले।

## अभी अपनी जाँच चलाएँ

मुफ़्त [सुरक्षा चेकलिस्ट](@res:safety) प्रिंट करें या सहेजें, हर assistant की सेटिंग खोलें और timer चलते हुए समूह टिक करते जाएँ।

## मुख्य बातें

- निजता के दो हिस्से हैं: प्रदाता की सेटिंग और आप क्या पेस्ट करते हैं।
- हर assistant में training सेटिंग, memory, history और temporary-chat mode खोजें।
- training से बाहर होना आगे के उपयोग पर असर डालता है और सब कुछ नहीं मिटाता।
- खाते का प्रकार मायने रखता है: काम और स्कूल के खातों पर अलग नियम।
- पेस्ट से पहले निजी विवरण छिपाएँ और हर कुछ महीनों में सेटिंग देखें।

## अक्सर पूछे जाने वाले सवाल

### ChatGPT को मेरी chats पर training से कैसे रोकूँ?
ChatGPT की Data controls सेटिंग में सबके लिए model सुधारने वाला विकल्प बंद करें। Temporary Chats भी training में न लगने वाली बताई गई हैं। menu के नाम बदलते हैं, इसलिए OpenAI का मौजूदा help पन्ना देखें।

### क्या training बंद करने से पुरानी बातचीत मिट जाती है?
नहीं। यह आम तौर पर आगे की बातचीत के उपयोग पर असर डालती है, और सहेजी chats आपके मिटाने तक रहती हैं। मिटाना अलग कदम है।

### क्या incognito या temporary chat पूरी तरह निजी है?
नहीं। ये modes आम तौर पर memory और model-improvement उपयोग छोड़ते हैं, पर प्रदाता जवाब देने के लिए बातचीत process कर सकता है, और सुरक्षा समीक्षा के नियम लागू हो सकते हैं। इन्हें रहस्य पेस्ट करने की इजाज़त न समझें।

### क्या काम या स्कूल के AI खाते अलग होते हैं?
अक्सर हाँ। business और education plans के साथ अलग डेटा शर्तें होती हैं, और administrators सेटिंग नियंत्रित कर सकते हैं। अपनी IT टीम से पूछें या plan का दस्तावेज़ पढ़ें।

### AI chat में क्या कभी पेस्ट नहीं करना चाहिए?
Passwords, वित्तीय account नंबर, सरकारी ID नंबर, गोपनीय client डेटा और हर वह चीज़ जिसकी रक्षा आप कानून या अनुबंध से करने को बाध्य हैं। संदेह हो तो छिपाएँ या छोड़ दें।
