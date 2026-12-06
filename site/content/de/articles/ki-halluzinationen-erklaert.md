---
id: hallucination
title: KI-Halluzinationen: 7 typische Fehler und ihre Korrektur
description: Was KI-Halluzinationen sind, warum sie entstehen, wo das Risiko am größten ist und welche Gewohnheiten erfundene Antworten aufspüren und verringern.
date: 2026-11-27
order: 10
resource: hallucination
related: rag, prompts, tokens
value: Eine Entscheidungstabelle nach Risiko, ein Skript zur Zitatprüfung und ein Test mit 10 Fragen machen aus den Halluzinations-Tipps eine Routine, die du heute noch einführen kannst.
verified: 2026-12-02
format: mistakes
opening: generic-you-situation
sources: Survey of Hallucination in Natural Language Generation (Ji et al.)|https://arxiv.org/abs/2202.03629;;Calibrated Language Models Must Hallucinate (Kalai and Vempala)|https://arxiv.org/abs/2311.14648;;Reduce hallucinations (Anthropic docs)|https://platform.claude.com/docs/en/test-and-evaluate/strengthen-guardrails/reduce-hallucinations;;OWASP Top 10 for LLM Applications|https://genai.owasp.org/llm-top-10/;;NIST AI Risk Management Framework|https://www.nist.gov/itl/ai-risk-management-framework
---

Du bittest einen KI-Assistenten um eine Quelle, und er liefert dir eine ordentliche Literaturangabe mit Autoren, Fachzeitschrift und Jahr. Du suchst danach, und die Studie existiert nicht. Das ist eine **Halluzination**: eine Ausgabe, die flüssig und selbstsicher klingt, aber falsch, unbelegt oder erfunden ist. Die Forschung beschäftigt sich seit Jahren damit, etwa in der [Übersichtsarbeit zu Halluzinationen in der Textgenerierung](https://arxiv.org/abs/2202.03629). Das Modell will dich nicht täuschen; es hat einen Text erzeugt, der richtig aussah.

Halluzinationen folgen Mustern, und die Fehler im Umgang damit ebenfalls. Hier sind sieben Fehler, die Menschen immer wieder machen. Zu jedem steht, was passiert, warum es passiert und wie du es behebst.

## Fehler über das, was richtig aussieht (1 bis 3)

### Fehler 1: Flüssig mit wahr verwechseln

**Was passiert:** Ein glatter, selbstsicherer Absatz wandert ungeprüft in einen Bericht.

**Warum:** Ein Sprachmodell wird darauf trainiert, plausiblen Anschlusstext vorherzusagen. Seine Kernaufgabe ist, **plausiblen** Text zu erzeugen, nicht **wahren** Text zu prüfen, und es nutzt denselben selbstsicheren Ton für Fakten, die es gut kennt, und für solche, an die es sich nur halb erinnert. Wissen ist außerdem komprimiert und nicht als saubere Datenbank abgelegt, sodass seltene Details verschwommen sein oder fehlen können. Dazu kommt ein Wissensstichtag.

**Korrektur:** Behandle jede Ausgabe als Entwurf, der geprüft werden muss. Beginne mit den Aussagen, die sich am leichtesten erfinden lassen: Namen, Zahlen, Daten, Zitate und Links.

### Fehler 2: Zitaten trauen, weil sie wie Zitate aussehen

**Was passiert:** Du behältst eine Quellenangabe, weil sie einen plausiblen Autor, eine Zeitschrift und ein DOI-ähnliches Format hat.

**Warum:** Das *Format* einer Quellenangabe lässt sich leicht nachahmen, ohne dass eine echte Arbeit dahintersteht. Fehlt dem Modell die Information, füllt es die Lücke mit etwas, das zum Muster einer Antwort passt.

**Korrektur:** Suche Titel und Autor in einer Bibliothek, einer Datenbank oder auf der Seite des Verlags. Findest du nichts, geh davon aus, dass es die Quelle nicht gibt. Öffne jeden Link und lies die Stelle, die die Aussage stützen soll.

### Fehler 3: Suggestivfragen stellen

**Was passiert:** Du fragst „Was stand im Bericht von X aus dem Jahr 2019 zu Y?“ und bekommst eine detaillierte Zusammenfassung eines Berichts, den es nie gab.

**Warum:** Die Frage setzt den Bericht voraus, also baut das Modell auf der Annahme auf, statt sie zu hinterfragen.

**Korrektur:** Frage neutral („Gibt es einen Bericht von X aus 2019 zu Y?“) und erlaube eine Absage: „Wenn du dir nicht sicher bist, sag es. Erfinde keine Quellen.“

## Fehler bei Nachfragen und Quellen (4 und 5)

### Fehler 4: Sich auf „Bist du sicher?“ verlassen

**Was passiert:** Du widersprichst, das Modell entschuldigt sich und ändert eine richtige Antwort oder verteidigt eine falsche.

**Warum:** Eine zweite Antwort ist eine neue Erzeugung plausiblen Textes, keine Prüfung der ersten.

**Korrektur:** Frage nach der Grundlage: „Zitiere den Satz im Text, der das belegt.“ Oder stelle die Frage anders noch einmal. Ändert sich die Antwort zwischen den Versuchen, gilt sie als unsicher. Noch besser ist der Abgleich mit einer unabhängigen Quelle.

### Fehler 5: Dem Modell den Quelltext nicht mitgeben

**Was passiert:** Du fragst aus dem Gedächtnis nach einem Dokument und erhältst eine selbstsichere Zusammenfassung, die etwas sagt, das im Dokument nicht steht.

**Warum:** Ohne Material, auf dem es stehen kann, greift das Modell auf allgemeine Muster zurück.

**Korrektur:** Gib den Text mit und weise das Modell an, nur daraus zu antworten:

```
Antworte nur mit dem Text zwischen den <document>-Tags.
Steht die Antwort nicht im Text, schreibe „Im Dokument nicht gefunden.“
Zitiere den Satz, den du verwendet hast.

<document>
...Text hier einfügen...
</document>
```

Ist die Quelle zu groß zum Einfügen, holt [Retrieval-Augmented Generation](@guide:rag) passende Abschnitte automatisch. Beim Einfügen langer Texte denke an die Grenze des [Kontextfensters](@guide:context) und daran, dass lange Eingaben ungleichmäßig genutzt werden können. Auch eine schwammige Anfrage lädt zu Füllmaterial ein; grenze die Aufgabe ein, wie in [bessere Prompts schreiben](@guide:prompts) beschrieben.

## Fehler beim Maß der Prüfung (6 und 7)

### Fehler 6: Glauben, Websuche mache es sicher

**Was passiert:** Der Assistent zeigt Quellen an, und du hörst auf zu prüfen.

**Warum:** Ein Assistent mit Suche kann eine Seite falsch lesen, zu stark zusammenfassen oder eine Quelle nennen, die die Aussage nicht stützt.

**Korrektur:** Öffne die Quellen und lies die relevante Stelle. Bevorzuge Antworten, die ihre Quellen zeigen, und richte deinen Aufwand nach dem Einsatz:

| Situation | Mindestroutine | Preis dafür |
| --- | --- | --- |
| Ideen sammeln, eigenen Text umformulieren | Überfliegen | Schnell, wenig Schutz |
| Fakten für eine interne Notiz | Jede Quelle öffnen, Zahlen stichprobenartig prüfen | Minuten pro Seite |
| Antworten zu einem langen Dokument | Prompt mit Zitat zuerst plus Textabgleich (unten) | Längere Prompts, mehr [Tokens](@guide:tokens) |
| Veröffentlicht, rechtlich, medizinisch, finanziell | Primärquelle plus qualifizierter Mensch | Am langsamsten, die einzige sichere Option |

### Fehler 7: Nur die erste Aussage prüfen

**Was passiert:** Der erste Satz stimmt, also gehen die nächsten zehn ungeprüft durch.

**Warum:** In langen, mehrstufigen Antworten setzen sich kleine frühe Fehler fort, und gerade Zahlen, Statistiken und entlegene Details sind der Ort, an dem plausible, aber falsche Werte sitzen.

**Korrektur:** Gehe nach einem einfachen Muster vor. Markiere jede prüfbare Aussage und setze sie auf **geprüft**, **ungeprüft** oder **gestrichen**. Verifiziere sie an einer Primärquelle, ersetze Unbelegbares durch eine Einschränkung oder lösche es, und notiere die Quellen.

## Vertiefung: die Untergrenze ist nicht null

Ein theoretisches Ergebnis von [Kalai und Vempala](https://arxiv.org/abs/2311.14648) argumentiert, dass ein statistisch kalibriertes Sprachmodell bei „beliebigen“ Fakten halluzinieren muss, die sich nicht aus den Trainingsdaten ableiten lassen, und zwar ungefähr so oft, wie solche Fakten im Training nur ein einziges Mal vorkommen. Einfach gesagt: **Einmalige Fakten (das Gründungsjahr einer kleinen Firma, die Seitenzahl einer unbedeutenden Studie) sind die Stelle, an der das Raten fest eingebaut ist.** Nimm das als Grund zur Vorsicht, nicht als Messwert für ein bestimmtes Produkt.

Anthropics eigene [Hinweise gegen Halluzinationen](https://platform.claude.com/docs/en/test-and-evaluate/strengthen-guardrails/reduce-hallucinations) nennen dieselben Kernzüge: „Ich weiß es nicht“ erlauben, zuerst wörtliche Zitate herausziehen und jede Aussage durch ein Zitat belegen lassen. Sie halten fest, dass das Halluzinationen verringert, aber nicht beseitigt. Die [OWASP Top 10 für LLM-Anwendungen](https://genai.owasp.org/llm-top-10/) führen Fehlinformation als eigene Risikokategorie, und für sichere Gewohnheiten über Fakten hinaus gibt es [KI sicher nutzen](@guide:safety).

### Zitate prüfen, nicht Stimmungen

Ein Modell kann ein „Zitat“ erfinden. Dieses kleine Skript (reines Python, ohne Bibliotheken) meldet jedes Zitat, das nicht in deinem Text steht:

```python
# Platzhalter: document.txt und die Liste quotes ersetzen.
document = open("document.txt", encoding="utf-8").read()
norm = lambda t: " ".join(t.split()).lower()   # Leerraum und Groß-/Kleinschreibung ignorieren

quotes = [
    "Zitat 1 aus der KI-Antwort einfügen",
    "Zitat 2 aus der KI-Antwort einfügen",
]
for q in quotes:
    status = "GEFUNDEN" if norm(q) in norm(document) else "NICHT GEFUNDEN - als erfunden behandeln"
    print(f"{status}: {q[:60]}")
```

### Ein Test mit 10 Fragen für dein eigenes Gebiet

Schreibe zehn Fragen, deren Antworten du schon kennst: vier gängige Fakten, drei entlegene, zwei mit falscher Voraussetzung (ein Bericht, den es nicht gibt) und eine, die nach einer Quellenangabe fragt. Lass sie im Assistenten laufen, den du nutzt, halte richtig, falsch und „gab zu, es nicht zu wissen“ fest, und wiederhole den Test nach einem Modellwechsel. Das ist deine eigene Messung, du brauchst also keinen fremden Wert.

**Wann dieser Rat nicht gilt:** Beim kreativen Schreiben, bei Fiktion oder beim Brainstorming ist „Erfundenes“ gerade der Zweck, und Prüfen ist sinnlos. Bei Aufgaben mit einem deterministischen Prüfer (Code mit Tests, Rechnungen, die du nachrechnen kannst) lässt du den Prüfer laufen statt einer manuellen Routine.

Du möchtest eine druckbare Fassung? Lade unten die kostenlose [Faktencheck-Checkliste für KI](@res:hallucination) herunter.

## Das Wichtigste in Kürze

- Eine Halluzination ist flüssige, selbstsichere Ausgabe, die falsch oder unbelegt ist.
- Modelle sagen plausiblen Text voraus und können Lücken deshalb mit erfundenen Details füllen.
- Das Risiko steigt bei entlegenen Fakten, Zahlen, Quellenangaben und jüngsten Ereignissen.
- Prüfe Einzelheiten, öffne Quellen und gleiche wichtige Aussagen gegen.
- Verringere das Risiko, indem du Quelltext mitgibst, „Ich weiß es nicht“ erlaubst, Aufgaben eingrenzt und im Verhältnis zum Einsatz prüfst.

## Quellen

Zuletzt geprüft: 2026-12-02.

- [Survey of Hallucination in Natural Language Generation, Ji et al.](https://arxiv.org/abs/2202.03629)
- [Calibrated Language Models Must Hallucinate, Kalai und Vempala](https://arxiv.org/abs/2311.14648)
- [Reduce hallucinations, Anthropic-Dokumentation](https://platform.claude.com/docs/en/test-and-evaluate/strengthen-guardrails/reduce-hallucinations)
- [OWASP Top 10 for LLM Applications (LLM09 Misinformation)](https://genai.owasp.org/llm-top-10/)
- [NIST AI Risk Management Framework](https://www.nist.gov/itl/ai-risk-management-framework)

## Häufige Fragen

### Heißt Halluzination, dass die KI lügt?

Nein. Lügen setzt Absicht voraus. Das Modell erzeugt Text, der zu Mustern passt, und manchmal ist er falsch. Für dich ist die Wirkung ähnlich, deshalb bleibt das Prüfen wichtig.

### Hören neuere Modelle ganz auf zu halluzinieren?

Anbieter arbeiten daran, Halluzinationen zu verringern, aber es ist unklug, davon auszugehen, dass sie verschwunden sind. Rechne bei jedem Modell mit Fehlern und lies in der aktuellen Dokumentation die bekannten Einschränkungen.

### Behebt „Bist du sicher?“ eine falsche Antwort?

Nicht verlässlich. Das Modell kann eine richtige Antwort ändern oder eine falsche verteidigen. Besser: Lass es die Stelle in deinem Quelltext zitieren oder prüfe die Aussage mit einer unabhängigen Quelle.

### Reicht die Websuche, um Halluzinationen zu vermeiden?

Sie hilft, ist aber keine Garantie. Der Assistent kann eine Seite falsch lesen oder eine Quelle nennen, die die Aussage nicht stützt. Öffne die Quellen und lies die relevante Stelle.

### Kann ich KI bei Zusammenfassungen meiner eigenen Dokumente trauen?

Zusammenfassungen von Text, den du selbst mitgibst, sind meist weniger riskant als Antworten aus dem Gedächtnis, aber Fehler kommen vor, etwa fehlende Nuancen oder hinzugefügte Details. Prüfe die Kernaussagen stichprobenartig am Original.
