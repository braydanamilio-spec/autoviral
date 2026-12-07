---
id: rate-limit-429
title: API 429 Rate Limit: ลองใหม่ด้วย Backoff ใน Python
description: รอตาม Retry-After ถ้าไม่มีให้ backoff พร้อม jitter แบบสุ่ม และหยุดเมื่อเป็นข้อผิดพลาดโควตา พร้อมฟังก์ชัน retry ที่ทดสอบแล้ว
order: 209
category: agents-tools
tags: rate limit|HTTP 429|การลองใหม่
tagkeys: rate-limit|http-429|retry
flow: อ่านสถานะและ body>ลองใหม่ได้ไหม>ใช้ Retry-After>ไม่มีก็ backoff พร้อม jitter>หยุดเมื่อหมดงบ
glance: ทางเลือกแรก=ทำตาม Retry-After|ทางสำรอง=exponential backoff พร้อม jitter|ห้ามลองซ้ำ=ข้อผิดพลาดด้านวงเงินหรือโควตา
anchors: 429 rate limit|429 Too Many Requests API|exponential backoff Python|retry พร้อม backoff LLM API
sources: Claude: rate limits|https://platform.claude.com/docs/en/api/rate-limits;;Claude: errors and retries|https://platform.claude.com/docs/en/api/errors;;OpenAI: rate limits|https://developers.openai.com/api/docs/guides/rate-limits;;Gemini API: rate limits|https://aistudio.google.com/docs/rate-limits;;RFC 6585: status 429|https://www.rfc-editor.org/rfc/rfc6585#section-4;;RFC 9110: Retry-After|https://www.rfc-editor.org/rfc/rfc9110.html;;Python: urllib.error|https://docs.python.org/3/library/urllib.error.html
related: function-calling, caching, llm-tokens-per-second, agent-skills, tokens, agent-cost
level: ระดับกลาง
value: ฟังก์ชัน retry ที่ทดสอบแล้ว อ่านค่า Retry-After มี jitter งบเวลา และตรวจจับวงเงิน พร้อมตารางแยกชนิดของ 429
format: decision-tree
opening: question
date: 2027-01-28
publish_at: 2027-01-28T02:00
verified: 2026-12-05
code_test: run
approved: 2026-12-05 owner standing rule 2026-12-04: web articles publish when QA passes; translation reviewed by a separate AI agent (owner decision 2026-12-05 relayed by coordinating session: no native review)
---

เจอ `429 Too Many Requests` จาก API ใช่ไหม **รอ แล้วลองใหม่ในจำนวนครั้งจำกัด** ถ้าคำตอบมีเฮดเดอร์ `Retry-After` ให้รออย่างน้อยตามนั้น ถ้าไม่มี ให้เพิ่มเวลาหน่วงฐานเป็นสองเท่าหลังล้มเหลวแต่ละครั้ง เติมความสุ่ม และกำหนดเพดาน แต่อ่าน body ของข้อผิดพลาดก่อน เพราะ 429 บางอย่างหมายถึงวงเงินหรือโควตา ซึ่งลองใหม่กี่ครั้งก็ไม่หาย

## รหัสนี้บอกอะไรจริง ๆ

[RFC 6585](https://www.rfc-editor.org/rfc/rfc6585#section-4) นิยาม 429 ว่าผู้ใช้ส่งคำขอมากเกินไปในช่วงเวลาหนึ่ง คำตอบอาจมี `Retry-After` มาตรฐานไม่ได้กำหนดว่าเซิร์ฟเวอร์นับคำขอหรือระบุตัวคุณอย่างไร ดังนั้นแต่ละ API จึงมีกฎของตัวเอง

กับ API ของโมเดลภาษา คำว่า "มากเกินไป" มักไม่ใช่เรื่องจำนวนคำขอ [Claude API](https://platform.claude.com/docs/en/api/rate-limits) วัดคำขอ token ขาเข้า และ token ขาออกต่อนาที [OpenAI](https://developers.openai.com/api/docs/guides/rate-limits) ระบุคำขอและ token ต่อนาทีและต่อวัน รวมถึงค่าอื่น ๆ ส่วน [Gemini](https://aistudio.google.com/docs/rate-limits) มักวัดคำขอต่อนาที token ขาเข้าต่อนาที และคำขอต่อวัน โดยคิดต่อโปรเจกต์ ไม่ใช่ต่อ API key เพดานใดถึงก่อน เพดานนั้นจะหยุดคุณ

คำขอยาวมากสิบครั้งจึงอาจถูกจำกัด ขณะที่คำขอสั้นร้อยครั้งผ่าน [token คืออะไร](@guide:tokens) อธิบายหน่วยนี้ และ [ตัวนับ token](/th/apps/ai-token-counter/) ช่วยประมาณขนาดพรอมต์

## ตัดสินใจก่อนลองใหม่

ไล่ตามรายการนี้และหยุดที่ข้อแรกที่ตรง

1. **body ระบุวงเงินใช้จ่าย โควตา หรือการเรียกเก็บเงิน?** หยุดแล้วแจ้งคน
2. **คำตอบมี `Retry-After`?** รออย่างน้อยตามนั้น
3. **เป็นข้อผิดพลาดชั่วคราวไหม (429, 500, 502, 503, 504 หรือ 529 ของ Claude)?** backoff พร้อม jitter
4. **อย่างอื่น เช่น 400, 401 หรือ 403?** แก้คำขอหรือคีย์ การลองใหม่คือการทำผิดซ้ำ
5. **หมดจำนวนครั้งหรือเวลา?** ยอมแพ้อย่างเรียบร้อยและเก็บงานไว้ทำภายหลัง

| สิ่งที่เห็น | ความหมาย | สิ่งที่ควรทำ |
| --- | --- | --- |
| 429 พร้อม `Retry-After` | rate limit ชั่วคราว | รอแล้วลองใหม่ |
| Claude `enforced_spend_limit_reached` | เพดานค่าใช้จ่ายรายเดือนของ tier | หยุด ไม่มีการส่ง `retry-after` |
| OpenAI `insufficient_quota` หรือ `billing_hard_limit_reached` | โควตาหรือการเรียกเก็บเงิน | ต้องมีคนจัดการ |
| Claude `ramp_limit_exceeded` | การใช้งานพุ่งเร็วเกินไป | รอ แล้วค่อย ๆ เพิ่ม |
| OpenAI `slow_down` | อัตราคำขอเพิ่มเร็วเกินไป | ลดทราฟฟิก ไต่ขึ้นช้า ๆ |
| Claude 529 `overloaded_error` | บริการรับภาระเกิน | backoff ไม่ใช่โควตาของคุณ |

ชื่อเหล่านี้มาจากหน้าทางการตามที่อ่านเมื่อ 2026-12-05 โปรดสังเกตว่าเพดานค่าใช้จ่ายกับ rate limit ปกติของ Claude ใช้ชนิดข้อผิดพลาด `rate_limit_error` เหมือนกัน ใน Messages API ให้แยกด้วย `error.details.error_code`

## ฟังก์ชัน retry ที่รันได้

ใช้แค่ไลบรารีมาตรฐาน ตัวจำลองในการทดสอบโยนออบเจกต์ `urllib.error.HTTPError` ของจริง และเวลาถูกจำลอง จึงรันแบบออฟไลน์และเสร็จทันที

```python
import io
import json
import random
import time
import urllib.error
from datetime import timezone
from email.message import Message
from email.utils import parsedate_to_datetime

RETRY_STATUS = {429, 500, 502, 503, 504, 529}
HARD_CODES = {"enforced_spend_limit_reached", "insufficient_quota", "billing_hard_limit_reached"}

def retry_after(headers, now):
    value = (headers.get("Retry-After") or "").strip()
    if value.isascii() and value.isdigit():
        return float(value)
    try:
        when = parsedate_to_datetime(value)
    except (TypeError, ValueError):
        return None
    if when.tzinfo is None:
        when = when.replace(tzinfo=timezone.utc)
    return max(0.0, when.timestamp() - now)

def error_codes(error):
    try:
        info = json.loads(error.read())["error"]
        return {info.get("code"), info.get("type"), (info.get("details") or {}).get("error_code")}
    except (ValueError, KeyError, TypeError, AttributeError):
        return set()

def call_with_retry(send, max_attempts=5, budget=60.0, base=1.0, cap=20.0,
                    sleep=time.sleep, clock=time.time, rand=random.uniform):
    start = clock()
    for attempt in range(1, max_attempts + 1):
        try:
            return send()
        except urllib.error.HTTPError as error:
            hint = error.headers.get("x-should-retry")
            retryable = hint == "true" or (hint != "false" and error.code in RETRY_STATUS)
            if not retryable or error_codes(error) & HARD_CODES or attempt == max_attempts:
                raise
            wait = rand(0, min(cap, base * 2 ** (attempt - 1)))
            server = retry_after(error.headers, clock())
            if server is not None:
                wait = server + rand(0, 1)
            if clock() - start + wait > budget:
                raise
            print(f"attempt {attempt}: HTTP {error.code}, waiting {wait:.1f}s")
            sleep(wait)

# Offline test doubles: no network, no real waiting.
def failure(status, headers=None, body=None):
    head = Message()
    for key, value in (headers or {}).items():
        head[key] = value
    data = io.BytesIO(json.dumps(body or {}).encode())
    return urllib.error.HTTPError("https://api.example.test", status, "error", head, data)

def server(*outcomes):
    queue = list(outcomes)
    def send():
        item = queue.pop(0)
        if isinstance(item, Exception):
            raise item
        return item
    return send

now = [0.0]
def run(send, **options):
    now[0] = 0.0
    def sleep(seconds):
        now[0] += seconds
    return call_with_retry(send, sleep=sleep, clock=lambda: now[0],
                           rand=lambda low, high: high, **options)

print(run(server(failure(429, {"Retry-After": "7"}), failure(529), "ok")))

spent = failure(429, body={"error": {"type": "rate_limit_error",
                "details": {"error_code": "enforced_spend_limit_reached"}}})
for name, send, options in [
    ("spend limit", server(spent, "ok"), {}),
    ("bad request", server(failure(400), "ok"), {}),
    ("server says no", server(failure(500, {"x-should-retry": "false"}), "ok"), {}),
    ("wait too long", server(failure(429, {"Retry-After": "3600"}), "ok"), {}),
    ("attempts used up", server(*[failure(429)] * 3), {"max_attempts": 3}),
]:
    try:
        run(send, **options)
    except urllib.error.HTTPError as error:
        print(f"{name}: gave up with HTTP {error.code}")
    else:
        raise AssertionError(name)

assert retry_after({"Retry-After": "Thu, 01 Jan 1970 00:00:30 GMT"}, 10) == 20
assert retry_after({"Retry-After": "soon"}, 0) is None
```

บันทึกเป็น `retry429.py` แล้วรัน `python3 retry429.py` การรันของเราเมื่อ 2026-12-05 พิมพ์ว่า:

```text
attempt 1: HTTP 429, waiting 8.0s
attempt 2: HTTP 529, waiting 2.0s
ok
spend limit: gave up with HTTP 429
bad request: gave up with HTTP 400
server says no: gave up with HTTP 500
wait too long: gave up with HTTP 429
attempt 1: HTTP 429, waiting 1.0s
attempt 2: HTTP 429, waiting 2.0s
attempts used up: gave up with HTTP 429
```

ในการทดสอบ ฟังก์ชันสุ่มคืนค่าขอบบนเสมอ ตัวเลขจึงออกซ้ำเดิม ใช้งานจริงการรอแต่ละครั้งจะต่างกัน

ถ้าจะเรียก API จริง ให้ `send` เป็นฟังก์ชันที่เรียก `urllib.request.urlopen` หนึ่งครั้งพร้อม `timeout` แล้วคืน body ที่ parse แล้ว Python โยน [`HTTPError`](https://docs.python.org/3/library/urllib.error.html) ที่มี `code` และ `headers` ซึ่งเป็นสิ่งที่ฟังก์ชันอ่าน ความล้มเหลวของเครือข่ายและ timeout โยน exception อื่นที่ตัวอย่างนี้ไม่ดัก คุณต้องตัดสินเองว่าทำซ้ำได้อย่างปลอดภัยหรือไม่

## แต่ละบรรทัดมีไว้ทำไม

- **`Retry-After` มีสองรูปแบบ** [RFC 9110](https://www.rfc-editor.org/rfc/rfc9110.html) ยอมให้เป็นจำนวนวินาทีหรือวันที่แบบ HTTP ตัวอ่านรองรับทั้งสองและเมินค่าขยะ
- **คำใบ้จากเซิร์ฟเวอร์มาก่อนสูตรของคุณ** ตัวอย่างรอตามเวลาที่บอกบวก jitter เล็กน้อย ไม่น้อยกว่านั้น
- **jitter ทำให้ไคลเอนต์กระจายตัว** ถ้า worker หลายตัวล้มพร้อมกันแล้วหลับสองวินาทีเป๊ะเท่ากัน ก็จะชนกันอีกพร้อมกัน
- **สองเพดาน ไม่ใช่หนึ่ง** จำนวนครั้งสูงสุดและงบเวลารวม ถ้าเซิร์ฟเวอร์ขอหนึ่งชั่วโมง คำขอเว็บไม่ควรค้างหนึ่งชั่วโมง
- **โยนข้อผิดพลาดสุดท้ายต่อ** ผู้เรียกจะเห็นสถานะจริงแทน "ล้มเหลว" แบบคลุมเครือ ตอนนั้น body ถูกอ่านไปแล้ว ถ้าอยากเก็บ log ให้บันทึกไว้ภายใน `error_codes`

## ตรวจ SDK ก่อนเพิ่มลูป

SDK จำนวนมากลองใหม่ให้อยู่แล้ว Anthropic ระบุว่า SDK ของตนลองใหม่สองครั้งเป็นค่าเริ่มต้น ครอบคลุมข้อผิดพลาดการเชื่อมต่อ timeout, 408, 409, 429 และ 500 ขึ้นไป และทำตาม `retry-after` กับ `x-should-retry`

ถ้าคุณห่อด้วยลูปห้ารอบของคุณเอง คำขอเชิงตรรกะหนึ่งครั้งอาจกลายเป็นสิบห้าครั้ง คู่มือของ OpenAI ก็บอกเรื่องเดียวกันแบบทั่วไป คือปิด retry ของ SDK หรือนับรวมในเพดานของคุณ

การลองใหม่ยังซ้อนกันข้ามชั้น คิวงานที่ retry worker ซึ่ง retry SDK จะคูณกันทั้งสาม เลือกชั้นเดียวให้เป็นเจ้าของ retry

## เลิกชนเพดาน

backoff คือการกู้คืน ไม่ใช่การวางแผนความจุ

- **คุมจังหวะคำขอ** หน้าของ Claude ระบุว่าเพดานต่อนาทีอาจบังคับในช่วงสั้นกว่านั้น การยิงรัวจึงล้มได้ ให้กระจายงาน
- **จำกัดงานพร้อมกัน** ใช้ worker จำนวนน้อยและคงที่ และให้เห็นช่วงพักร่วมกัน
- **อ่านเฮดเดอร์ความจุคงเหลือ** Claude ส่งเฮดเดอร์ `anthropic-ratelimit-*` OpenAI ส่ง `x-ratelimit-*` ชะลอก่อนถึงศูนย์
- **ส่ง token ให้น้อยลง** ตัดประวัติและเอกสารที่ไม่ใช้ ใน Claude API token ที่อ่านจากแคชไม่นับในเพดาน token ขาเข้าสำหรับเพดานค่าเริ่มต้น ดู [prompt caching](@guide:caching) และ [เช็กลิสต์แคช](@res:caching)
- **ย้ายงานก้อนใหญ่ออกจากเส้นทางสด** Batch API มีเพดานของตัวเอง
- **ขอเพดานสูงขึ้น** เมื่อทราฟฟิกมีจริงและสม่ำเสมอ

อย่าลืมว่าคำขอที่ล้มเหลวไม่ได้ฟรี OpenAI ระบุว่าคำขอที่ไม่สำเร็จนับในเพดานต่อนาที การกระหน่ำยิง endpoint จึงยิ่งแย่

## การลองใหม่กับผลข้างเคียง

การอ่านซ้ำไม่อันตราย การทำซ้ำอาจอันตราย RFC 9110 ระบุว่า PUT, DELETE และเมธอดแบบ safe เป็น idempotent โดย POST ไม่อยู่ในกลุ่ม ปกติ 429 หมายถึงคำขอถูกปฏิเสธ แต่ timeout ทำให้คุณไม่รู้ว่างานเกิดขึ้นแล้วหรือยัง

เรื่องนี้สำคัญในลูปเอเจนต์ ถ้า [เอเจนต์ที่ใช้เครื่องมือ](@guide:function-calling) ส่งอีเมลไปแล้วและคำขอถัดไปถึงโมเดลได้ 429 ให้ลองใหม่เฉพาะคำขอถึงโมเดล อย่าเริ่มลูปใหม่ทั้งหมดแล้วส่งอีเมลซ้ำ บันทึกสิ่งที่ทำแล้ว โดยใช้ idempotency key ถ้าบริการปลายทางรองรับ

## เมื่อคำแนะนำนี้ไม่เหมาะ

ถ้ามีคนรออยู่หน้าจอ การหลับยาวคือบริการที่แย่ ให้บอกว่าบริการกำลังยุ่งและเสนอให้ลองใหม่ ถ้าคุณรันงานแบบไม่มีคนเฝ้า เช่นในเวิร์กโฟลว์อัตโนมัติแรกของคุณ ให้ใส่รายการที่ล้มเหลวลงคิวและแจ้งเตือนคนเมื่อมันยังล้มต่อเนื่อง

## เจาะลึก

เอกสารของ Claude ระบุว่า API ใช้ **token bucket** คือความจุเติมกลับอย่างต่อเนื่องจนถึงค่าสูงสุด แทนการรีเซ็ตตามเวลาตายตัว โมเดลแบบเติมกลับให้รางวัลทราฟฟิกที่สม่ำเสมอและลงโทษการยิงเป็นชุด

Claude ยังอธิบาย **ramp limit** ซึ่งอาจคืน 429 ทั้งที่คุณยังต่ำกว่าเพดานต่อนาที เพราะการใช้งานโตเร็วมาก คำแนะนำคือคงไว้ที่ระดับที่สำเร็จ แล้วค่อยเพิ่มทีละขั้น

สำหรับ token ขาออก หน้าเดียวกันระบุว่า `max_tokens` ไม่นับในเพดานขาออกของ Claude นับเฉพาะ token ที่สร้างจริง อย่าสันนิษฐานว่าผู้ให้บริการรายอื่นคิดแบบเดียวกัน

สุดท้าย ให้ log ทุก 429 พร้อมเวลา โมเดล รหัสข้อผิดพลาด เวลารอที่เลือก และ request id ถ้ามี นับเป็นรายชั่วโมง เกิดนาน ๆ ครั้งถือว่าปกติ แต่ถ้ามาเรื่อย ๆ แปลว่าการออกแบบต้องคุมจังหวะ ไม่ใช่เพิ่ม retry การรันเอเจนต์ยาว ๆ ทำให้เกิดง่ายขึ้นเพราะประวัติโตขึ้น ดังที่อธิบายใน [ค่าใช้จ่าย AI เอเจนต์](@guide:agent-cost)

## คำถามที่พบบ่อย

### หลังเจอ 429 ควรรอนานเท่าไร

ใช้ `Retry-After` เมื่อมี ถ้าไม่มี ให้เริ่มราวหนึ่งวินาที เพิ่มเป็นสองเท่าทุกครั้ง เติม jitter แบบสุ่ม และกำหนดเพดานทั้งเวลารอครั้งเดียวและเวลารวม ตัวเลขในตัวอย่างเป็นแค่ตัวอย่าง ไม่ใช่กฎของผู้ให้บริการ

### ส่งคำขอน้อยแต่ทำไมยังได้ 429

คุณอาจชนเพดาน token หรือเพดานรายวัน เพดานการยิงรัวช่วงสั้น ramp limit หรือวงเงินและโควตา body และเฮดเดอร์ของข้อผิดพลาดมักบอกว่าอันไหน

### สร้าง API key ใหม่ช่วยไหม

ไม่ช่วยในกรณีที่เพดานคิดต่อองค์กรหรือโปรเจกต์ Claude ตั้งระดับองค์กร Gemini ต่อโปรเจกต์ และ OpenAI ต่อองค์กรและโปรเจกต์

### ควรลองใหม่ไปเรื่อย ๆ ไหม

ไม่ จำกัดจำนวนครั้งและเวลารวม แล้วเก็บงานและรายงานความล้มเหลว

### 429 เหมือน 503 หรือ 529 ไหม

ไม่ 429 เกี่ยวกับการใช้งานของคุณ ส่วน 503 และ 529 ของ Claude ชี้ว่าบริการใช้ไม่ได้ชั่วคราวหรือรับภาระเกิน ทั้งสองลองใหม่ด้วย backoff ได้
