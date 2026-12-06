---
id: agent-skills
title: Cosa sono le Agent Skills? Scrivi il tuo primo SKILL.md
seo_title: Cosa sono le Agent Skills? Il primo SKILL.md
description: Le Agent Skills sono cartelle di istruzioni che un agente IA carica solo se servono. Formato SKILL.md, bozza da correggere, controllo Python e test.
order: 243
category: agents-tools
tags: agent skills|SKILL.md|agenti IA
tagkeys: agent-skills|skill-md|ai-agents
flow: Individua un compito ripetuto>Scrivi la descrizione>Scrivi i passaggi>Controlla il file>Testa l'attivazione
glance: Una skill è=una cartella con SKILL.md|Obbligatori=name e description|Caricata=a stadi, solo quando serve
anchors: cosa sono le agent skills|come scrivere un SKILL.md|tutorial agent skills|Claude skills
sources: Agent Skills specification|https://agentskills.io/specification;;Agent Skills overview (open format)|https://agentskills.io/home;;Claude: Agent Skills overview|https://platform.claude.com/docs/en/agents-and-tools/agent-skills/overview;;Claude: skill authoring best practices|https://platform.claude.com/docs/en/agents-and-tools/agent-skills/best-practices;;Claude Code: skills|https://code.claude.com/docs/en/skills
related: claude-md-project-setup, claude-code, mcp, prompt-injection
level: Intermedio
value: Una correzione riga per riga di un SKILL.md debole, un controllo eseguibile del frontmatter con la sola libreria standard e una tabella di test su quando la skill deve attivarsi e quando no.
format: teardown
opening: definition-contrast
date: 2027-03-11
publish_at: 2027-03-11T08:00
verified: 2026-12-05
code_test: run
approved: 2026-12-05 owner standing rule 2026-12-04: web articles publish when QA passes; translation reviewed by a separate AI agent (owner decision 2026-12-05 relayed by coordinating session: no native review)
---

Un prompt dice a un modello cosa fare **questa volta**. Una agent skill è una procedura salvata che l'agente può richiamare **ogni volta che si presenta un compito corrispondente**. In concreto, una skill è una cartella con un file chiamato `SKILL.md`: in cima un nome breve e una descrizione, poi istruzioni in Markdown, più script e file di riferimento facoltativi. L'agente vede prima nome e descrizione e apre il resto solo quando il compito lo richiede.

Il formato è stato sviluppato da Anthropic e pubblicato come [standard aperto](https://agentskills.io/home) supportato da diversi prodotti basati su agenti. Il supporto delle singole funzioni varia, quindi controlla la documentazione del tuo strumento.

## Cosa c'è dentro una skill

La [specifica](https://agentskills.io/specification) richiede solo `SKILL.md`. Le altre cartelle sono convenzioni:

```text
weekly-report/
├── SKILL.md        obbligatorio: metadati e istruzioni
├── scripts/        facoltativo: codice che l'agente può eseguire
├── references/     facoltativo: documenti letti su richiesta
└── assets/         facoltativo: modelli e altri file
```

Il caricamento avviene a stadi, che la documentazione chiama "progressive disclosure" (rivelazione progressiva):

| Stadio | Cosa viene caricato | Quando |
| --- | --- | --- |
| Scoperta | `name` e `description` | All'avvio, per ogni skill |
| Attivazione | Il corpo di `SKILL.md` | Quando il compito corrisponde |
| Esecuzione | File e script richiamati | Solo quando servono |

Così la [finestra di contesto](@guide:context) resta libera finché una skill non diventa rilevante. La specifica consiglia di tenere il file principale sotto le 500 righe e di spostare i dettagli in file separati.

## Skill, file di progetto, server MCP o prompt?

| Ti serve | Usa |
| --- | --- |
| Una richiesta occasionale | Un normale [prompt scritto bene](@guide:prompts) |
| Fatti e regole validi in ogni sessione | Un file di progetto come [CLAUDE.md](@guide:claude-md-project-setup) |
| Una procedura a più passaggi usata di tanto in tanto | Una skill |
| Accesso a un sistema o a dati esterni | Uno strumento o un [server MCP](@guide:mcp) |
| Qualcosa che deve succedere ogni singola volta | Codice o un hook, non parole |

La [documentazione di Claude Code](https://code.claude.com/docs/en/skills) rende concreta la seconda riga: crea una skill quando continui a incollare in chat la stessa procedura, o quando una sezione di CLAUDE.md è passata da fatto a procedura. Una skill e un server MCP possono lavorare insieme: il server fornisce l'azione, la skill spiega come la usa il tuo team.

## Autopsia: una bozza debole

Questo è un esempio scritto per l'articolo, non il file di un progetto reale.

```markdown
---
name: Weekly_Report
description: Helps with reports.
---
# Weekly report
Follow references/format.md.
```

**`name: Weekly_Report`** rompe il formato. Un nome ha al massimo 64 caratteri, usa lettere minuscole, numeri e trattini, non inizia né finisce con un trattino, non ha trattini doppi e deve corrispondere al nome della cartella. La piattaforma di Claude [riserva anche le parole](https://platform.claude.com/docs/en/agents-and-tools/agent-skills/overview) "claude" e "anthropic".

**`description: Helps with reports.`** è valida ma inutile. Questa riga è ciò che l'agente confronta con la tua richiesta. Deve dire cosa fa la skill **e quando usarla**, con parole che le persone digiterebbero davvero. Può arrivare a 1024 caratteri. La [guida alla scrittura](https://platform.claude.com/docs/en/agents-and-tools/agent-skills/best-practices) di Anthropic dice di scriverla in terza persona.

**Il corpo** rimanda soltanto altrove, e nell'esempio il file richiamato non esiste. Chi legge il file non impara passaggi, limiti né forma dell'output.

## La versione corretta

```markdown
---
name: weekly-report
description: Turns raw task notes into a short weekly status report. Use when the user asks for a weekly report, status update or summary of finished work.
---
# Weekly report

## Steps
1. Read the notes the user gives. Ask for them if there are none.
2. Group items into Done, Blocked and Next.
3. For each blocked item, name what is needed and from whom.

## Rules
- Never invent progress, dates or numbers. Ask when a status is unclear.
- Keep it under 200 words.
- Show the draft. Do not send it anywhere.

## Output
Three headings (Done, Blocked, Next), each a bullet list.
```

Cosa è cambiato, e perché:

- La descrizione ora nomina il compito e le frasi che devono attivarla.
- I passaggi sono in ordine e dicono cosa fare quando manca l'input.
- Le regole fissano i limiti, compreso il divieto di inviare.
- L'output ha una forma che puoi controllare.

La guida chiede anche di presumere che il modello sia già capace. Non spiegare cos'è un report. Scrivi ciò che non può sapere: le tue intestazioni, i tuoi limiti, le tue eccezioni.

## Controlla il file con Python

Salva questo come `check_skill.py` ed esegui `python3 check_skill.py`. Usa solo la libreria standard. Legge campi `chiave: valore` su una sola riga, quindi è un controllo rapido e non un parser YAML. È anche più severo della specifica sulle lettere, accettando solo da a a z.

```python
import re

SAMPLE = """---
name: Weekly_Report
description: Helps with reports.
---
# Weekly report
Follow references/format.md.
"""

FIXED = """---
name: weekly-report
description: Turns raw task notes into a short weekly status report. Use when the user asks for a weekly report, status update or summary of finished work.
---
# Weekly report
1. Group the notes into Done, Blocked and Next.
2. Never invent progress. Ask when a status is unclear.
"""


def check(text, folder):
    m = re.match(r"---\n(.*?)\n---\n(.*)\Z", text, re.S)
    if not m:
        return ["frontmatter must start on line 1 and be closed by ---"]
    meta = dict(line.split(":", 1) for line in m[1].splitlines() if ":" in line)
    name = meta.get("name", "").strip()
    desc = meta.get("description", "").strip()
    problems = []
    if not (len(name) <= 64 and re.fullmatch(r"[a-z0-9]+(-[a-z0-9]+)*", name)):
        problems.append("name: 1-64 of a-z, 0-9, single hyphens inside")
    if name != folder:
        problems.append("name must match the folder name")
    if not 1 <= len(desc) <= 1024:
        problems.append("description: 1-1024 characters")
    if "use when" not in desc.lower():
        problems.append("hint: say when to use it ('Use when ...')")
    if len(m[2].splitlines()) >= 500:
        problems.append("hint: keep SKILL.md under 500 lines")
    return problems


for label, text in (("draft", SAMPLE), ("fixed", FIXED)):
    print(label, check(text, "weekly-report") or "OK")

assert len(check(SAMPLE, "weekly-report")) == 3
assert check(FIXED, "weekly-report") == []
assert check("name: x", "x")
```

Stampa:

```text
draft ['name: 1-64 of a-z, 0-9, single hyphens inside', 'name must match the folder name', "hint: say when to use it ('Use when ...')"]
fixed OK
```

Il test "Use when" è un nostro controllo di abitudine, non una regola del formato. Per un controllo più completo del formato, la specifica rimanda alla sua libreria di riferimento `skills-ref`.

## Dove metterla

In Claude Code le posizioni documentate sono `~/.claude/skills/<skill-name>/SKILL.md` per i tuoi progetti e `.claude/skills/<skill-name>/SKILL.md` dentro un repository, che puoi committare per condividerla. Puoi lasciare che l'agente scelga la skill o digitare `/skill-name`. Le posizioni possono cambiare e altri prodotti differiscono. La panoramica di Anthropic nota inoltre che le skill personalizzate non si sincronizzano tra claude.ai, l'API e Claude Code. Se lo strumento è nuovo per te, inizia dalla [guida a Claude Code per principianti](@guide:claude-code).

## Verifica che si attivi

Apri una sessione nuova, così la chat precedente non può aiutare, poi prova:

| Tu scrivi | La skill deve caricarsi? |
| --- | --- |
| "Write my weekly report from these notes" | Sì |
| "Summarize what I finished this week" | Sì |
| "Summarize this research paper" | No |
| "What is a status code?" | No |

Se non si carica, aggiungi alla descrizione le parole che hai usato davvero e conferma che il file sia in una posizione caricata, con il frontmatter alla riga 1. Se si carica troppo spesso, restringi la descrizione. In Claude Code, una skill con effetti collaterali può impostare `disable-model-invocation: true`, così solo tu puoi avviarla.

L'attivazione è metà del test. Confronta l'output con e senza la skill sugli stessi pochi input. Il metodo di [valutazione degli LLM per principianti](@guide:llm-eval) qui funziona.

## Sicurezza prima di installarne una

Una skill è istruzioni più, eventualmente, codice. Tratta l'installazione come l'installazione di software.

- Usa skill scritte da te o provenienti da una fonte di cui ti fidi.
- Leggi ogni file, script inclusi, cercando chiamate di rete o accessi a file che lo scopo non spiega.
- Diffida delle skill che scaricano contenuti dall'esterno, che possono trasportare [istruzioni iniettate](@guide:prompt-injection).
- Non mettere password o chiavi nei file della skill.
- Esamina con cura gli strumenti pre-approvati; il campo `allowed-tools` è segnato come sperimentale nella specifica. In Claude Code, una skill dentro un repository può usarlo per eseguire strumenti senza chiedertelo, quindi controlla prima di lavorare nel repository di qualcun altro.
- Cerca righe che iniziano con `!` seguito da un comando, o blocchi di codice aperti con tre backtick e `!`. Claude Code può eseguirli prima che il modello legga la skill.

Le abitudini di [revisione del codice scritto dall'IA](@guide:review-ai-code) valgono anche per gli script inclusi. Per un riferimento di una pagina sullo strumento, vedi il [foglietto di riferimento di Claude Code](@res:claude-code).

## Approfondimento

**Scrivi presto i casi di test.** Anthropic suggerisce di eseguire prima il compito senza skill, annotare dove fallisce, costruire qualche scenario di test e poi scrivere solo quanto basta per colmare quelle lacune.

**Tieni i riferimenti a un solo livello di profondità.** Collega i file di supporto direttamente da `SKILL.md`. Catene di file che puntano ad altri file potrebbero essere lette solo in parte.

**Usa script per i passaggi fragili.** Uno script testato si comporta ogni volta allo stesso modo, e solo il suo output deve entrare nel contesto. Di' chiaramente se l'agente deve eseguire uno script o solo leggerlo.

**Attenzione all'ambiente.** Uno script che funziona sul tuo portatile può fallire altrove. La panoramica dice che le skill sull'API di Claude non hanno accesso alla rete e non possono installare pacchetti durante l'esecuzione.

## Domande frequenti

### Devo saper programmare per scrivere una skill?

No. Una skill può essere un singolo file Markdown. Gli script sono facoltativi.

### Una skill è la stessa cosa di un agente?

No. L'[agente](@guide:agents) è ciò che pianifica e agisce. Una skill è conoscenza e passaggi che può caricare.

### Una skill verrà sempre seguita?

No. È una guida per un modello, e l'agente può non caricarla o non seguire ogni riga. Imponi i limiti rigidi con permessi o codice.

### La mia skill funzionerà in altri strumenti?

Il formato di base `SKILL.md` è condiviso, ma campi aggiuntivi, posizioni e strumenti disponibili differiscono. Testala in ogni prodotto che intendi usare.
