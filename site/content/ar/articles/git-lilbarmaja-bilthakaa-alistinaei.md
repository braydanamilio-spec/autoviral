---
id: git-for-ai-coding
title: Git للبرمجة مع AI: نقاط حفظ وتراجع بأمان
description: أساسيات Git لأدوات البرمجة بالذكاء الاصطناعي: احفظ نقطة commit قبل تشغيل الوكيل، ثم تراجع عن التعديلات أو الملفات الجديدة أو commit سيئ.
order: 220
category: workflows
tags: Git|البرمجة
tagkeys: git|coding
flow: نقطة حفظ>دع الأداة تعمل>اقرأ الفرق>أبقِ أو تراجع>تحقق
glance: قبل تشغيل الأداة=commit على فرع|الملفات الجديدة=restore يتركها|لا تُغطى أبدًا=الملفات المتجاهَلة
anchors: Git للبرمجة بالذكاء الاصطناعي|التراجع عن تعديلات AI|نقطة حفظ git قبل AI|git restore مقابل revert
sources: git-restore|https://git-scm.com/docs/git-restore;;git-stash|https://git-scm.com/docs/git-stash;;git-revert|https://git-scm.com/docs/git-revert;;git-reset|https://git-scm.com/docs/git-reset;;git-clean|https://git-scm.com/docs/git-clean;;git-reflog|https://git-scm.com/docs/git-reflog;;git-diff|https://git-scm.com/docs/git-diff;;Claude Code: Checkpointing|https://code.claude.com/docs/en/checkpointing
related: review-ai-code, claude-code, claude-md-project-setup, api-key-safety
level: مبتدئ
value: جدول تراجع حسب الموقف، مع عرض Python من المكتبة القياسية يثبت كل أمر تراجع في مستودع مؤقت، بما في ذلك ما يتركه.
format: incident-runbook
opening: direct-answer
date: 2027-02-15
publish_at: 2027-02-15T07:00
verified: 2026-12-05
code_test: run
approved: 2026-12-05 owner standing rule 2026-12-04: web articles publish when QA passes; translation reviewed by a separate AI agent (owner decision 2026-12-05 relayed by coordinating session: no native review)
---
لاستخدام أداة برمجة بالذكاء الاصطناعي بأمان، **نفّذ commit لحالتك العاملة قبل أن تلمسها الأداة، واعمل على فرع منفصل، واقرأ الفرق، ثم أبقِ أو تراجع**. للتعديلات غير المحفوظة في الملفات المتتبَّعة استخدم `git restore`. وللملفات الجديدة عاين أولًا بـ `git clean -n`. ولـ commit سبق أن أنشأته استخدم `git revert`. الـ commit هو نقطة حفظك. وكل ما لا يتتبعه Git يقع خارجها.

تغطي هذه الصفحة Git فقط، لذا تنطبق على أي أداة تعدل الملفات في مجلدك. لدليل خاص بأداة، انظر [جلستك الأولى مع Claude Code](@guide:claude-code). وللحكم على جودة التغييرات، اقرأ [كيف تراجع كود الذكاء الاصطناعي](@guide:review-ai-code).

## أنشئ نقطة حفظ قبل تشغيل الأداة

شغّل هذه في مجلد مشروعك:

```bash
git status
git add -A
git status
git commit -m "checkpoint before AI change"
git switch -c ai-attempt
```

`git status` الثاني مهم. يجهّز `git add -A` كل تغيير غير متجاهَل، فاقرأ القائمة قبل commit. إن رأيت ملف `.env` أو مفتاحًا أو ملف بيانات كبيرًا، فألغِ تجهيزه بـ `git restore --staged <file>` وأضفه إلى `.gitignore`. وفي مستودع جديد تمامًا بلا أي commit بعد، لا يجد ذلك الأمر ما يستعيد منه، فاستخدم `git rm --cached <file>` بدلًا منه. ويشرح دليل [حفظ مفاتيح API بأمان](@guide:api-key-safety) ما تفعله إن كان مفتاح قد دخل commit بالفعل.

إن لم يكن هناك ما تنفذ له commit، فلديك نقطة حفظ أصلًا: آخر commit. دوّن تجزئته القصيرة بـ `git log --oneline -1`. والفرع الجديد يعني أن خطك الرئيسي يبقى كما كان بينما تجرب الأداة.

اجعل الطلبات صغيرة. مهمة واحدة لكل commit تمنحك أماكن كثيرة للعودة إليها، بدل تغيير كبير واحد عليك قبوله أو رفضه كله.

## انظر ماذا تغير فعلًا

```bash
git status --short
git diff HEAD
git diff --staged
```

بحسب [دليل git diff](https://git-scm.com/docs/git-diff)، يقارن `git diff` وحده ملفاتك بمنطقة التجهيز، ويقارن `--staged` منطقة التجهيز بآخر commit، ويعرض `git diff HEAD` الاثنين معًا. ولا يعرض أي منها الملفات غير المتتبَّعة. الملف الجديد تمامًا يظهر في `git status` لا في الفرق. شغّل `git add -N <file>` لتعليمه، فيظهر محتواه. **ثم شغّل `git restore --staged <file>` لإزالة العلامة.** ما دامت العلامة موجودة، يعامل Git الملف جزءًا من منطقة التجهيز: فيحذفه `git restore --staged --worktree` و`git reset --hard` من القرص، ويفشل `git stash`.

الأدوات التي تشغل أوامر shell قد تنفذ commit بنفسها أيضًا. افحص `git log --oneline` كذلك. وإن كان العمل قد دخل commit على فرعك، فقارنه بنقطة الحفظ عبر `git diff <checkpoint>..HEAD`.

## اختر التراجع الذي يناسب الضرر

| الموقف | الأمر | ما يتركه |
| --- | --- | --- |
| ملف متتبَّع واحد خاطئ، بلا commit | `git restore --staged --worktree -- path` | كل التغييرات الأخرى |
| كل التعديلات المتتبَّعة خاطئة | `git restore --staged --worktree -- .` | الملفات غير المتتبَّعة والمتجاهَلة |
| ملفات جديدة لا تريدها | `git clean -nd` ثم `git clean -fd` | الملفات المتجاهَلة |
| لست متأكدًا بعد وتريد مجلدًا نظيفًا | `git stash push -u` | الملفات المتجاهَلة |
| commit سيئ ويجب أن يبقى السجل | `git revert <commit>` | الـ commits اللاحقة |
| تحتاج ملفًا واحدًا من commit قديم | `git restore --source=<commit> -- path` | منطقة التجهيز |
| الفرع كله طريق مسدود | commit أو stash ثم `git switch -` | الفرع، ويمكنك العودة إليه |

### التعديلات غير المحفوظة

يستعيد [`git restore`](https://git-scm.com/docs/git-restore) بلا خيارات شجرة العمل من منطقة التجهيز. فإن كانت الأداة قد جهّزت تعديلاتها، أعاد النسخة المجهَّزة لا نقطة حفظك. إضافة `--staged --worktree` تعيد ضبط الاثنين من آخر commit. والملف الجديد المجهَّز مسبقًا يُحذف بهذا الأمر لأن آخر commit لا يحتويه. كما يكتب فوق تعديلاتك أنت غير المحفوظة، ولهذا تأتي نقطة الحفظ أولًا.

### الملفات الجديدة

الاستعادة لا تزيل الملفات غير المتتبَّعة. يزيلها [`git clean`](https://git-scm.com/docs/git-clean) نهائيًا. شغّل دائمًا التجربة الجافة `git clean -nd` واقرأ كل اسم. لا تضف `-x` باستخفاف: فهو يزيل الملفات المتجاهَلة أيضًا، وهناك تعيش الإعدادات المحلية غالبًا.

### ضعه جانبًا بدل حذفه

يحفظ [`git stash push -u`](https://git-scm.com/docs/git-stash) التغييرات المتتبَّعة والملفات غير المتتبَّعة ثم ينظف المجلد. أعدها بـ `git stash pop`. وإذا اصطدم الاسترجاع بتعارض، يحتفظ Git بمدخل stash، فلا يضيع شيء بينما تحله.

### الـ Commits

يسجل [`git revert`](https://git-scm.com/docs/git-revert) commit جديدًا يعكس commit سابقًا. ويحتاج إلى شجرة عمل نظيفة. ولأن السجل يُضاف إليه فقط، فهو الخيار الصحيح لعمل دفعته بالفعل.

أما [`git reset --hard <commit>`](https://git-scm.com/docs/git-reset) فيعيد الفرع إلى الخلف ويكتب فوق الملفات المتتبَّعة. تضيع التغييرات غير المحفوظة. ويحذر الدليل أيضًا من أنه قد يكتب فوق ملفات غير متتبَّعة. استخدمه فقط بعد فحص `git status` وأنت تقصده.

## استرجع commit أسقطته

إن أعدت الضبط وفقدت commit، فانظر في [reflog](https://git-scm.com/docs/git-reflog):

```bash
git reflog
git branch rescue "HEAD@{1}"
```

يعني `HEAD@{1}` المكان الذي كان فيه HEAD قبل حركة واحدة. وبعد حركات أكثر، اختر السطر الصحيح من القائمة. سجل reflog محلي في نسختك وتنتهي صلاحية مدخلاته؛ ويذكر الدليل افتراضيًا 30 يومًا للمدخلات غير القابلة للوصول و90 للقابلة للوصول. إنه يساعد مع الـ commits، وليس نسخة احتياطية لعمل لم تنفذ له commit قط.

## أثبت ذلك في مستودع مؤقت

احفظ هذا باسم `undo_demo.py`. يحتاج إلى Python وبرنامج `git`، ويستخدم المكتبة القياسية فقط، ويعمل دون اتصال، وينشئ مجلدًا مؤقتًا خاصًا به يحذفه في النهاية. يتجاهل إعدادات Git العامة لديك ولا يلمس مشروعك أبدًا.

```python
import os, shutil, subprocess, tempfile
from pathlib import Path

def demo():
    root = Path(tempfile.mkdtemp(prefix="git-undo-"))
    env = dict(os.environ, GIT_CONFIG_GLOBAL=os.devnull, GIT_CONFIG_NOSYSTEM="1",
               GIT_AUTHOR_NAME="Demo", GIT_AUTHOR_EMAIL="demo@example.invalid",
               GIT_COMMITTER_NAME="Demo", GIT_COMMITTER_EMAIL="demo@example.invalid")
    for key in ("GIT_DIR", "GIT_WORK_TREE", "GIT_INDEX_FILE"):
        env.pop(key, None)

    def git(*args):
        done = subprocess.run(["git", *args], cwd=root, env=env, check=True,
                              capture_output=True, text=True)
        return done.stdout.strip()

    def write(name, text):
        (root / name).write_text(text, encoding="utf-8")

    def read(name):
        return (root / name).read_text(encoding="utf-8")

    try:
        git("init", "-q")
        write(".gitignore", ".env\n")
        write("app.py", "VERSION = 1\n")
        write(".env", "KEY=original\n")
        git("add", "-A")
        git("commit", "-qm", "checkpoint")
        start = git("rev-parse", "HEAD")

        # 1. An uncommitted bad edit plus a new file
        write("app.py", "VERSION = 'broken'\n")
        write("extra.py", "junk = True\n")
        write(".env", "KEY=changed\n")
        git("restore", "--staged", "--worktree", "--", ".")
        assert read("app.py") == "VERSION = 1\n"
        assert (root / "extra.py").exists()
        print("restore: tracked file is back, new file is still there")
        print("clean preview:", git("clean", "-nd"))

        # 2. Park everything, including untracked files
        git("stash", "push", "-u", "-q", "-m", "agent attempt")
        assert not (root / "extra.py").exists()
        assert read(".env") == "KEY=changed\n"
        print("stash -u: new file parked, ignored .env untouched")
        git("stash", "pop", "-q")
        assert (root / "extra.py").exists()

        # 3. A bad commit, undone by a new commit
        write("app.py", "VERSION = 2\n")
        git("add", "-A")
        git("commit", "-qm", "agent change")
        bad = git("rev-parse", "HEAD")
        git("revert", "--no-edit", bad)
        assert read("app.py") == "VERSION = 1\n"
        assert not (root / "extra.py").exists()
        assert git("rev-list", "--count", "HEAD") == "3"
        print("revert: content undone, history now has 3 commits")

        # 4. reset --hard, then find the lost commit again
        tip = git("rev-parse", "HEAD")
        git("reset", "-q", "--hard", start)
        assert git("rev-parse", "HEAD@{1}") == tip
        git("branch", "rescue", "HEAD@{1}")
        assert git("rev-parse", "rescue") == tip
        print("reflog: the dropped commit is saved on branch 'rescue'")
        assert read(".env") == "KEY=changed\n"
        print("ignored .env was never restored by any step")
    finally:
        shutil.rmtree(root, ignore_errors=True)

demo()
```

شغّل `python3 undo_demo.py`. التشغيل الناجح يطبع:

```text
restore: tracked file is back, new file is still there
clean preview: Would remove extra.py
stash -u: new file parked, ignored .env untouched
revert: content undone, history now has 3 commits
reflog: the dropped commit is saved on branch 'rescue'
ignored .env was never restored by any step
```

انظر إلى السطر الأخير. غيّر السكربت ملف `.env` ولم تُعِد أي خطوة القيمة القديمة، لأن Git لم يملكها قط. إن كان ملف إعدادات مهمًا، فانسخه خارج المشروع قبل جلسة محفوفة بالمخاطر.

## ما لا تغطيه نقطة حفظ Git

- الملفات المتجاهَلة، مثل `.env` أو قواعد البيانات المحلية المدرجة في `.gitignore`.
- أي شيء خارج مجلد المستودع، بما فيه الإعدادات العامة.
- آثار الأوامر: تغييرات قاعدة البيانات، والرسائل المرسلة، والإصدارات المنشورة، والحزم المثبتة.
- الـ commits المدفوعة بالفعل، والتي قد يكون آخرون سحبوها.
- سر مسرَّب. حذف الملف لا يجعل المفتاح آمنًا من جديد؛ ألغِه.

لهذه الحالات يأتي الدفاع مبكرًا. قيّد ما يمكن للأداة تشغيله، وأبعد الاعتمادات الحقيقية عنها. وقد يحاول نص تقرؤه الأداة توجيهها أيضًا، وهو ما تشرحه صفحة [حقن الأوامر](@guide:prompt-injection). والعادات العامة في [استخدام الذكاء الاصطناعي بأمان](@guide:safety).

## نظرة أعمق: نقاط الحفظ المدمجة وقواعد المشروع

تحتفظ بعض الأدوات بنقاط استعادة خاصة بها. تقول [صفحة checkpointing](https://code.claude.com/docs/en/checkpointing) في Claude Code إن `/rewind` يستعيد الملفات المعدلة عبر أدوات تحرير الملفات فيه. الملف الذي غيرته أوامر shell وحدها لا يُتتبَّع، وتنص الصفحة على أن نقاط الحفظ ليست بديلًا عن نظام إدارة الإصدارات. وتختلف الأدوات الأخرى، فاقرأ توثيقها قبل الاعتماد على زر التراجع.

يمكنك أيضًا كتابة قواعد Git حيث تقرؤها الأداة، مثل «لا تنفذ commit أو push دون أن تسأل». يبين [دليل إعداد CLAUDE.md](@guide:claude-md-project-setup) الطريقة لإحدى الأدوات. التعليمة ليست قفلًا، فافحص `git log` بعدها على أي حال. وتجمع [بطاقة Claude Code المرجعية](@res:claude-code) أوامر الجلسة بجانب عادات Git.

## الأسئلة الشائعة

### هل أحتاج إلى GitHub لهذا؟

لا. كل أمر هنا يعمل في مستودع محلي بدأته بـ `git init`. المستودع البعيد يضيف نسخة في مكان آخر تفيد إن تعطل قرصك، لكنه يحوي ما دفعته فقط.

### ما الفرق بين restore وrevert وreset؟

`restore` يغير محتوى الملفات. `revert` يضيف commit جديدًا يلغي سابقًا. `reset` ينقل مؤشر الفرع، ومع `--hard` يكتب فوق ملفاتك أيضًا.

### هل أسمح لأداة الذكاء الاصطناعي بتشغيل أوامر Git؟

أوامر القراءة مثل `git status` و`git diff` منخفضة الخطر. فكر قبل السماح بـ `commit`، وكن صارمًا مع `push` و`reset` و`clean`، لأن آثارها أصعب عكسًا أو مستحيلة العكس.

### هل يمكنني التراجع إن نسيت إنشاء نقطة حفظ؟

جزئيًا. يمكن إعادة الملفات المتتبَّعة إلى آخر commit، لكن ذلك يتخلص أيضًا من عملك غير المحفوظ فيها. شغّل `git stash push -u` أولًا حتى لا يضيع شيء، ثم انتقِ ما تحتاجه.
