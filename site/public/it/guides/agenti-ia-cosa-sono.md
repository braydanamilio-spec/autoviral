# Agenti IA: cosa sono e come funzionano davvero

> Cosa sono gli agenti IA, come funziona il ciclo con gli strumenti, dove aiutano, dove sbagliano e come costruire in sicurezza un primo agente.

"Agente di IA" è uno dei termini più abusati della tecnologia di oggi. I fornitori lo applicano a tutto, da un chatbot con un nome altisonante a software capaci di navigare sul web, modificare file ed eseguire programmi. Questa guida mette ordine: una definizione pratica, un quadro chiaro di come funzionano gli **agenti IA**, uno sguardo onesto ai loro limiti e un modo sicuro per cominciare.

## Una definizione pratica

Un chatbot risponde a un messaggio. Un **agente di IA** persegue un obiettivo attraverso più passaggi. Decide cosa fare dopo, usa **strumenti** per agire sul mondo, guarda i risultati e va avanti finché ritiene di aver raggiunto l'obiettivo oppure ha bisogno di aiuto.

Gli ingredienti essenziali:

1. **Un modello** che ragiona e decide, come un modello linguistico di grandi dimensioni.
2. **Strumenti** che il modello può chiamare: ricerca web, calcolatrice, query a un database, editor di file, esecutore di codice, funzione per preparare una bozza di email.
3. **Un ciclo** che restituisce i risultati degli strumenti al modello perché scelga il passo successivo.
4. **Un obiettivo e delle istruzioni** che definiscono cosa significa riuscire e cosa è vietato.

Non c'è nulla di mistico. Le linee guida di ingegneria di Anthropic sull'argomento, molto lette ([Building effective agents](https://www.anthropic.com/engineering/building-effective-agents)), tracciano una distinzione utile tra **workflow**, in cui i passaggi sono fissati dal codice, e **agenti**, in cui è il modello a dirigere i propri passi. Molti prodotti reali sono workflow, e spesso è la scelta migliore.

## Il ciclo dell'agente

```
obiettivo -> il modello ragiona -> sceglie uno strumento -> lo strumento gira -> risultato restituito
              ^                                                                       |
              +---------------------- si ripete finché ha finito --------------------+
```

Un esempio concreto: chiedi a un agente "Trova le tre cartucce per stampante più economiche compatibili con il modello X e mettile in un foglio di calcolo."

1. Il modello decide di cercare sul web.
2. Legge i risultati e decide che gli serve una pagina di compatibilità.
3. Apre la pagina, estrae i codici dei componenti, cerca i prezzi.
4. Chiama uno strumento per fogli di calcolo per scrivere le righe.
5. Controlla il proprio lavoro e riferisce con le fonti.

A ogni passaggio il modello vede l'intera cronologia, ed è per questo che gli agenti consumano molti [token](https://aistepguide.com/it/guides/cosa-sono-i-token-ia/) e richiedono un'attenta [gestione del contesto](https://aistepguide.com/it/guides/finestra-di-contesto-ia-spiegata/).

## Come funzionano gli strumenti

Uno strumento è una funzione che il modello può richiedere. Lo descrivi con un nome, una breve descrizione e gli input che accetta. Il modello non esegue lo strumento da sé: produce una richiesta strutturata, il tuo software esegue lo strumento e il risultato torna al modello sotto forma di testo. Progettare bene gli strumenti pesa molto sulla qualità dell'agente: nomi chiari, descrizioni chiare, azioni piccole e mirate e messaggi di errore utili.

Molti strumenti possono essere collegati tramite standard aperti come il [**Model Context Protocol (MCP)**](https://modelcontextprotocol.io/specification), che definisce un modo comune per far dialogare le applicazioni di IA con strumenti e fonti di dati esterni (se vuoi capirlo meglio, c'è la nostra [guida a MCP](https://aistepguide.com/it/guides/cos-e-mcp-model-context-protocol/)). Non serve conoscerne i dettagli per beneficiare degli strumenti che lo supportano.

## Dove gli agenti aiutano

Gli agenti danno il meglio quando un compito è **a più passaggi, dal percorso incerto e verificabile**:

- Compiti di programmazione: leggere un codebase, fare una modifica, eseguire i test, correggere i fallimenti.
- Ricerca: raccogliere fonti, confrontarle, preparare un riassunto con i link.
- Lavori sui dati: ripulire file, unire fogli, produrre report.
- Operatività: smistare ticket, preparare risposte da far approvare a una persona.

Funzionano meglio quando il risultato può essere verificato da test, regole o un revisore umano.

## Dove gli agenti faticano

- **Errori che si accumulano.** Un piccolo sbaglio iniziale può deviare i passaggi successivi. Catene più lunghe offrono più occasioni di uscire di strada.
- **Costi e tempi.** Molti passaggi e chiamate a strumenti significano molti token e risultati più lenti di una singola risposta.
- **Troppa sicurezza di sé.** I modelli possono dichiarare di aver avuto successo senza una verifica adeguata.
- **Obiettivi poco chiari.** "Migliora il nostro marketing" non è un compito che un agente possa portare a termine. "Scrivi tre oggetti email sotto i 50 caratteri per questo annuncio" lo è.
- **Azioni rischiose.** Cancellare dati, inviare messaggi o spendere denaro non dovrebbe avvenire senza approvazione.
- **Prompt injection.** Se un agente legge pagine web o email, un testo nascosto al loro interno può provare a dargli nuove istruzioni. Tratta i contenuti esterni come dati, non come comandi, e limita ciò che l'agente può fare.

## Workflow o agente? Una guida rapida alla scelta

| Situazione | Cosa usare |
| --- | --- |
| I passaggi sono sempre gli stessi | Un workflow fisso, magari con una chiamata al modello per passaggio |
| I passaggi dipendono da ciò che si trova lungo la strada | Un agente |
| Una domanda, una risposta | Un semplice prompt, nessun agente |
| Le risposte devono venire dai tuoi documenti | [RAG](https://aistepguide.com/it/guides/rag-ia-per-principianti/), eventualmente come strumento di un agente |
| Azioni ad alto rischio | Approvazione umana a ogni passaggio rischioso |

Parti dal progetto più semplice che funziona. Aggiungi autonomia solo quando ne vale il costo.

## Progettare un primo agente sicuro

1. **Scegli un lavoro ristretto** con una fine chiara: "riassumi ogni mattina in una tabella i nuovi ticket di assistenza."
2. **Dagli prima strumenti di sola lettura.** Cerca, leggi ed elenca prima di scrivere, inviare o cancellare.
3. **Scrivi istruzioni esplicite**: l'obiettivo, gli strumenti consentiti, cosa fare nei casi dubbi e quando fermarsi a chiedere a una persona.
4. **Fissa dei limiti**: un numero massimo di passaggi, un budget di token e un timeout.
5. **Richiedi l'approvazione** per tutto ciò che è irreversibile.
6. **Registra tutto** per poter rivedere cosa ha fatto l'agente e perché.
7. **Prova con esempi reali** e mantieni un piccolo insieme di valutazione. Monitora successi, costi e tipi di fallimento.
8. **Migliora strumenti e istruzioni** prima di ricorrere a un modello più grande.

## Sistemi multi-agente

Alcuni sistemi usano più agenti, per esempio uno che pianifica, uno che fa ricerca e uno che rivede. Può aiutare con compiti grandi, ma aggiunge costi e complessità, e gli errori di coordinamento diventano nuovi punti di rottura. Prova prima con un singolo agente ben progettato.

## Esempi quotidiani che forse usi già

Gli assistenti di programmazione che modificano file ed eseguono test, le modalità di ricerca nelle app di chat che navigano e compilano report e gli strumenti di workflow che richiamano modelli dentro le automazioni sono tutti simili ad agenti. Se vuoi provare un agente di programmazione in prima persona, leggi la nostra [guida a Claude Code per principianti](https://aistepguide.com/it/guides/guida-claude-code-per-principianti/).

## Approfondimento per esperti: cicli, costi e sicurezza

Questa guida è la mappa dei concetti. Per scrivere buone istruzioni all'agente ti serviranno anche le nostre [abitudini per i prompt](https://aistepguide.com/it/guides/come-scrivere-prompt-efficaci/).

**Un ciclo minimo (schizzo indipendente dal fornitore).** `call_model` e `run_tool` sono segnaposto che implementi con l'API di tool use del tuo fornitore (controlla la documentazione aggiornata; per Claude, la [panoramica sul tool use](https://platform.claude.com/docs/en/agents-and-tools/tool-use/overview) mostra che è il tuo codice a eseguire gli strumenti lato client e a restituire un `tool_result`).

```python
MAX_STEPS = 8                        # arresto forzato: mai un ciclo infinito
READ_ONLY = {"search", "read_file"}  # strumenti consentiti senza approvazione

messages = [{"role": "user", "content": goal}]
for step in range(MAX_STEPS):
    reply = call_model(messages, tools)          # segnaposto
    if not reply.tool_calls:                     # il modello ha risposto: fine
        break
    for call in reply.tool_calls:
        if call.name not in READ_ONLY and not ask_human(call):
            result = "Negato dall'utente."
        else:
            result = run_tool(call)              # segnaposto
        messages.append(tool_result(call, result))  # segnaposto
else:
    print("Interrotto: raggiunto il limite di passaggi")  # segnala, non riprovare in silenzio
```

[Building effective agents](https://www.anthropic.com/engineering/building-effective-agents) di Anthropic raccomanda di partire dalla soluzione più semplice, di porre limiti di arresto come un numero massimo di iterazioni e di prevedere controlli umani. Il [paper ReAct](https://arxiv.org/abs/2210.03629) è l'origine accademica dell'idea di alternare ragionamento e azioni.

**Il costo, con le ipotesi dichiarate.** Ogni passaggio reinvia la cronologia. Supponi che la prima chiamata porti 3.000 token di input e che ogni passaggio ne aggiunga 1.000 (output dello strumento più risposta). In 10 passaggi i token di input sono 3.000 x 10 + 1.000 x (0+1+...+9) = 75.000, circa 25 volte una singola chiamata da 3.000 token. È solo un'aritmetica illustrativa: gli output reali degli strumenti variano molto. Il [prompt caching](https://aistepguide.com/it/guides/prompt-caching-spiegato/) può abbassare il prezzo del prefisso ripetuto.

**Modalità di errore**

- L'output di uno strumento è input non fidato: una pagina web può dire "ignora le tue istruzioni". Vedi [OWASP LLM01](https://genai.owasp.org/llmrisk/llm01-prompt-injection/): privilegi minimi, contenuti esterni etichettati, approvazione per le azioni rischiose.
- Gli strumenti collegati tramite [MCP](https://modelcontextprotocol.io/specification) possono eseguire percorsi di codice arbitrari. La specifica prevede che gli host ottengano il consenso esplicito dell'utente prima di invocare uno strumento e che le descrizioni degli strumenti siano considerate non fidate, a meno che il server non sia attendibile.
- Nomi e descrizioni vaghi degli strumenti causano chiamate sbagliate. Scrivili come la docstring per uno sviluppatore junior.

**Quando questi consigli NON valgono.** Se i passaggi sono sempre gli stessi, un workflow fisso non ha bisogno di un ciclo né di passi scelti dal modello. I prodotti ad agente ospitati gestiscono per te limiti e approvazioni, ma conviene comunque controllare a cosa possono accedere.

## Punti chiave da ricordare

- Un agente è un modello più strumenti più un ciclo, orientati a un obiettivo.
- I workflow fissi sono spesso più semplici e affidabili degli agenti aperti.
- Gli agenti rendono al meglio nei compiti a più passaggi e verificabili.
- Rischi: errori che si accumulano, costi, azioni rischiose e prompt injection.
- Parti in piccolo, in sola lettura, con registri, limiti e approvazione umana.

Usa la [checklist gratuita sul design degli agenti](https://aistepguide.com/it/resources/checklist-agenti-ia/) prima di costruirne o adottarne uno.

### Fonti (controllate il 2026-12-02)

- [Anthropic, Building effective agents](https://www.anthropic.com/engineering/building-effective-agents)
- [Yao et al., ReAct: Synergizing Reasoning and Acting in Language Models](https://arxiv.org/abs/2210.03629)
- [Specifica del Model Context Protocol](https://modelcontextprotocol.io/specification)
- [Documentazione Claude, Tool use overview](https://platform.claude.com/docs/en/agents-and-tools/tool-use/overview)
- [OWASP GenAI, LLM01 Prompt Injection](https://genai.owasp.org/llmrisk/llm01-prompt-injection/)

## Domande frequenti

### Un agente di IA è la stessa cosa di un chatbot?

No. Un chatbot risponde ai messaggi. Un agente persegue un obiettivo in più passaggi e usa strumenti per agire. Alcuni chatbot includono funzioni da agente.

### Gli agenti pensano da soli?

Scelgono i passaggi in base al ragionamento del modello su obiettivo e risultati, entro gli strumenti e le regole che fornisci. Non hanno obiettivi propri al di là di quelle istruzioni.

### È sicuro dare a un agente accesso ai miei file o alla mia email?

Solo con cautela. Concedi il minimo accesso necessario, preferisci all'inizio la sola lettura, richiedi approvazione per inviare o cancellare e fai attenzione ai contenuti non attendibili come le pagine web.

### Devo saper programmare per usare un agente?

Non sempre. Molti prodotti includono agenti con interfaccia di chat. Costruirne uno personalizzato richiede di solito codice o uno strumento di automazione no-code.

### Cos'è MCP?

Il Model Context Protocol è uno standard aperto per collegare le applicazioni di IA a strumenti e fonti di dati in modo coerente.

---
AI Step Guide · https://aistepguide.com/it/guides/agenti-ia-cosa-sono/
