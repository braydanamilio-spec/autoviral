---
id: ai-writing-detectors
title: Zuverlässigkeit von KI-Detektoren: Was ein Score beweist
seo_title: KI-Detektor für Texte: Wie zuverlässig ist er?
description: Ein KI-Detektor liefert eine Schätzung, keinen Beweis. Was Tests ergaben, warum Fehlalarme zählen und wie du einen markierten Text fair prüfst.
order: 235
category: basics
tags: KI-Detektoren|Fehlalarme|akademische Integrität
tagkeys: ai-detectors|false-positives|academic-integrity
flow: Score erhalten>Als Hinweis behandeln>Weitere Belege sammeln>Mit der Person sprechen>Fair entscheiden
glance: Ein Score ist=eine Schätzung, kein Beweis|Hauptrisiko=echte Autoren beschuldigen|Bessere Belege=Entwürfe, Quellen, Gespräch
anchors: KI-Detektor für Texte|wie genau sind KI-Detektoren|KI-Detektor Fehlalarm|Zuverlässigkeit der KI-Texterkennung
sources: OpenAI: AI classifier for indicating AI-written text|https://openai.com/index/new-ai-classifier-for-indicating-ai-written-text/;;OpenAI Help: educators and AI-generated content|https://help.openai.com/en/articles/8313351-how-can-educators-respond-to-students-presenting-ai-generated-content-as-their-own;;Weber-Wulff et al.: testing of detection tools|https://arxiv.org/abs/2306.15666;;Liang et al.: GPT detectors and non-native writers|https://arxiv.org/abs/2304.02819;;University of Sydney: responsible AI use for students|https://www.sydney.edu.au/students/exams-assessments/responsible-ai-use.html;;Vanderbilt University: disabling Turnitin's AI detector|https://www.vanderbilt.edu/brightspace/2023/08/16/guidance-on-ai-detection-and-why-were-disabling-turnitins-ai-detector/
related: ai-essay-rules, hallucination, spot-ai-images, safety
level: Einsteiger
value: Ein lauffähiger Basisraten-Rechner, der zeigt, wie viele Markierungen bei angenommenen Fehlerraten echte Autoren treffen, plus eine Checkliste für eine faire Prüfung.
format: explainer-deep
opening: number-from-a-source
date: 2027-03-04
publish_at: 2027-03-04T09:00
verified: 2026-12-05
code_test: run
approved: 2026-12-05 owner standing rule 2026-12-04: web articles publish when QA passes; translation reviewed by a separate AI agent (owner decision 2026-12-05 relayed by coordinating session: no native review)
---

26 % und 9 %. Das sind die Zahlen, die OpenAI für den eigenen Klassifikator auf einem englischen Testdatensatz veröffentlicht hat. Er stufte 26 % der KI-geschriebenen Texte als „likely AI-written“ (wahrscheinlich KI-geschrieben) ein und vergab dasselbe Etikett an 9 % der von Menschen geschriebenen Texte. OpenAI hat das Werkzeug am 20. Juli 2023 zurückgezogen und dabei auf die geringe Genauigkeit verwiesen.

Das war ein einzelnes älteres Werkzeug, die Zahlen beschreiben also nicht jedes heutige Produkt. Die Lehre gilt trotzdem: Ein **KI-Detektor für Texte** gibt eine Vermutung über einen Text zurück. Er beobachtet nicht, wer ihn geschrieben hat. Nutze einen Score als Anlass, genauer hinzusehen, nie als den Beweis selbst.

## Was ein Detektor wissen kann und was nicht

Ein Detektor liest den fertigen Text und vergleicht dessen Muster mit Mustern, die er aus Beispielen gelernt hat. Er war nicht dabei, als der Text entstand. Er sieht weder die Entwürfe noch die Notizen noch die schreibende Person.

| Ein Ergebnis kann nahelegen | Ein Ergebnis zeigt nicht |
|---|---|
| Die Formulierungen ähneln Text, den das Werkzeug als maschinell behandelt | Wer die Wörter getippt hat |
| Diese Passage verdient vielleicht einen zweiten Blick | Dass eine Regel gebrochen wurde |
| Die Schätzung des Werkzeugs für diese Fassung des Textes | Ob KI-Hilfe für diese Aufgabe erlaubt war |
| Nichts Sicheres, wenn der Score niedrig ist | Dass ein Mensch es geschrieben hat |

Die letzten beiden Zeilen vergisst man leicht. Eine Studentin kann ein erlaubtes Werkzeug benutzt und das angegeben haben. Ein niedriger Score ist auch kein Zertifikat.

## Was veröffentlichte Tests ergaben

- **Ein Test mit mehreren Werkzeugen.** Weber-Wulff und Kollegen testeten 12 öffentliche Werkzeuge und zwei kommerzielle Systeme mit Texten aus der ChatGPT-Zeit. Sie kamen zu dem Schluss, die Werkzeuge seien weder genau noch zuverlässig und neigten dazu, Text als von Menschen geschrieben einzustufen.
- **Nicht-Muttersprachler.** Liang und Kollegen testeten mehrere weit verbreitete Detektoren. Texte von Menschen, deren Muttersprache nicht Englisch ist, wurden durchgängig fälschlich als KI-generiert eingestuft, während Texte von Muttersprachlern richtig erkannt wurden. Die Autoren mahnten zur Vorsicht beim Einsatz in Bewertung und Bildung.
- **Der Anbieter von ChatGPT.** Ein Hilfeartikel von OpenAI für Lehrkräfte sagt, die eigene Forschung habe nicht gezeigt, dass Detektoren zuverlässig genug für Urteile über Lernende sind. Er warnt außerdem, dass von Menschen geschriebene Texte manchmal als KI-generiert markiert werden.
- **Kurze und ungewöhnliche Eingaben.** OpenAI berichtete, der eigene Klassifikator sei bei kurzen Texten unzuverlässig, außerhalb des Englischen schlechter und bei Code unzuverlässig.

Diese Studien stammen von 2023. Werkzeuge und Modelle haben sich seither verändert, in beide Richtungen. Betrachte die Ergebnisse als Beleg für bekannte Fehlertypen, nicht als aktuelle Rangliste. Frage bei jedem Werkzeug, das du erwägst, an welchen Sprachen, Textlängen und Schreibergruppen die Genauigkeitsangabe geprüft wurde.

## Warum eine kleine Fehlerrate trotzdem Menschen schadet

Zwei Zahlen zählen. Die **Falsch-positiv-Rate** ist der Anteil menschlicher Texte, die markiert werden. Die **Erkennungsrate** ist der Anteil der KI-Texte, die markiert werden. Keine von beiden sagt dir, wie wahrscheinlich ein bestimmter markierter Text wirklich von KI stammt. Das hängt auch davon ab, wie häufig KI-Text im Stapel ist.

Die Vanderbilt University hat darauf hingewiesen, als sie 2023 den KI-Detektor von Turnitin abschaltete. Sie nannte die von Turnitin angegebene Falsch-positiv-Rate von 1 %. Auf die 75.000 Arbeiten angewandt, die die Universität 2022 eingereicht hatte, hätte diese Rate rund 750 falsch etikettierte Arbeiten bedeuten können.

Mit diesem kurzen Skript kannst du eigene Annahmen ausprobieren. Alle Eingaben sind zur Veranschaulichung erfunden. Keine davon misst irgendein Produkt.

```python
def review(total, ai_share, detection_rate, false_positive_rate):
    ai = total * ai_share
    human = total - ai
    true_flags = ai * detection_rate
    false_flags = human * false_positive_rate
    flagged = true_flags + false_flags
    wrong_share = false_flags / flagged if flagged else 0.0
    return round(flagged), round(false_flags), wrong_share

# Assumed values only, not measurements of a real tool
for ai_share in (0.50, 0.10, 0.02):
    flagged, wrong, share = review(1000, ai_share, 0.80, 0.02)
    print(f"AI share {ai_share:>4.0%}: {flagged:>3} flagged, "
          f"{wrong:>2} are human ({share:.0%} of flags)")
```

Die Ausgabe lautet:

```text
AI share  50%: 410 flagged, 10 are human (2% of flags)
AI share  10%:  98 flagged, 18 are human (18% of flags)
AI share   2%:  36 flagged, 20 are human (55% of flags)
```

Das Werkzeug ist in allen drei Zeilen identisch. Nur der Anteil an KI-Text hat sich geändert. In der letzten Zeile hat mehr als die Hälfte der markierten Personen nichts dergleichen getan. In der Praxis kennst du diesen Anteil selten, deshalb kannst du die Chancen für eine einzelne Person nicht ausrechnen.

## So gehst du fair mit einer Markierung um

Für Lehrkräfte, Redaktionen und Führungskräfte sollte eine Markierung ein Verfahren beginnen, nicht beenden.

1. Notiere Werkzeug, Datum, geprüften Text und den genauen Wortlaut des Ergebnisses.
2. Prüfe, welche Regel galt. War KI-Hilfe verboten, eingeschränkt oder mit Angabe erlaubt?
3. Öffne die zitierten Quellen. Erfundene Literaturangaben kannst du direkt überprüfen. Siehe [warum KI Dinge erfindet](@guide:hallucination).
4. Bitte um Entwürfe, Notizen oder den Versionsverlauf und bedenke, dass nicht jeder sie aufbewahrt.
5. Sprich mit der Person über das Argument und wie sie es aufgebaut hat. Lass sie vor jeder Entscheidung Stellung nehmen.
6. Folge dem veröffentlichten Verfahren einschließlich Einspruch. Stütze die Feststellung nicht allein auf den Score.

Die Studierendenseite der University of Sydney sagt, dass ein Detektor-Score nicht der einzige Beleg in ihren Integritätsfällen ist. Andere Einrichtungen haben eigene Verfahren, lies also deine.

Denk auch an den Datenschutz. Wer die Arbeit einer anderen Person in eine fremde Website einfügt, schickt sie an dieses Unternehmen. Vanderbilt nannte unklaren Umgang mit Daten als eine ihrer Sorgen. Prüfe zuerst die zugelassenen Werkzeuge deiner Einrichtung und die [KI-Datenschutz-Checkliste](@guide:ai-privacy-checklist).

## Wenn dein eigener Text markiert wurde

Keine Panik, und erfinde nichts. Frage, welches Werkzeug benutzt wurde, was das Ergebnis besagt und welche anderen Belege es gibt. Sammle deine Entwürfe, Notizen, Quellen und den Dateiverlauf. Erkläre deinen Gedankengang mündlich. Wenn du in irgendeiner Weise KI genutzt hast, sag genau wie.

Schick deinen Text nicht durch einen Detektor nach dem anderen und schreibe so lange um, bis ein Score sinkt. Das verändert die Beweislage und lehrt nichts über die Urheberschaft. Lerne für künftige Arbeiten die Regeln deines Kurses und führe Aufzeichnungen, wie in [KI für Essays nutzen, ohne Schulregeln zu brechen](@guide:ai-essay-rules).

## Zur Vertiefung

**Genauigkeit ist nicht eine Zahl.** Ein Werkzeug lässt sich so einstellen, dass es weniger markiert. Dann beschuldigt es weniger echte Autoren und übersieht mehr KI-Text. Ein Anbieter, der nur eine Seite nennt, erzählt dir die halbe Geschichte.

**Gemischte Urheberschaft.** Viele Texte sind teils Mensch, teils Werkzeug: hier ein Grammatikvorschlag, dort ein übersetzter Satz. Auf „Wurde das von KI geschrieben?“ gibt es vielleicht kein Ja oder Nein. Eine klare Regel zu erlaubter Hilfe funktioniert besser als ein Urteil über den Stil.

**Gestaltung von Prüfungen.** Entwürfe in Etappen, kurze mündliche Nachfragen und Aufgaben mit Bezug zum Unterricht liefern direkte Belege für das Lernen. Lernende können vorab davon erfahren.

**Chatbots als Richter.** ChatGPT zu fragen, ob es eine Passage geschrieben hat, ist kein Test. OpenAI sagt, solche Antworten hätten keine verlässliche Grundlage und könnten erfunden sein.

**Bilder sind ein eigenes Problem.** Textdetektoren sagen nichts über Bilder. Siehe [so erkennst du KI-generierte Bilder](@guide:spot-ai-images). Für den Alltag lies [KI sicher nutzen](@guide:safety) und für Lernhilfe [KI-Tools für Studenten](@guide:ai-tools-for-students).

## Häufige Fragen

### Kann ein KI-Detektor beweisen, dass jemand KI benutzt hat?

Nein. Er schätzt allein anhand des Textes. Ein Beweis oder eine faire Feststellung braucht weitere Belege, etwa die Darstellung der Person selbst, Entwürfe oder überprüfbare Fehler, in einem veröffentlichten Verfahren.

### Warum wurde mein eigener Text markiert?

Meist kannst du das nicht wissen, weil viele Werkzeuge ihr Ergebnis nicht erklären. Veröffentlichte Forschung fand, dass englische Texte von Nicht-Muttersprachlern häufiger falsch eingestuft wurden. OpenAI nennt außerdem formelhaftes oder sehr knappes Schreiben als möglichen Faktor.

### Sind kostenpflichtige Detektoren genauer als kostenlose?

Der Preis allein sagt es nicht. Die Studie von 2023 mit mehreren Werkzeugen schloss zwei kommerzielle Systeme ein und kam trotzdem zu einem kritischen Gesamturteil. Verlange unabhängige Tests an Texten wie deinen.

### Funktioniert ein Detektor bei Vietnamesisch oder anderen Sprachen?

Geh nicht davon aus. OpenAI berichtete für den eigenen Klassifikator schwächere Leistung außerhalb des Englischen. Suche bei jedem anderen Werkzeug nach Tests in deiner Sprache, bevor du dich darauf verlässt.
