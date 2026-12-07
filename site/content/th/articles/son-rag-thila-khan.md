---
id: rag-hands-on-tutorial
title: สอนทำ RAG ทีละขั้น: ให้ AI ตอบจากคู่มือของคุณ
description: สอนทำ RAG ทีละขั้น แบ่งคู่มือพนักงานเป็นชิ้นเล็ก ฝังและค้นคืน แล้วให้ AI ตอบคำถามจากเอกสารของคุณเองพร้อมบอกแหล่งที่มาของคำตอบ
date: 2026-12-28
publish_at: 2026-12-28T02:00
order: 111
category: agents-tools
tags: สอนทำ RAG|embedding|ฐานความรู้
tagkeys: rag-tutorial|embeddings|knowledge-base
flow: รวบรวมเอกสาร>แบ่งเป็นชิ้น>ฝังและจัดเก็บ>ค้นชิ้นที่ตรงสุด>ตอบพร้อมแหล่งที่มา
glance: แนวคิดหลัก=ค้นก่อน แล้วค่อยตอบ|ส่วนยากสุด=ชิ้นข้อความดีและเอกสารสะอาด|ตรวจความปลอดภัย=อ้างอิงและตรวจแหล่งที่มา
anchors: สอนทำ RAG|สอน RAG ทีละขั้น|สร้างระบบ RAG|วิธีทำ RAG|retrieval-augmented generation คือ
sources: Lewis et al., Retrieval-Augmented Generation for Knowledge-Intensive NLP Tasks (arXiv)|https://arxiv.org/abs/2005.11401;;Anthropic: Introducing Contextual Retrieval|https://www.anthropic.com/news/contextual-retrieval;;OpenAI API docs: vector embeddings|https://developers.openai.com/api/docs/guides/embeddings;;Anthropic: prompting best practices|https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices
code_test: run
code_data: handbook.md
related: rag, context, embeddings, mcp-server-tutorial, hallucination
level: ระดับกลาง
verified: 2026-12-02
value: สคริปต์แบ่งชิ้นและค้นคืนที่รันได้โดยไม่ต้องติดตั้งอะไร พร้อมชุดทดสอบ recall@k ตารางตัดสินใจเรื่องการแบ่งชิ้นและการค้นคืน และจุดอ่อนด้านความปลอดภัย (prompt injection การควบคุมสิทธิ์) ที่บทสอนส่วนใหญ่ข้ามไป
format: mini-project
opening: quote-from-docs
approved: 2026-12-05 owner standing rule 2026-12-04: web articles publish when QA passes; translation reviewed by a separate AI agent (owner decision 2026-12-05 relayed by coordinating session: no native review)
---

บทความวิจัยที่ตั้งชื่อ RAG โดย [Lewis และคณะ](https://arxiv.org/abs/2005.11401) จับคู่โมเดลสร้างข้อความที่ฝึกไว้แล้วเข้ากับหน่วยความจำเอกสารที่ค้นได้ โมเดลจึงเปิดหาข้อมูลได้ แทนที่จะพึ่งแต่สิ่งที่จำไว้ (เป็นการถอดความบทคัดย่อของบทความโดยเรา)

นั่นคือแนวคิดทั้งหมดของ retrieval-augmented generation และคุณสร้างเวอร์ชันจิ๋วที่ใช้งานได้ในเวลาไม่ถึงหนึ่งชั่วโมง **บทสอน RAG ทีละขั้น** นี้เป็นมินิโปรเจกต์ มีห้าหมุดหมาย แต่ละหมุดมีผลลัพธ์ให้ตรวจได้

ถ้าอยากเข้าใจแนวคิดก่อน อ่าน [คำอธิบาย RAG สำหรับมือใหม่](@guide:rag) ของเรา

## คุณจะสร้างอะไร และต้องใช้อะไร

คุณจะสร้างผู้ช่วยตัวเล็ก ๆ ที่ตอบคำถามเกี่ยวกับคู่มือพนักงานและอ้างอิงหัวข้อที่ใช้ มีสองช่วง คือ **การทำดัชนี** (แบ่งเอกสารเป็นชิ้น แปลงแต่ละชิ้นเป็นลายนิ้วมือตัวเลขที่เรียกว่า embedding แล้วเก็บไว้) และ **การตอบ** (ฝังคำถาม หาชิ้นที่ใกล้เคียงที่สุด วางลงในพรอมต์ แล้วสั่งโมเดลให้ตอบจากชิ้นเหล่านั้นเท่านั้น)

สิ่งที่ต้องมีคือ Python 3 (ใช้แค่ไลบรารีมาตรฐาน) โปรแกรมแก้ไขข้อความ และจะมีผู้ช่วยแชตไว้วางพรอมต์สุดท้ายด้วยก็ได้ ใช้เวลา 30 ถึง 60 นาที ขั้นตอน embedding ในโปรเจกต์นี้เป็นตัวแทนแบบของเล่นชนิด bag-of-words ทุกอย่างจึงรันแบบออฟไลน์ได้ หมุดหมายที่ 5 แสดงจุดที่เสียบโมเดล embedding จริง ถ้าคุณยังไม่แน่ใจว่า RAG เป็นเครื่องมือที่ใช่ ดูหมายเหตุ "ใช้ไม่ได้เมื่อ" ใกล้ท้ายบทความ

ทุกอย่างด้านล่างเรารันเองในสภาพแวดล้อม Python 3 เมื่อ 2026-12-02 ผลลัพธ์ที่แสดงคือสิ่งที่เราสังเกตได้จากไฟล์ตัวอย่างเล็ก ๆ ไม่ใช่คำกล่าวอ้างเกี่ยวกับเอกสารของคุณ

## หมุดหมาย

### หมุดหมายที่ 1: สร้างไฟล์ต้นฉบับขนาดเล็กและสะอาด

บันทึกเนื้อหานี้เป็น `handbook.md` นี่คือคู่มือตัวอย่างที่แต่งขึ้นเพื่อบทสอนนี้ (เขียนเป็นภาษาอังกฤษ เพราะโค้ดด้านล่างตัดคำเฉพาะตัวอักษรละตินและตัวเลข)

```text
# Annual leave
Full-time staff get 25 days of paid annual leave per year. Request leave in the HR portal at least 14 days before the first day off. Leave of more than 10 days in a row needs written approval from your department head.

# Remote work
Staff may work from home up to 3 days per week. Core hours are 10:00 to 15:00 local time. Agree your home days with your manager each quarter.

# Expenses
Submit expense claims within 30 days of purchase, with a receipt. Purchases above 200 euros need approval from your manager before you buy. Meals while travelling are reimbursed up to 40 euros per day.

# Security
Use the company password manager. Report a lost laptop to the IT desk within 2 hours. Never paste customer data into public AI tools.
```

ผลที่คาดไว้: ไฟล์ที่มีสี่หัวข้อ สำหรับเอกสารของคุณเอง ให้เก็บหัวข้อไว้ (หัวข้อมีความหมาย) ลบของซ้ำและเวอร์ชันเก่า แปลงไฟล์สแกนเป็นข้อความจริงด้วย OCR และจดชื่อไฟล์ หัวข้อ และวันที่ไว้สำหรับอ้างอิง ตรวจเรื่องความลับก่อน ดู [การใช้ AI อย่างปลอดภัย](@guide:safety)

### หมุดหมายที่ 2: แบ่งชิ้นตามหัวข้อ

บันทึกโค้ดนี้เป็น `rag.py` โดยจะแยกตามหัวข้อ markdown แล้วแบ่งเป็นช่วงคำที่ซ้อนกัน และเก็บหัวข้อไว้เป็นข้อมูลกำกับ

```python
import math, re
from collections import Counter

def chunk(text, max_words=120, overlap=20):
    out = []
    for section in re.split(r"\n(?=#{1,3} )", text):
        title = section.splitlines()[0].lstrip("# ").strip() if section.strip() else ""
        words = section.split()
        for i in range(0, max(len(words), 1), max_words - overlap):
            piece = " ".join(words[i:i + max_words])
            if piece:
                out.append({"heading": title, "text": piece})
            if i + max_words >= len(words):
                break
    return out

def embed(texts):  # TODO: swap for a real embedding model
    return [Counter(re.findall(r"[a-z0-9]+", t.lower())) for t in texts]

def cosine(a, b):
    dot = sum(a[w] * b[w] for w in a if w in b)
    na = math.sqrt(sum(v * v for v in a.values()))
    nb = math.sqrt(sum(v * v for v in b.values()))
    return dot / (na * nb) if na and nb else 0.0

def search(question, chunks, vectors, k=3):
    q = embed([question])[0]
    return sorted(range(len(chunks)), key=lambda i: cosine(q, vectors[i]), reverse=True)[:k]

def recall_at_k(tests, chunks, vectors, k=3):
    """tests = [(question, expected_heading), ...]"""
    hits = sum(any(chunks[i]["heading"] == want for i in search(q, chunks, vectors, k))
               for q, want in tests)
    return hits / len(tests)
```

เพิ่มส่วนนี้ที่ท้ายไฟล์ แล้วรัน `python3 rag.py`

```python
chunks = chunk(open("handbook.md").read())
vectors = embed([c["text"] for c in chunks])
print(len(chunks), "chunks:", [c["heading"] for c in chunks])
```

ผลที่คาดไว้ (ตามที่เราเห็น): `4 chunks: ['Annual leave', 'Remote work', 'Expenses', 'Security']` แต่ละหัวข้อสั้นกว่า 120 คำ จึงได้หัวข้อละหนึ่งชิ้น ถ้าหัวข้อยาว คุณจะเห็นหลายชิ้นต่อหนึ่งหัวข้อ

### หมุดหมายที่ 3: ค้นหาและอ่านผลอันดับหนึ่ง

ต่อท้ายไฟล์ด้วยโค้ดนี้

```python
q = "How many days can I work from home?"
for i in search(q, chunks, vectors, 2):
    print("[%s] %s" % (chunks[i]["heading"], chunks[i]["text"]))
```

ผลที่คาดไว้ (ตามที่เราเห็น): บรรทัดแรกขึ้นต้นด้วย `[Remote work]` และมีข้อความ "up to 3 days per week" ผลอันดับสองคือ `[Annual leave]` ซึ่งเตือนใจว่าอันดับ 2 มักเป็นสัญญาณรบกวน

### หมุดหมายที่ 4: ทดสอบแบบคนช่างสงสัย

การค้นคืนคือจุดที่ระบบ RAG ส่วนใหญ่พลาด จึงต้องวัดผลก่อนไปแตะพรอมต์ เพิ่มคำถามที่รู้หัวข้อต้นทางอยู่แล้ว

```python
tests = [
    ("How many days of annual leave do I get?", "Annual leave"),
    ("How far ahead must I request holiday?", "Annual leave"),
    ("How many days can I work from home?", "Remote work"),
    ("What is the limit for meals on a business trip?", "Expenses"),
    ("Who do I tell if I lose my laptop?", "Security"),
]
print("recall@1", recall_at_k(tests, chunks, vectors, 1))
print("recall@3", recall_at_k(tests, chunks, vectors, 3))
```

ผลที่คาดไว้ (ตามที่เราเห็น): `recall@1 0.8` และ `recall@3 1.0` มีหนึ่งคำถามพลาดที่อันดับ 1 คือคำถามเรื่องค่าอาหารไปโผล่ที่ "Security" เพราะ embedding ของเล่นจับคู่คำที่ตรงกัน และคำว่า "meals" "business" กับ "trip" ไม่ปรากฏในข้อความ Expenses ซึ่งใช้คำว่า "travelling" ความพลาดนั้นคือบทเรียน ไม่ใช่บั๊กในสำเนาของคุณ

โมเดล embedding จริงจับความหมายได้และน่าจะรับมือได้ดีกว่า ให้วัดเพื่อหาคำตอบแทนการสันนิษฐาน ใช้คำถามจริง 15 ถึง 30 ข้อกับเอกสารของคุณ และรวมบางข้อที่ไม่มีคำตอบเลย ตรวจการค้นคืน ความซื่อตรงต่อข้อความ การปฏิเสธที่จะตอบ การอ้างอิง และวิธีอัปเดตดัชนีเมื่อนโยบายเปลี่ยน

### หมุดหมายที่ 5: ประกอบพรอมต์สำหรับตอบ

วางชิ้นอันดับต้น ๆ ลงในแม่แบบนี้แล้วส่งให้ผู้ช่วยแชตตัวใดก็ได้ [คู่มือเขียนพรอมต์](@guide:prompts) ของเราและคู่มือ prompt engineering อธิบายว่าทำไมจึงมีแต่ละส่วน เช่นเดียวกับ [แนวปฏิบัติการเขียนพรอมต์ของ Anthropic](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices)

```text
You are an assistant for our staff handbook. Answer the question using only the
excerpts below. If the answer is not in the excerpts, say "I could not find this
in the handbook." After each claim, cite the source in brackets with section name.

Excerpts:
[Remote work] Staff may work from home up to 3 days per week. ...

Question: How many days can I work from home?
```

ผลที่คาดไว้: คำตอบเช่น "Up to 3 days per week [Remote work]" จากนั้นถามเรื่องที่คู่มือไม่ได้พูดถึง เช่น นโยบายลาเลี้ยงดูบุตร ผลที่คาดคือประโยคปฏิเสธ ถ้าโมเดลตอบจากความจำ ให้เข้มคำสั่ง "ใช้เฉพาะข้อความที่คัดมา" ขึ้นอีก

ถ้าจะไปต่อ ให้แทน `embed` ด้วยการเรียกโมเดล embedding จริง ใช้โมเดลเดียวกันกับทั้งชิ้นข้อความและคำถาม จดชื่อโมเดลไว้ และถ้าเปลี่ยนโมเดลต้องฝังใหม่ทั้งหมด [คู่มือ embeddings ของ OpenAI](https://developers.openai.com/api/docs/guides/embeddings) เป็นเอกสารอ้างอิงที่อ่านง่ายแหล่งหนึ่ง

## เมื่อมันไม่ทำงาน

| อาการ | สาเหตุที่น่าจะเป็น | ลองทำ |
| --- | --- | --- |
| เอกสารถูก แต่ย่อหน้าผิด | ชิ้นใหญ่เกินไป | แบ่งชิ้นเล็กลงตามหัวข้อ |
| คำตอบขาดกลางความคิด | ชิ้นเล็กเกินและไม่มีส่วนซ้อน | เพิ่มส่วนซ้อน เก็บหัวข้อไว้ในชิ้น |
| พลาดรหัสและคำเฉพาะ | embedding ทำให้พร่า | เพิ่มการค้นด้วยคีย์เวิร์ด (hybrid) |
| ชิ้นที่ถูกอยู่อันดับ 6 | การจัดอันดับอ่อน | rerank หรือเพิ่มค่า k |
| โมเดลไม่สนข้อความที่คัดมา | พรอมต์ไม่มีขอบเขต | เพิ่ม "ใช้เฉพาะข้อความที่คัดมา" และประโยคปฏิเสธ |
| `FileNotFoundError` | อยู่ผิดโฟลเดอร์ | รันจากโฟลเดอร์ที่มี `handbook.md` |

เพิ่มการค้นแบบ hybrid หรือ rerank หลังจากเวอร์ชันพื้นฐานทำงานได้และคุณวัดความต่างได้แล้วเท่านั้น

## เจาะลึก: บริบทของชิ้น ความปลอดภัย ต้นทุน และข้อจำกัด

**บริบทที่หายไป** ชิ้นข้อความอาจสูญบริบทของเอกสารที่มันมาจาก บทความของ Anthropic เรื่อง [contextual retrieval](https://www.anthropic.com/news/contextual-retrieval) เพิ่มคำอธิบายสั้น ๆ ว่าชิ้นนั้นอยู่ตรงไหนก่อนทำดัชนี บทความรายงานว่าการเติมบริบทและผสมการค้นด้วยคีย์เวิร์ดกับ embedding ลดการค้นคืนที่ล้มเหลวในการทดสอบของ Anthropic เอง (เช่น จาก 5.7% เหลือ 2.9% สำหรับ 20 ชิ้นแรก และต่ำลงอีกเมื่อ rerank) ให้ถือว่าเป็นผลของบริษัทบนข้อมูลของเขาเอง แล้ววัดบนข้อมูลของคุณ

**ความปลอดภัย** ให้ถือว่าข้อความที่ค้นคืนมาไม่น่าไว้ใจ เอกสารอาจมีคำสั่งที่เล็งไปที่โมเดล (prompt injection) บังคับการควบคุมสิทธิ์ตอนค้นคืน เพื่อให้แต่ละคนได้เฉพาะชิ้นที่เขามีสิทธิ์อ่าน บันทึกว่าคำตอบแต่ละข้อใช้ชิ้นไหน

**ต้นทุนในรูปการคำนวณ** ต้นทุน embedding ประมาณ (token รวมของทุกชิ้น) x (ราคาต่อ token ของผู้ให้บริการ) จ่ายครั้งเดียว บวกการฝังใหม่เมื่อมีการเปลี่ยนแปลง นับ token ด้วย tokenizer (ดู [token](@guide:tokens)) และเช็กราคาปัจจุบัน ต้นทุนการตอบเพิ่มตาม k x ขนาดชิ้นต่อคำถาม และชิ้นข้อความกินพื้นที่ [context window](@guide:context)

**ข้อมูลสด** ถ้าอยากให้ผู้ช่วยดึงข้อมูลจากเครื่องมือแทนโฟลเดอร์คงที่ ดู [บทสอน MCP server](@guide:mcp-server-tutorial) ของเรา RAG ช่วยลด hallucination แต่ไม่ได้ขจัดหมด ดู [AI hallucination](@guide:hallucination)

**เมื่อคำแนะนำนี้ไม่เหมาะ:** ถ้าคู่มือทั้งเล่มใส่ใน context window ของโมเดลได้สบายและแทบไม่เปลี่ยน การวางทั้งเล่มลงไปอาจดีกว่าการสร้าง pipeline ถ้าต้องการคำตอบแบบมีโครงสร้างที่แน่นอน เช่น ยอดรวม การสืบค้นฐานข้อมูลเป็นเครื่องมือที่ดีกว่า

ทางเลือกแบบไม่เขียนโค้ด เช่น อัปโหลดไฟล์ให้ผู้ช่วยที่อิงแหล่งข้อมูล ใช้ทดลองส่วนตัวได้ แต่คุณควบคุมการแบ่งชิ้นและการค้นคืนได้น้อยกว่า ต้นทุนและขีดจำกัดต่างกันไป จึงควรเช็กราคา และดู [เครื่องมือ AI ฟรีที่ดีที่สุด](@guide:best-free-ai-tools) ของเรา

## เริ่มด้วยเช็กลิสต์

ก่อนนำไปใช้กับเอกสารจริง ไล่ดู [เช็กลิสต์เริ่มต้น RAG](@res:rag) ฟรีของเรา มันเปลี่ยนหมุดหมายข้างต้นเป็นแผนหน้าเดียวครอบคลุมเอกสาร การแบ่งชิ้น การทดสอบ และความปลอดภัย คุณจึงจับปัญหาได้บนกระดาษแทนที่จะเจอต่อหน้าเพื่อนร่วมงาน

## สรุปประเด็นสำคัญ

- RAG ค้นหาส่วนที่เกี่ยวข้องในเอกสารของคุณก่อน แล้วจึงให้โมเดลตอบจากส่วนนั้น
- ลำดับงานคือ เอกสารสะอาด แบ่งชิ้น embedding ค้นหา พรอมต์พร้อมการอ้างอิง และทดสอบ
- วัดการค้นคืนด้วยการทดสอบ recall ก่อนแก้พรอมต์
- สั่งโมเดลให้ตอบจากข้อความที่คัดมาเท่านั้น และให้บอกเมื่อหาไม่พบ
- ทดสอบด้วยคำถามที่ตอบไม่ได้ด้วย RAG ลด hallucination แต่ไม่ได้ขจัดหมด

## คำถามที่พบบ่อย

### อธิบาย RAG แบบง่าย ๆ คืออะไร

RAG ย่อมาจาก retrieval-augmented generation ระบบจะค้นเอกสารของคุณหาข้อความที่เกี่ยวข้องกับคำถามมากที่สุด แล้วส่งให้ AI เพื่อตอบจากข้อความนั้น แทนที่จะพึ่งแต่สิ่งที่เรียนมาตอนฝึก

### ต้องเขียนโค้ดเป็นไหมถึงจะสร้างระบบ RAG ได้

การทดลองครั้งแรกไม่จำเป็น ผู้ช่วยบางตัวให้อัปโหลดไฟล์แล้วถามคำถามพร้อมการอ้างอิง ถ้าอยากควบคุมการแบ่งชิ้น การค้นหา และต้นทุนมากขึ้น ขั้นต่อไปคือสคริปต์เล็ก ๆ หรือเวิร์กโฟลว์แบบ low-code

### RAG ต่างจาก fine-tuning อย่างไร

RAG ให้ข้อมูลสดใหม่แก่โมเดลตอนถาม และอัปเดตง่ายด้วยการเปลี่ยนเอกสาร ส่วน fine-tuning เปลี่ยนพฤติกรรมโมเดลผ่านการฝึกเพิ่ม เหมาะกับสไตล์หรือรูปแบบมากกว่าข้อเท็จจริงที่เปลี่ยนบ่อย

### ชิ้นข้อความควรใหญ่แค่ไหน

ไม่มีขนาดที่ดีที่สุดขนาดเดียว เริ่มจากชิ้นที่แต่ละชิ้นมีความคิดครบหนึ่งเรื่อง เช่น หนึ่งหัวข้อหรือสองสามย่อหน้า เพิ่มส่วนซ้อนเล็กน้อย แล้วทดสอบการค้นคืนด้วยคำถามจริงก่อนปรับ

### RAG ทำให้ AI เลิก hallucinate ได้ไหม

ลดความเสี่ยงได้เพราะโมเดลมีข้อความที่ถูกต้องอยู่ตรงหน้า แต่ไม่ได้ขจัดหมด การค้นคืนที่แย่ เอกสารที่ขาด หรือพรอมต์ที่อ่อนยังทำให้ได้คำตอบผิดได้ จึงควรกำหนดให้อ้างอิงและตรวจข้อกล่าวอ้างสำคัญ
