---
id: ai-crawlers
title: Блокируем ИИ-боты в robots.txt, но не ИИ-поиск
description: Какие ИИ-боты собирают данные для обучения, а какие для поиска, готовый robots.txt и проверка на Python: разные версии могут отвечать по-разному.
order: 201
category: workflows
tags: robots.txt|ИИ-краулеры|SEO
tagkeys: robots-txt|ai-crawlers|seo
flow: Выбрать цель>Найти имена ботов>Написать robots.txt>Запустить проверку>Читать логи сервера
glance: Обучение=GPTBot, ClaudeBot|Поиск=OAI-SearchBot, Claude-SearchBot|Это не=защитный барьер
anchors: блокировать ИИ-краулеры|robots.txt для ИИ-ботов|заблокировать GPTBot|что такое llms.txt
sources: OpenAI: Overview of crawlers|https://developers.openai.com/api/docs/bots;;Anthropic: web crawling and how to block it|https://support.claude.com/en/articles/8896518-does-anthropic-crawl-data-from-the-web-and-how-can-site-owners-block-the-crawler;;Google: common crawlers|https://developers.google.com/search/docs/crawling-indexing/google-common-crawlers;;Perplexity: crawlers|https://docs.perplexity.ai/guides/bots;;RFC 9309: Robots Exclusion Protocol|https://www.rfc-editor.org/rfc/rfc9309;;Python: urllib.robotparser|https://docs.python.org/3/library/urllib.robotparser.html;;Google: AI features and your website|https://developers.google.com/search/docs/appearance/ai-features;;The llms.txt proposal|https://llmstxt.org/
related: safety, mcp, tokens
level: Начинающий
value: Файл robots.txt, разделяющий обучающих и поисковых ботов, исполняемый матчер по RFC 9309 и измеренный результат: Python 3.9.6 и 3.15.2 читают один файл по-разному.
format: mini-project
opening: question
date: 2026-12-14
publish_at: 2026-12-14T05:00
verified: 2026-12-05
code_test: run
approved: 2026-12-05 owner standing rule 2026-12-04: web articles publish when QA passes; translation reviewed by a separate AI agent (owner decision 2026-12-05 relayed by coordinating session: no native review)
---

Как не отдать свои тексты в обучающие данные ИИ и при этом получать ссылки, когда люди спрашивают ChatGPT или Claude? Коротко: в `robots.txt` **заблокируйте обучающих ботов** (`GPTBot`, `ClaudeBot`, токен `Google-Extended`) и **не трогайте поисковых** (`OAI-SearchBot`, `Claude-SearchBot`, `PerplexityBot`). Положите этот файл в корень домена:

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

Замените `/private/` и адрес карты сайта на свои. Если удобнее форма, воспользуйтесь нашим [генератором robots.txt и llms.txt](/ru/apps/llms-txt-robots-generator/).

## Что делает каждый бот

Таблица сводит документацию самих компаний, прочитанную 2026-12-05. Имена и правила меняются, поэтому перед правкой рабочего файла откройте источник.

| Имя в robots.txt | Компания | Заявленное назначение | Примечание |
| --- | --- | --- | --- |
| `GPTBot` | [OpenAI](https://developers.openai.com/api/docs/bots) | Контент, который может использоваться для обучения | Настраивается независимо от поискового бота |
| `OAI-SearchBot` | OpenAI | Показ страниц в поиске ChatGPT | Отказ убирает вас из поисковых ответов; навигационные ссылки могут остаться |
| `ChatGPT-User` | OpenAI | Загрузки по запросу пользователя | robots.txt «may not apply» (может не применяться) |
| `ClaudeBot` | [Anthropic](https://support.claude.com/en/articles/8896518-does-anthropic-crawl-data-from-the-web-and-how-can-site-owners-block-the-crawler) | Контент, который может пойти в обучение | `Crawl-delay` поддерживается |
| `Claude-SearchBot` | Anthropic | Улучшение результатов поиска | Блокировка может снизить видимость |
| `Claude-User` | Anthropic | Загрузка страниц для ответа пользователю | Блокировка прекращает такую загрузку |
| `Google-Extended` | [Google](https://developers.google.com/search/docs/crawling-indexing/google-common-crawlers) | Обучение будущих моделей Gemini и [grounding в продуктах Gemini](https://developers.google.com/crawling/docs/google-extended); на Google Поиск не влияет | Отдельного HTTP user agent нет; блокировка может убрать вас как источник там |
| `PerplexityBot` | [Perplexity](https://docs.perplexity.ai/guides/bots) | Результаты поиска Perplexity | Заявлено, что не используется для обучения базовых моделей |
| `Perplexity-User` | Perplexity | Загрузки по запросу пользователя | Заявлено, что обычно игнорирует robots.txt |

Строки с загрузками по инициативе пользователя показывают границу: robots.txt не гарантирует, что ни одна машина никогда не прочтёт страницу.

## Чего robots.txt не может

- **Это не защита.** [RFC 9309](https://www.rfc-editor.org/rfc/rfc9309) говорит, что эти правила не являются формой авторизации доступа. Приватные материалы держите за логином.
- **Он не удаляет страницы из Google.** [Google](https://developers.google.com/search/docs/crawling-indexing/robots/intro) сообщает, что заблокированный URL всё равно может попасть в индекс, если на него ссылаются. Для этого нужен `noindex` или пароль.
- **Он не возвращает уже собранные данные.** Anthropic описывает блокировку `ClaudeBot` как сигнал исключить **будущие** материалы из обучающих наборов.

## Ловушка с порядком правил

По RFC 9309 побеждает **самое длинное совпавшее правило**, а если `Allow` и `Disallow` равнозначны, следует применять `Allow`. Многие считают, что побеждает первая строка.

Мы пропустили один файл через `urllib.robotparser` из [стандартной библиотеки Python](https://docs.python.org/3/library/urllib.robotparser.html). В нём `Disallow: /private/` стоит перед `Allow: /private/press/`:

| Python | Может ли поисковый бот читать `/private/press/a`? |
| --- | --- |
| 3.9.6 | Нет (побеждает более раннее правило) |
| 3.15.2 | Да (самое длинное совпадение) |

Мы проверили только эти две версии, на macOS. Практический вывод: не доверяйте проверялке, пока не знаете, как она сопоставляет правила. Чтобы обе трактовки давали верный результат, ставьте узкую строку `Allow` **перед** широким `Disallow`.

## Проверьте свой файл за пять минут

Скрипт ниже использует только стандартную библиотеку. Подставьте свой файл вместо `ROBOTS` и запустите `python3 check_robots.py`. Столбец `rfc` — это наш короткий матчер по RFC 9309 (достаточен для `*` и `$`). Столбец `stdlib` показывает, что отвечает ваш Python.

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

На что смотреть с файлом из примера (ваши значения зависят от ваших правил): `GPTBot` должен давать `False` для всех путей, а `OAI-SearchBot` должен давать `True` для `/guide/`. Если столбцы расходятся, результат зависит от того, кто читает файл, поэтому переставьте строки.

Частая ошибка: если у бота есть своя группа, он использует **только** её и не добавляет правила из `*`. В примере выше `GPTBot` заблокирован везде, поэтому ничего не теряется. Если вы создаёте группу лишь ради `Crawl-delay`, скопируйте в неё свои строки `Disallow`.

## Нужен ли llms.txt

[llms.txt](https://llmstxt.org/) — это **предложение**, опубликованное в сентябре 2024 года: файл Markdown, обычно в корне сайта, с обязательным заголовком H1, затем необязательными кратким описанием и списками ссылок. Он ничего не блокирует.

Для Google Поиска [официальная документация](https://developers.google.com/search/docs/appearance/ai-features) говорит, что такие файлы не используются и ранжированию не помогают и не вредят. Считайте это дополнением для инструментов, которые сами решают его читать, а не SEO-приёмом.

## Для тех, кто хочет глубже

После выкладки откройте `https://example.com/robots.txt` (со своим доменом) и убедитесь, что сервер отдаёт нужный текст. По RFC 9309 краулерам не следует использовать кешированную копию дольше 24 часов, если только файл не стал недоступен, а OpenAI отмечает, что изменения для поиска вступают в силу примерно за 24 часа.

Затем читайте логи сервера. Строку user-agent можно подделать, поэтому при фильтрации на фаерволе сверяйтесь со списками IP, которые публикует компания (OpenAI и Perplexity это делают). Anthropic отмечает, что блокировка по IP может ненадёжно сохранять ваш отказ.

Читайте также: [безопасное использование ИИ](@guide:safety), [что такое токены](@guide:tokens), [что такое MCP](@guide:mcp), [настройки приватности ИИ](@guide:ai-privacy-checklist) и [галлюцинации ИИ](@guide:hallucination).

→ [Нужен ли вам ИИ-агент: дерево решений](@guide:agents)

## Частые вопросы

### Потеряю ли я трафик из ChatGPT, если заблокирую GPTBot?

OpenAI документирует `GPTBot` и `OAI-SearchBot` как независимые настройки. Заблокировать первого и разрешить второго вполне допустимо.

### Вредит ли блокировка Google-Extended позициям в Google?

Google описывает `Google-Extended` как управляющий токен, отдельный от `Googlebot`, который обслуживает Поиск. Не блокируйте `Googlebot`, если хотите остаться в Google.

### Что если я хочу заблокировать всех ИИ-ботов?

Таблица охватывает только OpenAI, Anthropic, Google и Perplexity. Добавьте эти имена в группу с `Disallow: /`, а также другие, найденные в логах; robots.txt не может гарантировать, что заблокирован каждый ИИ-бот. Взамен вы теряете цитирование в ИИ-поиске, а загрузки по инициативе пользователя всё равно возможны.

### Как часто пересматривать файл?

Раз в несколько месяцев. Компании могут добавлять новые имена ботов, а неуказанное имя попадает в группу `*`.
