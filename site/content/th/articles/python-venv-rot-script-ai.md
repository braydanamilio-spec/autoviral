---
id: python-venv
title: Python Virtual Environment สำหรับรันสคริปต์ AI
description: ใช้ Python virtual environment รันสคริปต์ AI โดยไม่แตะ Python ของระบบ พร้อมผังตัดสินใจ คำสั่งที่ใช้จริง และสคริปต์ตรวจสอบแบบออฟไลน์
order: 230
category: workflows
tags: เขียนโค้ด|มือใหม่|Python
tagkeys: coding|beginners
flow: ตัดสินใจ>สร้าง venv>เปิดใช้งาน>ติดตั้ง>บันทึกรายการ
glance: สร้าง=python3 -m venv .venv|ตรวจ=sys.prefix != sys.base_prefix|ถ้าพัง=ลบแล้วสร้างใหม่
anchors: Python virtual environment คือ|python venv|externally managed environment|pip install สคริปต์ AI
sources: Python: venv, creation of virtual environments|https://docs.python.org/3/library/venv.html;;Python Packaging User Guide: pip and virtual environments|https://packaging.python.org/en/latest/guides/installing-using-pip-and-virtual-environments/;;PyPA: Externally managed environments|https://packaging.python.org/en/latest/specifications/externally-managed-environments/;;pip: pip freeze|https://pip.pypa.io/en/stable/cli/pip_freeze/;;pipx documentation|https://pipx.pypa.io/stable/
related: api-key-safety, git-for-ai-coding, review-ai-code, rate-limit-429
level: ผู้เริ่มต้น
value: ผังตัดสินใจว่าจะใช้ venv pipx หรือไม่ต้องใช้อะไรเลย พร้อมสคริปต์ออฟไลน์ที่พิสูจน์ว่าตัวแปลภาษาตัวไหนถูกแยกออกมา
format: decision-tree
opening: mistake
date: 2027-02-25
publish_at: 2027-02-25T02:00
verified: 2026-12-05
code_test: run
approved: 2026-12-05 owner standing rule 2026-12-04: web articles publish when QA passes; translation reviewed by a separate AI agent (owner decision 2026-12-05 relayed by coordinating session: no native review)
---

ความผิดพลาดที่พบบ่อยคือสั่ง `pip install` สำหรับสคริปต์ AI ลงไปใน Python ที่คอมพิวเตอร์ใช้อยู่แล้วโดยตรง วิธีแก้คือ **ให้แต่ละโปรเจกต์มี virtual environment ของตัวเอง** ในโฟลเดอร์โปรเจกต์ สร้างด้วย `python3 -m venv .venv` เปิดใช้ด้วย `source .venv/bin/activate` (Windows: `.venv\Scripts\activate`) แล้วติดตั้งด้วย `python -m pip install` ถ้ามีอะไรพัง ให้ลบ `.venv` แล้วสร้างใหม่

virtual environment คือโฟลเดอร์ที่มีที่เก็บแพ็กเกจที่ติดตั้งเป็นของตัวเอง [เอกสาร venv ของ Python](https://docs.python.org/3/library/venv.html) ระบุว่าโดยค่าเริ่มต้นมันแยกจากแพ็กเกจของการติดตั้ง Python ตัวหลัก โปรเจกต์หนึ่งจึงมีไลบรารีเวอร์ชันที่ต้องการได้โดยไม่เปลี่ยนสิ่งที่โปรเจกต์อื่นเห็น

มันไม่ใช่ sandbox ด้านความปลอดภัย สคริปต์ที่อยู่ข้างในยังอ่านไฟล์ของคุณและใช้เครือข่ายด้วยสิทธิ์ของคุณได้ [ตรวจโค้ดที่ AI เขียน](@guide:review-ai-code) ก่อนรัน

## ตัดสินใจว่าคุณต้องใช้อะไร

ไล่ตอบคำถามจากบนลงล่าง และหยุดที่ "ใช่" ข้อแรก

```text
1. คุณกำลังติดตั้งแอปแบบบรรทัดคำสั่งที่อยากใช้ได้ทุกที่ (ไม่ใช่ไลบรารี) ใช่ไหม
   ใช่ -> พิจารณา pipx
2. pip ปฏิเสธพร้อมข้อความ "externally managed" ใช่ไหม
   ใช่ -> สร้าง venv อย่าฝืนติดตั้ง
3. เป็นการทดลองแบบใช้แล้วทิ้งใช่ไหม
   ใช่ -> สร้าง venv ในโฟลเดอร์ชั่วคราว เสร็จแล้วลบ
4. สคริปต์จะ import อะไรนอกไลบรารีมาตรฐานไหม
   ใช่ -> หนึ่ง venv ต่อหนึ่งโปรเจกต์
5. ใช้แต่ไลบรารีมาตรฐานใช่ไหม
   ใช่ -> venv เป็นทางเลือก
```

| สถานการณ์ของคุณ | ทางเลือก | เหตุผล |
| --- | --- | --- |
| สคริปต์ที่เรียกบริการ AI ผ่านไลบรารี | venv ในโปรเจกต์ | เวอร์ชันอยู่คู่กับโปรเจกต์ |
| สองโปรเจกต์ต้องการไลบรารีตัวเดียวกันคนละเวอร์ชัน | สอง venv | environment หนึ่งเก็บได้หนึ่งเวอร์ชัน |
| เครื่องมือสำเร็จรูป เช่น ตัวจัดรูปแบบโค้ด | pipx | มันสร้าง environment แยกให้แต่ละแอป |
| สคริปต์สั้น ๆ ที่ใช้ไลบรารีมาตรฐาน | ไม่ต้องใช้ หรือ venv ก็ได้ | ไม่มีอะไรต้องติดตั้ง |

[pipx](https://pipx.pypa.io/stable/) มีไว้สำหรับแอปพลิเคชันที่คุณเรียกใช้เป็นคำสั่ง ไม่ใช่ของแทน environment ของโปรเจกต์ที่โค้ดของคุณเอง import ไลบรารี

## สร้างและเปิดใช้ environment

macOS และ Linux:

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

ใน Command Prompt แบบเก่า ให้รัน `.venv\Scripts\activate.bat` ถ้าใช้ shell แบบ fish ให้ใช้ `source .venv/bin/activate.fish` ส่วน `requests` เป็นแค่แพ็กเกจตัวอย่าง และการติดตั้งต้องใช้เครือข่าย

ถ้า PowerShell ปฏิเสธไม่ยอมรันสคริปต์เปิดใช้งาน เอกสาร Python ระบุว่าคุณอาจต้องอนุญาตให้ผู้ใช้ของคุณก่อน

```powershell
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser
```

คำสั่งนี้เปลี่ยนการตั้งค่าความปลอดภัยของ Windows สำหรับบัญชีของคุณ ถ้าเป็นคอมพิวเตอร์ที่ทำงาน ให้ถามผู้ดูแลเครื่องก่อน หรือข้ามการเปิดใช้งานตามที่อธิบายด้านล่าง

เมื่อทำเสร็จ พิมพ์ `deactivate` ครั้งต่อไปคุณแค่เปิดใช้งานอีกครั้ง ไม่ต้องสร้างหรือติดตั้งใหม่

การเขียน `python -m pip` แทน `pip` เฉย ๆ เป็นนิสัยที่ดี เพราะมันติดตั้งเข้าตัวแปลภาษาตัวเดียวกับที่ `python` ชี้อยู่ คุณจึงตรวจแค่จุดเดียว

## ข้ามการเปิดใช้งานเมื่อมันเกะกะ

การเปิดใช้งาน (activate) เป็นแค่ความสะดวกสำหรับเทอร์มินัลของคุณ เอกสารระบุว่าคุณเรียกตัวแปลภาษาของ environment ด้วยพาธเต็มแทนได้

```bash
.venv/bin/python my_script.py
```

บน Windows พาธคือ `.venv\Scripts\python.exe` วิธีนี้สะดวกกับงานตั้งเวลาและ task ในโปรแกรมแก้ไขโค้ด ซึ่งไม่มีใครพิมพ์ `activate` ในโปรแกรมแก้ไขโค้ด ให้เลือกตัวแปลภาษาที่อยู่ใน `.venv` เพื่อให้ปุ่ม Run ใช้ตัวเดียวกับเทอร์มินัล

## ตรวจว่าคุณใช้ Python ตัวไหนอยู่จริง

ความงงเรื่อง "module not found" ส่วนใหญ่เกิดจากตัวแปลภาษาตัวหนึ่งเป็นคนติดตั้ง แต่อีกตัวเป็นคนรัน วิธีทดสอบที่มีเอกสารระบุคือ ภายใน virtual environment ค่า `sys.prefix` จะต่างจาก `sys.base_prefix`

โปรแกรมด้านล่างใช้เฉพาะไลบรารีมาตรฐานและทำงานออฟไลน์ได้ มันรายงานว่าตัวแปลภาษาปัจจุบันอยู่ใน venv หรือไม่ สร้าง venv ชั่วคราวแบบไม่มี pip ถามคำถามเดียวกันกับตัวแปลภาษาของมัน แล้วลบทิ้ง บันทึกเป็น `venv_check.py`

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

รัน `python3 venv_check.py` ถ้าเริ่มจากตัวแปลภาษาปกติที่ไม่ได้เปิดใช้ environment ผลลัพธ์คือ

```text
current interpreter in a venv: False
new environment is a venv: True
sees system packages: false
temporary environment removed: True
```

บรรทัดแรกจะเป็น `True` ถ้าคุณรันภายใน environment บรรทัดที่สามแสดงว่าแพ็กเกจระดับระบบถูกซ่อนจาก environment ใหม่

## บันทึกและสร้าง dependency กลับคืน

environment เป็นของใช้แล้วทิ้งได้ เอกสารระบุว่าอย่าย้ายหรือคัดลอกมัน และอย่าเก็บเข้า Git สิ่งที่คุณเก็บไว้คือรายการแพ็กเกจ

```bash
python -m pip freeze > requirements.txt
# later, or on another computer, inside a new venv
python -m pip install -r requirements.txt
```

[เอกสารอ้างอิง pip freeze](https://pip.pypa.io/en/stable/cli/pip_freeze/) ระบุว่าผลลัพธ์แสดงแพ็กเกจที่ติดตั้งอยู่ในรูปแบบ requirements และบอกด้วยว่ามันไม่ใช่ lockfile หรือผลจากตัวแก้ dependency รายการที่ทำจากระบบหนึ่งอาจต้องปรับเมื่อใช้กับอีกระบบ

ตั้งแต่ Python 3.13 `venv` จะเขียนไฟล์ `.gitignore` สำหรับ Git ไว้ใน environment ให้ สำหรับเวอร์ชันเก่ากว่านั้น ให้เพิ่ม `.venv/` ในไฟล์ ignore ของโปรเจกต์ ดู [Git สำหรับเขียนโค้ดกับ AI](@guide:git-for-ai-coding) เรื่องการทำเช็กพอยต์

สคริปต์ AI มักต้องใช้ API key อย่าเขียนไว้ในโค้ดหรือใน `requirements.txt` และอย่าเก็บไว้ใน `.venv` ให้ทำตาม [การเก็บ API key ให้ปลอดภัย](@guide:api-key-safety)

## เมื่อ pip บอกว่าระบบเป็นแบบ externally managed

ระบบปฏิบัติการบางตัวทำเครื่องหมาย Python ของตัวเองไว้ เพื่อให้ pip ไม่ติดตั้งลงไปถ้าไม่ได้อยู่ใน virtual environment [ข้อกำหนดด้าน packaging](https://packaging.python.org/en/latest/specifications/externally-managed-environments/) อธิบายว่ามีเครื่องมืออื่น ซึ่งมักเป็นตัวจัดการแพ็กเกจของระบบ เป็นเจ้าของแพ็กเกจเหล่านั้น

อย่าเพิ่งรีบใช้ `--break-system-packages` ข้อกำหนดถือว่าการข้ามกฎแบบนี้มีความเสี่ยง และเตือนว่าการใช้เครื่องมือปนกันอาจทำให้ระบบปฏิบัติการพังได้ในกรณีเลวร้ายที่สุด ให้สร้าง venv แทน สำหรับแอปบรรทัดคำสั่ง ให้ใช้ pipx

และอย่าใช้ `sudo pip install` เพื่อเลี่ยงข้อผิดพลาดเรื่องสิทธิ์ เพราะมันจะวางไฟล์ในตำแหน่งที่ระบบคาดว่าตัวเองเป็นผู้ดูแล

## แก้ปัญหาที่พบบ่อย

| อาการ | สาเหตุที่น่าจะเป็น | สิ่งที่ควรทำ |
| --- | --- | --- |
| `ModuleNotFoundError` หลังติดตั้งแล้ว | ติดตั้งเข้าตัวแปลภาษาอีกตัว | รันสคริปต์ตรวจสอบ แล้วติดตั้งใหม่ด้วย `python -m pip` |
| environment พังหลังเปลี่ยนชื่อโฟลเดอร์ | environment ย้ายที่ไม่ได้ | ลบ `.venv` สร้างใหม่ ติดตั้งใหม่จากรายการ |
| ใช้ไม่ได้หลังอัปเกรด Python | มันยังชี้ไปที่ Python ตัวหลักเดิม | สร้างใหม่ |
| ไม่พบคำสั่ง `python` บน macOS หรือ Linux | คำสั่งคือ `python3` | สร้างด้วย `python3` หลังเปิดใช้งานแล้ว `python` จะใช้ได้ |
| ติดตั้งล้มเหลวระหว่าง build แพ็กเกจ | เวอร์ชัน Python หรือเครื่องมือ build | อ่านบรรทัดข้อผิดพลาดแรกและข้อกำหนดของแพ็กเกจ |

เมื่อขอให้เครื่องมือ AI ช่วย ให้ส่งข้อความผิดพลาดตรงตัวและผลของ `python --version` โดยลบคีย์และพาธส่วนตัวออกก่อน

## ก่อนรันสคริปต์ที่คนอื่นให้มา

ไม่ว่าจะมาจากเพื่อนร่วมงาน บทเรียน หรือผู้ช่วย AI ให้จัดการสคริปต์ใหม่ตามลำดับนี้

อย่างแรก อ่านบรรทัด import ด้านบน อะไรที่ไม่ได้อยู่ในไลบรารีมาตรฐานต้องติดตั้ง จึงบอกได้ว่าคุณต้องมี environment หรือเปล่า สังเกตว่าชื่อที่ใช้ติดตั้งอาจต่างจากชื่อที่ใช้ import ให้เอาชื่อติดตั้งจากเอกสารของไลบรารีนั้นเอง ไม่ใช่จากการเดา

อย่างที่สอง ดูชื่อแพ็กเกจทุกตัวก่อนติดตั้ง ชื่อที่พิมพ์ผิดหรือแต่งขึ้นอาจไม่มีอยู่จริง หรืออาจเป็นของคนที่คุณไม่ได้ตั้งใจจะไว้ใจ virtual environment ไม่ได้ปกป้องคุณจากแพ็กเกจอันตราย

อย่างที่สาม สร้าง environment ติดตั้งเฉพาะที่สคริปต์ต้องใช้ แล้วรันกับสำเนาข้อมูลของคุณ ถ้าใช้ได้ ให้บันทึกรายการแพ็กเกจไว้ข้างโค้ด พร้อมโน้ตสั้น ๆ ว่าใช้ Python เวอร์ชันอะไร คนต่อไป รวมถึงตัวคุณในอีกหกเดือน จะได้ไม่ต้องเดา

## สรุปประเด็นสำคัญ

- หนึ่งโปรเจกต์ หนึ่งโฟลเดอร์ `.venv` สร้างก่อนติดตั้งครั้งแรก
- ติดตั้งด้วย `python -m pip` จะได้รู้ว่าตัวแปลภาษาตัวไหนรับแพ็กเกจ
- เก็บ `requirements.txt` ไว้ ถือว่า `.venv` ลบทิ้งได้
- virtual environment แยกแพ็กเกจ ไม่ได้แยกสิทธิ์
- อย่าฝืนติดตั้งลง Python ที่ระบบเป็นผู้จัดการ

## เจาะลึก

**การแยกตัวอาศัยอะไร** environment มีไฟล์ `pyvenv.cfg` ค่า `include-system-site-packages` ในไฟล์เป็น `false` เว้นแต่คุณสร้างด้วย `--system-site-packages`

**ใช้ pip รุ่นปัจจุบันตั้งแต่แรก** `python3 -m venv --upgrade-deps .venv` จะอัปเกรด pip ขณะสร้าง environment ต้องใช้เครือข่าย

**ไปต่อทางไหน** ถ้าสคริปต์ของคุณเรียกโมเดลแบบโฮสต์ ให้เพิ่ม [การลองใหม่ด้วย backoff สำหรับข้อผิดพลาด 429](@guide:rate-limit-429) ถ้าอยากใช้โมเดลบนเครื่องตัวเอง ดู [การรันโมเดลแบบออฟไลน์](@guide:local-llm) สำหรับสคริปต์ด้านข้อมูล ลอง [ทำความสะอาด CSV ที่ยุ่งเหยิง](@guide:clean-csv) ถ้ามีผู้ช่วย AI เขียนสคริปต์ร่วมกับคุณ ให้เริ่มจาก [เซสชัน Claude Code ครั้งแรกอย่างปลอดภัย](@guide:claude-code)

## คำถามที่พบบ่อย

### ต้องสร้าง virtual environment ใหม่ให้ทุกสคริปต์ไหม?

ไม่ต้อง ใช้หนึ่งตัวต่อหนึ่งโปรเจกต์ สคริปต์หลายตัวที่ใช้ไลบรารีเดียวกันใช้ environment ร่วมกันได้

### ลบโฟลเดอร์ .venv ได้ไหม?

ได้ ถ้าไม่มีไฟล์ของคุณเองอยู่ข้างใน เก็บโค้ดไว้นอก `.venv` และเก็บรายการแพ็กเกจไว้ แล้วจะสร้างใหม่เมื่อไรก็ได้

### venv ติดตั้ง Python เวอร์ชันอื่นให้ไหม?

ไม่ มันสร้างบน Python ที่คุณมีอยู่แล้ว ถ้าต้องการเวอร์ชันอื่น ให้ติดตั้งตัวแปลภาษานั้นก่อน แล้วใช้มันสร้าง environment

### virtual environment ทำให้สคริปต์ที่ไม่รู้ที่มารันได้อย่างปลอดภัยไหม?

ไม่ มันแยกแค่แพ็กเกจ สคริปต์และแพ็กเกจใดก็ตามที่คุณติดตั้งยังรันด้วยสิทธิ์ของผู้ใช้ของคุณ
