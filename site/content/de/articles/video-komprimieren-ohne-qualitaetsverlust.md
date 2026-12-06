---
id: compress-video
title: Video kostenlos komprimieren ohne sichtbaren Qualitätsverlust
seo_title: Video komprimieren ohne sichtbaren Qualitätsverlust
description: Ein Video kostenlos mit FFmpeg verkleinern: Qualität wählen, kurzes Stück testen, mit Auge und SSIM vergleichen und das Original behalten.
order: 216
category: workflows
tags: Videokompression|FFmpeg|Video
tagkeys: compression|ffmpeg|video
flow: Original behalten>Probestück testen>Qualität wählen>Kodieren>Vergleichen>Teilen
glance: Kosten=kostenlos|Werkzeug=FFmpeg mit libx264|Regel=mit eigenen Augen urteilen
anchors: Video komprimieren ohne Qualitätsverlust|Videodatei kostenlos verkleinern|ffmpeg crf|Video kleiner machen
sources: FFmpeg: Streamcopy|https://ffmpeg.org/ffmpeg.html;;FFmpeg-Codecs: libx264-Optionen|https://ffmpeg.org/ffmpeg-codecs.html;;FFmpeg-Formate: mov/mp4 faststart|https://ffmpeg.org/ffmpeg-formats.html;;FFmpeg-Filter: libvmaf|https://ffmpeg.org/ffmpeg-filters.html;;YouTube-Hilfe: empfohlene Upload-Kodierung|https://support.google.com/youtube/answer/1722171
related: free-ai-video-tools, ai-for-youtube-creators, vertical-video, audio-loudness, denoise-audio
level: Einsteiger
value: Ein reproduzierbarer Test, der zeigt, wie Bildkörnung bei gleichem CRF Dateigröße und SSIM verändert, plus ein Skript nur mit Standardbibliothek zum Einhalten einer Größengrenze.
format: head-to-head
opening: command-or-code
date: 2027-02-05
publish_at: 2027-02-05T09:00
verified: 2026-12-05
code_test: run
approved: 2026-12-05 owner standing rule 2026-12-04: web articles publish when QA passes; translation reviewed by a separate AI agent (owner decision 2026-12-05 relayed by coordinating session: no native review)
---

```bash
ffmpeg -i in.mp4 -c:v libx264 -preset slow -crf 20 -pix_fmt yuv420p -c:a copy -movflags +faststart out.mp4
```

Das ist die kurze Antwort: Behalte dein Original, kodiere das Bild mit einer Einstellung für konstante Qualität (CRF) neu, kopiere den Ton und sieh dir dann das Ergebnis an. Eine höhere CRF-Zahl ergibt eine kleinere Datei und geringere Qualität. Keine verlustbehaftete Neukodierung ist mathematisch verlustfrei. Das ehrliche Ziel ist also ein Verlust, den du in der Größe, in der du tatsächlich schaust, nicht sehen kannst. Der Wert 20 ist hier unser Ausgangspunkt für einen Test, keine allgemeingültige Antwort.

## Vor dem Komprimieren: Ist es nötig?

Kompression ist immer ein Kompromiss. Prüfe zuerst Folgendes:

- **Schneide weg, was du nicht brauchst.** Eine lange stille Einleitung zu entfernen spart Platz, ohne den Rest anzurühren.
- **Prüfe die Auflösung.** [Video vor dem Veröffentlichen prüfen](/de/apps/video-checker/) zeigt Auflösung und Dauer in deinem Browser, ohne die Datei hochzuladen.
- **Frag, was das Ziel akzeptiert.** Eine Plattform kodiert deinen Upload womöglich ohnehin neu. Eine sehr kleine Datei kann daher zwei Runden Verlust bedeuten.
- **Nur den Container wechseln?** Nutze Stream Copy. Laut [FFmpeg-Dokumentation](https://ffmpeg.org/ffmpeg.html) werden dabei Pakete ohne Dekodieren oder Kodieren kopiert, also gibt es keinen Qualitätsverlust und auch kaum oder keine Ersparnis bei der Größe.

```bash
ffmpeg -i in.mov -c copy out.mp4
```

Das schlägt fehl, wenn der Zielcontainer den Codec deiner Datei nicht aufnehmen kann. Unter unseren Browser-Tools gibt es keinen Videokompressor: [Bilder komprimieren und konvertieren](/de/apps/image-compressor/) ist nur für Bilder. Für Video nutzt diese Anleitung FFmpeg auf einem Computer.

## Drei Wege, eine Datei zu verkleinern

| Ansatz | Du steuerst | Gut, wenn | Schwäche |
| --- | --- | --- | --- |
| Konstante Qualität (CRF) | Die Qualitätsstufe | Es richtig aussehen soll | Endgröße ist vorher unbekannt |
| Zielbitrate | Die ungefähre Größe | Es eine harte Upload-Grenze gibt | Schwierige Szenen sehen eventuell schlechter aus |
| Geringere Auflösung | Die Pixelzahl | Zuschauer kleine Bildschirme nutzen | Feine Details und kleiner Text leiden |

Die [Dokumentation zu den FFmpeg-Codecs](https://ffmpeg.org/ffmpeg-codecs.html) beschreibt `crf` als Qualitätsvorgabe im Modus konstanter Qualität und `preset` sowie `tune` als Einstellung von Kodier-Voreinstellung und Abstimmung. Eine langsamere Voreinstellung wendet mehr Rechenzeit für die Kompression auf. Nimm nicht an, wie viel das bei deinem Material spart: Probiere zwei Voreinstellungen mit demselben Probestück.

## Der Befehl, Option für Option

- `-c:v libx264` kodiert H.264, eine breit unterstützte Wahl. Die [Upload-Seite von YouTube](https://support.google.com/youtube/answer/1722171) empfiehlt H.264 in MP4 mit 4:2:0-Chroma und dieselbe Bildrate wie bei der Aufnahme.
- `-crf 20` ist der Qualitätsregler.
- `-preset slow` tauscht Zeit gegen Effizienz.
- `-pix_fmt yuv420p` erzeugt 4:2:0-Video.
- `-c:a copy` lässt den Ton genau so, wie er war. Kann MP4 deinen Audiocodec nicht aufnehmen, nutze `-c:a aac -b:a 192k`.
- `-movflags +faststart` verschiebt den Index nach dem Kodieren an den Dateianfang, wie die [Formate-Dokumentation](https://ffmpeg.org/ffmpeg-formats.html) beschreibt. Auch die YouTube-Seite verlangt das.

Füge kein `-r` zum Ändern der Bildrate hinzu, wenn du das nicht wirklich willst.

## Erst an einem kurzen Stück testen

Ein langes Video zu kodieren, nur um dann zu sehen, dass es schlecht aussieht, verschwendet Zeit. Schneide ein 20 Sekunden langes Stück mit dem schwierigsten Material heraus: schnelle Bewegung, dunkle Bereiche, Körnung, Laub, Konfetti oder kleiner Text.

```bash
ffmpeg -ss 60 -t 20 -i in.mp4 -c:v libx264 -preset slow -crf 20 -pix_fmt yuv420p -c:a copy sample20.mp4
```

Wiederhole das mit ein paar Zahlen, zum Beispiel 18, 23 und 28. Sieh dir dann alles im Vollbild, in normaler Geschwindigkeit und auf dem Bildschirm an, den dein Publikum nutzt. Halte bei jeder Version am selben Bild an. Nimm die höchste Zahl, deren Ergebnis du nicht vom Original unterscheiden kannst.

## Was bei unserem Durchlauf passierte

Wir haben mit FFmpeg 8.1.2 zwei synthetische 4-Sekunden-Videos in 720p erzeugt: ein sauberes Testbild und dasselbe Bild mit zufälliger Körnung. Speichere Folgendes als `c.sh` in einem leeren Ordner und führe `bash c.sh` aus. Das Skript überschreibt `clean.mp4`, `grainy.mp4` und `out.mp4`.

```bash
ffmpeg -y -v error -f lavfi -i testsrc2=size=1280x720:rate=30 -t 4 -c:v libx264 -crf 10 -pix_fmt yuv420p clean.mp4
ffmpeg -y -v error -f lavfi -i testsrc2=size=1280x720:rate=30 -t 4 -vf noise=alls=8:allf=t:all_seed=1 -c:v libx264 -crf 10 -pix_fmt yuv420p grainy.mp4
for src in clean grainy; do
  echo "$src source $(wc -c < $src.mp4)"
  for crf in 18 23 28; do
    ffmpeg -y -v error -i $src.mp4 -c:v libx264 -preset medium -crf $crf -pix_fmt yuv420p out.mp4
    ssim=$(ffmpeg -hide_banner -i out.mp4 -i $src.mp4 -lavfi ssim -f null - 2>&1 | grep -o 'All:[0-9.]*')
    echo "$src crf=$crf bytes=$(wc -c < out.mp4) $ssim"
  done
done
```

Unser Durchlauf lieferte diese Ausgabe:

```text
clean source  3833059
clean crf=18 bytes= 2425385 All:0.998361
clean crf=23 bytes= 1568226 All:0.995498
clean crf=28 bytes=  762342 All:0.986832
grainy source  55343269
grainy crf=18 bytes= 24285740 All:0.937554
grainy crf=23 bytes= 3177509 All:0.796510
grainy crf=28 bytes=  831083 All:0.784016
```

Die Größen sind in Bytes angegeben. SSIM vergleicht die Ausgabe mit ihrer Quelle; 1 bedeutet nach diesem Maß identisch. Deine Zahlen können mit einem anderen Build oder Rechner abweichen.

Drei Dinge lassen sich daraus mitnehmen. Erstens ergab derselbe CRF sehr unterschiedliche Größen: Bei 18 war die körnige Datei etwa zehnmal so groß wie die saubere. Zweitens schrumpfte die körnige Datei zwischen 18 und 23 stark, und ihr SSIM sank im selben Schritt deutlich: Vieles, was verworfen wurde, war Körnung. Drittens ist das künstliches Material mit künstlichem Rauschen. Es zeigt ein Verhalten, nicht die Zahlen, die du bekommen wirst.

SSIM ist eine Zahl zum Vorsortieren, kein Urteil. Sie weiß nicht, was deinen Zuschauern wichtig ist. FFmpeg hat außerdem einen [libvmaf-Filter](https://ffmpeg.org/ffmpeg-filters.html) für das VMAF-Maß, sofern dein Build ihn enthält; wir haben ihn hier nicht verwendet.

## Wenn es eine harte Größengrenze gibt

Wenn ein Formular oder Chat alles über einer bestimmten Größe ablehnt, rechne rückwärts: Größe geteilt durch Dauer ergibt die Gesamtbitrate. Zieh den Ton ab, der Rest bleibt fürs Video. Dieses Skript nutzt nur die Standardbibliothek.

```python
def video_kbps(target_mb, seconds, audio_kbps=128, margin=0.03):
    """Video bitrate (kbit/s) that fits target_mb (1 MB = 1,000,000 bytes)."""
    if seconds <= 0:
        raise ValueError("duration must be positive")
    total = target_mb * 8000 * (1 - margin) / seconds
    video = total - audio_kbps
    if video <= 0:
        raise ValueError("audio alone does not fit")
    return int(video)

def size_mb(video, audio, seconds):
    return (video + audio) * seconds / 8000

def bits_per_pixel(kbps, width, height, fps):
    return kbps * 1000 / (width * height * fps)

if __name__ == "__main__":
    for minutes in (1, 5, 20):
        v = video_kbps(100, minutes * 60)
        bpp = bits_per_pixel(v, 1920, 1080, 30)
        print(f"{minutes:>2} min in 100 MB: video {v} kbit/s, "
              f"{bpp:.3f} bits per pixel at 1080p30")

    assert video_kbps(100, 60) == 12805
    assert size_mb(video_kbps(100, 300), 128, 300) <= 100
    assert abs(size_mb(8000, 0, 10) - 10) < 1e-9
    try:
        video_kbps(1, 3600)
    except ValueError:
        pass
    else:
        raise AssertionError("should not fit")
```

Führe `python3 budget.py` aus. Unsere Ausgabe:

```text
 1 min in 100 MB: video 12805 kbit/s, 0.206 bits per pixel at 1080p30
 5 min in 100 MB: video 2458 kbit/s, 0.040 bits per pixel at 1080p30
20 min in 100 MB: video 518 kbit/s, 0.008 bits per pixel at 1080p30
```

Die 100 MB sind nur ein Beispiel; nimm die echte Grenze und prüfe, ob ein Megabyte dort als 1.000.000 oder 1.048.576 Bytes zählt. Das Skript hält 3 % Reserve für den Container-Overhead ein; das ist unsere Annahme. Sinken die Bits pro Pixel, rechne mit sichtbaren Schäden und erwäge eine geringere Auflösung.

Kodiere dann in zwei Durchgängen und ersetze 2458 durch deinen Wert (Syntax für macOS und Linux; unter Windows schreibe `NUL` statt `/dev/null`):

```bash
ffmpeg -y -i in.mp4 -c:v libx264 -b:v 2458k -pass 1 -pix_fmt yuv420p -an -f null /dev/null
ffmpeg -i in.mp4 -c:v libx264 -b:v 2458k -pass 2 -pix_fmt yuv420p -c:a aac -b:a 128k -movflags +faststart out.mp4
```

Prüfe danach die tatsächliche Größe; der Encoder zielt auf einen Durchschnitt und verspricht ihn nicht.

Um auch die Auflösung zu verringern, füge beiden Durchgängen `-vf "scale=-2:720"` hinzu. Die `-2` erhält das Seitenverhältnis bei gerader Breite.

## Häufige Fehler

- Einen bereits komprimierten Export immer wieder neu komprimieren. Geh zurück zum Original.
- Die Quelldatei überschreiben.
- Diese Befehle ungeprüft auf HDR-Material anwenden. Sie schreiben 8-Bit-Video und führen kein Tone-Mapping von HDR nach SDR durch, die Farben können also falsch aussehen. Teste zuerst ein Probestück.
- Auf einer handygroßen Vorschau urteilen, wenn die Zuschauer einen Fernseher nutzen.
- Die Bitrate einer schlechten Quelle erhöhen und erwarten, dass Details zurückkommen.
- Vor dem Schneiden komprimieren. Erst schneiden, zuletzt komprimieren.

Ist der Ton das Problem, hilft Komprimieren nicht. Siehe [Hintergrundgeräusche entfernen](@guide:denoise-audio) und [Lautheit normalisieren](@guide:audio-loudness). Zum Bildausschnitt siehe [Querformat in Hochformat umwandeln](@guide:vertical-video), zu Untertiteln [SRT-Untertitel erstellen](@guide:srt-subtitles). Unser Ratgeber zu [kostenlosen KI-Video-Tools](@guide:free-ai-video-tools), [KI für YouTuber](@guide:ai-for-youtube-creators) und die [Checkliste für den kostenlosen KI-Workflow](@res:free-workflow) decken den Rest der Kette ab.

## Zur Vertiefung

**Warum Körnung teuer ist.** Ein Videoencoder spart Platz, indem er Ähnliches zwischen und innerhalb von Bildern wiederverwendet. Zufällige Körnung ist in jedem Bild anders, also gibt es wenig wiederzuverwenden. Entrauschen vor dem Kodieren ergibt kleinere Dateien, verändert aber das Bild, und das ist eine gestalterische Entscheidung.

**Fair vergleichen.** Wende SSIM nur auf Dateien mit gleicher Auflösung und übereinstimmender Bildfolge an. Hast du die Ausgabe herunterskaliert, skaliere sie vor dem Vergleich wieder hoch und sag, dass du das getan hast.

**Neuere Codecs.** Dein FFmpeg enthält möglicherweise Encoder für H.265 oder AV1. Deren CRF-Zahlen sind nicht mit H.264-Zahlen austauschbar, und du solltest die Wiedergabe auf den Zielgeräten bestätigen. Wir haben sie hier nicht getestet.

**Grenzen des Tests.** Vier Sekunden, synthetischer Inhalt, eine Voreinstellung und ein Rechner. Wir haben keinen förmlichen Sehtest durchgeführt.

## Häufige Fragen

### Lässt sich ein Video ganz ohne Verlust komprimieren?

Selten mit nennenswerter Ersparnis. Stream Copy verliert nichts, ändert aber die Größe kaum. Verlustbehaftetes Neukodieren spart Platz und verliert etwas.

### Welchen CRF soll ich verwenden?

Die höchste Zahl, die bei deinem eigenen Probestück für dich noch gleich aussieht. Material ist zu unterschiedlich für eine einzige Antwort.

### Warum ist meine Datei größer geworden?

Die Quelle war wahrscheinlich schon stärker komprimiert, als deine Einstellung verlangt. Behalte die Quelle oder probiere einen höheren CRF.

### Beeinflusst `-c:a copy` die Qualität?

Nein. Die Audiopakete werden unverändert durchgereicht.

### Ist ein kostenloser Online-Kompressor in Ordnung?

Kann sein, aber du lädst deine Datei zu jemand anderem hoch. Lies vorher dessen Datenschutzbedingungen. FFmpeg arbeitet auf deinem eigenen Computer.
