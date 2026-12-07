---
id: what-is-api
title: Cos'è un'API? Guida semplice per chi usa strumenti IA
description: Un'API permette a un programma di chiedere qualcosa a un altro. Richieste, chiavi, codici di stato e costi, con una demo Python che gira offline.
order: 228
category: basics
tags: API|HTTP|strumenti IA
tagkeys: api|http|ai-tools
flow: Il tuo programma>Richiesta con chiave>Il server la controlla>Risposta con stato>Il tuo codice la legge
glance: API=un contratto tra programmi|Richiesta=metodo, indirizzo, intestazioni, corpo|Chiave=trattala come una password
anchors: cos'è un'API|API spiegata ai principianti|chiave API IA|come funziona un'API
sources: MDN: API (glossary)|https://developer.mozilla.org/en-US/docs/Glossary/API;;MDN: Overview of HTTP|https://developer.mozilla.org/en-US/docs/Web/HTTP/Guides/Overview;;MDN: HTTP status codes|https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Status;;Claude API overview|https://platform.claude.com/docs/en/api/overview;;Claude Help Center: why the API is billed separately|https://support.claude.com/en/articles/9876003-i-have-a-paid-claude-subscription-pro-max-team-or-enterprise-plans-why-do-i-have-to-pay-separately-to-use-the-claude-api-and-console
related: api-key-safety, tokens, n8n-pricing-api-community, function-calling, automation
level: Principiante
value: Spiega un'API attraverso le scelte che affronta chi usa strumenti IA (app di chat o API, chiavi, fatturazione), con una demo offline di richiesta e risposta che copre nove casi di errore.
format: explainer-deep
opening: question
date: 2027-02-22
publish_at: 2027-02-22T08:00
verified: 2026-12-05
code_test: run
approved: 2026-12-05 owner standing rule 2026-12-04: web articles publish when QA passes; translation reviewed by a separate AI agent (owner decision 2026-12-05 relayed by coordinating session: no native review)
---

Perché uno strumento ti chiede di incollare una "chiave API" quando hai già un account di chat che funziona? Perché sono due porte diverse. Un'**API** (interfaccia di programmazione delle applicazioni) è la porta per il software: un insieme di regole che permette a un programma di chiedere qualcosa a un altro programma e ottenere una risposta prevedibile. La finestra di chat è la porta per le persone. La chiave dice al servizio quale account sta bussando alla porta del software.

In pratica, usare un'API di IA significa che il tuo programma invia una **richiesta** sul web, il servizio controlla la chiave, fa il lavoro e restituisce una **risposta** con un codice di stato e dei dati. Il resto di questa guida smonta quella frase.

## L'idea, senza gergo

[Il glossario MDN](https://developer.mozilla.org/en-US/docs/Glossary/API) descrive un'API come funzionalità e regole dentro un programma che permettono ad altro software di interagire con esso, a differenza di una persona che usa lo schermo. La definisce anche un semplice contratto.

"Contratto" è la parola utile. Il fornitore stabilisce cosa puoi chiedere, in quale forma e cosa torna indietro. Non serve sapere come il lavoro viene svolto all'interno. Finché entrambe le parti rispettano il contratto, il fornitore può cambiare i meccanismi interni e il tuo programma continua a funzionare.

Il termine è più ampio dei servizi web. Un browser offre API per la fotocamera o la tua posizione. Quando gli strumenti IA dicono "API", di solito intendono una **API web**: il contratto si usa inviando messaggi su HTTP, lo stesso protocollo che il browser usa per caricare le pagine.

## App di chat o API?

| Domanda | App di chat | API |
| --- | --- | --- |
| Chi la usa | Tu, scrivendo | Il tuo programma, o uno strumento che agisce per te |
| Che cosa invii | Un messaggio | Dati strutturati, di solito JSON |
| Che cosa torna | Testo sullo schermo | Dati che il tuo codice può leggere |
| Che cosa ti identifica | Un login | Una chiave o un token di accesso |
| Adatta a | Ragionare, abbozzare, domande occasionali | Ripetere lo stesso lavoro, collegare sistemi |

Non dare per scontato che un abbonamento alla chat copra l'uso dell'API. Per Claude, [l'articolo di assistenza di Anthropic](https://support.claude.com/en/articles/9876003-i-have-a-paid-claude-subscription-pro-max-team-or-enterprise-plans-why-do-i-have-to-pay-separately-to-use-the-claude-api-and-console) dice che i piani a pagamento e la Console sono prodotti separati e che l'API è fatturata a parte; dice anche che alcuni piani includono crediti API mensili. Altri fornitori stabiliscono condizioni proprie, quindi leggi la pagina dei prezzi prima di collegare qualsiasi cosa.

## Che cosa c'è dentro una richiesta

[La panoramica HTTP di MDN](https://developer.mozilla.org/en-US/docs/Web/HTTP/Guides/Overview) elenca le parti. In parole quotidiane:

- **Metodo:** il tipo di azione. `GET` di solito legge qualcosa; `POST` invia dati da elaborare.
- **Indirizzo (URL):** quale servizio e quale funzione. L'indirizzo di ogni funzione è spesso chiamato endpoint.
- **Intestazioni (headers):** le etichette sulla busta, per esempio chi sei e in che formato è il contenuto.
- **Corpo (body):** il contenuto vero e proprio, per esempio il tuo testo e le impostazioni, scritto in JSON.

Un esempio reale del contratto: [la panoramica dell'API di Claude](https://platform.claude.com/docs/en/api/overview) indica l'indirizzo base `api.anthropic.com`, elenca `POST /v1/messages` per inviare messaggi e nomina le intestazioni necessarie a una richiesta HTTP diretta, tra cui una credenziale, `anthropic-version` e `content-type`. Le librerie client ufficiali (SDK) ne aggiungono la maggior parte per te.

JSON è semplicemente testo con campi nominati, come `{"text": "hello"}`. Se vuoi che la risposta stessa di un modello segua una forma fissa, è un argomento a parte: vedi [JSON affidabile da un LLM](@guide:structured-output).

## Che cosa torna indietro

Una risposta porta un **codice di stato**, intestazioni e di solito un corpo. Leggi prima il codice. Questi significati seguono [il riferimento MDN sui codici di stato](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Status):

| Codice | Significato | La prima mossa |
| --- | --- | --- |
| 200 | La richiesta è riuscita | Leggi il corpo |
| 400 | Il server non elabora una richiesta malformata | Controlla corpo e campi |
| 401 | Non autenticato | Verifica che la chiave ci sia e sia corretta |
| 403 | Riconosciuto, ma non autorizzato | Controlla i permessi dell'account |
| 404 | Risorsa non trovata | Controlla l'indirizzo |
| 429 | Troppe richieste in un periodo | Rallenta; vedi [gestire gli errori 429](@guide:rate-limit-429) |
| 500 | Il server ha incontrato un problema imprevisto | Aspetta, poi riprova un numero limitato di volte |

Un 200 significa che lo scambio ha funzionato. Non significa che una risposta dell'IA sia vera. Controlla le affermazioni importanti, perché i modelli possono [inventare cose](@guide:hallucination).

## Provalo offline (eseguibile)

Questo script richiede Python 3.9 o successivo, senza rete e senza una chiave vera. Costruisce un oggetto richiesta autentico ma non lo invia mai. Una funzione chiamata `fake_server` fa la parte dell'altro lato e "riassume" restituendo la prima frase. Non c'è nessuna IA: lo scopo è vedere il contratto.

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

Salvalo come `try_api.py` ed esegui `python3 try_api.py`. Output della nostra esecuzione del 2026-12-05:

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

Cambia una cosa alla volta e prevedi il codice prima di eseguire. Le asserzioni fermeranno lo script se un caso smette di comportarsi come descritto. Nota l'ordine dei controlli: indirizzo, metodo, chiave, dimensione, poi contenuto. I servizi reali scelgono ordine e codici propri, quindi segui la loro documentazione.

## Chiavi, costi e limiti

Una chiave API funziona come una password che può spendere denaro. Tienila fuori da screenshot, documenti condivisi, codice front-end e Git. La nostra guida su [come conservare le chiavi API in sicurezza](@guide:api-key-safety) spiega dove metterla e cosa fare dopo una fuga.

Le API di IA sono di solito fatturate in base alla quantità di testo elaborato, contata in [token](@guide:tokens). La [Guida rapida ai token](@res:tokens) ti aiuta a stimare. I fornitori limitano anche la velocità con cui puoi fare chiamate e, in alcuni casi, quanto puoi spendere; la panoramica di Claude citata sopra menziona entrambi i tipi di limite.

Tutto ciò che metti in una richiesta lascia il tuo computer. Prima di inviare dati di clienti o dati personali, leggi le condizioni sui dati del fornitore e segui la [checklist per un uso sicuro dell'IA](@res:safety).

## Dove incontri le API senza scrivere codice

Gli strumenti di automazione collegano le app attraverso le loro API e nascondono la richiesta dietro un modulo. Quando uno di questi strumenti chiede una chiave, chiamerà il servizio con il tuo account. La [guida per principianti all'automazione con l'IA](@guide:automation) mostra come si incastrano i passaggi.

I modelli di IA possono anche chiedere al tuo programma di eseguire una funzione, che a sua volta può chiamare un'API. Questo è il [function calling](@guide:function-calling). E [MCP](@guide:mcp) è un protocollo condiviso per collegare le applicazioni di IA a strumenti e dati, così non serve inventare ogni collegamento da zero.

Esiste anche la direzione inversa. Con un'API è il tuo programma a chiedere. Con un [webhook](@guide:webhook) è l'altro servizio a chiamare te quando succede qualcosa.

## Quando non ti serve un'API

Se svolgi un compito poche volte al mese e leggi tu ogni risposta, un'app di chat di solito basta. Un'API aggiunge una chiave da proteggere, una bolletta da tenere d'occhio ed errori da gestire. Comincia a ripagare quando lo stesso tipo di input arriva di continuo, o quando il risultato deve andare direttamente in un altro sistema.

## Approfondimento

Molte API web sono descritte come REST o RESTful, come Anthropic descrive la propria. In modo informale significa che le risorse hanno indirizzi e che agisci su di esse con i metodi HTTP. È uno stile di progettazione, non una garanzia che due API si somiglino.

Tre dettagli contano quando il tuo codice gira senza sorveglianza. **Timeout:** decidi quanto aspettare. **Nuovi tentativi:** ripetere una lettura è di solito innocuo, ma ripetere un `POST` può far eseguire il lavoro, e farlo pagare, due volte. Controlla se il fornitore documenta un modo per segnalare una ripetizione. **Versioni:** alcune API chiedono di indicare una versione, come fa l'intestazione `anthropic-version`, così il comportamento non cambia a tua insaputa.

I risultati voluminosi sono spesso divisi in pagine. La panoramica di Claude descrive endpoint di elenco che restituiscono una pagina e un cursore per la successiva. Se nel tuo report sembrano mancare righe, cerca la paginazione prima di sospettare dei dati.

## Domande frequenti

### Un'API è la stessa cosa di un sito web?

No. Un sito web restituisce pagine da leggere per le persone. Un'API web restituisce dati per i programmi. Spesso un'azienda offre entrambi, con regole separate.

### Devo saper programmare per usare un'API?

Non sempre. Molti strumenti chiedono solo di incollare una chiave. Saper leggere i codici di stato e sapere quali dati stai inviando aiuta comunque quando qualcosa non va.

### Posso condividere una chiave API con un collega?

Meglio di no. Dai a ogni persona o strumento una chiave propria dove il fornitore lo consente, così puoi revocarne una senza bloccare le altre.

### Perché la mia richiesta ieri funzionava e oggi fallisce?

Leggi prima il codice di stato e il messaggio di errore. I punti tipici da controllare sono una chiave scaduta o revocata, un limite di frequenza o di spesa, un indirizzo o un nome di modello cambiato e un problema dal lato del fornitore.
