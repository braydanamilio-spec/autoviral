---
id: clean-csv
title: ทำความสะอาดไฟล์ CSV ยุ่งเหยิงด้วย AI และ Python
description: ให้ AI เสนอกฎการทำความสะอาด แล้วให้ Python นำไปใช้ สคริปต์ไลบรารีมาตรฐานที่รันได้ แสดงแถวที่ถูกปฏิเสธและนับครบทุกเรคคอร์ด
order: 223
category: workflows
tags: ไฟล์ CSV|ทำความสะอาดข้อมูล|ภาษา Python
tagkeys: csv|data-cleaning|python
flow: คัดลอกไฟล์ดิบ>สุ่มตัวอย่างอย่างปลอดภัย>AI เสนอกฎ>Python ใช้กฎ>กระทบยอดจำนวน
glance: AI ทำ=เสนอกฎ|Python ทำ=ใช้กฎแบบเดิมทุกครั้ง|ห้ามเด็ดขาด=ลบหรือเดาเงียบ ๆ
anchors: ทำความสะอาดไฟล์ CSV|ทำความสะอาด CSV ด้วย Python|AI ทำความสะอาดข้อมูล|สคริปต์ทำความสะอาด CSV
sources: Python: csv module|https://docs.python.org/3/library/csv.html;;RFC 4180: CSV format|https://www.rfc-editor.org/rfc/rfc4180;;Python: utf-8-sig codec|https://docs.python.org/3/library/codecs.html#module-encodings.utf_8_sig;;OWASP: CSV injection|https://community.owasp.org/attacks/CSV_Injection;;Python: unicodedata|https://docs.python.org/3/library/unicodedata.html
related: ai-for-excel, structured-output, faq-chatbot, prompts, safety
level: ระดับกลาง
value: ตัวทำความสะอาดจากไลบรารีมาตรฐานที่ทดสอบแล้ว มีกฎวันที่และจุดทศนิยมชัดเจน รายงานแถวที่ถูกปฏิเสธ การกระทบยอดเรคคอร์ด และการป้องกันสูตรในสเปรดชีต
format: mini-project
opening: answer-first
date: 2027-02-17
publish_at: 2027-02-17T02:00
verified: 2026-12-05
code_test: run
approved: 2026-12-05 owner standing rule 2026-12-04: web articles publish when QA passes; translation reviewed by a separate AI agent (owner decision 2026-12-05 relayed by coordinating session: no native review)
---

เมื่อจะทำความสะอาดไฟล์ CSV ยุ่งเหยิงด้วย AI และ Python อย่าวางทั้งไฟล์ลงในแชตบอตแล้วขอสำเนาที่สะอาดกลับมา ให้แสดงชื่อคอลัมน์กับแถวตัวอย่างที่ลบตัวตนแล้วสองสามแถว ขอให้มัน**เสนอกฎ** ตรวจกฎเหล่านั้นด้วยตัวเอง แล้วให้สคริปต์เป็นผู้ใช้กฎ

สคริปต์ปฏิบัติต่อแถวที่ 5,000 เหมือนแถวที่ 5 ทุกประการ เก็บเรคคอร์ดที่ถูกปฏิเสธทุกรายการพร้อมเหตุผล และรันซ้ำได้ในเดือนหน้า ในมินิโปรเจกต์นี้คุณจะสร้างสคริปต์ดังกล่าวด้วยไลบรารีมาตรฐานเท่านั้น

## ไฟล์ยุ่งเหยิงและเป้าหมาย

ตัวอย่างคือไฟล์ส่งออกคำสั่งซื้อขนาดเล็กที่มีปัญหาที่พบบ่อย:

- มี byte order mark ตอนต้นไฟล์ และใช้เซมิโคลอนแทนจุลภาค
- มีวันที่สองรูปแบบ และมีวันที่หนึ่งซึ่งไม่มีอยู่จริง
- มีช่องว่างเกินในชื่อ
- หมวดหมู่เดียวกันสะกดสองแบบ และมีหมวดหมู่ที่ไม่รู้จักอีกหนึ่ง
- คำสั่งซื้อเดียวกันถูกกรอกสองครั้ง มีแถวที่สั้นไป และมีเซลล์ที่ขึ้นต้นด้วย `=`

เป้าหมายไม่ใช่ไฟล์ที่ไม่มีปัญหาเลย แต่คือไฟล์ที่สะอาด **พร้อม** รายการสิ่งที่ทำความสะอาดไม่ได้ โดยที่ ดี + ถูกปฏิเสธ + ซ้ำ ต้องเท่ากับจำนวนเรคคอร์ดขาเข้า บรรทัดว่างจะถูกข้าม

## ขั้นที่ 1: ปกป้องไฟล์ต้นฉบับ

ตั้งไฟล์ดิบให้อ่านอย่างเดียว และเขียนผลลัพธ์ลงไฟล์ใหม่ ถ้าข้อมูลมีชื่อ อีเมล หรือรายละเอียดบัญชี ให้แทนด้วยค่าที่แต่งขึ้นก่อนจะแสดงอะไรให้ผู้ช่วยออนไลน์ดู และทำตามกฎของที่ทำงาน ดู[ใช้ AI อย่างปลอดภัย](@guide:safety) และ[เช็กลิสต์การใช้งานอย่างปลอดภัย](@res:safety)

## ขั้นที่ 2: ขอกฎจาก AI ไม่ใช่ขอข้อมูล

```text
นี่คือชื่อคอลัมน์และแถวที่แต่งขึ้น 8 แถวจากไฟล์ส่งออก CSV
ระบุปัญหาคุณภาพข้อมูลทุกข้อที่คุณเห็น
สำหรับแต่ละข้อ ให้เสนอกฎ: ต้องเปลี่ยนอะไร ต้องปฏิเสธอะไร และอะไรที่คุณตัดสินไม่ได้
อย่าเขียนแถวใหม่ ถ้าไม่แน่ใจเรื่องลำดับวันที่และเครื่องหมายทศนิยม ให้ถามฉัน
```

ประโยคสุดท้ายสำคัญ `05/12/2026` คือ 5 ธันวาคมตามแบบแผนหนึ่ง และคือ 12 พฤษภาคมตามอีกแบบแผน โดยไม่มีอะไรในค่านั้นค่าเดียวบอกได้ว่าแบบไหน `1.250` อาจหมายถึงหนึ่งพันสองร้อยห้าสิบ หรือหนึ่งกับหนึ่งส่วนสี่

สิ่งเหล่านี้คือข้อเท็จจริงของระบบที่ส่งออกไฟล์ ต้องไปหาคำตอบ อย่าให้ใครเดา หมวดหมู่ก็เช่นกัน ผู้ช่วยเสนอได้ว่าการสะกดสองแบบคือกลุ่มเดียวกัน แต่คุณเป็นคนตัดสิน [พรอมต์ที่ดีขึ้น](@guide:prompts)ช่วยได้ตรงนี้ และถ้าคุณต้องการให้กฎกลับมาในรูปข้อมูล ดู[JSON ที่เชื่อถือได้จาก LLM](@guide:structured-output)

| การตัดสินใจ | ใครเป็นคนตัดสิน | เก็บไว้ที่ไหน |
| --- | --- | --- |
| ลำดับวันที่ เครื่องหมายทศนิยม | คุณ จากระบบต้นทาง | `RULES` |
| การสะกดแบบไหนคือหมวดหมู่เดียวกัน | AI เสนอ คุณอนุมัติ | `RULES` |
| อะไรนับว่าซ้ำ | คุณ | สคริปต์ |
| การใช้กฎ | Python | สคริปต์ |

## ขั้นที่ 3: ใช้กฎด้วย Python

สคริปต์ต้องใช้ Python 3.9 ขึ้นไป ไม่ใช้เครือข่ายและไม่ใช้คีย์

```python
import csv, io, re, unicodedata
from datetime import datetime
from decimal import Decimal

def tidy(value):
    return " ".join(unicodedata.normalize("NFC", value).split())

def read_rows(data, delimiter=None):
    text = data.decode("utf-8-sig")  # fails loudly if the file is not UTF-8
    if delimiter is None:
        first = text.split("\n", 1)[0]
        delimiter = max(",;\t", key=first.count)
    reader = csv.reader(io.StringIO(text, newline=""), delimiter=delimiter, strict=True)
    rows = [row for row in reader if any(cell.strip() for cell in row)]
    if not rows:
        raise ValueError("file is empty")
    header = [tidy(h).lower().replace(" ", "_") for h in rows[0]]
    if "" in header or len(set(header)) != len(header):
        raise ValueError(f"empty or repeated column name: {header}")
    return header, rows[1:]

def parse_date(value, formats):
    for fmt in formats:
        try:
            return datetime.strptime(value, fmt).date().isoformat()
        except ValueError:
            pass
    raise ValueError("unknown date")

def parse_amount(value, decimal_mark):
    group = "," if decimal_mark == "." else "."
    g, d = re.escape(group), re.escape(decimal_mark)
    if not re.fullmatch(rf"-?([1-9][0-9]{{0,2}}({g}[0-9]{{3}})+|[0-9]+)({d}[0-9]+)?", value):
        raise ValueError("unknown amount")
    return format(Decimal(value.replace(group, "").replace(decimal_mark, ".")), "f")

def clean(data, rules, delimiter=None):
    header, rows = read_rows(data, delimiter)
    missing = {rules["date"], rules["amount"], rules["category"]} - set(header)
    if missing:
        raise ValueError(f"missing columns: {sorted(missing)}")
    categories = {tidy(k).casefold(): v for k, v in rules["categories"].items()}
    good, rejected, seen, duplicates = [], [], set(), 0
    for number, row in enumerate(rows, 2):  # record number; the header is 1
        if len(row) != len(header):
            rejected.append((number, "wrong number of fields", row))
            continue
        record = {key: tidy(value) for key, value in zip(header, row)}
        try:
            record[rules["date"]] = parse_date(record[rules["date"]], rules["date_formats"])
            record[rules["amount"]] = parse_amount(record[rules["amount"]], rules["decimal_mark"])
            name = record[rules["category"]].casefold()
            record[rules["category"]] = categories[name]
        except KeyError:
            rejected.append((number, "unknown category", row))
            continue
        except ValueError as error:
            rejected.append((number, str(error), row))
            continue
        key = tuple(record.values())
        if key in seen:
            duplicates += 1
            continue
        seen.add(key)
        good.append(record)
    return header, good, rejected, duplicates

def safe_cell(value):
    """Mark text that a spreadsheet could run as a formula. Plain negative numbers stay."""
    if value.startswith(("=", "+", "-", "@", "\t", "\r", "\n", "＝", "＋", "－", "＠")):
        if not re.fullmatch(r"-[0-9]+(\.[0-9]+)?", value):
            return "'" + value
    return value

def to_csv(header, records):
    out = io.StringIO(newline="")
    writer = csv.writer(out)
    writer.writerow([safe_cell(h) for h in header])
    for record in records:
        writer.writerow([safe_cell(record[h]) for h in header])
    return out.getvalue()

RAW = ("\ufeffOrder Date;Customer;Category;Amount\r\n"
       "05/12/2026;  Ana   Silva ;Office;1.250,50\r\n"
       "2026-12-05;Ana Silva;office supplies;1250,50\r\n"
       "31/02/2026;Bo;office;10,00\r\n"
       "06/12/2026;=SUM(A1:A9);Travel;-20,00\r\n"
       "07/12/2026;Chi;gadgets;5,00\r\n"
       "08/12/2026;Dee;travel\r\n").encode("utf-8")

RULES = {
    "date": "order_date", "amount": "amount", "category": "category",
    "date_formats": ["%d/%m/%Y", "%Y-%m-%d"],
    "decimal_mark": ",",
    "categories": {"office": "Office", "office supplies": "Office", "travel": "Travel"},
}

header, good, rejected, duplicates = clean(RAW, RULES)
print(to_csv(header, good).replace("\r\n", "\n"), end="")
for number, reason, row in rejected:
    print("rejected record", number, reason)
print("duplicates removed:", duplicates)
assert len(good) + len(rejected) + duplicates == len(read_rows(RAW)[1])
assert (len(good), len(rejected), duplicates) == (2, 3, 1)

```

บันทึกเป็น `clean_csv.py` แล้วรัน `python3 clean_csv.py` ผลลัพธ์จากการรันเมื่อ 2026-12-05:

```text
order_date,customer,category,amount
2026-12-05,Ana Silva,Office,1250.50
2026-12-06,'=SUM(A1:A9),Travel,-20.00
rejected record 4 unknown date
rejected record 6 unknown category
rejected record 7 wrong number of fields
duplicates removed: 1
```

เรคคอร์ดเข้าไปหกรายการ ออกมาสะอาดสองรายการ ถูกปฏิเสธสามรายการ และซ้ำหนึ่งรายการ เลขเรคคอร์ดนับเฉพาะเรคคอร์ดที่ไม่ว่าง โดยแถวหัวตารางคือ 1 จึงอาจต่างจากเลขบรรทัดในโปรแกรมแก้ไข ถ้ามีบรรทัดว่างหรือมีการขึ้นบรรทัดใหม่ภายในฟิลด์

## ขั้นที่ 4: ทำไมสคริปต์จึงทำงานแบบนี้

**การอ่าน** [เอกสาร csv](https://docs.python.org/3/library/csv.html) ของ Python บอกให้เปิดไฟล์ด้วย `newline=''` เพื่อให้อ่านการขึ้นบรรทัดภายในฟิลด์ที่ครอบด้วยเครื่องหมายคำพูดได้ถูกต้อง สคริปต์ทำสิ่งเดียวกันด้วย `io.StringIO`

ส่วน[ตัวแปลงรหัส `utf-8-sig`](https://docs.python.org/3/library/codecs.html#module-encodings.utf_8_sig) จะตัด byte order mark ตอนต้นออก มิฉะนั้นมันจะติดอยู่กับชื่อคอลัมน์แรก ไฟล์ที่เข้ารหัสแบบอื่นจะเกิดข้อผิดพลาด ให้หาว่ารหัสจริงคืออะไรแล้วแก้บรรทัดนั้น

**ตัวคั่น** สคริปต์นับจุลภาค เซมิโคลอน และแท็บในบรรทัดแรก นี่เป็นการเดาแบบง่าย ซึ่งพลาดได้ถ้าหัวตารางมีอักขระตัวอื่นเหล่านั้น ถ้าคุณรู้ตัวคั่นอยู่แล้วให้ส่ง `delimiter=` ไลบรารีมาตรฐานยังมี `csv.Sniffer` ซึ่งเป็นการคาดเดาเชิงประสบการณ์เช่นกัน

**โครงสร้าง** [RFC 4180](https://www.rfc-editor.org/rfc/rfc4180) ซึ่งเป็นคำอธิบายเชิงให้ข้อมูล ไม่ใช่มาตรฐาน ระบุว่าแต่ละบรรทัดควรมีจำนวนฟิลด์เท่ากัน และช่องว่างเป็นส่วนหนึ่งของฟิลด์ ไฟล์จริงนั้นแตกต่างกันไป สคริปต์ปฏิเสธเรคคอร์ดที่จำนวนฟิลด์ผิดแทนที่จะเติมให้ครบ เพราะค่าที่หายอาจอยู่ตรงกลาง `strict=True` ทำให้ข้อมูลที่ใส่เครื่องหมายคำพูดผิดเกิดข้อผิดพลาด

**ค่าข้อมูล** ข้อความถูกปรับเป็น NFC ตามที่อธิบายใน[หน้า unicodedata](https://docs.python.org/3/library/unicodedata.html) และช่องว่างต่อเนื่อง รวมถึงการขึ้นบรรทัดภายในฟิลด์ จะกลายเป็นช่องว่างเดียว ถ้าคุณมีบันทึกที่การขึ้นบรรทัดสำคัญ ให้แก้ `tidy`

ยอดเงินใช้ `Decimal` กับรูปแบบที่เข้มงวด `1,2,3` จึงถูกปฏิเสธแทนที่จะอ่านเป็น 123 และ `0.500` ก็เช่นกันเมื่อจุดเป็นตัวคั่นหลักพัน ส่วนค่าอย่าง `1.250` ยังคงเป็นไปตามการตั้งค่า `decimal_mark` การตั้งค่านั้นจึงต้องถูกต้อง

**ข้อมูลซ้ำ** แถวจะนับว่าซ้ำก็ต่อเมื่อทุกคอลัมน์หลังทำความสะอาดตรงกันหมด การซื้อจริงสองครั้งที่ค่าเหมือนกันทุกอย่างก็จะถูกรวมด้วย ดังนั้นถ้าทำได้ให้ใส่รหัสคำสั่งซื้อในไฟล์ส่งออก

**สูตร** เซลล์อย่าง `=SUM(A1:A9)` อาจถูกสเปรดชีตรัน [หน้า CSV injection ของ OWASP](https://community.owasp.org/attacks/CSV_Injection) ระบุอักขระตัวแรกที่เสี่ยง สคริปต์เติมเครื่องหมายอัญประกาศเดี่ยวไว้ข้างหน้า แต่ OWASP เตือนว่า Excel อาจลบการป้องกันนี้หลังบันทึกแล้วเปิดใหม่ และไม่มีวิธีใดวิธีเดียวที่เหมาะกับทุกโปรแกรม ให้ถือว่าไฟล์จากคนแปลกหน้าไม่น่าเชื่อถือ

## ขั้นที่ 5: รันกับไฟล์ของคุณเอง

แทนตัวอย่าง `RAW` ด้วย `open("orders.csv", "rb").read()` แก้ `RULES` ลบ `assert` บรรทัดสุดท้ายซึ่งตรงกับจำนวนของตัวอย่างเท่านั้น แล้วเขียนผลลัพธ์:

```text
with open("orders_clean.csv", "w", newline="", encoding="utf-8-sig") as f:
    f.write(to_csv(header, good))
```

จากนั้นกระทบยอด นับเรคคอร์ด เปรียบเทียบยอดรวมที่คุณรู้จากระบบต้นทาง และเปิดแถวสะอาดสุ่มสิบแถวเทียบกับต้นฉบับ อ่านเรคคอร์ดที่ถูกปฏิเสธทุกรายการ ถ้าหลายรายการมีเหตุผลเดียวกัน แปลว่ายังขาดกฎ ให้เพิ่มแล้วรันทั้งไฟล์ใหม่ อย่าแก้ผลลัพธ์ด้วยมือ

## เจาะลึก: ไฟล์ใหญ่ขึ้นและการรันซ้ำ

เวอร์ชันนี้เก็บทั้งไฟล์ไว้ในหน่วยความจำ ซึ่งพอสำหรับไฟล์ส่งออกขนาดปานกลาง สำหรับไฟล์ใหญ่ ให้อ่านและเขียนทีละเรคคอร์ด และเก็บเฉพาะชุดคีย์ไว้ตรวจข้อมูลซ้ำ ไลบรารีอย่าง pandas มีเครื่องมือมากกว่า แลกกับการต้องพึ่งไลบรารีเพิ่ม และการเดาชนิดข้อมูลที่คุณต้องควบคุม

เก็บกฎกับไฟล์ทดสอบเล็ก ๆ ไว้ข้างสคริปต์ เมื่อเจอความยุ่งเหยิงแบบใหม่ ให้เพิ่มแถวในไฟล์ทดสอบก่อน แล้วค่อยแก้กฎ ถ้างานอยู่ในสเปรดชีตและปัญหาอยู่ที่สูตรมากกว่าการนำเข้า ใช้คู่มือ[AI ช่วยใช้ Excel](@guide:ai-for-excel) กฎที่ AI เสนออาจผิดอย่างมั่นใจ เช่นเดียวกับ[อาการหลอน](@guide:hallucination)แบบอื่น [เช็กลิสต์ตรวจข้อเท็จจริง](@res:hallucination)เป็นนิสัยที่มีประโยชน์

## คำถามที่พบบ่อย

### อัปโหลด CSV เข้าเครื่องมือ AI แล้วให้ทำความสะอาดเลยได้ไหม

สำหรับไฟล์เล็กมากที่ไม่มีข้อมูลอ่อนไหว ลองได้ แต่คุณต้องตรวจทุกแถว สคริปต์ทำให้การเปลี่ยนแปลงตรวจสอบได้และทำซ้ำได้

### ทำไมไม่ลบแถวเสียอัตโนมัติ

แถวที่ถูกปฏิเสธอาจเป็นคำสั่งซื้อจริงที่พิมพ์ผิด เก็บไว้พร้อมเหตุผล เพื่อให้มีคนแก้ที่ต้นทางได้

### ทำความสะอาดวันที่ที่ปนหลายรูปแบบอย่างไร

เรียงรูปแบบที่คุณรู้ว่าต้นทางสร้างขึ้นตามลำดับ อย่าใส่ทั้งแบบวันขึ้นก่อนและเดือนขึ้นก่อนสำหรับรูปแบบเดียวกันเด็ดขาด ค่าที่กำกวมจะถูกอ่านตามรูปแบบที่มาก่อน

### สคริปต์แก้ไฟล์ต้นฉบับของฉันไหม

ไม่ ตัวอย่างอ่านไบต์จากสตริง และเวอร์ชันที่ใช้ไฟล์ก็อ่านขาเข้าอย่างเดียว ให้เขียนลงชื่อไฟล์อื่น
