---
id: denoise-audio
title: كيف تزيل ضجيج الخلفية من تسجيل صوتي مجانًا
seo_title: إزالة ضجيج الخلفية من التسجيل مجانًا
description: أزل الهسهسة والطنين وضجيج الغرفة مجانًا باستخدام Audacity أو FFmpeg، وقِس ما تغيّر، واعرف أي أنواع الضجيج لا يمكن إزالتها بنظافة.
order: 217
category: workflows
tags: تقليل الضجيج|الصوت|FFmpeg
tagkeys: noise-reduction|audio|ffmpeg
flow: احتفظ بالأصل>حدد نوع الضجيج>خذ عينة منه>قلّله برفق>استمع>صدّر
glance: التكلفة=مجانًا|الأدوات=Audacity أو FFmpeg|انتبه إلى=صوت مائي أجوف
anchors: إزالة ضجيج الخلفية من الصوت|تقليل الضجيج مجانًا|ffmpeg afftdn|audacity noise profile
sources: FFmpeg filters: afftdn, arnndn, anlmdn, highpass|https://ffmpeg.org/ffmpeg-filters.html;;FFmpeg: streamcopy|https://ffmpeg.org/ffmpeg.html;;Audacity manual: Noise Reduction|https://manual.audacityteam.org/man/noise_reduction.html;;MDN: noiseSuppression constraint|https://developer.mozilla.org/en-US/docs/Web/API/MediaTrackConstraints/noiseSuppression
related: audio-loudness, srt-subtitles, sharpen-photo, ai-meeting-notes, free-ai-video-tools, compress-video
level: مبتدئ
value: جدول أعراض، وتشغيل مقيس لـ afftdn يوضح أهمية إعداد أرضية الضجيج، ومقياس لأرضية الضجيج بالمكتبة القياسية.
format: troubleshooting
opening: definition-contrast
date: 2027-02-09
publish_at: 2027-02-09T07:00
verified: 2026-12-05
code_test: run
approved: 2026-12-05 owner standing rule 2026-12-04: web articles publish when QA passes; translation reviewed by a separate AI agent (owner decision 2026-12-05 relayed by coordinating session: no native review)
---

تقليل الضجيج يخفض صوتًا غير مرغوب يقع **خلف** الصوت الذي تريده؛ وليس هو إصلاح صوت مشوَّه أو مقطوع القمم أو بعيد عن الميكروفون. لإزالة ضجيج ثابت مجانًا: في Audacity حدد مقطعًا لا يحوي سوى الضجيج، وخذ ملفه التعريفي، ثم طبّق Noise Reduction على المسار كله؛ أو شغّل مرشح `afftdn` في FFmpeg. ابدأ برفق، واستمع، واحتفظ بالأصل.

## حدد نوع الضجيج أولًا

| ما تسمعه | النوع | ما تجربه | النتيجة الواقعية |
| --- | --- | --- | --- |
| هسهسة أو مروحة مستمرة | ثابت واسع النطاق | Audacity Noise Reduction أو `afftdn` | تتحسن بوضوح غالبًا |
| هدير منخفض، أو صدمات المكتب عبر الحامل | تردد منخفض | مرشح high-pass | يفيد مع الهدير تحت الصوت |
| طنين التيار الكهربائي أو صفير | نغمات ضيقة | مرشح notch أولًا | يعتمد على التوافقيات |
| مرور، حشد، لوحة مفاتيح، نقرات | متغير | حرر يدويًا، أو أعد التسجيل | ضعيف مع طرق الملف التعريفي |
| غرفة ذات صدى | ارتداد صوتي | اقترب، وليّن الغرفة | تقليل الضجيج ليس الأداة المناسبة |
| تشويه مع طقطقة | قطع القمم | اخفض مستوى الدخل وأعد التسجيل | ليست مشكلة ضجيج |

يقول [دليل Audacity](https://manual.audacityteam.org/man/noise_reduction.html) إن تأثيره غير مناسب للنقرات أو الفرقعات أو الضجيج غير المنتظم مثل المرور أو الجمهور. ويحذّر أيضًا من أن النتائج قد تخيب حين يكون الضجيج عاليًا أو متغيرًا، أو حين لا يكون الكلام أعلى منه بكثير.

## المسار 1: Audacity

اتباعًا للدليل (لم نشغّل Audacity لهذا المقال):

1. افتح نسخة من تسجيلك.
2. حدد جزءًا فيه **ضجيج فقط**، مثل وقفة قبل أن تتكلم. يطلب الدليل 2048 عينة على الأقل؛ والأطول أفضل.
3. افتح **Effect > Noise Removal and Repair > Noise Reduction** واضغط **Get Noise Profile**.
4. حدد الصوت المراد تنظيفه وافتح التأثير مرة أخرى.
5. اضبط، ثم **Preview**، ثم طبّق.
6. صدّر كملف جديد.

يذكر الدليل ثلاثة عناصر تحكم: تقليل الضجيج بوحدة dB، والحساسية، وتنعيم التردد. وينصح بأدنى القيم التي تعطي نتيجة مقبولة. يشغّل خيار **Residue** ما سيُزال. إذا سمعت فيه كلمات، فأنت تقتطع من الصوت.

## المسار 2: FFmpeg

لتسجيل أو ملف فيديو:

```bash
ffmpeg -i in.mp4 -c:v copy -af "highpass=f=80,afftdn=nr=12:nf=-40" -c:a aac -b:a 192k -ar 48000 out.mp4
```

يترك `-c:v copy` الصورة دون مساس، لأن [نسخ التدفق](https://ffmpeg.org/ffmpeg.html) لا يفك ترميزها ولا يعيده. ولملف صوتي استخدم `ffmpeg -i in.wav -af "afftdn=nr=12:nf=-40" out.wav`.

تعطي [وثائق المرشحات](https://ffmpeg.org/ffmpeg-filters.html) ما يلي لمرشح `afftdn`:

- `nr`: مقدار التقليل بوحدة dB، الافتراضي 12، من 0.01 إلى 97.
- `nf`: أرضية الضجيج المقدَّرة، الافتراضي -50، من -80 إلى -20.
- `tn`: تتبع أرضية ضجيج متغيرة، وهو معطل افتراضيًا.
- `om`: وضع الإخراج؛ ‏`om=n` يُخرج الضجيج المزال فقط، وهو مفيد للتحقق بالسمع.

يزيل مرشح `highpass` المحتوى تحت تردد القطع. قيمته الافتراضية الموثقة 3000 Hz، وهي تفسد الكلام، فاضبط `f` بنفسك دائمًا. قيمة 80 Hz المستخدمة هنا نقطة انطلاق حذرة منا؛ فاستمع إلى الأصوات العميقة.

لدى FFmpeg أيضًا `anlmdn` للضجيج واسع النطاق بطريقة non-local means، و`arnndn` وهو مزيل ضجيج كلام بشبكة عصبية. يتطلب `arnndn` ملف نموذج يجب أن توفره أنت؛ ولا تستخدم إلا ملفًا من مصدر تثق به. لم نختبر أيًا منهما.

## ما حدث حين شغّلناه

بنينا ملفًا اصطناعيًا باستخدام FFmpeg 8.1.2: ثانيتان من الضجيج الأبيض وحده، ثم نغمة 300 Hz مع الضجيج نفسه. النغمة تنوب عن الصوت البشري؛ وليست كلامًا. احفظ هذا باسم `n.sh` في مجلد فارغ وشغّل `bash n.sh`.

```bash
ffmpeg -y -v error -f lavfi -i sine=frequency=300:sample_rate=48000:duration=8 -f lavfi -i anoisesrc=color=white:amplitude=0.02:seed=7:sample_rate=48000:duration=8 -filter_complex "[0]volume=0:enable='lt(t,2)'[s];[s][1]amix=inputs=2:normalize=0" -c:a pcm_s16le noisy.wav
rms() { ffmpeg -hide_banner -i "$1" -af "atrim=$2:$3,astats=measure_perchannel=none:measure_overall=RMS_level" -f null - 2>&1 | grep -o 'RMS level dB: .*' | awk '{print $4}'; }
for f in highpass=f=80 afftdn=nr=12 afftdn=nr=12:nf=-40 afftdn=nr=24:nf=-40; do
  ffmpeg -y -v error -i noisy.wav -af "$f" -c:a pcm_s16le out.wav
  echo "$f noise=$(rms out.wav 0.5 1.5) tone=$(rms out.wav 4 6)"
done
echo "before noise=$(rms noisy.wav 0.5 1.5) tone=$(rms noisy.wav 4 6)"
```

طبع تشغيلنا ما يلي:

```text
highpass=f=80 noise=-38.767793 tone=-21.026134
afftdn=nr=12 noise=-39.819677 tone=-21.019050
afftdn=nr=12:nf=-40 noise=-47.397804 tone=-21.064975
afftdn=nr=24:nf=-40 noise=-50.580902 tone=-21.069955
before noise=-38.740530 tone=-21.002609
```

القيم هي مستويات RMS بوحدة dBFS؛ وكلما كانت أكثر سالبية كانت أهدأ.

| الإعداد | مقدار هدوء جزء الضجيج وحده | تغيّر جزء النغمة |
| --- | --- | --- |
| High-pass عند 80 Hz | لا شيء تقريبًا | لا شيء تقريبًا |
| `afftdn` بالأرضية الافتراضية | نحو 1 dB | لا شيء تقريبًا |
| `nf=-40`، `nr=12` | نحو 9 dB | أقل من 0.1 dB |
| `nf=-40`، `nr=24` | نحو 12 dB | أقل من 0.1 dB |

الدرس: بالأرضية الافتراضية -50 لم يفعل المرشح إلا القليل، لأن ضجيجنا كان قرب -39. وكان إخباره بموضع الأرضية أهم من أي شيء آخر. كذلك لم تضاعف مضاعفةُ `nr` الفائدة. النغمة النقية أسهل حفظًا بكثير من الصوت البشري، فلا يقول هذا شيئًا عن مدى طبيعية الكلام الناتج.

## قِس أرضية الضجيج لديك

يعثر هذا السكربت المعتمد على المكتبة القياسية على أهدأ وأعلى نصف ثانية في ملف WAV بعمق 16 بت ويقترح قيمة `nf` أولية.

```python
import array, math, random, wave

def read_mono(path):
    with wave.open(path, "rb") as w:
        if w.getsampwidth() != 2:
            raise ValueError("need 16-bit PCM WAV")
        n, rate = w.getnchannels(), w.getframerate()
        data = array.array("h", w.readframes(w.getnframes()))  # little-endian host
    return [v / 32768 for v in data[::n]], rate   # first channel only

def db(block):
    power = sum(v * v for v in block) / len(block)
    return 10 * math.log10(power) if power else -120.0

def report(samples, rate, window=0.5):
    """Quietest and loudest window levels in dBFS."""
    size = int(rate * window)
    levels = sorted(db(samples[i:i + size])
                    for i in range(0, len(samples) - size + 1, size))
    if not levels:
        raise ValueError("recording shorter than one window")
    return levels[0], levels[-1]

def suggest_nf(floor):
    """Starting noise_floor for afftdn, kept inside its -80..-20 range."""
    return max(-80, min(-20, round(floor)))

if __name__ == "__main__":
    random.seed(1)
    rate = 8000
    hiss = [random.gauss(0, 0.01) for _ in range(rate * 4)]
    voice = [0.2 * math.sin(2 * math.pi * 300 * i / rate) if i >= rate * 2 else 0.0
             for i in range(rate * 4)]
    mix = [a + b for a, b in zip(hiss, voice)]
    floor, loud = report(mix, rate)
    print(f"floor {floor:.1f} dBFS, loudest {loud:.1f} dBFS, "
          f"gap {loud - floor:.1f} dB, try nf={suggest_nf(floor)}")

    assert abs(floor - (-40)) < 0.5
    assert abs(loud - (-17)) < 0.5
    assert suggest_nf(-100) == -80 and suggest_nf(-3) == -20
    assert db([0.0] * 10) == -120.0
```

شغّل `python3 floor.py`. يبني إشارة اختبار خاصة به وقد طبع:

```text
floor -40.1 dBFS, loudest -17.0 dBFS, gap 23.2 dB, try nf=-40
```

لتسجيلك، حوّله بالأمر `ffmpeg -i in.mp4 -vn -ac 1 -c:a pcm_s16le a.wav`، ثم شغّل:

```bash
python3 -c "from floor import *; f, l = report(*read_mono('a.wav')); print(f, l, suggest_nf(f))"
```

يفترض أن في ملفك نصف ثانية على الأقل بلا كلام. وإن لم يكن، فإن «الأرضية» هي في الحقيقة كلام هادئ والاقتراح أعلى من اللازم. وملف فيه صمت رقمي سيبلغ عن أرضية أخفض بكثير مما هي عليه فعلًا. عامل الرقم على أنه تخمين أول.

## استمع كناقد

استخدم سماعات الرأس وقارن الثواني العشر نفسها قبل وبعد. علامات أنك بالغت:

- يبدو الصوت مائيًا أو معدنيًا؛
- تختفي نهايات الكلمات أو الحروف الخافتة؛
- ترتفع الخلفية وتنخفض بين الكلمات؛
- يصير الصمت ميتًا إلى حد تتضح فيه مواضع القطع.

إذا سمعت هذا، فخفّض مقدار التقليل. قليل من الهسهسة الثابتة أسهل على الأذن عادةً من صوت متضرر. هذا تفضيلنا التحريري.

## امنعه في المرة القادمة

قرّب الميكروفون من الفم، وأوقف المراوح حيث يكون ذلك آمنًا، وأغلق النوافذ، وأضف أثاثًا ليّنًا، وسجّل بضع ثوانٍ من صوت الغرفة في البداية. عند التسجيل بالميكروفون في أداة [Screen Recorder](/ar/apps/screen-recorder/) لدينا، تطلب من المتصفح إلغاء الصدى وكبت الضجيج. هذه مجرد طلبات: تقول [MDN](https://developer.mozilla.org/en-US/docs/Web/API/MediaTrackConstraints/noiseSuppression) إن القيمة `true` المجردة تفضيل، وإن الدعم محدود. وهي لا تنظف ملفات لديك مسبقًا، ولا تفعل ذلك أي من أدوات المتصفح لدينا.

## موقع تقليل الضجيج في ترتيب العمل

نظّف الضجيج أولًا، ثم اضبط المستوى، لأن رفع صوت التسجيل يرفع ضجيجه أيضًا. راجع [توحيد مستوى الصوت](@guide:audio-loudness). ثم [أنشئ الترجمة](@guide:srt-subtitles)، وفي النهاية فقط [اضغط الفيديو](@guide:compress-video). وللمكالمات راجع [محاضر الاجتماعات بالذكاء الاصطناعي](@guide:ai-meeting-notes)؛ ولمجموعة أدوات أوسع [أدوات الفيديو المجانية بالذكاء الاصطناعي](@guide:free-ai-video-tools) و[قائمة سير العمل المجانية](@res:free-workflow). تستطيع أداة [Video Checker](/ar/apps/video-checker/) قياس مستوى صوت الناتج، وإن كانت لا تقيس الضجيج.

## نظرة أعمق

**لماذا تفيد عينة الضجيج.** تقدّر طرق الملف التعريفي شكل الضجيج عبر الترددات، ثم تخفض الأجزاء التي تشبهه. وحين يتشارك الصوت والضجيج الترددات، يؤثر خفض أحدهما في الآخر.

**أخذ العينة داخل FFmpeg.** لدى `afftdn` أمر `sample_noise` لبدء تعلّم ملف تعريفي من المدخل وإيقافه؛ وتعرضه الوثائق مع `asendcmd`. لم نستخدمه هنا.

**الستيريو.** إذا كان لكل قناة ضجيج مختلف، فتحقق من كلتيهما. السكربت يقرأ الأولى فقط.

## الأسئلة الشائعة

### هل يمكن إزالة الضجيج تمامًا؟

عادةً لا، دون الإضرار بالصوت الذي تُبقيه. اجعل هدفك ألا يكون مزعجًا.

### هل أزيل الضجيج قبل التفريغ النصي؟

جرّب الحالتين وقارن النص. لم نقس ما إذا كان ذلك يساعد.

### هل يمكنني إزالة موسيقى خلف صوت متحدث؟

ذلك فصل المصادر، وهو مهمة مختلفة عن الطرق هنا.

### هل يقلل هذا جودة الفيديو؟

لا مع `-c:v copy`. يُعاد ترميز الصوت، فاحتفظ بالأصل.

### هل من الآمن رفع التسجيلات إلى أداة تنظيف عبر الإنترنت؟

تحقق ممن يعالجها وماذا يحتفظ به، واحصل على موافقة الأشخاص المسجَّلين. المساران أعلاه يعملان على حاسوبك.
