---
id: agent-skills
title: Что такое Agent Skills? Как написать первый SKILL.md
seo_title: Что такое Agent Skills? Ваш первый SKILL.md
description: Agent Skills — это папки с инструкциями, которые ИИ-агент загружает по необходимости. Формат SKILL.md, правка слабого черновика, проверка на Python и тест.
order: 243
category: agents-tools
tags: Agent Skills|SKILL.md|ИИ-агенты
tagkeys: agent-skills|skill-md|ai-agents
flow: Заметить повторяющуюся задачу>Написать описание>Написать шаги>Проверить файл>Проверить срабатывание
glance: Навык — это=папка с SKILL.md|Обязательно=name и description|Загружается=поэтапно, только когда нужно
anchors: что такое agent skills|как написать SKILL.md|руководство по agent skills|Claude skills
sources: Agent Skills specification|https://agentskills.io/specification;;Agent Skills overview (open format)|https://agentskills.io/home;;Claude: Agent Skills overview|https://platform.claude.com/docs/en/agents-and-tools/agent-skills/overview;;Claude: skill authoring best practices|https://platform.claude.com/docs/en/agents-and-tools/agent-skills/best-practices;;Claude Code: skills|https://code.claude.com/docs/en/skills
related: claude-md-project-setup, claude-code, mcp, prompt-injection
level: Средний
value: Построчное исправление слабого SKILL.md, запускаемая проверка правил фронтматтера на одной стандартной библиотеке и таблица тестов, когда навык должен и не должен срабатывать.
format: teardown
opening: definition-contrast
date: 2027-03-11
publish_at: 2027-03-11T05:00
verified: 2026-12-05
code_test: run
approved: 2026-12-05 owner standing rule 2026-12-04: web articles publish when QA passes; translation reviewed by a separate AI agent (owner decision 2026-12-05 relayed by coordinating session: no native review)
---

Промпт говорит модели, что делать **в этот раз**. Agent skill (навык агента) — это сохранённая процедура, которую агент может взять **всякий раз, когда появляется подходящая задача**. Конкретно навык — это папка с файлом `SKILL.md`: сверху короткое имя и описание, затем инструкции в Markdown, а также необязательные скрипты и справочные файлы. Агент сначала видит имя и описание, а остальное открывает, только когда этого требует задача.

Формат разработала Anthropic и выпустила как [открытый стандарт](https://agentskills.io/home), который поддерживают несколько агентных продуктов. Поддержка отдельных возможностей различается, поэтому проверяйте документацию своего инструмента.

## Что внутри навыка

[Спецификация](https://agentskills.io/specification) требует только `SKILL.md`. Остальные папки — это соглашения:

```text
weekly-report/
├── SKILL.md        обязательно: метаданные и инструкции
├── scripts/        необязательно: код, который агент может запускать
├── references/     необязательно: документы, читаемые по запросу
└── assets/         необязательно: шаблоны и прочие файлы
```

Загрузка идёт поэтапно, в документации это называется "progressive disclosure" (постепенное раскрытие):

| Этап | Что загружается | Когда |
| --- | --- | --- |
| Обнаружение | `name` и `description` | При запуске, для каждого навыка |
| Активация | Тело `SKILL.md` | Когда задача подходит |
| Выполнение | Файлы и скрипты, на которые есть ссылки | Только по необходимости |

Так [контекстное окно](@guide:context) остаётся свободным, пока навык не понадобится. Спецификация советует держать главный файл короче 500 строк и выносить подробности в отдельные файлы.

## Навык, файл проекта, MCP-сервер или промпт?

| Вам нужно | Берите |
| --- | --- |
| Разовый запрос | Обычный [хорошо написанный промпт](@guide:prompts) |
| Факты и правила, действующие в каждом сеансе | Файл проекта, например [CLAUDE.md](@guide:claude-md-project-setup) |
| Многошаговая процедура, нужная время от времени | Навык |
| Доступ к внешней системе или данным | Инструмент или [MCP-сервер](@guide:mcp) |
| То, что должно происходить каждый раз без исключений | Код или хук, а не формулировки |

[Документация Claude Code](https://code.claude.com/docs/en/skills) делает вторую строку конкретной: создавайте навык, когда вы раз за разом вставляете в чат одну и ту же процедуру или когда раздел CLAUDE.md из факта превратился в процедуру. Навык и MCP-сервер могут работать вместе: сервер даёт действие, навык объясняет, как ваша команда им пользуется.

## Разбор: слабый черновик

Это пример, написанный для статьи, а не файл реального проекта.

```markdown
---
name: Weekly_Report
description: Helps with reports.
---
# Weekly report
Follow references/format.md.
```

**`name: Weekly_Report`** нарушает формат. Имя содержит не более 64 символов, использует строчные буквы, цифры и дефисы, не начинается и не заканчивается дефисом, не имеет двойного дефиса и должно совпадать с именем папки. Платформа Claude также [резервирует слова](https://platform.claude.com/docs/en/agents-and-tools/agent-skills/overview) "claude" и "anthropic".

**`description: Helps with reports.`** допустимо, но бесполезно. Именно эту строку агент сравнивает с вашим запросом. Она должна говорить, что делает навык **и когда его использовать**, словами, которые люди действительно набирают. Её длина может быть до 1024 символов. [Руководство по написанию](https://platform.claude.com/docs/en/agents-and-tools/agent-skills/best-practices) от Anthropic советует писать её в третьем лице.

**Тело** лишь отсылает в другое место, а файла, на который оно ссылается, в примере нет. Читатель файла не узнает ни шагов, ни ограничений, ни формы результата.

## Исправленная версия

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

Что изменилось и почему:

- Описание теперь называет задачу и фразы, которые должны запускать навык.
- Шаги идут по порядку и говорят, что делать, когда входных данных нет.
- Правила задают ограничения, в том числе запрет отправлять что-либо.
- У результата есть форма, которую можно проверить.

Руководство также просит исходить из того, что модель уже многое умеет. Не объясняйте, что такое отчёт. Пишите то, чего она знать не может: ваши заголовки, ваши ограничения, ваши исключения.

## Проверьте файл на Python

Сохраните это как `check_skill.py` и запустите `python3 check_skill.py`. Используется только стандартная библиотека. Скрипт читает однострочные поля вида `ключ: значение`, так что это быстрый линтер, а не парсер YAML. К буквам он к тому же строже спецификации и принимает только a–z.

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

Он выводит:

```text
draft ['name: 1-64 of a-z, 0-9, single hyphens inside', 'name must match the folder name', "hint: say when to use it ('Use when ...')"]
fixed OK
```

Проверка "Use when" — это наша собственная привычка, а не правило формата. Для более полной проверки формата спецификация отсылает к своей эталонной библиотеке `skills-ref`.

## Куда его положить

В Claude Code задокументированы такие расположения: `~/.claude/skills/<skill-name>/SKILL.md` для ваших проектов и `.claude/skills/<skill-name>/SKILL.md` внутри репозитория, который можно закоммитить, чтобы поделиться. Можно дать агенту самому выбрать навык или набрать `/skill-name`. Расположения могут измениться, а другие продукты отличаются. В обзоре Anthropic также отмечено, что пользовательские навыки не синхронизируются между claude.ai, API и Claude Code. Если инструмент для вас новый, начните с [руководства по Claude Code для новичка](@guide:claude-code).

## Проверьте, что он срабатывает

Откройте новый сеанс, чтобы прежняя переписка не помогла, и попробуйте:

| Вы пишете | Должен ли навык загрузиться? |
| --- | --- |
| "Write my weekly report from these notes" | Да |
| "Summarize what I finished this week" | Да |
| "Summarize this research paper" | Нет |
| "What is a status code?" | Нет |

Если он не загружается, добавьте в описание слова, которые вы действительно использовали, и убедитесь, что файл лежит в загружаемом месте, а фронтматтер начинается с 1-й строки. Если он загружается слишком часто, сузьте описание. В Claude Code навык с побочными эффектами может задать `disable-model-invocation: true`, чтобы запускать его могли только вы.

Срабатывание — это половина проверки. Сравните результат с навыком и без него на одних и тех же нескольких входных данных. Здесь подходит метод из статьи [оценка LLM для начинающих](@guide:llm-eval).

## Безопасность до установки

Навык — это инструкции и, возможно, код. Относитесь к его установке как к установке программы.

- Используйте навыки, написанные вами или взятые из источника, которому вы доверяете.
- Читайте каждый файл, включая скрипты, в поисках сетевых вызовов или обращений к файлам, которые не объясняются назначением.
- Остерегайтесь навыков, загружающих содержимое извне: оно может нести [внедрённые инструкции](@guide:prompt-injection).
- Не кладите пароли и ключи в файлы навыка.
- Внимательно проверяйте заранее разрешённые инструменты; поле `allowed-tools` отмечено в спецификации как экспериментальное. В Claude Code навык внутри репозитория может с его помощью запускать инструменты, не спрашивая вас, поэтому проверяйте это, прежде чем работать в чужом репозитории.
- Ищите строки, начинающиеся с `!` и команды за ним, или блоки кода, открытые тремя обратными кавычками и `!`. Claude Code может выполнить их ещё до того, как модель прочтёт навык.

Привычки из статьи [как проверять код от ИИ](@guide:review-ai-code) применимы и к приложенным скриптам. Справку по самому инструменту на одной странице смотрите в [шпаргалке по Claude Code](@res:claude-code).

## Для тех, кто хочет глубже

**Пишите тест-кейсы заранее.** Anthropic советует сначала выполнить задачу без навыка, отметить, где она не получается, составить несколько тестовых сценариев, а затем написать лишь столько, сколько нужно, чтобы закрыть эти пробелы.

**Держите ссылки на глубину одного уровня.** Ссылайтесь на вспомогательные файлы прямо из `SKILL.md`. Цепочки файлов, ссылающихся на файлы, могут быть прочитаны лишь частично.

**Хрупкие шаги отдавайте скриптам.** Проверенный скрипт каждый раз ведёт себя одинаково, и в контекст должен попасть только его вывод. Ясно напишите, должен агент запускать скрипт или только читать его.

**Помните об окружении.** Скрипт, работающий на вашем ноутбуке, может не сработать в другом месте. В обзоре сказано, что у навыков в Claude API нет доступа к сети и они не могут устанавливать пакеты во время работы.

## Частые вопросы

### Нужно ли уметь программировать, чтобы написать навык?

Нет. Навык может быть одним файлом Markdown. Скрипты необязательны.

### Навык и агент — это одно и то же?

Нет. [Агент](@guide:agents) — это то, что планирует и действует. Навык — это знания и шаги, которые он может загрузить.

### Всегда ли навык будет соблюдаться?

Нет. Это руководство для модели, и агент может не загрузить его или выполнить не каждую строку. Жёсткие ограничения обеспечивайте правами доступа или кодом.

### Будет ли мой навык работать в других инструментах?

Базовый формат `SKILL.md` общий, но дополнительные поля, расположения и доступные инструменты различаются. Проверьте его в каждом продукте, где собираетесь использовать.
