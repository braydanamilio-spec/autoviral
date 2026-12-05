---
id: review-ai-code
title: AI का लिखा कोड भरोसे से पहले कैसे जाँचें
description: AI का लिखा कोड तय क्रम में जाँचें: दायरा, टेस्ट, dependencies, जोखिम वाली पंक्तियाँ, फिर खुद चलाकर व्यवहार। साथ में Python diff स्कैनर।
order: 221
category: workflows
tags: कोड रिव्यू|कोडिंग
tagkeys: code-review|coding
flow: दायरा जाँचें>टेस्ट जाँचें>पैकेज जाँचें>पंक्तियाँ पढ़ें>चलाकर देखें
glance: पहले पढ़ें=बदली फ़ाइलों की सूची|ख़तरे का संकेत=हटाया गया टेस्ट|सबूत=आपने खुद चलाया
anchors: AI का बनाया कोड रिव्यू|AI कोड कैसे जाँचें|क्या AI कोड पर भरोसा करें|AI कोड रिव्यू चेकलिस्ट
sources: Google: What to look for in a code review|https://google.github.io/eng-practices/review/reviewer/looking-for.html;;GitHub Docs: Review AI-generated code|https://docs.github.com/en/copilot/tutorials/review-ai-generated-code;;Claude Code: Best practices|https://code.claude.com/docs/en/best-practices;;git-diff|https://git-scm.com/docs/git-diff
related: git-for-ai-coding, claude-code, chatgpt-vs-claude-coding, prompt-injection
level: मध्यम
value: रुकने की शर्तों वाला जाँच-क्रम और stdlib Python स्कैनर जो diff में सबसे पहले पढ़ने वाली पंक्तियाँ बताता है।
format: checklist
opening: situation
date: 2027-02-11
publish_at: 2027-02-11T04:00
verified: 2026-12-05
code_test: run
approved: 2026-12-05 owner standing rule 2026-12-04: web articles publish when QA passes; translation reviewed by a separate AI agent (owner decision 2026-12-05 relayed by coordinating session: no native review)
---
आपके AI टूल ने अभी कई फ़ाइलें बदली हैं और कहता है कि सब काम कर रहा है। भरोसा करने से पहले **क्रम से पाँच चीज़ें जाँचें: बदलाव का दायरा, टेस्ट, नई dependencies, जोखिम वाली पंक्तियाँ, और खुद चलाने पर व्यवहार**। जैसे ही कोई एक फ़ेल हो, रुकें और वापस भेज दें। ऐसा कोड स्वीकार न करें जिसे आप समझा न सकें।

यह पेज किसी बदलाव को परखने के बारे में है। यह इस पर निर्भर नहीं कि किस टूल ने लिखा। अगर पहले वापस लौटने का रास्ता चाहिए, तो [Git चेकपॉइंट](@guide:git-for-ai-coding) बना लें।

## रिव्यू चेकलिस्ट

- बदली हुई फ़ाइलें काम से मेल खाती हैं, बिना किसी अस्पष्ट अतिरिक्त चीज़ के।
- कोई टेस्ट हटाया, छोड़ा या कमज़ोर नहीं किया गया।
- हर नई dependency मौजूद है, वही है जो आप चाहते थे, और ज़रूरी है।
- कोई secret, बंद की गई सुरक्षा जाँच या चुपचाप निगली गई error नहीं।
- आप हर बदली पंक्ति अपने शब्दों में समझा सकते हैं।
- आपने टेस्ट चलाए और फ़ीचर आज़माया, गलत इनपुट के साथ भी।

यह क्रम जान-बूझकर है। शुरुआती जाँचें तेज़ हैं और बदलाव को बारीकी से पढ़ने में समय लगाने से पहले ही ख़ारिज कर सकती हैं।

## 1. दायरा जाँचें

```bash
git status --short
git diff HEAD --stat
```

अनट्रैक्ड फ़ाइलें `git status` में दिखती हैं पर `git diff` में नहीं, जैसा [git diff मैनुअल](https://git-scm.com/docs/git-diff) से समझ आता है, क्योंकि वह सिर्फ़ commits, staging area और ट्रैक की गई फ़ाइलों की तुलना करता है। नई फ़ाइलें diff में दिखाने के लिए `git add -N .` चलाएँ, और पढ़ लेने के बाद `git reset -q`। reset सब कुछ unstage करता है और आपकी फ़ाइलों को नहीं छूता। इसे न छोड़ें: जब तक नई फ़ाइल पर यह निशान है, `git restore --staged --worktree` और `git reset --hard` उसे मिटा देते हैं, और `git stash` फ़ेल होता है। अगर टूल पहले ही commit कर चुका है, तो `git diff <checkpoint>..HEAD --stat` चलाएँ।

हर फ़ाइल से पूछें: इसे बदलने की ज़रूरत क्यों थी? कोई bug fix जो कॉन्फ़िगरेशन भी बदल दे, पूरे फ़ोल्डर को रीफ़ॉर्मैट कर दे या build स्क्रिप्ट भी छेड़े, उस पर सवाल बनता है। बड़े मिले-जुले बदलाव जाँचना कठिन है। असंबद्ध हिस्से हटाने या अलग commits में बाँटने को कहें।

## 2. कोड से पहले टेस्ट जाँचें

पहले टेस्ट के बदलाव खोलें। [AI से बने कोड के रिव्यू पर GitHub की गाइड](https://docs.github.com/en/copilot/tutorials/review-ai-generated-code) ख़ास तौर पर उन टेस्ट से सावधान करती है जिन्हें build पास कराने के लिए हटा या skip कर दिया जाता है। यह भी देखें कि कहीं अपेक्षित मान गलत आउटपुट से मिलाने के लिए तो नहीं बदला गया, या कोई mock उसी चीज़ की जगह तो नहीं ले रहा जिसका टेस्ट हो रहा है।

[Google की reviewer गाइड](https://google.github.io/eng-practices/review/reviewer/looking-for.html) पूछती है कि कोड टूटने पर टेस्ट सचमुच फ़ेल होंगे या नहीं। आप इसे सीधे जाँच सकते हैं: fix हटाएँ, नया टेस्ट रखें और चलाएँ। जो टेस्ट तब भी पास हो, वह fix के बारे में कुछ साबित नहीं करता।

पास हुए टेस्ट सिर्फ़ यह दिखाते हैं कि जाँचे गए मामले पास हैं। अगर एक ही टूल ने कोड और टेस्ट दोनों लिखे, तो दोनों में वही गलतफ़हमी हो सकती है। कम से कम एक मामला अपना जोड़ें, जो कोड से नहीं बल्कि requirement से लिया गया हो।

## 3. हर नई dependency जाँचें

`requirements.txt`, `pyproject.toml`, `package.json` या इनके बराबर की फ़ाइलें और नई import पंक्तियाँ देखें। बना हुआ कोड ऐसे पैकेज या फ़ंक्शन का नाम ले सकता है जो है ही नहीं। GitHub की गाइड slopsquatting का भी नाम लेती है, जिसे वह नकली या दुर्भावनापूर्ण पैकेज वाला सैद्धांतिक हमला कहती है। चिंता यह है कि कोई उस नाम से पैकेज प्रकाशित कर दे जो मॉडल अक्सर गढ़ते हैं।

इंस्टॉल करने से पहले पैकेज को उसकी आधिकारिक registry पर खोजें। वर्तनी, प्रोजेक्ट का सोर्स लिंक, रखरखाव और लाइसेंस पक्का करें। सिर्फ़ मौजूद होना काफ़ी नहीं, क्योंकि दुर्भावनापूर्ण पैकेज भी मौजूद होता है। पूछें कि क्या standard library या पहले से इस्तेमाल हो रहा पैकेज काम कर देगा।

## 4. स्कैन करें, फिर जोखिम वाली पंक्तियाँ पढ़ें

नीचे की स्क्रिप्ट diff पढ़कर उन पंक्तियों की ओर इशारा करती है जिन पर पहले ध्यान देना चाहिए। यह सिर्फ़ standard library इस्तेमाल करती है, ऑफ़लाइन चलती है और आपका कोड execute नहीं करती।

```python
import re

RULES = [
    ("test-removed", "-", re.compile(r"^\s*(def test_|it\(|test\(|assert\b|expect\()")),
    ("test-skipped", "+", re.compile(r"pytest\.mark\.skip|unittest\.skip|\b(it|test|describe)\.skip\(")),
    ("error-swallowed", "+", re.compile(r"^\s*except\s*((Base)?Exception(\s+as\s+\w+)?\s*)?:|catch\s*(\([^)]*\))?\s*\{\s*\}")),
    ("tls-off", "+", re.compile(r"verify\s*=\s*False|rejectUnauthorized:\s*false")),
    ("shell-or-eval", "+", re.compile(r"shell\s*=\s*True|\beval\(|\bexec\(")),
    ("possible-secret", "+", re.compile(r"(?i)(api_?key|secret|token|password)\w*\s*[:=]\s*['\"][^'\"]{8,}['\"]")),
    ("new-import", "+", re.compile(r"^\s*(import\s+\w|from\s+[\w.]+\s+import\b)")),
]
DEPENDENCY_FILES = ("requirements.txt", "pyproject.toml", "package.json")

def scan(diff):
    """Return (rule, file, line_number) for each suspicious line of a unified diff."""
    found, path, old, new, in_hunk = [], "?", 0, 0, False
    for line in diff.splitlines():
        if line.startswith("diff --git "):
            path, in_hunk = line.split(" b/", 1)[-1], False
            if path.rsplit("/", 1)[-1] in DEPENDENCY_FILES:
                found.append(("dependency-file", path, 0))
            continue
        hunk = re.match(r"@@ -(\d+)(?:,\d+)? \+(\d+)", line)
        if hunk:
            old, new, in_hunk = int(hunk[1]), int(hunk[2]), True
            continue
        if not in_hunk or line.startswith("\\"):
            continue
        sign, text = line[:1], line[1:]
        number = old if sign == "-" else new
        for rule, wanted, pattern in RULES:
            if sign == wanted and pattern.search(text):
                found.append((rule, path, number))
        old += sign != "+"
        new += sign != "-"
    return found

SAMPLE = """diff --git a/pay.py b/pay.py
--- a/pay.py
+++ b/pay.py
@@ -1,3 +1,7 @@
 import json
+import fastpay_utils
+API_KEY = "demo-not-a-real-key"
 def send(url, body):
-    return post(url, body)
+    try:
+        return post(url, body, verify=False)
+    except Exception:
+        pass
diff --git a/test_pay.py b/test_pay.py
--- a/test_pay.py
+++ b/test_pay.py
@@ -1,3 +1,2 @@
-def test_rejects_negative_amount():
-    assert send_amount(-1) is False
+@pytest.mark.skip
 def test_ok():
diff --git a/requirements.txt b/requirements.txt
--- a/requirements.txt
+++ b/requirements.txt
@@ -1 +1,2 @@
 requests
+fastpay-utils
"""

def main(argv):
    if argv:
        with open(argv[0], encoding="utf-8", errors="replace") as handle:
            found = scan(handle.read())
    else:
        found = scan(SAMPLE)
        assert [f[0] for f in found] == ["new-import", "possible-secret", "tls-off",
                                          "error-swallowed", "test-removed", "test-removed",
                                          "test-skipped", "dependency-file"], found
        assert scan("") == []
    for rule, path, number in found:
        print(f"{rule:16} {path}:{number}")
    print(f"{len(found)} line(s) to read first")

if __name__ == "__main__":
    import sys
    main([a for a in sys.argv[1:] if not a.startswith("-")])
```

इसे `diff_scan.py` नाम से सेव करें और अंदर बने नमूने को स्कैन करने के लिए बिना किसी argument के `python3 diff_scan.py` चलाएँ:

```text
new-import       pay.py:2
possible-secret  pay.py:3
tls-off          pay.py:6
error-swallowed  pay.py:7
test-removed     test_pay.py:1
test-removed     test_pay.py:2
test-skipped     test_pay.py:1
dependency-file  requirements.txt:0
8 line(s) to read first
```

फिर इसे अपने बदलाव पर चलाएँ और diff प्रोजेक्ट के बाहर लिखें:

```bash
git add -N .
git diff HEAD > ../change.diff
git reset -q
python3 diff_scan.py ../change.diff
```

हटाई गई पंक्तियों के लिए संख्या पुरानी फ़ाइल की है; जोड़ी गई पंक्तियों के लिए नई की। `dependency-file` प्रविष्टि 0 इस्तेमाल करती है क्योंकि वह पूरी फ़ाइल को चिह्नित करती है।

यह पैटर्न मिलान है, सुरक्षा टूल नहीं। यह लॉजिक की गलतियाँ, ज़्यादातर secrets और कई भाषाएँ चूक जाता है, और हानिरहित पंक्तियों को भी चिह्नित कर सकता है। बदला हुआ assertion `test-removed` दिखता है, भले नया ठीक हो। **खाली रिपोर्ट का मतलब यह नहीं कि कोड सुरक्षित है।** अगर diff फ़ाइल में निजी डेटा हो सकता है, तो बाद में उसे मिटा दें।

### जो स्कैनर नहीं परख सकता, उसे पढ़ें

अब पूरा diff पढ़ें। हर नए लॉजिक के लिए पूछें:

- खाली, गायब, बहुत बड़े या दुश्मनी भरे इनपुट पर क्या होता है?
- यूज़र का इनपुट डेटाबेस क्वेरी, shell कमांड, फ़ाइल पाथ या वेब पेज तक कहाँ पहुँचता है?
- इसे कौन कॉल कर सकता है, और इसकी जाँच कहाँ होती है?
- नेटवर्क कॉल या फ़ाइल लिखना बीच में फ़ेल हो तो क्या होता है?
- क्या यह प्रोजेक्ट में कहीं और पहले से है?

ज़रूरत से ज़्यादा जटिलता भी रिव्यू में दर्ज करने लायक़ कमी है। Google की गाइड ऐसे कोड को बहुत जटिल मानती है जिसे पढ़ने वाले जल्दी न समझ सकें, और उन ज़रूरतों के लिए बनाने से सावधान करती है जो अभी हैं ही नहीं। सरल रूप माँगें।

## 5. खुद चलाकर देखें

टेस्ट अपने टर्मिनल में चलाएँ। फिर फ़ीचर वैसे इस्तेमाल करें जैसे यूज़र करेगा: सामान्य मामला, खाली इनपुट, गलत प्रकार और दोहराई गई क्रिया। टेस्ट डेटा और टेस्ट credentials इस्तेमाल करें, production वाले कभी नहीं।

"सभी टेस्ट पास हैं" वाला संदेश एक दावा है। आपकी स्क्रीन पर आया आउटपुट सबूत है। अगर प्रोजेक्ट में टेस्ट नहीं हैं, तो आज़माए गए कदम और नतीजे लिख लें, ताकि अगले बदलाव के बाद दोहरा सकें। मॉडल को कॉल करने वाले फ़ीचर के लिए कुछ तय उदाहरण मदद करते हैं, जैसा [शुरुआती के लिए LLM Evaluation](@guide:llm-eval) में है।

अनजान कोड चलाने का अपना जोखिम है। कुछ भी चलाने से पहले install स्क्रिप्ट और नए shell कमांड पढ़ें, और बिना असली secrets वाला अलग (isolated) माहौल बेहतर है।

## कब सुधारने के बजाय ख़ारिज करें

बदलाव वापस भेजें या नए सिरे से शुरू करें जब आप उसे समझा न सकें, जब वह काम से कहीं ज़्यादा चीज़ें छुए, जब बिना कारण टेस्ट कमज़ोर किए गए हों, या जब ठीक करना दोबारा लिखने से लंबा पड़े। सटीक कारण दें: "negative amount वाला टेस्ट हटा दिया गया, उसे वापस लाओ और फ़ंक्शन ठीक करो"।

मेहनत जोखिम के हिसाब से रखें। कॉपी किए डेटा पर एक बार चलने वाली स्क्रिप्ट को हल्की जाँच काफ़ी है। लॉगिन, भुगतान, अनुमतियाँ, डेटा मिटाना और migrations के लिए उस क्षेत्र को जानने वाला व्यक्ति चाहिए। अगर आप वह नहीं हैं, तो साफ़ कहें और किसी को माँगें।

## गहराई में: दूसरा reviewer

नया reviewer इसलिए मदद करता है कि उसने कोड बनाने वाले तर्क को साथ-साथ नहीं देखा। [Claude Code best practices](https://code.claude.com/docs/en/best-practices) नए subagent में diff रिव्यू करने का वर्णन करती है, और यह भी चेताती है कि जिस reviewer से समस्याएँ खोजने को कहा जाए, वह कुछ न कुछ खोज ही लेता है। उससे सिर्फ़ वे कमियाँ बताने को कहें जो सही-गलत पर असर डालती हैं, और हर खोज खुद जाँचें।

मॉडल reviewer आत्मविश्वास से गलत हो सकता है, [AI हैलुसिनेशन](@guide:hallucination) में बताए कारणों से। वह एक जोड़ी आँखें जोड़ता है; ज़िम्मेदारी नहीं उठाता। कोड के अंदर के comments या दस्तावेज़ उसे बहकाने की कोशिश भी कर सकते हैं, जैसा [Prompt Injection](@guide:prompt-injection) में बताया है।

सहायकों में से चुनने के लिए अपने काम पर [एक ही कोडिंग टेस्ट](@guide:chatgpt-vs-claude-coding) चलाएँ। योजना बनाने और बदलाव पढ़ने की सेशन-आदतों के लिए [Claude Code चीट-शीट](@res:claude-code) पास रखें, और टर्मिनल वाला तरीक़ा नया हो तो [पहले सेशन का मिनी-प्रोजेक्ट](@guide:claude-code) देखें।

## अक्सर पूछे जाने वाले सवाल

### क्या शुरुआती होकर भी मैं AI कोड रिव्यू कर सकता हूँ?

आप दायरा, हटाए गए टेस्ट, नए पैकेज और व्यवहार जाँच सकते हैं। टूल से पंक्तियाँ समझाने को कहें, फिर आधिकारिक दस्तावेज़ से पुष्टि करें। सुरक्षा या पैसे के मामले में अनुभवी reviewer लें।

### क्या टेस्ट पास होना काफ़ी है?

नहीं। टेस्ट केवल उन्हीं मामलों को ढकते हैं जो उनमें लिखे हैं। पढ़ें कि वे क्या assert करते हैं, अपना मामला जोड़ें और फ़ीचर हाथ से आज़माएँ।

### क्या AI को अपना ही कोड रिव्यू करना चाहिए?

वह कुछ गलतियाँ पकड़ सकता है, ख़ासकर नए सेशन में। नतीजे को सुझाव मानें। वह आपकी पढ़ाई और टेस्ट चलाने की जगह नहीं लेता।

### एक बार में कितना कोड रिव्यू करूँ?

इतना कम कि पूरी तरह समझ सकें। ध्यान भटकने लगे तो छोटा बदलाव माँगें। कई छोटे commits एक बड़े से जाँचने और पलटने में आसान हैं।
