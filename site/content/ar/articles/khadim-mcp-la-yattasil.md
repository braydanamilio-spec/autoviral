---
id: mcp-config-errors
title: خادم MCP لا يتصل: أصلح ملف الإعدادات JSON
description: خادم MCP لا يتصل؟ تحقق من مسار ملف الإعدادات وحقول JSON والسجلات، ثم شغّل فاحص Python من المكتبة القياسية على ملفك.
order: 206
category: agents-tools
tags: MCP|استكشاف الأخطاء|Claude Code
tagkeys: mcp|ai-agent
flow: اقرأ الحالة>اعثر على الملف الصحيح>افحص JSON>شغّل الأمر>اقرأ السجلات
glance: الفحص الأول=claude mcp list|الفخ المعتاد=url دون type|بعد التعديل=أعد تشغيل العميل
anchors: خادم MCP لا يتصل|MCP failed to connect|mcp config json|claude_desktop_config.json
sources: MCP: Connect to local servers|https://modelcontextprotocol.io/docs/develop/connect-local-servers;;MCP: Debugging|https://modelcontextprotocol.io/docs/tools/debugging;;MCP Inspector|https://modelcontextprotocol.io/docs/tools/inspector;;Claude Code: MCP quickstart and troubleshooting|https://code.claude.com/docs/en/mcp-quickstart;;Claude Code: MCP reference|https://code.claude.com/docs/en/mcp
related: mcp, mcp-server-tutorial, claude-code, prompt-injection
level: متوسط
value: فاحص لملفات إعداد MCP بلغة Python من المكتبة القياسية لا يطبع قيمك أبدًا، مع عينة معطوبة قابلة للتشغيل وجدول أعراض.
format: troubleshooting
opening: mistake
date: 2027-01-25
publish_at: 2027-01-25T07:00
verified: 2026-12-05
code_test: run
approved: 2026-12-05 owner standing rule 2026-12-04: web articles publish when QA passes; translation reviewed by a separate AI agent (owner decision 2026-12-05 relayed by coordinating session: no native review)
---

إن كان خادم MCP لا يتصل، فالخطأ يكون عادة في أحد أربعة مواضع: **ملف إعدادات خاطئ، أو JSON معطوب أو حقل خاطئ، أو أمر تشغيل يفشل، أو عميل لم تعد تشغيله**. افحصها بهذا الترتيب. في Claude Code ابدأ بـ `claude mcp list`. وفي Claude Desktop افتح الإعدادات من Settings ثم Developer ثم Edit Config، ثم اقرأ السجلات.

هذه الصفحة للإصلاح فقط. للمفهوم اقرأ [ما هو MCP](@guide:mcp). ولبناء خادم من الصفر اتبع [درس خادم MCP](@guide:mcp-server-tutorial).

## طابق العَرَض أولًا

| ما تراه | السبب المرجّح | أول إجراء |
| --- | --- | --- |
| Claude Code لا يعرض أي خادم MCP | مجلد أو نطاق أو ملف خاطئ | راجع جدول الملفات أدناه |
| `Failed to connect` | الأمر يفشل أو الرابط لا يجيب | `claude mcp get <name>` ثم شغّل الأمر بنفسك |
| `Pending approval` | خادم المشروع لم يُعتمد بعد | شغّل `claude` واعتمده |
| `has a "url" but no "type"` | مدخل بعيد دون نوع | أضف `"type": "http"` (أو `sse` أو `ws`) |
| انتهاء المهلة عند الإقلاع | أول تشغيل بطيء، مثل تنزيل حزمة | أعد المحاولة أو ارفع `MCP_TIMEOUT` |
| متصل لكن بلا أدوات | غالبًا متغير بيئة ناقص | اقرأ وثائق الخادم واملأ `env` |
| الخادم غائب في Claude Desktop | صيغة JSON أو مسار خاطئ أو لم تُغلق التطبيق تمامًا | افحص الصيغة، أغلق تمامًا، اقرأ السجلات |

صفوف Claude Code تتبع [دليل استكشاف أخطائه](https://code.claude.com/docs/en/mcp-quickstart). تتغير الحالات والرسائل بين الإصدارات، فحدّث أولًا إن بدت عندك مختلفة.

## هل تعدّل الملف الصحيح؟

| العميل والنطاق | الملف |
| --- | --- |
| Claude Desktop على macOS | `~/Library/Application Support/Claude/claude_desktop_config.json` |
| Claude Desktop على Windows | `%APPDATA%\Claude\claude_desktop_config.json` |
| Claude Desktop على Linux | `~/.config/Claude/claude_desktop_config.json` |
| Claude Code، النطاق local (الافتراضي) | `~/.claude.json` ضمن مدخل المشروع |
| Claude Code، النطاق project | `.mcp.json` في جذر المشروع |
| Claude Code، النطاق user | `~/.claude.json` في `mcpServers` بالمستوى الأعلى |

لا يتشارك Claude Desktop وClaude Code هذه الملفات. وتذكر وثائق Claude Code أيضًا مسارات **لا** يقرؤها، منها `~/.claude/mcp.json` و`~/.claude/.mcp.json`. الخادم ذو النطاق local يخص المشروع الذي أضفته فيه، لذا يبدو مختفيًا في مجلد آخر. أعد إضافته هناك أو استخدم `--scope user`.

جديد على الأداة؟ انظر [أول جلسة مع Claude Code](@guide:claude-code). ولاحظ أن [CLAUDE.md](@guide:claude-md-project-setup) يحوي تعليمات لا تعريفات خوادم.

## كيف يبدو الملف الصحيح

ملف `.mcp.json` هذا، المأخوذ من دليل البدء السريع الرسمي، فيه خادم بعيد وآخر محلي:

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

المداخل البعيدة تحتاج `type` و`url`. والمداخل المحلية (stdio) تحتاج `command`، عادة مع `args`، و`env` اختياريًا. يقرأ Claude Code المدخل الذي بلا `type` على أنه stdio، ولهذا يفشل `url` المجرد. ويعرض دليل Claude Desktop الرسمي مداخل محلية بـ `command` و`args`، فلا تفترض أن مدخلًا بعيدًا منسوخًا من Claude Code سيعمل هناك.

أخطاء معتادة ابحث عنها:

- فاصلة بعد العنصر الأخير، أو تعليقات. JSON القياسي لا يسمح بأي منهما.
- شرطة مائلة خلفية مفردة في مسارات Windows. اكتب `C:\\Users\\name\\data` داخل JSON.
- سطر الأوامر كله داخل `command`. ضع البرنامج هناك وكل وسيط في `args`.
- مسارات نسبية مثل `./data`. يحذّر [دليل تصحيح الأخطاء](https://modelcontextprotocol.io/docs/tools/debugging) من أن مجلد العمل قد يكون غير محدد، فاستخدم مسارات مطلقة.
- المفتاح نفسه مرتين. محلل Python يبقي الأخير فقط، وقد تفعل محللات أخرى الشيء نفسه بصمت.

لا تريد كتابة JSON يدويًا؟ [مولّد إعدادات MCP](/ar/apps/mcp-config-generator/) يبني الكتلة لعميلك.

## شغّل سكربت التشخيص

احفظ هذا باسم `mcp_check.py`. يستخدم المكتبة القياسية فقط، ويعمل على جهازك، ولا يفتح أي اتصال شبكي ولا يشغّل أي خادم. يبلّغ عن أسماء الحقول وأسماء الخوادم وأرقام الأسطر، لا القيم أبدًا.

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

شغّل `python3 mcp_check.py` دون وسائط أولًا. يختبر عينة معطوبة عمدًا مضمّنة في السكربت، ويجب أن ينتهي بـ `self-test passed`. وهذا ناتج ذلك التشغيل:

```text
WARN files: 'command' contains spaces: move arguments into 'args'
ERROR files: 'args' must be a list of strings
ERROR remote: has 'url' but 'type' is missing or stdio
WARN db: args[0] is not an absolute path
WARN db: env.TOKEN: variable DEMO_TOKEN is not set and has no default
self-test passed
```

خطآن وثلاثة تحذيرات من ثلاثة مداخل معطوبة. ثم افحص ملفك:

```bash
python3 mcp_check.py .mcp.json code
python3 mcp_check.py "$HOME/Library/Application Support/Claude/claude_desktop_config.json" desktop
```

رمز الخروج 1 عند وجود `ERROR`. أسطر `WARN` تلميحات قد تكون إنذارات كاذبة. النتيجة النظيفة تعني أن الشكل يبدو صحيحًا، **لا** أن الخادم يعمل. لا يقرأ السكربت المداخل الخاصة بكل مشروع المتداخلة داخل `~/.claude.json`؛ استخدم `claude mcp get <name>` لتلك.

لا تلصق إعداداتك في محادثة أو بلاغ عام طلبًا للمساعدة. قد تحوي توكنات سرية. شارك أسطر الفاحص بدلًا من ذلك.

## اختبر أمر التشغيل نفسه

انسخ `command` و`args` إلى الطرفية. يقترح [دليل الخوادم المحلية](https://modelcontextprotocol.io/docs/develop/connect-local-servers) ذلك بالضبط. البرنامج الذي يبدأ ثم ينتظر مدخلات علامة جيدة. أما الخطأ فيسمّي عادة ما ينقص، مثل Node.js. لا تشغّل إلا حزمًا تثق بها لأنها تعمل بصلاحياتك.

إن عمل في الطرفية ولم يعمل في العميل، فقارن البيئة:

- خادم stdio لا يرث إلا مجموعة محدودة من متغيرات البيئة. مرّر ما يحتاجه عبر `env`.
- قد لا يجد العميل البرنامج. شغّل `which npx` (على macOS وLinux) واستخدم المسار الكامل في `command`.
- تأكد أن الأمر الذي يعرضه `claude mcp get <name>` هو ما قصدته. عند الإضافة من سطر الأوامر يجب أن يفصل `--` بين خيارات Claude وأمر الخادم.

```bash
claude mcp add --env API_KEY=YOUR_KEY --transport stdio myserver -- npx -y your-server-package
```

`your-server-package` و`YOUR_KEY` قيم نائبة. للخادم البعيد، يبين `curl -I` مع رابطه هل يجيب: `401` أو `403` يعني أنك تحتاج إلى المصادقة، بينما قد يعني `404` أو `405` أن الخادم يعمل، لأن كثيرًا من النقاط الطرفية لا تقبل إلا POST. في PowerShell استخدم `curl.exe`.

## طبّق التغيير واقرأ السجلات

يقرأ Claude Code ملف `.mcp.json` عند بدء الجلسة، فاخرج وابدأ من جديد. وإن كنت رفضت خادم مشروع سابقًا فشغّل `claude mcp reset-project-choices`. وفي Claude Desktop أغلق التطبيق تمامًا؛ إغلاق النافذة لا يكفي.

لإقلاع أول بطيء في Claude Code، ارفع حد الإقلاع (بالملي ثانية):

```bash
MCP_TIMEOUT=60000 claude
```

يكتب Claude Desktop سجلات MCP هنا:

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

يحوي `mcp.log` أحداث الاتصال وإخفاقاته. ويحوي `mcp-server-NAME.log` مخرجات stderr لذلك الخادم، وهي ليست أخطاء فقط. قد تحوي السجلات بيانات خاصة، فاقرأها قبل مشاركتها.

## نظرة أعمق

**قناة stdout ملك البروتوكول.** لا يجوز لخادم stdio أن يسجل في stdout؛ فأمر `print()` شارد واحد قد يشوش الرسائل. سجّل في stderr.

**اختبر دون عميلك.** يتصل [MCP Inspector](https://modelcontextprotocol.io/docs/tools/inspector) بالخادم مباشرة:

```bash
npx @modelcontextprotocol/inspector node /absolute/path/to/server.js
```

عندما فحصنا كان يتطلب Node.js 22.23.4+ أو 24.22.1+ أو 26.12.1+. إن اتصل Inspector ولم يتصل عميلك، فانظر في الإعدادات والبيئة وسجلات العميل. وإن فشل الاثنان فانظر في الخادم. وتحذّر وثائقه أيضًا من أنه قد يخزّن أسرار `env`، فاقرأ تلك الملاحظة أولًا.

**المتغيرات في `.mcp.json`.** يوسّع Claude Code `${VAR}` و`${VAR:-default}` في `command` و`args` و`env` و`url` و`headers`. هذا يتيح للفريق حفظ الملف في المستودع دون حفظ التوكنات. المتغير غير المعيّن الذي بلا قيمة افتراضية يبقى نصًا حرفيًا ويُنتج تحذيرًا. انظر [مرجع MCP](https://code.claude.com/docs/en/mcp).

**الاتصال ليس مرادفًا للأمان.** نتائج الأدوات نص يقرؤه النموذج، فراجع مخاطر [حقن الأوامر](@guide:prompt-injection) والعادات في [استخدام الذكاء الاصطناعي بأمان](@guide:safety) قبل منح [الوكلاء](@guide:agents) صلاحية الكتابة.

## الأسئلة الشائعة

### لماذا يعمل الخادم في Claude Desktop ولا يعمل في Claude Code؟

لأنهما يقرآن ملفين مختلفين. أضف الخادم إلى Claude Code أيضًا. على macOS أو WSL يستطيع `claude mcp add-from-claude-desktop` استيراد المداخل.

### لماذا لا تغيّر تعديلاتي شيئًا؟

تحقق من المسار ثم أعد تشغيل العميل. في Claude Code شغّل `claude mcp list` وابحث عن تحذير تحليل؛ تُتخطى المداخل المشوهة بينما تُحمَّل البقية.

### هل يعني نجاح الفحص أن الخادم سيتصل؟

لا. السكربت يقرأ نصًا فقط. مشكلات بيانات الاعتماد والحزم والشبكة والبروتوكول تحتاج اختبار الأمر أو السجلات أو Inspector.

### أين أضع مفاتيح API؟

في `env` ضمن ملف لا يقرؤه غيرك، أو في Claude Code خلف مرجع `${VAR}`، وهو الخيار لملف `.mcp.json` المشترك. لا تحفظ مفتاحًا حقيقيًا في المستودع أبدًا، وألغِ أي مفتاح شاركته بالخطأ.
