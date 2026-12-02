# Claude Code per principianti: guida alla prima sessione

> Cos'è Claude Code, come installarlo e avviarlo, i comandi e le abitudini che contano di più e come restare al sicuro mentre modifica i tuoi file.

Claude Code è l'assistente per la programmazione di Anthropic. Questa guida usa la versione da terminale (esiste anche nell'app desktop, sul web e negli IDE). A differenza di una finestra di chat, in cui copi e incolli pezzi di codice avanti e indietro, può **leggere il tuo progetto, modificare i file, eseguire comandi e test** e spiegarti che cosa ha fatto, chiedendoti sempre il permesso per le azioni importanti. Questa guida raccoglie ciò che ti serve per una prima sessione serena e produttiva. Funzioni e comandi cambiano spesso, quindi considera la documentazione ufficiale la fonte di verità e usa questo testo come una mappa.

## Che cos'è Claude Code e che cosa non è

Claude Code è un [agente di IA](https://aistepguide.com/it/guides/agenti-ia-cosa-sono/) specializzato nel lavoro sul software. Descrivi un obiettivo in linguaggio naturale e Claude Code decide quali file aprire, che cosa cambiare e quali comandi eseguire, ripetendo il ciclo finché ritiene di aver finito.

Funziona bene per:

- spiegare una base di codice che non conosci
- correggere un bug a partire dalla descrizione del sintomo
- aggiungere una piccola funzionalità o scrivere dei test
- fare refactoring ripetitivi su molti file
- preparare messaggi di commit e documentazione

**Non** garantisce codice corretto. Tratta il suo lavoro come quello di un collega junior molto veloce: utile, spesso giusto e sempre da rivedere.

## Prima di iniziare

Ti serviranno:

1. **Un computer con un terminale** (macOS, Linux oppure Windows con una configurazione supportata).
2. **Una cartella di progetto**, possibilmente sotto controllo di versione con Git, così ogni modifica è facile da rivedere e da annullare.
3. **Un account che includa Claude Code**: secondo la [guida rapida](https://code.claude.com/docs/en/quickstart) serve un abbonamento Claude (Pro, Max, Ultra, Team o Enterprise), un account Claude Console o un provider cloud supportato. Piani e limiti cambiano, quindi controlla la documentazione attuale.

Usare Git è la migliore rete di sicurezza in assoluto. Fai un commit prima di cominciare e potrai sempre confrontare o tornare indietro.

## Installazione e avvio

Il metodo di installazione è descritto nelle pagine ufficiali di Claude Code di Anthropic ed è cambiato nel tempo, con opzioni come un installer nativo e un pacchetto npm. Al 2026-12-02 la [guida rapida](https://code.claude.com/docs/en/quickstart) indica come consigliato l'installer nativo, e i comandi cambiano: confermali lì prima di copiarli. Dopo l'installazione controlla con `claude --version`, poi avvia:

```
cd percorso/del-tuo-progetto
claude
```

Al primo avvio vieni guidato nell'accesso all'account. Poi compare un prompt in cui scrivi le richieste in linguaggio normale.

## La tua prima sessione, passo dopo passo

### 1. Chiedigli di spiegare il progetto

Parti in sola lettura. Prova con: "Dammi una panoramica di questo progetto: che cosa fa, come è organizzato e come si avvia." Così capisci come Claude Code legge i file e vedi se comprende davvero la tua base di codice.

### 2. Esegui `/init`

Il comando `/init` analizza il progetto e crea un file chiamato **CLAUDE.md**. Questo file contiene le istruzioni permanenti del progetto: come compilare e testare, le convenzioni di codice, le cartelle importanti e regole come "non modificare mai i file generati". Claude Code lo legge all'inizio delle sessioni, quindi funziona come un blocco di appunti persistente. Rivedilo e correggilo. Note brevi e accurate valgono più di note lunghe.

### 3. Fai una sola piccola modifica

Chiedi qualcosa di poco rischioso: "Aggiungi un test unitario per la funzione che analizza le date" oppure "Rinomina questa variabile in tutto il progetto." Osserva che cosa propone.

### 4. Leggi le richieste di permesso

Claude Code chiede conferma prima di modificare file o eseguire comandi, a meno che tu non li abbia già autorizzati. Leggi ogni richiesta. Puoi approvare una volta sola, approvare per tutta la sessione oppure rifiutare e spiegare che cosa vuoi invece. Fai particolare attenzione ai comandi che cancellano, installano pacchetti, cambiano impostazioni di sistema o usano la rete.

### 5. Controlla tu il risultato

Esegui i test. Leggi la differenza con `git diff`. Chiedi a Claude di spiegarti tutto ciò che non capisci. Se la modifica è sbagliata, di' con precisione che cosa non va.

## I comandi da imparare per primi

I comandi si scrivono con una barra iniziale. L'elenco esatto cambia da una versione all'altra, quindi digita `/help` per vedere che cosa offre la tua. Questi sono di solito i più utili:

| Comando | A che cosa serve |
| --- | --- |
| `/help` | Mostra i comandi disponibili |
| `/init` | Crea un CLAUDE.md iniziale per il progetto |
| `/clear` | Svuota la conversazione, così un nuovo compito parte da zero |
| `/compact` | Riassume la conversazione per liberare spazio |
| `/model` | Sceglie quale modello usare |

Il tuo terminale potrebbe anche permetterti di passare a una **modalità piano**, in cui Claude propone un piano e aspetta la tua approvazione prima di cambiare qualcosa. È ottima per i compiti più grandi. Controlla nella documentazione la scorciatoia da tastiera e il comportamento attuali.

## Prompt che funzionano bene

Tutto ciò che trovi nella nostra [guida ai prompt](https://aistepguide.com/it/guides/come-scrivere-prompt-efficaci/) vale anche qui, e la nostra [guida agli agenti IA](https://aistepguide.com/it/guides/agenti-ia-cosa-sono/) spiega il ciclo che sta dietro. Per il codice aggiungi:

- **L'obiettivo e il sintomo**: "Il login fallisce con un errore 500 quando l'email contiene il segno più."
- **Come verificare**: "Dopo la modifica, esegui i test in `tests/auth`."
- **I limiti**: "Non cambiare l'API pubblica" oppure "Tocca solo i file in `src/billing`."
- **I file di riferimento**: cita i nomi dei file rilevanti, così non deve cercare alla cieca.

Per i compiti grandi, chiedi prima un piano: "Proponi un piano con i file che cambieresti. Per ora non modificare nulla."

## Gestire contesto e costi

Claude Code lavora dentro una [finestra di contesto](https://aistepguide.com/it/guides/finestra-di-contesto-ia-spiegata/) e le sessioni lunghe la riempiono con il contenuto dei file, l'output dei comandi e i messaggi precedenti. L'uso viene inoltre conteggiato in [token](https://aistepguide.com/it/guides/cosa-sono-i-token-ia/) sul tuo piano o sulla fattura delle API. Alcune abitudini aiutano:

- Usa `/clear` quando passi a un compito che non c'entra con il precedente.
- Usa `/compact` quando un lavoro lungo è ancora in corso ma la cronologia è ingombrante.
- Tieni CLAUDE.md conciso, perché viene caricato spesso. I sistemi dietro questi strumenti si appoggiano al [prompt caching](https://aistepguide.com/it/guides/prompt-caching-spiegato/) per mantenere economico il contesto ripetuto, quindi note di progetto stabili aiutano.
- Chiedi lavori mirati su file precisi invece di "migliora tutto".

## Lista di controllo per la sicurezza

- Lavora in un repository Git e fai un commit prima delle modifiche importanti.
- Non salvare segreti come le chiavi API in file che lo strumento può leggere, a meno che tu non ne sia certo. Usa variabili d'ambiente e un gestore di segreti, e aggiungi i file con i segreti all'elenco di quelli ignorati.
- Leggi i comandi prima di approvarli, soprattutto quelli con `rm`, `sudo`, `curl | sh` o installazioni di pacchetti.
- Prova gli esperimenti rischiosi in un branch separato o in una copia usa e getta del progetto.
- Fai attenzione quando lo strumento legge contenuti non attendibili, come issue o pagine web, perché possono contenere testo che cerca di influenzarlo.
- Rivedi ogni diff prima di fare commit o di pubblicare.

## Errori comuni dei principianti

1. **Chiedere troppo in una volta.** Dividi il lavoro in passi piccoli e verificabili.
2. **Saltare CLAUDE.md.** Senza appunti, ripeti le stesse istruzioni a ogni sessione.
3. **Approvare tutto senza leggere.** Le richieste di permesso sono il tuo punto di controllo.
4. **Non eseguire i test.** L'assistente può dire che funziona. Verifica.
5. **Non ricominciare mai da capo.** Le sessioni lunghe e ingarbugliate vanno alla deriva. Svuota e riformula l'obiettivo.

## Approfondimento per esperti: memoria, permessi e limiti

Questa guida copre la prima sessione. Per collegare strumenti esterni a Claude Code c'è la nostra [guida a MCP](https://aistepguide.com/it/guides/cos-e-mcp-model-context-protocol/).

**CLAUDE.md è contesto, non un blocco.** La [documentazione sulla memoria](https://code.claude.com/docs/en/memory) di Anthropic spiega che il file viene trattato come contesto e che, per impedire un'azione a prescindere da ciò che decide il modello, servono invece un hook o una regola di permesso. Suggerisce anche di tenere ogni file sotto le 200 righe circa. Un modello di partenza (segnaposto tra parentesi quadre):

```markdown
# Appunti di progetto
## Comandi
- Test: [il tuo comando di test]
- Lint: [il tuo comando di lint]
## Regole
- Non modificare mai [cartella generata]/
- Chiedi prima di aggiungere dipendenze
```

**Regole di permesso.** La [documentazione sui permessi](https://code.claude.com/docs/en/permissions) descrive regole allow, ask e deny, valutate nell'ordine deny, ask, allow: un deny vince sempre. Un esempio basato sulla sintassi della documentazione stessa (posizione del file e chiavi possono cambiare, quindi controlla):

```json
{
  "permissions": {
    "allow": ["Bash(npm run *)", "Bash(git commit *)"],
    "deny": ["Bash(git push *)", "Read(./.env)"]
  }
}
```

Metti l'`*` dopo il sottocomando: la documentazione avverte che `Bash(git * main)` corrisponde anche a opzioni di git che non volevi includere.

**Elenco delle trappole**

- Consentire un pattern troppo ampio come `Bash(git *)` solo per non vedere più le richieste: così permetti ogni sottocomando di git.
- Mettere segreti in file che lo strumento può leggere.
- Sessioni lunghe: secondo la documentazione ogni sessione parte con una finestra di contesto nuova, quindi le regole durevoli vanno in CLAUDE.md, non nella chat.
- Fidarsi di "i test passano" senza eseguirli tu stesso.

**Verifica dell'installazione.** La [guida rapida](https://code.claude.com/docs/en/quickstart) indica un installer nativo per macOS, Linux e WSL (`curl -fsSL https://claude.ai/install.sh | bash`), più varianti per Homebrew, WinGet e Windows. Verifica con `claude --version`. Attenzione: `curl | bash` esegue uno script remoto, quindi leggilo prima se la tua policy lo richiede. Con `Shift+Tab` si passa da una modalità di permessi all'altra, secondo la stessa pagina.

**Quando questi consigli NON valgono.** Se non usi il terminale, Claude Code esiste anche nell'app desktop, sul web e nelle integrazioni con gli IDE, dove i passaggi sono diversi. Se il tuo team usa impostazioni gestite, le regole dell'amministratore possono prevalere sulle tue.

## Punti chiave

- Claude Code è un agente da terminale che legge, modifica ed esegue codice con il tuo permesso.
- Usa Git, parti in sola lettura, esegui `/init` e fai prima piccole modifiche.
- Impara `/help`, `/clear`, `/compact`, `/model` e prova la modalità piano per i lavori più grandi.
- Contesto e token sono un budget. Mantieni le sessioni focalizzate.
- Rivedi sempre tu i diff e i risultati dei test.

Scarica qui sotto la [scheda gratuita su Claude Code](https://aistepguide.com/it/resources/scheda-claude-code/), così tieni l'essenziale accanto al terminale.

### Fonti (controllate il 2026-12-02)

- [Guida rapida di Claude Code](https://code.claude.com/docs/en/quickstart)
- [Come Claude ricorda il tuo progetto (CLAUDE.md)](https://code.claude.com/docs/en/memory)
- [Configurare i permessi](https://code.claude.com/docs/en/permissions)
- [Anthropic, Building effective agents](https://www.anthropic.com/engineering/building-effective-agents)

## Domande frequenti

### Devo saper programmare per usare Claude Code?

Una conoscenza di base aiuta molto, perché devi giudicare se le modifiche sono corrette e sicure. Chi comincia può usarlo per imparare chiedendo spiegazioni, ma dovrebbe tenere le modifiche piccole e sempre riviste.

### Claude Code è gratuito?

L'accesso dipende dai piani Anthropic e dai prezzi delle API del momento, che cambiano. Controlla il sito ufficiale per sapere che cosa è incluso e quali sono i limiti di utilizzo.

### Claude Code può rompere il mio progetto?

Può sbagliare come qualsiasi strumento. Il controllo di versione, le richieste di permesso e l'esecuzione dei test sono la tua protezione. Fai un commit prima delle modifiche importanti, così puoi tornare indietro.

### Che cos'è CLAUDE.md?

È un file di testo semplice nel tuo progetto che contiene istruzioni e appunti per Claude Code, per esempio come eseguire i test e quali convenzioni seguire. Puoi modificarlo come qualsiasi documento.

### In che cosa si differenzia da un chatbot che scrive codice?

Un chatbot ti dà del testo da copiare. Claude Code opera dentro il tuo progetto: legge i file, fa modifiche, esegue comandi e controlla i risultati in un ciclo, chiedendo permesso lungo la strada.

---
AI Step Guide · https://aistepguide.com/it/guides/guida-claude-code-per-principianti/
