---
id: function-calling
title: Function Calling (Tool Use) อธิบายพร้อมโค้ด Python
description: โมเดลไม่ได้รันฟังก์ชันของคุณ มันแค่ขอ โค้ดของคุณเป็นคนรันแล้วส่งผลกลับ พร้อมลูปเครื่องมือ stdlib ที่รันได้และการตรวจความปลอดภัย
order: 208
category: agents-tools
tags: function calling|tool use|AI เอเจนต์
tagkeys: function-calling|tool-use|ai-agent
flow: อธิบายเครื่องมือ>โมเดลขอเรียกใช้>ตรวจคำขอ>รันโค้ดของคุณ>ส่งผลกลับ
glance: ใครรันโค้ด=แอปพลิเคชันของคุณ|สิ่งเชื่อมคำขอกับผล=call id|ต้องมี=การตรวจและเพดานจำนวนรอบ
anchors: function calling คืออะไร|LLM tool use|function calling ทำงานอย่างไร|ให้ AI เรียกฟังก์ชัน
sources: Claude: tool use overview|https://platform.claude.com/docs/en/agents-and-tools/tool-use/overview;;Claude: define tools|https://platform.claude.com/docs/en/agents-and-tools/tool-use/define-tools;;Claude: handle tool calls|https://platform.claude.com/docs/en/agents-and-tools/tool-use/handle-tool-calls;;OpenAI: function calling|https://developers.openai.com/api/docs/guides/function-calling;;Gemini API: function calling|https://aistudio.google.com/docs/function-calling
related: agents, structured-output, mcp-config-errors, mcp, prompt-injection
level: ระดับกลาง
value: ลูปเครื่องมือแบบออฟไลน์ที่ทดสอบแล้ว รองรับการเรียกขนาน เครื่องมือที่ไม่รู้จัก การค้นหาที่ล้มเหลว และการปฏิเสธการเขียนข้อมูล พร้อมตารางชื่อฟิลด์ในสาม API
format: explainer-deep
opening: definition-contrast
date: 2027-01-27
publish_at: 2027-01-27T02:00
verified: 2026-12-05
code_test: run
approved: 2026-12-05 owner standing rule 2026-12-04: web articles publish when QA passes; translation reviewed by a separate AI agent (owner decision 2026-12-05 relayed by coordinating session: no native review)
---

Function calling หรือที่เรียกว่า tool use ให้โมเดลภาษา **ขอ** ให้โปรแกรมของคุณรันฟังก์ชัน แต่ไม่ได้ให้โมเดลรันเอง คุณอธิบายฟังก์ชันไว้ โมเดลตอบกลับด้วยชื่อและอาร์กิวเมนต์ โค้ดของคุณตัดสินว่าจะทำหรือไม่ แล้วคุณส่งผลกลับเพื่อให้โมเดลตอบจนจบ

ความต่างนี้สำคัญ โมเดลเป็นผู้เสนอ แอปพลิเคชันของคุณเป็นผู้ลงมือ และต้องรับผิดชอบต่อสิ่งที่เกิดขึ้น

## วงรอบการทำงานแบบภาษาคน

สมมติลูกค้าถามบอตซัพพอร์ตว่าคำสั่งซื้อ A100 อยู่ที่ไหน โมเดลไม่เคยเห็นฐานข้อมูลของคุณ การโต้ตอบจะเป็นแบบนี้:

1. แอปของคุณส่งคำถามพร้อมคำอธิบายเครื่องมือ `get_order`
2. โมเดลตอบในความหมายว่า "เรียก `get_order` โดยให้ `order_id` เป็น A100"
3. โค้ดของคุณค้นคำสั่งซื้อ
4. แอปของคุณส่งคำขอใหม่ที่มีข้อความก่อนหน้าและผลลัพธ์
5. โมเดลเขียนคำตอบ หรือขอใช้เครื่องมืออีกตัว

ขั้น 2 ถึง 4 ทำซ้ำได้ ลูปที่ทำต่อไปจนโมเดลหยุดขอคือแกนกลางของ [AI เอเจนต์](@guide:agents) ส่วนใหญ่

สิ่งนี้ต่างจาก [ผลลัพธ์ JSON แบบมีโครงสร้าง](@guide:structured-output) ผลลัพธ์แบบมีโครงสร้างกำหนดรูปร่างของ **คำตอบ** ที่คุณได้รับ ส่วน function calling คือ **คำขอให้ลงมือทำ** กลางบทสนทนา

## นิยามเครื่องมือมีอะไรบ้าง

นิยามมีสามส่วน คือ ชื่อ คำอธิบาย และ schema ของพารามิเตอร์ ใน Claude API ได้แก่ `name`, `description` และ `input_schema` และ [เอกสาร](https://platform.claude.com/docs/en/agents-and-tools/tool-use/define-tools) ระบุว่าคำอธิบายที่ละเอียดเป็นปัจจัยสำคัญที่สุดอย่างทิ้งห่างต่อประสิทธิภาพของเครื่องมือ

คำอธิบายที่อ่อนจะเขียนว่า "ดึงคำสั่งซื้อ" คำอธิบายที่มีประโยชน์จะบอกว่าเครื่องมือคืนอะไร ใช้เมื่อไร ไม่ควรใช้เมื่อไร และอาร์กิวเมนต์แต่ละตัวหน้าตาเป็นอย่างไร เช่น:

```text
get_order: ค้นหาคำสั่งซื้อหนึ่งรายการด้วย id (ตัวอักษรหนึ่งตัวตามด้วยตัวเลข)
คืนสถานะและเมืองปลายทาง ใช้เมื่อผู้ใช้ถามถึงคำสั่งซื้อรายการใดรายการหนึ่ง
ค้นด้วยชื่อลูกค้าไม่ได้ และไม่เปลี่ยนแปลงข้อมูลใด
```

กฎพฤติกรรมของผู้ช่วยทั้งตัวให้ใส่ใน system prompt ส่วนกฎของฟังก์ชันใดฟังก์ชันหนึ่งให้ใส่ในคำอธิบายของฟังก์ชันนั้น

## แนวคิดเดียวกัน ชื่อสามชุด

ชื่อเหล่านี้อ่านจากหน้าทางการเมื่อ 2026-12-05 ตรวจหน้านั้นก่อนคัดลอก

| | [Claude API](https://platform.claude.com/docs/en/agents-and-tools/tool-use/handle-tool-calls) | [OpenAI Responses](https://developers.openai.com/api/docs/guides/function-calling) | [Gemini API](https://aistudio.google.com/docs/function-calling) |
| --- | --- | --- | --- |
| โมเดลขอ | บล็อก `tool_use` | item `function_call` | step `function_call` |
| อาร์กิวเมนต์ | ออบเจกต์ `input` | `arguments` เป็นสตริง JSON ที่ต้อง parse | `arguments` |
| ตัวระบุการเรียก | `id` | `call_id` | `id` |
| คุณตอบ | `tool_result` พร้อม `tool_use_id` | `function_call_output` พร้อม `call_id` | `function_result` พร้อม `call_id` |

ใน Claude API คำตอบที่ต้องการเครื่องมือฝั่งไคลเอนต์จะมี `stop_reason: "tool_use"` ผลลัพธ์ต้องอยู่ในข้อความ `user` ที่ตามหลังข้อความของ assistant ทันที มีผลหนึ่งรายการต่อการเรียกทุกครั้ง และวางบล็อกผลลัพธ์ไว้ก่อนข้อความใด ๆ

Claude ยังมี **เครื่องมือฝั่งเซิร์ฟเวอร์** เช่น การค้นเว็บ ซึ่งรันฝั่ง Anthropic บทความนี้พูดถึงเครื่องมือที่รันในโค้ดของคุณ

## ลูปเครื่องมือที่คุณรันได้

สคริปต์ใช้แค่ไลบรารีมาตรฐานของ Python ไม่ต้องมีคีย์หรือเครือข่าย ตัวแทนที่เขียนบทไว้เล่นบทโมเดลและใช้บล็อกแบบ Claude มันขอค้นหาสองรายการพร้อมกัน ต่อด้วยการยกเลิก แล้วเรียกเครื่องมือที่ไม่มีอยู่

```python
import json

ORDERS = {"A100": {"status": "shipped", "city": "Da Nang"}}
sent = []

def get_order(order_id):
    if order_id not in ORDERS:
        raise LookupError("no order with id " + order_id)
    return ORDERS[order_id]

def cancel_order(order_id):
    sent.append(order_id)
    return {"cancelled": order_id}

# name: (function, required string arguments, changes data?)
TOOLS = {
    "get_order": (get_order, ("order_id",), False),
    "cancel_order": (cancel_order, ("order_id",), True),
}

def run_tool(call, approve):
    def result(content, error=False):
        return {"type": "tool_result", "tool_use_id": call["id"],
                "content": content, "is_error": error}
    if call["name"] not in TOOLS:
        return result("unknown tool: " + call["name"], True)
    function, required, writes = TOOLS[call["name"]]
    args = call["input"]
    if (not isinstance(args, dict) or set(args) != set(required)
            or not all(isinstance(args[k], str) for k in required)):
        return result("expected string arguments: " + ", ".join(required), True)
    if writes and not approve(call["name"], args):
        return result("the user did not approve this action", True)
    try:
        return result(json.dumps(function(**args)))
    except LookupError as error:
        return result(str(error), True)

def agent(model, question, approve, max_turns=5):
    messages = [{"role": "user", "content": question}]
    for _ in range(max_turns):
        reply = model(messages)
        messages.append({"role": "assistant", "content": reply["content"]})
        if reply["stop_reason"] != "tool_use":
            return reply["content"][0]["text"], messages
        results = [run_tool(block, approve)
                   for block in reply["content"] if block["type"] == "tool_use"]
        messages.append({"role": "user", "content": results})
    raise RuntimeError("too many tool turns")

def use(call_id, name, **args):
    return {"type": "tool_use", "id": call_id, "name": name, "input": args}

# A scripted stand-in for the model, so the run is offline and repeatable.
script = iter([
    {"stop_reason": "tool_use", "content": [use("t1", "get_order", order_id="A100"),
                                            use("t2", "get_order", order_id="Z999")]},
    {"stop_reason": "tool_use", "content": [use("t3", "cancel_order", order_id="A100")]},
    {"stop_reason": "tool_use", "content": [use("t4", "delete_everything")]},
    {"stop_reason": "end_turn", "content": [
        {"type": "text", "text": "A100 has shipped. I did not cancel it."}]},
])

answer, history = agent(lambda messages: next(script), "Where is A100? And Z999?",
                        approve=lambda name, args: False)
for message in history:
    if message["role"] == "user" and isinstance(message["content"], list):
        for item in message["content"]:
            print(item["tool_use_id"], "error" if item["is_error"] else "ok", item["content"])
print(answer)
assert sent == []
```

บันทึกเป็น `tool_loop.py` แล้วรัน `python3 tool_loop.py` การรันของเราเมื่อ 2026-12-05 พิมพ์ว่า:

```text
t1 ok {"status": "shipped", "city": "Da Nang"}
t2 error no order with id Z999
t3 error the user did not approve this action
t4 error unknown tool: delete_everything
A100 has shipped. I did not cancel it.
```

อ่านผลทีละบรรทัด:

- `t1` สำเร็จ ข้อมูลจึงส่งกลับเป็นผลปกติ
- `t2` ล้มเหลว ลูปไม่ล่ม แต่คืนสาเหตุพร้อม `is_error` เพื่อให้โมเดลแก้ตัวเองหรือบอกผู้ใช้ได้
- `t3` จะเปลี่ยนข้อมูล และฟังก์ชัน `approve` ตอบว่าไม่ ไม่มีอะไรถูกยกเลิก ซึ่ง `assert` ตัวสุดท้ายตรวจยืนยัน
- `t4` ไม่อยู่ในรายการ รันได้เฉพาะชื่อที่คุณลงทะเบียนไว้

สิ่งนี้ทดสอบลูปและตัวป้องกัน ไม่ได้ทดสอบวิจารณญาณของโมเดลใด

ถ้าจะใช้ API จริง ให้แทน `lambda` ด้วยฟังก์ชันที่ส่ง `messages` กับนิยามเครื่องมือของคุณ แล้วคืน `content` และ `stop_reason` ของคำตอบ ตัวอย่างอ่านบล็อกแรกเป็นข้อความสุดท้ายและจัดการแค่ `LookupError` โค้ดจริงควรมองหาบล็อกข้อความ จัดการ stop reason อื่น และดักข้อผิดพลาดที่ฟังก์ชันของคุณโยนได้จริง

## กฎก่อนปล่อยให้มันแตะของจริง

schema บอกโมเดลว่าควรส่งอะไร โค้ดของคุณก็ยังต้องตรวจ

- **ทำ allowlist ชื่อ** ค้นฟังก์ชันจาก dictionary อย่าส่งสตริงที่โมเดลเลือกให้ `eval`, `getattr` บนโมดูล หรือ shell
- **ตรวจอาร์กิวเมนต์** ตรวจชนิด ช่วงค่า และความเป็นเจ้าของ order id ที่รูปแบบถูกต้องอาจเป็นของลูกค้าคนอื่น
- **เอาตัวตนจากเซสชัน ไม่ใช่จากโมเดล** user id ต้องมาจากระบบล็อกอินของคุณ ห้ามมาจากอาร์กิวเมนต์ของเครื่องมือ
- **กั้นการเขียนข้อมูล** การลบ จ่ายเงิน และส่ง ต้องมีคนยืนยันหรือมีกฎตายตัวในโค้ด
- **จำกัดจำนวนรอบ** ตัวอย่างหยุดหลังห้ารอบ ถ้าไม่มีเพดาน ลูปที่สับสนจะใช้เงินต่อไปเรื่อย ๆ
- **ให้ผลลัพธ์เล็กเข้าไว้** คืนเฉพาะฟิลด์ที่โมเดลต้องใช้ ไม่ใช่ทั้งแถวในฐานข้อมูล

ผลจากเครื่องมือมักพาข้อความจากภายนอกมาด้วย เช่น อีเมลหรือหน้าเว็บ แนวทางของ Anthropic คือให้ถือว่าเนื้อหานั้นไม่น่าเชื่อถือ เพราะอาจมีคำสั่งที่เล็งใส่โมเดล อ่าน [การป้องกัน prompt injection](@guide:prompt-injection) ก่อนเชื่อมเครื่องมือที่อ่านข้อความของคนอื่นเข้ากับเครื่องมือที่ลงมือทำได้

ถ้าต้องการคำถามด้านการออกแบบแบบพิมพ์ได้ ดู [เช็กลิสต์ออกแบบเอเจนต์](@res:agents)

## เมื่อไรที่ไม่ควรใช้

ถ้าโปรแกรมของคุณรู้อยู่แล้วว่าต้องเรียกฟังก์ชันไหน ก็เรียกเลย ขั้นตอนตายตัวอย่าง "ดึงคำสั่งซื้อแล้วสรุป" ไม่ต้องให้โมเดลตัดสินใจ ให้รันการค้นหาเองแล้วใส่ผลลงในพรอมต์ ทดสอบได้ถูกกว่าและมีทางพังน้อยกว่า

tool use คุ้มค่าเมื่อการเลือกขึ้นกับสิ่งที่คนพิมพ์มา ถ้าอยากใช้เครื่องมือชุดเดียวกันในหลายแอป AI ให้ดู [MCP](@guide:mcp) ซึ่งเป็นโปรโตคอลสำหรับเปิดให้ใช้เครื่องมือ

## เจาะลึก

**นิยามกิน token** ชื่อ คำอธิบาย และ schema ถูกส่งเป็นข้อมูลเข้า บล็อกการเรียกและผลลัพธ์ก็เช่นกัน ดู [token คืออะไร](@guide:tokens) และใช้ [ตัวประมาณค่าใช้จ่ายเอเจนต์](/th/apps/agent-cost-estimator/) เพื่อดูว่าลูปที่ส่งประวัติซ้ำโตขึ้นอย่างไร

**เครื่องมือเยอะเกินไปทำให้เลือกแย่ลง** OpenAI แนะนำเป็นแนวทางแบบไม่ตายตัวให้มีฟังก์ชันพร้อมใช้ตอนเริ่มรอบน้อยกว่า 20 ตัว หน้าของ Gemini ระบุว่าความแม่นในการเลือกลดลงเมื่อตัวเลือกเพิ่มขึ้น ให้รวมตัวที่เกือบซ้ำกัน และโหลดเครื่องมือที่ใช้น้อยเมื่อจำเป็นเท่านั้น

**schema แบบ strict** Claude และ OpenAI มี `strict: true` ทั้งคู่ บน OpenAI โหมด strict บังคับให้ทุกออบเจกต์มี `additionalProperties: false` และทุกพร็อพเพอร์ตี้อยู่ใน `required` ค่าที่ไม่บังคับแสดงด้วยการยอมให้เป็น `null` โหมด strict คุมรูปร่าง ไม่ได้คุมว่าค่านั้นสมเหตุสมผลไหม ถ้าอาร์กิวเมนต์มาเป็นสตริงที่พังตอนคุณดีบักด้วยมือ [ตัวแก้ JSON](/th/apps/llm-json-fixer/) ช่วยให้เห็นสาเหตุ

**คุมการเลือก** ทุก API มีค่า `tool_choice` ได้แก่ อัตโนมัติ บังคับ หรือไม่ใช้ โดยสะกดต่างกัน Anthropic ระบุในเอกสารว่าบางโมเดลปฏิเสธการบังคับใช้เครื่องมือ ตรวจก่อนจะพึ่งมัน

**การเรียกแบบขนาน** คำตอบเดียวอาจมีหลายการเรียก จัดการให้ครบ จะรันการอ่านพร้อมกันก็ได้ แต่ให้คิดเรื่องลำดับก่อนรันการเขียนแบบขนาน

**การลองใหม่** API ของโมเดลอาจปฏิเสธคำขอกลางลูป ให้ลองคำขอ API ใหม่ ไม่ใช่รันเครื่องมือที่ทำไปแล้วซ้ำ และดู [การจัดการ rate limit 429](@guide:rate-limit-429) สำหรับเครื่องมือที่เขียนข้อมูล ให้บันทึก call id ที่ทำไปแล้ว เพื่อไม่ให้การรีสตาร์ตทำซ้ำ

**วัดผล** เก็บรายการคำถามพร้อมเครื่องมือและอาร์กิวเมนต์ที่คาดหวัง รวมคำถามที่ไม่ควรเรียกเครื่องมือเลย รันใหม่ทุกครั้งหลังเปลี่ยนคำอธิบายหรือโมเดล ตามใน [LLM eval สำหรับมือใหม่](@guide:llm-eval)

## คำถามที่พบบ่อย

### โมเดลรันโค้ดของฉันไหม

ไม่ สำหรับเครื่องมือที่คุณนิยามเอง มันคืนคำขอ แล้วแอปพลิเคชันของคุณเป็นคนรัน เครื่องมือฝั่งเซิร์ฟเวอร์ของผู้ให้บริการเป็นข้อยกเว้น เพราะรันบนโครงสร้างพื้นฐานของผู้ให้บริการ

### function calling เหมือนกับเอเจนต์ไหม

ไม่ การเรียกหนึ่งครั้งกับคำตอบหนึ่งครั้งคือ function calling ส่วนเอเจนต์มักทำลูปซ้ำ เลือกขั้นถัดไปจากผลก่อนหน้าจนถึงเป้าหมายหรือเพดาน

### เครื่องมือล้มเหลวควรคืนอะไร

คืนข้อผิดพลาดสั้น ๆ ที่เจาะจง เช่น id ไหนที่หาไม่พบ ใน Claude API ให้ตั้ง `is_error` เป็น true อย่าใส่ stack trace หรือความลับ

### ทำไม API ปฏิเสธผลลัพธ์เครื่องมือของฉัน

ใน Claude API สาเหตุที่พบบ่อยคือขาดผลของการเรียกบางรายการ มีข้อความอื่นคั่นระหว่างการเรียกกับผล หรือมีข้อความอยู่ก่อนบล็อกผลลัพธ์

### โมเดลแต่งค่าอาร์กิวเมนต์ได้ไหม

ได้ Anthropic ระบุว่าเมื่อคำขอขาดค่าที่จำเป็น โมเดลอาจอนุมานเอาเอง ให้ตรวจสอบ และถามผู้ใช้เมื่อเรื่องนั้นสำคัญ
