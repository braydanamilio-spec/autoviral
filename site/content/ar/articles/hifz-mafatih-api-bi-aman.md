---
id: api-key-safety
title: كيف تحفظ مفاتيح API بأمان وتتعامل مع تسريبها
description: احفظ مفاتيح API بأمان: متغيرات البيئة وملفات .env وفحوص Git وتدوير المفاتيح ومعالجة التسريب، مع أداة فحص بلغة Python يمكنك تشغيلها اليوم.
order: 211
category: workflows
tags: مفاتيح API|أمن الذكاء الاصطناعي
tagkeys: api-keys|ai-security
flow: أبعد المفاتيح عن الشيفرة>تجاهل .env>افحص الملفات والسجل>قيّد المفتاح>دوّره أو ألغِه
glance: مفتاح مسرّب=ألغِه أولًا|‎.gitignore=للملفات غير المتتبَّعة فقط|المشاركة=الأسماء لا القيم أبدًا
anchors: حفظ مفاتيح API بأمان|تسريب مفتاح API|ملف env و git|تدوير مفتاح API
sources: OWASP Secrets Management Cheat Sheet|https://cheatsheetseries.owasp.org/cheatsheets/Secrets_Management_Cheat_Sheet.html;;GitHub: removing sensitive data|https://docs.github.com/en/authentication/keeping-your-account-and-data-secure/removing-sensitive-data-from-a-repository;;GitHub: about secret scanning|https://docs.github.com/en/code-security/secret-scanning/introduction/about-secret-scanning;;GitHub: about push protection|https://docs.github.com/en/code-security/secret-scanning/introduction/about-push-protection;;Git: gitignore|https://git-scm.com/docs/gitignore;;Git: git log|https://git-scm.com/docs/git-log;;Python: os.environ|https://docs.python.org/3/library/os.html;;OpenAI Help: API key safety|https://help.openai.com/en/articles/5112595-best-practices-for-api-key-safety;;Claude Code: permissions|https://code.claude.com/docs/en/permissions
related: safety, claude-code, get-api-key, ai-on-phone, mcp-config-errors, claude-md-project-setup
level: مبتدئ
value: أداة فحص تعتمد على المكتبة القياسية ولا تطبع القيم المطابقة أبدًا، وتسلسل Git مجرَّب لملف .env المتتبَّع، ودليل خطوات عند التسريب.
format: incident-runbook
opening: situation
date: 2027-02-01
publish_at: 2027-02-01T07:00
verified: 2026-12-05
code_test: run
approved: 2026-12-05 owner standing rule 2026-12-04: web articles publish when QA passes; translation reviewed by a separate AI agent (owner decision 2026-12-05 relayed by coordinating session: no native review)
---

أنت على وشك دفع (push) مشروعك فتلاحظ مفتاح API داخل الشيفرة. لتحفظ مفاتيح API بأمان، **أبقها خارج الشيفرة المصدرية، واقرأها من البيئة أو من مدير أسرار (secrets manager)، ولا تعمل commit أبدًا للملف الذي يحملها، وامنح كل مفتاح أقل قدر ممكن من الصلاحيات**. وإذا وصل مفتاح بالفعل إلى commit أو محادثة أو لقطة شاشة، فألغِه أولًا. التنظيف يأتي بعد ذلك.

يعمل مفتاح API ككلمة مرور لبرنامج. من يملكه يستطيع التصرف باسمك ضمن صلاحيات ذلك المفتاح. وقد يعني ذلك رسومًا على حسابك أو وصولًا إلى بياناتك.

## اختر مكان المفتاح

| المكان | مناسب لـ | نقطة الضعف الرئيسية |
| --- | --- | --- |
| مكتوب داخل الشيفرة المصدرية | لا شيء | ينتقل مع كل نسخة وكل commit |
| متغير بيئة | السكربتات المحلية والخدمات البسيطة | مرئي للعملية وللعمليات المتفرعة عنها |
| ملف `.env` يتجاهله Git | جهاز مطوّر واحد | ملف نصي عادي على القرص |
| مدير أسرار | الفرق وبيئة الإنتاج | إعداد أكبر وقواعد وصول خاصة به |

متغيرات البيئة خطوة أفضل من كتابة المفتاح في الشيفرة، لكنها ليست خزنة. تحذّر [ورقة OWASP المرجعية](https://cheatsheetseries.owasp.org/cheatsheets/Secrets_Management_Cheat_Sheet.html) من أنها قد تنكشف عبر قوائم العمليات والعمليات المتفرعة والسجلات وملفات تفريغ الأعطال. وفي بيئة الإنتاج يستحق الأمر استخدام مدير أسرار مخصص.

## استخدم متغير بيئة

في bash أو zsh يقرأ هذا المفتاح دون إظهاره ودون وضع قيمته في سجل الأوامر:

```bash
read -rs DEMO_API_KEY
export DEMO_API_KEY
```

الصق المفتاح بعد السطر الأول ثم اضغط Enter. يبقى المتغير طوال جلسة الصدفة تلك. في PowerShell يؤدي `$env:DEMO_API_KEY = "YOUR_KEY_HERE"` المهمة نفسها، لكن سجلّك قد يحتفظ بالسطر.

في Python اقرأه وتوقف مبكرًا إن كان مفقودًا:

```text
import os
key = os.environ.get("DEMO_API_KEY")
if not key:
    raise SystemExit("Set DEMO_API_KEY first")
```

يلتقط Python محتوى `os.environ` عند بدء تشغيل المفسّر، كما يشرح [توثيق وحدة os](https://docs.python.org/3/library/os.html). المتغير الذي تضبطه لاحقًا في نافذة أخرى لن يظهر في برنامج يعمل بالفعل.

لا تطبع المفتاح لتتحقق منه. اطبع فقط ما إذا كان موجودًا.

## استخدم ملف .env دون إضافته إلى commit

ملف `.env` قائمة أسطر بصيغة `NAME=value`. والمكتبة القياسية في Python لا تحمّله لك. في صدفة POSIX يمكنك تحميل ملف بسيط هكذا:

```bash
set -a
. ./.env
set +a
```

تنفّذ الصدفة ذلك الملف على أنه شيفرة، فلا تحمّل إلا ملفًا كتبته بنفسك أو فحصته كاملًا. ضع بين علامتي اقتباس القيم التي تحوي مسافات أو رموز صدفة.

ثم احمِه قبل أول commit:

```text
# .gitignore
.env
.env.*
!.env.example
```

اعمل commit لملف `.env.example` فقط، يحوي الأسماء وقيمًا مزيفة، مثل `DEMO_API_KEY=YOUR_KEY_HERE`. فيعرف زملاؤك المتغيرات التي يحتاجونها دون أن ينتقل أي سر.

### الفخ: ملف يتتبّعه Git بالفعل

يقول [توثيق gitignore](https://git-scm.com/docs/gitignore) إن الملفات المتتبَّعة سلفًا لا تتأثر. إضافة `.env` إلى `.gitignore` بعد ذلك لا تغيّر شيئًا. تحقق وأصلح هكذا:

```bash
git check-ignore -v .env
git rm --cached .env
git check-ignore -v .env
git log --all --oneline -- .env
```

شغّلنا هذا في مستودع مؤقت بمفتاح مزيف. لم يطبع الفحص الأول شيئًا لأن الملف كان متتبَّعًا. وبعد `git rm --cached` طبع الفحص الثاني القاعدة المطابقة. وظل السجل يعرض الـ commit القديم. **إزالة الملف من التتبع لا تزيله من السجل.** اعمل commit للإزالة، واعتبر أي مفتاح في ذلك السجل مسرَّبًا إن كان المستودع قد شورك يومًا. وحذّر زملاءك أولًا: عندما يسحبون (pull) ذلك الـ commit قد يحذف Git نسختهم الخاصة من `.env`، فعليهم أخذ نسخة احتياطية.

## افحص ملفاتك قبل الدفع

يستخدم هذا السكربت المكتبة القياسية فقط. يبحث عن أشكال المفاتيح الشائعة ويبلّغ عن الملف والسطر والنوع. ولا يطبع النص المطابق أبدًا. احفظه خارج مشروعك باسم `keyscan.py`.

```python
import os, re, sys, tempfile

# Rough shapes only. Add the prefixes your own providers use.
PATTERNS = [
    ("prefixed key", re.compile(r"\b(?:sk|pk|ghp|rk)[-_][A-Za-z0-9_-]{16,}")),
    ("assigned secret", re.compile(
        r"(?i)(?:api[_-]?key|secret|token|password)\w*[\"']?\s*[=:]\s*[\"']?(?!YOUR|<|\$|os\.)[A-Za-z0-9_\-]{12,}")),
]
SKIP_DIRS = {".git", "node_modules", ".venv", "venv", "__pycache__"}

def scan_text(text):
    """Return (line number, kind). The matched value is never returned."""
    hits = []
    for number, line in enumerate(text.splitlines(), 1):
        for kind, pattern in PATTERNS:
            if pattern.search(line):
                hits.append((number, kind))
                break
    return hits

def scan_folder(root):
    for folder, dirs, files in os.walk(root):
        dirs[:] = [d for d in dirs if d not in SKIP_DIRS]
        for name in sorted(files):
            if name == ".env" or name.startswith(".env."):
                if name != ".env.example":
                    continue  # real secrets belong here; keep it out of Git instead
            path = os.path.join(folder, name)
            if not os.path.isfile(path) or os.path.getsize(path) > 1_000_000:
                continue
            with open(path, encoding="utf-8", errors="ignore") as f:
                for number, kind in scan_text(f.read()):
                    yield os.path.relpath(path, root), number, kind

def env_is_ignored(root):
    """Simple check of the top .gitignore; `git check-ignore -v .env` is the real test."""
    try:
        with open(os.path.join(root, ".gitignore"), encoding="utf-8") as f:
            lines = {line.strip() for line in f}
    except FileNotFoundError:
        return False
    ignore = {".env", "/.env", ".env*", "*.env"}  # ".env.*" alone does not match ".env"
    undo = {"!.env", "!/.env", "!.env*", "!*.env"}
    return bool(lines & ignore) and not lines & undo

def require_key(name, env=None):
    env = os.environ if env is None else env
    value = env.get(name, "").strip()
    if not value:
        raise SystemExit(f"Set {name} first. It is not in this process's environment.")
    return value

def selftest():
    fake = "sk-FAKE-not-a-real-key-000000"  # obviously fake, for testing only
    with tempfile.TemporaryDirectory() as root:
        def write(name, text):
            with open(os.path.join(root, name), "w", encoding="utf-8") as f:
                f.write(text)
        write("app.py", f'import os\nAPI_KEY = "{fake}"\n')
        write("safe.py", 'import os\nAPI_KEY = os.environ["DEMO_API_KEY"]\n')
        write(".env", f"DEMO_API_KEY={fake}\n")
        write(".env.example", "DEMO_API_KEY=YOUR_KEY_HERE\n")
        found = list(scan_folder(root))
        assert found == [("app.py", 2, "prefixed key")], found
        assert fake not in str(found)
        assert not env_is_ignored(root)
        write(".gitignore", ".env\n")
        assert env_is_ignored(root)
        for path, number, kind in found:
            print(f"{path}:{number}: {kind}")
    assert require_key("DEMO_API_KEY", {"DEMO_API_KEY": fake}) == fake
    print("self-test passed")

if __name__ == "__main__":
    if len(sys.argv) < 2:
        selftest()
    else:
        root = sys.argv[1]
        if not os.path.isdir(root):
            sys.exit("Give a folder to scan.")
        results = list(scan_folder(root))
        for path, number, kind in results:
            print(f"{path}:{number}: {kind}")
        if not env_is_ignored(root):
            print("note: no simple .env rule in the top .gitignore")
        print(f"{len(results)} line(s) to review")
        sys.exit(1 if results else 0)
```

شغّله دون وسائط ليختبر نفسه على ملفات مؤقتة بمفتاح مزيف بوضوح:

```bash
python3 keyscan.py
```

هذا خرج تشغيلنا:

```text
app.py:2: prefixed key
self-test passed
```

ثم وجّهه إلى مشروع:

```bash
python3 keyscan.py path/to/project
```

رمز الخروج 1 يعني أن هناك أسطرًا للمراجعة. توقّع إنذارات كاذبة وحالات تفوته معًا. فالسكربت يعرف أشكالًا قليلة فقط، ويتخطى الملفات الكبيرة، ويتخطى عمدًا ملفات `.env` الحقيقية. وهو يقرأ مجلد العمل لا سجل Git. وإذا حفظت السكربت داخل المجلد المفحوص فسيؤشّر على مفتاحه الاختباري المزيف نفسه.

للبحث في السجل عن سلسلة بعينها يوفّر Git الخيار `-S`، الذي يجد الـ commits التي غيّرت عدد مرات ظهور تلك السلسلة:

```bash
git log --all --oneline -S"sk-FAKE"
```

ابحث عن بادئة قصيرة غير سرية. كتابة مفتاح حقيقي كامل داخل أمر تخزّنه في سجل صدفتك.

## إذا تسرّب مفتاح فاتبع هذا الترتيب

- **ألغِه أو دوّره** من لوحة تحكم المزوّد. يضع [دليل GitHub](https://docs.github.com/en/authentication/keeping-your-account-and-data-secure/removing-sensitive-data-from-a-repository) هذه الخطوة قبل أي تنظيف للسجل.
- **أنشئ مفتاحًا جديدًا** بالصلاحيات التي تحتاجها فقط، وحدّث المواضع التي تستخدمه.
- **راجع الاستخدام والسجلات** بحثًا عن طلبات لم ترسلها. واتصل بالمزوّد إن وجدت شيئًا.
- **أزِل السر** من الملفات الحالية والسجلات والتذاكر ورسائل المحادثة.
- **قرّر بشأن السجل.** إعادة كتابته مربكة، وهي اختيارية بعد أن يصبح المفتاح القديم ميتًا.
- **أضف حاجزًا** حتى لا يتسرب شيء من الطريق نفسه مجددًا.

لإعادة كتابة السجل يوثّق GitHub أداة منفصلة هي `git-filter-repo`. اقرأ الصفحة كاملة قبل تشغيلها. فقيم hash للـ commits تتغير، وقد تعيد نسخة مستنسخة قديمة دفع البيانات. وقد تبقى نسخ في الـ forks والنسخ المستنسخة والعروض المخزنة مؤقتًا. لذلك فإن حذف ملف أو commit لا يغني أبدًا عن إلغاء المفتاح.

## خطّط للتدوير قبل أن تحتاج إليه

التدوير يعني استبدال المفتاح عن قصد. والروتين الهادئ يبدو هكذا: أنشئ المفتاح الجديد، وانشره، وتأكد من نجاح الطلبات، ثم ألغِ القديم. وإذا اشتبهت بتسريب فتجاوز فترة التداخل وألغِ فورًا، حتى لو تعطل شيء.

دوّن لكل مفتاح: اسمه، والخدمة التي تستخدمه، ومالكه، ومكان تخزينه. ولا تدوّن القيمة أبدًا. ثم اختر تاريخ مراجعة يناسب المخاطرة. تنصح OWASP بمواءمة تواتر التدوير مع صلاحيات المفتاح ومدى تعرّضه.

## للتعمق

**ضيّق دائرة الضرر.** استخدم مفتاحًا لكل مشروع ولكل شخص. اضبط حدود الإنفاق حيث يوفرها المزوّد، وتحقق مما إذا كان الحد يحجب الطلبات أم يرسل تنبيهًا فقط. وتغطي [نصائح OpenAI](https://help.openai.com/en/articles/5112595-best-practices-for-api-key-safety) أيضًا تواريخ الانتهاء وقوائم عناوين IP المسموح بها.

**أبعد المفاتيح عن جهة العميل.** كل ما يُشحن إلى متصفح أو تطبيق جوال يمكن استخراجه. ضع خادمك الخاص بين التطبيق والمزوّد.

**دع المنصة تراقب أيضًا.** يقول GitHub إن [secret scanning](https://docs.github.com/en/code-security/secret-scanning/introduction/about-secret-scanning) يغطي السجل الكامل للمستودعات العامة دون تكلفة. ويمكن لـ [push protection](https://docs.github.com/en/code-security/secret-scanning/introduction/about-push-protection) أن يحجب دفعًا يحوي نوع سر مدعومًا. لكنه لا يتعرف على كل سر، ويمكن تجاوز الحجب.

**انتبه لأدوات الذكاء الاصطناعي.** قد يقرأ مساعد البرمجة ملفات مشروعك. في [Claude Code](@guide:claude-code) يمكن لقاعدة منع (deny) أن تحجب قراءة `.env`؛ وانظر أيضًا [إعداد CLAUDE.md في المشروع](@guide:claude-md-project-setup) و[ورقة Claude Code المختصرة](@res:claude-code). القاعدة تقيّد قراءة تلك الأداة، لا كل برنامج تسمح له بالعمل. وبالنسبة لخوادم الأدوات، توضح صفحتنا عن [أخطاء إعداد MCP](@guide:mcp-config-errors) كيف تشارك الإعداد دون مشاركة القيم. والمحتوى الذي يقرؤه الوكيل قد يحمل تعليمات عدائية، فاقرأ أيضًا عن [حقن الأوامر (prompt injection)](@guide:prompt-injection).

## متى لا تنطبق هذه النصيحة

تناسب هذه الصفحة الأفراد والفرق الصغيرة. المؤسسات الكبيرة أو الخاضعة للتنظيم لديها عادة قواعد إلزامية لتخزين الأسرار وتدويرها والإبلاغ عن الحوادث. اتبعها، وأبلغ فريق الأمن لديك بالتسريب سريعًا. وأداة الفحص لدينا أداة تعليمية، لا بديل عن أداة فحص تخضع للصيانة. وللعادات الأوسع انظر [استخدام الذكاء الاصطناعي بأمان](@guide:safety) و[قائمة الاستخدام الآمن للذكاء الاصطناعي](@res:safety).

## الأسئلة الشائعة

### هل المستودع الخاص مكان آمن للمفتاح؟

لا. المتعاونون والتكاملات والنسخ المحلية كلها تحصل على نسخة. وقد يصبح المستودع عامًا لاحقًا.

### حذفت الـ commit فورًا. هل ما زلت بحاجة إلى التدوير؟

نعم. لا يمكنك معرفة من نسخه في تلك الأثناء. الإلغاء هو الخطوة التي تجعل النسخة بلا فائدة.

### هل يكفي تشفير ملف .env؟

يفيد ذلك عند ضياع القرص أو مشاركة المجلد. لكن البرنامج ما زال يحتاج القيمة الصريحة، ومفتاح فك التشفير يحتاج إلى موضع آمن أيضًا.

### هل يجوز أن أرسل مفتاحًا لزميل في المحادثة؟

تجنّب ذلك. أعطِ كل شخص مفتاحه الخاص، أو شارك عبر مدير أسرار يسجّل عمليات الوصول.

### ما الذي يجب أن يظهره السجل؟

اسم المتغير وهل كان موجودًا. لا القيمة أبدًا، واحذر من تسجيل ترويسات الطلب كاملة.
