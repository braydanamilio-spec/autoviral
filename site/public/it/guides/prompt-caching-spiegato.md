# Prompt caching spiegato: paga meno il testo ripetuto

> Come il prompt caching permette ai provider di IA di riutilizzare l'input ripetuto, riducendo costi e latenza, e come strutturare i prompt.

Se sviluppi con le API di IA, o usi strumenti costruiti su di esse, noterai che la maggior parte delle richieste ripete lo stesso grosso blocco di testo: istruzioni lunghe, una guida di stile, il riassunto di un codebase, un documento di riferimento. Paghi per elaborare quel testo identico ancora e ancora. Il **prompt caching** è una funzione offerta da diversi provider per riutilizzare la parte ripetuta invece di ricalcolarla, e può ridurre sia i costi sia i tempi di attesa.

Questa guida spiega l'idea senza dare per scontato che tu sia uno sviluppatore, poi mostra cosa cambia se lo sei.

## Il problema che il caching risolve

Un modello linguistico legge tutto il suo input a ogni richiesta. Immagina un bot di assistenza le cui istruzioni sono lunghe 6.000 token, seguite da una domanda del cliente di 50 token. Senza caching, per ciascuna delle mille domande giornaliere il modello elabora circa 6.050 token, e il 99 per cento è identico ogni volta.

Questa ripetizione costa denaro, perché l'input viene fatturato a [token](https://aistepguide.com/it/guides/cosa-sono-i-token-ia/), e costa tempo, perché elaborare un input lungo richiede più tempo di uno breve.

## Cosa fa davvero il prompt caching

Quando il provider elabora il tuo prompt, costruisce una rappresentazione interna di quel testo. Con il caching, il provider può **conservare per breve tempo lo stato elaborato dell'inizio del tuo prompt**. Se la richiesta successiva comincia con esattamente lo stesso testo, il provider carica lo stato memorizzato invece di ricalcolarlo ed elabora solo la parte nuova.

Punti chiave:

- La corrispondenza deve riguardare l'**inizio** del prompt e deve essere **identica**, carattere per carattere. Si parla di corrispondenza sul prefisso (prefix match).
- Lo stato memorizzato è temporaneo. I provider lo tengono per un tempo limitato, spesso pochi minuti, e rinnovano la scadenza quando viene riutilizzato. Le durate esatte variano e possono essere configurabili, quindi leggi la documentazione.
- La risposta che ottieni è dello stesso tipo di quella che avresti senza caching. Il caching è un'ottimizzazione del modo in cui l'input viene elaborato, non una modifica del comportamento del modello.

## Come funzionano di solito i prezzi

I dettagli sui prezzi cambiano, quindi considera questo come uno schema generale e verifica le cifre nella pagina dei prezzi del tuo provider.

- La [documentazione sul prompt caching di Anthropic](https://platform.claude.com/docs/en/build-with-claude/prompt-caching) descrive un **sovrapprezzo per la scrittura** del prefisso (1,25 volte il prezzo base di input per la durata predefinita di 5 minuti, 2 volte per l'opzione da 1 ora) e un **prezzo molto più basso per la lettura** (0,1 volte per impostazione predefinita, meno su alcuni modelli), come verificato il 2026-12-02.
- La [guida di OpenAI al prompt caching](https://developers.openai.com/api/docs/guides/prompt-caching) dice che il caching è attivo di default sui modelli supportati e che l'input in cache è scontato, fino al 95 per cento a seconda del modello.
- La [documentazione di Google sul caching di Gemini](https://aistudio.google.com/docs/caching) descrive il caching implicito (attivo di default, senza sovrapprezzo di scrittura) e quello esplicito, che gestisci tu, con prezzi scontati per le letture dalla cache.

Poiché la scrittura può costare un po' di più, il caching conviene quando lo stesso prefisso viene riutilizzato più volte entro la durata della cache. Per un prompt che invii una volta sola, non serve.

## Quando conviene

Buoni candidati:

1. **System prompt lunghi** condivisi da tutti gli utenti, come regole, guide di tono e descrizioni degli strumenti.
2. **Documenti di riferimento** su cui si pongono molte domande: un manuale, un contratto, un articolo scientifico.
3. **Esempi few-shot**, cioè gli input e output di esempio che inserisci per insegnare un formato.
4. **Conversazioni multi-turno e agenti**, in cui la parte iniziale della conversazione viene ripetuta a ogni turno.
5. **Grandi codebase o basi di conoscenza** forniti come contesto a un assistente di programmazione.

Candidati poco adatti: prompt brevi, prompt che cambiano completamente a ogni richiesta e lavori una tantum.

## Come strutturare i prompt per il caching

Poiché si può riutilizzare solo un **prefisso** identico, l'ordine conta.

**Metti prima il contenuto stabile e per ultimo quello che cambia.**

```
[ stabile ] istruzioni di sistema
[ stabile ] documenti di riferimento
[ stabile ] esempi
[ variabile ] la domanda attuale dell'utente
```

Errori comuni che rompono la cache:

- Mettere in cima al prompt un timestamp, il nome dell'utente o un ID casuale.
- Cambiare l'ordine di esempi o strumenti tra una richiesta e l'altra.
- Fare piccole modifiche alle istruzioni, che cambiano il prefisso e creano una nuova voce di cache.
- Inserire un elemento variabile a metà e aspettarsi che il testo successivo venga riutilizzato. Tutto ciò che viene dopo la prima differenza viene ricalcolato.

## Lunghezza minima e altri limiti

I provider richiedono di solito una lunghezza minima del prompt perché il caching si applichi, e questo minimo cambia secondo il provider e il modello. I prompt molto brevi semplicemente non vengono memorizzati. I provider limitano anche quanti punti di cache distinti puoi indicare e quanto a lungo vivono le voci. Controlla sempre la documentazione aggiornata del modello che usi, perché questi dettagli cambiano spesso.

## Il caching negli strumenti che già usi

Non devi chiamare un'API per trarne vantaggio. Molti assistenti di programmazione e strumenti basati su chat usano il caching dietro le quinte, così le conversazioni lunghe e i grandi contesti di progetto restano sostenibili e reattivi. Anche in questo caso le tue abitudini contano: tenere una descrizione stabile del progetto all'inizio del contesto ed evitare modifiche inutili aiuta quei sistemi a riutilizzare ciò che hanno già elaborato. Se usi un assistente come Claude Code, la nostra [guida per principianti](https://aistepguide.com/it/guides/guida-claude-code-per-principianti/) spiega come si inseriscono i file di progetto e le sessioni.

## Il caching a confronto con altri modi di risparmiare

| Tecnica | Cosa fa risparmiare | Compromesso |
| --- | --- | --- |
| Prompt caching | Costo e tempo dell'input ripetuto | Richiede prefissi stabili, memorizzazione temporanea |
| Prompt più brevi | Token di ogni tipo | Meno dettagli per il modello |
| Modelli più piccoli | Prezzo per token | Può ridurre la qualità nei compiti difficili |
| [RAG](https://aistepguide.com/it/guides/rag-ia-per-principianti/) | Evita di inviare interi documenti | Richiede un sistema di recupero |
| Riassumere la cronologia | Token nelle chat lunghe | Si perde qualche dettaglio |

Questi approcci si combinano bene. Un'architettura frequente prevede un system prompt in cache, il recupero dei documenti rilevanti e un breve riassunto dei turni precedenti.

## Come verificare che funzioni

Se usi un'API, leggi le informazioni di utilizzo restituite con ogni risposta. I provider riportano quanti token di input sono stati scritti nella cache, letti dalla cache ed elaborati normalmente. Se il valore delle "letture" resta a zero quando ti aspetti dei riscontri, probabilmente il prefisso cambia tra una richiesta e l'altra, oppure il prompt è più corto del minimo.

## Approfondimento per esperti

**Calcolo del punto di pareggio.** Ipotesi: cache predefinita di Anthropic da 5 minuti, scrittura a 1,25x e lettura a 0,1x del prezzo base di input (su alcuni modelli la lettura costa meno), prefisso di P token, N richieste entro la durata della cache, tutte con riscontro. Costo in unità di P x prezzo base: senza caching N; con caching 1,25 + 0,1 x (N - 1). Per N = 2 fa 1,35 contro 2. Per N = 10 fa 2,15 contro 10. Per N = 1 il caching costa 1,25 contro 1, quindi perde. Se le richieste arrivano a più di 5 minuti di distanza, ognuna paga di nuovo la scrittura, e l'opzione da 1 ora (scrittura a 2x) può essere più adatta. Rifai il conto con il listino aggiornato del tuo provider.

**Esempio da copiare (Messages API di Anthropic, SDK Python; controlla la documentazione per nomi e versioni dei modelli).**

```python
import anthropic

client = anthropic.Anthropic()  # legge ANTHROPIC_API_KEY dall'ambiente
resp = client.messages.create(
    model="MODEL_ID_HERE",  # segnaposto: scegli un modello attuale
    max_tokens=300,
    system=[{
        "type": "text",
        "text": LONG_STABLE_INSTRUCTIONS,           # il tuo prefisso stabile
        "cache_control": {"type": "ephemeral"},     # punto di cache dopo questo blocco
    }],
    messages=[{"role": "user", "content": "Qui va la domanda che cambia"}],
)
print(resp.usage.cache_creation_input_tokens, resp.usage.cache_read_input_tokens, resp.usage.input_tokens)
```

Eseguilo due volte entro cinque minuti. La prima chiamata dovrebbe riportare token di creazione della cache, la seconda token di lettura. Secondo la documentazione, l'input totale è la somma di token letti, token di creazione e token non in cache.

**Procedura quando i riscontri restano a zero:**

1. Il prefisso supera la lunghezza minima del modello? Anthropic indica minimi da 512 a 4.096 token a seconda del modello, e i prompt più corti vengono elaborati senza caching, senza alcun avviso.
2. Confronta i primi 500 caratteri di due richieste. Timestamp e ID sono il colpevole abituale.
3. Le definizioni degli strumenti, o il loro ordine, cambiano?
4. È passato più della durata della cache tra una chiamata e l'altra?
5. Con OpenAI, leggi `cached_tokens` nei dettagli di utilizzo e valuta una `prompt_cache_key` stabile: le chiavi influenzano l'instradamento ma non garantiscono un riscontro.

**Sicurezza e privacy.** Il contenuto in cache resta comunque un tuo dato. Leggi le condizioni di conservazione dei dati del provider e non mettere mai segreti dei singoli utenti in un prefisso condiviso.

**Quando questi consigli NON valgono.** Le app a basso volume, i prompt sotto il minimo e il traffico sparso nell'arco di ore ne ricavano poco. Chi usa le app di chat non può controllare nulla di tutto questo. Per capire dove si collocano i token in cache rispetto alla finestra, leggi la nostra [guida alla finestra di contesto](https://aistepguide.com/it/guides/finestra-di-contesto-ia-spiegata/).

## Punti chiave da ricordare

- Il prompt caching riutilizza la forma elaborata di un prefisso di prompt identico.
- Riduce costo e latenza per i contenuti ripetuti, non per i prompt una tantum.
- Metti prima il contenuto stabile e per ultimo quello variabile.
- Non fidarti di prezzi o limiti di tempo esatti letti in un articolo: consulta la documentazione aggiornata del provider.
- Verifica con i report di utilizzo che i riscontri nella cache avvengano davvero.

Scarica qui sotto la [checklist gratuita sul prompt caching](https://aistepguide.com/it/resources/checklist-prompt-caching/) per controllare i tuoi prompt prima di metterli in produzione.

**Fonti (controllate il 2026-12-02)**

- [Anthropic: Prompt caching](https://platform.claude.com/docs/en/build-with-claude/prompt-caching)
- [OpenAI: Prompt caching](https://developers.openai.com/api/docs/guides/prompt-caching)
- [Google Gemini API: Context caching](https://aistudio.google.com/docs/caching)
- [Anthropic: Context windows](https://platform.claude.com/docs/en/build-with-claude/context-windows)

## Domande frequenti

### Il prompt caching cambia le risposte che ottengo?

No. Cambia il modo in cui l'input viene elaborato e fatturato, non ciò che viene chiesto al modello. La qualità dell'output non dovrebbe esserne influenzata.

### Quanto dura un prompt in cache?

Dipende dal provider e dalle impostazioni. Molte cache durano alcuni minuti e vengono rinnovate a ogni uso, e alcuni provider offrono opzioni più lunghe. Controlla la documentazione per le cifre esatte.

### Devo essere uno sviluppatore per usarlo?

Il controllo diretto richiede l'accesso alle API. Chi non sviluppa ne beneficia indirettamente, perché molti prodotti di IA usano il caching al loro interno.

### Il caching significa che il modello si ricorda di me?

No. Il caching è un'ottimizzazione temporanea delle prestazioni su testo identico. Non è una memoria di te o delle tue chat passate.

### Cosa impedisce un riscontro nella cache?

Qualsiasi modifica nel prefisso: formulazione diversa, contenuti riordinati, un nuovo timestamp, un modello o un elenco di strumenti diverso. Mantieni stabile l'inizio del prompt.

---
AI Step Guide · https://aistepguide.com/it/guides/prompt-caching-spiegato/
