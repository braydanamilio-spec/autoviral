---
id: tokens
title: Guida rapida ai token: miti, fatti e come contarli
description: Che cos'è un token, come stimarlo (circa 4 caratteri o 0,75 parole) e sei miti che fanno costare di più le chat, con esempi di conteggio svolti.
date: 2026-11-18
updated: 2026-12-02
verified: 2026-12-02
format: myth-fact
tags: token | finestra di contesto | costo | prompt caching | conteggio
value: Sei miti comuni sui token, ciascuno con un conteggio svolto che puoi ripetere, più una checklist di dieci punti per risparmiare.
image: /img/resources/tokens-cheat-sheet.svg
image_alt: Grafico a barre che mostra i token di input in crescita da 3.050 a 3.750 in tre turni di una stessa chat, con la regola pratica per l'inglese.
---

Un'amica incolla in una chat un rapporto di tre pagine e fa tre domande brevi. Pensa di aver speso poche centinaia di token. In molte configurazioni di chat ha inviato circa 10.200 token di input, perché ogni turno si è portato dietro di nuovo il rapporto. I numeri qui sotto sono un esempio con ipotesi dichiarate, non la misura di un prodotto in particolare.

![I token di input crescono a ogni turno di una chat|Esempio: un rapporto da 3.000 token più tre domande brevi. Illustrazione, non una misura.](/img/resources/tokens-cheat-sheet.svg)

Questa pagina passa in rassegna sei miti sui token. Ognuno ha il fatto, un conteggio che puoi ripetere e il modo di verificarlo da solo. In fondo trovi una checklist da stampare.

## Prima di tutto: che cos'è un token

Un token è un blocco di testo che il modello legge o scrive. Può essere una parola intera, parte di una parola, un segno di punteggiatura o un pezzo di codice. Un programma chiamato tokenizzatore taglia il tuo testo in questi blocchi prima che il modello lo veda. Nella nostra [guida agli LLM in parole semplici](@guide:llm-explained) vedi dove si colloca.

Per l'inglese comune, una regola approssimativa basta per pianificare:

| Voce | Token approssimativi |
| --- | --- |
| 1 token | circa 4 caratteri o 0,75 parole |
| 100 parole | da 130 a 140 |
| 1 pagina (500 parole) | da 650 a 700 |
| 1.000 parole | da 1.300 a 1.400 |

Sono stime. I conteggi esatti dipendono dal modello, perché ogni famiglia di modelli ha il proprio tokenizzatore.

## Mito 1: «Un token è una parola»

**Che cosa è vero:** un token è spesso più piccolo o più grande di una parola. Le parole brevi e comuni di solito sono un token. Le parole lunghe o rare si spezzano in più pezzi. Numeri, emoji e codice spesso si spezzano molto.

**Contalo:** Prendi 1.000 parole inglesi. Con 0,75 parole per token, dividi: 1.000 / 0,75 = circa 1.333 token. Corrisponde alla tabella.

**Verifica:** Incolla il tuo testo nel contatore di token del tuo fornitore. Anthropic documenta il [conteggio dei token](https://docs.anthropic.com/en/docs/build-with-claude/token-counting) e OpenAI offre una [pagina del tokenizzatore](https://platform.openai.com/tokenizer) per i suoi modelli.

## Mito 2: «Conta solo quello che scrivo io»

**Che cosa è vero:** contano entrambi i lati: i token di input (quelli che invii) e i token di output (quelli che il modello scrive). I fornitori di solito li prezzano separatamente. Controlla la pagina dei prezzi aggiornata del tuo fornitore per le tariffe reali.

**Contalo:** Invii una richiesta di 500 parole (circa 675 token) e ricevi una risposta di 800 parole (circa 1.075 token). Quel turno ha usato circa 1.750 token in tutto, e più della metà era la risposta.

**Verifica:** La maggior parte delle API restituisce un campo di utilizzo con i conteggi di input e output per ogni chiamata. In un'app di chat, cerca un indicatore di utilizzo o di contesto, se esiste.

## Mito 3: «Ogni nuovo messaggio riparte da zero»

**Che cosa è vero:** il modello non ha memoria tra una chiamata e l'altra. Per continuare una conversazione, l'app reinvia i messaggi precedenti. Quindi ogni turno tende a essere più grande del precedente.

**Esempio svolto (le nostre ipotesi):** Un rapporto di 3.000 token. Ogni domanda è di 50 token. Ogni risposta è di 300 token. L'app reinvia tutto a ogni turno e non accorcia la cronologia.

| Turno | Che cosa viene inviato | Token di input | Output |
| --- | --- | --- | --- |
| 1 | rapporto + domanda | 3.050 | 300 |
| 2 | turno 1 (input + risposta) + nuova domanda | 3.400 | 300 |
| 3 | turno 2 (input + risposta) + nuova domanda | 3.750 | 300 |
| Totale | | 10.200 | 900 |

Se avessi aperto una nuova chat con la sola sezione che ti serviva (diciamo 500 token), tre turni costerebbero molto meno. Alcune app tagliano o comprimono i messaggi vecchi, quindi i tuoi totali reali possono essere diversi.

**Verifica:** Chiama l'API due volte e confronta i conteggi di input riportati, oppure guarda l'indicatore di contesto se la tua app ce l'ha.

## Mito 4: «Una finestra di contesto più grande significa che devo riempirla»

**Che cosa è vero:** la finestra di contesto è il massimo che un modello può gestire in una conversazione, input e output insieme. È un limite, non un obiettivo. Una finestra più piena costa di più ed è più lenta, e il passaggio rilevante può perdersi in mezzo al resto. La [documentazione sulle finestre di contesto](https://platform.claude.com/docs/en/build-with-claude/context-windows) di Anthropic spiega che cosa riempie la finestra. La nostra [guida alla finestra di contesto](@guide:context) tratta l'aspetto pratico.

**Contalo:** Supponi che la tua finestra sia di 200.000 token. Un libro di 600 pagine a circa 650 token per pagina fa circa 390.000 token. Non ci sta. Un capitolo di 10 pagine (circa 6.500 token) ci sta largamente e di solito dà una risposta più nitida.

**Verifica:** Fai una domanda la cui risposta sta a metà di un testo lungo incollato e vedi se il modello la trova. Poi ripeti con la sola parte rilevante.

## Mito 5: «Le altre lingue e il codice costano uguale»

**Che cosa è vero:** la regola dei 4 caratteri vale per la prosa inglese. Molte altre lingue, il codice sorgente, il JSON e le tabelle di solito richiedono più token a parità di significato. L'entità della differenza dipende dal tokenizzatore, quindi non diamo un moltiplicatore fisso.

**Contalo:** Non tirare a indovinare. Prendi lo stesso paragrafo in due lingue e passa entrambi nel contatore. Confronta i totali.

**Verifica:** Conta sempre i tuoi dati reali quando il lavoro è grande o si ripete.

## Mito 6: «Il ragionamento e gli strumenti sono gratis»

**Che cosa è vero:** alcuni modelli spendono token per un ragionamento interno prima della risposta visibile. Anche le chiamate agli strumenti e i loro risultati finiscono nel contesto. Controlla la documentazione del tuo fornitore per vedere come vengono fatturati e contati per il modello che usi.

**Contalo:** Un agente che chiama cinque volte uno strumento di ricerca, con risultati da circa 800 token ciascuno, aggiunge circa 4.000 token prima di scrivere qualsiasi cosa. Nella nostra [guida agli agenti IA](@guide:agents) vedi come crescono i cicli.

**Verifica:** Leggi i campi di utilizzo dopo un'esecuzione con strumenti, non solo il testo visibile.

## Errori comuni

- Stimare dalla sola risposta visibile e dimenticare la cronologia reinviata.
- Incollare un documento intero quando serve una sezione.
- Tenere aperta una chat per giorni su argomenti non collegati.
- Fidarsi della regola dei 4 caratteri per codice, tabelle o testo non inglese.
- Tagliare i token così tanto che il prompt perde il contesto di cui il modello ha bisogno. Meno token non è sempre meglio; meglio meno token, ma migliori.

## Approfondimento

**I tokenizzatori sono diversi.** Lo stesso testo dà conteggi diversi con modelli diversi, quindi un budget costruito su un tokenizzatore può risultare sbagliato su un altro. Conta con il tokenizzatore del modello che chiamerai.

**La cache cambia il prezzo dell'input ripetuto.** Se invii le stesse istruzioni lunghe o lo stesso documento a ogni chiamata, il [prompt caching](@guide:caching) può abbassare il costo della parte ripetuta. Supporto, dimensioni minime e limiti di tempo cambiano da fornitore a fornitore, quindi leggi la documentazione aggiornata. Vedi la [documentazione di Anthropic sul prompt caching](https://docs.anthropic.com/en/docs/build-with-claude/prompt-caching).

**Recupero invece di incollare.** Se la fonte è grande, il [recupero (RAG)](@guide:rag) invia solo i passaggi che contano per ogni domanda.

**Scelta del modello.** Un modello più piccolo spesso basta per compiti semplici. La nostra [guida alla scelta del modello](@guide:choosing-an-ai-model) propone un metodo per decidere.

**Quando questo non vale:** se usi un piano di chat a tariffa fissa e non chiami mai un'API, potresti non pagare per token. Il limite di contesto e la velocità valgono comunque.

## Domande frequenti

### Quanti token sono 1.000 parole?

Per la prosa inglese, circa da 1.300 a 1.400. Consideralo una stima e conta con lo strumento del tuo fornitore quando è importante.

### Pago token che non vedo?

Forse. Cronologia reinviata, istruzioni di sistema, risultati degli strumenti e ragionamento possono contare tutti. Controlla i campi di utilizzo che il tuo fornitore restituisce.

### Un prompt più corto dà sempre una risposta migliore?

No. Taglia il testo ripetuto e irrilevante, ma tieni i fatti che il modello non può conoscere. La nostra [guida alle abitudini per i prompt](@guide:prompts) mostra che cosa tenere.

### Perché la mia chat lunga peggiora col tempo?

Il contesto si riempie di materiale vecchio e i fatti chiave possono perdersi. Riassumi la conversazione, poi apri una nuova chat con il riassunto.

### Un token è uguale in ogni modello?

No. Ogni famiglia di modelli ha il proprio tokenizzatore e le proprie regole di conteggio.

**Fonti (controllate il 2026-12-02)**

- [Anthropic: token counting](https://docs.anthropic.com/en/docs/build-with-claude/token-counting)
- [Anthropic: context windows](https://platform.claude.com/docs/en/build-with-claude/context-windows)
- [Anthropic: prompt caching](https://docs.anthropic.com/en/docs/build-with-claude/prompt-caching)
- [OpenAI: tokenizer tool](https://platform.openai.com/tokenizer)

## Correlati

- [Che cosa sono i token? L'articolo completo](@guide:tokens)
- [La finestra di contesto spiegata](@guide:context)
- [Il prompt caching spiegato](@guide:caching)
- [Analisi di un prompt: da pessimo a buono](@res:prompts)
- [RAG per principianti](@guide:rag)

## Checklist da stampare {#print}

### Che cos'è un token

- [ ] Un token è un blocco di testo: una parola, parte di una parola, un segno di punteggiatura o un pezzo di codice.
- [ ] Contano sia i token di input (quelli che invio) sia i token di output (quelli che il modello scrive).
- [ ] Finestra di contesto = il massimo di token in una conversazione, input e output insieme.

### Regola pratica (testo inglese)

- [ ] 1 token è circa 4 caratteri o 0,75 parole.
- [ ] 100 parole sono da 130 a 140 token; 1 pagina (500 parole) da 650 a 700; 1.000 parole da 1.300 a 1.400.
- [ ] Altre lingue, codice e dati molto formattati di solito ne richiedono di più; per i numeri esatti uso il contatore di token del mio fornitore.

### Risparmio

- [ ] Apro una nuova chat quando cambia l'argomento.
- [ ] Chiedo un formato e una lunghezza di output precisi.
- [ ] Incollo solo la parte rilevante di un documento.
- [ ] Ho tolto firme, intestazioni ripetute e testo standard.
- [ ] Ho sostituito le spiegazioni lunghe con un breve elenco puntato.
- [ ] Riutilizzo le istruzioni stabili con il prompt caching quando il mio fornitore lo supporta.
- [ ] Uso un modello più piccolo per i compiti semplici.
- [ ] Ho controllato il conteggio reale dei token per i lavori importanti o costosi.
- [ ] So che ragionamento e risultati degli strumenti possono aggiungere token.
- [ ] Ho chiesto al modello di riassumere le conversazioni lunghe prima di continuare.

### Promemoria

- [ ] Meglio meno token, ma migliori: un prompt mirato di solito costa meno e dà una risposta migliore.
