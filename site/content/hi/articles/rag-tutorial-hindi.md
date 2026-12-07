---
id: rag-hands-on-tutorial
title: RAG ट्यूटोरियल: AI को अपनी हैंडबुक सिखाएँ
description: RAG ट्यूटोरियल चरण-दर-चरण: हैंडबुक को टुकड़ों में बाँटें, एम्बेड करके खोजें, फिर AI से अपने ही दस्तावेज़ों के आधार पर स्रोत सहित जवाब लें।
date: 2026-12-25
publish_at: 2026-12-25T04:00
order: 111
category: agents-tools
tags: RAG ट्यूटोरियल|embedding|नॉलेज बेस
tagkeys: rag-tutorial|embeddings|knowledge-base
flow: दस्तावेज़ जुटाएँ>टुकड़ों में बाँटें>एम्बेड करके रखें>सबसे मेल खाते निकालें>स्रोत सहित जवाब
glance: मूल विचार=पहले खोजें, फिर जवाब दें|सबसे कठिन=अच्छे टुकड़े और साफ़ दस्तावेज़|सुरक्षा जाँच=स्रोत बताएँ और जाँचें
anchors: RAG ट्यूटोरियल|RAG ट्यूटोरियल हिंदी में|RAG सिस्टम कैसे बनाएँ|RAG कैसे बनाएँ|retrieval-augmented generation ट्यूटोरियल
sources: Lewis et al., Retrieval-Augmented Generation for Knowledge-Intensive NLP Tasks (arXiv)|https://arxiv.org/abs/2005.11401;;Anthropic: Introducing Contextual Retrieval|https://www.anthropic.com/news/contextual-retrieval;;OpenAI API docs: vector embeddings|https://developers.openai.com/api/docs/guides/embeddings;;Anthropic: prompting best practices|https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices
code_test: run
code_data: handbook.md
related: rag, context, embeddings, mcp-server-tutorial, hallucination
level: मध्यम
verified: 2026-12-02
value: बिना किसी बाहरी लाइब्रेरी के चलने वाली टुकड़े बनाने और खोजने की स्क्रिप्ट, recall@k टेस्ट, टुकड़े बनाने और खोज के विकल्पों की निर्णय तालिका, और वे सुरक्षा जोखिम (prompt injection, एक्सेस कंट्रोल) जिन्हें ज़्यादातर ट्यूटोरियल छोड़ देते हैं।
format: mini-project
opening: quote-from-docs
approved: 2026-12-05 owner standing rule 2026-12-04: web articles publish when QA passes; translation reviewed by a separate AI agent (owner decision 2026-12-05 relayed by coordinating session: no native review)
---

जिस शोध-पत्र ने RAG को यह नाम दिया, यानी [Lewis और साथियों](https://arxiv.org/abs/2005.11401) का पेपर, वह पहले से प्रशिक्षित टेक्स्ट जनरेटर को दस्तावेज़ों की खोजी जा सकने वाली स्मृति के साथ जोड़ता है। इससे मॉडल केवल रटी हुई बातों पर टिके रहने के बजाय चीज़ें देख सकता है (यह पेपर के सार का हमारा अपने शब्दों में रूप है)। retrieval-augmented generation का पूरा विचार यही है, और आप एक घंटे से कम में इसका काम करने वाला छोटा रूप बना सकते हैं। यह **चरण-दर-चरण RAG ट्यूटोरियल** एक मिनी-प्रोजेक्ट है: पाँच पड़ाव, हर एक का नतीजा आप जाँच सकते हैं।

अगर पहले अवधारणा समझनी हो, तो हमारी [शुरुआती लोगों के लिए RAG की व्याख्या](@guide:rag) पढ़ें।

## आप क्या बनाएँगे, और क्या चाहिए

आप एक छोटा असिस्टेंट बनाएँगे जो स्टाफ़ हैंडबुक से जुड़े सवालों के जवाब देता है और इस्तेमाल किया गया सेक्शन बताता है। इसके दो चरण हैं: **इंडेक्सिंग** (दस्तावेज़ को टुकड़ों में बाँटें, हर टुकड़े को embedding नाम के संख्यात्मक फ़िंगरप्रिंट में बदलें, सहेजें) और **जवाब देना** (सवाल को एम्बेड करें, सबसे क़रीबी टुकड़े खोजें, उन्हें प्रॉम्प्ट में चिपकाएँ, मॉडल से कहें कि केवल उन्हीं से जवाब दे)।

आपको चाहिए Python 3 (केवल स्टैंडर्ड लाइब्रेरी), एक टेक्स्ट एडिटर, और चाहें तो एक चैट असिस्टेंट जिसमें आख़िरी प्रॉम्प्ट चिपका सकें। समय: 30 से 60 मिनट। इस प्रोजेक्ट में embedding वाला चरण एक खिलौना bag-of-words विकल्प है, ताकि सब कुछ ऑफ़लाइन चले। पड़ाव 5 बताता है कि असली embedding मॉडल कहाँ जुड़ता है। अगर पक्का नहीं कि RAG सही औज़ार है, तो अंत के पास "कब लागू नहीं होता" वाला नोट देखें।

नीचे की हर चीज़ हमने 2026-12-02 को Python 3 वातावरण में खुद चलाई। दिखाए गए आउटपुट वही हैं जो हमने छोटी नमूना फ़ाइल पर देखे, आपके दस्तावेज़ों के बारे में कोई दावा नहीं।

## पड़ाव

### पड़ाव 1: एक छोटी, साफ़ स्रोत फ़ाइल बनाएँ

इसे `handbook.md` नाम से सहेजें। यह इस ट्यूटोरियल के लिए गढ़ी गई उदाहरण हैंडबुक है (अंग्रेज़ी में, क्योंकि नीचे का कोड केवल लैटिन अक्षर और अंक ही पहचानता है):

```text
# Annual leave
Full-time staff get 25 days of paid annual leave per year. Request leave in the HR portal at least 14 days before the first day off. Leave of more than 10 days in a row needs written approval from your department head.

# Remote work
Staff may work from home up to 3 days per week. Core hours are 10:00 to 15:00 local time. Agree your home days with your manager each quarter.

# Expenses
Submit expense claims within 30 days of purchase, with a receipt. Purchases above 200 euros need approval from your manager before you buy. Meals while travelling are reimbursed up to 40 euros per day.

# Security
Use the company password manager. Report a lost laptop to the IT desk within 2 hours. Never paste customer data into public AI tools.
```

अपेक्षित नतीजा: चार सेक्शन वाली फ़ाइल। अपने दस्तावेज़ों में शीर्षक रहने दें (वे अर्थ ढोते हैं), दोहराव और पुराने संस्करण हटाएँ, स्कैन को OCR से असली टेक्स्ट में बदलें, और हवाले के लिए फ़ाइल का नाम, सेक्शन और तारीख़ नोट करें। पहले गोपनीयता जाँचें; देखें [AI का सुरक्षित इस्तेमाल](@guide:safety)।

### पड़ाव 2: शीर्षकों के हिसाब से टुकड़े करें

इसे `rag.py` नाम से सहेजें। यह markdown शीर्षकों पर बाँटता है, फिर आपस में कुछ ओवरलैप करती शब्द-खिड़कियों में, और शीर्षक को metadata के रूप में रखता है:

```python
import math, re
from collections import Counter

def chunk(text, max_words=120, overlap=20):
    out = []
    for section in re.split(r"\n(?=#{1,3} )", text):
        title = section.splitlines()[0].lstrip("# ").strip() if section.strip() else ""
        words = section.split()
        for i in range(0, max(len(words), 1), max_words - overlap):
            piece = " ".join(words[i:i + max_words])
            if piece:
                out.append({"heading": title, "text": piece})
            if i + max_words >= len(words):
                break
    return out

def embed(texts):  # TODO: swap for a real embedding model
    return [Counter(re.findall(r"[a-z0-9]+", t.lower())) for t in texts]

def cosine(a, b):
    dot = sum(a[w] * b[w] for w in a if w in b)
    na = math.sqrt(sum(v * v for v in a.values()))
    nb = math.sqrt(sum(v * v for v in b.values()))
    return dot / (na * nb) if na and nb else 0.0

def search(question, chunks, vectors, k=3):
    q = embed([question])[0]
    return sorted(range(len(chunks)), key=lambda i: cosine(q, vectors[i]), reverse=True)[:k]

def recall_at_k(tests, chunks, vectors, k=3):
    """tests = [(question, expected_heading), ...]"""
    hits = sum(any(chunks[i]["heading"] == want for i in search(q, chunks, vectors, k))
               for q, want in tests)
    return hits / len(tests)
```

इसे फ़ाइल के नीचे जोड़ें, फिर `python3 rag.py` चलाएँ:

```python
chunks = chunk(open("handbook.md").read())
vectors = embed([c["text"] for c in chunks])
print(len(chunks), "chunks:", [c["heading"] for c in chunks])
```

अपेक्षित नतीजा (जो हमने देखा): `4 chunks: ['Annual leave', 'Remote work', 'Expenses', 'Security']`। हर सेक्शन 120 शब्दों से छोटा है, इसलिए हर एक का एक टुकड़ा। लंबे सेक्शन में आपको एक शीर्षक के कई टुकड़े दिखेंगे।

### पड़ाव 3: खोजें और सबसे ऊपर का मेल पढ़ें

फ़ाइल के अंत में जोड़ें:

```python
q = "How many days can I work from home?"
for i in search(q, chunks, vectors, 2):
    print("[%s] %s" % (chunks[i]["heading"], chunks[i]["text"]))
```

अपेक्षित नतीजा (जो हमने देखा): पहली पंक्ति `[Remote work]` से शुरू होती है और उसमें "up to 3 days per week" है। दूसरा मेल `[Annual leave]` था, जो याद दिलाता है कि दूसरा स्थान अक्सर शोर होता है।

### पड़ाव 4: शक्की की तरह परखें

ज़्यादातर RAG सिस्टम खोज (retrieval) में ही चूकते हैं, इसलिए प्रॉम्प्ट छूने से पहले इसे नापें। ऐसे सवाल जोड़ें जिनका स्रोत सेक्शन आपको पता है:

```python
tests = [
    ("How many days of annual leave do I get?", "Annual leave"),
    ("How far ahead must I request holiday?", "Annual leave"),
    ("How many days can I work from home?", "Remote work"),
    ("What is the limit for meals on a business trip?", "Expenses"),
    ("Who do I tell if I lose my laptop?", "Security"),
]
print("recall@1", recall_at_k(tests, chunks, vectors, 1))
print("recall@3", recall_at_k(tests, chunks, vectors, 3))
```

अपेक्षित नतीजा (जो हमने देखा): `recall@1 0.8` और `recall@3 1.0`। एक सवाल पहले स्थान पर चूका: भोजन वाला सवाल "Security" पर गया, क्योंकि खिलौना embedding साझा शब्दों का मिलान करता है, और "meals", "business", "trip" Expenses के टेक्स्ट में नहीं हैं, जहाँ "travelling" लिखा है। यह चूक ही सबक़ है, आपकी कॉपी का बग नहीं। असली embedding मॉडल अर्थ पकड़ता है और इसे बेहतर सँभालना चाहिए; मानने के बजाय नापकर पता करें। अपने दस्तावेज़ों पर 15 से 30 असली सवाल लगाएँ, और कुछ ऐसे भी जोड़ें जिनका कोई जवाब ही न हो। खोज, स्रोत के प्रति ईमानदारी, इनकार, हवाले, और नीति बदलने पर इंडेक्स अपडेट करने का तरीक़ा जाँचें।

### पड़ाव 5: जवाब वाला प्रॉम्प्ट जोड़ें

ऊपर के टुकड़े इस टेम्पलेट में चिपकाएँ और किसी भी चैट असिस्टेंट को भेजें। हर हिस्सा क्यों है, यह हमारी [प्रॉम्प्ट लिखने की गाइड](@guide:prompts) और [prompt engineering गाइड](@guide:prompt-engineering-guide) बताती हैं, और [Anthropic की prompting की सर्वोत्तम पद्धतियाँ](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices) भी:

```text
You are an assistant for our staff handbook. Answer the question using only the
excerpts below. If the answer is not in the excerpts, say "I could not find this
in the handbook." After each claim, cite the source in brackets with section name.

Excerpts:
[Remote work] Staff may work from home up to 3 days per week. ...

Question: How many days can I work from home?
```

अपेक्षित नतीजा: "Up to 3 days per week [Remote work]" जैसा जवाब। फिर कुछ ऐसा पूछें जो हैंडबुक में नहीं है, जैसे parental leave नीति (माता-पिता की छुट्टी)। अपेक्षा: इनकार वाला वाक्य। अगर मॉडल याददाश्त से जवाब दे, तो "केवल अंशों से" वाला निर्देश कड़ा करें। आगे बढ़ने के लिए `embed` की जगह असली embedding मॉडल की कॉल रखें; टुकड़ों और सवालों के लिए वही मॉडल रखें, उसका नाम दर्ज करें, और मॉडल बदलें तो सब दोबारा एम्बेड करें। [OpenAI की embeddings गाइड](https://developers.openai.com/api/docs/guides/embeddings) पढ़ने लायक़ एक संदर्भ है।

## काम नहीं किया

| लक्षण | संभावित कारण | आज़माएँ |
| --- | --- | --- |
| सही दस्तावेज़, ग़लत पैराग्राफ़ | टुकड़े बहुत बड़े | शीर्षकों के साथ छोटे टुकड़े |
| जवाब बीच विचार में कटा | टुकड़े बहुत छोटे, ओवरलैप नहीं | ज़्यादा ओवरलैप, शीर्षक टुकड़े में रखें |
| कोड और सटीक शब्द छूटते हैं | embeddings उन्हें धुँधला करते हैं | keyword खोज जोड़ें (hybrid) |
| सही टुकड़ा छठे स्थान पर | कमज़ोर रैंकिंग | reranking, या k बढ़ाएँ |
| मॉडल अंशों को अनदेखा करता है | प्रॉम्प्ट में सीमा नहीं | "केवल अंशों से" और इनकार वाक्य जोड़ें |
| `FileNotFoundError` | ग़लत फ़ोल्डर | `handbook.md` वाले फ़ोल्डर से चलाएँ |

hybrid खोज या reranking तभी जोड़ें जब बुनियादी रूप चलने लगे और आप फ़र्क़ नाप सकें।

## गहराई में: टुकड़े का संदर्भ, सुरक्षा, लागत और सीमाएँ

**खोया संदर्भ।** टुकड़ा अपने मूल दस्तावेज़ का संदर्भ खो सकता है। [contextual retrieval](https://www.anthropic.com/news/contextual-retrieval) पर Anthropic की पोस्ट इंडेक्स करने से पहले एक छोटी व्याख्या जोड़ती है कि टुकड़ा कहाँ फ़िट होता है। वह बताती है कि संदर्भ जोड़ने और keyword व embedding खोज को मिलाने से Anthropic के अपने परीक्षणों में विफल खोजें घटीं (जैसे ऊपर के 20 टुकड़ों के लिए 5.7% से 2.9%, और reranking के साथ और कम)। इन्हें कंपनी के अपने डेटा के नतीजे मानें, और अपने डेटा पर नापें।

**सुरक्षा।** खोजकर निकाले गए टेक्स्ट को अविश्वसनीय मानें: किसी दस्तावेज़ में मॉडल के लिए निर्देश हो सकते हैं (prompt injection)। खोज के समय ही एक्सेस कंट्रोल लागू करें ताकि लोगों को केवल वही टुकड़े मिलें जिन्हें वे पढ़ सकते हैं। दर्ज करें कि हर जवाब में कौन से टुकड़े लगे।

**लागत, एक गणना के रूप में।** embedding की लागत लगभग (सभी टुकड़ों के कुल टोकन) x (प्रदाता की प्रति टोकन क़ीमत) है, एक बार, साथ में बदलाव पर दोबारा embedding। tokenizer से टोकन गिनें (देखें [टोकन](@guide:tokens)) और मौजूदा क़ीमत जाँचें। जवाब की लागत हर सवाल पर k x टुकड़े के आकार के साथ बढ़ती है, और टुकड़े [कॉन्टेक्स्ट विंडो](@guide:context) घेरते हैं।

**ताज़ा डेटा।** अगर चाहें कि असिस्टेंट किसी तय फ़ोल्डर के बजाय टूल से डेटा लाए, तो हमारा [MCP सर्वर ट्यूटोरियल](@guide:mcp-server-tutorial) देखें। RAG हैलुसिनेशन घटाता है पर ख़त्म नहीं करता; देखें [AI हैलुसिनेशन](@guide:hallucination)।

**यह सलाह कब लागू नहीं होती।** अगर पूरी हैंडबुक मॉडल की कॉन्टेक्स्ट विंडो में आराम से आ जाती है और शायद ही बदलती है, तो उसे सीधे चिपकाना पाइपलाइन बनाने से बेहतर हो सकता है। अगर आपको कुल योग जैसे सटीक, संरचित जवाब चाहिए, तो डेटाबेस क्वेरी बेहतर औज़ार है। बिना कोड वाला रास्ता, जैसे स्रोत-आधारित असिस्टेंट में फ़ाइलें अपलोड करना, निजी प्रयोगों के लिए ठीक है, पर टुकड़े बनाने और खोज पर नियंत्रण कम मिलता है। लागत और सीमाएँ अलग-अलग होती हैं, इसलिए क़ीमत जाँचें, और हमारी [सबसे अच्छे मुफ़्त AI टूल](@guide:best-free-ai-tools) वाली सूची देखें।

## एक चेकलिस्ट से शुरू करें

इसे असली दस्तावेज़ों पर लगाने से पहले हमारी मुफ़्त [RAG शुरुआती चेकलिस्ट](@res:rag) देख लें। यह ऊपर के पड़ावों को दस्तावेज़, टुकड़े, परीक्षण और सुरक्षा वाली एक पन्ने की योजना में बदलती है, ताकि समस्याएँ सहकर्मियों के सामने नहीं, काग़ज़ पर पकड़ी जाएँ।

## मुख्य बातें

- RAG पहले आपके दस्तावेज़ों के काम के हिस्से खोजता है, फिर मॉडल से उन्हीं से जवाब माँगता है।
- क्रम है: साफ़ दस्तावेज़, टुकड़े, embeddings, खोज, हवाले वाला प्रॉम्प्ट, परीक्षण।
- प्रॉम्प्ट बदलने से पहले recall टेस्ट से खोज को नापें।
- मॉडल से कहें कि केवल अंशों से जवाब दे, और कुछ न मिले तो बताए।
- बिना जवाब वाले सवालों से भी परखें; RAG हैलुसिनेशन घटाता है, ख़त्म नहीं करता।

## अक्सर पूछे जाने वाले सवाल

### सरल शब्दों में RAG क्या है?

RAG का मतलब है retrieval-augmented generation। सिस्टम आपके दस्तावेज़ों में सवाल से सबसे जुड़े अंश खोजता है और AI को देता है, ताकि वह केवल प्रशिक्षण में सीखी बातों पर टिके रहने के बजाय उन अंशों से जवाब दे।

### क्या RAG सिस्टम बनाने के लिए कोडिंग ज़रूरी है?

पहले प्रयोग के लिए नहीं। कुछ असिस्टेंट आपको फ़ाइलें अपलोड करके हवालों के साथ सवाल पूछने देते हैं। टुकड़े, खोज और लागत पर ज़्यादा नियंत्रण के लिए अगला चरण एक छोटी स्क्रिप्ट या low-code वर्कफ़्लो है।

### RAG और fine-tuning में क्या अंतर है?

RAG सवाल के समय मॉडल को ताज़ा जानकारी देता है और दस्तावेज़ बदलकर आसानी से अपडेट होता है। Fine-tuning अतिरिक्त प्रशिक्षण से मॉडल का व्यवहार बदलता है, और बदलते तथ्यों के बजाय शैली या प्रारूप के लिए ज़्यादा उपयुक्त है।

### मेरे टुकड़े कितने बड़े होने चाहिए?

कोई एक सबसे अच्छा आकार नहीं है। ऐसे टुकड़ों से शुरू करें जिनमें हर एक में एक पूरा विचार हो, जैसे एक सेक्शन या कुछ पैराग्राफ़। थोड़ा ओवरलैप जोड़ें, और बदलने से पहले असली सवालों पर खोज परखें।

### क्या RAG से AI का हैलुसिनेशन बंद हो जाता है?

जोखिम घटता है क्योंकि सही टेक्स्ट मॉडल के सामने होता है, पर ख़त्म नहीं होता। ख़राब खोज, ग़ायब दस्तावेज़ या कमज़ोर प्रॉम्प्ट अब भी ग़लत जवाब दे सकते हैं। इसलिए हवाले अनिवार्य रखें और अहम दावे जाँचें।
