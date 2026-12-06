---
id: ai-interview-practice
title: Vorstellungsgespräch mit KI üben: ein Mini-Projekt
seo_title: Vorstellungsgespräch mit KI üben: Mini-Projekt
description: Übe das Vorstellungsgespräch mit KI: Story-Sammlung anlegen, Probegespräch Frage für Frage führen und Antworten mit einem Python-Skript offline prüfen.
order: 233
category: workflows
tags: Interviewtraining|Probegespräch|Jobsuche
tagkeys: interview-practice|mock-interview|job-search
flow: Stellenanzeige lesen>Wahre Beispiele aufschreiben>Probegespräch führen>Antworten prüfen>Laut wiederholen
glance: Zeit=Etwa ein Abend|Du brauchst=Eine Stellenanzeige und 4 wahre Geschichten|Risiko=Auswendig gelernte oder erfundene Antworten
anchors: Vorstellungsgespräch mit KI üben|KI-Probegespräch|Prompt für Interviewtraining|STAR-Methode üben
sources: National Careers Service: the STAR method|https://nationalcareers.service.gov.uk/careers-advice/interview-advice/the-star-method;;MIT CAPD: STAR method for behavioral interviews|https://capd.mit.edu/resources/the-star-method-for-behavioral-interviews;;Anthropic: prompting best practices|https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices;;OpenAI Help: data controls FAQ|https://help.openai.com/en/articles/7730893-data-controls-faq
related: ai-resume-builder, prompts, hallucination, ai-privacy-checklist
level: Einsteiger
value: Ein kopierbarer Prompt für den Probe-Interviewer und ein lauffähiges Offline-Prüfskript, das fehlende STAR-Teile, reine „Wir“-Antworten und nicht belegbare Zahlen markiert.
format: mini-project
opening: generic-you-situation
date: 2027-03-03
publish_at: 2027-03-03T09:00
verified: 2026-12-05
code_test: run
approved: 2026-12-05 owner standing rule 2026-12-04: web articles publish when QA passes; translation reviewed by a separate AI agent (owner decision 2026-12-05 relayed by coordinating session: no native review)
---

Du hast in ein paar Tagen ein Vorstellungsgespräch, niemanden zum Üben und das Gefühl, dass deine Antworten in der falschen Reihenfolge herauskommen werden. So kannst du **ein Vorstellungsgespräch mit KI üben**: Gib ihr die Stellenanzeige, bitte sie, die Interviewerin zu spielen und eine Frage nach der anderen zu stellen, antworte laut und bitte erst danach um Rückmeldung. Nutze nur wahre Geschichten. Die KI ist ein Sparringspartner, keine Richterin darüber, ob du eingestellt wirst.

Dieses Mini-Projekt dauert etwa einen Abend. Am Ende hast du eine kleine Story-Sammlung, ein Transkript eines Probegesprächs und ein Skript, das deine schriftlichen Antworten prüft.

## Was du baust

| Baustein | Was er ist | Fertig, wenn |
| --- | --- | --- |
| Fragenliste | Fragen aus der Stellenanzeige | Jede zu einer Anforderung gehört |
| Story-Sammlung | Vier wahre Beispiele aus deinem Leben | Jedes vier kurze Teile hat |
| Probegespräch | Ein Chat, der eine Frage nach der anderen stellt | Du fünf laut beantwortet hast |
| Prüfskript | Ein Python-Skript, das offline läuft | Jede Markierung behoben oder erklärt ist |

Dein Lebenslauf ist eine eigene Aufgabe. Braucht er noch Arbeit, erledige das zuerst mit dem Leitfaden zum [ehrlichen Überarbeiten des Lebenslaufs mit KI](@guide:ai-resume-builder). Hier üben wir nur, über das zu sprechen, was schon wahr ist.

## Schritt 1: Aus der Stellenanzeige Fragen machen

Kopiere die Stellenanzeige mit dieser Bitte in einen neuen Chat:

```text
Hier ist eine Stellenanzeige. Liste die fünf Fähigkeiten auf, die sie am deutlichsten verlangt.
Zitiere zu jeder die Worte aus der Anzeige und stelle dann eine Interviewfrage,
die sie prüfen würde. Erfinde keine Anforderungen.
```

Gleiche die Zitate selbst mit der Anzeige ab. Ein Modell kann eine Anforderung hinzufügen, die typisch klingt, aber nicht dasteht; das ist eine Form der [KI-Halluzination](@guide:hallucination). Ergänze auch die einfachen Fragen: warum diese Stelle, warum du gehst oder gerade Zeit hast und was du selbst fragen möchtest.

## Schritt 2: Vor dem Chat eine Story-Sammlung schreiben

Viele Interviewfragen verlangen ein Beispiel. Ein verbreiteter Aufbau ist STAR. Der britische [National Careers Service](https://nationalcareers.service.gov.uk/careers-advice/interview-advice/the-star-method) beschreibt ihn so:

- **Situation:** der Zusammenhang, in dem du warst.
- **Task (Aufgabe):** wofür du verantwortlich warst.
- **Action (Handlung):** die konkreten Schritte, die du unternommen hast.
- **Result (Ergebnis):** was passiert ist und was du gelernt hast.

Dieselbe Seite rät, die Beispiele auf die Stellenbeschreibung abzustimmen und aus Arbeit, Zuhause oder Ehrenamt zu schöpfen. Das [Karrierebüro des MIT](https://capd.mit.edu/resources/the-star-method-for-behavioral-interviews) empfiehlt, drei bis fünf anpassbare Geschichten vorzubereiten. Es rät außerdem, den größten Teil der Antwort auf deine Handlungen zu verwenden, grob 60 % als Richtwert, und für deinen eigenen Anteil „ich“ zu sagen.

Schreibe jede Geschichte als vier kurze Notizen, nicht als Skript. Hast du keine bezahlte Arbeitserfahrung, nimm ein Kursprojekt, einen Verein oder eine Aufgabe in der Familie. Hat ein Ergebnis keine Zahl, sage in Worten, was sich geändert hat. Erfinde nie eine.

## Schritt 3: Das Probegespräch führen

Füge dies in einen neuen Chat ein und ergänze dann Stellenanzeige und Notizen:

```text
Spiele den Interviewer für die Stellenanzeige unten.
Regeln:
1. Stelle EINE Frage, dann halte an und warte auf meine Antwort.
2. Stelle nach meiner Antwort eine Nachfrage, die eine Schwachstelle prüft.
3. Lobe nicht, schreibe nichts um und bewerte nicht, bis ich FEEDBACK tippe.
4. Füge meiner Erfahrung niemals Fakten hinzu.
5. Gib nach fünf Fragen Rückmeldung: zitiere meine Worte,
   benenne, was unklar war, und frage, was fehlt.
Stellenanzeige: [einfügen]
Meine Story-Notizen: [einfügen, ohne Namen]
```

Eine Rolle und klare, konkrete Anweisungen zu geben, folgt [Anthropics Prompting-Ratschlägen](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices), und die Idee lässt sich auf andere Assistenten übertragen. Jeder Chat-Assistent kann das versuchen. Stellt er trotzdem drei Fragen auf einmal, wiederhole Regel 1. Warum die Formulierung das Verhalten ändert, erklärt [bessere Prompts schreiben](@guide:prompts).

Antworte laut mit Timer und tippe oder diktiere dann ungefähr, was du gesagt hast. Eine ausgefeilte Antwort vom Bildschirm abzulesen, trainiert die falsche Fähigkeit. Ein Sprachmodus hilft, falls dein Tool einen hat, aber prüfe dessen Datenschutzeinstellungen gesondert.

## Schritt 4: Antworten offline prüfen

Ein Skript kann nicht erkennen, ob eine Geschichte überzeugt. Es kann mechanische Lücken finden, ohne irgendetwas irgendwohin zu senden. Speichere dies als `interview_check.py` und führe `python3 interview_check.py` aus. Die Beispielgeschichte ist **erfunden, um den Code vorzuführen**. Ersetze sie durch deine.

```python
import re

PARTS = ("situation", "task", "action", "result")


def words(text):
    return re.findall(r"[a-z0-9']+", text.lower())


def check(story, facts, max_seconds=120, words_per_minute=130):
    """Return a list of things to look at. An empty list is not a pass mark."""
    flags = []
    for part in PARTS:
        if not story.get(part, "").strip():
            flags.append("missing " + part)
    text = " ".join(story.get(p, "") for p in PARTS)
    total = len(words(text))
    seconds = round(total * 60 / words_per_minute)
    if seconds > max_seconds:
        flags.append(f"too long: about {seconds} s")
    if total and len(words(story.get("action", ""))) / total < 0.4:
        flags.append("action part is thin")
    # "I'm" and "we've" count as "i" and "we", with straight or curly apostrophes
    action = [w.split("'")[0] for w in words(story.get("action", "").replace("\u2019", "'"))]
    if action.count("we") > action.count("i"):
        flags.append("more 'we' than 'I' in action")
    for number in re.findall(r"\d+(?:[.,]\d+)?", text):
        if number not in facts:
            flags.append("unconfirmed number: " + number)
    return flags


draft = {
    "situation": "Our club's sign-up sheet was on paper and names got lost before events.",
    "task": "I was asked to sort out sign-ups.",
    "action": "We made a form. We told people.",
    "result": "Complaints fell by 90 percent.",
}
revised = {
    "situation": "Our club's sign-up sheet was on paper and names got lost.",
    "task": "I had to fix sign-ups before the next event.",
    "action": ("I asked two organisers what information they needed. I built an online form, "
               "tested it with three members, removed a confusing question, and I wrote "
               "a short note explaining how to use it."),
    "result": "At the next event the organisers had one list. I learned to test before announcing.",
}
confirmed = set()  # numbers you can prove, as strings

for name, story in (("draft", draft), ("revised", revised)):
    print(name, check(story, confirmed))

assert "unconfirmed number: 90" in check(draft, confirmed)
assert "action part is thin" in check(draft, confirmed)
assert check(revised, confirmed) == []
assert check({}, set())[:4] == ["missing " + p for p in PARTS]
```

Die Ausgabe:

```text
draft ['action part is thin', "more 'we' than 'I' in action", 'unconfirmed number: 90']
revised []
```

Das Sprechtempo von 130 Wörtern pro Minute und die Grenze von zwei Minuten sind Annahmen für diese Übung, keine Standards. Miss einmal deine Zeit und passe sie an. Die 40-Prozent-Grenze ist bewusst lockerer als der Richtwert des MIT, damit nur deutlich dünne Handlungsteile markiert werden.

Beachte: Das Muster `[a-z0-9']+` und die Prüfung auf „I“ und „we“ sind für Englisch gebaut; bei deutschen Texten zerreißen Umlaute und ß die Wörter und „ich“ und „wir“ werden nicht erkannt, verlass dich dort also nicht auf die Wortzahl, die Längen- und Handlungsprüfung oder den Wir-Hinweis.

## Schritt 5: Um brauchbare Rückmeldung bitten

Tippe FEEDBACK und hake dann gezielt nach:

```text
Für jede meiner Antworten: Zitiere einen Satz, der unklar war,
sage, welchen Teil der Frage ich nicht beantwortet habe, und stelle mir
eine Frage, deren Antwort sie stärker machen würde.
Schreibe keine Musterantwort.
```

Wer um Fragen statt um eine Musterantwort bittet, behält die eigenen Worte. Schreibt der Assistent trotzdem um, vergleiche Zeile für Zeile und streiche jede Behauptung, die nicht von dir stammt.

Kommentare zu Tonfall oder Selbstsicherheit solltest du mit Vorsicht behandeln. Ein Textchat hat deine Stimme nicht gehört. Nimm dich mit dem Handy auf und höre einmal auf Tempo, Füllwörter und Satzenden, die versickern.

## Schritt 6: In schwererer Form wiederholen

Führe eine zweite Runde mit Änderungen durch:

1. Nimm deine Notizen aus dem Blickfeld.
2. Bitte die KI, die Reihenfolge der Fragen zu mischen.
3. Bitte um eine Frage zu einem Fehler, den du gemacht hast.
4. Bitte um eine Frage, die du nicht beantworten kannst, und übe, das ehrlich zu sagen.
5. Stelle zum Schluss deine eigenen zwei Fragen zur Stelle.

Für „Das weiß ich nicht“ funktioniert ein schlichtes Muster: Sage, was du nicht weißt, was du Verwandtes weißt und wie du es herausfinden würdest.

## Schütze deine Daten

Entferne Adresse, Telefonnummer, Ausweisnummern und Namen anderer Personen, bevor du etwas einfügst. Lass alles weg, was dein jetziger oder früherer Arbeitgeber als vertraulich ansehen würde. Für ChatGPT beschreibt die [Seite von OpenAI zu den Datenkontrollen](https://help.openai.com/en/articles/7730893-data-controls-faq) eine Einstellung, die verhindert, dass neue Chats zum Training verwendet werden, sowie eine Option für temporäre Chats. Andere Tools unterscheiden sich, prüfe also jedes einzeln. Den Rest decken die [Checkliste zu den Datenschutzeinstellungen](@guide:ai-privacy-checklist) und die [Checkliste zur sicheren KI-Nutzung](@res:safety) ab.

## Zur Vertiefung

**Fordere einen skeptischen Interviewer an.** Ein freundliches Modell akzeptiert womöglich vage Antworten. Sage ihm, es solle „Was genau hast du getan?“ fragen, sobald eine Handlung unklar ist.

**Vergleiche zwei Sitzungen.** Nutze dieselben fünf Fragen im Abstand von einem Tag. Notiere, welche Nachfragen dich noch erwischen.

**Übe die Sprache des Gesprächs.** Findet es in einer Zweitsprache statt, antworte in dieser Sprache und bitte nach der Runde um Korrekturen, nicht währenddessen.

**Kenne die Grenzen.** Die KI kennt die Bewertungsmaßstäbe dieses Arbeitgebers nicht, und öffentliche Informationen über ein Unternehmen, die sie nennt, können veraltet oder falsch sein. Prüfe sie auf den Seiten des Unternehmens. Freunde, Mentorinnen oder Berufsberater bemerken Dinge, die ein Chat nicht bemerken kann.

## Das Wichtigste in Kürze

- Schreibe zuerst wahre Geschichten und lass die KI dann nachfragen.
- Eine Frage nach der anderen, laut beantwortet, Rückmeldung danach.
- Entferne Zahlen, die du nicht belegen kannst.
- Höre auf, bevor deine Antworten auswendig gelernt klingen.

Hat das Probegespräch eine Kompetenzlücke aufgedeckt, plane sie mit der [30-Tage-Lern-Roadmap](@guide:ai-learning-roadmap). Weitere wiederverwendbare Prompt-Formen findest du in der [Prompt-Vorlage](@res:prompts).

## Häufige Fragen

### Kann die KI mir sagen, ob ich das Gespräch bestehe?

Nein. Sie kennt weder die anderen Bewerber noch die Entscheidungsweise des Arbeitgebers. Nutze sie, um unklare Antworten zu finden.

### Ist es Betrug, mit KI zu üben?

Vorher zu proben ist Vorbereitung. Während eines laufenden Gesprächs versteckte Hilfe zu nutzen, ist etwas anderes, halte dich also an die Regeln des Arbeitgebers.

### Soll ich die beste Antwort auswendig lernen?

Nein. Der National Careers Service rät, natürlich zu sprechen, und das MIT rät von auswendig gelernten Texten ab. Merke dir die Punkte, nicht die Sätze.

### Was, wenn ich wenig Berufserfahrung habe?

Nutze wahre Beispiele aus Studium, Ehrenamt oder Zuhause und sage offen, woher sie stammen.
