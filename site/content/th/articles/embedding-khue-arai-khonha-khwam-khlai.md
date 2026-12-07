---
id: embeddings
title: Embedding คืออะไร? ลองค้นหาความคล้ายขนาดจิ๋วที่รันได้
seo_title: Embedding คืออะไร? ตัวอย่างค้นหาความคล้าย
description: Embedding แปลงข้อความเป็นชุดตัวเลขเพื่อให้ซอฟต์แวร์เทียบความหมายได้ ดู cosine similarity ด้วย Python ล้วน จุดที่มันพลาด และวิธีทดสอบ
order: 215
category: basics
tags: embedding|ค้นหาเชิงความหมาย|AI ทำงานอย่างไร
tagkeys: embeddings|semantic-search|how-ai-works
flow: ข้อความ>โมเดล embedding>เวกเตอร์>เปรียบเทียบเวกเตอร์>ผลลัพธ์เรียงอันดับ
glance: Embedding=ชุดตัวเลข|เปรียบเทียบด้วย=cosine similarity|กฎ=ใช้โมเดลเดียวกันกับทุกเวกเตอร์
anchors: embedding คืออะไร|อธิบาย embedding|ตัวอย่าง cosine similarity|ค้นหาเชิงความหมายสำหรับมือใหม่
sources: Google ML Crash Course: embedding space|https://developers.google.com/machine-learning/crash-course/embeddings/embedding-space;;OpenAI API docs: vector embeddings|https://developers.openai.com/api/docs/guides/embeddings;;Claude docs: embeddings|https://platform.claude.com/docs/en/build-with-claude/embeddings;;Sentence Transformers: semantic search|https://www.sbert.net/examples/sentence_transformer/applications/semantic-search/README.html;;Sentence Transformers: pretrained models|https://www.sbert.net/docs/sentence_transformer/pretrained_models.html
related: llm-explained, tokens, rag, rag-hands-on-tutorial
level: ผู้เริ่มต้น
value: การทดลองที่รันได้ซึ่งเทียบเวกเตอร์แบบความหมายกับเวกเตอร์จากการสะกดล้วน แสดงว่าทำไมคำซ้ำกันไม่เท่ากับความหมายตรงกัน พร้อมวิธีทดสอบโมเดลจริง
format: experiment
opening: definition-contrast
date: 2027-02-04
publish_at: 2027-02-04T02:00
verified: 2026-12-05
code_test: run
approved: 2026-12-05 owner standing rule 2026-12-04: web articles publish when QA passes; translation reviewed by a separate AI agent (owner decision 2026-12-05 relayed by coordinating session: no native review)
---

**Embedding** คือชุดตัวเลขที่ใช้แทนข้อความชิ้นหนึ่ง (หรือรูปภาพ หรือสิ่งอื่น) สร้างโดยโมเดล เพื่อให้สิ่งที่มีความหมายเกี่ยวข้องกันได้ชุดตัวเลขที่อยู่ใกล้กัน มันไม่ใช่บทสรุป และไม่ใช่ตัวคำเอง คุณเปรียบเทียบสองชุดด้วยเลขคณิตเล็กน้อย แล้วคะแนนจะบอกว่าโมเดลเห็นว่ามันเกี่ยวข้องกันเพียงใด นี่คือเครื่องยนต์เบื้องหลังการค้นหาตามความหมาย

ความต่างจากการค้นหาแบบทั่วไปคือหัวใจของเรื่อง การค้นหาด้วยคำสำคัญถามว่า "ข้อความเหล่านี้มีคำร่วมกันไหม" การค้นหาด้วย embedding ถามว่า "โมเดลวางข้อความเหล่านี้ไว้ใกล้กันไหม" ประโยค "I cannot log in" กับ "Reset your password" ไม่มีคำที่มีความหมายร่วมกันเลย แต่คนมองปราดเดียวก็เห็นความเชื่อมโยง

## แผนที่ ในภาษาง่าย ๆ

ลองนึกว่าคุณปักประโยคลงบนแผนที่ ประโยคเรื่องรหัสผ่านรวมกลุ่มอยู่มุมหนึ่ง ประโยคเรื่องการคืนเงินอยู่อีกมุม embedding คือพิกัดของหมุด แผนที่จริงมีสองพิกัด ส่วน embedding มีมากกว่านั้นมาก มักเป็นหลักร้อยหรือหลักพัน

[Machine Learning Crash Course ของ Google](https://developers.google.com/machine-learning/crash-course/embeddings/embedding-space) อธิบายว่า embedding คือเวกเตอร์ในปริภูมิ embedding ซึ่งระยะห่างระหว่างสองสิ่งอ่านได้ว่าเป็นความคล้ายกันโดยเปรียบเทียบ และยังเตือนว่ามิติเดี่ยว ๆ แทบไม่เคยเข้าใจได้ง่ายเหมือนป้ายอย่าง "dessertness" (ความเป็นของหวาน) ดังนั้นอย่าคาดว่าตำแหน่งที่ 17 จะหมายถึง "เงิน"

โมเดล embedding เป็นญาติกับ [โมเดลภาษาขนาดใหญ่ (LLM)](@guide:llm-explained) แต่ผลลัพธ์ต่างกัน โมเดลแชตเขียนข้อความ ส่วนโมเดล embedding คืนตัวเลข ทั้งคู่อ่านข้อความเป็น [token](@guide:tokens) ก่อน

## คนใช้มันทำอะไร

[คู่มือ embeddings ของ OpenAI](https://developers.openai.com/api/docs/guides/embeddings) ระบุการใช้งานไว้ เช่น

| การใช้งาน | คำถามที่ตอบ |
| --- | --- |
| ค้นหา | ข้อความใดเกี่ยวข้องกับคำค้นของฉันมากที่สุด |
| จัดกลุ่ม | ข้อความใดรวมเป็นกลุ่มกัน |
| แนะนำ | มีอะไรอีกที่คล้ายสิ่งนี้ |
| ตรวจจับความผิดปกติ | สิ่งใดไม่เหมือนสิ่งอื่น |
| จำแนกประเภท | ข้อความนี้ใกล้ป้ายใดมากที่สุด |

ทั้งห้าข้อคือท่าเดียวกัน เปลี่ยนสิ่งต่าง ๆ เป็นเวกเตอร์ แล้วเปรียบเทียบระยะห่าง

## Cosine similarity อธิบายครั้งเดียว

คะแนนที่ใช้กันทั่วไปคือ **cosine similarity** คือลูกศรสองดอกชี้ไปทางเดียวกันแค่ไหน คูณตำแหน่งที่ตรงกัน รวมผล แล้วหารด้วยความยาวทั้งสอง ทิศเดียวกันได้ 1 ตั้งฉากกันได้ 0 ความยาวถูกมองข้าม ดังนั้น `[1, 2]` กับ `[10, 20]` ได้คะแนน 1

ตัวอย่างคำนวณแบบสองตำแหน่ง ให้ `a = [3, 4]` และ `b = [4, 3]` ผลคูณของตำแหน่งที่ตรงกันคือ 12 และ 12 รวมเป็น 24 ลูกศรแต่ละดอกยาว 5 คะแนนจึงเป็น 24 หารด้วย 25 หรือ 0.96

OpenAI แนะนำให้ใช้ cosine similarity กับ embedding ของตน และระบุว่ามันถูกปรับให้ยาว 1 แล้ว การทำ dot product ธรรมดาจึงได้ค่าเท่ากัน [เอกสารของ Claude](https://platform.claude.com/docs/en/build-with-claude/embeddings) กล่าวแบบเดียวกันเกี่ยวกับ embedding ของ Voyage AI และระบุว่า Anthropic ไม่มีโมเดล embedding ของตัวเอง

## การทดลอง: ความหมายปะทะการสะกด

นี่คือการค้นหาขนาดจิ๋วที่รันได้ด้วย Python อย่างเดียว มีสองส่วน

- **เวกเตอร์แบบความหมาย** ที่ผมกำหนดด้วยมือ มีสามตำแหน่งพร้อมป้ายชื่อ ไม่มีโมเดลใดสร้างขึ้น ใช้แสดงว่าโมเดล embedding ที่ดีมีเป้าหมายจะทำอะไร
- **เวกเตอร์จากการสะกดล้วน** ที่คำนวณจากข้อความ คือจำนวนชิ้นตัวอักษรสามตัว เป็นการคำนวณจริง และมันไม่รู้อะไรเกี่ยวกับความหมาย

บันทึกเป็น `embed_demo.py` แล้วรัน `python3 embed_demo.py`

```python
from math import sqrt

# Hand-made teaching vectors, NOT output of any model. Real embeddings are
# produced by a model, are much longer, and their positions have no labels.
# Positions here: [account access, payment, delivery]
DOCS = {
    "Reset your password from the sign-in page.": [0.9, 0.1, 0.0],
    "Refunds go back to the card you paid with.": [0.1, 0.9, 0.2],
    "Parcels can be tracked with your order code.": [0.0, 0.2, 0.9],
}
QUERIES = {
    "I cannot log in": [0.8, 0.0, 0.1],
    "Where is my package?": [0.1, 0.1, 0.8],
    "I want my money back": [0.0, 0.8, 0.1],
}


def cosine(a, b):
    dot = sum(x * y for x, y in zip(a, b))
    return dot / (sqrt(sum(x * x for x in a)) * sqrt(sum(y * y for y in b)))


def search(vector, index):
    return sorted(((cosine(vector, v), text) for text, v in index.items()), reverse=True)


def trigrams(text):
    """Spelling-only vector: counts of 3-character pieces."""
    t = f"  {text.lower()}  "
    counts = {}
    for i in range(len(t) - 2):
        counts[t[i:i + 3]] = counts.get(t[i:i + 3], 0) + 1
    return counts


def sparse_cosine(a, b):
    keys = sorted(set(a) | set(b))
    return cosine([a.get(k, 0) for k in keys], [b.get(k, 0) for k in keys])


print("meaning-style vectors (hand-made):")
for query, vector in QUERIES.items():
    score, best = search(vector, DOCS)[0]
    print(f"  {query!r} -> {best!r} ({score:.2f})")

print("spelling-only vectors (computed):")
for query in QUERIES:
    ranked = sorted(((sparse_cosine(trigrams(query), trigrams(d)), d) for d in DOCS), reverse=True)
    print(f"  {query!r} -> {ranked[0][1]!r} ({ranked[0][0]:.2f})")

assert round(cosine([1, 0], [0, 1]), 6) == 0
assert round(cosine([1, 2], [10, 20]), 6) == 1
assert search(QUERIES["I cannot log in"], DOCS)[0][1].startswith("Reset")
assert search(QUERIES["Where is my package?"], DOCS)[0][1].startswith("Parcels")
assert search(QUERIES["I want my money back"], DOCS)[0][1].startswith("Refunds")
```

ผลที่พิมพ์ออกมาคือ

```text
meaning-style vectors (hand-made):
  'I cannot log in' -> 'Reset your password from the sign-in page.' (0.99)
  'Where is my package?' -> 'Parcels can be tracked with your order code.' (0.99)
  'I want my money back' -> 'Refunds go back to the card you paid with.' (0.99)
spelling-only vectors (computed):
  'I cannot log in' -> 'Parcels can be tracked with your order code.' (0.07)
  'Where is my package?' -> 'Reset your password from the sign-in page.' (0.09)
  'I want my money back' -> 'Refunds go back to the card you paid with.' (0.13)
```

## ผลลัพธ์บอกอะไร

บล็อกแรกสำเร็จเพราะผมเขียนคำตอบลงในตัวเลขเอง นั่นไม่ใช่หลักฐานเกี่ยวกับโมเดลใด มันแสดงแค่กลไก คือเมื่อข้อความที่เกี่ยวข้องกันมีเวกเตอร์อยู่ใกล้กัน การค้นหาก็คือการเรียงตามคะแนน

บล็อกที่สองคือบทเรียนจริง เมื่อใช้การสะกดอย่างเดียว คำค้นทั้งสามเลือกประโยคผิดหมด ด้วยคะแนนเกือบเป็นศูนย์ คู่ที่ควรอยู่ด้วยกันมีชิ้นสามตัวอักษรร่วมกันน้อยมาก การปิดช่องว่างนี้คืองานของโมเดล embedding ที่ผ่านการฝึก มันเรียนรู้จากข้อความจำนวนมากว่าสำนวนใดไปด้วยกัน คุณจึงไม่ต้องติดป้ายตำแหน่งเอง

สังเกตด้วยว่าการค้นหาทุกครั้งคืนอะไรบางอย่างเสมอ แม้คะแนน 0.07 ก็ยังให้ "ผลที่ตรงที่สุด" ระบบที่ไม่เคยบอกว่า "ไม่มีสิ่งที่เกี่ยวข้อง" จะแสดงเรื่องไร้สาระอย่างมั่นใจ ให้ตั้งคะแนนขั้นต่ำ และเลือกจากคำถามทดสอบของคุณเอง เพราะช่วงคะแนนของแต่ละโมเดลต่างกัน

## เปลี่ยนไปใช้โมเดลจริง

แทนเวกเตอร์ที่ทำมือด้วยการเรียกโมเดล ส่วนอื่น (`cosine` และ `search`) คงเดิม คุณมีทางเลือกกว้าง ๆ สองทาง

- **API ที่ให้บริการบนคลาวด์** คุณส่งข้อความและรับเวกเตอร์กลับ ตรวจเงื่อนไขเรื่องข้อมูลและค่าบริการปัจจุบันของผู้ให้บริการก่อนส่งสิ่งที่เป็นส่วนตัว
- **ไลบรารีในเครื่อง** เช่น Sentence Transformers [หน้าการค้นหาเชิงความหมาย](https://www.sbert.net/examples/sentence_transformer/applications/semantic-search/README.html) ของมันอธิบายวิธีทำ embedding ให้คลังข้อความและคำค้นลงในปริภูมิเดียวกัน ต้องดาวน์โหลดไฟล์โมเดลหนึ่งครั้ง และคุณภาพแตกต่างกันไป

สำหรับภาษาอื่นนอกจากอังกฤษ ให้มองหาโมเดลหลายภาษา [หน้าโมเดลที่ฝึกไว้แล้ว](https://www.sbert.net/docs/sentence_transformer/pretrained_models.html) แสดงบางรุ่นที่ครอบคลุมภาษาเวียดนามร่วมกับภาษาอื่นอีกมาก และแนะนำให้ทดสอบตัวเลือกกับงานของคุณเอง แทนการเชื่อตารางจัดอันดับ

มีกฎข้อหนึ่งที่ไม่ผ่อนปรน ให้ทำ embedding เอกสารและคำค้นด้วย **โมเดลเดียวกัน** เวกเตอร์จากคนละโมเดลอยู่บนคนละแผนที่ ถ้าเปลี่ยนโมเดล ต้องทำ embedding ใหม่ทั้งหมด

บางโมเดลต้องรู้ว่าข้อความเป็นคำค้นหรือเอกสาร [หน้าของ Sentence Transformers](https://www.sbert.net/examples/sentence_transformer/applications/semantic-search/README.html) เรียกการค้นจากคำถามสั้นไปหาข้อความยาวว่า "asymmetric" และมีเมธอดแยกสำหรับคำค้นกับเอกสาร พารามิเตอร์ `input_type` ของ Voyage ก็มีจุดประสงค์คล้ายกัน

## ทดสอบก่อนเชื่อ

เขียนคำค้นจริง 20 ข้อ และระบุว่าแต่ละข้อข้อความใดควรมาเป็นอันดับแรก รันการค้นหาแล้วนับว่าข้อความที่ถูกมาอันดับหนึ่งบ่อยแค่ไหน และติดสามอันดับแรกบ่อยแค่ไหน เพิ่มคำค้นบางข้อที่ไม่ควรตรงกับอะไรเลย แล้วเปรียบเทียบสองโมเดลด้วยรายการเดียวกัน นี่คือนิสัยเดียวกับ [การประเมินผลขนาดเล็ก](@guide:llm-eval) ทั่วไป

อ่านข้อที่พลาด สาเหตุที่พบบ่อยคือข้อความสั้นมาก ข้อความยาวที่ปนหลายหัวข้อ ศัพท์เฉพาะภายในองค์กร และรหัสที่ต้องตรงเป๊ะ สำหรับรหัสอย่าง `ERR-4012` ให้เพิ่มการค้นด้วยคำสำคัญแบบปกติควบคู่ไป

## มันอยู่ตรงไหนใน RAG

Retrieval-augmented generation (RAG) ใช้การค้นหาด้วย embedding หาข้อความที่เกี่ยวข้อง แล้วส่งให้โมเดลแชต หน้านี้หยุดที่ขั้นการค้นหา ถ้าต้องการทั้งกระบวนการ อ่าน [RAG สำหรับมือใหม่](@guide:rag) แล้วลงมือทำตาม [บทเรียน RAG ภาคปฏิบัติ](@guide:rag-hands-on-tutorial)

ถ้ายังไม่แน่ใจว่าต้องใช้การดึงข้อมูลหรือไม่ ให้เปรียบเทียบกับทางเลือกอื่นในเรื่องการเลือกระหว่างพรอมต์ RAG หรือ fine-tuning [เช็กลิสต์เริ่มต้น RAG](@res:rag) ช่วยวางแผนโปรเจกต์แรก

โปรเจกต์ embedding ที่มีประโยชน์หลายอย่างไม่ต้องใช้โมเดลแชตเลย เช่น จัดกลุ่มตั๋วงานซัพพอร์ต หาคำถามที่เกือบซ้ำกัน หรือแนะนำบทความที่เกี่ยวข้อง แต่ละอย่างให้ผลเป็นรายการที่คุณตรวจดูได้

## เจาะลึก

**ปรับความยาวครั้งเดียว** หารเวกเตอร์แต่ละตัวด้วยความยาวของมันตอนจัดเก็บ ภายหลัง cosine similarity จะเป็นแค่ dot product ซึ่งถูกกว่า

**จำนวนมิติกินหน่วยความจำ** คำนวณง่าย ๆ คือ 100,000 เวกเตอร์ คูณ 1,024 ตัวเลข คูณ 4 ไบต์ ได้ราว 410 เมกะไบต์ ยังไม่นับดัชนีใด ๆ เวกเตอร์ที่สั้นลงประหยัดพื้นที่ ให้วัดว่าเสียความแม่นยำไปเท่าใด ถ้าคุณตัดเวกเตอร์ของ OpenAI ให้สั้นเอง คู่มือบอกให้ปรับความยาวใหม่อีกครั้ง

**ค้นหาในขนาดใหญ่** การเทียบคำค้นกับเวกเตอร์ทุกตัวนั้นเรียบง่ายและแม่นตรง หน้า Sentence Transformers แนะนำวิธีนี้สำหรับคลังที่มีรายการได้ถึงราวหนึ่งล้าน เกินกว่านั้นให้ดูดัชนีแบบ approximate nearest neighbour ซึ่งแลกความแม่นยำเล็กน้อยกับความเร็ว

**คล้ายไม่ได้แปลว่าจริง** "The shop is open on Sunday" กับ "The shop is closed on Sunday" พูดเรื่องเดียวกันและอาจได้คะแนนใกล้กันมาก ความคล้ายไม่ใช่ความเห็นพ้องหรือการตรวจข้อเท็จจริง

**เวกเตอร์ที่เก็บไว้คือข้อมูล** ดูแลด้วยความระมัดระวังและกฎการเข้าถึงแบบเดียวกับข้อความต้นทาง

## ข้อจำกัดของหน้านี้

เวกเตอร์ที่กำหนดด้วยมือแสดงแค่เชิงเรขาคณิต ผมไม่ได้รันโมเดล embedding จริงในที่นี้ หน้านี้จึงไม่อ้างว่าโมเดลใดจะให้คะแนนประโยคของคุณอย่างไร รันรายการทดสอบของคุณเองก่อนจะพึ่งพาโมเดลใด

## สรุปประเด็นสำคัญ

- Embedding คือชุดตัวเลขที่จัดวางให้สิ่งที่เกี่ยวข้องกันอยู่ใกล้กัน
- Cosine similarity เปรียบเทียบทิศทาง ไม่ใช่ความยาว
- ใช้โมเดลเดียวสำหรับเอกสารและคำค้น
- การค้นหาทุกครั้งคืนผลอันดับหนึ่งเสมอ จึงต้องตั้งเกณฑ์และทดสอบ
- คล้ายกันไม่ได้แปลว่าถูกต้อง

## คำถามที่พบบ่อย

### Embedding เหมือนกับ token ไหม

ไม่เหมือน token คือชิ้นข้อความที่โมเดลอ่าน ส่วน embedding คือเวกเตอร์ที่อธิบายสิ่งหนึ่ง ซึ่งอาจเป็นทั้งประโยคหรือทั้งเอกสาร

### ต้องใช้ฐานข้อมูลเวกเตอร์ไหม

คลังขนาดเล็กไม่ต้อง รายการในหน่วยความจำกับฟังก์ชัน `search` ข้างต้นก็พอสำหรับการเรียนรู้และทดสอบ

### กู้ข้อความคืนจาก embedding ได้ไหม

Embedding ไม่ได้ออกแบบมาให้ถอดกลับ แต่อย่าถือว่ามันนิรนาม ให้ปกป้องเหมือนข้อความต้นฉบับ

### ทำไมผลที่ตรงที่สุดของฉันจึงผิด

มักเป็นเพราะชิ้นข้อความครอบคลุมหลายหัวข้อ โมเดลอ่อนในภาษาของคุณ หรือคำค้นใช้รหัสที่ต้องตรงเป๊ะ ให้ดูข้อที่พลาด และเพิ่มการค้นด้วยคำสำคัญในจุดที่คำต้องตรงกันพอดี

ต่อไป: [RAG ใช้การค้นหานี้อย่างไร](@guide:rag)
