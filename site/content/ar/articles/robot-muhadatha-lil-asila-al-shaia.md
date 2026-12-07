---
title: ابنِ روبوت أسئلة شائعة بسيطًا لمتجرك مع التحويل إلى إنسان
seo_title: روبوت محادثة FAQ: ابنِ نسخة بسيطة لمتجرك
description: ابنِ روبوت محادثة FAQ بسيطًا بلغة Python لمتجر أو موقع: أجوبة معتمدة، وتحويل واضح إلى إنسان، واختبارات، وحدود صريحة.
tags: روبوت المحادثة|المشاريع الصغيرة|لغة Python
tagkeys: chatbot|small-business|python
flow: اجمع الأسئلة>حدّد التحويل>شغّل الكود>حاول كسره>انشره
glance: يحتاج=المكتبة القياسية في Python|الأجوبة=نص معتمد فقط|عند الشك=اسأل أو حوّل
anchors: روبوت محادثة للأسئلة الشائعة|روبوت محادثة بسيط لموقع|روبوت خدمة العملاء لمتجر صغير|تحويل المحادثة إلى موظف
level: مبتدئ
value: مُطابِق قابل للتشغيل مع اختبارات، تشمل حالتي التعادل والتحويل، وبيان صريح لمواضع فشل المطابقة بالكلمات المفتاحية.
order: 241
category: workflows
sources: Python: unicodedata|https://docs.python.org/3/library/unicodedata.html;;مكتب خدمة قانون الذكاء الاصطناعي الأوروبي: المادة 50|https://ai-act-service-desk.ec.europa.eu/en/ai-act/article-50;;Claude: تقليل الهلوسة|https://platform.claude.com/docs/en/test-and-evaluate/strengthen-guardrails/reduce-hallucinations;;OWASP: LLM01 Prompt Injection|https://genai.owasp.org/llmrisk/llm01-prompt-injection/
related: ai-for-small-business, hallucination, clean-csv, ai-music-rights, llm-eval, prompt-injection
format: mini-project
opening: situation
date: 2027-03-17
publish_at: 2027-03-17T07:00
verified: 2026-12-05
code_test: run
id: faq-chatbot
approved: 2026-12-05 owner standing rule 2026-12-04: web articles publish when QA passes; translation reviewed by a separate AI agent (owner decision 2026-12-05 relayed by coordinating session: no native review)
---

يكتب زبون ليلًا يسأل هل تشحنون، ولا يرد أحد حتى الصباح. في متجر صغير يستطيع **روبوت محادثة FAQ** بسيط أن يغطي ذلك: يحتفظ بقائمة قصيرة من الأجوبة المعتمدة، ويطابق السؤال مع أحدها، ويحوّل ما عداها إلى إنسان. لا يحتاج إلى نموذج لغوي، ولا يستطيع اختلاق سياسة إرجاع، لأنه لا يكرر سوى النص الذي كتبته أنت.

فيما يلي تبني واحدًا بلغة Python، وتختبره، وتقرر كيف تضعه أمام الزبائن.

## اختر نوع الروبوت

| النوع | كيف يجيب | الخطر الأساسي |
| --- | --- | --- |
| أزرار خيارات | يلمس الزبون خيارًا | لا يتعامل مع النص الحر |
| مُطابِق كلمات مفتاحية (هذا المشروع) | يجد أقرب جواب معتمد | يسيء فهم الصياغات غير المعتادة |
| نموذج لغوي فوق مستنداتك | يكتب جملة جديدة | قد يقول أشياء غير صحيحة |

ابدأ بأبسط نوع يغطي أسئلتك الشائعة. وإذا أضفت نموذجًا لاحقًا، فاقرأ أولًا [لماذا يختلق الذكاء الاصطناعي](@guide:hallucination).

## الخطوة 1: اجمع أسئلة حقيقية

راجع الرسائل المسموح لك باستخدامها وصنّفها. احذف الأسماء وأرقام الهواتف والعناوين. مواعيد العمل والتوصيل والإرجاع والدفع مجموعات معتادة، لكن استخدم ما يسأله زبائنك أنت.

لكل مجموعة اكتب جوابًا واحدًا يعتمده صاحب المتجر. اجعله قصيرًا وضع فيه الحقائق. وما يتغير كثيرًا، كالمخزون أو حالة الطلب، لا ينبغي أن يكون جوابًا ثابتًا.

## الخطوة 2: قرّر ما يذهب إلى إنسان

اكتب هذه القائمة قبل كتابة أي شيفرة:

- نزاعات المال واسترداده؛
- البضاعة التالفة أو المفقودة؛
- الغضب أو الشكاوى؛
- أي شيء يتعلق بالصحة أو السلامة أو القانون؛
- زبون يطلب إنسانًا؛
- أي سؤال لا يستطيع الروبوت مطابقته بوضوح.

يجب أن يصل التحويل إلى شخص ما. قل متى يُتوقع الرد، وافحص قائمة الانتظار.

## الخطوة 3: شغّل الكود

احفظه باسم `faq_bot.py` وشغّل `python3 faq_bot.py`. يستخدم المكتبة القياسية فقط. المتجر وسياساته مختلقة.

**ملاحظة بشأن العربية:** لا يلتقط هذا الكود سوى الحروف من a إلى z والأرقام من 0 إلى 9، لذا يتجاهل النص المكتوب بالعربية. أبقِ بيانات المثال بالإنجليزية، أو عدّل طريقة تقسيم الكلمات في دالة `words` لتدعم العربية قبل استخدامه مع زبائن حقيقيين.

```python
import re
import unicodedata

# Made-up shop data. Replace with your real, approved answers.
FAQ = {
    "hours": ("opening hours open close time",
              "We are open 9:00 to 18:00, Monday to Saturday."),
    "shipping": ("shipping delivery ship long arrive parcel",
                 "Delivery usually takes 2 to 4 working days."),
    "returns": ("return exchange send back size wrong",
                "You can return unused items within 14 days with the receipt."),
    "payment": ("pay payment card cash transfer",
                "We accept bank transfer, card and cash on delivery."),
}
HUMAN = {"refund", "complaint", "broken", "damaged", "angry", "human", "staff"}
HANDOFF = "I will pass this to our staff. Please leave your order number."
UNSURE = "I am not sure I understood. Ask about hours, delivery, returns or payment, or type 'staff'."


def words(text):
    text = unicodedata.normalize("NFD", text.lower())
    text = "".join(c for c in text if not unicodedata.combining(c))
    return set(re.findall(r"[a-z0-9]+", text))


def reply(message):
    asked = words(message)
    if asked & HUMAN:
        return "handoff", HANDOFF
    scores = {key: len(asked & words(keys)) for key, (keys, _) in FAQ.items()}
    best = max(scores.values())
    winners = [key for key, score in scores.items() if score == best]
    if best == 0 or len(winners) > 1:
        return "unsure", UNSURE
    return winners[0], FAQ[winners[0]][1]


TESTS = [
    ("What time do you open?", "hours"),
    ("How long does delivery take?", "shipping"),
    ("Can I exchange the wrong size?", "returns"),
    ("Can I pay by card?", "payment"),
    ("My parcel arrived broken", "handoff"),
    ("I want a refund", "handoff"),
    ("Do you sell gift wrapping?", "unsure"),
    ("Can I pay for shipping?", "unsure"),
]

for message, expected in TESTS:
    intent, text = reply(message)
    assert intent == expected, (message, intent, expected)
    print(f"{message!r} -> {intent}")
print("all", len(TESTS), "tests passed")
```

تحوّل دالة `words` الرسالة إلى أحرف صغيرة وتزيل علامات التشكيل اللاتينية بوحدة [`unicodedata`](https://docs.python.org/3/library/unicodedata.html) في Python. وتبحث `reply` أولًا عن كلمات التحويل. وإلا فتعدّ الكلمات المفتاحية المشتركة ولا تجيب إلا حين يفوز موضوع واحد. التعادل أو انعدام التطابق يعطي «unsure». في هذا السكربت «unsure» يرسل رسالة فقط، لذا ينبغي أن تضع نسختك الحقيقية تلك المحادثة في قائمة انتظار الموظفين أيضًا. كلمات التحويل تتطابق حرفيًا: «refunds» لا تطابق «refund» حتى تضيفها.

## الخطوة 4: اكسره عمدًا

الاختبارات الثمانية تبيّن فقط أن هذه الرسائل الثماني تتصرف كما هو متوقع. ولا تقول شيئًا عن مدى صواب الروبوت مع زبائن حقيقيين. جرّب الأخطاء الإملائية، وسؤالين في رسالة، والعامية، والنفي مثل «I do not want to return it». هذه الأخيرة ستحصل مع ذلك على جواب الإرجاع، لأن عدّ الكلمات يتجاهل المعنى.

كلما وجدت إخفاقًا، أضف الرسالة إلى `TESTS`، ثم غيّر الكلمات المفتاحية حتى تنجح الاختبارات كلها من جديد. إنها العادة نفسها في [مجموعة تقييم صغيرة](@guide:llm-eval). راجع الرسائل غير المطابَقة بانتظام: فهي تُظهر الأجوبة الناقصة.

قاوم إضافة كلمات شائعة جدًا مثل «the» أو «you» ككلمات مفتاحية. فهي ترفع درجات الموضوع الخطأ.

## الخطوة 5: ضعه أمام الزبائن

لا يملك السكربت نافذة محادثة. من الطرق الشائعة ميزات الرد الآلي في المنصة التي يراسلك الزبائن عليها أصلًا، أو خدمة أداة محادثة مضمّنة، أو خدمة ويب صغيرة تديرها بنفسك وتستدعي `reply`. تحقق مما تسمح به منصتك وما تقوله قواعدها قبل ربط أي شيء. وإذا ربطته بنفسك، فالتالي أن تتعلم [ما هي API](@guide:what-is-api) و[التحقق من webhook](@guide:webhook).

وأيًا كان الطريق:

- قل في البداية إن هذا مساعد آلي؛
- وفّر طريقة ظاهرة للوصول إلى إنسان؛
- لا تطلب كلمات مرور أو أرقام بطاقات أو وثائق هوية في المحادثة؛
- خزّن ما تحتاجه من رسائل فقط، وحدّد من يمكنه قراءتها.

وفي شأن الإفصاح، تقول [المادة 50 من قانون الذكاء الاصطناعي الأوروبي](https://ai-act-service-desk.ec.europa.eu/en/ai-act/article-50) إن على المزوّدين تصميم أنظمة الذكاء الاصطناعي التي تتفاعل مباشرة مع الناس بحيث يُبلَّغ هؤلاء بأنهم يتعاملون مع نظام ذكاء اصطناعي، ما لم يكن ذلك واضحًا. أما هل يُعد المُطابِق القائم على القواعد نظام ذكاء اصطناعي، وأي قواعد تسري حيث تبيع، فأسئلة لا يجيب عنها هذا الدليل. ومع ذلك فإخبار الزبائن بأنه آلي خيار افتراضي معقول، وهذا ليس استشارة قانونية.

## إذا أضفت نموذجًا لغويًا لاحقًا

يتعامل النموذج مع تنوع الصياغات أفضل، لكنه يجلب أنماط فشل جديدة. يقترح دليل Anthropic لـ [تقليل الهلوسة](https://platform.claude.com/docs/en/test-and-evaluate/strengthen-guardrails/reduce-hallucinations) السماح للنموذج صراحة بأن يقول إنه لا يعرف. وتصف OWASP [حقن الأوامر](https://genai.owasp.org/llmrisk/llm01-prompt-injection/) بأنه مدخلات تغيّر سلوك النموذج بطرق غير مقصودة، وتقول إنه ليس واضحًا ما إذا كان هناك أي منع مضمون. ومن إجراءات التخفيف التي تذكرها تقييد صلاحيات النموذج واشتراط موافقة بشرية على الأفعال عالية الخطورة.

التصميم الحذر يُبقي أجوبتك المعتمدة المصدر الوحيد، ويترك للنموذج أن يختار منها بدل أن يكتب بحرية، ولا يسمح له أبدًا بإصدار استرداد أو تغيير طلبات. وللمزيد انظر [الحد من حقن الأوامر](@guide:prompt-injection).

## نظرة أعمق

المطابقة بالمعنى بدل الكلمات الحرفية ممكنة بـ [التضمينات](@guide:embeddings). والإجابة من مستندات أطول تقود إلى [الاسترجاع المبني خطوة خطوة](@guide:rag-hands-on-tutorial). وقبل أي منهما تأكد أن النسخة البسيطة تفشل فعلًا: سجل الرسائل غير المطابَقة سيخبرك. ولمواضع أخرى قد يساعد فيها الذكاء الاصطناعي المتجر، انظر [أدوات الذكاء الاصطناعي للمشاريع الصغيرة](@guide:ai-for-small-business).

## حافظ على صحته

كلّف شخصًا واحدًا بمسؤولية الأجوبة. حين تتغير قاعدة سعر أو شريك توصيل أو جدول عطل، حدّث الروبوت في اليوم نفسه وأعد تشغيل الاختبارات. قد يكلّف الجواب الآلي الخاطئ أكثر من الجواب المتأخر. وأبقِ طريقة سهلة لإيقاف الروبوت.

## الأسئلة الشائعة

### هل أحتاج إلى الدفع مقابل نموذج ذكاء اصطناعي؟

ليس لهذه النسخة. يعمل المُطابِق دون نموذج أو شبكة. وللاستضافة ومنصات المحادثة شروطها الخاصة.

### هل يستطيع التحقق من حالة الطلب؟

ليس كما كُتب. يحتاج ذلك إلى اتصال بنظام طلباتك وطريقة للتأكد من هوية السائل، فحوّله إلى إنسان في البداية.

### بكم جواب ينبغي أن يبدأ؟

فقط الأسئلة التي تصلك كثيرًا وتستطيع الإجابة عنها بالطريقة نفسها كل مرة. القائمة القصيرة الصحيحة أسهل صيانة.

### ماذا لو تطابق موضوعان؟

يرد الكود بأنه غير متأكد ويسرد المواضيع. فالتخمين بين جوابين أسوأ من السؤال مجددًا.
