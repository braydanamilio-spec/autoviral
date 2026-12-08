---
id: free-workflow
title: Kostenlose KI-Tools: Workflow-Checkliste zum Abhaken
description: Checkliste, die kostenlose KI-Tools für Planung, Recherche, Entwurf, Lektorat, Bilder verkettet, mit Limit-Protokoll und Regel, wann Bezahlen lohnt.
date: 2026-11-25
order: 8
resource: free-workflow
value: Eine Vorlage für ein Limit-Protokoll und eine Regel, wann du zahlst oder das Tool wechselst, gestützt auf die aktuellen Limit- und Datenkontroll-Seiten der Anbieter selbst.
verified: 2026-12-06
sources: Gemini Notebook (NotebookLM) usage limits|https://support.google.com/notebooklm/answer/17670842;;Gemini Notebook (NotebookLM) plans|https://support.google.com/notebooklm/answer/16213268;;OpenAI, Data controls in ChatGPT|https://help.openai.com/en/articles/7730893-data-controls-faq;;NIST AI Risk Management Framework|https://www.nist.gov/itl/ai-risk-management-framework
related: prompts, tokens, rag
format: checklist
opening: command-or-code
---

```
Tool | Phase | Limit-Art | Zurücksetzung | Training mit meinen Daten? | Kommerziell erlaubt? | Quell-URL | Geprüft am
```

Diese eine Zeile ist die nützlichste Gewohnheit in diesem Artikel: ein **Limit-Protokoll** mit einer Zeile pro kostenlosem Tool. Gratisstufen ändern sich oft, die dauerhafte Fähigkeit ist also, sie schnell zu prüfen, statt Zahlen auswendig zu lernen. Unten steht der ganze Workflow als Checkliste, die du bei jedem Projekt durchgehst: planen, recherchieren, entwerfen, lektorieren, Bilder, veröffentlichen. Konkrete Limits nennen wir bewusst nicht. Öffne die Seite des Anbieters und notiere, was dort heute steht.

## Vorbereitung: bevor ein Projekt startet

- [ ] Lege das Limit-Protokoll (oben) in einer einfachen Textdatei an, die dir gehört, damit die Notizen zwischen Tools wandern können.
- [ ] Fülle für jedes geplante Tool die Zeile von der offiziellen Seite aus, nicht aus einem Blogbeitrag.
- [ ] Prüfe jede Zeile, die älter als einen Monat ist, erneut, bevor du dich darauf verlässt.
- [ ] Schalte Training oder Verlauf ab, wo das Tool es erlaubt (siehe Datenschutz unten).
- [ ] Lege fest, welches Tool für welche Phase zuständig ist, damit das stärkste Modell für den schwierigen Schritt übrig bleibt.

## Phase 1 und 2: planen und recherchieren

- [ ] Schreibe vier Zeilen in eigenen Worten: Ziel, Zielgruppe, Format und Rahmen (Länge, Frist, Ton).
- [ ] Gib sie einem allgemeinen Assistenten und bitte um eine Gliederung plus die Fragen, die er beantwortet haben möchte. Nutze die Gewohnheiten aus dem [Prompt-Leitfaden](@guide:prompts): klares Ziel, Kontext, Format.
- [ ] Lade vertrauenswürdige Quellen in ein dokumentenbasiertes Recherche-Tool wie Googles NotebookLM. Es ist die [RAG](@guide:rag)-Idee als Produkt.
- [ ] Lass dir Zusammenfassungen, Vergleiche und Zitate **mit Fundstelle** geben und öffne die Fundstellen.
- [ ] Bevorzuge Primärquellen: offizielle Dokumentation, Studien, Mitteilungen der Unternehmen.
- [ ] Behandle jede Zahl ohne Quelle als ungeprüft und veröffentliche sie nicht. Das [NIST AI Risk Management Framework](https://www.nist.gov/itl/ai-risk-management-framework) ist eine gute Primärquelle, um über KI-Risiken nachzudenken.
- [ ] Notiere das Datum, an dem du jeden schnelllebigen Fakt geprüft hast.

## Phase 3 und 4: entwerfen und lektorieren

- [ ] Gib dem Assistenten Gliederung, Notizen und Zielgruppe und bitte um jeweils einen Abschnitt. Kurze, konkrete Anfragen verbrauchen weniger [Tokens](@guide:tokens).
- [ ] Füge eine kurze Probe deines eigenen Schreibstils ein und bitte darum, den Ton zu treffen.
- [ ] Stößt du an ein Limit, wechsle fürs nächste Kapitel das Tool oder warte auf die Zurücksetzung.
- [ ] Tausche fürs Lektorat die Rollen: Der Assistent ist Lektor, nicht Autor. Lass ihn Aussagen auflisten, die einen Beleg brauchen, Sätze über 25 Wörter finden, Fachjargon markieren und Namen, Daten und Zahlen prüfen.
- [ ] Lies den Text selbst laut und korrigiere, was holprig klingt.
- [ ] Lass eine normale Rechtschreib- und Grammatikprüfung laufen.

## Phase 5 und 6: Bilder und Veröffentlichung

- [ ] Prüfe Lizenz und Nutzungsbedingungen für die kommerzielle Verwendung generierter oder vorlagenbasierter Bilder.
- [ ] Ergänze Alternativtexte bei wichtigen Bildern.
- [ ] Erzeuge keine irreführenden Bilder echter Personen.
- [ ] Kennzeichne KI-generierte Medien, wo die Plattform es verlangt oder Leser es vernünftigerweise erwarten.
- [ ] Prüfe Fakten und Zahlen an den Quellen und stelle sicher, dass keine privaten oder vertraulichen Informationen im Text stecken.
- [ ] Klicke jeden Link an und bestätige, dass Hinweise (KI-Unterstützung, Affiliate-Links) vorhanden sind.
- [ ] Lass einen Menschen gegenlesen, möglichst nicht nur den Autor.
- [ ] Notiere nach der Veröffentlichung, was Leser gefragt oder missverstanden haben, und nimm es in die nächste Planung auf.

## Gratislimits länger strecken

- [ ] Nimm das kleinste Tool, das die Aufgabe erledigt.
- [ ] Beginne für neue Aufgaben einen frischen Chat, damit sich alter Kontext nicht auftürmt (siehe [Kontextfenster](@guide:context)).
- [ ] Bündele Fragen in einer gut gegliederten Nachricht.
- [ ] Begrenze die Ausgabe: „fünf Stichpunkte“ oder „unter 150 Wörtern“.
- [ ] Führe eine Prompt-Sammlung mit Vorlagen, die schon funktionieren.
- [ ] Plane aufwendige Aufgaben rund um die Zurücksetzung der Kontingente.

## Datenschutz

- [ ] Lies die Datenschutzeinstellungen jedes kostenlosen Tools. Gratisdienste gehen mit Daten womöglich anders um als Bezahl- oder Business-Tarife.
- [ ] Füge nie Passwörter, Kundenlisten, unveröffentlichte Zahlen oder andere vertrauliche Unterlagen in ein Tool ein, das du nicht geprüft hast. Wer personenbezogene Daten aus der EU verarbeitet, muss die DSGVO beachten.
- [ ] Die ausführliche Einstellungsrunde findest du im Leitfaden [KI sicher nutzen](@guide:safety).

## Vertiefung: was die Primärquellen sagen und wann sich Bezahlen lohnt

**Stand 2026-12-06.** Googles Hilfeseiten nennen NotebookLM inzwischen „Gemini Notebook“. Die [Seite zu den Nutzungslimits](https://support.google.com/notebooklm/answer/17670842) nennt für die kostenlose „Standard“-Stufe keine feste Zahl, sagt, dass sich das Kontingent alle 5 Stunden bis zu einem Wochenlimit erneuert, und warnt, dass sich Limits ändern können. Die [Seite zu den Tarifen](https://support.google.com/notebooklm/answer/16213268) nennt ohne Tarif 100 Notizbücher pro Nutzer und 50 Quellen pro Notizbuch. Laut [Datenkontrollen-FAQ von OpenAI](https://help.openai.com/en/articles/7730893-data-controls-faq) ist die Einstellung „Das Modell für alle verbessern“ bei persönlichen Konten standardmäßig an und lässt sich abschalten, ohne den Verlauf zu verlieren, und beschreibt die Datenweitergabe in persönlichen Workspaces von ChatGPT Free, Plus und Pro als standardmäßig aktiviert. Einen Vergleich der großen Assistenten findest du im [Vergleich ChatGPT, Claude und Gemini](@guide:compare).

**Faustregel: wann zahlen?** Zahle nur, wenn alle drei Punkte zutreffen: Dasselbe Limit bremst dich mindestens wöchentlich, die Aufgabe bringt oder spart dir Geld, und kein kostenloses Tool deckt diese Phase ab. Sonst wechselst du die Tools je nach Phase. Der Preis dafür: Das Wechseln kostet Kopierzeit, und deine Notizen müssen in einer einfachen Datei liegen, die dir gehört.

**Fallstricke**

- Dem Limit aus einem Blogbeitrag trauen; Zahlen veralten in Wochen.
- Feedback-Schaltflächen können bei manchen Diensten ändern, was fürs Training infrage kommt. Lies die Einstellungsseite, nicht nur den Namen des Schalters.
- Kunden- oder Mandantenmaterial in ein kostenloses Privatkonto kippen.
- Eine Zahl veröffentlichen, die der Assistent geliefert hat, ohne ihre Quelle zu öffnen.

**Wann dieser Rat nicht gilt:** Arbeitest du mit einem Konto deines Arbeitgebers oder deiner Schule, ersetzen dessen Bedingungen und Datenkontrollen die obigen Verbraucherregeln; frag deine Administration. Teams, die Prüfpfade oder garantierte Limits brauchen, sollten Business-Tarife prüfen.

Lade dir unten die kostenlose Workflow-Checkliste herunter (@res:free-workflow) und nutze sie für jedes Projekt.

## Das Wichtigste in Kürze

- Verkette Tools nach Phase: planen, recherchieren, entwerfen, lektorieren, Bilder, veröffentlichen.
- Führe ein Limit-Protokoll aus offiziellen Seiten und prüfe es monatlich neu.
- Sieh KI als Entwurfs- und Lektoratshilfe, nicht als Wahrheitsquelle.
- Zahle für einen belegten Engpass, nicht für jedes Tool.
- Schütze Daten und kennzeichne KI-Unterstützung, wo es angemessen ist.

## Quellen

Zuletzt geprüft: 2026-12-06.

- [Gemini Notebook (NotebookLM): Nutzungslimits](https://support.google.com/notebooklm/answer/17670842)
- [Gemini Notebook (NotebookLM): Tarife](https://support.google.com/notebooklm/answer/16213268)
- [OpenAI: Datenkontrollen in ChatGPT](https://help.openai.com/en/articles/7730893-data-controls-faq)
- [NIST AI Risk Management Framework](https://www.nist.gov/itl/ai-risk-management-framework)

## Häufige Fragen

### Welches kostenlose KI-Tool ist das beste?

Das eine beste Tool gibt es nicht. Verschiedene Assistenten sind bei verschiedenen Aufgaben stärker, und ihre Gratistarife und Modelle ändern sich oft. Probiere zwei oder drei an deinen eigenen Aufgaben aus und behalte, was zu dir passt.

### Darf ich KI-generierte Inhalte kommerziell nutzen?

Oft ja, aber es hängt von den Bedingungen des jeweiligen Tools, vom geltenden Recht und von der Plattform ab, auf der du veröffentlichst. Lies die Lizenzbedingungen und kennzeichne den KI-Einsatz, wo es verlangt wird.

### Wie vermeide ich falsche Fakten?

Frage nach Quellen, öffne sie, gleiche sie mit Primärdokumenten ab und veröffentliche nie ungeprüfte Statistiken. Modelle können überzeugend klingen, obwohl sie falsch liegen.

### Schützen kostenlose Tarife meine Daten?

Nicht unbedingt. Die Bedingungen unterscheiden sich. Prüfe die Datenschutzeinstellungen und füge keine vertraulichen Unterlagen ein.

### Was, wenn mir mitten im Projekt das Gratiskontingent ausgeht?

Sichere deine Notizen in einer einfachen Datei, wechsle für den nächsten Schritt das Tool oder warte auf die Zurücksetzung. Wer in Phasen plant, hat das schnell erledigt.
