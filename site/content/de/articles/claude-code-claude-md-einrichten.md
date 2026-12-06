---
id: claude-md-project-setup
title: CLAUDE.md in Claude Code einrichten: Praxis-Anleitung
description: Richte CLAUDE.md in Claude Code ein, damit deine Projektregeln in jeder Sitzung gelten: wohin die Datei gehört, was hineingehört und was du meidest.
date: 2027-01-11
publish_at: 2027-01-11T09:00
order: 120
category: agents-tools
tags: Claude Code|CLAUDE.md|Projekteinrichtung
tagkeys: claude-code|claude-md|project-setup
flow: /init ausführen>Entwurf kürzen>Regeln ergänzen>Dateien importieren>Regelmäßig prüfen
glance: Ideal für=Wiederkehrende Projektanweisungen|Ziel=Kurz und konkret|Merke=Es ist Kontext, keine Durchsetzung
anchors: CLAUDE.md|CLAUDE.md in Claude Code einrichten|CLAUDE.md Datei|Claude Code Projekteinrichtung
sources: How Claude remembers your project (Claude Code docs)|https://code.claude.com/docs/en/memory;;Claude Code overview|https://code.claude.com/docs/en/overview;;Model Context Protocol|https://modelcontextprotocol.io;;Building effective agents (Anthropic)|https://www.anthropic.com/research/building-effective-agents
related: claude-code, context, claude-code-vs-codex-copilot, mcp-server-tutorial, ai-agents-examples
level: Mittelstufe
verified: 2026-12-02
format: teardown
opening: number-from-a-source
value: Eine CLAUDE.md-Vorlage mit überprüfbaren Regeln, eine pfadbezogene Regeldatei und eine Entscheidungstabelle, was in CLAUDE.md und was in Regeln, Berechtigungen oder Hooks gehört, samt Test, dass die Datei wirklich befolgt wird.
approved: 2026-12-05 owner standing rule 2026-12-04: web articles publish when QA passes; translation reviewed by a separate AI agent (owner decision 2026-12-05 relayed by coordinating session: no native review)
---

Die Claude-Code-Dokumentation empfiehlt, jede CLAUDE.md unter etwa 200 Zeilen zu halten, weil längere Dateien mehr Kontext verbrauchen und die Befolgung der Anweisungen verschlechtern können ([Memory-Dokumentation](https://code.claude.com/docs/en/memory)). Die meisten Dateien, die diese Grenze reißen, scheitern nicht an einem großen Fehler. Sie scheitern an Dutzenden kleiner, vernünftig wirkender Zeilen.

Statt eines weiteren Überblicks ist das hier deshalb eine Zerlegung. Unten steht eine realistische Datei, als **Beispiel** gekennzeichnet (wir haben sie für diesen Artikel geschrieben; sie stammt aus keinem echten Projekt). Wir nehmen sie Zeile für Zeile auseinander und zeigen dann die reparierte Version. Wenn das Werkzeug neu für dich ist, beginne mit unserem [Claude-Code-Einstieg](@guide:claude-code) und der offiziellen [Übersicht](https://code.claude.com/docs/en/overview).

## Das Beispiel: Eine CLAUDE.md, die gut aussieht und es nicht ist

```markdown
# Meine App
Das ist eine Web-App. Sie nutzt TypeScript, React und ein Node-Backend.
Wir lieben sauberen Code. Schreib guten Code und sei vorsichtig.
Das Projekt hat diese Dateien: src/index.ts, src/app.tsx, src/api/users.ts, ... (40 weitere Zeilen)
Immer Tabs verwenden. Niemals Tabs verwenden. (siehe Styleguide)
Tests: npm test
Das DB-Passwort für Staging ist hunter2.
Bitte fass den generierten Ordner nicht an, das ist wirklich wichtig!!!
Zur Authentifizierung siehe den langen Aufsatz unten.
(180 Zeilen eingefügter Aufsatz zum Auth-Design)
```

Nichts davon ist böswillig. Jede Zeile wurde von jemandem mit gutem Grund ergänzt. Nun zur Zerlegung.

## Zeile für Zeile: Was falsch ist und warum

| Beispielzeile | Problem | Warum es schadet |
| --- | --- | --- |
| „Sie nutzt TypeScript, React und ein Node-Backend.“ | Claude kann das aus dem Code lesen | Kostet Kontext, liefert keine Information |
| „Schreib guten Code und sei vorsichtig.“ | Nicht überprüfbar | Niemand, auch Claude nicht, kann erkennen, ob es befolgt wurde |
| Eine Liste aller Dateien | Verdoppelt das Repository | Veraltet; laut Dokumentation entfernt das Trimmen von `/doctor` Verzeichnisstrukturen und anderen Inhalt, den Claude aus der Codebasis ableiten kann |
| „Immer Tabs verwenden. Niemals Tabs verwenden.“ | Widerspruch | Die Dokumentation warnt, dass Claude eines von beiden wählen kann |
| „Das DB-Passwort ist hunter2“ | Geheimnis in einer eingecheckten Datei | Es landet in der Versionskontrolle; nutze Umgebungsvariablen oder Berechtigungsregeln |
| „Bitte fass den generierten Ordner nicht an!!!“ | Eine harte Regel als Text | Die Dokumentation behandelt CLAUDE.md als Kontext, nicht als Durchsetzung |
| „(180 Zeilen Aufsatz)“ | Lange Erklärung direkt in der Datei | Treibt die Datei über die 200-Zeilen-Empfehlung; stattdessen verlinken oder importieren |

Zwei Fakten aus der Dokumentation erklären den größten Teil der Tabelle. Erstens ist CLAUDE.md **Kontext, keine erzwungene Konfiguration**; für Aktionen, die niemals passieren dürfen, verweist die Dokumentation auf Hooks und Berechtigungen. Zweitens funktioniert **konkret und knapp am besten**: Je präziser die Anweisung, desto zuverlässiger wird sie befolgt. Unsere Erklärung zum [Kontextfenster](@guide:context) zeigt, warum jede zusätzliche Zeile etwas kostet, und der [Token-Leitfaden](@guide:tokens) erklärt, warum diese Kosten in jeder Sitzung erneut anfallen.

### Danach: Die reparierte Datei

```markdown
# <Projektname>
<!-- Hinweis für Pflegende: HTML-Kommentare auf Blockebene werden vor dem Laden entfernt und kosten daher keinen Kontext -->

## Befehle
- Installieren: `<npm ci>`   Testen: `<npm test>`   Lint: `<npm run lint>`

## Regeln
- Führe Tests und Lint aus, bevor du eine Aufgabe als erledigt meldest.
- Bearbeite `<src/generated/>` nicht; erzeuge neu mit `<npm run codegen>`.
- Frage nach, bevor du eine neue Abhängigkeit hinzufügst.
- Nutze den Strict-Modus von TypeScript; API-Handler liegen in `src/api/`.

## Mehr Details
@docs/architecture.md
```

Jede verbliebene Zeile ist überprüfbar („Liefen die Tests?“), enthält etwas, das Claude nicht erraten kann, oder verweist auf eine längere Datei. Ersetze die Teile in spitzen Klammern und lösche jede Zeile, die du nicht verifizieren kannst.

Importe sind kein Freifahrtschein. Die Syntax `@path/to/file` lädt die importierte Datei zusammen mit der importierenden in den Kontext; wie die Dokumentation klarstellt, hilft das also der Ordnung, senkt aber nicht die Kontextkosten. Setze einen Pfad in Backticks, wenn du ihn nur erwähnen willst.

### Wohin jede reparierte Zeile gehört

Mehrere Zeilen im Beispiel standen eigentlich am falschen Ort. Diese Tabelle folgt der Memory-Dokumentation.

| Du willst ... | Nutze | Warum |
| --- | --- | --- |
| Befehle und Konventionen mit dem Team teilen | Projekt-`CLAUDE.md` (`./CLAUDE.md` oder `./.claude/CLAUDE.md`) | Wird in jeder Sitzung geladen, in Git versioniert |
| Persönliche Vorlieben für alle Projekte behalten | `~/.claude/CLAUDE.md` | Gilt überall |
| Persönliche Sandbox-URLs oder Testdaten behalten | `CLAUDE.local.md`, per gitignore ausgeschlossen | Privat, wird wie CLAUDE.md geladen |
| Unternehmensweite Standards setzen | Eine verwaltete Richtliniendatei | Wird von der IT eingerichtet |
| Regeln nur auf manche Dateien anwenden | `.claude/rules/*.md` mit einem Feld `paths` | Wird nur geladen, wenn Claude passende Dateien anfasst |
| Garantieren, dass etwas nie passiert | Berechtigungsregel oder Hook | Wird vom Client durchgesetzt, nicht vom Urteil des Modells |

Dateien aus deinem Arbeitsverzeichnis und den Verzeichnissen darüber werden beim Sitzungsstart geladen, Dateien in Unterverzeichnissen bei Bedarf. Sie werden zusammengeführt, statt sich gegenseitig zu überschreiben; eine übergeordnete Datei, deine Benutzerdatei und eine verschachtelte Datei können sich also unbemerkt widersprechen.

Eine pfadbezogene Regel, gespeichert als `.claude/rules/api.md`:

```markdown
---
paths:
  - "src/api/**/*.ts"
---
- Jeder Endpunkt validiert Eingaben und gibt die Standard-Fehlerstruktur zurück.
```

Und die Berechtigungsregel, die „bitte nicht anfassen!!!“ ersetzt. Sie blockiert das Lesen einer Datei mit Geheimnissen; prüfe vor dem Einsatz die aktuelle Syntax im Abschnitt zu Berechtigungen der offiziellen Dokumentation, erreichbar über die [Übersicht](https://code.claude.com/docs/en/overview).

```json
{ "permissions": { "deny": ["Read(./.env)"] } }
```

## Mach es mit deiner eigenen Datei

1. Öffne dein Projekt im Terminal und starte Claude Code.
2. Führe `/init` aus. Laut Dokumentation analysiert der Befehl die Codebasis und entwirft Befehle und Konventionen; existiert bereits eine CLAUDE.md, schlägt er Verbesserungen vor, statt sie zu überschreiben.
3. Wende die Zerlegungstabelle auf den Entwurf an: Offensichtliches streichen, Widersprüche auflösen, Geheimnisse entfernen.
4. Ergänze, was Claude nicht erraten kann: Gewohnheiten im Team, versteckte Fallen, absichtliche Eigenheiten.
5. Teste sie. Starte eine neue Sitzung und frage: „Welche Befehle kennst du für dieses Projekt?“ Gib dann eine Aufgabe, die eine Regel auslösen sollte, etwa den generierten Ordner zu bearbeiten, und beobachte, ob Claude ablehnt oder nachfragt. Wird eine Regel ignoriert, mach sie kürzer und konkreter, bevor du Nachdruck hinzufügst.
6. Checke die Datei ein; halte private Notizen in der lokalen Datei und trage diese in `.gitignore` ein.

Halte sie gesund: Wenn du Claude zweimal bei derselben Sache korrigierst, ergänze eine Zeile; lösche einmal im Monat Regeln, die nicht mehr gelten; öffne `/memory`, um die Memory-Einstellungen zu verwalten. CLAUDE.md ist außerdem etwas anderes als das automatische Gedächtnis (Auto Memory): CLAUDE.md ist, was du schreibst, Auto Memory ist, was Claude lernt. Kombiniere die Datei mit guten Prompt-Gewohnheiten aus [besseren Prompts](@guide:prompts) und dem [Leitfaden zum Prompt Engineering](@guide:prompt-engineering-guide).

## Für Neugierige: Agenten, AGENTS.md und Grenzen

Claude Code kann als Agent handeln, der Dateien liest, Befehle ausführt und angebundene Werkzeuge nutzt. Anthropics Artikel über [wirksame Agenten](https://www.anthropic.com/research/building-effective-agents) empfiehlt klare Anweisungen und sinnvolle Grenzen, und genau das liefert eine Projektnotizdatei. Wie du die Reichweite des Werkzeugs erweiterst, liest du beim [Model Context Protocol](https://modelcontextprotocol.io) und in unserem [MCP-Server-Tutorial](@guide:mcp-server-tutorial); kleine Agenten in der Praxis zeigen die [KI-Agenten-Beispiele](@guide:ai-agents-examples). Wenn dein Repository bereits eine `AGENTS.md` hat, kann Claude sie laut Dokumentation lesen, wenn keine CLAUDE.md existiert, und eine CLAUDE.md kann sie importieren, um doppelte Regeln zu vermeiden. Die Details hängen von deiner Version ab, prüfe also die Dokumentation.

**Wann das NICHT gilt.** Für ein einmaliges Skript oder einen Wegwerfordner ist eine Notizdatei übertrieben; nenne einfach die Aufgabe. Eine Notizdatei ersetzt niemals Tests, Code-Review oder Berechtigungen bei allem, was riskant ist.

Willst du beim Aufräumen eine Kurzreferenz? Lade unseren kostenlosen [Claude-Code-Spickzettel](@res:claude-code) herunter und halte Befehle und Einrichtungsschritte neben deinem Terminal bereit.

## Das Wichtigste auf einen Blick

- CLAUDE.md speichert Anweisungen, die Claude zu Beginn jeder Sitzung liest.
- Führe `/init` aus, um einen Entwurf zu erzeugen, dann kürze ihn und ergänze das nicht Offensichtliche.
- Halte die Datei kurz und konkret, mit dem Ziel von unter etwa 200 Zeilen.
- Sie lenkt das Verhalten, erzwingt es aber nicht; nutze Hooks oder Berechtigungen für harte Regeln.
- Nutze Benutzer-, Projekt- und lokale Dateien für verschiedene Geltungsbereiche und halte Geheimnisse heraus.
- Prüfe die Datei regelmäßig und entferne veraltete oder widersprüchliche Regeln.

## Häufige Fragen

### Was ist CLAUDE.md in Claude Code?

Eine Markdown-Datei mit Anweisungen, die Claude Code zu Beginn jeder Sitzung liest, damit du Projektregeln, Befehle und Konventionen nicht wiederholen musst. Es gibt sie auf Projekt-, Benutzer-, lokaler und Organisationsebene.

### Wo lege ich die CLAUDE.md-Datei ab?

Für eine gemeinsame Projektdatei nutzt du `./CLAUDE.md` oder `./.claude/CLAUDE.md` im Projektstamm und checkst sie ein. Für persönliche Vorlieben über alle Projekte hinweg nutzt du `~/.claude/CLAUDE.md`. Für private projektbezogene Notizen nutzt du eine lokale Datei und trägst sie in `.gitignore` ein.

### Wie lang sollte eine CLAUDE.md sein?

Die offizielle Dokumentation empfiehlt, unter etwa 200 Zeilen pro Datei zu bleiben, weil längere Dateien mehr Kontext verbrauchen und die Befolgung der Anweisungen verschlechtern können. Verschiebe selten benötigte Details in pfadbezogene Regeln oder verlinkte Dateien.

### Befolgt Claude die CLAUDE.md immer?

Das ist nicht garantiert. Die Datei wird als Kontext behandelt, nicht als erzwungene Konfiguration, daher funktionieren konkrete und knappe Anweisungen am besten. Für Aktionen, die niemals passieren dürfen, nutze Berechtigungen oder Hooks statt Text.

### Kann ich CLAUDE.md automatisch erzeugen?

Ja. Mit `/init` analysiert Claude deine Codebasis und entwirft eine Startdatei mit den gefundenen Befehlen und Konventionen. Prüfe und bearbeite diesen Entwurf, denn die ungeschriebenen Regeln deines Teams kann er nicht kennen.
