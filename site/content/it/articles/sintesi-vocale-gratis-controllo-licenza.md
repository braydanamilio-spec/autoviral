---
id: text-to-speech
title: Sintesi vocale gratis: le opzioni e i controlli sulla licenza
seo_title: Sintesi vocale gratis: opzioni e licenze
description: Sintesi vocale gratis dal dispositivo, da un motore open source o da un servizio cloud, e cosa controllare nella licenza prima di pubblicare l'audio.
order: 236
category: workflows
tags: sintesi vocale|voce IA|licenze
tagkeys: text-to-speech|ai-voice|licensing
flow: Decidi l'uso>Scegli la strada>Leggi i termini>Prova un paragrafo>Tieni traccia
glance: Solo ascolto=voce del dispositivo|Pubblicazione=prima leggi la licenza|Gratis non significa=libero di riusare
anchors: sintesi vocale gratis|licenza della sintesi vocale|voce IA gratis per video|convertire testo in audio
sources: Apple: macOS Tahoe software license agreement|https://www.apple.com/legal/sla/docs/macOSTahoe.pdf;;ElevenLabs: can I publish the content I generate|https://elevenlabs.io/docs/help-center/legal/can-i-publish-the-content-i-generate-on-the-platform;;Google: Gemini API Additional Terms of Service|https://aistudio.google.com/docs/terms;;Piper: open-source speech engine|https://github.com/OHF-Voice/piper1-gpl;;Piper: voices and model cards|https://github.com/OHF-Voice/piper1-gpl/blob/main/docs/VOICES.md;;Piper: command-line guide|https://github.com/OHF-Voice/piper1-gpl/blob/main/docs/CLI.md;;MDN: SpeechSynthesis|https://developer.mozilla.org/en-US/docs/Web/API/SpeechSynthesis
related: transcribe-audio, audio-loudness, sharpen-photo, ai-for-youtube-creators, voice-clone-scams
level: Principiante
value: Separa l'ascolto dalla pubblicazione, confronta quattro strade gratuite in base alla possibilità di ottenere un file e riporta cosa dicono i termini ufficiali sul riuso della voce.
format: decision-tree
opening: question
date: 2027-03-08
publish_at: 2027-03-08T08:00
verified: 2026-12-05
approved: 2026-12-05 owner standing rule 2026-12-04: web articles publish when QA passes; translation reviewed by a separate AI agent (owner decision 2026-12-05 relayed by coordinating session: no native review)
---

Quale opzione di **sintesi vocale gratis** conviene usare? Dipende da una domanda: qualcun altro oltre a te ascolterà il risultato? Se vuoi solo che il testo ti venga letto, di solito basta la voce già presente sul telefono o sul computer. Se vuoi un file audio per un video, un corso, un negozio o un podcast, scegli lo strumento prima in base alla licenza e poi in base al suono.

"Gratis da usare" e "gratis da pubblicare" sono promesse diverse. Un pulsante che legge ad alta voce senza costi può comunque limitare cosa puoi fare con una registrazione. Questa guida accompagna la scelta e poi mostra cosa controllare. Riporta ciò che le pagine ufficiali dicevano alla data indicata sopra. Non è consulenza legale.

## Inizia da qui: a cosa serve l'audio?

Rispondi nell'ordine e fermati al primo caso che corrisponde.

1. **Voglio solo ascoltare il mio testo**, per rileggere, studiare o per accessibilità. Usa la funzione di lettura ad alta voce del dispositivo o le voci del browser. Non ti serve un file.
2. **Mi serve un file per un progetto privato.** Può andare un motore che gira sul tuo computer o un piano gratuito in cloud. Controlla comunque i termini, perché i piani possono cambiare.
3. **Lo pubblicherò, senza soldi in ballo.** Controlla se la condivisione è consentita e se devi citare il fornitore.
4. **Lo pubblicherò per un'attività o per contenuti monetizzati.** Ti servono termini che permettano chiaramente l'uso commerciale. Se non trovi quella frase, non darlo per scontato.
5. **Voglio che suoni come una particolare persona reale.** Fermati. Serve il permesso della persona, e le voci imitate si usano anche nelle frodi. Vedi [come funzionano le truffe con voce IA](@guide:voice-clone-scams).

## Quattro strade gratuite a confronto

| Strada | Ottieni un file? | Il testo lascia il dispositivo? | Licenza da leggere |
| --- | --- | --- | --- |
| Voce del sistema operativo | Dipende dal sistema | Dipende da sistema e voce | Il contratto di licenza del sistema |
| Funzione vocale del browser | Non tramite l'API web | Dipende dalla voce | Termini del browser e del sistema |
| Piper sul tuo computer | Sì, un file WAV | No, una volta installato e scaricato | Licenza del motore e scheda del modello di ogni voce |
| Piano gratuito di un servizio cloud | Di solito | Sì | I termini del servizio e le regole del piano |

### Voci del sistema operativo

Sono il modo più rapido per ascoltare. È nel riuso che si inciampa. La licenza di macOS Tahoe di Apple è un esempio chiaro. La sezione sulle voci consente le voci di sistema per i tuoi contenuti per uso personale e non commerciale. Dice anche che nessun altro uso è permesso, e nomina registrazione, pubblicazione e ridistribuzione in contesti a scopo di lucro, senza scopo di lucro, di condivisione pubblica o commerciali.

Quindi una registrazione dello schermo con una voce Mac che legge la descrizione del tuo prodotto non è qualcosa da pubblicare su quella base. Altri sistemi hanno contratti propri. Leggi quello del tuo dispositivo invece di applicare la regola di Apple.

### Voci del browser

Le pagine web possono far parlare il browser tramite l'interfaccia SpeechSynthesis. Il [riferimento MDN](https://developer.mozilla.org/en-US/docs/Web/API/SpeechSynthesis) documenta come parlare, mettere in pausa, riprendere, annullare ed elencare le voci. Non documenta alcun metodo che restituisca un file audio. Anche l'elenco delle voci varia tra dispositivi, quindi la stessa pagina può suonare diversa a due visitatori.

### Piper, in locale

[Piper](https://github.com/OHF-Voice/piper1-gpl) si descrive come un motore di sintesi vocale neurale veloce e locale, e il suo repository mostra una licenza GPL-3.0. L'elenco delle voci include molte lingue, tra cui il vietnamita. La riga importante è nella [pagina delle voci](https://github.com/OHF-Voice/piper1-gpl/blob/main/docs/VOICES.md): ogni voce ha un file MODEL_CARD con le informazioni di licenza, e alcune voci possono avere licenze restrittive. Il fatto che il motore sia open source non stabilisce cosa permetta una determinata voce.

Se hai dimestichezza con il terminale, il comando di installazione è `pip install piper-tts`. La [guida alla riga di comando](https://github.com/OHF-Voice/piper1-gpl/blob/main/docs/CLI.md) mostra questi due passaggi, che col tempo possono cambiare:

```sh
python3 -m piper_tts.download_voices en_US-lessac-medium
python3 -m piper_tts -m en_US-lessac-medium -f test.wav -- 'This is a test.'
```

La voce citata qui è solo l'esempio della documentazione. Leggi la sua scheda del modello prima di usare il risultato in pubblico. Un [ambiente virtuale Python](@guide:python-venv) tiene l'installazione separata dagli altri progetti.

### Servizi cloud

Spesso suonano più naturali, e i loro termini meritano la lettura più attenta. Due esempi mostrano quanto possano essere diverse le risposte.

ElevenLabs afferma nel suo [articolo di assistenza](https://elevenlabs.io/docs/help-center/legal/can-i-publish-the-content-i-generate-on-the-platform) che il piano gratuito non consente l'uso commerciale. Se pubblichi contenuti del piano gratuito devi citare l'azienda inserendo "elevenlabs.io" o "11.ai" nel titolo. Dice anche che i contenuti creati fuori da un abbonamento a pagamento non possono essere usati commercialmente, anche se ti abboni dopo. I piani a pagamento includono una licenza commerciale, ma non per i contenuti realizzati con servizi in beta, e valgono comunque altri termini.

I [termini dell'API Gemini](https://aistudio.google.com/docs/terms) di Google dicono che Google non rivendicherà la proprietà dei contenuti generati. Per i servizi non a pagamento dicono anche che Google usa i contenuti inviati e le risposte per fornire e migliorare i propri prodotti, e chiedono di non inviare informazioni sensibili, riservate o personali. Non rivendicare la proprietà non equivale a promettere che il tuo uso sia lecito.

## Cosa fa e non fa il nostro strumento

Non abbiamo un convertitore di sintesi vocale a sé stante. La cosa più vicina è lo [Script to Video Studio](/it/apps/script-to-video-studio/), un creatore di video con funzioni vocali:

- Puoi ascoltare in anteprima uno script con una voce integrata nel browser. Quella voce di anteprima **non** viene registrata nel video né salvata come file.
- Con la tua chiave API di Gemini o ElevenLabs può generare una voce IA, registrarla nel video e fartela scaricare come file WAV.
- Il testo dello script va allora dal tuo browser a quel fornitore, secondo i suoi termini e il tuo piano.
- In alternativa puoi caricare una tua registrazione vocale.

Lo strumento non ti dà alcun diritto aggiuntivo sulla voce. Decidono sempre i termini del fornitore. Tratta la chiave API come una password, come descritto in [come conservare le chiavi API](@guide:api-key-safety).

## Il controllo della licenza in cinque domande

Prima di pubblicare, trova una risposta scritta a ciascuna sulle pagine del fornitore.

- **Uso commerciale:** è consentito nel piano che stai davvero usando?
- **Attribuzione:** devi citare il fornitore, e dove esattamente?
- **Tempistica:** un aggiornamento successivo copre l'audio creato prima?
- **Origine della voce:** è una voce di catalogo, della community o clonata, e ha termini propri?
- **Il tuo testo:** hai il diritto di farlo leggere? Una licenza sulla voce non ti dà alcun diritto sull'articolo o sul libro di un altro.

Poi tieni una piccola traccia. Copia questo blocco in un file di testo accanto all'audio:

```text
File audio:
Strumento e piano:
Nome della voce:
Pagina dei termini (URL):
Data in cui l'ho letta:
Uso commerciale consentito? (cita la frase)
Attribuzione richiesta? (parole esatte)
Chi ha scritto il testo:
```

Se i termini cambiano in seguito, sai almeno su cosa ti sei basato e quando. Se un punto non è chiaro e ci sono soldi in gioco, chiedi al fornitore per iscritto o consulta un professionista qualificato. Per come questo sito gestisce le segnalazioni di copyright, vedi [copyright e rimozione](@page:dmca).

## Fai suonare bene la voce

Prova un paragrafo difficile prima di convertire tutto. Includi un nome, un numero, una data, un'abbreviazione e una parola straniera. Sono i punti da ascoltare con attenzione.

Quando qualcosa viene letto male, cambia il testo in ingresso invece di lottare con le impostazioni. Scrivi "per esempio" al posto di un'abbreviazione. Scrivi per esteso un simbolo. Spezza in due una frase lunga. Aggiungi un punto dove vuoi una pausa. Conserva lo script originale a parte, così i trucchi di grafia non finiscono nei sottotitoli o sulla pagina.

Ascolta l'intero file una volta dall'inizio alla fine. Una riga saltata o un marchio pronunciato male sfuggono facilmente se controlli solo l'apertura. Se il volume è molto più basso o più alto degli altri tuoi clip, segui la [guida alla normalizzazione del volume](@guide:audio-loudness).

## Avvisa gli ascoltatori quando conta

Una voce sintetica può essere scambiata per umana. Se gli ascoltatori potrebbero essere tratti in inganno, di' che la narrazione è generata al computer. Le piattaforme possono avere regole proprie di dichiarazione, quindi leggi quelle aggiornate dove carichi. I creatori trovano abitudini affini in [IA per YouTuber](@guide:ai-for-youtube-creators). Il percorso inverso, dall'audio alle parole, è trattato in [trascrivere gratis una registrazione](@guide:transcribe-audio).

## Approfondimento

**Tre livelli possono avere ciascuno i propri termini.** Il software che esegue il modello, il modello vocale e il servizio che lo ospita sono cose distinte. Con Piper si vede direttamente: una licenza sul repository e informazioni separate per ogni voce.

**Locale non significa automaticamente senza limiti.** Eseguire sul tuo computer mantiene privato il testo, cosa importante per contratti o lettere personali. Non cambia la licenza legata a una voce. Per abitudini più ampie, vedi la [checklist di riservatezza per l'IA](@guide:ai-privacy-checklist).

**Registrare l'uscita degli altoparlanti non cambia nulla.** Se i termini limitano l'uso di una voce, catturarla con un registratore dello schermo non elimina il limite.

**Archivia le prove.** Salva una copia della pagina dei termini così come l'hai letta. Un link da solo mostra soltanto la versione attuale.

## Domande frequenti

### Posso usare la sintesi vocale gratis in un video monetizzato?

Solo se i termini di quella voce e di quel piano consentono l'uso commerciale. ElevenLabs dice che il suo piano gratuito non lo consente. La licenza macOS di Apple limita le voci di sistema all'uso personale e non commerciale. Controlla il tuo strumento specifico.

### Come trasformo gratis un testo in un file audio?

Piper scrive file WAV sul tuo computer. Alcuni servizi cloud permettono di scaricare l'audio con un piano gratuito. L'interfaccia vocale del browser documentata da MDN riproduce il parlato ma non restituisce un file.

### Citare la fonte consente l'uso commerciale?

Non di per sé. Attribuzione e permesso commerciale sono condizioni separate. Secondo l'articolo di ElevenLabs, i contenuti del piano gratuito richiedono la citazione e comunque non possono essere usati commercialmente.

### Il mio testo è privato?

Dipende dalla strada. Un motore locale può funzionare senza inviare il testo altrove. Un servizio cloud riceve ciò che incolli, quindi lascia fuori tutto ciò che è sensibile.
