---
id: caching
title: Prompt Caching: Cache-Treffer in 45 Minuten sehen
description: Simuliere einen Prompt-Cache offline, finde, was das Präfix bricht, berechne den Break-even und prüfe Treffer mit den Verbrauchsfeldern der echten API.
date: 2026-11-20
order: 3
resource: caching
related: tokens, context, claude-code
value: Ein Offline-Simulator für die Abrechnung des Präfix-Caches (5 Minuten gegen 1 Stunde Lebensdauer, vier Verkehrsmuster), eine Break-even-Tabelle für verschiedene Lesefaktoren und ein Präfix-Vergleichswerkzeug, alles von uns ausgeführt.
verified: 2026-12-04
updated: 2026-12-08
code_test: run
sources: Anthropic, Prompt caching|https://platform.claude.com/docs/en/build-with-claude/prompt-caching;;OpenAI, Prompt caching|https://developers.openai.com/api/docs/guides/prompt-caching;;Google Gemini API, Caching|https://aistudio.google.com/docs/caching;;Anthropic, Context windows|https://platform.claude.com/docs/en/build-with-claude/context-windows
format: mini-project
opening: quote-from-docs
---

Die Dokumentation von Anthropic sagt sinngemäß (unsere Paraphrase): Die API kann von einem gespeicherten Anfangsteil deines Prompts weiterarbeiten, statt ihn erneut zu verarbeiten, und der Verbrauchsbericht zeigt, wie viel geschrieben und wie viel gelesen wurde. Dazu zu nicken ist leicht. Die schwierigere Frage ist, ob *dein* Datenverkehr tatsächlich profitiert, denn dieselbe Funktion kann eine Rechnung senken oder erhöhen.

Deshalb beginnt dieses Mini-Projekt offline. In etwa 45 Minuten simulierst du einen Cache, berechnest deinen Break-even, baust ein kleines Werkzeug, das findet, was einen Treffer verhindert, und gibst erst dann (optional) ein paar Cent aus, um es an einer echten API zu bestätigen. Die Schritte 1 bis 3 brauchen nur Python 3. Wenn du nur Chat-Apps nutzt, kannst du Caching nicht selbst steuern, die Aufbauregel hilft dir aber trotzdem beim Strukturieren langer Prompts.

## Das Denkmodell in einem Absatz

Ein Modell verarbeitet seine Eingabe bei jeder Anfrage. Ist ein langer Block mit Anweisungen, Tausende [Tokens](@guide:tokens), über tausend Fragen am Tag identisch, wird diese Arbeit tausendmal wiederholt. Prompt Caching behält das verarbeitete **Präfix** für begrenzte Zeit. Eine spätere Anfrage, die mit genau demselben Inhalt beginnt, liest es zu einem niedrigeren Preis zurück. Das Schreiben des Eintrags kann mehr kosten als normale Eingabe, ein Cache, den niemand liest, ist also ein Verlust. Die Antwort entsteht auf dieselbe Weise; nur Verarbeitung und Abrechnung ändern sich.

## Schritt 1: Break-even, bevor du Code auf einen Server bringst

Setze den Präfixpreis zum Basispreis für Eingabe gleich 1. Die veröffentlichten Faktoren von Anthropic (geprüft am 2026-12-04) sind 1,25 für einen Schreibvorgang mit 5 Minuten, 2 für einen mit 1 Stunde und 0,1 für einen Lesevorgang, bei manchen neueren Modellen mit niedrigeren Leseraten (0,05 und 0,025). Zähle, wie viele Anfragen nötig sind, bis Caching günstiger ist, unter der Annahme, dass jede Anfrage nach der ersten trifft.

```python
def cached_cost(n, write, read):
    return write + read * (n - 1)

print("write  read    cheaper from request #   cost of 10 requests (no cache = 10)")
for write in (1.25, 2.0):
    for read in (0.1, 0.05, 0.025):
        first = next(n for n in range(1, 100) if cached_cost(n, write, read) < n)
        print(f"{write:<6} {read:<7} {first:<24} {cached_cost(10, write, read):.3f}")
```

```text
write  read    cheaper from request #   cost of 10 requests (no cache = 10)
1.25   0.1     2                        2.150
1.25   0.05    2                        1.700
1.25   0.025   2                        1.475
2.0    0.1     3                        2.900
2.0    0.05    3                        2.450
2.0    0.025   3                        2.225
```

Beim 5-Minuten-Schreiben hat sich schon die zweite Anfrage bezahlt gemacht. Beim 1-Stunden-Schreiben brauchst du eine dritte. Das betrifft nur das gecachte Präfix, nicht den veränderlichen Teil und nicht die Ausgabe.

## Schritt 2: deinen Datenverkehr simulieren

Der Break-even setzt Treffer voraus. Echte Treffer hängen von den Abständen zwischen den Anfragen ab. Diese **Simulation** folgt Regeln aus der Anthropic-Dokumentation: Die Lebensdauer wird bei jeder Nutzung des Eintrags erneuert und ab Beginn der Anfrage gemessen. Annahmen: ein stabiles Präfix, Anfragen als Minuten seit dem Start angegeben, jede Anfrage beginnt genau zur genannten Zeit, und es gibt keine Verdrängung aus anderen Gründen.

```python
def bill(arrivals, ttl, write, read=0.1):
    expires, cost, hits = -1, 0.0, 0
    for t in arrivals:
        if t <= expires:
            cost += read
            hits += 1
        else:
            cost += write
        expires = t + ttl           # refreshed on write and on read
    return hits, round(cost, 2)

traffic = {
    "burst: 20 requests, 1 min apart": [i * 1 for i in range(20)],
    "steady: every 4 min":             [i * 4 for i in range(20)],
    "slow: every 8 min":               [i * 8 for i in range(20)],
    "rare: every 90 min":              [i * 90 for i in range(20)],
}
print(f"{'traffic':<33}{'no cache':>9}{'5 min':>14}{'1 hour':>14}")
for name, a in traffic.items():
    h5, c5 = bill(a, 5, 1.25)
    h60, c60 = bill(a, 60, 2.0)
    print(f"{name:<33}{len(a):>9}{c5:>8} ({h5:>2}h){c60:>8} ({h60:>2}h)")
```

```text
traffic                           no cache         5 min        1 hour
burst: 20 requests, 1 min apart         20    3.15 (19h)     3.9 (19h)
steady: every 4 min                     20    3.15 (19h)     3.9 (19h)
slow: every 8 min                       20    25.0 ( 0h)     3.9 (19h)
rare: every 90 min                      20    25.0 ( 0h)    40.0 ( 0h)
```

Diese Tabelle ist die ganze Entscheidung. Bei dichtem Verkehr funktionieren beide Lebensdauern, und das günstigere Schreiben gewinnt. Bei einer Anfrage alle 8 Minuten wird der 5-Minuten-Cache 20-mal geschrieben und **kostet mehr als gar kein Cache**, während der 1-Stunden-Cache deutlich günstiger ist. Bei einer Anfrage alle 90 Minuten verlieren beide. Ersetze die Listen durch Zeitstempel aus deinen eigenen Logs.

## Schritt 3: finden, was das Präfix bricht

Der Abgleich läuft ab dem allerersten Zeichen, und Anthropic baut das Präfix in der Reihenfolge Werkzeuge, dann System, dann Nachrichten auf. Ein früher Unterschied verdirbt alles, was danach kommt. Diese Hilfsfunktion vergleicht zwei Anfragen und zeigt, wo sie auseinanderlaufen.

```python
import json

def first_difference(a, b):
    x, y = (json.dumps(r, ensure_ascii=False) for r in (a, b))
    i = next((i for i, (p, q) in enumerate(zip(x, y)) if p != q), min(len(x), len(y)))
    return i, len(x), x[max(0, i - 20): i + 20]

policy = "Refunds are reviewed by the support team. " * 40
good_a = {"system": policy, "question": "Where is my order?"}
good_b = {"system": policy, "question": "Can I get a refund?"}
bad_a = {"system": "Time 09:00:01. " + policy, "question": "Where is my order?"}
bad_b = {"system": "Time 09:00:07. " + policy, "question": "Where is my order?"}

for label, a, b in (("stable first", good_a, good_b), ("timestamp first", bad_a, bad_b)):
    i, total, around = first_difference(a, b)
    print(f"{label:<16} shared {i:>5} of {total} characters; differs at: {around!r}")
```

```text
stable first     shared  1708 of 1728 characters; differs at: 'am. ", "question": "Where is my order?"}'
timestamp first  shared    24 of 1743 characters; differs at: 'stem": "Time 09:00:01. Refunds are revie'
```

Zeichen sind hier nur ein Stellvertreter: Anbieter gleichen Tokens oder Inhaltsblöcke ab, nicht Zeichen. Es kommt auf die Form des Ergebnisses an. Halte in echten Projekten diese Reihenfolge ein:

```
[ stable ]   tool definitions
[ stable ]   system instructions, reference documents, examples
[ changing ] timestamps, user data, the current question
```

## Schritt 4 (optional): an einer echten API bestätigen

Diesen Teil haben wir **nicht** ausgeführt (er braucht deinen eigenen API-Schlüssel). Er folgt der Anfrageform aus der Anthropic-Dokumentation. Installiere `anthropic`, setze `ANTHROPIC_API_KEY` in der Umgebung, trage anstelle des Platzhalters einen aktuellen Modellnamen ein und führe das Skript zweimal innerhalb von fünf Minuten aus.

```py
import anthropic

client = anthropic.Anthropic()
STABLE = "You are a support assistant. " + "Refunds are reviewed by the support team. " * 600
resp = client.messages.create(
    model="MODEL_ID_HERE",
    max_tokens=100,
    system=[{"type": "text", "text": STABLE, "cache_control": {"type": "ephemeral"}}],
    messages=[{"role": "user", "content": "Summarize the policy."}],
)
u = resp.usage
print(u.cache_creation_input_tokens, u.cache_read_input_tokens, u.input_tokens)
```

Erwarte beim ersten Lauf eine große erste Zahl und beim nächsten eine große zweite. Laut Dokumentation zählt `input_tokens` nur, was nach dem letzten Breakpoint kommt, die tatsächliche Gesamteingabe ist also die Summe aller drei.

Wenn die Lesewerte bei null bleiben:

1. Liegt das Präfix über dem Minimum des Modells? Anthropic nennt je nach Modell 512 bis 4.096 Tokens, und kürzere Prompts werden ohne Caching und ohne Fehlermeldung verarbeitet.
2. Führe den Vergleich aus Schritt 3 mit zwei echten Anfragen aus.
3. Haben sich Werkzeugnamen, Beschreibungen oder Parameter geändert? Das macht den gesamten Cache ungültig.
4. Ist zwischen den Aufrufen mehr als die Lebensdauer vergangen?
5. Hast du Anfragen parallel abgeschickt? Ein Eintrag steht erst zur Verfügung, nachdem die erste Antwort begonnen hat.
6. Sitzt `cache_control` auf dem letzten Block, der gleich bleibt, und nicht auf einem Block, der sich ändert?

## Für Neugierige

**Grenzen, die Leute überraschen.** Bei Anthropic kannst du bis zu 4 Breakpoints setzen, und die Suche geht von jedem aus höchstens 20 Blöcke zurück, sodass ein Gespräch, das zwischen zwei Schreibvorgängen um mehr wächst, den Treffer verfehlen kann. Caches werden nicht zwischen Organisationen geteilt.

**Andere Anbieter (geprüft am 2026-12-04).** Der [Leitfaden](https://developers.openai.com/api/docs/guides/prompt-caching) von OpenAI beschreibt ein Minimum von 1.024 Tokens ab GPT-5.6, einen Schreibfaktor von 1,25x bei einer Standardlebensdauer von 30 Minuten, Lesevorgänge zu 0,1x oder 0,05x je nach Modell und `cached_tokens` im Verbrauch. Die [Gemini-Dokumentation](https://aistudio.google.com/docs/caching) von Google beschreibt implizites Caching ohne Schreibaufschlag, ein Minimum von 4.096 Tokens bei Gemini-3- und -4-Modellen und hält fest, dass die Aufbewahrung nach bestem Bemühen erfolgt, ohne garantierte Ersparnis.

**Wo Caching hineinpasst.** Caching ist ein Hebel unter mehreren. Kürzere Prompts, [Retrieval](@guide:rag) statt ganzer Dokumente und zusammengefasster Verlauf verringern, was du sendest. Gecachte Tokens belegen weiterhin das [Kontextfenster](@guide:context). Ein verbreiteter Aufbau ist ein gecachter [System-Prompt](@guide:system-prompts), gefolgt vom veränderlichen Material. Auch Coding-Werkzeuge wie [Claude Code](@guide:claude-code) sind auf einen stabilen Anfang angewiesen.

**Datenschutz.** Gecachte Inhalte sind weiterhin deine Daten. Lies die Aufbewahrungsbedingungen und setze nie nutzerspezifische Geheimnisse in ein gemeinsames Präfix.

**Wann dieser Rat nicht gilt:** Prompts unter dem Minimum, einmalige Anfragen und Verkehr, der weit auseinanderliegt. Wir haben keine Latenz gemessen und stellen deshalb keine eigene Latenzbehauptung auf.

Mit der kostenlosen [Checkliste zu Prompt Caching](@res:caching) prüfst du einen Prompt, bevor du ihn in Betrieb nimmst.

**Quellen (geprüft am 2026-12-04)**

- [Anthropic: Prompt caching](https://platform.claude.com/docs/en/build-with-claude/prompt-caching)
- [OpenAI: Prompt caching](https://developers.openai.com/api/docs/guides/prompt-caching)
- [Google Gemini API: Context caching](https://aistudio.google.com/docs/caching)
- [Anthropic: Context windows](https://platform.claude.com/docs/en/build-with-claude/context-windows)

## Häufige Fragen

### Verändert Prompt Caching die Antworten?

Es ändert, wie die Eingabe verarbeitet und abgerechnet wird, nicht das, was das Modell gefragt wird.

### Wie lange bleibt ein gecachter Prompt erhalten?

Das hängt vom Anbieter und vom Modell ab: bei Anthropic 5 Minuten oder 1 Stunde, anderswo andere Standardwerte. Prüfe die aktuelle Dokumentation.

### Ist Caching dasselbe wie ein Gedächtnis des Modells?

Nein. Es ist eine vorübergehende Optimierung für identische Inhalte, kein Gedächtnis über dich.

### Kann Caching meine Rechnung vergrößern?

Ja, wenn das Schreiben extra kostet und Einträge ablaufen, bevor sie jemand liest, wie die Zeile mit 8 Minuten oben zeigt.
