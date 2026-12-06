---
id: function-calling
title: Function Calling (Tool Use) erklärt, mit Python
description: Das Modell führt deine Funktion nicht aus. Es fragt, dein Code führt sie aus und sendet das Ergebnis zurück. Lauffähige Werkzeugschleife mit Prüfungen.
order: 208
category: agents-tools
tags: Function Calling|Tool Use|KI-Agent
tagkeys: function-calling|tool-use|ai-agent
flow: Werkzeuge beschreiben>Modell bittet um Aufruf>Anfrage prüfen>Eigenen Code ausführen>Ergebnis zurückgeben
glance: Wer den Code ausführt=deine Anwendung|Verbindung zwischen Aufruf und Ergebnis=eine Aufruf-ID|Pflicht=Prüfungen und ein Rundenlimit
anchors: Function Calling erklärt|LLM Tool Use|wie Function Calling funktioniert|KI Funktion aufrufen
sources: Claude: tool use overview|https://platform.claude.com/docs/en/agents-and-tools/tool-use/overview;;Claude: define tools|https://platform.claude.com/docs/en/agents-and-tools/tool-use/define-tools;;Claude: handle tool calls|https://platform.claude.com/docs/en/agents-and-tools/tool-use/handle-tool-calls;;OpenAI: function calling|https://developers.openai.com/api/docs/guides/function-calling;;Gemini API: function calling|https://aistudio.google.com/docs/function-calling
related: agents, structured-output, mcp-config-errors, mcp, prompt-injection
level: Fortgeschrittene
value: Eine getestete Offline-Werkzeugschleife, die parallele Aufrufe, unbekannte Werkzeuge, fehlgeschlagene Abfragen und abgelehnte Schreibaktionen behandelt, plus eine Übersicht der Feldnamen in drei APIs.
format: explainer-deep
opening: definition-contrast
date: 2027-01-26
publish_at: 2027-01-26T09:00
verified: 2026-12-05
code_test: run
approved: 2026-12-05 owner standing rule 2026-12-04: web articles publish when QA passes; translation reviewed by a separate AI agent (owner decision 2026-12-05 relayed by coordinating session: no native review)
---

Function Calling, auch Tool Use genannt, lässt ein Sprachmodell dein Programm **bitten**, eine Funktion auszuführen. Das Modell darf sie nicht selbst ausführen. Du beschreibst die Funktionen, das Modell antwortet mit einem Namen und Argumenten, dein Code entscheidet, ob er ausführt, und du sendest das Ergebnis zurück, damit das Modell seine Antwort beenden kann.

Dieser Unterschied ist wichtig. Das Modell schlägt vor; deine Anwendung handelt, und deine Anwendung ist für das verantwortlich, was passiert.

## Der Hin- und Rückweg in einfachen Worten

Stell dir vor, eine Kundin fragt einen Support-Bot, wo Bestellung A100 ist. Das Modell hat deine Datenbank nie gesehen. Der Austausch läuft so:

1. Deine App sendet die Frage plus die Beschreibung eines Werkzeugs `get_order`.
2. Das Modell antwortet sinngemäß: „Rufe `get_order` mit `order_id` A100 auf.“
3. Dein Code schlägt die Bestellung nach.
4. Deine App sendet eine neue Anfrage mit den bisherigen Nachrichten und dem Ergebnis.
5. Das Modell schreibt die Antwort oder bittet um ein weiteres Werkzeug.

Die Schritte 2 bis 4 können sich wiederholen. Eine Schleife, die weiterläuft, bis das Modell nichts mehr anfragt, ist der Kern der meisten [KI-Agenten](@guide:agents).

Das ist etwas anderes als [strukturierte JSON-Ausgabe](@guide:structured-output). Strukturierte Ausgabe formt die **Antwort**, die du erhältst. Function Calling ist eine **Bitte um eine Aktion** mitten im Gespräch.

## Was eine Werkzeugdefinition enthält

Eine Definition hat drei Teile: einen Namen, eine Beschreibung und ein Schema für die Parameter. In der Claude API sind das `name`, `description` und `input_schema`, und die [Dokumentation](https://platform.claude.com/docs/en/agents-and-tools/tool-use/define-tools) nennt ausführliche Beschreibungen den mit Abstand wichtigsten Faktor für die Leistung eines Werkzeugs.

Eine schwache Beschreibung sagt: „Holt eine Bestellung.“ Eine nützliche sagt, was das Werkzeug zurückgibt, wann man es nutzt, wann nicht und wie jedes Argument aussieht. Zum Beispiel:

```text
get_order: Schlägt eine Bestellung anhand ihrer ID nach (ein Buchstabe, dann Ziffern).
Gibt Status und Zielstadt zurück. Nutze es, wenn der Nutzer nach einer
bestimmten Bestellung fragt. Kann nicht nach Kundennamen suchen und ändert nichts.
```

Verhaltensregeln für den ganzen Assistenten gehören in den System-Prompt, Regeln zu einer einzelnen Funktion in deren Beschreibung.

## Dieselbe Idee, drei Namensschemata

Diese Namen wurden am 2026-12-05 von offiziellen Seiten abgelesen. Prüfe die Seite, bevor du sie übernimmst.

| | [Claude API](https://platform.claude.com/docs/en/agents-and-tools/tool-use/handle-tool-calls) | [OpenAI Responses](https://developers.openai.com/api/docs/guides/function-calling) | [Gemini API](https://aistudio.google.com/docs/function-calling) |
| --- | --- | --- | --- |
| Modell fragt an | `tool_use`-Block | `function_call`-Item | `function_call`-Step |
| Argumente | `input`-Objekt | `arguments`, ein JSON-String zum Parsen | `arguments` |
| Aufruf-Kennung | `id` | `call_id` | `id` |
| Du antwortest | `tool_result` mit `tool_use_id` | `function_call_output` mit `call_id` | `function_result` mit `call_id` |

In der Claude API hat eine Antwort, die ein Client-Werkzeug verlangt, `stop_reason: "tool_use"`. Die Ergebnisse kommen in eine `user`-Nachricht, die unmittelbar auf die Assistant-Nachricht folgt, mit einem Ergebnis für jeden Aufruf und den Ergebnisblöcken vor jedem Text.

Claude bietet außerdem **Server-Werkzeuge** an, etwa die Websuche, die auf Anthropics Seite laufen. Dieser Artikel behandelt Werkzeuge, die in deinem Code laufen.

## Eine Werkzeugschleife zum Ausführen

Das Skript nutzt nur die Python-Standardbibliothek, ohne Schlüssel und ohne Netzwerk. Ein vorgeskripteter Platzhalter spielt das Modell und verwendet Blöcke im Claude-Stil. Er verlangt zwei Abfragen auf einmal, dann eine Stornierung, dann ein Werkzeug, das nicht existiert.

```python
import json

ORDERS = {"A100": {"status": "shipped", "city": "Da Nang"}}
sent = []

def get_order(order_id):
    if order_id not in ORDERS:
        raise LookupError("no order with id " + order_id)
    return ORDERS[order_id]

def cancel_order(order_id):
    sent.append(order_id)
    return {"cancelled": order_id}

# name: (function, required string arguments, changes data?)
TOOLS = {
    "get_order": (get_order, ("order_id",), False),
    "cancel_order": (cancel_order, ("order_id",), True),
}

def run_tool(call, approve):
    def result(content, error=False):
        return {"type": "tool_result", "tool_use_id": call["id"],
                "content": content, "is_error": error}
    if call["name"] not in TOOLS:
        return result("unknown tool: " + call["name"], True)
    function, required, writes = TOOLS[call["name"]]
    args = call["input"]
    if (not isinstance(args, dict) or set(args) != set(required)
            or not all(isinstance(args[k], str) for k in required)):
        return result("expected string arguments: " + ", ".join(required), True)
    if writes and not approve(call["name"], args):
        return result("the user did not approve this action", True)
    try:
        return result(json.dumps(function(**args)))
    except LookupError as error:
        return result(str(error), True)

def agent(model, question, approve, max_turns=5):
    messages = [{"role": "user", "content": question}]
    for _ in range(max_turns):
        reply = model(messages)
        messages.append({"role": "assistant", "content": reply["content"]})
        if reply["stop_reason"] != "tool_use":
            return reply["content"][0]["text"], messages
        results = [run_tool(block, approve)
                   for block in reply["content"] if block["type"] == "tool_use"]
        messages.append({"role": "user", "content": results})
    raise RuntimeError("too many tool turns")

def use(call_id, name, **args):
    return {"type": "tool_use", "id": call_id, "name": name, "input": args}

# A scripted stand-in for the model, so the run is offline and repeatable.
script = iter([
    {"stop_reason": "tool_use", "content": [use("t1", "get_order", order_id="A100"),
                                            use("t2", "get_order", order_id="Z999")]},
    {"stop_reason": "tool_use", "content": [use("t3", "cancel_order", order_id="A100")]},
    {"stop_reason": "tool_use", "content": [use("t4", "delete_everything")]},
    {"stop_reason": "end_turn", "content": [
        {"type": "text", "text": "A100 has shipped. I did not cancel it."}]},
])

answer, history = agent(lambda messages: next(script), "Where is A100? And Z999?",
                        approve=lambda name, args: False)
for message in history:
    if message["role"] == "user" and isinstance(message["content"], list):
        for item in message["content"]:
            print(item["tool_use_id"], "error" if item["is_error"] else "ok", item["content"])
print(answer)
assert sent == []
```

Speichere es als `tool_loop.py` und führe `python3 tool_loop.py` aus. Unser Lauf am 2026-12-05 gab aus:

```text
t1 ok {"status": "shipped", "city": "Da Nang"}
t2 error no order with id Z999
t3 error the user did not approve this action
t4 error unknown tool: delete_everything
A100 has shipped. I did not cancel it.
```

Lies die Ausgabe Zeile für Zeile:

- `t1` hat funktioniert, also gehen die Daten als normales Ergebnis zurück.
- `t2` ist fehlgeschlagen. Die Schleife stürzt nicht ab; sie gibt den Grund mit `is_error` zurück, sodass ein Modell sich korrigieren oder den Nutzer informieren kann.
- `t3` würde Daten ändern, und die Funktion `approve` hat Nein gesagt. Nichts wurde storniert, was das abschließende `assert` prüft.
- `t4` steht nicht auf der Liste. Nur registrierte Namen können laufen.

Damit werden die Schleife und ihre Schutzmechanismen getestet, nicht das Urteilsvermögen eines Modells. Um eine echte API zu nutzen, ersetze das `lambda` durch eine Funktion, die `messages` und deine Werkzeugdefinitionen sendet und `content` und `stop_reason` der Antwort zurückgibt. Das Beispiel liest den ersten Block als finalen Text und behandelt nur `LookupError`; echter Code sollte nach Textblöcken suchen, andere Stop-Gründe behandeln und die Fehler abfangen, die deine Funktionen tatsächlich auslösen können.

## Regeln, bevor es echte Daten anfassen darf

Das Schema sagt dem Modell, was es senden soll. Dein Code muss es trotzdem prüfen.

- **Namen per Allowlist.** Schlage die Funktion in einem Dictionary nach. Übergib niemals einen vom Modell gewählten String an `eval`, an `getattr` auf einem Modul oder an eine Shell.
- **Argumente validieren.** Prüfe Typen, Wertebereiche und Zugehörigkeit. Eine korrekt geformte Bestell-ID kann einem anderen Kunden gehören.
- **Identität aus der Sitzung, nicht vom Modell.** Die Nutzer-ID sollte aus deinem Login-System kommen, niemals aus einem Werkzeugargument.
- **Schreibaktionen absichern.** Löschen, Bezahlen und Senden brauchen eine menschliche Bestätigung oder eine feste Regel im Code.
- **Runden begrenzen.** Das Beispiel stoppt nach fünf. Ohne Grenze gibt eine verwirrte Schleife immer weiter Geld aus.
- **Ergebnisse klein halten.** Gib die Felder zurück, die das Modell braucht, nicht die ganze Datenbankzeile.

Werkzeugergebnisse enthalten oft Text von außen, etwa E-Mails oder Webseiten. Anthropics Empfehlung ist, solche Inhalte als nicht vertrauenswürdig zu behandeln, weil sie Anweisungen an das Modell enthalten können. Lies den Beitrag zur [Abwehr von Prompt Injection](@guide:prompt-injection), bevor du ein Werkzeug, das fremde Texte liest, mit einem Werkzeug verbindest, das handeln kann.

Eine druckbare Fassung der Entwurfsfragen findest du in der [Checkliste zum Agenten-Design](@res:agents).

## Wann du es nicht nutzen solltest

Wenn dein Programm schon weiß, welche Funktion aufzurufen ist, rufe sie auf. Ein fester Schritt wie „Bestellung holen, dann zusammenfassen“ braucht keine Entscheidung des Modells: Führe die Abfrage selbst aus und setze das Ergebnis in den Prompt. Das ist günstiger zu testen und hat weniger Fehlerquellen.

Tool Use lohnt sich, wenn die Wahl davon abhängt, was die Person geschrieben hat. Willst du dieselben Werkzeuge in mehreren KI-Anwendungen teilen, sieh dir [MCP](@guide:mcp) an, ein Protokoll, um sie bereitzustellen.

## Zur Vertiefung

**Definitionen kosten Tokens.** Namen, Beschreibungen und Schemas werden als Eingabe gesendet, ebenso die Aufruf- und Ergebnisblöcke. Lies dazu, [was Tokens sind](@guide:tokens), und nutze den [Kostenschätzer für Agenten](/de/apps/agent-cost-estimator/), um zu sehen, wie eine Schleife wächst, die den Verlauf erneut sendet.

**Zu viele Werkzeuge verschlechtern die Auswahl.** OpenAI empfiehlt als weiche Richtlinie, zu Beginn eines Turns weniger als 20 Funktionen verfügbar zu halten. Geminis Seite sagt, dass die Auswahlgenauigkeit sinkt, je mehr Kandidaten es gibt. Führe fast gleiche Werkzeuge zusammen und lade seltene nur bei Bedarf.

**Strikte Schemas.** Claude und OpenAI bieten beide `strict: true`. Bei OpenAI verlangt der Strict-Modus `additionalProperties: false` an jedem Objekt und jede Eigenschaft in `required`; ein optionaler Wert wird ausgedrückt, indem `null` erlaubt wird. Der Strict-Modus beschränkt die Form, nicht, ob die Werte sinnvoll sind. Kommen Argumente beim Debuggen von Hand als kaputter String an, hilft der [JSON-Reparierer](/de/apps/llm-json-fixer/) zu verstehen, warum.

**Die Wahl steuern.** Jede API hat eine Einstellung `tool_choice`: automatisch, erzwungen oder keines, mit unterschiedlichen Schreibweisen. Anthropic dokumentiert, dass manche Modelle erzwungenen Tool Use ablehnen, also prüfe das, bevor du dich darauf verlässt.

**Parallele Aufrufe.** Eine einzige Antwort kann mehrere Aufrufe enthalten. Behandle alle. Führe Lesezugriffe ruhig gemeinsam aus, aber bedenke die Reihenfolge, bevor du Schreibzugriffe parallel ausführst.

**Wiederholungen.** Die Modell-API kann mitten in einer Schleife eine Anfrage ablehnen. Wiederhole die API-Anfrage, nicht die Werkzeuge, die schon gelaufen sind, und siehe [429-Rate-Limits behandeln](@guide:rate-limit-429). Bei schreibenden Werkzeugen halte fest, welche Aufruf-IDs du ausgeführt hast, damit ein Neustart sie nicht wiederholt.

**Miss es.** Führe eine Liste von Fragen mit dem Werkzeug und den Argumenten, die du erwartest, einschließlich Fragen, bei denen kein Werkzeug aufgerufen werden soll. Lass sie nach jeder Änderung an Beschreibungen oder Modellen erneut laufen, wie in [LLM-Evaluation für Einsteiger](@guide:llm-eval).

## Häufige Fragen

### Führt das Modell meinen Code aus?

Nicht bei Werkzeugen, die du definierst. Es gibt eine Anfrage zurück, und deine Anwendung führt sie aus. Server-Werkzeuge eines Anbieters sind die Ausnahme: Sie laufen auf dessen Infrastruktur.

### Ist Function Calling dasselbe wie ein Agent?

Nein. Ein Aufruf und eine Antwort sind Function Calling. Ein Agent wiederholt meist die Schleife und wählt den nächsten Schritt anhand früherer Ergebnisse, bis ein Ziel oder eine Grenze erreicht ist.

### Was soll ich zurückgeben, wenn ein Werkzeug fehlschlägt?

Gib einen kurzen, konkreten Fehler zurück, etwa welche ID nicht gefunden wurde. In der Claude API setze `is_error` auf true. Füge keine Stacktraces oder Geheimnisse ein.

### Warum lehnt die API mein Werkzeugergebnis ab?

In der Claude API sind häufige Ursachen ein fehlendes Ergebnis für einen der Aufrufe, eine andere Nachricht zwischen Aufruf und Ergebnis oder Text vor den Ergebnisblöcken.

### Kann das Modell Argumentwerte erfinden?

Ja. Anthropic weist darauf hin, dass ein Modell einen erforderlichen Wert erschließen kann, wenn er in der Anfrage fehlt. Validiere, und frage den Nutzer, wenn es darauf ankommt.
