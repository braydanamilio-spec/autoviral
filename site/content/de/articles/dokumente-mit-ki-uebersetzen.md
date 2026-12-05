---
id: ai-translation
title: Dokumente mit KI übersetzen, Begriffe einheitlich
description: Erst ein Glossar festlegen, dann abschnittsweise damit übersetzen und Begriffe und Zahlen per Code prüfen. Mit lauffähigem Offline-Prüfskript.
order: 222
category: workflows
tags: KI-Übersetzung|KI-Glossar|Dokumente
tagkeys: ai-translation|glossary|documents
flow: Text extrahieren>Glossar abstimmen>Abschnittsweise übersetzen>Per Code prüfen>Menschliche Prüfung
glance: Kernwerkzeug=ein freigegebenes Glossar|Prüfen=Begriffe, Zahlen, Platzhalter|Weiterhin nötig=jemand, der die Zielsprache liest
anchors: Dokumente mit KI übersetzen|Glossar für KI-Übersetzung|einheitliche Terminologie beim Übersetzen|KI-Dokumentenübersetzung
sources: DeepL API: Glossare|https://developers.deepl.com/api-reference/multilingual-glossaries;;Google Cloud Translation: Glossare|https://docs.cloud.google.com/translate/docs/advanced/glossary;;Claude: Best Practices fürs Prompting|https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices;;Python: unicodedata|https://docs.python.org/3/library/unicodedata.html
related: prompts, ai-summarize-documents, hallucination, safety
level: Einsteiger
value: Eine Routine, die beim Glossar beginnt, und ein getesteter Prüfer nur mit Standardbibliothek, der überlappende Begriffe behandelt und fehlende Begriffe, geänderte Zahlen und verlorene Platzhalter meldet.
format: mistakes
opening: mistake
date: 2027-02-15
publish_at: 2027-02-15T09:00
verified: 2026-12-05
code_test: run
approved: 2026-12-05 owner standing rule 2026-12-04: web articles publish when QA passes; translation reviewed by a separate AI agent (owner decision 2026-12-05 relayed by coordinating session: no native review)
---

Der häufigste Fehler ist, ein langes Dokument in ein Chatfenster zu kopieren und ohne Wortliste um eine Übersetzung zu bitten. Um **Dokumente mit KI zu übersetzen** und die Terminologie einheitlich zu halten, tu vier Dinge: Stimme vorab ein Glossar ab, schick bei jedem Abschnitt das passende Glossar mit, prüfe die Ausgabe per Code auf Begriffe und Zahlen und lass jemanden, der die Zielsprache liest, sie durchsehen. Das Glossar ist der Teil, den Leute überspringen, und genau er verhindert, dass eine Produktfunktion unter drei Namen auftaucht.

## Fehler 1: ohne Glossar anfangen

Ein Modell wählt jedes Mal ein vernünftiges Wort. Vernünftig ist nicht dasselbe wie identisch, besonders wenn das Dokument in mehreren Anfragen übersetzt wird. Schreib die Begriffe auf, die nicht variieren dürfen:

- Produkt-, Funktions- und Menünamen, auch die, die in der Originalsprache bleiben;
- Berufsbezeichnungen und Rollen, etwa „owner“ gegenüber „administrator“;
- juristische, medizinische oder technische Wörter mit einer in deiner Organisation vereinbarten Entsprechung;
- mehrdeutige Wörter mit der gemeinten Bedeutung.

Zwei Spalten reichen: Ausgangsbegriff, Zielbegriff. Halte die Datei als CSV, damit Menschen und Programme sie lesen können. Du kannst ein Modell bitten, Kandidaten aus der Quelle vorzuschlagen, aber jemand, der das Fachgebiet kennt, sollte jede Zeile freigeben. Ein falscher Glossareintrag wird überall treu wiederholt.

| Ausgangsbegriff | Freigegebenes Französisch | Hinweis |
| --- | --- | --- |
| workspace | espace de travail | Der gemeinsame Bereich, kein Schreibtisch |
| billing account | compte de facturation | Nicht zu „compte“ kürzen |
| workspace owner | propriétaire de l'espace de travail | Eine Rolle mit Zusatzrechten |

## Fehler 2: eine riesige Anfrage oder einzelne Sätze schicken

Eine riesige Anfrage ist schwer zu prüfen und kann an eine Ausgabegrenze stoßen; siehe [was Tokens sind](@guide:tokens) und [wie das Kontextfenster funktioniert](@guide:context). Einzelne Sätze verlieren den Kontext, der entscheidet, was „it“ oder „charge“ bedeutet. Teile nach Überschriften oder Abschnitten, behalte Absatzumbrüche und nummeriere die Dateien.

Ein Prompt zum Anpassen:

```text
<glossary>
workspace => espace de travail
billing account => compte de facturation
</glossary>
<document>
[ein Abschnitt der Quelle]
</document>
Übersetze das Dokument für Geschäftskunden ins Französische.
Verwende für jeden Ausgangsbegriff den Zielbegriff aus dem Glossar und passe nur die Grammatik an, etwa die Kongruenz.
Lass Absatzumbrüche, Zahlen, Daten und Text in {geschweiften Klammern} in ihrer Bedeutung unverändert.
Ist ein Satz mehrdeutig oder fehlt ein Begriff im Glossar, liste ihn nach der Übersetzung auf.
```

[Anthropics Prompting-Leitfaden](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices) empfiehlt XML-artige Tags, um Anweisungen von Eingaben zu trennen, lange Dokumente nahe an den Anfang zu setzen und den Grund hinter einer Anweisung zu erklären. Mehr dazu in [klarere Prompts schreiben](@guide:prompts). Rufst du ein Modell über eine API auf, gehören die festen Regeln in einen Systemprompt.

## Fehler 3: annehmen, das Glossar des Werkzeugs verhalte sich wie gedacht

Spezialisierte Übersetzungsdienste haben Glossarfunktionen mit Regeln, die man zuerst lesen sollte. Diese Punkte standen am 2026-12-05 auf den offiziellen Seiten.

| Dienst | Was seine Seite sagt |
| --- | --- |
| [DeepL API](https://developers.deepl.com/api-reference/multilingual-glossaries) | Ein Glossar enthält Wörterbücher, eines pro Sprachpaar, und wird mit `glossary_id` ausgewählt. Dokumentübersetzung mit Glossar erfordert `source_lang`. Maximale Größe 10 MiB; Thai wird für Glossare nicht unterstützt. |
| [Google Cloud Translation](https://docs.cloud.google.com/translate/docs/advanced/glossary) | Der Abgleich beachtet standardmäßig Groß- und Kleinschreibung, das lässt sich abschalten. Ein unidirektionales CSV- oder TSV-Glossar hat zwei Spalten und keine Kopfzeile. Begriffe länger als 1024 Byte werden ignoriert, ebenso bestimmte Stoppwörter. |

Das sind Entwickler-APIs. Eine Verbraucher-App oder -Website desselben Unternehmens kann andere Funktionen bieten, prüfe also die Hilfeseite des Produkts, das du wirklich nutzt. Tarife, Preise und unterstützte Sprachen ändern sich.

## Fehler 4: nur durch Durchlesen prüfen

Eine flüssige Übersetzung kann trotzdem einen Satz auslassen, 30 Tage in 60 verwandeln oder einen Rollennamen vertauschen. Ein Skript kann den Stil nicht beurteilen, aber Zählbares vergleichen. Das folgende braucht nur Python 3.9 oder neuer, ohne Netz und ohne Schlüssel. Es:

1. lädt ein zweispaltiges Glossar und weist Duplikate oder leere Zellen ab;
2. zählt längere Begriffe zuerst, damit „workspace“ in „workspace owner“ nicht doppelt gezählt wird;
3. vergleicht Zahlen und `{placeholders}`;
4. prüft Absatz für Absatz, nachdem es bestätigt hat, dass die Absatzzahl übereinstimmt.

Der Text wird zuerst normalisiert, weil ein Buchstabe mit Akzent als ein Zeichen oder als Buchstabe plus Zusatzzeichen gespeichert sein kann; [Pythons unicodedata-Seite](https://docs.python.org/3/library/unicodedata.html) erklärt die hier verwendete NFC-Form.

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

Speichere es als `check_terms.py` und führe `python3 check_terms.py` aus. Ausgabe des Laufs vom 2026-12-05:

```text
good: []
bad: paragraph 1: term 'compte de facturation': expected 1, found 0
bad: paragraph 2: term 'propriétaire de l'espace de travail': expected 1, found 0
bad: paragraph 2: numbers differ
```

Für deine eigenen Dateien ersetze die drei Beispieltexte durch den Inhalt deines Glossars, des Quellabschnitts und des übersetzten Abschnitts und entferne die zwei `assert`-Zeilen, die nur das Beispiel testen.

### Was das Skript nicht erkennt

Es vergleicht exakte Wortformen. Plurale, Fallendungen und andere Beugungen werden als fehlend gemeldet, auch wenn sie korrekt sind. Liste also die erwarteten Formen auf oder behandle den Bericht als Prüfliste. Es funktioniert nicht für Sprachen ohne Leerzeichen zwischen Wörtern, wie Japanisch, Chinesisch oder Thai. Beim Zahlenvergleich werden Punkte und Kommas ignoriert, damit 1,000.5 und 1.000,5 übereinstimmen, was auch bedeutet, dass 1.5 und 15 gleich aussehen. Als Wörter geschriebene Zahlen, umgerechnete Einheiten und umformatierte Daten brauchen einen Menschen.

## Fehler 5: die menschliche Durchsicht und die Datenschutzfrage auslassen

Bitte die prüfende Person, dort hinzusehen, wo Fehler am teuersten sind: Verneinungen, Beträge, Fristen, Pflichten („may“ gegenüber „must“), Namen und Überschriften. Das Modell zur Rückübersetzung zu bitten kann ein verlorenes „nicht“ aufdecken, aber eine gut lesbare Rückübersetzung beweist nicht, dass die Übersetzung richtig ist. Modelle können auch Inhalte hinzufügen oder glätten, das Problem aus [KI-Halluzinationen](@guide:hallucination). Unsere [Faktencheck-Checkliste](@res:hallucination) eignet sich für diesen Durchgang.

Frag vor jedem Hochladen, ob das Dokument deine Organisation verlassen darf. Verträge, Personalakten und Patienteninformationen dürfen es oft nicht. Siehe [KI sicher nutzen](@guide:safety) und halte die [Checkliste für sichere Nutzung](@res:safety) bereit.

Ist deine Quelle ein Scan, [wandle das Bild in Text um](@guide:ocr-text) und lies diesen Text zuerst Korrektur. Brauchst du nur den Kern und keine Übersetzung, ist [das Dokument zusammenzufassen](@guide:ai-summarize-documents) eine andere, kleinere Aufgabe.

## Zur Vertiefung: Einheitlichkeit über Versionen hinweg

Behandle das Glossar wie Quellcode. Gib ihm eine Version, halte fest, wer jede Änderung freigegeben hat, und speichere, welche Version für jede übersetzte Datei verwendet wurde. Wird das Quelldokument überarbeitet, übersetze nur geänderte Abschnitte, aber lass den Prüfer über das ganze Dokument laufen, damit alte Abschnitte mit dem neuen Glossar verglichen werden.

Bei vielen Dateien schick nur die Glossarzeilen mit, deren Ausgangsbegriff im aktuellen Abschnitt vorkommt. Das hält Anfragen kurz und zeigt einem Reviewer leichter, welche Regeln galten. Bewahre für ein paar schwierige Absätze ein freigegebenes Übersetzungspaar auf und führe sie erneut aus, wenn du Modell oder Prompt wechselst, so wie in [KI-Antworten testen](@guide:llm-eval) beschrieben.

Wann dieser Ansatz nicht reicht: Beglaubigte, vereidigte oder regulierte Übersetzungen haben eigene Anforderungen, und ein KI-Entwurf erfüllt sie nicht von selbst. Frag die empfangende Stelle, was sie akzeptiert.

## Häufige Fragen

### Kann KI ein ganzes PDF übersetzen und das Layout behalten?

Manche Dienste übersetzen Dokumentdateien direkt, aber die Ergebnisse hängen vom Format und vom Produkt ab. Prüfe ein paar Seiten mit Tabellen, Fußnoten und Kopfzeilen, bevor du dich darauf verlässt, und vergleiche die Zahlen mit dem Original.

### Wie groß sollte mein Glossar sein?

Beginne mit den Begriffen, die bei Abweichungen echte Verwirrung stiften würden. Eine kurze freigegebene Liste, die gepflegt wird, ist nützlicher als eine lange, die niemand geprüft hat.

### Warum ignoriert das Modell einen Glossarbegriff?

Das Glossar kann in einem langen Prompt untergehen, der Begriff kann in anderer grammatischer Form vorkommen, oder zwei Einträge widersprechen sich. Schick weniger, relevante Einträge, sag, dass sie verbindlich sind, und prüfe die Ausgabe per Code.

### Ist ein allgemeiner Chatbot oder ein Übersetzungsdienst besser?

Das hängt vom Sprachpaar und vom Text ab. Übersetze dieselbe repräsentative Seite mit beiden und lass dann jemanden, der die Zielsprache liest, sie vergleichen, ohne zu wissen, welche welche ist.
