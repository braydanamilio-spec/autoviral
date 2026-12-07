---
id: ocr-text
title: OCR ฟรี: ดึงข้อความจากรูปถ่ายหรือ PDF ที่สแกน
seo_title: OCR ฟรี: คัดลอกข้อความจากรูปและ PDF สแกน
description: วิธีฟรีแปลงรูปถ่ายหรือ PDF สแกนเป็นข้อความด้วยโทรศัพท์ Windows, Google Docs, Tesseract และ OCRmyPDF พร้อมตัวตรวจ Python จับข้อผิดพลาด OCR
order: 214
category: workflows
tags: OCR|PDF|เครื่องมือฟรี
tagkeys: ocr|pdf|free-tools
flow: เตรียมภาพให้ชัด>เลือกเครื่องมือ>ดึงข้อความ>ตรวจตัวเลขและชื่อ>เก็บคู่กับต้นฉบับ
glance: รูปเดียว=เครื่องมืออ่านข้อความในโทรศัพท์หรือ Windows|PDF สแกน=OCRmyPDF|ตรวจเสมอ=ตัวเลข ชื่อ ตาราง
anchors: OCR ฟรี|คัดลอกข้อความจากรูป|ทำ PDF สแกนให้ค้นหาได้|ตรวจข้อผิดพลาด OCR
sources: Google Drive Help: convert PDF and photo files to text|https://support.google.com/drive/answer/176692?hl=en;;Apple: copy text from a photo with Live Text|https://support.apple.com/guide/iphone/interact-with-content-in-a-photo-or-video-iph37fdd714b/ios;;Microsoft: use Snipping Tool|https://support.microsoft.com/en-us/windows/use-snipping-tool-to-capture-screenshots-00246869-1843-655f-f220-97299b865f6b;;Microsoft: copy text from pictures in OneNote|https://support.microsoft.com/en-us/office/copy-text-from-pictures-and-file-printouts-using-ocr-in-onenote-93a70a2f-ebcd-42dc-9f0b-19b09fd775b4;;Tesseract: improving the quality of the output|https://tesseract-ocr.github.io/tessdoc/ImproveQuality.html;;Tesseract: command line usage|https://tesseract-ocr.github.io/tessdoc/Command-Line-Usage.html;;Tesseract: language data files|https://tesseract-ocr.github.io/tessdoc/Data-Files-in-different-versions.html;;OCRmyPDF: introduction|https://ocrmypdf.readthedocs.io/en/latest/introduction.html;;OCRmyPDF: cookbook|https://ocrmypdf.readthedocs.io/en/latest/cookbook.html
related: ai-summarize-documents, ai-for-excel, canva-ai-slides, hallucination, ai-privacy-checklist
level: ผู้เริ่มต้น
value: ตารางตัดสินใจเลือกทาง OCR ฟรี และตัวตรวจ Python ที่รันได้ ซึ่งหาตัวเลขผิดด้วย character error rate คำที่ปนตัวอักษรกับตัวเลข และการบวกยอดซ้ำ
format: troubleshooting
opening: question
date: 2027-02-03
publish_at: 2027-02-03T02:00
verified: 2026-12-05
code_test: run
approved: 2026-12-05 owner standing rule 2026-12-04: web articles publish when QA passes; translation reviewed by a separate AI agent (owner decision 2026-12-05 relayed by coordinating session: no native review)
---

อยากได้ข้อความจากรูปหรือเอกสารสแกนโดยไม่ต้องพิมพ์ใหม่ใช่ไหม ให้ใช้สิ่งที่คุณมีอยู่แล้ว ถ้าเป็นรูปเดียว ใช้เครื่องมืออ่านข้อความในโทรศัพท์หรือคอมพิวเตอร์ ถ้าเป็นรูปหรือ PDF เล็กที่คุณได้รับอนุญาตให้อัปโหลด ให้เปิดด้วย Google Docs จาก Google Drive

ถ้าเป็น PDF สแกนที่ต้องการเก็บเป็นส่วนตัวและค้นหาได้ ให้รัน **OCRmyPDF** บนคอมพิวเตอร์ของคุณเอง จากนั้นตรวจตัวเลขและชื่อทุกจุดกับต้นฉบับ เพราะ OCR ผิดได้แบบเงียบ ๆ

OCR ย่อมาจาก optical character recognition หรือการรู้จำอักขระด้วยภาพ ซอฟต์แวร์ดูภาพของตัวอักษรแล้วเดาว่าเป็นอักขระใด คำว่า "เดา" สำคัญมาก เอกสารสแกนที่คุณเห็นว่าสมบูรณ์แบบก็ยังอาจเปลี่ยน 7 เป็น 1 ได้

## เลือกทางจากตารางเดียว

| สิ่งที่คุณมี | ทางฟรี | ข้อมูลอยู่ในอุปกรณ์ไหม | สิ่งที่ต้องระวัง |
| --- | --- | --- | --- |
| รูปที่บันทึกไว้ใน iPhone | Live Text | ตรวจเงื่อนไขความเป็นส่วนตัวของ Apple | ไม่ได้มีทุกภาษาหรือทุกภูมิภาค |
| สิ่งที่อยู่บนหน้าจอ Windows 11 | Snipping Tool, Text actions | ใช่ ตามที่ Microsoft ระบุ | คัดลอกและวาง แล้วตรวจ |
| รูปที่อยู่ในบันทึกของคุณ | OneNote, Copy Text from Picture | ขึ้นกับการตั้งค่าซิงก์ | การรู้จำอาจใช้เวลาสักครู่ |
| รูปหรือ PDF ขนาดเล็ก | Google Drive เปิดด้วย Google Docs | ไม่ ไฟล์ถูกอัปโหลด | ตารางและคอลัมน์มักหายไป |
| PDF สแกนหลายหน้า | OCRmyPDF | ใช่ | ต้องติดตั้งและใช้เทอร์มินัล |
| รูปเดี่ยว ๆ ในสคริปต์ | Tesseract | ใช่ | คุณภาพของภาพมีผลมาก |

ก่อนอัปโหลดเอกสารยืนยันตัวตน เวชระเบียน หรือสัญญาไปที่ใดก็ตาม อ่าน [เช็กลิสต์ตั้งค่าความเป็นส่วนตัว](@guide:ai-privacy-checklist) ถ้าเอกสารนั้นคุณไม่มีสิทธิ์แชร์ ให้เก็บไว้ในเครื่อง

## ทางที่ 1: เครื่องมือที่คุณมีอยู่แล้ว

**iPhone** [คู่มือของ Apple](https://support.apple.com/guide/iphone/interact-with-content-in-a-photo-or-video-iph37fdd714b/ios) อธิบายไว้ว่า ตรวจให้แน่ใจว่าเปิด Live Text ในการตั้งค่า Language & Region แล้วเปิดรูป แตะปุ่มตรวจจับข้อความ เลือกข้อความและคัดลอก จากนั้นวางลงในโน้ต Live Text ไม่ได้มีให้ทุกภาษาและทุกภูมิภาค จึงควรตรวจว่าของคุณรองรับ

**Windows 11** [หน้า Snipping Tool ของ Microsoft](https://support.microsoft.com/en-us/windows/use-snipping-tool-to-capture-screenshots-00246869-1843-655f-f220-97299b865f6b) บอกให้จับภาพหน้าจอ เลือก **Text actions** แล้วคัดลอกข้อความบางส่วนหรือทั้งหมด Microsoft ระบุว่าการรู้จำนี้ทำงานภายในอุปกรณ์ของคุณ

**OneNote** แทรกรูป คลิกขวาที่รูปแล้วเลือก **Copy Text from Picture** สำหรับเอกสารพิมพ์ออกหลายหน้า OneNote คัดลอกได้ทั้งหน้าเดียวหรือทุกหน้า [Microsoft ระบุ](https://support.microsoft.com/en-us/office/copy-text-from-pictures-and-file-printouts-using-ocr-in-onenote-93a70a2f-ebcd-42dc-9f0b-19b09fd775b4) ว่าคำสั่งอาจยังไม่ปรากฏทันทีขณะที่รูปยังประมวลผลอยู่

## ทางที่ 2: จาก Google Drive ไป Google Docs

บนคอมพิวเตอร์ อัปโหลดไฟล์ขึ้น Drive คลิกขวา เลือก **Open with** แล้วเลือก **Google Docs** คุณจะได้เอกสารใหม่ที่มีข้อความซึ่งรู้จำได้

[หน้าช่วยเหลือของ Google](https://support.google.com/drive/answer/176692?hl=en) กำหนดเงื่อนไขที่ควรรู้ก่อนจะโทษเครื่องมือ

- ไฟล์ควรมีขนาด 2 MB หรือเล็กกว่า
- ตัวอักษรควรสูงอย่างน้อย 10 พิกเซล
- หน้ากระดาษต้องตั้งถูกด้าน จึงให้หมุนก่อน
- ภาพคมชัด แสงสม่ำเสมอ และความต่างสีชัดเจนจะได้ผลดีที่สุด รวมถึงฟอนต์ทั่วไป
- ตัวหนา ตัวเอียง และการขึ้นบรรทัดมีแนวโน้มคงอยู่ ส่วนรายการ ตาราง คอลัมน์ และเชิงอรรถมีแนวโน้มไม่คงอยู่

ถ้า PDF ของคุณใหญ่กว่านั้น ให้แบ่งไฟล์ หรือใช้ทางในเครื่องด้านล่าง

## ทางที่ 3: ทำในเครื่องและเป็นส่วนตัว สำหรับ PDF สแกน

[OCRmyPDF](https://ocrmypdf.readthedocs.io/en/latest/introduction.html) เป็นโอเพนซอร์ส ใช้เอนจิน Tesseract และเพิ่มชั้นข้อความลงใน PDF สแกน คุณจึงค้นหาและคัดลอกได้ โดยหน้ากระดาษยังดูเหมือนภาพสแกน หลังติดตั้งแล้ว (ทำตามเอกสารสำหรับระบบของคุณ) คำสั่งพื้นฐานคือ

```bash
ocrmypdf -l eng input.pdf output.pdf
```

ตัวเลือกที่มีประโยชน์จาก [cookbook](https://ocrmypdf.readthedocs.io/en/latest/cookbook.html)

- `-l eng+fra` สำหรับหลายภาษาปนกัน ต้องติดตั้งชุดภาษาแต่ละภาษา ถ้าไม่ใส่ `-l` จะถือว่าเป็นภาษาอังกฤษ
- `--deskew` ปรับหน้าที่เอียงเล็กน้อยให้ตรง
- `--rotate-pages` แก้หน้าที่ตะแคงหรือกลับหัว
- `--sidecar output.txt` เขียนข้อความที่รู้จำได้ลงไฟล์ข้อความธรรมดาด้วย

ถ้า PDF มีข้อความอยู่แล้ว โปรแกรมจะหยุดพร้อมข้อผิดพลาดเป็นค่าเริ่มต้น นั่นเป็นสัญญาณว่าคุณอาจไม่ต้องใช้ OCR เลย ลองเลือกข้อความในโปรแกรมอ่าน PDF ก่อน

สำหรับรูปเดียว [บรรทัดคำสั่งของ Tesseract](https://tesseract-ocr.github.io/tessdoc/Command-Line-Usage.html) จะพิมพ์ข้อความออกหน้าจอเมื่อใช้ `-` เป็นชื่อผลลัพธ์

```bash
tesseract page.png - -l eng
```

[รายการภาษา](https://tesseract-ocr.github.io/tessdoc/Data-Files-in-different-versions.html) กำหนดรหัสให้แต่ละภาษา เช่น `vie` สำหรับภาษาเวียดนาม การเติม `tsv` ท้ายคำสั่งจะได้ตารางที่มีคอลัมน์ `conf` ซึ่งเป็นค่าความมั่นใจของแต่ละคำที่รู้จำได้ ค่าต่ำบอกว่าควรดูตรงไหนก่อน แต่ค่าสูงไม่ใช่หลักฐานว่าถูกต้อง

## เมื่อผลลัพธ์เละ

แก้ที่ภาพก่อนจะเปลี่ยนเครื่องมือ [คู่มือคุณภาพของ Tesseract](https://tesseract-ocr.github.io/tessdoc/ImproveQuality.html) ระบุสาเหตุที่พบบ่อย

| อาการ | สาเหตุที่น่าจะเป็น | สิ่งที่ควรลอง |
| --- | --- | --- |
| ตัวอักษรผิดจำนวนมากทั่วทั้งหน้า | ความละเอียดต่ำ | สแกนใหม่ที่ 300 DPI ขึ้นไป |
| บรรทัดรวมกันหรือสลับมั่ว | หน้าเอียง | ปรับให้ตรงหรือถ่ายใหม่แบบตั้งฉาก |
| สัญลักษณ์แปลกที่ขอบ | ขอบดำจากเครื่องสแกน | ตัดขอบออก |
| ผลว่างหรือแย่เมื่อครอปชิดมาก | ไม่มีขอบ หรือขอบใหญ่มาก | เว้นขอบไว้เล็กน้อย |
| จุดด่างถูกอ่านเป็นเครื่องหมายวรรคตอน | สัญญาณรบกวน | แสงดีขึ้น สแกนสะอาดขึ้น |
| ค่าในตารางปนกันมั่ว | เครื่องไม่เข้าใจเลย์เอาต์ | ครอปทีละคอลัมน์ หรือพิมพ์ตารางเอง |

ถ้าใช้โทรศัพท์ ให้ถือขนานกับกระดาษ ส่องไฟจากด้านข้างเพื่อเลี่ยงแสงสะท้อน และให้กระดาษเต็มกรอบภาพ

ลายมือเป็นปัญหาอีกเรื่องหนึ่ง เอกสารของ OCRmyPDF ระบุว่าไม่สามารถรู้จำลายมือได้ และยังเตือนว่าลำดับการอ่านแบบหลายคอลัมน์อาจออกมาผิด และอาจได้ข้อความไร้ความหมาย

## ตรวจข้อผิดพลาด อย่าแค่อ่านผ่าน ๆ

การอ่านผ่าน ๆ จะพลาดข้อผิดพลาดที่ทำให้เสียเงินพอดี ให้ใช้การตรวจต้นทุนต่ำสามข้อ

1. **วัดผล** กับตัวอย่าง พิมพ์สองสามบรรทัดด้วยมือแล้วเปรียบเทียบ
2. **ทำเครื่องหมายคำน่าสงสัย** ที่ปนตัวอักษรกับตัวเลข เช่น `B1ue`
3. **คำนวณซ้ำ** ทุกอย่างที่มีการคิดเลข เช่น ยอดแต่ละรายการและยอดรวม

บันทึกเป็น `check_ocr.py` แล้วรัน `python3 check_ocr.py` ใช้แค่ไลบรารีมาตรฐาน ใบเสร็จนี้ **แต่งขึ้นด้วยมือ** เพื่อสาธิตวิธีการ ไม่มีเอนจิน OCR ใดสร้างขึ้น

```python
import re
from unicodedata import normalize

# Made-up sample: a pretend receipt. TRUTH is typed by hand from the picture,
# OCR imitates typical misreadings. No OCR engine produced it.
TRUTH = """Notebook 2 x 15000 = 30000
Blue pen 3 x 5000 = 15000
Folder 1 x 12000 = 12000
TOTAL 57000"""
OCR = """Notebook 2 x 15000 = 30000
B1ue pen 3 x 5000 = 15000
Folder 1 x 12000 = 12O00
TOTAL 51000"""


def edit_distance(a, b):
    row = list(range(len(b) + 1))
    for i, x in enumerate(a, 1):
        new = [i]
        for j, y in enumerate(b, 1):
            new.append(min(row[j] + 1, new[j - 1] + 1, row[j - 1] + (x != y)))
        row = new
    return row[-1]


def error_rate(truth, got):
    truth, got = normalize("NFC", truth), normalize("NFC", got)
    return edit_distance(truth, got) / len(truth)


def mixed_tokens(text):
    """Words that contain both letters and digits: B1ue, 12O00."""
    return [w for w in re.findall(r"\w+", text)
            if re.search(r"\d", w) and re.search(r"[^\W\d_]", w)]


def check_sums(text):
    problems, running = [], 0
    for n, line in enumerate(text.splitlines(), 1):
        item = re.search(r"(\d+) x (\d+) = (\w+)$", line)
        total = re.search(r"^TOTAL (\w+)$", line)
        if item:
            qty, price, shown = item.groups()
            amount = int(qty) * int(price)
            running += amount
            if shown != str(amount):
                problems.append(f"line {n}: {qty} x {price} is {amount}, text says {shown}")
        elif total and total.group(1) != str(running):
            problems.append(f"line {n}: items add to {running}, text says {total.group(1)}")
    return problems


print(f"character error rate: {error_rate(TRUTH, OCR):.1%}")
print("mixed tokens:", mixed_tokens(OCR))
for p in check_sums(OCR):
    print(p)

assert edit_distance(TRUTH, OCR) == 3
assert mixed_tokens(OCR) == ["B1ue", "12O00"]
assert len(check_sums(OCR)) == 2
assert check_sums(TRUTH) == [] and mixed_tokens(TRUTH) == []
```

ผลที่พิมพ์ออกมาคือ

```text
character error rate: 3.4%
mixed tokens: ['B1ue', '12O00']
line 3: 1 x 12000 is 12000, text says 12O00
line 4: items add to 57000, text says 51000
```

อักขระผิดสามตัวให้อัตราความผิดพลาดเพียง 3.4 เปอร์เซ็นต์ ซึ่งฟังดูดี แต่ยอดรวมกลับผิด ข้อผิดพลาดที่สาม คือ 57000 ถูกอ่านเป็น 51000 ไม่ได้ปนตัวอักษรกับตัวเลข จึงมีเพียงการตรวจเลขคณิตที่จับได้ นี่คือเหตุที่คะแนนเดียวไม่พอ

ปรับรูปแบบใน `check_sums` ให้ตรงกับเลย์เอาต์ของคุณ และแทน `TRUTH` กับ `OCR` ด้วยข้อความของคุณ แก้หรือลบบรรทัด `assert` ซึ่งล็อกผลของตัวอย่างไว้

## เก็บงานด้วยผู้ช่วย AI

ผู้ช่วยแชตแก้การตัดบรรทัดที่ขาด หรือเปลี่ยนบรรทัดเป็นตารางได้ แต่ก็อาจ "แก้" ตัวเลขหรือแต่งคำที่หายไปแบบเงียบ ๆ ซึ่งเป็น [อาการหลอน (hallucination)](@guide:hallucination) แบบหนึ่ง ให้สั่งว่าต้องคงทุกอักขระไว้เว้นแต่คุณอนุมัติ ทำเครื่องหมายส่วนที่อ่านไม่ออกเป็น `[?]` แล้วเปรียบเทียบผลกับข้อความจาก OCR ไม่ใช่เทียบกับความจำอย่างเดียว

สำหรับเอกสารยาว ดู [การให้ AI สรุป PDF](@guide:ai-summarize-documents) และรัน OCR ก่อน ถ้าจะย้ายตารางเข้าสเปรดชีต อ่าน [AI ช่วยใช้ Excel](@guide:ai-for-excel) และเก็บ [เช็กลิสต์ตรวจข้อเท็จจริง](@res:hallucination) ไว้ใกล้มือสำหรับตัวเลขที่คุณจะนำไปอ้างอิง

## เจาะลึก

**อัตราผิดระดับอักขระและระดับคำ** สคริปต์คำนวณ edit distance (การแทรก ลบ และแทนที่) หารด้วยความยาวของข้อความอ้างอิง ส่วน word error rate ทำแบบเดียวกันกับคำ และเข้มกว่า เพราะตัวอักษรผิดตัวเดียวทำให้เสียทั้งคำ ทั้งสองแบบต้องมีข้อความอ้างอิงที่คนพิมพ์และเชื่อถือได้

**Unicode สำคัญกับภาษาที่มีเครื่องหมายกำกับ** ตัวอักษรที่มีเครื่องหมายตัวเดียวกันอาจเก็บเป็น code point เดียว หรือเป็นตัวอักษรบวกเครื่องหมาย สคริปต์จึงปรับข้อความทั้งสองให้เป็นรูปแบบเดียวกันก่อน ข้อความที่ดูเหมือนกันจะได้ไม่ถูกนับว่าผิด

**สุ่มตรวจตรงจุดเสี่ยง** ในคลังเอกสารขนาดยาว ให้ตรวจหน้าจากภาพสแกนที่แย่ที่สุด ไม่ใช่แค่หน้าแรก ตรวจตัวเลขทุกตัวในเอกสารด้านกฎหมาย การแพทย์ หรือการเงิน ไม่ว่าอัตราความผิดพลาดจะบอกอย่างไร

**เก็บต้นฉบับไว้** ผลลัพธ์ OCR เป็นสำเนาเพื่อความสะดวก ภาพสแกนยังคงเป็นหลักฐาน ให้เก็บทั้งคู่และตั้งชื่อให้สอดคล้องกัน

## กรณีที่วิธีนี้ใช้ไม่ได้ผล

ฟอนต์ประดิษฐ์ ตราประทับทับข้อความ กระดาษความร้อนที่จาง ลายมือ และเลย์เอาต์หลายคอลัมน์ที่แน่นมาก มักเอาชนะเครื่องมือฟรีได้ ในกรณีเหล่านั้น การพิมพ์เองอาจเร็วกว่าการแก้ การตรวจเลขคณิตช่วยได้เฉพาะที่ตัวเลขต้องสอดคล้องกัน มันยืนยันเลขบัญชีที่ผิดหรือชื่อที่อ่านผิดไม่ได้

## สรุปประเด็นสำคัญ

- รูปเดียวใช้เครื่องมือในตัวของโทรศัพท์หรือ Windows
- ใช้ OCRmyPDF เมื่อ PDF สแกนต้องอยู่ในคอมพิวเตอร์ของคุณ
- ปรับภาพให้ดีก่อนเปลี่ยนเครื่องมือ
- ตรวจยืนยันตัวเลขและชื่อ และคำนวณยอดรวมซ้ำ
- เก็บภาพสแกนต้นฉบับคู่กับข้อความ

## คำถามที่พบบ่อย

### OCR ฟรีดีพอสำหรับใบแจ้งหนี้ไหม

มักพอสำหรับร่างแรก แต่ต้องตรวจเสมอ คำนวณยอดรวมซ้ำ และเทียบเลขประจำตัวหรือรหัสทีละอักขระ

### จะรู้ได้อย่างไรว่า PDF เป็นภาพสแกน

ลองเลือกประโยคหนึ่งในโปรแกรมอ่าน ถ้าเลือกได้แค่ทั้งหน้าเป็นรูปภาพ ก็น่าจะเป็นภาพสแกน

### OCR รักษาเลย์เอาต์ตารางได้ไหม

อย่าคาดหวัง Google ระบุว่าตารางและคอลัมน์มีแนวโน้มตรวจไม่พบ และคู่มือ Tesseract ระบุว่าตารางเป็นเรื่องยากหากไม่จัดการเลย์เอาต์เพิ่มเติม

### อัปโหลดเอกสารเพื่อทำ OCR ปลอดภัยไหม

ขึ้นอยู่กับเอกสารและบริการ สำหรับข้อมูลอ่อนไหว ให้เลือกเครื่องมือในเครื่อง และอ่านเงื่อนไขเรื่องข้อมูลของบริการ

ต่อไป: [ใช้ AI สรุปข้อความที่ดึงออกมา](@guide:ai-summarize-documents)
