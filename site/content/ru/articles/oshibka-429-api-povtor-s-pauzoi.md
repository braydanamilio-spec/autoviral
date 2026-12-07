---
id: rate-limit-429
title: Ошибка 429 в API: повтор с паузой на Python
description: Ждите Retry-After, иначе увеличивайте паузу со случайным разбросом и останавливайтесь на ошибках квоты. Проверенная функция повтора для LLM API.
order: 209
category: agents-tools
tags: rate limit|HTTP 429|повторные запросы
tagkeys: rate-limit|http-429|retry
flow: Прочитать статус и тело>Можно повторить?>Использовать Retry-After>Иначе пауза с разбросом>Остановиться по бюджету
glance: Первый выбор=соблюдать Retry-After|Запасной вариант=экспоненциальная пауза с разбросом|Не повторять никогда=ошибки расходов и квоты
anchors: 429 rate limit|429 Too Many Requests API|экспоненциальная задержка Python|повтор запросов к LLM API
sources: Claude: rate limits|https://platform.claude.com/docs/en/api/rate-limits;;Claude: errors and retries|https://platform.claude.com/docs/en/api/errors;;OpenAI: rate limits|https://developers.openai.com/api/docs/guides/rate-limits;;Gemini API: rate limits|https://aistudio.google.com/docs/rate-limits;;RFC 6585: status 429|https://www.rfc-editor.org/rfc/rfc6585#section-4;;RFC 9110: Retry-After|https://www.rfc-editor.org/rfc/rfc9110.html;;Python: urllib.error|https://docs.python.org/3/library/urllib.error.html
related: function-calling, caching, llm-tokens-per-second, agent-skills, tokens, agent-cost
level: Средний
value: Проверенная функция повтора с разбором Retry-After, случайным разбросом, бюджетом времени и распознаванием лимита расходов, плюс таблица, разделяющая виды 429.
format: decision-tree
opening: question
date: 2027-01-27
publish_at: 2027-01-27T05:00
verified: 2026-12-05
code_test: run
approved: 2026-12-05 owner standing rule 2026-12-04: web articles publish when QA passes; translation reviewed by a separate AI agent (owner decision 2026-12-05 relayed by coordinating session: no native review)
---

Получили от API `429 Too Many Requests`? **Подождите, а затем повторите ограниченное число раз.** Если в ответе есть заголовок `Retry-After`, ждите не меньше указанного. Если его нет, удваивайте базовую задержку после каждой неудачи, добавляйте случайность и ограничивайте сверху. Но сначала прочитайте тело ошибки: часть ответов 429 означает лимит расходов или квоты, и никакие повторы это не исправят.

## Что на самом деле означает код

[RFC 6585](https://www.rfc-editor.org/rfc/rfc6585#section-4) определяет 429 так: пользователь отправил слишком много запросов за заданное время. В ответе может быть `Retry-After`. Стандарт не говорит, как сервер считает запросы и как вас определяет, поэтому у каждого API свои правила.

В API языковых моделей «слишком много» часто относится не к числу запросов. [Claude API](https://platform.claude.com/docs/en/api/rate-limits) измеряет запросы, входные и выходные токены в минуту. [OpenAI](https://developers.openai.com/api/docs/guides/rate-limits) перечисляет, среди прочего, запросы и токены в минуту и в день. [Gemini](https://aistudio.google.com/docs/rate-limits) обычно измеряет запросы в минуту, входные токены в минуту и запросы в день, причём лимиты действуют на проект, а не на API-ключ. Останавливает тот лимит, которого вы достигли первым.

Поэтому десять очень длинных запросов могут быть ограничены, а сто коротких пройдут. Статья о том, [что такое токены](@guide:tokens), объясняет эту единицу, а [счётчик токенов ИИ](/ru/apps/ai-token-counter/) поможет оценить размер промпта.

## Решите, прежде чем повторять

Идите по списку и остановитесь на первом совпадении.

1. **В теле назван лимит расходов, квоты или оплаты?** Остановитесь и сообщите человеку.
2. **В ответе есть `Retry-After`?** Ждите не меньше этого времени.
3. **Ошибка временная (429, 500, 502, 503, 504 или 529 у Claude)?** Увеличивающаяся пауза со случайным разбросом.
4. **Что-то другое, например 400, 401 или 403?** Исправьте запрос или ключ. Повтор лишь повторит ошибку.
5. **Кончились попытки или время?** Корректно сдайтесь и сохраните задачу на потом.

| Что вы видите | Значение | Действие |
| --- | --- | --- |
| 429 с `Retry-After` | Временный лимит частоты | Подождать, затем повторить |
| Claude `enforced_spend_limit_reached` | Месячный лимит расходов для вашего уровня | Остановиться; `retry-after` не отправляется |
| OpenAI `insufficient_quota` или `billing_hard_limit_reached` | Квота или оплата | Должен вмешаться человек |
| Claude `ramp_limit_exceeded` | Нагрузка выросла слишком резко | Подождать, затем увеличивать постепенно |
| OpenAI `slow_down` | Частота запросов росла слишком быстро | Снизить трафик и наращивать медленно |
| Claude 529 `overloaded_error` | Сервис перегружен | Увеличивать паузу; это не ваша квота |

Эти названия взяты с официальных страниц, прочитанных 2026-12-05. Учтите, что у лимита расходов Claude и обычного лимита частоты один тип ошибки — `rate_limit_error`; в Messages API их различает `error.details.error_code`.

## Функция повтора, которую можно запустить

Только стандартная библиотека. Тестовые заглушки выбрасывают настоящие объекты `urllib.error.HTTPError`, а время имитируется, поэтому всё работает офлайн и мгновенно.

```python
import io
import json
import random
import time
import urllib.error
from datetime import timezone
from email.message import Message
from email.utils import parsedate_to_datetime

RETRY_STATUS = {429, 500, 502, 503, 504, 529}
HARD_CODES = {"enforced_spend_limit_reached", "insufficient_quota", "billing_hard_limit_reached"}

def retry_after(headers, now):
    value = (headers.get("Retry-After") or "").strip()
    if value.isascii() and value.isdigit():
        return float(value)
    try:
        when = parsedate_to_datetime(value)
    except (TypeError, ValueError):
        return None
    if when.tzinfo is None:
        when = when.replace(tzinfo=timezone.utc)
    return max(0.0, when.timestamp() - now)

def error_codes(error):
    try:
        info = json.loads(error.read())["error"]
        return {info.get("code"), info.get("type"), (info.get("details") or {}).get("error_code")}
    except (ValueError, KeyError, TypeError, AttributeError):
        return set()

def call_with_retry(send, max_attempts=5, budget=60.0, base=1.0, cap=20.0,
                    sleep=time.sleep, clock=time.time, rand=random.uniform):
    start = clock()
    for attempt in range(1, max_attempts + 1):
        try:
            return send()
        except urllib.error.HTTPError as error:
            hint = error.headers.get("x-should-retry")
            retryable = hint == "true" or (hint != "false" and error.code in RETRY_STATUS)
            if not retryable or error_codes(error) & HARD_CODES or attempt == max_attempts:
                raise
            wait = rand(0, min(cap, base * 2 ** (attempt - 1)))
            server = retry_after(error.headers, clock())
            if server is not None:
                wait = server + rand(0, 1)
            if clock() - start + wait > budget:
                raise
            print(f"attempt {attempt}: HTTP {error.code}, waiting {wait:.1f}s")
            sleep(wait)

# Offline test doubles: no network, no real waiting.
def failure(status, headers=None, body=None):
    head = Message()
    for key, value in (headers or {}).items():
        head[key] = value
    data = io.BytesIO(json.dumps(body or {}).encode())
    return urllib.error.HTTPError("https://api.example.test", status, "error", head, data)

def server(*outcomes):
    queue = list(outcomes)
    def send():
        item = queue.pop(0)
        if isinstance(item, Exception):
            raise item
        return item
    return send

now = [0.0]
def run(send, **options):
    now[0] = 0.0
    def sleep(seconds):
        now[0] += seconds
    return call_with_retry(send, sleep=sleep, clock=lambda: now[0],
                           rand=lambda low, high: high, **options)

print(run(server(failure(429, {"Retry-After": "7"}), failure(529), "ok")))

spent = failure(429, body={"error": {"type": "rate_limit_error",
                "details": {"error_code": "enforced_spend_limit_reached"}}})
for name, send, options in [
    ("spend limit", server(spent, "ok"), {}),
    ("bad request", server(failure(400), "ok"), {}),
    ("server says no", server(failure(500, {"x-should-retry": "false"}), "ok"), {}),
    ("wait too long", server(failure(429, {"Retry-After": "3600"}), "ok"), {}),
    ("attempts used up", server(*[failure(429)] * 3), {"max_attempts": 3}),
]:
    try:
        run(send, **options)
    except urllib.error.HTTPError as error:
        print(f"{name}: gave up with HTTP {error.code}")
    else:
        raise AssertionError(name)

assert retry_after({"Retry-After": "Thu, 01 Jan 1970 00:00:30 GMT"}, 10) == 20
assert retry_after({"Retry-After": "soon"}, 0) is None
```

Сохраните как `retry429.py` и выполните `python3 retry429.py`. Наш запуск 2026-12-05 вывел:

```text
attempt 1: HTTP 429, waiting 8.0s
attempt 2: HTTP 529, waiting 2.0s
ok
spend limit: gave up with HTTP 429
bad request: gave up with HTTP 400
server says no: gave up with HTTP 500
wait too long: gave up with HTTP 429
attempt 1: HTTP 429, waiting 1.0s
attempt 2: HTTP 429, waiting 2.0s
attempts used up: gave up with HTTP 429
```

В тесте функция случайных чисел всегда возвращает верхнюю границу, чтобы числа повторялись. В реальной работе каждая пауза разная.

Чтобы обращаться к настоящему API, сделайте `send` функцией, которая выполняет один вызов `urllib.request.urlopen` с `timeout` и возвращает разобранное тело. Python выбрасывает [`HTTPError`](https://docs.python.org/3/library/urllib.error.html) с `code` и `headers` — именно это читает функция. Сетевые сбои и таймауты выбрасывают другие исключения, которые этот пример не перехватывает; решите сами, безопасно ли их повторять.

## Зачем нужна каждая строка

- **`Retry-After` бывает двух видов.** [RFC 9110](https://www.rfc-editor.org/rfc/rfc9110.html) допускает число секунд или дату HTTP. Парсер понимает оба и игнорирует мусор.
- **Подсказка сервера важнее вашей формулы.** Пример ждёт указанное время плюс немного разброса, но не меньше.
- **Разброс разводит клиентов.** Если много воркеров падают одновременно и все спят ровно две секунды, они снова столкнутся вместе.
- **Два лимита, а не один.** Максимум попыток и общий бюджет времени. Если сервер просит час, веб-запрос не должен висеть час.
- **Последняя ошибка выбрасывается снова.** Вызывающий код видит настоящий статус, а не расплывчатое «не вышло». Тело к этому моменту уже прочитано, поэтому сохраняйте его внутри `error_codes`, если хотите записать в лог.

## Проверьте свой SDK, прежде чем добавлять цикл

Многие SDK уже повторяют запросы сами. Anthropic документирует, что её SDK по умолчанию делает две повторные попытки при ошибках соединения, таймаутах, 408, 409, 429 и кодах 500 и выше и что он следует `retry-after` и `x-should-retry`. Если обернуть это в свой цикл из пяти попыток, один логический запрос может превратиться в пятнадцать. Руководство OpenAI говорит то же в общем виде: отключите повторы в SDK или учитывайте их в своих лимитах.

Повторы также складываются по слоям. Очередь задач, повторяющая воркер, который повторяет SDK, перемножает все три. Выберите один слой, отвечающий за повторы.

## Как перестать упираться в лимит

Увеличивающаяся пауза — это восстановление, а не планирование мощности.

- **Распределяйте запросы.** На странице Claude сказано, что минутный лимит может применяться на более коротких интервалах, поэтому всплеск может не пройти. Растяните работу.
- **Ограничьте параллельность.** Используйте небольшое фиксированное число воркеров с общим представлением о паузе.
- **Читайте заголовки об остатке.** Claude отправляет заголовки `anthropic-ratelimit-*`, OpenAI — `x-ratelimit-*`. Замедляйтесь, не доходя до нуля.
- **Отправляйте меньше токенов.** Сокращайте историю и неиспользуемые документы. В Claude API токены, прочитанные из кеша, при лимитах по умолчанию не учитываются в лимите входных токенов; смотрите [prompt caching](@guide:caching) и [чек-лист кеширования](@res:caching).
- **Уберите массовую работу с «живого» пути.** У Batch API свои лимиты.
- **Просите повысить лимит**, когда трафик станет реальным и ровным.

Помните, что неудачные запросы не бесплатны: OpenAI заявляет, что неуспешные запросы учитываются в вашем минутном лимите, так что долбить эндпоинт — значит делать хуже.

## Повторы и побочные эффекты

Повторить чтение безвредно. Повторить действие — не всегда. RFC 9110 называет идемпотентными PUT, DELETE и безопасные методы; POST среди них нет. Обычно 429 означает, что запрос отклонён, но таймаут оставляет вас в неведении, была ли работа выполнена.

Это важно в циклах агентов. Если [агент с инструментами](@guide:function-calling) уже отправил письмо, а следующий запрос к модели вернул 429, повторяйте только запрос к модели. Не перезапускайте весь цикл с повторной отправкой письма. Фиксируйте сделанное и используйте ключ идемпотентности, если целевой сервис его поддерживает.

## Когда это не подходит

Если человек ждёт перед экраном, долгие паузы — плохой сервис. Покажите, что сервис занят, и предложите повторить. Если вы запускаете задачи без присмотра, например в первом [рабочем процессе автоматизации](@guide:automation), помещайте неудавшийся элемент в очередь и оповещайте кого-то, если он продолжает падать.

## Для тех, кто хочет глубже

Документация Claude говорит, что её API использует алгоритм **token bucket**: ёмкость непрерывно восполняется до максимума, а не сбрасывается в фиксированные моменты. Такая модель вознаграждает ровный трафик и наказывает всплески.

Claude также описывает **ramp limits**: они могут вернуть 429, пока вы ещё в пределах минутных лимитов, потому что нагрузка резко выросла. Совет — держаться на уровне, который проходит, а затем повышать его по шагам.

Что касается выходных токенов, на той же странице сказано, что `max_tokens` не учитывается в выходном лимите Claude; считаются только реально сгенерированные токены. Не предполагайте, что другие поставщики считают так же.

Наконец, записывайте в лог каждый 429: время, модель, код ошибки, выбранную паузу и id запроса, если есть. Считайте их по часам. Редкий — это нормально; постоянный поток означает, что системе нужно управление темпом, а не больше повторов. Долгие прогоны агентов делают это вероятнее, потому что история растёт, как показано в статье о [стоимости ИИ-агента](@guide:agent-cost).

## Частые вопросы

### Сколько ждать после 429?

Используйте `Retry-After`, если он есть. Без него начните примерно с секунды, каждый раз удваивайте, добавляйте случайный разброс и ограничивайте и отдельную паузу, и сумму. Числа в примере — это примеры, а не правила поставщиков.

### Почему я получаю 429, хотя запросов мало?

Возможно, вы достигли лимита токенов или суточного лимита, лимита на всплески, ramp limit или лимита расходов либо квоты. Тело и заголовки ошибки обычно говорят, какого именно.

### Поможет ли ещё один API-ключ?

Нет, если лимиты действуют на организацию или проект. Claude задаёт их на уровне организации, Gemini — на проект, OpenAI — на организацию и проект.

### Стоит ли повторять бесконечно?

Нет. Ограничьте число попыток и общее время, затем сохраните работу и сообщите о неудаче.

### 429 — это то же самое, что 503 или 529?

Нет. 429 связан с вашим использованием. 503 и 529 у Claude указывают на то, что сервис временно не может работать или перегружен. Оба случая можно повторять с увеличивающейся паузой.
