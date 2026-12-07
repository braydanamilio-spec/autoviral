---
id: rate-limit-429
title: Errore 429 API: retry con backoff in Python
description: Aspetta Retry-After, altrimenti usa backoff con jitter casuale e fermati sugli errori di quota. Una funzione di retry testata per le API LLM.
order: 209
category: agents-tools
tags: rate limit|HTTP 429|retry
tagkeys: rate-limit|http-429|retry
flow: Leggi stato e corpo>Si può riprovare?>Usa Retry-After>Altrimenti backoff con jitter>Fermati al budget
glance: Prima scelta=rispettare Retry-After|Ripiego=backoff esponenziale con jitter|Mai riprovare=errori di spesa o quota
anchors: rate limit 429|429 Too Many Requests API|backoff esponenziale Python|retry con backoff API LLM
sources: Claude: rate limits|https://platform.claude.com/docs/en/api/rate-limits;;Claude: errors and retries|https://platform.claude.com/docs/en/api/errors;;OpenAI: rate limits|https://developers.openai.com/api/docs/guides/rate-limits;;Gemini API: rate limits|https://aistudio.google.com/docs/rate-limits;;RFC 6585: status 429|https://www.rfc-editor.org/rfc/rfc6585#section-4;;RFC 9110: Retry-After|https://www.rfc-editor.org/rfc/rfc9110.html;;Python: urllib.error|https://docs.python.org/3/library/urllib.error.html
related: function-calling, caching, llm-tokens-per-second, agent-skills, tokens, agent-cost
level: Intermedio
value: Una funzione di retry testata con analisi di Retry-After, jitter, budget di tempo e rilevamento del limite di spesa, più una tabella che separa i diversi tipi di 429.
format: decision-tree
opening: question
date: 2027-01-27
publish_at: 2027-01-27T08:00
verified: 2026-12-05
code_test: run
approved: 2026-12-05 owner standing rule 2026-12-04: web articles publish when QA passes; translation reviewed by a separate AI agent (owner decision 2026-12-05 relayed by coordinating session: no native review)
---

Hai ricevuto `429 Too Many Requests` da un'API? **Aspetta, poi riprova un numero limitato di volte.** Se la risposta ha un'intestazione `Retry-After`, aspetta almeno quel tempo. Se non c'è, raddoppia un ritardo di base dopo ogni fallimento, aggiungi casualità e metti un tetto. Ma leggi prima il corpo dell'errore: alcuni 429 indicano un limite di spesa o di quota, e nessun numero di tentativi li risolve.

## Che cosa dice davvero il codice

La [RFC 6585](https://www.rfc-editor.org/rfc/rfc6585#section-4) definisce 429 come il caso in cui l'utente ha inviato troppe richieste in un dato intervallo. La risposta può includere `Retry-After`. Lo standard non dice come un server conta le richieste o ti identifica, quindi ogni API ha le sue regole.

Con le API dei modelli linguistici, «troppe» spesso non riguarda il numero di richieste. La [Claude API](https://platform.claude.com/docs/en/api/rate-limits) misura richieste, token di input e token di output al minuto. [OpenAI](https://developers.openai.com/api/docs/guides/rate-limits) elenca, tra gli altri, richieste e token al minuto e al giorno. [Gemini](https://aistudio.google.com/docs/rate-limits) di solito misura richieste al minuto, token di input al minuto e richieste al giorno, applicati per progetto e non per chiave API. Ti ferma il limite che raggiungi per primo.

Così dieci richieste molto lunghe possono essere limitate mentre cento brevi passano. [Che cosa sono i token](@guide:tokens) spiega l'unità, e il [contatore di token IA](/it/apps/ai-token-counter/) ti aiuta a stimare la dimensione del prompt.

## Decidi prima di riprovare

Scorri questa lista e fermati alla prima corrispondenza.

1. **Il corpo nomina un limite di spesa, quota o fatturazione?** Fermati e avvisa una persona.
2. **La risposta dice `Retry-After`?** Aspetta almeno quel tempo.
3. **L'errore è temporaneo (429, 500, 502, 503, 504, o il 529 di Claude)?** Backoff con jitter.
4. **Qualsiasi altra cosa, come 400, 401 o 403?** Correggi la richiesta o la chiave. Riprovare ripete l'errore.
5. **Finiti i tentativi o il tempo?** Rinuncia in modo pulito e conserva il lavoro per dopo.

| Che cosa vedi | Significato | Azione |
| --- | --- | --- |
| 429 con `Retry-After` | Limite di frequenza temporaneo | Aspetta, poi riprova |
| Claude `enforced_spend_limit_reached` | Tetto di spesa mensile del tier | Fermati; non viene inviato alcun `retry-after` |
| OpenAI `insufficient_quota` o `billing_hard_limit_reached` | Quota o fatturazione | Deve intervenire una persona |
| Claude `ramp_limit_exceeded` | L'uso è salito troppo bruscamente | Aspetta, poi aumenta gradualmente |
| OpenAI `slow_down` | La frequenza di richieste è salita troppo in fretta | Riduci il traffico, risali lentamente |
| Claude 529 `overloaded_error` | Servizio sovraccarico | Backoff; non è la tua quota |

Questi nomi vengono dalle pagine ufficiali, lette il 2026-12-05. Nota che il tetto di spesa di Claude e il suo normale limite di frequenza condividono il tipo di errore `rate_limit_error`; nella Messages API li distingue `error.details.error_code`.

## Una funzione di retry che puoi eseguire

Solo libreria standard. I sostituti di test sollevano veri oggetti `urllib.error.HTTPError` e il tempo è simulato, quindi gira offline e all'istante.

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

Salvala come `retry429.py` ed esegui `python3 retry429.py`. La nostra esecuzione del 2026-12-05 ha stampato:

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

Per il test, la funzione casuale restituisce sempre il limite superiore, così i numeri si ripetono. Nell'uso reale ogni attesa è diversa.

Per chiamare un'API vera, fai di `send` una funzione che esegue una chiamata `urllib.request.urlopen` con un `timeout` e restituisce il corpo analizzato. Python solleva [`HTTPError`](https://docs.python.org/3/library/urllib.error.html) con `code` e `headers`, ed è ciò che la funzione legge. Errori di rete e timeout sollevano altre eccezioni che questo esempio non intercetta; decidi tu se ripeterli è sicuro.

## Perché c'è ogni riga

- **`Retry-After` ha due forme.** La [RFC 9110](https://www.rfc-editor.org/rfc/rfc9110.html) consente un numero di secondi o una data HTTP. Il parser gestisce entrambe e ignora i valori senza senso.
- **Il suggerimento del server batte la tua formula.** L'esempio aspetta il tempo indicato più un po' di jitter, mai meno.
- **Il jitter distribuisce i client.** Se molti worker falliscono insieme e dormono tutti esattamente due secondi, tornano a scontrarsi insieme.
- **Due limiti, non uno.** Un numero massimo di tentativi e un budget di tempo totale. Se il server chiede un'ora, una richiesta web non dovrebbe restare appesa un'ora.
- **L'ultimo errore viene rilanciato.** Chi chiama vede lo stato reale invece di un vago «fallito». A quel punto il corpo è già stato letto, quindi salvalo dentro `error_codes` se vuoi registrarlo.

## Controlla il tuo SDK prima di aggiungere un ciclo

Molti SDK riprovano già da soli. Anthropic documenta che il suo SDK riprova due volte per impostazione predefinita, per errori di connessione, timeout, 408, 409, 429 e 500 o superiori, e che segue `retry-after` e `x-should-retry`. Se lo avvolgi in un tuo ciclo da cinque, una richiesta logica può diventare quindici. La guida di OpenAI dice la stessa cosa in termini generali: disattiva i retry dell'SDK oppure contali nei tuoi limiti.

I retry si accumulano anche tra i livelli. Una coda di lavori che riprova un worker che riprova un SDK moltiplica tutti e tre. Scegli un solo livello responsabile dei retry.

## Smetti di raggiungere il limite

Il backoff è recupero, non pianificazione della capacità.

- **Distribuisci le richieste.** La pagina di Claude dice che un limite al minuto può essere applicato su intervalli più brevi, quindi una raffica può fallire. Distribuisci il lavoro.
- **Limita la concorrenza.** Usa un numero piccolo e fisso di worker e condividi una sola vista del tempo di pausa.
- **Leggi le intestazioni della capacità residua.** Claude invia intestazioni `anthropic-ratelimit-*`; OpenAI invia `x-ratelimit-*`. Rallenta prima di arrivare a zero.
- **Invia meno token.** Accorcia la cronologia e i documenti inutilizzati. Nella Claude API, i token letti dalla cache non contano nel limite dei token di input per i limiti predefiniti; vedi [prompt caching](@guide:caching) e la [checklist sul caching](@res:caching).
- **Sposta il lavoro massivo fuori dal percorso live.** Le Batch API hanno limiti propri.
- **Chiedi un limite più alto** quando il traffico è reale e regolare.

Ricorda che le richieste fallite non sono capacità gratuita: OpenAI afferma che le richieste non riuscite contano nel tuo limite al minuto, quindi martellare l'endpoint peggiora le cose.

## Retry ed effetti collaterali

Ripetere una lettura è innocuo. Ripetere un'azione forse no. La RFC 9110 elenca PUT, DELETE e i metodi sicuri come idempotenti; POST non è tra questi. Un 429 di norma significa che la richiesta è stata rifiutata, ma un timeout ti lascia nel dubbio se il lavoro sia avvenuto.

Questo conta nei cicli degli agenti. Se un [agente che usa gli strumenti](@guide:function-calling) ha già inviato un'email e la richiesta successiva al modello restituisce 429, ripeti solo la richiesta al modello. Non riavviare l'intero ciclo inviando di nuovo l'email. Registra ciò che è stato fatto, usando una chiave di idempotenza se il servizio di destinazione la supporta.

## Quando non vale

Se una persona sta aspettando davanti allo schermo, lunghe attese sono un pessimo servizio. Mostra che il servizio è occupato e offri di riprovare. Se esegui lavori non presidiati, per esempio in un [primo flusso di automazione](@guide:automation), metti l'elemento fallito in una coda e avvisa qualcuno quando continua a fallire.

## Approfondimento

La documentazione di Claude dice che la sua API usa un **token bucket**: la capacità si ricarica in modo continuo fino al massimo invece di azzerarsi in momenti fissi. Un modello a ricarica premia il traffico regolare e punisce le raffiche.

Claude descrive anche i **ramp limit**, che possono restituire 429 mentre sei ancora sotto i limiti al minuto, perché l'uso è cresciuto bruscamente. Il consiglio è restare su un livello che funziona e poi alzarlo gradualmente.

Per i token di output, la stessa pagina dice che `max_tokens` non conta nel limite di output di Claude; contano solo i token realmente generati. Non dare per scontato che altri fornitori calcolino allo stesso modo.

Infine, registra ogni 429 con ora, modello, codice di errore, attesa scelta e id della richiesta, se presente. Contali per ora. Uno raro è normale; un flusso costante significa che il progetto ha bisogno di regolare il ritmo, non di più retry. Le esecuzioni lunghe degli agenti rendono tutto più probabile perché la cronologia cresce, come mostrato in [costo di un agente IA](@guide:agent-cost).

## Domande frequenti

### Quanto devo aspettare dopo un 429?

Usa `Retry-After` quando c'è. Senza, parti da circa un secondo, raddoppia ogni volta, aggiungi jitter casuale e metti un tetto sia alla singola attesa sia al totale. I numeri dell'esempio sono esempi, non regole dei fornitori.

### Perché ricevo 429 se invio poche richieste?

Forse hai raggiunto un limite di token o giornaliero, un limite sulle raffiche, un ramp limit o un limite di spesa o di quota. Il corpo e le intestazioni dell'errore di solito dicono quale.

### Creare un'altra chiave API aiuta?

Non dove i limiti si applicano all'organizzazione o al progetto. Claude li imposta a livello di organizzazione, Gemini per progetto e OpenAI per organizzazione e progetto.

### Devo riprovare all'infinito?

No. Limita i tentativi e il tempo totale, poi salva il lavoro e segnala il fallimento.

### 429 è la stessa cosa di 503 o 529?

No. 429 riguarda il tuo utilizzo. 503 e il 529 di Claude indicano un servizio temporaneamente non disponibile o sovraccarico. Entrambi si possono ritentare con backoff.
