---
id: tokens
title: KI-Tokens erklärt: Mythen, Fakten und wie du sie zählst
description: Was ein KI-Token ist, wie du es abschätzt (etwa 4 Zeichen oder 0,75 Wörter) und sechs Mythen, die Chats teurer machen, mit durchgerechneten Zählbeispielen.
date: 2026-11-18
updated: 2026-12-02
verified: 2026-12-02
format: myth-fact
tags: Tokens | Kontextfenster | Kosten | Prompt Caching | Zählen
value: Sechs verbreitete Token-Mythen, jeweils mit einer nachrechenbaren Zählung, dazu eine Checkliste mit zehn Punkten zum Sparen.
image: /img/resources/tokens-cheat-sheet.svg
image_alt: Balkendiagramm, das Eingabe-Tokens zeigt, die über drei Runden eines Chats von 3.050 auf 3.750 wachsen, mit der Token-Faustregel für Englisch.
---

Eine Freundin fügt einen dreiseitigen Bericht in einen Chat ein und stellt drei kurze Fragen. Sie glaubt, ein paar hundert Tokens verbraucht zu haben. In vielen Chat-Setups hat sie rund 10.200 Eingabe-Tokens gesendet, weil jede Runde den Bericht erneut mitgeschickt hat. Die Zahlen unten sind ein Beispiel mit genannten Annahmen, keine Messung eines bestimmten Produkts.

![Eingabe-Tokens wachsen mit jeder Runde eines Chats|Beispiel: ein Bericht mit 3.000 Tokens plus drei kurze Fragen. Veranschaulichung, keine Messung.](/img/resources/tokens-cheat-sheet.svg)

Diese Seite geht sechs Mythen über Tokens durch. Zu jedem gibt es den Fakt, eine Zählung zum Nachrechnen und wie du es selbst prüfst. Am Ende steht eine druckbare Checkliste.

## Zuerst: Was ein Token ist

Ein Token ist ein Textbaustein, den das Modell liest oder schreibt. Es kann ein ganzes Wort sein, ein Wortteil, ein Satzzeichen oder ein Stück Code. Ein Programm namens Tokenizer zerschneidet deinen Text in diese Bausteine, bevor das Modell ihn sieht. In unserem [LLM-Leitfaden in einfacher Sprache](@guide:llm-explained) siehst du, wo das hineinpasst.

Für normales Englisch reicht eine grobe Regel zum Planen:

| Posten | Ungefähre Tokens |
| --- | --- |
| 1 Token | etwa 4 Zeichen oder 0,75 Wörter |
| 100 Wörter | 130 bis 140 |
| 1 Seite (500 Wörter) | 650 bis 700 |
| 1.000 Wörter | 1.300 bis 1.400 |

Das sind Schätzungen. Genaue Zahlen hängen vom Modell ab, weil jede Modellfamilie ihren eigenen Tokenizer hat.

## Mythos 1: „Ein Token ist ein Wort“

**Fakt:** Ein Token ist oft kleiner oder größer als ein Wort. Häufige kurze Wörter sind meist ein Token. Lange oder seltene Wörter zerfallen in mehrere Teile. Zahlen, Emoji und Code zerfallen oft stark.

**So zählst du:** Nimm 1.000 englische Wörter. Bei 0,75 Wörtern pro Token teilst du: 1.000 / 0,75 = etwa 1.333 Tokens. Das passt zur Tabelle.

**So prüfst du es:** Füge deinen eigenen Text in den Token-Zähler deines Anbieters ein. Anthropic dokumentiert das [Token-Zählen](https://docs.anthropic.com/en/docs/build-with-claude/token-counting), und OpenAI bietet für seine Modelle eine [Tokenizer-Seite](https://platform.openai.com/tokenizer).

## Mythos 2: „Nur das, was ich tippe, zählt“

**Fakt:** Beide Seiten zählen: Eingabe-Tokens (was du sendest) und Ausgabe-Tokens (was das Modell schreibt). Anbieter berechnen sie meist getrennt. Die tatsächlichen Preise findest du auf der aktuellen Preisseite deines Anbieters.

**So zählst du:** Du sendest ein Briefing mit 500 Wörtern (etwa 675 Tokens) und bekommst eine Antwort mit 800 Wörtern (etwa 1.075 Tokens). Diese Runde hat insgesamt etwa 1.750 Tokens verbraucht, und mehr als die Hälfte davon war die Antwort.

**So prüfst du es:** Die meisten APIs liefern pro Aufruf ein Nutzungsfeld mit den Zahlen für Eingabe und Ausgabe. In einer Chat-App suchst du nach einer Nutzungs- oder Kontextanzeige, falls es eine gibt.

## Mythos 3: „Jede neue Nachricht beginnt bei null“

**Fakt:** Das Modell hat zwischen Aufrufen kein Gedächtnis. Damit eine Unterhaltung weitergeht, sendet die App frühere Nachrichten erneut. Deshalb wird jede Runde tendenziell größer als die davor.

**Durchgerechnetes Beispiel (unsere Annahmen):** Ein Bericht mit 3.000 Tokens. Jede Frage hat 50 Tokens. Jede Antwort hat 300 Tokens. Die App sendet jede Runde alles erneut und kürzt den Verlauf nicht.

| Runde | Was gesendet wird | Eingabe-Tokens | Ausgabe |
| --- | --- | --- | --- |
| 1 | Bericht + Frage | 3.050 | 300 |
| 2 | Runde 1 (Eingabe + Antwort) + neue Frage | 3.400 | 300 |
| 3 | Runde 2 (Eingabe + Antwort) + neue Frage | 3.750 | 300 |
| Summe | | 10.200 | 900 |

Wenn du einen frischen Chat nur mit dem einen Abschnitt begonnen hättest, den du brauchst (sagen wir 500 Tokens), würden drei Runden weit weniger kosten. Manche Apps kürzen oder komprimieren alte Nachrichten, deine echten Summen können also abweichen.

**So prüfst du es:** Rufe die API zweimal auf und vergleiche die gemeldeten Eingabezahlen, oder beobachte die Kontextanzeige, falls deine App eine hat.

## Mythos 4: „Ein größeres Kontextfenster heißt, ich sollte es füllen“

**Fakt:** Das Kontextfenster ist das Maximum, das ein Modell in einer Unterhaltung verarbeiten kann, Eingabe und Ausgabe zusammen. Es ist eine Grenze, kein Ziel. Ein volleres Fenster kostet mehr und ist langsamer, und die relevante Passage kann zwischen dem Rest untergehen. Die [Dokumentation zu Kontextfenstern](https://platform.claude.com/docs/en/build-with-claude/context-windows) von Anthropic erklärt, was das Fenster füllt. Unser [Leitfaden zum Kontextfenster](@guide:context) behandelt die praktische Seite.

**So zählst du:** Angenommen, dein Fenster hat 200.000 Tokens. Ein Buch mit 600 Seiten bei etwa 650 Tokens pro Seite sind etwa 390.000 Tokens. Es passt nicht hinein. Ein Kapitel mit 10 Seiten (etwa 6.500 Tokens) passt locker und liefert meist eine schärfere Antwort.

**So prüfst du es:** Stelle eine Frage, deren Antwort mitten in einem langen eingefügten Text steht, und sieh nach, ob das Modell sie findet. Wiederhole es dann nur mit dem relevanten Teil.

## Mythos 5: „Andere Sprachen und Code kosten das Gleiche“

**Fakt:** Die Regel mit 4 Zeichen gilt für englische Prosa. Viele andere Sprachen, Quellcode, JSON und Tabellen brauchen für dieselbe Bedeutung meist mehr Tokens. Wie groß der Unterschied ist, hängt vom Tokenizer ab, deshalb nennen wir keinen festen Faktor.

**So zählst du:** Rate nicht. Nimm denselben Absatz in zwei Sprachen und schicke beide durch den Zähler. Vergleiche die Summen.

**So prüfst du es:** Zähle immer deine echten Daten, wenn die Aufgabe groß ist oder sich wiederholt.

## Mythos 6: „Reasoning und Werkzeuge sind kostenlos“

**Fakt:** Manche Modelle verbrauchen Tokens für internes Reasoning vor der sichtbaren Antwort. Auch Werkzeugaufrufe und ihre Ergebnisse landen im Kontext. Lies in der Dokumentation deines Anbieters nach, wie das für dein Modell abgerechnet und gezählt wird.

**So zählst du:** Ein Agent, der ein Suchwerkzeug fünfmal aufruft, mit je etwa 800 Tokens pro Ergebnis, fügt etwa 4.000 Tokens hinzu, bevor er irgendetwas schreibt. In unserem [Leitfaden zu KI-Agenten](@guide:agents) siehst du, wie Schleifen wachsen.

**So prüfst du es:** Lies die Nutzungsfelder nach einem Lauf mit Werkzeugen, nicht nur den sichtbaren Text.

## Häufige Fehler

- Nur anhand der sichtbaren Antwort schätzen und den erneut gesendeten Verlauf vergessen.
- Ein ganzes Dokument einfügen, wenn ein Abschnitt reicht.
- Einen Chat tagelang für unzusammenhängende Themen offen halten.
- Der Regel mit 4 Zeichen bei Code, Tabellen oder nicht englischem Text vertrauen.
- Tokens so hart kürzen, dass dem Prompt Kontext fehlt, den das Modell braucht. Weniger Tokens sind nicht immer besser; weniger, bessere Tokens sind es.

## Tiefer einsteigen

**Tokenizer unterscheiden sich:** Derselbe Text ergibt bei verschiedenen Modellen unterschiedliche Zahlen, ein auf einem Tokenizer aufgebautes Budget kann bei einem anderen danebenliegen. Zähle mit dem Tokenizer des Modells, das du aufrufen wirst.

**Caching ändert den Preis wiederholter Eingabe:** Wenn du bei jedem Aufruf dieselben langen Anweisungen oder dasselbe Dokument sendest, kann [Prompt Caching](@guide:caching) die Kosten des wiederholten Teils senken. Unterstützung, Mindestgrößen und Zeitlimits unterscheiden sich je nach Anbieter, lies also die aktuelle Dokumentation. Siehe die [Dokumentation zu Prompt Caching von Anthropic](https://docs.anthropic.com/en/docs/build-with-claude/prompt-caching).

**Retrieval statt Einfügen:** Wenn die Quelle groß ist, sendet [Retrieval (RAG)](@guide:rag) nur die Passagen, die für die jeweilige Frage wichtig sind.

**Modellwahl:** Für einfache Aufgaben reicht oft ein kleineres Modell. Unser [Leitfaden zur Modellwahl](@guide:choosing-an-ai-model) hat eine Entscheidungsmethode.

**Wann dieser Rat nicht gilt:** Wenn du einen Chat-Tarif mit Pauschalpreis nutzt und nie eine API aufrufst, zahlst du vielleicht nicht pro Token. Das Kontextlimit und die Geschwindigkeit gelten trotzdem.

## Häufige Fragen

### Wie viele Tokens sind 1.000 Wörter?

Bei englischer Prosa etwa 1.300 bis 1.400. Nimm es als Schätzung und zähle mit dem Tool deines Anbieters, wenn es darauf ankommt.

### Zahle ich für Tokens, die ich nicht sehe?

Möglicherweise. Erneut gesendeter Verlauf, System-Anweisungen, Werkzeugergebnisse und Reasoning können alle zählen. Prüfe die Nutzungsfelder, die dein Anbieter zurückgibt.

### Gibt ein kürzerer Prompt immer eine bessere Antwort?

Nein. Streiche Wiederholtes und Irrelevantes, aber behalte die Fakten, die das Modell nicht wissen kann. Unser [Leitfaden zu Prompt-Gewohnheiten](@guide:prompts) zeigt, was du behalten solltest.

### Warum wird mein langer Chat mit der Zeit schlechter?

Der Kontext füllt sich mit altem Material, und wichtige Fakten können untergehen. Fasse den Verlauf zusammen und beginne dann einen neuen Chat mit der Zusammenfassung.

### Ist ein Token in jedem Modell gleich?

Nein. Jede Modellfamilie hat ihren eigenen Tokenizer und ihre eigenen Zählregeln.

## Quellen

Zuletzt geprüft: 2026-12-02.

- [Anthropic: token counting](https://docs.anthropic.com/en/docs/build-with-claude/token-counting)
- [Anthropic: context windows](https://platform.claude.com/docs/en/build-with-claude/context-windows)
- [Anthropic: prompt caching](https://docs.anthropic.com/en/docs/build-with-claude/prompt-caching)
- [OpenAI: tokenizer tool](https://platform.openai.com/tokenizer)

## Verwandte Themen

- [Was sind Tokens? Der ganze Artikel](@guide:tokens)
- [Kontextfenster erklärt](@guide:context)
- [Prompt Caching erklärt](@guide:caching)
- [Prompt-Analyse: von schlecht zu gut](@res:prompts)
- [RAG für Einsteiger](@guide:rag)

## Druckbare Checkliste {#print}

### Was ein Token ist

- [ ] Ein Token ist ein Textbaustein: ein Wort, ein Wortteil, ein Satzzeichen oder ein Stück Code.
- [ ] Eingabe-Tokens (was ich sende) und Ausgabe-Tokens (was das Modell schreibt) werden beide gezählt.
- [ ] Kontextfenster = die maximale Tokenzahl in einer Unterhaltung, Eingabe und Ausgabe zusammen.

### Faustregel (englischer Text)

- [ ] 1 Token sind etwa 4 Zeichen oder 0,75 Wörter.
- [ ] 100 Wörter sind 130 bis 140 Tokens; 1 Seite (500 Wörter) sind 650 bis 700; 1.000 Wörter sind 1.300 bis 1.400.
- [ ] Andere Sprachen, Code und stark formatierte Daten brauchen meist mehr; für genaue Zahlen nutze ich den Token-Zähler meines Anbieters.

### Sparen

- [ ] Ich beginne einen neuen Chat, wenn das Thema wechselt.
- [ ] Ich bitte um ein bestimmtes Ausgabeformat und eine bestimmte Länge.
- [ ] Ich füge nur den relevanten Teil eines Dokuments ein.
- [ ] Ich habe Signaturen, wiederholte Kopfzeilen und Textbausteine entfernt.
- [ ] Ich habe lange Erklärungen durch eine kurze Stichpunktliste ersetzt.
- [ ] Ich nutze stabile Anweisungen mit Prompt Caching wieder, wenn mein Anbieter es unterstützt.
- [ ] Ich nutze für einfache Aufgaben ein kleineres Modell.
- [ ] Ich habe bei wichtigen oder teuren Aufgaben die echte Token-Zahl geprüft.
- [ ] Ich weiß, dass Reasoning und Werkzeugergebnisse Tokens hinzufügen können.
- [ ] Ich habe das Modell gebeten, lange Verläufe zusammenzufassen, bevor es weitergeht.

### Merke

- [ ] Weniger, bessere Tokens: Ein fokussierter Prompt kostet meist weniger und liefert eine bessere Antwort.
