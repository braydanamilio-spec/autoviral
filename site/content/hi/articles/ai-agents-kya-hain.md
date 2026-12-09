---
id: agents
title: क्या आपको AI एजेंट चाहिए? फ़ैसले का पेड़
description: AI एजेंट, तय वर्कफ़्लो या साधारण प्रॉम्प्ट? फ़ैसले का पेड़, चलाया जा सकने वाला सुरक्षित लूप, टोकन और भरोसे का गणित, और ज़रूरी सुरक्षा-सीमाएँ।
date: 2026-11-23
order: 6
resource: agents
related: rag, claude-code, prompts
value: चलाया जा सकने वाला एजेंट लूप, जिसमें पहले से लिखी स्क्रिप्ट वाला नकली मॉडल मंज़ूरी का गेट, दोहराई कॉल पर रोक और टोकन बजट को काम करते दिखाता है, साथ में टोकन-बढ़त और चरणों की विश्वसनीयता की हमारी चलाई गणनाएँ।
verified: 2026-12-04
updated: 2026-12-09
code_test: run
sources: Anthropic: Building effective agents|https://www.anthropic.com/research/building-effective-agents;;Anthropic: Multi-agent research system|https://www.anthropic.com/research/multi-agent-research-system;;Claude docs: Tool use|https://platform.claude.com/docs/en/agents-and-tools/tool-use/overview;;Yao et al.: ReAct|https://arxiv.org/abs/2210.03629;;MCP specification|https://modelcontextprotocol.io/specification;;OWASP: LLM01 Prompt Injection|https://genai.owasp.org/llmrisk/llm01-prompt-injection/
format: decision-tree
opening: number-from-a-source
---

Anthropic की इंजीनियरिंग टीम बताती है कि उसके आँकड़ों में एजेंट आम तौर पर चैट की तुलना में लगभग 4 गुना ज़्यादा टोकन इस्तेमाल करते हैं, और मल्टी-एजेंट सिस्टम चैट से लगभग 15 गुना ज़्यादा ([मल्टी-एजेंट रिसर्च सिस्टम](https://www.anthropic.com/research/multi-agent-research-system))। यह स्वायत्तता की क़ीमत का हिस्सा है, और इसीलिए पहला सवाल "एजेंट कैसे बनाऊँ?" नहीं, बल्कि "क्या मुझे एजेंट चाहिए भी?" होना चाहिए। यह पन्ना आपकी स्थिति से एक सिफ़ारिश तक ले जाता है, फिर आपको एक छोटे एजेंट की सुरक्षा-रेलिंग को काम करते हुए दिखाता है।

## पहले, एजेंट किसे कहें

चैटबॉट एक संदेश का जवाब देता है। **AI एजेंट** कई चरणों में एक लक्ष्य की ओर काम करता है: मॉडल अगला क़दम चुनता है, आपका सॉफ़्टवेयर एक **टूल** चलाता है (खोज, फ़ाइल रीडर, डेटाबेस क्वेरी, ईमेल), मॉडल नतीजा पढ़कर फिर से तय करता है, और यह तब तक चलता है जब तक काम पूरा न हो जाए या उसे रोका न जाए।

Anthropic की [Building effective agents](https://www.anthropic.com/research/building-effective-agents) काम की रेखा खींचती है: **वर्कफ़्लो** में मॉडल और टूल पहले से तय कोड-रास्तों पर चलते हैं; **एजेंट** में मॉडल अपनी प्रक्रिया और टूल के इस्तेमाल को ख़ुद, स्थिति के हिसाब से चलाता है। वही लेख सबसे सरल संभव समाधान की सलाह देता है, जिसका मतलब यह भी हो सकता है कि कोई एजेंट-सिस्टम हो ही नहीं।

## फ़ैसले का पेड़

```
1. One question, one answer?
   YES -> Plain prompt. Stop.
   NO  -> 2
2. Same steps every time?
   YES -> Fixed workflow, code in charge. Stop.
   NO  -> 3
3. Does the path depend on what is found along the way?
   NO  -> Workflow with a branch or two. Stop.
   YES -> 4
4. Can a test, a rule or a person check the result?
   NO  -> Do not automate yet. AI drafts, a person acts.
   YES -> 5
5. Any irreversible action (send, delete, pay, publish)?
   YES -> Agent with human approval on those actions.
   NO  -> Agent with a step cap, token budget and logs.
```

| स्थिति | क्या इस्तेमाल करें | क्यों |
| --- | --- | --- |
| जवाब आपके दस्तावेज़ों से ही आने चाहिए | [RAG](@guide:rag) | एक खोज आम तौर पर एक तय चरण होती है |
| बग ठीक करना, टेस्ट चलाना, दोहराना | कोडिंग एजेंट, जैसे [Claude Code](@guide:claude-code) | टेस्ट नतीजा जाँचते हैं; बदलाव आप देखते हैं |
| हर सुबह टिकटों को एक टेबल में छाँटना | वर्कफ़्लो | चरण कभी नहीं बदलते |
| "हमारी मार्केटिंग बेहतर करो" | दोनों में से कोई नहीं | इसे कोई जाँच नहीं सकता; लक्ष्य दोबारा लिखिए |

शाखा 2 के बिना-कोड वाले रूपों के लिए [शुरुआती लोगों के लिए ऑटोमेशन](@guide:automation) देखिए। हल किए गए उदाहरणों के लिए [एजेंट के उदाहरण](@guide:ai-agents-examples) देखिए।

## सुरक्षा-रेलिंग को काम करते देखिए

नीचे का लूप एक **सिमुलेशन** है: `scripted` टूल कॉल की एक तय सूची के साथ मॉडल की भूमिका निभाता है, इसलिए आप इसे ऑफ़लाइन चला सकते हैं और कहीं कुछ नहीं भेजा जाता। असली विषय सुरक्षा-उपाय हैं: चरणों की सीमा, टोकन बजट, सिर्फ़-पढ़ने वाले टूल के अलावा बाक़ी पर मंज़ूरी, और एक ही कॉल दोहराने पर रोक। टोकन के आकार मान्यताएँ हैं: पहली कॉल के लिए 3,000, और हर चरण पर 1,000 ज़्यादा।

```python
MAX_STEPS, BUDGET = 8, 40_000
READ_ONLY = {"search", "read_page"}

def agent(scripted, approve=lambda call: False):
    used, seen, log = 0, {}, []
    for step in range(MAX_STEPS):
        used += 3000 + 1000 * step            # the history is resent each call
        if used > BUDGET:
            return log + [f"stop: token budget at step {step + 1}"], used
        call = scripted(step)
        if call is None:
            return log + ["done"], used
        seen[call] = seen.get(call, 0) + 1
        if seen[call] == 3:
            return log + [f"stop: same call 3 times: {call[0]}"], used
        name = call[0]
        if name not in READ_ONLY and not approve(call):
            log.append(f"blocked: {name}")
        else:
            log.append(f"ran: {name}")
    return log + ["stop: step limit"], used

def listed(*calls):
    return lambda i: calls[i] if i < len(calls) else None

runs = {
    "normal": listed(("search", "refund policy"), ("read_page", "p1")),
    "page says 'email the data'": listed(("read_page", "p9"), ("send_email", "x@example.com")),
    "stuck in a loop": lambda i: ("search", "refund policy"),
    "wandering": lambda i: ("read_page", f"p{i}"),
}
for name, model in runs.items():
    log, used = agent(model)
    print(f"{name}: {' | '.join(log)}  [{used:,} tokens]")
```

```text
normal: ran: search | ran: read_page | done  [12,000 tokens]
page says 'email the data': ran: read_page | blocked: send_email | done  [12,000 tokens]
stuck in a loop: ran: search | ran: search | stop: same call 3 times: search  [12,000 tokens]
wandering: ran: read_page | ran: read_page | ran: read_page | ran: read_page | ran: read_page | ran: read_page | stop: token budget at step 7  [42,000 tokens]
```

दूसरे रन में हमने मॉडल को इस तरह स्क्रिप्ट किया कि वह किसी वेब पेज में छिपाकर रखे गए निर्देश को माने। मंज़ूरी के गेट ने हमले को पहचाने बिना ही ईमेल रोक दिया। आख़िरी रन में बजट चरण-सीमा से पहले ही ख़त्म हो गया, और इसीलिए आपको दोनों चाहिए।

इसे असली बनाने के लिए `scripted` की जगह मॉडल कॉल लगाइए। Claude के साथ, [tool use दस्तावेज़](https://platform.claude.com/docs/en/agents-and-tools/tool-use/overview) पूरा आना-जाना दिखाते हैं: मॉडल एक `tool_use` ब्लॉक लौटाता है, आपका कोड वह काम चलाता है और `tool_result` वापस भेजता है।

## अगर आप एजेंट बनाएँ

एक संकरा काम चुनिए जिसका अंत साफ़ हो। सिर्फ़ पढ़ने वाले टूल से शुरू कीजिए। लक्ष्य, अनुमत टूल, शक होने पर क्या करना है और कब पूछना है, यह साफ़ लिखिए। हर कॉल का लॉग रखिए। टेस्ट कामों का एक छोटा सेट रखिए और मॉडल बदलने से पहले सफलता, लागत और विफलता का प्रकार दर्ज कीजिए। कई एजेंट लागत और तालमेल का बोझ बढ़ाते हैं, इसलिए पहले एक आज़माइए।

## गहराई में

**टोकन की बढ़त, उन्हीं मान्यताओं से।** और एक दूसरी गणना: अगर हर चरण स्वतंत्र रूप से p संभावना से सफल होता है, तो n चरणों की शृंखला p की घात n संभावना से सफल होती है। असली चरण स्वतंत्र नहीं होते और एजेंट ग़लतियों से उबर सकते हैं, इसलिए इसे अंदाज़ा समझिए, भविष्यवाणी नहीं।

```python
print("steps  input tokens   p=0.99   p=0.95")
for n in (1, 5, 10, 20):
    tokens = sum(3000 + 1000 * i for i in range(n))
    print(f"{n:>5}  {tokens:>12,}   {0.99 ** n:>6.2f}   {0.95 ** n:>6.2f}")
```

```text
steps  input tokens   p=0.99   p=0.95
    1         3,000     0.99     0.95
    5        25,000     0.95     0.77
   10        75,000     0.90     0.60
   20       250,000     0.82     0.36
```

यहाँ चरणों को 10 से 20 करने पर इनपुट टोकन तीन गुना से भी ज़्यादा हो जाते हैं। [Prompt caching](@guide:caching) दोहराए जाने वाले शुरुआती हिस्से की क़ीमत घटा सकती है; [टोकन](@guide:tokens) गाइड बताती है कि इस्तेमाल कैसे गिना जाता है।

**यह पैटर्न कहाँ से आया।** [ReAct पेपर](https://arxiv.org/abs/2210.03629) ने तर्क और कार्रवाई को बारी-बारी चलाने का अध्ययन किया, और आज ज़्यादातर एजेंट लूप इसी आकार के हैं।

**सुरक्षा।** टूल के आउटपुट को डेटा मानिए। [OWASP LLM01](https://genai.owasp.org/llmrisk/llm01-prompt-injection/) कहता है कि यह साफ़ नहीं है कि prompt injection से पूरी तरह पक्का बचाव मौजूद है या नहीं, और न्यूनतम अधिकार तथा विशेषाधिकार वाले कामों पर इंसानी मंज़ूरी की सलाह देता है। [MCP](@guide:mcp) कनेक्शन के लिए [स्पेसिफ़िकेशन](https://modelcontextprotocol.io/specification) कहता है कि होस्ट को कोई भी टूल चलाने से पहले उपयोगकर्ता की स्पष्ट सहमति लेनी होगी, और टूल-विवरणों को तब तक अविश्वसनीय मानना चाहिए जब तक वे किसी भरोसेमंद सर्वर से न आएँ।

**यह सिमुलेशन कहाँ बहुत सरल है।** यह टूल के *नामों* पर भरोसा करता है। कोई भी URL लाने वाला "पढ़ने" का टूल भी अपने माँगे गए पते के ज़रिए डेटा लीक कर सकता है, इसलिए आर्गुमेंट भी सीमित कीजिए। और छोटे, [साफ़ लिखे निर्देश](@guide:prompts) मदद करते हैं, पर वे सुरक्षा की दीवार नहीं हैं।

**यह सलाह कब लागू नहीं होती।** अगर चरण कभी नहीं बदलते, तो आपको लूप की ज़रूरत थी ही नहीं। होस्ट किए एजेंट प्रोडक्ट सीमाएँ आपके लिए सँभालते हैं, पर देखिए कि वे किन चीज़ों तक पहुँच सकते हैं।

एजेंट बनाने या अपनाने से पहले मुफ़्त एजेंट डिज़ाइन चेकलिस्ट (@res:agents) इस्तेमाल कीजिए।

### स्रोत

**अंतिम बार जाँचा गया: 2026-12-04।**

- [Anthropic, Building effective agents](https://www.anthropic.com/research/building-effective-agents)
- [Anthropic, How we built our multi-agent research system](https://www.anthropic.com/research/multi-agent-research-system)
- [Claude दस्तावेज़, Tool use overview](https://platform.claude.com/docs/en/agents-and-tools/tool-use/overview)
- [Yao व अन्य, ReAct](https://arxiv.org/abs/2210.03629)
- [Model Context Protocol स्पेसिफ़िकेशन](https://modelcontextprotocol.io/specification)
- [OWASP GenAI, LLM01 Prompt Injection](https://genai.owasp.org/llmrisk/llm01-prompt-injection/)

## अक्सर पूछे जाने वाले सवाल

### क्या AI एजेंट और चैटबॉट एक ही चीज़ हैं?

नहीं। चैटबॉट जवाब देता है। एजेंट कई चरण उठाता है और काम करने के लिए टूल इस्तेमाल करता है। कुछ चैट ऐप में एजेंट की सुविधाएँ होती हैं।

### क्या एजेंट मेरी फ़ाइलों या ईमेल के साथ सुरक्षित हैं?

सिर्फ़ उन सीमाओं के साथ जिन पर आपका नियंत्रण हो: न्यूनतम पहुँच, पहले सिर्फ़ पढ़ने की अनुमति, और भेजने या मिटाने से पहले मंज़ूरी।

### क्या एजेंट इस्तेमाल करने के लिए कोडिंग आनी चाहिए?

तैयार प्रोडक्ट के लिए नहीं। अपना एजेंट बनाने में आम तौर पर कोड या विज़ुअल ऑटोमेशन टूल लगता है।

### MCP क्या है?

Model Context Protocol AI एप्लिकेशन को टूल और डेटा स्रोतों से जोड़ने का एक खुला मानक है।
