---
id: local-llm
title: Usare l'IA offline sul tuo computer con Ollama
description: Esegui un modello di IA offline con Ollama: installa, scarica un modello, disattiva il cloud, controlla la memoria e chiama l'API locale da Python.
order: 210
category: basics
tags: Ollama|principianti|IA offline
tagkeys: local-llm|beginners
flow: Installa Ollama>Scarica un modello>Disattiva il cloud>Disconnetti e prova>Chiama l'API locale
glance: Indirizzo locale=127.0.0.1:11434|Serve internet=per i download|Controlla la memoria=ollama ps
anchors: usare l'IA offline|LLM locale|Ollama|eseguire un modello IA sul computer
sources: Ollama quickstart|https://docs.ollama.com/quickstart;;Ollama FAQ|https://docs.ollama.com/faq;;Ollama CLI reference|https://docs.ollama.com/cli;;Ollama API: generate|https://docs.ollama.com/api/generate;;Ollama API: list models|https://docs.ollama.com/api/tags;;Ollama API: authentication|https://docs.ollama.com/api/authentication;;Ollama: context length|https://docs.ollama.com/context-length;;Ollama on GitHub|https://github.com/ollama/ollama
related: llm-explained, choosing-an-ai-model, ai-glossary, context, safety
level: Principiante
value: Un client Python con la sola libreria standard che rifiuta i modelli remoti e misura la velocità, più una stima della memoria e una prova di funzionamento offline.
format: mini-project
opening: direct-answer
date: 2027-01-28
publish_at: 2027-01-28T08:00
verified: 2026-12-05
code_test: run
approved: 2026-12-05 owner standing rule 2026-12-04: web articles publish when QA passes; translation reviewed by a separate AI agent (owner decision 2026-12-05 relayed by coordinating session: no native review)
---

Per usare un modello di IA offline, **installa Ollama, scarica un modello mentre sei online, disattiva le funzioni cloud e poi chatta con quel modello sul tuo computer**. Il download richiede internet. Eseguire un modello locale già scaricato non invia i tuoi prompt a Ollama, secondo le sue [FAQ](https://docs.ollama.com/faq). Il resto della pagina mostra i passaggi, come dimostrare che funziona offline e dove un modello locale ti deluderà.

L'idea di un modello ti è nuova? Leggi prima [cos'è un grande modello linguistico](@guide:llm-explained). Spiega perché un solo file sul disco può rispondere a delle domande.

## Quando un modello locale è la scelta giusta

Un modello locale è uno scambio. Guadagni il controllo su dove finisce il testo. Rinunci alla comodità e spesso alla qualità delle risposte.

| La tua situazione | Modello locale | Assistente ospitato |
| --- | --- | --- |
| Nessuna connessione affidabile | Funziona dopo la configurazione | Non funziona |
| Il testo deve restare sulla macchina | Adatto, se le funzioni cloud sono disattivate | Serve un accordo approvato |
| Ti servono le risposte migliori | Spesso più debole | Di solito la scelta migliore |
| Computer vecchio o piccolo | Può essere lento o non caricarsi | Funziona bene |
| Vuoi notizie aggiornate | Da solo non sa nulla di nuovo | Dipende dal prodotto |

Buoni primi lavori sono riscrivere un paragrafo, riassumere appunti brevi, abbozzare un messaggio di commit o spiegare un frammento di codice. Sono compiti in cui puoi controllare tu il risultato. Per un confronto più ampio, vedi [quale modello IA usare](@guide:choosing-an-ai-model).

## Installa Ollama e scarica un modello

1. Scarica l'app per macOS, Windows o Linux seguendo la [guida rapida](https://docs.ollama.com/quickstart). Il [repository GitHub](https://github.com/ollama/ollama) elenca anche i comandi di installazione da terminale. Leggi qualunque script di installazione prima di passarlo a una shell.
2. Apri l'app, oppure avviala dal terminale.
3. Scegli un modello nella libreria di Ollama. Parti da uno piccolo.
4. Scaricalo ed eseguilo. Sostituisci `MODEL_NAME` con il nome esatto della libreria.

```bash
ollama pull MODEL_NAME
ollama run MODEL_NAME
```

Digita `/bye` per uscire dalla chat. Questi comandi ti aiutano a gestire ciò che hai:

```bash
ollama ls
ollama ps
ollama stop MODEL_NAME
ollama rm MODEL_NAME
```

`ls` elenca i modelli installati. `ps` mostra i modelli caricati in memoria in questo momento. `stop` ne scarica uno dalla memoria e `rm` lo cancella dal disco. L'elenco completo è nel [riferimento della CLI](https://docs.ollama.com/cli).

Ogni modello ha la propria licenza. Il fatto che Ollama sia open source non decide cosa puoi fare con l'output di un modello. Leggi la licenza del modello prima di qualsiasi uso lavorativo.

## Ci starà nel tuo computer?

Una stima approssimativa richiede due numeri: quanti parametri ha il modello e quanti bit memorizzano ciascuno. I pesi occupano circa `parametri × bit ÷ 8` byte.

Come esempio, prendi 7 miliardi di parametri memorizzati a 4 bit ciascuno. Sono 7.000.000.000 × 4 ÷ 8, cioè circa 3,5 GB. A 8 bit lo stesso modello richiede circa 7 GB. È aritmetica, non una misura. L'uso reale è più alto, perché anche il programma in esecuzione e la conversazione richiedono memoria.

Usare meno bit si chiama quantizzazione. Riduce il file e può costare un po' di accuratezza. Confronta le risposte sui tuoi compiti prima di scegliere.

Dopo aver caricato un modello, esegui `ollama ps` e leggi la colonna del processore. Le FAQ la spiegano: tutto GPU significa che il modello sta interamente nella memoria grafica, tutto CPU che sta nella memoria di sistema, e una ripartizione significa entrambe. Un'esecuzione ripartita o solo CPU è di solito più lenta.

## Disattiva le funzioni cloud, poi dimostralo

Ollama può eseguire anche modelli cloud. Quelli non sono offline, e il tuo prompt lascia il computer. Per usare la modalità solo locale, le FAQ danno due opzioni. Imposta `OLLAMA_NO_CLOUD=1`, oppure metti questo in `~/.ollama/server.json`:

```json
{
  "disable_ollama_cloud": true
}
```

Se il file ha già delle impostazioni, aggiungi la chiave invece di sostituire il file. Poi riavvia Ollama. Perdi i modelli cloud e la ricerca web.

Impostare una variabile in un terminale non sempre raggiunge un'app avviata da un menu o come servizio. Segui le istruzioni delle FAQ per il tuo sistema operativo.

Ora verifica tu l'affermazione:

- Scarica il modello mentre sei online ed eseguilo una volta.
- Chiudi completamente Ollama, poi disattiva il Wi-Fi e stacca ogni cavo di rete.
- Avvia di nuovo Ollama ed esegui `ollama ls`. Il tuo modello dovrebbe essere elencato.
- Fai una domanda con `ollama run`. Una risposta significa che questa configurazione funziona senza rete.
- Riconnettiti solo dopo aver controllato ogni funzione che intendi usare.

Locale non significa segreto. Altri programmi sul computer, i backup e la cronologia della shell possono ancora contenere il tuo testo. Le abitudini descritte in [usare l'IA in sicurezza](@guide:safety) e la [checklist per l'uso sicuro dell'IA](@res:safety) valgono comunque.

## Chiama il modello locale da Python

Ollama offre un'API HTTP sulla tua macchina. Per impostazione predefinita si lega a `127.0.0.1`, porta `11434`. Lo script qui sotto usa solo la libreria standard. Elenca i modelli locali, salta le voci che puntano a un host remoto, fa una domanda e riporta la velocità.

Salvalo come `local_llm.py`.

```python
import json, sys, urllib.error, urllib.request

BASE = "http://127.0.0.1:11434"  # this computer only

def http(path, payload=None):
    data = None if payload is None else json.dumps(payload).encode()
    req = urllib.request.Request(BASE + path, data=data, headers={"Content-Type": "application/json"})
    # An empty ProxyHandler keeps the request away from any system proxy.
    opener = urllib.request.build_opener(urllib.request.ProxyHandler({}))
    with opener.open(req, timeout=600) as r:
        return json.load(r)

def local_models(call=http):
    """Installed models that run here: entries pointing at a remote host are skipped."""
    found = call("/api/tags").get("models", [])
    return [(m["name"], m.get("size", 0)) for m in found
            if not m.get("remote_host") and not m.get("remote_model")]

def ask(model, prompt, call=http):
    names = [name for name, _ in local_models(call)]
    if model not in names and model + ":latest" in names:
        model += ":latest"  # a name typed without a tag means ":latest"
    if model not in names:
        raise ValueError("not an installed local model: " + model)
    r = call("/api/generate", {"model": model, "prompt": prompt, "stream": False})
    seconds = r.get("eval_duration", 0) / 1e9  # the API reports nanoseconds
    speed = r.get("eval_count", 0) / seconds if seconds else 0.0
    return r.get("response", ""), speed

def fake(path, payload=None):
    """Made-up replies, so the logic can be tested with no Ollama and no network."""
    if path == "/api/tags":
        return {"models": [{"name": "demo:small", "size": 2_000_000_000},
                           {"name": "demo:remote", "size": 400, "remote_host": "https://example.com"}]}
    return {"response": "Hello from the fake model.", "eval_count": 50, "eval_duration": 2_000_000_000}

def selftest():
    assert local_models(fake) == [("demo:small", 2_000_000_000)]
    text, speed = ask("demo:small", "hi", fake)
    assert speed == 25.0 and text.startswith("Hello")
    try:
        ask("demo:remote", "hi", fake)
    except ValueError as e:
        print("blocked:", e)
    else:
        raise AssertionError("a remote model was accepted")
    print(f"fake run: {speed:.1f} tokens per second")
    print("self-test passed")

def main(argv):
    if not argv:
        return selftest()
    try:
        if argv[0] == "list":
            for name, size in local_models():
                print(f"{name}  {size / 1e9:.1f} GB on disk")
        elif argv[0] == "ask" and len(argv) == 3:
            text, speed = ask(argv[1], argv[2])
            print(text)
            print(f"\n[{speed:.1f} tokens per second]")
        else:
            sys.exit('usage: local_llm.py [list | ask MODEL "question"]')
    except urllib.error.HTTPError as e:
        sys.exit(f"Ollama answered with HTTP {e.code}. Check the model name.")
    except OSError:  # refused, reset or timed out
        sys.exit("No answer on 127.0.0.1:11434. Is Ollama installed and running?")
    except ValueError as e:
        sys.exit(str(e))

if __name__ == "__main__":
    main(sys.argv[1:])
```

Eseguilo prima senza argomenti. Questa modalità usa risposte inventate, quindi funziona senza Ollama e senza rete:

```bash
python3 local_llm.py
```

Questo è l'output della nostra esecuzione:

```text
blocked: not an installed local model: demo:remote
fake run: 25.0 tokens per second
self-test passed
```

Il 25 deriva dai numeri finti dello script. Non dice nulla del tuo hardware. Con Ollama in esecuzione, usa i comandi reali:

```bash
python3 local_llm.py list
python3 local_llm.py ask MODEL_NAME "Riscrivi in modo cortese: mandami subito il file."
```

La velocità è `eval_count` diviso per `eval_duration`. L'[API generate](https://docs.ollama.com/api/generate) riporta la durata in nanosecondi, quindi lo script divide per un miliardo. L'API trasmette in streaming per impostazione predefinita. Lo script imposta `stream` a false per ottenere un'unica risposta JSON. Il controllo sui remoti si basa sui campi `remote_host` e `remote_model` dell'[elenco dei modelli](https://docs.ollama.com/api/tags). È una rete di sicurezza, non un sostituto della modalità solo locale.

## Approfondimento

**Lunghezza del contesto.** È quanto testo il modello può considerare in una volta, contato in [token](@guide:tokens). La pagina di Ollama sulla [lunghezza del contesto](https://docs.ollama.com/context-length) dice che il valore predefinito dipende dalla memoria grafica disponibile e che una finestra più grande richiede più memoria. Se un documento lungo sembra ignorato, questa è una causa probabile. Controlla lì il valore predefinito attuale, perché può cambiare. La nostra guida ai [problemi della finestra di contesto](@guide:context) spiega i sintomi.

Puoi impostarla quando avvii il server:

```bash
OLLAMA_CONTEXT_LENGTH=8192 ollama serve
```

**Memoria dopo una risposta.** Le FAQ dicono che per impostazione predefinita un modello resta caricato per alcuni minuti. L'impostazione `keep_alive` cambia questo comportamento, e `ollama stop` lo scarica subito.

**Chi può raggiungere l'API.** La pagina sull'[autenticazione](https://docs.ollama.com/api/authentication) afferma che l'API locale non richiede autenticazione. L'indirizzo predefinito accetta solo connessioni dal tuo computer. Cambiare `OLLAMA_HOST` in `0.0.0.0` la espone alla tua rete. Non farlo se prima non hai messo davanti un controllo degli accessi.

**Spazio su disco.** I modelli sono grandi. Le FAQ elencano la cartella predefinita per ogni sistema e la variabile `OLLAMA_MODELS` per spostarla.

**Giudica la qualità con i tuoi casi.** Scrivi dieci input reali e com'è fatta una buona risposta. Eseguili su due modelli. La nostra guida su come [valutare un LLM](@guide:llm-eval) mostra come mantenere il confronto equo.

## Risoluzione dei problemi

- **Nessuna risposta sulla porta 11434.** Ollama non è in esecuzione. Apri l'app o esegui `ollama serve`.
- **Modello non trovato.** Esegui `ollama ls` e copia il nome esattamente, compresa la parte dopo i due punti.
- **Risposte molto lente.** Controlla `ollama ps`. Prova un modello più piccolo o un contesto più corto.
- **Il download fallisce dietro una rete aziendale.** Potrebbe servirti un proxy. Vedi le FAQ e chiedi prima al tuo reparto IT.
- **Risposte sicure ma sbagliate.** I modelli piccoli possono inventare fatti. Verifica tutto ciò che conta su una fonte primaria.

## Quando questo consiglio non vale

Questa pagina riguarda una persona su un computer. Un server condiviso da un team richiede autenticazione, log, aggiornamenti e un responsabile. Un ambiente di lavoro regolamentato può vietare software non approvato, anche se funziona offline. Abbiamo testato solo la modalità offline dello script. Per questa pagina non abbiamo fatto benchmark di modelli o hardware, quindi non facciamo affermazioni sulla velocità.

## Domande frequenti

### Serve internet per usare Ollama?

Ti serve per scaricare Ollama e i modelli. Dopo, i modelli locali girano sulla tua macchina. Fai la prova con la rete spenta, come mostrato sopra.

### Serve una scheda grafica?

No. Le FAQ descrivono modelli che girano interamente sulla CPU. Aspettati che sia più lento che su GPU.

### Servono un account o una chiave API?

Non per l'API locale. L'accesso serve per i modelli cloud e per alcune funzioni di pubblicazione o download.

### Un modello locale può leggere i miei file?

Non da solo. Un modello vede solo il testo che gli invii. Uno strumento o un agente che colleghi a esso può leggere file, quindi controlla i suoi permessi.

### Come lo aggiorno o lo rimuovo?

Le FAQ dicono che le app per macOS e Windows scaricano gli aggiornamenti automaticamente, e che gli utenti Linux rieseguono lo script di installazione. Cancella i modelli con `ollama rm`.
