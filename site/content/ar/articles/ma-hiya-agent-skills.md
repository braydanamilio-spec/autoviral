---
id: agent-skills
title: ما هي Agent Skills؟ وكيف تكتب أول ملف SKILL.md
seo_title: ما هي Agent Skills؟ اكتب أول ملف SKILL.md
description: Agent Skills مجلدات تعليمات يحمّلها الوكيل عند الحاجة فقط. تعرّف على صيغة SKILL.md، وأصلح مسودة ضعيفة، وافحصها بـ Python، واختبر تفعيلها.
order: 243
category: agents-tools
tags: مهارات الوكيل|ملف SKILL.md|وكلاء الذكاء الاصطناعي
tagkeys: agent-skills|skill-md|ai-agents
flow: ارصد مهمة متكررة>اكتب الوصف>اكتب الخطوات>افحص الملف>اختبر التفعيل
glance: المهارة هي=مجلد فيه SKILL.md|المطلوب=name وdescription|التحميل=على مراحل وعند الحاجة فقط
anchors: ما هي agent skills|كيف تكتب SKILL.md|شرح agent skills|Claude skills
sources: مواصفة Agent Skills|https://agentskills.io/specification;;نظرة عامة على Agent Skills (صيغة مفتوحة)|https://agentskills.io/home;;Claude: نظرة عامة على Agent Skills|https://platform.claude.com/docs/en/agents-and-tools/agent-skills/overview;;Claude: أفضل ممارسات كتابة المهارات|https://platform.claude.com/docs/en/agents-and-tools/agent-skills/best-practices;;Claude Code: skills|https://code.claude.com/docs/en/skills
related: claude-md-project-setup, claude-code, mcp, prompt-injection
level: متوسط
value: إصلاح SKILL.md ضعيف سطرًا بسطر، وفاحص قابل للتشغيل بالمكتبة القياسية لقواعد frontmatter، وجدول اختبار لما يجب أن يفعّل المهارة وما لا يجب.
format: teardown
opening: definition-contrast
date: 2027-03-12
publish_at: 2027-03-12T07:00
verified: 2026-12-05
code_test: run
approved: 2026-12-05 owner standing rule 2026-12-04: web articles publish when QA passes; translation reviewed by a separate AI agent (owner decision 2026-12-05 relayed by coordinating session: no native review)
---

البرومبت يخبر النموذج بما يفعله **هذه المرة**. أما مهارة الوكيل فهي إجراء محفوظ يلتقطه الوكيل **كلما ظهرت مهمة مطابقة**. عمليًا، المهارة مجلد فيه ملف اسمه `SKILL.md`: اسم قصير ووصف في الأعلى، ثم تعليمات بصيغة Markdown، مع سكربتات وملفات مرجعية اختيارية. يرى الوكيل الاسم والوصف أولًا، ولا يفتح الباقي إلا حين تستدعيه المهمة.

طوّرت Anthropic هذه الصيغة وأطلقتها [معيارًا مفتوحًا](https://agentskills.io/home) يدعمه عدد من منتجات الوكلاء. ويختلف دعم كل ميزة، فراجع وثائق أداتك.

## ما الذي داخل المهارة

لا تشترط [المواصفة](https://agentskills.io/specification) سوى `SKILL.md`. أما المجلدات الأخرى فأعراف:

```text
weekly-report/
├── SKILL.md        مطلوب: البيانات الوصفية والتعليمات
├── scripts/        اختياري: كود يستطيع الوكيل تشغيله
├── references/     اختياري: مستندات تُقرأ عند الطلب
└── assets/         اختياري: قوالب وملفات أخرى
```

يجري التحميل على مراحل، وتسميه الوثائق الإفصاح التدريجي (progressive disclosure):

| المرحلة | ما يُحمَّل | متى |
| --- | --- | --- |
| الاكتشاف | `name` و`description` | عند البدء، لكل مهارة |
| التفعيل | متن `SKILL.md` | حين تطابق المهمة |
| التنفيذ | الملفات والسكربتات المشار إليها | عند الحاجة فقط |

بهذا تبقى [نافذة السياق](@guide:context) خالية إلى أن تصبح المهارة ذات صلة. وتوصي المواصفة بإبقاء الملف الرئيسي دون 500 سطر ونقل التفاصيل إلى ملفات منفصلة.

## مهارة أم ملف مشروع أم خادم MCP أم برومبت؟

| ما تحتاجه | ما تلجأ إليه |
| --- | --- |
| طلب لمرة واحدة | [برومبت مكتوب جيدًا](@guide:prompts) |
| حقائق وقواعد تنطبق على كل جلسة | ملف مشروع مثل [CLAUDE.md](@guide:claude-md-project-setup) |
| إجراء متعدد الخطوات يُستخدم أحيانًا | مهارة |
| وصول إلى نظام أو بيانات خارجية | أداة أو [خادم MCP](@guide:mcp) |
| أمر يجب أن يحدث في كل مرة بلا استثناء | كود أو hook، لا صياغة كلام |

تجعل [وثائق Claude Code](https://code.claude.com/docs/en/skills) السطر الثاني ملموسًا: أنشئ مهارة حين تلصق الإجراء نفسه في المحادثة مرارًا، أو حين يكبر قسم في CLAUDE.md من معلومة إلى إجراء. ويمكن للمهارة وخادم MCP أن يعملا معًا: الخادم يوفّر الفعل، والمهارة تشرح كيف يستخدمه فريقك.

## تشريح: مسودة ضعيفة

هذا مثال كُتب لهذا المقال، وليس ملف مشروع حقيقي.

```markdown
---
name: Weekly_Report
description: Helps with reports.
---
# Weekly report
Follow references/format.md.
```

**`name: Weekly_Report`** يخالف الصيغة. الاسم 64 حرفًا على الأكثر، بأحرف صغيرة وأرقام وشرطات، ولا يبدأ أو ينتهي بشرطة، ولا يحوي شرطتين متتاليتين، ويجب أن يطابق اسم المجلد. كما [تحجز منصة Claude](https://platform.claude.com/docs/en/agents-and-tools/agent-skills/overview) الكلمتين «claude» و«anthropic».

**`description: Helps with reports.`** صالح لكنه عديم الفائدة. هذا السطر هو ما يقارنه الوكيل بطلبك. ينبغي أن يقول ماذا تفعل المهارة **ومتى تُستخدم**، بكلمات يكتبها الناس فعلًا. ويمكن أن يصل إلى 1024 حرفًا. ويقول [دليل الكتابة](https://platform.claude.com/docs/en/agents-and-tools/agent-skills/best-practices) من Anthropic إنه ينبغي أن يُكتب بصيغة الغائب.

**المتن** يشير إلى مكان آخر فحسب، والملف المشار إليه غير موجود في المثال. من يقرأ الملف لا يتعلم أي خطوات ولا حدود ولا شكلًا للمخرجات.

## النسخة المُصلَحة

```markdown
---
name: weekly-report
description: Turns raw task notes into a short weekly status report. Use when the user asks for a weekly report, status update or summary of finished work.
---
# Weekly report

## Steps
1. Read the notes the user gives. Ask for them if there are none.
2. Group items into Done, Blocked and Next.
3. For each blocked item, name what is needed and from whom.

## Rules
- Never invent progress, dates or numbers. Ask when a status is unclear.
- Keep it under 200 words.
- Show the draft. Do not send it anywhere.

## Output
Three headings (Done, Blocked, Next), each a bullet list.
```

ما الذي تغيّر ولماذا:

- الوصف يسمّي الآن المهمة والعبارات التي ينبغي أن تفعّلها.
- الخطوات مرتبة وتقول ما العمل عند غياب المدخلات.
- القواعد تذكر الحدود، ومنها عدم الإرسال.
- للمخرجات شكل تستطيع التحقق منه.

ويطلب منك دليل الكتابة أيضًا أن تفترض أن النموذج قادر أصلًا. لا تشرح ما هو التقرير. اكتب ما لا يمكنه معرفته: عناوينك وحدودك واستثناءاتك.

## افحص الملف بـ Python

احفظه باسم `check_skill.py` وشغّل `python3 check_skill.py`. يستخدم المكتبة القياسية فقط. وهو يقرأ حقول `key: value` ذات السطر الواحد، فهو فحص سريع (lint) لا محلّل YAML. كما أنه أشد من المواصفة في الأحرف، إذ لا يقبل إلا من a إلى z.

```python
import re

SAMPLE = """---
name: Weekly_Report
description: Helps with reports.
---
# Weekly report
Follow references/format.md.
"""

FIXED = """---
name: weekly-report
description: Turns raw task notes into a short weekly status report. Use when the user asks for a weekly report, status update or summary of finished work.
---
# Weekly report
1. Group the notes into Done, Blocked and Next.
2. Never invent progress. Ask when a status is unclear.
"""


def check(text, folder):
    m = re.match(r"---\n(.*?)\n---\n(.*)\Z", text, re.S)
    if not m:
        return ["frontmatter must start on line 1 and be closed by ---"]
    meta = dict(line.split(":", 1) for line in m[1].splitlines() if ":" in line)
    name = meta.get("name", "").strip()
    desc = meta.get("description", "").strip()
    problems = []
    if not (len(name) <= 64 and re.fullmatch(r"[a-z0-9]+(-[a-z0-9]+)*", name)):
        problems.append("name: 1-64 of a-z, 0-9, single hyphens inside")
    if name != folder:
        problems.append("name must match the folder name")
    if not 1 <= len(desc) <= 1024:
        problems.append("description: 1-1024 characters")
    if "use when" not in desc.lower():
        problems.append("hint: say when to use it ('Use when ...')")
    if len(m[2].splitlines()) >= 500:
        problems.append("hint: keep SKILL.md under 500 lines")
    return problems


for label, text in (("draft", SAMPLE), ("fixed", FIXED)):
    print(label, check(text, "weekly-report") or "OK")

assert len(check(SAMPLE, "weekly-report")) == 3
assert check(FIXED, "weekly-report") == []
assert check("name: x", "x")
```

يطبع ما يلي:

```text
draft ['name: 1-64 of a-z, 0-9, single hyphens inside', 'name must match the folder name', "hint: say when to use it ('Use when ...')"]
fixed OK
```

فحص «Use when» عادة خاصة بنا، لا قاعدة في الصيغة. ولفحص أوفى للصيغة تشير المواصفة إلى مكتبتها المرجعية `skills-ref`.

## أين تضعها

في Claude Code المواقع الموثقة هي `~/.claude/skills/<skill-name>/SKILL.md` لمشاريعك الخاصة، و`.claude/skills/<skill-name>/SKILL.md` داخل مستودع، ويمكنك عمل commit له لمشاركته. تستطيع ترك الوكيل يختار المهارة أو كتابة `/skill-name`. قد تتغير المواقع وتختلف المنتجات الأخرى. وتشير نظرة Anthropic العامة أيضًا إلى أن المهارات المخصصة لا تتزامن بين claude.ai وAPI وClaude Code. إذا كانت الأداة جديدة عليك، فابدأ بـ [دليل Claude Code للمبتدئين](@guide:claude-code).

## اختبر أنها تتفعّل

افتح جلسة جديدة حتى لا تساعدك محادثتك السابقة، ثم جرّب:

| ما تكتبه | هل يجب تحميل المهارة؟ |
| --- | --- |
| «اكتب تقريري الأسبوعي من هذه الملاحظات» | نعم |
| «لخّص ما أنهيته هذا الأسبوع» | نعم |
| «لخّص هذه الورقة البحثية» | لا |
| «ما هو رمز الحالة؟» | لا |

إذا لم تُحمَّل، فأضف إلى الوصف الكلمات التي استخدمتها فعلًا، وتأكد أن الملف في موقع يُحمَّل منه وأن frontmatter يبدأ في السطر الأول. وإذا حُمّلت أكثر من اللازم، فضيّق الوصف. في Claude Code تستطيع مهارة ذات آثار جانبية أن تضبط `disable-model-invocation: true` فلا يبدؤها غيرك.

التفعيل نصف الاختبار. قارن المخرجات مع المهارة ودونها على المدخلات القليلة نفسها. وطريقة [تقييم LLM للمبتدئين](@guide:llm-eval) تصلح هنا.

## الأمان قبل التثبيت

المهارة تعليمات، وربما كود أيضًا. عامل تثبيتها معاملة تثبيت برنامج.

- استخدم مهارات كتبتها أنت أو جاءت من مصدر تثق به.
- اقرأ كل ملف، ومنه السكربتات، بحثًا عن اتصالات شبكة أو وصول إلى ملفات لا يفسّره الغرض.
- احذر المهارات التي تجلب محتوى من الخارج، فقد تحمل [تعليمات محقونة](@guide:prompt-injection).
- لا تضع كلمات مرور أو مفاتيح في ملفات المهارة.
- راجع الأدوات الموافق عليها مسبقًا بعناية؛ فحقل `allowed-tools` موسوم في المواصفة بأنه تجريبي. في Claude Code تستطيع مهارة داخل مستودع استخدامه لتشغيل أدوات دون سؤالك، فتحقق قبل العمل في مستودع غيرك.
- ابحث عن أسطر تبدأ بـ `!` يليها أمر، أو كتل كود تُفتح بثلاث علامات backtick و`!`. يستطيع Claude Code تشغيلها قبل أن يقرأ النموذج المهارة.

عادات [مراجعة كود الذكاء الاصطناعي](@guide:review-ai-code) تنطبق على السكربتات المرفقة. ولمرجع من صفحة واحدة عن الأداة نفسها، انظر [بطاقة Claude Code المرجعية](@res:claude-code).

## نظرة أعمق

**اكتب حالات الاختبار مبكرًا.** تقترح Anthropic تشغيل المهمة دون مهارة أولًا، وتسجيل مواضع الفشل، وبناء بضعة سيناريوهات اختبار، ثم كتابة ما يكفي فقط لسد تلك الثغرات.

**أبقِ المراجع بعمق مستوى واحد.** اربط الملفات الداعمة من `SKILL.md` مباشرة. أما سلاسل الملفات المشيرة إلى ملفات فقد تُقرأ جزئيًا.

**استخدم السكربتات للخطوات الهشة.** السكربت المختبَر يتصرف بالطريقة نفسها كل مرة، ولا يدخل السياق سوى مخرجاته. وقل بوضوح هل على الوكيل تشغيل السكربت أم قراءته فقط.

**انتبه للبيئة.** سكربت يعمل على حاسوبك المحمول قد يفشل في مكان آخر. تقول النظرة العامة إن المهارات على Claude API بلا وصول إلى الشبكة ولا تستطيع تثبيت حزم أثناء التشغيل.

## الأسئلة الشائعة

### هل أحتاج إلى البرمجة لكتابة مهارة؟

لا. يمكن أن تكون المهارة ملف Markdown واحدًا. السكربتات اختيارية.

### هل المهارة هي الوكيل نفسه؟

لا. [الوكيل](@guide:agents) هو الذي يخطط ويتصرف. والمهارة معرفة وخطوات يستطيع تحميلها.

### هل تُتَّبع المهارة دائمًا؟

لا. هي إرشاد للنموذج، وقد يفشل الوكيل في تحميلها أو لا يتبع كل سطر. افرض الحدود الصارمة بالصلاحيات أو بالكود.

### هل ستعمل مهارتي في أدوات أخرى؟

صيغة `SKILL.md` الأساسية مشتركة، لكن الحقول الإضافية والمواقع والأدوات المتاحة تختلف. اختبرها في كل منتج تنوي استخدامه.
