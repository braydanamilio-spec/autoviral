---
id: claude-code
title: Claude Code Spickzettel für Einsteiger (druckbar)
description: Schritte für die erste Sitzung, wichtige Slash-Befehle, sichere Gewohnheiten und ein Prompt-Muster für Programmieraufgaben.
date: 2026-11-24
---

## Erste Sitzung

- [ ] Das Projekt liegt in einem Git-Repository und ist committet.
- [ ] Ich habe Claude Code nach der offiziellen, aktuellen Anleitung installiert.
- [ ] Ich habe es mit `claude` im Projektordner gestartet.
- [ ] Ich habe zuerst einen reinen Lese-Überblick über das Projekt angefordert.
- [ ] Ich habe `/init` ausgeführt und die erzeugte CLAUDE.md angepasst.
- [ ] Ich habe eine kleine Änderung gemacht und den Diff geprüft.

## Befehle (mit `/help` siehst du die aktuelle Liste)

| Befehl | Zweck |
| --- | --- |
| `/help` | Befehle auflisten |
| `/init` | Eine erste CLAUDE.md erstellen |
| `/clear` | Für eine neue Aufgabe frisch beginnen |
| `/compact` | Eine lange Sitzung zusammenfassen |
| `/model` | Ein Modell auswählen |

## Prompt-Muster für Code

```
Ziel: [was soll funktionieren]
Symptom oder Kontext: [was passiert aktuell]
Dateien: [relevante Pfade]
Grenzen: [was nicht angefasst werden darf]
Prüfung: [welche Tests oder Befehle laufen sollen]
```

Bei großen Aufgaben ergänze: „Schlage zuerst einen Plan vor. Bearbeite noch nichts.“

## Sicherheit

- [ ] Vor großen Änderungen committen; für Experimente einen Branch nutzen.
- [ ] Jeden Befehl vor der Freigabe lesen, besonders Löschen, sudo und Installationen.
- [ ] Keine Geheimnisse in Dateien, die das Werkzeug lesen kann; Umgebungsvariablen nutzen.
- [ ] Tests ausführen und `git diff` lesen, bevor ich committe.
- [ ] Vorsicht bei nicht vertrauenswürdigem Text aus Issues und Webseiten.

## Kontext schlank halten

- [ ] `/clear` zwischen unabhängigen Aufgaben.
- [ ] `/compact`, wenn eine lange Aufgabe einen sperrigen Verlauf hat.
- [ ] Die CLAUDE.md kurz und korrekt halten.

Befehle und Funktionen ändern sich. Maßgeblich ist die offizielle Dokumentation.
