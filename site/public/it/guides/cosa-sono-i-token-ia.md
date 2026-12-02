# Token IA: 6 miti che ti fanno spendere di più

> Sei convinzioni comuni sui token IA, cosa è vero e dove verificarlo, più un modo rapido per contarli e stimare il costo di una chat che cresce.

Incolli in una chat un lungo report, chiedi un riassunto, ricevi poche righe e dai per scontato che l'operazione sia costata poco. Poi arriva un avviso sui limiti d'uso, una fattura API più alta del previsto o un errore che dice che la lunghezza massima del contesto è stata superata. Non si è rotto niente: tu hai contato in parole, il modello conta in **token**.

Un token è un piccolo pezzo di testo che il modello legge e scrive; a produrlo è un programma chiamato tokenizer (o tokenizzatore). Qui sotto trovi le sei convinzioni che incontriamo più spesso. Per ciascuna: cosa è vero e dove puoi controllarlo.

## Sei miti sui token

### Mito 1: "Un token è una parola"

**Cosa è vero.** Le parole brevi e comuni sono spesso un solo token, ma parole lunghe, nomi rari, numeri e punteggiatura ne possono richiedere diversi. La regola pratica di OpenAI per il normale inglese è circa quattro caratteri, cioè circa tre quarti di parola, per token.

**Prova.** L'articolo di aiuto [OpenAI: What are tokens and how to count them](https://help.openai.com/en/articles/4936856-what-are-tokens-and-how-to-count-them) riporta la regola e precisa che i conteggi variano. Usala solo per ordini di grandezza, validi per l'inglese:

| Testo | Dimensione approssimativa in token |
| --- | --- |
| Una frase breve | da 15 a 25 |
| Un paragrafo di circa 100 parole | da 130 a 140 |
| Una pagina di circa 500 parole | da 650 a 700 |
| Un articolo di 5.000 parole | da 6.500 a 7.000 |

### Mito 2: "I token sono solo quello che scrivo io"

**Cosa è vero.** Nel conteggio entrano le istruzioni di sistema, i messaggi precedenti, i file allegati, i risultati degli strumenti (per esempio quelli di un [server MCP](https://aistepguide.com/it/guides/cos-e-mcp-model-context-protocol/)) e la risposta stessa. La maggior parte delle API fattura input e output separatamente, e l'output di solito costa di più per token.

**Prova.** La [documentazione Anthropic sulle finestre di contesto](https://platform.claude.com/docs/en/build-with-claude/context-windows) elenca ciò che riempie la finestra, e la pagina dei prezzi del tuo provider mostra tariffe distinte per input e output. Per questo la [finestra di contesto](https://aistepguide.com/it/guides/finestra-di-contesto-ia-spiegata/) si riempie più in fretta di quanto pensi.

### Mito 3: "Risposta breve, conto basso"

**Cosa è vero.** Alcuni modelli spendono token extra per il ragionamento interno prima di rispondere, e questi token di ragionamento possono contare come output e occupare spazio nella finestra. Una risposta di due righe può poggiare su parecchio lavoro invisibile.

**Prova.** La pagina Anthropic citata sopra descrive come i token di ragionamento vengono trattati rispetto alla finestra. Le regole di fatturazione cambiano da provider a provider e da modello a modello: leggi le note sui prezzi del modello che usi, senza dare nulla per scontato.

### Mito 4: "Tutti i provider contano allo stesso modo"

**Cosa è vero.** Ogni famiglia di modelli ha il proprio tokenizer e il proprio vocabolario, quindi lo stesso testo produce conteggi diversi. I vocabolari cambiano anche da una generazione all'altra della stessa famiglia.

**Prova.** La [documentazione Anthropic sul conteggio dei token](https://platform.claude.com/docs/en/build-with-claude/token-counting) riguarda Claude, la libreria open source [tiktoken](https://github.com/openai/tiktoken) riguarda le codifiche OpenAI e Google descrive a parte i [token di Gemini](https://aistudio.google.com/docs/tokens). Secondo la documentazione di Anthropic, Claude 4.7 e i modelli successivi usano un tokenizer più recente che produce circa il 30 percento di token in più a parità di testo: una stima vecchia può diventare sbagliata dopo un aggiornamento del modello.

### Mito 5: "L'italiano e il codice costano come l'inglese"

**Cosa è vero.** I tokenizer nascono da grandi raccolte di testi in cui di solito domina l'inglese, quindi italiano, tedesco, vietnamita e molte altre lingue vengono spesso spezzati in più pezzi. Codice e JSON formattato aggiungono token con indentazione, parentesi, virgolette e nomi lunghi. Non esiste un moltiplicatore unico di cui fidarsi.

**Prova.** L'articolo OpenAI già citato avverte che i conteggi dipendono dalla lingua. Non abbiamo eseguito un nostro benchmark: l'abitudine sicura è misurare il tuo testo (vedi la prossima sezione).

### Mito 6: "Il conteggio è esatto"

**Cosa è vero.** I contatori sono molto utili ma non perfetti per prevedere la fattura. Anthropic stessa descrive il suo conteggio come una stima, e il numero reale può differire di poco.

**Prova.** La [pagina Anthropic sul conteggio dei token](https://platform.claude.com/docs/en/build-with-claude/token-counting) lo dice espressamente. Usa il contatore per pianificare e i campi di utilizzo restituiti a ogni risposta per sapere la verità.

## Verificalo da solo in cinque minuti

Installa con `pip install tiktoken` e lancia lo script sul tuo testo. Conta solo le codifiche OpenAI.

```python
import tiktoken

enc = tiktoken.get_encoding("o200k_base")  # controlla il README di tiktoken per la codifica del tuo modello
campioni = {
    "en": "Where is the nearest train station?",
    "it": "Dov'è la stazione dei treni più vicina?",   # sostituisci con un tuo testo
    "codice": "def add(a, b):\n    return a + b",
}
for nome, testo in campioni.items():
    print(nome, len(testo), "caratteri ->", len(enc.encode(testo)), "token")
```

Come leggere il risultato: confronta i caratteri per token dei vari campioni. Se la riga italiana o quella di codice dà meno caratteri per token della riga inglese, i tuoi dati confermano il mito 5 per quella codifica. Per Claude e Gemini usa gli endpoint dei provider indicati sopra. Lancialo sui tuoi prompt reali, non sui nostri esempi.

## Quanto costa davvero una chat che si allunga

Un esempio con ipotesi dichiarate. Incolli un report di 3.000 parole, circa 4.000 token con la regola pratica. La tua istruzione di 50 parole vale circa 70 token e il riassunto di 200 parole circa 270. Il primo turno invia circa 4.070 token di input e ne riceve circa 270 di output.

Se fai una domanda di approfondimento nella stessa chat, molte app reinviano l'intero scambio precedente, quindi il turno successivo parte sopra i 4.300 token prima che tu scriva una parola. Aprire una chat nuova, o lavorare da un breve riassunto scritto da te, evita la ripetizione. Se mandi ogni volta le stesse istruzioni lunghe, il [prompt caching](https://aistepguide.com/it/guides/prompt-caching-spiegato/) può abbassare il prezzo della parte ripetuta. Richieste mirate (le nostre [abitudini per scrivere prompt](https://aistepguide.com/it/guides/come-scrivere-prompt-efficaci/)) tengono corti entrambi i lati, e il [RAG](https://aistepguide.com/it/guides/rag-ia-per-principianti/) invia solo i passaggi che servono invece dell'intero report.

## Approfondimento per esperti

**Come funziona davvero il conteggio.** La maggior parte dei tokenizer usa una variante del byte pair encoding: le sequenze di caratteri frequenti diventano una singola voce del vocabolario, quelle rare vengono spezzate. Per questo `acqua` può essere un solo token e un cognome poco comune ne richiede diversi.

**Costo di una chat lunga (ipotesi dichiarate).** Supponi che una chat parta con un prompt di sistema da 1.000 token e che ogni turno aggiunga 500 token (il tuo messaggio più la risposta), senza caching. Il turno *n* invia circa 1.000 + 500 x (n - 1) token di input. In 10 turni ti vengono fatturati circa 32.500 token di input, anche se la chat finisce a circa 6.000 token. Il costo è `(input x prezzo_in + output x prezzo_out) / 1.000.000`, con i prezzi per milione di token della pagina tariffe del tuo provider.

**Errori tipici da evitare:**

- Stimare dal numero di parole per italiano, vietnamita, codice o JSON, dove il rapporto cambia.
- Dimenticare l'input nascosto: definizioni degli strumenti, prompt di sistema, documenti recuperati.
- Impostare un limite di output troppo basso e ricevere una risposta troncata a metà frase.
- Riusare una stima vecchia dopo che il provider ha cambiato tokenizer.

**Quando questi consigli NON valgono.** Se usi solo un'app di chat a tariffa fissa e non raggiungi mai i limiti, contare i token non vale il tuo tempo. Inoltre la regola dei quattro caratteri vale per l'inglese: per l'italiano e le altre lingue, misura.

## Punti chiave da ricordare

- Un token è un frammento di testo, circa quattro caratteri in inglese, mai esattamente una parola.
- Input e output vengono entrambi contati, e di solito entrambi fatturati.
- Lingua, codice, formattazione e tokenizer del modello cambiano il conteggio: usa un contatore vero quando conta.
- Chat nuove, prompt mirati e caching sono i risparmi più facili.

Vuoi un promemoria di una pagina? Scarica qui sotto la [scheda gratuita sui token](https://aistepguide.com/it/resources/guida-rapida-token/) e tienila accanto alla tastiera.

**Fonti (controllate il 2026-12-02)**

- [OpenAI: What are tokens and how to count them](https://help.openai.com/en/articles/4936856-what-are-tokens-and-how-to-count-them)
- [OpenAI tiktoken su GitHub](https://github.com/openai/tiktoken)
- [Anthropic: Token counting](https://platform.claude.com/docs/en/build-with-claude/token-counting)
- [Anthropic: Context windows](https://platform.claude.com/docs/en/build-with-claude/context-windows)
- [Google Gemini API: Tokens](https://aistudio.google.com/docs/tokens)

## Domande frequenti

### Quanti token ci sono in 1.000 parole?

Per il normale inglese, da 1.300 a 1.400 circa, secondo la regola dei tre quarti di parola per token. Altre lingue e il codice possono dare conteggi più alti, quindi per una cifra esatta usa il contatore del tuo provider.

### Spazi e punteggiatura contano come token?

Sì, fanno parte del testo che il tokenizer elabora. Gli spazi sono di solito legati alla parola che segue, mentre i segni di punteggiatura sono spesso token a sé.

### Anche immagini e file usano token?

La maggior parte dei modelli moderni accetta immagini, PDF e altri file, e anche questi vengono convertiti in token. La quantità dipende dal tipo di file, dalle dimensioni e dalle regole del provider, quindi consulta la documentazione del tuo modello.

### Perché lo stesso testo dà conteggi diversi in strumenti diversi?

Ogni famiglia di modelli ha il proprio tokenizer con il proprio vocabolario. Vocabolari diversi spezzano lo stesso testo in modi diversi, quindi i conteggi cambiano.

### Posso vedere il consumo di token in una app di chat?

Alcune app mostrano il consumo o ti avvisano quando la conversazione si fa lunga. Se la tua non lo fa, stima con la regola dei quattro caratteri oppure incolla il testo in un contatore di token del provider.

---
AI Step Guide · https://aistepguide.com/it/guides/cosa-sono-i-token-ia/
