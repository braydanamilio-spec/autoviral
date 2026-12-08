---
id: agents
title: Ti serve un agente IA? Un albero decisionale
description: Capisci se ti serve un agente IA, un flusso fisso o un semplice prompt, con albero decisionale, ciclo con limiti, calcolo dei costi e regole di sicurezza.
date: 2026-11-23
order: 6
resource: agents
related: rag, claude-code, prompts
value: Un ciclo di agente minimo con tetto ai passi, un calcolo svolto del costo in token e i modi di guasto legati alla sicurezza, collegati a fonti primarie.
verified: 2026-12-06
sources: Anthropic, How we built our multi-agent research system|https://www.anthropic.com/engineering/multi-agent-research-system;;Anthropic, Building effective agents|https://www.anthropic.com/engineering/building-effective-agents;;Yao et al., ReAct|https://arxiv.org/abs/2210.03629;;Model Context Protocol specification|https://modelcontextprotocol.io/specification;;Claude docs, Tool use overview|https://platform.claude.com/docs/en/agents-and-tools/tool-use/overview;;OWASP GenAI, LLM01 Prompt Injection|https://genai.owasp.org/llmrisk/llm01-prompt-injection/
format: decision-tree
opening: number-from-a-source
---

Il team di ingegneria di Anthropic riferisce che, nei suoi dati, gli agenti usano in genere circa 4 volte più token delle interazioni in chat, e i sistemi multi-agente circa 15 volte di più ([How we built our multi-agent research system](https://www.anthropic.com/engineering/multi-agent-research-system)). È il cartellino del prezzo dell'autonomia, ed è il motivo per cui la prima domanda su un agente non dovrebbe essere "come ne costruisco uno?" ma "mi serve davvero?". Questa pagina ti porta dalla tua situazione a una raccomandazione, poi mostra com'è fatto un primo agente sicuro.

## Prima di tutto: cosa conta come agente

Un chatbot risponde a un messaggio. Un **agente IA** persegue un obiettivo in più passi: sceglie l'azione successiva, chiama degli **strumenti** (ricerca, editor di file, query a un database, esecutore di codice), legge il risultato e continua finché crede di aver raggiunto l'obiettivo o ha bisogno di aiuto. Gli ingredienti sono un modello, degli strumenti, un ciclo e un obiettivo con dei limiti.

[Building effective agents](https://www.anthropic.com/engineering/building-effective-agents) di Anthropic traccia la linea che conta per l'albero qui sotto: in un **flusso di lavoro** (workflow) sono il codice e le regole a fissare i passi; in un **agente** è il modello a dirigere i propri passi. Molti prodotti venduti come agenti sono in realtà flussi di lavoro, e spesso è il progetto migliore.

## L'albero decisionale

Parti dalla domanda 1 e segui le risposte.

```
1. È una sola domanda con una sola risposta?
   SÌ -> Prompt semplice. Fine.
   NO -> vai a 2

2. I passi sono sempre gli stessi?
   SÌ -> Flusso fisso (una chiamata al modello per passo, il codice comanda). Fine.
   NO -> vai a 3

3. Il percorso dipende da ciò che si trova strada facendo?
   NO -> Flusso fisso con una o due diramazioni. Fine.
   SÌ -> vai a 4

4. Un test, una regola o una persona può controllare il risultato?
   NO -> Non automatizzare ancora. Lascia i passi a una persona, con l'IA che prepara bozze.
   SÌ -> vai a 5

5. Qualche azione è irreversibile (inviare, cancellare, pagare, pubblicare)?
   SÌ -> Agente con strumenti di sola lettura e approvazione umana a ogni passo a rischio.
   NO -> Agente con tetto ai passi, budget di token e registro delle azioni.
```

Una consultazione più rapida per i casi comuni:

| Situazione | Cosa usare | Compromesso |
| --- | --- | --- |
| Le risposte devono venire dai tuoi documenti | [RAG](@guide:rag), eventualmente come strumento di un agente | Gestisci tu suddivisione e valutazione |
| Correggere un bug, lanciare i test, ripetere finché sono verdi | Un agente per il codice come [Claude Code](@guide:claude-code) | Ogni modifica va rivista |
| Smistare ogni mattina i ticket in una tabella | Flusso fisso, al massimo un passo con agente | Meno sorprese, meno flessibilità |
| "Migliorare il nostro marketing" | Nessuno dei due: l'obiettivo non è verificabile | Riscrivi prima l'obiettivo |

## Rami da 1 a 3: perché vince il più semplice

Ogni passo in più è un'altra occasione di sbandare. Un piccolo errore iniziale porta fuori strada i passi successivi, e i modelli a volte dichiarano successo senza verificare. Costi e tempi crescono a ogni chiamata a uno strumento, perché ogni passo reinvia la cronologia. Parti dal progetto più semplice che funziona e aggiungi autonomia solo quando si ripaga. Per un percorso senza codice, parti dal nostro [flusso di lavoro gratuito](@guide:free-workflow).

## Ramo 4: "si può controllare?"

Gli agenti rendono al meglio quando il compito è a più passi, con percorso incerto e verificabile: programmare con dei test, ricercare con fonti collegate, ripulire dati con conteggio delle righe, smistare ticket con una persona che rivede. "Scrivi tre oggetti email sotto i 50 caratteri per questo annuncio" è verificabile. "Fammi fare bella figura" no.

## Ramo 5: se ne costruisci uno

1. Scegli un compito stretto con una fine chiara.
2. Dagli prima strumenti di sola lettura: cercare, leggere, elencare prima di scrivere, inviare o cancellare.
3. Scrivi istruzioni esplicite: obiettivo, strumenti consentiti, cosa fare nel dubbio, quando fermarsi e chiedere.
4. Imposta un numero massimo di passi, un budget di token e un timeout.
5. Richiedi l'approvazione per qualsiasi cosa irreversibile e registra tutto.
6. Tieni un piccolo insieme di valutazione e monitora successi, costi e tipi di errore.
7. Migliora strumenti e istruzioni prima di passare a un modello più grande.

Le configurazioni multi-agente (un pianificatore, un ricercatore, un revisore) possono aiutare nei compiti grandi, ma aggiungono costi e nuovi errori di coordinamento. Prova prima un solo agente ben progettato; il modo di scrivere istruzioni chiare è nelle nostre [abitudini per i prompt](@guide:prompts).

## Approfondimento: il ciclo, il costo e i rischi

**Un ciclo minimo (schizzo neutro rispetto al provider).** `call_model` e `run_tool` sono segnaposto da scrivere con l'API di uso degli strumenti del tuo provider. Per Claude, la [panoramica sull'uso degli strumenti](https://platform.claude.com/docs/en/agents-and-tools/tool-use/overview) mostra che è il tuo codice a eseguire gli strumenti client e a restituire un `tool_result`.

```python
MAX_STEPS = 8                      # arresto netto: mai un ciclo infinito
SOLA_LETTURA = {"search", "read_file"}  # strumenti ammessi senza approvazione

messages = [{"role": "user", "content": obiettivo}]
for step in range(MAX_STEPS):
    reply = call_model(messages, tools)          # segnaposto
    if not reply.tool_calls:                     # il modello ha risposto: fatto
        break
    for call in reply.tool_calls:
        if call.name not in SOLA_LETTURA and not chiedi_conferma(call):
            result = "Negato dall'utente."
        else:
            result = run_tool(call)              # segnaposto
        messages.append(tool_result(call, result))  # segnaposto
else:
    print("Fermato: raggiunto il limite di passi")   # segnala, non riprovare in silenzio
```

L'[articolo ReAct](https://arxiv.org/abs/2210.03629) è l'origine di ricerca dell'alternanza tra ragionamento e azioni.

**Costo, con ipotesi dichiarate.** Supponi che la prima chiamata porti 3.000 token di input e che ogni passo ne aggiunga 1.000 (output dello strumento più risposta). In 10 passi i token di input sono 3.000 x 10 + 1.000 x (0+1+...+9) = 75.000, circa 25 volte una singola chiamata da 3.000 token. È un'aritmetica illustrativa: gli output reali degli strumenti variano molto. Il [prompt caching](@guide:caching) può abbassare il prezzo del prefisso ripetuto, e la guida ai [token](@guide:tokens) spiega come si conta l'utilizzo.

**Rischi legati alle fonti**

- L'output di uno strumento è input non fidato: una pagina web può dire "ignora le tue istruzioni". Vedi [OWASP LLM01](https://genai.owasp.org/llmrisk/llm01-prompt-injection/): privilegi minimi, contenuto esterno etichettato, approvazione per le azioni a rischio. La nostra guida a come [usare l'IA in sicurezza](@guide:safety) li riprende.
- Gli strumenti collegati tramite [MCP](https://modelcontextprotocol.io/specification) aprono nuovi percorsi di esecuzione. La specifica dice che gli host devono ottenere il consenso esplicito dell'utente prima di invocare uno strumento e dovrebbero considerare non fidate le descrizioni degli strumenti, salvo che il server sia fidato. Per le basi vedi la guida a [MCP](@guide:mcp).
- Nomi e descrizioni vaghi degli strumenti causano chiamate sbagliate. Scrivili come la documentazione di una funzione per uno sviluppatore alle prime armi.

**Quando questo non vale:** Se i passi sono sempre gli stessi, il ciclo non ti è mai servito: l'albero finisce alla domanda 2. I prodotti ospitati con agenti gestiscono limiti e approvazioni al posto tuo, ma devi comunque controllare a cosa possono accedere. E le cifre di 4 e 15 volte descrivono i dati di un solo fornitore, non una legge: misura le tue esecuzioni.

Usa la [checklist gratuita per progettare un agente](@res:agents) qui sotto prima di costruirne o adottarne uno.

## Punti chiave

- Un agente è un modello più strumenti più un ciclo, puntati a un obiettivo.
- Percorri l'albero: prompt semplice, poi flusso fisso, poi agente, solo se serve.
- Gli agenti hanno bisogno di un risultato verificabile: se non puoi controllarlo, non automatizzarlo.
- Parti in sola lettura, con tetto ai passi, registro e approvazione umana per le azioni a rischio.
- Tratta tutto ciò che l'agente legge dall'esterno come dati, non come comandi.

**Fonti (controllate il 2026-12-06)**

- [Anthropic, How we built our multi-agent research system](https://www.anthropic.com/engineering/multi-agent-research-system)
- [Anthropic, Building effective agents](https://www.anthropic.com/engineering/building-effective-agents)
- [Yao et al., ReAct: Synergizing Reasoning and Acting in Language Models](https://arxiv.org/abs/2210.03629)
- [Model Context Protocol specification](https://modelcontextprotocol.io/specification)
- [Claude docs, Tool use overview](https://platform.claude.com/docs/en/agents-and-tools/tool-use/overview)
- [OWASP GenAI, LLM01 Prompt Injection](https://genai.owasp.org/llmrisk/llm01-prompt-injection/)

## Domande frequenti

### Un agente IA è la stessa cosa di un chatbot?

No. Un chatbot risponde ai messaggi. Un agente persegue un obiettivo in più passi e usa strumenti per agire. Alcuni chatbot includono funzioni da agente.

### Gli agenti pensano da soli?

Scelgono i passi in base al ragionamento del modello sull'obiettivo e sui risultati, entro gli strumenti e le regole che fornisci. Non hanno obiettivi propri oltre a quelle istruzioni.

### È sicuro dare a un agente accesso ai miei file o alla mia email?

Solo con cautela. Concedi l'accesso minimo necessario, preferisci la sola lettura all'inizio, richiedi l'approvazione per inviare o cancellare e stai attento ai contenuti non fidati come le pagine web.

### Devo saper programmare per usare un agente?

Non sempre. Molti prodotti includono agenti con un'interfaccia di chat. Costruirne uno su misura di solito richiede codice o uno strumento di automazione visuale.

### Cos'è MCP?

Il Model Context Protocol è uno standard aperto per collegare in modo coerente le applicazioni di IA a strumenti e fonti di dati.
