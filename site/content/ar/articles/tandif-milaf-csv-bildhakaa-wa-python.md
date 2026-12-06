---
id: clean-csv
title: نظّف ملف CSV فوضويًا بالذكاء الاصطناعي وPython
description: دع الذكاء الاصطناعي يقترح قواعد التنظيف ودع Python يطبّقها. سكربت من المكتبة القياسية يُظهر الصفوف المرفوضة ويحصي كل سجل.
order: 223
category: workflows
tags: ملفات CSV|تنظيف البيانات|لغة Python
tagkeys: csv|data-cleaning|python
flow: انسخ الملف الخام>خذ عينة بأمان>الذكاء الاصطناعي يقترح القواعد>Python يطبّقها>طابق الأعداد
glance: دور الذكاء الاصطناعي=اقتراح القواعد|دور Python=تطبيقها بالطريقة نفسها كل مرة|ممنوع أبدًا=الحذف أو التخمين بصمت
anchors: تنظيف ملف CSV|تنظيف CSV باستخدام Python|تنظيف البيانات بالذكاء الاصطناعي|سكربت تنظيف CSV
sources: Python: csv module|https://docs.python.org/3/library/csv.html;;RFC 4180: CSV format|https://www.rfc-editor.org/rfc/rfc4180;;Python: utf-8-sig codec|https://docs.python.org/3/library/codecs.html#module-encodings.utf_8_sig;;OWASP: CSV injection|https://community.owasp.org/attacks/CSV_Injection;;Python: unicodedata|https://docs.python.org/3/library/unicodedata.html
related: ai-for-excel, structured-output, faq-chatbot, prompts, safety
level: متوسط
value: أداة تنظيف مختبَرة من المكتبة القياسية بقواعد صريحة للتواريخ والفاصلة العشرية، وتقرير بالصفوف المرفوضة، ومطابقة للسجلات، وحماية من صيغ جداول البيانات.
format: mini-project
opening: answer-first
date: 2027-02-17
publish_at: 2027-02-17T07:00
verified: 2026-12-05
code_test: run
approved: 2026-12-05 owner standing rule 2026-12-04: web articles publish when QA passes; translation reviewed by a separate AI agent (owner decision 2026-12-05 relayed by coordinating session: no native review)
---

لتنظيف ملف CSV فوضوي بالذكاء الاصطناعي وPython، لا تلصق الملف كله في روبوت محادثة ثم تطلب نسخة نظيفة. اعرض عليه أسماء الأعمدة وبضعة صفوف بعد إخفاء الهوية، واطلب منه أن **يقترح القواعد**، وافحص تلك القواعد بنفسك، ثم دع سكربتًا يطبّقها. يعامل السكربت الصف رقم 5,000 تمامًا كما يعامل الصف رقم 5، ويحتفظ بكل سجل مرفوض مع سببه، ويمكن تشغيله مرة أخرى الشهر القادم. في هذا المشروع الصغير تبني ذلك السكربت بالمكتبة القياسية فقط.

## الملف الفوضوي والهدف

العينة تصدير صغير لطلبات يحتوي على المشكلات المعتادة:

- علامة ترتيب البايتات (byte order mark) في البداية، وفواصل منقوطة بدل الفواصل؛
- نمطان للتاريخ، وتاريخ واحد غير موجود أصلًا؛
- مسافات زائدة في الأسماء؛
- الفئة نفسها مكتوبة بطريقتين، إضافة إلى فئة مجهولة؛
- الطلب نفسه مُدخل مرتين، وصف ناقص، وخلية تبدأ بـ `=`.

الهدف ليس ملفًا بلا مشكلات. الهدف ملف نظيف **مع** قائمة بما تعذّر تنظيفه، بحيث يساوي مجموع السليم + المرفوض + المكرر عدد سجلات الإدخال. تُتجاهل الأسطر الفارغة.

## الخطوة 1: احمِ الملف الأصلي

اجعل الملف الخام للقراءة فقط واكتب النتائج في ملف جديد. إذا كانت البيانات تحتوي على أسماء أو عناوين بريد أو تفاصيل حسابات، فاستبدلها بقيم مُختلقة قبل عرض أي شيء على مساعد عبر الإنترنت، واتبع قواعد جهة عملك. راجع [استخدام الذكاء الاصطناعي بأمان](@guide:safety) و[قائمة الاستخدام الآمن](@res:safety).

## الخطوة 2: اطلب من الذكاء الاصطناعي القواعد لا البيانات

```text
هذه أسماء الأعمدة و8 صفوف مُختلقة من تصدير CSV.
اذكر كل مشكلة تراها في جودة البيانات.
لكل منها اقترح قاعدة: ما الذي يُغيَّر، وما الذي يُرفض، وما الذي لا تستطيع الحسم فيه.
لا تُعد كتابة الصفوف. اسألني عن ترتيب التاريخ والعلامة العشرية إن لم تكن متأكدًا.
```

الجملة الأخيرة مهمة. `05/12/2026` تعني 5 ديسمبر في عُرف و12 مايو في عُرف آخر، ولا شيء في هذه القيمة وحدها يحدد أيهما. و`1.250` قد تكون ألفًا ومئتين وخمسين، أو واحدًا وربعًا. هذه حقائق عن النظام الذي صدّر الملف؛ تحقّق منها ولا تدع أحدًا يخمّن. وينطبق الأمر نفسه على الفئات: يمكن للمساعد أن يقترح أن طريقتي كتابة تمثلان مجموعة واحدة، والقرار لك. تساعدك هنا [البرومبتات الأفضل](@guide:prompts)، وإذا أردت استرجاع القواعد على شكل بيانات فراجع [JSON موثوق من نموذج LLM](@guide:structured-output).

| القرار | من يتخذه | أين يُحفظ |
| --- | --- | --- |
| ترتيب التاريخ والعلامة العشرية | أنت، من النظام المصدر | `RULES` |
| أي طرق الكتابة تمثل فئة واحدة | الذكاء الاصطناعي يقترح وأنت توافق | `RULES` |
| ما الذي يُعد تكرارًا | أنت | السكربت |
| تطبيق القواعد | Python | السكربت |

## الخطوة 3: طبّق القواعد في Python

يحتاج السكربت إلى Python 3.9 أو أحدث. ولا يستخدم شبكة ولا مفتاحًا.

```python
import csv, io, re, unicodedata
from datetime import datetime
from decimal import Decimal

def tidy(value):
    return " ".join(unicodedata.normalize("NFC", value).split())

def read_rows(data, delimiter=None):
    text = data.decode("utf-8-sig")  # fails loudly if the file is not UTF-8
    if delimiter is None:
        first = text.split("\n", 1)[0]
        delimiter = max(",;\t", key=first.count)
    reader = csv.reader(io.StringIO(text, newline=""), delimiter=delimiter, strict=True)
    rows = [row for row in reader if any(cell.strip() for cell in row)]
    if not rows:
        raise ValueError("file is empty")
    header = [tidy(h).lower().replace(" ", "_") for h in rows[0]]
    if "" in header or len(set(header)) != len(header):
        raise ValueError(f"empty or repeated column name: {header}")
    return header, rows[1:]

def parse_date(value, formats):
    for fmt in formats:
        try:
            return datetime.strptime(value, fmt).date().isoformat()
        except ValueError:
            pass
    raise ValueError("unknown date")

def parse_amount(value, decimal_mark):
    group = "," if decimal_mark == "." else "."
    g, d = re.escape(group), re.escape(decimal_mark)
    if not re.fullmatch(rf"-?([1-9][0-9]{{0,2}}({g}[0-9]{{3}})+|[0-9]+)({d}[0-9]+)?", value):
        raise ValueError("unknown amount")
    return format(Decimal(value.replace(group, "").replace(decimal_mark, ".")), "f")

def clean(data, rules, delimiter=None):
    header, rows = read_rows(data, delimiter)
    missing = {rules["date"], rules["amount"], rules["category"]} - set(header)
    if missing:
        raise ValueError(f"missing columns: {sorted(missing)}")
    categories = {tidy(k).casefold(): v for k, v in rules["categories"].items()}
    good, rejected, seen, duplicates = [], [], set(), 0
    for number, row in enumerate(rows, 2):  # record number; the header is 1
        if len(row) != len(header):
            rejected.append((number, "wrong number of fields", row))
            continue
        record = {key: tidy(value) for key, value in zip(header, row)}
        try:
            record[rules["date"]] = parse_date(record[rules["date"]], rules["date_formats"])
            record[rules["amount"]] = parse_amount(record[rules["amount"]], rules["decimal_mark"])
            name = record[rules["category"]].casefold()
            record[rules["category"]] = categories[name]
        except KeyError:
            rejected.append((number, "unknown category", row))
            continue
        except ValueError as error:
            rejected.append((number, str(error), row))
            continue
        key = tuple(record.values())
        if key in seen:
            duplicates += 1
            continue
        seen.add(key)
        good.append(record)
    return header, good, rejected, duplicates

def safe_cell(value):
    """Mark text that a spreadsheet could run as a formula. Plain negative numbers stay."""
    if value.startswith(("=", "+", "-", "@", "\t", "\r", "\n", "＝", "＋", "－", "＠")):
        if not re.fullmatch(r"-[0-9]+(\.[0-9]+)?", value):
            return "'" + value
    return value

def to_csv(header, records):
    out = io.StringIO(newline="")
    writer = csv.writer(out)
    writer.writerow([safe_cell(h) for h in header])
    for record in records:
        writer.writerow([safe_cell(record[h]) for h in header])
    return out.getvalue()

RAW = ("\ufeffOrder Date;Customer;Category;Amount\r\n"
       "05/12/2026;  Ana   Silva ;Office;1.250,50\r\n"
       "2026-12-05;Ana Silva;office supplies;1250,50\r\n"
       "31/02/2026;Bo;office;10,00\r\n"
       "06/12/2026;=SUM(A1:A9);Travel;-20,00\r\n"
       "07/12/2026;Chi;gadgets;5,00\r\n"
       "08/12/2026;Dee;travel\r\n").encode("utf-8")

RULES = {
    "date": "order_date", "amount": "amount", "category": "category",
    "date_formats": ["%d/%m/%Y", "%Y-%m-%d"],
    "decimal_mark": ",",
    "categories": {"office": "Office", "office supplies": "Office", "travel": "Travel"},
}

header, good, rejected, duplicates = clean(RAW, RULES)
print(to_csv(header, good).replace("\r\n", "\n"), end="")
for number, reason, row in rejected:
    print("rejected record", number, reason)
print("duplicates removed:", duplicates)
assert len(good) + len(rejected) + duplicates == len(read_rows(RAW)[1])
assert (len(good), len(rejected), duplicates) == (2, 3, 1)

```

احفظه باسم `clean_csv.py` وشغّل `python3 clean_csv.py`. ناتج التشغيل بتاريخ 2026-12-05:

```text
order_date,customer,category,amount
2026-12-05,Ana Silva,Office,1250.50
2026-12-06,'=SUM(A1:A9),Travel,-20.00
rejected record 4 unknown date
rejected record 6 unknown category
rejected record 7 wrong number of fields
duplicates removed: 1
```

دخلت ستة سجلات: خرج اثنان نظيفين، ورُفضت ثلاثة، وكان واحد مكررًا. يحصي رقم السجل السجلات غير الفارغة، ورأس الجدول هو 1؛ وقد يختلف عن رقم السطر في المحرر إذا وُجدت أسطر فارغة أو فواصل أسطر داخل حقل.

## الخطوة 4: لماذا يتصرف السكربت هكذا

**القراءة.** تنص [وثائق csv](https://docs.python.org/3/library/csv.html) في Python على فتح الملفات بـ `newline=''` حتى تُقرأ فواصل الأسطر داخل الحقول المحاطة بعلامات اقتباس قراءة صحيحة؛ ويفعل السكربت ما يكافئ ذلك باستخدام `io.StringIO`. ويزيل [الترميز `utf-8-sig`](https://docs.python.org/3/library/codecs.html#module-encodings.utf_8_sig) علامة ترتيب البايتات من البداية، وإلا لالتصقت باسم العمود الأول. أما الملف بترميز آخر فيرفع خطأ؛ اعرف الترميز الحقيقي وغيّر ذلك السطر.

**الفاصل.** يعدّ السكربت الفواصل والفواصل المنقوطة وعلامات التبويب في السطر الأول. هذا تخمين بسيط يفشل إذا احتوى رأس الجدول على الرموز الأخرى، لذا مرّر `delimiter=` متى كنت تعرفه. وفي المكتبة القياسية أيضًا `csv.Sniffer`، وهو نفسه أسلوب تقديري.

**البنية.** يذكر [RFC 4180](https://www.rfc-editor.org/rfc/rfc4180)، وهو وصف إعلامي وليس معيارًا، أن كل سطر ينبغي أن يحوي العدد نفسه من الحقول وأن المسافات جزء من الحقل. الملفات الحقيقية تتفاوت. يرفض السكربت السجل ذا العدد الخاطئ بدل أن يملأ الناقص، لأن القيمة المفقودة قد تكون في الوسط. وتجعل `strict=True` المدخلات ذات علامات الاقتباس الخاطئة ترفع خطأ.

**القيم.** يُطبَّع النص إلى NFC كما هو موضح في [صفحة unicodedata](https://docs.python.org/3/library/unicodedata.html)، وتتحول سلاسل المسافات البيضاء، بما فيها فواصل الأسطر داخل الحقل، إلى مسافة واحدة. غيّر `tidy` إذا كانت لديك ملاحظات تهم فيها فواصل الأسطر. تستخدم المبالغ `Decimal` ونمطًا صارمًا، فتُرفض `1,2,3` بدل أن تُقرأ 123، وكذلك `0.500` حين تكون النقطة فاصل الآلاف. وتبقى قيمة مثل `1.250` تابعة لإعداد `decimal_mark` لديك، فلا بد أن يكون ذلك الإعداد صحيحًا.

**المكررات.** لا تُعد الصفوف مكررة إلا إذا تطابقت كل الأعمدة بعد التنظيف. وستُدمج أيضًا عمليتا شراء حقيقيتان بقيم متطابقة، لذا أدرج رقم الطلب في التصدير إن استطعت.

**الصيغ.** قد يُنفّذ برنامج جداول البيانات خلية مثل `=SUM(A1:A9)`. تسرد [صفحة CSV injection لدى OWASP](https://community.owasp.org/attacks/CSV_Injection) الأحرف الأولى الخطرة. يضيف السكربت فاصلة علوية في البداية، لكن OWASP تحذّر من أن Excel قد يزيل هذه الحماية بعد الحفظ وإعادة الفتح، وأنه لا توجد طريقة واحدة تناسب كل البرامج. عامل ملفات الغرباء على أنها غير موثوقة.

## الخطوة 5: شغّله على ملفك

استبدل عينة `RAW` بـ `open("orders.csv", "rb").read()`، وعدّل `RULES`، واحذف `assert` الأخير لأنه يطابق أعداد العينة فقط، ثم اكتب النتيجة:

```text
with open("orders_clean.csv", "w", newline="", encoding="utf-8-sig") as f:
    f.write(to_csv(header, good))
```

بعدها طابِق. أحصِ السجلات، وقارن مجموعًا تعرفه من النظام المصدر، وافتح عشرة صفوف نظيفة عشوائية بجانب أصولها. اقرأ كل سجل مرفوض. إذا اشترك كثير منها في سبب واحد فهناك قاعدة ناقصة؛ أضفها وشغّل الملف كله من جديد. لا تعدّل الناتج يدويًا.

## نظرة أعمق: الملفات الأكبر والتشغيل المتكرر

تحتفظ هذه النسخة بالملف كله في الذاكرة، وهذا مقبول للتصديرات المتوسطة. أما الكبيرة فاقرأها واكتبها سجلًا سجلًا، واحتفظ فقط بمجموعة من المفاتيح لكشف التكرار. وتقدم مكتبات مثل pandas أدوات أكثر، مقابل اعتمادية إضافية وتخمين لأنواع البيانات عليك ضبطه.

احتفظ بالقواعد وملف اختبار صغير بجانب السكربت. وحين يظهر نوع جديد من الفوضى، أضف صفًا إلى ملف الاختبار أولًا، ثم غيّر القاعدة. وإذا كان العمل في جدول بيانات والمشكلة في صيغة لا في الاستيراد، فاستعن بدليلنا عن [الذكاء الاصطناعي لـ Excel](@guide:ai-for-excel). قد تكون القواعد التي يقترحها الذكاء الاصطناعي خاطئة بثقة تامة، كغيرها من [الهلوسات](@guide:hallucination)؛ و[قائمة التحقق من الحقائق](@res:hallucination) عادة مفيدة.

## الأسئلة الشائعة

### هل يمكنني رفع ملف CSV إلى أداة ذكاء اصطناعي وطلب تنظيفه مباشرة؟

يمكنك المحاولة مع ملف صغير جدًا وغير حساس، لكن عليك التحقق من كل صف. السكربت يجعل التغييرات قابلة للفحص والتكرار.

### لماذا لا نحذف الصفوف السيئة تلقائيًا؟

قد يكون الصف المرفوض طلبًا حقيقيًا فيه خطأ مطبعي. احتفظ به مع سببه حتى يصلحه أحدهم في المصدر.

### كيف أنظّف تواريخ بصيغ مختلطة؟

اسرد بالترتيب الصيغ التي تعرف أن المصدر ينتجها. لا تضف أبدًا صيغة اليوم أولًا وصيغة الشهر أولًا معًا للنمط نفسه: فالقيم الملتبسة ستُقرأ بأيهما يأتي أولًا.

### هل يغيّر السكربت ملفي الأصلي؟

لا. تقرأ العينة بايتات من سلسلة نصية، ونسخة الملف تقرأ المدخل فقط. اكتب إلى اسم ملف مختلف.
