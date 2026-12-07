---
id: mcp-config-errors
title: MCP सर्वर कनेक्ट नहीं हो रहा: कॉन्फ़िग JSON ठीक करें
description: MCP सर्वर कनेक्ट नहीं हो रहा? कॉन्फ़िग फ़ाइल का पथ, JSON फ़ील्ड और लॉग जाँचें, फिर अपनी कॉन्फ़िग पर स्टैंडर्ड लाइब्रेरी वाला Python चेकर चलाएँ।
order: 206
category: agents-tools
tags: MCP|समस्या-निवारण|Claude Code
tagkeys: mcp|ai-agent
flow: स्थिति पढ़ें>सही फ़ाइल ढूँढें>JSON जाँचें>कमांड चलाएँ>लॉग पढ़ें
glance: पहली जाँच=claude mcp list|पुराना जाल=type के बिना url|संपादन के बाद=क्लाइंट दोबारा शुरू करें
anchors: MCP सर्वर कनेक्ट नहीं हो रहा|MCP कनेक्ट नहीं हुआ|mcp config json|claude_desktop_config.json
sources: MCP: Connect to local servers|https://modelcontextprotocol.io/docs/develop/connect-local-servers;;MCP: Debugging|https://modelcontextprotocol.io/docs/tools/debugging;;MCP Inspector|https://modelcontextprotocol.io/docs/tools/inspector;;Claude Code: MCP quickstart and troubleshooting|https://code.claude.com/docs/en/mcp-quickstart;;Claude Code: MCP reference|https://code.claude.com/docs/en/mcp
related: mcp, mcp-server-tutorial, claude-code, prompt-injection
level: मध्यम
value: MCP कॉन्फ़िग फ़ाइलों के लिए स्टैंडर्ड लाइब्रेरी वाला Python चेकर जो आपकी वैल्यू कभी नहीं छापता, चलने लायक टूटे नमूने और लक्षण-तालिका के साथ।
format: troubleshooting
opening: mistake
date: 2027-01-22
publish_at: 2027-01-22T04:00
verified: 2026-12-05
code_test: run
approved: 2026-12-05 owner standing rule 2026-12-04: web articles publish when QA passes; translation reviewed by a separate AI agent (owner decision 2026-12-05 relayed by coordinating session: no native review)
---

अगर आपका MCP सर्वर कनेक्ट नहीं हो रहा, तो ग़लती आम तौर पर चार जगहों में से किसी एक में होती है: **ग़लत कॉन्फ़िग फ़ाइल, टूटा JSON या ग़लत फ़ील्ड, लॉन्च कमांड का विफल होना, या ऐसा क्लाइंट जिसे आपने दोबारा शुरू नहीं किया**। इसी क्रम में जाँचें। Claude Code में `claude mcp list` से शुरू करें। Claude Desktop में Settings, Developer, Edit Config से कॉन्फ़िग खोलें, फिर लॉग पढ़ें।

यह पेज सिर्फ़ मरम्मत के लिए है। अवधारणा के लिए [MCP क्या है](@guide:mcp) पढ़ें। शून्य से सर्वर बनाने के लिए [MCP सर्वर ट्यूटोरियल](@guide:mcp-server-tutorial) का पालन करें।

## पहले लक्षण मिलाएँ

| आप क्या देखते हैं | संभावित कारण | पहला चरण |
| --- | --- | --- |
| Claude Code कोई MCP सर्वर नहीं दिखाता | ग़लत फ़ोल्डर, स्कोप या फ़ाइल | नीचे फ़ाइल तालिका देखें |
| `Failed to connect` | कमांड विफल या URL जवाब नहीं देता | `claude mcp get <name>`, फिर कमांड खुद चलाएँ |
| `Pending approval` | प्रोजेक्ट सर्वर अभी मंज़ूर नहीं | `claude` चलाएँ और मंज़ूरी दें |
| `has a "url" but no "type"` | `type` के बिना रिमोट प्रविष्टि | `"type": "http"` (या `sse`, `ws`) जोड़ें |
| शुरू होते समय टाइमआउट | पहला रन धीमा, जैसे पैकेज डाउनलोड | दोबारा कोशिश करें, या `MCP_TIMEOUT` बढ़ाएँ |
| कनेक्ट हुआ, पर कोई टूल नहीं | अक्सर कोई एनवायरनमेंट वेरिएबल गायब | सर्वर के दस्तावेज़ पढ़ें, `env` भरें |
| Claude Desktop में सर्वर गायब | JSON सिंटैक्स, ग़लत पथ, पूरा रीस्टार्ट नहीं | सिंटैक्स जाँचें, पूरी तरह बंद करें, लॉग पढ़ें |

Claude Code वाली पंक्तियाँ उसकी [समस्या-निवारण गाइड](https://code.claude.com/docs/en/mcp-quickstart) के अनुसार हैं। स्थितियाँ और संदेश वर्ज़न के साथ बदलते हैं, इसलिए आपके अलग दिखें तो पहले अपडेट करें।

## क्या आप सही फ़ाइल संपादित कर रहे हैं?

| क्लाइंट और स्कोप | फ़ाइल |
| --- | --- |
| Claude Desktop, macOS | `~/Library/Application Support/Claude/claude_desktop_config.json` |
| Claude Desktop, Windows | `%APPDATA%\Claude\claude_desktop_config.json` |
| Claude Desktop, Linux | `~/.config/Claude/claude_desktop_config.json` |
| Claude Code, लोकल (डिफ़ॉल्ट) | `~/.claude.json`, प्रोजेक्ट की प्रविष्टि के अंदर |
| Claude Code, प्रोजेक्ट | प्रोजेक्ट की रूट डायरेक्टरी में `.mcp.json` |
| Claude Code, यूज़र | `~/.claude.json`, शीर्ष-स्तर `mcpServers` |

Claude Desktop और Claude Code ये फ़ाइलें साझा नहीं करते। Claude Code के दस्तावेज़ वे पथ भी बताते हैं जिन्हें वह **नहीं** पढ़ता, जिनमें `~/.claude/mcp.json` और `~/.claude/.mcp.json` शामिल हैं। लोकल-स्कोप वाला सर्वर उसी प्रोजेक्ट का होता है जहाँ आपने उसे जोड़ा, इसलिए दूसरे फ़ोल्डर में वह गायब लगता है। वहाँ दोबारा जोड़ें, या `--scope user` इस्तेमाल करें।

इस टूल में नए हैं? [पहला Claude Code सेशन](@guide:claude-code) देखें। ध्यान दें कि [CLAUDE.md](@guide:claude-md-project-setup) में निर्देश रहते हैं, सर्वर की परिभाषाएँ नहीं।

## सही फ़ाइल कैसी दिखती है

आधिकारिक क्विकस्टार्ट से ली गई इस `.mcp.json` में एक रिमोट और एक लोकल सर्वर है:

```json
{
  "mcpServers": {
    "claude-code-docs": {
      "type": "http",
      "url": "https://code.claude.com/docs/mcp"
    },
    "playwright": {
      "type": "stdio",
      "command": "npx",
      "args": ["-y", "@playwright/mcp@latest"]
    }
  }
}
```

रिमोट प्रविष्टियों को `type` और `url` चाहिए। लोकल (stdio) प्रविष्टियों को `command` चाहिए, आम तौर पर `args` के साथ, और वैकल्पिक रूप से `env`। Claude Code बिना `type` की प्रविष्टि को stdio मानता है, इसीलिए अकेला `url` विफल होता है। आधिकारिक Claude Desktop गाइड लोकल प्रविष्टियाँ `command` और `args` के साथ दिखाती है, इसलिए यह न मान लें कि Claude Code से कॉपी की रिमोट प्रविष्टि वहाँ चलेगी।

देखने लायक आम ग़लतियाँ:

- आख़िरी आइटम के बाद कॉमा, या कमेंट। मानक JSON दोनों की अनुमति नहीं देता।
- Windows पथ में अकेले बैकस्लैश। JSON के अंदर `C:\\Users\\name\\data` लिखें।
- पूरी कमांड लाइन `command` में डालना। वहाँ प्रोग्राम रखें और हर आर्गुमेंट `args` में।
- `./data` जैसे रिलेटिव पथ। [डीबगिंग गाइड](https://modelcontextprotocol.io/docs/tools/debugging) चेतावनी देती है कि वर्किंग डायरेक्टरी अपरिभाषित हो सकती है, इसलिए एब्सोल्यूट पथ इस्तेमाल करें।
- एक ही key दो बार। Python का पार्सर सिर्फ़ आख़िरी रखता है, और दूसरे पार्सर भी चुपचाप ऐसा कर सकते हैं।

JSON हाथ से टाइप नहीं करना चाहते? [MCP कॉन्फ़िग जेनरेटर](/hi/apps/mcp-config-generator/) आपके क्लाइंट के लिए ब्लॉक बना देता है।

## निदान स्क्रिप्ट चलाएँ

इसे `mcp_check.py` नाम से सहेजें। यह केवल स्टैंडर्ड लाइब्रेरी इस्तेमाल करती है, आपकी मशीन पर चलती है, कोई नेटवर्क कनेक्शन नहीं खोलती और कोई सर्वर शुरू नहीं करती। यह फ़ील्ड के नाम, सर्वर के नाम और पंक्ति-संख्या बताती है, वैल्यू कभी नहीं।

```python
import json, os, re, sys

TYPES = {"stdio", "http", "streamable-http", "sse", "ws"}
VAR = re.compile(r"\$\{([A-Za-z_][A-Za-z0-9_]*)(:-[^}]*)?\}")

def check(text, client="code", env=None):
    """client: 'code' (.mcp.json) or 'desktop'. Never returns config values."""
    env = os.environ if env is None else env
    out, dups = [], []

    def pairs(items):
        seen = {}
        for key, value in items:
            if key in seen:
                dups.append(key)
            seen[key] = value
        return seen

    try:
        data = json.loads(text, object_pairs_hook=pairs)
    except json.JSONDecodeError as e:
        return [f"ERROR json: line {e.lineno} column {e.colno}: {e.msg}"]
    out += [f"ERROR duplicate key '{k}': only the last one survives" for k in dups]
    servers = data.get("mcpServers") if isinstance(data, dict) else None
    if not isinstance(servers, dict):
        return out + ["ERROR top level: no 'mcpServers' object"]
    for name, s in servers.items():
        def add(level, msg):
            out.append(f"{level} {name}: {msg}")
        if not isinstance(s, dict):
            add("ERROR", "entry is not an object")
            continue
        kind = s.get("type")
        if kind is not None and (not isinstance(kind, str) or kind not in TYPES):
            add("ERROR", "unknown 'type'")
        if "url" in s and kind in (None, "stdio"):
            add("ERROR", "has 'url' but 'type' is missing or stdio")
        elif kind in (None, "stdio"):
            cmd = s.get("command")
            if not isinstance(cmd, str) or not cmd.strip():
                add("ERROR", "stdio server needs a 'command' string")
            elif " " in cmd and not os.path.isabs(cmd):
                add("WARN", "'command' contains spaces: move arguments into 'args'")
        elif not isinstance(s.get("url"), str) or not s["url"].strip():
            add("ERROR", "remote server needs 'url'")
        args = s.get("args", [])
        if not isinstance(args, list) or not all(isinstance(a, str) for a in args):
            add("ERROR", "'args' must be a list of strings")
            args = []
        envmap = s.get("env", {})
        if not isinstance(envmap, dict) or not all(isinstance(v, str) for v in envmap.values()):
            add("ERROR", "'env' must map names to strings")
            envmap = {}
        headers = s.get("headers", {})
        headers = headers if isinstance(headers, dict) else {}
        fields = [("command", s.get("command")), ("url", s.get("url"))]
        fields += [(f"args[{i}]", a) for i, a in enumerate(args)]
        fields += [(f"env.{k}", v) for k, v in envmap.items()]
        fields += [(f"headers.{k}", v) for k, v in headers.items()]
        for field, value in fields:
            if not isinstance(value, str):
                continue
            if value != value.strip():
                add("WARN", f"{field} has leading or trailing whitespace")
            if field.startswith(("command", "args")) and value.startswith(("./", "../", "~", ".\\")):
                add("WARN", f"{field} is not an absolute path")
            for var, default in VAR.findall(value):
                if client == "desktop":
                    add("WARN", f"{field} uses ${{{var}}}: expansion is documented for Claude Code")
                elif not default and var not in env:
                    add("WARN", f"{field}: variable {var} is not set and has no default")
    return out

SAMPLE = r"""{
  "mcpServers": {
    "files": {"command": "npx -y some-server", "args": "./data"},
    "remote": {"url": "https://example.com/mcp"},
    "db": {"type": "stdio", "command": "node", "args": ["./server.js"],
           "env": {"TOKEN": "${DEMO_TOKEN}"}}
  }
}"""

def selftest():
    found = check(SAMPLE, env={})
    for line in found:
        print(line)
    assert len(found) == 5, found
    assert sum(x.startswith("ERROR") for x in found) == 2
    assert check('{"mcpServers": {},}')[0].startswith("ERROR json: line 1")
    assert "duplicate" in check('{"mcpServers": {}, "mcpServers": {}}')[0]
    good = '{"mcpServers": {"a": {"type": "http", "url": "https://example.com/mcp"}}}'
    assert check(good) == []
    secret = '{"mcpServers": {"a": {"command": "x", "env": {"K": " s3cr3t "}}}}'
    assert "s3cr3t" not in " ".join(check(secret))
    print("self-test passed")

if __name__ == "__main__":
    if len(sys.argv) < 2:
        selftest()
    else:
        with open(sys.argv[1], encoding="utf-8-sig") as f:
            result = check(f.read(), sys.argv[2] if len(sys.argv) > 2 else "code")
        print("\n".join(result) or "No problems found by these checks")
        sys.exit(1 if any(x.startswith("ERROR") for x in result) else 0)
```

पहले बिना किसी आर्गुमेंट के `python3 mcp_check.py` चलाएँ। यह स्क्रिप्ट में बने जानबूझकर टूटे नमूने को परखती है और अंत में `self-test passed` आना चाहिए। उस रन का आउटपुट यह है:

```text
WARN files: 'command' contains spaces: move arguments into 'args'
ERROR files: 'args' must be a list of strings
ERROR remote: has 'url' but 'type' is missing or stdio
WARN db: args[0] is not an absolute path
WARN db: env.TOKEN: variable DEMO_TOKEN is not set and has no default
self-test passed
```

तीन टूटी प्रविष्टियों से दो त्रुटि और तीन चेतावनी। फिर अपनी फ़ाइल जाँचें:

```bash
python3 mcp_check.py .mcp.json code
python3 mcp_check.py "$HOME/Library/Application Support/Claude/claude_desktop_config.json" desktop
```

`ERROR` होने पर एग्ज़िट कोड 1 होता है। `WARN` पंक्तियाँ संकेत हैं जो झूठी घंटी भी हो सकती हैं। साफ़ नतीजे का मतलब है कि ढाँचा सही दिखता है, यह **नहीं** कि सर्वर चलता है। स्क्रिप्ट `~/.claude.json` के अंदर प्रति-प्रोजेक्ट प्रविष्टियाँ नहीं पढ़ती; उनके लिए `claude mcp get <name>` इस्तेमाल करें।

मदद माँगने के लिए अपनी कॉन्फ़िग किसी चैट या सार्वजनिक इश्यू में न चिपकाएँ। उसमें टोकन हो सकते हैं। इसकी जगह चेकर की पंक्तियाँ साझा करें।

## लॉन्च कमांड को सीधे परखें

`command` और `args` को टर्मिनल में कॉपी करें। [लोकल सर्वर गाइड](https://modelcontextprotocol.io/docs/develop/connect-local-servers) ठीक यही सुझाती है। शुरू होकर इनपुट का इंतज़ार करने वाला प्रोग्राम अच्छा संकेत है। त्रुटि आम तौर पर बताता है कि क्या कमी है, जैसे Node.js। सिर्फ़ भरोसेमंद पैकेज चलाएँ, क्योंकि वे आपकी अनुमतियों से चलते हैं।

अगर टर्मिनल में चलता है पर क्लाइंट में नहीं, तो एनवायरनमेंट की तुलना करें:

- stdio सर्वर को एनवायरनमेंट वेरिएबल का सिर्फ़ सीमित सेट विरासत में मिलता है। जो चाहिए वह `env` से दें।
- हो सकता है क्लाइंट को प्रोग्राम न मिले। `which npx` (macOS, Linux) चलाएँ और `command` में पूरा पथ दें।
- जाँचें कि `claude mcp get <name>` जो कमांड दिखाता है वही है जो आप चाहते थे। CLI से जोड़ते समय `--` को Claude के ऑप्शन और सर्वर कमांड को अलग करना चाहिए।

```bash
claude mcp add --env API_KEY=YOUR_KEY --transport stdio myserver -- npx -y your-server-package
```

`your-server-package` और `YOUR_KEY` प्लेसहोल्डर हैं। रिमोट सर्वर के लिए उसके URL पर `curl -I` बताता है कि वह जवाब देता है या नहीं: `401` या `403` का मतलब है कि आपको प्रमाणित (authenticate) करना होगा, जबकि `404` या `405` पर भी सर्वर चालू हो सकता है, क्योंकि बहुत से एंडपॉइंट सिर्फ़ POST लेते हैं। PowerShell में `curl.exe` इस्तेमाल करें।

## बदलाव लागू करें और लॉग पढ़ें

Claude Code `.mcp.json` को सेशन शुरू होते समय पढ़ता है, इसलिए बाहर निकलें और दोबारा शुरू करें। अगर कभी किसी प्रोजेक्ट सर्वर को अस्वीकार किया था, तो `claude mcp reset-project-choices` चलाएँ। Claude Desktop में ऐप पूरी तरह बंद करें; सिर्फ़ विंडो बंद करना काफ़ी नहीं।

Claude Code में धीमे पहले स्टार्ट के लिए स्टार्टअप सीमा (मिलीसेकंड) बढ़ाएँ:

```bash
MCP_TIMEOUT=60000 claude
```

Claude Desktop MCP के लॉग यहाँ लिखता है:

```bash
# macOS
tail -n 20 -F ~/Library/Logs/Claude/mcp*.log
# Linux
tail -n 20 -F ~/.config/Claude/logs/mcp*.log
```

```powershell
# Windows
type "$env:AppData\Claude\logs\mcp*.log"
```

`mcp.log` में कनेक्शन की घटनाएँ और विफलताएँ रहती हैं। `mcp-server-NAME.log` में उस सर्वर का stderr रहता है, जिसमें सिर्फ़ त्रुटि नहीं होते। लॉग में निजी डेटा हो सकता है, इसलिए साझा करने से पहले पढ़ें।

## गहराई में

**stdout प्रोटोकॉल का है।** stdio सर्वर को stdout पर लॉग नहीं करना चाहिए; एक भटका `print()` भी संदेश बिगाड़ सकता है। stderr पर लॉग करें।

**अपने क्लाइंट के बिना परखें।** [MCP Inspector](https://modelcontextprotocol.io/docs/tools/inspector) सीधे सर्वर से जुड़ता है:

```bash
npx @modelcontextprotocol/inspector node /absolute/path/to/server.js
```

जब हमने जाँचा, तब इसे Node.js 22.23.4+, 24.22.1+ या 26.12.1+ चाहिए था। अगर Inspector जुड़ जाता है और आपका क्लाइंट नहीं, तो कॉन्फ़िग, एनवायरनमेंट और क्लाइंट के लॉग देखें। दोनों विफल हों, तो सर्वर देखें। उसके दस्तावेज़ यह भी चेतावनी देते हैं कि वह `env` के सीक्रेट सहेज सकता है, इसलिए पहले वह नोट पढ़ें।

**`.mcp.json` में वेरिएबल।** Claude Code `command`, `args`, `env`, `url` और `headers` में `${VAR}` और `${VAR:-default}` को फैलाता है। इससे टीम टोकन कमिट किए बिना फ़ाइल कमिट कर सकती है। बिना डिफ़ॉल्ट वाला, सेट न किया हुआ वेरिएबल वैसे ही टेक्स्ट रहता है और चेतावनी देता है। [MCP रेफ़रेंस](https://code.claude.com/docs/en/mcp) देखें।

**कनेक्ट होना सुरक्षित होना नहीं है।** टूल के नतीजे वह टेक्स्ट हैं जिसे मॉडल पढ़ता है, इसलिए [एजेंट](@guide:agents) को लिखने की पहुँच देने से पहले [prompt injection](@guide:prompt-injection) के जोखिम और [AI को सुरक्षित इस्तेमाल करने](@guide:safety) की आदतें देख लें।

## अक्सर पूछे जाने वाले सवाल

### सर्वर Claude Desktop में चलता है पर Claude Code में क्यों नहीं?

वे अलग फ़ाइलें पढ़ते हैं। सर्वर को Claude Code में भी जोड़ें। macOS या WSL पर `claude mcp add-from-claude-desktop` प्रविष्टियाँ आयात कर सकता है।

### मेरे संपादन से कुछ क्यों नहीं बदलता?

पथ जाँचें, फिर क्लाइंट रीस्टार्ट करें। Claude Code में `claude mcp list` चलाएँ और पार्स चेतावनी देखें; बिगड़ी प्रविष्टियाँ छोड़ दी जाती हैं जबकि बाकी लोड हो जाती हैं।

### क्या जाँच पास होने का मतलब है कि सर्वर कनेक्ट होगा?

नहीं। स्क्रिप्ट सिर्फ़ टेक्स्ट पढ़ती है। क्रेडेंशियल, पैकेज, नेटवर्क और प्रोटोकॉल की समस्याओं के लिए कमांड परीक्षण, लॉग या Inspector चाहिए।

### API keys कहाँ रखूँ?

ऐसी फ़ाइल के `env` में जिसे सिर्फ़ आप पढ़ सकें, या Claude Code में `${VAR}` रेफ़रेंस के पीछे, जो साझा `.mcp.json` के लिए सही विकल्प है। असली key कभी कमिट न करें, और ग़लती से साझा हुई किसी भी key को रद्द करें।
