---
id: what-is-api
title: ما هي API؟ دليل مبسّط لمستخدمي أدوات الذكاء الاصطناعي
description: تتيح API لبرنامج أن يطلب شيئًا من برنامج آخر. تعرّف على الطلبات والمفاتيح ورموز الحالة والتكاليف، مع عرض Python يعمل دون اتصال.
order: 228
category: basics
tags: واجهات API|بروتوكول HTTP|أدوات الذكاء الاصطناعي
tagkeys: api|http|ai-tools
flow: برنامجك>طلب مع المفتاح>الخادم يتحقق منه>استجابة مع حالة>كودك يقرؤها
glance: API=عقد بين البرامج|الطلب=طريقة وعنوان وترويسات ومتن|المفتاح=عامله ككلمة مرور
anchors: ما هي API|شرح API للمبتدئين|مفتاح API للذكاء الاصطناعي|كيف تعمل API
sources: MDN: API (glossary)|https://developer.mozilla.org/en-US/docs/Glossary/API;;MDN: Overview of HTTP|https://developer.mozilla.org/en-US/docs/Web/HTTP/Guides/Overview;;MDN: HTTP status codes|https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Status;;Claude API overview|https://platform.claude.com/docs/en/api/overview;;Claude Help Center: why the API is billed separately|https://support.claude.com/en/articles/9876003-i-have-a-paid-claude-subscription-pro-max-team-or-enterprise-plans-why-do-i-have-to-pay-separately-to-use-the-claude-api-and-console
related: api-key-safety, tokens, n8n-pricing-api-community, function-calling, automation
level: مبتدئ
value: يشرح API من خلال القرارات التي يواجهها مستخدم أدوات الذكاء الاصطناعي (تطبيق المحادثة أم API، المفاتيح، الفوترة)، مع عرض طلب واستجابة دون اتصال يغطي تسع حالات فشل.
format: explainer-deep
opening: question
date: 2027-02-23
publish_at: 2027-02-23T07:00
verified: 2026-12-05
code_test: run
approved: 2026-12-05 owner standing rule 2026-12-04: web articles publish when QA passes; translation reviewed by a separate AI agent (owner decision 2026-12-05 relayed by coordinating session: no native review)
---

لماذا تطلب منك أداة أن تلصق «مفتاح API» ولديك أصلًا حساب محادثة يعمل؟ لأنهما بابان مختلفان. **API** (واجهة برمجة التطبيقات) هي باب البرمجيات: مجموعة قواعد تتيح لبرنامج أن يطلب شيئًا من برنامج آخر ويحصل على إجابة يمكن توقعها. أما نافذة المحادثة فهي باب البشر. والمفتاح يخبر الخدمة أي حساب يطرق باب البرمجيات.

عمليًا، استخدام API للذكاء الاصطناعي يعني أن برنامجك يرسل **طلبًا** عبر الويب، فتتحقق الخدمة من المفتاح وتنجز العمل، ثم ترسل **استجابة** فيها رمز حالة وبيانات. وبقية هذا الدليل تفكك تلك الجملة.

## الفكرة دون مصطلحات معقدة

يصف [مسرد MDN](https://developer.mozilla.org/en-US/docs/Glossary/API) واجهة API بأنها ميزات وقواعد داخل برنامج تتيح لبرمجيات أخرى التفاعل معه، بخلاف الشخص الذي يستخدم الشاشة. ويسميها أيضًا عقدًا بسيطًا.

وكلمة «عقد» مفيدة. يحدد المزوّد ما يمكنك طلبه، وبأي صيغة، وما الذي يعود إليك. لا تحتاج إلى معرفة كيف يُنجَز العمل في الداخل. وما دام الطرفان يلتزمان بالعقد، يمكن للمزوّد أن يغيّر أحشاء نظامه ويظل برنامجك يعمل.

والمصطلح أوسع من خدمات الويب. فالمتصفح يوفر واجهات API للكاميرا أو لموقعك. وحين تقول أدوات الذكاء الاصطناعي «API» فهي تقصد عادةً **واجهة API على الويب**: يُستخدم العقد بإرسال رسائل عبر HTTP، وهو البروتوكول نفسه الذي يستخدمه متصفحك لتحميل الصفحات.

## تطبيق المحادثة أم API؟

| السؤال | تطبيق المحادثة | API |
| --- | --- | --- |
| من يشغّله | أنت، بالكتابة | برنامجك، أو أداة تعمل نيابة عنك |
| ماذا ترسل | رسالة | بيانات منظمة، غالبًا JSON |
| ماذا يعود | نص على الشاشة | بيانات يقرؤها كودك |
| ما الذي يعرّف هويتك | تسجيل الدخول | مفتاح أو توكن وصول |
| يصلح لـ | التفكير وكتابة المسودات والأسئلة العابرة | تكرار المهمة نفسها وربط الأنظمة |

لا تفترض أن اشتراك المحادثة يشمل استخدام API. بالنسبة إلى Claude، تقول [مقالة المساعدة من Anthropic](https://support.claude.com/en/articles/9876003-i-have-a-paid-claude-subscription-pro-max-team-or-enterprise-plans-why-do-i-have-to-pay-separately-to-use-the-claude-api-and-console) إن الخطط المدفوعة وConsole منتجان منفصلان وإن API تُحاسَب على حدة؛ وتقول أيضًا إن بعض الخطط تتضمن رصيد API شهريًا. ويضع المزودون الآخرون شروطهم الخاصة، فاقرأ صفحة الأسعار قبل ربط أي شيء.

## ماذا يحتوي الطلب

يعدّد [عرض HTTP العام من MDN](https://developer.mozilla.org/en-US/docs/Web/HTTP/Guides/Overview) أجزاءه. وبلغة الحياة اليومية:

- **الطريقة (Method):** نوع الإجراء. `GET` تقرأ شيئًا عادةً؛ و`POST` ترسل بيانات لمعالجتها.
- **العنوان (URL):** أي خدمة وأي وظيفة. وغالبًا ما يسمى عنوان كل وظيفة endpoint.
- **الترويسات (Headers):** ملصقات على الظرف، مثل من أنت وبأي صيغة المحتوى.
- **المتن (Body):** المحتوى نفسه، مثل نصك والإعدادات، مكتوبًا بصيغة JSON.

مثال حقيقي على العقد: يعطي [العرض العام لـ Claude API](https://platform.claude.com/docs/en/api/overview) العنوان الأساسي `api.anthropic.com`، ويذكر `POST /v1/messages` لإرسال الرسائل، ويسمي الترويسات التي يحتاجها طلب HTTP المباشر، ومنها بيانات اعتماد و`anthropic-version` و`content-type`. وتضيف مكتبات العميل الرسمية (SDKs) معظمها عنك.

وJSON ببساطة نص بحقول مسمّاة، مثل `{"text": "hello"}`. وإن أردت أن تتبع إجابة النموذج نفسها شكلًا ثابتًا فذلك موضوع منفصل: انظر [الحصول على JSON موثوق من نموذج LLM](@guide:structured-output).

## ماذا يعود إليك

تحمل الاستجابة **رمز حالة** وترويسات ومتنًا في الغالب. اقرأ الرمز أولًا. وهذه المعاني تتبع [مرجع رموز الحالة من MDN](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Status):

| الرمز | المعنى | خطوتك الأولى |
| --- | --- | --- |
| 200 | نجح الطلب | اقرأ المتن |
| 400 | لن يعالج الخادم طلبًا مشوهًا | افحص المتن وحقوله |
| 401 | لم تتم المصادقة | تأكد من وجود المفتاح وصحته |
| 403 | هويتك معروفة لكن الأمر غير مسموح | افحص صلاحيات الحساب |
| 404 | المورد غير موجود | افحص العنوان |
| 429 | طلبات كثيرة جدًا خلال فترة | أبطئ؛ انظر [التعامل مع أخطاء 429](@guide:rate-limit-429) |
| 500 | واجه الخادم مشكلة غير متوقعة | انتظر ثم أعد المحاولة عددًا محدودًا من المرات |

الرمز 200 يعني أن التبادل نجح. ولا يعني أن إجابة الذكاء الاصطناعي صحيحة. تحقق من الادعاءات المهمة لأن النماذج قد [تختلق أشياء](@guide:hallucination).

## جرّبها دون اتصال (قابلة للتشغيل)

يحتاج هذا السكربت إلى Python 3.9 أو أحدث، دون شبكة ودون مفتاح حقيقي. يبني كائن طلب حقيقيًا لكنه لا يرسله أبدًا. وتؤدي دالة اسمها `fake_server` دور الطرف الآخر و«تلخّص» بإعادة الجملة الأولى. لا يوجد ذكاء اصطناعي هنا: الغاية أن ترى العقد.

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

احفظه باسم `try_api.py` وشغّل `python3 try_api.py`. وهذا ناتج تشغيلنا بتاريخ 2026-12-05:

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

غيّر شيئًا واحدًا في كل مرة وتوقع الرمز قبل التشغيل. ستوقف جمل assert السكربت إن كفّت إحدى الحالات عن التصرف كما وُصف. ولاحظ ترتيب الفحوص: العنوان ثم الطريقة ثم المفتاح ثم الحجم ثم المحتوى. تختار الخدمات الحقيقية ترتيبها ورموزها بنفسها، فاتبع توثيقها.

## المفاتيح والتكلفة والحدود

مفتاح API يعمل مثل كلمة مرور تستطيع إنفاق المال. أبقه بعيدًا عن لقطات الشاشة والمستندات المشتركة وكود الواجهة الأمامية وGit. ويغطي دليلنا عن [حفظ مفاتيح API بأمان](@guide:api-key-safety) أين تضعه وماذا تفعل بعد التسريب.

تُحاسَب واجهات الذكاء الاصطناعي عادةً حسب كمية النص المعالَج، وتُحسب بـ[التوكنات](@guide:tokens). وتساعدك [بطاقة التوكنات](@res:tokens) على التقدير. كما يحدّ المزودون من سرعة استدعائك، وبعضهم من مقدار ما تنفقه؛ ويذكر العرض العام لـ Claude المرتبط أعلاه نوعَي الحدود.

كل ما تضعه في الطلب يغادر حاسوبك. قبل إرسال بيانات العملاء أو البيانات الشخصية، اقرأ شروط البيانات لدى المزوّد ومرّ على [قائمة الاستخدام الآمن للذكاء الاصطناعي](@res:safety).

## أين تصادف واجهات API دون كتابة كود

تربط أدوات الأتمتة التطبيقات عبر واجهات API الخاصة بها وتخفي الطلب خلف نموذج. وحين تطلب أداة كهذه مفتاحًا، فستستدعي الخدمة على حسابك. ويوضح [دليل المبتدئين إلى أتمتة الذكاء الاصطناعي](@guide:automation) كيف تتسلسل الخطوات.

ويمكن لنماذج الذكاء الاصطناعي أيضًا أن تطلب من برنامجك تشغيل دالة قد تستدعي بدورها API. ذلك هو [استدعاء الدوال](@guide:function-calling). أما [MCP](@guide:mcp) فهو بروتوكول مشترك لربط تطبيقات الذكاء الاصطناعي بالأدوات والبيانات، حتى لا يُخترَع كل اتصال من الصفر.

وهناك الاتجاه المعاكس أيضًا. مع API يسأل برنامجك. ومع [webhook](@guide:webhook) تستدعيك الخدمة الأخرى حين يحدث شيء.

## متى لا تحتاج إلى API

إن كنت تنجز مهمة بضع مرات في الشهر وتقرأ كل إجابة بنفسك، فتطبيق المحادثة يكفي عادةً. فواجهة API تضيف مفتاحًا تحميه وفاتورة تراقبها وأخطاء تعالجها. وتبدأ بإثبات جدواها حين يتكرر وصول الشكل نفسه من المدخلات، أو حين يجب أن تذهب النتيجة مباشرة إلى نظام آخر.

## نظرة أعمق

توصف كثير من واجهات الويب بأنها REST أو RESTful، كما تصف Anthropic واجهتها. ومعنى ذلك بصورة غير رسمية أن للموارد عناوين وأنك تتعامل معها بطرق HTTP. وهو أسلوب تصميم، لا ضمانة بأن تتشابه واجهتان.

وثلاثة تفاصيل تصير مهمة متى عمل كودك دون مراقبة. **المهلات (Timeouts):** قرر كم ستنتظر. **إعادة المحاولة:** تكرار القراءة غير مؤذٍ عادةً، لكن تكرار `POST` قد ينفذ العمل، ويحاسبك عليه، مرتين. تحقق مما إذا كان المزوّد يوثق طريقة لتمييز الطلب المكرر. **الإصدارات:** تطلب منك بعض الواجهات تسمية إصدار، كما تفعل ترويسة `anthropic-version`، حتى لا يتغير السلوك من دون علمك.

وغالبًا ما تُقسَّم النتائج الكبيرة إلى صفحات. ويصف العرض العام لـ Claude نقاط نهاية للقوائم تعيد صفحة واحدة ومؤشرًا (cursor) للتالية. فإن بدا أن تقريرك ينقصه صفوف، فابحث في تقسيم الصفحات قبل أن تشك في البيانات.

## الأسئلة الشائعة

### هل API هي نفسها الموقع الإلكتروني؟

لا. الموقع يعيد صفحات يقرؤها الناس. وواجهة الويب تعيد بيانات للبرامج. وكثيرًا ما تقدم الشركة الواحدة الاثنين بقواعد منفصلة.

### هل يجب أن أعرف البرمجة لأستخدم API؟

ليس دائمًا. كثير من الأدوات لا تطلب منك سوى لصق مفتاح. لكن قراءة رموز الحالة ومعرفة البيانات التي ترسلها تظلان مفيدتين حين يتعطل شيء.

### هل مشاركة مفتاح API مع زميل آمنة؟

الأفضل ألا تفعل. امنح كل شخص أو أداة مفتاحًا خاصًا حيث يسمح المزوّد، لتتمكن من إلغاء واحد دون تعطيل الباقي.

### لماذا نجح طلبي أمس وفشل اليوم؟

اقرأ رمز الحالة ورسالة الخطأ أولًا. ومن الأماكن المعتادة للبحث: مفتاح منتهي الصلاحية أو ملغى، وحد معدل الطلبات أو الإنفاق، وعنوان أو اسم نموذج تغيّر، ومشكلة لدى المزوّد.
