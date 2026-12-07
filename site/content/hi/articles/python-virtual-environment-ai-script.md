---
id: python-venv
title: AI स्क्रिप्ट चलाने के लिए Python वर्चुअल एनवायरनमेंट
description: सिस्टम Python को छेड़े बिना Python वर्चुअल एनवायरनमेंट में AI स्क्रिप्ट चलाएँ: निर्णय-क्रम, सटीक कमांड और ऑफ़लाइन चलने वाला जाँच प्रोग्राम।
order: 230
category: workflows
tags: कोडिंग|शुरुआती|Python
tagkeys: coding|beginners
flow: तय करें>venv बनाएँ>सक्रिय करें>इंस्टॉल करें>सूची सहेजें
glance: बनाएँ=python3 -m venv .venv|जाँचें=sys.prefix != sys.base_prefix|टूट जाए=हटाकर फिर बनाएँ
anchors: Python वर्चुअल एनवायरनमेंट क्या है|python venv|externally managed environment|pip install AI script
sources: Python: venv, creation of virtual environments|https://docs.python.org/3/library/venv.html;;Python Packaging User Guide: pip and virtual environments|https://packaging.python.org/en/latest/guides/installing-using-pip-and-virtual-environments/;;PyPA: Externally managed environments|https://packaging.python.org/en/latest/specifications/externally-managed-environments/;;pip: pip freeze|https://pip.pypa.io/en/stable/cli/pip_freeze/;;pipx documentation|https://pipx.pypa.io/stable/
related: api-key-safety, git-for-ai-coding, review-ai-code, rate-limit-429
level: शुरुआती
value: venv, pipx या कुछ भी नहीं, यह चुनने का निर्णय-क्रम और एक ऑफ़लाइन स्क्रिप्ट जो साबित करता है कि कौन-सा इंटरप्रेटर अलग-थलग है।
format: decision-tree
opening: mistake
date: 2027-02-24
publish_at: 2027-02-24T04:00
verified: 2026-12-05
code_test: run
approved: 2026-12-05 owner standing rule 2026-12-04: web articles publish when QA passes; translation reviewed by a separate AI agent (owner decision 2026-12-05 relayed by coordinating session: no native review)
---

आम ग़लती यह है कि AI स्क्रिप्ट के लिए `pip install` सीधे उसी Python में चला दिया जाए जिसे आपका कंप्यूटर पहले से इस्तेमाल करता है। हल: **हर प्रोजेक्ट को अपना वर्चुअल एनवायरनमेंट दें**। प्रोजेक्ट फ़ोल्डर में इसे `python3 -m venv .venv` से बनाएँ, `source .venv/bin/activate` से सक्रिय करें (Windows: `.venv\Scripts\activate`), फिर `python -m pip install` से इंस्टॉल करें। कुछ टूट जाए तो `.venv` हटाकर दोबारा बनाएँ।

वर्चुअल एनवायरनमेंट एक फ़ोल्डर है जिसमें इंस्टॉल हुए पैकेज की अपनी जगह होती है। [Python का venv दस्तावेज़](https://docs.python.org/3/library/venv.html) कहता है कि यह डिफ़ॉल्ट रूप से आधार इंस्टॉलेशन के पैकेज से अलग रहता है। इसलिए एक प्रोजेक्ट को जो लाइब्रेरी वर्ज़न चाहिए वे मिल सकते हैं, और दूसरे प्रोजेक्टों को कुछ बदला हुआ नहीं दिखता।

यह सुरक्षा सैंडबॉक्स नहीं है। इसके अंदर चलने वाला स्क्रिप्ट आपकी अनुमतियों से अब भी आपकी फ़ाइलें पढ़ सकता है और नेटवर्क इस्तेमाल कर सकता है। चलाने से पहले [AI का लिखा कोड जाँचें](@guide:review-ai-code)।

## तय करें कि आपको क्या चाहिए

सवालों को ऊपर से नीचे पढ़ें और पहले "हाँ" पर रुक जाएँ।

```text
1. क्या आप कोई कमांड-लाइन ऐप इंस्टॉल कर रहे हैं जिसे हर जगह चलाना है (लाइब्रेरी नहीं)?
   हाँ -> pipx पर विचार करें
2. क्या pip ने "externally managed" संदेश के साथ मना किया?
   हाँ -> venv बनाएँ, ज़बरदस्ती न करें
3. क्या यह फेंक देने लायक प्रयोग है?
   हाँ -> अस्थायी फ़ोल्डर में venv, बाद में हटा दें
4. क्या स्क्रिप्ट स्टैंडर्ड लाइब्रेरी के बाहर कुछ import करेगी?
   हाँ -> हर प्रोजेक्ट के लिए एक venv
5. सिर्फ़ स्टैंडर्ड लाइब्रेरी?
   हाँ -> venv वैकल्पिक है
```

| आपकी स्थिति | चुनाव | कारण |
| --- | --- | --- |
| लाइब्रेरी के ज़रिए AI सेवा को कॉल करने वाली स्क्रिप्ट | प्रोजेक्ट में venv | वर्ज़न प्रोजेक्ट के साथ रहते हैं |
| दो प्रोजेक्ट को एक लाइब्रेरी के अलग वर्ज़न चाहिए | दो venv | एक एनवायरनमेंट में एक ही वर्ज़न रहता है |
| तैयार टूल जैसे फ़ॉर्मैटर | pipx | यह हर ऐप के लिए अलग एनवायरनमेंट बनाता है |
| स्टैंडर्ड लाइब्रेरी वाली छोटी स्क्रिप्ट | कुछ नहीं, या venv | इंस्टॉल करने को कुछ है ही नहीं |

[pipx](https://pipx.pypa.io/stable/) उन ऐप के लिए है जिन्हें आप कमांड की तरह चलाते हैं। यह उस प्रोजेक्ट एनवायरनमेंट का विकल्प नहीं है जहाँ आपका अपना कोड लाइब्रेरी इम्पोर्ट करता है।

## एनवायरनमेंट बनाएँ और सक्रिय करें

macOS और Linux:

```bash
cd my-ai-project
python3 -m venv .venv
source .venv/bin/activate
python -m pip install requests
```

Windows PowerShell:

```powershell
cd my-ai-project
py -m venv .venv
.venv\Scripts\Activate.ps1
python -m pip install requests
```

पुराने Command Prompt में `.venv\Scripts\activate.bat` चलाएँ। fish shell में `source .venv/bin/activate.fish` इस्तेमाल करें। `requests` सिर्फ़ एक उदाहरण पैकेज है, और इसे इंस्टॉल करने के लिए नेटवर्क चाहिए।

अगर PowerShell का एक्टिवेशन स्क्रिप्ट चलाने से मना करे, तो Python दस्तावेज़ बताता है कि आपको अपने यूज़र के लिए इसकी अनुमति देनी पड़ सकती है:

```powershell
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser
```

इससे आपके अकाउंट की एक Windows सुरक्षा सेटिंग बदलती है। दफ़्तर के कंप्यूटर पर पहले उसे सँभालने वालों से पूछें, या नीचे बताए तरीके से एक्टिवेशन छोड़ दें।

काम ख़त्म होने पर `deactivate` टाइप करें। अगली बार सिर्फ़ दोबारा सक्रिय करना है; न फिर से बनाना, न फिर से इंस्टॉल करना।

सादे `pip` के बजाय `python -m pip` लिखना अच्छी आदत है। यह उसी इंटरप्रेटर में इंस्टॉल करता है जो `python` है, इसलिए आपको बस वही एक चीज़ जाँचनी होती है।

## जब एक्टिवेशन आड़े आए तो उसे छोड़ दें

एक्टिवेशन आपके टर्मिनल की एक सुविधा भर है। दस्तावेज़ कहता है कि इसके बदले आप एनवायरनमेंट के इंटरप्रेटर को उसके पूरे पाथ से बुला सकते हैं:

```bash
.venv/bin/python my_script.py
```

Windows पर पाथ `.venv\Scripts\python.exe` है। यह तय समय पर चलने वाले जॉब और एडिटर के टास्क में काम आता है, जहाँ कोई `activate` टाइप नहीं करता। एडिटर में `.venv` के अंदर वाला इंटरप्रेटर चुनें, ताकि Run बटन वही इस्तेमाल करे जो आपका टर्मिनल करता है।

## जाँचें कि असल में कौन-सा Python चल रहा है

"module not found" की ज़्यादातर उलझन तब होती है जब एक इंटरप्रेटर इंस्टॉल करता है और दूसरा चलाता है। दस्तावेज़ में बताया परीक्षण यह है कि वर्चुअल एनवायरनमेंट के अंदर `sys.prefix`, `sys.base_prefix` से अलग होता है।

नीचे का प्रोग्राम सिर्फ़ स्टैंडर्ड लाइब्रेरी इस्तेमाल करता है और ऑफ़लाइन चलता है। यह बताता है कि मौजूदा इंटरप्रेटर venv में है या नहीं, बिना pip के एक अस्थायी venv बनाता है, उसके इंटरप्रेटर से वही सवाल पूछता है और फिर उसे हटा देता है। इसे `venv_check.py` नाम से सहेजें।

```python
import json, os, subprocess, sys, tempfile, venv

PROBE = (
    "import json, sys; print(json.dumps({"
    "'in_venv': sys.prefix != sys.base_prefix, 'prefix': sys.prefix}))"
)

def interpreter(env_dir):
    """Path to the Python inside an environment, without activating it."""
    if os.name == "nt":
        return os.path.join(env_dir, "Scripts", "python.exe")
    return os.path.join(env_dir, "bin", "python")

def probe(python):
    done = subprocess.run([python, "-c", PROBE], capture_output=True, text=True, check=True)
    return json.loads(done.stdout)

def demo():
    print("current interpreter in a venv:", sys.prefix != sys.base_prefix)
    with tempfile.TemporaryDirectory() as tmp:
        env_dir = os.path.join(os.path.realpath(tmp), ".venv")
        venv.EnvBuilder(with_pip=False, symlinks=os.name != "nt").create(env_dir)
        info = probe(interpreter(env_dir))
        assert info["in_venv"]
        assert os.path.samefile(info["prefix"], env_dir)
        with open(os.path.join(env_dir, "pyvenv.cfg"), encoding="utf-8") as f:
            cfg = dict(line.split("=", 1) for line in f if "=" in line)
        cfg = {k.strip(): v.strip() for k, v in cfg.items()}
        print("new environment is a venv:", info["in_venv"])
        print("sees system packages:", cfg["include-system-site-packages"])
    print("temporary environment removed:", not os.path.exists(env_dir))

demo()
```

`python3 venv_check.py` चलाएँ। सामान्य, गैर-सक्रिय इंटरप्रेटर से शुरू करने पर आउटपुट यह है:

```text
current interpreter in a venv: False
new environment is a venv: True
sees system packages: false
temporary environment removed: True
```

अगर आप इसे किसी एनवायरनमेंट के अंदर चलाएँ तो पहली पंक्ति में `True` आएगा। तीसरी पंक्ति दिखाती है कि पूरे सिस्टम वाले पैकेज नए एनवायरनमेंट से छिपे हैं।

## अपनी डिपेंडेंसी सहेजें और दोबारा बनाएँ

एनवायरनमेंट को कभी भी फेंका जा सकता है। दस्तावेज़ कहता है कि इसे न खिसकाएँ, न कॉपी करें और न Git में डालें। जो आप रखते हैं वह पैकेज की सूची है।

```bash
python -m pip freeze > requirements.txt
# later, or on another computer, inside a new venv
python -m pip install -r requirements.txt
```

[pip freeze संदर्भ](https://pip.pypa.io/en/stable/cli/pip_freeze/) कहता है कि आउटपुट इंस्टॉल हुए पैकेज को requirements format में गिनाता है। वह यह भी कहता है कि यह lockfile या dependency solver का नतीजा नहीं है। एक सिस्टम पर बनी सूची दूसरे पर बदलनी पड़ सकती है।

Python 3.13 से `venv` एनवायरनमेंट के अंदर Git के लिए `.gitignore` लिख देता है। पुराने वर्ज़न में `.venv/` को अपने प्रोजेक्ट की ignore फ़ाइल में जोड़ें। checkpoints के लिए [AI कोडिंग के लिए Git](@guide:git-for-ai-coding) देखें।

AI स्क्रिप्ट को अक्सर API key चाहिए। उसे कोड या `requirements.txt` में न लिखें, और `.venv` के अंदर न रखें। [API key सुरक्षित रखने](@guide:api-key-safety) का तरीका अपनाएँ।

## जब pip कहे कि सिस्टम externally managed है

कुछ ऑपरेटिंग सिस्टम अपने Python को चिह्नित करते हैं ताकि pip वर्चुअल एनवायरनमेंट के बाहर उसमें इंस्टॉल न करे। [पैकेजिंग स्पेसिफ़िकेशन](https://packaging.python.org/en/latest/specifications/externally-managed-environments/) बताती है कि उन पैकेज का मालिक कोई और टूल है, आम तौर पर सिस्टम का पैकेज मैनेजर।

`--break-system-packages` की तरफ़ न भागें। स्पेसिफ़िकेशन इस ओवरराइड को जोखिम भरा मानती है और चेतावनी देती है कि टूल मिलाने से सबसे बुरे मामले में ऑपरेटिंग सिस्टम टूट सकता है। इसके बजाय venv बनाएँ। कमांड-लाइन ऐप्स के लिए pipx इस्तेमाल करें।

अनुमति की त्रुटि से बचने के लिए `sudo pip install` भी न चलाएँ। यह फ़ाइलें वहाँ रखता है जहाँ आपका सिस्टम खुद को प्रभारी मानता है।

## आम समस्याएँ ठीक करें

| लक्षण | संभावित कारण | क्या करें |
| --- | --- | --- |
| इंस्टॉल के बाद `ModuleNotFoundError` | किसी और इंटरप्रेटर में इंस्टॉल हुआ | जाँच प्रोग्राम चलाएँ, फिर `python -m pip` से दोबारा इंस्टॉल करें |
| फ़ोल्डर का नाम बदलने के बाद एनवायरनमेंट टूटा | एनवायरनमेंट खिसकाए नहीं जा सकते | `.venv` हटाएँ, फिर बनाएँ, सूची से इंस्टॉल करें |
| Python अपग्रेड के बाद काम बंद | वह पुराने आधार Python की ओर इशारा करता है | दोबारा बनाएँ |
| macOS या Linux पर `python` नहीं मिला | कमांड `python3` है | `python3` से बनाएँ; एक्टिवेशन के बाद `python` चलता है |
| पैकेज बनाते समय इंस्टॉल विफल | Python वर्ज़न या बिल्ड टूल | पहली त्रुटि पंक्ति और पैकेज की ज़रूरतें पढ़ें |

जब किसी AI टूल से मदद माँगें, तो उसे त्रुटि हूबहू और `python --version` का आउटपुट दें। पहले key और निजी पाथ हटा दें।

## किसी का दिया हुआ स्क्रिप्ट चलाने से पहले

वह सहकर्मी से आया हो, ट्यूटोरियल से या असिस्टेंट से, नए स्क्रिप्ट के साथ इस क्रम में पेश आएँ।

पहले, ऊपर की import पंक्तियाँ पढ़ें। जो भी स्टैंडर्ड लाइब्रेरी का हिस्सा नहीं है, उसे इंस्टॉल करना होगा, इसलिए इससे पता चलता है कि एनवायरनमेंट की ज़रूरत है भी या नहीं। ध्यान दें कि इंस्टॉल करने वाला नाम import वाले नाम से अलग हो सकता है। इंस्टॉल का नाम अंदाज़े से नहीं, लाइब्रेरी के अपने दस्तावेज़ से लें।

दूसरे, इंस्टॉल करने से पहले हर पैकेज का नाम देखें। ग़लत टाइप हुआ या गढ़ा हुआ नाम शायद मौजूद न हो, या किसी ऐसे का हो जिस पर आप भरोसा नहीं करना चाहते। वर्चुअल एनवायरनमेंट आपको ख़राब पैकेज से नहीं बचाता।

तीसरे, एनवायरनमेंट बनाएँ, सिर्फ़ वही इंस्टॉल करें जो स्क्रिप्ट को चाहिए, और उसे अपने डेटा की एक कॉपी पर चलाएँ। अगर काम करे तो कोड के पास पैकेज सूची सहेजें, साथ में एक छोटा नोट कि आपने कौन-सा Python वर्ज़न इस्तेमाल किया। अगले व्यक्ति को, जिसमें छह महीने बाद आप खुद शामिल हैं, अंदाज़ा नहीं लगाना पड़ेगा।

## मुख्य बातें

- एक प्रोजेक्ट, एक `.venv` फ़ोल्डर, पहले इंस्टॉल से पहले बना हुआ।
- `python -m pip` से इंस्टॉल करें ताकि पता रहे कि पैकेज किस इंटरप्रेटर को मिला।
- `requirements.txt` रखें; `.venv` को फेंकने योग्य मानें।
- वर्चुअल एनवायरनमेंट पैकेज को अलग करता है, अनुमतियों को नहीं।
- सिस्टम द्वारा सँभाले Python में ज़बरदस्ती इंस्टॉल न करें।

## गहराई में

**अलगाव किस पर टिका है।** एनवायरनमेंट में `pyvenv.cfg` फ़ाइल होती है। उसकी `include-system-site-packages` प्रविष्टि `false` रहती है, जब तक आपने उसे `--system-site-packages` से न बनाया हो।

**शुरू से ताज़ा pip।** `python3 -m venv --upgrade-deps .venv` एनवायरनमेंट बनाते समय pip को अपग्रेड करता है। इसके लिए नेटवर्क चाहिए।

**आगे कहाँ जाएँ।** अगर आपका स्क्रिप्ट होस्ट किए मॉडल को कॉल करता है, तो [429 त्रुटियों के लिए backoff के साथ retry](@guide:rate-limit-429) जोड़ें। अगर आप अपनी मशीन पर मॉडल पसंद करते हैं, तो [मॉडल ऑफ़लाइन चलाना](@guide:local-llm) देखें। डेटा स्क्रिप्ट के लिए [बिखरी CSV साफ़ करना](@guide:clean-csv) आज़माएँ। अगर कोई असिस्टेंट आपके साथ स्क्रिप्ट लिखता है, तो [पहले सुरक्षित Claude Code सत्र](@guide:claude-code) से शुरू करें।

## अक्सर पूछे जाने वाले सवाल

### क्या हर स्क्रिप्ट के लिए नया वर्चुअल एनवायरनमेंट चाहिए?

नहीं। हर प्रोजेक्ट के लिए एक रखें। एक जैसी लाइब्रेरी इस्तेमाल करने वाली कई स्क्रिप्ट एक एनवायरनमेंट साझा कर सकते हैं।

### क्या .venv फ़ोल्डर हटा सकता हूँ?

हाँ, अगर आपकी अपनी फ़ाइलें उसके अंदर नहीं हैं। कोड `.venv` के बाहर रखें और पैकेज सूची रखें, फिर जब चाहें दोबारा बनाएँ।

### क्या venv अलग Python वर्ज़न इंस्टॉल करता है?

नहीं। यह उसी Python पर बनता है जो आपके पास पहले से है। दूसरा वर्ज़न चाहिए तो पहले वह इंटरप्रेटर इंस्टॉल करें, फिर उससे एनवायरनमेंट बनाएँ।

### क्या वर्चुअल एनवायरनमेंट अनजान स्क्रिप्ट को चलाना सुरक्षित बना देता है?

नहीं। यह सिर्फ़ पैकेज अलग करता है। स्क्रिप्ट और आपका इंस्टॉल किया हर पैकेज आपके यूज़र की अनुमतियों के साथ चलता है।
