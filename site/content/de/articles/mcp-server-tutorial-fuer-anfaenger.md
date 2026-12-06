---
id: mcp-server-tutorial
title: MCP-Server-Tutorial für Anfänger: dein erstes Tool
description: MCP-Server-Tutorial für Anfänger: ein kleines, sicheres Tool bauen, mit einer KI-App verbinden, den Aufruf beobachten und Sicherheitsgrundlagen lernen.
date: 2026-12-21
publish_at: 2026-12-21T09:00
order: 106
category: agents-tools
tags: MCP|KI-Agenten|Einsteiger
tagkeys: mcp|agents|beginners
flow: Ein winziges Tool wählen>Server bauen>Mit einem Host verbinden>Mit Freigaben testen>Rechte verschärfen
glance: Erstes Ziel=ein reines Lese-Tool|Transport=stdio für lokal|Wichtigste Gewohnheit=Freigaben eingeschaltet lassen
anchors: MCP-Server-Tutorial|MCP-Server|MCP-Server bauen|MCP-Tool|MCP für Anfänger
sources: MCP architecture overview|https://modelcontextprotocol.io/docs/learn/architecture;;Build an MCP server|https://modelcontextprotocol.io/docs/develop/build-server;;Claude Code overview|https://code.claude.com/docs/en/overview;;MCP documentation home|https://modelcontextprotocol.io
related: mcp, agents, safety, n8n-tutorial-beginners
level: Fortgeschrittene Einsteiger
value: Ein lauffähiger Python-MCP-Server mit reinem Lesezugriff samt Host-Konfiguration und Bedrohungs-Checkliste, geschrieben für ein erstes Tool, das keinen Schaden anrichten kann.
format: mini-project
opening: quote-from-docs
verified: 2026-12-02
approved: 2026-12-05 owner standing rule 2026-12-04: web articles publish when QA passes; translation reviewed by a separate AI agent (owner decision 2026-12-05 relayed by coordinating session: no native review)
---

Kannst du in unter einer Stunde einen funktionierenden MCP-Server bauen, ohne einer KI etwas Gefährliches in die Hand zu geben? Ja, wenn das erste Tool nur liest. Dieses **MCP-Server-Tutorial für Anfänger** führt dich durch ein kleines Python-Tool namens `list_tasks`, das eine Textdatei liest, verbindet es mit einer KI-App und zeigt, wie der Assistent es aufruft. MCP, das Model Context Protocol, ist ein offener Standard, um KI-Anwendungen mit externen Werkzeugen und Daten zu verbinden, und die offizielle [Architekturübersicht](https://modelcontextprotocol.io/docs/learn/architecture) teilt das in Hosts, Clients und Server auf. Wenn du zuerst den Hintergrund möchtest, lies unsere Einführung dazu, [was MCP ist](@guide:mcp).

## Was du baust

Ein Server kann drei Grundbausteine anbieten: **Tools** (Funktionen, die das Modell aufrufen kann), **Resources** (Daten zum Lesen) und **Prompts** (wiederverwendbare Vorlagen). Du baust ein Tool, `list_tasks`, das eine kurze Textdatei mit Aufgaben liest. Nichts kann etwas löschen, senden oder ändern. Die drei Beteiligten:

```text
 [ Host: Claude Desktop / IDE ]
        |  enthält
 [ Client ] ---- eine Verbindung ---- [ Server: dein tasks_server.py ]
                                              |
                                        tasks.txt (nur lesen)
```

Voraussetzungen: Python 3.10 oder neuer und das Python-MCP-SDK, wie in der offiziellen Anleitung [Build an MCP server](https://modelcontextprotocol.io/docs/develop/build-server) beschrieben. Die Namen im SDK ändern sich zwischen Versionen, folge also für aktuelle Befehle dieser Anleitung. Wir haben den Code unten aus ihrem Python-Schnellstart angepasst, ihn aber nicht mit jeder SDK-Version getestet.

Wir verwenden **stdio**, einen lokalen Prozess, den der Host startet. Er ist nicht im Netz erreichbar, und du musst keine Anmeldung entwerfen. Der andere Transport, Streamable HTTP, ist für entfernte Server gedacht und braucht eine ordentliche Authentifizierung (die Doku empfiehlt OAuth für Tokens), also verschiebe ihn.

## Meilenstein 1: Aufgabendatei anlegen

Lege einen Ordner und eine Datei `tasks.txt` mit drei oder vier Zeilen an, zum Beispiel „Bericht senden - Di“ und „Zahnarzttermin buchen - Do“.

Erwartetes Ergebnis: `cat tasks.txt` gibt deine Zeilen aus. Notiere den absoluten Pfad.

## Meilenstein 2: den Server schreiben

Speichere Folgendes als `tasks_server.py` und ersetze den Platzhalterpfad:

```python
# tasks_server.py - one read-only tool. Replace the placeholder path.
import logging
from pathlib import Path

from mcp.server import MCPServer
from mcp.server.mcpserver.exceptions import ToolError

logger = logging.getLogger(__name__)      # stderr only: never print() in a stdio server
mcp = MCPServer("tasks")
TASKS_FILE = Path("/ABSOLUTE/PATH/TO/tasks.txt")   # placeholder

@mcp.tool()
def list_tasks(max_lines: int = 50) -> str:
    """List tasks from the user's task file. Read-only. Use when asked what is due."""
    if not 1 <= max_lines <= 200:
        raise ToolError("max_lines must be between 1 and 200.")
    try:
        lines = TASKS_FILE.read_text(encoding="utf-8").splitlines()
    except OSError:
        raise ToolError("Cannot read the task file.")
    logger.info("list_tasks called")
    return "\n".join(lines[:max_lines]) or "The task list is empty."

if __name__ == "__main__":
    mcp.run(transport="stdio")
```

Warum er so gebaut ist: Der Pfad steht fest im Code, das Modell kann ihn also nicht auf eine andere Datei lenken. Das Argument ist begrenzt, die Fehlermeldungen sind verständlich, und der Docstring sagt, wann das Tool zu verwenden ist. Das Modell wählt Tools nach Name und Beschreibung, deshalb führen vage Formulierungen zu falschen Aufrufen. Ein stdio-Server kommuniziert über Standardeingabe und Standardausgabe, benutze also nie `print()`; schreibe Logs auf die Standardfehlerausgabe, sonst können Protokollnachrichten beschädigt werden.

Erwartetes Ergebnis: Wenn du die Datei im Terminal startest, wartet sie still auf Eingaben, ohne Fehler. Beende sie mit Ctrl+C.

## Meilensteine 3 und 4: testen, dann verbinden

### Meilenstein 3: ohne KI-Modell testen

Das MCP-Projekt führt unter seinen Entwicklungswerkzeugen einen Inspector auf, der die Tool-Liste zeigt und dich einen Aufruf ausprobieren lässt, ganz ohne Modell. Den aktuellen Befehl findest du in der Build-Anleitung.

Erwartetes Ergebnis: Du siehst ein Tool, `list_tasks`, mit seiner Beschreibung und dem Argument `max_lines`, und ein Aufruf liefert deine Aufgabenzeilen.

### Meilenstein 4: in einem Host registrieren

In einem Host wie Claude Desktop nutzt die Konfiguration einen `mcpServers`-Eintrag mit Befehl und Argumenten (die Pfade sind Platzhalter; wo die Datei liegt, ist je nach Host verschieden, prüfe also dessen Doku):

```json
{
  "mcpServers": {
    "tasks": {
      "command": "uv",
      "args": ["--directory", "/ABSOLUTE/PATH/TO/PROJECT", "run", "tasks_server.py"]
    }
  }
}
```

Starte den Host vollständig neu.

Erwartetes Ergebnis: Der Host zeigt ein neues Tool oder einen neuen Connector namens „tasks“.

## Meilenstein 5: eine Frage stellen, die das Tool braucht

Frage: „Was ist diese Woche fällig?“ Der Host sollte eine Freigabeabfrage für `list_tasks` anzeigen. Genau so ist es gedacht: Tools sind Funktionen, die das Modell mit Zustimmung des Nutzers aufrufen kann. Gib den Aufruf frei.

Erwartetes Ergebnis: Die Antwort enthält deine eigenen Aufgabenzeilen. Was im Hintergrund passiert ist: Der Client hat die Tool-Liste ermittelt, der Host hat dem Modell Namen, Beschreibungen und Schemas übergeben, das Modell hat einen Aufruf erzeugt, der Host hat ihn an deinen Server geschickt, und das Modell hat das Ergebnis verwendet. Auch Tool-Ausgaben verbrauchen Platz im [Kontextfenster](@guide:context), gib also nur zurück, was gebraucht wird.

## Es hat nicht funktioniert: Ursachen nach Wahrscheinlichkeit

| Symptom | Wahrscheinlichste Ursache | Prüfen |
| --- | --- | --- |
| Tool erscheint nie | Host nicht vollständig neu gestartet, falscher Startbefehl oder Server abgestürzt | Befehl von Hand ausführen und die Fehlerausgabe lesen |
| Tool erscheint, wird aber nie aufgerufen | Vage Beschreibung | Sagen, wann es zu nutzen ist, eine Beispieleingabe ergänzen |
| Seltsame Protokollfehler | Etwas schreibt auf die Standardausgabe | Nach `print(` suchen; auf stderr loggen |
| Wenig hilfreiches Ergebnis | Ausgabe zu lang oder ohne Beschriftung | Kurzen, klar beschrifteten Text zurückgeben |
| Nach einem Update kaputt | MCP und SDKs entwickeln sich weiter | Doku zu deiner Version erneut lesen |

## Vertiefung: Sicherheit und wann du weitergehst

Ein Server ist Code, der für eine KI handelt, also sei so vorsichtig wie bei jedem Programm mit Zugriff auf deine Dateien. Unsere Anleitungen dazu, [KI sicher zu nutzen](@guide:safety), und zu [KI-Agenten](@guide:agents) gehen weiter. Das Wesentliche: geringste Rechte (ein Ordner, nicht deine Festplatte), zuerst nur lesen, Freigaben eingeschaltet lassen, bis du dem Server vertraust, nur Server aus Quellen ausführen, die du kennst, und erst nachdem du ihren Code gelesen hast, und Geheimnisse in Umgebungsvariablen aufbewahren.

Bevor du ein zweites Tool hinzufügst, mach diese Bedrohungsprüfung:

1. Liest irgendein Tool nicht vertrauenswürdigen Text und schreibt oder sendet zugleich etwas? Trenne das. Text in Dateien oder E-Mails kann Anweisungen enthalten, die auf das Modell zielen (Prompt Injection).
2. Wird jedes Argument geprüft und begrenzt?
3. Könnte die Ausgabe Anweisungen enthalten? Behandle Tool-Ausgaben als Daten.
4. Bleiben Freigaben für alles eingeschaltet, was einen Zustand ändert?

| Bedarf | Bessere Wahl |
| --- | --- |
| Eine lokale Datei oder ein Skript für dich selbst | Ein kleiner stdio-Server wie dieser |
| Standard-Integration einer App | Ein vorhandener Server, dem du vertraust, nachdem du seinen Code gelesen hast |
| Geplante, regelbasierte Routineaufgaben | Ein fester Workflow, wie in unserem n8n-Tutorial |

Nächste Schritte: ein zweites Tool ergänzen, eine Datei als Resource bereitstellen oder eine Prompt-Vorlage schreiben. Die [Übersicht zu Claude Code](https://code.claude.com/docs/en/overview) nennt MCP als eine der Möglichkeiten, es zu erweitern, und die [Startseite der MCP-Dokumentation](https://modelcontextprotocol.io) verlinkt den Rest. Kostenlose Werkzeuge zum Üben findest du bei den besten kostenlosen KI-Tools.

**Wann dieser Rat NICHT gilt.** Wenn du nur fertige Server nutzen willst, musst du keinen schreiben. Und ein stdio-Server auf deinem Laptop ist ein Lernaufbau; ein gemeinsam genutzter entfernter Server braucht Authentifizierung, Protokollierung und Prüfung weit über diese Checkliste hinaus.

Bevor du irgendeinem Assistenten eine neue Fähigkeit gibst, lies die [Checkliste für KI-Agenten](@res:agents). Sie hilft dir zu entscheiden, was ein Agent tun darf, was eine Freigabe braucht und was tabu bleiben soll.

## Das Wichtigste in Kürze

- Ein MCP-Server ist ein kleines Programm, das einer KI-App über einen Client Tools, Resources oder Prompts bereitstellt.
- Beginne mit einem reinen Lese-Tool und einer lokalen stdio-Verbindung.
- Klare Tool-Namen und Beschreibungen sorgen dafür, dass das Modell dein Tool richtig nutzt.
- Teste mit einem Entwicklerwerkzeug, bevor du einen Assistenten einbeziehst, und folge für aktuellen Code der offiziellen Anleitung.
- Vergib nur die nötigsten Rechte, lass Freigaben eingeschaltet und behandle jede Eingabe als nicht vertrauenswürdig.

## Häufige Fragen

### Was ist ein MCP-Server?

Ein Programm, das KI-Anwendungen über das Model Context Protocol Tools, Daten oder Prompt-Vorlagen zur Verfügung stellt. Die KI-App verbindet sich über einen Client, findet heraus, was der Server anbietet, und kann es bei Bedarf aufrufen.

### Muss ich programmieren können, um einen MCP-Server zu bauen?

Ja, für einen eigenen Server musst du programmieren. Für fertige Server genügt unter Umständen eine Konfiguration in den Einstellungen einer App. Wofür du dich auch entscheidest: Lies zuerst, worauf der Server zugreifen kann.

### Was ist der Unterschied zwischen einem lokalen und einem entfernten MCP-Server?

Ein lokaler Server läuft auf deinem eigenen Rechner, meist über den stdio-Transport. Ein entfernter Server läuft in einem Netzwerk und wird über Streamable HTTP erreicht, in der Regel mit Authentifizierung. Keiner ist automatisch sicherer, beurteile also jeden danach, wer ihn betreibt und was er erreichen kann.

### Welche KI-Apps können MCP-Server nutzen?

MCP ist ein offener Standard, und die offizielle Dokumentation nennt mehrere Hosts, darunter Claude Desktop und Claude Code. Die Unterstützung ist je nach App und Version verschieden, prüfe also die Doku deiner App.

### Ist es sicher, einen MCP-Server mit meinem Assistenten zu verbinden?

Das kann es sein, wenn du den Zugriff begrenzt, Server aus Quellen nutzt, denen du vertraust, und Freigaben eingeschaltet lässt. Das Risiko entsteht daraus, was der Server tun kann und welche Inhalte das Modell liest, nicht aus dem Protokoll allein.
