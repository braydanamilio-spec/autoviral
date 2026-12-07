---
id: rate-limit-429
title: خطأ 429 في الواجهات: إعادة المحاولة بتراجع أسي في Python
description: انتظر حسب Retry-After، وإلا فتراجع مع تشويش عشوائي، وتوقف عند أخطاء الحصة. دالة إعادة محاولة مختبرة بالمكتبة القياسية لواجهات LLM.
order: 209
category: agents-tools
tags: حد معدل الطلبات|HTTP 429|إعادة المحاولة
tagkeys: rate-limit|http-429|retry
flow: اقرأ الحالة والمتن>هل تصح الإعادة؟>استخدم Retry-After>وإلا تراجع مع تشويش>توقف عند الميزانية
glance: الخيار الأول=التزم بـ Retry-After|البديل=تراجع أسي مع تشويش|لا تُعِد أبدًا=أخطاء الإنفاق أو الحصة
anchors: خطأ 429 rate limit|429 Too Many Requests API|exponential backoff Python|إعادة المحاولة مع backoff لواجهة LLM
sources: Claude: rate limits|https://platform.claude.com/docs/en/api/rate-limits;;Claude: errors and retries|https://platform.claude.com/docs/en/api/errors;;OpenAI: rate limits|https://developers.openai.com/api/docs/guides/rate-limits;;Gemini API: rate limits|https://aistudio.google.com/docs/rate-limits;;RFC 6585: status 429|https://www.rfc-editor.org/rfc/rfc6585#section-4;;RFC 9110: Retry-After|https://www.rfc-editor.org/rfc/rfc9110.html;;Python: urllib.error|https://docs.python.org/3/library/urllib.error.html
related: function-calling, caching, llm-tokens-per-second, agent-skills, tokens, agent-cost
level: متوسط
value: دالة إعادة محاولة مختبرة تحلل Retry-After وتضيف التشويش وميزانية وقت وتكشف حد الإنفاق، مع جدول يفرّق أنواع 429.
format: decision-tree
opening: question
date: 2027-01-28
publish_at: 2027-01-28T07:00
verified: 2026-12-05
code_test: run
approved: 2026-12-05 owner standing rule 2026-12-04: web articles publish when QA passes; translation reviewed by a separate AI agent (owner decision 2026-12-05 relayed by coordinating session: no native review)
---

وصلك `429 Too Many Requests` من واجهة برمجية؟ **انتظر، ثم أعد المحاولة عددًا محدودًا من المرات.** إذا حمل الرد ترويسة `Retry-After` فانتظر هذه المدة على الأقل. وإن لم يحملها، فضاعف مهلة أساسية بعد كل فشل، وأضف عشوائية، وضع سقفًا. لكن اقرأ متن الخطأ أولًا: بعض أخطاء 429 تعني حد إنفاق أو حصة، ولا تصلحها أي كمية من الإعادة.

## ما يقوله الرمز فعلًا

تعرّف [RFC 6585](https://www.rfc-editor.org/rfc/rfc6585#section-4) الرمز 429 بأن المستخدم أرسل طلبات كثيرة جدًا خلال مدة معينة. قد يتضمن الرد `Retry-After`. لا يحدد المعيار كيف يعدّ الخادم الطلبات أو يعرّفك، لذا لكل واجهة قواعدها.

مع واجهات النماذج اللغوية، «كثيرة جدًا» لا تتعلق غالبًا بعدد الطلبات. تقيس [Claude API](https://platform.claude.com/docs/en/api/rate-limits) الطلبات وتوكنات الإدخال وتوكنات الإخراج في الدقيقة. وتذكر [OpenAI](https://developers.openai.com/api/docs/guides/rate-limits) الطلبات والتوكنات في الدقيقة وفي اليوم، وغيرها. وتقيس [Gemini](https://aistudio.google.com/docs/rate-limits) عادة الطلبات وتوكنات الإدخال في الدقيقة والطلبات في اليوم، وتُطبّق لكل مشروع لا لكل مفتاح API. أي حد تبلغه أولًا يوقفك.

لذلك قد تُقيَّد عشرة طلبات طويلة جدًا بينما تمر مئة قصيرة. يشرح مقال [ما هي التوكنات](@guide:tokens) هذه الوحدة، ويساعدك [عداد التوكنات](/ar/apps/ai-token-counter/) على تقدير حجم البرومبت.

## قرر قبل أن تعيد

مرّ على هذه القائمة وتوقف عند أول تطابق.

1. **المتن يذكر حد إنفاق أو حصة أو فوترة؟** توقف وأبلغ شخصًا.
2. **الرد يقول `Retry-After`؟** انتظر هذه المدة على الأقل.
3. **الخطأ مؤقت (429 أو 500 أو 502 أو 503 أو 504 أو 529 الخاص بـ Claude)؟** تراجع مع تشويش.
4. **غير ذلك، مثل 400 أو 401 أو 403؟** أصلح الطلب أو المفتاح. الإعادة تكرر الخطأ.
5. **نفدت المحاولات أو الوقت؟** استسلم بنظافة واحتفظ بالمهمة لوقت لاحق.

| ما تراه | معناه | الإجراء |
| --- | --- | --- |
| 429 مع `Retry-After` | حد معدل طلبات مؤقت | انتظر ثم أعد |
| Claude `enforced_spend_limit_reached` | سقف الإنفاق الشهري للفئة | توقف؛ لا تُرسل `retry-after` |
| OpenAI `insufficient_quota` أو `billing_hard_limit_reached` | حصة أو فوترة | يجب أن يتصرف شخص |
| Claude `ramp_limit_exceeded` | ارتفع الاستخدام بحدة | انتظر ثم زد تدريجيًا |
| OpenAI `slow_down` | ارتفع معدل الطلبات بسرعة | قلّل الحركة وصعّدها ببطء |
| Claude 529 `overloaded_error` | الخدمة محمّلة فوق طاقتها | تراجع؛ ليست حصتك |

هذه الأسماء من الصفحات الرسمية كما قُرئت في 2026-12-05. لاحظ أن سقف الإنفاق وحد معدل الطلبات العادي في Claude يتشاركان نوع الخطأ `rate_limit_error`، ويفرّق بينهما `error.details.error_code` في Messages API.

## دالة إعادة محاولة يمكنك تشغيلها

المكتبة القياسية فقط. تطلق بدائل الاختبار كائنات `urllib.error.HTTPError` حقيقية، والوقت مزيف، فتعمل دون اتصال وفورًا.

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

احفظها باسم `retry429.py` وشغّل `python3 retry429.py`. طبع تشغيلنا في 2026-12-05 ما يلي:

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

في الاختبار تعيد الدالة العشوائية الحد الأعلى دائمًا، فتتكرر الأرقام. في الاستخدام الفعلي يختلف كل انتظار.

لاستدعاء واجهة حية، اجعل `send` دالة تنفّذ استدعاء `urllib.request.urlopen` واحدًا مع `timeout` وتعيد المتن بعد تحليله. تطلق Python [`HTTPError`](https://docs.python.org/3/library/urllib.error.html) مع `code` و`headers`، وهو ما تقرؤه الدالة. أعطال الشبكة وانتهاء المهلة تطلق استثناءات أخرى لا تلتقطها هذه العينة؛ قرر بنفسك هل تكرارها آمن.

## لماذا وُجد كل سطر

- **لـ `Retry-After` شكلان.** تسمح [RFC 9110](https://www.rfc-editor.org/rfc/rfc9110.html) بعدد ثوانٍ أو تاريخ HTTP. يعالج المحلل الشكلين ويتجاهل القيم العبثية.
- **تلميح الخادم يغلب معادلتك.** تنتظر العينة الوقت المذكور مع قليل من التشويش، ولا أقل أبدًا.
- **التشويش يفرّق العملاء.** إذا فشل عمال كثيرون معًا وناموا جميعًا ثانيتين بالضبط، تصادموا معًا من جديد.
- **حدّان لا حد واحد.** أقصى عدد محاولات وميزانية وقت إجمالية. إن طلب الخادم ساعة، فلا ينبغي أن يعلق طلب ويب ساعة.
- **يُعاد إطلاق الخطأ الأخير.** يرى المستدعي الحالة الحقيقية بدل «فشل» مبهمة. يكون المتن قد قُرئ عندئذ، فاحفظه داخل `error_codes` إن أردت تسجيله.

## افحص SDK قبل إضافة حلقة

كثير من حزم SDK تعيد المحاولة أصلًا. توثّق Anthropic أن حزمتها تعيد مرتين افتراضيًا. يشمل ذلك أخطاء الاتصال وانتهاء المهلة و408 و409 و429 و500 فأعلى، وتتبع `retry-after` و`x-should-retry`. إذا لففتها بحلقة من خمس محاولات خاصة بك، فقد يصير الطلب المنطقي الواحد خمسة عشر. ويقول دليل OpenAI الشيء نفسه عمومًا: عطّل إعادة SDK أو احسبها ضمن حدودك.

وتتراكم الإعادة عبر الطبقات أيضًا. طابور مهام يعيد عاملًا يعيد SDK يضرب الثلاثة ببعضها. اختر طبقة واحدة تملك الإعادة.

## كفّ عن الاصطدام بالحد

التراجع تعافٍ، لا تخطيط للسعة.

- **نظّم وتيرة الطلبات.** تقول صفحة Claude إن حد الدقيقة قد يُطبق على فترات أقصر، فقد تفشل دفعة مفاجئة. وزّع العمل.
- **حدّ التزامن.** استخدم عددًا صغيرًا ثابتًا من العمال مع رؤية مشتركة لفترة التهدئة.
- **اقرأ ترويسات السعة المتبقية.** يرسل Claude ترويسات `anthropic-ratelimit-*`، وترسل OpenAI `x-ratelimit-*`. أبطئ قبل بلوغ الصفر.
- **أرسل توكنات أقل.** قلّم السجل والمستندات غير المستخدمة. في Claude API لا تُحتسب التوكنات المقروءة من التخزين المؤقت ضمن حد توكنات الإدخال في حدوده الافتراضية؛ راجع [التخزين المؤقت للبرومبت](@guide:caching) و[قائمة تحقق التخزين المؤقت](@res:caching).
- **انقل العمل الضخم بعيدًا عن المسار الحي.** لواجهات الدفعات (Batch) حدودها الخاصة.
- **اطلب حدًا أعلى** حين تصبح الحركة حقيقية ومنتظمة.

وتذكّر أن الطلبات الفاشلة ليست سعة مجانية: تقول OpenAI إن الطلبات غير الناجحة تُحتسب ضمن حد الدقيقة، فالإلحاح على نقطة النهاية يزيد الأمر سوءًا.

## الإعادة والآثار الجانبية

تكرار القراءة غير مؤذٍ. أما تكرار فعل فقد لا يكون كذلك. تعدّ RFC 9110 الطريقتين PUT وDELETE والطرق الآمنة متماثلة الأثر (idempotent)، وليست POST بينها. يعني 429 عادة أن الطلب رُفض، لكن انتهاء المهلة يتركك غير متأكد هل حدث العمل.

وهذا مهم في حلقات الوكلاء. إذا كان [وكيل يستخدم الأدوات](@guide:function-calling) قد أرسل بريدًا ثم أعاد طلب النموذج التالي 429، فأعد طلب النموذج فقط. لا تُعد تشغيل الحلقة كلها فترسل البريد ثانية. سجّل ما أُنجز، واستخدم مفتاح تماثل الأثر (idempotency key) إن كانت الخدمة المقصودة تدعمه.

## متى لا تناسب هذه النصيحة

إذا كان شخص ينتظر أمام الشاشة، فالنوم الطويل خدمة سيئة. أظهر أن الخدمة مشغولة واعرض إعادة المحاولة. وإذا كنت تشغّل مهام دون مراقبة، مثلًا في أول [سير عمل أتمتة](@guide:automation) لك، فضع العنصر الفاشل في طابور ونبّه شخصًا حين يستمر الفشل.

## نظرة أعمق

يقول توثيق Claude إن واجهته تستخدم **دلو التوكنات (token bucket)**: تُعاد تعبئة السعة باستمرار حتى الحد الأقصى بدل تصفيرها في لحظات ثابتة. نموذج التعبئة يكافئ الحركة المنتظمة ويعاقب الدفعات المفاجئة.

ويصف Claude أيضًا **حدود التصاعد (ramp limits)** التي قد تعيد 429 وأنت ما زلت تحت حدود الدقيقة، لأن الاستخدام نما بحدة. والنصيحة أن تثبت عند مستوى ينجح ثم ترفعه خطوة خطوة.

أما توكنات الإخراج، فتقول الصفحة نفسها إن `max_tokens` لا يُحتسب ضمن حد إخراج Claude؛ تُحتسب التوكنات المولدة فعلًا فقط. لا تفترض أن المزودين الآخرين يحسبونها بالطريقة نفسها.

أخيرًا، سجّل كل 429 مع الوقت والنموذج ورمز الخطأ ومدة الانتظار المختارة ومعرّف الطلب إن وُجد. وعدّها في الساعة. الواحد النادر طبيعي، أما التدفق المستمر فيعني أن التصميم يحتاج تنظيم وتيرة لا إعادات أكثر. وتزيد عمليات الوكلاء الطويلة احتمال ذلك لأن السجل ينمو، كما يوضح [تكلفة وكيل الذكاء الاصطناعي](@guide:agent-cost).

## الأسئلة الشائعة

### كم أنتظر بعد 429؟

استخدم `Retry-After` إن وُجد. ودونه ابدأ بنحو ثانية، وضاعف كل مرة، وأضف تشويشًا عشوائيًا، وضع سقفًا للانتظار الواحد وللمجموع. أرقام العينة أمثلة لا قواعد للمزودين.

### لماذا يصلني 429 وأنا أرسل طلبات قليلة؟

ربما بلغت حد توكنات أو حدًا يوميًا، أو حد دفعة قصيرة، أو حد تصاعد، أو حد إنفاق أو حصة. يوضح متن الخطأ والترويسات عادة أيها.

### هل يفيد إنشاء مفتاح API آخر؟

لا حيث تنطبق الحدود على المؤسسة أو المشروع. يحددها Claude على مستوى المؤسسة، وGemini لكل مشروع، وOpenAI لكل مؤسسة ومشروع.

### هل أعيد المحاولة إلى الأبد؟

لا. ضع حدًا للمحاولات وللوقت الإجمالي، ثم احفظ العمل وأبلغ عن الفشل.

### هل 429 مثل 503 أو 529؟

لا. 429 يخص استخدامك. أما 503 و529 الخاص بـ Claude فيشيران إلى خدمة عاجزة مؤقتًا أو محمّلة فوق طاقتها. كلاهما يمكن إعادة محاولته مع التراجع.
