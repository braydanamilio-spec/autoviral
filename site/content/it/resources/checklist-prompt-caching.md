---
id: caching
title: Esperimento sul prompt caching: i conti dei costi e una prova che puoi eseguire
description: Il prompt caching conviene? Conti svolti per un prompt da 8.000 token: 10 richieste costano 19.200 unità invece di 82.000, ma richieste distanziate costano il 24% in più.
date: 2026-11-20
updated: 2026-12-02
verified: 2026-12-02
format: experiment
tags: prompt caching | costo | esperimento | punto di pareggio | API di LLM | prefisso
value: Un calcolo dei costi svolto con ipotesi dichiarate e prezzi simbolici, il punto di pareggio, il caso in cui la cache fa perdere e una prova in tre esecuzioni per verificare da solo gli accessi alla cache.
image: /img/resources/prompt-caching-checklist.svg
image_alt: Confronto a barre del costo relativo di 10 richieste: 82.000 unità senza cache, 19.200 con la cache entro cinque minuti, 102.000 quando le richieste sono troppo distanziate.
---

La cache non è denaro regalato. Con i moltiplicatori documentati da Anthropic, dieci richieste che condividono un prefisso da 8.000 token costano circa **19.200 unità invece di 82.000** se arrivano entro la durata della cache. Le stesse dieci richieste, distanziate di più di cinque minuti, costano **102.000**, cioè il 24% in più rispetto a non usare affatto la cache. Questa pagina mostra i conti, poi un esperimento in tre esecuzioni per confermarli sui tuoi prompt.

![Costo relativo di dieci richieste con e senza cache|82.000 senza cache, 19.200 con la cache nella finestra, 102.000 quando le richieste sono troppo distanziate](/img/resources/prompt-caching-checklist.svg)

## La domanda e l'ipotesi

**Domanda.** Per un prompt con un lungo prefisso stabile, con quale schema di richieste la cache abbassa il conto e quando lo alza?

**Ipotesi.** La cache conviene quando almeno due richieste riutilizzano lo stesso prefisso prima che la cache scada, e fa perdere quando ogni richiesta paga il sovrapprezzo di scrittura e non ottiene mai un riutilizzo.

Non abbiamo chiamato nessuna API per verificarlo. I numeri qui sotto sono aritmetica a partire da moltiplicatori documentati. La terza sezione ti dà le esecuzioni per misurarlo da solo.

## Ipotesi di partenza (tutte dichiarate, tutte modificabili)

Dalla [documentazione sul prompt caching](https://platform.claude.com/docs/en/build-with-claude/prompt-caching) di Anthropic, come l'abbiamo letta il 2026-12-02:

- Scrivere nella cache predefinita da 5 minuti costa **1,25 volte** il prezzo base dell'input. L'opzione da 1 ora costa **2 volte**.
- Leggere dalla cache costa **0,1 volte** il prezzo base dell'input per la maggior parte dei modelli. Alcuni modelli indicano un moltiplicatore di lettura più basso (0,05 o 0,025), quindi controlla il tuo.
- La durata predefinita è di 5 minuti, rinnovata senza costi aggiuntivi a ogni uso del contenuto in cache.
- I prompt sotto una lunghezza minima non vengono messi in cache e non viene restituito alcun errore. Il minimo dipende dal modello (la pagina indica 512, 1.024, 2.048 e 4.096 token per modelli diversi).

Il nostro scenario (illustrativo, non un benchmark):

- Prefisso stabile: T = 8.000 token (istruzioni, testo di riferimento, esempi).
- Parte nuova a ogni richiesta: 200 token (la domanda dell'utente).
- Token di output ignorati, perché la cache non li cambia.
- Misuriamo il costo in **unità di token** al prezzo base dell'input. Moltiplica per il prezzo per token per ottenere il denaro. I prezzi sono lasciati volutamente simbolici: prendili dalla pagina dei prezzi aggiornata del tuo fornitore.

## Esperimento 1: senza cache e con la cache entro la finestra

Dieci richieste, tutte entro 5 minuti.

| Caso | Calcolo | Unità di token |
| --- | --- | --- |
| Senza cache | 10 x (8.000 + 200) | 82.000 |
| Con cache, lettura 0,1 | scrittura 8.000 x 1,25 + 200, poi 9 x (8.000 x 0,1 + 200) | 10.200 + 9.000 = 19.200 |
| Con cache, lettura 0,05 | 10.200 + 9 x (400 + 200) | 15.600 |

Risparmio: 19.200 / 82.000 = 23,4% del costo originale, quindi **il 76,6% in meno**. Con una tariffa di lettura di 0,05, l'81% in meno.

**Punto di pareggio.** Il costo del prefisso con la cache dopo N richieste è `T x (1.25 + 0.1 x (N - 1))`; senza cache, `T x N`. Risolvi `1.25 + 0.1 (N - 1) < N`: N > 1,22. Quindi **la seconda richiesta è già in attivo**, se trova la cache.

## Esperimento 2: dove la cache fa perdere

Se le richieste arrivano a più di 5 minuti l'una dall'altra, ognuna trova una cache scaduta e paga di nuovo la scrittura.

| Caso | Calcolo | Unità di token |
| --- | --- | --- |
| Senza cache | 10 x 8.200 | 82.000 |
| Con cache, nessuna richiesta trova la cache | 10 x (8.000 x 1,25 + 200) | 102.000 |
| Cache da 1 ora, intervalli sotto l'ora | 8.000 x 2 + 200, poi 9 x (800 + 200) | 16.200 + 9.000 = 25.200 |

Traffico distanziato con la cache predefinita: **il 24,4% in più** rispetto a non usare la cache. L'opzione da 1 ora ha una scrittura più cara ma conviene se gli intervalli sono tra 5 e 60 minuti. Ricava i tuoi intervalli reali dai log prima di scegliere.

**Totale giornaliero.** Cinque raffiche di dieci richieste al giorno: senza cache 5 x 82.000 = 410.000 unità; con cache 5 x 19.200 = 96.000 unità. È lo stesso 76,6%, scalato sul tuo prezzo.

## Esperimento 3: eseguilo da solo in tre chiamate

Questo schema usa la Messages API di Anthropic. Non abbiamo eseguito qui questo codice esatto; controlla i nomi dei campi nella documentazione. Usa un prefisso più lungo del minimo del tuo modello.

```python
import anthropic
client = anthropic.Anthropic()
LONG_TEXT = open("reference.txt").read()   # your stable prefix

def ask(question, prefix=LONG_TEXT):
    r = client.messages.create(
        model="YOUR-MODEL", max_tokens=100,
        system=[{"type": "text", "text": prefix,
                 "cache_control": {"type": "ephemeral"}}],
        messages=[{"role": "user", "content": question}],
    )
    u = r.usage
    print(u.cache_creation_input_tokens, u.cache_read_input_tokens, u.input_tokens)

ask("Question one?")   # expect: write > 0, read = 0
ask("Question two?")   # expect: write = 0, read > 0
```

I tre numeri sono i token di scrittura nella cache, di lettura dalla cache e di input normale. Secondo la documentazione, l'input totale è la somma dei tre. Se scrittura e lettura sono entrambe 0, il prompt non è stato messo in cache.

Forma attesa della tabella dei risultati (compilala con i tuoi numeri):

| Esecuzione | Scrittura | Lettura | Input normale |
| --- | --- | --- | --- |
| 1: prima chiamata | circa T | 0 | circa 200 |
| 2: seconda chiamata, stesso prefisso | 0 | circa T | circa 200 |
| 3: seconda chiamata, con un timestamp aggiunto in cima | circa T | 0 | circa 200 |

L'esecuzione 3 mostra il classico errore: qualsiasi modifica nel prefisso fa ricalcolare tutto ciò che segue la prima differenza.

## Regole di struttura e perché funzionano

La cache riutilizza il **prefisso** di un prompt, quindi l'ordine conta.

```text
[ stable ]   system instructions
[ stable ]   reference documents
[ stable ]   examples
[ changing ] current question   <- only this part is new
```

- **Prima il contenuto stabile.** Perché: la cache confronta dall'inizio. Verifica: il numero di token letti è uguale alla dimensione della parte stabile.
- **Il contenuto che cambia per ultimo.** Perché: la domanda dell'utente è diversa ogni volta, quindi deve stare dopo la parte in cache.
- **Niente timestamp, nomi utente o ID casuali in cima.** Perché: un solo carattere cambiato all'inizio rompe la corrispondenza. Verifica: confronta con un diff i primi 500 caratteri di due richieste.
- **Strumenti, esempi e documenti sempre nello stesso ordine.** Perché: riordinare è una modifica.
- **Evita piccole modifiche di formulazione nella parte stabile.** Perché: ogni modifica forza una nuova scrittura al prezzo maggiorato.

## Errori comuni

- Attivare la cache per prompt usati una sola volta.
- Leggere solo il totale dei token di input, senza scrittura e lettura separate.
- Dare per scontato un riutilizzo quando il prompt è sotto la lunghezza minima.
- Mettere la data corrente nel prompt di sistema.
- Confrontare i fornitori dallo sconto in evidenza senza controllare i costi di scrittura e le durate.

## Approfondimento

**Altri fornitori.** La [guida al prompt caching](https://developers.openai.com/api/docs/guides/prompt-caching) di OpenAI descrive la cache come attiva per impostazione predefinita sui modelli supportati, con l'input in cache scontato di una quota che dipende dal modello. La [documentazione sulla cache di Gemini](https://aistudio.google.com/docs/caching) di Google descrive la cache implicita e quella esplicita che gestisci tu. La logica del punto di pareggio è la stessa; i numeri cambiano.

**Latenza.** La cache può anche ridurre il tempo al primo token per prefissi lunghi. Misuralo, non darlo per scontato.

**Raffiche parallele.** Se invii molte richieste identiche nello stesso istante, la prima potrebbe ancora star scrivendo la cache quando le altre partono. Non l'abbiamo provato; misuralo con la prova in tre chiamate prima di affidarti a questo comportamento.

**Quando il nostro consiglio non vale:** prompt brevi, compiti occasionali e prompt che cambiano in cima non ne traggono nulla. E la cache cambia fatturazione e velocità, non le risposte.

## Domande frequenti

### La cache cambia le risposte del modello?

No. Cambia il modo in cui l'input ripetuto viene elaborato e fatturato.

### Come faccio a sapere che ha funzionato?

Leggi i campi di utilizzo: una lettura dalla cache maggiore di zero dalla seconda richiesta in poi. Se le letture restano a zero, confronta con un diff due prompt consecutivi e guarda la prima differenza.

### E se le mie richieste distano minuti l'una dall'altra?

Confronta la cache predefinita da 5 minuti con l'opzione da 1 ora usando i tuoi intervalli reali, come nell'Esperimento 2.

### Il prefisso è troppo corto?

I modelli hanno una lunghezza minima memorizzabile. Sotto quella soglia non viene messo in cache nulla e non compare alcun errore.

### Posso usare gli stessi numeri per altri fornitori?

No. Moltiplicatori, minimi e durate sono diversi. Rifai la tabella con il loro listino aggiornato.

**Fonti (controllate il 2026-12-02)**

- [Anthropic: Prompt caching](https://platform.claude.com/docs/en/build-with-claude/prompt-caching)
- [OpenAI: Prompt caching](https://developers.openai.com/api/docs/guides/prompt-caching)
- [Google Gemini API: Context caching](https://aistudio.google.com/docs/caching)
- [Anthropic: Context windows](https://platform.claude.com/docs/en/build-with-claude/context-windows)

Prezzi, lunghezze minime e durate cambiano, quindi ricontrolla prima di fare affidamento su una qualsiasi cifra di questa pagina.

## Correlati

- [Il prompt caching spiegato](@guide:caching)
- [Che cosa sono i token](@guide:tokens)
- [La finestra di contesto spiegata](@guide:context)
- I prompt di sistema spiegati
- [Perché l'IA ha dimenticato: risolvere i problemi di contesto](@res:context)

## Checklist da stampare {#print}

### La cache è adatta a questo prompt?

- [ ] Lo stesso testo lungo (istruzioni, documenti, esempi) viene inviato molte volte.
- [ ] Le richieste arrivano abbastanza spesso da riutilizzare la cache prima che scada.
- [ ] Il prompt è più lungo della lunghezza minima memorizzabile del fornitore.

Se tutte e tre le condizioni sono vere, la cache probabilmente aiuta.

### Struttura

- [ ] Il contenuto stabile viene per primo: istruzioni, materiale di riferimento, esempi.
- [ ] Il contenuto che cambia viene per ultimo: la domanda corrente dell'utente.
- [ ] Niente timestamp, nomi utente o ID casuali in cima.
- [ ] Strumenti, esempi e documenti sono sempre nello stesso ordine.
- [ ] Evito piccole modifiche di formulazione nella parte stabile.

### Verifica

- [ ] Ho letto il rapporto di utilizzo: token di scrittura nella cache, di lettura dalla cache e di input normale.
- [ ] Le letture dalla cache sono maggiori di zero dalla seconda richiesta in poi.
- [ ] Se le letture sono zero, confronto con un diff due prompt consecutivi per trovare la prima differenza.

### Promemoria

- [ ] Ho controllato la documentazione aggiornata del mio fornitore per prezzi, lunghezze minime e durate.
- [ ] Ricordo che la cache non cambia le risposte, ma solo il modo in cui l'input ripetuto viene elaborato e fatturato.
