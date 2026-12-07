---
id: review-ai-code
title: كيف تراجع شيفرة الذكاء الاصطناعي قبل الوثوق بها
description: راجع شيفرة الذكاء الاصطناعي بترتيب ثابت: النطاق ثم الاختبارات ثم الاعتماديات ثم الأسطر الخطرة ثم تشغيله بنفسك. مع ماسح diff بلغة Python.
order: 221
category: workflows
tags: مراجعة الشيفرة|البرمجة
tagkeys: code-review|coding
flow: افحص النطاق>افحص الاختبارات>افحص الحزم>اقرأ الأسطر>شغّله
glance: اقرأ أولًا=قائمة الملفات المتغيرة|علامة خطر=اختبار محذوف|الدليل=أنك شغّلته
anchors: مراجعة شيفرة مولّدة بالذكاء الاصطناعي|كيف أراجع كود AI|هل أثق بكود الذكاء الاصطناعي|قائمة تحقق لمراجعة كود AI
sources: Google: What to look for in a code review|https://google.github.io/eng-practices/review/reviewer/looking-for.html;;GitHub Docs: Review AI-generated code|https://docs.github.com/en/copilot/tutorials/review-ai-generated-code;;Claude Code: Best practices|https://code.claude.com/docs/en/best-practices;;git-diff|https://git-scm.com/docs/git-diff
related: git-for-ai-coding, claude-code, chatgpt-vs-claude-coding, prompt-injection
level: متوسط
value: ترتيب مراجعة بشروط توقف وماسح Python من المكتبة القياسية يشير إلى أسطر diff التي تُقرأ أولًا.
format: checklist
opening: situation
date: 2027-02-12
publish_at: 2027-02-12T07:00
verified: 2026-12-05
code_test: run
approved: 2026-12-05 owner standing rule 2026-12-04: web articles publish when QA passes; translation reviewed by a separate AI agent (owner decision 2026-12-05 relayed by coordinating session: no native review)
---
أداة الذكاء الاصطناعي لديك غيّرت للتو عدة ملفات وأخبرتك أن كل شيء يعمل. قبل أن تثق بها، **افحص خمسة أمور بالترتيب: نطاق التغيير، والاختبارات، والاعتماديات الجديدة، والأسطر الخطرة، والسلوك حين تشغّله بنفسك**. توقف وأعد العمل بمجرد فشل أحدها. لا تقبل شيفرة لا تستطيع شرحها.

هذه الصفحة عن الحكم على تغيير. ولا تعتمد على الأداة التي كتبته. إذا احتجت إلى طريق للتراجع أولًا، فأنشئ [نقطة حفظ في Git](@guide:git-for-ai-coding).

## قائمة التحقق

- الملفات المتغيرة تطابق المهمة، من دون إضافات غير مفسَّرة.
- لم يُحذف أي اختبار أو يُتخطَّ أو يُضعَف.
- كل اعتمادية جديدة موجودة، وهي المقصودة، ومطلوبة.
- لا أسرار ولا فحوص أمنية معطلة ولا أخطاء تُبتلع بصمت.
- تستطيع شرح كل سطر متغير بكلماتك.
- شغّلت الاختبارات وجرّبت الميزة، بما في ذلك إدخال سيئ.

الترتيب مقصود. الفحوص الأولى سريعة، وقد ترفض التغيير قبل أن تنفق وقتًا في قراءته بتمعن.

## 1. افحص النطاق

```bash
git status --short
git diff HEAD --stat
```

تظهر الملفات غير المتتبَّعة في `git status` لكنها ليست في `git diff`، كما يُفهم من [دليل git diff](https://git-scm.com/docs/git-diff) لأنه يقارن فقط بين commits ومنطقة التجهيز والملفات المتتبَّعة. شغّل `git add -N .` لإظهار الملفات الجديدة في الفرق، و`git reset -q` حين تنتهي من القراءة. يلغي reset تجهيز كل شيء ويترك ملفاتك كما هي. لا تتخطّه: فما دام الملف الجديد معلَّمًا بهذه الطريقة فقط، يحذفه `git restore --staged --worktree` و`git reset --hard`، ويفشل `git stash`. وإذا كانت الأداة قد نفذت commit بالفعل، فاستخدم `git diff <checkpoint>..HEAD --stat`.

اسأل عن كل ملف: لماذا احتاج إلى التغيير؟ إصلاح خطأ يعيد أيضًا كتابة الإعدادات أو يعيد تنسيق مجلد كامل أو يعدل سكربت البناء يستحق سؤالًا. التغييرات الكبيرة المختلطة صعبة المراجعة. اطلب إزالة الأجزاء غير المتصلة، أو تقسيمها إلى commits منفصلة.

## 2. افحص الاختبارات قبل الشيفرة

افتح تغييرات الاختبارات أولًا. يحذّر [دليل GitHub لمراجعة الشيفرة المولَّدة](https://docs.github.com/en/copilot/tutorials/review-ai-generated-code) تحديدًا من الاختبارات التي تُحذف أو تُتخطى كي ينجح البناء. وانتبه أيضًا لقيمة متوقعة غُيّرت لتطابق مخرجًا خاطئًا، ولمحاكاة (mock) تحل محل الشيء المختبَر نفسه.

يسأل [دليل المراجعين من Google](https://google.github.io/eng-practices/review/reviewer/looking-for.html) إن كانت الاختبارات ستفشل فعلًا لو تعطلت الشيفرة. يمكنك التحقق مباشرة: تراجع عن الإصلاح، وأبقِ الاختبار الجديد، وشغّله. الاختبار الذي يظل ناجحًا لا يثبت شيئًا عن الإصلاح.

نجاح الاختبارات يبين فقط أن الحالات المختبَرة تنجح. وإذا كتبت الأداة نفسها الشيفرة والاختبارات، فقد يشتركان في سوء الفهم ذاته. أضف حالة واحدة على الأقل من عندك، مأخوذة من المتطلب لا من الشيفرة.

## 3. افحص كل اعتمادية جديدة

انظر إلى `requirements.txt` أو `pyproject.toml` أو `package.json` أو ما يقابلها، وإلى أسطر import الجديدة. قد تسمّي الشيفرة المولَّدة حزمة أو دالة لا وجود لها. ويسمي دليل GitHub أيضًا slopsquatting، ويصفه بأنه هجوم نظري يستخدم حزمًا مزيفة أو خبيثة. الخشية أن ينشر أحدهم حزمة باسم تميل النماذج إلى اختلاقه.

قبل التثبيت، ابحث عن الحزمة في سجلها الرسمي. تأكد من التهجئة ورابط مصدر المشروع وصيانته ورخصته. وجودها لا يكفي، فالحزمة الخبيثة موجودة أيضًا. واسأل هل تفي المكتبة القياسية أو حزمة تستخدمها أصلًا بالغرض.

## 4. امسح ثم اقرأ الأسطر الخطرة

يقرأ السكربت أدناه فرق diff ويشير إلى الأسطر التي تستحق الانتباه أولًا. يستخدم المكتبة القياسية فقط، ويعمل دون اتصال، ولا ينفذ شيفرتك.

```python
import re

RULES = [
    ("test-removed", "-", re.compile(r"^\s*(def test_|it\(|test\(|assert\b|expect\()")),
    ("test-skipped", "+", re.compile(r"pytest\.mark\.skip|unittest\.skip|\b(it|test|describe)\.skip\(")),
    ("error-swallowed", "+", re.compile(r"^\s*except\s*((Base)?Exception(\s+as\s+\w+)?\s*)?:|catch\s*(\([^)]*\))?\s*\{\s*\}")),
    ("tls-off", "+", re.compile(r"verify\s*=\s*False|rejectUnauthorized:\s*false")),
    ("shell-or-eval", "+", re.compile(r"shell\s*=\s*True|\beval\(|\bexec\(")),
    ("possible-secret", "+", re.compile(r"(?i)(api_?key|secret|token|password)\w*\s*[:=]\s*['\"][^'\"]{8,}['\"]")),
    ("new-import", "+", re.compile(r"^\s*(import\s+\w|from\s+[\w.]+\s+import\b)")),
]
DEPENDENCY_FILES = ("requirements.txt", "pyproject.toml", "package.json")

def scan(diff):
    """Return (rule, file, line_number) for each suspicious line of a unified diff."""
    found, path, old, new, in_hunk = [], "?", 0, 0, False
    for line in diff.splitlines():
        if line.startswith("diff --git "):
            path, in_hunk = line.split(" b/", 1)[-1], False
            if path.rsplit("/", 1)[-1] in DEPENDENCY_FILES:
                found.append(("dependency-file", path, 0))
            continue
        hunk = re.match(r"@@ -(\d+)(?:,\d+)? \+(\d+)", line)
        if hunk:
            old, new, in_hunk = int(hunk[1]), int(hunk[2]), True
            continue
        if not in_hunk or line.startswith("\\"):
            continue
        sign, text = line[:1], line[1:]
        number = old if sign == "-" else new
        for rule, wanted, pattern in RULES:
            if sign == wanted and pattern.search(text):
                found.append((rule, path, number))
        old += sign != "+"
        new += sign != "-"
    return found

SAMPLE = """diff --git a/pay.py b/pay.py
--- a/pay.py
+++ b/pay.py
@@ -1,3 +1,7 @@
 import json
+import fastpay_utils
+API_KEY = "demo-not-a-real-key"
 def send(url, body):
-    return post(url, body)
+    try:
+        return post(url, body, verify=False)
+    except Exception:
+        pass
diff --git a/test_pay.py b/test_pay.py
--- a/test_pay.py
+++ b/test_pay.py
@@ -1,3 +1,2 @@
-def test_rejects_negative_amount():
-    assert send_amount(-1) is False
+@pytest.mark.skip
 def test_ok():
diff --git a/requirements.txt b/requirements.txt
--- a/requirements.txt
+++ b/requirements.txt
@@ -1 +1,2 @@
 requests
+fastpay-utils
"""

def main(argv):
    if argv:
        with open(argv[0], encoding="utf-8", errors="replace") as handle:
            found = scan(handle.read())
    else:
        found = scan(SAMPLE)
        assert [f[0] for f in found] == ["new-import", "possible-secret", "tls-off",
                                          "error-swallowed", "test-removed", "test-removed",
                                          "test-skipped", "dependency-file"], found
        assert scan("") == []
    for rule, path, number in found:
        print(f"{rule:16} {path}:{number}")
    print(f"{len(found)} line(s) to read first")

if __name__ == "__main__":
    import sys
    main([a for a in sys.argv[1:] if not a.startswith("-")])
```

احفظه باسم `diff_scan.py` وشغّل `python3 diff_scan.py` بلا وسائط لمسح العينة المدمجة:

```text
new-import       pay.py:2
possible-secret  pay.py:3
tls-off          pay.py:6
error-swallowed  pay.py:7
test-removed     test_pay.py:1
test-removed     test_pay.py:2
test-skipped     test_pay.py:1
dependency-file  requirements.txt:0
8 line(s) to read first
```

ثم شغّله على تغييرك أنت، مع كتابة الفرق خارج المشروع:

```bash
git add -N .
git diff HEAD > ../change.diff
git reset -q
python3 diff_scan.py ../change.diff
```

في الأسطر المحذوفة يشير الرقم إلى الملف القديم؛ وفي المضافة إلى الجديد. ويستخدم المدخل `dependency-file` الرقم 0 لأنه يعلّم الملف كله.

هذه مطابقة أنماط، وليست أداة أمنية. تفوتها أخطاء المنطق ومعظم الأسرار ولغات كثيرة، وقد تعلّم أسطرًا لا ضرر فيها. التأكيد (assertion) المعدَّل يظهر بوصفه `test-removed` حتى حين يكون الجديد سليمًا. **التقرير الفارغ لا يعني أن الشيفرة آمنة.** احذف ملف الفرق بعد ذلك إن كان قد يحوي بيانات خاصة.

### اقرأ ما لا يستطيع الماسح الحكم عليه

الآن اقرأ الفرق كاملًا. ولكل منطق جديد اسأل:

- ماذا يحدث مع إدخال فارغ أو مفقود أو ضخم جدًا أو عدائي؟
- أين يصل إدخال المستخدم إلى استعلام قاعدة بيانات أو أمر shell أو مسار ملف أو صفحة ويب؟
- من المسموح له باستدعائه، وأين يُفحص ذلك؟
- ماذا يحدث حين يفشل استدعاء الشبكة أو كتابة الملف في منتصف الطريق؟
- هل هو موجود أصلًا في مكان آخر من المشروع؟

التعقيد ملاحظة أيضًا. يعدّ دليل Google الشيفرة التي لا يفهمها القارئ بسرعة معقدة أكثر من اللازم، ويحذر من البناء لحاجات لم تظهر بعد. اطلب النسخة الأبسط.

## 5. شغّله بنفسك

شغّل الاختبارات في طرفيتك أنت. ثم استخدم الميزة كما سيفعل المستخدم: الحالة العادية، وإدخال فارغ، ونوع خاطئ، وإجراء مكرر. استخدم بيانات واعتمادات تجريبية، لا بيانات الإنتاج أبدًا.

رسالة «كل الاختبارات ناجحة» ادعاء. المخرجات على شاشتك هي الدليل. إن لم يكن للمشروع اختبارات، فدوّن الخطوات التي جربتها ونتائجها لتكررها بعد التغيير التالي. وللميزات التي تستدعي نموذجًا، تساعد بضعة أمثلة ثابتة، كما في [تقييم LLM للمبتدئين](@guide:llm-eval).

تشغيل شيفرة مجهولة له خطره الخاص. اقرأ سكربتات التثبيت وأوامر shell الجديدة قبل تشغيل أي شيء، وفضّل بيئة معزولة بلا أسرار حقيقية.

## متى ترفض بدل أن تصلح

أعد التغيير أو ابدأ من جديد حين لا تستطيع شرحه، أو حين يمس أكثر بكثير من المهمة، أو حين أُضعفت الاختبارات بلا سبب، أو حين يستغرق إصلاحه وقتًا أطول من إعادة كتابته. أعطِ سببًا دقيقًا: «حُذف اختبار المبلغ السالب، أعده وأصلح الدالة».

وازن الجهد مع الخطر. سكربت مؤقت على بيانات منسوخة يحتاج مرورًا أخف. أما تسجيل الدخول والمدفوعات والصلاحيات وحذف البيانات وترحيلها فتحتاج إلى شخص يعرف ذلك المجال. إن لم تكن ذلك الشخص، فقل ذلك واطلبه.

## نظرة أعمق: مراجع ثانٍ

يفيد المراجع الجديد لأنه لم يتابع التفكير الذي أنتج الشيفرة. تصف [أفضل ممارسات Claude Code](https://code.claude.com/docs/en/best-practices) مراجعة الفرق في وكيل فرعي جديد، وتحذر أيضًا من أن المراجع المطلوب منه إيجاد مشاكل يميل إلى إيجاد شيء ما. اطلب منه الإبلاغ عن الثغرات المؤثرة في الصحة، وتحقق من كل ملاحظة بنفسك.

قد يخطئ المراجع الآلي بثقة، للأسباب المذكورة في [هلوسة الذكاء الاصطناعي](@guide:hallucination). يضيف عينين، لكنه لا يحمل المسؤولية. وقد تحاول التعليقات أو المستندات داخل الشيفرة توجيهه أيضًا، كما هو موضح في [حقن الأوامر](@guide:prompt-injection).

للاختيار بين المساعدين، شغّل [اختبار البرمجة نفسه](@guide:chatgpt-vs-claude-coding) على مهمتك. ولعادات الجلسة في التخطيط وقراءة التغييرات، أبقِ [بطاقة Claude Code المرجعية](@res:claude-code) قريبة، وانظر [مشروع الجلسة الأولى](@guide:claude-code) إن كان العمل في الطرفية جديدًا عليك.

## الأسئلة الشائعة

### هل أستطيع مراجعة شيفرة الذكاء الاصطناعي وأنا مبتدئ؟

تستطيع فحص النطاق والاختبارات المحذوفة والحزم الجديدة والسلوك. اطلب من الأداة شرح الأسطر ثم أكد الشرح من التوثيق الرسمي. وللأمن أو المال استعن بمراجع خبير.

### هل يكفي أن تنجح الاختبارات؟

لا. الاختبارات تغطي الحالات المكتوبة فيها فقط. اقرأ ما تؤكده، وأضف حالتك، وجرّب الميزة يدويًا.

### هل يراجع الذكاء الاصطناعي شيفرته بنفسه؟

قد يلتقط بعض الأخطاء، خاصة في جلسة جديدة. عامل النتيجة على أنها اقتراحات. لا تغني عن قراءتك وتشغيلك للاختبارات.

### كم من الشيفرة أراجع في المرة الواحدة؟

قدرًا صغيرًا تفهمه كاملًا. إن بدأ تركيزك يتشتت فاطلب تغييرًا أصغر. عدة commits صغيرة أسهل فحصًا وتراجعًا من واحد كبير.
