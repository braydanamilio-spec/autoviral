---
id: function-calling
title: Function calling (tool use) простыми словами и на Python
description: Модель не выполняет вашу функцию: она просит, ваш код выполняет и возвращает результат. Запускаемый цикл инструментов с проверками безопасности.
order: 208
category: agents-tools
tags: function calling|tool use|ИИ-агент
tagkeys: function-calling|tool-use|ai-agent
flow: Опишите инструменты>Модель просит вызов>Проверьте запрос>Выполните свой код>Верните результат
glance: Кто выполняет код=ваше приложение|Связь вызова и результата=id вызова|Обязательно=проверки и лимит ходов
anchors: function calling объяснение|tool use в LLM|как работает function calling|вызов функции из ИИ
sources: Claude: tool use overview|https://platform.claude.com/docs/en/agents-and-tools/tool-use/overview;;Claude: define tools|https://platform.claude.com/docs/en/agents-and-tools/tool-use/define-tools;;Claude: handle tool calls|https://platform.claude.com/docs/en/agents-and-tools/tool-use/handle-tool-calls;;OpenAI: function calling|https://developers.openai.com/api/docs/guides/function-calling;;Gemini API: function calling|https://aistudio.google.com/docs/function-calling
related: agents, structured-output, mcp-config-errors, mcp, prompt-injection
level: Средний
value: Проверенный офлайн-цикл инструментов, который обрабатывает параллельные вызовы, неизвестные инструменты, неудачные поиски и отклонённые действия записи, плюс карта названий полей в трёх API.
format: explainer-deep
opening: definition-contrast
date: 2027-01-26
publish_at: 2027-01-26T05:00
verified: 2026-12-05
code_test: run
approved: 2026-12-05 owner standing rule 2026-12-04: web articles publish when QA passes; translation reviewed by a separate AI agent (owner decision 2026-12-05 relayed by coordinating session: no native review)
---

Function calling, он же tool use, позволяет языковой модели **попросить** вашу программу выполнить функцию. Выполнять её сама модель не может. Вы описываете функции, модель отвечает именем и аргументами, ваш код решает, выполнять ли, и вы отправляете результат обратно, чтобы модель закончила ответ.

Эта разница важна. Модель предлагает; действует ваше приложение, и именно ваше приложение отвечает за то, что произойдёт.

## Весь круг простыми словами

Представьте, что клиентка спрашивает бота поддержки, где заказ A100. Модель никогда не видела вашу базу данных. Обмен идёт так:

1. Ваше приложение отправляет вопрос и описание инструмента `get_order`.
2. Модель отвечает по сути: «вызови `get_order` с `order_id` A100».
3. Ваш код находит заказ.
4. Приложение отправляет новый запрос с предыдущими сообщениями и результатом.
5. Модель пишет ответ или просит ещё один инструмент.

Шаги 2–4 могут повторяться. Цикл, который продолжается, пока модель не перестанет просить, — основа большинства [ИИ-агентов](@guide:agents).

Это не то же самое, что [структурированный вывод в JSON](@guide:structured-output). Структурированный вывод задаёт форму **ответа**, который вы получаете. Function calling — это **просьба о действии** посреди разговора.

## Что содержит определение инструмента

У определения три части: имя, описание и схема параметров. В Claude API это `name`, `description` и `input_schema`, а [документация](https://platform.claude.com/docs/en/agents-and-tools/tool-use/define-tools) называет подробные описания безусловно самым важным фактором качества работы инструментов.

Слабое описание гласит: «Получает заказ». Полезное сообщает, что возвращает инструмент, когда его использовать, когда нет и как выглядит каждый аргумент. Например:

```text
get_order: Находит один заказ по его id (буква, за которой идут цифры).
Возвращает статус и город назначения. Используйте, когда пользователь спрашивает
о конкретном заказе. Не умеет искать по имени клиента и ничего не меняет.
```

Правила поведения всего ассистента помещайте в [системный промпт](@guide:system-prompts), а правила об одной функции — в её описание.

## Одна идея, три набора названий

Эти названия взяты с официальных страниц 2026-12-05. Проверьте страницу, прежде чем копировать их.

| | [Claude API](https://platform.claude.com/docs/en/agents-and-tools/tool-use/handle-tool-calls) | [OpenAI Responses](https://developers.openai.com/api/docs/guides/function-calling) | [Gemini API](https://aistudio.google.com/docs/function-calling) |
| --- | --- | --- | --- |
| Модель просит | блок `tool_use` | элемент `function_call` | шаг `function_call` |
| Аргументы | объект `input` | `arguments`, JSON-строка, которую нужно разобрать | `arguments` |
| Идентификатор вызова | `id` | `call_id` | `id` |
| Вы отвечаете | `tool_result` с `tool_use_id` | `function_call_output` с `call_id` | `function_result` с `call_id` |

В Claude API ответ, которому нужен клиентский инструмент, содержит `stop_reason: "tool_use"`. Результаты помещаются в сообщение `user`, идущее сразу после сообщения ассистента, по одному результату на каждый вызов, причём блоки результатов стоят перед любым текстом.

Claude также предлагает **серверные инструменты**, например веб-поиск, которые выполняются на стороне Anthropic. Эта статья — об инструментах, которые выполняются в вашем коде.

## Цикл инструментов, который можно запустить

Скрипт использует только стандартную библиотеку Python, без ключа и без сети. Роль модели играет заглушка по сценарию с блоками в стиле Claude. Она просит два поиска сразу, затем отмену, затем инструмент, которого не существует.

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

Сохраните как `tool_loop.py` и выполните `python3 tool_loop.py`. Наш запуск 2026-12-05 вывел:

```text
t1 ok {"status": "shipped", "city": "Da Nang"}
t2 error no order with id Z999
t3 error the user did not approve this action
t4 error unknown tool: delete_everything
A100 has shipped. I did not cancel it.
```

Прочитайте вывод построчно:

- `t1` сработал, поэтому данные возвращаются как обычный результат.
- `t2` не удался. Цикл не падает; он возвращает причину с `is_error`, чтобы модель могла исправиться или сообщить пользователю.
- `t3` изменил бы данные, а функция `approve` сказала «нет». Ничего не отменено, что проверяет финальный `assert`.
- `t4` нет в списке. Выполняться могут только зарегистрированные вами имена.

Так проверяются цикл и его защиты, а не суждения какой-либо модели. Чтобы использовать настоящий API, замените `lambda` функцией, которая отправляет `messages` и определения инструментов и возвращает `content` и `stop_reason` из ответа. Пример считает первый блок финальным текстом и обрабатывает только `LookupError`; в настоящем коде следует искать текстовые блоки, обрабатывать другие причины остановки и перехватывать ошибки, которые ваши функции действительно могут выбросить.

## Правила, прежде чем подпускать модель к чему-то настоящему

Схема сообщает модели, что отправлять. Ваш код всё равно должен это проверить.

- **Белый список имён.** Ищите функцию в словаре. Никогда не передавайте выбранную моделью строку в `eval`, `getattr` модуля или в оболочку.
- **Проверяйте аргументы.** Проверяйте типы, диапазоны и принадлежность. Правильно оформленный id заказа может принадлежать другому клиенту.
- **Личность берите из сессии, а не от модели.** Id пользователя должен приходить из вашей системы входа, а не из аргумента инструмента.
- **Закройте запись шлюзом.** Удаление, оплата и отправка требуют подтверждения человека или жёсткого правила в коде.
- **Ограничивайте число ходов.** Пример останавливается после пяти. Без лимита запутавшийся цикл продолжает тратить деньги.
- **Держите результаты небольшими.** Возвращайте поля, нужные модели, а не всю строку базы данных.

Результаты инструментов часто содержат текст извне, например письма или веб-страницы. Рекомендация Anthropic — считать такое содержимое недоверенным, потому что в нём могут быть инструкции, адресованные модели. Прочитайте о [защите от prompt injection](@guide:prompt-injection), прежде чем соединять инструмент, читающий чужой текст, с инструментом, который может действовать.

Печатная версия вопросов по проектированию — в [чек-листе проектирования агента](@res:agents).

## Когда это не нужно

Если программа уже знает, какую функцию вызвать, вызывайте её. Фиксированный шаг вроде «получить заказ, затем кратко изложить» не требует решения модели: выполните поиск сами и поместите результат в промпт. Это дешевле тестировать, и способов сломаться меньше.

Tool use оправдан, когда выбор зависит от того, что написал человек. Если хотите использовать одни и те же инструменты в нескольких ИИ-приложениях, посмотрите на [MCP](@guide:mcp) — протокол для их предоставления.

## Для тех, кто хочет глубже

**Определения стоят токенов.** Имена, описания и схемы отправляются как входные данные, так же как блоки вызовов и результатов. Подробнее — [что такое токены](@guide:tokens); а [калькулятор стоимости агента](/ru/apps/agent-cost-estimator/) покажет, как растёт цикл, повторно отправляющий историю.

**Слишком много инструментов ухудшает выбор.** OpenAI советует, в качестве мягкого ориентира, держать доступными в начале хода меньше 20 функций. На странице Gemini сказано, что точность выбора падает по мере роста числа кандидатов. Объединяйте почти одинаковые и загружайте редкие инструменты только при необходимости.

**Строгие схемы.** И Claude, и OpenAI предлагают `strict: true`. У OpenAI строгий режим требует `additionalProperties: false` у каждого объекта и перечисления всех свойств в `required`; необязательное значение выражается разрешением `null`. Строгий режим ограничивает форму, но не осмысленность значений. Если при ручной отладке аргументы приходят в виде сломанной строки, [исправитель JSON](/ru/apps/llm-json-fixer/) поможет понять почему.

**Управление выбором.** У каждого API есть настройка `tool_choice`: автоматически, принудительно или никакой, с разным написанием. Anthropic документирует, что некоторые модели отклоняют принудительное использование инструментов, так что проверьте это, прежде чем полагаться.

**Параллельные вызовы.** Один ответ может содержать несколько вызовов. Обработайте все. Чтения при желании выполняйте вместе, но подумайте о порядке, прежде чем запускать записи параллельно.

**Повторные попытки.** API модели может отклонить запрос посреди цикла. Повторяйте запрос к API, а не уже выполненные инструменты, и смотрите [обработку лимитов 429](@guide:rate-limit-429). Для инструментов записи фиксируйте, какие id вызовов уже выполнены, чтобы перезапуск их не повторил.

**Измеряйте.** Ведите список вопросов с ожидаемыми инструментом и аргументами, включая вопросы, где ни один инструмент вызываться не должен. Прогоняйте его после любого изменения описаний или моделей, как в [оценке LLM для начинающих](@guide:llm-eval).

## Частые вопросы

### Выполняет ли модель мой код?

Не для инструментов, которые определяете вы. Она возвращает запрос, а выполняет его ваше приложение. Исключение — серверные инструменты поставщика: они работают на его инфраструктуре.

### Function calling — это то же самое, что агент?

Нет. Один вызов и один ответ — это function calling. Агент обычно повторяет цикл, выбирая следующий шаг по предыдущим результатам, пока не достигнута цель или лимит.

### Что возвращать, когда инструмент не сработал?

Короткую конкретную ошибку, например какой id не найден. В Claude API установите `is_error` в true. Не включайте трассировки стека и секреты.

### Почему API отклоняет мой результат инструмента?

В Claude API частые причины — отсутствие результата для одного из вызовов, другое сообщение между вызовом и результатом или текст перед блоками результатов.

### Может ли модель выдумать значения аргументов?

Да. Anthropic отмечает, что, когда обязательного значения нет в запросе, модель может его додумать. Проверяйте и спрашивайте пользователя, когда это важно.
