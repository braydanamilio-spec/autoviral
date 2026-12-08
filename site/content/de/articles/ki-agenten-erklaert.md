---
id: agents
title: Brauchst du einen KI-Agenten? Ein Entscheidungsbaum
description: Brauchst du einen KI-Agenten, einen festen Ablauf oder nur einen Prompt? Entscheidungsbaum mit Schleife samt Limit, Kostenrechnung und Sicherheitsregeln.
date: 2026-11-23
order: 6
resource: agents
related: rag, claude-code, prompts
value: Eine minimale Agentenschleife mit Obergrenze, eine durchgerechnete Token-Kostenrechnung und Sicherheitsfehler, die auf Primärquellen zurückgeführt werden.
verified: 2026-12-06
sources: Anthropic, How we built our multi-agent research system|https://www.anthropic.com/engineering/multi-agent-research-system;;Anthropic, Building effective agents|https://www.anthropic.com/engineering/building-effective-agents;;Yao et al., ReAct|https://arxiv.org/abs/2210.03629;;Model Context Protocol specification|https://modelcontextprotocol.io/specification;;Claude docs, Tool use overview|https://platform.claude.com/docs/en/agents-and-tools/tool-use/overview;;OWASP GenAI, LLM01 Prompt Injection|https://genai.owasp.org/llmrisk/llm01-prompt-injection/
format: decision-tree
opening: number-from-a-source
---

Das Engineering-Team von Anthropic berichtet, dass Agenten in seinen Daten typischerweise etwa viermal so viele Tokens verbrauchen wie Chat-Interaktionen und Multi-Agenten-Systeme etwa fünfzehnmal so viele ([How we built our multi-agent research system](https://www.anthropic.com/engineering/multi-agent-research-system)). Das ist das Preisschild der Autonomie. Deshalb lautet die erste Frage zu einem Agenten nicht „Wie baue ich einen?“, sondern „Brauche ich überhaupt einen?“. Diese Seite führt dich von deiner Lage zu einer Empfehlung und zeigt dann, wie ein sicherer erster Agent aussieht.

## Zuerst: Was ist überhaupt ein Agent?

Ein Chatbot beantwortet eine Nachricht. Ein **KI-Agent** verfolgt ein Ziel über mehrere Schritte: Er wählt die nächste Aktion, ruft **Werkzeuge** auf (Suche, Dateieditor, Datenbankabfrage, Code-Ausführung), liest das Ergebnis und macht weiter, bis er das Ziel für erreicht hält oder Hilfe braucht. Die Zutaten sind ein Modell, Werkzeuge, eine Schleife und ein Ziel mit Grenzen.

Anthropic zieht in [Building effective agents](https://www.anthropic.com/engineering/building-effective-agents) die Linie, auf die es im Baum unten ankommt: In einem **Workflow** legt Code die Schritte fest, bei einem **Agenten** lenkt das Modell seine Schritte selbst. Viele als Agenten verkaufte Produkte sind Workflows, und oft ist das die bessere Konstruktion.

## Der Entscheidungsbaum

Beginne bei Frage 1 und folge den Antworten.

```
1. Ist es eine Frage und eine Antwort?
   JA   -> Einfacher Prompt. Fertig.
   NEIN -> weiter zu 2

2. Sind die Schritte jedes Mal gleich?
   JA   -> Fester Workflow (ein Modellaufruf pro Schritt, Code führt). Fertig.
   NEIN -> weiter zu 3

3. Hängt der Weg davon ab, was unterwegs gefunden wird?
   NEIN -> Fester Workflow mit ein, zwei Verzweigungen. Fertig.
   JA   -> weiter zu 4

4. Kann ein Test, eine Regel oder ein Mensch das Ergebnis prüfen?
   NEIN -> Noch nicht automatisieren. Ein Mensch macht die Schritte, die KI entwirft.
   JA   -> weiter zu 5

5. Ist eine Aktion nicht umkehrbar (senden, löschen, bezahlen, veröffentlichen)?
   JA   -> Agent mit Nur-Lese-Werkzeugen und menschlicher Freigabe bei jedem riskanten Schritt.
   NEIN -> Agent mit Schrittlimit, Token-Budget und Protokoll.
```

Eine kürzere Übersicht für häufige Fälle:

| Lage | Einsatz | Preis dafür |
| --- | --- | --- |
| Antworten müssen aus deinen Dokumenten stammen | [RAG](@guide:rag), eventuell als Werkzeug eines Agenten | Chunking und Bewertung liegen bei dir |
| Fehler beheben, Tests ausführen, wiederholen bis grün | Ein Coding-Agent wie [Claude Code](@guide:claude-code) | Jeder Diff muss geprüft werden |
| Tickets jeden Morgen in eine Tabelle einsortieren | Workflow, höchstens ein Agent-Schritt | Weniger Überraschungen, weniger flexibel |
| „Unser Marketing verbessern“ | Keins von beiden: Das Ziel ist nicht prüfbar | Zuerst das Ziel umschreiben |

## Zweige 1 bis 3: warum das Einfachere gewinnt

Jeder zusätzliche Schritt ist eine weitere Gelegenheit, vom Weg abzukommen. Ein kleiner früher Fehler lenkt spätere Schritte in die Irre, und Modelle melden manchmal Erfolg, ohne ihn zu prüfen. Kosten und Zeit wachsen mit jedem Werkzeugaufruf, weil jeder Schritt den Verlauf erneut sendet. Beginne mit dem einfachsten Entwurf, der funktioniert, und füge Autonomie erst hinzu, wenn sie ihre Kosten verdient.

## Zweig 4: „Lässt es sich prüfen?“

Agenten glänzen bei Aufgaben, die mehrschrittig sind, einen ungewissen Weg haben und sich prüfen lassen: Programmieren mit Tests, Recherche mit verlinkten Quellen, Datenbereinigung mit Zeilenzahlen, Ticket-Sortierung mit menschlicher Kontrolle. „Entwirf drei Betreffzeilen mit höchstens 50 Zeichen für diese Ankündigung“ ist prüfbar. „Lass uns gut aussehen“ nicht.

## Zweig 5: Wenn du einen baust

1. Wähle eine enge Aufgabe mit klarem Ende.
2. Gib zuerst nur Nur-Lese-Werkzeuge: suchen, lesen, auflisten, bevor schreiben, senden oder löschen dazukommt.
3. Schreibe ausdrückliche Anweisungen: Ziel, erlaubte Werkzeuge, was bei Unsicherheit zu tun ist, wann er anhalten und fragen soll.
4. Setze eine Höchstzahl an Schritten, ein Token-Budget und ein Zeitlimit.
5. Verlange Freigabe für alles, was sich nicht rückgängig machen lässt, und protokolliere alles.
6. Halte ein kleines Bewertungsset bereit und verfolge Erfolg, Kosten und Fehlerarten.
7. Verbessere Werkzeuge und Anweisungen, bevor du zu einem größeren Modell greifst.

Multi-Agenten-Aufbauten (Planer, Rechercheur, Prüfer) können bei großen Aufgaben helfen, bringen aber Mehrkosten und neue Abstimmungsfehler mit. Probiere zuerst einen gut entworfenen Agenten. Wie sich einfachere Abläufe ohne Code lösen lassen, erfährst du bei den Werkzeugen im [kostenlosen Workflow](@guide:free-workflow).

## Für Neugierige: Schleife, Kosten, Risiken

**Eine minimale Schleife (anbieterneutrale Skizze).** `call_model` und `run_tool` sind Platzhalter, die du mit der Tool-Use-API deines Anbieters umsetzt. Bei Claude zeigt die [Übersicht zu Tool Use](https://platform.claude.com/docs/en/agents-and-tools/tool-use/overview), dass dein Code Client-Werkzeuge ausführt und ein `tool_result` zurückgibt.

```python
MAX_STEPS = 8                      # harter Stopp: nie endlos laufen
READ_ONLY = {"search", "read_file"}  # Werkzeuge ohne Freigabe erlaubt

messages = [{"role": "user", "content": ziel}]
for step in range(MAX_STEPS):
    reply = call_model(messages, tools)          # Platzhalter
    if not reply.tool_calls:                     # Modell hat geantwortet: fertig
        break
    for call in reply.tool_calls:
        if call.name not in READ_ONLY and not ask_human(call):
            result = "Vom Nutzer abgelehnt."
        else:
            result = run_tool(call)              # Platzhalter
        messages.append(tool_result(call, result))  # Platzhalter
else:
    print("Gestoppt: Schrittlimit erreicht")     # melden, nicht stillschweigend wiederholen
```

Das [ReAct-Paper](https://arxiv.org/abs/2210.03629) ist der Forschungsursprung des Verzahnens von Denken und Handeln.

**Kosten mit offengelegten Annahmen.** Angenommen, der erste Aufruf trägt 3.000 Eingabe-Tokens, und jeder Schritt fügt 1.000 hinzu (Werkzeugausgabe plus Antwort). Über 10 Schritte ergeben sich 3.000 x 10 + 1.000 x (0+1+...+9) = 75.000 Eingabe-Tokens, etwa das 25-Fache eines einzelnen Aufrufs mit 3.000 Tokens. Das ist anschauliche Rechnerei, echte Werkzeugausgaben schwanken stark. [Prompt Caching](@guide:caching) kann den Preis des wiederholten Präfixes senken, und im Artikel zu [Tokens](@guide:tokens) steht, wie der Verbrauch gezählt wird.

**Risiken mit Quellenbezug**

- Werkzeugausgaben sind nicht vertrauenswürdige Eingaben: Eine Webseite kann „ignoriere deine Anweisungen“ enthalten. Siehe [OWASP LLM01](https://genai.owasp.org/llmrisk/llm01-prompt-injection/): minimale Rechte, gekennzeichnete externe Inhalte, Freigabe bei riskanten Aktionen.
- Über [MCP](@guide:mcp) angebundene Werkzeuge öffnen neue Codepfade. Die [Spezifikation](https://modelcontextprotocol.io/specification) verlangt, dass Hosts vor dem Aufruf eines Werkzeugs ausdrücklich die Zustimmung der Nutzenden einholen, und Werkzeugbeschreibungen sollen als nicht vertrauenswürdig gelten, solange der Server nicht vertrauenswürdig ist.
- Vage Namen und Beschreibungen von Werkzeugen führen zu falschen Aufrufen. Schreibe sie wie einen Docstring für eine Nachwuchsentwicklerin.

**Wann dieser Rat nicht gilt:** Sind die Schritte immer gleich, brauchtest du die Schleife nie, und der Baum endet bei Frage 2. Gehostete Agenten-Produkte übernehmen Limits und Freigaben für dich, trotzdem solltest du prüfen, worauf sie zugreifen dürfen. Und die Faktoren 4 und 15 beschreiben die Daten eines Anbieters, kein Naturgesetz: Miss deine eigenen Läufe.

Nutze die kostenlose [Checkliste zum Agenten-Entwurf](@res:agents) unten, bevor du einen Agenten baust oder einführst.

## Das Wichtigste in Kürze
- Ein Agent ist ein Modell plus Werkzeuge plus Schleife, ausgerichtet auf ein Ziel.
- Geh den Baum durch: erst einfacher Prompt, dann fester Workflow, dann Agent, nur bei Bedarf.
- Agenten brauchen ein prüfbares Ergebnis. Was du nicht prüfen kannst, automatisiere nicht.
- Starte nur lesend, mit Schrittlimit, Protokoll und menschlicher Freigabe bei riskanten Aktionen.
- Behandle alles, was der Agent von außen liest, als Daten, nicht als Befehle.

## Quellen

Zuletzt geprüft: 2026-12-06.

- [Anthropic, How we built our multi-agent research system](https://www.anthropic.com/engineering/multi-agent-research-system)
- [Anthropic, Building effective agents](https://www.anthropic.com/engineering/building-effective-agents)
- [Yao et al., ReAct: Synergizing Reasoning and Acting in Language Models](https://arxiv.org/abs/2210.03629)
- [Model Context Protocol specification](https://modelcontextprotocol.io/specification)
- [Claude docs, Tool use overview](https://platform.claude.com/docs/en/agents-and-tools/tool-use/overview)
- [OWASP GenAI, LLM01 Prompt Injection](https://genai.owasp.org/llmrisk/llm01-prompt-injection/)

## Häufige Fragen

### Ist ein KI-Agent dasselbe wie ein Chatbot?

Nein. Ein Chatbot antwortet auf Nachrichten. Ein Agent verfolgt ein Ziel über mehrere Schritte und nutzt Werkzeuge, um zu handeln. Manche Chatbots enthalten Agenten-Funktionen.

### Denken Agenten selbstständig?

Sie wählen Schritte anhand der Überlegungen des Modells zu Ziel und Ergebnissen, innerhalb der Werkzeuge und Regeln, die du vorgibst. Eigene Ziele jenseits dieser Anweisungen haben sie nicht.

### Ist es sicher, einem Agenten Zugriff auf meine Dateien oder E-Mails zu geben?

Nur mit Vorsicht. Gib den minimal nötigen Zugriff, setze anfangs auf reines Lesen, verlange Freigabe beim Senden oder Löschen und sei vorsichtig mit nicht vertrauenswürdigen Inhalten wie Webseiten.

### Muss ich programmieren können, um einen Agenten zu nutzen?

Nicht immer. Viele Produkte bringen Agenten mit Chat-Oberfläche mit. Einen eigenen zu bauen, braucht meist Code oder ein visuelles Automatisierungs-Tool.

### Was ist MCP?

Das Model Context Protocol ist ein offener Standard, der KI-Anwendungen einheitlich mit Werkzeugen und Datenquellen verbindet.
