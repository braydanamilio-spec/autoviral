---
id: rag
title: RAG-Start-Checkliste zum Ausdrucken
description: Eine Schritt-für-Schritt-Checkliste, um dein erstes Retrieval-Augmented-Generation-Projekt zu planen, zu bauen und zu testen.
date: 2026-11-22
---

## Entscheiden

- [ ] Das Material ist zu groß, um es in jeden Prompt einzufügen.
- [ ] Ich habe einen kleinen, echten Anwendungsfall gewählt (zum Beispiel ein FAQ oder ein Handbuch).
- [ ] Ich weiß, wer welche Dokumente sehen darf (Zugriffsregeln).

## Wissen vorbereiten

- [ ] Dokumente gesammelt und bereinigt (Menüs und Dubletten entfernt).
- [ ] In Chunks entlang von Überschriften und Absätzen geteilt, mit etwas Überlappung.
- [ ] Jeder Chunk behält Titel und Quelle, damit er zitiert werden kann.
- [ ] Embeddings mit einem Embedding-Modell erzeugt, das für Chunks und Fragen gleich ist.
- [ ] Chunks und Embeddings in einem Index gespeichert (Vektorspeicher oder Datenbank mit Vektorsuche).

## Antworten

- [ ] Die Frage wird mit demselben Modell eingebettet.
- [ ] Die besten 3 bis 5 Chunks werden abgerufen (Hybridsuche für exakte Begriffe ausprobieren).
- [ ] Der Prompt sagt: nur aus den Passagen antworten, [n] zitieren, melden, wenn nichts gefunden wurde.

## Testen

- [ ] 20 Testfragen mit bekannten Antworten und Quellseiten.
- [ ] Jedes Ergebnis als richtig, teilweise richtig oder falsch markiert.
- [ ] Bei jedem Fehler notiert: Retrieval-Problem oder Generierungsproblem.
- [ ] Ich ändere immer nur eins: Chunk-Größe, Hybridsuche, Re-Ranking, Prompt.

## Starten

- [ ] Quellen sind für Nutzer sichtbar.
- [ ] Es gibt einen Weg, eine schlechte Antwort zu melden.
- [ ] Alte Dokumentversionen sind entfernt oder gekennzeichnet.
- [ ] Datenschutzrichtlinien aller beteiligten Anbieter sind geprüft.

## Prompt für den Antwortschritt

```
Beantworte die Frage ausschließlich anhand der folgenden Passagen.
Enthalten die Passagen die Antwort nicht, sage, dass du sie nicht finden konntest.
Nenne nach jeder Aussage die Nummer der Passage, etwa [2].
```
