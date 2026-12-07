---
id: function-calling
title: استدعاء الدوال (Function Calling) مشروحًا بلغة Python
description: النموذج لا يشغّل دالتك، بل يطلب ذلك، وكودك يشغّلها ويعيد النتيجة. حلقة أدوات قابلة للتشغيل بالمكتبة القياسية مع فحوص أمان.
order: 208
category: agents-tools
tags: استدعاء الدوال|استخدام الأدوات|وكيل الذكاء الاصطناعي
tagkeys: function-calling|tool-use|ai-agent
flow: صف الأدوات>النموذج يطلب استدعاءً>افحص الطلب>شغّل كودك>أعد النتيجة
glance: من يشغّل الكود=تطبيقك|الرابط بين الاستدعاء والنتيجة=معرّف الاستدعاء|لا بد من=فحوص وحد أقصى للأدوار
anchors: شرح function calling|استخدام الأدوات في LLM|كيف يعمل استدعاء الدوال|الذكاء الاصطناعي يستدعي دالة
sources: Claude: tool use overview|https://platform.claude.com/docs/en/agents-and-tools/tool-use/overview;;Claude: define tools|https://platform.claude.com/docs/en/agents-and-tools/tool-use/define-tools;;Claude: handle tool calls|https://platform.claude.com/docs/en/agents-and-tools/tool-use/handle-tool-calls;;OpenAI: function calling|https://developers.openai.com/api/docs/guides/function-calling;;Gemini API: function calling|https://aistudio.google.com/docs/function-calling
related: agents, structured-output, mcp-config-errors, mcp, prompt-injection
level: متوسط
value: حلقة أدوات مختبرة تعمل دون اتصال وتعالج الاستدعاءات المتوازية والأدوات المجهولة والبحث الفاشل ورفض أفعال الكتابة، مع خريطة لأسماء الحقول في ثلاث واجهات.
format: explainer-deep
opening: definition-contrast
date: 2027-01-27
publish_at: 2027-01-27T07:00
verified: 2026-12-05
code_test: run
approved: 2026-12-05 owner standing rule 2026-12-04: web articles publish when QA passes; translation reviewed by a separate AI agent (owner decision 2026-12-05 relayed by coordinating session: no native review)
---

استدعاء الدوال (function calling)، ويسمى أيضًا استخدام الأدوات، يتيح للنموذج اللغوي أن **يطلب** من برنامجك تشغيل دالة. ولا يتيح له تشغيلها بنفسه. أنت تصف الدوال، فيرد النموذج باسم ووسائط، ويقرر كودك هل ينفّذ، ثم تعيد النتيجة ليكمل النموذج إجابته.

هذا الفرق مهم. النموذج يقترح، وتطبيقك هو من يفعل، وهو المسؤول عما يحدث.

## الدورة الكاملة بكلام بسيط

تخيّل أن عميلًا يسأل روبوت الدعم أين الطلب A100. النموذج لم يرَ قاعدة بياناتك قط. يجري التبادل هكذا:

1. يرسل تطبيقك السؤال مع وصف أداة `get_order`.
2. يرد النموذج بما معناه: «استدعِ `get_order` مع `order_id` يساوي A100».
3. يبحث كودك عن الطلب.
4. يرسل تطبيقك طلبًا جديدًا يضم الرسائل السابقة والنتيجة.
5. يكتب النموذج الإجابة، أو يطلب أداة أخرى.

يمكن أن تتكرر الخطوات من 2 إلى 4. والحلقة التي تستمر حتى يتوقف النموذج عن الطلب هي قلب معظم [وكلاء الذكاء الاصطناعي](@guide:agents).

وهذا يختلف عن [مخرجات JSON المهيكلة](@guide:structured-output). المخرجات المهيكلة تشكّل **الإجابة** التي تتلقاها. أما استدعاء الدوال فهو **طلب فعل** في منتصف المحادثة.

## ما يحتويه تعريف الأداة

للتعريف ثلاثة أجزاء: اسم، ووصف، ومخطط (schema) للمعاملات. في Claude API هي `name` و`description` و`input_schema`. ويصف [التوثيق](https://platform.claude.com/docs/en/agents-and-tools/tool-use/define-tools) الأوصاف المفصلة بأنها العامل الأهم بفارق كبير في أداء الأداة.

الوصف الضعيف يقول «يجلب طلبًا». والوصف المفيد يذكر ما تعيده الأداة، ومتى تُستخدم ومتى لا، وكيف يبدو كل وسيط. مثلًا:

```text
get_order: ابحث عن طلب واحد بمعرّفه (حرف تتبعه أرقام).
يعيد الحالة ومدينة الوجهة. استخدمه حين يسأل المستخدم عن طلب محدد.
لا يستطيع البحث باسم العميل ولا يغيّر شيئًا.
```

ضع قواعد سلوك المساعد كله في [برومبت النظام (system prompt)](@guide:system-prompts)، والقواعد الخاصة بدالة واحدة في وصف تلك الدالة.

## الفكرة نفسها بثلاث مجموعات أسماء

قُرئت هذه الأسماء من الصفحات الرسمية في 2026-12-05. راجع الصفحة قبل نسخها.

| | [Claude API](https://platform.claude.com/docs/en/agents-and-tools/tool-use/handle-tool-calls) | [OpenAI Responses](https://developers.openai.com/api/docs/guides/function-calling) | [Gemini API](https://aistudio.google.com/docs/function-calling) |
| --- | --- | --- | --- |
| النموذج يطلب | كتلة `tool_use` | عنصر `function_call` | خطوة `function_call` |
| الوسائط | كائن `input` | `arguments`، نص JSON عليك تحليله | `arguments` |
| معرّف الاستدعاء | `id` | `call_id` | `id` |
| ردك | `tool_result` مع `tool_use_id` | `function_call_output` مع `call_id` | `function_result` مع `call_id` |

في Claude API، الرد الذي يريد أداة من جهة العميل يحمل `stop_reason: "tool_use"`. توضع النتائج في رسالة `user` تأتي مباشرة بعد رسالة المساعد، بنتيجة لكل استدعاء، وتوضع كتل النتائج قبل أي نص.

ويقدّم Claude أيضًا **أدوات الخادم**، مثل البحث في الويب، وتعمل في جهة Anthropic. هذا المقال عن الأدوات التي تعمل في كودك.

## حلقة أدوات يمكنك تشغيلها

يستخدم السكربت مكتبة Python القياسية فقط، دون مفتاح ودون شبكة. يلعب بديل مكتوب مسبقًا دور النموذج ويستخدم كتلًا بأسلوب Claude. يطلب عمليتي بحث معًا، ثم إلغاءً، ثم أداة غير موجودة.

```python
import json

ORDERS = {"A100": {"status": "shipped", "city": "Da Nang"}}
sent = []

def get_order(order_id):
    if order_id not in ORDERS:
        raise LookupError("no order with id " + order_id)
    return ORDERS[order_id]

def cancel_order(order_id):
    sent.append(order_id)
    return {"cancelled": order_id}

# name: (function, required string arguments, changes data?)
TOOLS = {
    "get_order": (get_order, ("order_id",), False),
    "cancel_order": (cancel_order, ("order_id",), True),
}

def run_tool(call, approve):
    def result(content, error=False):
        return {"type": "tool_result", "tool_use_id": call["id"],
                "content": content, "is_error": error}
    if call["name"] not in TOOLS:
        return result("unknown tool: " + call["name"], True)
    function, required, writes = TOOLS[call["name"]]
    args = call["input"]
    if (not isinstance(args, dict) or set(args) != set(required)
            or not all(isinstance(args[k], str) for k in required)):
        return result("expected string arguments: " + ", ".join(required), True)
    if writes and not approve(call["name"], args):
        return result("the user did not approve this action", True)
    try:
        return result(json.dumps(function(**args)))
    except LookupError as error:
        return result(str(error), True)

def agent(model, question, approve, max_turns=5):
    messages = [{"role": "user", "content": question}]
    for _ in range(max_turns):
        reply = model(messages)
        messages.append({"role": "assistant", "content": reply["content"]})
        if reply["stop_reason"] != "tool_use":
            return reply["content"][0]["text"], messages
        results = [run_tool(block, approve)
                   for block in reply["content"] if block["type"] == "tool_use"]
        messages.append({"role": "user", "content": results})
    raise RuntimeError("too many tool turns")

def use(call_id, name, **args):
    return {"type": "tool_use", "id": call_id, "name": name, "input": args}

# A scripted stand-in for the model, so the run is offline and repeatable.
script = iter([
    {"stop_reason": "tool_use", "content": [use("t1", "get_order", order_id="A100"),
                                            use("t2", "get_order", order_id="Z999")]},
    {"stop_reason": "tool_use", "content": [use("t3", "cancel_order", order_id="A100")]},
    {"stop_reason": "tool_use", "content": [use("t4", "delete_everything")]},
    {"stop_reason": "end_turn", "content": [
        {"type": "text", "text": "A100 has shipped. I did not cancel it."}]},
])

answer, history = agent(lambda messages: next(script), "Where is A100? And Z999?",
                        approve=lambda name, args: False)
for message in history:
    if message["role"] == "user" and isinstance(message["content"], list):
        for item in message["content"]:
            print(item["tool_use_id"], "error" if item["is_error"] else "ok", item["content"])
print(answer)
assert sent == []
```

احفظه باسم `tool_loop.py` وشغّل `python3 tool_loop.py`. طبع تشغيلنا في 2026-12-05 ما يلي:

```text
t1 ok {"status": "shipped", "city": "Da Nang"}
t2 error no order with id Z999
t3 error the user did not approve this action
t4 error unknown tool: delete_everything
A100 has shipped. I did not cancel it.
```

اقرأ المخرجات سطرًا سطرًا:

- نجح `t1`، فتعود البيانات كنتيجة عادية.
- فشل `t2`. لا تنهار الحلقة، بل تعيد السبب مع `is_error`، ليصحّح النموذج نفسه أو يخبر المستخدم.
- كان `t3` سيغيّر البيانات، فرفضت دالة `approve`. لم يُلغَ شيء، ويتحقق `assert` الأخير من ذلك.
- `t4` ليس في القائمة. لا تعمل إلا الأسماء التي سجلتها.

هذا يختبر الحلقة وحواجزها، لا حكم أي نموذج. لاستخدام واجهة حقيقية، استبدل `lambda` بدالة ترسل `messages` وتعريفات أدواتك، وتعيد `content` و`stop_reason` من الرد. تقرأ العينة الكتلة الأولى على أنها النص النهائي ولا تعالج إلا `LookupError`. أما الكود الحقيقي فعليه أن يبحث عن كتل النص، ويعالج أسباب التوقف الأخرى، ويلتقط الأخطاء التي قد تطلقها دوالك فعلًا.

## قواعد قبل أن تدعه يلمس شيئًا حقيقيًا

المخطط يخبر النموذج بما يرسل. وعلى كودك أن يتحقق مع ذلك.

- **حدّد قائمة أسماء مسموحة.** ابحث عن الدالة في قاموس. لا تمرر أبدًا نصًا اختاره النموذج إلى `eval` أو `getattr` على وحدة أو إلى الصدفة (shell).
- **تحقق من الوسائط.** افحص الأنواع والنطاقات والملكية. قد يكون معرّف طلب سليم الشكل لعميل آخر.
- **خذ الهوية من الجلسة لا من النموذج.** يجب أن يأتي معرّف المستخدم من نظام الدخول لديك، لا من وسيط أداة أبدًا.
- **ضع بوابة على الكتابة.** الحذف والدفع والإرسال تحتاج تأكيدًا بشريًا أو قاعدة صارمة في الكود.
- **ضع حدًا للأدوار.** تتوقف العينة بعد خمسة. دون حد تستمر الحلقة المرتبكة في الإنفاق.
- **أبقِ النتائج صغيرة.** أعد الحقول التي يحتاجها النموذج، لا صف قاعدة البيانات كله.

كثيرًا ما تحمل نتائج الأدوات نصًا من الخارج، مثل الرسائل أو صفحات الويب. توصي Anthropic بمعاملة هذا المحتوى على أنه غير موثوق، لأنه قد يحتوي تعليمات موجهة للنموذج. اقرأ [الدفاع ضد حقن الأوامر](@guide:prompt-injection) قبل أن تربط أداة تقرأ نصوص الآخرين بأداة تستطيع التنفيذ.

ولنسخة قابلة للطباعة من أسئلة التصميم، راجع [قائمة تصميم الوكلاء](@res:agents).

## متى لا ينبغي استخدامه

إذا كان برنامجك يعرف أصلًا أي دالة يستدعي، فاستدعها. خطوة ثابتة مثل «اجلب الطلب ثم لخّصه» لا تحتاج قرارًا من النموذج: نفّذ البحث بنفسك وضع النتيجة في البرومبت. اختبار ذلك أرخص وطرق فشله أقل.

يستحق استخدام الأدوات مكانه حين يعتمد الاختيار على ما كتبه الشخص. وإذا أردت مشاركة الأدوات نفسها بين عدة تطبيقات ذكاء اصطناعي، فانظر إلى [MCP](@guide:mcp)، وهو بروتوكول لإتاحتها.

## نظرة أعمق

**التعريفات تستهلك توكنات.** الأسماء والأوصاف والمخططات تُرسل كمدخلات، وكذلك كتل الاستدعاء والنتيجة. راجع [ما هي التوكنات](@guide:tokens)، واستخدم [مقدّر تكلفة الوكيل](/ar/apps/agent-cost-estimator/) لترى كيف تنمو حلقة تعيد إرسال السجل.

**كثرة الأدوات تضر الاختيار.** تقترح OpenAI، كإرشاد مرن، إبقاء أقل من 20 دالة متاحة في بداية الدور. وتقول صفحة Gemini إن دقة الاختيار تتراجع مع زيادة المرشحين. ادمج شبه المكررة وحمّل الأدوات النادرة عند الحاجة فقط.

**المخططات الصارمة.** يقدّم Claude وOpenAI كلاهما `strict: true`. في OpenAI يتطلب الوضع الصارم `additionalProperties: false` في كل كائن وإدراج كل خاصية في `required`، ويُعبّر عن القيمة الاختيارية بالسماح بـ `null`. الوضع الصارم يقيّد الشكل لا معقولية القيم. وإذا وصلت الوسائط نصًا معطوبًا أثناء التصحيح اليدوي، فقد يساعدك [مصلح JSON](/ar/apps/llm-json-fixer/) على معرفة السبب.

**التحكم في الاختيار.** لكل واجهة إعداد `tool_choice`: تلقائي أو إجباري أو لا شيء، بتهجئات مختلفة. توثّق Anthropic أن بعض النماذج ترفض الإجبار على استخدام أداة، فتحقق قبل الاعتماد عليه.

**الاستدعاءات المتوازية.** قد يحوي رد واحد عدة استدعاءات. عالجها كلها. شغّل القراءات معًا إن شئت، لكن فكّر في الترتيب قبل تشغيل الكتابات بالتوازي.

**إعادة المحاولة.** قد ترفض واجهة النموذج طلبًا في منتصف الحلقة. أعد محاولة طلب الواجهة لا الأدوات التي نُفذت، وراجع [التعامل مع حد معدل الطلبات 429](@guide:rate-limit-429). ولأدوات الكتابة، سجّل معرّفات الاستدعاء المنفذة كي لا تكررها إعادة التشغيل.

**قِسْه.** احتفظ بقائمة أسئلة مع الأداة والوسائط المتوقعة، ومنها أسئلة لا ينبغي فيها استدعاء أي أداة. أعد تشغيلها بعد أي تغيير في الأوصاف أو النماذج، كما في [تقييم LLM للمبتدئين](@guide:llm-eval).

## الأسئلة الشائعة

### هل ينفّذ النموذج كودي؟

لا في الأدوات التي تعرّفها أنت. يعيد طلبًا، وتطبيقك ينفّذه. أدوات الخادم التي يقدمها المزود استثناء: تعمل على بنيته التحتية.

### هل استدعاء الدوال هو نفسه الوكيل؟

لا. استدعاء واحد ورد واحد هو استدعاء دوال. أما الوكيل فيكرر الحلقة عادة، ويختار الخطوة التالية من النتائج السابقة حتى يبلغ هدفًا أو حدًا.

### ماذا أعيد حين تفشل أداة؟

أعد خطأً قصيرًا محددًا، مثل المعرّف الذي لم يُعثر عليه. في Claude API اضبط `is_error` على true. لا تضمّن تتبع المكدس ولا الأسرار.

### لماذا ترفض الواجهة نتيجة أداتي؟

في Claude API، الأسباب الشائعة: نتيجة ناقصة لأحد الاستدعاءات، أو رسالة أخرى بين الاستدعاء والنتيجة، أو نص موضوع قبل كتل النتائج.

### هل يمكن للنموذج اختلاق قيم الوسائط؟

نعم. تشير Anthropic إلى أنه عند غياب قيمة مطلوبة من الطلب قد يستنتجها النموذج. تحقق، واسأل المستخدم حين يكون الأمر مهمًا.
