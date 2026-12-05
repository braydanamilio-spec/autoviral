---
id: ai-translation
title: แปลเอกสารด้วย AI ให้คำศัพท์คงที่
description: กำหนดอภิธานศัพท์ก่อน แปลทีละส่วนโดยแนบไปด้วย แล้วตรวจคำศัพท์และตัวเลขด้วยโค้ด พร้อมตัวตรวจแบบออฟไลน์ที่รันได้
order: 222
category: workflows
tags: แปลภาษาด้วย AI|อภิธานศัพท์|เอกสาร
tagkeys: ai-translation|glossary|documents
flow: ดึงข้อความ>ตกลงอภิธานศัพท์>แปลทีละส่วน>ตรวจด้วยโค้ด>คนตรวจทาน
glance: เครื่องมือหลัก=อภิธานศัพท์ที่อนุมัติแล้ว|ตรวจ=คำศัพท์ ตัวเลข placeholder|ยังต้องมี=ผู้อ่านภาษาปลายทาง
anchors: แปลเอกสารด้วย AI|อภิธานศัพท์สำหรับแปล AI|แปลให้คำศัพท์สม่ำเสมอ|แปลไฟล์ด้วย AI
sources: DeepL API: glossaries|https://developers.deepl.com/api-reference/multilingual-glossaries;;Google Cloud Translation: glossaries|https://docs.cloud.google.com/translate/docs/advanced/glossary;;Claude: prompting best practices|https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices;;Python: unicodedata|https://docs.python.org/3/library/unicodedata.html
related: prompts, ai-summarize-documents, hallucination, safety
level: ผู้เริ่มต้น
value: ขั้นตอนที่เริ่มจากอภิธานศัพท์ และตัวตรวจจากไลบรารีมาตรฐานที่ทดสอบแล้ว จัดการคำที่ซ้อนกันได้ และรายงานคำที่หาย ตัวเลขที่เปลี่ยน และ placeholder ที่หลุด
format: mistakes
opening: mistake
date: 2027-02-16
publish_at: 2027-02-16T02:00
verified: 2026-12-05
code_test: run
approved: 2026-12-05 owner standing rule 2026-12-04: web articles publish when QA passes; translation reviewed by a separate AI agent (owner decision 2026-12-05 relayed by coordinating session: no native review)
---
ข้อผิดพลาดที่พบบ่อยที่สุดคือวางเอกสารยาวลงในหน้าต่างแชตแล้วขอคำแปล โดยไม่มีรายการคำศัพท์ การ **แปลเอกสารด้วย AI** ให้คำศัพท์สม่ำเสมอต้องทำสี่อย่าง คือ ตกลงอภิธานศัพท์ก่อนเริ่ม ส่งอภิธานศัพท์ที่เกี่ยวข้องไปกับทุกส่วน ตรวจคำศัพท์และตัวเลขในผลลัพธ์ด้วยโค้ด และให้คนที่อ่านภาษาปลายทางได้ตรวจทาน

อภิธานศัพท์คือส่วนที่คนมักข้าม และเป็นส่วนที่กันไม่ให้ฟีเจอร์เดียวของผลิตภัณฑ์โผล่มาในสามชื่อ

## ข้อผิดพลาดที่ 1: เริ่มโดยไม่มีอภิธานศัพท์

โมเดลเลือกคำที่สมเหตุสมผลในแต่ละครั้ง แต่สมเหตุสมผลไม่ได้แปลว่าเหมือนกัน โดยเฉพาะเมื่อแปลเอกสารในหลายคำขอ ให้จดคำที่ห้ามเปลี่ยนไปมา:

- ชื่อผลิตภัณฑ์ ฟีเจอร์ และเมนู รวมถึงชื่อที่คงไว้เป็นภาษาต้นฉบับ
- ตำแหน่งงานและบทบาท เช่น "owner" กับ "administrator"
- คำทางกฎหมาย การแพทย์ หรือเทคนิค ที่องค์กรของคุณตกลงคำเทียบไว้แล้ว
- คำกำกวม พร้อมความหมายที่คุณต้องการ

สองคอลัมน์ก็พอ คือคำต้นทางและคำปลายทาง เก็บเป็นไฟล์ CSV เพื่อให้ทั้งคนและโปรแกรมอ่านได้ คุณขอให้โมเดลเสนอคำที่น่าใส่จากต้นฉบับได้ แต่คนที่รู้สาขานั้นควรอนุมัติทีละบรรทัด รายการอภิธานศัพท์ที่ผิดจะถูกทำซ้ำอย่างซื่อสัตย์ทุกที่

| คำต้นทาง | คำฝรั่งเศสที่อนุมัติ | หมายเหตุ |
| --- | --- | --- |
| workspace | espace de travail | พื้นที่ใช้ร่วมกัน ไม่ใช่โต๊ะ |
| billing account | compte de facturation | อย่าย่อเป็น "compte" |
| workspace owner | propriétaire de l'espace de travail | บทบาทที่มีสิทธิ์พิเศษ |

## ข้อผิดพลาดที่ 2: ส่งคำขอก้อนใหญ่ก้อนเดียว หรือส่งทีละประโยคแยกกัน

คำขอก้อนใหญ่ก้อนเดียวตรวจยากและอาจชนขีดจำกัดผลลัพธ์ ดู [Token ใน AI](@guide:tokens) และ [Context window](@guide:context) ส่วนประโยคเดี่ยวๆ จะเสียบริบทที่ใช้ตัดสินว่า "it" หรือ "charge" หมายถึงอะไร แบ่งตามหัวข้อหรือส่วน คงการขึ้นย่อหน้าไว้ และใส่หมายเลขไฟล์

prompt ที่คุณปรับใช้ได้:

```text
<glossary>
workspace => espace de travail
billing account => compte de facturation
</glossary>
<document>
[one section of the source]
</document>
Translate the document into French for business customers.
Use the glossary target for every source term, adjusting only grammar such as agreement.
Keep paragraph breaks, numbers, dates and text in {curly braces} unchanged in meaning.
If a sentence is ambiguous or a term is missing from the glossary, list it after the translation.
```

[คู่มือการเขียน prompt ของ Anthropic](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices) แนะนำให้ใช้แท็กแบบ XML แยกคำสั่งออกจากข้อมูลเข้า วางเอกสารยาวไว้ใกล้ด้านบน และอธิบายเหตุผลเบื้องหลังคำสั่ง อ่านเพิ่มใน [การแก้พรอมต์ให้ชัดขึ้น](@guide:prompts) หากเรียกโมเดลผ่าน API ให้ใส่กฎประจำไว้ใน system prompt

## ข้อผิดพลาดที่ 3: ทึกทักว่าอภิธานศัพท์ของเครื่องมือทำงานแบบที่คุณคิด

บริการแปลภาษาเฉพาะทางมีฟีเจอร์อภิธานศัพท์ ซึ่งมีกฎที่ควรอ่านก่อน ข้อมูลต่อไปนี้อยู่ในหน้าทางการเมื่อ 2026-12-05

| บริการ | สิ่งที่หน้าของบริการระบุ |
| --- | --- |
| [DeepL API](https://developers.deepl.com/api-reference/multilingual-glossaries) | อภิธานศัพท์หนึ่งชุดเก็บพจนานุกรมหนึ่งชุดต่อคู่ภาษา และเลือกใช้ด้วย `glossary_id` การแปลเอกสารพร้อมอภิธานศัพท์ต้องระบุ `source_lang` ขนาดสูงสุด 10 MiB และอภิธานศัพท์ไม่รองรับภาษาไทย |
| [Google Cloud Translation](https://docs.cloud.google.com/translate/docs/advanced/glossary) | ค่าเริ่มต้นจับคู่แบบแยกตัวพิมพ์เล็กใหญ่ และปิดได้ อภิธานศัพท์ทิศทางเดียวแบบ CSV หรือ TSV มีสองคอลัมน์และไม่มีแถวหัวตาราง คำที่ยาวเกิน 1024 ไบต์จะถูกละเลย และ stopword บางคำถูกละเลย |

สิ่งเหล่านี้เป็น API สำหรับนักพัฒนา แอปหรือเว็บไซต์สำหรับผู้ใช้ทั่วไปของบริษัทเดียวกันอาจมีฟีเจอร์ต่างกัน จึงควรดูหน้าช่วยเหลือของผลิตภัณฑ์ที่คุณใช้จริง แพ็กเกจ ราคา และภาษาที่รองรับเปลี่ยนแปลงได้

## ข้อผิดพลาดที่ 4: ตรวจด้วยการอ่านผ่านอย่างเดียว

คำแปลที่ลื่นไหลยังอาจตกประโยค เปลี่ยน 30 วันเป็น 60 หรือสลับชื่อบทบาท สคริปต์ตัดสินสำนวนไม่ได้ แต่เปรียบเทียบสิ่งที่นับได้ สคริปต์ด้านล่างต้องการแค่ Python 3.9 ขึ้นไป ไม่ต้องใช้เครือข่ายหรือคีย์ โดยจะ:

1. โหลดอภิธานศัพท์สองคอลัมน์ และปฏิเสธรายการซ้ำหรือช่องว่าง
2. นับคำที่ยาวกว่าก่อน เพื่อไม่ให้ "workspace" ที่อยู่ใน "workspace owner" ถูกนับซ้ำ
3. เปรียบเทียบตัวเลขและ `{placeholders}`
4. ตรวจทีละย่อหน้า หลังยืนยันว่าจำนวนย่อหน้าตรงกัน

ข้อความถูกทำให้เป็นรูปมาตรฐานก่อน เพราะตัวอักษรมีเครื่องหมายกำกับอาจเก็บเป็นอักขระเดียวหรือเป็นตัวอักษรกับเครื่องหมายแยกกัน [หน้า unicodedata ของ Python](https://docs.python.org/3/library/unicodedata.html) อธิบายรูป NFC ที่ใช้ที่นี่

```python
import csv, io, re, unicodedata
from collections import Counter

def norm(text):
    return unicodedata.normalize("NFC", text).casefold()

def load_glossary(csv_text):
    terms = {}
    for row in csv.reader(io.StringIO(csv_text.lstrip("\ufeff")), strict=True):
        if not row:
            continue
        if len(row) != 2 or not row[0].strip() or not row[1].strip():
            raise ValueError(f"bad glossary row: {row}")
        source, target = norm(row[0].strip()), row[1].strip()
        if source in terms:
            raise ValueError(f"term listed twice: {row[0]}")
        terms[source] = target
    return terms

def find(term, text):
    pattern = r"(?<!\w)" + re.escape(norm(term)) + r"(?!\w)"
    return [m.span() for m in re.finditer(pattern, text)]

def count_terms(terms, text):
    """Count longest terms first, so a short term inside a long one is not counted again."""
    text, counts = norm(text), {}
    for term in sorted(terms, key=lambda t: len(norm(t)), reverse=True):
        spans = find(term, text)
        counts[term] = len(spans)
        for start, end in reversed(spans):
            text = text[:start] + "|" * (end - start) + text[end:]
    return counts

def numbers(text):
    return Counter(re.sub(r"[.,]", "", n) for n in re.findall(r"[0-9]+(?:[.,][0-9]+)*", text))

def check(glossary, source, target):
    problems = []
    if not target.strip():
        return ["empty translation"]
    wanted = count_terms(glossary, source)
    found = count_terms({norm(v) for v in glossary.values()}, target)
    need = Counter()
    for term, n in wanted.items():
        need[norm(glossary[term])] += n
    for translated, n in need.items():
        if found[translated] < n:
            problems.append(f"term '{translated}': expected {n}, found {found[translated]}")
    if numbers(source) != numbers(target):
        problems.append("numbers differ")
    if Counter(re.findall(r"\{[^{}]*\}", source)) != Counter(re.findall(r"\{[^{}]*\}", target)):
        problems.append("placeholders differ")
    return problems

def check_document(glossary, source_doc, target_doc):
    split = lambda doc: [p.strip() for p in re.split(r"\n\s*\n", doc) if p.strip()]
    source, target = split(source_doc), split(target_doc)
    if not source:
        return ["empty source"]
    if len(source) != len(target):
        return [f"paragraph count: source {len(source)}, translation {len(target)}"]
    return [f"paragraph {i}: {p}" for i, (s, t) in enumerate(zip(source, target), 1) for p in check(glossary, s, t)]

GLOSSARY = """workspace,espace de travail
billing account,compte de facturation
workspace owner,propriétaire de l'espace de travail"""
SOURCE = """Each workspace has one billing account.

The workspace owner can export {count} invoices within 30 days."""
GOOD = """Chaque espace de travail dispose d'un compte de facturation.

Le propriétaire de l'espace de travail peut exporter {count} factures sous 30 jours."""
BAD = """Chaque espace de travail dispose d'un compte client.

L'administrateur peut exporter {count} factures sous 60 jours."""

terms = load_glossary(GLOSSARY)
print("good:", check_document(terms, SOURCE, GOOD))
for line in check_document(terms, SOURCE, BAD):
    print("bad:", line)
assert check_document(terms, SOURCE, GOOD) == []
assert len(check_document(terms, SOURCE, BAD)) == 3

```

บันทึกเป็น `check_terms.py` แล้วรัน `python3 check_terms.py` ผลจากการรันเมื่อ 2026-12-05:

```text
good: []
bad: paragraph 1: term 'compte de facturation': expected 1, found 0
bad: paragraph 2: term 'propriétaire de l'espace de travail': expected 1, found 0
bad: paragraph 2: numbers differ
```

หากใช้กับไฟล์ของคุณเอง ให้แทนสตริงตัวอย่างสามตัวด้วยเนื้อหาอภิธานศัพท์ ส่วนต้นฉบับ และส่วนคำแปลของคุณ แล้วลบสองบรรทัด `assert` ซึ่งทดสอบแค่ตัวอย่าง

### สิ่งที่สคริปต์จับไม่ได้

สคริปต์จับรูปคำแบบตรงตัว พหูพจน์ การผันตามการก และรูปผันอื่นจะถูกรายงานว่าหายแม้ถูกต้อง จึงควรใส่รูปที่คาดไว้ หรือถือรายงานเป็นรายการที่ต้องไปตรวจ มันใช้ไม่ได้กับภาษาที่เขียนโดยไม่เว้นวรรคระหว่างคำ เช่น ญี่ปุ่น จีน หรือไทย

การเปรียบเทียบตัวเลขละจุดและจุลภาคเพื่อให้ 1,000.5 กับ 1.000,5 ตรงกัน ซึ่งทำให้ 1.5 กับ 15 ดูเหมือนกันด้วย ตัวเลขที่เขียนเป็นคำ หน่วยที่แปลงแล้ว และวันที่ที่จัดรูปแบบใหม่ ต้องให้คนตรวจ

## ข้อผิดพลาดที่ 5: ข้ามการตรวจโดยคนและคำถามเรื่องความเป็นส่วนตัว

ขอให้ผู้ตรวจดูจุดที่ผิดแล้วเสียหายมากที่สุด ได้แก่ ประโยคปฏิเสธ จำนวนเงิน กำหนดเวลา ข้อผูกพัน ("may" กับ "must") ชื่อ และหัวข้อ

การให้โมเดลแปลผลลัพธ์กลับอาจเผยให้เห็นคำว่า "ไม่" ที่หายไป แต่คำแปลกลับที่อ่านดีก็ไม่ได้พิสูจน์ว่าคำแปลถูก โมเดลยังอาจเติมหรือเกลาเนื้อหา ซึ่งเป็นปัญหาที่อธิบายใน [AI Hallucination](@guide:hallucination) [เช็กลิสต์ตรวจข้อเท็จจริง](@res:hallucination) ของเราใช้ได้ในรอบนี้

ก่อนอัปโหลดอะไร ให้ถามว่าเอกสารนั้นออกนอกองค์กรได้หรือไม่ สัญญา แฟ้มฝ่ายบุคคล และข้อมูลผู้ป่วยมักออกไม่ได้ ดู [ใช้ AI อย่างปลอดภัย](@guide:safety) และเก็บ [เช็กลิสต์ใช้ AI อย่างปลอดภัย](@res:safety) ไว้ใกล้ตัว

หากต้นฉบับเป็นไฟล์สแกน ให้ [แปลงภาพเป็นข้อความ](@guide:ocr-text) และตรวจปรู๊ฟข้อความนั้นก่อน หากต้องการแค่ใจความสำคัญไม่ใช่คำแปล [การสรุปเอกสาร](@guide:ai-summarize-documents) เป็นงานอีกแบบที่เล็กกว่า

## เจาะลึก: รักษาความสม่ำเสมอข้ามเวอร์ชัน

ดูแลอภิธานศัพท์เหมือนซอร์สโค้ด ให้เลขเวอร์ชัน บันทึกว่าใครอนุมัติการเปลี่ยนแต่ละครั้ง และเก็บว่าไฟล์แปลแต่ละไฟล์ใช้เวอร์ชันไหน เมื่อต้นฉบับถูกแก้ ให้แปลเฉพาะส่วนที่เปลี่ยน แต่รันตัวตรวจกับทั้งเอกสาร เพื่อให้ส่วนเก่าถูกเทียบกับอภิธานศัพท์ใหม่

สำหรับหลายไฟล์ ให้ส่งเฉพาะบรรทัดอภิธานศัพท์ที่คำต้นทางปรากฏในส่วนปัจจุบัน วิธีนี้ทำให้คำขอสั้น และผู้ตรวจเห็นง่ายว่าใช้กฎไหน เก็บคู่คำแปลที่อนุมัติแล้วของย่อหน้ายากๆ ไว้สักสองสามย่อหน้า และรันซ้ำเมื่อเปลี่ยนโมเดลหรือ prompt ตามวิธีใน [การทดสอบคำตอบของ AI](@guide:llm-eval)

เมื่อวิธีนี้ไม่พอ: งานแปลรับรอง งานแปลสาบานตน หรืองานแปลที่มีกฎระเบียบกำกับมีข้อกำหนดของตัวเอง ฉบับร่างจาก AI ไม่ถือว่าผ่านข้อกำหนดเหล่านั้นด้วยตัวเอง ถามหน่วยงานผู้รับว่ายอมรับอะไร

## คำถามที่พบบ่อย

### AI แปล PDF ทั้งไฟล์โดยคงรูปแบบหน้าได้ไหม

บางบริการแปลไฟล์เอกสารได้โดยตรง แต่ผลขึ้นกับรูปแบบไฟล์และผลิตภัณฑ์ ตรวจสักสองสามหน้าที่มีตาราง เชิงอรรถ และหัวกระดาษก่อนจะพึ่งมัน และเทียบตัวเลขกับต้นฉบับ

### อภิธานศัพท์ควรใหญ่แค่ไหน

เริ่มจากคำที่ถ้าเปลี่ยนไปมาจะทำให้สับสนจริง รายการสั้นที่อนุมัติแล้วและมีคนดูแล มีประโยชน์กว่ารายการยาวที่ไม่มีใครตรวจ

### ทำไมโมเดลไม่ใช้คำในอภิธานศัพท์

อภิธานศัพท์อาจจมอยู่ใน prompt ยาว คำอาจปรากฏในรูปไวยากรณ์อื่น หรือสองรายการอาจขัดกัน ส่งรายการน้อยลงเฉพาะที่เกี่ยวข้อง ระบุว่าเป็นข้อบังคับ และตรวจผลลัพธ์ด้วยโค้ด

### แชตบอตทั่วไปกับบริการแปล อะไรดีกว่า

ขึ้นกับคู่ภาษาและข้อความ แปลหน้าตัวอย่างหน้าเดียวกันด้วยทั้งสอง แล้วให้ผู้อ่านภาษาปลายทางเปรียบเทียบโดยไม่รู้ว่าอันไหนมาจากไหน
