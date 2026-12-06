---
id: text-to-speech
title: Kostenlose Sprachausgabe: Optionen und Lizenzprüfung
seo_title: Text-to-Speech kostenlos: Optionen und Lizenzen
description: Text-to-Speech gratis vom Gerät, per Open-Source-Engine oder Cloud-Dienst, und was du in der Lizenz prüfst, bevor du das Audio veröffentlichst.
order: 236
category: workflows
tags: Text-to-Speech|KI-Stimme|Lizenzen
tagkeys: text-to-speech|ai-voice|licensing
flow: Zweck festlegen>Weg wählen>Bedingungen lesen>Einen Absatz testen>Nachweis führen
glance: Nur anhören=Gerätestimme|Veröffentlichen=zuerst die Lizenz lesen|Kostenlos heißt nicht=frei weiterverwendbar
anchors: Text-to-Speech kostenlos|Lizenz für Sprachausgabe|kostenlose KI-Stimme für Videos|Text in Audio umwandeln
sources: Apple: macOS Tahoe software license agreement|https://www.apple.com/legal/sla/docs/macOSTahoe.pdf;;ElevenLabs: can I publish the content I generate|https://elevenlabs.io/docs/help-center/legal/can-i-publish-the-content-i-generate-on-the-platform;;Google: Gemini API Additional Terms of Service|https://aistudio.google.com/docs/terms;;Piper: open-source speech engine|https://github.com/OHF-Voice/piper1-gpl;;Piper: voices and model cards|https://github.com/OHF-Voice/piper1-gpl/blob/main/docs/VOICES.md;;Piper: command-line guide|https://github.com/OHF-Voice/piper1-gpl/blob/main/docs/CLI.md;;MDN: SpeechSynthesis|https://developer.mozilla.org/en-US/docs/Web/API/SpeechSynthesis
related: transcribe-audio, audio-loudness, sharpen-photo, ai-for-youtube-creators, voice-clone-scams
level: Einsteiger
value: Trennt Anhören von Veröffentlichen, vergleicht vier kostenlose Wege danach, ob du eine Datei bekommst, und zitiert, was offizielle Bedingungen zur Weiterverwendung der Stimme sagen.
format: decision-tree
opening: question
date: 2027-03-08
publish_at: 2027-03-08T09:00
verified: 2026-12-05
approved: 2026-12-05 owner standing rule 2026-12-04: web articles publish when QA passes; translation reviewed by a separate AI agent (owner decision 2026-12-05 relayed by coordinating session: no native review)
---

Welche **kostenlose Text-to-Speech-Lösung** solltest du nutzen? Das hängt an einer Frage: Wird jemand außer dir das Ergebnis hören? Wenn du dir nur Text vorlesen lassen willst, reicht meist die Stimme, die schon auf deinem Handy oder Computer ist. Wenn du eine Audiodatei für ein Video, einen Kurs, einen Shop oder einen Podcast willst, wähle das Werkzeug zuerst nach der Lizenz und erst dann nach dem Klang.

„Kostenlos nutzbar“ und „kostenlos veröffentlichbar“ sind zwei verschiedene Versprechen. Ein Knopf, der gratis vorliest, kann trotzdem einschränken, was du mit einer Aufnahme davon tun darfst. Diese Anleitung führt durch die Wahl und zeigt dann, was zu prüfen ist. Sie gibt wieder, was offizielle Seiten zum oben genannten Datum sagten. Sie ist keine Rechtsberatung.

## Hier anfangen: Wofür ist das Audio?

Beantworte der Reihe nach und bleib beim ersten Treffer stehen.

1. **Ich will nur meinen eigenen Text hören**, zum Korrekturlesen, Lernen oder für Barrierefreiheit. Nutze die Vorlesefunktion deines Geräts oder die Stimmen deines Browsers. Eine Datei brauchst du nicht.
2. **Ich brauche eine Datei für ein privates Projekt.** Eine Engine, die auf deinem Computer läuft, oder ein kostenloses Cloud-Kontingent kann funktionieren. Prüfe trotzdem die Bedingungen, denn Tarife können sich ändern.
3. **Ich werde es veröffentlichen, ohne dass Geld im Spiel ist.** Prüfe, ob das Teilen erlaubt ist und ob du den Anbieter nennen musst.
4. **Ich werde es für ein Geschäft oder monetarisierte Inhalte veröffentlichen.** Du brauchst Bedingungen, die kommerzielle Nutzung klar erlauben. Findest du diesen Satz nicht, geh nicht davon aus.
5. **Es soll wie eine bestimmte echte Person klingen.** Stopp. Dafür braucht es die Erlaubnis der Person, und nachgeahmte Stimmen werden auch für Betrug genutzt. Siehe [wie KI-Stimmbetrug funktioniert](@guide:voice-clone-scams).

## Vier kostenlose Wege im Vergleich

| Weg | Bekommst du eine Datei? | Verlässt der Text dein Gerät? | Zu lesende Lizenz |
| --- | --- | --- | --- |
| Stimme des Betriebssystems | Hängt vom System ab | Hängt von System und Stimme ab | Lizenzvertrag des Systems |
| Sprachfunktion des Browsers | Nicht über die Web-API | Hängt von der Stimme ab | Bedingungen von Browser und System |
| Piper auf deinem Computer | Ja, eine WAV-Datei | Nein, sobald installiert und heruntergeladen | Lizenz der Engine und die Model Card jeder Stimme |
| Kostenloses Kontingent eines Cloud-Dienstes | Meistens | Ja | Bedingungen und Tarifregeln des Dienstes |

### Stimmen des Betriebssystems

Sie sind der schnellste Weg zum Anhören. Bei der Weiterverwendung tappen viele in die Falle. Die Lizenz von macOS Tahoe von Apple ist ein deutliches Beispiel. Ihr Abschnitt über Stimmen erlaubt die Systemstimmen für deine eigenen Inhalte zur persönlichen, nicht kommerziellen Nutzung. Er sagt auch, dass keine andere Nutzung gestattet ist, und nennt Aufnahme, Veröffentlichung und Weiterverbreitung in gewinnorientierten, nicht gewinnorientierten, öffentlich geteilten oder kommerziellen Zusammenhängen.

Eine Bildschirmaufnahme einer Mac-Stimme, die deine Produktbeschreibung vorliest, solltest du auf dieser Grundlage also nicht veröffentlichen. Andere Systeme haben eigene Verträge. Lies den für dein Gerät, statt Apples Regel zu übertragen.

### Browserstimmen

Webseiten können den Browser über die Schnittstelle SpeechSynthesis sprechen lassen. Die [MDN-Referenz](https://developer.mozilla.org/en-US/docs/Web/API/SpeechSynthesis) dokumentiert Sprechen, Pausieren, Fortsetzen, Abbrechen und das Auflisten von Stimmen. Sie dokumentiert keine Methode, die eine Audiodatei zurückgibt. Auch die Liste der Stimmen unterscheidet sich zwischen Geräten, sodass dieselbe Seite für zwei Besucher verschieden klingen kann.

### Piper, lokal ausgeführt

[Piper](https://github.com/OHF-Voice/piper1-gpl) beschreibt sich als schnelle, lokale neuronale Text-to-Speech-Engine, und das Repository weist eine GPL-3.0-Lizenz aus. Die Stimmenliste umfasst viele Sprachen, darunter Vietnamesisch. Die wichtige Zeile steht auf der [Stimmen-Seite](https://github.com/OHF-Voice/piper1-gpl/blob/main/docs/VOICES.md): Jede Stimme hat eine Datei MODEL_CARD mit Lizenzinformationen, und manche Stimmen können restriktive Lizenzen haben. Dass die Engine Open Source ist, klärt nicht, was eine bestimmte Stimme erlaubt.

Wenn du mit dem Terminal vertraut bist: Der Installationsbefehl lautet `pip install piper-tts`. Die [Anleitung zur Kommandozeile](https://github.com/OHF-Voice/piper1-gpl/blob/main/docs/CLI.md) zeigt diese zwei Schritte, die sich mit der Zeit ändern können:

```sh
python3 -m piper_tts.download_voices en_US-lessac-medium
python3 -m piper_tts -m en_US-lessac-medium -f test.wav -- 'This is a test.'
```

Die hier genannte Stimme ist nur das Beispiel aus der Dokumentation. Lies ihre Model Card, bevor du das Ergebnis irgendwo öffentlich verwendest. Eine [virtuelle Python-Umgebung](@guide:python-venv) hält die Installation von anderen Projekten getrennt.

### Cloud-Dienste

Sie klingen oft natürlicher, und ihre Bedingungen verdienen die genaueste Lektüre. Zwei Beispiele zeigen, wie verschieden die Antworten sein können.

ElevenLabs erklärt in seinem [Hilfeartikel](https://elevenlabs.io/docs/help-center/legal/can-i-publish-the-content-i-generate-on-the-platform), dass der kostenlose Tarif keine kommerzielle Nutzung erlaubt. Wenn du Inhalte aus dem Gratistarif veröffentlichst, musst du das Unternehmen nennen, indem du „elevenlabs.io“ oder „11.ai“ in den Titel setzt. Außerdem heißt es, dass außerhalb eines bezahlten Abos erstellte Inhalte nicht kommerziell genutzt werden können, auch wenn du später abonnierst. Bezahlte Tarife enthalten eine kommerzielle Lizenz, aber nicht für Inhalte, die mit Beta-Diensten erstellt wurden, und weitere Bedingungen gelten weiterhin.

Die [Bedingungen der Gemini API](https://aistudio.google.com/docs/terms) von Google besagen, dass Google kein Eigentum an erzeugten Inhalten beansprucht. Für unbezahlte Dienste heißt es auch, dass Google eingereichte Inhalte und Antworten nutzt, um seine Produkte bereitzustellen und zu verbessern, und dass du keine sensiblen, vertraulichen oder personenbezogenen Informationen einreichen sollst. Kein Eigentum zu beanspruchen ist nicht dasselbe wie zuzusichern, dass deine Nutzung rechtmäßig ist.

## Was unser eigenes Werkzeug kann und was nicht

Wir haben keinen eigenständigen Text-to-Speech-Konverter. Am nächsten kommt das [Script to Video Studio](/de/apps/script-to-video-studio/), ein Videotool mit Sprachfunktionen:

- Du kannst ein Skript mit einer in deinen Browser eingebauten Stimme vorab anhören. Diese Vorschaustimme wird **nicht** ins Video aufgenommen oder als Datei gespeichert.
- Mit deinem eigenen API-Schlüssel für Gemini oder ElevenLabs kann es eine KI-Stimme erzeugen, ins Video aufnehmen, und du kannst sie als WAV-Datei herunterladen.
- Der Skripttext geht dann von deinem Browser an diesen Anbieter, unter dessen Bedingungen und deinem Tarif.
- Du kannst stattdessen auch eine eigene Sprachaufnahme hochladen.

Das Werkzeug gibt dir keine zusätzlichen Rechte an der Stimme. Darüber entscheiden weiterhin die Bedingungen des Anbieters. Behandle den API-Schlüssel wie ein Passwort, wie unter [API-Schlüssel sicher speichern](@guide:api-key-safety) beschrieben.

## Die Lizenzprüfung in fünf Fragen

Finde vor der Veröffentlichung auf den Seiten des Anbieters zu jeder eine schriftliche Antwort.

- **Kommerzielle Nutzung:** Ist sie in dem Tarif erlaubt, den du tatsächlich nutzt?
- **Namensnennung:** Musst du den Anbieter nennen, und wo genau?
- **Zeitpunkt:** Deckt ein späteres Upgrade früher erstelltes Audio ab?
- **Herkunft der Stimme:** Ist es eine Standardstimme, eine Community-Stimme oder eine geklonte, und hat sie eigene Bedingungen?
- **Dein Text:** Hast du das Recht, ihn vorlesen zu lassen? Eine Stimmlizenz gibt dir keine Rechte am Artikel oder Buch einer anderen Person.

Führe dann einen kleinen Nachweis. Kopiere diesen Block in eine Textdatei neben dem Audio:

```text
Audiodatei:
Werkzeug und Tarif:
Name der Stimme:
Seite mit Bedingungen (URL):
Datum, an dem ich sie gelesen habe:
Kommerzielle Nutzung erlaubt? (Satz zitieren)
Namensnennung nötig? (genauer Wortlaut)
Wer den Text geschrieben hat:
```

Ändern sich die Bedingungen später, weißt du wenigstens, worauf du dich wann gestützt hast. Ist ein Punkt unklar und steht Geld auf dem Spiel, frage den Anbieter schriftlich oder eine qualifizierte Fachperson. Wie diese Website mit Urheberrechtsmeldungen umgeht, steht unter [Urheberrecht und Entfernung](@page:dmca).

## Die Stimme richtig klingen lassen

Teste einen schwierigen Absatz, bevor du alles umwandelst. Nimm einen Namen, eine Zahl, ein Datum, eine Abkürzung und ein Fremdwort hinein. Genau dort lohnt es sich, aufmerksam zuzuhören.

Wird etwas falsch gelesen, ändere den Eingabetext, statt mit den Einstellungen zu kämpfen. Schreibe „zum Beispiel“ statt einer Abkürzung. Schreibe ein Symbol aus. Teile einen langen Satz in zwei. Setze einen Punkt, wo du eine Pause willst. Bewahre das Originalskript separat auf, damit deine Schreibtricks nicht in Untertiteln oder auf der Seite landen.

Höre die ganze Datei einmal von Anfang bis Ende. Eine ausgelassene Zeile oder ein falsch ausgesprochener Markenname rutscht leicht durch, wenn du nur den Anfang prüfst. Ist der Pegel viel leiser oder lauter als bei deinen anderen Clips, folge der [Anleitung zur Lautheitsnormalisierung](@guide:audio-loudness).

## Sag es den Hörern, wenn es darauf ankommt

Eine synthetische Stimme kann für eine menschliche gehalten werden. Wenn Hörer getäuscht werden könnten, sag, dass die Erzählstimme computererzeugt ist. Plattformen können eigene Offenlegungsregeln haben, lies also die aktuellen dort, wo du hochlädst. Creator finden verwandte Gewohnheiten unter [KI für YouTuber](@guide:ai-for-youtube-creators). Den umgekehrten Weg, vom Audio zu Wörtern, behandelt [eine Aufnahme kostenlos in Text umwandeln](@guide:transcribe-audio).

## Zur Vertiefung

**Drei Ebenen können jeweils Bedingungen haben.** Die Software, die das Modell ausführt, das Stimmmodell selbst und der Dienst, der es hostet, sind verschiedene Dinge. Bei Piper sieht man das direkt: eine Lizenz am Repository und separate Angaben zu jeder Stimme.

**Lokal heißt nicht automatisch uneingeschränkt.** Auf dem eigenen Rechner bleibt der Text privat, was bei Verträgen oder persönlichen Briefen zählt. An der Lizenz einer Stimme ändert das nichts. Weitere Gewohnheiten findest du in der [KI-Datenschutz-Checkliste](@guide:ai-privacy-checklist).

**Die Lautsprecherausgabe aufzunehmen ändert nichts.** Begrenzen die Bedingungen die Nutzung einer Stimme, hebt eine Aufnahme mit einem Bildschirmrekorder die Grenze nicht auf.

**Archiviere den Nachweis.** Speichere eine Kopie der Bedingungsseite so, wie du sie gelesen hast. Ein Link allein zeigt nur die aktuelle Fassung.

## Häufige Fragen

### Kann ich kostenlose Sprachausgabe in einem monetarisierten Video nutzen?

Nur wenn die Bedingungen für diese Stimme und diesen Tarif kommerzielle Nutzung erlauben. ElevenLabs sagt, dass der Gratistarif das nicht tut. Apples macOS-Lizenz begrenzt Systemstimmen auf persönliche, nicht kommerzielle Nutzung. Prüfe dein konkretes Werkzeug.

### Wie wandle ich Text kostenlos in eine Audiodatei um?

Piper schreibt WAV-Dateien auf deinem eigenen Computer. Manche Cloud-Dienste erlauben im Gratiskontingent den Download. Die von MDN dokumentierte Sprachschnittstelle des Browsers spielt Sprache ab, gibt aber keine Datei zurück.

### Erlaubt die Namensnennung die kommerzielle Nutzung?

Nicht für sich allein. Namensnennung und kommerzielle Erlaubnis sind getrennte Bedingungen. Laut dem Artikel von ElevenLabs brauchen Inhalte aus dem Gratistarif eine Nennung und dürfen trotzdem nicht kommerziell genutzt werden.

### Ist mein Text privat?

Das hängt vom Weg ab. Eine lokale Engine kann arbeiten, ohne Text wegzusenden. Ein Cloud-Dienst erhält, was du einfügst, lass also Sensibles weg.
