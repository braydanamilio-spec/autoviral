---
id: claude-code
title: Claude Code, erste Sitzung: kommentierter Durchgang und Spickzettel
description: Eine kommentierte erste Claude-Code-Sitzung mit echten Befehlen und Slash-Befehlen, sichere Gewohnheiten, ein Prompt-Muster für Programmieraufgaben und eine druckbare Checkliste.
date: 2026-11-24
updated: 2026-12-02
verified: 2026-12-02
format: session-transcript
tags: Claude Code | Slash-Befehle | CLI | Einsteiger | Coding-Workflow
value: Eine Zeile für Zeile kommentierte erste Sitzung, in der jeder Befehl mit der offiziellen Claude-Code-Dokumentation abgeglichen wurde, plus ein Prompt-Muster und sichere Gewohnheiten.
image: /img/resources/claude-code-cheat-sheet.svg
image_alt: Kommentierte Terminalsitzung mit claude, einer Übersichtsfrage, einem Plan, einer Diff-Prüfung und einem Commit
---

Deine erste Claude-Code-Sitzung dauert etwa zehn Minuten, und der meiste Nutzen kommt aus fünf Handgriffen: in einem sauberen Git-Repository starten, eine schreibgeschützte Frage stellen, vor dem Bearbeiten planen, eine kleine Änderung machen und den Diff lesen. Diese Seite geht eine Beispielsitzung Zeile für Zeile durch und fasst dann die Befehle und Gewohnheiten auf einem Spickzettel zusammen. Befehle und Funktionen ändern sich, deshalb wurde jeder Befehl hier am 2026-12-02 mit der offiziellen Dokumentation abgeglichen.

![Kommentierte erste Sitzung: claude, Übersichtsfrage, /init, Plan, kleine Änderung, /diff, Commit|Eine Sitzung in sechs Handgriffen, jeder unten erklärt.](/img/resources/claude-code-cheat-sheet.svg)

## Vor der Sitzung

Du brauchst ein Terminal, ein Projekt und ein Claude-Abo, ein Console-Konto oder einen unterstützten Cloud-Anbieter. Die Schnellstartseite der Dokumentation listet die Installationsbefehle für jedes System auf. Unter macOS, Linux und WSL lautet der native Installer:

```bash
curl -fsSL https://claude.ai/install.sh | bash
claude --version
```

Gibt `claude --version` eine Versionsnummer gefolgt von `(Claude Code)` aus, hat es geklappt. Meldet deine Shell, der Befehl sei nicht gefunden, liegt der Installationsordner nicht in deinem PATH; die Dokumentation hat eine Lösung dafür. Halte dich immer an die aktuellen offiziellen Anweisungen statt an eine Kopie, auch an diese Seite.

Stelle dann sicher, dass das Projekt ein Git-Repository mit einem sauberen Commit ist. Das ist dein Rückgängig-Knopf.

```bash
cd ~/projects/shop-api
git status
```

## Die kommentierte Sitzung

Das ist eine **beispielhafte** Sitzung. Die Antworten sind verkürzte Paraphrasen, keine echte Aufzeichnung, und deine Ausgabe wird abweichen. Die Befehle dagegen sind echt. Zeilen mit `>` tippst du in Claude Code ein. Zeilen mit `#` sind unsere Anmerkungen.

```text
$ claude
# Starts interactive mode from the project folder. On first use
# it asks you to log in through the browser.

> what does this project do?
> where is the main entry point?
# Read-only questions first. Claude reads files as needed; you
# do not paste context. You learn whether it understood the repo
# before it can break anything.

> /init
# Creates a starting CLAUDE.md for the project. Open it and
# edit it: keep what is true and short, delete the rest.

> /plan fix the discount bug in checkout
# Enters plan mode with a task. Claude proposes steps and does
# not edit files yet. Read the plan. Say "step 2 is too broad,
# change only discount.py" before approving.

> Goal: apply_discount() should never return a negative total.
> Symptom: order of 20 with a 25 coupon returns -5.
> Files: shop/discount.py, tests/test_discount.py
> Boundaries: do not touch the payment module.
> Verify: run pytest tests/test_discount.py
# The prompt pattern from the cheat sheet below. Claude changes
# the code and runs the verification you named.

> /diff
# Shows the working-tree changes, including what Claude edited.
# Read them like a pull request from a new teammate.

> commit this with a short message
# Git in plain language. You can also run git yourself.

> /clear
# Starts a new conversation with empty context for the next,
# unrelated task. Bring the old one back with /resume.
```

Was jeder Handgriff dir bringt:

1. **`claude`**. Startet eine Sitzung im aktuellen Ordner. Varianten aus der Dokumentation: `claude "task"` startet mit einem Prompt, `claude -p "query"` läuft einmal und beendet sich, `claude -c` setzt die letzte Unterhaltung in diesem Verzeichnis fort, `claude -r` nimmt eine frühere wieder auf.
2. **Schreibgeschützte Fragen.** Die ersten Beispiele der Dokumentation selbst sind „what does this project do?“ und „explain the folder structure.“ Ist die Antwort falsch, liegt das eigentliche Problem in deiner CLAUDE.md oder deiner Ordnerstruktur.
3. **`/init`.** Laut Befehlsreferenz initialisiert es das Projekt mit einem CLAUDE.md-Leitfaden. CLAUDE.md sind Anweisungen, die du für Claude schreibst; die Datei wird in jeder Sitzung geladen. Halte sie kurz und korrekt.
4. **`/plan`.** Wechselt aus dem Prompt heraus in den Planmodus, mit optionaler Beschreibung. Nutze es für große oder riskante Aufgaben.
5. **Das Prompt-Muster.** Fünf beschriftete Zeilen beseitigen das meiste Rätselraten.
6. **`/diff` und Tests.** Dass Claude „fertig“ sagt, ist kein Beweis. Die Best-Practices-Seite der Dokumentation sagt es klar: Gib Claude eine Prüfung, die es ausführen kann. Deine Tests sind diese Prüfung.

## Das Prompt-Muster

```text
Goal: [what should work]
Symptom or context: [what happens now]
Files: [relevant paths]
Boundaries: [what not to touch]
Verify: [which tests or commands to run]
```

Bei großen Aufgaben füge hinzu: „Schlage zuerst einen Plan vor. Bearbeite noch nichts.“ Der Tipp der Dokumentation geht im Geist in dieselbe Richtung: Sei konkret. „Fix the login bug where users see a blank screen after entering wrong credentials“ schlägt „fix the bug.“

## Spickzettel der Befehle

| Befehl | Was er tut (laut Befehlsreferenz) |
| --- | --- |
| `/help` | Zeigt verfügbare Befehle an |
| `/init` | Initialisiert das Projekt mit einem CLAUDE.md-Leitfaden |
| `/plan [description]` | Wechselt in den Planmodus, optional mit einer Aufgabe |
| `/diff` | Prüft Änderungen im Arbeitsverzeichnis, einschließlich der Änderungen von Claude |
| `/context` | Zeigt die aktuelle Kontextnutzung als farbiges Raster |
| `/compact [instructions]` | Fasst die Unterhaltung zusammen, um Kontext freizugeben |
| `/clear` | Startet eine neue Unterhaltung mit leerem Kontext |
| `/resume [session]` | Nimmt eine Unterhaltung per ID oder Namen wieder auf oder öffnet die Auswahl |
| `/rewind` | Setzt Unterhaltung und/oder Code auf einen früheren Zeitpunkt zurück |
| `/model [model]` | Wechselt das Modell und speichert es als Standard für neue Sitzungen |
| `/memory` | Bearbeitet CLAUDE.md-Dateien und die Einstellungen des automatischen Gedächtnisses |
| `/permissions` | Verwaltet Regeln zum Erlauben, Nachfragen und Verweigern für Werkzeuge |

Tippe `/`, um alles zu sehen, was dir zur Verfügung steht; die Liste hängt von deiner Version, deinen Plugins und Skills ab. Tastenkürzel aus dem Schnellstart: Tab vervollständigt, Pfeil nach oben ruft den Verlauf auf, `Shift+Tab` wechselt zwischen den Berechtigungsmodi.

## Sichere Gewohnheiten

- **Erst committen, für Experimente einen Branch anlegen.** Dann ist jede schlechte Änderung nur ein `git restore` entfernt. `/rewind` kann außerdem Checkpoints von Unterhaltung und Code zurückrollen.
- **Kenne deinen Berechtigungsmodus.** Die Best-Practices-Seite sagt, neue Terminalsitzungen starten im Auto-Modus, in dem ein Klassifikator Routineaktionen genehmigt und riskante blockiert; deine Organisation kann das ändern. Drücke `Shift+Tab`, um den Modus zu sehen oder zu ändern. Lege deine „Niemals“-Regeln in Verweigerungsregeln fest, statt auf Hoffnung zu setzen: nutze `/permissions`.
- **Lies Befehle, bevor du sie genehmigst**, besonders Löschen, `sudo` und Installationen, wenn du gefragt wirst.
- **Keine Geheimnisse in Dateien, die Claude lesen kann.** Nutze Umgebungsvariablen und halte echte Schlüssel aus dem Repository heraus.
- **Sei vorsichtig mit nicht vertrauenswürdigem Text.** Issues, Webseiten und eingefügte Logs können Anweisungen enthalten, die sich an die KI richten. Behandle sie als Daten.
- **Führe die Tests aus und lies `git diff`, bevor du committest.**

## Häufige Fehler

- In einem unsauberen Repository starten und dann nicht wissen, welche Änderungen von Claude stammen.
- Eine riesige CLAUDE.md bearbeiten, die niemand korrekt hält.
- „Repariere alles“ verlangen statt einer kleinen Änderung.
- Den Kontext zwischen unzusammenhängenden Aufgaben nie leeren, sodass alte Details in neue Antworten sickern.

## Tiefer einsteigen

**Kontext ist das Budget.** Jede Sitzung beginnt mit einem frischen Kontextfenster. Nutze `/context`, um die Auslastung zu sehen, `/compact`, um eine lange Aufgabe zusammenzufassen (du kannst Fokus-Anweisungen mitgeben), und `/clear` zwischen unzusammenhängenden Aufgaben. Laut Dokumentation werden Unterhaltungen außerdem automatisch verdichtet, bevor das Fenster voll ist; das manuelle Verdichten dient also dazu, zu steuern, was erhalten bleibt.

**CLAUDE.md gegenüber dem automatischen Gedächtnis.** CLAUDE.md gehört dir: Coding-Standards, Workflows, Architektur. Das automatische Gedächtnis sind Notizen, die Claude selbst aus deinen Korrekturen schreibt. Zu Geltungsbereichen und Ladegrenzen siehe die Dokumentation zum Gedächtnis und unsere [Anleitung zur CLAUDE.md-Einrichtung](@guide:claude-md-project-setup).

**Regeln, die keine Ausnahmen haben dürfen**, gehören in Verweigerungsregeln, Sandboxing oder Hooks, nicht in Prompts. Das Urteil eines Modells kann falsch sein; die Dokumentation sagt das über den Auto-Modus selbst.

**Wo dieser Rat nicht gilt:** Diese Seite behandelt die Terminal-CLI. Desktop-, Web- und IDE-Versionen unterscheiden sich im Aufbau. Außerdem variieren Tarife, Verfügbarkeit und Standardeinstellungen je nach Konto und Organisation.

## Häufige Fragen

### Muss ich vorher Git können?
So viel, dass du committen und einen Diff ansehen kannst. Committe vor dem Start, damit du zurückgehen kannst, und bitte Claude, jeden Git-Befehl zu erklären, den du nicht verstehst.

### Was ist der Unterschied zwischen `/clear` und `/compact`?
`/clear` startet eine neue Unterhaltung mit leerem Kontext. `/compact` behält dieselbe Unterhaltung, fasst sie aber zusammen, um Platz freizugeben. Nutze `/clear` zwischen unzusammenhängenden Aufgaben, `/compact` innerhalb einer langen Aufgabe.

### Wie hole ich eine geleerte Unterhaltung zurück?
Nutze `/resume` oder starte mit `claude -r`. `claude -c` setzt die jüngste Unterhaltung im aktuellen Verzeichnis fort.

### Ist es sicher, Befehle ausführen zu lassen?
Das hängt vom Berechtigungsmodus und deinen Verweigerungsregeln ab. Lies, was du genehmigen sollst, halte Geheimnisse außer Reichweite und prüfe Diff und Tests, bevor du committest.

### Warum weicht meine Befehlsliste von dieser Seite ab?
Befehle variieren je nach Version, Plattform, Tarif, Plugins und Skills. Tippe `/help` oder `/` in deiner Sitzung für die echte Liste.

## Quellen

Zuletzt geprüft: 2026-12-02.

- [Claude Code docs: Quickstart](https://code.claude.com/docs/en/quickstart)
- [Claude Code docs: Commands reference](https://code.claude.com/docs/en/commands.md)
- [Claude Code docs: Best practices](https://code.claude.com/docs/en/best-practices.md)
- [Claude Code docs: How Claude remembers your project (CLAUDE.md)](https://code.claude.com/docs/en/memory)

## Verwandte Themen

- [Claude-Code-Leitfaden](@guide:claude-code)
- [CLAUDE.md: Projekt einrichten](@guide:claude-md-project-setup)
- [Kontextfenster erklärt](@guide:context)
- [Ein KI-Modell auswählen](@guide:choosing-an-ai-model)
- [MCP erklärt](@guide:mcp)

## Checkliste zum Ausdrucken {#print}

### Erste Sitzung

- [ ] Das Projekt liegt in einem Git-Repository und ist committet.
- [ ] Ich habe Claude Code mit den offiziellen, aktuellen Anweisungen installiert.
- [ ] Ich habe es im Projektordner mit `claude` gestartet.
- [ ] Ich habe zuerst um eine schreibgeschützte Übersicht des Projekts gebeten.
- [ ] Ich habe `/init` ausgeführt und die erzeugte CLAUDE.md bearbeitet.
- [ ] Ich habe eine kleine Änderung gemacht und den Diff geprüft.

### Befehle (tippe `/help` für die aktuelle Liste)

| Befehl | Verwendung |
| --- | --- |
| `/help` | Befehle auflisten |
| `/init` | Eine erste CLAUDE.md erstellen |
| `/clear` | Für eine neue Aufgabe frisch starten |
| `/compact` | Eine lange Sitzung zusammenfassen |
| `/model` | Ein Modell wählen |

### Prompt-Muster für Code

```text
Goal: [what should work]
Symptom or context: [what happens now]
Files: [relevant paths]
Boundaries: [what not to touch]
Verify: [which tests or commands to run]
```

Bei großen Aufgaben füge hinzu: „Schlage zuerst einen Plan vor. Bearbeite noch nichts.“

### Sicherheit

- [ ] Vor großen Änderungen committen; für Experimente einen Branch nutzen.
- [ ] Jeden Befehl vor der Genehmigung lesen, besonders Löschen, sudo und Installationen.
- [ ] Keine Geheimnisse in Dateien, die das Tool lesen kann; Umgebungsvariablen nutzen.
- [ ] Tests ausführen und `git diff` lesen, bevor du committest.
- [ ] Vorsicht bei nicht vertrauenswürdigem Text aus Issues und Webseiten.

### Den Kontext schlank halten

- [ ] `/clear` zwischen unzusammenhängenden Aufgaben.
- [ ] `/compact`, wenn eine lange Aufgabe einen sperrigen Verlauf hat.
- [ ] CLAUDE.md kurz und korrekt halten.

Befehle und Funktionen ändern sich. Die offizielle Dokumentation ist die maßgebliche Quelle.
