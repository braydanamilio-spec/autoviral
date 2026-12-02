# Claude Code: Anleitung für Anfänger zur ersten Sitzung

> Claude Code installieren und starten: die wichtigsten Befehle, Gewohnheiten und Sicherheitsregeln für den Einstieg, plus Hinweise zu Kosten und Preis.

Claude Code ist der Coding-Assistent von Anthropic. Diese Anleitung nutzt die Terminal-Version, es gibt ihn aber auch in der Desktop-App, im Web und in IDEs. Anders als in einem Chatfenster, in dem du Code mühsam hin und her kopierst, kann Claude Code **dein Projekt lesen, Dateien ändern, Befehle und Tests ausführen** und anschließend erklären, was es getan hat. Bei wichtigen Aktionen fragt es vorher um Erlaubnis. Hier steht, was du für eine ruhige, produktive erste Sitzung brauchst. Funktionen und Befehle ändern sich laufend, deshalb gilt die offizielle Dokumentation als maßgebliche Quelle. Dieser Artikel ist als Landkarte gedacht.

## Was Claude Code ist und was nicht

Claude Code ist ein [KI-Agent](https://aistepguide.com/de/guides/ki-agenten-erklaert/), der auf Softwareentwicklung spezialisiert ist. Du beschreibst ein Ziel in normaler Sprache. Der Agent entscheidet selbst, welche Dateien er öffnet, was er ändert und welche Befehle er ausführt, und wiederholt das so lange, bis er die Aufgabe für erledigt hält.

Besonders gut eignet er sich für:

- das Erklären einer unbekannten Codebasis
- das Beheben eines Fehlers, wenn du das Symptom beschreibst
- kleine neue Funktionen oder das Schreiben von Tests
- repetitive Refactorings über viele Dateien hinweg
- Entwürfe für Commit-Nachrichten und Dokumentation

Claude Code ist dagegen **keine Garantie für korrekten Code**. Behandle die Ergebnisse so, wie du die Arbeit eines schnellen Junior-Kollegen behandeln würdest: nützlich, oft richtig und immer eine Kontrolle wert.

## Voraussetzungen vor dem Start

Du brauchst Folgendes:

1. **Einen Rechner mit Terminal** (macOS, Linux oder Windows mit einer unterstützten Einrichtung).
2. **Einen Projektordner**, am besten mit Versionsverwaltung über Git, damit sich jede Änderung leicht prüfen und rückgängig machen lässt.
3. **Ein Konto, das Claude Code enthält.** Laut [Quickstart](https://code.claude.com/docs/en/quickstart) geht das mit einem Claude-Abo (Pro, Max, Ultra, Team oder Enterprise), einem Claude-Console-Konto oder einem unterstützten Cloud-Anbieter. Tarife und Limits ändern sich, schau also in die aktuelle Dokumentation.

Git ist das wichtigste Sicherheitsnetz überhaupt. Committe vor dem Start, dann kannst du jederzeit vergleichen oder zurückgehen.

## Claude Code installieren und starten

Die Installation ist auf den offiziellen Claude-Code-Seiten von Anthropic beschrieben und hat sich im Lauf der Zeit verändert, etwa mit einem nativen Installer und einem npm-Paket. Stand 2026-12-02 nennt der [Quickstart](https://code.claude.com/docs/en/quickstart) den nativen Installer als empfohlenen Weg. Die Befehle ändern sich, bestätige sie also dort, bevor du etwas kopierst. Nach der Installation prüfst du mit `claude --version` und startest so:

```
cd pfad/zu/deinem-projekt
claude
```

Beim ersten Start führt dich das Programm durch die Anmeldung. Danach siehst du eine Eingabezeile, in die du deine Anfragen in normaler Sprache tippst.

## Deine erste Sitzung Schritt für Schritt

### 1. Lass dir das Projekt erklären

Beginne mit einer reinen Leseaufgabe. Probiere zum Beispiel: „Gib mir einen Überblick über dieses Projekt: Was macht es, wie ist es aufgebaut und wie starte ich es?“ So lernst du, wie Claude Code Dateien liest, und siehst, ob es deine Codebasis versteht.

### 2. Führe `/init` aus

Der Befehl `/init` analysiert das Projekt und legt eine Datei namens **CLAUDE.md** an. Sie enthält die dauerhaften Anweisungen für das Projekt: wie gebaut und getestet wird, welche Konventionen gelten, welche Ordner wichtig sind und welche Regeln es gibt, etwa „generierte Dateien nie bearbeiten“. Claude Code liest sie zu Beginn der Sitzungen, sie funktioniert also wie ein dauerhaftes Notizbuch. Lies sie durch und passe sie an. Kurze, korrekte Notizen schlagen lange.

### 3. Mach eine kleine Änderung

Bitte um etwas mit geringem Risiko: „Schreibe einen Unit-Test für die Funktion, die Datumsangaben parst“ oder „Benenne diese Variable im gesamten Projekt um.“ Beobachte, was vorgeschlagen wird.

### 4. Lies die Berechtigungsabfragen

Claude Code fragt nach, bevor es Dateien ändert oder Befehle ausführt, sofern du das nicht vorab erlaubt hast. Lies jede Anfrage. Du kannst einmalig zustimmen, für die ganze Sitzung zustimmen oder ablehnen und erklären, was du stattdessen willst. Sei besonders vorsichtig bei Befehlen, die etwas löschen, Pakete installieren, Systemeinstellungen ändern oder das Netzwerk nutzen.

### 5. Prüfe das Ergebnis selbst

Führe die Tests aus. Sieh dir den Diff mit `git diff` an. Lass dir alles erklären, was du nicht verstehst. Ist die Änderung falsch, sage konkret, was daran falsch ist.

## Befehle, die du zuerst lernen solltest

Befehle beginnen mit einem Schrägstrich. Die genaue Liste unterscheidet sich je nach Version, mit `/help` siehst du, was deine Version anbietet. Diese Befehle sind häufig nützlich:

| Befehl | Wofür er gut ist |
| --- | --- |
| `/help` | Zeigt die verfügbaren Befehle |
| `/init` | Erstellt eine erste CLAUDE.md für das Projekt |
| `/clear` | Leert die Unterhaltung, damit eine neue Aufgabe sauber startet |
| `/compact` | Fasst die Unterhaltung zusammen und schafft Platz |
| `/model` | Wählt das Modell aus |

In deinem Terminal kannst du außerdem in einen **Plan-Modus** wechseln. Dort schlägt Claude einen Plan vor und wartet auf deine Freigabe, bevor es etwas ändert. Das ist bei größeren Aufgaben hervorragend. Laut Quickstart wechselst du mit `Shift+Tab` zwischen den Berechtigungsmodi. Das aktuelle Verhalten steht in der Dokumentation.

## Prompts, die gut funktionieren

Alles aus unserer Anleitung zum Thema [bessere Prompts schreiben](https://aistepguide.com/de/guides/bessere-prompts-schreiben/) gilt auch hier, und die Schleife dahinter erklärt der Beitrag über [KI-Agenten](https://aistepguide.com/de/guides/ki-agenten-erklaert/). Für Code kommt Folgendes dazu:

- **Ziel und Symptom**: „Der Login schlägt mit einem 500-Fehler fehl, wenn die E-Mail-Adresse ein Pluszeichen enthält.“
- **Überprüfung**: „Führe nach der Änderung die Tests in `tests/auth` aus.“
- **Grenzen**: „Ändere die öffentliche API nicht“ oder „Ändere nur Dateien in `src/billing`.“
- **Referenzdateien**: Nenne die relevanten Dateinamen, damit nicht blind gesucht werden muss.

Bei großen Aufgaben bitte zuerst um einen Plan: „Schlage einen Plan mit den Dateien vor, die du ändern würdest. Bearbeite noch nichts.“

## Kontext und Kosten im Griff behalten

Claude Code arbeitet innerhalb eines [Kontextfensters](https://aistepguide.com/de/guides/kontextfenster-erklaert/). Lange Sitzungen füllen es mit Dateiinhalten, Befehlsausgaben und früheren Nachrichten. Die Nutzung wird außerdem in [Tokens](https://aistepguide.com/de/guides/was-sind-tokens-ki/) gezählt und läuft über deinen Tarif oder deine API-Rechnung. Das ist auch der Kern der Frage nach Claude Code Preis und Kosten: Was am Ende anfällt, hängt vom aktuellen Tarif und von deinem Verbrauch ab, und beides ändert sich. Diese Gewohnheiten helfen:

- Nutze `/clear`, wenn du zu einer anderen Aufgabe wechselst.
- Nutze `/compact`, wenn eine lange Aufgabe noch läuft, der Verlauf aber sperrig geworden ist.
- Halte die CLAUDE.md knapp, denn sie wird oft geladen. Die Systeme hinter solchen Werkzeugen setzen auf [Prompt Caching](https://aistepguide.com/de/guides/prompt-caching-erklaert/), damit wiederholter Kontext bezahlbar bleibt. Stabile Projektnotizen helfen dabei.
- Gib fokussierte Aufträge für bestimmte Dateien, statt „verbessere alles“ zu sagen.

## Sicherheits-Checkliste

- Arbeite in einem Git-Repository und committe vor größeren Änderungen.
- Lege keine Geheimnisse wie API-Schlüssel in Dateien ab, die das Werkzeug lesen kann, es sei denn, du bist damit einverstanden. Nutze Umgebungsvariablen und einen Secrets-Manager und setze Dateien mit Geheimnissen auf deine Ignore-Liste.
- Lies Befehle, bevor du sie freigibst, vor allem alles mit `rm`, `sudo`, `curl | sh` oder Paketinstallationen.
- Probiere riskante Experimente in einem eigenen Branch oder einer Wegwerf-Kopie des Projekts aus.
- Sei vorsichtig, wenn das Werkzeug nicht vertrauenswürdige Inhalte liest, etwa Issues oder Webseiten. Sie können Text enthalten, der versucht, es zu steuern.
- Prüfe jeden Diff, bevor du committest oder veröffentlichst.

## Typische Anfängerfehler

1. **Zu viel auf einmal verlangen.** Zerlege die Arbeit in kleine, testbare Schritte.
2. **Die CLAUDE.md auslassen.** Ohne Notizen wiederholst du in jeder Sitzung dieselben Anweisungen.
3. **Alles freigeben, ohne zu lesen.** Die Abfragen sind dein Kontrollpunkt.
4. **Keine Tests ausführen.** Der Assistent sagt vielleicht, es funktioniere. Überprüfe es.
5. **Nie neu anfangen.** Lange, verworrene Sitzungen driften ab. Leere den Kontext und formuliere das Ziel neu.

## Vertiefung: Gedächtnis, Berechtigungen und Grenzen

Dieser Artikel deckt die erste Sitzung ab. Wie du externe Werkzeuge anbindest, steht in der [MCP-Anleitung](https://aistepguide.com/de/guides/was-ist-mcp/).

**Die CLAUDE.md ist Kontext, keine Durchsetzung.** In der [Memory-Dokumentation](https://code.claude.com/docs/en/memory) steht, dass die Datei als Kontext behandelt wird. Willst du eine Aktion unabhängig von der Entscheidung des Modells blockieren, brauchst du stattdessen einen Hook oder eine Berechtigungsregel. Außerdem empfiehlt die Doku, jede Datei unter etwa 200 Zeilen zu halten. Eine Vorlage zum Start (Platzhalter in eckigen Klammern):

```markdown
# Projektnotizen
## Befehle
- Test: [dein Testbefehl]
- Lint: [dein Lint-Befehl]
## Regeln
- [Ordner mit generierten Dateien]/ nie bearbeiten
- Vor neuen Abhängigkeiten nachfragen
```

**Berechtigungsregeln.** Die [Permissions-Doku](https://code.claude.com/docs/en/permissions) beschreibt Allow-, Ask- und Deny-Regeln, die in der Reihenfolge deny, ask, allow geprüft werden. Ein Deny gewinnt also immer. Ein Beispiel in der Syntax der Doku (Speicherort und Schlüssel können sich ändern, prüfe sie dort):

```json
{
  "permissions": {
    "allow": ["Bash(npm run *)", "Bash(git commit *)"],
    "deny": ["Bash(git push *)", "Read(./.env)"]
  }
}
```

Setze das `*` hinter den Unterbefehl. Die Doku warnt, dass `Bash(git * main)` auch Git-Optionen trifft, die du nicht meintest.

**Fallstricke aus der Praxis**

- Ein breites Muster wie `Bash(git *)` erlauben, nur damit die Nachfragen aufhören. Damit erlaubst du jeden Git-Unterbefehl.
- Geheimnisse in Dateien ablegen, die das Werkzeug lesen darf.
- Lange Sitzungen: Laut Doku startet jede Sitzung mit einem frischen Kontextfenster. Dauerhafte Regeln gehören deshalb in die CLAUDE.md und nicht in den Chat.
- „Tests laufen durch“ glauben, ohne sie selbst auszuführen.

**Installationscheck.** Der [Quickstart](https://code.claude.com/docs/en/quickstart) nennt einen nativen Installer für macOS, Linux und WSL (`curl -fsSL https://claude.ai/install.sh | bash`) sowie Varianten für Homebrew, WinGet und Windows. Prüfe mit `claude --version`. Beachte: `curl | bash` führt ein Skript aus dem Netz aus. Lies es vorher, wenn deine Unternehmensrichtlinie das verlangt.

**Wann dieser Rat nicht passt.** Arbeitest du nicht im Terminal, gibt es Claude Code auch in der Desktop-App, im Web und als IDE-Integration. Dort unterscheiden sich die Schritte. Hat dein Team verwaltete Einstellungen (Managed Settings), können die Regeln deiner Administratoren deine eigenen überstimmen.

## Das Wichtigste auf einen Blick

- Claude Code ist ein Terminal-Agent, der Code mit deiner Erlaubnis liest, ändert und ausführt.
- Nutze Git, starte mit reinem Lesen, führe `/init` aus und beginne mit kleinen Änderungen.
- Lerne `/help`, `/clear`, `/compact` und `/model` und probiere bei größeren Aufgaben den Plan-Modus.
- Kontext und Tokens sind ein Budget. Halte Sitzungen fokussiert.
- Prüfe Diffs und Testergebnisse immer selbst.

Lade dir unten den kostenlosen Spickzettel herunter (@res:claude-code), damit du das Wichtigste neben deinem Terminal hast.

### Quellen (geprüft am 2026-12-02)

- [Claude Code Quickstart](https://code.claude.com/docs/en/quickstart)
- [Wie Claude sich dein Projekt merkt (CLAUDE.md)](https://code.claude.com/docs/en/memory)
- [Berechtigungen konfigurieren](https://code.claude.com/docs/en/permissions)
- [Anthropic: Building effective agents](https://www.anthropic.com/engineering/building-effective-agents)

## Häufige Fragen

### Muss ich programmieren können, um Claude Code zu nutzen?

Grundkenntnisse helfen sehr, weil du beurteilen musst, ob Änderungen korrekt und sicher sind. Einsteiger können das Werkzeug zum Lernen nutzen, indem sie sich Dinge erklären lassen, sollten Änderungen aber klein halten und prüfen.

### Ist Claude Code kostenlos?

Der Zugang hängt von den aktuellen Tarifen und API-Preisen von Anthropic ab, und die ändern sich. Auf der offiziellen Website findest du, was enthalten ist und welche Nutzungslimits gelten. Wirf dort auch einen Blick auf Preis und Kosten, bevor du dich festlegst.

### Kann Claude Code mein Projekt kaputt machen?

Es kann wie jedes Werkzeug Fehler machen. Versionskontrolle, Berechtigungsabfragen und Tests sind dein Schutz. Committe vor größeren Änderungen, damit du zurückgehen kannst.

### Was ist die CLAUDE.md?

Eine einfache Textdatei in deinem Projekt mit Anweisungen und Notizen für Claude Code, zum Beispiel wie Tests laufen und welche Konventionen gelten. Du kannst sie wie jedes andere Dokument bearbeiten.

### Wie unterscheidet sich das von einem Chatbot, der Code schreibt?

Ein Chatbot liefert dir Text zum Kopieren. Claude Code arbeitet innerhalb deines Projekts: Es liest Dateien, nimmt Änderungen vor, führt Befehle aus und prüft die Ergebnisse in einer Schleife, und fragt unterwegs um Erlaubnis.

---
AI Step Guide · https://aistepguide.com/de/guides/claude-code-anleitung-fuer-anfaenger/
