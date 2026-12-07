---
id: local-llm
title: Ollama से अपने कंप्यूटर पर AI मॉडल ऑफ़लाइन चलाएँ
description: Ollama से AI मॉडल ऑफ़लाइन चलाएँ: इंस्टॉल करें, मॉडल pull करें, क्लाउड फ़ीचर बंद करें, मेमोरी जाँचें और Python से लोकल API बुलाएँ।
order: 210
category: basics
tags: Ollama|लोकल LLM|शुरुआती
tagkeys: local-llm|beginners
flow: Ollama इंस्टॉल करें>मॉडल pull करें>क्लाउड बंद करें>नेट काटकर परखें>लोकल API बुलाएँ
glance: लोकल पता=127.0.0.1:11434|इंटरनेट चाहिए=डाउनलोड के लिए|मेमोरी जाँच=ollama ps
anchors: AI ऑफ़लाइन चलाएँ|लोकल LLM|Ollama|कंप्यूटर पर AI मॉडल चलाएँ
sources: Ollama quickstart|https://docs.ollama.com/quickstart;;Ollama FAQ|https://docs.ollama.com/faq;;Ollama CLI reference|https://docs.ollama.com/cli;;Ollama API: generate|https://docs.ollama.com/api/generate;;Ollama API: list models|https://docs.ollama.com/api/tags;;Ollama API: authentication|https://docs.ollama.com/api/authentication;;Ollama: context length|https://docs.ollama.com/context-length;;Ollama on GitHub|https://github.com/ollama/ollama
related: llm-explained, choosing-an-ai-model, ai-glossary, context, safety
level: शुरुआती
value: मानक लाइब्रेरी वाला Python क्लाइंट जो remote मॉडल ठुकराता है और रफ़्तार मापता है, साथ में मेमोरी का अनुमान और ऑफ़लाइन प्रमाण परीक्षण।
format: mini-project
opening: direct-answer
date: 2027-01-28
publish_at: 2027-01-28T04:00
verified: 2026-12-05
code_test: run
approved: 2026-12-05 owner standing rule 2026-12-04: web articles publish when QA passes; translation reviewed by a separate AI agent (owner decision 2026-12-05 relayed by coordinating session: no native review)
---

AI मॉडल ऑफ़लाइन चलाने के लिए **Ollama इंस्टॉल करें, ऑनलाइन रहते एक मॉडल डाउनलोड करें, उसके क्लाउड फ़ीचर बंद करें, और फिर अपने ही कंप्यूटर पर उस मॉडल से चैट करें**। डाउनलोड के लिए इंटरनेट चाहिए। Ollama के [FAQ](https://docs.ollama.com/faq) के अनुसार, डाउनलोड किया हुआ लोकल मॉडल चलाने पर आपके प्रॉम्प्ट Ollama को नहीं जाते। बाकी पन्ने में चरण हैं, ऑफ़लाइन चलने को साबित करने का तरीक़ा, और वे जगहें जहाँ लोकल मॉडल निराश करेगा।

मॉडल का विचार नया है? पहले [लार्ज लैंग्वेज मॉडल क्या है](@guide:llm-explained) पढ़ें। उससे समझ आता है कि डिस्क पर पड़ी एक फ़ाइल सवालों के जवाब कैसे दे सकती है।

## लोकल मॉडल कब सही चुनाव है

लोकल मॉडल एक सौदा है। आपको यह नियंत्रण मिलता है कि टेक्स्ट कहाँ जाए। आप सुविधा, और अक्सर जवाब की गुणवत्ता, छोड़ते हैं।

| आपकी स्थिति | लोकल मॉडल | होस्टेड असिस्टेंट |
| --- | --- | --- |
| भरोसेमंद कनेक्शन नहीं | सेटअप के बाद चलता है | नहीं चलता |
| टेक्स्ट मशीन पर ही रहना चाहिए | अच्छा, अगर क्लाउड फ़ीचर बंद हों | मंज़ूर समझौता चाहिए |
| सबसे मज़बूत जवाब चाहिए | अक्सर कमज़ोर | आमतौर पर बेहतर दाँव |
| पुराना या छोटा कंप्यूटर | धीमा हो सकता है या लोड न हो | आराम से चलता है |
| ताज़ा ख़बरें चाहिए | खुद से नया कुछ नहीं जानता | प्रोडक्ट पर निर्भर |

शुरुआत के अच्छे काम हैं: पैराग्राफ़ दोबारा लिखना, छोटे नोट्स का सारांश, commit message का मसौदा या कोड का टुकड़ा समझाना। इन कामों का नतीजा आप खुद जाँच सकते हैं। व्यापक तुलना के लिए [कौन-सा AI मॉडल इस्तेमाल करें](@guide:choosing-an-ai-model) देखें।

## Ollama इंस्टॉल करें और एक मॉडल डाउनलोड करें

1. [quickstart](https://docs.ollama.com/quickstart) के अनुसार macOS, Windows या Linux का ऐप डाउनलोड करें। [GitHub रिपॉज़िटरी](https://github.com/ollama/ollama) में टर्मिनल से इंस्टॉल करने की कमांड भी हैं। किसी भी इंस्टॉल स्क्रिप्ट को शेल में pipe करने से पहले पढ़ें।
2. ऐप खोलें, या टर्मिनल से शुरू करें।
3. Ollama लाइब्रेरी में मॉडल चुनें। छोटे से शुरू करें।
4. डाउनलोड करके चलाएँ। `MODEL_NAME` की जगह लाइब्रेरी का ठीक नाम रखें।

```bash
ollama pull MODEL_NAME
ollama run MODEL_NAME
```

चैट से निकलने के लिए `/bye` लिखें। ये कमांड आपके पास मौजूद चीज़ें सँभालने में मदद करती हैं:

```bash
ollama ls
ollama ps
ollama stop MODEL_NAME
ollama rm MODEL_NAME
```

`ls` इंस्टॉल किए मॉडल दिखाता है। `ps` अभी मेमोरी में लोड मॉडल दिखाता है। `stop` एक को अनलोड करता है, और `rm` डिस्क से हटाता है। पूरी सूची [CLI reference](https://docs.ollama.com/cli) में है।

हर मॉडल का अपना लाइसेंस है। Ollama का ओपन-सोर्स होना तय नहीं करता कि आप मॉडल के आउटपुट के साथ क्या कर सकते हैं। काम में इस्तेमाल से पहले मॉडल का लाइसेंस पढ़ें।

## क्या यह आपके कंप्यूटर में आएगा?

मोटे अनुमान के लिए दो संख्याएँ चाहिए: मॉडल में कितने पैरामीटर हैं, और हर एक कितने बिट में रखा है। वेट लगभग `parameters × bits ÷ 8` बाइट लेते हैं।

उदाहरण के लिए, 4 बिट में रखे 7 अरब पैरामीटर लें। यह 7,000,000,000 × 4 ÷ 8 है, यानी लगभग 3.5 GB। 8 बिट पर वही मॉडल लगभग 7 GB लेगा। यह गणित है, माप नहीं। असली खपत ज़्यादा होती है, क्योंकि चलने वाले प्रोग्राम और बातचीत को भी मेमोरी चाहिए।

कम बिट को क्वांटाइज़ेशन (quantisation) कहते हैं। इससे फ़ाइल छोटी होती है, और कुछ सटीकता घट सकती है। चुनने से पहले अपने कामों पर जवाब मिलाएँ।

मॉडल लोड करने के बाद `ollama ps` चलाएँ और `processor` कॉलम पढ़ें। FAQ इसे समझाता है: पूरा GPU यानी मॉडल पूरी तरह ग्राफ़िक्स मेमोरी में है, पूरा CPU यानी सिस्टम मेमोरी में, और बँटवारा यानी दोनों में। बँटा या CPU वाला रन आमतौर पर धीमा होता है।

## क्लाउड फ़ीचर बंद करें, फिर साबित करें

Ollama क्लाउड मॉडल भी चला सकता है। वे ऑफ़लाइन नहीं हैं, और आपका प्रॉम्प्ट कंप्यूटर से बाहर जाता है। सिर्फ़-लोकल मोड के लिए FAQ दो विकल्प देता है। `OLLAMA_NO_CLOUD=1` सेट करें, या `~/.ollama/server.json` में यह डालें:

```json
{
  "disable_ollama_cloud": true
}
```

अगर फ़ाइल में पहले से सेटिंग हैं, तो फ़ाइल बदलने के बजाय उनमें यह key जोड़ें। बाद में Ollama रीस्टार्ट करें। क्लाउड मॉडल और वेब सर्च आपको नहीं मिलेंगे।

एक टर्मिनल में वेरिएबल सेट करना हमेशा मेन्यू या सर्विस से शुरू हुए ऐप तक नहीं पहुँचता। अपने ऑपरेटिंग सिस्टम के लिए FAQ के निर्देश मानें।

अब दावे को खुद परखें:

- ऑनलाइन रहते मॉडल pull करें और एक बार चलाएँ।
- Ollama पूरी तरह बंद करें, फिर Wi-Fi बंद करें और नेटवर्क केबल निकालें।
- Ollama फिर शुरू करें और `ollama ls` चलाएँ। आपका मॉडल सूची में होना चाहिए।
- `ollama run` से सवाल पूछें। जवाब आए तो यह सेटअप बिना नेटवर्क के चलता है।
- जिन फ़ीचर को इस्तेमाल करना है, सबको जाँचने के बाद ही दोबारा जोड़ें।

लोकल का मतलब गोपनीय नहीं। कंप्यूटर का दूसरा सॉफ़्टवेयर, बैकअप और शेल हिस्ट्री अब भी आपका टेक्स्ट रख सकते हैं। [AI का सुरक्षित इस्तेमाल](@guide:safety) की आदतें और [सुरक्षित AI इस्तेमाल चेकलिस्ट](@res:safety) फिर भी लागू हैं।

## Python से लोकल मॉडल बुलाएँ

Ollama आपकी मशीन पर HTTP API देता है। डिफ़ॉल्ट रूप से वह `127.0.0.1` पोर्ट `11434` पर बँधता है। नीचे की स्क्रिप्ट सिर्फ़ मानक लाइब्रेरी इस्तेमाल करता है। वह लोकल मॉडल गिनाता है, remote host की ओर इशारा करने वाली प्रविष्टियाँ छोड़ता है, एक सवाल पूछता है और रफ़्तार बताता है।

इसे `local_llm.py` नाम से सहेजें।

```python
import json, sys, urllib.error, urllib.request

BASE = "http://127.0.0.1:11434"  # this computer only

def http(path, payload=None):
    data = None if payload is None else json.dumps(payload).encode()
    req = urllib.request.Request(BASE + path, data=data, headers={"Content-Type": "application/json"})
    # An empty ProxyHandler keeps the request away from any system proxy.
    opener = urllib.request.build_opener(urllib.request.ProxyHandler({}))
    with opener.open(req, timeout=600) as r:
        return json.load(r)

def local_models(call=http):
    """Installed models that run here: entries pointing at a remote host are skipped."""
    found = call("/api/tags").get("models", [])
    return [(m["name"], m.get("size", 0)) for m in found
            if not m.get("remote_host") and not m.get("remote_model")]

def ask(model, prompt, call=http):
    names = [name for name, _ in local_models(call)]
    if model not in names and model + ":latest" in names:
        model += ":latest"  # a name typed without a tag means ":latest"
    if model not in names:
        raise ValueError("not an installed local model: " + model)
    r = call("/api/generate", {"model": model, "prompt": prompt, "stream": False})
    seconds = r.get("eval_duration", 0) / 1e9  # the API reports nanoseconds
    speed = r.get("eval_count", 0) / seconds if seconds else 0.0
    return r.get("response", ""), speed

def fake(path, payload=None):
    """Made-up replies, so the logic can be tested with no Ollama and no network."""
    if path == "/api/tags":
        return {"models": [{"name": "demo:small", "size": 2_000_000_000},
                           {"name": "demo:remote", "size": 400, "remote_host": "https://example.com"}]}
    return {"response": "Hello from the fake model.", "eval_count": 50, "eval_duration": 2_000_000_000}

def selftest():
    assert local_models(fake) == [("demo:small", 2_000_000_000)]
    text, speed = ask("demo:small", "hi", fake)
    assert speed == 25.0 and text.startswith("Hello")
    try:
        ask("demo:remote", "hi", fake)
    except ValueError as e:
        print("blocked:", e)
    else:
        raise AssertionError("a remote model was accepted")
    print(f"fake run: {speed:.1f} tokens per second")
    print("self-test passed")

def main(argv):
    if not argv:
        return selftest()
    try:
        if argv[0] == "list":
            for name, size in local_models():
                print(f"{name}  {size / 1e9:.1f} GB on disk")
        elif argv[0] == "ask" and len(argv) == 3:
            text, speed = ask(argv[1], argv[2])
            print(text)
            print(f"\n[{speed:.1f} tokens per second]")
        else:
            sys.exit('usage: local_llm.py [list | ask MODEL "question"]')
    except urllib.error.HTTPError as e:
        sys.exit(f"Ollama answered with HTTP {e.code}. Check the model name.")
    except OSError:  # refused, reset or timed out
        sys.exit("No answer on 127.0.0.1:11434. Is Ollama installed and running?")
    except ValueError as e:
        sys.exit(str(e))

if __name__ == "__main__":
    main(sys.argv[1:])
```

पहले बिना आर्गुमेंट के चलाएँ। इस मोड में बनावटी जवाब हैं, इसलिए यह Ollama और नेटवर्क के बिना चलता है:

```bash
python3 local_llm.py
```

हमारे रन का आउटपुट यह है:

```text
blocked: not an installed local model: demo:remote
fake run: 25.0 tokens per second
self-test passed
```

25 स्क्रिप्ट की नकली संख्याओं से आता है। यह आपके हार्डवेयर के बारे में कुछ नहीं कहता। Ollama चल रहा हो तो असली कमांड इस्तेमाल करें:

```bash
python3 local_llm.py list
python3 local_llm.py ask MODEL_NAME "Rewrite this politely: send me the file now."
```

रफ़्तार `eval_count` को `eval_duration` से भाग देकर मिलती है। [generate API](https://docs.ollama.com/api/generate) अवधि नैनोसेकंड में बताता है, इसलिए स्क्रिप्ट एक अरब से भाग देता है। API डिफ़ॉल्ट रूप से स्ट्रीम करता है। एक JSON जवाब पाने के लिए स्क्रिप्ट `stream` को false रखता है। remote जाँच [model list](https://docs.ollama.com/api/tags) के `remote_host` और `remote_model` फ़ील्ड पर निर्भर है। यह सुरक्षा जाल है, सिर्फ़-लोकल मोड का विकल्प नहीं।

## गहराई में

**कॉन्टेक्स्ट लंबाई (context length)।** यह वह टेक्स्ट मात्रा है जिस पर मॉडल एक साथ विचार कर सकता है, [टोकन](@guide:tokens) में गिनी जाती है। Ollama का [context length पन्ना](https://docs.ollama.com/context-length) कहता है कि डिफ़ॉल्ट उपलब्ध ग्राफ़िक्स मेमोरी पर निर्भर है, और बड़ी विंडो को ज़्यादा मेमोरी चाहिए। लंबा दस्तावेज़ अनदेखा होता लगे तो यह संभावित कारण है। मौजूदा डिफ़ॉल्ट वहीं जाँचें, क्योंकि वह बदल सकता है। लक्षण हमारी [कॉन्टेक्स्ट विंडो की समस्याओं](@guide:context) की गाइड समझाती है।

इसे सर्वर शुरू करते समय सेट कर सकते हैं:

```bash
OLLAMA_CONTEXT_LENGTH=8192 ollama serve
```

**जवाब के बाद मेमोरी।** FAQ कहता है कि डिफ़ॉल्ट रूप से मॉडल कुछ मिनट लोड रहता है। `keep_alive` सेटिंग इसे बदलती है, और `ollama stop` तुरंत अनलोड करता है।

**API तक कौन पहुँच सकता है।** [authentication पन्ना](https://docs.ollama.com/api/authentication) बताता है कि लोकल API को प्रमाणीकरण नहीं चाहिए। डिफ़ॉल्ट पता सिर्फ़ आपके कंप्यूटर से कनेक्शन लेता है। `OLLAMA_HOST` को `0.0.0.0` करने से वह आपके नेटवर्क पर खुल जाता है। आगे एक्सेस कंट्रोल लगाए बिना ऐसा न करें।

**डिस्क की जगह।** मॉडल बड़े होते हैं। FAQ हर सिस्टम का डिफ़ॉल्ट फ़ोल्डर और उसे बदलने के लिए `OLLAMA_MODELS` वेरिएबल बताता है।

**अपने मामलों से गुणवत्ता आँकें।** दस असली इनपुट और अच्छे जवाब का रूप लिखें। उन्हें दो मॉडल पर चलाएँ। इसे निष्पक्ष रखना हमारी [LLM evals](@guide:llm-eval) गाइड दिखाती है।

## समस्या निवारण

- **पोर्ट 11434 पर जवाब नहीं।** Ollama नहीं चल रहा। ऐप खोलें या `ollama serve` चलाएँ।
- **Model not found।** `ollama ls` चलाएँ और नाम ठीक-ठीक कॉपी करें, कोलन के बाद वाला हिस्सा भी।
- **जवाब बहुत धीमे।** `ollama ps` जाँचें। छोटा मॉडल या छोटा कॉन्टेक्स्ट आज़माएँ।
- **कंपनी नेटवर्क के पीछे डाउनलोड विफल।** प्रॉक्सी चाहिए हो सकती है। FAQ देखें, और पहले अपनी IT टीम से पूछें।
- **आत्मविश्वास भरे पर ग़लत जवाब।** छोटे मॉडल तथ्य गढ़ सकते हैं। अहम बात को प्राथमिक स्रोत से जाँचें।

## यह सलाह कब लागू नहीं होती

यह पन्ना एक कंप्यूटर पर एक व्यक्ति के लिए है। साझा टीम सर्वर को प्रमाणीकरण, लॉगिंग, अपडेट और एक ज़िम्मेदार व्यक्ति चाहिए। नियंत्रित कार्यस्थल बिना मंज़ूरी का सॉफ़्टवेयर मना कर सकता है, चाहे वह ऑफ़लाइन चले। हमने स्क्रिप्ट का सिर्फ़ ऑफ़लाइन मोड परखा। इस पन्ने के लिए हमने मॉडल या हार्डवेयर का बेंचमार्क नहीं किया, इसलिए रफ़्तार का कोई दावा नहीं करते।

## अक्सर पूछे जाने वाले सवाल

### क्या Ollama के लिए इंटरनेट चाहिए?

Ollama और मॉडल डाउनलोड करने के लिए चाहिए। उसके बाद लोकल मॉडल आपकी मशीन पर चलते हैं। ऊपर बताए अनुसार नेटवर्क बंद करके परखें।

### क्या ग्राफ़िक्स कार्ड ज़रूरी है?

नहीं। FAQ पूरी तरह CPU पर चलने वाले मॉडल का वर्णन करता है। वह GPU से धीमा होगा, यह मानकर चलें।

### क्या अकाउंट या API key चाहिए?

लोकल API के लिए नहीं। साइन-इन क्लाउड मॉडल और कुछ प्रकाशन या डाउनलोड फ़ीचर के लिए है।

### क्या लोकल मॉडल मेरी फ़ाइलें पढ़ सकता है?

अपने आप नहीं। मॉडल वही टेक्स्ट देखता है जो आप भेजते हैं। उससे जुड़ा टूल या एजेंट फ़ाइलें पढ़ सकता है, इसलिए उसकी अनुमतियाँ जाँचें।

### इसे अपडेट या हटाएँ कैसे करूँ?

FAQ कहता है कि macOS और Windows ऐप अपडेट अपने आप डाउनलोड करते हैं, और Linux उपयोगकर्ता इंस्टॉल स्क्रिप्ट दोबारा चलाते हैं। मॉडल `ollama rm` से हटाएँ।
