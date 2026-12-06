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
level: Fortgeschrittene
verified: 2026-12-02
value: Eine Vorlage für ein Behauptungsprotokoll, ein Prompt, der jede prüfbare Aussage aus einem Entwurf herauszieht, und eine Entscheidungstabelle nach Risiko, wie viel KI-Entwurf welche Art von Blogartikel verträgt.
format: mistakes
opening: mistake
---

Der häufigste Fehler bei einem KI-gestützten Blogartikel ist zugleich der schnellste: Du bittest um „einen Blogartikel über X“, fügst das Ergebnis unter neuem Titel ein und veröffentlichst. Keine Stelle in diesem Ablauf prüft eine einzige Zahl, einen Namen oder einen Link. Stimmt einer davon nicht, findet ihn eine Leserin vor dir, und der Schaden trifft das Einzige, wovon ein Blog lebt: Vertrauen.

Dieser Beitrag ist entlang der Fehler aufgebaut, die bei einem **KI-Schreibworkflow für Blogs** häufig passieren, in der Reihenfolge, in der sie passieren. Jeder hat dieselben drei Teile: was passiert, warum es passiert und die Lösung. Setzt du die Lösungen zusammen, entsteht ein Ablauf in fünf Schritten (Briefing, Gliederung, Entwurf, Prüfung, Überarbeitung und Veröffentlichung), in dem die KI entwirft und du jede Behauptung verantwortest. Das ist langsamer als ein Knopfdruck und schneller, als alles allein zu schreiben.

Ein Sprachmodell ist gut bei Struktur, Formulierung und Tempo. Schwächer ist es bei der Frage, was wahr ist, was aktuell ist und was du selbst erlebt hast. Es kann Falsches selbstsicher behaupten, eine Fehlerart namens Halluzination, die wir im Beitrag zu [KI-Halluzinationen](@guide:hallucination) erklären. Jeder Fehler unten ist eine Spielart davon, das zu vergessen.

## Fehler vor dem Entwurf

### Fehler 1: Mit dem Prompt anfangen statt mit einem Briefing

**Was passiert:** Der Entwurf ist allgemein. Er hätte für jeden Leser geschrieben sein können und hilft deshalb keinem.

**Warum:** Das Modell füllt jede Lücke mit der durchschnittlichsten Wahl. Ohne Leser, Ziel und Umfang entsteht ein Durchschnittstext.

**Lösung:** Nimm dir fünf Minuten für ein Briefing und füge es in jede Anfrage ein. Es beantwortet fünf Fragen: Wer liest, und was weiß diese Person schon? Was soll sie danach können? Welche Suchphrase ist der Kern? Was weißt du oder hast du getan, was andere nicht haben? Was gehört nicht in den Text? Wie du Kontext in eine Anfrage packst, zeigt [Bessere Prompts schreiben](@guide:prompts). Auch die [Prompt-Anleitung von OpenAI](https://developers.openai.com/api/docs/guides/prompt-engineering) betont klare Anweisungen.

### Fehler 2: Das Modell die Fakten liefern lassen

**Was passiert:** Statistiken, Zitate und „Studien zeigen“-Sätze stehen im Entwurf, ohne dass jemand ihre Herkunft nennen könnte.

**Warum:** Das Modell erzeugt plausiblen Text, es ruft keinen abgelegten Text ab. Eine Zahl, die richtig klingt, ist für das Modell genauso leicht zu erzeugen wie eine richtige.

**Lösung:** Sammle zuerst drei bis fünf verlässliche Quellen: offizielle Dokumentation, Normungsstellen, Forschungsarbeiten, deine eigenen Notizen. Füge kurze Auszüge ein und sage dem Assistenten, dass er für Tatsachenbehauptungen nur dieses Material nutzen darf. Dieser eine Schritt bringt für die Genauigkeit mehr als alles, was du danach tust. Das Prinzip, mit ausgewähltem Material zu arbeiten, steckt auch hinter [RAG](@guide:rag).

### Fehler 3: Die erste Gliederung annehmen

**Was passiert:** Abschnitte wiederholen einander, und der beste Punkt steht erst unter der fünften Überschrift.

**Lösung:** Bitte um eine Gliederung mit einem Zweck pro Überschrift in einer Zeile und bearbeite sie selbst. Streiche Doppelungen, ergänze den Abschnitt, den deine Leser brauchen, und rücke den stärksten Punkt nach oben.

## Fehler beim Entwerfen

### Fehler 4: Den ganzen Artikel in einer Anfrage verlangen

**Was passiert:** Du bekommst 1.500 Wörter, die fertig aussehen und schwer zu prüfen sind. Fehler verstecken sich in der Menge.

**Warum:** Lange Ausgaben geben dir weniger Kontrolle, und in sehr langen Chats können frühe Angaben aus dem Blick geraten, wie das [Kontextfenster](@guide:context) erklärt.

**Lösung:** Entwirf pro Anfrage einen Abschnitt und gib Briefing, Gliederung und nur die Quellenauszüge mit, die dieser Abschnitt braucht. Eine wiederverwendbare Form:

```text
Entwirf nur anhand der Quellenauszüge unten den Abschnitt "[Überschrift]" für [Leserschaft].
Ton: [Ton]. Länge: etwa [N] Wörter.
Markiere jede Aussage, die die Auszüge nicht stützen, mit [PRÜFEN].
Erfinde keine Zahlen, Zitate oder Links.
Quellen: [einfügen]
```

Die Markierung `[PRÜFEN]` macht die Lücken des Modells zu deiner Aufgabenliste.

### Fehler 5: Jeden Abschnitt nach einer anderen Autorin klingen lassen

**Was passiert:** Abschnitt drei ist plaudernd, Abschnitt vier liest sich wie ein Handbuch.

**Lösung:** Lege im Briefing eine kurze Stilnotiz ab (zwei oder drei Eigenschaften und ein Beispielabsatz von dir) und lies den zusammengesetzten Artikel einmal am Stück laut.

## Fehler bei der Prüfung

### Fehler 6: „Klingt richtig“ mit „ist richtig“ verwechseln

**Was passiert:** Ein falsches Datum, ein falsch geschriebener Name oder ein erfundenes Zitat geht online.

**Warum:** Flüssiger Text wirkt autoritativ. Unser Kopf überfliegt den Ton, nicht die Belege.

**Lösung:** Geh den Entwurf mit einem Textmarker durch. Zahlen und Daten müssen in einer Quelle stehen oder entfallen. Bei Namen und Titeln prüfst du Schreibweise und Funktion. Zitate bleiben nur, wenn du sie zurückverfolgen kannst. Produktfunktionen und Preise ändern sich, öffne die aktuelle offizielle Seite oder schreibe „aktuellen Preis auf der Preisseite prüfen“. Bei Gesundheit, Recht, Geld und Sicherheit ist besondere Sorgfalt nötig, manchmal eine Fachprüfung.

### Fehler 7: Links veröffentlichen, die du nie geöffnet hast

**Was passiert:** Ein Beleg wirkt echt, mit glaubhaftem Quellennamen und echt aussehender Adresse, doch die Seite gibt es nicht oder sie sagt etwas anderes.

**Lösung:** Öffne jeden Link und prüfe, ob er den Satz stützt, an dem er hängt. Im nächsten Abschnitt bekommst du ein Protokoll und einen Befehl, der das beschleunigt.

### Fehler 8: Den Teil weglassen, den nur du schreiben kannst

**Was passiert:** Der Text ist korrekt und vergessen, derselbe Artikel wie der erste Suchtreffer.

**Lösung:** Ergänze pro Hauptabschnitt mindestens ein echtes Beispiel: den Fehler, den du gemacht hast, das Foto, das du aufgenommen hast, das Ergebnis, das du selbst gemessen hast, die Meinung, die du vertrittst, samt Begründung. Erfinde nie Erlebnisse, die es nicht gab.

## Fehler beim Veröffentlichen

### Fehler 9: Ignorieren, was Google und das Recht tatsächlich sagen

**Was passiert:** Zwei entgegengesetzte Irrtümer. Die einen verschweigen KI-Nutzung aus Angst, die anderen veröffentlichen Dutzende dünne Seiten, weil das Tool es leicht macht.

**Warum:** Beide lesen die Quelle nicht. Googles Hinweise sagen, dass generative KI nützlich sein kann, etwa bei der Recherche zu einem Thema, dass aber viele Seiten ohne Mehrwert für Nutzer gegen die Spam-Richtlinie zu massenhaft erzeugten Inhalten (Scaled Content Abuse) verstoßen können und dass Inhalte danach beurteilt werden, ob sie hilfreich und verlässlich sind. Den genauen Wortlaut findest du in den Hinweisen zu [generativer KI](https://developers.google.com/search/docs/fundamentals/using-gen-ai-content) und zu [hilfreichen, auf Menschen ausgerichteten Inhalten](https://developers.google.com/search/docs/fundamentals/creating-helpful-content).

**Lösung:** Veröffentliche weniger Seiten mit echtem Wert. Ergänze eine kurze, klare Notiz zur KI-Nutzung, wenn Leser sich das vernünftigerweise fragen würden, und erfinde keine Autorenprofile oder Qualifikationen. Zum Urheberrecht: Das US Copyright Office hat erklärt, dass für Urheberrecht menschliche Urheberschaft nötig ist und Prompts allein Nutzer im Allgemeinen nicht zu Urhebern der KI-Ausgabe machen, während menschliche schöpferische Anordnung oder Änderung der Ausgabe geschützt sein kann. Für Deutschland und die EU gelten eigene Regeln, im Zweifel brauchst du rechtlichen Rat. Die Sicht der US-Behörde steht auf der [KI-Seite des Copyright Office](https://www.copyright.gov/ai/).

### Fehler 10: Vertrauliches in ein ungeprüftes Tool einfügen

**Was passiert:** Kundendaten oder unveröffentlichte Pläne landen in einem Dienst, dessen Datenrichtlinie du nie gelesen hast.

**Lösung:** Entferne sensible Angaben oder verzichte darauf und lies die Grundlagen in [KI sicher nutzen](@guide:safety). Du brauchst auch kein bezahltes Tool-Paket: [Kostenlose KI-Tools im Workflow](@guide:free-workflow) zeigt, wie sich kostenlose Angebote kombinieren lassen.

## Vertiefung: Behauptungsprotokoll, Link-Check und Aufgabenverteilung

Die Fehler 6 und 7 halten sich, weil die Prüfung im Kopf bleibt. Schreibst du sie auf, wird sie wiederholbar.

### Das Behauptungsprotokoll

Kopiere dies in eine Notiz und fülle pro prüfbarer Aussage eine Zeile:

```text
Nr | Behauptung (wörtlich)          | Art   | Von dir geöffnete Quelle | Zitat/Zahl in der Quelle | Status
1  | [z. B. "Kaltkompost braucht…"] | Zahl  | [URL]                    | [Zeile einfügen]         | ok / ändern / streichen
```

Eine Behauptung ohne geöffnete Quelle wird gestrichen oder als eigene Erfahrung umgeschrieben. „Status ok“ heißt, dass du die Zahl in der Quelle gesehen hast, nicht dass die KI sie dort verortet hat.

### Ein schneller Link-Check

Speichere den Entwurf als `entwurf.md` und führe dies im Terminal aus. Es gibt für jeden Link den HTTP-Status aus:

```bash
grep -oE 'https?://[^ )>"]+' entwurf.md | sort -u | while read u; do
  printf '%s %s\n' "$(curl -s -o /dev/null -L -m 15 -w '%{http_code}' "$u")" "$u"
done
```

Ein 200 beweist nur, dass die Seite existiert. Öffnen musst du sie trotzdem. Ein 404 oder ein Fehlercode heißt meist, dass der Link erfunden ist oder umgezogen.

### Was du abgibst und was nie

| Schritt | An die KI abgeben? | Bedingung |
| --- | --- | --- |
| Gliederungsvarianten, Titelvorschläge | Ja | Du wählst und bearbeitest |
| Erster Entwurf eines Abschnitts | Ja | Nur aus Quellenauszügen, die du geliefert hast |
| Statistiken, Zitate, rechtliche oder medizinische Aussagen | Nein | Erst die Quelle, dann das Schreiben |
| Beispiele und Meinungen | Nein | Sie müssen deine sein |
| Letzte Lektüre | Nein | Den Veröffentlichen-Knopf drückst du |

Zwei weitere Fehlerbilder: **selbstsichere Veraltung**, bei der Funktionen und Preise so beschrieben werden, wie sie zur Trainingszeit des Modells waren, und **Konsens-Watte**, die richtig ist, aber jedem anderen Artikel gleicht.

### Wann dieser Rat nicht gilt

Für private Notizen, interne Entwürfe oder einen kurzen Social-Media-Beitrag ist das ganze Protokoll übertrieben. Prüfe Namen und Zahlen und mach weiter. Bei medizinischer, rechtlicher oder finanzieller Beratung ersetzt kein Ablauf die Prüfung durch eine qualifizierte Person.

## Baue deine eigene Pipeline

Du willst eine fertige Struktur? Lade die kostenlose [Workflow-Vorlage](@res:free-workflow) herunter und ordne deine fünf Schritte den Tools zu, die du schon nutzt, mit einer Spalte dafür, wer was prüft.

## Das Wichtigste in Kürze

- Nutze KI für Struktur und Tempo, und behalte Fakten, Erfahrung und Urteil bei dir.
- Schreibe zuerst ein Briefing und gib dem Modell Quellenauszüge, mit der Regel, keine Zahlen, Zitate oder Links zu erfinden.
- Entwirf abschnittsweise, damit du jeden Teil prüfen kannst.
- Prüfe jede Behauptung und öffne jeden Link vor der Veröffentlichung.
- Ergänze echte Beispiele, die nur du liefern kannst, und sei ehrlich zur KI-Nutzung.

## Häufige Fragen

### Darf ich Blogartikel mit KI schreiben und trotzdem bei Google ranken?

Google sagt, dass generative KI nützlich sein kann, Inhalte aber danach beurteilt werden, ob sie hilfreich und verlässlich sind, und dass die Massenproduktion von Seiten ohne Mehrwert gegen die Spam-Richtlinie zu Scaled Content Abuse verstoßen kann. Eigener Mehrwert und Richtigkeit zählen mehr als das Tool.

### Sollte ich Lesern sagen, dass ich KI genutzt habe?

Google rät zu Transparenz, wenn Leser sich vernünftigerweise fragen würden, wie ein Inhalt entstanden ist, und manche Plattformen verlangen sie für bestimmte Inhalte. Ein kurzer, klarer Hinweis ist eine gute Gewohnheit, wenn KI den Text wesentlich geprägt hat.

### Wie verhindere ich, dass die KI im Entwurf Fakten erfindet?

Gib ihr Quellenauszüge, sage ihr, dass sie nur dieses Material nutzen soll, und lass sie nicht belegte Aussagen markieren. Prüfe danach Namen, Zahlen, Zitate und Links selbst.

### Wem gehört ein mit KI entworfener Artikel?

Das hängt vom Land ab und davon, wie viel menschliche schöpferische Arbeit eingeflossen ist. Das US Copyright Office verlangt menschliche Urheberschaft. Bei allem, was etwas wert ist, hole dir amtliche Hinweise oder anwaltlichen Rat für dein Land.

### Wie lange sollte der Bearbeitungsschritt dauern?

Ein festes Verhältnis gibt es nicht. Bei sachlichen Themen solltest du damit rechnen, dass Prüfung und persönliche Ergänzungen einen großen Teil deiner Zeit ausmachen, und sie nicht überspringen, um Minuten zu sparen.
