---
id: review-ai-code
title: KI-Code prüfen, bevor du ihm vertraust: So geht's
description: KI-geschriebenen Code in fester Reihenfolge prüfen: Umfang, Tests, Abhängigkeiten, riskante Zeilen, eigener Lauf. Mit Python-Scanner für Diffs.
order: 221
category: workflows
tags: Code-Review|Programmieren|Testen
tagkeys: code-review|coding
flow: Umfang prüfen>Tests prüfen>Pakete prüfen>Zeilen lesen>Ausführen
glance: Zuerst lesen=Liste geänderter Dateien|Alarmzeichen=ein gelöschter Test|Beweis=du hast es ausgeführt
anchors: KI-generierten Code prüfen|wie man KI-Code reviewt|kann ich KI-Code vertrauen|Checkliste KI-Code-Review
sources: Google: Worauf man beim Code-Review achtet|https://google.github.io/eng-practices/review/reviewer/looking-for.html;;GitHub Docs: KI-generierten Code prüfen|https://docs.github.com/en/copilot/tutorials/review-ai-generated-code;;Claude Code: Best Practices|https://code.claude.com/docs/en/best-practices;;git-diff|https://git-scm.com/docs/git-diff
related: git-for-ai-coding, claude-code, chatgpt-vs-claude-coding, prompt-injection
level: Fortgeschrittene
value: Eine Prüfreihenfolge mit Abbruchbedingungen und ein Python-Scanner nur mit Standardbibliothek, der auf die zuerst zu lesenden Diff-Zeilen zeigt.
format: checklist
opening: situation
date: 2027-02-11
publish_at: 2027-02-11T09:00
verified: 2026-12-05
code_test: run
approved: 2026-12-05 owner standing rule 2026-12-04: web articles publish when QA passes; translation reviewed by a separate AI agent (owner decision 2026-12-05 relayed by coordinating session: no native review)
---

Dein KI-Werkzeug hat gerade mehrere Dateien geändert und meldet, dass alles funktioniert. Bevor du ihm glaubst, **prüfe fünf Dinge in dieser Reihenfolge: den Umfang der Änderung, die Tests, neue Abhängigkeiten, die riskanten Zeilen und das Verhalten, wenn du es selbst ausführst**. Brich ab und schick es zurück, sobald eines scheitert. Übernimm keinen Code, den du nicht erklären kannst.

Auf dieser Seite geht es darum, eine Änderung zu beurteilen. Das ist unabhängig davon, welches Werkzeug die Änderung geschrieben hat. Brauchst du zuerst einen Rückweg, richte einen [Git-Checkpoint](@guide:git-for-ai-coding) ein.

## Die Prüf-Checkliste

- Die geänderten Dateien passen zur Aufgabe, ohne unerklärte Extras.
- Kein Test wurde gelöscht, übersprungen oder abgeschwächt.
- Jede neue Abhängigkeit existiert, ist die gemeinte und wird gebraucht.
- Keine Geheimnisse, abgeschalteten Sicherheitsprüfungen oder stillschweigend verschluckten Fehler.
- Du kannst jede geänderte Zeile in eigenen Worten erklären.
- Du hast die Tests ausgeführt und die Funktion ausprobiert, auch mit einer schlechten Eingabe.

Die Reihenfolge ist Absicht. Die frühen Prüfungen gehen schnell und können eine Änderung ablehnen, bevor du Zeit ins genaue Lesen steckst.

## 1. Den Umfang prüfen

```bash
git status --short
git diff HEAD --stat
```

Nicht verfolgte Dateien listet `git status` auf, sie stehen aber nicht in `git diff`, wie das [git-diff-Handbuch](https://git-scm.com/docs/git-diff) nahelegt, da es nur Commits, die Staging-Area und verfolgte Dateien vergleicht. Führe `git add -N .` aus, um neue Dateien im Diff sichtbar zu machen, und `git reset -q`, wenn du fertig gelesen hast. Der Reset nimmt alles aus dem Staging und lässt deine Dateien in Ruhe. Lass ihn nicht aus: Solange eine neue Datei nur so markiert ist, löschen `git restore --staged --worktree` und `git reset --hard` sie, und `git stash` schlägt fehl. Hat das Werkzeug schon committet, nutze `git diff <checkpoint>..HEAD --stat`.

Frag bei jeder Datei: Warum musste sie geändert werden? Ein Bugfix, der auch die Konfiguration umschreibt, einen ganzen Ordner neu formatiert oder ein Build-Skript bearbeitet, verdient eine Nachfrage. Große gemischte Änderungen sind schwer zu prüfen. Bitte darum, die unzusammenhängenden Teile zu entfernen oder in getrennte Commits aufzuteilen.

## 2. Die Tests vor dem Code prüfen

Öffne zuerst die Teständerungen. [GitHubs Leitfaden zum Prüfen von KI-generiertem Code](https://docs.github.com/en/copilot/tutorials/review-ai-generated-code) warnt ausdrücklich vor Tests, die entfernt oder übersprungen werden, damit ein Build durchläuft. Achte auch auf einen erwarteten Wert, der an falsche Ausgaben angepasst wurde, und auf einen Mock, der genau das ersetzt, was getestet werden soll.

[Googles Leitfaden für Reviewer](https://google.github.io/eng-practices/review/reviewer/looking-for.html) fragt, ob Tests tatsächlich fehlschlagen würden, wenn der Code kaputtginge. Das kannst du direkt prüfen: Mach den Fix rückgängig, behalte den neuen Test und führe ihn aus. Ein Test, der weiterhin besteht, beweist nichts über den Fix.

Bestandene Tests zeigen nur, dass die getesteten Fälle bestehen. Hat dasselbe Werkzeug Code und Tests geschrieben, können beide dasselbe Missverständnis teilen. Ergänze mindestens einen eigenen Fall, aus der Anforderung abgeleitet und nicht aus dem Code.

## 3. Jede neue Abhängigkeit prüfen

Sieh dir `requirements.txt`, `pyproject.toml`, `package.json` oder ihre Entsprechungen und neue Importzeilen an. Generierter Code kann ein Paket oder eine Funktion nennen, die es nicht gibt. GitHubs Leitfaden nennt auch Slopsquatting, das er als theoretischen Angriff mit gefälschten oder bösartigen Paketen bezeichnet. Die Sorge ist, dass jemand ein Paket unter einem Namen veröffentlicht, den Modelle gern erfinden.

Finde das Paket vor der Installation in seinem offiziellen Verzeichnis. Prüfe die Schreibweise, den Quellcode-Link des Projekts, seine Pflege und seine Lizenz. Dass es existiert, reicht nicht, denn auch ein bösartiges Paket existiert. Frag, ob die Standardbibliothek oder ein bereits genutztes Paket genügen würde.

## 4. Scannen, dann die riskanten Zeilen lesen

Das folgende Skript liest ein Diff und zeigt auf Zeilen, die zuerst Aufmerksamkeit verdienen. Es nutzt nur die Standardbibliothek, läuft offline und führt deinen Code nicht aus.

```python
import re

RULES = [
    ("test-removed", "-", re.compile(r"^\s*(def test_|it\(|test\(|assert\b|expect\()")),
    ("test-skipped", "+", re.compile(r"pytest\.mark\.skip|unittest\.skip|\b(it|test|describe)\.skip\(")),
    ("error-swallowed", "+", re.compile(r"^\s*except\s*((Base)?Exception(\s+as\s+\w+)?\s*)?:|catch\s*(\([^)]*\))?\s*\{\s*\}")),
    ("tls-off", "+", re.compile(r"verify\s*=\s*False|rejectUnauthorized:\s*false")),
    ("shell-or-eval", "+", re.compile(r"shell\s*=\s*True|\beval\(|\bexec\(")),
    ("possible-secret", "+", re.compile(r"(?i)(api_?key|secret|token|password)\w*\s*[:=]\s*['\"][^'\"]{8,}['\"]")),
    ("new-import", "+", re.compile(r"^\s*(import\s+\w|from\s+[\w.]+\s+import\b)")),
]
DEPENDENCY_FILES = ("requirements.txt", "pyproject.toml", "package.json")

def scan(diff):
    """Return (rule, file, line_number) for each suspicious line of a unified diff."""
    found, path, old, new, in_hunk = [], "?", 0, 0, False
    for line in diff.splitlines():
        if line.startswith("diff --git "):
            path, in_hunk = line.split(" b/", 1)[-1], False
            if path.rsplit("/", 1)[-1] in DEPENDENCY_FILES:
                found.append(("dependency-file", path, 0))
            continue
        hunk = re.match(r"@@ -(\d+)(?:,\d+)? \+(\d+)", line)
        if hunk:
            old, new, in_hunk = int(hunk[1]), int(hunk[2]), True
            continue
        if not in_hunk or line.startswith("\\"):
            continue
        sign, text = line[:1], line[1:]
        number = old if sign == "-" else new
        for rule, wanted, pattern in RULES:
            if sign == wanted and pattern.search(text):
                found.append((rule, path, number))
        old += sign != "+"
        new += sign != "-"
    return found

SAMPLE = """diff --git a/pay.py b/pay.py
--- a/pay.py
+++ b/pay.py
@@ -1,3 +1,7 @@
 import json
+import fastpay_utils
+API_KEY = "demo-not-a-real-key"
 def send(url, body):
-    return post(url, body)
+    try:
+        return post(url, body, verify=False)
+    except Exception:
+        pass
diff --git a/test_pay.py b/test_pay.py
--- a/test_pay.py
+++ b/test_pay.py
@@ -1,3 +1,2 @@
-def test_rejects_negative_amount():
-    assert send_amount(-1) is False
+@pytest.mark.skip
 def test_ok():
diff --git a/requirements.txt b/requirements.txt
--- a/requirements.txt
+++ b/requirements.txt
@@ -1 +1,2 @@
 requests
+fastpay-utils
"""

def main(argv):
    if argv:
        with open(argv[0], encoding="utf-8", errors="replace") as handle:
            found = scan(handle.read())
    else:
        found = scan(SAMPLE)
        assert [f[0] for f in found] == ["new-import", "possible-secret", "tls-off",
                                          "error-swallowed", "test-removed", "test-removed",
                                          "test-skipped", "dependency-file"], found
        assert scan("") == []
    for rule, path, number in found:
        print(f"{rule:16} {path}:{number}")
    print(f"{len(found)} line(s) to read first")

if __name__ == "__main__":
    import sys
    main([a for a in sys.argv[1:] if not a.startswith("-")])
```

Speichere es als `diff_scan.py` und führe `python3 diff_scan.py` ohne Argumente aus, um das eingebaute Beispiel zu scannen:

```text
new-import       pay.py:2
possible-secret  pay.py:3
tls-off          pay.py:6
error-swallowed  pay.py:7
test-removed     test_pay.py:1
test-removed     test_pay.py:2
test-skipped     test_pay.py:1
dependency-file  requirements.txt:0
8 line(s) to read first
```

Führe es dann auf deiner eigenen Änderung aus und schreibe das Diff außerhalb des Projekts:

```bash
git add -N .
git diff HEAD > ../change.diff
git reset -q
python3 diff_scan.py ../change.diff
```

Bei entfernten Zeilen bezieht sich die Nummer auf die alte Datei, bei hinzugefügten auf die neue. Ein Eintrag `dependency-file` verwendet 0, weil er die ganze Datei markiert.

Das ist ein Mustervergleich, kein Sicherheitswerkzeug. Er übersieht Logikfehler, die meisten Geheimnisse und viele Sprachen, und er kann harmlose Zeilen markieren. Eine geänderte Assertion erscheint als `test-removed`, auch wenn die neue in Ordnung ist. **Ein leerer Bericht bedeutet nicht, dass der Code sicher ist.** Lösche die Diff-Datei danach, wenn sie private Daten enthalten kann.

### Lies, was der Scanner nicht beurteilen kann

Lies jetzt das ganze Diff. Frag bei jedem neuen Stück Logik:

- Was passiert bei leerer, fehlender, sehr großer oder feindseliger Eingabe?
- Wo erreicht Nutzereingabe eine Datenbankabfrage, einen Shell-Befehl, einen Dateipfad oder eine Webseite?
- Wer darf das aufrufen, und wo wird das geprüft?
- Was passiert, wenn der Netzwerkaufruf oder das Schreiben der Datei mittendrin scheitert?
- Gibt es das schon an anderer Stelle im Projekt?

Auch Komplexität ist ein Befund. Googles Leitfaden betrachtet Code, den Leser nicht schnell verstehen können, als zu komplex und warnt davor, für Bedürfnisse zu bauen, die du noch nicht hast. Bitte um die einfachere Version.

## 5. Selbst ausführen

Führe die Tests in deinem eigenen Terminal aus. Nutze dann die Funktion so, wie ein Nutzer es täte: den Normalfall, eine leere Eingabe, einen falschen Typ und eine wiederholte Aktion. Verwende Testdaten und Test-Zugangsdaten, niemals die aus der Produktion.

Eine Meldung „alle Tests bestehen“ ist eine Behauptung. Die Ausgabe auf deinem Bildschirm ist der Beleg. Hat das Projekt keine Tests, schreib die ausprobierten Schritte und ihre Ergebnisse auf, damit du sie nach der nächsten Änderung wiederholen kannst. Für Funktionen, die ein Modell aufrufen, helfen ein paar feste Beispiele, wie in [LLM-Evaluation für Einsteiger](@guide:llm-eval).

Unbekannten Code auszuführen birgt ein eigenes Risiko. Lies Installationsskripte und neue Shell-Befehle, bevor du etwas startest, und bevorzuge eine isolierte Umgebung ohne echte Geheimnisse.

## Wann du ablehnen statt reparieren solltest

Schick die Änderung zurück oder fang neu an, wenn du sie nicht erklären kannst, wenn sie viel mehr berührt als die Aufgabe, wenn Tests ohne Grund abgeschwächt wurden oder wenn das Reparieren länger dauern würde als das Neuschreiben. Nenne einen präzisen Grund: „Der Test für negative Beträge wurde entfernt, stelle ihn wieder her und repariere die Funktion.“

Passe den Aufwand an das Risiko an. Ein Wegwerfskript auf kopierten Daten braucht eine leichtere Prüfung. Login, Zahlungen, Berechtigungen, Datenlöschung und Migrationen brauchen jemanden, der diesen Bereich kennt. Bist du das nicht, sag es und bitte um so jemanden.

## Zur Vertiefung: ein zweiter Reviewer

Ein frischer Reviewer hilft, weil er der Argumentation nicht gefolgt ist, die den Code erzeugt hat. Die [Claude Code Best Practices](https://code.claude.com/docs/en/best-practices) beschreiben das Prüfen eines Diffs in einem frischen Subagenten und warnen auch, dass ein Reviewer, der Probleme finden soll, meist auch etwas findet. Bitte ihn, nur Lücken zu melden, die die Korrektheit betreffen, und prüfe jeden Befund selbst.

Ein Modell als Reviewer kann sich selbstsicher irren, aus den Gründen in [KI-Halluzinationen](@guide:hallucination). Er ist ein zusätzliches Augenpaar, er trägt keine Verantwortung. Auch Kommentare oder Dokumente im Code können versuchen, ihn zu steuern, wie in [Prompt Injection](@guide:prompt-injection) beschrieben.

Um zwischen Assistenten zu wählen, führe [denselben Programmiertest](@guide:chatgpt-vs-claude-coding) an deiner eigenen Aufgabe aus. Für Sitzungsgewohnheiten rund um Planen und Lesen von Änderungen halte den [Claude-Code-Spickzettel](@res:claude-code) bereit, und sieh dir das [Projekt zur ersten Sitzung](@guide:claude-code) an, wenn dir der Terminal-Workflow neu ist.

## Häufige Fragen

### Kann ich KI-Code als Anfänger prüfen?

Du kannst Umfang, gelöschte Tests, neue Pakete und Verhalten prüfen. Bitte das Werkzeug, Zeilen zu erklären, und bestätige die Erklärung dann in der offiziellen Dokumentation. Bei Sicherheit oder Geld hole einen erfahrenen Reviewer.

### Reicht es, dass die Tests bestehen?

Nein. Tests decken nur die Fälle ab, die darin stehen. Lies, was sie behaupten, ergänze deinen eigenen Fall und probiere die Funktion von Hand aus.

### Soll die KI ihren eigenen Code prüfen?

Sie kann manche Fehler finden, besonders in einer frischen Sitzung. Behandle das Ergebnis als Vorschläge. Es ersetzt weder dein Lesen noch deinen Testlauf.

### Wie viel Code sollte ich auf einmal prüfen?

So wenig, dass du alles vollständig verstehst. Lässt deine Aufmerksamkeit nach, bitte um eine kleinere Änderung. Mehrere kleine Commits lassen sich leichter prüfen und rückgängig machen als ein großer.
