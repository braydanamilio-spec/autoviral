# Hindi glossary and style rules (aistepguide.com)

Built 2026-12-08 from the real Hindi text, not from a wish list.

**Corpus:** `site/content/hi/articles/*.md` (85), `pages/*.md` (12), `resources/*.md` (10). Body prose is what `scripts/article_qa.py lang hi` lints: fenced code, inline code, URLs and link targets stripped, link *text* kept (link text carries many Latin-script leftovers, because it repeats English source or guide titles). Front matter is only checked for English sentences. Counts are raw regex matches ("hits, files") computed with Python on that prose over all 107 files; rerun before relying on an exact number. Hindi UI strings live in `site/strings.hi.json` (there is no `site/apps/i18n/hi.json`). File names and slugs are romanized Hinglish (`tokens-kya-hai-ai`, `ai-agent-ka-kharch`); the article text itself is Devanagari, so slugs stay as they are and nothing in prose is romanized.

How to use: write the **Preferred** form. A **Discouraged** variant is a QA warning. Product UI labels, plan names (Free, Plus, Pro), API parameter names, model and product names (ChatGPT, Claude, Gemini, Ollama, n8n, NotebookLM, GitHub) and source titles stay as the vendor writes them, in Latin script. Script rule in one line: **everyday AI vocabulary in Devanagari (टोकन, प्रॉम्प्ट, एजेंट, कॉन्टेक्स्ट विंडो, हैलुसिनेशन, वर्कफ़्लो, चेकलिस्ट), acronyms and multi-word feature names in Latin (AI, LLM, RAG, MCP, API, JSON, prompt caching, prompt injection, function calling, fine-tuning, embedding, rate limit, API key)**. Loanwords take no English plural: एक टोकन, दो टोकन, कई एजेंट (the oblique plural -ों exists only for मॉडलों and is fine). Gender: loanwords for programs and tools are **masculine** (API देता है, स्क्रिप्ट चलाता है, ऐप, टूल, मॉडल, एजेंट, RAG); फ़ाइल, विंडो, सेटिंग, चेकलिस्ट, कैशिंग are feminine as in standard Hindi.

---

## 1. Terms

| # | Concept | Preferred | Discouraged / forbidden (count) | Count of preferred | Example |
|---|---|---|---|---|---|
| 1 | token | **टोकन** (Devanagari) | token/tokens in Latin (55 hits in 17 files, mostly link text, a billing table and the rate-limit article), टोकन्स, टोकनों (0) | टोकन 195 in 29 files | टोकन टेक्स्ट का वह छोटा टुकड़ा है जिसे मॉडल पढ़ता और लिखता है। |
| 2 | prompt | **प्रॉम्प्ट** (with ॉ) | prompt in Latin outside compounds (about 118 hits in 43 files, many in link text), प्रोम्प्ट, प्रॉम्प्ट्स (0) | प्रॉम्प्ट 351 in 65 files | अच्छा प्रॉम्प्ट कैसे लिखें |
| 3 | system prompt | **सिस्टम प्रॉम्प्ट** | system prompt in Latin (10), सिस्टम निर्देश (3), सिस्टम संदेश (0) | सिस्टम प्रॉम्प्ट 13 in 5 files | नियम सिस्टम प्रॉम्प्ट में रखें, हर संदेश में नहीं। |
| 4 | agent | **एजेंट**; **AI एजेंट** | agent in Latin (65 hits, 21 files, e.g. "AI Agent का खर्च"), एजेन्ट, एजेंट्स (0); "user agent" stays Latin | एजेंट 109 in 20 files | AI एजेंट क्या है? |
| 5 | context window | **कॉन्टेक्स्ट विंडो** | context window in Latin (22 hits, 16 files), संदर्भ विंडो, कंटेक्स्ट विंडो (0) | 35 in 23 files | कॉन्टेक्स्ट विंडो की दिक़्क़तें: AI भूलता क्यों है |
| 6 | hallucination | **हैलुसिनेशन** (first mention may add the Latin word in brackets); **मनगढ़ंत जवाब** in plain prose | hallucination in Latin (22 hits, 12 files), हेलुसिनेशन, हैल्युसिनेशन (0) | हैलुसिनेशन 43 in 29 files | AI हैलुसिनेशन: 7 आम ग़लतियाँ और उनके हल |
| 7 | LLM, RAG, MCP, API, JSON | **Latin acronyms** (LLM 44, RAG 55, API 173); expansion once: "लार्ज लैंग्वेज मॉडल" | एलएलएम, रैग, एमसीपी, एपीआई, जेसन (0) | API 173 in 39 files | LLM क्या है? लार्ज लैंग्वेज मॉडल आसान भाषा में |
| 8 | workflow | **वर्कफ़्लो** (with nukta) | workflow in Latin (21 hits, 15 files), वर्कफ्लो (0) | वर्कफ़्लो 92 in 27 files | मुफ़्त AI वर्कफ़्लो चेकलिस्ट |
| 9 | prompt caching / caching | **prompt caching** (feature name, Latin); **कैश**, **कैशिंग** as a plain noun | प्रॉम्प्ट कैशिंग (5 hits in 5 files) tolerated, कैसिंग (0) | prompt caching 15 vs प्रॉम्प्ट कैशिंग 5; कैशिंग 32, कैश 60 | prompt caching एक समान शुरुआत को दोबारा इस्तेमाल करने देती है। |
| 10 | prompt injection | **prompt injection** (Latin) | प्रॉम्प्ट इंजेक्शन (11 hits in 4 files) tolerated | prompt injection 23 in 19 files | Prompt Injection क्या है और इसे कैसे सीमित करें |
| 11 | prompt engineering | **prompt engineering** (Latin) | प्रॉम्प्ट इंजीनियरिंग (2) tolerated | 23 in 19 files | prompt engineering गाइड |
| 12 | function calling | **function calling** (Latin) | फ़ंक्शन कॉलिंग (0) | 6 in 3 files | function calling में मॉडल टूल चलाने को कहता है। |
| 13 | fine-tuning | **fine-tuning** (Latin) | फ़ाइन-ट्यूनिंग (7 hits, 1 file) | Latin 7 in 3 files | RAG और fine-tuning में क्या फ़र्क़ है? |
| 14 | embedding | **embedding** (Latin) | एम्बेडिंग, एंबेडिंग (10 hits, 3 files) | Latin 36 in 4 files | Embedding क्या है? |
| 15 | chunk | **टुकड़ा**, **टुकड़े** in prose; **चंक / चंकिंग** only in RAG pipeline terms | chunk in Latin (1) | टुकड़ 73 in 19 files; चंक 11 in 3 | 20 टुकड़ों में बाँटा गया दस्तावेज़ |
| 16 | rate limit | **rate limit** (Latin, API term); plain prose **उपयोग-सीमा** | रेट लिमिट, दर सीमा (4 hits in 2 files) | rate limit 10 in 7 files | API 429 Rate Limit: Python में Backoff के साथ Retry |
| 17 | retry / backoff | **retry**, **backoff** (Latin, code terms); **दोबारा कोशिश** in plain prose | रिट्राई, बैकऑफ़ (0) | retry 29, backoff 6 | विफलता पर दोबारा कोशिश करें, इंतज़ार बढ़ाते हुए। |
| 18 | checklist | **चेकलिस्ट** (one word) | checklist in Latin (5), चेक-लिस्ट, चेक लिस्ट (0) | चेकलिस्ट 87 in 63 files | मुफ़्त चेकलिस्ट |
| 19 | cheat sheet | **चीट-शीट** (hyphen) | cheat sheet in Latin (6), चीट शीट, चीटशीट (4 hits in 3 files) | चीट-शीट 11 in 10 files | टोकन चीट-शीट (प्रिंट करने योग्य) |
| 20 | API key | **API key** (Latin) | API कुंजी (1), एपीआई की (0) | API key 40 in 15 files | API key सुरक्षित कैसे रखें |
| 21 | tool | **टूल** (टूल्स also used, 42 in 32 files, mostly in titles) | उपकरण (0); औज़ार (11 hits, 10 files) tolerated in prose | टूल 671 in 99 files | AI टूल इस्तेमाल करने वालों के लिए |
| 22 | free (adj.) | **मुफ़्त** | फ़्री, फ्री (20 hits in 7 files, mostly one article: फ़्री टियर, फ़्री प्लान), मुफ्त without nukta (0), निःशुल्क (0) | मुफ़्त 235 in 64 files | मुफ़्त AI टूल |
| 23 | free plan / tier | **मुफ़्त प्लान**, **मुफ़्त टियर** | फ़्री प्लान, फ़्री टियर (9 hits in 2 files) | मुफ़्त प्लान 18 in 8 files | क्या कोडिंग के लिए मुफ़्त प्लान काफ़ी हैं? |
| 24 | request | **अनुरोध** | रिक्वेस्ट (10 hits, 2 files) | अनुरोध 109 in 39 files | अनुरोध प्रति मिनट गिने जाते हैं। |
| 25 | input / output | **इनपुट** / **आउटपुट** | निवेश for input (6, tolerated), Latin input/output outside table headers | इनपुट 119, आउटपुट 158 | इनपुट टोकन और आउटपुट टोकन |
| 26 | price / cost | **कीमत** or **क़ीमत** (51 / 41), **दाम**, **लागत**, **ख़र्च** | none flagged (see nukta, section 3) | कीमत 92 in 35 files, लागत 52 | आउटपुट की कीमत अलग होती है। |
| 27 | privacy | **गोपनीयता** (confidentiality, policy), **निजता** (personal privacy) | प्राइवेसी (12 hits in 6 files) and Latin privacy (35 hits) tolerated in "privacy settings" | गोपनीयता 36, निजता 34 | गोपनीयता नीति |
| 28 | email | **ईमेल** | ई-मेल (0); Latin email in prose (4) | ईमेल 81 in 30 files | कठिन ईमेल लिखें |
| 29 | video | **वीडियो** | वीडिओ, विडियो (0) | वीडियो 161 in 30 files | वीडियो कंप्रेस करें |
| 30 | app | **ऐप** | ऐप्लिकेशन 3, एप्लिकेशन 6 (9 hits in 6 files), एप (0) | ऐप 177 in 41 files | आपके फ़ोन पर AI ऐप |
| 31 | file / phone / settings | **फ़ाइल**, **फ़ोन**, **सेटिंग** (nukta on फ़) | फाइल, फोन (0) | फ़ाइल 539, फ़ोन 66, सेटिंग 117 | फ़ाइल सुरक्षित रखें |
| 32 | computer / laptop | **कंप्यूटर**, **लैपटॉप** | none | कंप्यूटर 40, लैपटॉप 7 | अपने कंप्यूटर पर चलाएँ |
| 33 | offline / screenshot / backup | **ऑफ़लाइन** (13), **स्क्रीनशॉट** (9), **बैकअप** (7) | Latin offline 3, screenshot 7, backup 2 | see counts | ऑफ़लाइन चलने वाला मॉडल |
| 34 | open source / self-host | **ओपन-सोर्स**; Latin allowed in compounds | open source in Latin (5) tolerated | ओपन सोर्स 3 | ओपन-सोर्स मॉडल |
| 35 | chatbot / bot | **चैटबॉट**, **बॉट** | Latin chatbot (6), bot (5, one article) | चैटबॉट 26, बॉट 51 | दुकान के लिए FAQ चैटबॉट |
| 36 | webhook | **webhook** (Latin, code term) | वेबहुक (1) | Latin 13 in 4 files | Webhook क्या है? |
| 37 | script | **स्क्रिप्ट** (masculine) | Latin script in prose (79 hits in 21 files) tolerated in code context | स्क्रिप्ट 104 in 46 files | AI स्क्रिप्ट चलाने के लिए |
| 38 | step | **चरण** | स्टेप (31 hits, 1 file), कदम (78) as "move/stride" is fine | चरण 164 in 47 files | चरण 1: मूल फ़ाइल सुरक्षित करें |
| 39 | error / fail | **त्रुटि**, **विफल** | एरर (7 hits in 5 files); फ़ेल (31 hits, 10 files) tolerated in test tables | त्रुटि 44, विफल 80 | विफलता के बाद दोबारा कोशिश |
| 40 | document | **दस्तावेज़** | डॉक्यूमेंट (16 hits, 10 files, mostly डॉक्यूमेंटेशन, tolerated), डॉक्स (11 in 3 files) | दस्तावेज़ 274 in 78 files | आधिकारिक दस्तावेज़ देखें |
| 41 | level (front matter) | **शुरुआती**, **मध्यम** | Beginner, Intermediate, मध्यवर्ती (1) | शुरुआती 56, मध्यम 17 (level field) | level: शुरुआती |
| 42 | Hindi (language name) | **हिन्दी** (as in strings.hi.json `label`) | हिंदी (2 hits in 2 files; one is a title "n8n ट्यूटोरियल हिंदी में") | हिन्दी 12 in 6 files | हिन्दी में मुफ़्त AI गाइड |
| 43 | page names | **गोपनीयता नीति**, **उपयोग की शर्तें**, **एफ़िलिएट प्रकटीकरण**, **संपर्क** (as in strings) | none | गोपनीयता नीति 19 in 9 files | हमारी गोपनीयता नीति देखें। |
| 44 | brand | **AI Step Guide**, **AI Step by Step** in Latin | transliteration (0) | | AI Step Guide के बारे में |

## 2. Calques and stiff phrasing found

The Hindi is generally natural and polite (आप throughout). Problems are English leftovers inside Devanagari sentences, label drift and nukta spelling drift.

| Found (count) | Where | Better |
|---|---|---|
| Latin verb stem + करें/करना (201 hits in 46 files), e.g. "normalize करें" 12, "commit करें" 8, "install करें" 8, "upload करें" 7, "download करें" 7, "crop करें" 6, "generate करें" 6, "revoke करें" 6, "parse करें" 5 | most technical articles, glossary, script-ko-schedule | where a Devanagari verb noun exists use it: अपलोड करें, डाउनलोड करें, इंस्टॉल करें; otherwise keep the Latin stem only for code verbs (commit, parse, normalize) |
| Latin core term inside link text: "[tokens क्या हैं]", "[hallucination गाइड]", "[agent डिज़ाइन चेकलिस्ट]", "[context window]" | 20+ articles | the link text should read as Hindi: [टोकन क्या हैं], [हैलुसिनेशन गाइड], [एजेंट डिज़ाइन चेकलिस्ट] |
| Title code-switching: "AI Agent का खर्च", "Embedding क्या है?", "Free Text to Speech", "Free AI Image Generator", "Horizontal वीडियो को मुफ़्त में Vertical 9:16 बनाएँ" next to "AI एजेंट क्या है?" | 8 titles | Devanagari for the everyday word: AI एजेंट का ख़र्च, मुफ़्त टेक्स्ट-टू-स्पीच, मुफ़्त AI इमेज जनरेटर, क्षैतिज वीडियो |
| Bold step labels drift: **हल।** 14 / **हल:** 24 / **सुधार।** 12; **क्यों:** 19 / **क्यों।** 8; **क्या होता है:** 24 / **क्या होता है।** 8; **सबूत:** 12 / **प्रमाण।** 6; **सच:** 6 / **सच क्या है।** 6 / **असलियत:** 6; **पक्का कैसे करें।** 8 / **पुष्टि करें।** 6 / **कैसे पुष्टि करें।** 5 | about 25 articles | colon inside the bold: **हल:**, **क्यों:**, **क्या होता है:**, **सबूत:**, **सच:**, **पक्का कैसे करें:** |
| "When this does not apply" has five spellings: **यह सलाह कब लागू नहीं होती।** 22, **यह कब लागू नहीं होता।** 7, **कब यह लागू नहीं होता।** 3, **यह सलाह कब लागू नहीं होती:** 4, plus headings "यह कब लागू नहीं होता" 4 and "यह सलाह कब लागू नहीं होती" 2 | 18+ places | one full-sentence label with danda: **यह सलाह कब लागू नहीं होती।**; heading: यह सलाह कब लागू नहीं होती |
| Sources block: **स्रोत (2026-12-02 को जाँचे गए)** bold line 10 and as heading 2, while the UI string is "स्रोत और आगे पढ़ने के लिए" and "अंतिम बार जाँचा गया" | 12 articles | `## स्रोत`, then **अंतिम बार जाँचा गया: 2026-12-02।** |
| FAQ heading: "अक्सर पूछे जाने वाले सवाल" 79 vs "अक्सर पूछे जाने वाले सवाल (FAQ)" 6; strings.hi.json says "...प्रश्न" (0 in articles) | 6 articles + UI string | "अक्सर पूछे जाने वाले सवाल", no (FAQ); align the UI string |
| Closing headings: **मुख्य बातें** 53 vs **याद रखें** 4; "गहराई में" 35 vs "और गहराई में" 4 | 8 articles | मुख्य बातें, गहराई में |
| Nukta drift: क़ीमत 41 / कीमत 51; ख़र्च 15 / खर्च 24; ग़लत 197 / गलत 151; ख़ुद 36 / खुद 121; क़ानून 94 / कानून 36; क़दम 43 / कदम 78; क़रीब 4 / करीब 18; बाक़ी 16 / बाकी 19 | 7-50 files each | not machine-flagged (the split runs through most files). Rule for new text: nukta is mandatory on **ज़ and फ़** (ज़्यादा 279, ज़रूर 180, फ़ाइल 539, 0 deviations); for क़ ख़ ग़ follow the majority per word: कीमत, खर्च, क़ानून, ग़लत, खुद, कदम, करीब, बाकी |
| Currency in three styles: "$2", "$1.29" (10 hits, 1 article), "2 डॉलर" (6, 2 articles), "USD" (2) | ai-agent-ka-kharch, chatgpt-vs-claude-vs-gemini | "2 डॉलर" in prose; USD only as a table column heading |
| Long dates for this site's verification: "5 दिसंबर 2026" (5 hits in 4 files) next to ISO (44 in 32 files) | ai-crawlers-robots-txt, essay-ke-liye-ai, ai-agent-ka-kharch | 2026-12-05 (historic dates keep long form: "25 नवंबर 2024") |
| Indian grouping "1,00,000", "2,00,000" (4 hits in context-window-kya-hai) next to Western "5,000", "15,000" (66 hits in 14 files) | 1 article | 100,000 and 200,000; say "दस लाख" for a million in running prose (9 hits) |
| Percent: "95%" 19 (7 files) next to "99 प्रतिशत" 11 (8 files) | 15 files | digits plus % without a space in tables and numbers (95%); प्रतिशत only without a figure ("कुछ प्रतिशत मामलों में") |
| Level and language-name drift: हिन्दी 12 vs हिंदी 2; ऐप 177 vs ऐप्लिकेशन/एप्लिकेशन 9 | 8 files | हिन्दी, ऐप |
| English `value:` front matter field left in English: 18 of 85 articles (e.g. "Adds a verified token-counting snippet...") | tokens, ai-glossary, others | write the value in Hindi (QA errors on these) |
| Register slips in sample prompts only: "तुम संपादक हो", "योजना बताओ जिन्हें तुम बदलोगे" (तुम 9 hits in 8 files) | role prompts written for the model | acceptable inside a quoted prompt; narration to the reader stays आप |

## 3. Conventions

- **Register:** **आप** everywhere for the reader (आप/आपका/आपके/आपकी 1,500+ forms; तुम and तू only inside quoted role prompts). Imperatives are the polite plural **-एँ/-ें**: समझें, लिखें, जाँचें, देखें (करें 48 files); the longer **-इए/कीजिए** (30 hits in 5 files) is tolerated but not preferred. **हम** for the site. Legal pages (privacy, terms, cookie, disclaimer, copyright, imprint) keep their existing formal "आप ... करें" register with defined terms in quotes ("हम", "साइट").
- **Script for loanwords:** see the one-line rule at the top. Latin stays for: acronyms, API/HTTP vocabulary that readers copy into code (retry, backoff, header, schema, commit), vendor names, feature names that are also article titles (prompt caching, prompt injection, prompt engineering, function calling, fine-tuning, embedding, rate limit, API key, webhook). Devanagari for words an ordinary reader says aloud: टोकन, प्रॉम्प्ट, एजेंट, मॉडल, टूल, कॉन्टेक्स्ट विंडो, हैलुसिनेशन, वर्कफ़्लो, चेकलिस्ट, चीट-शीट, ईमेल, वीडियो, ऐप, ऑफ़लाइन. A Latin term is never followed by a Devanagari inflection with a hyphen: write "RAG का", "API key की", not "RAG-का".
- **Plural and gender:** loanwords do not change in the plural (कई टोकन, तीन एजेंट, दो चेकलिस्ट); the plural marker of the noun is shown by the verb or number. Exception: टूल्स is used in titles and the section "मुफ़्त AI टूल्स" (42 hits); in prose prefer टूल. Masculine for API, script, RAG, ऐप, टूल, मॉडल, एजेंट, प्रॉम्प्ट, टोकन; feminine for फ़ाइल, विंडो, चेकलिस्ट, सेटिंग, कैशिंग (2 deviations found, now flagged).
- **Numerals:** Western digits 0-9 only (0 Devanagari digits). **Thousands:** Western grouping with comma, **5,000 / 100,000**; four-digit numbers may be solid in code and units (96000 Hz). Not the Indian 1,00,000. Say **दस लाख** for a million in running prose (प्रति दस लाख टोकन, 9 hits) and 5,000 शब्द in tables. **Decimal:** point (3.5, 0.75, 130-140, 139 uses); no decimal comma.
- **Percent:** **95%** attached to the figure (19 uses); never "95 %"; प्रतिशत only without a number.
- **Money:** **2 डॉलर** in prose; USD appears only as a column heading ("USD प्रति दस लाख टोकन"); never "$2". Indian rupee amounts, if ever needed: **₹500** (0 uses now).
- **Dates:** ISO **YYYY-MM-DD** (44 uses), also for "अंतिम बार जाँचा गया". Historic or legal dates keep the long form "26 जनवरी 2023" (day, month, year; month names with nukta: फ़रवरी).
- **Units:** space between number and unit: **60 सेकंड, 16 kHz, 10 MB, 1080 x 1920**.
- **Punctuation:** sentence end is the **danda ।** (8,000+ uses), glued to the last word with no space before it, also after a Latin word or number ("RAG।", "2026।"); never "." after Devanagari (0 uses). Questions end with **?**, exclamations with **!** (strings.hi.json "धन्यवाद!"). Colon **:** and comma **,** as in English, attached to the previous word. Ellipsis is three dots only inside code. Use a space between Latin and Devanagari words as in running text; no space inside a Latin phrase's brackets.
- **Quotation marks:** straight double quotes **"..."** for quoted phrases, UI labels and sample prompts (542 uses in 89 files; curly and angle quotes 0, so the QA rule flags them). Single quotes only inside code.
- **Hyphens and dashes:** hyphen in compounds (चीट-शीट, ओपन-सोर्स, फ़ैक्ट-चेक, चरण-दर-चरण, मिनी-प्रोजेक्ट); no em or en dashes in prose (the only 2 are ranges a–z, 0–9 in code explanations); ranges are written "130 से 140" or 130-140.
- **Nukta:** required on ज़, फ़ (ज़्यादा, ज़रूर, फ़ाइल, फ़ोन, अंग्रेज़ी, ज़िम्मेदार); for क़ ख़ ग़ follow the per-word majority in section 2. Chandrabindu in सँभाल (31) and anusvara in संभाल (45) are both accepted. Spelling reform words: ऑ in ऑनलाइन, ऑफ़लाइन, ऑटोमेशन; सबटाइटल, चेकपॉइंट, कॉपीराइट, वेबसाइट as single words.
- **Labels (articles and resources):**
  - Sources section: `## स्रोत`, followed by **अंतिम बार जाँचा गया: YYYY-MM-DD।** (UI string `verified`: "अंतिम बार जाँचा गया"; `sources`: "स्रोत और आगे पढ़ने के लिए"; `updated`: "अपडेट किया गया").
  - Bold step labels with colon inside the bold: **हल:**, **क्यों:**, **क्या होता है:**, **पक्का कैसे करें:**, **सबूत:**, **सच:**, **अपेक्षित नतीजा:** (25), **कब इस्तेमाल करें:**, **संभावित कारण:**.
  - The exception label is a whole sentence ending in danda: **यह सलाह कब लागू नहीं होती।**
  - Myth-fact articles may open each myth with `### भ्रम N: "..."` then **सच:** and **सबूत:**.
- **Recurring headings:** **अक्सर पूछे जाने वाले सवाल** (79 plus 6 with "(FAQ)"), **मुख्य बातें** (53), **गहराई में** (35, may continue ": विषय"), **यह सलाह कब लागू नहीं होती**, **चरण N: ...**, **पड़ाव / माइलस्टोन N: ...** in mini-projects. UI strings for key takeaways, sources and FAQ should reuse these exact words ("अक्सर पूछे जाने वाले सवाल", not "प्रश्न").
- **Title style:** sentence-style, colon after the topic: "AI में टोकन: 6 भ्रम जो आपका पैसा खाते हैं"; AI and product names in Latin, everything else Devanagari. Use "क्या ... है?" for question titles.
- **English inside Hindi prose:** only the Latin terms listed above, vendor and plan names, source titles in link text, quoted UI labels and sample prompts, and code. All front matter text fields (`title`, `description`, `value`, `glance`, `flow`, `tags`, `anchors`) must be Hindi apart from product names; the QA script errors on English sentences there.

## 4. Machine-readable rules for QA

Python `re` syntax, case-sensitive. Inline flags are scoped, `(?m:...)`. Run them on prose only: fenced code, inline code, URLs and link targets stripped. Hits at the time of writing (raw hits in files, rules with 0 are guards against forms not yet in the corpus): checklist/cheat sheet in Latin 11 in 8 files, label families 73 in 6, "does not apply" labels 18, Sources label 12, फ़्री 9 in 2, स्टेप 31 in 1, fine-tuning 7 in 1, $ amounts 10 in 1, Indian grouping 4 in 1, एम्बेडिंग 6 in 2, offline/screenshot/backup not flagged. Articles total 60 warnings.

```json
[
  {"discouraged": "(?<![\\w-])[Cc]heck-?lists?(?![\\w-])|(?<![\\w-])[Cc]heat[- ]?sheets?(?![\\w-])", "preferred": "चेकलिस्ट / चीट-शीट"},
  {"discouraged": "\\bएपीआई\\b|\\bAPI कुंजी\\b|\\bएपीआई की\\b", "preferred": "API key (लैटिन में)"},
  {"discouraged": "रेट[ -]लिमिट|दर[ -]सीमा", "preferred": "rate limit (लैटिन में)"},
  {"discouraged": "सिस्टम निर्देश|सिस्टम इंस्ट्रक्शन|सिस्टम संदेश", "preferred": "सिस्टम प्रॉम्प्ट"},
  {"discouraged": "फ़ाइन[ -]ट्यूनिंग|फाइन[ -]ट्यूनिंग", "preferred": "fine-tuning (लैटिन में)"},
  {"discouraged": "एम्बेडिंग|एंबेडिंग|इम्बेडिंग", "preferred": "embedding (लैटिन में)"},
  {"discouraged": "वेबहुक|वेब-हुक", "preferred": "webhook (लैटिन में)"},
  {"discouraged": "चैटजीपीटी|क्लॉड|जेमिनी|ओलामा|एन8एन", "preferred": "ChatGPT, Claude, Gemini, Ollama, n8n (उत्पाद नाम लैटिन में)"},
  {"discouraged": "प्रॉम्प्ट्स|टोकन्स|एजेंट्स|एजेंटों|टोकनों|प्रॉम्प्टों|मॉडल्स|वर्कफ़्लोज़|चेकलिस्ट्स", "preferred": "बहुवचन में वही रूप: प्रॉम्प्ट, टोकन, एजेंट, मॉडल (मॉडलों केवल विभक्ति के साथ)"},
  {"discouraged": "हिंदी", "preferred": "हिन्दी"},
  {"discouraged": "स्टेप", "preferred": "चरण"},
  {"discouraged": "\\$ ?\\d", "preferred": "2 डॉलर (गद्य में); USD केवल तालिका शीर्षक में"},
  {"discouraged": "\\d{1,2},\\d{2},\\d{3}\\b", "preferred": "पश्चिमी समूहन: 100,000 (भारतीय 1,00,000 नहीं); बोलचाल में दस लाख"},
  {"discouraged": "[\\u0900-\\u097F]\\.(?:\\s|$)", "preferred": "वाक्य का अंत । से, . से नहीं"},
  {"discouraged": "[“”‘’«»]", "preferred": "सीधे उद्धरण चिह्न \"...\""},
  {"discouraged": "\\*\\*(?:हल|सुधार|क्यों|क्या होता है|पुष्टि करें|कैसे पुष्टि करें|प्रमाण|सच क्या है|असलियत)।\\*\\*|\\*\\*(?:पक्का कैसे करें|सच|प्रमाण)।\\*\\*", "preferred": "**हल:** **क्यों:** **क्या होता है:** **पक्का कैसे करें:** **सबूत:** **सच:** (कोलन बोल्ड के भीतर)"},
  {"discouraged": "\\*\\*स्रोत \\(|(?m:^#+ +स्रोत \\()", "preferred": "## स्रोत, फिर **अंतिम बार जाँचा गया: YYYY-MM-DD।**"},
  {"discouraged": "(?m:^#+ +(?:याद रखें|संक्षेप में|निष्कर्ष|सारांश)\\s*$)", "preferred": "## मुख्य बातें"},
  {"discouraged": "(?<![\\u0900-\\u097F\\w])(?:API|स्क्रिप्ट|script|ऐप|टूल|मॉडल|एजेंट|RAG) (?:\\S+ )?(?:करती|देती|चलती|भेजती|पाती|चलाती|लौटाती)(?![\\u0900-\\u097F])", "preferred": "पुल्लिंग क्रिया: API देता है, स्क्रिप्ट चलाता है"},
  {"discouraged": "[०-९]", "preferred": "पश्चिमी अंक 0-9, देवनागरी अंक नहीं"},
  {"discouraged": "प्रोम्प्ट|प्राम्प्ट|प्रांप्ट|कांटेक्स्ट|कंटेक्स्ट|एजेन्ट|ऐजेंट|हेलुसिनेशन|हैल्युसिनेशन|वर्कफ्लो", "preferred": "प्रॉम्प्ट, कॉन्टेक्स्ट, एजेंट, हैलुसिनेशन, वर्कफ़्लो"},
  {"discouraged": "ब्राउजर|ज्यादा|जरूर|जिम्मेदार|फायदा|\\bफाइल|\\bफोन\\b|अंग्रेजी", "preferred": "ब्राउज़र, ज़्यादा, ज़रूर, ज़िम्मेदार, फ़ायदा, फ़ाइल, फ़ोन, अंग्रेज़ी (ज़ और फ़ में नुक़्ता)"},
  {"discouraged": "एलएलएम|रैग\\b|एमसीपी|जेसन|एचटीटीपी|एआई", "preferred": "LLM, RAG, MCP, JSON, HTTP, AI (संक्षिप्ताक्षर लैटिन में)"},
  {"discouraged": "\\b\\d{4}/\\d{2}/\\d{2}\\b|\\b\\d{2}/\\d{2}/\\d{4}\\b", "preferred": "YYYY-MM-DD"},
  {"discouraged": "\\bफ़्री\\s+(?:प्लान|टियर|टूल)|\\bफ्री\\s+(?:प्लान|टियर|टूल)", "preferred": "मुफ़्त प्लान / मुफ़्त टियर / मुफ़्त टूल"},
  {"discouraged": "\\*\\*(?:यह सलाह कब लागू नहीं होती:|यह कब लागू नहीं होता[।:]|कब यह लागू नहीं होता[।:])\\*\\*|(?m:^#+ +यह कब लागू नहीं होता\\s*$)", "preferred": "**यह सलाह कब लागू नहीं होती।** (शीर्षक में: यह सलाह कब लागू नहीं होती)"},
  {"discouraged": "अक्सर पूछे जाने वाले प्रश्न|(?m:^#+ +(?:FAQ|अक्सर पूछे जाने वाले सवाल: FAQ)\\s*$)", "preferred": "## अक्सर पूछे जाने वाले सवाल"},
  {"discouraged": "वीडिओ|विडियो|विडिओ|चेक[ -]पॉइंट|सबटाईटल|सब[ -]टाइटल|कॉपी[ -]राइट|डाऊनलोड|ऑन-लाइन|वेब साइट|पाइथन|पायथन|गिट हब|कैसिंग|सेल्फ[ -]होस्ट", "preferred": "वीडियो, चेकपॉइंट, सबटाइटल, कॉपीराइट, डाउनलोड, ऑनलाइन, वेबसाइट, Python, GitHub (एक शब्द, प्रचलित वर्तनी)"},
  {"discouraged": "\\bAI एजेंट्स\\b|\\bAI agents\\b|\\bएआई एजेंट", "preferred": "AI एजेंट (AI लैटिन में, एजेंट देवनागरी में)"},
  {"discouraged": "मिडियम|इंटरमीडिएट|बिगिनर|बेगिनर", "preferred": "शुरुआती / मध्यम (level फ़ील्ड)"},
  {"discouraged": "\\b(?:Beginner|Intermediate)\\b", "preferred": "शुरुआती / मध्यम (level फ़ील्ड और गद्य में)"}
]
```
