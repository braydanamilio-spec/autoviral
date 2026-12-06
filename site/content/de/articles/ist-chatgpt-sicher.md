---
id: is-chatgpt-safe
title: Ist ChatGPT sicher? Was nach dem Absenden passiert
description: Ist ChatGPT sicher? Verfolge eine Nachricht nach dem Absenden, verstehe die Datenkontrollen und lerne Gewohnheiten, die deine Privatsphäre schützen.
date: 2026-12-22
publish_at: 2026-12-22T09:00
order: 109
category: basics
tags: ChatGPT Sicherheit|Datenschutz|Datenkontrollen
tagkeys: chatgpt-safety|privacy|data-controls
flow: Du sendest eine Nachricht>Mit deinem Konto gespeichert>Eventuell zum Training genutzt>Kontrollen und Löschen>Deine sichereren Gewohnheiten
glance: Kurze Antwort=mit guten Gewohnheiten sicher genug|Größtes Risiko=was du einfügst|Beste Kontrolle=Datenkontrollen und temporärer Chat
anchors: ist ChatGPT sicher|ChatGPT Sicherheit|ChatGPT sicher nutzen|ChatGPT Datenschutz|ChatGPT Datenkontrollen
sources: OpenAI Help: Data controls FAQ|https://help.openai.com/en/articles/7730893-data-controls-faq;;OpenAI: How your data is used to improve model performance|https://openai.com/policies/how-your-data-is-used-to-improve-model-performance/;;OpenAI Help: Temporary Chat FAQ|https://help.openai.com/en/articles/8914046-temporary-chat-faq;;Walters and Wilder, Scientific Reports: fabrication and errors in ChatGPT citations|https://www.nature.com/articles/s41598-023-41032-5
related: safety, hallucination, ai-writing-detectors, prompts, best-free-ai-tools
level: Einsteiger
verified: 2026-12-02
value: Eine Entscheidungstabelle, die Datensensibilität bestimmten ChatGPT-Kontrollen zuordnet (mit dem Vorbehalt der 30-tägigen Aufbewahrung beim temporären Chat), plus ein kleines Offline-Schwärzungsskript, das vor dem Einfügen läuft.
format: qa-interview
opening: number-from-a-source
approved: 2026-12-05 owner standing rule 2026-12-04: web articles publish when QA passes; translation reviewed by a separate AI agent (owner decision 2026-12-05 relayed by coordinating session: no native review)
---

**30 Tage.** So lange darf OpenAI laut seinen Hilfeseiten eine Kopie eines temporären Chats aus Sicherheitsgründen aufbewahren, obwohl der Chat nie in deinem Verlauf erscheint ([FAQ zum temporären Chat](https://help.openai.com/en/articles/8914046-temporary-chat-faq), geprüft am 2026-12-02). Das ist ein gutes Beispiel dafür, warum „Ist ChatGPT sicher“ keine Ein-Wort-Antwort hat: Die Kontrolle existiert, sie funktioniert, und trotzdem hat sie eine Fußnote.

Es folgt ein Frage-Antwort-Gespräch, aufgebaut aus den Fragen, die eine skeptische Kollegin stellen würde. Die Antworten sind kurz und direkt. Sie stützen sich auf die eigenen Hilfeseiten des Anbieters, die sich ändern, prüfe also die aktuellen Fassungen, bevor du dich auf ein Detail verlässt.

## Die kurze Antwort und was „sicher“ bedeutet

**F: Also, ist es sicher oder nicht?**
A: Für alltägliche Aufgaben mit geringem Risiko wird es breit genutzt, und der Anbieter veröffentlicht Kontrollen für deine Daten. „Sicher“ ist aber kein Ja-oder-Nein-Etikett. Es zerfällt in vier getrennte Fragen: Datenschutz (wer kann sehen und aufbewahren, was du tippst), Richtigkeit (kannst du der Antwort trauen), Sicherheit (können das Konto oder verbundene Werkzeuge missbraucht werden) und Verhalten (lässt es sich austricksen oder zur Erzeugung schädlicher Inhalte nutzen).

**F: Warum aufteilen?**
A: Weil ein Werkzeug bei einem Punkt gut und bei einem anderen schwach sein kann. Ein privater Chat mit falscher Antwort ist trotzdem ein Problem, und eine richtige Antwort auf Basis von Daten, die du nie hättest teilen dürfen, ist ebenfalls ein Problem.

## Fragen zum Datenschutz

**F: Was passiert mit meiner Nachricht, wenn ich die Eingabetaste drücke?**
A: Dein Text sowie jede Datei oder jedes Bild geht an die Server des Anbieters. Das Modell erzeugt eine Antwort aus deiner Nachricht und dem bisherigen Gespräch, dem sogenannten [Kontextfenster](@guide:context). In einem normalen Chat wird das Gespräch im Verlauf deines Kontos gespeichert. Ist die Erinnerungsfunktion aktiv, können Fakten von Chat zu Chat mitwandern.

**F: Werden meine Daten zum Training verwendet?**
A: Bei privaten Konten (Free, Plus und Pro) ist laut den Hilfeseiten von OpenAI die Einstellung „Improve the model for everyone“ standardmäßig eingeschaltet (geprüft am 2026-12-02), sodass Inhalte zur Verbesserung der Modelle genutzt werden dürfen, sofern du sie nicht unter Einstellungen und Datenkontrollen ausschaltest. Arbeitsbereiche der Tarife Business, Enterprise und Edu werden als standardmäßig nicht zum Training verwendet beschrieben. Den Wortlaut findest du in der [FAQ zu den Datenkontrollen](https://help.openai.com/en/articles/7730893-data-controls-faq) und auf der Seite dazu, [wie deine Daten zur Verbesserung der Modellleistung genutzt werden](https://openai.com/policies/how-your-data-is-used-to-improve-model-performance/).

**F: Wenn ich widerspreche, werden meine Daten dann gelöscht?**
A: Nein. Der Widerspruch stoppt die Nutzung zum Training; gespeicherte Chats werden dadurch nicht gelöscht. Das Löschen eines Chats entfernt ihn aus deiner Ansicht, und die Seiten des Anbieters beschreiben, wie lange Kopien aus Sicherheits- oder Rechtsgründen aufbewahrt werden dürfen.

**F: Löst der temporäre Chat das Problem?**
A: Teilweise. Er erscheint nicht im Verlauf und wird nicht zum Training der Modelle genutzt, aber die oben genannte Sicherheitskopie für 30 Tage bedeutet: Er ist kein Tresor.

**F: Gibt es eine Falle, die ich nicht erwarten würde?**
A: Die Feedback-Knöpfe. Laut den Hilfeseiten von OpenAI darf bei einem Daumen hoch oder runter das gesamte Gespräch, zu dem das Feedback gehört, zum Training der Modelle genutzt werden, selbst wenn du dem allgemeinen Training widersprochen hast. Lass sie bei sensiblen Chats weg.

**F: Was sollte ich niemals einfügen?**
A: Behandle das Chatfeld wie eine Postkarte, nicht wie einen verschlossenen Umschlag. Füge keine Passwörter, Einmalcodes, Wiederherstellungsphrasen oder API-Schlüssel ein; keine vollständigen Ausweisnummern oder Bank- und Kartendaten; keine privaten Angaben anderer, etwa medizinische oder rechtliche Informationen eines Kunden; keine vertraulichen Firmendokumente, außer deine Organisation hat Tool und Tarif genehmigt; und nichts, was du nicht in einem Meeting laut vorgelesen haben möchtest. Wenn du Hilfe bei einem sensiblen Text brauchst, ersetze Namen, Zahlen und Orte durch Platzhalter wie [KUNDE] und [BETRAG] und setze die echten Angaben dann selbst wieder ein. Unsere Anleitung dazu, [KI sicher zu nutzen](@guide:safety), behandelt diese Gewohnheit ausführlicher.

## Fragen zur Richtigkeit

**F: Kann ich dem trauen, was es sagt?**
A: Nicht blind. Es kann flüssigen Text erzeugen, der falsch ist, eine sogenannte Halluzination. Eine in [Scientific Reports](https://www.nature.com/articles/s41598-023-41032-5) veröffentlichte Studie zu von ChatGPT erzeugten Literaturangaben (Walters und Wilder, 2023) fand erfundene und fehlerhafte Quellenangaben; die genauen Quoten und getesteten Modelle stehen in der Arbeit. Prüfe alles, was zählt, besonders medizinische, rechtliche, finanzielle und wissenschaftliche Aussagen.

**F: Wie mache ich Fehler leichter erkennbar?**
A: Bitte um Quellen, Angaben zur Unsicherheit und eine schrittweise Begründung; unsere Anleitung, um [bessere Prompts zu schreiben](@guide:prompts), zeigt wie, und die Erklärung zu [KI-Halluzinationen](@guide:hallucination) zeigt, wie man sie erkennt.

## Fragen zur Sicherheit von Konto und Tools

**F: Was ist das realistische Risiko für das Konto?**
A: Schlichte Kontohygiene deckt das meiste ab: ein starkes, einmaliges Passwort und die Bestätigung in zwei Schritten; die offizielle App oder Website statt nachgemachter „Gratis“-Klone und Browser-Erweiterungen, die nach deiner Anmeldung fragen; eine Überprüfung der verbundenen Connectoren, Plugins oder Apps, wobei du entfernst, was du nicht nutzt; und das Abmelden auf gemeinsam genutzten Rechnern.

**F: Was ist Prompt Injection?**
A: Wenn ein Assistent nicht vertrauenswürdige Webseiten oder Dokumente liest und zugleich Zugriff auf Tools hat, kann versteckter Text versuchen, ihn zu steuern. Sei vorsichtig damit, einem solchen Assistenten Tool-Zugriff zu geben, und halte inne, wenn eine Antwort dich auffordert, etwas anzuklicken, auszuführen oder zu installieren.

## Vertiefung: Daten der passenden Kontrolle zuordnen

„Ist es sicher“ lässt sich beantworten, sobald du einordnest, was du einfügen willst. Diese Tabelle gibt die Hilfeseiten von OpenAI mit Stand 2026-12-02 wieder; Tarife und Voreinstellungen ändern sich, lies sie also erneut.

| Datenklasse | Beispiel | Empfohlener Umgang |
| --- | --- | --- |
| Öffentlich | Ein veröffentlichter Artikel, den du zusammenfassen lassen willst | Jeder Chat ist in Ordnung |
| Persönlich, aber wenig riskant | Der Entwurf deines eigenen Anschreibens | Training abwählen oder temporärer Chat; Kontaktdaten entfernen |
| Personenbezogene Daten anderer | Ein E-Mail-Verlauf mit einem Kunden | Erst schwärzen oder nur ein vom Arbeitgeber genehmigtes Tool nutzen |
| Reguliert oder geheim | Gesundheitsakten, Zugangsdaten, unveröffentlichte Finanzzahlen | Nicht in ein privates Konto einfügen |

**Wisse, was jede Kontrolle nicht tut.** Dem Training zu widersprechen ist kein Löschen. Der temporäre Chat hält den Chat aus Verlauf und Training heraus, dennoch darf eine Kopie bis zu 30 Tage aufbewahrt werden. Das Löschen eines Chats garantiert keine sofortige Tilgung überall. Arbeitsbereiche der Tarife Business, Enterprise und Edu sind standardmäßig vom Training ausgenommen, das hebt aber die Aufbewahrungs- und Zugriffsregeln deines Arbeitgebers nicht auf.

**Ein kleines Schwärzungsskript.** Reguläre Ausdrücke fangen offensichtliche Kennungen ab, bevor du einfügst. Speichere es als `redact.py` und starte `python3 redact.py < draft.txt`:

```python
import re, sys
# Order matters: cards first, then emails, then phone numbers
PATTERNS = [
    ("CARD", r"\b(?:\d[ -]?){13,19}\b"),
    ("EMAIL", r"[\w.+-]+@[\w-]+\.[\w.-]+"),
    ("PHONE", r"\+?\d[\d\s().-]{7,}\d"),
]
text = sys.stdin.read()
for label, pattern in PATTERNS:
    text = re.sub(pattern, f"[{label}]", text)
sys.stdout.write(text)
```

Namen, Adressen oder Zusammenhänge, die jemanden identifizieren, erkennt es nicht, und bei langen Zahlen kann es zu viel erfassen. Lies das Ergebnis, bevor du es einfügst.

**Fallstricke aus der Praxis:** anzunehmen, die Feedback-Knöpfe seien bei privaten Chats harmlos, die Erinnerungsfunktion bei Arbeitsthemen eingeschaltet zu lassen, nachgemachte Browser-Erweiterungen zu installieren, die deine Seiten mitlesen, und einen ganzen Verlauf einzufügen, wenn ein Absatz genügt hätte.

**Wann dieser Rat NICHT gilt.** Wenn deine Organisation einen Assistenten mit eigenem Vertrag und eigenen Bedingungen zur Datenverarbeitung lizenziert, entscheiden diese Bedingungen, nicht diese Hinweise für Privatnutzer, was du einfügen darfst. Andere Assistenten wie Claude oder Gemini haben andere Voreinstellungen, und für die API-Nutzung gelten eigene Bedingungen.

## Eine letzte Frage: Was mache ich konkret?

**F: Gib mir eine Routine, der ich folgen kann.**
A: Geh das durch, bevor du die Eingabetaste drückst. (1) Enthält es private Angaben von jemandem? Ersetze sie. (2) Ist es ein Geheimnis, Schlüssel oder Passwort? Füge es nicht ein. (3) Ist der Chat sensibel? Nutze den temporären Chat oder prüfe zuerst deine Datenkontrollen. (4) Bin ich bei der Arbeit? Befolge die KI-Richtlinie meiner Organisation. (5) Werde ich auf die Antwort hin handeln? Überprüfe sie. (6) Fordert die Antwort mich auf, etwas anzuklicken, auszuführen oder zu installieren? Innehalten und prüfen. (7) Habe ich in einem privaten Chat Feedback gegeben? Vielleicht lieber nicht.

Für eine ausdruckbare Fassung nutze unsere kostenlose [Checkliste zur sicheren KI-Nutzung](@res:safety). Sie lässt sich leicht mit Familie, Studierenden oder einem Team teilen, das gerade mit Chatbots beginnt. Wenn du noch Tools auswählst, bietet unsere Liste der besten kostenlosen KI-Tools einen Startpunkt, und die [Anleitung zum Prompt Engineering](@guide:prompt-engineering-guide) hilft dir, mehr aus ihnen herauszuholen, ohne zu viel preiszugeben.

## Das Wichtigste in Kürze

- „Ist ChatGPT sicher“ bedeutet eigentlich vier Fragen: Datenschutz, Richtigkeit, Kontosicherheit und Verhalten.
- Bei Einzeltarifen dürfen Inhalte zur Verbesserung der Modelle genutzt werden, sofern du die Datenkontrolle nicht ausschaltest; Geschäftstarife werden als standardmäßig nicht zum Training genutzt beschrieben.
- Der temporäre Chat und die Einstellung „Improve the model for everyone“ sind getrennte Kontrollen, und Feedback-Knöpfe können eine eigene Wirkung haben.
- Füge keine Passwörter, Schlüssel, Ausweisnummern oder privaten Informationen anderer ein.
- Überprüfe wichtige Antworten immer und schütze dein Konto mit einem starken Passwort und der Bestätigung in zwei Schritten.

## Häufige Fragen

### Ist ChatGPT für persönliche Fragen sicher?

Für allgemeine Fragen wird es häufig genutzt, und du kannst das Risiko senken, indem du das Training in den Datenkontrollen ausschaltest und für sensible Themen den temporären Chat nutzt. Gib keine Ausweisnummern, Passwörter oder privaten Angaben anderer ein. Prüfe alles Wichtige, etwa Gesundheits- oder Rechtsrat, mit einer Fachperson.

### Speichert ChatGPT meine Gespräche?

Normale Chats werden im Verlauf deines Kontos gespeichert, damit du zu ihnen zurückkehren kannst. Das Löschen eines Chats entfernt ihn aus deiner Ansicht, und die Hilfeseiten von OpenAI beschreiben, wie lange manche Daten aus Sicherheits- oder Rechtsgründen aufbewahrt werden dürfen. Lies den aktuellen Wortlaut, denn er kann sich ändern.

### Kann ChatGPT meine Dateien und Passwörter lesen?

Es kann nur mit dem arbeiten, was du hochlädst oder ins Gespräch einfügst, oder mit Connectoren, die du aktiviert hast. Dein Gerät oder gespeicherte Passwörter sieht es nicht automatisch, füge also nie ein Passwort oder Geheimnis in einen Chat ein.

### Ist die kostenpflichtige Version sicherer als die kostenlose?

Kostenpflichtige Einzeltarife und Geschäftstarife sind verschiedene Dinge. OpenAI beschreibt Geschäfts-Arbeitsbereiche wie Business, Enterprise und Edu als standardmäßig nicht zum Training genutzt, während bei Einzeltarifen deine Dateneinstellungen gelten. Prüfe die Seite des Tarifs, statt anzunehmen, dass Bezahlen den Datenschutz ändert.

### Darf ich ChatGPT für Arbeitsdokumente nutzen?

Nur, wenn dein Arbeitgeber es erlaubt. Viele Organisationen haben genehmigte Tools, Tarife und Regeln für vertrauliche Daten. Bist du unsicher, frage dein IT- oder Compliance-Team, bevor du Kunden- oder Firmenmaterial einfügst.
