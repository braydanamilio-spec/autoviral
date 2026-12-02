---
id: context
title: Kontextfenster KI erklärt: Das Arbeitsgedächtnis
description: Was ist das Kontextfenster einer KI? Was es füllt, warum lange Chats schlechter werden und wie du es mit ChatGPT, Claude und Gemini clever nutzt.
date: 2026-11-19
order: 2
resource: context
related: tokens, caching, claude-code
---

Du fügst ein langes Dokument in einen KI-Assistenten ein, stellst fünf Fragen, und irgendwo bei Frage sechs werden die Antworten schwammig. Oder die App meldet, die Unterhaltung sei zu lang. Die Ursache ist fast immer dieselbe: das **Kontextfenster der KI**. Wer es versteht, macht aus einer verwirrenden Einschränkung etwas, das er gezielt steuern kann.

## Was ist ein Kontextfenster?

Das Kontextfenster ist die maximale Textmenge, gemessen in [Tokens](/de/guides/was-sind-tokens-ki/), die ein Modell auf einmal berücksichtigen kann. Stell dir das als **Arbeitsgedächtnis** vor oder als Schreibtisch mit fester Größe. Alles, was das Modell für die aktuelle Antwort braucht, muss auf diesen Tisch passen. Was nicht draufpasst, ist für das Modell schlicht unsichtbar.

Ein Sprachmodell erinnert sich zwischen Unterhaltungen nicht so an dich wie ein Mensch. Bei jeder Antwort bekommt es den relevanten Text erneut als Eingabe, und das Kontextfenster ist die Größenobergrenze für diese Eingabe plus die Antwort, die es gerade schreibt.

## Was zählt zum Kontextfenster?

Viele nehmen an, nur ihre letzte Nachricht zähle. Tatsächlich enthält das Fenster meist all dies:

- **System-Anweisungen**, die die App oder du festgelegt hast, etwa „Du bist ein hilfsbereiter Tutor“.
- **Die gesamte bisherige Unterhaltung**: deine Nachrichten und die früheren Antworten des Modells.
- **Eingefügtes oder angehängtes Material**: Dokumente, Code, Tabellen, Webseiten, Bilder.
- **Ergebnisse von Tools und Suchen**, die die App in deinem Auftrag geholt hat.
- **Die Antwort, die gerade entsteht**, denn auch sie braucht Platz.

Deshalb kann sich ein Chat zehn Runden lang gut anfühlen und dann plötzlich an die Grenze stoßen. Jede Runde legt etwas auf den Stapel.

## Wie groß sind Kontextfenster?

Die Größen sind über die Jahre stark gewachsen, von wenigen tausend Tokens auf hunderttausende und bei manchen Modellen und Tarifen auf eine Million oder mehr. Sie unterscheiden sich je nach Modell und Produktstufe und ändern sich oft. Schau deshalb in die Dokumentation des Modells, das du wirklich nutzt, statt dich auf eine Zahl aus einem Artikel zu verlassen. Als grobe Orientierung: 100.000 Tokens entsprechen etwa 75.000 englischen Wörtern, also einem langen Buchkapitel oder mehreren langen Berichten.

Ein größeres Fenster ist nützlich, aber kein Zauber.

## Was passiert, wenn das Limit erreicht ist?

Die Produkte gehen unterschiedlich mit einem vollen Fenster um:

1. **Sie lehnen ab** und bitten dich, die Eingabe zu kürzen oder einen neuen Chat zu starten.
2. **Sie werfen die ältesten Nachrichten stillschweigend raus**, sodass das Modell den Anfang vergisst.
3. **Sie fassen ältere Teile zusammen** und behalten nur die Zusammenfassung.

Variante 2 erklärt eine häufige Klage: „Das hat vergessen, was ich am Anfang gesagt habe.“ Die Anweisung wurde wahrscheinlich aus dem Fenster geschoben.

## Warum lange Chats schon vor dem Limit schlechter werden

Forschende haben beobachtet, dass Modelle Informationen weniger zuverlässig nutzen, wenn sie mitten in sehr langen Eingaben vergraben sind. Dieses Muster nennt man oft „Lost in the Middle“. Auch ohne diesen Effekt steckt ein langer Chat voller alter, halb relevanter Texte, die mit deiner aktuellen Frage um Aufmerksamkeit konkurrieren. Ein riesiger Kontext kann außerdem langsamer und teurer sein, weil bei jeder Runde mehr Tokens verarbeitet werden müssen.

Ein großes Fenster heißt also nicht, dass du es füllen solltest. Behandle es wie ein Budget.

## So gehst du praktisch mit dem Kontextfenster um

### Wichtige Anweisungen dort platzieren, wo sie gesehen werden

Formuliere Ziel, Randbedingungen und Ausgabeformat klar und wiederhole Kernregeln in einer späteren Nachricht, wenn der Chat lang ist. Bei Aufgaben mit langen Dokumenten setzt du die Frage nahe an das Material, auf das sie sich bezieht, oder wiederholst sie am Ende.

### Bei neuem Thema neu starten

Neue Aufgabe, neuer Chat. Du verlierst nichts Wichtiges, und das Modell beginnt mit einem leeren Schreibtisch. Brauchst du Kontinuität, schreibe eine kurze Zusammenfassung der bisherigen Entscheidungen und füge sie in den neuen Chat ein.

### Zusammenfassen, statt alles mitzuschleppen

Bitte das Modell: „Fasse unsere Entscheidungen, offenen Fragen und Randbedingungen in unter 200 Wörtern zusammen.“ Starte dann einen neuen Chat mit dieser Zusammenfassung. Das ist manuelle Kontextkompression, und sie funktioniert in jeder App.

### Den relevanten Ausschnitt senden, nicht die ganze Datei

Wenn nur Kapitel 3 zählt, füge Kapitel 3 ein. Bei Code teilst du die Funktion samt direkten Abhängigkeiten statt des gesamten Repositorys. Bei sehr großen Dokumentsammlungen lohnt sich [Retrieval (RAG)](/de/guides/rag-fuer-einsteiger/), das passende Passagen automatisch findet.

### Wiederkehrenden Kontext günstig wiederverwenden

Wenn du bei jeder Anfrage dieselben langen Anweisungen oder dasselbe Referenzmaterial mitschickst, kann [Prompt Caching](/de/guides/prompt-caching-erklaert/) Kosten und Wartezeit für den wiederholten Teil senken, sofern dein Anbieter es unterstützt.

### Das Ausgabebudget im Blick behalten

Auch die Antwort braucht Platz. Wenn du eine sehr lange Eingabe einfügst und eine sehr lange Ausgabe verlangst, kann die Summe das Limit überschreiten, obwohl die Eingabe allein hineinpasst.

## Kontextfenster oder Memory-Funktion?

Viele Assistenten bieten inzwischen eine „Memory“-Funktion, die Fakten über dich chatübergreifend speichert. Das ist etwas anderes als das Kontextfenster. Memory-Funktionen sichern ausgewählte Informationen und fügen sie in künftige Unterhaltungen ein, sie belegen also jedes Mal wieder einen Teil des Fensters. Das Modell bekommt dadurch kein unbegrenztes Erinnerungsvermögen. Für jede einzelne Antwort bleibt das Fenster die harte Grenze.

## Ein einfaches Denkmodell

Stell dir ein Whiteboard fester Größe vor. In jeder Runde schreibt ihr beide darauf, du und die App. Ist es voll, muss jemand etwas wegwischen oder ein neues Board beginnen. Das Modell kann nur über das nachdenken, was gerade auf dem Board steht. Deine Aufgabe ist, das Board ordentlich zu halten: Schreib auf, was zählt, wisch weg, was nicht, und setz die wichtigen Fakten dorthin, wo man sie leicht findet.

## Typische Fehler im Umgang mit dem Kontextfenster

Ein paar Muster begegnen einem immer wieder. Erstens: Ein Chat wird tagelang weitergeführt, obwohl sich das Thema längst geändert hat. Das Modell schleppt dann alte Entwürfe, verworfene Ideen und überholte Randbedingungen mit, und die Antworten werden unschärfer. Zweitens: Ein ganzes PDF wird eingefügt, obwohl nur zwei Seiten relevant sind. Das kostet Tokens und lenkt vom Wesentlichen ab. Drittens: Die wichtigste Regel steht ganz am Anfang eines sehr langen Chats und wird nie wiederholt. Wenn das Modell sie später ignoriert, liegt das selten an bösem Willen, sondern daran, dass sie aus dem Fenster gerutscht oder unter neuem Material begraben ist.

Hilfreich ist eine kleine Routine: Lies vor dem Einfügen kurz durch, was du brauchst, schreibe Ziel und Format in ein bis zwei Sätzen auf und prüfe nach etwa zwanzig Runden, ob eine Zusammenfassung und ein frischer Start sinnvoll wären. Diese drei Handgriffe kosten wenige Sekunden und ersparen dir viel Frust mit langen Unterhaltungen.

## Das Wichtigste auf einen Blick

- Das Kontextfenster ist die maximale Tokenzahl, die ein Modell auf einmal verarbeiten kann, Eingabe und Ausgabe zusammen.
- Anweisungen, Verlauf, Dateien, Tool-Ergebnisse und die Antwort teilen sich diesen Platz.
- Lange Chats können schon vor dem Limit nachlassen, halte sie deshalb fokussiert.
- Zusammenfassungen, frische Chats, gezielte Ausschnitte und Caching sind die wichtigsten Werkzeuge.
- Fenstergrößen ändern sich oft. Prüfe die Dokumentation für dein konkretes Modell.

Unsere kostenlose [Checkliste zum Kontextfenster](/de/resources/checkliste-kontextfenster/) unten gibt dir eine kurze Routine, bevor du ein großes Dokument einfügst oder einen langen Chat fortsetzt.

## Häufige Fragen

### Ist das Kontextfenster dasselbe wie das Gedächtnis des Modells?

Ungefähr: Es ist das Kurzzeit-Arbeitsgedächtnis für die aktuelle Antwort, kein Langzeitspeicher. Memory-Funktionen in manchen Apps sind eine getrennte Schicht, die gespeicherte Fakten wieder ins Fenster einfügt.

### Liefert ein größeres Kontextfenster immer bessere Antworten?

Nein. Ein größeres Fenster erlaubt mehr Material, aber sehr lange Eingaben können langsamer und teurer sein und nutzen Details aus der Mitte manchmal weniger zuverlässig. Fokussierter Kontext gewinnt meist.

### Warum hat die KI meine erste Anweisung vergessen?

Entweder hat die Unterhaltung das Fenster überschritten und die ältesten Nachrichten wurden verworfen, oder die Anweisung ging zwischen vielen späteren Nachrichten unter. Wiederhole wichtige Regeln und halte Chats kurz.

### Wie sehe ich, wie viel vom Fenster ich schon belegt habe?

Manche Apps und APIs zeigen den Verbrauch an. Andernfalls schätzt du mit der Regel von etwa vier Zeichen pro Token oder nutzt den Token-Zähler deines Anbieters.

### Kann ich das Kontextfenster vergrößern?

Nicht selbst. Es ist eine Eigenschaft des Modells und manchmal deines Tarifs. Du kannst es aber effizienter nutzen oder ein Modell mit größerem Fenster wählen.
