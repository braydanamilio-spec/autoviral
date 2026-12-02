---
id: compare
title: ChatGPT, Claude, Gemini: Vergleich nach Kriterien
description: ChatGPT, Claude und Gemini im Direktvergleich nach fünf Kriterien: Aufgaben, Kontext, Datenschutz, Preismodell und Ökosystem, mit 3-Aufgaben-Test.
date: 2026-11-26
order: 9
related: context, prompts, free-workflow
value: A routing table, a worked token-cost calculation with stated assumptions and a pitfall list that make the 3-task test faster and harder to bias.
verified: 2026-12-02
format: head-to-head
opening: question
sources: Claude models overview and pricing (Anthropic docs)|https://platform.claude.com/docs/en/about-claude/models/overview;;OpenAI models (API docs)|https://developers.openai.com/api/docs/models;;Gemini models|https://aistudio.google.com/docs/models;;Data controls FAQ (OpenAI Help)|https://help.openai.com/en/articles/7730893-data-controls-faq;;Is my data used for model training? (Anthropic privacy center)|https://privacy.claude.com/en/articles/10023580-is-my-data-used-for-model-training;;NIST AI Risk Management Framework|https://www.nist.gov/itl/ai-risk-management-framework
---

Wenn drei Assistenten deine Frage alle flüssig beantworten, was vergleichst du dann eigentlich? Flüssigkeit jedenfalls nicht, die haben alle drei. Die Unterschiede, die zählen, liegen an fünf Stellen, und die meisten hängen von dir ab, nicht vom Produkt. Modelle, Limits und Tarife von OpenAI, Anthropic und Google ändern sich außerdem oft, sodass jede feste Rangliste, auch unsere, schnell veraltet. Diese Seite liefert deshalb zuerst die Kriterien, dann ein Urteil, wie du jedes einzelne bewertest, und eine kurze Wenn-dann-Hilfe. Am Ende steht ein einstündiger Test, damit die Entscheidung auf deinen eigenen Belegen beruht.

## Die Kriterien im Überblick

| Kriterium | Was du vergleichst | Wo die Antwort steht | Wer entscheidet |
| --- | --- | --- | --- |
| Aufgabenpassung | Ton, Struktur, Befolgen von Anweisungen bei deinen Aufgaben | Dein eigener Test nebeneinander | Du |
| Kontext und Dateien | Eingabegröße, Dateiregeln, Verhalten über dem Limit | Modellseiten von [Anthropic](https://platform.claude.com/docs/en/about-claude/models/overview), [OpenAI](https://developers.openai.com/api/docs/models) und [Gemini](https://aistudio.google.com/docs/models) | Deine Dokumente |
| Datenschutz | Trainingsschalter, Speicherdauer, temporäre Chats, Unterschiede zwischen Tarifen | [Datenkontrollen bei OpenAI](https://help.openai.com/en/articles/7730893-data-controls-faq), [Anthropic zum Training mit Daten](https://privacy.claude.com/en/articles/10023580-is-my-data-used-for-model-training) | Deine Daten und dein Arbeitgeber |
| Preismodell | Grenzen der Gratis-Stufe, Pauschale oder nutzungsbasiert, Chat- oder API-Abrechnung | Die jeweils aktuelle Preisseite | Deine Menge |
| Ökosystem | Konnektoren, Apps, API, die Office-Suite, in der du ohnehin arbeitest | Integrationsdokumentation des Produkts | Deine Alltagswerkzeuge |

Lies die Tabelle als Landkarte, nicht als Wertung. Keine der fünf Zeilen hat einen dauerhaften Sieger.

## Urteil, Kriterium für Kriterium

**Aufgabenpassung: kein Gesamtsieger, und wir tun nicht so.** Die Assistenten unterscheiden sich in Stil, darin, wie genau sie Anweisungen folgen, und darin, wie sie mit deinem Material umgehen. Diese Unterschiede sind echt, aber persönlich. Ein Benchmark mit Rätselaufgaben sagt wenig darüber, ob einer deine Mails im richtigen Ton schreibt. Urteil: entschieden allein durch deine eigenen Aufgaben (siehe Test unten).

**Kontext und Dateien: passe die Zahl an deine Dokumente an.** Das [Kontextfenster](@guide:context) ist die Textmenge, die ein Modell gleichzeitig berücksichtigen kann. Ein größeres Fenster ist nicht automatisch besser: Lange Eingaben kosten mehr [Tokens](@guide:tokens), können Antworten verlangsamen, und Modelle nutzen Informationen in sehr langen Eingaben womöglich weniger zuverlässig. Prüfe auch, ob Chat-App und Entwickler-API unterschiedliche Limits haben. Urteil: Wähle die Größe, die deine echten Dokumente brauchen, nicht die größte Zahl auf einer Seite.

**Datenschutz: im Grundsatz Gleichstand, in den Einstellungen ein Unterschied.** Jeder Anbieter dokumentiert seinen eigenen Schalter für das Modelltraining und sein eigenes Verhalten bei temporären Chats, und die Regeln unterscheiden sich oft zwischen kostenlosen, bezahlten, Team- und Enterprise-Tarifen. Arbeits- oder Schulkonten sind meist strenger als private. Urteil: Das bessere Produkt ist das, dessen aktuelle Dokumentation du gelesen und dessen Einstellungen du gesetzt hast. Gibt es eine Richtlinie in deiner Organisation, geht sie vor. Wer personenbezogene Daten aus der EU verarbeitet, muss zudem die DSGVO beachten.

**Preis: vergleiche das Zahlungsmodell, nicht den Schaupreis.** Ein Pauschalabo ist planbar. Nutzungsbasierte Abrechnung kann bei leichter oder automatisierter Nutzung günstiger sein. Ein Chat-Abo enthält die API-Nutzung oft nicht. Urteil: Rechne mit deiner Menge (ein Rechenbeispiel steht im Vertiefungsteil).

**Ökosystem: oft der eigentliche Ausschlag.** Die beste Antwort nützt wenig, wenn du sie fünfmal hin und her kopieren musst. Arbeitest du in der Arbeitsumgebung eines Anbieters, prüfe, ob dessen Assistent eingebaut ist. Wenn du selbst baust, vergleiche API, SDKs und Standards wie [MCP](@guide:mcp). Urteil: Die Einbindung in deine bestehenden Werkzeuge entscheidet über den Alltagskomfort meist mehr als die reine Modellqualität.

## Wähle A, B oder C, wenn ...

Die Tabelle ordnet Situationen dem zu, was du abwägen solltest. Sie nennt keine Marke als Sieger, weil sich die Produktfakten ändern; sie sagt dir, was du prüfen sollst.

| Wenn deine Lage so aussieht ... | Neige zu dem Assistenten, der ... | Preis dafür |
| --- | --- | --- |
| Gelegentliches Schreiben und Fragen | eine großzügige Gratis-Stufe und die Oberfläche hat, die du am einfachsten findest | Nachrichtenlimits und langsamerer Zugang zu Stoßzeiten |
| Lange Berichte, Verträge, Transkripte | deine längste echte Datei ohne Kürzung annimmt | Mehr Tokens kosten mehr und werden womöglich ungleichmäßig genutzt |
| Du verbringst den Tag in einer Office-Suite | in diese Suite eingebaut ist | Du bindest dich an ein Ökosystem |
| Sensible oder regulierte Daten | Datenbedingungen auf Tarifebene und Admin-Kontrollen bietet, die du überprüfen kannst | Business-Tarife kosten mehr |
| Du baust eine App | den besseren API-Preis pro Token und ein SDK für deine Sprache hat | Ein Chat-Abo deckt die API-Nutzung nicht ab |
| Du willst bei wichtigen Fragen eine zweite Meinung | von einem anderen Anbieter stammt als dein Hauptassistent | Zwei Konten, dazu eine Regel, welche Daten wohin dürfen |

Mehrere Assistenten zu nutzen ist legitim. Viele halten einen Hauptassistenten und einen zweiten für bestimmte Aufgaben, und Gratis-Stufen machen das Ausprobieren billig. Unser [Workflow mit kostenlosen KI-Tools](@guide:free-workflow) zeigt eine Möglichkeit, sie zu kombinieren. Beim Programmieren lohnt es sich, den Test mit einer echten Code-Aufgabe aus deinem Projekt zu wiederholen.

## Der 3-Aufgaben-Test nebeneinander

Er dauert etwa eine Stunde und ersetzt Meinungen durch Belege.

1. Wähle drei echte Aufgaben aus deiner Arbeit: eine Schreibaufgabe, eine Analyse oder Zusammenfassung und eine, die deine Dateien oder eine längere Eingabe nutzt.
2. Schreibe pro Aufgabe einen Prompt und halte ihn bei allen Assistenten identisch (siehe [bessere Prompts schreiben](@guide:prompts)).
3. Lass jeden Prompt in jedem Assistenten laufen, und zwar im Tarif, den du wirklich bezahlen würdest. Speichere die Ergebnisse.
4. Bewerte jedes Ergebnis von 1 bis 5, am besten blind: Eine Freundin oder ein Kollege mischt die Dateien, sodass du nicht weißt, welcher Assistent was geschrieben hat.
5. Wiederhole es einmal mit einer Nachfrage wie „Kürze das und mach es formeller“, um zu sehen, wie jeder mit Überarbeitungen umgeht.

| Kriterium (1 bis 5) | Assistent A | Assistent B | Assistent C |
| --- | --- | --- | --- |
| Inhaltliche Richtigkeit | | | |
| Befolgt meine Anweisungen | | | |
| Stil und Ton passen | | | |
| Kommt mit meinen Dateien oder der Länge zurecht | | | |
| Tempo und Bedienbarkeit | | | |
| Datenschutz-Gefühl | | | |
| Kosten passen | | | |

Prüfe in jeder Ausgabe die Fakten. Eine selbstsichere Antwort ist nicht automatisch richtig, wie [KI-Halluzinationen](@guide:hallucination) erklärt.

## Vertiefung: Kostenrechnung und Verzerrungsfallen

### Rechenbeispiel mit offenen Annahmen

Angenommen, du fasst Berichte über eine API zusammen. Annahmen: 15.000 Eingabe-Tokens und 1.000 Ausgabe-Tokens pro Bericht, 100 Berichte im Monat und ein Preis von 2 US-Dollar pro Million Eingabe-Tokens und 10 US-Dollar pro Million Ausgabe-Tokens. Diese Preise nannte die [Modellübersicht von Anthropic](https://platform.claude.com/docs/en/about-claude/models/overview) am 2026-12-02 für ein Modell. Eingabe: 15.000 x 100 = 1,5 Mio. Tokens = 3,00 US-Dollar. Ausgabe: 1.000 x 100 = 0,1 Mio. Tokens = 1,00 US-Dollar. Gesamt rund 4 US-Dollar im Monat. Setze für jeden Kandidaten den aktuellen Preis von dessen Seite und deine echten Token-Zahlen ein (siehe [Was sind Tokens](@guide:tokens)). Bei leichter Nutzung kann die API günstiger sein als ein Abo, bei intensiver interaktiver Nutzung kann eine Pauschale gewinnen.

### Fallen, die einen Vergleich verzerren

- Pro Assistent andere Prompts oder andere Modellstufen testen.
- Nur nach der ersten Antwort urteilen, nicht nach einer Überarbeitung.
- Antwortlänge für Qualität halten.
- Die Gratis-Stufe des einen Produkts mit der Bezahlstufe eines anderen vergleichen.
- Vergessen, dass sich Produkte ändern: Schreibe Datum und Tarif neben jede Bewertung.

Fragt dein Arbeitsumfeld, warum du ein Werkzeug gewählt hast, liefert das freiwillige [NIST AI Risk Management Framework](https://www.nist.gov/itl/ai-risk-management-framework) das Vokabular dafür.

**Wann das nicht passt:** Schreibt dein Arbeitgeber ein Werkzeug vor oder ist nur ein Produkt für deine Daten freigegeben, erübrigt sich der Vergleich. Und wenn du nur ein paar Mal pro Woche chattest, ist ein einstündiger Test mehr Aufwand, als die Wahl verdient.

Du möchtest eine Bewertungsvorlage zum Wiederverwenden? Lade unsere kostenlose [Vergleichs-Checkliste](@res:free-workflow) herunter und teste zwei Assistenten mit denselben Prompts.

## Das Wichtigste auf einen Blick

- Ranglisten und Funktionstabellen altern schnell; Kriterien und eigene Tests nicht.
- Beurteile fünf Dinge: Aufgabenpassung, Kontextgröße, Datenschutzeinstellungen, Preismodell und Ökosystem.
- Teste drei echte eigene Aufgaben nebeneinander mit identischen Prompts und bewerte sie.
- Lies die aktuelle Dokumentation jedes Anbieters zu Limits, Tarifen und Datenrichtlinien.
- Prüfe Fakten, egal welchen Assistenten du wählst, und füge keine sensiblen Daten ein, solange du die Einstellungen nicht verstehst.

**Quellen (geprüft am 2026-12-02)**

- [Claude-Modellübersicht und Preise, Anthropic-Dokumentation](https://platform.claude.com/docs/en/about-claude/models/overview)
- [OpenAI-Modelle, API-Dokumentation](https://developers.openai.com/api/docs/models)
- [Gemini-Modelle](https://aistudio.google.com/docs/models)
- [Datenkontrollen-FAQ, OpenAI-Hilfe](https://help.openai.com/en/articles/7730893-data-controls-faq)
- [Wird mit meinen Daten trainiert? Anthropic-Datenschutzcenter](https://privacy.claude.com/en/articles/10023580-is-my-data-used-for-model-training)
- [NIST AI Risk Management Framework](https://www.nist.gov/itl/ai-risk-management-framework)

## Häufige Fragen

### Welcher Assistent ist der beste?

Eine einzige Antwort gibt es nicht, denn „am besten“ hängt von deinen Aufgaben, deinem Budget und deinem Datenschutzbedarf ab. Mach den 3-Aufgaben-Test mit deiner eigenen Arbeit und lass die Punkte entscheiden.

### Lohnt sich der Bezahltarif?

Probiere zuerst die Gratis-Stufe und notiere, wo sie dich bremst, etwa bei Nachrichtenlimits oder Dateigröße. Blockieren diese Grenzen echte Arbeit, kann sich ein Bezahltarif lohnen. Prüfe die aktuellen Tarifdetails des Anbieters, bevor du dich entscheidest.

### Kann ich den Assistenten später wechseln?

Ja. Bewahre deine besten Prompts in einem Dokument auf, dann kannst du sie überall wiederverwenden. Ob sich frühere Chats exportieren oder löschen lassen, hängt vom Produkt ab; schau in die Einstellungen.

### Bedeutet ein größeres Kontextfenster bessere Antworten?

Nicht unbedingt. Du kannst mehr Material einbringen, aber sehr lange Eingaben kosten mehr und werden womöglich weniger zuverlässig verarbeitet. Nimm die Größe, die deine Aufgabe braucht.

### Ist es sicher, Arbeitsdokumente einzufügen?

Das hängt vom Produkt, vom Tarif und von den Regeln deiner Organisation ab. Lies die Daten- und Datenschutzeinstellungen, halte dich an die Richtlinie deines Arbeitgebers und entferne sensible Angaben, wenn du unsicher bist.
