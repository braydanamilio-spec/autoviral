---
id: automation
title: Planner della prima automazione: un esempio compilato da copiare
description: Pianifica la tua prima automazione con l'IA in una pagina. Guarda il planner compilato per un caso reale, con tempo risparmiato, prompt, regole di sicurezza e piano di test.
date: 2026-11-28
updated: 2026-12-02
verified: 2026-12-02
format: worked-planner
tags: automazione con l'IA | pianificazione del flusso di lavoro | prima automazione | n8n | automazione delle email | modello di prompt per l'IA
value: Un planner compilato dall'inizio alla fine per una sola automazione concreta, con calcolo del tempo risparmiato, un prompt funzionante e un piano di test che puoi adattare.
image: /img/resources/first-automation-planner.svg
image_alt: Il planner della prima automazione compilato per la casella di posta di un negozio: obiettivo, trigger, input, passo IA, output e responsabile, tutto in bozza con revisione umana.
---

Una buona prima automazione fa risparmiare circa 40 minuti a settimana, non tocca denaro e non invia mai nulla da sola. Questa pagina mostra il planner compilato per un solo esempio, così puoi vedere com'è fatto un lavoro ben riuscito prima di compilare il tuo.

![Il planner compilato per la casella di posta di un negozio|Esempio: etichettare e preparare bozze di risposta, solo bozze, una persona le rivede.](/img/resources/first-automation-planner.svg)

## L'esempio: la casella di posta di un negozio

Dana gestisce una piccola panetteria online. Una casella di posta condivisa riceve circa 25 email a settimana, per lo più «Dov'è il mio ordine?», «Posso cambiare la data?» e ogni tanto un reclamo. Ci dedica circa 2 minuti a testa: legge, decide il tipo, scrive una risposta. Sono circa 50 minuti a settimana.

**Ipotesi, dichiarate perché tu possa cambiarle:** 25 email a settimana, 2 minuti ciascuna a mano, 10 minuti a settimana per rivedere le bozze. Tempo risparmiato: 50 meno 10 = circa 40 minuti a settimana. Se il tuo volume è di 5 email, il risparmio è piccolo e non è un buon primo progetto.

Questo esempio è inventato a scopo didattico. I tuoi numeri saranno diversi.

## Passo 1: descrivila (compilato)

| Campo | La risposta di Dana |
| --- | --- |
| Obiettivo (una frase) | Etichettare ogni email in arrivo del negozio e salvare una bozza di risposta, così ogni settimana spendo circa 40 minuti in meno. |
| Trigger (cosa la avvia, con che frequenza) | Arriva una nuova email nella casella condivisa; circa 25 a settimana. |
| Input (i dati esatti ricevuti) | Oggetto e testo del messaggio. Nessun allegato. Nessun dato di pagamento. |
| Passo IA (cosa deve fare) | Scegliere una sola etichetta (ordine, reclamo, altro) e scrivere una breve bozza con tono cordiale. |
| Output (dove va il risultato) | Un'etichetta sull'email e una bozza salvata nella casella. Non viene inviato nulla. |
| Responsabile (chi rivede) | Dana, ogni mattina; ogni settimana controlla anche 10 email di esempio. |

**Perché funziona.** Ogni cella è abbastanza precisa da permettere a un estraneo di costruirla. Se una cella è vaga, come «gestire le email dei clienti», anche la costruzione sarà vaga. Per verificare: dai la tabella a un amico e chiedigli di spiegare cosa succede quando arriva un'email. Se indovina male, riscrivi la cella.

## Passo 2: è un buon primo compito? (con punteggio)

| Test | Il controllo di Dana |
| --- | --- |
| Lo faccio almeno una volta a settimana. | Sì, ogni giorno. |
| A mano richiede solo pochi minuti. | Sì, 2 minuti ciascuna. |
| Un errore è facile da notare e poco costoso da correggere. | Sì: un'etichetta sbagliata si vede subito e le bozze non vengono inviate. |
| So descrivere che aspetto ha un buon risultato. | Sì: etichetta giusta, tono cortese, risposta corretta su ciò che chiede l'email. |
| È soprattutto testo: riassumere, etichettare, scrivere bozze o estrarre. | Sì. |
| Non spende denaro, non cancella dati e non scrive ai clienti in automatico. | Sì: solo bozze. |

Sei sì, quindi il test è superato. Un «no» è un segnale, non un divieto. Se fallisce l'ultimo test, riprogettala (per esempio, bozza invece di invio) finché non lo supera.

## Passo 3: il prompt (compilato)

Un buon prompt indica ruolo e compito, elenca le regole compreso cosa fare nei casi dubbi, fissa il formato dell'output e include solo i dati necessari.

```
You are an assistant for a small bakery's shared inbox.
Task: read one customer email and return a label and a draft reply.

Rules:
- Label must be exactly one of: order, complaint, other.
- Write the draft in a friendly, short tone, at most 90 words.
- Use only facts that are in the email. Do not invent order status,
  prices or delivery dates.
- If you are not sure of the label or what the customer wants,
  set label to "needs-attention" and leave the draft empty.

Output format (exactly these two lines):
LABEL: <label>
DRAFT: <text>

Email subject: {{subject}}
Email body: {{body}}
```

Nota tre scelte. L'etichetta «needs-attention» offre al modello una via d'uscita sicura invece di indovinare. Il formato fisso su due righe permette a un passo successivo di leggere il risultato in modo affidabile. Ed entrano solo oggetto e testo: niente rubrica dei clienti, niente database degli ordini.

## Passo 4: sicurezza (compilato)

- **Bozze, non invii.** Lo strumento di Dana salva bozze nella casella. Una persona preme invia.
- **Permessi minimi.** La connessione può leggere la casella condivisa e creare bozze. Non può inviare, cancellare né aprire altre cartelle.
- **Segreti nelle impostazioni protette.** La chiave API sta nell'archivio delle credenziali dello strumento, non nel prompt né nelle note del flusso di lavoro.
- **Privacy controllata.** Dana ha letto la documentazione su dati e privacy del fornitore di IA e dello strumento di automazione, e ha scelto di proposito l'impostazione sull'addestramento. Nomi e indirizzi dei clienti sono veri dati personali. Se tratti dati di altre persone, vedi [Usare l'IA in sicurezza](@res:safety).
- **Limiti di utilizzo.** Un tetto di spesa mensile e un limite di esecuzioni al giorno impediscono a un ciclo di far lievitare il conto.

## Passo 5: test (compilato)

| Input di test | Cosa si aspetta Dana |
| --- | --- |
| 10 email di esempio del mese scorso (senza nomi) | Le etichette coincidono con le sue su almeno 8 su 10 |
| Un'email con il testo vuoto | Etichetta «needs-attention», nessuna bozza |
| Una conversazione inoltrata di 3.000 parole | Nessun blocco; o un'etichetta o «needs-attention» |
| Un'email in un'altra lingua | Un'etichetta sensata o «needs-attention» |
| Un'email che chiede il rimborso di 500 | Etichetta «complaint» e una bozza che non fa promesse |

Poi attiva le notifiche di errore, fa in modo che gli elementi falliti finiscano in un'etichetta «needs attention» e parte con una manciata di email vere, non con tutte. La soglia «8 su 10» è una sua scelta per un compito di bozze a basso rischio. Scegli la tua prima di testare, così non sposti i paletti.

## Passo 6: revisione (compilato)

Ogni settimana Dana legge 10 email a caso con le loro etichette e bozze. Se più di due sono sbagliate, cambia il prompt o mette in pausa il flusso di lavoro. Tiene anche una breve nota scritta del processo manuale: dove si trovano le email, come le etichetta e le sue risposte standard. Se lo strumento si rompe, non resta bloccata.

## Errori comuni

- **Partire troppo in grande.** Un primo progetto che invia, paga o cancella ti insegnerà la lezione a caro prezzo. Parti dalle bozze.
- **Input vago.** «Il messaggio del cliente» non è un campo. Indica i dati esatti.
- **Nessuna via d'uscita per il modello.** Senza «se non sei sicuro, dillo», tirerà a indovinare.
- **Testare solo con dati perfetti.** Gli input reali sono vuoti, lunghi, scortesi e strani.

## Approfondimento

Tratta il flusso di lavoro come una pipeline di passi, solo uno dei quali è un passo IA. Metti il lavoro deterministico (instradamento, filtri, formattazione) in codice normale e riserva il modello al compito linguistico. Le indicazioni di Anthropic sulla costruzione di agenti dicono la stessa cosa: preferisci flussi di lavoro semplici e componibili ai sistemi autonomi complessi, finché non hai dimostrato di aver bisogno di altro.

Due abitudini ripagano subito. Convalida l'output del modello prima di usarlo: se l'etichetta non è un valore ammesso, manda l'elemento nell'elenco «needs attention». E registra ogni esecuzione (etichetta, ora, esito) per poter misurare il tasso di errore. In n8n, i flussi di errore possono avvisarti delle esecuzioni fallite.

**Dove non si adatta.** Se l'email contiene dati regolamentati, se una bozza sbagliata potrebbe fare del male a qualcuno, o se il volume è sotto qualche elemento a settimana, è meglio un processo manuale o una risposta modello. Non tutto ha bisogno dell'IA.

## Domande frequenti

### Devo saper programmare per costruirla?

No. Strumenti visuali come n8n, Zapier o Make possono eseguire un trigger, un passo IA e un'azione di bozza. Il nostro tutorial su n8n per principianti ne mostra uno.

### Quando posso lasciarla inviare in automatico?

Solo dopo settimane di bozze accurate, per tipi di messaggio a basso rischio, con un limite di frequenza e un modo semplice per fermarla. Molti team non ne hanno mai bisogno.

**Fonti (controllate il 2026-12-02)**

- [Building effective agents (Anthropic)](https://www.anthropic.com/research/building-effective-agents)
- [Prompt engineering overview (documentazione di Anthropic)](https://docs.anthropic.com/en/docs/build-with-claude/prompt-engineering/overview)
- [Increase output consistency (documentazione di Anthropic)](https://docs.anthropic.com/en/docs/test-and-evaluate/strengthen-guardrails/increase-consistency)
- [Error handling (documentazione di n8n)](https://docs.n8n.io/flow-logic/error-handling/)

## Correlati

- Automazione con l'IA per principianti
- Tutorial su n8n per principianti
- [Automatizzare le email con l'IA e n8n](@guide:automate-email-with-n8n)
- [Checklist per usare l'IA in sicurezza](@res:safety)
- [Scrivere prompt migliori](@guide:prompts)

## Checklist da stampare {#print}

### Passo 1: descrivila

| Campo | La tua risposta |
| --- | --- |
| Obiettivo (una frase) | |
| Trigger (cosa la avvia, con che frequenza) | |
| Input (i dati esatti ricevuti) | |
| Passo IA (cosa deve fare) | |
| Output (dove va il risultato) | |
| Responsabile (chi rivede) | |

### Passo 2: è un buon primo compito?

- [ ] Lo faccio almeno una volta a settimana.
- [ ] A mano richiede solo pochi minuti.
- [ ] Un errore è facile da notare e poco costoso da correggere.
- [ ] So descrivere che aspetto ha un buon risultato.
- [ ] È soprattutto testo: riassumere, etichettare, scrivere bozze o estrarre.
- [ ] Non spende denaro, non cancella dati e non scrive ai clienti in automatico.

### Passo 3: scrivi il prompt per l'IA

- [ ] Ruolo e compito sono indicati.
- [ ] Le regole sono elencate, compreso «se non sei sicuro, dillo».
- [ ] Il formato dell'output è fisso (per esempio, campi con nome).
- [ ] Sono inclusi solo i dati necessari.

### Passo 4: sicurezza

- [ ] I risultati vengono salvati come bozze o inviati per approvazione.
- [ ] Ogni connessione ha i permessi minimi.
- [ ] Password e chiavi sono conservate nelle impostazioni protette.
- [ ] Ho controllato le impostazioni sulla privacy di ogni strumento coinvolto.
- [ ] I limiti di utilizzo sono impostati.

### Passo 5: test

- [ ] Eseguita con dati di esempio, non con dati reali.
- [ ] Provati input normali, vuoti, molto lunghi e insoliti.
- [ ] Le notifiche di errore sono attive.
- [ ] Gli elementi falliti vanno in un elenco «needs attention».
- [ ] Partita con una manciata di elementi veri.

### Passo 6: revisione

- [ ] Controllerò ogni settimana un campione di output.
- [ ] Ho tenuto il processo manuale scritto come riserva.
