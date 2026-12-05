---
id: git-for-ai-coding
title: Git для работы с ИИ: контрольные точки и откат
description: Основы Git для ИИ-инструментов: коммит-контрольная точка до запуска агента, затем откат правок, новых файлов или коммитов нужной командой.
order: 220
category: workflows
tags: Git|программирование|откат изменений
tagkeys: git|coding
flow: Контрольная точка>Дать инструменту поработать>Прочитать дифф>Оставить или отменить>Проверить
glance: До запуска=коммит на отдельной ветке|Новые файлы=restore их оставит|Не покрывается=игнорируемые файлы
anchors: git для программирования с ИИ|отменить изменения ИИ в коде|git checkpoint перед ИИ|git restore и revert разница
sources: git-restore|https://git-scm.com/docs/git-restore;;git-stash|https://git-scm.com/docs/git-stash;;git-revert|https://git-scm.com/docs/git-revert;;git-reset|https://git-scm.com/docs/git-reset;;git-clean|https://git-scm.com/docs/git-clean;;git-reflog|https://git-scm.com/docs/git-reflog;;git-diff|https://git-scm.com/docs/git-diff;;Claude Code: Checkpointing|https://code.claude.com/docs/en/checkpointing
related: review-ai-code, claude-code, claude-md-project-setup, api-key-safety
level: Начинающий
value: Таблица откатов по ситуациям и демонстрация на стандартной библиотеке Python, доказывающая работу каждой команды во временном репозитории, включая то, что остаётся.
format: incident-runbook
opening: direct-answer
date: 2027-02-12
publish_at: 2027-02-12T05:00
verified: 2026-12-05
code_test: run
approved: 2026-12-05 owner standing rule 2026-12-04: web articles publish when QA passes; translation reviewed by a separate AI agent (owner decision 2026-12-05 relayed by coordinating session: no native review)
---

Чтобы безопасно пользоваться ИИ-инструментом для кода, **закоммитьте рабочее состояние до того, как инструмент его тронет, работайте в отдельной ветке, читайте дифф и затем оставляйте или отменяйте**. Для незакоммиченных правок отслеживаемых файлов используйте `git restore`. Для новых файлов сначала посмотрите `git clean -n`. Для уже сделанного коммита — `git revert`. Коммит и есть ваша контрольная точка. Всё, что Git не отслеживает, в неё не входит.

Эта страница только о Git, поэтому подходит для любого инструмента, который правит файлы в вашей папке. Пошаговый разбор конкретного инструмента — в статье о [первой сессии Claude Code](@guide:claude-code). Чтобы понять, хороши ли изменения, читайте, [как проверять код от ИИ](@guide:review-ai-code).

## Сделайте контрольную точку до запуска инструмента

Выполните в папке проекта:

```bash
git status
git add -A
git status
git commit -m "checkpoint before AI change"
git switch -c ai-attempt
```

Второй `git status` важен. `git add -A` индексирует все неигнорируемые изменения, поэтому прочитайте список до коммита. Если видите файл `.env`, ключ или большой файл данных, уберите его из индекса командой `git restore --staged <file>` и добавьте в `.gitignore`. В совсем новом репозитории без коммитов этой команде не из чего восстанавливать, поэтому используйте `git rm --cached <file>`. В статье о [безопасном хранении API-ключей](@guide:api-key-safety) объясняется, что делать, если ключ уже закоммичен.

Если коммитить нечего, контрольная точка у вас уже есть: последний коммит. Запишите его короткий хеш командой `git log --oneline -1`. Новая ветка означает, что основная линия остаётся прежней, пока инструмент экспериментирует.

Делайте запросы небольшими. Одна задача на коммит даёт много точек возврата вместо одного большого изменения, которое можно принять или отвергнуть только целиком.

## Посмотрите, что изменилось на самом деле

```bash
git status --short
git diff HEAD
git diff --staged
```

Согласно [руководству по git diff](https://git-scm.com/docs/git-diff), обычный `git diff` сравнивает ваши файлы с индексом, `--staged` — индекс с последним коммитом, а `git diff HEAD` показывает и то и другое вместе. Ни один из вариантов не показывает неотслеживаемые файлы. Совсем новый файл виден в `git status`, но не в диффе. Выполните `git add -N <file>`, чтобы пометить его, и его содержимое появится. **Затем выполните `git restore --staged <file>`, чтобы снять пометку.** Пока пометка стоит, Git считает файл частью индекса: `git restore --staged --worktree` и `git reset --hard` удаляют его с диска, а `git stash` завершается ошибкой.

Инструменты, выполняющие команды оболочки, могут коммитить и сами. Проверьте также `git log --oneline`. Если работа уже закоммичена в вашей ветке, сравните её с контрольной точкой: `git diff <checkpoint>..HEAD`.

## Выберите откат по масштабу ущерба

| Ситуация | Команда | Что остаётся |
| --- | --- | --- |
| Один отслеживаемый файл неверен, не закоммичен | `git restore --staged --worktree -- path` | Все остальные изменения |
| Неверны все отслеживаемые правки | `git restore --staged --worktree -- .` | Неотслеживаемые и игнорируемые файлы |
| Новые файлы не нужны | `git clean -nd`, затем `git clean -fd` | Игнорируемые файлы |
| Пока не уверены, нужна чистая папка | `git stash push -u` | Игнорируемые файлы |
| Плохой коммит, историю надо сохранить | `git revert <commit>` | Более поздние коммиты |
| Нужен один файл из старого коммита | `git restore --source=<commit> -- path` | Индекс |
| Вся ветка — тупик | commit или stash, затем `git switch -` | Ветка, к которой можно вернуться |

### Незакоммиченные правки

[`git restore`](https://git-scm.com/docs/git-restore) без параметров восстанавливает рабочее дерево из индекса. Если инструмент уже проиндексировал свои правки, вернётся проиндексированная версия, а не ваша контрольная точка. С `--staged --worktree` и то и другое сбрасывается по последнему коммиту. Новый, уже проиндексированный файл эта команда удалит, потому что в последнем коммите его нет. Она затрёт и ваши незакоммиченные правки, поэтому контрольная точка делается первой.

### Новые файлы

Восстановление не удаляет неотслеживаемые файлы. Это делает [`git clean`](https://git-scm.com/docs/git-clean), причём безвозвратно. Всегда сначала делайте пробный прогон `git clean -nd` и читайте каждое имя. Не добавляйте `-x` не задумываясь: он удаляет и игнорируемые файлы, где часто лежат локальные настройки.

### Отложить вместо удаления

[`git stash push -u`](https://git-scm.com/docs/git-stash) сохраняет отслеживаемые изменения и неотслеживаемые файлы, а затем очищает папку. Вернуть их можно командой `git stash pop`. Если при pop возникает конфликт, Git сохраняет запись stash, так что ничего не пропадёт, пока вы разбираетесь.

### Коммиты

[`git revert`](https://git-scm.com/docs/git-revert) создаёт новый коммит, отменяющий более ранний. Ему нужно чистое рабочее дерево. Поскольку история только пополняется, это правильный выбор для уже отправленной (push) работы.

[`git reset --hard <commit>`](https://git-scm.com/docs/git-reset) переносит ветку назад и перезаписывает отслеживаемые файлы. Незакоммиченные изменения теряются. Руководство также предупреждает, что могут быть перезаписаны и неотслеживаемые файлы. Применяйте его, только проверив `git status` и точно этого желая.

## Верните потерянный коммит

Если вы сбросили коммит, загляните в [reflog](https://git-scm.com/docs/git-reflog):

```bash
git reflog
git branch rescue "HEAD@{1}"
```

`HEAD@{1}` означает место, где HEAD был на один шаг раньше. После нескольких перемещений выберите нужную строку из списка. Reflog локален для вашего клона, и записи устаревают; по умолчанию руководство указывает 30 дней для недостижимых записей и 90 для достижимых. Он помогает с коммитами. Это не резервная копия работы, которую вы никогда не коммитили.

## Проверьте всё на одноразовом репозитории

Сохраните это как `undo_demo.py`. Нужны Python и программа `git`. Скрипт использует только стандартную библиотеку, работает офлайн и создаёт собственную временную папку, которую в конце удаляет. Он игнорирует глобальные настройки Git и никогда не трогает ваш проект.

```python
import os, shutil, subprocess, tempfile
from pathlib import Path

def demo():
    root = Path(tempfile.mkdtemp(prefix="git-undo-"))
    env = dict(os.environ, GIT_CONFIG_GLOBAL=os.devnull, GIT_CONFIG_NOSYSTEM="1",
               GIT_AUTHOR_NAME="Demo", GIT_AUTHOR_EMAIL="demo@example.invalid",
               GIT_COMMITTER_NAME="Demo", GIT_COMMITTER_EMAIL="demo@example.invalid")
    for key in ("GIT_DIR", "GIT_WORK_TREE", "GIT_INDEX_FILE"):
        env.pop(key, None)

    def git(*args):
        done = subprocess.run(["git", *args], cwd=root, env=env, check=True,
                              capture_output=True, text=True)
        return done.stdout.strip()

    def write(name, text):
        (root / name).write_text(text, encoding="utf-8")

    def read(name):
        return (root / name).read_text(encoding="utf-8")

    try:
        git("init", "-q")
        write(".gitignore", ".env\n")
        write("app.py", "VERSION = 1\n")
        write(".env", "KEY=original\n")
        git("add", "-A")
        git("commit", "-qm", "checkpoint")
        start = git("rev-parse", "HEAD")

        # 1. An uncommitted bad edit plus a new file
        write("app.py", "VERSION = 'broken'\n")
        write("extra.py", "junk = True\n")
        write(".env", "KEY=changed\n")
        git("restore", "--staged", "--worktree", "--", ".")
        assert read("app.py") == "VERSION = 1\n"
        assert (root / "extra.py").exists()
        print("restore: tracked file is back, new file is still there")
        print("clean preview:", git("clean", "-nd"))

        # 2. Park everything, including untracked files
        git("stash", "push", "-u", "-q", "-m", "agent attempt")
        assert not (root / "extra.py").exists()
        assert read(".env") == "KEY=changed\n"
        print("stash -u: new file parked, ignored .env untouched")
        git("stash", "pop", "-q")
        assert (root / "extra.py").exists()

        # 3. A bad commit, undone by a new commit
        write("app.py", "VERSION = 2\n")
        git("add", "-A")
        git("commit", "-qm", "agent change")
        bad = git("rev-parse", "HEAD")
        git("revert", "--no-edit", bad)
        assert read("app.py") == "VERSION = 1\n"
        assert not (root / "extra.py").exists()
        assert git("rev-list", "--count", "HEAD") == "3"
        print("revert: content undone, history now has 3 commits")

        # 4. reset --hard, then find the lost commit again
        tip = git("rev-parse", "HEAD")
        git("reset", "-q", "--hard", start)
        assert git("rev-parse", "HEAD@{1}") == tip
        git("branch", "rescue", "HEAD@{1}")
        assert git("rev-parse", "rescue") == tip
        print("reflog: the dropped commit is saved on branch 'rescue'")
        assert read(".env") == "KEY=changed\n"
        print("ignored .env was never restored by any step")
    finally:
        shutil.rmtree(root, ignore_errors=True)

demo()
```

Запустите `python3 undo_demo.py`. Успешный запуск выводит:

```text
restore: tracked file is back, new file is still there
clean preview: Would remove extra.py
stash -u: new file parked, ignored .env untouched
revert: content undone, history now has 3 commits
reflog: the dropped commit is saved on branch 'rescue'
ignored .env was never restored by any step
```

Посмотрите на последнюю строку. Скрипт изменил `.env`, и ни один шаг не вернул прежнее значение, потому что у Git его никогда не было. Если файл настроек важен, перед рискованной сессией скопируйте его куда-нибудь вне проекта.

## Что контрольная точка Git не покрывает

- Игнорируемые файлы, например `.env` или локальные базы данных из `.gitignore`.
- Всё за пределами папки репозитория, включая глобальную конфигурацию.
- Последствия команд: изменения в базе, отправленные письма, выпущенные релизы, установленные пакеты.
- Уже отправленные коммиты, которые другие могли получить.
- Утёкший секрет. Удаление файла не делает ключ снова безопасным; отзовите его.

От этого защищаются заранее. Ограничьте то, что инструменту разрешено запускать, и не подпускайте его к настоящим учётным данным. Текст, который читает инструмент, тоже может пытаться им управлять, об этом — статья про [prompt injection](@guide:prompt-injection). Общие привычки — в статье о [безопасном использовании ИИ](@guide:safety).

## Для тех, кто хочет глубже: встроенные контрольные точки и правила проекта

Некоторые инструменты ведут собственные точки восстановления. На [странице о checkpointing](https://code.claude.com/docs/en/checkpointing) Claude Code сказано, что `/rewind` восстанавливает файлы, изменённые его инструментами редактирования. Файл, изменённый только командами оболочки, не отслеживается, и на странице сказано, что контрольные точки не заменяют контроль версий. У других инструментов всё иначе, поэтому читайте их документацию, прежде чем рассчитывать на кнопку отмены.

Свои правила для Git можно записать там, где инструмент их читает, например: «не делай commit и push без вопроса». [Руководство по настройке CLAUDE.md](@guide:claude-md-project-setup) показывает это для одного инструмента. Инструкция — не замок, так что всё равно проверяйте потом `git log`. [Шпаргалка по Claude Code](@res:claude-code) перечисляет команды сессии рядом с привычками работы с Git.

## Частые вопросы

### Нужен ли для этого GitHub?

Нет. Все команды здесь работают в локальном репозитории, созданном через `git init`. Удалённый репозиторий добавляет копию в другом месте, что выручит при поломке диска, но в ней есть только то, что вы отправили.

### Чем отличаются restore, revert и reset?

`restore` меняет содержимое файлов. `revert` добавляет новый коммит, отменяющий прежний. `reset` перемещает указатель ветки, а с `--hard` ещё и перезаписывает ваши файлы.

### Стоит ли позволять ИИ-инструменту выполнять команды Git?

Читающие команды вроде `git status` и `git diff` малорискованны. Подумайте, прежде чем разрешать `commit`, и будьте строги с `push`, `reset` и `clean`, потому что их последствия отменить труднее или невозможно.

### Можно ли отменить изменения, если я забыл про контрольную точку?

Отчасти. Отслеживаемые файлы можно вернуть к последнему коммиту, но это отбросит и вашу незакоммиченную работу в них. Сначала выполните `git stash push -u`, чтобы ничего не потерять, а затем достаньте нужное.
