---
id: schedule-scripts
title: स्क्रिप्ट को तय समय पर मुफ़्त चलाएँ: एक रनबुक
seo_title: स्क्रिप्ट को तय समय पर मुफ़्त चलाएँ: एक रनबुक
description: cron, launchd, Task Scheduler या GitHub Actions से स्क्रिप्ट शेड्यूल करें, लॉग और हार्टबीट जोड़ें, और जॉब चुपचाप रुक जाए तो रनबुक अपनाएँ।
order: 232
category: workflows
tags: cron जॉब|काम शेड्यूल करना|स्क्रिप्टिंग
tagkeys: cron|टास्क-scheduling|scripting
flow: हाथ से चलाएँ>लॉग और लॉक जोड़ें>शेड्यूलर चुनें>अभी परखें>हार्टबीट पर नज़र रखें
glance: लागत=अपने कंप्यूटर पर मुफ़्त|मुख्य जोखिम=चुपचाप विफलता|पहले जाँचें=क्या मशीन जागी थी
anchors: स्क्रिप्ट को schedule पर चलाना|शुरुआती लोगों के लिए cron जॉब|Python स्क्रिप्ट शेड्यूल करें|launchd बनाम cron
sources: crontab(5) manual page|https://man7.org/linux/man-pages/man5/crontab.5.html;;Apple: scheduling timed jobs (archived)|https://developer.apple.com/library/archive/documentation/MacOSX/Conceptual/BPSystemStartup/Chapters/ScheduledJobs.html;;GitHub Docs: schedule event|https://docs.github.com/en/actions/reference/workflows-and-actions/events-that-trigger-workflows#schedule;;GitHub Docs: Actions billing|https://docs.github.com/en/billing/concepts/product-billing/github-actions
related: automation, api-key-safety, ai-crawlers, rate-limit-429, git-for-ai-coding
level: शुरुआती
value: लॉक, लॉग और पुरानेपन की जाँच वाला चलाने लायक स्टैंडर्ड लाइब्रेरी जॉब रैपर, और न चलने वाले जॉब के लिए लक्षण-दर-लक्षण रनबुक।
format: incident-runbook
opening: question
date: 2027-02-26
publish_at: 2027-02-26T04:00
verified: 2026-12-05
code_test: run
approved: 2026-12-05 owner standing rule 2026-12-04: web articles publish when QA passes; translation reviewed by a separate AI agent (owner decision 2026-12-05 relayed by coordinating session: no native review)
---

सर्वर का पैसा दिए बिना हर सुबह स्क्रिप्ट कैसे चलाएँ? वही शेड्यूलर इस्तेमाल करें जो आपके सिस्टम में पहले से है: Linux पर **cron**, Mac पर **launchd**, Windows पर **Task Scheduler**। अगर आपका कंप्यूटर अक्सर बंद रहता है, तो शेड्यूल किया हुआ GitHub Actions वर्कफ़्लो वह मुफ़्त विकल्प है जिसे देखना चाहिए। हर हाल में स्क्रिप्ट को पूरे पाथ से बुलाएँ, लॉग लिखें, और आख़िरी सफलता का रिकॉर्ड रखें ताकि उसके रुकने पर आपको पता चले।

नीचे वाला Python रैपर हमने चलाकर देखा है। cron, launchd, Task Scheduler और GitHub Actions के टुकड़े लिंक किए गए दस्तावेज़ों और मैनुअल पन्नों के अनुसार हैं, पर हमने उन्हें शेड्यूल किए गए जॉब के रूप में नहीं चलाया, इसलिए हर एक को अपने सिस्टम पर परखें।

यह पन्ना एक रनबुक है। पहले आप जॉब ऐसे लगाते हैं कि विफलता दिखे। फिर जब कुछ गड़बड़ हो, तो लक्षण से कारण की ओर बढ़ते हैं।

## तय करें कि जॉब कहाँ चलेगा

| विकल्प | किसके लिए अच्छा | मुख्य पेच |
| --- | --- | --- |
| cron | हमेशा चालू रहने वाली Linux मशीनें | सोते समय छूटे रन छोड़ दिए जाते हैं |
| launchd | macOS | प्रॉपर्टी लिस्ट फ़ाइल ज़्यादा लंबी होती है |
| Task Scheduler | Windows | खाता और logon सेटिंग मायने रखती हैं |
| GitHub Actions | वे जॉब जिन्हें लोकल फ़ाइलें नहीं चाहिए | रन देर से हो सकते हैं या छूट सकते हैं |

अगर जॉब आपके लैपटॉप की फ़ाइलें पढ़ता है, तो उसे लैपटॉप पर ही रखें। अगर वह केवल सार्वजनिक वेब सेवाओं को बुलाता है, तो होस्टेड रनर काम कर सकता है। बिना कोड के ऐप जोड़ने वाले फ़्लो के लिए, स्क्रिप्ट लिखने से पहले ही पढ़ें कि [AI ऑटोमेशन कैसे काम करता है](@guide:automation)। [पहला ऑटोमेशन प्लानर](@res:automation) आपको ट्रिगर, चरण और विफलता की योजना लिखने में मदद करता है।

## शेड्यूल से पहले: जॉब को बिना निगरानी चलने लायक सुरक्षित बनाएँ

शेड्यूलर आपकी स्क्रिप्ट तब चलाता है जब कोई देख नहीं रहा होता। पहले ये बातें जाँचें:

- वह किसी भी फ़ोल्डर से चलती है, क्योंकि पाथ अपनी जगह से बनाती है।
- वह कभी कीबोर्ड इनपुट का इंतज़ार नहीं करती।
- विफल होने पर वह शून्य से अलग एग्ज़िट कोड देती है।
- एक ही दिन में दो बार चलने पर कोई नुकसान नहीं करती।
- वह सीक्रेट किसी सुरक्षित जगह से पढ़ती है, कमांड लाइन से नहीं। देखें [API key सुरक्षित कैसे रखें](@guide:api-key-safety)।

नीचे वाला रैपर वे हिस्से सँभालता है जिन्हें लोग अक्सर छोड़ देते हैं। वह लॉक लेता है ताकि दो प्रतियाँ एक साथ न चलें। वह रोटेशन के साथ लॉग लिखता है, ताकि फ़ाइल हमेशा बढ़ती न रहे। वह आख़िरी सफलता दर्ज करता है, और बता सकता है कि वह रिकॉर्ड बहुत पुराना हो गया है। इसे `job.py` नाम से सहेजें और `python3 job.py` चलाएँ। यह केवल स्टैंडर्ड लाइब्रेरी इस्तेमाल करता है और इसे नेटवर्क नहीं चाहिए।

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

असली इस्तेमाल के लिए डेमो वाले हिस्से की जगह अपना काम रखें। `Path(__file__).resolve().parent` जैसा तय फ़ोल्डर इस्तेमाल करें, और अंत में `raise SystemExit(run_job(my_task, folder))` लिखें। रोज़ के जॉब को 26 घंटे की सीमा से जाँचा जा सकता है, जिससे थोड़ी गुंजाइश रहती है। [RotatingFileHandler दस्तावेज़](https://docs.python.org/3/library/logging.handlers.html) आकार की दोनों सेटिंग समझाता है।

## Linux पर cron लगाएँ

अपनी तालिका `crontab -e` से खोलें। हर पंक्ति में समय के पाँच खाने और फिर कमांड होती है: मिनट, घंटा, महीने का दिन, महीना, हफ़्ते का दिन। यह पंक्ति हर दिन 06:17 पर चलती है:

```text
17 6 * * * /usr/bin/python3 /home/you/jobs/job.py >> /home/you/jobs/cron.log 2>&1
```

[crontab मैनुअल](https://man7.org/linux/man-pages/man5/crontab.5.html) कुछ जानने लायक फंदे बताता है। कमांड में बिना escape वाला `%` नई पंक्ति बन जाता है, इसलिए `\%` लिखें। आख़िरी पंक्ति नई पंक्ति (newline) पर ख़त्म होनी चाहिए। अगर आप महीने का दिन और हफ़्ते का दिन दोनों सीमित करते हैं, तो किसी एक के मिलने पर जॉब चलता है। cron `SHELL` को भी `/bin/sh` रखता है, उस शेल को नहीं जिसमें आप टाइप करते हैं। अपने terminal के `PATH` पर भरोसा न करें: पूरे पाथ दें, जो `which python3` से मिलते हैं।

## Mac पर launchd लगाएँ

Apple की [समयबद्ध जॉब पर पुरानी (archived) गाइड](https://developer.apple.com/library/archive/documentation/MacOSX/Conceptual/BPSystemStartup/Chapters/ScheduledJobs.html) launchd को तरजीह देती है और cron को अप्रचलित कहती है। इसे अपने पाथ के साथ `~/Library/LaunchAgents/local.daily-job.plist` नाम से सहेजें:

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

इसे `launchctl bootstrap gui/$(id -u) ~/Library/LaunchAgents/local.daily-job.plist` से लोड करें। `launchctl kickstart gui/$(id -u)/local.daily-job` से तुरंत शुरू करें। `launchctl print` और उसी टार्गेट से इसकी जाँच करें। उस टार्गेट के साथ `launchctl bootout` इसे हटा देता है।

macOS किसी बैकग्राउंड जॉब को आपके Desktop, Documents या Downloads फ़ोल्डर पढ़ने से रोक सकता है, इसलिए स्क्रिप्ट और उसकी फ़ाइलें कहीं और रखें, जैसे `~/jobs`।

macOS के `launchd.plist` मैनुअल के अनुसार, नींद के दौरान छूटा कैलेंडर वाला जॉब Mac के जागने पर शुरू होता है। `StartInterval` वाला जॉब वह मौक़ा खो देता है। Mac बंद होने पर दोनों में से कोई नहीं चलता।

## Windows पर Task Scheduler लगाएँ

कमांड प्रॉम्प्ट से यह एक रोज़ाना टास्क बनाता है:

```text
schtasks /create /tn DailyJob /tr "C:\Python\python.exe C:\jobs\job.py" /sc daily /st 06:17
schtasks /run /tn DailyJob
schtasks /query /tn DailyJob /v
```

Python का पाथ वही रखें जो `where python` दिखाता है। पहली कोशिश में ऐसे पाथ रखें जिनमें खाली जगह न हो, इससे नेस्टेड उद्धरण-चिह्न से बचेंगे। Microsoft Learn का `schtasks create` संदर्भ बताता है कि `schtasks` फ़ाइल की जगह या पासवर्ड की पुष्टि नहीं करता, इसलिए टास्क बन सकता है और फिर भी कभी काम न करे। `/v` के आउटपुट में **Logon Mode** देखें: `Interactive only` (जो `/it` से सेट होता है) का मतलब है कि टास्क तभी चलता है जब वह यूज़र logged on हो। लैपटॉप पर Task Scheduler ऐप भी खोलें और टास्क का **Conditions** टैब (AC power सेटिंग) और **Settings** टैब (छूटे start के बाद टास्क चलाना) जाँचें, वरना बैटरी पर या नींद के दौरान रन बस हो ही न पाए।

## कंप्यूटर बंद हो तो GitHub Actions इस्तेमाल करें

`.github/workflows/` में एक वर्कफ़्लो फ़ाइल रखें:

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

[schedule event दस्तावेज़](https://docs.github.com/en/actions/reference/workflows-and-actions/events-that-trigger-workflows#schedule) के अनुसार, टाइम ज़ोन न देने पर समय UTC होता है, और सबसे छोटा अंतराल पाँच मिनट है। शेड्यूल वाले रन केवल डिफ़ॉल्ट ब्रांच पर होते हैं। ज़्यादा लोड में, ख़ासकर घंटे की शुरुआत पर, उनमें देरी हो सकती है और कुछ छूट भी सकते हैं। पब्लिक रिपॉज़िटरी में 60 दिन तक कोई गतिविधि न होने पर शेड्यूल बंद कर दिया जाता है।

लागत पर, [GitHub का billing पन्ना](https://docs.github.com/en/billing/concepts/product-billing/github-actions) कहता है कि पब्लिक रिपॉज़िटरी के लिए स्टैंडर्ड होस्टेड रनर मुफ़्त हैं। मुफ़्त प्लान वाली प्राइवेट रिपॉज़िटरी को सीमित मासिक कोटा मिलता है। भरोसा करने से पहले पन्ना देखें। यह उम्मीद न करें कि एक रन की लिखी फ़ाइलें अगले रन में मिलेंगी, इसलिए नतीजे किसी टिकाऊ जगह सहेजें। रिपॉज़िटरी से नए हैं? [Git की बुनियाद](@guide:git-for-ai-coding) से शुरू करें।

## रनबुक: जॉब चला ही नहीं

इसी क्रम में चलें और पहला जवाब मिलते ही रुकें।

1. **हाथ से चलाएँ**, ठीक उसी कमांड से जो शेड्यूलर इस्तेमाल करता है। अगर यहीं विफल हो, तो समस्या स्क्रिप्ट की है।
2. **लॉग देखें।** कोई नई पंक्ति न होने का मतलब स्क्रिप्ट शुरू ही नहीं हुई। "skipped" पंक्ति का मतलब लॉक पकड़ा हुआ था। "failed" पंक्ति के साथ त्रुटि आती है। "start" हो पर न "done" न "failed", तो वह अब भी चल रही है, अटकी है या बीच में मार दी गई।
3. **मशीन जाँचें।** क्या उस समय वह चालू और जागी थी?
4. **शेड्यूल जाँचें।** टाइम ज़ोन और पाँचों खाने पक्के करें।
5. **एनवायरनमेंट जाँचें।** पूरे पाथ, वर्किंग फ़ोल्डर, यूज़र खाता और अनुमतियाँ मिलाएँ।
6. **अभी ट्रिगर करें**, शेड्यूलर की अपनी चलाने वाली कमांड से, फिर लॉग दोबारा पढ़ें।

## रनबुक: चला, पर ग़लत काम किया

| लक्षण | संभावित कारण | पहला कदम |
| --- | --- | --- |
| "command not found" | शेड्यूलर में छोटा `PATH` | पूरे पाथ दें |
| "file not found" | अलग वर्किंग फ़ोल्डर | `__file__` से पाथ बनाएँ |
| हमेशा "skipped" | मारे गए रन का बचा हुआ लॉक | पक्का करें कि कुछ चल नहीं रहा, लॉक हटाएँ |
| केवल हाथ से चलता है | वेरिएबल या अनुमतियाँ गायब | यूज़र और वेरिएबल के नाम लॉग करें, मान कभी नहीं |
| वेब कॉल झुंड में विफल | rate limit | [backoff के साथ retry](@guide:rate-limit-429) जोड़ें |
| दोहरा आउटपुट | दो शेड्यूलर में वही जॉब | एक हटाएँ |

हर हल के बाद एक रन ट्रिगर करें और लॉग पढ़ें। एक पंक्ति में लिखें कि क्या टूटा और आपने क्या बदला।

## गहराई में

हार्टबीट फ़ाइल तभी मदद करती है जब कोई उसे पढ़े। एक दूसरा, सरल शेड्यूल जॉब `is_stale` बुलाकर आपको सूचना दे सकता है। अगर दोनों एक ही कंप्यूटर पर हैं, तो उसके रुकने पर दोनों रुकते हैं। किसी भी ज़रूरी चीज़ के लिए जाँच को अलग मशीन या सेवा पर रखें।

यहाँ का लॉक जानबूझकर सरल है। वह एक घंटे से पुराने लॉक को छोड़ा हुआ मानता है, इसलिए आपका जॉब ज़्यादा देर चल सकता है तो यह सीमा बढ़ाएँ। दो प्रोसेस पुराना लॉक हटाने की होड़ भी लगा सकते हैं। अगर एक साथ चलने से डेटा खराब होगा, तो डेटाबेस ट्रांज़ैक्शन या ऑपरेटिंग सिस्टम का लॉक इस्तेमाल करें।

डेलाइट सेविंग के बदलाव से कोई स्थानीय समय दो बार आ सकता है या आए ही नहीं। बदलाव वाले घंटों से दूर शेड्यूल करने, या UTC इस्तेमाल करने से यह सवाल ही नहीं उठता।

## मुख्य बातें

- पहले शेड्यूलर वाली ठीक उसी कमांड से स्क्रिप्ट हाथ से चलाएँ।
- शुरुआत, नतीजा और आख़िरी सफलता लॉग करें।
- मानकर चलें कि मशीन सो सकती है, और तय करें कि छूटा रन मायने रखता है या नहीं।
- AI की लिखी किसी भी स्क्रिप्ट को बिना निगरानी छोड़ने से पहले इस [कोड रिव्यू रूटीन](@guide:review-ai-code) से जाँचें।

## अक्सर पूछे जाने वाले सवाल

### क्या कंप्यूटर सोया हो तो cron जॉब चलता है?

Apple की गाइड के अनुसार, साधारण cron उसे छोड़ देता है और अगले तय समय का इंतज़ार करता है। macOS पर launchd का कैलेंडर वाला जॉब जागने के बाद चलता है। मशीन बंद हो तो दोनों नहीं चलते।

### Mac पर cron बेहतर है या launchd?

Apple launchd की सलाह देता है। जल्दी के निजी प्रयोग के लिए cron अब भी ठीक है, पर कैलेंडर वाला जॉब में launchd नींद को बेहतर सँभालता है।

### क्या बिना सर्वर के Python स्क्रिप्ट मुफ़्त में शेड्यूल कर सकते हैं?

हाँ। अपने कंप्यूटर का शेड्यूलर, या ऊपर बताई सीमाओं के भीतर शेड्यूल किया GitHub Actions वर्कफ़्लो इस्तेमाल करें।

### कैसे पता चले कि शेड्यूल जॉब चुपचाप रुक गया है?

हर सफलता का समय दर्ज करें और कहीं और से उसकी उम्र जाँचें। त्रुटियों का खाली इनबॉक्स यह साबित नहीं करता कि जॉब चला।

→ [API key सुरक्षित कैसे रखें और लीक होने पर क्या करें](@guide:api-key-safety) · [AI कोडिंग के लिए Git: चेकपॉइंट और सुरक्षित Undo](@guide:git-for-ai-coding) · [सुरक्षित AI इस्तेमाल चेकलिस्ट (प्रिंट के लिए)](@res:safety)
