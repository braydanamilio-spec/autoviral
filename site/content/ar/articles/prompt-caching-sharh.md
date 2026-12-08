---
id: caching
title: مشروع التخزين المؤقت للبرومبت: شاهد الإصابات في 45 دقيقة
description: حاكِ التخزين المؤقت للبرومبت دون اتصال، واكتشف ما يكسر البادئة، واحسب نقطة التعادل، ثم أكّد الإصابات من حقول استهلاك استدعاء API حقيقي.
date: 2026-11-20
order: 3
resource: caching
related: tokens, context, claude-code
value: محاكي فوترة للتخزين المؤقت للبادئة دون اتصال (مدة 5 دقائق مقابل ساعة، وأربعة أنماط حركة)، وجدول نقطة تعادل عبر مضاعفات القراءة، وأداة مقارنة البادئات، شغّلناها كلها بأنفسنا.
verified: 2026-12-04
updated: 2026-12-08
code_test: run
sources: Anthropic, Prompt caching|https://platform.claude.com/docs/en/build-with-claude/prompt-caching;;OpenAI, Prompt caching|https://developers.openai.com/api/docs/guides/prompt-caching;;Google Gemini API, Caching|https://aistudio.google.com/docs/caching;;Anthropic, Context windows|https://platform.claude.com/docs/en/build-with-claude/context-windows
format: mini-project
opening: quote-from-docs
---

تقول وثائق Anthropic، بمعنى قريب من صياغتنا لا بنصها، إن API يستطيع استئناف العمل من بادئة مخزَّنة من برومبتك بدل معالجتها من جديد، وإن تقرير الاستهلاك يبيّن كمية ما كُتب وكمية ما قُرئ. من السهل أن تهزّ رأسك موافقًا، لكن السؤال الأصعب هو هل ستستفيد حركة الطلبات **عندك** فعلًا، لأن الميزة نفسها قد تخفض الفاتورة وقد ترفعها.

لذلك يبدأ هذا المشروع الصغير دون اتصال بأي خدمة. ستحاكي في نحو 45 دقيقة تخزينًا مؤقتًا، وتحسب نقطة التعادل عندك، وتبني أداة صغيرة تكشف ما يكسر الإصابة، ثم (اختياريًا) تنفق بضعة سنتات لتأكيد ذلك على API حقيقي. الخطوات من 1 إلى 3 تحتاج إلى Python 3 فقط. وإن كنت تستخدم تطبيقات المحادثة فقط فلا تستطيع التحكم في التخزين المؤقت بنفسك، لكن قاعدة الترتيب تفيدك في هيكلة البرومبتات الطويلة.

## التصور الذهني في فقرة

يعالج النموذج مدخله في كل طلب. فإذا كانت كتلة طويلة من التعليمات، آلاف [التوكنات](@guide:tokens)، متطابقة عبر ألف سؤال يوميًا، تتكرر هذه المعالجة ألف مرة. يحتفظ التخزين المؤقت للبرومبت بـ**البادئة** المعالَجة لمدة محدودة. والطلب اللاحق الذي يبدأ بالمحتوى نفسه تمامًا يقرؤها بسعر أقل. وقد تكلّف كتابة المدخل أكثر من الإدخال العادي، فالتخزين الذي لا يقرؤه أحد خسارة. تُنتَج الإجابة بالطريقة نفسها؛ فقط تتغير المعالجة والفوترة.

## الخطوة 1: نقطة التعادل قبل أي شيفرة على خادم

اعتبر سعر البادئة بسعر الإدخال الأساسي يساوي 1. المضاعفات المنشورة لدى Anthropic (روجعت في 2026-12-04) هي 1.25 لكتابة مدتها 5 دقائق، و2 لكتابة مدتها ساعة، و0.1 للقراءة، مع أسعار قراءة أقل في بعض النماذج الأحدث (0.05 و0.025). احسب عدد الطلبات اللازمة قبل أن يصبح التخزين المؤقت أرخص، على افتراض أن كل طلب بعد الأول يصيب.

```python
def cached_cost(n, write, read):
    return write + read * (n - 1)

print("write  read    cheaper from request #   cost of 10 requests (no cache = 10)")
for write in (1.25, 2.0):
    for read in (0.1, 0.05, 0.025):
        first = next(n for n in range(1, 100) if cached_cost(n, write, read) < n)
        print(f"{write:<6} {read:<7} {first:<24} {cached_cost(10, write, read):.3f}")
```

```text
write  read    cheaper from request #   cost of 10 requests (no cache = 10)
1.25   0.1     2                        2.150
1.25   0.05    2                        1.700
1.25   0.025   2                        1.475
2.0    0.1     3                        2.900
2.0    0.05    3                        2.450
2.0    0.025   3                        2.225
```

مع كتابة الخمس دقائق يسترد الطلب الثاني الكلفة بالفعل. ومع كتابة الساعة تحتاج إلى طلب ثالث. وهذا يخص البادئة المخزَّنة فقط، لا الجزء المتغير ولا المخرجات.

## الخطوة 2: حاكِ حركة الطلبات عندك

تفترض نقطة التعادل أن الإصابات تحدث. أما الإصابات الحقيقية فتعتمد على الفواصل بين الطلبات. هذه **المحاكاة** تتبع قواعد من وثائق Anthropic: تتجدد المدة في كل مرة يُستخدم فيها المدخل وتُقاس من بداية الطلب. الافتراضات: بادئة ثابتة واحدة، وطلبات معطاة بالدقائق منذ البداية، وكل طلب يبدأ تمامًا في الوقت المذكور، ولا إخلاء لأسباب أخرى.

```python
def bill(arrivals, ttl, write, read=0.1):
    expires, cost, hits = -1, 0.0, 0
    for t in arrivals:
        if t <= expires:
            cost += read
            hits += 1
        else:
            cost += write
        expires = t + ttl           # refreshed on write and on read
    return hits, round(cost, 2)

traffic = {
    "burst: 20 requests, 1 min apart": [i * 1 for i in range(20)],
    "steady: every 4 min":             [i * 4 for i in range(20)],
    "slow: every 8 min":               [i * 8 for i in range(20)],
    "rare: every 90 min":              [i * 90 for i in range(20)],
}
print(f"{'traffic':<33}{'no cache':>9}{'5 min':>14}{'1 hour':>14}")
for name, a in traffic.items():
    h5, c5 = bill(a, 5, 1.25)
    h60, c60 = bill(a, 60, 2.0)
    print(f"{name:<33}{len(a):>9}{c5:>8} ({h5:>2}h){c60:>8} ({h60:>2}h)")
```

```text
traffic                           no cache         5 min        1 hour
burst: 20 requests, 1 min apart         20    3.15 (19h)     3.9 (19h)
steady: every 4 min                     20    3.15 (19h)     3.9 (19h)
slow: every 8 min                       20    25.0 ( 0h)     3.9 (19h)
rare: every 90 min                      20    25.0 ( 0h)    40.0 ( 0h)
```

هذا الجدول هو القرار كله. مع الحركة الكثيفة تنجح المدتان وتفوز الكتابة الأرخص. وعند طلب واحد كل 8 دقائق يُكتب مدخل الخمس دقائق 20 مرة و**يكلّف أكثر من عدم التخزين**، بينما يكون مدخل الساعة أرخص بكثير. وعند طلب واحد كل 90 دقيقة تخسر المدتان. استبدل القوائم بطوابع زمنية من سجلاتك أنت.

## الخطوة 3: اكتشف ما يكسر البادئة

تبدأ المطابقة من أول حرف، وتبني Anthropic البادئة بالترتيب: الأدوات، ثم النظام، ثم الرسائل. فأي اختلاف مبكر يفسد كل ما بعده. تقارن هذه الدالة المساعدة بين طلبين وتُظهر موضع افتراقهما.

```python
import json

def first_difference(a, b):
    x, y = (json.dumps(r, ensure_ascii=False) for r in (a, b))
    i = next((i for i, (p, q) in enumerate(zip(x, y)) if p != q), min(len(x), len(y)))
    return i, len(x), x[max(0, i - 20): i + 20]

policy = "Refunds are reviewed by the support team. " * 40
good_a = {"system": policy, "question": "Where is my order?"}
good_b = {"system": policy, "question": "Can I get a refund?"}
bad_a = {"system": "Time 09:00:01. " + policy, "question": "Where is my order?"}
bad_b = {"system": "Time 09:00:07. " + policy, "question": "Where is my order?"}

for label, a, b in (("stable first", good_a, good_b), ("timestamp first", bad_a, bad_b)):
    i, total, around = first_difference(a, b)
    print(f"{label:<16} shared {i:>5} of {total} characters; differs at: {around!r}")
```

```text
stable first     shared  1708 of 1728 characters; differs at: 'am. ", "question": "Where is my order?"}'
timestamp first  shared    24 of 1743 characters; differs at: 'stem": "Time 09:00:01. Refunds are revie'
```

الحروف هنا بديل للتوضيح: فالمزوّدون يطابقون التوكنات أو كتل المحتوى لا الحروف. المهم هو شكل النتيجة. التزم بهذا الترتيب في مشاريعك الحقيقية:

```
[ stable ]   tool definitions
[ stable ]   system instructions, reference documents, examples
[ changing ] timestamps, user data, the current question
```

## الخطوة 4 (اختيارية): أكّد ذلك على API حقيقي

لم **نشغّل** هذا الجزء (يحتاج إلى مفتاح API خاص بك). وهو يتبع شكل الطلب في وثائق Anthropic. ثبّت `anthropic`، واضبط `ANTHROPIC_API_KEY` في البيئة، وضع اسم نموذج حالي مكان العنصر النائب، ثم شغّله مرتين خلال خمس دقائق.

```py
import anthropic

client = anthropic.Anthropic()
STABLE = "You are a support assistant. " + "Refunds are reviewed by the support team. " * 600
resp = client.messages.create(
    model="MODEL_ID_HERE",
    max_tokens=100,
    system=[{"type": "text", "text": STABLE, "cache_control": {"type": "ephemeral"}}],
    messages=[{"role": "user", "content": "Summarize the policy."}],
)
u = resp.usage
print(u.cache_creation_input_tokens, u.cache_read_input_tokens, u.input_tokens)
```

توقّع رقمًا أول كبيرًا في التشغيل الأول ورقمًا ثانيًا كبيرًا في التالي. وبحسب الوثائق يعدّ `input_tokens` ما يأتي بعد آخر نقطة فصل فقط، فإجمالي الإدخال الحقيقي هو مجموع الأرقام الثلاثة.

إن بقيت القراءات عند الصفر:

1. هل البادئة أطول من الحد الأدنى للنموذج؟ تذكر Anthropic حدودًا من 512 إلى 4,096 توكن بحسب النموذج، والبرومبتات الأقصر تُعالَج دون تخزين مؤقت ودون أي خطأ.
2. شغّل أداة المقارنة من الخطوة 3 على طلبين حقيقيين.
3. هل تغيّرت أسماء الأدوات أو أوصافها أو معاملاتها؟ هذا يُبطل التخزين المؤقت كله.
4. هل مرّ بين الاستدعاءات وقت أطول من مدة الصلاحية؟
5. هل أرسلت الطلبات بالتوازي؟ لا يصبح المدخل متاحًا إلا بعد أن تبدأ الإجابة الأولى.
6. هل `cache_control` على آخر كتلة تبقى متطابقة، لا على كتلة تتغير؟

## للتعمق

**حدود تفاجئ الناس.** عند Anthropic يمكنك وضع حتى 4 نقاط فصل، ويرجع البحث إلى الوراء 20 كتلة على الأكثر من كل نقطة، فقد تفوّت محادثة تنمو بأكثر من ذلك بين الكتابتين الإصابة. ولا تُشارَك الذاكرة المؤقتة بين المؤسسات.

**مزوّدون آخرون (روجعت في 2026-12-04).** يصف [دليل](https://developers.openai.com/api/docs/guides/prompt-caching) OpenAI حدًا أدنى قدره 1,024 توكن لـ GPT-5.6 وما بعده، وسعر كتابة 1.25x لمدة افتراضية قدرها 30 دقيقة، وقراءات بسعر 0.1x أو 0.05x بحسب النموذج، والحقل `cached_tokens` في الاستهلاك. أما [وثائق Gemini](https://aistudio.google.com/docs/caching) من Google فتصف تخزينًا مؤقتًا ضمنيًا بلا رسوم كتابة إضافية، وحدًا أدنى قدره 4,096 توكن في نماذج Gemini 3 و4، وتنص على أن الاحتفاظ بذل أفضل جهد دون ضمان للتوفير.

**موقعه بين الحلول.** التخزين المؤقت رافعة واحدة من عدة رافعات. فالبرومبتات الأقصر، و[الاسترجاع](@guide:rag) بدل المستندات كاملة، وتلخيص السجل، كلها تقلّل ما ترسله. والتوكنات المخزَّنة تشغل [نافذة السياق](@guide:context) أيضًا. وتصميم شائع هو [برومبت نظام](@guide:system-prompts) مخزَّن يليه المحتوى المتغير. وأدوات البرمجة مثل [Claude Code](@guide:claude-code) تعتمد هي أيضًا على بداية ثابتة.

**الخصوصية.** المحتوى المخزَّن يبقى من بياناتك. اقرأ شروط الاحتفاظ، ولا تضع أسرارًا خاصة بمستخدم بعينه في بادئة مشتركة.

**متى لا ينطبق هذا.** البرومبتات الأقصر من الحد الأدنى، والطلبات المنفردة، والحركة المتباعدة جدًا. لم نقِس زمن الاستجابة، لذلك لا نقدّم أي ادعاء عنه من عندنا.

استخدم [قائمة التحقق المجانية للتخزين المؤقت للبرومبت](@res:caching) لتدقيق برومبتك قبل إطلاقه.

**المصادر (روجعت في 2026-12-04)**

- [Anthropic: Prompt caching](https://platform.claude.com/docs/en/build-with-claude/prompt-caching)
- [OpenAI: Prompt caching](https://developers.openai.com/api/docs/guides/prompt-caching)
- [Google Gemini API: Context caching](https://aistudio.google.com/docs/caching)
- [Anthropic: Context windows](https://platform.claude.com/docs/en/build-with-claude/context-windows)

## الأسئلة الشائعة

### هل يغيّر التخزين المؤقت الإجابات التي أحصل عليها؟

يغيّر طريقة معالجة الإدخال وفوترته، لا ما يُطلب من النموذج.

### كم يدوم البرومبت المخزَّن؟

يعتمد على المزوّد والنموذج: 5 دقائق أو ساعة عند Anthropic، وقيم افتراضية أخرى عند غيره. راجع الوثائق الحالية.

### هل التخزين المؤقت هو أن النموذج يتذكرني؟

لا. هو تحسين مؤقت لمحتوى متطابق، وليس ذاكرة عنك.

### هل يمكن أن يجعل التخزين المؤقت فاتورتي أكبر؟

نعم، حين تكلّف الكتابة أكثر وتنتهي صلاحية المداخل قبل أن يقرأها أحد، كما يبيّن صف الـ 8 دقائق أعلاه.
