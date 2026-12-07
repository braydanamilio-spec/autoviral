---
id: python-venv
title: البيئة الافتراضية في Python لتشغيل سكربتات الذكاء الاصطناعي
seo_title: البيئة الافتراضية في Python لسكربتات AI
description: استخدم البيئة الافتراضية في Python لتشغيل سكربتات الذكاء الاصطناعي دون المساس بـ Python النظام: شجرة قرار وأوامر دقيقة وأداة فحص دون اتصال.
order: 230
category: workflows
tags: البرمجة|المبتدئون|Python
tagkeys: coding|beginners
flow: قرر>أنشئ venv>فعّل>ثبّت>احفظ القائمة
glance: الإنشاء=python3 -m venv .venv|الفحص=sys.prefix != sys.base_prefix|إن تعطلت=احذفها وأعد إنشاءها
anchors: البيئة الافتراضية في Python|python venv|externally managed environment|pip install لسكربت AI
sources: Python: venv, creation of virtual environments|https://docs.python.org/3/library/venv.html;;Python Packaging User Guide: pip and virtual environments|https://packaging.python.org/en/latest/guides/installing-using-pip-and-virtual-environments/;;PyPA: Externally managed environments|https://packaging.python.org/en/latest/specifications/externally-managed-environments/;;pip: pip freeze|https://pip.pypa.io/en/stable/cli/pip_freeze/;;pipx documentation|https://pipx.pypa.io/stable/
related: api-key-safety, git-for-ai-coding, review-ai-code, rate-limit-429
level: مبتدئ
value: شجرة قرار للاختيار بين venv وpipx ولا شيء، مع سكربت يعمل دون اتصال يثبت أي مفسّر معزول.
format: decision-tree
opening: mistake
date: 2027-02-25
publish_at: 2027-02-25T07:00
verified: 2026-12-05
code_test: run
approved: 2026-12-05 owner standing rule 2026-12-04: web articles publish when QA passes; translation reviewed by a separate AI agent (owner decision 2026-12-05 relayed by coordinating session: no native review)
---

الخطأ الشائع هو تشغيل `pip install` لسكربت ذكاء اصطناعي مباشرة داخل Python الذي يستخدمه حاسوبك أصلًا. والحل: **أعطِ كل مشروع بيئته الافتراضية الخاصة**. في مجلد المشروع، أنشئها بـ `python3 -m venv .venv`، وفعّلها بـ `source .venv/bin/activate` (في Windows: `.venv\Scripts\activate`)، ثم ثبّت بـ `python -m pip install`. وإن تعطل شيء، فاحذف `.venv` وابنها من جديد.

البيئة الافتراضية مجلد له مكانه الخاص للحزم المثبتة. ويقول [توثيق venv في Python](https://docs.python.org/3/library/venv.html) إنها معزولة افتراضيًا عن حزم التثبيت الأساسي. وبذلك يحصل مشروع على إصدارات المكتبات التي يحتاجها دون تغيير ما تراه المشاريع الأخرى.

وهي ليست صندوقًا رمليًا أمنيًا. فالسكربت داخلها يستطيع قراءة ملفاتك واستخدام شبكتك بصلاحياتك. [راجع الكود الذي كتبه الذكاء الاصطناعي](@guide:review-ai-code) قبل تشغيله.

## قرر ما تحتاجه

امشِ مع الأسئلة من الأعلى وتوقف عند أول «نعم».

```text
1. هل تثبّت تطبيق سطر أوامر تريده في كل مكان (لا مكتبة)؟
   نعم -> فكّر في pipx
2. هل رفض pip برسالة "externally managed"؟
   نعم -> أنشئ venv، ولا تفرض التثبيت
3. هل هذه تجربة عابرة؟
   نعم -> venv في مجلد مؤقت، واحذفها بعدها
4. هل سيستورد السكربت شيئًا خارج المكتبة القياسية؟
   نعم -> venv واحدة لكل مشروع
5. المكتبة القياسية فقط؟
   نعم -> venv اختيارية
```

| حالتك | الخيار | السبب |
| --- | --- | --- |
| سكربت يستدعي خدمة ذكاء اصطناعي عبر مكتبة | venv داخل المشروع | تبقى الإصدارات مع المشروع |
| مشروعان يحتاجان إصدارين مختلفين من مكتبة | بيئتا venv | البيئة الواحدة تحمل إصدارًا واحدًا |
| أداة جاهزة مثل منسّق الكود | pipx | ينشئ بيئة لكل تطبيق |
| سكربت قصير بالمكتبة القياسية | لا شيء، أو venv | لا يوجد ما يُثبَّت |

أداة [pipx](https://pipx.pypa.io/stable/) مخصصة للتطبيقات التي تشغّلها كأوامر. وهي ليست بديلًا عن بيئة المشروع التي يستورد فيها كودك المكتبات.

## أنشئ البيئة وفعّلها

macOS وLinux:

```bash
cd my-ai-project
python3 -m venv .venv
source .venv/bin/activate
python -m pip install requests
```

Windows PowerShell:

```powershell
cd my-ai-project
py -m venv .venv
.venv\Scripts\Activate.ps1
python -m pip install requests
```

في موجه الأوامر القديم، شغّل `.venv\Scripts\activate.bat`. ومع صدفة fish استخدم `source .venv/bin/activate.fish`. وحزمة `requests` مجرد مثال، وتثبيتها يحتاج إلى اتصال بالشبكة.

وإن رفض PowerShell تشغيل سكربت التفعيل، فإن توثيق Python يشير إلى أنك قد تحتاج إلى السماح به لمستخدمك:

```powershell
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser
```

هذا يغيّر إعدادًا أمنيًا في Windows لحسابك. على حاسوب العمل، اسأل المسؤولين عنه أولًا، أو تجاوز التفعيل كما هو موضح أدناه.

وحين تنتهي، اكتب `deactivate`. وفي المرة التالية تكتفي بالتفعيل؛ فلا تعيد الإنشاء ولا التثبيت.

كتابة `python -m pip` بدل `pip` وحدها عادة نافعة. فهي تثبّت في المفسّر الذي هو `python` أيًا كان، فلا تحتاج إلا إلى فحص ذلك الشيء الواحد.

## تجاوز التفعيل حين يعيقك

التفعيل تسهيل لطرفيتك فقط. ويقول التوثيق إنك تستطيع بدلًا منه استدعاء مفسّر البيئة بمساره الكامل:

```bash
.venv/bin/python my_script.py
```

في Windows المسار هو `.venv\Scripts\python.exe`. وهذا مفيد للمهام المجدولة ومهام المحرر، حيث لا أحد يكتب `activate`. وفي المحرر، اختر المفسّر الموجود داخل `.venv` ليستخدم زر التشغيل المفسّر نفسه الذي تستخدمه طرفيتك.

## تحقق أي Python تستخدم فعلًا

معظم حيرة «module not found» سببها أن مفسّرًا يثبّت وآخر يشغّل. والاختبار الموثق أن `sys.prefix` يختلف عن `sys.base_prefix` داخل البيئة الافتراضية.

البرنامج أدناه يستخدم المكتبة القياسية فقط ويعمل دون اتصال. يخبرك هل المفسّر الحالي داخل venv، ويبني واحدة مؤقتة دون pip، ويسأل مفسّرها السؤال نفسه، ثم يزيلها. احفظه باسم `venv_check.py`.

```python
import json, os, subprocess, sys, tempfile, venv

PROBE = (
    "import json, sys; print(json.dumps({"
    "'in_venv': sys.prefix != sys.base_prefix, 'prefix': sys.prefix}))"
)

def interpreter(env_dir):
    """Path to the Python inside an environment, without activating it."""
    if os.name == "nt":
        return os.path.join(env_dir, "Scripts", "python.exe")
    return os.path.join(env_dir, "bin", "python")

def probe(python):
    done = subprocess.run([python, "-c", PROBE], capture_output=True, text=True, check=True)
    return json.loads(done.stdout)

def demo():
    print("current interpreter in a venv:", sys.prefix != sys.base_prefix)
    with tempfile.TemporaryDirectory() as tmp:
        env_dir = os.path.join(os.path.realpath(tmp), ".venv")
        venv.EnvBuilder(with_pip=False, symlinks=os.name != "nt").create(env_dir)
        info = probe(interpreter(env_dir))
        assert info["in_venv"]
        assert os.path.samefile(info["prefix"], env_dir)
        with open(os.path.join(env_dir, "pyvenv.cfg"), encoding="utf-8") as f:
            cfg = dict(line.split("=", 1) for line in f if "=" in line)
        cfg = {k.strip(): v.strip() for k, v in cfg.items()}
        print("new environment is a venv:", info["in_venv"])
        print("sees system packages:", cfg["include-system-site-packages"])
    print("temporary environment removed:", not os.path.exists(env_dir))

demo()
```

شغّل `python3 venv_check.py`. وإن بدأته من مفسّر عادي غير مفعّل، فالناتج:

```text
current interpreter in a venv: False
new environment is a venv: True
sees system packages: false
temporary environment removed: True
```

يظهر السطر الأول `True` إن شغّلته داخل بيئة. ويبيّن السطر الثالث أن حزم النظام مخفية عن البيئة الجديدة.

## احفظ تبعياتك وأعد بناءها

البيئة قابلة للاستغناء عنها. يقول التوثيق ألا تنقلها أو تنسخها، وألا تضيفها إلى Git. ما تحتفظ به هو قائمة الحزم.

```bash
python -m pip freeze > requirements.txt
# later, or on another computer, inside a new venv
python -m pip install -r requirements.txt
```

ويقول [مرجع pip freeze](https://pip.pypa.io/en/stable/cli/pip_freeze/) إن الناتج يسرد الحزم المثبتة بصيغة requirements. ويقول أيضًا إنه ليس ملف قفل (lockfile) ولا ناتج أداة حل تبعيات. وقد تحتاج قائمة صُنعت على نظام إلى تغييرات على آخر.

ابتداءً من Python 3.13، تكتب `venv` ملف `.gitignore` داخل البيئة من أجل Git. وفي الإصدارات الأقدم، أضف `.venv/` إلى ملف التجاهل في مشروعك. انظر [Git للبرمجة بالذكاء الاصطناعي](@guide:git-for-ai-coding) بخصوص نقاط الحفظ.

وكثيرًا ما تحتاج سكربتات الذكاء الاصطناعي إلى مفتاح API. لا تكتبه في الكود ولا في `requirements.txt`، ولا تحفظه داخل `.venv`. اتبع [حفظ مفاتيح API بأمان](@guide:api-key-safety).

## حين يقول pip إن النظام مُدار خارجيًا

تضع بعض أنظمة التشغيل علامة على Python الخاص بها كي لا يثبّت pip فيه خارج بيئة افتراضية. وتشرح [مواصفة التغليف](https://packaging.python.org/en/latest/specifications/externally-managed-environments/) أن أداة أخرى، هي عادةً مدير حزم النظام، هي مالكة تلك الحزم.

لا تلجأ إلى `--break-system-packages`. فالمواصفة تعدّ هذا التجاوز محفوفًا بالمخاطر وتحذر من أن خلط الأدوات قد يعطّل نظام التشغيل في أسوأ الأحوال. أنشئ venv بدلًا من ذلك. ولتطبيقات سطر الأوامر استخدم pipx.

وتجنب أيضًا `sudo pip install` لتجاوز خطأ الصلاحيات. فهو يضع الملفات حيث يتوقع نظامك أن يكون هو المسؤول.

## حلّ المشكلات الشائعة

| العَرَض | السبب المرجح | ما تفعله |
| --- | --- | --- |
| `ModuleNotFoundError` بعد التثبيت | ثُبّتت في مفسّر آخر | شغّل أداة الفحص ثم أعد التثبيت بـ `python -m pip` |
| تعطلت البيئة بعد إعادة تسمية المجلد | البيئات غير قابلة للنقل | احذف `.venv` وأعد الإنشاء والتثبيت من القائمة |
| توقفت عن العمل بعد ترقية Python | تشير إلى Python الأساسي القديم | أعد إنشاءها |
| `python` غير موجود في macOS أو Linux | الأمر هو `python3` | أنشئ بـ `python3`؛ وبعد التفعيل يعمل `python` |
| فشل التثبيت أثناء بناء حزمة | إصدار Python أو أدوات البناء | اقرأ أول سطر خطأ ومتطلبات الحزمة |

وحين تطلب العون من أداة ذكاء اصطناعي، أعطها الخطأ بنصه وناتج `python --version`. واحذف المفاتيح والمسارات الشخصية أولًا.

## قبل تشغيل سكربت أعطاك إياه أحد

سواء جاء من زميل أو درس تعليمي أو مساعد، تعامل مع السكربت الجديد بهذا الترتيب.

أولًا، اقرأ سطور الاستيراد في الأعلى. كل ما ليس من المكتبة القياسية يجب تثبيته، فيخبرك ذلك هل تحتاج إلى بيئة أصلًا. ولاحظ أن الاسم الذي تثبّته قد يختلف عن الاسم الذي تستورده. خذ اسم التثبيت من توثيق المكتبة نفسها لا من التخمين.

ثانيًا، انظر إلى كل اسم حزمة قبل تثبيتها. فالاسم المكتوب خطأ أو المختلق قد لا يكون موجودًا، أو قد يعود لمن لا تنوي الوثوق به. والبيئة الافتراضية لا تحميك من حزمة سيئة.

ثالثًا، أنشئ البيئة، وثبّت ما يحتاجه السكربت فقط، وشغّله على نسخة من بياناتك. وإن نجح، فاحفظ قائمة الحزم بجانب الكود، مع ملاحظة قصيرة بإصدار Python الذي استخدمته. ولن يضطر الشخص التالي، ومنه أنت بعد ستة أشهر، إلى التخمين.

## أهم الخلاصات

- مشروع واحد، مجلد `.venv` واحد، يُنشأ قبل أول تثبيت.
- ثبّت بـ `python -m pip` لتعرف أي مفسّر يستقبل الحزمة.
- احتفظ بـ `requirements.txt`؛ وعامل `.venv` على أنها قابلة للحذف.
- البيئة الافتراضية تفصل الحزم لا الصلاحيات.
- لا تفرض التثبيت في Python يديره النظام.

## نظرة أعمق

**على ماذا يقوم العزل.** في البيئة ملف `pyvenv.cfg`. وقيمة البند `include-system-site-packages` فيه `false` ما لم تنشئها بـ `--system-site-packages`.

**pip حديث من البداية.** الأمر `python3 -m venv --upgrade-deps .venv` يرقّي pip أثناء إنشاء البيئة. ويحتاج إلى اتصال بالشبكة.

**إلى أين بعد ذلك.** إن كان سكربتك يستدعي نموذجًا مستضافًا، فأضف [إعادة المحاولة بتراجع أسي لأخطاء 429](@guide:rate-limit-429). وإن كنت تفضل نموذجًا على جهازك، فانظر [تشغيل نموذج دون إنترنت](@guide:local-llm). ولسكربتات البيانات جرّب [تنظيف ملف CSV فوضوي](@guide:clean-csv). وإن كان مساعد ذكاء اصطناعي يكتب السكربت معك، فابدأ بـ[جلسة Claude Code أولى آمنة](@guide:claude-code).

## الأسئلة الشائعة

### هل أحتاج إلى بيئة افتراضية جديدة لكل سكربت؟

لا. استخدم واحدة لكل مشروع. ويمكن لعدة سكربتات تشترك في المكتبات نفسها أن تتشارك بيئة واحدة.

### هل يمكنني حذف مجلد .venv؟

نعم، إن لم تكن ملفاتك داخله. أبقِ الكود خارج `.venv` واحتفظ بقائمة الحزم، ثم أعد إنشاءها متى شئت.

### هل تثبّت venv إصدارًا مختلفًا من Python؟

لا. فهي تُبنى على Python لديك أصلًا. ولإصدار آخر، ثبّت ذلك المفسّر أولًا ثم أنشئ البيئة به.

### هل تجعل البيئة الافتراضية تشغيل سكربت مجهول آمنًا؟

لا. إنها تفصل الحزم فقط. فالسكربت وأي حزمة تثبتها يعملان بصلاحيات مستخدمك.
