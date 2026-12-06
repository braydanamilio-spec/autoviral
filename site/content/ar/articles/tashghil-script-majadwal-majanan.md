---
id: schedule-scripts
title: شغّل سكربتًا حسب جدول زمني مجانًا: دليل تشغيل
seo_title: تشغيل سكربت حسب جدول زمني مجانًا: دليل تشغيل
description: جدوِل سكربتًا عبر cron أو launchd أو Task Scheduler أو GitHub Actions، وأضف السجلات ونبضة الحياة، واتبع دليل التشغيل حين تتوقف المهمة بصمت.
order: 232
category: workflows
tags: مهام cron|جدولة المهام|كتابة السكربتات
tagkeys: cron|task-scheduling|scripting
flow: شغّله يدويًا>أضف السجل والقفل>اختر المجدول>اختبر الآن>راقب نبضة الحياة
glance: التكلفة=مجاني على حاسوبك|الخطر الرئيسي=فشل صامت|افحص أولًا=هل كان الجهاز مستيقظًا
anchors: تشغيل سكربت حسب جدول|cron job للمبتدئين|جدولة سكربت Python|launchd مقابل cron
sources: crontab(5) manual page|https://man7.org/linux/man-pages/man5/crontab.5.html;;Apple: scheduling timed jobs (archived)|https://developer.apple.com/library/archive/documentation/MacOSX/Conceptual/BPSystemStartup/Chapters/ScheduledJobs.html;;GitHub Docs: schedule event|https://docs.github.com/en/actions/reference/workflows-and-actions/events-that-trigger-workflows#schedule;;GitHub Docs: Actions billing|https://docs.github.com/en/billing/concepts/product-billing/github-actions
related: automation, api-key-safety, ai-crawlers, rate-limit-429, git-for-ai-coding
level: مبتدئ
value: غلاف مهام قابل للتشغيل بالمكتبة القياسية فيه قفل وسجل وفحص للتقادم، مع دليل تشغيل مرتَّب حسب الأعراض للمهام التي لم تعمل.
format: incident-runbook
opening: question
date: 2027-03-01
publish_at: 2027-03-01T07:00
verified: 2026-12-05
code_test: run
approved: 2026-12-05 owner standing rule 2026-12-04: web articles publish when QA passes; translation reviewed by a separate AI agent (owner decision 2026-12-05 relayed by coordinating session: no native review)
---

كيف تشغّل سكربتًا كل صباح دون أن تدفع ثمن خادم؟ استخدم المجدول الموجود أصلًا في نظامك: **cron** على Linux، و**launchd** على Mac، و**Task Scheduler** على Windows. وإذا كان حاسوبك مطفأ في كثير من الأحيان، فإن سير عمل GitHub Actions المجدول هو البديل المجاني الجدير بالنظر. وفي كل الحالات، استدعِ السكربت بمساره الكامل، واكتب سجلًا، واحتفظ بتوقيت آخر نجاح حتى تلاحظ توقفه.

شغّلنا غلاف Python أدناه. أما مقتطفات cron وlaunchd وTask Scheduler وGitHub Actions فتتبع الوثائق وصفحات الدليل المرتبطة، لكننا لم نشغّلها كمهام مجدولة، فاختبر كلًا منها على نظامك.

هذه الصفحة دليل تشغيل. أولًا تُعدّ المهمة بحيث يكون الفشل ظاهرًا. ثم حين يختل شيء، تنطلق من العَرَض إلى السبب.

## اختر مكان تشغيل المهمة

| الخيار | مناسب لـ | العيب الرئيسي |
| --- | --- | --- |
| cron | أجهزة Linux التي تبقى تعمل | المرات الفائتة أثناء السكون تُتخطى |
| launchd | macOS | ملف property list أطول |
| Task Scheduler | Windows | إعدادات الحساب وتسجيل الدخول مؤثرة |
| GitHub Actions | مهام لا تحتاج ملفات محلية | قد تتأخر عمليات التشغيل أو تسقط |

إذا كانت المهمة تقرأ ملفات على حاسوبك المحمول، فأبقها عليه. وإذا كانت تستدعي خدمات ويب عامة فقط، فقد يفي بالغرض مشغّل مستضاف. أما التدفقات التي تربط التطبيقات دون كود، فاقرأ كيف تعمل الأتمتة بالذكاء الاصطناعي قبل أن تكتب سكربتًا أصلًا. ويساعدك مخطط الأتمتة الأولى على تدوين المُشغِّل والخطوات وخطة التعامل مع الفشل.

## قبل الجدولة: اجعل المهمة آمنة للعمل دون مراقبة

المجدول يشغّل سكربتك ولا أحد يشاهد. تحقق من هذه النقاط أولًا:

- يعمل من أي مجلد، لأنه يبني المسارات من موقعه هو.
- لا ينتظر أبدًا إدخالًا من لوحة المفاتيح.
- يخرج برمز غير صفري عند الفشل.
- لا يسبب ضررًا إذا عمل مرتين في اليوم نفسه.
- يقرأ الأسرار من مكان محمي، لا من سطر الأوامر. راجع [كيف تحفظ مفاتيح API بأمان](@guide:api-key-safety).

الغلاف أدناه يتولى الأجزاء التي يميل الناس إلى تخطيها. يأخذ قفلًا فلا تتداخل نسختان. ويكتب سجلًا مع التدوير، فلا ينمو الملف إلى الأبد. ويسجل آخر نجاح، ويمكنه أن يخبرك حين يصبح هذا السجل قديمًا جدًا. احفظه باسم `job.py` وشغّل `python3 job.py`. يستخدم المكتبة القياسية فقط ولا يحتاج إلى شبكة.

```python
import logging
import os
import tempfile
import time
from logging.handlers import RotatingFileHandler
from pathlib import Path


def make_logger(folder):
    log = logging.getLogger(str(folder))
    log.setLevel(logging.INFO)
    handler = RotatingFileHandler(folder / "job.log", maxBytes=200_000, backupCount=3, encoding="utf-8")
    handler.setFormatter(logging.Formatter("%(asctime)s %(levelname)s %(message)s"))
    log.addHandler(handler)
    return log


def run_job(task, folder, stale_lock_after=3600):
    """Return 0 on success, 1 on failure, 2 if another copy is running."""
    folder = Path(folder)
    log = make_logger(folder)
    lock = folder / "job.lock"
    if lock.exists() and time.time() - lock.stat().st_mtime > stale_lock_after:
        log.warning("removing old lock")
        lock.unlink(missing_ok=True)
    try:
        os.close(os.open(lock, os.O_CREAT | os.O_EXCL | os.O_WRONLY))
    except FileExistsError:
        log.warning("skipped: another run holds the lock")
        return 2
    try:
        log.info("start")
        log.info("done: %s", task())
        (folder / "last_success").write_text(str(time.time()))
        return 0
    except Exception:
        log.exception("failed")
        return 1
    finally:
        lock.unlink(missing_ok=True)
        for handler in list(log.handlers):
            handler.close()
            log.removeHandler(handler)


def is_stale(folder, max_age_hours, now=None):
    mark = Path(folder) / "last_success"
    try:
        last = float(mark.read_text())
    except (OSError, ValueError):
        return True
    now = time.time() if now is None else now
    return now - last > max_age_hours * 3600


def broken_task():
    raise RuntimeError("source file is missing")


with tempfile.TemporaryDirectory() as demo:
    print("before first run, stale:", is_stale(demo, 26))
    print("good run exit:", run_job(lambda: "3 files checked", demo))
    print("after success, stale:", is_stale(demo, 26))
    print("two days later, stale:", is_stale(demo, 26, now=time.time() + 48 * 3600))
    print("bad run exit:", run_job(broken_task, demo))
    (Path(demo) / "job.lock").write_text("")
    code = run_job(lambda: "never called", demo)
    print("overlap exit:", code)
    assert code == 2
    assert "source file is missing" in (Path(demo) / "job.log").read_text(encoding="utf-8")
```

وهذا ما يطبعه:

```text
before first run, stale: True
good run exit: 0
after success, stale: False
two days later, stale: True
bad run exit: 1
overlap exit: 2
```

للاستخدام الفعلي، استبدل كتلة العرض التجريبي بمهمتك. استخدم مجلدًا ثابتًا مثل `Path(__file__).resolve().parent`، واختم بـ `raise SystemExit(run_job(my_task, folder))`. يمكن فحص المهمة اليومية بحد 26 ساعة، وهو يترك هامشًا صغيرًا. وتشرح [وثائق RotatingFileHandler](https://docs.python.org/3/library/logging.handlers.html) إعدادَي الحجم.

## إعداد cron على Linux

افتح جدولك بالأمر `crontab -e`. في كل سطر خمسة حقول زمنية ثم الأمر: الدقيقة، الساعة، يوم الشهر، الشهر، يوم الأسبوع. هذا السطر يعمل الساعة 06:17 كل يوم:

```text
17 6 * * * /usr/bin/python3 /home/you/jobs/job.py >> /home/you/jobs/cron.log 2>&1
```

يعدد [دليل crontab](https://man7.org/linux/man-pages/man5/crontab.5.html) فخاخًا تستحق المعرفة. علامة `%` غير المهرَّبة في الأمر تصير سطرًا جديدًا، فاكتب `\%`. ويجب أن ينتهي السطر الأخير بسطر جديد. وإذا قيّدت يوم الشهر ويوم الأسبوع معًا، فالمهمة تعمل عند تطابق أيٍّ منهما. كما يضبط cron المتغير `SHELL` على `/bin/sh`، لا على الصدفة التي تكتب فيها. لا تعتمد على `PATH` الخاص بالطرفية: استخدم المسارات الكاملة، وتجدها بالأمر `which python3`.

## إعداد launchd على Mac

يفضّل [دليل Apple المؤرشف للمهام الموقوتة](https://developer.apple.com/library/archive/documentation/MacOSX/Conceptual/BPSystemStartup/Chapters/ScheduledJobs.html) أداة launchd ويصف cron بأنه مهجور (deprecated). احفظ ما يلي باسم `~/Library/LaunchAgents/local.daily-job.plist` مع مساراتك أنت:

```xml
<?xml version="1.0" encoding="UTF-8"?>
<plist version="1.0">
<dict>
  <key>Label</key><string>local.daily-job</string>
  <key>ProgramArguments</key>
  <array>
    <string>/usr/bin/python3</string>
    <string>/Users/you/jobs/job.py</string>
  </array>
  <key>StartCalendarInterval</key>
  <dict>
    <key>Hour</key><integer>6</integer>
    <key>Minute</key><integer>17</integer>
  </dict>
  <key>StandardErrorPath</key><string>/Users/you/jobs/launchd.err</string>
</dict>
</plist>
```

حمّله بالأمر `launchctl bootstrap gui/$(id -u) ~/Library/LaunchAgents/local.daily-job.plist`. وشغّله فورًا بالأمر `launchctl kickstart gui/$(id -u)/local.daily-job`. وافحصه بـ `launchctl print` مع الهدف نفسه. ويزيله `launchctl bootout` مع ذلك الهدف.

قد يمنع macOS المهمة الخلفية من قراءة مجلدات Desktop أو Documents أو Downloads، فاحتفظ بالسكربت وملفاته في مكان آخر مثل `~/jobs`.

بحسب دليل `launchd.plist` على macOS، فإن مهمة التقويم الفائتة أثناء السكون تبدأ حين يستيقظ Mac. أما مهمة `StartInterval` فتفوّت ذلك الإطلاق. ولا تعمل أيٌّ منهما والجهاز مطفأ.

## إعداد Task Scheduler على Windows

من موجه الأوامر، ينشئ هذا مهمة يومية:

```text
schtasks /create /tn DailyJob /tr "C:\Python\python.exe C:\jobs\job.py" /sc daily /st 06:17
schtasks /run /tn DailyJob
schtasks /query /tn DailyJob /v
```

استبدل مسار Python بالمسار الذي يعرضه `where python`. وأبقِ المسارات خالية من المسافات في محاولتك الأولى لتتجنب علامات الاقتباس المتداخلة. يشير مرجع `schtasks create` في Microsoft Learn إلى أن `schtasks` لا يتحقق من مواقع الملفات ولا من كلمات المرور، فقد تُنشأ المهمة ولا تعمل أبدًا. في مخرجات `/v` افحص **Logon Mode**: القيمة `Interactive only` (التي يضبطها `/it`) تعني أن المهمة لا تعمل إلا والمستخدم مسجل دخوله. وعلى الحاسوب المحمول، افتح أيضًا تطبيق Task Scheduler وافحص تبويب **Conditions** للمهمة (إعداد طاقة التيار AC) وتبويب **Settings** (تشغيل المهمة بعد بدء فائت)، وإلا فقد لا يحدث التشغيل ببساطة على البطارية أو أثناء السكون.

## استخدم GitHub Actions حين يكون حاسوبك مطفأ

ضع ملف سير عمل في `.github/workflows/`:

```yaml
name: daily-job
on:
  schedule:
    - cron: "17 6 * * *"
  workflow_dispatch:
jobs:
  run:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v7
      - run: python3 job.py
```

تقول [وثائق حدث schedule](https://docs.github.com/en/actions/reference/workflows-and-actions/events-that-trigger-workflows#schedule) إن الأوقات بتوقيت UTC ما لم تحدد منطقة زمنية، وإن أقصر فاصل خمس دقائق. وعمليات التشغيل المجدولة تستخدم الفرع الافتراضي فقط. وقد تتأخر تحت الحمل، خاصة في بداية الساعة، وقد يسقط بعضها. وفي المستودع العام يُعطَّل الجدول بعد 60 يومًا بلا نشاط.

أما التكلفة، فتقول [صفحة الفوترة في GitHub](https://docs.github.com/en/billing/concepts/product-billing/github-actions) إن المشغّلات القياسية المستضافة مجانية للمستودعات العامة. والمستودعات الخاصة في الخطة المجانية تحصل على حصة شهرية محدودة. راجع الصفحة قبل الاعتماد عليها. ولا تتوقع أن تجد في التشغيل التالي ملفات كتبها تشغيل سابق، فاحفظ النتائج في مكان دائم. جديد على المستودعات؟ ابدأ من [أساسيات Git](@guide:git-for-ai-coding).

## دليل التشغيل: المهمة لم تعمل

اعمل بهذا الترتيب وتوقف عند أول جواب.

1. **شغّلها يدويًا** بالأمر نفسه تمامًا الذي يستخدمه المجدول. إن فشلت هنا فالمشكلة في السكربت.
2. **انظر في السجلات.** غياب أي سطر جديد يعني أن السكربت لم يبدأ قط. سطر "skipped" يعني أن القفل كان محجوزًا. وسطر "failed" يأتي مع الخطأ. و"start" دون "done" ولا "failed" يعني أنه ما زال يعمل أو علق أو أُنهي قسرًا.
3. **افحص الجهاز.** هل كان مشغلًا ومستيقظًا في ذلك الوقت؟
4. **افحص الجدول.** تأكد من المنطقة الزمنية والحقول الخمسة.
5. **افحص البيئة.** قارن المسارات الكاملة ومجلد العمل وحساب المستخدم والأذونات.
6. **أطلقها الآن** بأمر التشغيل الخاص بالمجدول، ثم اقرأ السجل من جديد.

## دليل التشغيل: عملت لكنها فعلت الشيء الخطأ

| العَرَض | السبب المرجح | الإجراء الأول |
| --- | --- | --- |
| "command not found" | `PATH` قصير في المجدول | استخدم المسارات الكاملة |
| "file not found" | مجلد عمل مختلف | ابنِ المسارات من `__file__` |
| دائمًا "skipped" | قفل خلّفه تشغيل أُنهي قسرًا | تأكد أن لا شيء يعمل ثم احذف القفل |
| تعمل يدويًا فقط | متغيرات أو أذونات ناقصة | سجّل المستخدم وأسماء المتغيرات، لا قيمها أبدًا |
| طلبات الويب تفشل على دفعات | حد المعدل | أضف [إعادة المحاولة مع backoff](@guide:rate-limit-429) |
| مخرجات مكررة | مجدولان يحملان المهمة نفسها | أزل أحدهما |

بعد كل إصلاح، أطلق تشغيلًا واحدًا واقرأ السجل. واكتب سطرًا واحدًا عما تعطل وما غيّرته.

## نظرة أعمق

ملف نبضة الحياة لا يفيد إلا إذا قرأه شيء ما. يمكن لمهمة مجدولة ثانية أبسط أن تستدعي `is_stale` وتنبهك. وإذا كانت الاثنتان على حاسوب واحد فستتوقفان معًا حين يتوقف. لكل أمر مهم، ضع الفحص على جهاز أو خدمة مختلفة.

القفل هنا بسيط عن قصد. يعدّ القفل الأقدم من ساعة متروكًا، فارفع هذا الحد إن كانت مهمتك قد تستغرق أطول. وقد تتسابق عمليتان أيضًا على إزالة قفل قديم. إذا كان التداخل سيتلف البيانات، فاستخدم معاملة قاعدة بيانات أو قفل نظام التشغيل.

قد يجعل التوقيت الصيفي وقتًا محليًا يتكرر مرتين أو لا يحدث أصلًا. والجدولة بعيدًا عن ساعات التحويل، أو استخدام UTC، تتجنب المسألة.

## أهم النقاط

- شغّل السكربت يدويًا أولًا بأمر المجدول نفسه تمامًا.
- سجّل البداية والنتيجة وآخر نجاح.
- افترض أن الجهاز قد يكون نائمًا، وقرر هل يهم تفويت مرة.
- راجع أي سكربت كتبه الذكاء الاصطناعي قبل تركه دون مراقبة، باستخدام [روتين مراجعة الكود](@guide:review-ai-code) هذا.

## الأسئلة الشائعة

### هل تعمل مهمة cron إذا كان حاسوبي نائمًا؟

cron العادي يتخطاها وينتظر الموعد التالي، بحسب دليل Apple. وعلى macOS تعمل مهمة التقويم في launchd بعد الاستيقاظ. ولا يعمل أيٌّ منهما والجهاز مطفأ.

### أيهما أفضل على Mac: cron أم launchd؟

توصي Apple بـ launchd. ما زال cron مناسبًا لتجربة شخصية سريعة، لكن launchd يتعامل مع السكون بشكل أفضل في مهام التقويم.

### هل أستطيع جدولة سكربت Python مجانًا دون خادم؟

نعم. استخدم مجدول حاسوبك، أو سير عمل GitHub Actions مجدولًا ضمن الحدود الموصوفة أعلاه.

### كيف أعرف أن مهمة مجدولة توقفت بصمت؟

سجّل وقت كل نجاح وافحص عمره من مكان آخر. صندوق وارد خالٍ من رسائل الخطأ لا يثبت أن المهمة عملت.

→ [كيف تحفظ مفاتيح API بأمان وتتعامل مع تسريبها](@guide:api-key-safety) · [Git للبرمجة مع AI: نقاط حفظ وتراجع بأمان](@guide:git-for-ai-coding) · [قائمة الاستخدام الآمن للذكاء الاصطناعي (للطباعة)](@res:safety)
