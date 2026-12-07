---
id: screen-recording
title: मुफ़्त में आवाज़ के साथ स्क्रीन रिकॉर्ड कैसे करें
seo_title: मुफ़्त में आवाज़ के साथ स्क्रीन रिकॉर्ड कैसे करें
description: आवाज़ के साथ मुफ़्त स्क्रीन रिकॉर्ड करें, फिर आम दिक्कतें ठीक करें: आवाज़ नहीं, सिस्टम ऑडियो नहीं, अनुमति रुकी हुई, फ़्रेम गिरना, अजीब फ़ॉर्मैट।
order: 227
category: workflows
tags: स्क्रीन रिकॉर्डिंग|वीडियो|ऑडियो
tagkeys: video|audio
flow: स्रोत चुनें>माइक्रोफ़ोन की अनुमति दें>छोटा टेस्ट>रिकॉर्ड करें>आवाज़ जाँचें>डाउनलोड करें
glance: खर्च=मुफ़्त, सिस्टम या ब्राउज़र में मौजूद|ज़रूरत=स्क्रीन कैप्चर कर सकने वाला ब्राउज़र|ज़रूरी=असली टेक से पहले छोटा टेस्ट
anchors: आवाज़ के साथ स्क्रीन रिकॉर्ड मुफ़्त|स्क्रीन रिकॉर्डिंग में आवाज़ नहीं|माइक्रोफ़ोन वाला मुफ़्त स्क्रीन रिकॉर्डर|स्क्रीन और ऑडियो रिकॉर्ड करें
sources: MDN: getDisplayMedia|https://developer.mozilla.org/en-US/docs/Web/API/MediaDevices/getDisplayMedia;;MDN: MediaRecorder.isTypeSupported|https://developer.mozilla.org/en-US/docs/Web/API/MediaRecorder/isTypeSupported_static;;Apple Support: Mac पर स्क्रीन रिकॉर्ड करें|https://support.apple.com/en-us/102618;;Apple Support: screen और system audio अनुमति|https://support.apple.com/guide/mac-help/control-access-screen-system-audio-recording-mchld6aa7d23/mac;;Apple Support: iPhone पर स्क्रीन रिकॉर्ड करें|https://support.apple.com/en-us/102653;;Microsoft Support: Snipping Tool|https://support.microsoft.com/en-us/windows/use-snipping-tool-to-capture-screenshots-00246869-1843-655f-f220-97299b865f6b;;Chrome Help: camera और microphone अनुमतियाँ|https://support.google.com/chrome/answer/2693767;;Matroska: codec IDs|https://www.matroska.org/technical/codec_specs.html;;MP4 Registration Authority: handlers|https://mp4ra.org/registered-types/handlers;;FFmpeg: ffprobe दस्तावेज़|https://ffmpeg.org/ffprobe.html
related: compress-video, audio-loudness, denoise-audio, ai-for-youtube-creators
level: शुरुआती
value: बिना आवाज़ या विफल स्क्रीन रिकॉर्डिंग के लिए लक्षण-दर-लक्षण सुधार सूची, और जाँची हुई Python स्क्रिप्ट जो फ़ाइल में ऑडियो ट्रैक ढूँढती है।
format: troubleshooting
opening: situation
date: 2027-02-19
publish_at: 2027-02-19T04:00
verified: 2026-12-05
code_test: run
approved: 2026-12-05 owner standing rule 2026-12-04: web articles publish when QA passes; translation reviewed by a separate AI agent (owner decision 2026-12-05 relayed by coordinating session: no native review)
---

आपको कोई पाठ समझाना है या बग दिखाना है, और आप रिकॉर्ड दबाते हैं। फिर वीडियो बिना आवाज़ के चलता है। ब्राउज़र में आवाज़ के साथ मुफ़्त screen record करने के लिए [स्क्रीन रिकॉर्डर](/hi/apps/screen-recorder/) खोलें, **माइक्रोफ़ोन रिकॉर्ड करें** पर टिक रहने दें, **रिकॉर्डिंग शुरू करें** दबाएँ, screen, window या tab चुनें, और microphone की अनुमति दें। दस सेकंड रिकॉर्ड करें, **बंद करें** दबाएँ और असली take से पहले उसे चलाकर सुनें।

## recorder चुनें

| आप कहाँ हैं | मुफ़्त विकल्प | आवाज़ |
| --- | --- | --- |
| Desktop browser | [स्क्रीन रिकॉर्डर](/hi/apps/screen-recorder/) | microphone box, पहले से टिक |
| Mac | [Screenshot toolbar](https://support.apple.com/en-us/102618), Shift-Command-5 | Options में microphone चुनें |
| Windows | [Snipping Tool](https://support.microsoft.com/en-us/windows/use-snipping-tool-to-capture-screenshots-00246869-1843-655f-f220-97299b865f6b), Windows key + Shift + R | जो help पेज हमने पढ़ा, उसमें audio settings का वर्णन नहीं, इसलिए test करें |
| iPhone | [Control Center में Screen Recording](https://support.apple.com/en-us/102653) | Record को दबाकर रखें, Microphone चालू करें |

menus system संस्करणों के बीच अलग होते हैं। अगर आपका अलग दिखे तो लिंक किया पेज देखें। web टूल iPhone या iPad पर screen capture नहीं कर सकता, क्योंकि वे browsers web पेजों को screen capture की सुविधा नहीं देते।

## browser टूल से रिकॉर्ड करें

1. **क्या रिकॉर्ड करें** को screen, window या tab पर सेट करें।
2. अपनी आवाज़ के लिए **माइक्रोफ़ोन रिकॉर्ड करें** पर टिक रहने दें।
3. **स्क्रीन या टैब का ऑडियो रिकॉर्ड करें** पर भी टिक है। सिर्फ़ अपनी आवाज़ चाहिए तो उसका टिक हटाएँ।
4. अगर कोने में अपना चेहरा चाहिए तो **वेबकैम ओवरले** पर टिक करें, फिर कोना, आकार और आकृति चुनें।
5. तीन सेकंड का countdown रहने दें या दूसरा चुनें।
6. **रिकॉर्डिंग शुरू करें** दबाएँ, चुनें कि क्या share करना है और अनुमति के prompts स्वीकार करें।
7. **बंद करें** दबाएँ, नतीजा चलाएँ और **डाउनलोड** दबाएँ।

browser के अपने control से sharing रोकने पर भी recording ख़त्म हो जाती है। पेज बंद करने से पहले डाउनलोड करें, क्योंकि recording memory में रखी होती है। **उदाहरण आज़माएँ** एक खींची हुई animation और tone वाली छोटी recording बनाता है, बिना किसी अनुमति prompt के। इससे पता चलता है कि आपका browser रिकॉर्ड कर भी सकता है या नहीं।

## सुधार: आवाज़ नहीं आई

- जाँचें कि **रिकॉर्डिंग शुरू करें** दबाने से पहले **माइक्रोफ़ोन रिकॉर्ड करें** पर टिक था। रिकॉर्डिंग के दौरान box locked रहता है।
- browser की site अनुमति जाँचें। Chrome में [दस्तावेज़ में बताया रास्ता](https://support.google.com/chrome/answer/2693767) है Settings, Privacy and security, Site settings, फिर Microphone।
- जाँचें कि system वही microphone इस्तेमाल कर रहा है जिसमें आप बोल रहे हैं। हो सकता है कोई लगाया गया headset या webcam का microphone चुना हुआ हो।
- call apps बंद करें जो device पकड़े हो सकते हैं, फिर दोबारा कोशिश करें।
- अगर पेज कहे कि access blocked था, तो अनुमति दें और **रिकॉर्डिंग शुरू करें** फिर दबाएँ। अगर कहे कि कोई microphone नहीं मिला, तो एक जोड़ें।

टूल microphone को echo cancellation और noise suppression चालू रखकर माँगता है। ये browser से अनुरोध हैं, वही तय करता है कि क्या लागू कर सकता है।

## सुधार: computer की आवाज़ नहीं

आपकी आवाज़ और computer से आने वाली ध्वनि दो अलग स्रोत हैं। browser तय करता है कि दूसरा दे सकता है या नहीं। [MDN](https://developer.mozilla.org/en-US/docs/Web/API/MediaDevices/getDisplayMedia) बताता है कि audio track तभी शामिल होता है जब आपके share किए चुनाव के लिए audio समर्थित और उपलब्ध हो।

इसलिए sharing window में audio share करने का switch देखें। अगर ध्वनि किसी web पेज से आती है, तो पूरी screen की जगह browser tab share करके देखें। अगर shared audio नहीं आता, तो टूल चेतावनी दिखाता है कि recording में वह शामिल नहीं होगा। बीस मिनट बोलने से पहले वह चेतावनी पढ़ें।

अगर browser दो स्रोत mix नहीं कर सकता, तो टूल सिर्फ़ microphone रिकॉर्ड करता है और ऐसा बताता है। जब कर सकता है, तो दोनों को एक track में mix करता है। बाद में आप उनका संतुलन नहीं बदल सकते, इसलिए दूसरी ध्वनि का volume इतना कम रखें कि आपकी आवाज़ साफ़ रहे।

## सुधार: शुरू ही नहीं होता

| लक्षण | संभावित कारण | क्या करें |
| --- | --- | --- |
| "स्क्रीन साझा करना रद्द या अवरुद्ध हुआ" संदेश | आपने share window बंद की, या system रोक रहा है | **रिकॉर्डिंग शुरू करें** फिर दबाएँ; system अनुमति जाँचें |
| Mac पर चुनने को कुछ नहीं | browser के पास screen अनुमति नहीं | Apple menu, System Settings, Privacy & Security, [Screen & System Audio Recording](https://support.apple.com/guide/mac-help/control-access-screen-system-audio-recording-mchld6aa7d23/mac) |
| **रिकॉर्डिंग शुरू करें** बटन धूसर | browser में ज़रूरी feature नहीं | controls के ऊपर का नोटिस पढ़ें; कोई दूसरा मौजूदा browser आज़माएँ |
| वेबकैम ओवरले अस्वीकार | Canvas recording या camera उपलब्ध नहीं | overlay का टिक हटाकर सिर्फ़ screen रिकॉर्ड करें |
| "कोई कैमरा या माइक नहीं मिला" | device मौजूद नहीं | उसे जोड़ें या वह option हटाएँ |

screen sharing किसी click से ही शुरू होनी चाहिए और हर बार आपको अनुमति देनी होती है। browser interface इसी तरह बनाया गया है, यह कोई खराबी नहीं।

## सुधार: video अटकता या अजीब है

वेबकैम ओवरले के साथ टूल दोनों तस्वीरें सेकंड में लगभग 30 बार एक canvas पर खींचता है। छिपा या minimise किया tab frames गिरा सकता है, इसलिए अपनी असली windows के साथ छोटा test करें। overlay के बिना canvas वाला चरण नहीं होता। overlay के साथ संयुक्त तस्वीर की सबसे लंबी भुजा भी 1920 pixels तक सीमित रहती है।

फ़ाइल WebM या MP4 हो सकती है। टूल formats को एक तय क्रम में आज़माता है, पहले WebM, और वह पहला रखता है जिसे browser समर्थित बताता है। [समर्थन का जवाब गारंटी नहीं है](https://developer.mozilla.org/en-US/docs/Web/API/MediaRecorder/isTypeSupported_static) कि recording सफल होगी। कुछ players ताज़ा रिकॉर्ड की फ़ाइल में seek नहीं कर पाते। अगर कोई editor उसे अस्वीकार करे, तो convert करना या [video compress करना](@guide:compress-video) मदद कर सकता है; मूल फ़ाइल रखें।

## जाँचें कि फ़ाइल में audio track है या नहीं

खामोशी के दो अलग मतलब हो सकते हैं। फ़ाइल में audio track हो ही नहीं, या track हो पर उसमें कुछ रिकॉर्ड न हुआ हो। यह standard-library स्क्रिप्ट WebM और MP4 फ़ाइलों में track के निशान ढूँढती है। यह [Matroska codec IDs](https://www.matroska.org/technical/codec_specs.html) और [MP4 handler codes](https://mp4ra.org/registered-types/handlers) `vide` और `soun` इस्तेमाल करती है।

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

इसे `tracks.py` नाम से सहेजें और `python3 tracks.py` चलाएँ। जब हमने यह block चलाया, तो इसने छापा:

```text
webm/mkv: audio + video
webm/mkv: video
mp4/mov: audio + video
unknown: no tracks recognised
```

अपनी फ़ाइल के लिए sample वाली comment से नीचे का सब कुछ `print(report(open("recording.webm", "rb").read()))` से बदल दें। यह पूरी फ़ाइल memory में पढ़ती है। यह निशानों की तेज़ खोज है, पूरा parser नहीं, इसलिए दूसरे codecs चूक सकती है या संयोग से bytes match कर सकती है। पक्के जवाब के लिए [`-show_streams` के साथ ffprobe](https://ffmpeg.org/ffprobe.html) हर stream गिनाता है।

audio track न होने का मतलब है कि स्रोत कभी capture ही नहीं हुआ: अनुमति और tick boxes पर लौटें। खामोश ट्रैक ग़लत या mute microphone की ओर इशारा करता है।

## असली take से पहले

notifications और निजी चीज़ें बंद करें। पूरी screen की recording जो भी दिखे उसे पकड़ती है, इसलिए एक window या tab को प्राथमिकता दें। passwords या keys न दिखाएँ। अगर लोगों की आवाज़ या चेहरा रिकॉर्ड होगा, तो उन्हें बताएँ। हमारी [privacy policy](@page:privacy) इस साइट को कवर करती है, और बाद में फ़ाइल किसी AI सेवा को भेजें तो [सुरक्षित AI इस्तेमाल चेकलिस्ट](@res:safety) मदद करती है।

बाद में आप [loudness बराबर करना](@guide:audio-loudness), [बैकग्राउंड शोर घटाना](@guide:denoise-audio), या [recording को टेक्स्ट में बदलना](@guide:transcribe-audio) चाह सकते हैं। प्रकाशन के लिए देखें [YouTube क्रिएटर के लिए AI](@guide:ai-for-youtube-creators) और [मुफ़्त workflow चेकलिस्ट](@res:free-workflow)।

## गहराई में

**timer क्यों चलता रहता है।** टूल अपना timer और overlay drawing एक background worker से चलाता है, क्योंकि छिपे tabs में पेज के timers धीमे कर दिए जाते हैं। इससे मदद मिलती है पर पूरे frame rate का वादा नहीं।

**Memory।** recorder हर सेकंड डेटा इकट्ठा करता है और अंत में एक फ़ाइल बनाता है। लंबे takes को ज़्यादा memory चाहिए। किसी भी अहम चीज़ को हिस्सों में रिकॉर्ड करें।

**क्या याद रखा जाता है।** टूल आपके tick boxes और menu विकल्प आपके device पर सहेजता है। वह recording वहाँ नहीं सहेजता।

## अक्सर पूछे जाने वाले सवाल

### क्या मेरी screen recording upload होती है?

नहीं। जब तक आप डाउनलोड न करें, वह पेज की memory में रहती है।

### क्या सिर्फ़ आवाज़ रिकॉर्ड कर सकता हूँ?

हाँ। **क्या रिकॉर्ड करें** को **सिर्फ़ माइक्रोफ़ोन** पर सेट करें।

### क्या pause कर सकता हूँ?

हाँ, अगर browser का recorder इसे support करता है। **रोकें** और फिर **फिर शुरू करें** इस्तेमाल करें।

### क्या इस पेज से phone की screen रिकॉर्ड कर सकता हूँ?

iPhone या iPad पर नहीं, और कई दूसरे mobile browsers भी screen capture नहीं देते। phone का अपना recorder इस्तेमाल करें।
