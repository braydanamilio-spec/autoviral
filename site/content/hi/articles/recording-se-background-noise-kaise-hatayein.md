---
id: denoise-audio
title: रिकॉर्डिंग से बैकग्राउंड शोर मुफ़्त में कैसे हटाएँ
seo_title: रिकॉर्डिंग से बैकग्राउंड शोर हटाएँ, मुफ़्त
description: Audacity या FFmpeg से हिस, भनभनाहट और कमरे का शोर मुफ़्त में हटाएँ, मापें कि क्या बदला, और जानें कि कौन-सा शोर साफ़-सुथरे ढंग से नहीं हटता।
order: 217
category: workflows
tags: शोर घटाना|ऑडियो|FFmpeg
tagkeys: noise-reduction|audio|ffmpeg
flow: असली फ़ाइल रखें>शोर पहचानें>उसका सैंपल लें>हल्के से घटाएँ>सुनें>एक्सपोर्ट करें
glance: लागत=मुफ़्त|टूल=Audacity या FFmpeg|सावधान=पानी जैसी, खोखली आवाज़
anchors: ऑडियो से बैकग्राउंड शोर हटाएँ|मुफ़्त शोर घटाना (noise reduction)|ffmpeg afftdn|audacity noise profile
sources: FFmpeg filters: afftdn, arnndn, anlmdn, highpass|https://ffmpeg.org/ffmpeg-filters.html;;FFmpeg: streamcopy|https://ffmpeg.org/ffmpeg.html;;Audacity manual: Noise Reduction|https://manual.audacityteam.org/man/noise_reduction.html;;MDN: noiseSuppression constraint|https://developer.mozilla.org/en-US/docs/Web/API/MediaTrackConstraints/noiseSuppression
related: audio-loudness, srt-subtitles, sharpen-photo, ai-meeting-notes, free-ai-video-tools, compress-video
level: शुरुआती
value: लक्षण तालिका, afftdn का मापा हुआ रन जो दिखाता है कि नॉइज़ फ़्लोर की सेटिंग क्यों मायने रखती है, और स्टैंडर्ड लाइब्रेरी से बना नॉइज़-फ़्लोर मीटर।
format: troubleshooting
opening: definition-contrast
date: 2027-02-08
publish_at: 2027-02-08T04:00
verified: 2026-12-05
code_test: run
approved: 2026-12-05 owner standing rule 2026-12-04: web articles publish when QA passes; translation reviewed by a separate AI agent (owner decision 2026-12-05 relayed by coordinating session: no native review)
---

शोर घटाना (noise reduction) उस अनचाही आवाज़ को घटाता है जो आपकी चाही हुई आवाज़ के **पीछे** बैठी है; यह उस आवाज़ को ठीक करने जैसा नहीं है जो विकृत हो, क्लिप हुई हो या माइक्रोफ़ोन से दूर हो। लगातार रहने वाला शोर मुफ़्त में हटाने के लिए: Audacity में सिर्फ़ शोर वाला हिस्सा चुनें, उसका profile लें, फिर पूरे track पर Noise Reduction लगाएँ; या FFmpeg का `afftdn` filter चलाएँ। हल्के से शुरू करें, सुनें, और असली फ़ाइल रखें।

## पहले शोर पहचानें

| आप क्या सुनते हैं | प्रकार | क्या आज़माएँ | व्यावहारिक नतीजा |
| --- | --- | --- | --- |
| लगातार हिस या पंखा | स्थिर, ब्रॉडबैंड | Audacity Noise Reduction या `afftdn` | अक्सर साफ़ तौर पर बेहतर |
| धीमी गड़गड़ाहट, स्टैंड से आती मेज़ की ठक-ठक | कम फ़्रीक्वेंसी | हाई-पास फ़िल्टर | आवाज़ के नीचे की गड़गड़ाहट में मदद |
| बिजली की भनभनाहट (hum) या सीटी | संकरे टोन | पहले नॉच फ़िल्टर | हार्मोनिक्स पर निर्भर |
| ट्रैफ़िक, भीड़, कीबोर्ड, क्लिक | बदलता हुआ | हाथ से एडिट करें, या दोबारा रिकॉर्ड करें | प्रोफ़ाइल वाले तरीक़ों से कमज़ोर नतीजा |
| गूँजता कमरा | रिवर्बरेशन (गूँज) | पास आएँ, कमरे को नरम करें | शोर घटाना इसका औज़ार नहीं |
| चटकती विकृति | क्लिपिंग | इनपुट स्तर घटाएँ और दोबारा रिकॉर्ड करें | यह शोर की समस्या नहीं |

[Audacity मैनुअल](https://manual.audacityteam.org/man/noise_reduction.html) कहता है कि उसका इफ़ेक्ट क्लिक, पॉप या ट्रैफ़िक अथवा दर्शकों जैसे अनियमित शोर के लिए उपयुक्त नहीं है। वह यह भी चेताता है कि जब शोर तेज़ या बदलता हो, या बोली शोर से बहुत ज़्यादा तेज़ न हो, तो नतीजे निराश कर सकते हैं।

## रास्ता 1: Audacity

मैनुअल के अनुसार (हमने इस गाइड के लिए Audacity नहीं चलाया):

1. अपनी रिकॉर्डिंग की एक कॉपी खोलें।
2. **सिर्फ़ शोर** वाला हिस्सा चुनें, जैसे बोलना शुरू करने से पहले का विराम। मैनुअल कम से कम 2048 सैंपल माँगता है; लंबा बेहतर है।
3. **Effect > Noise Removal and Repair > Noise Reduction** खोलें और **Get Noise Profile** दबाएँ।
4. साफ़ किया जाने वाला ऑडियो चुनें और इफ़ेक्ट दोबारा खोलें।
5. समायोजित करें, **Preview** करें, फिर लागू करें।
6. नई फ़ाइल के रूप में एक्सपोर्ट करें।

मैनुअल तीन नियंत्रण गिनाता है: dB में शोर घटाना, संवेदनशीलता (sensitivity) और फ़्रीक्वेंसी स्मूदिंग। वह सबसे कम मान सुझाता है जो स्वीकार्य नतीजा दें। **Residue** विकल्प वह सुनाता है जो हटाया जाएगा। अगर आपको उसमें शब्द सुनाई दें, तो आप आवाज़ में कटौती कर रहे हैं।

## रास्ता 2: FFmpeg

किसी रिकॉर्डिंग या वीडियो फ़ाइल के लिए:

```bash
ffmpeg -i in.mp4 -c:v copy -af "highpass=f=80,afftdn=nr=12:nf=-40" -c:a aac -b:a 192k -ar 48000 out.mp4
```

`-c:v copy` तस्वीर को अछूता छोड़ता है, क्योंकि [स्ट्रीम कॉपी](https://ffmpeg.org/ffmpeg.html) उसे न डीकोड करता है न एन्कोड। ऑडियो फ़ाइल के लिए `ffmpeg -i in.wav -af "afftdn=nr=12:nf=-40" out.wav` इस्तेमाल करें।

[फ़िल्टर दस्तावेज़](https://ffmpeg.org/ffmpeg-filters.html) `afftdn` के लिए ये देता है:

- `nr`: dB में कटौती की मात्रा, डिफ़ॉल्ट 12, 0.01 से 97 तक।
- `nf`: अनुमानित नॉइज़ फ़्लोर (noise floor), डिफ़ॉल्ट -50, -80 से -20 तक।
- `tn`: बदलते noise floor को ट्रैक करना, डिफ़ॉल्ट रूप से बंद।
- `om`: आउटपुट मोड; `om=n` सिर्फ़ हटाया गया शोर निकालता है, सुनकर जाँचने के लिए उपयोगी।

`highpass` फ़िल्टर एक कटऑफ़ से नीचे की सामग्री हटाता है। उसका दस्तावेज़ी डिफ़ॉल्ट 3000 Hz है, जो बोली को बर्बाद कर देगा, इसलिए `f` हमेशा खुद तय करें। यहाँ इस्तेमाल 80 Hz हमारा सतर्क शुरुआती मान है; भारी आवाज़ें सुनकर देखें।

FFmpeg में non-local means से broadband शोर के लिए `anlmdn` और neural-network आधारित speech denoiser `arnndn` भी है। `arnndn` को एक मॉडल फ़ाइल चाहिए जो आपको देनी होती है; केवल भरोसेमंद स्रोत वाली ही इस्तेमाल करें। हमने दोनों में से कोई नहीं परखा।

## जब हमने इसे चलाया तो क्या हुआ

हमने FFmpeg 8.1.2 से एक कृत्रिम फ़ाइल बनाई: दो सेकंड सिर्फ़ व्हाइट नॉइज़, फिर उसी शोर के साथ 300 Hz का टोन। टोन आवाज़ का प्रतिनिधि है; वह बोली नहीं है। इसे किसी ख़ाली फ़ोल्डर में `n.sh` के रूप में सहेजें और `bash n.sh` चलाएँ।

```bash
ffmpeg -y -v error -f lavfi -i sine=frequency=300:sample_rate=48000:duration=8 -f lavfi -i anoisesrc=color=white:amplitude=0.02:seed=7:sample_rate=48000:duration=8 -filter_complex "[0]volume=0:enable='lt(t,2)'[s];[s][1]amix=inputs=2:normalize=0" -c:a pcm_s16le noisy.wav
rms() { ffmpeg -hide_banner -i "$1" -af "atrim=$2:$3,astats=measure_perchannel=none:measure_overall=RMS_level" -f null - 2>&1 | grep -o 'RMS level dB: .*' | awk '{print $4}'; }
for f in highpass=f=80 afftdn=nr=12 afftdn=nr=12:nf=-40 afftdn=nr=24:nf=-40; do
  ffmpeg -y -v error -i noisy.wav -af "$f" -c:a pcm_s16le out.wav
  echo "$f noise=$(rms out.wav 0.5 1.5) tone=$(rms out.wav 4 6)"
done
echo "before noise=$(rms noisy.wav 0.5 1.5) tone=$(rms noisy.wav 4 6)"
```

हमारे रन ने यह छापा:

```text
highpass=f=80 noise=-38.767793 tone=-21.026134
afftdn=nr=12 noise=-39.819677 tone=-21.019050
afftdn=nr=12:nf=-40 noise=-47.397804 tone=-21.064975
afftdn=nr=24:nf=-40 noise=-50.580902 tone=-21.069955
before noise=-38.740530 tone=-21.002609
```

ये मान dBFS में RMS स्तर हैं; जितना ज़्यादा ऋणात्मक, उतना धीमा।

| सेटिंग | सिर्फ़ शोर वाला हिस्सा कितना धीमा हुआ | टोन वाला हिस्सा कितना बदला |
| --- | --- | --- |
| 80 Hz पर हाई-पास | लगभग कुछ नहीं | लगभग कुछ नहीं |
| `afftdn`, डिफ़ॉल्ट floor | लगभग 1 dB | लगभग कुछ नहीं |
| `nf=-40`, `nr=12` | लगभग 9 dB | 0.1 dB से कम |
| `nf=-40`, `nr=24` | लगभग 12 dB | 0.1 dB से कम |

सबक: -50 के डिफ़ॉल्ट floor पर फ़िल्टर ने बहुत कम किया, क्योंकि हमारा शोर -39 के आसपास था। उसे यह बताना कि floor कहाँ है, किसी और चीज़ से ज़्यादा मायने रखा। साथ ही `nr` दोगुना करने से लाभ दोगुना नहीं हुआ। शुद्ध टोन को आवाज़ से कहीं आसानी से बचाया जा सकता है, इसलिए इससे यह कुछ पता नहीं चलता कि बोली कितनी स्वाभाविक लगेगी।

## अपना नॉइज़ फ़्लोर मापें

स्टैंडर्ड लाइब्रेरी वाली यह स्क्रिप्ट 16-bit WAV फ़ाइल का सबसे धीमा और सबसे तेज़ आधा सेकंड ढूँढता है और शुरुआती `nf` सुझाता है।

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

`python3 floor.py` चलाएँ। यह अपना टेस्ट सिग्नल खुद बनाता है और इसने छापा:

```text
floor -40.1 dBFS, loudest -17.0 dBFS, gap 23.2 dB, try nf=-40
```

अपनी रिकॉर्डिंग के लिए उसे `ffmpeg -i in.mp4 -vn -ac 1 -c:a pcm_s16le a.wav` से बदलें, फिर चलाएँ:

```bash
python3 -c "from floor import *; f, l = report(*read_mono('a.wav')); print(f, l, suggest_nf(f))"
```

यह मानकर चलता है कि आपकी फ़ाइल में कम से कम आधा सेकंड बिना बोली का है। अगर नहीं, तो "floor" असल में धीमी बोली होती है और सुझाव बहुत ऊँचा। डिजिटल साइलेंस वाली फ़ाइल अवास्तविक रूप से कम floor बताएगी। अंक को पहला अंदाज़ा मानें।

## आलोचक की तरह सुनें

हेडफ़ोन लगाएँ और पहले तथा बाद के वही दस सेकंड तुलना करें। ज़्यादा कर देने के संकेत:

- आवाज़ पानी जैसी या धातु जैसी लगती है;
- शब्दों के अंत या नरम व्यंजन ग़ायब हो जाते हैं;
- शब्दों के बीच बैकग्राउंड ऊपर-नीचे धड़कता है;
- सन्नाटा इतना मरा हुआ है कि कट साफ़ पकड़ में आते हैं।

अगर ये सुनाई दें तो कटौती घटाएँ। थोड़ी स्थिर हिस आम तौर पर बिगड़ी आवाज़ से सुनने में आसान होती है। यह हमारी संपादकीय पसंद है।

## अगली बार इसे होने न दें

माइक्रोफ़ोन को मुँह के पास लाएँ, जहाँ सुरक्षित हो पंखे बंद करें, खिड़कियाँ बंद करें, नरम सामान रखें, और शुरुआत में कमरे की कुछ सेकंड की आवाज़ रिकॉर्ड करें। हमारे [Screen Recorder](/hi/apps/screen-recorder/) में माइक्रोफ़ोन से रिकॉर्ड करते समय वह ब्राउज़र से इको कैंसलेशन (echo cancellation) और नॉइज़ सप्रेशन (noise suppression) माँगता है। ये अनुरोध हैं: [MDN](https://developer.mozilla.org/en-US/docs/Web/API/MediaTrackConstraints/noiseSuppression) कहता है कि सादा `true` केवल एक प्राथमिकता है, और समर्थन सीमित है। यह आपके पास पहले से मौजूद फ़ाइलें साफ़ नहीं करता, और हमारा कोई ब्राउज़र टूल ऐसा नहीं करता।

## काम के क्रम में शोर घटाना कहाँ आता है

पहले शोर साफ़ करें, फिर स्तर तय करें, क्योंकि रिकॉर्डिंग की आवाज़ बढ़ाने से उसका शोर भी बढ़ता है। [लाउडनेस नॉर्मलाइज़ करना](@guide:audio-loudness) देखें। फिर [सबटाइटल बनाएँ](@guide:srt-subtitles), और केवल आख़िर में [वीडियो कंप्रेस करें](@guide:compress-video)। कॉल के लिए [AI मीटिंग नोट्स](@guide:ai-meeting-notes) देखें; बड़े टूलकिट के लिए [मुफ़्त AI वीडियो टूल्स](@guide:free-ai-video-tools) और [मुफ़्त workflow चेकलिस्ट](@res:free-workflow)। [Video Checker](/hi/apps/video-checker/) नतीजे की लाउडनेस माप सकता है, हालाँकि वह शोर नहीं मापता।

## गहराई में

**शोर का सैंपल क्यों मदद करता है।** प्रोफ़ाइल वाले तरीक़े अंदाज़ा लगाते हैं कि अलग-अलग फ़्रीक्वेंसी पर शोर कैसा दिखता है, फिर उससे मिलते-जुलते हिस्सों को धीमा करते हैं। जब आवाज़ और शोर एक ही फ़्रीक्वेंसी साझा करते हैं, तो एक को घटाने से दूसरा प्रभावित होता है।

**FFmpeg के भीतर सैंपलिंग।** `afftdn` में इनपुट से प्रोफ़ाइल सीखना शुरू और बंद करने के लिए `sample_noise` कमांड है; दस्तावेज़ इसे `asendcmd` के साथ दिखाता है। हमने इसे यहाँ इस्तेमाल नहीं किया।

**स्टीरियो।** अगर हर चैनल में अलग शोर है, तो दोनों जाँचें। स्क्रिप्ट सिर्फ़ पहला पढ़ता है।

## अक्सर पूछे जाने वाले सवाल

### क्या शोर पूरी तरह हटाया जा सकता है?

आम तौर पर रखी जाने वाली आवाज़ को नुकसान पहुँचाए बिना नहीं। लक्ष्य रखें कि वह खटके नहीं।

### क्या ट्रांसक्राइब करने से पहले शोर हटाऊँ??

दोनों आज़माएँ और टेक्स्ट की तुलना करें। हमने नहीं मापा कि इससे मदद होती है या नहीं।

### क्या आवाज़ के पीछे का संगीत हटा सकता हूँ?

वह सोर्स सेपरेशन (source separation) है, यहाँ के तरीकों से अलग काम।

### क्या इससे वीडियो की क्वालिटी घटती है?

`-c:v copy` के साथ नहीं। ऑडियो दोबारा एन्कोड होता है, इसलिए असली फ़ाइल रखें।

### क्या रिकॉर्डिंग किसी ऑनलाइन क्लीनर पर अपलोड करना सुरक्षित है?

जाँचें कि उन्हें कौन प्रोसेस करता है और क्या रखता है, और रिकॉर्ड हुए लोगों की सहमति लें। ऊपर के दोनों रास्ते आपके कंप्यूटर पर चलते हैं।
