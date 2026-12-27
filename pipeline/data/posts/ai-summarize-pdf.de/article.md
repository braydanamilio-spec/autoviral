---
id: video-ai-summarize-pdf
title: Langes PDF mit KI zusammenfassen, ohne Fakten zu verlieren: Zitate, Abschnitte, 3 Prüfungen
description: Langes PDF mit KI zusammenfassen, ohne Fakten zu verlieren: Zitate, Abschnitte, 3 Prüfungen. Zusammenfassung pro Kapitel, belegte Zahlen und Tipps zum…
date: 2026-12-27
order: 900
category: basics
flow: Warum lange PDFs entgleiten>Schritt 1: Zitate mit Seiten>Schritt 2: Abschnitt für Abschnitt>Schritt 3: drei Aussagen prüfen>Vertiefung: Lost in the Middle
glance: Video=5:32, 7 Kapitel|Quellen=6 Primärquellen|Geprüft=2026-12-27
sources: [2307.03172] Lost in the Middle: How Language Models Use Long Contexts|https://arxiv.org/abs/2307.03172;;Lost in the Middle: How Language Models Use Long Contexts - ACL Anthology|https://aclanthology.org/2024.tacl-1.9/;;Prompting best practices - Claude Platform Docs|https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices;;Reduce hallucinations - Claude Platform Docs|https://platform.claude.com/docs/en/test-and-evaluate/strengthen-guardrails/reduce-hallucinations;;Context windows - Claude Platform Docs|https://platform.claude.com/docs/en/build-with-claude/context-windows;;PDF support - Claude Platform Docs|https://platform.claude.com/docs/en/build-with-claude/pdf-support
level: Einsteiger
verified: 2026-12-27
value: Companion to our own video: chapter timestamps, every number with a verified primary source, an expert layer and an FAQ.
format: video-walkthrough
opening: question
video: langes-pdf-mit-ki-zusammenfassen-ohne-fakten-zu
status: draft_post
---

Warum fiel die Genauigkeit von sechsundsiebzig auf vierundfünfzig Prozent? Nur die Position eines Fakts in der Mitte war anders.

Diese Seite gehört zum Video. Zusätzlich zum Video bekommen Sie Zeitmarken pro Kapitel, eine Tabelle der Zahlen mit Quellen, einen vertiefenden Teil für Technikinteressierte und häufige Fragen.

{{video}}

Deine PDF-Zusammenfassung birgt dasselbe Risiko. Du siehst glatte Sätze. Die Seite oder eine geänderte Zahl siehst du nicht.

Die Lösung sind drei Schritte, und der letzte sind drei Aussagen, die du selbst an der Seite prüfst.

Eins: Zitate mit Seitenzahlen verlangen. Zwei: ein Abschnitt nach dem anderen. Drei: drei Aussagen selbst prüfen.

Erst: warum lange PDFs entgleiten. Dann die drei Schritte. Dann die Studie hinter den beiden Zahlen.

## Teil 1: Warum lange PDFs entgleiten

*Im Video: 0:32–1:18*

Erst die Größe. Laut Anthropic-Doku braucht eine PDF-Seite meist fünfzehnhundert bis dreitausend Token für den Text.

> **1500–3000**: Token pro Seite, nur Text ([Quelle](https://platform.claude.com/docs/en/build-with-claude/pdf-support))

Jede Seite geht außerdem als Bild hinein, das höchstens eintausendfünfhundertachtundsechzig Token zusätzlich kostet.

> **≤ 1568**: zusätzliche Bild-Token pro Seite ([Quelle](https://platform.claude.com/docs/en/build-with-claude/pdf-support))

Ein angenommener Bericht mit dreihundert Seiten: bei fünfzehnhundert pro Seite vierhundertfünfzigtausend Token, bei dreitausend neunhunderttausend.

| Bei 1500 pro Seite | Bei 3000 pro Seite |
| --- | --- |
| 300 × 1500 | 300 × 3000 |
| = 450000 Token | = 900000 Token |

{{still:1}}

Eine Anfrage nimmt bis zu sechshundert Seiten bei einer Million Token Fenster, aber nur hundert bei zweihunderttausend.

- 1 Mio. Token: bis 600 Seiten
- 200 Tsd. Token: bis 100 Seiten
- Dichte PDFs füllen es früher

Und Hineinpassen ist nicht Verstehen. Die Doku warnt: Mehr Kontext ist nicht automatisch besser.

> Mehr Kontext ist nicht automatisch besser.

Wächst die Token-Zahl, sinken Genauigkeit und Erinnerung. Die Doku nennt diesen Effekt Context Rot.

> **CONTEXT ROT**: mehr Token, weniger Genauigkeit und Erinnerung ([Quelle](https://platform.claude.com/docs/en/build-with-claude/context-windows))

Stell es dir vor, als Illustration, nicht als Messung: lange Eingabe, unschärfere Erinnerung, Lücken mit plausiblem Text gefüllt.

1. Lange Eingabe
2. Vage Erinnerung
3. Lücken gefüllt

*Eine Illustration, keine Messung*

## Teil 2: Schritt 1: Zitate mit Seiten

*Im Video: 1:18–2:11*

Schritt eins. Anthropic rät bei langen Dokumenten: Das Modell soll zuerst die relevanten Stellen zitieren.

> Erst die relevanten Stellen zitieren, dann antworten.

So bleibt es am echten Text: Stellen finden, jede Seite nennen, und erst dann antworten.

1. Stellen finden
2. Seite nennen
3. Dann antworten

*Belege vor der Antwort*

Hier ein Prompt zum Kopieren. Zitiere die Stellen, die meine Frage beantworten, und nenne zu jedem Zitat die Seitenzahl.

Gibt es keine, sag keine relevanten Zitate gefunden. Antworte dann nur anhand dieser Zitate.

Warum Seitenzahlen? Du öffnest die Seite in Sekunden. Ein erfundenes Zitat steht dort nicht. Kein Zitat heißt: noch kein Beleg.

- Genau diese Seite öffnen
- Erfundenes Zitat passt nicht
- Kein Zitat: noch kein Beleg

Erlaube dem Modell zu sagen: Ich weiß es nicht. Laut Leitfaden kann das falsche Angaben drastisch senken.

> Steht es nicht im Dokument, sag das.

Eine einfache Zusammenfassung liefert glatten Text ohne Prüfbares. Erst zitieren legt Belege neben jede Aussage, das Prüfen geht schnell.

| Einfache Zusammenfassung | Erst zitieren |
| --- | --- |
| Glatter Text | Zitat plus Seite |
| Nichts zu prüfen | Schnell geprüft |

{{still:2}}

Eine Warnung: Laut Leitfaden senken diese Techniken Halluzinationen, beseitigen sie aber nicht. Weniger Fehler, nicht null.

> **WENIGER ≠ NULL**: Zitate senken Fehler, nicht alle ([Quelle](https://platform.claude.com/docs/en/test-and-evaluate/strengthen-guardrails/reduce-hallucinations))

## Teil 3: Schritt 2: Abschnitt für Abschnitt

*Im Video: 2:11–2:48*

Schritt zwei. Gib nicht das ganze PDF auf einmal. Teile es nach Kapiteln, fasse jeden Teil zusammen, dann führe sie zusammen.

1. Nach Kapiteln teilen
2. Jeden Teil kürzen
3. Notizen vereinen

*Die Doku rät auch, dichte PDFs zu teilen*

Ein Prompt für einen Teil: nur Teil drei, Seiten einundvierzig bis achtundfünfzig, in fünf Stichpunkten.

Jeder Stichpunkt bekommt ein Zitat und seine Seitenzahl. Und gar kein Wissen von außerhalb.

Beim Zusammenführen gib dem Modell nur deine kurzen Notizen und sag ihm, jede Seitenzahl zu behalten.

- Nur geprüfte Notizen geben
- Jede Seitenzahl behalten
- Die Endfassung bleibt prüfbar

Unsere Überlegung, kein Benchmark: kleinere Teile lassen weniger durcheinander geraten, und kleine Notizen sind leicht zu prüfen.

| Ein großer Prompt | Abschnittsweise |
| --- | --- |
| Ganzes PDF auf einmal | Ein Teil pro Lauf |
| Dichte Seiten füllen das Fenster | Kleine, prüfbare Notizen |

{{still:3}}

Eine Falle: Eine Tabelle kann in einem Teil beginnen und im nächsten enden. Überlappe ein paar Zeilen, dann prüfe Zahlen nach.

- Fakten über zwei Teile
- Ein paar Zeilen überlappen
- Namen, Zahlen nachprüfen

## Teil 4: Schritt 3: drei Aussagen prüfen

*Im Video: 2:48–3:45*

Schritt drei. Wähle drei Aussagen: eine Zahl oder ein Datum, einen Namen oder ein Zitat und eine, die dich überrascht hat.

- 1 Zahl oder Datum
- 1 Name oder Zitat
- 1 Aussage, die überrascht

Prüfe die Überraschung am genauesten. Ist diese Aussage falsch, ändert sich, wie du das ganze Dokument liest.

> Prüfe die Überraschung am genauesten.

Damit das Modell sich selbst prüft: Finde zu jeder Aussage ein wörtliches Zitat, das sie stützt.

Kein Zitat? Dann entferne die Aussage und markiere die Entfernung mit leeren eckigen Klammern.

Dann der menschliche Teil: die zitierte Seite öffnen, das Zitat im Kontext lesen, Zahl oder Namen abgleichen.

1. Seite öffnen
2. Im Kontext lesen
3. Passt, oder falsch

*Ein Fehler: Abschnitt neu laufen lassen*

Ein angenommenes Beispiel: Die Zusammenfassung sagt zwölf Wochen, mit Verweis auf Seite vierzehn. Seite vierzehn nennt aber acht Wochen.

| Die Summary sagt | Seite 14 sagt |
| --- | --- |
| 12 Wochen | 8 Wochen |
| Nennt Seite 14 | Abweichung |

{{still:4}}

Das ist ein Fehler von dreien. Lass den ganzen Abschnitt neu laufen und prüfe auch seine anderen Aussagen.

> **1 VON 3**: Aussagen falsch: Abschnitt neu laufen lassen ([Quelle](https://platform.claude.com/docs/en/test-and-evaluate/strengthen-guardrails/reduce-hallucinations))

Sei ehrlich zu drei Prüfungen. Sie fangen offensichtliche Fehler und falsche Zitate schnell. Sie beweisen nicht, dass der Rest stimmt.

| Sie zeigen | Sie beweisen nicht |
| --- | --- |
| Offensichtliche Fehler, schnell | Alles andere stimmt |
| Ob Zitate echt sind | Nichts Wichtiges fehlt |

Bei einem Vertrag oder einer medizinischen Studie lies die Kernseiten selbst. Eine Stichprobe ist kein Beweis.

> Eine Stichprobe ist kein Beweis.

## Teil 5: Vertiefung: Lost in the Middle

*Im Video: 3:45–4:54*

Jetzt tiefer. Im Jahr zweitausenddreiundzwanzig veröffentlichten Nelson Liu und Kollegen eine Studie namens Lost in the Middle.

> Lost in the Middle

Später erschien sie in der Fachzeitschrift TACL, Band zwölf, im Jahr zweitausendvierundzwanzig.

> **TACL 2024**: Fachzeitschrift, Band 12 ([Quelle](https://aclanthology.org/2024.tacl-1.9/))

Der Test: zehn, zwanzig oder dreißig Dokumente, nur eines enthält die Antwort, und sie verschieben dieses Dokument.

1. 10, 20 oder 30 Dokumente
2. Eines hat die Antwort
3. Verschieben, messen

*Fragebeantwortung, NaturalQuestions-Open*

Das Ergebnis: eine U-förmige Kurve. Die Genauigkeit war am Anfang oder Ende am höchsten, in der Mitte am niedrigsten.

> **U-FÖRMIG**: hoch an Anfang und Ende, tief in der Mitte ([Quelle](https://arxiv.org/abs/2307.03172))

GPT drei Komma fünf Turbo, zwanzig Dokumente: Antwort zuerst fünfundsiebzig Komma acht Prozent. Antwort zehntes Dokument dreiundfünfzig Komma acht.

| Antwort in Dokument 1 | Antwort in Dokument 10 |
| --- | --- |
| 75,8 % richtig | 53,8 % richtig |
| Die beste Position | Nahe der Mitte |

{{still:5}}

Und ganz ohne Dokumente erreichte dasselbe Modell sechsundfünfzig Komma eins Prozent.

> **56,1 %**: Genauigkeit ganz ohne Dokumente ([Quelle](https://arxiv.org/abs/2307.03172))

Lag die Antwort in der Mitte, schnitten mehr Dokumente also schlechter ab als gar keine.

> Antwort in der Mitte: schlechter als ohne Dokumente.

Bleib beim Umfang ehrlich: Das waren Modelle von zweitausenddreiundzwanzig bei Fragebeantwortung. Es sagt nichts über heutige Modelle oder dein PDF.

| Die Studie zeigt | Sie zeigt nicht |
| --- | --- |
| Modelle von 2023 | Wie heutige Modelle sind |
| Fragen, Schlüssel-Wert-Suche | Dass dein PDF scheitert |

Was tun: Wichtiges an den Anfang oder ans Ende, kleinere Teile bevorzugen und mit einem versteckten Fakt testen.

- Wichtiges an Anfang oder Ende
- Kleinere Teile bevorzugen
- Test: 1 Fakt in der Mitte verstecken

Anthropic rät auch: lange Dokumente nach oben, die Frage ans Ende. In ihren Tests bis zu dreißig Prozent besser.

> **BIS ZU 30 %**: in Tests von Anthropic, Frage am Ende ([Quelle](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices))

Mach den Test mit dem versteckten Fakt: Wähle einen Fakt, den du kennst, auf einer mittleren Seite, fasse zusammen und sieh, ob er überlebt.

## Teil 6: Ab jetzt verweist jede Aussage auf eine Seite

*Im Video: 4:54–5:32*

Nächste Folge: bessere Prompts für jede Aufgabe.

> Als Nächstes: bessere Prompts schreiben

Zum Schluss: Zitate mit Seitenzahlen, ein Abschnitt nach dem anderen, dann drei Aussagen selbst prüfen.

1. Zitate plus Seiten
2. Abschnittsweise
3. 3 Aussagen prüfen

*Dann die Seite selbst öffnen*

Probier es heute: Wähle ein PDF, das du gut kennst, nutze den Zitat-Prompt und öffne drei zitierte Seiten.

- PDF wählen, das du kennst
- Zitat-Prompt ausführen
- 3 zitierte Seiten öffnen

Passen alle drei, vertrau der Zusammenfassung etwas mehr. Liegt eine daneben, lass den Abschnitt neu laufen.

| Alle 3 passen | 1 liegt daneben |
| --- | --- |
| Etwas mehr vertrauen | Abschnitt neu laufen |
| Immer noch kein Beweis | Andere Aussagen prüfen |

{{still:6}}

Sechsundsiebzig fiel auf vierundfünfzig in der Mitte, also lass nächstes Mal jede Aussage auf eine Seite verweisen, die du öffnen kannst.

> 76 → 54. Jede Aussage verweist auf eine Seite.

## Für Fortgeschrittene

### Die Zahlen im Video und ihre Quellen

| Zahl | Bedeutung | Quelle |
| --- | --- | --- |
| 1500–3000 | Token pro Seite, nur Text | [platform.claude.com](https://platform.claude.com/docs/en/build-with-claude/pdf-support) |
| ≤ 1568 | zusätzliche Bild-Token pro Seite | [platform.claude.com](https://platform.claude.com/docs/en/build-with-claude/pdf-support) |
| 1 VON 3 | Aussagen falsch: Abschnitt neu laufen lassen | [platform.claude.com](https://platform.claude.com/docs/en/test-and-evaluate/strengthen-guardrails/reduce-hallucinations) |
| TACL 2024 | Fachzeitschrift, Band 12 | [aclanthology.org](https://aclanthology.org/2024.tacl-1.9/) |
| 56,1 % | Genauigkeit ganz ohne Dokumente | [arxiv.org](https://arxiv.org/abs/2307.03172) |
| BIS ZU 30 % | in Tests von Anthropic, Frage am Ende | [platform.claude.com](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices) |

### So haben wir geprüft

Alle Links auf dieser Seite wurden am 2026-12-27 automatisch geprüft: Wir behalten nur Links, die auf einer offiziellen Domain HTTP 200 liefern (Primärdokumentation, GitHub-Repositorys, Fachartikel). Zahlen ohne prüfbare Quelle stehen nicht in der Tabelle. Dieses Video nutzt eine KI-generierte (synthetische) Stimme und per Code erstellte Bilder; die Fakten wurden anhand der verlinkten Quellen geprüft. Als angenommen markierte Zahlen sind Beispiele.

## Das Wichtigste

- Mehr Kontext ist nicht automatisch besser.
- Erst die relevanten Stellen zitieren, dann antworten.
- Die Doku rät auch, dichte PDFs zu teilen
- Prüfe die Überraschung am genauesten.
- Lost in the Middle
- Als Nächstes: bessere Prompts schreiben

## Häufige Fragen

### Was ist der Unterschied zwischen Du siehst und Du siehst nicht?

Deine PDF-Zusammenfassung birgt dasselbe Risiko. Du siehst glatte Sätze. Die Seite oder eine geänderte Zahl siehst du nicht.

### Was ist der Unterschied zwischen Bei 1500 pro Seite und Bei 3000 pro Seite?

Ein angenommener Bericht mit dreihundert Seiten: bei fünfzehnhundert pro Seite vierhundertfünfzigtausend Token, bei dreitausend neunhunderttausend.

### Was ist der Unterschied zwischen Einfache Zusammenfassung und Erst zitieren?

Eine einfache Zusammenfassung liefert glatten Text ohne Prüfbares. Erst zitieren legt Belege neben jede Aussage, das Prüfen geht schnell.

### Was ist der Unterschied zwischen Ein großer Prompt und Abschnittsweise?

Unsere Überlegung, kein Benchmark: kleinere Teile lassen weniger durcheinander geraten, und kleine Notizen sind leicht zu prüfen.

### Was ist der Unterschied zwischen Die Summary sagt und Seite 14 sagt?

Ein angenommenes Beispiel: Die Zusammenfassung sagt zwölf Wochen, mit Verweis auf Seite vierzehn. Seite vierzehn nennt aber acht Wochen.
