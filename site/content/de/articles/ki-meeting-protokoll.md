---
id: ai-meeting-notes
title: KI-Meeting-Protokoll: Vom Chaos zu klaren Aufgaben
description: So macht ein KI-Meeting-Protokoll aus einer zähen Stunde Entscheidungen und Zuständige, mit Vorlage, Tipps zur Einwilligung und Prüfschritten.
date: 2026-12-16
publish_at: 2026-12-16T09:00
order: 105
category: workflows
tags: Meetings|Produktivität|Kostenlose Tools
tagkeys: meetings|productivity|free-tools
flow: Einwilligung einholen>Transkript erfassen>Mit Vorlage zusammenfassen>Details prüfen>Aufgaben verschicken
glance: Ergebnis=Entscheidungen, Zuständige, Fristen|Wichtigster Schritt=Zuerst um Einwilligung bitten|Immer=Vor dem Versenden prüfen
anchors: KI-Meeting-Protokoll|KI-Notizen im Meeting|Besprechungszusammenfassung|KI-Zusammenfassung von Meetings|automatisches Protokoll
sources: Google-Meet-Hilfe: Notizen mit Gemini|https://support.google.com/meet/answer/14754931;;OpenAI-Leitfaden zum Prompt Engineering|https://developers.openai.com/api/docs/guides/prompt-engineering;;Best Practices zum Prompting von Anthropic|https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices
related: safety, prompts, prompt-templates-for-work, best-free-ai-tools, ai-tools-for-students
level: Einsteiger
value: Eine JSON-Notizvorlage, die für jede Entscheidung und Aufgabe ein Belegzitat verlangt, damit Zusammenfassungen prüfbar werden und in Aufgabentools fließen können.
format: teardown
opening: mistake
verified: 2026-12-02
approved: 2026-12-05 owner standing rule 2026-12-04: web articles publish when QA passes; translation reviewed by a separate AI agent (owner decision 2026-12-05 relayed by coordinating session: no native review)
---

Der häufigste Fehler beim **KI-Meeting-Protokoll** ist auch der billigste: Transkript einfügen, „fasse das zusammen“ tippen und das Ergebnis ungelesen weiterleiten. Die Zusammenfassung klingt selbstsicher, also prüft niemand, und aus einem zögerlichen „das sollten wir uns vielleicht mal ansehen“ wird stillschweigend „beschlossen“. Dieser Ratgeber zerlegt ein realistisches Beispiel Zeile für Zeile und zeigt, was schiefgeht und wie ein besserer Prompt es behebt.

Alles, was unten mit „Beispiel“ gekennzeichnet ist, haben wir zu Lehrzwecken konstruiert. Es ist keine Ausgabe eines echten Tool-Laufs, und echte Tools formulieren anders.

## Wie Erfassung und Zusammenfassung zusammenspielen

Die meisten Setups haben zwei Stufen. Die **Erfassung** macht aus Sprache Text: ein Transkript aus einem Videokonferenz-Tool, eine hochgeladene Aufnahme oder eine eingebaute Notizfunktion. Die **Zusammenfassung** ist ein Sprachmodell, das diesen Text liest. Fehler der ersten Stufe fließen direkt in die zweite.

Manche Produkte erledigen beides in der Meeting-App. Googles Hilfeseite zu Gemini in Google Meet beschreibt die Funktion „Take notes for me“ (Notizen für mich erstellen). Sie setzt eine berechtigte Workspace-Edition oder einen Google-AI-Tarif voraus, kann von der Administration abgeschaltet sein und ist auf unterstützte Sprachen beschränkt. Die Verfügbarkeit schwankt, also prüfe die [Hilfeseite zu Meet](https://support.google.com/meet/answer/14754931) für dein Konto. Der leichtere Weg: ein Transkript, das du teilen darfst, in einen allgemeinen Assistenten einfügen. Unsere Übersicht über die besten kostenlosen KI-Tools kann dir bei der Wahl helfen.

## Das Untersuchungsobjekt: ein Transkript und ein fauler Prompt

Beispielauszug aus einem Transkript (erfunden):

```text
[00:12:40] Ana:   Also, der Launch. Ich denke, Freitag könnte gehen, wenn die QA fertig ist.
[00:12:52] Ben:   Die QA ist größtenteils fertig. Das übernehme ich.
[00:13:05] Ana:   Super. Und wir sollten uns irgendwann mal die Preisseite ansehen.
[00:13:20] Chris: Ben, welcher Ben? Ich habe zwei Bens in der Einladung.
[00:13:28] Ana:   Ben aus der QA. Gut. Über die Preise reden wir nächste Woche.
```

Beispiel für einen faulen Prompt und die Art von Ausgabe, die dabei meist herauskommt:

```text
PROMPT:  Fasse dieses Meeting zusammen.

AUSGABE (Beispiel):
Das Team hat sich auf den Launch am Freitag geeinigt. Ben schließt die QA ab. Die Preisseite wird überprüft.
```

## Zerlegung Zeile für Zeile

| Zeile der Ausgabe | Was das Transkript wirklich sagt | Problem |
| --- | --- | --- |
| „Das Team hat sich auf den Launch am Freitag geeinigt.“ | „Freitag könnte gehen, wenn die QA fertig ist.“ | Aus einer Bedingung wurde eine Entscheidung. |
| „Ben schließt die QA ab.“ | „Das übernehme ich“, und es gibt zwei Bens. | Die Zuständigkeit ist unklar; „das“ wurde nie definiert. |
| „Die Preisseite wird überprüft.“ | „Sollten uns … irgendwann mal ansehen.“ | Ein vager Wunsch wurde zur Zusage. Keine zuständige Person, kein Datum. |
| (fehlt) | „Über die Preise reden wir nächste Woche.“ | Ein echter Folgetermin ist unter den Tisch gefallen. |

Das Muster ist in jeder Zeile dasselbe: Das Modell glättet Unsicherheit zu Gewissheit. Das ist kein Fehler eines einzelnen Produkts, sondern das, was eine Zusammenfassung tut, wenn du es nicht verbietest. Es gehört zur selben Problemfamilie, die wir im Ratgeber zu [KI-Halluzinationen](@guide:hallucination) beschreiben.

## Die Neufassung: Struktur, „nicht genannt“ und Belege

Die Lösung ist ein Prompt, der die Abschnitte benennt, sagt, was bei fehlenden Angaben zu tun ist, und Nachweise verlangt. Füge ihn vor dem Transkript ein:

```text
Gib aus dem folgenden Transkript ausschließlich gültiges JSON in dieser Form zurück:
{
  "summary": "höchstens drei Sätze",
  "decisions": [{"text": "", "decided_by": "nicht genannt", "evidence_quote": ""}],
  "actions": [{"owner": "nicht genannt", "task": "", "deadline": "nicht genannt", "evidence_quote": ""}],
  "open_questions": [""]
}
Regeln: Verwende nur Informationen aus dem Transkript. Jede Entscheidung und jede Aufgabe braucht ein wörtliches
Zitat aus dem Transkript als Beleg. Gibt es kein Zitat, lass den Eintrag weg.
```

Kommentiert, was dir jeder Teil bringt:

- `"decided_by": "nicht genannt"` verhindert, dass das Modell Zuständige rät.
- `evidence_quote` macht aus dem Prüfen eine Suche: Füge das Zitat in die Transkriptsuche ein und vergewissere dich, dass die Person das wirklich gesagt hat.
- „Lass den Eintrag weg“ verhindert Auffüllen.
- In `open_questions` gehören „welcher Ben?“ und der Folgetermin zu den Preisen.

Beispiel für die korrigierte Ausgabe (erfunden):

```json
{"decisions": [],
 "actions": [{"owner": "Ben (QA, bestätigen)", "task": "QA abschließen", "deadline": "nicht genannt",
              "evidence_quote": "Die QA ist größtenteils fertig. Das übernehme ich."}],
 "open_questions": ["Bleibt Freitag der Launch-Termin, wenn sich die QA verzögert?", "Preisseite: wer übernimmt sie, und wann?"]}
```

Beachte, dass die Liste der Entscheidungen leer ist. Für diesen Auszug ist das die richtige Antwort, denn noch hat niemand etwas entschieden. Die Prompting-Empfehlungen von [OpenAI](https://developers.openai.com/api/docs/guides/prompt-engineering) und [Anthropic](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices) stimmen bei den hier genutzten Prinzipien überein: klare Anweisungen, strukturierte Ausgabe und Beispiele. In unserem Beitrag [Bessere Prompts schreiben](@guide:prompts) findest du weitere Muster. Strukturiertes JSON lässt sich außerdem leicht in ein Aufgabentool oder in eine Automatisierung wie die aus unserem n8n-Tutorial importieren.

## Vor und nach dem Meeting

Die Zerlegung zeigt, warum die Qualität des Prompts nur die halbe Miete ist. Die andere Hälfte passiert rund um das Gespräch.

1. **Vorher:** Sag den Teilnehmenden, dass eine KI Notizen oder ein Transkript erstellt, frag, ob jemand widerspricht, und biete an, einen heiklen Abschnitt nicht zu protokollieren. Die Regeln unterscheiden sich je nach Land und Arbeitsplatz, also folge den Vorgaben deines Arbeitgebers und frag im Zweifel die Rechts- oder Personalabteilung. Laut Googles Hilfeseite informiert Meet die Teilnehmenden, wenn Notizen aktiv sind, und die Administration kann eine ausdrückliche Zustimmung verlangen. Höflichkeit zählt trotzdem. Siehe [KI sicher nutzen](@guide:safety).
2. **Währenddessen:** Sprich Entscheidungen und Zuständige laut mit vollem Namen aus: „Entscheidung: Wir liefern am Freitag. Zuständig: Ben aus der QA.“ Es ist der billigste Genauigkeitstrick, den es gibt.
3. **Danach:** Lass die Vorlage laufen, lies die Ausgabe gegen deine eigenen Notizen, kläre Unklares direkt mit der Person und verschicke das Ergebnis innerhalb eines Tages.
4. **Wöchentlich:** Lösche Transkripte, die du nicht mehr brauchst, gemäß deiner Aufbewahrungsregel.

## Zur Vertiefung: Tools, Grenzen und Fehlerbilder

Wenn du Tools vergleichst, teste mit einer echten Aufnahme statt mit einer Funktionsliste. Frag, ob Teilnehmende benachrichtigt werden und Einwilligung unterstützt wird, wo die Daten liegen und wer sie sieht, welche Sprachen verarbeitet werden, ob du Transkript und Zusammenfassung bearbeiten kannst, wie die kostenlosen Grenzen aussehen und ob ein Export in dein Aufgabentool möglich ist. Prüfe die Tarife auf den Seiten der jeweiligen Anbieter.

| Weg | Gut, wenn | Nachteil |
| --- | --- | --- |
| Eingebaute Funktion deiner Meeting-App | Alle sie ohnehin nutzen | Tarif-, Admin- und Sprachgrenzen gelten |
| Transkript in einen Assistenten einfügen | Du deine eigene Vorlage willst | Um den Datenschutz kümmerst du dich selbst |
| Menschliche Notizen plus KI-Überarbeitung | Es um viel geht | Langsamer, am verlässlichsten |

Googles Seite zeigt, wie solche Grenzen in der Praxis aussehen: eine berechtigte Workspace-Edition oder ein Google-AI-Tarif, eine feste Auswahl unterstützter gesprochener Sprachen, jeweils nur eine Sprache, Benachrichtigung der Teilnehmenden und eine optionale Admin-Einstellung zur Einwilligung.

Weitere Fehlerbilder: Transkriptionsfehler durch Namen, Akzente und gleichzeitiges Sprechen; verwechselte Sprecher; **schleichende Verfälschung**, wenn du Zusammenfassungen zusammenfasst (geh immer zum Transkript zurück); und vergessene Transkripte, also schreib ein Löschdatum in die Einladung (30 Tage sind ein Beispiel; deine Vorgaben entscheiden).

**Wann dieser Rat NICHT gilt.** Verzichte auf KI-Notizen bei rechtlichen, personalbezogenen, medizinischen oder anderen sensiblen Gesprächen, außer deine Organisation hat ein bestimmtes Tool freigegeben, und bei winzigen Stand-ups, für die eine geteilte Checkliste genügt.

Willst du daraus eine Routine machen? Mit der [Checkliste für einen kostenlosen KI-Workflow](@res:free-workflow) verkettest du Transkript, Zusammenfassung und Aufgabenverfolgung mit Tools, die nichts kosten.

→ [KI-Tools für Studenten: 6 Mythen und die Fakten](@guide:ai-tools-for-students) · [NotebookLM Anleitung: PDFs als Lernpartner nutzen](@guide:notebooklm-guide)

## Das Wichtigste auf einen Blick

- Ein KI-Meeting-Protokoll entsteht in zwei Schritten, Erfassen und Zusammenfassen, und beide können Fehler einbringen.
- Bitte vor dem Aufzeichnen oder Transkribieren um Einwilligung und halte dich an örtliche Regeln und betriebliche Vorgaben.
- Nutze eine feste Vorlage, die Entscheidungen, Zuständige, Fristen und offene Fragen trennt.
- Sag dem Modell, es soll bei fehlenden Angaben „nicht genannt“ schreiben statt zu raten.
- Prüfe jede Zusammenfassung vor dem Versenden, besonders Namen, Daten und Zusagen.

## Häufige Fragen

### Welches KI-Tool ist das beste für Meeting-Protokolle?

Eine einzige beste Option gibt es nicht. Eingebaute Funktionen deiner Meeting-App sind bequem, ein allgemeiner Assistent mit eingefügtem Transkript ist flexibel. Vergleiche ein paar anhand einer echten Aufnahme und prüfe Tarife und Sprachunterstützung beim jeweiligen Anbieter.

### Ist es legal, ein Meeting mit KI aufzuzeichnen?

Die Regeln unterscheiden sich je nach Land, Bundesstaat und Arbeitsplatz, und mancherorts ist die Zustimmung aller Teilnehmenden nötig. Informiere die Leute vorher, hole ihr Einverständnis ein und frag im Zweifel die Rechts- oder Personalabteilung. Dieser Artikel ist allgemeine Information, keine Rechtsberatung.

### Wie genau sind KI-Zusammenfassungen von Meetings?

Sie können hilfreich sein, sind aber nicht immer genau. Transkriptionsfehler, unklare Sprecher und erfundene Details können sich einschleichen. Behandle die Zusammenfassung als Entwurf und prüfe Entscheidungen, Zuständige und Daten, bevor du sie teilst.

### Kann ich kostenlose KI-Tools für Meeting-Notizen nutzen?

Oft ja, innerhalb der Grenzen des kostenlosen Tarifs bei Nachrichten, Dateigröße oder Funktionen. Die aktuellen Obergrenzen stehen auf der Preisseite des Anbieters. Füge keine vertraulichen Inhalte in Tools ein, die du nicht geprüft hast.

### Wie bekomme ich bessere Meeting-Notizen von der KI?

Gib eine klare Vorlage vor, sprich Entscheidungen und Zuständige im Meeting laut aus, sorge für guten Ton und sag dem Modell, es soll keine Fakten ergänzen, die nicht im Transkript stehen. Prüfe das Ergebnis dann selbst.
