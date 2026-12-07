---
id: structured-output
title: ทำอย่างไรให้ได้ JSON ที่เชื่อถือได้จาก LLM
description: ใช้ structured output ที่ผูกกับสคีมา แล้วตรวจในโค้ด มีตัวตรวจ Python ที่รันได้พร้อมการลองใหม่ และกรณีล้มเหลวที่ต้องจัดการ
order: 204
category: prompting
tags: structured output|JSON|การเขียนพรอมต์
tagkeys: structured-output|json|prompting
flow: กำหนดสคีมา>ใช้ structured output>ตรวจ stop reason>ตรวจในโค้ด>ลองใหม่พร้อมข้อผิดพลาด
glance: ตัวเลือกดีที่สุด=สคีมาที่ API บังคับ|ยังต้องมี=การตรวจในโค้ดของคุณ|จับตา=การปฏิเสธและคำตอบถูกตัด
anchors: LLM structured output|ดึง JSON จาก LLM|JSON schema LLM|ให้ AI ตอบเป็น JSON
sources: Claude: structured outputs|https://platform.claude.com/docs/en/build-with-claude/structured-outputs;;OpenAI: structured outputs|https://developers.openai.com/api/docs/guides/structured-outputs;;Gemini API: structured output|https://aistudio.google.com/docs/structured-output;;Python: json module|https://docs.python.org/3/library/json.html
related: prompts, system-prompts, system-vs-user-prompt, ai-regex, agents, prompt-injection
level: ระดับกลาง
value: ตัวตรวจจาก stdlib และลูปลองใหม่ที่ทดสอบแล้ว ซึ่งปฏิเสธอินพุตที่ Python ยอมรับโดยค่าเริ่มต้น พร้อมตารางอาการและวิธีแก้
format: troubleshooting
opening: answer-first
date: 2027-01-11
publish_at: 2027-01-11T02:00
verified: 2026-12-05
code_test: run
approved: 2026-12-05 owner standing rule 2026-12-04: web articles publish when QA passes; translation reviewed by a separate AI agent (owner decision 2026-12-05 relayed by coordinating session: no native review)
---

ถ้าจะให้ได้ JSON ที่เชื่อถือได้จาก LLM ให้ทำสามอย่าง อย่างแรก ใช้ฟีเจอร์ **structured output** ของผู้ให้บริการพร้อม JSON Schema ไม่ใช่แค่ประโยค "ตอบเป็น JSON" อย่างที่สอง ตรวจว่าคำตอบหยุดเพราะอะไร อย่างที่สาม **ตรวจผลลัพธ์ในโค้ดของคุณเอง** และลองใหม่ในจำนวนครั้งที่จำกัด โดยส่งข้อผิดพลาดที่ตรงตัวกลับไป สคีมากำหนดรูปร่างของคำตอบได้ แต่ไม่ได้พิสูจน์ว่าค่าถูกต้อง

## ทำไม "ช่วยตอบเป็น JSON" จึงพัง

พรอมต์คือคำขอ ไม่ใช่ข้อบังคับ คำตอบอาจดูดีในหน้าต่างแชตแต่ทำให้ตัวแยกวิเคราะห์ของคุณพัง อาการที่พบบ่อยและวิธีแก้

| อาการ | สาเหตุที่น่าจะเป็น | วิธีแก้ |
| --- | --- | --- |
| มีข้อความก่อน JSON | โมเดลกำลังคุยตามนิสัย | ใช้ structured output หรือปฏิเสธแล้วลองใหม่ |
| JSON ถูกครอบด้วย code fence | นิสัยจัดรูปแบบของแชต | ลอก fence ชั้นนอกออกชั้นเดียว ไม่ทำมากกว่านั้น |
| จบกลางคัน | ถึงขีดจำกัด token ขาออก | ตรวจ stop reason แล้วเพิ่มขีดจำกัด |
| ตัวเลขมาเป็นสตริง | ไม่ได้ระบุชนิดข้อมูล | ใส่ชนิดในสคีมาและตรวจ |
| หมวดหมู่ที่แต่งขึ้น | ฟิลด์เปิดกว้าง | ใช้ `enum` |
| รูปร่างถูก แต่ค่าผิด | โมเดลเดา | ตรวจตามกฎธุรกิจ และให้คนทบทวน |

แถวแรก ๆ เป็นปัญหารูปแบบ แถวสุดท้ายเป็นปัญหา [hallucination](@guide:hallucination) และไม่มีตัวแยกวิเคราะห์ใดแก้ได้

## การควบคุมสามระดับ

**ระดับ 1: พรอมต์อย่างเดียว** อธิบายฟิลด์ ให้ตัวอย่างหนึ่ง และบอกให้คืนเฉพาะออบเจกต์ ใช้ได้ทุกที่รวมถึงแอปแชต แต่ไม่รับประกันอะไร [การเขียนพรอมต์ให้ชัดขึ้น](@guide:prompts)ช่วยได้ และ [Prompt Builder](/th/apps/prompt-builder/) เป็นที่สำหรับร่างคำสั่ง

**ระดับ 2: JSON mode** บาง API มีโหมดที่ให้ JSON ที่ถูกต้องโดยไม่บังคับสคีมาของคุณ [คู่มือของ OpenAI](https://developers.openai.com/api/docs/guides/structured-outputs) ขีดเส้นไว้ว่า ทั้ง JSON mode และ Structured Outputs ให้ JSON ที่ถูกต้อง แต่มีเพียงอย่างหลังที่ทำตามสคีมาของคุณ และแนะนำให้ใช้ Structured Outputs ทุกครั้งที่ทำได้

**ระดับ 3: ผลลัพธ์ที่ผูกกับสคีมา** คุณส่ง JSON Schema ไปกับคำขอ นี่คือค่าเริ่มต้นที่ควรเลือก

## แต่ละผู้ให้บริการเรียกว่าอะไร

ชื่อด้านล่างอ่านจากหน้าทางการเมื่อ 2026-12-05 ชื่อเปลี่ยนได้ จึงควรเปิดหน้านั้นก่อนคัดลอก

| ผู้ให้บริการ | ใส่สคีมาที่ไหน | ควรรู้ |
| --- | --- | --- |
| [Claude API](https://platform.claude.com/docs/en/build-with-claude/structured-outputs) | `output_config.format`, type `json_schema` | ออบเจกต์ต้องมี `additionalProperties: false` ไม่รองรับข้อจำกัดช่วงตัวเลขและความยาวสตริงในสคีมาดิบ |
| [OpenAI](https://developers.openai.com/api/docs/guides/structured-outputs) | `text.format`, type `json_schema`, `strict: true` | การปฏิเสธและคำตอบไม่ครบต้องจัดการแยก |
| [Gemini API](https://aistudio.google.com/docs/structured-output) | `response_format` พร้อม `mime_type: application/json` และ `schema` | รองรับ JSON Schema เพียงบางส่วน บางคีย์เวิร์ดไม่ถูกบังคับ |

แต่ละรายรองรับ **ส่วนย่อย** ของ JSON Schema และส่วนย่อยต่างกัน สำหรับ Claude API ตัวช่วยใน SDK ตัดข้อจำกัดที่ไม่รองรับออกจากสิ่งที่ส่งไป และยังตรวจข้อจำกัดเดิมได้ ส่วนสคีมาดิบ ถ้ามีฟีเจอร์ที่ไม่รองรับจะได้ข้อผิดพลาด 400

ถ้าโมเดลควรเรียกฟังก์ชันของคุณแทนการตอบคุณ ให้ใช้ tool calling แทน ซึ่งเป็นกรณีปกติในการตั้งค่า [AI เอเจนต์](@guide:agents) และ [MCP](@guide:mcp)

## ออกแบบสคีมาที่โมเดลกรอกได้

- ตั้งชื่อฟิลด์ตามความหมาย เช่น `delivery_date` ไม่ใช่ `d1`
- ใช้ `enum` กับตัวเลือกแบบปิด และเพิ่มค่า `other` หรือ `unknown` เพื่อไม่ให้โมเดลถูกบังคับให้โกหก
- อนุญาต `null` สำหรับข้อมูลที่อาจไม่มีในอินพุต
- ให้การซ้อนชั้นตื้น หน้าของ Gemini เตือนว่าสคีมาที่ใหญ่มากหรือซ้อนลึกอาจถูกปฏิเสธ
- เพิ่มข้อความ `description` ในฟิลด์ที่กำกวม

ใส่กฎของงานใน system prompt และรูปร่างในสคีมา อย่าดูแลคำอธิบายฟิลด์เดียวกันสองชุดที่ต่างกัน

## ตรวจแล้วลองใหม่ (รันได้)

สคริปต์นี้ต้องการแค่ Python 3.9 ขึ้นไป ไม่ใช้เครือข่ายและไม่ใช้คีย์ โมเดลปลอมคืนคำตอบคงที่สามแบบ: แบบมีคำพูดคุยปน แบบชนิดข้อมูลผิด และแบบมี fence แต่ถูกต้อง

```python
import json

SCHEMA = {"name": str, "priority": ("low", "medium", "high"), "quantity": int, "price": float}

def no_duplicates(pairs):
    keys = [k for k, _ in pairs]
    if len(keys) != len(set(keys)):
        raise ValueError("duplicate key")
    return dict(pairs)

def no_constants(name):
    raise ValueError("not valid JSON: " + name)

def parse(text):
    text = text.strip()
    fence = "`" * 3
    if text.startswith(fence) and text.endswith(fence):
        text = text[3:-3].removeprefix("json").strip()
    try:
        data = json.loads(text, object_pairs_hook=no_duplicates, parse_constant=no_constants)
    except RecursionError:
        raise ValueError("nested too deeply")
    if not isinstance(data, dict):
        raise ValueError("top level must be an object")
    if set(data) != set(SCHEMA):
        raise ValueError("missing or extra keys: " + ", ".join(sorted(set(data) ^ set(SCHEMA))))
    if not isinstance(data["name"], str) or not data["name"].strip():
        raise ValueError("name must be a non-empty string")
    if data["priority"] not in SCHEMA["priority"]:
        raise ValueError("priority must be low, medium or high")
    if type(data["quantity"]) is not int or data["quantity"] < 1:
        raise ValueError("quantity must be an integer >= 1")
    price = data["price"]
    if type(price) not in (int, float) or not 0 <= price <= 1e9:
        raise ValueError("price must be a number from 0 to 1e9")
    return data

def get_json(ask, prompt, max_tries=3):
    message = prompt
    for attempt in range(1, max_tries + 1):
        reply, stop = ask(message)
        if stop == "refusal":
            raise RuntimeError("model refused")
        try:
            if stop == "max_tokens":
                raise ValueError("reply was cut off")
            return parse(reply), attempt
        except ValueError as error:
            print(f"attempt {attempt} rejected: {error}")
            message = f"{prompt}\nYour last reply was rejected: {error}. Return only the JSON object."
    raise RuntimeError("no valid JSON after retries")

# A fake model with fixed replies, so the run is repeatable and offline.
good = '{"name": "keyboard", "priority": "high", "quantity": 2, "price": 19.5}'
fence = "`" * 3
replies = iter([
    ("Sure! Here is your JSON: " + good, "end_turn"),
    (good.replace("2,", '"2",'), "end_turn"),
    (fence + "json\n" + good + "\n" + fence, "end_turn"),
])
data, attempts = get_json(lambda message: next(replies), "Extract the order as JSON.")
print("accepted on attempt", attempts, data)

assert attempts == 3 and data["quantity"] == 2
bad = [
    good[:-10],
    good.replace("19.5", "NaN"),
    good.replace("19.5", "1e999"),
    good.replace("19.5", "1" + "0" * 400),
    "[" * 100000,
    good.replace('"quantity": 2', '"quantity": true'),
    good.replace('"name"', '"price": 1, "name"'),
    good.replace("high", "urgent"),
    "[" + good + "]",
]
for text in bad:
    try:
        parse(text)
    except ValueError:
        continue
    raise AssertionError("should have been rejected: " + text)
print("all", len(bad), "bad inputs rejected")
```

บันทึกเป็น `check_json.py` แล้วรัน `python3 check_json.py` ผลจากการรันของเราเมื่อ 2026-12-05

```text
attempt 1 rejected: Expecting value: line 1 column 1 (char 0)
attempt 2 rejected: quantity must be an integer >= 1
accepted on attempt 3 {'name': 'keyboard', 'priority': 'high', 'quantity': 2, 'price': 19.5}
all 9 bad inputs rejected
```

การทดสอบนี้ทดสอบตัวตรวจและลูป ไม่ได้ทดสอบโมเดลใด ถ้าจะใช้จริง ให้แทน lambda ด้วยฟังก์ชันที่เรียกผู้ให้บริการของคุณและคืนค่า `(text, stop_reason)` สตริงเหตุผล `refusal` และ `max_tokens` เป็นค่าที่ Claude ใช้ ให้แมปค่าของผู้ให้บริการอื่นมาที่ค่าเหล่านี้

เมื่อคำตอบถูกตัด การลองใหม่ด้วยขีดจำกัดเดิมน่าจะล้มเหลวอีก ให้เพิ่มขีดจำกัดขาออกภายในฟังก์ชัน `ask` ของคุณ ดู[token คืออะไร](@guide:tokens)ว่านับขีดจำกัดอย่างไร

## กับดักที่สคีมาก็กันไม่ได้

**การปฏิเสธและการถูกตัด** [หน้าของ Anthropic](https://platform.claude.com/docs/en/build-with-claude/structured-outputs) บอกว่าการปฏิเสธคืนสถานะ 200 พร้อม `stop_reason: "refusal"` และข้อความอาจไม่ตรงสคีมา การหยุดแบบ `max_tokens` อาจทำให้ไม่ครบ ส่วน OpenAI อธิบายฟิลด์ `refusal` และสถานะ `incomplete`

**ตัวพิมพ์ใหญ่เล็กของ enum** หน้าเดียวกันของ Claude บอกว่าไม่รับประกันตัวพิมพ์ใหญ่เล็กของสตริง `enum` และ `const` ให้เปรียบเทียบแบบไม่สนตัวพิมพ์ในจุดนั้น แล้วแมปเป็นค่ามาตรฐานของคุณ ตัวอย่างด้านบนเข้มงวดโดยตั้งใจ

**Python ผ่อนปรน** ตาม[เอกสารโมดูล json](https://docs.python.org/3/library/json.html) `json.loads` ยอมรับ `NaN` และ `Infinity` และเก็บเฉพาะค่าสุดท้ายของคีย์ที่ซ้ำ ฮุกสองตัวในสคริปต์ปฏิเสธทั้งสองกรณี ค่าตัวเลขใหญ่มากอย่าง `1e999` ยังถูกแยกวิเคราะห์เป็นอนันต์ และจำนวนเต็ม 400 หลักถูกยอมรับแต่ใหญ่เกินจะแปลงเป็น float จึงมีขอบบนที่ `price` (ตั้งของคุณเอง)

**`True` เป็นจำนวนเต็มใน Python** `isinstance(True, int)` ได้ค่าจริง สคริปต์จึงใช้ `type(...) is int`

**อินพุตที่ไม่น่าเชื่อถือ** JSON ที่ถูกต้องซึ่งดึงจากอีเมลอาจยังพาค่าของผู้โจมตีมาด้วย อ่าน[การป้องกัน prompt injection](@guide:prompt-injection) ก่อนให้ระบบทำอะไรกับมันโดยอัตโนมัติ

## เมื่อคำแนะนำนี้ไม่เหมาะ

ถ้าคนเป็นผู้อ่านคำตอบ ข้อความธรรมดามักดีกว่า ถ้าผลลัพธ์เป็นร้อยแก้วยาว การยัดทั้งหมดลงในสตริง JSON เดียวเพิ่มความเสี่ยงเรื่อง escape และได้ประโยชน์น้อย และถ้ากฎหรือ regular expression ดึงฟิลด์ได้ตรง ๆ คุณอาจไม่ต้องใช้โมเดลเลย

## เจาะลึก

การถอดรหัสแบบมีข้อบังคับจำกัดว่าโมเดลสร้าง token ไหนได้ เพื่อให้ผลลัพธ์ตรงกับไวยากรณ์ที่สร้างจากสคีมาของคุณ Anthropic บันทึกผลที่ควรวางแผนรับ: การใช้สคีมาครั้งแรกเพิ่มเวลาแฝงจากการคอมไพล์ ไวยากรณ์ที่คอมไพล์แล้วถูกแคชไว้ 24 ชั่วโมงนับจากการใช้ครั้งล่าสุด และสคีมาที่ซับซ้อนอาจถูกปฏิเสธด้วยข้อผิดพลาด 400 ฟิลด์ที่ไม่บังคับและชนิด union เพิ่มความซับซ้อน

ลำดับก็มีผลได้ บน Claude API คุณสมบัติที่บังคับจะถูกส่งออกก่อน ตามด้วยที่ไม่บังคับ อย่าให้ตัวแยกวิเคราะห์ของคุณพึ่งลำดับคีย์

ตัว JSON schema เองอาจถูกแคชแยกจากข้อความของคุณ จึงอย่าใส่ข้อมูลส่วนบุคคลหรือความลับในชื่อคุณสมบัติหรือค่า enum

สุดท้าย วัดกับข้อมูลของคุณเอง เก็บไฟล์อินพุตจริงพร้อมผลที่คาดหวัง รันหลังเปลี่ยนพรอมต์ สคีมา หรือโมเดลทุกครั้ง และนับสองตัวเลขแยกกัน คือคำตอบที่ตรวจไม่ผ่าน และคำตอบที่ผ่านแต่ผิด

## คำถามที่พบบ่อย

### structured output รับประกันคำตอบถูกต้องไหม

ไม่ มันจำกัดรูปร่าง เอกสารของ Gemini ก็แนะนำให้ตรวจค่าในแอปของคุณเสมอ

### ได้ JSON จากแอปแชตโดยไม่ใช้ API ได้ไหม

ขอได้โดยให้รายการฟิลด์และตัวอย่าง ให้ถือว่าผลยังไม่ผ่านการตรวจ และผ่านตัวแยกวิเคราะห์ก่อนใช้

### ควรให้โค้ดซ่อม JSON ที่พังอัตโนมัติไหม

ระวัง การลอก code fence ชั้นนอกหนึ่งชั้นเสี่ยงต่ำ การเดาวงเล็บที่หายไปอาจเปลี่ยนคำตอบที่ถูกตัดให้เป็นข้อมูลผิดที่ดูครบถ้วน ให้ลองใหม่แทน

### ควรให้ลองใหม่กี่ครั้ง

เลือกจำนวนคงที่น้อย ๆ ตัวอย่างใช้สามครั้ง ถ้ายังล้มเหลว ให้บันทึกอินพุตและส่งให้คนดู เพราะน่าจะต้องปรับสคีมาหรือพรอมต์
