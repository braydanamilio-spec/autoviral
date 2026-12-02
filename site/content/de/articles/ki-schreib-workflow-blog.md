---
id: ai-content-writing-workflow
title: KI-Schreibworkflow für Blogs: Entwurf mit Verantwortung
description: Ein KI-Schreibworkflow für Blogartikel: Die KI entwirft, du prüfst jede Aussage. Mit Schritten, Prompts und Checkliste für Qualität und Vertrauen.
date: 2026-12-28
publish_at: 2026-12-28T09:00
order: 127
category: workflows
tags: Schreibworkflow|Blog|Faktencheck
tagkeys: writing-workflow|blog|fact-checking
flow: Thema und Leser klären>Recherche sammeln>KI entwirft>Mensch prüft jede Aussage>Veröffentlichen und pflegen
glance: Rollenverteilung=KI entwirft, Mensch verantwortet|Pflicht=Jede Behauptung belegen|Risiko=Massenhafte Texte ohne Mehrwert
anchors: KI-Schreibworkflow|Schreibworkflow mit KI|Blog mit KI schreiben|Blogartikel mit KI|Content-Workflow mit KI
sources: Using generative AI content (Google Search Central)|https://developers.google.com/search/docs/fundamentals/using-gen-ai-content;;Prompt engineering overview (Anthropic)|https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/overview;;Prompt engineering (OpenAI)|https://developers.openai.com/api/docs/guides/prompt-engineering;;Building effective agents (Anthropic)|https://www.anthropic.com/engineering/building-effective-agents
related: prompts, hallucination, free-workflow, safety
level: Fortgeschrittene Einsteiger
verified: 2026-12-02
value: A claim-ledger template plus a prompt that extracts every checkable claim from a draft, and a risk-based decision table for how much AI drafting each type of blog post can take.
---

Mara schreibt seit zwei Jahren einen Blog über nachhaltiges Wohnen. Neulich hat ihr ein Assistent in zehn Minuten einen Artikel geliefert, der glatt und überzeugend klang. Beim Gegenlesen stolperte sie über eine Studie, die sie nicht kannte. Nach zwanzig Minuten Suche war klar: Es gab sie nicht. Seitdem arbeitet Mara anders. Die KI entwirft, aber **sie** besitzt jede Behauptung im fertigen Text.

Genau darum geht es in diesem **KI-Schreibworkflow für Blogs**: ein Ablauf, der Zeit spart und trotzdem dafür sorgt, dass dein Text stimmt, nach dir klingt und deinen Leserinnen und Lesern wirklich nützt. Du bekommst Schritte, Beispiel-Prompts und eine Checkliste, die du sofort einsetzen kannst.

## Warum ein fester Ablauf wichtig ist

Sprachmodelle sagen wahrscheinlich passende Wortfolgen voraus. Sie schlagen Fakten nicht nach wie eine Bibliothekarin. Google schreibt in seiner [Dokumentation zu KI-generierten Inhalten](https://developers.google.com/search/docs/fundamentals/using-gen-ai-content) deshalb, es sei wichtig, KI-Inhalte vor der Veröffentlichung manuell auf Richtigkeit zu prüfen. Dieselbe Seite warnt davor, mit KI viele Seiten ohne Mehrwert für Nutzer zu erzeugen. Das kann gegen die Spam-Richtlinien zu massenhaft erzeugten Inhalten verstoßen.

Dazu kommt ein praktischer Grund: Ohne Ablauf wiederholst du bei jedem Artikel dieselben Fehler. Mit einem Ablauf wird aus „mal sehen, was die KI macht“ ein Prozess, den du verbessern kannst.

## Die Rollenverteilung: Wer macht was?

| Aufgabe | KI | Du |
| --- | --- | --- |
| Thema und Zielgruppe festlegen | Vorschläge, Rückfragen | Entscheidung |
| Quellen finden und lesen | Hilfe beim Zusammenfassen | Auswahl und Prüfung |
| Gliederung | Entwurf | Anpassung |
| Rohtext | Entwurf | Umschreiben in deiner Stimme |
| Fakten, Zahlen, Zitate | Nur Hinweise | Prüfung an der Quelle |
| Veröffentlichung | Keine | Verantwortung |

Die einfache Regel dahinter: Alles, was nach außen geht, hast du gelesen, verstanden und verantwortet.

## Schritt 1: Thema, Leser und Ziel festlegen

Beginne ohne KI mit drei Sätzen auf Papier: Für wen schreibe ich? Was soll die Leserin nach dem Lesen können oder wissen? Welche eigene Erfahrung oder Perspektive bringe ich ein?

Erst dann holst du den Assistenten dazu, zum Beispiel mit diesem Prompt:

> Ich schreibe für einen Blog über nachhaltiges Wohnen. Zielgruppe: Mieterinnen ohne Vorkenntnisse. Thema: Stromverbrauch im Haushalt senken. Stelle mir fünf Rückfragen, die ich beantworten sollte, bevor ich einen Artikel plane.

Mehr zur Technik hinter solchen Eingaben findest du in der Anleitung [Bessere Prompts schreiben](@guide:prompts).

## Schritt 2: Recherche selbst sammeln

Hier liegt der größte Unterschied zwischen soliden und fragwürdigen KI-Texten. Du sammelst die Quellen, nicht das Modell. Lege eine Liste mit Links zu offiziellen Seiten, Studien und Herstellerangaben an. Kopiere die wichtigsten Passagen in ein Dokument.

Dann gibst du dem Modell dieses Material und bittest es, nur darauf aufzubauen:

> Fasse die folgenden Quellen in Stichpunkten zusammen. Nutze nur Informationen aus dem Text unten. Wenn etwas fehlt, schreibe „nicht in den Quellen“. Nenne zu jedem Punkt, aus welcher Quelle er stammt.

Dieses Vorgehen entspricht dem Grundgedanken von [RAG](@guide:rag): Das Modell antwortet auf Basis von Material, das du ausgewählt hast, statt aus dem Gedächtnis. Ganz ausschließen lassen sich Fehler dadurch nicht, aber du kannst sie leichter finden.

## Schritt 3: Gliederung entwerfen und anpassen

Bitte um eine Gliederung mit Überschriften, die zu den Fragen deiner Leser passen. Dann streichst, ergänzt und sortierst du. Wichtig sind dabei:

- Ein Hauptstichwort, das du in Titel, erstem Absatz und einer Überschrift natürlich einbaust.
- Überschriften, die echte Fragen beantworten.
- Platz für deine eigenen Beispiele, Fotos oder Zahlen aus eigener Erfahrung.

Wenn du deinen Prompt später wiederverwenden willst, speichere die gute Gliederungsanfrage als Vorlage.

## Schritt 4: Rohtext erzeugen und in deine Stimme bringen

Jetzt lässt du abschnittsweise schreiben, nicht den ganzen Artikel auf einmal. Kürzere Aufträge sind leichter zu prüfen und zu korrigieren. Gib dem Modell Stilvorgaben mit: Du-Form, kurze Sätze, keine Floskeln, ein konkretes Beispiel pro Abschnitt.

Danach folgt die eigentliche Arbeit:

1. Lies jeden Absatz laut.
2. Streiche, was nicht nach dir klingt.
3. Ersetze allgemeine Beispiele durch eigene.
4. Entferne Wiederholungen und Füllsätze.
5. Prüfe, ob jeder Abschnitt wirklich die Frage seiner Überschrift beantwortet.

Viele Anleitungen der Anbieter, darunter [OpenAI](https://developers.openai.com/api/docs/guides/prompt-engineering) und [Anthropic](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices), empfehlen Beispiele im Prompt, damit das Modell den gewünschten Stil erkennt. Zeig ihm also einen Absatz, den du selbst geschrieben hast.

## Schritt 5: Jede Aussage prüfen

Das ist der Kern des Workflows. Gehe den Text mit einem Markierstift durch und markiere:

- Zahlen, Prozente, Daten
- Namen von Personen, Studien, Produkten
- Zitate
- Rechtliche, medizinische oder finanzielle Aussagen
- Alles, was du selbst nicht sicher weißt

Für jede markierte Stelle gilt: Finde sie in einer verlässlichen Quelle oder lösche sie. Ein Fehler wie Maras erfundene Studie fällt nur auf, wenn du die Quelle wirklich öffnest. Warum solche Fehler entstehen und wie du sie erkennst, erklärt der Beitrag zu [KI-Halluzinationen](@guide:hallucination).

Praktisch hilft es, bei Aussagen ohne Beleg lieber vorsichtig zu formulieren („je nach Anbieter unterschiedlich, prüfe die aktuelle Preisseite“) als eine Zahl zu behaupten, die du nicht belegen kannst.

## Schritt 6: Metadaten, Links und Bilder

Auch die Teile um den Text herum sollten stimmen. Google weist darauf hin, dass Titel, Meta-Beschreibungen, strukturierte Daten und Bild-Alternativtexte in den Suchergebnissen auftauchen können und deshalb ebenfalls geprüft gehören. Kontrolliere deshalb:

- Titel und Beschreibung halten, was der Artikel verspricht.
- Interne und externe Links funktionieren und führen zu seriösen Seiten.
- Bilder: Rechte geklärt, Alternativtexte sinnvoll.
- Hinweis, wie der Text entstanden ist, wenn dir Transparenz wichtig ist. Bei automatisch erzeugten Inhalten rät Google, zu erwägen, Leserinnen und Leser darüber zu informieren, wie die Inhalte entstanden sind.

## Schritt 7: Veröffentlichen und pflegen

Nach dem Upload ist der Text nicht fertig. Notiere dir das Datum der letzten Prüfung und plane eine Überarbeitung, wenn sich etwas ändern kann, etwa bei Produkten, Preisen oder Regeln. Veraltete Angaben schaden deinem Ruf mehr als ein seltener Artikel.

## Vertiefung: Behauptungsprotokoll und Risikostufen

**Wie viel KI verträgt welcher Text?** Die Antwort hängt vom Schaden ab, den ein Fehler anrichten kann:

| Textart | KI-Anteil | Prüfaufwand |
| --- | --- | --- |
| Lifestyle, Meinung, Erfahrungsbericht | Gliederung, Formulierungshilfe | Gering, die Substanz kommt von dir |
| Anleitung mit Zahlen, Produkten, Preisen | Gerüst und Rohtext aus deinem Material | Hoch: jede Angabe an der Quelle |
| Gesundheit, Recht, Finanzen | Höchstens Gliederung und Sprachpolitur | Sehr hoch, Fachleute einbeziehen |

**Prompt, der prüfbare Behauptungen sichtbar macht.** Nach dem Rohtext lässt du die KI nicht „prüfen“, sondern nur auflisten, was du prüfen musst (Platzhalter in eckigen Klammern):

```
Lies den Text in <entwurf>. Liste jede prüfbare Behauptung auf:
Zahlen, Daten, Namen, Zitate, Studien, Produktfunktionen, Rechtsaussagen.
Format als Tabelle: Nr | Behauptung (wörtlich) | Art | Stand die Quelle im Material? (ja/nein)
Bewerte nichts als wahr. Erfinde keine Quellen.
<entwurf>
[Text einfügen]
</entwurf>
```

Die Tabelle übernimmst du als Protokoll und ergänzt zwei Spalten, die nur du füllen kannst:

| Nr | Behauptung | Quelle (URL) | Geöffnet am | Ergebnis |
| --- | --- | --- | --- | --- |
| 1 | [wörtlich aus dem Text] | [Link] | [Datum] | belegt / geändert / gestrichen |

Mit diesem Protokoll siehst du später, was geprüft wurde, und kannst bei Änderungen gezielt nachprüfen. Ein Modell, das die Liste erstellt, übersieht auch einmal eine Behauptung, deshalb liest du den Text trotzdem selbst mit dem Stift durch.

**Typische Fehler aus der Praxis:**

- Du lässt die KI Quellen „ergänzen“. Das ist die häufigste Ursache erfundener Studien und Links.
- Du prüfst nur die auffälligen Zahlen, nicht die beiläufigen Aussagen wie „laut Experten“.
- Du aktualisierst eine Zahl im Text, aber nicht in Titel und Beschreibung.
- Du veröffentlichst viele ähnliche Texte in kurzer Zeit. Google nennt das Erzeugen vieler Seiten ohne Mehrwert als mögliches Spam-Problem.

**Wann das nicht passt:** Für eine private Notiz oder einen schnellen internen Entwurf ist das Protokoll übertrieben. Und wenn dein Text fast nur aus eigener Erfahrung besteht, brauchst du es höchstens für die wenigen Fakten darin. Dieser Ablauf ersetzt auch keine Lektorin oder juristische Prüfung bei heiklen Themen.

## Deine Checkliste vor dem Klick auf „Veröffentlichen“

- [ ] Ziel und Leser sind klar benannt
- [ ] Quellen habe ich selbst ausgewählt und geöffnet
- [ ] Jede Zahl, jedes Zitat, jeder Name ist belegt oder gestrichen
- [ ] Der Text klingt nach mir und enthält eigene Erfahrung
- [ ] Titel, Beschreibung, Links und Bilder sind geprüft
- [ ] Keine vertraulichen Daten im Prompt oder im Text
- [ ] Datum der Prüfung notiert

Zum Thema Daten im Prompt lohnt ein Blick auf [KI sicher nutzen](@guide:safety). Wenn du den Ablauf mit kostenlosen Werkzeugen verbinden willst, hilft der Beitrag [Kostenlose KI-Tools im Workflow](@guide:free-workflow).

Möchtest du den Ablauf direkt ausprobieren? Hol dir die kostenlose [Workflow-Vorlage](@res:free-workflow) und mache aus diesen sieben Schritten dein eigenes Schreibsystem. Wer mehr über unsere Arbeitsweise lesen will, findet sie auf der Seite [Über uns](@page:about).

## Das Wichtigste auf einen Blick

- Die KI darf entwerfen, die Verantwortung für jede Behauptung bleibt bei dir.
- Sammle Quellen selbst und gib sie dem Modell als Grundlage.
- Prüfe Zahlen, Namen, Zitate und Fachaussagen an der Originalquelle.
- Massenhaft erzeugte Texte ohne Mehrwert sind laut Google ein Risiko für die Sichtbarkeit.
- Pflege veröffentlichte Artikel und notiere, wann du sie zuletzt geprüft hast.

## FAQ

### Darf ich Blogartikel mit KI schreiben?

Ja. Laut [Googles Hinweisen](https://developers.google.com/search/docs/fundamentals/using-gen-ai-content) kann KI bei Recherche und Struktur hilfreich sein kann, solange die Inhalte die Qualitätsanforderungen und Spam-Richtlinien erfüllen. Entscheidend sind Richtigkeit, Nutzen für Leser und deine Prüfung.

### Muss ich kennzeichnen, dass ein Text mit KI entstanden ist?

Eine allgemeine Pflicht für Blogtexte kann ich dir hier nicht bestätigen, und Regeln unterscheiden sich je nach Land und Plattform. Google rät bei automatisch erzeugten Inhalten dazu, Transparenz darüber zu erwägen, wie sie entstanden sind. Prüfe zusätzlich die Vorgaben deiner Plattform und gegebenenfalls rechtlichen Rat.

### Wie verhindere ich erfundene Fakten in KI-Texten?

Gib eigene Quellen vor, fordere Quellenangaben, markiere alle Zahlen und Namen und prüfe sie an der Originalseite. Streiche, was du nicht belegen kannst.

### Wie bekomme ich meinen eigenen Schreibstil in KI-Entwürfe?

Zeige dem Modell Beispiele aus deinen Texten, gib Stilregeln vor und schreibe den Entwurf anschließend um. Eigene Erlebnisse und konkrete Details machen den Unterschied.

### Lohnt sich ein KI-Workflow für kleine Blogs?

Meist ja, weil er Zeit bei Gliederung und Rohtext spart. Der Gewinn hängt davon ab, wie diszipliniert du prüfst. Ohne Faktencheck kostet dich ein Fehler mehr Vertrauen, als der Workflow Zeit gespart hat.
