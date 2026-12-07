---
id: choose-approach
title: Prompting, RAG o fine-tuning: come scegliere
description: Prompting, RAG e fine-tuning a confronto diretto: una tabella decisionale con punteggi, una guida ai sintomi e un test su 30 casi da eseguire prima di spendere soldi.
date: 2026-12-02
updated: 2026-12-02
verified: 2026-12-02
format: head-to-head
tags: prompting | rag | fine-tuning | valutazione | guida alla decisione
value: Una tabella a punteggio ponderato e un piccolo metodo con set di test per scegliere tra prompting, RAG e fine-tuning in base ai dati e non alle abitudini.
image: /img/resources/prompt-rag-finetune-decision-sheet.svg
image_alt: Grafico a barre del punteggio ponderato di prompting, RAG e fine-tuning in un progetto di esempio di bot per l'assistenza clienti
---

Un team costruisce un bot per l'assistenza. Le risposte sono cortesi ma sbagliate sulla politica dei rimborsi. Qualcuno dice «ci serve il fine-tuning». Qualcun altro dice «ci serve un database vettoriale». Entrambi tirano a indovinare. Le risposte sbagliate nascono da fatti mancanti, e una delle tre opzioni risolve il problema molto meglio delle altre. Questa pagina mette le tre opzioni una accanto all'altra, poi mostra come assegnare un punteggio con i tuoi numeri.

![Punteggi ponderati di esempio: prompting 33, RAG 45, fine-tuning 20 (progetto ipotetico)|Punteggio ponderato per un progetto di esempio. I tuoi pesi saranno diversi.](/img/resources/prompt-rag-finetune-decision-sheet.svg)

## Le tre opzioni in breve

- Il **prompting** cambia ciò che chiedi. Scrivi istruzioni più chiare, aggiungi esempi, fissi un formato.
- Il **RAG** (retrieval-augmented generation, generazione potenziata dal recupero) cambia ciò che il modello vede. Il tuo software cerca il testo giusto e lo inserisce nel prompt. Vedi [il RAG per principianti](@guide:rag).
- Il **fine-tuning** cambia il comportamento del modello. Lo addestri ulteriormente su esempi dell'output che vuoi ottenere.

Una regola utile dalla guida all'accuratezza di OpenAI: dividi i problemi in **problemi di contesto** (il modello non ha le conoscenze) e **problemi di comportamento** (formato, tono e ragionamento sono incoerenti). I problemi di contesto indicano il RAG. I problemi di comportamento indicano il fine-tuning. Entrambi partono dal prompting, perché scrivere un buon prompt ti costringe a definire che cosa significa «buono».

## Confronto diretto

| Criterio | Prompting | RAG | Fine-tuning |
| --- | --- | --- | --- |
| Che cosa cambia | La domanda | Le prove nel prompt | Le abitudini del modello |
| Risolve i fatti mancanti | Solo se li incolli | Sì, è il suo compito | Male; i fatti diventano obsoleti |
| Gestisce fatti che cambiano ogni settimana | Incolla di nuovo | Reindicizza il documento | Riaddestra |
| Può mostrare le fonti | Solo se incollate | Sì, sai quale chunk è stato usato | No |
| Risolve tono, formato, stile rigoroso | Spesso, con esempi | Non è il suo compito | Sì, su larga scala |
| Tempo per provarlo | Minuti | Da ore a giorni | Giorni o più |
| Chi lo mantiene | Chi gestisce il prompt | Chi gestisce i documenti | Chi gestisce i dati di addestramento |
| Fallimento tipico | Il prompt diventa enorme e fragile | Il sistema di recupero restituisce il chunk sbagliato | Dati di addestramento troppo pochi o diversi dall'input reale |

Considera questa tabella un punto di partenza. Funzioni e limiti dei fornitori cambiano, quindi controlla la documentazione aggiornata prima di impegnarti (vedi Fonti).

## Assegna un punteggio al tuo progetto

Scegli da 4 a 6 criteri che contano per te. Dai a ciascuno un peso da 1 a 3. Valuta ogni opzione da 1 (scarso) a 5 (ottimo). Moltiplica e somma.

Ecco un bot di assistenza ipotetico. Pesi e punteggi sono ipotesi a scopo illustrativo, non misurazioni.

| Criterio | Peso | Prompting | RAG | Fine-tuning |
| --- | --- | --- | --- | --- |
| Le risposte restano aggiornate | 3 | 2 | 5 | 1 |
| Deve citare una fonte | 3 | 2 | 5 | 1 |
| Stile aziendale coerente | 2 | 3 | 3 | 5 |
| Poco impegno di configurazione | 2 | 5 | 3 | 1 |
| Poca manutenzione | 1 | 5 | 3 | 2 |

Totali ponderati: prompting = 3x2 + 3x2 + 2x3 + 2x5 + 1x5 = **33**. RAG = 15 + 15 + 6 + 6 + 3 = **45**. Fine-tuning = 3 + 3 + 10 + 2 + 2 = **20**.

Qui vince il RAG perché aggiornamento e citazioni pesano di più. Cambia i pesi e cambia la risposta. Se questo bot avesse bisogno di un'unica voce rigida per milioni di risposte e avesse fatti statici, il fine-tuning salirebbe. Il punto non è il vincitore. Il punto è che la scelta ora è scritta e si può discutere.

## Quale sintomo osservi?

| Che cosa vedi | Causa probabile | Prima mossa |
| --- | --- | --- |
| Risposte vaghe o formato sbagliato | Richiesta poco chiara | Prompt migliore, 2 o 3 esempi |
| Non conosce i tuoi documenti | Contesto mancante | RAG, oppure incollali se ci stanno |
| I fatti cambiano spesso | Conoscenze obsolete | RAG |
| Deve mostrare da dove viene una risposta | Nessuna tracciabilità | RAG con i nomi delle fonti |
| Stessa voce rigorosa ad alto volume, il prompt continua a crescere | Comportamento | Fine-tuning, o prima semplifica il prompt |

## Un test su 30 casi da eseguire questa settimana

Prima di qualsiasi passo costoso, misura. La guida di OpenAI suggerisce un set di valutazione di 20 o più domande con risposte corrette note. La documentazione di Anthropic aggiunge che le valutazioni devono rispecchiare il compito reale e includere i casi limite.

1. Scrivi **30 domande realistiche** tratte da ticket o email reali. Includi 5 domande insidiose e 3 in cui la risposta giusta è «non lo so».
2. Per ciascuna, scrivi la risposta attesa in una riga.
3. Definisci tre controlli, ognuno da 1 punto: **corretta**, **formato giusto**, **tono giusto**. Punteggio massimo = 90.
4. Metti da parte 10 casi. Non ottimizzare su di essi. Sono il tuo controllo finale.
5. Esegui il prompt attuale. Annota il punteggio e, per ogni errore, la causa: fatto mancante, formato sbagliato, tono sbagliato, dettaglio inventato.
6. Cambia **una** cosa. Esegui di nuovo gli stessi 30 casi.

Un passaggio svolto con numeri inventati: il prompt di partenza ottiene corrette 18/30, formato 21/30, tono 27/30 = 66/90 (73%). Delle 12 risposte errate, 10 hanno fatti mancanti. È un problema di contesto, quindi aggiungi il recupero sui documenti della politica. La nuova esecuzione dà corrette 27/30, formato 21/30, tono 27/30 = 75/90 (83%). Il formato non si è mosso, e questo ti dice che il recupero non era la soluzione per quei 9 errori. Un prompt più preciso con due esempi è il prossimo passo economico, non il fine-tuning.

## Errori comuni

- **Fare fine-tuning per aggiungere fatti.** Insegna bene le abitudini e gestisce male i fatti che cambiano. Usa il recupero per i fatti.
- **Costruire un RAG per tre pagine.** Se il testo sta nel prompt, incollalo.
- **Nessun riferimento di partenza.** Senza un primo punteggio non puoi sapere se una modifica ha aiutato.
- **Testare sugli stessi casi usati per ottimizzare.** Tieni un set riservato.
- **Cambiare tre cose insieme.** Non saprai che cosa ha funzionato.

## Approfondimento

**Il recupero ha bisogno di un proprio punteggio.** Se il chunk giusto non arriva mai al modello, nessun prompt può salvarti. Per ogni domanda di test, registra se il passaggio corretto era tra i primi risultati. Sistema la suddivisione in chunk e la ricerca prima di toccare il generatore.

**Combinare è normale.** Una configurazione matura comune è un buon prompt, il recupero per la conoscenza e a volte un piccolo fine-tuning per formato o stile. La guida di OpenAI dice di combinare fine-tuning e RAG solo quando servono interventi sia sul contesto sia sul comportamento.

**La qualità dei dati di fine-tuning conta più del volume.** Gli esempi di addestramento devono assomigliare all'input di produzione, e ti serve un set di validazione riservato. Pianifica chi aggiornerà i dati quando il prodotto cambia.

**Il costo è un'ipotesi, non una costante.** Confronta il costo per richiesta (prompt più lunghi a causa del recupero) con il costo una tantum dell'addestramento e le regole di hosting del tuo fornitore. Usa la pagina dei prezzi aggiornata del tuo fornitore, non un numero di questa guida.

**Quando questo non vale:** i settori critici per la sicurezza richiedono una revisione da parte di esperti del dominio, oltre a questi test. Compiti molto piccoli non richiedono nulla di tutto questo: scrivi il prompt e pubblica.

## Domande frequenti

### Devo sempre iniziare con il prompting?
Sì, quasi sempre. È economico, veloce e ti costringe a definire il successo. Passa oltre solo quando il test mostra una lacuna che il prompting non riesce a colmare.

### Il RAG è meglio del fine-tuning?
Risolvono problemi diversi. Il RAG fornisce conoscenza al momento della domanda. Il fine-tuning plasma il comportamento. Scegli in base al sintomo, non alla moda.

### Quanti casi di test bastano?
Da venti a cinquanta casi realistici sono un inizio pratico, come nella guida di OpenAI. Di più è meglio, se li hai. Copri anche i casi insidiosi e quelli del tipo «non lo so».

### Posso fare il fine-tuning di un modello perché conosca i miei documenti?
Può assimilare una parte del contenuto, ma gli aggiornamenti sono lenti e non puoi indicare una fonte. Per documenti che cambiano, il recupero è la scelta più sicura.

### E se il test mostra che il prompting basta già?
Allora fermati. L'opzione più economica che supera il tuo test è quella giusta.

**Fonti (controllate il 2026-12-02)**

- [OpenAI: Optimizing LLM accuracy](https://developers.openai.com/api/docs/guides/optimizing-llm-accuracy)
- [Anthropic: Define success criteria and build evaluations](https://platform.claude.com/docs/en/test-and-evaluate/develop-tests)
- [Lewis et al., Retrieval-Augmented Generation for Knowledge-Intensive NLP Tasks (arXiv 2005.11401)](https://arxiv.org/abs/2005.11401)

## Correlati

- [RAG per principianti](@guide:rag)
- [Tutorial pratico sul RAG](@guide:rag-hands-on-tutorial)
- [Guida al prompt engineering](@guide:prompt-engineering-guide)
- [Perché l'IA inventa le cose](@guide:hallucination)
- [La finestra di contesto spiegata](@guide:context)

## Checklist da stampare {#print}

### L'ordine da seguire

- [ ] Definisci come appare una buona risposta.
- [ ] Prova prima il prompting.
- [ ] Aggiungi il RAG se il modello non ha le conoscenze.
- [ ] Valuta il fine-tuning per comportamento, stile o formato su larga scala.

### Valutazione

- [ ] Ho scritto da 20 a 50 casi di test realistici.
- [ ] Ho incluso casi insidiosi e casi del tipo «non lo so».
- [ ] Ho definito il punteggio: corretta, formato giusto, tono giusto.
- [ ] Ho tenuto da parte alcuni casi come controllo finale.
- [ ] Ho misurato prima di fare qualsiasi modifica.
- [ ] Ho cambiato una cosa alla volta e rieseguito gli stessi casi.

### Prima di scegliere un'opzione costosa

- [ ] Ho dimostrato che il prompting non basta.
- [ ] So chi manterrà i documenti o i dati di addestramento.
- [ ] Ho controllato la documentazione aggiornata del fornitore per supporto e limiti.

Prima il prompt, poi il recupero per la conoscenza, il fine-tuning per il comportamento, e lascia decidere i dati.
