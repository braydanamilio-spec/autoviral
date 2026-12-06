---
id: clean-csv
title: Eine unordentliche CSV mit KI und Python bereinigen
description: Lass die KI die Bereinigungsregeln vorschlagen und Python sie anwenden. Ein lauffähiges Skript mit der Standardbibliothek, das Abgelehntes sichtbar hält und jeden Datensatz zählt.
order: 223
category: workflows
tags: CSV|Datenbereinigung|Python
tagkeys: csv|data-cleaning|python
flow: Rohdatei kopieren>Sicher Stichproben ziehen>KI schlägt Regeln vor>Python wendet sie an>Anzahlen abgleichen
glance: KI macht=Regeln vorschlagen|Python macht=sie jedes Mal gleich anwenden|Niemals=still löschen oder raten
anchors: unordentliche CSV bereinigen|CSV mit Python bereinigen|KI-Datenbereinigung|Skript zur CSV-Bereinigung
sources: Python: Modul csv|https://docs.python.org/3/library/csv.html;;RFC 4180: CSV-Format|https://www.rfc-editor.org/rfc/rfc4180;;Python: Codec utf-8-sig|https://docs.python.org/3/library/codecs.html#module-encodings.utf_8_sig;;OWASP: CSV-Injection|https://community.owasp.org/attacks/CSV_Injection;;Python: unicodedata|https://docs.python.org/3/library/unicodedata.html
related: ai-for-excel, structured-output, faq-chatbot, prompts, safety
level: Fortgeschrittene
value: Ein getestetes Bereinigungsskript nur mit der Standardbibliothek, mit ausdrücklichen Datums- und Dezimalregeln, Bericht über abgelehnte Zeilen, Datensatzabgleich und Schutz vor Tabellenformeln.
format: mini-project
opening: answer-first
date: 2027-02-16
publish_at: 2027-02-16T09:00
verified: 2026-12-05
code_test: run
approved: 2026-12-05 owner standing rule 2026-12-04: web articles publish when QA passes; translation reviewed by a separate AI agent (owner decision 2026-12-05 relayed by coordinating session: no native review)
---

Um eine unordentliche CSV mit KI und Python zu bereinigen, solltest du nicht die ganze Datei in einen Chatbot kopieren und um eine saubere Kopie bitten. Zeig ihm die Spaltennamen und ein paar anonymisierte Zeilen, bitte ihn, **Regeln vorzuschlagen**, prüfe diese Regeln selbst und lass ein Skript sie anwenden. Das Skript behandelt Zeile 5.000 genau wie Zeile 5, behält jeden abgelehnten Datensatz mit Begründung und lässt sich nächsten Monat erneut ausführen. In diesem Mini-Projekt baust du dieses Skript nur mit der Standardbibliothek.

## Die unordentliche Datei und das Ziel

Das Beispiel ist ein kleiner Bestellexport mit den üblichen Problemen:

- eine Byte-Order-Mark am Anfang und Semikolons statt Kommas;
- zwei Datumsschreibweisen und ein Datum, das es nicht gibt;
- zusätzliche Leerzeichen in Namen;
- dieselbe Kategorie auf zwei Arten geschrieben, dazu eine unbekannte;
- dieselbe Bestellung zweimal erfasst, eine zu kurze Zeile und eine Zelle, die mit `=` beginnt.

Das Ziel ist keine Datei ohne Probleme. Es ist eine saubere Datei **plus** eine Liste dessen, was nicht bereinigt werden konnte, wobei gut + abgelehnt + Duplikate der Anzahl der Eingabedatensätze entspricht. Leere Zeilen werden ignoriert.

## Schritt 1: Das Original schützen

Halte die Rohdatei schreibgeschützt und schreibe die Ergebnisse in eine neue Datei. Wenn die Daten Namen, E-Mail-Adressen oder Kontodaten enthalten, ersetze sie durch erfundene Werte, bevor du einem Online-Assistenten etwas zeigst, und befolge die Regeln deines Arbeitgebers. Siehe [KI sicher nutzen](@guide:safety) und die [Checkliste zur sicheren Nutzung](@res:safety).

## Schritt 2: Die KI um Regeln bitten, nicht um Daten

```text
Hier sind die Spaltennamen und 8 erfundene Zeilen aus einem CSV-Export.
Liste jedes Problem der Datenqualität auf, das du siehst.
Schlage für jedes eine Regel vor: was geändert wird, was abgelehnt wird und was du nicht entscheiden kannst.
Schreibe die Zeilen nicht um. Frag mich nach der Datumsreihenfolge und dem Dezimalzeichen, wenn du unsicher bist.
```

Der letzte Satz ist wichtig. `05/12/2026` ist in der einen Konvention der 5. Dezember und in der anderen der 12. Mai, und nichts an diesem einzelnen Wert sagt, welche gilt. `1.250` kann eintausendzweihundertfünfzig sein oder eineinviertel. Das sind Tatsachen über das System, das die Datei exportiert hat; finde sie heraus und lass niemanden raten. Dasselbe gilt für Kategorien: Der Assistent kann vorschlagen, dass zwei Schreibweisen eine Gruppe sind, und du entscheidest. [Bessere Prompts](@guide:prompts) helfen hier, und wenn du die Regeln als Daten zurückhaben willst, sieh dir [zuverlässiges JSON von einem LLM](@guide:structured-output) an.

| Entscheidung | Wer sie trifft | Wo sie steht |
| --- | --- | --- |
| Datumsreihenfolge, Dezimalzeichen | Du, anhand des Quellsystems | `RULES` |
| Welche Schreibweisen eine Kategorie sind | KI schlägt vor, du bestätigst | `RULES` |
| Was als Duplikat gilt | Du | das Skript |
| Anwenden der Regeln | Python | das Skript |

## Schritt 3: Die Regeln in Python anwenden

Das Skript braucht Python 3.9 oder neuer. Es nutzt weder Netzwerk noch Schlüssel.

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

Speichere es als `clean_csv.py` und führe `python3 clean_csv.py` aus. Ausgabe des Laufs vom 2026-12-05:

```text
order_date,customer,category,amount
2026-12-05,Ana Silva,Office,1250.50
2026-12-06,'=SUM(A1:A9),Travel,-20.00
rejected record 4 unknown date
rejected record 6 unknown category
rejected record 7 wrong number of fields
duplicates removed: 1
```

Sechs Datensätze gingen hinein: zwei kamen sauber heraus, drei wurden abgelehnt und einer war ein Duplikat. Die Datensatznummer zählt nur nicht leere Datensätze, wobei die Kopfzeile die 1 ist; sie kann von der Zeilennummer in einem Editor abweichen, wenn es leere Zeilen oder Zeilenumbrüche innerhalb eines Felds gibt.

## Schritt 4: Warum sich das Skript so verhält

**Einlesen.** Die [csv-Dokumentation](https://docs.python.org/3/library/csv.html) von Python sagt, dass Dateien mit `newline=''` geöffnet werden sollen, damit Zeilenumbrüche in Feldern mit Anführungszeichen richtig gelesen werden; das Skript macht mit `io.StringIO` das Entsprechende. Der [Codec `utf-8-sig`](https://docs.python.org/3/library/codecs.html#module-encodings.utf_8_sig) entfernt eine führende Byte-Order-Mark, die sonst am ersten Spaltennamen hängen bliebe. Eine Datei in einer anderen Kodierung löst einen Fehler aus; finde die tatsächliche Kodierung heraus und ändere diese Zeile.

**Trennzeichen.** Das Skript zählt Kommas, Semikolons und Tabulatoren in der ersten Zeile. Das ist eine einfache Vermutung, die scheitert, wenn eine Kopfzeile die anderen Zeichen enthält, übergib also `delimiter=`, wenn du es kennst. Die Standardbibliothek hat auch `csv.Sniffer`, das selbst eine Heuristik ist.

**Struktur.** [RFC 4180](https://www.rfc-editor.org/rfc/rfc4180), eine informative Beschreibung und kein Standard, sagt, dass jede Zeile gleich viele Felder haben sollte und dass Leerzeichen Teil eines Felds sind. Echte Dateien weichen ab. Das Skript lehnt einen Datensatz mit falscher Anzahl ab, statt ihn aufzufüllen, weil der fehlende Wert in der Mitte liegen könnte. Mit `strict=True` löst falsch in Anführungszeichen gesetzte Eingabe einen Fehler aus.

**Werte.** Text wird auf NFC normalisiert, wie auf der [unicodedata-Seite](https://docs.python.org/3/library/unicodedata.html) beschrieben, und Folgen von Leerraum, einschließlich Zeilenumbrüchen in einem Feld, werden zu einem Leerzeichen. Ändere `tidy`, wenn du Notizen hast, bei denen Zeilenumbrüche wichtig sind. Beträge nutzen `Decimal` und ein strenges Muster, sodass `1,2,3` abgelehnt und nicht als 123 gelesen wird, ebenso `0.500`, wenn der Punkt das Tausendertrennzeichen ist. Ein Wert wie `1.250` folgt weiterhin deiner Einstellung `decimal_mark`, diese Einstellung muss also stimmen.

**Duplikate.** Zeilen sind nur dann Duplikate, wenn jede bereinigte Spalte übereinstimmt. Zwei echte Käufe mit identischen Werten würden ebenfalls zusammengeführt, nimm also nach Möglichkeit eine Bestell-ID in den Export auf.

**Formeln.** Eine Zelle wie `=SUM(A1:A9)` kann von einer Tabellenkalkulation ausgeführt werden. Die [OWASP-Seite zur CSV-Injection](https://community.owasp.org/attacks/CSV_Injection) listet die riskanten ersten Zeichen auf. Das Skript stellt einen Apostroph voran, aber OWASP warnt, dass Excel einen solchen Schutz nach Speichern und erneutem Öffnen entfernen kann und dass keine einzelne Methode zu jedem Programm passt. Behandle Dateien von Fremden als nicht vertrauenswürdig.

## Schritt 5: Mit deiner eigenen Datei ausführen

Ersetze das Beispiel `RAW` durch `open("orders.csv", "rb").read()`, bearbeite `RULES`, lösche das letzte `assert`, das nur zu den Anzahlen des Beispiels passt, und schreibe das Ergebnis:

```text
with open("orders_clean.csv", "w", newline="", encoding="utf-8-sig") as f:
    f.write(to_csv(header, good))
```

Dann gleiche ab. Zähle die Datensätze, vergleiche eine Summe, die du aus dem Quellsystem kennst, und öffne zehn zufällige saubere Zeilen neben den Originalen. Lies jeden abgelehnten Datensatz. Wenn viele denselben Grund haben, fehlt eine Regel; ergänze sie und lass die ganze Datei erneut laufen. Bearbeite die Ausgabe nicht von Hand.

## Zur Vertiefung

Diese Version hält die ganze Datei im Arbeitsspeicher, was für moderate Exporte in Ordnung ist. Bei großen Dateien lies und schreibe Datensatz für Datensatz und speichere nur eine Menge von Schlüsseln zur Duplikaterkennung. Bibliotheken wie pandas bieten mehr Werkzeuge, zum Preis einer Abhängigkeit und einer automatischen Typerkennung, die du kontrollieren musst.

Bewahre die Regeln und eine kleine Testdatei neben dem Skript auf. Wenn eine neue Art von Unordnung auftaucht, füge zuerst eine Zeile in die Testdatei ein und ändere dann die Regel. Wenn die Arbeit in einer Tabelle stattfindet und das Problem eine Formel statt des Imports ist, nutze unsere Anleitung zu [KI für Excel](@guide:ai-for-excel). Von KI vorgeschlagene Regeln können selbstsicher falsch sein, wie andere [Halluzinationen](@guide:hallucination); die [Faktencheck-Liste](@res:hallucination) ist eine nützliche Gewohnheit.

## Häufige Fragen

### Kann ich die CSV einfach in ein KI-Tool hochladen und um Bereinigung bitten?

Bei einer winzigen, nicht sensiblen Datei kannst du es versuchen, aber du musst jede Zeile überprüfen. Ein Skript macht die Änderungen nachvollziehbar und wiederholbar.

### Warum nicht fehlerhafte Zeilen automatisch löschen?

Eine abgelehnte Zeile kann eine echte Bestellung mit Tippfehler sein. Behalte sie mit ihrem Grund, damit jemand sie an der Quelle korrigieren kann.

### Wie bereinige ich Daten in gemischten Datumsformaten?

Liste die Formate, von denen du weißt, dass die Quelle sie erzeugt, in Reihenfolge auf. Füge nie sowohl Tag-zuerst als auch Monat-zuerst für dasselbe Muster hinzu: Mehrdeutige Werte würden nach dem Format gelesen, das in der Liste zuerst steht.

### Ändert das Skript meine Originaldatei?

Nein. Das Beispiel liest Bytes aus einer Zeichenkette, und die Dateiversion liest die Eingabe nur. Schreibe in einen anderen Dateinamen.
