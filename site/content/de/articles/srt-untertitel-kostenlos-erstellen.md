---
id: srt-subtitles
title: SRT-Untertitel kostenlos erstellen und reparieren
seo_title: SRT-Untertitel kostenlos erstellen und reparieren
description: SRT-Untertitel kostenlos per Spracherkennung im Browser erstellen und falsche Wörter, lange Zeilen und Timing mit Python-Prüfer reparieren.
order: 205
category: workflows
tags: SRT-Untertitel|Spracherkennung|Video
tagkeys: subtitles|speech-to-text|video
flow: Transkribieren>Wörter korrigieren>Zeilenlänge korrigieren>Timing korrigieren>Prüfen>Hochladen
glance: Kosten=kostenlos, läuft im Browser|Datei=reine UTF-8-.srt|Pflicht=jede Zeile selbst lesen
anchors: SRT-Untertitel erstellen|SRT Generator kostenlos|Untertitel Timing korrigieren|Spracherkennung Untertitel
sources: YouTube Help: supported subtitle files|https://support.google.com/youtube/answer/2734698;;Netflix: Timed Text general requirements|https://partnerhelp.netflixstudios.com/hc/en-us/articles/215758617-Timed-Text-Style-Guide-General-Requirements;;Netflix: English (USA) timed text style guide|https://partnerhelp.netflixstudios.com/hc/en-us/articles/217350977-English-USA-Timed-Text-Style-Guide;;OpenAI Whisper model card|https://github.com/openai/whisper/blob/main/model-card.md;;MDN: WebVTT format|https://developer.mozilla.org/en-US/docs/Web/API/WebVTT_API/Web_Video_Text_Tracks_Format;;YouTube Help: add subtitles|https://support.google.com/youtube/answer/2734796
related: free-ai-video-tools, ai-for-youtube-creators, youtube-subtitles-fix, free-workflow, ai-meeting-notes
level: Einsteiger
value: Ein getestetes Skript nur mit der Standardbibliothek, das Überschneidungen und schwer lesbare Untertitel findet und Zeiten verschiebt, plus eine Reparaturtabelle nach Symptomen.
format: troubleshooting-walkthrough
opening: direct-answer
date: 2026-12-30
publish_at: 2026-12-30T09:00
verified: 2026-12-05
code_test: run
approved: 2026-12-05 owner standing rule 2026-12-04: web articles publish when QA passes; translation reviewed by a separate AI agent (owner decision 2026-12-05 relayed by coordinating session: no native review)
---

Um SRT-Untertitel kostenlos zu erstellen, öffne das [Untertitel-Studio](/de/apps/subtitle-studio/), füge unter „Auto-Untertitel aus Audio oder Video“ dein Video oder Audio hinzu, wähle die gesprochene Sprache, klicke auf **Untertitel erstellen**, korrigiere den Text im Eingabefeld und lade die `.srt`-Datei herunter. Die Spracherkennung (Whisper) läuft in deinem Browser: Das Modell wird heruntergeladen, deine Aufnahme wird nicht hochgeladen. Der Entwurf muss trotzdem von einem Menschen gelesen werden.

## Was in einer SRT-Datei steht

Eine SRT-Datei ist reiner Text. Jeder Untertitel (ein „Cue“) hat eine Nummer, einen Zeitbereich, eine oder mehrere Textzeilen und danach eine Leerzeile:

```text
1
00:00:01,000 --> 00:00:03,500
Hello and welcome.

2
00:00:03,600 --> 00:00:06,000
Today we make subtitles.
```

Die Zeit besteht aus Stunden, Minuten, Sekunden, dann einem **Komma** und Millisekunden. Die [Hilfeseite von YouTube](https://support.google.com/youtube/answer/2734698) führt SubRip (.srt) unter den Basisformaten auf, sagt, dass die Datei reines UTF-8 sein muss und dass Stil-Markup nicht erkannt wird. WebVTT ist ein enger Verwandter, beginnt aber mit der Zeile `WEBVTT` und nutzt einen [Punkt vor den Millisekunden](https://developer.mozilla.org/en-US/docs/Web/API/WebVTT_API/Web_Video_Text_Tracks_Format). `.vtt` in `.srt` umzubenennen, konvertiert die Datei also nicht.

## Den ersten Entwurf erstellen

Zwei unserer kostenlosen Werkzeuge können eine SRT erzeugen. Welches du nimmst, hängt davon ab, was du als Nächstes vorhast.

| | [Sprache zu Text](/de/apps/speech-to-text/) | [Untertitel-Studio](/de/apps/subtitle-studio/) |
| --- | --- | --- |
| Eingabe | Audiodatei, Videodatei oder Mikrofon | Audio- oder Videodatei oder vorhandene .srt, .vtt, .ass |
| Zeitquelle | Segment-Zeitstempel von Whisper | Wort-Zeitstempel von Whisper, zu Cues gruppiert |
| Modelle | tiny (etwa 44 MB), base (etwa 80 MB) | tiny (etwa 41 MB), base (etwa 77 MB) |
| Downloads | .txt, .srt, .vtt | SRT, WebVTT, ASS |
| Zeilenlänge steuerbar | Nein | 32, 37, 42 Zeichen oder aus; 1 oder 2 Zeilen |
| Am besten für | Ein Transkript mit schneller Untertiteldatei | Untertitel, die du reparieren willst |

Schritte im Untertitel-Studio:

1. Scrolle zum Abschnitt für Auto-Untertitel und füge deine Datei hinzu.
2. Wähle ein Modell. Probiere zuerst base, wenn dein Gerät das schafft, und tiny, wenn es zu langsam ist.
3. Wähle die gesprochene Sprache statt der automatischen Erkennung, wenn du sie kennst.
4. Klicke auf **Untertitel erstellen** und warte. Beim ersten Lauf wird das Modell heruntergeladen.
5. Die Cues erscheinen im Eingabefeld. Das Ausgabefeld darunter folgt deinen Änderungen.
6. Klicke auf **Herunterladen**.

Eine Falle in „Sprache zu Text“: Die Schaltflächen für `.srt` und `.vtt` bauen die Datei aus den erkannten Segmenten, **nicht** aus dem Transkriptfeld. Wörter, die du dort korrigierst, landen im kopierten Text und in der `.txt`-Datei, aber nicht in der Untertiteldatei. Um Untertitel zu korrigieren, lade die SRT herunter, öffne sie im Untertitel-Studio und bearbeite sie dort.

## Die Wörter korrigieren

Die [Whisper-Modellkarte](https://github.com/openai/whisper/blob/main/model-card.md) warnt, dass das Modell Text schreiben kann, der nie gesprochen wurde, sich wiederholen kann und bei manchen Sprachen, Akzenten und Dialekten weniger genau ist. Spiele also das Video ab und lies mit. Achte besonders auf:

- Namen, Produktnamen und Fachbegriffe;
- Zahlen, Preise, Datumsangaben und Verneinungen („kann“ gegenüber „kann nicht“);
- Sätze, die während Stille oder Musik auftauchen;
- dieselbe Wendung mehrfach hintereinander.

Soll ein Chatbot bei der Zeichensetzung helfen, verlange, dass Zahlen und Zeitbereiche unverändert bleiben, und lass danach den Prüfer unten laufen. Füge keine privaten Aufnahmen in einen Dienst ein, den du nicht geprüft hast.

## Zeilenlänge und Lesegeschwindigkeit korrigieren

Netflix veröffentlicht Lieferregeln für eigene Produktionen. Sie sind ein nützlicher Maßstab, kein Gesetz für deinen Kanal. Die [allgemeinen Anforderungen](https://partnerhelp.netflixstudios.com/hc/en-us/articles/215758617-Timed-Text-Style-Guide-General-Requirements) erlauben höchstens zwei Zeilen und eine Cue-Dauer von fünf Sechstel Sekunden bis 7 Sekunden. Der [englische Styleguide](https://partnerhelp.netflixstudios.com/hc/en-us/articles/217350977-English-USA-Timed-Text-Style-Guide) legt 42 Zeichen pro Zeile und bis zu 20 Zeichen pro Sekunde für Programme für Erwachsene fest.

Das Untertitel-Studio nutzt standardmäßig 42 Zeichen und 2 Zeilen. Ein Cue, der nicht passt, wird in mehrere Cues geschnitten, und ohne Wort-Zeitstempel wird die Zeit im Verhältnis zur Zeichenzahl verteilt. Prüfe die neuen Schnittpunkte nach Gehör. Das Werkzeug repariert keinen Cue, der zu schnell zum Lesen ist: Kürze den Satz oder verlängere den Cue.

## Das Timing korrigieren

| Symptom | Wahrscheinliche Ursache | Reparatur |
| --- | --- | --- |
| Jede Zeile ist um denselben Betrag zu spät | Konstanter Versatz, etwa ein entferntes Intro | Negative Zahl bei **Verschieben** |
| Jede Zeile ist um denselben Betrag zu früh | Am Anfang wurde etwas ergänzt | Positive Zahl bei **Verschieben** |
| Erst gut, später immer schlimmer | Andere Bildrate oder Wiedergabegeschwindigkeit | Alle Zeiten mit einem Faktor strecken |
| Ein Abschnitt liegt nach einem Schnitt daneben | Das Video wurde geschnitten | Ab dem Schnitt neu timen oder neu transkribieren |
| Zwei Cues gleichzeitig auf dem Bildschirm | Überlappende Zeiten | Den ersten beenden, bevor der nächste beginnt |
| Seltsame Zeichen | Falsche Textkodierung | Als UTF-8 speichern |

**Verschieben** wird in Sekunden angegeben. Plus lässt Untertitel später erscheinen, Minus früher, und Zeiten gehen nie unter null.

Das Menü für die Bildrate multipliziert jede Zeit mit einem festen Verhältnis. Der Eintrag „23.976 → 25“ multipliziert mit etwa 1,0427, wodurch die Zeiten später werden. „25 → 23.976“ multipliziert mit etwa 0,959. Verlass dich nicht allein auf die Beschriftung: Teste nach der Wahl eine Zeile nahe dem **Ende** des Videos. Hat sich die Abweichung verdoppelt, nimm den entgegengesetzten Eintrag.

## Die Datei mit Python prüfen

Die Werkzeuge oben melden weder Überschneidungen noch Lesegeschwindigkeit. Dieses Skript nutzt nur die Standardbibliothek, braucht kein Netzwerk und verschiebt oder streckt außerdem Zeiten.

```python
import re

TIME = re.compile(r"(\d\d):([0-5]\d):([0-5]\d),(\d{3})")

def to_ms(text):
    m = TIME.fullmatch(text.strip())
    if not m:
        raise ValueError("bad time: " + text)
    h, mi, s, ms = map(int, m.groups())
    return (h * 3600 + mi * 60 + s) * 1000 + ms

def to_text(ms):
    h, ms = divmod(max(0, ms), 3600000)
    m, ms = divmod(ms, 60000)
    s, ms = divmod(ms, 1000)
    return f"{h:02}:{m:02}:{s:02},{ms:03}"

def parse(srt):
    srt = srt.lstrip("﻿").replace("\r\n", "\n").strip()
    cues = []
    for block in re.split(r"\n(?:[ \t]*\n)+", srt):
        lines = block.split("\n")
        if len(lines) < 3 or "-->" not in lines[1]:
            raise ValueError("bad block: " + lines[0])
        start, end = lines[1].split("-->")
        cues.append((to_ms(start), to_ms(end), lines[2:]))
    return cues

def check(cues):
    problems, last_end = [], 0
    for n, (start, end, lines) in enumerate(cues, 1):
        length = end - start
        chars = sum(len(x) for x in lines)
        if length <= 0:
            problems.append((n, "end is not after start"))
        else:
            if length < 833 or length > 7000:
                problems.append((n, "duration outside 5/6 to 7 s"))
            if chars * 1000 / length > 20:
                problems.append((n, "over 20 characters per second"))
        if start < last_end:
            problems.append((n, "overlaps an earlier cue"))
        if len(lines) > 2 or any(len(x) > 42 for x in lines):
            problems.append((n, "over 2 lines or 42 characters"))
        last_end = max(last_end, end)
    return problems

def retime(cues, shift_ms=0, factor=1.0):
    def f(t):
        return max(0, round(t * factor) + shift_ms)
    return [(f(a), f(b), lines) for a, b, lines in cues]

def write(cues):
    blocks = []
    for n, (a, b, lines) in enumerate(cues, 1):
        head = f"{n}\n{to_text(a)} --> {to_text(b)}\n"
        blocks.append(head + "\n".join(lines))
    return "\n\n".join(blocks) + "\n"

SAMPLE = """1
00:00:01,000 --> 00:00:03,500
Hello and welcome.

2
00:00:03,200 --> 00:00:03,700
Today we make subtitles.

3
00:00:05,000 --> 00:00:08,000
This single line is far too long to be read comfortably on a phone.
"""

cues = parse(SAMPLE)
for number, problem in check(cues):
    print(f"cue {number}: {problem}")
later = retime(cues, shift_ms=1500)
print(write(later[:1]), end="")

assert check(cues) == [
    (2, "duration outside 5/6 to 7 s"),
    (2, "over 20 characters per second"),
    (2, "overlaps an earlier cue"),
    (3, "over 20 characters per second"),
    (3, "over 2 lines or 42 characters"),
]
assert to_text(later[0][0]) == "00:00:02,500"
assert retime(cues, shift_ms=-2000)[0][0] == 0
assert parse(write(cues)) == cues
assert to_text(retime(cues, factor=25 / 23.976)[2][0]) == "00:00:05,214"
```

Speichere es als `srtcheck.py` und starte `python3 srtcheck.py`. Als wir diesen Block ausgeführt haben, gab er aus:

```text
cue 2: duration outside 5/6 to 7 s
cue 2: over 20 characters per second
cue 2: overlaps an earlier cue
cue 3: over 20 characters per second
cue 3: over 2 lines or 42 characters
1
00:00:02,500 --> 00:00:05,000
Hello and welcome.
```

Um es auf deine eigene Datei anzuwenden, ersetze `SAMPLE` durch `open("video.srt", encoding="utf-8-sig").read()`, lösche die `assert`-Zeilen (sie beschreiben das Beispiel) und speichere das Ergebnis mit `open("fixed.srt", "w", encoding="utf-8").write(write(retime(cues, shift_ms=1500)))` in eine neue Datei. Ohne `encoding` scheitern manche Systeme (oft Windows) an Text mit Umlauten oder Akzenten oder speichern ihn in der falschen Kodierung. Behalte das Original.

Der Parser ist absichtlich streng: Er bricht bei einer fehlenden Leerzeile oder einem Punkt statt Komma ab. Ein toleranteres Leseprogramm überspringt so einen Cue womöglich stillschweigend, deshalb ist ein lauter Fehler hier nützlicher. Die Cue-Nummern in seinem Bericht zählen vom Anfang der Datei.

## Auf YouTube hochladen

In YouTube Studio sind [die dokumentierten Schritte](https://support.google.com/youtube/answer/2734796): **Untertitel** (Subtitles) öffnen, Video wählen, Sprache hinzufügen, auf **Hinzufügen** (Add) klicken, **Datei hochladen** (Upload file) wählen, **Mit Timing** (With timing) auswählen, auf **Weiter** (Continue) klicken, Datei auswählen und speichern. Sieh dir das Video danach mit eingeschalteten Untertiteln an.

Wenn du auch das Video selbst bearbeitest, helfen dir kostenlose KI-Videotools, [KI für YouTuber](@guide:ai-for-youtube-creators) und ein [Workflow mit kostenlosen KI-Tools](@guide:free-workflow). Für Mitschnitte von Gesprächen deckt [KI-Meeting-Protokoll](@guide:ai-meeting-notes) die Zusammenfassung ab, und [was Tokens sind](@guide:tokens) erklärt, wie Modelle Text in Stücke zerlegen.

## Vertiefung

**Wie die Zeitstempel entstehen.** Beide Werkzeuge dekodieren das Audio im Browser auf 16 kHz und transkribieren es in 30-Sekunden-Fenstern mit Überlappung. „Sprache zu Text“ fordert von Whisper Segment-Zeitstempel an. Das Untertitel-Studio fordert Wort-Zeitstempel an und beginnt dann einen neuen Cue bei einer Pause, nach satzbeendenden Zeichen, nach einer Höchstdauer oder wenn der Text nicht mehr passt. Das sind Schätzungen des Modells, also kann ein Cue etwas vor oder nach der Stimme beginnen.

**Wort-Zeitstempel bleiben in SRT nicht erhalten.** SRT speichert nur den Zeitbereich des Cues. Nach den Auto-Untertiteln arbeitet das Studio mit dem SRT-Text im Eingabefeld, deshalb sollte eine daraus erzeugte Karaoke-ASS Wort für Wort geprüft werden.

**Stereodateien.** Die Werkzeuge mitteln die ersten beiden Kanäle. Liegt eine Person auf einem sehr leisen Kanal, korrigiere die Tonmischung vor dem Transkribieren.

**Modellwahl.** Das [Whisper-Repository](https://github.com/openai/whisper) führt größere Modelle als tiny und base auf und sagt, dass die Leistung je nach Sprache stark schwankt. Die Browser-Werkzeuge bieten nur die beiden kleinen. Ist der Entwurf schlecht, ist ein größeres, lokal ausgeführtes Modell eine Option, auf Kosten von Einrichtung und Arbeitsspeicher.

**Grenzen des Prüfers.** Er kann nicht erkennen, ob die Wörter stimmen oder ein Cue zur Stimme passt. Er zählt Zeichen als Python-Codepunkte, also normalisiere zerlegten Text mit Akzenten (NFC) vorher.

## Häufige Fragen

### Kann ich Untertitel erstellen, ohne mein Video hochzuladen?

Ja. Bei beiden Werkzeugen wird die Aufnahme auf deinem Gerät verarbeitet. Nur die Modell- und Laufzeitdateien werden heruntergeladen.

### Sind die Untertitel ins Bild eingebrannt?

Nein. Du erhältst eine separate Datei. Das Untertitel-Studio kann keine Untertitel ins Video einbrennen; importiere die Datei bei Bedarf in einen Videoeditor.

### SRT oder VTT?

Nimm, was das Ziel verlangt. YouTube akzeptiert beide. Webseiten mit dem HTML-Element `track` nutzen WebVTT.

### Können die Werkzeuge die Untertitel übersetzen?

Diese Werkzeuge transkribieren die gesprochene Sprache; sie sind auf Transkription eingestellt, nicht auf Übersetzung. Übersetze den Text separat, behalte die Zeiten bei und lass jemanden lesen, der die Sprache kann.

### Wie lange dauert das?

Das hängt von der Länge der Aufnahme, dem Modell und deinem Gerät ab. Wir nennen keine Zahl; teste zuerst einen Ausschnitt von einer Minute.

→ [KI für YouTuber: Von der Idee bis zur Checkliste](@guide:ai-for-youtube-creators) · [KI-Meeting-Protokoll: Vom Chaos zu klaren Aufgaben](@guide:ai-meeting-notes)
