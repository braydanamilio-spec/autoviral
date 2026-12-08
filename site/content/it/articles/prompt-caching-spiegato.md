---
id: caching
title: Mini-progetto prompt caching: vedi le cache hit in 45 min
description: Costruisci un piccolo script che prova il prompt caching: scrivi la cache, rileggila, rompila apposta e calcola il tuo punto di pareggio.
date: 2026-11-20
order: 3
resource: caching
related: tokens, context, claude-code
value: Aggiunge un calcolo del punto di pareggio dai moltiplicatori di prezzo pubblicati, uno snippet cache_control corretto e un manuale per il debug del tasso di hit.
verified: 2026-12-06
sources: Anthropic, Prompt caching|https://platform.claude.com/docs/en/build-with-claude/prompt-caching;;OpenAI, Prompt caching|https://developers.openai.com/api/docs/guides/prompt-caching;;Google Gemini API, Context caching|https://aistudio.google.com/docs/caching;;Anthropic, Context windows|https://platform.claude.com/docs/en/build-with-claude/context-windows
format: mini-project
opening: quote-from-docs
---

La documentazione di Anthropic sul prompt caching dice in sostanza (la parafrasi è nostra) che il provider può riutilizzare un prefisso memorizzato del tuo prompt invece di rielaborarlo, e che il report di utilizzo indica quanto è stato scritto e quanto è stato letto. Le guide di OpenAI e Google descrivono la stessa idea con i propri dettagli. Leggerlo è facile e si annuisce senza pensarci. Vedere i numeri cambiare sul tuo schermo è meglio.

In questo mini-progetto costruisci un piccolo script Python, lo esegui quattro volte e osservi la cache che si scrive, risponde, si rompe e si ricostruisce. Prevedi da 30 a 45 minuti e pochi centesimi di utilizzo dell'API. Ti servono una chiave API Anthropic nell'ambiente e Python 3. Se usi solo app di chat, il caching non lo controlli tu (gli strumenti che usi potrebbero applicarlo dietro le quinte), ma il modello mentale qui sotto ti aiuta comunque a strutturare i prompt lunghi.

## Perché farlo: il problema in un paragrafo

Un modello linguistico legge tutto l'input a ogni richiesta. Immagina l'assistente di un servizio clienti con 6.000 token di istruzioni e una domanda di 50 token. Senza caching, ognuna delle mille domande al giorno fa elaborare al modello circa 6.050 token, e il 99% è identico. L'input si paga a [token](@guide:tokens), e un input lungo richiede anche più tempo. Con il caching, il provider conserva per un tempo limitato lo stato elaborato dell'**inizio** del tuo prompt. Se la richiesta successiva comincia con lo stesso identico testo, carica quello stato ed elabora solo la parte nuova. La risposta resta dello stesso tipo: il caching cambia come l'input viene elaborato e fatturato, non il comportamento del modello.

## Le tappe

Sei tappe, ciascuna con il risultato atteso.

### Tappa 0: preparazione (5 minuti)

```
pip install anthropic
export ANTHROPIC_API_KEY="la tua chiave"   # mai incollarla nel codice o in chat
```

Scegli un nome di modello attuale dall'elenco dei modelli Anthropic e tienilo a portata di mano. Nel codice qui sotto usiamo un segnaposto di proposito, perché i nomi dei modelli cambiano.

**Risultato atteso:** `python -c "import anthropic"` non stampa nulla e termina senza errori.

### Tappa 1: un prefisso abbastanza lungo (5 minuti)

I provider richiedono una lunghezza minima del prompt perché il caching si applichi. Anthropic indica minimi da 512 a 4.096 token a seconda del modello; i prompt più corti vengono elaborati senza caching e senza errore. Rendi quindi la parte stabile decisamente lunga. Salva questo come `cache_test.py`:

```python
import sys, time
import anthropic

client = anthropic.Anthropic()  # legge ANTHROPIC_API_KEY dall'ambiente
MODEL = "MODEL_ID_HERE"         # segnaposto: scegli un modello attuale

FRASE = "I rimborsi vengono esaminati dall'assistenza entro il termine previsto dalla politica descritta nella sezione quattro. "
STABILE = "Sei un assistente del servizio clienti. Segui questa politica.\n" + FRASE * 400   # lungo, non cambia mai

def chiedi(domanda, prefisso=STABILE):
    resp = client.messages.create(
        model=MODEL,
        max_tokens=100,
        system=[{
            "type": "text",
            "text": prefisso,
            "cache_control": {"type": "ephemeral"},   # punto di interruzione dopo questo blocco
        }],
        messages=[{"role": "user", "content": domanda}],
    )
    u = resp.usage
    print("creati:", u.cache_creation_input_tokens or 0,
          "| letti:", u.cache_read_input_tokens or 0,
          "| non in cache:", u.input_tokens)

modo = sys.argv[1]
if modo == "a":
    chiedi("Riassumi la politica in una frase.")
elif modo == "b":
    chiedi("Come si chiama il termine di revisione?")
elif modo == "c":   # rompe il prefisso apposta
    chiedi("Riassumi la politica in una frase.", prefisso=f"Ora: {time.time()}\n" + STABILE)
```

**Risultato atteso:** il file gira senza errori di sintassi. Sostituisci `MODEL_ID_HERE` prima del passo successivo.

### Tappa 2: scrivi la cache (5 minuti)

Esegui `python cache_test.py a`.

**Risultato atteso:** `creati` è un numero grande (la dimensione del tuo prefisso), `letti` è 0, `non in cache` è piccolo (solo la tua domanda). Secondo la documentazione, l'input totale è la somma di token letti, creati e non in cache. La scrittura può costare un po' più dell'input normale: è il prezzo d'ingresso.

### Tappa 3: colpisci la cache (5 minuti)

Entro cinque minuti, esegui `python cache_test.py b`. La domanda è diversa ma il prefisso è identico.

**Risultato atteso:** `letti` ora è circa uguale a `creati` della prova precedente, `creati` è 0 e `non in cache` è piccolo. Questa è una cache hit: per la parte lunga hai pagato la tariffa bassa di lettura.

### Tappa 4: rompila apposta (5 minuti)

Esegui `python cache_test.py c`. Mette un'ora che cambia proprio in cima.

**Risultato atteso:** `letti` torna a 0 e `creati` è di nuovo grande. Una piccola modifica all'inizio invalida tutto ciò che segue, perché la corrispondenza deve avvenire dall'inizio ed essere identica carattere per carattere (corrispondenza di prefisso).

L'ordine conta, quindi nei progetti reali tieni questo schema:

```
[ stabile ]    istruzioni di sistema
[ stabile ]    documenti di riferimento
[ stabile ]    esempi
[ variabile ]  la domanda attuale dell'utente
```

Altri classici modi di rompere la cache: un nome utente o un ID casuale vicino all'inizio, esempi o strumenti riordinati tra una richiesta e l'altra, piccole modifiche alle istruzioni e un elemento variabile a metà (tutto ciò che viene dopo la prima differenza viene ricalcolato).

### Tappa 5: calcola il tuo punto di pareggio (5-10 minuti)

Con i moltiplicatori pubblicati da Anthropic, verificati il 2026-12-06 (scrittura 1,25x per la durata predefinita di 5 minuti, 2x per l'opzione da 1 ora, lettura 0,1x per la maggior parte dei modelli; la documentazione elenca moltiplicatori di lettura più bassi per alcuni modelli più recenti, 0,05x per Opus 5.5 e Sonnet 5.5, quindi usa la riga del tuo modello), il costo in unità di dimensione del prefisso per prezzo base dell'input è:

| Richieste entro la durata della cache (N) | Senza caching | Con caching |
| --- | --- | --- |
| 1 | 1 | 1,25 |
| 2 | 2 | 1,35 |
| 10 | 10 | 2,15 |

La formula è `1,25 + 0,1 x (N - 1)`, supponendo che ogni richiesta colpisca la cache. Per i prompt usati una sola volta il caching perde. Se le richieste arrivano a più di 5 minuti l'una dall'altra, ognuna paga di nuovo la scrittura, e l'opzione da 1 ora può essere più adatta. Rifai il conto con il listino aggiornato del tuo provider. Gli altri provider sono diversi: la [guida di OpenAI al prompt caching](https://developers.openai.com/api/docs/guides/prompt-caching) dice che per i modelli supportati il caching è attivo di default e sconta l'input in cache fino al 95% a seconda del modello, mentre la [documentazione di Gemini sul caching](https://aistudio.google.com/docs/caching) descrive un caching implicito (senza sovrapprezzo di scrittura) e uno esplicito che gestisci tu.

**Risultato atteso:** un valore di N da cui il caching comincia a convenire sul tuo traffico.

## Non funziona: il manuale di risoluzione

Se `letti` resta a 0 quando ti aspetti delle hit, procedi in quest'ordine:

1. Il prefisso supera la lunghezza minima del modello? I prompt corti non vengono messi in cache in silenzio. Aggiungi frasi ripetute e riprova.
2. Confronta i primi 500 caratteri di due richieste. Marche temporali e ID sono i colpevoli abituali.
3. Le definizioni degli strumenti o il loro ordine cambiano tra una chiamata e l'altra?
4. È passato più della durata della cache tra le chiamate? Esegui a e poi b uno dopo l'altro.
5. Il blocco `cache_control` è sull'ultimo blocco stabile, e il nome del modello è lo stesso in entrambe le chiamate?
6. Su OpenAI, leggi `cached_tokens` nei dettagli di utilizzo e valuta una `prompt_cache_key` stabile; le chiavi influenzano l'instradamento ma non garantiscono una hit.

## Approfondimento per esperti

**Dove si colloca il caching.** È una delle leve di costo, non l'unica. Prompt più corti risparmiano token di ogni tipo, modelli più piccoli abbassano il prezzo per token, il [RAG](@guide:rag) evita di inviare interi documenti e il riassunto della cronologia accorcia le chat lunghe. Un'architettura comune unisce un prompt di sistema in cache, il recupero dei documenti rilevanti e un breve riassunto dei turni precedenti. I token in cache occupano comunque la finestra: il caching cambia ciò che paghi, non se contano. Vedi la nostra [guida alla finestra di contesto](@guide:context).

**Durata e limiti.** Lo stato memorizzato è temporaneo, spesso di minuti, e viene rinnovato a ogni riuso. I provider limitano anche quanti punti di cache puoi indicare. Durate e minimi cambiano spesso: leggi la documentazione attuale del tuo modello.

**Il caching che usi già.** Molti assistenti per la programmazione usano il caching dietro le quinte per mantenere sostenibili le sessioni lunghe. Tenere all'inizio del contesto una descrizione stabile del progetto aiuta a riutilizzarla. La nostra [guida a Claude Code](@guide:claude-code) spiega come si inseriscono file di progetto e sessioni.

**Sicurezza e privacy.** Il contenuto in cache resta un tuo dato. Leggi le condizioni di conservazione dei dati del provider e non mettere mai segreti di singoli utenti in un prefisso condiviso.

**Quando questo non vale:** Le app a basso volume, i prompt sotto il minimo e il traffico diluito su molte ore ne ricavano poco. Chi usa le app di chat non controlla nulla di tutto questo. Inoltre i nostri numeri vengono da moltiplicatori pubblicati e da uno script illustrativo: non abbiamo misurato la latenza, quindi misura tu.

## Punti chiave

- Il prompt caching riutilizza la forma elaborata di un prefisso di prompt identico.
- Riduce costi e latenza per il contenuto ripetuto, non per i prompt una tantum.
- Metti il contenuto stabile per primo e quello variabile per ultimo.
- Non fidarti di prezzi o tempi esatti letti in un articolo: controlla la documentazione attuale del provider.
- Verifica con i numeri di utilizzo che le hit avvengano davvero, come nelle tappe da 2 a 4.

Scarica qui sotto la [checklist gratuita sul prompt caching](@res:caching) per controllare i tuoi prompt prima di metterli in produzione.

**Fonti (controllate il 2026-12-06)**

- [Anthropic: Prompt caching](https://platform.claude.com/docs/en/build-with-claude/prompt-caching)
- [OpenAI: Prompt caching](https://developers.openai.com/api/docs/guides/prompt-caching)
- [Google Gemini API: Context caching](https://aistudio.google.com/docs/caching)
- [Anthropic: Context windows](https://platform.claude.com/docs/en/build-with-claude/context-windows)

## Domande frequenti

### Il prompt caching cambia le risposte che ricevo?

No. Cambia come l'input viene elaborato e fatturato, non ciò che viene chiesto al modello. La qualità dell'output non dovrebbe esserne toccata.

### Quanto dura un prompt in cache?

Dipende dal provider e dalle impostazioni. Molte cache durano pochi minuti e si rinnovano a ogni uso, e alcuni provider offrono opzioni più lunghe. Per le cifre esatte consulta la documentazione.

### Devo essere uno sviluppatore per usarlo?

Il controllo diretto richiede l'accesso all'API. Chi non programma ne beneficia in modo indiretto, perché molti prodotti IA usano il caching internamente.

### Il caching equivale al fatto che il modello si ricorda di me?

No. È un'ottimizzazione temporanea delle prestazioni su testo identico. Non è una memoria di te o delle tue chat passate.

### Cosa fa fallire una cache hit?

Qualsiasi cambiamento nel prefisso: parole diverse, contenuto riordinato, una nuova marca temporale, un modello o un elenco di strumenti diverso. Tieni stabile l'inizio del prompt.
