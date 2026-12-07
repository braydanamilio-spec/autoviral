---
id: what-is-api
title: API คืออะไร? คู่มือเข้าใจง่ายสำหรับผู้ใช้เครื่องมือ AI
description: API ให้โปรแกรมหนึ่งขอบางอย่างจากอีกโปรแกรม ทำความเข้าใจคำขอ คีย์ รหัสสถานะ และค่าใช้จ่าย พร้อมเดโม Python ที่รันออฟไลน์ได้
order: 228
category: basics
tags: การใช้ API|โปรโตคอล HTTP|เครื่องมือ AI
tagkeys: api|http|ai-tools
flow: โปรแกรมของคุณ>คำขอพร้อมคีย์>เซิร์ฟเวอร์ตรวจสอบ>คำตอบพร้อมสถานะ>โค้ดของคุณอ่านผล
glance: API=สัญญาระหว่างโปรแกรม|คำขอ=method ที่อยู่ header และ body|คีย์=ดูแลเหมือนรหัสผ่าน
anchors: API คืออะไร|อธิบาย API สำหรับมือใหม่|AI API key|API ทำงานอย่างไร
sources: MDN: API (glossary)|https://developer.mozilla.org/en-US/docs/Glossary/API;;MDN: Overview of HTTP|https://developer.mozilla.org/en-US/docs/Web/HTTP/Guides/Overview;;MDN: HTTP status codes|https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Status;;Claude API overview|https://platform.claude.com/docs/en/api/overview;;Claude Help Center: why the API is billed separately|https://support.claude.com/en/articles/9876003-i-have-a-paid-claude-subscription-pro-max-team-or-enterprise-plans-why-do-i-have-to-pay-separately-to-use-the-claude-api-and-console
related: api-key-safety, tokens, n8n-pricing-api-community, function-calling, automation
level: ผู้เริ่มต้น
value: อธิบาย API ผ่านทางเลือกที่ผู้ใช้เครื่องมือ AI ต้องเจอ (แอปแชตหรือ API คีย์ การเรียกเก็บเงิน) พร้อมเดโมคำขอและคำตอบแบบออฟไลน์ที่ครอบคลุมกรณีล้มเหลวเก้าแบบ
format: explainer-deep
opening: question
date: 2027-02-23
publish_at: 2027-02-23T02:00
verified: 2026-12-05
code_test: run
approved: 2026-12-05 owner standing rule 2026-12-04: web articles publish when QA passes; translation reviewed by a separate AI agent (owner decision 2026-12-05 relayed by coordinating session: no native review)
---

ทำไมเครื่องมือบางตัวขอให้คุณวาง "API key" ทั้งที่คุณมีบัญชีแชตที่ใช้งานได้อยู่แล้ว? เพราะทั้งสองเป็นคนละประตูกัน **API** (application programming interface) คือประตูสำหรับซอฟต์แวร์ เป็นชุดกติกาที่ให้โปรแกรมหนึ่งขอบางอย่างจากอีกโปรแกรมและได้คำตอบที่คาดเดาได้ ส่วนหน้าต่างแชตคือประตูสำหรับคน คีย์เป็นตัวบอกบริการว่าบัญชีไหนกำลังเคาะประตูฝั่งซอฟต์แวร์

ในทางปฏิบัติ การใช้ AI API หมายถึงโปรแกรมของคุณส่ง **คำขอ (request)** ผ่านเว็บ บริการตรวจคีย์ ทำงาน แล้วส่ง **คำตอบ (response)** กลับมาพร้อมรหัสสถานะและข้อมูล เนื้อหาที่เหลือของคู่มือนี้จะแยกประโยคนั้นออกเป็นส่วน ๆ

## แนวคิดแบบไม่ใช้ศัพท์เทคนิค

[อภิธานศัพท์ของ MDN](https://developer.mozilla.org/en-US/docs/Glossary/API) อธิบายว่า API คือความสามารถและกติกาภายในโปรแกรมที่ให้ซอฟต์แวร์อื่นโต้ตอบกับมันได้ ต่างจากการที่คนใช้งานผ่านหน้าจอ และยังเรียกมันว่าสัญญาแบบง่าย ๆ

คำว่า "สัญญา" มีประโยชน์มาก ผู้ให้บริการระบุว่าคุณขออะไรได้ ในรูปแบบใด และจะได้อะไรกลับมา คุณไม่จำเป็นต้องรู้ว่าข้างในทำงานอย่างไร ตราบใดที่ทั้งสองฝ่ายรักษาสัญญา ผู้ให้บริการก็เปลี่ยนระบบภายในได้โดยที่โปรแกรมของคุณยังทำงานต่อ

คำนี้กว้างกว่าบริการบนเว็บ เบราว์เซอร์ก็มี API สำหรับกล้องหรือตำแหน่งของคุณ แต่เมื่อเครื่องมือ AI พูดว่า "API" มักหมายถึง **web API** คือใช้สัญญานั้นด้วยการส่งข้อความผ่าน HTTP ซึ่งเป็นโปรโตคอลเดียวกับที่เบราว์เซอร์ใช้โหลดหน้าเว็บ

## แอปแชตกับ API ต่างกันอย่างไร

| คำถาม | แอปแชต | API |
| --- | --- | --- |
| ใครเป็นคนสั่งงาน | คุณ ด้วยการพิมพ์ | โปรแกรมของคุณ หรือเครื่องมือที่ทำแทนคุณ |
| คุณส่งอะไร | ข้อความ | ข้อมูลมีโครงสร้าง ส่วนใหญ่เป็น JSON |
| ได้อะไรกลับมา | ข้อความบนหน้าจอ | ข้อมูลที่โค้ดของคุณอ่านได้ |
| อะไรใช้ระบุตัวคุณ | การล็อกอิน | คีย์หรือ access token |
| เหมาะกับ | คิด ร่างงาน ถามครั้งเดียวจบ | ทำงานเดิมซ้ำ ๆ เชื่อมระบบเข้าด้วยกัน |

อย่าคิดเอาเองว่าค่าสมาชิกแชตครอบคลุมการใช้ API สำหรับ Claude [บทความช่วยเหลือของ Anthropic](https://support.claude.com/en/articles/9876003-i-have-a-paid-claude-subscription-pro-max-team-or-enterprise-plans-why-do-i-have-to-pay-separately-to-use-the-claude-api-and-console) ระบุว่าแพ็กเกจแบบเสียเงินกับ Console เป็นคนละผลิตภัณฑ์ และ API คิดเงินแยกต่างหาก พร้อมบอกด้วยว่าบางแพ็กเกจมีเครดิต API รายเดือนรวมอยู่ ผู้ให้บริการรายอื่นกำหนดเงื่อนไขของตัวเอง จึงควรอ่านหน้าราคาก่อนเชื่อมต่ออะไรก็ตาม

## ในคำขอมีอะไรบ้าง

[ภาพรวม HTTP ของ MDN](https://developer.mozilla.org/en-US/docs/Web/HTTP/Guides/Overview) ระบุส่วนประกอบไว้ ถ้าพูดแบบภาษาทั่วไปคือ

- **Method:** ประเภทของการกระทำ `GET` มักใช้อ่านข้อมูล ส่วน `POST` ส่งข้อมูลไปให้ประมวลผล
- **ที่อยู่ (URL):** บริการไหนและฟังก์ชันไหน ที่อยู่ของแต่ละฟังก์ชันมักเรียกว่า endpoint
- **Header:** ป้ายบนซองจดหมาย เช่น คุณคือใครและเนื้อหาอยู่ในรูปแบบใด
- **Body:** ตัวเนื้อหาเอง เช่น ข้อความของคุณและการตั้งค่า เขียนเป็น JSON

ตัวอย่างจริงของสัญญา: [ภาพรวม Claude API](https://platform.claude.com/docs/en/api/overview) ให้ที่อยู่หลัก `api.anthropic.com` ระบุ `POST /v1/messages` สำหรับส่งข้อความ และบอก header ที่คำขอ HTTP แบบตรงต้องมี ได้แก่ ข้อมูลยืนยันตัวตน `anthropic-version` และ `content-type` ไลบรารีฝั่งไคลเอนต์อย่างเป็นทางการ (SDK) จะเติมส่วนใหญ่ให้คุณเอง

JSON ก็คือข้อความที่มีช่องข้อมูลพร้อมชื่อ เช่น `{"text": "hello"}` ถ้าคุณอยากให้คำตอบของโมเดลเองมีรูปทรงตายตัว นั่นเป็นอีกเรื่องหนึ่ง ดู [การทำให้ได้ JSON ที่เชื่อถือได้จาก LLM](@guide:structured-output)

## สิ่งที่ได้กลับมา

คำตอบจะมี **รหัสสถานะ** header และโดยปกติมี body ให้อ่านรหัสก่อน ความหมายต่อไปนี้อ้างอิงตาม [เอกสารรหัสสถานะของ MDN](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Status)

| รหัส | ความหมาย | สิ่งที่ควรทำก่อน |
| --- | --- | --- |
| 200 | คำขอสำเร็จ | อ่าน body |
| 400 | เซิร์ฟเวอร์จะไม่ประมวลผลคำขอที่ผิดรูปแบบ | ตรวจ body และช่องข้อมูล |
| 401 | ยังไม่ได้ยืนยันตัวตน | ตรวจว่ามีคีย์และคีย์ถูกต้อง |
| 403 | รู้ว่าคุณเป็นใคร แต่ไม่อนุญาต | ตรวจสิทธิ์ของบัญชี |
| 404 | ไม่พบทรัพยากร | ตรวจที่อยู่ |
| 429 | ส่งคำขอมากเกินไปในช่วงเวลาหนึ่ง | ชะลอลง ดู [การจัดการข้อผิดพลาด 429](@guide:rate-limit-429) |
| 500 | เซิร์ฟเวอร์เจอปัญหาที่ไม่คาดคิด | รอ แล้วลองใหม่โดยจำกัดจำนวนครั้ง |

รหัส 200 หมายความว่าการรับส่งสำเร็จ ไม่ได้หมายความว่าคำตอบของ AI เป็นความจริง ตรวจสอบข้ออ้างสำคัญ เพราะโมเดลอาจ [แต่งเรื่องขึ้นมา](@guide:hallucination) ได้

## ลองแบบออฟไลน์ (รันได้จริง)

สคริปต์นี้ต้องใช้ Python 3.9 ขึ้นไป ไม่ต้องใช้เครือข่ายและไม่ต้องมีคีย์จริง สคริปต์สร้างออบเจกต์คำขอของจริงแต่ไม่เคยส่งออกไป ฟังก์ชันชื่อ `fake_server` สวมบทเป็นอีกฝั่งและ "สรุป" ด้วยการคืนประโยคแรก ไม่มี AI เกี่ยวข้อง จุดประสงค์คือให้เห็นตัวสัญญา

```python
import json
from urllib.parse import urlsplit
from urllib.request import Request

DEMO_KEY = "demo-key-not-real"
MAX_BODY = 10_000

def fake_server(request):
    """Plays the server: reads one request, returns (status, dict). No network."""
    url = urlsplit(request.full_url)
    if url.path != "/v1/summaries":
        return 404, {"error": "no such endpoint"}
    if request.get_method() != "POST":
        return 405, {"error": "use POST"}
    if request.get_header("Authorization") != "Bearer " + DEMO_KEY:
        return 401, {"error": "missing or wrong key"}
    raw = request.data or b""
    if len(raw) > MAX_BODY:
        return 413, {"error": "body too large"}
    try:
        body = json.loads(raw)
    except (ValueError, RecursionError):
        return 400, {"error": "body is not valid JSON"}
    text = body.get("text") if isinstance(body, dict) else None
    if not isinstance(text, str) or not text.strip():
        return 400, {"error": "field 'text' must be a non-empty string"}
    first = text.strip().split(".")[0]
    return 200, {"summary": first, "characters_in": len(text)}

def build(text, key=DEMO_KEY, path="/v1/summaries", method="POST", raw=None):
    data = raw if raw is not None else json.dumps({"text": text}).encode("utf-8")
    headers = {"Authorization": "Bearer " + key, "Content-Type": "application/json"}
    return Request("https://api.example.com" + path, data=data, headers=headers, method=method)

request = build("An API is a contract. The rest is detail.")
print(request.get_method(), request.full_url)
status, reply = fake_server(request)
print(status, reply)
assert status == 200 and reply["summary"] == "An API is a contract"

cases = [
    ("wrong key", build("hi", key="oops"), 401),
    ("wrong path", build("hi", path="/v1/summary"), 404),
    ("wrong method", build("hi", method="GET"), 405),
    ("broken JSON", build("", raw=b'{"text": '), 400),
    ("not an object", build("", raw=b'["hi"]'), 400),
    ("empty text", build("   "), 400),
    ("number as text", build(42), 400),
    ("bad bytes", build("", raw=b"\xff\xfe\x00"), 400),
    ("too large", build("x" * 20_000), 413),
]
for name, bad_request, expected in cases:
    status, reply = fake_server(bad_request)
    assert status == expected, (name, status, reply)
    print(f"{name}: {status} {reply['error']}")
```

บันทึกเป็น `try_api.py` แล้วรัน `python3 try_api.py` ผลลัพธ์จากการรันของเราเมื่อ 2026-12-05:

```text
POST https://api.example.com/v1/summaries
200 {'summary': 'An API is a contract', 'characters_in': 41}
wrong key: 401 missing or wrong key
wrong path: 404 no such endpoint
wrong method: 405 use POST
broken JSON: 400 body is not valid JSON
not an object: 400 field 'text' must be a non-empty string
empty text: 400 field 'text' must be a non-empty string
number as text: 400 field 'text' must be a non-empty string
bad bytes: 400 body is not valid JSON
too large: 413 body too large
```

เปลี่ยนทีละอย่างแล้วทายรหัสก่อนรัน คำสั่ง assert จะหยุดสคริปต์ถ้ากรณีใดไม่ทำงานตามที่อธิบายไว้อีกต่อไป สังเกตลำดับการตรวจ: ที่อยู่ method คีย์ ขนาด แล้วจึงเนื้อหา บริการจริงเลือกลำดับและรหัสของตัวเอง ดังนั้นให้ยึดตามเอกสารของเขา

## คีย์ ค่าใช้จ่าย และขีดจำกัด

API key ทำงานเหมือนรหัสผ่านที่ใช้เงินได้ อย่าให้หลุดไปอยู่ในภาพหน้าจอ เอกสารที่แชร์กัน โค้ดฝั่งหน้าบ้าน และ Git คู่มือ [การเก็บ API key ให้ปลอดภัย](@guide:api-key-safety) ของเราอธิบายว่าควรเก็บไว้ที่ไหนและต้องทำอะไรหลังคีย์รั่ว

AI API โดยทั่วไปคิดเงินตามปริมาณข้อความที่ประมวลผล นับเป็น [token](@guide:tokens) [สูตรลัดเรื่อง token](@res:tokens) ช่วยคุณประมาณได้ ผู้ให้บริการยังจำกัดความเร็วในการเรียกใช้ และบางรายจำกัดยอดเงินที่คุณใช้ได้ด้วย ภาพรวมของ Claude ที่ลิงก์ไว้ข้างบนกล่าวถึงขีดจำกัดทั้งสองแบบ

ทุกสิ่งที่คุณใส่ในคำขอจะออกจากคอมพิวเตอร์ของคุณ ก่อนส่งข้อมูลลูกค้าหรือข้อมูลส่วนบุคคล ให้อ่านเงื่อนไขด้านข้อมูลของผู้ให้บริการและทำตาม [เช็กลิสต์การใช้ AI อย่างปลอดภัย](@res:safety)

## คุณเจอ API ที่ไหนบ้างโดยไม่ต้องเขียนโค้ด

เครื่องมือระบบอัตโนมัติเชื่อมแอปต่าง ๆ ผ่าน API ของแอปเหล่านั้น และซ่อนคำขอไว้หลังแบบฟอร์ม เมื่อเครื่องมือแบบนั้นขอคีย์ แปลว่ามันจะเรียกบริการในนามบัญชีของคุณ คู่มือเริ่มต้นเรื่องระบบอัตโนมัติด้วย AI แสดงให้เห็นว่าขั้นตอนต่าง ๆ ต่อกันอย่างไร

โมเดล AI ยังขอให้โปรแกรมของคุณรันฟังก์ชันได้ ซึ่งฟังก์ชันนั้นอาจเรียก API อีกที เรียกว่า [function calling](@guide:function-calling) ส่วน [MCP](@guide:mcp) เป็นโปรโตคอลกลางสำหรับเชื่อมแอป AI เข้ากับเครื่องมือและข้อมูล จึงไม่ต้องคิดค้นการเชื่อมต่อแต่ละแบบขึ้นใหม่จากศูนย์

ยังมีทิศทางกลับกันด้วย เมื่อใช้ API โปรแกรมของคุณเป็นฝ่ายถาม ส่วนเมื่อใช้ webhook บริการอีกฝั่งจะเรียกหาคุณเมื่อมีบางอย่างเกิดขึ้น

## เมื่อไรที่คุณไม่ต้องใช้ API

ถ้าคุณทำงานอย่างหนึ่งเดือนละไม่กี่ครั้งและอ่านคำตอบทุกชิ้นเอง แอปแชตมักเพียงพอแล้ว API เพิ่มคีย์ที่ต้องปกป้อง ค่าใช้จ่ายที่ต้องเฝ้าดู และข้อผิดพลาดที่ต้องจัดการ มันเริ่มคุ้มเมื่อข้อมูลนำเข้ารูปแบบเดิมเข้ามาซ้ำแล้วซ้ำอีก หรือผลลัพธ์ต้องส่งตรงเข้าอีกระบบหนึ่ง

## เจาะลึก

web API จำนวนมากเรียกกันว่า REST หรือ RESTful เช่นที่ Anthropic เรียก API ของตัวเอง พูดแบบไม่เป็นทางการคือ ทรัพยากรมีที่อยู่ และคุณกระทำกับมันด้วย method ของ HTTP เป็นแนวทางการออกแบบ ไม่ได้รับประกันว่า API สองตัวจะหน้าตาเหมือนกัน

มีสามรายละเอียดที่สำคัญเมื่อโค้ดของคุณรันโดยไม่มีคนเฝ้า **Timeout:** ตัดสินใจว่าจะรอนานแค่ไหน **การลองใหม่:** การอ่านซ้ำมักไม่เป็นอันตราย แต่การส่ง `POST` ซ้ำอาจทำงานนั้นและคิดเงินสองรอบ ตรวจว่าผู้ให้บริการมีเอกสารบอกวิธีทำเครื่องหมายการส่งซ้ำหรือไม่ **เวอร์ชัน:** API บางตัวให้คุณระบุเวอร์ชัน เช่น header `anthropic-version` เพื่อไม่ให้พฤติกรรมเปลี่ยนโดยที่คุณไม่รู้ตัว

ผลลัพธ์ขนาดใหญ่มักแบ่งเป็นหน้า ภาพรวมของ Claude อธิบาย endpoint แบบรายการที่คืนมาหนึ่งหน้าพร้อม cursor สำหรับหน้าถัดไป ถ้ารายงานของคุณดูเหมือนมีแถวหายไป ให้ดูเรื่องการแบ่งหน้าก่อนจะสงสัยตัวข้อมูล

## คำถามที่พบบ่อย

### API เหมือนกับเว็บไซต์ไหม

ไม่เหมือน เว็บไซต์ส่งหน้ากลับมาให้คนอ่าน ส่วน web API ส่งข้อมูลกลับมาให้โปรแกรม บริษัทเดียวมักมีให้ทั้งสองแบบ โดยมีกติกาแยกกัน

### ต้องเขียนโค้ดเป็นไหมจึงจะใช้ API ได้

ไม่เสมอไป หลายเครื่องมือแค่ให้คุณวางคีย์ แต่การอ่านรหัสสถานะออกและรู้ว่าคุณกำลังส่งข้อมูลอะไรยังช่วยได้เมื่อมีบางอย่างล้มเหลว

### แชร์ API key ให้เพื่อนร่วมงานปลอดภัยไหม

ไม่ควร ถ้าผู้ให้บริการอนุญาต ให้ออกคีย์แยกให้แต่ละคนหรือแต่ละเครื่องมือ จะได้เพิกถอนคีย์หนึ่งโดยไม่กระทบคีย์อื่น

### ทำไมคำขอของฉันใช้ได้เมื่อวานแต่วันนี้ล้มเหลว

อ่านรหัสสถานะและข้อความผิดพลาดก่อน จุดที่มักต้องตรวจคือคีย์หมดอายุหรือถูกเพิกถอน ขีดจำกัดอัตราหรือยอดใช้จ่าย ที่อยู่หรือชื่อโมเดลที่เปลี่ยนไป และปัญหาฝั่งผู้ให้บริการ
