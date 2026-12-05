---
id: ai-crawlers
title: Bloccare i crawler IA in robots.txt, restare nella ricerca
description: Quali bot IA addestrano e quali cercano, un robots.txt da copiare e un controllo in Python: la libreria standard cambia secondo la versione.
order: 201
category: workflows
tags: robots.txt|crawler IA|SEO
tagkeys: robots-txt|ai-crawlers|seo
flow: Scegli l'obiettivo>Cerca i nomi dei bot>Scrivi robots.txt>Esegui il controllo>Leggi i log del server
glance: Addestramento=GPTBot, ClaudeBot|Ricerca=OAI-SearchBot, Claude-SearchBot|Non è=una barriera di sicurezza
anchors: bloccare i crawler IA|robots.txt per i bot IA|bloccare GPTBot|cos'è llms.txt
sources: OpenAI: panoramica dei crawler|https://developers.openai.com/api/docs/bots;;Anthropic: scansione del web e come bloccarla|https://support.claude.com/en/articles/8896518-does-anthropic-crawl-data-from-the-web-and-how-can-site-owners-block-the-crawler;;Google: crawler comuni|https://developers.google.com/search/docs/crawling-indexing/google-common-crawlers;;Perplexity: crawler|https://docs.perplexity.ai/guides/bots;;RFC 9309: protocollo di esclusione dei robot|https://www.rfc-editor.org/rfc/rfc9309;;Python: urllib.robotparser|https://docs.python.org/3/library/urllib.robotparser.html;;Google: funzionalità IA e il tuo sito|https://developers.google.com/search/docs/appearance/ai-features;;La proposta llms.txt|https://llmstxt.org/
related: safety, mcp, tokens
level: Beginner
value: Un robots.txt che separa i bot di addestramento da quelli di ricerca, un matcher RFC 9309 eseguibile e la misura che Python 3.9.6 e 3.15.2 leggono lo stesso file in modo diverso.
format: mini-project
opening: question
date: 2026-12-07
publish_at: 2026-12-07T08:00
verified: 2026-12-05
code_test: run
approved: 2026-12-05 owner standing rule 2026-12-04: web articles publish when QA passes; translation reviewed by a separate AI agent (owner decision 2026-12-05 relayed by coordinating session: no native review)
---

Come tenere i tuoi testi fuori dai dati di addestramento dell'IA e continuare a essere citato quando qualcuno chiede a ChatGPT o Claude? Risposta breve: in `robots.txt`, **blocca i bot di addestramento** (`GPTBot`, `ClaudeBot`, il token `Google-Extended`) e **lascia stare i bot di ricerca** (`OAI-SearchBot`, `Claude-SearchBot`, `PerplexityBot`). Metti questo file nella radice del dominio:

```text
# Training crawlers: blocked
User-agent: GPTBot
User-agent: ClaudeBot
User-agent: Google-Extended
Disallow: /

# Everyone else, including AI search bots
User-agent: *
Disallow: /private/

Sitemap: https://example.com/sitemap.xml
```

Sostituisci `/private/` e l'indirizzo della sitemap con i tuoi. Se preferisci un modulo, usa il nostro [generatore di robots.txt e llms.txt](/it/apps/llms-txt-robots-generator/).

## Che cosa fa ciascun bot

La tabella riassume la documentazione di ogni azienda, letta il 5 dicembre 2026. Nomi e regole cambiano, quindi apri la fonte prima di modificare un file in produzione.

| Nome in robots.txt | Azienda | Scopo documentato | Nota |
| --- | --- | --- | --- |
| `GPTBot` | [OpenAI](https://developers.openai.com/api/docs/bots) | Contenuti che possono essere usati per l'addestramento | Si imposta indipendentemente dal bot di ricerca |
| `OAI-SearchBot` | OpenAI | Mostrare pagine nella ricerca di ChatGPT | Escludendolo esci dalle risposte di ricerca; i link di navigazione possono restare |
| `ChatGPT-User` | OpenAI | Recuperi richiesti da un utente | robots.txt "potrebbe non applicarsi" |
| `ClaudeBot` | [Anthropic](https://support.claude.com/en/articles/8896518-does-anthropic-crawl-data-from-the-web-and-how-can-site-owners-block-the-crawler) | Contenuti che possono contribuire all'addestramento | `Crawl-delay` è supportato |
| `Claude-SearchBot` | Anthropic | Migliorare i risultati di ricerca | Bloccarlo può ridurre la visibilità |
| `Claude-User` | Anthropic | Recuperare pagine per rispondere a un utente | Bloccarlo impedisce quel recupero |
| `Google-Extended` | [Google](https://developers.google.com/search/docs/crawling-indexing/google-common-crawlers) | Addestrare i futuri modelli Gemini e [grounding nei prodotti Gemini](https://developers.google.com/crawling/docs/google-extended); nessun effetto sulla Ricerca Google | Non ha uno user agent HTTP separato; bloccarlo può toglierti come fonte lì |
| `PerplexityBot` | [Perplexity](https://docs.perplexity.ai/guides/bots) | Risultati di ricerca di Perplexity | Dichiarato non usato per addestrare modelli di base |
| `Perplexity-User` | Perplexity | Recuperi richiesti da un utente | Dichiarato che in genere ignora robots.txt |

Le righe sui recuperi avviati dall'utente mostrano il limite: robots.txt non garantisce che nessuna macchina legga mai una pagina.

## Tre cose che robots.txt non può fare

- **Non è sicurezza.** La [RFC 9309](https://www.rfc-editor.org/rfc/rfc9309) dice che queste regole non sono una forma di autorizzazione all'accesso. Il materiale privato va dietro un login.
- **Non rimuove pagine da Google.** [Google](https://developers.google.com/search/docs/crawling-indexing/robots/intro) spiega che un URL bloccato può comunque essere indicizzato se altri lo linkano. Per questo usa `noindex` o una password.
- **Non recupera i dati già raccolti.** Anthropic descrive il blocco di `ClaudeBot` come un segnale per escludere il materiale **futuro** dai dataset di addestramento.

## La trappola dell'ordine delle regole

La RFC 9309 dice che vince la **regola corrispondente più lunga** e che, quando un `Allow` e un `Disallow` sono equivalenti, si dovrebbe usare `Allow`. Molti danno per scontato che vinca la prima riga.

Abbiamo passato uno stesso file a `urllib.robotparser` della [libreria standard di Python](https://docs.python.org/3/library/urllib.robotparser.html). Il file mette `Disallow: /private/` prima di `Allow: /private/press/`:

| Python | Un bot di ricerca può leggere `/private/press/a`? |
| --- | --- |
| 3.9.6 | No (vince la regola precedente) |
| 3.15.2 | Sì (corrispondenza più lunga) |

Abbiamo provato solo queste due versioni, su macOS. La lezione pratica: non fidarti di un verificatore finché non sai come confronta le regole. Per stare al sicuro con entrambe le letture, metti la riga `Allow` specifica **prima** del `Disallow` generico.

## Controlla il tuo file in cinque minuti

Lo script qui sotto usa solo la libreria standard. Sostituisci `ROBOTS` con il tuo file ed esegui `python3 check_robots.py`. La colonna `rfc` è un nostro breve matcher scritto in base alla RFC 9309 (basta per `*` e `$`). La colonna `stdlib` è ciò che risponde il tuo Python.

```python
import re
from urllib import robotparser

ROBOTS = """\
User-agent: GPTBot
Disallow: /

User-agent: OAI-SearchBot
User-agent: Claude-SearchBot
User-agent: *
Disallow: /private/
Allow: /private/press/
"""

def groups(text):
    out, agents, rules = [], [], []
    for line in text.splitlines():
        line = line.split("#")[0].strip()
        if ":" not in line:
            continue
        key, value = [x.strip() for x in line.split(":", 1)]
        key = key.lower()
        if key == "user-agent":
            if rules:
                out.append((agents, rules))
                agents, rules = [], []
            agents.append(value.lower())
        elif key in ("allow", "disallow"):
            rules.append((key, value))
    out.append((agents, rules))
    return out

def allowed(text, bot, path):
    g = groups(text)
    rules = [r for a, rs in g if bot.lower() in a for r in rs]
    if not any(bot.lower() in a for a, _ in g):
        rules = [r for a, rs in g if "*" in a for r in rs]
    best = (0, True)
    for kind, pattern in rules:
        if not pattern:
            continue
        regex = re.escape(pattern).replace(r"\*", ".*").replace(r"\$", "$")
        if re.match(regex, path):
            best = max(best, (len(pattern), kind == "allow"))
    return best[1]

def stdlib(text, bot, path):
    p = robotparser.RobotFileParser()
    p.parse(text.splitlines())
    return p.can_fetch(bot, "https://example.com" + path)

for bot in ["GPTBot", "OAI-SearchBot", "Claude-SearchBot", "ClaudeBot", "PerplexityBot"]:
    for path in ["/guide/", "/private/a", "/private/press/a"]:
        print(f"{bot:17} {path:17} rfc={allowed(ROBOTS, bot, path)!s:5} stdlib={stdlib(ROBOTS, bot, path)}")

```

Cosa osservare con il file di esempio (i tuoi valori dipendono dalle tue regole): `GPTBot` deve essere `False` per ogni percorso e `OAI-SearchBot` deve essere `True` per `/guide/`. Se le due colonne differiscono, il tuo file dipende da chi lo legge, quindi riordina le righe.

Un errore facile: quando un bot ha un proprio gruppo, usa **solo** quel gruppo e non aggiunge le regole di `*`. Nell'esempio `GPTBot` è bloccato ovunque, quindi non si perde nulla. Se crei un gruppo solo per aggiungere `Crawl-delay`, copiaci dentro le tue righe `Disallow`.

## Ti serve llms.txt?

[llms.txt](https://llmstxt.org/) è una **proposta** pubblicata a settembre 2024: un file Markdown, di solito nella radice del sito, con un titolo H1 obbligatorio e poi un riassunto ed elenchi di link facoltativi. Non blocca nulla.

Per la Ricerca Google, la [documentazione ufficiale](https://developers.google.com/search/docs/appearance/ai-features) dice che questi file non vengono usati e non aiutano né danneggiano il posizionamento. Consideralo un extra per gli strumenti che scelgono di leggerlo, non un trucco SEO.

## Approfondimento

Dopo la pubblicazione, apri `https://example.com/robots.txt` (con il tuo dominio) e verifica che il server restituisca il testo giusto. Secondo la RFC 9309 i crawler non dovrebbero usare una copia in cache per più di 24 ore, salvo che il file sia irraggiungibile, e OpenAI segnala che le modifiche sulla ricerca richiedono circa 24 ore.

Poi leggi i log del server. Una stringa user-agent si può falsificare, quindi se filtri sul firewall confronta l'indirizzo IP con gli elenchi pubblicati dall'azienda (OpenAI e Perplexity li pubblicano). Anthropic osserva che il blocco per IP potrebbe non preservare in modo affidabile la tua esclusione.

Letture correlate: [usare l'IA in sicurezza](@guide:safety), [cosa sono i token](@guide:tokens), [cos'è MCP](@guide:mcp), impostazioni sulla privacy dell'IA e [allucinazioni dell'IA](@guide:hallucination).

→ [Ti serve un agente IA? Un albero decisionale](@guide:agents)

## Domande frequenti

### Bloccare GPTBot mi fa perdere traffico da ChatGPT?

OpenAI documenta `GPTBot` e `OAI-SearchBot` come impostazioni indipendenti. Bloccare il primo e consentire il secondo è una configurazione valida.

### Bloccare Google-Extended danneggia il posizionamento su Google?

Google descrive `Google-Extended` come un token di controllo, separato da `Googlebot`, che serve la Ricerca. Non bloccare `Googlebot` se vuoi restare su Google.

### E se voglio bloccare tutti i bot IA?

La tabella copre solo OpenAI, Anthropic, Google e Perplexity. Aggiungi quei nomi a un gruppo con `Disallow: /`, più altri che trovi nei log; robots.txt non può garantire che ogni bot IA sia bloccato. Rinunci alle citazioni nella ricerca IA, e i recuperi avviati dagli utenti possono comunque avvenire.

### Ogni quanto devo rivedere il file?

Ogni pochi mesi. Le aziende possono aggiungere nomi di bot, e un nome che non hai elencato ricade nel gruppo `*`.
