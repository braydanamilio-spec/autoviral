---
id: audio-loudness
title: مستوى صوت الفيديو (LUFS) وكيف توحّده مجانًا
seo_title: توحيد مستوى صوت الفيديو (LUFS) مجانًا
description: ما معنى LUFS، وأي الأهداف منشورة فعلًا، وكيف تقيس صوت فيديوك وتوحّد مستواه مجانًا باستخدام FFmpeg أو Audacity مع التحقق من النتيجة.
order: 212
category: workflows
tags: LUFS|الصوت|فيديو
tagkeys: loudness|audio|video
flow: قِس>اختر هدفًا>افحص القمم>وحّد المستوى>قِس مجددًا
glance: التكلفة=أدوات مجانية|الوحدة=LUFS (integrated)|راقب=true peak ومعدل العينات
anchors: توحيد مستوى الصوت|ما هو LUFS|ffmpeg loudnorm على مرحلتين|صوت الفيديو منخفض
sources: ITU-R BS.1770 recommendation|https://www.itu.int/rec/R-REC-BS.1770;;EBU R 128 (2023)|https://tech.ebu.ch/docs/r/r128.pdf;;Apple Podcasts: audio requirements|https://podcasters.apple.com/support/893-audio-requirements;;Spotify: loudness normalization|https://support.spotify.com/us/artists/article/loudness-normalization/;;FFmpeg filters: loudnorm, ebur128|https://ffmpeg.org/ffmpeg-filters.html;;FFmpeg: streamcopy|https://ffmpeg.org/ffmpeg.html;;Audacity manual: Loudness Normalization|https://manual.audacityteam.org/man/loudness_normalization.html;;YouTube Help: recommended upload encoding|https://support.google.com/youtube/answer/1722171
related: free-ai-video-tools, ai-for-youtube-creators, screen-recording, text-to-speech, srt-subtitles, vertical-video
level: مبتدئ
value: مقياس شدة صوت ومخطط كسب مجرَّبان بالمكتبة القياسية، وتشغيل FFmpeg على مرحلتين قسناه فعلًا، بما فيه الحالات التي يغيّر فيها الوضع أو معدل العينات بصمت.
format: experiment
opening: number-from-a-source
date: 2027-02-02
publish_at: 2027-02-02T07:00
verified: 2026-12-05
code_test: run
approved: 2026-12-05 owner standing rule 2026-12-04: web articles publish when QA passes; translation reviewed by a separate AI agent (owner decision 2026-12-05 relayed by coordinating session: no native review)
---

يقول Spotify إنه يشغّل المقاطع عند [-14 LUFS](https://support.spotify.com/us/artists/article/loudness-normalization/)؛ وتوصي Apple صنّاع البودكاست بالحفاظ على [نحو -16 LKFS](https://podcasters.apple.com/support/893-audio-requirements). لتوحيد مستوى صوت فيديوك مجانًا: قِس شدته المتكاملة (integrated loudness)، واختر الهدف الذي تنشره الوجهة فعلًا، وشغّل مرشّح `loudnorm` في FFmpeg مرتين (أو Loudness Normalization في Audacity)، ولا تمسّ الصورة، ثم قِس النتيجة مجددًا.

## LUFS بكلمات بسيطة

تعني LUFS "loudness units relative to full scale"، أي وحدات الشدة نسبةً إلى المقياس الكامل. وهي رقم يعبّر عن مدى ارتفاع البرنامج كله **في السمع**، لا عن ارتفاع شكل موجته. كل القيم سالبة في الملفات العادية، وكلما اقتربت من الصفر كان الصوت أعلى: ‎-14 أعلى من ‎-23. وLKFS هي الوحدة نفسها باسم آخر.

القياس معرَّف في [ITU-R BS.1770](https://www.itu.int/rec/R-REC-BS.1770)؛ والإصدار المعلَّم بأنه ساري المفعول عند فحصنا كان BS.1770-5. باختصار، تُرشَّح الإشارة لتشبه طريقة سمعنا، ويؤخذ متوسطها على كتل قصيرة، وتُهمل الكتل الخافتة جدًا حتى لا تسحب فترات التوقف الرقم إلى الأسفل.

ثلاثة أرقام يسهل الخلط بينها:

- **الشدة المتكاملة (LUFS):** الملف كله في قيمة واحدة. وهي ما تشير إليه الأهداف.
- **القمة الحقيقية (dBTP):** أعلى مستوى للموجة المعاد بناؤها، بما في ذلك ما يحدث بين العينات.
- **قمة العينة (dBFS):** أعلى عينة مخزَّنة. وقد تكون أدنى من القمة الحقيقية.

## أي هدف تستخدم؟

استخدم الرقم الذي تنشره الجهة التي تستقبل الملف. هذه هي التي استطعنا تأكيدها من صفحات رسمية بتاريخ 2026-12-05:

| الجهة الناشرة | ينطبق على | الشدة | القمة |
| --- | --- | --- | --- |
| [EBU R 128](https://tech.ebu.ch/docs/r/r128.pdf) | برامج البث | ‎-23.0 LUFS | ‎-1 dBTP في الإنتاج |
| [Apple Podcasts](https://podcasters.apple.com/support/893-audio-requirements) | صوت البودكاست | نحو ‎-16 LKFS، ‏±1 dB | قمة حقيقية لا تتجاوز ‎-1 dB FS |
| [Spotify for Artists](https://support.spotify.com/us/artists/article/loudness-normalization/) | النسخ الرئيسية للموسيقى وتشغيلها | ‎-14 LUFS | قمة حقيقية أدنى من ‎-1 dB؛ و‎-2 إن كان أعلى من ‎-14 |

**وماذا عن YouTube أو TikTok أو Reels؟** لا نعطي رقمًا. [صفحة ترميز الرفع في YouTube](https://support.google.com/youtube/answer/1722171) التي فحصناها تذكر برنامج ترميز الصوت والقنوات ومعدل العينات ومعدل البت، لكنها لا تذكر هدفًا للشدة. والأرقام المتكررة في المدونات لهذه المنصات ليست مما نستطيع التحقق منه. إذا أعطاك عميل أو منصة هدفًا مكتوبًا فاستخدمه. وإن لم يعطك أحد، فاختر قيمة واحدة، واستخدمها لكل فيديوهاتك، واستمع إليها بجانب فيديوهات تراها مريحة. هذا أسلوبك الخاص، لا قاعدة.

## قِس قبل أن تغيّر أي شيء

أسرع طريقة لا تحتاج تثبيتًا. تقرأ أداتنا [Video Checker](/ar/apps/video-checker/) ملف فيديو أو صوت داخل متصفحك دون رفعه، وتعرض الشدة المتكاملة وقمة العينة. اعرف حدودها:

- تقيس فقط؛ ولا تغيّر ملفك؛
- خانة الهدف تبدأ بـ ‎-14 كمرجع شائع لا كقاعدة، فاكتب هدفك؛
- تعرض **قمة العينة** لا القمة الحقيقية؛
- تقيس الصوت حتى 15 دقيقة و500 MB فقط، بعد أن يعيد المتصفح أخذ العينات إلى 48 kHz.

إذا كان FFmpeg مثبتًا، يطبع هذا الأمر الأرقام اللازمة للخطوة التالية ولا يكتب أي ملف:

```bash
ffmpeg -hide_banner -i in.mp4 -af loudnorm=I=-16:TP=-1.5:LRA=11:print_format=json -vn -f null -
```

الرقم ‎-16 هنا مجرد هدف تمثيلي. استبدله بهدفك. وفي نهاية السجل تحصل على `input_i` و`input_tp` و`input_lra` و`input_thresh` و`target_offset`.

## وحّد المستوى بـ FFmpeg على مرحلتين

يصف [توثيق loudnorm](https://ffmpeg.org/ffmpeg-filters.html) الاستخدام بمرحلة واحدة وبمرحلتين. للملف الجاهز استخدم مرحلتين: أعِد إدخال القيم المقيسة.

```bash
ffmpeg -i in.mp4 -af "loudnorm=I=-16:TP=-1.5:LRA=11:measured_I=-21.57:measured_TP=-17.88:measured_LRA=8.20:measured_thresh=-31.57:offset=0.17:linear=true:print_format=summary" -c:v copy -c:a aac -b:a 192k -ar 48000 out.mp4
```

استخدم الأرقام التي قستها **أنت**، لا هذه. ينسخ الخيار `-c:v copy` [تدفق الفيديو](https://ffmpeg.org/ffmpeg.html) دون إعادة ترميز، فلا يعالَج إلا الصوت. ويترك `TP=-1.5` متسعًا أكبر قليلًا من ‎-1؛ وهذا الهامش اختيارنا. إذا كتبت هذا في zsh مع متغيرات صدفة فاكتب `${VAR}` داخل علامتي الاقتباس، لأن `$VAR:l` له معنى خاص هناك.

### ما حدث عندما شغّلناه

أنشأنا فيديو اختبار مدته 40 ثانية بنغمة اصطناعية بتردد 997 Hz يتغير مستواها كل 10 ثوانٍ، واستخدمنا FFmpeg 8.1.2. هذا الأمر ينشئه، فيمكنك تكرار الاختبار:

```bash
ffmpeg -f lavfi -i "testsrc2=size=640x360:rate=30:duration=40" -f lavfi -i "aevalsrc='if(lt(t,10),0.1,if(lt(t,20),0.18,if(lt(t,30),0.07,0.1)))*sin(2*PI*997*t)':s=48000:d=40" -c:v libx264 -pix_fmt yuv420p -c:a aac -b:a 192k -ac 2 in.mp4
```

إنها نغمة لا كلام، فاعتبر النتائج عرضًا للسلوك. قسنا كل ملف بأمر القياس أعلاه (`input_i` و`input_tp`) وشغّلنا المرحلة الثانية مرة لكل هدف، مغيّرين `I=` فقط. وقد يعطي إصدار آخر من FFmpeg أرقامًا مختلفة قليلًا.

| التشغيل | الوضع المبلَّغ عنه | الشدة عند إعادة القياس | القمة الحقيقية عند إعادة القياس |
| --- | --- | --- | --- |
| قبل المعالجة | لا شيء | ‎-21.57 LUFS | ‎-17.88 dBTP |
| الهدف ‎-16 | Linear | ‎-15.97 LUFS | ‎-12.31 dBTP |
| الهدف ‎-5 (متطرف عمدًا) | Dynamic | ‎-5.24 LUFS | ‎-1.50 dBTP |

درسان. أولًا، اقرأ سطر "Normalization Type". يقول التوثيق إن الوضع الخطي (linear) يحتاج القيم المقيسة الأربع كلها، ونطاق شدة مستهدفًا لا يقل عن نطاق المصدر، وكسبًا لا يدفع القمة الحقيقية فوق حدّك؛ وإلا عاد إلى الوضع **الديناميكي** (dynamic)، الذي يغيّر المستوى عبر الزمن. ثانيًا، لم يصب الوضع الديناميكي الهدف المتطرف تمامًا: قيس الإخراج عند ‎-5.24 LUFS لهدف ‎-5، وقمته الحقيقية عند حد ‎-1.5. قِس ملف الخرج دائمًا.

وشغّلنا أيضًا مرحلة واحدة عند ‎-16 دون `-ar 48000`: فجاء صوت الملف الناتج بمعدل **96000 Hz**. يشرح التوثيق أن الوضع الديناميكي يرفع معدل العينات إلى 192 kHz لكشف القمم الحقيقية، ويطلب منك تحديد معدل الإخراج صراحةً.

## أو وحّد المستوى بـ Audacity

إذا كنت تفضل الأزرار وتعمل على ملف صوتي، فإن [دليل Audacity](https://manual.audacityteam.org/man/loudness_normalization.html) يضع الأداة تحت **Effect > Volume and Compression > Loudness Normalization**. اختر الشدة المُدرَكة (perceived loudness) واكتب هدفك؛ القيمة الافتراضية ‎-23 LUFS. انتبه لخيار "dual mono": فهو مفعّل افتراضيًا ويغيّر طريقة قياس المسار الأحادي، لذا قد يختلف مقياس آخر بنحو 3 LU. لم نشغّل Audacity من أجل هذا الدليل؛ هذه الفقرة تتبع دليل المستخدم. ثم أعِد الصوت المصدَّر إلى فيديوك باستخدام محرّرك.

## تحقق من الحساب بـ Python

لا يحتاج هذا السكربت إلا المكتبة القياسية، ولا يحتاج FFmpeg. ينفّذ القياس عند 48 kHz، ثم يسأل: لو رفعتُ الصوت ببساطة حتى الهدف، هل تبقى القمم ضمن الحد؟

```python
import array, json, math, wave

RATE = 48000
# ITU-R BS.1770 K-weighting for 48 kHz: (b0, b1, b2, a1, a2)
SHELF = (1.53512485958697, -2.69169618940638, 1.19839281085285,
         -1.69065929318241, 0.73248077421585)
HIGHPASS = (1.0, -2.0, 1.0, -1.99004745483398, 0.99007225036621)

def biquad(x, c):
    b0, b1, b2, a1, a2 = c
    x1 = x2 = y1 = y2 = 0.0
    out = []
    for v in x:
        y = b0 * v + b1 * x1 + b2 * x2 - a1 * y1 - a2 * y2
        x2, x1, y2, y1 = x1, v, y1, y
        out.append(y)
    return out

def lk(power):
    return -0.691 + 10 * math.log10(power)

def lufs(channels):
    """Integrated loudness of 1 or 2 channels of floats at 48 kHz."""
    weighted = [biquad(biquad(c, SHELF), HIGHPASS) for c in channels]
    block, hop = int(0.4 * RATE), int(0.1 * RATE)
    powers = []
    for i in range(0, len(channels[0]) - block + 1, hop):
        p = sum(sum(v * v for v in c[i:i + block]) / block for c in weighted)
        if p > 0 and lk(p) > -70:          # absolute gate
            powers.append(p)
    if not powers:
        return None
    gate = lk(sum(powers) / len(powers)) - 10   # relative gate
    kept = [p for p in powers if lk(p) > gate]
    return lk(sum(kept) / len(kept))

def peak_db(channels):
    """Sample peak in dBFS (not true peak)."""
    top = max(abs(v) for c in channels for v in c)
    return 20 * math.log10(top) if top else float("-inf")  # pure silence

def plan(measured, peak, target, ceiling):
    """Plain gain needed, and whether peaks stay under the ceiling."""
    gain = target - measured
    return gain, peak + gain, peak + gain <= ceiling

def read_wav(path):
    with wave.open(path, "rb") as w:
        n = w.getnchannels()
        if w.getframerate() != RATE or w.getsampwidth() != 2 or n > 2:
            raise ValueError("need 48 kHz, 16-bit, mono or stereo WAV")
        data = array.array("h", w.readframes(w.getnframes()))  # little-endian host
    return [[v / 32768 for v in data[c::n]] for c in range(n)]

def tone(seconds, amp, freq=997):
    return [amp * math.sin(2 * math.pi * freq * i / RATE)
            for i in range(int(seconds * RATE))]

if __name__ == "__main__":
    quiet = tone(4, 0.05)
    clicky = list(quiet)
    clicky[1000] = 0.9                      # one loud click
    for name, ch in (("quiet tone", [quiet]), ("same + click", [clicky])):
        i, p = lufs([ch[0], ch[0]]), peak_db(ch)
        gain, new_peak, ok = plan(i, p, target=-16, ceiling=-1)
        print(f"{name}: {i:.1f} LUFS, peak {p:.1f} dBFS, gain {gain:+.1f} dB,"
              f" new peak {new_peak:.1f} dBFS, {'ok' if ok else 'TOO HIGH'}")

    assert abs(lufs([tone(4, 1.0)]) + 3.01) < 0.05
    a = lufs([quiet])
    assert abs(lufs([[v * 2 for v in quiet]]) - a - 6.02) < 0.05
    assert abs(lufs([quiet, quiet]) - a - 3.01) < 0.05
    assert abs(lufs([quiet + [0.0] * RATE * 4]) - a) < 0.2   # silence is gated
```

احفظه باسم `loudness.py` وشغّل `python3 loudness.py`. طبع تشغيلنا:

```text
quiet tone: -26.0 LUFS, peak -26.0 dBFS, gain +10.0 dB, new peak -16.0 dBFS, ok
same + click: -26.0 LUFS, peak -0.9 dBFS, gain +10.0 dB, new peak 9.1 dBFS, TOO HIGH
```

الإشارتان متساويتان في الشدة، لكن إحداهما لا يمكن رفعها ببساطة: فنقرة واحدة تقترب أصلًا من المقياس الكامل. الكسب عملية طرح (الهدف ناقص القيمة المقيسة)، وكل قمة تتحرك بالمقدار نفسه. وعندما لا يتسع المجال، عليك إصلاح النقرة أو تحديد القمم (limiting) أو قبول هدف أدنى.

لقياس ملفك الخاص، صدّر ملف WAV بمعدل 48 kHz وعمق 16 بت (`ffmpeg -i in.mp4 -vn -ar 48000 -ac 2 -c:a pcm_s16le a.wav`)، ثم استدعِ `lufs(read_wav("a.wav"))`. على ملف الاختبار أعلاه أعطى هذا السكربت ‎-21.44 LUFS وأبلغ مرشّح `ebur128` في FFmpeg عن ‎-21.4 للملف الأصلي بصيغة AAC. الملف الصامت يجعل `lufs` تعيد `None`. وPython الخالص بطيء مع الملفات الطويلة.

## أصلح المشكلات التي لا يحلها توحيد المستوى

- **الموسيقى تطغى على الصوت.** قيمة كسب واحدة تحرّك الاثنين معًا. اخفض الموسيقى في محرّرك أولًا.
- **أحد المتحدثين أخفض بكثير.** عدّل ذلك المقطع أو المسار قبل توحيد الكل.
- **الضجيج يرتفع أيضًا.** رفع تسجيل خافت يرفع هسيسه بالمقدار نفسه.
- **تسجيل مقصوص (clipping).** التشويه الموجود في الملف يبقى فيه.

## أين تأتي أدواتنا الأخرى

يضبط [Script to Video Studio](/ar/apps/script-to-video-studio/) التعليق الصوتي المولّد بالذكاء الاصطناعي حسب **RMS** (الهدف ‎-16 dBFS، مع إبقاء القمة عند ‎-1 dBFS أو أدنى). وRMS ليست LUFS، فقِس الفيديو المصدَّر إن كان لديك شرط للشدة. ولا يحتوي [Vertical Clipper](/ar/apps/vertical-clipper/) على تحكم بمستوى الصوت؛ اضبط مستوى المصدر أولًا، ثم راجع [تحويل الفيديو الأفقي إلى عمودي](@guide:vertical-video).

ولبقية سير العمل اقرأ [أدوات الفيديو المجانية بالذكاء الاصطناعي](@guide:free-ai-video-tools)، و[الذكاء الاصطناعي لصنّاع يوتيوب](@guide:ai-for-youtube-creators)، و[إنشاء ترجمة SRT](@guide:srt-subtitles)، و[قائمة سير العمل المجاني بالذكاء الاصطناعي](@res:free-workflow). وإذا كانت أصوات الذكاء الاصطناعي جزءًا من فيديوك، فراجع [إفصاحنا عن محتوى الذكاء الاصطناعي](@page:ai) لتعرف كيف نوسم محتوانا.

## نظرة أعمق

**البوابة (Gating).** يستخدم المقياس كتلًا طولها 400 ms بتداخل 75%. تُسقط الكتل التي عند ‎-70 LKFS أو أدنى، ثم الكتل التي تقل بأكثر من 10 LU عن متوسط الباقي. ولهذا فإن الفحص الأخير في السكربت، الذي يضيف صمتًا، لا يكاد يحرّك النتيجة.

**القنوات.** الإشارة الأحادية نفسها على قناتين تُقاس أعلى بنحو 3 LU مما هي على قناة واحدة. قرر أيهما تقيس قبل مقارنة الأدوات.

**نطاق الشدة.** يصف LRA مقدار تغير الشدة. في اختبارنا، بقيت نغمة ثابتة قيمة LRA المقيسة لها 0.00 في الوضع الديناميكي حتى عند هدف ‎-16، مع تزويد كل القيم المقيسة و`linear=true`. أنشأناها بالأمر `ffmpeg -f lavfi -i "sine=frequency=997:sample_rate=48000:duration=40" -ac 2 c.wav`. إذا رأيت ذلك فلا تفترض الوضع الخطي: اقرأ الملخص.

**توحيد المستوى عند التشغيل ليس توحيدك أنت.** يذكر Spotify أنه يطبّق كسبًا أثناء التشغيل وقد يحدّ من مقدار رفع المقطع الخافت بسبب هامش الارتفاع (headroom). وقد تتصرف خدمات أخرى بشكل مختلف، ولا ندّعي شيئًا عما لم نفحصه.

**حدود السكربت.** يتعامل مع قناة أو قناتين، ومعاملات 48 kHz فقط، وقمة العينة فقط، ولم يُعتمد مقابل إشارات الاختبار الرسمية بما يتجاوز عبارات assert الظاهرة.

## الأسئلة الشائعة

### هل الأعلى صوتًا أفضل دائمًا؟

لا. إذا كانت الخدمة تخفض الملفات العالية، فلا تكسب الشدة الإضافية شيئًا، وقد يكلفك التحديد الشديد للقمم من الجودة.

### هل التوحيد حسب القمة هو الشيء نفسه؟

لا. فهو يحجّم الصوت وفق أعلى قمة. وقد يبدو ملفان متساويا القمم مختلفين جدًا في الشدة.

### هل يقلل توحيد المستوى من جودة الفيديو؟

مع `-c:v copy` لا يعاد ترميز الفيديو. أما الصوت فيعاد ترميزه إلى AAC في أمرنا، فاحتفظ بالأصل.

### هل يمكنني فعل ذلك على الهاتف؟

يمكنك القياس بـ Video Checker في متصفح الهاتف إن استطاع فك ترميز ملفك. أما طريقة FFmpeg أعلاه فهي للحاسوب.

### لماذا يختلف مقياسان؟

تحقق من الملف الذي قرأه كل منهما، ومن القمة الحقيقية مقابل قمة العينة، ومن إعادة أخذ العينات، وطريقة التعامل مع الصوت الأحادي.
