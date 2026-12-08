---
id: prompts
title: Prompt sezionato: correggere un prompt debole riga per riga
description: Analisi riga per riga di un prompt debole: cosa costa ogni riga, come riscriverla, con un modello riutilizzabile e una routine di test.
date: 2026-11-21
order: 4
resource: prompts
related: tokens, agents, free-workflow
value: Aggiunge un rapido schema per decidere quale abitudine applicare, un modello con delimitatori per il testo incollato, una routine di prova in cinque casi e un elenco di errori tipici con link alle guide dei fornitori.
verified: 2026-12-06
sources: Anthropic, Prompting best practices|https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices;;OpenAI, Prompt engineering guide|https://developers.openai.com/api/docs/guides/prompt-engineering;;OWASP GenAI, LLM01 Prompt Injection|https://genai.owasp.org/llmrisk/llm01-prompt-injection/;;OpenAI Help, What are tokens and how to count them|https://help.openai.com/en/articles/4936856-what-are-tokens-and-how-to-count-them
format: teardown
opening: question
---

Perché la stessa IA dà a una persona una risposta precisa e utilizzabile e a un'altra una risposta insipida? Di solito il modello è lo stesso e la differenza sta nel prompt. Il prompt è il testo che dai a un modello per dirgli cosa vuoi. I buoni prompt non sono formule magiche: sono **istruzioni chiare con abbastanza contesto**, come quelle che daresti a un collega bravo ma appena arrivato, che non sa nulla della tua situazione.

Invece di elencare regole, questa guida prende **un prompt debole realistico**, lo smonta riga per riga e lo ricostruisce. Ogni correzione corrisponde a un'abitudine che puoi riutilizzare. È la guida per l'uso quotidiano; se sviluppi prodotti o ti serve il catalogo delle tecniche (catena di ragionamento, valutazioni, output strutturati), cerca la nostra guida al prompt engineering per chi comincia.

## Il paziente: un prompt debole (esempio)

Il prompt qui sotto è un **esempio scritto da noi per questa analisi**. È tipico di ciò che si invia, non è la citazione di una persona reale né un benchmark.

```
1  Sei il miglior esperto di marketing del mondo. Fai un bel respiro.
2  Scrivi qualcosa sul nostro nuovo abbonamento al caffè per la newsletter.
3  Fallo bene, non troppo lungo, creativo ma professionale.
4  Ecco i miei appunti: [tre pagine di appunti incollati]
5  Non fare errori.
```

Di solito ottieni un paragrafo generico ed entusiasta, con dettagli inventati, lunghezza sbagliata e un tono che andrebbe bene per qualsiasi prodotto. Vediamo perché, riga per riga.

## Smontaggio: cosa fa ogni riga

Numeri delle abitudini usati qui sotto: 1 obiettivo e destinatario, 2 contesto mancante, 3 formato dell'output, 4 esempi, 5 passi più piccoli, 6 una definizione di "buono", 7 iterare come un editor.

**Riga 1: "miglior esperto di marketing del mondo... fai un bel respiro".** In gran parte folklore. Un ruolo può aiutare il modello a scegliere lessico e livello, ma lusinghe e formule rituali non aggiungono informazione. Prova le modifiche sul tuo compito invece di fidarti di un trucco virale. La riga inoltre non dice chi è il lettore. *Rimedio: sostituiscila con obiettivo e destinatario (abitudine 1).* Nominare il lettore dice al modello cosa includere, cosa tralasciare e che tono usare.

> Debole: "Spiega i token."
> Meglio: "Spiega cosa sono i token a una titolare di una piccola attività che non ha mai usato un'API di IA. Vuole capire perché la sua fattura sale."

**Riga 2: "Scrivi qualcosa sul nostro nuovo abbonamento al caffè."** "Qualcosa" lascia al caso tipo di testo, scopo e invito all'azione. Il modello deve indovinare, e le sue ipotesi spesso differiscono dalle tue. *Rimedio: dichiara a cosa serve il risultato e qual è l'unico compito (abitudini 1 e 3).*

**Riga 3: "Fallo bene, non troppo lungo, creativo ma professionale."** Ogni aggettivo è impossibile da misurare. "Non troppo lungo" non ha un numero, "bene" non ha un test e "creativo ma professionale" tira in due direzioni. *Rimedio: descrivi il formato e dai limiti verificabili: una tabella, cinque punti, un'email di 150 parole, campi con nome (abitudine 3).* Ancora meglio, mostra un esempio (abitudine 4). La [guida al prompting di Anthropic](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices) considera gli esempi uno dei modi più affidabili per orientare formato, tono e struttura e ne suggerisce da 3 a 5. La [guida al prompt engineering di OpenAI](https://developers.openai.com/api/docs/guides/prompt-engineering) raccomanda poche coppie di input e output differenziate.

```
Riscrivi i nomi dei prodotti in questo stile:
Input: "Super Mega Frullatore 3000"
Output: "Frullatore 3000 - silenzioso, brocca da 1,5 l"
Input: "Ultra Pulito Aspira X"
Output:
```

Assicurati che gli esempi corrispondano a ciò che vuoi davvero, perché il modello ne copia gli schemi, anche quelli casuali.

**Riga 4: gli appunti incollati.** L'istinto è giusto (abitudine 2: dare il contesto che il modello non può conoscere), ma con due difetti. Tre pagine costano [token](@guide:tokens) (l'[articolo di aiuto di OpenAI](https://help.openai.com/en/articles/4936856-what-are-tokens-and-how-to-count-them) spiega come contarli) e possono seppellire l'istruzione, e nulla separa i dati dalle istruzioni. *Rimedio: includi solo ciò che serve a un estraneo intelligente e racchiudi il testo incollato tra tag.* Decidi anche se il compito è a un passo o a più passi (abitudine 5): per i lavori grandi chiedi prima una scaletta, rivedila, poi chiedi ogni sezione.

**Riga 5: "Non fare errori."** Non è verificabile, quindi non cambia nulla. Aiuta una regola che il modello può seguire: "Usa solo i fatti presenti negli appunti", "Se manca qualcosa, dillo invece di indovinare" (abitudine 6). I modelli linguistici possono produrre testo sicuro di sé ma sbagliato, quindi chiedere di distinguere fatti da ipotesi e verificare di persona le affermazioni importanti fa parte dell'uso responsabile. La nostra [guida alle allucinazioni](@guide:hallucination) approfondisce.

## La ricostruzione: prima e dopo

```diff
- Sei il miglior esperto di marketing del mondo. Fai un bel respiro.
- Scrivi qualcosa sul nostro nuovo abbonamento al caffè per la newsletter.
- Fallo bene, non troppo lungo, creativo ma professionale.
- Ecco i miei appunti: [tre pagine di appunti incollati]
- Non fare errori.
+ Ruolo: sei un copywriter che aiuta una piccola torrefazione.
+ Obiettivo: annunciare il nuovo abbonamento ai clienti attuali perché provino il primo mese.
+ Destinatari: appassionati di caffè a casa che già comprano i nostri chicchi; tono cordiale, niente gergo.
+ Compito: scrivi il testo breve per la newsletter.
+ Formato: un oggetto, poi da 90 a 110 parole, chiuso da una frase di invito all'azione.
+ Criterio di qualità: usa solo i fatti in <appunti>. Se mancano prezzo o data di consegna, scrivi "non indicato".
+ <appunti>
+ [solo i paragrafi pertinenti, non tre pagine]
+ </appunti>
```

Guarda cosa è cambiato: cinque righe vaghe sono diventate sei righe con etichetta più un blocco delimitato. Ogni etichetta risponde a una domanda su cui il modello altrimenti indovinerebbe. Il prompt è un po' più lungo e costa qualche token in più, ma elimina le congetture che causano un secondo e un terzo giro di correzioni.

## Dopo la prima risposta: correggi come un editor (abitudine 7)

Il tuo primo prompt è una bozza. Leggi la risposta, trova la lacuna e rispondi con una correzione mirata: "Più corto, e togli il gergo." "Tieni l'oggetto, riscrivi il corpo per principianti." "Hai dato per scontato un pubblico americano. I lettori sono in Italia." Un riscontro specifico batte "riprova". Se la conversazione si allunga e si ingarbuglia, apri una chat nuova con un breve riassunto di ciò che hai imparato, come spiega la nostra guida alla [finestra di contesto](@guide:context).

Quando la risposta resta debole, usa questa tabella per trovare la causa:

| Sintomo | Causa probabile | Rimedio |
| --- | --- | --- |
| Troppo generico | Mancano destinatario o contesto | Aggiungi per chi è e uno scenario concreto |
| Formato sbagliato | Formato non dichiarato | Specifica struttura e lunghezza |
| Troppo lungo | Nessun limite di lunghezza | Fissa un numero di parole o di voci |
| Fatti inventati | Il modello indovina | Fornisci il testo fonte, chiedi "non so" se è incerto |
| Ignora una regola | Regola sepolta in un prompt lungo | Spostala in fondo, rendila breve ed esplicita |
| Incoerente tra una prova e l'altra | Istruzione vaga | Aggiungi un esempio e una checklist |

## Modello riutilizzabile

Copia e compila le parentesi. Non servono tutte le righe ogni volta: una richiesta breve con obiettivo e formato chiari batte già la maggior parte dei prompt da una riga.

```
Ruolo: sei [ruolo] e aiuti [destinatari].
Obiettivo: [a cosa serve il risultato].
Contesto: [fatti, materiale incollato, vincoli].
Compito: [la cosa specifica da fare].
Formato: [struttura, lunghezza, tono].
Criterio di qualità: [regole da seguire; di' se non sei sicuro].
```

## Approfondimento per esperti

**Schema decisionale: quale correzione per prima?**

| Il tuo problema | Prova per prima | Compromesso |
| --- | --- | --- |
| L'output è generico | Destinatario e contesto (abitudini 1 e 2) | Prompt più lungo, più token |
| Il formato continua a sfuggire | Formato, poi esempio (abitudini 3 e 4) | Il modello può copiare dettagli casuali del tuo esempio |
| Un compito di ragionamento o a più parti va storto | Passi (abitudine 5) | Più turni, più costo |
| I fatti sono sbagliati | Incolla il testo fonte, ammetti "non so" | Devi fornire e controllare la fonte |
| Ti serve lo stesso risultato ogni giorno | Salva un modello e collaudalo | Manutenzione quando il modello cambia |

**Modello per il materiale incollato.** Racchiudi il testo non fidato perché il modello distingua dati e istruzioni. Le guide sia di OpenAI sia di Anthropic suggeriscono delimitatori o tag in stile XML:

```
<instructions>
Riassumi il testo in <source> in 5 punti per [destinatari].
Usa solo i fatti presenti in <source>. Se manca qualcosa, scrivi "non indicato".
</instructions>
<source>
[incolla qui il testo]
</source>
```

Aiuta, ma non ti mette al sicuro. Se il testo incollato viene da una pagina web o da un'email, può contenere istruzioni proprie: prima di dare strumenti a un modello leggi la voce di OWASP sulla [prompt injection](https://genai.owasp.org/llmrisk/llm01-prompt-injection/) e la nostra [guida agli agenti](@guide:agents) per capire cosa cambiano gli strumenti.

**Routine di cinque casi (15 minuti).** Prima di fare affidamento su un prompt, eseguilo su cinque input reali: due tipici, uno cortissimo, uno disordinato, uno che dovrebbe essere rifiutato o ricevere "non so". Scrivi prima cosa ti aspetti, poi confronta. La guida di OpenAI consiglia anche di fissare la versione del modello e costruire valutazioni per i prompt in produzione.

**Modi di fallire:**

- Contraddirsi ("sii breve" e "copri tutto").
- Incollare la stessa regola tre volte con parole diverse.
- Esempi tutti uguali, così il modello si adatta troppo.
- Fidarsi di un prompt che ha funzionato una volta. Varia l'input.

**Privacy.** Non incollare password, dati privati dei clienti o documenti riservati in uno strumento se non ne comprendi e accetti la politica sui dati. Controlla nelle impostazioni se le conversazioni possono essere usate per migliorare i modelli (le [FAQ di OpenAI sui controlli dei dati](https://help.openai.com/en/articles/7730893-data-controls-faq) spiegano come funziona l'interruttore). Per un quadro completo, leggi la guida a come [usare l'IA in sicurezza](@guide:safety).

**Quando questo non vale:** Per domande casuali una tantum, una frase semplice basta. Per le pipeline automatizzate servono output strutturato e valutazione. I modelli di ragionamento possono richiedere meno guida passo per passo: controlla la guida attuale del fornitore. Non abbiamo misurato noi queste abitudini: vengono dalle indicazioni dei fornitori e dalla pratica, e il prompt d'esempio qui sopra è illustrativo.

## Punti chiave

- Meglio specifico che furbo: obiettivo, destinatario, contesto, formato e criterio di qualità.
- Sostituisci gli aggettivi con limiti verificabili.
- Gli esempi insegnano lo stile più in fretta delle descrizioni.
- Spezza i lavori grandi in passi e itera con correzioni mirate.
- Chiedi al modello di segnalare l'incertezza e verifica i fatti importanti.
- Salva come modelli i prompt che funzionano.

Scarica qui sotto il [modello di prompt e la scheda di diagnosi](@res:prompts) gratuiti per avere queste abitudini a portata di mano.

**Fonti (controllate il 2026-12-06)**

- [Anthropic: Prompting best practices](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices)
- [OpenAI: Prompt engineering guide](https://developers.openai.com/api/docs/guides/prompt-engineering)
- [OWASP GenAI: LLM01 Prompt Injection](https://genai.owasp.org/llmrisk/llm01-prompt-injection/)
- [OpenAI Help: Data controls FAQ](https://help.openai.com/en/articles/7730893-data-controls-faq)
- [OpenAI: What are tokens and how to count them](https://help.openai.com/en/articles/4936856-what-are-tokens-and-how-to-count-them)

## Domande frequenti

### Quanto deve essere lungo un prompt?

Quanto serve per includere obiettivo, contesto essenziale e formato, e non di più. Un prompt breve e preciso batte uno lungo e vago.

### Devo essere gentile con l'IA?

La cortesia non è necessaria per i risultati. Contano di più le istruzioni chiare. Usa il tono che ti mantiene coerente e mette a suo agio il tuo team.

### I prompt funzionano allo stesso modo su ogni modello?

Le abitudini si trasferiscono bene, ma i modelli differiscono per stile e punti di forza. Se un prompt rende poco, prova piccole modifiche sul modello specifico che usi.

### Che differenza c'è tra prompt di sistema e prompt dell'utente?

Il prompt di sistema fissa regole e ruolo validi per tutta la conversazione, di solito inseriti dall'app o dallo sviluppatore. Il prompt dell'utente è la tua richiesta del momento. Entrambi contano per la finestra di contesto.

### Può l'IA scrivere i miei prompt?

Sì. Puoi chiedere a un modello di trasformare un'idea grezza in un prompt strutturato oppure di farti prima delle domande di chiarimento. Rivedi il risultato e collaudalo prima di fidarti.
