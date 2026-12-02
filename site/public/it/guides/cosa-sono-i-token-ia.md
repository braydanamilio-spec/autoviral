# Cosa sono i token IA? Guida semplice e pratica

> Cosa sono i token IA: le unità che i modelli leggono, scrivono e fatturano. Come stimarli e come consumarne meno ogni giorno.

Se hai già usato ChatGPT, Claude o Gemini, ti sei imbattuto nella parola **token**. Compare nelle pagine dei prezzi, nei limiti di utilizzo e in messaggi di errore come "maximum context length exceeded". Eppure la maggior parte delle spiegazioni o la salta del tutto o la seppellisce sotto la matematica. In questa guida scopri **cosa sono i token IA** in italiano semplice, impari a stimarli senza strumenti e trovi abitudini pratiche che fanno risparmiare soldi e tempo.

## Che cos'è un token?

Un token è il più piccolo frammento di testo con cui lavora un modello linguistico. Prima che il modello legga il tuo messaggio, un programma chiamato **tokenizer** (o tokenizzatore) spezza il testo in pezzi. Quei pezzi sono i token. Il modello non vede lettere o frasi intere come le vedi tu: vede una sequenza di ID, cioè semplici numeri che rimandano a voci di un vocabolario fisso.

Un token può essere:

- una parola comune intera, come `casa` o `acqua`
- una parte di una parola lunga o rara, come `in` + `credib` + `ile`
- un singolo carattere o un segno di punteggiatura
- uno spazio unito alla parola che lo segue
- un frammento di codice, come `def` o `();`

La suddivisione esatta dipende dal tokenizer del modello. Famiglie di modelli diverse usano tokenizer diversi, quindi la stessa frase può produrre un numero di token differente a seconda del prodotto.

## Come stimare i token in modo rapido

Per una stima approssimativa non serve alcun software. L'[articolo di aiuto di OpenAI sui token](https://help.openai.com/en/articles/4936856-what-are-tokens-and-how-to-count-them) indica una regola pratica per il normale testo inglese: **un token vale circa quattro caratteri, ovvero circa tre quarti di parola**. Ne derivano queste proporzioni:

| Testo | Dimensione approssimativa in token |
| --- | --- |
| Una frase breve | da 15 a 25 |
| Un paragrafo di circa 100 parole | da 130 a 140 |
| Una pagina di circa 500 parole | da 650 a 700 |
| Un articolo di 5.000 parole | da 6.500 a 7.000 |

Considera questi valori come ordini di grandezza, validi per l'inglese. Il conteggio reale varia in base al lessico, alla formattazione e alla lingua. Se ti serve un numero preciso, usa il contatore del tuo provider: Anthropic offre un [endpoint per contare i token](https://platform.claude.com/docs/en/build-with-claude/token-counting), OpenAI pubblica la libreria open source [tiktoken](https://github.com/openai/tiktoken) e l'API di Gemini ha un [metodo per contare i token](https://aistudio.google.com/docs/tokens).

## Perché altre lingue e il codice costano spesso di più

I tokenizer vengono costruiti a partire da grandi raccolte di testi, e in queste raccolte l'inglese di solito domina. Per questo le parole inglesi sono spesso un solo token, mentre le parole italiane, tedesche, francesi o vietnamite possono essere spezzate in più pezzi. Lo stesso concetto espresso in due lingue può quindi consumare un numero di token sensibilmente diverso. La differenza dipende dal tokenizer, per cui non esiste un moltiplicatore unico di cui fidarsi.

Il codice e i dati strutturati si comportano in modo simile. Indentazione, parentesi, virgolette e nomi di variabile lunghi aggiungono token. Un file JSON formattato con molti livelli di annidamento può pesare molto di più delle stesse informazioni scritte come breve elenco.

La lezione pratica: **misura, non tirare a indovinare**, soprattutto se lavori in più lingue o incolli molto codice.

## Perché i token IA sono importanti

### 1. I token determinano il prezzo

La maggior parte delle API di IA fattura a token. Di solito si paga una tariffa per i **token di input** (quelli che invii) e una tariffa diversa, spesso più alta, per i **token di output** (quelli che il modello scrive in risposta). Gli abbonamenti, come quelli delle app di chat, nascondono tutto dietro un prezzo mensile, ma impongono comunque dei limiti d'uso, e quei limiti sono legati al consumo di token.

### 2. I token determinano il limite di memoria

Ogni modello ha una **finestra di contesto**, cioè il numero massimo di token che può gestire in una singola conversazione. Contano il tuo prompt, i messaggi precedenti, gli eventuali file allegati e la risposta del modello. Quando raggiungi il limite, l'app rifiuta la richiesta, taglia i messaggi più vecchi oppure li riassume. La nostra guida sulla [finestra di contesto](https://aistepguide.com/it/guides/finestra-di-contesto-ia-spiegata/) approfondisce l'argomento.

### 3. I token influiscono sulla velocità

I modelli generano il testo un token alla volta. Una risposta più lunga impiega più tempo ad arrivare, e un input più lungo richiede più tempo per essere elaborato. Se vuoi risposte più rapide, chiedi output più brevi.

### 4. I token influiscono sulla qualità

Più token non significa sempre meglio. Un prompt enorme e disordinato può seppellire l'istruzione importante. Dare al modello esattamente ciò che gli serve, e non di più, spesso migliora la risposta oltre ad abbassare il costo.

## Come consumare meno token

Ecco alcune abitudini che funzionano con quasi ogni strumento.

1. **Apri una nuova chat per ogni nuovo argomento.** Una conversazione lunga viene reinviata al modello a ogni turno, quindi i vecchi messaggi irrilevanti continuano a costarti.
2. **Sii preciso sull'output.** "Riassumi in cinque punti elenco" è più economico e più utile di una richiesta generica.
3. **Incolla solo ciò che serve** (le nostre [abitudini per scrivere prompt](https://aistepguide.com/it/guides/come-scrivere-prompt-efficaci/) spiegano come). Al posto di un documento intero, incolla la sezione rilevante, oppure chiedi al modello di lavorare a partire da un breve riassunto scritto da te.
4. **Elimina il superfluo.** Firme delle email, intestazioni ripetute e lunghe avvertenze aggiungono token senza aggiungere significato.
5. **Usa la struttura con giudizio.** Un elenco puntato ordinato è di solito più leggero di lunghi paragrafi di contesto, ma un JSON con molti livelli può pesare più del testo semplice.
6. **Riutilizza le istruzioni stabili.** Se invii ogni volta le stesse istruzioni lunghe, valuta il [prompt caching](https://aistepguide.com/it/guides/prompt-caching-spiegato/), che molti provider offrono per ridurre il costo del testo ripetuto.
7. **Scegli la dimensione giusta del modello.** I modelli più piccoli costano meno per token e spesso bastano per compiti semplici come la classificazione o la formattazione.

## Equivoci comuni

**"Un token è una parola."** Non è vero. Le parole brevi e comuni sono spesso un solo token, ma parole lunghe, nomi propri e numeri possono richiederne diversi.

**"I token riguardano solo ciò che scrivo io."** Neanche questo è vero. Contano anche le istruzioni di sistema, i messaggi precedenti, i file caricati, i risultati degli strumenti (per esempio quelli di un [server MCP](https://aistepguide.com/it/guides/cos-e-mcp-model-context-protocol/)) e la risposta del modello.

**"Se la risposta è breve, il conto è basso."** Alcuni modelli spendono token aggiuntivi per il ragionamento interno prima di rispondere, e questi token di ragionamento possono essere fatturati come output. Controlla nella documentazione del tuo provider come funziona per il modello che usi.

**"Tutti i provider contano allo stesso modo."** Non è così. Controlla sempre il contatore del modello specifico che stai usando.

## Un piccolo esempio pratico

Immagina di incollare un report di 3.000 parole e di chiedere un riassunto. Con la regola pratica, il report vale circa 4.000 token. Aggiungi un'istruzione di 50 parole, circa 70 token, e ricevi un riassunto di 200 parole, circa 270 token. In quel singolo turno hai inviato circa 4.070 token di input e ne hai ricevuti circa 270 di output. Se ora fai una domanda di approfondimento nella stessa chat, molte app inviano di nuovo l'intero scambio precedente, quindi il turno successivo parte con oltre 4.300 token prima ancora che tu abbia scritto una parola. Ecco perché aprire una chat nuova, o chiedere al modello di lavorare da un breve riassunto, fa risparmiare così tanto.

## Approfondimento per esperti

**Come funziona davvero il conteggio.** La maggior parte dei tokenizer usa una variante del byte pair encoding: le sequenze di caratteri frequenti diventano una singola voce del vocabolario, quelle rare vengono spezzate. Per questo `acqua` può essere un solo token e un cognome poco comune ne richiede diversi. I vocabolari cambiano da una generazione di modelli all'altra. Secondo la documentazione di Anthropic, Claude 4.7 e i modelli successivi usano un tokenizer più recente che produce circa il 30 percento di token in più a parità di testo: se hai un vecchio budget stimato, ricontalo prima di riutilizzarlo.

**Contali tu (solo codifiche OpenAI).** Installa con `pip install tiktoken`, poi:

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

Lo script non conta i token di Claude o di Gemini: per quelli usa gli endpoint dei provider indicati sopra. Lancialo sui tuoi prompt reali, non sui nostri esempi.

**Calcolo del costo (ipotesi dichiarate).** Supponi che una chat parta con un prompt di sistema da 1.000 token e che ogni turno aggiunga 500 token (il tuo messaggio più la risposta), senza caching. Il turno *n* invia circa 1.000 + 500 x (n - 1) token di input. In 10 turni ti vengono fatturati circa 32.500 token di input, anche se la chat finisce a circa 6.000 token. Il costo è `(input x prezzo_in + output x prezzo_out) / 1.000.000`, con i prezzi per milione di token della pagina tariffe del tuo provider.

**Errori tipici da evitare:**

- Stimare dal numero di parole per vietnamita, portoghese, codice o JSON, dove il rapporto cambia.
- Dimenticare l'input nascosto: definizioni degli strumenti, prompt di sistema, documenti recuperati.
- Dimenticare che i token di ragionamento possono contare come output.
- Impostare un limite di output troppo basso e ricevere una risposta troncata a metà frase.
- Trattare il conteggio come esatto: Anthropic stessa lo definisce una stima.

**Quando questi consigli NON valgono.** Se usi solo un'app di chat a tariffa fissa e non raggiungi mai i limiti, contare i token non vale il tuo tempo. Inoltre la regola dei quattro caratteri vale per l'inglese: per l'italiano e le altre lingue, misura.

## Punti chiave da ricordare

- Un token è un piccolo frammento di testo, più o meno quattro caratteri in inglese.
- Input e output vengono entrambi contati, e di solito entrambi fatturati.
- Le finestre di contesto si misurano in token, quindi i token limitano quanto un modello può "ricordare" in una volta.
- Lingua, codice e formattazione cambiano il conteggio: usa un contatore vero quando conta.
- Prompt brevi e mirati, chat nuove e caching sono i risparmi più facili.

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
