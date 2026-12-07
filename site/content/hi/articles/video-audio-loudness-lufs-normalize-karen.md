---
id: audio-loudness
title: वीडियो ऑडियो की लाउडनेस (LUFS) और उसे मुफ़्त नॉर्मलाइज़ करना
seo_title: वीडियो ऑडियो की लाउडनेस (LUFS) मुफ़्त नॉर्मलाइज़ करें
description: LUFS का मतलब, कौन-से लक्ष्य सचमुच प्रकाशित हैं, और FFmpeg या Audacity से अपने वीडियो की आवाज़ मुफ़्त में कैसे मापें और नॉर्मलाइज़ करें।
order: 212
category: workflows
tags: LUFS|ऑडियो लाउडनेस|वीडियो
tagkeys: loudness|audio|video
flow: मापें>लक्ष्य चुनें>पीक जाँचें>नॉर्मलाइज़ करें>दोबारा मापें
glance: लागत=मुफ़्त टूल|इकाई=LUFS (इंटीग्रेटेड)|ध्यान रखें=ट्रू पीक और सैंपल रेट
anchors: ऑडियो लाउडनेस नॉर्मलाइज़ करें|LUFS क्या है|ffmpeg loudnorm दो पास|वीडियो की आवाज़ धीमी
sources: ITU-R BS.1770 recommendation|https://www.itu.int/rec/R-REC-BS.1770;;EBU R 128 (2023)|https://tech.ebu.ch/docs/r/r128.pdf;;Apple Podcasts: audio requirements|https://podcasters.apple.com/support/893-audio-requirements;;Spotify: loudness normalization|https://support.spotify.com/us/artists/article/loudness-normalization/;;FFmpeg filters: loudnorm, ebur128|https://ffmpeg.org/ffmpeg-filters.html;;FFmpeg: streamcopy|https://ffmpeg.org/ffmpeg.html;;Audacity manual: Loudness Normalization|https://manual.audacityteam.org/man/loudness_normalization.html;;YouTube Help: recommended upload encoding|https://support.google.com/youtube/answer/1722171
related: free-ai-video-tools, ai-for-youtube-creators, screen-recording, text-to-speech, srt-subtitles, vertical-video
level: शुरुआती
value: स्टैंडर्ड लाइब्रेरी वाला जाँचा हुआ लाउडनेस मीटर और गेन प्लानर, साथ में हमारा मापा हुआ दो-पास FFmpeg रन, उन मामलों सहित जहाँ वह चुपचाप मोड या सैंपल रेट बदल देता है।
format: experiment
opening: number-from-a-source
date: 2027-02-01
publish_at: 2027-02-01T04:00
verified: 2026-12-05
code_test: run
approved: 2026-12-05 owner standing rule 2026-12-04: web articles publish when QA passes; translation reviewed by a separate AI agent (owner decision 2026-12-05 relayed by coordinating session: no native review)
---

Spotify कहता है कि वह ट्रैक [-14 LUFS](https://support.spotify.com/us/artists/article/loudness-normalization/) पर बजाता है; Apple पॉडकास्ट बनाने वालों को [लगभग -16 LKFS](https://podcasters.apple.com/support/893-audio-requirements) रखने की सलाह देता है। अपना वीडियो मुफ़्त में नॉर्मलाइज़ करने के लिए: उसकी इंटीग्रेटेड लाउडनेस मापें, वह लक्ष्य चुनें जो आपकी मंज़िल सचमुच प्रकाशित करती है, FFmpeg का `loudnorm` फ़िल्टर दो बार चलाएँ (या Audacity में Loudness Normalization), तस्वीर को जस का तस रखें, और नतीजे को दोबारा मापें।

## LUFS आसान शब्दों में

LUFS का मतलब है "loudness units relative to full scale"। यह एक संख्या है जो बताती है कि पूरा कार्यक्रम **सुनने में** कितना तेज़ है, न कि उसकी वेवफ़ॉर्म कितनी ऊँची है। सामान्य फ़ाइलों में सारे मान ऋणात्मक होते हैं, और शून्य के जितना पास उतना तेज़: -14, -23 से तेज़ है। LKFS इसी इकाई का दूसरा नाम है।

इसका मापन [ITU-R BS.1770](https://www.itu.int/rec/R-REC-BS.1770) में परिभाषित है; हमारी जाँच के समय लागू चिह्नित संस्करण BS.1770-5 था। संक्षेप में, सिग्नल को हमारे सुनने के तरीक़े जैसा फ़िल्टर किया जाता है, छोटे ब्लॉकों पर औसत निकाला जाता है, और बहुत धीमे ब्लॉकों को अनदेखा किया जाता है ताकि ठहराव संख्या को नीचे न खींचें।

तीन संख्याएँ आसानी से गड्डमड्ड हो जाती हैं:

- **इंटीग्रेटेड लाउडनेस (LUFS):** पूरी फ़ाइल एक मान में। लक्ष्य इसी की बात करते हैं।
- **ट्रू पीक (dBTP):** पुनर्निर्मित वेवफ़ॉर्म का सबसे ऊँचा स्तर, जिसमें सैंपलों के बीच होने वाली चीज़ें भी शामिल हैं।
- **सैंपल पीक (dBFS):** सबसे ऊँचा संग्रहीत सैंपल। यह ट्रू पीक से कम हो सकता है।

## कौन-सा लक्ष्य इस्तेमाल करें?

वही आँकड़ा लें जो फ़ाइल पाने वाली जगह ने प्रकाशित किया है। 2026-12-05 को आधिकारिक पन्नों पर हम इन्हें पुष्ट कर पाए:

| किसने प्रकाशित किया | किस पर लागू | लाउडनेस | पीक |
| --- | --- | --- | --- |
| [EBU R 128](https://tech.ebu.ch/docs/r/r128.pdf) | प्रसारण कार्यक्रम | -23.0 LUFS | निर्माण में -1 dBTP |
| [Apple Podcasts](https://podcasters.apple.com/support/893-audio-requirements) | पॉडकास्ट ऑडियो | लगभग -16 LKFS, ±1 dB | ट्रू पीक -1 dB FS से ऊपर नहीं |
| [Spotify for Artists](https://support.spotify.com/us/artists/article/loudness-normalization/) | संगीत के मास्टर और प्लेबैक | -14 LUFS | ट्रू पीक -1 dB से नीचे; -14 से तेज़ हो तो -2 |

**YouTube, TikTok या Reels का क्या?** हम कोई संख्या नहीं देते। जिस [YouTube अपलोड एन्कोडिंग पन्ने](https://support.google.com/youtube/answer/1722171) को हमने देखा उसमें ऑडियो कोडेक, चैनल, सैंपल रेट और बिटरेट हैं, पर कोई लाउडनेस लक्ष्य नहीं। इन प्लैटफ़ॉर्मों के लिए ब्लॉगों पर दोहराए जाने वाले आँकड़ों को हम सत्यापित नहीं कर सकते। अगर कोई क्लाइंट या प्लैटफ़ॉर्म आपको लिखित लक्ष्य दे, तो वही इस्तेमाल करें। कोई न दे, तो एक मान चुनें, सारे वीडियो में वही रखें, और जिन वीडियो की आवाज़ आपको आरामदेह लगती है उनके बगल में रखकर सुनें। यह आपकी अपनी शैली है, कोई नियम नहीं।

## कुछ भी बदलने से पहले मापें

सबसे तेज़ रास्ते में कुछ इंस्टॉल नहीं करना पड़ता। हमारा [Video Checker](/hi/apps/video-checker/) आपके ब्राउज़र में वीडियो या ऑडियो फ़ाइल पढ़ता है, उसे अपलोड किए बिना, और इंटीग्रेटेड लाउडनेस तथा सैंपल पीक दिखाता है। इसकी सीमाएँ जान लें:

- यह सिर्फ़ मापता है; आपकी फ़ाइल नहीं बदलता;
- लक्ष्य वाला बॉक्स आम संदर्भ के तौर पर -14 से शुरू होता है, नियम के तौर पर नहीं, इसलिए अपना लक्ष्य टाइप करें;
- यह **सैंपल पीक** बताता है, ट्रू पीक नहीं;
- यह केवल 15 मिनट और 500 MB तक का ऑडियो मापता है, ब्राउज़र द्वारा उसे 48 kHz पर रीसैंपल करने के बाद।

FFmpeg इंस्टॉल हो तो यह अगले चरण के लिए ज़रूरी संख्याएँ छापता है और कोई फ़ाइल नहीं लिखता:

```bash
ffmpeg -hide_banner -i in.mp4 -af loudnorm=I=-16:TP=-1.5:LRA=11:print_format=json -vn -f null -
```

यहाँ -16 सिर्फ़ उदाहरण का लक्ष्य है। इसे अपने लक्ष्य से बदलें। लॉग के अंत में आपको `input_i`, `input_tp`, `input_lra`, `input_thresh` और `target_offset` मिलते हैं।

## FFmpeg से दो पास में नॉर्मलाइज़ करें

[loudnorm दस्तावेज़](https://ffmpeg.org/ffmpeg-filters.html) एक-पास और दो-पास, दोनों इस्तेमाल बताता है। तैयार फ़ाइल के लिए दो पास लें: मापे हुए मान वापस फ़िल्टर को दें।

```bash
ffmpeg -i in.mp4 -af "loudnorm=I=-16:TP=-1.5:LRA=11:measured_I=-21.57:measured_TP=-17.88:measured_LRA=8.20:measured_thresh=-31.57:offset=0.17:linear=true:print_format=summary" -c:v copy -c:a aac -b:a 192k -ar 48000 out.mp4
```

**अपनी** मापी हुई संख्याएँ डालें, ये नहीं। `-c:v copy` बिना दोबारा एन्कोड किए [वीडियो स्ट्रीम को कॉपी करता है](https://ffmpeg.org/ffmpeg.html), इसलिए सिर्फ़ आवाज़ प्रोसेस होती है। `TP=-1.5` -1 से थोड़ी ज़्यादा गुंजाइश छोड़ता है; यह मार्जिन हमारी पसंद है। अगर आप इसे zsh में शेल वेरिएबल के साथ टाइप करें, तो उद्धरण-चिह्नों के अंदर `${VAR}` लिखें, क्योंकि वहाँ `$VAR:l` का ख़ास मतलब होता है।

### हमने चलाया तो क्या हुआ

हमने 40 सेकंड का टेस्ट वीडियो बनाया जिसमें कृत्रिम 997 Hz की टोन हर 10 सेकंड पर स्तर बदलती है, और FFmpeg 8.1.2 इस्तेमाल किया। यह कमांड उसे बनाता है, ताकि आप टेस्ट दोहरा सकें:

```bash
ffmpeg -f lavfi -i "testsrc2=size=640x360:rate=30:duration=40" -f lavfi -i "aevalsrc='if(lt(t,10),0.1,if(lt(t,20),0.18,if(lt(t,30),0.07,0.1)))*sin(2*PI*997*t)':s=48000:d=40" -c:v libx264 -pix_fmt yuv420p -c:a aac -b:a 192k -ac 2 in.mp4
```

यह टोन है, बोली नहीं, इसलिए नतीजों को व्यवहार का प्रदर्शन मानें। हमने हर फ़ाइल को ऊपर वाली मापन कमांड (`input_i` और `input_tp`) से मापा और हर लक्ष्य के लिए दूसरा पास एक बार चलाया, सिर्फ़ `I=` बदलकर। FFmpeg का दूसरा संस्करण थोड़ी अलग संख्याएँ दे सकता है।

| रन | बताया गया मोड | दोबारा मापी लाउडनेस | दोबारा मापा ट्रू पीक |
| --- | --- | --- | --- |
| पहले | कोई नहीं | -21.57 LUFS | -17.88 dBTP |
| लक्ष्य -16 | Linear | -15.97 LUFS | -12.31 dBTP |
| लक्ष्य -5 (जानबूझकर चरम) | Dynamic | -5.24 LUFS | -1.50 dBTP |

दो सबक। पहला, "Normalization Type" वाली पंक्ति पढ़ें। दस्तावेज़ कहता है कि linear मोड को चारों मापे हुए मान चाहिए, ऐसा लक्ष्य लाउडनेस रेंज जो स्रोत से कम न हो, और ऐसा गेन जो ट्रू पीक को आपकी सीमा के पार न धकेले; वरना वह **dynamic** मोड पर लौट जाता है, जो समय के साथ स्तर बदलता है। दूसरा, dynamic मोड चरम लक्ष्य पर ठीक-ठीक नहीं पहुँचा: -5 के लक्ष्य पर आउटपुट -5.24 LUFS मापा गया, ट्रू पीक -1.5 की सीमा पर। आउटपुट फ़ाइल को हमेशा मापें।

हमने `-ar 48000` के बिना -16 पर एक पास भी चलाया: आउटपुट ऑडियो **96000 Hz** पर निकला। दस्तावेज़ समझाता है कि dynamic मोड ट्रू पीक पकड़ने के लिए 192 kHz तक अपसैंपल करता है और आपसे आउटपुट रेट साफ़ तौर पर तय करने को कहता है।

## इसकी जगह Audacity से नॉर्मलाइज़ करें

अगर आपको बटन पसंद हैं और आप ऑडियो फ़ाइल पर काम करते हैं, तो [Audacity मैनुअल](https://manual.audacityteam.org/man/loudness_normalization.html) के अनुसार यह **Effect > Volume and Compression > Loudness Normalization** में है। Perceived loudness चुनें और अपना लक्ष्य टाइप करें; डिफ़ॉल्ट -23 LUFS है। इसके "dual mono" विकल्प का ध्यान रखें: यह डिफ़ॉल्ट रूप से चालू रहता है और मोनो ट्रैक के मापे जाने का तरीक़ा बदलता है, इसलिए दूसरा मीटर लगभग 3 LU अलग बता सकता है। इस गाइड के लिए हमने Audacity नहीं चलाया; यह अनुच्छेद मैनुअल के अनुसार है। एक्सपोर्ट किया हुआ ऑडियो अपने एडिटर से वीडियो में वापस डालें।

## Python से गणित जाँचें

इस स्क्रिप्ट को सिर्फ़ स्टैंडर्ड लाइब्रेरी चाहिए, FFmpeg नहीं। यह 48 kHz मापन लागू करती है, फिर पूछती है: अगर मैं बस वॉल्यूम को लक्ष्य तक बढ़ा दूँ, तो क्या पीक तब भी समाएँगे?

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

इसे `loudness.py` नाम से सहेजें और `python3 loudness.py` चलाएँ। हमारे रन ने यह छापा:

```text
quiet tone: -26.0 LUFS, peak -26.0 dBFS, gain +10.0 dB, new peak -16.0 dBFS, ok
same + click: -26.0 LUFS, peak -0.9 dBFS, gain +10.0 dB, new peak 9.1 dBFS, TOO HIGH
```

दोनों सिग्नल बराबर तेज़ हैं, फिर भी एक की आवाज़ बस ऊपर नहीं बढ़ाई जा सकती: एक अकेली क्लिक पहले से फ़ुल स्केल के पास बैठी है। गेन घटाव है (लक्ष्य घटा मापा हुआ मान), और हर पीक उतना ही खिसकता है। जब वह न समाए, तो आपको क्लिक ठीक करनी होगी, पीक को सीमित करना होगा, या कम लक्ष्य मानना होगा।

अपनी फ़ाइल मापने के लिए 48 kHz 16-बिट WAV एक्सपोर्ट करें (`ffmpeg -i in.mp4 -vn -ar 48000 -ac 2 -c:a pcm_s16le a.wav`), फिर `lufs(read_wav("a.wav"))` को कॉल करें। ऊपर की टेस्ट फ़ाइल पर इस स्क्रिप्ट ने -21.44 LUFS दिया और FFmpeg के `ebur128` फ़िल्टर ने AAC वाली मूल फ़ाइल के लिए -21.4 बताया। ख़ामोश फ़ाइल पर `lufs`, `None` लौटाता है। लंबी फ़ाइलों पर शुद्ध Python धीमा है।

## वे समस्याएँ ठीक करें जो नॉर्मलाइज़ करने से नहीं होतीं

- **संगीत आवाज़ को दबा देता है।** एक गेन मान दोनों को साथ खिसकाता है। पहले अपने एडिटर में संगीत धीमा करें।
- **एक वक्ता बहुत धीमा है।** पूरे को नॉर्मलाइज़ करने से पहले उस हिस्से या ट्रैक को ठीक करें।
- **शोर भी बढ़ता है।** धीमी रिकॉर्डिंग को तेज़ करने पर उसकी सरसराहट भी उतनी ही बढ़ती है।
- **क्लिप हुई रिकॉर्डिंग।** फ़ाइल में पहले से मौजूद विकृति वहीं रहती है।

## हमारे दूसरे टूल कहाँ काम आते हैं

[Script to Video Studio](/hi/apps/script-to-video-studio/) अपना बनाया AI वॉइस-ओवर **RMS** से बराबर करता है (लक्ष्य -16 dBFS, पीक -1 dBFS पर या उससे नीचे)। RMS, LUFS नहीं है, इसलिए लाउडनेस की कोई शर्त हो तो एक्सपोर्ट किए वीडियो को मापें। [Vertical Clipper](/hi/apps/vertical-clipper/) में वॉल्यूम कंट्रोल नहीं है; पहले अपने स्रोत का स्तर तय करें, फिर [हॉरिज़ॉन्टल वीडियो को वर्टिकल में बदलने](@guide:vertical-video) वाली गाइड देखें।

बाक़ी वर्कफ़्लो के लिए [मुफ़्त AI वीडियो टूल](@guide:free-ai-video-tools), [YouTube क्रिएटर के लिए AI](@guide:ai-for-youtube-creators), [SRT सबटाइटल बनाना](@guide:srt-subtitles) और हमारी [मुफ़्त AI वर्कफ़्लो चेकलिस्ट](@res:free-workflow) पढ़ें। अगर AI आवाज़ें आपके वीडियो का हिस्सा हैं, तो हम अपनी सामग्री पर लेबल कैसे लगाते हैं, इसके लिए [हमारा AI सामग्री खुलासा](@page:ai) देखें।

## गहराई में

**गेटिंग।** मीटर 75% ओवरलैप वाले 400 ms के ब्लॉक इस्तेमाल करता है। -70 LKFS पर या उससे नीचे के ब्लॉक हटा दिए जाते हैं, फिर वे ब्लॉक जो बचे हुए औसत से 10 LU से ज़्यादा नीचे हों। इसीलिए स्क्रिप्ट की आख़िरी जाँच, जो ख़ामोशी जोड़ती है, नतीजे को मुश्किल से हिलाती है।

**चैनल।** वही मोनो सिग्नल दो चैनलों पर, एक की तुलना में लगभग 3 LU ज़्यादा मापा जाता है। मीटरों की तुलना से पहले तय करें कि आप किसे माप रहे हैं।

**लाउडनेस रेंज।** LRA बताता है कि लाउडनेस कितनी बदलती है। हमारे टेस्ट में मापे हुए LRA 0.00 वाली स्थिर टोन -16 के लक्ष्य पर भी dynamic मोड में ही रही, जबकि सारे मापे हुए मान और `linear=true` दिए गए थे। हमने उसे `ffmpeg -f lavfi -i "sine=frequency=997:sample_rate=48000:duration=40" -ac 2 c.wav` से बनाया था। अगर ऐसा दिखे, तो linear मोड मान न लें: सारांश पढ़ें।

**प्लेबैक नॉर्मलाइज़ेशन आपका नॉर्मलाइज़ेशन नहीं है।** Spotify कहता है कि वह प्लेबैक के दौरान गेन लगाता है और हेडरूम के कारण धीमे ट्रैक को ऊपर उठाने की सीमा रख सकता है। दूसरी सेवाएँ अलग व्यवहार कर सकती हैं, और जिन्हें हमने नहीं जाँचा उनके बारे में हम कोई दावा नहीं करते।

**स्क्रिप्ट की सीमाएँ।** यह एक या दो चैनल, सिर्फ़ 48 kHz गुणांक और सिर्फ़ सैंपल पीक संभालती है, और दिखाए गए assert से आगे आधिकारिक टेस्ट सिग्नलों पर प्रमाणित नहीं है।

## अक्सर पूछे जाने वाले सवाल

### क्या ज़्यादा तेज़ हमेशा बेहतर है?

नहीं। अगर कोई सेवा तेज़ फ़ाइलों को धीमा कर देती है, तो अतिरिक्त लाउडनेस से कुछ नहीं मिलता और भारी लिमिटिंग गुणवत्ता घटा सकती है।

### क्या पीक नॉर्मलाइज़ेशन वही चीज़ है?

नहीं। वह सबसे ऊँचे पीक के हिसाब से स्केल करता है। बराबर पीक वाली दो फ़ाइलें लाउडनेस में बहुत अलग सुनाई दे सकती हैं।

### क्या नॉर्मलाइज़ करने से वीडियो की गुणवत्ता घटती है?

`-c:v copy` के साथ वीडियो दोबारा एन्कोड नहीं होता। हमारी कमांड में ऑडियो AAC में दोबारा एन्कोड होता है, इसलिए अपनी मूल फ़ाइल रखें।

### क्या मैं यह फ़ोन पर कर सकता हूँ?

अगर मोबाइल ब्राउज़र आपकी फ़ाइल डिकोड कर सके तो आप Video Checker से माप सकते हैं। ऊपर वाला FFmpeg तरीक़ा कंप्यूटर के लिए है।

### दो मीटर अलग क्यों बताते हैं?

जाँचें कि हर एक ने कौन-सी फ़ाइल पढ़ी, ट्रू पीक बनाम सैंपल पीक, रीसैंपलिंग, और मोनो को कैसे संभाला।
