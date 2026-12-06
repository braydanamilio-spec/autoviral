---
id: transcribe-audio
title: Come trascrivere una registrazione in testo, gratis
seo_title: Come trascrivere una registrazione in testo, gratis
description: Trasforma una registrazione in testo gratis con Whisper nel browser, poi smonta la bozza grezza: errori, nomi, numeri, ripetizioni e paragrafi mancanti.
order: 226
category: workflows
tags: riconoscimento vocale|trascrizione|audio
tagkeys: speech-to-text|audio
flow: Registra>Trascrivi>Rileggi ascoltando>Correggi numeri e nomi>Dividi in paragrafi>Salva
glance: Costo=strumento gratuito nel browser|Caricamento=la registrazione resta sul tuo dispositivo|Obbligo=controllare la bozza con l'audio
anchors: trascrivere audio in testo gratis|trasformare una registrazione in testo|trascrizione gratis nel browser|memo vocale in testo
sources: Model card di OpenAI Whisper|https://github.com/openai/whisper/blob/main/model-card.md;;Repository di OpenAI Whisper|https://github.com/openai/whisper;;MDN: decodeAudioData|https://developer.mozilla.org/en-US/docs/Web/API/BaseAudioContext/decodeAudioData;;Guida di Documenti Google: digitazione vocale|https://support.google.com/docs/answer/4492226;;Supporto Microsoft: trascrivere le registrazioni|https://support.microsoft.com/en-us/office/transcribe-your-recordings-7fc2efec-245e-45f0-b053-2a97531ecf57
related: srt-subtitles, ai-meeting-notes, denoise-audio, audio-loudness
level: Principiante
value: Un'analisi pezzo per pezzo di una trascrizione grezza e uno script testato con la libreria standard che elenca numeri e frasi ripetute da controllare.
format: teardown
opening: direct-answer
date: 2027-02-18
publish_at: 2027-02-18T08:00
verified: 2026-12-05
code_test: run
approved: 2026-12-05 owner standing rule 2026-12-04: web articles publish when QA passes; translation reviewed by a separate AI agent (owner decision 2026-12-05 relayed by coordinating session: no native review)
---

Per trasformare gratis una registrazione in testo, apri [Da voce a testo](/it/apps/speech-to-text/), aggiungi il tuo file audio o video, scegli la lingua parlata, premi **Trascrivi**, poi copia il testo o scaricalo come `.txt`. Lo strumento esegue il modello Whisper di OpenAI nel tuo browser. I file del modello vengono scaricati, ma il tuo audio non viene caricato. Quello che ottieni è una bozza, e il lavoro utile è controllarla.

Se invece il tuo obiettivo è un file di sottotitoli, leggi [come creare sottotitoli SRT](@guide:srt-subtitles). Se l'obiettivo sono decisioni e azioni emerse da una chiamata, vedi i [verbali di riunione con l'IA](@guide:ai-meeting-notes). Questa pagina riguarda una cosa sola: un testo leggibile e affidabile.

## Fai il primo passaggio

1. Apri [Da voce a testo](/it/apps/speech-to-text/).
2. Scegli un modello. Tiny è indicato a circa 44 MB e base a circa 80 MB. Base è il più preciso dei due, tiny è più veloce.
3. Controlla **Lingua parlata**. Il menu può essere già impostato sulla lingua della pagina o sulla tua ultima scelta. Cambialo nella lingua effettivamente parlata, oppure scegli il rilevamento automatico.
4. Aggiungi un file audio o video. Se un file non può essere letto, la pagina suggerisce MP3, WAV, M4A o MP4. Puoi anche premere **Registra con il microfono**.
5. Premi **Trascrivi**. La prima esecuzione scarica il modello e un file di runtime, quindi usa una connessione su cui sei disposto a consumare dati.
6. Quando compare il testo, copialo o scaricalo prima di andare via. Avviare una nuova esecuzione svuota la casella.

Il pulsante del microfono registra solo perché lo strumento possa trascrivere. La pagina non offre un pulsante per salvare quell'audio, quindi usa prima un registratore se devi conservarlo. Il nostro [registratore dello schermo](/it/apps/screen-recorder/) ha una modalità solo microfono con pulsante di download.

Il browser deve leggere e decodificare [il file completo](https://developer.mozilla.org/en-US/docs/Web/API/BaseAudioContext/decodeAudioData) prima che inizi la trascrizione. Una registrazione molto lunga richiede quindi molta memoria. Dividila in parti se la pagina fatica, e prova un minuto prima di impegnarti con un'ora.

## Analisi di una trascrizione grezza

Ecco un esempio inventato del tipo di bozza che potresti ottenere. È scritto per questa guida, non è l'output di un test:

```text
allora la riunione si sposta alle 14:30 di venerdì ci servono 25 sedie grazie per la visione
grazie per la visione il budget è ora ancora approvato chiedi a lan prima del 12
```

Smontala un pezzo alla volta.

**La forma a blocco.** Lo strumento mostra la trascrizione come un unico pezzo di testo. Non aggiunge titoli né nomi dei parlanti. Punteggiatura e maiuscole vengono dal modello e possono essere irregolari. I paragrafi sono compito tuo.

**Orari e quantità.** "14:30" e "25" sembrano precisi, e per questo è facile fidarsi. Riascolta quei momenti. Una cifra sbagliata si legge con la stessa scorrevolezza di una giusta.

**La frase fuori posto.** "Grazie per la visione" non c'entra con una riunione. La [model card di Whisper](https://github.com/openai/whisper/blob/main/model-card.md) dice che l'output può includere testo che non è stato effettivamente pronunciato, e che può comparire testo ripetuto. Ascolta quel punto. Se nessuno l'ha detto, cancella entrambe le copie.

**Il significato ribaltato.** "Il budget è ora ancora approvato" è strano. Probabilmente chi parlava ha detto "non ancora approvato". Una parolina inverte la decisione, quindi controlla a orecchio ogni negazione.

**I nomi.** Un modello può solo indovinare come si scrive il nome di una persona o di un prodotto. Tieni accanto un elenco delle grafie corrette e cerca ciascuna.

**Chi parla.** Nulla indica chi ha detto "chiedi a Lan". La stessa model card dice che la classificazione dei parlanti e la diarizzazione non sono state valutate in modo solido. Aggiungi i nomi tu, e solo dove sei sicuro.

## Confronta le strade gratuite

| Strada | Accetta un file? | Dove va l'audio | Buono a sapersi |
| --- | --- | --- | --- |
| [Da voce a testo](/it/apps/speech-to-text/) | Sì, audio o video | Elaborato sul tuo dispositivo | Due modelli piccoli; nessuna etichetta dei parlanti |
| [Digitazione vocale di Documenti Google](https://support.google.com/docs/answer/4492226) | La pagina di aiuto descrive solo il parlato dal vivo al microfono | Controlla le condizioni di Google | Richiede Chrome, Edge o Safari |
| [Trascrizione in Word](https://support.microsoft.com/en-us/office/transcribe-your-recordings-7fc2efec-245e-45f0-b053-2a97531ecf57) | Sì: WAV, MP4, M4A, MP3 | Salvato sul tuo OneDrive | Richiede un abbonamento Microsoft 365, quindi è gratis solo se ce l'hai già |

Word separa i parlanti come "Speaker 1", "Speaker 2" e così via (etichetta in inglese), e la sua pagina indica un limite mensile per l'audio caricato. I piani cambiano, quindi leggi la pagina collegata prima di farci affidamento. Riprodurre un file dagli altoparlanti in una casella di digitazione vocale si può tentare, ma aggiunge il rumore della stanza e non lo consigliamo.

## Migliora l'audio prima di rieseguire

Quando una bozza è scadente, correggerla parola per parola può essere più lento che sistemare l'input.

- Rimuovi fruscio o ronzio costante con il metodo in [rimuovere il rumore di fondo](@guide:denoise-audio), poi confronta a orecchio.
- Alza una registrazione molto bassa con i passaggi per il [volume audio](@guide:audio-loudness).
- Prova il modello base se hai usato tiny.
- Imposta a mano la lingua parlata se il rilevamento automatico ha scelto male.
- Se una persona siede lontana dal microfono, aspettati più errori nelle sue battute e controllale per prime.

Il [repository di Whisper](https://github.com/openai/whisper) segnala che le prestazioni variano molto da una lingua all'altra. Un buon risultato su una registrazione ti dice poco su un'altra.

## Elenca cosa controllare con Python

Questo script usa solo la libreria standard e non richiede rete. Raggruppa le frasi in paragrafi, elenca i numeri da verificare e segnala le frasi che compaiono più di una volta. Dipende dalla punteggiatura di fine frase, quindi aggiungi prima i punti se la tua bozza non ne ha.

```python
import re
from collections import Counter

def sentences(text):
    parts = re.split(r"(?<=[.!?…])\s+", " ".join(text.split()))
    return [p for p in parts if p]

def paragraphs(text, per=3):
    s = sentences(text)
    return [" ".join(s[i:i + per]) for i in range(0, len(s), per)]

def numbers(text):
    return re.findall(r"\d+(?:[.,:/]\d+)*%?", text)

def repeats(text):
    keys = [s.casefold().strip(" .!?…") for s in sentences(text)]
    return [(k, n) for k, n in Counter(keys).items() if n > 1]

SAMPLE = """So the meeting moves to 14:30 on Friday. We need 25 chairs.
Thank you for watching. Thank you for watching.
The budget is not approved yet. Ask Lan before the 12th."""

for block in paragraphs(SAMPLE):
    print("-", block)
print("check numbers:", numbers(SAMPLE))
print("repeated:", repeats(SAMPLE))

assert numbers(SAMPLE) == ["14:30", "25", "12"]
assert repeats(SAMPLE) == [("thank you for watching", 2)]
assert len(paragraphs(SAMPLE)) == 2
assert " ".join(paragraphs(SAMPLE)) == " ".join(SAMPLE.split())
```

Salvalo come `review.py` ed esegui `python3 review.py`. Quando abbiamo eseguito questo blocco, ha stampato:

```text
- So the meeting moves to 14:30 on Friday. We need 25 chairs. Thank you for watching.
- Thank you for watching. The budget is not approved yet. Ask Lan before the 12th.
check numbers: ['14:30', '25', '12']
repeated: [('thank you for watching', 2)]
```

Per la tua trascrizione, sostituisci `SAMPLE` con `open("transcript.txt", encoding="utf-8").read()` ed elimina le righe `assert`. Lo script indica solo i punti da controllare. Non può sapere cosa è stato detto, e i numeri scritti in lettere non vengono elencati.

## Rifinisci e conserva

Leggi tutto il testo una volta con l'audio in riproduzione. Segna ciò che non riesci a capire come "[non chiaro 12:40]" invece di tirare a indovinare. Conserva la registrazione originale finché il testo non è stato accettato.

Su un computer condiviso, tieni presente che questo sito salva anche i primi 80 caratteri di un risultato nell'archiviazione locale del browser, per mostrare cosa hai fatto per ultimo. Cancella i dati del sito se è un problema.

Pensa alle persone nella registrazione. Chiedi il permesso prima di registrarle o trascriverle. Se pensi di incollare il testo in un chatbot per riordinarlo, passa in rassegna la [checklist per l'uso sicuro dell'IA](@res:safety) e la [guida alle impostazioni di privacy dell'IA](@guide:ai-privacy-checklist). Chiedigli di lasciare invariati nomi e numeri, poi confronta con la tua bozza usando la [checklist di verifica dei fatti](@res:hallucination). La nostra [informativa sulla privacy](@page:privacy) spiega come questo sito gestisce i dati.

## Approfondimento

**Cosa succede all'audio.** Lo strumento decodifica a 16 kHz nel browser. Per un file con due o più canali fa la media dei primi due. Poi trascrive in finestre di 30 secondi con una sovrapposizione (stride) di 5 secondi, in un worker in background. Chi parla su un terzo canale resterebbe escluso.

**Cosa c'è in ogni download.** Il file `.txt` prende ciò che sta nella casella della trascrizione, comprese le tue correzioni. I pulsanti `.srt` e `.vtt` si basano sui segmenti riconosciuti, quindi le modifiche fatte nella casella non vi arrivano.

**Trascrivere, non tradurre.** Lo strumento è impostato sulla trascrizione. Scegliere una lingua diversa da quella parlata non è un modo affidabile per tradurre.

## Domande frequenti

### La mia registrazione viene caricata?

No. Vengono scaricati i file del modello e di runtime, e l'audio è elaborato sul tuo dispositivo.

### Può distinguere i parlanti?

No. Lo strumento restituisce testo senza etichette dei parlanti. Aggiungile mentre ascolti.

### Posso usare un file video?

Sì. Il selettore di file accetta audio e video. Se un determinato file venga decodificato dipende dal tuo browser.

### Quanto è preciso?

Non diamo cifre. Dipende dalla registrazione, dalla lingua, dalle voci e dal modello. Prova un breve estratto e conta tu gli errori.
