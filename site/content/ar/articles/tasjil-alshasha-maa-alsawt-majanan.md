---
id: screen-recording
title: كيف تسجّل شاشتك مع صوتك مجانًا
seo_title: كيف تسجّل شاشتك مع صوتك مجانًا
description: سجّل شاشتك مع صوتك مجانًا، ثم أصلح المشكلات الشائعة: لا صوت، لا صوت للنظام، إذن محجوب، إطارات مفقودة، صيغ غريبة.
order: 227
category: workflows
tags: فيديو|الصوت
tagkeys: video|audio
flow: اختر المصدر>اسمح بالميكروفون>اختبار قصير>سجّل>افحص الصوت>نزّل
glance: التكلفة=مجاني ومدمج في نظامك أو متصفحك|المطلوب=متصفح يستطيع التقاط الشاشة|لا بد من=اختبار قصير قبل التسجيل الحقيقي
anchors: تسجيل الشاشة مع الصوت مجانًا|تسجيل الشاشة بدون صوت|مسجل شاشة مجاني مع ميكروفون|تسجيل الشاشة والصوت
sources: MDN: getDisplayMedia|https://developer.mozilla.org/en-US/docs/Web/API/MediaDevices/getDisplayMedia;;MDN: MediaRecorder.isTypeSupported|https://developer.mozilla.org/en-US/docs/Web/API/MediaRecorder/isTypeSupported_static;;دعم Apple: تسجيل الشاشة على Mac|https://support.apple.com/en-us/102618;;دعم Apple: إذن تسجيل الشاشة وصوت النظام|https://support.apple.com/guide/mac-help/control-access-screen-system-audio-recording-mchld6aa7d23/mac;;دعم Apple: تسجيل الشاشة على iPhone|https://support.apple.com/en-us/102653;;Microsoft Support: Snipping Tool|https://support.microsoft.com/en-us/windows/use-snipping-tool-to-capture-screenshots-00246869-1843-655f-f220-97299b865f6b;;مساعدة Chrome: أذونات الكاميرا والميكروفون|https://support.google.com/chrome/answer/2693767;;Matroska: معرّفات الترميز|https://www.matroska.org/technical/codec_specs.html;;MP4 Registration Authority: handlers|https://mp4ra.org/registered-types/handlers;;FFmpeg: وثائق ffprobe|https://ffmpeg.org/ffprobe.html
related: compress-video, audio-loudness, denoise-audio, ai-for-youtube-creators
level: مبتدئ
value: قائمة إصلاحات حسب العَرَض لتسجيلات الشاشة الصامتة أو الفاشلة، وسكربت مختبَر من المكتبة القياسية يبحث عن مسار صوتي في الملف.
format: troubleshooting
opening: situation
date: 2027-02-22
publish_at: 2027-02-22T07:00
verified: 2026-12-05
code_test: run
approved: 2026-12-05 owner standing rule 2026-12-04: web articles publish when QA passes; translation reviewed by a separate AI agent (owner decision 2026-12-05 relayed by coordinating session: no native review)
---

لديك درس تشرحه أو خلل تريد إظهاره، فتضغط زر التسجيل. ثم يعمل الفيديو بلا صوت. لتسجيل شاشتك مع صوتك مجانًا في المتصفح، افتح [مسجل الشاشة](/ar/apps/screen-recorder/)، وأبقِ **تسجيل الميكروفون** محددًا، واضغط **بدء التسجيل**، واختر الشاشة أو النافذة أو علامة التبويب، واسمح بالميكروفون. سجّل عشر ثوانٍ، واضغط **إيقاف**، وشغّل المقطع قبل التسجيل الحقيقي.

## اختر مسجّلًا

| أين أنت | الخيار المجاني | الصوت |
| --- | --- | --- |
| متصفح سطح المكتب | [مسجل الشاشة](/ar/apps/screen-recorder/) | مربع الميكروفون، محدد افتراضيًا |
| Mac | [شريط أدوات Screenshot](https://support.apple.com/en-us/102618)، Shift-Command-5 | اختر ميكروفونًا ضمن Options |
| Windows | [Snipping Tool](https://support.microsoft.com/en-us/windows/use-snipping-tool-to-capture-screenshots-00246869-1843-655f-f220-97299b865f6b)، مفتاح Windows + Shift + R | صفحة المساعدة التي قرأناها لا تصف إعدادات الصوت، فاختبره |
| iPhone | [Screen Recording في Control Center](https://support.apple.com/en-us/102653) | اضغط مطولًا على Record وفعّل Microphone |

تختلف القوائم بين إصدارات الأنظمة. اتبع الصفحة المرتبطة إن بدا نظامك مختلفًا. لا تستطيع أداة الويب التقاط الشاشة على iPhone أو iPad، لأن متصفحاتهما لا تتيح التقاط الشاشة لصفحات الويب.

## سجّل بأداة المتصفح

1. اضبط **ماذا تسجّل** على الشاشة أو النافذة أو علامة التبويب.
2. أبقِ **تسجيل الميكروفون** محددًا من أجل صوتك.
3. **تسجيل صوت الشاشة أو علامة التبويب** محدد أيضًا. ألغِ تحديده إن أردت صوتك فقط.
4. حدّد **كاميرا ويب مدمجة** إن أردت ظهور وجهك في زاوية، ثم اختر الزاوية والحجم والشكل.
5. أبقِ العد التنازلي لثلاث ثوانٍ أو اختر غيره.
6. اضغط **بدء التسجيل**، واختر ما تشاركه، ووافق على طلبات الأذونات.
7. اضغط **إيقاف**، وشغّل النتيجة، واضغط **تنزيل**.

إيقاف المشاركة بزر المتصفح نفسه ينهي التسجيل أيضًا. نزّل قبل إغلاق الصفحة، لأن التسجيل محفوظ في الذاكرة. يصنع **جرّب مثالًا** تسجيلًا قصيرًا برسوم متحركة ونغمة، دون طلبات أذونات. ويخبرك إن كان متصفحك قادرًا على التسجيل أصلًا.

## إصلاح: لا يوجد صوتك

- تأكد من أن **تسجيل الميكروفون** كان محددًا قبل الضغط على **بدء التسجيل**. يُقفل المربع أثناء التسجيل.
- افحص إذن الموقع في المتصفح. في Chrome، [المسار الموثق](https://support.google.com/chrome/answer/2693767) هو Settings ثم Privacy and security ثم Site settings ثم Microphone.
- تأكد من أن نظامك يستخدم الميكروفون الذي تتحدث فيه. قد تكون سماعة موصولة أو ميكروفون كاميرا الويب هو المحدد.
- أغلق تطبيقات المكالمات التي قد تكون ممسكة بالجهاز، ثم حاول مجددًا.
- إذا قالت الصفحة إن الوصول محجوب، فاسمح به واضغط **بدء التسجيل** من جديد. وإذا قالت إنه لا يوجد ميكروفون، فوصّل واحدًا.

تطلب الأداة الميكروفون مع تفعيل إلغاء الصدى وكبت الضجيج. هذه طلبات للمتصفح، وهو من يقرر ما يمكنه تطبيقه.

## إصلاح: لا يوجد صوت الحاسوب

صوتك وصوت الحاسوب مصدران منفصلان. والمتصفح يقرر إن كان يستطيع توفير الثاني. توضح [MDN](https://developer.mozilla.org/en-US/docs/Web/API/MediaDevices/getDisplayMedia) أن المسار الصوتي لا يُضمَّن إلا إذا كان الصوت مدعومًا ومتاحًا لما اخترت مشاركته.

فابحث في نافذة المشاركة عن مفتاح مشاركة الصوت. وجرّب مشاركة علامة تبويب في المتصفح بدل الشاشة كلها إن كان الصوت من صفحة ويب. وإذا لم يصل أي صوت مشترك، تعرض الأداة تحذيرًا بأن التسجيل لن يتضمنه. اقرأ ذلك التحذير قبل أن تتحدث عشرين دقيقة.

إذا تعذّر على المتصفح مزج مصدرين، تسجّل الأداة الميكروفون فقط وتخبرك بذلك. وحين يستطيع، تمزجهما في مسار واحد. لا يمكنك إعادة موازنتهما لاحقًا، فاضبط مستوى الصوت الآخر منخفضًا بما يكفي ليبقى صوتك واضحًا.

## إصلاح: لا يبدأ التسجيل

| العَرَض | السبب المرجّح | ما تجرّبه |
| --- | --- | --- |
| رسالة "أُلغيت مشاركة الشاشة أو حُظرت" | أغلقت نافذة المشاركة، أو النظام يحجبها | اضغط **بدء التسجيل** مجددًا؛ وافحص إذن النظام |
| لا شيء للاختيار على Mac | المتصفح يفتقر إلى إذن الشاشة | قائمة Apple ثم System Settings ثم Privacy & Security ثم [Screen & System Audio Recording](https://support.apple.com/guide/mac-help/control-access-screen-system-audio-recording-mchld6aa7d23/mac) |
| زر **بدء التسجيل** باهت | المتصفح يفتقر إلى ميزة لازمة | اقرأ التنبيه فوق أدوات التحكم؛ وجرّب متصفحًا حديثًا آخر |
| رُفضت كاميرا الويب المدمجة | تسجيل canvas أو الكاميرا غير متاح | ألغِ تحديد الطبقة وسجّل الشاشة وحدها |
| "لم يُعثر على كاميرا أو ميكروفون" | الجهاز غير موجود | وصّله أو ألغِ تحديد ذلك الخيار |

يجب أن تبدأ مشاركة الشاشة بنقرة، وعليك منح الإذن في كل مرة. هكذا صُممت واجهة المتصفح، وليست عطلًا.

## إصلاح: الفيديو متقطع أو غريب

مع كاميرا ويب مدمجة ترسم الأداة الصورتين على canvas نحو 30 مرة في الثانية. وقد تُسقط علامة التبويب المخفية أو المصغّرة بعض الإطارات، فأجرِ اختبارًا قصيرًا بنوافذك الحقيقية. دون الطبقة لا توجد خطوة canvas. ومع الطبقة تكون الصورة المدمجة محدودة أيضًا بـ 1920 بكسل في أطول ضلع.

قد يكون الملف WebM أو MP4. تجرّب الأداة الصيغ بترتيب ثابت، WebM أولًا، وتحتفظ بأول صيغة يبلّغ المتصفح أنه يدعمها. و[إجابة الدعم ليست ضمانًا](https://developer.mozilla.org/en-US/docs/Web/API/MediaRecorder/isTypeSupported_static) لنجاح التسجيل. بعض المشغلات لا تستطيع التنقل داخل ملف سُجّل للتو. وإذا رفضه محرر، فقد يفيد التحويل أو [ضغط الفيديو](@guide:compress-video)؛ واحتفظ بالأصل.

## تحقّق من وجود مسار صوتي في الملف

للصمت معنيان مختلفان. قد لا يحتوي الملف على مسار صوتي إطلاقًا، أو قد يحتوي على مسار لم يسجّل شيئًا. يبحث هذا السكربت من المكتبة القياسية عن علامات المسارات في ملفات WebM و MP4. ويستخدم [معرّفات ترميز Matroska](https://www.matroska.org/technical/codec_specs.html) و[رموز handler في MP4](https://mp4ra.org/registered-types/handlers) وهي `vide` و`soun`.

```python
VIDEO_IDS = (b"V_VP8", b"V_VP9", b"V_AV1", b"V_MPEG4/ISO/AVC")
AUDIO_IDS = (b"A_OPUS", b"A_VORBIS", b"A_AAC")

def tracks(data):
    """Return (container, set of track kinds) found in the bytes of a recording."""
    kinds = set()
    if data[:4] == b"\x1a\x45\xdf\xa3":
        if any(x in data for x in VIDEO_IDS):
            kinds.add("video")
        if any(x in data for x in AUDIO_IDS):
            kinds.add("audio")
        return "webm/mkv", kinds
    if data[4:8] == b"ftyp":
        i = data.find(b"hdlr")
        while i != -1:
            handler = data[i + 12:i + 16]
            if handler == b"vide":
                kinds.add("video")
            elif handler == b"soun":
                kinds.add("audio")
            i = data.find(b"hdlr", i + 4)
        return "mp4/mov", kinds
    return "unknown", kinds

def report(data):
    kind, found = tracks(data)
    return f"{kind}: " + (" + ".join(sorted(found)) or "no tracks recognised")

# Tiny made-up byte strings that imitate the markers; they are not playable files.
webm = b"\x1a\x45\xdf\xa3....V_VP9....A_OPUS...."
silent = b"\x1a\x45\xdf\xa3....V_VP8...."
box = b"hdlr" + bytes(8)
mp4 = bytes(4) + b"ftypisom...." + box + b"vide...." + box + b"soun"

for sample in (webm, silent, mp4, b"hello"):
    print(report(sample))

assert tracks(webm) == ("webm/mkv", {"video", "audio"})
assert tracks(silent) == ("webm/mkv", {"video"})
assert tracks(mp4) == ("mp4/mov", {"video", "audio"})
assert tracks(b"hello") == ("unknown", set())
```

احفظه باسم `tracks.py` وشغّل `python3 tracks.py`. حين شغّلنا هذه الشيفرة طبعت:

```text
webm/mkv: audio + video
webm/mkv: video
mp4/mov: audio + video
unknown: no tracks recognised
```

لملفك الخاص، استبدل كل ما يلي تعليق العينة بـ `print(report(open("recording.webm", "rb").read()))`. يقرأ الملف كله في الذاكرة. إنه بحث سريع عن العلامات وليس محللًا كاملًا، فقد يفوته ترميز آخر أو يطابق بايتات بالمصادفة. وللحصول على جواب شامل، يسرد [ffprobe مع `-show_streams`](https://ffmpeg.org/ffprobe.html) كل تدفق.

غياب المسار الصوتي يعني أن المصدر لم يُلتقط أصلًا: عُد إلى الإذن ومربعات التحديد. أما المسار الصامت فيشير إلى ميكروفون خاطئ أو مكتوم.

## قبل التسجيل الحقيقي

أغلق الإشعارات وكل ما هو خاص. تسجيل الشاشة كاملة يلتقط كل ما يظهر، ففضّل نافذة أو علامة تبويب واحدة. لا تعرض كلمات مرور أو مفاتيح. أخبر الناس إن كان صوتهم أو وجوههم ستُسجَّل. تغطي [سياسة الخصوصية](@page:privacy) لدينا هذا الموقع، وتساعدك [قائمة الاستخدام الآمن للذكاء الاصطناعي](@res:safety) إن أرسلت الملف لاحقًا إلى خدمة ذكاء اصطناعي.

بعد ذلك قد ترغب في [توحيد مستوى الصوت](@guide:audio-loudness)، أو [تقليل ضجيج الخلفية](@guide:denoise-audio)، أو [تحويل التسجيل إلى نص](@guide:transcribe-audio). وللنشر، راجع [الذكاء الاصطناعي لصنّاع محتوى يوتيوب](@guide:ai-for-youtube-creators) و[قائمة سير العمل المجاني](@res:free-workflow).

## نظرة أعمق

**لماذا يستمر المؤقت.** تدير الأداة مؤقتها ورسم الطبقة من عامل خلفي (background worker)، لأن مؤقتات الصفحة تُبطأ في علامات التبويب المخفية. هذا يساعد لكنه لا يضمن معدل الإطارات الكامل.

**الذاكرة.** يجمع المسجّل البيانات كل ثانية ويبني ملفًا واحدًا في النهاية. التسجيلات الطويلة تحتاج ذاكرة أكبر. سجّل على أجزاء كل ما هو مهم.

**ما الذي يُتذكَّر.** تحفظ الأداة اختياراتك في مربعات التحديد والقوائم على جهازك. ولا تحفظ التسجيل هناك.

## الأسئلة الشائعة

### هل يُرفع تسجيل شاشتي؟

لا. يبقى في ذاكرة الصفحة حتى تنزّله.

### هل يمكنني تسجيل صوتي فقط؟

نعم. اضبط **ماذا تسجّل** على الميكروفون فقط.

### هل يمكنني الإيقاف المؤقت؟

نعم، إن كان مسجّل المتصفح يدعمه. استخدم **إيقاف مؤقت** ثم **استئناف**.

### هل يمكنني تسجيل شاشة الهاتف بهذه الصفحة؟

ليس على iPhone أو iPad، وكثير من متصفحات الهواتف الأخرى لا تتيح التقاط الشاشة أيضًا. استخدم مسجّل الهاتف نفسه.
