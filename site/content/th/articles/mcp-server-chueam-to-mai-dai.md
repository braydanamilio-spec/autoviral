---
id: mcp-config-errors
title: MCP Server เชื่อมต่อไม่ได้: วิธีแก้ไฟล์ JSON
description: MCP server เชื่อมต่อไม่ได้ เช็กที่อยู่ไฟล์คอนฟิก ฟิลด์ JSON และล็อก แล้วรันตัวตรวจ Python จากไลบรารีมาตรฐานกับไฟล์คอนฟิกของคุณ
order: 206
category: agents-tools
tags: MCP|แก้ปัญหา|Claude Code
tagkeys: mcp|ai-agent
flow: อ่านสถานะ>หาไฟล์ให้ถูก>ตรวจ JSON>รันคำสั่ง>อ่านล็อก
glance: เช็กแรก=claude mcp list|กับดักคลาสสิก=มี url แต่ไม่มี type|หลังแก้ไฟล์=รีสตาร์ตไคลเอนต์
anchors: MCP server เชื่อมต่อไม่ได้|MCP failed to connect|mcp config json|claude_desktop_config.json
sources: MCP: Connect to local servers|https://modelcontextprotocol.io/docs/develop/connect-local-servers;;MCP: Debugging|https://modelcontextprotocol.io/docs/tools/debugging;;MCP Inspector|https://modelcontextprotocol.io/docs/tools/inspector;;Claude Code: MCP quickstart and troubleshooting|https://code.claude.com/docs/en/mcp-quickstart;;Claude Code: MCP reference|https://code.claude.com/docs/en/mcp
related: mcp, mcp-server-tutorial, claude-code, prompt-injection
level: ระดับกลาง
value: ตัวตรวจไฟล์คอนฟิก MCP เขียนด้วย Python ไลบรารีมาตรฐาน ไม่พิมพ์ค่าของคุณออกมา มีตัวอย่างพังที่รันได้และตารางอาการ
format: troubleshooting
opening: mistake
date: 2027-01-25
publish_at: 2027-01-25T02:00
verified: 2026-12-05
code_test: run
approved: 2026-12-05 owner standing rule 2026-12-04: web articles publish when QA passes; translation reviewed by a separate AI agent (owner decision 2026-12-05 relayed by coordinating session: no native review)
---

ถ้า MCP server ของคุณเชื่อมต่อไม่ได้ ความผิดพลาดมักอยู่ในสี่จุด คือ **ไฟล์คอนฟิกผิดไฟล์ JSON พังหรือฟิลด์ผิด คำสั่งเปิดโปรแกรมล้มเหลว หรือไคลเอนต์ที่คุณยังไม่ได้รีสตาร์ต** ให้ตรวจตามลำดับนี้ ใน Claude Code เริ่มด้วย `claude mcp list` ใน Claude Desktop เปิดคอนฟิกจาก Settings, Developer, Edit Config แล้วอ่านล็อก

หน้านี้ว่าด้วยการซ่อมเท่านั้น ถ้าอยากรู้แนวคิด อ่าน [MCP คืออะไร](@guide:mcp) ถ้าจะสร้างเซิร์ฟเวอร์ตั้งแต่ศูนย์ ทำตาม [บทเรียน MCP server](@guide:mcp-server-tutorial)

## จับคู่อาการก่อน

| สิ่งที่เห็น | สาเหตุที่น่าจะเป็น | สิ่งแรกที่ควรทำ |
| --- | --- | --- |
| Claude Code ไม่แสดง MCP server เลย | ผิดโฟลเดอร์ scope หรือไฟล์ | ดูตารางไฟล์ด้านล่าง |
| `Failed to connect` | คำสั่งล้มเหลวหรือ URL ไม่ตอบ | `claude mcp get <name>` แล้วรันคำสั่งนั้นเอง |
| `Pending approval` | เซิร์ฟเวอร์ระดับโปรเจกต์ยังไม่ได้อนุมัติ | รัน `claude` แล้วอนุมัติ |
| `has a "url" but no "type"` | รายการแบบ remote ไม่มี type | เพิ่ม `"type": "http"` (หรือ `sse`, `ws`) |
| หมดเวลาตอนเริ่มต้น | รอบแรกช้า เช่น กำลังดาวน์โหลดแพ็กเกจ | ลองใหม่ หรือเพิ่ม `MCP_TIMEOUT` |
| เชื่อมต่อแล้วแต่ไม่มีเครื่องมือ | มักขาดตัวแปรสภาพแวดล้อม | อ่านเอกสารของเซิร์ฟเวอร์ แล้วกรอก `env` |
| เซิร์ฟเวอร์หายใน Claude Desktop | ไวยากรณ์ JSON พาธผิด หรือไม่ได้ปิดแอปจนสุด | ตรวจไวยากรณ์ ปิดแอปให้สนิท แล้วอ่านล็อก |

แถวของ Claude Code อ้างตาม[คู่มือแก้ปัญหา](https://code.claude.com/docs/en/mcp-quickstart) ของมัน สถานะและข้อความเปลี่ยนตามเวอร์ชัน ถ้าของคุณหน้าตาต่างออกไปให้อัปเดตก่อน

## คุณกำลังแก้ถูกไฟล์หรือเปล่า

| ไคลเอนต์และ scope | ไฟล์ |
| --- | --- |
| Claude Desktop, macOS | `~/Library/Application Support/Claude/claude_desktop_config.json` |
| Claude Desktop, Windows | `%APPDATA%\Claude\claude_desktop_config.json` |
| Claude Desktop, Linux | `~/.config/Claude/claude_desktop_config.json` |
| Claude Code, local (ค่าเริ่มต้น) | `~/.claude.json` ใต้รายการของโปรเจกต์ |
| Claude Code, project | `.mcp.json` ที่รากของโปรเจกต์ |
| Claude Code, user | `~/.claude.json` ที่ `mcpServers` ระดับบนสุด |

Claude Desktop กับ Claude Code ไม่ได้ใช้ไฟล์เหล่านี้ร่วมกัน เอกสาร Claude Code ยังระบุพาธที่ **ไม่** อ่านด้วย เช่น `~/.claude/mcp.json` และ `~/.claude/.mcp.json` เซิร์ฟเวอร์ใน scope แบบ local ผูกกับโปรเจกต์ที่คุณเพิ่มมันไว้ จึงดูเหมือนหายเมื่ออยู่โฟลเดอร์อื่น ให้เพิ่มใหม่ที่นั่น หรือใช้ `--scope user`

เพิ่งเริ่มใช้เครื่องมือนี้ ดู [เซสชัน Claude Code ครั้งแรก](@guide:claude-code) และสังเกตว่า [CLAUDE.md](@guide:claude-md-project-setup) เก็บคำสั่งสำหรับโมเดล ไม่ใช่นิยามเซิร์ฟเวอร์

## ไฟล์ที่ถูกต้องหน้าตาแบบไหน

`.mcp.json` นี้นำมาจาก quickstart ทางการ มีเซิร์ฟเวอร์แบบ remote หนึ่งตัวและแบบ local หนึ่งตัว:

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

รายการแบบ remote ต้องมี `type` และ `url` รายการแบบ local (stdio) ต้องมี `command` ซึ่งมักมาคู่กับ `args` และมี `env` ได้ถ้าต้องการ

Claude Code อ่านรายการที่ไม่มี `type` เป็น stdio นี่คือเหตุที่ `url` เปล่า ๆ ใช้ไม่ได้ คู่มือ Claude Desktop ทางการแสดงรายการแบบ local ที่มี `command` และ `args` จึงอย่าคิดเอาเองว่ารายการแบบ remote ที่คัดลอกจาก Claude Code จะใช้ที่นั่นได้

ข้อผิดพลาดทั่วไปที่ควรมองหา:

- จุลภาคหลังรายการสุดท้าย หรือมีคอมเมนต์ JSON มาตรฐานไม่ยอมทั้งสองอย่าง
- แบ็กสแลชเดี่ยวในพาธของ Windows ใน JSON ต้องเขียน `C:\\Users\\name\\data`
- ใส่คำสั่งทั้งบรรทัดไว้ใน `command` ให้ใส่แค่ชื่อโปรแกรม ส่วนอาร์กิวเมนต์แยกไว้ใน `args`
- พาธแบบสัมพัทธ์ เช่น `./data` [คู่มือดีบัก](https://modelcontextprotocol.io/docs/tools/debugging) เตือนว่าไดเรกทอรีทำงานอาจไม่ถูกกำหนดไว้ จึงควรใช้พาธเต็ม
- คีย์ซ้ำสองครั้ง ตัวแยกวิเคราะห์ของ Python เก็บแค่ตัวสุดท้าย และตัวอื่นก็อาจทำแบบเดียวกันเงียบ ๆ

ไม่อยากพิมพ์ JSON ด้วยมือ [ตัวสร้างคอนฟิก MCP](/th/apps/mcp-config-generator/) สร้างบล็อกให้ตรงกับไคลเอนต์ของคุณ

## รันสคริปต์วินิจฉัย

บันทึกสิ่งนี้เป็น `mcp_check.py` สคริปต์ใช้เฉพาะไลบรารีมาตรฐาน รันบนเครื่องคุณ ไม่เปิดการเชื่อมต่อเครือข่าย และไม่สั่งเปิดเซิร์ฟเวอร์ใด รายงานเฉพาะชื่อฟิลด์ ชื่อเซิร์ฟเวอร์ และเลขบรรทัด ไม่แสดงค่า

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

รัน `python3 mcp_check.py` โดยไม่ใส่อาร์กิวเมนต์ก่อน มันจะทดสอบตัวอย่างที่จงใจทำให้พังซึ่งฝังอยู่ในสคริปต์ และต้องจบด้วย `self-test passed` นี่คือผลลัพธ์ของการรันนั้น:

```text
WARN files: 'command' contains spaces: move arguments into 'args'
ERROR files: 'args' must be a list of strings
ERROR remote: has 'url' but 'type' is missing or stdio
WARN db: args[0] is not an absolute path
WARN db: env.TOKEN: variable DEMO_TOKEN is not set and has no default
self-test passed
```

สองข้อผิดพลาดและสามคำเตือน จากสามรายการที่พัง แล้วค่อยตรวจไฟล์ของคุณเอง:

```bash
python3 mcp_check.py .mcp.json code
python3 mcp_check.py "$HOME/Library/Application Support/Claude/claude_desktop_config.json" desktop
```

รหัสออกจากโปรแกรมเป็น 1 เมื่อมี `ERROR` บรรทัด `WARN` เป็นคำใบ้ที่อาจเป็นสัญญาณหลอกได้ ผลที่สะอาดแปลว่ารูปร่างดูถูกต้อง **ไม่ได้** แปลว่าเซิร์ฟเวอร์ใช้งานได้ สคริปต์ไม่อ่านรายการรายโปรเจกต์ที่ซ้อนอยู่ใน `~/.claude.json` ส่วนนั้นให้ใช้ `claude mcp get <name>`

อย่าวางคอนฟิกลงในแชตหรือ issue สาธารณะเพื่อขอความช่วยเหลือ เพราะอาจมี token อยู่ ให้แชร์บรรทัดผลของตัวตรวจแทน

## ทดสอบคำสั่งเปิดเซิร์ฟเวอร์โดยตรง

คัดลอก `command` และ `args` ไปรันในเทอร์มินัล [คู่มือเซิร์ฟเวอร์แบบ local](https://modelcontextprotocol.io/docs/develop/connect-local-servers) แนะนำวิธีนี้ตรง ๆ โปรแกรมที่เริ่มทำงานแล้วรออินพุตถือเป็นสัญญาณดี ข้อความผิดพลาดมักบอกว่าขาดอะไร เช่น Node.js ให้รันเฉพาะแพ็กเกจที่ไว้ใจ เพราะมันทำงานด้วยสิทธิ์ของคุณ

ถ้ารันในเทอร์มินัลได้แต่ในไคลเอนต์ไม่ได้ ให้เปรียบเทียบสภาพแวดล้อม:

- เซิร์ฟเวอร์ stdio สืบทอดตัวแปรสภาพแวดล้อมเพียงบางส่วน ส่งสิ่งที่ต้องใช้ผ่าน `env`
- ไคลเอนต์อาจหาโปรแกรมไม่เจอ รัน `which npx` (macOS, Linux) แล้วใช้พาธเต็มใน `command`
- ตรวจว่าคำสั่งที่ `claude mcp get <name>` แสดงตรงกับที่คุณตั้งใจ เมื่อเพิ่มจาก CLI ต้องมี `--` คั่นระหว่างตัวเลือกของ Claude กับคำสั่งของเซิร์ฟเวอร์

```bash
claude mcp add --env API_KEY=YOUR_KEY --transport stdio myserver -- npx -y your-server-package
```

`your-server-package` และ `YOUR_KEY` เป็นค่าตัวอย่าง สำหรับเซิร์ฟเวอร์แบบ remote ใช้ `curl -I` กับ URL เพื่อดูว่าตอบหรือไม่ รหัส `401` หรือ `403` แปลว่าต้องยืนยันตัวตน ส่วน `404` หรือ `405` อาจยังหมายความว่าเซิร์ฟเวอร์ทำงานอยู่ เพราะหลาย endpoint รับเฉพาะ POST ใน PowerShell ให้ใช้ `curl.exe`

## ใช้การเปลี่ยนแปลงและอ่านล็อก

Claude Code อ่าน `.mcp.json` ตอนเริ่มเซสชัน จึงต้องออกแล้วเริ่มใหม่ ถ้าเคยปฏิเสธเซิร์ฟเวอร์ของโปรเจกต์ ให้รัน `claude mcp reset-project-choices` ใน Claude Desktop ต้องปิดแอปให้สนิท ปิดแค่หน้าต่างไม่พอ

ถ้ารอบแรกใน Claude Code เริ่มช้า ให้เพิ่มเวลาจำกัดตอนเริ่ม (หน่วยมิลลิวินาที):

```bash
MCP_TIMEOUT=60000 claude
```

Claude Desktop เขียนล็อก MCP ไว้ที่นี่:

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

`mcp.log` เก็บเหตุการณ์และความล้มเหลวของการเชื่อมต่อ `mcp-server-NAME.log` เก็บ stderr ของเซิร์ฟเวอร์นั้น ซึ่งไม่ได้มีแต่ข้อผิดพลาด ล็อกอาจมีข้อมูลส่วนตัว จึงควรอ่านก่อนแชร์

## เจาะลึก

**stdout เป็นของโปรโตคอล** เซิร์ฟเวอร์ stdio ห้ามเขียนล็อกลง stdout แค่ `print()` หลุดมาตัวเดียวก็รบกวนข้อความได้ ให้เขียนล็อกลง stderr

**ทดสอบโดยไม่ใช้ไคลเอนต์ของคุณ** [MCP Inspector](https://modelcontextprotocol.io/docs/tools/inspector) เชื่อมต่อกับเซิร์ฟเวอร์โดยตรง:

```bash
npx @modelcontextprotocol/inspector node /absolute/path/to/server.js
```

ตอนที่เราตรวจ มันต้องใช้ Node.js 22.23.4+, 24.22.1+ หรือ 26.12.1+ ถ้า Inspector เชื่อมได้แต่ไคลเอนต์ของคุณไม่ได้ ให้ดูคอนฟิก สภาพแวดล้อม และล็อกของไคลเอนต์ ถ้าล้มเหลวทั้งคู่ ให้ดูที่เซิร์ฟเวอร์ เอกสารยังเตือนว่ามันอาจเก็บความลับจาก `env` ไว้ จึงควรอ่านหมายเหตุนั้นก่อน

**ตัวแปรใน `.mcp.json`** Claude Code แทนค่า `${VAR}` และ `${VAR:-default}` ใน `command`, `args`, `env`, `url` และ `headers` ทำให้ทีมคอมมิตไฟล์ได้โดยไม่ต้องคอมมิต token ตัวแปรที่ไม่ได้ตั้งค่าและไม่มีค่าเริ่มต้นจะคงเป็นข้อความตามตัวอักษรและมีคำเตือน ดู [เอกสารอ้างอิง MCP](https://code.claude.com/docs/en/mcp)

**เชื่อมต่อได้ไม่ได้แปลว่าปลอดภัย** ผลจากเครื่องมือเป็นข้อความที่โมเดลอ่าน จึงควรทบทวนความเสี่ยงจาก [prompt injection](@guide:prompt-injection) และนิสัยใน [การใช้ AI อย่างปลอดภัย](@guide:safety) ก่อนให้สิทธิ์เขียนแก่ [AI เอเจนต์](@guide:agents)

## คำถามที่พบบ่อย

### ทำไมเซิร์ฟเวอร์ใช้ได้ใน Claude Desktop แต่ใช้ใน Claude Code ไม่ได้

ทั้งสองอ่านคนละไฟล์ ต้องเพิ่มเซิร์ฟเวอร์ใน Claude Code ด้วย บน macOS หรือ WSL คำสั่ง `claude mcp add-from-claude-desktop` นำเข้ารายการได้

### ทำไมแก้ไฟล์แล้วไม่มีอะไรเปลี่ยน

ตรวจพาธ แล้วรีสตาร์ตไคลเอนต์ ใน Claude Code รัน `claude mcp list` และมองหาคำเตือนเรื่องการแยกวิเคราะห์ รายการที่ผิดรูปจะถูกข้าม ส่วนรายการอื่นยังโหลดได้

### ตรวจผ่านแล้ว แปลว่าเซิร์ฟเวอร์จะเชื่อมได้ใช่ไหม

ไม่ใช่ สคริปต์อ่านแค่ข้อความ ปัญหาเรื่องข้อมูลรับรอง แพ็กเกจ เครือข่าย และโปรโตคอลต้องใช้การทดสอบคำสั่ง ล็อก หรือ Inspector

### ควรเก็บ API key ไว้ที่ไหน

ใส่ใน `env` ของไฟล์ที่มีแค่คุณอ่านได้ หรือใน Claude Code ใช้การอ้างอิง `${VAR}` ซึ่งเป็นตัวเลือกสำหรับ `.mcp.json` ที่แชร์กัน ห้ามคอมมิตคีย์จริง และเพิกถอนคีย์ที่เผลอแชร์ออกไป
