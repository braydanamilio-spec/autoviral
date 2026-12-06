---
id: srt-subtitles
title: كيف تنشئ ترجمة SRT مجانًا وتصلح أخطاءها
seo_title: كيف تنشئ ترجمة SRT مجانًا وتصلح أخطاءها
description: أنشئ ترجمة SRT مجانًا بتحويل الكلام إلى نص في المتصفح، ثم أصلح الكلمات الخاطئة والأسطر الطويلة والتوقيت، مع فاحص Python قابل للتشغيل.
order: 205
category: workflows
tags: ترجمة SRT|تحويل الكلام إلى نص|فيديو
tagkeys: subtitles|speech-to-text|video
flow: التفريغ>إصلاح الكلمات>إصلاح طول السطر>إصلاح التوقيت>الفحص>الرفع
glance: التكلفة=مجاني ويعمل في متصفحك|الملف=.srt بترميز UTF-8 عادي|لا بد من=قراءة كل سطر بنفسك
anchors: كيف تنشئ ملف SRT|مولّد SRT مجاني|إصلاح توقيت الترجمة|ترجمة من الكلام إلى نص
sources: YouTube Help: supported subtitle files|https://support.google.com/youtube/answer/2734698;;Netflix: Timed Text general requirements|https://partnerhelp.netflixstudios.com/hc/en-us/articles/215758617-Timed-Text-Style-Guide-General-Requirements;;Netflix: English (USA) timed text style guide|https://partnerhelp.netflixstudios.com/hc/en-us/articles/217350977-English-USA-Timed-Text-Style-Guide;;OpenAI Whisper model card|https://github.com/openai/whisper/blob/main/model-card.md;;MDN: WebVTT format|https://developer.mozilla.org/en-US/docs/Web/API/WebVTT_API/Web_Video_Text_Tracks_Format;;YouTube Help: add subtitles|https://support.google.com/youtube/answer/2734796
related: free-ai-video-tools, ai-for-youtube-creators, youtube-subtitles-fix, free-workflow, ai-meeting-notes
level: مبتدئ
value: سكربت مختبَر بالمكتبة القياسية يكشف المقاطع المتداخلة وصعبة القراءة ويزيح التوقيت، مع جدول إصلاح بحسب العَرَض.
format: troubleshooting-walkthrough
opening: direct-answer
date: 2026-12-29
publish_at: 2026-12-29T07:00
verified: 2026-12-05
code_test: run
approved: 2026-12-05 owner standing rule 2026-12-04: web articles publish when QA passes; translation reviewed by a separate AI agent (owner decision 2026-12-05 relayed by coordinating session: no native review)
---

لإنشاء ترجمة SRT مجانًا، افتح [استوديو الترجمة](/ar/apps/subtitle-studio/)، وأضف الفيديو أو الصوت تحت "ترجمة تلقائية من الصوت أو الفيديو"، واختر اللغة المنطوقة، واضغط **إنشاء الترجمة**، وصحّح النص في مربع الإدخال، ثم نزّل ملف `.srt`. يعمل التعرف على الكلام (Whisper) داخل متصفحك: يُنزَّل النموذج ولا يُرفع تسجيلك. وستظل المسودة بحاجة إلى قراءة بشرية.

## ماذا يوجد داخل ملف SRT

ملف SRT نص عادي. لكل ترجمة (ويسمى المقطع "cue") رقم، ومدى زمني، وسطر أو أكثر من النص، ثم سطر فارغ:

```text
1
00:00:01,000 --> 00:00:03,500
Hello and welcome.

2
00:00:03,600 --> 00:00:06,000
Today we make subtitles.
```

الوقت ساعات ودقائق وثوانٍ، ثم **فاصلة** وأجزاء من الألف من الثانية. تدرج [صفحة مساعدة YouTube](https://support.google.com/youtube/answer/2734698) صيغة SubRip (.srt) ضمن صيغها الأساسية، وتقول إن الملف يجب أن يكون UTF-8 عاديًا وإن وسوم التنسيق لا تُعرف. وصيغة WebVTT قريبة منها، لكنها تبدأ بسطر `WEBVTT` وتستخدم [نقطة قبل أجزاء الثانية](https://developer.mozilla.org/en-US/docs/Web/API/WebVTT_API/Web_Video_Text_Tracks_Format). لذلك فإعادة تسمية `.vtt` إلى `.srt` لا تحوّله.

## اصنع المسودة الأولى

أداتان مجانيتان لدينا تنتجان SRT. اختر بحسب ما تريد فعله بعدها.

| | [تحويل الكلام إلى نص](/ar/apps/speech-to-text/) | [استوديو الترجمة](/ar/apps/subtitle-studio/) |
| --- | --- | --- |
| المدخلات | ملف صوت أو فيديو أو ميكروفون | ملف صوت أو فيديو، أو ملف .srt أو .vtt أو .ass موجود |
| مصدر التوقيت | طوابع زمنية لمقاطع Whisper | طوابع زمنية لكلمات Whisper، مجمّعة في مقاطع |
| النماذج | tiny (نحو 44 MB)، base (نحو 80 MB) | tiny (نحو 41 MB)، base (نحو 77 MB) |
| التنزيلات | .txt, .srt, .vtt | SRT, WebVTT, ASS |
| التحكم بطول السطر | لا | 32 أو 37 أو 42 حرفًا أو إيقاف؛ سطر أو سطران |
| الأنسب لـ | تفريغ مع ملف ترجمة سريع | ترجمة تنوي إصلاحها |

الخطوات في استوديو الترجمة:

1. مرّر إلى قسم الترجمة التلقائية وأضف ملفك.
2. اختر نموذجًا. جرّب base أولًا إن تحمّله جهازك، وtiny إن كان بطيئًا جدًا.
3. اختر اللغة المنطوقة بدل الكشف التلقائي حين تعرفها.
4. اضغط **إنشاء الترجمة** وانتظر. التشغيل الأول ينزّل النموذج.
5. تظهر المقاطع في مربع الإدخال، ويتبع مربع الإخراج أسفله تعديلاتك.
6. اضغط **تنزيل**.

فخ في أداة تحويل الكلام إلى نص: زرّا `.srt` و`.vtt` يبنيان الملف من المقاطع المتعرَّف عليها، **لا** من مربع التفريغ. الكلمات التي تصححها في ذلك المربع تصل إلى النص المنسوخ وملف `.txt`، لا إلى ملف الترجمة. لتصحيح الترجمة نزّل SRT وافتحه في استوديو الترجمة وحرّره هناك.

## أصلح الكلمات

تحذّر [بطاقة نموذج Whisper](https://github.com/openai/whisper/blob/main/model-card.md) من أن النموذج قد يكتب نصًا لم يُنطق قط، وقد يكرر نفسه، وأنه أقل دقة لبعض اللغات واللهجات وطرق النطق. لذا شغّل الفيديو واقرأ معه. انتبه خصوصًا إلى:

- الأسماء وأسماء المنتجات والمصطلحات التقنية؛
- الأرقام والأسعار والتواريخ وأدوات النفي ("يمكن" مقابل "لا يمكن")؛
- الجمل التي تظهر أثناء الصمت أو الموسيقى؛
- العبارة نفسها المكررة عدة مرات.

إن أردت من روبوت محادثة المساعدة في الترقيم، فاطلب منه إبقاء الأرقام والمدى الزمني دون تغيير، ثم شغّل الفاحص أدناه. لا تلصق تسجيلات خاصة في خدمة لم تتحقق منها. انظر [استخدام الذكاء الاصطناعي بأمان](@guide:safety).

## أصلح طول السطر وسرعة القراءة

تنشر Netflix قواعد تسليم لإنتاجاتها. هي مقياس مفيد، وليست قانونًا لقناتك. تسمح [المتطلبات العامة](https://partnerhelp.netflixstudios.com/hc/en-us/articles/215758617-Timed-Text-Style-Guide-General-Requirements) بسطرين على الأكثر، وبمقطع مدته من خمسة أسداس الثانية إلى 7 ثوانٍ. ويحدد [دليل الأسلوب الإنجليزي](https://partnerhelp.netflixstudios.com/hc/en-us/articles/217350977-English-USA-Timed-Text-Style-Guide) 42 حرفًا للسطر وحتى 20 حرفًا في الثانية لبرامج البالغين.

الإعداد الافتراضي في استوديو الترجمة 42 حرفًا وسطران. المقطع الذي لا يتسع يُقسم إلى عدة مقاطع، ويوزَّع الوقت بنسبة عدد الأحرف حين لا تتوفر توقيتات الكلمات. تحقق من نقاط القطع الجديدة بأذنك. الأداة لا تصلح مقطعًا أسرع من أن يُقرأ: قصّر الجملة أو أطل المقطع.

## أصلح التوقيت

| العرَض | السبب المحتمل | الإصلاح |
| --- | --- | --- |
| كل سطر متأخر بالمقدار نفسه | إزاحة ثابتة، مثل حذف مقدمة جديدة | رقم سالب في **الإزاحة** |
| كل سطر مبكر بالمقدار نفسه | أُضيف شيء في البداية | رقم موجب في **الإزاحة** |
| سليم أولًا ثم يسوء تدريجيًا | معدل إطارات أو سرعة تشغيل مختلفة | مدّ كل الأوقات بمعامل واحد |
| قسم واحد منحرف بعد قصّ | حُرّر الفيديو | أعد التوقيت من موضع القص فصاعدًا، أو فرّغ من جديد |
| مقطعان على الشاشة معًا | أوقات متداخلة | أنهِ الأول قبل أن يبدأ التالي |
| أحرف غريبة | ترميز نص خاطئ | احفظ بصيغة UTF-8 |

**الإزاحة** بالثواني. الموجب يجعل الترجمة تظهر لاحقًا والسالب أبكر، ولا تنزل الأوقات تحت الصفر.

قائمة معدل الإطارات تضرب كل وقت في نسبة ثابتة. الخيار المعنون "23.976 → 25" يضرب في نحو 1.0427، فتتأخر الأوقات. و"25 → 23.976" يضرب في نحو 0.959. لا تعتمد على العنوان وحده: بعد الاختيار اختبر سطرًا قرب **نهاية** الفيديو. إن تضاعف الانحراف فاستخدم الخيار المعاكس.

## افحص الملف بـ Python

الأدوات أعلاه لا تبلّغ عن التداخل أو سرعة القراءة. هذا السكربت يستخدم المكتبة القياسية فقط، ولا يحتاج شبكة، ويزيح الأوقات أو يمدها أيضًا.

```python
import re

TIME = re.compile(r"(\d\d):([0-5]\d):([0-5]\d),(\d{3})")

def to_ms(text):
    m = TIME.fullmatch(text.strip())
    if not m:
        raise ValueError("bad time: " + text)
    h, mi, s, ms = map(int, m.groups())
    return (h * 3600 + mi * 60 + s) * 1000 + ms

def to_text(ms):
    h, ms = divmod(max(0, ms), 3600000)
    m, ms = divmod(ms, 60000)
    s, ms = divmod(ms, 1000)
    return f"{h:02}:{m:02}:{s:02},{ms:03}"

def parse(srt):
    srt = srt.lstrip("﻿").replace("\r\n", "\n").strip()
    cues = []
    for block in re.split(r"\n(?:[ \t]*\n)+", srt):
        lines = block.split("\n")
        if len(lines) < 3 or "-->" not in lines[1]:
            raise ValueError("bad block: " + lines[0])
        start, end = lines[1].split("-->")
        cues.append((to_ms(start), to_ms(end), lines[2:]))
    return cues

def check(cues):
    problems, last_end = [], 0
    for n, (start, end, lines) in enumerate(cues, 1):
        length = end - start
        chars = sum(len(x) for x in lines)
        if length <= 0:
            problems.append((n, "end is not after start"))
        else:
            if length < 833 or length > 7000:
                problems.append((n, "duration outside 5/6 to 7 s"))
            if chars * 1000 / length > 20:
                problems.append((n, "over 20 characters per second"))
        if start < last_end:
            problems.append((n, "overlaps an earlier cue"))
        if len(lines) > 2 or any(len(x) > 42 for x in lines):
            problems.append((n, "over 2 lines or 42 characters"))
        last_end = max(last_end, end)
    return problems

def retime(cues, shift_ms=0, factor=1.0):
    def f(t):
        return max(0, round(t * factor) + shift_ms)
    return [(f(a), f(b), lines) for a, b, lines in cues]

def write(cues):
    blocks = []
    for n, (a, b, lines) in enumerate(cues, 1):
        head = f"{n}\n{to_text(a)} --> {to_text(b)}\n"
        blocks.append(head + "\n".join(lines))
    return "\n\n".join(blocks) + "\n"

SAMPLE = """1
00:00:01,000 --> 00:00:03,500
Hello and welcome.

2
00:00:03,200 --> 00:00:03,700
Today we make subtitles.

3
00:00:05,000 --> 00:00:08,000
This single line is far too long to be read comfortably on a phone.
"""

cues = parse(SAMPLE)
for number, problem in check(cues):
    print(f"cue {number}: {problem}")
later = retime(cues, shift_ms=1500)
print(write(later[:1]), end="")

assert check(cues) == [
    (2, "duration outside 5/6 to 7 s"),
    (2, "over 20 characters per second"),
    (2, "overlaps an earlier cue"),
    (3, "over 20 characters per second"),
    (3, "over 2 lines or 42 characters"),
]
assert to_text(later[0][0]) == "00:00:02,500"
assert retime(cues, shift_ms=-2000)[0][0] == 0
assert parse(write(cues)) == cues
assert to_text(retime(cues, factor=25 / 23.976)[2][0]) == "00:00:05,214"
```

احفظه باسم `srtcheck.py` وشغّل `python3 srtcheck.py`. حين شغّلنا هذا الكود طبع:

```text
cue 2: duration outside 5/6 to 7 s
cue 2: over 20 characters per second
cue 2: overlaps an earlier cue
cue 3: over 20 characters per second
cue 3: over 2 lines or 42 characters
1
00:00:02,500 --> 00:00:05,000
Hello and welcome.
```

لاستخدامه على ملفك، استبدل `SAMPLE` بـ `open("video.srt", encoding="utf-8-sig").read()`، واحذف أسطر `assert` (فهي تصف العينة)، واحفظ النتيجة في ملف جديد بـ `open("fixed.srt", "w", encoding="utf-8").write(write(retime(cues, shift_ms=1500)))`. من دون `encoding` تفشل بعض الأنظمة (غالبًا Windows) مع النص ذي العلامات أو تحفظه بترميز خاطئ. احتفظ بالأصل.

المحلّل صارم عمدًا: يتوقف عند سطر فارغ مفقود أو نقطة بدل الفاصلة. القارئ المتساهل قد يتخطى مقطعًا كهذا بصمت، لذا فالخطأ الصريح أنفع هنا. وأرقام المقاطع في تقريره تُعدّ من أعلى الملف.

## الرفع إلى YouTube

في YouTube Studio، [الخطوات الموثقة](https://support.google.com/youtube/answer/2734796) هي: افتح **Subtitles**، واختر الفيديو، وأضف اللغة، واضغط **Add**، واختر **Upload file**، ثم **With timing**، واضغط **Continue**، واختر الملف واحفظ. ثم شاهد الفيديو مع تشغيل الترجمة.

إن كنت تحرر الفيديو نفسه أيضًا، فانظر أدوات الفيديو المجانية بالذكاء الاصطناعي، و[الذكاء الاصطناعي لصنّاع محتوى يوتيوب](@guide:ai-for-youtube-creators)، و[مسار عمل بأدوات مجانية](@guide:free-workflow). ولتسجيلات المكالمات يغطي [محاضر الاجتماعات بالذكاء الاصطناعي](@guide:ai-meeting-notes) جانب التلخيص، ويشرح [ما هي التوكنات](@guide:tokens) كيف تقسّم النماذج النص إلى أجزاء.

## نظرة أعمق

**كيف تنشأ الطوابع الزمنية.** تفك الأداتان ترميز الصوت إلى 16 kHz داخل المتصفح وتفرّغانه في نوافذ مدتها 30 ثانية مع تداخل. تطلب أداة تحويل الكلام من Whisper طوابع المقاطع. ويطلب استوديو الترجمة طوابع الكلمات، ثم يبدأ مقطعًا جديدًا عند وقفة، أو بعد علامة نهاية الجملة، أو عند تجاوز المدة القصوى، أو حين لا يعود النص يتسع. هذه تقديرات النموذج، فقد يبدأ المقطع قبل الصوت أو بعده بقليل.

**توقيت الكلمات لا يُحفظ في SRT.** يخزن SRT مدى المقطع فقط. بعد الترجمة التلقائية يعمل الاستوديو من نص SRT في مربع الإدخال، لذا ينبغي فحص ملف ASS الكاريوكي المصنوع منه كلمة كلمة.

**ملفات الاستريو.** تأخذ الأدوات متوسط القناتين الأوليين. إن كان أحد المتحدثين على قناة خافتة جدًا، فأصلح مزج الصوت قبل التفريغ.

**اختيار النموذج.** يعرض [مستودع Whisper](https://github.com/openai/whisper) نماذج أكبر من tiny وbase، ويقول إن الأداء يتفاوت كثيرًا بحسب اللغة. أدوات المتصفح تقدم النموذجين الصغيرين فقط. إن كانت المسودة ضعيفة، فتشغيل نموذج أكبر محليًا خيار، بتكلفة الإعداد والذاكرة.

**حدود الفاحص.** لا يستطيع معرفة هل الكلمات صحيحة أو هل يطابق المقطع الصوت. وهو يعد الأحرف كنقاط ترميز في Python، لذا طبّع النص ذا العلامات المفككة (NFC) أولًا.

## الأسئلة الشائعة

### هل أستطيع إنشاء الترجمة دون رفع الفيديو؟

نعم. في الأداتين يُعالج التسجيل على جهازك. لا يُنزَّل سوى ملفات النموذج وبيئة التشغيل.

### هل تُحرق الترجمة داخل الصورة؟

لا. تحصل على ملف منفصل. لا يستطيع استوديو الترجمة حرقها في الفيديو؛ استورد الملف في محرر فيديو إن احتجت ذلك.

### SRT أم VTT؟

استخدم ما تطلبه الجهة المستقبلة. يقبل YouTube الاثنين. وصفحات الويب التي تستخدم عنصر HTML `track` تستخدم WebVTT.

### هل يمكنها ترجمة النص إلى لغة أخرى؟

هذه الأدوات تفرّغ اللغة المنطوقة؛ فهي مضبوطة على التفريغ لا الترجمة. ترجم النص على حدة، وأبقِ الأوقات، واطلب ممن يعرف اللغة قراءته.

### كم يستغرق الأمر؟

يتوقف على طول التسجيل والنموذج وجهازك. لا نعطي رقمًا؛ اختبر مقطعًا مدته دقيقة أولًا.
