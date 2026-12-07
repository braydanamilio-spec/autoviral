---
id: compress-video
title: كيف تضغط فيديو دون فقدان جودة ملحوظ مجانًا
seo_title: ضغط الفيديو دون فقدان جودة ملحوظ مجانًا
description: صغّر حجم الفيديو مجانًا باستخدام FFmpeg: اختر إعداد الجودة، واختبر عينة قصيرة، وقارن بعينك وبمقياس SSIM، واحتفظ بالملف الأصلي.
order: 216
category: workflows
tags: ضغط الفيديو|FFmpeg|فيديو
tagkeys: compression|ffmpeg|video
flow: احتفظ بالأصل>اختبر عينة>اختر الجودة>رمّز>قارن>شارك
glance: التكلفة=مجانًا|الأداة=FFmpeg مع libx264|القاعدة=احكم بعينيك
anchors: ضغط الفيديو دون فقدان الجودة|تصغير حجم الفيديو مجانًا|ffmpeg crf|كيف أصغّر ملف الفيديو
sources: FFmpeg: streamcopy|https://ffmpeg.org/ffmpeg.html;;FFmpeg codecs: libx264 options|https://ffmpeg.org/ffmpeg-codecs.html;;FFmpeg formats: mov/mp4 faststart|https://ffmpeg.org/ffmpeg-formats.html;;FFmpeg filters: libvmaf|https://ffmpeg.org/ffmpeg-filters.html;;YouTube Help: recommended upload encoding|https://support.google.com/youtube/answer/1722171
related: free-ai-video-tools, ai-for-youtube-creators, vertical-video, audio-loudness, denoise-audio
level: مبتدئ
value: اختبار قابل للتكرار يوضح كيف تغيّر الحبيبات حجم الملف وقيمة SSIM عند قيمة CRF نفسها، مع سكربت بالمكتبة القياسية لملاءمة حد الحجم.
format: head-to-head
opening: command-or-code
date: 2027-02-08
publish_at: 2027-02-08T07:00
verified: 2026-12-05
code_test: run
approved: 2026-12-05 owner standing rule 2026-12-04: web articles publish when QA passes; translation reviewed by a separate AI agent (owner decision 2026-12-05 relayed by coordinating session: no native review)
---

```bash
ffmpeg -i in.mp4 -c:v libx264 -preset slow -crf 20 -pix_fmt yuv420p -c:a copy -movflags +faststart out.mp4
```

هذا هو الجواب المختصر: احتفظ بملفك الأصلي، وأعد ترميز الصورة بإعداد الجودة الثابتة (CRF)، وانسخ الصوت كما هو، ثم شاهد النتيجة. رقم CRF الأعلى يعطي ملفًا أصغر وجودة أقل. لا توجد إعادة ترميز مع فقد تكون خالية من الفقد رياضيًا، لذا فالهدف الصادق هو فقد لا تراه بالحجم الذي ستشاهد به فعلًا. القيمة 20 هنا هي نقطة انطلاقنا للاختبار، وليست جوابًا يصلح للجميع.

## قبل الضغط: هل تحتاج إليه فعلًا؟

الضغط يقايض شيئًا دائمًا. تحقق من هذه الأمور أولًا:

- **اقتطع ما لا تحتاج إليه.** حذف صمت طويل في البداية يوفر مساحة دون المساس بالباقي.
- **تحقق من الدقة.** تعرض أداة [Video Checker](/ar/apps/video-checker/) الدقة والمدة داخل متصفحك دون رفع الملف.
- **اسأل عما تقبله الوجهة.** قد تعيد المنصة ترميز ما ترفعه على أي حال، لذا فإرسال ملف صغير جدًا قد يعني جولتين من الفقد.
- **هل تغيّر الحاوية فقط؟** استخدم نسخ التدفق. تقول [وثائق FFmpeg](https://ffmpeg.org/ffmpeg.html) إنه ينسخ الحزم دون فك ترميزها أو إعادة ترميزها، فلا فقد في الجودة، ولا توفير يُذكر في الحجم أيضًا.

```bash
ffmpeg -i in.mov -c copy out.mp4
```

يفشل هذا إذا لم تستطع الحاوية المستهدفة استيعاب ترميز ملفك. ليس لدينا ضاغط فيديو ضمن أدوات المتصفح الخاصة بنا: أداة [Image Compressor](/ar/apps/image-compressor/) للصور فقط. للفيديو يستخدم هذا الدليل FFmpeg على الحاسوب.

## ثلاث طرق لتصغير الملف

| الأسلوب | ما تتحكم فيه | مناسب حين | نقطة الضعف |
| --- | --- | --- | --- |
| الجودة الثابتة (CRF) | مستوى الجودة | تريد أن يبدو جيدًا | الحجم النهائي غير معروف مسبقًا |
| معدل بت مستهدف | الحجم التقريبي | يوجد حد رفع صارم | قد تبدو المشاهد الصعبة أسوأ |
| دقة أقل | عدد البكسلات | المشاهدون على شاشات صغيرة | تتضرر التفاصيل الدقيقة والنص الصغير |

تصف [وثائق ترميزات FFmpeg](https://ffmpeg.org/ffmpeg-codecs.html) الخيار `crf` بأنه يضبط الجودة في وضع الجودة الثابتة، و`preset` و`tune` بأنهما يضبطان الإعداد المسبق للترميز وضبطه. الإعداد الأبطأ يستهلك وقت حوسبة أكثر للضغط. لا تفترض مقدار ما سيوفره على لقطاتك: جرّب إعدادين مسبقين على العينة نفسها.

## الأمر، خيارًا خيارًا

- `-c:v libx264` يرمّز بصيغة H.264، وهو خيار واسع الدعم. توصي [صفحة الرفع في YouTube](https://support.google.com/youtube/answer/1722171) بصيغة H.264 داخل MP4 مع تلوين 4:2:0، وبمعدل الإطارات نفسه للتسجيل.
- `-crf 20` هو مقبض الجودة.
- `-preset slow` يقايض الوقت بالكفاءة.
- `-pix_fmt yuv420p` ينتج فيديو 4:2:0.
- `-c:a copy` يترك الصوت كما كان تمامًا. إذا لم تستطع MP4 استيعاب ترميز صوتك، فاستخدم `-c:a aac -b:a 192k`.
- `-movflags +faststart` ينقل الفهرس إلى بداية الملف بعد الترميز، كما تصف [وثائق الصيغ](https://ffmpeg.org/ffmpeg-formats.html). وصفحة YouTube تطلب ذلك أيضًا.

لا تضف `-r` لتغيير معدل الإطارات ما لم تكن تقصد ذلك.

## اختبر على عينة قصيرة أولًا

ترميز فيديو طويل ثم اكتشاف أنه يبدو سيئًا مضيعة للوقت. اقتطع قطعة من 20 ثانية تحوي أصعب المواد: حركة سريعة، ومناطق داكنة، وحبيبات، وأوراق شجر، وقصاصات ملونة، أو نصًا صغيرًا.

```bash
ffmpeg -ss 60 -t 20 -i in.mp4 -c:v libx264 -preset slow -crf 20 -pix_fmt yuv420p -c:a copy sample20.mp4
```

كرر ذلك ببضعة أرقام، مثل 18 و23 و28. ثم شاهد بملء الشاشة، وبالسرعة العادية، على الشاشة التي يستخدمها جمهورك. أوقف كل نسخة عند الإطار نفسه. خذ أعلى رقم لا تستطيع تمييز نتيجته عن الأصل.

## ما حدث حين شغّلناه

صنعنا مقطعين اصطناعيين بدقة 720p ومدة 4 ثوانٍ باستخدام FFmpeg 8.1.2: نمط اختبار نظيف، والنمط نفسه بعد إضافة حبيبات عشوائية. احفظ هذا باسم `c.sh` في مجلد فارغ وشغّل `bash c.sh`. وهو يكتب فوق `clean.mp4` و`grainy.mp4` و`out.mp4`.

```bash
ffmpeg -y -v error -f lavfi -i testsrc2=size=1280x720:rate=30 -t 4 -c:v libx264 -crf 10 -pix_fmt yuv420p clean.mp4
ffmpeg -y -v error -f lavfi -i testsrc2=size=1280x720:rate=30 -t 4 -vf noise=alls=8:allf=t:all_seed=1 -c:v libx264 -crf 10 -pix_fmt yuv420p grainy.mp4
for src in clean grainy; do
  echo "$src source $(wc -c < $src.mp4)"
  for crf in 18 23 28; do
    ffmpeg -y -v error -i $src.mp4 -c:v libx264 -preset medium -crf $crf -pix_fmt yuv420p out.mp4
    ssim=$(ffmpeg -hide_banner -i out.mp4 -i $src.mp4 -lavfi ssim -f null - 2>&1 | grep -o 'All:[0-9.]*')
    echo "$src crf=$crf bytes=$(wc -c < out.mp4) $ssim"
  done
done
```

طبع تشغيلنا ما يلي:

```text
clean source  3833059
clean crf=18 bytes= 2425385 All:0.998361
clean crf=23 bytes= 1568226 All:0.995498
clean crf=28 bytes=  762342 All:0.986832
grainy source  55343269
grainy crf=18 bytes= 24285740 All:0.937554
grainy crf=23 bytes= 3177509 All:0.796510
grainy crf=28 bytes=  831083 All:0.784016
```

الأحجام بالبايت. يقارن SSIM الناتج بمصدره؛ والقيمة 1 تعني التطابق وفق ذلك المقياس. قد تختلف أرقامك مع بناء آخر أو جهاز آخر.

ثلاثة أمور نستخلصها. أولًا، أعطت قيمة CRF نفسها أحجامًا مختلفة جدًا: عند 18 كان الملف المحبَّب نحو عشرة أضعاف النظيف. ثانيًا، انكمش الملف المحبَّب بحدة بين 18 و23، وهبطت قيمة SSIM كثيرًا في الخطوة نفسها: كان معظم ما طُرح حبيبات. ثالثًا، هذه لقطات مصطنعة بضجيج مصطنع. إنها تُظهر السلوك، لا الأرقام التي ستحصل عليها.

SSIM رقم للفرز لا حكم نهائي. فهو لا يعرف ما يهتم به مشاهدوك. لدى FFmpeg أيضًا [مرشح libvmaf](https://ffmpeg.org/ffmpeg-filters.html) لمقياس VMAF، إن كان بناؤك يتضمنه؛ ولم نستخدمه هنا.

## حين يوجد حد حجم صارم

إذا رفضت استمارة أو محادثة أي ملف يتجاوز حجمًا معينًا، فاحسب بالعكس: الحجم مقسومًا على المدة يعطي معدل البت الكلي. اطرح الصوت، وما يبقى هو للفيديو. يستخدم هذا السكربت المكتبة القياسية فقط.

```python
def video_kbps(target_mb, seconds, audio_kbps=128, margin=0.03):
    """Video bitrate (kbit/s) that fits target_mb (1 MB = 1,000,000 bytes)."""
    if seconds <= 0:
        raise ValueError("duration must be positive")
    total = target_mb * 8000 * (1 - margin) / seconds
    video = total - audio_kbps
    if video <= 0:
        raise ValueError("audio alone does not fit")
    return int(video)

def size_mb(video, audio, seconds):
    return (video + audio) * seconds / 8000

def bits_per_pixel(kbps, width, height, fps):
    return kbps * 1000 / (width * height * fps)

if __name__ == "__main__":
    for minutes in (1, 5, 20):
        v = video_kbps(100, minutes * 60)
        bpp = bits_per_pixel(v, 1920, 1080, 30)
        print(f"{minutes:>2} min in 100 MB: video {v} kbit/s, "
              f"{bpp:.3f} bits per pixel at 1080p30")

    assert video_kbps(100, 60) == 12805
    assert size_mb(video_kbps(100, 300), 128, 300) <= 100
    assert abs(size_mb(8000, 0, 10) - 10) < 1e-9
    try:
        video_kbps(1, 3600)
    except ValueError:
        pass
    else:
        raise AssertionError("should not fit")
```

شغّل `python3 budget.py`. ناتجنا:

```text
 1 min in 100 MB: video 12805 kbit/s, 0.206 bits per pixel at 1080p30
 5 min in 100 MB: video 2458 kbit/s, 0.040 bits per pixel at 1080p30
20 min in 100 MB: video 518 kbit/s, 0.008 bits per pixel at 1080p30
```

الـ100 MB مجرد مثال؛ استخدم الحد الحقيقي، وتحقق مما إذا كان يعدّ الميغابايت 1,000,000 أو 1,048,576 بايت. يحتفظ السكربت بهامش 3% لعبء الحاوية، وهذا افتراض منا. ومع انخفاض عدد البتات لكل بكسل توقع تلفًا ظاهرًا وفكّر في دقة أقل.

ثم رمّز على تمريرتين، مستبدلًا 2458 برقمك (صيغة macOS وLinux؛ وعلى Windows اكتب `NUL` بدلًا من `/dev/null`):

```bash
ffmpeg -y -i in.mp4 -c:v libx264 -b:v 2458k -pass 1 -pix_fmt yuv420p -an -f null /dev/null
ffmpeg -i in.mp4 -c:v libx264 -b:v 2458k -pass 2 -pix_fmt yuv420p -c:a aac -b:a 128k -movflags +faststart out.mp4
```

تحقق من الحجم الفعلي بعدها؛ فالمرمِّز يستهدف متوسطًا ولا يضمنه.

لتقليل الدقة أيضًا، أضف `-vf "scale=-2:720"` إلى التمريرتين. تحافظ `-2` على نسبة الأبعاد مع عرض زوجي.

## أخطاء شائعة

- إعادة ضغط ملف مُصدَّر ومضغوط أصلًا مرارًا. عُد إلى الأصل.
- الكتابة فوق ملف المصدر.
- تشغيل هذه الأوامر على لقطات HDR دون تحقق. فهي تكتب فيديو 8 بت ولا تُجري تحويل النغمات من HDR إلى SDR، فقد تبدو الألوان خاطئة. اختبر عينة أولًا.
- الحكم من معاينة بحجم الهاتف بينما يشاهد جمهورك على التلفاز.
- رفع معدل البت لمصدر رديء وتوقّع عودة التفاصيل.
- الضغط قبل المونتاج. أنجز المونتاج أولًا واضغط أخيرًا.

إذا كانت المشكلة في الصوت، فلن يصلحها الضغط. راجع [إزالة ضجيج الخلفية](@guide:denoise-audio) و[توحيد مستوى الصوت](@guide:audio-loudness). وللتأطير راجع [من فيديو أفقي إلى عمودي](@guide:vertical-video)، وللتسميات التوضيحية [إنشاء ترجمة SRT](@guide:srt-subtitles). ويغطي دليلنا عن [أدوات الفيديو المجانية بالذكاء الاصطناعي](@guide:free-ai-video-tools) و[الذكاء الاصطناعي لصنّاع محتوى يوتيوب](@guide:ai-for-youtube-creators) و[قائمة سير العمل المجانية](@res:free-workflow) بقية الخطوات.

## نظرة أعمق

**لماذا الحبيبات مكلفة.** يوفر مرمِّز الفيديو المساحة بإعادة استخدام المتشابه بين الإطارات وداخلها. الحبيبات العشوائية تختلف في كل إطار، فلا يبقى الكثير لإعادة استخدامه. إزالة الضجيج قبل الترميز تعطي ملفات أصغر لكنها تغيّر الصورة، وهذا قرار إبداعي.

**المقارنة بإنصاف.** شغّل SSIM فقط على ملفات لها الدقة نفسها ومحاذاة الإطارات نفسها. وإذا صغّرت الناتج، فكبّره من جديد قبل المقارنة، واذكر أنك فعلت ذلك.

**ترميزات أحدث.** قد يتضمن FFmpeg لديك مرمِّزات H.265 أو AV1. أرقام CRF فيها لا تقابل أرقام H.264، وعليك التأكد من التشغيل على الأجهزة المستهدفة. لم نختبرها هنا.

**حدود الاختبار.** أربع ثوانٍ، ومحتوى اصطناعي، وإعداد مسبق واحد، وجهاز واحد. ولم نُجرِ اختبار مشاهدة رسميًا.

## الأسئلة الشائعة

### هل يمكن ضغط فيديو دون أي فقد إطلاقًا؟

نادرًا مع توفير نافع. نسخ التدفق لا يفقد شيئًا لكنه بالكاد يغيّر الحجم. وإعادة الترميز مع فقد توفر المساحة وتخسر شيئًا.

### أي قيمة CRF أستخدم؟

أعلى رقم يبدو لك مطابقًا على عينتك أنت. فاللقطات تختلف اختلافًا لا يسمح بجواب واحد.

### لماذا كبر حجم ملفي؟

الأرجح أن المصدر كان مضغوطًا أكثر مما يطلبه إعدادك. احتفظ بالمصدر، أو جرّب قيمة CRF أعلى.

### هل يؤثر `-c:a copy` في الجودة؟

لا. تمر حزم الصوت دون تغيير.

### هل ضاغط مجاني عبر الإنترنت مناسب؟

قد يكون كذلك، لكنك ترفع ملفك إلى طرف آخر. اقرأ شروط الخصوصية لديه أولًا. أما FFmpeg فيعمل على حاسوبك أنت.
