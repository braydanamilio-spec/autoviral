---
id: ai-translation
title: ترجمة المستندات بالذكاء الاصطناعي بمصطلحات ثابتة
description: ثبّت مسرد المصطلحات أولًا، وترجم على أقسام مع إرفاقه، ثم افحص المصطلحات والأرقام بالكود. يتضمن فاحصًا يعمل دون اتصال.
order: 222
category: workflows
tags: الترجمة بالذكاء الاصطناعي|مسرد المصطلحات|المستندات
tagkeys: ai-translation|glossary|documents
flow: استخرج النص>اتفق على المسرد>ترجم قسمًا قسمًا>افحص بالكود>مراجعة بشرية
glance: الأداة الأساسية=مسرد معتمد|الفحص=المصطلحات والأرقام والعناصر النائبة|لا يزال مطلوبًا=قارئ باللغة الهدف
anchors: ترجمة المستندات بالذكاء الاصطناعي|مسرد ترجمة AI|ترجمة بمصطلحات متسقة|ترجمة الملفات بالذكاء الاصطناعي
sources: DeepL API: glossaries|https://developers.deepl.com/api-reference/multilingual-glossaries;;Google Cloud Translation: glossaries|https://docs.cloud.google.com/translate/docs/advanced/glossary;;Claude: prompting best practices|https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices;;Python: unicodedata|https://docs.python.org/3/library/unicodedata.html
related: prompts, ai-summarize-documents, hallucination, safety
level: مبتدئ
value: روتين يبدأ بالمسرد وفاحص مختبَر من المكتبة القياسية يعالج المصطلحات المتداخلة ويبلغ عن المصطلحات المفقودة والأرقام المتغيرة والعناصر النائبة الضائعة.
format: mistakes
opening: mistake
date: 2027-02-16
publish_at: 2027-02-16T07:00
verified: 2026-12-05
code_test: run
approved: 2026-12-05 owner standing rule 2026-12-04: web articles publish when QA passes; translation reviewed by a separate AI agent (owner decision 2026-12-05 relayed by coordinating session: no native review)
---
الخطأ الأشيع هو لصق مستند طويل في نافذة محادثة وطلب ترجمته دون قائمة كلمات. لـ**ترجمة المستندات بالذكاء الاصطناعي** مع ثبات المصطلحات، افعل أربعة أشياء: اتفق على مسرد قبل البدء، وأرسل المسرد المعني مع كل قسم، وافحص المخرجات بالكود بحثًا عن المصطلحات والأرقام، واجعل شخصًا يقرأ اللغة الهدف يراجعها. المسرد هو الجزء الذي يتخطاه الناس، وهو الجزء الذي يمنع ظهور ميزة منتج واحدة بثلاثة أسماء.

## الخطأ 1: البدء دون مسرد

يختار النموذج كلمة معقولة في كل مرة. والمعقول ليس هو نفسه المتطابق، خاصة حين يُترجم المستند على عدة طلبات. دوّن المصطلحات التي يجب ألا تتغير:

- أسماء المنتج والميزات والقوائم، بما فيها ما يبقى بلغته الأصلية؛
- المسميات الوظيفية والأدوار، مثل "owner" مقابل "administrator"؛
- الكلمات القانونية أو الطبية أو التقنية التي لها مقابل متفق عليه في مؤسستك؛
- الكلمات الملتبسة، مع المعنى الذي تقصده.

يكفي عمودان: المصطلح المصدر والمصطلح الهدف. احفظ الملف بصيغة CSV ليقرأه الناس والبرامج. يمكنك أن تطلب من النموذج اقتراح مصطلحات مرشحة من المصدر، لكن على شخص يعرف المجال أن يعتمد كل سطر. المدخل الخاطئ في المسرد يتكرر بأمانة في كل مكان.

| المصطلح المصدر | الفرنسية المعتمدة | ملاحظة |
| --- | --- | --- |
| workspace | espace de travail | المساحة المشتركة، لا المكتب |
| billing account | compte de facturation | لا تختصره إلى "compte" |
| workspace owner | propriétaire de l'espace de travail | دور بصلاحيات إضافية |

## الخطأ 2: إرسال طلب ضخم واحد، أو جمل معزولة

الطلب الضخم الواحد صعب الفحص وقد يصطدم بحد المخرجات؛ انظر [التوكنات في الذكاء الاصطناعي](@guide:tokens) و[نافذة السياق](@guide:context). والجمل المفردة تفقد السياق الذي يحدد معنى "it" أو "charge". قسّم حسب العنوان أو القسم، وأبقِ فواصل الفقرات، ورقّم الملفات.

برومبت يمكنك تكييفه:

```text
<glossary>
workspace => espace de travail
billing account => compte de facturation
</glossary>
<document>
[one section of the source]
</document>
Translate the document into French for business customers.
Use the glossary target for every source term, adjusting only grammar such as agreement.
Keep paragraph breaks, numbers, dates and text in {curly braces} unchanged in meaning.
If a sentence is ambiguous or a term is missing from the glossary, list it after the translation.
```

يوصي [دليل Anthropic لكتابة البرومبت](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices) بوسوم على طريقة XML لفصل التعليمات عن المدخلات، ووضع المستندات الطويلة قرب الأعلى، وشرح السبب وراء التعليمة. المزيد في [إصلاح برومبت ضعيف](@guide:prompts). وإذا كنت تستدعي نموذجًا عبر API، فضع القواعد الثابتة في [برومبت النظام (system prompt)](@guide:system-prompts).

## الخطأ 3: افتراض أن مسرد الأداة يعمل كما تظن

خدمات الترجمة المتخصصة فيها ميزات مسرد، ولها قواعد تستحق القراءة أولًا. كانت هذه النقاط في الصفحات الرسمية بتاريخ 2026-12-05.

| الخدمة | ما تقوله صفحتها |
| --- | --- |
| [DeepL API](https://developers.deepl.com/api-reference/multilingual-glossaries) | يضم المسرد قواميس، واحدًا لكل زوج لغوي، ويُختار بـ`glossary_id`. ترجمة المستندات مع مسرد تتطلب `source_lang`. الحجم الأقصى 10 MiB؛ والتايلندية غير مدعومة في المسارد. |
| [Google Cloud Translation](https://docs.cloud.google.com/translate/docs/advanced/glossary) | المطابقة حساسة لحالة الأحرف افتراضيًا ويمكن إيقاف ذلك. مسرد CSV أو TSV أحادي الاتجاه له عمودان بلا صف عناوين. تُتجاهل المصطلحات الأطول من 1024 بايت، وتُتجاهل كلمات توقف معينة. |

هذه واجهات للمطورين. قد يقدم تطبيق أو موقع للمستهلكين من الشركة نفسها ميزات مختلفة، فراجع صفحة المساعدة للمنتج الذي تستخدمه فعلًا. الخطط والأسعار واللغات المدعومة تتغير.

## الخطأ 4: الفحص بالقراءة وحدها

الترجمة السلسة قد تُسقط جملة، أو تحول 30 يومًا إلى 60، أو تبدل اسم دور. السكربت لا يحكم على الأسلوب، لكنه يقارن ما يمكن عده. يحتاج السكربت أدناه إلى Python 3.9 أو أحدث فقط، بلا شبكة ولا مفتاح. وهو:

1. يحمّل مسردًا من عمودين ويرفض التكرار أو الخلايا الفارغة؛
2. يعد المصطلحات الأطول أولًا، كي لا يُعد "workspace" داخل "workspace owner" مرتين؛
3. يقارن الأرقام و`{placeholders}`؛
4. يفحص فقرة فقرة، بعد التأكد من تطابق عدد الفقرات.

يُوحَّد النص أولًا، لأن الحرف ذا العلامة قد يُخزَّن محرفًا واحدًا أو حرفًا مع علامة؛ وتشرح [صفحة unicodedata في Python](https://docs.python.org/3/library/unicodedata.html) صيغة NFC المستخدمة هنا.

```python
import csv, io, re, unicodedata
from collections import Counter

def norm(text):
    return unicodedata.normalize("NFC", text).casefold()

def load_glossary(csv_text):
    terms = {}
    for row in csv.reader(io.StringIO(csv_text.lstrip("\ufeff")), strict=True):
        if not row:
            continue
        if len(row) != 2 or not row[0].strip() or not row[1].strip():
            raise ValueError(f"bad glossary row: {row}")
        source, target = norm(row[0].strip()), row[1].strip()
        if source in terms:
            raise ValueError(f"term listed twice: {row[0]}")
        terms[source] = target
    return terms

def find(term, text):
    pattern = r"(?<!\w)" + re.escape(norm(term)) + r"(?!\w)"
    return [m.span() for m in re.finditer(pattern, text)]

def count_terms(terms, text):
    """Count longest terms first, so a short term inside a long one is not counted again."""
    text, counts = norm(text), {}
    for term in sorted(terms, key=lambda t: len(norm(t)), reverse=True):
        spans = find(term, text)
        counts[term] = len(spans)
        for start, end in reversed(spans):
            text = text[:start] + "|" * (end - start) + text[end:]
    return counts

def numbers(text):
    return Counter(re.sub(r"[.,]", "", n) for n in re.findall(r"[0-9]+(?:[.,][0-9]+)*", text))

def check(glossary, source, target):
    problems = []
    if not target.strip():
        return ["empty translation"]
    wanted = count_terms(glossary, source)
    found = count_terms({norm(v) for v in glossary.values()}, target)
    need = Counter()
    for term, n in wanted.items():
        need[norm(glossary[term])] += n
    for translated, n in need.items():
        if found[translated] < n:
            problems.append(f"term '{translated}': expected {n}, found {found[translated]}")
    if numbers(source) != numbers(target):
        problems.append("numbers differ")
    if Counter(re.findall(r"\{[^{}]*\}", source)) != Counter(re.findall(r"\{[^{}]*\}", target)):
        problems.append("placeholders differ")
    return problems

def check_document(glossary, source_doc, target_doc):
    split = lambda doc: [p.strip() for p in re.split(r"\n\s*\n", doc) if p.strip()]
    source, target = split(source_doc), split(target_doc)
    if not source:
        return ["empty source"]
    if len(source) != len(target):
        return [f"paragraph count: source {len(source)}, translation {len(target)}"]
    return [f"paragraph {i}: {p}" for i, (s, t) in enumerate(zip(source, target), 1) for p in check(glossary, s, t)]

GLOSSARY = """workspace,espace de travail
billing account,compte de facturation
workspace owner,propriétaire de l'espace de travail"""
SOURCE = """Each workspace has one billing account.

The workspace owner can export {count} invoices within 30 days."""
GOOD = """Chaque espace de travail dispose d'un compte de facturation.

Le propriétaire de l'espace de travail peut exporter {count} factures sous 30 jours."""
BAD = """Chaque espace de travail dispose d'un compte client.

L'administrateur peut exporter {count} factures sous 60 jours."""

terms = load_glossary(GLOSSARY)
print("good:", check_document(terms, SOURCE, GOOD))
for line in check_document(terms, SOURCE, BAD):
    print("bad:", line)
assert check_document(terms, SOURCE, GOOD) == []
assert len(check_document(terms, SOURCE, BAD)) == 3

```

احفظه باسم `check_terms.py` وشغّل `python3 check_terms.py`. مخرجات التشغيل بتاريخ 2026-12-05:

```text
good: []
bad: paragraph 1: term 'compte de facturation': expected 1, found 0
bad: paragraph 2: term 'propriétaire de l'espace de travail': expected 1, found 0
bad: paragraph 2: numbers differ
```

لاستخدامه على ملفاتك، استبدل السلاسل النصية الثلاث التجريبية بمحتوى مسردك وقسم المصدر وقسم الترجمة، واحذف سطري `assert` اللذين يختبران العينة فقط.

### ما لا يلتقطه السكربت

يطابق أشكال الكلمات بدقة. فصيغ الجمع والإعراب وغيرها من التصريفات ستُبلَّغ مفقودة حتى لو كانت صحيحة، فإما أن تدرج الأشكال المتوقعة وإما أن تعامل التقرير على أنه قائمة للفحص. ولا يعمل مع اللغات المكتوبة دون مسافات بين الكلمات، مثل اليابانية أو الصينية أو التايلندية. مقارنة الأرقام تتجاهل النقاط والفواصل كي يتطابق 1,000.5 و1.000,5، ويعني ذلك أيضًا أن 1.5 و15 يبدوان متماثلين. الأرقام المكتوبة بالكلمات والوحدات المحولة والتواريخ المعاد تنسيقها تحتاج إلى إنسان.

## الخطأ 5: تخطي المراجعة البشرية وسؤال الخصوصية

اطلب من المراجع النظر في المواضع التي تكون أخطاؤها أغلى: النفي، والمبالغ، والمواعيد النهائية، والالتزامات ("may" مقابل "must")، والأسماء والعناوين. وقد يكشف طلب الترجمة العكسية من النموذج "لا" مفقودة، لكن ترجمة عكسية تُقرأ جيدًا لا تثبت أن الترجمة صحيحة. وقد تضيف النماذج محتوى أو تلمّعه، وهي المشكلة الموصوفة في [هلوسة الذكاء الاصطناعي](@guide:hallucination). وتفيد في هذه المرحلة [قائمة التحقق من الإجابات](@res:hallucination).

قبل رفع أي شيء، اسأل هل يجوز أن يغادر المستند مؤسستك. العقود وملفات الموارد البشرية ومعلومات المرضى كثيرًا ما لا يجوز. انظر [استخدام الذكاء الاصطناعي بأمان](@guide:safety) وأبقِ [قائمة الاستخدام الآمن](@res:safety) قريبة.

إذا كان مصدرك مسحًا ضوئيًا، [فحوّل الصورة إلى نص](@guide:ocr-text) ودقق ذلك النص أولًا. وإن كنت تحتاج الخلاصة لا الترجمة، [فتلخيص المستند](@guide:ai-summarize-documents) مهمة مختلفة وأصغر.

## نظرة أعمق: الحفاظ على الاتساق عبر الإصدارات

عامل المسرد كأنه كود مصدري. امنحه رقم إصدار، وسجّل من اعتمد كل تغيير، واحفظ أي إصدار استُخدم لكل ملف مترجم. وحين يُنقَّح المستند المصدر، ترجم الأقسام المتغيرة فقط، لكن شغّل الفاحص على المستند كله كي تُقارن الأقسام القديمة بالمسرد الجديد.

مع الملفات الكثيرة، أرسل فقط أسطر المسرد التي يظهر مصطلحها المصدر في القسم الحالي. يبقي هذا الطلبات قصيرة ويسهّل على المراجع معرفة القواعد المطبقة. احتفظ بزوج ترجمة معتمد لبضع فقرات صعبة وأعد تشغيلها حين تغير النموذج أو البرومبت، بالطريقة الموصوفة في [اختبار إجابات الذكاء الاصطناعي](@guide:llm-eval).

متى لا يكفي هذا النهج: للترجمات المعتمدة أو المحلَّفة أو الخاضعة للتنظيم متطلباتها الخاصة، ومسودة الذكاء الاصطناعي لا تستوفيها وحدها. اسأل الجهة المستلمة عما تقبله.

## الأسئلة الشائعة

### هل يستطيع الذكاء الاصطناعي ترجمة ملف PDF كامل مع الحفاظ على التنسيق؟

تترجم بعض الخدمات ملفات المستندات مباشرة، لكن النتائج تعتمد على الصيغة والمنتج. افحص بضع صفحات فيها جداول وحواشٍ ورؤوس قبل الاعتماد عليها، وقارن الأرقام بالأصل.

### ما الحجم المناسب لمسردي؟

ابدأ بالمصطلحات التي يسبب تغيرها التباسًا حقيقيًا. قائمة قصيرة معتمدة يعتني بها الناس أنفع من قائمة طويلة لم يفحصها أحد.

### لماذا يتجاهل النموذج مصطلحًا في المسرد؟

قد يكون المسرد مدفونًا في برومبت طويل، أو يظهر المصطلح بصيغة نحوية أخرى، أو يتعارض مدخلان. أرسل مدخلات أقل وذات صلة، وصرّح بأنها إلزامية، وافحص المخرجات بالكود.

### أيهما أفضل: روبوت محادثة عام أم خدمة ترجمة؟

يعتمد على الزوج اللغوي والنص. ترجم الصفحة الممثلة نفسها بكليهما، ثم اطلب من قارئ للغة الهدف المقارنة دون أن يعرف أيهما أيهما.
