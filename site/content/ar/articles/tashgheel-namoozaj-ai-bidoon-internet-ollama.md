---
id: local-llm
title: شغّل نموذج ذكاء اصطناعي دون إنترنت باستخدام Ollama
description: شغّل نموذجًا دون إنترنت عبر Ollama: ثبّت، واسحب نموذجًا، وأوقف الميزات السحابية، وافحص الذاكرة، واستدعِ الواجهة المحلية من Python.
order: 210
category: basics
tags: Ollama|نموذج محلي|المبتدئون
tagkeys: local-llm|beginners
flow: ثبّت Ollama>اسحب نموذجًا>أوقف السحابة>افصل الشبكة واختبر>استدعِ الواجهة المحلية
glance: العنوان المحلي=127.0.0.1:11434|يحتاج الإنترنت=للتنزيل|فحص الذاكرة=ollama ps
anchors: تشغيل الذكاء الاصطناعي دون إنترنت|نموذج LLM محلي|Ollama|تشغيل نموذج ذكاء اصطناعي على حاسوبك
sources: Ollama quickstart|https://docs.ollama.com/quickstart;;Ollama FAQ|https://docs.ollama.com/faq;;Ollama CLI reference|https://docs.ollama.com/cli;;Ollama API: generate|https://docs.ollama.com/api/generate;;Ollama API: list models|https://docs.ollama.com/api/tags;;Ollama API: authentication|https://docs.ollama.com/api/authentication;;Ollama: context length|https://docs.ollama.com/context-length;;Ollama on GitHub|https://github.com/ollama/ollama
related: llm-explained, choosing-an-ai-model, ai-glossary, context, safety
level: مبتدئ
value: عميل Python بالمكتبة القياسية يرفض النماذج البعيدة ويقيس السرعة، مع تقدير للذاكرة واختبار يثبت العمل دون اتصال.
format: mini-project
opening: direct-answer
date: 2027-01-29
publish_at: 2027-01-29T07:00
verified: 2026-12-05
code_test: run
approved: 2026-12-05 owner standing rule 2026-12-04: web articles publish when QA passes; translation reviewed by a separate AI agent (owner decision 2026-12-05 relayed by coordinating session: no native review)
---

لتشغيل نموذج ذكاء اصطناعي دون إنترنت، **ثبّت Ollama، ونزّل نموذجًا واحدًا وأنت متصل، وأوقف ميزاته السحابية، ثم حادث ذلك النموذج على حاسوبك**. التنزيل يحتاج الإنترنت. وتشغيل نموذج محلي منزّل لا يرسل برومبتاتك إلى Ollama، بحسب [الأسئلة الشائعة لديهم](https://docs.ollama.com/faq). تعرض بقية الصفحة الخطوات، وكيف تثبت أنه يعمل دون اتصال، وأين سيخيّب النموذج المحلي ظنك.

فكرة النموذج جديدة عليك؟ اقرأ أولًا [ما هو النموذج اللغوي الكبير](@guide:llm-explained). فهو يشرح لماذا يستطيع ملف واحد على القرص أن يجيب عن الأسئلة أصلًا.

## متى يكون النموذج المحلي هو الخيار الصحيح

النموذج المحلي مقايضة. تكسب التحكم في وجهة النص. وتتنازل عن الراحة، وكثيرًا عن جودة الإجابة.

| وضعك | نموذج محلي | مساعد مستضاف |
| --- | --- | --- |
| لا اتصال موثوقًا | يعمل بعد الإعداد | لا يعمل |
| يجب أن يبقى النص على الجهاز | مناسب إن أُوقفت الميزات السحابية | يحتاج اتفاقًا معتمدًا |
| تحتاج أقوى الإجابات | أضعف غالبًا | الرهان الأفضل عادة |
| حاسوب قديم أو صغير | قد يكون بطيئًا أو لا يُحمّل | يعمل بلا مشكلة |
| تريد الأخبار الحالية | لا يعرف جديدًا من تلقاء نفسه | حسب المنتج |

المهام الأولى المناسبة: إعادة كتابة فقرة، وتلخيص ملاحظات قصيرة، وصياغة رسالة commit، أو شرح مقطع كود. هذه مهام تستطيع التحقق من نتيجتها بنفسك. ولمقارنة أوسع انظر [أي نموذج ذكاء اصطناعي تستخدم](@guide:choosing-an-ai-model).

## ثبّت Ollama ونزّل نموذجًا واحدًا

1. نزّل التطبيق لنظام macOS أو Windows أو Linux باتباع [دليل البدء السريع](https://docs.ollama.com/quickstart). ويسرد [مستودع GitHub](https://github.com/ollama/ollama) أيضًا أوامر التثبيت من الطرفية. اقرأ أي سكربت تثبيت قبل تمريره إلى الصدفة.
2. افتح التطبيق، أو شغّله من الطرفية.
3. اختر نموذجًا من مكتبة Ollama. ابدأ بصغير.
4. نزّله وشغّله. استبدل `MODEL_NAME` بالاسم المطابق من المكتبة.

```bash
ollama pull MODEL_NAME
ollama run MODEL_NAME
```

اكتب `/bye` لمغادرة المحادثة. تساعدك هذه الأوامر في إدارة ما لديك:

```bash
ollama ls
ollama ps
ollama stop MODEL_NAME
ollama rm MODEL_NAME
```

يسرد `ls` النماذج المثبتة. ويعرض `ps` النماذج المحمّلة في الذاكرة الآن. ويفرّغ `stop` واحدًا، ويحذفه `rm` من القرص. القائمة الكاملة في [مرجع CLI](https://docs.ollama.com/cli).

لكل نموذج رخصته. كون Ollama مفتوح المصدر لا يقرر ما يجوز لك فعله بمخرجات النموذج. اقرأ رخصة النموذج قبل أي استخدام في العمل.

## هل يتسع له حاسوبك؟

يحتاج التقدير التقريبي رقمين: عدد معاملات النموذج، وعدد البتات التي تخزّن كلًا منها. تشغل الأوزان نحو `المعاملات × البتات ÷ 8` بايت.

مثال محسوب: خذ 7 مليارات معامل مخزنة بأربعة بتات لكل منها. أي 7,000,000,000 × 4 ÷ 8، أو نحو 3.5 GB. وبثمانية بتات يحتاج النموذج نفسه نحو 7 GB. هذا حساب لا قياس. الاستخدام الفعلي أعلى، لأن البرنامج العامل والمحادثة يحتاجان ذاكرة أيضًا.

تقليل عدد البتات يسمى التكميم (quantisation). يصغّر الملف، وقد يكلّف بعض الدقة. قارن الإجابات على مهامك قبل أن تختار.

بعد تحميل نموذج، شغّل `ollama ps` واقرأ عمود المعالج. تشرحه الأسئلة الشائعة: كله GPU يعني أن النموذج بكامله في ذاكرة الرسوميات، وكله CPU يعني أنه في ذاكرة النظام، والتقسيم يعني كليهما. التشغيل المقسّم أو على CPU أبطأ عادة.

## أوقف الميزات السحابية ثم أثبت ذلك

يستطيع Ollama أيضًا تشغيل نماذج سحابية. هذه ليست دون اتصال، وبرومبتك يغادر حاسوبك. لاستخدام الوضع المحلي فقط تعطي الأسئلة الشائعة خيارين. اضبط `OLLAMA_NO_CLOUD=1`، أو ضع هذا في `~/.ollama/server.json`:

```json
{
  "disable_ollama_cloud": true
}
```

إذا كان في الملف إعدادات، فأضف المفتاح إليها بدل استبدال الملف. ثم أعد تشغيل Ollama. ستفقد النماذج السحابية والبحث في الويب.

ضبط متغير في طرفية واحدة لا يصل دائمًا إلى تطبيق شُغّل من قائمة أو كخدمة. اتبع تعليمات الأسئلة الشائعة لنظام تشغيلك.

والآن اختبر الادعاء بنفسك:

- اسحب النموذج وأنت متصل، وشغّله مرة.
- أغلق Ollama تمامًا، ثم أطفئ Wi-Fi وافصل أي كابل شبكة.
- شغّل Ollama من جديد ونفّذ `ollama ls`. يجب أن يظهر نموذجك.
- اطرح سؤالًا عبر `ollama run`. إن أجاب فهذا الإعداد يعمل دون شبكة.
- لا تُعد الاتصال إلا بعد فحص كل ميزة تنوي استخدامها.

المحلي لا يعني السرية. فبرامج أخرى على حاسوبك والنسخ الاحتياطية وسجل الصدفة قد تحتفظ بنصك. وتبقى عادات [استخدام الذكاء الاصطناعي بأمان](@guide:safety) و[قائمة الاستخدام الآمن](@res:safety) سارية.

## استدعِ النموذج المحلي من Python

يقدّم Ollama واجهة HTTP على جهازك. وهي ترتبط افتراضيًا بالعنوان `127.0.0.1` والمنفذ `11434`. يستخدم السكربت أدناه المكتبة القياسية فقط. يسرد النماذج المحلية، ويتخطى المدخلات التي تشير إلى مضيف بعيد، ويطرح سؤالًا واحدًا، ويبلّغ عن السرعة.

احفظه باسم `local_llm.py`.

```python
import json, sys, urllib.error, urllib.request

BASE = "http://127.0.0.1:11434"  # this computer only

def http(path, payload=None):
    data = None if payload is None else json.dumps(payload).encode()
    req = urllib.request.Request(BASE + path, data=data, headers={"Content-Type": "application/json"})
    # An empty ProxyHandler keeps the request away from any system proxy.
    opener = urllib.request.build_opener(urllib.request.ProxyHandler({}))
    with opener.open(req, timeout=600) as r:
        return json.load(r)

def local_models(call=http):
    """Installed models that run here: entries pointing at a remote host are skipped."""
    found = call("/api/tags").get("models", [])
    return [(m["name"], m.get("size", 0)) for m in found
            if not m.get("remote_host") and not m.get("remote_model")]

def ask(model, prompt, call=http):
    names = [name for name, _ in local_models(call)]
    if model not in names and model + ":latest" in names:
        model += ":latest"  # a name typed without a tag means ":latest"
    if model not in names:
        raise ValueError("not an installed local model: " + model)
    r = call("/api/generate", {"model": model, "prompt": prompt, "stream": False})
    seconds = r.get("eval_duration", 0) / 1e9  # the API reports nanoseconds
    speed = r.get("eval_count", 0) / seconds if seconds else 0.0
    return r.get("response", ""), speed

def fake(path, payload=None):
    """Made-up replies, so the logic can be tested with no Ollama and no network."""
    if path == "/api/tags":
        return {"models": [{"name": "demo:small", "size": 2_000_000_000},
                           {"name": "demo:remote", "size": 400, "remote_host": "https://example.com"}]}
    return {"response": "Hello from the fake model.", "eval_count": 50, "eval_duration": 2_000_000_000}

def selftest():
    assert local_models(fake) == [("demo:small", 2_000_000_000)]
    text, speed = ask("demo:small", "hi", fake)
    assert speed == 25.0 and text.startswith("Hello")
    try:
        ask("demo:remote", "hi", fake)
    except ValueError as e:
        print("blocked:", e)
    else:
        raise AssertionError("a remote model was accepted")
    print(f"fake run: {speed:.1f} tokens per second")
    print("self-test passed")

def main(argv):
    if not argv:
        return selftest()
    try:
        if argv[0] == "list":
            for name, size in local_models():
                print(f"{name}  {size / 1e9:.1f} GB on disk")
        elif argv[0] == "ask" and len(argv) == 3:
            text, speed = ask(argv[1], argv[2])
            print(text)
            print(f"\n[{speed:.1f} tokens per second]")
        else:
            sys.exit('usage: local_llm.py [list | ask MODEL "question"]')
    except urllib.error.HTTPError as e:
        sys.exit(f"Ollama answered with HTTP {e.code}. Check the model name.")
    except OSError:  # refused, reset or timed out
        sys.exit("No answer on 127.0.0.1:11434. Is Ollama installed and running?")
    except ValueError as e:
        sys.exit(str(e))

if __name__ == "__main__":
    main(sys.argv[1:])
```

شغّله أولًا دون وسائط. يستخدم هذا الوضع ردودًا مختلقة، فيعمل دون Ollama ودون شبكة:

```bash
python3 local_llm.py
```

هذه مخرجات تشغيلنا:

```text
blocked: not an installed local model: demo:remote
fake run: 25.0 tokens per second
self-test passed
```

الرقم 25 يأتي من أرقام مزيفة في السكربت. ولا يقول شيئًا عن عتادك. ومع تشغيل Ollama استخدم الأوامر الحقيقية:

```bash
python3 local_llm.py list
python3 local_llm.py ask MODEL_NAME "Rewrite this politely: send me the file now."
```

السرعة هي `eval_count` مقسومة على `eval_duration`. تبلّغ [واجهة generate](https://docs.ollama.com/api/generate) المدة بالنانوثانية، فيقسم السكربت على مليار. والواجهة تبث الرد افتراضيًا. يضبط السكربت `stream` على false ليحصل على رد JSON واحد. ويعتمد فحص البعد على حقلي `remote_host` و`remote_model` في [قائمة النماذج](https://docs.ollama.com/api/tags). إنه شبكة أمان، لا بديل عن الوضع المحلي فقط.

## نظرة أعمق

**طول السياق.** هو مقدار النص الذي يستطيع النموذج مراعاته دفعة واحدة، ويُعد بـ[التوكنات](@guide:tokens). تقول [صفحة طول السياق](https://docs.ollama.com/context-length) في Ollama إن القيمة الافتراضية تعتمد على ذاكرة الرسوميات المتاحة، وإن النافذة الأكبر تحتاج ذاكرة أكثر. إذا بدا أن مستندًا طويلًا يُتجاهل فهذا سبب محتمل. تحقق من القيمة الافتراضية الحالية هناك لأنها قد تتغير. ويشرح دليلنا عن [مشكلات نافذة السياق](@guide:context) الأعراض.

يمكنك ضبطه عند تشغيل الخادم:

```bash
OLLAMA_CONTEXT_LENGTH=8192 ollama serve
```

**الذاكرة بعد الرد.** تقول الأسئلة الشائعة إن النموذج يبقى محمّلًا بضع دقائق افتراضيًا. يغيّر ذلك الإعداد `keep_alive`، ويفرّغه `ollama stop` فورًا.

**من يستطيع الوصول إلى الواجهة.** تنص [صفحة المصادقة](https://docs.ollama.com/api/authentication) على أن الواجهة المحلية لا تحتاج مصادقة. العنوان الافتراضي لا يقبل الاتصالات إلا من حاسوبك. وتغيير `OLLAMA_HOST` إلى `0.0.0.0` يعرّضها لشبكتك. لا تفعل ذلك إلا بعد وضع تحكم في الوصول أمامها.

**مساحة القرص.** النماذج كبيرة. تسرد الأسئلة الشائعة المجلد الافتراضي لكل نظام والمتغير `OLLAMA_MODELS` لنقله.

**احكم على الجودة بحالاتك أنت.** اكتب عشرة مدخلات حقيقية وشكل الإجابة الجيدة. شغّلها على نموذجين. ويوضح دليلنا عن [تقييم LLM](@guide:llm-eval) كيف تبقي المقارنة عادلة.

## حل المشكلات

- **لا رد على المنفذ 11434.** ‏Ollama لا يعمل. افتح التطبيق أو شغّل `ollama serve`.
- **النموذج غير موجود.** شغّل `ollama ls` وانسخ الاسم بدقة، بما فيه الجزء بعد النقطتين.
- **ردود بطيئة جدًا.** افحص `ollama ps`. جرّب نموذجًا أصغر أو سياقًا أقصر.
- **يفشل التنزيل خلف شبكة الشركة.** قد تحتاج وكيل شبكة (proxy). راجع الأسئلة الشائعة، واسأل فريق تقنية المعلومات أولًا.
- **إجابات واثقة لكنها خاطئة.** قد تختلق النماذج الصغيرة حقائق. تحقق من كل ما يهم من مصدر أولي.

## متى لا تنطبق هذه النصيحة

تغطي هذه الصفحة شخصًا واحدًا على حاسوب واحد. يحتاج خادم الفريق المشترك إلى مصادقة وتسجيل وتحديثات ومسؤول. وقد تمنع بيئة عمل منظمة البرامج غير المعتمدة حتى لو عملت دون اتصال. اختبرنا وضع السكربت غير المتصل فقط. ولم نقس أداء النماذج أو العتاد لهذه الصفحة، فلا ندّعي شيئًا عن السرعة.

## الأسئلة الشائعة

### هل أحتاج الإنترنت لاستخدام Ollama؟

تحتاجه لتنزيل Ollama والنماذج. بعد ذلك تعمل النماذج المحلية على جهازك. اختبر والشبكة مطفأة، كما ورد أعلاه.

### هل أحتاج بطاقة رسوميات؟

لا. تصف الأسئلة الشائعة نماذج تعمل بالكامل على CPU. وتوقّع أن يكون ذلك أبطأ من GPU.

### هل أحتاج حسابًا أو مفتاح API؟

لا للواجهة المحلية. تسجيل الدخول للنماذج السحابية وبعض ميزات النشر أو التنزيل.

### هل يستطيع النموذج المحلي قراءة ملفاتي؟

ليس من تلقاء نفسه. لا يرى النموذج إلا النص الذي ترسله. لكن أداة أو وكيلًا تربطه به قد يقرأ الملفات، فافحص صلاحياته.

### كيف أحدّثه أو أزيله؟

تقول الأسئلة الشائعة إن تطبيقي macOS وWindows ينزّلان التحديثات تلقائيًا، وإن مستخدمي Linux يعيدون تشغيل سكربت التثبيت. احذف النماذج بـ `ollama rm`.
