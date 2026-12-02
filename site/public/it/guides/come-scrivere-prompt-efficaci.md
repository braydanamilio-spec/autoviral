# Come scrivere prompt efficaci: 7 abitudini che funzionano

> Sette abitudini per scrivere prompt per IA più chiari: esempi prima e dopo, un modello riutilizzabile e come correggere risposte deboli.

Questa è la guida per l'uso quotidiano: sette abitudini e un modello da copiare. Se invece sviluppi prodotti o ti serve il catalogo delle tecniche avanzate (catena di ragionamento, valutazioni, output strutturati), cerca la nostra guida al prompt engineering per chi comincia.

Un prompt è il testo che dai a un modello di IA per dirgli cosa vuoi. I buoni prompt non sono formule magiche né frasi segrete. Sono **istruzioni chiare con il contesto giusto**, le stesse che daresti a un collega capace appena arrivato, che non sa nulla della tua situazione. Se ti chiedi come scrivere prompt per intelligenza artificiale che diano risultati migliori, questa guida ti offre sette abitudini valide con qualsiasi assistente importante, un modello da riutilizzare e un metodo semplice per riparare una risposta deludente.

## Perché i prompt contano

Un modello prevede una risposta utile a partire dal testo che riceve. Se la tua richiesta è vaga, il modello deve indovinare pubblico, lunghezza, formato e obiettivo, e le sue ipotesi spesso differiranno da quelle che avevi in mente. La soluzione raramente è "una formulazione più astuta". Di solito sono **informazioni più specifiche**.

## Abitudine 1: indica l'obiettivo e il destinatario

Debole: "Spiega i token."

Meglio: "Spiega cosa sono i token a un titolare di piccola impresa che non ha mai usato un'API di IA. Vuole capire perché la sua fattura aumenta."

Nominare il lettore dice al modello cosa includere, cosa tralasciare e quale tono usare. Nominare lo scopo gli dice che aspetto ha una buona risposta.

## Abitudine 2: fornisci il contesto che il modello non può conoscere

Il modello non conosce la tua azienda, i tuoi file, i tuoi vincoli né ciò che hai provato ieri. Aggiungi i fatti che contano:

- chi sei e a cosa serve il compito
- il contesto rilevante, incollato o riassunto
- vincoli come budget, scadenza, strumenti o limiti di parole
- ciò che hai già provato

Non incollare tutto, però. Il testo in più costa [token](https://aistepguide.com/it/guides/cosa-sono-i-token-ia/) e può distrarre. Includi ciò che servirebbe a una persona intelligente ma esterna alla situazione.

## Abitudine 3: di' esattamente che aspetto deve avere l'output

Descrivi il formato: una tabella, cinque punti elenco, un'email di 150 parole, un JSON con campi nominati, un piano numerato. Se vuoi un certo ordine o certi titoli, elencali.

Debole: "Dammi idee per una newsletter."

Meglio: "Dammi 8 idee di argomenti per una newsletter rivolta a fotografi principianti. Presenta una tabella con tre colonne: titolo, taglio in una frase e perché i lettori la aprirebbero."

## Abitudine 4: mostra un esempio

Uno o due esempi dello stile o della struttura che vuoi spesso battono paragrafi di descrizione. Si chiama **few-shot prompting**. La [guida al prompting di Anthropic](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices) considera gli esempi uno dei modi più affidabili per orientare formato, tono e struttura e ne suggerisce diversi e vari, mentre la [guida al prompt engineering di OpenAI](https://developers.openai.com/api/docs/guides/prompt-engineering) raccomanda poche coppie di input e output differenziate.

```
Riscrivi i nomi dei prodotti in questo stile:
Input: "Super Mega Frullatore 3000"
Output: "Frullatore 3000 - silenzioso, caraffa da 1,5 L"
Input: "Ultra Pulito Aspira X"
Output:
```

Assicurati che gli esempi corrispondano a ciò che vuoi davvero, perché il modello copierà i loro schemi, compresi quelli accidentali.

## Abitudine 5: scomponi i compiti grandi in passaggi

Richieste ampie e ingarbugliate producono risposte confuse. Dividi il lavoro:

1. Chiedi una scaletta.
2. Rivedila e correggila.
3. Chiedi ogni sezione una alla volta.
4. Chiedi una revisione finale in base a una checklist.

Puoi anche chiedere al modello di pianificare prima: "Prima di scrivere, elenca i passaggi che seguirai e le informazioni che ti mancano." Lasciare che il modello ponga domande fa spesso risparmiare diversi giri di correzioni. Quando il lavoro a passaggi diventa automatico, con strumenti e cicli, si entra nel territorio degli [agenti IA](https://aistepguide.com/it/guides/agenti-ia-cosa-sono/).

## Abitudine 6: definisci cosa significa "buono"

Dai al modello criteri su cui verificarsi: "Usa solo i fatti presenti nel testo qui sotto", "Mantieni le frasi sotto le 20 parole", "Indica il numero del paragrafo per ogni affermazione", "Se non sei sicuro, dillo invece di tirare a indovinare."

Quell'ultima istruzione è importante. I modelli linguistici possono produrre testo sicuro di sé ma sbagliato (le [allucinazioni](https://aistepguide.com/it/guides/allucinazioni-ia-cosa-sono/)). Chiedere loro di distinguere i fatti dalle ipotesi, e verificare tu stesso le affermazioni importanti, fa parte di un uso responsabile.

## Abitudine 7: itera come un editor

Il tuo primo prompt è una bozza. Leggi la risposta, individua la lacuna e rispondi con una correzione mirata:

- "Più breve, e togli il gergo."
- "Tieni le sezioni 1 e 3, riscrivi la sezione 2 per principianti."
- "Hai ipotizzato un pubblico statunitense. I lettori sono in Italia."

Un feedback specifico batte "riprova". Se la conversazione si fa lunga e confusa, apri una nuova chat con un breve riassunto di ciò che hai imparato. Nella nostra guida sulla [finestra di contesto](https://aistepguide.com/it/guides/finestra-di-contesto-ia-spiegata/) trovi il perché funziona.

## Un modello di prompt riutilizzabile

Copia questo schema e compila le parentesi:

```
Ruolo: Sei [ruolo] e aiuti [destinatario].
Obiettivo: [a cosa serve il risultato].
Contesto: [fatti, materiale incollato, vincoli].
Compito: [la cosa specifica da fare].
Formato: [struttura, lunghezza, tono].
Criteri di qualità: [regole da rispettare; di' se non sei sicuro].
```

Non servono tutte le righe ogni volta. Una richiesta breve con obiettivo e formato chiari batte già la maggior parte dei prompt di una riga.

## Correggere una risposta debole: una diagnosi rapida

| Sintomo | Causa probabile | Rimedio |
| --- | --- | --- |
| Troppo generica | Mancano destinatario o contesto | Aggiungi a chi è rivolta e uno scenario concreto |
| Formato sbagliato | Formato non indicato | Specifica struttura e lunghezza |
| Troppo lunga | Nessun limite di lunghezza | Fissa un numero di parole o di elementi |
| Fatti inventati | Il modello tira a indovinare | Fornisci il testo di partenza, chiedi di rispondere "non so" se incerto |
| Ignora una regola | Regola sepolta in un prompt lungo | Spostala in fondo, rendila breve ed esplicita |
| Incoerente tra una prova e l'altra | Istruzione vaga | Aggiungi un esempio e una checklist |

## Le parole magiche servono?

Frasi come "fai un respiro profondo" o "sei il miglior esperto al mondo" sono per lo più folclore. Le istruzioni di ruolo possono aiutare il modello a scegliere vocabolario e livello, ma un compito concreto, il contesto e il formato contano molto di più. Prova le modifiche sul tuo compito invece di fidarti di un consiglio virale.

## Sicurezza e privacy: le basi

Non incollare password, dati privati dei clienti o documenti riservati in uno strumento se non ne comprendi e accetti la politica sui dati. Controlla nelle impostazioni dell'app che usi se le conversazioni possono essere utilizzate per migliorare i modelli (per esempio, le [FAQ di OpenAI sui controlli dei dati](https://help.openai.com/en/articles/7730893-data-controls-faq) spiegano come funziona l'interruttore). Per un quadro completo, leggi la guida a come [usare l'IA in sicurezza](https://aistepguide.com/it/guides/usare-ia-in-sicurezza/).

## Approfondimento per esperti

**Schema decisionale: quale abitudine per prima?**

| Il tuo problema | Prova prima | Compromesso |
| --- | --- | --- |
| L'output è generico | Abitudini 1 e 2 (destinatario, contesto) | Prompt più lungo, più token |
| Il formato continua a sfuggire | Abitudine 3, poi 4 (esempio) | Il modello può copiare dettagli casuali del tuo esempio |
| Un compito di ragionamento o in più parti va storto | Abitudine 5 (passaggi) | Più turni, più costo |
| I fatti sono sbagliati | Incolla il testo di partenza, ammetti "non so" | Il testo devi fornirlo e controllarlo tu |
| Ti serve lo stesso risultato ogni giorno | Salva un modello e testalo | Manutenzione quando cambia il modello |

**Modello per il materiale incollato.** Racchiudi il testo non fidato tra delimitatori, così il modello distingue i dati dalle istruzioni. Sia la guida di OpenAI sia quella di Anthropic suggeriscono delimitatori o tag in stile XML a questo scopo:

```
<instructions>
Riassumi il testo in <source> in 5 punti per [destinatario].
Usa solo i fatti presenti in <source>. Se manca qualcosa, scrivi "non indicato".
</instructions>
<source>
[incolla qui il testo]
</source>
```

Aiuta, ma non ti mette al sicuro. Se il testo incollato viene da una pagina web o da un'email, può contenere istruzioni proprie: prima di dare strumenti a un modello leggi la voce di OWASP sulla [prompt injection](https://genai.owasp.org/llmrisk/llm01-prompt-injection/).

**Routine di test su cinque casi (15 minuti).** Prima di fare affidamento su un prompt, provalo su cinque input reali: due tipici, uno cortissimo, uno disordinato, uno che dovrebbe essere rifiutato o ricevere la risposta "non so". Scrivi prima cosa ti aspetti, poi confronta. La guida di OpenAI consiglia inoltre di fissare una versione del modello e di costruire valutazioni (eval) per i prompt in produzione.

**Errori tipici:**

- Contraddirsi da soli ("sii breve" e "copri tutto").
- Incollare la stessa regola tre volte con parole diverse.
- Esempi tutti uguali, così il modello si adatta troppo.
- Fidarsi di un prompt che ha funzionato una volta sola: varia l'input.
- Considerare collaudato un prompt virale. Le sette abitudini non le abbiamo sottoposte a un benchmark nostro: derivano dalle guide dei fornitori e dalla pratica.

**Quando questi consigli NON valgono.** Per domande casuali e una tantum basta una frase semplice. Per le pipeline automatiche servono output strutturato e valutazione, che richiedono un approccio più ingegneristico. I modelli di ragionamento possono aver bisogno di meno guida passo passo: controlla la guida aggiornata del tuo fornitore.

## Punti chiave da ricordare

- Meglio specifico che ingegnoso: obiettivo, destinatario, contesto, formato e criteri di qualità.
- Gli esempi insegnano lo stile più in fretta delle descrizioni.
- Scomponi i lavori grandi in passaggi e itera con feedback mirato.
- Chiedi al modello di segnalare le incertezze e verifica i fatti importanti.
- Salva come modelli i prompt che funzionano.

Scarica qui sotto il [modello di prompt gratuito e la scheda di diagnosi](https://aistepguide.com/it/resources/modello-di-prompt/) per avere queste abitudini sempre a portata di mano.

**Fonti (controllate il 2026-12-02)**

- [Anthropic: Prompting best practices](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices)
- [OpenAI: Prompt engineering guide](https://developers.openai.com/api/docs/guides/prompt-engineering)
- [OWASP GenAI: LLM01 Prompt Injection](https://genai.owasp.org/llmrisk/llm01-prompt-injection/)
- [OpenAI Help: Data controls FAQ](https://help.openai.com/en/articles/7730893-data-controls-faq)

## Domande frequenti

### Quanto deve essere lungo un prompt?

Quanto serve per includere l'obiettivo, il contesto essenziale e il formato, e non di più. Un prompt breve e preciso batte uno lungo e vago.

### Devo essere gentile con l'IA?

Per i risultati la gentilezza è facoltativa. Contano di più istruzioni chiare. Usa il tono che ti mantiene coerente e che mette a suo agio il tuo team.

### I prompt funzionano allo stesso modo su ogni modello?

Le abitudini si trasferiscono bene, ma i modelli differiscono per stile e punti di forza. Se un prompt rende poco, prova piccole modifiche sul modello specifico che usi.

### Che differenza c'è tra system prompt e prompt dell'utente?

Un system prompt fissa regole permanenti e ruolo per l'intera conversazione, ed è spesso inserito dall'app o dallo sviluppatore. Il prompt dell'utente è la tua richiesta del momento. Entrambi contano nella finestra di contesto.

### L'IA può scrivere i miei prompt?

Sì. Puoi chiedere a un modello di trasformare un'idea grezza in un prompt strutturato oppure di farti prima delle domande di chiarimento. Rivedi il risultato e provalo prima di farci affidamento.

---
AI Step Guide · https://aistepguide.com/it/guides/come-scrivere-prompt-efficaci/
