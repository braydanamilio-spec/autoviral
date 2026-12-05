---
id: embeddings
title: Embedding क्या है? चलाने लायक एक छोटी similarity search
seo_title: Embedding क्या है? चलाने लायक similarity search
description: Embedding टेक्स्ट को संख्याओं की सूची बनाता है ताकि software अर्थ की तुलना कर सके। सादे Python में cosine similarity, उसकी कमियाँ और जाँच देखें।
order: 215
category: basics
tags: एम्बेडिंग|semantic search|AI कैसे काम करता है
tagkeys: embeddings|semantic-search|how-ai-works
flow: टेक्स्ट>Embedding model>Vector>Vectors की तुलना>क्रमबद्ध नतीजे
glance: Embedding=संख्याओं की सूची|तुलना=cosine similarity से|नियम=सभी vectors के लिए एक ही model
anchors: embeddings क्या हैं|embeddings आसान भाषा में|cosine similarity उदाहरण|शुरुआती के लिए semantic search
sources: Google ML Crash Course: embedding space|https://developers.google.com/machine-learning/crash-course/embeddings/embedding-space;;OpenAI API docs: vector embeddings|https://developers.openai.com/api/docs/guides/embeddings;;Claude docs: embeddings|https://platform.claude.com/docs/en/build-with-claude/embeddings;;Sentence Transformers: semantic search|https://www.sbert.net/examples/sentence_transformer/applications/semantic-search/README.html;;Sentence Transformers: pretrained models|https://www.sbert.net/docs/sentence_transformer/pretrained_models.html
related: llm-explained, tokens, rag, rag-hands-on-tutorial
level: शुरुआती
value: चलाने लायक प्रयोग जो अर्थ-शैली के vectors और सिर्फ़ वर्तनी वाले vectors का अंतर दिखाता है, बताता है कि शब्दों का मेल अर्थ क्यों नहीं, और असली model परखने का तरीका देता है।
format: experiment
opening: definition-contrast
date: 2027-02-03
publish_at: 2027-02-03T04:00
verified: 2026-12-05
code_test: run
approved: 2026-12-05 owner standing rule 2026-12-04: web articles publish when QA passes; translation reviewed by a separate AI agent (owner decision 2026-12-05 relayed by coordinating session: no native review)
---

**Embedding** संख्याओं की एक सूची है जो टेक्स्ट के किसी टुकड़े (या तस्वीर, या किसी और चीज़) की जगह लेती है। इसे एक model इस तरह बनाता है कि जुड़े अर्थ वाली चीज़ों को पास-पास की सूचियाँ मिलें। यह न सारांश है, न खुद शब्द। आप थोड़े से गणित से दो सूचियों की तुलना करते हैं, और score बताता है कि model उन्हें कितना जुड़ा मानता है। अर्थ के आधार पर खोज के पीछे यही engine है।

साधारण खोज से अंतर ही असली बात है। Keyword search पूछती है "क्या इन टेक्स्ट में शब्द साझा हैं?"। Embedding search पूछती है "क्या model ने इन टेक्स्ट को एक-दूसरे के पास रखा?"। "I cannot log in" और "Reset your password" में एक भी सार्थक शब्द साझा नहीं, फिर भी इंसान को संबंध तुरंत दिखता है।

## एक नक्शा, सादे शब्दों में

कल्पना करें कि आप वाक्यों को नक्शे पर pin कर रहे हैं। पासवर्ड वाले वाक्य एक कोने में इकट्ठे होते हैं, refund वाले दूसरे में। Embedding किसी pin के निर्देशांक हैं। असली नक्शों में दो निर्देशांक होते हैं; embeddings में कहीं ज़्यादा, अक्सर सैकड़ों या हज़ारों।

[Google का Machine Learning Crash Course](https://developers.google.com/machine-learning/crash-course/embeddings/embedding-space) embedding को embedding space का एक vector बताता है, जहाँ दो चीज़ों की दूरी को उनकी सापेक्ष समानता की तरह पढ़ा जा सकता है। वह यह भी चेताता है कि अकेले dimensions शायद ही कभी "dessertness" (मिठाई-पन) जैसे labels जितने समझ में आने वाले होते हैं। इसलिए यह न सोचें कि 17वें स्थान का मतलब "पैसा" होगा।

Embedding models, [large language models](@guide:llm-explained) के रिश्तेदार हैं, पर output अलग होता है। Chat model टेक्स्ट लिखता है। Embedding model संख्याएँ लौटाता है। दोनों पहले टेक्स्ट को [tokens](@guide:tokens) के रूप में पढ़ते हैं।

## लोग इनका क्या इस्तेमाल करते हैं

[OpenAI की embeddings गाइड](https://developers.openai.com/api/docs/guides/embeddings) ऐसे उपयोग गिनाती है:

| उपयोग | किस सवाल का जवाब |
| --- | --- |
| Search | मेरी query से कौन से टेक्स्ट सबसे ज़्यादा जुड़े हैं? |
| Clustering | कौन से संदेश समूह बनाते हैं? |
| Recommendations | इस चीज़ जैसा और क्या है? |
| Anomaly detection | कौन सी चीज़ बाकियों से अलग है? |
| Classification | यह टेक्स्ट किस label के सबसे पास है? |

पाँचों एक ही चाल हैं: चीज़ों को vectors बनाओ, फिर दूरियों की तुलना करो।

## Cosine similarity, एक बार

आम score है **cosine similarity**: दो तीर कितनी एक ही दिशा में हैं। मिलते स्थानों को गुणा करें, जोड़ें, फिर दोनों लंबाइयों से भाग दें। एक ही दिशा पर 1 मिलता है। समकोण पर 0। लंबाई को अनदेखा किया जाता है, इसलिए `[1, 2]` और `[10, 20]` का score 1 है।

दो स्थानों वाला हल किया हुआ उदाहरण: `a = [3, 4]` और `b = [4, 3]` लें। मिलते गुणनफल 12 और 12 हैं, कुल 24। हर तीर की लंबाई 5 है। तो score है 24 भाग 25, यानी 0.96।

OpenAI अपने embeddings के लिए cosine similarity की सलाह देता है और बताता है कि वे लंबाई 1 पर normalize किए होते हैं, इसलिए सादा dot product वही value देता है। [Claude का documentation](https://platform.claude.com/docs/en/build-with-claude/embeddings) Voyage AI के embeddings के बारे में यही कहता है, और बताता है कि Anthropic अपना embedding model नहीं देता।

## प्रयोग: अर्थ बनाम वर्तनी

यह एक छोटी खोज है जिसे आप सिर्फ़ Python से चला सकते हैं। इसके दो हिस्से हैं:

- **अर्थ-शैली के vectors** जो मैंने हाथ से भरे, तीन label वाले स्थानों के साथ। किसी model ने इन्हें नहीं बनाया। वे दिखाते हैं कि अच्छा embedding model क्या करने का लक्ष्य रखता है।
- **सिर्फ़ वर्तनी वाले vectors** जो टेक्स्ट से गिने गए: तीन-अक्षर के टुकड़ों की गिनती। ये असली गणनाएँ हैं, और इन्हें अर्थ के बारे में कुछ नहीं पता।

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

यह print करता है:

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

पहला block इसलिए सफल है क्योंकि मैंने जवाब संख्याओं में लिख दिया था। यह किसी model के बारे में सबूत नहीं है। यह सिर्फ़ कार्यप्रणाली दिखाता है: जब जुड़े टेक्स्ट के vectors पास हों, तो खोज बस score से क्रम लगाना है।

दूसरा block असली सबक है। सिर्फ़ वर्तनी से, तीनों queries गलत वाक्य चुनती हैं, लगभग शून्य scores के साथ। जो जोड़े साथ होने चाहिए, उनमें तीन-अक्षर के बहुत कम टुकड़े साझा हैं। इस खाई को पाटना प्रशिक्षित embedding model का काम है: वह बहुत सारे टेक्स्ट से सीखता है कि कौन सी अभिव्यक्तियाँ साथ जाती हैं, इसलिए आपको खुद स्थानों को label नहीं करना पड़ता।

यह भी देखें कि हर खोज कुछ न कुछ लौटाती है। 0.07 का score भी "सबसे अच्छा match" देता है। जो system कभी "कुछ प्रासंगिक नहीं" न कहे, वह पूरे भरोसे से बकवास दिखाएगा। एक न्यूनतम score तय करें, और उसे अपने test सवालों से चुनें, क्योंकि score की सीमाएँ models के बीच अलग होती हैं।

## असली model लगाएँ

हाथ से बने vectors की जगह model call रखें। बाकी सब (`cosine` और `search`) वैसा ही रहता है। आपके पास दो मोटे विकल्प हैं:

- **Hosted API।** आप टेक्स्ट भेजते हैं और vectors पाते हैं। कुछ भी निजी भेजने से पहले provider की data शर्तें और मौजूदा शुल्क जाँचें।
- **Local library** जैसे Sentence Transformers। उसका [semantic search पेज](https://www.sbert.net/examples/sentence_transformer/applications/semantic-search/README.html) बताता है कि संग्रह और query को एक ही space में कैसे embed करें। Model फ़ाइलें एक बार download करनी पड़ती हैं, और गुणवत्ता अलग-अलग होती है।

English के अलावा भाषाओं के लिए multilingual model देखें। [pretrained models पेज](https://www.sbert.net/docs/sentence_transformer/pretrained_models.html) कुछ ऐसे models गिनाता है जो कई भाषाओं में Vietnamese को भी कवर करते हैं, और leaderboard पर भरोसा करने की जगह अपने काम पर candidates परखने की सलाह देता है।

एक नियम कभी नहीं झुकता: documents और query को **एक ही model** से embed करें। अलग models के vectors अलग नक्शों पर रहते हैं। Model बदलें, तो सब कुछ दोबारा embed करें।

कुछ models जानना चाहते हैं कि टेक्स्ट query है या document। [Sentence Transformers पेज](https://www.sbert.net/examples/sentence_transformer/applications/semantic-search/README.html) छोटे सवाल से लंबे passage वाली खोज को "asymmetric" कहता है और query तथा document के अलग methods देता है। Voyage का `input_type` parameter इसी तरह के काम आता है।

## भरोसे से पहले परखें

20 असली queries लिखें और हर एक के लिए चिह्नित करें कि कौन सा टेक्स्ट पहले आना चाहिए। खोज चलाएँ और गिनें कि सही टेक्स्ट कितनी बार पहले आया, और कितनी बार शीर्ष तीन में। कुछ ऐसी queries जोड़ें जिनका किसी से match नहीं होना चाहिए। फिर उसी सूची पर दो models की तुलना करें। यह किसी भी [छोटे evaluation](@guide:llm-eval) जैसी ही आदत है।

चूके हुए मामले पढ़ें। आम कारण हैं बहुत छोटे टेक्स्ट, कई विषय मिलाने वाले लंबे टेक्स्ट, अंदरूनी jargon और सटीक codes। `ERR-4012` जैसे codes के लिए साथ में साधारण keyword search जोड़ें।

## यह RAG में कहाँ बैठता है

Retrieval-augmented generation (RAG) passages ढूँढने के लिए embedding search इस्तेमाल करता है और उन्हें chat model को सौंपता है। यह पेज खोज के कदम पर रुकता है। पूरी pipeline के लिए [शुरुआती के लिए RAG](@guide:rag) पढ़ें और फिर [hands-on RAG ट्यूटोरियल](@guide:rag-hands-on-tutorial) बनाएँ। अगर पक्का नहीं कि retrieval चाहिए भी या नहीं, तो prompting, RAG या fine-tuning में से चुनने के सवाल पर दूसरे विकल्पों से तुलना करें। [RAG starter चेकलिस्ट](@res:rag) पहले प्रोजेक्ट की योजना में मदद करती है।

Embedding के कई उपयोगी प्रोजेक्ट्स को chat model चाहिए ही नहीं: support tickets को समूह में रखना, लगभग दोहराए सवाल पकड़ना, या जुड़े लेख सुझाना। हर एक का output ऐसी सूची है जिसे आप जाँच सकते हैं।

## और गहराई में

**एक बार normalize करें।** सहेजते समय हर vector को उसकी लंबाई से भाग दें। बाद में cosine similarity बस dot product है, जो सस्ता है।

**Dimensions memory लेते हैं।** सीधा हिसाब: 100,000 vectors गुणा 1,024 संख्याएँ गुणा 4 bytes लगभग 410 megabytes है, किसी भी index से पहले। छोटे vectors जगह बचाते हैं; मापें कि आप कितनी accuracy खोते हैं। अगर आप OpenAI vectors खुद छोटे करते हैं, तो उसकी गाइड दोबारा normalize करने को कहती है।

**बड़े पैमाने पर खोज।** Query को हर vector से मिलाना सरल और सटीक है। Sentence Transformers पेज लगभग दस लाख entries तक के संग्रह के लिए यह तरीका सुझाता है; उससे आगे approximate nearest neighbour indexes देखें, जो थोड़ी accuracy के बदले रफ़्तार देते हैं।

**समान होना सच होना नहीं है।** "The shop is open on Sunday" और "The shop is closed on Sunday" एक ही चीज़ के बारे में हैं और उनके scores पास हो सकते हैं। Similarity न सहमति है, न fact checking।

**सहेजे हुए vectors भी data हैं।** उनके साथ वही सावधानी और access नियम बरतें जो उस टेक्स्ट पर हैं जिससे वे बने।

## इस पेज की सीमाएँ

हाथ से भरे vectors सिर्फ़ ज्यामिति समझाते हैं। मैंने यहाँ कोई असली embedding model नहीं चलाया, इसलिए यह पेज कोई दावा नहीं करता कि कोई model आपके वाक्यों को कैसे score करेगा। किसी पर निर्भर होने से पहले अपनी test सूची चलाएँ।

## मुख्य बातें

- Embedding संख्याओं की सूची है, इस तरह रखी कि जुड़ी चीज़ें पास बैठें।
- Cosine similarity दिशा की तुलना करती है, लंबाई की नहीं।
- Documents और queries के लिए एक ही model इस्तेमाल करें।
- हर खोज एक शीर्ष नतीजा लौटाती है, इसलिए threshold तय करें और परखें।
- समान होने का मतलब सही होना नहीं।

## अक्सर पूछे जाने वाले सवाल

### क्या embedding और token एक ही हैं?

नहीं। Token टेक्स्ट का वह टुकड़ा है जिसे model पढ़ता है। Embedding किसी चीज़ का वर्णन करने वाला vector है, और वह चीज़ पूरा वाक्य या दस्तावेज़ भी हो सकती है।

### क्या मुझे vector database चाहिए?

छोटे संग्रह के लिए नहीं। सीखने और परखने के लिए memory में एक सूची और ऊपर वाला `search` function काफ़ी हैं।

### क्या embedding से टेक्स्ट वापस निकाला जा सकता है?

Embedding decode करने के लिए नहीं बनाया गया, पर उसे गुमनाम न मानें। उसे source टेक्स्ट की तरह सुरक्षित रखें।

### मेरा सबसे अच्छा match गलत क्यों है?

अक्सर टेक्स्ट का टुकड़ा कई विषय समेटता है, model आपकी भाषा में कमज़ोर है, या query में सटीक code है। चूके मामले देखें और जहाँ शब्द ठीक-ठीक मिलने ज़रूरी हों वहाँ keyword search जोड़ें।

आगे: [RAG इस खोज को कैसे इस्तेमाल करता है](@guide:rag)।
