---
id: audio-loudness
title: वीडियो ऑडियो loudness (LUFS) और उसे मुफ़्त normalize करना
seo_title: वीडियो ऑडियो LUFS मुफ़्त में normalize करें
description: LUFS का मतलब, कौन से targets सच में प्रकाशित हैं, और FFmpeg या Audacity से अपने वीडियो की आवाज़ मुफ़्त में कैसे मापें और normalize करें।
order: 212
category: workflows
tags: LUFS|ऑडियो|वीडियो
tagkeys: loudness|audio|video
flow: मापें>Target चुनें>Peaks जाँचें>Normalize करें>दोबारा मापें
glance: लागत=मुफ़्त टूल|इकाई=LUFS (integrated)|ध्यान रखें=true peak और sample rate
anchors: audio loudness normalize करें|LUFS क्या है|ffmpeg loudnorm two pass|वीडियो की आवाज़ धीमी
sources: ITU-R BS.1770 recommendation|https://www.itu.int/rec/R-REC-BS.1770;;EBU R 128 (2023)|https://tech.ebu.ch/docs/r/r128.pdf;;Apple Podcasts: audio requirements|https://podcasters.apple.com/support/893-audio-requirements;;Spotify: loudness normalization|https://support.spotify.com/us/artists/article/loudness-normalization/;;FFmpeg filters: loudnorm, ebur128|https://ffmpeg.org/ffmpeg-filters.html;;FFmpeg: streamcopy|https://ffmpeg.org/ffmpeg.html;;Audacity manual: Loudness Normalization|https://manual.audacityteam.org/man/loudness_normalization.html;;YouTube Help: recommended upload encoding|https://support.google.com/youtube/answer/1722171
related: free-ai-video-tools, ai-for-youtube-creators, screen-recording, text-to-speech, srt-subtitles, vertical-video
level: शुरुआती
value: जाँचा हुआ standard library loudness meter और gain planner, साथ में हमारा मापा हुआ two-pass FFmpeg रन, उन मामलों सहित जहाँ वह चुपचाप mode या sample rate बदल देता है।
format: experiment
opening: number-from-a-source
date: 2027-02-01
publish_at: 2027-02-01T04:00
verified: 2026-12-05
code_test: run
approved: 2026-12-05 owner standing rule 2026-12-04: web articles publish when QA passes; translation reviewed by a separate AI agent (owner decision 2026-12-05 relayed by coordinating session: no native review)
---

Spotify कहता है कि वह tracks को [-14 LUFS](https://support.spotify.com/us/artists/article/loudness-normalization/) पर बजाता है; Apple podcasters को [लगभग -16 LKFS](https://podcasters.apple.com/support/893-audio-requirements) रखने की सलाह देता है। अपना वीडियो मुफ़्त में normalize करने के लिए: उसकी integrated loudness मापें, वह target चुनें जो आपकी मंज़िल सच में प्रकाशित करती है, FFmpeg का `loudnorm` filter दो बार चलाएँ (या Audacity में Loudness Normalization), तस्वीर को जस का तस रखें, और नतीजे को दोबारा मापें।

## LUFS आसान शब्दों में

LUFS का मतलब है "loudness units relative to full scale"। यह एक संख्या है जो बताती है कि पूरा programme **सुनने में** कितना तेज़ है, न कि उसका waveform कितना ऊँचा है। सामान्य फ़ाइलों में सभी values ऋणात्मक होती हैं, और शून्य के जितना पास उतना तेज़: -14, -23 से तेज़ है। LKFS इसी इकाई का दूसरा नाम है।

इसका मापन [ITU-R BS.1770](https://www.itu.int/rec/R-REC-BS.1770) में परिभाषित है; हमारी जाँच के समय लागू चिह्नित संस्करण BS.1770-5 था। संक्षेप में, signal को हमारे सुनने के तरीके जैसा filter किया जाता है, छोटे blocks पर औसत निकाला जाता है, और बहुत धीमे blocks को अनदेखा किया जाता है ताकि pauses संख्या को नीचे न खींचें।

तीन संख्याएँ आसानी से गड्डमड्ड हो जाती हैं:

- **Integrated loudness (LUFS):** पूरी फ़ाइल एक value में। Targets इसी की बात करते हैं।
- **True peak (dBTP):** पुनर्निर्मित waveform का सबसे ऊँचा स्तर, जिसमें samples के बीच होने वाली चीज़ें भी शामिल हैं।
- **Sample peak (dBFS):** सबसे ऊँचा संग्रहीत sample। यह true peak से कम हो सकता है।

## कौन सा target इस्तेमाल करें?

वही आँकड़ा लें जो फ़ाइल पाने वाली जगह ने प्रकाशित किया है। 2026-12-05 को आधिकारिक पेजों पर हम इन्हें पुष्ट कर पाए:

| किसने प्रकाशित किया | किस पर लागू | Loudness | Peak |
| --- | --- | --- | --- |
| [EBU R 128](https://tech.ebu.ch/docs/r/r128.pdf) | Broadcast programmes | -23.0 LUFS | production में -1 dBTP |
| [Apple Podcasts](https://podcasters.apple.com/support/893-audio-requirements) | Podcast audio | लगभग -16 LKFS, ±1 dB | true peak -1 dB FS से ऊपर नहीं |
| [Spotify for Artists](https://support.spotify.com/us/artists/article/loudness-normalization/) | Music masters और playback | -14 LUFS | true peak -1 dB से नीचे; -14 से तेज़ हो तो -2 |

**YouTube, TikTok या Reels का क्या?** हम कोई संख्या नहीं देते। जिस [YouTube upload encoding पेज](https://support.google.com/youtube/answer/1722171) को हमने देखा उसमें audio codec, channels, sample rate और bitrate हैं, पर कोई loudness target नहीं। इन platforms के लिए blogs पर दोहराए जाने वाले आँकड़ों को हम सत्यापित नहीं कर सकते। अगर कोई client या platform आपको लिखित target दे, तो वही इस्तेमाल करें। कोई न दे, तो एक value चुनें, सारे वीडियो में वही रखें, और जिन वीडियो को आप आरामदेह मानते हैं उनके साथ सुनकर देखें। यह आपकी अपनी शैली है, कोई नियम नहीं।

## कुछ भी बदलने से पहले मापें

सबसे तेज़ रास्ते में कोई installation नहीं चाहिए। हमारा [Video Checker](/hi/apps/video-checker/) आपके browser में वीडियो या ऑडियो फ़ाइल पढ़ता है, उसे upload किए बिना, और integrated loudness तथा sample peak दिखाता है। इसकी सीमाएँ जान लें:

- यह सिर्फ़ मापता है; आपकी फ़ाइल नहीं बदलता;
- target का box आम संदर्भ के तौर पर -14 से शुरू होता है, नियम के तौर पर नहीं, इसलिए अपना target टाइप करें;
- यह **sample peak** बताता है, true peak नहीं;
- यह केवल 15 मिनट और 500 MB तक का ऑडियो मापता है, browser द्वारा उसे 48 kHz पर resample करने के बाद।

FFmpeg installed हो तो यह अगले कदम के लिए ज़रूरी संख्याएँ print करता है और कोई फ़ाइल नहीं लिखता:

```bash
ffmpeg -hide_banner -i in.mp4 -af loudnorm=I=-16:TP=-1.5:LRA=11:print_format=json -vn -f null -
```

यहाँ -16 सिर्फ़ उदाहरण target है। इसे अपने target से बदलें। Log के अंत में आपको `input_i`, `input_tp`, `input_lra`, `input_thresh` और `target_offset` मिलते हैं।

## FFmpeg से दो passes में normalize करें

[loudnorm documentation](https://ffmpeg.org/ffmpeg-filters.html) single-pass और double-pass दोनों इस्तेमाल बताता है। तैयार फ़ाइल के लिए दो passes लें: मापी हुई values वापस filter को दें।

```bash
ffmpeg -i in.mp4 -af "loudnorm=I=-16:TP=-1.5:LRA=11:measured_I=-21.57:measured_TP=-17.88:measured_LRA=8.20:measured_thresh=-31.57:offset=0.17:linear=true:print_format=summary" -c:v copy -c:a aac -b:a 192k -ar 48000 out.mp4
```

**अपनी** मापी हुई संख्याएँ डालें, ये नहीं। `-c:v copy` बिना दोबारा encode किए [video stream को कॉपी करता है](https://ffmpeg.org/ffmpeg.html), इसलिए सिर्फ़ आवाज़ process होती है। `TP=-1.5` -1 से थोड़ी ज़्यादा गुंजाइश छोड़ता है; यह margin हमारी पसंद है। अगर आप इसे zsh में shell variables के साथ टाइप करें, तो quotes के अंदर `${VAR}` लिखें, क्योंकि वहाँ `$VAR:l` का खास मतलब होता है।

### हमने चलाया तो क्या हुआ

हमने 40 सेकंड का test वीडियो बनाया जिसमें synthetic 997 Hz tone हर 10 सेकंड पर स्तर बदलता है, और FFmpeg 8.1.2 इस्तेमाल किया। यह command उसे बनाता है, ताकि आप test दोहरा सकें:

```bash
ffmpeg -f lavfi -i "testsrc2=size=640x360:rate=30:duration=40" -f lavfi -i "aevalsrc='if(lt(t,10),0.1,if(lt(t,20),0.18,if(lt(t,30),0.07,0.1)))*sin(2*PI*997*t)':s=48000:d=40" -c:v libx264 -pix_fmt yuv420p -c:a aac -b:a 192k -ac 2 in.mp4
```

यह tone है, बोली नहीं, इसलिए नतीजों को व्यवहार का प्रदर्शन मानें। हमने हर फ़ाइल को ऊपर वाले मापन command (`input_i` और `input_tp`) से मापा और हर target के लिए दूसरा pass एक बार चलाया, सिर्फ़ `I=` बदलकर। FFmpeg का दूसरा संस्करण थोड़ी अलग संख्याएँ दे सकता है।

| रन | बताया गया mode | दोबारा मापी loudness | दोबारा मापा true peak |
| --- | --- | --- | --- |
| पहले | कोई नहीं | -21.57 LUFS | -17.88 dBTP |
| Target -16 | Linear | -15.97 LUFS | -12.31 dBTP |
| Target -5 (जानबूझकर चरम) | Dynamic | -5.24 LUFS | -1.50 dBTP |

दो सबक। पहला, "Normalization Type" वाली पंक्ति पढ़ें। Documentation कहता है कि linear mode को चारों मापी हुई values चाहिए, ऐसा target loudness range जो source से कम न हो, और ऐसा gain जो true peak को आपकी सीमा के पार न धकेले; वरना वह **dynamic** mode पर लौट जाता है, जो समय के साथ स्तर बदलता है। दूसरा, dynamic mode चरम target पर ठीक-ठीक नहीं पहुँचा: -5 के target पर output -5.24 LUFS मापा गया, true peak -1.5 की सीमा पर। Output फ़ाइल को हमेशा मापें।

हमने `-ar 48000` के बिना -16 पर एक single pass भी चलाया: output audio **96000 Hz** पर निकला। Documentation समझाता है कि dynamic mode true peaks पकड़ने के लिए 192 kHz तक upsample करता है और आपसे output rate साफ़ तौर पर तय करने को कहता है।

## इसकी जगह Audacity से normalize करें

अगर आपको बटन पसंद हैं और आप ऑडियो फ़ाइल पर काम करते हैं, तो [Audacity manual](https://manual.audacityteam.org/man/loudness_normalization.html) के अनुसार यह **Effect > Volume and Compression > Loudness Normalization** में है। Perceived loudness चुनें और अपना target टाइप करें; default -23 LUFS है। इसका "dual mono" विकल्प ध्यान रखें: यह default से चालू रहता है और mono track के मापे जाने का तरीका बदलता है, इसलिए दूसरा meter लगभग 3 LU अलग बता सकता है। इस गाइड के लिए हमने Audacity नहीं चलाया; यह पैराग्राफ़ manual के अनुसार है। Export किया हुआ ऑडियो अपने editor से वीडियो में वापस डालें।

## Python से गणित जाँचें

इस स्क्रिप्ट को सिर्फ़ standard library चाहिए, FFmpeg नहीं। यह 48 kHz मापन लागू करती है, फिर पूछती है: अगर मैं बस target तक volume बढ़ा दूँ, तो क्या peaks तब भी समाएँगे?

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

इसे `loudness.py` नाम से सहेजें और `python3 loudness.py` चलाएँ। हमारे रन ने print किया:

```text
quiet tone: -26.0 LUFS, peak -26.0 dBFS, gain +10.0 dB, new peak -16.0 dBFS, ok
same + click: -26.0 LUFS, peak -0.9 dBFS, gain +10.0 dB, new peak 9.1 dBFS, TOO HIGH
```

दोनों signals बराबर तेज़ हैं, फिर भी एक को बस ऊपर नहीं बढ़ाया जा सकता: एक अकेला click पहले से full scale के पास बैठा है। Gain घटाव है (target घटा मापी हुई value), और हर peak उतना ही खिसकता है। जब वह न समाए, तो आपको click ठीक करना होगा, peaks को limit करना होगा, या कम target मानना होगा।

अपनी फ़ाइल मापने के लिए 48 kHz 16-bit WAV export करें (`ffmpeg -i in.mp4 -vn -ar 48000 -ac 2 -c:a pcm_s16le a.wav`), फिर `lufs(read_wav("a.wav"))` call करें। ऊपर की test फ़ाइल पर इस स्क्रिप्ट ने -21.44 LUFS दिया और FFmpeg के `ebur128` filter ने AAC original के लिए -21.4 बताया। खामोश फ़ाइल पर `lufs`, `None` लौटाता है। लंबी फ़ाइलों पर शुद्ध Python धीमा है।

## वे समस्याएँ ठीक करें जो normalize करने से नहीं होतीं

- **संगीत आवाज़ को दबा देता है।** एक gain value दोनों को साथ खिसकाती है। पहले अपने editor में संगीत धीमा करें।
- **एक वक्ता बहुत धीमा है।** पूरे को normalize करने से पहले उस हिस्से या track को ठीक करें।
- **शोर भी बढ़ता है।** धीमी recording को तेज़ करने पर उसकी hiss भी उतनी ही बढ़ती है।
- **Clipped recording।** फ़ाइल में पहले से मौजूद distortion वहीं रहता है।

## हमारे दूसरे टूल कहाँ काम आते हैं

[Script to Video Studio](/hi/apps/script-to-video-studio/) अपना बनाया AI voice-over **RMS** से level करता है (target -16 dBFS, peak -1 dBFS पर या उससे नीचे)। RMS, LUFS नहीं है, इसलिए loudness की कोई शर्त हो तो export किए वीडियो को मापें। [Vertical Clipper](/hi/apps/vertical-clipper/) में volume control नहीं है; पहले अपने source का स्तर तय करें, फिर horizontal वीडियो को vertical में बदलने वाली सामग्री देखें।

बाकी workflow के लिए [मुफ़्त AI वीडियो टूल्स](@guide:free-ai-video-tools), [YouTube क्रिएटर के लिए AI](@guide:ai-for-youtube-creators), [SRT सबटाइटल बनाना](@guide:srt-subtitles) और हमारी [मुफ़्त AI workflow चेकलिस्ट](@res:free-workflow) पढ़ें। अगर AI आवाज़ें आपके वीडियो का हिस्सा हैं, तो हम अपनी सामग्री पर label कैसे लगाते हैं, इसके लिए [हमारा AI सामग्री खुलासा](@page:ai) देखें।

## और गहराई में

**Gating।** Meter 75% overlap वाले 400 ms blocks इस्तेमाल करता है। -70 LKFS पर या उससे नीचे के blocks हटा दिए जाते हैं, फिर वे blocks जो बचे हुए औसत से 10 LU से ज़्यादा नीचे हों। इसीलिए स्क्रिप्ट की आखिरी जाँच, जो खामोशी जोड़ती है, नतीजे को मुश्किल से हिलाती है।

**Channels।** वही mono signal दो channels पर, एक की तुलना में लगभग 3 LU ज़्यादा मापा जाता है। टूल्स की तुलना से पहले तय करें कि आप किसे माप रहे हैं।

**Loudness range।** LRA बताता है कि loudness कितनी बदलती है। हमारे test में मापे हुए LRA 0.00 वाला स्थिर tone -16 के target पर भी dynamic mode में ही रहा, जबकि सारी मापी हुई values और `linear=true` दिए गए थे। हमने उसे `ffmpeg -f lavfi -i "sine=frequency=997:sample_rate=48000:duration=40" -ac 2 c.wav` से बनाया था। अगर ऐसा दिखे, तो linear mode मान न लें: summary पढ़ें।

**Playback normalization आपकी normalization नहीं है।** Spotify कहता है कि वह playback के दौरान gain लगाता है और headroom के कारण धीमे track को ऊपर उठाने की सीमा रख सकता है। दूसरी सेवाएँ अलग व्यवहार कर सकती हैं, और जिन्हें हमने नहीं जाँचा उनके बारे में हम कोई दावा नहीं करते।

**स्क्रिप्ट की सीमाएँ।** यह एक या दो channels, सिर्फ़ 48 kHz coefficients और सिर्फ़ sample peak संभालती है, और दिखाए गए assertions से आगे आधिकारिक test signals पर प्रमाणित नहीं है।

## अक्सर पूछे जाने वाले सवाल

### क्या ज़्यादा तेज़ हमेशा बेहतर है?

नहीं। अगर कोई सेवा तेज़ फ़ाइलों को धीमा कर देती है, तो अतिरिक्त loudness से कुछ नहीं मिलता और भारी limiting गुणवत्ता घटा सकती है।

### क्या peak normalization वही चीज़ है?

नहीं। वह सबसे ऊँचे peak के हिसाब से scale करती है। बराबर peaks वाली दो फ़ाइलें loudness में बहुत अलग सुनाई दे सकती हैं।

### क्या normalize करने से वीडियो की गुणवत्ता घटती है?

`-c:v copy` के साथ वीडियो दोबारा encode नहीं होता। हमारे command में ऑडियो AAC में दोबारा encode होता है, इसलिए अपना original रखें।

### क्या मैं यह phone पर कर सकता हूँ?

अगर mobile browser आपकी फ़ाइल decode कर सके तो आप Video Checker से माप सकते हैं। ऊपर वाला FFmpeg तरीका computer के लिए है।

### दो meters अलग क्यों बताते हैं?

जाँचें कि हर एक ने कौन सी फ़ाइल पढ़ी, true peak बनाम sample peak, resampling, और mono को कैसे संभाला।
