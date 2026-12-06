---
id: ocr-text
title: Kostenlose OCR: Text aus Foto oder gescanntem PDF holen
seo_title: Kostenlose OCR: Text aus Fotos und Scans kopieren
description: Kostenlose Wege vom Foto oder Scan zum Text: Smartphone, Windows, Google Docs, Tesseract und OCRmyPDF, plus Python-Prüfung gegen OCR-Fehler.
order: 214
category: workflows
tags: OCR|PDF|Kostenlose Tools
tagkeys: ocr|pdf|free-tools
flow: Sauberes Bild besorgen>Werkzeug wählen>Text extrahieren>Zahlen und Namen prüfen>Mit dem Original speichern
glance: Ein Foto=Textwerkzeuge von Smartphone oder Windows|Gescanntes PDF=OCRmyPDF|Immer prüfen=Zahlen, Namen, Tabellen
anchors: kostenlose OCR|Text aus Bild kopieren|gescanntes PDF durchsuchbar machen|OCR-Fehler prüfen
sources: Google Drive Help: convert PDF and photo files to text|https://support.google.com/drive/answer/176692?hl=en;;Apple: copy text from a photo with Live Text|https://support.apple.com/guide/iphone/interact-with-content-in-a-photo-or-video-iph37fdd714b/ios;;Microsoft: use Snipping Tool|https://support.microsoft.com/en-us/windows/use-snipping-tool-to-capture-screenshots-00246869-1843-655f-f220-97299b865f6b;;Microsoft: copy text from pictures in OneNote|https://support.microsoft.com/en-us/office/copy-text-from-pictures-and-file-printouts-using-ocr-in-onenote-93a70a2f-ebcd-42dc-9f0b-19b09fd775b4;;Tesseract: improving the quality of the output|https://tesseract-ocr.github.io/tessdoc/ImproveQuality.html;;Tesseract: command line usage|https://tesseract-ocr.github.io/tessdoc/Command-Line-Usage.html;;Tesseract: language data files|https://tesseract-ocr.github.io/tessdoc/Data-Files-in-different-versions.html;;OCRmyPDF: introduction|https://ocrmypdf.readthedocs.io/en/latest/introduction.html;;OCRmyPDF: cookbook|https://ocrmypdf.readthedocs.io/en/latest/cookbook.html
related: ai-summarize-documents, ai-for-excel, canva-ai-slides, hallucination, ai-privacy-checklist
level: Einsteiger
value: Eine Entscheidungstabelle für kostenlose OCR-Wege und eine ausführbare Python-Prüfung, die falsche Ziffern über Zeichenfehlerrate, gemischte Wörter und nachgerechnete Summen findet.
format: troubleshooting
opening: question
date: 2027-02-02
publish_at: 2027-02-02T09:00
verified: 2026-12-05
code_test: run
approved: 2026-12-05 owner standing rule 2026-12-04: web articles publish when QA passes; translation reviewed by a separate AI agent (owner decision 2026-12-05 relayed by coordinating session: no native review)
---

Du brauchst die Wörter aus einem Bild oder Scan, ohne sie abzutippen? Nutze, was du schon hast. Für ein einzelnes Foto nimm das Textwerkzeug deines Smartphones oder Computers. Ein Bild oder kleines PDF, das du hochladen darfst, öffnest du aus Google Drive mit Google Docs. Für ein gescanntes PDF, das privat bleiben und durchsuchbar werden soll, führe **OCRmyPDF** auf deinem eigenen Computer aus. Prüfe danach jede Zahl und jeden Namen gegen das Original, denn OCR macht leise Fehler.

OCR bedeutet optische Zeichenerkennung: Software betrachtet ein Bild von Buchstaben und rät, welche Zeichen es sind. Das Wort „rät“ zählt. Ein Scan, der für dich perfekt aussieht, kann trotzdem aus einer 7 eine 1 machen.

## Den Weg mit einer Tabelle wählen

| Dein Material | Kostenloser Weg | Bleibt auf deinem Gerät? | Darauf achten |
| --- | --- | --- | --- |
| Gespeichertes Foto auf dem iPhone | Live Text | Prüfe Apples Datenschutzbedingungen | Nicht in jeder Sprache oder Region verfügbar |
| Etwas auf einem Windows-11-Bildschirm | Snipping Tool, Text actions | Ja, laut Microsoft | Kopieren und einfügen, dann prüfen |
| Ein Bild in deinen Notizen | OneNote, Copy Text from Picture | Hängt von deiner Synchronisierung ab | Die Erkennung kann dauern |
| Ein Bild oder kleines PDF | Google Drive, mit Google Docs öffnen | Nein, es wird hochgeladen | Tabellen und Spalten gehen oft verloren |
| Gescanntes PDF, viele Seiten | OCRmyPDF | Ja | Installation und ein Terminal |
| Einzelbilder in einem Skript | Tesseract | Ja | Die Bildqualität zählt sehr |

Bevor du Ausweise, medizinische Unterlagen oder Verträge irgendwo hochlädst, lies die [Checkliste für Datenschutzeinstellungen](@guide:ai-privacy-checklist). Wenn du das Dokument nicht teilen darfst, behalte es lokal.

## Weg 1: das Werkzeug, das du schon hast

**iPhone.** Der [Leitfaden von Apple](https://support.apple.com/guide/iphone/interact-with-content-in-a-photo-or-video-iph37fdd714b/ios) beschreibt es so: Stelle sicher, dass Live Text in den Einstellungen unter „Language & Region“ (englische Bezeichnung) aktiviert ist, öffne das Foto, tippe auf die Texterkennungs-Taste, markiere den Text und kopiere ihn. Füge ihn in eine Notiz ein. Live Text wird nicht für jede Sprache und Region angeboten, prüfe also, ob deine dabei ist.

**Windows 11.** Die [Seite von Microsoft zum Snipping Tool](https://support.microsoft.com/en-us/windows/use-snipping-tool-to-capture-screenshots-00246869-1843-655f-f220-97299b865f6b) sagt: Erstelle einen Ausschnitt, wähle **Text actions** und kopiere dann den Text ganz oder teilweise. Microsoft gibt an, dass diese Erkennung lokal auf deinem Gerät läuft.

**OneNote.** Füge das Bild ein, klicke es mit der rechten Maustaste an und wähle **Copy Text from Picture**. Bei einem mehrseitigen Ausdruck kann OneNote eine Seite oder alle Seiten kopieren. [Microsoft weist darauf hin](https://support.microsoft.com/en-us/office/copy-text-from-pictures-and-file-printouts-using-ocr-in-onenote-93a70a2f-ebcd-42dc-9f0b-19b09fd775b4), dass der Befehl eventuell nicht sofort erscheint, solange das Bild noch verarbeitet wird.

## Weg 2: von Google Drive zu Google Docs

Lade die Datei am Computer in Drive hoch, klicke sie mit der rechten Maustaste an, wähle **Open with** und dann **Google Docs**. Du erhältst ein neues Dokument mit dem erkannten Text.

Die [Hilfeseite von Google](https://support.google.com/drive/answer/176692?hl=en) nennt Bedingungen, die du kennen solltest, bevor du dem Werkzeug die Schuld gibst:

- Die Datei sollte höchstens 2 MB groß sein.
- Text sollte mindestens 10 Pixel hoch sein.
- Die Seite muss richtig herum liegen, drehe sie also zuerst.
- Scharfe Bilder mit gleichmäßigem Licht und klarem Kontrast funktionieren am besten, ebenso gängige Schriften.
- Fett, kursiv und Zeilenumbrüche bleiben wahrscheinlich erhalten. Listen, Tabellen, Spalten und Fußnoten wahrscheinlich nicht.

Ist dein PDF größer, teile es auf oder nutze den lokalen Weg unten.

## Weg 3: lokal und privat, für gescannte PDFs

[OCRmyPDF](https://ocrmypdf.readthedocs.io/en/latest/introduction.html) ist Open Source. Es nutzt die Tesseract-Engine und fügt einem gescannten PDF eine Textebene hinzu, sodass du suchen und kopieren kannst, während die Seite weiter wie der Scan aussieht. Nach der Installation (folge der Dokumentation für dein System) lautet der Grundbefehl:

```bash
ocrmypdf -l eng input.pdf output.pdf
```

Nützliche Optionen aus dem [Cookbook](https://ocrmypdf.readthedocs.io/en/latest/cookbook.html):

- `-l eng+fra` für gemischte Sprachen; jedes Sprachpaket muss installiert sein. Ohne `-l` wird Englisch angenommen.
- `--deskew` richtet leicht schiefe Seiten gerade.
- `--rotate-pages` korrigiert Seiten, die quer liegen oder auf dem Kopf stehen.
- `--sidecar output.txt` schreibt den erkannten Text zusätzlich in eine reine Textdatei.

Enthält das PDF bereits Text, bricht das Programm standardmäßig mit einem Fehler ab. Das ist ein Hinweis, dass du vielleicht gar keine OCR brauchst: Versuche zuerst, in deinem PDF-Reader Text zu markieren.

Für ein einzelnes Bild gibt die [Befehlszeile von Tesseract](https://tesseract-ocr.github.io/tessdoc/Command-Line-Usage.html) den Text auf dem Bildschirm aus, wenn `-` als Ausgabename steht:

```bash
tesseract page.png - -l eng
```

Die [Sprachliste](https://tesseract-ocr.github.io/tessdoc/Data-Files-in-different-versions.html) gibt jeder Sprache einen Code, etwa `vie` für Vietnamesisch. Hängst du `tsv` an das Ende des Befehls an, erhältst du eine Tabelle mit einer Spalte `conf`, einem Konfidenzwert für jedes erkannte Wort. Niedrige Werte zeigen dir, wo du zuerst nachsehen solltest. Ein hoher Wert ist kein Beweis für Richtigkeit.

## Wenn das Ergebnis Müll ist

Verbessere das Bild, bevor du das Werkzeug wechselst. Der [Qualitätsleitfaden von Tesseract](https://tesseract-ocr.github.io/tessdoc/ImproveQuality.html) nennt die üblichen Ursachen:

| Symptom | Wahrscheinliche Ursache | Was du versuchen kannst |
| --- | --- | --- |
| Überall viele falsche Buchstaben | Niedrige Auflösung | Mit 300 DPI oder mehr neu scannen |
| Zeilen verschmolzen oder durcheinander | Schiefe Seite | Entzerren oder gerade neu aufnehmen |
| Seltsame Zeichen an den Rändern | Dunkle Scannerränder | Wegschneiden |
| Leeres oder schwaches Ergebnis bei engem Zuschnitt | Kein Rand oder ein riesiger | Einen kleinen Rand lassen |
| Sprenkel als Satzzeichen gelesen | Bildrauschen | Besseres Licht, sauberer Scan |
| Tabellenwerte durcheinander | Layout nicht verstanden | Spalten ausschneiden oder die Tabelle abtippen |

Halte das Smartphone parallel zur Seite, beleuchte sie von der Seite, um Spiegelungen zu vermeiden, und fülle das Bild mit der Seite.

Handschrift ist ein eigenes Problem. Laut Dokumentation kann OCRmyPDF keine Handschrift erkennen. Sie warnt außerdem, dass die Lesereihenfolge bei mehreren Spalten falsch herauskommen kann und dass Kauderwelsch gemeldet werden kann.

## Fehler prüfen, nicht nur überfliegen

Beim Überfliegen übersieht man genau die Fehler, die Geld kosten. Nutze drei günstige Prüfungen:

1. **Messen** an einer Stichprobe: Tippe ein paar Zeilen von Hand ab und vergleiche.
2. **Verdächtige Wörter markieren**, die Buchstaben und Ziffern mischen, etwa `B1ue`.
3. **Nachrechnen**, was gerechnet werden kann: Positionsbeträge und Summen.

Speichere dies als `check_ocr.py` und starte `python3 check_ocr.py`. Es nutzt nur die Standardbibliothek. Der Kassenbon ist **von Hand erfunden**, um die Methode zu zeigen; keine OCR-Engine hat ihn erzeugt.

```python
import re
from unicodedata import normalize

# Made-up sample: a pretend receipt. TRUTH is typed by hand from the picture,
# OCR imitates typical misreadings. No OCR engine produced it.
TRUTH = """Notebook 2 x 15000 = 30000
Blue pen 3 x 5000 = 15000
Folder 1 x 12000 = 12000
TOTAL 57000"""
OCR = """Notebook 2 x 15000 = 30000
B1ue pen 3 x 5000 = 15000
Folder 1 x 12000 = 12O00
TOTAL 51000"""


def edit_distance(a, b):
    row = list(range(len(b) + 1))
    for i, x in enumerate(a, 1):
        new = [i]
        for j, y in enumerate(b, 1):
            new.append(min(row[j] + 1, new[j - 1] + 1, row[j - 1] + (x != y)))
        row = new
    return row[-1]


def error_rate(truth, got):
    truth, got = normalize("NFC", truth), normalize("NFC", got)
    return edit_distance(truth, got) / len(truth)


def mixed_tokens(text):
    """Words that contain both letters and digits: B1ue, 12O00."""
    return [w for w in re.findall(r"\w+", text)
            if re.search(r"\d", w) and re.search(r"[^\W\d_]", w)]


def check_sums(text):
    problems, running = [], 0
    for n, line in enumerate(text.splitlines(), 1):
        item = re.search(r"(\d+) x (\d+) = (\w+)$", line)
        total = re.search(r"^TOTAL (\w+)$", line)
        if item:
            qty, price, shown = item.groups()
            amount = int(qty) * int(price)
            running += amount
            if shown != str(amount):
                problems.append(f"line {n}: {qty} x {price} is {amount}, text says {shown}")
        elif total and total.group(1) != str(running):
            problems.append(f"line {n}: items add to {running}, text says {total.group(1)}")
    return problems


print(f"character error rate: {error_rate(TRUTH, OCR):.1%}")
print("mixed tokens:", mixed_tokens(OCR))
for p in check_sums(OCR):
    print(p)

assert edit_distance(TRUTH, OCR) == 3
assert mixed_tokens(OCR) == ["B1ue", "12O00"]
assert len(check_sums(OCR)) == 2
assert check_sums(TRUTH) == [] and mixed_tokens(TRUTH) == []
```

Es gibt aus:

```text
character error rate: 3.4%
mixed tokens: ['B1ue', '12O00']
line 3: 1 x 12000 is 12000, text says 12O00
line 4: items add to 57000, text says 51000
```

Drei falsche Zeichen ergeben eine Fehlerrate von nur 3,4 Prozent, was gut klingt. Trotzdem ist die Summe falsch. Der dritte Fehler, 57000 als 51000 gelesen, mischt keine Buchstaben mit Ziffern, sodass ihn nur die Rechenprüfung findet. Deshalb reicht eine einzelne Kennzahl nicht.

Passe die Muster in `check_sums` an dein eigenes Layout an und ersetze `TRUTH` und `OCR` durch deinen Text. Aktualisiere oder entferne die `assert`-Zeilen, die die Beispielergebnisse festschreiben.

## Mit einem KI-Assistenten aufräumen

Ein Chat-Assistent kann kaputte Zeilenumbrüche reparieren oder Zeilen in eine Tabelle verwandeln. Er kann aber auch still eine Zahl „korrigieren“ oder ein fehlendes Wort erfinden, eine Form der [Halluzination](@guide:hallucination). Bitte ihn, jedes Zeichen unverändert zu lassen, sofern du nicht zustimmst, unlesbare Stellen als `[?]` zu markieren, und vergleiche dann seine Ausgabe mit dem OCR-Text, nicht nur mit deiner Erinnerung.

Für lange Dokumente siehe [PDFs mit KI zusammenfassen](@guide:ai-summarize-documents) und führe zuerst die OCR aus. Um Tabellen in eine Tabellenkalkulation zu übertragen, lies [KI für Excel](@guide:ai-for-excel). Halte die [Faktencheck-Checkliste](@res:hallucination) für Zahlen bereit, die du zitieren wirst.

## Zur Vertiefung

**Zeichen- und Wortfehlerrate.** Das Skript berechnet die Editierdistanz (Einfügungen, Löschungen, Ersetzungen) geteilt durch die Länge des Referenztextes. Die Wortfehlerrate macht dasselbe mit Wörtern und ist strenger, weil ein falscher Buchstabe das ganze Wort verdirbt. Beide brauchen eine verlässliche, von einem Menschen getippte Referenz.

**Unicode zählt bei Sprachen mit Akzenten.** Derselbe Buchstabe mit Akzent kann als ein Codepunkt oder als Buchstabe plus Zeichen gespeichert sein. Das Skript normalisiert beide Texte zuerst auf eine Form, damit identisch aussehender Text nicht als Fehler zählt.

**Prüfe dort, wo es wehtut.** Prüfe in einem großen Archiv Seiten aus den schlechtesten Scans, nicht nur die erste Seite. Prüfe in allem Juristischen, Medizinischen oder Finanziellen jede Zahl, egal was die Fehlerrate sagt.

**Behalte das Original.** Die OCR-Ausgabe ist eine Arbeitskopie. Der Scan bleibt der Beleg, speichere also beide und benenne sie gleich.

## Wo das nicht funktioniert

Verschnörkelte Schriften, Stempel über Text, blasses Thermopapier, Handschrift und dichte mehrspaltige Layouts überfordern oft kostenlose Werkzeuge. Dann kann Abtippen schneller sein als Korrigieren. Die Rechenprüfung hilft nur, wo Zahlen zueinander passen müssen; eine falsche Kontonummer oder einen falsch gelesenen Namen kann sie nicht prüfen.

## Das Wichtigste in Kürze

- Nutze für ein einzelnes Bild das eingebaute Werkzeug von Smartphone oder Windows.
- Nutze OCRmyPDF, wenn ein gescanntes PDF auf deinem Computer bleiben muss.
- Verbessere das Bild, bevor du das Werkzeug wechselst.
- Prüfe Zahlen und Namen und rechne Summen nach.
- Bewahre den Originalscan neben dem Text auf.

## Häufige Fragen

### Reicht kostenlose OCR für Rechnungen?

Für einen ersten Entwurf oft ja, ohne Prüfung nie. Rechne Summen nach und vergleiche Kennungen Zeichen für Zeichen.

### Woran erkenne ich, ob ein PDF gescannt ist?

Versuche, in deinem Reader einen Satz zu markieren. Lässt sich nur die ganze Seite als Bild markieren, ist es wahrscheinlich ein Scan.

### Behält OCR mein Tabellenlayout?

Verlass dich nicht darauf. Google sagt, dass Tabellen und Spalten wahrscheinlich nicht erkannt werden, und laut Tesseract-Leitfaden sind Tabellen ohne zusätzliche Layoutarbeit schwierig.

### Ist es sicher, ein Dokument für OCR hochzuladen?

Das hängt vom Dokument und vom Dienst ab. Bevorzuge bei sensiblem Material ein lokales Werkzeug und lies die Datenbedingungen des Dienstes.

Als Nächstes: [den extrahierten Text mit KI zusammenfassen](@guide:ai-summarize-documents).
