---
id: transcribe-audio
title: Eine Aufnahme kostenlos in Text umwandeln
seo_title: Eine Aufnahme kostenlos in Text umwandeln
description: Wandle eine Aufnahme kostenlos mit Whisper im Browser in Text um und nimm den Rohentwurf auseinander: Fehler, Namen, Zahlen, Wiederholungen und Absätze.
order: 226
category: workflows
tags: Spracherkennung|Transkription|Audio
tagkeys: speech-to-text|audio
flow: Aufnehmen>Transkribieren>Am Audio gegenlesen>Zahlen und Namen korrigieren>Absätze bilden>Speichern
glance: Kosten=kostenloses Tool im Browser|Upload=deine Aufnahme bleibt auf deinem Gerät|Pflicht=den Entwurf am Audio prüfen
anchors: Audio kostenlos in Text umwandeln|Aufnahme in Text umwandeln|kostenlose Transkription im Browser|Sprachmemo in Text
sources: Model Card von OpenAI Whisper|https://github.com/openai/whisper/blob/main/model-card.md;;Repository von OpenAI Whisper|https://github.com/openai/whisper;;MDN: decodeAudioData|https://developer.mozilla.org/en-US/docs/Web/API/BaseAudioContext/decodeAudioData;;Google Docs-Hilfe: Spracheingabe|https://support.google.com/docs/answer/4492226;;Microsoft Support: Aufnahmen transkribieren|https://support.microsoft.com/en-us/office/transcribe-your-recordings-7fc2efec-245e-45f0-b053-2a97531ecf57
related: srt-subtitles, ai-meeting-notes, denoise-audio, audio-loudness
level: Einsteiger
value: Eine Stück-für-Stück-Zerlegung eines Rohtranskripts und ein getestetes Skript mit der Standardbibliothek, das zu prüfende Zahlen und wiederholte Sätze auflistet.
format: teardown
opening: direct-answer
date: 2027-02-18
publish_at: 2027-02-18T09:00
verified: 2026-12-05
code_test: run
approved: 2026-12-05 owner standing rule 2026-12-04: web articles publish when QA passes; translation reviewed by a separate AI agent (owner decision 2026-12-05 relayed by coordinating session: no native review)
---

Um eine Aufnahme kostenlos in Text umzuwandeln, öffne [Sprache zu Text](/de/apps/speech-to-text/), füge deine Audio- oder Videodatei hinzu, wähle die gesprochene Sprache, drücke **Transkribieren** und kopiere dann den Text oder lade ihn als `.txt` herunter. Das Tool führt das Whisper-Modell von OpenAI in deinem Browser aus. Modelldateien werden heruntergeladen, aber dein Audio wird nicht hochgeladen. Was du bekommst, ist ein Entwurf, und die nützliche Arbeit besteht darin, ihn zu prüfen.

Wenn dein Ziel eine Untertiteldatei ist, lies stattdessen [SRT-Untertitel erstellen](@guide:srt-subtitles). Wenn dein Ziel Entscheidungen und Aufgaben aus einem Gespräch sind, sieh dir das [KI-Meeting-Protokoll](@guide:ai-meeting-notes) an. Auf dieser Seite geht es um eine Sache: lesbaren, vertrauenswürdigen Text.

## Den ersten Durchlauf starten

1. Öffne [Sprache zu Text](/de/apps/speech-to-text/).
2. Wähle ein Modell. Tiny ist mit etwa 44 MB angegeben und base mit etwa 80 MB. Base ist das genauere der beiden, tiny ist schneller.
3. Prüfe **Gesprochene Sprache**. Das Menü ist vielleicht schon auf die Sprache der Seite oder auf deine letzte Wahl gestellt. Ändere es auf die tatsächlich gesprochene Sprache oder wähle die automatische Erkennung.
4. Füge eine Audio- oder Videodatei hinzu. Wenn eine Datei nicht gelesen werden kann, schlägt die Seite MP3, WAV, M4A oder MP4 vor. Du kannst auch **Mit Mikrofon aufnehmen** drücken.
5. Drücke **Transkribieren**. Beim ersten Lauf werden das Modell und eine Laufzeitdatei heruntergeladen, nutze also eine Verbindung, deren Datenvolumen du dafür gern ausgibst.
6. Wenn der Text erscheint, kopiere oder lade ihn herunter, bevor du gehst. Ein neuer Lauf leert das Feld.

Die Mikrofontaste nimmt nur auf, damit das Tool transkribieren kann. Die Seite bietet keine Schaltfläche, um dieses Audio zu speichern, nutze also zuerst ein Aufnahmeprogramm, wenn du es behalten musst. Unser [Bildschirmrekorder](/de/apps/screen-recorder/) hat einen reinen Mikrofonmodus mit Download-Schaltfläche.

Der Browser muss die [vollständige Datei](https://developer.mozilla.org/en-US/docs/Web/API/BaseAudioContext/decodeAudioData) lesen und dekodieren, bevor die Transkription beginnt. Eine sehr lange Aufnahme braucht daher viel Arbeitsspeicher. Teile sie in Stücke, wenn die Seite Mühe hat, und teste eine Minute, bevor du dich auf eine Stunde festlegst.

## Ein Rohtranskript zerlegt

Hier ist ein erfundenes Beispiel für die Art von Entwurf, die du bekommen kannst. Es wurde für diese Anleitung geschrieben und ist keine Testausgabe:

```text
also das meeting wird auf freitag 14:30 verschoben wir brauchen 25 stühle danke fürs zuschauen
danke fürs zuschauen das budget ist jetzt noch genehmigt frag lan vor dem 12.
```

Nimm es Stück für Stück auseinander.

**Die Blockform.** Das Tool zeigt das Transkript als ein einziges Stück Text. Es fügt keine Überschriften und keine Sprechernamen hinzu. Zeichensetzung und Großschreibung kommen vom Modell und können ungleichmäßig sein. Absätze sind deine Aufgabe.

**Die Zeiten und Anzahlen.** „14:30“ und „25“ wirken präzise, weshalb man ihnen leicht vertraut. Spiele diese Stellen noch einmal ab. Eine falsche Ziffer liest sich genauso glatt wie eine richtige.

**Der verirrte Satz.** „Danke fürs Zuschauen“ gehört nicht in ein Meeting. Die [Model Card von Whisper](https://github.com/openai/whisper/blob/main/model-card.md) sagt, dass die Ausgabe Text enthalten kann, der gar nicht gesprochen wurde, und dass wiederholter Text vorkommen kann. Hör dir die Stelle an. Wenn es niemand gesagt hat, lösche beide Vorkommen.

**Die umgedrehte Bedeutung.** „Das Budget ist jetzt noch genehmigt“ ist merkwürdig. Der Sprecher hat wahrscheinlich „noch nicht“ gesagt. Ein kurzes Wort kehrt die Entscheidung um, prüfe also jede Verneinung mit dem Ohr.

**Die Namen.** Ein Modell kann nur raten, wie eine Person oder ein Produkt geschrieben wird. Halte eine Liste der richtigen Schreibweisen bereit und suche nach jeder.

**Der Sprecher.** Nichts zeigt, wer „frag Lan“ gesagt hat. Dieselbe Model Card sagt, dass Sprecherklassifizierung und Diarisierung nicht robust evaluiert wurden. Füge Namen selbst hinzu, und nur dort, wo du sicher bist.

## Die kostenlosen Wege vergleichen

| Weg | Nimmt eine Datei? | Wohin das Audio geht | Gut zu wissen |
| --- | --- | --- | --- |
| [Sprache zu Text](/de/apps/speech-to-text/) | Ja, Audio oder Video | Wird auf deinem Gerät verarbeitet | Zwei kleine Modelle; keine Sprecherkennzeichnung |
| [Spracheingabe in Google Docs](https://support.google.com/docs/answer/4492226) | Die Hilfeseite beschreibt nur Live-Sprache über das Mikrofon | Prüfe die Bedingungen von Google | Braucht Chrome, Edge oder Safari |
| [Transkribieren in Word](https://support.microsoft.com/en-us/office/transcribe-your-recordings-7fc2efec-245e-45f0-b053-2a97531ecf57) | Ja: WAV, MP4, M4A, MP3 | In deinem OneDrive gespeichert | Braucht ein Microsoft-365-Abo, ist also nur kostenlos, wenn du schon eines hast |

Word trennt die Sprecher als „Speaker 1“, „Speaker 2“ und so weiter (englische Bezeichnung), und seine Seite nennt ein monatliches Limit für hochgeladenes Audio. Tarife ändern sich, lies also die verlinkte Seite, bevor du dich darauf verlässt. Eine Datei über die Lautsprecher in ein Spracheingabefeld abzuspielen kann man versuchen, aber es fügt Raumgeräusche hinzu, und wir empfehlen es nicht.

## Das Audio vor einem neuen Lauf verbessern

Wenn ein Entwurf schlecht ist, kann das Wort-für-Wort-Bearbeiten langsamer sein, als die Eingabe zu reparieren.

- Entferne gleichmäßiges Rauschen oder Brummen mit der Methode in [Hintergrundgeräusche entfernen](@guide:denoise-audio) und vergleiche dann mit dem Ohr.
- Hebe eine sehr leise Aufnahme mit den Schritten zur [Audio-Lautheit](@guide:audio-loudness) an.
- Probiere das Modell base, wenn du tiny benutzt hast.
- Stelle die gesprochene Sprache von Hand ein, wenn die automatische Erkennung falsch gewählt hat.
- Wenn eine Person weit vom Mikrofon entfernt sitzt, rechne bei ihren Beiträgen mit mehr Fehlern und prüfe diese zuerst.

Das [Whisper-Repository](https://github.com/openai/whisper) weist darauf hin, dass die Leistung zwischen den Sprachen stark variiert. Ein gutes Ergebnis bei einer Aufnahme sagt wenig über eine andere.

## Mit Python auflisten, was zu prüfen ist

Dieses Skript nutzt nur die Standardbibliothek und braucht kein Netzwerk. Es fasst Sätze zu Absätzen zusammen, listet zu überprüfende Zahlen auf und meldet Sätze, die mehr als einmal vorkommen. Es hängt von Satzzeichen am Ende ab, setze also zuerst Punkte, wenn dein Entwurf keine hat.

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

Speichere es als `review.py` und führe `python3 review.py` aus. Als wir diesen Block ausführten, gab er aus:

```text
- So the meeting moves to 14:30 on Friday. We need 25 chairs. Thank you for watching.
- Thank you for watching. The budget is not approved yet. Ask Lan before the 12th.
check numbers: ['14:30', '25', '12']
repeated: [('thank you for watching', 2)]
```

Für dein eigenes Transkript ersetze `SAMPLE` durch `open("transcript.txt", encoding="utf-8").read()` und lösche die `assert`-Zeilen. Das Skript zeigt nur auf Stellen, die zu prüfen sind. Es kann nicht wissen, was gesagt wurde, und als Wörter geschriebene Zahlen werden nicht aufgelistet.

## Abschließen und speichern

Lies den ganzen Text einmal bei laufendem Audio. Markiere alles, was du nicht verstehen kannst, als „[unverständlich 12:40]“, statt zu raten. Behalte die Originalaufnahme, bis der Text abgenommen ist.

Beachte auf einem gemeinsam genutzten Computer, dass diese Website auch die ersten 80 Zeichen eines Ergebnisses im lokalen Speicher deines Browsers ablegt, um zu zeigen, was du zuletzt getan hast. Lösche die Websitedaten, wenn das wichtig ist.

Denk an die Menschen in der Aufnahme. Hol ihre Erlaubnis ein, bevor du sie aufnimmst oder transkribierst. Wenn du den Text zum Aufräumen in einen Chatbot einfügen willst, geh die [Checkliste zur sicheren KI-Nutzung](@res:safety) und die [Checkliste zu den KI-Datenschutzeinstellungen](@guide:ai-privacy-checklist) durch. Bitte ihn, Namen und Zahlen unverändert zu lassen, und vergleiche dann mit deinem Entwurf anhand der [Faktencheck-Liste](@res:hallucination). Unsere [Datenschutzerklärung](@page:privacy) erklärt, wie diese Website mit Daten umgeht.

## Zur Vertiefung

**Was mit dem Audio passiert.** Das Tool dekodiert im Browser auf 16 kHz. Bei einer Datei mit zwei oder mehr Kanälen mittelt es die ersten beiden. Dann transkribiert es in Fenstern von 30 Sekunden mit 5 Sekunden Überlappung (Stride) in einem Hintergrund-Worker. Ein Sprecher auf einem dritten Kanal würde fehlen.

**Was in jedem Download steckt.** Die `.txt`-Datei übernimmt, was im Transkriptfeld steht, einschließlich deiner Korrekturen. Die Schaltflächen `.srt` und `.vtt` bauen aus den erkannten Segmenten, sodass Änderungen im Feld dort nicht ankommen.

**Transkribieren, nicht übersetzen.** Das Tool ist auf Transkription eingestellt. Eine andere als die gesprochene Sprache zu wählen ist kein verlässlicher Weg zu übersetzen.

## Häufige Fragen

### Wird meine Aufnahme hochgeladen?

Nein. Modell- und Laufzeitdateien werden heruntergeladen, und das Audio wird auf deinem Gerät verarbeitet.

### Kann es Sprecher unterscheiden?

Nein. Das Tool liefert Text ohne Sprecherkennzeichnung. Füge sie beim Zuhören hinzu.

### Kann ich eine Videodatei verwenden?

Ja. Die Dateiauswahl akzeptiert Audio und Video. Ob sich eine bestimmte Datei dekodieren lässt, hängt von deinem Browser ab.

### Wie genau ist es?

Wir nennen keine Zahl. Das hängt von der Aufnahme, der Sprache, den Stimmen und dem Modell ab. Teste einen kurzen Ausschnitt und zähle die Fehler selbst.
