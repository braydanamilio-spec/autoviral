---
id: embeddings
title: ما هي الـ Embeddings؟ بحث تشابه صغير يمكنك تشغيله
seo_title: ما هي الـ Embeddings؟ بحث تشابه قابل للتشغيل
description: تحوّل الـ embeddings النص إلى قوائم أرقام كي تقارن البرامج المعنى. شاهد تشابه جيب التمام بلغة Python، وأين يفشل، وكيف تختبره بنفسك.
order: 215
category: basics
tags: embeddings|البحث الدلالي|تشابه جيب التمام
tagkeys: embeddings|semantic-search|how-ai-works
flow: النص>نموذج embedding>متجه>مقارنة المتجهات>نتائج مرتبة
glance: ‏Embedding=قائمة أرقام|تُقارن بـ=تشابه جيب التمام|القاعدة=النموذج نفسه لكل المتجهات
anchors: ما هي embeddings|شرح embeddings|مثال تشابه جيب التمام|البحث الدلالي للمبتدئين
sources: Google ML Crash Course: embedding space|https://developers.google.com/machine-learning/crash-course/embeddings/embedding-space;;OpenAI API docs: vector embeddings|https://developers.openai.com/api/docs/guides/embeddings;;Claude docs: embeddings|https://platform.claude.com/docs/en/build-with-claude/embeddings;;Sentence Transformers: semantic search|https://www.sbert.net/examples/sentence_transformer/applications/semantic-search/README.html;;Sentence Transformers: pretrained models|https://www.sbert.net/docs/sentence_transformer/pretrained_models.html
related: llm-explained, tokens, rag, rag-hands-on-tutorial
level: مبتدئ
value: تجربة قابلة للتشغيل تقارن متجهات تعبّر عن المعنى بمتجهات إملائية فقط، فتبيّن لماذا لا يعني تشارك الكلمات تشارك المعنى، مع طريقة لاختبار نموذج حقيقي.
format: experiment
opening: definition-contrast
date: 2027-02-04
publish_at: 2027-02-04T07:00
verified: 2026-12-05
code_test: run
approved: 2026-12-05 owner standing rule 2026-12-04: web articles publish when QA passes; translation reviewed by a separate AI agent (owner decision 2026-12-05 relayed by coordinating session: no native review)
---

**‏الـ embedding** (التضمين) قائمة من الأرقام تمثل قطعة نص (أو صورة أو أي عنصر آخر)، ينتجها نموذج بحيث تحصل العناصر المتقاربة في المعنى على قوائم متقاربة. وهي ليست ملخصًا ولا الكلمات نفسها. تقارن قائمتين بقليل من الحساب، فتخبرك الدرجة بمدى الترابط الذي يراه النموذج بينهما. هذا هو المحرك وراء البحث حسب المعنى.

والفرق عن البحث العادي هو بيت القصيد. يسأل البحث بالكلمات المفتاحية: "هل تشترك هذه النصوص في كلمات؟". ويسأل بحث الـ embedding: "هل وضع النموذج هذه النصوص قريبًا من بعضها؟". عبارتا "I cannot log in" و"Reset your password" لا تشتركان في أي كلمة ذات معنى، ومع ذلك يرى الإنسان الصلة فورًا.

## خريطة، بكلمات بسيطة

تخيل أنك تثبّت جملًا على خريطة. تتجمع الجمل المتعلقة بكلمات المرور في ركن، والمتعلقة باسترداد الأموال في ركن آخر. الـ embedding هو إحداثيات الدبوس. للخرائط الحقيقية إحداثيان؛ أما الـ embeddings فلها أكثر بكثير، غالبًا مئات أو آلاف.

تصف [دورة Google المكثفة في تعلم الآلة](https://developers.google.com/machine-learning/crash-course/embeddings/embedding-space) الـ embedding بأنه متجه في فضاء تضمين، يمكن فيه قراءة المسافة بين عنصرين على أنها تشابههما النسبي. وتحذر أيضًا من أن الأبعاد المنفردة نادرًا ما تكون مفهومة كتسميات مثل "dessertness" (مدى كون الشيء حلوى). فلا تتوقع أن يعني الموضع 17 "المال".

نماذج الـ embedding أقارب [النماذج اللغوية الكبيرة](@guide:llm-explained)، لكن الخرج مختلف. نموذج المحادثة يكتب نصًا. ونموذج الـ embedding يعيد أرقامًا. وكلاهما يقرأ النص على شكل [توكنات](@guide:tokens) أولًا.

## فيمَ يستخدمها الناس

يعدد [دليل OpenAI للـ embeddings](https://developers.openai.com/api/docs/guides/embeddings) استخدامات مثل هذه:

| الاستخدام | السؤال الذي يجيب عنه |
| --- | --- |
| البحث | ما النصوص الأكثر صلة باستعلامي؟ |
| التجميع | أي الرسائل تشكل مجموعات؟ |
| التوصيات | ماذا أيضًا يشبه هذا العنصر؟ |
| كشف الشذوذ | أي عنصر لا يشبه البقية؟ |
| التصنيف | إلى أي تسمية هذا النص أقرب؟ |

الخمسة حركة واحدة: حوّل الأشياء إلى متجهات، ثم قارن المسافات.

## تشابه جيب التمام، مرة واحدة

الدرجة الشائعة هي **تشابه جيب التمام** (cosine similarity): إلى أي حد يشير سهمان إلى الاتجاه نفسه. اضرب المواضع المتقابلة، واجمعها، ثم اقسم على الطولين. الاتجاه نفسه يعطي 1. والزاوية القائمة تعطي 0. الطول مهمل، فيحصل `[1, 2]` و`[10, 20]` على 1.

مثال محلول بموضعين: خذ `a = [3, 4]` و`b = [4, 3]`. حاصلا ضرب المواضع المتقابلة 12 و12، ومجموعهما 24. طول كل سهم 5. فالدرجة 24 مقسومة على 25، أي 0.96.

توصي OpenAI بتشابه جيب التمام مع تضميناتها وتشير إلى أنها مطبَّعة إلى الطول 1، فيعطي الضرب النقطي العادي القيمة نفسها. ويقول [توثيق Claude](https://platform.claude.com/docs/en/build-with-claude/embeddings) الشيء ذاته عن تضمينات Voyage AI، ويذكر أن Anthropic لا تقدم نموذج embedding خاصًا بها.

## التجربة: المعنى في مواجهة الإملاء

هذا بحث صغير يمكنك تشغيله بـ Python وحده. وله جزآن:

- **متجهات تعبّر عن المعنى** وضعتُها يدويًا، بثلاثة مواضع معنونة. لم ينتجها أي نموذج. وهي تبيّن ما يسعى نموذج embedding جيد إلى فعله.
- **متجهات إملائية فقط** محسوبة من النص: أعداد القطع المكونة من ثلاثة أحرف. هذه حسابات حقيقية، ولا تعرف شيئًا عن المعنى.

احفظه باسم `embed_demo.py` وشغّل `python3 embed_demo.py`.

```python
from math import sqrt

# Hand-made teaching vectors, NOT output of any model. Real embeddings are
# produced by a model, are much longer, and their positions have no labels.
# Positions here: [account access, payment, delivery]
DOCS = {
    "Reset your password from the sign-in page.": [0.9, 0.1, 0.0],
    "Refunds go back to the card you paid with.": [0.1, 0.9, 0.2],
    "Parcels can be tracked with your order code.": [0.0, 0.2, 0.9],
}
QUERIES = {
    "I cannot log in": [0.8, 0.0, 0.1],
    "Where is my package?": [0.1, 0.1, 0.8],
    "I want my money back": [0.0, 0.8, 0.1],
}


def cosine(a, b):
    dot = sum(x * y for x, y in zip(a, b))
    return dot / (sqrt(sum(x * x for x in a)) * sqrt(sum(y * y for y in b)))


def search(vector, index):
    return sorted(((cosine(vector, v), text) for text, v in index.items()), reverse=True)


def trigrams(text):
    """Spelling-only vector: counts of 3-character pieces."""
    t = f"  {text.lower()}  "
    counts = {}
    for i in range(len(t) - 2):
        counts[t[i:i + 3]] = counts.get(t[i:i + 3], 0) + 1
    return counts


def sparse_cosine(a, b):
    keys = sorted(set(a) | set(b))
    return cosine([a.get(k, 0) for k in keys], [b.get(k, 0) for k in keys])


print("meaning-style vectors (hand-made):")
for query, vector in QUERIES.items():
    score, best = search(vector, DOCS)[0]
    print(f"  {query!r} -> {best!r} ({score:.2f})")

print("spelling-only vectors (computed):")
for query in QUERIES:
    ranked = sorted(((sparse_cosine(trigrams(query), trigrams(d)), d) for d in DOCS), reverse=True)
    print(f"  {query!r} -> {ranked[0][1]!r} ({ranked[0][0]:.2f})")

assert round(cosine([1, 0], [0, 1]), 6) == 0
assert round(cosine([1, 2], [10, 20]), 6) == 1
assert search(QUERIES["I cannot log in"], DOCS)[0][1].startswith("Reset")
assert search(QUERIES["Where is my package?"], DOCS)[0][1].startswith("Parcels")
assert search(QUERIES["I want my money back"], DOCS)[0][1].startswith("Refunds")
```

يطبع:

```text
meaning-style vectors (hand-made):
  'I cannot log in' -> 'Reset your password from the sign-in page.' (0.99)
  'Where is my package?' -> 'Parcels can be tracked with your order code.' (0.99)
  'I want my money back' -> 'Refunds go back to the card you paid with.' (0.99)
spelling-only vectors (computed):
  'I cannot log in' -> 'Parcels can be tracked with your order code.' (0.07)
  'Where is my package?' -> 'Reset your password from the sign-in page.' (0.09)
  'I want my money back' -> 'Refunds go back to the card you paid with.' (0.13)
```

## ماذا تُظهر النتيجة

ينجح القسم الأول لأنني كتبت الإجابة داخل الأرقام. وهذا ليس دليلًا على أي نموذج. إنه يبيّن الآلية فقط: متى كانت للنصوص المترابطة متجهات متقاربة، صار البحث ترتيبًا حسب الدرجة.

القسم الثاني هو الدرس الحقيقي. باستخدام الإملاء وحده، تختار الاستعلامات الثلاثة كلها الجملة الخاطئة، بدرجات قريبة من الصفر. فالأزواج التي يجب أن تجتمع لا تشترك إلا في قليل جدًا من القطع الثلاثية. وسدّ هذه الفجوة هو عمل نموذج embedding مدرَّب: يتعلم من كميات كبيرة من النصوص أي التعابير تترافق، فلا تحتاج أنت إلى عنونة المواضع.

لاحظ أيضًا أن كل بحث يعيد شيئًا ما. حتى درجة 0.07 تنتج "أفضل تطابق". النظام الذي لا يقول أبدًا "لا شيء ذو صلة" سيعرض الهراء بثقة. ضع حدًا أدنى للدرجة، واختره من أسئلة اختبارك أنت، لأن نطاقات الدرجات تختلف بين النماذج.

## انتقل إلى نموذج حقيقي

استبدل المتجهات المصنوعة يدويًا باستدعاء نموذج. وكل ما عدا ذلك (`cosine` و`search`) يبقى. أمامك خياران عامان:

- **واجهة API مستضافة.** ترسل نصًا وتتلقى متجهات. تحقق من شروط البيانات لدى المزوّد ورسومه الحالية قبل إرسال أي شيء خاص.
- **مكتبة محلية** مثل Sentence Transformers. تشرح [صفحة البحث الدلالي](https://www.sbert.net/examples/sentence_transformer/applications/semantic-search/README.html) فيها كيف تضمّن مجموعة واستعلامًا في الفضاء نفسه. يجب تنزيل ملفات النموذج مرة واحدة، والجودة متفاوتة.

للغات غير الإنجليزية، ابحث عن نموذج متعدد اللغات. تعدد [صفحة النماذج المدربة مسبقًا](https://www.sbert.net/docs/sentence_transformer/pretrained_models.html) بعض النماذج التي تغطي الفيتنامية ضمن لغات كثيرة، وتنصح باختبار المرشحين على مهمتك أنت بدل الثقة بلوحة الصدارة.

قاعدة واحدة لا استثناء فيها: ضمّن المستندات والاستعلام بـ **النموذج نفسه**. متجهات النماذج المختلفة تعيش على خرائط مختلفة. إذا غيّرت النموذج، فأعد تضمين كل شيء.

بعض النماذج تريد أن تعرف هل النص استعلام أم مستند. تسمي [صفحة Sentence Transformers](https://www.sbert.net/examples/sentence_transformer/applications/semantic-search/README.html) البحث من سؤال قصير إلى مقطع طويل "asymmetric" (غير متماثل) وتوفر طريقتين منفصلتين للاستعلام والمستند. ويؤدي معامل `input_type` لدى Voyage غرضًا مشابهًا.

## اختبر قبل أن تثق

اكتب 20 استعلامًا حقيقيًا وحدد النص الذي يجب أن يأتي أولًا لكل منها. شغّل البحث واحسب كم مرة جاء النص الصحيح أولًا، وكم مرة كان ضمن الثلاثة الأوائل. أضف بضعة استعلامات يجب ألا تطابق شيئًا. ثم قارن نموذجين على القائمة نفسها. وهذه العادة نفسها في أي [تقييم صغير](@guide:llm-eval).

اقرأ حالات الإخفاق. أسبابها المعتادة: نصوص قصيرة جدًا، ونصوص طويلة تخلط عدة موضوعات، ومصطلحات داخلية، ورموز دقيقة. للرموز مثل `ERR-4012` أضف بحثًا عاديًا بالكلمات المفتاحية إلى جانبه.

## موقع هذا من RAG

يستخدم التوليد المعزز بالاسترجاع (RAG) بحث الـ embedding للعثور على مقاطع ويسلمها إلى نموذج محادثة. تتوقف هذه الصفحة عند خطوة البحث. وللمسار كاملًا، اقرأ [RAG للمبتدئين](@guide:rag) ثم ابنِ [شرح RAG العملي](@guide:rag-hands-on-tutorial). وإذا لم تكن متأكدًا من حاجتك إلى الاسترجاع أصلًا، فقارنه بالخيارات الأخرى في مسألة الاختيار بين صياغة الأوامر أو RAG أو الضبط الدقيق (fine-tuning). وتساعد [قائمة البدء في RAG](@res:rag) على تخطيط مشروع أول.

كثير من مشاريع الـ embedding المفيدة لا تحتاج نموذج محادثة: تجميع تذاكر الدعم، أو رصد الأسئلة شبه المكررة، أو اقتراح مقالات ذات صلة. وكل منها يخرج قائمة يمكنك فحصها.

## للتعمق

**طبّع مرة واحدة.** اقسم كل متجه على طوله عند تخزينه. فيصبح تشابه جيب التمام لاحقًا مجرد ضرب نقطي، وهو أرخص.

**الأبعاد تكلف ذاكرة.** حساب بسيط: 100,000 متجه في 1,024 رقمًا في 4 بايتات يساوي نحو 410 ميغابايت، قبل أي فهرس. المتجهات الأقصر توفر المساحة؛ فقِس ما تخسره من دقة. وإذا قصّرت متجهات OpenAI بنفسك، فيقول دليلها أن تطبّعها مجددًا.

**البحث على نطاق واسع.** مقارنة الاستعلام بكل متجه بسيطة ودقيقة تمامًا. تقترح صفحة Sentence Transformers هذا الأسلوب لمجموعات تصل إلى نحو مليون مدخل؛ وفوق ذلك انظر في فهارس أقرب الجيران التقريبية، التي تقايض قليلًا من الدقة بالسرعة.

**المتشابه ليس صحيحًا.** "The shop is open on Sunday" و"The shop is closed on Sunday" تتحدثان عن الشيء نفسه وقد تحصلان على درجتين متقاربتين. التشابه ليس اتفاقًا ولا تحققًا من الحقائق.

**المتجهات المخزنة بيانات.** عاملها بالعناية وقواعد الوصول نفسها التي للنص الذي جاءت منه.

## حدود هذه الصفحة

المتجهات الموضوعة يدويًا توضح الهندسة فقط. لم أشغّل نموذج embedding حقيقيًا هنا، فلا تدّعي هذه الصفحة شيئًا عن كيفية تقييم أي نموذج لجملك. شغّل قائمة اختبارك أنت قبل الاعتماد على أحدها.

## أهم النقاط

- الـ embedding قائمة أرقام موضوعة بحيث تجلس العناصر المترابطة قريبًا من بعضها.
- تشابه جيب التمام يقارن الاتجاه لا الطول.
- استخدم نموذجًا واحدًا للمستندات والاستعلامات.
- كل بحث يعيد نتيجة أولى، فضع عتبة واختبرها.
- المتشابه لا يعني الصحيح.

## الأسئلة الشائعة

### هل الـ embedding هو نفسه التوكن؟

لا. التوكن قطعة نص يقرؤها النموذج. أما الـ embedding فمتجه يصف عنصرًا، قد يكون جملة كاملة أو مستندًا كاملًا.

### هل أحتاج قاعدة بيانات متجهية؟

ليس لمجموعة صغيرة. قائمة في الذاكرة ودالة `search` أعلاه تكفيان للتعلم والاختبار.

### هل يمكنني استرجاع النص من الـ embedding؟

لم يُصمَّم الـ embedding ليُفك ترميزه، لكن لا تعامله على أنه مجهول الهوية. احمِه كما تحمي النص المصدر.

### لماذا أفضل تطابق عندي خاطئ؟

غالبًا لأن قطعة النص تغطي عدة موضوعات، أو لأن النموذج ضعيف في لغتك، أو لأن الاستعلام يستخدم رمزًا دقيقًا. انظر في حالات الإخفاق وأضف البحث بالكلمات المفتاحية حيث يجب أن تتطابق المصطلحات تمامًا.

التالي: [كيف يستخدم RAG هذا البحث](@guide:rag).
