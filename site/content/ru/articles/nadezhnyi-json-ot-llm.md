---
id: structured-output
title: Как получить надёжный JSON от LLM
description: Используйте структурированный вывод по схеме, затем проверяйте в коде. Запускаемый валидатор на Python с повторами и разбор случаев сбоя.
date: 2027-01-11
publish_at: 2027-01-11T05:00
order: 204
category: prompting
tags: структурированный вывод|JSON|промпты
tagkeys: structured-output|json|prompting
flow: Описать схему>Включить структурированный вывод>Проверить причину остановки>Проверить в коде>Повторить с текстом ошибки
glance: Лучший вариант=схема, соблюдаемая API|Всё равно нужны=проверки в вашем коде|Следить за=отказами и обрывами
anchors: структурированный вывод LLM|получить JSON от LLM|JSON Schema для LLM|ИИ возвращает JSON
sources: Claude: структурированные выводы|https://platform.claude.com/docs/en/build-with-claude/structured-outputs;;OpenAI: структурированные выводы|https://developers.openai.com/api/docs/guides/structured-outputs;;Gemini API: структурированный вывод|https://aistudio.google.com/docs/structured-output;;Python: модуль json|https://docs.python.org/3/library/json.html
related: prompts, system-prompts, system-vs-user-prompt, ai-regex, agents, prompt-injection
level: Средний
value: Проверенный валидатор на стандартной библиотеке и цикл повторов, отклоняющие ввод, который Python по умолчанию принимает, плюс таблица «симптом — решение».
format: troubleshooting
opening: answer-first
verified: 2026-12-05
code_test: run
approved: 2026-12-05 owner standing rule 2026-12-04: web articles publish when QA passes; translation reviewed by a separate AI agent (owner decision 2026-12-05 relayed by coordinating session: no native review)
---

Чтобы получать от LLM надёжный JSON, сделайте три вещи. Во-первых, используйте у своего провайдера функцию **структурированного вывода** с JSON Schema, а не только фразу «ответь в JSON». Во-вторых, проверяйте, почему ответ остановился. В-третьих, **проверяйте результат в своём коде** и повторяйте запрос ограниченное число раз, возвращая точный текст ошибки. Схема задаёт форму ответа. Она не доказывает, что значения верны.

## Почему «пожалуйста, верни JSON» ломается

Промпт — это просьба, а не ограничение. Ответ может прилично выглядеть в окне чата и всё равно уронить ваш парсер. Типичные симптомы и решения:

| Симптом | Вероятная причина | Решение |
| --- | --- | --- |
| Текст перед JSON | Модель ведёт беседу | Структурированный вывод; иначе отклонить и повторить |
| JSON обёрнут в блок кода | Привычка оформления в чате | Снять одну внешнюю обёртку, не более |
| Обрывается на середине | Лимит выходных токенов | Проверить причину остановки, поднять лимит |
| Число приходит строкой | Тип нигде не задан | Указать типы в схеме и проверять их |
| Выдуманная категория | Поле без ограничений | Использовать `enum` |
| Форма верна, значение нет | Модель угадала | Проверки бизнес-правил, просмотр человеком |

Первые строки — проблемы формата. Последняя — это проблема [галлюцинаций](@guide:hallucination), и никакой парсер её не решит.

## Три уровня контроля

**Уровень 1: только промпт.** Опишите поля, дайте один пример и попросите вернуть только объект. Это работает везде, включая чат-приложение, но ничего не гарантирует. Помогают [более ясные промпты](@guide:prompts), а [Prompt Builder](/ru/apps/prompt-builder/) — место, где удобно набросать инструкцию.

**Уровень 2: режим JSON.** Некоторые API предлагают режим, который выдаёт корректный JSON, не навязывая вашу схему. [Руководство OpenAI](https://developers.openai.com/api/docs/guides/structured-outputs) проводит эту черту: и режим JSON, и Structured Outputs дают корректный JSON, но только второе следует вашей схеме, и рекомендуется использовать Structured Outputs всегда, когда возможно.

**Уровень 3: вывод, ограниченный схемой.** Вы отправляете JSON Schema вместе с запросом. Это вариант по умолчанию, за который стоит браться.

## Как это называется у провайдеров

Названия ниже взяты с официальных страниц 2026-12-05. Они меняются, поэтому откройте страницу перед копированием.

| Провайдер | Куда передаётся схема | Полезно знать |
| --- | --- | --- |
| [Claude API](https://platform.claude.com/docs/en/build-with-claude/structured-outputs) | `output_config.format`, тип `json_schema` | Объектам нужно `additionalProperties: false`; ограничения на числа и длину строк в сырой схеме не поддерживаются |
| [OpenAI](https://developers.openai.com/api/docs/guides/structured-outputs) | `text.format`, тип `json_schema`, `strict: true` | Отказы и неполные ответы нужно обрабатывать отдельно |
| [Gemini API](https://aistudio.google.com/docs/structured-output) | `response_format` с `mime_type: application/json` и `schema` | Только подмножество JSON Schema; некоторые ключевые слова не соблюдаются |

Каждый поддерживает **подмножество** JSON Schema, и эти подмножества различаются. Для Claude API вспомогательные средства SDK умеют убирать неподдерживаемые ограничения из отправляемого и при этом проверять исходные; с сырой схемой неподдерживаемая возможность вернёт ошибку 400.

Если модель должна вызывать вашу функцию, а не отвечать вам, используйте вызов инструментов. Это обычный случай в системах с [ИИ-агентами](@guide:agents) и [MCP](@guide:mcp).

## Спроектируйте схему, которую модель сможет заполнить

- Называйте поля по смыслу: `delivery_date`, а не `d1`.
- Для закрытого выбора используйте `enum`. Добавьте значение `other` или `unknown`, чтобы модель не была вынуждена врать.
- Разрешайте `null` для сведений, которых может не быть во входных данных.
- Не делайте вложенность глубокой. Страница Gemini предупреждает, что очень большие или глубоко вложенные схемы могут быть отклонены.
- Добавляйте текст в `description`, где поле неоднозначно.

Правила задачи пишите в системный промпт, а форму — в схему. Не поддерживайте два разных описания одних и тех же полей.

## Проверка и повтор (запускаемый пример)

Этому скрипту нужен только Python 3.9 или новее. Он не использует сеть и ключи. Фиктивная модель возвращает три заготовленных ответа: с болтовнёй, с неверным типом и в обёртке, но правильный.

```python
import json

SCHEMA = {"name": str, "priority": ("low", "medium", "high"), "quantity": int, "price": float}

def no_duplicates(pairs):
    keys = [k for k, _ in pairs]
    if len(keys) != len(set(keys)):
        raise ValueError("duplicate key")
    return dict(pairs)

def no_constants(name):
    raise ValueError("not valid JSON: " + name)

def parse(text):
    text = text.strip()
    fence = "`" * 3
    if text.startswith(fence) and text.endswith(fence):
        text = text[3:-3].removeprefix("json").strip()
    try:
        data = json.loads(text, object_pairs_hook=no_duplicates, parse_constant=no_constants)
    except RecursionError:
        raise ValueError("nested too deeply")
    if not isinstance(data, dict):
        raise ValueError("top level must be an object")
    if set(data) != set(SCHEMA):
        raise ValueError("missing or extra keys: " + ", ".join(sorted(set(data) ^ set(SCHEMA))))
    if not isinstance(data["name"], str) or not data["name"].strip():
        raise ValueError("name must be a non-empty string")
    if data["priority"] not in SCHEMA["priority"]:
        raise ValueError("priority must be low, medium or high")
    if type(data["quantity"]) is not int or data["quantity"] < 1:
        raise ValueError("quantity must be an integer >= 1")
    price = data["price"]
    if type(price) not in (int, float) or not 0 <= price <= 1e9:
        raise ValueError("price must be a number from 0 to 1e9")
    return data

def get_json(ask, prompt, max_tries=3):
    message = prompt
    for attempt in range(1, max_tries + 1):
        reply, stop = ask(message)
        if stop == "refusal":
            raise RuntimeError("model refused")
        try:
            if stop == "max_tokens":
                raise ValueError("reply was cut off")
            return parse(reply), attempt
        except ValueError as error:
            print(f"attempt {attempt} rejected: {error}")
            message = f"{prompt}\nYour last reply was rejected: {error}. Return only the JSON object."
    raise RuntimeError("no valid JSON after retries")

# A fake model with fixed replies, so the run is repeatable and offline.
good = '{"name": "keyboard", "priority": "high", "quantity": 2, "price": 19.5}'
fence = "`" * 3
replies = iter([
    ("Sure! Here is your JSON: " + good, "end_turn"),
    (good.replace("2,", '"2",'), "end_turn"),
    (fence + "json\n" + good + "\n" + fence, "end_turn"),
])
data, attempts = get_json(lambda message: next(replies), "Extract the order as JSON.")
print("accepted on attempt", attempts, data)

assert attempts == 3 and data["quantity"] == 2
bad = [
    good[:-10],
    good.replace("19.5", "NaN"),
    good.replace("19.5", "1e999"),
    good.replace("19.5", "1" + "0" * 400),
    "[" * 100000,
    good.replace('"quantity": 2', '"quantity": true'),
    good.replace('"name"', '"price": 1, "name"'),
    good.replace("high", "urgent"),
    "[" + good + "]",
]
for text in bad:
    try:
        parse(text)
    except ValueError:
        continue
    raise AssertionError("should have been rejected: " + text)
print("all", len(bad), "bad inputs rejected")
```

Сохраните его как `check_json.py` и запустите `python3 check_json.py`. Вывод нашего запуска 2026-12-05:

```text
attempt 1 rejected: Expecting value: line 1 column 1 (char 0)
attempt 2 rejected: quantity must be an integer >= 1
accepted on attempt 3 {'name': 'keyboard', 'priority': 'high', 'quantity': 2, 'price': 19.5}
all 9 bad inputs rejected
```

Это проверяет валидатор и цикл, а не какую-либо модель. Для реального использования замените лямбду функцией, которая вызывает вашего провайдера и возвращает `(text, stop_reason)`. Строки причин `refusal` и `max_tokens` — те, что использует Claude; значения других провайдеров приводите к ним.

При оборванном ответе повтор с тем же лимитом, скорее всего, снова не удастся. Поднимите лимит вывода внутри своей функции `ask`. О том, как считаются лимиты, читайте в статье [что такое токены](@guide:tokens).

## Подводные камни, которые схема не убирает

**Отказы и обрывы.** На [странице Anthropic](https://platform.claude.com/docs/en/build-with-claude/structured-outputs) сказано, что отказ возвращает статус 200 с `stop_reason: "refusal"`, а текст может не соответствовать схеме. Остановка по `max_tokens` может оставить его неполным. OpenAI описывает поле `refusal` и статус `incomplete`.

**Регистр в enum.** Та же страница Claude говорит, что регистр строк `enum` и `const` не гарантирован. Там сравнивайте без учёта регистра, затем приводите к своему каноническому значению. Пример выше намеренно строг.

**Python снисходителен.** Согласно [документации модуля json](https://docs.python.org/3/library/json.html), `json.loads` принимает `NaN` и `Infinity` и сохраняет только последнее значение повторяющегося ключа. Два хука в скрипте отклоняют и то, и другое. Огромный литерал вроде `1e999` всё равно разбирается в бесконечность, а 400-значное целое принимается, но слишком велико для преобразования во float, отсюда верхняя граница для `price` (задайте свою).

**`True` в Python — это целое число.** `isinstance(True, int)` истинно, поэтому скрипт использует `type(...) is int`.

**Недоверенный ввод.** Корректный JSON, извлечённый из письма, всё равно может нести значения злоумышленника. Прочитайте о [защите от prompt injection](@guide:prompt-injection), прежде чем действовать по нему автоматически.

## Когда этот совет не подходит

Если ответ читает человек, обычный текст обычно лучше. Если вывод — длинная проза, укладывать её всю в одну JSON-строку значит добавить риск экранирования и мало пользы. А если правило или регулярное выражение может извлечь поле точно, модель вам, возможно, вообще не нужна.

## Для тех, кто хочет глубже

Ограниченное декодирование ограничивает, какие токены модель может выдавать, чтобы вывод укладывался в грамматику, построенную из вашей схемы. Anthropic описывает последствия, которые стоит учесть: первое использование схемы добавляет задержку на компиляцию, скомпилированные грамматики кэшируются на 24 часа с последнего использования, а сложные схемы могут отклоняться с ошибкой 400. Необязательные поля и объединения типов добавляют сложности.

Порядок тоже может иметь значение. В Claude API сначала выдаются обязательные свойства, затем необязательные. Не полагайтесь в парсере на порядок ключей.

Сама JSON-схема может кэшироваться отдельно от ваших сообщений, поэтому не помещайте личные или секретные данные в имена свойств и значения enum.

Наконец, измеряйте на своих данных. Держите файл реальных входов с ожидаемыми выходами, прогоняйте его после каждого изменения промпта, схемы или модели и считайте два числа раздельно: ответы, не прошедшие проверку, и ответы, прошедшие, но неверные.

## Частые вопросы

### Гарантирует ли структурированный вывод правильные ответы?

Нет. Он ограничивает форму. Документация Gemini тоже советует всегда проверять значения в вашем приложении.

### Можно ли получить JSON из чат-приложения без API?

Можно попросить, дав список полей и пример. Считайте результат непроверенным и пропустите его через парсер перед использованием.

### Должен ли мой код автоматически чинить сломанный JSON?

Осторожно. Снять одну внешнюю обёртку кода — риск низкий. Угадывание недостающих скобок может превратить оборванный ответ в неверные данные, которые выглядят полными. Лучше повторить запрос.

### Сколько повторов разрешить?

Выберите небольшое фиксированное число; в примере три. Если сбои продолжаются, запишите входные данные в лог и передайте человеку: вероятно, схема или промпт требуют доработки.
