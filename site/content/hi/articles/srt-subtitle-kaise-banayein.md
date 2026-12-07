---
id: srt-subtitles
title: मुफ़्त SRT सबटाइटल कैसे बनाएँ और ठीक करें
seo_title: मुफ़्त SRT सबटाइटल कैसे बनाएँ और ठीक करें
description: ब्राउज़र में स्पीच-टू-टेक्स्ट से मुफ़्त SRT सबटाइटल बनाएँ, फिर ग़लत शब्द, लंबी पंक्तियाँ और टाइमिंग ठीक करें, चलने वाली Python जाँच के साथ।
order: 205
category: workflows
tags: SRT सबटाइटल|आवाज़ से टेक्स्ट|वीडियो
tagkeys: subtitles|speech-to-text|video
flow: ट्रांसक्राइब>शब्द सुधारें>पंक्ति की लंबाई सुधारें>टाइमिंग सुधारें>जाँचें>अपलोड
glance: लागत=मुफ़्त, ब्राउज़र में चलता है|फ़ाइल=सादी UTF-8 .srt|ज़रूरी=हर पंक्ति खुद पढ़ें
anchors: SRT सबटाइटल कैसे बनाएँ|मुफ़्त SRT जनरेटर|सबटाइटल टाइमिंग ठीक करें|आवाज़ से सबटाइटल
sources: YouTube Help: supported subtitle files|https://support.google.com/youtube/answer/2734698;;Netflix: Timed Text general requirements|https://partnerhelp.netflixstudios.com/hc/en-us/articles/215758617-Timed-Text-Style-Guide-General-Requirements;;Netflix: English (USA) timed text style guide|https://partnerhelp.netflixstudios.com/hc/en-us/articles/217350977-English-USA-Timed-Text-Style-Guide;;OpenAI Whisper model card|https://github.com/openai/whisper/blob/main/model-card.md;;MDN: WebVTT format|https://developer.mozilla.org/en-US/docs/Web/API/WebVTT_API/Web_Video_Text_Tracks_Format;;YouTube Help: add subtitles|https://support.google.com/youtube/answer/2734796
related: free-ai-video-tools, ai-for-youtube-creators, youtube-subtitles-fix, free-workflow, ai-meeting-notes
level: शुरुआती
value: केवल स्टैंडर्ड लाइब्रेरी वाली परखी हुई स्क्रिप्ट, जो ओवरलैप और पढ़ने में कठिन क्यू पकड़ती और टाइमिंग खिसकाती है, साथ में लक्षण के हिसाब से सुधार तालिका।
format: troubleshooting-walkthrough
opening: direct-answer
date: 2026-12-28
publish_at: 2026-12-28T04:00
verified: 2026-12-05
code_test: run
approved: 2026-12-05 owner standing rule 2026-12-04: web articles publish when QA passes; translation reviewed by a separate AI agent (owner decision 2026-12-05 relayed by coordinating session: no native review)
---

मुफ़्त में SRT सबटाइटल बनाने के लिए [सबटाइटल स्टूडियो](/hi/apps/subtitle-studio/) खोलें, "ऑडियो या वीडियो से ऑटो सबटाइटल" के नीचे अपना वीडियो या ऑडियो जोड़ें, बोली जाने वाली भाषा चुनें, **सबटाइटल बनाएँ** दबाएँ, इनपुट बॉक्स में टेक्स्ट ठीक करें और `.srt` फ़ाइल डाउनलोड करें। आवाज़ की पहचान (Whisper) आपके ब्राउज़र में चलती है: मॉडल डाउनलोड होता है, आपकी रिकॉर्डिंग अपलोड नहीं होती। मसौदे को फिर भी किसी इंसान को पढ़ना होगा।

## SRT फ़ाइल के अंदर क्या होता है

SRT फ़ाइल सादा टेक्स्ट होती है। हर सबटाइटल (एक "cue") में एक संख्या, समय-सीमा, टेक्स्ट की एक या ज़्यादा पंक्तियाँ, और फिर एक खाली पंक्ति होती है:

```text
1
00:00:01,000 --> 00:00:03,500
Hello and welcome.

2
00:00:03,600 --> 00:00:06,000
Today we make subtitles.
```

समय घंटे, मिनट, सेकंड, फिर **कॉमा** और मिलीसेकंड के रूप में लिखा जाता है। [YouTube का सहायता पेज](https://support.google.com/youtube/answer/2734698) SubRip (.srt) को अपने बुनियादी प्रारूपों में गिनता है, कहता है कि फ़ाइल सादी UTF-8 होनी चाहिए और स्टाइल मार्कअप पहचाना नहीं जाता। WebVTT इसका क़रीबी रिश्तेदार है, पर वह `WEBVTT` पंक्ति से शुरू होता है और [मिलीसेकंड से पहले पूर्णविराम (dot)](https://developer.mozilla.org/en-US/docs/Web/API/WebVTT_API/Web_Video_Text_Tracks_Format) लगाता है। इसलिए `.vtt` का नाम बदलकर `.srt` कर देने से वह कन्वर्ट नहीं होता।

## पहला मसौदा बनाएँ

हमारे दो मुफ़्त टूल SRT बना सकते हैं। आगे क्या करना है, उसके हिसाब से चुनें।

| | [आवाज़ से टेक्स्ट](/hi/apps/speech-to-text/) | [सबटाइटल स्टूडियो](/hi/apps/subtitle-studio/) |
| --- | --- | --- |
| इनपुट | ऑडियो फ़ाइल, वीडियो फ़ाइल या माइक्रोफ़ोन | ऑडियो या वीडियो फ़ाइल, या मौजूदा .srt, .vtt, .ass |
| टाइमिंग का स्रोत | Whisper के सेगमेंट टाइमस्टैम्प | Whisper के शब्द-स्तरीय टाइमस्टैम्प, क्यू में समूहित |
| मॉडल | tiny (लगभग 44 MB), base (लगभग 80 MB) | tiny (लगभग 41 MB), base (लगभग 77 MB) |
| डाउनलोड | .txt, .srt, .vtt | SRT, WebVTT, ASS |
| पंक्ति की लंबाई पर नियंत्रण | नहीं | 32, 37, 42 अक्षर या बंद; 1 या 2 पंक्तियाँ |
| किसके लिए बेहतर | झटपट सबटाइटल फ़ाइल वाला ट्रांसक्रिप्ट | ऐसे सबटाइटल जिन्हें आप सुधारना चाहते हैं |

सबटाइटल स्टूडियो में चरण:

1. ऑटो सबटाइटल वाले हिस्से तक स्क्रॉल करें और अपनी फ़ाइल जोड़ें।
2. मॉडल चुनें। डिवाइस सँभाल सके तो पहले base आज़माएँ, और बहुत धीमा हो तो tiny।
3. भाषा पता हो तो अपने-आप पहचान के बजाय बोली जाने वाली भाषा चुनें।
4. **सबटाइटल बनाएँ** दबाएँ और इंतज़ार करें। पहली बार में मॉडल डाउनलोड होता है।
5. क्यू इनपुट बॉक्स में दिखते हैं। नीचे का आउटपुट बॉक्स आपके बदलावों के साथ चलता है।
6. **डाउनलोड करें** दबाएँ।

आवाज़ से टेक्स्ट वाले टूल में एक फंदा: उसके `.srt` और `.vtt` बटन पहचाने गए सेगमेंट से फ़ाइल बनाते हैं, ट्रांसक्रिप्ट बॉक्स से **नहीं**। उस बॉक्स में आप जो शब्द सुधारते हैं, वे कॉपी किए टेक्स्ट और `.txt` फ़ाइल में पहुँचते हैं, सबटाइटल फ़ाइल में नहीं। सबटाइटल सुधारने के लिए SRT डाउनलोड करें, उसे सबटाइटल स्टूडियो में खोलें और वहीं संपादित करें।

## शब्द सुधारें

[Whisper मॉडल कार्ड](https://github.com/openai/whisper/blob/main/model-card.md) चेतावनी देता है कि मॉडल ऐसा टेक्स्ट लिख सकता है जो कभी बोला ही नहीं गया, खुद को दोहरा सकता है, और कुछ भाषाओं, लहजों और बोलियों में कम सटीक होता है (देखें [AI हैलुसिनेशन](@guide:hallucination))। इसलिए वीडियो चलाकर साथ-साथ पढ़ें। ख़ासकर इन पर नज़र रखें:

- नाम, उत्पादों के नाम और तकनीकी शब्द;
- संख्याएँ, क़ीमतें, तारीख़ें और नकार ("can" बनाम "cannot");
- ख़ामोशी या संगीत के दौरान दिखने वाले वाक्य;
- एक ही वाक्यांश का कई बार दोहराव।

अगर विराम-चिह्नों के लिए चैटबॉट की मदद चाहें, तो उससे कहें कि संख्याएँ और समय-सीमाएँ न बदले, फिर नीचे वाली जाँच चलाएँ। निजी रिकॉर्डिंग ऐसी सेवा में न चिपकाएँ जिसे आपने जाँचा नहीं। देखें [AI का सुरक्षित इस्तेमाल](@guide:safety)।

## पंक्ति की लंबाई और पढ़ने की रफ़्तार सुधारें

Netflix अपनी प्रस्तुतियों के लिए डिलीवरी नियम प्रकाशित करता है। वे उपयोगी पैमाना हैं, आपके चैनल के लिए क़ानून नहीं। [सामान्य आवश्यकताएँ](https://partnerhelp.netflixstudios.com/hc/en-us/articles/215758617-Timed-Text-Style-Guide-General-Requirements) अधिकतम दो पंक्तियाँ और सेकंड के पाँच-छठे हिस्से से 7 सेकंड तक का क्यू मानती हैं। [अंग्रेज़ी स्टाइल गाइड](https://partnerhelp.netflixstudios.com/hc/en-us/articles/217350977-English-USA-Timed-Text-Style-Guide) प्रति पंक्ति 42 अक्षर और वयस्क कार्यक्रमों के लिए प्रति सेकंड अधिकतम 20 अक्षर तय करती है।

सबटाइटल स्टूडियो का डिफ़ॉल्ट 42 अक्षर और 2 पंक्तियाँ है। जो क्यू फ़िट न हो, वह कई क्यू में कट जाता है, और शब्द-टाइमिंग उपलब्ध न होने पर समय अक्षरों के अनुपात में बँटता है। नए कट-बिंदु कान से जाँचें। टूल पढ़ने के लिए बहुत तेज़ क्यू को ठीक नहीं करता: वाक्य छोटा करें या क्यू लंबा करें।

## टाइमिंग सुधारें

| लक्षण | संभावित कारण | उपाय |
| --- | --- | --- |
| हर पंक्ति बराबर देर से | स्थिर अंतर, जैसे नया इंट्रो हटा दिया गया | **शिफ़्ट** में ऋणात्मक संख्या |
| हर पंक्ति बराबर पहले | शुरुआत में कुछ जोड़ा गया | **शिफ़्ट** में धनात्मक संख्या |
| शुरू में ठीक, बाद में बढ़ती गड़बड़ | अलग फ़्रेम रेट या प्लेबैक स्पीड | सभी समय एक गुणक से खींचें |
| कट के बाद एक हिस्सा बेमेल | वीडियो संपादित हुआ | कट से आगे फिर टाइम करें, या दोबारा ट्रांसक्राइब करें |
| दो क्यू एक साथ स्क्रीन पर | ओवरलैप करता समय | अगला शुरू होने से पहले पहला ख़त्म करें |
| अजीब अक्षर | ग़लत टेक्स्ट एन्कोडिंग | UTF-8 में सहेजें |

**शिफ़्ट** सेकंड में है। धन चिह्न सबटाइटल को देर से दिखाता है, ऋण पहले, और समय कभी शून्य से नीचे नहीं जाता।

फ़्रेम-रेट वाला मेनू हर समय को एक तय अनुपात से गुणा करता है। "23.976 → 25" वाली प्रविष्टि लगभग 1.0427 से गुणा करती है, जिससे समय बाद में खिसकते हैं। "25 → 23.976" लगभग 0.959 से गुणा करती है। केवल लेबल पर भरोसा न करें: चुनने के बाद वीडियो के **अंत** के पास की एक पंक्ति परखें। अगर खिसकाव दोगुना हो गया, तो उलटी प्रविष्टि लगाएँ।

## Python से फ़ाइल जाँचें

ऊपर के टूल ओवरलैप या पढ़ने की रफ़्तार नहीं बताते। यह स्क्रिप्ट केवल स्टैंडर्ड लाइब्रेरी इस्तेमाल करती है, नेटवर्क नहीं चाहिए, और समय को खिसका या खींच भी सकती है।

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

इसे `srtcheck.py` नाम से सहेजें और `python3 srtcheck.py` चलाएँ। जब हमने यह ब्लॉक चलाया, तो इसने यह छापा:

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

अपनी फ़ाइल पर लगाने के लिए `SAMPLE` की जगह `open("video.srt", encoding="utf-8-sig").read()` रखें, `assert` वाली पंक्तियाँ हटाएँ (वे नमूने के बारे में हैं), और नतीजा नई फ़ाइल में सहेजें: `open("fixed.srt", "w", encoding="utf-8").write(write(retime(cues, shift_ms=1500)))`। `encoding` के बिना कुछ सिस्टम (अक्सर Windows) एक्सेंट वाले टेक्स्ट पर विफल हो जाते हैं या ग़लत एन्कोडिंग में सहेजते हैं। मूल फ़ाइल सँभालकर रखें।

पार्सर जानबूझकर सख़्त है: खाली पंक्ति गायब हो या कॉमा की जगह बिंदु (dot) हो तो रुक जाता है। ढीला रीडर ऐसे क्यू को चुपचाप छोड़ सकता है, इसलिए यहाँ साफ़ दिखने वाली त्रुटि ज़्यादा काम की है। रिपोर्ट में क्यू संख्या फ़ाइल के ऊपर से गिनी जाती है।

## YouTube पर अपलोड करें

YouTube Studio में [दस्तावेज़ में दिए चरण](https://support.google.com/youtube/answer/2734796) ये हैं: **Subtitles** खोलें, वीडियो चुनें, भाषा जोड़ें, **Add** दबाएँ, **Upload file** चुनें, **With timing** लें, **Continue** दबाएँ, फ़ाइल चुनें और सहेजें। फिर कैप्शन चालू करके वीडियो देखें।

अगर आप वीडियो भी संपादित करते हैं, तो [मुफ़्त AI वीडियो टूल](@guide:free-ai-video-tools), [YouTube क्रिएटर्स के लिए AI](@guide:ai-for-youtube-creators) और [मुफ़्त AI टूल वर्कफ़्लो](@guide:free-workflow) देखें। कॉल की रिकॉर्डिंग के लिए सारांश वाला पहलू [AI मीटिंग नोट्स](@guide:ai-meeting-notes) में है, और [टोकन क्या हैं](@guide:tokens) बताता है कि मॉडल टेक्स्ट को टुकड़ों में कैसे काटते हैं।

## गहराई में

**टाइमस्टैम्प कैसे बनते हैं।** दोनों टूल ब्राउज़र में ऑडियो को 16 kHz में डिकोड करते हैं और ओवरलैप वाली 30-सेकंड की खिड़कियों में ट्रांसक्राइब करते हैं। आवाज़ से टेक्स्ट वाला टूल Whisper से सेगमेंट टाइमस्टैम्प माँगता है। सबटाइटल स्टूडियो शब्द-स्तरीय टाइमस्टैम्प माँगता है, फिर नया क्यू शुरू करता है: ठहराव पर, वाक्य के अंत के चिह्न के बाद, अधिकतम अवधि पार होने पर, या जब टेक्स्ट और न समाए। ये मॉडल के अनुमान हैं, इसलिए क्यू आवाज़ से थोड़ा पहले या बाद में शुरू हो सकता है।

**SRT में शब्द-टाइमिंग नहीं रहती।** SRT केवल क्यू की सीमा रखता है। ऑटो सबटाइटल के बाद स्टूडियो इनपुट बॉक्स के SRT टेक्स्ट से काम करता है, इसलिए उससे बने कराओके ASS को शब्द-दर-शब्द जाँचना चाहिए।

**स्टीरियो फ़ाइलें।** टूल पहले दो चैनलों का औसत लेते हैं। अगर कोई वक्ता बहुत धीमे चैनल पर है, तो ट्रांसक्राइब करने से पहले ऑडियो मिक्स सुधारें।

**मॉडल का चुनाव।** [Whisper रिपॉज़िटरी](https://github.com/openai/whisper) tiny और base से बड़े मॉडल बताती है और कहती है कि प्रदर्शन भाषा के हिसाब से बहुत बदलता है। ब्राउज़र टूल केवल दो छोटे मॉडल देते हैं। मसौदा ख़राब हो तो अपने कंप्यूटर पर बड़ा मॉडल चलाना एक विकल्प है, जिसकी क़ीमत सेटअप और मेमोरी है।

**जाँच स्क्रिप्ट की सीमाएँ।** यह नहीं बता सकती कि शब्द सही हैं या क्यू आवाज़ से मेल खाता है। यह अक्षरों को Python कोड पॉइंट के रूप में गिनती है, इसलिए अलग-अलग हिस्सों में टूटे (decomposed) एक्सेंट वाले टेक्स्ट को पहले नॉर्मलाइज़ (NFC) करें।

## अक्सर पूछे जाने वाले सवाल

### क्या मैं वीडियो अपलोड किए बिना सबटाइटल बना सकता हूँ?

हाँ। दोनों टूल में रिकॉर्डिंग आपके डिवाइस पर ही प्रोसेस होती है। केवल मॉडल और रनटाइम फ़ाइलें डाउनलोड होती हैं।

### क्या सबटाइटल तस्वीर में जला दिए जाते हैं?

नहीं। आपको अलग फ़ाइल मिलती है। सबटाइटल स्टूडियो वीडियो में सबटाइटल बर्न नहीं कर सकता; ज़रूरत हो तो फ़ाइल को वीडियो एडिटर में इम्पोर्ट करें।

### SRT या VTT?

जहाँ भेजना है, वहाँ जो माँगा जाए वही। YouTube दोनों स्वीकार करता है। HTML `track` एलिमेंट वाले वेब पेज WebVTT इस्तेमाल करते हैं।

### क्या यह सबटाइटल का अनुवाद कर सकता है?

ये टूल बोली गई भाषा को लिखते हैं; इन्हें अनुवाद नहीं, ट्रांसक्रिप्शन पर रखा गया है। टेक्स्ट का अनुवाद अलग से करें, समय वही रखें, और भाषा जानने वाले से पढ़वाएँ।

### इसमें कितना समय लगता है?

यह रिकॉर्डिंग की लंबाई, मॉडल और आपके डिवाइस पर निर्भर है। हम कोई आँकड़ा नहीं देते; पहले एक मिनट की क्लिप परखें।
