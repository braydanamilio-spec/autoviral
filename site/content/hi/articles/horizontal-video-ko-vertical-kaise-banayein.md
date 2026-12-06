---
id: vertical-video
title: Horizontal वीडियो को मुफ़्त में Vertical 9:16 बनाएँ
seo_title: Horizontal वीडियो को Vertical 9:16 बनाएँ, मुफ़्त
description: 16:9 वीडियो को Shorts, Reels या TikTok के लिए मुफ़्त में 9:16 बनाएँ: crop, धुँधला बैकग्राउंड या पट्टियाँ चुनें, ब्राउज़र या FFmpeg से।
order: 213
category: workflows
tags: vertical वीडियो|Shorts|वीडियो
tagkeys: vertical-video|shorts|video
flow: framing चुनें>क्लिप काटें>नया frame दें>कैप्शन जोड़ें>फ़ोन पर देखें
glance: लागत=मुफ़्त|आम आउटपुट=1080 x 1920|समझौता=crop में लगभग एक-तिहाई चौड़ाई बचती है
anchors: horizontal वीडियो को vertical बनाएँ|16:9 से 9:16|लंबे वीडियो से Shorts बनाएँ|ffmpeg crop 9:16
sources: YouTube Help: three-minute Shorts|https://support.google.com/youtube/answer/15424877;;YouTube Help: get started with Shorts|https://support.google.com/youtube/answer/10059070;;TikTok Ads: auction in-feed ad specifications|https://ads.tiktok.com/resources/help/article/tiktok-auction-in-feed-ads;;Instagram Platform: IG User Media (Reels specifications)|https://developers.facebook.com/documentation/instagram-platform/instagram-graph-api/reference/ig-user/media;;FFmpeg filters: crop, scale, pad, overlay, boxblur|https://ffmpeg.org/ffmpeg-filters.html;;FFmpeg: streamcopy|https://ffmpeg.org/ffmpeg.html
related: free-ai-video-tools, ai-for-youtube-creators, screen-recording, srt-subtitles, audio-loudness
level: शुरुआती
value: crop, blur या layout के लिए निर्णय तालिका, परखे हुए FFmpeg कमांड, और एक stdlib स्क्रिप्ट जो crop window निकालती है और बताती है कि तस्वीर का कितना हिस्सा खोता है।
format: decision-tree
opening: generic-you-situation
date: 2027-02-04
publish_at: 2027-02-04T04:00
verified: 2026-12-05
code_test: run
approved: 2026-12-05 owner standing rule 2026-12-04: web articles publish when QA passes; translation reviewed by a separate AI agent (owner decision 2026-12-05 relayed by coordinating session: no native review)
---

आपके पास एक अच्छा widescreen वीडियो है और आप उसे फ़ोन पर सीधा खड़ा दिखाना चाहते हैं। इसके मुफ़्त तरीके: अगर विषय एक ही हिस्से में रहता है तो 9:16 window में **crop** करें, या अगर किनारे मायने रखते हैं तो पूरी तस्वीर को धुँधले बैकग्राउंड पर **fit** करें। [Vertical Clipper](/hi/apps/vertical-clipper/) दोनों काम आपके ब्राउज़र में फ़ाइल अपलोड किए बिना करता है; FFmpeg दोनों command line से करता है। एक आम आउटपुट साइज़ 1080 x 1920 है।

## पहले framing चुनें

फ़ोन का आकार खड़ा करना कोई resize नहीं है। 16:9 frame की पूरी ऊँचाई रखकर उसे 9:16 में काटने पर चौड़ाई का सिर्फ़ लगभग 31.6% बचता है। तय करें कि आप क्या खो सकते हैं।

| आपकी फ़ुटेज | इस्तेमाल करें | क्यों |
| --- | --- | --- |
| एक व्यक्ति, लगभग स्थिर | Crop | चेहरा स्क्रीन भर देता है |
| वक्ता जो दो जगहों के बीच जाता है | Crop, कई क्लिप में बाँटकर | हर क्लिप को अपनी स्थिति मिलती है |
| Screen recording, स्लाइड, चार्ट | धुँधले बैकग्राउंड के साथ fit | काटने से शब्द हट जाएँगे |
| दूर-दूर खड़े दो लोग | Fit, या हर वक्ता की अलग क्लिप | एक संकरी window दोनों को नहीं रख सकती |
| छोटा टेक्स्ट जिसे पढ़ना ज़रूरी हो | दोबारा रिकॉर्ड करें या vertical रूप में फिर बनाएँ | सिकुड़ा टेक्स्ट फ़ोन पर अपठनीय हो सकता है |

तेज़ निर्णय का रास्ता:

1. कई पलों पर रोकें। चौड़ाई के एक-तिहाई जितनी संकरी window बनाएँ (या कल्पना करें)।
2. क्या मायने रखने वाली हर चीज़ window की एक ही स्थिति के भीतर रहती है? Crop करें।
3. क्या वह तभी फ़िट होती है जब window कुछ समयों पर कूदे? उन समयों पर वीडियो बाँटें।
4. नहीं तो पूरी तस्वीर fit करें, और ख़ाली जगह शीर्षक या कैप्शन के लिए इस्तेमाल करें।

## प्लेटफ़ॉर्म क्या कहते हैं

2026-12-05 को जाँचा गया, और प्लेटफ़ॉर्म के पेज बदलते रहते हैं:

- **YouTube:** उसका [Shorts सहायता पेज](https://support.google.com/youtube/answer/15424877) कहता है कि बताई गई तारीखों के बाद अपलोड किए गए **square या vertical** aspect ratio वाले, **तीन मिनट** तक के वीडियो Shorts में गिने जाते हैं। एक और [सहायता पेज](https://support.google.com/youtube/answer/10059070) Shorts का अधिकतम रेज़ोल्यूशन 1080p बताता है।
- **TikTok विज्ञापन:** [in-feed auction विज्ञापन विनिर्देश](https://ads.tiktok.com/resources/help/article/tiktok-auction-in-feed-ads) non-Spark विज्ञापनों के लिए कम से कम 540 x 960 का vertical 9:16 सुझाता है। यह विज्ञापन का विनिर्देश है, साधारण पोस्ट का नियम नहीं।
- **API के ज़रिए Instagram Reels:** [publishing reference](https://developers.facebook.com/documentation/instagram-platform/instagram-graph-api/reference/ig-user/media) crop या ख़ाली जगह से बचने के लिए 9:16 सुझाता है, 23 से 60 FPS के साथ। ऐप से अपलोड करने पर दूसरी सीमाएँ लग सकती हैं।

हम "safe zone" के पिक्सेल अंक प्रकाशित नहीं करते। बटन और कैप्शन अलग-अलग ऐप और format में स्क्रीन के अलग हिस्से ढकते हैं, इसलिए असली फ़ोन पर preview करें।

## विकल्प 1: ब्राउज़र में Vertical Clipper से

1. [Vertical Clipper](/hi/apps/vertical-clipper/) खोलें और अपने डिवाइस से वीडियो फ़ाइल चुनें। YouTube या सोशल पोस्ट के लिंक स्वीकार नहीं किए जाते।
2. क्लिप के लिए **आरंभ (सेकंड)** और **अंत (सेकंड)** तय करें। शुरुआत पहले 30 सेकंड से होती है; आप 20 क्लिप तक बना सकते हैं।
3. **फ़्रेमिंग** के तहत **भरने के लिए क्रॉप** चुनें और horizontal स्थिति, vertical स्थिति तथा zoom (4 गुना तक) खिसकाएँ, या **धुंधली पृष्ठभूमि पर पूरी तस्वीर** चुनें।
4. चाहें तो SRT या WebVTT फ़ाइल जोड़ें। cue का समय क्लिप की शुरुआत से गिना जाता है, इसलिए अगर आपकी फ़ाइल पूरे वीडियो के हिसाब से है तो offset इस्तेमाल करें।
5. आउटपुट साइज़ चुनें, 720 x 1280 (डिफ़ॉल्ट) या 1080 x 1920, और **यह क्लिप निर्यात करें** या **सभी निर्यात करें** दबाएँ।
6. हर फ़ाइल डाउनलोड करके देखें।

शुरू करने से पहले जान लें:

- export **real time** में होता है: एक मिनट की क्लिप में लगभग एक मिनट लगता है, और टैब दिखाई देते रहना चाहिए;
- हर क्लिप के लिए crop की स्थिति तय रहती है; वह चेहरों का पीछा नहीं करती;
- वीडियो दोबारा एन्कोड होता है, इसलिए कुछ क्वालिटी खोती है;
- नतीजा आपके ब्राउज़र के अनुसार MP4 या WebM होता है; जाँचें कि आपकी मंज़िल उसे स्वीकार करती है;
- डैश वाला safe-area बॉक्स टूल की मोटी-मोटी गाइड है, प्लेटफ़ॉर्म का विनिर्देश नहीं, और export नहीं होता।

## विकल्प 2: FFmpeg से

ये तीन कमांड FFmpeg 8.1.2 पर 1920 x 1080 के कृत्रिम टेस्ट वीडियो के साथ चले, और हर एक ने 1080 x 1920 की फ़ाइल बनाई। [filter दस्तावेज़](https://ffmpeg.org/ffmpeg-filters.html) इस्तेमाल हुए हर filter को समझाता है।

**बीच से crop:**

```bash
ffmpeg -i in.mp4 -vf "crop=ih*9/16:ih,scale=1080:1920,setsar=1" -c:v libx264 -c:a copy crop.mp4
```

**काली पट्टियों के साथ पूरी तस्वीर:**

```bash
ffmpeg -i in.mp4 -vf "scale=1080:1920:force_original_aspect_ratio=decrease,pad=1080:1920:(ow-iw)/2:(oh-ih)/2,setsar=1" -c:v libx264 -c:a copy bars.mp4
```

**धुँधली कॉपी के ऊपर पूरी तस्वीर:**

```bash
ffmpeg -i in.mp4 -vf "split[a][b];[a]scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,boxblur=20:2[bg];[b]scale=1080:1920:force_original_aspect_ratio=decrease[fg];[bg][fg]overlay=(W-w)/2:(H-h)/2,setsar=1" -c:v libx264 -c:a copy blur.mp4
```

तस्वीर को दोबारा एन्कोड करना ही पड़ता है; `-c:a copy` [ऑडियो stream को ज्यों का त्यों](https://ffmpeg.org/ffmpeg.html) रखता है। अगर आपका ऑडियो format MP4 में नहीं जा सकता, तो उसकी जगह `-c:a aac` रखें। एक मिनट के निशान से 30 सेकंड export करने के लिए आउटपुट नाम से पहले `-ss 60 -t 30` जोड़ें।

## बीच से हटे विषय के लिए crop निकालें

अगर वक्ता बीच से बाईं ओर खड़ा है, तो उसकी स्थिति 0 (बायाँ किनारा) से 1 (दायाँ किनारा) के बीच के अंक के रूप में दें। standard library वाली यह स्क्रिप्ट window की गणना करती है और कमांड छापती है। इसे चलने के लिए FFmpeg नहीं चाहिए और यह कोई वीडियो नहीं खोलती।

```python
def even(x):
    return int(x // 2) * 2

def crop_window(sw, sh, centre=0.5, tw=1080, th=1920):
    """Largest 9:16 window; centre = subject position, 0 left .. 1 right."""
    if sw * th >= sh * tw:          # source is wider than the target
        w, h = even(sh * tw / th), even(sh)
    else:
        w, h = even(sw), even(sw * th / tw)
    x = even(min(max(centre * sw - w / 2, 0), sw - w))
    return w, h, x, (sh - h) // 2

def report(sw, sh, centre=0.5):
    w, h, x, y = crop_window(sw, sh, centre)
    kept = 100 * w * h / (sw * sh)
    return w, h, x, y, round(kept, 1), round(1080 / w, 2)

def fitted(sw, sh, tw=1080, th=1920):
    """Size of the whole picture placed inside the vertical frame."""
    k = min(tw / sw, th / sh)
    w, h = even(sw * k), even(sh * k)
    return w, h, round(100 * w * h / (tw * th), 1)

def command(src, sw, sh, centre, out="vertical.mp4"):
    w, h, x, y = crop_window(sw, sh, centre)
    vf = f"crop={w}:{h}:{x}:{y},scale=1080:1920,setsar=1"
    return ["ffmpeg", "-i", src, "-vf", vf, "-c:v", "libx264",
            "-c:a", "copy", out]

if __name__ == "__main__":
    for sw, sh in ((1280, 720), (1920, 1080), (3840, 2160)):
        w, h, x, y, kept, up = report(sw, sh)
        print(f"{sw}x{sh}: crop {w}x{h} at x={x}, keeps {kept}%, scale x{up}")
    print("fit 1920x1080:", fitted(1920, 1080))
    print(" ".join(command("in.mp4", 1920, 1080, 0.3)))

    assert crop_window(1920, 1080) == (606, 1080, 656, 0)
    assert crop_window(1920, 1080, 0.0)[2] == 0
    assert crop_window(1920, 1080, 1.0)[2] == 1920 - 606
    assert fitted(1920, 1080)[:2] == (1080, 606)
    assert crop_window(1080, 1920)[:2] == (1080, 1920)
```

इसे `vertical.py` के रूप में सहेजें और `python3 vertical.py` चलाएँ। हमारे रन ने यह छापा:

```text
1280x720: crop 404x720 at x=438, keeps 31.6%, scale x2.67
1920x1080: crop 606x1080 at x=656, keeps 31.6%, scale x1.78
3840x2160: crop 1214x2160 at x=1312, keeps 31.6%, scale x0.89
fit 1920x1080: (1080, 606, 31.6)
ffmpeg -i in.mp4 -vf crop=606:1080:272:0,scale=1080:1920,setsar=1 -c:v libx264 -c:a copy vertical.mp4
```

इन अंकों को क्वालिटी की चेतावनी की तरह पढ़ें। 720p से crop 2.67 गुना बड़ा किया जाता है, 1080p से 1.78 गुना, जबकि 4K को छोटा किया जाता है। बड़ा करने से कोई विवरण नहीं जुड़ता। fit में पूरी तस्वीर vertical frame का सिर्फ़ 31.6% घेरती है, इसलिए उसका टेक्स्ट छोटा हो जाता है।

## जाँचने लायक गड्ढे

- स्रोत में **जले हुए (burned-in) सबटाइटल** crop से कट सकते हैं। साफ़ master से शुरू करें और reframing के बाद कैप्शन जोड़ें। [SRT सबटाइटल कैसे बनाएँ](@guide:srt-subtitles) देखें।
- किनारों पर **लोगो और lower thirds** ग़ायब हो जाते हैं या आधे रह जाते हैं।
- **तेज़ गति** frame से बाहर जा सकती है। सिर्फ़ thumbnail नहीं, पूरी क्लिप देखें।
- **आवाज़** reframing से बेहतर नहीं होती। [हमारी loudness गाइड](@guide:audio-loudness) से जाँचें।
- **अधिकार।** केवल वही फ़ुटेज और संगीत दोबारा इस्तेमाल करें जो आपका है या जिसकी आपको अनुमति है।

अच्छी क्लिप को ऐसी शुरुआत भी चाहिए जो अकेले समझ आए। योजना के लिए [YouTube क्रिएटर के लिए AI](@guide:ai-for-youtube-creators), [मुफ़्त AI वीडियो टूल्स](@guide:free-ai-video-tools) और [मुफ़्त AI workflow चेकलिस्ट](@res:free-workflow) पढ़ें। कृत्रिम आवाज़ या तस्वीर वाली कोई भी चीज़ प्रकाशित करने से पहले देखें कि हम [AI सामग्री का खुलासा](@page:ai) कैसे करते हैं।

## गहराई में

**सम अंक क्यों।** स्क्रिप्ट साइज़ और offset को नीचे की ओर सम मानों पर गोल करती है, जो आम 4:2:0 pixel format के लिए सुरक्षित विकल्प है। इससे window ठीक 607.5 की जगह 606 पिक्सेल बनती है, यानी 1080 x 1920 पर scale करने पर बहुत हल्का खिंचाव।

**Sample aspect ratio।** `setsar=1` पिक्सेल को चौकोर चिह्नित करता है, ताकि player नतीजे को न खींचे। हमारे crop परीक्षण में probe ने 9:16 का display ratio बताया।

**ब्राउज़र टूल रिकॉर्ड कैसे करता है।** यह आपकी फ़ाइल चलाता है, हर frame को canvas पर बनाता है और MediaRecorder से उस canvas को ऑडियो के साथ रिकॉर्ड करता है, माँगे गए मान 1080p के लिए 8 Mbps और 720p के लिए 5 Mbps हैं। असली एन्कोडिंग ब्राउज़र तय करता है।

**हिलते विषय।** यहाँ का कोई भी तरीका चेहरे को track नहीं करता। क्लिप में बाँटना इसका हाथ से किया जाने वाला विकल्प है। लगातार गति के लिए keyframes वाला वीडियो एडिटर इस्तेमाल करें।

**हमारे परीक्षण की सीमाएँ।** हमने कृत्रिम फ़ुटेज पर आउटपुट के आयाम जाँचे। हमने तस्वीर की क्वालिटी की तुलना नहीं की, घुमाई हुई फ़ोन फ़ाइलें या HDR स्रोत नहीं परखे, और नतीजे किसी प्लेटफ़ॉर्म पर अपलोड नहीं किए।

## अक्सर पूछे जाने वाले सवाल

### क्या Shorts के लिए 1:1 square काफ़ी है?

YouTube का पेज तीन मिनट तक के square या vertical वीडियो गिनता है। square लंबी फ़ोन स्क्रीन को नहीं भरता।

### 720 x 1280 export करूँ या 1080 x 1920?

जब आपके स्रोत में पर्याप्त विवरण हो और डिवाइस उसे आराम से रिकॉर्ड कर सके, तो 1080 x 1920 इस्तेमाल करें; नहीं तो 720 x 1280 आज़माएँ।

### क्या Vertical Clipper मेरा वीडियो अपलोड करता है?

नहीं। वह ब्राउज़र टैब के भीतर ही पढ़ा, चलाया और रिकॉर्ड किया जाता है।

### क्या इसके बजाय वीडियो को 90 डिग्री घुमा सकता हूँ?

इससे दर्शकों को सब कुछ तिरछा दिखेगा। तभी घुमाएँ जब फ़ुटेज खड़ी शूट हुई हो पर आड़ी सहेजी गई हो।

### क्या बिना टाइप किए कैप्शन मिल सकते हैं?

[सबटाइटल स्टूडियो](/hi/apps/subtitle-studio/) आपके ब्राउज़र में बोली से मसौदा बना सकता है। वीडियो में जलाने से पहले उसे पढ़ें।
