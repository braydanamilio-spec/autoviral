---
id: agent-skills
title: Agent Skills क्या हैं? अपना पहला SKILL.md कैसे लिखें
seo_title: Agent Skills क्या हैं? पहला SKILL.md लिखें
description: Agent Skills निर्देशों के फ़ोल्डर हैं जिन्हें AI agent ज़रूरत पर ही load करता है। SKILL.md का ढाँचा, कमज़ोर ड्राफ़्ट की मरम्मत, Python जाँच और टेस्ट।
order: 243
category: agents-tools
tags: AI agent स्किल|SKILL.md फ़ाइल|AI एजेंट
tagkeys: agent-skills|skill-md|ai-agents
flow: दोहराया जाने वाला काम पहचानें>विवरण लिखें>चरण लिखें>फ़ाइल जाँचें>trigger होना परखें
glance: skill क्या है=SKILL.md वाला एक फ़ोल्डर|ज़रूरी=name और description|load होना=चरणों में, ज़रूरत पर ही
anchors: agent skills क्या हैं|SKILL.md कैसे लिखें|agent skills ट्यूटोरियल|Claude skills
sources: Agent Skills specification|https://agentskills.io/specification;;Agent Skills का परिचय (open format)|https://agentskills.io/home;;Claude: Agent Skills का परिचय|https://platform.claude.com/docs/en/agents-and-tools/agent-skills/overview;;Claude: skill लिखने की अच्छी पद्धतियाँ|https://platform.claude.com/docs/en/agents-and-tools/agent-skills/best-practices;;Claude Code: skills|https://code.claude.com/docs/en/skills
related: claude-md-project-setup, claude-code, mcp, prompt-injection
level: मध्यम
value: कमज़ोर SKILL.md की पंक्ति-दर-पंक्ति मरम्मत, frontmatter नियमों का चलाने लायक stdlib checker, और कब trigger होना चाहिए और कब नहीं, इसकी टेस्ट तालिका।
format: teardown
opening: definition-contrast
date: 2027-03-11
publish_at: 2027-03-11T04:00
verified: 2026-12-05
code_test: run
approved: 2026-12-05 owner standing rule 2026-12-04: web articles publish when QA passes; translation reviewed by a separate AI agent (owner decision 2026-12-05 relayed by coordinating session: no native review)
---

प्रॉम्प्ट मॉडल को बताता है कि **इस बार** क्या करना है। agent skill एक सहेजी हुई कार्यविधि है जिसे agent **हर बार मिलता-जुलता काम आने पर** उठा सकता है। ठोस रूप में, skill एक फ़ोल्डर है जिसमें `SKILL.md` नाम की फ़ाइल होती है: सबसे ऊपर छोटा नाम और विवरण, फिर Markdown में निर्देश, और साथ में वैकल्पिक script और संदर्भ फ़ाइलें। agent पहले नाम और विवरण देखता है और बाक़ी हिस्सा तभी खोलता है जब काम को उसकी ज़रूरत हो।

यह format Anthropic ने विकसित किया और [open standard](https://agentskills.io/home) के रूप में जारी किया, जिसे कई agent उत्पाद समर्थन देते हैं। अलग-अलग सुविधाओं का समर्थन अलग है, इसलिए अपने टूल का दस्तावेज़ देखें।

## skill के अंदर क्या होता है

[specification](https://agentskills.io/specification) सिर्फ़ `SKILL.md` को ज़रूरी मानती है। बाक़ी फ़ोल्डर प्रचलित परिपाटी हैं:

```text
weekly-report/
├── SKILL.md        ज़रूरी: metadata और निर्देश
├── scripts/        वैकल्पिक: कोड जिसे agent चला सकता है
├── references/     वैकल्पिक: ज़रूरत पर पढ़े जाने वाले दस्तावेज़
└── assets/         वैकल्पिक: templates और अन्य फ़ाइलें
```

load होना चरणों में होता है, जिसे दस्तावेज़ progressive disclosure कहते हैं:

| चरण | क्या load होता है | कब |
| --- | --- | --- |
| खोज (Discovery) | `name` और `description` | शुरू होते ही, हर skill के लिए |
| सक्रियण (Activation) | `SKILL.md` का मुख्य भाग | जब काम मेल खाए |
| निष्पादन (Execution) | संदर्भित फ़ाइलें और script | सिर्फ़ ज़रूरत पर |

इससे skill के प्रासंगिक होने तक [context window](@guide:context) खाली रहती है। specification मुख्य फ़ाइल को 500 पंक्तियों से कम रखने और विस्तार को अलग फ़ाइलों में ले जाने की सलाह देती है।

## skill, प्रोजेक्ट फ़ाइल, MCP server या प्रॉम्प्ट?

| आपको चाहिए | इसका सहारा लें |
| --- | --- |
| एक बार का अनुरोध | सामान्य [अच्छा लिखा प्रॉम्प्ट](@guide:prompts) |
| हर सेशन पर लागू तथ्य और नियम | प्रोजेक्ट फ़ाइल, जैसे [CLAUDE.md](@guide:claude-md-project-setup) |
| कभी-कभी काम आने वाली कई चरणों की विधि | skill |
| बाहरी सिस्टम या डेटा तक पहुँच | कोई टूल या [MCP server](@guide:mcp) |
| जो हर एक बार होना ही चाहिए | कोड या hook, शब्द नहीं |

[Claude Code दस्तावेज़](https://code.claude.com/docs/en/skills) दूसरी पंक्ति को ठोस बनाते हैं: skill तब बनाएँ जब आप वही विधि बार-बार चैट में चिपकाते हों, या CLAUDE.md का कोई हिस्सा तथ्य से बढ़कर कार्यविधि बन गया हो। skill और MCP server साथ काम कर सकते हैं: server काम करने की क्षमता देता है, skill बताता है कि आपकी टीम उसे कैसे इस्तेमाल करती है।

## चीर-फाड़: एक कमज़ोर ड्राफ़्ट

यह इस लेख के लिए लिखा गया उदाहरण है, किसी असली प्रोजेक्ट की फ़ाइल नहीं।

```markdown
---
name: Weekly_Report
description: Helps with reports.
---
# Weekly report
Follow references/format.md.
```

**`name: Weekly_Report`** format तोड़ता है। नाम में अधिकतम 64 अक्षर होते हैं, सिर्फ़ छोटे अक्षर, अंक और hyphen, वह hyphen से शुरू या ख़त्म नहीं होता, उसमें दो hyphen साथ नहीं होते, और वह फ़ोल्डर के नाम से मेल खाना चाहिए। Claude का प्लेटफ़ॉर्म "claude" और "anthropic" [शब्दों को आरक्षित भी रखता है](https://platform.claude.com/docs/en/agents-and-tools/agent-skills/overview)।

**`description: Helps with reports.`** मान्य है पर बेकार। agent इसी पंक्ति की तुलना आपके अनुरोध से करता है। इसमें बताना चाहिए कि skill क्या करता है **और कब इस्तेमाल करना है**, उन शब्दों में जो लोग सचमुच टाइप करते हैं। यह 1024 अक्षर तक हो सकती है। Anthropic की [लेखन गाइड](https://platform.claude.com/docs/en/agents-and-tools/agent-skills/best-practices) इसे अन्य पुरुष (third person) में लिखने को कहती है।

**मुख्य भाग** सिर्फ़ कहीं और इशारा करता है, और उदाहरण में वह संदर्भित फ़ाइल मौजूद ही नहीं। इस फ़ाइल को पढ़ने वाले को न चरण पता चलते हैं, न सीमाएँ, न output का रूप।

## सुधरा हुआ संस्करण

```markdown
---
name: weekly-report
description: Turns raw task notes into a short weekly status report. Use when the user asks for a weekly report, status update or summary of finished work.
---
# Weekly report

## Steps
1. Read the notes the user gives. Ask for them if there are none.
2. Group items into Done, Blocked and Next.
3. For each blocked item, name what is needed and from whom.

## Rules
- Never invent progress, dates or numbers. Ask when a status is unclear.
- Keep it under 200 words.
- Show the draft. Do not send it anywhere.

## Output
Three headings (Done, Blocked, Next), each a bullet list.
```

क्या बदला, और क्यों:

- विवरण अब काम का नाम और वे वाक्यांश बताता है जिनसे skill trigger होना चाहिए।
- चरण क्रम में हैं और बताते हैं कि input न हो तो क्या करें।
- नियम सीमाएँ बताते हैं, जिनमें कहीं न भेजना भी शामिल है।
- output का ऐसा रूप है जिसे आप जाँच सकते हैं।

लेखन गाइड यह भी कहती है कि मॉडल को पहले से सक्षम मानें। यह न समझाएँ कि report क्या होती है। वह लिखें जो वह खुद नहीं जान सकता: आपके शीर्षक, आपकी सीमाएँ, आपके अपवाद।

## Python से फ़ाइल जाँचें

इसे `check_skill.py` नाम से सहेजें और `python3 check_skill.py` चलाएँ। यह सिर्फ़ standard library इस्तेमाल करता है। यह एक पंक्ति वाले `key: value` फ़ील्ड पढ़ता है, इसलिए यह झटपट lint है, YAML parser नहीं। अक्षरों के मामले में यह specification से सख़्त भी है और सिर्फ़ a से z स्वीकार करता है।

```python
import re

SAMPLE = """---
name: Weekly_Report
description: Helps with reports.
---
# Weekly report
Follow references/format.md.
"""

FIXED = """---
name: weekly-report
description: Turns raw task notes into a short weekly status report. Use when the user asks for a weekly report, status update or summary of finished work.
---
# Weekly report
1. Group the notes into Done, Blocked and Next.
2. Never invent progress. Ask when a status is unclear.
"""


def check(text, folder):
    m = re.match(r"---\n(.*?)\n---\n(.*)\Z", text, re.S)
    if not m:
        return ["frontmatter must start on line 1 and be closed by ---"]
    meta = dict(line.split(":", 1) for line in m[1].splitlines() if ":" in line)
    name = meta.get("name", "").strip()
    desc = meta.get("description", "").strip()
    problems = []
    if not (len(name) <= 64 and re.fullmatch(r"[a-z0-9]+(-[a-z0-9]+)*", name)):
        problems.append("name: 1-64 of a-z, 0-9, single hyphens inside")
    if name != folder:
        problems.append("name must match the folder name")
    if not 1 <= len(desc) <= 1024:
        problems.append("description: 1-1024 characters")
    if "use when" not in desc.lower():
        problems.append("hint: say when to use it ('Use when ...')")
    if len(m[2].splitlines()) >= 500:
        problems.append("hint: keep SKILL.md under 500 lines")
    return problems


for label, text in (("draft", SAMPLE), ("fixed", FIXED)):
    print(label, check(text, "weekly-report") or "OK")

assert len(check(SAMPLE, "weekly-report")) == 3
assert check(FIXED, "weekly-report") == []
assert check("name: x", "x")
```

यह छापता है:

```text
draft ['name: 1-64 of a-z, 0-9, single hyphens inside', 'name must match the folder name', "hint: say when to use it ('Use when ...')"]
fixed OK
```

"Use when" वाली जाँच हमारी अपनी आदत है, format का नियम नहीं। format की पूरी जाँच के लिए specification अपनी `skills-ref` reference library की ओर इशारा करती है।

## इसे कहाँ रखें

Claude Code में दस्तावेज़ी जगहें हैं: आपके अपने प्रोजेक्ट के लिए `~/.claude/skills/<skill-name>/SKILL.md`, और किसी repository के अंदर `.claude/skills/<skill-name>/SKILL.md`, जिसे साझा करने के लिए commit कर सकते हैं। आप agent को skill चुनने दे सकते हैं या `/skill-name` टाइप कर सकते हैं। जगहें बदल सकती हैं और दूसरे उत्पाद अलग हैं। Anthropic का परिचय यह भी बताता है कि custom skills claude.ai, API और Claude Code के बीच sync नहीं होते। अगर यह टूल आपके लिए नया है, तो [Claude Code शुरुआती गाइड](@guide:claude-code) से शुरू करें।

## परखें कि यह trigger होता है

नया सेशन खोलें ताकि पिछली चैट मदद न करे, फिर आज़माएँ:

| आप टाइप करते हैं | क्या skill load होना चाहिए? |
| --- | --- |
| "इन notes से मेरी साप्ताहिक रिपोर्ट लिखो" | हाँ |
| "इस हफ़्ते मैंने जो पूरा किया उसका सार दो" | हाँ |
| "इस शोध पत्र का सार दो" | नहीं |
| "status code क्या होता है?" | नहीं |

अगर load न हो, तो विवरण में वे शब्द जोड़ें जो आपने सचमुच इस्तेमाल किए, और पक्का करें कि फ़ाइल load होने वाली जगह पर है और frontmatter पहली पंक्ति से शुरू होता है। अगर बहुत बार load हो, तो विवरण को संकरा करें। Claude Code में side effect वाला skill `disable-model-invocation: true` सेट कर सकता है, ताकि सिर्फ़ आप ही उसे शुरू कर सकें।

trigger होना आधी परीक्षा है। कुछ गिने-चुने समान inputs पर skill के साथ और बिना output की तुलना करें। [शुरुआती के लिए LLM evaluation](@guide:llm-eval) वाला तरीक़ा यहाँ काम आता है।

## install करने से पहले सुरक्षा

skill निर्देश है, और शायद कोड भी। उसे install करना software install करने जैसा मानें।

- अपने लिखे या भरोसेमंद स्रोत से आए skill ही इस्तेमाल करें।
- हर फ़ाइल पढ़ें, script समेत, ऐसे network calls या file access के लिए जिन्हें उद्देश्य से समझाया न जा सके।
- बाहर से सामग्री लाने वाले skill से सावधान रहें, वे [डाले गए निर्देश](@guide:prompt-injection) साथ ला सकते हैं।
- skill फ़ाइलों में password या key न रखें।
- पहले से मंज़ूर टूल ध्यान से देखें; specification में `allowed-tools` फ़ील्ड को experimental बताया गया है। Claude Code में repository के अंदर का skill इसकी मदद से आपसे पूछे बिना टूल चला सकता है, इसलिए किसी और की repository में काम करने से पहले जाँचें।
- `!` से शुरू होकर किसी कमांड वाली पंक्तियाँ, या तीन backtick और `!` से खुलने वाले code block खोजें। Claude Code इन्हें मॉडल के skill पढ़ने से पहले चला सकता है।

[AI का लिखा कोड जाँचने](@guide:review-ai-code) की आदतें साथ आए script पर भी लागू होती हैं। टूल का एक पन्ने का संदर्भ [Claude Code cheat sheet](@res:claude-code) में देखें।

## गहराई में

**test case जल्दी लिखें।** Anthropic सुझाता है कि पहले बिना skill के काम चलाएँ, नोट करें कि कहाँ चूकता है, कुछ test scenario बनाएँ और फिर बस उतना लिखें जितना उन कमियों को भरे।

**संदर्भ एक ही स्तर गहरे रखें।** सहायक फ़ाइलें सीधे `SKILL.md` से link करें। फ़ाइल से फ़ाइल की लंबी कड़ियाँ आधी-अधूरी पढ़ी जा सकती हैं।

**नाज़ुक चरणों के लिए script इस्तेमाल करें।** परखा हुआ script हर बार एक जैसा चलता है, और context में सिर्फ़ उसका output जाना होता है। साफ़ लिखें कि agent script चलाए या सिर्फ़ पढ़े।

**environment का ध्यान रखें।** आपके laptop पर चलने वाला script कहीं और विफल हो सकता है। परिचय के अनुसार Claude API पर skills को network access नहीं होता और वे चलते समय package install नहीं कर सकते।

## अक्सर पूछे जाने वाले सवाल

### क्या skill लिखने के लिए कोडिंग आनी चाहिए?

नहीं। skill एक अकेली Markdown फ़ाइल हो सकती है। script वैकल्पिक हैं।

### क्या skill और agent एक ही चीज़ हैं?

नहीं। [agent](@guide:agents) वह है जो योजना बनाता और काम करता है। skill वह ज्ञान और चरण हैं जिन्हें वह load कर सकता है।

### क्या skill हमेशा माना जाएगा?

नहीं। यह मॉडल के लिए मार्गदर्शन है, और हो सकता है agent उसे load न करे या हर पंक्ति न माने। सख़्त सीमाएँ permissions या कोड से लागू करें।

### क्या मेरा skill दूसरे टूल में चलेगा?

`SKILL.md` का बुनियादी format साझा है, पर अतिरिक्त फ़ील्ड, जगहें और उपलब्ध टूल अलग होते हैं। जिस-जिस उत्पाद में इस्तेमाल करना है, हर एक में परखें।
