---
id: ai-interview-practice
title: تدرّب على مقابلة العمل مع الذكاء الاصطناعي: مشروع مصغّر
seo_title: تدرّب على مقابلة العمل بالذكاء الاصطناعي
description: تمرّن على مقابلة العمل مع الذكاء الاصطناعي: ابنِ بنك قصص، وأجرِ محاكاة بسؤال واحد كل مرة، وافحص إجاباتك بسكربت Python صغير دون اتصال.
order: 233
category: workflows
tags: التدرب على المقابلة|مقابلة تجريبية|البحث عن عمل
tagkeys: interview-practice|mock-interview|job-search
flow: اقرأ إعلان الوظيفة>اكتب قصصًا حقيقية>أجرِ محاكاة>افحص الإجابات>كرّر بصوت عالٍ
glance: الوقت=نحو أمسية واحدة|تحتاج=إعلان وظيفة و4 قصص حقيقية|الخطر=إجابات محفوظة أو مختلقة
anchors: التدرب على مقابلة العمل بالذكاء الاصطناعي|مقابلة تجريبية بالذكاء الاصطناعي|برومبت التدرب على المقابلة|التدرب على طريقة STAR
sources: National Careers Service: the STAR method|https://nationalcareers.service.gov.uk/careers-advice/interview-advice/the-star-method;;MIT CAPD: STAR method for behavioral interviews|https://capd.mit.edu/resources/the-star-method-for-behavioral-interviews;;Anthropic: prompting best practices|https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices;;OpenAI Help: data controls FAQ|https://help.openai.com/en/articles/7730893-data-controls-faq
related: ai-resume-builder, prompts, hallucination, ai-privacy-checklist
level: مبتدئ
value: برومبت محاوِر تجريبي قابل للنسخ وفاحص قابل للتشغيل دون اتصال يرصد أجزاء STAR الناقصة والإجابات التي كلها "we" والأرقام التي لا تستطيع إثباتها.
format: mini-project
opening: generic-you-situation
date: 2027-03-04
publish_at: 2027-03-04T07:00
verified: 2026-12-05
code_test: run
approved: 2026-12-05 owner standing rule 2026-12-04: web articles publish when QA passes; translation reviewed by a separate AI agent (owner decision 2026-12-05 relayed by coordinating session: no native review)
---

لديك مقابلة بعد أيام، ولا أحد متفرغ للتمرن معه، ولديك إحساس بأن إجاباتك ستخرج بترتيب خاطئ. يمكنك أن **تتدرب على مقابلة العمل مع الذكاء الاصطناعي** هكذا: أعطه إعلان الوظيفة، واطلب منه أن يمثل المحاوِر ويطرح سؤالًا واحدًا في كل مرة، وأجب بصوت عالٍ، ثم فقط بعد ذلك اطلب الملاحظات. استخدم قصصًا حقيقية فقط. الذكاء الاصطناعي شريك تمرين، لا حَكَم على ما إذا كنت ستُوظَّف.

يستغرق هذا المشروع المصغر نحو أمسية. وفي نهايته يكون لديك بنك قصص صغير، ونص واحد لمقابلة تجريبية، وسكربت يفحص إجاباتك المكتوبة.

## ما الذي ستبنيه

| القطعة | ما هي | تكتمل حين |
| --- | --- | --- |
| قائمة الأسئلة | أسئلة مستخرجة من إعلان الوظيفة | يرتبط كل سؤال بمتطلَّب |
| بنك القصص | أربعة أمثلة حقيقية من حياتك | لكل منها أربعة أجزاء قصيرة |
| جلسة المحاكاة | محادثة تطرح سؤالًا واحدًا كل مرة | أجبت عن خمسة بصوت عالٍ |
| الفاحص | سكربت Python يعمل دون اتصال | عولجت كل إشارة أو فُسّرت |

سيرتك الذاتية عمل منفصل. إن كانت ما زالت تحتاج إلى عمل، فأنجزه أولًا بدليل [تحرير السيرة الذاتية بالذكاء الاصطناعي بصدق](@guide:ai-resume-builder). هنا نتدرب فقط على الحديث عما هو صحيح أصلًا.

## الخطوة 1: حوّل إعلان الوظيفة إلى أسئلة

انسخ إعلان الوظيفة إلى محادثة جديدة مع هذا الطلب:

```text
هذا إعلان وظيفة. اسرد المهارات الخمس التي يطلبها بأوضح صورة.
لكل منها، اقتبس الكلمات من الإعلان، ثم أعط سؤال مقابلة واحدًا
يختبرها. لا تختلق متطلبات.
```

تحقق بنفسك من الاقتباسات مقابل الإعلان. قد يضيف النموذج متطلبًا يبدو مألوفًا لكنه غير موجود، وهو أحد أشكال [هلوسة الذكاء الاصطناعي](@guide:hallucination). وأضف الأسئلة البسيطة أيضًا: لماذا هذه الوظيفة، ولماذا تغادر عملك أو لديك وقت فراغ، وما الذي تود أن تسألهم.

## الخطوة 2: اكتب بنك قصص قبل المحادثة

كثير من أسئلة المقابلات تطلب مثالًا. ومن البنى الشائعة STAR. تصفها [National Careers Service](https://nationalcareers.service.gov.uk/careers-advice/interview-advice/the-star-method) هكذا:

- **Situation (الموقف):** السياق الذي واجهته.
- **Task (المهمة):** ما كنت مسؤولًا عنه.
- **Action (الإجراء):** الخطوات المحددة التي اتخذتها.
- **Result (النتيجة):** ما حدث وما تعلمته.

وتقترح الصفحة نفسها مطابقة الأمثلة مع الوصف الوظيفي والاستعانة بالعمل أو المنزل أو التطوع. ويقترح [مكتب المسار المهني في MIT](https://capd.mit.edu/resources/the-star-method-for-behavioral-interviews) إعداد ثلاث إلى خمس قصص قابلة للتكييف. كما يقترح تخصيص معظم الإجابة لإجراءاتك، بنحو 60 في المئة كدليل، وقول "أنا" عن دورك أنت.

اكتب كل قصة في أربع ملاحظات قصيرة، لا نصًا كاملًا. إن لم يكن لديك عمل مدفوع، فاستخدم مشروعًا دراسيًا أو ناديًا أو مسؤولية عائلية. وإن لم يكن للنتيجة رقم، فقل بالكلمات ما الذي تغير. لا تختلق رقمًا أبدًا.

## الخطوة 3: أجرِ المقابلة التجريبية

الصق هذا في محادثة جديدة، ثم أضف إعلان الوظيفة وملاحظاتك:

```text
مثّل دور محاوِر للوظيفة المعلنة أدناه.
القواعد:
1. اطرح سؤالًا واحدًا، ثم توقف وانتظر إجابتي.
2. بعد إجابتي، اطرح سؤال متابعة واحدًا يفحص نقطة ضعف.
3. لا تمدح ولا تُعِد الصياغة ولا تقيّم حتى أكتب FEEDBACK.
4. لا تضف أبدًا حقائق إلى خبرتي.
5. بعد خمسة أسئلة، قدّم الملاحظات: اقتبس كلماتي،
   وسمّ ما كان غير واضح، واسأل عما ينقص.
إعلان الوظيفة: [الصق]
ملاحظات قصصي: [الصق بعد حذف الأسماء]
```

إعطاء دور وتعليمات واضحة ومحددة يتبع [نصائح Anthropic لكتابة البرومبت](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices)، والفكرة تنتقل إلى مساعدين آخرين. يمكن لأي مساعد محادثة أن يحاول. وإن ظل يطرح ثلاثة أسئلة دفعة واحدة، فكرر القاعدة 1. ولفهم لماذا تغيّر الصياغة السلوك، راجع [كيف تكتب برومبتًا أفضل](@guide:prompts).

أجب بصوت عالٍ مع مؤقت، ثم اكتب أو أملِ ما قلته تقريبًا. قراءة إجابة مصقولة من الشاشة تدرّب المهارة الخطأ. يفيد الوضع الصوتي إن كان في أداتك، لكن افحص إعدادات خصوصيته على حدة.

## الخطوة 4: افحص إجاباتك دون اتصال

لا يستطيع السكربت أن يحكم إن كانت القصة مقنعة. لكنه يلتقط ثغرات آلية دون أن يرسل شيئًا إلى أي مكان. احفظ هذا باسم `interview_check.py` وشغّل `python3 interview_check.py`. القصة النموذجية **مختلقة لعرض الكود**. استبدلها بقصتك. ملاحظة: هذا السكربت لا يعدّ إلا النص المكتوب بالأحرف الإنجليزية.

```python
import re

PARTS = ("situation", "task", "action", "result")


def words(text):
    return re.findall(r"[a-z0-9']+", text.lower())


def check(story, facts, max_seconds=120, words_per_minute=130):
    """Return a list of things to look at. An empty list is not a pass mark."""
    flags = []
    for part in PARTS:
        if not story.get(part, "").strip():
            flags.append("missing " + part)
    text = " ".join(story.get(p, "") for p in PARTS)
    total = len(words(text))
    seconds = round(total * 60 / words_per_minute)
    if seconds > max_seconds:
        flags.append(f"too long: about {seconds} s")
    if total and len(words(story.get("action", ""))) / total < 0.4:
        flags.append("action part is thin")
    # "I'm" and "we've" count as "i" and "we", with straight or curly apostrophes
    action = [w.split("'")[0] for w in words(story.get("action", "").replace("\u2019", "'"))]
    if action.count("we") > action.count("i"):
        flags.append("more 'we' than 'I' in action")
    for number in re.findall(r"\d+(?:[.,]\d+)?", text):
        if number not in facts:
            flags.append("unconfirmed number: " + number)
    return flags


draft = {
    "situation": "Our club's sign-up sheet was on paper and names got lost before events.",
    "task": "I was asked to sort out sign-ups.",
    "action": "We made a form. We told people.",
    "result": "Complaints fell by 90 percent.",
}
revised = {
    "situation": "Our club's sign-up sheet was on paper and names got lost.",
    "task": "I had to fix sign-ups before the next event.",
    "action": ("I asked two organisers what information they needed. I built an online form, "
               "tested it with three members, removed a confusing question, and I wrote "
               "a short note explaining how to use it."),
    "result": "At the next event the organisers had one list. I learned to test before announcing.",
}
confirmed = set()  # numbers you can prove, as strings

for name, story in (("draft", draft), ("revised", revised)):
    print(name, check(story, confirmed))

assert "unconfirmed number: 90" in check(draft, confirmed)
assert "action part is thin" in check(draft, confirmed)
assert check(revised, confirmed) == []
assert check({}, set())[:4] == ["missing " + p for p in PARTS]
```

وهذا ما يطبعه:

```text
draft ['action part is thin', "more 'we' than 'I' in action", 'unconfirmed number: 90']
revised []
```

سرعة الكلام 130 كلمة في الدقيقة وحد الدقيقتين افتراضان لهذا التمرين، لا معياران. وقّت نفسك مرة وغيّرهما. وخط الـ 40 في المئة أرخى عمدًا من دليل MIT، فلا يشير إلا إلى أجزاء الإجراء الضعيفة بوضوح.

## الخطوة 5: اطلب ملاحظات يمكنك الاستفادة منها

اكتب FEEDBACK، ثم ألحّ على التفاصيل:

```text
لكل إجابة من إجاباتي: اقتبس جملة واحدة غير واضحة،
وقل أي جزء من السؤال لم أجب عنه، واسألني
سؤالًا واحدًا تجعل إجابته ردي أقوى.
لا تكتب إجابة نموذجية.
```

طلب الأسئلة بدل الإجابة النموذجية يُبقي الكلمات لك. وإن أعاد المساعد الكتابة مع ذلك، فقارن سطرًا بسطر واحذف كل ادعاء لم تعطه إياه.

تعامل مع التعليقات على النبرة أو الثقة بحذر. فالمحادثة النصية لم تسمع صوتك. سجّل نفسك على هاتفك واستمع مرة إلى السرعة وكلمات الحشو والنهايات التي تتلاشى.

## الخطوة 6: كرّر بصيغة أصعب

أجرِ جولة ثانية مع تغييرات:

1. أبعد ملاحظاتك عن ناظرك.
2. اطلب من الذكاء الاصطناعي خلط ترتيب الأسئلة.
3. اطلب سؤالًا واحدًا عن خطأ ارتكبته.
4. اطلب سؤالًا لا تستطيع إجابته، وتدرب على قول ذلك بصدق.
5. اختم بطرح سؤاليك أنت عن الوظيفة.

لعبارة "لا أعرف" ينجح نمط بسيط: قل ما لا تعرفه، وما تعرفه مما هو قريب منه، وكيف ستكتشف الجواب.

## احمِ خصوصيتك

احذف عنوانك ورقم هاتفك وأرقام هويتك وأسماء الآخرين قبل اللصق. واترك أي شيء يعده صاحب عملك الحالي أو السابق سريًا. في ChatGPT، تصف [صفحة التحكم بالبيانات من OpenAI](https://help.openai.com/en/articles/7730893-data-controls-faq) إعدادًا لإيقاف استخدام المحادثات الجديدة في التدريب، وخيار المحادثة المؤقتة. وتختلف الأدوات الأخرى، فافحص كلًا منها. وتغطي [قائمة إعدادات الخصوصية](@guide:ai-privacy-checklist) و[قائمة الاستخدام الآمن للذكاء الاصطناعي](@res:safety) الباقي.

## نظرة أعمق

**اطلب محاورًا متشككًا.** قد يقبل النموذج الودود الإجابات المبهمة. قل له أن يسأل "ماذا فعلت بالضبط؟" كلما كان الإجراء غير واضح.

**قارن جلستين.** استخدم الأسئلة الخمسة نفسها بفارق يوم. ودوّن أسئلة المتابعة التي ما زالت توقعك.

**تدرّب على لغة المقابلة.** إن كانت ستجري بلغة ثانية، فأجب بتلك اللغة واطلب التصحيح بعد الجولة لا أثناءها.

**اعرف الحدود.** لا يعرف الذكاء الاصطناعي كيف يقيّم صاحب العمل هذا، وقد تكون المعلومات العامة التي يذكرها عن الشركة قديمة أو خاطئة. تحقق منها في صفحات الشركة نفسها. ويمكن لصديق أو مرشد أو مستشار مهني أن يلاحظ ما لا تلاحظه المحادثة.

## أهم النقاط

- اكتب قصصًا حقيقية أولًا، ثم دع الذكاء الاصطناعي يستجوبها.
- سؤال واحد كل مرة، تجيب عنه بصوت عالٍ، والملاحظات بعد ذلك.
- احذف الأرقام التي لا تستطيع إثباتها.
- توقف قبل أن تبدو إجاباتك محفوظة.

إن كشفت المحاكاة فجوة في مهارة، فخطط لها بـ[خارطة تعلّم 30 يومًا](@guide:ai-learning-roadmap). ولمزيد من أشكال البرومبت القابلة لإعادة الاستخدام، راجع [ورقة قوالب البرومبت](@res:prompts).

## الأسئلة الشائعة

### هل يستطيع الذكاء الاصطناعي إخباري إن كنت سأنجح في المقابلة؟

لا. فهو لا يعرف المرشحين الآخرين ولا كيف يقرر صاحب العمل. استخدمه لإيجاد الإجابات غير الواضحة.

### هل التدرب مع الذكاء الاصطناعي غش؟

التمرن مسبقًا استعداد. أما استخدام مساعدة خفية أثناء مقابلة حية فأمر مختلف، فاتبع قواعد صاحب العمل.

### هل عليّ حفظ أفضل إجابة؟

لا. تنصح National Careers Service بالتحدث بشكل طبيعي، وتنصح MIT بعدم الاعتماد على نصوص محفوظة. تذكّر النقاط لا الجمل.

### ماذا لو كانت خبرتي العملية قليلة؟

استخدم أمثلة حقيقية من الدراسة أو التطوع أو المنزل، وقل بوضوح من أين جاءت.
