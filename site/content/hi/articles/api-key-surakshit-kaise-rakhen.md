---
id: api-key-safety
title: API key सुरक्षित कैसे रखें और लीक होने पर क्या करें
description: API key सुरक्षित रखें: environment variable, .env फ़ाइल, Git जाँच, rotation और लीक होने पर क्या करें, साथ में एक Python scanner जिसे आप आज ही चला सकते हैं।
order: 211
category: workflows
tags: API key|AI सुरक्षा
tagkeys: api-keys|ai-security
flow: Key को कोड से बाहर रखें>.env को ignore करें>फ़ाइलें और हिस्ट्री स्कैन करें>Key को सीमित करें>Rotate या revoke करें
glance: लीक हुई key=पहले revoke|.gitignore=सिर्फ़ untracked फ़ाइलें|साझा करें=नाम, value कभी नहीं
anchors: API key सुरक्षित रखें|API key लीक|.env फ़ाइल git|API key rotate करें
sources: OWASP Secrets Management Cheat Sheet|https://cheatsheetseries.owasp.org/cheatsheets/Secrets_Management_Cheat_Sheet.html;;GitHub: removing sensitive data|https://docs.github.com/en/authentication/keeping-your-account-and-data-secure/removing-sensitive-data-from-a-repository;;GitHub: about secret scanning|https://docs.github.com/en/code-security/secret-scanning/introduction/about-secret-scanning;;GitHub: about push protection|https://docs.github.com/en/code-security/secret-scanning/introduction/about-push-protection;;Git: gitignore|https://git-scm.com/docs/gitignore;;Git: git log|https://git-scm.com/docs/git-log;;Python: os.environ|https://docs.python.org/3/library/os.html;;OpenAI Help: API key safety|https://help.openai.com/en/articles/5112595-best-practices-for-api-key-safety;;Claude Code: permissions|https://code.claude.com/docs/en/permissions
related: safety, claude-code, get-api-key, ai-on-phone, mcp-config-errors, claude-md-project-setup
level: शुरुआती
value: सिर्फ़ standard library वाला scanner जो मिली हुई value कभी नहीं छापता, tracked .env के लिए जाँचा हुआ Git क्रम, और लीक होने पर चरण-दर-चरण योजना।
format: incident-runbook
opening: situation
date: 2027-01-29
publish_at: 2027-01-29T04:00
verified: 2026-12-05
code_test: run
approved: 2026-12-05 owner standing rule 2026-12-04: web articles publish when QA passes; translation reviewed by a separate AI agent (owner decision 2026-12-05 relayed by coordinating session: no native review)
---

आप प्रोजेक्ट push करने ही वाले हैं कि कोड में पड़ी एक API key पर नज़र जाती है। API key सुरक्षित रखने के लिए **उसे source code से बाहर रखें, environment या secrets manager से पढ़ें, जिस फ़ाइल में वह है उसे कभी commit न करें, और हर key को जितना कम हो सके उतना अधिकार दें**। अगर कोई key पहले ही commit, चैट या स्क्रीनशॉट तक पहुँच चुकी है, तो पहले उसे revoke करें। सफ़ाई उसके बाद आती है।

API key किसी प्रोग्राम के पासवर्ड की तरह काम करती है। जिसके पास वह है, वह उस key की अनुमतियों के भीतर आपकी तरह काम कर सकता है। इसका मतलब आपके खाते पर शुल्क या आपके डेटा तक पहुँच हो सकता है।

## तय करें कि key कहाँ रहेगी

| कहाँ | किसके लिए ठीक | मुख्य कमज़ोरी |
| --- | --- | --- |
| Source code में टाइप की हुई | किसी के लिए नहीं | हर कॉपी और commit के साथ चलती है |
| Environment variable | लोकल स्क्रिप्ट, सरल सेवाएँ | प्रोसेस और उसके child processes को दिखती है |
| `.env` फ़ाइल, जिसे Git ignore करे | एक developer की मशीन | डिस्क पर सादी टेक्स्ट फ़ाइल |
| Secrets manager | टीम और production | ज़्यादा setup और अपने अलग access नियम |

Environment variable कोड में सीधे लिखने से बेहतर है, पर तिजोरी नहीं। [OWASP चीट-शीट](https://cheatsheetseries.owasp.org/cheatsheets/Secrets_Management_Cheat_Sheet.html) चेतावनी देती है कि वे प्रोसेस listing, child processes, लॉग और crash dumps के ज़रिए उजागर हो सकते हैं। Production के लिए अलग secrets manager इस्तेमाल करना फ़ायदेमंद है।

## Environment variable इस्तेमाल करें

bash या zsh में यह key को दिखाए बिना और उसकी value को command हिस्ट्री में डाले बिना पढ़ता है:

```bash
read -rs DEMO_API_KEY
export DEMO_API_KEY
```

पहली पंक्ति के बाद key paste करें, फिर Enter दबाएँ। Variable उसी shell सेशन तक रहता है। PowerShell में `$env:DEMO_API_KEY = "YOUR_KEY_HERE"` यही काम करता है, पर आपकी हिस्ट्री में वह पंक्ति रह सकती है।

Python में इसे पढ़ें और न मिलने पर शुरू में ही रुक जाएँ:

```text
import os
key = os.environ.get("DEMO_API_KEY")
if not key:
    raise SystemExit("Set DEMO_API_KEY first")
```

Python, interpreter शुरू होते समय `os.environ` को पकड़ लेता है, जैसा [os documentation](https://docs.python.org/3/library/os.html) समझाता है। बाद में किसी दूसरी विंडो में सेट किया गया variable पहले से चल रहे प्रोग्राम में नहीं दिखेगा।

जाँचने के लिए key को print न करें। बस यह print करें कि वह मौजूद है या नहीं।

## .env फ़ाइल को commit किए बिना इस्तेमाल करें

`.env` फ़ाइल `NAME=value` पंक्तियों की सूची है। Python की standard library इसे आपके लिए load नहीं करती। POSIX shell में एक सरल फ़ाइल इस तरह load कर सकते हैं:

```bash
set -a
. ./.env
set +a
```

Shell उस फ़ाइल को कोड की तरह चलाता है, इसलिए सिर्फ़ वही फ़ाइल load करें जो आपने खुद लिखी हो या पूरी तरह जाँची हो। जिन values में space या shell के चिह्न हों उन्हें quotes में रखें।

फिर पहले commit से पहले इसे सुरक्षित करें:

```text
# .gitignore
.env
.env.*
!.env.example
```

सिर्फ़ नाम और नकली values वाली `.env.example` commit करें, जैसे `DEMO_API_KEY=YOUR_KEY_HERE`। साथियों को पता चल जाता है कि उन्हें कौन से variables चाहिए, और कोई secret यात्रा नहीं करता।

### जाल: वह फ़ाइल जिसे Git पहले से track करता है

[gitignore documentation](https://git-scm.com/docs/gitignore) कहता है कि पहले से tracked फ़ाइलों पर कोई असर नहीं होता। बाद में `.env` को `.gitignore` में जोड़ने से कुछ नहीं बदलता। इस तरह जाँचें और ठीक करें:

```bash
git check-ignore -v .env
git rm --cached .env
git check-ignore -v .env
git log --all --oneline -- .env
```

हमने इसे नकली key वाली एक अस्थायी repository में चलाया। पहली जाँच ने कुछ नहीं छापा, क्योंकि फ़ाइल tracked थी। `git rm --cached` के बाद दूसरी जाँच ने मिलता हुआ नियम छापा। लॉग में पुराना commit अब भी दिख रहा था। **Tracking से फ़ाइल हटाने से वह हिस्ट्री से नहीं हटती।** इस हटाने को commit करें, और अगर repository कभी साझा हुई है तो उस हिस्ट्री की हर key को लीक मानें। पहले साथियों को चेताएँ: जब वे वह commit pull करेंगे तो Git उनकी अपनी `.env` कॉपी मिटा सकता है, इसलिए उन्हें बैकअप ले लेना चाहिए।

## Push करने से पहले अपनी फ़ाइलें स्कैन करें

यह स्क्रिप्ट सिर्फ़ standard library इस्तेमाल करती है। यह key के आम आकार ढूँढती है और फ़ाइल, पंक्ति और प्रकार बताती है। मिला हुआ टेक्स्ट कभी print नहीं करती। इसे अपने प्रोजेक्ट के बाहर `keyscan.py` नाम से सहेजें।

```python
import os, re, sys, tempfile

# Rough shapes only. Add the prefixes your own providers use.
PATTERNS = [
    ("prefixed key", re.compile(r"\b(?:sk|pk|ghp|rk)[-_][A-Za-z0-9_-]{16,}")),
    ("assigned secret", re.compile(
        r"(?i)(?:api[_-]?key|secret|token|password)\w*[\"']?\s*[=:]\s*[\"']?(?!YOUR|<|\$|os\.)[A-Za-z0-9_\-]{12,}")),
]
SKIP_DIRS = {".git", "node_modules", ".venv", "venv", "__pycache__"}

def scan_text(text):
    """Return (line number, kind). The matched value is never returned."""
    hits = []
    for number, line in enumerate(text.splitlines(), 1):
        for kind, pattern in PATTERNS:
            if pattern.search(line):
                hits.append((number, kind))
                break
    return hits

def scan_folder(root):
    for folder, dirs, files in os.walk(root):
        dirs[:] = [d for d in dirs if d not in SKIP_DIRS]
        for name in sorted(files):
            if name == ".env" or name.startswith(".env."):
                if name != ".env.example":
                    continue  # real secrets belong here; keep it out of Git instead
            path = os.path.join(folder, name)
            if not os.path.isfile(path) or os.path.getsize(path) > 1_000_000:
                continue
            with open(path, encoding="utf-8", errors="ignore") as f:
                for number, kind in scan_text(f.read()):
                    yield os.path.relpath(path, root), number, kind

def env_is_ignored(root):
    """Simple check of the top .gitignore; `git check-ignore -v .env` is the real test."""
    try:
        with open(os.path.join(root, ".gitignore"), encoding="utf-8") as f:
            lines = {line.strip() for line in f}
    except FileNotFoundError:
        return False
    ignore = {".env", "/.env", ".env*", "*.env"}  # ".env.*" alone does not match ".env"
    undo = {"!.env", "!/.env", "!.env*", "!*.env"}
    return bool(lines & ignore) and not lines & undo

def require_key(name, env=None):
    env = os.environ if env is None else env
    value = env.get(name, "").strip()
    if not value:
        raise SystemExit(f"Set {name} first. It is not in this process's environment.")
    return value

def selftest():
    fake = "sk-FAKE-not-a-real-key-000000"  # obviously fake, for testing only
    with tempfile.TemporaryDirectory() as root:
        def write(name, text):
            with open(os.path.join(root, name), "w", encoding="utf-8") as f:
                f.write(text)
        write("app.py", f'import os\nAPI_KEY = "{fake}"\n')
        write("safe.py", 'import os\nAPI_KEY = os.environ["DEMO_API_KEY"]\n')
        write(".env", f"DEMO_API_KEY={fake}\n")
        write(".env.example", "DEMO_API_KEY=YOUR_KEY_HERE\n")
        found = list(scan_folder(root))
        assert found == [("app.py", 2, "prefixed key")], found
        assert fake not in str(found)
        assert not env_is_ignored(root)
        write(".gitignore", ".env\n")
        assert env_is_ignored(root)
        for path, number, kind in found:
            print(f"{path}:{number}: {kind}")
    assert require_key("DEMO_API_KEY", {"DEMO_API_KEY": fake}) == fake
    print("self-test passed")

if __name__ == "__main__":
    if len(sys.argv) < 2:
        selftest()
    else:
        root = sys.argv[1]
        if not os.path.isdir(root):
            sys.exit("Give a folder to scan.")
        results = list(scan_folder(root))
        for path, number, kind in results:
            print(f"{path}:{number}: {kind}")
        if not env_is_ignored(root):
            print("note: no simple .env rule in the top .gitignore")
        print(f"{len(results)} line(s) to review")
        sys.exit(1 if results else 0)
```

बिना argument के चलाएँ, ताकि यह साफ़ तौर पर नकली key वाली अस्थायी फ़ाइलों पर खुद को परख ले:

```bash
python3 keyscan.py
```

हमारे रन का output यह है:

```text
app.py:2: prefixed key
self-test passed
```

फिर इसे किसी प्रोजेक्ट पर चलाएँ:

```bash
python3 keyscan.py path/to/project
```

Exit code 1 का मतलब है कि कुछ पंक्तियाँ देखनी हैं। झूठे अलार्म और चूक दोनों की उम्मीद रखें। स्क्रिप्ट सिर्फ़ कुछ आकार जानती है, बड़ी फ़ाइलें छोड़ देती है, और असली `.env` फ़ाइलों को जानबूझकर छोड़ती है। यह working फ़ोल्डर पढ़ती है, Git हिस्ट्री नहीं। अगर आप स्क्रिप्ट को स्कैन होने वाले फ़ोल्डर के अंदर रखेंगे, तो यह अपनी ही नकली test key को चिह्नित करेगी।

History में किसी खास string को खोजने के लिए Git में `-S` है, जो वे commits ढूँढता है जिनमें उस string के आने की संख्या बदली:

```bash
git log --all --oneline -S"sk-FAKE"
```

कोई छोटा, गैर-गोपनीय prefix खोजें। पूरी असली key को command में टाइप करने से वह आपकी shell हिस्ट्री में जमा हो जाती है।

## Key लीक हो जाए तो इसी क्रम में चलें

- प्रदाता के डैशबोर्ड में उसे **revoke या rotate करें**। [GitHub की गाइड](https://docs.github.com/en/authentication/keeping-your-account-and-data-secure/removing-sensitive-data-from-a-repository) इसे किसी भी हिस्ट्री सफ़ाई से पहले रखती है।
- **नई key बनाएँ**, सिर्फ़ ज़रूरी अनुमतियों के साथ, और जहाँ-जहाँ वह इस्तेमाल होती है वहाँ बदलें।
- ऐसे अनुरोध के लिए **usage और लॉग जाँचें** जो आपने नहीं किए। मिलें तो प्रदाता से संपर्क करें।
- मौजूदा फ़ाइलों, लॉग, tickets और चैट संदेशों से **secret हटाएँ**।
- **History के बारे में फ़ैसला करें।** पुरानी key बेकार हो जाने के बाद हिस्ट्री दोबारा लिखना बाधा डालने वाला और वैकल्पिक है।
- **एक सुरक्षा-रोक जोड़ें** ताकि उसी रास्ते से दोबारा लीक न हो।

History दोबारा लिखने के लिए GitHub अलग `git-filter-repo` टूल का दस्तावेज़ देता है। चलाने से पहले पूरा पेज पढ़ें। Commit hashes बदल जाते हैं, और कोई पुराना clone डेटा को वापस push कर सकता है। कॉपियाँ forks, clones और cached views में भी बची रह सकती हैं। इसलिए फ़ाइल या commit मिटाना कभी भी key revoke करने का विकल्प नहीं है।

## ज़रूरत पड़ने से पहले rotation की योजना बनाएँ

Rotation का मतलब है जानबूझकर key बदलना। एक शांत दिनचर्या ऐसी दिखती है: नई key बनाएँ, उसे deploy करें, पक्का करें कि अनुरोध सफल हो रहे हैं, फिर पुरानी revoke करें। लीक का शक हो तो overlap छोड़ें और तुरंत revoke करें, चाहे कुछ टूट जाए।

हर key के लिए लिखकर रखें: उसका नाम, कौन सी सेवा उसे इस्तेमाल करती है, उसका मालिक कौन है और वह कहाँ रखी है। Value कभी न लिखें। फिर जोखिम के हिसाब से समीक्षा की तारीख चुनें। OWASP सलाह देता है कि rotation कितनी बार हो, यह key के अधिकार और उसके exposure के अनुसार तय करें।

## और गहराई में

**नुकसान का दायरा छोटा करें।** हर प्रोजेक्ट और हर व्यक्ति के लिए अलग key रखें। प्रदाता सुविधा दे तो खर्च की सीमा लगाएँ, और जाँचें कि सीमा अनुरोध रोकती है या सिर्फ़ अलर्ट भेजती है। [OpenAI की सलाह](https://help.openai.com/en/articles/5112595-best-practices-for-api-key-safety) में expiry तारीख और IP allowlist भी शामिल हैं।

**Keys को client से दूर रखें।** ब्राउज़र या मोबाइल ऐप में भेजी गई कोई भी चीज़ निकाली जा सकती है। App और प्रदाता के बीच अपना सर्वर रखें।

**Platform को भी निगरानी करने दें।** GitHub कहता है कि [secret scanning](https://docs.github.com/en/code-security/secret-scanning/introduction/about-secret-scanning) public repositories की पूरी हिस्ट्री को बिना किसी लागत के कवर करती है। [Push protection](https://docs.github.com/en/code-security/secret-scanning/introduction/about-push-protection) ऐसे push को रोक सकता है जिसमें समर्थित प्रकार का secret हो। यह हर secret को नहीं पहचानता, और रोक को bypass किया जा सकता है।

**AI टूल का ध्यान रखें।** कोडिंग असिस्टेंट आपके प्रोजेक्ट की फ़ाइलें पढ़ सकता है। [Claude Code](@guide:claude-code) में deny rule `.env` पढ़ने को रोक सकता है; [प्रोजेक्ट में CLAUDE.md सेटअप](@guide:claude-md-project-setup) और [Claude Code चीट-शीट](@res:claude-code) भी देखें। नियम उस टूल के पढ़ने को सीमित करता है, हर उस प्रोग्राम को नहीं जिसे आप चलने देते हैं। Tool servers के लिए, [MCP config errors](@guide:mcp-config-errors) वाला हमारा पेज दिखाता है कि values साझा किए बिना config कैसे साझा करें। एजेंट जो सामग्री पढ़ता है उसमें दुर्भावनापूर्ण निर्देश हो सकते हैं, इसलिए [prompt injection](@guide:prompt-injection) के बारे में भी पढ़ें।

## यह सलाह कब लागू नहीं होती

यह पेज व्यक्तियों और छोटी टीमों के लिए ठीक है। Regulated या बड़े संगठनों में आम तौर पर secret storage, rotation और incident reporting के अनिवार्य नियम होते हैं। उनका पालन करें, और लीक के बारे में अपनी security टीम को जल्दी बताएँ। हमारा scanner सिखाने का औज़ार है, किसी नियमित रूप से maintain होने वाले scanner का विकल्प नहीं। व्यापक आदतों के लिए [AI का सुरक्षित इस्तेमाल](@guide:safety) और [सुरक्षित AI उपयोग चेकलिस्ट](@res:safety) देखें।

## अक्सर पूछे जाने वाले सवाल

### क्या private repository key रखने की सुरक्षित जगह है?

नहीं। Collaborators, integrations और local clones सबको एक कॉपी मिलती है। Repository बाद में public भी हो सकती है।

### मैंने commit तुरंत मिटा दिया। क्या फिर भी rotate करना ज़रूरी है?

हाँ। आप जान नहीं सकते कि बीच में किसने उसे कॉपी किया। Revoke करना ही वह चरण है जो उस कॉपी को बेकार करता है।

### क्या .env फ़ाइल को encrypt करना काफ़ी है?

इससे डिस्क खोने या फ़ोल्डर साझा होने पर मदद मिलती है। प्रोग्राम को फिर भी सादी value चाहिए, और decryption key को भी सुरक्षित जगह चाहिए।

### क्या मैं किसी सहकर्मी को चैट में key भेज सकता हूँ?

ऐसा न करें। हर व्यक्ति को अपनी key दें, या ऐसे secrets manager से साझा करें जो access दर्ज करता हो।

### लॉग में क्या दिखना चाहिए?

Variable का नाम और यह कि वह मौजूद था या नहीं। Value कभी नहीं, और पूरे अनुरोध headers के साथ सावधानी बरतें।
