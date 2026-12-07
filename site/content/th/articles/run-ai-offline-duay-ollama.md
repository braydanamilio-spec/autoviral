---
id: local-llm
title: รันโมเดล AI แบบออฟไลน์บนคอมของคุณด้วย Ollama
description: รันโมเดล AI แบบออฟไลน์ด้วย Ollama: ติดตั้ง ดึงโมเดล ปิดฟีเจอร์คลาวด์ ตรวจการใช้หน่วยความจำ และเรียก API ในเครื่องจาก Python
order: 210
category: basics
tags: Ollama|local LLM|มือใหม่
tagkeys: local-llm|beginners
flow: ติดตั้ง Ollama>ดึงโมเดล>ปิดคลาวด์>ตัดเน็ตแล้วทดสอบ>เรียก API ในเครื่อง
glance: ที่อยู่ในเครื่อง=127.0.0.1:11434|ต้องใช้เน็ต=ตอนดาวน์โหลด|ตรวจหน่วยความจำ=ollama ps
anchors: รัน AI ออฟไลน์|local LLM|Ollama|รันโมเดล AI บนคอมพิวเตอร์
sources: Ollama quickstart|https://docs.ollama.com/quickstart;;Ollama FAQ|https://docs.ollama.com/faq;;Ollama CLI reference|https://docs.ollama.com/cli;;Ollama API: generate|https://docs.ollama.com/api/generate;;Ollama API: list models|https://docs.ollama.com/api/tags;;Ollama API: authentication|https://docs.ollama.com/api/authentication;;Ollama: context length|https://docs.ollama.com/context-length;;Ollama on GitHub|https://github.com/ollama/ollama
related: llm-explained, choosing-an-ai-model, ai-glossary, context, safety
level: ผู้เริ่มต้น
value: ไคลเอนต์ Python แบบ stdlib ที่ปฏิเสธโมเดลระยะไกลและวัดความเร็ว พร้อมการประมาณหน่วยความจำและการทดสอบพิสูจน์ว่าออฟไลน์จริง
format: mini-project
opening: direct-answer
date: 2027-01-29
publish_at: 2027-01-29T02:00
verified: 2026-12-05
code_test: run
approved: 2026-12-05 owner standing rule 2026-12-04: web articles publish when QA passes; translation reviewed by a separate AI agent (owner decision 2026-12-05 relayed by coordinating session: no native review)
---

วิธีรันโมเดล AI แบบออฟไลน์คือ **ติดตั้ง Ollama ดาวน์โหลดโมเดลหนึ่งตัวขณะมีเน็ต ปิดฟีเจอร์คลาวด์ แล้วแชตกับโมเดลนั้นบนคอมของคุณเอง** การดาวน์โหลดต้องใช้อินเทอร์เน็ต ส่วนการรันโมเดลในเครื่องที่ดาวน์โหลดแล้วจะไม่ส่งพรอมต์ของคุณไปให้ Ollama ตาม [FAQ](https://docs.ollama.com/faq) ของเขา ส่วนที่เหลือของหน้านี้แสดงขั้นตอน วิธีพิสูจน์ว่าใช้ออฟไลน์ได้ และจุดที่โมเดลในเครื่องจะทำให้คุณผิดหวัง

ยังใหม่กับแนวคิดเรื่องโมเดลใช่ไหม อ่าน [โมเดลภาษาขนาดใหญ่คืออะไร](@guide:llm-explained) ก่อน จะเข้าใจว่าทำไมไฟล์เดียวบนดิสก์ถึงตอบคำถามได้

## เมื่อไรโมเดลในเครื่องคือทางเลือกที่ใช่

โมเดลในเครื่องคือการแลกเปลี่ยน คุณได้อำนาจคุมว่าข้อความไปที่ไหน แต่เสียความสะดวก และบ่อยครั้งเสียคุณภาพคำตอบ

| สถานการณ์ของคุณ | โมเดลในเครื่อง | ผู้ช่วยแบบโฮสต์ |
| --- | --- | --- |
| การเชื่อมต่อไม่เสถียร | ใช้ได้หลังตั้งค่า | ใช้ไม่ได้ |
| ข้อความต้องอยู่ในเครื่อง | เหมาะ ถ้าปิดฟีเจอร์คลาวด์ | ต้องมีข้อตกลงที่ได้รับอนุมัติ |
| ต้องการคำตอบที่ดีที่สุด | มักด้อยกว่า | มักเป็นทางที่ดีกว่า |
| คอมเก่าหรือเล็ก | อาจช้าหรือโหลดไม่ได้ | ใช้ได้สบาย |
| ต้องการข่าวปัจจุบัน | ไม่รู้เรื่องใหม่ด้วยตัวเอง | ขึ้นกับผลิตภัณฑ์ |

งานแรกที่เหมาะคือเขียนย่อหน้าใหม่ สรุปบันทึกสั้น ๆ ร่างข้อความ commit หรืออธิบายโค้ดสั้น ๆ เป็นงานที่คุณตรวจผลเองได้ ถ้าต้องการเปรียบเทียบกว้างกว่านี้ ดู [ควรใช้ AI โมเดลไหน](@guide:choosing-an-ai-model)

## ติดตั้ง Ollama และดาวน์โหลดโมเดลหนึ่งตัว

1. ดาวน์โหลดแอปสำหรับ macOS, Windows หรือ Linux ตาม [quickstart](https://docs.ollama.com/quickstart) โดย [รีโพสิทอรีบน GitHub](https://github.com/ollama/ollama) ก็มีคำสั่งติดตั้งผ่านเทอร์มินัลด้วย อ่านสคริปต์ติดตั้งทุกครั้งก่อน pipe เข้า shell
2. เปิดแอป หรือสั่งเริ่มจากเทอร์มินัล
3. เลือกโมเดลในไลบรารีของ Ollama เริ่มจากตัวเล็ก
4. ดาวน์โหลดแล้วรัน แทน `MODEL_NAME` ด้วยชื่อตรงตัวจากไลบรารี

```bash
ollama pull MODEL_NAME
ollama run MODEL_NAME
```

พิมพ์ `/bye` เพื่อออกจากแชต คำสั่งเหล่านี้ช่วยจัดการสิ่งที่คุณมี:

```bash
ollama ls
ollama ps
ollama stop MODEL_NAME
ollama rm MODEL_NAME
```

`ls` แสดงโมเดลที่ติดตั้ง `ps` แสดงโมเดลที่โหลดอยู่ในหน่วยความจำตอนนี้ `stop` ยกออกหนึ่งตัว และ `rm` ลบจากดิสก์ รายการเต็มอยู่ใน [เอกสารอ้างอิง CLI](https://docs.ollama.com/cli)

โมเดลแต่ละตัวมีสัญญาอนุญาตของตัวเอง การที่ Ollama เป็นโอเพนซอร์สไม่ได้ตัดสินว่าคุณทำอะไรกับผลลัพธ์ของโมเดลได้ อ่านสัญญาอนุญาตของโมเดลก่อนใช้ในงาน

## คอมของคุณใส่พอไหม

การประมาณคร่าว ๆ ใช้สองตัวเลข คือโมเดลมีพารามิเตอร์เท่าไร และแต่ละตัวเก็บด้วยกี่บิต น้ำหนักโมเดลใช้ประมาณ `จำนวนพารามิเตอร์ × จำนวนบิต ÷ 8` ไบต์

ตัวอย่างการคำนวณ ใช้พารามิเตอร์ 7 พันล้านตัว เก็บตัวละ 4 บิต เท่ากับ 7,000,000,000 × 4 ÷ 8 หรือราว 3.5 GB ที่ 8 บิตโมเดลเดียวกันต้องใช้ราว 7 GB นี่คือเลขคณิต ไม่ใช่การวัด ใช้จริงจะสูงกว่า เพราะตัวโปรแกรมและบทสนทนาก็ต้องใช้หน่วยความจำ

การลดจำนวนบิตเรียกว่า quantisation ทำให้ไฟล์เล็กลง และอาจเสียความแม่นบ้าง เปรียบเทียบคำตอบในงานของคุณเองก่อนเลือก

หลังโหลดโมเดล ให้รัน `ollama ps` แล้วอ่านคอลัมน์ processor FAQ อธิบายว่า GPU ทั้งหมดหมายถึงโมเดลอยู่ในหน่วยความจำกราฟิกเต็ม ๆ CPU ทั้งหมดหมายถึงอยู่ในหน่วยความจำระบบ และแบบแบ่งหมายถึงทั้งสองอย่าง การรันแบบแบ่งหรือใช้ CPU มักช้ากว่า

## ปิดฟีเจอร์คลาวด์ แล้วพิสูจน์

Ollama รันโมเดลบนคลาวด์ได้ด้วย โมเดลเหล่านั้นไม่ใช่ออฟไลน์ และพรอมต์ของคุณออกจากเครื่อง ถ้าจะใช้โหมดเฉพาะในเครื่อง FAQ ให้สองทาง คือตั้ง `OLLAMA_NO_CLOUD=1` หรือใส่สิ่งนี้ใน `~/.ollama/server.json`:

```json
{
  "disable_ollama_cloud": true
}
```

ถ้าไฟล์มีการตั้งค่าอยู่แล้ว ให้เพิ่มคีย์เข้าไปแทนการเขียนทับทั้งไฟล์ แล้วรีสตาร์ต Ollama คุณจะเสียโมเดลคลาวด์และการค้นเว็บ

การตั้งตัวแปรในเทอร์มินัลหนึ่งไม่ได้ส่งถึงแอปที่เปิดจากเมนูหรือรันเป็นเซอร์วิสเสมอไป ทำตามคำแนะนำใน FAQ สำหรับระบบปฏิบัติการของคุณ

ตอนนี้ทดสอบคำกล่าวอ้างด้วยตัวเอง:

- ดึงโมเดลขณะมีเน็ต แล้วรันหนึ่งครั้ง
- ปิด Ollama ให้สนิท จากนั้นปิด Wi-Fi และถอดสายเครือข่าย
- เปิด Ollama ใหม่แล้วรัน `ollama ls` โมเดลของคุณควรอยู่ในรายการ
- ถามคำถามด้วย `ollama run` ถ้าได้คำตอบ แปลว่าชุดนี้ใช้ได้โดยไม่ต้องมีเครือข่าย
- ต่อเน็ตกลับหลังจากตรวจทุกฟีเจอร์ที่คุณจะใช้แล้วเท่านั้น

ในเครื่องไม่ได้แปลว่าเป็นความลับ ซอฟต์แวร์อื่นบนคอม ข้อมูลสำรอง และประวัติ shell ยังเก็บข้อความของคุณได้ นิสัยใน [ใช้ AI อย่างปลอดภัย](@guide:safety) และ [เช็กลิสต์ใช้ AI อย่างปลอดภัย](@res:safety) ยังใช้อยู่

## เรียกโมเดลในเครื่องจาก Python

Ollama เปิด HTTP API บนเครื่องของคุณ โดยค่าเริ่มต้นผูกกับ `127.0.0.1` พอร์ต `11434` สคริปต์ด้านล่างใช้แค่ไลบรารีมาตรฐาน มันแสดงโมเดลในเครื่อง ข้ามรายการที่ชี้ไปโฮสต์ระยะไกล ถามหนึ่งคำถาม และรายงานความเร็ว

บันทึกเป็น `local_llm.py`

```python
import json, sys, urllib.error, urllib.request

BASE = "http://127.0.0.1:11434"  # this computer only

def http(path, payload=None):
    data = None if payload is None else json.dumps(payload).encode()
    req = urllib.request.Request(BASE + path, data=data, headers={"Content-Type": "application/json"})
    # An empty ProxyHandler keeps the request away from any system proxy.
    opener = urllib.request.build_opener(urllib.request.ProxyHandler({}))
    with opener.open(req, timeout=600) as r:
        return json.load(r)

def local_models(call=http):
    """Installed models that run here: entries pointing at a remote host are skipped."""
    found = call("/api/tags").get("models", [])
    return [(m["name"], m.get("size", 0)) for m in found
            if not m.get("remote_host") and not m.get("remote_model")]

def ask(model, prompt, call=http):
    names = [name for name, _ in local_models(call)]
    if model not in names and model + ":latest" in names:
        model += ":latest"  # a name typed without a tag means ":latest"
    if model not in names:
        raise ValueError("not an installed local model: " + model)
    r = call("/api/generate", {"model": model, "prompt": prompt, "stream": False})
    seconds = r.get("eval_duration", 0) / 1e9  # the API reports nanoseconds
    speed = r.get("eval_count", 0) / seconds if seconds else 0.0
    return r.get("response", ""), speed

def fake(path, payload=None):
    """Made-up replies, so the logic can be tested with no Ollama and no network."""
    if path == "/api/tags":
        return {"models": [{"name": "demo:small", "size": 2_000_000_000},
                           {"name": "demo:remote", "size": 400, "remote_host": "https://example.com"}]}
    return {"response": "Hello from the fake model.", "eval_count": 50, "eval_duration": 2_000_000_000}

def selftest():
    assert local_models(fake) == [("demo:small", 2_000_000_000)]
    text, speed = ask("demo:small", "hi", fake)
    assert speed == 25.0 and text.startswith("Hello")
    try:
        ask("demo:remote", "hi", fake)
    except ValueError as e:
        print("blocked:", e)
    else:
        raise AssertionError("a remote model was accepted")
    print(f"fake run: {speed:.1f} tokens per second")
    print("self-test passed")

def main(argv):
    if not argv:
        return selftest()
    try:
        if argv[0] == "list":
            for name, size in local_models():
                print(f"{name}  {size / 1e9:.1f} GB on disk")
        elif argv[0] == "ask" and len(argv) == 3:
            text, speed = ask(argv[1], argv[2])
            print(text)
            print(f"\n[{speed:.1f} tokens per second]")
        else:
            sys.exit('usage: local_llm.py [list | ask MODEL "question"]')
    except urllib.error.HTTPError as e:
        sys.exit(f"Ollama answered with HTTP {e.code}. Check the model name.")
    except OSError:  # refused, reset or timed out
        sys.exit("No answer on 127.0.0.1:11434. Is Ollama installed and running?")
    except ValueError as e:
        sys.exit(str(e))

if __name__ == "__main__":
    main(sys.argv[1:])
```

รันครั้งแรกโดยไม่ใส่อาร์กิวเมนต์ โหมดนี้ใช้คำตอบที่แต่งขึ้น จึงทำงานได้โดยไม่มี Ollama และไม่มีเครือข่าย:

```bash
python3 local_llm.py
```

นี่คือผลจากการรันของเรา:

```text
blocked: not an installed local model: demo:remote
fake run: 25.0 tokens per second
self-test passed
```

เลข 25 มาจากตัวเลขปลอมในสคริปต์ ไม่ได้บอกอะไรเกี่ยวกับฮาร์ดแวร์ของคุณ เมื่อ Ollama ทำงานอยู่ ให้ใช้คำสั่งจริง:

```bash
python3 local_llm.py list
python3 local_llm.py ask MODEL_NAME "Rewrite this politely: send me the file now."
```

ความเร็วคือ `eval_count` หารด้วย `eval_duration` [generate API](https://docs.ollama.com/api/generate) รายงานระยะเวลาเป็นนาโนวินาที สคริปต์จึงหารด้วยหนึ่งพันล้าน API สตรีมเป็นค่าเริ่มต้น สคริปต์ตั้ง `stream` เป็น false เพื่อให้ได้ JSON ก้อนเดียว การตรวจโมเดลระยะไกลอาศัยฟิลด์ `remote_host` และ `remote_model` ของ [รายการโมเดล](https://docs.ollama.com/api/tags) เป็นตาข่ายกันพลาด ไม่ใช่ตัวแทนของโหมดเฉพาะในเครื่อง

## เจาะลึก

**ความยาวบริบท** คือปริมาณข้อความที่โมเดลพิจารณาได้พร้อมกัน นับเป็น [token](@guide:tokens) [หน้าความยาวบริบท](https://docs.ollama.com/context-length) ของ Ollama ระบุว่าค่าเริ่มต้นขึ้นกับหน่วยความจำกราฟิกที่มี และหน้าต่างที่ใหญ่ขึ้นต้องใช้หน่วยความจำมากขึ้น ถ้าเอกสารยาวดูเหมือนถูกเมิน นี่คือสาเหตุที่น่าจะเป็น ตรวจค่าเริ่มต้นปัจจุบันที่หน้านั้นเพราะเปลี่ยนได้ คู่มือ [ปัญหา context window](@guide:context) ของเราอธิบายอาการ

ตั้งค่าได้ตอนเริ่มเซิร์ฟเวอร์:

```bash
OLLAMA_CONTEXT_LENGTH=8192 ollama serve
```

**หน่วยความจำหลังตอบ** FAQ ระบุว่าโมเดลค้างอยู่ในหน่วยความจำไม่กี่นาทีเป็นค่าเริ่มต้น การตั้ง `keep_alive` เปลี่ยนค่านี้ และ `ollama stop` ยกออกทันที

**ใครเข้าถึง API ได้** [หน้าการยืนยันตัวตน](https://docs.ollama.com/api/authentication) ระบุว่า API ในเครื่องไม่ต้องยืนยันตัวตน ที่อยู่ค่าเริ่มต้นรับการเชื่อมต่อจากคอมของคุณเท่านั้น การเปลี่ยน `OLLAMA_HOST` เป็น `0.0.0.0` จะเปิดให้เครือข่ายของคุณเข้าถึง อย่าทำถ้ายังไม่ได้วางการควบคุมการเข้าถึงไว้ข้างหน้า

**พื้นที่ดิสก์** โมเดลมีขนาดใหญ่ FAQ ระบุโฟลเดอร์ค่าเริ่มต้นของแต่ละระบบ และตัวแปร `OLLAMA_MODELS` สำหรับย้าย

**ตัดสินคุณภาพด้วยกรณีของคุณเอง** เขียนข้อมูลเข้าจริงสิบรายการและลักษณะคำตอบที่ดี รันกับสองโมเดล คู่มือ [LLM eval](@guide:llm-eval) ของเราแสดงวิธีทำให้ยุติธรรม

## การแก้ปัญหา

- **พอร์ต 11434 ไม่ตอบ** Ollama ไม่ได้ทำงาน เปิดแอปหรือรัน `ollama serve`
- **ไม่พบโมเดล** รัน `ollama ls` แล้วคัดลอกชื่อให้ตรงตัว รวมส่วนหลังเครื่องหมายโคลอน
- **ตอบช้ามาก** ตรวจ `ollama ps` ลองโมเดลเล็กลงหรือบริบทสั้นลง
- **ดาวน์โหลดไม่ได้หลังเครือข่ายบริษัท** อาจต้องใช้พร็อกซี ดู FAQ และถามทีมไอทีก่อน
- **ตอบมั่นใจแต่ผิด** โมเดลเล็กอาจแต่งข้อเท็จจริง ตรวจเรื่องสำคัญกับแหล่งข้อมูลปฐมภูมิ

## เมื่อคำแนะนำนี้ไม่เหมาะ

หน้านี้ครอบคลุมคนหนึ่งคนบนคอมหนึ่งเครื่อง เซิร์ฟเวอร์ที่ทีมใช้ร่วมกันต้องมีการยืนยันตัวตน การเก็บ log การอัปเดต และผู้รับผิดชอบ ที่ทำงานที่อยู่ภายใต้กฎระเบียบอาจห้ามซอฟต์แวร์ที่ไม่ได้อนุมัติ แม้จะรันแบบออฟไลน์ เราทดสอบเฉพาะโหมดออฟไลน์ของสคริปต์ เราไม่ได้วัดประสิทธิภาพโมเดลหรือฮาร์ดแวร์สำหรับหน้านี้ จึงไม่อ้างเรื่องความเร็ว

## คำถามที่พบบ่อย

### ต้องใช้อินเทอร์เน็ตเพื่อใช้ Ollama ไหม

ต้องใช้เพื่อดาวน์โหลด Ollama และโมเดล หลังจากนั้นโมเดลในเครื่องรันบนเครื่องของคุณ ทดสอบโดยปิดเครือข่ายตามที่แสดงข้างต้น

### ต้องมีการ์ดจอไหม

ไม่ต้อง FAQ อธิบายว่าโมเดลรันบน CPU ล้วนได้ แต่คาดว่าจะช้ากว่า GPU

### ต้องมีบัญชีหรือ API key ไหม

ไม่ต้องสำหรับ API ในเครื่อง การลงชื่อเข้าใช้มีไว้สำหรับโมเดลคลาวด์และฟีเจอร์เผยแพร่หรือดาวน์โหลดบางอย่าง

### โมเดลในเครื่องอ่านไฟล์ของฉันได้ไหม

ด้วยตัวมันเองไม่ได้ โมเดลเห็นเฉพาะข้อความที่คุณส่งให้ แต่เครื่องมือหรือเอเจนต์ที่คุณต่อเข้าไปอาจอ่านไฟล์ได้ จึงควรตรวจสิทธิ์ของมัน

### อัปเดตหรือลบอย่างไร

FAQ ระบุว่าแอปบน macOS และ Windows ดาวน์โหลดอัปเดตเอง ส่วนผู้ใช้ Linux ให้รันสคริปต์ติดตั้งซ้ำ ลบโมเดลด้วย `ollama rm`
