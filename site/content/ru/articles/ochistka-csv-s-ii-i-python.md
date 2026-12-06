---
id: clean-csv
title: Как очистить грязный CSV с помощью ИИ и Python
description: Пусть ИИ предлагает правила очистки, а Python их применяет. Рабочий скрипт на стандартной библиотеке показывает отклонённые строки и считает каждую запись.
order: 223
category: workflows
tags: CSV|очистка данных|Python
tagkeys: csv|data-cleaning|python
flow: Скопируйте исходный файл>Возьмите безопасную выборку>ИИ предлагает правила>Python применяет их>Сверьте количества
glance: ИИ делает=предлагает правила|Python делает=применяет их каждый раз одинаково|Никогда=не удаляет и не угадывает молча
anchors: очистить грязный CSV|очистка CSV на Python|очистка данных с ИИ|скрипт очистки CSV
sources: Python: модуль csv|https://docs.python.org/3/library/csv.html;;RFC 4180: формат CSV|https://www.rfc-editor.org/rfc/rfc4180;;Python: кодек utf-8-sig|https://docs.python.org/3/library/codecs.html#module-encodings.utf_8_sig;;OWASP: CSV-инъекция|https://community.owasp.org/attacks/CSV_Injection;;Python: unicodedata|https://docs.python.org/3/library/unicodedata.html
related: ai-for-excel, structured-output, faq-chatbot, prompts, safety
level: Средний
value: Проверенный очиститель на стандартной библиотеке с явными правилами для дат и десятичных знаков, отчётом об отклонённых строках, сверкой записей и защитой от формул в таблицах.
format: mini-project
opening: answer-first
date: 2027-02-16
publish_at: 2027-02-16T05:00
verified: 2026-12-05
code_test: run
approved: 2026-12-05 owner standing rule 2026-12-04: web articles publish when QA passes; translation reviewed by a separate AI agent (owner decision 2026-12-05 relayed by coordinating session: no native review)
---

Чтобы очистить грязный CSV с помощью ИИ и Python, не вставляйте весь файл в чат-бот с просьбой вернуть чистую копию. Покажите ему названия столбцов и несколько обезличенных строк, попросите **предложить правила**, проверьте эти правила сами и дайте скрипту их применить. Скрипт обрабатывает строку 5000 точно так же, как строку 5, сохраняет каждую отклонённую запись с причиной и может быть запущен снова в следующем месяце. В этом мини-проекте вы напишете такой скрипт, используя только стандартную библиотеку.

## Грязный файл и цель

Пример — небольшая выгрузка заказов с обычными проблемами:

- метка порядка байтов в начале и точки с запятой вместо запятых;
- два стиля дат и одна дата, которой не существует;
- лишние пробелы в именах;
- одна и та же категория, записанная двумя способами, плюс неизвестная;
- один и тот же заказ, введённый дважды, короткая строка и ячейка, начинающаяся с `=`.

Цель — не файл без проблем. Это чистый файл **плюс** список того, что очистить не удалось, причём хорошие + отклонённые + дубликаты равны числу входных записей. Пустые строки игнорируются.

## Шаг 1: защитите оригинал

Держите исходный файл только для чтения и записывайте результаты в новый файл. Если в данных есть имена, адреса почты или сведения об аккаунтах, замените их выдуманными значениями, прежде чем что-либо показывать онлайн-ассистенту, и соблюдайте правила работодателя. См. [безопасное использование ИИ](@guide:safety) и [чек-лист безопасного использования](@res:safety).

## Шаг 2: просите у ИИ правила, а не данные

```text
Вот названия столбцов и 8 выдуманных строк из CSV-выгрузки.
Перечисли все проблемы качества данных, которые видишь.
Для каждой предложи правило: что изменить, что отклонить и что ты не можешь решить.
Не переписывай строки. Если не уверен, спроси меня о порядке даты и десятичном знаке.
```

Последнее предложение важно. `05/12/2026` — это 5 декабря по одной традиции и 12 мая по другой, и ничто в самом значении не говорит, по какой. `1.250` может означать тысячу двести пятьдесят или одну целую с четвертью. Это факты о системе, которая выгрузила файл; выясните их и не позволяйте никому гадать. То же с категориями: ассистент может предположить, что два написания — это одна группа, а решаете вы. Здесь помогут [хорошие промпты](@guide:prompts), а если хотите получить правила в виде данных, см. [надёжный JSON от LLM](@guide:structured-output).

| Решение | Кто принимает | Где хранится |
| --- | --- | --- |
| Порядок даты, десятичный знак | Вы, исходя из системы-источника | `RULES` |
| Какие написания — одна категория | ИИ предлагает, вы утверждаете | `RULES` |
| Что считать дубликатом | Вы | в скрипте |
| Применение правил | Python | в скрипте |

## Шаг 3: примените правила на Python

Скрипту нужен Python 3.9 или новее. Он не использует ни сеть, ни ключи.

```python
import csv, io, re, unicodedata
from datetime import datetime
from decimal import Decimal

def tidy(value):
    return " ".join(unicodedata.normalize("NFC", value).split())

def read_rows(data, delimiter=None):
    text = data.decode("utf-8-sig")  # fails loudly if the file is not UTF-8
    if delimiter is None:
        first = text.split("\n", 1)[0]
        delimiter = max(",;\t", key=first.count)
    reader = csv.reader(io.StringIO(text, newline=""), delimiter=delimiter, strict=True)
    rows = [row for row in reader if any(cell.strip() for cell in row)]
    if not rows:
        raise ValueError("file is empty")
    header = [tidy(h).lower().replace(" ", "_") for h in rows[0]]
    if "" in header or len(set(header)) != len(header):
        raise ValueError(f"empty or repeated column name: {header}")
    return header, rows[1:]

def parse_date(value, formats):
    for fmt in formats:
        try:
            return datetime.strptime(value, fmt).date().isoformat()
        except ValueError:
            pass
    raise ValueError("unknown date")

def parse_amount(value, decimal_mark):
    group = "," if decimal_mark == "." else "."
    g, d = re.escape(group), re.escape(decimal_mark)
    if not re.fullmatch(rf"-?([1-9][0-9]{{0,2}}({g}[0-9]{{3}})+|[0-9]+)({d}[0-9]+)?", value):
        raise ValueError("unknown amount")
    return format(Decimal(value.replace(group, "").replace(decimal_mark, ".")), "f")

def clean(data, rules, delimiter=None):
    header, rows = read_rows(data, delimiter)
    missing = {rules["date"], rules["amount"], rules["category"]} - set(header)
    if missing:
        raise ValueError(f"missing columns: {sorted(missing)}")
    categories = {tidy(k).casefold(): v for k, v in rules["categories"].items()}
    good, rejected, seen, duplicates = [], [], set(), 0
    for number, row in enumerate(rows, 2):  # record number; the header is 1
        if len(row) != len(header):
            rejected.append((number, "wrong number of fields", row))
            continue
        record = {key: tidy(value) for key, value in zip(header, row)}
        try:
            record[rules["date"]] = parse_date(record[rules["date"]], rules["date_formats"])
            record[rules["amount"]] = parse_amount(record[rules["amount"]], rules["decimal_mark"])
            name = record[rules["category"]].casefold()
            record[rules["category"]] = categories[name]
        except KeyError:
            rejected.append((number, "unknown category", row))
            continue
        except ValueError as error:
            rejected.append((number, str(error), row))
            continue
        key = tuple(record.values())
        if key in seen:
            duplicates += 1
            continue
        seen.add(key)
        good.append(record)
    return header, good, rejected, duplicates

def safe_cell(value):
    """Mark text that a spreadsheet could run as a formula. Plain negative numbers stay."""
    if value.startswith(("=", "+", "-", "@", "\t", "\r", "\n", "＝", "＋", "－", "＠")):
        if not re.fullmatch(r"-[0-9]+(\.[0-9]+)?", value):
            return "'" + value
    return value

def to_csv(header, records):
    out = io.StringIO(newline="")
    writer = csv.writer(out)
    writer.writerow([safe_cell(h) for h in header])
    for record in records:
        writer.writerow([safe_cell(record[h]) for h in header])
    return out.getvalue()

RAW = ("\ufeffOrder Date;Customer;Category;Amount\r\n"
       "05/12/2026;  Ana   Silva ;Office;1.250,50\r\n"
       "2026-12-05;Ana Silva;office supplies;1250,50\r\n"
       "31/02/2026;Bo;office;10,00\r\n"
       "06/12/2026;=SUM(A1:A9);Travel;-20,00\r\n"
       "07/12/2026;Chi;gadgets;5,00\r\n"
       "08/12/2026;Dee;travel\r\n").encode("utf-8")

RULES = {
    "date": "order_date", "amount": "amount", "category": "category",
    "date_formats": ["%d/%m/%Y", "%Y-%m-%d"],
    "decimal_mark": ",",
    "categories": {"office": "Office", "office supplies": "Office", "travel": "Travel"},
}

header, good, rejected, duplicates = clean(RAW, RULES)
print(to_csv(header, good).replace("\r\n", "\n"), end="")
for number, reason, row in rejected:
    print("rejected record", number, reason)
print("duplicates removed:", duplicates)
assert len(good) + len(rejected) + duplicates == len(read_rows(RAW)[1])
assert (len(good), len(rejected), duplicates) == (2, 3, 1)

```

Сохраните его как `clean_csv.py` и запустите `python3 clean_csv.py`. Вывод запуска 2026-12-05:

```text
order_date,customer,category,amount
2026-12-05,Ana Silva,Office,1250.50
2026-12-06,'=SUM(A1:A9),Travel,-20.00
rejected record 4 unknown date
rejected record 6 unknown category
rejected record 7 wrong number of fields
duplicates removed: 1
```

На входе было шесть записей: две вышли чистыми, три отклонены и одна оказалась дубликатом. При нумерации учитываются только непустые записи, а заголовок имеет номер 1; номер записи может отличаться от номера строки в редакторе, если есть пустые строки или переносы строк внутри поля.

## Шаг 4: почему скрипт ведёт себя так

**Чтение.** В [документации csv](https://docs.python.org/3/library/csv.html) Python сказано открывать файлы с `newline=''`, чтобы переносы строк внутри полей в кавычках читались правильно; скрипт делает то же самое с помощью `io.StringIO`. [Кодек `utf-8-sig`](https://docs.python.org/3/library/codecs.html#module-encodings.utf_8_sig) убирает начальную метку порядка байтов, которая иначе прилипла бы к названию первого столбца. Файл в другой кодировке вызовет ошибку; выясните настоящую кодировку и измените эту строку.

**Разделитель.** Скрипт считает запятые, точки с запятой и табуляции в первой строке. Это простая догадка, которая не сработает, если в заголовке есть другие из этих символов, поэтому передавайте `delimiter=`, когда знаете его. В стандартной библиотеке есть и `csv.Sniffer`, но он сам по себе эвристика.

**Структура.** [RFC 4180](https://www.rfc-editor.org/rfc/rfc4180), информационное описание, а не стандарт, говорит, что в каждой строке должно быть одинаковое число полей и что пробелы являются частью поля. Реальные файлы различаются. Скрипт отклоняет запись с неверным числом полей, а не дополняет её, потому что пропущенное значение может быть в середине. `strict=True` заставляет неправильно закавыченный ввод вызывать ошибку.

**Значения.** Текст нормализуется в NFC, как описано на [странице unicodedata](https://docs.python.org/3/library/unicodedata.html), а последовательности пробельных символов, включая переносы строк внутри поля, превращаются в один пробел. Измените `tidy`, если у вас есть заметки, где переносы важны. Суммы используют `Decimal` и строгий шаблон, поэтому `1,2,3` отклоняется, а не читается как 123, и так же отклоняется `0.500`, когда точка — разделитель тысяч. Значение вроде `1.250` всё равно подчиняется вашей настройке `decimal_mark`, так что она должна быть верной.

**Дубликаты.** Строки считаются дубликатами, только когда совпадают все очищенные столбцы. Две настоящие покупки с одинаковыми значениями тоже объединятся, поэтому по возможности включайте в выгрузку номер заказа.

**Формулы.** Ячейка вроде `=SUM(A1:A9)` может быть выполнена табличной программой. [Страница OWASP о CSV-инъекциях](https://community.owasp.org/attacks/CSV_Injection) перечисляет опасные первые символы. Скрипт добавляет в начало апостроф, но OWASP предупреждает, что Excel может снять такую защиту после сохранения и повторного открытия и что ни один способ не подходит всем программам. Считайте файлы от незнакомцев недоверенными.

## Шаг 5: запустите на своём файле

Замените пример `RAW` на `open("orders.csv", "rb").read()`, отредактируйте `RULES`, удалите последний `assert`, который подходит только к количествам примера, и запишите результат:

```text
with open("orders_clean.csv", "w", newline="", encoding="utf-8-sig") as f:
    f.write(to_csv(header, good))
```

Затем сверьте. Посчитайте записи, сравните итоговую сумму, известную вам из системы-источника, и откройте десять случайных чистых строк рядом с оригиналами. Прочитайте каждую отклонённую запись. Если у многих одна причина, не хватает правила; добавьте его и прогоните весь файл заново. Не правьте вывод вручную.

## Для тех, кто хочет глубже

Эта версия держит весь файл в памяти, что нормально для скромных выгрузок. Для больших читайте и пишите запись за записью и храните только множество ключей для поиска дубликатов. Библиотеки вроде pandas дают больше инструментов ценой зависимости и угадывания типов, которое нужно контролировать.

Храните правила и небольшой тестовый файл рядом со скриптом. Когда появляется новый вид беспорядка, сначала добавьте строку в тестовый файл, потом меняйте правило. Если работа идёт в таблице и проблема в формуле, а не в импорте, воспользуйтесь нашим руководством [ИИ для Excel](@guide:ai-for-excel). Правила, предложенные ИИ, могут быть уверенно неверными, как и другие [галлюцинации](@guide:hallucination); [чек-лист проверки фактов](@res:hallucination) — полезная привычка.

## Частые вопросы

### Можно ли просто загрузить CSV в ИИ-инструмент и попросить очистить?

Для крошечного неконфиденциального файла можно попробовать, но проверить придётся каждую строку. Скрипт делает изменения проверяемыми и повторяемыми.

### Почему не удалять плохие строки автоматически?

Отклонённая строка может быть настоящим заказом с опечаткой. Сохраняйте её с причиной, чтобы кто-то мог исправить данные в источнике.

### Как очистить даты в смешанных форматах?

Перечислите по порядку форматы, которые, как вы знаете, выдаёт источник. Никогда не добавляйте для одного шаблона и «сначала день», и «сначала месяц»: неоднозначные значения прочитает тот, что стоит первым.

### Меняет ли скрипт мой исходный файл?

Нет. Пример читает байты из строки, а файловая версия только читает входные данные. Записывайте под другим именем файла.
