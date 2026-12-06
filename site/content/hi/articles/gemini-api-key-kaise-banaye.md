---
id: get-api-key
title: Gemini API key या Claude key सुरक्षित तरीक़े से कैसे पाएँ
seo_title: Gemini API key और Claude key कैसे बनाएँ
description: Google AI Studio में Gemini API key या Console में Claude key कैसे बनाएँ: आधिकारिक चरण, बिलिंग और डेटा शर्तें, सीमाएँ और पहली जाँच।
order: 239
category: workflows
tags: API key|AI सुरक्षा|Gemini API
tagkeys: api-keys|ai-security
flow: प्रदाता चुनें>शर्तें पढ़ें>key बनाएँ>उसे सीमित करें>वेरिएबल सेट करें
glance: कहाँ=सिर्फ़ आधिकारिक कंसोल|Claude चैट प्लान=API से अलग बिल होता है|पहला नियम=key कभी चैट में न चिपकाएँ
anchors: Gemini API key कैसे पाएँ|Gemini API key|Claude API key|API key बनाएँ
sources: Gemini API: API key का उपयोग|https://aistudio.google.com/docs/api-key;;Gemini API: बिलिंग|https://aistudio.google.com/docs/billing;;Gemini API की अतिरिक्त शर्तें|https://aistudio.google.com/docs/terms;;Claude दस्तावेज़: API key पाएँ|https://platform.claude.com/docs/en/get-api-key;;Claude दस्तावेज़: authentication|https://platform.claude.com/docs/en/manage-claude/authentication;;Claude दस्तावेज़: developer API keys|https://platform.claude.com/docs/en/manage-claude/api-keys;;Claude सहायता: पेड प्लान और API का बिल अलग होता है|https://support.claude.com/en/articles/9876003-i-have-a-paid-claude-subscription-pro-max-team-or-enterprise-plans-why-do-i-have-to-pay-separately-to-use-the-claude-api-and-console;;Claude सहायता: API key की अच्छी आदतें|https://support.claude.com/en/articles/9767949-api-key-best-practices-keeping-your-keys-safe-and-secure
related: api-key-safety, what-is-api, ai-on-phone, gemini-beginner-guide, rate-limit-429
level: शुरुआती
value: दोनों प्रदाताओं के key बनाने के चरण साथ-साथ, और key बनाने से पहले व ठीक बाद लिए जाने वाले फ़ैसले।
format: mini-project-walkthrough
opening: direct-answer
date: 2027-03-10
publish_at: 2027-03-10T04:00
verified: 2026-12-05
approved: 2026-12-05 owner standing rule 2026-12-04: web articles publish when QA passes; translation reviewed by a separate AI agent (owner decision 2026-12-05 relayed by coordinating session: no native review)
---

Gemini API key पाने का तरीक़ा यह है: **Google AI Studio में साइन इन करें, उसका [API keys पेज](https://aistudio.google.com/apikey) खोलें, key बनाएँ, उसे सीमित करें और अपने कोड के बाहर रखें**। Claude के लिए Claude Console में साइन इन करें, API keys पेज खोलें, Create key चुनें, उसकी समाप्ति तारीख़ और दायरा तय करें, और उसे तुरंत कॉपी करें क्योंकि वह सिर्फ़ एक बार दिखाई जाती है। नीचे के हिस्से बताते हैं कि रास्ते में क्या तय करना है, ताकि key बाद में आपको चौंकाए नहीं।

बटन के नाम और स्क्रीन बदलते रहते हैं। जहाँ यह पेज और प्रदाता का पेज मेल न खाएँ, वहाँ प्रदाता की बात मानें।

## पहले तय करें कि आपको key चाहिए भी या नहीं

key किसी प्रोग्राम को मॉडल बुलाने देती है। अपनी स्क्रिप्ट चलाने के लिए, या key माँगने वाले किसी टूल को जोड़ने के लिए आपको इसकी ज़रूरत है। ऐप या वेबसाइट पर चैट करने के लिए इसकी ज़रूरत नहीं। अगर यह विचार नया है, तो पहले [API क्या है](@guide:what-is-api) पढ़ें। अगर आप बस चैट में Gemini आज़माना चाहते हैं, तो [Gemini शुरुआती गाइड](@guide:gemini-beginner-guide) आसान शुरुआत है।

| सवाल | Gemini API | Claude API |
| --- | --- | --- |
| key कहाँ बनती है | Google AI Studio | Claude Console |
| टूल कौन-सा वेरिएबल पढ़ते हैं | `GEMINI_API_KEY` या `GOOGLE_API_KEY` | `ANTHROPIC_API_KEY` |
| बिलिंग | मुफ़्त स्तर मौजूद है; पेड स्तर के लिए बिलिंग चाहिए | Claude चैट प्लान से अलग |
| key को सीमित करना | Gemini API तक सीमित करें, और स्रोत (origin) के आधार पर | समाप्ति तारीख़ और workspace दायरा |

## क्लिक करने से पहले ये जाँचें

- **उम्र और शर्तें।** Google की [Gemini API शर्तों](https://aistudio.google.com/docs/terms) के अनुसार उपयोगकर्ता की उम्र 18 साल या उससे अधिक होनी चाहिए। आप जो भी प्रदाता चुनें, उसकी मौजूदा शर्तें पढ़ें।
- **आपके प्रॉम्प्ट का क्या होता है।** बिना भुगतान वाली Gemini सेवाओं पर Google कहता है कि वह प्रॉम्प्ट और जवाबों का उपयोग अपने उत्पाद सुधारने में करता है, इंसानी समीक्षक उन्हें पढ़ सकते हैं, और आपको संवेदनशील, गोपनीय या निजी जानकारी नहीं भेजनी चाहिए। पेड सेवाओं में व्यवहार अलग है। शर्तों में EEA, स्विट्ज़रलैंड और UK के उपयोगकर्ताओं के लिए अपने नियम हैं। शर्तें यह भी कहती हैं कि वहाँ के उपयोगकर्ताओं के लिए ऐप या API client उपलब्ध कराते समय सिर्फ़ पेड सेवाएँ ही इस्तेमाल की जा सकती हैं।
- **भुगतान कौन करता है।** [Claude के सहायता केंद्र](https://support.claude.com/en/articles/9876003-i-have-a-paid-claude-subscription-pro-max-team-or-enterprise-plans-why-do-i-have-to-pay-separately-to-use-the-claude-api-and-console) के अनुसार API का उपयोग पेड चैट प्लान से अलग बिल होता है। कुछ प्लान में API क्रेडिट शामिल हो सकता है, इसलिए देखें कि आपके प्लान में क्या लिखा है।
- **किसका अकाउंट।** दफ़्तर या स्कूल का अकाउंट key बनाने पर रोक लगा सकता है, या मंज़ूरी माँग सकता है। दफ़्तर के डेटा के लिए निजी key इस्तेमाल करने के बजाय पहले पूछें।

## Gemini API key पाएँ

1. पता टाइप करके या बुकमार्क से Google AI Studio पर जाएँ और साइन इन करें।
2. API keys पेज खोलें। [आधिकारिक key गाइड](https://aistudio.google.com/docs/api-key) के अनुसार keys वहीं बनती हैं। अगर आपका Google Cloud प्रोजेक्ट पहले से है, तो शायद उसे पहले AI Studio में import करना पड़े।
3. key बनाएँ और प्रोजेक्ट चुनें या पुष्टि करें। अगर स्क्रीन अनुमति दे, तो ऐसा नाम दें जो बताए कि यह किस काम की है।
4. key को password manager या secrets manager में कॉपी करें। उसे नोट ऐप, ईमेल ड्राफ़्ट या खुद को भेजी चैट में न छोड़ें।
5. उसकी पाबंदियाँ जाँचें।

Google की गाइड कहती है कि AI Studio में बनी नई keys "auth keys" होती हैं, जो एक service account से जुड़ी होती हैं और default रूप से Gemini API तक सीमित रहती हैं। वह यह भी कहती है कि पुरानी शैली की बिना पाबंदी वाली keys अस्वीकार कर दी जाती हैं। अगर आप कोई पुरानी key दोबारा इस्तेमाल करें और कॉल विफल हों, तो सबसे पहले यही देखें। बिना पाबंदी वाली key के लिए गाइड दिखाती है कि उसे सिर्फ़ Gemini API तक कैसे सीमित करें। Google Cloud के credentials पेज से आप यह भी सीमित कर सकते हैं कि कौन-से IP पते या ऐप key इस्तेमाल करें।

लागत के बारे में, [बिलिंग पेज](https://aistudio.google.com/docs/billing) कहता है कि नए अकाउंट कुछ मॉडल और सीमाओं वाले मुफ़्त स्तर पर शुरू होते हैं। पेड स्तर पर जाने के लिए बिलिंग अकाउंट जोड़ना पड़ता है, और जाँच के समय पेज पर कम-से-कम 5 अमेरिकी डॉलर या उसके बराबर की अग्रिम राशि लिखी थी। पेज खर्च की सीमा (spend cap) भी समझाता है, और कहता है कि बिलिंग डेटा देर से आने के कारण शुल्क प्रोजेक्ट की सीमा से आगे निकल सकते हैं। सीमा देरी से लगने वाला ब्रेक है, दीवार नहीं।

## Claude API key पाएँ

1. [Claude Console](https://platform.claude.com/) में साइन इन करें, या वहीं अकाउंट बनाएँ।
2. API keys पेज खोलें।
3. **Create key** चुनें। [आधिकारिक चरण](https://platform.claude.com/docs/en/get-api-key) बताते हैं कि dialog पहले जुड़ने के दूसरे तरीक़े सुझा सकता है।
4. key का नाम रखें, फिर चुनें कि वह कितने समय तक चले, किसकी ओर से काम करे और किस workspace पर लागू हो।
5. तुरंत कॉपी करें। Console पूरी key सिर्फ़ एक बार दिखाता है। खो जाए तो नई बनाएँ।

[key संदर्भ](https://platform.claude.com/docs/en/manage-claude/api-keys) के अनुसार बनने के बाद समाप्ति तारीख़ बदली नहीं जा सकती। सप्ताहांत के प्रयोग के लिए छोटी अवधि चुनें। जो काम बिना निगरानी चलेगा, उसके लिए बिना समाप्ति वाला विकल्प चुनने से पहले तय करें कि key कौन बदलता रहेगा (rotate)। वही संदर्भ सिर्फ़ आपके चलाए टूल के लिए personal key, और साझा या बिना निगरानी वाले काम के लिए service account key की सलाह देता है।

अगर Create key बटन ग़ायब है या धुँधला है, तो हो सकता है आपकी भूमिका अनुमति न देती हो, या संगठन के admin ने key बनाना बंद कर रखा हो। उनसे पूछें। सहकर्मी की key उधार न लें।

यह भी हो सकता है कि आपको लंबे समय चलने वाली key की ज़रूरत ही न हो। [Anthropic का authentication पेज](https://platform.claude.com/docs/en/manage-claude/authentication) कहता है कि अपने कंप्यूटर पर आप key बनाने के बजाय उसके command-line टूल से साइन इन कर सकते हैं। ध्यान रहे कि सेट किया हुआ `ANTHROPIC_API_KEY` उस साइन-इन पर प्राथमिकता पाता है।

## key अपने प्रोग्राम को दें

दोनों प्रदाता environment variables का दस्तावेज़ देते हैं। bash या zsh में यह कमांड मान को स्क्रीन पर दिखाए बिना और कमांड इतिहास में लिखे बिना पढ़ती है:

```bash
read -rs GEMINI_API_KEY
export GEMINI_API_KEY
```

पहली पंक्ति के बाद key चिपकाएँ और Enter दबाएँ। Claude के लिए दोनों पंक्तियों में `ANTHROPIC_API_KEY` लिखें। वेरिएबल सिर्फ़ उसी टर्मिनल सेशन तक रहता है, जो प्रयोग करते समय अच्छी बात है। Windows पर इसे environment variables सेटिंग से सेट करें और नया टर्मिनल खोलें।

Gemini की तरफ़ एक जाल है: Google कहता है कि अगर `GOOGLE_API_KEY` और `GEMINI_API_KEY` दोनों सेट हों, तो `GOOGLE_API_KEY` जीतती है। उसमें पड़ा पुराना मान नई key को खराब दिखा सकता है।

वेरिएबल को छापे बिना यह पुष्टि करने के लिए कि वह मौजूद है, चलाएँ:

```bash
test -n "$GEMINI_API_KEY" && echo "set" || echo "missing"
```

इससे बस यह साबित होता है कि वेरिएबल खाली नहीं है। यह साबित नहीं होता कि key मान्य है। उसके लिए प्रदाता की अपनी quickstart, जैसे [Get started with Claude](https://platform.claude.com/docs/en/get-started), बहुत छोटे अनुरोध के साथ अपनाएँ। कोई भी library [Python virtual environment](@guide:python-venv) के अंदर install करें, ताकि आपका सिस्टम साफ़ रहे।

key को एक सेशन से ज़्यादा समय तक रखना, `.env` फ़ाइल इस्तेमाल करना, उसे Git से बाहर रखना और लीक होने पर निपटना अलग विषय हैं। ये चरण-दर-चरण [API key सुरक्षित कैसे रखें](@guide:api-key-safety) में बताए गए हैं। पहला commit करने से पहले इसे पढ़ें।

## जब पहली कॉल विफल हो

| आपको क्या दिखता है | कहाँ देखें |
| --- | --- |
| Authentication त्रुटि | वेरिएबल खाली, ग़लत नाम, अतिरिक्त space, समाप्त या बंद की गई key |
| Permission त्रुटि | भूमिका, workspace या key की पाबंदियाँ |
| workspace header का नाम लेने वाली त्रुटि | पूरे संगठन के दायरे वाली Claude key |
| बहुत ज़्यादा अनुरोध | आपके स्तर की rate limit या quota |
| बिलिंग या क्रेडिट का संदेश | उस प्रोजेक्ट या अकाउंट का बिलिंग सेटअप |

बार-बार "बहुत ज़्यादा अनुरोध" वाले जवाब के लिए [429 rate limit और backoff](@guide:rate-limit-429) देखें। मदद माँगते समय त्रुटि का प्रकार और request ID भेजें, key कभी नहीं।

## गहराई में

**हर उपयोग के लिए अलग key।** परीक्षण और असली काम की अलग keys होने से आप एक को बंद कर सकते हैं और दूसरी चलती रहती है। Anthropic का [best practices लेख](https://support.claude.com/en/articles/9767949-api-key-best-practices-keeping-your-keys-safe-and-secure) यह सुझाता है, साथ ही usage और log पेज देखते रहने को भी।

**तीसरे पक्ष के टूल।** किसी और की वेबसाइट या ऐप में key चिपकाने से उन्हें आपके अकाउंट पर खर्च करने की ताक़त मिल जाती है। Anthropic सलाह देता है कि ऐसा तभी करें जब आप डेवलपर पर भरोसा करते हों। अजनबियों से मुफ़्त या सस्ती key का प्रस्ताव मिले तो दूर हट जाएँ।

**key को कभी ऐप के साथ न भेजें।** Google की गाइड कहती है कि web या mobile ऐप में key hard-code न करें। ऐप और प्रदाता के बीच अपना सर्वर रखें।

**loop चलाने से पहले अंदाज़ा लगाएँ।** दोबारा कोशिश करने वाली या तय समय पर चलने वाली स्क्रिप्ट एक परीक्षण से बहुत ज़्यादा खपत कर सकती है। जानें कि [टोकन कैसे गिने जाते हैं](@guide:tokens) और [agent का खर्च क्यों बढ़ता है](@guide:agent-cost)। कुछ भी बिना निगरानी छोड़ने से पहले आपके अकाउंट में जो खर्च सीमा मिलती है, वह सेट करें।

**जो इस्तेमाल न हो उसे हटाएँ।** Claude Console आपको key disable करने देता है, जिसे वापस लिया जा सकता है, या delete करने देता है, जो स्थायी है। Google सलाह देता है कि इस्तेमाल में चल रही पुरानी key को बंद करने से पहले नई key बनाकर लगा दें। अगर key लीक हो चुकी है, तो सेवा चालू रखने से ज़्यादा गति को महत्त्व दें।

## अक्सर पूछे जाने वाले सवाल

### क्या Gemini API key मुफ़्त है?

Google सीमित मॉडल और rate limit वाला एक मुफ़्त स्तर बताता है। सीमाएँ और पात्रता बदल सकती हैं, इसलिए भरोसा करने से पहले अपने अकाउंट का बिलिंग पेज पढ़ें।

### क्या पेड Claude चैट प्लान में API key शामिल है?

API का बिल पेड चैट प्लान से अलग होता है। keys आप Claude Console में बनाते हैं। देखें कि आपके प्लान में कोई API क्रेडिट शामिल है या नहीं।

### मैंने Claude key कॉपी किए बिना विंडो बंद कर दी। क्या उसे दोबारा देख सकता हूँ?

नहीं। पूरी key एक बार दिखती है। बेकार पड़ी key को delete करें और दूसरी बनाएँ।

### क्या एक ही key दो कंप्यूटरों पर चला सकते हैं?

तकनीकी रूप से चलती है, पर अलग-अलग keys को ट्रैक करना और बंद करना आसान है। हर व्यक्ति को उसकी अपनी key दें।

### क्या कोड debug कराने के लिए key chatbot में चिपका दूँ?

नहीं। उसकी जगह placeholder लिखें। अगर पहले ही चिपका चुके हैं, तो नई key बनाएँ और पुरानी को हटा दें।
