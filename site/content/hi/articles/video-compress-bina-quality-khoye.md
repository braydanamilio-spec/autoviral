---
id: compress-video
title: बिना दिखने वाली क्वालिटी खोए वीडियो मुफ़्त में कंप्रेस कैसे करें
seo_title: बिना क्वालिटी खोए वीडियो कंप्रेस करें, मुफ़्त
description: FFmpeg से वीडियो मुफ़्त में छोटा करें: क्वालिटी सेटिंग चुनें, छोटा सैंपल परखें, आँख और SSIM से तुलना करें, और असली फ़ाइल सँभाल कर रखें।
order: 216
category: workflows
tags: वीडियो कंप्रेशन|FFmpeg|वीडियो
tagkeys: compression|ffmpeg|video
flow: असली फ़ाइल रखें>सैंपल परखें>क्वालिटी चुनें>एन्कोड करें>तुलना करें>साझा करें
glance: लागत=मुफ़्त|टूल=libx264 के साथ FFmpeg|नियम=अपनी आँखों से परखें
anchors: बिना क्वालिटी खोए वीडियो कंप्रेस करें|वीडियो का साइज़ मुफ़्त घटाएँ|ffmpeg crf|वीडियो छोटा कैसे करें
sources: FFmpeg: streamcopy|https://ffmpeg.org/ffmpeg.html;;FFmpeg codecs: libx264 options|https://ffmpeg.org/ffmpeg-codecs.html;;FFmpeg formats: mov/mp4 faststart|https://ffmpeg.org/ffmpeg-formats.html;;FFmpeg filters: libvmaf|https://ffmpeg.org/ffmpeg-filters.html;;YouTube Help: recommended upload encoding|https://support.google.com/youtube/answer/1722171
related: free-ai-video-tools, ai-for-youtube-creators, vertical-video, audio-loudness, denoise-audio
level: शुरुआती
value: दोहराया जा सकने वाला परीक्षण जो दिखाता है कि एक ही CRF पर grain फ़ाइल साइज़ और SSIM को कैसे बदलता है, साथ में साइज़ सीमा में फ़िट करने वाली stdlib स्क्रिप्ट।
format: head-to-head
opening: command-or-code
date: 2027-02-05
publish_at: 2027-02-05T04:00
verified: 2026-12-05
code_test: run
approved: 2026-12-05 owner standing rule 2026-12-04: web articles publish when QA passes; translation reviewed by a separate AI agent (owner decision 2026-12-05 relayed by coordinating session: no native review)
---

```bash
ffmpeg -i in.mp4 -c:v libx264 -preset slow -crf 20 -pix_fmt yuv420p -c:a copy -movflags +faststart out.mp4
```

छोटा जवाब यह है: अपनी असली फ़ाइल रखें, तस्वीर को constant quality सेटिंग (CRF) से दोबारा एन्कोड करें, आवाज़ को ज्यों का त्यों कॉपी करें, फिर नतीजा देखें। CRF का बड़ा अंक छोटी फ़ाइल और कम क्वालिटी देता है। कोई भी lossy री-एन्कोड गणितीय रूप से lossless नहीं होता, इसलिए ईमानदार लक्ष्य ऐसा नुकसान है जो उस आकार में दिखे ही नहीं जिस पर आप सचमुच देखेंगे। यहाँ 20 का मान परीक्षण के लिए हमारा शुरुआती बिंदु है, कोई सार्वभौमिक जवाब नहीं।

## कंप्रेस करने से पहले: क्या इसकी ज़रूरत है?

कंप्रेशन में हमेशा कुछ न कुछ देना पड़ता है। पहले इन्हें जाँचें:

- **जो ज़रूरी नहीं, उसे काटें।** शुरुआत का लंबा सन्नाटा हटाने से बाकी हिस्से को छुए बिना जगह बचती है।
- **रेज़ोल्यूशन देखें।** [Video Checker](/hi/apps/video-checker/) आपके ब्राउज़र में रेज़ोल्यूशन और अवधि दिखाता है, फ़ाइल अपलोड किए बिना।
- **पूछें कि मंज़िल क्या स्वीकार करती है।** कोई प्लेटफ़ॉर्म आपका अपलोड वैसे भी दोबारा एन्कोड कर सकता है, इसलिए बहुत छोटी फ़ाइल भेजने का मतलब दो बार नुकसान हो सकता है।
- **सिर्फ़ container बदलना है?** Stream copy इस्तेमाल करें। [FFmpeg दस्तावेज़](https://ffmpeg.org/ffmpeg.html) कहता है कि यह पैकेट को डीकोड या एन्कोड किए बिना कॉपी करता है, इसलिए क्वालिटी का कोई नुकसान नहीं होता और साइज़ में भी लगभग कोई बचत नहीं होती।

```bash
ffmpeg -i in.mov -c copy out.mp4
```

अगर लक्ष्य container आपकी फ़ाइल का codec नहीं रख सकता, तो यह विफल होगा। हमारे अपने ब्राउज़र टूल्स में कोई वीडियो कंप्रेसर नहीं है: [Image Compressor](/hi/apps/image-compressor/) सिर्फ़ तस्वीरों के लिए है। वीडियो के लिए यह गाइड कंप्यूटर पर FFmpeg इस्तेमाल करती है।

## फ़ाइल छोटी करने के तीन तरीके

| तरीका | आप क्या नियंत्रित करते हैं | कब अच्छा | कमज़ोरी |
| --- | --- | --- | --- |
| Constant quality (CRF) | क्वालिटी का स्तर | आप चाहते हैं कि दिखे सही | अंतिम साइज़ पहले से पता नहीं |
| Target bitrate | लगभग साइज़ | अपलोड की सख़्त सीमा हो | कठिन दृश्य ख़राब दिख सकते हैं |
| कम रेज़ोल्यूशन | पिक्सेल की संख्या | दर्शक छोटी स्क्रीन पर हों | बारीक विवरण और छोटा टेक्स्ट बिगड़ता है |

[FFmpeg codecs दस्तावेज़](https://ffmpeg.org/ffmpeg-codecs.html) बताता है कि `crf` constant quality मोड में क्वालिटी तय करता है, और `preset` तथा `tune` एन्कोडिंग preset और tuning तय करते हैं। धीमा preset कंप्रेस करने में ज़्यादा कंप्यूटिंग समय लगाता है। यह मान कर न चलें कि आपकी फ़ुटेज पर कितनी बचत होगी: एक ही सैंपल पर दो preset आज़माएँ।

## कमांड, विकल्प-दर-विकल्प

- `-c:v libx264` H.264 एन्कोड करता है, जो व्यापक रूप से समर्थित विकल्प है। [YouTube का अपलोड पेज](https://support.google.com/youtube/answer/1722171) 4:2:0 chroma के साथ MP4 में H.264 और रिकॉर्डिंग जैसा ही frame rate सुझाता है।
- `-crf 20` क्वालिटी का नॉब है।
- `-preset slow` दक्षता के बदले समय देता है।
- `-pix_fmt yuv420p` 4:2:0 वीडियो बनाता है।
- `-c:a copy` ऑडियो को बिल्कुल वैसा ही छोड़ता है। अगर MP4 आपका ऑडियो codec नहीं रख सकता, तो `-c:a aac -b:a 192k` इस्तेमाल करें।
- `-movflags +faststart` एन्कोडिंग के बाद index को फ़ाइल की शुरुआत में ले जाता है, जैसा [formats दस्तावेज़](https://ffmpeg.org/ffmpeg-formats.html) बताता है। YouTube का पेज भी यही माँगता है।

frame rate बदलने के लिए `-r` तब तक न जोड़ें जब तक आप सचमुच यही न चाहें।

## पहले छोटे सैंपल पर परखें

लंबा वीडियो एन्कोड करके यह पता करना कि वह ख़राब दिखता है, समय की बर्बादी है। सबसे कठिन सामग्री वाला 20 सेकंड का टुकड़ा काटें: तेज़ गति, अँधेरे हिस्से, grain, पत्ते, confetti या छोटा टेक्स्ट।

```bash
ffmpeg -ss 60 -t 20 -i in.mp4 -c:v libx264 -preset slow -crf 20 -pix_fmt yuv420p -c:a copy sample20.mp4
```

कुछ अंकों के साथ दोहराएँ, जैसे 18, 23 और 28। फिर पूरी स्क्रीन पर, सामान्य गति से, उस स्क्रीन पर देखें जो आपके दर्शक इस्तेमाल करते हैं। हर एक में उसी frame पर रोकें। वह सबसे बड़ा अंक चुनें जिसका नतीजा आप असली से अलग न पहचान पाएँ।

## जब हमने इसे चलाया तो क्या हुआ

हमने FFmpeg 8.1.2 से 4 सेकंड के दो कृत्रिम 720p वीडियो बनाए: एक साफ़ टेस्ट पैटर्न, और वही पैटर्न यादृच्छिक grain जोड़कर। इसे किसी ख़ाली फ़ोल्डर में `c.sh` के रूप में सहेजें और `bash c.sh` चलाएँ। यह `clean.mp4`, `grainy.mp4` और `out.mp4` को ओवरराइट करता है।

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

हमारे रन ने यह छापा:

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

साइज़ बाइट में हैं। SSIM आउटपुट की तुलना उसके स्रोत से करता है; 1 का मतलब उस माप से बिल्कुल एक जैसा। दूसरे build या मशीन पर आपके अंक अलग हो सकते हैं।

इससे तीन बातें लें। पहली, एक ही CRF ने बहुत अलग साइज़ दिए: 18 पर grain वाली फ़ाइल साफ़ फ़ाइल से लगभग दस गुना थी। दूसरी, grain वाली फ़ाइल 18 और 23 के बीच तेज़ी से सिकुड़ी, और उसी कदम पर उसका SSIM काफ़ी गिरा: जो फेंका गया उसमें बहुत कुछ grain था। तीसरी, यह कृत्रिम फ़ुटेज है और कृत्रिम शोर है। यह व्यवहार दिखाता है, वे अंक नहीं जो आपको मिलेंगे।

SSIM छँटाई का अंक है, फ़ैसला नहीं। उसे नहीं पता कि आपके दर्शकों को किस बात की परवाह है। FFmpeg में VMAF माप के लिए [libvmaf filter](https://ffmpeg.org/ffmpeg-filters.html) भी है, अगर आपके build में शामिल हो; हमने इसे यहाँ इस्तेमाल नहीं किया।

## जब साइज़ की सख़्त सीमा हो

अगर कोई फ़ॉर्म या चैट किसी साइज़ से बड़ी चीज़ लेने से मना करे, तो उल्टी तरफ़ से गणना करें: साइज़ को अवधि से भाग देने पर कुल bitrate मिलता है। ऑडियो घटाएँ, और जो बचे वह वीडियो के लिए है। यह स्क्रिप्ट सिर्फ़ standard library इस्तेमाल करती है।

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

`python3 budget.py` चलाएँ। हमारा आउटपुट:

```text
 1 min in 100 MB: video 12805 kbit/s, 0.206 bits per pixel at 1080p30
 5 min in 100 MB: video 2458 kbit/s, 0.040 bits per pixel at 1080p30
20 min in 100 MB: video 518 kbit/s, 0.008 bits per pixel at 1080p30
```

100 MB सिर्फ़ एक उदाहरण है; असली सीमा इस्तेमाल करें, और जाँचें कि वह एक मेगाबाइट को 1,000,000 गिनती है या 1,048,576 बाइट। स्क्रिप्ट container के अतिरिक्त भार के लिए 3% का margin रखती है, जो हमारी धारणा है। जैसे-जैसे प्रति पिक्सेल बिट घटते हैं, साफ़ दिखने वाले नुकसान की उम्मीद करें और कम रेज़ोल्यूशन पर विचार करें।

फिर दो pass में एन्कोड करें, 2458 की जगह अपना अंक रखें (macOS और Linux का syntax; Windows पर `/dev/null` की जगह `NUL` लिखें):

```bash
ffmpeg -y -i in.mp4 -c:v libx264 -b:v 2458k -pass 1 -pix_fmt yuv420p -an -f null /dev/null
ffmpeg -i in.mp4 -c:v libx264 -b:v 2458k -pass 2 -pix_fmt yuv420p -c:a aac -b:a 128k -movflags +faststart out.mp4
```

बाद में असली साइज़ जाँचें; एन्कोडर औसत का लक्ष्य रखता है और उसका वादा नहीं करता।

रेज़ोल्यूशन भी घटाना हो तो दोनों pass में `-vf "scale=-2:720"` जोड़ें। `-2` सम चौड़ाई के साथ aspect ratio बनाए रखता है।

## आम गलतियाँ

- पहले से कंप्रेस हुए export को बार-बार दोबारा कंप्रेस करना। असली फ़ाइल पर लौटें।
- स्रोत फ़ाइल को ओवरराइट करना।
- ये कमांड HDR फ़ुटेज पर बिना जाँचे चलाना। ये 8-bit वीडियो लिखते हैं और HDR से SDR tone mapping नहीं करते, इसलिए रंग गलत दिख सकते हैं। पहले सैंपल परखें।
- फ़ोन जितने छोटे preview पर परखना जबकि दर्शक TV पर देखते हैं।
- ख़राब स्रोत का bitrate बढ़ाकर विवरण लौटने की उम्मीद करना।
- एडिटिंग से पहले कंप्रेस करना। पहले एडिट करें, कंप्रेस सबसे आख़िर में।

अगर समस्या आवाज़ में है, तो कंप्रेशन उसे ठीक नहीं करेगा। [बैकग्राउंड शोर हटाना](@guide:denoise-audio) और [loudness normalize करना](@guide:audio-loudness) देखें। framing के लिए [horizontal से vertical वीडियो](@guide:vertical-video) और कैप्शन के लिए [SRT सबटाइटल बनाना](@guide:srt-subtitles) देखें। हमारी [मुफ़्त AI वीडियो टूल्स](@guide:free-ai-video-tools) गाइड, [YouTube क्रिएटर के लिए AI](@guide:ai-for-youtube-creators) और [मुफ़्त workflow चेकलिस्ट](@res:free-workflow) बाकी प्रक्रिया को कवर करते हैं।

## गहराई में

**grain महँगा क्यों है।** वीडियो एन्कोडर frames के बीच और भीतर जो मिलता-जुलता है उसे दोबारा इस्तेमाल करके जगह बचाता है। यादृच्छिक grain हर frame में अलग होता है, इसलिए दोबारा इस्तेमाल करने को बहुत कम है। एन्कोडिंग से पहले denoise करने से छोटी फ़ाइलें बनती हैं पर तस्वीर बदल जाती है, और यह एक रचनात्मक फ़ैसला है।

**निष्पक्ष तुलना।** SSIM केवल समान रेज़ोल्यूशन और frame alignment वाली फ़ाइलों पर चलाएँ। अगर आपने आउटपुट छोटा किया है, तो तुलना से पहले उसे वापस बड़ा करें, और बताएँ कि आपने ऐसा किया।

**नए codec।** आपके FFmpeg में H.265 या AV1 एन्कोडर हो सकते हैं। उनके CRF अंक H.264 के अंकों के साथ अदला-बदली करने लायक नहीं हैं, और आपको लक्ष्य डिवाइस पर playback की पुष्टि करनी चाहिए। हमने उन्हें यहाँ नहीं परखा।

**परीक्षण की सीमाएँ।** चार सेकंड, कृत्रिम सामग्री, एक preset और एक मशीन। हमने कोई औपचारिक देखने का परीक्षण नहीं किया।

## अक्सर पूछे जाने वाले सवाल

### क्या वीडियो बिल्कुल बिना नुकसान के कंप्रेस हो सकता है?

काम की बचत के साथ शायद ही कभी। Stream copy कुछ नहीं खोता पर साइज़ मुश्किल से बदलता है। lossy री-एन्कोडिंग जगह बचाती है और कुछ खोती है।

### कौन-सा CRF इस्तेमाल करूँ?

वह सबसे बड़ा अंक जो आपके अपने सैंपल पर आपको अब भी वैसा ही दिखे। फ़ुटेज इतनी अलग होती है कि एक जवाब नहीं हो सकता।

### मेरी फ़ाइल बड़ी क्यों हो गई?

स्रोत शायद पहले से ही आपकी सेटिंग की माँग से ज़्यादा कंप्रेस था। स्रोत रखें, या बड़ा CRF आज़माएँ।

### क्या `-c:a copy` क्वालिटी पर असर डालता है?

नहीं। ऑडियो पैकेट बिना बदले आगे बढ़ा दिए जाते हैं।

### क्या कोई मुफ़्त ऑनलाइन कंप्रेसर ठीक है?

हो सकता है, पर आप अपनी फ़ाइल किसी और को अपलोड करते हैं। पहले उनकी निजता शर्तें पढ़ें। FFmpeg आपके अपने कंप्यूटर पर चलता है।
