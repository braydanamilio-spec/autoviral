---
id: webhook
title: Cos'è un webhook? Verificare la firma in sicurezza
description: Un webhook è un servizio che chiama il tuo URL quando succede qualcosa. Crea un ricevitore sicuro in Python: firma HMAC, corpo grezzo, replay e doppioni.
order: 229
category: workflows
tags: webhook|firma HMAC|sicurezza informatica
tagkeys: webhook|hmac|security
flow: Accade un evento>Il mittente firma il corpo>Verifichi i byte grezzi>Controlli età e ID evento>Metti in coda, poi rispondi 2xx
glance: Verifica prima=di fare parsing o agire|Confronta con=hmac.compare_digest|Gestisci anche=replay e duplicati
anchors: cos'è un webhook|verificare la firma di un webhook|webhook HMAC Python|attacco replay sui webhook
sources: GitHub: validating webhook deliveries|https://docs.github.com/en/webhooks/using-webhooks/validating-webhook-deliveries;;GitHub: best practices for webhooks|https://docs.github.com/en/webhooks/using-webhooks/best-practices-for-using-webhooks;;Stripe: receive events in your webhook endpoint|https://docs.stripe.com/webhooks;;Python: hmac module|https://docs.python.org/3/library/hmac.html;;Python: http.server module|https://docs.python.org/3/library/http.server.html
related: api-key-safety, automation, n8n-pricing-api-community, rate-limit-429, prompt-injection
level: Intermedio
value: Un ricevitore testato, solo libreria standard, che controlla il vettore di test pubblicato da GitHub e poi prova offline manomissione, replay, duplicati, header malformati e rotazione delle chiavi.
format: mini-project
opening: situation
date: 2027-03-02
publish_at: 2027-03-02T08:00
verified: 2026-12-05
code_test: run
approved: 2026-12-05 owner standing rule 2026-12-04: web articles publish when QA passes; translation reviewed by a separate AI agent (owner decision 2026-12-05 relayed by coordinating session: no native review)
---

Il sistema ordini del tuo negozio deve sapere nel momento esatto in cui un pagamento va a buon fine, quindi dai al servizio di pagamento un URL sul tuo server. Da quel momento chiunque venga a sapere quell'URL può mandargli a sua volta un messaggio che dice "pagato". Ecco tutto il problema dei webhook in una sola scena.

Un **webhook** è una richiesta HTTP, di solito una `POST`, che un servizio invia al tuo URL quando succede qualcosa. Per accettarlo in sicurezza: calcola un HMAC del **corpo grezzo della richiesta** con il segreto che condividi con il mittente, confrontalo in tempo costante con l'header della firma, rifiuta le consegne vecchie o ripetute e solo allora agisci. In questo mini progetto costruisci quei controlli e li attacchi tu stesso.

## Webhook o polling?

Con una normale chiamata a un'[API](@guide:what-is-api), il tuo programma chiede e il servizio risponde. Per scoprire così nuovi eventi devi continuare a chiedere: si chiama polling. Un webhook inverte la direzione.

| | Interrogare un'API (polling) | Ricevere un webhook |
| --- | --- | --- |
| Chi inizia | Tu | Il mittente |
| Ti serve | Uno scheduler | Un indirizzo HTTPS pubblico |
| Rischio principale | Chiamate sprecate, [limiti di frequenza](@guide:rate-limit-429) | Consegne contraffatte, ripetute o perse |
| Come recuperi | Interrogazione successiva | Nuovi tentativi del mittente o uno strumento di riconsegna, se offerto |

Negli strumenti no-code, un webhook è spesso il trigger che avvia un workflow. Se è il tuo caso, parti dalle [basi dell'automazione con l'IA](@guide:automation) e dal [primo piano di automazione](@res:automation), poi controlla quali verifiche della firma esegue il tuo strumento.

## Come funziona la firma

Tu e il mittente condividete un segreto. Il mittente passa il corpo in HMAC con SHA-256, usando quel segreto come chiave, e mette il risultato in un header. Tu ripeti il calcolo. Una corrispondenza dimostra che il mittente conosceva il segreto e che i byte firmati non sono stati modificati. Non nasconde il contenuto: di quello si occupa HTTPS.

I fornitori differiscono, quindi copia la ricetta esatta dalla pagina del tuo fornitore:

| Fornitore | Header | Che cosa viene firmato |
| --- | --- | --- |
| [GitHub](https://docs.github.com/en/webhooks/using-webhooks/validating-webhook-deliveries) | `X-Hub-Signature-256`, il valore inizia con `sha256=` | Il payload |
| [Stripe](https://docs.stripe.com/webhooks) | `Stripe-Signature`, con le voci `t=` e `v1=` | Timestamp, un punto, poi il corpo grezzo |

Quando il fornitore distribuisce una libreria ufficiale, preferiscila. Stripe raccomanda le proprie librerie rispetto a un controllo manuale. Scrivere il controllo a mano una volta resta comunque il modo più rapido per capire che cosa può andare storto.

## Il progetto: che cosa costruirai

La nostra demo usa un header proprio, `t=<seconds>,v1=<hex>`, modellato sull'idea di Stripe. **Non** è un verificatore pronto all'uso per alcun fornitore. I passaggi in ordine:

1. Rifiuta un segreto mancante e un corpo troppo grande.
2. Fai un parsing rigoroso dell'header: un timestamp, almeno una firma.
3. Calcola l'HMAC sui byte esattamente come ricevuti.
4. Confronta con `hmac.compare_digest`.
5. Controlla che il timestamp sia entro cinque minuti.
6. Solo ora fai il parsing del JSON e leggi l'ID dell'evento.
7. Metti in coda i nuovi eventi una sola volta e rispondi in fretta.

## Il codice (eseguibile)

Python 3.9 o successivo, solo libreria standard, nessuna rete. L'orologio viene passato come numero, così ogni esecuzione si comporta allo stesso modo. Il primo controllo riproduce il segreto di prova, il payload e la firma che GitHub pubblica.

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

Salvalo come `hook.py` ed esegui `python3 hook.py`. Output della nostra esecuzione del 2026-12-05:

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

## Leggi i risultati

**Corpo modificato.** Alterare l'importo rompe la firma.

**JSON riserializzato.** I dati sono identici, ma la spaziatura differisce, quindi differiscono i byte. È l'errore da tenere d'occhio nei framework web: fanno il parsing del corpo per te, e tu poi firmi la tua versione riscritta. La pagina di Stripe dice chiaramente che serve il corpo grezzo. Prima leggi i byte, poi verifica, poi fai il parsing.

**Firma non ASCII.** Secondo la [documentazione di hmac](https://docs.python.org/3/library/hmac.html), `compare_digest` accetta testo solo se è ASCII. Codificare entrambi i lati in byte fa sì che un header strano venga rifiutato invece di sollevare un errore. Non usare `==`, che può lasciar trapelare informazioni sui tempi.

**Vecchia chiave più nuova chiave.** L'header può contenere diverse firme, e ne basta una che corrisponda. Stripe lo descrive durante la rotazione del segreto.

**Stessa consegna ripetuta.** Restituisce 200 ma non mette nulla in coda. Un duplicato di per sé non è un attacco; rispondere con un errore potrebbe solo provocare altri tentativi.

## Replay e duplicati

Un messaggio intercettato con una firma valida resta valido se non lo limiti. Aiutano due strumenti. Un **timestamp firmato** permette di rifiutare i messaggi vecchi; le librerie di Stripe usano per impostazione predefinita una tolleranza di cinque minuti, e un nuovo tentativo riceve un timestamp fresco. Un **registro degli ID elaborati** impedisce che lo stesso evento agisca due volte.

Lo schema di GitHub firma il payload senza timestamp. Le sue [buone pratiche](https://docs.github.com/en/webhooks/using-webhooks/best-practices-for-using-webhooks) indicano l'header `X-GitHub-Delivery`, che resta uguale in caso di riconsegna. La nostra deduzione: poiché la firma copre il payload e non quell'header, considera l'header un aiuto contro i duplicati e rendi anche l'azione stessa sicura da ripetere, per esempio controllando se l'ordine è già segnato come pagato.

## Metterlo su un server vero

`receive` capisce solo l'header dimostrativo qui sopra. Per GitHub, Stripe o un altro mittente reale, sostituisci `verify` con la ricetta o la libreria ufficiale di quel fornitore, altrimenti ogni consegna autentica verrà rifiutata. Passale la stringa dell'header e i byte del corpo intatti, con l'ora corrente da `int(time.time())`. Poi:

- Servi solo su HTTPS e lascia attivi i controlli del certificato sul mittente.
- Carica il segreto dall'ambiente o da un archivio dei segreti, mai dal codice. Vedi [conservare le chiavi in sicurezza](@guide:api-key-safety).
- Limita la dimensione del corpo mentre leggi, non dopo aver caricato tutto in memoria.
- Sostituisci l'insieme e la lista in memoria con un database e una coda vera. Fai in modo che "registra l'ID" e "metti in coda" riescano o falliscano insieme, con un vincolo di unicità sull'ID.
- Rispondi in fretta. GitHub si aspetta una risposta 2xx entro 10 secondi; Stripe la richiede prima del lavoro lento.
- Non costruire un ricevitore pubblico su `http.server`; la sua [documentazione](https://docs.python.org/3/library/http.server.html) dice che non è raccomandato per la produzione.
- Registra i rifiuti con il motivo, ma non il segreto né il payload completo.

Alcuni framework bloccano le richieste `POST` esterne con la protezione dalla cross-site request forgery. Stripe avverte che potresti dover esentare la rotta del webhook. Fallo solo per quella rotta, e solo con il controllo della firma attivo.

## Che cosa non dimostra una firma valida

Non rende innocuo il contenuto. La nota di un cliente dentro un evento autentico è pur sempre testo scritto da uno sconosciuto. Se lo passi a un modello, leggi come funziona la [prompt injection](@guide:prompt-injection) e tieni le azioni rischiose dietro un controllo umano. La [checklist per l'uso sicuro dell'IA](@res:safety) è un utile secondo passaggio. Se i dati sono personali, decidi per quanto li conservi e dillo nella tua informativa sulla privacy.

Se trovi un errore in questa guida, [faccelo sapere](@page:contact).

## Approfondimento

**L'ordine non è garantito.** Stripe dice che gli eventi potrebbero non arrivare nell'ordine in cui sono stati generati. Non lasciare che un evento "created" in ritardo sovrascriva uno stato "paid" più recente. Nel dubbio, recupera l'oggetto attuale dall'API.

**Le consegne perse capitano.** Il comportamento dei nuovi tentativi varia. Stripe documenta tentativi automatici con backoff esponenziale fino a tre giorni in modalità live; la pagina di GitHub ti dice di riconsegnare i webhook persi dopo un'interruzione. Non dare per scontato che il tuo fornitore riprovi finché non hai letto la sua pagina. Un job periodico di riconciliazione che confronta i tuoi record con quelli del fornitore è una rete di sicurezza sensata.

**Perché HMAC e non un semplice hash?** Chiunque può calcolare l'hash di un corpo. Solo chi detiene il segreto può produrre l'HMAC corrispondente. Significa anche che potresti produrlo tu stesso, quindi prova l'origine tra due parti, non davanti a un estraneo.

## Domande frequenti

### Basta un token segreto nell'URL?

È una protezione più debole. Gli URL tendono a finire nei log e negli screenshot, e il token non dice nulla sul fatto che il corpo sia stato modificato. Usa le firme quando il mittente le offre.

### E se il mio fornitore non firma i webhook?

Tratta la chiamata solo come un indizio. Prima di agire, recupera l'oggetto reale dall'API del fornitore con le tue credenziali, e limita l'accesso con tutti gli altri mezzi che il fornitore documenta.

### Perché la verifica fallisce anche se il segreto è giusto?

Controlla di firmare i byte grezzi, di usare il segreto di quello specifico endpoint e di quella modalità, di includere il timestamp o il prefisso come descrive il fornitore e di confrontare esadecimale con esadecimale.

### Posso fare prove senza un URL pubblico?

Sì. Lo script qui sopra non ne ha bisogno. Per gli eventi reali, alcuni fornitori offrono strumenti di inoltro, come la Stripe CLI, e i servizi di tunneling possono esporre una porta locale per test temporanei.
