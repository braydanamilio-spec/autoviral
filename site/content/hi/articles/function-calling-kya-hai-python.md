---
id: function-calling
title: Function Calling (Tool Use) क्या है: Python के साथ
description: मॉडल आपका फ़ंक्शन नहीं चलाता। वह माँगता है, आपका कोड चलाकर नतीजा लौटाता है। सुरक्षा जाँचों वाला, चलने लायक stdlib टूल लूप।
order: 208
category: agents-tools
tags: function calling|tool use|AI एजेंट
tagkeys: function-calling|tool-use|ai-agent
flow: टूल का वर्णन करें>मॉडल कॉल माँगता है>अनुरोध जाँचें>अपना कोड चलाएँ>नतीजा लौटाएँ
glance: कोड कौन चलाता है=आपका ऐप|कॉल और नतीजे की कड़ी=एक call id|ज़रूरी=जाँचें और चक्करों की सीमा
anchors: function calling क्या है|LLM tool use|function calling कैसे काम करता है|AI से फ़ंक्शन कॉल
sources: Claude: tool use overview|https://platform.claude.com/docs/en/agents-and-tools/tool-use/overview;;Claude: define tools|https://platform.claude.com/docs/en/agents-and-tools/tool-use/define-tools;;Claude: handle tool calls|https://platform.claude.com/docs/en/agents-and-tools/tool-use/handle-tool-calls;;OpenAI: function calling|https://developers.openai.com/api/docs/guides/function-calling;;Gemini API: function calling|https://aistudio.google.com/docs/function-calling
related: agents, structured-output, mcp-config-errors, mcp, prompt-injection
level: मध्यम
value: परखा हुआ ऑफ़लाइन टूल लूप जो समानांतर कॉल, अनजान टूल, विफल खोज और अस्वीकृत लेखन संभालता है, साथ में तीन API के फ़ील्ड नामों का नक़्शा।
format: explainer-deep
opening: definition-contrast
date: 2027-01-26
publish_at: 2027-01-26T04:00
verified: 2026-12-05
code_test: run
approved: 2026-12-05 owner standing rule 2026-12-04: web articles publish when QA passes; translation reviewed by a separate AI agent (owner decision 2026-12-05 relayed by coordinating session: no native review)
---

Function calling, जिसे tool use भी कहते हैं, भाषा मॉडल को आपके प्रोग्राम से फ़ंक्शन चलाने के लिए **पूछने** देता है। यह मॉडल को खुद चलाने नहीं देता। आप फ़ंक्शनों का वर्णन करते हैं, मॉडल एक नाम और आर्गुमेंट के साथ जवाब देता है, आपका कोड तय करता है कि चलाना है या नहीं, और आप नतीजा वापस भेजते हैं ताकि मॉडल जवाब पूरा कर सके।

यह फ़र्क़ अहम है। मॉडल प्रस्ताव देता है; कार्रवाई आपका ऐप करता है, और जो होता है उसकी ज़िम्मेदारी उसी की है।

## आना-जाना सीधे शब्दों में

मान लें ग्राहक सपोर्ट बॉट से पूछता है कि ऑर्डर A100 कहाँ है। मॉडल ने आपका डेटाबेस कभी नहीं देखा। लेन-देन ऐसे होता है:

1. आपका ऐप सवाल के साथ `get_order` टूल का वर्णन भेजता है।
2. मॉडल का जवाब असल में यह होता है: "`order_id` A100 के साथ `get_order` कॉल करो"।
3. आपका कोड ऑर्डर खोजता है।
4. आपका ऐप पिछले संदेशों और नतीजे के साथ नया अनुरोध भेजता है।
5. मॉडल जवाब लिखता है, या एक और टूल माँगता है।

चरण 2 से 4 दोहराए जा सकते हैं। वह लूप जो तब तक चलता है जब तक मॉडल माँगना बंद न करे, ज़्यादातर [AI एजेंट](@guide:agents) का केंद्र है।

यह [संरचित JSON आउटपुट](@guide:structured-output) से अलग है। संरचित आउटपुट आपको मिलने वाले **जवाब** को आकार देता है। Function calling बातचीत के बीच में **कार्रवाई का अनुरोध** है।

## टूल की परिभाषा में क्या होता है

परिभाषा के तीन हिस्से हैं: नाम, विवरण और पैरामीटरों का schema। Claude API में ये `name`, `description` और `input_schema` हैं। [दस्तावेज़](https://platform.claude.com/docs/en/agents-and-tools/tool-use/define-tools) के अनुसार टूल के प्रदर्शन में विस्तृत विवरण सबसे बड़ा कारक है, बाकियों से बहुत आगे।

कमज़ोर विवरण कहता है "ऑर्डर लाता है।" काम का विवरण बताता है कि टूल क्या लौटाता है, कब इस्तेमाल करना है, कब नहीं, और हर आर्गुमेंट कैसा दिखता है। उदाहरण:

```text
get_order: एक ऑर्डर को उसकी id से खोजें (एक अक्षर, फिर अंक)।
स्थिति और गंतव्य शहर लौटाता है। तब इस्तेमाल करें जब उपयोगकर्ता किसी खास
ऑर्डर के बारे में पूछे। ग्राहक के नाम से नहीं खोज सकता और कुछ नहीं बदलता।
```

पूरे सहायक के व्यवहार के नियम सिस्टम प्रॉम्प्ट में रखें, और किसी एक फ़ंक्शन के नियम उसी फ़ंक्शन के विवरण में।

## विचार वही, नामों के तीन सेट

ये नाम आधिकारिक पन्नों से 2026-12-05 को पढ़े गए। कॉपी करने से पहले पन्ना जाँचें।

| | [Claude API](https://platform.claude.com/docs/en/agents-and-tools/tool-use/handle-tool-calls) | [OpenAI Responses](https://developers.openai.com/api/docs/guides/function-calling) | [Gemini API](https://aistudio.google.com/docs/function-calling) |
| --- | --- | --- | --- |
| मॉडल माँगता है | `tool_use` ब्लॉक | `function_call` item | `function_call` step |
| आर्गुमेंट | `input` ऑब्जेक्ट | `arguments`, JSON स्ट्रिंग जिसे parse करना है | `arguments` |
| कॉल पहचानकर्ता | `id` | `call_id` | `id` |
| आपका जवाब | `tool_use_id` के साथ `tool_result` | `call_id` के साथ `function_call_output` | `call_id` के साथ `function_result` |

Claude API पर, जिस जवाब को क्लाइंट टूल चाहिए उसमें `stop_reason: "tool_use"` होता है। नतीजे ऐसे `user` संदेश में जाते हैं जो assistant संदेश के ठीक बाद आए। हर कॉल का एक नतीजा हो, और नतीजा-ब्लॉक किसी भी टेक्स्ट से पहले रखे जाएँ।

Claude **server tools** (सर्वर-पक्ष के टूल) भी देता है, जैसे वेब खोज, जो Anthropic की तरफ़ चलते हैं। यह लेख उन टूल के बारे में है जो आपके कोड में चलते हैं।

## एक टूल लूप जिसे आप चला सकते हैं

स्क्रिप्ट सिर्फ़ Python की मानक लाइब्रेरी इस्तेमाल करती है, न key न नेटवर्क। पहले से लिखा एक स्थानापन्न मॉडल की भूमिका निभाता है और Claude शैली के ब्लॉक इस्तेमाल करता है। वह एक साथ दो खोज माँगता है, फिर रद्दीकरण, फिर ऐसा टूल जो मौजूद नहीं।

```python
import json

ORDERS = {"A100": {"status": "shipped", "city": "Da Nang"}}
sent = []

def get_order(order_id):
    if order_id not in ORDERS:
        raise LookupError("no order with id " + order_id)
    return ORDERS[order_id]

def cancel_order(order_id):
    sent.append(order_id)
    return {"cancelled": order_id}

# name: (function, required string arguments, changes data?)
TOOLS = {
    "get_order": (get_order, ("order_id",), False),
    "cancel_order": (cancel_order, ("order_id",), True),
}

def run_tool(call, approve):
    def result(content, error=False):
        return {"type": "tool_result", "tool_use_id": call["id"],
                "content": content, "is_error": error}
    if call["name"] not in TOOLS:
        return result("unknown tool: " + call["name"], True)
    function, required, writes = TOOLS[call["name"]]
    args = call["input"]
    if (not isinstance(args, dict) or set(args) != set(required)
            or not all(isinstance(args[k], str) for k in required)):
        return result("expected string arguments: " + ", ".join(required), True)
    if writes and not approve(call["name"], args):
        return result("the user did not approve this action", True)
    try:
        return result(json.dumps(function(**args)))
    except LookupError as error:
        return result(str(error), True)

def agent(model, question, approve, max_turns=5):
    messages = [{"role": "user", "content": question}]
    for _ in range(max_turns):
        reply = model(messages)
        messages.append({"role": "assistant", "content": reply["content"]})
        if reply["stop_reason"] != "tool_use":
            return reply["content"][0]["text"], messages
        results = [run_tool(block, approve)
                   for block in reply["content"] if block["type"] == "tool_use"]
        messages.append({"role": "user", "content": results})
    raise RuntimeError("too many tool turns")

def use(call_id, name, **args):
    return {"type": "tool_use", "id": call_id, "name": name, "input": args}

# A scripted stand-in for the model, so the run is offline and repeatable.
script = iter([
    {"stop_reason": "tool_use", "content": [use("t1", "get_order", order_id="A100"),
                                            use("t2", "get_order", order_id="Z999")]},
    {"stop_reason": "tool_use", "content": [use("t3", "cancel_order", order_id="A100")]},
    {"stop_reason": "tool_use", "content": [use("t4", "delete_everything")]},
    {"stop_reason": "end_turn", "content": [
        {"type": "text", "text": "A100 has shipped. I did not cancel it."}]},
])

answer, history = agent(lambda messages: next(script), "Where is A100? And Z999?",
                        approve=lambda name, args: False)
for message in history:
    if message["role"] == "user" and isinstance(message["content"], list):
        for item in message["content"]:
            print(item["tool_use_id"], "error" if item["is_error"] else "ok", item["content"])
print(answer)
assert sent == []
```

इसे `tool_loop.py` नाम से सहेजें और `python3 tool_loop.py` चलाएँ। 2026-12-05 के हमारे रन ने यह छापा:

```text
t1 ok {"status": "shipped", "city": "Da Nang"}
t2 error no order with id Z999
t3 error the user did not approve this action
t4 error unknown tool: delete_everything
A100 has shipped. I did not cancel it.
```

आउटपुट पंक्ति दर पंक्ति पढ़ें:

- `t1` सफल रहा, इसलिए डेटा सामान्य नतीजे के रूप में लौटता है।
- `t2` विफल रहा। लूप क्रैश नहीं होता; वह `is_error` के साथ कारण लौटाता है, ताकि मॉडल खुद सुधरे या उपयोगकर्ता को बताए।
- `t3` डेटा बदलता, और `approve` फ़ंक्शन ने मना किया। कुछ रद्द नहीं हुआ, जिसे आख़िरी `assert` जाँचता है।
- `t4` सूची में नहीं है। सिर्फ़ आपके दर्ज किए नाम चल सकते हैं।

यह लूप और उसकी सुरक्षा को परखता है, किसी मॉडल के निर्णय को नहीं। असली API के लिए `lambda` की जगह ऐसा फ़ंक्शन रखें जो `messages` और आपकी टूल परिभाषाएँ भेजे और जवाब का `content` और `stop_reason` लौटाए। नमूना पहले ब्लॉक को अंतिम टेक्स्ट मानता है और सिर्फ़ `LookupError` संभालता है। असली कोड को टेक्स्ट ब्लॉक ढूँढने चाहिए, बाकी stop reason संभालने चाहिए और वे त्रुटियाँ पकड़नी चाहिए जो आपके फ़ंक्शन सच में उठा सकते हैं।

## किसी असली चीज़ को छूने देने से पहले के नियम

schema मॉडल को बताता है कि क्या भेजना है। आपके कोड को फिर भी जाँचना होगा।

- **नामों की अनुमत-सूची (allowlist) रखें।** फ़ंक्शन को dictionary में खोजें। मॉडल की चुनी स्ट्रिंग कभी `eval`, मॉड्यूल पर `getattr` या shell को न दें।
- **आर्गुमेंट जाँचें।** प्रकार, सीमा और स्वामित्व देखें। सही रूप वाली order id किसी और ग्राहक की हो सकती है।
- **पहचान सेशन से लें, मॉडल से नहीं।** यूज़र id आपके लॉगिन सिस्टम से आनी चाहिए, टूल आर्गुमेंट से कभी नहीं।
- **लेखन पर गेट लगाएँ।** हटाने, भुगतान और भेजने के लिए इंसानी पुष्टि या कोड में पक्का नियम चाहिए।
- **चक्करों की सीमा रखें।** नमूना पाँच के बाद रुकता है। सीमा के बिना उलझा लूप खर्च करता रहता है।
- **नतीजे छोटे रखें।** मॉडल को जितने फ़ील्ड चाहिए उतने लौटाएँ, डेटाबेस की पूरी पंक्ति नहीं।

टूल के नतीजों में अक्सर बाहर का टेक्स्ट होता है, जैसे ईमेल या वेब पेज। Anthropic की सलाह है कि उस सामग्री को अविश्वसनीय मानें, क्योंकि उसमें मॉडल को निशाना बनाने वाले निर्देश हो सकते हैं। दूसरों का टेक्स्ट पढ़ने वाले टूल को कार्रवाई करने वाले टूल से जोड़ने से पहले [prompt injection से बचाव](@guide:prompt-injection) पढ़ें।

डिज़ाइन के सवालों का छापने लायक रूप चाहिए तो [एजेंट डिज़ाइन चेकलिस्ट](@res:agents) देखें।

## इसका इस्तेमाल कब न करें

अगर आपका प्रोग्राम पहले से जानता है कि कौन-सा फ़ंक्शन बुलाना है, तो बुला लें। "ऑर्डर लाओ, फिर सारांश दो" जैसे तय चरण में मॉडल के फ़ैसले की ज़रूरत नहीं: खोज खुद चलाएँ और नतीजा प्रॉम्प्ट में रखें। इसे परखना सस्ता है और विफल होने के रास्ते कम हैं।

Tool use तब काम का है जब चुनाव इस पर निर्भर हो कि व्यक्ति ने क्या लिखा। अगर आप एक ही टूल कई AI ऐप में बाँटना चाहते हैं, तो [MCP](@guide:mcp) देखें, जो उन्हें उपलब्ध कराने का प्रोटोकॉल है।

## गहराई में

**परिभाषाएँ टोकन खाती हैं।** नाम, विवरण और schema इनपुट के रूप में भेजे जाते हैं, कॉल और नतीजा-ब्लॉक भी। [टोकन क्या होते हैं](@guide:tokens) देखें, और [एजेंट लागत अनुमानक](/hi/apps/agent-cost-estimator/) से देखें कि इतिहास दोबारा भेजने वाला लूप कैसे बढ़ता है।

**बहुत ज़्यादा टूल चयन बिगाड़ते हैं।** OpenAI एक ढीले दिशानिर्देश के तौर पर सुझाता है कि चक्कर की शुरुआत में 20 से कम फ़ंक्शन उपलब्ध रखें। Gemini का पन्ना कहता है कि विकल्प बढ़ने पर चयन की सटीकता घटती है। लगभग एक जैसे टूल मिलाएँ और कम काम आने वाले ज़रूरत पर ही लोड करें।

**सख़्त schema।** Claude और OpenAI दोनों `strict: true` देते हैं। OpenAI पर strict mode हर ऑब्जेक्ट पर `additionalProperties: false` और हर property को `required` में माँगता है; वैकल्पिक मान `null` की अनुमति देकर जताया जाता है। Strict mode आकार बाँधता है, यह नहीं कि मान समझदारी भरे हैं। हाथ से डीबग करते समय आर्गुमेंट टूटी हुई स्ट्रिंग में आएँ तो [JSON fixer](/hi/apps/llm-json-fixer/) कारण देखने में मदद कर सकता है।

**चयन पर नियंत्रण।** हर API में `tool_choice` सेटिंग है: स्वचालित, ज़बरदस्ती या कोई नहीं, अलग-अलग वर्तनी के साथ। Anthropic ने दर्ज किया है कि कुछ मॉडल ज़बरदस्ती टूल इस्तेमाल अस्वीकार करते हैं, इसलिए भरोसा करने से पहले जाँचें।

**समानांतर कॉल।** एक जवाब में कई कॉल हो सकती हैं। सबको संभालें। चाहें तो पढ़ने वाली साथ चलाएँ, पर लिखने वाली को समानांतर चलाने से पहले क्रम के बारे में सोचें।

**दोबारा कोशिश।** मॉडल API लूप के बीच अनुरोध ठुकरा सकता है। API अनुरोध दोबारा करें, पहले चल चुके टूल नहीं, और [429 rate limit संभालना](@guide:rate-limit-429) देखें। लिखने वाले टूल के लिए दर्ज करें कि कौन-सी call id चल चुकी हैं, ताकि रीस्टार्ट उन्हें न दोहराए।

**मापें।** सवालों की सूची रखें जिनमें अपेक्षित टूल और आर्गुमेंट हों, ऐसे सवाल भी जिनमें कोई टूल न चले। विवरण या मॉडल बदलने पर इसे दोबारा चलाएँ, जैसा [शुरुआती के लिए LLM evals](@guide:llm-eval) में है।

## अक्सर पूछे जाने वाले सवाल

### क्या मॉडल मेरा कोड चलाता है?

आपके परिभाषित टूल के लिए नहीं। वह अनुरोध लौटाता है, और आपका ऐप उसे चलाता है। कंपनी के दिए server tools अपवाद हैं: वे कंपनी के ढाँचे पर चलते हैं।

### क्या function calling और एजेंट एक ही हैं?

नहीं। एक कॉल और एक जवाब function calling है। एजेंट आमतौर पर लूप दोहराता है और पहले के नतीजों से अगला कदम चुनता है, जब तक लक्ष्य या सीमा न आए।

### टूल विफल हो तो क्या लौटाऊँ?

छोटी, ठोस त्रुटि, जैसे कौन सी id नहीं मिली। Claude API पर `is_error` को true करें। स्टैक ट्रेस या सीक्रेट न डालें।

### API मेरा टूल का नतीजा क्यों ठुकराता है?

Claude API पर आम कारण हैं: किसी कॉल का नतीजा गायब होना, कॉल और नतीजे के बीच कोई और संदेश होना, या नतीजा-ब्लॉक से पहले टेक्स्ट होना।

### क्या मॉडल आर्गुमेंट के मान गढ़ सकता है?

हाँ। Anthropic बताता है कि अनुरोध में ज़रूरी मान न हो तो मॉडल उसका अनुमान लगा सकता है। जाँचें, और बात अहम हो तो उपयोगकर्ता से पूछें।
