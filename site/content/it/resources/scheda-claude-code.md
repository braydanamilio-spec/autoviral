---
id: claude-code
title: Prima sessione con Claude Code: percorso commentato e cheat sheet
description: Una prima sessione di Claude Code commentata, con comandi reali e comandi slash, abitudini sicure, uno schema di prompt per i compiti di programmazione e una checklist da stampare.
date: 2026-11-24
updated: 2026-12-02
verified: 2026-12-02
format: session-transcript
tags: claude code | comandi slash | cli | principianti | flusso di programmazione
value: Una prima sessione commentata riga per riga, con ogni comando verificato sulla documentazione ufficiale di Claude Code, più uno schema di prompt e abitudini di sicurezza.
image: /img/resources/claude-code-cheat-sheet.svg
image_alt: Sessione di terminale commentata che mostra claude, una domanda di panoramica, un piano, la revisione di un diff e un commit
---

La tua prima sessione con Claude Code si può fare in una decina di minuti, e la maggior parte del valore viene da cinque mosse: partire da un repository Git pulito, fare una domanda in sola lettura, pianificare prima di modificare, fare una piccola modifica e leggere il diff. Questa pagina percorre riga per riga una sessione d'esempio, poi raccoglie comandi e abitudini in un cheat sheet. Comandi e funzioni cambiano, quindi ogni comando qui è stato controllato sulla documentazione ufficiale il 2026-12-02.

![Prima sessione commentata: claude, domanda di panoramica, /init, piano, piccola modifica, /diff, commit|Una sessione in sei mosse, ciascuna spiegata qui sotto.](/img/resources/claude-code-cheat-sheet.svg)

## Prima della sessione

Ti servono un terminale, un progetto e un abbonamento Claude, un account Console o un fornitore cloud supportato. La guida rapida nella documentazione elenca i comandi di installazione per ogni sistema. Su macOS, Linux e WSL l'installer nativo è:

```bash
curl -fsSL https://claude.ai/install.sh | bash
claude --version
```

Se `claude --version` stampa un numero di versione seguito da `(Claude Code)`, ha funzionato. Se la shell dice che il comando non è stato trovato, la cartella di installazione non è nel tuo PATH; la documentazione indica come rimediare. Preferisci sempre le istruzioni ufficiali aggiornate a qualsiasi copia, questa compresa.

Poi assicurati che il progetto sia un repository Git con un commit pulito. È il tuo pulsante di annullamento.

```bash
cd ~/projects/shop-api
git status
```

## La sessione commentata

Questa è una sessione **illustrativa**. Le risposte sono parafrasi condensate, non una registrazione reale, e il tuo output sarà diverso. I comandi, invece, sono reali. Le righe che iniziano con `>` sono ciò che digiti dentro Claude Code. Le righe che iniziano con `#` sono le nostre note.

```text
$ claude
# Starts interactive mode from the project folder. On first use
# it asks you to log in through the browser.

> what does this project do?
> where is the main entry point?
# Read-only questions first. Claude reads files as needed; you
# do not paste context. You learn whether it understood the repo
# before it can break anything.

> /init
# Creates a starting CLAUDE.md for the project. Open it and
# edit it: keep what is true and short, delete the rest.

> /plan fix the discount bug in checkout
# Enters plan mode with a task. Claude proposes steps and does
# not edit files yet. Read the plan. Say "step 2 is too broad,
# change only discount.py" before approving.

> Goal: apply_discount() should never return a negative total.
> Symptom: order of 20 with a 25 coupon returns -5.
> Files: shop/discount.py, tests/test_discount.py
> Boundaries: do not touch the payment module.
> Verify: run pytest tests/test_discount.py
# The prompt pattern from the cheat sheet below. Claude changes
# the code and runs the verification you named.

> /diff
# Shows the working-tree changes, including what Claude edited.
# Read them like a pull request from a new teammate.

> commit this with a short message
# Git in plain language. You can also run git yourself.

> /clear
# Starts a new conversation with empty context for the next,
# unrelated task. Bring the old one back with /resume.
```

Che cosa ti dà ogni mossa:

1. **`claude`**. Avvia una sessione nella cartella corrente. Varianti dalla documentazione: `claude "task"` parte con un prompt, `claude -p "query"` esegue una volta ed esce, `claude -c` continua l'ultima conversazione in questa directory, `claude -r` riprende una conversazione precedente.
2. **Domande in sola lettura.** I primi esempi della documentazione sono «what does this project do?» e «explain the folder structure». Se la risposta è sbagliata, il vero problema è il tuo CLAUDE.md o la struttura delle cartelle.
3. **`/init`.** Secondo il riferimento dei comandi, inizializza il progetto con una guida CLAUDE.md. CLAUDE.md contiene istruzioni che scrivi per Claude; viene caricato a ogni sessione. Tienilo breve e accurato.
4. **`/plan`.** Entra in modalità piano dal prompt, con una descrizione facoltativa. Usalo per lavori grandi o rischiosi.
5. **Lo schema del prompt.** Cinque righe con etichetta eliminano la maggior parte delle ambiguità.
6. **`/diff` e test.** Claude che dice «fatto» non è una prova. La pagina delle buone pratiche della documentazione lo dice chiaramente: dai a Claude un controllo da eseguire. I tuoi test sono quel controllo.

## Lo schema del prompt

```text
Goal: [what should work]
Symptom or context: [what happens now]
Files: [relevant paths]
Boundaries: [what not to touch]
Verify: [which tests or commands to run]
```

Per i lavori grandi aggiungi: «Proponi prima un piano. Non modificare ancora nulla». Il consiglio della documentazione è dello stesso spirito: sii specifico. «Correggi il bug di login per cui gli utenti vedono una schermata vuota dopo aver inserito credenziali sbagliate» è meglio di «correggi il bug».

## Cheat sheet dei comandi

| Comando | Che cosa fa (secondo il riferimento dei comandi) |
| --- | --- |
| `/help` | Mostra i comandi disponibili |
| `/init` | Inizializza il progetto con una guida CLAUDE.md |
| `/plan [description]` | Entra in modalità piano, facoltativamente con un compito |
| `/diff` | Rivede le modifiche della cartella di lavoro, comprese quelle di Claude |
| `/context` | Mostra l'uso attuale del contesto come griglia colorata |
| `/compact [instructions]` | Riassume la conversazione per liberare contesto |
| `/clear` | Avvia una nuova conversazione con contesto vuoto |
| `/resume [session]` | Riprende una conversazione per ID o nome, oppure apre il selettore |
| `/rewind` | Riporta la conversazione e/o il codice a un punto precedente |
| `/model [model]` | Cambia il modello e lo salva come predefinito per le nuove sessioni |
| `/memory` | Modifica i file CLAUDE.md e le impostazioni della memoria automatica |
| `/permissions` | Gestisce le regole di consenso, richiesta e rifiuto per gli strumenti |

Digita `/` per vedere tutto ciò che hai a disposizione; l'elenco dipende da versione, plugin e skill. Scorciatoie dalla guida rapida: Tab completa, la freccia su richiama la cronologia, `Shift+Tab` passa da una modalità di permessi all'altra.

## Abitudini di sicurezza

- **Prima il commit, un ramo per gli esperimenti.** Così ogni modifica sbagliata dista un solo `git restore`. Anche `/rewind` può annullare i checkpoint di conversazione e codice.
- **Conosci la tua modalità di permessi.** La pagina delle buone pratiche dice che le nuove sessioni di terminale partono in modalità automatica, dove un classificatore approva le azioni di routine e blocca quelle rischiose; la tua organizzazione può cambiarla. Premi `Shift+Tab` per vedere o cambiare la modalità. Metti le regole del «mai» nelle regole di rifiuto, non nella speranza: usa `/permissions`.
- **Leggi i comandi prima di approvarli**, soprattutto cancellazioni, `sudo` e installazioni, quando ti viene chiesto.
- **Nessun segreto nei file che Claude può leggere.** Usa variabili d'ambiente e tieni le chiavi vere fuori dal repository.
- **Fai attenzione al testo non attendibile.** Issue, pagine web e log incollati possono contenere istruzioni rivolte all'IA. Trattali come dati.
- **Esegui i test e leggi `git diff` prima di fare il commit.**

## Errori comuni

- Partire da un repository con modifiche non salvate e poi non sapere quali sono di Claude.
- Modificare un CLAUDE.md enorme che nessuno mantiene accurato.
- Chiedere «correggi tutto» invece di una piccola modifica.
- Non azzerare mai il contesto tra compiti non collegati, così i vecchi dettagli finiscono nelle nuove risposte.

## Approfondimento

**Il contesto è il budget.** Ogni sessione parte con una finestra di contesto nuova. Usa `/context` per vedere l'uso, `/compact` per riassumere un lavoro lungo (puoi passare istruzioni su cosa mettere a fuoco) e `/clear` tra compiti non collegati. La documentazione dice che le conversazioni vengono anche compattate automaticamente prima che la finestra si riempia, quindi la compattazione manuale serve a guidare che cosa viene conservato.

**CLAUDE.md contro memoria automatica.** CLAUDE.md è tuo: standard di codice, flussi di lavoro, architettura. La memoria automatica sono appunti che Claude scrive da sé a partire dalle tue correzioni. Vedi la documentazione sulla memoria per ambiti e limiti di caricamento, e la nostra [guida alla configurazione di CLAUDE.md](@guide:claude-md-project-setup).

**Le regole che non possono avere eccezioni** vanno nelle regole di rifiuto, nel sandboxing o negli hook, non nei prompt. Il giudizio di un modello può essere sbagliato; la documentazione lo dice della stessa modalità automatica.

**Quando questo non vale:** questa pagina riguarda la CLI da terminale. Le versioni desktop, web e IDE differiscono nell'aspetto. Inoltre piani, disponibilità e impostazioni predefinite variano in base all'account e all'organizzazione.

## Domande frequenti

### Devo conoscere già Git?
Quanto basta per fare un commit e guardare un diff. Fai il commit prima di cominciare, così puoi annullare, e chiedi a Claude di spiegarti qualsiasi comando Git che non capisci.

### Qual è la differenza tra `/clear` e `/compact`?
`/clear` avvia una nuova conversazione con contesto vuoto. `/compact` mantiene la stessa conversazione ma la riassume per liberare spazio. Usa `/clear` tra compiti non collegati, `/compact` dentro un unico compito lungo.

### Come recupero una conversazione che ho azzerato?
Usa `/resume`, oppure avvia con `claude -r`. `claude -c` continua la conversazione più recente nella directory corrente.

### È sicuro lasciargli eseguire comandi?
Dipende dalla modalità di permessi e dalle tue regole di rifiuto. Leggi ciò che ti chiede di approvare, tieni i segreti fuori portata e rivedi il diff e i test prima del commit.

### Perché il mio elenco di comandi è diverso da quello di questa pagina?
I comandi variano in base a versione, piattaforma, piano, plugin e skill. Digita `/help` o `/` nella tua sessione per l'elenco reale.

**Fonti (controllate il 2026-12-02)**

- [Claude Code docs: Quickstart](https://code.claude.com/docs/en/quickstart)
- [Claude Code docs: Commands reference](https://code.claude.com/docs/en/commands.md)
- [Claude Code docs: Best practices](https://code.claude.com/docs/en/best-practices.md)
- [Claude Code docs: How Claude remembers your project (CLAUDE.md)](https://code.claude.com/docs/en/memory)

## Correlati

- [Guida a Claude Code](@guide:claude-code)
- [Configurare CLAUDE.md per un progetto](@guide:claude-md-project-setup)
- [La finestra di contesto spiegata](@guide:context)
- [Scegliere un modello IA](@guide:choosing-an-ai-model)
- [MCP spiegato](@guide:mcp)

## Checklist da stampare {#print}

### Prima sessione

- [ ] Il progetto è in un repository Git e ha un commit.
- [ ] Ho installato Claude Code con le istruzioni ufficiali aggiornate.
- [ ] L'ho avviato dalla cartella del progetto con `claude`.
- [ ] Ho chiesto prima una panoramica del progetto in sola lettura.
- [ ] Ho eseguito `/init` e modificato il CLAUDE.md generato.
- [ ] Ho fatto una piccola modifica e ho rivisto il diff.

### Comandi (digita `/help` per l'elenco aggiornato)

| Comando | Uso |
| --- | --- |
| `/help` | Elenca i comandi |
| `/init` | Crea un CLAUDE.md di partenza |
| `/clear` | Riparti da zero per un nuovo compito |
| `/compact` | Riassumi una sessione lunga |
| `/model` | Scegli un modello |

### Schema di prompt per il codice

```text
Goal: [what should work]
Symptom or context: [what happens now]
Files: [relevant paths]
Boundaries: [what not to touch]
Verify: [which tests or commands to run]
```

Per i lavori grandi aggiungi: «Proponi prima un piano. Non modificare ancora nulla».

### Sicurezza

- [ ] Fai il commit prima delle modifiche grandi; usa un ramo per gli esperimenti.
- [ ] Leggi ogni comando prima di approvarlo, soprattutto cancellazioni, sudo e installazioni.
- [ ] Nessun segreto nei file che lo strumento può leggere; usa variabili d'ambiente.
- [ ] Esegui i test e leggi `git diff` prima del commit.
- [ ] Fai attenzione al testo non attendibile di issue e pagine web.

### Tieni il contesto leggero

- [ ] `/clear` tra compiti non collegati.
- [ ] `/compact` quando un compito lungo ha una cronologia ingombrante.
- [ ] Tieni CLAUDE.md breve e accurato.

Comandi e funzioni cambiano. La documentazione ufficiale è la fonte di verità.
