---
id: ai-translation
title: Перевод документов с ИИ без разнобоя в терминах
description: Сначала зафиксируйте глоссарий, переводите по разделам вместе с ним, затем проверьте термины и числа кодом. С офлайн-скриптом проверки.
order: 222
category: workflows
tags: перевод с ИИ|глоссарий|документы
tagkeys: ai-translation|glossary|documents
flow: Извлечь текст>Согласовать глоссарий>Переводить по разделам>Проверить кодом>Проверка человеком
glance: Главный инструмент=утверждённый глоссарий|Проверять=термины, числа, плейсхолдеры|По-прежнему нужен=читатель, знающий язык перевода
anchors: перевод документов с ИИ|глоссарий для перевода ИИ|единая терминология в переводе|ИИ-перевод документов
sources: DeepL API: глоссарии|https://developers.deepl.com/api-reference/multilingual-glossaries;;Google Cloud Translation: глоссарии|https://docs.cloud.google.com/translate/docs/advanced/glossary;;Claude: лучшие практики промптинга|https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices;;Python: unicodedata|https://docs.python.org/3/library/unicodedata.html
related: prompts, ai-summarize-documents, hallucination, safety
level: Начинающий
value: Порядок работы, начинающийся с глоссария, и проверенный скрипт на стандартной библиотеке, который обрабатывает пересекающиеся термины и сообщает о пропущенных терминах, изменённых числах и потерянных плейсхолдерах.
format: mistakes
opening: mistake
date: 2027-02-15
publish_at: 2027-02-15T05:00
verified: 2026-12-05
code_test: run
approved: 2026-12-05 owner standing rule 2026-12-04: web articles publish when QA passes; translation reviewed by a separate AI agent (owner decision 2026-12-05 relayed by coordinating session: no native review)
---

Самая частая ошибка — вставить длинный документ в окно чата и попросить перевести без списка слов. Чтобы **переводить документы с ИИ** и сохранить единую терминологию, сделайте четыре вещи: согласуйте глоссарий до начала, отправляйте соответствующий глоссарий с каждым разделом, проверяйте результат кодом на термины и числа и дайте его прочитать тому, кто знает язык перевода. Глоссарий — это то, что пропускают, и именно он не даёт одной функции продукта появиться под тремя названиями.

## Ошибка 1: начинать без глоссария

Модель каждый раз выбирает разумное слово. Разумное — не значит одинаковое, особенно когда документ переводится несколькими запросами. Выпишите термины, которые не должны меняться:

- названия продуктов, функций и меню, включая те, что остаются на языке оригинала;
- должности и роли, например «owner» в отличие от «administrator»;
- юридические, медицинские или технические слова с принятым в вашей организации соответствием;
- многозначные слова с нужным вам значением.

Достаточно двух столбцов: исходный термин и термин перевода. Храните файл в CSV, чтобы его читали и люди, и программы. Можно попросить модель предложить термины-кандидаты из исходника, но каждую строку должен утверждать человек, знающий область. Неверная запись в глоссарии будет добросовестно повторена везде.

| Исходный термин | Утверждённый французский | Примечание |
| --- | --- | --- |
| workspace | espace de travail | Общее пространство, а не письменный стол |
| billing account | compte de facturation | Не сокращать до «compte» |
| workspace owner | propriétaire de l'espace de travail | Роль с дополнительными правами |

## Ошибка 2: один огромный запрос или отдельные предложения

Огромный запрос трудно проверять, и он может упереться в лимит вывода; см. [что такое токены](@guide:tokens) и [как работает контекстное окно](@guide:context). Отдельные предложения теряют контекст, который определяет, что значат «it» или «charge». Делите по заголовкам или разделам, сохраняйте разбиение на абзацы и нумеруйте файлы.

Промпт, который можно приспособить:

```text
<glossary>
workspace => espace de travail
billing account => compte de facturation
</glossary>
<document>
[один раздел исходного текста]
</document>
Переведи документ на французский для бизнес-клиентов.
Для каждого исходного термина используй вариант из глоссария, меняя только грамматику, например согласование.
Сохраняй по смыслу без изменений разбиение на абзацы, числа, даты и текст в {фигурных скобках}.
Если предложение двусмысленно или термина нет в глоссарии, перечисли это после перевода.
```

[Руководство Anthropic по промптам](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices) советует отделять инструкции от входных данных тегами в стиле XML, помещать длинные документы ближе к началу и объяснять причину инструкции. Подробнее — в статье о том, [как писать более ясные промпты](@guide:prompts). Если вы вызываете модель через API, вынесите постоянные правила в [системный промпт](@guide:system-prompts).

## Ошибка 3: считать, что глоссарий инструмента работает так, как вы думаете

У специализированных сервисов перевода есть функции глоссариев, и их правила стоит прочитать заранее. Эти пункты были на официальных страницах 2026-12-05.

| Сервис | Что сказано на его странице |
| --- | --- |
| [DeepL API](https://developers.deepl.com/api-reference/multilingual-glossaries) | Глоссарий содержит словари, по одному на языковую пару, и выбирается через `glossary_id`. Перевод документа с глоссарием требует `source_lang`. Максимальный размер 10 МиБ; тайский для глоссариев не поддерживается. |
| [Google Cloud Translation](https://docs.cloud.google.com/translate/docs/advanced/glossary) | Сопоставление по умолчанию учитывает регистр, это можно отключить. Однонаправленный глоссарий CSV или TSV имеет два столбца без строки заголовков. Термины длиннее 1024 байт игнорируются, как и некоторые стоп-слова. |

Это API для разработчиков. Пользовательское приложение или сайт той же компании может предлагать другие функции, поэтому смотрите страницу справки того продукта, которым реально пользуетесь. Тарифы, цены и поддерживаемые языки меняются.

## Ошибка 4: проверять только чтением

Гладкий перевод всё равно может потерять предложение, превратить 30 дней в 60 или перепутать название роли. Скрипт не оценит стиль, но сравнит то, что поддаётся подсчёту. Приведённому ниже нужен только Python 3.9 или новее, без сети и ключей. Он:

1. загружает глоссарий из двух столбцов и отклоняет дубликаты и пустые ячейки;
2. сначала считает более длинные термины, чтобы «workspace» внутри «workspace owner» не засчитывался дважды;
3. сравнивает числа и `{placeholders}`;
4. проверяет абзац за абзацем, предварительно убедившись, что число абзацев совпадает.

Сначала текст нормализуется, потому что буква с диакритикой может храниться как один символ или как буква плюс знак; [страница Python о unicodedata](https://docs.python.org/3/library/unicodedata.html) объясняет используемую здесь форму NFC.

```python
import csv, io, re, unicodedata
from collections import Counter

def norm(text):
    return unicodedata.normalize("NFC", text).casefold()

def load_glossary(csv_text):
    terms = {}
    for row in csv.reader(io.StringIO(csv_text.lstrip("\ufeff")), strict=True):
        if not row:
            continue
        if len(row) != 2 or not row[0].strip() or not row[1].strip():
            raise ValueError(f"bad glossary row: {row}")
        source, target = norm(row[0].strip()), row[1].strip()
        if source in terms:
            raise ValueError(f"term listed twice: {row[0]}")
        terms[source] = target
    return terms

def find(term, text):
    pattern = r"(?<!\w)" + re.escape(norm(term)) + r"(?!\w)"
    return [m.span() for m in re.finditer(pattern, text)]

def count_terms(terms, text):
    """Count longest terms first, so a short term inside a long one is not counted again."""
    text, counts = norm(text), {}
    for term in sorted(terms, key=lambda t: len(norm(t)), reverse=True):
        spans = find(term, text)
        counts[term] = len(spans)
        for start, end in reversed(spans):
            text = text[:start] + "|" * (end - start) + text[end:]
    return counts

def numbers(text):
    return Counter(re.sub(r"[.,]", "", n) for n in re.findall(r"[0-9]+(?:[.,][0-9]+)*", text))

def check(glossary, source, target):
    problems = []
    if not target.strip():
        return ["empty translation"]
    wanted = count_terms(glossary, source)
    found = count_terms({norm(v) for v in glossary.values()}, target)
    need = Counter()
    for term, n in wanted.items():
        need[norm(glossary[term])] += n
    for translated, n in need.items():
        if found[translated] < n:
            problems.append(f"term '{translated}': expected {n}, found {found[translated]}")
    if numbers(source) != numbers(target):
        problems.append("numbers differ")
    if Counter(re.findall(r"\{[^{}]*\}", source)) != Counter(re.findall(r"\{[^{}]*\}", target)):
        problems.append("placeholders differ")
    return problems

def check_document(glossary, source_doc, target_doc):
    split = lambda doc: [p.strip() for p in re.split(r"\n\s*\n", doc) if p.strip()]
    source, target = split(source_doc), split(target_doc)
    if not source:
        return ["empty source"]
    if len(source) != len(target):
        return [f"paragraph count: source {len(source)}, translation {len(target)}"]
    return [f"paragraph {i}: {p}" for i, (s, t) in enumerate(zip(source, target), 1) for p in check(glossary, s, t)]

GLOSSARY = """workspace,espace de travail
billing account,compte de facturation
workspace owner,propriétaire de l'espace de travail"""
SOURCE = """Each workspace has one billing account.

The workspace owner can export {count} invoices within 30 days."""
GOOD = """Chaque espace de travail dispose d'un compte de facturation.

Le propriétaire de l'espace de travail peut exporter {count} factures sous 30 jours."""
BAD = """Chaque espace de travail dispose d'un compte client.

L'administrateur peut exporter {count} factures sous 60 jours."""

terms = load_glossary(GLOSSARY)
print("good:", check_document(terms, SOURCE, GOOD))
for line in check_document(terms, SOURCE, BAD):
    print("bad:", line)
assert check_document(terms, SOURCE, GOOD) == []
assert len(check_document(terms, SOURCE, BAD)) == 3

```

Сохраните его как `check_terms.py` и запустите `python3 check_terms.py`. Вывод запуска от 2026-12-05:

```text
good: []
bad: paragraph 1: term 'compte de facturation': expected 1, found 0
bad: paragraph 2: term 'propriétaire de l'espace de travail': expected 1, found 0
bad: paragraph 2: numbers differ
```

Чтобы применить к своим файлам, замените три строки примера содержимым вашего глоссария, исходного раздела и переведённого раздела и удалите две строки `assert`, которые проверяют только образец.

### Чего скрипт не ловит

Он сравнивает точные словоформы. Множественное число, падежные окончания и другие формы будут отмечены как отсутствующие, даже если они верны, поэтому перечислите ожидаемые формы или считайте отчёт списком на проверку. Он не работает с языками, где слова не разделяются пробелами, — японским, китайским, тайским. При сравнении чисел точки и запятые игнорируются, чтобы 1,000.5 и 1.000,5 совпадали, но из-за этого 1.5 и 15 тоже выглядят одинаково. Числа прописью, пересчитанные единицы и переформатированные даты требуют человека.

## Ошибка 5: пропускать проверку человеком и вопрос о конфиденциальности

Попросите проверяющего смотреть туда, где ошибки обходятся дороже всего: отрицания, суммы, сроки, обязательства («may» против «must»), имена и заголовки. Обратный перевод моделью может выявить потерянное «не», но гладко читающийся обратный перевод не доказывает, что перевод верен. Модели могут также добавлять содержимое или сглаживать его — это проблема, описанная в статье о [галлюцинациях ИИ](@guide:hallucination). Для этого прохода подойдёт наш [чек-лист проверки фактов](@res:hallucination).

Прежде чем что-то загружать, спросите себя, может ли документ покидать вашу организацию. Договорам, кадровым делам и сведениям о пациентах это часто запрещено. См. [безопасное использование ИИ](@guide:safety) и держите под рукой [чек-лист безопасного использования](@res:safety).

Если исходник — скан, [превратите изображение в текст](@guide:ocr-text) и сначала вычитайте этот текст. Если вам нужна только суть, а не перевод, [краткое изложение документа](@guide:ai-summarize-documents) — другая, меньшая задача.

## Для тех, кто хочет глубже: единообразие между версиями

Обращайтесь с глоссарием как с исходным кодом. Присвойте ему версию, фиксируйте, кто утвердил каждое изменение, и записывайте, какая версия использовалась для каждого переведённого файла. Когда исходный документ пересматривается, переводите только изменённые разделы, но прогоняйте проверку по всему документу, чтобы старые разделы сравнивались с новым глоссарием.

Для множества файлов отправляйте только те строки глоссария, исходный термин которых встречается в текущем разделе. Так запросы остаются короткими, а проверяющему проще видеть, какие правила действовали. Держите утверждённую пару переводов для нескольких трудных абзацев и прогоняйте их заново при смене модели или промпта, как описано в статье о [тестировании ответов ИИ](@guide:llm-eval).

Когда этого подхода недостаточно: у заверенных, присяжных и регулируемых переводов свои требования, и черновик ИИ сам по себе им не отвечает. Спросите принимающую организацию, что она принимает.

## Частые вопросы

### Может ли ИИ перевести весь PDF и сохранить вёрстку?

Некоторые сервисы переводят файлы документов напрямую, но результат зависит от формата и продукта. Прежде чем полагаться на это, проверьте несколько страниц с таблицами, сносками и колонтитулами и сверьте числа с оригиналом.

### Каким большим должен быть глоссарий?

Начните с терминов, разнобой в которых вызвал бы настоящую путаницу. Короткий утверждённый и поддерживаемый список полезнее длинного, который никто не проверял.

### Почему модель игнорирует термин из глоссария?

Глоссарий может теряться в длинном промпте, термин может стоять в другой грамматической форме или две записи могут противоречить друг другу. Отправляйте меньше записей, но только подходящих, укажите, что они обязательны, и проверяйте результат кодом.

### Что лучше: обычный чат-бот или сервис перевода?

Это зависит от языковой пары и текста. Переведите одну и ту же показательную страницу обоими, а затем пусть читатель, знающий язык перевода, сравнит их, не зная, где чей.
