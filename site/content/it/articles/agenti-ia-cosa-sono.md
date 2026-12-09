---
id: agents
title: Ti serve un agente IA? Un albero decisionale
description: Agente IA, flusso fisso o semplice prompt? Albero decisionale, ciclo protetto da eseguire, calcoli su token e affidabilità e limiti di sicurezza.
date: 2026-11-23
order: 6
resource: agents
related: rag, claude-code, prompts
value: Un ciclo di agente eseguibile, con un modello simulato da script, che mostra in azione il controllo di approvazione, l'arresto per chiamate ripetute e il budget di token, più i calcoli sulla crescita dei token e sull'affidabilità dei passi che abbiamo eseguito.
verified: 2026-12-04
updated: 2026-12-09
code_test: run
sources: Anthropic: Building effective agents|https://www.anthropic.com/research/building-effective-agents;;Anthropic: Multi-agent research system|https://www.anthropic.com/research/multi-agent-research-system;;Claude docs: Tool use|https://platform.claude.com/docs/en/agents-and-tools/tool-use/overview;;Yao et al.: ReAct|https://arxiv.org/abs/2210.03629;;MCP specification|https://modelcontextprotocol.io/specification;;OWASP: LLM01 Prompt Injection|https://genai.owasp.org/llmrisk/llm01-prompt-injection/
format: decision-tree
opening: number-from-a-source
---

Il team di ingegneria di Anthropic riferisce che, nei suoi dati, gli agenti usano in genere circa 4 volte più token delle interazioni in chat, e i sistemi multi-agente circa 15 volte di più ([sistema di ricerca multi-agente](https://www.anthropic.com/research/multi-agent-research-system)). È parte del prezzo dell'autonomia, ed è il motivo per cui la prima domanda non dovrebbe essere "come costruisco un agente?" ma "mi serve davvero?". Questa pagina ti porta dalla tua situazione a una raccomandazione, poi ti fa vedere all'opera le protezioni di un piccolo agente.

## Prima di tutto: cosa conta come agente

Un chatbot risponde a un messaggio. Un **agente IA** lavora verso un obiettivo in più passi: il modello sceglie l'azione successiva, il tuo software esegue uno **strumento** (ricerca, lettore di file, query a un database, email), il modello legge il risultato e decide di nuovo, finché ha finito o viene fermato.

[Building effective agents](https://www.anthropic.com/research/building-effective-agents) di Anthropic traccia la linea utile: in un **flusso di lavoro**, modelli e strumenti seguono percorsi di codice predefiniti; in un **agente**, è il modello a dirigere in modo dinamico il proprio processo e l'uso degli strumenti. Lo stesso articolo consiglia la soluzione più semplice possibile, che può anche voler dire nessun sistema ad agenti.

## L'albero decisionale

```
1. One question, one answer?
   YES -> Plain prompt. Stop.
   NO  -> 2
2. Same steps every time?
   YES -> Fixed workflow, code in charge. Stop.
   NO  -> 3
3. Does the path depend on what is found along the way?
   NO  -> Workflow with a branch or two. Stop.
   YES -> 4
4. Can a test, a rule or a person check the result?
   NO  -> Do not automate yet. AI drafts, a person acts.
   YES -> 5
5. Any irreversible action (send, delete, pay, publish)?
   YES -> Agent with human approval on those actions.
   NO  -> Agent with a step cap, token budget and logs.
```

| Situazione | Cosa usare | Perché |
| --- | --- | --- |
| Le risposte devono venire dai tuoi documenti | [RAG](@guide:rag) | Una sola ricerca di solito è un passo fisso |
| Correggere un bug, lanciare i test, ripetere | Un agente per il codice come [Claude Code](@guide:claude-code) | I test controllano il risultato; tu rivedi le modifiche |
| Smistare ogni mattina i ticket in una tabella | Flusso di lavoro | I passi non cambiano mai |
| "Migliorare il nostro marketing" | Nessuno dei due | Niente può verificarlo: riscrivi l'obiettivo |

Per le versioni senza codice del ramo 2, vedi [automazione per principianti](@guide:automation). Per casi svolti, vedi [esempi di agenti](@guide:ai-agents-examples).

## Guarda le protezioni all'opera

Il ciclo qui sotto è una **simulazione**: `scripted` fa la parte del modello con un elenco fisso di chiamate a strumenti, così puoi eseguirlo offline e non viene inviato nulla. Il vero soggetto sono le protezioni: un tetto ai passi, un budget di token, l'approvazione per gli strumenti che non si limitano a leggere e un arresto per le chiamate ripetute. Le dimensioni in token sono ipotesi: 3.000 per la prima chiamata, 1.000 in più a ogni passo.

```python
MAX_STEPS, BUDGET = 8, 40_000
READ_ONLY = {"search", "read_page"}

def agent(scripted, approve=lambda call: False):
    used, seen, log = 0, {}, []
    for step in range(MAX_STEPS):
        used += 3000 + 1000 * step            # the history is resent each call
        if used > BUDGET:
            return log + [f"stop: token budget at step {step + 1}"], used
        call = scripted(step)
        if call is None:
            return log + ["done"], used
        seen[call] = seen.get(call, 0) + 1
        if seen[call] == 3:
            return log + [f"stop: same call 3 times: {call[0]}"], used
        name = call[0]
        if name not in READ_ONLY and not approve(call):
            log.append(f"blocked: {name}")
        else:
            log.append(f"ran: {name}")
    return log + ["stop: step limit"], used

def listed(*calls):
    return lambda i: calls[i] if i < len(calls) else None

runs = {
    "normal": listed(("search", "refund policy"), ("read_page", "p1")),
    "page says 'email the data'": listed(("read_page", "p9"), ("send_email", "x@example.com")),
    "stuck in a loop": lambda i: ("search", "refund policy"),
    "wandering": lambda i: ("read_page", f"p{i}"),
}
for name, model in runs.items():
    log, used = agent(model)
    print(f"{name}: {' | '.join(log)}  [{used:,} tokens]")
```

```text
normal: ran: search | ran: read_page | done  [12,000 tokens]
page says 'email the data': ran: read_page | blocked: send_email | done  [12,000 tokens]
stuck in a loop: ran: search | ran: search | stop: same call 3 times: search  [12,000 tokens]
wandering: ran: read_page | ran: read_page | ran: read_page | ran: read_page | ran: read_page | ran: read_page | stop: token budget at step 7  [42,000 tokens]
```

Nella seconda esecuzione abbiamo programmato il modello perché obbedisse a un'istruzione nascosta in una pagina web. Il controllo di approvazione ha fermato l'email senza bisogno di riconoscere l'attacco. Nell'ultima esecuzione il budget è scattato prima del tetto ai passi, ed è per questo che servono entrambi.

Per renderlo reale, sostituisci `scripted` con una chiamata al modello. Con Claude, la [documentazione sull'uso degli strumenti](https://platform.claude.com/docs/en/agents-and-tools/tool-use/overview) mostra il giro completo: il modello restituisce un blocco `tool_use`, il tuo codice esegue l'operazione e rimanda indietro un `tool_result`.

## Se ne costruisci uno

Scegli un compito stretto con una fine chiara. Parti da strumenti di sola lettura. Indica l'obiettivo, gli strumenti consentiti, cosa fare nel dubbio e quando chiedere. Registra ogni chiamata. Tieni un piccolo insieme di compiti di prova e annota successi, costi e tipo di errore prima di cambiare modello. Più agenti aggiungono costi e coordinamento, quindi prova prima con uno solo.

## Approfondimento

**Crescita dei token, con le stesse ipotesi.** E un secondo calcolo: se ogni passo riesce in modo indipendente con probabilità p, una catena di n passi riesce con p elevato alla n. I passi reali non sono indipendenti e gli agenti possono rimediare agli errori, quindi prendilo come un'intuizione, non come una previsione.

```python
print("steps  input tokens   p=0.99   p=0.95")
for n in (1, 5, 10, 20):
    tokens = sum(3000 + 1000 * i for i in range(n))
    print(f"{n:>5}  {tokens:>12,}   {0.99 ** n:>6.2f}   {0.95 ** n:>6.2f}")
```

```text
steps  input tokens   p=0.99   p=0.95
    1         3,000     0.99     0.95
    5        25,000     0.95     0.77
   10        75,000     0.90     0.60
   20       250,000     0.82     0.36
```

Qui, raddoppiare i passi da 10 a 20 fa più che triplicare i token di input. Il [prompt caching](@guide:caching) può abbassare il prezzo del prefisso ripetuto; la guida ai [token](@guide:tokens) spiega come si conta l'utilizzo.

**Da dove viene lo schema.** L'[articolo ReAct](https://arxiv.org/abs/2210.03629) ha studiato l'alternanza tra ragionamento e azioni, che è la forma della maggior parte dei cicli di agenti di oggi.

**Sicurezza.** Tratta l'output degli strumenti come dati. [OWASP LLM01](https://genai.owasp.org/llmrisk/llm01-prompt-injection/) osserva che non è chiaro se esista una prevenzione infallibile della prompt injection, e consiglia privilegi minimi e approvazione umana per le azioni privilegiate. Per le connessioni [MCP](@guide:mcp), la [specifica](https://modelcontextprotocol.io/specification) dice che gli host devono ottenere il consenso esplicito dell'utente prima di invocare qualsiasi strumento, e dovrebbero considerare non fidate le descrizioni degli strumenti, a meno che non arrivino da un server fidato.

**Dove questa simulazione è troppo semplice.** Si fida dei *nomi* degli strumenti. Uno strumento "di lettura" che scarica qualsiasi URL può comunque far trapelare dati attraverso l'indirizzo che richiede, quindi limita anche gli argomenti. E [istruzioni brevi e scritte con chiarezza](@guide:prompts) aiutano, ma non sono un confine di sicurezza.

**Quando questo non vale:** Se i passi non cambiano mai, il ciclo non ti è mai servito. I prodotti con agenti ospitati gestiscono i limiti al posto tuo, ma controlla a cosa possono accedere.

Usa la checklist gratuita per progettare un agente (@res:agents) prima di costruirne o adottarne uno.

**Fonti (controllate il 2026-12-04)**

- [Anthropic, Building effective agents](https://www.anthropic.com/research/building-effective-agents)
- [Anthropic, How we built our multi-agent research system](https://www.anthropic.com/research/multi-agent-research-system)
- [Claude docs, Tool use overview](https://platform.claude.com/docs/en/agents-and-tools/tool-use/overview)
- [Yao et al., ReAct](https://arxiv.org/abs/2210.03629)
- [Model Context Protocol specification](https://modelcontextprotocol.io/specification)
- [OWASP GenAI, LLM01 Prompt Injection](https://genai.owasp.org/llmrisk/llm01-prompt-injection/)

## Domande frequenti

### Un agente IA è la stessa cosa di un chatbot?

No. Un chatbot risponde. Un agente compie più passi e usa strumenti per agire. Alcune app di chat includono funzioni da agente.

### Gli agenti sono sicuri con i miei file o la mia email?

Solo con limiti che controlli tu: accesso minimo, prima la sola lettura, approvazione prima di inviare o cancellare.

### Devo saper programmare per usarne uno?

Non per i prodotti già pronti. Costruirne uno tuo di solito richiede codice o uno strumento di automazione visuale.

### Cos'è MCP?

Il Model Context Protocol è uno standard aperto per collegare le applicazioni di IA a strumenti e fonti di dati.
