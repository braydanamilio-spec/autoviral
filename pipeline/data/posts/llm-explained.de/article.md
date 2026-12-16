---
id: video-llm-explained
title: Was ist ein LLM? Es sagt das nächste Wort voraus, schlägt nichts nach, und warum flüssig nicht wahr heißt
description: Was ist ein LLM? Es sagt das nächste Wort voraus, schlägt nichts nach, und warum flüssig nicht wahr heißt. Zusammenfassung pro Kapitel, belegte Zahlen…
date: 2026-12-16
order: 900
category: basics
flow: Schlägt es nach?>Woher kommen die Muster?>Tiefer: Aufmerksamkeit>Warum flüssig nicht immer wahr ist>Stärken und Schwächen
glance: Video=5:44, 8 Kapitel|Quellen=7 Primärquellen|Geprüft=2026-12-16
sources: LLMs: What's a large language model? / Machine Learning / Google for Developers|https://developers.google.com/machine-learning/crash-course/llm/transformers;;[1706.03762] Attention Is All You Need|https://arxiv.org/abs/1706.03762;;[2005.14165] Language Models are Few-Shot Learners|https://arxiv.org/abs/2005.14165;;[2203.02155] Training language models to follow instructions with human feedback|https://arxiv.org/abs/2203.02155;;Tracing the thoughts of a large language model \ Anthropic|https://www.anthropic.com/research/tracing-thoughts-language-model;;[2509.04664] Why Language Models Hallucinate|https://arxiv.org/abs/2509.04664;;Reduce hallucinations - Claude Platform Docs|https://platform.claude.com/docs/en/test-and-evaluate/strengthen-guardrails/reduce-hallucinations
level: Einsteiger
verified: 2026-12-16
value: Companion to our own video: chapter timestamps, every number with a verified primary source, an expert layer and an FAQ.
format: video-walkthrough
opening: question
video: was-ist-ein-llm-es-sagt-das-nachste
status: draft_post
---

Schlägt ein Chatbot Antworten nach oder macht er dreihundert Vermutungen? Bei einer angenommenen Antwort rät er, und schlägt nie nach.

Diese Seite gehört zum Video. Zusätzlich zum Video bekommen Sie Zeitmarken pro Kapitel, eine Tabelle der Zahlen mit Quellen, einen vertiefenden Teil für Technikinteressierte und häufige Fragen.

{{video}}

Eine Suchmaschine findet eine Seite, die schon existiert. Ein Sprachmodell schreibt stattdessen eine ganz neue Antwort.

Heute drei Fragen. Schlägt es etwas nach? Woher kommen seine Muster? Und warum ist flüssig nicht wahr?

## Teil 1: Schlägt es nach?

*Im Video: 0:18–1:04*

Zuerst drei verbreitete Irrtümer: Es durchsucht das Web, es speichert Kopien aller Seiten, und sicherer Ton heißt richtig.

- Es durchsucht das Web
- Es speichert Kopien
- Sicherer Ton ist richtig

Googles Kurs zu maschinellem Lernen nennt ein Sprachmodell im Kern einen Autovervollständigungs-Mechanismus. Das ist wirklich die Kernidee.

> **AUTOVERVOLLSTÄNDIGEN**: so beschreibt Googles Kurs ein LLM ([Quelle](https://developers.google.com/machine-learning/crash-course/llm/transformers))

So läuft die Schleife: Es liest den bisherigen Text, bewertet jedes mögliche nächste Stück, wählt eines und wiederholt.

1. Text lesen
2. Stücke bewerten
3. Eins wählen

*Weiter, bis die Antwort fertig ist*

Ein erfundenes Beispiel: Nach die Katze saß auf der bewertet es Optionen wie Matte, Sofa oder Dach.

Eine Rechnung mit einer Annahme. Eine Antwort mit dreihundert Token heißt dreihundert einzelne Wahlen, jede bewertet alle Stücke.

1. 300 Token angenommen
2. 300 Einzelwahlen
3. Je alle bewertet

*Die 300 ist angenommen*

{{still:1}}

Jedes Stück heißt Token. Laut Googles Kurs kann ein Token ein Wort, ein Wortteil oder ein einzelnes Zeichen sein.

- Ein ganzes Wort
- Ein Wortteil
- Ein einzelnes Zeichen

Eine lange Antwort ist also eine Kette kleiner Wahlen, Stück für Stück. Kein Schritt schlägt ein Buch auf.

> **1 STÜCK PRO SCHRITT**: Antwort = Kette von Wahlen ([Quelle](https://developers.google.com/machine-learning/crash-course/llm/transformers))

## Teil 2: Woher kommen die Muster?

*Im Video: 1:04–2:02*

Warum rät es gut? Es wurde mit riesigen Textmengen vortrainiert: raten, vergleichen, dann anpassen.

1. Text rein
2. Nächstes raten
3. Weniger falsch werden

*Im riesigen Maßstab wiederholt*

Das GPT-3-Paper beschreibt genau das: ein Modell, vortrainiert auf viel Text, danach mit Aufgaben in einfachen Worten.

> Auf Text vortrainiert, Aufgaben in einfachen Worten.

Die Zahlen, die es anpasst, heißen Parameter. Googles Kurs nennt bei großen Modellen Hunderte Milliarden, sogar Billionen.

> **HUNDERTE MILLIARDEN**: Parameter eines großen Modells, bis Billionen ([Quelle](https://developers.google.com/machine-learning/crash-course/llm/transformers))

Gelernte Zahlen sind keine Bibliothek. Eine Datenbank speichert exakte Einträge, ein Modell speichert Muster und baut jede Antwort neu.

| Datenbank | Sprachmodell |
| --- | --- |
| Speichert exakte Einträge | Speichert Muster |
| Holt genau eine Zeile | Baut jede Antwort |

{{still:2}}

Anthropics Forschung sagt es klar: Diese Modelle lernen ihre Strategien aus Daten, statt Zeile für Zeile programmiert zu werden.

> Sie lernen ihre Strategien aus Daten.

Ihr Beispiel: Frage nach der Hauptstadt des Bundesstaats von Dallas. Das Modell verbindet Dallas mit Texas, dann Texas mit Austin.

1. Dallas liegt in Texas
2. Hauptstadt: Austin
3. Antwort: Austin

*Zwei Fakten kombiniert*

Es kombiniert Fakten, statt einen aufzusagen. Tausch Texas gegen Kalifornien, und die Antwort wird Sacramento.

| Texas | Kalifornien |
| --- | --- |
| Dallas liegt in Texas | Neuer Staat eingesetzt |
| Antwort: Austin | Antwort: Sacramento |

Dieselbe Forschung fand: Beim Reimen wählt das Modell zuerst das Endwort, zum Beispiel Rabbit.

1. Reim wählen
2. Zeile planen
3. Darauf zuschreiben

*Von Forschern im Modell gesehen*

Dann schreibt es auf dieses Wort zu. Nur der gedruckte Text kommt stückweise; der Plan entsteht früher.

| Was du siehst | Was die Forschung fand |
| --- | --- |
| Text erscheint stückweise | Reim zuerst gewählt |
| Ein Stück nach dem anderen | Dann darauf zugeschrieben |

## Teil 3: Tiefer: Aufmerksamkeit

*Im Video: 2:02–2:44*

Innen nutzt ein Transformer Selbstaufmerksamkeit. Für jedes Token fragt er, wie stark jedes andere Token seine Bedeutung prägt.

1. Jedes Token
2. Sieht die anderen
3. Gewichtet Bezüge

*Jedes Token mit jedem verglichen*

{{still:3}}

Nimm einen Satz mit elf Wörtern. Jedes Wort betrachtet die anderen zehn, bevor das Modell seine Bedeutung festlegt.

> **10**: andere Wörter pro Wort in einem 11-Wort-Satz ([Quelle](https://developers.google.com/machine-learning/crash-course/llm/transformers))

Jede Schicht hat mehrere Köpfe, und gestapelte Schichten bauen abstraktes Verständnis auf. Erzeugen schaut nur zurück.

- Mehrere Köpfe pro Schicht
- Viele gestapelte Schichten
- Erzeugen schaut nur zurück

Eine Rechnung mit angenommenen Längen. Tausend Token ergeben eine Million Paare. Zweitausend Token ergeben vier Millionen.

Doppelte Länge, vierfache Arbeit. Der Aufwand der Aufmerksamkeit wächst mit dem Quadrat der Kontextlänge.

> **N²**: Aufwand wächst mit dem Quadrat der Token-Zahl ([Quelle](https://developers.google.com/machine-learning/crash-course/llm/transformers))

Die Idee stammt aus einem Paper von zweitausendsiebzehn, Attention Is All You Need. Es verzichtete auf Rekurrenz und nutzte nur Aufmerksamkeit.

> 2017 · nur Aufmerksamkeit, keine Rekurrenz

## Teil 4: Warum flüssig nicht immer wahr ist

*Im Video: 2:44–3:28*

Hier der Haken. Das Modell ist darauf trainiert, wahrscheinlichen Text zu erzeugen, nicht geprüfte Fakten.

| Wahrscheinlich | Wahr |
| --- | --- |
| Klingt natürlich | Passt zur Welt |
| Passt zu den Mustern | Braucht Prüfung |

Beides stimmt oft überein, darum wirkt es zuverlässig. Aber nicht immer, und es kann dir nicht sagen, wann.

> **WAHRSCHEINLICH ≠ WAHR**: oft gleich, nicht immer ([Quelle](https://arxiv.org/abs/2509.04664))

Ein Paper von OpenAI erklärt es: Halluzinationen beginnen als Klassifikationsfehler, wenn falsche Aussagen wie Fakten aussehen.

> Falsch und richtig schwer zu trennen, also Fehler.

Die Bewertung verschlimmert es. Raten bringt vielleicht Punkte, leer lassen nichts, also lernen Modelle zu raten.

- Raten bringt Punkte
- Leer bringt nichts
- Also lernt es raten

Die meisten Tests belohnen Raten bei Unsicherheit, also werden Modelle zu guten Prüflingen optimiert.

1. Tests belohnen Raten
2. Modell will Punkte
3. Rät bei Unsicherheit

*Erklärung desselben Papers*

Ein Beispiel: Frag nach einem Buch, das es nicht gibt. Ein flüssiges Modell schreibt vielleicht trotzdem eine selbstsichere Zusammenfassung.

Keine versteckte Suche prüft jeden Satz. Die Antwort wird gebaut, außer die App fügt Dokumente oder Suche hinzu.

| Modell allein | Modell plus Dokumente |
| --- | --- |
| Aus Mustern gebaut | Echter Text vorhanden |
| Falsch, aber flüssig | Kann zitieren |

{{still:4}}

## Teil 5: Stärken und Schwächen

*Im Video: 3:28–4:22*

Gut ist es, wo ein plausibler Entwurf hilft und du ihn prüfen kannst: umschreiben, übersetzen, erklären und Ideen sammeln.

- Umschreiben, kürzen
- Übersetzen, entwerfen
- Erklären, Ideen sammeln

Code passt aus gutem Grund: Du kannst ihn ausführen, und Tests zeigen, ob er funktioniert.

1. Ausführen prüft
2. Tests urteilen
3. Falscher Entwurf billig

*Schnelle Checks senken das Risiko*

Prüfen ist billig, also kostet ein schneller Entwurf, der falsch ist, dich sehr wenig Zeit.

> **BILLIG ZU PRÜFEN**: falscher Entwurf kostet wenig ([Quelle](https://platform.claude.com/docs/en/test-and-evaluate/strengthen-guardrails/reduce-hallucinations))

Schwach ist es, wo es auf Präzision ankommt: seltene Namen und Daten, exakte Rechnungen und alles, was es nie gelernt hat.

- Seltene Namen, Daten
- Exakte Rechnungen
- Nie Gelerntes

Die Claude-Dokumentation rät, solche Details sorgfältig zu prüfen, bevor du dich darauf verlässt.

> Wichtige Details sorgfältig prüfen.

Sogar seine eigene Erklärung kann täuschen. Bei einer Quadratwurzel passten die Schritte; beim Kosinus behauptete es Mathe, die es nie tat.

| Wurzel aus 0,64 | Kosinus großer Zahl |
| --- | --- |
| Schritte passten | Rechnung behauptet |
| Erklärung treu | Kein Beleg gefunden |

{{still:5}}

Training verändert Verhalten, nicht nur Größe. Prüfer bevorzugten ein getuntes Modell mit eins Komma drei Milliarden gegenüber rohem GPT-3.

> **1,3 Mrd. > 175 Mrd.**: getuntes 1,3-Mrd.-Modell bevorzugt gegenüber rohem GPT-3 mit 175 Mrd. ([Quelle](https://arxiv.org/abs/2203.02155))

Doch die Autoren geben zu: Das getunte Modell macht noch einfache Fehler. Tuning machte es hilfreich, keine Quelle der Wahrheit.

> Getunte Modelle machen noch einfache Fehler.

Noch eine Grenze: Es sieht nur, was gerade in seinem Kontext steht, also den Text, den du ihm gibst.

> **KONTEXT**: was es gerade sehen kann ([Quelle](https://developers.google.com/machine-learning/crash-course/llm/transformers))

## Teil 6: Was du tun kannst

*Im Video: 4:22–5:02*

Eine einfache Regel. Kannst du die Antwort schnell prüfen? Wenn ja, nutze den Entwurf. Wenn nicht, ergänze Quellen und prüfe.

1. Leicht zu prüfen?
2. Ja: Entwurf nutzen
3. Nein: Quellen, prüfen

*Je schwerer zu prüfen, desto mehr Quellen*

Frag, was eine falsche Antwort kostet. Ein falscher Filmtipp ist billig; eine falsche Medikamentendosis nicht.

| Wenig Risiko | Hohes Risiko |
| --- | --- |
| Filmtipps, Ideen | Dosen, Fristen, Recht |
| Kurzer Blick genügt | Mit Quelle abgleichen |

{{still:6}}

Drei Arten von Antworten brauchen immer die Quelle: Medikamentendosen, Fristen und rechtliche Aussagen. Prüfe passend zum Risiko.

- Medikamentendosen
- Fristen
- Rechtliche Aussagen

Drei Gewohnheiten aus der Claude-Dokumentation: Ich weiß nicht zulassen, wörtliche Zitate verlangen und mit Belegen prüfen.

- Nichtwissen erlauben
- Wörtliche Zitate verlangen
- Mit Belegen prüfen

Diese Gewohnheiten senken Fehler, aber dieselbe Dokumentation sagt klar, dass sie Fehler nicht ganz beseitigen.

> **SENKEN, NICHT BESEITIGEN**: was die Gewohnheiten mit Fehlern tun ([Quelle](https://platform.claude.com/docs/en/test-and-evaluate/strengthen-guardrails/reduce-hallucinations))

Füge eine Zeile wie diese in deinen Prompt ein: Antworte nur aus dem Text, und wenn es fehlt, sag Ich weiß nicht.

## Teil 7: Ab jetzt weißt du, wann du einer KI-Antwort traust

*Im Video: 5:02–5:44*

Nächste Folge: RAG, wie du KI deine echten Dokumente lesen lässt.

> Nächste Folge: RAG, KI liest echte Dokumente

Jetzt korrigieren wir die drei Irrtümer. Es durchsucht nicht das Web, speichert keine Seitenkopien und beweist Wahrheit nicht durch sicheren Ton.

| Irrtum | Fakt |
| --- | --- |
| Durchsucht das Web | Sagt nächstes Stück voraus |
| Speichert Seitenkopien | Speichert Muster |
| Sicherer Ton ist richtig | Sicherer Ton beweist nichts |

Zum Schluss: Es liest, bewertet und wählt das nächste Stück, aus Mustern, die es an Text gelernt hat. Flüssig heißt nicht wahr.

1. Lesen, bewerten, wählen
2. Muster aus Text gelernt
3. Flüssig ist nicht wahr

*Starkes Werkzeug, keine Enzyklopädie*

Probier es heute: Nimm eine Chatbot-Antwort, prüfe einen Fakt darin und frag nächstes Mal nach Zitaten.

- Eine Chatbot-Antwort nehmen
- Einen Fakt darin prüfen
- Nächstes Mal Zitate fragen

Dreihundert Vermutungen und null Nachschlagen ergeben eine flüssige Antwort, also prüfe nächstes Mal einen Fakt, bevor du vertraust.

> 300 Vermutungen, 0 Nachschlagen: einen Fakt prüfen.

## Für Fortgeschrittene

### Die Zahlen im Video und ihre Quellen

| Zahl | Bedeutung | Quelle |
| --- | --- | --- |
| 1 STÜCK PRO SCHRITT | Antwort = Kette von Wahlen | [developers.google.com](https://developers.google.com/machine-learning/crash-course/llm/transformers) |
| 10 | andere Wörter pro Wort in einem 11-Wort-Satz | [developers.google.com](https://developers.google.com/machine-learning/crash-course/llm/transformers) |
| 1,3 Mrd. > 175 Mrd. | getuntes 1,3-Mrd.-Modell bevorzugt gegenüber rohem GPT-3 mit 175 Mrd. | [arxiv.org](https://arxiv.org/abs/2203.02155) |

### So haben wir geprüft

Alle Links auf dieser Seite wurden am 2026-12-16 automatisch geprüft: Wir behalten nur Links, die auf einer offiziellen Domain HTTP 200 liefern (Primärdokumentation, GitHub-Repositorys, Fachartikel). Zahlen ohne prüfbare Quelle stehen nicht in der Tabelle. Dieses Video nutzt eine KI-generierte (synthetische) Stimme und per Code gebaute Grafiken; Fakten wurden anhand der verlinkten Quellen geprüft. Als Annahme markierte Zahlen dienen nur zur Veranschaulichung.

## Das Wichtigste

- Weiter, bis die Antwort fertig ist
- Im riesigen Maßstab wiederholt
- Jedes Token mit jedem verglichen
- Falsch und richtig schwer zu trennen, also Fehler.
- Schnelle Checks senken das Risiko
- Je schwerer zu prüfen, desto mehr Quellen

## Häufige Fragen

### Was ist der Unterschied zwischen Suchmaschine und Sprachmodell?

Eine Suchmaschine findet eine Seite, die schon existiert. Ein Sprachmodell schreibt stattdessen eine ganz neue Antwort.

### Was ist der Unterschied zwischen Datenbank und Sprachmodell?

Gelernte Zahlen sind keine Bibliothek. Eine Datenbank speichert exakte Einträge, ein Modell speichert Muster und baut jede Antwort neu.

### Was ist der Unterschied zwischen Texas und Kalifornien?

Es kombiniert Fakten, statt einen aufzusagen. Tausch Texas gegen Kalifornien, und die Antwort wird Sacramento.

### Was ist der Unterschied zwischen Was du siehst und Was die Forschung fand?

Dann schreibt es auf dieses Wort zu. Nur der gedruckte Text kommt stückweise; der Plan entsteht früher.

### Was ist der Unterschied zwischen Wahrscheinlich und Wahr?

Hier der Haken. Das Modell ist darauf trainiert, wahrscheinlichen Text zu erzeugen, nicht geprüfte Fakten.
