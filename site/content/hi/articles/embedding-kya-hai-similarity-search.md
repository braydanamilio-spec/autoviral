---
id: embeddings
title: Embedding क्या है? चलाने लायक एक छोटी समानता खोज
seo_title: Embedding क्या है? चलाने लायक समानता खोज
description: Embedding टेक्स्ट को संख्याओं की सूची बनाता है ताकि सॉफ़्टवेयर अर्थ की तुलना कर सके। सादे Python में cosine similarity, उसकी कमियाँ और जाँच देखें।
order: 215
category: basics
tags: embedding|अर्थ आधारित खोज|कोसाइन समानता
tagkeys: embeddings|semantic-search|how-ai-works
flow: टेक्स्ट>Embedding मॉडल>वेक्टर>वेक्टर की तुलना>क्रमबद्ध नतीजे
glance: Embedding=संख्याओं की सूची|तुलना=cosine similarity से|नियम=सभी वेक्टर के लिए एक ही मॉडल
anchors: embedding क्या हैं|embedding आसान भाषा में|cosine similarity का उदाहरण|शुरुआती के लिए अर्थ आधारित खोज
sources: Google ML Crash Course: embedding space|https://developers.google.com/machine-learning/crash-course/embeddings/embedding-space;;OpenAI API docs: vector embeddings|https://developers.openai.com/api/docs/guides/embeddings;;Claude docs: embeddings|https://platform.claude.com/docs/en/build-with-claude/embeddings;;Sentence Transformers: semantic search|https://www.sbert.net/examples/sentence_transformer/applications/semantic-search/README.html;;Sentence Transformers: pretrained models|https://www.sbert.net/docs/sentence_transformer/pretrained_models.html
related: llm-explained, tokens, rag, rag-hands-on-tutorial
level: शुरुआती
value: चलाने लायक प्रयोग जो अर्थ-शैली के वेक्टर और सिर्फ़ वर्तनी वाले वेक्टर का अंतर दिखाता है, बताता है कि शब्दों का मेल अर्थ क्यों नहीं, और असली मॉडल परखने का तरीक़ा देता है।
format: experiment
opening: definition-contrast
date: 2027-02-03
publish_at: 2027-02-03T04:00
verified: 2026-12-05
code_test: run
approved: 2026-12-05 owner standing rule 2026-12-04: web articles publish when QA passes; translation reviewed by a separate AI agent (owner decision 2026-12-05 relayed by coordinating session: no native review)
---

**Embedding** संख्याओं की एक सूची है जो टेक्स्ट के किसी टुकड़े (या तस्वीर, या किसी और चीज़) की जगह लेती है। इसे एक मॉडल इस तरह बनाता है कि जुड़े अर्थ वाली चीज़ों को पास-पास की सूचियाँ मिलें। यह न सारांश है, न खुद शब्द। आप थोड़े से गणित से दो सूचियों की तुलना करते हैं, और स्कोर बताता है कि मॉडल उन्हें कितना जुड़ा मानता है। अर्थ के आधार पर खोज के पीछे यही इंजन है।

साधारण खोज से अंतर ही असली बात है। कीवर्ड खोज पूछती है "क्या इन टेक्स्ट में शब्द साझा हैं?"। Embedding खोज पूछती है "क्या मॉडल ने इन टेक्स्ट को एक-दूसरे के पास रखा?"। "I cannot log in" और "Reset your password" में एक भी सार्थक शब्द साझा नहीं, फिर भी इंसान को संबंध तुरंत दिखता है।

## एक नक्शा, सादे शब्दों में

कल्पना करें कि आप वाक्यों को नक्शे पर पिन कर रहे हैं। पासवर्ड वाले वाक्य एक कोने में इकट्ठे होते हैं, रिफ़ंड वाले दूसरे में। Embedding किसी पिन के निर्देशांक हैं। असली नक्शों में दो निर्देशांक होते हैं; embeddings में कहीं ज़्यादा, अक्सर सैकड़ों या हज़ारों।

[Google का Machine Learning Crash Course](https://developers.google.com/machine-learning/crash-course/embeddings/embedding-space) embedding को embedding space का एक वेक्टर बताता है, जहाँ दो चीज़ों की दूरी को उनकी सापेक्ष समानता की तरह पढ़ा जा सकता है। वह यह भी चेताता है कि अकेले आयाम शायद ही कभी "dessertness" (मिठाई-पन) जैसे लेबल जितने समझ में आने वाले होते हैं। इसलिए यह न सोचें कि 17वें स्थान का मतलब "पैसा" होगा।

Embedding मॉडल, [लार्ज लैंग्वेज मॉडल](@guide:llm-explained) के रिश्तेदार हैं, पर आउटपुट अलग होता है। चैट मॉडल टेक्स्ट लिखता है। Embedding मॉडल संख्याएँ लौटाता है। दोनों पहले टेक्स्ट को [टोकन](@guide:tokens) के रूप में पढ़ते हैं।

## लोग इनका क्या इस्तेमाल करते हैं

[OpenAI की embeddings गाइड](https://developers.openai.com/api/docs/guides/embeddings) ऐसे उपयोग गिनाती है:

| उपयोग | किस सवाल का जवाब |
| --- | --- |
| खोज | मेरी क्वेरी से कौन से टेक्स्ट सबसे ज़्यादा जुड़े हैं? |
| समूह बनाना (clustering) | कौन से संदेश समूह बनाते हैं? |
| सुझाव (recommendations) | इस चीज़ जैसा और क्या है? |
| असामान्य चीज़ पहचानना (anomaly detection) | कौन सी चीज़ बाकियों से अलग है? |
| वर्गीकरण (classification) | यह टेक्स्ट किस लेबल के सबसे पास है? |

पाँचों एक ही चाल हैं: चीज़ों को वेक्टर बनाइए, फिर दूरियों की तुलना कीजिए।

## Cosine similarity, एक बार

आम स्कोर है **cosine similarity**: दो तीर कितनी एक ही दिशा में हैं। मिलते स्थानों को गुणा करें, जोड़ें, फिर दोनों लंबाइयों से भाग दें। एक ही दिशा पर 1 मिलता है। समकोण पर 0। लंबाई को अनदेखा किया जाता है, इसलिए `[1, 2]` और `[10, 20]` का स्कोर 1 है।

दो स्थानों वाला हल किया हुआ उदाहरण: `a = [3, 4]` और `b = [4, 3]` लें। मिलते गुणनफल 12 और 12 हैं, कुल 24। हर तीर की लंबाई 5 है। तो स्कोर है 24 भाग 25, यानी 0.96।

OpenAI अपने embeddings के लिए cosine similarity की सलाह देता है और बताता है कि वे लंबाई 1 पर नॉर्मलाइज़ किए होते हैं, इसलिए सादा डॉट प्रोडक्ट वही मान देता है। [Claude का documentation](https://platform.claude.com/docs/en/build-with-claude/embeddings) Voyage AI के embeddings के बारे में यही कहता है, और बताता है कि Anthropic अपना embedding मॉडल नहीं देता।

## प्रयोग: अर्थ बनाम वर्तनी

यह एक छोटी खोज है जिसे आप सिर्फ़ Python से चला सकते हैं। इसके दो हिस्से हैं:

- **अर्थ-शैली के वेक्टर** जो मैंने हाथ से भरे, तीन लेबल वाले स्थानों के साथ। किसी मॉडल ने इन्हें नहीं बनाया। वे दिखाते हैं कि अच्छा embedding मॉडल क्या करने का लक्ष्य रखता है।
- **सिर्फ़ वर्तनी वाले वेक्टर** जो टेक्स्ट से गिने गए: तीन-अक्षर के टुकड़ों की गिनती। ये असली गणनाएँ हैं, और इन्हें अर्थ के बारे में कुछ नहीं पता।

इसे `embed_demo.py` नाम से सहेजें और `python3 embed_demo.py` चलाएँ।

```python
from math import sqrt

# Hand-made teaching vectors, NOT output of any model. Real embeddings are
# produced by a model, are much longer, and their positions have no labels.
# Positions here: [account access, payment, delivery]
DOCS = {
    "Reset your password from the sign-in page.": [0.9, 0.1, 0.0],
    "Refunds go back to the card you paid with.": [0.1, 0.9, 0.2],
    "Parcels can be tracked with your order code.": [0.0, 0.2, 0.9],
}
QUERIES = {
    "I cannot log in": [0.8, 0.0, 0.1],
    "Where is my package?": [0.1, 0.1, 0.8],
    "I want my money back": [0.0, 0.8, 0.1],
}


def cosine(a, b):
    dot = sum(x * y for x, y in zip(a, b))
    return dot / (sqrt(sum(x * x for x in a)) * sqrt(sum(y * y for y in b)))


def search(vector, index):
    return sorted(((cosine(vector, v), text) for text, v in index.items()), reverse=True)


def trigrams(text):
    """Spelling-only vector: counts of 3-character pieces."""
    t = f"  {text.lower()}  "
    counts = {}
    for i in range(len(t) - 2):
        counts[t[i:i + 3]] = counts.get(t[i:i + 3], 0) + 1
    return counts


def sparse_cosine(a, b):
    keys = sorted(set(a) | set(b))
    return cosine([a.get(k, 0) for k in keys], [b.get(k, 0) for k in keys])


print("meaning-style vectors (hand-made):")
for query, vector in QUERIES.items():
    score, best = search(vector, DOCS)[0]
    print(f"  {query!r} -> {best!r} ({score:.2f})")

print("spelling-only vectors (computed):")
for query in QUERIES:
    ranked = sorted(((sparse_cosine(trigrams(query), trigrams(d)), d) for d in DOCS), reverse=True)
    print(f"  {query!r} -> {ranked[0][1]!r} ({ranked[0][0]:.2f})")

assert round(cosine([1, 0], [0, 1]), 6) == 0
assert round(cosine([1, 2], [10, 20]), 6) == 1
assert search(QUERIES["I cannot log in"], DOCS)[0][1].startswith("Reset")
assert search(QUERIES["Where is my package?"], DOCS)[0][1].startswith("Parcels")
assert search(QUERIES["I want my money back"], DOCS)[0][1].startswith("Refunds")
```

यह छापता है:

```text
meaning-style vectors (hand-made):
  'I cannot log in' -> 'Reset your password from the sign-in page.' (0.99)
  'Where is my package?' -> 'Parcels can be tracked with your order code.' (0.99)
  'I want my money back' -> 'Refunds go back to the card you paid with.' (0.99)
spelling-only vectors (computed):
  'I cannot log in' -> 'Parcels can be tracked with your order code.' (0.07)
  'Where is my package?' -> 'Reset your password from the sign-in page.' (0.09)
  'I want my money back' -> 'Refunds go back to the card you paid with.' (0.13)
```

## नतीजा क्या दिखाता है

पहला ब्लॉक इसलिए सफल है क्योंकि मैंने जवाब संख्याओं में लिख दिया था। यह किसी मॉडल के बारे में सबूत नहीं है। यह सिर्फ़ कार्यप्रणाली दिखाता है: जब जुड़े टेक्स्ट के वेक्टर पास हों, तो खोज बस स्कोर से क्रम लगाना है।

दूसरा ब्लॉक असली सबक है। सिर्फ़ वर्तनी से, तीनों क्वेरी ग़लत वाक्य चुनती हैं, लगभग शून्य स्कोर के साथ। जो जोड़े साथ होने चाहिए, उनमें तीन-अक्षर के बहुत कम टुकड़े साझा हैं। इस खाई को पाटना प्रशिक्षित embedding मॉडल का काम है: वह बहुत सारे टेक्स्ट से सीखता है कि कौन सी अभिव्यक्तियाँ साथ जाती हैं, इसलिए आपको खुद स्थानों को लेबल नहीं करना पड़ता।

यह भी देखें कि हर खोज कुछ न कुछ लौटाती है। 0.07 का स्कोर भी "सबसे अच्छा मिलान" देता है। जो सिस्टम कभी "कुछ प्रासंगिक नहीं" न कहे, वह पूरे भरोसे से बकवास दिखाएगा। एक न्यूनतम स्कोर तय करें, और उसे अपने टेस्ट सवालों से चुनें, क्योंकि स्कोर की सीमाएँ मॉडल के बीच अलग होती हैं।

## असली मॉडल लगाएँ

हाथ से बने वेक्टर की जगह मॉडल कॉल रखें। बाकी सब (`cosine` और `search`) वैसा ही रहता है। आपके पास दो मोटे विकल्प हैं:

- **Hosted API।** आप टेक्स्ट भेजते हैं और वेक्टर पाते हैं। कुछ भी निजी भेजने से पहले प्रोवाइडर की डेटा शर्तें और मौजूदा शुल्क जाँचें।
- **लोकल लाइब्रेरी** जैसे Sentence Transformers। उसका [semantic search पेज](https://www.sbert.net/examples/sentence_transformer/applications/semantic-search/README.html) बताता है कि संग्रह और क्वेरी को एक ही space में कैसे embed करें। मॉडल फ़ाइलें एक बार डाउनलोड करनी पड़ती हैं, और गुणवत्ता अलग-अलग होती है।

अंग्रेज़ी के अलावा भाषाओं के लिए बहुभाषी मॉडल देखें। [pretrained मॉडल पेज](https://www.sbert.net/docs/sentence_transformer/pretrained_models.html) कुछ ऐसे मॉडल गिनाता है जो कई भाषाओं में Vietnamese को भी कवर करते हैं, और लीडरबोर्ड पर भरोसा करने की जगह अपने काम पर उम्मीदवार परखने की सलाह देता है।

एक नियम कभी नहीं झुकता: दस्तावेज़ और क्वेरी को **एक ही मॉडल** से embed करें। अलग मॉडल के वेक्टर अलग नक्शों पर रहते हैं। मॉडल बदलें, तो सब कुछ दोबारा embed करें।

कुछ मॉडल जानना चाहते हैं कि टेक्स्ट क्वेरी है या दस्तावेज़। [Sentence Transformers पेज](https://www.sbert.net/examples/sentence_transformer/applications/semantic-search/README.html) छोटे सवाल से लंबे अंश वाली खोज को "asymmetric" कहता है और क्वेरी तथा दस्तावेज़ के अलग तरीक़े देता है। Voyage का `input_type` पैरामीटर इसी तरह के काम आता है।

## भरोसे से पहले परखें

20 असली क्वेरी लिखें और हर एक के लिए चिह्नित करें कि कौन सा टेक्स्ट पहले आना चाहिए। खोज चलाएँ और गिनें कि सही टेक्स्ट कितनी बार पहले आया, और कितनी बार शीर्ष तीन में। कुछ ऐसी क्वेरी जोड़ें जिनका किसी से मिलान नहीं होना चाहिए। फिर उसी सूची पर दो मॉडल की तुलना करें। यह किसी भी [छोटे evaluation](@guide:llm-eval) जैसी ही आदत है।

चूके हुए मामले पढ़ें। आम कारण हैं बहुत छोटे टेक्स्ट, कई विषय मिलाने वाले लंबे टेक्स्ट, अंदरूनी जार्गन और सटीक कोड। `ERR-4012` जैसे कोड के लिए साथ में साधारण कीवर्ड खोज जोड़ें।

## यह RAG में कहाँ बैठता है

Retrieval-augmented generation (RAG) अंश ढूँढने के लिए embedding खोज इस्तेमाल करता है और उन्हें चैट मॉडल को सौंपता है। यह पेज खोज के कदम पर रुकता है। पूरी पाइपलाइन के लिए [शुरुआती के लिए RAG](@guide:rag) पढ़ें और फिर [हैंड्स-ऑन RAG ट्यूटोरियल](@guide:rag-hands-on-tutorial) बनाएँ। अगर पक्का नहीं कि retrieval चाहिए भी या नहीं, तो [prompting, RAG या fine-tuning](@guide:choose-approach) में से चुनने के सवाल पर दूसरे विकल्पों से तुलना करें। [RAG स्टार्टर चेकलिस्ट](@res:rag) पहले प्रोजेक्ट की योजना में मदद करती है।

Embedding के कई उपयोगी प्रोजेक्ट को चैट मॉडल चाहिए ही नहीं: सपोर्ट टिकट को समूह में रखना, लगभग दोहराए सवाल पकड़ना, या जुड़े लेख सुझाना। हर एक का आउटपुट ऐसी सूची है जिसे आप जाँच सकते हैं।

## और गहराई में

**एक बार नॉर्मलाइज़ करें।** सहेजते समय हर वेक्टर को उसकी लंबाई से भाग दें। बाद में cosine similarity बस डॉट प्रोडक्ट है, जो सस्ता है।

**आयाम मेमोरी लेते हैं।** सीधा हिसाब: 100,000 वेक्टर गुणा 1,024 संख्याएँ गुणा 4 बाइट लगभग 410 मेगाबाइट है, किसी भी इंडेक्स से पहले। छोटे वेक्टर जगह बचाते हैं; मापें कि आप कितनी सटीकता खोते हैं। अगर आप OpenAI वेक्टर खुद छोटे करते हैं, तो उसकी गाइड दोबारा नॉर्मलाइज़ करने को कहती है।

**बड़े पैमाने पर खोज।** क्वेरी को हर वेक्टर से मिलाना सरल और सटीक है। Sentence Transformers पेज लगभग दस लाख प्रविष्टियों तक के संग्रह के लिए यह तरीका सुझाता है; उससे आगे approximate nearest neighbour indexes देखें, जो थोड़ी सटीकता के बदले रफ़्तार देते हैं।

**समान होना सच होना नहीं है।** "The shop is open on Sunday" और "The shop is closed on Sunday" एक ही चीज़ के बारे में हैं और उनके स्कोर पास हो सकते हैं। Similarity न सहमति है, न fact checking।

**सहेजे हुए वेक्टर भी डेटा हैं।** उनके साथ वही सावधानी और एक्सेस नियम बरतें जो उस टेक्स्ट पर हैं जिससे वे बने।

## इस पेज की सीमाएँ

हाथ से भरे वेक्टर सिर्फ़ ज्यामिति समझाते हैं। मैंने यहाँ कोई असली embedding मॉडल नहीं चलाया, इसलिए यह पेज कोई दावा नहीं करता कि कोई मॉडल आपके वाक्यों को कैसे स्कोर करेगा। किसी पर निर्भर होने से पहले अपनी टेस्ट सूची चलाएँ।

## मुख्य बातें

- Embedding संख्याओं की सूची है, इस तरह रखी कि जुड़ी चीज़ें पास बैठें।
- Cosine similarity दिशा की तुलना करती है, लंबाई की नहीं।
- दस्तावेज़ और क्वेरी के लिए एक ही मॉडल इस्तेमाल करें।
- हर खोज एक शीर्ष नतीजा लौटाती है, इसलिए थ्रेशोल्ड तय करें और परखें।
- समान होने का मतलब सही होना नहीं।

## अक्सर पूछे जाने वाले सवाल

### क्या embedding और token एक ही हैं?

नहीं। टोकन टेक्स्ट का वह टुकड़ा है जिसे मॉडल पढ़ता है। Embedding किसी चीज़ का वर्णन करने वाला वेक्टर है, और वह चीज़ पूरा वाक्य या दस्तावेज़ भी हो सकती है।

### क्या मुझे वेक्टर डेटाबेस चाहिए?

छोटे संग्रह के लिए नहीं। सीखने और परखने के लिए मेमोरी में एक सूची और ऊपर वाला `search` फ़ंक्शन काफ़ी हैं।

### क्या embedding से टेक्स्ट वापस निकाला जा सकता है?

Embedding डिकोड करने के लिए नहीं बनाया गया, पर उसे गुमनाम न मानें। उसे स्रोत टेक्स्ट की तरह सुरक्षित रखें।

### मेरा सबसे अच्छा मिलान ग़लत क्यों है?

अक्सर टेक्स्ट का टुकड़ा कई विषय समेटता है, मॉडल आपकी भाषा में कमज़ोर है, या क्वेरी में सटीक कोड है। चूके मामले देखें और जहाँ शब्द ठीक-ठीक मिलने ज़रूरी हों वहाँ कीवर्ड खोज जोड़ें।

आगे: [RAG इस खोज को कैसे इस्तेमाल करता है](@guide:rag)।
