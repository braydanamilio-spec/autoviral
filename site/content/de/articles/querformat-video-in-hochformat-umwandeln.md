---
id: vertical-video
title: Querformat-Video kostenlos in 9:16-Hochformat umwandeln
seo_title: Querformat in Hochformat 9:16 umwandeln, gratis
description: 16:9-Video kostenlos in 9:16 für Shorts, Reels oder TikTok umwandeln: Zuschnitt, unscharfer Hintergrund oder Balken, im Browser oder mit FFmpeg.
order: 213
category: workflows
tags: Hochkantvideo|Shorts|Video
tagkeys: vertical-video|shorts|video
flow: Bildausschnitt wählen>Clip schneiden>Neu einpassen>Untertitel ergänzen>Am Handy ansehen
glance: Kosten=kostenlos|Übliche Ausgabe=1080 x 1920|Kompromiss=Zuschnitt behält etwa ein Drittel der Breite
anchors: Querformat in Hochformat umwandeln|16:9 zu 9:16|Shorts aus langem Video erstellen|ffmpeg crop 9:16
sources: YouTube-Hilfe: dreiminütige Shorts|https://support.google.com/youtube/answer/15424877;;YouTube-Hilfe: Einstieg in Shorts|https://support.google.com/youtube/answer/10059070;;TikTok Ads: Spezifikationen für In-Feed-Anzeigen im Auktionskauf|https://ads.tiktok.com/resources/help/article/tiktok-auction-in-feed-ads;;Instagram Platform: IG User Media (Reels-Spezifikationen)|https://developers.facebook.com/documentation/instagram-platform/instagram-graph-api/reference/ig-user/media;;FFmpeg-Filter: crop, scale, pad, overlay, boxblur|https://ffmpeg.org/ffmpeg-filters.html;;FFmpeg: Streamcopy|https://ffmpeg.org/ffmpeg.html
related: free-ai-video-tools, ai-for-youtube-creators, screen-recording, srt-subtitles, audio-loudness
level: Einsteiger
value: Eine Entscheidungstabelle für Zuschnitt, Unschärfe oder Layout, getestete FFmpeg-Befehle und ein Skript nur mit Standardbibliothek, das das Zuschnittfenster berechnet und den Bildverlust angibt.
format: decision-tree
opening: generic-you-situation
date: 2027-02-04
publish_at: 2027-02-04T09:00
verified: 2026-12-05
code_test: run
approved: 2026-12-05 owner standing rule 2026-12-04: web articles publish when QA passes; translation reviewed by a separate AI agent (owner decision 2026-12-05 relayed by coordinating session: no native review)
---

Du hast ein gutes Breitbildvideo und willst es hochkant aufs Handy bringen. Kostenlose Wege dafür: **zuschneiden** auf ein 9:16-Fenster, wenn das Motiv in einem Bereich bleibt, oder das ganze Bild über einem unscharfen Hintergrund **einpassen**, wenn die Ränder wichtig sind. Der [Hochkant-Clipper](/de/apps/vertical-clipper/) kann beides in deinem Browser, ohne die Datei hochzuladen; FFmpeg kann beides über die Kommandozeile. Eine übliche Ausgabegröße ist 1080 x 1920.

## Zuerst den Bildausschnitt wählen

Die Handyform hochkant zu stellen ist kein bloßes Skalieren. Wer die volle Höhe eines 16:9-Bildes behält und auf 9:16 schneidet, behält nur etwa 31,6 % der Breite. Entscheide, was du verlieren kannst.

| Dein Material | Nutze | Warum |
| --- | --- | --- |
| Eine Person, recht ruhig | Zuschnitt | Das Gesicht füllt den Bildschirm |
| Sprecher, der zwischen zwei Stellen wechselt | Zuschnitt, in mehrere Clips geteilt | Jeder Clip bekommt seine eigene Position |
| Bildschirmaufnahme, Folien, Diagramm | Einpassen mit unscharfem Hintergrund | Schneiden würde Wörter entfernen |
| Zwei Personen weit auseinander | Einpassen oder getrennte Clips je Sprecher | Ein schmales Fenster fasst nicht beide |
| Kleiner Text, der gelesen werden muss | Neu aufnehmen oder hochkant neu bauen | Verkleinerter Text ist am Handy womöglich unlesbar |

Ein schneller Entscheidungsweg:

1. Halte an mehreren Stellen an. Zeichne (oder stell dir vor) ein schmales Fenster mit einem Drittel der Breite.
2. Bleibt alles Wichtige innerhalb einer Fensterposition? Zuschneiden.
3. Passt es nur, wenn das Fenster zu bestimmten Zeitpunkten springt? Teile das Video an diesen Zeitpunkten.
4. Sonst passe das ganze Bild ein und nutze den freien Platz für einen Titel oder Untertitel.

## Was die Plattformen sagen

Zuletzt geprüft: 2026-12-05. Plattformseiten ändern sich:

- **YouTube:** Laut [Shorts-Hilfeseite](https://support.google.com/youtube/answer/15424877) werden Videos, die nach den genannten Daten hochgeladen werden, ein **quadratisches oder vertikales** Seitenverhältnis haben und bis zu **drei Minuten** lang sind, als Shorts eingestuft. Eine weitere [Hilfeseite](https://support.google.com/youtube/answer/10059070) nennt 1080p als maximale Shorts-Auflösung.
- **TikTok-Anzeigen:** Die [Spezifikation für In-Feed-Auktionsanzeigen](https://ads.tiktok.com/resources/help/article/tiktok-auction-in-feed-ads) empfiehlt vertikales 9:16, mindestens 540 x 960 für Anzeigen, die keine Spark Ads sind. Das ist eine Werbespezifikation, keine Regel für normale Beiträge.
- **Instagram Reels über die API:** Die [Referenz zum Veröffentlichen](https://developers.facebook.com/documentation/instagram-platform/instagram-graph-api/reference/ig-user/media) empfiehlt 9:16, um Beschnitt oder Leerraum zu vermeiden, mit 23 bis 60 FPS. Beim Hochladen in der App gelten möglicherweise andere Grenzen.

Wir veröffentlichen keine Pixelwerte für „sichere Zonen“. Schaltflächen und Bildunterschriften verdecken je nach App und Format unterschiedliche Teile des Bildschirms, also schau dir die Vorschau auf einem echten Handy an.

## Option 1: im Browser mit dem Hochkant-Clipper

1. Öffne den [Hochkant-Clipper](/de/apps/vertical-clipper/) und wähle eine Videodatei von deinem Gerät. Links zu YouTube oder Social-Media-Beiträgen werden nicht angenommen.
2. Setze **Start** und **Ende** für den Clip. Er beginnt mit den ersten 30 Sekunden; du kannst bis zu 20 Clips anlegen.
3. Wähle unter **Bildausschnitt** die Option **Füllend zuschneiden** und verschiebe horizontale Position, vertikale Position und Zoom (bis 4-fach), oder wähle **Ganzes Bild mit unscharfem Hintergrund**.
4. Optional kannst du eine SRT- oder WebVTT-Datei anhängen. Die Zeitangaben zählen ab Clipbeginn, nutze also den Versatz, wenn deine Datei auf das ganze Video getaktet ist.
5. Wähle die Ausgabegröße, 720 x 1280 (Standard) oder 1080 x 1920, und drücke **Diesen Clip exportieren** oder **Alle exportieren**.
6. Lade jede Datei herunter und sieh sie dir an.

Das solltest du vorher wissen:

- Der Export läuft in **Echtzeit**: Ein einminütiger Clip dauert etwa eine Minute, und der Tab muss sichtbar bleiben.
- Die Zuschnittposition ist für jeden Clip fest; sie folgt keinen Gesichtern.
- Das Video wird neu kodiert, also geht etwas Qualität verloren.
- Das Ergebnis ist je nach Browser MP4 oder WebM; prüfe, ob dein Ziel das annimmt.
- Der gestrichelte Rahmen der sicheren Zone ist eine grobe Orientierung des Werkzeugs, keine Plattformvorgabe, und wird nicht exportiert.

## Option 2: mit FFmpeg

Diese drei Befehle liefen mit FFmpeg 8.1.2 und einem synthetischen Testvideo in 1920 x 1080, und jeder erzeugte eine Datei in 1080 x 1920. Die [Filter-Dokumentation](https://ffmpeg.org/ffmpeg-filters.html) erklärt jeden verwendeten Filter.

**Mittiger Zuschnitt:**

```bash
ffmpeg -i in.mp4 -vf "crop=ih*9/16:ih,scale=1080:1920,setsar=1" -c:v libx264 -c:a copy crop.mp4
```

**Ganzes Bild mit schwarzen Balken:**

```bash
ffmpeg -i in.mp4 -vf "scale=1080:1920:force_original_aspect_ratio=decrease,pad=1080:1920:(ow-iw)/2:(oh-ih)/2,setsar=1" -c:v libx264 -c:a copy bars.mp4
```

**Ganzes Bild über einer unscharfen Kopie:**

```bash
ffmpeg -i in.mp4 -vf "split[a][b];[a]scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,boxblur=20:2[bg];[b]scale=1080:1920:force_original_aspect_ratio=decrease[fg];[bg][fg]overlay=(W-w)/2:(H-h)/2,setsar=1" -c:v libx264 -c:a copy blur.mp4
```

Das Bild muss neu kodiert werden; `-c:a copy` lässt die [Tonspur unverändert](https://ffmpeg.org/ffmpeg.html). Kann dein Audioformat nicht in MP4, ersetze es durch `-c:a aac`. Füge vor dem Ausgabenamen `-ss 60 -t 30` ein, um 30 Sekunden ab der ersten Minutenmarke zu exportieren.

## Den Zuschnitt für ein außermittiges Motiv berechnen

Steht der Sprecher links der Mitte, gib seine Position als Zahl von 0 (linker Rand) bis 1 (rechter Rand) an. Dieses Skript mit reiner Standardbibliothek berechnet das Fenster und gibt den Befehl aus. Es braucht zum Laufen kein FFmpeg und öffnet kein Video.

```python
def even(x):
    return int(x // 2) * 2

def crop_window(sw, sh, centre=0.5, tw=1080, th=1920):
    """Largest 9:16 window; centre = subject position, 0 left .. 1 right."""
    if sw * th >= sh * tw:          # source is wider than the target
        w, h = even(sh * tw / th), even(sh)
    else:
        w, h = even(sw), even(sw * th / tw)
    x = even(min(max(centre * sw - w / 2, 0), sw - w))
    return w, h, x, (sh - h) // 2

def report(sw, sh, centre=0.5):
    w, h, x, y = crop_window(sw, sh, centre)
    kept = 100 * w * h / (sw * sh)
    return w, h, x, y, round(kept, 1), round(1080 / w, 2)

def fitted(sw, sh, tw=1080, th=1920):
    """Size of the whole picture placed inside the vertical frame."""
    k = min(tw / sw, th / sh)
    w, h = even(sw * k), even(sh * k)
    return w, h, round(100 * w * h / (tw * th), 1)

def command(src, sw, sh, centre, out="vertical.mp4"):
    w, h, x, y = crop_window(sw, sh, centre)
    vf = f"crop={w}:{h}:{x}:{y},scale=1080:1920,setsar=1"
    return ["ffmpeg", "-i", src, "-vf", vf, "-c:v", "libx264",
            "-c:a", "copy", out]

if __name__ == "__main__":
    for sw, sh in ((1280, 720), (1920, 1080), (3840, 2160)):
        w, h, x, y, kept, up = report(sw, sh)
        print(f"{sw}x{sh}: crop {w}x{h} at x={x}, keeps {kept}%, scale x{up}")
    print("fit 1920x1080:", fitted(1920, 1080))
    print(" ".join(command("in.mp4", 1920, 1080, 0.3)))

    assert crop_window(1920, 1080) == (606, 1080, 656, 0)
    assert crop_window(1920, 1080, 0.0)[2] == 0
    assert crop_window(1920, 1080, 1.0)[2] == 1920 - 606
    assert fitted(1920, 1080)[:2] == (1080, 606)
    assert crop_window(1080, 1920)[:2] == (1080, 1920)
```

Speichere es als `vertical.py` und führe `python3 vertical.py` aus. Unser Durchlauf gab aus:

```text
1280x720: crop 404x720 at x=438, keeps 31.6%, scale x2.67
1920x1080: crop 606x1080 at x=656, keeps 31.6%, scale x1.78
3840x2160: crop 1214x2160 at x=1312, keeps 31.6%, scale x0.89
fit 1920x1080: (1080, 606, 31.6)
ffmpeg -i in.mp4 -vf crop=606:1080:272:0,scale=1080:1920,setsar=1 -c:v libx264 -c:a copy vertical.mp4
```

Lies die Zahlen als Qualitätswarnung. Ein Zuschnitt aus 720p wird 2,67-fach vergrößert, aus 1080p 1,78-fach, während 4K verkleinert wird. Vergrößern fügt keine Details hinzu. Beim Einpassen belegt das ganze Bild nur 31,6 % des Hochformatrahmens, sein Text wird also klein.

## Fallstricke prüfen

- **Eingebrannte Untertitel** in der Quelle können durch den Zuschnitt abgeschnitten werden. Starte von einem sauberen Master und füge Untertitel nach dem Einpassen hinzu. Siehe [SRT-Untertitel erstellen](@guide:srt-subtitles).
- **Logos und Bauchbinden** an den Rändern verschwinden oder werden halbiert.
- **Schnelle Bewegungen** können das Bild verlassen. Sieh dir den ganzen Clip an, nicht nur das Vorschaubild.
- **Der Ton** wird durch das Einpassen nicht besser. Prüfe ihn mit [unserem Ratgeber zur Lautheit](@guide:audio-loudness).
- **Rechte.** Verwende nur Material und Musik, die dir gehören oder die du nutzen darfst.

Ein guter Clip braucht außerdem einen Anfang, der für sich allein verständlich ist. Zur Planung lies [KI für YouTuber](@guide:ai-for-youtube-creators), [kostenlose KI-Video-Tools](@guide:free-ai-video-tools) und die [Checkliste für den kostenlosen KI-Workflow](@res:free-workflow). Bevor du etwas mit synthetischen Stimmen oder Bildern veröffentlichst, sieh dir an, wie wir mit der [Kennzeichnung von KI-Inhalten](@page:ai) umgehen.

## Zur Vertiefung

**Warum gerade Zahlen.** Das Skript rundet Größen und Versätze auf gerade Werte ab, eine sichere Wahl für das verbreitete Pixelformat 4:2:0. Dadurch ist das Fenster 606 Pixel breit statt exakt 607,5, eine sehr leichte Streckung beim Skalieren auf 1080 x 1920.

**Pixel-Seitenverhältnis.** `setsar=1` kennzeichnet die Pixel als quadratisch, damit Player das Ergebnis nicht strecken. In unserem Zuschnitttest meldete die Analyse ein Anzeigeverhältnis von 9:16.

**Wie das Browser-Werkzeug aufnimmt.** Es spielt deine Datei ab, zeichnet jedes Bild auf eine Canvas und nimmt diese Canvas samt Ton mit MediaRecorder auf, mit angeforderten Werten von 8 Mbps bei 1080p und 5 Mbps bei 720p. Die tatsächliche Kodierung bestimmt der Browser.

**Bewegte Motive.** Keine der Methoden hier verfolgt ein Gesicht. Das Aufteilen in Clips ist der manuelle Ersatz. Für fortlaufende Bewegung nutze einen Videoeditor mit Keyframes.

**Grenzen unseres Tests.** Wir haben die Ausgabemaße an synthetischem Material geprüft. Wir haben weder die Bildqualität verglichen noch gedreht gespeicherte Handydateien oder HDR-Quellen getestet, und wir haben die Ergebnisse auf keine Plattform hochgeladen.

## Häufige Fragen

### Reicht quadratisches 1:1 für Shorts?

Die YouTube-Seite zählt quadratische oder vertikale Videos bis drei Minuten. Ein Quadrat füllt aber keinen hohen Handybildschirm.

### Soll ich 720 x 1280 oder 1080 x 1920 exportieren?

Nimm 1080 x 1920, wenn deine Quelle genug Details hat und dein Gerät flüssig aufnehmen kann; sonst probiere 720 x 1280.

### Lädt der Hochkant-Clipper mein Video hoch?

Nein. Es wird innerhalb des Browser-Tabs gelesen, abgespielt und aufgenommen.

### Kann ich das Video stattdessen um 90 Grad drehen?

Dann sehen die Zuschauer alles seitlich. Drehe nur, wenn das Material hochkant gefilmt und quer gespeichert wurde.

### Bekomme ich Untertitel, ohne sie zu tippen?

Das [Untertitel-Studio](/de/apps/subtitle-studio/) kann in deinem Browser einen Entwurf aus Sprache erstellen. Lies ihn, bevor du ihn einbrennst.
