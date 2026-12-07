---
id: claude-md-project-setup
title: إعداد CLAUDE.md في Claude Code: دليل عملي
description: أعدّ ملف CLAUDE.md في Claude Code ليتذكر قواعد مشروعك في كل جلسة. تعرّف على مكان الملف وما تكتبه فيه وما ينبغي تجنبه عند إعداده.
date: 2027-01-08
publish_at: 2027-01-08T07:00
order: 120
category: agents-tools
tags: Claude Code|CLAUDE.md|إعداد المشروع
tagkeys: claude-code|claude-md|project-setup
flow: شغّل ‎/init>اختصر المسودة>أضف القواعد>استورد الملفات>راجع باستمرار
glance: الأنسب لـ=تعليمات المشروع المتكررة|الهدف=قصير ومحدد|تذكّر=إنه سياق وليس إلزامًا
anchors: CLAUDE.md|إعداد CLAUDE.md في Claude Code|ملف CLAUDE.md|إعداد مشروع Claude Code
sources: How Claude remembers your project (Claude Code docs)|https://code.claude.com/docs/en/memory;;Claude Code overview|https://code.claude.com/docs/en/overview;;Model Context Protocol|https://modelcontextprotocol.io;;Building effective agents (Anthropic)|https://www.anthropic.com/research/building-effective-agents
related: claude-code, context, claude-code-vs-codex-copilot, mcp-server-tutorial, ai-agents-examples
level: متوسط
verified: 2026-12-02
format: teardown
opening: number-from-a-source
value: قالب CLAUDE.md بقواعد يمكن التحقق منها، وملف قواعد مقيّد بمسار، وجدول قرار يبيّن ما مكانه CLAUDE.md وما مكانه rules أو permissions أو hooks، مع اختبار يثبت أن الملف يُتّبع فعلًا.
approved: 2026-12-05 owner standing rule 2026-12-04: web articles publish when QA passes; translation reviewed by a separate AI agent (owner decision 2026-12-05 relayed by coordinating session: no native review)
---

تقترح وثائق Claude Code إبقاء كل ملف CLAUDE.md دون نحو 200 سطر، لأن الملفات الأطول تستهلك سياقًا أكبر وقد تضعف الالتزام بالتعليمات ([وثائق الذاكرة](https://code.claude.com/docs/en/memory)). ومعظم الملفات التي تتجاوز هذا الحد لا تفشل بسبب خطأ واحد كبير، بل بسبب عشرات الأسطر الصغيرة التي تبدو معقولة.

لذلك، بدل نظرة عامة أخرى، هذا تشريح. فيما يلي ملف واقعي واحد موسوم بأنه **مثال** (كتبناه لهذه المقالة، وليس من مشروع حقيقي). نفككه سطرًا بسطر ثم نعرض النسخة المصلحة. وإن كنت جديدًا على الأداة، فابدأ بـ[دليل Claude Code للمبتدئين](@guide:claude-code) و[النظرة العامة الرسمية](https://code.claude.com/docs/en/overview).

## المثال: ملف CLAUDE.md يبدو سليمًا وليس كذلك

```markdown
# My App
This is a web app. It uses TypeScript and React and a Node backend.
We love clean code. Write good code and be careful.
The project has these files: src/index.ts, src/app.tsx, src/api/users.ts, ... (40 more lines)
Always use tabs. Never use tabs. (see style guide)
Tests: npm test
The db password is hunter2 for staging.
Please don't touch the generated folder, it is really important!!!
For auth, see the long essay below.
(180 lines of pasted auth design essay)
```

لا شيء هنا بسوء نية. كل سطر أضافه شخص لسبب وجيه. والآن إلى التشريح.

## سطرًا بسطر: ما الخطأ ولماذا

| سطر المثال | المشكلة | لماذا يضر |
| --- | --- | --- |
| «It uses TypeScript and React and a Node backend.» | يستطيع Claude قراءة ذلك من الشيفرة | يستهلك السياق دون إضافة معلومة |
| «Write good code and be careful.» | لا يمكن التحقق منه | لا أحد، ولا حتى Claude، يستطيع معرفة هل اتُّبع |
| قائمة بكل الملفات | تكرار للمستودع | تتقادم؛ وتذكر الوثائق أن تقليم `/doctor` يحذف هياكل المجلدات وغيرها من المحتوى الذي يستطيع Claude استنتاجه من قاعدة الشيفرة |
| «Always use tabs. Never use tabs.» | تناقض | تحذّر الوثائق من أن Claude قد يختار أيًا منهما |
| «db password is hunter2» | سر داخل ملف يُرفع إلى المستودع | ينتهي في نظام إدارة النسخ؛ استخدم متغيرات البيئة أو قواعد الأذونات |
| «Please don't touch the generated folder!!!» | قاعدة صارمة مكتوبة كنص | تعامل الوثائق CLAUDE.md على أنه سياق لا إلزام |
| «(180 lines of essay)» | شرح طويل داخل الملف | يدفع الملف فوق حد 200 سطر؛ اربط أو استورد بدلًا من ذلك |

حقيقتان من الوثائق تفسران معظم الجدول. الأولى أن CLAUDE.md **سياق وليس إعدادات مُلزِمة**؛ فللأفعال التي يجب ألا تقع أبدًا تحيلك الوثائق إلى hooks و permissions. والثانية أن **المحدد والمختصر يعمل أفضل**: كلما كانت التعليمة أدق، اتُّبعت بثبات أكبر. يوضح شرحنا عن [نافذة السياق](@guide:context) لماذا لكل سطر إضافي ثمن، ويشرح [دليل التوكنات](@guide:tokens) لماذا يتكرر هذا الثمن في كل جلسة.

### بعد الإصلاح: الملف المعدّل

```markdown
# <Project name>
<!-- Maintainer note: block-level HTML comments are stripped before loading, so they cost no context -->

## Commands
- Install: `<npm ci>`   Test: `<npm test>`   Lint: `<npm run lint>`

## Rules
- Run tests and lint before saying a task is done.
- Do not edit `<src/generated/>`; regenerate with `<npm run codegen>`.
- Ask before adding a new dependency.
- Use TypeScript strict mode; API handlers live in `src/api/`.

## More detail
@docs/architecture.md
```

كل سطر باقٍ إما يمكن فحصه («هل شُغّلت الاختبارات؟»)، أو هو شيء لا يستطيع Claude تخمينه، أو يشير إلى ملف أطول. استبدل الأجزاء بين القوسين الزاويين واحذف أي سطر لا تستطيع التحقق منه.

والاستيراد ليس مجانيًا. فصيغة `@path/to/file` تضمّ محتوى الملف المستورد إلى السياق مع الملف المستورِد، ولذلك، كما توضح الوثائق، يفيد في التنظيم ولا يقلل كلفة السياق. ضع المسار بين علامتي backtick إن أردت ذكره فقط.

### أين ينبغي أن يوضع كل سطر

عدة أسطر في المثال كانت في المكان الخطأ فعلًا. هذا الجدول يتبع وثائق الذاكرة.

| تريد أن... | استخدم | السبب |
| --- | --- | --- |
| تشارك الأوامر والأعراف مع الفريق | `CLAUDE.md` الخاص بالمشروع (`./CLAUDE.md` أو `./.claude/CLAUDE.md`) | يُحمّل في كل جلسة ويُدار إصداره في git |
| تحفظ تفضيلاتك الشخصية لكل المشاريع | `~/.claude/CLAUDE.md` | يسري في كل مكان |
| تحفظ روابط بيئة التجربة أو بيانات الاختبار الشخصية | `CLAUDE.local.md` مع إضافته إلى gitignore | خاص، ويُحمّل كما يُحمّل CLAUDE.md |
| تضع معايير على مستوى الشركة | ملف سياسة مُدار (managed policy) | يضبطه قسم تقنية المعلومات |
| تطبق قواعد على ملفات معينة فقط | `.claude/rules/*.md` مع حقل `paths` | يُحمّل فقط عندما يتعامل Claude مع ملفات مطابقة |
| تضمن ألا يحدث شيء أبدًا | قاعدة أذونات أو hook | يفرضها التطبيق العميل لا حكم النموذج |

تُحمّل ملفات مجلد العمل والمجلدات التي فوقه عند بدء الجلسة، وملفات المجلدات الفرعية عند الحاجة. وهي تُدمج معًا ولا يلغي بعضها بعضًا، لذا قد يتناقض ملف أعلى وملف المستخدم وملف متداخل دون أن تنتبه.

قاعدة مقيّدة بمسار، محفوظة باسم `.claude/rules/api.md`:

```markdown
---
paths:
  - "src/api/**/*.ts"
---
- Every endpoint validates input and returns the standard error shape.
```

وهذه قاعدة الأذونات التي تحل محل «please don't touch it!!!». وهي تمنع قراءة ملف الأسرار؛ راجع قسم الأذونات في الوثائق الرسمية، المتاح من [النظرة العامة](https://code.claude.com/docs/en/overview)، للصيغة الحالية قبل الاعتماد عليها.

```json
{ "permissions": { "deny": ["Read(./.env)"] } }
```

## طبّق ذلك على ملفك

1. افتح مشروعك في الطرفية وشغّل Claude Code.
2. شغّل `/init`. وفق الوثائق يحلل الأمر قاعدة الشيفرة ويصوغ مسودة للأوامر والأعراف؛ وإن وُجد CLAUDE.md اقترح تحسينات بدل الكتابة فوقه.
3. طبّق جدول التشريح على المسودة: احذف البديهي، وحل التناقضات، وأزل الأسرار.
4. أضف ما لا يستطيع Claude تخمينه: عادات الفريق، والفخاخ الخفية، والغرائب المقصودة.
5. اختبره. ابدأ جلسة جديدة واسأل «What commands do you know for this project?» ثم أعطه مهمة تمس قاعدة واحدة، مثل تعديل المجلد المولَّد، وانظر هل يمتنع أو يسأل. وإن تُجوهلت قاعدة فاجعلها أقصر وأكثر تحديدًا قبل أن تضيف التشديد.
6. ارفع الملف إلى المستودع؛ واحتفظ بالملاحظات الخاصة في الملف المحلي وأضفه إلى `.gitignore`.

حافظ على سلامته: عندما تصحح لـ Claude الأمر نفسه مرتين فأضف سطرًا؛ ومرة كل شهر احذف القواعد التي لم تعد تنطبق؛ وافتح `/memory` لإدارة إعدادات الذاكرة. ويختلف CLAUDE.md أيضًا عن الذاكرة التلقائية: CLAUDE.md هو ما تكتبه أنت، والذاكرة التلقائية هي ما يتعلمه Claude. اقرنه بعادات الصياغة الجيدة من [كتابة برومبت أفضل](@guide:prompts) و[دليل هندسة البرومبت](@guide:prompt-engineering-guide).

## نظرة أعمق: الوكلاء وAGENTS.md والحدود

يمكن لـ Claude Code أن يعمل وكيلًا يقرأ الملفات ويشغّل الأوامر ويستخدم الأدوات المتصلة. وتوصي مقالة Anthropic عن [بناء وكلاء فعالين](https://www.anthropic.com/research/building-effective-agents) بتعليمات واضحة وحدود معقولة، وهذا ما يوفره ملف ملاحظات المشروع. لتوسيع ما تصل إليه الأداة اقرأ عن [Model Context Protocol](https://modelcontextprotocol.io) و[شرح خادم MCP](@guide:mcp-server-tutorial)؛ ولرؤية وكلاء صغار عمليًا انظر [أمثلة وكلاء الذكاء الاصطناعي](@guide:ai-agents-examples). وإن كان مستودعك يحتوي `AGENTS.md` أصلًا، فتقول الوثائق إن Claude يستطيع قراءته حين لا يوجد CLAUDE.md، ويمكن لـ CLAUDE.md استيراده لتجنب تكرار القواعد. التفاصيل تعتمد على إصدارك، فراجع الوثائق.

**متى لا ينطبق هذا:** لسكربت يُستعمل مرة واحدة أو مجلد مؤقت، يكون ملف الملاحظات مبالغة؛ اكتفِ بذكر المهمة. ولا يحل ملف الملاحظات أبدًا محل الاختبارات أو مراجعة الشيفرة أو الأذونات في أي أمر محفوف بالمخاطر.

تريد مرجعًا سريعًا وأنت ترتّب ملفك؟ نزّل [بطاقة Claude Code المرجعية](@res:claude-code) المجانية وأبقِ الأوامر وخطوات الإعداد بجانب طرفيتك.

## أهم الخلاصات

- يخزن CLAUDE.md تعليمات يقرأها Claude في بداية كل جلسة.
- شغّل `/init` لتوليد مسودة، ثم اختصرها وأضف ما ليس بديهيًا.
- أبقه قصيرًا ومحددًا، مستهدفًا أقل من نحو 200 سطر.
- إنه يوجه السلوك ولا يفرضه؛ استخدم hooks أو الأذونات للقواعد الصارمة.
- استخدم ملفات المستخدم والمشروع والمحلي لنطاقات مختلفة، وأبعد الأسرار.
- راجع الملف بانتظام لإزالة القواعد المتقادمة أو المتعارضة.

## الأسئلة الشائعة

### ما هو CLAUDE.md في Claude Code؟

إنه ملف Markdown يحوي تعليمات يقرأها Claude Code في بداية كل جلسة، فلا تحتاج إلى تكرار قواعد المشروع وأوامره وأعرافه. ويمكن أن يوجد على مستوى المشروع والمستخدم والمحلي والمؤسسة.

### أين أضع ملف CLAUDE.md؟

لملف مشروع مشترك استخدم `./CLAUDE.md` أو `./.claude/CLAUDE.md` في جذر المشروع وارفعه. وللتفضيلات الشخصية عبر المشاريع استخدم `~/.claude/CLAUDE.md`. وللملاحظات الخاصة بمشروع واحد استخدم ملفًا محليًا وأضفه إلى `.gitignore`.

### ما الطول المناسب لملف CLAUDE.md؟

تقترح الوثائق الرسمية البقاء دون نحو 200 سطر لكل ملف، لأن الملفات الأطول تستهلك سياقًا أكبر وقد تضعف الالتزام بالتعليمات. انقل التفاصيل قليلة الحاجة إلى قواعد مقيّدة بمسار أو ملفات مرتبطة.

### هل يتبع Claude ملف CLAUDE.md دائمًا؟

ليس مضمونًا. يُعامل الملف على أنه سياق لا إعدادات مُلزِمة، لذا تعمل التعليمات الملموسة والمختصرة أفضل. وللأفعال التي يجب ألا تحدث أبدًا استخدم الأذونات أو hooks بدل الاعتماد على النص.

### هل يمكن توليد CLAUDE.md تلقائيًا؟

نعم. تشغيل `/init` يجعل Claude يحلل قاعدة الشيفرة ويصوغ ملفًا أوليًا بالأوامر والأعراف التي يجدها. راجع المسودة وعدّلها، لأنه لا يستطيع معرفة قواعد فريقك غير المكتوبة.
