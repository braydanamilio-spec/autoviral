---
id: function-calling
title: Function calling (tool use) spiegato con Python
description: Il modello non esegue la tua funzione: la chiede, il tuo codice la esegue e rimanda il risultato. Un ciclo di tool eseguibile, con controlli di sicurezza.
order: 208
category: agents-tools
tags: function calling|tool use|agente IA
tagkeys: function-calling|tool-use|ai-agent
flow: Descrivi i tool>Il modello chiede una chiamata>Controlla la richiesta>Esegui il tuo codice>Restituisci il risultato
glance: Chi esegue il codice=la tua applicazione|Legame tra chiamata e risultato=un id di chiamata|Indispensabili=controlli e un limite di turni
anchors: function calling spiegato|tool use LLM|come funziona il function calling|IA che chiama una funzione
sources: Claude: tool use overview|https://platform.claude.com/docs/en/agents-and-tools/tool-use/overview;;Claude: define tools|https://platform.claude.com/docs/en/agents-and-tools/tool-use/define-tools;;Claude: handle tool calls|https://platform.claude.com/docs/en/agents-and-tools/tool-use/handle-tool-calls;;OpenAI: function calling|https://developers.openai.com/api/docs/guides/function-calling;;Gemini API: function calling|https://aistudio.google.com/docs/function-calling
related: agents, structured-output, mcp-config-errors, mcp, prompt-injection
level: Intermedio
value: Un ciclo di tool offline testato che gestisce chiamate parallele, tool sconosciuti, ricerche fallite e azioni di scrittura rifiutate, più una mappa dei nomi dei campi in tre API.
format: explainer-deep
opening: definition-contrast
date: 2027-01-26
publish_at: 2027-01-26T08:00
verified: 2026-12-05
code_test: run
approved: 2026-12-05 owner standing rule 2026-12-04: web articles publish when QA passes; translation reviewed by a separate AI agent (owner decision 2026-12-05 relayed by coordinating session: no native review)
---

Il function calling, chiamato anche tool use, permette a un modello linguistico di **chiedere** al tuo programma di eseguire una funzione. Non permette al modello di eseguirla. Tu descrivi le funzioni, il modello risponde con un nome e degli argomenti, il tuo codice decide se eseguire, e tu rimandi il risultato perché il modello possa concludere la risposta.

Questa differenza conta. Il modello propone; la tua applicazione agisce, e la tua applicazione è responsabile di quello che succede.

## L'andata e ritorno in parole semplici

Immagina che una cliente chieda a un bot di assistenza dov'è l'ordine A100. Il modello non ha mai visto il tuo database. Lo scambio va così:

1. La tua app invia la domanda più la descrizione di un tool `get_order`.
2. Il modello risponde, in sostanza, «chiama `get_order` con `order_id` A100».
3. Il tuo codice cerca l'ordine.
4. La tua app invia una nuova richiesta che contiene i messaggi precedenti e il risultato.
5. Il modello scrive la risposta oppure chiede un altro tool.

I passi da 2 a 4 possono ripetersi. Un ciclo che continua finché il modello smette di chiedere è il cuore della maggior parte degli [agenti IA](@guide:agents).

È diverso dall'[output JSON strutturato](@guide:structured-output). L'output strutturato dà forma alla **risposta** che ricevi. Il function calling è una **richiesta di azione** nel mezzo di una conversazione.

## Cosa contiene la definizione di un tool

Una definizione ha tre parti: un nome, una descrizione e uno schema per i parametri. Nella Claude API sono `name`, `description` e `input_schema`, e la [documentazione](https://platform.claude.com/docs/en/agents-and-tools/tool-use/define-tools) indica le descrizioni dettagliate come di gran lunga il fattore più importante per le prestazioni dei tool.

Una descrizione debole dice «Recupera un ordine». Una utile dice cosa restituisce il tool, quando usarlo, quando no e che aspetto ha ogni argomento. Per esempio:

```text
get_order: Cerca un ordine tramite il suo id (una lettera seguita da cifre).
Restituisce stato e città di destinazione. Usalo quando l'utente chiede di
un ordine specifico. Non può cercare per nome del cliente e non modifica nulla.
```

Metti le regole di comportamento per l'intero assistente nel [prompt di sistema](@guide:system-prompts), e le regole su una singola funzione nella descrizione di quella funzione.

## Stessa idea, tre serie di nomi

Questi nomi sono stati letti sulle pagine ufficiali il 2026-12-05. Controlla la pagina prima di copiarli.

| | [Claude API](https://platform.claude.com/docs/en/agents-and-tools/tool-use/handle-tool-calls) | [OpenAI Responses](https://developers.openai.com/api/docs/guides/function-calling) | [Gemini API](https://aistudio.google.com/docs/function-calling) |
| --- | --- | --- | --- |
| Il modello chiede | blocco `tool_use` | item `function_call` | step `function_call` |
| Argomenti | oggetto `input` | `arguments`, una stringa JSON da analizzare | `arguments` |
| Identificatore della chiamata | `id` | `call_id` | `id` |
| Tu rispondi | `tool_result` con `tool_use_id` | `function_call_output` con `call_id` | `function_result` con `call_id` |

Nella Claude API, una risposta che richiede un tool lato client ha `stop_reason: "tool_use"`. I risultati vanno in un messaggio `user` che segue immediatamente il messaggio dell'assistente, con un risultato per ogni chiamata e i blocchi dei risultati posti prima di qualsiasi testo.

Claude offre anche **tool lato server**, come la ricerca web, che girano dalla parte di Anthropic. Questo articolo parla dei tool che girano nel tuo codice.

## Un ciclo di tool che puoi eseguire

Lo script usa solo la libreria standard di Python, senza chiave e senza rete. Un sostituto con copione interpreta il modello e usa blocchi in stile Claude. Chiede due ricerche insieme, poi un annullamento, poi un tool che non esiste.

```python
import json

ORDERS = {"A100": {"status": "shipped", "city": "Da Nang"}}
sent = []

def get_order(order_id):
    if order_id not in ORDERS:
        raise LookupError("no order with id " + order_id)
    return ORDERS[order_id]

def cancel_order(order_id):
    sent.append(order_id)
    return {"cancelled": order_id}

# name: (function, required string arguments, changes data?)
TOOLS = {
    "get_order": (get_order, ("order_id",), False),
    "cancel_order": (cancel_order, ("order_id",), True),
}

def run_tool(call, approve):
    def result(content, error=False):
        return {"type": "tool_result", "tool_use_id": call["id"],
                "content": content, "is_error": error}
    if call["name"] not in TOOLS:
        return result("unknown tool: " + call["name"], True)
    function, required, writes = TOOLS[call["name"]]
    args = call["input"]
    if (not isinstance(args, dict) or set(args) != set(required)
            or not all(isinstance(args[k], str) for k in required)):
        return result("expected string arguments: " + ", ".join(required), True)
    if writes and not approve(call["name"], args):
        return result("the user did not approve this action", True)
    try:
        return result(json.dumps(function(**args)))
    except LookupError as error:
        return result(str(error), True)

def agent(model, question, approve, max_turns=5):
    messages = [{"role": "user", "content": question}]
    for _ in range(max_turns):
        reply = model(messages)
        messages.append({"role": "assistant", "content": reply["content"]})
        if reply["stop_reason"] != "tool_use":
            return reply["content"][0]["text"], messages
        results = [run_tool(block, approve)
                   for block in reply["content"] if block["type"] == "tool_use"]
        messages.append({"role": "user", "content": results})
    raise RuntimeError("too many tool turns")

def use(call_id, name, **args):
    return {"type": "tool_use", "id": call_id, "name": name, "input": args}

# A scripted stand-in for the model, so the run is offline and repeatable.
script = iter([
    {"stop_reason": "tool_use", "content": [use("t1", "get_order", order_id="A100"),
                                            use("t2", "get_order", order_id="Z999")]},
    {"stop_reason": "tool_use", "content": [use("t3", "cancel_order", order_id="A100")]},
    {"stop_reason": "tool_use", "content": [use("t4", "delete_everything")]},
    {"stop_reason": "end_turn", "content": [
        {"type": "text", "text": "A100 has shipped. I did not cancel it."}]},
])

answer, history = agent(lambda messages: next(script), "Where is A100? And Z999?",
                        approve=lambda name, args: False)
for message in history:
    if message["role"] == "user" and isinstance(message["content"], list):
        for item in message["content"]:
            print(item["tool_use_id"], "error" if item["is_error"] else "ok", item["content"])
print(answer)
assert sent == []
```

Salvalo come `tool_loop.py` ed esegui `python3 tool_loop.py`. La nostra esecuzione del 2026-12-05 ha stampato:

```text
t1 ok {"status": "shipped", "city": "Da Nang"}
t2 error no order with id Z999
t3 error the user did not approve this action
t4 error unknown tool: delete_everything
A100 has shipped. I did not cancel it.
```

Leggi l'output riga per riga:

- `t1` ha funzionato, quindi i dati tornano come un risultato normale.
- `t2` è fallita. Il ciclo non va in crash; restituisce il motivo con `is_error`, così un modello può correggersi o informare l'utente.
- `t3` modificherebbe dei dati, e la funzione `approve` ha detto no. Nulla è stato annullato, e l'`assert` finale lo verifica.
- `t4` non è nella lista. Solo i nomi che hai registrato possono essere eseguiti.

Questo mette alla prova il ciclo e le sue protezioni, non il giudizio di un modello. Per usare un'API vera, sostituisci la `lambda` con una funzione che invia `messages` e le definizioni dei tuoi tool e restituisce `content` e `stop_reason` della risposta. L'esempio legge il primo blocco come testo finale e gestisce solo `LookupError`; il codice reale dovrebbe cercare i blocchi di testo, gestire altri motivi di arresto e intercettare gli errori che le tue funzioni possono davvero sollevare.

## Regole prima di lasciargli toccare qualcosa di reale

Lo schema dice al modello cosa inviare. Il tuo codice deve comunque controllarlo.

- **Lista di nomi consentiti.** Cerca la funzione in un dizionario. Non passare mai una stringa scelta dal modello a `eval`, a `getattr` su un modulo o a una shell.
- **Valida gli argomenti.** Controlla tipi, intervalli e proprietà. Un id ordine ben formato può appartenere a un altro cliente.
- **Prendi l'identità dalla sessione, non dal modello.** L'id utente deve venire dal tuo sistema di accesso, mai da un argomento del tool.
- **Metti un filtro sulle scritture.** Cancellare, pagare e inviare richiedono una conferma umana o una regola rigida nel codice.
- **Limita i turni.** L'esempio si ferma dopo cinque. Senza un limite, un ciclo confuso continua a spendere.
- **Tieni piccoli i risultati.** Restituisci i campi che servono al modello, non l'intera riga del database.

I risultati dei tool contengono spesso testo proveniente dall'esterno, come email o pagine web. L'indicazione di Anthropic è di trattare quel contenuto come non attendibile, perché può contenere istruzioni rivolte al modello. Leggi la [difesa dalla prompt injection](@guide:prompt-injection) prima di collegare un tool che legge testi altrui a un tool che può agire.

Per una versione stampabile delle domande di progettazione, vedi la [checklist di progettazione degli agenti](@res:agents).

## Quando non conviene usarlo

Se il tuo programma sa già quale funzione chiamare, chiamala. Un passo fisso come «recupera l'ordine, poi riassumilo» non richiede una decisione del modello: esegui tu la ricerca e metti il risultato nel prompt. Costa meno testarlo e ha meno modi di fallire.

Il tool use si guadagna il posto quando la scelta dipende da ciò che la persona ha scritto. Se vuoi condividere gli stessi tool tra più applicazioni di IA, guarda [MCP](@guide:mcp), un protocollo per esporli.

## Approfondimento

**Le definizioni costano token.** Nomi, descrizioni e schemi vengono inviati come input, così come i blocchi di chiamata e di risultato. Vedi [cosa sono i token](@guide:tokens) e usa lo [stimatore di costo degli agenti](/it/apps/agent-cost-estimator/) per vedere come cresce un ciclo che rimanda la cronologia.

**Troppi tool peggiorano la selezione.** OpenAI suggerisce, come linea guida indicativa, di tenere disponibili meno di 20 funzioni all'inizio di un turno. La pagina di Gemini dice che l'accuratezza della selezione cala man mano che aumentano i candidati. Unisci i quasi duplicati e carica i tool rari solo quando servono.

**Schemi rigidi.** Claude e OpenAI offrono entrambi `strict: true`. Su OpenAI, la modalità strict richiede `additionalProperties: false` su ogni oggetto e ogni proprietà elencata in `required`; un valore facoltativo si esprime consentendo `null`. La modalità strict vincola la forma, non se i valori siano sensati. Se durante il debug manuale gli argomenti arrivano come una stringa rotta, il [riparatore di JSON](/it/apps/llm-json-fixer/) può aiutarti a capire perché.

**Controllare la scelta.** Ogni API ha un'impostazione `tool_choice`: automatica, forzata o nessuna, con grafie diverse. Anthropic documenta che alcuni modelli rifiutano il tool use forzato, quindi controlla prima di farci affidamento.

**Chiamate parallele.** Una singola risposta può contenere più chiamate. Gestiscile tutte. Se vuoi, esegui insieme le letture, ma pensa all'ordine prima di eseguire scritture in parallelo.

**Nuovi tentativi.** L'API del modello può rifiutare una richiesta nel mezzo di un ciclo. Ripeti la richiesta all'API, non i tool già eseguiti, e vedi [come gestire i limiti 429](@guide:rate-limit-429). Per i tool di scrittura, registra quali id di chiamata hai eseguito, così un riavvio non li ripete.

**Misuralo.** Tieni un elenco di domande con il tool e gli argomenti che ti aspetti, incluse domande in cui non va chiamato alcun tool. Rieseguilo dopo ogni modifica a descrizioni o modelli, come in [valutare un LLM](@guide:llm-eval).

## Domande frequenti

### Il modello esegue il mio codice?

Non per i tool che definisci tu. Restituisce una richiesta, ed è la tua applicazione a eseguirla. I tool lato server di un fornitore sono l'eccezione: girano sulla sua infrastruttura.

### Il function calling è la stessa cosa di un agente?

No. Una chiamata e una risposta sono function calling. Un agente di solito ripete il ciclo, scegliendo il passo successivo in base ai risultati precedenti finché raggiunge un obiettivo o un limite.

### Cosa devo restituire quando un tool fallisce?

Restituisci un errore breve e specifico, per esempio quale id non è stato trovato. Nella Claude API, imposta `is_error` a true. Non includere stack trace o segreti.

### Perché l'API rifiuta il mio risultato del tool?

Nella Claude API, le cause comuni sono un risultato mancante per una delle chiamate, un altro messaggio inserito tra la chiamata e il risultato, o del testo messo prima dei blocchi dei risultati.

### Il modello può inventare i valori degli argomenti?

Sì. Anthropic osserva che quando un valore obbligatorio manca dalla richiesta, un modello può dedurlo. Valida, e chiedi all'utente quando conta.
