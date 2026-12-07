---
title: दुकान के लिए सरल FAQ चैटबॉट बनाएँ, इंसान को सौंपने के साथ
seo_title: FAQ चैटबॉट: दुकान के लिए सरल बॉट बनाएँ
description: दुकान या वेबसाइट के लिए सादे Python में सरल FAQ चैटबॉट: मंज़ूर जवाब, इंसान को साफ़ सौंपना, टेस्ट और उसकी सच्ची सीमाएँ।
tags: चैटबॉट|छोटा व्यापार|Python भाषा
tagkeys: chatbot|small-business|python
flow: सवाल जुटाएँ>इंसान को सौंपना तय करें>कोड चलाएँ>उसे तोड़ें>प्रकाशित करें
glance: ज़रूरत=Python की स्टैंडर्ड लाइब्रेरी|जवाब=सिर्फ़ मंज़ूर टेक्स्ट|पक्का न हो=पूछें या सौंप दें
anchors: FAQ चैटबॉट|वेबसाइट के लिए सरल चैटबॉट|छोटी दुकान के लिए ग्राहक सेवा चैटबॉट|चैटबॉट से इंसान को सौंपना
level: शुरुआती
value: टेस्ट समेत चलाने लायक मिलान-कोड, बराबरी और इंसान को सौंपने वाले मामलों के साथ, और यह साफ़ बयान कि कीवर्ड मिलान कहाँ चूकता है।
order: 241
category: workflows
sources: Python: unicodedata|https://docs.python.org/3/library/unicodedata.html;;EU AI Act Service Desk: Article 50|https://ai-act-service-desk.ec.europa.eu/en/ai-act/article-50;;Claude: hallucination कम करना|https://platform.claude.com/docs/en/test-and-evaluate/strengthen-guardrails/reduce-hallucinations;;OWASP: LLM01 Prompt Injection|https://genai.owasp.org/llmrisk/llm01-prompt-injection/
related: ai-for-small-business, hallucination, clean-csv, ai-music-rights, llm-eval, prompt-injection
format: mini-project
opening: situation
date: 2027-03-16
publish_at: 2027-03-16T04:00
verified: 2026-12-05
code_test: run
id: faq-chatbot
approved: 2026-12-05 owner standing rule 2026-12-04: web articles publish when QA passes; translation reviewed by a separate AI agent (owner decision 2026-12-05 relayed by coordinating session: no native review)
---

कोई ग्राहक रात को पूछता है कि क्या आप सामान भेजते हैं, और सुबह तक कोई जवाब नहीं देता। छोटी दुकान के लिए एक सरल **FAQ चैटबॉट** यह कमी भर सकता है: उसके पास मंज़ूर जवाबों की छोटी सूची रहती है, वह सवाल को उनमें से किसी एक से मिलाता है, और बाक़ी सब कुछ इंसान को सौंप देता है। इसे language model की ज़रूरत नहीं, और यह वापसी नीति गढ़ नहीं सकता, क्योंकि यह सिर्फ़ आपका लिखा टेक्स्ट दोहराता है।

नीचे आप इसे सादे Python में बनाएँगे, परखेंगे और तय करेंगे कि इसे ग्राहकों के सामने कैसे रखें।

## बॉट का प्रकार चुनें

| प्रकार | जवाब कैसे देता है | मुख्य जोखिम |
| --- | --- | --- |
| मेनू बटन | ग्राहक विकल्प पर टैप करता है | खुला टेक्स्ट नहीं सँभाल सकता |
| keyword matcher (यह प्रोजेक्ट) | सबसे क़रीबी मंज़ूर जवाब ढूँढता है | असामान्य शब्दों को ग़लत पढ़ता है |
| आपके दस्तावेज़ों पर language model | नया वाक्य लिखता है | झूठी बातें कह सकता है |

सबसे सरल प्रकार से शुरू करें जो आपके आम सवाल सँभाल ले। बाद में मॉडल जोड़ें तो पहले पढ़ें कि [AI चीज़ें क्यों गढ़ता है](@guide:hallucination)।

## चरण 1: असली सवाल जुटाएँ

वे संदेश देखें जिन्हें इस्तेमाल करने की आपको अनुमति है और उन्हें समूहों में बाँटें। नाम, फ़ोन नंबर और पते हटा दें। खुलने का समय, delivery, return और भुगतान आम समूह हैं, पर वही लें जो आपके अपने ग्राहक पूछते हैं।

हर समूह के लिए एक जवाब लिखें जिसे मालिक मंज़ूर करे। उसे छोटा रखें और तथ्य उसी में रखें। जो चीज़ें अक्सर बदलती हैं, जैसे stock या order की स्थिति, उन्हें तय जवाब न बनाएँ।

## चरण 2: तय करें कि क्या इंसान के पास जाएगा

कोड से पहले यह सूची लिखें:

- पैसे के विवाद और refund;
- टूटा या गुम सामान;
- ग़ुस्सा या शिकायत;
- स्वास्थ्य, सुरक्षा या क़ानूनी मामले;
- ग्राहक का इंसान से बात करने को कहना;
- कोई भी सवाल जिसे बॉट साफ़ न मिला पाए।

इंसान को सौंपा गया मामला सचमुच किसी तक पहुँचना चाहिए। बताएँ कि जवाब कब तक मिलेगा, और queue देखते रहें।

## चरण 3: कोड चलाएँ

इसे `faq_बॉट.py` नाम से सहेजें और `python3 faq_बॉट.py` चलाएँ। यह सिर्फ़ standard library इस्तेमाल करता है। दुकान और उसकी नीतियाँ काल्पनिक हैं।

**हिन्दी के लिए ध्यान दें:** यह कोड सिर्फ़ a–z अक्षरों और 0–9 अंकों को शब्द मानता है, इसलिए देवनागरी में लिखा टेक्स्ट अनदेखा हो जाता है। नमूना डेटा अंग्रेज़ी में ही रखें, या असली ग्राहकों के लिए इस्तेमाल करने से पहले `words` फ़ंक्शन (tokeniser) को हिन्दी के हिसाब से बदलें।

```python
import re
import unicodedata

# Made-up shop data. Replace with your real, approved answers.
FAQ = {
    "hours": ("opening hours open close time",
              "We are open 9:00 to 18:00, Monday to Saturday."),
    "shipping": ("shipping delivery ship long arrive parcel",
                 "Delivery usually takes 2 to 4 working days."),
    "returns": ("return exchange send back size wrong",
                "You can return unused items within 14 days with the receipt."),
    "payment": ("pay payment card cash transfer",
                "We accept bank transfer, card and cash on delivery."),
}
HUMAN = {"refund", "complaint", "broken", "damaged", "angry", "human", "staff"}
HANDOFF = "I will pass this to our staff. Please leave your order number."
UNSURE = "I am not sure I understood. Ask about hours, delivery, returns or payment, or type 'staff'."


def words(text):
    text = unicodedata.normalize("NFD", text.lower())
    text = "".join(c for c in text if not unicodedata.combining(c))
    return set(re.findall(r"[a-z0-9]+", text))


def reply(message):
    asked = words(message)
    if asked & HUMAN:
        return "handoff", HANDOFF
    scores = {key: len(asked & words(keys)) for key, (keys, _) in FAQ.items()}
    best = max(scores.values())
    winners = [key for key, score in scores.items() if score == best]
    if best == 0 or len(winners) > 1:
        return "unsure", UNSURE
    return winners[0], FAQ[winners[0]][1]


TESTS = [
    ("What time do you open?", "hours"),
    ("How long does delivery take?", "shipping"),
    ("Can I exchange the wrong size?", "returns"),
    ("Can I pay by card?", "payment"),
    ("My parcel arrived broken", "handoff"),
    ("I want a refund", "handoff"),
    ("Do you sell gift wrapping?", "unsure"),
    ("Can I pay for shipping?", "unsure"),
]

for message, expected in TESTS:
    intent, text = reply(message)
    assert intent == expected, (message, intent, expected)
    print(f"{message!r} -> {intent}")
print("all", len(TESTS), "tests passed")
```

`words` फ़ंक्शन संदेश को छोटे अक्षरों में बदलता है और Python के [`unicodedata`](https://docs.python.org/3/library/unicodedata.html) module से accent चिह्न हटाता है। `reply` पहले इंसान को सौंपने वाले शब्द खोजता है। न मिलें तो साझा keywords गिनता है और तभी जवाब देता है जब एक विषय जीतता है। बराबरी या शून्य मिलान पर "unsure" आता है। इस script में "unsure" सिर्फ़ संदेश भेजता है, इसलिए आपके असली संस्करण को वह बातचीत staff की queue में भी डालनी चाहिए। इंसान को सौंपने वाले शब्द हूबहू मिलते हैं: "refunds" तब तक "refund" से मेल नहीं खाता जब तक आप उसे जोड़ न दें।

## चरण 4: जान-बूझकर उसे तोड़ें

आठ टेस्ट सिर्फ़ यह दिखाते हैं कि ये आठ संदेश अपेक्षा के अनुसार चलते हैं। ये कुछ नहीं बताते कि असली ग्राहकों के साथ बॉट कितनी बार सही होगा। typos, एक संदेश में दो सवाल, बोलचाल के शब्द और नकार आज़माएँ, जैसे "I do not want to return it"। इस आख़िरी को फिर भी return वाला जवाब मिलेगा, क्योंकि शब्द गिनना अर्थ को नज़रअंदाज़ करता है।

हर बार चूक मिले तो वह संदेश `TESTS` में जोड़ें, फिर keywords बदलें जब तक सारे टेस्ट दोबारा पास न हों। यही आदत [छोटे evaluation set](@guide:llm-eval) में भी है। बिना मिलान वाले संदेश नियमित देखें: वे बताते हैं कि कौन-से जवाब नहीं हैं।

"the" या "you" जैसे बहुत आम शब्द keywords में जोड़ने से बचें। वे ग़लत विषय का score बढ़ा देते हैं।

## चरण 5: ग्राहकों के सामने रखें

script में कोई chat window नहीं है। आम रास्ते हैं: जिस प्लेटफ़ॉर्म पर ग्राहक पहले से आपको संदेश भेजते हैं उसकी auto-reply सुविधा, कोई chat widget सेवा, या `reply` को बुलाने वाली आपकी अपनी छोटी web service। जोड़ने से पहले जाँचें कि प्लेटफ़ॉर्म क्या अनुमति देता है और उसके नियम क्या कहते हैं। खुद जोड़ें तो अगली सीखने की चीज़ें [API क्या है](@guide:what-is-api) और [webhook की जाँच](@guide:webhook) हैं।

जो भी रास्ता चुनें:

- शुरू में बताएँ कि यह स्वचालित सहायक है;
- इंसान तक पहुँचने का साफ़ दिखने वाला तरीक़ा दें;
- chat में password, card नंबर या पहचान दस्तावेज़ न माँगें;
- सिर्फ़ ज़रूरी संदेश रखें, और सीमित करें कि कौन पढ़ सकता है।

disclosure पर, [EU AI Act का Article 50](https://ai-act-service-desk.ec.europa.eu/en/ai-act/article-50) कहता है कि providers को सीधे लोगों से बात करने वाले AI सिस्टम ऐसे बनाने होंगे कि लोगों को पता चले कि वे AI सिस्टम से बात कर रहे हैं, जब तक यह स्पष्ट न हो। नियम-आधारित matcher AI सिस्टम गिना जाता है या नहीं, और जहाँ आप बेचते हैं वहाँ कौन-से नियम लागू हैं, ये सवाल यह गाइड हल नहीं करती। फिर भी ग्राहकों को बताना कि यह स्वचालित है एक समझदार default है, और यह क़ानूनी सलाह नहीं है।

## अगर बाद में language model जोड़ें

मॉडल अलग-अलग शब्दावली बेहतर सँभालता है, पर विफलता के नए तरीक़े लाता है। Anthropic की [hallucination कम करने](https://platform.claude.com/docs/en/test-and-evaluate/strengthen-guardrails/reduce-hallucinations) वाली गाइड सुझाती है कि मॉडल को साफ़ तौर पर "मुझे नहीं पता" कहने की छूट दें। OWASP [prompt injection](https://genai.owasp.org/llmrisk/llm01-prompt-injection/) को ऐसा बताता है जहाँ input मॉडल का व्यवहार अनचाहे ढंग से बदल देता है, और कहता है कि साफ़ नहीं कि कोई अचूक बचाव मौजूद है। उसके उपायों में मॉडल के अधिकार सीमित करना और ऊँचे जोखिम वाले कामों पर इंसानी मंज़ूरी माँगना शामिल है।

सावधान डिज़ाइन आपके मंज़ूर जवाबों को ही अकेला स्रोत रखता है, मॉडल को खुलकर लिखने के बजाय उनमें से चुनने देता है, और उसे कभी refund देने या order बदलने नहीं देता। और जानने के लिए [prompt injection सीमित करना](@guide:prompt-injection) देखें।

## गहराई में

हूबहू शब्दों के बजाय अर्थ से मिलान [embeddings](@guide:embeddings) से संभव है। लंबे दस्तावेज़ों से जवाब देना [चरण-दर-चरण बने retrieval](@guide:rag-hands-on-tutorial) तक ले जाता है। इनमें से किसी से पहले जाँचें कि सरल संस्करण सचमुच विफल हो रहा है: बिना मिलान वाले संदेशों का log बता देता है। दुकान में AI और कहाँ मदद कर सकता है, इसके लिए [छोटे व्यापार के लिए AI टूल](@guide:ai-for-small-business) देखें।

## इसे सही रखें

जवाबों की ज़िम्मेदारी एक व्यक्ति को दें। जब कीमत का नियम, delivery साझेदार या छुट्टियों का कार्यक्रम बदले, उसी दिन बॉट को अपडेट करें और टेस्ट दोबारा चलाएँ। ग़लत स्वचालित जवाब देर से मिले जवाब से महँगा पड़ सकता है। बॉट बंद करने का आसान तरीक़ा रखें।

## अक्सर पूछे जाने वाले सवाल

### क्या मुझे AI मॉडल के लिए पैसे देने होंगे?

इस संस्करण के लिए नहीं। matcher बिना मॉडल या network के चलता है। hosting और chat प्लेटफ़ॉर्म की अपनी शर्तें हैं।

### क्या यह order की स्थिति जाँच सकता है?

जैसा लिखा है, वैसे नहीं। इसके लिए आपके order सिस्टम से connection और यह पुष्टि करने का तरीक़ा चाहिए कि कौन पूछ रहा है, इसलिए शुरू में इसे इंसान को सौंपें।

### शुरुआत में कितने जवाब रखें?

सिर्फ़ वे सवाल जो आपको अक्सर मिलते हैं और जिनका हर बार एक-सा जवाब दे सकते हैं। छोटी, सही सूची सँभालना आसान है।

### अगर दो विषय मेल खाएँ तो?

कोड कहता है कि वह पक्का नहीं है और विषयों की सूची देता है। दो जवाबों में अंदाज़ा लगाना दोबारा पूछने से बुरा है।
