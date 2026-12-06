---
id: denoise-audio
title: Come rimuovere il rumore di fondo da una registrazione, gratis
seo_title: Rimuovere il rumore di fondo da un audio, gratis
description: Elimina fruscio, ronzio e rumore ambientale gratis con Audacity o FFmpeg, misura cosa è cambiato e scopri quali rumori non si tolgono in modo pulito.
order: 217
category: workflows
tags: riduzione del rumore|audio|FFmpeg
tagkeys: noise-reduction|audio|ffmpeg
flow: Conserva l'originale>Dai un nome al rumore>Campionalo>Riduci con delicatezza>Ascolta>Esporta
glance: Costo=gratis|Strumenti=Audacity o FFmpeg|Attenzione=voce acquosa e vuota
anchors: rimuovere il rumore di fondo da un audio|riduzione del rumore gratis|ffmpeg afftdn|profilo del rumore Audacity
sources: Filtri FFmpeg: afftdn, arnndn, anlmdn, highpass|https://ffmpeg.org/ffmpeg-filters.html;;FFmpeg: streamcopy|https://ffmpeg.org/ffmpeg.html;;Manuale di Audacity: Noise Reduction|https://manual.audacityteam.org/man/noise_reduction.html;;MDN: vincolo noiseSuppression|https://developer.mozilla.org/en-US/docs/Web/API/MediaTrackConstraints/noiseSuppression
related: audio-loudness, srt-subtitles, sharpen-photo, ai-meeting-notes, free-ai-video-tools, compress-video
level: Principiante
value: Una tabella dei sintomi, un'esecuzione misurata di afftdn che mostra perché conta il livello di rumore di fondo impostato, e un misuratore del rumore di fondo con la sola libreria standard.
format: troubleshooting
opening: definition-contrast
date: 2027-02-08
publish_at: 2027-02-08T08:00
verified: 2026-12-05
code_test: run
approved: 2026-12-05 owner standing rule 2026-12-04: web articles publish when QA passes; translation reviewed by a separate AI agent (owner decision 2026-12-05 relayed by coordinating session: no native review)
---

La riduzione del rumore abbassa un suono indesiderato che sta **dietro** quello che vuoi; non è la stessa cosa che riparare una voce distorta, saturata o lontana dal microfono. Per togliere gratis un rumore costante: in Audacity seleziona un tratto che contenga solo rumore, acquisiscine il profilo e applica Noise Reduction a tutta la traccia; oppure usa il filtro `afftdn` di FFmpeg. Inizia con delicatezza, ascolta e conserva l'originale.

## Prima dai un nome al rumore

| Cosa senti | Tipo | Cosa provare | Risultato realistico |
| --- | --- | --- | --- |
| Fruscio o ventola costanti | Stabile, a banda larga | Noise Reduction di Audacity o `afftdn` | Spesso nettamente meglio |
| Rimbombo basso, colpi sulla scrivania tramite il supporto | Basse frequenze | Filtro passa-alto | Aiuta sul rimbombo sotto la voce |
| Ronzio di rete o fischio | Toni stretti | Prima un filtro notch | Dipende dalle armoniche |
| Traffico, folla, tastiera, clic | Variabile | Modifica a mano o registra di nuovo | Scarso con i metodi a profilo |
| Stanza che rimbomba | Riverbero | Avvicinati, ammorbidisci la stanza | La riduzione del rumore non è lo strumento adatto |
| Distorsione gracchiante | Saturazione (clipping) | Abbassa il livello d'ingresso e registra di nuovo | Non è un problema di rumore |

Il [manuale di Audacity](https://manual.audacityteam.org/man/noise_reduction.html) dice che il suo effetto non è adatto a clic, schiocchi o rumori irregolari come traffico o pubblico. Avverte anche che i risultati possono deludere quando il rumore è forte o variabile, o quando il parlato non è molto più forte del rumore.

## Strada 1: Audacity

Seguendo il manuale (per questa guida non abbiamo eseguito Audacity):

1. Apri una copia della registrazione.
2. Seleziona una parte con **solo rumore**, come una pausa prima di parlare. Il manuale chiede almeno 2048 campioni; più lunga è meglio.
3. Apri **Effect > Noise Removal and Repair > Noise Reduction** (etichette in inglese) e premi **Get Noise Profile**.
4. Seleziona l'audio da pulire e riapri l'effetto.
5. Regola, usa **Preview**, poi applica.
6. Esporta come nuovo file.

Il manuale elenca tre controlli: riduzione del rumore in dB, sensibilità e smussamento in frequenza. Consiglia i valori più bassi che diano un risultato accettabile. L'opzione **Residue** riproduce ciò che verrebbe tolto. Se ci senti delle parole, stai intaccando la voce.

## Strada 2: FFmpeg

Per una registrazione o un file video:

```bash
ffmpeg -i in.mp4 -c:v copy -af "highpass=f=80,afftdn=nr=12:nf=-40" -c:a aac -b:a 192k -ar 48000 out.mp4
```

`-c:v copy` lascia intatte le immagini, perché lo [stream copy](https://ffmpeg.org/ffmpeg.html) non le decodifica né le codifica. Per un file audio usa `ffmpeg -i in.wav -af "afftdn=nr=12:nf=-40" out.wav`.

La [documentazione dei filtri](https://ffmpeg.org/ffmpeg-filters.html) indica per `afftdn`:

- `nr`: quantità di riduzione in dB, predefinita 12, da 0,01 a 97.
- `nf`: rumore di fondo stimato, predefinito -50, da -80 a -20.
- `tn`: segue un rumore di fondo che cambia, disattivato per impostazione predefinita.
- `om`: modalità di uscita; `om=n` restituisce solo il rumore rimosso, utile come controllo d'ascolto.

Il filtro `highpass` elimina il contenuto sotto una frequenza di taglio. Il valore predefinito documentato è 3000 Hz, che rovinerebbe il parlato, quindi imposta sempre `f` tu stesso. Gli 80 Hz usati qui sono il nostro valore di partenza prudente; ascolta bene le voci profonde.

FFmpeg ha anche `anlmdn`, per il rumore a banda larga con il metodo non-local means, e `arnndn`, un riduttore di rumore per il parlato basato su rete neurale. `arnndn` richiede un file di modello che devi fornire tu; usane uno solo da una fonte di cui ti fidi. Non abbiamo provato nessuno dei due.

## Cosa è successo quando l'abbiamo eseguito

Abbiamo costruito con FFmpeg 8.1.2 un file sintetico: due secondi di solo rumore bianco, poi un tono a 300 Hz con lo stesso rumore. Il tono fa le veci di una voce; non è parlato. Salva questo come `n.sh` in una cartella vuota ed esegui `bash n.sh`.

```bash
ffmpeg -y -v error -f lavfi -i sine=frequency=300:sample_rate=48000:duration=8 -f lavfi -i anoisesrc=color=white:amplitude=0.02:seed=7:sample_rate=48000:duration=8 -filter_complex "[0]volume=0:enable='lt(t,2)'[s];[s][1]amix=inputs=2:normalize=0" -c:a pcm_s16le noisy.wav
rms() { ffmpeg -hide_banner -i "$1" -af "atrim=$2:$3,astats=measure_perchannel=none:measure_overall=RMS_level" -f null - 2>&1 | grep -o 'RMS level dB: .*' | awk '{print $4}'; }
for f in highpass=f=80 afftdn=nr=12 afftdn=nr=12:nf=-40 afftdn=nr=24:nf=-40; do
  ffmpeg -y -v error -i noisy.wav -af "$f" -c:a pcm_s16le out.wav
  echo "$f noise=$(rms out.wav 0.5 1.5) tone=$(rms out.wav 4 6)"
done
echo "before noise=$(rms noisy.wav 0.5 1.5) tone=$(rms noisy.wav 4 6)"
```

La nostra esecuzione ha stampato:

```text
highpass=f=80 noise=-38.767793 tone=-21.026134
afftdn=nr=12 noise=-39.819677 tone=-21.019050
afftdn=nr=12:nf=-40 noise=-47.397804 tone=-21.064975
afftdn=nr=24:nf=-40 noise=-50.580902 tone=-21.069955
before noise=-38.740530 tone=-21.002609
```

I valori sono livelli RMS in dBFS; più sono negativi, più è silenzioso.

| Impostazione | La parte di solo rumore si è abbassata di | La parte col tono è cambiata di |
| --- | --- | --- |
| Passa-alto a 80 Hz | quasi nulla | quasi nulla |
| `afftdn`, fondo predefinito | circa 1 dB | quasi nulla |
| `nf=-40`, `nr=12` | circa 9 dB | meno di 0,1 dB |
| `nf=-40`, `nr=24` | circa 12 dB | meno di 0,1 dB |

La lezione: con il fondo predefinito di -50 il filtro ha fatto pochissimo, perché il nostro rumore era vicino a -39. Dirgli dove sta il rumore di fondo ha contato più di ogni altra cosa. Inoltre, raddoppiare `nr` non ha raddoppiato il beneficio. Un tono puro è molto più facile da preservare di una voce, quindi questo non dice nulla su quanto suonerà naturale il parlato.

## Misura il tuo rumore di fondo

Questo script con la sola libreria standard trova il mezzo secondo più silenzioso e quello più forte di un file WAV a 16 bit e suggerisce un `nf` di partenza.

```python
import array, math, random, wave

def read_mono(path):
    with wave.open(path, "rb") as w:
        if w.getsampwidth() != 2:
            raise ValueError("need 16-bit PCM WAV")
        n, rate = w.getnchannels(), w.getframerate()
        data = array.array("h", w.readframes(w.getnframes()))  # little-endian host
    return [v / 32768 for v in data[::n]], rate   # first channel only

def db(block):
    power = sum(v * v for v in block) / len(block)
    return 10 * math.log10(power) if power else -120.0

def report(samples, rate, window=0.5):
    """Quietest and loudest window levels in dBFS."""
    size = int(rate * window)
    levels = sorted(db(samples[i:i + size])
                    for i in range(0, len(samples) - size + 1, size))
    if not levels:
        raise ValueError("recording shorter than one window")
    return levels[0], levels[-1]

def suggest_nf(floor):
    """Starting noise_floor for afftdn, kept inside its -80..-20 range."""
    return max(-80, min(-20, round(floor)))

if __name__ == "__main__":
    random.seed(1)
    rate = 8000
    hiss = [random.gauss(0, 0.01) for _ in range(rate * 4)]
    voice = [0.2 * math.sin(2 * math.pi * 300 * i / rate) if i >= rate * 2 else 0.0
             for i in range(rate * 4)]
    mix = [a + b for a, b in zip(hiss, voice)]
    floor, loud = report(mix, rate)
    print(f"floor {floor:.1f} dBFS, loudest {loud:.1f} dBFS, "
          f"gap {loud - floor:.1f} dB, try nf={suggest_nf(floor)}")

    assert abs(floor - (-40)) < 0.5
    assert abs(loud - (-17)) < 0.5
    assert suggest_nf(-100) == -80 and suggest_nf(-3) == -20
    assert db([0.0] * 10) == -120.0
```

Esegui `python3 floor.py`. Costruisce da sé il segnale di prova e ha stampato:

```text
floor -40.1 dBFS, loudest -17.0 dBFS, gap 23.2 dB, try nf=-40
```

Per la tua registrazione, convertila con `ffmpeg -i in.mp4 -vn -ac 1 -c:a pcm_s16le a.wav`, poi esegui:

```bash
python3 -c "from floor import *; f, l = report(*read_mono('a.wav')); print(f, l, suggest_nf(f))"
```

Presuppone che il file abbia almeno mezzo secondo senza parlato. Se non ce l'ha, il "fondo" è in realtà parlato a basso volume e il suggerimento è troppo alto. Un file con silenzio digitale riporterà un fondo irrealisticamente basso. Considera il numero una prima ipotesi.

## Ascolta con spirito critico

Usa le cuffie e confronta gli stessi dieci secondi prima e dopo. Segnali che hai esagerato:

- la voce suona acquosa o metallica;
- spariscono le code delle parole o le consonanti deboli;
- il fondo pompa su e giù tra una parola e l'altra;
- il silenzio è così morto che gli stacchi si notano.

Se senti questi difetti, riduci l'intensità. Un po' di fruscio costante di solito si ascolta meglio di una voce rovinata. È una nostra preferenza redazionale.

## Prevenire la prossima volta

Avvicina il microfono alla bocca, spegni le ventole dove è sicuro farlo, chiudi le finestre, aggiungi arredi morbidi e registra all'inizio qualche secondo di suono ambiente. Quando registri con un microfono nel nostro [Registratore schermo](/it/apps/screen-recorder/), lo strumento chiede al browser cancellazione dell'eco e soppressione del rumore. Sono richieste: [MDN](https://developer.mozilla.org/en-US/docs/Web/API/MediaTrackConstraints/noiseSuppression) dice che un semplice `true` è una preferenza e che il supporto è limitato. Non pulisce i file che hai già, e nessuno dei nostri strumenti nel browser lo fa.

## Dove sta la riduzione del rumore nell'ordine di lavoro

Prima pulisci il rumore, poi regola il livello, perché alzando il volume di una registrazione si alza anche il suo rumore. Vedi [normalizzare il volume](@guide:audio-loudness). Poi [crea i sottotitoli](@guide:srt-subtitles) e solo alla fine [comprimi il video](@guide:compress-video). Per le chiamate vedi [verbali con l'IA](@guide:ai-meeting-notes); per la cassetta degli attrezzi più ampia, gli [strumenti video IA gratuiti](@guide:free-ai-video-tools) e la [checklist del flusso di lavoro gratuito](@res:free-workflow). [Controlla un video prima di pubblicarlo](/it/apps/video-checker/) può misurare il volume percepito del risultato, ma non misura il rumore.

## Approfondimento

**Perché un campione di rumore aiuta.** I metodi a profilo stimano com'è fatto il rumore alle varie frequenze e poi abbassano le parti che gli somigliano. Quando voce e rumore condividono le frequenze, abbassare l'uno influisce sull'altra.

**Campionare dentro FFmpeg.** `afftdn` ha un comando `sample_noise` per avviare e fermare l'apprendimento di un profilo dall'ingresso; la documentazione lo mostra con `asendcmd`. Qui non l'abbiamo usato.

**Stereo.** Se ogni canale ha un rumore diverso, controlla entrambi. Lo script legge solo il primo.

## Domande frequenti

### Il rumore si può eliminare del tutto?

Di solito non senza danneggiare il suono che vuoi tenere. Punta a renderlo discreto.

### Devo ridurre il rumore prima di trascrivere?

Prova in entrambi i modi e confronta il testo. Non abbiamo misurato se aiuti.

### Posso togliere la musica dietro una voce?

Quella è separazione delle sorgenti, un compito diverso dai metodi descritti qui.

### Questo riduce la qualità del video?

Non con `-c:v copy`. L'audio viene ricodificato, quindi conserva l'originale.

### È sicuro caricare registrazioni su un pulitore online?

Controlla chi le elabora e cosa conserva, e ottieni il consenso delle persone registrate. Le due strade descritte sopra funzionano sul tuo computer.
