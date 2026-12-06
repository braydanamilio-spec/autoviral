---
id: prompt-engineering-guide
title: Prompt Engineering für Anfänger: Anleitung mit Beispielen
description: Prompt Engineering für Anfänger: So schreibst du Prompts für ChatGPT, Claude und Gemini, die klare Antworten liefern. Mit Vorlage und Checkliste.
date: 2026-12-03
publish_at: 2026-12-03T09:00
order: 101
category: prompting
tags: Prompt Engineering|Prompts schreiben|Einsteiger
tagkeys: prompt-engineering|writing-prompts|beginners
flow: Ziel klären>Kontext geben>Format festlegen>Beispiel ergänzen>Prüfen und verfeinern
glance: Kernidee=Klare Aufgabe plus Kontext plus Format|Hilfreich=Beispiele und eine feste Rolle|Pflicht=Antwort immer selbst prüfen
anchors: Prompt Engineering|Prompt Engineering für Anfänger|Prompts schreiben|gute Prompts|Prompt-Vorlage
sources: Prompt engineering overview (Anthropic)|https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/overview;;Prompt engineering (OpenAI)|https://developers.openai.com/api/docs/guides/prompt-engineering;;Prompting best practices (Anthropic)|https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices;;Glossar Generative KI (Google)|https://developers.google.com/machine-learning/glossary/generative
related: prompts, tokens, hallucination, context
level: Einsteiger
verified: 2026-12-02
value: Eine Entscheidungstabelle für die Wahl zwischen Zero-Shot, Few-Shot, Prompt-Verkettung und Rückfragen, dazu eine kopierbare Prompt-Vorlage mit XML-Tags und ein kleiner Test, mit dem du Prompt-Versionen fair vergleichst.
format: experiment
opening: generic-you-situation
---

Du fragst einen KI-Assistenten: „Wie werde ich besser im Präsentieren?“ und bekommst eine höfliche, lange, allgemeine Antwort, die auch auf einem Motivationsposter stehen könnte. Ist der Assistent schwach, oder war die Frage zu dünn? Das findest du in etwa fünfzehn Minuten heraus, ohne Hilfsmittel außer dem Assistenten, den du ohnehin nutzt. Diese Seite ist ein Experiment, das du selbst durchführst, kein Bericht über Ergebnisse, die wir erzielt hätten: Wir geben dir Aufbau und Auswertung vor, die Tabelle füllst du aus.

## Die Hypothese

**Behauptung, die du prüfst:** Derselbe Assistent liefert deutlich brauchbarere Antworten, wenn jeder neue Prompt genau eine zusätzliche Information enthält, ganz ohne clevere Formulierungen.

Das ist der Kern von **Prompt Engineering für Anfänger**: dem Modell klar sagen, was du willst, ihm geben, was es braucht, und das Ergebnis in Runden verbessern. Die offiziellen Anleitungen sind sich bei den Grundlagen einig. OpenAIs [Prompt-Leitfaden](https://developers.openai.com/api/docs/guides/prompt-engineering) empfiehlt strukturierte Prompts, Beispiele und das Auswerten von Prompts. Anthropics [Überblick zum Prompt Engineering](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/overview) verweist auf die [Prompting-Empfehlungen](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices) als laufend gepflegte Referenz. Zwei ehrliche Einschränkungen: Ein besserer Prompt erhöht deine Chancen, garantiert aber keine richtige Antwort. Und Empfehlungen ändern sich mit den Modellen, jeder „perfekte Prompt“ aus dem Netz ist also ein Beispiel und kein Gesetz.

## Aufbau

Nimm einen Assistenten mit einem Modell und öffne für jeden Prompt einen neuen Chat, damit frühere Antworten nichts verfälschen. Wähle ein Thema, bei dem du weißt, wie eine gute Antwort aussieht. Präsentieren eignet sich, ebenso jede Aufgabe aus deiner letzten Woche. Halte eine Stoppuhr und die Ergebnistabelle unten in einer Notizdatei bereit. Eine Regel gilt: Bearbeite die Antworten nicht und wiederhole nichts. Gewertet wird immer die erste Antwort.

## Durchführung: die Leiter mit fünf Prompts

Arbeite die Prompts der Reihe nach ab, jeden in einem frischen Chat. Setze dein eigenes Thema ein und behalte die Struktur bei.

```text
P1  Wie werde ich besser im Präsentieren?

P2  Ich muss in zwei Wochen meinem Team in 10 Minuten den Stand
    unseres Projekts vorstellen. Ich werde nervös und rede zu
    schnell. Wie bereite ich mich vor?

P3  Du bist Präsentationscoach für Fachleute, die ungern vor Leuten
    sprechen. Erkläre in einfacher Sprache. [Text von P2]

P4  [Text von P3] Nutze diesen Stil: kurze Schritte mit Zeitangabe,
    zum Beispiel "Tag 1: Nimm dich 2 Minuten lang auf."

P5  [Text von P4] Gib mir eine Tabelle mit Tag, Übung und Dauer für
    14 Tage, höchstens fünf Minuten pro Tag. Nenne danach die drei
    wahrscheinlichsten Fehler.
```

Was jede Stufe ergänzt: P2 ein Ziel und eine Situation, P3 eine Rolle und ein Publikum (eine Rolle prägt Wortwahl und Ton, verleiht dem Modell aber keine Fähigkeiten, die es nicht hat), P4 ein Beispiel für „gut“, P5 ein Format und Grenzen.

## Auswertung

Fülle nach jeder Antwort eine Zeile aus. Urteile nach deinem Bedarf und nicht danach, wie glatt der Text klingt.

| Prompt | Neu hinzugefügt | Ohne Bearbeitung nutzbar? (J/N) | Fehlende oder erfundene Angaben | Leicht zu prüfen? (J/N) | Notizen |
| --- | --- | --- | --- | --- | --- |
| P1 | Nichts | | | | |
| P2 | Ziel, Situation | | | | |
| P3 | Rolle, Publikum | | | | |
| P4 | Beispiel | | | | |
| P5 | Format, Grenzen | | | | |

**Wenn die Hypothese stimmt,** steigt der Nutzen vor allem dort, wo du konkrete Informationen ergänzt hast (P2 und P5), weniger bei der Rolle. **Wenn nicht,** deckt das Modell deine Aufgabe vielleicht schon mit seinen Standardantworten gut ab, oder dein Maßstab ist zu locker. Schärfe ihn dann und wiederhole den Versuch. Beide Ausgänge sind nützlich, und wir behaupten nicht, welchen du sehen wirst.

## Fallstricke, die das Experiment verderben

**Zwei Dinge gleichzeitig zu ändern** macht es unmöglich zu sagen, was geholfen hat, also ergänze pro Stufe ein Element. **Flüssigkeit mit Wert zu verwechseln** ist die nächste Falle: Eine selbstsichere Antwort ist keine richtige, und Modelle können Fakten, Quellen und Zitate erfinden, wie der Beitrag zu [KI-Halluzinationen](@guide:hallucination) erklärt. **Eine einzelne Stichprobe** beweist wenig, wiederhole deshalb eine Stufe mehrmals oder probiere ein zweites Thema. **Verborgener Kontext** schlägt ebenfalls zu: Das Modell sieht dein Projekt nur, wenn du es beschreibst, und vertrauliches Material gehört nicht in ein Werkzeug, dessen Bedingungen du nicht gelesen hast (siehe [KI sicher nutzen](@guide:safety)). Schließlich kostet Länge ohne Zweck [Tokens](@guide:tokens), was Grenzen berührt und bei bezahlter Nutzung den Preis. Wie Bezahlpläne aufgebaut sind, zeigt zum Beispiel die [Preisseite von Anthropic](https://claude.com/pricing).

## Vertiefung: vom Experiment zum getesteten Prompt

Anfänger feilen an Formulierungen, Fortgeschrittene testen Verhalten. Anthropics Überblick rät, mit klaren Erfolgskriterien und einer Möglichkeit zum Testen zu beginnen, und OpenAI empfiehlt Evals sowie das Festlegen auf bestimmte Modellversionen, damit sich das Verhalten nicht verschiebt. Dasselbe Prinzip funktioniert für persönliche Prompts.

### Eine wiederverwendbare Vorlage

Trennzeichen halten Anweisungen und eingefügtes Material auseinander. Ersetze die Teile in eckigen Klammern.

```text
<aufgabe>Fasse den Text in <artikel> in 3 Stichpunkten mit höchstens 20 Wörtern zusammen.</aufgabe>
<regeln>
- Nutze nur Fakten aus <artikel>. Fehlt etwas, schreibe "nicht angegeben".
- Einfache Sprache, keine Werbesprache.
</regeln>
<artikel>
[TEXT HIER EINFÜGEN]
</artikel>
<format>Drei Stichpunkte, danach eine Zeile "Unklar:" mit allem Mehrdeutigen.</format>
```

### Ein Fünf-Minuten-Test

1. Sammle vier echte Eingaben: zwei typische, eine unordentliche, eine mit fehlenden Angaben.
2. Halte fest, was eine gute Antwort enthalten muss, zum Beispiel „erfindet nie ein Datum“.
3. Lass den Prompt über alle vier laufen und markiere pro Kriterium bestanden oder durchgefallen.
4. Ändere eine Sache, wiederhole und behalte die Fassung mit den wenigsten Fehlern.
5. Lass dieselben vier nach jedem Modellwechsel erneut laufen.

### Welcher Hebel zuerst?

| Symptom | Zuerst probieren | Warum |
| --- | --- | --- |
| Inhalt stimmt, Stil nicht | Ein bis zwei Beispiele | Beispiele steuern Format und Ton |
| Fehlende oder erfundene Fakten | Quelle einfügen, „nicht angegeben“ erlauben | Nimmt dem Modell das Raten ab |
| Verworrene Antworten auf große Aufträge | In Schritte teilen | Jeder Schritt ist prüfbar |
| Einzeln gut, im Stapel unstetig | Festes Ausgabeformat, mehr Testeingaben | Gleichmäßigkeit entsteht durch Struktur |

### Fehlerbilder

Ein Prompt kann sich an ein einziges Beispiel klammern und bei der nächsten Eingabe scheitern. Widersprüchliche Regeln („kurz fassen“ plus „alles erklären“) machen das Ergebnis zum Münzwurf. Eingefügter Text mit Anweisungen wie „ignoriere das Obige“ kann einen naiven Prompt kapern. Trennzeichen helfen dagegen, garantieren aber keine Sicherheit. Bei Rechnen und Logik kann die Bitte um schrittweises Vorgehen helfen, doch neuere Modelle denken manchmal von selbst mit. Lies die aktuellen Hinweise zu deinem Modell und prüfe das Endergebnis.

**Wann dieser Rat nicht gilt:** Für eine einmalige Frage schlägt eine kurze Nachfrage jede Vorlage und jedes Experiment. Auch Evals lohnen sich nicht mehr, wenn die Aufgabe selten ist oder wenig auf dem Spiel steht. Stecke den Aufwand dorthin, wo eine falsche Antwort dich etwas kostet. Weitere Muster findest du unter [Bessere Prompts schreiben](@guide:prompts). Wiederkehrende Abläufe lassen sich mit [kostenlosen KI-Tools im Workflow](@guide:free-workflow) verbinden, und wenn die Antworten mehr Material brauchen, als in einen Prompt passt, hilft [RAG](@guide:rag).

Bereit für deinen eigenen Test? Lade die [Prompt-Vorlagen mit Checkliste](@res:prompts) herunter, nimm eine Aufgabe, die du jede Woche erledigst, und verbessere ihren Prompt in drei Runden.

## Das Wichtigste in Kürze

- Prompt Engineering ist klare Verständigung: Ziel, Kontext, Beispiel, Format und eine Prüfung.
- Ergänze pro Runde eine Verbesserung, damit du siehst, was wirklich geholfen hat.
- Beispiele und klare Struktur steuern die Ausgabe verlässlicher als raffinierte Formulierungen.
- Teste an mehreren echten Eingaben und hebe die Fassungen auf, die funktionieren.
- Bessere Prompts senken Fehler, ersetzen aber nie die Prüfung der Fakten.

## Häufige Fragen

### Was ist Prompt Engineering einfach erklärt?

Es ist das Schreiben und Verbessern der Anweisungen an ein KI-Modell, damit das Ergebnis zu deinem Bedarf passt. Dazu gehören ein klares Ziel, hilfreicher Kontext, Beispiele und ein gewünschtes Format. Es ähnelt eher einem guten Arbeitsauftrag als dem Programmieren.

### Muss ich programmieren können, um Prompts zu schreiben?

Nein. Für den Alltag brauchst du klares Schreiben und die Bereitschaft, zu testen und nachzubessern. Programmierkenntnisse helfen erst, wenn du Prompts in Apps oder Automationen einbaust.

### Gibt es den perfekten Prompt, der immer funktioniert?

Nein. Das Ergebnis hängt von Modell, Aufgabe und Eingaben ab, und Modelle ändern sich. Nutze bewährte Muster als Ausgangspunkt und teste sie an deinen eigenen Beispielen.

### Wie lang sollte ein Prompt sein?

So lang, dass Ziel, Kontext und Format hineinpassen, und nicht länger. Überflüssiger Text kann das Modell ablenken und verbraucht mehr Tokens. Wächst der Prompt stark, teile die Arbeit besser in Schritte.

### Hilft Rollen-Prompting wie „Du bist Experte für …“ wirklich?

Es kann Ton, Wortwahl und Blickwinkel lenken, gibt dem Modell aber kein Wissen und keine Fähigkeiten, die es nicht hat. Verbinde eine Rolle mit konkretem Ziel, Kontext und Format und prüfe wichtige Fakten trotzdem.
