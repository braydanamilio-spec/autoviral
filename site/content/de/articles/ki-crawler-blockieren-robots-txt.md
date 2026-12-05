---
id: ai-crawlers
title: KI-Crawler per robots.txt blocken, KI-Suche behalten
description: Welche KI-Bots trainieren, welche suchen, eine robots.txt zum Kopieren und ein Python-Check, weil die Standardbibliothek je nach Version anders antwortet.
order: 201
category: workflows
tags: robots.txt|KI-Crawler|SEO
tagkeys: robots-txt|ai-crawlers|seo
flow: Ziel festlegen>Bot-Namen nachschlagen>robots.txt schreiben>Check ausführen>Server-Logs lesen
glance: Training=GPTBot, ClaudeBot|Suche=OAI-SearchBot, Claude-SearchBot|Kein=Sicherheitsmechanismus
anchors: KI-Crawler blockieren|robots.txt für KI-Bots|GPTBot blockieren|was ist llms.txt
sources: OpenAI: Overview of crawlers|https://developers.openai.com/api/docs/bots;;Anthropic: web crawling and how to block it|https://support.claude.com/en/articles/8896518-does-anthropic-crawl-data-from-the-web-and-how-can-site-owners-block-the-crawler;;Google: common crawlers|https://developers.google.com/search/docs/crawling-indexing/google-common-crawlers;;Perplexity: crawlers|https://docs.perplexity.ai/guides/bots;;RFC 9309: Robots Exclusion Protocol|https://www.rfc-editor.org/rfc/rfc9309;;Python: urllib.robotparser|https://docs.python.org/3/library/urllib.robotparser.html;;Google: AI features and your website|https://developers.google.com/search/docs/appearance/ai-features;;The llms.txt proposal|https://llmstxt.org/
related: safety, mcp, tokens
level: Einsteiger
value: Eine robots.txt, die Trainings-Bots von Such-Bots trennt, ein lauffähiger Matcher nach RFC 9309 und ein gemessenes Ergebnis: Python 3.9.6 und 3.15.2 lesen dieselbe Datei unterschiedlich.
format: mini-project
opening: question
date: 2026-12-07
publish_at: 2026-12-07T09:00
verified: 2026-12-05
code_test: run
approved: 2026-12-05 owner standing rule 2026-12-04: web articles publish when QA passes; translation reviewed by a separate AI agent (owner decision 2026-12-05 relayed by coordinating session: no native review)
---

Wie hältst du deine Texte aus KI-Trainingsdaten heraus und wirst trotzdem zitiert, wenn jemand ChatGPT oder Claude fragt? Kurze Antwort: **Blockiere in der `robots.txt` die Trainings-Bots** (`GPTBot`, `ClaudeBot`, das Token `Google-Extended`) und **lass die Such-Bots in Ruhe** (`OAI-SearchBot`, `Claude-SearchBot`, `PerplexityBot`). Lege diese Datei ins Stammverzeichnis deiner Domain:

```text
# Training crawlers: blocked
User-agent: GPTBot
User-agent: ClaudeBot
User-agent: Google-Extended
Disallow: /

# Everyone else, including AI search bots
User-agent: *
Disallow: /private/

Sitemap: https://example.com/sitemap.xml
```

Passe `/private/` und die Sitemap-Adresse an. Wenn du lieber ein Formular nutzt: Es gibt unseren [Generator für robots.txt und llms.txt](/de/apps/llms-txt-robots-generator/).

## Was die einzelnen Bots tun

Die Tabelle fasst die Dokumentation der jeweiligen Firma zusammen, gelesen am 5. Dezember 2026. Namen und Richtlinien ändern sich. Öffne also die Quelle, bevor du eine produktive Datei bearbeitest.

| Name in robots.txt | Firma | Dokumentierter Zweck | Hinweis |
| --- | --- | --- | --- |
| `GPTBot` | [OpenAI](https://developers.openai.com/api/docs/bots) | Inhalte, die zum Training verwendet werden können | Unabhängig vom Such-Bot einstellbar |
| `OAI-SearchBot` | OpenAI | Seiten in der ChatGPT-Suche anzeigen | Ein Opt-out entfernt dich aus Suchantworten; Navigationslinks können bleiben |
| `ChatGPT-User` | OpenAI | Abrufe, die ein Nutzer angefordert hat | robots.txt gilt hier möglicherweise nicht („may not apply“) |
| `ClaudeBot` | [Anthropic](https://support.claude.com/en/articles/8896518-does-anthropic-crawl-data-from-the-web-and-how-can-site-owners-block-the-crawler) | Inhalte, die zum Training beitragen können | `Crawl-delay` wird unterstützt |
| `Claude-SearchBot` | Anthropic | Suchergebnisse verbessern | Blockieren kann die Sichtbarkeit verringern |
| `Claude-User` | Anthropic | Seiten abrufen, um einem Nutzer zu antworten | Blockieren stoppt diesen Abruf |
| `Google-Extended` | [Google](https://developers.google.com/search/docs/crawling-indexing/google-common-crawlers) | Training künftiger Gemini-Modelle und [Grounding in Gemini-Produkten](https://developers.google.com/crawling/docs/google-extended); keine Auswirkung auf die Google-Suche | Kein eigener HTTP-User-Agent; Blockieren kann dich dort als Quelle entfernen |
| `PerplexityBot` | [Perplexity](https://docs.perplexity.ai/guides/bots) | Suchergebnisse von Perplexity | Laut Anbieter nicht zum Training von Foundation-Modellen genutzt |
| `Perplexity-User` | Perplexity | Abrufe, die ein Nutzer angefordert hat | Ignoriert robots.txt laut Anbieter im Allgemeinen |

Die Zeilen mit vom Nutzer ausgelösten Abrufen zeigen die Grenze: robots.txt garantiert nicht, dass nie eine Maschine eine Seite liest.

## Drei Dinge, die robots.txt nicht kann

- **Sie ist kein Schutz.** Laut [RFC 9309](https://www.rfc-editor.org/rfc/rfc9309) sind diese Regeln keine Form der Zugriffsberechtigung. Privates gehört hinter einen Login.
- **Sie entfernt keine Seiten aus Google.** Laut [Google](https://developers.google.com/search/docs/crawling-indexing/robots/intro) kann eine blockierte URL trotzdem indexiert werden, wenn andere darauf verlinken. Nutze dafür `noindex` oder ein Passwort.
- **Sie holt bereits gesammelte Daten nicht zurück.** Anthropic beschreibt das Blockieren von `ClaudeBot` als Signal, **künftiges** Material aus Trainingsdatensätzen auszuschließen.

## Die Falle bei der Reihenfolge

Nach RFC 9309 gewinnt die **längste passende Regel**, und wenn ein `Allow` und ein `Disallow` gleichwertig sind, soll `Allow` gelten. Viele nehmen an, dass die erste Zeile gewinnt.

Wir haben eine Datei durch `urllib.robotparser` aus der [Python-Standardbibliothek](https://docs.python.org/3/library/urllib.robotparser.html) laufen lassen. Darin steht `Disallow: /private/` vor `Allow: /private/press/`:

| Python | Darf ein Such-Bot `/private/press/a` lesen? |
| --- | --- |
| 3.9.6 | Nein (die frühere Regel gewinnt) |
| 3.15.2 | Ja (längster Treffer) |

Getestet haben wir nur diese zwei Versionen, unter macOS. Praktisch heißt das: Vertraue keinem Prüfwerkzeug, solange du nicht weißt, wie es Regeln abgleicht. Damit beide Lesarten sicher sind, setze die enge `Allow`-Zeile **vor** das breite `Disallow`.

## Prüfe deine Datei in fünf Minuten

Das Skript unten nutzt nur die Standardbibliothek. Ersetze `ROBOTS` durch deine Datei und starte `python3 check_robots.py`. Die Spalte `rfc` ist unser kurzer, nach RFC 9309 geschriebener Matcher (reicht für `*` und `$`). Die Spalte `stdlib` ist das, was dein Python antwortet.

```python
import re
from urllib import robotparser

ROBOTS = """\
User-agent: GPTBot
Disallow: /

User-agent: OAI-SearchBot
User-agent: Claude-SearchBot
User-agent: *
Disallow: /private/
Allow: /private/press/
"""

def groups(text):
    out, agents, rules = [], [], []
    for line in text.splitlines():
        line = line.split("#")[0].strip()
        if ":" not in line:
            continue
        key, value = [x.strip() for x in line.split(":", 1)]
        key = key.lower()
        if key == "user-agent":
            if rules:
                out.append((agents, rules))
                agents, rules = [], []
            agents.append(value.lower())
        elif key in ("allow", "disallow"):
            rules.append((key, value))
    out.append((agents, rules))
    return out

def allowed(text, bot, path):
    g = groups(text)
    rules = [r for a, rs in g if bot.lower() in a for r in rs]
    if not any(bot.lower() in a for a, _ in g):
        rules = [r for a, rs in g if "*" in a for r in rs]
    best = (0, True)
    for kind, pattern in rules:
        if not pattern:
            continue
        regex = re.escape(pattern).replace(r"\*", ".*").replace(r"\$", "$")
        if re.match(regex, path):
            best = max(best, (len(pattern), kind == "allow"))
    return best[1]

def stdlib(text, bot, path):
    p = robotparser.RobotFileParser()
    p.parse(text.splitlines())
    return p.can_fetch(bot, "https://example.com" + path)

for bot in ["GPTBot", "OAI-SearchBot", "Claude-SearchBot", "ClaudeBot", "PerplexityBot"]:
    for path in ["/guide/", "/private/a", "/private/press/a"]:
        print(f"{bot:17} {path:17} rfc={allowed(ROBOTS, bot, path)!s:5} stdlib={stdlib(ROBOTS, bot, path)}")

```

Darauf solltest du bei der Beispieldatei achten (deine Werte hängen von deinen Regeln ab): `GPTBot` sollte für jeden Pfad `False` sein, und `OAI-SearchBot` sollte für `/guide/` `True` sein. Weichen die beiden Spalten ab, hängt deine Datei davon ab, wer sie liest. Dann sortiere die Zeilen um.

Ein häufiger Fehler: Hat ein Bot eine eigene Gruppe, nutzt er **nur** diese Gruppe und ergänzt die `*`-Regeln nicht. Im Beispiel oben ist `GPTBot` überall blockiert, also geht nichts verloren. Legst du eine Gruppe nur für `Crawl-delay` an, kopiere deine `Disallow`-Zeilen hinein.

## Brauchst du llms.txt?

[llms.txt](https://llmstxt.org/) ist ein **Vorschlag** vom September 2024: eine Markdown-Datei, meist im Stammverzeichnis, mit verpflichtender H1-Überschrift, danach optional eine Zusammenfassung und Linklisten. Sie blockiert nichts.

Für die Google-Suche sagt die [offizielle Dokumentation](https://developers.google.com/search/docs/appearance/ai-features), dass diese Dateien nicht verwendet werden und dem Ranking weder helfen noch schaden. Sieh sie als Extra für Werkzeuge, die sie lesen wollen, nicht als SEO-Trick.

## Zur Vertiefung

Öffne nach dem Deployment `https://example.com/robots.txt` (mit deiner Domain) und prüfe, ob der Server den richtigen Text liefert. Nach RFC 9309 sollen Crawler eine zwischengespeicherte Kopie nicht länger als 24 Stunden nutzen, außer die Datei ist nicht erreichbar. OpenAI merkt an, dass Änderungen für die Suche etwa 24 Stunden brauchen.

Lies dann deine Server-Logs. Ein User-Agent-String lässt sich fälschen. Filterst du an der Firewall, vergleiche daher mit den IP-Listen, die eine Firma veröffentlicht (OpenAI und Perplexity tun das). Anthropic weist darauf hin, dass IP-Sperren dein Opt-out möglicherweise nicht zuverlässig erhalten.

Zum Weiterlesen: [KI sicher nutzen](@guide:safety), [was Tokens sind](@guide:tokens), [was MCP ist](@guide:mcp), Datenschutz-Einstellungen für KI und [KI-Halluzinationen](@guide:hallucination).

→ [Brauchst du einen KI-Agenten? Ein Entscheidungsbaum](@guide:agents)

## Häufige Fragen

### Verliere ich ChatGPT-Traffic, wenn ich GPTBot blockiere?

OpenAI dokumentiert `GPTBot` und `OAI-SearchBot` als unabhängige Einstellungen. Den ersten zu blockieren und den zweiten zu erlauben ist eine gültige Konfiguration.

### Schadet das Blockieren von Google-Extended dem Google-Ranking?

Google beschreibt `Google-Extended` als Steuerungs-Token, getrennt vom `Googlebot`, der die Suche bedient. Blockiere `Googlebot` nicht, wenn du bei Google bleiben willst.

### Was, wenn ich jeden KI-Bot blockieren will?

Die Tabelle deckt nur OpenAI, Anthropic, Google und Perplexity ab. Setze diese Namen in eine Gruppe mit `Disallow: /`, dazu weitere, die du in deinen Logs findest. robots.txt kann nicht garantieren, dass jeder KI-Bot blockiert ist. Du verzichtest dabei auf Zitate in der KI-Suche, und vom Nutzer ausgelöste Abrufe können trotzdem stattfinden.

### Wie oft sollte ich die Datei prüfen?

Alle paar Monate. Firmen können neue Bot-Namen einführen, und ein nicht aufgeführter Name fällt in die `*`-Gruppe.
