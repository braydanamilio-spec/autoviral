---
id: transcribe-audio
title: रिकॉर्डिंग को मुफ़्त में टेक्स्ट में कैसे बदलें
seo_title: रिकॉर्डिंग को मुफ़्त में टेक्स्ट में कैसे बदलें
description: ब्राउज़र में Whisper से रिकॉर्डिंग को मुफ़्त टेक्स्ट में बदलें, फिर कच्चे मसौदे को परखें: ग़लतियाँ, नाम, संख्याएँ, दोहराव और ग़ायब पैराग्राफ़।
order: 226
category: workflows
tags: आवाज़ से टेक्स्ट|ट्रांसक्रिप्शन|ऑडियो
tagkeys: speech-to-text|audio
flow: रिकॉर्ड करें>ट्रांसक्राइब करें>ऑडियो के साथ पढ़ें>संख्या और नाम सुधारें>पैराग्राफ़ बनाएँ>सहेजें
glance: खर्च=ब्राउज़र में मुफ़्त टूल|अपलोड=रिकॉर्डिंग आपके डिवाइस पर ही रहती है|ज़रूरी=मसौदे को ऑडियो से मिलाना
anchors: ऑडियो को टेक्स्ट में मुफ़्त बदलें|रिकॉर्डिंग से टेक्स्ट|ब्राउज़र में मुफ़्त ट्रांसक्रिप्शन|वॉइस मेमो से टेक्स्ट
sources: OpenAI Whisper model card|https://github.com/openai/whisper/blob/main/model-card.md;;OpenAI Whisper repository|https://github.com/openai/whisper;;MDN: decodeAudioData|https://developer.mozilla.org/en-US/docs/Web/API/BaseAudioContext/decodeAudioData;;Google Docs Help: बोलकर टाइप करना|https://support.google.com/docs/answer/4492226;;Microsoft Support: transcribe your recordings|https://support.microsoft.com/en-us/office/transcribe-your-recordings-7fc2efec-245e-45f0-b053-2a97531ecf57
related: srt-subtitles, ai-meeting-notes, denoise-audio, audio-loudness
level: शुरुआती
value: कच्चे ट्रांसक्रिप्ट की हिस्सा-दर-हिस्सा चीर-फाड़ और जाँची हुई Python स्क्रिप्ट, जो जाँचने के लिए संख्याएँ और दोहराए वाक्य गिनाती है।
format: teardown
opening: direct-answer
date: 2027-02-18
publish_at: 2027-02-18T04:00
verified: 2026-12-05
code_test: run
approved: 2026-12-05 owner standing rule 2026-12-04: web articles publish when QA passes; translation reviewed by a separate AI agent (owner decision 2026-12-05 relayed by coordinating session: no native review)
---

रिकॉर्डिंग को मुफ़्त में टेक्स्ट में बदलने के लिए [आवाज़ से टेक्स्ट](/hi/apps/speech-to-text/) खोलें, अपनी audio या video फ़ाइल जोड़ें, बोली गई भाषा चुनें, **ट्रांसक्राइब करें** दबाएँ, फिर टेक्स्ट कॉपी करें या `.txt` के रूप में डाउनलोड करें। यह टूल आपके browser में OpenAI का Whisper model चलाता है। model फ़ाइलें डाउनलोड होती हैं, पर आपका audio upload नहीं होता। आपको जो मिलता है वह मसौदा है, और असली काम उसे जाँचना है।

अगर आपका लक्ष्य subtitle फ़ाइल है, तो पढ़ें [SRT सबटाइटल कैसे बनाएँ](@guide:srt-subtitles)। अगर आपको किसी call से फ़ैसले और action items चाहिए, तो देखें [AI मीटिंग नोट्स](@guide:ai-meeting-notes)। यह पेज सिर्फ़ एक चीज़ पर है: पढ़ने लायक, भरोसेमंद टेक्स्ट।

## पहला दौर चलाएँ

1. [आवाज़ से टेक्स्ट](/hi/apps/speech-to-text/) खोलें।
2. एक model चुनें। Tiny लगभग 44 MB और base लगभग 80 MB बताया गया है। दोनों में base ज़्यादा सटीक है और tiny तेज़।
3. **बोली जाने वाली भाषा** जाँचें। menu पहले से पेज की भाषा पर, या आपकी पिछली पसंद पर हो सकता है। उसे असल में बोली गई भाषा पर बदलें, या automatic detection चुनें।
4. audio या video फ़ाइल जोड़ें। अगर फ़ाइल पढ़ी न जा सके, तो पेज MP3, WAV, M4A या MP4 सुझाता है। आप **माइक्रोफ़ोन से रिकॉर्ड करें** भी दबा सकते हैं।
5. **ट्रांसक्राइब करें** दबाएँ। पहली बार model और एक runtime फ़ाइल डाउनलोड होती है, इसलिए ऐसा connection इस्तेमाल करें जिस पर data खर्च करने में दिक्कत न हो।
6. टेक्स्ट दिखे तो जाने से पहले कॉपी या डाउनलोड कर लें। नया run शुरू करने पर box खाली हो जाता है।

microphone बटन सिर्फ़ इसलिए रिकॉर्ड करता है कि टूल उसे transcribe कर सके। पेज उस audio को सहेजने का कोई बटन नहीं देता, इसलिए उसे रखना हो तो पहले कोई recorder इस्तेमाल करें। हमारे [screen recorder](/hi/apps/screen-recorder/) में सिर्फ़-microphone mode है जिसमें डाउनलोड बटन है।

transcription शुरू होने से पहले browser को [पूरी फ़ाइल](https://developer.mozilla.org/en-US/docs/Web/API/BaseAudioContext/decodeAudioData) पढ़कर decode करनी होती है। इसलिए बहुत लंबी रिकॉर्डिंग को काफ़ी memory चाहिए। अगर पेज जूझे तो उसे हिस्सों में काटें, और पूरे एक घंटे पर लगने से पहले एक मिनट आज़माएँ।

## कच्चे transcript की चीर-फाड़

यहाँ उस तरह के मसौदे का एक गढ़ा हुआ उदाहरण (अंग्रेज़ी में) है जो आपको मिल सकता है। इसे इस गाइड के लिए लिखा गया है, यह किसी test का आउटपुट नहीं है:

```text
so the meeting moves to 14:30 on friday we need 25 chairs thank you for watching
thank you for watching the budget is now approved yet ask lan before the 12th
```

इसे टुकड़ा-टुकड़ा करके देखें।

**एक block का आकार।** टूल transcript को एक ही टेक्स्ट खंड के रूप में दिखाता है। वह न headings जोड़ता है, न बोलने वालों के नाम। विराम चिह्न और capital अक्षर model से आते हैं और असमान हो सकते हैं। पैराग्राफ़ बनाना आपका काम है।

**समय और गिनतियाँ।** "14:30" और "25" सटीक दिखते हैं, इसलिए उन पर आसानी से भरोसा हो जाता है। वे पल दोबारा सुनें। गलत अंक भी सही अंक जितनी ही सहजता से पढ़ा जाता है।

**भटका हुआ वाक्य।** "Thank you for watching" का मीटिंग में कोई काम नहीं। [Whisper model card](https://github.com/openai/whisper/blob/main/model-card.md) कहता है कि आउटपुट में ऐसा टेक्स्ट हो सकता है जो असल में बोला ही नहीं गया, और टेक्स्ट दोहराया भी जा सकता है। उस जगह को सुनें। अगर किसी ने ऐसा नहीं कहा, तो दोनों प्रतियाँ हटा दें।

**पलटा हुआ अर्थ।** "The budget is now approved yet" अटपटा है। बोलने वाले ने शायद "not" कहा था। एक छोटा शब्द फ़ैसला उलट देता है, इसलिए हर नकार को कान से जाँचें।

**नाम।** model किसी व्यक्ति या product की वर्तनी का सिर्फ़ अंदाज़ा लगा सकता है। सही वर्तनियों की सूची पास रखें और हर एक खोजें।

**बोलने वाला।** कहीं नहीं दिखता कि "ask Lan" किसने कहा। वही model card कहता है कि speaker classification और diarization का मज़बूती से मूल्यांकन नहीं हुआ है। नाम ख़ुद जोड़ें, और सिर्फ़ वहाँ जहाँ आपको पक्का पता हो।

## मुफ़्त रास्तों की तुलना

| रास्ता | फ़ाइल लेता है? | audio कहाँ जाता है | ध्यान देने की बात |
| --- | --- | --- | --- |
| [आवाज़ से टेक्स्ट](/hi/apps/speech-to-text/) | हाँ, audio या video | आपके device पर ही process | दो छोटे models; speaker labels नहीं |
| [Google Docs voice typing](https://support.google.com/docs/answer/4492226) | help पेज सिर्फ़ live microphone आवाज़ की बात करता है | Google की शर्तें देखें | Chrome, Edge या Safari चाहिए |
| [Word transcribe](https://support.microsoft.com/en-us/office/transcribe-your-recordings-7fc2efec-245e-45f0-b053-2a97531ecf57) | हाँ: WAV, MP4, M4A, MP3 | आपके OneDrive में सहेजा जाता है | Microsoft 365 subscription चाहिए, यानी मुफ़्त तभी जब वह पहले से हो |

Word बोलने वालों को "Speaker 1", "Speaker 2" आदि के रूप में अलग करता है, और उसका पेज upload किए audio की मासिक सीमा बताता है। plans बदलते हैं, इसलिए उस पर निर्भर होने से पहले लिंक किया पेज पढ़ें। फ़ाइल को speaker से बजाकर voice typing box में डालना आज़माया जा सकता है, पर इससे कमरे का शोर जुड़ता है और हम इसकी सलाह नहीं देते।

## दोबारा चलाने से पहले audio सुधारें

जब मसौदा खराब हो, तो उसे शब्द-दर-शब्द edit करना input सुधारने से धीमा हो सकता है।

- लगातार आने वाली hiss या hum को [बैकग्राउंड शोर हटाने](@guide:denoise-audio) के तरीक़े से हटाएँ, फिर कान से तुलना करें।
- बहुत धीमी रिकॉर्डिंग को [audio loudness](@guide:audio-loudness) के चरणों से ऊँचा करें।
- अगर tiny इस्तेमाल किया था तो base model आज़माएँ।
- अगर automatic detection ने गलत भाषा चुनी, तो बोली गई भाषा हाथ से सेट करें।
- अगर कोई व्यक्ति microphone से दूर बैठा है, तो उसकी पंक्तियों में ज़्यादा गलतियों की अपेक्षा रखें और उन्हें पहले जाँचें।

[Whisper repository](https://github.com/openai/whisper) बताती है कि प्रदर्शन भाषाओं के बीच बहुत अलग होता है। एक रिकॉर्डिंग पर अच्छा नतीजा दूसरी के बारे में बहुत कम बताता है।

## Python से जाँचने लायक चीज़ों की सूची बनाएँ

यह स्क्रिप्ट सिर्फ़ standard library इस्तेमाल करती है और network नहीं चाहती। यह वाक्यों को पैराग्राफ़ में बाँटती है, जाँचने के लिए संख्याएँ गिनाती है और एक से ज़्यादा बार आए वाक्य बताती है। यह वाक्य के अंत के विराम चिह्नों पर निर्भर है, इसलिए अगर आपके मसौदे में वे नहीं हैं तो पहले `.` लगाएँ। ध्यान दें कि हिन्दी के पूर्ण विराम (।) पर यह वाक्य नहीं तोड़ती, सिर्फ़ `.`, `!`, `?` या `…` के बाद खाली जगह पर तोड़ती है।

```python
import re
from collections import Counter

def sentences(text):
    parts = re.split(r"(?<=[.!?…])\s+", " ".join(text.split()))
    return [p for p in parts if p]

def paragraphs(text, per=3):
    s = sentences(text)
    return [" ".join(s[i:i + per]) for i in range(0, len(s), per)]

def numbers(text):
    return re.findall(r"\d+(?:[.,:/]\d+)*%?", text)

def repeats(text):
    keys = [s.casefold().strip(" .!?…") for s in sentences(text)]
    return [(k, n) for k, n in Counter(keys).items() if n > 1]

SAMPLE = """So the meeting moves to 14:30 on Friday. We need 25 chairs.
Thank you for watching. Thank you for watching.
The budget is not approved yet. Ask Lan before the 12th."""

for block in paragraphs(SAMPLE):
    print("-", block)
print("check numbers:", numbers(SAMPLE))
print("repeated:", repeats(SAMPLE))

assert numbers(SAMPLE) == ["14:30", "25", "12"]
assert repeats(SAMPLE) == [("thank you for watching", 2)]
assert len(paragraphs(SAMPLE)) == 2
assert " ".join(paragraphs(SAMPLE)) == " ".join(SAMPLE.split())
```

इसे `review.py` नाम से सहेजें और `python3 review.py` चलाएँ। जब हमने यह block चलाया, तो इसने छापा:

```text
- So the meeting moves to 14:30 on Friday. We need 25 chairs. Thank you for watching.
- Thank you for watching. The budget is not approved yet. Ask Lan before the 12th.
check numbers: ['14:30', '25', '12']
repeated: [('thank you for watching', 2)]
```

अपने transcript के लिए `SAMPLE` की जगह `open("transcript.txt", encoding="utf-8").read()` रखें और `assert` वाली लाइनें हटा दें। स्क्रिप्ट सिर्फ़ जाँचने की जगहें दिखाती है। उसे पता नहीं हो सकता कि क्या कहा गया था, और शब्दों में लिखी संख्याएँ सूची में नहीं आतीं।

## पूरा करें और सहेजें

audio चलाते हुए पूरा टेक्स्ट एक बार पढ़ें। जो समझ न आए, उसका अंदाज़ा लगाने के बजाय उसे "[अस्पष्ट 12:40]" लिखकर चिह्नित करें। टेक्स्ट स्वीकार होने तक मूल रिकॉर्डिंग रखें।

साझा computer पर ध्यान रखें कि यह साइट नतीजे के पहले 80 अक्षर आपके browser के local storage में भी सहेजती है, ताकि दिखा सके कि आपने आख़िरी बार क्या किया था। अगर यह मायने रखता है, तो site data साफ़ करें।

रिकॉर्डिंग में मौजूद लोगों के बारे में सोचें। उन्हें रिकॉर्ड या transcribe करने से पहले अनुमति लें। अगर आप टेक्स्ट को संवारने के लिए चैटबॉट में चिपकाने वाले हैं, तो [सुरक्षित AI इस्तेमाल चेकलिस्ट](@res:safety) और [AI privacy settings गाइड](@guide:ai-privacy-checklist) देख लें। उससे नाम और संख्याएँ बिना बदले रखने को कहें, फिर [fact-check चेकलिस्ट](@res:hallucination) से अपने मसौदे के साथ तुलना करें। हमारी [privacy policy](@page:privacy) बताती है कि यह साइट डेटा कैसे संभालती है।

## गहराई में

**audio के साथ क्या होता है।** टूल browser में 16 kHz पर decode करता है। दो या ज़्यादा channels वाली फ़ाइल में वह पहले दो का औसत लेता है। फिर वह background worker में, 5 सेकंड के stride के साथ 30 सेकंड की windows में transcribe करता है। तीसरे channel पर बोलने वाला छूट जाएगा।

**हर डाउनलोड में क्या होता है।** `.txt` फ़ाइल transcript box में जो भी है, आपके सुधारों समेत, लेती है। `.srt` और `.vtt` बटन पहचाने गए segments से बनते हैं, इसलिए box में किए बदलाव उन तक नहीं पहुँचते।

**Transcribe, translate नहीं।** टूल transcription पर सेट है। बोली गई भाषा से अलग भाषा चुनना अनुवाद का भरोसेमंद तरीक़ा नहीं है।

## अक्सर पूछे जाने वाले सवाल

### क्या मेरी रिकॉर्डिंग upload होती है?

नहीं। model और runtime फ़ाइलें डाउनलोड होती हैं, और audio आपके device पर process होता है।

### क्या यह बोलने वालों को अलग पहचान सकता है?

नहीं। टूल speaker labels के बिना टेक्स्ट लौटाता है। सुनते हुए उन्हें ख़ुद जोड़ें।

### क्या मैं video फ़ाइल इस्तेमाल कर सकता हूँ?

हाँ। file picker audio और video दोनों लेता है। कोई ख़ास फ़ाइल decode होगी या नहीं, यह आपके browser पर निर्भर है।

### यह कितना सटीक है?

हम कोई आँकड़ा नहीं देते। यह रिकॉर्डिंग, भाषा, आवाज़ों और model पर निर्भर है। एक छोटी clip आज़माएँ और गलतियाँ ख़ुद गिनें।
