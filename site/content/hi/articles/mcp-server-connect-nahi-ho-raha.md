---
id: mcp-config-errors
title: MCP Server Connect नहीं हो रहा: config JSON ठीक करें
description: MCP server कनेक्ट नहीं हो रहा? config फ़ाइल का पथ, JSON फ़ील्ड और log जाँचें, फिर अपनी config पर standard library वाला Python चेकर चलाएँ।
order: 206
category: agents-tools
tags: MCP|समस्या-निवारण|Claude Code
tagkeys: mcp|ai-agent
flow: स्थिति पढ़ें>सही फ़ाइल ढूँढें>JSON जाँचें>कमांड चलाएँ>log पढ़ें
glance: पहली जाँच=claude mcp list|पुराना जाल=type के बिना url|संपादन के बाद=client दोबारा शुरू करें
anchors: MCP server कनेक्ट नहीं हो रहा|MCP failed to connect|mcp config json|claude_desktop_config.json
sources: MCP: Connect to local servers|https://modelcontextprotocol.io/docs/develop/connect-local-servers;;MCP: Debugging|https://modelcontextprotocol.io/docs/tools/debugging;;MCP Inspector|https://modelcontextprotocol.io/docs/tools/inspector;;Claude Code: MCP quickstart and troubleshooting|https://code.claude.com/docs/en/mcp-quickstart;;Claude Code: MCP reference|https://code.claude.com/docs/en/mcp
related: mcp, mcp-server-tutorial, claude-code, prompt-injection
level: मध्यम
value: MCP config फ़ाइलों के लिए standard library वाला Python चेकर जो आपकी वैल्यू कभी नहीं छापता, चलने लायक टूटे नमूने और लक्षण-तालिका के साथ।
format: troubleshooting
opening: mistake
date: 2027-01-22
publish_at: 2027-01-22T04:00
verified: 2026-12-05
code_test: run
approved: 2026-12-05 owner standing rule 2026-12-04: web articles publish when QA passes; translation reviewed by a separate AI agent (owner decision 2026-12-05 relayed by coordinating session: no native review)
---

अगर आपका MCP server कनेक्ट नहीं हो रहा, तो गलती आम तौर पर चार जगहों में से किसी एक में होती है: **ग़लत config फ़ाइल, टूटा JSON या ग़लत फ़ील्ड, launch कमांड का विफल होना, या ऐसा client जिसे आपने दोबारा शुरू नहीं किया**। इसी क्रम में जाँचें। Claude Code में `claude mcp list` से शुरू करें। Claude Desktop में Settings, Developer, Edit Config से config खोलें, फिर log पढ़ें।

यह पेज सिर्फ़ मरम्मत के लिए है। अवधारणा के लिए [MCP क्या है](@guide:mcp) पढ़ें। शून्य से server बनाने के लिए [MCP server ट्यूटोरियल](@guide:mcp-server-tutorial) का पालन करें।

## पहले लक्षण मिलाएँ

| आप क्या देखते हैं | संभावित कारण | पहला कदम |
| --- | --- | --- |
| Claude Code कोई MCP server नहीं दिखाता | ग़लत folder, scope या फ़ाइल | नीचे फ़ाइल तालिका देखें |
| `Failed to connect` | कमांड विफल या URL जवाब नहीं देता | `claude mcp get <name>`, फिर कमांड खुद चलाएँ |
| `Pending approval` | project server अभी मंज़ूर नहीं | `claude` चलाएँ और मंज़ूरी दें |
| `has a "url" but no "type"` | type के बिना remote प्रविष्टि | `"type": "http"` (या `sse`, `ws`) जोड़ें |
| शुरू होते समय timeout | पहला रन धीमा, जैसे package डाउनलोड | दोबारा कोशिश करें, या `MCP_TIMEOUT` बढ़ाएँ |
| कनेक्ट हुआ, पर कोई टूल नहीं | अक्सर कोई environment variable गायब | server के दस्तावेज़ पढ़ें, `env` भरें |
| Claude Desktop में server गायब | JSON syntax, ग़लत पथ, पूरा restart नहीं | syntax जाँचें, पूरी तरह बंद करें, log पढ़ें |

Claude Code वाली पंक्तियाँ उसकी [समस्या-निवारण गाइड](https://code.claude.com/docs/en/mcp-quickstart) के अनुसार हैं। स्थितियाँ और संदेश version के साथ बदलते हैं, इसलिए आपके अलग दिखें तो पहले अपडेट करें।

## क्या आप सही फ़ाइल संपादित कर रहे हैं?

| client और scope | फ़ाइल |
| --- | --- |
| Claude Desktop, macOS | `~/Library/Application Support/Claude/claude_desktop_config.json` |
| Claude Desktop, Windows | `%APPDATA%\Claude\claude_desktop_config.json` |
| Claude Desktop, Linux | `~/.config/Claude/claude_desktop_config.json` |
| Claude Code, local (डिफ़ॉल्ट) | `~/.claude.json`, project की प्रविष्टि के अंदर |
| Claude Code, project | project root में `.mcp.json` |
| Claude Code, user | `~/.claude.json`, शीर्ष-स्तर `mcpServers` |

Claude Desktop और Claude Code ये फ़ाइलें साझा नहीं करते। Claude Code के दस्तावेज़ वे पथ भी बताते हैं जिन्हें वह **नहीं** पढ़ता, जिनमें `~/.claude/mcp.json` और `~/.claude/.mcp.json` शामिल हैं। local scope वाला server उसी project का होता है जहाँ आपने उसे जोड़ा, इसलिए दूसरे folder में वह गायब लगता है। वहाँ दोबारा जोड़ें, या `--scope user` इस्तेमाल करें।

इस टूल में नए हैं? [पहला Claude Code सेशन](@guide:claude-code) देखें। ध्यान दें कि [CLAUDE.md](@guide:claude-md-project-setup) में निर्देश रहते हैं, server की परिभाषाएँ नहीं।

## सही फ़ाइल कैसी दिखती है

आधिकारिक quickstart से ली गई इस `.mcp.json` में एक remote और एक local server है:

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

remote प्रविष्टियों को `type` और `url` चाहिए। local (stdio) प्रविष्टियों को `command` चाहिए, आम तौर पर `args` के साथ, और वैकल्पिक रूप से `env`। Claude Code बिना `type` की प्रविष्टि को stdio मानता है, इसीलिए अकेला `url` विफल होता है। आधिकारिक Claude Desktop गाइड local प्रविष्टियाँ `command` और `args` के साथ दिखाती है, इसलिए यह न मान लें कि Claude Code से कॉपी की remote प्रविष्टि वहाँ चलेगी।

देखने लायक आम गलतियाँ:

- आख़िरी item के बाद कॉमा, या comments। मानक JSON दोनों की अनुमति नहीं देता।
- Windows पथ में अकेले backslash। JSON के अंदर `C:\\Users\\name\\data` लिखें।
- पूरी कमांड लाइन `command` में डालना। वहाँ प्रोग्राम रखें और हर argument `args` में।
- `./data` जैसे relative पथ। [debugging गाइड](https://modelcontextprotocol.io/docs/tools/debugging) चेतावनी देती है कि working directory अपरिभाषित हो सकती है, इसलिए absolute पथ इस्तेमाल करें।
- एक ही key दो बार। Python का parser सिर्फ़ आख़िरी रखता है, और दूसरे parser भी चुपचाप ऐसा कर सकते हैं।

JSON हाथ से टाइप नहीं करना चाहते? [MCP config generator](/hi/apps/mcp-config-generator/) आपके client के लिए ब्लॉक बना देता है।

## निदान स्क्रिप्ट चलाएँ

इसे `mcp_check.py` नाम से सहेजें। यह केवल standard library इस्तेमाल करती है, आपकी मशीन पर चलती है, कोई network कनेक्शन नहीं खोलती और कोई server शुरू नहीं करती। यह फ़ील्ड के नाम, server के नाम और पंक्ति-संख्या बताती है, वैल्यू कभी नहीं।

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

पहले बिना किसी argument के `python3 mcp_check.py` चलाएँ। यह स्क्रिप्ट में बने जानबूझकर टूटे नमूने को परखती है और अंत में `self-test passed` आना चाहिए। उस रन का आउटपुट यह है:

```text
WARN files: 'command' contains spaces: move arguments into 'args'
ERROR files: 'args' must be a list of strings
ERROR remote: has 'url' but 'type' is missing or stdio
WARN db: args[0] is not an absolute path
WARN db: env.TOKEN: variable DEMO_TOKEN is not set and has no default
self-test passed
```

तीन टूटी प्रविष्टियों से दो error और तीन warning। फिर अपनी फ़ाइल जाँचें:

```bash
python3 mcp_check.py .mcp.json code
python3 mcp_check.py "$HOME/Library/Application Support/Claude/claude_desktop_config.json" desktop
```

`ERROR` होने पर exit code 1 होता है। `WARN` पंक्तियाँ संकेत हैं जो झूठी घंटी भी हो सकती हैं। साफ़ नतीजे का मतलब है कि ढाँचा सही दिखता है, यह **नहीं** कि server चलता है। स्क्रिप्ट `~/.claude.json` के अंदर प्रति-project प्रविष्टियाँ नहीं पढ़ती; उनके लिए `claude mcp get <name>` इस्तेमाल करें।

मदद माँगने के लिए अपनी config किसी चैट या सार्वजनिक issue में न चिपकाएँ। उसमें token हो सकते हैं। इसकी जगह चेकर की पंक्तियाँ साझा करें।

## launch कमांड को सीधे परखें

`command` और `args` को टर्मिनल में कॉपी करें। [local server गाइड](https://modelcontextprotocol.io/docs/develop/connect-local-servers) ठीक यही सुझाती है। शुरू होकर इनपुट का इंतज़ार करने वाला प्रोग्राम अच्छा संकेत है। error आम तौर पर बताता है कि क्या कमी है, जैसे Node.js। सिर्फ़ भरोसेमंद package चलाएँ, क्योंकि वे आपकी अनुमतियों से चलते हैं।

अगर टर्मिनल में चलता है पर client में नहीं, तो environment की तुलना करें:

- stdio server को environment variables का सिर्फ़ सीमित सेट विरासत में मिलता है। जो चाहिए वह `env` से दें।
- हो सकता है client को प्रोग्राम न मिले। `which npx` (macOS, Linux) चलाएँ और `command` में पूरा पथ दें।
- जाँचें कि `claude mcp get <name>` जो कमांड दिखाता है वही है जो आप चाहते थे। CLI से जोड़ते समय `--` को Claude के options और server कमांड को अलग करना चाहिए।

```bash
claude mcp add --env API_KEY=YOUR_KEY --transport stdio myserver -- npx -y your-server-package
```

`your-server-package` और `YOUR_KEY` placeholder हैं। remote server के लिए उसके URL पर `curl -I` बताता है कि वह जवाब देता है या नहीं: `401` या `403` का मतलब है कि आपको authenticate करना होगा, जबकि `404` या `405` पर भी server चालू हो सकता है, क्योंकि बहुत से endpoint सिर्फ़ POST लेते हैं। PowerShell में `curl.exe` इस्तेमाल करें।

## बदलाव लागू करें और log पढ़ें

Claude Code `.mcp.json` को सेशन शुरू होते समय पढ़ता है, इसलिए बाहर निकलें और दोबारा शुरू करें। अगर कभी किसी project server को अस्वीकार किया था, तो `claude mcp reset-project-choices` चलाएँ। Claude Desktop में ऐप पूरी तरह बंद करें; सिर्फ़ window बंद करना काफ़ी नहीं।

Claude Code में धीमे पहले start के लिए startup सीमा (मिलीसेकंड) बढ़ाएँ:

```bash
MCP_TIMEOUT=60000 claude
```

Claude Desktop MCP के log यहाँ लिखता है:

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

`mcp.log` में कनेक्शन की घटनाएँ और विफलताएँ रहती हैं। `mcp-server-NAME.log` में उस server का stderr रहता है, जिसमें सिर्फ़ error नहीं होते। log में निजी डेटा हो सकता है, इसलिए साझा करने से पहले पढ़ें।

## गहराई में

**stdout protocol का है।** stdio server को stdout पर log नहीं करना चाहिए; एक भटका `print()` भी संदेश बिगाड़ सकता है। stderr पर log करें।

**अपने client के बिना परखें।** [MCP Inspector](https://modelcontextprotocol.io/docs/tools/inspector) सीधे server से जुड़ता है:

```bash
npx @modelcontextprotocol/inspector node /absolute/path/to/server.js
```

जब हमने जाँचा, तब इसे Node.js 22.23.4+, 24.22.1+ या 26.12.1+ चाहिए था। अगर Inspector जुड़ जाता है और आपका client नहीं, तो config, environment और client के log देखें। दोनों विफल हों, तो server देखें। उसके दस्तावेज़ यह भी चेतावनी देते हैं कि वह `env` के secrets सहेज सकता है, इसलिए पहले वह नोट पढ़ें।

**`.mcp.json` में variables।** Claude Code `command`, `args`, `env`, `url` और `headers` में `${VAR}` और `${VAR:-default}` को फैलाता है। इससे टीम token commit किए बिना फ़ाइल commit कर सकती है। बिना default वाला unset variable वैसे ही टेक्स्ट रहता है और warning देता है। [MCP reference](https://code.claude.com/docs/en/mcp) देखें।

**कनेक्ट होना सुरक्षित होना नहीं है।** टूल के नतीजे वह टेक्स्ट हैं जिसे मॉडल पढ़ता है, इसलिए [agents](@guide:agents) को लिखने की पहुँच देने से पहले [prompt injection](@guide:prompt-injection) के जोखिम और [AI को सुरक्षित इस्तेमाल करने](@guide:safety) की आदतें देख लें।

## अक्सर पूछे जाने वाले सवाल

### server Claude Desktop में चलता है पर Claude Code में क्यों नहीं?

वे अलग फ़ाइलें पढ़ते हैं। server को Claude Code में भी जोड़ें। macOS या WSL पर `claude mcp add-from-claude-desktop` प्रविष्टियाँ आयात कर सकता है।

### मेरे संपादन से कुछ क्यों नहीं बदलता?

पथ जाँचें, फिर client restart करें। Claude Code में `claude mcp list` चलाएँ और parse warning देखें; बिगड़ी प्रविष्टियाँ छोड़ दी जाती हैं जबकि बाकी लोड हो जाती हैं।

### क्या जाँच पास होने का मतलब है कि server कनेक्ट होगा?

नहीं। स्क्रिप्ट सिर्फ़ टेक्स्ट पढ़ती है। credentials, packages, network और protocol की समस्याओं के लिए कमांड परीक्षण, log या Inspector चाहिए।

### API keys कहाँ रखूँ?

ऐसी फ़ाइल के `env` में जिसे सिर्फ़ आप पढ़ सकें, या Claude Code में `${VAR}` reference के पीछे, जो साझा `.mcp.json` के लिए सही विकल्प है। असली key कभी commit न करें, और गलती से साझा हुई किसी भी key को रद्द करें।
