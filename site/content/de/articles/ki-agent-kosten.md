---
id: agent-cost
title: KI-Agenten-Kosten: Warum sie wachsen, wie man schätzt
description: Eine Formel und ein Python-Skript, die einen Agentenlauf nach Schrittzahl bepreisen: Claude-API-Preise vom 2026-12-06, mit und ohne Prompt Caching.
order: 202
category: agents-tools
tags: KI-Agent|API-Kosten|Prompt Caching
tagkeys: ai-agent|cost|prompt-caching
flow: Fixe Tokens zählen>Tokens pro Schritt zählen>Schrittzahl wählen>Mit und ohne Cache rechnen>Limits setzen
glance: Ursache=Verlauf wird bei jedem Schritt erneut gesendet|20 Schritte=595.000 Eingabe-Tokens (angenommen)|Erste Maßnahme=Schritte begrenzen
anchors: KI-Agent Kosten|Kosten eines KI-Agenten|Claude API Kostenrechner|Prompt Caching Ersparnis
sources: Claude API pricing|https://platform.claude.com/docs/en/about-claude/pricing;;Claude: prompt caching|https://platform.claude.com/docs/en/build-with-claude/prompt-caching;;Claude: tool use overview|https://platform.claude.com/docs/en/agents-and-tools/tool-use/overview;;Claude: token counting|https://platform.claude.com/docs/en/build-with-claude/token-counting
related: agents, caching, claude-api-errors-and-cost, context, tokens
level: Fortgeschrittene
value: Ein lauffähiges Kostenmodell nach Schrittzahl, eine Tabelle für drei Claude-Modelle mit und ohne Caching und nach Wirkung geordnete Hebel.
format: experiment
opening: number-from-a-source
date: 2026-12-09
publish_at: 2026-12-09T09:00
verified: 2026-12-06
code_test: run
approved: 2026-12-05 owner standing rule 2026-12-04: web articles publish when QA passes; translation reviewed by a separate AI agent (owner decision 2026-12-05 relayed by coordinating session: no native review)
---

Claude Sonnet 5.5 kostet 2 US-Dollar pro Million Eingabe-Tokens und 10 US-Dollar pro Million Ausgabe-Tokens ([Preisseite](https://platform.claude.com/docs/en/about-claude/pricing), geprüft am 2026-12-06). Das klingt günstig. Doch ein Agentenlauf mit 20 Schritten liest unter den Annahmen unten **595.000 Eingabe-Tokens** und kostet ohne Caching etwa **1,29 US-Dollar**, mit Caching etwa **0,29 US-Dollar**. Bei hundert Läufen am Tag beträgt der Unterschied rund 100 US-Dollar.

Das ist eine Rechnung aus offengelegten Annahmen, keine echte Abrechnung. Unten steht die Formel, damit du eigene Zahlen einsetzen kannst. Als schnelles Formular gibt es den [Kostenschätzer für Agenten](/de/apps/agent-cost-estimator/).

## Warum die Rechnung schneller wächst als die Schrittzahl

Die API merkt sich nichts für dich. Bei jedem Schritt sendet ein [Agent](@guide:agents) die Systemanweisungen, die Werkzeugdefinitionen und alle früheren Werkzeugaufrufe samt Ergebnissen erneut. Schritt 20 bezahlt alles aus den 19 davor.

`S` sei der feste Teil, `H` das, was jeder Schritt dem Verlauf hinzufügt, und `n` die Zahl der Schritte. Eingabe-Tokens insgesamt:

```text
n × S + H × n × (n − 1) / 2
```

Der zweite Term wächst quadratisch. Mit `S` = 6.000 und `H` = 2.500 lesen 5 Schritte 55.000 Tokens, 20 Schritte 595.000 und 40 Schritte 2.190.000. Verdoppelt man die Schritte von 20 auf 40, vervielfacht sich die Eingabe etwa um den Faktor 3,7.

## Die Annahmen

| Einstellung | Wert | Woher deine echte Zahl kommt |
| --- | --- | --- |
| System-Prompt und Werkzeuge | 6.000 Tokens | [Token-Zählung](https://platform.claude.com/docs/en/build-with-claude/token-counting) vor dem Senden |
| Werkzeugergebnis pro Schritt | 2.000 Tokens | Token-Zählung oder der Zuwachs der gesamten Eingabe zwischen zwei Schritten minus der vorherigen Ausgabe |
| Ausgabe pro Schritt | 500 Tokens | Das Feld `usage` |
| Cache | 5-Minuten-Writes, jeder Schritt innerhalb von 5 Minuten | Die Felder für Cache-Read und Cache-Write in `usage` |

Auch Werkzeugdefinitionen sind Eingabe-Tokens. Die Preisseite nennt außerdem einen System-Prompt zur Werkzeugnutzung, den die API hinzufügt, zum Beispiel 286 Tokens bei Sonnet 5.5 mit `auto`. Wir zählen ihn in die 6.000 hinein.

## Hier verwendete Preise

USD pro Million Tokens, laut [Preisseite von Anthropic](https://platform.claude.com/docs/en/about-claude/pricing) am 2026-12-06:

| Modell | Eingabe | 5-Minuten-Cache-Write | Cache-Read | Ausgabe |
| --- | --- | --- | --- | --- |
| Claude Haiku 5.5 (Prompts bis 100.000 Tokens) | 0,10 | 0,125 | 0,01 | 0,50 |
| Claude Sonnet 5.5 | 2 | 2,50 | 0,10 | 10 |
| Claude Opus 5.5 | 4 | 5 | 0,20 | 20 |

Cache-Lesezugriffe kosten bei Sonnet 5.5 und Opus 5.5 das 0,05-Fache des Eingabepreises und bei Haiku 5.5 das 0,1-Fache, wie die Preisseite angibt. Haiku 5.5 hat für Prompts über 100.000 Tokens eine höhere Preisstufe (0,50 USD Eingabe, 2,50 USD Ausgabe). Ein langer Agentenlauf kann sie leicht überschreiten.

## Rechne es durch

Speichere das Skript als `agent_cost.py`, passe `SYSTEM`, `PER_STEP`, `OUT` und die Schrittzahlen in der Schleife `(5, 20, 40)` an und starte `python3 agent_cost.py`.

```python
PRICES = {  # USD per 1M tokens: input, 5-minute cache write, cache read, output
    "Claude Haiku 5.5": (0.10, 0.125, 0.01, 0.50),
    "Claude Sonnet 5.5": (2.00, 2.50, 0.10, 10.00),
    "Claude Opus 5.5": (4.00, 5.00, 0.20, 20.00),
}

SYSTEM, PER_STEP, OUT = 6000, 2000, 500

def run(model, steps, system=SYSTEM, per_step=PER_STEP, out=OUT, cache=False):
    price_in, price_write, price_read, price_out = PRICES[model]
    total = tokens_in = 0
    history = 0
    for step in range(steps):
        prompt = system + history
        tokens_in += prompt
        if not cache:
            total += prompt * price_in
        else:
            new = prompt if step == 0 else per_step + out
            total += new * price_write + (prompt - new) * price_read
        total += out * price_out
        history += out + per_step
    return total / 1_000_000, tokens_in

for model in PRICES:
    for steps in (5, 20, 40):
        plain, tokens = run(model, steps)
        cached, _ = run(model, steps, cache=True)
        if model == "Claude Haiku 5.5" and SYSTEM + (steps - 1) * (PER_STEP + OUT) > 100_000:
            print(f"{model:18} {steps:2} steps: prompt passes 100k tokens, higher Haiku tier applies")
            continue
        print(f"{model:18} {steps:2} steps: {tokens:>9,} input tokens  no cache ${plain:.4f}  cache ${cached:.4f}")
```

Unsere Ausgabe, in USD pro Lauf:

| Modell | 5 Schritte | 20 Schritte | 40 Schritte |
| --- | --- | --- | --- |
| Haiku 5.5, ohne / mit Cache | 0,0067 / 0,0036 | 0,0645 / 0,0171 | über 100.000 Tokens, andere Stufe |
| Sonnet 5.5, ohne / mit Cache | 0,135 / 0,069 | 1,290 / 0,288 | 4,580 / 0,667 |
| Opus 5.5, ohne / mit Cache | 0,270 / 0,138 | 2,580 / 0,576 | 9,160 / 1,335 |

Bei Sonnet 5.5 und 40 Schritten ist Caching fast 7-mal günstiger, bei 5 Schritten nur etwa 2-mal, weil es wenig zurückzulesen gibt.

## Hebel, der Reihe nach

1. **Begrenze die Schritte.** Setze `max_steps` in deine Schleife. Das stoppt einen festgefahrenen Agenten.
2. **Schalte [Prompt Caching](@guide:caching) ein.** Halte den Anfang des Prompts unverändert: Ein Zeitstempel oben in den Anweisungen reicht, um den Cache zu brechen. Mindestlänge und Lebensdauer stehen in der [Dokumentation](https://platform.claude.com/docs/en/build-with-claude/prompt-caching).
3. **Kürze Werkzeugergebnisse.** Gib die 20 relevanten Zeilen zurück, nicht die ganze Datei. `H` steckt im quadratischen Term.
4. **Fasse alten Verlauf zusammen**, wenn sich das [Kontextfenster](@guide:context) füllt, und nimm in Kauf, dass der Cache danach neu geschrieben wird.
5. **Wähle das Modell passend zur Aufgabe.** Klassifikation oder Extraktion kann an ein günstigeres Modell gehen, sobald du die Qualität gemessen hast. Siehe Modellwahl.

Kurzer Check zu Hebel 3 mit der Formel: Werkzeugergebnisse bei 20 Schritten von 2.000 auf 500 Tokens zu kürzen senkt die Eingabe von 595.000 auf 310.000, also fast auf die Hälfte.

## Erst messen, dann vertrauen

Jede API-Antwort hat ein Feld `usage`. Protokolliere pro Lauf: Schritte, Eingabe-Tokens, Cache-Writes, Cache-Reads, Ausgabe-Tokens. Sind die Cache-Reads ab dem zweiten Schritt null, funktioniert das Caching nicht.

Vergleiche die Schätzung nach 20 bis 50 echten Läufen mit den Logs. Die Streuung zählt mehr als der Durchschnitt: Wenige Läufe mit 60 Schritten können den Großteil der Rechnung ausmachen.

## Zur Vertiefung

Das Modell lässt einiges weg: 1-Stunden-Cache-Writes kosten mehr, serverseitige Werkzeuge bringen Gebühren mit (die Preisseite nennt Websuche mit 10 US-Dollar pro 1.000 Suchen, plus Tokens), Wiederholungen nach Fehlern und [Thinking-Tokens](https://platform.claude.com/docs/en/build-with-claude/thinking). Diese sind bei den drei Modellen standardmäßig aktiv und werden als Ausgabe abgerechnet (die 500 Ausgabe-Tokens pro Schritt müssen sie enthalten). Übersteigt die Pause zwischen Schritten die Cache-Lebensdauer, bezahlst du das Schreiben erneut.

Zum Weiterlesen: [was Tokens sind](@guide:tokens), [ob du einen Agenten brauchst](@guide:agents) und der [Rechner für Prompt Caching](/de/apps/prompt-caching-calculator/).

## Häufige Fragen

### Kosten Agenten in einer Abo-App genauso?

Nein. Dieser Artikel bepreist die API mit Abrechnung pro Token. Abos haben eigene Limits und Regeln.

### Was zählt mehr, Eingabe oder Ausgabe?

Die Ausgabe kostet bei den Modellen oben pro Token 5-mal so viel, aber ein mehrstufiger Agent liest sehr viel. Im Sonnet-Lauf mit 20 Schritten ohne Cache entfallen 1,19 US-Dollar auf die Eingabe und 0,10 US-Dollar auf die Ausgabe.

### Verschlechtert Caching die Antworten?

Caching verwendet bereits verarbeiteten Prompt-Text wieder und ändert nicht, was du sendest. Deine Aufgabe ist, das Präfix identisch zu halten.

### Wie vermeide ich eine böse Überraschung auf der Rechnung?

Setze Schritt- und Token-Limits im Code, ein Ausgabenlimit in der API-Konsole und eine Warnung, wenn ein Lauf eine von dir gewählte Schwelle überschreitet.
