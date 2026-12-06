---
id: clean-csv
title: Clean a Messy CSV With AI and Python
description: Let AI propose the cleaning rules and let Python apply them. A runnable stdlib script that keeps rejected rows visible and counts every record.
order: 223
category: workflows
tags: CSV|data cleaning|Python
tagkeys: csv|data-cleaning|python
flow: Copy the raw file>Sample safely>AI proposes rules>Python applies them>Reconcile counts
glance: AI does=propose rules|Python does=apply them the same way every time|Never=silently drop or guess
anchors: clean messy CSV|clean CSV with Python|AI data cleaning|CSV cleaning script
sources: Python: csv module|https://docs.python.org/3/library/csv.html;;RFC 4180: CSV format|https://www.rfc-editor.org/rfc/rfc4180;;Python: utf-8-sig codec|https://docs.python.org/3/library/codecs.html#module-encodings.utf_8_sig;;OWASP: CSV injection|https://community.owasp.org/attacks/CSV_Injection;;Python: unicodedata|https://docs.python.org/3/library/unicodedata.html
related: ai-for-excel, structured-output, faq-chatbot, prompts, safety
level: Intermediate
value: A tested stdlib cleaner with explicit date and decimal rules, a rejected-row report, record reconciliation and spreadsheet formula protection.
format: mini-project
opening: answer-first
date: 2027-02-16
publish_at: 2027-02-16T14:00
verified: 2026-12-05
code_test: run
approved: 2026-12-05 owner standing rule 2026-12-04: web articles publish when QA passes; reviewed, scheduled on request
---

To clean a messy CSV with AI and Python, do not paste the whole file into a chatbot and ask for a clean copy. Show it the column names and a few anonymised rows, ask it to **propose rules**, check those rules yourself, and let a script apply them. The script treats row 5,000 exactly like row 5, keeps every rejected record with a reason, and can be run again next month. In this mini-project you build that script with the standard library only.

## The messy file and the goal

The sample is a small order export with the usual problems:

- a byte order mark at the start and semicolons instead of commas;
- two date styles, and one date that does not exist;
- extra spaces in names;
- the same category spelled two ways, plus an unknown one;
- the same order entered twice, a short row, and a cell that begins with `=`.

The goal is not a file with no problems. It is a clean file **plus** a list of what could not be cleaned, where good + rejected + duplicates equals the number of input records. Blank lines are ignored.

## Step 1: protect the original

Keep the raw file read-only and write results to a new file. If the data holds names, emails or account details, replace them with invented values before showing anything to an online assistant, and follow your employer's rules. See [using AI safely](@guide:safety) and the [safe use checklist](@res:safety).

## Step 2: ask the AI for rules, not for data

```text
Here are the column names and 8 invented rows from a CSV export.
List every data quality problem you see.
For each one, propose a rule: what to change, what to reject, and what you cannot decide.
Do not rewrite the rows. Ask me about date order and the decimal mark if unsure.
```

The last sentence matters. `05/12/2026` is 5 December in one convention and May 12 in another, and nothing in that single value says which. `1.250` may be one thousand two hundred and fifty, or one and a quarter. Those are facts about the system that exported the file; find out, do not let anyone guess. The same applies to categories: the assistant can suggest that two spellings are one group, and you decide. [Better prompts](@guide:prompts) help here, and if you want the rules back as data, see [reliable JSON from an LLM](@guide:structured-output).

| Decision | Who makes it | Where it lives |
| --- | --- | --- |
| Date order, decimal mark | You, from the source system | `RULES` |
| Which spellings are one category | AI suggests, you approve | `RULES` |
| What counts as a duplicate | You | the script |
| Applying the rules | Python | the script |

## Step 3: apply the rules in Python

The script needs Python 3.9 or later. It uses no network and no key.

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

Save it as `clean_csv.py` and run `python3 clean_csv.py`. Output from the run on 2026-12-05:

```text
order_date,customer,category,amount
2026-12-05,Ana Silva,Office,1250.50
2026-12-06,'=SUM(A1:A9),Travel,-20.00
rejected record 4 unknown date
rejected record 6 unknown category
rejected record 7 wrong number of fields
duplicates removed: 1
```

Six records went in: two came out clean, three were rejected and one was a duplicate. The record number counts non-blank records, with the header as 1; it can differ from the line number in an editor if there are blank lines or line breaks inside a field.

## Step 4: why the script behaves this way

**Reading.** Python's [csv documentation](https://docs.python.org/3/library/csv.html) says to open files with `newline=''` so that line breaks inside quoted fields are read correctly; the script does the equivalent with `io.StringIO`. The [`utf-8-sig` codec](https://docs.python.org/3/library/codecs.html#module-encodings.utf_8_sig) removes a leading byte order mark, which would otherwise stick to the first column name. A file in another encoding raises an error; find out the real encoding and change that line.

**Delimiter.** The script counts commas, semicolons and tabs in the first line. That is a simple guess that fails if a header contains the other characters, so pass `delimiter=` when you know it. The standard library also has `csv.Sniffer`, which is itself a heuristic.

**Structure.** [RFC 4180](https://www.rfc-editor.org/rfc/rfc4180), an informational description rather than a standard, says each line should have the same number of fields and that spaces are part of a field. Real files vary. The script rejects a record with the wrong count instead of padding it, because the missing value may be in the middle. `strict=True` makes badly quoted input raise an error.

**Values.** Text is normalised to NFC, as described in the [unicodedata page](https://docs.python.org/3/library/unicodedata.html), and runs of whitespace, including line breaks inside a field, become one space. Change `tidy` if you have notes where line breaks matter. Amounts use `Decimal` and a strict pattern, so `1,2,3` is rejected rather than read as 123, and so is `0.500` when the dot is the thousands separator. A value such as `1.250` still follows your `decimal_mark` setting, so that setting has to be right.

**Duplicates.** Rows are duplicates only when every cleaned column matches. Two real purchases with identical values would also be merged, so include an order ID in the export if you can.

**Formulas.** A cell such as `=SUM(A1:A9)` may be run by a spreadsheet. [OWASP's CSV injection page](https://community.owasp.org/attacks/CSV_Injection) lists the risky first characters. The script adds a leading apostrophe, but OWASP warns that Excel may remove such protection after saving and reopening, and that no single method suits every program. Treat files from strangers as untrusted.

## Step 5: run it on your own file

Replace the `RAW` sample with `open("orders.csv", "rb").read()`, edit `RULES`, delete the last `assert`, which only matches the sample's counts, and write the result:

```text
with open("orders_clean.csv", "w", newline="", encoding="utf-8-sig") as f:
    f.write(to_csv(header, good))
```

Then reconcile. Count the records, compare a total you know from the source system, and open ten random clean rows beside the originals. Read every rejected record. If many share one reason, a rule is missing; add it and run the whole file again. Do not hand-edit the output.

## Go deeper: larger files and repeat runs

This version holds the whole file in memory, which is fine for modest exports. For large ones, read and write record by record and store only a set of keys for duplicate detection. Libraries such as pandas offer more tools, at the cost of a dependency and of type guessing you need to control.

Keep the rules and a small test file next to the script. When a new kind of mess appears, add a row to the test file first, then change the rule. If the work lives in a spreadsheet and the problem is a formula rather than the import, use our guide to [AI for Excel](@guide:ai-for-excel). AI-suggested rules can be confidently wrong, as with other [hallucinations](@guide:hallucination); the [fact-check checklist](@res:hallucination) is a useful habit.

## Frequently asked questions

### Can I just upload the CSV to an AI tool and ask it to clean it?

For a tiny, non-sensitive file you can try, but you must verify every row. A script makes the changes inspectable and repeatable.

### Why not delete bad rows automatically?

A rejected row may be a real order with a typo. Keep it with its reason so someone can fix it at the source.

### How do I clean dates in mixed formats?

List the formats you know the source produces, in order. Never add both day-first and month-first for the same pattern: ambiguous values would be read by whichever comes first.

### Does the script change my original file?

No. The sample reads bytes from a string, and the file version only reads the input. Write to a different file name.
