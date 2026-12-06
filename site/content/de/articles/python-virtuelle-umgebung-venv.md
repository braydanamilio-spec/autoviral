---
id: python-venv
title: Virtuelle Python-Umgebungen für KI-Skripte (venv)
description: Mit einer virtuellen Python-Umgebung KI-Skripte ausführen, ohne das System-Python anzufassen: Entscheidungsbaum, genaue Befehle und ein Offline-Check.
order: 230
category: workflows
tags: Programmieren|Einsteiger|virtuelle Umgebung
tagkeys: coding|beginners
flow: Entscheiden>venv erstellen>Aktivieren>Installieren>Liste speichern
glance: Erstellen=python3 -m venv .venv|Prüfen=sys.prefix != sys.base_prefix|Wenn kaputt=löschen und neu anlegen
anchors: Python virtuelle Umgebung|python venv|externally managed environment|pip install KI Skript
sources: Python: venv, creation of virtual environments|https://docs.python.org/3/library/venv.html;;Python Packaging User Guide: pip and virtual environments|https://packaging.python.org/en/latest/guides/installing-using-pip-and-virtual-environments/;;PyPA: Externally managed environments|https://packaging.python.org/en/latest/specifications/externally-managed-environments/;;pip: pip freeze|https://pip.pypa.io/en/stable/cli/pip_freeze/;;pipx documentation|https://pipx.pypa.io/stable/
related: api-key-safety, git-for-ai-coding, review-ai-code, rate-limit-429
level: Einsteiger
value: Ein Entscheidungsbaum für venv, pipx oder gar nichts sowie ein lauffähiges Offline-Skript, das nachweist, welcher Interpreter isoliert ist.
format: decision-tree
opening: mistake
date: 2027-02-24
publish_at: 2027-02-24T09:00
verified: 2026-12-05
code_test: run
approved: 2026-12-05 owner standing rule 2026-12-04: web articles publish when QA passes; translation reviewed by a separate AI agent (owner decision 2026-12-05 relayed by coordinating session: no native review)
---

Der häufige Fehler ist, `pip install` für ein KI-Skript direkt in das Python auszuführen, das dein Computer ohnehin schon nutzt. Die Lösung: **Gib jedem Projekt seine eigene virtuelle Umgebung.** Erstelle sie im Projektordner mit `python3 -m venv .venv`, aktiviere sie mit `source .venv/bin/activate` (Windows: `.venv\Scripts\activate`) und installiere dann mit `python -m pip install`. Wenn etwas kaputtgeht, lösche `.venv` und baue es neu auf.

Eine virtuelle Umgebung ist ein Ordner mit eigenem Platz für installierte Pakete. Die [Python-Dokumentation zu venv](https://docs.python.org/3/library/venv.html) sagt, dass sie standardmäßig von den Paketen der Basisinstallation isoliert ist. So kann ein Projekt die Bibliotheksversionen haben, die es braucht, ohne zu ändern, was andere Projekte sehen.

Sie ist keine Sicherheits-Sandbox. Ein Skript darin kann weiterhin mit deinen Rechten deine Dateien lesen und dein Netzwerk nutzen. [Prüfe KI-geschriebenen Code](@guide:review-ai-code), bevor du ihn ausführst.

## Entscheide, was du brauchst

Geh die Fragen der Reihe nach durch und stoppe beim ersten „ja“.

```text
1. Installierst du eine Kommandozeilen-App, die du überall willst (keine Bibliothek)?
   ja -> pipx in Betracht ziehen
2. Hat pip mit einer "externally managed"-Meldung abgelehnt?
   ja -> ein venv erstellen, nichts erzwingen
3. Ist das ein Wegwerf-Experiment?
   ja -> ein venv in einem temporären Ordner, danach löschen
4. Importiert das Skript etwas außerhalb der Standardbibliothek?
   ja -> ein venv pro Projekt
5. Nur Standardbibliothek?
   ja -> ein venv ist optional
```

| Deine Situation | Wahl | Warum |
| --- | --- | --- |
| Ein Skript, das über eine Bibliothek einen KI-Dienst aufruft | venv im Projekt | Die Versionen bleiben beim Projekt |
| Zwei Projekte brauchen verschiedene Versionen einer Bibliothek | Zwei venvs | Eine Umgebung hält eine Version |
| Ein fertiges Werkzeug wie ein Formatierer | pipx | Es legt pro App eine Umgebung an |
| Ein kurzes Skript nur mit Standardbibliothek | Nichts oder ein venv | Es gibt nichts zu installieren |

[pipx](https://pipx.pypa.io/stable/) ist für Anwendungen gedacht, die du als Befehle ausführst. Es ersetzt keine Projektumgebung, in der dein eigener Code Bibliotheken importiert.

## Umgebung erstellen und aktivieren

macOS und Linux:

```bash
cd my-ai-project
python3 -m venv .venv
source .venv/bin/activate
python -m pip install requests
```

Windows PowerShell:

```powershell
cd my-ai-project
py -m venv .venv
.venv\Scripts\Activate.ps1
python -m pip install requests
```

In der alten Eingabeaufforderung führst du `.venv\Scripts\activate.bat` aus. Mit der fish-Shell nutzt du `source .venv/bin/activate.fish`. `requests` ist nur ein Beispielpaket, und seine Installation braucht eine Netzwerkverbindung.

Verweigert PowerShell die Ausführung des Aktivierungsskripts, weist die Python-Dokumentation darauf hin, dass du es für dein Benutzerkonto erlauben musst:

```powershell
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser
```

Das ändert eine Windows-Sicherheitseinstellung für dein Konto. Frag auf einem Arbeitsrechner zuerst die Verantwortlichen oder verzichte auf die Aktivierung, wie unten beschrieben.

Wenn du fertig bist, tippe `deactivate`. Beim nächsten Mal aktivierst du nur wieder; du erstellst und installierst nichts neu.

`python -m pip` statt nur `pip` zu schreiben ist eine nützliche Gewohnheit. Es installiert in den Interpreter, der gerade `python` ist, sodass du nur diese eine Sache prüfen musst.

## Aktivierung weglassen, wenn sie stört

Die Aktivierung ist eine Bequemlichkeit für dein Terminal. Laut Dokumentation kannst du stattdessen den Interpreter der Umgebung mit vollem Pfad aufrufen:

```bash
.venv/bin/python my_script.py
```

Unter Windows lautet der Pfad `.venv\Scripts\python.exe`. Das ist praktisch für geplante Aufgaben und Editor-Tasks, bei denen niemand `activate` tippt. Wähle im Editor den Interpreter in `.venv` aus, damit der Ausführen-Button denselben nutzt wie dein Terminal.

## Prüfe, welches Python du wirklich nutzt

Die meiste Verwirrung um „module not found“ entsteht, weil ein Interpreter installiert und ein anderer ausführt. Der dokumentierte Test ist, dass sich `sys.prefix` innerhalb einer virtuellen Umgebung von `sys.base_prefix` unterscheidet.

Das folgende Programm nutzt nur die Standardbibliothek und läuft offline. Es meldet, ob der aktuelle Interpreter in einem venv steckt, baut ein temporäres ohne pip, stellt dessen Interpreter dieselbe Frage und entfernt es wieder. Speichere es als `venv_check.py`.

```python
import json, os, subprocess, sys, tempfile, venv

PROBE = (
    "import json, sys; print(json.dumps({"
    "'in_venv': sys.prefix != sys.base_prefix, 'prefix': sys.prefix}))"
)

def interpreter(env_dir):
    """Path to the Python inside an environment, without activating it."""
    if os.name == "nt":
        return os.path.join(env_dir, "Scripts", "python.exe")
    return os.path.join(env_dir, "bin", "python")

def probe(python):
    done = subprocess.run([python, "-c", PROBE], capture_output=True, text=True, check=True)
    return json.loads(done.stdout)

def demo():
    print("current interpreter in a venv:", sys.prefix != sys.base_prefix)
    with tempfile.TemporaryDirectory() as tmp:
        env_dir = os.path.join(os.path.realpath(tmp), ".venv")
        venv.EnvBuilder(with_pip=False, symlinks=os.name != "nt").create(env_dir)
        info = probe(interpreter(env_dir))
        assert info["in_venv"]
        assert os.path.samefile(info["prefix"], env_dir)
        with open(os.path.join(env_dir, "pyvenv.cfg"), encoding="utf-8") as f:
            cfg = dict(line.split("=", 1) for line in f if "=" in line)
        cfg = {k.strip(): v.strip() for k, v in cfg.items()}
        print("new environment is a venv:", info["in_venv"])
        print("sees system packages:", cfg["include-system-site-packages"])
    print("temporary environment removed:", not os.path.exists(env_dir))

demo()
```

Führe `python3 venv_check.py` aus. Aus einem normalen, nicht aktivierten Interpreter gestartet, sieht die Ausgabe so aus:

```text
current interpreter in a venv: False
new environment is a venv: True
sees system packages: false
temporary environment removed: True
```

Die erste Zeile zeigt `True`, wenn du es innerhalb einer Umgebung ausführst. Die dritte Zeile zeigt, dass systemweite Pakete vor der neuen Umgebung verborgen sind.

## Abhängigkeiten speichern und neu aufbauen

Eine Umgebung ist ein Wegwerfartikel. Die Dokumentation sagt, man solle sie weder verschieben noch kopieren und nicht in Git einchecken. Was du behältst, ist die Paketliste.

```bash
python -m pip freeze > requirements.txt
# later, or on another computer, inside a new venv
python -m pip install -r requirements.txt
```

Die [Referenz zu pip freeze](https://pip.pypa.io/en/stable/cli/pip_freeze/) sagt, dass die Ausgabe die installierten Pakete im Requirements-Format auflistet. Sie sagt auch, dass dies weder eine Lockdatei noch das Ergebnis eines Abhängigkeitsauflösers ist. Eine auf einem System erstellte Liste muss auf einem anderen eventuell angepasst werden.

Ab Python 3.13 legt `venv` in der Umgebung eine `.gitignore` für Git an. Bei älteren Versionen fügst du `.venv/` zur Ignore-Datei deines Projekts hinzu. Zu Sicherungspunkten siehe [Git beim Programmieren mit KI](@guide:git-for-ai-coding).

KI-Skripte brauchen oft einen API-Schlüssel. Schreib ihn nicht in den Code oder in `requirements.txt` und bewahre ihn nicht in `.venv` auf. Folge der Anleitung zum [sicheren Speichern von API-Schlüsseln](@guide:api-key-safety).

## Wenn pip meldet, das System sei extern verwaltet

Manche Betriebssysteme markieren ihr Python so, dass pip außerhalb einer virtuellen Umgebung nicht hineininstalliert. Die [Packaging-Spezifikation](https://packaging.python.org/en/latest/specifications/externally-managed-environments/) erklärt, dass ein anderes Werkzeug, meist der Paketmanager des Systems, diese Pakete verwaltet.

Greif nicht zu `--break-system-packages`. Die Spezifikation behandelt diese Übersteuerung als riskant und warnt, dass das Mischen von Werkzeugen im schlimmsten Fall das Betriebssystem beschädigen kann. Erstelle stattdessen ein venv. Für Kommandozeilen-Apps nutze pipx.

Vermeide auch `sudo pip install`, um an einem Berechtigungsfehler vorbeizukommen. Es legt Dateien dorthin, wo dein System selbst das Sagen erwartet.

## Häufige Probleme beheben

| Symptom | Wahrscheinliche Ursache | Was tun |
| --- | --- | --- |
| `ModuleNotFoundError` nach der Installation | In einen anderen Interpreter installiert | Den Check ausführen, dann mit `python -m pip` neu installieren |
| Umgebung nach Umbenennen des Ordners kaputt | Umgebungen lassen sich nicht verschieben | `.venv` löschen, neu anlegen, aus der Liste neu installieren |
| Funktioniert nach einem Python-Upgrade nicht mehr | Sie zeigt auf das alte Basis-Python | Neu anlegen |
| `python` unter macOS oder Linux nicht gefunden | Der Befehl heißt `python3` | Mit `python3` erstellen; nach der Aktivierung funktioniert `python` |
| Installation scheitert beim Bauen eines Pakets | Python-Version oder Build-Werkzeuge | Erste Fehlerzeile und die Anforderungen des Pakets lesen |

Wenn du ein KI-Tool um Hilfe bittest, gib ihm den genauen Fehler und die Ausgabe von `python --version`. Entferne vorher Schlüssel und persönliche Pfade.

## Bevor du ein Skript ausführst, das dir jemand gegeben hat

Egal ob es von Kollegen, aus einem Tutorial oder von einem Assistenten kommt: Behandle ein neues Skript in dieser Reihenfolge.

Erstens: Lies die Importzeilen oben. Alles, was nicht zur Standardbibliothek gehört, muss installiert werden, also erkennst du daran, ob du überhaupt eine Umgebung brauchst. Beachte, dass der Name zum Installieren vom Namen beim Importieren abweichen kann. Nimm den Installationsnamen aus der Dokumentation der Bibliothek, nicht aus einer Vermutung.

Zweitens: Sieh dir jeden Paketnamen vor der Installation an. Ein vertippter oder erfundener Name existiert vielleicht nicht oder gehört jemandem, dem du nicht vertrauen willst. Eine virtuelle Umgebung schützt dich nicht vor einem schädlichen Paket.

Drittens: Erstelle die Umgebung, installiere nur, was das Skript braucht, und führe es auf einer Kopie deiner Daten aus. Wenn es funktioniert, speichere die Paketliste neben dem Code, mit einer kurzen Notiz zur verwendeten Python-Version. Die nächste Person, auch du selbst in sechs Monaten, muss dann nicht raten.

## Das Wichtigste in Kürze

- Ein Projekt, ein `.venv`-Ordner, angelegt vor der ersten Installation.
- Installiere mit `python -m pip`, damit du weißt, welcher Interpreter das Paket bekommt.
- Behalte `requirements.txt`; behandle `.venv` als Wegwerfartikel.
- Eine virtuelle Umgebung trennt Pakete, nicht Berechtigungen.
- Erzwinge keine Installationen in ein vom System verwaltetes Python.

## Zur Vertiefung

**Worauf die Isolation beruht.** Die Umgebung hat eine Datei `pyvenv.cfg`. Ihr Eintrag `include-system-site-packages` ist `false`, sofern du sie nicht mit `--system-site-packages` erstellt hast.

**Von Anfang an ein aktuelles pip.** `python3 -m venv --upgrade-deps .venv` aktualisiert pip beim Erstellen der Umgebung. Das braucht eine Netzwerkverbindung.

**Wie es weitergeht.** Ruft dein Skript ein gehostetes Modell auf, ergänze [Retry mit Backoff bei 429-Fehlern](@guide:rate-limit-429). Bevorzugst du ein Modell auf deinem eigenen Rechner, siehe [ein Modell offline ausführen](@guide:local-llm). Für Datenskripte probiere [eine unordentliche CSV bereinigen](@guide:clean-csv). Schreibt ein Assistent das Skript mit dir, beginne mit einer [sicheren ersten Sitzung mit Claude Code](@guide:claude-code).

## Häufige Fragen

### Brauche ich für jedes Skript eine neue virtuelle Umgebung?

Nein. Nutze eine pro Projekt. Mehrere Skripte, die dieselben Bibliotheken verwenden, können sich eine Umgebung teilen.

### Darf ich den Ordner .venv löschen?

Ja, wenn deine eigenen Dateien nicht darin liegen. Halte den Code außerhalb von `.venv` und führe eine Paketliste, dann kannst du sie jederzeit neu anlegen.

### Installiert ein venv eine andere Python-Version?

Nein. Es baut auf einem Python auf, das du schon hast. Für eine andere Version installierst du zuerst diesen Interpreter und erstellst dann die Umgebung damit.

### Macht eine virtuelle Umgebung ein unbekanntes Skript sicher?

Nein. Sie trennt nur Pakete. Das Skript und jedes installierte Paket laufen mit den Rechten deines Benutzerkontos.
