---
id: context
title: Kontextfenster-Probleme: Warum deine KI vergisst
description: Probleme mit dem Kontextfenster beheben: vergessene Anweisungen, abdriftende Antworten, Zu-lang-Fehler und übersehene Fakten, mit Ursachen und Lösungen.
date: 2026-11-19
order: 2
resource: context
related: tokens, caching, claude-code
value: Ergänzt eine Formel für das Kontextbudget, eine Prompt-Vorlage für lange Dokumente, einen Selbsttest zur Position im Kontext und eine Liste typischer Fehlerbilder, alles an Primärquellen belegt.
verified: 2026-12-06
sources: Anthropic, Context windows|https://platform.claude.com/docs/en/build-with-claude/context-windows;;Anthropic, Prompting best practices (long context)|https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices;;Liu et al., Lost in the Middle|https://arxiv.org/abs/2307.03172;;OpenAI Help, What are tokens and how to count them|https://help.openai.com/en/articles/4936856-what-are-tokens-and-how-to-count-them
format: troubleshooting
opening: mistake
---

Der häufigste Fehler bei langen KI-Chats ist, dem Modell die Schuld zu geben. „Es hat vergessen, was ich gesagt habe“ klingt nach Nachlässigkeit, also wiederholt man sich lauter. Meistens hat das Modell nichts vergessen. Der Text lag nie auf seinem Schreibtisch, oder er war so tief vergraben, dass er kaum zählte. Dieser Schreibtisch ist das **Kontextfenster**: die maximale Textmenge, gemessen in [Tokens](@guide:tokens), die ein Modell auf einmal berücksichtigen kann. Zwischen zwei Nachrichten erinnert sich das Modell nicht an dich. Jede Antwort entsteht aus dem Text, den es erneut als Eingabe bekommt, und das Fenster ist die Größenbegrenzung für diese Eingabe plus die Antwort, die es gleich schreibt.

Diese Seite ist nach Symptomen geordnet. Suche deins, lies die wahrscheinlichen Ursachen in dieser Rangfolge, führe die kurze Prüfung aus und wende dann die Lösung an.

## Symptomübersicht

| Was du siehst | Wahrscheinlichste Ursache | Springe zu |
| --- | --- | --- |
| Meine erste Anweisung ist vergessen | Alte Nachrichten wurden verworfen oder sind verschüttet | Symptom 1 |
| Antworten werden vager, je länger der Chat läuft | Aufmerksamkeit verwässert durch ein überladenes Fenster | Symptom 2 |
| „Zu lang“ oder ein 400-Fehler | Eingabe plus Antwort überschreitet das Fenster | Symptom 3 |
| Ein eingefügter Fakt wird übersehen | Der Fakt steht in der Mitte einer sehr langen Eingabe | Symptom 4 |
| Der Chat ist langsam und teuer | Bei jeder Runde wird alles erneut gesendet | Symptom 5 |

## Symptom 1: „Es hat vergessen, was ich am Anfang gesagt habe“

**Wahrscheinliche Ursachen, nach Rang**

1. Die App hat beim vollen Fenster still die ältesten Nachrichten verworfen. Produkte gehen mit einem vollen Fenster auf drei Arten um: Sie lehnen ab, verwerfen alte Nachrichten oder fassen ältere Teile zusammen und behalten die Zusammenfassung.
2. Die Anweisung ist noch da, liegt aber unter vielen späteren Nachrichten.
3. Eine „Gedächtnis“-Funktion hat anderen Text eingefügt, der mit ihr konkurriert. Das Gedächtnis speichert ausgewählte Fakten und fügt sie in künftige Chats wieder ein, belegt das Fenster also jedes Mal erneut.

**So prüfst du es:** Frag: „Zitiere meine erste Anweisung wörtlich.“ Kann sie das Modell nicht, ist der Text weg (Ursache 1). Zitiert es sie, hält sich aber nicht daran, vermute Ursache 2.

**Lösung:** Wiederhole die wichtigsten Regeln in einer aktuellen Nachricht, halte sie kurz und lege dauerhafte Regeln in einen System-Prompt, wo das Produkt es erlaubt. Starte bei langen Projekten einen neuen Chat mit einer Zusammenfassung: „Fasse unsere Entscheidungen, offenen Fragen und Rahmenbedingungen in unter 200 Wörtern zusammen.“ Das ist manuelle Kontextkompression und funktioniert in jeder App.

## Symptom 2: „Die Antworten werden schlechter, je länger der Chat wird“

**Wahrscheinliche Ursachen, nach Rang**

1. Unordnung. Alter, nur halb relevanter Text konkurriert mit deiner aktuellen Frage um Aufmerksamkeit. Anthropic nennt das in der Dokumentation „context rot“: Mit wachsender Token-Zahl lassen Genauigkeit und Erinnerungsvermögen nach.
2. Widersprüche zwischen frühen und späten Anweisungen.
3. Große Werkzeug- oder Suchausgaben, die in den Chat kopiert und nie wieder entfernt wurden.

**So prüfst du es:** Füge deine letzte Frage in einen ganz neuen Chat ein, nur mit den Fakten, die sie braucht. Ist die Antwort deutlich besser, war die Unordnung das Problem.

**Lösung:** Neue Aufgabe, neuer Chat. Nimm nur eine kurze Zusammenfassung mit. Füll das Fenster nicht, nur weil es geht: Ein großes Fenster erlaubt mehr Material, kann aber bei jeder Runde langsamer und teurer sein.

## Symptom 3: „Nachricht zu lang“ oder ein API-Fehler 400

**Wahrscheinliche Ursachen, nach Rang**

1. Die Eingabe allein überschreitet das Fenster.
2. Die Eingabe passt, aber Eingabe plus reservierte Antwort nicht.
3. Versteckte Eingaben, die du nicht mitgezählt hast: System-Prompt, Werkzeugdefinitionen, abgerufene Dokumente, Bilder, Thinking-Tokens.

**So prüfst du es:** Zähle mit dem Tool deines Anbieters, statt zu raten. Als grobe Orientierung nennt die [Hilfeseite von OpenAI zu Tokens](https://help.openai.com/en/articles/4936856-what-are-tokens-and-how-to-count-them) für 100 Tokens etwa 75 englische Wörter, 100.000 Tokens entsprechen also in der Größenordnung 75.000 Wörtern. Bei deutschem Text rechne mit weniger Wörtern pro Token. Die Größen hängen von Modell und Tarif ab: Laut der [Dokumentation zum Kontextfenster](https://platform.claude.com/docs/en/build-with-claude/context-windows) bietet Anthropic bei manchen Modellen bis zu 1 Million Tokens, bei anderen 200.000. Prüfe das genaue Modell, das du nutzt.

**Lösung:** Schick den relevanten Ausschnitt statt der ganzen Datei: Füge Kapitel 3 ein, wenn nur Kapitel 3 zählt, oder teile eine Funktion samt ihren direkten Abhängigkeiten statt des ganzen Repositorys. Bei großen Dokumentsammlungen findet [Retrieval (RAG)](@guide:rag) die passenden Stellen für dich. Verringere die verlangte Antwortlänge, wenn erst die Antwort das Fass zum Überlaufen bringt.

## Symptom 4: „Es hat einen Fakt ignoriert, den ich eingefügt habe“

**Wahrscheinliche Ursachen, nach Rang**

1. Die Position. Liu et al. haben in [„Lost in the Middle“](https://arxiv.org/abs/2307.03172) festgestellt, dass Modelle Informationen aus der Mitte einer langen Eingabe weniger zuverlässig nutzen als vom Anfang oder Ende.
2. Die Frage steht weit entfernt vom Material, auf das sie sich bezieht.
3. Der Fakt war mehrdeutig oder anders formuliert als die Frage.

**So prüfst du es:** Führe den Positionstest unter „Für Neugierige“ unten durch. Er dauert etwa 10 Minuten und liefert Belege für dein eigenes Modell.

**Lösung:** Setze langes Material zuerst und die Frage zuletzt, wiederhole die Frage am Ende und bitte das Modell, die Passage zu zitieren, auf die es sich stützt. Eine Vorlage steht unten.

## Symptom 5: „Der Chat ist langsam und teuer“

**Wahrscheinliche Ursachen, nach Rang**

1. Das ganze Gespräch wird in jeder Runde erneut gesendet, Kosten und Wartezeit wachsen also mit der Chat-Länge.
2. Große Werkzeugausgaben werden in jeder Runde einer Agenten-Schleife erneut gesendet (siehe unseren Leitfaden zu [KI-Agenten](@guide:agents)).
3. Ein langer, unveränderter Anfang wird jedes Mal neu berechnet.

**So prüfst du es:** Sieh dir die Verbrauchszahlen an, die die API liefert oder deine App anzeigt. Wachsende Eingabe-Tokens von Runde zu Runde bestätigen Ursache 1.

**Lösung:** Fasse den Verlauf zusammen, kürze Werkzeugergebnisse und verwende stabilen Text mit [Prompt Caching](@guide:caching) wieder, wo der Anbieter es unterstützt. Caching ändert, was du zahlst, nicht ob der Text zum Fenster zählt.

## Für Neugierige: Budgetformel, Vorlage, Positionstest

**Budgetformel.** Nutzbare Eingabe = Fenster - reservierte Ausgabe - System-Prompt - Werkzeugdefinitionen. Alles in einer Anfrage zählt, auch Werkzeugergebnisse, Bilder und bei vielen Modellen Thinking-Tokens. Beispiel mit angenommenen Zahlen: 200.000 Fenster, 8.000 für die Antwort reserviert, 2.000 System-Prompt und 3.000 Werkzeuge lassen etwa 187.000 für Dokumente und Verlauf.

**Verhalten an der Grenze (Anthropic-API, laut Dokumentation).** Überschreitet allein die Eingabe das Fenster, liefert die API einen 400-Fehler. Bei neueren Modellen kann Eingabe plus maximale Ausgabe das Fenster übersteigen, die Generierung endet dann mit einem eigenen Stop-Grund. Andere Anbieter verhalten sich anders, also teste.

**Vorlage für lange Dokumente.** Material zuerst, Frage zuletzt:

```
<documents>
  <document><source>[Dateiname]</source><document_content>[Text]</document_content></document>
</documents>
<instructions>[Regeln, Ausgabeformat, "zitiere die Passage, auf die du dich stützt"]</instructions>
<question>[deine Frage, hier am Ende wiederholt]</question>
```

Anthropics [Prompting-Leitfaden](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices) empfiehlt diese Reihenfolge ab Eingaben von 20.000 Tokens und berichtet, eine Frage am Ende könne in den eigenen Tests die Qualität verbessern. Nimm das als Hinweis, den du an deiner Aufgabe prüfst.

**Positionstest (10 Minuten).** Nimm ein langes Dokument und einen Fakt, den du kennst. Stelle dieselbe Frage mit dem Fakt am Anfang, in der Mitte und am Ende. Führe jede Variante dreimal aus und notiere die Treffer.

| Position des Fakts | Lauf 1 | Lauf 2 | Lauf 3 |
| --- | --- | --- | --- |
| Anfang | | | |
| Mitte | | | |
| Ende | | | |

Das sind deine eigenen Belege für dein eigenes Modell. Einen Benchmark veröffentlichen wir in diesem Artikel nicht.

**Fehlerbilder:**

- Stilles Abschneiden in Chat-Apps, wodurch Regeln verschwinden.
- Riesige Werkzeugausgaben, die ein Agent in jeder Runde erneut sendet.
- Gedächtnis-Funktionen, die versteckten Text hinzufügen.

**Wann dieser Rat nicht gilt:** Bei kurzen Chats und kleinen Dateien spielt das alles keine Rolle. Und wenn ein Anbieter alte Runden serverseitig zusammenfasst, prüfe, wie das funktioniert, bevor du selbst etwas baust. Wie bei Programmiersitzungen Projektdateien und Sitzungen das Fenster nutzen, steht in unserem [Claude-Code-Leitfaden](@guide:claude-code).

## Das Wichtigste in Kürze

- Das Kontextfenster ist die maximale Token-Menge, die ein Modell auf einmal verarbeitet, Eingabe und Ausgabe zusammen.
- Anweisungen, Verlauf, Dateien, Werkzeugergebnisse und die Antwort teilen sich diesen Platz.
- Lange Chats können schon vor dem Limit schlechter werden, halte sie also fokussiert.
- Zusammenfassungen, frische Chats, gezielte Ausschnitte und Caching sind die wichtigsten Gegenmittel.
- Fenstergrößen ändern sich oft. Prüfe die Dokumentation für dein genaues Modell.

Die kostenlose [Checkliste zum Kontextfenster](@res:context) unten gibt dir eine kurze Routine für den Moment, bevor du ein großes Dokument einfügst oder einen langen Chat fortsetzt. Zur Struktur von Prompts siehe unsere [Prompt-Gewohnheiten](@guide:prompts).

## Quellen

Zuletzt geprüft: 2026-12-06.

- [Anthropic: Context windows](https://platform.claude.com/docs/en/build-with-claude/context-windows)
- [Anthropic: Prompting best practices (long context)](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices)
- [Liu et al., Lost in the Middle (arXiv 2307.03172)](https://arxiv.org/abs/2307.03172)
- [OpenAI: What are tokens and how to count them](https://help.openai.com/en/articles/4936856-what-are-tokens-and-how-to-count-them)

## Häufige Fragen

### Ist das Kontextfenster dasselbe wie das Gedächtnis des Modells?

Ungefähr: Es ist das Kurzzeit-Arbeitsgedächtnis für die aktuelle Antwort, kein Langzeitspeicher. Gedächtnis-Funktionen mancher Apps sind eine eigene Schicht, die gespeicherte Fakten wieder ins Fenster einfügt.

### Liefert ein größeres Kontextfenster immer bessere Antworten?

Nein. Ein größeres Fenster erlaubt mehr Material, aber sehr lange Eingaben können langsamer, teurer und manchmal unzuverlässiger bei Details aus der Mitte sein. Fokussierter Kontext gewinnt meist.

### Warum hat die KI meine erste Anweisung vergessen?

Entweder hat das Gespräch das Fenster überschritten und die ältesten Nachrichten wurden verworfen, oder die Anweisung liegt unter vielen späteren Nachrichten. Wiederhole wichtige Regeln und halte Chats kurz.

### Wie sehe ich, wie viel vom Fenster ich verbraucht habe?

Manche Apps und APIs zeigen den Verbrauch an. Sonst schätze mit der Regel von etwa vier Zeichen pro Token oder nutze den Token-Zähler deines Anbieters.

### Kann ich das Fenster vergrößern?

Nicht selbst. Es ist eine Eigenschaft des Modells und manchmal deines Tarifs. Du kannst es aber effizienter nutzen oder ein Modell mit größerem Fenster wählen.
