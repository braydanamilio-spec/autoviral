---
id: claude-md-project-setup
title: CLAUDE.md in Claude Code: guida pratica alla configurazione
description: Configura CLAUDE.md in Claude Code perché ricordi le regole del progetto a ogni sessione: dove va il file, cosa scriverci e cosa evitare.
date: 2027-01-07
publish_at: 2027-01-07T08:00
order: 120
category: agents-tools
tags: Claude Code|CLAUDE.md|configurazione del progetto
tagkeys: claude-code|claude-md|project-setup
flow: Esegui /init>Sfoltisci la bozza>Aggiungi regole>Importa file>Rivedi spesso
glance: Ideale per=Istruzioni di progetto ripetute|Obiettivo=Breve e specifico|Ricorda=È contesto, non applicazione forzata
anchors: CLAUDE.md|configurare CLAUDE.md in Claude Code|file CLAUDE.md|configurazione progetto Claude Code
sources: How Claude remembers your project (Claude Code docs)|https://code.claude.com/docs/en/memory;;Claude Code overview|https://code.claude.com/docs/en/overview;;Model Context Protocol|https://modelcontextprotocol.io;;Building effective agents (Anthropic)|https://www.anthropic.com/research/building-effective-agents
related: claude-code, context, claude-code-vs-codex-copilot, mcp-server-tutorial, ai-agents-examples
level: Intermedio
verified: 2026-12-02
format: teardown
opening: number-from-a-source
value: Un modello di CLAUDE.md con regole verificabili, un file di regole limitato a certi percorsi e una tabella decisionale su cosa va in CLAUDE.md, nelle regole, nei permessi o negli hook, con un test per provare che il file viene davvero seguito.
approved: 2026-12-05 owner standing rule 2026-12-04: web articles publish when QA passes; translation reviewed by a separate AI agent (owner decision 2026-12-05 relayed by coordinating session: no native review)
---

La documentazione di Claude Code suggerisce di tenere ogni CLAUDE.md sotto le circa 200 righe, perché i file più lunghi usano più contesto e possono ridurre quanto bene vengono seguite le istruzioni ([documentazione sulla memoria](https://code.claude.com/docs/en/memory)). La maggior parte dei file che superano quel limite non fallisce per un unico grande errore. Fallisce per decine di righe piccole e dall'aria ragionevole.

Perciò, invece di un'altra panoramica, questa è un'autopsia. Qui sotto c'è un file realistico, etichettato come **esempio** (lo abbiamo scritto per questo articolo; non viene da un progetto reale). Lo smontiamo riga per riga e poi mostriamo la versione riparata. Se lo strumento è nuovo per te, parti dalla nostra [guida a Claude Code per principianti](@guide:claude-code) e dalla [panoramica](https://code.claude.com/docs/en/overview) ufficiale.

## L'esempio: un CLAUDE.md che sembra a posto e non lo è

```markdown
# La mia app
Questa è un'app web. Usa TypeScript e React e un backend Node.
Amiamo il codice pulito. Scrivi buon codice e fai attenzione.
Il progetto ha questi file: src/index.ts, src/app.tsx, src/api/users.ts, ... (altre 40 righe)
Usa sempre le tabulazioni. Non usare mai le tabulazioni. (vedi guida di stile)
Test: npm test
La password del db di staging è hunter2.
Per favore non toccare la cartella generata, è davvero importante!!!
Per l'autenticazione, vedi il lungo testo sotto.
(180 righe di saggio incollato sul design dell'autenticazione)
```

Qui non c'è nulla di malevolo. Ogni riga è stata aggiunta da qualcuno con una buona ragione. Ora la dissezione.

## Riga per riga: cosa non va e perché

| Riga di esempio | Problema | Perché fa danni |
| --- | --- | --- |
| "Usa TypeScript e React e un backend Node." | Claude può leggerlo dal codice | Costa contesto, non aggiunge informazioni |
| "Scrivi buon codice e fai attenzione." | Non verificabile | Nessuno, Claude compreso, può dire se è stata seguita |
| Un elenco di ogni file | Duplica il repository | Diventa obsoleto; la documentazione indica che il taglio di `/doctor` elimina strutture di cartelle e altro contenuto che Claude ricava dal codice |
| "Usa sempre le tabulazioni. Non usare mai le tabulazioni." | Contraddizione | La documentazione avverte che Claude può scegliere una delle due |
| "La password del db è hunter2" | Segreto in un file versionato | Finisce nel controllo di versione; usa variabili d'ambiente o regole di permesso |
| "Per favore non toccare la cartella generata!!!" | Regola rigida scritta come testo | La documentazione tratta CLAUDE.md come contesto, non come applicazione forzata |
| "(180 righe di saggio)" | Lunga spiegazione in linea | Spinge il file oltre la soglia delle 200 righe; meglio collegare o importare |

Due fatti della documentazione spiegano gran parte della tabella. Primo, CLAUDE.md è **contesto, non configurazione applicata d'obbligo**; per azioni che non devono mai accadere la documentazione rimanda a hook e permessi. Secondo, **specifico e conciso funziona meglio**: più l'istruzione è precisa, più costantemente viene seguita. La nostra spiegazione sulla [finestra di contesto](@guide:context) mostra perché ogni riga in più ha un costo, e la [guida ai token](@guide:tokens) spiega perché quel costo si ripete a ogni sessione.

### Dopo: il file riparato

```markdown
# <Nome del progetto>
<!-- Nota per chi mantiene: i commenti HTML a livello di blocco vengono rimossi prima del caricamento, quindi non costano contesto -->

## Comandi
- Installazione: `<npm ci>`   Test: `<npm test>`   Lint: `<npm run lint>`

## Regole
- Esegui test e lint prima di dire che un compito è finito.
- Non modificare `<src/generated/>`; rigenera con `<npm run codegen>`.
- Chiedi prima di aggiungere una nuova dipendenza.
- Usa la modalità strict di TypeScript; gli handler API stanno in `src/api/`.

## Altri dettagli
@docs/architecture.md
```

Ogni riga sopravvissuta è controllabile ("i test sono stati eseguiti?"), è qualcosa che Claude non può indovinare, oppure rimanda a un file più lungo. Sostituisci le parti tra parentesi angolari e cancella ogni riga che non puoi verificare.

Le importazioni non sono un lasciapassare. La sintassi `@path/to/file` espande il file importato nel contesto insieme al file che lo importa, quindi, come chiarisce la documentazione, aiuta l'organizzazione ma non riduce il costo di contesto. Metti un percorso tra backtick se vuoi solo menzionarlo.

### Dove dovrebbe stare ogni riga corretta

Diverse righe dell'esempio erano in realtà nel posto sbagliato. Questa tabella segue la documentazione sulla memoria.

| Vuoi... | Usa | Perché |
| --- | --- | --- |
| Condividere comandi e convenzioni con il team | `CLAUDE.md` di progetto (`./CLAUDE.md` o `./.claude/CLAUDE.md`) | Caricato a ogni sessione, versionato in git |
| Tenere preferenze personali su tutti i progetti | `~/.claude/CLAUDE.md` | Vale ovunque |
| Tenere URL di sandbox o dati di test personali | `CLAUDE.local.md`, escluso con gitignore | Privato, caricato come CLAUDE.md |
| Fissare standard aziendali | Un file di criteri gestito | Impostato dall'IT |
| Applicare regole solo ad alcuni file | `.claude/rules/*.md` con un campo `paths` | Si carica solo quando Claude tocca file corrispondenti |
| Garantire che qualcosa non accada mai | Regola di permesso o un hook | Applicato dal client, non dal giudizio del modello |

I file della tua cartella di lavoro e delle cartelle superiori si caricano all'avvio della sessione, quelli delle sottocartelle su richiesta. Vengono combinati invece di sovrascriversi, quindi un file della cartella superiore, il tuo file utente e un file annidato possono contraddirsi senza che te ne accorga.

Una regola limitata a certi percorsi, salvata come `.claude/rules/api.md`:

```markdown
---
paths:
  - "src/api/**/*.ts"
---
- Ogni endpoint valida l'input e restituisce la forma di errore standard.
```

E la regola di permesso che sostituisce "per favore non toccare!!!". Questa blocca la lettura di un file di segreti; controlla la sezione sui permessi della documentazione ufficiale, raggiungibile dalla [panoramica](https://code.claude.com/docs/en/overview), per la sintassi attuale prima di farci affidamento.

```json
{ "permissions": { "deny": ["Read(./.env)"] } }
```

## Fallo sul tuo file

1. Apri il progetto in un terminale e avvia Claude Code.
2. Esegui `/init`. Secondo la documentazione analizza il codice e abbozza comandi e convenzioni; se un CLAUDE.md esiste già, suggerisce miglioramenti invece di sovrascriverlo.
3. Applica alla bozza la tabella dell'autopsia: elimina l'ovvio, risolvi le contraddizioni, togli i segreti.
4. Aggiungi ciò che Claude non può indovinare: abitudini del team, trappole nascoste, stranezze volute.
5. Testalo. Apri una nuova sessione e chiedi "Quali comandi conosci per questo progetto?". Poi dai un compito che dovrebbe attivare una regola, per esempio modificare la cartella generata, e osserva se Claude rifiuta o chiede. Se una regola viene ignorata, rendila più breve e concreta prima di aggiungere enfasi.
6. Fai il commit del file; tieni le note private nel file locale e aggiungilo a `.gitignore`.

Mantienilo sano: quando correggi Claude due volte sulla stessa cosa, aggiungi una riga; una volta al mese cancella le regole che non valgono più; apri `/memory` per gestire le impostazioni della memoria. CLAUDE.md è anche diverso dalla memoria automatica: CLAUDE.md è ciò che scrivi tu, la memoria automatica è ciò che Claude impara. Abbina il file a buone abitudini di prompting tratte da [scrivere prompt migliori](@guide:prompts) e dalla [guida al prompt engineering](@guide:prompt-engineering-guide).

## Approfondimento: agenti, AGENTS.md e limiti

Claude Code può comportarsi da agente che legge file, esegue comandi e usa strumenti collegati. L'articolo di Anthropic sulla [costruzione di agenti efficaci](https://www.anthropic.com/research/building-effective-agents) raccomanda istruzioni chiare e limiti sensati, ed è proprio ciò che offre un file di note di progetto. Per estendere ciò che lo strumento può raggiungere, leggi del [Model Context Protocol](https://modelcontextprotocol.io) e il nostro [tutorial sul server MCP](@guide:mcp-server-tutorial); per piccoli agenti in pratica, guarda gli [esempi di agenti IA](@guide:ai-agents-examples). Se il tuo repository ha già un `AGENTS.md`, la documentazione dice che Claude può leggerlo quando non esiste un CLAUDE.md, e un CLAUDE.md può importarlo per evitare regole duplicate. I dettagli dipendono dalla tua versione, quindi controlla la documentazione.

**Quando questo non vale:** Per uno script usa e getta o una cartella temporanea, un file di note è eccessivo; descrivi semplicemente il compito. Un file di note non sostituisce mai test, revisione del codice o permessi per qualsiasi cosa rischiosa.

Vuoi un riferimento rapido mentre riordini il file? Scarica la nostra [scheda gratuita di Claude Code](@res:claude-code) e tieni comandi e passaggi di configurazione accanto al terminale.

## Punti chiave

- CLAUDE.md conserva istruzioni che Claude legge all'inizio di ogni sessione.
- Esegui `/init` per generare una bozza, poi sfoltiscila e aggiungi ciò che non è ovvio.
- Tienilo breve e specifico, puntando a meno di circa 200 righe.
- Orienta il comportamento ma non lo impone; usa hook o permessi per le regole rigide.
- Usa file utente, di progetto e locali per ambiti diversi, e tieni fuori i segreti.
- Rivedi il file regolarmente per rimuovere regole superate o in conflitto.

## Domande frequenti

### Che cos'è CLAUDE.md in Claude Code?

È un file markdown di istruzioni che Claude Code legge all'inizio di ogni sessione, così non devi ripetere regole, comandi e convenzioni del progetto. Può esistere a livello di progetto, utente, locale e organizzazione.

### Dove devo mettere il file CLAUDE.md?

Per un file di progetto condiviso usa `./CLAUDE.md` o `./.claude/CLAUDE.md` nella radice del progetto e fanne il commit. Per le preferenze personali su tutti i progetti usa `~/.claude/CLAUDE.md`. Per note private sul singolo progetto usa un file locale e aggiungilo a `.gitignore`.

### Quanto deve essere lungo un CLAUDE.md?

La documentazione ufficiale suggerisce di restare sotto le circa 200 righe per file, perché i file più lunghi consumano più contesto e possono ridurre quanto bene vengono seguite le istruzioni. Sposta i dettagli che servono di rado in regole limitate a percorsi o in file collegati.

### Claude segue sempre CLAUDE.md?

Non è garantito. Il file è trattato come contesto e non come configurazione imposta, quindi le istruzioni concrete e concise funzionano meglio. Per azioni che non devono mai accadere usa permessi o hook invece di affidarti al testo.

### Posso generare CLAUDE.md automaticamente?

Sì. Eseguendo `/init`, Claude analizza il codice e abbozza un file iniziale con i comandi e le convenzioni che trova. Rivedi e modifica quella bozza, perché non può conoscere le regole non scritte del tuo team.
