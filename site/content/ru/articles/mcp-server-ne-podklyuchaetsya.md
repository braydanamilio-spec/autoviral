---
id: mcp-config-errors
title: MCP-сервер не подключается: чиним JSON-конфиг
description: MCP-сервер не подключается? Проверьте путь к файлу конфигурации, поля JSON и логи, а потом запустите проверку конфига на Python без сторонних библиотек.
order: 206
category: agents-tools
tags: MCP|устранение неполадок|Claude Code
tagkeys: mcp|ai-agent
flow: Прочитать статус>Найти нужный файл>Проверить JSON>Запустить команду>Прочитать логи
glance: Первая проверка=claude mcp list|Классическая ловушка=url без type|После правок=перезапустить клиент
anchors: MCP-сервер не подключается|MCP failed to connect|mcp config json|claude_desktop_config.json
sources: MCP: Connect to local servers|https://modelcontextprotocol.io/docs/develop/connect-local-servers;;MCP: Debugging|https://modelcontextprotocol.io/docs/tools/debugging;;MCP Inspector|https://modelcontextprotocol.io/docs/tools/inspector;;Claude Code: MCP quickstart and troubleshooting|https://code.claude.com/docs/en/mcp-quickstart;;Claude Code: MCP reference|https://code.claude.com/docs/en/mcp
related: mcp, mcp-server-tutorial, claude-code, prompt-injection
level: Средний
value: Проверка файлов конфигурации MCP на Python (только стандартная библиотека), которая никогда не печатает ваши значения, с запускаемым сломанным примером и таблицей симптомов.
format: troubleshooting
opening: mistake
date: 2027-01-25
publish_at: 2027-01-25T05:00
verified: 2026-12-05
code_test: run
approved: 2026-12-05 owner standing rule 2026-12-04: web articles publish when QA passes; translation reviewed by a separate AI agent (owner decision 2026-12-05 relayed by coordinating session: no native review)
---

Если ваш MCP-сервер не подключается, ошибка обычно в одном из четырёх мест: **не тот файл конфигурации, сломанный JSON или неверное поле, команда запуска, которая падает, или клиент, который вы не перезапустили**. Проверяйте их в этом порядке. В Claude Code начните с `claude mcp list`. В Claude Desktop откройте конфиг через Settings, Developer, Edit Config, а затем читайте логи.

Эта страница только о ремонте. О том, что это такое, читайте в статье [что такое MCP](@guide:mcp). Чтобы построить сервер с нуля, пройдите [руководство по MCP-серверу](@guide:mcp-server-tutorial).

## Сначала сопоставьте симптом

| Что вы видите | Вероятная причина | Первое действие |
| --- | --- | --- |
| Claude Code не показывает MCP-серверы | Не та папка, область (scope) или файл | Проверьте таблицу файлов ниже |
| `Failed to connect` | Команда падает или URL не отвечает | `claude mcp get <name>`, затем запустите команду сами |
| `Pending approval` | Сервер проекта ещё не одобрен | Запустите `claude` и одобрите |
| `has a "url" but no "type"` | Удалённая запись без типа | Добавьте `"type": "http"` (или `sse`, `ws`) |
| Тайм-аут при запуске | Медленный первый запуск, например загрузка пакета | Повторите или увеличьте `MCP_TIMEOUT` |
| Подключён, но инструментов нет | Часто не хватает переменной окружения | Прочитайте документацию сервера, заполните `env` |
| Сервера нет в Claude Desktop | Синтаксис JSON, неверный путь, нет полного перезапуска | Проверьте синтаксис, полностью выйдите, читайте логи |

Строки про Claude Code следуют его [руководству по устранению неполадок](https://code.claude.com/docs/en/mcp-quickstart). Статусы и сообщения меняются от версии к версии, поэтому, если у вас они выглядят иначе, сначала обновитесь.

## Тот ли файл вы редактируете?

| Клиент и область | Файл |
| --- | --- |
| Claude Desktop, macOS | `~/Library/Application Support/Claude/claude_desktop_config.json` |
| Claude Desktop, Windows | `%APPDATA%\Claude\claude_desktop_config.json` |
| Claude Desktop, Linux | `~/.config/Claude/claude_desktop_config.json` |
| Claude Code, local (по умолчанию) | `~/.claude.json`, внутри записи проекта |
| Claude Code, project | `.mcp.json` в корне проекта |
| Claude Code, user | `~/.claude.json`, `mcpServers` на верхнем уровне |

Claude Desktop и Claude Code не пользуются этими файлами совместно. В документации Claude Code перечислены и пути, которые он **не** читает, включая `~/.claude/mcp.json` и `~/.claude/.mcp.json`. Сервер с областью local принадлежит проекту, где вы его добавили, поэтому в другой папке он будто исчезает. Добавьте его там заново или используйте `--scope user`.

Впервые работаете с инструментом? Посмотрите [первый сеанс Claude Code](@guide:claude-code). Учтите, что [CLAUDE.md](@guide:claude-md-project-setup) хранит инструкции, а не определения серверов.

## Как выглядит правильный файл

В этом `.mcp.json` из официального быстрого старта один удалённый и один локальный сервер:

```json
{
  "mcpServers": {
    "claude-code-docs": {
      "type": "http",
      "url": "https://code.claude.com/docs/mcp"
    },
    "playwright": {
      "type": "stdio",
      "command": "npx",
      "args": ["-y", "@playwright/mcp@latest"]
    }
  }
}
```

Удалённым записям нужны `type` и `url`. Локальным (stdio) нужен `command`, обычно с `args`, и по желанию `env`. Запись без `type` Claude Code читает как stdio, поэтому голый `url` не работает. В официальном руководстве по Claude Desktop показаны локальные записи с `command` и `args`, так что не считайте, что удалённая запись, скопированная из Claude Code, будет там работать.

Типичные ошибки, которые стоит искать:

- Запятая после последнего элемента или комментарии. Стандартный JSON не допускает ни того, ни другого.
- Одинарные обратные слэши в путях Windows. В JSON пишите `C:\\Users\\name\\data`.
- Вся командная строка в `command`. Туда ставят программу, а каждый аргумент — в `args`.
- Относительные пути вроде `./data`. [Руководство по отладке](https://modelcontextprotocol.io/docs/tools/debugging) предупреждает, что рабочий каталог может быть не определён, поэтому используйте абсолютные пути.
- Один и тот же ключ дважды. Парсер Python оставляет только последний, и другие парсеры могут молча делать то же.

Не хотите набирать JSON вручную? [Генератор конфигурации MCP](/ru/apps/mcp-config-generator/) соберёт блок под ваш клиент.

## Запустите диагностический скрипт

Сохраните это как `mcp_check.py`. Он использует только стандартную библиотеку, работает на вашем компьютере, не открывает сетевых соединений и не запускает серверов. Он сообщает имена полей, имена серверов и номера строк, но никогда значения.

```python
import json, os, re, sys

TYPES = {"stdio", "http", "streamable-http", "sse", "ws"}
VAR = re.compile(r"\$\{([A-Za-z_][A-Za-z0-9_]*)(:-[^}]*)?\}")

def check(text, client="code", env=None):
    """client: 'code' (.mcp.json) or 'desktop'. Never returns config values."""
    env = os.environ if env is None else env
    out, dups = [], []

    def pairs(items):
        seen = {}
        for key, value in items:
            if key in seen:
                dups.append(key)
            seen[key] = value
        return seen

    try:
        data = json.loads(text, object_pairs_hook=pairs)
    except json.JSONDecodeError as e:
        return [f"ERROR json: line {e.lineno} column {e.colno}: {e.msg}"]
    out += [f"ERROR duplicate key '{k}': only the last one survives" for k in dups]
    servers = data.get("mcpServers") if isinstance(data, dict) else None
    if not isinstance(servers, dict):
        return out + ["ERROR top level: no 'mcpServers' object"]
    for name, s in servers.items():
        def add(level, msg):
            out.append(f"{level} {name}: {msg}")
        if not isinstance(s, dict):
            add("ERROR", "entry is not an object")
            continue
        kind = s.get("type")
        if kind is not None and (not isinstance(kind, str) or kind not in TYPES):
            add("ERROR", "unknown 'type'")
        if "url" in s and kind in (None, "stdio"):
            add("ERROR", "has 'url' but 'type' is missing or stdio")
        elif kind in (None, "stdio"):
            cmd = s.get("command")
            if not isinstance(cmd, str) or not cmd.strip():
                add("ERROR", "stdio server needs a 'command' string")
            elif " " in cmd and not os.path.isabs(cmd):
                add("WARN", "'command' contains spaces: move arguments into 'args'")
        elif not isinstance(s.get("url"), str) or not s["url"].strip():
            add("ERROR", "remote server needs 'url'")
        args = s.get("args", [])
        if not isinstance(args, list) or not all(isinstance(a, str) for a in args):
            add("ERROR", "'args' must be a list of strings")
            args = []
        envmap = s.get("env", {})
        if not isinstance(envmap, dict) or not all(isinstance(v, str) for v in envmap.values()):
            add("ERROR", "'env' must map names to strings")
            envmap = {}
        headers = s.get("headers", {})
        headers = headers if isinstance(headers, dict) else {}
        fields = [("command", s.get("command")), ("url", s.get("url"))]
        fields += [(f"args[{i}]", a) for i, a in enumerate(args)]
        fields += [(f"env.{k}", v) for k, v in envmap.items()]
        fields += [(f"headers.{k}", v) for k, v in headers.items()]
        for field, value in fields:
            if not isinstance(value, str):
                continue
            if value != value.strip():
                add("WARN", f"{field} has leading or trailing whitespace")
            if field.startswith(("command", "args")) and value.startswith(("./", "../", "~", ".\\")):
                add("WARN", f"{field} is not an absolute path")
            for var, default in VAR.findall(value):
                if client == "desktop":
                    add("WARN", f"{field} uses ${{{var}}}: expansion is documented for Claude Code")
                elif not default and var not in env:
                    add("WARN", f"{field}: variable {var} is not set and has no default")
    return out

SAMPLE = r"""{
  "mcpServers": {
    "files": {"command": "npx -y some-server", "args": "./data"},
    "remote": {"url": "https://example.com/mcp"},
    "db": {"type": "stdio", "command": "node", "args": ["./server.js"],
           "env": {"TOKEN": "${DEMO_TOKEN}"}}
  }
}"""

def selftest():
    found = check(SAMPLE, env={})
    for line in found:
        print(line)
    assert len(found) == 5, found
    assert sum(x.startswith("ERROR") for x in found) == 2
    assert check('{"mcpServers": {},}')[0].startswith("ERROR json: line 1")
    assert "duplicate" in check('{"mcpServers": {}, "mcpServers": {}}')[0]
    good = '{"mcpServers": {"a": {"type": "http", "url": "https://example.com/mcp"}}}'
    assert check(good) == []
    secret = '{"mcpServers": {"a": {"command": "x", "env": {"K": " s3cr3t "}}}}'
    assert "s3cr3t" not in " ".join(check(secret))
    print("self-test passed")

if __name__ == "__main__":
    if len(sys.argv) < 2:
        selftest()
    else:
        with open(sys.argv[1], encoding="utf-8-sig") as f:
            result = check(f.read(), sys.argv[2] if len(sys.argv) > 2 else "code")
        print("\n".join(result) or "No problems found by these checks")
        sys.exit(1 if any(x.startswith("ERROR") for x in result) else 0)
```

Сначала запустите `python3 mcp_check.py` без аргументов. Скрипт проверит встроенный намеренно сломанный пример и должен закончиться строкой `self-test passed`. Вот вывод этого запуска:

```text
WARN files: 'command' contains spaces: move arguments into 'args'
ERROR files: 'args' must be a list of strings
ERROR remote: has 'url' but 'type' is missing or stdio
WARN db: args[0] is not an absolute path
WARN db: env.TOKEN: variable DEMO_TOKEN is not set and has no default
self-test passed
```

Две ошибки и три предупреждения на три сломанные записи. Затем проверьте свой файл:

```bash
python3 mcp_check.py .mcp.json code
python3 mcp_check.py "$HOME/Library/Application Support/Claude/claude_desktop_config.json" desktop
```

Код завершения равен 1, если есть `ERROR`. Строки `WARN` — подсказки, они могут быть ложной тревогой. Чистый результат означает, что структура выглядит верной, а **не** что сервер работает. Скрипт не читает записи проектов, вложенные внутри `~/.claude.json`; для них используйте `claude mcp get <name>`.

Не вставляйте конфиг в чат или публичный issue, чтобы получить помощь. В нём могут быть токены. Вместо этого поделитесь строками проверки.

## Проверьте саму команду запуска

Скопируйте `command` и `args` в терминал. Именно это советует [руководство по локальным серверам](https://modelcontextprotocol.io/docs/develop/connect-local-servers). Если программа запустилась и ждёт ввода — это хороший знак. Ошибка обычно называет, чего не хватает, например Node.js. Запускайте только пакеты, которым доверяете: они работают с вашими правами.

Если в терминале всё работает, а в клиенте нет, сравните окружение:

- stdio-сервер наследует лишь ограниченный набор переменных окружения. Нужное передавайте через `env`.
- Клиент может не находить программу. Выполните `which npx` (macOS, Linux) и укажите полный путь в `command`.
- Проверьте, что команда, которую показывает `claude mcp get <name>`, та, что вы имели в виду. При добавлении из CLI `--` должен отделять опции Claude от команды сервера.

```bash
claude mcp add --env API_KEY=YOUR_KEY --transport stdio myserver -- npx -y your-server-package
```

`your-server-package` и `YOUR_KEY` — заглушки. Для удалённого сервера `curl -I` с его URL покажет, отвечает ли он: `401` или `403` значат, что нужна аутентификация, а `404` или `405` всё ещё могут означать, что сервер жив, потому что многие точки доступа принимают только POST. В PowerShell используйте `curl.exe`.

## Примените изменения и читайте логи

Claude Code читает `.mcp.json` при старте сеанса, поэтому выйдите и запустите снова. Если вы когда-то отклонили сервер проекта, выполните `claude mcp reset-project-choices`. В Claude Desktop полностью закройте приложение; закрыть окно недостаточно.

Если первый запуск в Claude Code медленный, увеличьте лимит запуска (в миллисекундах):

```bash
MCP_TIMEOUT=60000 claude
```

Claude Desktop пишет логи MCP сюда:

```bash
# macOS
tail -n 20 -F ~/Library/Logs/Claude/mcp*.log
# Linux
tail -n 20 -F ~/.config/Claude/logs/mcp*.log
```

```powershell
# Windows
type "$env:AppData\Claude\logs\mcp*.log"
```

В `mcp.log` лежат события подключения и сбои. В `mcp-server-NAME.log` лежит stderr этого сервера, а это не только ошибки. Логи могут содержать личные данные, поэтому прочитайте их перед тем, как делиться.

## Для тех, кто хочет глубже

**stdout принадлежит протоколу.** stdio-сервер не должен писать логи в stdout; один случайный `print()` может нарушить сообщения. Пишите логи в stderr.

**Тестируйте без своего клиента.** [MCP Inspector](https://modelcontextprotocol.io/docs/tools/inspector) подключается к серверу напрямую:

```bash
npx @modelcontextprotocol/inspector node /absolute/path/to/server.js
```

Когда мы проверяли, ему требовались Node.js 22.23.4+, 24.22.1+ или 26.12.1+. Если Inspector подключается, а ваш клиент нет, смотрите на конфиг, окружение и логи клиента. Если не подключаются оба, дело в сервере. Его документация также предупреждает, что он может сохранять секреты из `env`, поэтому сначала прочитайте это примечание.

**Переменные в `.mcp.json`.** Claude Code подставляет `${VAR}` и `${VAR:-default}` в `command`, `args`, `env`, `url` и `headers`. Так команда может коммитить файл, не коммитя токены. Незаданная переменная без значения по умолчанию остаётся буквальным текстом и вызывает предупреждение. См. [справочник по MCP](https://code.claude.com/docs/en/mcp).

**Подключён не значит безопасен.** Результаты инструментов — это текст, который читает модель, поэтому оцените риски [prompt injection](@guide:prompt-injection) и привычки из статьи о [безопасном использовании ИИ](@guide:safety), прежде чем давать [агентам](@guide:agents) доступ на запись.

## Частые вопросы

### Почему сервер работает в Claude Desktop, но не в Claude Code?

Они читают разные файлы. Добавьте сервер и в Claude Code. На macOS или WSL команда `claude mcp add-from-claude-desktop` может импортировать записи.

### Почему мои правки ничего не меняют?

Проверьте путь и перезапустите клиент. В Claude Code выполните `claude mcp list` и поищите предупреждение о разборе; неправильно оформленные записи пропускаются, а остальные всё равно загружаются.

### Значит ли успешная проверка, что сервер подключится?

Нет. Скрипт читает текст. Проблемы с учётными данными, пакетами, сетью и протоколом требуют проверки команды, логов или Inspector.

### Где хранить API-ключи?

В `env`, если файл читаете только вы, или в Claude Code за ссылкой `${VAR}`, а для общего `.mcp.json` подходит именно этот вариант. Никогда не коммитьте настоящий ключ и отзовите любой ключ, которым случайно поделились.
