---
id: ocr-text
title: मुफ़्त OCR: फ़ोटो या स्कैन की हुई PDF से टेक्स्ट निकालें
seo_title: मुफ़्त OCR: फ़ोटो और स्कैन PDF से टेक्स्ट कॉपी करें
description: फ़ोटो या स्कैन PDF को मुफ़्त में टेक्स्ट बनाएँ: फ़ोन, Windows, Google Docs, Tesseract, OCRmyPDF, और OCR की ग़लतियाँ पकड़ने वाली Python जाँच।
order: 214
category: workflows
tags: OCR|PDF|मुफ़्त टूल
tagkeys: ocr|pdf|free-tools
flow: साफ़ तस्वीर लें>टूल चुनें>टेक्स्ट निकालें>संख्याएँ और नाम जाँचें>मूल के साथ सहेजें
glance: एक फ़ोटो=फ़ोन या Windows के टेक्स्ट टूल|स्कैन PDF=OCRmyPDF|हमेशा जाँचें=संख्याएँ, नाम, तालिकाएँ
anchors: मुफ़्त OCR|तस्वीर से टेक्स्ट कॉपी करें|स्कैन PDF को खोजने लायक बनाएँ|OCR की ग़लतियाँ जाँचें
sources: Google Drive Help: convert PDF and photo files to text|https://support.google.com/drive/answer/176692?hl=en;;Apple: copy text from a photo with Live Text|https://support.apple.com/guide/iphone/interact-with-content-in-a-photo-or-video-iph37fdd714b/ios;;Microsoft: use Snipping Tool|https://support.microsoft.com/en-us/windows/use-snipping-tool-to-capture-screenshots-00246869-1843-655f-f220-97299b865f6b;;Microsoft: copy text from pictures in OneNote|https://support.microsoft.com/en-us/office/copy-text-from-pictures-and-file-printouts-using-ocr-in-onenote-93a70a2f-ebcd-42dc-9f0b-19b09fd775b4;;Tesseract: improving the quality of the output|https://tesseract-ocr.github.io/tessdoc/ImproveQuality.html;;Tesseract: command line usage|https://tesseract-ocr.github.io/tessdoc/Command-Line-Usage.html;;Tesseract: language data files|https://tesseract-ocr.github.io/tessdoc/Data-Files-in-different-versions.html;;OCRmyPDF: introduction|https://ocrmypdf.readthedocs.io/en/latest/introduction.html;;OCRmyPDF: cookbook|https://ocrmypdf.readthedocs.io/en/latest/cookbook.html
related: ai-summarize-documents, ai-for-excel, canva-ai-slides, hallucination, ai-privacy-checklist
level: शुरुआती
value: मुफ़्त OCR रास्तों की निर्णय-तालिका और चलने वाली Python जाँच जो अक्षर त्रुटि-दर, मिश्रित टोकन और दोबारा जोड़े गए कुल से ग़लत अंक पकड़ती है।
format: troubleshooting
opening: question
date: 2027-02-02
publish_at: 2027-02-02T04:00
verified: 2026-12-05
code_test: run
approved: 2026-12-05 owner standing rule 2026-12-04: web articles publish when QA passes; translation reviewed by a separate AI agent (owner decision 2026-12-05 relayed by coordinating session: no native review)
---

किसी तस्वीर या स्कैन के शब्द दोबारा टाइप किए बिना चाहिए? जो आपके पास पहले से है वही इस्तेमाल करें। एक फ़ोटो के लिए अपने फ़ोन या कंप्यूटर का टेक्स्ट टूल लें। जिस तस्वीर या छोटी PDF को अपलोड करने की आपको अनुमति है, उसे Google Drive से Google Docs में खोलें। जिस स्कैन PDF को आप निजी और खोजने लायक रखना चाहते हैं, उसके लिए अपने कंप्यूटर पर **OCRmyPDF** चलाएँ। फिर हर संख्या और नाम को मूल से मिलाएँ, क्योंकि OCR चुपचाप ग़लतियाँ करता है।

OCR का मतलब है optical character recognition: सॉफ़्टवेयर अक्षरों की तस्वीर देखता है और अंदाज़ा लगाता है कि वे कौन से अक्षर हैं। "अंदाज़ा" शब्द मायने रखता है। जो स्कैन आपको बिल्कुल सही दिखता है, वह भी 7 को 1 बना सकता है।

## एक तालिका से रास्ता चुनें

| आपकी सामग्री | मुफ़्त रास्ता | आपके डिवाइस पर रहती है? | ध्यान रखें |
| --- | --- | --- | --- |
| iPhone पर सहेजी फ़ोटो | Live Text | Apple की गोपनीयता शर्तें देखें | हर भाषा या क्षेत्र में उपलब्ध नहीं |
| Windows 11 स्क्रीन पर कुछ | Snipping Tool, Text actions | हाँ, Microsoft के अनुसार | कॉपी-पेस्ट करें, फिर जाँचें |
| आपके नोट्स के अंदर की तस्वीर | OneNote, Copy Text from Picture | आपके सिंक सेटअप पर निर्भर | पहचान में कुछ समय लग सकता है |
| तस्वीर या छोटी PDF | Google Drive, Google Docs से खोलें | नहीं, अपलोड होती है | तालिकाएँ और कॉलम अक्सर खो जाते हैं |
| स्कैन PDF, कई पेज | OCRmyPDF | हाँ | इंस्टॉलेशन और टर्मिनल |
| स्क्रिप्ट में अलग-अलग तस्वीरें | Tesseract | हाँ | तस्वीर की गुणवत्ता बहुत मायने रखती है |

पहचान-पत्र, मेडिकल रिकॉर्ड या अनुबंध कहीं भी अपलोड करने से पहले [प्राइवेसी सेटिंग चेकलिस्ट](@guide:ai-privacy-checklist) पढ़ें। अगर दस्तावेज़ साझा करने का अधिकार आपका नहीं है, तो उसे अपने डिवाइस पर ही रखें।

## रास्ता 1: वह टूल जो आपके पास पहले से है

**iPhone।** [Apple की गाइड](https://support.apple.com/guide/iphone/interact-with-content-in-a-photo-or-video-iph37fdd714b/ios) इसे ऐसे बताती है: पक्का करें कि Language & Region सेटिंग में Live Text चालू है, फ़ोटो खोलें, "टेक्स्ट पहचानें" बटन दबाएँ, टेक्स्ट चुनें और कॉपी करें। उसे किसी नोट में पेस्ट करें। Live Text हर भाषा और क्षेत्र के लिए नहीं मिलता, इसलिए जाँच लें कि आपका शामिल है।

**Windows 11।** [Microsoft का Snipping Tool पेज](https://support.microsoft.com/en-us/windows/use-snipping-tool-to-capture-screenshots-00246869-1843-655f-f220-97299b865f6b) कहता है कि स्निप लें, **Text actions** चुनें, फिर कुछ या सारा टेक्स्ट कॉपी करें। Microsoft के अनुसार यह पहचान आपके डिवाइस पर लोकल चलती है।

**OneNote।** तस्वीर डालें, उस पर राइट-क्लिक करें और **Copy Text from Picture** चुनें। कई पेज के प्रिंटआउट में OneNote एक पेज या सारे पेज कॉपी कर सकता है। [Microsoft बताता है](https://support.microsoft.com/en-us/office/copy-text-from-pictures-and-file-printouts-using-ocr-in-onenote-93a70a2f-ebcd-42dc-9f0b-19b09fd775b4) कि तस्वीर प्रोसेस होते समय यह कमांड तुरंत नहीं भी दिख सकता।

## रास्ता 2: Google Drive से Google Docs

कंप्यूटर पर फ़ाइल को Drive में अपलोड करें, राइट-क्लिक करें, **Open with** चुनें, फिर **Google Docs**। आपको पहचाने गए टेक्स्ट वाला नया दस्तावेज़ मिलता है।

[Google का सहायता पेज](https://support.google.com/drive/answer/176692?hl=en) कुछ शर्तें बताता है जिन्हें टूल को दोष देने से पहले जान लेना अच्छा है:

- फ़ाइल 2 MB या उससे छोटी होनी चाहिए।
- टेक्स्ट कम से कम 10 पिक्सेल ऊँचा होना चाहिए।
- पेज सीधा होना चाहिए, इसलिए पहले उसे घुमा लें।
- एक-सी रोशनी और साफ़ कंट्रास्ट वाली तेज़ तस्वीरें सबसे अच्छा काम करती हैं, आम फ़ॉन्ट भी।
- बोल्ड, इटैलिक और लाइन ब्रेक के बने रहने की संभावना है। सूचियों, तालिकाओं, कॉलम और फ़ुटनोट के बने रहने की संभावना कम है।

अगर आपकी PDF बड़ी है, तो उसे बाँटें, या नीचे वाला लोकल रास्ता लें।

## रास्ता 3: लोकल और निजी, स्कैन PDF के लिए

[OCRmyPDF](https://ocrmypdf.readthedocs.io/en/latest/introduction.html) ओपन-सोर्स है। यह Tesseract इंजन इस्तेमाल करता है और स्कैन PDF में टेक्स्ट लेयर जोड़ता है, ताकि आप खोज और कॉपी कर सकें जबकि पेज स्कैन जैसा ही दिखे। इंस्टॉल करने के बाद (अपने सिस्टम के लिए उसका दस्तावेज़ देखें) बुनियादी कमांड यह है:

```bash
ocrmypdf -l eng input.pdf output.pdf
```

[कुकबुक](https://ocrmypdf.readthedocs.io/en/latest/cookbook.html) से काम के विकल्प:

- मिली-जुली भाषाओं के लिए `-l eng+fra`; हर लैंग्वेज पैक इंस्टॉल होना चाहिए। `-l` के बिना English मान ली जाती है।
- `--deskew` थोड़े तिरछे पेज सीधे करता है।
- `--rotate-pages` करवट या उल्टे पड़े पेज ठीक करता है।
- `--sidecar output.txt` पहचाना गया टेक्स्ट एक सादी फ़ाइल में भी लिखता है।

अगर PDF में पहले से टेक्स्ट है, तो प्रोग्राम डिफ़ॉल्ट रूप से त्रुटि के साथ रुक जाता है। यह इशारा है कि शायद आपको OCR चाहिए ही नहीं: पहले अपने PDF रीडर में टेक्स्ट चुनकर देखें।

एक अकेली तस्वीर के लिए, [Tesseract की कमांड लाइन](https://tesseract-ocr.github.io/tessdoc/Command-Line-Usage.html) आउटपुट नाम के रूप में `-` देने पर टेक्स्ट स्क्रीन पर प्रिंट करती है:

```bash
tesseract page.png - -l eng
```

इसकी [भाषा सूची](https://tesseract-ocr.github.io/tessdoc/Data-Files-in-different-versions.html) हर भाषा को एक कोड देती है, जैसे वियतनामी के लिए `vie`। कमांड के अंत में `tsv` जोड़ने पर `conf` कॉलम वाली तालिका मिलती है, यानी हर पहचाने गए शब्द की कॉन्फ़िडेंस वैल्यू। कम वैल्यू बताती हैं कि पहले कहाँ देखें। ऊँची वैल्यू सही होने का सबूत नहीं है।

## जब नतीजा कचरा निकले

टूल बदलने से पहले तस्वीर सुधारें। [Tesseract की गुणवत्ता गाइड](https://tesseract-ocr.github.io/tessdoc/ImproveQuality.html) आम कारण गिनाती है:

| लक्षण | संभावित कारण | क्या आज़माएँ |
| --- | --- | --- |
| हर जगह बहुत से ग़लत अक्षर | कम रेज़ोल्यूशन | 300 DPI या उससे ज़्यादा पर दोबारा स्कैन करें |
| पंक्तियाँ जुड़ी या उलझी हुई | तिरछा पेज | तिरछापन ठीक करें (deskew) या सीधे दोबारा फ़ोटो लें |
| किनारों पर अजीब चिह्न | स्कैनर की गहरी किनारी | उन्हें क्रॉप करके हटाएँ |
| तंग क्रॉप पर खाली या ख़राब नतीजा | कोई हाशिया नहीं, या बहुत बड़ा | थोड़ी किनारी छोड़ें |
| धब्बे विराम-चिह्न पढ़े गए | शोर (noise) | बेहतर रोशनी, साफ़ स्कैन |
| तालिका की वैल्यू गड्डमड्ड | लेआउट समझ नहीं आया | कॉलम क्रॉप करें, या तालिका टाइप करें |

फ़ोन से लेते समय उसे पेज के समानांतर पकड़ें, चमक से बचने के लिए बगल से रोशनी दें, और फ़्रेम को पेज से भर दें।

हाथ की लिखावट अलग समस्या है। OCRmyPDF का दस्तावेज़ कहता है कि वह हाथ की लिखावट नहीं पहचान सकता। वह यह भी चेताता है कि कई कॉलम का पढ़ने का क्रम ग़लत निकल सकता है और वह बेमतलब टेक्स्ट दे सकता है।

## ग़लतियाँ जाँचें, बस सरसरी नज़र न डालें

सरसरी नज़र ठीक वही ग़लतियाँ चूकती है जिनसे पैसे का नुकसान होता है। तीन सस्ती जाँचें करें:

1. नमूने पर **मापें**: कुछ पंक्तियाँ हाथ से टाइप करें और तुलना करें।
2. अक्षर और अंक मिले हुए **संदिग्ध शब्द चिह्नित करें**, जैसे `B1ue`।
3. जिसमें भी गणित हो उसे **दोबारा गिनें**: पंक्ति की रकम और कुल।

इसे `check_ocr.py` नाम से सहेजें और `python3 check_ocr.py` चलाएँ। यह सिर्फ़ स्टैंडर्ड लाइब्रेरी इस्तेमाल करता है। तरीका समझाने के लिए रसीद **हाथ से बनाई गई** है; किसी OCR engine ने इसे नहीं बनाया।

```python
import re
from unicodedata import normalize

# Made-up sample: a pretend receipt. TRUTH is typed by hand from the picture,
# OCR imitates typical misreadings. No OCR engine produced it.
TRUTH = """Notebook 2 x 15000 = 30000
Blue pen 3 x 5000 = 15000
Folder 1 x 12000 = 12000
TOTAL 57000"""
OCR = """Notebook 2 x 15000 = 30000
B1ue pen 3 x 5000 = 15000
Folder 1 x 12000 = 12O00
TOTAL 51000"""


def edit_distance(a, b):
    row = list(range(len(b) + 1))
    for i, x in enumerate(a, 1):
        new = [i]
        for j, y in enumerate(b, 1):
            new.append(min(row[j] + 1, new[j - 1] + 1, row[j - 1] + (x != y)))
        row = new
    return row[-1]


def error_rate(truth, got):
    truth, got = normalize("NFC", truth), normalize("NFC", got)
    return edit_distance(truth, got) / len(truth)


def mixed_tokens(text):
    """Words that contain both letters and digits: B1ue, 12O00."""
    return [w for w in re.findall(r"\w+", text)
            if re.search(r"\d", w) and re.search(r"[^\W\d_]", w)]


def check_sums(text):
    problems, running = [], 0
    for n, line in enumerate(text.splitlines(), 1):
        item = re.search(r"(\d+) x (\d+) = (\w+)$", line)
        total = re.search(r"^TOTAL (\w+)$", line)
        if item:
            qty, price, shown = item.groups()
            amount = int(qty) * int(price)
            running += amount
            if shown != str(amount):
                problems.append(f"line {n}: {qty} x {price} is {amount}, text says {shown}")
        elif total and total.group(1) != str(running):
            problems.append(f"line {n}: items add to {running}, text says {total.group(1)}")
    return problems


print(f"character error rate: {error_rate(TRUTH, OCR):.1%}")
print("mixed tokens:", mixed_tokens(OCR))
for p in check_sums(OCR):
    print(p)

assert edit_distance(TRUTH, OCR) == 3
assert mixed_tokens(OCR) == ["B1ue", "12O00"]
assert len(check_sums(OCR)) == 2
assert check_sums(TRUTH) == [] and mixed_tokens(TRUTH) == []
```

यह आउटपुट देता है:

```text
character error rate: 3.4%
mixed tokens: ['B1ue', '12O00']
line 3: 1 x 12000 is 12000, text says 12O00
line 4: items add to 57000, text says 51000
```

तीन ग़लत अक्षर सिर्फ़ 3.4% की त्रुटि-दर देते हैं, जो ठीक-ठाक लगता है। फिर भी कुल ग़लत है। तीसरी ग़लती, 57000 का 51000 पढ़ा जाना, अक्षर और अंक नहीं मिलाती, इसलिए सिर्फ़ गणित वाली जाँच उसे पकड़ती है। इसीलिए एक अकेला स्कोर काफ़ी नहीं।

`check_sums` के पैटर्न को अपने लेआउट के अनुसार बदलें, और `TRUTH` तथा `OCR` में अपना टेक्स्ट रखें। `assert` वाली पंक्तियाँ बदलें या हटाएँ, क्योंकि वे नमूने के नतीजों को पक्का करती हैं।

## AI असिस्टेंट से सफ़ाई

चैट असिस्टेंट टूटी पंक्तियाँ जोड़ सकता है या पंक्तियों को तालिका बना सकता है। वह चुपचाप किसी संख्या को "सुधार" या ग़ायब शब्द गढ़ भी सकता है, जो [hallucination](@guide:hallucination) का एक रूप है। उससे कहें कि आपकी मंज़ूरी के बिना हर अक्षर जस का तस रखे, न पढ़े जा सकने वाले हिस्सों को `[?]` से चिह्नित करे, और फिर उसके आउटपुट को सिर्फ़ अपनी याद से नहीं, OCR टेक्स्ट से मिलाएँ।

लंबे दस्तावेज़ों के लिए [AI से PDF का सारांश कैसे बनाएँ](@guide:ai-summarize-documents) देखें, और पहले OCR चलाएँ। तालिकाएँ स्प्रेडशीट में ले जाने के लिए [Excel के लिए AI](@guide:ai-for-excel) पढ़ें। जिन आँकड़ों को आप उद्धृत करेंगे उनके लिए [फ़ैक्ट-चेक चेकलिस्ट](@res:hallucination) पास रखें।

## और गहराई में

**अक्षर और शब्द की त्रुटि-दर।** स्क्रिप्ट एडिट डिस्टेंस (जोड़ना, हटाना, बदलना) को संदर्भ टेक्स्ट की लंबाई से भाग देता है। शब्द की त्रुटि-दर यही शब्दों के साथ करती है और ज़्यादा सख़्त है, क्योंकि एक ग़लत अक्षर पूरा शब्द बिगाड़ देता है। दोनों को किसी व्यक्ति के टाइप किए भरोसेमंद संदर्भ की ज़रूरत है।

**मात्रा-चिह्न वाली भाषाओं में Unicode मायने रखता है।** वही चिह्न वाला अक्षर एक कोड पॉइंट के रूप में या अक्षर और चिह्न के रूप में रखा जा सकता है। स्क्रिप्ट पहले दोनों टेक्स्ट को एक रूप में बदल लेता है (normalize), ताकि एक जैसा दिखने वाला टेक्स्ट ग़लती न गिना जाए।

**जोखिम वाली जगहों से नमूना लें।** लंबे संग्रह में सिर्फ़ पहला पेज नहीं, सबसे ख़राब स्कैन के पेज जाँचें। क़ानूनी, मेडिकल या वित्तीय किसी भी चीज़ में हर आँकड़ा जाँचें, त्रुटि-दर चाहे जो कहे।

**मूल रखें।** OCR का आउटपुट सुविधा की कॉपी है। सबूत स्कैन ही रहता है, इसलिए दोनों सहेजें और एक जैसे नाम दें।

## यह कहाँ काम नहीं करता

सजावटी फ़ॉन्ट, टेक्स्ट पर लगी मुहरें, हल्का थर्मल पेपर, हाथ की लिखावट और घने बहु-कॉलम लेआउट अक्सर मुफ़्त टूल को हरा देते हैं। ऐसे में सुधारने से हाथ से टाइप करना तेज़ हो सकता है। गणित वाली जाँच तभी मदद करती है जहाँ संख्याओं का मेल होना ज़रूरी हो; वह ग़लत खाता संख्या या ग़लत पढ़े नाम को सत्यापित नहीं कर सकती।

## मुख्य बातें

- एक तस्वीर के लिए फ़ोन या Windows का बिल्ट-इन टूल इस्तेमाल करें।
- जब स्कैन PDF आपके कंप्यूटर पर ही रहनी हो, तो OCRmyPDF लें।
- टूल बदलने से पहले तस्वीर सुधारें।
- संख्याएँ और नाम सत्यापित करें, और कुल दोबारा गिनें।
- मूल स्कैन को टेक्स्ट के साथ रखें।

## अक्सर पूछे जाने वाले सवाल

### क्या इनवॉइस के लिए मुफ़्त OCR काफ़ी अच्छा है?

पहले ड्राफ़्ट के लिए अक्सर हाँ, पर जाँच के बिना कभी नहीं। कुल दोबारा गिनें और पहचान संख्याएँ एक-एक अक्षर करके मिलाएँ।

### कैसे पता करें कि PDF स्कैन की हुई है?

अपने रीडर में एक वाक्य चुनकर देखें। अगर आप पूरे पेज को सिर्फ़ तस्वीर की तरह चुन पाते हैं, तो शायद वह स्कैन है।

### क्या OCR मेरी तालिका का लेआउट बनाए रख सकता है?

इस पर भरोसा न करें। Google कहता है कि तालिकाओं और कॉलम के पहचाने जाने की संभावना कम है, और Tesseract की गाइड कहती है कि अतिरिक्त layout काम के बिना तालिकाएँ कठिन हैं।

### क्या OCR के लिए दस्तावेज़ अपलोड करना सुरक्षित है?

यह दस्तावेज़ और सेवा पर निर्भर है। संवेदनशील सामग्री के लिए लोकल टूल चुनें और सेवा की डेटा शर्तें पढ़ें।

आगे: [निकाले गए टेक्स्ट का AI से सारांश बनाएँ](@guide:ai-summarize-documents)।
