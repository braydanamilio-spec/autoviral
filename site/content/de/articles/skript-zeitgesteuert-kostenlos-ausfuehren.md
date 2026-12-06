---
id: schedule-scripts
title: Skript kostenlos zeitgesteuert ausführen: ein Runbook
seo_title: Skript kostenlos zeitgesteuert ausführen: Runbook
description: Skript mit cron, launchd, Aufgabenplanung oder GitHub Actions planen, Logs und Heartbeat ergänzen und per Runbook handeln, wenn ein Job still ausfällt.
order: 232
category: workflows
tags: Cronjob|Aufgabenplanung|Skripting
tagkeys: cron|task-scheduling|scripting
flow: Von Hand starten>Mit Log und Sperre umhüllen>Scheduler wählen>Sofort testen>Heartbeat beobachten
glance: Kosten=Kostenlos auf dem eigenen Rechner|Hauptrisiko=Stiller Ausfall|Zuerst prüfen=War der Rechner wach
anchors: Skript zeitgesteuert ausführen|Cronjob für Einsteiger|Python-Skript planen|launchd oder cron
sources: crontab(5) manual page|https://man7.org/linux/man-pages/man5/crontab.5.html;;Apple: scheduling timed jobs (archived)|https://developer.apple.com/library/archive/documentation/MacOSX/Conceptual/BPSystemStartup/Chapters/ScheduledJobs.html;;GitHub Docs: schedule event|https://docs.github.com/en/actions/reference/workflows-and-actions/events-that-trigger-workflows#schedule;;GitHub Docs: Actions billing|https://docs.github.com/en/billing/concepts/product-billing/github-actions
related: automation, api-key-safety, ai-crawlers, rate-limit-429, git-for-ai-coding
level: Einsteiger
value: Ein lauffähiger Job-Wrapper nur mit der Standardbibliothek, mit Sperre, Log und Prüfung auf veraltete Erfolgsmeldungen, plus ein Runbook Symptom für Symptom für nicht gelaufene Jobs.
format: incident-runbook
opening: question
date: 2027-02-26
publish_at: 2027-02-26T09:00
verified: 2026-12-05
code_test: run
approved: 2026-12-05 owner standing rule 2026-12-04: web articles publish when QA passes; translation reviewed by a separate AI agent (owner decision 2026-12-05 relayed by coordinating session: no native review)
---

Wie lässt du jeden Morgen ein Skript laufen, ohne für einen Server zu bezahlen? Nimm den Scheduler, den dein System schon hat: **cron** unter Linux, **launchd** auf dem Mac, die **Aufgabenplanung** (Task Scheduler) unter Windows. Ist dein Rechner oft ausgeschaltet, lohnt als kostenlose Alternative ein Blick auf einen zeitgesteuerten Workflow in GitHub Actions. In jedem Fall gilt: Rufe das Skript mit vollem Pfad auf, schreibe ein Log und halte den letzten Erfolg fest, damit du merkst, wenn es aufhört.

Den Python-Wrapper unten haben wir ausgeführt. Die Schnipsel für cron, launchd, Aufgabenplanung und GitHub Actions folgen der verlinkten Dokumentation und den Handbuchseiten, wir haben sie aber nicht als geplante Jobs laufen lassen. Teste also jeden auf deinem eigenen System.

Diese Seite ist ein Runbook. Zuerst richtest du den Job so ein, dass ein Ausfall sichtbar wird. Wenn dann etwas schiefgeht, arbeitest du dich vom Symptom zur Ursache vor.

## Wähle, wo der Job läuft

| Option | Gut für | Wichtigster Haken |
| --- | --- | --- |
| cron | Linux-Rechner, die an bleiben | Im Ruhezustand verpasste Läufe werden übersprungen |
| launchd | macOS | Eine Property-List-Datei ist umständlicher |
| Aufgabenplanung | Windows | Konto- und Anmeldeeinstellungen zählen |
| GitHub Actions | Jobs ohne lokale Dateien | Läufe können sich verspäten oder entfallen |

Liest der Job Dateien auf deinem Laptop, lass ihn auf dem Laptop. Ruft er nur öffentliche Webdienste auf, kann ein gehosteter Runner funktionieren. Für Abläufe, die Apps ohne Code verbinden, lies erst, wie KI-Automatisierung funktioniert, bevor du überhaupt ein Skript schreibst. Der [Planer für die erste Automatisierung](@res:automation) hilft dir, Auslöser, Schritte und den Plan für den Fehlerfall aufzuschreiben.

## Vor dem Planen: Mach den Job sicher für den unbeaufsichtigten Betrieb

Ein Scheduler startet dein Skript, ohne dass jemand zusieht. Prüfe zuerst diese Punkte:

- Es läuft aus jedem Ordner, weil es Pfade von seinem eigenen Speicherort aus aufbaut.
- Es wartet nie auf Tastatureingaben.
- Es endet mit einem Exit-Code ungleich null, wenn es fehlschlägt.
- Es richtet keinen Schaden an, wenn es am selben Tag zweimal läuft.
- Es liest Geheimnisse von einem geschützten Ort, nicht von der Befehlszeile. Siehe [API-Schlüssel sicher speichern](@guide:api-key-safety).

Der Wrapper unten erledigt die Teile, die gern ausgelassen werden. Er setzt eine Sperre, damit sich zwei Kopien nicht überschneiden. Er schreibt ein Log mit Rotation, damit die Datei nicht ewig wächst. Er hält den letzten Erfolg fest und kann dir sagen, wenn dieser Eintrag zu alt ist. Speichere ihn als `job.py` und führe `python3 job.py` aus. Er nutzt nur die Standardbibliothek und braucht kein Netzwerk.

```python
import logging
import os
import tempfile
import time
from logging.handlers import RotatingFileHandler
from pathlib import Path


def make_logger(folder):
    log = logging.getLogger(str(folder))
    log.setLevel(logging.INFO)
    handler = RotatingFileHandler(folder / "job.log", maxBytes=200_000, backupCount=3, encoding="utf-8")
    handler.setFormatter(logging.Formatter("%(asctime)s %(levelname)s %(message)s"))
    log.addHandler(handler)
    return log


def run_job(task, folder, stale_lock_after=3600):
    """Return 0 on success, 1 on failure, 2 if another copy is running."""
    folder = Path(folder)
    log = make_logger(folder)
    lock = folder / "job.lock"
    if lock.exists() and time.time() - lock.stat().st_mtime > stale_lock_after:
        log.warning("removing old lock")
        lock.unlink(missing_ok=True)
    try:
        os.close(os.open(lock, os.O_CREAT | os.O_EXCL | os.O_WRONLY))
    except FileExistsError:
        log.warning("skipped: another run holds the lock")
        return 2
    try:
        log.info("start")
        log.info("done: %s", task())
        (folder / "last_success").write_text(str(time.time()))
        return 0
    except Exception:
        log.exception("failed")
        return 1
    finally:
        lock.unlink(missing_ok=True)
        for handler in list(log.handlers):
            handler.close()
            log.removeHandler(handler)


def is_stale(folder, max_age_hours, now=None):
    mark = Path(folder) / "last_success"
    try:
        last = float(mark.read_text())
    except (OSError, ValueError):
        return True
    now = time.time() if now is None else now
    return now - last > max_age_hours * 3600


def broken_task():
    raise RuntimeError("source file is missing")


with tempfile.TemporaryDirectory() as demo:
    print("before first run, stale:", is_stale(demo, 26))
    print("good run exit:", run_job(lambda: "3 files checked", demo))
    print("after success, stale:", is_stale(demo, 26))
    print("two days later, stale:", is_stale(demo, 26, now=time.time() + 48 * 3600))
    print("bad run exit:", run_job(broken_task, demo))
    (Path(demo) / "job.lock").write_text("")
    code = run_job(lambda: "never called", demo)
    print("overlap exit:", code)
    assert code == 2
    assert "source file is missing" in (Path(demo) / "job.log").read_text(encoding="utf-8")
```

Er gibt aus:

```text
before first run, stale: True
good run exit: 0
after success, stale: False
two days later, stale: True
bad run exit: 1
overlap exit: 2
```

Für den echten Einsatz ersetzt du den Demo-Block durch deine eigene Aufgabe. Nutze einen festen Ordner wie `Path(__file__).resolve().parent` und schließe mit `raise SystemExit(run_job(my_task, folder))` ab. Einen täglichen Job kannst du mit einer Grenze von 26 Stunden prüfen, das lässt etwas Spielraum. Die [Dokumentation zu RotatingFileHandler](https://docs.python.org/3/library/logging.handlers.html) erklärt die beiden Größeneinstellungen.

## cron unter Linux einrichten

Öffne deine Tabelle mit `crontab -e`. Jede Zeile hat fünf Zeitfelder und danach den Befehl: Minute, Stunde, Tag des Monats, Monat, Wochentag. Diese Zeile läuft jeden Tag um 06:17:

```text
17 6 * * * /usr/bin/python3 /home/you/jobs/job.py >> /home/you/jobs/cron.log 2>&1
```

Das [crontab-Handbuch](https://man7.org/linux/man-pages/man5/crontab.5.html) nennt Fallen, die man kennen sollte. Ein nicht maskiertes `%` im Befehl wird zu einem Zeilenumbruch, schreibe also `\%`. Die letzte Zeile muss mit einem Zeilenumbruch enden. Schränkst du sowohl den Tag des Monats als auch den Wochentag ein, läuft der Job, sobald eines von beiden passt. Außerdem setzt cron `SHELL` auf `/bin/sh`, nicht auf die Shell, in der du tippst. Verlass dich nicht auf den `PATH` deines Terminals: Nutze volle Pfade, die du mit `which python3` findest.

## launchd auf dem Mac einrichten

Apples [archivierter Leitfaden zu zeitgesteuerten Jobs](https://developer.apple.com/library/archive/documentation/MacOSX/Conceptual/BPSystemStartup/Chapters/ScheduledJobs.html) bevorzugt launchd und nennt cron veraltet. Speichere Folgendes mit deinen eigenen Pfaden als `~/Library/LaunchAgents/local.daily-job.plist`:

```xml
<?xml version="1.0" encoding="UTF-8"?>
<plist version="1.0">
<dict>
  <key>Label</key><string>local.daily-job</string>
  <key>ProgramArguments</key>
  <array>
    <string>/usr/bin/python3</string>
    <string>/Users/you/jobs/job.py</string>
  </array>
  <key>StartCalendarInterval</key>
  <dict>
    <key>Hour</key><integer>6</integer>
    <key>Minute</key><integer>17</integer>
  </dict>
  <key>StandardErrorPath</key><string>/Users/you/jobs/launchd.err</string>
</dict>
</plist>
```

Lade den Job mit `launchctl bootstrap gui/$(id -u) ~/Library/LaunchAgents/local.daily-job.plist`. Starte ihn sofort mit `launchctl kickstart gui/$(id -u)/local.daily-job`. Untersuche ihn mit `launchctl print` und demselben Ziel. `launchctl bootout` mit diesem Ziel entfernt ihn.

macOS kann einen Hintergrundjob daran hindern, deine Ordner „Schreibtisch“, „Dokumente“ oder „Downloads“ zu lesen. Lege Skript und Dateien daher woanders ab, etwa in `~/jobs`.

Laut dem Handbuch zu `launchd.plist` unter macOS startet ein Kalender-Job, der im Ruhezustand verpasst wurde, beim Aufwachen des Mac. Ein Job mit `StartInterval` lässt diese Auslösung aus. Keiner von beiden läuft, während der Mac ausgeschaltet ist.

## Die Aufgabenplanung unter Windows einrichten

Aus der Eingabeaufforderung legt dies eine tägliche Aufgabe an:

```text
schtasks /create /tn DailyJob /tr "C:\Python\python.exe C:\jobs\job.py" /sc daily /st 06:17
schtasks /run /tn DailyJob
schtasks /query /tn DailyJob /v
```

Ersetze den Python-Pfad durch den, den `where python` anzeigt. Halte die Pfade beim ersten Versuch frei von Leerzeichen, so vermeidest du verschachtelte Anführungszeichen. Die Referenz zu `schtasks create` auf Microsoft Learn weist darauf hin, dass `schtasks` weder Dateipfade noch Kennwörter überprüft. Eine Aufgabe kann also angelegt werden und trotzdem nie funktionieren. Prüfe in der `/v`-Ausgabe den **Logon Mode** (Anmeldemodus): `Interactive only` (das setzt `/it`) bedeutet, dass die Aufgabe nur läuft, solange dieser Nutzer angemeldet ist. Öffne auf einem Laptop außerdem die App „Aufgabenplanung“ und prüfe bei der Aufgabe den Tab **Conditions** (Bedingungen; die Einstellung zum Netzbetrieb) und den Tab **Settings** (Einstellungen; Aufgabe nach einem verpassten Start ausführen). Sonst findet ein Lauf im Akkubetrieb oder Ruhezustand womöglich einfach nicht statt.

## GitHub Actions nutzen, wenn dein Rechner aus ist

Lege eine Workflow-Datei in `.github/workflows/` ab:

```yaml
name: daily-job
on:
  schedule:
    - cron: "17 6 * * *"
  workflow_dispatch:
jobs:
  run:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v7
      - run: python3 job.py
```

Die [Dokumentation zum schedule-Ereignis](https://docs.github.com/en/actions/reference/workflows-and-actions/events-that-trigger-workflows#schedule) sagt, dass Zeiten in UTC gelten, sofern du keine Zeitzone setzt, und dass das kürzeste Intervall fünf Minuten beträgt. Geplante Läufe nutzen nur den Standardbranch. Unter Last können sie sich verzögern, besonders zu Beginn einer Stunde, und manche können ganz entfallen. In einem öffentlichen Repository wird der Zeitplan nach 60 Tagen ohne Aktivität deaktiviert.

Zu den Kosten: Laut [GitHubs Abrechnungsseite](https://docs.github.com/en/billing/concepts/product-billing/github-actions) sind die Standard-Runner von GitHub für öffentliche Repositorys kostenlos. Private Repositorys im kostenlosen Tarif erhalten ein begrenztes monatliches Kontingent. Prüfe die Seite, bevor du dich darauf verlässt. Erwarte nicht, dass Dateien aus einem Lauf im nächsten noch da sind, speichere Ergebnisse also an einem dauerhaften Ort. Neu bei Repositorys? Beginne mit den [Git-Grundlagen](@guide:git-for-ai-coding).

## Runbook: Der Job ist nicht gelaufen

Geh in dieser Reihenfolge vor und höre bei der ersten Antwort auf.

1. **Starte ihn von Hand** mit exakt dem Befehl, den der Scheduler verwendet. Scheitert er hier, ist es ein Skriptproblem.
2. **Sieh in die Logs.** Gar keine neue Zeile bedeutet, dass das Skript nie gestartet ist. Eine Zeile „skipped“ bedeutet, dass die Sperre belegt war. Eine Zeile „failed“ bringt den Fehler mit. Ein „start“ ohne „done“ oder „failed“ bedeutet, dass er noch läuft, hängt oder abgebrochen wurde.
3. **Prüfe den Rechner.** War er zu dieser Zeit eingeschaltet und wach?
4. **Prüfe den Zeitplan.** Bestätige Zeitzone und die fünf Felder.
5. **Prüfe die Umgebung.** Vergleiche volle Pfade, Arbeitsordner, Benutzerkonto und Berechtigungen.
6. **Löse ihn sofort aus** mit dem Startbefehl des Schedulers und lies dann das Log erneut.

## Runbook: Er lief, tat aber das Falsche

| Symptom | Wahrscheinliche Ursache | Erste Maßnahme |
| --- | --- | --- |
| „command not found“ | Kurzer `PATH` im Scheduler | Volle Pfade verwenden |
| „file not found“ | Anderer Arbeitsordner | Pfade aus `__file__` aufbauen |
| Immer „skipped“ | Sperre eines abgebrochenen Laufs | Sicherstellen, dass nichts läuft, Sperre löschen |
| Läuft nur von Hand | Fehlende Variablen oder Rechte | Nutzer und Variablennamen loggen, niemals Werte |
| Webaufrufe scheitern gehäuft | Rate-Limit | [Retry mit Backoff](@guide:rate-limit-429) ergänzen |
| Doppelte Ausgabe | Zwei Scheduler führen denselben Job | Einen entfernen |

Löse nach jeder Korrektur einen Lauf aus und lies das Log. Schreibe eine Zeile dazu, was kaputt war und was du geändert hast.

## Zur Vertiefung

Die Heartbeat-Datei hilft nur, wenn etwas sie liest. Ein zweiter, einfacherer geplanter Job kann `is_stale` aufrufen und dich benachrichtigen. Liegen beide auf einem Rechner, stehen beide still, wenn er stillsteht. Bei allem Wichtigen gehört die Prüfung auf einen anderen Rechner oder Dienst.

Die Sperre ist hier bewusst einfach. Sie behandelt eine Sperre, die älter als eine Stunde ist, als verwaist. Erhöhe die Grenze also, wenn dein Job länger laufen kann. Außerdem könnten zwei Prozesse gleichzeitig versuchen, eine alte Sperre zu entfernen. Würde eine Überschneidung Daten beschädigen, nutze stattdessen eine Datenbanktransaktion oder eine Sperre des Betriebssystems.

Durch die Zeitumstellung kann eine Ortszeit zweimal oder gar nicht vorkommen. Wer abseits der Umstellungsstunden plant oder UTC verwendet, umgeht die Frage.

## Das Wichtigste in Kürze

- Starte das Skript zuerst von Hand mit exakt dem Befehl des Schedulers.
- Logge den Start, das Ergebnis und den letzten Erfolg.
- Geh davon aus, dass der Rechner schlafen kann, und entscheide, ob ein verpasster Lauf zählt.
- Prüfe jedes von einer KI geschriebene Skript, bevor du es unbeaufsichtigt lässt, mit dieser [Routine zur Codeprüfung](@guide:review-ai-code).

## Häufige Fragen

### Läuft ein Cronjob, wenn mein Rechner im Ruhezustand ist?

Das einfache cron überspringt ihn und wartet laut Apples Leitfaden auf den nächsten geplanten Zeitpunkt. Unter macOS läuft ein Kalender-Job von launchd nach dem Aufwachen. Keiner läuft, während der Rechner aus ist.

### Ist auf dem Mac cron oder launchd besser?

Apple empfiehlt launchd. cron eignet sich weiterhin für ein schnelles persönliches Experiment, aber launchd geht bei Kalender-Jobs besser mit dem Ruhezustand um.

### Kann ich ein Python-Skript kostenlos ohne Server planen?

Ja. Nutze den Scheduler deines eigenen Rechners oder einen zeitgesteuerten Workflow in GitHub Actions innerhalb der oben beschriebenen Grenzen.

### Woran erkenne ich, dass ein geplanter Job still ausgefallen ist?

Halte den Zeitpunkt jedes Erfolgs fest und prüfe sein Alter von anderer Stelle aus. Ein leeres Fehlerpostfach beweist nicht, dass der Job gelaufen ist.
