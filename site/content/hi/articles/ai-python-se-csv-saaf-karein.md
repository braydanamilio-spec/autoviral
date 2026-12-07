---
id: clean-csv
title: AI और Python से बिखरी CSV फ़ाइल साफ़ करें
description: सफ़ाई के नियम AI से सुझवाएँ और उन्हें Python से लागू करें। चलने लायक stdlib स्क्रिप्ट, जो अस्वीकृत पंक्तियाँ दिखाती और हर रिकॉर्ड गिनती है।
order: 223
category: workflows
tags: CSV फ़ाइल|डेटा सफ़ाई|Python भाषा
tagkeys: csv|data-cleaning|python
flow: कच्ची फ़ाइल की कॉपी>सुरक्षित सैंपल लें>AI नियम सुझाए>Python लागू करे>गिनती मिलाएँ
glance: AI का काम=नियम सुझाना|Python का काम=हर बार एक ही तरह लागू करना|कभी नहीं=चुपचाप हटाना या अंदाज़ा लगाना
anchors: बिखरी CSV साफ़ करें|Python से CSV सफ़ाई|AI डेटा क्लीनिंग|CSV क्लीनिंग स्क्रिप्ट
sources: Python: csv module|https://docs.python.org/3/library/csv.html;;RFC 4180: CSV format|https://www.rfc-editor.org/rfc/rfc4180;;Python: utf-8-sig codec|https://docs.python.org/3/library/codecs.html#module-encodings.utf_8_sig;;OWASP: CSV injection|https://community.owasp.org/attacks/CSV_Injection;;Python: unicodedata|https://docs.python.org/3/library/unicodedata.html
related: ai-for-excel, structured-output, faq-chatbot, prompts, safety
level: मध्यम
value: जाँचा हुआ stdlib क्लीनर, जिसमें तारीख़ और दशमलव के स्पष्ट नियम, अस्वीकृत पंक्तियों की रिपोर्ट, रिकॉर्ड का मिलान और स्प्रेडशीट फ़ॉर्मूला से सुरक्षा है।
format: mini-project
opening: answer-first
date: 2027-02-16
publish_at: 2027-02-16T04:00
verified: 2026-12-05
code_test: run
approved: 2026-12-05 owner standing rule 2026-12-04: web articles publish when QA passes; translation reviewed by a separate AI agent (owner decision 2026-12-05 relayed by coordinating session: no native review)
---

AI और Python से बिखरी CSV फ़ाइल साफ़ करने के लिए पूरी फ़ाइल किसी चैटबॉट में चिपकाकर साफ़ कॉपी न माँगें। उसे कॉलम के नाम और कुछ गुमनाम बनाई गई पंक्तियाँ दिखाएँ, उससे **नियम सुझाने** को कहें, वे नियम ख़ुद जाँचें और फिर एक स्क्रिप्ट से लागू करवाएँ। स्क्रिप्ट 5,000वीं पंक्ति के साथ ठीक वैसा ही व्यवहार करती है जैसा 5वीं के साथ, हर अस्वीकृत रिकॉर्ड को कारण के साथ रखती है, और अगले महीने दोबारा चलाई जा सकती है। इस छोटे प्रोजेक्ट में आप यह स्क्रिप्ट सिर्फ़ standard library से बनाते हैं।

## बिखरी फ़ाइल और लक्ष्य

सैंपल एक छोटा ऑर्डर एक्सपोर्ट है, जिसमें आम समस्याएँ हैं:

- शुरू में बाइट ऑर्डर मार्क और कॉमा की जगह सेमीकोलन;
- तारीख़ की दो शैलियाँ, और एक तारीख़ जो होती ही नहीं;
- नामों में फ़ालतू खाली जगहें;
- एक ही श्रेणी दो तरह से लिखी हुई, और एक अनजान श्रेणी;
- एक ही ऑर्डर दो बार दर्ज, एक छोटी पंक्ति, और `=` से शुरू होने वाला एक सेल।

लक्ष्य ऐसी फ़ाइल नहीं है जिसमें कोई समस्या ही न हो। लक्ष्य है साफ़ फ़ाइल **और** उन चीज़ों की सूची जो साफ़ नहीं हो सकीं, जहाँ अच्छे + अस्वीकृत + डुप्लिकेट मिलकर इनपुट रिकॉर्ड की संख्या के बराबर हों। खाली पंक्तियाँ अनदेखी की जाती हैं।

## चरण 1: मूल फ़ाइल को सुरक्षित रखें

कच्ची फ़ाइल को सिर्फ़-पढ़ने योग्य रखें और नतीजे नई फ़ाइल में लिखें। अगर डेटा में नाम, ईमेल या खाते का विवरण है, तो किसी ऑनलाइन असिस्टेंट को कुछ भी दिखाने से पहले उन्हें मनगढ़ंत मानों से बदलें और अपनी संस्था के नियम मानें। देखें [AI का सुरक्षित इस्तेमाल](@guide:safety) और [सुरक्षित इस्तेमाल की चेकलिस्ट](@res:safety)।

## चरण 2: AI से डेटा नहीं, नियम माँगें

```text
यहाँ एक CSV export के कॉलम के नाम और 8 मनगढ़ंत पंक्तियाँ हैं।
डेटा की गुणवत्ता से जुड़ी हर समस्या गिनाइए जो आपको दिखे।
हर एक के लिए एक नियम सुझाइए: क्या बदलना है, क्या अस्वीकार करना है, और क्या आप तय नहीं कर सकते।
पंक्तियाँ दोबारा न लिखें। तारीख़ के क्रम और दशमलव चिह्न पर संदेह हो तो मुझसे पूछें।
```

आख़िरी वाक्य अहम है। `05/12/2026` एक परंपरा में 5 दिसंबर है और दूसरी में 12 मई, और उस अकेले मान में कुछ भी नहीं बताता कि कौन सा। `1.250` एक हज़ार दो सौ पचास भी हो सकता है, या सवा एक भी। ये उस सिस्टम के बारे में तथ्य हैं जिसने फ़ाइल एक्सपोर्ट की; पता करें, किसी को अंदाज़ा न लगाने दें। यही बात श्रेणियों पर लागू होती है: असिस्टेंट सुझा सकता है कि दो वर्तनियाँ एक ही समूह हैं, और फ़ैसला आप करते हैं। यहाँ [बेहतर प्रॉम्प्ट](@guide:prompts) मदद करते हैं, और अगर आपको नियम डेटा के रूप में वापस चाहिए, तो देखें [LLM से भरोसेमंद JSON](@guide:structured-output)।

| फ़ैसला | कौन लेता है | कहाँ रहता है |
| --- | --- | --- |
| तारीख़ का क्रम, दशमलव चिह्न | आप, स्रोत सिस्टम से | `RULES` |
| कौन सी वर्तनियाँ एक श्रेणी हैं | AI सुझाता है, आप मंज़ूरी देते हैं | `RULES` |
| डुप्लिकेट किसे माना जाए | आप | स्क्रिप्ट |
| नियम लागू करना | Python | स्क्रिप्ट |

## चरण 3: Python में नियम लागू करें

स्क्रिप्ट को Python 3.9 या उससे नया संस्करण चाहिए। यह न नेटवर्क इस्तेमाल करती है, न कोई key।

```python
import csv, io, re, unicodedata
from datetime import datetime
from decimal import Decimal

def tidy(value):
    return " ".join(unicodedata.normalize("NFC", value).split())

def read_rows(data, delimiter=None):
    text = data.decode("utf-8-sig")  # fails loudly if the file is not UTF-8
    if delimiter is None:
        first = text.split("\n", 1)[0]
        delimiter = max(",;\t", key=first.count)
    reader = csv.reader(io.StringIO(text, newline=""), delimiter=delimiter, strict=True)
    rows = [row for row in reader if any(cell.strip() for cell in row)]
    if not rows:
        raise ValueError("file is empty")
    header = [tidy(h).lower().replace(" ", "_") for h in rows[0]]
    if "" in header or len(set(header)) != len(header):
        raise ValueError(f"empty or repeated column name: {header}")
    return header, rows[1:]

def parse_date(value, formats):
    for fmt in formats:
        try:
            return datetime.strptime(value, fmt).date().isoformat()
        except ValueError:
            pass
    raise ValueError("unknown date")

def parse_amount(value, decimal_mark):
    group = "," if decimal_mark == "." else "."
    g, d = re.escape(group), re.escape(decimal_mark)
    if not re.fullmatch(rf"-?([1-9][0-9]{{0,2}}({g}[0-9]{{3}})+|[0-9]+)({d}[0-9]+)?", value):
        raise ValueError("unknown amount")
    return format(Decimal(value.replace(group, "").replace(decimal_mark, ".")), "f")

def clean(data, rules, delimiter=None):
    header, rows = read_rows(data, delimiter)
    missing = {rules["date"], rules["amount"], rules["category"]} - set(header)
    if missing:
        raise ValueError(f"missing columns: {sorted(missing)}")
    categories = {tidy(k).casefold(): v for k, v in rules["categories"].items()}
    good, rejected, seen, duplicates = [], [], set(), 0
    for number, row in enumerate(rows, 2):  # record number; the header is 1
        if len(row) != len(header):
            rejected.append((number, "wrong number of fields", row))
            continue
        record = {key: tidy(value) for key, value in zip(header, row)}
        try:
            record[rules["date"]] = parse_date(record[rules["date"]], rules["date_formats"])
            record[rules["amount"]] = parse_amount(record[rules["amount"]], rules["decimal_mark"])
            name = record[rules["category"]].casefold()
            record[rules["category"]] = categories[name]
        except KeyError:
            rejected.append((number, "unknown category", row))
            continue
        except ValueError as error:
            rejected.append((number, str(error), row))
            continue
        key = tuple(record.values())
        if key in seen:
            duplicates += 1
            continue
        seen.add(key)
        good.append(record)
    return header, good, rejected, duplicates

def safe_cell(value):
    """Mark text that a spreadsheet could run as a formula. Plain negative numbers stay."""
    if value.startswith(("=", "+", "-", "@", "\t", "\r", "\n", "＝", "＋", "－", "＠")):
        if not re.fullmatch(r"-[0-9]+(\.[0-9]+)?", value):
            return "'" + value
    return value

def to_csv(header, records):
    out = io.StringIO(newline="")
    writer = csv.writer(out)
    writer.writerow([safe_cell(h) for h in header])
    for record in records:
        writer.writerow([safe_cell(record[h]) for h in header])
    return out.getvalue()

RAW = ("\ufeffOrder Date;Customer;Category;Amount\r\n"
       "05/12/2026;  Ana   Silva ;Office;1.250,50\r\n"
       "2026-12-05;Ana Silva;office supplies;1250,50\r\n"
       "31/02/2026;Bo;office;10,00\r\n"
       "06/12/2026;=SUM(A1:A9);Travel;-20,00\r\n"
       "07/12/2026;Chi;gadgets;5,00\r\n"
       "08/12/2026;Dee;travel\r\n").encode("utf-8")

RULES = {
    "date": "order_date", "amount": "amount", "category": "category",
    "date_formats": ["%d/%m/%Y", "%Y-%m-%d"],
    "decimal_mark": ",",
    "categories": {"office": "Office", "office supplies": "Office", "travel": "Travel"},
}

header, good, rejected, duplicates = clean(RAW, RULES)
print(to_csv(header, good).replace("\r\n", "\n"), end="")
for number, reason, row in rejected:
    print("rejected record", number, reason)
print("duplicates removed:", duplicates)
assert len(good) + len(rejected) + duplicates == len(read_rows(RAW)[1])
assert (len(good), len(rejected), duplicates) == (2, 3, 1)

```

इसे `clean_csv.py` नाम से सहेजें और `python3 clean_csv.py` चलाएँ। 2026-12-05 को चलाने पर आउटपुट:

```text
order_date,customer,category,amount
2026-12-05,Ana Silva,Office,1250.50
2026-12-06,'=SUM(A1:A9),Travel,-20.00
rejected record 4 unknown date
rejected record 6 unknown category
rejected record 7 wrong number of fields
duplicates removed: 1
```

छह रिकॉर्ड अंदर गए: दो साफ़ निकले, तीन अस्वीकृत हुए और एक डुप्लिकेट था। रिकॉर्ड संख्या गैर-खाली रिकॉर्ड गिनती है, जिसमें हेडर 1 है; अगर खाली पंक्तियाँ हों या किसी फ़ील्ड के अंदर लाइन ब्रेक हो, तो यह एडिटर की लाइन संख्या से अलग हो सकती है।

## चरण 4: स्क्रिप्ट ऐसा व्यवहार क्यों करती है

**पढ़ना।** Python का [csv दस्तावेज़](https://docs.python.org/3/library/csv.html) कहता है कि फ़ाइलें `newline=''` के साथ खोलें ताकि कोट वाले फ़ील्ड के अंदर के लाइन ब्रेक सही पढ़े जाएँ; स्क्रिप्ट `io.StringIO` से यही काम करती है। [`utf-8-sig` codec](https://docs.python.org/3/library/codecs.html#module-encodings.utf_8_sig) शुरू का बाइट ऑर्डर मार्क हटा देता है, जो वरना पहले कॉलम के नाम से चिपक जाता। किसी दूसरे एन्कोडिंग की फ़ाइल त्रुटि देती है; असली एन्कोडिंग पता करें और वह लाइन बदलें।

**डिलिमिटर।** स्क्रिप्ट पहली लाइन में कॉमा, सेमीकोलन और टैब गिनती है। यह एक सरल अंदाज़ा है जो हेडर में बाक़ी चिह्न होने पर चूक जाता है, इसलिए पता हो तो `delimiter=` दें। standard library में `csv.Sniffer` भी है, जो ख़ुद एक heuristic है।

**संरचना।** [RFC 4180](https://www.rfc-editor.org/rfc/rfc4180), जो मानक नहीं बल्कि जानकारी देने वाला विवरण है, कहता है कि हर लाइन में फ़ील्ड की संख्या एक जैसी होनी चाहिए और खाली जगहें फ़ील्ड का हिस्सा हैं। असली फ़ाइलें अलग-अलग होती हैं। स्क्रिप्ट गलत संख्या वाले रिकॉर्ड को भरने के बजाय अस्वीकार करती है, क्योंकि गायब मान बीच में भी हो सकता है। `strict=True` से गलत कोट वाले इनपुट पर त्रुटि आता है।

**मान।** टेक्स्ट को NFC में सामान्य किया जाता है, जैसा [unicodedata पेज](https://docs.python.org/3/library/unicodedata.html) में बताया गया है, और whitespace की लड़ियाँ, फ़ील्ड के अंदर के लाइन ब्रेक समेत, एक खाली जगह बन जाती हैं। अगर आपके पास ऐसे notes हैं जहाँ लाइन ब्रेक मायने रखते हैं, तो `tidy` बदलें। रक़म के लिए `Decimal` और सख़्त पैटर्न इस्तेमाल होता है, इसलिए `1,2,3` को 123 पढ़ने के बजाय अस्वीकार किया जाता है, और जब बिंदु हज़ार का विभाजक हो तो `0.500` भी। `1.250` जैसा मान फिर भी आपकी `decimal_mark` सेटिंग के अनुसार चलता है, इसलिए वह सेटिंग सही होनी चाहिए।

**डुप्लिकेट।** पंक्तियाँ तभी डुप्लिकेट हैं जब हर साफ़ किया गया कॉलम मेल खाए। एक जैसे मानों वाली दो असली खरीद भी मिल जाएँगी, इसलिए हो सके तो एक्सपोर्ट में ऑर्डर ID रखें।

**फ़ॉर्मूले।** `=SUM(A1:A9)` जैसा सेल स्प्रेडशीट चला सकती है। [OWASP का CSV injection पेज](https://community.owasp.org/attacks/CSV_Injection) जोखिम वाले पहले अक्षरों की सूची देता है। स्क्रिप्ट आगे एक एपॉस्ट्रॉफ़ी जोड़ती है, पर OWASP चेताता है कि सहेजकर दोबारा खोलने पर Excel ऐसी सुरक्षा हटा सकता है, और कोई एक तरीक़ा हर प्रोग्राम के लिए ठीक नहीं। अजनबियों की फ़ाइलों को अविश्वसनीय मानें।

## चरण 5: अपनी फ़ाइल पर चलाएँ

`RAW` सैंपल की जगह `open("orders.csv", "rb").read()` रखें, `RULES` बदलें, आख़िरी `assert` हटाएँ, जो सिर्फ़ सैंपल की गिनती से मेल खाता है, और नतीजा लिखें:

```text
with open("orders_clean.csv", "w", newline="", encoding="utf-8-sig") as f:
    f.write(to_csv(header, good))
```

फिर मिलान करें। रिकॉर्ड गिनें, स्रोत सिस्टम से पता किसी कुल योग की तुलना करें, और दस रैंडम साफ़ पंक्तियाँ मूल के बगल में खोलकर देखें। हर अस्वीकृत रिकॉर्ड पढ़ें। अगर कई का कारण एक ही है, तो कोई नियम छूटा है; उसे जोड़ें और पूरी फ़ाइल दोबारा चलाएँ। आउटपुट को हाथ से एडिट न करें।

## गहराई में: बड़ी फ़ाइलें और बार-बार चलाना

यह संस्करण पूरी फ़ाइल मेमरी में रखता है, जो मामूली आकार के एक्सपोर्ट के लिए ठीक है। बड़ी फ़ाइलों के लिए रिकॉर्ड-दर-रिकॉर्ड पढ़ें-लिखें और डुप्लिकेट पहचानने के लिए सिर्फ़ keys का set रखें। pandas जैसी लाइब्रेरी ज़्यादा औज़ार देती हैं, पर बदले में एक डिपेंडेंसी और टाइप का अंदाज़ा आता है जिसे आपको नियंत्रित करना पड़ता है।

नियम और एक छोटी टेस्ट फ़ाइल स्क्रिप्ट के साथ रखें। जब कोई नई तरह की गड़बड़ी दिखे, पहले टेस्ट फ़ाइल में एक पंक्ति जोड़ें, फिर नियम बदलें। अगर काम स्प्रेडशीट में है और समस्या import की नहीं बल्कि फ़ॉर्मूले की है, तो [Excel के लिए AI](@guide:ai-for-excel) वाली हमारी गाइड देखें। AI के सुझाए नियम पूरे आत्मविश्वास से गलत हो सकते हैं, जैसे दूसरे [हैलुसिनेशन](@guide:hallucination); [fact-check चेकलिस्ट](@res:hallucination) एक काम की आदत है।

## अक्सर पूछे जाने वाले सवाल

### क्या मैं CSV सीधे किसी AI टूल में अपलोड करके साफ़ करने को कह सकता हूँ?

बहुत छोटी, गैर-संवेदनशील फ़ाइल के लिए आप कोशिश कर सकते हैं, पर आपको हर पंक्ति जाँचनी होगी। स्क्रिप्ट से बदलाव जाँचे और दोहराए जा सकते हैं।

### खराब पंक्तियाँ अपने-आप क्यों न हटा दें?

अस्वीकृत पंक्ति टाइपो वाला असली ऑर्डर हो सकती है। उसे कारण के साथ रखें ताकि कोई स्रोत पर ही ठीक कर सके।

### मिले-जुले फ़ॉर्मैट वाली तारीख़ें कैसे साफ़ करूँ?

जिन फ़ॉर्मैट के बारे में आपको पता है कि स्रोत बनाता है, उन्हें क्रम से लिखें। एक ही पैटर्न के लिए दिन-पहले और महीना-पहले दोनों कभी न जोड़ें: अस्पष्ट मान उसी से पढ़े जाएँगे जो पहले आता है।

### क्या स्क्रिप्ट मेरी मूल फ़ाइल बदलती है?

नहीं। सैंपल एक स्ट्रिंग से बाइट पढ़ता है, और फ़ाइल वाला संस्करण इनपुट को सिर्फ़ पढ़ता है। किसी अलग फ़ाइल नाम में लिखें।
