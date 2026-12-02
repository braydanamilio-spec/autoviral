# Bessere Prompts schreiben: 7 Gewohnheiten, die wirken

> Bessere Prompts schreiben: sieben praktische Gewohnheiten mit Vorher-nachher-Beispielen, einer Vorlage und Tipps gegen schwache Antworten.

Ein Prompt ist der Text, mit dem du einem KI-Modell sagst, was du willst. Gute Prompts sind keine Zaubersprüche und keine geheimen Formeln. Es sind **klare Anweisungen mit genug Kontext**, genau das, was du einer fähigen neuen Kollegin oder einem neuen Kollegen geben würdest, die von deiner Situation nichts wissen. Wer bessere Prompts schreiben will, braucht deshalb vor allem Gewohnheiten. Dies ist der Leitfaden für den Alltag. Wenn du Produkte baust und Techniken wie Chain of Thought, Evaluation oder strukturierte Ausgaben suchst, lies danach unsere ausführliche Anleitung zum Prompt Engineering. Dieser Artikel zeigt dir sieben davon, die mit jedem großen Assistenten die Ergebnisse verbessern, dazu eine wiederverwendbare Vorlage und einen einfachen Weg, eine enttäuschende Antwort zu reparieren.

## Warum Prompts wichtig sind

Ein Modell sagt aus dem Text, den es bekommt, eine nützliche Antwort voraus. Ist deine Anfrage vage, muss es Zielgruppe, Länge, Format und Ziel erraten, und seine Vermutungen weichen oft von deiner Vorstellung ab. Die Lösung ist selten „cleverere Formulierungen“. Meist sind es **konkretere Informationen**.

## Gewohnheit 1: Nenne Ziel und Zielgruppe

Schwach: „Erkläre Tokens.“

Besser: „Erkläre Tokens einer Kleinunternehmerin, die noch nie eine KI-API genutzt hat. Sie will verstehen, warum ihre Rechnung steigt.“

Wer die Leserschaft nennt, sagt dem Modell, was hinein soll, was weggelassen wird und welchen Ton es treffen soll. Wer den Zweck nennt, sagt ihm, wie eine gute Antwort aussieht.

## Gewohnheit 2: Gib den Kontext, den das Modell nicht kennen kann

Das Modell kennt weder dein Unternehmen noch deine Dateien, deine Randbedingungen oder das, was du gestern ausprobiert hast. Ergänze die Fakten, die zählen:

- wer du bist und wofür die Aufgabe gedacht ist
- relevanter Hintergrund, eingefügt oder zusammengefasst
- Randbedingungen wie Budget, Frist, Werkzeuge oder Wortgrenzen
- was du schon versucht hast

Füge aber nicht alles ein. Zusätzlicher Text kostet [Tokens](https://aistepguide.com/de/guides/was-sind-tokens-ki/) und kann ablenken. Liefere, was ein kluger Außenstehender bräuchte.

## Gewohnheit 3: Sag genau, wie die Ausgabe aussehen soll

Beschreibe das Format: eine Tabelle, fünf Stichpunkte, eine E-Mail mit 150 Wörtern, JSON mit benannten Feldern, ein nummerierter Plan. Wenn du eine bestimmte Reihenfolge oder Überschriften willst, zähle sie auf.

Schwach: „Gib mir Ideen für einen Newsletter.“

Besser: „Gib mir 8 Themenideen für einen Newsletter für Hobbyfotografen. Liefere eine Tabelle mit drei Spalten: Titel, Blickwinkel in einem Satz und Grund, warum Leser ihn öffnen würden.“

## Gewohnheit 4: Zeig ein Beispiel

Ein oder zwei Beispiele für Stil oder Struktur schlagen oft ganze Absätze an Beschreibung. Das nennt man **Few-Shot-Prompting**. Der [Prompting-Leitfaden von Anthropic](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices) nennt Beispiele einen der zuverlässigsten Wege, Format, Ton und Struktur zu steuern, und rät zu mehreren abwechslungsreichen. Der [Leitfaden zum Prompt Engineering von OpenAI](https://developers.openai.com/api/docs/guides/prompt-engineering) empfiehlt einige unterschiedliche Paare aus Ein- und Ausgabe.

```
Schreibe Produktnamen in diesem Stil um:
Eingabe: "Super Mega Mixer 3000"
Ausgabe: "Mixer 3000 - leise, 1,5-Liter-Behälter"
Eingabe: "Ultra Clean Sauger X"
Ausgabe:
```

Achte darauf, dass deine Beispiele wirklich zeigen, was du willst. Das Modell übernimmt deren Muster, auch zufällige.

## Gewohnheit 5: Zerlege große Aufgaben in Schritte

Große, verworrene Anfragen liefern verworrene Antworten. Teile die Arbeit auf:

1. Bitte um eine Gliederung.
2. Prüfe und korrigiere sie.
3. Bitte der Reihe nach um jeden Abschnitt.
4. Bitte um eine abschließende Überarbeitung anhand einer Checkliste.

Du kannst das Modell auch zuerst planen lassen: „Liste vor dem Schreiben die Schritte auf, die du gehen willst, und die Informationen, die dir fehlen.“ Wenn das Modell Rückfragen stellen darf, spart das oft mehrere Korrekturrunden.

## Gewohnheit 6: Definiere, was „gut“ bedeutet

Gib dem Modell Kriterien, an denen es sich prüfen kann: „Nutze nur die Fakten aus dem folgenden Text“, „Halte Sätze unter 20 Wörtern“, „Nenne zu jeder Aussage die Absatznummer“, „Wenn du unsicher bist, sag es, statt zu raten.“

Der letzte Satz ist wichtig. Sprachmodelle können selbstsicher Falsches schreiben (eine **Halluzination**). Das Modell Fakten von Annahmen trennen zu lassen und wichtige Aussagen selbst zu prüfen, gehört zum verantwortungsvollen Umgang.

## Gewohnheit 7: Iteriere wie ein Lektor

Dein erster Prompt ist ein Entwurf. Lies die Antwort, finde die Lücke und antworte mit einer gezielten Korrektur:

- „Kürzer und ohne Fachjargon.“
- „Behalte Abschnitt 1 und 3, schreibe Abschnitt 2 für Einsteiger neu.“
- „Du bist von einem US-Publikum ausgegangen. Die Leser sitzen in Deutschland.“

Konkretes Feedback schlägt „versuch es nochmal“. Wird eine Unterhaltung lang und unübersichtlich, starte einen neuen Chat mit einer kurzen Zusammenfassung dessen, was du gelernt hast. Warum das hilft, steht in unserer Anleitung zum [Kontextfenster](https://aistepguide.com/de/guides/kontextfenster-erklaert/).

## Eine wiederverwendbare Prompt-Vorlage

Kopiere sie und fülle die Klammern aus:

```
Rolle: Du bist [Rolle] und hilfst [Zielgruppe].
Ziel: [wofür das Ergebnis gedacht ist].
Kontext: [Fakten, eingefügtes Material, Randbedingungen].
Aufgabe: [die konkrete Tätigkeit].
Format: [Struktur, Länge, Ton].
Qualitätsmaßstab: [Regeln, die einzuhalten sind; sag es, wenn du unsicher bist].
```

Du brauchst nicht jedes Mal jede Zeile. Eine kurze Anfrage mit klarem Ziel und Format schlägt bereits die meisten Ein-Satz-Prompts. Eine fertige Vorlage zum Ausdrucken findest du in unserem [Prompt-Vorlagen-Spickzettel](https://aistepguide.com/de/resources/prompt-vorlage/).

## Schwache Antworten reparieren: eine schnelle Diagnose

| Symptom | Wahrscheinliche Ursache | Lösung |
| --- | --- | --- |
| Zu allgemein | Zielgruppe oder Kontext fehlt | Ergänze, für wen es ist, und ein konkretes Szenario |
| Falsches Format | Format nicht genannt | Struktur und Länge festlegen |
| Zu lang | Keine Längenvorgabe | Wortzahl oder Anzahl der Punkte festlegen |
| Erfundene Fakten | Modell rät | Quelltext liefern, bei Unsicherheit „unbekannt“ verlangen |
| Regel wird ignoriert | Regel in langem Prompt vergraben | Ans Ende setzen, kurz und ausdrücklich formulieren |
| Uneinheitlich über mehrere Läufe | Vage Anweisung | Beispiel und Checkliste hinzufügen |

## Helfen Zauberworte?

Formulierungen wie „atme tief durch“ oder „du bist der beste Experte der Welt“ sind überwiegend Folklore. Rollenanweisungen können dem Modell helfen, Wortwahl und Niveau zu treffen, doch eine konkrete Aufgabe, Kontext und Format sind weit wichtiger. Teste Änderungen an deiner eigenen Aufgabe, statt einem viralen Tipp zu vertrauen.

## Sicherheit und Datenschutz: die Basics

Füge keine Passwörter, privaten Kundendaten oder vertraulichen Dokumente in ein Tool ein, wenn du dessen Datenrichtlinie nicht kennst und akzeptierst. Prüfe in den Einstellungen deiner App, ob Unterhaltungen zur Verbesserung von Modellen verwendet werden dürfen. Mehr dazu in unserem Leitfaden [KI sicher nutzen](https://aistepguide.com/de/guides/ki-sicher-nutzen/). In Deutschland und der EU genießen personenbezogene Daten besonderen Schutz. Bevor du sie in ein KI-Tool kopierst, sollte klar sein, ob und wie sie verarbeitet werden.

## Ein vollständiges Beispiel zum Mitnehmen

So kann ein Prompt aussehen, der alle sieben Gewohnheiten nutzt: „Du hilfst mir als Redakteur. Ich schreibe einen Blogartikel für Einsteiger, die noch nie eine KI genutzt haben. Ziel ist, dass sie nach dem Lesen ihren ersten Prompt schreiben können. Hier ist mein Entwurf der Einleitung: [Text]. Überarbeite ihn in höchstens 120 Wörtern, ohne Fachjargon, mit einem konkreten Alltagsbeispiel. Gib zuerst drei Stichpunkte, was du änderst, und danach den neuen Text. Wenn dir Informationen fehlen, stelle mir vorher bis zu drei Rückfragen." Das sind nur wenige Sätze, aber Ziel, Zielgruppe, Kontext, Format und Qualitätsmaßstab sind abgedeckt. Passt das Ergebnis nicht, korrigierst du gezielt, statt von vorn zu beginnen.

## Go deeper: welche Gewohnheit zuerst?

**Entscheidungshilfe.**

| Dein Problem | Zuerst versuchen | Preis dafür |
| --- | --- | --- |
| Ausgabe ist zu allgemein | Gewohnheiten 1 und 2 (Zielgruppe, Kontext) | Längerer Prompt, mehr Tokens |
| Das Format driftet immer wieder | Gewohnheit 3, dann 4 (Beispiel) | Das Modell kopiert womöglich zufällige Details deines Beispiels |
| Logik oder mehrteilige Aufgabe geht schief | Gewohnheit 5 (Schritte) | Mehr Runden, mehr Kosten |
| Fakten stimmen nicht | Quelltext einfügen, „unbekannt“ erlauben | Du musst die Quelle liefern und prüfen |
| Du brauchst täglich dasselbe Ergebnis | Vorlage speichern und testen | Pflegeaufwand, wenn sich das Modell ändert |

**Vorlage für eingefügtes Material.** Setze fremden Text in einen Rahmen, damit das Modell Daten von Anweisungen unterscheiden kann. Die Leitfäden von OpenAI und Anthropic empfehlen dafür Trennzeichen oder XML-artige Tags:

```
<instructions>
Fasse den Text in <source> in 5 Stichpunkten für [Zielgruppe] zusammen.
Nutze nur Fakten aus <source>. Fehlt etwas, schreibe "nicht angegeben".
</instructions>
<source>
[Text hier einfügen]
</source>
```

Das hilft, macht dich aber nicht sicher. Stammt der eingefügte Text von einer Webseite oder aus einer E-Mail, kann er eigene Anweisungen enthalten. Lies den OWASP-Eintrag zu [Prompt Injection](https://genai.owasp.org/llmrisk/llm01-prompt-injection/), bevor du einem Modell Werkzeuge in die Hand gibst. Wie das bei Agenten aussieht, zeigt unser Artikel über [KI-Agenten](https://aistepguide.com/de/guides/ki-agenten-erklaert/).

**Testroutine mit fünf Fällen (15 Minuten).** Bevor du dich auf einen Prompt verlässt, lass ihn über fünf echte Eingaben laufen: zwei typische, eine sehr kurze, eine unordentliche und eine, die abgelehnt oder mit „unbekannt“ beantwortet werden sollte. Schreibe vorher auf, was du erwartest, und vergleiche danach. OpenAI rät außerdem, für Produktiv-Prompts eine Modellversion festzulegen und Evals zu bauen.

**Fehlerbilder:**

- Dir selbst widersprechen („fass dich kurz“ und „deck alles ab“).
- Dieselbe Regel dreimal in anderen Worten einfügen.
- Beispiele, die alle gleich sind, sodass das Modell sich darauf festlegt.
- Einem Prompt vertrauen, der einmal funktioniert hat. Variiere die Eingabe.
- Einen viralen Prompt für bewiesen halten. Wir haben die sieben Gewohnheiten nicht selbst per Benchmark geprüft, sie stammen aus Anbieter-Leitfäden und der Praxis.

**Wann dieser Rat NICHT gilt.** Bei einer beiläufigen Einzelfrage reicht ein einfacher Satz. Für automatisierte Pipelines brauchst du zusätzlich strukturierte Ausgaben und Evaluation. Reasoning-Modelle brauchen womöglich weniger Schritt-für-Schritt-Anleitung, schau also in den aktuellen Leitfaden deines Anbieters.

## Das Wichtigste auf einen Blick

- Konkret schlägt clever: Ziel, Zielgruppe, Kontext, Format und Qualitätsmaßstab.
- Beispiele vermitteln Stil schneller als Beschreibungen.
- Zerlege große Aufgaben in Schritte und verbessere mit gezieltem Feedback.
- Lass das Modell Unsicherheit kennzeichnen und prüfe wichtige Fakten selbst.
- Speichere Prompts, die funktionieren, als Vorlagen.

Lade dir unten den kostenlosen [Spickzettel mit Prompt-Vorlage und Diagnosetabelle](https://aistepguide.com/de/resources/prompt-vorlage/) herunter, damit du diese Gewohnheiten griffbereit hast. Zum Weiterlesen: [Halluzinationen](https://aistepguide.com/de/guides/ki-halluzinationen-erklaert/).

**Quellen (geprüft am 2026-12-02)**

- [Anthropic: Prompting best practices](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices)
- [OpenAI: Prompt engineering guide](https://developers.openai.com/api/docs/guides/prompt-engineering)
- [OWASP GenAI: LLM01 Prompt Injection](https://genai.owasp.org/llmrisk/llm01-prompt-injection/)

## Häufige Fragen

### Wie lang sollte ein Prompt sein?

So lang, wie nötig, um Ziel, wesentlichen Kontext und Format zu enthalten, und nicht länger. Ein kurzer, präziser Prompt schlägt einen langen, vagen.

### Sollte ich zur KI höflich sein?

Für das Ergebnis ist Höflichkeit optional. Klare Anweisungen sind wichtiger. Wähle den Ton, mit dem du und dein Team euch wohlfühlt, und bleib dabei.

### Funktionieren Prompts bei jedem Modell gleich?

Die Gewohnheiten lassen sich gut übertragen, aber Modelle unterscheiden sich in Stil und Stärken. Wenn ein Prompt schwächelt, teste kleine Änderungen am konkreten Modell, das du nutzt.

### Was ist der Unterschied zwischen System-Prompt und Nutzer-Prompt?

Ein System-Prompt legt dauerhafte Regeln und die Rolle für die ganze Unterhaltung fest und stammt oft von der App oder dem Entwickler. Ein Nutzer-Prompt ist deine Anfrage im Moment. Beide zählen zum Kontextfenster.

### Kann KI meine Prompts schreiben?

Ja. Du kannst ein Modell bitten, aus einer groben Idee einen strukturierten Prompt zu machen oder dir zuerst Rückfragen zu stellen. Prüfe das Ergebnis und teste es, bevor du dich darauf verlässt.

---
AI Step Guide · https://aistepguide.com/de/guides/bessere-prompts-schreiben/
