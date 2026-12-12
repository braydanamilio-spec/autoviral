---
id: video-hallucination
title: Warum erfindet KI Dinge und klingt sicher? (4 Gegenmittel)
description: Warum erfindet KI Dinge und klingt sicher? (4 Gegenmittel). Zusammenfassung pro Kapitel, belegte Zahlen und Tipps zum direkten Umsetzen.
date: 2026-12-12
order: 900
category: basics
flow: Was eine Halluzination ist>Bewertung belohnt Raten>Echte Messungen>Vertiefung: einmal gesehene Fakten>4 Wege, sie zu verringern
glance: Video=5:22, 7 Kapitel|Quellen=4 Primärquellen|Geprüft=2026-12-12
sources: [2509.04664] Why Language Models Hallucinate|https://arxiv.org/abs/2509.04664;;Why Language Models Hallucinate|https://arxiv.org/html/2509.04664v1;;Why language models hallucinate / OpenAI|https://openai.com/index/why-language-models-hallucinate/;;Reduce hallucinations - Claude Platform Docs|https://platform.claude.com/docs/en/test-and-evaluate/strengthen-guardrails/reduce-hallucinations
level: Einsteiger
verified: 2026-12-12
value: Companion to our own video: chapter timestamps, every number with a verified primary source, an expert layer and an FAQ.
format: video-walkthrough
opening: question
video: warum-erfindet-ki-dinge-und-klingt-sicher-4
status: draft_post
---

Drei Chatbots, eine einfache Frage, null richtige Antworten. Warum erfindet KI Dinge und klingt trotzdem so sicher?

Diese Seite gehört zum Video. Zusätzlich zum Video bekommen Sie Zeitmarken pro Kapitel, eine Tabelle der Zahlen mit Quellen, einen vertiefenden Teil für Technikinteressierte und häufige Fragen.

{{video}}

Forscher fragten jeden Chatbot nach dem Titel der Doktorarbeit eines Autors, im Mai zweitausendfünfundzwanzig.

Drei Chatbots nannten drei verschiedene Titel, mit Jahren von zweitausendzwei bis zweitausendsieben.

Keiner der drei Titel stimmte. Und auch keines der drei Jahre war richtig.

Fünf Stationen heute: was es ist, warum Bewertung Raten belohnt, echte Zahlen, seltene Fakten, vier Lösungen.

## Teil 1: Was eine Halluzination ist

*Im Video: 0:26–1:07*

Das nennt man Halluzination. OpenAI definiert sie als plausible, aber falsche Aussage eines Sprachmodells.

> Halluzination: plausible, aber falsche Aussagen.

Gefährlich ist der Ton. Ein wahrer und ein erfundener Satz lesen sich gleich glatt und konkret.

| Wahre Antwort | Erfundene Antwort |
| --- | --- |
| Flüssig | Flüssig |
| Konkrete Details | Konkrete Details |
| Sicherer Ton | Sicherer Ton |

Der Schreibstil allein verrät also nicht, was echt ist. Du brauchst eine Prüfung außerhalb des Textes.

> Der Stil verrät nicht, was echt ist. Prüfe außerhalb.

Ein Modell schreibt, indem es den nächsten Textteil vorhersagt. Es wählt ein wahrscheinliches Stück, dann das nächste.

1. Deine Frage
2. Nächstes Stück vorhersagen
3. Wiederholen
4. Flüssige Antwort

*Immer ein wahrscheinliches Stück*

Nichts in diesem Schritt zwingt es, den Fakt nachzuschlagen. Wahrscheinlicher Text ist kein geprüfter Fakt.

| Wahrscheinlicher Text | Geprüfter Fakt |
| --- | --- |
| Klingt richtig | Nachgeschlagen |
| Aus Mustern | Hat eine Quelle |

{{still:1}}

Frag nach dem Geburtstag eines unbekannten Menschen. Blindes Raten trifft trotzdem mit eins zu dreihundertfünfundsechzig.

> **1 / 365**: Chance, dass blindes Raten stimmt ([Quelle](https://openai.com/index/why-language-models-hallucinate/))

Ich weiß es nicht bringt sicher null Punkte. Bei reiner Genauigkeit wirkt das Raten also immer klüger.

| Ich weiß es nicht | Ein Datum raten |
| --- | --- |
| Sicher 0 Punkte | 1 zu 365 für Punkte |
| Ehrlich | Wirkt klüger |

## Teil 2: Bewertung belohnt Raten

*Im Video: 1:07–2:10*

Hier die Kernaussage eines Papers aus dem Jahr zweitausendfünfundzwanzig von Kalai und Kollegen.

> Unsere Tests belohnen Raten.

Modelle halluzinieren, weil Training und Bewertung Raten belohnen, statt Unsicherheit zuzugeben.

1. Training belohnt Raten
2. Bewertung belohnt Raten
3. Gewohnheit zu raten

*Unsicherheit zugeben bringt nichts*

Stell dir eine Multiple-Choice-Prüfung ohne Abzug vor. Leer gibt nichts. Wildes Raten kann Punkte bringen.

| Leer lassen | Trotzdem raten |
| --- | --- |
| Sicher 0 Punkte | Kann punkten |
| Ehrlich | Höherer Schnitt |

{{still:2}}

Ein kluger Schüler beantwortet also jede Frage. Modelle werden genauso bewertet und lernen dieselbe Gewohnheit.

> Kein Abzug für Falsches? Beantworte alles.

Rechnen wir. Angenommen, hundert schwere Fragen, und jeder Tipp stimmt mit fünfundzwanzig Prozent.

> **100 × 25%**: angenommen: 100 schwere Fragen, 25 % pro Tipp ([Quelle](https://arxiv.org/html/2509.04664v1))

Alles zu raten bringt fünfundzwanzig Punkte. Jedes Mal ich weiß es nicht zu sagen bringt null.

| Immer raten | Immer: weiß nicht |
| --- | --- |
| 25 richtig | 0 richtig |
| 25 Punkte | 0 Punkte |

Jetzt eine neue Regel: Eine falsche Antwort kostet drei Punkte. Richtig bringt weiter einen. Weiß nicht gibt null.

> Richtig +1 · Falsch −3 · Weiß nicht 0

Hundert Fragen raten bringt jetzt fünfundzwanzig Punkte und kostet zweihundertfünfundzwanzig. Zusammen minus zweihundert.

> **25 − 225 = −200**: angenommen: 25 richtig, 75 falsch × 3 Punkte ([Quelle](https://arxiv.org/html/2509.04664v1))

Plötzlich gewinnt das Schweigen. Gleiches Modell, gleiche Fragen, aber eine neue Regel kehrt die Strategie um.

> Ändere die Regel, und Schweigen gewinnt.

Das Paper schlägt vor, das Konfidenzziel in der Frage selbst zu nennen, damit das Modell die Regel kennt.

1. Ziel nennen
2. Modell kennt Regel
3. Darunter: schweigen

*Die Regel steht im Prompt*

Zum Beispiel: Antworte nur bei über fünfundsiebzig Prozent Sicherheit, denn Falsches kostet drei Punkte.

> **75% ↔ −3**: 75 % Sicherheit passen zu 3 Punkten Abzug ([Quelle](https://arxiv.org/html/2509.04664v1))

## Teil 3: Echte Messungen

*Im Video: 2:10–3:18*

OpenAI veröffentlichte einen Vergleich auf dem Fragensatz SimpleQA. Er misst für jedes Modell drei Raten.

- Enthaltung: weiß nicht
- Genauigkeit: richtig
- Fehler: falsch

Das ältere Modell o4-mini antwortete fast immer. Es enthielt sich nur in einem Prozent der Fälle.

> **1%**: antwortete fast immer ([Quelle](https://openai.com/index/why-language-models-hallucinate/))

Der Preis fürs Immer-Antworten: Genauigkeit vierundzwanzig Prozent, und die Fehlerrate stieg auf fünfundsiebzig Prozent.

> **75%**: richtig 24 % · falsch 75 % ([Quelle](https://openai.com/index/why-language-models-hallucinate/))

Das Modell gpt-5-thinking-mini enthielt sich bei zweiundfünfzig Prozent der Fragen. Es sagte viel öfter ich weiß es nicht.

> Bei 52 % der Fragen: weiß ich nicht.

Seine Genauigkeit lag bei zweiundzwanzig Prozent, fast gleich. Aber die Fehlerrate sank auf sechsundzwanzig Prozent.

> **26%**: richtig 22 % · falsch 26 % ([Quelle](https://openai.com/index/why-language-models-hallucinate/))

Nur nach Genauigkeit gewinnt das ältere o4-mini, vierundzwanzig zu zweiundzwanzig Prozent. Ein kleiner Vorsprung.

| o4-mini | gpt-5-thinking-mini |
| --- | --- |
| Genauigkeit 24 % | Genauigkeit 22 % |
| Kleiner Vorsprung | Etwas niedriger |

Nach Fehlern verliert es deutlich, fünfundsiebzig zu sechsundzwanzig Prozent. Eine einzige Zahl führt dich in die Irre.

| o4-mini | gpt-5-thinking-mini |
| --- | --- |
| Fehler 75 % | Fehler 26 % |
| Verliert deutlich | Viel weniger |

Eine ehrliche Einschränkung: Das sind OpenAIs eigene Zahlen, auf nur einem Fragensatz. Bei dir kann es anders sein.

> Ein Anbieter, ein Fragensatz. Miss selbst.

Miss es also selbst. Wähle zwanzig Fragen, deren Antwort du kennst, und stelle der KI jede davon.

1. 20 bekannte Fragen
2. KI jede fragen
3. Jede Antwort sortieren

*Dieselben 20 Fragen für jedes Modell*

Sortiere die Antworten in drei Stapel: richtig, falsch und weiß nicht. Dann vergleiche zwei Modelle mit denselben zwanzig.

- Richtig
- Falsch
- Weiß nicht

Wirf Unwissen nicht mit falsch zusammen. Weiß nicht schickt dich zum Prüfen. Eine sichere Falschantwort wird geglaubt.

| Sicher falsch | Weiß nicht |
| --- | --- |
| Du glaubst es | Du prüfst nach |
| Niemand prüft | Geringeres Risiko |

{{still:3}}

## Teil 4: Vertiefung: einmal gesehene Fakten

*Im Video: 3:18–3:53*

Warum sind manche Fragen riskanter? Manche Fakten folgen Mustern, wie Grammatik. Andere nicht, wie Geburtstage.

1. Muster: Grammatik
2. Willkürlich: Geburtstage
3. Nur abrufen

*Willkürliche Fakten folgen keinem Muster*

Kein Nachdenken führt zu einem Geburtstag. Du kannst ihn nur abrufen, falls du ihn gesehen hast.

> Einen Geburtstag kann man nicht herleiten. Nur abrufen.

Das Paper nennt ein Beispiel: Angenommen, zwanzig Prozent der Geburtstagsfakten stehen genau einmal in den Trainingsdaten.

> **20%**: Beispiel des Papers: Geburtstagsfakten genau einmal gesehen ([Quelle](https://arxiv.org/html/2509.04664v1))

Dann ist zu erwarten, dass ein Basismodell bei mindestens zwanzig Prozent dieser Geburtstagsfragen halluziniert.

1. 20 % einmal gesehen
2. Basismodell
3. Halluziniert bei mind. 20 %

*Beispiel des Papers, zu Basismodellen*

Fakten dagegen, die immer wieder vorkommen, wie Einsteins Geburtstag, sind selten falsch.

| Selten | Häufig |
| --- | --- |
| Unbekannte Personen | Einsteins Geburtstag |
| Nischenzahlen | Oft wiederholt |
| Prüfen nötig | Selten falsch |

{{still:4}}

Die Faustregel ist einfach: Je seltener der Fakt, desto mehr musst du ihn selbst prüfen.

> Je seltener der Fakt, desto mehr prüfen.

## Teil 5: 4 Wege, sie zu verringern

*Im Video: 3:53–4:48*

Anthropics Leitfaden nennt Wege gegen Halluzinationen. Hier sind vier Lösungen, die du heute nutzen kannst.

- Weiß nicht erlauben
- Erst zitieren
- Jede Aussage belegen
- Nur eigene Dokumente

Lösung eins: Lass die KI sagen, dass sie es nicht weiß. Eine Zeile im Prompt sagt ihr, nicht zu raten.

Anthropics Leitfaden sagt, diese Erlaubnis kann falsche Informationen stark senken. Sie kostet einen Satz.

> Erlaubnis für weiß nicht: viel weniger Falsches.

Lösung zwei: Bei langen Dokumenten soll die KI zuerst wörtliche Zitate ziehen und nur daraus antworten.

1. Langes Dokument
2. Wörtliche Zitate
3. Aus Zitaten antworten

*Dann nur daraus antworten*

Wann solltest du das tun? Anthropic empfiehlt es für Dokumente über zwanzigtausend Token.

> **20.000 Token**: empfohlene Schwelle fürs Erst-Zitieren ([Quelle](https://platform.claude.com/docs/en/test-and-evaluate/strengthen-guardrails/reduce-hallucinations))

Lösung drei: Verlange für jede Aussage ein stützendes Zitat. Ohne Zitat wird die Aussage zurückgezogen.

- Jede Aussage braucht ein Zitat
- Kein Zitat: Aussage zurückziehen

Lösung vier: Beschränke die KI auf die Dokumente, die du gibst, nicht auf ihr Allgemeinwissen.

1. Deine Dokumente
2. Nur daraus antworten
3. Kein Allgemeinwissen

*Begrenze, woraus sie schöpfen darf*

Ein Bonus-Check: Stelle dieselbe Frage mehrmals. Drei Läufe, drei verschiedene Antworten? Das ist wohl geraten.

> **3 LÄUFE · 3 ANTWORTEN**: verschiedene Antworten = wohl geraten ([Quelle](https://platform.claude.com/docs/en/test-and-evaluate/strengthen-guardrails/reduce-hallucinations))

Aber vertraue dem nicht blind. Eine wiederholte Antwort kann falsch sein. Diese Lösungen senken Fehler, beseitigen sie nicht.

| Mythos | Fakt |
| --- | --- |
| Guter Prompt beendet es | Es senkt nur |
| Gleiche Antwort = wahr | Quelle trotzdem prüfen |

{{still:5}}

## Teil 6: Ab jetzt erkennst du das Raten, bevor du vertraust

*Im Video: 4:48–5:22*

Nächste Folge: MCP, ein Standard für KI-Tools.

> Weiter: MCP, ein Standard für KI-Tools

Zum Schluss: KI sagt wahrscheinlichen Text voraus. Bewertung belohnt Raten. Seltene Fakten sind am riskantesten.

1. Sagt wahrscheinlichen Text voraus
2. Bewertung belohnt Raten
3. Seltene Fakten = höchstes Risiko

*Flüssig heißt nicht wahr*

{{still:6}}

Probier es jetzt: Erlaube weiß nicht, verlange Zitate, frage zweimal und prüfe seltene Fakten selbst.

- Weiß nicht erlauben
- Zitate verlangen
- Zweimal fragen, vergleichen
- Seltene Fakten selbst prüfen

Drei Chatbots klangen sicher und lagen alle falsch, weil Raten billig ist. Mach also beim nächsten Mal weiß nicht sicher.

> KI klingt sicher, weil Raten billig ist.

## Für Fortgeschrittene

### Die Zahlen im Video und ihre Quellen

| Zahl | Bedeutung | Quelle |
| --- | --- | --- |
| 1 / 365 | Chance, dass blindes Raten stimmt | [openai.com](https://openai.com/index/why-language-models-hallucinate/) |
| 100 × 25% | angenommen: 100 schwere Fragen, 25 % pro Tipp | [arxiv.org](https://arxiv.org/html/2509.04664v1) |
| 25 − 225 = −200 | angenommen: 25 richtig, 75 falsch × 3 Punkte | [arxiv.org](https://arxiv.org/html/2509.04664v1) |
| 75% ↔ −3 | 75 % Sicherheit passen zu 3 Punkten Abzug | [arxiv.org](https://arxiv.org/html/2509.04664v1) |
| 1% | antwortete fast immer | [openai.com](https://openai.com/index/why-language-models-hallucinate/) |
| 75% | richtig 24 % · falsch 75 % | [openai.com](https://openai.com/index/why-language-models-hallucinate/) |
| 26% | richtig 22 % · falsch 26 % | [openai.com](https://openai.com/index/why-language-models-hallucinate/) |
| 20% | Beispiel des Papers: Geburtstagsfakten genau einmal gesehen | [arxiv.org](https://arxiv.org/html/2509.04664v1) |
| 20.000 Token | empfohlene Schwelle fürs Erst-Zitieren | [platform.claude.com](https://platform.claude.com/docs/en/test-and-evaluate/strengthen-guardrails/reduce-hallucinations) |
| 3 LÄUFE · 3 ANTWORTEN | verschiedene Antworten = wohl geraten | [platform.claude.com](https://platform.claude.com/docs/en/test-and-evaluate/strengthen-guardrails/reduce-hallucinations) |

### So haben wir geprüft

Alle Links auf dieser Seite wurden am 2026-12-12 automatisch geprüft: Wir behalten nur Links, die auf einer offiziellen Domain HTTP 200 liefern (Primärdokumentation, GitHub-Repositorys, Fachartikel). Zahlen ohne prüfbare Quelle stehen nicht in der Tabelle. Die Stimme in diesem Video ist KI-generiert (synthetische Stimme), die Grafiken entstehen per Code. Diese deutsche Fassung wurde noch nicht von Muttersprachlern geprüft. Fakten anhand der verlinkten Quellen geprüft; als Annahme markierte Zahlen dienen nur zur Veranschaulichung.

## Das Wichtigste

- Halluzination: plausible, aber falsche Aussagen.
- Unsere Tests belohnen Raten.
- Bei 52 % der Fragen: weiß ich nicht.
- Willkürliche Fakten folgen keinem Muster
- Eine zusätzliche Zeile im Prompt
- Weiter: MCP, ein Standard für KI-Tools

## Häufige Fragen

### Was ist der Unterschied zwischen Wahre Antwort und Erfundene Antwort?

Gefährlich ist der Ton. Ein wahrer und ein erfundener Satz lesen sich gleich glatt und konkret.

### Was ist der Unterschied zwischen Wahrscheinlicher Text und Geprüfter Fakt?

Nichts in diesem Schritt zwingt es, den Fakt nachzuschlagen. Wahrscheinlicher Text ist kein geprüfter Fakt.

### Was ist der Unterschied zwischen Ich weiß es nicht und Ein Datum raten?

Ich weiß es nicht bringt sicher null Punkte. Bei reiner Genauigkeit wirkt das Raten also immer klüger.

### Was ist der Unterschied zwischen Leer lassen und Trotzdem raten?

Stell dir eine Multiple-Choice-Prüfung ohne Abzug vor. Leer gibt nichts. Wildes Raten kann Punkte bringen.

### Was ist der Unterschied zwischen Immer raten und Immer: weiß nicht?

Alles zu raten bringt fünfundzwanzig Punkte. Jedes Mal ich weiß es nicht zu sagen bringt null.
