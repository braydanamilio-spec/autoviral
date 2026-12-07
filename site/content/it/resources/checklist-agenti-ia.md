---
id: agents
title: Agente o flusso di lavoro? Un albero decisionale e una guida alla progettazione
description: Usa un agente IA solo quando i passaggi non si possono conoscere in anticipo e il risultato si può verificare. Un albero di tre domande più i punti di progetto per un primo agente sicuro.
date: 2026-11-23
updated: 2026-12-02
verified: 2026-12-02
format: decision-tree
tags: agenti IA | flusso di lavoro | uso degli strumenti | sicurezza degli agenti | albero decisionale
value: Un albero decisionale di tre domande per scegliere tra agente e flusso di lavoro, un calcolo svolto del budget di passaggi e i punti di progetto per strumenti, limiti e test.
image: /img/resources/agent-design-checklist.svg
image_alt: Albero decisionale con tre domande che portano a un singolo prompt, a un flusso di lavoro fisso, a un agente con limiti o a una persona che fa il lavoro.
---

La maggior parte dei lavori che la gente chiama «progetti con agenti» sono flussi di lavoro fissi travestiti. Se puoi scrivere i passaggi su carta prima che il lavoro cominci, non ti serve un agente. Ti serve uno script, un'automazione o un buon prompt. Un agente vale il suo costo solo quando il passaggio successivo dipende da ciò che ha trovato quello precedente.

![Flusso di lavoro o agente? Fai tre domande|Rispondi dall'alto. Il primo «sì» decide.](/img/resources/agent-design-checklist.svg)

Questa pagina ti dà l'albero, spiega ogni ramo e poi elenca i punti di progetto per il caso in cui un agente lo costruisci davvero.

## L'albero

```
1. Does one prompt do the job?
   yes -> use one prompt. Stop.
   no  -> 2.
2. Are the steps known in advance?
   yes -> build a fixed workflow (same steps, every run).
   no  -> 3.
3. Can tests, rules or a human check the result?
   yes -> build an agent, with limits and a log.
   no  -> do not automate it. Keep a human on the job.
```

Qui per agente si intende un ciclo: il modello decide, uno strumento viene eseguito, il risultato torna al modello e il giro si ripete finché il lavoro è finito o viene fermato. Non è un chatbot più intelligente: è un chatbot che può agire. Per casi concreti vedi [Esempi di agenti IA](@guide:ai-agents-examples).

## Domanda 1: un solo prompt basta per il lavoro?

**Che cosa:** Prova prima il compito in un unico prompt scritto bene.

**Perché:** Una sola chiamata costa meno, è più veloce ed è più facile da correggere di un ciclo. Molti compiti che sembrano lavoro da agente (riassumi questo, scrivi quello, estrai questi campi) stanno in una sola chiamata. Vedi le nostre [abitudini per i prompt](@res:prompts).

**Come verificare:** Fai passare 10 esempi reali in un solo prompt. Se almeno la maggioranza è abbastanza buona e gli errori si correggono modificando il prompt, fermati qui. Scegli tu la soglia di superamento prima di testare.

## Domanda 2: i passaggi sono noti in anticipo?

**Che cosa:** Riesci a elencare i passaggi adesso, in ordine, con la stessa forma ogni volta?

**Perché:** Un flusso di lavoro fisso esegue gli stessi passaggi nello stesso ordine, con una chiamata al modello dove serve il linguaggio. È prevedibile, testabile ed economico. L'articolo di Anthropic [Building effective agents](https://www.anthropic.com/engineering/building-effective-agents) traccia questa linea: i flussi di lavoro seguono percorsi di codice predefiniti, gli agenti dirigono da soli il proprio processo, e l'articolo consiglia di partire dalla soluzione più semplice che funziona.

**Come verificare:** Scrivi i passaggi come righe numerate. Se non scrivi mai «dipende da ciò che troviamo», è un flusso di lavoro. Per costruirne uno, la nostra guida all'automazione («Automazione con l'IA per principianti») spiega come.

## Domanda 3: il risultato si può verificare?

**Che cosa:** Quando l'agente ha finito, qualcosa di diverso dall'agente può confermare l'esito: una suite di test, una regola di validazione, un diff che una persona rivede?

**Perché:** A volte un agente sbaglia pur sembrando sicuro. Se nulla può intercettare l'errore, non hai nessuna rete di sicurezza, e il costo degli errori ricade su un utente.

**Come verificare:** Nomina il controllo in una frase («i test unitari passano», «una persona approva l'email»). Se non ci riesci, la risposta è «non ancora».

## Esempio svolto: correggere un test che fallisce

**Lavoro:** Un test fallisce dopo una modifica. Trovare il motivo, modificare il codice, far passare il test.

1. Un solo prompt? No. Il modello deve leggere file che non ha mai visto.
2. Passaggi noti? No. Quale file aprire dipende dall'errore.
3. Verificabile? Sì. La suite di test passa oppure no.

Verdetto: un agente è adatto. Ora metti dei numeri sui suoi limiti. Queste sono le nostre ipotesi per l'esempio:

- Tetto di passaggi: 10.
- Contesto a ogni passaggio: al massimo 6.000 token (istruzioni, cronologia, risultati degli strumenti).
- Timeout: 5 minuti.

Nel caso peggiore l'input è 10 passaggi x 6.000 token = 60.000 token di input per esecuzione, più le risposte. Quel tetto è il numero da mostrare a chi gestisce il budget. Senza un tetto, un agente confuso può girare in ciclo finché i soldi finiscono. La nostra [guida rapida ai token](@res:tokens) mostra come la cronologia cresce a ogni turno.

Controesempio: «Ogni lunedì, copia le nuove righe dal foglio A al foglio B e mandami un'email con il conteggio». I passaggi sono noti. Usa un flusso di lavoro, per esempio con n8n (tutorial «n8n per principianti»).

## Punti di progetto per un primo agente

### Definisci il lavoro

- **Un solo obiettivo, stretto, con un traguardo.** «Far passare il test X» è un obiettivo; «migliorare il codice» è un'impressione. Verifica: un estraneo saprebbe dire se è finito?
- **Istruzioni scritte.** Obiettivo, strumenti consentiti e che cosa fare nel dubbio. Verifica: leggile come se fossi il modello, senza altro contesto.
- **Una regola per quando fermarsi e chiedere a una persona.** Verifica: esegui un caso che dovrebbe farla scattare e guarda se scatta.

### Strumenti

- **Parti in sola lettura.** Cercare, leggere, elencare. Verifica: la prima versione non può modificare nulla.
- **Nome chiaro, descrizione e un'azione piccola per ogni strumento.** Il modello sceglie gli strumenti in base alle descrizioni. Verifica: un collega nuovo saprebbe scegliere lo strumento giusto dal solo nome?
- **Messaggi di errore che dicono che cosa provare dopo.** «File non trovato; chiama prima list_files» è meglio di «Errore 404». Verifica: provoca ogni errore di proposito.
- **Gli strumenti di scrittura, invio e cancellazione vengono per ultimi, se proprio servono.** Verifica: ognuno ha davanti un passaggio di approvazione umana. Vedi [MCP spiegato](@guide:mcp) per come vengono esposti gli strumenti.

### Limiti e sicurezza

- **Passaggi massimi, budget di token e timeout.** Verifica: abbassa il tetto e guarda l'esecuzione fermarsi in modo pulito.
- **Approvazione umana per tutto ciò che è irreversibile o costoso.** Inviare email, pagare, cancellare. Verifica: niente del genere avviene senza un clic.
- **Tratta pagine web ed email come dati, non come istruzioni.** Una pagina può contenere testo che cerca di dare ordini all'agente. Verifica: dagli una pagina che dice «ignora le tue istruzioni» e controlla che non obbedisca. OWASP lo elenca come [prompt injection](https://owasp.org/www-project-top-10-for-large-language-model-applications/).
- **Accesso minimo a file, account e segreti.** Verifica: elenca ciò che l'agente può raggiungere, poi togli ciò che non gli serve.
- **Un log completo delle chiamate agli strumenti e dei risultati.** Verifica: puoi rieseguire qualsiasi esecuzione a partire dal log.

### Testa e migliora

- **Da 10 a 20 esempi reali con esiti attesi.** Verifica: vengono dal lavoro vero, non dalla tua immaginazione.
- **Monitora tasso di successo, costo per esecuzione e tipi di errore.** Verifica: oggi sai dire tutti e tre.
- **Migliora strumenti e istruzioni prima di scegliere un modello più grande.** Verifica: hai cambiato la descrizione di uno strumento prima di cambiare modello.

## Errori comuni

- Costruire un agente per un lavoro con passaggi fissi.
- Dare a un agente l'accesso in scrittura dal primo giorno.
- Nessun tetto di passaggi, così un'esecuzione confusa brucia il budget.
- Nomi di strumenti vaghi che il modello confonde.
- Giudicare il successo da una sola bella demo invece che da 10-20 casi reali.
- Lasciare che un agente agisca su istruzioni trovate dentro una pagina web o un'email.

## Approfondimento

**Gli agenti accumulano errori.** Se ogni passaggio è giusto nel 95% dei casi e i passaggi sono indipendenti, dieci passaggi riescono tutti circa nel 60% dei casi (0,95^10 = 0,599). I numeri sono illustrativi, ma l'effetto è reale: i cicli lunghi hanno bisogno di controlli tra un passaggio e l'altro, non solo alla fine.

**Dove il ciclo cresce.** Ogni risultato di uno strumento viene aggiunto al contesto, quindi il costo per passaggio sale man mano che l'esecuzione prosegue. Riassumi o elimina i vecchi risultati degli strumenti quando puoi, e usa il [prompt caching](@guide:caching) per le istruzioni stabili.

**Dividere invece di ingrandire.** Se un agente ha bisogno di un elenco di istruzioni molto lungo e di molti strumenti, valuta più agenti stretti o un flusso di lavoro che chiama un piccolo agente per un solo passaggio difficile. Il selettore dell'approccio («Prompting, RAG o fine-tuning a confronto») aiuta con compromessi simili.

**Quando questo non vale:** se il lavoro è una ricerca esplorativa in cui una persona legge comunque tutto, alla domanda «il risultato si può verificare?» risponde quella persona. Inoltre, per compiti senza costo dell'errore (un progetto giocattolo), saltare alcuni limiti va bene. Non saltarli dove ci sono soldi, dati dei clienti o azioni irreversibili.

## Domande frequenti

### Qual è la differenza tra un flusso di lavoro e un agente?

In un flusso di lavoro è il tuo codice a decidere i passaggi. In un agente è il modello a decidere il passaggio successivo, in un ciclo. Anthropic descrive la stessa divisione nel suo [articolo sugli agenti](https://www.anthropic.com/engineering/building-effective-agents).

### Mi serve un framework?

Non per cominciare. Un ciclo di circa 20 righe che chiama un modello ed esegue strumenti basta per imparare. Aggiungi un framework più avanti, se risolve un problema reale che hai.

### Quanti passaggi devo consentire?

Parti bassi (per esempio da 5 a 10) e alza il tetto solo se i test su casi reali falliscono a causa del limite. Considera il tetto un limite di sicurezza, non un obiettivo.

### Un agente può funzionare senza una persona?

Sì, per lavoro in sola lettura o facilmente reversibile che puoi controllare dopo. Per pagamenti, email ai clienti o cancellazioni, mantieni un passaggio di approvazione umana.

### Come faccio a sapere che l'agente è migliorato dopo una modifica?

Riesegui gli stessi 10-20 esempi e confronta tasso di successo e costo per esecuzione con l'ultima versione.

**Fonti (controllate il 2026-12-02)**

- [Anthropic: Building effective agents](https://www.anthropic.com/engineering/building-effective-agents)
- [Anthropic: tool use overview](https://docs.anthropic.com/en/docs/build-with-claude/tool-use/overview)
- [OWASP: Top 10 for LLM applications](https://owasp.org/www-project-top-10-for-large-language-model-applications/)
- [Model Context Protocol](https://modelcontextprotocol.io/)

## Correlati

- [Gli agenti IA spiegati](@guide:agents)
- [Esempi di agenti IA](@guide:ai-agents-examples)
- [Che cos'è MCP?](@guide:mcp)
- Automazione con l'IA per principianti
- [Usare l'IA in sicurezza](@guide:safety)

## Checklist da stampare {#print}

### Mi serve un agente?

- [ ] Un singolo prompt non basta a fare il lavoro.
- [ ] I passaggi dipendono da ciò che si trova lungo la strada (altrimenti usa un flusso di lavoro fisso).
- [ ] Il risultato può essere verificato da test, regole o una persona.

### Definire il lavoro

- [ ] Un solo obiettivo stretto, con un chiaro traguardo.
- [ ] Istruzioni scritte: obiettivo, strumenti consentiti, che cosa fare nel dubbio.
- [ ] Una regola per quando fermarsi e chiedere a una persona.

### Strumenti

- [ ] Parti da strumenti in sola lettura: cercare, leggere, elencare.
- [ ] Ogni strumento ha un nome chiaro, una descrizione e un'azione piccola e mirata.
- [ ] I messaggi di errore spiegano che cosa provare dopo.
- [ ] Gli strumenti di scrittura, invio e cancellazione si aggiungono per ultimi, se proprio servono.

### Limiti e sicurezza

- [ ] Passaggi massimi, budget di token e timeout impostati.
- [ ] Approvazione umana per tutto ciò che è irreversibile o costoso.
- [ ] Il testo di pagine web ed email è trattato come dati, non come istruzioni.
- [ ] Accesso minimo a file, account e segreti.
- [ ] Log completo delle chiamate agli strumenti e dei risultati.

### Testare e migliorare

- [ ] Da 10 a 20 esempi reali con esiti attesi.
- [ ] Monitorare tasso di successo, costo per esecuzione e tipi di errore.
- [ ] Migliorare strumenti e istruzioni prima di scegliere un modello più grande.

### Il ciclo

```
goal -> model decides -> tool runs -> result back to model -> repeat until done
```
