---
id: claude-code
title: Claude Code Mini-Projekt: Deine erste sichere Sitzung
description: In 45 Minuten von der Installation zur geprüften, getesteten Änderung mit Claude Code: Meilensteine, Berechtigungen und Hilfe, wenn etwas nicht klappt.
date: 2026-11-24
order: 7
resource: claude-code
value: Ein geprüfter Installationsweg, eine CLAUDE.md-Vorlage sowie Allow- und Deny-Berechtigungsregeln samt ihrer Rangfolge.
verified: 2026-12-06
updated: 2026-12-10
related: agents, context, prompts
format: mini-project
opening: generic-you-situation
---

Du hast ein Terminal offen und einen Ordner mit Code, den du nur zur Hälfte verstehst. Du hast gehört, dass ein Coding-Assistent das Projekt lesen, Dateien ändern und Tests ausführen kann, und möchtest das ausprobieren, ohne deine Arbeit zu riskieren. Genau dafür ist dieses Mini-Projekt gedacht. In etwa 45 Minuten installierst du Claude Code, lässt dir ein Projekt erklären, baust eine kleine getestete Änderung ein und prüfst das Ergebnis selbst. Funktionen und Befehle ändern sich laufend, deshalb ist die offizielle Dokumentation die maßgebliche Quelle und diese Seite nur die Landkarte.

**Ergebnis:** eine kleine, getestete Änderung in einem Wegwerf-Git-Repository, dazu eine kurze CLAUDE.md und zwei Berechtigungsregeln.

**Zeit:** 30 bis 60 Minuten. **Du brauchst:** ein Terminal (macOS, Linux oder Windows mit unterstützter Einrichtung), Git und ein Konto, das Claude Code enthält. Laut [Quickstart](https://code.claude.com/docs/en/quickstart) geht das mit einem Claude-Abo (Pro, Max, Ultra, Team oder Enterprise), einem Claude-Console-Konto oder einem unterstützten Cloud-Anbieter. Tarife und Limits ändern sich, schau also auf die aktuelle Seite.

## Der Aufbau in Meilensteinen

### Meilenstein 0: eine sichere Spielwiese (5 Min.)

Nimm ein kleines Projekt, das du ruhig kaputt machen darfst: die Kopie eines Nebenprojekts oder einen neuen Ordner mit einer Funktion und einem Test. Lege es unter Git und committe, damit sich jede Änderung leicht prüfen und zurücknehmen lässt.

```
git status          # sollte melden: nothing to commit, working tree clean
git switch -c claude-test
```

**Erwartetes Ergebnis:** ein sauberer Arbeitsstand auf einem neuen Branch. Zeigt `git status` Änderungen, committe oder stashe sie zuerst.

### Meilenstein 1: installieren und starten (10 Min.)

Stand 2026-12-02 nennt der [Quickstart](https://code.claude.com/docs/en/quickstart) für macOS, Linux und WSL einen nativen Installer als empfohlenen Weg (`curl -fsSL https://claude.ai/install.sh | bash`), dazu Varianten für Homebrew, WinGet und Windows. Befehle ändern sich, bestätige sie also dort, bevor du etwas kopierst. Beachte: `curl | bash` führt ein Skript aus dem Netz aus. Lies es vorher, wenn deine Richtlinien das verlangen.

```
claude --version
cd pfad/zu/deinem-projekt
claude
```

**Erwartetes Ergebnis:** Eine Versionsnummer erscheint. Beim ersten Start führt dich das Programm durch die Anmeldung und zeigt dann eine Eingabezeile, in die du Anfragen in normaler Sprache tippst.

### Meilenstein 2: Rundgang nur lesend (5 Min.)

Frage: „Gib mir einen Überblick über dieses Projekt: Was macht es, wie ist es aufgebaut und wie starte ich es?“ So prüfst du, ob Claude Code deine Codebasis versteht, und siehst, wie es Dateien liest. Auf der Festplatte darf sich nichts ändern.

**Erwartetes Ergebnis:** eine verständliche Zusammenfassung. Mit `git status` bestätigst du, dass der Arbeitsstand weiter sauber ist.

### Meilenstein 3: CLAUDE.md anlegen (5 Min.)

Führe `/init` aus. Der Befehl analysiert das Projekt und schreibt eine **CLAUDE.md** mit Build- und Testbefehlen, Konventionen und wichtigen Ordnern. Öffne die Datei und streiche, was falsch oder schwammig ist. Laut [Memory-Dokumentation](https://code.claude.com/docs/en/memory) wird sie als Kontext behandelt, nicht als Durchsetzung, und jede Datei sollte unter etwa 200 Zeilen bleiben. Eine Vorlage zum Start (Platzhalter in eckigen Klammern):

```markdown
# Projektnotizen
## Befehle
- Test: [dein Testbefehl]
- Lint: [dein Lint-Befehl]
## Regeln
- [Ordner mit generierten Dateien]/ nie bearbeiten
- Vor neuen Abhängigkeiten nachfragen
```

**Erwartetes Ergebnis:** eine kurze CLAUDE.md im Projektstamm, in der mindestens ein Befehl steht, der deine Tests wirklich ausführt.

### Meilenstein 4: eine kleine Änderung, erst mit Plan (10 Min.)

Wähle etwas Risikoarmes: „Schreibe einen Unit-Test für die Funktion, die Datumsangaben einliest.“ Bitte zuerst um einen Plan: „Schlage einen Plan mit den Dateien vor, die du ändern würdest. Bearbeite noch nichts.“ Dein Terminal bietet womöglich einen Plan-Modus, in dem Claude vorschlägt und auf Freigabe wartet. Laut Quickstart wechselst du mit `Shift+Tab` zwischen den Berechtigungsmodi. Danach gibst du frei.

Eine gute Anfrage hat vier Teile: Ziel und Symptom („Der Login scheitert mit Fehler 500, wenn die E-Mail ein Pluszeichen enthält“), Prüfweg („Führe die Tests in `tests/auth` aus“), Grenzen („Fasse nur Dateien in `src/billing` an“) und die betroffenen Dateinamen. Mehr dazu in unserem [Prompt-Leitfaden](@guide:prompts).

Lies bei jeder Berechtigungsabfrage genau, was verlangt wird. Du kannst einmal zustimmen, für die Sitzung zustimmen oder ablehnen und sagen, was du stattdessen willst. Besondere Vorsicht gilt bei Befehlen, die löschen, Pakete installieren, Systemeinstellungen ändern oder ins Netz gehen.

**Erwartetes Ergebnis:** ein Plan, den du verstanden hast, dann ein kleiner Diff, der nur die erwarteten Dateien betrifft.

### Meilenstein 5: selbst prüfen (5 Min.)

```
git diff
[dein Testbefehl]
```

Lies den Diff. Führe die Tests selbst aus, statt „Tests laufen durch“ zu glauben. Lass dir erklären, was du nicht verstehst. Ist etwas falsch, sag genau, was.

**Erwartetes Ergebnis:** Die Tests laufen in deinem eigenen Terminal durch, und du kannst jede geänderte Zeile erklären. Dann `git commit` auf deinem Test-Branch.

### Meilenstein 6: zwei Regeln festschreiben (5 Min.)

Die [Permissions-Doku](https://code.claude.com/docs/en/permissions) beschreibt Allow-, Ask- und Deny-Regeln, die in der Reihenfolge deny, ask, allow geprüft werden. Ein Deny gewinnt also immer. Ein Beispiel in der Syntax der Doku (Speicherort und Schlüssel können sich ändern, prüfe sie dort):

```json
{
  "permissions": {
    "allow": ["Bash(npm run *)", "Bash(git commit *)"],
    "deny": ["Bash(git push *)", "Read(./.env)"]
  }
}
```

Setze das `*` hinter den Unterbefehl. Die Doku warnt, dass `Bash(git * main)` auch Git-Optionen trifft, die du nicht meintest.

**Erwartetes Ergebnis:** Routinebefehle fragen nicht mehr nach, während Pushen und das Lesen der `.env` gesperrt bleiben.

## Eine Übung mit überprüfbarer Lösung: Entlarve eine Korrektur, die nur die Beispiele besteht

Noch kein Projekt zum Ausprobieren? Nimm diese Übung. Eine Funktion, die einen Betrag (eine ganze Zahl) auf mehrere Personen verteilt, verliert den Rest: 100 durch 3 ergibt drei Anteile zu je 33. Speichere `split_v1` in einer Datei, committe sie und bitte dann Claude Code:

```
split_v1 muss pro Person einen Anteil zurückgeben, die Anteile müssen zusammen den ursprünglichen Betrag ergeben und dürfen sich höchstens um 1 unterscheiden.
Schreibe Tests für viele Beträge und viele Personenzahlen, nicht einen pro Beispiel. Ändere nur diese Datei.
```

Den Code unten haben wir ausgeführt. Alle drei Versionen sind von Hand geschrieben, **nicht von Claude erzeugt**: das Original, eine „Korrektur“, die nur das Beispiel flickt, und eine richtige.

```python
def split_v1(total, people):            # Original, fehlerhaft
    return [round(total / people)] * people

def split_v2(total, people):            # Scheinkorrektur, besteht nur das Beispiel
    if (total, people) == (100, 3):
        return [34, 33, 33]
    return [round(total / people)] * people

def split_v3(total, people):            # richtige Korrektur
    share, rest = divmod(total, people)
    return [share + 1] * rest + [share] * (people - rest)

def correct(fn, total, people):
    out = fn(total, people)
    return len(out) == people and sum(out) == total and max(out) - min(out) <= 1

for name, fn in [("v1", split_v1), ("v2", split_v2), ("v3", split_v3)]:
    examples = correct(fn, 100, 4) and correct(fn, 100, 3)
    bad = sum(not correct(fn, t, n) for t in range(501) for n in range(1, 13))
    print(name, "| 2 Beispiele:", "bestanden" if examples else "durchgefallen", "| falsche Fälle:", bad, "/", 501 * 12)
```

```
v1 | 2 Beispiele: durchgefallen | falsche Fälle: 4452 / 6012
v2 | 2 Beispiele: bestanden | falsche Fälle: 4451 / 6012
v3 | 2 Beispiele: bestanden | falsche Fälle: 0 / 6012
```

Die Lehre steckt in der Zeile `v2`: Sie besteht beide Beispiele und ist trotzdem bei sehr vielen Eingaben falsch. Wenn du nur Beispiele vorgibst und dann fragst, ob die Tests durchlaufen, kannst du `v2` nicht von `v3` unterscheiden. Nenne die **Eigenschaften** (die Summe bleibt gleich, die Anteile unterscheiden sich höchstens um 1), setze die von Claude geschriebene Funktion anstelle von `split_v3` ein und führe den Code selbst aus.

## Es hat nicht geklappt: schnelle Hilfe

- **`claude` wird nach der Installation nicht gefunden.** Öffne ein neues Terminal, damit der Pfad aktualisiert wird, und prüfe `claude --version` erneut anhand des Quickstarts.
- **Es ändert mehr Dateien als verlangt.** Lehne ab, formuliere die Grenze neu („nur `src/billing`“) und verlange zuerst einen Plan.
- **Es meldet bestandene Tests, bei dir schlagen sie fehl.** Vertraue deinem Terminal. Kopiere den Fehler zurück in den Chat und bitte um eine Korrektur.
- **Die Antworten driften in einer langen Sitzung.** Nutze `/clear` für eine neue Aufgabe oder `/compact` zum Zusammenfassen, passend zu den Gewohnheiten rund ums [Kontextfenster](@guide:context).
- **Die Nachfragen hören nie auf.** Widerstehe einer breiten Regel wie `Bash(git *)`: Sie erlaubt jeden Git-Unterbefehl.

## Vertiefung: Gedächtnis, Kosten und Grenzen

Claude Code arbeitet in einem Kontextfenster, das sich in langen Sitzungen mit Dateiinhalten und Befehlsausgaben füllt. Die Nutzung wird in [Tokens](@guide:tokens) gezählt und gegen dein Abo oder deine API-Rechnung verrechnet. Halte die CLAUDE.md knapp, denn sie wird oft geladen. Die Systeme hinter solchen Tools setzen auf [Prompt Caching](@guide:caching), damit wiederholter Kontext bezahlbar bleibt. Laut Doku startet jede Sitzung mit einem frischen Kontextfenster, dauerhafte Regeln gehören also in die CLAUDE.md und nicht in den Chat. Claude Code ist ein [KI-Agent](@guide:agents), der auf Softwareentwicklung spezialisiert ist. Wie du externe Werkzeuge anbindest, steht in der [MCP-Anleitung](@guide:mcp).

**Sicherheitsgewohnheiten:** Lege keine Geheimnisse in Dateien ab, die das Tool lesen darf; nutze Umgebungsvariablen und Ignorierlisten. Sei vorsichtig mit fremden Inhalten wie Tickets oder Webseiten, die Text enthalten können, der das Tool zu steuern versucht. Riskante Experimente gehören auf einen Branch.

**Wann dieser Rat nicht gilt:** Arbeitest du nicht im Terminal, gibt es Claude Code auch in der Desktop-App, im Web und als IDE-Integration. Dort unterscheiden sich die Schritte. Hat dein Team verwaltete Einstellungen (Managed Settings), können die Regeln deiner Administratoren deine eigenen überstimmen. Behandle die Ergebnisse wie die Arbeit eines schnellen Junior-Kollegen: nützlich, oft richtig und immer eine Kontrolle wert.

Lade dir unten den kostenlosen Spickzettel herunter (@res:claude-code), damit du das Wichtigste neben deinem Terminal hast.

## Das Wichtigste in Kürze

- Arbeite auf einem Git-Branch, starte nur lesend, führe `/init` aus und mache dann eine kleine Änderung.
- Bitte vor Änderungen um einen Plan und lies jede Berechtigungsabfrage.
- Prüfe mit deinem eigenen `git diff` und deinem eigenen Testlauf.
- Deny-Regeln gewinnen; vermeide breite Allow-Muster, nur um Nachfragen zu stoppen.
- Halte Sitzungen fokussiert: `/clear` zwischen Aufgaben, `/compact` bei langen.

## Quellen

Zuletzt geprüft: 2026-12-06.

- [Claude Code Quickstart](https://code.claude.com/docs/en/quickstart)
- [Wie Claude sich dein Projekt merkt (CLAUDE.md)](https://code.claude.com/docs/en/memory)
- [Berechtigungen konfigurieren](https://code.claude.com/docs/en/permissions)
- [Claude Code: Befehlsreferenz](https://code.claude.com/docs/en/commands)

## Häufige Fragen

### Muss ich programmieren können, um Claude Code zu nutzen?

Grundkenntnisse helfen sehr, weil du beurteilen musst, ob Änderungen korrekt und sicher sind. Einsteiger können das Tool zum Lernen nutzen, indem sie sich Dinge erklären lassen, sollten Änderungen aber klein halten und prüfen.

### Ist Claude Code kostenlos?

Der Zugang hängt von den aktuellen Tarifen und API-Preisen von Anthropic ab, und die ändern sich. Auf der offiziellen Website findest du, was enthalten ist und welche Nutzungslimits gelten. Wirf dort auch einen Blick auf Preis und Kosten, bevor du dich festlegst.

### Kann Claude Code mein Projekt kaputt machen?

Es kann wie jedes Tool Fehler machen. Versionskontrolle, Berechtigungsabfragen und Tests sind dein Schutz. Committe vor größeren Änderungen, damit du zurückgehen kannst.

### Was ist die CLAUDE.md?

Eine einfache Textdatei in deinem Projekt mit Anweisungen und Notizen für Claude Code, zum Beispiel wie Tests laufen und welche Konventionen gelten. Du kannst sie wie jedes andere Dokument bearbeiten.

### Wie unterscheidet sich das von einem Chatbot, der Code schreibt?

Ein Chatbot liefert dir Text zum Kopieren. Claude Code arbeitet innerhalb deines Projekts: Es liest Dateien, nimmt Änderungen vor, führt Befehle aus und prüft die Ergebnisse in einer Schleife, und fragt unterwegs um Erlaubnis.
