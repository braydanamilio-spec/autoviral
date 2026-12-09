---
id: agents
title: Нужен ли вам ИИ-агент: дерево решений
description: ИИ-агент, фиксированный процесс или обычный промпт? Дерево решений, рабочий цикл с ограничителями, расчёт токенов и надёжности, меры безопасности.
date: 2026-11-23
order: 6
resource: agents
related: rag, claude-code, prompts
value: Запускаемый агентный цикл с заранее прописанной моделью-заменителем, на котором видно, как срабатывают подтверждение, остановка при повторных вызовах и бюджет токенов, а также наши расчёты роста токенов и надёжности шагов.
verified: 2026-12-04
updated: 2026-12-09
code_test: run
sources: Anthropic: Building effective agents|https://www.anthropic.com/research/building-effective-agents;;Anthropic: Multi-agent research system|https://www.anthropic.com/research/multi-agent-research-system;;Claude docs: Tool use|https://platform.claude.com/docs/en/agents-and-tools/tool-use/overview;;Yao et al.: ReAct|https://arxiv.org/abs/2210.03629;;MCP specification|https://modelcontextprotocol.io/specification;;OWASP: LLM01 Prompt Injection|https://genai.owasp.org/llmrisk/llm01-prompt-injection/
format: decision-tree
opening: number-from-a-source
---

Инженеры Anthropic сообщают, что по их данным агенты обычно расходуют примерно в 4 раза больше токенов, чем чат, а мультиагентные системы примерно в 15 раз больше ([мультиагентная исследовательская система](https://www.anthropic.com/research/multi-agent-research-system)). Это часть цены самостоятельности, и поэтому первый вопрос должен звучать не «как собрать агента?», а «нужен ли он мне?». Эта страница ведёт от вашей ситуации к рекомендации, а затем показывает в работе ограничители небольшого агента.

## Что считать агентом

Чат-бот отвечает на сообщение. **ИИ-агент** движется к цели за несколько шагов: модель выбирает следующее действие, ваша программа запускает **инструмент** (поиск, чтение файлов, запрос к базе, почту), модель читает результат и снова решает, что делать, пока задача не будет выполнена или агента не остановят.

Статья Anthropic [Building effective agents](https://www.anthropic.com/research/building-effective-agents) проводит полезную границу: в **рабочем процессе** модели и инструменты идут по заранее заданным в коде путям, а в **агенте** модель сама динамически управляет своим процессом и выбором инструментов. Та же статья советует искать самое простое решение, а это может означать, что агентная система вообще не нужна.

## Дерево решений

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

| Ситуация | Что использовать | Почему |
| --- | --- | --- |
| Ответы должны опираться на ваши документы | [RAG](@guide:rag) | Один поиск обычно является фиксированным шагом |
| Исправить баг, прогнать тесты, повторить | Агент для программирования, например [Claude Code](@guide:claude-code) | Тесты проверяют результат, а вы просматриваете изменения |
| Каждое утро раскладывать заявки по таблице | Рабочий процесс | Шаги никогда не меняются |
| «Улучшите наш маркетинг» | Ни то ни другое | Проверить нечем: переформулируйте цель |

Варианты ветки 2 без кода описаны в материале [автоматизация для начинающих](@guide:automation). Разобранные случаи собраны в статье [примеры агентов](@guide:ai-agents-examples).

## Ограничители в работе

Цикл ниже — это **симуляция**: `scripted` играет роль модели с фиксированным списком вызовов инструментов, поэтому его можно запустить офлайн, и никуда ничего не отправляется. Настоящий предмет здесь — ограничители: лимит шагов, бюджет токенов, подтверждение для всех инструментов, кроме чтения, и остановка при повторе одного и того же вызова. Размеры в токенах условные: 3 000 на первый вызов и ещё по 1 000 на каждый шаг.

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

Во втором прогоне мы заставили модель выполнить инструкцию, подброшенную на веб-страницу. Подтверждение остановило письмо, и для этого не понадобилось распознавать атаку. В последнем прогоне бюджет сработал раньше лимита шагов, и именно поэтому нужны оба ограничения.

Чтобы сделать цикл настоящим, замените `scripted` вызовом модели. Для Claude [документация по вызову инструментов](https://platform.claude.com/docs/en/agents-and-tools/tool-use/overview) показывает весь круг: модель возвращает блок `tool_use`, ваш код выполняет операцию и отправляет обратно `tool_result`.

## Если вы всё же строите агента

Выберите одну узкую задачу с понятным финалом. Начните с инструментов только для чтения. Пропишите цель, разрешённые инструменты, что делать при сомнениях и когда спрашивать человека. Записывайте каждый вызов в журнал. Держите небольшой набор тестовых задач и фиксируйте успех, стоимость и тип сбоя, прежде чем менять модель. Несколько агентов добавляют расходы и сложность координации, так что сначала попробуйте одного.

## Для тех, кто хочет глубже

**Рост токенов при тех же допущениях.** И второй расчёт: если каждый шаг независимо удаётся с вероятностью p, то цепочка из n шагов удаётся с вероятностью p в степени n. Реальные шаги не независимы, а агенты умеют исправлять ошибки, поэтому считайте это ориентиром для интуиции, а не прогнозом.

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

Здесь удвоение числа шагов с 10 до 20 увеличивает входные токены более чем втрое. [Кеширование промпта](@guide:caching) может удешевить повторяющееся начало, а как считается расход, объясняет материал про [токены](@guide:tokens).

**Откуда взялся этот шаблон.** В [статье ReAct](https://arxiv.org/abs/2210.03629) изучалось чередование рассуждений и действий, и именно так устроено большинство агентных циклов сегодня.

**Безопасность.** Считайте вывод инструментов данными. [OWASP LLM01](https://genai.owasp.org/llmrisk/llm01-prompt-injection/) отмечает, что неясно, существует ли надёжная защита от prompt injection, и советует минимальные права и подтверждение человеком для привилегированных действий. Для подключений через [MCP](@guide:mcp) [спецификация](https://modelcontextprotocol.io/specification) требует, чтобы хосты получали явное согласие пользователя перед вызовом любого инструмента, и рекомендует считать описания инструментов недоверенными, если они не пришли с доверенного сервера.

**Где эта симуляция слишком упрощена.** Она доверяет *названиям* инструментов. Инструмент «чтения», который загружает любой URL, всё равно может слить данные через запрашиваемый адрес, поэтому ограничивайте и аргументы. А короткие, [ясно написанные инструкции](@guide:prompts) помогают, но границей безопасности не являются.

**Когда это не подходит.** Если шаги никогда не меняются, цикл вам и не был нужен. Готовые агентные продукты сами управляют лимитами, но проверьте, к чему у них есть доступ.

Перед тем как строить или внедрять агента, пройдите бесплатный чек-лист проектирования агента (@res:agents).

### Источники (проверено 2026-12-04)

- [Anthropic, Building effective agents](https://www.anthropic.com/research/building-effective-agents)
- [Anthropic, How we built our multi-agent research system](https://www.anthropic.com/research/multi-agent-research-system)
- [Документация Claude, Tool use overview](https://platform.claude.com/docs/en/agents-and-tools/tool-use/overview)
- [Yao и соавторы, ReAct](https://arxiv.org/abs/2210.03629)
- [Спецификация Model Context Protocol](https://modelcontextprotocol.io/specification)
- [OWASP GenAI, LLM01 Prompt Injection](https://genai.owasp.org/llmrisk/llm01-prompt-injection/)

## Частые вопросы

### ИИ-агент — это то же, что чат-бот?

Нет. Чат-бот отвечает. Агент делает несколько шагов и использует инструменты, чтобы действовать. В некоторых чат-приложениях есть агентные функции.

### Безопасны ли агенты для моих файлов или почты?

Только с ограничениями, которые контролируете вы: минимальный доступ, сначала только чтение, подтверждение перед отправкой или удалением.

### Нужно ли уметь программировать, чтобы пользоваться агентом?

Для готовых продуктов нет. Для собственного агента обычно нужен код или визуальный конструктор автоматизаций.

### Что такое MCP?

Model Context Protocol — открытый стандарт для подключения ИИ-приложений к инструментам и источникам данных.
