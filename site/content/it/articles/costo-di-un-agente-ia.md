---
id: agent-cost
title: Costo di un agente IA: perché cresce e come stimarlo
description: Una formula e uno script Python che calcolano il prezzo di un'esecuzione di agente in base ai passi, con l'API di Claude, con e senza cache.
order: 202
category: agents-tools
tags: agente IA|costo API|prompt caching
tagkeys: ai-agent|cost|prompt-caching
flow: Conta i token fissi>Conta i token per passo>Scegli il numero di passi>Calcola con e senza cache>Imposta i limiti
glance: Causa di fondo=la cronologia viene reinviata a ogni passo|20 passi=595.000 token di input (ipotesi)|Primo rimedio=limitare i passi
anchors: costo di un agente IA|quanto costa eseguire un agente IA|calcolatore dei costi dell'API Claude|risparmio con il prompt caching
sources: Prezzi dell'API di Claude|https://platform.claude.com/docs/en/about-claude/pricing;;Claude: prompt caching|https://platform.claude.com/docs/en/build-with-claude/prompt-caching;;Claude: panoramica sull'uso degli strumenti|https://platform.claude.com/docs/en/agents-and-tools/tool-use/overview;;Claude: conteggio dei token|https://platform.claude.com/docs/en/build-with-claude/token-counting
related: agents, caching, claude-api-errors-and-cost, context, tokens
level: Intermedio
value: Un modello di costo eseguibile in base al numero di passi, una tabella per tre modelli Claude con e senza cache e le leve ordinate per effetto.
format: experiment
opening: number-from-a-source
date: 2026-12-08
publish_at: 2026-12-08T08:00
verified: 2026-12-06
code_test: run
approved: 2026-12-05 owner standing rule 2026-12-04: web articles publish when QA passes; translation reviewed by a separate AI agent (owner decision 2026-12-05 relayed by coordinating session: no native review)
---

Claude Sonnet 5.5 costa 2 dollari per milione di token di input e 10 dollari per milione di token di output ([pagina dei prezzi](https://platform.claude.com/docs/en/about-claude/pricing), consultata il 2026-12-06). Sembra poco. Eppure un'esecuzione di agente da 20 passi, con le ipotesi qui sotto, legge **595.000 token di input** e costa circa **1,29 dollari** senza cache, oppure **0,29 dollari** con la cache. Con cento esecuzioni al giorno la differenza è di circa 100 dollari.

È un calcolo basato su ipotesi dichiarate, non una fattura reale. Sotto trovi la formula per inserire i tuoi numeri. Per un modulo rapido usa lo [stimatore dei costi degli agenti](/it/apps/agent-cost-estimator/).

## Perché il conto cresce più in fretta dei passi

L'API non ricorda al posto tuo. A ogni passo un [agente](@guide:agents) reinvia le istruzioni di sistema, le definizioni degli strumenti e tutte le chiamate e i risultati precedenti. Il passo 20 paga per tutto ciò che viene dai 19 precedenti.

Sia `S` la parte fissa, `H` ciò che ogni passo aggiunge alla cronologia e `n` il numero di passi. Token di input totali:

```text
n × S + H × n × (n − 1) / 2
```

Il secondo termine cresce con il quadrato. Con `S` = 6.000 e `H` = 2.500: 5 passi leggono 55.000 token, 20 passi ne leggono 595.000, 40 passi 2.190.000. Raddoppiare i passi da 20 a 40 moltiplica l'input per circa 3,7.

## Le ipotesi

| Impostazione | Valore | Da dove viene il tuo numero reale |
| --- | --- | --- |
| Prompt di sistema e strumenti | 6.000 token | [Conteggio dei token](https://platform.claude.com/docs/en/build-with-claude/token-counting) prima dell'invio |
| Risultato dello strumento per passo | 2.000 token | Conteggio dei token, oppure la crescita dell'input totale tra i passi meno l'output precedente |
| Output per passo | 500 token | Il campo `usage` |
| Cache | Scritture da 5 minuti, ogni passo entro 5 minuti | Campi di lettura e scrittura della cache in `usage` |

Anche le definizioni degli strumenti sono token di input. La pagina dei prezzi indica inoltre un prompt di sistema per l'uso degli strumenti aggiunto dall'API, per esempio 286 token su Sonnet 5.5 con `auto`. Lo contiamo dentro i 6.000.

## Prezzi usati qui

USD per milione di token, dalla [pagina dei prezzi di Anthropic](https://platform.claude.com/docs/en/about-claude/pricing) al 2026-12-06:

| Modello | Input | Scrittura in cache da 5 minuti | Lettura dalla cache | Output |
| --- | --- | --- | --- | --- |
| Claude Haiku 5.5 (prompt fino a 100.000 token) | 0,10 | 0,125 | 0,01 | 0,50 |
| Claude Sonnet 5.5 | 2 | 2,50 | 0,10 | 10 |
| Claude Opus 5.5 | 4 | 5 | 0,20 | 20 |

Come indica la pagina dei prezzi, la lettura dalla cache costa 0,05 volte il prezzo dell'input su Sonnet 5.5 e Opus 5.5 e 0,1 volte su Haiku 5.5. Haiku 5.5 ha una fascia più alta per i prompt oltre 100.000 token (0,50 dollari di input, 2,50 dollari di output). Una lunga esecuzione di agente può superarla facilmente.

## Fai i conti

Salva come `agent_cost.py`, modifica `SYSTEM`, `PER_STEP`, `OUT` e i passi nel ciclo `(5, 20, 40)`, poi esegui `python3 agent_cost.py`.

```python
PRICES = {  # USD per 1M tokens: input, 5-minute cache write, cache read, output
    "Claude Haiku 5.5": (0.10, 0.125, 0.01, 0.50),
    "Claude Sonnet 5.5": (2.00, 2.50, 0.10, 10.00),
    "Claude Opus 5.5": (4.00, 5.00, 0.20, 20.00),
}

SYSTEM, PER_STEP, OUT = 6000, 2000, 500

def run(model, steps, system=SYSTEM, per_step=PER_STEP, out=OUT, cache=False):
    price_in, price_write, price_read, price_out = PRICES[model]
    total = tokens_in = 0
    history = 0
    for step in range(steps):
        prompt = system + history
        tokens_in += prompt
        if not cache:
            total += prompt * price_in
        else:
            new = prompt if step == 0 else per_step + out
            total += new * price_write + (prompt - new) * price_read
        total += out * price_out
        history += out + per_step
    return total / 1_000_000, tokens_in

for model in PRICES:
    for steps in (5, 20, 40):
        plain, tokens = run(model, steps)
        cached, _ = run(model, steps, cache=True)
        if model == "Claude Haiku 5.5" and SYSTEM + (steps - 1) * (PER_STEP + OUT) > 100_000:
            print(f"{model:18} {steps:2} steps: prompt passes 100k tokens, higher Haiku tier applies")
            continue
        print(f"{model:18} {steps:2} steps: {tokens:>9,} input tokens  no cache ${plain:.4f}  cache ${cached:.4f}")
```

Il nostro output, in USD per esecuzione:

| Modello | 5 passi | 20 passi | 40 passi |
| --- | --- | --- | --- |
| Haiku 5.5, senza cache / con cache | 0,0067 / 0,0036 | 0,0645 / 0,0171 | oltre 100.000 token, altra fascia |
| Sonnet 5.5, senza cache / con cache | 0,135 / 0,069 | 1,290 / 0,288 | 4,580 / 0,667 |
| Opus 5.5, senza cache / con cache | 0,270 / 0,138 | 2,580 / 0,576 | 9,160 / 1,335 |

Su Sonnet 5.5 a 40 passi, con la cache si spende quasi 7 volte meno. A 5 passi solo circa 2 volte, perché c'è poco da rileggere.

## Le leve, in ordine

1. **Limita i passi.** Metti `max_steps` nel ciclo. Ferma un agente bloccato.
2. **Attiva il [prompt caching](@guide:caching).** Tieni invariato l'inizio del prompt: un timestamp in cima alle istruzioni basta a romperlo. Vedi la [documentazione](https://platform.claude.com/docs/en/build-with-claude/prompt-caching) per lunghezza minima e durata.
3. **Sfoltisci i risultati degli strumenti.** Restituisci le 20 righe pertinenti, non l'intero file. `H` sta nel termine al quadrato.
4. **Riassumi la cronologia vecchia** quando la [finestra di contesto](@guide:context) si riempie, accettando che dopo la cache venga riscritta.
5. **Abbina modello e compito.** Classificazione o estrazione possono andare a un modello più economico, dopo aver misurato la qualità. Vedi [come scegliere un modello di IA](@guide:choosing-an-ai-model).

Verifica rapida della leva 3 con la formula: ridurre i risultati degli strumenti da 2.000 a 500 token su 20 passi porta l'input da 595.000 a 310.000, quasi la metà.

## Misura prima di fidarti

Ogni risposta dell'API ha un campo `usage`. Registra per ogni esecuzione: passi, token di input, scritture in cache, letture dalla cache, token di output. Se le letture dalla cache sono zero dal secondo passo in poi, la cache non sta funzionando.

Confronta la stima con i log dopo 20-50 esecuzioni reali. La dispersione conta più della media: poche esecuzioni da 60 passi possono essere gran parte del conto.

## Approfondimento

Il modello tralascia alcune cose: le scritture in cache da 1 ora costano di più e gli strumenti lato server aggiungono tariffe (la pagina dei prezzi indica la ricerca web a 10 dollari ogni 1.000 ricerche, più i token). Ci sono poi i tentativi ripetuti dopo gli errori e i [token di ragionamento](https://platform.claude.com/docs/en/build-with-claude/thinking), attivi per impostazione predefinita su questi tre modelli e fatturati come output (i 500 token di output per passo devono includerli). Se l'intervallo tra i passi supera la durata della cache, paghi per riscriverla.

Letture correlate: [che cosa sono i token](@guide:tokens), [ti serve un agente](@guide:agents) e il [calcolatore del prompt caching](/it/apps/prompt-caching-calculator/).

## Domande frequenti

### Gli agenti dentro un'app in abbonamento costano allo stesso modo?

No. Questo articolo calcola l'API a consumo per token. Gli abbonamenti hanno limiti e regole propri.

### Conta di più l'input o l'output?

L'output costa 5 volte di più per token sui modelli sopra, ma un agente a più passi legge molto. Nell'esecuzione Sonnet da 20 passi senza cache, l'input vale 1,19 dollari e l'output 0,10 dollari.

### La cache peggiora le risposte?

La cache riutilizza testo del prompt già elaborato e non cambia ciò che invii. Il lavoro sta nel mantenere identico il prefisso.

### Come evito una fattura a sorpresa?

Fissa limiti di passi e token nel codice, un limite di spesa nella console dell'API e un avviso quando un'esecuzione supera la soglia che scegli.
