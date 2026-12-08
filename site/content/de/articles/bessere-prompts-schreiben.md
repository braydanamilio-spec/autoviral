---
id: prompts
title: Prompt-Analyse: Ein schwacher Prompt, Zeile für Zeile
description: Ein schwacher KI-Prompt wird Zeile für Zeile zerlegt: was jede Zeile kostet, wie die Neufassung aussieht, dazu eine Vorlage und eine Testroutine.
date: 2026-11-21
order: 4
resource: prompts
related: tokens, agents, free-workflow
value: Eine kurze Entscheidungshilfe, welche Gewohnheit du zuerst anwendest, dazu eine Vorlage mit Trennzeichen für eingefügten Text, eine Testroutine mit fünf Fällen und eine Liste typischer Fehlerbilder mit Links zu den Leitfäden der Anbieter.
verified: 2026-12-06
sources: Anthropic, Prompting best practices|https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices;;OpenAI, Prompt engineering guide|https://developers.openai.com/api/docs/guides/prompt-engineering;;OWASP GenAI, LLM01 Prompt Injection|https://genai.owasp.org/llmrisk/llm01-prompt-injection/;;OpenAI Help, What are tokens and how to count them|https://help.openai.com/en/articles/4936856-what-are-tokens-and-how-to-count-them
format: teardown
opening: question
---

Warum bekommt dieselbe KI bei der einen Person eine treffsichere, brauchbare Antwort und bei der anderen Beliebiges? Meist ist das Modell identisch, der Unterschied liegt im Prompt. Ein Prompt ist der Text, mit dem du einem KI-Modell sagst, was du willst. Gute Prompts sind keine Zaubersprüche. Es sind **klare Anweisungen mit genug Kontext**, so wie du sie einer fähigen neuen Kollegin geben würdest, die von deiner Situation nichts weiß.

Statt Regeln aufzuzählen, nimmt dieser Leitfaden **einen realistischen schwachen Prompt**, zerlegt ihn Zeile für Zeile und baut ihn neu. Jede Korrektur entspricht einer Gewohnheit, die du wiederverwenden kannst. Das ist die Anleitung für den Alltag. Wenn du Produkte baust oder den Katalog der Techniken suchst (Chain of Thought, Evaluation, strukturierte Ausgaben), lies danach unsere ausführliche [Anleitung zum Prompt Engineering](@guide:prompt-engineering-guide).

## Der Patient: ein schwacher Prompt (Beispiel)

Der folgende Prompt ist ein **Beispiel, das wir für diese Analyse geschrieben haben**. Er ist typisch für das, was Leute abschicken, aber weder ein Zitat noch ein Benchmark.

```
1  Du bist der beste Marketing-Experte der Welt. Atme tief durch.
2  Schreib etwas über unser neues Kaffee-Abo für den Newsletter.
3  Mach es gut, nicht zu lang, kreativ aber seriös.
4  Hier meine Notizen: [drei Seiten eingefügte Notizen]
5  Mach bloß keine Fehler.
```

Was du typischerweise zurückbekommst: einen allgemeinen, begeisterten Absatz mit erfundenen Details, in der falschen Länge und mit einem Ton, der zu jedem Produkt passen würde. Warum, zeigen die nächsten Abschnitte Zeile für Zeile.

## Zeile für Zeile: Was jede Zeile bewirkt

Die Gewohnheiten, auf die verwiesen wird: 1 Ziel und Zielgruppe, 2 fehlender Kontext, 3 Ausgabeformat, 4 Beispiele, 5 kleinere Schritte, 6 eine Definition von „gut“, 7 nachbessern wie ein Lektor.

**Zeile 1: „bester Marketing-Experte der Welt ... atme tief durch.“** Überwiegend Folklore. Eine Rolle kann dem Modell helfen, Wortwahl und Niveau zu treffen, aber Schmeichelei und Ritualformeln liefern keine Information. Teste Änderungen an deiner eigenen Aufgabe, statt einem viralen Tipp zu glauben. Außerdem sagt die Zeile nicht, wer liest. *Korrektur: Ersetze sie durch Ziel und Zielgruppe (Gewohnheit 1).* Wer die Leserschaft nennt, sagt dem Modell, was hinein soll, was wegfällt und welchen Ton es braucht.

> Schwach: „Erkläre Tokens.“
> Besser: „Erkläre Tokens einer Inhaberin eines kleinen Ladens, die noch nie eine KI-Schnittstelle genutzt hat. Sie will verstehen, warum ihre Rechnung steigt.“

**Zeile 2: „Schreib etwas über unser neues Kaffee-Abo.“** „Etwas“ überlässt Textsorte, Zweck und Handlungsaufforderung dem Zufall. Das Modell muss raten, und seine Vermutungen weichen oft von deinen ab. *Korrektur: Sag, wofür das Ergebnis dient und was genau die Aufgabe ist (Gewohnheiten 1 und 3).*

**Zeile 3: „Mach es gut, nicht zu lang, kreativ aber seriös.“** Jedes Adjektiv ist unmessbar. „Nicht zu lang“ hat keine Zahl, „gut“ keinen Test, und „kreativ aber seriös“ zieht in zwei Richtungen. *Korrektur: Beschreibe das Format und gib prüfbare Grenzen vor: eine Tabelle, fünf Stichpunkte, eine E-Mail mit 150 Wörtern, benannte Felder (Gewohnheit 3).* Noch besser ist ein Beispiel (Gewohnheit 4). Anthropic nennt Beispiele in seinem [Leitfaden zum Prompting](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices) einen der verlässlichsten Wege, Format, Ton und Struktur zu steuern, und empfiehlt 3 bis 5 Beispiele. Der [Prompt-Engineering-Leitfaden von OpenAI](https://developers.openai.com/api/docs/guides/prompt-engineering) rät zu einigen abwechslungsreichen Paaren aus Eingabe und Ausgabe.

```
Schreibe Produktnamen in diesem Stil um:
Eingabe: "Super Mega Mixer 3000"
Ausgabe: "Mixer 3000 - leise, 1,5-Liter-Krug"
Eingabe: "Ultra Clean Sauger X"
Ausgabe:
```

Achte darauf, dass deine Beispiele zeigen, was du wirklich willst, denn das Modell kopiert ihre Muster, auch zufällige.

**Zeile 4: eingefügte Notizen.** Der Instinkt ist richtig (Gewohnheit 2: Kontext liefern, den das Modell nicht kennen kann), aber es gibt zwei Mängel. Drei Seiten kosten [Tokens](@guide:tokens) (wie du sie zählst, erklärt die [Hilfeseite von OpenAI](https://help.openai.com/en/articles/4936856-what-are-tokens-and-how-to-count-them)) und können die Anweisung verschütten, und nichts trennt Daten von Anweisungen. *Korrektur: Nimm nur auf, was ein kluger Außenstehender braucht, und umschließe den eingefügten Text mit Markierungen.* Entscheide außerdem, ob die Aufgabe ein Schritt oder mehrere ist (Gewohnheit 5): Bei großen Aufträgen bitte erst um eine Gliederung, prüfe sie und lass dann jeden Abschnitt schreiben.

**Zeile 5: „Mach bloß keine Fehler.“** Das lässt sich nicht prüfen und ändert deshalb nichts. Hilfreich sind Regeln, die das Modell befolgen kann: „Nutze nur Fakten aus den Notizen“, „Wenn etwas fehlt, sag das, statt zu raten“ (Gewohnheit 6). Sprachmodelle können selbstsicher Falsches schreiben. Sie zu bitten, Fakten und Annahmen zu trennen, und wichtige Aussagen selbst zu prüfen, gehört zum verantwortungsvollen Umgang. Mehr dazu in unserem Leitfaden zu [Halluzinationen](@guide:hallucination).

## Die Neufassung: vorher und nachher

```diff
- Du bist der beste Marketing-Experte der Welt. Atme tief durch.
- Schreib etwas über unser neues Kaffee-Abo für den Newsletter.
- Mach es gut, nicht zu lang, kreativ aber seriös.
- Hier meine Notizen: [drei Seiten eingefügte Notizen]
- Mach bloß keine Fehler.
+ Rolle: Du bist Texterin und unterstützt eine kleine Kaffeerösterei.
+ Ziel: Das neue Abo Bestandskunden so ankündigen, dass sie die Probelieferung buchen.
+ Zielgruppe: Menschen, die zu Hause aufbrühen und schon unsere Bohnen kaufen; freundlicher Ton, kein Fachjargon.
+ Aufgabe: Schreibe den Newsletter-Teaser.
+ Format: eine Betreffzeile, dann 90 bis 110 Wörter, am Ende ein Satz mit Handlungsaufforderung.
+ Qualitätsmaßstab: Nutze nur Fakten aus <notizen>. Fehlen Preis oder Liefertermin, schreibe "nicht angegeben".
+ <notizen>
+ [nur die relevanten Absätze, nicht drei Seiten]
+ </notizen>
```

Zähl nach, was sich geändert hat: Aus fünf vagen Zeilen wurden sechs beschriftete Zeilen plus ein abgegrenzter Block. Jede Beschriftung beantwortet eine Frage, die das Modell sonst erraten müsste. Der Prompt ist etwas länger und kostet ein paar Tokens mehr, spart aber die Raterei, die eine zweite und dritte Korrekturrunde auslöst.

## Nach der ersten Antwort: nachbessern wie ein Lektor (Gewohnheit 7)

Dein erster Prompt ist ein Entwurf. Lies die Antwort, finde die Lücke und antworte mit einer gezielten Korrektur: „Kürzer, und ohne Fachbegriffe.“ „Betreffzeile behalten, Text für Einsteiger neu schreiben.“ „Du bist von einem Publikum in den USA ausgegangen. Die Lesenden sitzen in Österreich.“ Konkrete Rückmeldung schlägt „versuch es nochmal“. Wird das Gespräch lang und unübersichtlich, beginne einen neuen Chat mit einer kurzen Zusammenfassung, wie es unser Leitfaden zum [Kontextfenster](@guide:context) beschreibt.

Ist die Antwort weiter schwach, hilft diese Tabelle bei der Ursachensuche:

| Symptom | Wahrscheinliche Ursache | Lösung |
| --- | --- | --- |
| Zu allgemein | Zielgruppe oder Kontext fehlt | Ergänze, für wen der Text ist, und ein konkretes Szenario |
| Falsches Format | Format nicht genannt | Struktur und Länge festlegen |
| Zu lang | Keine Längenvorgabe | Wortzahl oder Anzahl der Punkte setzen |
| Erfundene Fakten | Das Modell rät | Quelltext mitliefern, „unbekannt“ erlauben |
| Regel wird ignoriert | Regel in langem Prompt vergraben | Ans Ende setzen, kurz und ausdrücklich formulieren |
| Ergebnis schwankt | Vage Anweisung | Beispiel und Checkliste ergänzen |

## Wiederverwendbare Vorlage

Kopiere sie und fülle die Klammern aus. Du brauchst nicht jedes Mal jede Zeile. Eine kurze Bitte mit klarem Ziel und Format schlägt schon die meisten Ein-Zeilen-Prompts.

```
Rolle: Du bist [Rolle] und unterstützt [Zielgruppe].
Ziel: [wofür das Ergebnis dient].
Kontext: [Fakten, eingefügtes Material, Rahmenbedingungen].
Aufgabe: [die konkrete Handlung].
Format: [Struktur, Länge, Ton].
Qualitätsmaßstab: [Regeln; sag Bescheid, wenn du unsicher bist].
```

Dauerhafte Regeln für jeden Chat gehören in einen System-Prompt. Auch er zählt zum Kontextfenster, genau wie deine eigene Nachricht.

## Für Neugierige: Entscheidungshilfe, Vorlage für Fremdtext, Tests

**Entscheidungshilfe: Welche Korrektur zuerst?**

| Dein Problem | Zuerst probieren | Preis dafür |
| --- | --- | --- |
| Ergebnis ist allgemein | Zielgruppe und Kontext (Gewohnheiten 1 und 2) | Längerer Prompt, mehr Tokens |
| Format driftet immer wieder | Format, dann ein Beispiel (Gewohnheiten 3 und 4) | Das Modell kopiert womöglich zufällige Details des Beispiels |
| Mehrteilige Aufgabe läuft schief | Schritte (Gewohnheit 5) | Mehr Runden, mehr Kosten |
| Fakten stimmen nicht | Quelltext einfügen, „unbekannt“ erlauben | Du musst die Quelle liefern und prüfen |
| Täglich dasselbe Ergebnis nötig | Vorlage speichern und testen | Pflegeaufwand bei Modellwechseln |

**Vorlage für eingefügtes Material.** Grenze fremden Text ab, damit das Modell Daten von Anweisungen unterscheiden kann. Die Leitfäden von OpenAI und Anthropic empfehlen dafür Trennzeichen oder XML-ähnliche Tags:

```
<anweisungen>
Fasse den Text in <quelle> in 5 Stichpunkten für [Zielgruppe] zusammen.
Nutze nur Fakten aus <quelle>. Fehlt etwas, schreibe "nicht angegeben".
</anweisungen>
<quelle>
[Text hier einfügen]
</quelle>
```

Das hilft, macht dich aber nicht sicher. Stammt der eingefügte Text von einer Webseite oder aus einer E-Mail, kann er eigene Anweisungen enthalten. Lies den Eintrag von OWASP zu [Prompt Injection](https://genai.owasp.org/llmrisk/llm01-prompt-injection/), bevor du einem Modell Werkzeuge gibst, und sieh dir in unserem Leitfaden zu [KI-Agenten](@guide:agents) an, was Werkzeuge verändern.

**Testroutine mit fünf Fällen (15 Minuten).** Bevor du dich auf einen Prompt verlässt, lass ihn über fünf echte Eingaben laufen: zwei typische, eine sehr kurze, eine unordentliche und eine, die abgelehnt oder mit „unbekannt“ beantwortet werden sollte. Schreibe vorher auf, was du erwartest, und vergleiche dann. OpenAI rät außerdem, für Prompts im Produktivbetrieb eine Modellversion festzuhalten und Evaluierungen aufzubauen.

**Fehlerbilder:**

- Widersprüche im eigenen Prompt („fass dich kurz“ und „deck alles ab“).
- Dieselbe Regel dreimal mit anderen Worten.
- Lauter gleichartige Beispiele, die das Modell überanpassen lassen.
- Einem Prompt vertrauen, der einmal funktioniert hat. Variiere die Eingabe.

**Datenschutz.** Füge keine Passwörter, Kundendaten oder vertraulichen Dokumente in ein KI-Tool ein, solange du dessen Datenrichtlinie nicht verstanden und akzeptiert hast. Prüfe auch, ob Gespräche zur Verbesserung von Modellen verwendet werden dürfen.

**Wann dieser Rat nicht gilt:** Für beiläufige Einzelfragen genügt ein normaler Satz. Bei automatisierten Abläufen kommen strukturierte Ausgabe und Evaluierung hinzu. Reasoning-Modelle brauchen womöglich weniger Schritt-für-Schritt-Anleitung, prüfe also den aktuellen Leitfaden deines Anbieters. Wir haben diese Gewohnheiten nicht selbst per Benchmark getestet: Sie stammen aus Anbieterempfehlungen und Praxis, und der Beispiel-Prompt oben ist ein anschauliches Beispiel.

## Das Wichtigste in Kürze

- Konkret schlägt clever: Ziel, Zielgruppe, Kontext, Format und Qualitätsmaßstab.
- Ersetze Adjektive durch prüfbare Grenzen.
- Beispiele vermitteln Stil schneller als Beschreibungen.
- Zerlege große Aufgaben in Schritte und bessere mit gezielter Rückmeldung nach.
- Bitte das Modell, Unsicherheit zu kennzeichnen, und prüfe wichtige Fakten selbst.
- Speichere funktionierende Prompts als Vorlagen.

Lade dir den kostenlosen [Spickzettel mit Prompt-Vorlage und Fehlerdiagnose](@res:prompts) unten herunter, damit du diese Gewohnheiten griffbereit hast.

## Quellen

Zuletzt geprüft: 2026-12-06.

- [Anthropic: Prompting best practices](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices)
- [OpenAI: Prompt engineering guide](https://developers.openai.com/api/docs/guides/prompt-engineering)
- [OWASP GenAI: LLM01 Prompt Injection](https://genai.owasp.org/llmrisk/llm01-prompt-injection/)
- [OpenAI: What are tokens and how to count them](https://help.openai.com/en/articles/4936856-what-are-tokens-and-how-to-count-them)

## Häufige Fragen

### Wie lang sollte ein Prompt sein?

So lang, dass Ziel, wesentlicher Kontext und Format hineinpassen, und nicht länger. Ein kurzer, präziser Prompt schlägt einen langen, vagen.

### Soll ich zur KI höflich sein?

Für das Ergebnis ist Höflichkeit optional. Klare Anweisungen zählen mehr. Wähle den Ton, mit dem du konsequent bleibst und der für dein Team passt.

### Funktionieren Prompts bei jedem Modell gleich?

Die Gewohnheiten lassen sich gut übertragen, die Modelle unterscheiden sich aber in Stil und Stärken. Schwächelt ein Prompt, teste kleine Änderungen am konkreten Modell.

### Was ist der Unterschied zwischen System-Prompt und Nutzer-Prompt?

Ein System-Prompt legt dauerhafte Regeln und Rolle für das ganze Gespräch fest und stammt oft von der App oder dem Entwickler. Ein Nutzer-Prompt ist deine Bitte im Moment. Beide zählen zum Kontextfenster.

### Kann die KI meine Prompts schreiben?

Ja. Du kannst ein Modell bitten, aus einer groben Idee einen strukturierten Prompt zu machen oder dir zuerst Rückfragen zu stellen. Prüfe das Ergebnis und teste es, bevor du dich darauf verlässt.
