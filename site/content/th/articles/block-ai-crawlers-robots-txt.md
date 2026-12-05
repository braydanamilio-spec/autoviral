---
id: ai-crawlers
title: บล็อกบอต AI ด้วย robots.txt โดยยังอยู่ในการค้นหา AI
description: บอต AI ตัวไหนใช้ฝึกโมเดล ตัวไหนใช้ค้นหา พร้อม robots.txt ที่คัดลอกได้และสคริปต์ Python ตรวจสอบ เพราะไลบรารีมาตรฐานตอบต่างกันได้ตามเวอร์ชัน
order: 201
category: workflows
tags: robots.txt|บอต AI|SEO
tagkeys: robots-txt|ai-crawlers|seo
flow: เลือกเป้าหมาย>ค้นชื่อบอต>เขียน robots.txt>รันตัวตรวจ>อ่านล็อกเซิร์ฟเวอร์
glance: บอตฝึกโมเดล=GPTBot, ClaudeBot|บอตค้นหา=OAI-SearchBot, Claude-SearchBot|ไม่ใช่=เกราะความปลอดภัย
anchors: บล็อกบอต AI|robots.txt สำหรับบอต AI|บล็อก GPTBot|llms.txt คืออะไร
sources: OpenAI: Overview of crawlers|https://developers.openai.com/api/docs/bots;;Anthropic: web crawling and how to block it|https://support.claude.com/en/articles/8896518-does-anthropic-crawl-data-from-the-web-and-how-can-site-owners-block-the-crawler;;Google: common crawlers|https://developers.google.com/search/docs/crawling-indexing/google-common-crawlers;;Perplexity: crawlers|https://docs.perplexity.ai/guides/bots;;RFC 9309: Robots Exclusion Protocol|https://www.rfc-editor.org/rfc/rfc9309;;Python: urllib.robotparser|https://docs.python.org/3/library/urllib.robotparser.html;;Google: AI features and your website|https://developers.google.com/search/docs/appearance/ai-features;;The llms.txt proposal|https://llmstxt.org/
related: safety, mcp, tokens
level: เริ่มต้น
value: robots.txt ที่แยกบอตฝึกโมเดลออกจากบอตค้นหา ตัวจับคู่กฎตาม RFC 9309 ที่รันได้ และผลวัดจริงว่า Python 3.9.6 กับ 3.15.2 อ่านไฟล์เดียวกันต่างกัน
format: mini-project
opening: question
date: 2026-12-08
publish_at: 2026-12-08T02:00
verified: 2026-12-05
code_test: run
approved: 2026-12-05 owner standing rule 2026-12-04: web articles publish when QA passes; translation reviewed by a separate AI agent (owner decision 2026-12-05 relayed by coordinating session: no native review)
---

จะกันงานเขียนของคุณออกจากข้อมูลฝึก AI แต่ยังถูกอ้างอิงเวลาคนถาม ChatGPT หรือ Claude ได้อย่างไร คำตอบสั้นๆ คือ ใน `robots.txt` ให้**บล็อกบอตฝึกโมเดล** (`GPTBot`, `ClaudeBot` และโทเคน `Google-Extended`) และ**ปล่อยบอตค้นหาไว้** (`OAI-SearchBot`, `Claude-SearchBot`, `PerplexityBot`) วางไฟล์นี้ไว้ที่รากของโดเมน

```text
# Training crawlers: blocked
User-agent: GPTBot
User-agent: ClaudeBot
User-agent: Google-Extended
Disallow: /

# Everyone else, including AI search bots
User-agent: *
Disallow: /private/

Sitemap: https://example.com/sitemap.xml
```

เปลี่ยน `/private/` และที่อยู่ sitemap เป็นของคุณ ถ้าชอบกรอกแบบฟอร์ม ใช้[ตัวสร้าง robots.txt และ llms.txt](/th/apps/llms-txt-robots-generator/) ของเราได้

## บอตแต่ละตัวทำอะไร

ตารางนี้สรุปจากเอกสารของแต่ละบริษัทเอง อ่านเมื่อวันที่ 5 ธันวาคม 2026 ชื่อและนโยบายเปลี่ยนได้ จึงควรเปิดแหล่งที่มาก่อนแก้ไฟล์ที่ใช้งานจริง

| ชื่อใน robots.txt | บริษัท | จุดประสงค์ตามเอกสาร | หมายเหตุ |
| --- | --- | --- | --- |
| `GPTBot` | [OpenAI](https://developers.openai.com/api/docs/bots) | เนื้อหาที่อาจใช้ฝึกโมเดล | ตั้งค่าแยกจากบอตค้นหา |
| `OAI-SearchBot` | OpenAI | แสดงหน้าเว็บใน ChatGPT search | ถ้าปฏิเสธ คุณจะหายจากคำตอบการค้นหา แต่ลิงก์นำทางอาจยังอยู่ |
| `ChatGPT-User` | OpenAI | ดึงหน้าตามที่ผู้ใช้ขอ | robots.txt "อาจไม่มีผล" |
| `ClaudeBot` | [Anthropic](https://support.claude.com/en/articles/8896518-does-anthropic-crawl-data-from-the-web-and-how-can-site-owners-block-the-crawler) | เนื้อหาที่อาจนำไปใช้ฝึกโมเดล | รองรับ `Crawl-delay` |
| `Claude-SearchBot` | Anthropic | ปรับปรุงผลการค้นหา | การบล็อกอาจทำให้ถูกมองเห็นน้อยลง |
| `Claude-User` | Anthropic | ดึงหน้าเพื่อตอบผู้ใช้ | การบล็อกจะหยุดการดึงนั้น |
| `Google-Extended` | [Google](https://developers.google.com/search/docs/crawling-indexing/google-common-crawlers) | ฝึกโมเดล Gemini ในอนาคต และ [grounding ในผลิตภัณฑ์ Gemini](https://developers.google.com/crawling/docs/google-extended) ไม่มีผลต่อ Google Search | ไม่มี HTTP user agent แยก การบล็อกอาจทำให้คุณไม่เป็นแหล่งอ้างอิงในนั้น |
| `PerplexityBot` | [Perplexity](https://docs.perplexity.ai/guides/bots) | ผลการค้นหาของ Perplexity | ระบุว่าไม่ใช้ฝึก foundation model |
| `Perplexity-User` | Perplexity | ดึงหน้าตามที่ผู้ใช้ขอ | ระบุว่าโดยทั่วไปไม่สนใจ robots.txt |

แถวที่ผู้ใช้เป็นคนสั่งแสดงให้เห็นข้อจำกัด robots.txt ไม่ได้รับประกันว่าจะไม่มีเครื่องใดอ่านหน้าเว็บเลย

## สามอย่างที่ robots.txt ทำไม่ได้

- **ไม่ใช่ระบบความปลอดภัย** [RFC 9309](https://www.rfc-editor.org/rfc/rfc9309) ระบุว่ากฎเหล่านี้ไม่ใช่รูปแบบของการอนุญาตเข้าถึง ข้อมูลส่วนตัวต้องอยู่หลังการล็อกอิน
- **ไม่ได้ลบหน้าออกจาก Google** [Google](https://developers.google.com/search/docs/crawling-indexing/robots/intro) บอกว่า URL ที่ถูกบล็อกยังอาจถูกจัดทำดัชนีได้ถ้ามีที่อื่นลิงก์มา ให้ใช้ `noindex` หรือรหัสผ่านแทน
- **ไม่ดึงข้อมูลที่เก็บไปแล้วกลับมา** Anthropic อธิบายว่าการบล็อก `ClaudeBot` เป็นสัญญาณให้กันเนื้อหา**ในอนาคต**ออกจากชุดข้อมูลฝึก

## กับดักเรื่องลำดับกฎ

RFC 9309 กำหนดว่า**กฎที่ตรงกันยาวที่สุด**เป็นผู้ชนะ และเมื่อ `Allow` กับ `Disallow` เท่ากัน ควรใช้ `Allow` หลายคนเข้าใจว่าบรรทัดแรกชนะ

เรานำไฟล์เดียวกันไปรันผ่าน `urllib.robotparser` จาก[ไลบรารีมาตรฐานของ Python](https://docs.python.org/3/library/urllib.robotparser.html) ไฟล์นี้เขียน `Disallow: /private/` ไว้ก่อน `Allow: /private/press/`

| Python | บอตค้นหาอ่าน `/private/press/a` ได้ไหม |
| --- | --- |
| 3.9.6 | ไม่ได้ (กฎที่มาก่อนชนะ) |
| 3.15.2 | ได้ (ตรงกันยาวที่สุด) |

เราทดสอบเพียงสองเวอร์ชันนี้บน macOS ประเด็นในทางปฏิบัติคือ อย่าเชื่อตัวตรวจจนกว่าจะรู้ว่ามันจับคู่กฎอย่างไร เพื่อให้ปลอดภัยกับการอ่านทั้งสองแบบ ให้วางบรรทัด `Allow` ที่แคบ**ไว้ก่อน** `Disallow` ที่กว้าง

## ตรวจไฟล์ของคุณในห้านาที

สคริปต์ด้านล่างใช้เฉพาะไลบรารีมาตรฐาน แทน `ROBOTS` ด้วยไฟล์ของคุณแล้วรัน `python3 check_robots.py` คอลัมน์ `rfc` คือตัวจับคู่สั้นๆ ที่เราเขียนจาก RFC 9309 (พอสำหรับ `*` และ `$`) คอลัมน์ `stdlib` คือคำตอบจาก Python ของคุณ

```python
import re
from urllib import robotparser

ROBOTS = """\
User-agent: GPTBot
Disallow: /

User-agent: OAI-SearchBot
User-agent: Claude-SearchBot
User-agent: *
Disallow: /private/
Allow: /private/press/
"""

def groups(text):
    out, agents, rules = [], [], []
    for line in text.splitlines():
        line = line.split("#")[0].strip()
        if ":" not in line:
            continue
        key, value = [x.strip() for x in line.split(":", 1)]
        key = key.lower()
        if key == "user-agent":
            if rules:
                out.append((agents, rules))
                agents, rules = [], []
            agents.append(value.lower())
        elif key in ("allow", "disallow"):
            rules.append((key, value))
    out.append((agents, rules))
    return out

def allowed(text, bot, path):
    g = groups(text)
    rules = [r for a, rs in g if bot.lower() in a for r in rs]
    if not any(bot.lower() in a for a, _ in g):
        rules = [r for a, rs in g if "*" in a for r in rs]
    best = (0, True)
    for kind, pattern in rules:
        if not pattern:
            continue
        regex = re.escape(pattern).replace(r"\*", ".*").replace(r"\$", "$")
        if re.match(regex, path):
            best = max(best, (len(pattern), kind == "allow"))
    return best[1]

def stdlib(text, bot, path):
    p = robotparser.RobotFileParser()
    p.parse(text.splitlines())
    return p.can_fetch(bot, "https://example.com" + path)

for bot in ["GPTBot", "OAI-SearchBot", "Claude-SearchBot", "ClaudeBot", "PerplexityBot"]:
    for path in ["/guide/", "/private/a", "/private/press/a"]:
        print(f"{bot:17} {path:17} rfc={allowed(ROBOTS, bot, path)!s:5} stdlib={stdlib(ROBOTS, bot, path)}")

```

สิ่งที่ควรดูในไฟล์ตัวอย่าง (ค่าของคุณขึ้นกับกฎของคุณเอง) คือ `GPTBot` ควรเป็น `False` ทุกพาธ และ `OAI-SearchBot` ควรเป็น `True` สำหรับ `/guide/` ถ้าสองคอลัมน์ต่างกัน แปลว่าผลของไฟล์ขึ้นกับว่าใครเป็นผู้อ่าน ให้จัดลำดับบรรทัดใหม่

จุดที่พลาดได้ง่าย เมื่อบอตมีกลุ่มของตัวเอง มันจะใช้**เฉพาะ**กลุ่มนั้นและไม่รวมกฎของ `*` ในตัวอย่างข้างบน `GPTBot` ถูกบล็อกทุกที่ จึงไม่เสียอะไร ถ้าคุณสร้างกลุ่มเพียงเพื่อเพิ่ม `Crawl-delay` ให้คัดลอกบรรทัด `Disallow` เข้าไปด้วย

## จำเป็นต้องมี llms.txt ไหม

[llms.txt](https://llmstxt.org/) เป็น**ข้อเสนอ**ที่เผยแพร่ในเดือนกันยายน 2024 คือไฟล์ Markdown ซึ่งปกติอยู่ที่รากของเว็บไซต์ มีหัวข้อ H1 ที่บังคับ ตามด้วยบทสรุปและรายการลิงก์ที่จะมีหรือไม่ก็ได้ มันไม่บล็อกอะไรเลย

สำหรับ Google Search [เอกสารทางการ](https://developers.google.com/search/docs/appearance/ai-features)ระบุว่าไม่ได้ใช้ไฟล์เหล่านี้ และไม่ช่วยหรือทำร้ายอันดับ ให้มองเป็นของเสริมสำหรับเครื่องมือที่เลือกอ่าน ไม่ใช่เคล็ดลับ SEO

## เจาะลึก

หลังนำขึ้นใช้งาน เปิด `https://example.com/robots.txt` (ใช้โดเมนของคุณ) แล้วยืนยันว่าเซิร์ฟเวอร์ส่งข้อความที่ถูกต้อง ตาม RFC 9309 ครอว์เลอร์ไม่ควรใช้สำเนาแคชเกิน 24 ชั่วโมง เว้นแต่เข้าถึงไฟล์ไม่ได้ และ OpenAI ระบุว่าการเปลี่ยนแปลงด้านการค้นหาใช้เวลาประมาณ 24 ชั่วโมง

จากนั้นอ่านล็อกเซิร์ฟเวอร์ สตริง user agent ปลอมได้ ถ้าคุณกรองที่ไฟร์วอลล์ ให้เทียบกับรายการ IP ที่บริษัทเผยแพร่ (OpenAI และ Perplexity มีให้) Anthropic ระบุว่าการบล็อก IP อาจไม่รักษาการปฏิเสธของคุณได้อย่างน่าเชื่อถือ

อ่านต่อ: [ใช้ AI อย่างปลอดภัย](@guide:safety), [โทเคนคืออะไร](@guide:tokens), [MCP คืออะไร](@guide:mcp), การตั้งค่าความเป็นส่วนตัวของ AI และ[อาการหลอนของ AI](@guide:hallucination)

→ [คุณต้องใช้ AI เอเจนต์จริงไหม: แผนผังตัดสินใจ](@guide:agents)

## คำถามที่พบบ่อย

### บล็อก GPTBot แล้วจะเสียทราฟฟิกจาก ChatGPT ไหม

OpenAI ระบุว่า `GPTBot` และ `OAI-SearchBot` ตั้งค่าแยกกัน การบล็อกตัวแรกและอนุญาตตัวที่สองเป็นการตั้งค่าที่ใช้ได้

### บล็อก Google-Extended แล้วอันดับ Google จะเสียไหม

Google อธิบายว่า `Google-Extended` เป็นโทเคนควบคุม แยกจาก `Googlebot` ที่ให้บริการ Search อย่าบล็อก `Googlebot` ถ้าคุณอยากอยู่บน Google

### ถ้าอยากบล็อกบอต AI ทุกตัวล่ะ

ตารางครอบคลุมเฉพาะ OpenAI, Anthropic, Google และ Perplexity ให้เพิ่มชื่อเหล่านั้นในกลุ่ม `Disallow: /` พร้อมชื่ออื่นที่พบในล็อก robots.txt รับประกันไม่ได้ว่าบอต AI ทุกตัวจะถูกบล็อก คุณจะแลกกับการไม่ถูกอ้างอิงในการค้นหา AI และการดึงหน้าที่ผู้ใช้สั่งยังอาจเกิดขึ้น

### ควรทบทวนไฟล์บ่อยแค่ไหน

ทุกสองสามเดือน บริษัทอาจเพิ่มชื่อบอต และชื่อที่คุณไม่ได้ระบุจะตกไปอยู่ในกลุ่ม `*`
