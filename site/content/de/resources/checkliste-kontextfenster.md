---
id: context
title: Checkliste zum Kontextfenster zum Ausdrucken
description: Eine kurze Routine für den Moment, bevor du ein großes Dokument einfügst oder einen langen KI-Chat fortsetzt.
date: 2026-11-19
---

## Bevor du einfügst

- [ ] Brauche ich das ganze Dokument oder nur einen Abschnitt?
- [ ] Habe ich Füllmaterial entfernt (Kopfzeilen, Signaturen, Wiederholungen)?
- [ ] Habe ich Ziel und Ausgabeformat in ein bis zwei Sätzen aufgeschrieben?
- [ ] Steht die Frage direkt beim Material oder wird sie danach wiederholt?

## Während eines langen Chats

- [ ] Ist das Thema noch dasselbe? Wenn nicht, starte einen neuen Chat.
- [ ] Hat das Modell eine frühe Anweisung nicht mehr befolgt? Wiederhole sie.
- [ ] Habe ich mehr als etwa 20 Runden hinter mir? Bitte um eine Zusammenfassung.
- [ ] Lasse ich Platz für eine lange Antwort?

## Die Übergabe-Zusammenfassung in 200 Wörtern

Kopiere diesen Prompt, wenn ein Chat lang wird:

```
Fasse unsere Unterhaltung in unter 200 Wörtern zusammen:
1. Ziel
2. Getroffene Entscheidungen
3. Randbedingungen und Vorlieben
4. Offene Fragen
5. Nächster Schritt
```

Füge das Ergebnis als erste Nachricht in einen neuen Chat ein.

## Was das Fenster füllt

| Bestandteil | Zählt mit? |
| --- | --- |
| System-Anweisungen | Ja |
| Alle früheren Nachrichten | Ja |
| Eingefügte oder angehängte Dateien | Ja |
| Werkzeug- und Suchergebnisse | Ja |
| Die Antwort, die gerade entsteht | Ja |

## Merke

Fenstergrößen unterscheiden sich je nach Modell und Tarif und ändern sich oft. Prüfe die Dokumentation des Modells, das du nutzt.
