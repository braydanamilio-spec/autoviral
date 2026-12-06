---
id: what-is-api
title: Was ist eine API? Verständlich erklärt für KI-Nutzer
description: Eine API lässt ein Programm ein anderes um etwas bitten. Anfragen, Schlüssel, Statuscodes und Kosten, dazu eine Python-Demo, die offline läuft.
order: 228
category: basics
tags: API|HTTP|KI-Tools
tagkeys: api|http|ai-tools
flow: Dein Programm>Anfrage mit Schlüssel>Server prüft sie>Antwort mit Status>Dein Code liest sie
glance: API=ein Vertrag zwischen Programmen|Anfrage=Methode, Adresse, Header, Body|Schlüssel=wie ein Passwort behandeln
anchors: was ist eine API|API einfach erklärt|KI API-Schlüssel|wie funktioniert eine API
sources: MDN: API (glossary)|https://developer.mozilla.org/en-US/docs/Glossary/API;;MDN: Overview of HTTP|https://developer.mozilla.org/en-US/docs/Web/HTTP/Guides/Overview;;MDN: HTTP status codes|https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Status;;Claude API overview|https://platform.claude.com/docs/en/api/overview;;Claude Help Center: why the API is billed separately|https://support.claude.com/en/articles/9876003-i-have-a-paid-claude-subscription-pro-max-team-or-enterprise-plans-why-do-i-have-to-pay-separately-to-use-the-claude-api-and-console
related: api-key-safety, tokens, n8n-pricing-api-community, function-calling, automation
level: Einsteiger
value: Erklärt eine API anhand der Entscheidungen, vor denen Nutzer von KI-Tools stehen (Chat-App oder API, Schlüssel, Abrechnung), mit einer Offline-Demo zu Anfrage und Antwort, die neun Fehlerfälle abdeckt.
format: explainer-deep
opening: question
date: 2027-02-22
publish_at: 2027-02-22T09:00
verified: 2026-12-05
code_test: run
approved: 2026-12-05 owner standing rule 2026-12-04: web articles publish when QA passes; translation reviewed by a separate AI agent (owner decision 2026-12-05 relayed by coordinating session: no native review)
---

Warum verlangt ein Tool, dass du einen „API-Schlüssel“ einfügst, obwohl du schon ein funktionierendes Chat-Konto hast? Weil es zwei verschiedene Türen sind. Eine **API** (Application Programming Interface, Programmierschnittstelle) ist die Tür für Software: ein Regelwerk, mit dem ein Programm ein anderes um etwas bitten kann und eine vorhersehbare Antwort bekommt. Das Chatfenster ist die Tür für Menschen. Der Schlüssel sagt dem Dienst, welches Konto an der Software-Tür klopft.

In der Praxis heißt die Nutzung einer KI-API: Dein Programm schickt eine **Anfrage** (Request) über das Web, der Dienst prüft den Schlüssel, erledigt die Arbeit und schickt eine **Antwort** (Response) mit Statuscode und Daten zurück. Der Rest dieser Anleitung nimmt diesen Satz auseinander.

## Die Idee ohne Fachjargon

[Das MDN-Glossar](https://developer.mozilla.org/en-US/docs/Glossary/API) beschreibt eine API als Funktionen und Regeln innerhalb eines Programms, über die andere Software mit ihm interagieren kann, im Gegensatz zu einem Menschen, der den Bildschirm benutzt. Es nennt sie auch einen einfachen Vertrag.

„Vertrag“ ist das nützliche Wort. Der Anbieter legt fest, worum du bitten darfst, in welcher Form und was zurückkommt. Du musst nicht wissen, wie die Arbeit im Inneren erledigt wird. Solange beide Seiten den Vertrag einhalten, kann der Anbieter sein Innenleben ändern, und dein Programm funktioniert weiter.

Der Begriff ist weiter gefasst als Webdienste. Ein Browser bietet APIs für die Kamera oder deinen Standort. Wenn KI-Tools „API“ sagen, meinen sie meist eine **Web-API**: Der Vertrag wird genutzt, indem Nachrichten über HTTP gesendet werden, dasselbe Protokoll, mit dem dein Browser Seiten lädt.

## Chat-App oder API?

| Frage | Chat-App | API |
| --- | --- | --- |
| Wer bedient sie | Du, per Tastatur | Dein Programm oder ein Tool, das für dich handelt |
| Was du sendest | Eine Nachricht | Strukturierte Daten, meist JSON |
| Was zurückkommt | Text auf dem Bildschirm | Daten, die dein Code lesen kann |
| Was dich identifiziert | Ein Login | Ein Schlüssel oder Zugriffstoken |
| Gut für | Nachdenken, Entwürfe, einmalige Fragen | Dieselbe Aufgabe wiederholen, Systeme verbinden |

Geh nicht davon aus, dass ein Chat-Abo die API-Nutzung abdeckt. Für Claude sagt [der Hilfeartikel von Anthropic](https://support.claude.com/en/articles/9876003-i-have-a-paid-claude-subscription-pro-max-team-or-enterprise-plans-why-do-i-have-to-pay-separately-to-use-the-claude-api-and-console), dass die kostenpflichtigen Tarife und die Console getrennte Produkte sind und die API separat abgerechnet wird; er sagt auch, dass einige Tarife monatliche API-Guthaben enthalten. Andere Anbieter haben eigene Bedingungen, lies also die Preisseite, bevor du etwas verbindest.

## Was in einer Anfrage steckt

[Die HTTP-Übersicht von MDN](https://developer.mozilla.org/en-US/docs/Web/HTTP/Guides/Overview) listet die Bestandteile auf. In Alltagssprache:

- **Methode:** die Art der Aktion. `GET` liest meist etwas; `POST` sendet Daten zur Verarbeitung.
- **Adresse (URL):** welcher Dienst und welche Funktion. Die Adresse einer Funktion heißt oft Endpunkt (Endpoint).
- **Header:** Beschriftungen auf dem Umschlag, etwa wer du bist und in welchem Format der Inhalt vorliegt.
- **Body:** der Inhalt selbst, zum Beispiel dein Text und die Einstellungen, als JSON geschrieben.

Ein echtes Beispiel für den Vertrag: [Die Übersicht zur Claude API](https://platform.claude.com/docs/en/api/overview) nennt die Basisadresse `api.anthropic.com`, führt `POST /v1/messages` zum Senden von Nachrichten auf und benennt die Header, die eine direkte HTTP-Anfrage braucht, darunter eine Anmeldeinformation, `anthropic-version` und `content-type`. Offizielle Client-Bibliotheken (SDKs) ergänzen die meisten davon für dich.

JSON ist einfach Text mit benannten Feldern, etwa `{"text": "hello"}`. Soll die Antwort eines Modells selbst einer festen Form folgen, ist das ein eigenes Thema: siehe [zuverlässiges JSON von einem LLM](@guide:structured-output).

## Was zurückkommt

Eine Antwort enthält einen **Statuscode**, Header und meist einen Body. Lies zuerst den Code. Die Bedeutungen folgen [der Statuscode-Referenz von MDN](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Status):

| Code | Bedeutung | Dein erster Schritt |
| --- | --- | --- |
| 200 | Die Anfrage war erfolgreich | Den Body lesen |
| 400 | Der Server verarbeitet eine fehlerhaft aufgebaute Anfrage nicht | Body und Felder prüfen |
| 401 | Nicht authentifiziert | Prüfen, ob der Schlüssel vorhanden und korrekt ist |
| 403 | Bekannt, aber nicht erlaubt | Die Berechtigungen des Kontos prüfen |
| 404 | Ressource nicht gefunden | Die Adresse prüfen |
| 429 | Zu viele Anfragen in einem Zeitraum | Langsamer werden; siehe [429-Fehler behandeln](@guide:rate-limit-429) |
| 500 | Der Server ist auf ein unerwartetes Problem gestoßen | Warten, dann begrenzt oft erneut versuchen |

Eine 200 bedeutet, dass der Austausch funktioniert hat. Sie bedeutet nicht, dass eine KI-Antwort stimmt. Prüfe wichtige Aussagen, denn Modelle können [Dinge erfinden](@guide:hallucination).

## Probiere es offline aus (lauffähig)

Dieses Skript braucht Python 3.9 oder neuer, kein Netzwerk und keinen echten Schlüssel. Es baut ein echtes Anfrageobjekt, sendet es aber nie. Eine Funktion namens `fake_server` spielt die Gegenseite und „fasst zusammen“, indem sie den ersten Satz zurückgibt. Es ist keine KI beteiligt: Es geht darum, den Vertrag zu sehen.

```python
import json
from urllib.parse import urlsplit
from urllib.request import Request

DEMO_KEY = "demo-key-not-real"
MAX_BODY = 10_000

def fake_server(request):
    """Plays the server: reads one request, returns (status, dict). No network."""
    url = urlsplit(request.full_url)
    if url.path != "/v1/summaries":
        return 404, {"error": "no such endpoint"}
    if request.get_method() != "POST":
        return 405, {"error": "use POST"}
    if request.get_header("Authorization") != "Bearer " + DEMO_KEY:
        return 401, {"error": "missing or wrong key"}
    raw = request.data or b""
    if len(raw) > MAX_BODY:
        return 413, {"error": "body too large"}
    try:
        body = json.loads(raw)
    except (ValueError, RecursionError):
        return 400, {"error": "body is not valid JSON"}
    text = body.get("text") if isinstance(body, dict) else None
    if not isinstance(text, str) or not text.strip():
        return 400, {"error": "field 'text' must be a non-empty string"}
    first = text.strip().split(".")[0]
    return 200, {"summary": first, "characters_in": len(text)}

def build(text, key=DEMO_KEY, path="/v1/summaries", method="POST", raw=None):
    data = raw if raw is not None else json.dumps({"text": text}).encode("utf-8")
    headers = {"Authorization": "Bearer " + key, "Content-Type": "application/json"}
    return Request("https://api.example.com" + path, data=data, headers=headers, method=method)

request = build("An API is a contract. The rest is detail.")
print(request.get_method(), request.full_url)
status, reply = fake_server(request)
print(status, reply)
assert status == 200 and reply["summary"] == "An API is a contract"

cases = [
    ("wrong key", build("hi", key="oops"), 401),
    ("wrong path", build("hi", path="/v1/summary"), 404),
    ("wrong method", build("hi", method="GET"), 405),
    ("broken JSON", build("", raw=b'{"text": '), 400),
    ("not an object", build("", raw=b'["hi"]'), 400),
    ("empty text", build("   "), 400),
    ("number as text", build(42), 400),
    ("bad bytes", build("", raw=b"\xff\xfe\x00"), 400),
    ("too large", build("x" * 20_000), 413),
]
for name, bad_request, expected in cases:
    status, reply = fake_server(bad_request)
    assert status == expected, (name, status, reply)
    print(f"{name}: {status} {reply['error']}")
```

Speichere es als `try_api.py` und führe `python3 try_api.py` aus. Ausgabe unseres Laufs am 2026-12-05:

```text
POST https://api.example.com/v1/summaries
200 {'summary': 'An API is a contract', 'characters_in': 41}
wrong key: 401 missing or wrong key
wrong path: 404 no such endpoint
wrong method: 405 use POST
broken JSON: 400 body is not valid JSON
not an object: 400 field 'text' must be a non-empty string
empty text: 400 field 'text' must be a non-empty string
number as text: 400 field 'text' must be a non-empty string
bad bytes: 400 body is not valid JSON
too large: 413 body too large
```

Ändere jeweils nur eine Sache und sage den Code vor dem Ausführen voraus. Die Assertions stoppen das Skript, wenn sich ein Fall nicht mehr wie beschrieben verhält. Beachte die Reihenfolge der Prüfungen: Adresse, Methode, Schlüssel, Größe, dann Inhalt. Echte Dienste wählen ihre eigene Reihenfolge und eigene Codes, folge also ihrer Dokumentation.

## Schlüssel, Kosten und Limits

Ein API-Schlüssel wirkt wie ein Passwort, das Geld ausgeben kann. Halte ihn aus Screenshots, geteilten Dokumenten, Frontend-Code und Git heraus. Unsere Anleitung zum [sicheren Speichern von API-Schlüsseln](@guide:api-key-safety) erklärt, wo er hingehört und was nach einem Datenleck zu tun ist.

KI-APIs werden üblicherweise nach der verarbeiteten Textmenge abgerechnet, gezählt in [Tokens](@guide:tokens). Der [Token-Spickzettel](@res:tokens) hilft dir beim Schätzen. Anbieter begrenzen außerdem, wie schnell du anfragen darfst und bei manchen, wie viel du ausgeben kannst; die oben verlinkte Claude-Übersicht erwähnt beide Arten von Limits.

Was immer du in eine Anfrage packst, verlässt deinen Computer. Bevor du Kunden- oder personenbezogene Daten sendest, lies die Datenbedingungen des Anbieters und geh die [Checkliste für sichere KI-Nutzung](@res:safety) durch.

## Wo dir APIs begegnen, ohne dass du Code schreibst

Automatisierungstools verbinden Apps über deren APIs und verstecken die Anfrage hinter einem Formular. Wenn ein solches Tool nach einem Schlüssel fragt, ruft es den Dienst über dein Konto auf. Der Einsteigerleitfaden zur KI-Automatisierung zeigt, wie die Schritte zusammenpassen.

KI-Modelle können auch dein Programm bitten, eine Funktion auszuführen, die ihrerseits eine API aufrufen kann. Das ist [Function Calling](@guide:function-calling). Und [MCP](@guide:mcp) ist ein gemeinsames Protokoll, um KI-Anwendungen mit Tools und Daten zu verbinden, damit nicht jede Verbindung von Grund auf neu erfunden werden muss.

Es gibt auch die umgekehrte Richtung. Bei einer API fragt dein Programm. Bei einem Webhook ruft der andere Dienst dich an, wenn etwas passiert.

## Wann du keine API brauchst

Wenn du eine Aufgabe ein paar Mal im Monat erledigst und jede Antwort selbst liest, reicht meist eine Chat-App. Eine API bringt einen Schlüssel mit, den du schützen musst, eine Rechnung, die du im Auge behalten musst, und Fehler, die du behandeln musst. Sie lohnt sich, wenn dieselbe Art von Eingabe immer wieder ankommt oder das Ergebnis direkt in ein anderes System gehen muss.

## Zur Vertiefung

Viele Web-APIs werden als REST oder RESTful beschrieben, so wie Anthropic die eigene beschreibt. Informell bedeutet das: Ressourcen haben Adressen, und du handelst mit HTTP-Methoden auf ihnen. Es ist ein Entwurfsstil, keine Garantie, dass sich zwei APIs ähneln.

Drei Details zählen, sobald dein Code unbeaufsichtigt läuft. **Timeouts:** Lege fest, wie lange gewartet wird. **Wiederholungen (Retries):** Einen Lesevorgang zu wiederholen ist meist harmlos, aber ein wiederholter `POST` kann die Arbeit doppelt ausführen und doppelt berechnen. Prüfe, ob der Anbieter eine Möglichkeit dokumentiert, eine Wiederholung zu kennzeichnen. **Versionen:** Manche APIs verlangen, dass du eine Version angibst, wie es der Header `anthropic-version` tut, damit sich das Verhalten nicht unbemerkt unter dir ändert.

Große Ergebnisse werden oft in Seiten aufgeteilt. Die Claude-Übersicht beschreibt Listen-Endpunkte, die eine Seite und einen Cursor für die nächste zurückgeben. Wenn in deinem Bericht Zeilen zu fehlen scheinen, suche nach der Paginierung, bevor du die Daten verdächtigst.

## Häufige Fragen

### Ist eine API dasselbe wie eine Website?

Nein. Eine Website liefert Seiten, die Menschen lesen. Eine Web-API liefert Daten für Programme. Ein Unternehmen bietet oft beides an, mit getrennten Regeln.

### Muss ich programmieren können, um eine API zu nutzen?

Nicht immer. Viele Tools verlangen nur, dass du einen Schlüssel einfügst. Statuscodes lesen zu können und zu wissen, welche Daten du sendest, hilft trotzdem, wenn etwas schiefgeht.

### Darf ich einen API-Schlüssel mit Kollegen teilen?

Besser nicht. Gib jeder Person oder jedem Tool einen eigenen Schlüssel, wo der Anbieter das erlaubt, damit du einen widerrufen kannst, ohne die anderen lahmzulegen.

### Warum hat meine Anfrage gestern funktioniert und schlägt heute fehl?

Lies zuerst den Statuscode und die Fehlermeldung. Häufige Stellen zum Nachsehen sind ein abgelaufener oder widerrufener Schlüssel, ein Rate-Limit oder Ausgabenlimit, eine geänderte Adresse oder ein geänderter Modellname und ein Problem auf Seiten des Anbieters.
