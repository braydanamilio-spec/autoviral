---
id: api-key-safety
title: API-Schlüssel sicher speichern und ein Leak behandeln
description: API-Schlüssel sicher speichern: Umgebungsvariablen, .env, Git-Prüfungen, Rotation und Leak-Reaktion, mit einem Python-Scanner zum Ausführen.
order: 211
category: workflows
tags: API-Schlüssel|KI-Sicherheit|Git
tagkeys: api-keys|ai-security
flow: Schlüssel aus dem Code halten>.env ignorieren>Dateien und Historie scannen>Schlüssel begrenzen>Rotieren oder widerrufen
glance: Geleakter Schlüssel=zuerst widerrufen|.gitignore=nur ungetrackte Dateien|Teilen=Namen, nie Werte
anchors: API-Schlüssel sicher speichern|API-Key Leak|.env Datei Git|API-Schlüssel rotieren
sources: OWASP Secrets Management Cheat Sheet|https://cheatsheetseries.owasp.org/cheatsheets/Secrets_Management_Cheat_Sheet.html;;GitHub: removing sensitive data|https://docs.github.com/en/authentication/keeping-your-account-and-data-secure/removing-sensitive-data-from-a-repository;;GitHub: about secret scanning|https://docs.github.com/en/code-security/secret-scanning/introduction/about-secret-scanning;;GitHub: about push protection|https://docs.github.com/en/code-security/secret-scanning/introduction/about-push-protection;;Git: gitignore|https://git-scm.com/docs/gitignore;;Git: git log|https://git-scm.com/docs/git-log;;Python: os.environ|https://docs.python.org/3/library/os.html;;OpenAI Help: API key safety|https://help.openai.com/en/articles/5112595-best-practices-for-api-key-safety;;Claude Code: permissions|https://code.claude.com/docs/en/permissions
related: safety, claude-code, get-api-key, ai-on-phone, mcp-config-errors, claude-md-project-setup
level: Einsteiger
value: Ein Scanner mit Standardbibliothek, der gefundene Werte nie ausgibt, eine getestete Git-Abfolge für eine getrackte .env und ein Leak-Runbook.
format: incident-runbook
opening: situation
date: 2027-01-29
publish_at: 2027-01-29T09:00
verified: 2026-12-05
code_test: run
approved: 2026-12-05 owner standing rule 2026-12-04: web articles publish when QA passes; translation reviewed by a separate AI agent (owner decision 2026-12-05 relayed by coordinating session: no native review)
---

Du willst gerade ein Projekt pushen und bemerkst einen API-Schlüssel im Code. Um API-Schlüssel sicher zu speichern, **halte sie aus dem Quellcode heraus, lies sie aus der Umgebung oder einem Secrets-Manager, committe nie die Datei, die sie enthält, und gib jedem Schlüssel so wenig Macht wie möglich**. Ist ein Schlüssel bereits in einem Commit, einem Chat oder einem Screenshot gelandet, widerrufe ihn zuerst. Aufräumen kommt danach.

Ein API-Schlüssel funktioniert wie ein Passwort für ein Programm. Wer ihn hat, kann innerhalb der Rechte dieses Schlüssels in deinem Namen handeln. Das kann Kosten auf deinem Konto oder Zugriff auf deine Daten bedeuten.

## Wähle, wo der Schlüssel liegt

| Wo | Sinnvoll für | Hauptschwäche |
| --- | --- | --- |
| In den Quellcode getippt | Nichts | Reist mit jeder Kopie und jedem Commit mit |
| Umgebungsvariable | Lokale Skripte, einfache Dienste | Für den Prozess und seine Kindprozesse sichtbar |
| `.env`-Datei, von Git ignoriert | Der Rechner eines Entwicklers | Eine Klartextdatei auf der Platte |
| Secrets-Manager | Teams und Produktion | Mehr Einrichtung und eigene Zugriffsregeln |

Umgebungsvariablen sind besser als Hardcoding, aber kein Tresor. Das [OWASP-Cheat-Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Secrets_Management_Cheat_Sheet.html) warnt, dass sie über Prozesslisten, Kindprozesse, Logs und Absturzabbilder offengelegt werden können. Für die Produktion lohnt sich ein eigener Secrets-Manager.

## Eine Umgebungsvariable nutzen

In bash oder zsh liest dies den Schlüssel ein, ohne ihn anzuzeigen und ohne seinen Wert in deine Befehlshistorie zu schreiben:

```bash
read -rs DEMO_API_KEY
export DEMO_API_KEY
```

Füge den Schlüssel nach der ersten Zeile ein und drücke Enter. Die Variable gilt für diese Shell-Sitzung. In PowerShell erledigt `$env:DEMO_API_KEY = "YOUR_KEY_HERE"` dasselbe, aber deine Historie behält die Zeile möglicherweise.

In Python liest du sie ein und brichst früh ab, wenn sie fehlt:

```text
import os
key = os.environ.get("DEMO_API_KEY")
if not key:
    raise SystemExit("Set DEMO_API_KEY first")
```

Python erfasst `os.environ` beim Start des Interpreters, wie die [os-Dokumentation](https://docs.python.org/3/library/os.html) erklärt. Eine Variable, die du später in einem anderen Fenster setzt, erscheint nicht in einem bereits laufenden Programm.

Gib den Schlüssel nicht aus, um ihn zu prüfen. Gib aus, ob er existiert.

## Eine .env-Datei nutzen, ohne sie zu committen

Eine `.env`-Datei ist eine Liste von `NAME=value`-Zeilen. Pythons Standardbibliothek lädt sie nicht für dich. In einer POSIX-Shell kannst du eine einfache Datei so laden:

```bash
set -a
. ./.env
set +a
```

Die Shell führt diese Datei als Code aus. Lade also nur eine Datei, die du selbst geschrieben oder vollständig geprüft hast. Setze Werte mit Leerzeichen oder Shell-Sonderzeichen in Anführungszeichen.

Schütze sie dann vor deinem ersten Commit:

```text
# .gitignore
.env
.env.*
!.env.example
```

Committe eine `.env.example` nur mit Namen und Fake-Werten, etwa `DEMO_API_KEY=YOUR_KEY_HERE`. Teammitglieder erfahren, welche Variablen sie brauchen, und kein Geheimnis wandert mit.

### Die Falle: eine Datei, die Git schon verfolgt

Die [gitignore-Dokumentation](https://git-scm.com/docs/gitignore) sagt, dass bereits getrackte Dateien nicht betroffen sind. `.env` nachträglich in `.gitignore` einzutragen ändert nichts. So prüfst und behebst du das:

```bash
git check-ignore -v .env
git rm --cached .env
git check-ignore -v .env
git log --all --oneline -- .env
```

Wir haben dies in einem Wegwerf-Repository mit einem Fake-Schlüssel ausgeführt. Die erste Prüfung gab nichts aus, weil die Datei getrackt war. Nach `git rm --cached` gab die zweite Prüfung die passende Regel aus. Das Log zeigte weiterhin den alten Commit. **Eine Datei aus dem Tracking zu entfernen entfernt sie nicht aus der Historie.** Committe die Entfernung und behandle jeden Schlüssel in dieser Historie als geleakt, falls das Repository je geteilt wurde. Warne vorher dein Team: Wenn sie diesen Commit pullen, kann Git ihre eigene Kopie von `.env` löschen, also sollten sie sie sichern.

## Prüfe deine Dateien vor dem Push

Dieses Skript nutzt nur die Standardbibliothek. Es sucht nach gängigen Schlüsselformen und meldet Datei, Zeile und Art. Den gefundenen Text gibt es nie aus. Speichere es außerhalb deines Projekts als `keyscan.py`.

```python
import os, re, sys, tempfile

# Rough shapes only. Add the prefixes your own providers use.
PATTERNS = [
    ("prefixed key", re.compile(r"\b(?:sk|pk|ghp|rk)[-_][A-Za-z0-9_-]{16,}")),
    ("assigned secret", re.compile(
        r"(?i)(?:api[_-]?key|secret|token|password)\w*[\"']?\s*[=:]\s*[\"']?(?!YOUR|<|\$|os\.)[A-Za-z0-9_\-]{12,}")),
]
SKIP_DIRS = {".git", "node_modules", ".venv", "venv", "__pycache__"}

def scan_text(text):
    """Return (line number, kind). The matched value is never returned."""
    hits = []
    for number, line in enumerate(text.splitlines(), 1):
        for kind, pattern in PATTERNS:
            if pattern.search(line):
                hits.append((number, kind))
                break
    return hits

def scan_folder(root):
    for folder, dirs, files in os.walk(root):
        dirs[:] = [d for d in dirs if d not in SKIP_DIRS]
        for name in sorted(files):
            if name == ".env" or name.startswith(".env."):
                if name != ".env.example":
                    continue  # real secrets belong here; keep it out of Git instead
            path = os.path.join(folder, name)
            if not os.path.isfile(path) or os.path.getsize(path) > 1_000_000:
                continue
            with open(path, encoding="utf-8", errors="ignore") as f:
                for number, kind in scan_text(f.read()):
                    yield os.path.relpath(path, root), number, kind

def env_is_ignored(root):
    """Simple check of the top .gitignore; `git check-ignore -v .env` is the real test."""
    try:
        with open(os.path.join(root, ".gitignore"), encoding="utf-8") as f:
            lines = {line.strip() for line in f}
    except FileNotFoundError:
        return False
    ignore = {".env", "/.env", ".env*", "*.env"}  # ".env.*" alone does not match ".env"
    undo = {"!.env", "!/.env", "!.env*", "!*.env"}
    return bool(lines & ignore) and not lines & undo

def require_key(name, env=None):
    env = os.environ if env is None else env
    value = env.get(name, "").strip()
    if not value:
        raise SystemExit(f"Set {name} first. It is not in this process's environment.")
    return value

def selftest():
    fake = "sk-FAKE-not-a-real-key-000000"  # obviously fake, for testing only
    with tempfile.TemporaryDirectory() as root:
        def write(name, text):
            with open(os.path.join(root, name), "w", encoding="utf-8") as f:
                f.write(text)
        write("app.py", f'import os\nAPI_KEY = "{fake}"\n')
        write("safe.py", 'import os\nAPI_KEY = os.environ["DEMO_API_KEY"]\n')
        write(".env", f"DEMO_API_KEY={fake}\n")
        write(".env.example", "DEMO_API_KEY=YOUR_KEY_HERE\n")
        found = list(scan_folder(root))
        assert found == [("app.py", 2, "prefixed key")], found
        assert fake not in str(found)
        assert not env_is_ignored(root)
        write(".gitignore", ".env\n")
        assert env_is_ignored(root)
        for path, number, kind in found:
            print(f"{path}:{number}: {kind}")
    assert require_key("DEMO_API_KEY", {"DEMO_API_KEY": fake}) == fake
    print("self-test passed")

if __name__ == "__main__":
    if len(sys.argv) < 2:
        selftest()
    else:
        root = sys.argv[1]
        if not os.path.isdir(root):
            sys.exit("Give a folder to scan.")
        results = list(scan_folder(root))
        for path, number, kind in results:
            print(f"{path}:{number}: {kind}")
        if not env_is_ignored(root):
            print("note: no simple .env rule in the top .gitignore")
        print(f"{len(results)} line(s) to review")
        sys.exit(1 if results else 0)
```

Starte es ohne Argumente, um es an temporären Dateien mit einem offensichtlich falschen Schlüssel zu testen:

```bash
python3 keyscan.py
```

Das ist die Ausgabe unseres Laufs:

```text
app.py:2: prefixed key
self-test passed
```

Richte es dann auf ein Projekt:

```bash
python3 keyscan.py path/to/project
```

Exit-Code 1 bedeutet, dass es Zeilen zu prüfen gibt. Rechne mit Fehlalarmen und mit übersehenen Treffern. Das Skript kennt nur wenige Formen, überspringt große Dateien und lässt echte `.env`-Dateien absichtlich aus. Es liest den Arbeitsordner, nicht die Git-Historie. Speicherst du das Skript im geprüften Ordner, meldet es seinen eigenen Fake-Testschlüssel.

Um in der Historie nach einer bestimmten Zeichenkette zu suchen, bietet Git `-S`. Das findet Commits, die geändert haben, wie oft diese Zeichenkette vorkommt:

```bash
git log --all --oneline -S"sk-FAKE"
```

Suche nach einem kurzen, nicht geheimen Präfix. Tippst du einen ganzen echten Schlüssel in einen Befehl, landet er in deiner Shell-Historie.

## Bei einem Leak: halte diese Reihenfolge ein

- **Widerrufe oder rotiere ihn** im Dashboard des Anbieters. Der [Leitfaden von GitHub](https://docs.github.com/en/authentication/keeping-your-account-and-data-secure/removing-sensitive-data-from-a-repository) setzt das vor jede Bereinigung der Historie.
- **Erstelle einen neuen Schlüssel** nur mit den nötigen Rechten und aktualisiere die Stellen, die ihn nutzen.
- **Prüfe Verbrauch und Logs** auf Anfragen, die nicht von dir stammen. Kontaktiere den Anbieter, wenn du welche findest.
- **Entferne das Geheimnis** aus aktuellen Dateien, Logs, Tickets und Chatnachrichten.
- **Entscheide über die Historie.** Sie umzuschreiben stört den Betrieb und ist optional, sobald der alte Schlüssel tot ist.
- **Baue eine Sperre ein**, damit derselbe Weg nicht erneut leaken kann.

Zum Umschreiben der Historie dokumentiert GitHub das separate Werkzeug `git-filter-repo`. Lies die ganze Seite, bevor du es ausführst. Commit-Hashes ändern sich, und ein alter Klon kann die Daten zurückpushen. Kopien können auch in Forks, Klonen und zwischengespeicherten Ansichten überleben. Eine Datei oder einen Commit zu löschen ersetzt deshalb nie das Widerrufen des Schlüssels.

## Plane die Rotation, bevor du sie brauchst

Rotation heißt, einen Schlüssel absichtlich zu ersetzen. Ein ruhiger Ablauf sieht so aus: neuen Schlüssel erstellen, ausrollen, bestätigen, dass Anfragen gelingen, dann den alten widerrufen. Vermutest du ein Leak, verzichte auf die Überlappung und widerrufe sofort, auch wenn etwas ausfällt.

Notiere zu jedem Schlüssel: seinen Namen, welcher Dienst ihn nutzt, wem er gehört und wo er gespeichert ist. Schreibe nie den Wert auf. Wähle dann ein Prüfdatum, das zum Risiko passt. OWASP rät, die Rotationshäufigkeit an Rechte und Exposition des Schlüssels anzupassen.

## Zur Vertiefung

**Verkleinere den Schadensradius.** Nutze einen Schlüssel pro Projekt und pro Person. Setze Ausgabenlimits, wo der Anbieter sie bietet, und prüfe, ob ein Limit Anfragen blockiert oder nur eine Warnung schickt. Die [Hinweise von OpenAI](https://help.openai.com/en/articles/5112595-best-practices-for-api-key-safety) behandeln auch Ablaufdaten und IP-Allowlists.

**Halte Schlüssel vom Client fern.** Alles, was an einen Browser oder eine Mobil-App ausgeliefert wird, lässt sich extrahieren. Setze deinen eigenen Server zwischen App und Anbieter.

**Lass auch die Plattform aufpassen.** Laut GitHub deckt das [Secret Scanning](https://docs.github.com/en/code-security/secret-scanning/introduction/about-secret-scanning) die gesamte Historie öffentlicher Repositories kostenlos ab. Die [Push Protection](https://docs.github.com/en/code-security/secret-scanning/introduction/about-push-protection) kann einen Push blockieren, der eine unterstützte Art von Geheimnis enthält. Sie erkennt nicht jedes Geheimnis, und eine Blockade lässt sich umgehen.

**Achte auf KI-Werkzeuge.** Ein Coding-Assistent kann Dateien in deinem Projekt lesen. In [Claude Code](@guide:claude-code) kann eine Deny-Regel das Lesen von `.env` blockieren; siehe auch die [Einrichtung von CLAUDE.md](@guide:claude-md-project-setup) und den [Claude-Code-Spickzettel](@res:claude-code). Eine Regel begrenzt, was dieses Werkzeug liest, nicht jedes Programm, das du es ausführen lässt. Für Tool-Server zeigt unsere Seite zu [MCP-Konfigurationsfehlern](@guide:mcp-config-errors), wie man eine Konfiguration teilt, ohne Werte zu teilen. Inhalte, die ein Agent liest, können feindselige Anweisungen enthalten, lies also auch über [Prompt Injection](@guide:prompt-injection).

## Wann dieser Rat nicht passt

Diese Seite eignet sich für Einzelpersonen und kleine Teams. Regulierte oder große Organisationen haben meist verbindliche Regeln zur Speicherung von Geheimnissen, zur Rotation und zur Meldung von Vorfällen. Halte dich daran und informiere dein Sicherheitsteam bei einem Leak schnell. Unser Scanner ist ein Lernwerkzeug und kein Ersatz für einen gepflegten Scanner. Für allgemeinere Gewohnheiten siehe [KI sicher nutzen](@guide:safety) und die [Checkliste für sichere KI-Nutzung](@res:safety).

## Häufige Fragen

### Ist ein privates Repository ein sicherer Ort für einen Schlüssel?

Nein. Mitarbeitende, Integrationen und lokale Klone erhalten alle eine Kopie. Ein Repository kann außerdem später öffentlich werden.

### Ich habe den Commit sofort gelöscht. Muss ich trotzdem rotieren?

Ja. Du kannst nicht wissen, wer ihn in der Zwischenzeit kopiert hat. Das Widerrufen ist der Schritt, der die Kopie wertlos macht.

### Reicht es, die .env-Datei zu verschlüsseln?

Das hilft bei einer verlorenen Festplatte oder einem geteilten Ordner. Das Programm braucht trotzdem den Klartextwert, und auch der Entschlüsselungsschlüssel braucht ein sicheres Zuhause.

### Darf ich einem Kollegen einen Schlüssel im Chat schicken?

Vermeide das. Gib jeder Person einen eigenen Schlüssel oder teile ihn über einen Secrets-Manager, der Zugriffe protokolliert.

### Was sollte ein Log zeigen?

Den Namen der Variable und ob sie vorhanden war. Nie den Wert, und sei vorsichtig mit vollständigen Request-Headern.
