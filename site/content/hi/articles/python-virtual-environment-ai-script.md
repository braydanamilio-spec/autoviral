---
id: python-venv
title: AI स्क्रिप्ट चलाने के लिए Python Virtual Environment
description: सिस्टम Python को छेड़े बिना Python virtual environment में AI script चलाएँ: निर्णय-क्रम, सटीक कमांड और ऑफ़लाइन चलने वाला जाँच प्रोग्राम।
order: 230
category: workflows
tags: कोडिंग|शुरुआती|Python
tagkeys: coding|beginners
flow: तय करें>venv बनाएँ>सक्रिय करें>इंस्टॉल करें>सूची सहेजें
glance: बनाएँ=python3 -m venv .venv|जाँचें=sys.prefix != sys.base_prefix|टूट जाए=हटाकर फिर बनाएँ
anchors: Python virtual environment क्या है|python venv|externally managed environment|pip install AI script
sources: Python: venv, creation of virtual environments|https://docs.python.org/3/library/venv.html;;Python Packaging User Guide: pip and virtual environments|https://packaging.python.org/en/latest/guides/installing-using-pip-and-virtual-environments/;;PyPA: Externally managed environments|https://packaging.python.org/en/latest/specifications/externally-managed-environments/;;pip: pip freeze|https://pip.pypa.io/en/stable/cli/pip_freeze/;;pipx documentation|https://pipx.pypa.io/stable/
related: api-key-safety, git-for-ai-coding, review-ai-code, rate-limit-429
level: शुरुआती
value: venv, pipx या कुछ भी नहीं, यह चुनने का निर्णय-क्रम और एक ऑफ़लाइन script जो साबित करती है कि कौन-सा interpreter अलग-थलग है।
format: decision-tree
opening: mistake
date: 2027-02-24
publish_at: 2027-02-24T04:00
verified: 2026-12-05
code_test: run
approved: 2026-12-05 owner standing rule 2026-12-04: web articles publish when QA passes; translation reviewed by a separate AI agent (owner decision 2026-12-05 relayed by coordinating session: no native review)
---

आम गलती यह है कि AI script के लिए `pip install` सीधे उसी Python में चला दिया जाए जिसे आपका कंप्यूटर पहले से इस्तेमाल करता है। हल: **हर प्रोजेक्ट को अपना virtual environment दें**। प्रोजेक्ट फ़ोल्डर में इसे `python3 -m venv .venv` से बनाएँ, `source .venv/bin/activate` से सक्रिय करें (Windows: `.venv\Scripts\activate`), फिर `python -m pip install` से इंस्टॉल करें। कुछ टूट जाए तो `.venv` हटाकर दोबारा बनाएँ।

virtual environment एक फ़ोल्डर है जिसमें इंस्टॉल हुए packages की अपनी जगह होती है। [Python का venv दस्तावेज़](https://docs.python.org/3/library/venv.html) कहता है कि यह डिफ़ॉल्ट रूप से आधार इंस्टॉलेशन के packages से अलग रहता है। इसलिए एक प्रोजेक्ट को जो library versions चाहिए वे मिल सकते हैं, और दूसरे प्रोजेक्टों को कुछ बदला हुआ नहीं दिखता।

यह सुरक्षा sandbox नहीं है। इसके अंदर चलती script आपकी अनुमतियों से अब भी आपकी फ़ाइलें पढ़ सकती है और नेटवर्क इस्तेमाल कर सकती है। चलाने से पहले [AI का लिखा कोड जाँचें](@guide:review-ai-code)।

## तय करें कि आपको क्या चाहिए

सवालों को ऊपर से नीचे पढ़ें और पहले "हाँ" पर रुक जाएँ।

```text
1. क्या आप कोई command-line ऐप इंस्टॉल कर रहे हैं जिसे हर जगह चलाना है (library नहीं)?
   हाँ -> pipx पर विचार करें
2. क्या pip ने "externally managed" संदेश के साथ मना किया?
   हाँ -> venv बनाएँ, ज़बरदस्ती न करें
3. क्या यह फेंक देने लायक प्रयोग है?
   हाँ -> अस्थायी फ़ोल्डर में venv, बाद में हटा दें
4. क्या script standard library के बाहर कुछ import करेगी?
   हाँ -> हर प्रोजेक्ट के लिए एक venv
5. सिर्फ़ standard library?
   हाँ -> venv वैकल्पिक है
```

| आपकी स्थिति | चुनाव | कारण |
| --- | --- | --- |
| library के ज़रिए AI सेवा को कॉल करने वाली script | प्रोजेक्ट में venv | versions प्रोजेक्ट के साथ रहते हैं |
| दो प्रोजेक्ट को एक library के अलग versions चाहिए | दो venv | एक environment में एक ही version रहता है |
| तैयार टूल जैसे formatter | pipx | यह हर ऐप के लिए अलग environment बनाता है |
| standard library वाली छोटी script | कुछ नहीं, या venv | इंस्टॉल करने को कुछ है ही नहीं |

[pipx](https://pipx.pypa.io/stable/) उन applications के लिए है जिन्हें आप कमांड की तरह चलाते हैं। यह उस प्रोजेक्ट environment का विकल्प नहीं है जहाँ आपका अपना कोड libraries import करता है।

## environment बनाएँ और सक्रिय करें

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

पुराने Command Prompt में `.venv\Scripts\activate.bat` चलाएँ। fish shell में `source .venv/bin/activate.fish` इस्तेमाल करें। `requests` सिर्फ़ एक उदाहरण package है, और इसे इंस्टॉल करने के लिए नेटवर्क चाहिए।

अगर PowerShell activation script चलाने से मना करे, तो Python दस्तावेज़ बताता है कि आपको अपने यूज़र के लिए इसकी अनुमति देनी पड़ सकती है:

```powershell
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser
```

इससे आपके अकाउंट की एक Windows सुरक्षा सेटिंग बदलती है। दफ़्तर के कंप्यूटर पर पहले उसे सँभालने वालों से पूछें, या नीचे बताए तरीके से activation छोड़ दें।

काम खत्म होने पर `deactivate` टाइप करें। अगली बार सिर्फ़ दोबारा सक्रिय करना है; न फिर से बनाना, न फिर से इंस्टॉल करना।

सादे `pip` के बजाय `python -m pip` लिखना अच्छी आदत है। यह उसी interpreter में इंस्टॉल करता है जो `python` है, इसलिए आपको बस वही एक चीज़ जाँचनी होती है।

## जब activation आड़े आए तो उसे छोड़ दें

activation आपके terminal की एक सुविधा भर है। दस्तावेज़ कहता है कि इसके बदले आप environment के interpreter को उसके पूरे path से बुला सकते हैं:

```bash
.venv/bin/python my_script.py
```

Windows पर path `.venv\Scripts\python.exe` है। यह तय समय पर चलने वाले jobs और editor tasks में काम आता है, जहाँ कोई `activate` टाइप नहीं करता। editor में `.venv` के अंदर वाला interpreter चुनें, ताकि Run बटन वही इस्तेमाल करे जो आपका terminal करता है।

## जाँचें कि असल में कौन-सा Python चल रहा है

"module not found" की ज़्यादातर उलझन तब होती है जब एक interpreter इंस्टॉल करता है और दूसरा चलाता है। दस्तावेज़ में बताया परीक्षण यह है कि virtual environment के अंदर `sys.prefix`, `sys.base_prefix` से अलग होता है।

नीचे का प्रोग्राम सिर्फ़ standard library इस्तेमाल करता है और ऑफ़लाइन चलता है। यह बताता है कि मौजूदा interpreter venv में है या नहीं, बिना pip के एक अस्थायी venv बनाता है, उसके interpreter से वही सवाल पूछता है और फिर उसे हटा देता है। इसे `venv_check.py` नाम से सहेजें।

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

`python3 venv_check.py` चलाएँ। सामान्य, गैर-सक्रिय interpreter से शुरू करने पर आउटपुट यह है:

```text
current interpreter in a venv: False
new environment is a venv: True
sees system packages: false
temporary environment removed: True
```

अगर आप इसे किसी environment के अंदर चलाएँ तो पहली पंक्ति में `True` आएगा। तीसरी पंक्ति दिखाती है कि पूरे सिस्टम वाले packages नए environment से छिपे हैं।

## अपनी dependencies सहेजें और दोबारा बनाएँ

environment को कभी भी फेंका जा सकता है। दस्तावेज़ कहता है कि इसे न खिसकाएँ, न कॉपी करें और न Git में डालें। जो आप रखते हैं वह packages की सूची है।

```bash
python -m pip freeze > requirements.txt
# later, or on another computer, inside a new venv
python -m pip install -r requirements.txt
```

[pip freeze संदर्भ](https://pip.pypa.io/en/stable/cli/pip_freeze/) कहता है कि आउटपुट इंस्टॉल हुए packages को requirements format में गिनाता है। वह यह भी कहता है कि यह lockfile या dependency solver का नतीजा नहीं है। एक सिस्टम पर बनी सूची दूसरे पर बदलनी पड़ सकती है।

Python 3.13 से `venv` environment के अंदर Git के लिए `.gitignore` लिख देता है। पुराने versions में `.venv/` को अपने प्रोजेक्ट की ignore फ़ाइल में जोड़ें। checkpoints के लिए [AI कोडिंग के लिए Git](@guide:git-for-ai-coding) देखें।

AI scripts को अक्सर API key चाहिए। उसे कोड या `requirements.txt` में न लिखें, और `.venv` के अंदर न रखें। [API key सुरक्षित रखने](@guide:api-key-safety) का तरीका अपनाएँ।

## जब pip कहे कि सिस्टम externally managed है

कुछ operating systems अपने Python को चिह्नित करते हैं ताकि pip virtual environment के बाहर उसमें इंस्टॉल न करे। [packaging specification](https://packaging.python.org/en/latest/specifications/externally-managed-environments/) बताती है कि उन packages का मालिक कोई और टूल है, आम तौर पर सिस्टम का package manager।

`--break-system-packages` की तरफ़ न भागें। specification इस override को जोखिम भरा मानती है और चेतावनी देती है कि टूल मिलाने से सबसे बुरे मामले में operating system टूट सकता है। इसके बजाय venv बनाएँ। command-line ऐप्स के लिए pipx इस्तेमाल करें।

अनुमति की त्रुटि से बचने के लिए `sudo pip install` भी न चलाएँ। यह फ़ाइलें वहाँ रखता है जहाँ आपका सिस्टम खुद को प्रभारी मानता है।

## आम समस्याएँ ठीक करें

| लक्षण | संभावित कारण | क्या करें |
| --- | --- | --- |
| इंस्टॉल के बाद `ModuleNotFoundError` | किसी और interpreter में इंस्टॉल हुआ | जाँच प्रोग्राम चलाएँ, फिर `python -m pip` से दोबारा इंस्टॉल करें |
| फ़ोल्डर का नाम बदलने के बाद environment टूटा | environment खिसकाए नहीं जा सकते | `.venv` हटाएँ, फिर बनाएँ, सूची से इंस्टॉल करें |
| Python अपग्रेड के बाद काम बंद | वह पुराने आधार Python की ओर इशारा करता है | दोबारा बनाएँ |
| macOS या Linux पर `python` नहीं मिला | कमांड `python3` है | `python3` से बनाएँ; activation के बाद `python` चलता है |
| package बनाते समय इंस्टॉल विफल | Python version या build tools | पहली त्रुटि पंक्ति और package की ज़रूरतें पढ़ें |

जब किसी AI टूल से मदद माँगें, तो उसे त्रुटि हूबहू और `python --version` का आउटपुट दें। पहले keys और निजी paths हटा दें।

## किसी की दी हुई script चलाने से पहले

वह सहकर्मी से आई हो, tutorial से या assistant से, नई script के साथ इस क्रम में पेश आएँ।

पहले, ऊपर की import पंक्तियाँ पढ़ें। जो भी standard library का हिस्सा नहीं है, उसे इंस्टॉल करना होगा, इसलिए इससे पता चलता है कि environment की ज़रूरत है भी या नहीं। ध्यान दें कि इंस्टॉल करने वाला नाम import वाले नाम से अलग हो सकता है। इंस्टॉल का नाम अंदाज़े से नहीं, library के अपने दस्तावेज़ से लें।

दूसरे, इंस्टॉल करने से पहले हर package का नाम देखें। गलत टाइप हुआ या गढ़ा हुआ नाम शायद मौजूद न हो, या किसी ऐसे का हो जिस पर आप भरोसा नहीं करना चाहते। virtual environment आपको खराब package से नहीं बचाता।

तीसरे, environment बनाएँ, सिर्फ़ वही इंस्टॉल करें जो script को चाहिए, और उसे अपने डेटा की एक कॉपी पर चलाएँ। अगर काम करे तो कोड के पास package सूची सहेजें, साथ में एक छोटा नोट कि आपने कौन-सा Python version इस्तेमाल किया। अगले व्यक्ति को, जिसमें छह महीने बाद आप खुद शामिल हैं, अंदाज़ा नहीं लगाना पड़ेगा।

## मुख्य बातें

- एक प्रोजेक्ट, एक `.venv` फ़ोल्डर, पहले इंस्टॉल से पहले बना हुआ।
- `python -m pip` से इंस्टॉल करें ताकि पता रहे कि package किस interpreter को मिला।
- `requirements.txt` रखें; `.venv` को फेंकने योग्य मानें।
- virtual environment packages को अलग करता है, अनुमतियों को नहीं।
- सिस्टम द्वारा सँभाले Python में ज़बरदस्ती इंस्टॉल न करें।

## गहराई में

**अलगाव किस पर टिका है।** environment में `pyvenv.cfg` फ़ाइल होती है। उसकी `include-system-site-packages` प्रविष्टि `false` रहती है, जब तक आपने उसे `--system-site-packages` से न बनाया हो।

**शुरू से ताज़ा pip।** `python3 -m venv --upgrade-deps .venv` environment बनाते समय pip को अपग्रेड करता है। इसके लिए नेटवर्क चाहिए।

**आगे कहाँ जाएँ।** अगर आपकी script होस्ट किए मॉडल को कॉल करती है, तो [429 त्रुटियों के लिए backoff के साथ retry](@guide:rate-limit-429) जोड़ें। अगर आप अपनी मशीन पर मॉडल पसंद करते हैं, तो [मॉडल ऑफ़लाइन चलाना](@guide:local-llm) देखें। डेटा scripts के लिए [बिखरी CSV साफ़ करना](@guide:clean-csv) आज़माएँ। अगर कोई assistant आपके साथ script लिखता है, तो [पहले सुरक्षित Claude Code सत्र](@guide:claude-code) से शुरू करें।

## अक्सर पूछे जाने वाले सवाल

### क्या हर script के लिए नया virtual environment चाहिए?

नहीं। हर प्रोजेक्ट के लिए एक रखें। एक जैसी libraries इस्तेमाल करने वाली कई scripts एक environment साझा कर सकती हैं।

### क्या .venv फ़ोल्डर हटा सकता हूँ?

हाँ, अगर आपकी अपनी फ़ाइलें उसके अंदर नहीं हैं। कोड `.venv` के बाहर रखें और package सूची रखें, फिर जब चाहें दोबारा बनाएँ।

### क्या venv अलग Python version इंस्टॉल करता है?

नहीं। यह उसी Python पर बनता है जो आपके पास पहले से है। दूसरा version चाहिए तो पहले वह interpreter इंस्टॉल करें, फिर उससे environment बनाएँ।

### क्या virtual environment अनजान script को चलाना सुरक्षित बना देता है?

नहीं। यह सिर्फ़ packages अलग करता है। script और आपका इंस्टॉल किया हर package आपके यूज़र की अनुमतियों के साथ चलता है।
