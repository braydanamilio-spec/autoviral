---
id: agent-cost
title: ค่าใช้จ่าย AI เอเจนต์: ทำไมถึงพุ่ง และประเมินอย่างไร
description: สูตรและสคริปต์ Python คิดราคาการรันเอเจนต์หนึ่งครั้งตามจำนวนขั้น ใช้ราคา Claude API ณ 2026-12-06 เทียบทั้งแบบมีและไม่มี prompt caching
order: 202
category: agents-tools
tags: AI เอเจนต์|ค่า API|แคชพรอมต์
tagkeys: ai-agent|cost|prompt-caching
flow: นับ token คงที่>นับ token ต่อขั้น>เลือกจำนวนขั้น>คิดราคาแบบมีและไม่มีแคช>ตั้งเพดาน
glance: ต้นเหตุ=ประวัติถูกส่งซ้ำทุกขั้น|20 ขั้น=token ขาเข้า 595,000 (ตามสมมติฐาน)|แก้ข้อแรก=จำกัดจำนวนขั้น
anchors: ค่าใช้จ่าย AI เอเจนต์|ต้นทุนการรันเอเจนต์|คำนวณค่า Claude API|prompt caching ประหยัดแค่ไหน
sources: Claude API pricing|https://platform.claude.com/docs/en/about-claude/pricing;;Claude: prompt caching|https://platform.claude.com/docs/en/build-with-claude/prompt-caching;;Claude: tool use overview|https://platform.claude.com/docs/en/agents-and-tools/tool-use/overview;;Claude: token counting|https://platform.claude.com/docs/en/build-with-claude/token-counting
related: agents, caching, claude-api-errors-and-cost, context, tokens
level: ระดับกลาง
value: โมเดลต้นทุนตามจำนวนขั้นที่รันได้ ตารางเทียบ Claude สามรุ่นแบบมีและไม่มีแคช และวิธีลดต้นทุนเรียงตามผลที่ได้
format: experiment
opening: number-from-a-source
date: 2026-12-09
publish_at: 2026-12-09T02:00
verified: 2026-12-06
code_test: run
approved: 2026-12-05 owner standing rule 2026-12-04: web articles publish when QA passes; translation reviewed by a separate AI agent (owner decision 2026-12-05 relayed by coordinating session: no native review)
---

Claude Sonnet 5.5 คิดค่า token ขาเข้า 2 ดอลลาร์สหรัฐต่อล้าน token และขาออก 10 ดอลลาร์ต่อล้าน token ([หน้าราคา](https://platform.claude.com/docs/en/about-claude/pricing) ตรวจเมื่อ 2026-12-06) ฟังดูถูก แต่การรันเอเจนต์ 20 ขั้นภายใต้สมมติฐานด้านล่าง จะอ่าน **token ขาเข้า 595,000** และมีค่าใช้จ่ายประมาณ **1.29 ดอลลาร์** เมื่อไม่ใช้แคช หรือ **0.29 ดอลลาร์** เมื่อใช้ ถ้ารันวันละร้อยครั้ง ส่วนต่างอยู่ที่ประมาณ 100 ดอลลาร์

นี่คือการคำนวณจากสมมติฐานที่ระบุไว้ ไม่ใช่ใบแจ้งหนี้จริง ด้านล่างมีสูตรให้ใส่ตัวเลขของคุณเอง ถ้าต้องการแบบฟอร์มเร็ว ๆ ใช้[ตัวประเมินค่าใช้จ่ายเอเจนต์](/th/apps/agent-cost-estimator/)

## ทำไมบิลโตเร็วกว่าจำนวนขั้น

API ไม่ได้จำให้คุณ ในแต่ละขั้น [เอเจนต์](@guide:agents)จะส่งคำสั่งระบบ นิยามเครื่องมือ และการเรียกเครื่องมือกับผลลัพธ์ก่อนหน้าทั้งหมดซ้ำ ขั้นที่ 20 ต้องจ่ายค่าทุกอย่างจาก 19 ขั้นก่อนหน้า

ให้ `S` เป็นส่วนคงที่ `H` เป็นสิ่งที่แต่ละขั้นเพิ่มเข้าประวัติ และ `n` เป็นจำนวนขั้น token ขาเข้ารวมคือ

```text
n × S + H × n × (n − 1) / 2
```

พจน์ที่สองโตตามกำลังสอง เมื่อ `S` = 6,000 และ `H` = 2,500: 5 ขั้นอ่าน 55,000 token 20 ขั้นอ่าน 595,000 และ 40 ขั้นอ่าน 2,190,000 การเพิ่มขั้นเป็นสองเท่าจาก 20 เป็น 40 ทำให้ขาเข้าเพิ่มราว 3.7 เท่า

## สมมติฐาน

| การตั้งค่า | ค่า | หาตัวเลขจริงของคุณจากไหน |
| --- | --- | --- |
| system prompt และเครื่องมือ | 6,000 token | [การนับ token](https://platform.claude.com/docs/en/build-with-claude/token-counting)ก่อนส่ง |
| ผลลัพธ์เครื่องมือต่อขั้น | 2,000 token | การนับ token หรือส่วนที่ขาเข้ารวมเพิ่มขึ้นระหว่างขั้น ลบด้วยขาออกก่อนหน้า |
| ขาออกต่อขั้น | 500 token | ฟิลด์ `usage` |
| แคช | เขียนแบบ 5 นาที ทุกขั้นห่างกันไม่เกิน 5 นาที | ฟิลด์อ่านและเขียนแคชใน `usage` |

นิยามเครื่องมือก็นับเป็น token ขาเข้า หน้าราคายังระบุ system prompt สำหรับการใช้เครื่องมือที่ API เติมให้ เช่น 286 token บน Sonnet 5.5 กับ `auto` เรานับรวมไว้ใน 6,000 แล้ว

## ราคาที่ใช้

หน่วย USD ต่อล้าน token จาก[หน้าราคาของ Anthropic](https://platform.claude.com/docs/en/about-claude/pricing) ณ 2026-12-06

| โมเดล | ขาเข้า | เขียนแคช 5 นาที | อ่านแคช | ขาออก |
| --- | --- | --- | --- | --- |
| Claude Haiku 5.5 (พรอมต์ไม่เกิน 100,000 token) | 0.10 | 0.125 | 0.01 | 0.50 |
| Claude Sonnet 5.5 | 2 | 2.50 | 0.10 | 10 |
| Claude Opus 5.5 | 4 | 5 | 0.20 | 20 |

การอ่านแคชคิด 0.05 เท่าของราคาขาเข้าบน Sonnet 5.5 และ Opus 5.5 และ 0.1 เท่าบน Haiku 5.5 ตามที่หน้าราคาระบุ Haiku 5.5 มีราคาขั้นที่สูงกว่าสำหรับพรอมต์เกิน 100,000 token (ขาเข้า 0.50 ดอลลาร์ ขาออก 2.50 ดอลลาร์) การรันเอเจนต์ยาว ๆ ข้ามเส้นนี้ได้ง่าย

## ลองคำนวณ

บันทึกเป็น `agent_cost.py` แก้ `SYSTEM`, `PER_STEP`, `OUT` และจำนวนขั้นในลูป `(5, 20, 40)` แล้วรัน `python3 agent_cost.py`

```python
PRICES = {  # USD per 1M tokens: input, 5-minute cache write, cache read, output
    "Claude Haiku 5.5": (0.10, 0.125, 0.01, 0.50),
    "Claude Sonnet 5.5": (2.00, 2.50, 0.10, 10.00),
    "Claude Opus 5.5": (4.00, 5.00, 0.20, 20.00),
}

SYSTEM, PER_STEP, OUT = 6000, 2000, 500

def run(model, steps, system=SYSTEM, per_step=PER_STEP, out=OUT, cache=False):
    price_in, price_write, price_read, price_out = PRICES[model]
    total = tokens_in = 0
    history = 0
    for step in range(steps):
        prompt = system + history
        tokens_in += prompt
        if not cache:
            total += prompt * price_in
        else:
            new = prompt if step == 0 else per_step + out
            total += new * price_write + (prompt - new) * price_read
        total += out * price_out
        history += out + per_step
    return total / 1_000_000, tokens_in

for model in PRICES:
    for steps in (5, 20, 40):
        plain, tokens = run(model, steps)
        cached, _ = run(model, steps, cache=True)
        if model == "Claude Haiku 5.5" and SYSTEM + (steps - 1) * (PER_STEP + OUT) > 100_000:
            print(f"{model:18} {steps:2} steps: prompt passes 100k tokens, higher Haiku tier applies")
            continue
        print(f"{model:18} {steps:2} steps: {tokens:>9,} input tokens  no cache ${plain:.4f}  cache ${cached:.4f}")
```

ผลที่เราได้ หน่วย USD ต่อการรันหนึ่งครั้ง

| โมเดล | 5 ขั้น | 20 ขั้น | 40 ขั้น |
| --- | --- | --- | --- |
| Haiku 5.5 ไม่ใช้แคช / ใช้แคช | 0.0067 / 0.0036 | 0.0645 / 0.0171 | เกิน 100,000 token คิดอีกขั้นราคา |
| Sonnet 5.5 ไม่ใช้แคช / ใช้แคช | 0.135 / 0.069 | 1.290 / 0.288 | 4.580 / 0.667 |
| Opus 5.5 ไม่ใช้แคช / ใช้แคช | 0.270 / 0.138 | 2.580 / 0.576 | 9.160 / 1.335 |

บน Sonnet 5.5 ที่ 40 ขั้น การใช้แคชถูกกว่าเกือบ 7 เท่า ที่ 5 ขั้นถูกกว่าเพียงราว 2 เท่า เพราะมีให้อ่านกลับน้อย

## วิธีลดต้นทุน เรียงตามลำดับ

1. **จำกัดจำนวนขั้น** ใส่ `max_steps` ในลูป ช่วยหยุดเอเจนต์ที่ติดค้าง
2. **เปิด [prompt caching](@guide:caching)** รักษาส่วนต้นของพรอมต์ให้ไม่เปลี่ยน แค่ timestamp บนสุดของคำสั่งก็ทำให้แคชพังได้ ดูความยาวขั้นต่ำและอายุแคชใน[เอกสาร](https://platform.claude.com/docs/en/build-with-claude/prompt-caching)
3. **ตัดผลลัพธ์เครื่องมือ** ส่งกลับ 20 บรรทัดที่เกี่ยวข้อง ไม่ใช่ทั้งไฟล์ `H` อยู่ในพจน์กำลังสอง
4. **สรุปประวัติเก่า** เมื่อ [context window](@guide:context) ใกล้เต็ม และยอมรับว่าหลังจากนั้นแคชจะถูกเขียนใหม่
5. **เลือกโมเดลให้ตรงงาน** งานจำแนกหรือดึงข้อมูลอาจใช้โมเดลถูกกว่าได้ เมื่อวัดคุณภาพแล้ว ดูการเลือกโมเดล

ตรวจข้อ 3 ด้วยสูตรแบบเร็ว ๆ การลดผลลัพธ์เครื่องมือจาก 2,000 เหลือ 500 token ที่ 20 ขั้น ทำให้ขาเข้าลดจาก 595,000 เป็น 310,000 เกือบครึ่ง

## วัดก่อนเชื่อ

ทุกการตอบกลับของ API มีฟิลด์ `usage` บันทึกต่อการรันแต่ละครั้ง ได้แก่ จำนวนขั้น token ขาเข้า การเขียนแคช การอ่านแคช และ token ขาออก ถ้าการอ่านแคชเป็นศูนย์ตั้งแต่ขั้นที่สองเป็นต้นไป แปลว่าแคชไม่ทำงาน

เทียบค่าประเมินกับล็อกหลังรันจริง 20 ถึง 50 ครั้ง การกระจายสำคัญกว่าค่าเฉลี่ย การรัน 60 ขั้นเพียงไม่กี่ครั้งอาจเป็นส่วนใหญ่ของบิล

## เจาะลึก

โมเดลนี้ละบางอย่างไว้ การเขียนแคชแบบ 1 ชั่วโมงแพงกว่า เครื่องมือฝั่งเซิร์ฟเวอร์มีค่าธรรมเนียมเพิ่ม (หน้าราคาระบุการค้นเว็บ 10 ดอลลาร์ต่อ 1,000 ครั้ง บวกค่า token) การลองใหม่หลังเกิดข้อผิดพลาด และ [thinking tokens](https://platform.claude.com/docs/en/build-with-claude/thinking) ซึ่งเปิดเป็นค่าเริ่มต้นในสามโมเดลนี้และคิดเงินเป็นขาออก (token ขาออก 500 ต่อขั้นต้องรวมส่วนนี้แล้ว) ถ้าช่วงห่างระหว่างขั้นเกินอายุแคช คุณต้องจ่ายค่าเขียนอีกครั้ง

อ่านต่อ: [token คืออะไร](@guide:tokens), [คุณต้องใช้เอเจนต์ไหม](@guide:agents) และ[เครื่องคำนวณ prompt caching](/th/apps/prompt-caching-calculator/)

## คำถามที่พบบ่อย

### เอเจนต์ในแอปแบบสมัครสมาชิกคิดค่าใช้จ่ายแบบเดียวกันไหม

ไม่ บทความนี้คิดราคาของ API แบบจ่ายตาม token แพ็กเกจสมาชิกมีเพดานและกฎของตัวเอง

### ขาเข้ากับขาออก อะไรสำคัญกว่า

บนโมเดลข้างต้น ราคาต่อ token ของขาออกเป็น 5 เท่าของขาเข้า แต่เอเจนต์หลายขั้นอ่านเยอะมาก ในการรัน Sonnet 20 ขั้นแบบไม่ใช้แคช ขาเข้าคือ 1.19 ดอลลาร์ และขาออก 0.10 ดอลลาร์

### แคชทำให้คำตอบแย่ลงไหม

แคชนำข้อความพรอมต์ที่ประมวลผลแล้วมาใช้ซ้ำ และไม่เปลี่ยนสิ่งที่คุณส่ง หน้าที่ของคุณคือรักษาส่วนต้นให้เหมือนเดิมทุกตัวอักษร

### จะเลี่ยงบิลที่ไม่คาดคิดได้อย่างไร

ตั้งเพดานจำนวนขั้นและ token ในโค้ด ตั้งวงเงินใช้จ่ายในคอนโซล API และแจ้งเตือนเมื่อการรันครั้งใดเกินเกณฑ์ที่คุณเลือก
