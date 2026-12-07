---
id: ai-crawlers
title: حجب زواحف الذكاء الاصطناعي في robots.txt مع بقاء البحث
description: أي روبوتات الذكاء الاصطناعي تُدرّب وأيها تبحث، وملف robots.txt جاهز للنسخ، وفحص بلغة Python لأن المكتبة القياسية قد تختلف إجابتها حسب الإصدار.
order: 201
category: workflows
tags: robots.txt|زواحف الذكاء الاصطناعي|SEO
tagkeys: robots-txt|ai-crawlers|seo
flow: حدّد هدفك>ابحث عن أسماء الروبوتات>اكتب robots.txt>شغّل الفحص>اقرأ سجلات الخادم
glance: التدريب=GPTBot, ClaudeBot|البحث=OAI-SearchBot, Claude-SearchBot|ليس=حاجزًا أمنيًا
anchors: حجب زواحف الذكاء الاصطناعي|robots.txt لروبوتات الذكاء الاصطناعي|حجب GPTBot|ما هو llms.txt
sources: OpenAI: نظرة عامة على الزواحف|https://developers.openai.com/api/docs/bots;;Anthropic: الزحف على الويب وكيفية حجبه|https://support.claude.com/en/articles/8896518-does-anthropic-crawl-data-from-the-web-and-how-can-site-owners-block-the-crawler;;Google: الزواحف الشائعة|https://developers.google.com/search/docs/crawling-indexing/google-common-crawlers;;Perplexity: الزواحف|https://docs.perplexity.ai/guides/bots;;RFC 9309: بروتوكول استبعاد الروبوتات|https://www.rfc-editor.org/rfc/rfc9309;;Python: urllib.robotparser|https://docs.python.org/3/library/urllib.robotparser.html;;Google: ميزات الذكاء الاصطناعي وموقعك|https://developers.google.com/search/docs/appearance/ai-features;;مقترح llms.txt|https://llmstxt.org/
related: safety, mcp, tokens
level: مبتدئ
value: ملف robots.txt يفصل روبوتات التدريب عن روبوتات البحث، ومطابق قابل للتشغيل وفق RFC 9309، ونتيجة مقاسة تبيّن أن Python 3.9.6 و3.15.2 يقرآن الملف نفسه قراءتين مختلفتين.
format: mini-project
opening: question
date: 2026-12-09
publish_at: 2026-12-09T07:00
verified: 2026-12-05
code_test: run
approved: 2026-12-05 owner standing rule 2026-12-04: web articles publish when QA passes; translation reviewed by a separate AI agent (owner decision 2026-12-05 relayed by coordinating session: no native review)
---

كيف تُبقي كتاباتك خارج بيانات تدريب الذكاء الاصطناعي، وتظل مع ذلك مصدرًا يُستشهد به حين يسأل الناس ChatGPT أو Claude؟ الجواب باختصار: في `robots.txt` **احجب روبوتات التدريب** (`GPTBot` و`ClaudeBot` والرمز `Google-Extended`) و**اترك روبوتات البحث** (`OAI-SearchBot` و`Claude-SearchBot` و`PerplexityBot`). ضع هذا الملف في جذر نطاقك:

```text
# Training crawlers: blocked
User-agent: GPTBot
User-agent: ClaudeBot
User-agent: Google-Extended
Disallow: /

# Everyone else, including AI search bots
User-agent: *
Disallow: /private/

Sitemap: https://example.com/sitemap.xml
```

غيّر `/private/` وعنوان خريطة الموقع إلى ما يخصك. وإن كنت تفضّل أداة تملأ خاناتها، فاستخدم [مولّد robots.txt وllms.txt](/ar/apps/llms-txt-robots-generator/).

## ماذا يفعل كل روبوت

يلخّص هذا الجدول توثيق كل شركة نفسها، كما قُرئ في 2026-12-05. الأسماء والسياسات تتغير، فافتح المصدر قبل تعديل ملف يعمل فعليًا.

| الاسم في robots.txt | الشركة | الغرض الموثّق | ملاحظة |
| --- | --- | --- | --- |
| `GPTBot` | [OpenAI](https://developers.openai.com/api/docs/bots) | محتوى قد يُستخدم في التدريب | يُضبط بمعزل عن روبوت البحث |
| `OAI-SearchBot` | OpenAI | عرض الصفحات في بحث ChatGPT | الانسحاب يُخرجك من إجابات البحث؛ وقد تبقى الروابط التنقلية |
| `ChatGPT-User` | OpenAI | جلب طلبه المستخدم | robots.txt «may not apply» (قد لا ينطبق) |
| `ClaudeBot` | [Anthropic](https://support.claude.com/en/articles/8896518-does-anthropic-crawl-data-from-the-web-and-how-can-site-owners-block-the-crawler) | محتوى قد يساهم في التدريب | `Crawl-delay` مدعوم |
| `Claude-SearchBot` | Anthropic | تحسين نتائج البحث | الحجب قد يقلل الظهور |
| `Claude-User` | Anthropic | جلب الصفحات للإجابة على مستخدم | الحجب يوقف ذلك الجلب |
| `Google-Extended` | [Google](https://developers.google.com/search/docs/crawling-indexing/google-common-crawlers) | تدريب نماذج Gemini المستقبلية و[الإسناد (grounding) في منتجات Gemini](https://developers.google.com/crawling/docs/google-extended)؛ بلا أثر على بحث Google | ليس له وكيل مستخدم HTTP مستقل؛ وحجبه قد يزيلك كمصدر هناك |
| `PerplexityBot` | [Perplexity](https://docs.perplexity.ai/guides/bots) | نتائج بحث Perplexity | تذكر الشركة أنه لا يُستخدم لتدريب النماذج الأساسية |
| `Perplexity-User` | Perplexity | جلب طلبه المستخدم | تذكر الشركة أنه يتجاهل robots.txt عمومًا |

صفوف الجلب الذي يبدؤه المستخدم تُظهر الحدّ: robots.txt لا يضمن ألا تقرأ أي آلة صفحتك أبدًا.

## ثلاثة أشياء لا يستطيعها robots.txt

- **ليس أداة أمان.** ينص [RFC 9309](https://www.rfc-editor.org/rfc/rfc9309) على أن هذه القواعد ليست شكلًا من أشكال تفويض الوصول. المواد الخاصة مكانها خلف تسجيل الدخول.
- **لا يحذف الصفحات من Google.** تقول [Google](https://developers.google.com/search/docs/crawling-indexing/robots/intro) إن الرابط المحجوب قد يُفهرس مع ذلك إذا ربط به آخرون. استخدم `noindex` أو كلمة مرور لهذا الغرض.
- **لا يسترجع بيانات جُمعت سابقًا.** تصف Anthropic حجب `ClaudeBot` بأنه إشارة لاستبعاد المواد **المستقبلية** من مجموعات بيانات التدريب.

## فخ ترتيب القواعد

ينص RFC 9309 على أن **أطول قاعدة مطابقة** هي الفائزة، وعند تكافؤ `Allow` و`Disallow` ينبغي استخدام `Allow`. كثيرون يفترضون أن السطر الأول هو الفائز.

مرّرنا ملفًا واحدًا عبر `urllib.robotparser` من [مكتبة Python القياسية](https://docs.python.org/3/library/urllib.robotparser.html). الملف يضع `Disallow: /private/` قبل `Allow: /private/press/`:

| Python | هل يقرأ روبوت بحث المسار `/private/press/a`؟ |
| --- | --- |
| 3.9.6 | لا (القاعدة الأسبق تفوز) |
| 3.15.2 | نعم (أطول مطابقة) |

لم نختبر إلا هذين الإصدارين، على macOS. الخلاصة العملية: لا تثق بأداة فحص حتى تعرف كيف تطابق القواعد. ولتأمن مع القراءتين معًا، ضع سطر `Allow` الضيق **قبل** سطر `Disallow` الواسع.

## افحص ملفك في خمس دقائق

السكربت أدناه يستخدم المكتبة القياسية فقط. استبدل `ROBOTS` بملفك وشغّل `python3 check_robots.py`. العمود `rfc` هو مطابقنا المختصر المكتوب وفق RFC 9309 (يكفي للرمزين `*` و`$`). والعمود `stdlib` هو ما يجيب به Python لديك.

```python
import re
from urllib import robotparser

ROBOTS = """\
User-agent: GPTBot
Disallow: /

User-agent: OAI-SearchBot
User-agent: Claude-SearchBot
User-agent: *
Disallow: /private/
Allow: /private/press/
"""

def groups(text):
    out, agents, rules = [], [], []
    for line in text.splitlines():
        line = line.split("#")[0].strip()
        if ":" not in line:
            continue
        key, value = [x.strip() for x in line.split(":", 1)]
        key = key.lower()
        if key == "user-agent":
            if rules:
                out.append((agents, rules))
                agents, rules = [], []
            agents.append(value.lower())
        elif key in ("allow", "disallow"):
            rules.append((key, value))
    out.append((agents, rules))
    return out

def allowed(text, bot, path):
    g = groups(text)
    rules = [r for a, rs in g if bot.lower() in a for r in rs]
    if not any(bot.lower() in a for a, _ in g):
        rules = [r for a, rs in g if "*" in a for r in rs]
    best = (0, True)
    for kind, pattern in rules:
        if not pattern:
            continue
        regex = re.escape(pattern).replace(r"\*", ".*").replace(r"\$", "$")
        if re.match(regex, path):
            best = max(best, (len(pattern), kind == "allow"))
    return best[1]

def stdlib(text, bot, path):
    p = robotparser.RobotFileParser()
    p.parse(text.splitlines())
    return p.can_fetch(bot, "https://example.com" + path)

for bot in ["GPTBot", "OAI-SearchBot", "Claude-SearchBot", "ClaudeBot", "PerplexityBot"]:
    for path in ["/guide/", "/private/a", "/private/press/a"]:
        print(f"{bot:17} {path:17} rfc={allowed(ROBOTS, bot, path)!s:5} stdlib={stdlib(ROBOTS, bot, path)}")

```

ما تبحث عنه في الملف النموذجي (قيمك تتوقف على قواعدك أنت): ينبغي أن يكون `GPTBot` بقيمة `False` لكل مسار، وأن يكون `OAI-SearchBot` بقيمة `True` للمسار `/guide/`. إذا اختلف العمودان فمعنى ملفك يتوقف على من يقرؤه، فأعد ترتيب الأسطر.

خطأ سهل الوقوع: حين يكون للروبوت مجموعة خاصة فإنه يستخدم تلك المجموعة **وحدها** ولا يضيف قواعد `*`. في المثال أعلاه `GPTBot` محجوب في كل مكان، فلا يضيع شيء. أما إن أنشأت مجموعة لمجرد إضافة `Crawl-delay`، فانسخ أسطر `Disallow` إليها.

## هل تحتاج إلى llms.txt؟

[llms.txt](https://llmstxt.org/) **مقترح** نُشر في سبتمبر 2024: ملف Markdown يوضع عادة في جذر الموقع، بعنوان H1 إلزامي، ثم ملخص اختياري وقوائم روابط. وهو لا يحجب شيئًا.

وبالنسبة إلى بحث Google، يقول [التوثيق الرسمي](https://developers.google.com/search/docs/appearance/ai-features) إن هذه الملفات لا تُستخدم ولا تنفع الترتيب ولا تضرّه. اعتبره إضافة للأدوات التي تختار قراءته، لا حيلة SEO.

## نظرة أعمق

بعد النشر افتح `https://example.com/robots.txt` (بنطاقك أنت) وتأكد أن الخادم يعيد النص الصحيح. وفق RFC 9309 ينبغي ألا تستخدم الزواحف نسخة مخزنة أكثر من 24 ساعة إلا إذا تعذّر الوصول إلى الملف، وتذكر OpenAI أن تغييرات البحث تستغرق نحو 24 ساعة.

ثم اقرأ سجلات خادمك. يمكن تزوير سلسلة user-agent، فإن كنت ترشّح على جدار الحماية فقارن بقوائم عناوين IP التي تنشرها الشركة (تنشرها OpenAI وPerplexity). وتشير Anthropic إلى أن حجب IP قد لا يحفظ انسحابك حفظًا موثوقًا.

قراءات ذات صلة: [استخدام الذكاء الاصطناعي بأمان](@guide:safety)، و[ما هي التوكنات (tokens)](@guide:tokens)، و[ما هو MCP](@guide:mcp)، و[قائمة إعدادات خصوصية الذكاء الاصطناعي](@guide:ai-privacy-checklist)، و[هلوسات الذكاء الاصطناعي](@guide:hallucination).

→ [هل تحتاج وكيل ذكاء اصطناعي؟ شجرة قرار](@guide:agents)

## الأسئلة الشائعة

### هل يُفقدني حجب GPTBot زيارات ChatGPT؟

توثّق OpenAI أن `GPTBot` و`OAI-SearchBot` إعدادان مستقلان. حجب الأول مع السماح للثاني إعداد صحيح.

### هل يضرّ حجب Google-Extended بترتيبي في Google؟

تصف Google الرمز `Google-Extended` بأنه رمز تحكم منفصل عن `Googlebot` الذي يخدم البحث. لا تحجب `Googlebot` إن أردت البقاء في Google.

### ماذا لو أردت حجب كل روبوتات الذكاء الاصطناعي؟

الجدول لا يشمل إلا OpenAI وAnthropic وGoogle وPerplexity. أضف تلك الأسماء إلى مجموعة `Disallow: /`، مع غيرها مما تجده في سجلاتك؛ فلا يمكن لـ robots.txt أن يضمن حجب كل روبوت ذكاء اصطناعي. المقابل أنك تتخلى عن الاستشهاد بك في بحث الذكاء الاصطناعي، وقد يستمر الجلب الذي يبدؤه المستخدم.

### كم مرة أراجع الملف؟

كل بضعة أشهر. قد تضيف الشركات أسماء روبوتات، وأي اسم لم تدرجه يقع ضمن مجموعة `*`.
