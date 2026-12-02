---
id: hallucination
title: KI-Halluzinationen erkennen und vermeiden: Erklärt
description: Was KI-Halluzinationen sind, warum sie entstehen, wo das Risiko am größten ist und wie du erfundene Antworten erkennst und reduzierst.
date: 2026-11-27
order: 10
resource: hallucination
related: rag, prompts, tokens
---

Du bittest einen KI-Assistenten um eine Quelle, und er liefert dir eine ordentliche Literaturangabe mit Autoren, Fachzeitschrift und Jahr. Du suchst danach, und die Studie existiert nicht. Das ist eine **Halluzination**: eine Ausgabe, die flüssig und selbstsicher klingt, aber falsch, unbelegt oder erfunden ist. Wer KI für etwas Wichtiges nutzt, sollte diese Grenze gut verstehen.

Die gute Nachricht: KI-Halluzinationen sind kein Zufall und keine Magie. Sie folgen Mustern, und mit ein paar Gewohnheiten fängst du die meisten ab. Dieser Artikel erklärt in einfachen Worten, was dahintersteckt, und gibt dir eine praktische Routine, mit der du Halluzinationen erkennen und verringern kannst.

## Was ist eine KI-Halluzination?

Eine Halluzination ist eine Antwort, die weder in der Realität noch im von dir bereitgestellten Material verankert ist, aber so präsentiert wird, als wäre sie wahr. Typische Formen sind:

- eine erfundene Tatsache, ein erfundenes Datum oder ein erfundener Name
- eine gefälschte oder falsche Quellenangabe, ein toter Link oder ein erfundenes Zitat
- eine ausgedachte Funktion, Einstellung oder ein ausgedachter Befehl in einer Software
- eine selbstsichere Zusammenfassung eines Dokuments, die etwas behauptet, das im Dokument nicht steht
- eine Aussage über ein Ereignis, das das Modell gar nicht kennen konnte

Beachte: Halluzinationen sind keine Lügen im menschlichen Sinn. Das Modell will niemanden täuschen. Es hat schlicht Text erzeugt, der richtig aussah.

## Warum Halluzinationen entstehen

Vereinfacht gesagt wird ein Sprachmodell darauf trainiert vorherzusagen, welcher Text als Nächstes wahrscheinlich folgt. Aus riesigen Textmengen lernt es Sprachmuster und viel Allgemeinwissen. Seine Kernaufgabe ist aber, **plausiblen** Text zu erzeugen, nicht **wahren** Text zu prüfen.

Daraus folgt einiges:

- **Flüssigkeit ist kein Beweis.** Ein eleganter Satz kann falsch sein. Das Modell verwendet denselben selbstsicheren Stil für Dinge, die es gut kennt, und für solche, an die es sich nur halb erinnert.
- **Lücken werden gefüllt.** Fehlt dem Modell die Information, kann es trotzdem etwas liefern, das zum Muster einer Antwort passt, etwa eine Quellenangabe, die wie eine Quellenangabe aussieht.
- **Wissen ist komprimiert.** Beim Training entsteht keine saubere Faktendatenbank. Seltene Details können verschwommen sein oder fehlen.
- **Wissen hat einen Stichtag.** Von aktuellen Ereignissen weiß das Modell nichts, solange es nicht suchen kann oder du die Information lieferst.
- **Fragen können Antworten erzwingen.** Fragst du „Was stand im Bericht von X aus dem Jahr 2019 zu Y?“, nimmt das Modell vielleicht an, dass es den Bericht gibt, und erfindet Details dazu.

Das heißt nicht, dass Modelle nutzlos sind. Es heißt, dass du die Ausgabe als **Entwurf zum Überprüfen** behandeln solltest, besonders wenn viel auf dem Spiel steht.

## Wo das Risiko höher ist

Halluzinationen sind nicht überall gleich wahrscheinlich. Sei besonders aufmerksam bei:

| Risikoreicherer Bereich | Warum |
| --- | --- |
| Obskure Fakten | Wenig Trainingsmaterial, deshalb rät das Modell |
| Zahlen, Statistiken und Daten | Plausible, aber falsche Werte sind leicht erzeugt |
| Quellenangaben, Links und Zitate | Das Format ist leicht nachzuahmen, ohne echt zu sein |
| Aktuelle Ereignisse | Das Wissen kann veraltet sein |
| Technische Nischendetails | Exakte Namen, Parameter und Versionen verschwimmen leicht |
| Rechtliche, medizinische und finanzielle Einzelheiten | Fehler können echten Schaden anrichten |
| Lange, mehrstufige Gedankengänge | Kleine frühe Fehler setzen sich fort |

Geringer, aber nie null ist das Risiko beim Umschreiben von Text, den du geliefert hast, beim Ideensammeln, beim Formatieren und beim Erklären allgemein bekannter Konzepte.

## So erkennst du Halluzinationen

Mach diese Gewohnheiten zu deiner Routine:

1. **Achte auf Konkretes.** Namen, Zahlen, Daten, Zitate und Links sind die Behauptungen, die du zuerst prüfst.
2. **Prüfe Quellenangaben selbst.** Suche Titel und Autor in einer Bibliothek, einer Datenbank oder auf der Seite des Verlags. Findest du nichts, geh davon aus, dass es die Quelle nicht gibt.
3. **Öffne Links.** Kontrolliere, ob die Seite existiert und wirklich das sagt, was die Antwort behauptet.
4. **Gleiche mit einer zweiten Quelle ab.** Nutze ein vertrauenswürdiges Nachschlagewerk, offizielle Dokumentation oder eine Fachperson.
5. **Frag nach der Grundlage.** „Welche Stelle im Text belegt das?“ kann eine unbelegte Behauptung entlarven.
6. **Frag anders noch einmal.** Ändert sich die Antwort zwischen den Versuchen, gilt sie als unsicher.
7. **Sei bei zu perfekten Antworten misstrauisch.** Eine glatte Antwort auf eine vage oder obskure Frage verdient Skepsis.

Für eine druckbare Routine nutze unsere kostenlose Faktencheck-Checkliste am Ende dieses Artikels.

## So reduzierst du Halluzinationen

Ganz verhindern kannst du sie nicht, aber du kannst die Wahrscheinlichkeit senken. So lassen sich KI-Halluzinationen vermeiden, soweit das möglich ist.

### Gib dem Modell den Quelltext

Die stärkste Technik: Liefere das Material und bitte das Modell, **ausschließlich daraus** zu antworten. Zum Beispiel:

```
Antworte nur anhand des Textes zwischen den <dokument>-Tags.
Wenn die Antwort nicht im Text steht, sage „Im Dokument nicht gefunden.“
Zitiere den Satz, den du verwendet hast.

<dokument>
...Text hier einfügen...
</dokument>
```

Ist die Quelle zu groß zum Einfügen, holt ein Verfahren namens **Retrieval-Augmented Generation** passende Textstellen automatisch. In unserem Artikel zu [RAG für Einsteiger](/de/guides/rag-fuer-einsteiger/) erfährst du, wie das funktioniert.

### Erlaube Unsicherheit und ein „Ich weiß es nicht“

Modelle versuchen oft, hilfreich zu sein, indem sie immer antworten. Das kannst du ändern:

- „Wenn du dir nicht sicher bist, sag es und erkläre, was unsicher ist.“
- „Trenne, was du sicher weißt, von dem, was du vermutest.“
- „Erfinde keine Quellen. Wenn du keine echte nennen kannst, sag das.“

Das Modell wird dadurch nicht perfekt kalibriert, aber erzwungenes Raten nimmt ab.

### Mach die Aufgabe enger

Vage Prompts laden zu Füllmaterial ein. Klare, konkrete Anfragen helfen, wie in unserer Anleitung zu [besseren Prompts](/de/guides/bessere-prompts-schreiben/) beschrieben. Zerlege lange Aufträge in Schritte und prüfe jeden Schritt.

### Nutze Werkzeuge, die nachschlagen

Manche Assistenten können im Web suchen oder Dateien öffnen. Solche Antworten sind oft besser belegt, aber prüfe sie trotzdem: Das Modell kann eine Seite falsch lesen oder zu stark verkürzen. Bevorzuge Antworten, die ihre Quellen zeigen, und öffne diese Quellen.

### Prüfe so gründlich, wie der Einsatz es verlangt

Ein lockeres Brainstorming braucht kaum Kontrolle. Eine medizinische, rechtliche, finanzielle oder zur Veröffentlichung bestimmte Aussage braucht vollständige Überprüfung und oft einen qualifizierten Menschen.

## Ein schneller Prüf-Workflow

1. Markiere jede prüfbare Behauptung: Namen, Zahlen, Daten, Zitate, Links.
2. Kennzeichne jede als **geprüft**, **ungeprüft** oder **entfernt**.
3. Überprüfe sie mit einer Primärquelle oder maßgeblichen Quelle.
4. Ersetze alles, was du nicht belegen kannst, durch eine vorsichtige Formulierung oder lösche es.
5. Notiere dir die verwendeten Quellen.

## Das Wichtigste auf einen Blick

- Eine Halluzination ist eine flüssige, selbstsichere Ausgabe, die falsch oder unbelegt ist.
- Modelle sagen plausiblen Text voraus und können Lücken mit erfundenen Details füllen.
- Das Risiko steigt bei obskuren Fakten, Zahlen, Quellenangaben und aktuellen Ereignissen.
- Prüfe Konkretes, öffne Quellen und gleiche wichtige Aussagen gegen.
- Senke das Risiko, indem du Quelltext lieferst, „Ich weiß es nicht“ erlaubst, Aufgaben eingrenzt und so gründlich prüfst, wie der Einsatz es verlangt.

Du möchtest eine druckbare Fassung? Lade dir unten die kostenlose Checkliste für den KI-Faktencheck herunter.

## Häufige Fragen

### Heißt Halluzination, dass die KI lügt?

Nein. Lügen setzt Absicht voraus. Das Modell erzeugt Text, der zu Mustern passt, und manchmal ist dieser Text falsch. Für dich ist die Wirkung ähnlich, deshalb bleibt die Überprüfung wichtig.

### Hören neuere Modelle irgendwann ganz auf zu halluzinieren?

Anbieter arbeiten daran, Halluzinationen zu verringern, aber du solltest nicht davon ausgehen, dass sie verschwunden sind. Behandle jedes Modell als fehlbar und lies die aktuelle Dokumentation zu bekannten Einschränkungen.

### Behebt die Nachfrage „Bist du sicher?“ eine falsche Antwort?

Nicht verlässlich. Das Modell ändert vielleicht eine richtige Antwort oder verteidigt eine falsche. Besser ist es, nach der Textstelle in deinem Quelltext zu fragen oder die Aussage mit einer unabhängigen Quelle zu prüfen.

### Reicht Websuche, um Halluzinationen zu vermeiden?

Sie hilft, ist aber keine Garantie. Der Assistent kann eine Seite falsch verstehen oder eine Quelle nennen, die die Aussage nicht stützt. Öffne die Quellen und lies die betreffende Stelle.

### Kann ich der KI bei Zusammenfassungen meiner eigenen Dokumente vertrauen?

Zusammenfassungen von Text, den du selbst lieferst, sind im Allgemeinen weniger riskant als Antworten aus dem Gedächtnis. Fehler kommen trotzdem vor, etwa verlorene Nuancen oder hinzugefügte Details. Prüfe die wichtigsten Punkte stichprobenartig am Original.
