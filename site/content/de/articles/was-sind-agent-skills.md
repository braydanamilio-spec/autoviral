---
id: agent-skills
title: Was sind Agent Skills? So schreibst du deine erste SKILL.md
seo_title: Was sind Agent Skills? Die erste SKILL.md schreiben
description: Agent Skills sind Ordner mit Anweisungen, die ein KI-Agent nur bei Bedarf lädt. SKILL.md-Format, schwachen Entwurf reparieren, mit Python prüfen, testen.
order: 243
category: agents-tools
tags: Agent Skills|SKILL.md|KI-Agenten
tagkeys: agent-skills|skill-md|ai-agents
flow: Wiederholte Aufgabe erkennen>Beschreibung schreiben>Schritte schreiben>Datei prüfen>Auslösen testen
glance: Ein Skill ist=ein Ordner mit SKILL.md|Pflicht=name und description|Geladen=stufenweise, nur bei Bedarf
anchors: was sind Agent Skills|SKILL.md schreiben|Agent Skills Anleitung|Claude Skills
sources: Agent Skills specification|https://agentskills.io/specification;;Agent Skills overview (open format)|https://agentskills.io/home;;Claude: Agent Skills overview|https://platform.claude.com/docs/en/agents-and-tools/agent-skills/overview;;Claude: skill authoring best practices|https://platform.claude.com/docs/en/agents-and-tools/agent-skills/best-practices;;Claude Code: skills|https://code.claude.com/docs/en/skills
related: claude-md-project-setup, claude-code, mcp, prompt-injection
level: Fortgeschrittene
value: Eine zeilenweise Reparatur einer schwachen SKILL.md, ein lauffähiger Frontmatter-Prüfer nur mit der Standardbibliothek und eine Testtabelle, wann der Skill auslösen soll und wann nicht.
format: teardown
opening: definition-contrast
date: 2027-03-11
publish_at: 2027-03-11T09:00
verified: 2026-12-05
code_test: run
approved: 2026-12-05 owner standing rule 2026-12-04: web articles publish when QA passes; translation reviewed by a separate AI agent (owner decision 2026-12-05 relayed by coordinating session: no native review)
---

Ein Prompt sagt einem Modell, was **dieses Mal** zu tun ist. Ein Agent Skill ist eine gespeicherte Vorgehensweise, die der Agent **immer dann aufgreifen kann, wenn eine passende Aufgabe auftaucht**. Konkret ist ein Skill ein Ordner mit einer Datei namens `SKILL.md`: oben ein kurzer Name und eine Beschreibung, darunter Anweisungen in Markdown, dazu optional Skripte und Referenzdateien. Der Agent sieht zuerst Name und Beschreibung und öffnet den Rest nur, wenn die Aufgabe es verlangt.

Das Format wurde von Anthropic entwickelt und als [offener Standard](https://agentskills.io/home) veröffentlicht, den eine Reihe von Agentenprodukten unterstützt. Welche Funktionen unterstützt werden, ist unterschiedlich, prüfe also die Dokumentation deines Werkzeugs.

## Was in einem Skill steckt

Die [Spezifikation](https://agentskills.io/specification) verlangt nur `SKILL.md`. Die anderen Ordner sind Konventionen:

```text
weekly-report/
├── SKILL.md        Pflicht: Metadaten und Anweisungen
├── scripts/        optional: Code, den der Agent ausführen kann
├── references/     optional: Dokumente, die bei Bedarf gelesen werden
└── assets/         optional: Vorlagen und andere Dateien
```

Geladen wird in Stufen, was die Dokumentation „progressive disclosure“ nennt:

| Stufe | Was geladen wird | Wann |
| --- | --- | --- |
| Entdeckung | `name` und `description` | Beim Start, für jeden Skill |
| Aktivierung | Der Textkörper von `SKILL.md` | Wenn die Aufgabe passt |
| Ausführung | Referenzierte Dateien und Skripte | Nur bei Bedarf |

So bleibt das [Kontextfenster](@guide:context) frei, bis ein Skill relevant ist. Die Spezifikation empfiehlt, die Hauptdatei unter 500 Zeilen zu halten und Details in separate Dateien auszulagern.

## Skill, Projektdatei, MCP-Server oder Prompt?

| Du brauchst | Greif zu |
| --- | --- |
| Eine einmalige Anfrage | Einem normalen, [gut geschriebenen Prompt](@guide:prompts) |
| Fakten und Regeln, die für jede Sitzung gelten | Einer Projektdatei wie [CLAUDE.md](@guide:claude-md-project-setup) |
| Ein mehrstufiges Verfahren, das gelegentlich gebraucht wird | Einem Skill |
| Zugriff auf ein externes System oder Daten | Einem Werkzeug oder einem [MCP-Server](@guide:mcp) |
| Etwas, das jedes einzelne Mal passieren muss | Code oder einem Hook, nicht Formulierungen |

Die [Dokumentation zu Claude Code](https://code.claude.com/docs/en/skills) macht die zweite Zeile konkret: Erstelle einen Skill, wenn du immer wieder dasselbe Verfahren in den Chat einfügst oder wenn ein Abschnitt der CLAUDE.md von einem Fakt zu einem Verfahren gewachsen ist. Ein Skill und ein MCP-Server können zusammenarbeiten: Der Server liefert die Aktion, der Skill erklärt, wie dein Team sie nutzt.

## Analyse: ein schwacher Entwurf

Dies ist ein für den Artikel geschriebenes Beispiel, nicht die Datei eines echten Projekts.

```markdown
---
name: Weekly_Report
description: Helps with reports.
---
# Weekly report
Follow references/format.md.
```

**`name: Weekly_Report`** verletzt das Format. Ein Name hat höchstens 64 Zeichen, verwendet Kleinbuchstaben, Ziffern und Bindestriche, beginnt und endet nicht mit einem Bindestrich, hat keinen doppelten Bindestrich und muss mit dem Ordnernamen übereinstimmen. Die Plattform von Claude [reserviert außerdem die Wörter](https://platform.claude.com/docs/en/agents-and-tools/agent-skills/overview) „claude“ und „anthropic“.

**`description: Helps with reports.`** ist gültig, aber nutzlos. Diese Zeile vergleicht der Agent mit deiner Anfrage. Sie sollte sagen, was der Skill tut **und wann er zu verwenden ist**, mit Wörtern, die Menschen wirklich tippen würden. Sie darf bis zu 1024 Zeichen lang sein. Anthropics [Leitfaden zum Schreiben von Skills](https://platform.claude.com/docs/en/agents-and-tools/agent-skills/best-practices) rät, sie in der dritten Person zu formulieren.

**Der Textkörper** verweist nur woanders hin, und die referenzierte Datei existiert im Beispiel nicht. Wer die Datei liest, erfährt keine Schritte, keine Grenzen und keine Ausgabeform.

## Die reparierte Version

```markdown
---
name: weekly-report
description: Turns raw task notes into a short weekly status report. Use when the user asks for a weekly report, status update or summary of finished work.
---
# Weekly report

## Steps
1. Read the notes the user gives. Ask for them if there are none.
2. Group items into Done, Blocked and Next.
3. For each blocked item, name what is needed and from whom.

## Rules
- Never invent progress, dates or numbers. Ask when a status is unclear.
- Keep it under 200 words.
- Show the draft. Do not send it anywhere.

## Output
Three headings (Done, Blocked, Next), each a bullet list.
```

Was sich geändert hat und warum:

- Die Beschreibung nennt jetzt die Aufgabe und die Formulierungen, die den Skill auslösen sollen.
- Die Schritte sind geordnet und sagen, was bei fehlenden Eingaben zu tun ist.
- Die Regeln nennen Grenzen, auch das Verbot, etwas zu versenden.
- Die Ausgabe hat eine Form, die du prüfen kannst.

Der Leitfaden bittet dich außerdem, davon auszugehen, dass das Modell bereits fähig ist. Erkläre nicht, was ein Bericht ist. Schreib, was es nicht wissen kann: deine Überschriften, deine Grenzen, deine Ausnahmen.

## Die Datei mit Python prüfen

Speichere dies als `check_skill.py` und führe `python3 check_skill.py` aus. Es nutzt nur die Standardbibliothek. Es liest einzeilige Felder der Form `key: value`, ist also ein schneller Lint und kein YAML-Parser. Bei Buchstaben ist es außerdem strenger als die Spezifikation und akzeptiert nur a bis z.

```python
import re

SAMPLE = """---
name: Weekly_Report
description: Helps with reports.
---
# Weekly report
Follow references/format.md.
"""

FIXED = """---
name: weekly-report
description: Turns raw task notes into a short weekly status report. Use when the user asks for a weekly report, status update or summary of finished work.
---
# Weekly report
1. Group the notes into Done, Blocked and Next.
2. Never invent progress. Ask when a status is unclear.
"""


def check(text, folder):
    m = re.match(r"---\n(.*?)\n---\n(.*)\Z", text, re.S)
    if not m:
        return ["frontmatter must start on line 1 and be closed by ---"]
    meta = dict(line.split(":", 1) for line in m[1].splitlines() if ":" in line)
    name = meta.get("name", "").strip()
    desc = meta.get("description", "").strip()
    problems = []
    if not (len(name) <= 64 and re.fullmatch(r"[a-z0-9]+(-[a-z0-9]+)*", name)):
        problems.append("name: 1-64 of a-z, 0-9, single hyphens inside")
    if name != folder:
        problems.append("name must match the folder name")
    if not 1 <= len(desc) <= 1024:
        problems.append("description: 1-1024 characters")
    if "use when" not in desc.lower():
        problems.append("hint: say when to use it ('Use when ...')")
    if len(m[2].splitlines()) >= 500:
        problems.append("hint: keep SKILL.md under 500 lines")
    return problems


for label, text in (("draft", SAMPLE), ("fixed", FIXED)):
    print(label, check(text, "weekly-report") or "OK")

assert len(check(SAMPLE, "weekly-report")) == 3
assert check(FIXED, "weekly-report") == []
assert check("name: x", "x")
```

Die Ausgabe lautet:

```text
draft ['name: 1-64 of a-z, 0-9, single hyphens inside', 'name must match the folder name', "hint: say when to use it ('Use when ...')"]
fixed OK
```

Der Test auf „Use when“ ist unsere eigene Gewohnheitsprüfung, keine Regel des Formats. Für eine vollständigere Formatprüfung verweist die Spezifikation auf ihre Referenzbibliothek `skills-ref`.

## Wohin damit

In Claude Code sind die dokumentierten Orte `~/.claude/skills/<skill-name>/SKILL.md` für deine eigenen Projekte und `.claude/skills/<skill-name>/SKILL.md` innerhalb eines Repositorys, das du zum Teilen committen kannst. Du kannst den Agenten den Skill wählen lassen oder `/skill-name` tippen. Die Orte können sich ändern, und andere Produkte unterscheiden sich. Anthropics Übersicht weist auch darauf hin, dass eigene Skills nicht zwischen claude.ai, der API und Claude Code synchronisiert werden. Bist du neu mit dem Werkzeug, beginne mit der [Claude-Code-Anleitung für Anfänger](@guide:claude-code).

## Testen, ob er auslöst

Öffne eine neue Sitzung, damit dein früherer Chat nicht helfen kann, und probiere dann:

| Du tippst | Soll der Skill geladen werden? |
| --- | --- |
| "Write my weekly report from these notes" | Ja |
| "Summarize what I finished this week" | Ja |
| "Summarize this research paper" | Nein |
| "What is a status code?" | Nein |

Wird er nicht geladen, ergänze die Wörter, die du tatsächlich benutzt hast, in der Beschreibung und prüfe, ob die Datei an einem geladenen Ort liegt und das Frontmatter in Zeile 1 beginnt. Lädt er zu oft, grenze die Beschreibung ein. In Claude Code kann ein Skill mit Nebenwirkungen `disable-model-invocation: true` setzen, sodass nur du ihn starten kannst.

Das Auslösen ist nur die halbe Prüfung. Vergleiche die Ausgabe mit und ohne Skill bei denselben wenigen Eingaben. Die Methode aus [LLM-Evaluation für Einsteiger](@guide:llm-eval) funktioniert hier.

## Sicherheit, bevor du einen installierst

Ein Skill besteht aus Anweisungen und möglicherweise Code. Behandle die Installation wie die Installation von Software.

- Nutze Skills, die du selbst geschrieben hast oder die aus einer vertrauenswürdigen Quelle stammen.
- Lies jede Datei, Skripte eingeschlossen, auf Netzwerkaufrufe oder Dateizugriffe, die der Zweck nicht erklärt.
- Sei vorsichtig bei Skills, die Inhalte von außen holen, denn diese können [eingeschleuste Anweisungen](@guide:prompt-injection) tragen.
- Lege keine Passwörter oder Schlüssel in Skill-Dateien ab.
- Prüfe vorab genehmigte Werkzeuge sorgfältig; das Feld `allowed-tools` ist in der Spezifikation als experimentell markiert. In Claude Code kann ein Skill in einem Repository damit Werkzeuge ausführen, ohne dich zu fragen, prüfe also vor der Arbeit in fremden Repositorys.
- Achte auf Zeilen, die mit `!` gefolgt von einem Befehl beginnen, oder auf Codeblöcke, die mit drei Backticks und `!` geöffnet werden. Claude Code kann diese ausführen, bevor das Modell den Skill liest.

Die Gewohnheiten aus [KI-Code prüfen](@guide:review-ai-code) gelten auch für mitgelieferte Skripte. Eine einseitige Referenz zum Werkzeug selbst findest du im [Claude-Code-Spickzettel](@res:claude-code).

## Zur Vertiefung

**Schreib Testfälle früh.** Anthropic empfiehlt, die Aufgabe zuerst ohne Skill auszuführen, zu notieren, wo sie scheitert, einige Testszenarien zu bauen und dann nur so viel zu schreiben, dass diese Lücken geschlossen werden.

**Halte Referenzen nur eine Ebene tief.** Verlinke Hilfsdateien direkt aus `SKILL.md`. Ketten von Dateien, die auf Dateien zeigen, werden womöglich nur teilweise gelesen.

**Nutze Skripte für fehleranfällige Schritte.** Ein getestetes Skript verhält sich jedes Mal gleich, und nur seine Ausgabe muss in den Kontext. Sag klar, ob der Agent ein Skript ausführen oder nur lesen soll.

**Achte auf die Umgebung.** Ein Skript, das auf deinem Laptop läuft, kann anderswo scheitern. Laut der Übersicht haben Skills in der Claude API keinen Netzwerkzugriff und können zur Laufzeit keine Pakete installieren.

## Häufige Fragen

### Muss ich programmieren können, um einen Skill zu schreiben?

Nein. Ein Skill kann eine einzige Markdown-Datei sein. Skripte sind optional.

### Ist ein Skill dasselbe wie ein Agent?

Nein. Der [Agent](@guide:agents) ist das, was plant und handelt. Ein Skill ist Wissen und eine Abfolge von Schritten, die er laden kann.

### Wird ein Skill immer befolgt?

Nein. Er ist eine Anleitung für ein Modell, und der Agent kann ihn nicht laden oder nicht jede Zeile befolgen. Harte Grenzen setzt du mit Berechtigungen oder Code durch.

### Funktioniert mein Skill auch in anderen Werkzeugen?

Das grundlegende `SKILL.md`-Format ist gemeinsam, aber Zusatzfelder, Speicherorte und verfügbare Werkzeuge unterscheiden sich. Teste ihn in jedem Produkt, das du nutzen willst.
