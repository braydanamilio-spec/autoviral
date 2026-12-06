---
id: schedule-scripts
title: Script को तय समय पर मुफ़्त चलाएँ: एक Runbook
seo_title: Script को तय समय पर मुफ़्त चलाएँ: एक Runbook
description: cron, launchd, Task Scheduler या GitHub Actions से script शेड्यूल करें, log और heartbeat जोड़ें, और job चुपचाप रुक जाए तो runbook अपनाएँ।
order: 232
category: workflows
tags: cron जॉब|काम शेड्यूल करना|स्क्रिप्टिंग
tagkeys: cron|task-scheduling|scripting
flow: हाथ से चलाएँ>log और lock जोड़ें>शेड्यूलर चुनें>अभी परखें>heartbeat पर नज़र रखें
glance: लागत=अपने कंप्यूटर पर मुफ़्त|मुख्य जोखिम=चुपचाप विफलता|पहले जाँचें=क्या मशीन जागी थी
anchors: script को schedule पर चलाना|शुरुआती लोगों के लिए cron job|Python script शेड्यूल करें|launchd बनाम cron
sources: crontab(5) manual page|https://man7.org/linux/man-pages/man5/crontab.5.html;;Apple: scheduling timed jobs (archived)|https://developer.apple.com/library/archive/documentation/MacOSX/Conceptual/BPSystemStartup/Chapters/ScheduledJobs.html;;GitHub Docs: schedule event|https://docs.github.com/en/actions/reference/workflows-and-actions/events-that-trigger-workflows#schedule;;GitHub Docs: Actions billing|https://docs.github.com/en/billing/concepts/product-billing/github-actions
related: automation, api-key-safety, ai-crawlers, rate-limit-429, git-for-ai-coding
level: शुरुआती
value: lock, log और पुरानेपन की जाँच वाला चलाने लायक stdlib job wrapper, और न चलने वाले job के लिए लक्षण-दर-लक्षण runbook।
format: incident-runbook
opening: question
date: 2027-02-26
publish_at: 2027-02-26T04:00
verified: 2026-12-05
code_test: run
approved: 2026-12-05 owner standing rule 2026-12-04: web articles publish when QA passes; translation reviewed by a separate AI agent (owner decision 2026-12-05 relayed by coordinating session: no native review)
---

सर्वर का पैसा दिए बिना हर सुबह script कैसे चलाएँ? वही शेड्यूलर इस्तेमाल करें जो आपके सिस्टम में पहले से है: Linux पर **cron**, Mac पर **launchd**, Windows पर **Task Scheduler**। अगर आपका कंप्यूटर अक्सर बंद रहता है, तो शेड्यूल किया हुआ GitHub Actions workflow वह मुफ़्त विकल्प है जिसे देखना चाहिए। हर हाल में script को पूरे path से बुलाएँ, log लिखें, और आख़िरी सफलता का रिकॉर्ड रखें ताकि उसके रुकने पर आपको पता चले।

नीचे वाला Python wrapper हमने चलाकर देखा है। cron, launchd, Task Scheduler और GitHub Actions के टुकड़े लिंक किए गए दस्तावेज़ों और manual पन्नों के अनुसार हैं, पर हमने उन्हें शेड्यूल किए गए job के रूप में नहीं चलाया, इसलिए हर एक को अपने सिस्टम पर परखें।

यह पन्ना एक runbook है। पहले आप job ऐसे लगाते हैं कि विफलता दिखे। फिर जब कुछ गड़बड़ हो, तो लक्षण से कारण की ओर बढ़ते हैं।

## तय करें कि job कहाँ चलेगा

| विकल्प | किसके लिए अच्छा | मुख्य पेच |
| --- | --- | --- |
| cron | हमेशा चालू रहने वाली Linux मशीनें | सोते समय छूटे रन छोड़ दिए जाते हैं |
| launchd | macOS | property list फ़ाइल ज़्यादा लंबी होती है |
| Task Scheduler | Windows | खाता और logon सेटिंग मायने रखती हैं |
| GitHub Actions | वे job जिन्हें लोकल फ़ाइलें नहीं चाहिए | रन देर से हो सकते हैं या छूट सकते हैं |

अगर job आपके लैपटॉप की फ़ाइलें पढ़ता है, तो उसे लैपटॉप पर ही रखें। अगर वह केवल सार्वजनिक web सेवाओं को बुलाता है, तो hosted runner काम कर सकता है। बिना कोड के ऐप जोड़ने वाले flows के लिए, script लिखने से पहले ही पढ़ें कि AI automation कैसे काम करता है। पहला automation planner आपको trigger, चरण और विफलता की योजना लिखने में मदद करता है।

## शेड्यूल से पहले: job को बिना निगरानी चलने लायक सुरक्षित बनाएँ

शेड्यूलर आपकी script तब चलाता है जब कोई देख नहीं रहा होता। पहले ये बातें जाँचें:

- वह किसी भी folder से चलती है, क्योंकि path अपनी जगह से बनाती है।
- वह कभी keyboard input का इंतज़ार नहीं करती।
- विफल होने पर वह शून्य से अलग exit code देती है।
- एक ही दिन में दो बार चलने पर कोई नुकसान नहीं करती।
- वह secrets किसी सुरक्षित जगह से पढ़ती है, command line से नहीं। देखें [API key सुरक्षित कैसे रखें](@guide:api-key-safety)।

नीचे वाला wrapper वे हिस्से सँभालता है जिन्हें लोग अक्सर छोड़ देते हैं। वह lock लेता है ताकि दो प्रतियाँ एक साथ न चलें। वह rotation के साथ log लिखता है, ताकि फ़ाइल हमेशा बढ़ती न रहे। वह आख़िरी सफलता दर्ज करता है, और बता सकता है कि वह रिकॉर्ड बहुत पुराना हो गया है। इसे `job.py` नाम से सहेजें और `python3 job.py` चलाएँ। यह केवल standard library इस्तेमाल करता है और इसे नेटवर्क नहीं चाहिए।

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

यह छापता है:

```text
before first run, stale: True
good run exit: 0
after success, stale: False
two days later, stale: True
bad run exit: 1
overlap exit: 2
```

असली इस्तेमाल के लिए demo वाले हिस्से की जगह अपना काम रखें। `Path(__file__).resolve().parent` जैसा तय folder इस्तेमाल करें, और अंत में `raise SystemExit(run_job(my_task, folder))` लिखें। रोज़ के job को 26 घंटे की सीमा से जाँचा जा सकता है, जिससे थोड़ी गुंजाइश रहती है। [RotatingFileHandler दस्तावेज़](https://docs.python.org/3/library/logging.handlers.html) आकार की दोनों सेटिंग समझाता है।

## Linux पर cron लगाएँ

अपनी तालिका `crontab -e` से खोलें। हर पंक्ति में समय के पाँच खाने और फिर command होती है: मिनट, घंटा, महीने का दिन, महीना, हफ़्ते का दिन। यह पंक्ति हर दिन 06:17 पर चलती है:

```text
17 6 * * * /usr/bin/python3 /home/you/jobs/job.py >> /home/you/jobs/cron.log 2>&1
```

[crontab manual](https://man7.org/linux/man-pages/man5/crontab.5.html) कुछ जानने लायक फंदे बताता है। command में बिना escape वाला `%` नई पंक्ति बन जाता है, इसलिए `\%` लिखें। आख़िरी पंक्ति नई पंक्ति (newline) पर ख़त्म होनी चाहिए। अगर आप महीने का दिन और हफ़्ते का दिन दोनों सीमित करते हैं, तो किसी एक के मिलने पर job चलता है। cron `SHELL` को भी `/bin/sh` रखता है, उस shell को नहीं जिसमें आप टाइप करते हैं। अपने terminal के `PATH` पर भरोसा न करें: पूरे path दें, जो `which python3` से मिलते हैं।

## Mac पर launchd लगाएँ

Apple की [समयबद्ध job पर पुरानी (archived) गाइड](https://developer.apple.com/library/archive/documentation/MacOSX/Conceptual/BPSystemStartup/Chapters/ScheduledJobs.html) launchd को तरजीह देती है और cron को deprecated कहती है। इसे अपने path के साथ `~/Library/LaunchAgents/local.daily-job.plist` नाम से सहेजें:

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

इसे `launchctl bootstrap gui/$(id -u) ~/Library/LaunchAgents/local.daily-job.plist` से load करें। `launchctl kickstart gui/$(id -u)/local.daily-job` से तुरंत शुरू करें। `launchctl print` और उसी target से इसकी जाँच करें। उस target के साथ `launchctl bootout` इसे हटा देता है।

macOS किसी background job को आपके Desktop, Documents या Downloads folder पढ़ने से रोक सकता है, इसलिए script और उसकी फ़ाइलें कहीं और रखें, जैसे `~/jobs`।

macOS के `launchd.plist` manual के अनुसार, नींद के दौरान छूटा calendar job Mac के जागने पर शुरू होता है। `StartInterval` वाला job वह मौका खो देता है। Mac बंद होने पर दोनों में से कोई नहीं चलता।

## Windows पर Task Scheduler लगाएँ

command prompt से यह एक रोज़ाना task बनाता है:

```text
schtasks /create /tn DailyJob /tr "C:\Python\python.exe C:\jobs\job.py" /sc daily /st 06:17
schtasks /run /tn DailyJob
schtasks /query /tn DailyJob /v
```

Python का path वही रखें जो `where python` दिखाता है। पहली कोशिश में ऐसे path रखें जिनमें खाली जगह न हो, इससे nested quotes (उद्धरण-चिह्नों के भीतर उद्धरण-चिह्न) से बचेंगे। Microsoft Learn का `schtasks create` संदर्भ बताता है कि `schtasks` फ़ाइल की जगह या password की पुष्टि नहीं करता, इसलिए task बन सकता है और फिर भी कभी काम न करे। `/v` के आउटपुट में **Logon Mode** देखें: `Interactive only` (जो `/it` से सेट होता है) का मतलब है कि task तभी चलता है जब वह user logged on हो। लैपटॉप पर Task Scheduler ऐप भी खोलें और task का **Conditions** टैब (AC power सेटिंग) और **Settings** टैब (छूटे start के बाद task चलाना) जाँचें, वरना बैटरी पर या नींद के दौरान रन बस हो ही न पाए।

## कंप्यूटर बंद हो तो GitHub Actions इस्तेमाल करें

`.github/workflows/` में एक workflow फ़ाइल रखें:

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

[schedule event दस्तावेज़](https://docs.github.com/en/actions/reference/workflows-and-actions/events-that-trigger-workflows#schedule) के अनुसार, time zone न देने पर समय UTC होता है, और सबसे छोटा अंतराल पाँच मिनट है। शेड्यूल वाले रन केवल default branch पर होते हैं। ज़्यादा लोड में, ख़ासकर घंटे की शुरुआत पर, उनमें देरी हो सकती है और कुछ छूट भी सकते हैं। public repository में 60 दिन तक कोई गतिविधि न होने पर शेड्यूल बंद कर दिया जाता है।

लागत पर, [GitHub का billing पन्ना](https://docs.github.com/en/billing/concepts/product-billing/github-actions) कहता है कि public repository के लिए standard hosted runner मुफ़्त हैं। मुफ़्त plan वाली private repository को सीमित मासिक कोटा मिलता है। भरोसा करने से पहले पन्ना देखें। यह उम्मीद न करें कि एक रन की लिखी फ़ाइलें अगले रन में मिलेंगी, इसलिए नतीजे किसी टिकाऊ जगह सहेजें। repository से नए हैं? [Git की बुनियाद](@guide:git-for-ai-coding) से शुरू करें।

## Runbook: job चला ही नहीं

इसी क्रम में चलें और पहला जवाब मिलते ही रुकें।

1. **हाथ से चलाएँ**, ठीक उसी command से जो शेड्यूलर इस्तेमाल करता है। अगर यहीं विफल हो, तो समस्या script की है।
2. **log देखें।** कोई नई पंक्ति न होने का मतलब script शुरू ही नहीं हुई। "skipped" पंक्ति का मतलब lock पकड़ा हुआ था। "failed" पंक्ति के साथ error आती है। "start" हो पर न "done" न "failed", तो वह अब भी चल रही है, अटकी है या बीच में मार दी गई।
3. **मशीन जाँचें।** क्या उस समय वह चालू और जागी थी?
4. **शेड्यूल जाँचें।** time zone और पाँचों खाने पक्के करें।
5. **environment जाँचें।** पूरे path, working folder, user खाता और अनुमतियाँ मिलाएँ।
6. **अभी trigger करें**, शेड्यूलर की अपनी run command से, फिर log दोबारा पढ़ें।

## Runbook: चला, पर गलत काम किया

| लक्षण | संभावित कारण | पहला कदम |
| --- | --- | --- |
| "command not found" | शेड्यूलर में छोटा `PATH` | पूरे path दें |
| "file not found" | अलग working folder | `__file__` से path बनाएँ |
| हमेशा "skipped" | मारे गए रन का बचा हुआ lock | पक्का करें कि कुछ चल नहीं रहा, lock हटाएँ |
| केवल हाथ से चलता है | variables या अनुमतियाँ गायब | user और variables के नाम log करें, मान कभी नहीं |
| web calls झुंड में विफल | Rate limit | [backoff के साथ retry](@guide:rate-limit-429) जोड़ें |
| दोहरा आउटपुट | दो शेड्यूलर में वही job | एक हटाएँ |

हर सुधार के बाद एक रन trigger करें और log पढ़ें। एक पंक्ति में लिखें कि क्या टूटा और आपने क्या बदला।

## गहराई में

heartbeat फ़ाइल तभी मदद करती है जब कोई उसे पढ़े। एक दूसरा, सरल शेड्यूल job `is_stale` बुलाकर आपको सूचना दे सकता है। अगर दोनों एक ही कंप्यूटर पर हैं, तो उसके रुकने पर दोनों रुकते हैं। किसी भी ज़रूरी चीज़ के लिए जाँच को अलग मशीन या सेवा पर रखें।

यहाँ का lock जानबूझकर सरल है। वह एक घंटे से पुराने lock को छोड़ा हुआ मानता है, इसलिए आपका job ज़्यादा देर चल सकता है तो यह सीमा बढ़ाएँ। दो process पुराना lock हटाने की होड़ भी लगा सकते हैं। अगर एक साथ चलने से डेटा खराब होगा, तो database transaction या ऑपरेटिंग सिस्टम का lock इस्तेमाल करें।

daylight saving के बदलाव से कोई स्थानीय समय दो बार आ सकता है या आए ही नहीं। बदलाव वाले घंटों से दूर शेड्यूल करने, या UTC इस्तेमाल करने से यह सवाल ही नहीं उठता।

## मुख्य बातें

- पहले शेड्यूलर वाली ठीक उसी command से script हाथ से चलाएँ।
- शुरुआत, नतीजा और आख़िरी सफलता log करें।
- मानकर चलें कि मशीन सो सकती है, और तय करें कि छूटा रन मायने रखता है या नहीं।
- AI की लिखी किसी भी script को बिना निगरानी छोड़ने से पहले इस [code review routine](@guide:review-ai-code) से जाँचें।

## अक्सर पूछे जाने वाले सवाल

### क्या कंप्यूटर सोया हो तो cron job चलता है?

Apple की गाइड के अनुसार, साधारण cron उसे छोड़ देता है और अगले तय समय का इंतज़ार करता है। macOS पर launchd का calendar job जागने के बाद चलता है। मशीन बंद हो तो दोनों नहीं चलते।

### Mac पर cron बेहतर है या launchd?

Apple launchd की सलाह देता है। जल्दी के निजी प्रयोग के लिए cron अब भी ठीक है, पर calendar job में launchd नींद को बेहतर सँभालता है।

### क्या बिना सर्वर के Python script मुफ़्त में शेड्यूल कर सकते हैं?

हाँ। अपने कंप्यूटर का शेड्यूलर, या ऊपर बताई सीमाओं के भीतर शेड्यूल किया GitHub Actions workflow इस्तेमाल करें।

### कैसे पता चले कि शेड्यूल job चुपचाप रुक गया है?

हर सफलता का समय दर्ज करें और कहीं और से उसकी उम्र जाँचें। errors का खाली inbox यह साबित नहीं करता कि job चला।

→ [API key सुरक्षित कैसे रखें और लीक होने पर क्या करें](@guide:api-key-safety) · [AI कोडिंग के लिए Git: चेकपॉइंट और सुरक्षित Undo](@guide:git-for-ai-coding) · [सुरक्षित AI इस्तेमाल चेकलिस्ट (प्रिंट के लिए)](@res:safety)
