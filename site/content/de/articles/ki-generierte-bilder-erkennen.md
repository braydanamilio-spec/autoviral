---
id: spot-ai-images
title: So erkennst du KI-generierte Bilder (und die Grenzen)
seo_title: KI-generierte Bilder erkennen: So gehst du vor
description: Bilder auf KI prüfen: Quelle, Content Credentials, IPTC-Labels, Wasserzeichen, sichtbare Hinweise und was ein fehlender Treffer nicht beweist.
order: 218
category: workflows
tags: KI-Bilder|Herkunftsnachweis|Überprüfung
tagkeys: ai-images|content-provenance|verification
flow: Quelle finden>Herkunft lesen>Wasserzeichen prüfen>Pixel ansehen>Entscheiden
glance: Bester erster Schritt=die Quelle finden|Kein Treffer beweist=sehr wenig|Unsicher=nicht teilen
anchors: wie erkennt man KI-generierte Bilder|KI-Bilder erkennen|ist dieses Foto KI|Content Credentials prüfen
sources: C2PA: Explainer|https://spec.c2pa.org/specifications/specifications/2.2/explainer/Explainer.html;;C2PA: FAQ|https://c2pa.org/faqs/;;Google: KI-generierte Inhalte in Gemini prüfen|https://support.google.com/gemini/answer/16722517;;IPTC: Leitfaden zu Foto-Metadaten|https://www.iptc.org/std/photometadata/documentation/userguide/;;FBI IC3: generative KI und Betrug|https://www.ic3.gov/PSA/2024/PSA241203
related: safety, hallucination, ai-crawlers, free-ai-image-generators, ai-privacy-checklist, voice-clone-scams
level: Einsteiger
value: Eine Tabelle zu Treffer und Nicht-Treffer für jede Prüfung und ein Offline-Skript, das nach Herkunftsmarkierungen sucht, samt klar benannten Grenzen.
format: checklist
opening: direct-answer
date: 2027-02-09
publish_at: 2027-02-09T09:00
verified: 2026-12-05
code_test: run
approved: 2026-12-05 owner standing rule 2026-12-04: web articles publish when QA passes; translation reviewed by a separate AI agent (owner decision 2026-12-05 relayed by coordinating session: no native review)
---

Allein durch Hinsehen kannst du nicht zuverlässig sagen, ob ein Bild KI-generiert ist. Am nützlichsten ist es, vier Prüfungen zu kombinieren, in dieser Reihenfolge: **herausfinden, woher das Bild stammt**, **Herkunftsdaten in der Datei lesen**, **einen Wasserzeichen-Detektor befragen, der das wahrscheinliche Werkzeug abdeckt**, und erst dann **nach sichtbaren Fehlern suchen**. Ein positives Ergebnis aus einem vertrauenswürdigen Signal kann dir etwas sagen. Ein negatives Ergebnis beweist fast nie, dass das Bild echt ist.

Die ehrliche Antwort auf „Ist das KI?“ lautet daher oft „Ich kann es nicht sagen“. Auch das ist nützlich: Soll ein Bild dich zum Zahlen, Teilen oder in Panik bringen, ist die fehlende Bestätigung Grund genug zu warten.

## Was jede Prüfung sagen kann und was nicht

| Prüfung | Ein Treffer bedeutet | Kein Treffer bedeutet |
| --- | --- | --- |
| Ursprüngliche Quelle | Jemand Verantwortliches hat es mit Kontext veröffentlicht | Du hast sie noch nicht gefunden |
| Content Credentials | Es gibt einen signierten Nachweis über Ursprung und Bearbeitungen | Nichts: Sie sind optional und können entfernt werden |
| IPTC-Quellenkennzeichen | Die Datei erklärt eine KI-Quelle | Nichts: Kennzeichen können fehlen oder gelöscht sein |
| Wasserzeichen-Detektor | Das ihm bekannte Wasserzeichen wurde gefunden | Nur, dass dieses Wasserzeichen nicht erkannt wurde |
| Sichtprüfung | Ein Grund zum Zweifeln | Nichts: Auch ein sauberes Bild kann generiert sein |

Lies die rechte Spalte zweimal. Dort passieren die meisten Fehler.

## Schritt 1: Erst die Quelle finden, dann hineinzoomen

Frag, wer es zuerst gepostet hat, wann und was es angeblich zeigt. Führe eine Bilderrückwärtssuche in einer Suchmaschine durch, die du ohnehin nutzt. Suche nach einer früheren Kopie, einer größeren Version oder einer Nachrichtenredaktion oder einem offiziellen Konto, das dafür Verantwortung übernommen hat.

Dieser Schritt fängt auch ein Problem ab, das kein KI-Detektor findet: ein **echtes Foto mit falscher Bildunterschrift**. Ein altes Hochwasserfoto, als heutiges ausgegeben, ist überhaupt nicht synthetisch und führt trotzdem in die Irre.

Ist die Behauptung wichtig, geh genauso vor wie bei Textantworten. Die [Checkliste für den KI-Faktencheck](@res:hallucination) ist dafür eine kurze Liste.

## Schritt 2: Herkunftsdaten lesen

Manche Kameras, Editoren und Generatoren hängen **Content Credentials** an, die auf dem C2PA-Standard beruhen. Der [C2PA-Explainer](https://spec.c2pa.org/specifications/specifications/2.2/explainer/Explainer.html) beschreibt sie als kryptografisch gebundenen Nachweis über die Herkunft eines Inhalts. Änderungen, die die Verbindung zwischen Nachweis und Datei brechen, lassen sich erkennen.

Dasselbe Dokument ist bei den Grenzen deutlich:

- Herkunft allein kann nicht sagen, ob der Inhalt wahr oder korrekt ist.
- Die Historie kann unvollständig sein, etwa nach der Bearbeitung in einem Werkzeug, das sie nicht festhält.
- Credentials sind optional, ihr Fehlen macht ein Bild also nicht unglaubwürdig.

Die [C2PA-FAQ](https://c2pa.org/faqs/) sagt außerdem, dass die Daten von der Datei getrennt werden können. Unsichtbare Wasserzeichen oder Fingerabdrücke können helfen, sie wiederzufinden, aber darauf solltest du nicht bei jedem Bild zählen.

Ein zweites, einfacheres Signal ist ein Metadatenfeld namens Digital Source Type. Laut [IPTC-Leitfaden zu Foto-Metadaten](https://www.iptc.org/std/photometadata/documentation/userguide/) sollen KI-generierte Medien den Wert `trainedAlgorithmicMedia` verwenden. Das ist eine in die Datei geschriebene Erklärung, kein forensischer Befund.

## Eine schnelle lokale Prüfung mit Python

Dieses Skript durchsucht eine Datei nach einigen solcher Textmarkierungen. Es läuft offline, nutzt nur die Standardbibliothek und lädt nichts hoch. Das zählt, wenn das Bild privat ist.

```python
import sys
from pathlib import Path

# Byte strings worth noticing (compared in lower case).
MARKERS = {
    b"c2pa": "mentions c2pa",
    b"trainedalgorithmicmedia": "AI source label",
    b"compositewithtrainedalgorithmicmedia": "AI-composite label",
    b"compositesynthetic": "synthetic composite label",
}


def scan(data):
    low = data.lower()
    return [label for marker, label in MARKERS.items() if marker in low]


def report(name, data):
    found = scan(data)
    print(f"{name}: " + ("; ".join(found) if found else "no marker found (this proves nothing)"))
    return found


if len(sys.argv) > 1:
    for arg in sys.argv[1:]:
        report(arg, Path(arg).read_bytes())
else:
    # Self-test on made-up bytes. These are not real image files.
    a = report("demo-labelled", b"....Iptc4xmpExt:DigitalSourceType=trainedAlgorithmicMedia....")
    b = report("demo-credentials", b"....jumb....c2pa....")
    c = report("demo-stripped", b"....pixels only....")
    assert a == ["AI source label"] and b == ["mentions c2pa"] and c == []
```

Speichere es als `scan_marks.py`. Führe `python3 scan_marks.py photo.jpg` mit deiner eigenen Datei aus oder starte es ohne Argument für den Selbsttest, der ausgibt:

```text
demo-labelled: AI source label
demo-credentials: mentions c2pa
demo-stripped: no marker found (this proves nothing)
```

Sei genau damit, was ein Treffer ist. Das Skript **prüft keine Signatur**. Es stellt nur fest, dass bestimmte Buchstabenfolgen irgendwo in der Datei vorkommen. Jeder kann diese Buchstaben in eine Datei schreiben, und komprimierte oder anderswo gespeicherte Daten werden übersehen. Sieh einen Treffer als Anlass, die Credentials mit einem richtigen Prüfwerkzeug anzusehen.

Arbeite möglichst mit der Originaldatei. Ein Screenshot ist ein neues Bild des Bildschirms, erwarte also nicht, dass er die Metadaten der Originaldatei trägt. Bitte den Absender um die Datei selbst.

## Schritt 3: Einen Wasserzeichen-Detektor nutzen und seine Reichweite kennen

Google bettet in Inhalte seiner KI-Modelle ein unsichtbares Wasserzeichen namens SynthID ein, und die Gemini-App kann danach suchen. Laut [Googles Hilfeseite](https://support.google.com/gemini/answer/16722517):

- Die Wasserzeichenprüfung erkennt nur Inhalte, die mit Googles KI-Werkzeugen erstellt wurden.
- Wird SynthID nicht erkannt, kann das Bild trotzdem von einem anderen KI-System stammen.
- Ein Ergebnis kann uneindeutig sein, etwa wenn zu wenig Detail für ein Wasserzeichen vorhanden ist oder eine Bearbeitung sehr klein war.
- Gemini kann auch Content Credentials ab Version 2.2 von aufgeführten Produkten lesen; extern gespeicherte Metadaten werden nicht unterstützt.
- Es gibt Grenzen für die Dateigröße und ein tägliches Kontingent.

„Gemini hat kein SynthID gefunden“ ist also eine enge Aussage, kein Unbedenklichkeitszeugnis. Außerdem geht die Datei beim Hochladen an einen Dritten. Lade Ausweise, medizinische Bilder oder private Fotos anderer nicht unbedacht hoch; siehe die [Checkliste für KI-Datenschutzeinstellungen](@guide:ai-privacy-checklist).

Webseiten, die eine einzige „KI-Wahrscheinlichkeit“ versprechen, verdienen Vorsicht. Frag, an welchen Generatoren sie getestet wurden, was sie mit skalierten oder neu komprimierten Dateien machen und wo die Belege veröffentlicht sind. Findest du das nicht heraus, behandle den Wert nicht als Beweis.

## Schritt 4: Das Bild ansehen, als letzten Schritt

Die [öffentliche Mitteilung des FBI zu Betrug mit generativer KI](https://www.ic3.gov/PSA/2024/PSA241203) empfiehlt, auf Unstimmigkeiten zu achten, etwa verzerrte Hände oder Füße, unrealistische Zähne oder Augen, seltsame Gesichter, unrealistische Accessoires, falsche Schatten, Wasserzeichen und merkwürdige Bewegungen in Videos.

Eine praktische Reihenfolge für ein Standbild:

1. Hände, Ohren, Zähne und Augen.
2. Text auf Schildern, Ausweisen und Verpackungen.
3. Schatten und Spiegelungen: Stimmen sie darin überein, wo das Licht ist?
4. Kanten, an denen Haare, Brillen oder Schmuck auf den Hintergrund treffen.
5. Wiederholte oder verschmolzene Details in Menschenmengen und Mustern.

Das sind Hinweise, keine Tests. Echte Fotos können durch Bewegungsunschärfe, Filter, Kompression oder Schönheitsfunktionen seltsam aussehen. Generatoren ändern sich, ein früher häufiger Fehler taucht im nächsten Bild also womöglich nicht auf. Willst du verstehen, wie solche Bilder entstehen, lies den Ratgeber zu [kostenlosen KI-Bildgeneratoren](@guide:free-ai-image-generators).

## Eine Entscheidung am Beispiel

Stell dir ein weitergeleitetes Foto einer eingestürzten Brücke in deiner Stadt vor, mit der Bitte, es sofort zu teilen.

- Du suchst und findest keine Behörde und kein Medium, das davon berichtet.
- Die Datei hat keine Credentials, was dir nichts sagt.
- Die Wasserzeichenprüfung meldet nichts, was nur ausschließt, was diese Prüfung sehen kann.
- Ein Geländer wirkt seltsam verbogen; das könnte Beschädigung, Kompression oder Generierung sein.

Die richtige Schlussfolgerung ist **unbestätigt**. Teile es nicht. Du musst nicht beweisen, dass es gefälscht ist, um die Weitergabe abzulehnen.

## Wenn es um Geld oder Sicherheit geht

Ein gefälschtes Bild ist oft ein Teil eines Betrugs: ein „Verwandter“ im Krankenhaus, ein „Paket“ mit Schadensfoto, das Profil einer Person, die du nie getroffen hast. Hör in solchen Fällen auf, Pixel zu analysieren, und überprüfe die Person über einen Weg, dem du bereits vertraust. Der Ratgeber zu Betrugsanrufen mit KI-Stimmen und Deepfakes erklärt, wie du das mit deiner Familie einrichtest.

Für den Alltag mit KI-Werkzeugen sind der [Ratgeber zur sicheren KI-Nutzung](@guide:safety) und die druckbare [Checkliste für sichere KI-Nutzung](@res:safety) gute Begleiter. Veröffentlichst du selbst Bilder, sag dazu, wenn KI sie erstellt oder verändert hat; unsere [Kennzeichnung von KI-Inhalten](@page:ai) zeigt eine Möglichkeit.

## Zur Vertiefung: Signaturprüfung gegen Schätzung

Zwei Arten von Werkzeugen werden leicht verwechselt. Ein **Herkunftsprüfer** kontrolliert eine Signatur: Wurde dieser Nachweis signiert, und passt er noch zur Datei? Ein **Detektor** schätzt etwas aus dem Inhalt oder sucht nach einer versteckten Markierung. Der erste kann beim Nachweis sehr sicher sein und zugleich nichts über Dateien ohne Nachweis sagen. Der zweite kann auch Dateien ohne Metadaten abdecken, aber nur so weit, wie seine Methode reicht.

Selbst eine gültige Signatur lässt eine Frage offen: Vertraust du dem Unterzeichner, und was genau hat er behauptet? Der C2PA-Explainer schreibt einem Unterzeichner nur bestimmte aufgeführte Aussagen zu und sagt, dass Identität von der Kernspezifikation allein nicht abgedeckt wird. Lies, was der Nachweis sagt, statt beim Abzeichen stehen zu bleiben.

## Das Wichtigste

- Beginne bei der Quelle, nicht bei den Pixeln.
- Ein Treffer kann informieren; kein Treffer beweist sehr wenig.
- Wisse, welche Generatoren ein Detektor abdeckt.
- Wenn jemand Geld oder sofortiges Handeln will, überprüfe die Person statt das Bild.

## Häufige Fragen

### Kann irgendein Werkzeug sicher sagen, dass ein Foto echt ist?

Nicht aus dem Fehlen von Signalen. Ein gültiger Herkunftsnachweis eines Unterzeichners, dem du vertraust, kann stützen, woher eine Datei stammt. Er beweist trotzdem nicht, dass die Szene das bedeutet, was die Bildunterschrift behauptet.

### Bedeuten entfernte Metadaten, dass jemand etwas verbirgt?

Nicht unbedingt. Metadaten können durch gewöhnliches Kopieren, Screenshots oder Verarbeitung verloren gehen. Fehlende Daten sind einfach fehlende Daten.

### Soll ich bei Gesichtern meinen Augen trauen?

Nutze sie, um Zweifel zu wecken, nicht, um die Frage zu entscheiden. Prüfe die Quelle, und bei Bitten von Menschen, die du kennst, ruf sie unter einer gespeicherten Nummer an.

### Was schreibe ich, wenn ich mich nicht entscheiden kann?

Sag „Ich konnte dieses Bild nicht verifizieren“ und zähle auf, was du geprüft hast. Das ist nützlicher als eine selbstsichere Vermutung.
