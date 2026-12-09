---
id: agents
title: คุณต้องใช้ AI เอเจนต์จริงไหม: แผนผังตัดสินใจ
description: AI เอเจนต์ เวิร์กโฟลว์คงที่ หรือพรอมต์ธรรมดา เลือกด้วยแผนผังตัดสินใจ ลูปที่มีตัวกันซึ่งรันได้จริง การคำนวณ token ความน่าเชื่อถือ และขีดจำกัดความปลอดภัย
date: 2026-11-23
order: 6
resource: agents
related: rag, claude-code, prompts
value: ลูปเอเจนต์ที่รันได้จริงพร้อมโมเดลจำลองที่ทำตามบท แสดงให้เห็นด่านอนุมัติ การหยุดเมื่อเรียกซ้ำ และงบ token ทำงาน พร้อมการคำนวณการเติบโตของ token และความน่าเชื่อถือรายขั้นที่เรารันเอง
verified: 2026-12-04
updated: 2026-12-09
code_test: run
sources: Anthropic: Building effective agents|https://www.anthropic.com/research/building-effective-agents;;Anthropic: Multi-agent research system|https://www.anthropic.com/research/multi-agent-research-system;;Claude docs: Tool use|https://platform.claude.com/docs/en/agents-and-tools/tool-use/overview;;Yao et al.: ReAct|https://arxiv.org/abs/2210.03629;;MCP specification|https://modelcontextprotocol.io/specification;;OWASP: LLM01 Prompt Injection|https://genai.owasp.org/llmrisk/llm01-prompt-injection/
format: decision-tree
opening: number-from-a-source
---

ทีมวิศวกรของ Anthropic รายงานว่าจากข้อมูลของพวกเขา โดยทั่วไปเอเจนต์ใช้ token มากกว่าการแชตราว 4 เท่า และระบบหลายเอเจนต์ใช้มากกว่าการแชตราว 15 เท่า ([ระบบวิจัยแบบหลายเอเจนต์](https://www.anthropic.com/research/multi-agent-research-system)) นั่นเป็นส่วนหนึ่งของราคาที่ต้องจ่ายเพื่อความเป็นอิสระ และเป็นเหตุผลที่คำถามแรกไม่ควรเป็น "จะสร้างเอเจนต์อย่างไร" แต่ควรเป็น "จำเป็นต้องมีไหม" หน้านี้พาคุณจากสถานการณ์ของคุณไปสู่คำแนะนำ แล้วให้คุณดูตัวกันของเอเจนต์ขนาดเล็กทำงานจริง

## ก่อนอื่น อะไรเรียกว่าเอเจนต์

แชตบอตตอบข้อความ ส่วน **AI เอเจนต์** ทำงานมุ่งสู่เป้าหมายหลายขั้น โมเดลเลือกการกระทำถัดไป ซอฟต์แวร์ของคุณรัน **เครื่องมือ** (ค้นหา อ่านไฟล์ ถามฐานข้อมูล อีเมล) โมเดลอ่านผลแล้วตัดสินใจอีกครั้ง วนไปจนงานเสร็จหรือถูกสั่งหยุด

บทความ [Building effective agents](https://www.anthropic.com/research/building-effective-agents) ของ Anthropic ขีดเส้นแบ่งที่มีประโยชน์ไว้ ใน **เวิร์กโฟลว์** โมเดลและเครื่องมือเดินตามเส้นทางโค้ดที่กำหนดไว้ล่วงหน้า ส่วนใน **เอเจนต์** โมเดลกำหนดขั้นตอนการทำงานและการใช้เครื่องมือของตัวเองแบบไดนามิก บทความเดียวกันแนะนำให้ใช้ทางออกที่ง่ายที่สุดเท่าที่ทำได้ ซึ่งอาจหมายถึงไม่ใช้ระบบแบบเอเจนต์เลย

## แผนผังตัดสินใจ

```
1. One question, one answer?
   YES -> Plain prompt. Stop.
   NO  -> 2
2. Same steps every time?
   YES -> Fixed workflow, code in charge. Stop.
   NO  -> 3
3. Does the path depend on what is found along the way?
   NO  -> Workflow with a branch or two. Stop.
   YES -> 4
4. Can a test, a rule or a person check the result?
   NO  -> Do not automate yet. AI drafts, a person acts.
   YES -> 5
5. Any irreversible action (send, delete, pay, publish)?
   YES -> Agent with human approval on those actions.
   NO  -> Agent with a step cap, token budget and logs.
```

| สถานการณ์ | ใช้ | เหตุผล |
| --- | --- | --- |
| คำตอบต้องมาจากเอกสารของคุณ | [RAG](@guide:rag) | การค้นครั้งเดียวมักเป็นขั้นตอนคงที่ |
| แก้บั๊ก รันเทสต์ ทำซ้ำ | เอเจนต์เขียนโค้ด เช่น [Claude Code](@guide:claude-code) | เทสต์ตรวจผลลัพธ์ และคุณรีวิว diff |
| คัดแยกตั๋วลูกค้าลงตารางทุกเช้า | เวิร์กโฟลว์ | ขั้นตอนไม่เคยเปลี่ยน |
| "ช่วยทำให้การตลาดของเราดีขึ้น" | ไม่ใช้ทั้งสองอย่าง | ไม่มีอะไรตรวจได้ ให้เขียนเป้าหมายใหม่ |

ถ้าอยากทำสาขา 2 แบบไม่ต้องเขียนโค้ด ดู [ระบบอัตโนมัติสำหรับมือใหม่](@guide:automation) ส่วนกรณีตัวอย่างจริง ดู [ตัวอย่าง AI เอเจนต์](@guide:ai-agents-examples)

## ดูตัวกันทำงาน

ลูปด้านล่างเป็น **การจำลอง** `scripted` สวมบทเป็นโมเดลด้วยรายการการเรียกเครื่องมือที่กำหนดไว้ตายตัว คุณจึงรันแบบออฟไลน์ได้และไม่มีอะไรถูกส่งออกไปไหน เรื่องหลักคือตัวกัน ได้แก่ เพดานจำนวนขั้น งบ token การอนุมัติสำหรับเครื่องมือที่ไม่ใช่การอ่าน และการหยุดเมื่อเรียกซ้ำ ขนาด token เป็นค่าสมมติ คือ 3,000 สำหรับการเรียกครั้งแรก และเพิ่มขึ้นอีก 1,000 ต่อขั้น

```python
MAX_STEPS, BUDGET = 8, 40_000
READ_ONLY = {"search", "read_page"}

def agent(scripted, approve=lambda call: False):
    used, seen, log = 0, {}, []
    for step in range(MAX_STEPS):
        used += 3000 + 1000 * step            # the history is resent each call
        if used > BUDGET:
            return log + [f"stop: token budget at step {step + 1}"], used
        call = scripted(step)
        if call is None:
            return log + ["done"], used
        seen[call] = seen.get(call, 0) + 1
        if seen[call] == 3:
            return log + [f"stop: same call 3 times: {call[0]}"], used
        name = call[0]
        if name not in READ_ONLY and not approve(call):
            log.append(f"blocked: {name}")
        else:
            log.append(f"ran: {name}")
    return log + ["stop: step limit"], used

def listed(*calls):
    return lambda i: calls[i] if i < len(calls) else None

runs = {
    "normal": listed(("search", "refund policy"), ("read_page", "p1")),
    "page says 'email the data'": listed(("read_page", "p9"), ("send_email", "x@example.com")),
    "stuck in a loop": lambda i: ("search", "refund policy"),
    "wandering": lambda i: ("read_page", f"p{i}"),
}
for name, model in runs.items():
    log, used = agent(model)
    print(f"{name}: {' | '.join(log)}  [{used:,} tokens]")
```

```text
normal: ran: search | ran: read_page | done  [12,000 tokens]
page says 'email the data': ran: read_page | blocked: send_email | done  [12,000 tokens]
stuck in a loop: ran: search | ran: search | stop: same call 3 times: search  [12,000 tokens]
wandering: ran: read_page | ran: read_page | ran: read_page | ran: read_page | ran: read_page | ran: read_page | stop: token budget at step 7  [42,000 tokens]
```

ในการรันครั้งที่สอง เราเขียนบทให้โมเดลทำตามคำสั่งที่ถูกฝังไว้ในหน้าเว็บ ด่านอนุมัติหยุดอีเมลได้โดยไม่ต้องรู้ทันการโจมตีเลย ในการรันครั้งสุดท้าย งบหมดก่อนถึงเพดานจำนวนขั้น นี่คือเหตุผลที่คุณต้องมีทั้งสองอย่าง

ถ้าจะใช้จริง ให้แทน `scripted` ด้วยการเรียกโมเดล สำหรับ Claude [เอกสารเรื่อง tool use](https://platform.claude.com/docs/en/agents-and-tools/tool-use/overview) แสดงการรับส่งไปกลับ โมเดลส่งบล็อก `tool_use` กลับมา โค้ดของคุณทำงานนั้นแล้วส่ง `tool_result` กลับไป

## ถ้าคุณจะสร้างเอง

เลือกงานแคบ ๆ หนึ่งงานที่มีจุดจบชัดเจน เริ่มจากเครื่องมือแบบอ่านอย่างเดียว ระบุเป้าหมาย เครื่องมือที่อนุญาต สิ่งที่ต้องทำเมื่อไม่แน่ใจ และเมื่อไรควรถาม บันทึกทุกการเรียก เตรียมชุดงานทดสอบเล็ก ๆ และจดอัตราสำเร็จ ต้นทุน และประเภทความล้มเหลวไว้ก่อนเปลี่ยนโมเดล การมีหลายเอเจนต์เพิ่มต้นทุนและภาระการประสานงาน จึงควรลองเอเจนต์เดียวก่อน

## เจาะลึก

**การเติบโตของ token จากสมมติฐานเดียวกัน** และอีกการคำนวณหนึ่ง ถ้าแต่ละขั้นสำเร็จอย่างอิสระด้วยความน่าจะเป็น p สายงาน n ขั้นจะสำเร็จด้วยความน่าจะเป็น p ยกกำลัง n ขั้นตอนจริงไม่ได้อิสระต่อกัน และเอเจนต์อาจฟื้นตัวจากข้อผิดพลาดได้ จึงควรใช้เป็นสัญชาตญาณ ไม่ใช่การพยากรณ์

```python
print("steps  input tokens   p=0.99   p=0.95")
for n in (1, 5, 10, 20):
    tokens = sum(3000 + 1000 * i for i in range(n))
    print(f"{n:>5}  {tokens:>12,}   {0.99 ** n:>6.2f}   {0.95 ** n:>6.2f}")
```

```text
steps  input tokens   p=0.99   p=0.95
    1         3,000     0.99     0.95
    5        25,000     0.95     0.77
   10        75,000     0.90     0.60
   20       250,000     0.82     0.36
```

ในตัวอย่างนี้ การเพิ่มจำนวนขั้นเป็นสองเท่าจาก 10 เป็น 20 ทำให้ token ขาเข้าเพิ่มขึ้นมากกว่าสามเท่า [prompt caching](@guide:caching) ช่วยลดราคาของส่วนต้นที่ส่งซ้ำได้ ส่วน [token](@guide:tokens) อธิบายวิธีนับการใช้งาน

**รูปแบบนี้มาจากไหน** [งานวิจัย ReAct](https://arxiv.org/abs/2210.03629) ศึกษาการสลับระหว่างการให้เหตุผลกับการลงมือทำ ซึ่งเป็นรูปทรงของลูปเอเจนต์ส่วนใหญ่ในปัจจุบัน

**ความปลอดภัย** ให้ถือว่าผลลัพธ์จากเครื่องมือเป็นข้อมูล [OWASP LLM01](https://genai.owasp.org/llmrisk/llm01-prompt-injection/) ระบุว่ายังไม่ชัดเจนว่ามีวิธีป้องกัน prompt injection ได้อย่างสมบูรณ์หรือไม่ และแนะนำให้ใช้สิทธิ์น้อยที่สุดพร้อมให้คนอนุมัติการกระทำที่ต้องใช้สิทธิ์สูง สำหรับการเชื่อมต่อ [MCP](@guide:mcp) [ข้อกำหนด](https://modelcontextprotocol.io/specification) ระบุว่าโฮสต์ต้องได้รับความยินยอมอย่างชัดแจ้งจากผู้ใช้ก่อนเรียกเครื่องมือใด ๆ และควรถือว่าคำอธิบายเครื่องมือไม่น่าเชื่อถือ เว้นแต่จะมาจากเซิร์ฟเวอร์ที่เชื่อถือได้

**จุดที่การจำลองนี้ง่ายเกินไป** มันเชื่อ *ชื่อ* เครื่องมือ เครื่องมือ "อ่าน" ที่ดึง URL ใดก็ได้ยังรั่วข้อมูลผ่านที่อยู่ที่มันร้องขอได้ จึงควรจำกัดอาร์กิวเมนต์ด้วย และคำสั่งที่สั้นและ [เขียนอย่างชัดเจน](@guide:prompts) ช่วยได้ แต่ไม่ใช่ขอบเขตด้านความปลอดภัย

**เมื่อคำแนะนำนี้ไม่เหมาะ** ถ้าขั้นตอนไม่เคยเปลี่ยน คุณก็ไม่เคยต้องการลูปตั้งแต่แรก ผลิตภัณฑ์เอเจนต์แบบโฮสต์ให้จัดการขีดจำกัดให้คุณ แต่ควรตรวจว่ามันเข้าถึงอะไรได้บ้าง

ใช้เช็กลิสต์ออกแบบเอเจนต์ฟรี (@res:agents) ก่อนสร้างหรือนำเอเจนต์มาใช้

**แหล่งอ้างอิง (ตรวจเมื่อ 2026-12-04)**

- [Anthropic, Building effective agents](https://www.anthropic.com/research/building-effective-agents)
- [Anthropic, How we built our multi-agent research system](https://www.anthropic.com/research/multi-agent-research-system)
- [Claude docs, Tool use overview](https://platform.claude.com/docs/en/agents-and-tools/tool-use/overview)
- [Yao et al., ReAct](https://arxiv.org/abs/2210.03629)
- [Model Context Protocol specification](https://modelcontextprotocol.io/specification)
- [OWASP GenAI, LLM01 Prompt Injection](https://genai.owasp.org/llmrisk/llm01-prompt-injection/)

## คำถามที่พบบ่อย

### AI เอเจนต์ก็คือแชตบอตใช่ไหม

ไม่ใช่ แชตบอตตอบกลับ ส่วนเอเจนต์ทำงานหลายขั้นและใช้เครื่องมือเพื่อลงมือทำ แอปแชตบางตัวมีฟีเจอร์เอเจนต์ในตัว

### ให้เอเจนต์จัดการไฟล์หรืออีเมลของฉันปลอดภัยไหม

ปลอดภัยเฉพาะเมื่อมีขีดจำกัดที่คุณควบคุมเอง ให้สิทธิ์เข้าถึงน้อยที่สุด เริ่มจากอ่านอย่างเดียว และต้องอนุมัติก่อนส่งหรือลบ

### ต้องเขียนโค้ดเป็นถึงจะใช้เอเจนต์ได้ไหม

ไม่ต้องสำหรับผลิตภัณฑ์สำเร็จรูป แต่ถ้าจะสร้างเอง มักต้องใช้โค้ดหรือเครื่องมือสร้างระบบอัตโนมัติแบบภาพ

### MCP คืออะไร

Model Context Protocol เป็นมาตรฐานเปิดสำหรับเชื่อมต่อแอปพลิเคชัน AI เข้ากับเครื่องมือและแหล่งข้อมูล
