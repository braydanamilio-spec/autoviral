---
id: schedule-scripts
title: Запуск скрипта по расписанию бесплатно: ранбук
seo_title: Запуск скрипта по расписанию бесплатно: ранбук
description: Запланируйте скрипт через cron, launchd, Планировщик заданий или GitHub Actions, добавьте логи и heartbeat и действуйте по ранбуку, если задача молчит.
order: 232
category: workflows
tags: cron-задача|планировщик задач|скрипты
tagkeys: cron|task-scheduling|scripting
flow: Запустить вручную>Обернуть логом и блокировкой>Выбрать планировщик>Проверить сразу>Следить за heartbeat
glance: Стоимость=Бесплатно на своём компьютере|Главный риск=Тихий сбой|Проверить сначала=Не спала ли машина
anchors: запуск скрипта по расписанию|cron для начинающих|запланировать Python-скрипт|launchd или cron
sources: crontab(5) manual page|https://man7.org/linux/man-pages/man5/crontab.5.html;;Apple: scheduling timed jobs (archived)|https://developer.apple.com/library/archive/documentation/MacOSX/Conceptual/BPSystemStartup/Chapters/ScheduledJobs.html;;GitHub Docs: schedule event|https://docs.github.com/en/actions/reference/workflows-and-actions/events-that-trigger-workflows#schedule;;GitHub Docs: Actions billing|https://docs.github.com/en/billing/concepts/product-billing/github-actions
related: automation, api-key-safety, ai-crawlers, rate-limit-429, git-for-ai-coding
level: Начинающий
value: Исполняемая обёртка задачи на стандартной библиотеке с блокировкой, логом и проверкой давности, плюс ранбук по симптомам для незапустившихся задач.
format: incident-runbook
opening: question
date: 2027-02-26
publish_at: 2027-02-26T05:00
verified: 2026-12-05
code_test: run
approved: 2026-12-05 owner standing rule 2026-12-04: web articles publish when QA passes; translation reviewed by a separate AI agent (owner decision 2026-12-05 relayed by coordinating session: no native review)
---

Как запускать скрипт каждое утро и не платить за сервер? Используйте планировщик, который уже есть в вашей системе: **cron** в Linux, **launchd** на Mac, **Планировщик заданий** (Task Scheduler) в Windows. Если компьютер часто выключен, бесплатная альтернатива, которую стоит рассмотреть, — запланированный workflow в GitHub Actions. В любом случае вызывайте скрипт по полному пути, пишите лог и фиксируйте последний успешный запуск, чтобы заметить, когда он перестанет работать.

Приведённую ниже обёртку на Python мы запускали. Фрагменты для cron, launchd, Планировщика заданий и GitHub Actions следуют документации и страницам руководств по ссылкам, но как запланированные задачи мы их не запускали, поэтому проверьте каждый в своей системе.

Эта страница — ранбук. Сначала вы настраиваете задачу так, чтобы сбой был заметен. Затем, если что-то идёт не так, идёте от симптома к причине.

## Выберите, где будет работать задача

| Вариант | Подходит для | Главный подвох |
| --- | --- | --- |
| cron | Машин с Linux, которые не выключаются | Запуски, пропущенные во время сна, теряются |
| launchd | macOS | Файл property list более многословен |
| Планировщик заданий | Windows | Важны настройки учётной записи и входа |
| GitHub Actions | Задач без локальных файлов | Запуски могут запаздывать или пропадать |

Если задача читает файлы на вашем ноутбуке, оставьте её на ноутбуке. Если она лишь обращается к публичным веб-сервисам, подойдёт облачный раннер. Если речь о сценариях, которые связывают приложения без кода, сначала прочитайте, [как работает автоматизация с ИИ](@guide:automation), и только потом пишите скрипт. [Планировщик первой автоматизации](@res:automation) поможет записать триггер, шаги и план на случай сбоя.

## До планирования: сделайте задачу безопасной для работы без присмотра

Планировщик запускает ваш скрипт, когда никто не смотрит. Сначала проверьте эти пункты:

- Он работает из любой папки, потому что строит пути от собственного расположения.
- Он никогда не ждёт ввода с клавиатуры.
- При сбое он завершается с ненулевым кодом выхода.
- Он не причиняет вреда, если запустится дважды за день.
- Секреты он читает из защищённого места, а не из командной строки. См. [как безопасно хранить API-ключи](@guide:api-key-safety).

Обёртка ниже берёт на себя то, что обычно пропускают. Она ставит блокировку, чтобы две копии не пересеклись. Пишет лог с ротацией, чтобы файл не рос бесконечно. Фиксирует последний успех и может сообщить, что эта запись слишком старая. Сохраните её как `job.py` и запустите `python3 job.py`. Она использует только стандартную библиотеку и не требует сети.

```python
import logging
import os
import tempfile
import time
from logging.handlers import RotatingFileHandler
from pathlib import Path


def make_logger(folder):
    log = logging.getLogger(str(folder))
    log.setLevel(logging.INFO)
    handler = RotatingFileHandler(folder / "job.log", maxBytes=200_000, backupCount=3, encoding="utf-8")
    handler.setFormatter(logging.Formatter("%(asctime)s %(levelname)s %(message)s"))
    log.addHandler(handler)
    return log


def run_job(task, folder, stale_lock_after=3600):
    """Return 0 on success, 1 on failure, 2 if another copy is running."""
    folder = Path(folder)
    log = make_logger(folder)
    lock = folder / "job.lock"
    if lock.exists() and time.time() - lock.stat().st_mtime > stale_lock_after:
        log.warning("removing old lock")
        lock.unlink(missing_ok=True)
    try:
        os.close(os.open(lock, os.O_CREAT | os.O_EXCL | os.O_WRONLY))
    except FileExistsError:
        log.warning("skipped: another run holds the lock")
        return 2
    try:
        log.info("start")
        log.info("done: %s", task())
        (folder / "last_success").write_text(str(time.time()))
        return 0
    except Exception:
        log.exception("failed")
        return 1
    finally:
        lock.unlink(missing_ok=True)
        for handler in list(log.handlers):
            handler.close()
            log.removeHandler(handler)


def is_stale(folder, max_age_hours, now=None):
    mark = Path(folder) / "last_success"
    try:
        last = float(mark.read_text())
    except (OSError, ValueError):
        return True
    now = time.time() if now is None else now
    return now - last > max_age_hours * 3600


def broken_task():
    raise RuntimeError("source file is missing")


with tempfile.TemporaryDirectory() as demo:
    print("before first run, stale:", is_stale(demo, 26))
    print("good run exit:", run_job(lambda: "3 files checked", demo))
    print("after success, stale:", is_stale(demo, 26))
    print("two days later, stale:", is_stale(demo, 26, now=time.time() + 48 * 3600))
    print("bad run exit:", run_job(broken_task, demo))
    (Path(demo) / "job.lock").write_text("")
    code = run_job(lambda: "never called", demo)
    print("overlap exit:", code)
    assert code == 2
    assert "source file is missing" in (Path(demo) / "job.log").read_text(encoding="utf-8")
```

Она выводит:

```text
before first run, stale: True
good run exit: 0
after success, stale: False
two days later, stale: True
bad run exit: 1
overlap exit: 2
```

Для реальной работы замените демонстрационный блок своей задачей. Используйте постоянную папку, например `Path(__file__).resolve().parent`, и завершите строкой `raise SystemExit(run_job(my_task, folder))`. Ежедневную задачу можно проверять с порогом 26 часов — это оставляет небольшой запас. Две настройки размера объясняет [документация RotatingFileHandler](https://docs.python.org/3/library/logging.handlers.html).

## Настройка cron в Linux

Откройте свою таблицу командой `crontab -e`. В каждой строке пять полей времени, затем команда: минута, час, день месяца, месяц, день недели. Эта строка запускается каждый день в 06:17:

```text
17 6 * * * /usr/bin/python3 /home/you/jobs/job.py >> /home/you/jobs/cron.log 2>&1
```

В [руководстве по crontab](https://man7.org/linux/man-pages/man5/crontab.5.html) перечислены ловушки, о которых стоит знать. Неэкранированный `%` в команде превращается в перевод строки, поэтому пишите `\%`. Последняя строка должна заканчиваться переводом строки. Если ограничить и день месяца, и день недели, задача запустится при совпадении любого из них. Кроме того, cron задаёт `SHELL` равным `/bin/sh`, а не той оболочке, в которой вы печатаете. Не полагайтесь на `PATH` своего терминала: используйте полные пути, найденные командой `which python3`.

## Настройка launchd на Mac

[Архивное руководство Apple по запланированным задачам](https://developer.apple.com/library/archive/documentation/MacOSX/Conceptual/BPSystemStartup/Chapters/ScheduledJobs.html) отдаёт предпочтение launchd и называет cron устаревшим. Сохраните это как `~/Library/LaunchAgents/local.daily-job.plist`, подставив свои пути:

```xml
<?xml version="1.0" encoding="UTF-8"?>
<plist version="1.0">
<dict>
  <key>Label</key><string>local.daily-job</string>
  <key>ProgramArguments</key>
  <array>
    <string>/usr/bin/python3</string>
    <string>/Users/you/jobs/job.py</string>
  </array>
  <key>StartCalendarInterval</key>
  <dict>
    <key>Hour</key><integer>6</integer>
    <key>Minute</key><integer>17</integer>
  </dict>
  <key>StandardErrorPath</key><string>/Users/you/jobs/launchd.err</string>
</dict>
</plist>
```

Загрузите задачу командой `launchctl bootstrap gui/$(id -u) ~/Library/LaunchAgents/local.daily-job.plist`. Запустите её сразу: `launchctl kickstart gui/$(id -u)/local.daily-job`. Посмотрите состояние через `launchctl print` с той же целью. `launchctl bootout` с этой целью удаляет её.

macOS может не дать фоновой задаче читать папки «Рабочий стол», «Документы» или «Загрузки», поэтому держите скрипт и его файлы в другом месте, например в `~/jobs`.

Согласно руководству по `launchd.plist` в macOS, календарная задача, пропущенная во время сна, запускается при пробуждении Mac. Задача с `StartInterval` это срабатывание пропускает. Ни та, ни другая не выполняется, пока Mac выключен.

## Настройка Планировщика заданий в Windows

Из командной строки это создаёт ежедневную задачу:

```text
schtasks /create /tn DailyJob /tr "C:\Python\python.exe C:\jobs\job.py" /sc daily /st 06:17
schtasks /run /tn DailyJob
schtasks /query /tn DailyJob /v
```

Замените путь к Python на тот, что покажет `where python`. Для первой попытки используйте пути без пробелов — так вы избежите вложенных кавычек. Справка по `schtasks create` на Microsoft Learn отмечает, что `schtasks` не проверяет ни расположение файлов, ни пароли, поэтому задачу можно создать, а она так никогда и не заработает. В выводе `/v` проверьте **Logon Mode** (режим входа): `Interactive only` (его задаёт `/it`) означает, что задача выполняется, только пока этот пользователь вошёл в систему. На ноутбуке также откройте приложение Планировщика заданий и проверьте у задачи вкладку **Conditions** («Условия»; настройка питания от сети) и вкладку **Settings** («Параметры»; запуск после пропущенного старта), иначе запуск от батареи или во время сна может просто не произойти.

## Используйте GitHub Actions, когда компьютер выключен

Положите файл workflow в `.github/workflows/`:

```yaml
name: daily-job
on:
  schedule:
    - cron: "17 6 * * *"
  workflow_dispatch:
jobs:
  run:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v7
      - run: python3 job.py
```

В [документации по событию schedule](https://docs.github.com/en/actions/reference/workflows-and-actions/events-that-trigger-workflows#schedule) сказано, что время указывается в UTC, если не задан часовой пояс, а минимальный интервал — пять минут. Запланированные запуски используют только ветку по умолчанию. При высокой нагрузке они могут задерживаться, особенно в начале часа, а некоторые могут быть отброшены. В публичном репозитории расписание отключается после 60 дней без активности.

О стоимости: на [странице тарификации GitHub](https://docs.github.com/en/billing/concepts/product-billing/github-actions) сказано, что стандартные облачные раннеры бесплатны для публичных репозиториев. Приватные репозитории на бесплатном тарифе получают ограниченную месячную квоту. Проверьте страницу, прежде чем на это рассчитывать. Не ждите, что файлы, записанные одним запуском, окажутся в следующем: сохраняйте результаты в надёжном месте. Впервые работаете с репозиториями? Начните с [основ Git](@guide:git-for-ai-coding).

## Ранбук: задача не запустилась

Идите по порядку и остановитесь на первом ответе.

1. **Запустите вручную** той самой командой, что использует планировщик. Если сбой происходит здесь, проблема в скрипте.
2. **Посмотрите логи.** Нет ни одной новой строки — скрипт так и не стартовал. Строка «skipped» означает, что блокировка была занята. Строка «failed» идёт вместе с ошибкой. «start» без «done» и «failed» означает, что скрипт ещё работает, завис или был принудительно остановлен.
3. **Проверьте машину.** Была ли она включена и не спала ли в это время?
4. **Проверьте расписание.** Убедитесь в часовом поясе и пяти полях.
5. **Проверьте окружение.** Сравните полные пути, рабочую папку, учётную запись и права.
6. **Запустите прямо сейчас** командой запуска самого планировщика и снова прочитайте лог.

## Ранбук: запустилась, но сделала не то

| Симптом | Вероятная причина | Первое действие |
| --- | --- | --- |
| «command not found» | Короткий `PATH` в планировщике | Используйте полные пути |
| «file not found» | Другая рабочая папка | Стройте пути от `__file__` |
| Всегда «skipped» | Блокировка от прерванного запуска | Убедитесь, что ничего не работает, удалите блокировку |
| Работает только вручную | Не хватает переменных или прав | Пишите в лог пользователя и имена переменных, но никогда значения |
| Веб-запросы падают пачками | Лимит частоты запросов | Добавьте [повтор с паузой](@guide:rate-limit-429) |
| Дублирующийся результат | Одна задача в двух планировщиках | Уберите один |

После каждого исправления запустите задачу один раз и прочитайте лог. Запишите одной строкой, что сломалось и что вы изменили.

## Для тех, кто хочет глубже

Файл heartbeat помогает, только если его кто-то читает. Вторая, более простая запланированная задача может вызывать `is_stale` и уведомлять вас. Если обе живут на одном компьютере, обе остановятся вместе с ним. Для всего важного вынесите проверку на другую машину или сервис.

Блокировка здесь намеренно простая. Блокировку старше часа она считает брошенной, поэтому увеличьте порог, если задача может работать дольше. Кроме того, два процесса могут одновременно пытаться удалить старую блокировку. Если пересечение повредит данные, используйте транзакцию базы данных или блокировку операционной системы.

Из-за перехода на летнее время местное время может повториться дважды или не наступить вовсе. Если планировать запуски подальше от часов перевода или использовать UTC, вопрос не возникает.

## Главное

- Сначала запустите скрипт вручную той самой командой планировщика.
- Пишите в лог старт, результат и последний успех.
- Исходите из того, что машина может спать, и решите, важен ли пропущенный запуск.
- Прежде чем оставить без присмотра скрипт, написанный ИИ, проверьте его по этой [процедуре проверки кода](@guide:review-ai-code).

## Частые вопросы

### Выполнится ли cron-задача, если компьютер спит?

Обычный cron пропустит её и будет ждать следующего времени по расписанию, как сказано в руководстве Apple. В macOS календарная задача launchd выполняется после пробуждения. Ни та, ни другая не работает, пока машина выключена.

### Что лучше на Mac: cron или launchd?

Apple рекомендует launchd. cron по-прежнему годится для быстрого личного эксперимента, но launchd лучше справляется со сном в случае календарных задач.

### Можно ли бесплатно запланировать Python-скрипт без сервера?

Да. Используйте планировщик своего компьютера или запланированный workflow в GitHub Actions в пределах описанных выше ограничений.

### Как узнать, что запланированная задача тихо перестала работать?

Фиксируйте время каждого успеха и проверяйте его давность из другого места. Отсутствие писем об ошибках не доказывает, что задача выполнялась.
