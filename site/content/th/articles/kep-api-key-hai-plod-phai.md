---
id: api-key-safety
title: เก็บ API key ให้ปลอดภัย และรับมือเมื่อรั่วไหล
description: เก็บ API key ให้ปลอดภัยด้วยตัวแปรสภาพแวดล้อม ไฟล์ .env การตรวจ Git การเปลี่ยนคีย์ และการรับมือเมื่อรั่ว พร้อมตัวสแกน Python ที่รันได้วันนี้
order: 211
category: workflows
tags: API key|ความปลอดภัย AI
tagkeys: api-keys|ai-security
flow: ไม่ใส่คีย์ในโค้ด>ให้ Git ข้าม .env>สแกนไฟล์และประวัติ>จำกัดสิทธิ์คีย์>เปลี่ยนหรือเพิกถอน
glance: คีย์รั่ว=เพิกถอนก่อน|.gitignore=มีผลกับไฟล์ที่ยังไม่ถูกติดตามเท่านั้น|การแชร์=แชร์ชื่อ ห้ามแชร์ค่า
anchors: เก็บ API key ให้ปลอดภัย|API key รั่วไหล|ไฟล์ env กับ git|เปลี่ยน API key
sources: OWASP Secrets Management Cheat Sheet|https://cheatsheetseries.owasp.org/cheatsheets/Secrets_Management_Cheat_Sheet.html;;GitHub: removing sensitive data|https://docs.github.com/en/authentication/keeping-your-account-and-data-secure/removing-sensitive-data-from-a-repository;;GitHub: about secret scanning|https://docs.github.com/en/code-security/secret-scanning/introduction/about-secret-scanning;;GitHub: about push protection|https://docs.github.com/en/code-security/secret-scanning/introduction/about-push-protection;;Git: gitignore|https://git-scm.com/docs/gitignore;;Git: git log|https://git-scm.com/docs/git-log;;Python: os.environ|https://docs.python.org/3/library/os.html;;OpenAI Help: API key safety|https://help.openai.com/en/articles/5112595-best-practices-for-api-key-safety;;Claude Code: permissions|https://code.claude.com/docs/en/permissions
related: safety, claude-code, get-api-key, ai-on-phone, mcp-config-errors, claude-md-project-setup
level: ผู้เริ่มต้น
value: ตัวสแกนที่ใช้แค่ไลบรารีมาตรฐานและไม่พิมพ์ค่าที่ตรวจพบ ลำดับคำสั่ง Git ที่ทดสอบแล้วสำหรับ .env ที่ถูกติดตาม และขั้นตอนรับมือเมื่อคีย์รั่ว
format: incident-runbook
opening: situation
date: 2027-02-01
publish_at: 2027-02-01T02:00
verified: 2026-12-05
code_test: run
approved: 2026-12-05 owner standing rule 2026-12-04: web articles publish when QA passes; translation reviewed by a separate AI agent (owner decision 2026-12-05 relayed by coordinating session: no native review)
---

คุณกำลังจะ push โปรเจกต์ แล้วสังเกตเห็น API key อยู่ในโค้ด การเก็บ API key ให้ปลอดภัยคือ **อย่าใส่ไว้ในซอร์สโค้ด ให้อ่านจากสภาพแวดล้อมหรือตัวจัดการความลับ (secrets manager) อย่า commit ไฟล์ที่เก็บคีย์ และให้อำนาจแต่ละคีย์น้อยที่สุดเท่าที่ทำได้** ถ้าคีย์ไปถึง commit แชต หรือภาพหน้าจอแล้ว ให้เพิกถอนก่อน การเก็บกวาดมาทีหลัง

API key ทำงานเหมือนรหัสผ่านของโปรแกรม ใครถือคีย์ไว้ก็ทำการแทนคุณได้ภายในสิทธิ์ของคีย์นั้น ซึ่งอาจหมายถึงค่าใช้จ่ายในบัญชีของคุณ หรือการเข้าถึงข้อมูลของคุณ

## เลือกว่าจะเก็บคีย์ไว้ที่ไหน

| ที่เก็บ | เหมาะกับ | จุดอ่อนหลัก |
| --- | --- | --- |
| พิมพ์ลงในซอร์สโค้ด | ไม่เหมาะกับอะไรเลย | ติดไปกับทุกสำเนาและทุก commit |
| ตัวแปรสภาพแวดล้อม | สคริปต์ในเครื่อง บริการง่าย ๆ | โปรเซสและโปรเซสลูกมองเห็นได้ |
| ไฟล์ `.env` ที่ Git ข้าม | เครื่องของนักพัฒนาคนเดียว | เป็นไฟล์ข้อความธรรมดาบนดิสก์ |
| ตัวจัดการความลับ | ทีมและระบบใช้งานจริง | ตั้งค่ามากกว่า และมีกฎการเข้าถึงของตัวเอง |

ตัวแปรสภาพแวดล้อมดีกว่าการเขียนคีย์ตายตัวในโค้ด แต่ไม่ใช่ตู้นิรภัย [เอกสารสรุปของ OWASP](https://cheatsheetseries.owasp.org/cheatsheets/Secrets_Management_Cheat_Sheet.html) เตือนว่าค่าเหล่านี้อาจถูกเปิดเผยผ่านรายการโปรเซส โปรเซสลูก ล็อก และ crash dump สำหรับระบบใช้งานจริง ควรใช้ตัวจัดการความลับโดยเฉพาะ

## ใช้ตัวแปรสภาพแวดล้อม

ใน bash หรือ zsh คำสั่งนี้อ่านคีย์โดยไม่แสดงบนจอ และไม่เก็บค่าไว้ในประวัติคำสั่ง

```bash
read -rs DEMO_API_KEY
export DEMO_API_KEY
```

วางคีย์หลังบรรทัดแรกแล้วกด Enter ตัวแปรจะอยู่ตลอดเซสชันของ shell นั้น ใน PowerShell คำสั่ง `$env:DEMO_API_KEY = "YOUR_KEY_HERE"` ทำหน้าที่เดียวกัน แต่ประวัติของคุณอาจเก็บบรรทัดนั้นไว้

ใน Python ให้อ่านค่าและหยุดทำงานตั้งแต่ต้นถ้าไม่มีค่า

```text
import os
key = os.environ.get("DEMO_API_KEY")
if not key:
    raise SystemExit("Set DEMO_API_KEY first")
```

Python จะเก็บภาพของ `os.environ` ตอนที่ตัวแปลภาษาเริ่มทำงาน ตามที่ [เอกสารของโมดูล os](https://docs.python.org/3/library/os.html) อธิบายไว้ ตัวแปรที่คุณตั้งภายหลังในหน้าต่างอื่นจะไม่ปรากฏในโปรแกรมที่กำลังรันอยู่แล้ว

อย่าพิมพ์คีย์ออกมาเพื่อตรวจดู ให้พิมพ์แค่ว่ามีค่าอยู่หรือไม่

## ใช้ไฟล์ .env โดยไม่ commit

ไฟล์ `.env` คือรายการบรรทัดแบบ `NAME=value` ไลบรารีมาตรฐานของ Python ไม่ได้โหลดไฟล์นี้ให้คุณ ใน shell แบบ POSIX คุณโหลดไฟล์ง่าย ๆ ได้แบบนี้

```bash
set -a
. ./.env
set +a
```

shell จะรันไฟล์นั้นเหมือนเป็นโค้ด ดังนั้นให้โหลดเฉพาะไฟล์ที่คุณเขียนเองหรือตรวจครบแล้ว ใส่เครื่องหมายคำพูดครอบค่าที่มีช่องว่างหรือสัญลักษณ์ของ shell

จากนั้นป้องกันไฟล์ก่อน commit ครั้งแรก

```text
# .gitignore
.env
.env.*
!.env.example
```

ให้ commit เฉพาะ `.env.example` ที่มีแต่ชื่อและค่าปลอม เช่น `DEMO_API_KEY=YOUR_KEY_HERE` เพื่อนร่วมทีมจะรู้ว่าต้องใช้ตัวแปรอะไร โดยไม่มีความลับติดไปด้วย

### กับดัก: ไฟล์ที่ Git ติดตามอยู่แล้ว

[เอกสาร gitignore](https://git-scm.com/docs/gitignore) ระบุว่าไฟล์ที่ถูกติดตามอยู่แล้วจะไม่ได้รับผล การเพิ่ม `.env` ลงใน `.gitignore` ภายหลังไม่เปลี่ยนอะไรเลย ตรวจและแก้แบบนี้

```bash
git check-ignore -v .env
git rm --cached .env
git check-ignore -v .env
git log --all --oneline -- .env
```

เรารันคำสั่งเหล่านี้ใน repository ทดลองที่มีคีย์ปลอม การตรวจครั้งแรกไม่พิมพ์อะไรเลย เพราะไฟล์ถูกติดตามอยู่ หลัง `git rm --cached` การตรวจครั้งที่สองพิมพ์กฎที่ตรงกันออกมา ส่วนล็อกยังแสดง commit เก่าอยู่

**การเอาไฟล์ออกจากการติดตามไม่ได้ลบมันออกจากประวัติ** ให้ commit การลบนั้น และถือว่าคีย์ทุกตัวในประวัติดังกล่าวรั่วแล้ว หาก repository เคยถูกแชร์ เตือนเพื่อนร่วมทีมก่อน เพราะเมื่อพวกเขา pull commit นั้น Git อาจลบ `.env` สำเนาของพวกเขาเอง จึงควรสำรองไว้

## สแกนไฟล์ก่อน push

สคริปต์นี้ใช้แค่ไลบรารีมาตรฐาน มันมองหารูปแบบคีย์ที่พบบ่อย แล้วรายงานไฟล์ บรรทัด และชนิด มันไม่พิมพ์ข้อความที่ตรงกันออกมาเลย ให้บันทึกไว้นอกโปรเจกต์ของคุณในชื่อ `keyscan.py`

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

รันโดยไม่ใส่อาร์กิวเมนต์ เพื่อให้ทดสอบกับไฟล์ชั่วคราวที่มีคีย์ปลอมอย่างชัดเจน

```bash
python3 keyscan.py
```

นี่คือผลลัพธ์จากการรันของเรา

```text
app.py:2: prefixed key
self-test passed
```

จากนั้นชี้ไปที่โปรเจกต์

```bash
python3 keyscan.py path/to/project
```

รหัสจบการทำงาน 1 หมายความว่ามีบรรทัดที่ต้องตรวจดู ให้คาดว่าจะมีทั้งการเตือนผิดและการตรวจไม่พบ สคริปต์รู้จักรูปแบบเพียงไม่กี่แบบ ข้ามไฟล์ขนาดใหญ่ และตั้งใจข้ามไฟล์ `.env` จริง มันอ่านโฟลเดอร์ทำงาน ไม่ได้อ่านประวัติ Git ถ้าคุณบันทึกสคริปต์ไว้ในโฟลเดอร์ที่สแกน มันจะแจ้งเตือนคีย์ทดสอบปลอมของตัวเอง

ถ้าจะค้นสตริงใดสตริงหนึ่งในประวัติ Git มีตัวเลือก `-S` ซึ่งหา commit ที่ทำให้จำนวนครั้งที่สตริงนั้นปรากฏเปลี่ยนไป

```bash
git log --all --oneline -S"sk-FAKE"
```

ให้ค้นด้วยคำนำหน้าสั้น ๆ ที่ไม่ใช่ความลับ การพิมพ์คีย์จริงทั้งตัวลงในคำสั่งจะทำให้มันถูกเก็บในประวัติ shell ของคุณ

## ถ้าคีย์รั่ว ให้ทำตามลำดับนี้

- **เพิกถอนหรือเปลี่ยนคีย์** ในแดชบอร์ดของผู้ให้บริการ [คู่มือของ GitHub](https://docs.github.com/en/authentication/keeping-your-account-and-data-secure/removing-sensitive-data-from-a-repository) จัดให้ขั้นนี้มาก่อนการเก็บกวาดประวัติใด ๆ
- **สร้างคีย์ใหม่** ให้มีเฉพาะสิทธิ์ที่จำเป็น แล้วอัปเดตทุกจุดที่ใช้คีย์
- **ตรวจการใช้งานและล็อก** หาคำขอที่คุณไม่ได้ส่ง ถ้าพบให้ติดต่อผู้ให้บริการ
- **ลบความลับ** ออกจากไฟล์ปัจจุบัน ล็อก ตั๋วงาน และข้อความแชต
- **ตัดสินใจเรื่องประวัติ** การเขียนประวัติใหม่ก่อความยุ่งยาก และเป็นทางเลือกเมื่อคีย์เก่าใช้ไม่ได้แล้ว
- **เพิ่มตัวกั้น** เพื่อไม่ให้รั่วทางเดิมได้อีก

สำหรับการเขียนประวัติใหม่ GitHub มีเอกสารเรื่องเครื่องมือแยกชื่อ `git-filter-repo` อ่านให้จบทั้งหน้าก่อนรัน แฮชของ commit จะเปลี่ยน และ clone เก่าอาจ push ข้อมูลกลับมาได้ สำเนาอาจยังเหลืออยู่ใน fork, clone และหน้าที่ถูกแคชไว้ การลบไฟล์หรือ commit จึงไม่เคยใช้แทนการเพิกถอนคีย์ได้

## วางแผนเปลี่ยนคีย์ก่อนถึงเวลาจำเป็น

การหมุนเวียนคีย์ (rotation) คือการเปลี่ยนคีย์โดยตั้งใจ กิจวัตรที่ไม่ตื่นตระหนกมีหน้าตาแบบนี้ สร้างคีย์ใหม่ นำไปใช้ ยืนยันว่าคำขอสำเร็จ แล้วจึงเพิกถอนคีย์เก่า ถ้าสงสัยว่ารั่ว ให้ข้ามช่วงใช้ซ้อนกันและเพิกถอนทันที แม้จะมีบางอย่างพัง

จดข้อมูลของคีย์แต่ละตัวไว้ ได้แก่ ชื่อ บริการที่ใช้ เจ้าของ และที่เก็บ ห้ามจดค่าของคีย์ จากนั้นเลือกวันทบทวนให้เหมาะกับความเสี่ยง OWASP แนะนำให้ความถี่ในการเปลี่ยนคีย์สอดคล้องกับระดับสิทธิ์และการเปิดรับความเสี่ยงของคีย์

## เจาะลึก

**จำกัดวงความเสียหาย** ใช้คีย์แยกต่อโปรเจกต์และต่อคน ตั้งเพดานค่าใช้จ่ายถ้าผู้ให้บริการมีให้ และตรวจว่าเพดานนั้นบล็อกคำขอหรือแค่ส่งการแจ้งเตือน [คำแนะนำของ OpenAI](https://help.openai.com/en/articles/5112595-best-practices-for-api-key-safety) ยังครอบคลุมวันหมดอายุและรายการ IP ที่อนุญาต

**อย่าให้คีย์อยู่ฝั่งผู้ใช้** อะไรก็ตามที่ส่งไปยังเบราว์เซอร์หรือแอปมือถือสามารถดึงออกมาได้ ให้วางเซิร์ฟเวอร์ของคุณเองคั่นระหว่างแอปกับผู้ให้บริการ

**ให้แพลตฟอร์มช่วยเฝ้าด้วย** GitHub ระบุว่า [secret scanning](https://docs.github.com/en/code-security/secret-scanning/introduction/about-secret-scanning) ครอบคลุมประวัติทั้งหมดของ repository สาธารณะโดยไม่มีค่าใช้จ่าย [Push protection](https://docs.github.com/en/code-security/secret-scanning/introduction/about-push-protection) บล็อกการ push ที่มีความลับชนิดที่รองรับได้ แต่มันไม่รู้จักความลับทุกแบบ และการบล็อกก็ข้ามได้

**ระวังเครื่องมือ AI** ผู้ช่วยเขียนโค้ดอาจอ่านไฟล์ในโปรเจกต์ของคุณ ใน [Claude Code](@guide:claude-code) กฎ deny สามารถบล็อกการอ่าน `.env` ได้ ดูเพิ่มที่ [การตั้งค่า CLAUDE.md ในโปรเจกต์](@guide:claude-md-project-setup) และ [เอกสารสรุป Claude Code](@res:claude-code)

กฎนี้จำกัดการอ่านของเครื่องมือนั้น ไม่ได้จำกัดทุกโปรแกรมที่คุณอนุญาตให้รัน สำหรับเซิร์ฟเวอร์เครื่องมือ หน้าของเราเรื่อง [ข้อผิดพลาดในการตั้งค่า MCP](@guide:mcp-config-errors) แสดงวิธีแชร์ไฟล์ตั้งค่าโดยไม่แชร์ค่าลับ เนื้อหาที่เอเจนต์อ่านอาจมีคำสั่งประสงค์ร้ายแฝงมา จึงควรอ่านเรื่อง [prompt injection](@guide:prompt-injection) ด้วย

## เมื่อคำแนะนำนี้ไม่เหมาะ

หน้านี้เหมาะกับบุคคลและทีมเล็ก องค์กรขนาดใหญ่หรืออยู่ภายใต้การกำกับดูแลมักมีกฎบังคับเรื่องการเก็บความลับ การเปลี่ยนคีย์ และการรายงานเหตุการณ์ ให้ทำตามกฎเหล่านั้น และแจ้งทีมความปลอดภัยของคุณโดยเร็วเมื่อมีการรั่ว

ตัวสแกนของเราเป็นเครื่องมือเพื่อการเรียนรู้ ไม่ใช่สิ่งทดแทนตัวสแกนที่มีการดูแลต่อเนื่อง สำหรับนิสัยการใช้งานในภาพกว้าง ดู [การใช้ AI อย่างปลอดภัย](@guide:safety) และ [เช็กลิสต์การใช้ AI อย่างปลอดภัย](@res:safety)

## คำถามที่พบบ่อย

### repository ส่วนตัวเป็นที่ปลอดภัยสำหรับเก็บคีย์ไหม

ไม่ ผู้ร่วมงาน การเชื่อมต่อกับบริการอื่น และ clone ในเครื่องต่างได้สำเนาไปทั้งหมด และ repository อาจกลายเป็นสาธารณะในภายหลังได้

### ฉันลบ commit ทันทีแล้ว ยังต้องเปลี่ยนคีย์ไหม

ต้อง คุณไม่มีทางรู้ว่าระหว่างนั้นมีใครคัดลอกไปแล้วหรือไม่ การเพิกถอนคือขั้นที่ทำให้สำเนานั้นไร้ประโยชน์

### เข้ารหัสไฟล์ .env อย่างเดียวพอไหม

ช่วยได้กรณีดิสก์หายหรือโฟลเดอร์ถูกแชร์ แต่โปรแกรมยังต้องใช้ค่าจริง และกุญแจถอดรหัสก็ต้องมีที่เก็บที่ปลอดภัยด้วย

### ส่งคีย์ให้เพื่อนร่วมงานทางแชตได้ไหม

ควรเลี่ยง ให้แต่ละคนมีคีย์ของตัวเอง หรือแชร์ผ่านตัวจัดการความลับที่บันทึกการเข้าถึง

### ล็อกควรแสดงอะไร

ชื่อตัวแปรและว่ามีค่าอยู่หรือไม่ ห้ามแสดงค่า และระวังการบันทึก header ของคำขอแบบเต็ม
