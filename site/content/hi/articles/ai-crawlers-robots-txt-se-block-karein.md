---
id: ai-crawlers
title: robots.txt से AI क्रॉलर ब्लॉक करें, AI सर्च चालू रखें
description: कौन-से AI बॉट ट्रेनिंग करते हैं और कौन-से सर्च, कॉपी करने लायक robots.txt और एक Python जाँच, क्योंकि मानक लाइब्रेरी का जवाब वर्ज़न से बदल सकता है।
order: 201
category: workflows
tags: robots.txt|AI क्रॉलर|SEO
tagkeys: robots-txt|ai-crawlers|seo
flow: अपना लक्ष्य चुनें>बॉट के नाम देखें>robots.txt लिखें>जाँच चलाएँ>सर्वर लॉग पढ़ें
glance: ट्रेनिंग=GPTBot, ClaudeBot|सर्च=OAI-SearchBot, Claude-SearchBot|यह नहीं है=सुरक्षा की दीवार
anchors: AI क्रॉलर ब्लॉक करें|AI बॉट के लिए robots.txt|GPTBot ब्लॉक करें|llms.txt क्या है
sources: OpenAI: क्रॉलर का परिचय|https://developers.openai.com/api/docs/bots;;Anthropic: वेब क्रॉलिंग और उसे ब्लॉक करने का तरीक़ा|https://support.claude.com/en/articles/8896518-does-anthropic-crawl-data-from-the-web-and-how-can-site-owners-block-the-crawler;;Google: सामान्य क्रॉलर|https://developers.google.com/search/docs/crawling-indexing/google-common-crawlers;;Perplexity: क्रॉलर|https://docs.perplexity.ai/guides/bots;;RFC 9309: Robots Exclusion Protocol|https://www.rfc-editor.org/rfc/rfc9309;;Python: urllib.robotparser|https://docs.python.org/3/library/urllib.robotparser.html;;Google: AI फ़ीचर और आपकी वेबसाइट|https://developers.google.com/search/docs/appearance/ai-features;;llms.txt प्रस्ताव|https://llmstxt.org/
related: safety, mcp, tokens
level: शुरुआती
value: ट्रेनिंग बॉट और सर्च बॉट को अलग करने वाला robots.txt, चलाने लायक RFC 9309 मैचर, और एक मापा हुआ नतीजा कि Python 3.9.6 और 3.15.2 एक ही फ़ाइल को अलग तरह पढ़ते हैं।
format: mini-project
opening: question
date: 2026-12-10
publish_at: 2026-12-10T04:00
verified: 2026-12-05
code_test: run
approved: 2026-12-05 owner standing rule 2026-12-04: web articles publish when QA passes; translation reviewed by a separate AI agent (owner decision 2026-12-05 relayed by coordinating session: no native review)
---

आप अपना लेखन AI ट्रेनिंग डेटा से बाहर कैसे रखें, और फिर भी ChatGPT या Claude से पूछे जाने पर आपका हवाला दिया जाए? छोटा जवाब: `robots.txt` में **ट्रेनिंग बॉट को ब्लॉक करें** (`GPTBot`, `ClaudeBot`, `Google-Extended` टोकन) और **सर्च बॉट को न छेड़ें** (`OAI-SearchBot`, `Claude-SearchBot`, `PerplexityBot`)। यह फ़ाइल अपने डोमेन के रूट में रखें:

```text
# Training crawlers: blocked
User-agent: GPTBot
User-agent: ClaudeBot
User-agent: Google-Extended
Disallow: /

# Everyone else, including AI search bots
User-agent: *
Disallow: /private/

Sitemap: https://example.com/sitemap.xml
```

`/private/` और साइटमैप का पता अपने हिसाब से बदलें। अगर आपको फ़ॉर्म पसंद है, तो हमारा [robots.txt और llms.txt जनरेटर](/hi/apps/llms-txt-robots-generator/) इस्तेमाल करें।

## हर बॉट क्या करता है

यह तालिका हर कंपनी के अपने दस्तावेज़ का सार है, जिन्हें 2026-12-05 को पढ़ा गया। नाम और नीतियाँ बदलती रहती हैं, इसलिए लाइव फ़ाइल बदलने से पहले स्रोत खोलकर देखें।

| robots.txt में नाम | कंपनी | दस्तावेज़ में बताया उद्देश्य | टिप्पणी |
| --- | --- | --- | --- |
| `GPTBot` | [OpenAI](https://developers.openai.com/api/docs/bots) | ऐसी सामग्री जिसका उपयोग ट्रेनिंग में हो सकता है | सर्च बॉट से अलग सेट होता है |
| `OAI-SearchBot` | OpenAI | ChatGPT सर्च में पेज दिखाना | बाहर रहने पर आप सर्च जवाबों से हट जाते हैं; नेविगेशनल लिंक फिर भी रह सकते हैं |
| `ChatGPT-User` | OpenAI | उपयोगकर्ता के कहने पर पेज लाना | robots.txt "may not apply" (लागू न भी हो) |
| `ClaudeBot` | [Anthropic](https://support.claude.com/en/articles/8896518-does-anthropic-crawl-data-from-the-web-and-how-can-site-owners-block-the-crawler) | ऐसी सामग्री जो ट्रेनिंग में योगदान दे सकती है | `Crawl-delay` समर्थित है |
| `Claude-SearchBot` | Anthropic | सर्च नतीजे बेहतर करना | ब्लॉक करने से दृश्यता घट सकती है |
| `Claude-User` | Anthropic | उपयोगकर्ता को जवाब देने के लिए पेज लाना | ब्लॉक करने से वह रिट्रीवल रुक जाता है |
| `Google-Extended` | [Google](https://developers.google.com/search/docs/crawling-indexing/google-common-crawlers) | भविष्य के Gemini मॉडलों की ट्रेनिंग और [Gemini उत्पादों में ग्राउंडिंग](https://developers.google.com/crawling/docs/google-extended); Google Search पर कोई असर नहीं | अलग HTTP user agent नहीं है; ब्लॉक करने से वहाँ आप स्रोत के रूप में हट सकते हैं |
| `PerplexityBot` | [Perplexity](https://docs.perplexity.ai/guides/bots) | Perplexity के सर्च नतीजे | कंपनी के अनुसार फ़ाउंडेशन मॉडल की ट्रेनिंग में उपयोग नहीं होता |
| `Perplexity-User` | Perplexity | उपयोगकर्ता के कहने पर पेज लाना | कंपनी के अनुसार आम तौर पर robots.txt को अनदेखा करता है |

उपयोगकर्ता से शुरू होने वाली पंक्तियाँ सीमा दिखाती हैं: robots.txt यह गारंटी नहीं देता कि कोई मशीन कभी आपका पेज नहीं पढ़ेगी।

## तीन काम जो robots.txt नहीं कर सकता

- **यह सुरक्षा नहीं है।** [RFC 9309](https://www.rfc-editor.org/rfc/rfc9309) कहता है कि ये नियम किसी तरह का एक्सेस ऑथराइज़ेशन नहीं हैं। निजी सामग्री लॉगिन के पीछे रखें।
- **यह पेजों को Google से नहीं हटाता।** [Google](https://developers.google.com/search/docs/crawling-indexing/robots/intro) कहता है कि अगर दूसरे लोग लिंक करें, तो ब्लॉक किया गया URL भी इंडेक्स हो सकता है। इसके लिए `noindex` या पासवर्ड लगाएँ।
- **यह पहले से इकट्ठा डेटा वापस नहीं लाता।** Anthropic के अनुसार `ClaudeBot` को ब्लॉक करना यह संकेत है कि **आगे की** सामग्री को ट्रेनिंग डेटासेट से बाहर रखा जाए।

## नियमों के क्रम का जाल

RFC 9309 कहता है कि **सबसे लंबा मेल खाने वाला नियम** जीतता है, और जब `Allow` और `Disallow` बराबर हों तो `Allow` का उपयोग होना चाहिए। बहुत लोग मान लेते हैं कि पहली पंक्ति जीतती है।

हमने एक फ़ाइल [Python मानक लाइब्रेरी](https://docs.python.org/3/library/urllib.robotparser.html) के `urllib.robotparser` से चलाई। उसमें `Disallow: /private/`, `Allow: /private/press/` से पहले लिखा है:

| Python | क्या सर्च बॉट `/private/press/a` पढ़ सकता है? |
| --- | --- |
| 3.9.6 | नहीं (पहले वाला नियम जीतता है) |
| 3.15.2 | हाँ (सबसे लंबा मेल) |

हमने केवल इन दो वर्ज़न को, macOS पर परखा। व्यावहारिक बात: किसी चेकर पर तब तक भरोसा न करें जब तक पता न हो कि वह नियम कैसे मिलाता है। दोनों तरह की पढ़त में सुरक्षित रहने के लिए, छोटे दायरे वाली `Allow` पंक्ति को चौड़े `Disallow` से **पहले** रखें।

## पाँच मिनट में अपनी फ़ाइल जाँचें

नीचे की स्क्रिप्ट केवल मानक लाइब्रेरी इस्तेमाल करती है। `ROBOTS` की जगह अपनी फ़ाइल डालें और `python3 check_robots.py` चलाएँ। `rfc` कॉलम RFC 9309 से लिखा हमारा छोटा मैचर है (`*` और `$` के लिए काफ़ी)। `stdlib` कॉलम वही है जो आपका Python जवाब देता है।

```python
import re
from urllib import robotparser

ROBOTS = """\
User-agent: GPTBot
Disallow: /

User-agent: OAI-SearchBot
User-agent: Claude-SearchBot
User-agent: *
Disallow: /private/
Allow: /private/press/
"""

def groups(text):
    out, agents, rules = [], [], []
    for line in text.splitlines():
        line = line.split("#")[0].strip()
        if ":" not in line:
            continue
        key, value = [x.strip() for x in line.split(":", 1)]
        key = key.lower()
        if key == "user-agent":
            if rules:
                out.append((agents, rules))
                agents, rules = [], []
            agents.append(value.lower())
        elif key in ("allow", "disallow"):
            rules.append((key, value))
    out.append((agents, rules))
    return out

def allowed(text, bot, path):
    g = groups(text)
    rules = [r for a, rs in g if bot.lower() in a for r in rs]
    if not any(bot.lower() in a for a, _ in g):
        rules = [r for a, rs in g if "*" in a for r in rs]
    best = (0, True)
    for kind, pattern in rules:
        if not pattern:
            continue
        regex = re.escape(pattern).replace(r"\*", ".*").replace(r"\$", "$")
        if re.match(regex, path):
            best = max(best, (len(pattern), kind == "allow"))
    return best[1]

def stdlib(text, bot, path):
    p = robotparser.RobotFileParser()
    p.parse(text.splitlines())
    return p.can_fetch(bot, "https://example.com" + path)

for bot in ["GPTBot", "OAI-SearchBot", "Claude-SearchBot", "ClaudeBot", "PerplexityBot"]:
    for path in ["/guide/", "/private/a", "/private/press/a"]:
        print(f"{bot:17} {path:17} rfc={allowed(ROBOTS, bot, path)!s:5} stdlib={stdlib(ROBOTS, bot, path)}")

```

नमूना फ़ाइल के साथ क्या देखें (आपके मान आपके अपने नियमों पर निर्भर हैं): `GPTBot` हर पाथ के लिए `False` होना चाहिए, और `OAI-SearchBot` `/guide/` के लिए `True`। अगर दोनों कॉलम अलग हों, तो आपकी फ़ाइल का मतलब पढ़ने वाले पर निर्भर है, इसलिए पंक्तियों का क्रम बदलें।

एक आसान ग़लती: जब किसी बॉट का अपना समूह होता है, तो वह **केवल** उसी समूह को मानता है और `*` के नियम नहीं जोड़ता। ऊपर के नमूने में `GPTBot` हर जगह ब्लॉक है, इसलिए कुछ नहीं छूटता। अगर आप सिर्फ़ `Crawl-delay` जोड़ने के लिए समूह बनाते हैं, तो अपनी `Disallow` पंक्तियाँ उसमें भी कॉपी करें।

## क्या आपको llms.txt चाहिए?

[llms.txt](https://llmstxt.org/) सितंबर 2024 में प्रकाशित एक **प्रस्ताव** है: एक Markdown फ़ाइल, आम तौर पर साइट के रूट में, जिसमें H1 शीर्षक अनिवार्य है, फिर वैकल्पिक सारांश और लिंक सूचियाँ। यह कुछ भी ब्लॉक नहीं करती।

Google Search के लिए [आधिकारिक दस्तावेज़](https://developers.google.com/search/docs/appearance/ai-features) कहता है कि इन फ़ाइलों का उपयोग नहीं होता और ये रैंकिंग को न मदद करती हैं, न नुकसान। इसे उन टूल्स के लिए अतिरिक्त चीज़ मानें जो इसे पढ़ना चुनते हैं, SEO की तरकीब नहीं।

## गहराई में

डिप्लॉय के बाद `https://example.com/robots.txt` (अपने डोमेन के साथ) खोलें और पक्का करें कि सर्वर सही टेक्स्ट लौटाता है। RFC 9309 के तहत क्रॉलर को 24 घंटे से ज़्यादा कैश की हुई कॉपी इस्तेमाल नहीं करनी चाहिए, जब तक फ़ाइल पहुँच से बाहर न हो। OpenAI बताता है कि सर्च से जुड़े बदलाव में लगभग 24 घंटे लगते हैं।

फिर अपने सर्वर लॉग पढ़ें। user-agent स्ट्रिंग नक़ली हो सकती है, इसलिए अगर आप फ़ायरवॉल पर फ़िल्टर करते हैं, तो कंपनी की प्रकाशित IP सूचियों से मिलान करें (OpenAI और Perplexity प्रकाशित करते हैं)। Anthropic के अनुसार IP ब्लॉक करने से आपका opt-out भरोसेमंद ढंग से बना रहे, यह ज़रूरी नहीं।

आगे पढ़ें: [AI का सुरक्षित इस्तेमाल](@guide:safety), [टोकन क्या हैं](@guide:tokens), [MCP क्या है](@guide:mcp), [AI निजता सेटिंग](@guide:ai-privacy-checklist) और [AI हैलुसिनेशन](@guide:hallucination)।

→ [AI एजेंट क्या है? क्या आपको सच में चाहिए: फ़ैसले का पेड़](@guide:agents)

## अक्सर पूछे जाने वाले सवाल

### क्या GPTBot ब्लॉक करने से मेरा ChatGPT ट्रैफ़िक जाएगा?

OpenAI के दस्तावेज़ में `GPTBot` और `OAI-SearchBot` अलग-अलग सेटिंग हैं। पहले को ब्लॉक करना और दूसरे को अनुमति देना एक मान्य सेटअप है।

### क्या Google-Extended ब्लॉक करने से Google रैंकिंग घटती है?

Google `Google-Extended` को एक कंट्रोल टोकन बताता है, जो Search चलाने वाले `Googlebot` से अलग है। Google पर बने रहना है तो `Googlebot` को ब्लॉक न करें।

### अगर मैं हर AI बॉट ब्लॉक करना चाहूँ तो?

तालिका में केवल OpenAI, Anthropic, Google और Perplexity हैं। इन नामों को `Disallow: /` वाले समूह में जोड़ें, साथ में लॉग में मिले दूसरे नाम भी; robots.txt हर AI बॉट के ब्लॉक होने की गारंटी नहीं दे सकता। बदले में आप AI सर्च में हवाले खोते हैं, और उपयोगकर्ता से शुरू हुए फ़ेच फिर भी हो सकते हैं।

### फ़ाइल को कितनी बार दोबारा देखूँ?

हर कुछ महीनों में। कंपनियाँ नए बॉट नाम जोड़ सकती हैं, और जो नाम आपने नहीं लिखा वह `*` समूह में आता है।
