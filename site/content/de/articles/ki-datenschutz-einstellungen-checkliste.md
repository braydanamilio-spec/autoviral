---
id: ai-privacy-checklist
title: KI-Datenschutzeinstellungen: Checkliste in 10 Minuten
description: Eine Checkliste für KI-Datenschutzeinstellungen in ChatGPT, Claude und Gemini. Prüfe Training, Memory, Verlauf und Teilen in rund zehn Minuten.
date: 2027-01-15
publish_at: 2027-01-15T09:00
order: 126
category: basics
tags: Datenschutz|Einstellungen|Sicherheit
tagkeys: privacy|settings|safety
flow: Einstellungen öffnen>Training prüfen>Memory prüfen>Verlauf aufräumen>Gewohnheiten festlegen
glance: Zeitaufwand=Etwa zehn Minuten|Deckt ab=ChatGPT, Claude, Gemini|Kernidee=Einstellungen plus Gewohnheiten
anchors: Checkliste KI-Datenschutzeinstellungen|KI-Datenschutzeinstellungen|ChatGPT Datenschutzeinstellungen|KI-Datenschutz-Checkliste
sources: OpenAI Help: Data controls in ChatGPT|https://help.openai.com/en/articles/7730893-data-controls-in-chatgpt;;Claude Privacy Center: Is my data used for model training?|https://privacy.claude.com/en/articles/10023580-is-my-data-used-for-model-training;;Google Gemini Help: Gemini Apps Activity|https://support.google.com/gemini/answer/13278892;;NIST AI Risk Management Framework|https://www.nist.gov/itl/ai-risk-management-framework
related: safety, hallucination, context, prompts
level: Einsteiger
verified: 2026-12-02
value: Ein kopierbares Skript zum lokalen Schwärzen und eine Ampeltabelle zur Datenklassifizierung, aufbauend auf Einstellungsdetails, die wir am 2026-12-02 erneut mit den Hilfeseiten der Anbieter abgeglichen haben.
format: checklist
opening: myth
approved: 2026-12-05 owner standing rule 2026-12-04: web articles publish when QA passes; translation reviewed by a separate AI agent (owner decision 2026-12-05 relayed by coordinating session: no native review)
---

Der Mythos: „Ich habe das Training ausgeschaltet, also sind meine Chats privat.“ Die Modellverbesserung auszuschalten ändert, wie künftige Gespräche verwendet werden dürfen. Es löscht keine gespeicherten Chats, verbirgt sie nicht vor jedem System und schützt kein Konto, in das sich jemand anderes einloggen kann. Diese **Checkliste für KI-Datenschutzeinstellungen** ist ein Zehn-Minuten-Check für Konten, die du schon hast, gruppiert zum Abhaken. Menünamen und Voreinstellungen ändern sich, behandle die Schritte also als Suchbegriffe und bestätige jeden auf der aktuellen Hilfeseite des Anbieters.

Keine Einstellung macht das Teilen sensibler Daten risikofrei. Der beste Schutz bleibt, nichts einzufügen, dessen Bekanntwerden du dir nicht leisten kannst. Unser Leitfaden [KI sicher nutzen](@guide:safety) und der Artikel [Ist ChatGPT sicher?](@guide:is-chatgpt-safe) behandeln diese Denkweise.

## Die Checkliste

Stell einen Timer und geh jede Gruppe für jeden Assistenten durch, den du nutzt.

### Gruppe 1: Konto

- [ ] Ich weiß, ob dies ein privates, berufliches oder schulisches Konto ist. Für Business- und Enterprise-Tarife gelten oft eigene Bedingungen, und ein Administrator kann manche Einstellungen steuern.
- [ ] Das Konto hat ein starkes, einmaliges Passwort und die Zwei-Faktor-Bestätigung.
- [ ] Ich habe geteilte Links entfernt, die ich nicht mehr brauche.
- [ ] Ich habe verbundene Apps, Plugins und Browser-Erweiterungen geprüft und ungenutzte entfernt.

### Gruppe 2: Training und Memory

- [ ] Ich habe die Einstellung für Training oder „Modell verbessern“ gefunden und bewusst gewählt.
- [ ] Ich habe die Memory-Einstellung gefunden und entschieden, ob ich Personalisierung über Chats hinweg will.
- [ ] Ich weiß, welcher Chatmodus temporär oder inkognito ist, und nutze ihn für einmalige sensible Fragen.

### Gruppe 3: Verlauf

- [ ] Ich habe entschieden, wie lange Chats bleiben sollen, und automatisches Löschen eingestellt, wo das Produkt es anbietet.
- [ ] Ich habe alte Chats mit persönlichen Angaben gelöscht.
- [ ] Ich verstehe, dass das Löschen eines Chats ihn aus meiner Ansicht entfernt, nicht unbedingt überall zugleich.

### Gruppe 4: Gewohnheiten

- [ ] Ich habe meine Nicht-einfügen-Liste notiert: Passwörter, Karten- und Ausweisnummern, Gesundheitsdaten und alles, was ich schützen muss.
- [ ] Ich schwärze Namen, Adressen und Kontonummern vor dem Einfügen (Skript unten).
- [ ] Ich füge nur den Absatz ein, auf den es ankommt, nicht die ganze Datei.
- [ ] Ich habe mir eine Erinnerung gesetzt, das in einigen Monaten zu wiederholen.

## Wo die Einstellungen liegen, je Assistent

Die Namen stammen aus den Hilfeseiten der Anbieter zum Zeitpunkt des Schreibens, wurden aber schon früher umbenannt.

| Assistent | Wo du suchst | Was die Hilfeseite sagt | Quelle |
| --- | --- | --- | --- |
| ChatGPT | Settings, Data controls | In persönlichen Workspaces mit Free, Plus und Pro ist das Teilen zur Modellverbesserung standardmäßig eingeschaltet; schalte „Improve the model for everyone“ aus und behalte den Verlauf. Memory ist eine eigene Steuerung. Temporäre Chats umgehen Verlauf, Erinnerungen und Modellverbesserung, können aber aus Sicherheitsgründen bis zu 30 Tage aufbewahrt werden. | [OpenAI](https://help.openai.com/en/articles/7730893-data-controls-in-chatgpt) |
| Claude | Privacy settings | In Privatkundentarifen (Free, Pro, Max) wählst du, ob Chats und Programmiersitzungen Claude verbessern dürfen (Model Improvement genannt). Inkognito-Chats werden auch bei aktivierter Option nicht genutzt. Markierte Gespräche können dennoch für Sicherheitsarbeit verwendet werden. Für Claude for Work und die API gelten eigene Bedingungen. | [Anthropic](https://privacy.claude.com/en/articles/10023580-is-my-data-used-for-model-training) |
| Gemini | Gemini Apps Activity (Keep Activity) | Steuert, ob Gespräche in deinem Google-Konto gespeichert werden. Voreinstellungen hängen von Konto und Region ab. Ist es aus, können Gespräche trotzdem für begrenzte Zeit aufbewahrt werden. Es gibt automatisches Löschen und „ausschalten und löschen“. Arbeits- und Schulkonten erlauben womöglich keine Änderungen. | [Google](https://support.google.com/gemini/answer/13278892) |

## Was jede Steuerung tut und was nicht

| Steuerung | Was sie meist tut | Was sie nicht tut |
| --- | --- | --- |
| Training abwählen | Stoppt, dass künftige Chats zur Modellverbesserung genutzt werden | Bereits genutzte oder gespeicherte Daten entfernen |
| Memory aus | Stoppt die Personalisierung über Chats hinweg | Von selbst alte Chats löschen |
| Temporärer oder Inkognito-Chat | Umgeht Memory und Trainingsnutzung | Den Inhalt für jedes System unsichtbar machen |
| Chat löschen | Entfernt ihn aus deiner Ansicht und deinem Verlauf | Sofortige Löschung überall garantieren |
| Starke Kontosicherheit | Schützt davor, dass sich jemand als du anmeldet | Steuern, was der Anbieter mit Daten tut |

## Zur Vertiefung: Erst einordnen, dann säubern

Einstellungen helfen nur, wenn du weißt, was du schützt. Eine Drei-Farben-Regel entscheidet in Sekunden.

| Farbe | Beispiele | Regel |
| --- | --- | --- |
| Grün | Öffentlicher Text, deine eigenen veröffentlichten Texte | Frei einfügen |
| Gelb | Interne Notizen, Namen, Entwürfe, alles über Kunden | Schwärzen, temporären Modus nutzen oder ein genehmigtes Arbeitskonto verwenden |
| Rot | Passwörter, Karten- und Ausweisnummern, Gesundheitsdaten, regulierte oder vertraglich geschützte Daten | Niemals in einen Verbraucher-Chat einfügen |

Dieses Python-Skript maskiert offensichtliche Muster auf deinem eigenen Rechner, bevor du etwas einfügst. Speichere es als `scrub.py` und starte `python3 scrub.py < draft.txt`.

```python
import re, sys

# Order matters: card numbers first, so the phone pattern does not eat them.
PATTERNS = [
    ("EMAIL", r"[\w.+-]+@[\w-]+\.[\w.-]+"),
    ("CARD", r"\b(?:\d[ -]?){13,19}\b"),
    ("IBAN", r"\b[A-Z]{2}\d{2}[A-Z0-9]{11,30}\b"),
    ("PHONE", r"\+?\d[\d\s().-]{7,}\d"),
]

text = sys.stdin.read()
for label, pattern in PATTERNS:
    text = re.sub(pattern, f"[{label}]", text)
print(text, end="")
```

Namen, Straßenadressen oder frei formulierte Geheimnisse erkennt es nicht, lies also das Ergebnis vor dem Einfügen. Es ist ein Sicherheitsnetz, keine Garantie.

Details, die überraschen, aus den obigen Anbieterseiten, geprüft am 2026-12-02 (Bedingungen ändern sich):

- **Temporär heißt nicht null Aufbewahrung.** OpenAI sagt, temporäre Chats können aus Sicherheitsgründen bis zu 30 Tage aufbewahrt werden, auch wenn sie nicht zur Modellverbesserung dienen.
- **Feedback-Schaltflächen können ein ganzes Gespräch kopieren.** Laut der Seite von Anthropic speichert Daumen hoch oder runter das zugehörige Gespräch für bis zu fünf Jahre.
- **Einen temporären Chat zu speichern, ändert dessen Status.** OpenAI weist darauf hin, dass ein gespeicherter temporärer Chat deinen normalen Einstellungen folgt.
- **Eingefügte Inhalte können Anweisungen tragen.** Versteckter Text in Dokumenten oder Webseiten kann einen Assistenten lenken, ein Risiko namens Prompt Injection. Prüfe auch die Antworten; der [Leitfaden zu Halluzinationen](@guide:hallucination) zeigt wie, und was du früher geschrieben hast, bleibt im Kontext des Gesprächs ([Leitfaden zum Kontextfenster](@guide:context)).

Wenn du KI bei der Arbeit nutzt, folge zuerst den Richtlinien deines Arbeitgebers. Für Prompts, die private Angaben ganz vermeiden, siehe den [Leitfaden zum Prompten](@guide:prompts) und den [Leitfaden zum Prompt Engineering](@guide:prompt-engineering-guide). Der Artikel zu den besten kostenlosen KI-Tools nennt, was man bei Gratistarifen typischerweise im Gegenzug hergibt. Das [NIST AI Risk Management Framework](https://www.nist.gov/itl/ai-risk-management-framework) ist eine neutrale Referenz für das Denken in Risiken.

**Wann dieser Rat nicht gilt:** Bei einem verwalteten Arbeits- oder Schulkonto haben die Richtlinie und der Vertrag deines Administrators Vorrang vor persönlichen Schaltern, frag also zuerst dort nach. Und keine Einstellung hilft, wenn jemand anderes in dein Konto gelangt, daher kommt die Zwei-Faktor-Bestätigung zuerst.

## Mach jetzt deinen Check

Drucke oder speichere die kostenlose [Sicherheits-Checkliste](@res:safety), öffne die Einstellungen jedes Assistenten und hake die Gruppen ab, während der Timer läuft.

## Das Wichtigste in Kürze

- Datenschutz hat zwei Hälften: die Einstellungen des Anbieters und das, was du einfügst.
- Suche in jedem Assistenten nach Trainingseinstellung, Memory, Verlauf und temporärem Chatmodus.
- Das Training abzuwählen wirkt auf die künftige Nutzung und löscht nicht alles.
- Der Kontotyp zählt: Arbeits- und Schulkonten folgen anderen Regeln.
- Schwärze persönliche Angaben vor dem Einfügen und prüfe deine Einstellungen alle paar Monate.

## Häufige Fragen

### Wie verhindere ich, dass ChatGPT mit meinen Chats trainiert?
Schalte in den Data-controls-Einstellungen von ChatGPT die Option zum Verbessern des Modells für alle aus. Temporäre Chats werden ebenfalls als nicht fürs Training genutzt beschrieben. Prüfe die aktuelle Hilfeseite von OpenAI, da sich Menünamen ändern.

### Löscht das Abschalten des Trainings meine früheren Gespräche?
Nein. Es betrifft in der Regel, wie künftige Gespräche genutzt werden, und deine gespeicherten Chats bleiben, bis du sie löschst. Löschen ist ein eigener Schritt.

### Ist ein Inkognito- oder temporärer Chat vollständig privat?
Nein. Diese Modi umgehen meist Memory und die Nutzung zur Modellverbesserung, aber Anbieter können das Gespräch trotzdem verarbeiten, um zu antworten, und Regeln zur Sicherheitsprüfung können gelten. Sieh sie nicht als Erlaubnis, Geheimnisse einzufügen.

### Sind KI-Konten von Arbeit oder Schule anders?
Oft ja. Für Business- und Bildungstarife gelten häufig eigene Datenbedingungen, und Administratoren können die Einstellungen steuern. Frag dein IT-Team oder lies die Dokumentation des Tarifs.

### Was sollte ich nie in einen KI-Chat einfügen?
Passwörter, Kontonummern, amtliche Ausweisnummern, vertrauliche Kundendaten und alles, was du gesetzlich oder vertraglich schützen musst. Im Zweifel schwärzen oder weglassen.
