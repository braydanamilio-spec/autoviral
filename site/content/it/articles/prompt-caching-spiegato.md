---
id: caching
title: Mini-progetto prompt caching: vedi le cache hit in 45 min
description: Simula una cache dei prompt offline, trova cosa rompe il prefisso, calcola il punto di pareggio e conferma le hit con i campi usage di una chiamata API.
date: 2026-11-20
order: 3
resource: caching
related: tokens, context, claude-code
value: Un simulatore offline della fatturazione della cache di prefisso (durata di 5 minuti o 1 ora, quattro schemi di traffico), una tabella del punto di pareggio per diversi moltiplicatori di lettura e uno strumento di confronto dei prefissi, tutti eseguiti da noi.
verified: 2026-12-04
updated: 2026-12-08
code_test: run
sources: Anthropic, Prompt caching|https://platform.claude.com/docs/en/build-with-claude/prompt-caching;;OpenAI, Prompt caching|https://developers.openai.com/api/docs/guides/prompt-caching;;Google Gemini API, Context caching|https://aistudio.google.com/docs/caching;;Anthropic, Context windows|https://platform.claude.com/docs/en/build-with-claude/context-windows
format: mini-project
opening: quote-from-docs
---

La documentazione di Anthropic dice in sostanza (la parafrasi è nostra) che l'API può ripartire da un prefisso memorizzato del tuo prompt invece di elaborarlo di nuovo, e che il report di utilizzo mostra quanto è stato scritto e quanto è stato letto. È facile annuire leggendo. La domanda più difficile è se *il tuo* traffico ne trarrà davvero vantaggio, perché la stessa funzione può abbassare la fattura o alzarla.

Questo mini-progetto parte quindi offline. In circa 45 minuti simuli una cache, calcoli il tuo punto di pareggio, costruisci un piccolo strumento che trova ciò che rompe una hit e solo dopo (se vuoi) spendi pochi centesimi per confermarlo su una vera API. I passi da 1 a 3 richiedono solo Python 3. Se usi soltanto app di chat, il caching non lo controlli tu, ma la regola sull'ordine dei contenuti ti aiuta comunque a strutturare i prompt lunghi.

## Il modello mentale in un paragrafo

Un modello elabora il suo input a ogni richiesta. Se un lungo blocco di istruzioni, migliaia di [token](@guide:tokens), è identico in mille domande al giorno, quel lavoro viene ripetuto mille volte. Il prompt caching conserva per un tempo limitato il **prefisso** già elaborato. Una richiesta successiva che inizia con esattamente lo stesso contenuto lo rilegge a una tariffa più bassa. Scrivere la voce in cache può costare più dell'input ordinario, quindi una cache che nessuno legge è una perdita. La risposta viene prodotta nello stesso modo: cambiano solo l'elaborazione e la fatturazione.

## Passo 1: il punto di pareggio, prima di qualsiasi codice su un server

Considera il prezzo del prefisso alla tariffa base di input pari a 1. I moltiplicatori pubblicati da Anthropic (controllati il 2026-12-04) sono 1.25 per una scrittura da 5 minuti, 2 per una scrittura da 1 ora e 0.1 per una lettura, con tariffe di lettura più basse su alcuni modelli più recenti (0.05 e 0.025). Conta quante richieste servono prima che il caching diventi più economico, supponendo che ogni richiesta dopo la prima sia una hit.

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

Con la scrittura da 5 minuti, la seconda richiesta ripaga già il costo. Con la scrittura da 1 ora ne serve una terza. Questo riguarda solo il prefisso in cache, non la parte che cambia né l'output.

## Passo 2: simula il tuo traffico

Il punto di pareggio presuppone le hit. Le hit reali dipendono dagli intervalli tra le richieste. Questa **simulazione** segue le regole della documentazione di Anthropic: la durata viene rinnovata a ogni utilizzo della voce e si misura dall'inizio della richiesta. Ipotesi: un solo prefisso stabile, richieste espresse in minuti dall'inizio, ogni richiesta parte esattamente all'orario indicato e non ci sono espulsioni per altri motivi.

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

Questa tabella è l'intera decisione. Con traffico fitto entrambe le durate funzionano e vince la scrittura più economica. Con una richiesta ogni 8 minuti, la cache da 5 minuti viene scritta 20 volte e **costa più di nessuna cache**, mentre quella da 1 ora costa molto meno. Con una richiesta ogni 90 minuti perdono entrambe. Sostituisci le liste con i timestamp dei tuoi log.

## Passo 3: trova cosa rompe il prefisso

Il confronto parte dall'inizio assoluto e Anthropic costruisce il prefisso in quest'ordine: prima gli strumenti, poi il system, poi i messaggi. Una differenza all'inizio rovina tutto ciò che segue. Questa funzione confronta due richieste e mostra dove divergono.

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

I caratteri sono un ripiego: i provider confrontano token o blocchi di contenuto, non caratteri. Conta la forma del risultato. Nei progetti reali mantieni quest'ordine:

```
[ stable ]   tool definitions
[ stable ]   system instructions, reference documents, examples
[ changing ] timestamps, user data, the current question
```

## Passo 4 (facoltativo): conferma su una vera API

Questa parte **non** l'abbiamo eseguita (serve la tua chiave API). Segue la struttura della richiesta mostrata nella documentazione di Anthropic. Installa `anthropic`, imposta `ANTHROPIC_API_KEY` nell'ambiente, sostituisci il segnaposto con il nome di un modello attuale ed eseguila due volte entro cinque minuti.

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

Aspettati un numero grande al primo posto alla prima esecuzione e un numero grande al secondo posto alla successiva. Secondo la documentazione, `input_tokens` conta solo ciò che viene dopo l'ultimo breakpoint, quindi il totale reale dell'input è la somma di tutti e tre.

Se le letture restano a zero:

1. Il prefisso supera il minimo del modello? Anthropic indica da 512 a 4.096 token a seconda del modello, e i prompt più corti vengono elaborati senza caching e senza alcun errore.
2. Esegui il confronto del passo 3 su due richieste reali.
3. Sono cambiati nomi, descrizioni o parametri degli strumenti? Questo invalida l'intera cache.
4. Tra le chiamate è passato più tempo della durata?
5. Hai inviato richieste in parallelo? Una voce diventa disponibile solo dopo l'inizio della prima risposta.
6. `cache_control` è sull'ultimo blocco che resta identico, non su un blocco che cambia?

## Approfondimento

**Limiti che sorprendono.** Su Anthropic puoi impostare fino a 4 breakpoint, e la ricerca torna indietro al massimo di 20 blocchi da ciascuno, quindi una conversazione che tra due scritture cresce di più di così può non trovare la hit. Le cache non sono condivise tra organizzazioni.

**Altri provider (controllati il 2026-12-04).** La [guida](https://developers.openai.com/api/docs/guides/prompt-caching) di OpenAI descrive un minimo di 1.024 token per GPT-5.6 e successivi, una tariffa di scrittura di 1.25x per una durata predefinita di 30 minuti, letture a 0.1x o 0.05x a seconda del modello e `cached_tokens` nell'usage. La [documentazione di Gemini](https://aistudio.google.com/docs/caching) di Google descrive un caching implicito senza sovrapprezzo di scrittura, un minimo di 4.096 token sui modelli Gemini 3 e 4, e afferma che la conservazione è al meglio delle possibilità, senza alcun risparmio garantito.

**Dove si inserisce.** Il caching è una leva fra tante. Prompt più brevi, il [recupero](@guide:rag) al posto di documenti interi e la cronologia riassunta riducono ciò che invii. I token in cache occupano comunque la [finestra di contesto](@guide:context). Uno schema comune è un [prompt di sistema](@guide:system-prompts) in cache seguito dal materiale che cambia. Anche strumenti di programmazione come [Claude Code](@guide:claude-code) dipendono da un inizio stabile.

**Privacy.** Il contenuto in cache resta comunque un tuo dato. Leggi le condizioni di conservazione e non mettere mai segreti di singoli utenti in un prefisso condiviso.

**Quando questo NON vale.** Prompt sotto il minimo, richieste isolate e traffico molto diradato. Non abbiamo misurato alcuna latenza, quindi non facciamo affermazioni nostre sulla latenza.

Usa la [checklist gratuita sul prompt caching](@res:caching) per controllare un prompt prima di metterlo in produzione.

**Fonti (controllate il 2026-12-04)**

- [Anthropic: Prompt caching](https://platform.claude.com/docs/en/build-with-claude/prompt-caching)
- [OpenAI: Prompt caching](https://developers.openai.com/api/docs/guides/prompt-caching)
- [Google Gemini API: Context caching](https://aistudio.google.com/docs/caching)
- [Anthropic: Context windows](https://platform.claude.com/docs/en/build-with-claude/context-windows)

## Domande frequenti

### Il prompt caching cambia le risposte che ricevo?

Cambia il modo in cui l'input viene elaborato e fatturato, non ciò che viene chiesto al modello.

### Quanto dura un prompt in cache?

Dipende dal provider e dal modello: 5 minuti o 1 ora su Anthropic, con altre impostazioni predefinite altrove. Controlla la documentazione aggiornata.

### Il caching equivale al fatto che il modello si ricorda di me?

No. È un'ottimizzazione temporanea per contenuti identici, non una memoria di te.

### Il caching può far salire la mia fattura?

Sì, dove le scritture costano di più e le voci scadono prima che qualcuno le legga, come mostra la riga degli 8 minuti qui sopra.
