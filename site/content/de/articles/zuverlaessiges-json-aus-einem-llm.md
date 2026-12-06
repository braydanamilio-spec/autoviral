---
id: structured-output
title: So bekommst du zuverlässiges JSON von einem LLM
description: Nutze strukturierte Ausgabe mit Schema und prüfe dann im Code. Ein lauffähiger Python-Validator mit Wiederholungen und die Fehlerfälle dazu.
date: 2027-01-08
publish_at: 2027-01-08T09:00
order: 204
category: prompting
tags: strukturierte Ausgabe|JSON|Prompting
tagkeys: structured-output|json|prompting
flow: Schema definieren>Strukturierte Ausgabe nutzen>Stoppgrund prüfen>Im Code validieren>Mit dem Fehler wiederholen
glance: Beste Option=Schema, von der API erzwungen|Trotzdem nötig=Prüfungen in deinem Code|Im Blick=Ablehnungen und Abbrüche
anchors: strukturierte Ausgabe LLM|JSON von einem LLM bekommen|JSON-Schema LLM|KI JSON zurückgeben
sources: Claude: strukturierte Ausgaben|https://platform.claude.com/docs/en/build-with-claude/structured-outputs;;OpenAI: strukturierte Ausgaben|https://developers.openai.com/api/docs/guides/structured-outputs;;Gemini API: strukturierte Ausgabe|https://aistudio.google.com/docs/structured-output;;Python: Modul json|https://docs.python.org/3/library/json.html
related: prompts, system-prompts, system-vs-user-prompt, ai-regex, agents, prompt-injection
level: Fortgeschrittene
value: Ein getesteter Validator nur mit der Standardbibliothek samt Wiederholschleife, die Eingaben ablehnt, die Python standardmäßig akzeptiert, plus eine Tabelle von Symptom zu Lösung.
format: troubleshooting
opening: answer-first
verified: 2026-12-05
code_test: run
approved: 2026-12-05 owner standing rule 2026-12-04: web articles publish when QA passes; translation reviewed by a separate AI agent (owner decision 2026-12-05 relayed by coordinating session: no native review)
---

Um zuverlässiges JSON von einem LLM zu bekommen, tu drei Dinge. Erstens: Nutze die Funktion **strukturierte Ausgabe** deines Anbieters mit einem JSON-Schema, nicht nur den Satz „antworte in JSON“. Zweitens: Prüfe, warum die Antwort aufgehört hat. Drittens: **Validiere das Ergebnis in deinem eigenen Code** und wiederhole eine begrenzte Anzahl von Malen, wobei du den exakten Fehler zurückschickst. Ein Schema legt die Form der Antwort fest. Es beweist nicht, dass die Werte stimmen.

## Warum „bitte gib JSON zurück“ scheitert

Ein Prompt ist eine Bitte, keine Beschränkung. Die Antwort kann im Chatfenster gut aussehen und trotzdem deinen Parser zum Absturz bringen. Typische Symptome und Lösungen:

| Symptom | Wahrscheinliche Ursache | Lösung |
| --- | --- | --- |
| Text vor dem JSON | Das Modell plaudert | Strukturierte Ausgabe; sonst ablehnen und wiederholen |
| JSON in einem Codeblock mit Markierungszeilen | Gewohnheit der Chat-Formatierung | Die äußeren Markierungszeilen entfernen, mehr nicht |
| Endet mittendrin | Limit der Ausgabe-Tokens | Stoppgrund prüfen, Limit erhöhen |
| Zahl kommt als Zeichenkette | Typ nie festgelegt | Typen ins Schema schreiben und prüfen |
| Erfundene Kategorie | Offenes Feld | `enum` verwenden |
| Form gültig, Wert falsch | Das Modell hat geraten | Fachliche Prüfungen, Kontrolle durch Menschen |

Die ersten Zeilen sind Formatprobleme. Die letzte ist ein Problem der [Halluzination](@guide:hallucination), und kein Parser kann es lösen.

## Drei Stufen der Kontrolle

**Stufe 1: nur der Prompt.** Beschreibe die Felder, gib ein Beispiel und sage, dass nur das Objekt zurückkommen soll. Das funktioniert überall, auch in einer Chat-App, garantiert aber nichts. [Klarere Prompts](@guide:prompts) helfen, und der [Prompt Builder](/de/apps/prompt-builder/) ist ein Ort, um die Anweisung zu entwerfen.

**Stufe 2: JSON-Modus.** Manche APIs bieten einen Modus, der gültiges JSON erzeugt, ohne dein Schema zu erzwingen. Der [Leitfaden von OpenAI](https://developers.openai.com/api/docs/guides/structured-outputs) zieht diese Grenze: Sowohl der JSON-Modus als auch Structured Outputs liefern gültiges JSON, aber nur Letzteres folgt deinem Schema, und empfohlen wird, wann immer möglich Structured Outputs zu nutzen.

**Stufe 3: durch ein Schema beschränkte Ausgabe.** Du sendest ein JSON-Schema mit der Anfrage. Das ist der Standard, zu dem du greifen solltest.

## Wie jeder Anbieter es nennt

Die Namen unten wurden am 2026-12-05 von offiziellen Seiten gelesen. Sie ändern sich, öffne also die Seite, bevor du kopierst.

| Anbieter | Wohin das Schema kommt | Gut zu wissen |
| --- | --- | --- |
| [Claude API](https://platform.claude.com/docs/en/build-with-claude/structured-outputs) | `output_config.format`, Typ `json_schema` | Objekte brauchen `additionalProperties: false`; Grenzen für Zahlen und Zeichenkettenlängen werden im rohen Schema nicht unterstützt |
| [OpenAI](https://developers.openai.com/api/docs/guides/structured-outputs) | `text.format`, Typ `json_schema`, `strict: true` | Ablehnungen und unvollständige Antworten müssen getrennt behandelt werden |
| [Gemini API](https://aistudio.google.com/docs/structured-output) | `response_format` mit `mime_type: application/json` und `schema` | Nur eine Teilmenge von JSON Schema; manche Schlüsselwörter werden nicht erzwungen |

Jeder unterstützt eine **Teilmenge** von JSON Schema, und die Teilmengen unterscheiden sich. Bei der Claude API können SDK-Helfer nicht unterstützte Beschränkungen aus dem Gesendeten entfernen und die ursprünglichen trotzdem validieren; bei einem rohen Schema liefert eine nicht unterstützte Funktion einen Fehler 400.

Soll das Modell deine Funktion aufrufen, statt dir zu antworten, nutze stattdessen Werkzeugaufrufe. Das ist der übliche Fall in Setups mit [KI-Agenten](@guide:agents) und [MCP](@guide:mcp).

## Entwirf ein Schema, das das Modell ausfüllen kann

- Benenne Felder nach ihrer Bedeutung: `delivery_date`, nicht `d1`.
- Nutze `enum` für geschlossene Auswahlen. Füge einen Wert `other` oder `unknown` hinzu, damit das Modell nicht zum Lügen gezwungen ist.
- Erlaube `null` für Informationen, die in der Eingabe fehlen können.
- Halte die Verschachtelung flach. Die Seite zu Gemini warnt, dass sehr große oder tief verschachtelte Schemas abgelehnt werden können.
- Ergänze `description`-Texte, wo ein Feld mehrdeutig ist.

Schreib die Aufgabenregeln in deinen System-Prompt und die Form ins Schema. Pflege nicht zwei verschiedene Beschreibungen derselben Felder.

## Validieren und wiederholen (lauffähig)

Dieses Skript braucht nur Python 3.9 oder neuer. Es nutzt weder Netzwerk noch Schlüssel. Ein simuliertes Modell liefert drei feste Antworten: eine mit Geplauder, eine mit falschem Typ, eine in Codeblock-Markierungen, sonst aber korrekt.

```python
import json

SCHEMA = {"name": str, "priority": ("low", "medium", "high"), "quantity": int, "price": float}

def no_duplicates(pairs):
    keys = [k for k, _ in pairs]
    if len(keys) != len(set(keys)):
        raise ValueError("duplicate key")
    return dict(pairs)

def no_constants(name):
    raise ValueError("not valid JSON: " + name)

def parse(text):
    text = text.strip()
    fence = "`" * 3
    if text.startswith(fence) and text.endswith(fence):
        text = text[3:-3].removeprefix("json").strip()
    try:
        data = json.loads(text, object_pairs_hook=no_duplicates, parse_constant=no_constants)
    except RecursionError:
        raise ValueError("nested too deeply")
    if not isinstance(data, dict):
        raise ValueError("top level must be an object")
    if set(data) != set(SCHEMA):
        raise ValueError("missing or extra keys: " + ", ".join(sorted(set(data) ^ set(SCHEMA))))
    if not isinstance(data["name"], str) or not data["name"].strip():
        raise ValueError("name must be a non-empty string")
    if data["priority"] not in SCHEMA["priority"]:
        raise ValueError("priority must be low, medium or high")
    if type(data["quantity"]) is not int or data["quantity"] < 1:
        raise ValueError("quantity must be an integer >= 1")
    price = data["price"]
    if type(price) not in (int, float) or not 0 <= price <= 1e9:
        raise ValueError("price must be a number from 0 to 1e9")
    return data

def get_json(ask, prompt, max_tries=3):
    message = prompt
    for attempt in range(1, max_tries + 1):
        reply, stop = ask(message)
        if stop == "refusal":
            raise RuntimeError("model refused")
        try:
            if stop == "max_tokens":
                raise ValueError("reply was cut off")
            return parse(reply), attempt
        except ValueError as error:
            print(f"attempt {attempt} rejected: {error}")
            message = f"{prompt}\nYour last reply was rejected: {error}. Return only the JSON object."
    raise RuntimeError("no valid JSON after retries")

# A fake model with fixed replies, so the run is repeatable and offline.
good = '{"name": "keyboard", "priority": "high", "quantity": 2, "price": 19.5}'
fence = "`" * 3
replies = iter([
    ("Sure! Here is your JSON: " + good, "end_turn"),
    (good.replace("2,", '"2",'), "end_turn"),
    (fence + "json\n" + good + "\n" + fence, "end_turn"),
])
data, attempts = get_json(lambda message: next(replies), "Extract the order as JSON.")
print("accepted on attempt", attempts, data)

assert attempts == 3 and data["quantity"] == 2
bad = [
    good[:-10],
    good.replace("19.5", "NaN"),
    good.replace("19.5", "1e999"),
    good.replace("19.5", "1" + "0" * 400),
    "[" * 100000,
    good.replace('"quantity": 2', '"quantity": true'),
    good.replace('"name"', '"price": 1, "name"'),
    good.replace("high", "urgent"),
    "[" + good + "]",
]
for text in bad:
    try:
        parse(text)
    except ValueError:
        continue
    raise AssertionError("should have been rejected: " + text)
print("all", len(bad), "bad inputs rejected")
```

Speichere es als `check_json.py` und führe `python3 check_json.py` aus. Die Ausgabe unseres Laufs am 2026-12-05:

```text
attempt 1 rejected: Expecting value: line 1 column 1 (char 0)
attempt 2 rejected: quantity must be an integer >= 1
accepted on attempt 3 {'name': 'keyboard', 'priority': 'high', 'quantity': 2, 'price': 19.5}
all 9 bad inputs rejected
```

Das testet den Validator und die Schleife, kein Modell. Für den echten Einsatz ersetze die Lambda-Funktion durch eine Funktion, die deinen Anbieter aufruft und `(text, stop_reason)` zurückgibt. Die Stoppgründe `refusal` und `max_tokens` sind die Zeichenketten, die Claude verwendet; bilde die Werte anderer Anbieter darauf ab.

Bei einer abgeschnittenen Antwort scheitert eine Wiederholung mit demselben Limit wahrscheinlich erneut. Erhöhe das Ausgabelimit in deiner `ask`-Funktion. Wie Limits gezählt werden, steht unter [Was Tokens sind](@guide:tokens).

## Fallstricke, die ein Schema überleben

**Ablehnungen und Abbrüche.** Laut [Seite von Anthropic](https://platform.claude.com/docs/en/build-with-claude/structured-outputs) liefert eine Ablehnung den Status 200 mit `stop_reason: "refusal"`, und der Text passt möglicherweise nicht zum Schema. Ein Stopp durch `max_tokens` kann ihn unvollständig lassen. OpenAI beschreibt ein Feld `refusal` und den Status `incomplete`.

**Groß- und Kleinschreibung bei Enums.** Dieselbe Claude-Seite sagt, dass die Schreibweise von `enum`- und `const`-Zeichenketten nicht garantiert ist. Vergleiche dort ohne Beachtung der Groß-/Kleinschreibung und bilde dann auf deinen kanonischen Wert ab. Das Beispiel oben ist absichtlich streng.

**Python ist nachsichtig.** Laut der [Dokumentation des Moduls json](https://docs.python.org/3/library/json.html) akzeptiert `json.loads` `NaN` und `Infinity` und behält bei einem wiederholten Schlüssel nur den letzten Wert. Die zwei Hooks im Skript weisen beides zurück. Ein riesiges Literal wie `1e999` wird trotzdem zu unendlich geparst, und eine 400-stellige Ganzzahl wird akzeptiert, ist aber zu groß für die Umwandlung in einen Float, daher die Obergrenze für `price` (setze deine eigene).

**`True` ist in Python eine Ganzzahl.** `isinstance(True, int)` ist wahr, deshalb verwendet das Skript `type(...) is int`.

**Nicht vertrauenswürdige Eingaben.** Gültiges JSON, das aus einer E-Mail extrahiert wurde, kann immer noch Werte eines Angreifers enthalten. Lies zur [Abwehr von Prompt Injection](@guide:prompt-injection), bevor du automatisch darauf reagierst.

## Wann dieser Rat nicht gilt

Liest ein Mensch die Antwort, ist normaler Text meist besser. Ist die Ausgabe lange Prosa, bringt es Escaping-Risiken und wenig Nutzen, alles in eine JSON-Zeichenkette zu packen. Und wenn eine Regel oder ein regulärer Ausdruck das Feld exakt extrahieren kann, brauchst du vielleicht gar kein Modell.

## Zur Vertiefung

Constrained Decoding beschränkt, welche Tokens das Modell erzeugen darf, sodass die Ausgabe zu einer Grammatik passt, die aus deinem Schema gebaut wird. Anthropic dokumentiert Folgen, die man einplanen sollte: Die erste Nutzung eines Schemas bringt Kompilierungslatenz, kompilierte Grammatiken bleiben 24 Stunden ab der letzten Nutzung im Cache, und komplexe Schemas können mit einem Fehler 400 abgelehnt werden. Optionale Felder und Union-Typen erhöhen die Komplexität.

Auch die Reihenfolge kann eine Rolle spielen. Bei der Claude API werden Pflichteigenschaften zuerst ausgegeben, dann optionale. Verlass dich in deinem Parser nicht auf die Reihenfolge der Schlüssel.

Das JSON-Schema selbst wird möglicherweise getrennt von deinen Nachrichten im Cache gehalten, lege also keine persönlichen oder geheimen Daten in Eigenschaftsnamen oder Enum-Werte.

Miss schließlich an deinen eigenen Daten. Lege eine Datei mit echten Eingaben und erwarteten Ausgaben an, lass sie nach jeder Änderung an Prompt, Schema oder Modell laufen und zähle zwei Zahlen getrennt: Antworten, die die Validierung nicht bestehen, und Antworten, die bestehen, aber falsch sind.

## Häufige Fragen

### Garantiert strukturierte Ausgabe korrekte Antworten?

Nein. Sie beschränkt die Form. Auch die Dokumentation von Gemini rät, Werte immer in deiner Anwendung zu validieren.

### Kann ich JSON aus einer Chat-App ohne API bekommen?

Du kannst mit einer Feldliste und einem Beispiel darum bitten. Behandle das Ergebnis als ungeprüft und lass es vor der Nutzung durch einen Parser laufen.

### Soll mein Code kaputtes JSON automatisch reparieren?

Sei vorsichtig. Die äußeren Codeblock-Markierungen zu entfernen ist risikoarm. Fehlende Klammern zu erraten kann eine abgeschnittene Antwort in falsche Daten verwandeln, die vollständig aussehen. Wiederhole lieber.

### Wie viele Wiederholungen soll ich erlauben?

Wähle eine kleine feste Zahl; das Beispiel nutzt drei. Scheitert es weiterhin, protokolliere die Eingabe und gib sie an einen Menschen weiter, denn Schema oder Prompt brauchen wahrscheinlich Arbeit.
