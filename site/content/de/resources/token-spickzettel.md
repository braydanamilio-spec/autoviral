---
id: tokens
title: Token-Spickzettel zum Ausdrucken
description: Eine Seite mit Token-Faustregeln, einer Größentabelle und einer Checkliste mit zehn Punkten, um weniger Tokens zu verbrauchen.
date: 2026-11-18
---

## Was ein Token ist

- Ein Token ist ein Textbaustein: ein Wort, ein Wortteil, ein Satzzeichen oder ein Stück Code.
- Eingabe-Tokens (was du sendest) und Ausgabe-Tokens (was das Modell schreibt) werden beide gezählt.
- Kontextfenster = die maximale Tokenzahl, die ein Modell in einer Unterhaltung verarbeiten kann, Eingabe und Ausgabe zusammen.

## Faustregeln (englischer Text)

| Posten | Ungefähre Tokens |
| --- | --- |
| 1 Token | etwa 4 Zeichen oder 0,75 Wörter |
| 100 Wörter | 130 bis 140 |
| 1 Seite (500 Wörter) | 650 bis 700 |
| 1.000 Wörter | 1.300 bis 1.400 |

Andere Sprachen (Deutsch liegt meist darüber), Code und stark formatierte Daten brauchen in der Regel mehr. Genaue Zahlen liefert der Token-Zähler deines Anbieters.

## Spar-Checkliste

- [ ] Ich starte einen neuen Chat, wenn das Thema wechselt.
- [ ] Ich verlange ein konkretes Ausgabeformat und eine Länge.
- [ ] Ich füge nur den relevanten Teil eines Dokuments ein.
- [ ] Ich habe Signaturen, wiederholte Kopfzeilen und Füllmaterial entfernt.
- [ ] Ich habe lange Erklärungen durch eine kurze Stichpunktliste ersetzt.
- [ ] Ich nutze stabile Anweisungen per Prompt Caching erneut, wenn mein Anbieter es unterstützt.
- [ ] Ich verwende für einfache Aufgaben ein kleineres Modell.
- [ ] Ich habe bei wichtigen oder teuren Aufgaben die echte Tokenzahl geprüft.
- [ ] Ich weiß, dass Reasoning und Werkzeugergebnisse zusätzliche Tokens erzeugen können.
- [ ] Ich lasse lange Verläufe zusammenfassen, bevor ich weitermache.

## Merke

Weniger, aber bessere Tokens: Ein fokussierter Prompt kostet meist weniger und liefert die bessere Antwort.
