---
id: claude-code
title: Claude Code का पहला सेशन: टिप्पणियों के साथ वॉकथ्रू और चीट-शीट
description: असली कमांड और स्लैश कमांड के साथ Claude Code का टिप्पणी-सहित पहला सेशन, सुरक्षित आदतें, कोडिंग कामों के लिए प्रॉम्प्ट पैटर्न और प्रिंट योग्य चेकलिस्ट।
date: 2026-11-24
updated: 2026-12-02
verified: 2026-12-02
format: session-transcript
tags: Claude Code | स्लैश कमांड | CLI | शुरुआती | कोडिंग वर्कफ़्लो
value: पंक्ति-दर-पंक्ति टिप्पणी वाला पहला सेशन, जिसका हर कमांड आधिकारिक Claude Code दस्तावेज़ों से मिलाया गया है, साथ में प्रॉम्प्ट पैटर्न और सुरक्षा की आदतें।
image: /img/resources/claude-code-cheat-sheet.svg
image_alt: टिप्पणी-सहित टर्मिनल सेशन, जिसमें claude, ओवरव्यू का सवाल, एक योजना, diff की समीक्षा और एक commit दिखाए गए हैं
---

आपका पहला Claude Code सेशन लगभग दस मिनट में हो सकता है, और ज़्यादातर फ़ायदा पाँच क़दमों से आता है: साफ़ Git रिपॉज़िटरी में शुरू करें, सिर्फ़ पढ़ने वाला सवाल पूछें, बदलाव से पहले योजना बनवाएँ, एक छोटा बदलाव करें और diff पढ़ें। यह पन्ना एक उदाहरण सेशन को पंक्ति-दर-पंक्ति चलाकर दिखाता है, फिर कमांड और आदतें एक चीट-शीट में इकट्ठा करता है। कमांड और फ़ीचर बदलते रहते हैं, इसलिए यहाँ का हर कमांड 2026-12-02 को आधिकारिक दस्तावेज़ों से मिलाया गया था।

![टिप्पणी-सहित पहला सेशन: claude, ओवरव्यू का सवाल, /init, योजना, छोटा बदलाव, /diff, commit|छह क़दमों में एक सेशन, हर एक नीचे समझाया गया है।](/img/resources/claude-code-cheat-sheet.svg)

## सेशन से पहले

आपको एक टर्मिनल, एक प्रोजेक्ट, और Claude सब्सक्रिप्शन, Console खाता या कोई समर्थित क्लाउड प्रदाता चाहिए। दस्तावेज़ों की क्विकस्टार्ट हर सिस्टम के इंस्टॉल कमांड बताती है। macOS, Linux और WSL पर नेटिव इंस्टॉलर यह है:

```bash
curl -fsSL https://claude.ai/install.sh | bash
claude --version
```

अगर `claude --version` कोई वर्शन नंबर और उसके बाद `(Claude Code)` छापता है, तो इंस्टॉल सफल रहा। अगर आपका शेल कहता है कि कमांड नहीं मिला, तो इंस्टॉल फ़ोल्डर आपके PATH में नहीं है; दस्तावेज़ों में इसका हल है। किसी भी प्रतिलिपि से ऊपर, यहाँ तक कि इस पन्ने से भी ऊपर, हमेशा मौजूदा आधिकारिक निर्देशों को तरजीह दें।

फिर पक्का करें कि प्रोजेक्ट एक Git रिपॉज़िटरी है और उसमें साफ़ commit है। वही आपका अनडू बटन है।

```bash
cd ~/projects/shop-api
git status
```

## टिप्पणियों के साथ सेशन

यह एक **उदाहरण** सेशन है। जवाब संक्षिप्त रूप में दिए गए हैं, असली रिकॉर्डिंग नहीं, और आपका आउटपुट अलग होगा। पर कमांड असली हैं। `>` से शुरू होने वाली पंक्तियाँ वे हैं जो आप Claude Code के भीतर टाइप करते हैं। `#` से शुरू होने वाली पंक्तियाँ हमारी टिप्पणियाँ हैं।

```text
$ claude
# Starts interactive mode from the project folder. On first use
# it asks you to log in through the browser.

> what does this project do?
> where is the main entry point?
# Read-only questions first. Claude reads files as needed; you
# do not paste context. You learn whether it understood the repo
# before it can break anything.

> /init
# Creates a starting CLAUDE.md for the project. Open it and
# edit it: keep what is true and short, delete the rest.

> /plan fix the discount bug in checkout
# Enters plan mode with a task. Claude proposes steps and does
# not edit files yet. Read the plan. Say "step 2 is too broad,
# change only discount.py" before approving.

> Goal: apply_discount() should never return a negative total.
> Symptom: order of 20 with a 25 coupon returns -5.
> Files: shop/discount.py, tests/test_discount.py
> Boundaries: do not touch the payment module.
> Verify: run pytest tests/test_discount.py
# The prompt pattern from the cheat sheet below. Claude changes
# the code and runs the verification you named.

> /diff
# Shows the working-tree changes, including what Claude edited.
# Read them like a pull request from a new teammate.

> commit this with a short message
# Git in plain language. You can also run git yourself.

> /clear
# Starts a new conversation with empty context for the next,
# unrelated task. Bring the old one back with /resume.
```

हर क़दम से आपको क्या मिलता है:

1. **`claude`**। मौजूदा फ़ोल्डर में सेशन शुरू करता है। दस्तावेज़ों के रूप: `claude "task"` एक प्रॉम्प्ट के साथ शुरू करता है, `claude -p "query"` एक बार चलाकर बाहर निकल जाता है, `claude -c` इस डायरेक्टरी की सबसे ताज़ा बातचीत जारी रखता है, `claude -r` पिछली बातचीत फिर शुरू करता है।
2. **सिर्फ़ पढ़ने वाले सवाल।** दस्तावेज़ों के अपने पहले उदाहरण हैं "what does this project do?" और "explain the folder structure." अगर जवाब ग़लत है, तो असली समस्या आपकी CLAUDE.md या फ़ोल्डर की बनावट है।
3. **`/init`।** कमांड संदर्भ के अनुसार, यह प्रोजेक्ट को एक CLAUDE.md गाइड के साथ आरंभ करता है। CLAUDE.md वे निर्देश हैं जो आप Claude के लिए लिखते हैं; वह हर सेशन में लोड होती है। उसे छोटी और सही रखें।
4. **`/plan`।** प्रॉम्प्ट से ही योजना मोड में ले जाता है, वैकल्पिक विवरण के साथ। बड़े या जोखिम भरे कामों के लिए इस्तेमाल करें।
5. **प्रॉम्प्ट पैटर्न।** लेबल लगी पाँच पंक्तियाँ ज़्यादातर अंदाज़ा हटा देती हैं।
6. **`/diff` और टेस्ट।** Claude का "हो गया" कहना सबूत नहीं है। दस्तावेज़ों का best-practices पन्ना साफ़ कहता है: Claude को चलाने के लिए एक जाँच दें। आपके टेस्ट वही जाँच हैं।

## प्रॉम्प्ट पैटर्न

```text
Goal: [what should work]
Symptom or context: [what happens now]
Files: [relevant paths]
Boundaries: [what not to touch]
Verify: [which tests or commands to run]
```

बड़े कामों के लिए जोड़ें: "Propose a plan first. Do not edit anything yet." दस्तावेज़ों की सलाह भावना में यही है: विशिष्ट बनें। "Fix the login bug where users see a blank screen after entering wrong credentials" बेहतर है "fix the bug" से।

## कमांड चीट-शीट

| कमांड | क्या करता है (कमांड संदर्भ के अनुसार) |
| --- | --- |
| `/help` | उपलब्ध कमांड दिखाता है |
| `/init` | प्रोजेक्ट को CLAUDE.md गाइड के साथ आरंभ करता है |
| `/plan [description]` | योजना मोड में जाता है, चाहें तो किसी काम के साथ |
| `/diff` | वर्किंग-ट्री के बदलावों की समीक्षा करता है, Claude के बदलाव भी |
| `/context` | मौजूदा कॉन्टेक्स्ट उपयोग को रंगीन ग्रिड में दिखाता है |
| `/compact [instructions]` | कॉन्टेक्स्ट में जगह बनाने के लिए बातचीत का सारांश बनाता है |
| `/clear` | ख़ाली कॉन्टेक्स्ट के साथ नई बातचीत शुरू करता है |
| `/resume [session]` | ID या नाम से बातचीत फिर शुरू करता है, या चयनकर्ता खोलता है |
| `/rewind` | बातचीत और/या कोड को पहले के किसी बिंदु पर लौटाता है |
| `/model [model]` | मॉडल बदलता है और उसे नए सेशनों के लिए डिफ़ॉल्ट के रूप में सहेजता है |
| `/memory` | CLAUDE.md फ़ाइलें और auto memory सेटिंग संपादित करता है |
| `/permissions` | टूल के लिए allow, ask और deny नियम प्रबंधित करता है |

अपने लिए उपलब्ध सब कुछ देखने के लिए `/` टाइप करें; सूची आपके वर्शन, प्लगइन और स्किल पर निर्भर करती है। क्विकस्टार्ट के शॉर्टकट: Tab पूरा करता है, ऊपर-तीर इतिहास वापस लाता है, `Shift+Tab` अनुमति मोड बदलता रहता है।

## सुरक्षा की आदतें

- **पहले commit करें, प्रयोगों के लिए ब्रांच बनाएँ।** फिर कोई भी ख़राब बदलाव एक `git restore` की दूरी पर है। `/rewind` बातचीत और कोड के चेकपॉइंट भी वापस ला सकता है।
- **अपना अनुमति मोड जानें।** best-practices पन्ना बताता है कि नए टर्मिनल सेशन auto मोड में शुरू होते हैं, जहाँ एक classifier नियमित कार्रवाइयों को मंज़ूरी देता है और जोखिम भरी कार्रवाइयों को रोकता है; आपका संगठन इसे बदल सकता है। मोड देखने या बदलने के लिए `Shift+Tab` दबाएँ। अपने "कभी नहीं" वाले नियम उम्मीद में नहीं, deny नियमों में रखें: `/permissions` इस्तेमाल करें।
- **मंज़ूरी देने से पहले कमांड पढ़ें**, ख़ासकर मिटाने, `sudo` और इंस्टॉल के, जब आपसे पूछा जाए।
- **जिन फ़ाइलों को Claude पढ़ सकता है उनमें कोई गोपनीय जानकारी नहीं।** एनवायरनमेंट वेरिएबल इस्तेमाल करें और असली कुंजियाँ रिपॉज़िटरी से बाहर रखें।
- **अविश्वसनीय टेक्स्ट से सावधान रहें।** इश्यू, वेब पन्नों और चिपकाए गए लॉग में AI को दिए गए निर्देश हो सकते हैं। उन्हें डेटा मानें।
- **commit से पहले टेस्ट चलाएँ और `git diff` पढ़ें।**

## आम ग़लतियाँ

- गंदी रिपॉज़िटरी में शुरू करना, और फिर न जानना कि कौन-से बदलाव Claude के हैं।
- एक विशाल CLAUDE.md संपादित करना जिसे कोई सही नहीं रखता।
- एक छोटे बदलाव की जगह "सब कुछ ठीक करो" माँगना।
- असंबंधित कामों के बीच कॉन्टेक्स्ट कभी साफ़ न करना, जिससे पुरानी बातें नए जवाबों में रिस आती हैं।

## गहराई में

**कॉन्टेक्स्ट ही बजट है।** हर सेशन एक ताज़ा कॉन्टेक्स्ट विंडो से शुरू होता है। उपयोग देखने के लिए `/context`, लंबे काम का सारांश बनाने के लिए `/compact` (आप फ़ोकस निर्देश दे सकते हैं), और असंबंधित कामों के बीच `/clear` इस्तेमाल करें। दस्तावेज़ों के अनुसार विंडो भरने से पहले बातचीत अपने-आप भी compact हो जाती है, इसलिए हाथ से compact करना यह तय करने के लिए है कि क्या बचे।

**CLAUDE.md बनाम auto memory।** CLAUDE.md आपकी है: कोडिंग मानक, वर्कफ़्लो, आर्किटेक्चर। Auto memory वे नोट हैं जो Claude आपके सुधारों से ख़ुद लिखता है। दायरों और लोड सीमाओं के लिए memory दस्तावेज़ देखें, और हमारी [CLAUDE.md सेटअप गाइड](@guide:claude-md-project-setup) भी।

**जिन नियमों में अपवाद नहीं हो सकते,** उनकी जगह deny नियमों, सैंडबॉक्सिंग या हुक में है, प्रॉम्प्ट में नहीं। मॉडल का विवेक ग़लत हो सकता है; दस्तावेज़ auto मोड के बारे में ख़ुद यही कहते हैं।

**यह सलाह कब लागू नहीं होती।** यह पन्ना टर्मिनल CLI के बारे में है। डेस्कटॉप, वेब और IDE वर्शनों का लेआउट अलग है। साथ ही, प्लान, उपलब्धता और डिफ़ॉल्ट खाते और संगठन के हिसाब से बदलते हैं।

## अक्सर पूछे जाने वाले सवाल

### क्या मुझे पहले Git आना चाहिए?

इतना काफ़ी है कि आप commit कर सकें और diff देख सकें। शुरू करने से पहले commit करें ताकि अनडू कर सकें, और जो Git कमांड समझ न आए उसे Claude से समझाने को कहें।

### `/clear` और `/compact` में क्या अंतर है?

`/clear` ख़ाली कॉन्टेक्स्ट के साथ नई बातचीत शुरू करता है। `/compact` वही बातचीत रखता है पर जगह बनाने के लिए उसका सारांश बना देता है। असंबंधित कामों के बीच `/clear` और एक लंबे काम के भीतर `/compact` इस्तेमाल करें।

### जो बातचीत मैंने clear कर दी, उसे वापस कैसे लाऊँ?

`/resume` इस्तेमाल करें, या `claude -r` से शुरू करें। `claude -c` मौजूदा डायरेक्टरी की सबसे ताज़ा बातचीत जारी रखता है।

### क्या उसे कमांड चलाने देना सुरक्षित है?

यह अनुमति मोड और आपके deny नियमों पर निर्भर करता है। जो मंज़ूर करने को कहा जाए उसे पढ़ें, गोपनीय जानकारी पहुँच से बाहर रखें, और commit से पहले diff व टेस्ट देखें।

### मेरी कमांड सूची इस पन्ने से अलग क्यों है?

कमांड वर्शन, प्लेटफ़ॉर्म, प्लान, प्लगइन और स्किल के हिसाब से बदलते हैं। असली सूची के लिए अपने सेशन में `/help` या `/` टाइप करें।

## स्रोत

अंतिम बार जाँचा गया: 2026-12-02।

- [Claude Code docs: Quickstart](https://code.claude.com/docs/en/quickstart)
- [Claude Code docs: Commands reference](https://code.claude.com/docs/en/commands.md)
- [Claude Code docs: Best practices](https://code.claude.com/docs/en/best-practices.md)
- [Claude Code docs: How Claude remembers your project (CLAUDE.md)](https://code.claude.com/docs/en/memory)

## संबंधित

- [Claude Code गाइड](@guide:claude-code)
- [CLAUDE.md प्रोजेक्ट सेटअप](@guide:claude-md-project-setup)
- [कॉन्टेक्स्ट विंडो क्या है](@guide:context)
- [AI मॉडल कैसे चुनें](@guide:choosing-an-ai-model)
- [MCP क्या है](@guide:mcp)

## प्रिंट योग्य चेकलिस्ट {#print}

### पहला सेशन

- [ ] प्रोजेक्ट एक Git रिपॉज़िटरी में है और commit किया हुआ है।
- [ ] मैंने Claude Code आधिकारिक, मौजूदा निर्देशों से इंस्टॉल किया।
- [ ] मैंने उसे प्रोजेक्ट फ़ोल्डर से `claude` चलाकर शुरू किया।
- [ ] मैंने पहले प्रोजेक्ट का सिर्फ़ पढ़ने वाला ओवरव्यू माँगा।
- [ ] मैंने `/init` चलाया और बनी हुई CLAUDE.md संपादित की।
- [ ] मैंने एक छोटा बदलाव किया और diff की समीक्षा की।

### कमांड (मौजूदा सूची के लिए `/help` टाइप करें)

| कमांड | उपयोग |
| --- | --- |
| `/help` | कमांड सूचीबद्ध करता है |
| `/init` | शुरुआती CLAUDE.md बनाता है |
| `/clear` | नए काम के लिए नए सिरे से शुरू करता है |
| `/compact` | लंबे सेशन का सारांश बनाता है |
| `/model` | मॉडल चुनता है |

### कोड के लिए प्रॉम्प्ट पैटर्न

```text
Goal: [what should work]
Symptom or context: [what happens now]
Files: [relevant paths]
Boundaries: [what not to touch]
Verify: [which tests or commands to run]
```

बड़े कामों के लिए जोड़ें: "Propose a plan first. Do not edit anything yet."

### सुरक्षा

- [ ] बड़े बदलावों से पहले commit करें; प्रयोगों के लिए ब्रांच इस्तेमाल करें।
- [ ] मंज़ूरी से पहले हर कमांड पढ़ें, ख़ासकर मिटाने, sudo और इंस्टॉल के।
- [ ] टूल जिन फ़ाइलों को पढ़ सकता है उनमें कोई गोपनीय जानकारी नहीं; एनवायरनमेंट वेरिएबल इस्तेमाल करें।
- [ ] commit से पहले टेस्ट चलाएँ और `git diff` पढ़ें।
- [ ] इश्यू और वेब पन्नों के अविश्वसनीय टेक्स्ट से सावधान रहें।

### कॉन्टेक्स्ट हल्का रखें

- [ ] असंबंधित कामों के बीच `/clear`।
- [ ] जब किसी लंबे काम का इतिहास भारी हो जाए तब `/compact`।
- [ ] CLAUDE.md छोटी और सही रखें।

कमांड और फ़ीचर बदलते रहते हैं। आधिकारिक दस्तावेज़ ही सच्चाई का स्रोत हैं।
