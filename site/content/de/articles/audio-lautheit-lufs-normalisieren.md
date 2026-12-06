---
id: audio-loudness
title: Audio-Lautheit im Video (LUFS) kostenlos normalisieren
seo_title: Video-Lautheit (LUFS) kostenlos normalisieren
description: Was LUFS bedeutet, welche Zielwerte wirklich veröffentlicht sind und wie du den Ton deines Videos kostenlos mit FFmpeg oder Audacity normalisierst.
order: 212
category: workflows
tags: LUFS|Audio|Video
tagkeys: loudness|audio|video
flow: Messen>Ziel wählen>Spitzen prüfen>Normalisieren>Erneut messen
glance: Kosten=kostenlose Tools|Einheit=LUFS (integriert)|Achte auf=True Peak und Abtastrate
anchors: Lautheit normalisieren|was ist LUFS|ffmpeg loudnorm zwei Durchgänge|Video zu leise
sources: ITU-R BS.1770 recommendation|https://www.itu.int/rec/R-REC-BS.1770;;EBU R 128 (2023)|https://tech.ebu.ch/docs/r/r128.pdf;;Apple Podcasts: audio requirements|https://podcasters.apple.com/support/893-audio-requirements;;Spotify: loudness normalization|https://support.spotify.com/us/artists/article/loudness-normalization/;;FFmpeg filters: loudnorm, ebur128|https://ffmpeg.org/ffmpeg-filters.html;;FFmpeg: streamcopy|https://ffmpeg.org/ffmpeg.html;;Audacity manual: Loudness Normalization|https://manual.audacityteam.org/man/loudness_normalization.html;;YouTube Help: recommended upload encoding|https://support.google.com/youtube/answer/1722171
related: free-ai-video-tools, ai-for-youtube-creators, screen-recording, text-to-speech, srt-subtitles, vertical-video
level: Einsteiger
value: Ein getesteter Lautheitsmesser und Gain-Planer mit Standardbibliothek sowie ein gemessener FFmpeg-Lauf in zwei Durchgängen, samt den Fällen, in denen er still den Modus oder die Abtastrate ändert.
format: experiment
opening: number-from-a-source
date: 2027-02-01
publish_at: 2027-02-01T09:00
verified: 2026-12-05
code_test: run
approved: 2026-12-05 owner standing rule 2026-12-04: web articles publish when QA passes; translation reviewed by a separate AI agent (owner decision 2026-12-05 relayed by coordinating session: no native review)
---

Spotify gibt an, Titel mit [-14 LUFS](https://support.spotify.com/us/artists/article/loudness-normalization/) wiederzugeben; Apple empfiehlt Podcastern, [etwa -16 LKFS](https://podcasters.apple.com/support/893-audio-requirements) einzuhalten. So normalisierst du dein eigenes Video kostenlos: Miss die integrierte Lautheit, wähle das Ziel, das dein Zielort tatsächlich veröffentlicht, führe den FFmpeg-Filter `loudnorm` zweimal aus (oder Loudness Normalization in Audacity), lass das Bild unangetastet und miss das Ergebnis erneut.

## LUFS in einfachen Worten

LUFS bedeutet „Loudness Units relative to Full Scale“. Es ist eine Zahl dafür, wie laut ein ganzes Programm **klingt**, nicht wie hoch seine Wellenform ist. Bei normalen Dateien sind alle Werte negativ, und näher an null heißt lauter: -14 ist lauter als -23. LKFS ist dieselbe Einheit unter anderem Namen.

Die Messung ist in [ITU-R BS.1770](https://www.itu.int/rec/R-REC-BS.1770) definiert; die bei unserer Prüfung als gültig markierte Fassung war BS.1770-5. Kurz gesagt wird das Signal so gefiltert, dass es unserem Hören ähnelt, über kurze Blöcke gemittelt, und sehr leise Blöcke werden ignoriert, damit Pausen die Zahl nicht nach unten ziehen.

Drei Werte verwechselt man leicht:

- **Integrierte Lautheit (LUFS):** die ganze Datei in einem Wert. Darauf beziehen sich Zielwerte.
- **True Peak (dBTP):** der höchste Pegel der rekonstruierten Wellenform, einschließlich dessen, was zwischen den Samples passiert.
- **Sample Peak (dBFS):** das höchste gespeicherte Sample. Er kann niedriger sein als der True Peak.

## Welches Ziel solltest du verwenden?

Nimm die Zahl, die der Empfänger der Datei veröffentlicht. Diese konnten wir am 2026-12-05 auf offiziellen Seiten bestätigen:

| Veröffentlicht von | Gilt für | Lautheit | Spitze |
| --- | --- | --- | --- |
| [EBU R 128](https://tech.ebu.ch/docs/r/r128.pdf) | Rundfunkprogramme | -23,0 LUFS | -1 dBTP in der Produktion |
| [Apple Podcasts](https://podcasters.apple.com/support/893-audio-requirements) | Podcast-Audio | etwa -16 LKFS, ±1 dB | True Peak nicht über -1 dB FS |
| [Spotify for Artists](https://support.spotify.com/us/artists/article/loudness-normalization/) | Musik-Master und Wiedergabe | -14 LUFS | True Peak unter -1 dB; -2, wenn lauter als -14 |

**Und YouTube, TikTok oder Reels?** Wir nennen keine Zahl. Die von uns geprüfte [YouTube-Seite zur Upload-Kodierung](https://support.google.com/youtube/answer/1722171) nennt Audiocodec, Kanäle, Abtastrate und Bitrate, aber kein Lautheitsziel. In Blogs wiederholte Zahlen für diese Plattformen können wir nicht überprüfen. Gibt dir ein Kunde oder eine Plattform ein schriftliches Ziel, nutze es. Wenn nicht, wähle einen Wert, nutze ihn für alle deine Videos und höre sie neben Videos, die du als angenehm empfindest. Das ist ein Hausstil, keine Regel.

## Messen, bevor du etwas änderst

Der schnellste Weg braucht keine Installation. Unser [Video Checker](/de/apps/video-checker/) liest eine Video- oder Audiodatei in deinem Browser, ohne sie hochzuladen, und zeigt integrierte Lautheit und Sample Peak. Kenne seine Grenzen:

- er misst nur; deine Datei ändert er nicht;
- das Zielfeld beginnt bei -14 als gängiger Referenz, nicht als Regel, also trage deinen eigenen Wert ein;
- er meldet den **Sample Peak**, nicht den True Peak;
- er misst nur Audio bis 15 Minuten und 500 MB, nachdem der Browser es auf 48 kHz umgerechnet hat.

Mit installiertem FFmpeg gibt dieser Befehl die Zahlen für den nächsten Schritt aus und schreibt keine Datei:

```bash
ffmpeg -hide_banner -i in.mp4 -af loudnorm=I=-16:TP=-1.5:LRA=11:print_format=json -vn -f null -
```

Hier ist -16 nur ein Beispielziel. Ersetze es durch deines. Am Ende des Logs erhältst du `input_i`, `input_tp`, `input_lra`, `input_thresh` und `target_offset`.

## Mit FFmpeg in zwei Durchgängen normalisieren

Die [loudnorm-Dokumentation](https://ffmpeg.org/ffmpeg-filters.html) beschreibt die Nutzung mit einem und mit zwei Durchgängen. Für eine fertige Datei nimmst du zwei: Gib die Messwerte wieder ein.

```bash
ffmpeg -i in.mp4 -af "loudnorm=I=-16:TP=-1.5:LRA=11:measured_I=-21.57:measured_TP=-17.88:measured_LRA=8.20:measured_thresh=-31.57:offset=0.17:linear=true:print_format=summary" -c:v copy -c:a aac -b:a 192k -ar 48000 out.mp4
```

Verwende **deine** Messwerte, nicht diese. `-c:v copy` [kopiert den Videostream](https://ffmpeg.org/ffmpeg.html) ohne Neukodierung, sodass nur der Ton verarbeitet wird. `TP=-1.5` lässt etwas mehr Luft als -1; diese Reserve ist unsere Wahl. Tippst du das in zsh mit Shell-Variablen, schreibe `${VAR}` innerhalb der Anführungszeichen, weil `$VAR:l` dort eine besondere Bedeutung hat.

### Was bei unserem Lauf passierte

Wir haben ein 40 Sekunden langes Testvideo mit einem synthetischen 997-Hz-Ton erstellt, der alle 10 Sekunden den Pegel wechselt, und FFmpeg 8.1.2 verwendet. Dieser Befehl erzeugt es, sodass du den Test wiederholen kannst:

```bash
ffmpeg -f lavfi -i "testsrc2=size=640x360:rate=30:duration=40" -f lavfi -i "aevalsrc='if(lt(t,10),0.1,if(lt(t,20),0.18,if(lt(t,30),0.07,0.1)))*sin(2*PI*997*t)':s=48000:d=40" -c:v libx264 -pix_fmt yuv420p -c:a aac -b:a 192k -ac 2 in.mp4
```

Es ist ein Ton, keine Sprache, sieh die Ergebnisse also eher als Demonstration, wie sich der Filter verhält. Wir haben jede Datei mit dem obigen Messbefehl gemessen (`input_i` und `input_tp`) und den zweiten Durchgang einmal je Ziel ausgeführt, wobei wir nur `I=` änderten. Eine andere FFmpeg-Version kann leicht abweichende Zahlen liefern.

| Lauf | Gemeldeter Modus | Nachgemessene Lautheit | Nachgemessener True Peak |
| --- | --- | --- | --- |
| Vorher | keiner | -21,57 LUFS | -17,88 dBTP |
| Ziel -16 | Linear | -15,97 LUFS | -12,31 dBTP |
| Ziel -5 (absichtlich extrem) | Dynamic | -5,24 LUFS | -1,50 dBTP |

Zwei Lehren. Erstens: Lies die Zeile „Normalization Type“. Laut Dokumentation braucht der lineare Modus alle vier Messwerte, eine Ziel-Loudness-Range, die nicht unter der der Quelle liegt, und einen Gain, der den True Peak nicht über dein Limit schiebt; sonst fällt er in den **dynamischen** Modus zurück, der den Pegel über die Zeit verändert. Zweitens: Der dynamische Modus traf das extreme Ziel nicht exakt: Die Ausgabe maß -5,24 LUFS bei einem Ziel von -5, mit dem True Peak am Limit von -1,5. Miss immer die Ausgabedatei.

Wir haben auch einen einzelnen Durchgang bei -16 ohne `-ar 48000` ausgeführt: Das Ausgabeaudio kam mit **96000 Hz** heraus. Die Dokumentation erklärt, dass der dynamische Modus auf 192 kHz hochrechnet, um True Peaks zu erkennen, und rät, die Ausgaberate ausdrücklich zu setzen.

## Stattdessen mit Audacity normalisieren

Wenn du lieber klickst und an einer Audiodatei arbeitest: Das [Audacity-Handbuch](https://manual.audacityteam.org/man/loudness_normalization.html) führt die Funktion unter **Effect > Volume and Compression > Loudness Normalization** (englische Menünamen). Wähle die wahrgenommene Lautheit und gib dein Ziel ein; Standard ist -23 LUFS. Beachte die Option „dual mono“: Sie ist standardmäßig aktiv und ändert, wie eine Monospur gemessen wird, sodass ein anderes Messgerät um etwa 3 LU abweichen kann. Wir haben Audacity für diese Anleitung nicht ausgeführt; dieser Absatz folgt dem Handbuch. Füge das exportierte Audio mit deinem Editor wieder in dein Video ein.

## Die Rechnung mit Python prüfen

Dieses Skript braucht nur die Standardbibliothek und kein FFmpeg. Es implementiert die Messung bei 48 kHz und fragt dann: Wenn ich einfach die Lautstärke bis zum Ziel anhebe, passen die Spitzen dann noch?

```python
import array, json, math, wave

RATE = 48000
# ITU-R BS.1770 K-weighting for 48 kHz: (b0, b1, b2, a1, a2)
SHELF = (1.53512485958697, -2.69169618940638, 1.19839281085285,
         -1.69065929318241, 0.73248077421585)
HIGHPASS = (1.0, -2.0, 1.0, -1.99004745483398, 0.99007225036621)

def biquad(x, c):
    b0, b1, b2, a1, a2 = c
    x1 = x2 = y1 = y2 = 0.0
    out = []
    for v in x:
        y = b0 * v + b1 * x1 + b2 * x2 - a1 * y1 - a2 * y2
        x2, x1, y2, y1 = x1, v, y1, y
        out.append(y)
    return out

def lk(power):
    return -0.691 + 10 * math.log10(power)

def lufs(channels):
    """Integrated loudness of 1 or 2 channels of floats at 48 kHz."""
    weighted = [biquad(biquad(c, SHELF), HIGHPASS) for c in channels]
    block, hop = int(0.4 * RATE), int(0.1 * RATE)
    powers = []
    for i in range(0, len(channels[0]) - block + 1, hop):
        p = sum(sum(v * v for v in c[i:i + block]) / block for c in weighted)
        if p > 0 and lk(p) > -70:          # absolute gate
            powers.append(p)
    if not powers:
        return None
    gate = lk(sum(powers) / len(powers)) - 10   # relative gate
    kept = [p for p in powers if lk(p) > gate]
    return lk(sum(kept) / len(kept))

def peak_db(channels):
    """Sample peak in dBFS (not true peak)."""
    top = max(abs(v) for c in channels for v in c)
    return 20 * math.log10(top) if top else float("-inf")  # pure silence

def plan(measured, peak, target, ceiling):
    """Plain gain needed, and whether peaks stay under the ceiling."""
    gain = target - measured
    return gain, peak + gain, peak + gain <= ceiling

def read_wav(path):
    with wave.open(path, "rb") as w:
        n = w.getnchannels()
        if w.getframerate() != RATE or w.getsampwidth() != 2 or n > 2:
            raise ValueError("need 48 kHz, 16-bit, mono or stereo WAV")
        data = array.array("h", w.readframes(w.getnframes()))  # little-endian host
    return [[v / 32768 for v in data[c::n]] for c in range(n)]

def tone(seconds, amp, freq=997):
    return [amp * math.sin(2 * math.pi * freq * i / RATE)
            for i in range(int(seconds * RATE))]

if __name__ == "__main__":
    quiet = tone(4, 0.05)
    clicky = list(quiet)
    clicky[1000] = 0.9                      # one loud click
    for name, ch in (("quiet tone", [quiet]), ("same + click", [clicky])):
        i, p = lufs([ch[0], ch[0]]), peak_db(ch)
        gain, new_peak, ok = plan(i, p, target=-16, ceiling=-1)
        print(f"{name}: {i:.1f} LUFS, peak {p:.1f} dBFS, gain {gain:+.1f} dB,"
              f" new peak {new_peak:.1f} dBFS, {'ok' if ok else 'TOO HIGH'}")

    assert abs(lufs([tone(4, 1.0)]) + 3.01) < 0.05
    a = lufs([quiet])
    assert abs(lufs([[v * 2 for v in quiet]]) - a - 6.02) < 0.05
    assert abs(lufs([quiet, quiet]) - a - 3.01) < 0.05
    assert abs(lufs([quiet + [0.0] * RATE * 4]) - a) < 0.2   # silence is gated
```

Speichere es als `loudness.py` und starte `python3 loudness.py`. Unser Lauf gab aus:

```text
quiet tone: -26.0 LUFS, peak -26.0 dBFS, gain +10.0 dB, new peak -16.0 dBFS, ok
same + click: -26.0 LUFS, peak -0.9 dBFS, gain +10.0 dB, new peak 9.1 dBFS, TOO HIGH
```

Die beiden Signale sind gleich laut, doch eines lässt sich nicht einfach aufdrehen: Ein einziger Klick liegt schon nahe an der Vollaussteuerung. Gain ist Subtraktion (Ziel minus Messwert), und jede Spitze verschiebt sich um denselben Betrag. Passt es nicht, musst du den Klick reparieren, die Spitzen limitieren oder ein niedrigeres Ziel akzeptieren.

Um deine eigene Datei zu messen, exportiere eine WAV mit 48 kHz und 16 Bit (`ffmpeg -i in.mp4 -vn -ar 48000 -ac 2 -c:a pcm_s16le a.wav`) und rufe dann `lufs(read_wav("a.wav"))` auf. Bei der obigen Testdatei ergab dieses Skript -21,44 LUFS, und der FFmpeg-Filter `ebur128` meldete -21,4 für das AAC-Original. Bei einer stummen Datei gibt `lufs` den Wert `None` zurück. Reines Python ist bei langen Dateien langsam.

## Probleme beheben, die Normalisieren nicht löst

- **Musik übertönt die Stimme.** Ein einziger Gain-Wert bewegt beides gemeinsam. Senke zuerst die Musik in deinem Editor.
- **Eine Person ist viel leiser.** Passe diesen Abschnitt oder diese Spur an, bevor du das Ganze normalisierst.
- **Auch das Rauschen steigt.** Drehst du eine leise Aufnahme auf, wird ihr Rauschen um denselben Betrag lauter.
- **Übersteuerte Aufnahme.** Verzerrung, die schon in der Datei steckt, bleibt dort.

## Wo unsere anderen Tools ins Spiel kommen

[Script to Video Studio](/de/apps/script-to-video-studio/) gleicht das erzeugte KI-Voice-over nach **RMS** an (Ziel -16 dBFS, Spitze bei höchstens -1 dBFS). RMS ist nicht LUFS, miss also das exportierte Video, wenn du eine Lautheitsvorgabe hast. [Vertical Clipper](/de/apps/vertical-clipper/) hat keinen Lautstärkeregler; stelle zuerst den Pegel deiner Quelle ein und lies dann, wie du [Querformat-Video in Hochformat umwandelst](@guide:vertical-video).

Für den restlichen Ablauf lies [kostenlose KI-Video-Tools](@guide:free-ai-video-tools), [KI für YouTuber](@guide:ai-for-youtube-creators), [SRT-Untertitel erstellen](@guide:srt-subtitles) und unsere [Checkliste für den kostenlosen KI-Workflow](@res:free-workflow). Sind KI-Stimmen Teil deines Videos, sieh in [unseren Hinweis zu KI-Inhalten](@page:ai), wie wir unsere eigenen kennzeichnen.

## Zur Vertiefung

**Gating.** Das Messgerät nutzt Blöcke von 400 ms mit 75 % Überlappung. Blöcke bei oder unter -70 LKFS werden verworfen, danach Blöcke, die mehr als 10 LU unter dem verbleibenden Mittel liegen. Deshalb verschiebt die letzte Prüfung im Skript, die Stille anhängt, das Ergebnis kaum.

**Kanäle.** Dasselbe Monosignal auf zwei Kanälen misst etwa 3 LU höher als auf einem. Entscheide, was du misst, bevor du Tools vergleichst.

**Loudness Range.** LRA beschreibt, wie stark die Lautheit schwankt. In unserem Test blieb ein konstanter Ton mit gemessener LRA von 0,00 selbst beim Ziel -16 im dynamischen Modus, obwohl alle Messwerte übergeben waren und `linear=true` gesetzt war. Erzeugt haben wir ihn mit `ffmpeg -f lavfi -i "sine=frequency=997:sample_rate=48000:duration=40" -ac 2 c.wav`. Siehst du das, geh nicht vom linearen Modus aus: Lies die Zusammenfassung.

**Normalisierung bei der Wiedergabe ist nicht deine Normalisierung.** Spotify erklärt, während der Wiedergabe Gain anzuwenden und wegen des Headrooms möglicherweise zu begrenzen, wie weit ein leiser Titel angehoben wird. Andere Dienste können sich anders verhalten, und über nicht geprüfte treffen wir keine Aussage.

**Grenzen des Skripts.** Es verarbeitet ein oder zwei Kanäle, nur Koeffizienten für 48 kHz, nur den Sample Peak und wurde über die gezeigten Assertions hinaus nicht gegen offizielle Testsignale zertifiziert.

## Häufige Fragen

### Ist lauter immer besser?

Nein. Wenn ein Dienst laute Dateien herunterregelt, bringt zusätzliche Lautheit nichts, und starkes Limiting kann dich Qualität kosten.

### Ist Peak-Normalisierung dasselbe?

Nein. Sie skaliert auf die höchste Spitze. Zwei Dateien mit gleichen Spitzen können sehr unterschiedlich laut klingen.

### Mindert Normalisieren die Videoqualität?

Mit `-c:v copy` wird das Video nicht neu kodiert. Das Audio wird in unserem Befehl neu in AAC kodiert, behalte also dein Original.

### Geht das auf dem Smartphone?

Messen kannst du mit dem Video Checker in einem mobilen Browser, wenn er deine Datei dekodieren kann. Der obige FFmpeg-Weg ist für einen Computer gedacht.

### Warum widersprechen sich zwei Messgeräte?

Prüfe, welche Datei jedes gelesen hat, True Peak gegen Sample Peak, Resampling und den Umgang mit Mono.
