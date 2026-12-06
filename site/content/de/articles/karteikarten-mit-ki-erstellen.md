---
id: ai-flashcards
title: Karteikarten und Lernplan mit KI erstellen
seo_title: Karteikarten und Lernplan mit KI erstellen
description: Mach aus deinen Notizen geprüfte KI-Karteikarten, exportiere sie für Anki und plane Wiederholungen mit einem kurzen Python-Skript, das offline läuft.
order: 225
category: workflows
tags: Karteikarten|Kostenlose Tools|Lernen
tagkeys: flashcards|study|students
flow: Notizen auswählen>Karten mit Zitaten anfordern>Jede Karte prüfen>Importieren>Wiederholungen planen
glance: Jede Karte braucht=ein Zitat aus deinen Notizen|Format=tabulatorgetrennter Text|Plan=Wiederholungen verteilen, dann abrufen
anchors: Karteikarten mit KI erstellen|KI Karteikarten Generator|Lernplan mit KI|Notizen in Anki Karten
sources: Anki Manual: importing text files|https://docs.ankiweb.net/importing/text-files.html;;Anki Manual: background|https://docs.ankiweb.net/background.html;;Dunlosky: Strengthening the Student Toolbox (American Educator)|https://www.aft.org/ae/fall2013/dunlosky;;Gemini Notebook Help: flashcards and quizzes|https://support.google.com/gemininotebook/answer/16958963?hl=en
related: ai-tools-for-students, notebooklm-guide, ai-essay-rules, ai-music-rights, hallucination, ai-summarize-documents
level: Einsteiger
value: Ein lauffähiges Skript, das KI-Karten ohne Beleg in deinen Notizen ablehnt, eine Textdatei für Anki exportiert und Wiederholungsrunden vor einem Prüfungstermin einplant.
format: checklist
opening: question
date: 2027-02-23
publish_at: 2027-02-23T09:00
verified: 2026-12-05
code_test: run
approved: 2026-12-05 owner standing rule 2026-12-04: web articles publish when QA passes; translation reviewed by a separate AI agent (owner decision 2026-12-05 relayed by coordinating session: no native review)
---

Kann KI aus einem Stapel Notizen Karteikarten machen, auf die du dich verlassen kannst? Ja, wenn du ihre Ausgabe als Entwurf behandelst. Der kurze Weg, **Karteikarten mit KI zu erstellen**: Gib ihr nur deine eigenen Notizen, verlange einen Fakt pro Karte plus den genauen Satz, der ihn belegt, lehne jede Karte ab, deren Satz nicht in deinen Notizen steht, lies den Rest selbst und verteile dann deine Wiederholungen auf die Tage vor der Prüfung. KI spart Tipparbeit. Das Merken bleibt deine Aufgabe.

Diese Anleitung behandelt nur Karten und den Wiederholungskalender. Was an der Schule oder Uni erlaubt ist und wo KI nicht für dich denken sollte, liest du zuerst unter [KI-Tools für Studenten](@guide:ai-tools-for-students).

## Was die Forschung zum Lernen mit Karten sagt

Karteikarten sind nützlich, weil sie dich zwingen, eine Antwort abzurufen, statt sie noch einmal zu lesen. In einem [Artikel im American Educator, der eine Forschungsübersicht zusammenfasst](https://www.aft.org/ae/fall2013/dunlosky), zählt John Dunlosky Übungstests und verteiltes Üben (Lernen über die Zeit gestreut) zu den wirksamsten Strategien und berichtet, dass erneutes Lesen uneinheitliche Effekte hat. Das [Anki-Handbuch](https://docs.ankiweb.net/background.html) baut auf denselben beiden Ideen auf, die es aktives Erinnern (active recall) und verteilte Wiederholung (spaced repetition) nennt.

Diese Forschung handelt davon, wie Menschen lernen. Sie handelt nicht von KI-geschriebenen Karten und verspricht keine Note.

## Schritt 1: eine kleine Quelle wählen

Nimm eine Vorlesung oder einen Kapitelabschnitt. Eine kurze Quelle ist leicht zu prüfen, und das Prüfen ist der langsame Teil. Verwende deine eigenen Notizen oder Material, das du hochladen darfst. Entferne Namen, Matrikelnummern und Angaben über andere Personen; die [Checkliste für sichere KI-Nutzung](@res:safety) behandelt das. Wie eine Website mit personenbezogenen Daten umgeht, steht in ihrer Richtlinie, bei uns auf der [Datenschutzseite](@page:privacy).

Wenn deine Quelle ein langes PDF ist, kann dir [eine Zusammenfassung mit KI](@guide:ai-summarize-documents) bei der Entscheidung helfen, welcher Teil zählt. Erstelle die Karten aus dem Originaltext, nicht aus der Zusammenfassung, damit sich Fehler nicht aufschichten.

## Schritt 2: Karten anfordern, die du prüfen kannst

```text
Erstelle Karteikarten aus den Notizen zwischen den Markierungen. Verwende nichts anderes.
Regeln:
- Ein Fakt pro Karte. Antwort in höchstens 15 Wörtern.
- Füge ein drittes Feld hinzu: ein wörtliches Zitat aus den Notizen, das die Antwort belegt.
- Lass alles weg, was die Notizen nicht sagen. Fülle keine Lücken.
- Gib Zeilen in dieser Form aus: Frage | Antwort | Zitat
NOTIZEN ANFANG
(füge deine Notizen ein)
NOTIZEN ENDE
```

Das Zitat ist der wichtige Teil. Es macht aus „Stimmt das?“ die Frage „Steht dieser Satz in meinen Notizen, und sagt er das?“. Die erste Hälfte kann ein Skript prüfen. Die zweite Hälfte braucht dich.

Ein quellengestütztes Tool ist ein anderer Weg. Laut [der Hilfeseite von Google](https://support.google.com/gemininotebook/answer/16958963?hl=en) kann Gemini Notebook (früher NotebookLM) Karteikarten aus deinen hochgeladenen Quellen erzeugen, lässt dich den Schwierigkeitsgrad festlegen und Karten löschen und bietet einen CSV-Download. Bei manchen eingeschränkten Quellen können Downloads gesperrt sein. Siehe die [NotebookLM-Anleitung](@guide:notebooklm-guide). Die Bindung an Quellen verringert das Risiko [erfundener Inhalte](@guide:hallucination); sie ersetzt deine Prüfung nicht.

## Schritt 3: Karten prüfen, exportieren, Wiederholungen planen

Speichere das als `cards.py` und führe `python3 cards.py` aus. Es nutzt nur die Standardbibliothek. Die Notizen und die sechs Entwurfskarten sind **Beispieldaten, die ich von Hand geschrieben habe**; kein Modell hat sie erzeugt. Kopiere die Antwort, die du von der KI bekommst, als Tupel aus Frage, Antwort und Zitat in `DRAFT`.

```python
import csv
import io
from datetime import date, timedelta
from unicodedata import normalize

# Your own study notes. These three lines are sample data.
NOTES = """A token is a piece of text that a model reads and writes.
The context window is the limit on how much a model can handle at once.
An embedding is a list of numbers that represents a piece of text."""

# Hand-written sample of an AI reply: (question, answer, quote). Not model output.
DRAFT = [
    ("What is a token?", "A piece of text a model reads and writes",
     "A token is a piece of text"),
    ("What does the context window limit?", "How much a model can handle at once",
     "limit on how much a model can handle at once"),
    ("What is an embedding?", "A list of numbers representing text",
     "An embedding is a list of numbers"),
    ("How many letters is one token?", "Always four", "one token is four letters"),
    ("What is a token?", "A unit of text", "A token is a piece of text"),
    ("Describe embeddings.", "An embedding is a list of numbers that represents a piece of text and is used for many things such as search",
     "An embedding is a list of numbers"),
]
MAX_ANSWER_WORDS = 15


def fold(s):
    return " ".join(normalize("NFC", s).casefold().split())


def check(cards, notes):
    good, bad, seen = [], [], set()
    for number, card in enumerate(cards, 1):
        question, answer, quote = (part.strip() for part in card)
        if not (question and answer and quote):
            bad.append((number, "empty field"))
        elif fold(quote) not in fold(notes):
            bad.append((number, "quote not in notes"))
        elif fold(question) in seen:
            bad.append((number, "duplicate question"))
        elif len(answer.split()) > MAX_ANSWER_WORDS:
            bad.append((number, "answer too long"))
        else:
            seen.add(fold(question))
            good.append((question, answer))
    return good, bad


def to_anki(cards):
    out = io.StringIO()
    out.write("#separator:tab\n#html:false\n")
    csv.writer(out, delimiter="\t", lineterminator="\n").writerows(cards)
    return out.getvalue()


def plan(topics, start, exam, gaps=(0, 1, 3, 7), per_day=3):
    """Put each review round on the first day with room, before the exam day."""
    days = {start + timedelta(d): [] for d in range((exam - start).days)}
    missed = []
    for topic in topics:
        earliest = start
        for round_number, gap in enumerate(gaps, 1):
            if round_number > 1:
                earliest = previous + timedelta(gap)
            day = earliest
            while day in days and len(days[day]) >= per_day:
                day += timedelta(1)
            if day not in days:
                missed.append((topic, round_number))
                break
            days[day].append(f"{topic} #{round_number}")
            previous = day
    return days, missed


good, bad = check(DRAFT, NOTES)
print("kept:", len(good), "rejected:", bad)
print(to_anki(good), end="")

topics = ["tokens", "context", "embeddings", "prompts"]
days, missed = plan(topics, date(2027, 3, 1), date(2027, 3, 15))
for day, work in days.items():
    if work:
        print(day.isoformat(), ", ".join(work))
print("does not fit:", missed)

assert len(good) == 3 and [n for n, _ in bad] == [4, 5, 6]
assert missed == []
assert all(len(work) <= 3 for work in days.values())
assert plan(topics, date(2027, 3, 1), date(2027, 3, 3))[1]
assert plan(topics, date(2027, 3, 1), date(2027, 3, 1))[0] == {}
```

Die Ausgabe lautet (Tabulatoren zwischen Frage und Antwort sind als Leerzeichen dargestellt):

```text
kept: 3 rejected: [(4, 'quote not in notes'), (5, 'duplicate question'), (6, 'answer too long')]
#separator:tab
#html:false
What is a token?    A piece of text a model reads and writes
What does the context window limit? How much a model can handle at once
What is an embedding?   A list of numbers representing text
2027-03-01 tokens #1, context #1, embeddings #1
2027-03-02 tokens #2, context #2, embeddings #2
2027-03-03 prompts #1
2027-03-04 prompts #2
2027-03-05 tokens #3, context #3, embeddings #3
2027-03-07 prompts #3
2027-03-12 tokens #4, context #4, embeddings #4
2027-03-14 prompts #4
does not fit: []
```

Drei Karten überleben. Karte 4 zitiert einen Satz, den es in den Notizen nicht gibt. Karte 5 wiederholt eine Frage. Karte 6 packt zu viel in eine Antwort.

## Was das Skript nicht erkennt

Eine Karte kann deine Notizen perfekt zitieren und trotzdem falsch sein. Das Zitat stützt vielleicht die Antwort nicht, die Frage ist vielleicht mehrdeutig, oder deine Notizen selbst enthalten einen Fehler. Lies jede behaltene Karte und geh diese Checkliste durch:

- Beantwortet das Zitat wirklich diese Frage?
- Gibt es nur eine vernünftige Antwort?
- Verstehst du die Frage in einem Monat noch, ohne die Vorlesung geöffnet zu haben?
- Ist es ein Fakt und nicht eine Liste von fünf?
- Stimmen Formel, Datum oder Name mit deinem Lehrbuch überein?

| Schwache Karte | Problem | Bessere Karte |
| --- | --- | --- |
| „Erzähl mir etwas über Tokens“ | Keine klare Antwort | „Was ist ein Token?“ |
| „Ist ein Embedding eine Liste von Zahlen?“ | Ja oder Nein lässt sich raten | „Woraus besteht ein Embedding?“ |
| „Nenne alle Eigenschaften des Kontextfensters“ | Zu viele Fakten | Eine Karte pro Eigenschaft |

## Schritt 4: in eine Karteikarten-App importieren

Die Ausgabe des Skripts ist eine tabulatorgetrennte Textdatei mit zwei Kopfzeilen. Um sie auf die Festplatte zu schreiben, speichere das Ergebnis von `to_anki(good)` mit UTF-8-Kodierung, zum Beispiel `open("cards.txt", "w", encoding="utf-8").write(to_anki(good))`.

Das [Anki-Handbuch zum Textimport](https://docs.ankiweb.net/importing/text-files.html) sagt, dass du eine reine UTF-8-Textdatei verwenden sollst, und dokumentiert Kopfzeilen wie `#separator` und `#html` ab Anki 2.1.54. Es sagt auch, dass Anki das erste Feld nutzt, um Duplikate zu finden, und standardmäßig eine passende Notiz desselben Typs aktualisiert. Prüfe die Importoptionen vor dem Bestätigen, besonders wenn du schon einen Stapel hast.

Papier funktioniert auch. Schreib die Frage auf die eine Seite und die Antwort auf die andere.

## Schritt 5: den Lernplan bauen

Die Funktion `plan` gibt jedem Thema vier Runden. Jede spätere Runde kommt mindestens 1, dann 3, dann 7 Tage nach der vorherigen, mit höchstens drei Einträgen pro Tag. **Diese Abstände sind ein Beispiel, das ich gewählt habe, kein Forschungsergebnis.** Passe sie an deinen Kalender an. Was die oben genannten Quellen stützen, ist, dass Wiederholungen verteilt sind und aktives Abrufen beinhalten.

Ist die Prüfung zu nah, listet die Funktion auf, was nicht passt, statt es zu verstecken. Dann entscheide: weniger Themen, weniger Runden oder mehr Einträge pro Tag. Sie füllt die Tage in der Reihenfolge deiner Themenliste, setze also die schwersten oder am stärksten gewichteten Themen an den Anfang.

Wenn du eine App mit eigenem Planer für verteilte Wiederholung nutzt, lass die App die einzelnen Karten terminieren. Nutze den Kalender nur für neuen Stoff und alte Prüfungen.

Du kannst auch einen Assistenten den Plan entwerfen lassen, aber gib ihm Fakten und prüfe dann die Rechnung:

```text
Prüfungstermin: <Datum>. Lerntage und Minuten: <Liste>.
Themen mit meiner Selbsteinschätzung 1-5: <Liste>.
Entwirf einen Plan, der jedes Thema an getrennten Tagen wiederholt und mit Abrufen beginnt.
Liste alles auf, was nicht passt. Nimm keine zusätzliche Zeit an.
```

## Eine Lerneinheit, die die Karten gut nutzt

1. Lies die Frage und sage oder schreibe deine Antwort, bevor du umdrehst.
2. Bewerte ehrlich. „Ich hätte es gewusst“ zählt als nicht gewusst.
3. Bei einem Fehler öffne die Originalnotizen beim zitierten Satz.
4. Schreib eine Karte um, die dich verwirrt hat, statt ihre Formulierung auswendig zu lernen.
5. Beende die Einheit, indem du ohne Karte eine Aufgabe löst oder eine Idee erklärst.

Der letzte Schritt zählt, weil Karten kleine Fakten abdecken. Aufsätze, Beweise und Problemlösen brauchen Übung in ihrer eigenen Form.

## Zur Vertiefung

**Unicode und Leerzeichen.** Das Skript normalisiert Text und ignoriert Groß- und Kleinschreibung sowie wiederholte Leerzeichen, bevor es Zitate vergleicht. Ein Zitat mit veränderter Zeichensetzung lehnt es trotzdem ab. Das ist Absicht: Sieh es dir an, statt die Prüfung zu lockern.

**Führendes `#`.** Laut Anki-Handbuch werden Zeilen, die mit `#` beginnen, als Kommentare behandelt. Beginnt eine Frage mit diesem Zeichen, formuliere sie vor dem Export um.

**Kurze Zitate.** Ein Zitat aus einem Wort besteht den Test und beweist wenig. Kommt das oft vor, verlange eine Mindestlänge.

**Beide Richtungen.** Bei Vokabeln willst du vielleicht Begriff zu Definition und Definition zu Begriff. Ergänze die umgekehrten Paare nach der Prüfung und stelle sicher, dass jede umgekehrte Frage weiterhin nur eine Antwort hat.

**Quellenangabe behalten.** Füge jeder Karte Kapitel oder Seite hinzu, damit du die Stelle später findest.

**Kursregeln.** Manche Kurse schränken das Hochladen von Vorlesungsmaterial in Onlinedienste ein. Frag vor dem Hochladen nach und sieh dir den [Hinweis zu KI-Inhalten](@page:ai) dieser Website an, um zu erfahren, wie wir unsere eigene Nutzung kennzeichnen.

## Das Wichtigste in Kürze

- Gib der KI nur deine Notizen und verlange auf jeder Karte ein belegendes Zitat.
- Lehne unbelegte Karten per Skript ab und lies den Rest selbst.
- Halte einen Fakt pro Karte mit einer klaren Antwort.
- Verteile Wiederholungen auf mehrere Tage und antworte, bevor du nachsiehst.
- Behandle die Abstände als anpassbar, nicht als Regel.

## Häufige Fragen

### Sind KI-erstellte Karteikarten korrekt?

Nicht automatisch. Sie können eine Quelle falsch wiedergeben oder Dinge hinzufügen, die dort nie standen. Die Zitatprüfung findet fehlende Belege, und dein Lesen findet falsche.

### Wie viele Karten sollte ich erstellen?

Es gibt keine allgemeingültige Zahl. Erstelle so viele, wie du prüfen und wirklich wiederholen kannst. Lösche Karten, die Nebensächliches abfragen, das dein Kurs nicht braucht.

### Brauche ich Anki?

Nein. Jede Karteikarten-App, eine Tabelle oder Papier funktionieren. Die Textdatei hier folgt dem dokumentierten Importformat von Anki.

### Kann KI meine ganze Prüfungsvorbereitung planen?

Sie kann einen Entwurf machen. Du kennst deine echten Stunden und schwachen Themen, also bearbeite ihn und überarbeite ihn nach jedem Übungstest.

Als Nächstes: Nimm zehn Sätze aus deinen neuesten Notizen und mach daraus fünf Karten. Wenn du auch ein druckbares Blatt möchtest, kannst du im [Unterrichtsplan- & Arbeitsblatt-Generator](/de/apps/worksheet-maker/) deine geprüften Fragen in ein Dokument eintippen.
