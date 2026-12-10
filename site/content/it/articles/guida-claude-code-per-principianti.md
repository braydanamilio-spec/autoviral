---
id: claude-code
title: Claude Code: mini-progetto per la prima sessione
description: Un mini-progetto di 45 minuti per installare Claude Code, fargli spiegare un progetto e rivedere una piccola modifica testata, con permessi e rimedi.
date: 2026-11-24
order: 7
resource: claude-code
related: agents, context, prompts
seo_title: Claude Code: mini-progetto per la prima sessione
value: Un percorso di installazione verificato, un modello di CLAUDE.md e regole di permesso allow/deny con il loro ordine di precedenza.
verified: 2026-12-06
updated: 2026-12-10
sources: Claude Code quickstart|https://code.claude.com/docs/en/quickstart;;How Claude remembers your project (CLAUDE.md)|https://code.claude.com/docs/en/memory;;Configure permissions|https://code.claude.com/docs/en/permissions;;Claude Code commands reference|https://code.claude.com/docs/en/commands
format: mini-project
opening: generic-you-situation
---

Hai un terminale aperto e una cartella di codice che capisci solo a metà. Hai sentito dire che un assistente di programmazione può leggere il progetto, modificare i file ed eseguire i test al posto tuo, e vorresti provarlo senza mettere a rischio il tuo lavoro. Questo mini-progetto nasce per quel momento. In circa 45 minuti installerai Claude Code, gli farai spiegare un progetto, aggiungerai una piccola modifica testata e ne rivedrai tu stesso il risultato. Funzioni e comandi cambiano spesso: considera la documentazione ufficiale la fonte di verità e questa pagina una mappa.

**Che cosa costruirai:** una piccola modifica testata in un repository Git usa e getta, più un breve CLAUDE.md e due regole di permesso.

**Tempo:** da 30 a 60 minuti. **Che cosa ti serve:** un terminale (macOS, Linux oppure Windows con una configurazione supportata), Git e un account che includa Claude Code. Secondo la [guida rapida](https://code.claude.com/docs/en/quickstart) significa un abbonamento Claude (Pro, Max, Ultra, Team o Enterprise), un account Claude Console o un provider cloud supportato. Piani e limiti cambiano, quindi controlla la pagina aggiornata.

## Il lavoro, traguardo per traguardo

### Traguardo 0: prepara un terreno sicuro (5 minuti)

Scegli un progetto che puoi permetterti di rovinare: la copia di un progetto personale, oppure una cartella nuova con una funzione e un test. Mettilo sotto Git e fai un commit, così ogni modifica sarà facile da rivedere e da annullare.

```
git status          # deve dire: nothing to commit, working tree clean
git switch -c prova-claude
```

**Risultato atteso:** un albero di lavoro pulito su un nuovo ramo. Se `git status` mostra modifiche, fai prima un commit o uno stash.

### Traguardo 1: installa e avvia (10 minuti)

Al 2026-12-06 la [guida rapida](https://code.claude.com/docs/en/quickstart) indica come consigliato un installer nativo per macOS, Linux e WSL (`curl -fsSL https://claude.ai/install.sh | bash`), più varianti per Homebrew, WinGet e Windows. I comandi cambiano, quindi confermali su quella pagina prima di copiarli. Attenzione: `curl | bash` esegue uno script remoto, quindi leggilo prima se la tua policy lo richiede.

```
claude --version
cd percorso/del-tuo-progetto
claude
```

**Risultato atteso:** compare un numero di versione; al primo avvio vieni guidato nell'accesso, poi appare un prompt dove scrivi le richieste in italiano normale.

### Traguardo 2: giro in sola lettura (5 minuti)

Chiedi: "Dammi una panoramica di questo progetto: che cosa fa, come è organizzato e come si avvia." Stai verificando se capisce la tua base di codice e impari come legge i file. Su disco non deve cambiare nulla.

**Risultato atteso:** un riassunto in parole semplici. Con `git status` controlla che l'albero sia ancora pulito.

### Traguardo 3: crea il CLAUDE.md (5 minuti)

Esegui `/init`. Analizza il progetto e scrive un file **CLAUDE.md** con i comandi di build e di test, le convenzioni e le cartelle importanti. Aprilo e taglia tutto ciò che è sbagliato o vago. La [documentazione sulla memoria](https://code.claude.com/docs/en/memory) di Anthropic spiega che il file è trattato come contesto, non come un vincolo, e suggerisce di tenerlo sotto le 200 righe circa. Un modello di partenza (segnaposto tra parentesi quadre):

```markdown
# Appunti di progetto
## Comandi
- Test: [il tuo comando di test]
- Lint: [il tuo comando di lint]
## Regole
- Non modificare mai [cartella generata]/
- Chiedi prima di aggiungere dipendenze
```

**Risultato atteso:** un CLAUDE.md breve nella radice del progetto, con un comando che esegue davvero i tuoi test.

### Traguardo 4: una piccola modifica, con un piano (10 minuti)

Scegli qualcosa di poco rischioso: "Aggiungi un test unitario per la funzione che analizza le date." Comincia chiedendo un piano: "Proponi un piano con i file che cambieresti. Per ora non modificare nulla." Il tuo terminale può offrire una modalità piano, in cui Claude propone e aspetta la tua approvazione; con `Shift+Tab` si passa da una modalità di permessi all'altra, secondo la guida rapida. Poi approva.

Un buon prompt ha quattro parti: l'obiettivo e il sintomo ("Il login fallisce con un errore 500 quando l'email contiene il segno più"), come verificare ("Esegui i test in `tests/auth`"), i limiti ("Tocca solo i file in `src/billing`") e i nomi dei file rilevanti. Approfondisci nella [guida ai prompt](@guide:prompts).

Davanti a ogni richiesta di permesso, leggila. Puoi approvare una volta sola, approvare per la sessione oppure rifiutare e spiegare che cosa vuoi. Fai la massima attenzione ai comandi che cancellano, installano pacchetti, cambiano impostazioni di sistema o usano la rete.

**Risultato atteso:** un piano che hai capito, poi una piccola differenza che tocca solo i file previsti.

### Traguardo 5: verifica tu (5 minuti)

```
git diff
[il tuo comando di test]
```

Leggi la differenza. Esegui tu i test invece di credere a "i test passano". Chiedi a Claude di spiegarti ciò che non capisci; se sbaglia, di' con precisione che cosa non va.

**Risultato atteso:** i test passano nel tuo terminale e sai spiegare ogni riga modificata. A quel punto fai `git commit` sul ramo di prova.

### Traguardo 6: fissa due regole (5 minuti)

La [documentazione sui permessi](https://code.claude.com/docs/en/permissions) descrive regole allow, ask e deny, valutate nell'ordine deny, ask, allow: un deny vince sempre. Un esempio basato sulla sintassi della documentazione stessa (posizione del file e chiavi possono cambiare, quindi controlla):

```json
{
  "permissions": {
    "allow": ["Bash(npm run *)", "Bash(git commit *)"],
    "deny": ["Bash(git push *)", "Read(./.env)"]
  }
}
```

Metti l'`*` dopo il sottocomando: la documentazione avverte che `Bash(git * main)` corrisponde anche a opzioni di git che non volevi includere.

**Risultato atteso:** i comandi di routine smettono di chiedere conferma, mentre il push e la lettura di `.env` restano bloccati.

## Un esercizio con risposta verificabile: scova una correzione che supera solo gli esempi

Non hai ancora un progetto su cui provare? Usa questo. Una funzione che divide un importo (un numero intero) tra più persone perde il resto: 100 diviso 3 dà tre quote da 33. Salva `split_v1` in un file, fai il commit e poi chiedi a Claude Code:

```
split_v1 deve restituire una quota per persona, la somma delle quote deve essere uguale all'importo iniziale e le quote possono differire al massimo di 1.
Scrivi test per molti importi e molte dimensioni del gruppo, non uno per esempio. Modifica solo questo file.
```

Abbiamo eseguito il codice qui sotto. Tutte e tre le versioni sono scritte a mano, **non sono output di Claude**: l'originale, una "correzione" che rattoppa solo l'esempio e una corretta.

```python
def split_v1(total, people):            # originale, con bug
    return [round(total / people)] * people

def split_v2(total, people):            # finta correzione che supera solo l'esempio
    if (total, people) == (100, 3):
        return [34, 33, 33]
    return [round(total / people)] * people

def split_v3(total, people):            # correzione giusta
    share, rest = divmod(total, people)
    return [share + 1] * rest + [share] * (people - rest)

def correct(fn, total, people):
    out = fn(total, people)
    return len(out) == people and sum(out) == total and max(out) - min(out) <= 1

for name, fn in [("v1", split_v1), ("v2", split_v2), ("v3", split_v3)]:
    examples = correct(fn, 100, 4) and correct(fn, 100, 3)
    bad = sum(not correct(fn, t, n) for t in range(501) for n in range(1, 13))
    print(name, "| 2 esempi:", "superato" if examples else "fallito", "| casi errati:", bad, "/", 501 * 12)
```

```
v1 | 2 esempi: fallito | casi errati: 4452 / 6012
v2 | 2 esempi: superato | casi errati: 4451 / 6012
v3 | 2 esempi: superato | casi errati: 0 / 6012
```

La lezione sta nella riga `v2`: supera entrambi gli esempi eppure sbaglia su moltissimi input. Se dai solo esempi e poi chiedi se i test passano, non puoi distinguere `v2` da `v3`. Dichiara le **proprietà** (il totale resta invariato, le quote differiscono al massimo di 1), incolla la funzione scritta da Claude al posto di `split_v3` ed eseguila tu.

## Non ha funzionato: rimedi rapidi

- **`claude` non viene trovato dopo l'installazione.** Apri un nuovo terminale così il percorso si aggiorna, poi ripeti `claude --version` e confronta con la guida rapida.
- **Modifica più file di quelli richiesti.** Rifiuta, ripeti il limite ("tocca solo `src/billing`") e chiedi prima un piano.
- **Dice che i test passano, ma da te falliscono.** Fidati del tuo terminale. Incolla l'errore e chiedi una correzione.
- **Le risposte vanno alla deriva in una sessione lunga.** Usa `/clear` per un nuovo compito o `/compact` per riassumerne uno lungo, secondo le buone abitudini sulla [finestra di contesto](@guide:context).
- **Le richieste non finiscono mai.** Resisti alla tentazione di una regola larga come `Bash(git *)`: autorizza ogni sottocomando di git.

## Approfondimento: memoria, costi e limiti

Claude Code lavora dentro una finestra di contesto che le sessioni lunghe riempiono con il contenuto dei file e l'output dei comandi, e l'uso viene conteggiato in [token](@guide:tokens) sul tuo piano o sulla fattura delle API. Tieni il CLAUDE.md conciso, perché viene caricato spesso; i sistemi dietro questi strumenti si appoggiano al [prompt caching](@guide:caching) per rendere sostenibile il contesto ripetuto. Secondo la documentazione ogni sessione parte con una finestra di contesto nuova, quindi le regole durevoli vanno nel CLAUDE.md, non nella chat. Claude Code è un [agente di IA](@guide:agents) specializzato nel software; per un'introduzione completa al CLAUDE.md vedi [configurare un progetto con CLAUDE.md](@guide:claude-md-project-setup), e per collegare strumenti esterni c'è la [guida a MCP](@guide:mcp).

**Abitudini di sicurezza:** non lasciare segreti nei file che lo strumento può leggere; usa variabili d'ambiente ed elenchi di esclusione. Diffida dei contenuti non fidati, come issue o pagine web, che possono contenere testo pensato per dirottare lo strumento. Prova gli esperimenti rischiosi su un ramo.

**Quando questo non vale:** Se non usi il terminale, Claude Code esiste anche nell'app desktop, sul web e nelle integrazioni con gli IDE, dove i passaggi sono diversi. Se il tuo team usa impostazioni gestite, le regole dell'amministratore possono prevalere sulle tue. Tratta il suo lavoro come quello di un collega junior molto veloce: utile, spesso giusto, sempre da rivedere.

Scarica qui sotto la [scheda gratuita su Claude Code](@res:claude-code), così tieni l'essenziale accanto al terminale.

## Punti chiave

- Lavora su un ramo Git, parti in sola lettura, esegui `/init` e fai una sola piccola modifica.
- Chiedi un piano prima delle modifiche e leggi ogni richiesta di permesso.
- Verifica con il tuo `git diff` e con i test eseguiti da te.
- I deny vincono: evita regole allow troppo larghe solo per far tacere le richieste.
- Sessioni focalizzate: `/clear` tra un compito e l'altro, `/compact` per quelli lunghi.

**Fonti (controllate il 2026-12-06)**
- [Guida rapida di Claude Code](https://code.claude.com/docs/en/quickstart)
- [Come Claude ricorda il tuo progetto (CLAUDE.md)](https://code.claude.com/docs/en/memory)
- [Configurare i permessi](https://code.claude.com/docs/en/permissions)
- [Riferimento dei comandi di Claude Code](https://code.claude.com/docs/en/commands)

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
