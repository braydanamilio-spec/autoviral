---
id: agent-skills
title: Agent Skills คืออะไร และวิธีเขียน SKILL.md ไฟล์แรก
seo_title: Agent Skills คืออะไร วิธีเขียน SKILL.md ไฟล์แรก
description: Agent Skills คือโฟลเดอร์คำสั่งที่ AI เอเจนต์โหลดเมื่อจำเป็น ดูรูปแบบ SKILL.md วิธีแก้ร่างที่อ่อน ตัวตรวจด้วย Python และวิธีทดสอบการเรียกใช้
order: 243
category: agents-tools
tags: ทักษะของเอเจนต์|ไฟล์ SKILL.md|AI เอเจนต์
tagkeys: agent-skills|skill-md|ai-agents
flow: เลือกงานที่ทำซ้ำ>เขียนคำอธิบาย>เขียนขั้นตอน>ตรวจไฟล์>ทดสอบการเรียกใช้
glance: skill คือ=โฟลเดอร์ที่มี SKILL.md|ต้องมี=name และ description|การโหลด=ทีละขั้น เมื่อจำเป็นเท่านั้น
anchors: Agent Skills คืออะไร|วิธีเขียน SKILL.md|สอนใช้ Agent Skills|Claude skills
sources: ข้อกำหนด Agent Skills|https://agentskills.io/specification;;ภาพรวม Agent Skills (รูปแบบเปิด)|https://agentskills.io/home;;Claude: ภาพรวม Agent Skills|https://platform.claude.com/docs/en/agents-and-tools/agent-skills/overview;;Claude: แนวปฏิบัติที่ดีในการเขียน skill|https://platform.claude.com/docs/en/agents-and-tools/agent-skills/best-practices;;Claude Code: skills|https://code.claude.com/docs/en/skills
related: claude-md-project-setup, claude-code, mcp, prompt-injection
level: ระดับกลาง
value: การซ่อม SKILL.md ที่อ่อนทีละบรรทัด ตัวตรวจ frontmatter ที่รันได้ด้วยไลบรารีมาตรฐาน และตารางทดสอบว่าเมื่อใดควรและไม่ควรถูกเรียกใช้
format: teardown
opening: definition-contrast
date: 2027-03-12
publish_at: 2027-03-12T02:00
verified: 2026-12-05
code_test: run
approved: 2026-12-05 owner standing rule 2026-12-04: web articles publish when QA passes; translation reviewed by a separate AI agent (owner decision 2026-12-05 relayed by coordinating session: no native review)
---

พรอมต์คือการบอกโมเดลว่า**ครั้งนี้**ต้องทำอะไร ส่วน agent skill คือขั้นตอนที่บันทึกไว้ ซึ่งเอเจนต์หยิบมาใช้ได้**ทุกครั้งที่มีงานตรงกัน** พูดให้เป็นรูปธรรม skill คือโฟลเดอร์ที่มีไฟล์ชื่อ `SKILL.md` ด้านบนเป็นชื่อและคำอธิบายสั้น ๆ ตามด้วยคำสั่งในรูปแบบ Markdown และอาจมีสคริปต์กับไฟล์อ้างอิงเพิ่มเติม

เอเจนต์เห็นชื่อและคำอธิบายก่อน แล้วเปิดส่วนที่เหลือเมื่องานต้องการเท่านั้น

รูปแบบนี้พัฒนาโดย Anthropic และเผยแพร่เป็น[มาตรฐานเปิด](https://agentskills.io/home) ที่ผลิตภัณฑ์เอเจนต์หลายตัวรองรับ การรองรับฟีเจอร์แต่ละอย่างต่างกันไป จึงควรดูเอกสารของเครื่องมือที่คุณใช้

## ภายใน skill มีอะไร

[ข้อกำหนด](https://agentskills.io/specification) บังคับเพียง `SKILL.md` โฟลเดอร์อื่นเป็นข้อตกลงที่นิยมใช้

```text
weekly-report/
├── SKILL.md        จำเป็น: ข้อมูลกำกับและคำสั่ง
├── scripts/        ไม่บังคับ: โค้ดที่เอเจนต์รันได้
├── references/     ไม่บังคับ: เอกสารที่อ่านเมื่อต้องการ
└── assets/         ไม่บังคับ: เทมเพลตและไฟล์อื่น
```

การโหลดเกิดเป็นขั้น ๆ ซึ่งเอกสารเรียกว่า progressive disclosure (การเปิดเผยแบบค่อยเป็นค่อยไป)

| ขั้น | โหลดอะไร | เมื่อไร |
| --- | --- | --- |
| ค้นพบ | `name` และ `description` | ตอนเริ่มทำงาน สำหรับทุก skill |
| เปิดใช้ | เนื้อหาของ `SKILL.md` | เมื่องานตรงกัน |
| ลงมือ | ไฟล์และสคริปต์ที่อ้างถึง | เมื่อจำเป็นเท่านั้น |

วิธีนี้ทำให้ [context window](@guide:context) ว่างไว้จนกว่า skill จะเกี่ยวข้อง ข้อกำหนดแนะนำให้ไฟล์หลักสั้นกว่า 500 บรรทัด และย้ายรายละเอียดไปไว้ในไฟล์แยก

## skill ไฟล์โปรเจกต์ MCP server หรือพรอมต์

| สิ่งที่คุณต้องการ | ควรใช้ |
| --- | --- |
| คำขอครั้งเดียว | [พรอมต์ที่เขียนดี](@guide:prompts) ตามปกติ |
| ข้อเท็จจริงและกฎที่ใช้ทุกเซสชัน | ไฟล์โปรเจกต์ เช่น [CLAUDE.md](@guide:claude-md-project-setup) |
| ขั้นตอนหลายขั้นที่ใช้เป็นครั้งคราว | skill |
| การเข้าถึงระบบหรือข้อมูลภายนอก | เครื่องมือหรือ [MCP server](@guide:mcp) |
| สิ่งที่ต้องเกิดขึ้นทุกครั้งโดยไม่พลาด | โค้ดหรือ hook ไม่ใช่ถ้อยคำ |

[เอกสาร Claude Code](https://code.claude.com/docs/en/skills) อธิบายบรรทัดที่สองให้เป็นรูปธรรม: ให้สร้าง skill เมื่อคุณวางขั้นตอนเดิมลงในแชตซ้ำ ๆ หรือเมื่อส่วนหนึ่งของ CLAUDE.md โตจากข้อเท็จจริงกลายเป็นขั้นตอน skill กับ MCP server ทำงานร่วมกันได้: server ให้ความสามารถในการกระทำ ส่วน skill อธิบายว่าทีมของคุณใช้มันอย่างไร

## ผ่าร่างที่อ่อน

นี่คือตัวอย่างที่เขียนขึ้นสำหรับบทความ ไม่ใช่ไฟล์ของโปรเจกต์จริง

```markdown
---
name: Weekly_Report
description: Helps with reports.
---
# Weekly report
Follow references/format.md.
```

**`name: Weekly_Report`** ผิดรูปแบบ ชื่อมีได้ไม่เกิน 64 ตัวอักษร ใช้ตัวพิมพ์เล็ก ตัวเลข และขีดกลาง ห้ามขึ้นต้นหรือลงท้ายด้วยขีดกลาง ห้ามมีขีดกลางซ้อนกัน และต้องตรงกับชื่อโฟลเดอร์ แพลตฟอร์มของ Claude ยัง[สงวนคำ](https://platform.claude.com/docs/en/agents-and-tools/agent-skills/overview) "claude" และ "anthropic" ด้วย

**`description: Helps with reports.`** ถูกรูปแบบแต่ไร้ประโยชน์ บรรทัดนี้คือสิ่งที่เอเจนต์นำไปเทียบกับคำขอของคุณ จึงควรบอกว่า skill ทำอะไร **และควรใช้เมื่อใด** ด้วยคำที่คนพิมพ์จริง ยาวได้ถึง 1024 ตัวอักษร [คู่มือการเขียน](https://platform.claude.com/docs/en/agents-and-tools/agent-skills/best-practices) ของ Anthropic ระบุให้เขียนในมุมบุคคลที่สาม

**เนื้อหา** แค่ชี้ไปที่อื่น และไฟล์ที่อ้างถึงก็ไม่มีอยู่ในตัวอย่าง คนที่อ่านไฟล์นี้ไม่ได้รู้ทั้งขั้นตอน ขีดจำกัด หรือรูปแบบผลลัพธ์

## ฉบับที่ซ่อมแล้ว

```markdown
---
name: weekly-report
description: Turns raw task notes into a short weekly status report. Use when the user asks for a weekly report, status update or summary of finished work.
---
# Weekly report

## Steps
1. Read the notes the user gives. Ask for them if there are none.
2. Group items into Done, Blocked and Next.
3. For each blocked item, name what is needed and from whom.

## Rules
- Never invent progress, dates or numbers. Ask when a status is unclear.
- Keep it under 200 words.
- Show the draft. Do not send it anywhere.

## Output
Three headings (Done, Blocked, Next), each a bullet list.
```

อะไรเปลี่ยนไป และเพราะอะไร

- คำอธิบายระบุชื่องานและวลีที่ควรกระตุ้นให้เรียกใช้
- ขั้นตอนเรียงลำดับ และบอกว่าต้องทำอย่างไรเมื่อไม่มีข้อมูลนำเข้า
- กฎระบุขีดจำกัด รวมถึงห้ามส่งออกไป
- ผลลัพธ์มีรูปร่างที่ตรวจสอบได้

คู่มือการเขียนยังขอให้คุณถือว่าโมเดลมีความสามารถอยู่แล้ว ไม่ต้องอธิบายว่ารายงานคืออะไร ให้เขียนสิ่งที่มันไม่มีทางรู้เอง: หัวข้อของคุณ ขีดจำกัดของคุณ ข้อยกเว้นของคุณ

## ตรวจไฟล์ด้วย Python

บันทึกเป็น `check_skill.py` แล้วรัน `python3 check_skill.py` ใช้เฉพาะไลบรารีมาตรฐาน มันอ่านฟิลด์ `key: value` แบบบรรทัดเดียว จึงเป็นการตรวจแบบเร็ว ไม่ใช่ตัวแยกวิเคราะห์ YAML และเข้มกว่าข้อกำหนดเรื่องตัวอักษร โดยรับเฉพาะ a ถึง z

```python
import re

SAMPLE = """---
name: Weekly_Report
description: Helps with reports.
---
# Weekly report
Follow references/format.md.
"""

FIXED = """---
name: weekly-report
description: Turns raw task notes into a short weekly status report. Use when the user asks for a weekly report, status update or summary of finished work.
---
# Weekly report
1. Group the notes into Done, Blocked and Next.
2. Never invent progress. Ask when a status is unclear.
"""


def check(text, folder):
    m = re.match(r"---\n(.*?)\n---\n(.*)\Z", text, re.S)
    if not m:
        return ["frontmatter must start on line 1 and be closed by ---"]
    meta = dict(line.split(":", 1) for line in m[1].splitlines() if ":" in line)
    name = meta.get("name", "").strip()
    desc = meta.get("description", "").strip()
    problems = []
    if not (len(name) <= 64 and re.fullmatch(r"[a-z0-9]+(-[a-z0-9]+)*", name)):
        problems.append("name: 1-64 of a-z, 0-9, single hyphens inside")
    if name != folder:
        problems.append("name must match the folder name")
    if not 1 <= len(desc) <= 1024:
        problems.append("description: 1-1024 characters")
    if "use when" not in desc.lower():
        problems.append("hint: say when to use it ('Use when ...')")
    if len(m[2].splitlines()) >= 500:
        problems.append("hint: keep SKILL.md under 500 lines")
    return problems


for label, text in (("draft", SAMPLE), ("fixed", FIXED)):
    print(label, check(text, "weekly-report") or "OK")

assert len(check(SAMPLE, "weekly-report")) == 3
assert check(FIXED, "weekly-report") == []
assert check("name: x", "x")
```

ผลที่พิมพ์ออกมา

```text
draft ['name: 1-64 of a-z, 0-9, single hyphens inside', 'name must match the folder name', "hint: say when to use it ('Use when ...')"]
fixed OK
```

การตรวจคำว่า "Use when" เป็นการตรวจตามความเคยชินของเราเอง ไม่ใช่กฎของรูปแบบ ถ้าต้องการตรวจรูปแบบให้ครบถ้วนกว่านี้ ข้อกำหนดชี้ไปที่ไลบรารีอ้างอิง `skills-ref`

## วางไฟล์ไว้ที่ไหน

ใน Claude Code ตำแหน่งที่ระบุในเอกสารคือ `~/.claude/skills/<skill-name>/SKILL.md` สำหรับใช้กับโปรเจกต์ของคุณเอง และ `.claude/skills/<skill-name>/SKILL.md` ภายใน repository ซึ่ง commit เพื่อแชร์ได้ คุณปล่อยให้เอเจนต์เลือก skill เอง หรือพิมพ์ `/skill-name` ก็ได้

ตำแหน่งอาจเปลี่ยนได้และผลิตภัณฑ์อื่นต่างออกไป ภาพรวมของ Anthropic ยังระบุว่า custom skill ไม่ซิงก์ข้ามกันระหว่าง claude.ai, API และ Claude Code ถ้าคุณเพิ่งเริ่มใช้เครื่องมือนี้ ให้เริ่มที่ [คู่มือ Claude Code สำหรับมือใหม่](@guide:claude-code)

## ทดสอบว่าถูกเรียกใช้

เปิดเซสชันใหม่เพื่อไม่ให้แชตก่อนหน้าช่วย แล้วลอง

| คุณพิมพ์ | skill ควรถูกโหลดไหม |
| --- | --- |
| "เขียนรายงานประจำสัปดาห์จากบันทึกเหล่านี้" | ใช่ |
| "สรุปงานที่ฉันทำเสร็จสัปดาห์นี้" | ใช่ |
| "สรุปบทความวิจัยนี้" | ไม่ |
| "status code คืออะไร" | ไม่ |

ถ้าไม่ถูกโหลด ให้เพิ่มคำที่คุณใช้จริงลงในคำอธิบาย และยืนยันว่าไฟล์อยู่ในตำแหน่งที่ถูกโหลด โดย frontmatter เริ่มที่บรรทัดแรก ถ้าถูกโหลดบ่อยเกินไป ให้เขียนคำอธิบายให้แคบลง ใน Claude Code skill ที่มีผลข้างเคียงตั้ง `disable-model-invocation: true` ได้ เพื่อให้คุณเท่านั้นเป็นผู้เริ่ม

การเรียกใช้เป็นเพียงครึ่งหนึ่งของการทดสอบ ให้เปรียบเทียบผลลัพธ์เมื่อมีและไม่มี skill บนข้อมูลนำเข้าชุดเล็กชุดเดียวกัน วิธีใน [LLM evaluation สำหรับมือใหม่](@guide:llm-eval) ใช้กับเรื่องนี้ได้

## ความปลอดภัยก่อนติดตั้ง

skill คือคำสั่ง และอาจมีโค้ดด้วย ให้ปฏิบัติกับการติดตั้ง skill เหมือนการติดตั้งซอฟต์แวร์

- ใช้ skill ที่คุณเขียนเอง หรือมาจากแหล่งที่คุณไว้ใจ
- อ่านทุกไฟล์ รวมถึงสคริปต์ เพื่อหาการเรียกเครือข่ายหรือการเข้าถึงไฟล์ที่วัตถุประสงค์ไม่ได้อธิบาย
- ระวัง skill ที่ดึงเนื้อหาจากภายนอก ซึ่งอาจพา[คำสั่งที่ถูกแทรกไว้](@guide:prompt-injection) เข้ามา
- อย่าใส่รหัสผ่านหรือคีย์ในไฟล์ skill
- ตรวจเครื่องมือที่อนุมัติล่วงหน้าอย่างรอบคอบ ฟิลด์ `allowed-tools` ถูกระบุในข้อกำหนดว่าเป็นฟีเจอร์ทดลอง ใน Claude Code skill ที่อยู่ใน repository ใช้ฟิลด์นี้เพื่อรันเครื่องมือโดยไม่ถามคุณได้ จึงควรตรวจก่อนทำงานใน repository ของคนอื่น
- มองหาบรรทัดที่ขึ้นต้นด้วย `!` ตามด้วยคำสั่ง หรือบล็อกโค้ดที่เปิดด้วย backtick สามตัวและ `!` Claude Code สามารถรันสิ่งเหล่านี้ก่อนที่โมเดลจะอ่าน skill

นิสัยใน [การตรวจโค้ดที่ AI เขียน](@guide:review-ai-code) ใช้ได้กับสคริปต์ที่แนบมาด้วย สำหรับสรุปหน้าเดียวของตัวเครื่องมือ ดู [สรุปคำสั่ง Claude Code](@res:claude-code)

## เจาะลึก

**เขียนกรณีทดสอบตั้งแต่เนิ่น ๆ** Anthropic แนะนำให้รันงานโดยไม่มี skill ก่อน จดจุดที่พลาด สร้างสถานการณ์ทดสอบสองสามกรณี แล้วเขียนเพียงเท่าที่พอจะปิดช่องว่างเหล่านั้น

**ให้การอ้างอิงลึกเพียงชั้นเดียว** ลิงก์ไฟล์ประกอบจาก `SKILL.md` โดยตรง ไฟล์ที่ชี้ต่อกันเป็นทอด ๆ อาจถูกอ่านเพียงบางส่วน

**ใช้สคริปต์กับขั้นตอนที่เปราะบาง** สคริปต์ที่ทดสอบแล้วทำงานเหมือนกันทุกครั้ง และมีเพียงผลลัพธ์ที่ต้องเข้าสู่บริบท บอกให้ชัดว่าเอเจนต์ควรรันสคริปต์หรือแค่อ่าน

**ใส่ใจสภาพแวดล้อม** สคริปต์ที่รันได้บนแล็ปท็อปของคุณอาจล้มเหลวที่อื่น ภาพรวมระบุว่า skill บน Claude API ไม่มีการเข้าถึงเครือข่าย และติดตั้งแพ็กเกจขณะรันไม่ได้

## คำถามที่พบบ่อย

### ต้องเขียนโค้ดเป็นไหมถึงจะเขียน skill ได้

ไม่ต้อง skill อาจเป็นไฟล์ Markdown ไฟล์เดียว สคริปต์เป็นส่วนเสริม

### skill เหมือนกับเอเจนต์ไหม

ไม่เหมือน [เอเจนต์](@guide:agents) คือสิ่งที่วางแผนและลงมือทำ ส่วน skill คือความรู้และขั้นตอนที่เอเจนต์โหลดได้

### skill จะถูกทำตามเสมอไหม

ไม่เสมอ มันเป็นแนวทางสำหรับโมเดล เอเจนต์อาจไม่โหลด หรืออาจไม่ทำตามทุกบรรทัด ขีดจำกัดที่เข้มงวดให้บังคับด้วยสิทธิ์หรือโค้ด

### skill ของฉันจะใช้กับเครื่องมืออื่นได้ไหม

รูปแบบพื้นฐานของ `SKILL.md` ใช้ร่วมกัน แต่ฟิลด์เสริม ตำแหน่งไฟล์ และเครื่องมือที่มีให้ต่างกัน ทดสอบในทุกผลิตภัณฑ์ที่คุณจะใช้
