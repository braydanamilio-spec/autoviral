---
id: screen-recording
title: Den Bildschirm mit Stimme kostenlos aufnehmen
seo_title: Den Bildschirm mit Stimme kostenlos aufnehmen
description: Nimm deinen Bildschirm mit Stimme kostenlos auf und behebe die üblichen Probleme: kein Ton, kein Systemton, blockierte Berechtigung, Ruckler, Formate.
order: 227
category: workflows
tags: Bildschirmaufnahme|Video|Audio
tagkeys: video|audio
flow: Quelle wählen>Mikrofon erlauben>Kurzer Test>Aufnehmen>Ton prüfen>Herunterladen
glance: Kosten=kostenlos, im System oder Browser eingebaut|Braucht=einen Browser, der den Bildschirm erfassen kann|Pflicht=ein kurzer Test vor dem echten Durchlauf
anchors: Bildschirm mit Stimme kostenlos aufnehmen|Bildschirmaufnahme ohne Ton|kostenloser Bildschirmrekorder mit Mikrofon|Bildschirm und Ton aufnehmen
sources: MDN: getDisplayMedia|https://developer.mozilla.org/en-US/docs/Web/API/MediaDevices/getDisplayMedia;;MDN: MediaRecorder.isTypeSupported|https://developer.mozilla.org/en-US/docs/Web/API/MediaRecorder/isTypeSupported_static;;Apple Support: Bildschirm am Mac aufnehmen|https://support.apple.com/en-us/102618;;Apple Support: Berechtigung für Bildschirm- und Systemton|https://support.apple.com/guide/mac-help/control-access-screen-system-audio-recording-mchld6aa7d23/mac;;Apple Support: Bildschirm am iPhone aufnehmen|https://support.apple.com/en-us/102653;;Microsoft Support: Snipping Tool|https://support.microsoft.com/en-us/windows/use-snipping-tool-to-capture-screenshots-00246869-1843-655f-f220-97299b865f6b;;Chrome-Hilfe: Kamera- und Mikrofonberechtigungen|https://support.google.com/chrome/answer/2693767;;Matroska: Codec-IDs|https://www.matroska.org/technical/codec_specs.html;;MP4 Registration Authority: Handler|https://mp4ra.org/registered-types/handlers;;FFmpeg: ffprobe-Dokumentation|https://ffmpeg.org/ffprobe.html
related: compress-video, audio-loudness, denoise-audio, ai-for-youtube-creators
level: Einsteiger
value: Eine Liste von Lösungen nach Symptom für stumme oder fehlgeschlagene Bildschirmaufnahmen plus ein getestetes Skript mit der Standardbibliothek, das in der Datei nach einer Tonspur sucht.
format: troubleshooting
opening: situation
date: 2027-02-19
publish_at: 2027-02-19T09:00
verified: 2026-12-05
code_test: run
approved: 2026-12-05 owner standing rule 2026-12-04: web articles publish when QA passes; translation reviewed by a separate AI agent (owner decision 2026-12-05 relayed by coordinating session: no native review)
---

Du willst eine Lektion erklären oder einen Fehler zeigen und drückst auf Aufnahme. Dann läuft das Video stumm ab. Um deinen Bildschirm mit deiner Stimme kostenlos im Browser aufzunehmen, öffne den [Bildschirmrekorder](/de/apps/screen-recorder/), lass **Mikrofon aufnehmen** angehakt, drücke **Aufnahme starten**, wähle Bildschirm, Fenster oder Tab und erlaube das Mikrofon. Nimm zehn Sekunden auf, drücke **Stopp** und spiele sie vor dem echten Durchlauf ab.

## Einen Rekorder wählen

| Wo du bist | Kostenlose Option | Stimme |
| --- | --- | --- |
| Desktop-Browser | [Bildschirmrekorder](/de/apps/screen-recorder/) | Mikrofon-Kästchen, standardmäßig angehakt |
| Mac | [Screenshot-Symbolleiste](https://support.apple.com/en-us/102618), Shift-Command-5 | Unter „Optionen“ ein Mikrofon wählen |
| Windows | [Snipping Tool](https://support.microsoft.com/en-us/windows/use-snipping-tool-to-capture-screenshots-00246869-1843-655f-f220-97299b865f6b), Windows-Taste + Shift + R | Die von uns gelesene Hilfeseite beschreibt keine Audioeinstellungen, also teste es |
| iPhone | [Bildschirmaufnahme im Kontrollzentrum](https://support.apple.com/en-us/102653) | Aufnahme gedrückt halten, Mikrofon einschalten |

Die Menüs unterscheiden sich zwischen Systemversionen. Folge der verlinkten Seite, wenn deines anders aussieht. Das Web-Tool kann den Bildschirm auf iPhone oder iPad nicht erfassen, weil diese Browser Webseiten keine Bildschirmaufnahme anbieten.

## Mit dem Browser-Tool aufnehmen

1. Stelle **Was aufnehmen** auf Bildschirm, Fenster oder Tab.
2. Lass **Mikrofon aufnehmen** für deine Stimme angehakt.
3. **Bildschirm- oder Tab-Ton aufnehmen** ist ebenfalls angehakt. Entferne den Haken, wenn du nur deine Stimme willst.
4. Setze den Haken bei **Webcam-Overlay**, wenn dein Gesicht in einer Ecke erscheinen soll, und wähle dann Ecke, Größe und Form.
5. Behalte den Countdown von drei Sekunden oder wähle einen anderen.
6. Drücke **Aufnahme starten**, wähle, was du teilst, und erlaube die Berechtigungsabfragen.
7. Drücke **Stopp**, spiele das Ergebnis ab und drücke **Herunterladen**.

Wenn du die Freigabe über die eigene Steuerung des Browsers beendest, endet auch die Aufnahme. Lade sie herunter, bevor du die Seite schließt, weil die Aufnahme im Arbeitsspeicher liegt. **Mit Beispiel testen** erstellt eine kurze Aufnahme mit gezeichneter Animation und einem Ton, ohne Berechtigungsabfragen. So erfährst du, ob dein Browser überhaupt aufnehmen kann.

## Lösung: keine Stimme zu hören

- Prüfe, ob **Mikrofon aufnehmen** angehakt war, bevor du auf Start gedrückt hast. Das Kästchen ist während der Aufnahme gesperrt.
- Prüfe die Website-Berechtigung des Browsers. In Chrome lautet der [dokumentierte Pfad](https://support.google.com/chrome/answer/2693767) Einstellungen, Datenschutz und Sicherheit, Website-Einstellungen, dann Mikrofon.
- Prüfe, ob dein System das Mikrofon verwendet, in das du sprichst. Stattdessen kann ein eingestecktes Headset oder ein Webcam-Mikrofon ausgewählt sein.
- Schließe Anruf-Apps, die das Gerät belegen könnten, und versuche es erneut.
- Wenn die Seite meldet, der Zugriff sei blockiert, erlaube ihn und drücke erneut auf Start. Wenn sie meldet, kein Mikrofon gefunden zu haben, schließe eines an.

Das Tool fordert das Mikrofon mit eingeschalteter Echounterdrückung und Rauschunterdrückung an. Das sind Anfragen an den Browser, der entscheidet, was er anwenden kann.

## Lösung: kein Computerton

Deine Stimme und der Ton des Computers sind zwei getrennte Quellen. Ob die zweite angeboten werden kann, entscheidet der Browser. [MDN](https://developer.mozilla.org/en-US/docs/Web/API/MediaDevices/getDisplayMedia) erklärt, dass eine Tonspur nur enthalten ist, wenn Audio für das, was du zum Teilen ausgewählt hast, unterstützt wird und verfügbar ist.

Suche also im Freigabefenster nach einem Schalter zum Teilen des Tons. Teile statt des ganzen Bildschirms einen Browser-Tab, wenn der Ton von einer Webseite kommt. Wenn kein geteilter Ton ankommt, zeigt das Tool eine Warnung, dass die Aufnahme ihn nicht enthalten wird. Lies diese Warnung, bevor du zwanzig Minuten lang redest.

Wenn der Browser zwei Quellen nicht mischen kann, nimmt das Tool nur das Mikrofon auf und sagt das. Wenn er es kann, mischt es beide in eine Spur. Danach kannst du sie nicht neu gewichten, stelle also die Lautstärke des anderen Tons niedrig genug ein, dass deine Stimme klar bleibt.

## Lösung: die Aufnahme startet nicht

| Symptom | Wahrscheinliche Ursache | Was du versuchen kannst |
| --- | --- | --- |
| Meldung „abgebrochen oder blockiert“ | Du hast das Freigabefenster geschlossen, oder das System blockiert es | Erneut auf Start drücken; Systemberechtigung prüfen |
| Auf dem Mac nichts zur Auswahl | Dem Browser fehlt die Bildschirmberechtigung | Apple-Menü, Systemeinstellungen, Datenschutz & Sicherheit, [Screen & System Audio Recording](https://support.apple.com/guide/mac-help/control-access-screen-system-audio-recording-mchld6aa7d23/mac) (englische Bezeichnung) |
| Start-Schaltfläche ausgegraut | Dem Browser fehlt eine nötige Funktion | Hinweis über den Bedienelementen lesen; einen anderen aktuellen Browser probieren |
| Webcam-Overlay abgelehnt | Canvas-Aufnahme oder Kamera nicht verfügbar | Overlay abwählen und nur den Bildschirm aufnehmen |
| „Keine Kamera und kein Mikrofon gefunden“ | Gerät fehlt | Gerät anschließen oder die Option abwählen |

Die Bildschirmfreigabe muss durch einen Klick beginnen, und du musst sie jedes Mal erteilen. So ist die Browser-Schnittstelle gebaut, das ist kein Fehler.

## Lösung: das Video ruckelt oder wirkt seltsam

Mit Webcam-Overlay zeichnet das Tool beide Bilder etwa 30-mal pro Sekunde auf eine Canvas. Ein verborgener oder minimierter Tab kann Bilder verlieren, mach also einen kurzen Test mit deinen echten Fenstern. Ohne das Overlay gibt es keinen Canvas-Schritt. Mit dem Overlay ist das kombinierte Bild außerdem auf 1920 Pixel an der längsten Seite begrenzt.

Die Datei kann WebM oder MP4 sein. Das Tool probiert Formate in fester Reihenfolge, WebM zuerst, und behält das erste, das der Browser als unterstützt meldet. Eine [Unterstützungszusage ist keine Garantie](https://developer.mozilla.org/en-US/docs/Web/API/MediaRecorder/isTypeSupported_static), dass die Aufnahme gelingt. Manche Player können in einer frisch aufgenommenen Datei nicht spulen. Wenn ein Schnittprogramm sie ablehnt, kann Konvertieren oder [das Video komprimieren](@guide:compress-video) helfen; behalte das Original.

## Prüfen, ob die Datei eine Tonspur hat

Stille hat zwei verschiedene Bedeutungen. Die Datei hat vielleicht gar keine Tonspur, oder sie hat eine Spur, die nichts aufgezeichnet hat. Dieses Skript mit der Standardbibliothek sucht nach Spurmarkern in WebM- und MP4-Dateien. Es nutzt [Matroska-Codec-IDs](https://www.matroska.org/technical/codec_specs.html) und die [MP4-Handler-Codes](https://mp4ra.org/registered-types/handlers) `vide` und `soun`.

```python
VIDEO_IDS = (b"V_VP8", b"V_VP9", b"V_AV1", b"V_MPEG4/ISO/AVC")
AUDIO_IDS = (b"A_OPUS", b"A_VORBIS", b"A_AAC")

def tracks(data):
    """Return (container, set of track kinds) found in the bytes of a recording."""
    kinds = set()
    if data[:4] == b"\x1a\x45\xdf\xa3":
        if any(x in data for x in VIDEO_IDS):
            kinds.add("video")
        if any(x in data for x in AUDIO_IDS):
            kinds.add("audio")
        return "webm/mkv", kinds
    if data[4:8] == b"ftyp":
        i = data.find(b"hdlr")
        while i != -1:
            handler = data[i + 12:i + 16]
            if handler == b"vide":
                kinds.add("video")
            elif handler == b"soun":
                kinds.add("audio")
            i = data.find(b"hdlr", i + 4)
        return "mp4/mov", kinds
    return "unknown", kinds

def report(data):
    kind, found = tracks(data)
    return f"{kind}: " + (" + ".join(sorted(found)) or "no tracks recognised")

# Tiny made-up byte strings that imitate the markers; they are not playable files.
webm = b"\x1a\x45\xdf\xa3....V_VP9....A_OPUS...."
silent = b"\x1a\x45\xdf\xa3....V_VP8...."
box = b"hdlr" + bytes(8)
mp4 = bytes(4) + b"ftypisom...." + box + b"vide...." + box + b"soun"

for sample in (webm, silent, mp4, b"hello"):
    print(report(sample))

assert tracks(webm) == ("webm/mkv", {"video", "audio"})
assert tracks(silent) == ("webm/mkv", {"video"})
assert tracks(mp4) == ("mp4/mov", {"video", "audio"})
assert tracks(b"hello") == ("unknown", set())
```

Speichere es als `tracks.py` und führe `python3 tracks.py` aus. Als wir diesen Block ausführten, gab er aus:

```text
webm/mkv: audio + video
webm/mkv: video
mp4/mov: audio + video
unknown: no tracks recognised
```

Für deine eigene Datei ersetze alles ab dem Kommentar zu den Beispielen nach unten durch `print(report(open("recording.webm", "rb").read()))`. Es liest die ganze Datei in den Arbeitsspeicher. Es ist eine schnelle Suche nach Markern, kein vollständiger Parser, kann also andere Codecs übersehen oder zufällig Bytes treffen. Für eine gründliche Antwort listet [ffprobe mit `-show_streams`](https://ffmpeg.org/ffprobe.html) jeden Stream auf.

Keine Tonspur heißt, dass die Quelle nie erfasst wurde: Geh zurück zu den Berechtigungen und Häkchen. Eine stumme Spur deutet auf das falsche oder ein stummgeschaltetes Mikrofon hin.

## Vor dem echten Durchlauf

Schließe Benachrichtigungen und alles Private. Eine Aufnahme des ganzen Bildschirms erfasst, was auch immer erscheint, bevorzuge also ein Fenster oder einen Tab. Zeige keine Passwörter oder Schlüssel. Sag den Menschen Bescheid, wenn ihre Stimme oder ihr Gesicht aufgenommen wird. Unsere [Datenschutzerklärung](@page:privacy) behandelt diese Website, und die [Checkliste zur sicheren KI-Nutzung](@res:safety) hilft, wenn du die Datei später an einen KI-Dienst schickst.

Danach willst du vielleicht [die Lautheit angleichen](@guide:audio-loudness), [Hintergrundgeräusche verringern](@guide:denoise-audio) oder [die Aufnahme in Text umwandeln](@guide:transcribe-audio). Zum Veröffentlichen siehe [KI für YouTuber](@guide:ai-for-youtube-creators) und die [Checkliste für kostenlose Workflows](@res:free-workflow).

## Zur Vertiefung

**Warum der Zähler weiterläuft.** Das Tool steuert Zeitanzeige und Overlay-Zeichnen über einen Hintergrund-Worker, weil Seiten-Timer in verborgenen Tabs gedrosselt werden. Das hilft, verspricht aber keine volle Bildrate.

**Arbeitsspeicher.** Der Rekorder sammelt jede Sekunde Daten und baut am Ende eine Datei. Lange Aufnahmen brauchen mehr Speicher. Nimm Wichtiges in Teilen auf.

**Was gemerkt wird.** Das Tool speichert deine Häkchen und Menüwahlen auf deinem Gerät. Die Aufnahme speichert es dort nicht.

## Häufige Fragen

### Wird meine Bildschirmaufnahme hochgeladen?

Nein. Sie bleibt im Arbeitsspeicher der Seite, bis du sie herunterlädst.

### Kann ich nur meine Stimme aufnehmen?

Ja. Stelle **Was aufnehmen** auf **Nur Mikrofon**.

### Kann ich pausieren?

Ja, wenn der Rekorder des Browsers das unterstützt. Nutze **Pause** und dann **Fortsetzen**.

### Kann ich mit dieser Seite einen Handybildschirm aufnehmen?

Nicht auf iPhone oder iPad, und viele andere mobile Browser bieten auch keine Bildschirmaufnahme. Nutze den Rekorder des Telefons.
