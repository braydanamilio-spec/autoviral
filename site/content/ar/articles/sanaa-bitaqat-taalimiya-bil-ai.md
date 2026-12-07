---
id: ai-flashcards
title: كيف تصنع بطاقات تعليمية وخطة مذاكرة بالذكاء الاصطناعي
seo_title: صنع بطاقات تعليمية وخطة مذاكرة بالذكاء الاصطناعي
description: حوّل ملاحظاتك إلى بطاقات تعليمية مدققة بالذكاء الاصطناعي، وصدّرها إلى Anki، وابنِ خطة مراجعة متباعدة بسكربت Python يعمل دون اتصال.
order: 225
category: workflows
tags: البطاقات التعليمية|المذاكرة|الطلاب
tagkeys: flashcards|study|students
flow: اختر ملاحظاتك>اطلب بطاقات مع اقتباسات>افحص كل بطاقة>استورد>جدول المراجعات
glance: كل بطاقة تحتاج=اقتباسًا من ملاحظاتك|الصيغة=نص مفصول بعلامات tab|الخطة=وزّع المراجعات ثم استرجع
anchors: بطاقات تعليمية بالذكاء الاصطناعي|صانع بطاقات بالذكاء الاصطناعي|خطة مذاكرة بالذكاء الاصطناعي|من الملاحظات إلى بطاقات Anki
sources: Anki Manual: importing text files|https://docs.ankiweb.net/importing/text-files.html;;Anki Manual: background|https://docs.ankiweb.net/background.html;;Dunlosky: Strengthening the Student Toolbox (American Educator)|https://www.aft.org/ae/fall2013/dunlosky;;Gemini Notebook Help: flashcards and quizzes|https://support.google.com/gemininotebook/answer/16958963?hl=en
related: ai-tools-for-students, notebooklm-guide, ai-essay-rules, ai-music-rights, hallucination, ai-summarize-documents
level: مبتدئ
value: سكربت قابل للتشغيل يرفض بطاقات الذكاء الاصطناعي التي لا سند لها في ملاحظاتك، ويصدّر ملفًا نصيًا لـ Anki، ويرتّب جولات المراجعة قبل موعد الاختبار.
format: checklist
opening: question
date: 2027-02-24
publish_at: 2027-02-24T07:00
verified: 2026-12-05
code_test: run
approved: 2026-12-05 owner standing rule 2026-12-04: web articles publish when QA passes; translation reviewed by a separate AI agent (owner decision 2026-12-05 relayed by coordinating session: no native review)
---

هل يستطيع الذكاء الاصطناعي تحويل كومة ملاحظات إلى بطاقات تعليمية يمكن الاعتماد عليها؟ نعم، إن تعاملت مع ناتجه على أنه مسودة. والطريقة المختصرة لـ**صنع بطاقات تعليمية بالذكاء الاصطناعي** هي: أعطه ملاحظاتك وحدها، واطلب حقيقة واحدة لكل بطاقة مع الجملة الحرفية التي تسندها، وارفض كل بطاقة لا توجد جملتها في ملاحظاتك، واقرأ الباقي بنفسك، ثم وزّع مراجعاتك على الأيام قبل الاختبار. الذكاء الاصطناعي يوفر الكتابة. أما التذكر فيبقى عليك.

يقتصر هذا الدليل على البطاقات وتقويم المراجعة. ولمعرفة المسموح في المدرسة والمواضع التي لا ينبغي أن يفكر فيها الذكاء الاصطناعي نيابة عنك، اقرأ أولًا [أدوات الذكاء الاصطناعي للطلاب](@guide:ai-tools-for-students).

## ماذا يقول البحث عن المذاكرة بالبطاقات

البطاقات مفيدة لأنها تجعلك تسترجع الإجابة بدل قراءتها من جديد. في [مقالة في American Educator تلخص مراجعة بحثية](https://www.aft.org/ae/fall2013/dunlosky)، يصنّف John Dunlosky اختبار التدرّب والممارسة الموزعة (توزيع المذاكرة على الوقت) ضمن أنجع الاستراتيجيات، ويذكر أن إعادة القراءة ذات أثر غير ثابت. ويقوم [دليل Anki](https://docs.ankiweb.net/background.html) على الفكرتين نفسيهما ويسميهما الاستدعاء النشط (active recall) والتكرار المتباعد (spaced repetition).

ذلك البحث عن طريقة مذاكرة الناس. وهو ليس عن البطاقات التي يكتبها الذكاء الاصطناعي، ولا يعد بدرجة معينة.

## الخطوة 1: اختر مصدرًا صغيرًا

اختر محاضرة واحدة أو قسمًا واحدًا من فصل. المصدر القصير سهل الفحص، والفحص هو الجزء البطيء. استخدم ملاحظاتك أو مادة يُسمح لك برفعها. واحذف الأسماء وأرقام الطلاب وتفاصيل الآخرين؛ وتغطي ذلك [قائمة الاستخدام الآمن للذكاء الاصطناعي](@res:safety). وتعامل أي موقع مع البيانات الشخصية موصوف في سياسته، كما هو حالنا في [صفحة الخصوصية](@page:privacy).

وإن كان مصدرك ملف PDF طويلًا، فقد يساعدك [تلخيصه بالذكاء الاصطناعي](@guide:ai-summarize-documents) على تحديد الجزء المهم. اصنع البطاقات من النص الأصلي لا من الملخص، حتى لا تتراكم الأخطاء.

## الخطوة 2: اطلب بطاقات يمكنك فحصها

```text
اصنع بطاقات تعليمية من الملاحظات الواقعة بين العلامتين. لا تستخدم أي شيء آخر.
القواعد:
- حقيقة واحدة لكل بطاقة. الإجابة 15 كلمة أو أقل.
- أضف حقلًا ثالثًا: اقتباسًا حرفيًا من الملاحظات يسند الإجابة.
- تجاوز كل ما لا تنص عليه الملاحظات. لا تملأ الفجوات.
- أخرج السطور بالشكل: السؤال | الإجابة | الاقتباس
بداية الملاحظات
(الصق ملاحظاتك)
نهاية الملاحظات
```

الاقتباس هو الجزء المهم. فهو يحوّل سؤال «هل هذا صحيح؟» إلى «هل هذه الجملة في ملاحظاتي، وهل تقول ذلك فعلًا؟». النصف الأول يستطيع السكربت فحصه. والنصف الثاني يحتاج إليك.

والأداة المستندة إلى المصادر طريق آخر. فوفقًا لـ[صفحة المساعدة من Google](https://support.google.com/gemininotebook/answer/16958963?hl=en)، يستطيع Gemini Notebook (المعروف سابقًا بـ NotebookLM) توليد بطاقات من المصادر التي ترفعها، ويتيح ضبط الصعوبة وحذف البطاقات، ويوفر تنزيلًا بصيغة CSV. وقد يُحظر التنزيل لبعض المصادر المقيّدة. انظر [شرح NotebookLM](@guide:notebooklm-guide). والاستناد إلى المصادر يضيّق خطر [المحتوى المختلق](@guide:hallucination)؛ لكنه لا يلغي مراجعتك.

## الخطوة 3: افحص البطاقات وصدّرها وخطط للمراجعات

احفظ هذا باسم `cards.py` وشغّل `python3 cards.py`. يستخدم المكتبة القياسية فقط. والملاحظات وبطاقات المسودة الست **بيانات نموذجية كتبتها بيدي**؛ لم ينتجها أي نموذج. انسخ ردك إلى `DRAFT` على هيئة صفوف (tuples) من السؤال والإجابة والاقتباس.

```python
import csv
import io
from datetime import date, timedelta
from unicodedata import normalize

# Your own study notes. These three lines are sample data.
NOTES = """A token is a piece of text that a model reads and writes.
The context window is the limit on how much a model can handle at once.
An embedding is a list of numbers that represents a piece of text."""

# Hand-written sample of an AI reply: (question, answer, quote). Not model output.
DRAFT = [
    ("What is a token?", "A piece of text a model reads and writes",
     "A token is a piece of text"),
    ("What does the context window limit?", "How much a model can handle at once",
     "limit on how much a model can handle at once"),
    ("What is an embedding?", "A list of numbers representing text",
     "An embedding is a list of numbers"),
    ("How many letters is one token?", "Always four", "one token is four letters"),
    ("What is a token?", "A unit of text", "A token is a piece of text"),
    ("Describe embeddings.", "An embedding is a list of numbers that represents a piece of text and is used for many things such as search",
     "An embedding is a list of numbers"),
]
MAX_ANSWER_WORDS = 15


def fold(s):
    return " ".join(normalize("NFC", s).casefold().split())


def check(cards, notes):
    good, bad, seen = [], [], set()
    for number, card in enumerate(cards, 1):
        question, answer, quote = (part.strip() for part in card)
        if not (question and answer and quote):
            bad.append((number, "empty field"))
        elif fold(quote) not in fold(notes):
            bad.append((number, "quote not in notes"))
        elif fold(question) in seen:
            bad.append((number, "duplicate question"))
        elif len(answer.split()) > MAX_ANSWER_WORDS:
            bad.append((number, "answer too long"))
        else:
            seen.add(fold(question))
            good.append((question, answer))
    return good, bad


def to_anki(cards):
    out = io.StringIO()
    out.write("#separator:tab\n#html:false\n")
    csv.writer(out, delimiter="\t", lineterminator="\n").writerows(cards)
    return out.getvalue()


def plan(topics, start, exam, gaps=(0, 1, 3, 7), per_day=3):
    """Put each review round on the first day with room, before the exam day."""
    days = {start + timedelta(d): [] for d in range((exam - start).days)}
    missed = []
    for topic in topics:
        earliest = start
        for round_number, gap in enumerate(gaps, 1):
            if round_number > 1:
                earliest = previous + timedelta(gap)
            day = earliest
            while day in days and len(days[day]) >= per_day:
                day += timedelta(1)
            if day not in days:
                missed.append((topic, round_number))
                break
            days[day].append(f"{topic} #{round_number}")
            previous = day
    return days, missed


good, bad = check(DRAFT, NOTES)
print("kept:", len(good), "rejected:", bad)
print(to_anki(good), end="")

topics = ["tokens", "context", "embeddings", "prompts"]
days, missed = plan(topics, date(2027, 3, 1), date(2027, 3, 15))
for day, work in days.items():
    if work:
        print(day.isoformat(), ", ".join(work))
print("does not fit:", missed)

assert len(good) == 3 and [n for n, _ in bad] == [4, 5, 6]
assert missed == []
assert all(len(work) <= 3 for work in days.values())
assert plan(topics, date(2027, 3, 1), date(2027, 3, 3))[1]
assert plan(topics, date(2027, 3, 1), date(2027, 3, 1))[0] == {}
```

يطبع السكربت (علامات tab بين السؤال والإجابة تظهر هنا مسافات):

```text
kept: 3 rejected: [(4, 'quote not in notes'), (5, 'duplicate question'), (6, 'answer too long')]
#separator:tab
#html:false
What is a token?    A piece of text a model reads and writes
What does the context window limit? How much a model can handle at once
What is an embedding?   A list of numbers representing text
2027-03-01 tokens #1, context #1, embeddings #1
2027-03-02 tokens #2, context #2, embeddings #2
2027-03-03 prompts #1
2027-03-04 prompts #2
2027-03-05 tokens #3, context #3, embeddings #3
2027-03-07 prompts #3
2027-03-12 tokens #4, context #4, embeddings #4
2027-03-14 prompts #4
does not fit: []
```

تنجو ثلاث بطاقات. البطاقة 4 تستشهد بجملة غير موجودة في الملاحظات. والبطاقة 5 تكرر سؤالًا. والبطاقة 6 تحشر في إجابة واحدة أكثر مما ينبغي.

## ما لا يستطيع السكربت اكتشافه

قد تقتبس البطاقة من ملاحظاتك اقتباسًا دقيقًا وتظل خاطئة. فقد لا يسند الاقتباس الإجابة، وقد يكون السؤال ملتبسًا، أو قد تحتوي ملاحظاتك نفسها على خطأ. اقرأ كل بطاقة بقيت وطبّق هذه القائمة:

- هل يجيب الاقتباس فعلًا عن هذا السؤال؟
- هل هناك إجابة معقولة واحدة فقط؟
- هل ستفهم السؤال بعد شهر دون فتح المحاضرة؟
- هل هي حقيقة واحدة لا قائمة من خمس؟
- هل تطابق الصيغة أو التاريخ أو الاسم كتابك المقرر؟

| بطاقة ضعيفة | المشكلة | بطاقة أفضل |
| --- | --- | --- |
| «حدثني عن التوكنات» | لا إجابة واضحة | «ما هو التوكن؟» |
| «هل التضمين (embedding) قائمة أرقام؟» | يمكن تخمين نعم أو لا | «مم يتكون التضمين؟» |
| «عدّد كل خصائص نافذة السياق» | حقائق كثيرة جدًا | بطاقة لكل خاصية |

## الخطوة 4: الاستيراد إلى تطبيق بطاقات

ناتج السكربت ملف نصي مفصول بعلامات tab مع سطرَي ترويسة. ولكتابته على القرص، احفظ نتيجة `to_anki(good)` بترميز UTF-8، مثلًا `open("cards.txt", "w", encoding="utf-8").write(to_anki(good))`.

يقول [دليل Anki عن استيراد النصوص](https://docs.ankiweb.net/importing/text-files.html) باستخدام ملف نصي عادي بترميز UTF-8، ويوثّق سطور ترويسة مثل `#separator` و`#html` في Anki 2.1.54 وما بعده. ويقول أيضًا إن Anki يستخدم الحقل الأول لإيجاد المكررات، ويحدّث افتراضيًا الملاحظة المطابقة من النوع نفسه. تحقق من خيارات الاستيراد قبل التأكيد، خصوصًا إن كانت لديك مجموعة بطاقات بالفعل.

والورق يصلح أيضًا. اكتب السؤال على وجه والإجابة على الآخر.

## الخطوة 5: ابنِ خطة المذاكرة

تمنح الدالة `plan` كل موضوع أربع جولات. وتأتي كل جولة لاحقة بعد السابقة بيوم على الأقل، ثم 3 أيام، ثم 7 أيام، مع ثلاثة بنود كحد أقصى في اليوم. **هذه الفواصل مثال اخترته أنا، وليست نتيجة بحثية.** غيّرها لتناسب تقويمك. وما تدعمه المصادر أعلاه هو أن تكون المراجعات موزعة وتتضمن الاستدعاء.

وإن كان الاختبار قريبًا جدًا، تسرد الدالة ما لا يتسع بدل إخفائه. ثم قرر: مواضيع أقل، أو جولات أقل، أو بنود أكثر في اليوم. وهي تملأ الأيام بترتيب قائمة مواضيعك، فضع الأصعب أو الأثقل وزنًا أولًا.

وإن كنت تستخدم تطبيقًا له مُجدوِل تكرار متباعد خاص، فدع التطبيق يوقّت البطاقات الفردية. واستخدم التقويم للمادة الجديدة والاختبارات السابقة فقط.

ويمكنك أيضًا أن تطلب من مساعد صياغة الخطة، لكن أعطه حقائق ثم تحقق من الحساب:

```text
تاريخ الاختبار: <التاريخ>. أيام المذاكرة ودقائقها: <القائمة>.
المواضيع مع تقييمي الذاتي من 1 إلى 5: <القائمة>.
صغ خطة تعود إلى كل موضوع في أيام منفصلة وتبدأ بالاستدعاء.
اذكر كل ما لا يتسع. لا تفترض وقتًا إضافيًا.
```

## جلسة تستفيد من البطاقات جيدًا

1. اقرأ السؤال وانطق إجابتك أو اكتبها قبل قلب البطاقة.
2. قيّمها بصدق. «كنت سأعرفها» تُحسب خطأ.
3. عند الخطأ، افتح الملاحظات الأصلية عند الجملة المقتبسة.
4. أعد كتابة البطاقة التي أربكتك بدل حفظ صياغتها.
5. اختم بحل مسألة أو شرح فكرة دون أي بطاقة.

الخطوة الأخيرة مهمة لأن البطاقات تغطي الحقائق الصغيرة. أما المقالات والبراهين وحل المسائل فتحتاج إلى تدريب على شكلها الخاص.

## نظرة أعمق

**Unicode والمسافات.** يطبّع السكربت النص ويتجاهل حالة الأحرف والمسافات المكررة قبل مقارنة الاقتباسات. لكنه سيظل يرفض اقتباسًا تغيرت علامات ترقيمه. وهذا مقصود: انظر إلى الاقتباس بدل تخفيف الفحص.

**البدء بـ `#`.** يقول دليل Anki إن السطور التي تبدأ بـ `#` تُعامل تعليقات. فإن بدأ سؤال بهذا الرمز، فأعد صياغته قبل التصدير.

**الاقتباسات القصيرة.** اقتباس من كلمة واحدة يجتاز الاختبار ولا يثبت إلا القليل. وإن تكرر ذلك، فاشترط طولًا أدنى.

**الاتجاهان.** في المفردات قد تريد من المصطلح إلى التعريف ومن التعريف إلى المصطلح. أضف الأزواج المعكوسة بعد الفحص، وتأكد أن لكل سؤال معكوس إجابة واحدة ما زالت.

**احتفظ بوسم المصدر.** أضف الفصل أو الصفحة إلى كل بطاقة لتجد المقطع لاحقًا.

**قواعد المقرر.** تقيّد بعض المقررات رفع مادة المحاضرات إلى الخدمات الإلكترونية. اسأل قبل الرفع، وانظر [إفصاح محتوى الذكاء الاصطناعي](@page:ai) في هذا الموقع لمعرفة كيف نوسم استخدامنا نحن.

## أهم الخلاصات

- أعطِ الذكاء الاصطناعي ملاحظاتك فقط واطلب اقتباسًا داعمًا في كل بطاقة.
- ارفض البطاقات بلا سند بالسكربت، ثم اقرأ الباقي بنفسك.
- أبقِ حقيقة واحدة في كل بطاقة بإجابة واضحة واحدة.
- وزّع المراجعات على عدة أيام وأجب قبل أن تنظر.
- عامل فواصل المراجعة على أنها قابلة للتعديل لا قاعدة.

## الأسئلة الشائعة

### هل البطاقات التي يصنعها الذكاء الاصطناعي دقيقة؟

ليس تلقائيًا. قد تحرّف المصدر أو تضيف أشياء لم يقلها قط. فحص الاقتباس يكشف غياب المصدر، وقراءتك تكشف الخطأ.

### كم بطاقة ينبغي أن أصنع؟

لا يوجد عدد عام. اصنع بقدر ما تستطيع فحصه ومراجعته فعلًا. واحذف البطاقات التي تختبر تفاصيل لا يحتاجها مقررك.

### هل أحتاج إلى Anki؟

لا. أي تطبيق بطاقات أو جدول بيانات أو ورق يفي بالغرض. والملف النصي هنا يتبع صيغة الاستيراد الموثقة في Anki.

### هل يستطيع الذكاء الاصطناعي تخطيط مراجعتي كلها؟

يستطيع صياغة مسودة. أنت تعرف ساعاتك الحقيقية ومواضيعك الضعيفة، فعدّلها، وأعد العمل عليها بعد كل اختبار تدريبي.

التالي: خذ عشر جمل من أحدث ملاحظاتك واصنع خمس بطاقات. وإن أردت ورقة قابلة للطباعة أيضًا، فإن [صانع خطط الدروس وأوراق العمل](/ar/apps/worksheet-maker/) يتيح لك كتابة أسئلتك المدققة في مستند.
