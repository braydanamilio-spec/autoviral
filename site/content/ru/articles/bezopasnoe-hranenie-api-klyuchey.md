---
id: api-key-safety
title: Как безопасно хранить API-ключи и что делать при утечке
description: Безопасное хранение API-ключей: переменные окружения, .env, проверки Git, ротация и реакция на утечку, плюс сканер на Python для запуска.
order: 211
category: workflows
tags: API-ключи|безопасность ИИ|Git
tagkeys: api-keys|ai-security
flow: Держите ключи вне кода>Игнорируйте .env>Проверьте файлы и историю>Ограничьте ключ>Смените или отзовите
glance: Ключ утёк=сначала отзовите|.gitignore=только неотслеживаемые файлы|Делитесь=именами, а не значениями
anchors: безопасное хранение API-ключей|утечка API-ключа|файл .env в git|ротация API-ключа
sources: OWASP Secrets Management Cheat Sheet|https://cheatsheetseries.owasp.org/cheatsheets/Secrets_Management_Cheat_Sheet.html;;GitHub: removing sensitive data|https://docs.github.com/en/authentication/keeping-your-account-and-data-secure/removing-sensitive-data-from-a-repository;;GitHub: about secret scanning|https://docs.github.com/en/code-security/secret-scanning/introduction/about-secret-scanning;;GitHub: about push protection|https://docs.github.com/en/code-security/secret-scanning/introduction/about-push-protection;;Git: gitignore|https://git-scm.com/docs/gitignore;;Git: git log|https://git-scm.com/docs/git-log;;Python: os.environ|https://docs.python.org/3/library/os.html;;OpenAI Help: API key safety|https://help.openai.com/en/articles/5112595-best-practices-for-api-key-safety;;Claude Code: permissions|https://code.claude.com/docs/en/permissions
related: safety, claude-code, get-api-key, ai-on-phone, mcp-config-errors, claude-md-project-setup
level: Начинающий
value: Сканер на стандартной библиотеке, который не печатает найденные значения, проверенная последовательность Git для отслеживаемого .env и порядок действий при утечке.
format: incident-runbook
opening: situation
date: 2027-01-29
publish_at: 2027-01-29T05:00
verified: 2026-12-05
code_test: run
approved: 2026-12-05 owner standing rule 2026-12-04: web articles publish when QA passes; translation reviewed by a separate AI agent (owner decision 2026-12-05 relayed by coordinating session: no native review)
---

Вы собираетесь отправить проект в репозиторий и замечаете API-ключ прямо в коде. Чтобы хранить API-ключи безопасно, **держите их вне исходного кода, читайте из окружения или менеджера секретов, никогда не коммитьте файл с ними и давайте каждому ключу как можно меньше прав**. Если ключ уже попал в коммит, чат или скриншот, сначала отзовите его. Уборка идёт потом.

API-ключ работает как пароль для программы. Тот, у кого он есть, может действовать от вашего имени в пределах прав этого ключа. Это может означать списания с вашего счёта или доступ к вашим данным.

## Выберите, где будет жить ключ

| Где | Подходит для | Главная слабость |
| --- | --- | --- |
| Вписан в исходный код | Ни для чего | Путешествует с каждой копией и коммитом |
| Переменная окружения | Локальные скрипты, простые сервисы | Видна процессу и его дочерним процессам |
| Файл `.env`, игнорируемый Git | Компьютер одного разработчика | Обычный текстовый файл на диске |
| Менеджер секретов | Команды и продакшен | Больше настройки и свои правила доступа |

Переменные окружения лучше, чем ключ в коде, но это не сейф. [Шпаргалка OWASP](https://cheatsheetseries.owasp.org/cheatsheets/Secrets_Management_Cheat_Sheet.html) предупреждает, что они могут раскрыться через списки процессов, дочерние процессы, логи и дампы после сбоев. Для продакшена стоит использовать отдельный менеджер секретов.

## Используйте переменную окружения

В bash или zsh этот код считывает ключ, не показывая его и не записывая значение в историю команд:

```bash
read -rs DEMO_API_KEY
export DEMO_API_KEY
```

Вставьте ключ после первой строки и нажмите Enter. Переменная живёт, пока открыта эта сессия оболочки. В PowerShell то же делает `$env:DEMO_API_KEY = "YOUR_KEY_HERE"`, но история может сохранить эту строку.

В Python прочитайте переменную и сразу остановитесь, если её нет:

```text
import os
key = os.environ.get("DEMO_API_KEY")
if not key:
    raise SystemExit("Set DEMO_API_KEY first")
```

Python фиксирует `os.environ` при запуске интерпретатора, как объясняет [документация модуля os](https://docs.python.org/3/library/os.html). Переменная, заданная позже в другом окне, не появится в уже работающей программе.

Не печатайте ключ, чтобы проверить его. Печатайте, существует ли он.

## Используйте файл .env, не коммитя его

Файл `.env` — это список строк вида `NAME=value`. Стандартная библиотека Python сама его не загружает. В POSIX-оболочке простой файл можно загрузить так:

```bash
set -a
. ./.env
set +a
```

Оболочка выполняет этот файл как код, поэтому загружайте только файл, который написали сами или полностью проверили. Значения с пробелами или спецсимволами оболочки берите в кавычки.

Затем защитите его до первого коммита:

```text
# .gitignore
.env
.env.*
!.env.example
```

Коммитьте `.env.example` только с именами и фиктивными значениями, например `DEMO_API_KEY=YOUR_KEY_HERE`. Коллеги узнают, какие переменные им нужны, и ни один секрет не уедет вместе с кодом.

### Ловушка: файл, который Git уже отслеживает

В [документации gitignore](https://git-scm.com/docs/gitignore) сказано, что на уже отслеживаемые файлы правила не действуют. Если добавить `.env` в `.gitignore` задним числом, ничего не изменится. Проверить и исправить можно так:

```bash
git check-ignore -v .env
git rm --cached .env
git check-ignore -v .env
git log --all --oneline -- .env
```

Мы выполнили это во временном репозитории с фиктивным ключом. Первая проверка ничего не вывела, потому что файл отслеживался. После `git rm --cached` вторая проверка вывела подходящее правило. В логе по-прежнему был старый коммит. **Удаление файла из отслеживания не удаляет его из истории.** Закоммитьте удаление и считайте любой ключ из этой истории утёкшим, если репозиторием когда-либо делились. Сначала предупредите коллег: когда они получат этот коммит, Git может удалить их собственную копию `.env`, поэтому её стоит сохранить.

## Проверьте файлы перед отправкой

Этот скрипт использует только стандартную библиотеку. Он ищет распространённые формы ключей и сообщает файл, строку и тип. Найденный текст он не печатает никогда. Сохраните его вне проекта под именем `keyscan.py`.

```python
import os, re, sys, tempfile

# Rough shapes only. Add the prefixes your own providers use.
PATTERNS = [
    ("prefixed key", re.compile(r"\b(?:sk|pk|ghp|rk)[-_][A-Za-z0-9_-]{16,}")),
    ("assigned secret", re.compile(
        r"(?i)(?:api[_-]?key|secret|token|password)\w*[\"']?\s*[=:]\s*[\"']?(?!YOUR|<|\$|os\.)[A-Za-z0-9_\-]{12,}")),
]
SKIP_DIRS = {".git", "node_modules", ".venv", "venv", "__pycache__"}

def scan_text(text):
    """Return (line number, kind). The matched value is never returned."""
    hits = []
    for number, line in enumerate(text.splitlines(), 1):
        for kind, pattern in PATTERNS:
            if pattern.search(line):
                hits.append((number, kind))
                break
    return hits

def scan_folder(root):
    for folder, dirs, files in os.walk(root):
        dirs[:] = [d for d in dirs if d not in SKIP_DIRS]
        for name in sorted(files):
            if name == ".env" or name.startswith(".env."):
                if name != ".env.example":
                    continue  # real secrets belong here; keep it out of Git instead
            path = os.path.join(folder, name)
            if not os.path.isfile(path) or os.path.getsize(path) > 1_000_000:
                continue
            with open(path, encoding="utf-8", errors="ignore") as f:
                for number, kind in scan_text(f.read()):
                    yield os.path.relpath(path, root), number, kind

def env_is_ignored(root):
    """Simple check of the top .gitignore; `git check-ignore -v .env` is the real test."""
    try:
        with open(os.path.join(root, ".gitignore"), encoding="utf-8") as f:
            lines = {line.strip() for line in f}
    except FileNotFoundError:
        return False
    ignore = {".env", "/.env", ".env*", "*.env"}  # ".env.*" alone does not match ".env"
    undo = {"!.env", "!/.env", "!.env*", "!*.env"}
    return bool(lines & ignore) and not lines & undo

def require_key(name, env=None):
    env = os.environ if env is None else env
    value = env.get(name, "").strip()
    if not value:
        raise SystemExit(f"Set {name} first. It is not in this process's environment.")
    return value

def selftest():
    fake = "sk-FAKE-not-a-real-key-000000"  # obviously fake, for testing only
    with tempfile.TemporaryDirectory() as root:
        def write(name, text):
            with open(os.path.join(root, name), "w", encoding="utf-8") as f:
                f.write(text)
        write("app.py", f'import os\nAPI_KEY = "{fake}"\n')
        write("safe.py", 'import os\nAPI_KEY = os.environ["DEMO_API_KEY"]\n')
        write(".env", f"DEMO_API_KEY={fake}\n")
        write(".env.example", "DEMO_API_KEY=YOUR_KEY_HERE\n")
        found = list(scan_folder(root))
        assert found == [("app.py", 2, "prefixed key")], found
        assert fake not in str(found)
        assert not env_is_ignored(root)
        write(".gitignore", ".env\n")
        assert env_is_ignored(root)
        for path, number, kind in found:
            print(f"{path}:{number}: {kind}")
    assert require_key("DEMO_API_KEY", {"DEMO_API_KEY": fake}) == fake
    print("self-test passed")

if __name__ == "__main__":
    if len(sys.argv) < 2:
        selftest()
    else:
        root = sys.argv[1]
        if not os.path.isdir(root):
            sys.exit("Give a folder to scan.")
        results = list(scan_folder(root))
        for path, number, kind in results:
            print(f"{path}:{number}: {kind}")
        if not env_is_ignored(root):
            print("note: no simple .env rule in the top .gitignore")
        print(f"{len(results)} line(s) to review")
        sys.exit(1 if results else 0)
```

Запустите без аргументов, чтобы проверить его на временных файлах с заведомо фиктивным ключом:

```bash
python3 keyscan.py
```

Вот вывод нашего запуска:

```text
app.py:2: prefixed key
self-test passed
```

Затем направьте его на проект:

```bash
python3 keyscan.py path/to/project
```

Код выхода 1 означает, что есть строки для проверки. Будут и ложные тревоги, и пропуски. Скрипт знает лишь несколько форм, пропускает большие файлы и намеренно не читает настоящие файлы `.env`. Он смотрит рабочую папку, а не историю Git. Если сохранить скрипт в проверяемой папке, он отметит собственный фиктивный тестовый ключ.

Чтобы искать в истории конкретную строку, в Git есть `-S`: он находит коммиты, изменившие количество вхождений этой строки:

```bash
git log --all --oneline -S"sk-FAKE"
```

Ищите короткий несекретный префикс. Если набрать в команде весь настоящий ключ, он останется в истории оболочки.

## Если ключ утёк, действуйте в таком порядке

- **Отзовите или смените его** в панели провайдера. [Руководство GitHub](https://docs.github.com/en/authentication/keeping-your-account-and-data-secure/removing-sensitive-data-from-a-repository) ставит это раньше любой чистки истории.
- **Создайте новый ключ** только с нужными правами и обновите места, где он используется.
- **Проверьте расход и логи** на запросы, которых вы не делали. Если найдёте, свяжитесь с провайдером.
- **Удалите секрет** из текущих файлов, логов, тикетов и сообщений в чатах.
- **Решите, что делать с историей.** Переписывать её хлопотно и необязательно, когда старый ключ мёртв.
- **Поставьте защиту**, чтобы тем же путём ключ не утёк снова.

Для переписывания истории GitHub документирует отдельный инструмент `git-filter-repo`. Прочитайте всю страницу до запуска. Хеши коммитов меняются, а старый клон может отправить данные обратно. Копии также могут сохраниться в форках, клонах и кешированных представлениях. Поэтому удаление файла или коммита никогда не заменяет отзыв ключа.

## Спланируйте ротацию заранее

Ротация — это плановая замена ключа. Спокойный порядок такой: создать новый ключ, развернуть его, убедиться, что запросы проходят, затем отозвать старый. Если есть подозрение на утечку, обойдитесь без периода перекрытия и отзывайте сразу, даже если что-то сломается.

Для каждого ключа запишите: имя, какой сервис его использует, кто владелец и где он хранится. Значение не записывайте никогда. Затем назначьте дату пересмотра, соответствующую риску. OWASP советует согласовывать частоту ротации с правами ключа и степенью его открытости.

## Для тех, кто хочет глубже

**Уменьшите радиус поражения.** Используйте отдельный ключ на каждый проект и каждого человека. Задайте лимиты расходов там, где провайдер их даёт, и проверьте, блокирует лимит запросы или только присылает предупреждение. [Советы OpenAI](https://help.openai.com/en/articles/5112595-best-practices-for-api-key-safety) также касаются сроков действия и списков разрешённых IP-адресов.

**Не отдавайте ключи клиенту.** Всё, что передаётся в браузер или мобильное приложение, можно извлечь. Поставьте между приложением и провайдером свой сервер.

**Пусть платформа тоже следит.** По словам GitHub, [secret scanning](https://docs.github.com/en/code-security/secret-scanning/introduction/about-secret-scanning) бесплатно охватывает всю историю публичных репозиториев. [Push protection](https://docs.github.com/en/code-security/secret-scanning/introduction/about-push-protection) может заблокировать отправку, содержащую секрет поддерживаемого типа. Она распознаёт не каждый секрет, а блокировку можно обойти.

**Помните про ИИ-инструменты.** Помощник по программированию может читать файлы вашего проекта. В [Claude Code](@guide:claude-code) запрещающее правило может заблокировать чтение `.env`; см. также [настройку CLAUDE.md](@guide:claude-md-project-setup) и [шпаргалку по Claude Code](@res:claude-code). Правило ограничивает чтение этим инструментом, а не любой программой, которую вы ему разрешаете запускать. Для серверов инструментов наша страница об [ошибках конфигурации MCP](@guide:mcp-config-errors) показывает, как делиться конфигом, не делясь значениями. Содержимое, которое читает агент, может нести враждебные инструкции, поэтому прочитайте и о [prompt injection](@guide:prompt-injection).

## Когда эти советы не подходят

Эта страница рассчитана на частных лиц и небольшие команды. В регулируемых или крупных организациях обычно есть обязательные правила хранения секретов, ротации и сообщения об инцидентах. Следуйте им и быстро сообщайте службе безопасности об утечке. Наш сканер — учебный инструмент, а не замена поддерживаемому сканеру. Об общих привычках читайте в материале [о безопасном использовании ИИ](@guide:safety) и в [чек-листе безопасной работы с ИИ](@res:safety).

## Частые вопросы

### Приватный репозиторий — это безопасное место для ключа?

Нет. Участники, интеграции и локальные клоны получают копию. К тому же репозиторий позже может стать публичным.

### Я сразу удалил коммит. Всё равно нужно менять ключ?

Да. Вы не можете знать, кто успел его скопировать. Именно отзыв делает копию бесполезной.

### Достаточно ли зашифровать файл .env?

Это помогает при потере диска или в общей папке. Программе всё равно нужно открытое значение, а ключу расшифровки тоже нужно безопасное место.

### Можно ли отправить ключ коллеге в чате?

Лучше не надо. Выдайте каждому свой ключ или делитесь через менеджер секретов, который фиксирует доступ.

### Что должно быть в логе?

Имя переменной и то, была ли она задана. Само значение никогда, и будьте осторожны с полными заголовками запросов.
