---
id: ocr-text
title: ‏OCR مجاني: استخرج النص من صورة أو PDF ممسوح ضوئيًا
seo_title: OCR مجاني: انسخ النص من الصور وملفات PDF
description: طرق مجانية لتحويل صورة أو PDF ممسوح إلى نص: الهاتف وWindows وGoogle Docs وTesseract وOCRmyPDF، مع فحص Python يلتقط أخطاء القراءة الآلية.
order: 214
category: workflows
tags: OCR|PDF|أدوات مجانية
tagkeys: ocr|pdf|free-tools
flow: جهّز صورة نظيفة>اختر أداة>استخرج النص>راجع الأرقام والأسماء>احفظه مع الأصل
glance: صورة واحدة=أدوات النص في الهاتف أو Windows|PDF ممسوح=OCRmyPDF|راجع دائمًا=الأرقام والأسماء والجداول
anchors: OCR مجاني|نسخ النص من صورة|جعل PDF الممسوح قابلًا للبحث|فحص أخطاء OCR
sources: Google Drive Help: convert PDF and photo files to text|https://support.google.com/drive/answer/176692?hl=en;;Apple: copy text from a photo with Live Text|https://support.apple.com/guide/iphone/interact-with-content-in-a-photo-or-video-iph37fdd714b/ios;;Microsoft: use Snipping Tool|https://support.microsoft.com/en-us/windows/use-snipping-tool-to-capture-screenshots-00246869-1843-655f-f220-97299b865f6b;;Microsoft: copy text from pictures in OneNote|https://support.microsoft.com/en-us/office/copy-text-from-pictures-and-file-printouts-using-ocr-in-onenote-93a70a2f-ebcd-42dc-9f0b-19b09fd775b4;;Tesseract: improving the quality of the output|https://tesseract-ocr.github.io/tessdoc/ImproveQuality.html;;Tesseract: command line usage|https://tesseract-ocr.github.io/tessdoc/Command-Line-Usage.html;;Tesseract: language data files|https://tesseract-ocr.github.io/tessdoc/Data-Files-in-different-versions.html;;OCRmyPDF: introduction|https://ocrmypdf.readthedocs.io/en/latest/introduction.html;;OCRmyPDF: cookbook|https://ocrmypdf.readthedocs.io/en/latest/cookbook.html
related: ai-summarize-documents, ai-for-excel, canva-ai-slides, hallucination, ai-privacy-checklist
level: مبتدئ
value: جدول قرار لطرق OCR المجانية، وفحص Python قابل للتشغيل يكتشف الأرقام الخاطئة عبر معدل خطأ المحارف والكلمات المختلطة وإعادة جمع الإجماليات.
format: troubleshooting
opening: question
date: 2027-02-03
publish_at: 2027-02-03T07:00
verified: 2026-12-05
code_test: run
approved: 2026-12-05 owner standing rule 2026-12-04: web articles publish when QA passes; translation reviewed by a separate AI agent (owner decision 2026-12-05 relayed by coordinating session: no native review)
---

هل تحتاج الكلمات من صورة أو مستند ممسوح دون إعادة كتابتها؟ استخدم ما لديك بالفعل. لصورة واحدة، استخدم أداة النص في هاتفك أو حاسوبك. ولصورة أو ملف PDF صغير مسموح لك برفعه، افتحه بـ Google Docs من Google Drive. ولملف PDF ممسوح تريد إبقاءه خاصًا وقابلًا للبحث، شغّل **OCRmyPDF** على حاسوبك. ثم راجع كل رقم واسم مقابل الأصل، لأن OCR يرتكب أخطاء صامتة.

تعني OCR التعرف الضوئي على المحارف (optical character recognition): ينظر البرنامج إلى صورة حروف ويخمّن أي محارف هي. وكلمة «يخمّن» مهمة. فالمسح الذي يبدو لك مثاليًا قد يحوّل 7 إلى 1.

## اختر الطريق من جدول واحد

| مادتك | الطريق المجاني | هل تبقى على جهازك؟ | احذر من |
| --- | --- | --- | --- |
| صورة محفوظة على iPhone | Live Text | راجع شروط الخصوصية لدى Apple | غير متاح لكل لغة أو منطقة |
| شيء على شاشة Windows 11 | Snipping Tool، ‏Text actions | نعم، وفق Microsoft | انسخ والصق ثم راجع |
| صورة داخل ملاحظاتك | OneNote، ‏Copy Text from Picture | يعتمد على إعداد المزامنة | قد يستغرق التعرف بعض الوقت |
| صورة أو PDF صغير | Google Drive، افتحه بـ Google Docs | لا، يُرفع الملف | غالبًا تضيع الجداول والأعمدة |
| PDF ممسوح متعدد الصفحات | OCRmyPDF | نعم | يتطلب تثبيتًا وطرفية |
| صور منفردة داخل سكربت | Tesseract | نعم | جودة الصورة مهمة جدًا |

قبل رفع أوراق الهوية أو السجلات الطبية أو العقود إلى أي مكان، اقرأ [قائمة التحقق من إعدادات الخصوصية](@guide:ai-privacy-checklist). وإذا لم يكن من حقك مشاركة المستند، فأبقِه محليًا.

## الطريق 1: الأداة التي لديك أصلًا

**iPhone.** يصف [دليل Apple](https://support.apple.com/guide/iphone/interact-with-content-in-a-photo-or-video-iph37fdd714b/ios) الأمر هكذا: تأكد من تفعيل Live Text في إعدادات Language & Region، وافتح الصورة، واضغط زر اكتشاف النص، وحدد النص وانسخه. ثم الصقه في ملاحظة. لا يتوفر Live Text لكل لغة ومنطقة، فتأكد من أن لغتك مشمولة.

**Windows 11.** تقول [صفحة Snipping Tool من Microsoft](https://support.microsoft.com/en-us/windows/use-snipping-tool-to-capture-screenshots-00246869-1843-655f-f220-97299b865f6b) إن عليك أن تلتقط قصاصة، وتختار **Text actions**، ثم تنسخ بعض النص أو كله. وتذكر Microsoft أن هذا التعرف يعمل محليًا على جهازك.

**OneNote.** أدرج الصورة، وانقر عليها بالزر الأيمن واختر **Copy Text from Picture**. وفي المطبوعات متعددة الصفحات يمكن لـ OneNote نسخ صفحة واحدة أو كل الصفحات. [وتنبّه Microsoft](https://support.microsoft.com/en-us/office/copy-text-from-pictures-and-file-printouts-using-ocr-in-onenote-93a70a2f-ebcd-42dc-9f0b-19b09fd775b4) إلى أن الأمر قد لا يظهر فورًا بينما لا تزال الصورة قيد المعالجة.

## الطريق 2: من Google Drive إلى Google Docs

على الحاسوب، ارفع الملف إلى Drive، وانقر عليه بالزر الأيمن، واختر **Open with** ثم **Google Docs**. فتحصل على مستند جديد يحوي النص المتعرَّف عليه.

تضع [صفحة المساعدة من Google](https://support.google.com/drive/answer/176692?hl=en) شروطًا يحسن معرفتها قبل أن تلوم الأداة:

- ينبغي أن يكون حجم الملف 2 MB أو أقل.
- ينبغي ألا يقل ارتفاع النص عن 10 بكسلات.
- يجب أن تكون الصفحة معتدلة الاتجاه، فدوّرها أولًا.
- الصور الحادة ذات الإضاءة المتساوية والتباين الواضح تعطي أفضل النتائج، وكذلك الخطوط الشائعة.
- يُرجَّح الاحتفاظ بالخط العريض والمائل وفواصل الأسطر. ويُرجَّح ألا تُحفظ القوائم والجداول والأعمدة والحواشي.

إذا كان ملف PDF أكبر من ذلك، فقسّمه أو استخدم الطريق المحلي أدناه.

## الطريق 3: محلي وخاص، لملفات PDF الممسوحة

[OCRmyPDF](https://ocrmypdf.readthedocs.io/en/latest/introduction.html) مفتوح المصدر. يستخدم محرك Tesseract ويضيف طبقة نصية إلى PDF الممسوح، فتستطيع البحث والنسخ بينما تبقى الصفحة بشكل المسح. وبعد تثبيته (اتبع توثيقه الخاص بنظامك)، يكون الأمر الأساسي:

```bash
ocrmypdf -l eng input.pdf output.pdf
```

خيارات مفيدة من [كتاب الوصفات](https://ocrmypdf.readthedocs.io/en/latest/cookbook.html):

- `-l eng+fra` للغات المختلطة؛ ويجب تثبيت كل حزمة لغة. وبدون `-l` تُفترض الإنجليزية.
- `--deskew` يقوّم الصفحات المائلة قليلًا.
- `--rotate-pages` يصلح الصفحات الجانبية أو المقلوبة.
- `--sidecar output.txt` يكتب أيضًا النص المتعرَّف عليه في ملف عادي.

إذا كان PDF يحوي نصًا بالفعل، يتوقف البرنامج بخطأ افتراضيًا. وهذا تلميح إلى أنك قد لا تحتاج OCR أصلًا: جرّب أولًا تحديد النص في قارئ PDF لديك.

لصورة واحدة، يطبع [سطر أوامر Tesseract](https://tesseract-ocr.github.io/tessdoc/Command-Line-Usage.html) النص على الشاشة عند استخدام `-` اسمًا للإخراج:

```bash
tesseract page.png - -l eng
```

وتعطي [قائمة اللغات](https://tesseract-ocr.github.io/tessdoc/Data-Files-in-different-versions.html) فيه رمزًا لكل لغة، مثل `vie` للفيتنامية. وإضافة `tsv` في نهاية الأمر تعطيك جدولًا فيه عمود `conf`، وهو قيمة ثقة لكل كلمة متعرَّف عليها. القيم المنخفضة تدلك على أين تنظر أولًا. أما القيمة العالية فليست دليل صحة.

## عندما تكون النتيجة رديئة جدًا

أصلح الصورة قبل تغيير الأداة. يعدد [دليل الجودة في Tesseract](https://tesseract-ocr.github.io/tessdoc/ImproveQuality.html) الأسباب المعتادة:

| العَرَض | السبب المرجّح | ما تجرّبه |
| --- | --- | --- |
| حروف خاطئة كثيرة في كل مكان | دقة منخفضة | أعد المسح بدقة 300 DPI أو أكثر |
| أسطر مدمجة أو مبعثرة | صفحة مائلة | قوّم الميل أو أعد التصوير بشكل مستقيم |
| رموز غريبة عند الحواف | حدود داكنة من الماسح | اقتطعها |
| نتيجة فارغة أو سيئة مع اقتطاع ضيق | لا هامش، أو هامش ضخم | اترك حدًا صغيرًا |
| بقع تُقرأ علامات ترقيم | تشويش | إضاءة أفضل ومسح أنظف |
| قيم الجدول مختلطة | لم يُفهم التخطيط | اقتطع الأعمدة، أو اكتب الجدول يدويًا |

عند التصوير بالهاتف، أمسكه موازيًا للصفحة، وأضئها من الجانب لتجنب الوهج، واملأ الإطار بالصفحة.

خط اليد مشكلة منفصلة. يقول توثيق OCRmyPDF إنه لا يستطيع التعرف على خط اليد. ويحذر أيضًا من أن ترتيب القراءة في الأعمدة المتعددة قد يخرج خاطئًا وأنه قد يعطي كلامًا بلا معنى.

## افحص الأخطاء، ولا تكتفِ بالتصفح

التصفح السريع يفوّت بالضبط الأخطاء التي تكلف مالًا. استخدم ثلاثة فحوص رخيصة:

1. **قِس** على عينة: اكتب بضعة أسطر يدويًا وقارن.
2. **علّم الكلمات المريبة** التي تخلط الحروف بالأرقام، مثل `B1ue`.
3. **أعد حساب** كل ما فيه عمليات حسابية: مبالغ الأسطر والإجماليات.

احفظ هذا باسم `check_ocr.py` وشغّل `python3 check_ocr.py`. يستخدم المكتبة القياسية فقط. الإيصال **مختلق يدويًا** لتوضيح الطريقة؛ لم ينتجه أي محرك OCR.

```python
import re
from unicodedata import normalize

# Made-up sample: a pretend receipt. TRUTH is typed by hand from the picture,
# OCR imitates typical misreadings. No OCR engine produced it.
TRUTH = """Notebook 2 x 15000 = 30000
Blue pen 3 x 5000 = 15000
Folder 1 x 12000 = 12000
TOTAL 57000"""
OCR = """Notebook 2 x 15000 = 30000
B1ue pen 3 x 5000 = 15000
Folder 1 x 12000 = 12O00
TOTAL 51000"""


def edit_distance(a, b):
    row = list(range(len(b) + 1))
    for i, x in enumerate(a, 1):
        new = [i]
        for j, y in enumerate(b, 1):
            new.append(min(row[j] + 1, new[j - 1] + 1, row[j - 1] + (x != y)))
        row = new
    return row[-1]


def error_rate(truth, got):
    truth, got = normalize("NFC", truth), normalize("NFC", got)
    return edit_distance(truth, got) / len(truth)


def mixed_tokens(text):
    """Words that contain both letters and digits: B1ue, 12O00."""
    return [w for w in re.findall(r"\w+", text)
            if re.search(r"\d", w) and re.search(r"[^\W\d_]", w)]


def check_sums(text):
    problems, running = [], 0
    for n, line in enumerate(text.splitlines(), 1):
        item = re.search(r"(\d+) x (\d+) = (\w+)$", line)
        total = re.search(r"^TOTAL (\w+)$", line)
        if item:
            qty, price, shown = item.groups()
            amount = int(qty) * int(price)
            running += amount
            if shown != str(amount):
                problems.append(f"line {n}: {qty} x {price} is {amount}, text says {shown}")
        elif total and total.group(1) != str(running):
            problems.append(f"line {n}: items add to {running}, text says {total.group(1)}")
    return problems


print(f"character error rate: {error_rate(TRUTH, OCR):.1%}")
print("mixed tokens:", mixed_tokens(OCR))
for p in check_sums(OCR):
    print(p)

assert edit_distance(TRUTH, OCR) == 3
assert mixed_tokens(OCR) == ["B1ue", "12O00"]
assert len(check_sums(OCR)) == 2
assert check_sums(TRUTH) == [] and mixed_tokens(TRUTH) == []
```

يطبع:

```text
character error rate: 3.4%
mixed tokens: ['B1ue', '12O00']
line 3: 1 x 12000 is 12000, text says 12O00
line 4: items add to 57000, text says 51000
```

ثلاثة محارف خاطئة تعطي معدل خطأ 3.4% فقط، وهذا يبدو جيدًا. ومع ذلك فالإجمالي خاطئ. الخطأ الثالث، قراءة 57000 على أنها 51000، لا يخلط حروفًا بأرقام، فلا يلتقطه إلا الفحص الحسابي. ولهذا لا تكفي درجة واحدة.

عدّل الأنماط في `check_sums` لتناسب تخطيطك، واستبدل `TRUTH` و`OCR` بنصك. وحدّث أو احذف أسطر `assert`، فهي تثبّت نتائج العينة.

## التنظيف بمساعد ذكاء اصطناعي

يستطيع مساعد المحادثة إصلاح الأسطر المقطوعة أو تحويل الأسطر إلى جدول. وقد «يصحح» رقمًا بصمت أو يختلق كلمة ناقصة، وهو شكل من [الهلوسة](@guide:hallucination). اطلب منه إبقاء كل محرف دون تغيير ما لم توافق، ووسم الأجزاء غير المقروءة بـ `[?]`، ثم قارن مخرجاته بنص OCR، لا بذاكرتك فقط.

للمستندات الطويلة، انظر [كيف تلخص ملفات PDF بالذكاء الاصطناعي](@guide:ai-summarize-documents)، وشغّل OCR أولًا. ولنقل الجداول إلى جدول بيانات، اقرأ [الذكاء الاصطناعي لـ Excel](@guide:ai-for-excel). وأبقِ [قائمة التحقق من الحقائق](@res:hallucination) قريبة من أجل الأرقام التي ستقتبسها.

## نظرة أعمق

**معدل خطأ المحارف والكلمات.** يحسب السكربت مسافة التحرير (الإدراج والحذف والاستبدال) مقسومة على طول النص المرجعي. ويفعل معدل خطأ الكلمات الشيء نفسه بالكلمات، وهو أقسى، لأن حرفًا خاطئًا واحدًا يفسد الكلمة كلها. وكلاهما يحتاج مرجعًا موثوقًا يكتبه إنسان.

**‏Unicode مهم للغات ذات العلامات.** يمكن تخزين الحرف المعلَّم نفسه كنقطة ترميز واحدة أو كحرف مع علامة. لذلك يوحّد السكربت النصين إلى صيغة واحدة أولًا، حتى لا يُحسب النص المتطابق شكلًا خطأً.

**خذ العينة من مواضع الخطر.** في أرشيف طويل، راجع صفحات من أسوأ عمليات المسح، لا الصفحة الأولى فقط. وراجع كل رقم في أي شيء قانوني أو طبي أو مالي، مهما قال معدل الخطأ.

**احتفظ بالأصل.** مخرجات OCR نسخة للتيسير. أما المسح فيبقى هو الدليل، فخزّن الاثنين وسمّهما بالطريقة نفسها.

## أين لا ينجح هذا

الخطوط المزخرفة، والأختام فوق النص، وورق الطابعات الحرارية الباهت، وخط اليد، والتخطيطات الكثيفة متعددة الأعمدة كثيرًا ما تهزم الأدوات المجانية. في هذه الحالات قد تكون الكتابة اليدوية أسرع من الإصلاح. ولا يفيد الفحص الحسابي إلا حيث يجب أن تتطابق الأرقام؛ فهو لا يستطيع التحقق من رقم حساب خاطئ أو اسم أسيئت قراءته.

## أهم الخلاصات

- استخدم أداة الهاتف أو Windows المدمجة لصورة واحدة.
- استخدم OCRmyPDF عندما يجب أن يبقى PDF الممسوح على حاسوبك.
- حسّن الصورة قبل تبديل الأداة.
- تحقق من الأرقام والأسماء، وأعد حساب الإجماليات.
- احتفظ بالمسح الأصلي بجانب النص.

## الأسئلة الشائعة

### هل OCR المجاني جيد بما يكفي للفواتير؟

غالبًا لمسودة أولى، ولا يكفي أبدًا دون مراجعة. أعد حساب الإجماليات وقارن أرقام التعريف محرفًا محرفًا.

### كيف أعرف أن ملف PDF ممسوح ضوئيًا؟

جرّب تحديد جملة في قارئك. إذا لم تستطع إلا تحديد الصفحة كلها كصورة، فهو على الأرجح مسح.

### هل يستطيع OCR الحفاظ على تخطيط جدولي؟

لا تعوّل على ذلك. تقول Google إن الجداول والأعمدة يُرجَّح ألا تُكتشف، ويقول دليل Tesseract إن الجداول صعبة دون عمل إضافي على التخطيط.

### هل رفع مستند من أجل OCR آمن؟

يعتمد على المستند والخدمة. للمواد الحساسة فضّل أداة محلية واقرأ شروط البيانات الخاصة بالخدمة.

التالي: [استخدم الذكاء الاصطناعي لتلخيص النص المستخرج](@guide:ai-summarize-documents).
