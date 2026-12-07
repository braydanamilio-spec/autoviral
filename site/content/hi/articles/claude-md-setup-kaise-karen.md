---
id: claude-md-project-setup
title: Claude Code में CLAUDE.md सेटअप: एक व्यावहारिक गाइड
description: Claude Code में CLAUDE.md सेट करें ताकि वह हर सेशन में आपके प्रोजेक्ट के नियम याद रखे। जानें फ़ाइल कहाँ रखें, क्या लिखें और किससे बचें।
date: 2027-01-07
publish_at: 2027-01-07T04:00
order: 120
category: agents-tools
tags: Claude Code|CLAUDE.md|प्रोजेक्ट सेटअप
tagkeys: claude-code|claude-md|project-setup
flow: /init चलाएँ>ड्राफ़्ट छाँटें>नियम जोड़ें>फ़ाइलें इम्पोर्ट करें>बार-बार जाँचें
glance: सबसे उपयोगी=दोहराए जाने वाले प्रोजेक्ट निर्देश|लक्ष्य=छोटा और सटीक|याद रखें=यह संदर्भ है, ज़बरदस्ती लागू होने वाला नियम नहीं
anchors: CLAUDE.md|Claude Code CLAUDE.md सेटअप|CLAUDE.md फ़ाइल|Claude Code प्रोजेक्ट सेटअप
sources: How Claude remembers your project (Claude Code docs)|https://code.claude.com/docs/en/memory;;Claude Code overview|https://code.claude.com/docs/en/overview;;Model Context Protocol|https://modelcontextprotocol.io;;Building effective agents (Anthropic)|https://www.anthropic.com/research/building-effective-agents
related: claude-code, context, claude-code-vs-codex-copilot, mcp-server-tutorial, ai-agents-examples
level: मध्यम
verified: 2026-12-02
format: teardown
opening: number-from-a-source
value: जाँचे जा सकने वाले नियमों वाला CLAUDE.md टेम्पलेट, पाथ-आधारित नियम फ़ाइल, और यह तय करने की तालिका कि क्या CLAUDE.md में जाए और क्या rules, permissions या hooks में, साथ में यह साबित करने का टेस्ट कि फ़ाइल सचमुच मानी जा रही है।
approved: 2026-12-05 owner standing rule 2026-12-04: web articles publish when QA passes; translation reviewed by a separate AI agent (owner decision 2026-12-05 relayed by coordinating session: no native review)
---

Claude Code के दस्तावेज़ सुझाते हैं कि हर CLAUDE.md को लगभग 200 लाइनों के भीतर रखें, क्योंकि लंबी फ़ाइलें ज़्यादा context लेती हैं और निर्देशों का पालन कमज़ोर कर सकती हैं ([memory दस्तावेज़](https://code.claude.com/docs/en/memory))। इस सीमा को तोड़ने वाली ज़्यादातर फ़ाइलें किसी एक बड़ी ग़लती से नहीं बिगड़तीं। वे दर्जनों छोटी, ठीक-ठाक दिखने वाली लाइनों से बिगड़ती हैं।

इसलिए एक और सामान्य परिचय के बजाय यह एक चीर-फाड़ है। नीचे एक यथार्थवादी फ़ाइल है, जिस पर **उदाहरण** का लेबल है (इसे हमने इस लेख के लिए लिखा है; यह किसी असली प्रोजेक्ट से नहीं है)। हम इसे लाइन-दर-लाइन खोलते हैं, फिर सुधरा हुआ रूप दिखाते हैं। अगर आप इस टूल में नए हैं, तो हमारी [Claude Code शुरुआती गाइड](@guide:claude-code) और आधिकारिक [overview](https://code.claude.com/docs/en/overview) से शुरू करें।

## उदाहरण: एक CLAUDE.md जो ठीक दिखती है, पर है नहीं

```markdown
# My App
This is a web app. It uses TypeScript and React and a Node backend.
We love clean code. Write good code and be careful.
The project has these files: src/index.ts, src/app.tsx, src/api/users.ts, ... (40 more lines)
Always use tabs. Never use tabs. (see style guide)
Tests: npm test
The db password is hunter2 for staging.
Please don't touch the generated folder, it is really important!!!
For auth, see the long essay below.
(180 lines of pasted auth design essay)
```

यहाँ कुछ भी दुर्भावना से नहीं है। हर लाइन किसी ने अच्छी वजह से जोड़ी थी। अब चीर-फाड़।

## लाइन-दर-लाइन: क्या ग़लत है और क्यों

| उदाहरण की लाइन | समस्या | नुकसान क्यों |
| --- | --- | --- |
| "It uses TypeScript and React and a Node backend." | Claude यह कोड से पढ़ सकता है | context खर्च होता है, जानकारी नहीं बढ़ती |
| "Write good code and be careful." | जाँचा नहीं जा सकता | कोई भी, Claude भी, नहीं बता सकता कि इसका पालन हुआ या नहीं |
| हर फ़ाइल की सूची | रिपॉज़िटरी की नकल | पुरानी पड़ जाती है; दस्तावेज़ बताते हैं कि `/doctor` की छँटाई डायरेक्टरी लेआउट और वह अन्य सामग्री हटा देती है जिसे Claude कोडबेस से खुद निकाल सकता है |
| "Always use tabs. Never use tabs." | विरोधाभास | दस्तावेज़ चेताते हैं कि Claude इनमें से कोई भी चुन सकता है |
| "db password is hunter2" | commit होने वाली फ़ाइल में गुप्त जानकारी | version control में पहुँच जाती है; environment variables या permission rules इस्तेमाल करें |
| "Please don't touch the generated folder!!!" | सख़्त नियम को सादे पाठ में लिखना | दस्तावेज़ CLAUDE.md को context मानते हैं, लागू करने का साधन नहीं |
| "(180 lines of essay)" | फ़ाइल के भीतर लंबी व्याख्या | फ़ाइल 200 लाइन की सलाह से आगे निकल जाती है; लिंक या इम्पोर्ट करें |

दस्तावेज़ों के दो तथ्य तालिका का ज़्यादातर हिस्सा समझा देते हैं। पहला, CLAUDE.md **context है, लागू की जाने वाली कॉन्फ़िगरेशन नहीं**; जो काम कभी नहीं होने चाहिए उनके लिए वे hooks और permissions की ओर भेजते हैं। दूसरा, **सटीक और संक्षिप्त सबसे अच्छा चलता है**: निर्देश जितना सटीक, उसका पालन उतना ही लगातार। हमारा [कॉन्टेक्स्ट विंडो](@guide:context) लेख बताता है कि हर अतिरिक्त लाइन की कीमत क्यों है, और [टोकन गाइड](@guide:tokens) समझाती है कि वह कीमत हर सेशन में दोबारा क्यों लगती है।

### सुधार के बाद: ठीक की गई फ़ाइल

```markdown
# <Project name>
<!-- Maintainer note: block-level HTML comments are stripped before loading, so they cost no context -->

## Commands
- Install: `<npm ci>`   Test: `<npm test>`   Lint: `<npm run lint>`

## Rules
- Run tests and lint before saying a task is done.
- Do not edit `<src/generated/>`; regenerate with `<npm run codegen>`.
- Ask before adding a new dependency.
- Use TypeScript strict mode; API handlers live in `src/api/`.

## More detail
@docs/architecture.md
```

बची हुई हर लाइन या तो जाँची जा सकती है ("क्या टेस्ट चले?"), या ऐसी बात है जिसका Claude अंदाज़ा नहीं लगा सकता, या किसी लंबी फ़ाइल की ओर इशारा करती है। कोण-कोष्ठक वाले हिस्से बदलें और जिस लाइन को आप सत्यापित नहीं कर सकते उसे हटा दें।

इम्पोर्ट कोई मुफ़्त रास्ता नहीं है। `@path/to/file` सिंटैक्स इम्पोर्ट की गई फ़ाइल को इम्पोर्ट करने वाली फ़ाइल के साथ context में खोल देता है। इसलिए, जैसा दस्तावेज़ साफ़ करते हैं, इससे व्यवस्था बेहतर होती है पर context की लागत नहीं घटती। अगर आप पाथ का सिर्फ़ ज़िक्र करना चाहते हैं तो उसे backticks में रखें।

### हर सुधरी लाइन कहाँ रहनी चाहिए

उदाहरण की कई लाइनें असल में ग़लत जगह पर थीं। यह तालिका memory दस्तावेज़ों के अनुसार है।

| आप चाहते हैं... | इस्तेमाल करें | क्यों |
| --- | --- | --- |
| टीम के साथ कमांड और परंपराएँ साझा करना | प्रोजेक्ट `CLAUDE.md` (`./CLAUDE.md` या `./.claude/CLAUDE.md`) | हर सेशन में लोड, git में versioned |
| सभी प्रोजेक्ट में निजी पसंद रखना | `~/.claude/CLAUDE.md` | हर जगह लागू |
| निजी sandbox URL या टेस्ट डेटा रखना | `CLAUDE.local.md`, gitignore में | निजी, CLAUDE.md जैसी ही लोडिंग |
| पूरी कंपनी के मानक तय करना | managed policy फ़ाइल | IT द्वारा तय |
| नियम सिर्फ़ कुछ फ़ाइलों पर लगाना | `paths` फ़ील्ड वाली `.claude/rules/*.md` | तभी लोड होती है जब Claude मेल खाती फ़ाइल छूता है |
| पक्का करना कि कुछ कभी न हो | permission rule या hook | मॉडल के निर्णय से नहीं, क्लाइंट द्वारा लागू |

आपकी working directory और उससे ऊपर की directories की फ़ाइलें सेशन शुरू होते ही लोड होती हैं, और subdirectory की फ़ाइलें ज़रूरत पड़ने पर। वे एक-दूसरे को हटाती नहीं, बल्कि जुड़ती हैं, इसलिए parent फ़ाइल, आपकी user फ़ाइल और nested फ़ाइल चुपचाप आपस में टकरा सकती हैं।

पाथ-आधारित नियम, `.claude/rules/api.md` के रूप में सहेजा गया:

```markdown
---
paths:
  - "src/api/**/*.ts"
---
- Every endpoint validates input and returns the standard error shape.
```

और वह permission rule जो "please don't touch it!!!" की जगह लेता है। यह secrets फ़ाइल को पढ़ने से रोकता है; इस पर भरोसा करने से पहले आधिकारिक दस्तावेज़ों का permissions भाग, जो [overview](https://code.claude.com/docs/en/overview) से मिलता है, मौजूदा सिंटैक्स के लिए देख लें।

```json
{ "permissions": { "deny": ["Read(./.env)"] } }
```

## अब अपनी फ़ाइल पर करें

1. टर्मिनल में अपना प्रोजेक्ट खोलें और Claude Code शुरू करें।
2. `/init` चलाएँ। दस्तावेज़ों के अनुसार यह codebase का विश्लेषण करके कमांड और परंपराओं का ड्राफ़्ट बनाता है; CLAUDE.md पहले से हो तो उसे मिटाने के बजाय सुधार सुझाता है।
3. ड्राफ़्ट पर चीर-फाड़ वाली तालिका लगाएँ: जो ज़ाहिर है उसे हटाएँ, विरोधाभास सुलझाएँ, गुप्त जानकारी निकालें।
4. वह जोड़ें जिसका Claude अंदाज़ा नहीं लगा सकता: टीम की आदतें, छिपे जाल, जानबूझकर रखी अजीब बातें।
5. जाँचें। नया सेशन शुरू करें और पूछें "What commands do you know for this project?" फिर ऐसा काम दें जो किसी एक नियम को छुए, जैसे generated फ़ोल्डर संपादित करना, और देखें कि Claude मना करता है या पूछता है। कोई नियम अनदेखा हो तो ज़ोर बढ़ाने से पहले उसे छोटा और ठोस बनाएँ।
6. फ़ाइल commit करें; निजी नोट local फ़ाइल में रखें और उसे `.gitignore` में जोड़ें।

इसे स्वस्थ रखें: जब आप Claude को एक ही बात पर दो बार टोकें, तो एक लाइन जोड़ें; महीने में एक बार बेकार हो चुके नियम हटाएँ; memory सेटिंग सँभालने के लिए `/memory` खोलें। CLAUDE.md auto memory से अलग भी है: CLAUDE.md वह है जो आप लिखते हैं, auto memory वह है जो Claude सीखता है। इस फ़ाइल को [बेहतर प्रॉम्प्ट लिखने](@guide:prompts) की आदतों और [prompt engineering गाइड](@guide:prompt-engineering-guide) के साथ अपनाएँ।

## गहराई में: एजेंट, AGENTS.md और सीमाएँ

Claude Code एक एजेंट की तरह काम कर सकता है जो फ़ाइलें पढ़ता है, कमांड चलाता है और जुड़े हुए टूल इस्तेमाल करता है। Anthropic का [प्रभावी एजेंट बनाने](https://www.anthropic.com/research/building-effective-agents) वाला लेख साफ़ निर्देश और समझदार सीमाएँ सुझाता है, और प्रोजेक्ट की नोट फ़ाइल यही देती है। टूल की पहुँच बढ़ाने के लिए [Model Context Protocol](https://modelcontextprotocol.io) और हमारा [MCP सर्वर ट्यूटोरियल](@guide:mcp-server-tutorial) पढ़ें; व्यवहार में छोटे एजेंट के लिए [AI एजेंट के उदाहरण](@guide:ai-agents-examples) देखें। अगर आपकी रिपॉज़िटरी में पहले से `AGENTS.md` है, तो दस्तावेज़ कहते हैं कि CLAUDE.md न होने पर Claude उसे पढ़ सकता है, और नियम दोहराने से बचने के लिए CLAUDE.md उसे इम्पोर्ट कर सकती है। बारीकियाँ आपके version पर निर्भर हैं, इसलिए दस्तावेज़ जाँचें।

**यह सलाह कब लागू नहीं होती।** एक बार चलने वाली स्क्रिप्ट या अस्थायी फ़ोल्डर के लिए नोट फ़ाइल ज़रूरत से ज़्यादा है; सीधे काम बता दें। जोखिम वाली किसी भी चीज़ के लिए नोट फ़ाइल कभी भी टेस्ट, code review या permissions की जगह नहीं लेती।

अपनी फ़ाइल सँवारते समय झटपट संदर्भ चाहिए? हमारी मुफ़्त [Claude Code चीट-शीट](@res:claude-code) डाउनलोड करें और कमांड व सेटअप के कदम अपने टर्मिनल के पास रखें।

## मुख्य बातें

- CLAUDE.md वे निर्देश रखती है जिन्हें Claude हर सेशन की शुरुआत में पढ़ता है।
- ड्राफ़्ट के लिए `/init` चलाएँ, फिर उसे छाँटें और जो ज़ाहिर नहीं है वह जोड़ें।
- इसे छोटा और सटीक रखें, लक्ष्य लगभग 200 लाइनों से कम।
- यह व्यवहार को दिशा देती है पर ज़बरदस्ती लागू नहीं करती; सख़्त नियमों के लिए hooks या permissions लगाएँ।
- अलग-अलग दायरे के लिए user, project और local फ़ाइलें इस्तेमाल करें, और गुप्त जानकारी बाहर रखें।
- पुराने या टकराते नियम हटाने के लिए फ़ाइल नियमित रूप से देखें।

## अक्सर पूछे जाने वाले सवाल

### Claude Code में CLAUDE.md क्या है?

यह निर्देशों वाली एक markdown फ़ाइल है जिसे Claude Code हर सेशन की शुरुआत में पढ़ता है, ताकि आपको प्रोजेक्ट के नियम, कमांड और परंपराएँ बार-बार न बतानी पड़ें। यह project, user, local और organization स्तर पर हो सकती है।

### CLAUDE.md फ़ाइल कहाँ रखनी चाहिए?

साझा प्रोजेक्ट फ़ाइल के लिए प्रोजेक्ट रूट में `./CLAUDE.md` या `./.claude/CLAUDE.md` रखें और commit करें। सभी प्रोजेक्ट की निजी पसंद के लिए `~/.claude/CLAUDE.md`। किसी प्रोजेक्ट के निजी नोट के लिए local फ़ाइल रखें और उसे `.gitignore` में जोड़ें।

### CLAUDE.md कितनी लंबी होनी चाहिए?

आधिकारिक दस्तावेज़ हर फ़ाइल को लगभग 200 लाइनों के भीतर रखने की सलाह देते हैं, क्योंकि लंबी फ़ाइलें ज़्यादा context लेती हैं और निर्देशों का पालन घटा सकती हैं। कम काम आने वाली बारीकियाँ पाथ-आधारित नियमों या लिंक की गई फ़ाइलों में रखें।

### क्या Claude हमेशा CLAUDE.md मानता है?

इसकी गारंटी नहीं। फ़ाइल को context माना जाता है, लागू की जाने वाली कॉन्फ़िगरेशन नहीं, इसलिए ठोस और संक्षिप्त निर्देश सबसे अच्छे चलते हैं। जो काम कभी नहीं होने चाहिए, उनके लिए पाठ पर भरोसा करने के बजाय permissions या hooks इस्तेमाल करें।

### क्या CLAUDE.md अपने-आप बनाई जा सकती है?

हाँ। `/init` चलाने पर Claude आपके codebase का विश्लेषण करता है और मिले कमांड व परंपराओं वाली शुरुआती फ़ाइल का ड्राफ़्ट बनाता है। उस ड्राफ़्ट को जाँचें और सुधारें, क्योंकि उसे आपकी टीम के अनलिखे नियम पता नहीं हो सकते।
