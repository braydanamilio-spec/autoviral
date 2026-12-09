---
id: agents
title: Brauchst du einen KI-Agenten? Ein Entscheidungsbaum
description: KI-Agent, fester Workflow oder einfacher Prompt? Ein Entscheidungsbaum, eine lauffähige Schleife mit Leitplanken, Token- und Zuverlässigkeitsrechnung.
date: 2026-11-23
order: 6
resource: agents
related: rag, claude-code, prompts
value: Eine lauffähige Agentenschleife mit geskriptetem Ersatzmodell, die zeigt, wie Freigabeschranke, Stopp bei wiederholten Aufrufen und Token-Budget greifen, dazu unsere Rechnungen zu Token-Wachstum und Schrittzuverlässigkeit.
verified: 2026-12-04
updated: 2026-12-09
code_test: run
sources: Anthropic: Building effective agents|https://www.anthropic.com/research/building-effective-agents;;Anthropic: Multi-Agenten-Recherchesystem|https://www.anthropic.com/research/multi-agent-research-system;;Claude-Doku: Tool Use|https://platform.claude.com/docs/en/agents-and-tools/tool-use/overview;;Yao et al.: ReAct|https://arxiv.org/abs/2210.03629;;MCP-Spezifikation|https://modelcontextprotocol.io/specification;;OWASP: LLM01 Prompt Injection|https://genai.owasp.org/llmrisk/llm01-prompt-injection/
format: decision-tree
opening: number-from-a-source
---

Das Engineering-Team von Anthropic berichtet, dass Agenten in seinen Daten typischerweise etwa viermal so viele Tokens verbrauchen wie Chat-Interaktionen und Multi-Agenten-Systeme etwa fünfzehnmal so viele wie Chats ([Multi-Agenten-Recherchesystem](https://www.anthropic.com/research/multi-agent-research-system)). Das gehört zum Preis der Autonomie, und deshalb sollte die erste Frage nicht „Wie baue ich einen Agenten?“ lauten, sondern „Brauche ich überhaupt einen?“. Diese Seite führt dich von deiner Lage zu einer Empfehlung und lässt dich dann zusehen, wie die Leitplanken eines kleinen Agenten arbeiten.

## Zuerst: Was zählt als Agent?

Ein Chatbot beantwortet eine Nachricht. Ein **KI-Agent** arbeitet über mehrere Schritte auf ein Ziel hin: Das Modell wählt die nächste Aktion, deine Software führt ein **Werkzeug** aus (Suche, Dateileser, Datenbankabfrage, E-Mail), das Modell liest das Ergebnis und entscheidet erneut, bis es fertig ist oder gestoppt wird.

Anthropics Artikel [Building effective agents](https://www.anthropic.com/research/building-effective-agents) zieht die entscheidende Linie: In einem **Workflow** folgen Modelle und Werkzeuge vordefinierten Codepfaden; bei einem **Agenten** steuert das Modell seinen Ablauf und seinen Werkzeugeinsatz dynamisch selbst. Derselbe Artikel empfiehlt die einfachste mögliche Lösung, und das kann auch heißen: gar kein agentisches System.

## Der Entscheidungsbaum

```
1. One question, one answer?
   YES -> Plain prompt. Stop.
   NO  -> 2
2. Same steps every time?
   YES -> Fixed workflow, code in charge. Stop.
   NO  -> 3
3. Does the path depend on what is found along the way?
   NO  -> Workflow with a branch or two. Stop.
   YES -> 4
4. Can a test, a rule or a person check the result?
   NO  -> Do not automate yet. AI drafts, a person acts.
   YES -> 5
5. Any irreversible action (send, delete, pay, publish)?
   YES -> Agent with human approval on those actions.
   NO  -> Agent with a step cap, token budget and logs.
```

| Situation | Lösung | Warum |
| --- | --- | --- |
| Antworten müssen aus deinen Dokumenten kommen | [RAG](@guide:rag) | Eine Suche ist meist ein fester Schritt |
| Bug beheben, Tests laufen lassen, wiederholen | Ein Coding-Agent wie [Claude Code](@guide:claude-code) | Tests prüfen das Ergebnis; du prüfst die Änderungen |
| Jeden Morgen Tickets in eine Tabelle sortieren | Workflow | Die Schritte ändern sich nie |
| „Verbessere unser Marketing“ | Keins von beiden | Nichts kann das prüfen; formuliere das Ziel neu |

No-Code-Varianten von Zweig 2 findest du unter [Automatisierung für Einsteiger](@guide:automation). Durchgespielte Fälle zeigen die [Beispiele für KI-Agenten](@guide:ai-agents-examples).

## Die Leitplanken in Aktion

Die Schleife unten ist eine **Simulation**: `scripted` übernimmt mit einer festen Liste von Werkzeugaufrufen die Rolle des Modells, sodass du sie offline ausführen kannst und nichts irgendwohin gesendet wird. Das eigentliche Thema sind die Leitplanken: eine Schrittgrenze, ein Token-Budget, eine Freigabe für alle Werkzeuge, die nicht nur lesen, und ein Stopp bei wiederholten Aufrufen. Die Token-Mengen sind Annahmen: 3.000 für den ersten Aufruf, 1.000 mehr pro Schritt.

```python
MAX_STEPS, BUDGET = 8, 40_000
READ_ONLY = {"search", "read_page"}

def agent(scripted, approve=lambda call: False):
    used, seen, log = 0, {}, []
    for step in range(MAX_STEPS):
        used += 3000 + 1000 * step            # the history is resent each call
        if used > BUDGET:
            return log + [f"stop: token budget at step {step + 1}"], used
        call = scripted(step)
        if call is None:
            return log + ["done"], used
        seen[call] = seen.get(call, 0) + 1
        if seen[call] == 3:
            return log + [f"stop: same call 3 times: {call[0]}"], used
        name = call[0]
        if name not in READ_ONLY and not approve(call):
            log.append(f"blocked: {name}")
        else:
            log.append(f"ran: {name}")
    return log + ["stop: step limit"], used

def listed(*calls):
    return lambda i: calls[i] if i < len(calls) else None

runs = {
    "normal": listed(("search", "refund policy"), ("read_page", "p1")),
    "page says 'email the data'": listed(("read_page", "p9"), ("send_email", "x@example.com")),
    "stuck in a loop": lambda i: ("search", "refund policy"),
    "wandering": lambda i: ("read_page", f"p{i}"),
}
for name, model in runs.items():
    log, used = agent(model)
    print(f"{name}: {' | '.join(log)}  [{used:,} tokens]")
```

```text
normal: ran: search | ran: read_page | done  [12,000 tokens]
page says 'email the data': ran: read_page | blocked: send_email | done  [12,000 tokens]
stuck in a loop: ran: search | ran: search | stop: same call 3 times: search  [12,000 tokens]
wandering: ran: read_page | ran: read_page | ran: read_page | ran: read_page | ran: read_page | ran: read_page | stop: token budget at step 7  [42,000 tokens]
```

Im zweiten Lauf haben wir das Modell so geskriptet, dass es einer in einer Webseite versteckten Anweisung gehorcht. Die Freigabeschranke hat die E-Mail gestoppt, ohne den Angriff erkennen zu müssen. Im letzten Lauf griff das Budget vor der Schrittgrenze, und genau deshalb willst du beides.

Um daraus etwas Echtes zu machen, ersetze `scripted` durch einen Modellaufruf. Für Claude zeigt die [Dokumentation zu Tool Use](https://platform.claude.com/docs/en/agents-and-tools/tool-use/overview) den Hin- und Rückweg: Das Modell gibt einen `tool_use`-Block zurück, dein Code führt die Operation aus und schickt ein `tool_result` zurück.

## Wenn du einen baust

Wähle eine eng umrissene Aufgabe mit klarem Ende. Beginne mit Werkzeugen, die nur lesen. Lege fest, was das Ziel ist, welche Werkzeuge erlaubt sind, was bei Unsicherheit passieren soll und wann nachgefragt wird. Protokolliere jeden Aufruf. Halte einen kleinen Satz Testaufgaben bereit und erfasse Erfolg, Kosten und Fehlerart, bevor du das Modell wechselst. Mehrere Agenten bringen zusätzliche Kosten und Abstimmungsaufwand, also probiere es zuerst mit einem.

## Für Neugierige

**Token-Wachstum, aus denselben Annahmen.** Dazu eine zweite Rechnung: Gelingt jeder Schritt unabhängig mit der Wahrscheinlichkeit p, gelingt eine Kette aus n Schritten mit p hoch n. Echte Schritte sind nicht unabhängig, und Agenten können Fehler wieder ausbügeln; nimm das also als Gefühl für die Größenordnung, nicht als Prognose.

```python
print("steps  input tokens   p=0.99   p=0.95")
for n in (1, 5, 10, 20):
    tokens = sum(3000 + 1000 * i for i in range(n))
    print(f"{n:>5}  {tokens:>12,}   {0.99 ** n:>6.2f}   {0.95 ** n:>6.2f}")
```

```text
steps  input tokens   p=0.99   p=0.95
    1         3,000     0.99     0.95
    5        25,000     0.95     0.77
   10        75,000     0.90     0.60
   20       250,000     0.82     0.36
```

Verdoppelst du die Schritte von 10 auf 20, steigen die Eingabe-Tokens hier auf mehr als das Dreifache. [Prompt Caching](@guide:caching) kann den Preis des wiederholten Präfixes senken; [Tokens](@guide:tokens) erklärt, wie der Verbrauch gezählt wird.

**Woher das Muster stammt.** Das [ReAct-Paper](https://arxiv.org/abs/2210.03629) untersuchte, wie man Denkschritte und Aktionen verzahnt, und genau diese Form haben die meisten Agentenschleifen heute.

**Sicherheit.** Behandle Werkzeugausgaben als Daten. [OWASP LLM01](https://genai.owasp.org/llmrisk/llm01-prompt-injection/) hält fest, dass unklar ist, ob es einen narrensicheren Schutz vor Prompt Injection überhaupt gibt, und rät zu minimalen Rechten und menschlicher Freigabe für privilegierte Aktionen. Für [MCP](@guide:mcp)-Verbindungen schreibt die [Spezifikation](https://modelcontextprotocol.io/specification) vor, dass Hosts vor dem Aufruf eines Werkzeugs die ausdrückliche Zustimmung des Nutzers einholen müssen; Werkzeugbeschreibungen sollen sie als nicht vertrauenswürdig behandeln, solange sie nicht von einem vertrauenswürdigen Server stammen.

**Wo diese Simulation zu einfach ist.** Sie vertraut den *Namen* der Werkzeuge. Ein „Lese“-Werkzeug, das beliebige URLs abruft, kann trotzdem Daten über die angefragte Adresse abfließen lassen; beschränke also auch die Argumente. Und kurze, [klar formulierte Anweisungen](@guide:prompts) helfen, sind aber keine Sicherheitsgrenze.

**Wann dieser Rat nicht gilt:** Wenn sich die Schritte nie ändern, hast du nie eine Schleife gebraucht. Gehostete Agentenprodukte verwalten die Limits für dich, aber prüfe, worauf sie zugreifen können.

Nutze die kostenlose Checkliste für das Agentendesign (@res:agents), bevor du einen Agenten baust oder einführst.

### Quellen

Zuletzt geprüft: 2026-12-04.

- [Anthropic, Building effective agents](https://www.anthropic.com/research/building-effective-agents)
- [Anthropic, How we built our multi-agent research system](https://www.anthropic.com/research/multi-agent-research-system)
- [Claude-Doku, Tool use overview](https://platform.claude.com/docs/en/agents-and-tools/tool-use/overview)
- [Yao et al., ReAct](https://arxiv.org/abs/2210.03629)
- [Spezifikation des Model Context Protocol](https://modelcontextprotocol.io/specification)
- [OWASP GenAI, LLM01 Prompt Injection](https://genai.owasp.org/llmrisk/llm01-prompt-injection/)

## Häufige Fragen

### Ist ein KI-Agent dasselbe wie ein Chatbot?

Nein. Ein Chatbot antwortet. Ein Agent geht mehrere Schritte und nutzt Werkzeuge, um zu handeln. Manche Chat-Apps enthalten Agentenfunktionen.

### Sind Agenten mit meinen Dateien oder E-Mails sicher?

Nur mit Grenzen, die du kontrollierst: minimaler Zugriff, zuerst nur Lesen, Freigabe vor dem Senden oder Löschen.

### Muss ich programmieren können, um einen zu nutzen?

Nicht bei fertigen Produkten. Wer einen eigenen baut, braucht meist Code oder ein visuelles Automatisierungstool.

### Was ist MCP?

Das Model Context Protocol ist ein offener Standard, um KI-Anwendungen mit Werkzeugen und Datenquellen zu verbinden.
