---
id: caching
title: Checkliste Prompt Caching zum Ausdrucken
description: Eine Checkliste vor dem Start, mit der du Prompts so aufbaust, dass Wiederholtes genutzt wird und deine KI-Kosten niedrig bleiben.
date: 2026-11-20
---

## Passt Caching zu diesem Prompt?

- [ ] Derselbe lange Text (Anweisungen, Dokumente, Beispiele) wird oft gesendet.
- [ ] Anfragen kommen häufig genug, um den Cache vor dem Ablauf wiederzuverwenden.
- [ ] Der Prompt ist länger als die Mindestlänge des Anbieters für Caching.

Treffen alle drei Punkte zu, hilft Caching wahrscheinlich.

## Aufbau

- [ ] Stabiler Inhalt steht zuerst: Anweisungen, Referenzmaterial, Beispiele.
- [ ] Veränderlicher Inhalt steht zuletzt: die aktuelle Frage des Nutzers.
- [ ] Keine Zeitstempel, Nutzernamen oder Zufalls-IDs weit oben.
- [ ] Werkzeuge, Beispiele und Dokumente stehen immer in derselben Reihenfolge.
- [ ] Ich vermeide kleine Formulierungsänderungen im stabilen Teil.

## Prüfen

- [ ] Ich habe den Nutzungsbericht gelesen: Cache-Schreibzugriffe, Cache-Lesezugriffe und normale Eingabe-Tokens.
- [ ] Die Cache-Lesezugriffe liegen bei der zweiten und allen weiteren Anfragen über null.
- [ ] Sind sie null, vergleiche ich zwei aufeinanderfolgende Prompts, um den ersten Unterschied zu finden.

## Das Präfix-Bild

```
[ stabil ]      System-Anweisungen
[ stabil ]      Referenzdokumente
[ stabil ]      Beispiele
[ veränderlich ] aktuelle Frage   <- nur dieser Teil ist neu
```

## Hinweise

- Preise, Mindestlängen und Lebensdauern ändern sich. Prüfe die aktuelle Dokumentation deines Anbieters.
- Caching ändert Antworten nicht. Es ändert, wie wiederholte Eingaben verarbeitet und abgerechnet werden.
