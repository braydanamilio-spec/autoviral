---
id: ai-regex
title: Einen Regex mit KI schreiben und vor der Nutzung testen
seo_title: Regex mit KI schreiben und vor der Nutzung testen
description: Bitte die KI richtig um einen Regex und teste ihn mit Python: Treffer- und Ablehnungsfälle, versteckte Fallen und ein Timeout für langsame Muster.
order: 224
category: prompting
tags: Regex|Programmieren mit KI|KI-Qualität
tagkeys: regex|ai-coding|ai-testing
flow: Format beschreiben>Beispiele auflisten>Muster anfordern>Tests ausführen>Schlimmsten Fall messen
glance: Frag mit=Beispielen für Treffer und Ablehnung|Prüfe mit=re.fullmatch|Achte auf=langsames Backtracking
anchors: Regex mit KI schreiben|KI Regex Generator|Regex testen|Regex aus einem Prompt
sources: Python-Doku: Modul re|https://docs.python.org/3/library/re.html;;OWASP: Regular expression Denial of Service|https://community.owasp.org/attacks/Regular_expression_Denial_of_Service_-_ReDoS;;Claude: Best Practices für Prompts|https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices
related: prompts, prompt-engineering-guide, vibe-coding-checklist, llm-eval, hallucination
level: Einsteiger
value: Ein lauffähiges Testgerüst nur mit der Standardbibliothek, das einen plausiblen Regex zeigt, der zwei abzulehnende Eingaben akzeptiert, plus ein Timeout-Test, der ein ausuferndes Muster erwischt.
format: mini-project
opening: command-or-code
date: 2027-02-17
publish_at: 2027-02-17T09:00
verified: 2026-12-05
code_test: run
approved: 2026-12-05 owner standing rule 2026-12-04: web articles publish when QA passes; translation reviewed by a separate AI agent (owner decision 2026-12-05 relayed by coordinating session: no native review)
---

```text
^ORD-\d{4}-\d{4}$
```

Diese Zeile sieht wie ein korrektes Muster für einen Bestellcode wie `ORD-2026-0042` aus. In Python mit `re.match` akzeptiert es aber auch den Code mit nachfolgendem Zeilenumbruch und einen mit arabisch-indischen Ziffern getippten Code. Die kurze Antwort auf die Frage, **wie man einen Regex mit KI schreibt**, lautet also: Gib der KI das genaue Format plus Beispiele, die passen müssen und nicht passen dürfen, bitte um ein Muster für deine Sprache und führe diese Beispiele dann als Tests aus, bevor das Muster echte Daten berührt. Miss außerdem die Laufzeit gegen eine lange Eingabe, die beinahe passt.

Diese Anleitung baut den Test in einer einzigen Python-Datei. Sie nutzt nur die Standardbibliothek und braucht kein Netzwerk.

## Warum ein Regex von der KI einen Test braucht

Ein regulärer Ausdruck ist dicht gepackt. Ein einziges Zeichen ändert, was er akzeptiert, und ein falsches Muster löst meist keinen Fehler aus. Es lässt einfach schlechte Daten durch oder verwirft gute. Ein KI-Assistent kann ein Muster erzeugen, das sich gut liest und deine Regeln trotzdem verfehlt, so wie er auch eine [falsche Tatsache mit voller Überzeugung](@guide:hallucination) äußern kann. Regeln, die du ihm nie gesagt hast, kann er nicht kennen.

Die gute Nachricht: Ein Regex gehört zu den Dingen, die sich am leichtesten überprüfen lassen. Für jede Eingabe lautet die Antwort Ja oder Nein. Du musst der Erklärung, die mit dem Muster kommt, nicht vertrauen. Du brauchst Testfälle.

## Schritt 1: Die Regeln vor dem Prompt aufschreiben

Nimm dir eine Minute und schreib das Format in klaren Sätzen auf. Für den Bestellcode:

- Er beginnt mit den Großbuchstaben `ORD`.
- Dann folgen ein Bindestrich, vier Ziffern, ein Bindestrich und vier Ziffern.
- Ziffern heißt ausschließlich 0 bis 9.
- Davor und danach darf nichts stehen, auch keine Leerzeichen und Zeilenumbrüche.

Liste dann Beispiele für beide Seiten auf. Die Ablehnungen sind am wichtigsten, weil ein Muster, das alles akzeptiert, jedes positive Beispiel besteht.

| Eingabe | Soll passen | Geprüfte Regel |
| --- | --- | --- |
| `ORD-2026-0042` | Ja | Normalfall |
| leerer Text | Nein | Nichts eingegeben |
| `ORD-2026-42` | Nein | Zu wenige Ziffern |
| `ORD-2026-00421` | Nein | Zu viele Ziffern |
| `ord-2026-0042` | Nein | Kleinbuchstaben |
| `ORD-2026-0042` plus ein Leerzeichen | Nein | Nachfolgende Zeichen |
| `ORD-2026-0042` plus ein Zeilenumbruch | Nein | Nachfolgender Umbruch |
| Arabisch-indische Ziffern | Nein | „Ziffer“ weiter als 0-9 |

## Schritt 2: Die KI fragen

Sag, welche Sprache oder welches Werkzeug das Muster ausführen wird, weil sich Regex-Dialekte unterscheiden. Ein für JavaScript geschriebenes Muster kann sich in Python, in einer Datenbank oder in einem Texteditor anders verhalten.

```text
Schreibe einen regulären Ausdruck für Python 3, verwendet mit re.fullmatch.
Format: ORD, Bindestrich, 4 Ziffern, Bindestrich, 4 Ziffern. Ziffern sind nur ASCII 0-9.
Muss passen: ORD-2026-0042, ORD-1999-0000
Darf NICHT passen: ORD-2026-42, ord-2026-0042, "ORD-2026-0042 " (Leerzeichen am Ende)
Vermeide verschachtelte Wiederholungen. Erkläre jeden Teil in einer Zeile.
Nenne danach fünf weitere Eingaben, die dein Muster brechen könnten.
```

Der [Prompting-Leitfaden von Anthropic](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices) beschreibt Beispiele als eine der zuverlässigsten Methoden, die Ausgabe zu steuern, und schlägt vor, das Modell zu bitten, seine Antwort anhand von Testkriterien zu prüfen. Das hilft, aber wenn das Modell sich selbst prüft, ist das kein Test. Die letzte Zeile des Prompts ist nur eine Quelle für zusätzliche Fallideen. Die erwartete Antwort für jeden Fall legst du selbst fest. Mehr zum Strukturieren von Anfragen findest du unter [bessere Prompts schreiben](@guide:prompts), oder entwirf einen im [KI-Prompt-Builder](/de/apps/prompt-builder/).

Füge keine echten Kundendatensätze als Beispiele ein. Erfinde Werte mit derselben Form, wie es die [Checkliste zur sicheren KI-Nutzung](@res:safety) für private Daten allgemein rät.

## Schritt 3: Die Tests ausführen

In der folgenden Datei ist `DRAFT` ein Muster, **von Hand geschrieben, um eine plausible erste Antwort zu veranschaulichen**. Kein Modell hat es erzeugt, und es sagt nichts über irgendein Produkt aus. Ersetze es durch das, was dein Assistent zurückgibt. Speichere die Datei als `regex_test.py` und führe `python3 regex_test.py` aus.

```python
import re
import subprocess
import sys

# DRAFT is a hand-written example of a plausible first answer, not real model output.
DRAFT = r"^ORD-\d{4}-\d{4}$"
FIXED = r"ORD-[0-9]{4}-[0-9]{4}"

# (text, should_match)
CASES = [
    ("ORD-2026-0042", True),
    ("ORD-1999-0000", True),
    ("", False),
    ("ORD-2026-42", False),
    ("ORD-2026-00421", False),
    ("ord-2026-0042", False),
    ("ORD-2026-0042 ", False),
    ("ORD-2026-0042\n", False),
    ("ORD-٢٠٢٦-0042", False),  # Arabic-Indic digits
    ("xORD-2026-0042", False),
]


def failures(pattern, whole=False):
    rx = re.compile(pattern)
    check = rx.fullmatch if whole else rx.match
    return [text for text, want in CASES if bool(check(text)) != want]


def finishes(pattern, text, seconds=2.0):
    """Run the match in a child process so a runaway pattern can be stopped."""
    child = "import re, sys; re.fullmatch(sys.argv[1], sys.argv[2])"
    try:
        subprocess.run([sys.executable, "-c", child, pattern, text],
                       check=True, timeout=seconds)
        return True
    except subprocess.TimeoutExpired:
        return False


print("draft fails on:", [ascii(t) for t in failures(DRAFT)])
print("fixed fails on:", [ascii(t) for t in failures(FIXED, whole=True)])

RISKY = r"(\w+\s?)+"
SAFER = r"\w+(?:\s\w+)*"
attack = "a" * 40 + "!"
print("risky finishes:", finishes(RISKY, attack))
print("safer finishes:", finishes(SAFER, attack))

assert len(failures(DRAFT)) == 2
assert failures(FIXED, whole=True) == []
assert not finishes(RISKY, attack)
assert finishes(SAFER, attack)
assert re.fullmatch(SAFER, "red blue green")
assert not re.fullmatch(SAFER, "red  blue")
assert not re.fullmatch(SAFER, "red ")
```

Es gibt aus:

```text
draft fails on: ["'ORD-2026-0042\\n'", "'ORD-\\u0662\\u0660\\u0662\\u0666-0042'"]
fixed fails on: []
risky finishes: False
safer finishes: True
```

Der Lauf dauert etwa zwei Sekunden, weil das riskante Muster durch das Timeout gestoppt wird.

## Schritt 4: Die zwei Fehlschläge lesen

**Der Zeilenumbruch.** Die [Python-Dokumentation](https://docs.python.org/3/library/re.html) sagt, dass `$` am Ende der Zeichenkette passt oder direkt vor einem Zeilenumbruch am Ende. Deshalb akzeptiert `^...$` mit `re.match` einen Code, der einen Umbruch mitbringt. `re.fullmatch` verlangt, dass die ganze Zeichenkette passt, und genau das braucht ein Validator.

**Die Ziffern.** Dieselbe Dokumentation sagt, dass bei Textmustern `\d` auf jede Unicode-Dezimalziffer passt, nicht nur auf 0 bis 9. Schreib `[0-9]` oder übergib das Flag `re.ASCII`, wenn ein nachgelagertes System schlichte Ziffern erwartet.

Keiner der beiden Fehlschläge ist sichtbar, wenn du nur den Normalfall ausprobierst. Beide tauchen auf, weil die Fallliste aus den Regeln geschrieben wurde und nicht aus dem Muster.

Wenn du Unicode-Ziffern tatsächlich willst, ändere den erwarteten Wert in der Fallliste. Der Test hält deine Entscheidung fest; er trifft sie nicht für dich.

## Schritt 5: Den schlimmsten Fall messen

Manche Muster sind korrekt und trotzdem gefährlich. Viele Regex-Engines arbeiten mit Backtracking: Wenn ein Abgleich scheitert, probieren sie andere Wege, den Text aufzuteilen. Die [OWASP-Seite zu ReDoS](https://community.owasp.org/attacks/Regular_expression_Denial_of_Service_-_ReDoS) erklärt, dass bei bestimmten Mustern die Zahl der Pfade exponentiell mit der Eingabelänge wächst. Ihr Warnzeichen ist eine wiederholte Gruppe, die eine weitere Wiederholung enthält, oder sich überlappende Alternativen, etwa `(a+)+$`.

`(\w+\s?)+` hat diese Form. Das Leerzeichen ist optional, sodass eine Buchstabenfolge auf sehr viele Arten zwischen den Durchläufen der Gruppe aufgeteilt werden kann. Mit 40 Buchstaben gefolgt von `!` wurde der Abgleich innerhalb der erlaubten zwei Sekunden nicht fertig. Die Neufassung `\w+(?:\s\w+)*` verlangt vor jedem neuen Wort ein Trennzeichen, was die Mehrdeutigkeit beseitigt.

Die beiden Muster sind nicht identisch. Das riskante akzeptiert ein nachfolgendes Leerzeichen, das sicherere nicht. Immer wenn du ein Muster aus Geschwindigkeitsgründen ersetzt, führe die Treffer- und Ablehnungsfälle erneut aus, um zu sehen, was sich sonst geändert hat.

Ein Timeout-Test ist ein Hinweis zu den Eingaben, die du probiert hast, kein Beweis. Probiere lange Folgen jeder Zeichenklasse, die dein Muster wiederholt, jeweils mit einem Zeichen am Ende, das das Scheitern erzwingt.

## Um eine Reparatur bitten, nicht um einen neuen Versuch

Wenn ein Fall scheitert, schick das Muster, die fehlschlagende Eingabe, was passiert ist und was du erwartet hast zurück:

```text
Muster: ^ORD-\d{4}-\d{4}$  verwendet mit re.match
Eingabe: "ORD-2026-0042\n"  erhalten: Treffer  erwartet: kein Treffer
Behebe nur das und erkläre, welcher Teil es verursacht hat.
```

Führe nach der Reparatur **alle** Fälle erneut aus. Eine Korrektur für eine Eingabe kann eine andere kaputt machen. Das ist dieselbe Gewohnheit wie [einen Prompt zu testen, bevor man ihn ändert](@guide:llm-eval), nur billiger, weil die Bewertung exakt ist.

Bewahre die Fälle neben dem Code auf. Wenn später jemand das Muster bearbeitet, werden die alten Regeln weiterhin geprüft. Wenn du in deinem Projekt einen Coding-Assistenten nutzt, zeigt die [Claude-Code-Anleitung für Einsteiger](@guide:claude-code), wie du ihn eine solche Datei für dich ausführen lässt; lies seine Änderungen an den Fällen so sorgfältig wie seine Änderungen am Muster.

## Wenn ein Regex das falsche Werkzeug ist

Verwende einen Parser oder eine Bibliothek, wenn die Eingabe verschachtelt ist oder eine veröffentlichte Grammatik hat, etwa HTML, JSON oder CSV mit Feldern in Anführungszeichen. Bei Datumsangaben kann ein Muster die Form prüfen, aber nicht, dass es den 30. Februar nicht gibt; parse den Wert mit `datetime`. Bei E-Mail-Adressen sagt dir eine lockere Formprüfung plus eine Bestätigungsnachricht mehr als ein sehr langes Muster.

## Zur Vertiefung

**Escaping.** Schreib Python-Muster als Raw-Strings, `r"..."`, damit Backslashes die Regex-Engine unverändert erreichen. Wenn du ein Muster aus Nutzertext zusammensetzt, schick diesen Text durch `re.escape`.

**Längenbegrenzungen.** Prüfe die Länge der Eingabe vor dem Abgleich. Das ist eine billige Grenze dafür, wie schlimm ein langsames Muster werden kann, auch wenn exponentielle Muster schon bei kurzen Eingaben hängen können, wie der Fall mit 40 Buchstaben zeigt.

**Zufällige Eingaben.** Erzeuge über handverlesene Fälle hinaus viele Zeichenketten aus den Zeichen, die dein Format verwendet, und vergleiche den Regex mit einer zweiten, schlichteren Prüfung mit `split` und `isdigit`. Denk daran, dass `isdigit` auch Nicht-ASCII-Ziffern akzeptiert, teste also auch `isascii`.

**Andere Engines.** Dieses Testgerüst prüft nur das Verhalten von Python. Wenn das Muster in einem Browser oder einer Datenbank laufen soll, führe dieselben Fälle dort aus.

## Das Wichtigste in Kürze

- Schreib die Regeln und die Ablehnungsfälle auf, bevor du das Muster der KI liest.
- Validiere mit `re.fullmatch` und nutze `[0-9]`, wenn du ASCII-Ziffern meinst.
- Nimm verschachtelte oder überlappende Wiederholungen als Anlass für einen Timeout-Test.
- Führe nach jeder Änderung, wie klein auch immer, alle Fälle erneut aus.
- Bewahre die Testdatei neben dem Code auf, der das Muster verwendet.

## Häufige Fragen

### Kann ich einem Regex vertrauen, den die KI klar erklärt?

Nicht allein aufgrund der Erklärung. Eine klare Erklärung kann beschreiben, was beabsichtigt war, und nicht, was die Engine tut. Führe Testfälle aus.

### Wie viele Testfälle reichen?

Es gibt keine feste Zahl. Decke jede Regel mit mindestens einer Eingabe ab, die nur diese Regel verletzt, dazu leere Eingabe, zusätzliche Zeichen an beiden Enden und einen langen Beinahe-Treffer.

### Ist es sicher, meine Daten in den Prompt einzufügen?

Verwende erfundene Werte mit derselben Form. Lies die Datenbedingungen des Dienstes, bevor du etwas Echtes teilst, und sieh auf der [Seite zu KI-Inhalten](@page:ai), wie diese Website KI einsetzt.

### Was, wenn ich kein Python verwende?

Die Methode ist dieselbe: eine Liste von Eingaben mit erwarteten Ergebnissen, ausgeführt in der Engine, die das Muster verwenden wird.

Als Nächstes: Übe an einem Format aus deiner eigenen Arbeit. Du bist fertig, wenn du sagen kannst, welche Regel jeder abgelehnte Fall schützt.
