---
id: webhook
title: Webhook คืออะไร ตรวจลายเซ็นให้ปลอดภัย
description: webhook คือการที่บริการเรียก URL ของคุณเมื่อมีเหตุการณ์ สร้างตัวรับที่ปลอดภัยด้วย Python: ลายเซ็น HMAC, raw body, กันการเล่นซ้ำและรายการซ้ำ
order: 229
category: workflows
tags: เว็บฮุก (webhook)|ลายเซ็น HMAC|ความปลอดภัย
tagkeys: webhook|hmac|security
flow: เกิดเหตุการณ์>ผู้ส่งเซ็น body>คุณตรวจไบต์ดิบ>เช็กอายุและ event ID>เข้าคิว แล้วตอบ 2xx
glance: ตรวจก่อน=ก่อน parse หรือลงมือทำ|เปรียบเทียบด้วย=hmac.compare_digest|จัดการด้วย=การเล่นซ้ำและรายการซ้ำ
anchors: webhook คืออะไร|ตรวจลายเซ็น webhook|webhook HMAC Python|webhook replay attack
sources: GitHub: validating webhook deliveries|https://docs.github.com/en/webhooks/using-webhooks/validating-webhook-deliveries;;GitHub: best practices for webhooks|https://docs.github.com/en/webhooks/using-webhooks/best-practices-for-using-webhooks;;Stripe: receive events in your webhook endpoint|https://docs.stripe.com/webhooks;;Python: hmac module|https://docs.python.org/3/library/hmac.html;;Python: http.server module|https://docs.python.org/3/library/http.server.html
related: api-key-safety, automation, n8n-pricing-api-community, rate-limit-429, prompt-injection
level: ระดับกลาง
value: ตัวรับที่ใช้ไลบรารีมาตรฐานและผ่านการทดสอบแล้ว ตรวจกับค่าทดสอบที่ GitHub เผยแพร่ แล้วทดลองกรณีดัดแปลงข้อมูล เล่นซ้ำ รายการซ้ำ header ผิดรูป และการหมุนคีย์แบบออฟไลน์
format: mini-project
opening: situation
date: 2027-03-03
publish_at: 2027-03-03T02:00
verified: 2026-12-05
code_test: run
approved: 2026-12-05 owner standing rule 2026-12-04: web articles publish when QA passes; translation reviewed by a separate AI agent (owner decision 2026-12-05 relayed by coordinating session: no native review)
---

ระบบรับคำสั่งซื้อของร้านต้องรู้ทันทีเมื่อการชำระเงินสำเร็จ คุณจึงให้ URL บนเซิร์ฟเวอร์ของคุณแก่บริการชำระเงิน นับจากนั้น ใครก็ตามที่รู้ URL นี้ก็ส่งข้อความว่า "จ่ายแล้ว" เข้ามาได้เช่นกัน นี่คือปัญหาทั้งหมดของ webhook ในฉากเดียว

**webhook** คือคำขอ HTTP ซึ่งมักเป็น `POST` ที่บริการส่งมายัง URL ของคุณเมื่อมีบางอย่างเกิดขึ้น การรับอย่างปลอดภัยคือ คำนวณ HMAC ของ **raw request body** ด้วย secret ที่คุณใช้ร่วมกับผู้ส่ง เปรียบเทียบแบบใช้เวลาคงที่กับ header ลายเซ็น ปฏิเสธการส่งที่เก่าหรือซ้ำ แล้วจึงลงมือทำ ในมินิโปรเจกต์นี้คุณจะสร้างการตรวจเหล่านั้นและลองโจมตีมันเอง

## webhook หรือ polling

ในการเรียก [API](@guide:what-is-api) ตามปกติ โปรแกรมของคุณถามแล้วบริการตอบ หากอยากรู้เหตุการณ์ใหม่ด้วยวิธีนี้ คุณต้องถามไปเรื่อย ๆ ซึ่งเรียกว่า polling ส่วน webhook กลับทิศทาง

| | Polling API | รับ webhook |
| --- | --- | --- |
| ใครเริ่ม | คุณ | ผู้ส่ง |
| ต้องมี | ตัวตั้งเวลา | ที่อยู่ HTTPS สาธารณะ |
| ความเสี่ยงหลัก | เรียกเปล่าประโยชน์ และ [rate limit](@guide:rate-limit-429) | การส่งปลอม ซ้ำ หรือตกหล่น |
| ตามทันอย่างไร | polling รอบถัดไป | ผู้ส่งลองใหม่ หรือเครื่องมือส่งซ้ำ ถ้ามีให้ |

ในเครื่องมือแบบไม่ต้องเขียนโค้ด webhook มักเป็นตัวกระตุ้นที่เริ่มเวิร์กโฟลว์ ถ้าเป็นกรณีของคุณ ให้เริ่มจากพื้นฐานระบบอัตโนมัติด้วย AI และตัววางแผนระบบอัตโนมัติชิ้นแรก แล้วตรวจว่าเครื่องมือของคุณเช็กลายเซ็นแบบใด

## ลายเซ็นทำงานอย่างไร

คุณกับผู้ส่งมี secret ร่วมกัน ผู้ส่งนำ body ไปผ่าน HMAC ด้วย SHA-256 โดยใช้ secret นั้นเป็นคีย์ แล้วใส่ผลลัพธ์ใน header คุณคำนวณซ้ำแบบเดียวกัน ถ้าตรงกัน แสดงว่าผู้ส่งรู้ secret และไบต์ที่เซ็นไว้ไม่ถูกเปลี่ยน แต่มันไม่ได้ซ่อนเนื้อหา นั่นเป็นหน้าที่ของ HTTPS

ผู้ให้บริการแต่ละรายต่างกัน จึงต้องคัดลอกสูตรที่แน่นอนจากหน้าของรายนั้น

| ผู้ให้บริการ | Header | สิ่งที่ถูกเซ็น |
| --- | --- | --- |
| [GitHub](https://docs.github.com/en/webhooks/using-webhooks/validating-webhook-deliveries) | `X-Hub-Signature-256` ค่าขึ้นต้นด้วย `sha256=` | payload |
| [Stripe](https://docs.stripe.com/webhooks) | `Stripe-Signature` มีรายการ `t=` และ `v1=` | timestamp จุดหนึ่งจุด แล้วตามด้วย raw body |

ถ้าผู้ให้บริการมีไลบรารีทางการ ให้ใช้ตัวนั้นก่อน Stripe แนะนำให้ใช้ไลบรารีของตนมากกว่าการตรวจเอง แต่การเขียนการตรวจด้วยมือสักครั้งยังเป็นวิธีที่เร็วที่สุดในการเข้าใจว่าอะไรผิดพลาดได้บ้าง

## โปรเจกต์: สิ่งที่คุณจะสร้าง

เดโมของเราใช้ header ของตัวเองคือ `t=<seconds>,v1=<hex>` ซึ่งมีรูปแบบตามแนวคิดของ Stripe มัน**ไม่ใช่**ตัวตรวจที่เสียบใช้แทนของผู้ให้บริการรายใดได้ ขั้นตอนตามลำดับ

1. ปฏิเสธเมื่อไม่มี secret และเมื่อ body ใหญ่เกินไป
2. parse header อย่างเข้มงวด: timestamp หนึ่งค่า ลายเซ็นอย่างน้อยหนึ่งค่า
3. คำนวณ HMAC จากไบต์ตามที่ได้รับมาทุกประการ
4. เปรียบเทียบด้วย `hmac.compare_digest`
5. ตรวจว่า timestamp อยู่ในช่วงห้านาที
6. ถึงตอนนี้จึง parse JSON และอ่าน event ID
7. เข้าคิวเหตุการณ์ใหม่ครั้งเดียว และตอบกลับให้เร็ว

## โค้ด (รันได้)

Python 3.9 ขึ้นไป ใช้เฉพาะไลบรารีมาตรฐาน ไม่ใช้เครือข่าย นาฬิกาถูกส่งเข้ามาเป็นตัวเลข ทุกการรันจึงให้พฤติกรรมเหมือนกัน การตรวจแรกทำซ้ำค่า secret ทดสอบ payload และลายเซ็นที่ GitHub เผยแพร่

```python
import hashlib
import hmac
import json
import re

TOLERANCE = 300          # seconds
MAX_BODY = 100_000       # bytes
SECRET = b"test-secret-only-for-this-demo"

def sign(secret, timestamp, body):
    message = str(timestamp).encode("ascii") + b"." + body
    return hmac.new(secret, message, hashlib.sha256).hexdigest()

def verify(secret, header, body, now):
    """Return None if the signature and age are fine, else the reason."""
    if not secret:
        return "server has no secret"
    if len(body) > MAX_BODY:
        return "body too large"
    stamps, signatures = [], []
    for part in (header or "")[:1000].split(","):
        name, _, value = part.strip().partition("=")
        if name == "t":
            stamps.append(value)
        elif name == "v1":
            signatures.append(value)
    if len(stamps) != 1 or not re.fullmatch(r"[0-9]{1,12}", stamps[0]) or not signatures:
        return "malformed header"
    expected = sign(secret, stamps[0], body).encode("ascii")
    if not any(hmac.compare_digest(expected, s.encode("utf-8", "replace")) for s in signatures):
        return "bad signature"
    if abs(now - int(stamps[0])) > TOLERANCE:
        return "timestamp outside tolerance"
    return None

def receive(header, body, now, seen, queue):
    """Return an HTTP status code. Slow work happens later, from the queue."""
    problem = verify(SECRET, header, body, now)
    if problem:
        print("  rejected:", problem)
        return 413 if problem == "body too large" else 401
    try:
        event = json.loads(body)
        event_id = event["id"]
    except (ValueError, KeyError, TypeError, RecursionError):
        return 400
    if not isinstance(event_id, str) or not event_id:
        return 400
    if event_id in seen:
        return 200               # already accepted: say OK, do nothing
    queue.append(event)
    seen.add(event_id)
    return 200

# Check the HMAC itself against the test values GitHub publishes.
github = hmac.new(b"It's a Secret to Everybody", b"Hello, World!", hashlib.sha256).hexdigest()
assert github == "757107ea0eb2509fc211221cce984b8a37570b6d7586c22c46f4379c8b043e17"
print("GitHub test vector: ok")

NOW = 1_800_000_000          # a fixed clock, so every run is the same
body = b'{"id": "evt_1", "type": "order.paid", "amount": 25}'
header = f"t={NOW},v1={sign(SECRET, NOW, body)}"
seen, queue = set(), []

def check(label, expected, head, data, now=NOW):
    status = receive(head, data, now, seen, queue)
    print(label, status)
    assert status == expected, label

def signed(data, stamp=NOW):
    return f"t={stamp},v1={sign(SECRET, stamp, data)}"

check("valid delivery", 200, header, body)
check("same delivery again", 200, header, body)
check("body changed", 401, header, body.replace(b"25", b"2500"))
check("re-serialised JSON", 401, header, json.dumps(json.loads(body), indent=2).encode())
check("old delivery replayed", 401, header, body, now=NOW + 301)
check("no header", 401, None, body)
check("non-ASCII signature", 401, f"t={NOW},v1=chữ-ký", body)
check("timestamp not a number", 401, "t=abc,v1=00", body)
check("two timestamps", 401, "t=1," + header, body)
check("old key plus new key", 200, f"t={NOW},v1=00,v1={sign(SECRET, NOW, body)}", body)
check("signed but not JSON", 400, signed(b"hello"), b"hello")
check("signed but no id", 400, signed(b"[1]"), b"[1]")
check("body too large", 413, header, b"x" * 100_001)
assert verify(b"", header, body, NOW) == "server has no secret"
assert len(queue) == 1
print("events queued:", len(queue))
```

บันทึกเป็น `hook.py` แล้วรัน `python3 hook.py` ผลจากการรันของเราเมื่อ 2026-12-05

```text
GitHub test vector: ok
valid delivery 200
same delivery again 200
  rejected: bad signature
body changed 401
  rejected: bad signature
re-serialised JSON 401
  rejected: timestamp outside tolerance
old delivery replayed 401
  rejected: malformed header
no header 401
  rejected: bad signature
non-ASCII signature 401
  rejected: malformed header
timestamp not a number 401
  rejected: malformed header
two timestamps 401
old key plus new key 200
signed but not JSON 400
signed but no id 400
  rejected: body too large
body too large 413
events queued: 1
```

## อ่านผลลัพธ์

**Body changed** การแก้จำนวนเงินทำให้ลายเซ็นใช้ไม่ได้

**Re-serialised JSON** ข้อมูลเหมือนกันทุกอย่าง แต่การเว้นวรรคต่างกัน ไบต์จึงต่างกัน นี่คือข้อผิดพลาดที่ต้องระวังในเว็บเฟรมเวิร์ก เพราะมัน parse body ให้คุณ แล้วคุณก็ไปเซ็นฉบับที่เขียนขึ้นใหม่ของตัวเอง หน้าของ Stripe บอกชัดว่าต้องใช้ raw body ให้อ่านไบต์ก่อน ตรวจ แล้วค่อย parse

**Non-ASCII signature** ตาม [เอกสาร hmac](https://docs.python.org/3/library/hmac.html) `compare_digest` รับข้อความได้เฉพาะเมื่อเป็น ASCII การเข้ารหัสทั้งสองฝั่งเป็นไบต์ทำให้ header แปลก ๆ ถูกปฏิเสธแทนที่จะเกิดข้อผิดพลาด อย่าใช้ `==` ซึ่งอาจรั่วข้อมูลจากเวลาที่ใช้เปรียบเทียบ

**Old key plus new key** header อาจมีหลายลายเซ็น และตรงเพียงหนึ่งก็พอ Stripe อธิบายกรณีนี้ในช่วงหมุน secret

**Same delivery again** ตอบ 200 แต่ไม่เข้าคิวอะไร รายการซ้ำไม่ใช่การโจมตีในตัวเอง การตอบด้วยข้อผิดพลาดอาจยิ่งเชิญให้ส่งซ้ำมากขึ้น

## การเล่นซ้ำและรายการซ้ำ

ข้อความที่ถูกดักไว้พร้อมลายเซ็นถูกต้องจะยังถูกต้องต่อไป เว้นแต่คุณจะจำกัดมัน มีเครื่องมือสองอย่างช่วยได้ **timestamp ที่ถูกเซ็น** ทำให้ปฏิเสธข้อความเก่าได้ ไลบรารีของ Stripe ตั้งค่าเริ่มต้นความคลาดเคลื่อนไว้ห้านาที และการลองใหม่จะได้ timestamp ใหม่ ส่วน **บันทึก ID ที่ประมวลผลแล้ว** ป้องกันไม่ให้เหตุการณ์เดียวกันทำงานสองครั้ง

รูปแบบของ GitHub เซ็น payload โดยไม่มี timestamp [แนวปฏิบัติที่ดี](https://docs.github.com/en/webhooks/using-webhooks/best-practices-for-using-webhooks) ของเขาชี้ไปที่ header `X-GitHub-Delivery` ซึ่งคงค่าเดิมเมื่อส่งซ้ำ ข้อสรุปของเราคือ เนื่องจากลายเซ็นครอบคลุม payload แต่ไม่ครอบคลุม header นั้น จึงควรถือ header เป็นตัวช่วยกันรายการซ้ำ และทำให้ตัวการกระทำเองปลอดภัยเมื่อทำซ้ำด้วย เช่น ตรวจว่าคำสั่งซื้อถูกทำเครื่องหมายว่าจ่ายแล้วหรือยัง

## นำไปใช้บนเซิร์ฟเวอร์จริง

`receive` เข้าใจเฉพาะ header เดโมข้างต้น สำหรับ GitHub, Stripe หรือผู้ส่งจริงรายอื่น ให้แทน `verify` ด้วยสูตรหรือไลบรารีทางการของรายนั้น มิฉะนั้นการส่งจริงทุกครั้งจะถูกปฏิเสธ ส่งสตริง header และไบต์ของ body ที่ไม่ถูกแตะต้องให้ พร้อมเวลาปัจจุบันจาก `int(time.time())` จากนั้น

- ให้บริการผ่าน HTTPS เท่านั้น และเปิดการตรวจใบรับรองไว้ที่ฝั่งผู้ส่ง
- โหลด secret จากตัวแปรสภาพแวดล้อมหรือที่เก็บ secret ห้ามเขียนในโค้ด ดู [การเก็บคีย์ให้ปลอดภัย](@guide:api-key-safety)
- จำกัดขนาด body ระหว่างอ่าน ไม่ใช่หลังโหลดทั้งหมดเข้าหน่วยความจำแล้ว
- แทน set และ list ในหน่วยความจำด้วยฐานข้อมูลและคิวจริง ทำให้ "บันทึก ID" กับ "เข้าคิว" สำเร็จหรือล้มเหลวพร้อมกัน โดยมี unique constraint บน ID
- ตอบให้เร็ว GitHub คาดหวังคำตอบ 2xx ภายใน 10 วินาที ส่วน Stripe ขอให้ตอบก่อนทำงานที่ช้า
- อย่าสร้างตัวรับสาธารณะบน `http.server` เพราะ [เอกสาร](https://docs.python.org/3/library/http.server.html) ระบุว่าไม่แนะนำสำหรับงานจริง
- บันทึกการปฏิเสธพร้อมเหตุผล แต่ไม่บันทึก secret หรือ payload ทั้งก้อน

บางเฟรมเวิร์กบล็อกคำขอ `POST` จากภายนอกด้วยการป้องกัน cross-site request forgery Stripe ระบุว่าคุณอาจต้องยกเว้น route ของ webhook ให้ทำเฉพาะ route นี้ และทำเมื่อมีการตรวจลายเซ็นแล้วเท่านั้น

## สิ่งที่ลายเซ็นที่ถูกต้องไม่ได้พิสูจน์

มันไม่ได้ทำให้เนื้อหาไม่มีพิษภัย ข้อความหมายเหตุของลูกค้าภายในเหตุการณ์จริงก็ยังเป็นข้อความที่คนแปลกหน้าเขียน ถ้าจะส่งต่อให้โมเดล ให้อ่านเรื่อง [prompt injection](@guide:prompt-injection) และให้การกระทำที่เสี่ยงต้องผ่านคนตรวจก่อน [เช็กลิสต์การใช้ AI อย่างปลอดภัย](@res:safety) เป็นการตรวจรอบสองที่มีประโยชน์ ถ้าข้อมูลเป็นข้อมูลส่วนบุคคล ให้กำหนดว่าจะเก็บนานเท่าใดและระบุไว้ในประกาศความเป็นส่วนตัว

หากพบข้อผิดพลาดในคู่มือนี้ กรุณา [แจ้งเรา](@page:contact)

## เจาะลึก

**ไม่รับประกันลำดับ** Stripe ระบุว่าเหตุการณ์อาจมาถึงไม่ตรงตามลำดับที่เกิด อย่าให้เหตุการณ์ "created" ที่มาช้าเขียนทับสถานะ "paid" ที่ใหม่กว่า ถ้าไม่แน่ใจ ให้ดึงอ็อบเจกต์ปัจจุบันจาก API

**การส่งตกหล่นเกิดขึ้นได้** พฤติกรรมการลองใหม่ต่างกัน Stripe มีเอกสารว่าลองใหม่อัตโนมัติแบบ exponential backoff นานสูงสุดสามวันในโหมด live ส่วนหน้าของ GitHub ให้คุณสั่งส่ง webhook ที่ตกหล่นซ้ำหลังระบบล่ม อย่าสันนิษฐานว่าผู้ให้บริการของคุณลองใหม่เลยจนกว่าจะอ่านหน้าของเขา งานกระทบยอดเป็นระยะที่เทียบบันทึกของคุณกับของผู้ให้บริการคือตัวกันพลาดที่เหมาะสม

**ทำไมใช้ HMAC ไม่ใช่แฮชธรรมดา** ใครก็แฮช body ได้ มีเพียงผู้ถือ secret ที่สร้าง HMAC ที่ตรงกันได้ แต่ก็หมายความว่าคุณเองก็สร้างได้ จึงพิสูจน์แหล่งที่มาระหว่างสองฝ่าย ไม่ใช่ต่อคนนอก

## คำถามที่พบบ่อย

### ใส่ token ลับใน URL พอไหม

อ่อนกว่า URL มักไปโผล่ใน log และภาพหน้าจอ และ token ไม่บอกว่า body ถูกแก้หรือไม่ ใช้ลายเซ็นเมื่อผู้ส่งมีให้

### ถ้าผู้ให้บริการไม่เซ็น webhook ทำอย่างไร

ถือว่าการเรียกเป็นเพียงคำใบ้ ดึงอ็อบเจกต์จริงจาก API ของผู้ให้บริการด้วยข้อมูลรับรองของคุณเองก่อนลงมือ และจำกัดการเข้าถึงด้วยวิธีอื่นที่ผู้ให้บริการระบุไว้ในเอกสาร

### secret ถูกแล้วทำไมตรวจไม่ผ่าน

ตรวจว่าคุณเซ็นจากไบต์ดิบ ใช้ secret ของ endpoint และโหมดนี้โดยเฉพาะ ใส่ timestamp หรือคำนำหน้าตามที่ผู้ให้บริการอธิบาย และเปรียบเทียบ hex กับ hex

### ทดสอบโดยไม่มี URL สาธารณะได้ไหม

ได้ สคริปต์ข้างต้นไม่ต้องใช้เลย สำหรับเหตุการณ์จริง ผู้ให้บริการบางรายมีเครื่องมือส่งต่อ เช่น Stripe CLI และบริการ tunnelling สามารถเปิดพอร์ตในเครื่องสำหรับทดสอบชั่วคราว
