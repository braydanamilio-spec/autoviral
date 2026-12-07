---
id: structured-output
title: كيف تحصل على JSON موثوق من نموذج LLM
description: استخدم structured output المقيّد بمخطط ثم تحقق في الشيفرة. مدقق Python قابل للتشغيل مع إعادة المحاولة، وحالات الفشل التي يجب معالجتها.
order: 204
category: prompting
tags: structured output|JSON|كتابة البرومبت
tagkeys: structured-output|json|prompting
flow: عرّف المخطط>استخدم structured output>افحص stop reason>تحقق في الشيفرة>أعد المحاولة مع الخطأ
glance: الخيار الأفضل=مخطط تفرضه الواجهة البرمجية|يبقى لازمًا=فحوص في شيفرتك|راقب=الرفض والردود المقطوعة
anchors: LLM structured output|الحصول على JSON من LLM|JSON schema LLM|جعل الذكاء الاصطناعي يعيد JSON
sources: Claude: structured outputs|https://platform.claude.com/docs/en/build-with-claude/structured-outputs;;OpenAI: structured outputs|https://developers.openai.com/api/docs/guides/structured-outputs;;Gemini API: structured output|https://aistudio.google.com/docs/structured-output;;Python: json module|https://docs.python.org/3/library/json.html
related: prompts, system-prompts, system-vs-user-prompt, ai-regex, agents, prompt-injection
level: متوسط
value: مدقق من المكتبة القياسية وحلقة إعادة محاولة مختبرة ترفض المدخلات التي يقبلها Python افتراضيًا، مع جدول من العَرَض إلى العلاج.
format: troubleshooting
opening: answer-first
date: 2027-01-07
publish_at: 2027-01-07T07:00
verified: 2026-12-05
code_test: run
approved: 2026-12-05 owner standing rule 2026-12-04: web articles publish when QA passes; translation reviewed by a separate AI agent (owner decision 2026-12-05 relayed by coordinating session: no native review)
---

للحصول على JSON موثوق من نموذج LLM افعل ثلاثة أشياء. أولًا، استخدم ميزة **structured output** لدى مزوّدك مع JSON Schema، لا مجرد جملة «رد بصيغة JSON». ثانيًا، افحص سبب توقف الرد. ثالثًا، **تحقق من النتيجة في شيفرتك أنت** وأعد المحاولة عددًا محدودًا من المرات مع إرسال الخطأ بعينه. المخطط يضبط شكل الإجابة، لكنه لا يثبت أن القيم صحيحة.

## لماذا يفشل طلب «أعد JSON من فضلك»

البرومبت طلب لا قيد. قد يبدو الرد سليمًا في نافذة المحادثة ويُسقط مع ذلك محلل الصيغة لديك. أعراض شائعة وعلاجها:

| العَرَض | السبب المحتمل | العلاج |
| --- | --- | --- |
| نص قبل الـ JSON | النموذج يتحدث بأسلوب المحادثة | structured output؛ وإلا فارفض وأعد المحاولة |
| JSON ملفوف في سياج شيفرة (code fence) | عادة تنسيق المحادثة | انزع سياج شيفرة خارجيًا واحدًا، لا أكثر |
| ينتهي في المنتصف | حد توكنات المخرجات | افحص stop reason وارفع الحد |
| رقم يصل كسلسلة نصية | النوع لم يُحدد قط | ضع الأنواع في المخطط وافحصها |
| فئة مختلقة | حقل مفتوح | استخدم `enum` |
| شكل صحيح وقيمة خاطئة | النموذج خمّن | فحوص منطق العمل ومراجعة بشرية |

الصفوف الأولى مشكلات صيغة. أما الأخير فمشكلة [هلوسة](@guide:hallucination)، ولا محلل صيغة يحلها.

## ثلاثة مستويات من التحكم

**المستوى 1: البرومبت وحده.** صف الحقول وأعطِ مثالًا واحدًا واطلب إعادة الكائن فقط. يعمل في أي مكان، حتى في تطبيق محادثة، لكنه لا يضمن شيئًا. تساعد [كتابة برومبت أوضح](@guide:prompts)، و[Prompt Builder](/ar/apps/prompt-builder/) مكان لصياغة التعليمات.

**المستوى 2: JSON mode.** تقدم بعض الواجهات وضعًا ينتج JSON صالحًا دون فرض مخططك. [دليل OpenAI](https://developers.openai.com/api/docs/guides/structured-outputs) يرسم هذا الخط: كلا JSON mode وStructured Outputs يعطيان JSON صالحًا، لكن الأخير وحده يتبع مخططك، ويوصي بـ Structured Outputs كلما أمكن.

**المستوى 3: مخرجات مقيدة بمخطط.** ترسل JSON Schema مع الطلب. هذا هو الخيار الافتراضي الذي تلجأ إليه.

## ما يسميه كل مزود

قرأنا الأسماء أدناه من الصفحات الرسمية في 2026-12-05. وهي تتغير، فافتح الصفحة قبل النسخ.

| المزود | أين يوضع المخطط | يجدر أن تعرف |
| --- | --- | --- |
| [Claude API](https://platform.claude.com/docs/en/build-with-claude/structured-outputs) | `output_config.format`، النوع `json_schema` | الكائنات تحتاج `additionalProperties: false`؛ وحدود الأرقام وأطوال النصوص غير مدعومة في المخطط الخام |
| [OpenAI](https://developers.openai.com/api/docs/guides/structured-outputs) | `text.format`، النوع `json_schema`، و`strict: true` | يجب معالجة الرفض والردود غير المكتملة منفصلة |
| [Gemini API](https://aistudio.google.com/docs/structured-output) | `response_format` مع `mime_type: application/json` و`schema` | مجموعة فرعية فقط من JSON Schema؛ وبعض الكلمات المفتاحية لا تُفرض |

كل منها يدعم **مجموعة فرعية** من JSON Schema، والمجموعات تختلف. في Claude API يمكن لمساعدات SDK حذف القيود غير المدعومة مما يُرسل مع الاستمرار في التحقق من الأصلية؛ أما مع مخطط خام فتعيد الميزة غير المدعومة خطأ 400.

إن كان على النموذج أن يستدعي دالتك بدل أن يجيبك، فاستخدم استدعاء الدوال (tool calling). وهذه هي الحالة المعتادة في إعدادات [وكلاء الذكاء الاصطناعي](@guide:agents) و[MCP](@guide:mcp).

## صمّم مخططًا يستطيع النموذج ملأه

- سمِّ الحقول بمعناها: `delivery_date` لا `d1`.
- استخدم `enum` للخيارات المغلقة. وأضف قيمة `other` أو `unknown` حتى لا يُجبر النموذج على الكذب.
- اسمح بـ `null` للمعلومة التي قد تغيب عن المدخل.
- أبقِ التداخل ضحلًا. تحذر صفحة Gemini من أن المخططات الكبيرة جدًا أو العميقة التداخل قد تُرفض.
- أضف نص `description` حيث يكون الحقل ملتبسًا.

ضع قواعد المهمة في [برومبت النظام (system prompt)](@guide:system-prompts) والشكل في المخطط. ولا تحتفظ بوصفين مختلفين للحقول نفسها.

## تحقق وأعد المحاولة (قابل للتشغيل)

يحتاج هذا السكربت إلى Python 3.9 أو أحدث فقط. لا شبكة ولا مفتاح. نموذج وهمي يعيد ثلاثة ردود ثابتة: واحدًا فيه ثرثرة، وواحدًا بنوع خاطئ، وواحدًا داخل سياج لكنه صحيح.

```python
import json

SCHEMA = {"name": str, "priority": ("low", "medium", "high"), "quantity": int, "price": float}

def no_duplicates(pairs):
    keys = [k for k, _ in pairs]
    if len(keys) != len(set(keys)):
        raise ValueError("duplicate key")
    return dict(pairs)

def no_constants(name):
    raise ValueError("not valid JSON: " + name)

def parse(text):
    text = text.strip()
    fence = "`" * 3
    if text.startswith(fence) and text.endswith(fence):
        text = text[3:-3].removeprefix("json").strip()
    try:
        data = json.loads(text, object_pairs_hook=no_duplicates, parse_constant=no_constants)
    except RecursionError:
        raise ValueError("nested too deeply")
    if not isinstance(data, dict):
        raise ValueError("top level must be an object")
    if set(data) != set(SCHEMA):
        raise ValueError("missing or extra keys: " + ", ".join(sorted(set(data) ^ set(SCHEMA))))
    if not isinstance(data["name"], str) or not data["name"].strip():
        raise ValueError("name must be a non-empty string")
    if data["priority"] not in SCHEMA["priority"]:
        raise ValueError("priority must be low, medium or high")
    if type(data["quantity"]) is not int or data["quantity"] < 1:
        raise ValueError("quantity must be an integer >= 1")
    price = data["price"]
    if type(price) not in (int, float) or not 0 <= price <= 1e9:
        raise ValueError("price must be a number from 0 to 1e9")
    return data

def get_json(ask, prompt, max_tries=3):
    message = prompt
    for attempt in range(1, max_tries + 1):
        reply, stop = ask(message)
        if stop == "refusal":
            raise RuntimeError("model refused")
        try:
            if stop == "max_tokens":
                raise ValueError("reply was cut off")
            return parse(reply), attempt
        except ValueError as error:
            print(f"attempt {attempt} rejected: {error}")
            message = f"{prompt}\nYour last reply was rejected: {error}. Return only the JSON object."
    raise RuntimeError("no valid JSON after retries")

# A fake model with fixed replies, so the run is repeatable and offline.
good = '{"name": "keyboard", "priority": "high", "quantity": 2, "price": 19.5}'
fence = "`" * 3
replies = iter([
    ("Sure! Here is your JSON: " + good, "end_turn"),
    (good.replace("2,", '"2",'), "end_turn"),
    (fence + "json\n" + good + "\n" + fence, "end_turn"),
])
data, attempts = get_json(lambda message: next(replies), "Extract the order as JSON.")
print("accepted on attempt", attempts, data)

assert attempts == 3 and data["quantity"] == 2
bad = [
    good[:-10],
    good.replace("19.5", "NaN"),
    good.replace("19.5", "1e999"),
    good.replace("19.5", "1" + "0" * 400),
    "[" * 100000,
    good.replace('"quantity": 2', '"quantity": true'),
    good.replace('"name"', '"price": 1, "name"'),
    good.replace("high", "urgent"),
    "[" + good + "]",
]
for text in bad:
    try:
        parse(text)
    except ValueError:
        continue
    raise AssertionError("should have been rejected: " + text)
print("all", len(bad), "bad inputs rejected")
```

احفظه باسم `check_json.py` وشغّل `python3 check_json.py`. مخرجات تشغيلنا في 2026-12-05:

```text
attempt 1 rejected: Expecting value: line 1 column 1 (char 0)
attempt 2 rejected: quantity must be an integer >= 1
accepted on attempt 3 {'name': 'keyboard', 'priority': 'high', 'quantity': 2, 'price': 19.5}
all 9 bad inputs rejected
```

هذا يختبر المدقق والحلقة، لا أي نموذج. للاستخدام الفعلي استبدل دالة lambda بدالة تستدعي مزوّدك وتعيد `(text, stop_reason)`. سلسلتا السبب `refusal` و`max_tokens` هما اللتان يستخدمهما Claude؛ فطابق قيم المزودين الآخرين عليهما.

عند رد مقطوع، ستفشل إعادة المحاولة بالحد نفسه غالبًا. ارفع حد المخرجات داخل دالة `ask`. راجع [ما هي التوكنات](@guide:tokens) لتعرف كيف تُحسب الحدود.

## مزالق تنجو من المخطط

**الرفض والقطع.** تقول [صفحة Anthropic](https://platform.claude.com/docs/en/build-with-claude/structured-outputs) إن الرفض يعيد الحالة 200 مع `stop_reason: «refusal»`، وقد لا يطابق النص المخطط. والتوقف بسبب `max_tokens` قد يتركه ناقصًا. وتصف OpenAI حقل `refusal` وحالة `incomplete`.

**حالة الأحرف في enum.** تقول صفحة Claude نفسها إن حالة أحرف سلاسل `enum` و`const` غير مضمونة. قارن هناك دون حساسية للحالة ثم طابقها على قيمتك المعيارية. والمثال أعلاه صارم عمدًا.

**Python متساهل.** وفق [توثيق وحدة json](https://docs.python.org/3/library/json.html) يقبل `json.loads` القيمتين `NaN` و`Infinity`، ويحتفظ بآخر قيمة فقط للمفتاح المكرر. والخطافان في السكربت يرفضان الاثنين. قيمة ضخمة مثل `1e999` تُحلل مع ذلك إلى ما لا نهاية، وعدد صحيح من 400 رقم يُقبل لكنه أكبر من أن يُحول إلى float، ومن هنا الحد الأعلى على `price` (حدد حدك).

**`True` عدد صحيح في Python.** التعبير `isinstance(True, int)` صحيح، لذا يستخدم السكربت `type(...) is int`.

**المدخلات غير الموثوقة.** قد يحمل JSON صالح مستخرج من بريد قيم مهاجم. اقرأ [الدفاع ضد حقن الأوامر](@guide:prompt-injection) قبل التصرف بناءً عليه آليًا.

## متى لا ينطبق هذا

إن كان إنسان سيقرأ الإجابة فالنص العادي أفضل غالبًا. وإن كانت المخرجات نثرًا طويلًا، فحشرها كلها في سلسلة JSON واحدة يزيد خطر أخطاء تهريب المحارف (escaping) بقيمة قليلة. وإن كانت قاعدة أو تعبير نمطي تستخرج الحقل بدقة، فقد لا تحتاج إلى نموذج أصلًا.

## نظرة أعمق

يقيّد فك الترميز المقيَّد (constrained decoding) التوكنات التي يجوز للنموذج إنتاجها حتى تلائم المخرجات قواعد نحوية مبنية من مخططك. وتوثق Anthropic عواقب تستحق التخطيط: أول استخدام لمخطط يضيف زمن تأخير للترجمة، وتُخزن القواعد المترجمة مؤقتًا 24 ساعة من آخر استخدام، وقد تُرفض المخططات المعقدة بخطأ 400. والحقول الاختيارية وأنواع الاتحاد تزيد التعقيد.

وقد يهم الترتيب أيضًا. في Claude API تصدر الخصائص المطلوبة أولًا ثم الاختيارية. لا تعتمد في محللك على ترتيب المفاتيح.

وقد يُخزن JSON schema نفسه مؤقتًا بمعزل عن رسائلك، فلا تضع بيانات شخصية أو سرية في أسماء الخصائص أو قيم enum.

وأخيرًا، قِس على بياناتك. احتفظ بملف من مدخلات حقيقية مع المخرجات المتوقعة، وشغّله بعد كل تغيير في البرومبت أو المخطط أو النموذج، وعدّ رقمين منفصلين: الردود التي تفشل في التحقق، والردود التي تنجح لكنها خاطئة.

## الأسئلة الشائعة

### هل يضمن structured output صحة الإجابات؟

لا. إنه يقيّد الشكل. وتوثيق Gemini ينصح أيضًا بالتحقق من القيم دائمًا في تطبيقك.

### هل أحصل على JSON من تطبيق محادثة دون واجهة برمجية؟

يمكنك طلبه بقائمة حقول ومثال. اعتبر النتيجة غير موثقة ومررها على محلل صيغة قبل استخدامها.

### هل تصلح شيفرتي الـ JSON المكسور تلقائيًا؟

بحذر. نزع سياج خارجي واحد قليل المخاطر. أما تخمين الأقواس الناقصة فقد يحوّل إجابة مقطوعة إلى بيانات خاطئة تبدو مكتملة. أعد المحاولة بدلًا من ذلك.

### كم محاولة إعادة أسمح بها؟

اختر عددًا ثابتًا صغيرًا؛ المثال يستخدم ثلاثًا. وإن استمر الفشل فسجّل المدخل وأرسله إلى إنسان، لأن المخطط أو البرومبت يحتاج إلى عمل غالبًا.
