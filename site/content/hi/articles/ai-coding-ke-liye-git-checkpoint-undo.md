---
id: git-for-ai-coding
title: AI कोडिंग के लिए Git: चेकपॉइंट और सुरक्षित Undo
description: AI कोडिंग टूल के लिए Git की बुनियाद: एजेंट चलने से पहले चेकपॉइंट commit करें, फिर सही कमांड से बदलाव, नई फ़ाइलें या गलत commit पलटें।
order: 220
category: workflows
tags: Git|कोडिंग
tagkeys: git|coding
flow: चेकपॉइंट>टूल को काम करने दें>diff पढ़ें>रखें या पलटें>पुष्टि करें
glance: टूल से पहले=branch पर commit|नई फ़ाइलें=restore उन्हें छोड़ देता है|कभी कवर नहीं=ignored फ़ाइलें
anchors: AI कोडिंग के लिए git|AI के कोड बदलाव undo करें|AI से पहले git checkpoint|git restore बनाम revert
sources: git-restore|https://git-scm.com/docs/git-restore;;git-stash|https://git-scm.com/docs/git-stash;;git-revert|https://git-scm.com/docs/git-revert;;git-reset|https://git-scm.com/docs/git-reset;;git-clean|https://git-scm.com/docs/git-clean;;git-reflog|https://git-scm.com/docs/git-reflog;;git-diff|https://git-scm.com/docs/git-diff;;Claude Code: Checkpointing|https://code.claude.com/docs/en/checkpointing
related: review-ai-code, claude-code, claude-md-project-setup, api-key-safety
level: शुरुआती
value: स्थिति के हिसाब से undo तालिका, और stdlib Python डेमो जो अस्थायी repository में हर undo कमांड को साबित करता है, यह भी कि वह क्या छोड़ देता है।
format: incident-runbook
opening: direct-answer
date: 2027-02-12
publish_at: 2027-02-12T04:00
verified: 2026-12-05
code_test: run
approved: 2026-12-05 owner standing rule 2026-12-04: web articles publish when QA passes; translation reviewed by a separate AI agent (owner decision 2026-12-05 relayed by coordinating session: no native review)
---
AI कोडिंग टूल सुरक्षित रूप से इस्तेमाल करने के लिए **टूल के छूने से पहले अपनी चालू स्थिति commit करें, अलग branch पर काम करें, diff पढ़ें, फिर रखें या पलटें**। ट्रैक की गई फ़ाइलों के बिना commit वाले बदलावों के लिए `git restore` इस्तेमाल करें। नई फ़ाइलों के लिए पहले `git clean -n` से झलक देखें। पहले से बन चुके commit के लिए `git revert`। commit ही आपका चेकपॉइंट है। जो कुछ Git ट्रैक नहीं करता, वह उसके बाहर है।

यह पेज केवल Git पर है, इसलिए आपके फ़ोल्डर में फ़ाइलें बदलने वाले किसी भी टूल पर लागू होता है। किसी ख़ास टूल की walkthrough के लिए [पहला Claude Code सेशन](@guide:claude-code) देखें। बदलाव अच्छे हैं या नहीं, यह परखने के लिए पढ़ें [AI का लिखा कोड कैसे जाँचें](@guide:review-ai-code)।

## टूल चलने से पहले चेकपॉइंट बनाएँ

प्रोजेक्ट फ़ोल्डर में ये चलाएँ:

```bash
git status
git add -A
git status
git commit -m "checkpoint before AI change"
git switch -c ai-attempt
```

दूसरा `git status` मायने रखता है। `git add -A` हर वह बदलाव stage करता है जो ignore नहीं है, इसलिए commit से पहले सूची पढ़ें। अगर `.env` फ़ाइल, कोई key या बड़ी डेटा फ़ाइल दिखे, तो `git restore --staged <file>` से unstage करें और उसे `.gitignore` में जोड़ें। बिल्कुल नई repository में, जहाँ अभी कोई commit नहीं, उस unstage कमांड के पास बहाल करने को कुछ नहीं होता, इसलिए `git rm --cached <file>` इस्तेमाल करें। [API key सुरक्षित रखने वाली गाइड](@guide:api-key-safety) बताती है कि key पहले ही commit हो गई हो तो क्या करें।

अगर commit करने को कुछ नहीं है, तो आपके पास पहले से चेकपॉइंट है: सबसे नया commit। `git log --oneline -1` से उसका छोटा hash नोट करें। नई branch का मतलब है कि टूल प्रयोग करता रहे, आपकी मुख्य लाइन वैसी ही रहे।

अनुरोध छोटे रखें। हर commit में एक काम से आपके पास लौटने की कई जगहें बनती हैं, बजाय एक बड़े बदलाव के जिसे पूरा लेना या ठुकराना पड़े।

## देखें असल में क्या बदला

```bash
git status --short
git diff HEAD
git diff --staged
```

[git diff मैनुअल](https://git-scm.com/docs/git-diff) के अनुसार सादा `git diff` आपकी फ़ाइलों की तुलना staging area से करता है, `--staged` staging area की पिछले commit से, और `git diff HEAD` दोनों को साथ दिखाता है। इनमें से कोई अनट्रैक्ड फ़ाइलें नहीं दिखाता। बिल्कुल नई फ़ाइल `git status` में दिखती है, diff में नहीं। उसे चिह्नित करने के लिए `git add -N <file>` चलाएँ, तब उसकी सामग्री दिखेगी। **फिर निशान हटाने के लिए `git restore --staged <file>` चलाएँ।** जब तक निशान है, Git फ़ाइल को staging area का हिस्सा मानता है: `git restore --staged --worktree` और `git reset --hard` उसे डिस्क से मिटा देते हैं, और `git stash` फ़ेल होता है।

shell कमांड चलाने वाले टूल खुद commit भी कर सकते हैं। `git log --oneline` भी देखें। अगर काम आपकी branch पर commit हो चुका है, तो `git diff <checkpoint>..HEAD` से चेकपॉइंट से तुलना करें।

## नुकसान के हिसाब से undo चुनें

| स्थिति | कमांड | क्या बचा रहता है |
| --- | --- | --- |
| एक ट्रैक्ड फ़ाइल गलत, commit नहीं हुई | `git restore --staged --worktree -- path` | बाक़ी सारे बदलाव |
| सारे ट्रैक्ड बदलाव गलत | `git restore --staged --worktree -- .` | अनट्रैक्ड और ignored फ़ाइलें |
| अनचाही नई फ़ाइलें | `git clean -nd`, फिर `git clean -fd` | ignored फ़ाइलें |
| अभी तय नहीं, पर साफ़ फ़ोल्डर चाहिए | `git stash push -u` | ignored फ़ाइलें |
| गलत commit, पर इतिहास रहे | `git revert <commit>` | बाद के commits |
| पुराने commit से एक फ़ाइल चाहिए | `git restore --source=<commit> -- path` | staging area |
| पूरी branch बेकार निकली | commit या stash करें, फिर `git switch -` | वह branch, जिसे बाद में देख सकते हैं |

### बिना commit वाले बदलाव

[`git restore`](https://git-scm.com/docs/git-restore) बिना विकल्प के working tree को staging area से बहाल करता है। अगर टूल ने अपने बदलाव पहले ही stage कर दिए हैं, तो stage वाला रूप लौटेगा, आपका चेकपॉइंट नहीं। `--staged --worktree` जोड़ने से दोनों पिछले commit से रीसेट होते हैं। stage हो चुकी नई फ़ाइल इस कमांड से मिट जाती है, क्योंकि पिछले commit में वह नहीं है। यह आपके अपने बिना commit वाले बदलावों को भी ओवरराइट करता है, इसीलिए चेकपॉइंट पहले आता है।

### नई फ़ाइलें

restore करने से अनट्रैक्ड फ़ाइलें नहीं हटतीं। [`git clean`](https://git-scm.com/docs/git-clean) हटाता है, स्थायी रूप से। हमेशा `git clean -nd` का dry run चलाएँ और हर नाम पढ़ें। `-x` यूँ ही न जोड़ें: वह ignored फ़ाइलें भी हटा देता है, जहाँ अक्सर स्थानीय सेटिंग्स रहती हैं।

### मिटाने के बजाय अलग रख दें

[`git stash push -u`](https://git-scm.com/docs/git-stash) ट्रैक्ड बदलाव और अनट्रैक्ड फ़ाइलें सहेजकर फ़ोल्डर साफ़ कर देता है। `git stash pop` से वापस लाएँ। pop में conflict हो तो Git stash प्रविष्टि रखे रहता है, इसलिए सुलझाते समय कुछ नहीं खोता।

### Commits

[`git revert`](https://git-scm.com/docs/git-revert) एक नया commit दर्ज करता है जो पहले वाले को उलट देता है। इसके लिए working tree साफ़ होना चाहिए। चूँकि इतिहास में सिर्फ़ जुड़ता है, push हो चुके काम के लिए यही सही विकल्प है।

[`git reset --hard <commit>`](https://git-scm.com/docs/git-reset) branch को पीछे ले जाता है और ट्रैक्ड फ़ाइलें ओवरराइट करता है। बिना commit वाले बदलाव खो जाते हैं। मैनुअल यह भी चेताता है कि यह अनट्रैक्ड फ़ाइलें भी ओवरराइट कर सकता है। इसे तभी चलाएँ जब `git status` देख लिया हो और सचमुच यही चाहते हों।

## छूटा हुआ commit वापस पाएँ

अगर reset से कोई commit हट गया हो, तो [reflog](https://git-scm.com/docs/git-reflog) देखें:

```bash
git reflog
git branch rescue "HEAD@{1}"
```

`HEAD@{1}` का मतलब है कि HEAD एक चाल पहले कहाँ था। ज़्यादा चालों के बाद सूची से सही पंक्ति चुनें। reflog आपके clone में स्थानीय होता है और प्रविष्टियाँ समाप्त होती हैं; मैनुअल पहुँच से बाहर प्रविष्टियों के लिए डिफ़ॉल्ट 30 दिन और पहुँच वाली के लिए 90 दिन बताता है। यह commits में मदद करता है। जो काम आपने कभी commit ही नहीं किया, उसका यह बैकअप नहीं।

## अस्थायी repository में साबित करें

इसे `undo_demo.py` नाम से सेव करें। इसे Python और `git` प्रोग्राम चाहिए, यह सिर्फ़ standard library इस्तेमाल करता है, ऑफ़लाइन चलता है, अपना अस्थायी फ़ोल्डर बनाता है और अंत में मिटा देता है। यह आपकी global Git सेटिंग्स को अनदेखा करता है और आपके प्रोजेक्ट को कभी नहीं छूता।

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

`python3 undo_demo.py` चलाएँ। सफल रन यह छापता है:

```text
restore: tracked file is back, new file is still there
clean preview: Would remove extra.py
stash -u: new file parked, ignored .env untouched
revert: content undone, history now has 3 commits
reflog: the dropped commit is saved on branch 'rescue'
ignored .env was never restored by any step
```

आख़िरी पंक्ति देखें। स्क्रिप्ट ने `.env` बदला और कोई भी कदम पुराना मान वापस नहीं लाया, क्योंकि Git के पास वह कभी था ही नहीं। अगर कोई सेटिंग फ़ाइल अहम है, तो जोखिम वाले सेशन से पहले उसकी कॉपी प्रोजेक्ट के बाहर रखें।

## Git चेकपॉइंट क्या कवर नहीं करता

- ignored फ़ाइलें, जैसे `.env` या `.gitignore` में लिखे स्थानीय डेटाबेस।
- repository फ़ोल्डर के बाहर की हर चीज़, global कॉन्फ़िगरेशन सहित।
- कमांड के असर: डेटाबेस बदलाव, भेजी गई ईमेल, deploy हुए release, इंस्टॉल पैकेज।
- पहले से push हो चुके commits, जिन्हें दूसरों ने fetch किया हो सकता है।
- लीक हुआ secret। फ़ाइल हटाने से key दोबारा सुरक्षित नहीं होती; उसे revoke करें।

इनके लिए बचाव पहले करना होता है। सीमित करें कि टूल क्या चला सकता है, और असली credentials उससे दूर रखें। टूल जो टेक्स्ट पढ़ता है वह भी उसे बहकाने की कोशिश कर सकता है, जिसे [Prompt Injection](@guide:prompt-injection) वाला पेज समझाता है। सामान्य आदतें [AI के सुरक्षित इस्तेमाल](@guide:safety) में हैं।

## गहराई में: अंदर बने चेकपॉइंट और प्रोजेक्ट नियम

कुछ टूल अपने restore point रखते हैं। Claude Code का [checkpointing पेज](https://code.claude.com/docs/en/checkpointing) कहता है कि `/rewind` उसके file editing tools से बदली गई फ़ाइलें बहाल करता है। जो फ़ाइल सिर्फ़ shell कमांड से बदली हो, वह ट्रैक नहीं होती, और पेज कहता है कि चेकपॉइंट version control का विकल्प नहीं हैं। दूसरे टूल अलग होते हैं, इसलिए undo बटन पर भरोसा करने से पहले उनका दस्तावेज़ पढ़ें।

आप अपने Git नियम वहाँ भी लिख सकते हैं जहाँ टूल पढ़ता है, जैसे "बिना पूछे commit या push मत करो"। [CLAUDE.md सेटअप गाइड](@guide:claude-md-project-setup) एक टूल के लिए तरीक़ा दिखाती है। निर्देश कोई ताला नहीं है, इसलिए बाद में `git log` फिर भी देखें। [Claude Code चीट-शीट](@res:claude-code) में सेशन कमांड और Git आदतें साथ-साथ हैं।

## अक्सर पूछे जाने वाले सवाल

### क्या इसके लिए GitHub चाहिए?

नहीं। यहाँ का हर कमांड `git init` से शुरू की गई स्थानीय repository में चलता है। remote कहीं और एक कॉपी जोड़ता है, जो डिस्क ख़राब होने पर मदद करती है, पर उसमें वही होता है जो आपने push किया।

### restore, revert और reset में क्या फ़र्क़ है?

`restore` फ़ाइल की सामग्री बदलता है। `revert` नया commit जोड़ता है जो पहले वाले को रद्द करता है। `reset` branch pointer को हिलाता है, और `--hard` के साथ आपकी फ़ाइलें भी ओवरराइट करता है।

### क्या AI टूल को Git कमांड चलाने देने चाहिए?

`git status` और `git diff` जैसे पढ़ने वाले कमांड कम जोखिम वाले हैं। `commit` की अनुमति सोचकर दें, और `push`, `reset` तथा `clean` पर सख़्त रहें, क्योंकि उनके असर पलटना कठिन या असंभव है।

### चेकपॉइंट बनाना भूल गया तो क्या बदलाव पलट सकता हूँ?

आंशिक रूप से। ट्रैक्ड फ़ाइलें पिछले commit पर लौट सकती हैं, पर इससे उनमें आपका अपना बिना commit वाला काम भी चला जाता है। पहले `git stash push -u` चलाएँ ताकि कुछ न खोए, फिर ज़रूरत की चीज़ें चुनें।
