---
id: agents
title: Checkliste für KI-Agenten zum Ausdrucken
description: Eine Checkliste, mit der du zwischen Workflow und Agent wählst und einen ersten KI-Agenten sicher an den Start bringst.
date: 2026-11-23
---

## Brauche ich einen Agenten?

- [ ] Ein einzelner Prompt kann die Aufgabe nicht erledigen.
- [ ] Die Schritte hängen davon ab, was unterwegs gefunden wird (sonst nimm einen festen Workflow).
- [ ] Das Ergebnis lässt sich durch Tests, Regeln oder einen Menschen prüfen.

## Die Aufgabe definieren

- [ ] Ein enges Ziel mit klarer Ziellinie.
- [ ] Schriftliche Anweisungen: Ziel, erlaubte Werkzeuge, was bei Unsicherheit zu tun ist.
- [ ] Eine Regel, wann er anhalten und einen Menschen fragen soll.

## Werkzeuge

- [ ] Mit lesenden Werkzeugen beginnen: suchen, lesen, auflisten.
- [ ] Jedes Werkzeug hat einen klaren Namen, eine Beschreibung und eine kleine, fokussierte Aktion.
- [ ] Fehlermeldungen erklären, was als Nächstes zu versuchen ist.
- [ ] Werkzeuge zum Schreiben, Senden und Löschen kommen zuletzt hinzu, falls überhaupt.

## Grenzen und Sicherheit

- [ ] Maximale Schrittzahl, Token-Budget und Zeitlimit sind gesetzt.
- [ ] Menschliche Freigabe für alles Unumkehrbare oder Teure.
- [ ] Text von Webseiten und aus E-Mails gilt als Daten, nicht als Anweisung.
- [ ] Minimaler Zugriff auf Dateien, Konten und Geheimnisse.
- [ ] Vollständiges Protokoll aller Werkzeugaufrufe und Ergebnisse.

## Testen und verbessern

- [ ] 10 bis 20 echte Beispiele mit erwarteten Ergebnissen.
- [ ] Erfolgsquote, Kosten pro Lauf und Fehlerarten verfolgen.
- [ ] Werkzeuge und Anweisungen verbessern, bevor ein größeres Modell gewählt wird.

## Die Schleife

```
Ziel -> Modell entscheidet -> Werkzeug läuft -> Ergebnis zurück ans Modell -> wiederholen, bis fertig
```
