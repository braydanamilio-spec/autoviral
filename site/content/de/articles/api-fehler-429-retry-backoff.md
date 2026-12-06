---
id: rate-limit-429
title: API-Fehler 429: Retry mit Backoff in Python
description: Auf Retry-After warten, sonst Backoff mit Jitter, und bei Kontingentfehlern stoppen. Eine getestete Retry-Funktion für LLM-APIs, nur Standardbibliothek.
order: 209
category: agents-tools
tags: Rate-Limit|HTTP 429|Retry
tagkeys: rate-limit|http-429|retry
flow: Status und Body lesen>Wiederholbar?>Retry-After nutzen>Sonst Backoff mit Jitter>Bei Budgetende stoppen
glance: Erste Wahl=Retry-After befolgen|Ausweichlösung=exponentielles Backoff mit Jitter|Nie wiederholen=Ausgaben- oder Kontingentfehler
anchors: 429 Rate Limit|429 Too Many Requests API|exponentielles Backoff Python|Retry mit Backoff LLM API
sources: Claude: rate limits|https://platform.claude.com/docs/en/api/rate-limits;;Claude: errors and retries|https://platform.claude.com/docs/en/api/errors;;OpenAI: rate limits|https://developers.openai.com/api/docs/guides/rate-limits;;Gemini API: rate limits|https://aistudio.google.com/docs/rate-limits;;RFC 6585: status 429|https://www.rfc-editor.org/rfc/rfc6585#section-4;;RFC 9110: Retry-After|https://www.rfc-editor.org/rfc/rfc9110.html;;Python: urllib.error|https://docs.python.org/3/library/urllib.error.html
related: function-calling, caching, llm-tokens-per-second, agent-skills, tokens, agent-cost
level: Fortgeschrittene
value: Eine getestete Retry-Funktion mit Retry-After-Parsing, Jitter, Zeitbudget und Erkennung von Ausgabenlimits, plus eine Tabelle, die die Arten von 429 trennt.
format: decision-tree
opening: question
date: 2027-01-27
publish_at: 2027-01-27T09:00
verified: 2026-12-05
code_test: run
approved: 2026-12-05 owner standing rule 2026-12-04: web articles publish when QA passes; translation reviewed by a separate AI agent (owner decision 2026-12-05 relayed by coordinating session: no native review)
---

Du hast `429 Too Many Requests` von einer API bekommen? **Warte und versuche es dann begrenzt oft erneut.** Hat die Antwort einen `Retry-After`-Header, warte mindestens so lange. Wenn nicht, verdopple nach jedem Fehlschlag eine Grundverzögerung, füge Zufall hinzu und deckle sie. Aber lies zuerst den Fehler-Body: Manche 429 bedeuten ein Ausgaben- oder Kontingentlimit, und kein Wiederholen behebt das.

## Was der Code tatsächlich sagt

[RFC 6585](https://www.rfc-editor.org/rfc/rfc6585#section-4) definiert 429 so, dass der Nutzer in einer bestimmten Zeit zu viele Anfragen gesendet hat. Die Antwort kann `Retry-After` enthalten. Der Standard sagt nicht, wie ein Server Anfragen zählt oder dich identifiziert, also hat jede API eigene Regeln.

Bei APIs für Sprachmodelle geht es bei „zu viele“ oft nicht um die Anzahl der Anfragen. Die [Claude API](https://platform.claude.com/docs/en/api/rate-limits) misst Anfragen, Eingabe-Tokens und Ausgabe-Tokens pro Minute. [OpenAI](https://developers.openai.com/api/docs/guides/rate-limits) führt unter anderem Anfragen und Tokens pro Minute und pro Tag auf. [Gemini](https://aistudio.google.com/docs/rate-limits) misst in der Regel Anfragen pro Minute, Eingabe-Tokens pro Minute und Anfragen pro Tag, angewendet pro Projekt statt pro API-Schlüssel. Das Limit, das du zuerst erreichst, stoppt dich.

So können zehn sehr lange Anfragen gedrosselt werden, während hundert kurze durchgehen. [Was Tokens sind](@guide:tokens) erklärt die Einheit, und der [KI-Token-Zähler](/de/apps/ai-token-counter/) hilft dir, die Prompt-Größe zu schätzen.

## Erst entscheiden, dann wiederholen

Geh diese Liste durch und halte beim ersten Treffer an.

1. **Der Body nennt ein Ausgaben-, Kontingent- oder Abrechnungslimit?** Stopp und informiere einen Menschen.
2. **Die Antwort sagt `Retry-After`?** Warte mindestens so lange.
3. **Ist der Fehler vorübergehend (429, 500, 502, 503, 504 oder Claudes 529)?** Backoff mit Jitter.
4. **Alles andere, etwa 400, 401 oder 403?** Korrigiere die Anfrage oder den Schlüssel. Wiederholen wiederholt nur den Fehler.
5. **Keine Versuche oder keine Zeit mehr?** Gib sauber auf und bewahre den Auftrag für später auf.

| Was du siehst | Bedeutung | Aktion |
| --- | --- | --- |
| 429 mit `Retry-After` | Vorübergehendes Rate-Limit | Warten, dann wiederholen |
| Claude `enforced_spend_limit_reached` | Monatliche Ausgabengrenze des Tiers | Stoppen; es wird kein `retry-after` gesendet |
| OpenAI `insufficient_quota` oder `billing_hard_limit_reached` | Kontingent oder Abrechnung | Ein Mensch muss handeln |
| Claude `ramp_limit_exceeded` | Nutzung stieg zu steil an | Warten, dann schrittweise steigern |
| OpenAI `slow_down` | Anfragerate stieg zu schnell | Verkehr reduzieren, langsam hochfahren |
| Claude 529 `overloaded_error` | Dienst überlastet | Backoff; es ist nicht dein Kontingent |

Diese Namen stammen von den offiziellen Seiten, Stand der Lektüre am 2026-12-05. Beachte, dass Claudes Ausgabengrenze und sein gewöhnliches Rate-Limit denselben Fehlertyp `rate_limit_error` haben; in der Messages API unterscheidet sie `error.details.error_code`.

## Eine Retry-Funktion zum Ausführen

Nur Standardbibliothek. Die Test-Doubles lösen echte `urllib.error.HTTPError`-Objekte aus, und die Zeit ist simuliert, daher läuft alles offline und sofort.

```python
import io
import json
import random
import time
import urllib.error
from datetime import timezone
from email.message import Message
from email.utils import parsedate_to_datetime

RETRY_STATUS = {429, 500, 502, 503, 504, 529}
HARD_CODES = {"enforced_spend_limit_reached", "insufficient_quota", "billing_hard_limit_reached"}

def retry_after(headers, now):
    value = (headers.get("Retry-After") or "").strip()
    if value.isascii() and value.isdigit():
        return float(value)
    try:
        when = parsedate_to_datetime(value)
    except (TypeError, ValueError):
        return None
    if when.tzinfo is None:
        when = when.replace(tzinfo=timezone.utc)
    return max(0.0, when.timestamp() - now)

def error_codes(error):
    try:
        info = json.loads(error.read())["error"]
        return {info.get("code"), info.get("type"), (info.get("details") or {}).get("error_code")}
    except (ValueError, KeyError, TypeError, AttributeError):
        return set()

def call_with_retry(send, max_attempts=5, budget=60.0, base=1.0, cap=20.0,
                    sleep=time.sleep, clock=time.time, rand=random.uniform):
    start = clock()
    for attempt in range(1, max_attempts + 1):
        try:
            return send()
        except urllib.error.HTTPError as error:
            hint = error.headers.get("x-should-retry")
            retryable = hint == "true" or (hint != "false" and error.code in RETRY_STATUS)
            if not retryable or error_codes(error) & HARD_CODES or attempt == max_attempts:
                raise
            wait = rand(0, min(cap, base * 2 ** (attempt - 1)))
            server = retry_after(error.headers, clock())
            if server is not None:
                wait = server + rand(0, 1)
            if clock() - start + wait > budget:
                raise
            print(f"attempt {attempt}: HTTP {error.code}, waiting {wait:.1f}s")
            sleep(wait)

# Offline test doubles: no network, no real waiting.
def failure(status, headers=None, body=None):
    head = Message()
    for key, value in (headers or {}).items():
        head[key] = value
    data = io.BytesIO(json.dumps(body or {}).encode())
    return urllib.error.HTTPError("https://api.example.test", status, "error", head, data)

def server(*outcomes):
    queue = list(outcomes)
    def send():
        item = queue.pop(0)
        if isinstance(item, Exception):
            raise item
        return item
    return send

now = [0.0]
def run(send, **options):
    now[0] = 0.0
    def sleep(seconds):
        now[0] += seconds
    return call_with_retry(send, sleep=sleep, clock=lambda: now[0],
                           rand=lambda low, high: high, **options)

print(run(server(failure(429, {"Retry-After": "7"}), failure(529), "ok")))

spent = failure(429, body={"error": {"type": "rate_limit_error",
                "details": {"error_code": "enforced_spend_limit_reached"}}})
for name, send, options in [
    ("spend limit", server(spent, "ok"), {}),
    ("bad request", server(failure(400), "ok"), {}),
    ("server says no", server(failure(500, {"x-should-retry": "false"}), "ok"), {}),
    ("wait too long", server(failure(429, {"Retry-After": "3600"}), "ok"), {}),
    ("attempts used up", server(*[failure(429)] * 3), {"max_attempts": 3}),
]:
    try:
        run(send, **options)
    except urllib.error.HTTPError as error:
        print(f"{name}: gave up with HTTP {error.code}")
    else:
        raise AssertionError(name)

assert retry_after({"Retry-After": "Thu, 01 Jan 1970 00:00:30 GMT"}, 10) == 20
assert retry_after({"Retry-After": "soon"}, 0) is None
```

Speichere es als `retry429.py` und führe `python3 retry429.py` aus. Unser Lauf am 2026-12-05 gab aus:

```text
attempt 1: HTTP 429, waiting 8.0s
attempt 2: HTTP 529, waiting 2.0s
ok
spend limit: gave up with HTTP 429
bad request: gave up with HTTP 400
server says no: gave up with HTTP 500
wait too long: gave up with HTTP 429
attempt 1: HTTP 429, waiting 1.0s
attempt 2: HTTP 429, waiting 2.0s
attempts used up: gave up with HTTP 429
```

Für den Test liefert die Zufallsfunktion immer die Obergrenze, damit sich die Zahlen wiederholen. Im echten Betrieb ist jede Wartezeit anders.

Um eine echte API aufzurufen, mach `send` zu einer Funktion, die einen `urllib.request.urlopen`-Aufruf mit `timeout` ausführt und den geparsten Body zurückgibt. Python löst [`HTTPError`](https://docs.python.org/3/library/urllib.error.html) mit `code` und `headers` aus, und genau das liest die Funktion. Netzwerkfehler und Zeitüberschreitungen lösen andere Ausnahmen aus, die dieses Beispiel nicht abfängt; entscheide selbst, ob ihre Wiederholung sicher ist.

## Warum jede Zeile da ist

- **`Retry-After` gibt es in zwei Formen.** [RFC 9110](https://www.rfc-editor.org/rfc/rfc9110.html) erlaubt eine Anzahl Sekunden oder ein HTTP-Datum. Der Parser verarbeitet beides und ignoriert Unsinn.
- **Der Hinweis des Servers schlägt deine Formel.** Das Beispiel wartet die angegebene Zeit plus etwas Jitter, nie weniger.
- **Jitter verteilt die Clients.** Wenn viele Worker gleichzeitig scheitern und alle genau zwei Sekunden schlafen, kollidieren sie erneut gemeinsam.
- **Zwei Grenzen, nicht eine.** Eine maximale Zahl von Versuchen und ein Gesamtzeitbudget. Verlangt der Server eine Stunde, sollte eine Web-Anfrage nicht eine Stunde hängen.
- **Der letzte Fehler wird erneut ausgelöst.** Aufrufer sehen den echten Status statt eines vagen „fehlgeschlagen“. Sein Body ist dann schon gelesen, speichere ihn also in `error_codes`, wenn du ihn protokollieren willst.

## Prüfe dein SDK, bevor du eine Schleife ergänzt

Viele SDKs wiederholen bereits selbst. Anthropic dokumentiert, dass sein SDK standardmäßig zweimal wiederholt, bei Verbindungsfehlern, Timeouts, 408, 409, 429 und 500 oder höher, und dass es `retry-after` und `x-should-retry` befolgt. Packst du das in eine eigene Schleife mit fünf Versuchen, können aus einer logischen Anfrage fünfzehn werden. OpenAIs Leitfaden sagt allgemein dasselbe: Deaktiviere die SDK-Wiederholungen oder rechne sie in deine Grenzen ein.

Wiederholungen stapeln sich auch über Schichten. Eine Job-Queue, die einen Worker wiederholt, der ein SDK wiederholt, multipliziert alle drei. Lege fest, welche Schicht die Wiederholungen verantwortet.

## Nicht mehr ins Limit laufen

Backoff ist Erholung, keine Kapazitätsplanung.

- **Anfragen takten.** Laut Claudes Seite kann ein Minutenlimit über kürzere Intervalle durchgesetzt werden, sodass ein Burst scheitern kann. Verteile die Arbeit.
- **Parallelität begrenzen.** Nutze eine kleine, feste Zahl von Workern und teile eine gemeinsame Sicht auf die Abkühlzeit.
- **Header zur Restkapazität lesen.** Claude sendet `anthropic-ratelimit-*`-Header; OpenAI sendet `x-ratelimit-*`. Werde langsamer, bevor du null erreichst.
- **Weniger Tokens senden.** Kürze den Verlauf und ungenutzte Dokumente. In der Claude API zählen aus dem Cache gelesene Tokens bei den Standardlimits nicht zum Eingabe-Token-Limit; siehe [Prompt Caching](@guide:caching) und die [Caching-Checkliste](@res:caching).
- **Massenarbeit vom Live-Pfad nehmen.** Batch-APIs haben eigene Limits.
- **Ein höheres Limit beantragen**, sobald der Verkehr echt und gleichmäßig ist.

Denk daran, dass fehlgeschlagene Anfragen keine Gratiskapazität sind: OpenAI erklärt, dass erfolglose Anfragen auf dein Minutenlimit angerechnet werden, sodass das Hämmern auf den Endpunkt die Lage verschlimmert.

## Wiederholungen und Nebenwirkungen

Einen Lesezugriff zu wiederholen, ist harmlos. Eine Aktion zu wiederholen, vielleicht nicht. RFC 9110 führt PUT, DELETE und die sicheren Methoden als idempotent auf; POST gehört nicht dazu. Ein 429 bedeutet normalerweise, dass die Anfrage abgelehnt wurde, doch ein Timeout lässt offen, ob die Arbeit geschehen ist.

Das ist in Agenten-Schleifen wichtig. Hat ein [Agent mit Werkzeugen](@guide:function-calling) bereits eine E-Mail gesendet und die nächste Modellanfrage liefert 429, wiederhole nur die Modellanfrage. Starte nicht die ganze Schleife neu und sende die E-Mail noch einmal. Halte fest, was erledigt ist, und nutze einen Idempotenzschlüssel, falls der Zieldienst das unterstützt.

## Wann dieser Rat nicht gilt

Wenn eine Person am Bildschirm wartet, sind lange Pausen schlechter Service. Zeige, dass der Dienst ausgelastet ist, und biete einen neuen Versuch an. Bei unbeaufsichtigten Jobs, etwa in einem ersten Automatisierungs-Workflow, lege das fehlgeschlagene Element in eine Warteschlange und benachrichtige jemanden, wenn es weiter scheitert.

## Zur Vertiefung

Claudes Dokumentation sagt, dass die API einen **Token Bucket** verwendet: Die Kapazität füllt sich kontinuierlich bis zum Maximum auf, statt zu festen Zeitpunkten zurückgesetzt zu werden. Ein Nachfüllmodell belohnt gleichmäßigen Verkehr und bestraft Bursts.

Claude beschreibt auch **Ramp Limits**, die 429 liefern können, obwohl du noch unter deinen Minutenlimits liegst, weil die Nutzung steil gestiegen ist. Der Rat lautet, auf einem Niveau zu bleiben, das funktioniert, und es dann schrittweise zu erhöhen.

Zu den Ausgabe-Tokens sagt dieselbe Seite, dass `max_tokens` nicht auf das Ausgabelimit von Claude angerechnet wird; nur tatsächlich erzeugte Tokens zählen. Nimm nicht an, dass andere Anbieter genauso rechnen.

Protokolliere schließlich jedes 429 mit Zeit, Modell, Fehlercode, gewählter Wartezeit und der Request-ID, falls vorhanden. Zähle sie pro Stunde. Ein seltenes ist normal; ein stetiger Strom bedeutet, dass das Design Taktung braucht, nicht mehr Wiederholungen. Lange Agenten-Läufe machen das wahrscheinlicher, weil der Verlauf wächst, wie in [KI-Agenten-Kosten](@guide:agent-cost) gezeigt.

## Häufige Fragen

### Wie lange soll ich nach einem 429 warten?

Nutze `Retry-After`, wenn vorhanden. Ohne ihn beginne bei etwa einer Sekunde, verdopple jedes Mal, füge zufälligen Jitter hinzu und deckle sowohl die einzelne Wartezeit als auch die Summe. Die Zahlen im Beispiel sind Beispiele, keine Anbieterregeln.

### Warum bekomme ich 429, obwohl ich wenige Anfragen sende?

Vielleicht hast du ein Token- oder Tageslimit, ein kurzes Burst-Limit, ein Ramp Limit oder ein Ausgaben- bzw. Kontingentlimit erreicht. Fehler-Body und Header sagen meist, welches.

### Hilft ein weiterer API-Schlüssel?

Nicht, wo Limits für die Organisation oder das Projekt gelten. Claude setzt sie auf Organisationsebene, Gemini pro Projekt und OpenAI pro Organisation und Projekt.

### Soll ich endlos wiederholen?

Nein. Begrenze Versuche und Gesamtzeit, speichere dann die Arbeit und melde den Fehlschlag.

### Ist 429 dasselbe wie 503 oder 529?

Nein. Bei 429 geht es um deine Nutzung. 503 und Claudes 529 deuten auf einen Dienst hin, der vorübergehend nicht kann oder überlastet ist. Beide lassen sich mit Backoff wiederholen.
