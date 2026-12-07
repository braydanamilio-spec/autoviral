---
id: claude-code
title: เซสชันแรกของ Claude Code: ทัวร์พร้อมคำอธิบายและชีตสรุป
description: เซสชันแรกของ Claude Code พร้อมคำอธิบายประกอบ มีคำสั่งจริงและคำสั่งสแลช นิสัยที่ปลอดภัย รูปแบบพรอมต์สำหรับงานเขียนโค้ด และเช็กลิสต์สำหรับพิมพ์
date: 2026-11-24
updated: 2026-12-02
verified: 2026-12-02
format: session-transcript
tags: claude code | คำสั่งสแลช | cli | มือใหม่ | ขั้นตอนเขียนโค้ด
value: เซสชันแรกที่อธิบายทีละบรรทัด ทุกคำสั่งตรวจกับเอกสารทางการของ Claude Code แล้ว พร้อมรูปแบบพรอมต์และนิสัยด้านความปลอดภัย
image: /img/resources/claude-code-cheat-sheet.svg
image_alt: เซสชันเทอร์มินัลพร้อมคำอธิบายประกอบ แสดง claude คำถามภาพรวม แผน การตรวจ diff และการ commit
---

เซสชันแรกของ Claude Code ทำเสร็จได้ในราวสิบนาที และคุณค่าส่วนใหญ่มาจากห้าขั้น: เริ่มใน Git repo ที่สะอาด ถามคำถามแบบอ่านอย่างเดียว วางแผนก่อนแก้ไข แก้เล็ก ๆ หนึ่งอย่าง และอ่าน diff หน้านี้พาเดินผ่านเซสชันตัวอย่างหนึ่งทีละบรรทัด แล้วรวบรวมคำสั่งและนิสัยไว้ในชีตสรุป คำสั่งและฟีเจอร์เปลี่ยนได้ ทุกคำสั่งในหน้านี้จึงตรวจกับเอกสารทางการเมื่อ 2026-12-02

![เซสชันแรกพร้อมคำอธิบาย: claude คำถามภาพรวม /init แผน การแก้เล็ก ๆ /diff commit|หนึ่งเซสชันใน 6 ขั้น แต่ละขั้นอธิบายไว้ด้านล่าง](/img/resources/claude-code-cheat-sheet.svg)

## ก่อนเริ่มเซสชัน

คุณต้องมีเทอร์มินัล โปรเจกต์ และการสมัครใช้ Claude บัญชี Console หรือผู้ให้บริการคลาวด์ที่รองรับ คู่มือเริ่มต้นในเอกสารลิสต์คำสั่งติดตั้งของแต่ละระบบ บน macOS, Linux และ WSL ตัวติดตั้งแบบเนทีฟคือ:

```bash
curl -fsSL https://claude.ai/install.sh | bash
claude --version
```

ถ้า `claude --version` แสดงหมายเลขเวอร์ชันตามด้วย `(Claude Code)` แสดงว่าสำเร็จ ถ้าเชลล์บอกว่าไม่พบคำสั่ง แปลว่าโฟลเดอร์ติดตั้งไม่อยู่ใน PATH เอกสารมีวิธีแก้ ให้ยึดคำแนะนำทางการล่าสุดมากกว่าสำเนาใด ๆ รวมถึงหน้านี้

จากนั้นตรวจให้แน่ใจว่าโปรเจกต์เป็น Git repository ที่ commit สะอาด นั่นคือปุ่มเลิกทำของคุณ

```bash
cd ~/projects/shop-api
git status
```

## เซสชันตัวอย่างพร้อมคำอธิบาย

นี่คือเซสชัน**ตัวอย่างประกอบ** คำตอบเป็นการสรุปความแบบย่อ ไม่ใช่การบันทึกจริง และผลลัพธ์ของคุณจะต่างออกไป แต่คำสั่งเป็นของจริง บรรทัดที่ขึ้นต้นด้วย `>` คือสิ่งที่คุณพิมพ์ใน Claude Code บรรทัดที่ขึ้นต้นด้วย `#` คือหมายเหตุของเรา

```text
$ claude
# Starts interactive mode from the project folder. On first use
# it asks you to log in through the browser.

> what does this project do?
> where is the main entry point?
# Read-only questions first. Claude reads files as needed; you
# do not paste context. You learn whether it understood the repo
# before it can break anything.

> /init
# Creates a starting CLAUDE.md for the project. Open it and
# edit it: keep what is true and short, delete the rest.

> /plan fix the discount bug in checkout
# Enters plan mode with a task. Claude proposes steps and does
# not edit files yet. Read the plan. Say "step 2 is too broad,
# change only discount.py" before approving.

> Goal: apply_discount() should never return a negative total.
> Symptom: order of 20 with a 25 coupon returns -5.
> Files: shop/discount.py, tests/test_discount.py
> Boundaries: do not touch the payment module.
> Verify: run pytest tests/test_discount.py
# The prompt pattern from the cheat sheet below. Claude changes
# the code and runs the verification you named.

> /diff
# Shows the working-tree changes, including what Claude edited.
# Read them like a pull request from a new teammate.

> commit this with a short message
# Git in plain language. You can also run git yourself.

> /clear
# Starts a new conversation with empty context for the next,
# unrelated task. Bring the old one back with /resume.
```

แต่ละขั้นให้อะไรคุณ:

1. **`claude`** เริ่มเซสชันในโฟลเดอร์ปัจจุบัน รูปแบบอื่นจากเอกสาร: `claude "task"` เริ่มพร้อมพรอมต์ `claude -p "query"` รันครั้งเดียวแล้วออก `claude -c` ต่อบทสนทนาล่าสุดในไดเรกทอรีนี้ `claude -r` กลับไปบทสนทนาก่อนหน้า
2. **คำถามแบบอ่านอย่างเดียว** ตัวอย่างแรกในเอกสารเองคือ "what does this project do?" และ "explain the folder structure" ถ้าคำตอบผิด ปัญหาจริงอยู่ที่ CLAUDE.md หรือโครงสร้างโฟลเดอร์ของคุณ
3. **`/init`** ตามเอกสารอ้างอิงคำสั่ง มันเริ่มต้นโปรเจกต์ด้วยคู่มือ CLAUDE.md CLAUDE.md คือคำสั่งที่คุณเขียนให้ Claude และโหลดทุกเซสชัน ให้เขียนสั้นและถูกต้อง
4. **`/plan`** เข้าโหมดวางแผนจากพรอมต์ พร้อมคำอธิบายงานที่ใส่หรือไม่ใส่ก็ได้ ใช้กับงานใหญ่หรือเสี่ยง
5. **รูปแบบพรอมต์** บรรทัดมีป้ายห้าบรรทัดช่วยตัดการเดาไปได้เกือบหมด
6. **`/diff` และเทสต์** การที่ Claude พูดว่า "เสร็จแล้ว" ไม่ใช่หลักฐาน หน้า best practices ของเอกสารบอกตรง ๆ ว่า ให้ Claude มีการตรวจให้รัน เทสต์ของคุณคือการตรวจนั้น

## รูปแบบพรอมต์

```text
Goal: [what should work]
Symptom or context: [what happens now]
Files: [relevant paths]
Boundaries: [what not to touch]
Verify: [which tests or commands to run]
```

สำหรับงานใหญ่ ให้เพิ่มว่า "Propose a plan first. Do not edit anything yet." เคล็ดลับในเอกสารมีใจความเดียวกัน: ให้เจาะจง "Fix the login bug where users see a blank screen after entering wrong credentials" ดีกว่า "fix the bug"

## ชีตสรุปคำสั่ง

| คำสั่ง | สิ่งที่ทำ (ตามเอกสารอ้างอิงคำสั่ง) |
| --- | --- |
| `/help` | แสดงคำสั่งที่ใช้ได้ |
| `/init` | เริ่มต้นโปรเจกต์ด้วยคู่มือ CLAUDE.md |
| `/plan [description]` | เข้าโหมดวางแผน จะใส่งานด้วยหรือไม่ก็ได้ |
| `/diff` | ตรวจการเปลี่ยนแปลงใน working tree รวมถึงสิ่งที่ Claude แก้ |
| `/context` | แสดงการใช้บริบทปัจจุบันเป็นตารางสี |
| `/compact [instructions]` | สรุปบทสนทนาเพื่อคืนพื้นที่บริบท |
| `/clear` | เริ่มบทสนทนาใหม่ด้วยบริบทว่าง |
| `/resume [session]` | กลับไปบทสนทนาด้วย ID หรือชื่อ หรือเปิดตัวเลือก |
| `/rewind` | ย้อนบทสนทนาและ/หรือโค้ดไปยังจุดก่อนหน้า |
| `/model [model]` | สลับโมเดลและบันทึกเป็นค่าเริ่มต้นสำหรับเซสชันใหม่ |
| `/memory` | แก้ไฟล์ CLAUDE.md และการตั้งค่า auto memory |
| `/permissions` | จัดการกฎ allow, ask และ deny สำหรับเครื่องมือ |

พิมพ์ `/` เพื่อดูทุกอย่างที่คุณใช้ได้ รายการขึ้นกับเวอร์ชัน ปลั๊กอิน และ skill ของคุณ ทางลัดจากคู่มือเริ่มต้น: Tab เติมคำอัตโนมัติ ลูกศรขึ้นเรียกประวัติ `Shift+Tab` สลับโหมดสิทธิ์

## นิสัยด้านความปลอดภัย

- **commit ก่อน แล้วแตกบรานช์สำหรับการทดลอง** เมื่อนั้นการแก้ที่ผิดทุกครั้งอยู่ห่างแค่ `git restore` หนึ่งคำสั่ง `/rewind` ยังย้อนจุดเช็กพอยต์ของบทสนทนาและโค้ดได้ด้วย
- **รู้ว่าอยู่ในโหมดสิทธิ์ไหน** หน้า best practices บอกว่าเซสชันเทอร์มินัลใหม่เริ่มในโหมดอัตโนมัติ ซึ่งตัวจัดประเภทอนุมัติการกระทำปกติและบล็อกการกระทำเสี่ยง องค์กรของคุณอาจเปลี่ยนได้ กด `Shift+Tab` เพื่อดูหรือเปลี่ยนโหมด ใส่กฎ "ห้ามเด็ดขาด" ของคุณไว้ในกฎ deny ไม่ใช่ในความหวัง: ใช้ `/permissions`
- **อ่านคำสั่งก่อนอนุมัติ** โดยเฉพาะการลบ `sudo` และการติดตั้ง เมื่อถูกถาม
- **ไม่เก็บความลับในไฟล์ที่ Claude อ่านได้** ใช้ตัวแปรสภาพแวดล้อม และเก็บคีย์จริงไว้นอก repo
- **ระวังข้อความที่ไม่น่าเชื่อถือ** issue หน้าเว็บ และล็อกที่วางลงมาอาจมีคำสั่งที่มุ่งหมายถึง AI ให้มองมันเป็นข้อมูล
- **รันเทสต์และอ่าน `git diff` ก่อน commit**

## ข้อผิดพลาดที่พบบ่อย

- เริ่มใน repo ที่ไม่สะอาด แล้วไม่รู้ว่าการเปลี่ยนแปลงไหนเป็นของ Claude
- แก้ CLAUDE.md ที่ใหญ่โตจนไม่มีใครดูแลให้ถูกต้อง
- ขอให้ "แก้ทุกอย่าง" แทนที่จะขอการแก้เล็ก ๆ หนึ่งอย่าง
- ไม่เคลียร์บริบทระหว่างงานที่ไม่เกี่ยวกัน รายละเอียดเก่าจึงรั่วเข้าคำตอบใหม่

## เจาะลึก

**บริบทคืองบประมาณ:** ทุกเซสชันเริ่มด้วย context window ใหม่ ใช้ `/context` ดูการใช้งาน `/compact` สรุปงานยาว (ใส่คำสั่งเน้นจุดได้) และ `/clear` ระหว่างงานที่ไม่เกี่ยวกัน เอกสารบอกว่าบทสนทนาถูกบีบอัดอัตโนมัติก่อน window เต็มด้วย การบีบอัดเองจึงมีไว้เพื่อกำหนดว่าจะเก็บอะไร

**CLAUDE.md กับ auto memory:** CLAUDE.md เป็นของคุณ: มาตรฐานโค้ด ขั้นตอนทำงาน สถาปัตยกรรม ส่วน auto memory คือบันทึกที่ Claude เขียนเองจากการแก้ของคุณ ดูขอบเขตและขีดจำกัดการโหลดในเอกสารเรื่องหน่วยความจำ และ[คู่มือตั้งค่า CLAUDE.md](@guide:claude-md-project-setup) ของเรา

**กฎที่ห้ามมีข้อยกเว้น** ควรอยู่ในกฎ deny, แซนด์บอกซ์ หรือ hook ไม่ใช่ในพรอมต์ วิจารณญาณของโมเดลอาจผิดได้ เอกสารก็พูดเช่นนี้เกี่ยวกับโหมดอัตโนมัติเอง

**เมื่อคำแนะนำนี้ไม่เหมาะ:** หน้านี้ครอบคลุม CLI บนเทอร์มินัล เวอร์ชันเดสก์ท็อป เว็บ และ IDE มีหน้าตาต่างกัน และแพ็กเกจ ความพร้อมใช้ และค่าเริ่มต้นก็ต่างกันตามบัญชีและองค์กร

## คำถามที่พบบ่อย

### ต้องรู้ Git ก่อนไหม
รู้พอจะ commit และดู diff ได้ commit ก่อนเริ่มเพื่อให้เลิกทำได้ และขอให้ Claude อธิบายคำสั่ง Git ที่คุณไม่เข้าใจ

### `/clear` กับ `/compact` ต่างกันอย่างไร
`/clear` เริ่มบทสนทนาใหม่ด้วยบริบทว่าง `/compact` คงบทสนทนาเดิมไว้แต่สรุปมันเพื่อคืนพื้นที่ ใช้ `/clear` ระหว่างงานที่ไม่เกี่ยวกัน และ `/compact` ภายในงานยาวงานเดียว

### เอาบทสนทนาที่เคลียร์ไปแล้วกลับมาได้อย่างไร
ใช้ `/resume` หรือเริ่มด้วย `claude -r` ส่วน `claude -c` ต่อบทสนทนาล่าสุดในไดเรกทอรีปัจจุบัน

### ปล่อยให้มันรันคำสั่งปลอดภัยไหม
ขึ้นกับโหมดสิทธิ์และกฎ deny ของคุณ อ่านสิ่งที่ถูกขออนุมัติ เก็บความลับให้ไกลมือ และตรวจ diff กับเทสต์ก่อน commit

### ทำไมรายการคำสั่งของฉันต่างจากหน้านี้
คำสั่งต่างกันตามเวอร์ชัน แพลตฟอร์ม แพ็กเกจ ปลั๊กอิน และ skill พิมพ์ `/help` หรือ `/` ในเซสชันของคุณเพื่อดูรายการจริง

**แหล่งอ้างอิง (ตรวจเมื่อ 2026-12-02)**

- [Claude Code docs: Quickstart](https://code.claude.com/docs/en/quickstart)
- [Claude Code docs: Commands reference](https://code.claude.com/docs/en/commands.md)
- [Claude Code docs: Best practices](https://code.claude.com/docs/en/best-practices.md)
- [Claude Code docs: How Claude remembers your project (CLAUDE.md)](https://code.claude.com/docs/en/memory)

## บทความที่เกี่ยวข้อง

- [คู่มือ Claude Code](@guide:claude-code)
- [ตั้งค่า CLAUDE.md ให้โปรเจกต์](@guide:claude-md-project-setup)
- [context window คืออะไร](@guide:context)
- [เลือกโมเดล AI](@guide:choosing-an-ai-model)
- [MCP คืออะไร](@guide:mcp)

## เช็กลิสต์สำหรับพิมพ์ {#print}

### เซสชันแรก

- [ ] โปรเจกต์อยู่ใน Git repository และ commit แล้ว
- [ ] ฉันติดตั้ง Claude Code ตามคำแนะนำทางการล่าสุด
- [ ] ฉันเริ่มโปรแกรมจากโฟลเดอร์โปรเจกต์ด้วย `claude`
- [ ] ฉันขอภาพรวมของโปรเจกต์แบบอ่านอย่างเดียวก่อน
- [ ] ฉันรัน `/init` และแก้ CLAUDE.md ที่สร้างขึ้น
- [ ] ฉันแก้เล็ก ๆ หนึ่งอย่างและตรวจ diff

### คำสั่ง (พิมพ์ `/help` เพื่อดูรายการปัจจุบัน)

| คำสั่ง | ใช้ทำอะไร |
| --- | --- |
| `/help` | แสดงรายการคำสั่ง |
| `/init` | สร้าง CLAUDE.md เริ่มต้น |
| `/clear` | เริ่มใหม่สำหรับงานใหม่ |
| `/compact` | สรุปเซสชันที่ยาว |
| `/model` | เลือกโมเดล |

### รูปแบบพรอมต์สำหรับโค้ด

```text
Goal: [what should work]
Symptom or context: [what happens now]
Files: [relevant paths]
Boundaries: [what not to touch]
Verify: [which tests or commands to run]
```

สำหรับงานใหญ่ ให้เพิ่มว่า "Propose a plan first. Do not edit anything yet."

### ความปลอดภัย

- [ ] commit ก่อนแก้ครั้งใหญ่ และใช้บรานช์สำหรับการทดลอง
- [ ] อ่านทุกคำสั่งก่อนอนุมัติ โดยเฉพาะการลบ sudo และการติดตั้ง
- [ ] ไม่เก็บความลับในไฟล์ที่เครื่องมืออ่านได้ ใช้ตัวแปรสภาพแวดล้อม
- [ ] รันเทสต์และอ่าน `git diff` ก่อน commit
- [ ] ระวังข้อความที่ไม่น่าเชื่อถือจาก issue และหน้าเว็บ

### รักษาบริบทให้กระชับ

- [ ] `/clear` ระหว่างงานที่ไม่เกี่ยวกัน
- [ ] `/compact` เมื่องานยาวมีประวัติที่ใหญ่
- [ ] เก็บ CLAUDE.md ให้สั้นและถูกต้อง

คำสั่งและฟีเจอร์เปลี่ยนได้ เอกสารทางการคือแหล่งความจริง
