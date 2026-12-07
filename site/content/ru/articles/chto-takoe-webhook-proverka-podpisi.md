---
id: webhook
title: Что такое вебхук? Как безопасно проверить подпись
description: Вебхук — это вызов вашего URL, когда что-то происходит. Соберите безопасный приёмник на Python: подпись HMAC, сырое тело, повторы и дубликаты.
order: 229
category: workflows
tags: вебхук|подпись HMAC|информационная безопасность
tagkeys: webhook|hmac|security
flow: Происходит событие>Отправитель подписывает тело>Вы проверяете сырые байты>Проверяете возраст и ID события>В очередь, затем ответ 2xx
glance: Сначала проверить=до разбора и действий|Сравнивать через=hmac.compare_digest|Также учесть=повторы и дубликаты
anchors: что такое вебхук|проверка подписи вебхука|вебхук HMAC Python|атака повторного воспроизведения вебхука
sources: GitHub: validating webhook deliveries|https://docs.github.com/en/webhooks/using-webhooks/validating-webhook-deliveries;;GitHub: best practices for webhooks|https://docs.github.com/en/webhooks/using-webhooks/best-practices-for-using-webhooks;;Stripe: receive events in your webhook endpoint|https://docs.stripe.com/webhooks;;Python: hmac module|https://docs.python.org/3/library/hmac.html;;Python: http.server module|https://docs.python.org/3/library/http.server.html
related: api-key-safety, automation, n8n-pricing-api-community, rate-limit-429, prompt-injection
level: Средний
value: Протестированный приёмник на стандартной библиотеке, который проверяет опубликованный GitHub тестовый вектор, а затем офлайн отрабатывает подмену, повторное воспроизведение, дубликаты, кривые заголовки и смену ключей.
format: mini-project
opening: situation
date: 2027-03-02
publish_at: 2027-03-02T05:00
verified: 2026-12-05
code_test: run
approved: 2026-12-05 owner standing rule 2026-12-04: web articles publish when QA passes; translation reviewed by a separate AI agent (owner decision 2026-12-05 relayed by coordinating session: no native review)
---

Системе заказов вашего магазина нужно сразу узнавать, что платёж прошёл, поэтому вы даёте платёжному сервису URL на своём сервере. С этого момента любой, кто узнает этот URL, тоже может прислать на него сообщение «оплачено». Вот вся проблема вебхуков в одной сцене.

**Вебхук** — это HTTP-запрос, обычно `POST`, который сервис отправляет на ваш URL, когда что-то происходит. Чтобы принимать его безопасно: вычислите HMAC от **сырого тела запроса** с секретом, общим у вас с отправителем, сравните его за постоянное время с заголовком подписи, отклоните старые и повторные доставки и только потом действуйте. В этом мини-проекте вы построите такие проверки и сами их атакуете.

## Вебхук или опрос?

При обычном вызове [API](@guide:what-is-api) ваша программа спрашивает, а сервис отвечает. Чтобы так узнавать о новых событиях, приходится спрашивать снова и снова — это называется опросом (polling). Вебхук разворачивает направление.

| | Опрос API | Приём вебхука |
| --- | --- | --- |
| Кто начинает | Вы | Отправитель |
| Что нужно | Планировщик | Публичный HTTPS-адрес |
| Главный риск | Лишние запросы, [лимиты частоты запросов](@guide:rate-limit-429) | Поддельные, повторные или пропущенные доставки |
| Как наверстать | Следующий опрос | Повторные попытки отправителя или инструмент повторной доставки, если он есть |

В no-code-инструментах вебхук часто служит триггером, запускающим сценарий. Если это ваш случай, начните с [основ ИИ-автоматизации](@guide:automation) и [планировщика первой автоматизации](@res:automation), а затем проверьте, какие проверки подписи выполняет ваш инструмент.

## Как работает подпись

У вас с отправителем есть общий секрет. Отправитель пропускает тело через HMAC с SHA-256, используя этот секрет как ключ, и кладёт результат в заголовок. Вы повторяете вычисление. Совпадение показывает, что отправитель знал секрет и подписанные байты не менялись. Содержимое оно не скрывает — это задача HTTPS.

У провайдеров всё по-разному, поэтому берите точный рецепт со страницы своего:

| Провайдер | Заголовок | Что подписывается |
| --- | --- | --- |
| [GitHub](https://docs.github.com/en/webhooks/using-webhooks/validating-webhook-deliveries) | `X-Hub-Signature-256`, значение начинается с `sha256=` | Полезная нагрузка |
| [Stripe](https://docs.stripe.com/webhooks) | `Stripe-Signature`, с записями `t=` и `v1=` | Метка времени, точка, затем сырое тело |

Если провайдер поставляет официальную библиотеку, предпочтите её. Stripe рекомендует свои библиотеки вместо ручной проверки. Но один раз написать проверку руками — всё же самый быстрый способ понять, что может пойти не так.

## Проект: что вы соберёте

В нашей демонстрации свой заголовок, `t=<seconds>,v1=<hex>`, построенный по образцу идеи Stripe. Это **не** готовый верификатор ни для какого провайдера. Шаги по порядку:

1. Отклонить отсутствующий секрет и слишком большое тело.
2. Строго разобрать заголовок: одна метка времени, хотя бы одна подпись.
3. Вычислить HMAC по байтам ровно в том виде, в каком они получены.
4. Сравнить через `hmac.compare_digest`.
5. Проверить, что метка времени укладывается в пять минут.
6. Только теперь разобрать JSON и прочитать ID события.
7. Ставить новые события в очередь один раз и отвечать быстро.

## Код (запускаемый)

Python 3.9 или новее, только стандартная библиотека, без сети. Текущее время передаётся числом, чтобы каждый запуск вёл себя одинаково. Первая проверка воспроизводит тестовый секрет, нагрузку и подпись, опубликованные GitHub.

```python
import hashlib
import hmac
import json
import re

TOLERANCE = 300          # seconds
MAX_BODY = 100_000       # bytes
SECRET = b"test-secret-only-for-this-demo"

def sign(secret, timestamp, body):
    message = str(timestamp).encode("ascii") + b"." + body
    return hmac.new(secret, message, hashlib.sha256).hexdigest()

def verify(secret, header, body, now):
    """Return None if the signature and age are fine, else the reason."""
    if not secret:
        return "server has no secret"
    if len(body) > MAX_BODY:
        return "body too large"
    stamps, signatures = [], []
    for part in (header or "")[:1000].split(","):
        name, _, value = part.strip().partition("=")
        if name == "t":
            stamps.append(value)
        elif name == "v1":
            signatures.append(value)
    if len(stamps) != 1 or not re.fullmatch(r"[0-9]{1,12}", stamps[0]) or not signatures:
        return "malformed header"
    expected = sign(secret, stamps[0], body).encode("ascii")
    if not any(hmac.compare_digest(expected, s.encode("utf-8", "replace")) for s in signatures):
        return "bad signature"
    if abs(now - int(stamps[0])) > TOLERANCE:
        return "timestamp outside tolerance"
    return None

def receive(header, body, now, seen, queue):
    """Return an HTTP status code. Slow work happens later, from the queue."""
    problem = verify(SECRET, header, body, now)
    if problem:
        print("  rejected:", problem)
        return 413 if problem == "body too large" else 401
    try:
        event = json.loads(body)
        event_id = event["id"]
    except (ValueError, KeyError, TypeError, RecursionError):
        return 400
    if not isinstance(event_id, str) or not event_id:
        return 400
    if event_id in seen:
        return 200               # already accepted: say OK, do nothing
    queue.append(event)
    seen.add(event_id)
    return 200

# Check the HMAC itself against the test values GitHub publishes.
github = hmac.new(b"It's a Secret to Everybody", b"Hello, World!", hashlib.sha256).hexdigest()
assert github == "757107ea0eb2509fc211221cce984b8a37570b6d7586c22c46f4379c8b043e17"
print("GitHub test vector: ok")

NOW = 1_800_000_000          # a fixed clock, so every run is the same
body = b'{"id": "evt_1", "type": "order.paid", "amount": 25}'
header = f"t={NOW},v1={sign(SECRET, NOW, body)}"
seen, queue = set(), []

def check(label, expected, head, data, now=NOW):
    status = receive(head, data, now, seen, queue)
    print(label, status)
    assert status == expected, label

def signed(data, stamp=NOW):
    return f"t={stamp},v1={sign(SECRET, stamp, data)}"

check("valid delivery", 200, header, body)
check("same delivery again", 200, header, body)
check("body changed", 401, header, body.replace(b"25", b"2500"))
check("re-serialised JSON", 401, header, json.dumps(json.loads(body), indent=2).encode())
check("old delivery replayed", 401, header, body, now=NOW + 301)
check("no header", 401, None, body)
check("non-ASCII signature", 401, f"t={NOW},v1=chữ-ký", body)
check("timestamp not a number", 401, "t=abc,v1=00", body)
check("two timestamps", 401, "t=1," + header, body)
check("old key plus new key", 200, f"t={NOW},v1=00,v1={sign(SECRET, NOW, body)}", body)
check("signed but not JSON", 400, signed(b"hello"), b"hello")
check("signed but no id", 400, signed(b"[1]"), b"[1]")
check("body too large", 413, header, b"x" * 100_001)
assert verify(b"", header, body, NOW) == "server has no secret"
assert len(queue) == 1
print("events queued:", len(queue))
```

Сохраните как `hook.py` и запустите `python3 hook.py`. Вывод нашего запуска 2026-12-05:

```text
GitHub test vector: ok
valid delivery 200
same delivery again 200
  rejected: bad signature
body changed 401
  rejected: bad signature
re-serialised JSON 401
  rejected: timestamp outside tolerance
old delivery replayed 401
  rejected: malformed header
no header 401
  rejected: bad signature
non-ASCII signature 401
  rejected: malformed header
timestamp not a number 401
  rejected: malformed header
two timestamps 401
old key plus new key 200
signed but not JSON 400
signed but no id 400
  rejected: body too large
body too large 413
events queued: 1
```

## Разбираем результаты

**Тело изменено.** Изменение суммы ломает подпись.

**Заново сериализованный JSON.** Данные те же, но пробелы другие, значит, другие и байты. Именно эту ошибку нужно высматривать в веб-фреймворках: они разбирают тело за вас, а вы потом подписываете собственную переписанную версию. На странице Stripe прямо сказано, что нужно сырое тело. Сначала прочитайте байты, проверьте, затем разбирайте.

**Подпись не в ASCII.** Согласно [документации hmac](https://docs.python.org/3/library/hmac.html), `compare_digest` принимает текст только в ASCII. Если обе стороны перевести в байты, странный заголовок будет отклонён, а не вызовет ошибку. Не используйте `==`: он может выдавать информацию через время выполнения.

**Старый ключ плюс новый.** В заголовке может быть несколько подписей, и достаточно одного совпадения. Stripe описывает это для ротации секрета.

**Та же доставка повторно.** Возвращается 200, но в очередь ничего не ставится. Дубликат сам по себе не атака; ответ ошибкой может лишь вызвать новые попытки.

## Повторное воспроизведение и дубликаты

Перехваченное сообщение с верной подписью остаётся действительным, пока вы это не ограничите. Помогают два средства. **Подписанная метка времени** позволяет отклонять старые сообщения; библиотеки Stripe по умолчанию допускают пять минут, а повторная попытка получает свежую метку. **Учёт обработанных ID** не даёт одному событию сработать дважды.

Схема GitHub подписывает нагрузку без метки времени. Его [рекомендации](https://docs.github.com/en/webhooks/using-webhooks/best-practices-for-using-webhooks) указывают на заголовок `X-GitHub-Delivery`, который не меняется при повторной доставке. Наш вывод: поскольку подпись покрывает нагрузку, а не этот заголовок, считайте заголовок помощью против дубликатов, а само действие тоже сделайте безопасным для повторения, например проверяя, не помечен ли заказ уже как оплаченный.

## Перенос на настоящий сервер

`receive` понимает только демонстрационный заголовок выше. Для GitHub, Stripe или другого реального отправителя замените `verify` на рецепт или официальную библиотеку этого провайдера, иначе будет отклонена каждая настоящая доставка. Передавайте ей строку заголовка и нетронутые байты тела, а также текущее время из `int(time.time())`. Затем:

- Принимайте запросы только по HTTPS и не отключайте у отправителя проверку сертификатов.
- Загружайте секрет из окружения или хранилища секретов, но не из кода. См. [безопасное хранение ключей](@guide:api-key-safety).
- Ограничивайте размер тела во время чтения, а не после загрузки всего в память.
- Замените множество и список в памяти базой данных и настоящей очередью. «Записать ID» и «поставить в очередь» должны выполняться или не выполняться вместе, с ограничением уникальности на ID.
- Отвечайте быстро. GitHub ждёт ответ 2xx в течение 10 секунд; Stripe требует его до медленной работы.
- Не стройте публичный приёмник на `http.server`; в его [документации](https://docs.python.org/3/library/http.server.html) сказано, что для продакшена он не рекомендуется.
- Записывайте в лог отказы с причиной, но не секрет и не всю нагрузку.

Некоторые фреймворки блокируют внешние запросы `POST` защитой от межсайтовой подделки запросов (CSRF). Stripe отмечает, что маршрут вебхука может понадобиться из неё исключить. Делайте это только для этого маршрута и только при включённой проверке подписи.

## Чего не доказывает верная подпись

Она не делает содержимое безвредным. Комментарий клиента внутри настоящего события всё равно остаётся текстом от незнакомца. Если передаёте его модели, прочитайте про [prompt injection](@guide:prompt-injection) и держите рискованные действия за проверкой человеком. [Чек-лист безопасного ИИ](@res:safety) — полезный второй проход. Если данные персональные, решите, сколько их хранить, и укажите это в политике конфиденциальности.

Если найдёте ошибку в этом руководстве, [сообщите нам](@page:contact).

## Для тех, кто хочет глубже

**Порядок не гарантирован.** Stripe пишет, что события могут приходить не в том порядке, в котором возникли. Не позволяйте запоздавшему событию «created» затереть более новое состояние «paid». Если сомневаетесь, запросите актуальный объект через API.

**Доставки действительно теряются.** Поведение при повторах различается. Stripe описывает автоматические повторы с экспоненциальной паузой до трёх дней в боевом режиме; страница GitHub советует после сбоя заново доставить пропущенные вебхуки. Не считайте, что провайдер вообще повторяет попытки, пока не прочитаете его страницу. Периодическая задача сверки, сравнивающая ваши записи с записями провайдера, — разумная подстраховка.

**Почему HMAC, а не обычный хеш?** Хешировать тело может кто угодно. Соответствующий HMAC может создать только владелец секрета. Это означает также, что создать его могли бы и вы сами, поэтому он доказывает происхождение между двумя сторонами, но не постороннему.

## Частые вопросы

### Достаточно ли секретного токена в URL?

Это слабее. URL часто попадают в логи и на скриншоты, а токен ничего не говорит о том, меняли ли тело. Используйте подписи, если отправитель их предлагает.

### Что, если мой провайдер не подписывает вебхуки?

Считайте такой вызов лишь подсказкой. Прежде чем действовать, получите настоящий объект через API провайдера со своими учётными данными и ограничьте доступ всеми прочими способами, которые провайдер документирует.

### Почему проверка не проходит, хотя секрет верный?

Убедитесь, что подписываете сырые байты, используете секрет именно для этой конечной точки и режима, включаете метку времени или префикс так, как описывает провайдер, и сравниваете hex с hex.

### Можно ли тестировать без публичного URL?

Да. Скрипту выше он не нужен. Для настоящих событий некоторые провайдеры предлагают инструменты пересылки, например Stripe CLI, а сервисы туннелирования могут временно открыть локальный порт для тестов.
