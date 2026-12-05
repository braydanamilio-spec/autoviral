---
id: mcp-config-errors
title: MCP-Server verbindet nicht: Config-JSON reparieren
description: MCP-Server verbindet nicht? Prüfe Pfad der Config-Datei, JSON-Felder und Logs und starte dann einen Python-Checker (nur Standardbibliothek) darauf.
order: 206
category: agents-tools
tags: MCP|Fehlersuche|Claude Code
tagkeys: mcp|ai-agent
flow: Status lesen>Richtige Datei finden>JSON prüfen>Befehl ausführen>Logs lesen
glance: Erste Prüfung=claude mcp list|Klassische Falle=url ohne type|Nach dem Bearbeiten=Client neu starten
anchors: MCP-Server verbindet nicht|MCP failed to connect|mcp config json|claude_desktop_config.json
sources: MCP: Connect to local servers|https://modelcontextprotocol.io/docs/develop/connect-local-servers;;MCP: Debugging|https://modelcontextprotocol.io/docs/tools/debugging;;MCP Inspector|https://modelcontextprotocol.io/docs/tools/inspector;;Claude Code: MCP quickstart and troubleshooting|https://code.claude.com/docs/en/mcp-quickstart;;Claude Code: MCP reference|https://code.claude.com/docs/en/mcp
related: mcp, mcp-server-tutorial, claude-code, prompt-injection
level: Mittelstufe
value: Ein Python-Checker für MCP-Config-Dateien (nur Standardbibliothek), der nie deine Werte ausgibt, mit lauffähigem kaputtem Beispiel und Symptomtabelle.
format: troubleshooting
opening: mistake
date: 2027-01-22
publish_at: 2027-01-22T09:00
verified: 2026-12-05
code_test: run
approved: 2026-12-05 owner standing rule 2026-12-04: web articles publish when QA passes; translation reviewed by a separate AI agent (owner decision 2026-12-05 relayed by coordinating session: no native review)
---

Wenn dein MCP-Server nicht verbindet, steckt der Fehler meist an einer von vier Stellen: **die falsche Config-Datei, kaputtes JSON oder ein falsches Feld, ein Startbefehl, der scheitert, oder ein Client, den du nicht neu gestartet hast**. Prüfe sie in dieser Reihenfolge. In Claude Code beginnst du mit `claude mcp list`. In Claude Desktop öffnest du die Config über Settings, Developer, Edit Config und liest dann die Logs.

Diese Seite behandelt nur die Reparatur. Für das Konzept lies, [was MCP ist](@guide:mcp). Um einen Server von null zu bauen, folge dem [MCP-Server-Tutorial](@guide:mcp-server-tutorial).

## Zuerst das Symptom zuordnen

| Was du siehst | Wahrscheinliche Ursache | Erste Aktion |
| --- | --- | --- |
| Claude Code zeigt keine MCP-Server | Falscher Ordner, Scope oder falsche Datei | Die Dateitabelle unten prüfen |
| `Failed to connect` | Befehl scheitert oder URL antwortet nicht | `claude mcp get <name>`, dann den Befehl selbst ausführen |
| `Pending approval` | Projektserver noch nicht freigegeben | `claude` ausführen und freigeben |
| `has a "url" but no "type"` | Remote-Eintrag ohne Typ | `"type": "http"` ergänzen (oder `sse`, `ws`) |
| Timeout beim Start | Langsamer erster Lauf, z. B. ein Paketdownload | Erneut versuchen oder `MCP_TIMEOUT` erhöhen |
| Verbunden, aber keine Tools | Oft eine fehlende Umgebungsvariable | Doku des Servers lesen, `env` ausfüllen |
| Server fehlt in Claude Desktop | JSON-Syntax, falscher Pfad, kein vollständiger Neustart | Syntax prüfen, ganz beenden, Logs lesen |

Die Zeilen zu Claude Code folgen dessen [Anleitung zur Fehlersuche](https://code.claude.com/docs/en/mcp-quickstart). Statusanzeigen und Meldungen ändern sich zwischen Versionen, also aktualisiere zuerst, falls deine anders aussehen.

## Bearbeitest du die richtige Datei?

| Client und Scope | Datei |
| --- | --- |
| Claude Desktop, macOS | `~/Library/Application Support/Claude/claude_desktop_config.json` |
| Claude Desktop, Windows | `%APPDATA%\Claude\claude_desktop_config.json` |
| Claude Desktop, Linux | `~/.config/Claude/claude_desktop_config.json` |
| Claude Code, local (Standard) | `~/.claude.json`, unter dem Eintrag des Projekts |
| Claude Code, project | `.mcp.json` im Projektstamm |
| Claude Code, user | `~/.claude.json`, `mcpServers` auf oberster Ebene |

Claude Desktop und Claude Code teilen sich diese Dateien nicht. Die Doku von Claude Code nennt außerdem Pfade, die **nicht** gelesen werden, darunter `~/.claude/mcp.json` und `~/.claude/.mcp.json`. Ein Server im Scope local gehört zu dem Projekt, in dem du ihn hinzugefügt hast, und scheint deshalb in einem anderen Ordner zu verschwinden. Füge ihn dort erneut hinzu oder nutze `--scope user`.

Neu bei dem Werkzeug? Sieh dir die [erste Sitzung mit Claude Code](@guide:claude-code) an. Beachte: [CLAUDE.md](@guide:claude-md-project-setup) enthält Anweisungen, keine Serverdefinitionen.

## So sieht eine korrekte Datei aus

Diese `.mcp.json` aus dem offiziellen Quickstart hat einen Remote- und einen lokalen Server:

```json
{
  "mcpServers": {
    "claude-code-docs": {
      "type": "http",
      "url": "https://code.claude.com/docs/mcp"
    },
    "playwright": {
      "type": "stdio",
      "command": "npx",
      "args": ["-y", "@playwright/mcp@latest"]
    }
  }
}
```

Remote-Einträge brauchen `type` und `url`. Lokale Einträge (stdio) brauchen `command`, meist mit `args` und optional `env`. Claude Code liest einen Eintrag ohne `type` als stdio, deshalb scheitert eine nackte `url`. Die offizielle Anleitung zu Claude Desktop zeigt lokale Einträge mit `command` und `args`, nimm also nicht an, dass ein aus Claude Code kopierter Remote-Eintrag dort funktioniert.

Typische Fehler, nach denen du suchen solltest:

- Ein Komma nach dem letzten Element oder Kommentare. Standard-JSON erlaubt beides nicht.
- Einfache Backslashes in Windows-Pfaden. Schreibe in JSON `C:\\Users\\name\\data`.
- Die ganze Befehlszeile in `command`. Dort gehört das Programm hin, jedes Argument in `args`.
- Relative Pfade wie `./data`. Die [Debugging-Anleitung](https://modelcontextprotocol.io/docs/tools/debugging) warnt, dass das Arbeitsverzeichnis undefiniert sein kann, nutze also absolute Pfade.
- Derselbe Schlüssel zweimal. Pythons Parser behält nur den letzten, andere Parser tun das womöglich stillschweigend ebenso.

Möchtest du das JSON lieber nicht von Hand tippen? Der [MCP-Config-Generator](/de/apps/mcp-config-generator/) baut den Block für deinen Client.

## Das Diagnoseskript ausführen

Speichere dies als `mcp_check.py`. Es nutzt nur die Standardbibliothek, läuft auf deinem Rechner, öffnet keine Netzwerkverbindung und startet keinen Server. Es meldet Feldnamen, Servernamen und Zeilennummern, nie die Werte.

```python
import json, os, re, sys

TYPES = {"stdio", "http", "streamable-http", "sse", "ws"}
VAR = re.compile(r"\$\{([A-Za-z_][A-Za-z0-9_]*)(:-[^}]*)?\}")

def check(text, client="code", env=None):
    """client: 'code' (.mcp.json) or 'desktop'. Never returns config values."""
    env = os.environ if env is None else env
    out, dups = [], []

    def pairs(items):
        seen = {}
        for key, value in items:
            if key in seen:
                dups.append(key)
            seen[key] = value
        return seen

    try:
        data = json.loads(text, object_pairs_hook=pairs)
    except json.JSONDecodeError as e:
        return [f"ERROR json: line {e.lineno} column {e.colno}: {e.msg}"]
    out += [f"ERROR duplicate key '{k}': only the last one survives" for k in dups]
    servers = data.get("mcpServers") if isinstance(data, dict) else None
    if not isinstance(servers, dict):
        return out + ["ERROR top level: no 'mcpServers' object"]
    for name, s in servers.items():
        def add(level, msg):
            out.append(f"{level} {name}: {msg}")
        if not isinstance(s, dict):
            add("ERROR", "entry is not an object")
            continue
        kind = s.get("type")
        if kind is not None and (not isinstance(kind, str) or kind not in TYPES):
            add("ERROR", "unknown 'type'")
        if "url" in s and kind in (None, "stdio"):
            add("ERROR", "has 'url' but 'type' is missing or stdio")
        elif kind in (None, "stdio"):
            cmd = s.get("command")
            if not isinstance(cmd, str) or not cmd.strip():
                add("ERROR", "stdio server needs a 'command' string")
            elif " " in cmd and not os.path.isabs(cmd):
                add("WARN", "'command' contains spaces: move arguments into 'args'")
        elif not isinstance(s.get("url"), str) or not s["url"].strip():
            add("ERROR", "remote server needs 'url'")
        args = s.get("args", [])
        if not isinstance(args, list) or not all(isinstance(a, str) for a in args):
            add("ERROR", "'args' must be a list of strings")
            args = []
        envmap = s.get("env", {})
        if not isinstance(envmap, dict) or not all(isinstance(v, str) for v in envmap.values()):
            add("ERROR", "'env' must map names to strings")
            envmap = {}
        headers = s.get("headers", {})
        headers = headers if isinstance(headers, dict) else {}
        fields = [("command", s.get("command")), ("url", s.get("url"))]
        fields += [(f"args[{i}]", a) for i, a in enumerate(args)]
        fields += [(f"env.{k}", v) for k, v in envmap.items()]
        fields += [(f"headers.{k}", v) for k, v in headers.items()]
        for field, value in fields:
            if not isinstance(value, str):
                continue
            if value != value.strip():
                add("WARN", f"{field} has leading or trailing whitespace")
            if field.startswith(("command", "args")) and value.startswith(("./", "../", "~", ".\\")):
                add("WARN", f"{field} is not an absolute path")
            for var, default in VAR.findall(value):
                if client == "desktop":
                    add("WARN", f"{field} uses ${{{var}}}: expansion is documented for Claude Code")
                elif not default and var not in env:
                    add("WARN", f"{field}: variable {var} is not set and has no default")
    return out

SAMPLE = r"""{
  "mcpServers": {
    "files": {"command": "npx -y some-server", "args": "./data"},
    "remote": {"url": "https://example.com/mcp"},
    "db": {"type": "stdio", "command": "node", "args": ["./server.js"],
           "env": {"TOKEN": "${DEMO_TOKEN}"}}
  }
}"""

def selftest():
    found = check(SAMPLE, env={})
    for line in found:
        print(line)
    assert len(found) == 5, found
    assert sum(x.startswith("ERROR") for x in found) == 2
    assert check('{"mcpServers": {},}')[0].startswith("ERROR json: line 1")
    assert "duplicate" in check('{"mcpServers": {}, "mcpServers": {}}')[0]
    good = '{"mcpServers": {"a": {"type": "http", "url": "https://example.com/mcp"}}}'
    assert check(good) == []
    secret = '{"mcpServers": {"a": {"command": "x", "env": {"K": " s3cr3t "}}}}'
    assert "s3cr3t" not in " ".join(check(secret))
    print("self-test passed")

if __name__ == "__main__":
    if len(sys.argv) < 2:
        selftest()
    else:
        with open(sys.argv[1], encoding="utf-8-sig") as f:
            result = check(f.read(), sys.argv[2] if len(sys.argv) > 2 else "code")
        print("\n".join(result) or "No problems found by these checks")
        sys.exit(1 if any(x.startswith("ERROR") for x in result) else 0)
```

Führe zuerst `python3 mcp_check.py` ohne Argumente aus. Das testet ein absichtlich kaputtes, ins Skript eingebautes Beispiel und muss mit `self-test passed` enden. Das ist die Ausgabe dieses Laufs:

```text
WARN files: 'command' contains spaces: move arguments into 'args'
ERROR files: 'args' must be a list of strings
ERROR remote: has 'url' but 'type' is missing or stdio
WARN db: args[0] is not an absolute path
WARN db: env.TOKEN: variable DEMO_TOKEN is not set and has no default
self-test passed
```

Zwei Fehler und drei Warnungen, aus drei kaputten Einträgen. Prüfe danach deine eigene Datei:

```bash
python3 mcp_check.py .mcp.json code
python3 mcp_check.py "$HOME/Library/Application Support/Claude/claude_desktop_config.json" desktop
```

Der Exit-Code ist 1, wenn es einen `ERROR` gibt. `WARN`-Zeilen sind Hinweise, die Fehlalarme sein können. Ein sauberes Ergebnis bedeutet, dass die Form stimmt, **nicht**, dass der Server funktioniert. Das Skript liest nicht die in `~/.claude.json` verschachtelten Projekteinträge; nutze dafür `claude mcp get <name>`.

Füge deine Config nicht in einen Chat oder ein öffentliches Issue ein, um Hilfe zu bekommen. Sie kann Tokens enthalten. Teile stattdessen die Zeilen des Checkers.

## Den Startbefehl selbst testen

Kopiere `command` und `args` in ein Terminal. Genau das schlägt die [Anleitung für lokale Server](https://modelcontextprotocol.io/docs/develop/connect-local-servers) vor. Ein Programm, das startet und dann auf Eingaben wartet, ist ein gutes Zeichen. Eine Fehlermeldung nennt meist, was fehlt, etwa Node.js. Führe nur Pakete aus, denen du vertraust, denn sie laufen mit deinen Rechten.

Wenn es im Terminal funktioniert, aber nicht im Client, vergleiche die Umgebung:

- Ein stdio-Server erbt nur eine begrenzte Menge von Umgebungsvariablen. Reiche das Nötige über `env` durch.
- Der Client findet das Programm womöglich nicht. Führe `which npx` aus (macOS, Linux) und verwende den vollen Pfad in `command`.
- Prüfe, ob der von `claude mcp get <name>` angezeigte Befehl das ist, was du meintest. Beim Hinzufügen über die CLI muss `--` die Optionen von Claude vom Serverbefehl trennen.

```bash
claude mcp add --env API_KEY=YOUR_KEY --transport stdio myserver -- npx -y your-server-package
```

`your-server-package` und `YOUR_KEY` sind Platzhalter. Bei einem Remote-Server zeigt `curl -I` mit seiner URL, ob er antwortet: `401` oder `403` heißt, du musst dich authentifizieren, während `404` oder `405` trotzdem bedeuten kann, dass der Server läuft, weil viele Endpunkte nur POST akzeptieren. In PowerShell nutze `curl.exe`.

## Änderung anwenden und Logs lesen

Claude Code liest `.mcp.json` beim Sitzungsstart, also beende und starte neu. Wenn du einen Projektserver einmal abgelehnt hast, führe `claude mcp reset-project-choices` aus. In Claude Desktop beendest du die App vollständig; das Fenster zu schließen reicht nicht.

Bei einem langsamen ersten Start in Claude Code erhöhst du das Startlimit (Millisekunden):

```bash
MCP_TIMEOUT=60000 claude
```

Claude Desktop schreibt die MCP-Logs hierhin:

```bash
# macOS
tail -n 20 -F ~/Library/Logs/Claude/mcp*.log
# Linux
tail -n 20 -F ~/.config/Claude/logs/mcp*.log
```

```powershell
# Windows
type "$env:AppData\Claude\logs\mcp*.log"
```

`mcp.log` enthält Verbindungsereignisse und Fehler. `mcp-server-NAME.log` enthält das stderr dieses Servers, das nicht nur Fehler umfasst. Logs können private Daten enthalten, lies sie also vor dem Weitergeben.

## Zur Vertiefung

**stdout gehört dem Protokoll.** Ein stdio-Server darf nicht nach stdout loggen; ein einziges verirrtes `print()` kann die Nachrichten stören. Logge nach stderr.

**Ohne deinen Client testen.** Der [MCP Inspector](https://modelcontextprotocol.io/docs/tools/inspector) verbindet sich direkt mit einem Server:

```bash
npx @modelcontextprotocol/inspector node /absolute/path/to/server.js
```

Als wir geprüft haben, verlangte er Node.js 22.23.4+, 24.22.1+ oder 26.12.1+. Verbindet der Inspector und dein Client nicht, schau auf Config, Umgebung und Client-Logs. Scheitern beide, liegt es am Server. Seine Doku warnt außerdem, dass er Geheimnisse aus `env` speichern kann, lies also zuerst diesen Hinweis.

**Variablen in `.mcp.json`.** Claude Code ersetzt `${VAR}` und `${VAR:-default}` in `command`, `args`, `env`, `url` und `headers`. So kann ein Team die Datei committen, ohne Tokens mitzucommitten. Eine nicht gesetzte Variable ohne Standardwert bleibt als wörtlicher Text stehen und erzeugt eine Warnung. Siehe die [MCP-Referenz](https://code.claude.com/docs/en/mcp).

**Verbunden heißt nicht sicher.** Tool-Ergebnisse sind Text, den das Modell liest. Prüfe also die Risiken durch [Prompt Injection](@guide:prompt-injection) und die Gewohnheiten unter [KI sicher nutzen](@guide:safety), bevor du [Agenten](@guide:agents) Schreibzugriff gibst.

## Häufige Fragen

### Warum läuft der Server in Claude Desktop, aber nicht in Claude Code?

Sie lesen unterschiedliche Dateien. Füge den Server auch zu Claude Code hinzu. Unter macOS oder WSL kann `claude mcp add-from-claude-desktop` Einträge importieren.

### Warum ändern meine Bearbeitungen nichts?

Prüfe den Pfad und starte dann den Client neu. In Claude Code führe `claude mcp list` aus und achte auf eine Parse-Warnung; fehlerhafte Einträge werden übersprungen, während andere trotzdem laden.

### Bedeutet eine bestandene Prüfung, dass der Server verbindet?

Nein. Das Skript liest Text. Zugangsdaten, Pakete, Netzwerk- und Protokollprobleme brauchen den Befehlstest, die Logs oder den Inspector.

### Wohin sollte ich API-Schlüssel schreiben?

In `env`, bei einer Datei, die nur du lesen kannst, oder in Claude Code hinter eine `${VAR}`-Referenz, was die richtige Wahl für eine geteilte `.mcp.json` ist. Committe nie einen echten Schlüssel, und widerrufe jeden Schlüssel, den du versehentlich weitergegeben hast.
