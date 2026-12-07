---
id: webhook
title: ما هو الـ Webhook؟ تحقّق من توقيعه بأمان
description: الـ webhook هو خدمة تستدعي رابطك حين يحدث شيء. ابنِ مستقبِلًا آمنًا بـ Python: توقيع HMAC، والجسم الخام، وفحص إعادة الإرسال والتكرار.
order: 229
category: workflows
tags: ويب هوك|توقيع HMAC|الأمان
tagkeys: webhook|hmac|security
flow: يقع الحدث>يوقّع المرسل الجسم>تتحقق من البايتات الخام>افحص العمر ومعرّف الحدث>أضفه للطابور ثم رد بـ 2xx
glance: تحقق أولًا=قبل التحليل أو التنفيذ|قارن بـ=hmac.compare_digest|تعامل أيضًا مع=إعادة الإرسال والتكرار
anchors: ما هو webhook|التحقق من توقيع webhook|webhook HMAC Python|هجوم إعادة الإرسال على webhook
sources: GitHub: validating webhook deliveries|https://docs.github.com/en/webhooks/using-webhooks/validating-webhook-deliveries;;GitHub: best practices for webhooks|https://docs.github.com/en/webhooks/using-webhooks/best-practices-for-using-webhooks;;Stripe: receive events in your webhook endpoint|https://docs.stripe.com/webhooks;;Python: hmac module|https://docs.python.org/3/library/hmac.html;;Python: http.server module|https://docs.python.org/3/library/http.server.html
related: api-key-safety, automation, n8n-pricing-api-community, rate-limit-429, prompt-injection
level: متوسط
value: مستقبِل مختبَر بالمكتبة القياسية يتحقق من متجه الاختبار الذي نشرته GitHub ثم يجرب دون شبكة حالات العبث وإعادة الإرسال والتكرار والترويسة المشوهة وتدوير المفاتيح.
format: mini-project
opening: situation
date: 2027-03-03
publish_at: 2027-03-03T07:00
verified: 2026-12-05
code_test: run
approved: 2026-12-05 owner standing rule 2026-12-04: web articles publish when QA passes; translation reviewed by a separate AI agent (owner decision 2026-12-05 relayed by coordinating session: no native review)
---

يحتاج نظام الطلبات في متجرك إلى معرفة لحظة إتمام الدفع، فتعطي خدمة الدفع رابطًا على خادمك. ومنذ تلك اللحظة يستطيع كل من يعرف الرابط أن يرسل إليه أيضًا رسالة تقول "مدفوع". هذه هي مشكلة الـ webhook كلها في مشهد واحد.

**الـ webhook** طلب HTTP، يكون عادة `POST`، ترسله خدمة إلى رابطك حين يحدث شيء. ولقبوله بأمان: احسب HMAC لـ**جسم الطلب الخام** بالسر المشترك بينك وبين المرسل، وقارنه في زمن ثابت بترويسة التوقيع، وارفض التسليمات القديمة أو المكررة، وعندها فقط تصرّف. في هذا المشروع المصغر تبني هذه الفحوص وتهاجمها بنفسك.

## Webhook أم الاستطلاع الدوري؟

في استدعاء [API](@guide:what-is-api) المعتاد يسأل برنامجك وتجيب الخدمة. ولمعرفة الأحداث الجديدة بهذه الطريقة عليك أن تظل تسأل، ويسمى ذلك الاستطلاع الدوري (polling). والـ webhook يعكس الاتجاه.

| | الاستطلاع الدوري لـ API | استقبال webhook |
| --- | --- | --- |
| من يبدأ | أنت | المرسل |
| تحتاج إلى | مجدول | عنوان HTTPS عام |
| الخطر الرئيسي | طلبات ضائعة و[حدود معدل الطلبات](@guide:rate-limit-429) | تسليمات مزورة أو مكررة أو فائتة |
| كيف تلحق بما فات | الاستطلاع التالي | إعادة محاولة المرسل أو أداة إعادة تسليم إن وُجدت |

في الأدوات التي بلا كود، يكون الـ webhook غالبًا هو المُشغِّل الذي يبدأ سير العمل. إن كانت هذه حالتك، فابدأ بـ[أساسيات الأتمتة بالذكاء الاصطناعي](@guide:automation) و[مخطط أول أتمتة](@res:automation)، وتحقق من فحوص التوقيع التي تنفذها أداتك.

## كيف يعمل التوقيع

تتشارك أنت والمرسل سرًّا. يمرر المرسل الجسم عبر HMAC مع SHA-256 مستخدمًا ذلك السر مفتاحًا، ويضع النتيجة في ترويسة. وتعيد أنت الحساب. التطابق يبين أن المرسل يعرف السر وأن البايتات الموقعة لم تتغير. لكنه لا يخفي المحتوى؛ تلك مهمة HTTPS.

يختلف المزودون، فانسخ الوصفة الدقيقة من صفحة مزودك:

| المزود | الترويسة | ما الذي يوقَّع |
| --- | --- | --- |
| [GitHub](https://docs.github.com/en/webhooks/using-webhooks/validating-webhook-deliveries) | `X-Hub-Signature-256`، وقيمتها تبدأ بـ `sha256=` | الحمولة |
| [Stripe](https://docs.stripe.com/webhooks) | `Stripe-Signature`، بمدخلات `t=` و`v1=` | الطابع الزمني ثم نقطة ثم الجسم الخام |

حيث يقدم المزود مكتبة رسمية ففضّلها. توصي Stripe بمكتباتها على الفحص اليدوي. ومع ذلك تظل كتابة الفحص يدويًا مرة واحدة أسرع طريقة لفهم ما قد يختل.

## المشروع: ما الذي ستبنيه

يستخدم عرضنا التجريبي ترويسة خاصة به، `t=<seconds>,v1=<hex>`، على غرار فكرة Stripe. وهو **ليس** أداة تحقق جاهزة لأي مزود. الخطوات بالترتيب:

1. ارفض السر المفقود والجسم المفرط الحجم.
2. حلّل الترويسة بصرامة: طابع زمني واحد وتوقيع واحد على الأقل.
3. احسب HMAC على البايتات كما استُلمت تمامًا.
4. قارن بـ `hmac.compare_digest`.
5. تحقق أن الطابع الزمني ضمن خمس دقائق.
6. الآن فقط حلّل JSON واقرأ معرّف الحدث.
7. أضف الأحداث الجديدة إلى الطابور مرة واحدة، ورد بسرعة.

## الكود (قابل للتشغيل)

Python 3.9 أو أحدث، المكتبة القياسية فقط، دون شبكة. تُمرَّر الساعة رقمًا فيتصرف كل تشغيل بالطريقة نفسها. والفحص الأول يعيد إنتاج سر الاختبار والحمولة والتوقيع التي تنشرها GitHub.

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

احفظه باسم `hook.py` وشغّل `python3 hook.py`. مخرجات تشغيلنا بتاريخ 2026-12-05:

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

## اقرأ النتائج

**Body changed.** تغيير المبلغ يكسر التوقيع.

**Re-serialised JSON.** البيانات متطابقة، لكن المسافات مختلفة، فالبايتات مختلفة. هذا هو الخطأ الذي يجب الانتباه له في أطر الويب: فهي تحلل الجسم نيابة عنك، ثم توقّع أنت على نسختك المعاد كتابتها. تقول صفحة Stripe صراحة إنها تحتاج الجسم الخام. اقرأ البايتات أولًا، ثم تحقق، ثم حلّل.

**Non-ASCII signature.** بحسب [وثائق hmac](https://docs.python.org/3/library/hmac.html)، يقبل `compare_digest` النص فقط إن كان ASCII. وترميز الطرفين إلى بايتات يعني أن الترويسة الغريبة تُرفض بدل أن تثير خطأ. لا تستخدم `==` فقد يسرّب معلومات التوقيت.

**Old key plus new key.** قد تحمل الترويسة عدة توقيعات، ويكفي تطابق واحد. تصف Stripe ذلك أثناء تدوير السر.

**Same delivery again.** يعيد 200 لكنه لا يضيف شيئًا إلى الطابور. التكرار ليس هجومًا بحد ذاته؛ والرد بخطأ قد لا يفعل سوى استدعاء مزيد من المحاولات.

## إعادة الإرسال والتكرار

الرسالة الملتقطة ذات التوقيع الصحيح تبقى صحيحة ما لم تضع لها حدًا. وأداتان تساعدان. **الطابع الزمني الموقَّع** يتيح لك رفض الرسائل القديمة؛ ومكتبات Stripe تعتمد افتراضيًا سماحًا مدته خمس دقائق، وكل إعادة محاولة تحصل على طابع جديد. و**سجل المعرّفات المعالَجة** يمنع الحدث نفسه من التنفيذ مرتين.

يوقّع نظام GitHub الحمولة دون طابع زمني. وتشير [أفضل ممارساتها](https://docs.github.com/en/webhooks/using-webhooks/best-practices-for-using-webhooks) إلى ترويسة `X-GitHub-Delivery` التي تبقى كما هي عند إعادة التسليم. استنتاجنا: لأن التوقيع يغطي الحمولة لا تلك الترويسة، فعامل الترويسة بوصفها عونًا ضد التكرار، واجعل الإجراء نفسه آمنًا عند تكراره، مثلًا بالتحقق مما إذا كان الطلب معلَّمًا بأنه مدفوع بالفعل.

## ضعه على خادم حقيقي

`receive` لا يفهم إلا ترويسة العرض التجريبي أعلاه. مع GitHub أو Stripe أو أي مرسل حقيقي آخر، استبدل `verify` بوصفة ذلك المزود أو مكتبته الرسمية، وإلا رُفض كل تسليم حقيقي. مرر له نص الترويسة وبايتات الجسم دون مساس، مع الوقت الحالي من `int(time.time())`. ثم:

- قدّم الخدمة عبر HTTPS فقط، وأبقِ فحص الشهادات مفعّلًا لدى المرسل.
- حمّل السر من متغيرات البيئة أو مخزن أسرار، لا من الكود أبدًا. راجع [حفظ المفاتيح بأمان](@guide:api-key-safety).
- حدّد حجم الجسم أثناء القراءة، لا بعد تحميل كل شيء في الذاكرة.
- استبدل المجموعة والقائمة في الذاكرة بقاعدة بيانات وطابور حقيقي. واجعل "تسجيل المعرّف" و"الإضافة إلى الطابور" ينجحان أو يفشلان معًا، مع قيد تفرد على المعرّف.
- رد بسرعة. تتوقع GitHub ردًا من فئة 2xx خلال 10 ثوانٍ؛ وتطلبه Stripe قبل العمل البطيء.
- لا تبنِ مستقبِلًا عامًا على `http.server`؛ فـ[وثائقه](https://docs.python.org/3/library/http.server.html) تقول إنه غير موصى به للإنتاج.
- سجّل حالات الرفض مع السبب، لكن دون السر ولا الحمولة الكاملة.

بعض الأطر تحجب طلبات `POST` الخارجية بحماية تزوير الطلبات عبر المواقع. وتشير Stripe إلى أنك قد تحتاج إلى استثناء مسار الـ webhook. افعل ذلك لهذا المسار وحده، وفقط مع وجود فحص التوقيع.

## ما لا يثبته التوقيع الصحيح

لا يجعل المحتوى غير مؤذٍ. فملاحظة العميل داخل حدث حقيقي تظل نصًا كتبه غريب. إن مررتها إلى نموذج، فاقرأ عن [حقن الأوامر](@guide:prompt-injection) وأبقِ الإجراءات الخطرة خلف مراجعة بشرية. و[قائمة التحقق للاستخدام الآمن للذكاء الاصطناعي](@res:safety) مفيدة كمراجعة ثانية. وإذا كانت البيانات شخصية، فقرر مدة الاحتفاظ بها واذكر ذلك في إشعار الخصوصية.

إذا وجدت خطأ في هذا الدليل، فيُرجى أن [تخبرنا](@page:contact).

## نظرة أعمق

**الترتيب غير مضمون.** تقول Stripe إن الأحداث قد لا تصل بترتيب توليدها. لا تدع حدث "created" متأخرًا يكتب فوق حالة "paid" أحدث. وعند الشك اجلب الكائن الحالي من الـ API.

**التسليمات الفائتة تحدث.** سلوك إعادة المحاولة يختلف. توثق Stripe إعادة محاولات تلقائية بتراجع أسي لمدة تصل إلى ثلاثة أيام في الوضع الحي؛ وتطلب صفحة GitHub منك إعادة تسليم الـ webhooks الفائتة بعد الانقطاع. لا تفترض أن مزودك يعيد المحاولة أصلًا قبل قراءة صفحته. ومهمة مطابقة دورية تقارن سجلاتك بسجلات المزود شبكة أمان معقولة.

**لماذا HMAC لا تجزئة عادية؟** يستطيع أي أحد تجزئة جسم. أما HMAC المطابق فلا ينتجه إلا حامل السر. وهذا يعني أيضًا أنك أنت تستطيع إنتاجه، فهو يثبت المصدر بين طرفين، لا لطرف خارجي.

## الأسئلة الشائعة

### هل يكفي توكن سري في الرابط؟

هو أضعف. فالروابط تميل إلى الظهور في السجلات ولقطات الشاشة، والتوكن لا يقول شيئًا عن تغيير الجسم. استخدم التوقيعات حين يقدمها المرسل.

### ماذا لو كان مزودي لا يوقّع الـ webhooks؟

عامل الاستدعاء على أنه تلميح فقط. اجلب الكائن الحقيقي من API المزود ببيانات اعتمادك قبل التصرف، وقيّد الوصول بأي طرق أخرى يوثقها المزود.

### لماذا يفشل التحقق مع أن السر صحيح؟

تأكد أنك توقّع البايتات الخام، وتستخدم سر هذه النقطة والوضع تحديدًا، وتضمّن الطابع الزمني أو البادئة كما يصف المزود، وتقارن hex بـ hex.

### هل أستطيع الاختبار دون رابط عام؟

نعم. السكربت أعلاه لا يحتاج إلى أي رابط. وللأحداث الحقيقية يقدم بعض المزودين أدوات تمرير، مثل Stripe CLI، ويمكن لخدمات الأنفاق كشف منفذ محلي لاختبار مؤقت.
