---
id: webhook
title: Was ist ein Webhook? Signatur sicher prüfen
description: Ein Webhook ist ein Aufruf deiner URL, wenn etwas passiert. Baue einen sicheren Empfänger in Python: HMAC-Signatur, Rohdaten, Replay und Duplikate.
order: 229
category: workflows
tags: Webhook|HMAC-Signatur|IT-Sicherheit
tagkeys: webhook|hmac|security
flow: Ereignis passiert>Absender signiert den Body>Du prüfst die rohen Bytes>Alter und Ereignis-ID prüfen>Einreihen, dann mit 2xx antworten
glance: Zuerst prüfen=vor dem Parsen oder Handeln|Vergleichen mit=hmac.compare_digest|Auch behandeln=Replays und Duplikate
anchors: was ist ein Webhook|Webhook-Signatur prüfen|Webhook HMAC Python|Webhook Replay-Angriff
sources: GitHub: validating webhook deliveries|https://docs.github.com/en/webhooks/using-webhooks/validating-webhook-deliveries;;GitHub: best practices for webhooks|https://docs.github.com/en/webhooks/using-webhooks/best-practices-for-using-webhooks;;Stripe: receive events in your webhook endpoint|https://docs.stripe.com/webhooks;;Python: hmac module|https://docs.python.org/3/library/hmac.html;;Python: http.server module|https://docs.python.org/3/library/http.server.html
related: api-key-safety, automation, rate-limit-429, prompt-injection
level: Fortgeschrittene
value: Ein getesteter Empfänger nur mit der Standardbibliothek, der den von GitHub veröffentlichten Testvektor prüft und dann offline Manipulation, Replay, Duplikate, fehlerhafte Header und Schlüsselwechsel durchspielt.
format: mini-project
opening: situation
date: 2027-03-02
publish_at: 2027-03-02T09:00
verified: 2026-12-05
code_test: run
approved: 2026-12-05 owner standing rule 2026-12-04: web articles publish when QA passes; translation reviewed by a separate AI agent (owner decision 2026-12-05 relayed by coordinating session: no native review)
---

Das Bestellsystem deines Shops muss sofort erfahren, wann eine Zahlung durchgegangen ist, also gibst du dem Zahlungsdienst eine URL auf deinem Server. Von da an kann jeder, der diese URL erfährt, ihr ebenfalls eine Nachricht mit „bezahlt“ schicken. Das ist das ganze Webhook-Problem in einer Szene.

Ein **Webhook** ist eine HTTP-Anfrage, meist ein `POST`, die ein Dienst an deine URL schickt, wenn etwas passiert. So nimmst du ihn sicher an: Berechne mit dem Geheimnis, das du mit dem Absender teilst, einen HMAC über den **rohen Anfrage-Body**, vergleiche ihn in konstanter Zeit mit dem Signatur-Header, weise alte oder wiederholte Zustellungen ab und handle erst dann. In diesem Mini-Projekt baust du diese Prüfungen und greifst sie selbst an.

## Webhook oder Polling?

Bei einem normalen Aufruf einer [API](@guide:what-is-api) fragt dein Programm und der Dienst antwortet. Um so von neuen Ereignissen zu erfahren, musst du immer wieder fragen; das heißt Polling. Ein Webhook dreht die Richtung um.

| | Eine API abfragen (Polling) | Einen Webhook empfangen |
| --- | --- | --- |
| Wer beginnt | Du | Der Absender |
| Du brauchst | Einen Scheduler | Eine öffentliche HTTPS-Adresse |
| Hauptrisiko | Unnötige Aufrufe, [Rate-Limits](@guide:rate-limit-429) | Gefälschte, doppelte oder verpasste Zustellungen |
| So holst du auf | Nächste Abfrage | Wiederholungen des Absenders oder ein Werkzeug zur erneuten Zustellung, falls angeboten |

In No-Code-Werkzeugen ist ein Webhook oft der Auslöser, der einen Workflow startet. Ist das dein Fall, beginne mit den Grundlagen der KI-Automatisierung und dem [Planer für die erste Automatisierung](@res:automation) und prüfe, welche Signaturprüfungen dein Werkzeug durchführt.

## So funktioniert die Signatur

Du und der Absender teilt ein Geheimnis. Der Absender schickt den Body durch HMAC mit SHA-256, mit dem Geheimnis als Schlüssel, und schreibt das Ergebnis in einen Header. Du wiederholst die Berechnung. Eine Übereinstimmung zeigt, dass der Absender das Geheimnis kannte und die signierten Bytes nicht verändert wurden. Die Signatur verbirgt den Inhalt nicht; diese Aufgabe übernimmt HTTPS.

Die Anbieter unterscheiden sich, übernimm also das exakte Rezept von der Seite deines Anbieters:

| Anbieter | Header | Was signiert wird |
| --- | --- | --- |
| [GitHub](https://docs.github.com/en/webhooks/using-webhooks/validating-webhook-deliveries) | `X-Hub-Signature-256`, Wert beginnt mit `sha256=` | Die Nutzlast |
| [Stripe](https://docs.stripe.com/webhooks) | `Stripe-Signature`, mit Einträgen `t=` und `v1=` | Zeitstempel, ein Punkt, dann der rohe Body |

Liefert der Anbieter eine offizielle Bibliothek, nimm sie lieber. Stripe empfiehlt seine eigenen Bibliotheken gegenüber einer manuellen Prüfung. Die Prüfung einmal selbst zu schreiben, ist trotzdem der schnellste Weg zu verstehen, was schiefgehen kann.

## Das Projekt: Was du baust

Unsere Demo nutzt einen eigenen Header, `t=<seconds>,v1=<hex>`, angelehnt an die Idee von Stripe. Sie ist **kein** direkt einsetzbarer Prüfer für irgendeinen Anbieter. Die Schritte der Reihe nach:

1. Fehlendes Geheimnis und zu großen Body ablehnen.
2. Den Header streng parsen: ein Zeitstempel, mindestens eine Signatur.
3. Den HMAC über die Bytes genau wie empfangen berechnen.
4. Mit `hmac.compare_digest` vergleichen.
5. Prüfen, ob der Zeitstempel innerhalb von fünf Minuten liegt.
6. Erst jetzt das JSON parsen und die Ereignis-ID lesen.
7. Neue Ereignisse genau einmal einreihen und schnell antworten.

## Der Code (lauffähig)

Python 3.9 oder neuer, nur Standardbibliothek, kein Netzwerk. Die Uhrzeit wird als Zahl übergeben, damit sich jeder Lauf gleich verhält. Die erste Prüfung reproduziert Testgeheimnis, Nutzlast und Signatur, die GitHub veröffentlicht.

```python
import hashlib
import hmac
import json
import re

TOLERANCE = 300          # seconds
MAX_BODY = 100_000       # bytes
SECRET = b"test-secret-only-for-this-demo"

def sign(secret, timestamp, body):
    message = str(timestamp).encode("ascii") + b"." + body
    return hmac.new(secret, message, hashlib.sha256).hexdigest()

def verify(secret, header, body, now):
    """Return None if the signature and age are fine, else the reason."""
    if not secret:
        return "server has no secret"
    if len(body) > MAX_BODY:
        return "body too large"
    stamps, signatures = [], []
    for part in (header or "")[:1000].split(","):
        name, _, value = part.strip().partition("=")
        if name == "t":
            stamps.append(value)
        elif name == "v1":
            signatures.append(value)
    if len(stamps) != 1 or not re.fullmatch(r"[0-9]{1,12}", stamps[0]) or not signatures:
        return "malformed header"
    expected = sign(secret, stamps[0], body).encode("ascii")
    if not any(hmac.compare_digest(expected, s.encode("utf-8", "replace")) for s in signatures):
        return "bad signature"
    if abs(now - int(stamps[0])) > TOLERANCE:
        return "timestamp outside tolerance"
    return None

def receive(header, body, now, seen, queue):
    """Return an HTTP status code. Slow work happens later, from the queue."""
    problem = verify(SECRET, header, body, now)
    if problem:
        print("  rejected:", problem)
        return 413 if problem == "body too large" else 401
    try:
        event = json.loads(body)
        event_id = event["id"]
    except (ValueError, KeyError, TypeError, RecursionError):
        return 400
    if not isinstance(event_id, str) or not event_id:
        return 400
    if event_id in seen:
        return 200               # already accepted: say OK, do nothing
    queue.append(event)
    seen.add(event_id)
    return 200

# Check the HMAC itself against the test values GitHub publishes.
github = hmac.new(b"It's a Secret to Everybody", b"Hello, World!", hashlib.sha256).hexdigest()
assert github == "757107ea0eb2509fc211221cce984b8a37570b6d7586c22c46f4379c8b043e17"
print("GitHub test vector: ok")

NOW = 1_800_000_000          # a fixed clock, so every run is the same
body = b'{"id": "evt_1", "type": "order.paid", "amount": 25}'
header = f"t={NOW},v1={sign(SECRET, NOW, body)}"
seen, queue = set(), []

def check(label, expected, head, data, now=NOW):
    status = receive(head, data, now, seen, queue)
    print(label, status)
    assert status == expected, label

def signed(data, stamp=NOW):
    return f"t={stamp},v1={sign(SECRET, stamp, data)}"

check("valid delivery", 200, header, body)
check("same delivery again", 200, header, body)
check("body changed", 401, header, body.replace(b"25", b"2500"))
check("re-serialised JSON", 401, header, json.dumps(json.loads(body), indent=2).encode())
check("old delivery replayed", 401, header, body, now=NOW + 301)
check("no header", 401, None, body)
check("non-ASCII signature", 401, f"t={NOW},v1=chữ-ký", body)
check("timestamp not a number", 401, "t=abc,v1=00", body)
check("two timestamps", 401, "t=1," + header, body)
check("old key plus new key", 200, f"t={NOW},v1=00,v1={sign(SECRET, NOW, body)}", body)
check("signed but not JSON", 400, signed(b"hello"), b"hello")
check("signed but no id", 400, signed(b"[1]"), b"[1]")
check("body too large", 413, header, b"x" * 100_001)
assert verify(b"", header, body, NOW) == "server has no secret"
assert len(queue) == 1
print("events queued:", len(queue))
```

Speichere ihn als `hook.py` und führe `python3 hook.py` aus. Ausgabe unseres Laufs am 2026-12-05:

```text
GitHub test vector: ok
valid delivery 200
same delivery again 200
  rejected: bad signature
body changed 401
  rejected: bad signature
re-serialised JSON 401
  rejected: timestamp outside tolerance
old delivery replayed 401
  rejected: malformed header
no header 401
  rejected: bad signature
non-ASCII signature 401
  rejected: malformed header
timestamp not a number 401
  rejected: malformed header
two timestamps 401
old key plus new key 200
signed but not JSON 400
signed but no id 400
  rejected: body too large
body too large 413
events queued: 1
```

## Die Ergebnisse lesen

**Body verändert.** Wird der Betrag geändert, passt die Signatur nicht mehr.

**Neu serialisiertes JSON.** Die Daten sind identisch, aber die Leerzeichen unterscheiden sich, also unterscheiden sich die Bytes. Auf diesen Fehler musst du bei Web-Frameworks achten: Sie parsen den Body für dich, und du signierst dann deine eigene umgeschriebene Fassung. Die Seite von Stripe sagt klar, dass der rohe Body gebraucht wird. Erst die Bytes lesen, dann prüfen, dann parsen.

**Signatur mit Nicht-ASCII-Zeichen.** Laut der [Dokumentation zu hmac](https://docs.python.org/3/library/hmac.html) akzeptiert `compare_digest` Text nur, wenn er aus ASCII besteht. Werden beide Seiten in Bytes kodiert, wird ein seltsamer Header abgewiesen, statt einen Fehler auszulösen. Verwende nicht `==`, das Zeitinformationen preisgeben kann.

**Alter Schlüssel plus neuer Schlüssel.** Der Header kann mehrere Signaturen enthalten, und eine passende genügt. Stripe beschreibt das beim Wechsel des Geheimnisses.

**Dieselbe Zustellung erneut.** Die Antwort ist 200, aber nichts wird eingereiht. Ein Duplikat ist für sich noch kein Angriff; mit einem Fehler zu antworten, lädt womöglich nur weitere Wiederholungen ein.

## Replay und Duplikate

Eine abgefangene Nachricht mit gültiger Signatur bleibt gültig, solange du das nicht begrenzt. Zwei Mittel helfen. Mit einem **signierten Zeitstempel** kannst du alte Nachrichten abweisen; die Bibliotheken von Stripe nutzen standardmäßig eine Toleranz von fünf Minuten, und eine Wiederholung bekommt einen frischen Zeitstempel. Ein **Verzeichnis verarbeiteter IDs** verhindert, dass dasselbe Ereignis zweimal wirkt.

Das Verfahren von GitHub signiert die Nutzlast ohne Zeitstempel. Die [Empfehlungen](https://docs.github.com/en/webhooks/using-webhooks/best-practices-for-using-webhooks) verweisen auf den Header `X-GitHub-Delivery`, der bei erneuter Zustellung gleich bleibt. Unsere Schlussfolgerung: Da die Signatur die Nutzlast abdeckt und nicht diesen Header, betrachte den Header als Hilfe gegen Duplikate und sorge außerdem dafür, dass die Aktion selbst gefahrlos wiederholbar ist, etwa indem du prüfst, ob die Bestellung schon als bezahlt markiert ist.

## Auf einem echten Server

`receive` versteht nur den obigen Demo-Header. Für GitHub, Stripe oder einen anderen echten Absender ersetzt du `verify` durch das Rezept oder die offizielle Bibliothek dieses Anbieters, sonst wird jede echte Zustellung abgewiesen. Übergib den Header-String und die unveränderten Body-Bytes sowie die aktuelle Zeit aus `int(time.time())`. Dann:

- Nur über HTTPS bereitstellen und beim Absender die Zertifikatsprüfung eingeschaltet lassen.
- Das Geheimnis aus der Umgebung oder einem Secret Store laden, nie aus dem Code. Siehe [Schlüssel sicher speichern](@guide:api-key-safety).
- Die Body-Größe beim Lesen begrenzen, nicht erst nachdem alles im Speicher liegt.
- Die Menge und die Liste im Speicher durch eine Datenbank und eine echte Warteschlange ersetzen. „ID vermerken“ und „einreihen“ sollen gemeinsam gelingen oder scheitern, mit einer Eindeutigkeitsbedingung auf der ID.
- Schnell antworten. GitHub erwartet eine 2xx-Antwort innerhalb von 10 Sekunden; Stripe verlangt sie vor langsamer Arbeit.
- Keinen öffentlichen Empfänger auf `http.server` bauen; die [Dokumentation](https://docs.python.org/3/library/http.server.html) sagt, dass es nicht für den Produktivbetrieb empfohlen wird.
- Ablehnungen mit Grund loggen, aber weder das Geheimnis noch die vollständige Nutzlast.

Manche Frameworks blockieren fremde `POST`-Anfragen mit einem Schutz gegen Cross-Site Request Forgery. Stripe weist darauf hin, dass du die Webhook-Route eventuell davon ausnehmen musst. Tu das nur für diese Route und nur mit aktiver Signaturprüfung.

## Was eine gültige Signatur nicht beweist

Sie macht den Inhalt nicht harmlos. Die Notiz eines Kunden in einem echten Ereignis ist weiterhin Text eines Fremden. Gibst du ihn an ein Modell weiter, lies über [Prompt Injection](@guide:prompt-injection) und halte riskante Aktionen hinter einer menschlichen Prüfung. Die [Checkliste zur sicheren KI-Nutzung](@res:safety) ist ein nützlicher zweiter Durchgang. Sind die Daten personenbezogen, lege fest, wie lange du sie aufbewahrst, und sage das in deiner Datenschutzerklärung.

Findest du einen Fehler in diesem Leitfaden, [sag uns Bescheid](@page:contact).

## Zur Vertiefung

**Die Reihenfolge ist nicht garantiert.** Stripe sagt, dass Ereignisse nicht unbedingt in der Reihenfolge ihrer Entstehung ankommen. Lass nicht zu, dass ein verspätetes „created“-Ereignis einen neueren Zustand „paid“ überschreibt. Im Zweifel hole das aktuelle Objekt über die API.

**Zustellungen gehen verloren.** Das Wiederholungsverhalten ist unterschiedlich. Stripe dokumentiert im Live-Modus automatische Wiederholungen mit exponentiellem Backoff über bis zu drei Tage; die Seite von GitHub sagt, dass du verpasste Webhooks nach einem Ausfall erneut zustellen lassen sollst. Geh nicht davon aus, dass dein Anbieter überhaupt wiederholt, bevor du seine Seite gelesen hast. Ein regelmäßiger Abgleichjob, der deine Datensätze mit denen des Anbieters vergleicht, ist ein vernünftiges Sicherheitsnetz.

**Warum HMAC und kein einfacher Hash?** Einen Body hashen kann jeder. Nur wer das Geheimnis besitzt, kann den passenden HMAC erzeugen. Das bedeutet auch, dass du selbst ihn erzeugen könntest; er belegt die Herkunft also zwischen zwei Parteien, nicht gegenüber Außenstehenden.

## Häufige Fragen

### Reicht ein geheimes Token in der URL?

Das ist schwächer. URLs landen leicht in Logs und Screenshots, und das Token sagt nichts darüber, ob der Body verändert wurde. Nutze Signaturen, wenn der Absender sie anbietet.

### Was, wenn mein Anbieter Webhooks nicht signiert?

Betrachte den Aufruf nur als Hinweis. Hole vor dem Handeln das echte Objekt mit deinen eigenen Zugangsdaten über die API des Anbieters und beschränke den Zugriff auf jede weitere Weise, die der Anbieter dokumentiert.

### Warum schlägt die Prüfung fehl, obwohl das Geheimnis stimmt?

Prüfe, ob du die rohen Bytes signierst, das Geheimnis für genau diesen Endpunkt und Modus verwendest, Zeitstempel oder Präfix so einbeziehst, wie der Anbieter es beschreibt, und Hex mit Hex vergleichst.

### Kann ich ohne öffentliche URL testen?

Ja. Das Skript oben braucht keine. Für echte Ereignisse bieten manche Anbieter Weiterleitungswerkzeuge wie die Stripe CLI, und Tunneling-Dienste können einen lokalen Port zum vorübergehenden Testen erreichbar machen.
