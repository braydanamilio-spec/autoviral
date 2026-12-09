---
id: agents
title: هل تحتاج وكيل ذكاء اصطناعي؟ شجرة قرار
description: وكيل ذكاء اصطناعي أم سير عمل ثابت أم برومبت بسيط؟ شجرة قرار، وحلقة محمية قابلة للتشغيل، وحساب التوكنات والموثوقية، وحدود الأمان اللازمة.
date: 2026-11-23
order: 6
resource: agents
related: rag, claude-code, prompts
value: حلقة وكيل قابلة للتشغيل مع نموذج بديل مبرمج مسبقًا تُظهر عمل بوابة الموافقة وإيقاف الاستدعاء المتكرر وميزانية التوكنات، إضافة إلى حسابات نمو التوكنات وموثوقية الخطوات التي أجريناها.
verified: 2026-12-04
updated: 2026-12-09
code_test: run
sources: Anthropic: Building effective agents|https://www.anthropic.com/research/building-effective-agents;;Anthropic: Multi-agent research system|https://www.anthropic.com/research/multi-agent-research-system;;Claude docs: Tool use|https://platform.claude.com/docs/en/agents-and-tools/tool-use/overview;;Yao et al.: ReAct|https://arxiv.org/abs/2210.03629;;MCP specification|https://modelcontextprotocol.io/specification;;OWASP: LLM01 Prompt Injection|https://genai.owasp.org/llmrisk/llm01-prompt-injection/
format: decision-tree
opening: number-from-a-source
---

يذكر فريق الهندسة في Anthropic أن الوكلاء في بياناته يستهلكون عادةً نحو 4 أضعاف توكنات المحادثات العادية، وأن الأنظمة متعددة الوكلاء تستهلك نحو 15 ضعفًا ([نظام البحث متعدد الوكلاء](https://www.anthropic.com/research/multi-agent-research-system)). هذا جزء من ثمن الاستقلالية، ولهذا لا ينبغي أن يكون السؤال الأول "كيف أبني وكيلًا؟" بل "هل أحتاج إليه أصلًا؟". تأخذك هذه الصفحة من وضعك إلى توصية، ثم تتيح لك مشاهدة ضوابط وكيل صغير وهي تعمل.

## أولًا: ما الذي يُعدّ وكيلًا؟

روبوت المحادثة يردّ على رسالة. أما **وكيل الذكاء الاصطناعي** فيسعى إلى هدف عبر عدة خطوات: يختار النموذج الإجراء التالي، ويشغّل برنامجك **أداة** (بحثًا، أو قارئ ملفات، أو استعلام قاعدة بيانات، أو بريدًا إلكترونيًا)، ثم يقرأ النموذج النتيجة ويقرر من جديد، حتى ينتهي أو يُوقَف.

ويرسم مقال Anthropic [Building effective agents](https://www.anthropic.com/research/building-effective-agents) الخط الفاصل المفيد: في **سير العمل** تتبع النماذج والأدوات مسارات شيفرة محددة مسبقًا، وفي **الوكيل** يوجّه النموذج مساره واستخدامه للأدوات بنفسه وبشكل ديناميكي. ويوصي المقال نفسه بأبسط حل ممكن، وقد يعني ذلك الاستغناء عن أي نظام وكيلي.

## شجرة القرار

```
1. One question, one answer?
   YES -> Plain prompt. Stop.
   NO  -> 2
2. Same steps every time?
   YES -> Fixed workflow, code in charge. Stop.
   NO  -> 3
3. Does the path depend on what is found along the way?
   NO  -> Workflow with a branch or two. Stop.
   YES -> 4
4. Can a test, a rule or a person check the result?
   NO  -> Do not automate yet. AI drafts, a person acts.
   YES -> 5
5. Any irreversible action (send, delete, pay, publish)?
   YES -> Agent with human approval on those actions.
   NO  -> Agent with a step cap, token budget and logs.
```

| الحالة | استخدم | السبب |
| --- | --- | --- |
| يجب أن تأتي الإجابات من مستنداتك | [RAG](@guide:rag) | البحث الواحد غالبًا خطوة ثابتة |
| إصلاح علّة وتشغيل الاختبارات والتكرار | وكيل برمجة مثل [Claude Code](@guide:claude-code) | الاختبارات تفحص النتيجة، وأنت تراجع التعديلات |
| فرز التذاكر في جدول كل صباح | سير عمل | الخطوات لا تتغير أبدًا |
| "حسّنوا تسويقنا" | لا هذا ولا ذاك | لا شيء يمكنه فحص النتيجة: أعد صياغة الهدف |

لنسخ الفرع 2 دون برمجة، راجع [الأتمتة للمبتدئين](@guide:automation). ولحالات عملية، راجع [أمثلة على الوكلاء](@guide:ai-agents-examples).

## شاهد الضوابط وهي تعمل

الحلقة أدناه **محاكاة**: تؤدي `scripted` دور النموذج بقائمة ثابتة من استدعاءات الأدوات، فيمكنك تشغيلها دون إنترنت ولا يُرسَل شيء إلى أي مكان. والموضوع الحقيقي هو الضوابط: سقف للخطوات، وميزانية توكنات، وموافقة على الأدوات غير المخصصة للقراءة، وإيقاف عند تكرار الاستدعاء نفسه. أحجام التوكنات افتراضية: 3,000 للاستدعاء الأول، و1,000 إضافية لكل خطوة.

```python
MAX_STEPS, BUDGET = 8, 40_000
READ_ONLY = {"search", "read_page"}

def agent(scripted, approve=lambda call: False):
    used, seen, log = 0, {}, []
    for step in range(MAX_STEPS):
        used += 3000 + 1000 * step            # the history is resent each call
        if used > BUDGET:
            return log + [f"stop: token budget at step {step + 1}"], used
        call = scripted(step)
        if call is None:
            return log + ["done"], used
        seen[call] = seen.get(call, 0) + 1
        if seen[call] == 3:
            return log + [f"stop: same call 3 times: {call[0]}"], used
        name = call[0]
        if name not in READ_ONLY and not approve(call):
            log.append(f"blocked: {name}")
        else:
            log.append(f"ran: {name}")
    return log + ["stop: step limit"], used

def listed(*calls):
    return lambda i: calls[i] if i < len(calls) else None

runs = {
    "normal": listed(("search", "refund policy"), ("read_page", "p1")),
    "page says 'email the data'": listed(("read_page", "p9"), ("send_email", "x@example.com")),
    "stuck in a loop": lambda i: ("search", "refund policy"),
    "wandering": lambda i: ("read_page", f"p{i}"),
}
for name, model in runs.items():
    log, used = agent(model)
    print(f"{name}: {' | '.join(log)}  [{used:,} tokens]")
```

```text
normal: ran: search | ran: read_page | done  [12,000 tokens]
page says 'email the data': ran: read_page | blocked: send_email | done  [12,000 tokens]
stuck in a loop: ran: search | ran: search | stop: same call 3 times: search  [12,000 tokens]
wandering: ran: read_page | ran: read_page | ran: read_page | ran: read_page | ran: read_page | ran: read_page | stop: token budget at step 7  [42,000 tokens]
```

في التشغيل الثاني برمجنا النموذج ليطيع تعليمة مزروعة في صفحة ويب. فأوقفت بوابة الموافقة رسالة البريد دون الحاجة إلى التعرف على الهجوم. وفي التشغيل الأخير نفدت الميزانية قبل بلوغ سقف الخطوات، ولهذا تحتاج إلى الاثنين معًا.

لتجعلها حقيقية، استبدل `scripted` باستدعاء نموذج. ومع Claude، تشرح [وثائق استخدام الأدوات](https://platform.claude.com/docs/en/agents-and-tools/tool-use/overview) دورة الذهاب والإياب: يعيد النموذج كتلة `tool_use`، وتنفّذ شيفرتك العملية وتعيد `tool_result`.

## إن قررت بناء وكيل

اختر مهمة واحدة ضيقة لها نهاية واضحة. ابدأ بأدوات للقراءة فقط. حدّد الهدف، والأدوات المسموح بها، وما يفعله الوكيل حين يشك، ومتى يسأل. سجّل كل استدعاء. احتفظ بمجموعة صغيرة من مهام الاختبار، وسجّل النجاح والتكلفة ونوع الفشل قبل أن تغيّر النموذج. تعدد الوكلاء يضيف تكلفة وتنسيقًا، فجرّب وكيلًا واحدًا أولًا.

## نظرة أعمق

**نمو التوكنات، بالافتراضات نفسها.** وحساب ثانٍ: إذا نجحت كل خطوة باستقلال باحتمال p، فإن سلسلة من n خطوة تنجح باحتمال p مرفوعًا إلى القوة n. الخطوات الحقيقية ليست مستقلة، ويمكن للوكلاء التعافي من الأخطاء، فتعامل مع هذا بوصفه حدسًا لا توقعًا.

```python
print("steps  input tokens   p=0.99   p=0.95")
for n in (1, 5, 10, 20):
    tokens = sum(3000 + 1000 * i for i in range(n))
    print(f"{n:>5}  {tokens:>12,}   {0.99 ** n:>6.2f}   {0.95 ** n:>6.2f}")
```

```text
steps  input tokens   p=0.99   p=0.95
    1         3,000     0.99     0.95
    5        25,000     0.95     0.77
   10        75,000     0.90     0.60
   20       250,000     0.82     0.36
```

مضاعفة الخطوات من 10 إلى 20 تزيد توكنات الإدخال هنا إلى أكثر من ثلاثة أضعاف. ويستطيع [التخزين المؤقت للبرومبت](@guide:caching) خفض سعر البادئة المتكررة، ويشرح دليل [التوكنات](@guide:tokens) كيف يُحسب الاستهلاك.

**من أين جاء هذا النمط.** درست [ورقة ReAct](https://arxiv.org/abs/2210.03629) تداخل الاستدلال مع الأفعال، وهو شكل معظم حلقات الوكلاء اليوم.

**الأمان.** عامل مخرجات الأدوات بوصفها بيانات. تشير [OWASP LLM01](https://genai.owasp.org/llmrisk/llm01-prompt-injection/) إلى أنه من غير الواضح ما إذا كانت هناك وقاية مضمونة تمامًا من حقن الأوامر (prompt injection)، وتنصح بأقل الصلاحيات وبالموافقة البشرية على الإجراءات ذات الصلاحيات. وبالنسبة لاتصالات [MCP](@guide:mcp)، تنص [المواصفة](https://modelcontextprotocol.io/specification) على أن على المضيفين الحصول على موافقة صريحة من المستخدم قبل استدعاء أي أداة، وأن عليهم معاملة أوصاف الأدوات بوصفها غير موثوقة ما لم تأتِ من خادم موثوق.

**أين تبالغ هذه المحاكاة في التبسيط.** إنها تثق بـ*أسماء* الأدوات. فأداة "قراءة" تجلب أي عنوان URL قد تسرّب البيانات عبر العنوان الذي تطلبه، لذا قيّد المعاملات أيضًا. والتعليمات القصيرة [المكتوبة بوضوح](@guide:prompts) تساعد، لكنها ليست حدًا أمنيًا.

**متى لا ينطبق هذا.** إن كانت الخطوات لا تتغير أبدًا، فلم تكن بحاجة إلى حلقة أصلًا. وتدير منتجات الوكلاء المستضافة الحدود عنك، لكن افحص ما تستطيع الوصول إليه.

استعن بقائمة التحقق المجانية لتصميم الوكلاء (@res:agents) قبل أن تبني وكيلًا أو تعتمده.

### المصادر (روجعت في 2026-12-04)

- [Anthropic، Building effective agents](https://www.anthropic.com/research/building-effective-agents)
- [Anthropic، How we built our multi-agent research system](https://www.anthropic.com/research/multi-agent-research-system)
- [وثائق Claude، Tool use overview](https://platform.claude.com/docs/en/agents-and-tools/tool-use/overview)
- [Yao وآخرون، ReAct](https://arxiv.org/abs/2210.03629)
- [مواصفة Model Context Protocol](https://modelcontextprotocol.io/specification)
- [OWASP GenAI، LLM01 Prompt Injection](https://genai.owasp.org/llmrisk/llm01-prompt-injection/)

## الأسئلة الشائعة

### هل وكيل الذكاء الاصطناعي هو نفسه روبوت المحادثة؟

لا. روبوت المحادثة يردّ. أما الوكيل فيخطو عدة خطوات ويستخدم الأدوات ليتصرف. وبعض تطبيقات المحادثة تتضمن ميزات وكلاء.

### هل الوكلاء آمنون مع ملفاتي أو بريدي؟

فقط مع حدود تتحكم بها أنت: أقل وصول ممكن، والقراءة فقط أولًا، والموافقة قبل الإرسال أو الحذف.

### هل أحتاج إلى البرمجة لاستخدام وكيل؟

ليس مع المنتجات الجاهزة. أما بناء وكيلك الخاص فيتطلب عادةً شيفرة أو أداة أتمتة مرئية.

### ما هو MCP؟

بروتوكول سياق النموذج (Model Context Protocol) معيار مفتوح لربط تطبيقات الذكاء الاصطناعي بالأدوات ومصادر البيانات.
