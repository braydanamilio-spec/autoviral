---
id: denoise-audio
title: Hintergrundgeräusche kostenlos aus einer Aufnahme entfernen
seo_title: Hintergrundgeräusche aus Aufnahme entfernen, gratis
description: Rauschen, Brummen und Raumgeräusche kostenlos mit Audacity oder FFmpeg entfernen, die Änderung messen und erfahren, was sich nicht sauber entfernen lässt.
order: 217
category: workflows
tags: Rauschunterdrückung|Audio|FFmpeg
tagkeys: noise-reduction|audio|ffmpeg
flow: Original behalten>Geräusch benennen>Probe nehmen>Sanft reduzieren>Anhören>Exportieren
glance: Kosten=kostenlos|Werkzeuge=Audacity oder FFmpeg|Achtung=wässrige, hohle Stimme
anchors: Hintergrundgeräusche aus Audio entfernen|kostenlose Rauschunterdrückung|ffmpeg afftdn|Audacity Rauschprofil
sources: FFmpeg-Filter: afftdn, arnndn, anlmdn, highpass|https://ffmpeg.org/ffmpeg-filters.html;;FFmpeg: Streamcopy|https://ffmpeg.org/ffmpeg.html;;Audacity-Handbuch: Noise Reduction|https://manual.audacityteam.org/man/noise_reduction.html;;MDN: Constraint noiseSuppression|https://developer.mozilla.org/en-US/docs/Web/API/MediaTrackConstraints/noiseSuppression
related: audio-loudness, srt-subtitles, sharpen-photo, ai-meeting-notes, free-ai-video-tools, compress-video
level: Einsteiger
value: Eine Symptomtabelle, ein gemessener afftdn-Durchlauf, der zeigt, warum die Einstellung des Grundrauschens zählt, und ein Messskript für das Grundrauschen nur mit Standardbibliothek.
format: troubleshooting
opening: definition-contrast
date: 2027-02-08
publish_at: 2027-02-08T09:00
verified: 2026-12-05
code_test: run
approved: 2026-12-05 owner standing rule 2026-12-04: web articles publish when QA passes; translation reviewed by a separate AI agent (owner decision 2026-12-05 relayed by coordinating session: no native review)
---

Rauschunterdrückung senkt ein unerwünschtes Geräusch, das **hinter** dem gewünschten liegt. Das ist nicht dasselbe wie eine verzerrte, übersteuerte oder weit vom Mikrofon entfernte Stimme zu reparieren. So entfernst du gleichmäßiges Rauschen kostenlos: Markiere in Audacity einen Abschnitt, der nur Rauschen enthält, nimm sein Profil auf und wende dann Noise Reduction auf die ganze Spur an; oder nutze den FFmpeg-Filter `afftdn`. Beginne sanft, höre hin und behalte das Original.

## Zuerst das Geräusch benennen

| Was du hörst | Art | Was du versuchst | Realistisches Ergebnis |
| --- | --- | --- | --- |
| Gleichmäßiges Zischen oder Lüfter | Konstant, breitbandig | Audacity Noise Reduction oder `afftdn` | Oft deutlich besser |
| Tiefes Rumpeln, Tischstöße über ein Stativ | Tiefe Frequenzen | Hochpassfilter | Hilft bei Rumpeln unterhalb der Stimme |
| Netzbrummen oder Pfeifen | Schmale Töne | Zuerst Kerbfilter | Hängt von den Obertönen ab |
| Verkehr, Menschenmenge, Tastatur, Klicks | Wechselnd | Von Hand schneiden oder neu aufnehmen | Mit Profilmethoden schlecht |
| Hallender Raum | Nachhall | Näher ran, Raum dämpfen | Rauschunterdrückung ist nicht das Werkzeug |
| Knisternde Verzerrung | Übersteuerung | Eingangspegel senken und neu aufnehmen | Kein Rauschproblem |

Laut [Audacity-Handbuch](https://manual.audacityteam.org/man/noise_reduction.html) eignet sich der Effekt nicht für Klicks, Knackser oder unregelmäßige Geräusche wie Verkehr oder Publikum. Es warnt außerdem, dass die Ergebnisse enttäuschen können, wenn das Rauschen laut oder schwankend ist oder die Sprache nicht viel lauter als das Rauschen ist.

## Weg 1: Audacity

Nach dem Handbuch (wir haben Audacity für diese Anleitung nicht ausgeführt):

1. Öffne eine Kopie deiner Aufnahme.
2. Markiere eine Stelle mit **nur Rauschen**, etwa eine Pause, bevor du gesprochen hast. Das Handbuch verlangt mindestens 2048 Samples; länger ist besser.
3. Öffne **Effect > Noise Removal and Repair > Noise Reduction** (englische Menübezeichnungen) und drücke **Get Noise Profile**.
4. Markiere das zu bereinigende Audio und öffne den Effekt erneut.
5. Passe an, nutze **Preview** und wende dann an.
6. Exportiere als neue Datei.

Das Handbuch nennt drei Regler: Rauschreduktion in dB, Empfindlichkeit und Frequenzglättung. Es rät zu den niedrigsten Werten, die ein akzeptables Ergebnis liefern. Die Option **Residue** spielt ab, was entfernt würde. Hörst du darin Wörter, schneidest du in die Stimme.

## Weg 2: FFmpeg

Für eine Aufnahme oder eine Videodatei:

```bash
ffmpeg -i in.mp4 -c:v copy -af "highpass=f=80,afftdn=nr=12:nf=-40" -c:a aac -b:a 192k -ar 48000 out.mp4
```

`-c:v copy` lässt das Bild unangetastet, da [Stream Copy](https://ffmpeg.org/ffmpeg.html) es weder dekodiert noch kodiert. Für eine Audiodatei nutze `ffmpeg -i in.wav -af "afftdn=nr=12:nf=-40" out.wav`.

Die [Filter-Dokumentation](https://ffmpeg.org/ffmpeg-filters.html) nennt für `afftdn`:

- `nr`: Stärke der Reduktion in dB, Standard 12, von 0,01 bis 97.
- `nf`: geschätztes Grundrauschen, Standard -50, von -80 bis -20.
- `tn`: einem veränderlichen Grundrauschen folgen, standardmäßig aus.
- `om`: Ausgabemodus; `om=n` gibt nur das entfernte Rauschen aus, nützlich als Hörkontrolle.

Der Filter `highpass` entfernt Inhalte unterhalb einer Grenzfrequenz. Sein dokumentierter Standard ist 3000 Hz, was Sprache ruinieren würde, setze `f` also immer selbst. Die hier verwendeten 80 Hz sind unser vorsichtiger Ausgangswert; höre bei tiefen Stimmen genau hin.

FFmpeg hat außerdem `anlmdn` für breitbandiges Rauschen mittels Non-Local Means und `arnndn`, einen Sprachentrauscher auf Basis eines neuronalen Netzes. `arnndn` braucht eine Modelldatei, die du selbst liefern musst; nutze nur eine aus einer Quelle, der du vertraust. Wir haben beide nicht getestet.

## Was bei unserem Durchlauf passierte

Wir haben mit FFmpeg 8.1.2 eine synthetische Datei gebaut: zwei Sekunden nur weißes Rauschen, dann ein 300-Hz-Ton mit demselben Rauschen. Der Ton steht stellvertretend für eine Stimme; es ist keine Sprache. Speichere Folgendes als `n.sh` in einem leeren Ordner und führe `bash n.sh` aus.

```bash
ffmpeg -y -v error -f lavfi -i sine=frequency=300:sample_rate=48000:duration=8 -f lavfi -i anoisesrc=color=white:amplitude=0.02:seed=7:sample_rate=48000:duration=8 -filter_complex "[0]volume=0:enable='lt(t,2)'[s];[s][1]amix=inputs=2:normalize=0" -c:a pcm_s16le noisy.wav
rms() { ffmpeg -hide_banner -i "$1" -af "atrim=$2:$3,astats=measure_perchannel=none:measure_overall=RMS_level" -f null - 2>&1 | grep -o 'RMS level dB: .*' | awk '{print $4}'; }
for f in highpass=f=80 afftdn=nr=12 afftdn=nr=12:nf=-40 afftdn=nr=24:nf=-40; do
  ffmpeg -y -v error -i noisy.wav -af "$f" -c:a pcm_s16le out.wav
  echo "$f noise=$(rms out.wav 0.5 1.5) tone=$(rms out.wav 4 6)"
done
echo "before noise=$(rms noisy.wav 0.5 1.5) tone=$(rms noisy.wav 4 6)"
```

Unser Durchlauf gab aus:

```text
highpass=f=80 noise=-38.767793 tone=-21.026134
afftdn=nr=12 noise=-39.819677 tone=-21.019050
afftdn=nr=12:nf=-40 noise=-47.397804 tone=-21.064975
afftdn=nr=24:nf=-40 noise=-50.580902 tone=-21.069955
before noise=-38.740530 tone=-21.002609
```

Die Werte sind RMS-Pegel in dBFS; je negativer, desto leiser.

| Einstellung | Reiner Rauschteil wurde leiser um | Tonteil änderte sich um |
| --- | --- | --- |
| Hochpass bei 80 Hz | fast nichts | fast nichts |
| `afftdn`, Standard-Grundrauschen | etwa 1 dB | fast nichts |
| `nf=-40`, `nr=12` | etwa 9 dB | unter 0,1 dB |
| `nf=-40`, `nr=24` | etwa 12 dB | unter 0,1 dB |

Die Lehre: Mit dem Standardwert von -50 tat der Filter sehr wenig, weil unser Rauschen nahe -39 lag. Ihm zu sagen, wo das Grundrauschen liegt, war wichtiger als alles andere. Und das Verdoppeln von `nr` verdoppelte den Nutzen nicht. Ein reiner Ton ist viel leichter zu erhalten als eine Stimme, daraus folgt also nichts darüber, wie natürlich Sprache klingen wird.

## Das eigene Grundrauschen messen

Dieses Skript mit reiner Standardbibliothek findet die leiseste und die lauteste halbe Sekunde einer 16-Bit-WAV-Datei und schlägt einen Ausgangswert für `nf` vor.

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

Führe `python3 floor.py` aus. Es baut sein eigenes Testsignal und gab aus:

```text
floor -40.1 dBFS, loudest -17.0 dBFS, gap 23.2 dB, try nf=-40
```

Für deine Aufnahme wandelst du sie mit `ffmpeg -i in.mp4 -vn -ac 1 -c:a pcm_s16le a.wav` um und führst dann aus:

```bash
python3 -c "from floor import *; f, l = report(*read_mono('a.wav')); print(f, l, suggest_nf(f))"
```

Das setzt voraus, dass deine Datei mindestens eine halbe Sekunde ohne Sprache enthält. Wenn nicht, ist das „Grundrauschen“ in Wahrheit leise Sprache und der Vorschlag zu hoch. Eine Datei mit digitaler Stille meldet ein unrealistisch niedriges Grundrauschen. Behandle die Zahl als erste Schätzung.

## Kritisch hinhören

Nutze Kopfhörer und vergleiche dieselben zehn Sekunden vorher und nachher. Anzeichen, dass du zu weit gegangen bist:

- die Stimme klingt wässrig oder metallisch;
- Wortenden oder weiche Konsonanten verschwinden;
- der Hintergrund pumpt zwischen den Wörtern auf und ab;
- die Stille ist so tot, dass Schnitte auffallen.

Hörst du das, senke die Reduktion. Ein wenig gleichmäßiges Rauschen hört sich meist angenehmer an als eine beschädigte Stimme. Das ist unsere redaktionelle Vorliebe.

## Beim nächsten Mal vorbeugen

Rück das Mikrofon näher an den Mund, schalte Lüfter aus, wo das sicher ist, schließe Fenster, sorge für weiche Einrichtung und nimm zu Beginn ein paar Sekunden Raumton auf. Wenn du in unserem [Bildschirmrekorder](/de/apps/screen-recorder/) mit Mikrofon aufnimmst, bittet er den Browser um Echounterdrückung und Rauschunterdrückung. Das sind Anfragen: Laut [MDN](https://developer.mozilla.org/en-US/docs/Web/API/MediaTrackConstraints/noiseSuppression) ist ein schlichtes `true` eine Präferenz, und die Unterstützung ist begrenzt. Bereits vorhandene Dateien bereinigt er nicht, und keines unserer Browser-Werkzeuge tut das.

## Wo die Rauschunterdrückung in die Reihenfolge gehört

Erst Rauschen entfernen, dann den Pegel einstellen, denn wer eine Aufnahme lauter dreht, dreht auch ihr Rauschen lauter. Siehe [Lautheit normalisieren](@guide:audio-loudness). Danach [Untertitel erstellen](@guide:srt-subtitles) und erst am Ende [das Video komprimieren](@guide:compress-video). Für Gespräche siehe [KI-Meeting-Protokolle](@guide:ai-meeting-notes); für den größeren Werkzeugkasten [kostenlose KI-Video-Tools](@guide:free-ai-video-tools) und die [Checkliste für den kostenlosen KI-Workflow](@res:free-workflow). [Video vor dem Veröffentlichen prüfen](/de/apps/video-checker/) kann die Lautheit des Ergebnisses messen, allerdings nicht das Rauschen.

## Zur Vertiefung

**Warum eine Rauschprobe hilft.** Profilmethoden schätzen, wie das Rauschen über die Frequenzen aussieht, und senken dann Anteile, die ihm ähneln. Teilen sich Stimme und Rauschen Frequenzen, wirkt sich das Absenken des einen auf das andere aus.

**Probennahme in FFmpeg.** `afftdn` hat einen Befehl `sample_noise`, um das Lernen eines Profils aus der Eingabe zu starten und zu stoppen; die Dokumentation zeigt ihn mit `asendcmd`. Wir haben ihn hier nicht verwendet.

**Stereo.** Hat jeder Kanal anderes Rauschen, prüfe beide. Das Skript liest nur den ersten.

## Häufige Fragen

### Lässt sich Rauschen vollständig entfernen?

Meist nicht, ohne dem zu schaden, was du behalten willst. Strebe an, dass es nicht mehr stört.

### Soll ich vor dem Transkribieren entrauschen?

Probiere beides und vergleiche den Text. Wir haben nicht gemessen, ob es hilft.

### Kann ich Musik hinter einer Stimme entfernen?

Das ist Quellentrennung, eine andere Aufgabe als die Methoden hier.

### Sinkt dadurch die Videoqualität?

Nicht mit `-c:v copy`. Der Ton wird neu kodiert, behalte also dein Original.

### Ist es sicher, Aufnahmen bei einem Online-Dienst zur Rauschentfernung hochzuladen?

Prüfe, wer sie verarbeitet und was er speichert, und hole die Einwilligung der aufgenommenen Personen ein. Die beiden Wege oben laufen auf deinem Computer.
