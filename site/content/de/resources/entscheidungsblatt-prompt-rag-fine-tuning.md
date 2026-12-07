---
id: choose-approach
title: "Prompting, RAG oder Fine-Tuning: So wählst du richtig"
description: "Prompting, RAG und Fine-Tuning im direkten Vergleich: eine Entscheidungstabelle mit Punkten, ein Symptom-Wegweiser und ein Test mit 30 Fällen, den du vor jeder Geldausgabe durchführen kannst."
date: 2026-12-02
updated: 2026-12-02
verified: 2026-12-02
format: head-to-head
tags: Prompting | RAG | Fine-Tuning | Evaluation | Entscheidungshilfe
value: "Eine gewichtete Bewertungstabelle und eine Testmethode mit kleinem Testset helfen dir, zwischen Prompting, RAG und Fine-Tuning mit Belegen statt aus Gewohnheit zu wählen."
image: /img/resources/prompt-rag-finetune-decision-sheet.svg
image_alt: "Balkendiagramm mit der gewichteten Punktzahl für Prompting, RAG und Fine-Tuning in einem Beispielprojekt für einen Support-Bot"
---

Ein Team baut einen Support-Bot. Die Antworten sind höflich, aber bei der Rückerstattungsregel falsch. Jemand sagt: „Wir brauchen Fine-Tuning.“ Jemand anderes sagt: „Wir brauchen eine Vektordatenbank.“ Beide raten. Die falschen Antworten kommen von fehlenden Fakten, und eine der drei Optionen behebt das deutlich besser als die anderen. Diese Seite stellt die drei Optionen nebeneinander und zeigt dann, wie du sie mit deinen eigenen Zahlen bewertest.

![Beispiel für gewichtete Punktzahlen: Prompting 33, RAG 45, Fine-Tuning 20 (hypothetisches Projekt)|Gewichtete Punktzahl für ein Beispielprojekt. Deine Gewichte werden anders aussehen.](/img/resources/prompt-rag-finetune-decision-sheet.svg)

## Die drei Optionen in einem Atemzug

- **Prompting** ändert, was du fragst. Du schreibst klarere Anweisungen, ergänzt Beispiele und legst ein Format fest.
- **RAG** (Retrieval-Augmented Generation) ändert, was das Modell sieht. Deine Software sucht den passenden Text heraus und legt ihn in den Prompt. Siehe [RAG für Einsteiger](@guide:rag).
- **Fine-Tuning** ändert, wie sich das Modell verhält. Du trainierst es weiter mit Beispielen für die Ausgabe, die du haben willst.

Eine nützliche Regel aus dem Genauigkeitsleitfaden von OpenAI: Teile Probleme in **Kontextprobleme** (dem Modell fehlt Wissen) und **Verhaltensprobleme** (Format, Ton oder Argumentation sind uneinheitlich). Kontextprobleme sprechen für RAG. Verhaltensprobleme sprechen für Fine-Tuning. Beides beginnt mit Prompting, denn einen guten Prompt zu schreiben zwingt dich zu definieren, was „gut“ bedeutet.

## Direktvergleich

| Kriterium | Prompting | RAG | Fine-Tuning |
| --- | --- | --- | --- |
| Was es ändert | Die Frage | Die Belege im Prompt | Die Gewohnheiten des Modells |
| Behebt fehlende Fakten | Nur, wenn du sie einfügst | Ja, das ist seine Aufgabe | Schlecht; Fakten veralten |
| Umgang mit Fakten, die sich wöchentlich ändern | Erneut einfügen | Dokument neu indexieren | Neu trainieren |
| Kann Quellen zeigen | Nur, wenn eingefügt | Ja, du weißt, welcher Chunk verwendet wurde | Nein |
| Behebt Ton, Format, strikten Stil | Oft, mit Beispielen | Nicht seine Aufgabe | Ja, in großem Maßstab |
| Zeit zum Ausprobieren | Minuten | Stunden bis Tage | Tage oder mehr |
| Wer es pflegt | Wer den Prompt besitzt | Wer die Dokumente besitzt | Wer die Trainingsdaten besitzt |
| Typischer Fehler | Der Prompt wird riesig und brüchig | Das Retrieval liefert den falschen Chunk | Trainingsdaten zu klein oder anders als echte Eingaben |

Sieh diese Tabelle als Ausgangspunkt. Funktionen und Limits der Anbieter ändern sich, also prüfe die aktuelle Dokumentation, bevor du dich festlegst (siehe Quellen).

## Bewerte es für dein eigenes Projekt

Wähle 4 bis 6 Kriterien, die dir wichtig sind. Gib jedem ein Gewicht von 1 bis 3. Bewerte jede Option von 1 (schlecht) bis 5 (gut). Multipliziere und addiere.

Hier ein hypothetischer Support-Bot. Die Gewichte und Bewertungen sind Annahmen zur Veranschaulichung, keine Messwerte.

| Kriterium | Gewicht | Prompting | RAG | Fine-Tuning |
| --- | --- | --- | --- | --- |
| Antworten bleiben aktuell | 3 | 2 | 5 | 1 |
| Muss eine Quelle nennen | 3 | 2 | 5 | 1 |
| Einheitlicher Hausstil | 2 | 3 | 3 | 5 |
| Geringer Einrichtungsaufwand | 2 | 5 | 3 | 1 |
| Geringer Pflegeaufwand | 1 | 5 | 3 | 2 |

Gewichtete Summen: Prompting = 3 x 2 + 3 x 2 + 2 x 3 + 2 x 5 + 1 x 5 = **33**. RAG = 15 + 15 + 6 + 6 + 3 = **45**. Fine-Tuning = 3 + 3 + 10 + 2 + 2 = **20**.

RAG gewinnt hier, weil Aktualität und Quellenangaben am stärksten gewichtet sind. Ändere die Gewichte, und das Ergebnis ändert sich. Müsste dieser Bot für Millionen von Antworten eine einzige starre Stimme haben und wären die Fakten statisch, würde Fine-Tuning aufsteigen. Es geht nicht um den Sieger. Es geht darum, dass die Entscheidung jetzt aufgeschrieben ist und sich darüber streiten lässt.

## Welches Symptom siehst du?

| Was du siehst | Wahrscheinliche Ursache | Erster Schritt |
| --- | --- | --- |
| Vage Antworten oder falsches Format | Unklare Anfrage | Besserer Prompt, 2 oder 3 Beispiele |
| Kennt deine Dokumente nicht | Fehlender Kontext | RAG, oder die Dokumente einfügen, wenn sie passen |
| Fakten ändern sich oft | Veraltetes Wissen | RAG |
| Muss zeigen, woher eine Antwort stammt | Keine Nachvollziehbarkeit | RAG mit Quellennamen |
| Immer dieselbe strikte Stimme bei hohem Volumen, der Prompt wächst weiter | Verhalten | Fine-Tuning, oder zuerst den Prompt vereinfachen |

## Ein Test mit 30 Fällen, den du diese Woche durchführen kannst

Miss, bevor du irgendeinen teuren Schritt gehst. Der Leitfaden von OpenAI empfiehlt ein Evaluationsset mit mindestens 20 Fragen und bekannten guten Antworten. Die Dokumentation von Anthropic ergänzt, dass Evals die echte Aufgabe abbilden und Randfälle enthalten sollten.

1. Schreibe **30 realistische Fragen** aus echten Tickets oder E-Mails. Nimm 5 knifflige dazu und 3, bei denen die richtige Antwort „Ich weiß es nicht“ lautet.
2. Schreibe für jede die erwartete Antwort in einer Zeile auf.
3. Lege drei Prüfungen fest, jede einen Punkt wert: **korrekt**, **richtiges Format**, **richtiger Ton**. Höchstpunktzahl = 90.
4. Lege 10 Fälle beiseite. Optimiere nicht auf sie hin. Sie sind deine Schlussprüfung.
5. Lasse den aktuellen Prompt laufen. Notiere die Punktzahl und bei jedem Fehler die Ursache: fehlender Fakt, falsches Format, falscher Ton, erfundenes Detail.
6. Ändere **eine** Sache. Lasse dieselben 30 Fälle erneut laufen.

Ein durchgerechnetes Beispiel mit erfundenen Zahlen: Der Ausgangs-Prompt erreicht korrekt 18/30, Format 21/30, Ton 27/30 = 66/90 (73 %). Von den 12 falschen Antworten fehlen bei 10 Fakten. Das ist ein Kontextproblem, also ergänzt du ein Retrieval über die Richtliniendokumente. Der erneute Lauf ergibt korrekt 27/30, Format 21/30, Ton 27/30 = 75/90 (83 %). Das Format hat sich nicht bewegt, was dir sagt, dass Retrieval bei diesen 9 Fehlern nicht die Lösung war. Ein straffer Prompt mit zwei Beispielen ist der nächste günstige Schritt, nicht Fine-Tuning.

## Häufige Fehler

- **Fine-Tuning, um Fakten hinzuzufügen.** Es vermittelt Gewohnheiten gut und sich ändernde Fakten schlecht. Nutze Retrieval für Fakten.
- **RAG für drei Seiten bauen.** Wenn der Text in den Prompt passt, füge ihn ein.
- **Keine Ausgangsmessung.** Ohne erste Punktzahl kannst du nicht sagen, ob eine Änderung geholfen hat.
- **Mit den Fällen testen, auf die du optimiert hast.** Behalte ein zurückgehaltenes Set.
- **Drei Dinge auf einmal ändern.** Du wirst nicht wissen, was gewirkt hat.

## Tiefer einsteigen

**Retrieval braucht eine eigene Bewertung.** Wenn der richtige Chunk das Modell nie erreicht, kann dich kein Prompt retten. Protokolliere für jede Testfrage, ob die richtige Passage unter den obersten Treffern war. Verbessere Chunking und Suche, bevor du den Generator anfasst.

**Kombinieren ist normal.** Ein häufiges ausgereiftes Setup besteht aus einem guten Prompt, Retrieval für Wissen und manchmal einem kleinen Fine-Tuning für Format oder Stil. Der Leitfaden von OpenAI sagt, du solltest Fine-Tuning nur dann mit RAG kombinieren, wenn sowohl Kontext als auch Verhalten Arbeit brauchen.

**Qualität der Fine-Tuning-Daten schlägt Menge.** Trainingsbeispiele sollten wie Produktionseingaben aussehen, und du brauchst ein zurückgehaltenes Validierungsset. Plane, wer die Daten aktualisiert, wenn sich dein Produkt ändert.

**Kosten sind eine Annahme, keine Konstante.** Vergleiche die Kosten pro Anfrage (längere Prompts durch Retrieval) mit den einmaligen Trainingskosten und den Hosting-Regeln deines Anbieters. Nutze die aktuelle Preisseite deines Anbieters, nicht eine Zahl aus diesem Leitfaden.

**Wo dieser Rat nicht gilt.** Sicherheitskritische Bereiche brauchen eine fachliche Prüfung über diese Tests hinaus. Sehr kleine Aufgaben brauchen nichts davon: Schreibe den Prompt und liefere aus.

## Häufige Fragen

### Sollte ich immer mit Prompting anfangen?
Ja, in fast allen Fällen. Es ist günstig, schnell und zwingt dich, Erfolg zu definieren. Geh nur weiter, wenn dein Test eine Lücke zeigt, die Prompting nicht schließen kann.

### Ist RAG besser als Fine-Tuning?
Sie lösen verschiedene Probleme. RAG liefert Wissen zum Zeitpunkt der Frage. Fine-Tuning formt das Verhalten. Wähle nach Symptom, nicht nach Mode.

### Wie viele Testfälle reichen aus?
Zwanzig bis fünfzig realistische Fälle sind ein praktischer Start, wie im Leitfaden von OpenAI. Mehr ist besser, wenn du sie hast. Decke auch knifflige Fälle und „Ich weiß es nicht“-Fälle ab.

### Kann ich ein Modell per Fine-Tuning meine Dokumente lehren?
Es kann einige Inhalte aufnehmen, aber Aktualisierungen sind langsam, und du kannst nicht auf eine Quelle verweisen. Bei Dokumenten, die sich ändern, passt Retrieval sicherer.

### Was, wenn der Test zeigt, dass Prompting schon reicht?
Dann höre auf. Die günstigste Option, die deinen Test besteht, ist die richtige.

## Quellen

Zuletzt geprüft: 2026-12-02.

- [OpenAI: Optimizing LLM accuracy](https://developers.openai.com/api/docs/guides/optimizing-llm-accuracy)
- [Anthropic: Define success criteria and build evaluations](https://platform.claude.com/docs/en/test-and-evaluate/develop-tests)
- [Lewis et al., Retrieval-Augmented Generation for Knowledge-Intensive NLP Tasks (arXiv 2005.11401)](https://arxiv.org/abs/2005.11401)

## Verwandte Themen

- [RAG für Einsteiger](@guide:rag)
- [RAG-Tutorial zum Selbermachen](@guide:rag-hands-on-tutorial)
- [Leitfaden zum Prompt Engineering](@guide:prompt-engineering-guide)
- [Warum KI sich Dinge ausdenkt](@guide:hallucination)
- [Kontextfenster erklärt](@guide:context)

## Checkliste zum Ausdrucken {#print}

### Die Reihenfolge

- [ ] Ich lege fest, wie eine gute Antwort aussieht.
- [ ] Ich probiere zuerst Prompting.
- [ ] Ich ergänze RAG, wenn dem Modell Wissen fehlt.
- [ ] Ich erwäge Fine-Tuning für Verhalten, Stil oder Format in großem Maßstab.

### Evaluation

- [ ] Ich habe 20 bis 50 realistische Testfälle geschrieben.
- [ ] Ich habe knifflige Fälle und „Ich weiß es nicht“-Fälle aufgenommen.
- [ ] Ich habe die Bewertung festgelegt: korrekt, richtiges Format, richtiger Ton.
- [ ] Ich habe einige Fälle als Schlussprüfung beiseitegelegt.
- [ ] Ich habe gemessen, bevor ich etwas geändert habe.
- [ ] Ich habe jeweils nur eine Sache geändert und dieselben Fälle erneut laufen lassen.

### Bevor du eine teure Option wählst

- [ ] Ich habe belegt, dass Prompting nicht ausreicht.
- [ ] Ich weiß, wer die Dokumente oder Trainingsdaten pflegt.
- [ ] Ich habe die aktuelle Dokumentation des Anbieters auf Unterstützung und Limits geprüft.

Erst der Prompt, für Wissen das Retrieval, für Verhalten das Fine-Tuning, und die Belege entscheiden.
