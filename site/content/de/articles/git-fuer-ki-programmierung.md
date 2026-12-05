---
id: git-for-ai-coding
title: Git beim Programmieren mit KI: Sichern und zurück
description: Git-Grundlagen für KI-Coding-Tools: Checkpoint committen, bevor der Agent läuft, dann Änderungen, neue Dateien oder Commits gezielt zurücknehmen.
order: 220
category: workflows
tags: Git|Programmieren|Rückgängig machen
tagkeys: git|coding
flow: Checkpoint>Werkzeug arbeiten lassen>Diff lesen>Behalten oder zurück>Prüfen
glance: Vor dem Werkzeuglauf=auf einem Branch committen|Neue Dateien=restore lässt sie stehen|Nie abgedeckt=ignorierte Dateien
anchors: Git für KI-Programmierung|KI-Codeänderungen rückgängig machen|Git-Checkpoint vor KI|git restore vs revert
sources: git-restore|https://git-scm.com/docs/git-restore;;git-stash|https://git-scm.com/docs/git-stash;;git-revert|https://git-scm.com/docs/git-revert;;git-reset|https://git-scm.com/docs/git-reset;;git-clean|https://git-scm.com/docs/git-clean;;git-reflog|https://git-scm.com/docs/git-reflog;;git-diff|https://git-scm.com/docs/git-diff;;Claude Code: Checkpointing|https://code.claude.com/docs/en/checkpointing
related: review-ai-code, claude-code, claude-md-project-setup, api-key-safety
level: Einsteiger
value: Eine Rückgängig-Tabelle nach Situation und eine Python-Demo nur mit Standardbibliothek, die jeden Befehl in einem temporären Repository belegt, samt dem, was liegen bleibt.
format: incident-runbook
opening: direct-answer
date: 2027-02-12
publish_at: 2027-02-12T09:00
verified: 2026-12-05
code_test: run
approved: 2026-12-05 owner standing rule 2026-12-04: web articles publish when QA passes; translation reviewed by a separate AI agent (owner decision 2026-12-05 relayed by coordinating session: no native review)
---

Um ein KI-Coding-Werkzeug sicher zu nutzen, **committe deinen funktionierenden Stand, bevor das Werkzeug ihn anfasst, arbeite auf einem separaten Branch, lies das Diff und dann behalte oder verwirf**. Für nicht committete Änderungen an verfolgten Dateien nutze `git restore`. Bei neuen Dateien sieh zuerst mit `git clean -n` nach. Für einen schon gemachten Commit nutze `git revert`. Ein Commit ist dein Checkpoint. Alles, was Git nicht verfolgt, liegt außerhalb davon.

Diese Seite behandelt nur Git, gilt also für jedes Werkzeug, das Dateien in deinem Ordner bearbeitet. Für eine werkzeugspezifische Anleitung siehe die [erste Claude-Code-Sitzung](@guide:claude-code). Um zu beurteilen, ob die Änderungen etwas taugen, lies, [wie man KI-geschriebenen Code prüft](@guide:review-ai-code).

## Vor dem Werkzeuglauf einen Checkpoint setzen

Führe das in deinem Projektordner aus:

```bash
git status
git add -A
git status
git commit -m "checkpoint before AI change"
git switch -c ai-attempt
```

Das zweite `git status` ist wichtig. `git add -A` stagt jede Änderung, die nicht ignoriert wird, also lies die Liste, bevor du committest. Siehst du eine `.env`-Datei, einen Schlüssel oder eine große Datendatei, nimm sie mit `git restore --staged <file>` aus dem Staging und trag sie in `.gitignore` ein. In einem ganz neuen Repository ohne Commit hat dieser Befehl nichts, woraus er wiederherstellen kann, nutze dann `git rm --cached <file>`. Der Leitfaden zum [sicheren Speichern von API-Schlüsseln](@guide:api-key-safety) erklärt, was zu tun ist, wenn ein Schlüssel schon committet wurde.

Gibt es nichts zu committen, hast du schon einen Checkpoint: den letzten Commit. Notiere seinen kurzen Hash mit `git log --oneline -1`. Der neue Branch bedeutet, dass deine Hauptlinie unverändert bleibt, während das Werkzeug experimentiert.

Halte Aufträge klein. Eine Aufgabe pro Commit gibt dir viele Stellen, zu denen du zurückkehren kannst, statt einer großen Änderung, die du ganz annehmen oder ablehnen musst.

## Sehen, was sich wirklich geändert hat

```bash
git status --short
git diff HEAD
git diff --staged
```

Laut dem [Handbuch zu git diff](https://git-scm.com/docs/git-diff) vergleicht das einfache `git diff` deine Dateien mit der Staging-Area, `--staged` vergleicht die Staging-Area mit dem letzten Commit, und `git diff HEAD` zeigt beides zusammen. Keines davon zeigt nicht verfolgte Dateien. Eine ganz neue Datei erscheint in `git status`, aber nicht im Diff. Führe `git add -N <file>` aus, um sie zu markieren, dann erscheint ihr Inhalt. **Führe danach `git restore --staged <file>` aus, um die Markierung zu entfernen.** Solange sie gesetzt ist, behandelt Git die Datei als Teil der Staging-Area: `git restore --staged --worktree` und `git reset --hard` löschen sie von der Festplatte, und `git stash` schlägt fehl.

Werkzeuge, die Shell-Befehle ausführen, können auch selbst committen. Prüfe auch `git log --oneline`. Ist die Arbeit schon auf deinem Branch committet, vergleiche sie mit dem Checkpoint per `git diff <checkpoint>..HEAD`.

## Das Rückgängig wählen, das zum Schaden passt

| Situation | Befehl | Was liegen bleibt |
| --- | --- | --- |
| Eine verfolgte Datei ist falsch, nicht committet | `git restore --staged --worktree -- path` | Jede andere Änderung |
| Alle verfolgten Änderungen sind falsch | `git restore --staged --worktree -- .` | Nicht verfolgte und ignorierte Dateien |
| Neue Dateien, die du nicht willst | `git clean -nd`, dann `git clean -fd` | Ignorierte Dateien |
| Noch unsicher, willst aber einen sauberen Ordner | `git stash push -u` | Ignorierte Dateien |
| Schlechter Commit, Historie soll bleiben | `git revert <commit>` | Spätere Commits |
| Eine Datei aus einem alten Commit gebraucht | `git restore --source=<commit> -- path` | Die Staging-Area |
| Ganzer Branch ist eine Sackgasse | committen oder stashen, dann `git switch -` | Den Branch, den du später wieder ansehen kannst |

### Nicht committete Änderungen

[`git restore`](https://git-scm.com/docs/git-restore) ohne Optionen stellt den Arbeitsbaum aus der Staging-Area wieder her. Hat das Werkzeug seine Änderungen schon gestagt, kommt die gestagte Version zurück, nicht dein Checkpoint. Mit `--staged --worktree` werden beide aus dem letzten Commit zurückgesetzt. Eine neue, schon gestagte Datei wird von diesem Befehl gelöscht, weil der letzte Commit sie nicht enthält. Er überschreibt auch deine eigenen nicht committeten Änderungen, weshalb zuerst der Checkpoint kommt.

### Neue Dateien

Wiederherstellen entfernt keine nicht verfolgten Dateien. Das tut [`git clean`](https://git-scm.com/docs/git-clean), und zwar endgültig. Führe immer den Probelauf `git clean -nd` aus und lies jeden Namen. Setze `-x` nicht beiläufig: Es entfernt auch ignorierte Dateien, wo oft lokale Einstellungen liegen.

### Parken statt löschen

[`git stash push -u`](https://git-scm.com/docs/git-stash) speichert verfolgte Änderungen und nicht verfolgte Dateien und räumt dann den Ordner auf. Hole sie mit `git stash pop` zurück. Gibt es beim Pop einen Konflikt, behält Git den Stash-Eintrag, sodass nichts verloren geht, während du ihn klärst.

### Commits

[`git revert`](https://git-scm.com/docs/git-revert) legt einen neuen Commit an, der einen früheren umkehrt. Er braucht einen sauberen Arbeitsbaum. Weil die Historie nur ergänzt wird, ist er die richtige Wahl für bereits gepushte Arbeit.

[`git reset --hard <commit>`](https://git-scm.com/docs/git-reset) verschiebt den Branch zurück und überschreibt verfolgte Dateien. Nicht committete Änderungen gehen verloren. Das Handbuch warnt auch, dass er nicht verfolgte Dateien überschreiben kann. Nutze ihn nur, wenn du `git status` geprüft hast und es ernst meinst.

## Einen verworfenen Commit zurückholen

Hast du einen Commit weg-resettet, sieh ins [Reflog](https://git-scm.com/docs/git-reflog):

```bash
git reflog
git branch rescue "HEAD@{1}"
```

`HEAD@{1}` bedeutet, wo HEAD einen Schritt zuvor war. Nach mehr Schritten wähle die richtige Zeile aus der Liste. Das Reflog ist lokal in deinem Klon, und Einträge verfallen. Das Handbuch nennt als Standard 30 Tage für nicht erreichbare und 90 für erreichbare Einträge. Es hilft bei Commits. Es ist kein Backup für Arbeit, die du nie committet hast.

## In einem Wegwerf-Repository beweisen

Speichere das als `undo_demo.py`. Es braucht Python und das Programm `git`, nutzt nur die Standardbibliothek, läuft offline und legt einen eigenen temporären Ordner an, den es am Ende löscht. Es ignoriert deine globalen Git-Einstellungen und fasst dein Projekt nie an.

```python
import os, shutil, subprocess, tempfile
from pathlib import Path

def demo():
    root = Path(tempfile.mkdtemp(prefix="git-undo-"))
    env = dict(os.environ, GIT_CONFIG_GLOBAL=os.devnull, GIT_CONFIG_NOSYSTEM="1",
               GIT_AUTHOR_NAME="Demo", GIT_AUTHOR_EMAIL="demo@example.invalid",
               GIT_COMMITTER_NAME="Demo", GIT_COMMITTER_EMAIL="demo@example.invalid")
    for key in ("GIT_DIR", "GIT_WORK_TREE", "GIT_INDEX_FILE"):
        env.pop(key, None)

    def git(*args):
        done = subprocess.run(["git", *args], cwd=root, env=env, check=True,
                              capture_output=True, text=True)
        return done.stdout.strip()

    def write(name, text):
        (root / name).write_text(text, encoding="utf-8")

    def read(name):
        return (root / name).read_text(encoding="utf-8")

    try:
        git("init", "-q")
        write(".gitignore", ".env\n")
        write("app.py", "VERSION = 1\n")
        write(".env", "KEY=original\n")
        git("add", "-A")
        git("commit", "-qm", "checkpoint")
        start = git("rev-parse", "HEAD")

        # 1. An uncommitted bad edit plus a new file
        write("app.py", "VERSION = 'broken'\n")
        write("extra.py", "junk = True\n")
        write(".env", "KEY=changed\n")
        git("restore", "--staged", "--worktree", "--", ".")
        assert read("app.py") == "VERSION = 1\n"
        assert (root / "extra.py").exists()
        print("restore: tracked file is back, new file is still there")
        print("clean preview:", git("clean", "-nd"))

        # 2. Park everything, including untracked files
        git("stash", "push", "-u", "-q", "-m", "agent attempt")
        assert not (root / "extra.py").exists()
        assert read(".env") == "KEY=changed\n"
        print("stash -u: new file parked, ignored .env untouched")
        git("stash", "pop", "-q")
        assert (root / "extra.py").exists()

        # 3. A bad commit, undone by a new commit
        write("app.py", "VERSION = 2\n")
        git("add", "-A")
        git("commit", "-qm", "agent change")
        bad = git("rev-parse", "HEAD")
        git("revert", "--no-edit", bad)
        assert read("app.py") == "VERSION = 1\n"
        assert not (root / "extra.py").exists()
        assert git("rev-list", "--count", "HEAD") == "3"
        print("revert: content undone, history now has 3 commits")

        # 4. reset --hard, then find the lost commit again
        tip = git("rev-parse", "HEAD")
        git("reset", "-q", "--hard", start)
        assert git("rev-parse", "HEAD@{1}") == tip
        git("branch", "rescue", "HEAD@{1}")
        assert git("rev-parse", "rescue") == tip
        print("reflog: the dropped commit is saved on branch 'rescue'")
        assert read(".env") == "KEY=changed\n"
        print("ignored .env was never restored by any step")
    finally:
        shutil.rmtree(root, ignore_errors=True)

demo()
```

Führe `python3 undo_demo.py` aus. Ein erfolgreicher Lauf gibt aus:

```text
restore: tracked file is back, new file is still there
clean preview: Would remove extra.py
stash -u: new file parked, ignored .env untouched
revert: content undone, history now has 3 commits
reflog: the dropped commit is saved on branch 'rescue'
ignored .env was never restored by any step
```

Sieh dir die letzte Zeile an. Das Skript hat `.env` geändert, und kein Schritt hat den alten Wert zurückgebracht, weil Git ihn nie hatte. Ist dir eine Einstellungsdatei wichtig, kopiere sie vor einer riskanten Sitzung an einen Ort außerhalb des Projekts.

## Was ein Git-Checkpoint nicht abdeckt

- Ignorierte Dateien, etwa `.env` oder lokale Datenbanken, die in `.gitignore` stehen.
- Alles außerhalb des Repository-Ordners, auch globale Konfiguration.
- Wirkungen von Befehlen: Datenbankänderungen, verschickte E-Mails, ausgerollte Releases, installierte Pakete.
- Bereits gepushte Commits, die andere vielleicht geholt haben.
- Ein geleaktes Geheimnis. Die Datei zu entfernen macht den Schlüssel nicht wieder sicher; widerrufe ihn.

Dagegen muss die Abwehr früher ansetzen. Begrenze, was das Werkzeug ausführen darf, und halte echte Zugangsdaten davon fern. Auch Text, den das Werkzeug liest, kann versuchen, es zu steuern, was die Seite zur [Prompt Injection](@guide:prompt-injection) erklärt. Allgemeine Gewohnheiten stehen in [KI sicher nutzen](@guide:safety).

## Zur Vertiefung: eingebaute Checkpoints und Projektregeln

Manche Werkzeuge halten eigene Wiederherstellungspunkte. Die [Seite zum Checkpointing](https://code.claude.com/docs/en/checkpointing) von Claude Code sagt, dass `/rewind` Dateien wiederherstellt, die über seine Dateibearbeitungs-Werkzeuge geändert wurden. Eine nur durch Shell-Befehle geänderte Datei wird nicht verfolgt, und die Seite sagt, dass Checkpoints kein Ersatz für Versionsverwaltung sind. Andere Werkzeuge verhalten sich anders, lies also deren Dokumentation, bevor du dich auf einen Rückgängig-Knopf verlässt.

Du kannst deine Git-Regeln auch dorthin schreiben, wo das Werkzeug sie liest, zum Beispiel „nicht ohne Rückfrage committen oder pushen“. Der [Leitfaden zur CLAUDE.md](@guide:claude-md-project-setup) zeigt es für ein Werkzeug. Eine Anweisung ist keine Sperre, also prüfe danach trotzdem `git log`. Der [Claude-Code-Spickzettel](@res:claude-code) listet die Sitzungsbefehle neben den Git-Gewohnheiten auf.

## Häufige Fragen

### Brauche ich dafür GitHub?

Nein. Jeder Befehl hier funktioniert in einem lokalen Repository, das mit `git init` angelegt wurde. Ein Remote fügt eine Kopie an anderer Stelle hinzu, was hilft, wenn deine Festplatte ausfällt, enthält aber nur, was du gepusht hast.

### Was ist der Unterschied zwischen restore, revert und reset?

`restore` ändert Dateiinhalte. `revert` fügt einen neuen Commit hinzu, der einen früheren aufhebt. `reset` verschiebt den Branch-Zeiger und überschreibt mit `--hard` auch deine Dateien.

### Soll ich das KI-Werkzeug Git-Befehle ausführen lassen?

Lesende Befehle wie `git status` und `git diff` sind wenig riskant. Überlege, bevor du `commit` erlaubst, und sei streng bei `push`, `reset` und `clean`, weil ihre Wirkungen schwerer oder gar nicht rückgängig zu machen sind.

### Kann ich Änderungen zurücknehmen, wenn ich den Checkpoint vergessen habe?

Teilweise. Verfolgte Dateien können auf den letzten Commit zurück, aber das verwirft auch deine eigene nicht committete Arbeit darin. Führe zuerst `git stash push -u` aus, damit nichts verloren geht, und hole dann heraus, was du brauchst.
