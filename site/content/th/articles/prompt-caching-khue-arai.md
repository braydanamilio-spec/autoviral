---
id: caching
title: มินิโปรเจกต์ Prompt Caching: เห็น cache hit ใน 45 นาที
description: จำลองแคชพรอมต์แบบออฟไลน์ หาสิ่งที่ทำให้ส่วนต้นพัง คำนวณจุดคุ้มทุน แล้วยืนยัน cache hit จากฟิลด์ usage ของการเรียก API จริง
date: 2026-11-20
order: 3
resource: caching
related: tokens, context, claude-code
value: ตัวจำลองการคิดเงินแคชส่วนต้นแบบออฟไลน์ (อายุ 5 นาที เทียบ 1 ชั่วโมง กับทราฟฟิกสี่แบบ) ตารางจุดคุ้มทุนตามตัวคูณการอ่าน และเครื่องมือเทียบส่วนต้น ทั้งหมดเรารันเอง
verified: 2026-12-04
updated: 2026-12-08
code_test: run
sources: Anthropic, Prompt caching|https://platform.claude.com/docs/en/build-with-claude/prompt-caching;;OpenAI, Prompt caching|https://developers.openai.com/api/docs/guides/prompt-caching;;Google Gemini API, Context caching|https://aistudio.google.com/docs/caching;;Anthropic, Context windows|https://platform.claude.com/docs/en/build-with-claude/context-windows
format: mini-project
opening: quote-from-docs
---

เอกสาร prompt caching ของ Anthropic บอกใจความ (สรุปด้วยถ้อยคำของเราเอง) ว่า API สามารถเริ่มต่อจากส่วนต้นของพรอมต์ที่เก็บไว้แล้ว แทนการประมวลผลใหม่ทั้งหมด และรายงาน usage จะบอกว่าเขียนแคชไปเท่าไรและอ่านจากแคชเท่าไร อ่านแล้วพยักหน้าตามได้ง่าย แต่คำถามที่ยากกว่าคือทราฟฟิกของ *คุณ* จะได้ประโยชน์จริงหรือไม่ เพราะฟีเจอร์เดียวกันนี้ลดบิลได้ และก็เพิ่มบิลได้เช่นกัน

มินิโปรเจกต์นี้จึงเริ่มแบบออฟไลน์ ในเวลาราว 45 นาที คุณจะจำลองแคช คำนวณจุดคุ้มทุน เขียนเครื่องมือเล็ก ๆ ที่หาว่าอะไรทำให้ cache hit พัง และสุดท้าย (ถ้าต้องการ) จ่ายไม่กี่สตางค์เพื่อยืนยันกับ API จริง หมุดหมาย 1 ถึง 3 ใช้แค่ Python 3 ถ้าคุณใช้แต่แอปแชต คุณคุมแคชเองไม่ได้ แต่กฎการจัดวางด้านล่างยังช่วยให้จัดโครงสร้างพรอมต์ยาว ๆ ได้ดีขึ้น

## แบบจำลองความคิดในหนึ่งย่อหน้า

โมเดลประมวลผลอินพุตใหม่ทุกคำขอ ถ้าคำสั่งชุดยาวที่มีหลายพัน [token](@guide:tokens) เหมือนกันเป๊ะในคำถามวันละพันข้อ งานนั้นก็ถูกทำซ้ำพันครั้ง prompt caching เก็บ **ส่วนต้น** ที่ประมวลผลแล้วไว้ชั่วระยะเวลาจำกัด คำขอถัดไปที่ขึ้นต้นด้วยเนื้อหาเดียวกันเป๊ะจะอ่านกลับมาในอัตราที่ถูกกว่า การเขียนรายการแคชอาจแพงกว่าอินพุตปกติ ดังนั้นแคชที่ไม่มีใครอ่านคือขาดทุน คำตอบเกิดขึ้นด้วยวิธีเดิม เปลี่ยนแค่การประมวลผลและการคิดเงิน

## หมุดหมาย 1: จุดคุ้มทุน ก่อนเขียนโค้ดบนเซิร์ฟเวอร์

ให้ราคาส่วนต้นที่อัตราอินพุตพื้นฐานเป็น 1 ตัวคูณที่ Anthropic เผยแพร่ (ตรวจเมื่อ 2026-12-04) คือ 1.25 สำหรับการเขียนแบบ 5 นาที 2 สำหรับการเขียนแบบ 1 ชั่วโมง และ 0.1 สำหรับการอ่าน โดยบางรุ่นที่ใหม่กว่ามีอัตราอ่านต่ำกว่านั้น (0.05 และ 0.025) นับว่าต้องมีกี่คำขอแคชจึงถูกกว่า โดยสมมติว่าทุกคำขอหลังคำขอแรก hit

```python
def cached_cost(n, write, read):
    return write + read * (n - 1)

print("write  read    cheaper from request #   cost of 10 requests (no cache = 10)")
for write in (1.25, 2.0):
    for read in (0.1, 0.05, 0.025):
        first = next(n for n in range(1, 100) if cached_cost(n, write, read) < n)
        print(f"{write:<6} {read:<7} {first:<24} {cached_cost(10, write, read):.3f}")
```

```text
write  read    cheaper from request #   cost of 10 requests (no cache = 10)
1.25   0.1     2                        2.150
1.25   0.05    2                        1.700
1.25   0.025   2                        1.475
2.0    0.1     3                        2.900
2.0    0.05    3                        2.450
2.0    0.025   3                        2.225
```

เมื่อเขียนแบบ 5 นาที คำขอที่สองก็คืนทุนแล้ว ส่วนแบบ 1 ชั่วโมงต้องถึงคำขอที่สาม ตัวเลขนี้ครอบคลุมเฉพาะส่วนต้นที่แคช ไม่รวมส่วนที่เปลี่ยนไปและไม่รวมเอาต์พุต

## หมุดหมาย 2: จำลองทราฟฟิกของคุณ

จุดคุ้มทุนสมมติว่า hit ทุกครั้ง แต่ hit จริงขึ้นกับช่วงห่างระหว่างคำขอ **การจำลอง** นี้ทำตามกฎจากเอกสารของ Anthropic คืออายุของรายการจะต่อใหม่ทุกครั้งที่ถูกใช้ และนับจากจุดเริ่มต้นของคำขอ สมมติฐานคือ ส่วนต้นที่คงที่หนึ่งชุด คำขอระบุเป็นนาทีนับจากจุดเริ่มต้น ทุกคำขอเริ่มตรงเวลาที่ระบุเป๊ะ และไม่มีการลบรายการด้วยเหตุผลอื่น

```python
def bill(arrivals, ttl, write, read=0.1):
    expires, cost, hits = -1, 0.0, 0
    for t in arrivals:
        if t <= expires:
            cost += read
            hits += 1
        else:
            cost += write
        expires = t + ttl           # refreshed on write and on read
    return hits, round(cost, 2)

traffic = {
    "burst: 20 requests, 1 min apart": [i * 1 for i in range(20)],
    "steady: every 4 min":             [i * 4 for i in range(20)],
    "slow: every 8 min":               [i * 8 for i in range(20)],
    "rare: every 90 min":              [i * 90 for i in range(20)],
}
print(f"{'traffic':<33}{'no cache':>9}{'5 min':>14}{'1 hour':>14}")
for name, a in traffic.items():
    h5, c5 = bill(a, 5, 1.25)
    h60, c60 = bill(a, 60, 2.0)
    print(f"{name:<33}{len(a):>9}{c5:>8} ({h5:>2}h){c60:>8} ({h60:>2}h)")
```

```text
traffic                           no cache         5 min        1 hour
burst: 20 requests, 1 min apart         20    3.15 (19h)     3.9 (19h)
steady: every 4 min                     20    3.15 (19h)     3.9 (19h)
slow: every 8 min                       20    25.0 ( 0h)     3.9 (19h)
rare: every 90 min                      20    25.0 ( 0h)    40.0 ( 0h)
```

ตารางนี้คือการตัดสินใจทั้งหมด เมื่อทราฟฟิกหนาแน่น อายุทั้งสองแบบใช้ได้ และแบบเขียนถูกกว่าชนะ ที่หนึ่งคำขอทุก 8 นาที แคช 5 นาทีถูกเขียน 20 ครั้งและ **แพงกว่าไม่ใช้แคช** ขณะที่แคช 1 ชั่วโมงถูกกว่ามาก ที่หนึ่งคำขอทุก 90 นาที ทั้งสองแบบขาดทุน ลองเปลี่ยนลิสต์เป็นเวลาจริงจากล็อกของคุณเอง

## หมุดหมาย 3: หาว่าอะไรทำให้ส่วนต้นพัง

การจับคู่เริ่มตั้งแต่ตัวแรกสุด และ Anthropic ประกอบส่วนต้นตามลำดับ tools ก่อน แล้ว system แล้ว messages ความต่างเพียงจุดเดียวตอนต้นทำให้ทุกอย่างหลังจากนั้นเสียหมด ฟังก์ชันช่วยนี้เทียบสองคำขอและแสดงจุดที่เริ่มต่างกัน

```python
import json

def first_difference(a, b):
    x, y = (json.dumps(r, ensure_ascii=False) for r in (a, b))
    i = next((i for i, (p, q) in enumerate(zip(x, y)) if p != q), min(len(x), len(y)))
    return i, len(x), x[max(0, i - 20): i + 20]

policy = "Refunds are reviewed by the support team. " * 40
good_a = {"system": policy, "question": "Where is my order?"}
good_b = {"system": policy, "question": "Can I get a refund?"}
bad_a = {"system": "Time 09:00:01. " + policy, "question": "Where is my order?"}
bad_b = {"system": "Time 09:00:07. " + policy, "question": "Where is my order?"}

for label, a, b in (("stable first", good_a, good_b), ("timestamp first", bad_a, bad_b)):
    i, total, around = first_difference(a, b)
    print(f"{label:<16} shared {i:>5} of {total} characters; differs at: {around!r}")
```

```text
stable first     shared  1708 of 1728 characters; differs at: 'am. ", "question": "Where is my order?"}'
timestamp first  shared    24 of 1743 characters; differs at: 'stem": "Time 09:00:01. Refunds are revie'
```

ตัวอักษรเป็นเพียงตัวแทน เพราะผู้ให้บริการจับคู่ที่ระดับ token หรือบล็อกเนื้อหา ไม่ใช่ตัวอักษร สิ่งสำคัญคือรูปร่างของผลลัพธ์ ในโปรเจกต์จริงให้ใช้ลำดับนี้

```
[ stable ]   tool definitions
[ stable ]   system instructions, reference documents, examples
[ changing ] timestamps, user data, the current question
```

## หมุดหมาย 4 (ไม่บังคับ): ยืนยันกับ API จริง

เรา **ไม่ได้** รันส่วนนี้ (ต้องใช้ API key ของคุณเอง) มันทำตามรูปแบบคำขอในเอกสารของ Anthropic ติดตั้ง `anthropic` ตั้ง `ANTHROPIC_API_KEY` ในตัวแปรสภาพแวดล้อม ใส่ชื่อรุ่นปัจจุบันแทนตัวแทน แล้วรันสองครั้งภายในห้านาที

```py
import anthropic

client = anthropic.Anthropic()
STABLE = "You are a support assistant. " + "Refunds are reviewed by the support team. " * 600
resp = client.messages.create(
    model="MODEL_ID_HERE",
    max_tokens=100,
    system=[{"type": "text", "text": STABLE, "cache_control": {"type": "ephemeral"}}],
    messages=[{"role": "user", "content": "Summarize the policy."}],
)
u = resp.usage
print(u.cache_creation_input_tokens, u.cache_read_input_tokens, u.input_tokens)
```

คาดว่าจะเห็นตัวเลขแรกใหญ่ในการรันครั้งแรก และตัวเลขที่สองใหญ่ในครั้งถัดไป ตามเอกสาร `input_tokens` นับเฉพาะส่วนที่มาหลังจุดตัดสุดท้าย (breakpoint) ดังนั้นอินพุตรวมที่แท้จริงคือผลรวมของทั้งสามค่า

ถ้าค่าอ่านยังเป็นศูนย์

1. ส่วนต้นยาวเกินขั้นต่ำของรุ่นหรือไม่ Anthropic ระบุไว้ตั้งแต่ 512 ถึง 4,096 token ตามรุ่น และพรอมต์ที่สั้นกว่าจะถูกประมวลผลโดยไม่แคชและไม่ขึ้น error
2. รันการเทียบจากหมุดหมาย 3 กับสองคำขอจริง
3. ชื่อเครื่องมือ คำอธิบาย หรือพารามิเตอร์เปลี่ยนหรือไม่ แบบนั้นทำให้แคชทั้งหมดใช้ไม่ได้
4. ระหว่างการเรียกผ่านเวลานานกว่าอายุแคชหรือไม่
5. ส่งคำขอพร้อมกันหรือไม่ รายการแคชพร้อมใช้ก็ต่อเมื่อคำตอบแรกเริ่มส่งกลับ
6. `cache_control` อยู่บนบล็อกสุดท้ายที่ยังเหมือนเดิมทุกครั้งหรือไม่ ไม่ใช่บล็อกที่เปลี่ยน

## เจาะลึก

**ข้อจำกัดที่ทำให้คนแปลกใจ** บน Anthropic ตั้งจุดตัดได้สูงสุด 4 จุด และการค้นย้อนกลับได้ไม่เกิน 20 บล็อกจากแต่ละจุด ดังนั้นบทสนทนาที่โตเกินจำนวนนั้นระหว่างการเขียนอาจ miss แคชไม่ถูกแชร์ข้ามองค์กร

**ผู้ให้บริการรายอื่น (ตรวจเมื่อ 2026-12-04)** [คู่มือ](https://developers.openai.com/api/docs/guides/prompt-caching)ของ OpenAI อธิบายขั้นต่ำ 1,024 token สำหรับ GPT-5.6 ขึ้นไป อัตราเขียน 1.25 เท่าสำหรับอายุเริ่มต้น 30 นาที อัตราอ่าน 0.1 เท่าหรือ 0.05 เท่าตามรุ่น และ `cached_tokens` ใน usage ส่วน[เอกสาร Gemini](https://aistudio.google.com/docs/caching)ของ Google อธิบาย implicit caching ที่ไม่มีค่าเขียนเพิ่ม ขั้นต่ำ 4,096 token บนโมเดล Gemini 3 และ 4 และระบุว่าการเก็บรักษาเป็นแบบพยายามเต็มที่ ไม่รับประกันว่าจะประหยัด

**แคชอยู่ตรงไหนในภาพรวม** แคชเป็นคันโยกลดต้นทุนอันหนึ่ง พรอมต์ที่สั้นลง [การค้นคืนข้อมูล](@guide:rag)แทนการส่งเอกสารทั้งฉบับ และการสรุปประวัติ ล้วนลดสิ่งที่คุณส่ง token ที่แคชยังกินพื้นที่ใน [context window](@guide:context) ดีไซน์ที่พบบ่อยคือ [system prompt](@guide:system-prompts) ที่แคชไว้ ตามด้วยเนื้อหาที่เปลี่ยน เครื่องมือเขียนโค้ดอย่าง [Claude Code](@guide:claude-code) ก็พึ่งส่วนต้นที่คงที่เช่นกัน

**ความเป็นส่วนตัว** เนื้อหาที่แคชยังเป็นข้อมูลของคุณ อ่านเงื่อนไขการเก็บรักษา และอย่าใส่ความลับรายผู้ใช้ไว้ในส่วนต้นที่แชร์ร่วมกัน

**เมื่อคำแนะนำนี้ไม่เหมาะ** พรอมต์ที่สั้นกว่าขั้นต่ำ คำขอครั้งเดียว และทราฟฟิกที่ห่างกันมาก เราไม่ได้วัดความหน่วง จึงไม่อ้างเรื่องความหน่วงเอง

ใช้[เช็กลิสต์ prompt caching](@res:caching)ฟรีเพื่อตรวจพรอมต์ก่อนปล่อยใช้งานจริง

**แหล่งอ้างอิง (ตรวจเมื่อ 2026-12-04)**

- [Anthropic: Prompt caching](https://platform.claude.com/docs/en/build-with-claude/prompt-caching)
- [OpenAI: Prompt caching](https://developers.openai.com/api/docs/guides/prompt-caching)
- [Google Gemini API: Context caching](https://aistudio.google.com/docs/caching)
- [Anthropic: Context windows](https://platform.claude.com/docs/en/build-with-claude/context-windows)

## คำถามที่พบบ่อย

### prompt caching เปลี่ยนคำตอบที่ได้ไหม

เปลี่ยนวิธีประมวลผลและคิดเงินอินพุต ไม่ได้เปลี่ยนสิ่งที่ถามโมเดล

### พรอมต์ที่แคชไว้อยู่ได้นานเท่าไร

ขึ้นกับผู้ให้บริการและรุ่น บน Anthropic คือ 5 นาทีหรือ 1 ชั่วโมง ที่อื่นมีค่าเริ่มต้นต่างกัน ตรวจเอกสารปัจจุบัน

### แคชคือการที่โมเดลจำฉันได้ใช่ไหม

ไม่ใช่ แคชเป็นการเพิ่มประสิทธิภาพชั่วคราวสำหรับเนื้อหาที่เหมือนกัน ไม่ใช่ความจำเกี่ยวกับคุณ

### แคชทำให้บิลของฉันสูงขึ้นได้ไหม

ได้ ในกรณีที่การเขียนมีค่าใช้จ่ายเพิ่มและรายการหมดอายุก่อนมีใครอ่าน ดังแถว 8 นาทีด้านบน
