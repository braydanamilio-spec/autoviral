---
id: get-api-key
title: Gemini-API-Schlüssel erstellen (oder Claude), aber sicher
seo_title: Gemini-API-Schlüssel erstellen (und Claude-Schlüssel)
description: So erstellst du einen Gemini-API-Schlüssel in Google AI Studio oder einen Claude-Schlüssel in der Console: Schritte, Abrechnung, Datenregeln, Limits.
order: 239
category: workflows
tags: API-Schlüssel|KI-Sicherheit|Gemini API
tagkeys: api-keys|ai-security
flow: Anbieter wählen>Bedingungen lesen>Schlüssel erstellen>Einschränken>Variable setzen
glance: Wo=nur in der offiziellen Konsole|Claude-Chat-Abo=API wird separat berechnet|Erste Regel=den Schlüssel nie in einen Chat einfügen
anchors: Gemini API Schlüssel erstellen|Gemini API Key|Claude API Key|API-Schlüssel erstellen
sources: Gemini API: using API keys|https://aistudio.google.com/docs/api-key;;Gemini API: billing|https://aistudio.google.com/docs/billing;;Gemini API additional terms|https://aistudio.google.com/docs/terms;;Claude docs: get your API key|https://platform.claude.com/docs/en/get-api-key;;Claude docs: authentication|https://platform.claude.com/docs/en/manage-claude/authentication;;Claude docs: developer API keys|https://platform.claude.com/docs/en/manage-claude/api-keys;;Claude Help: paid plans and the API are billed separately|https://support.claude.com/en/articles/9876003-i-have-a-paid-claude-subscription-pro-max-team-or-enterprise-plans-why-do-i-have-to-pay-separately-to-use-the-claude-api-and-console;;Claude Help: API key best practices|https://support.claude.com/en/articles/9767949-api-key-best-practices-keeping-your-keys-safe-and-secure
related: api-key-safety, what-is-api, ai-on-phone, gemini-beginner-guide, rate-limit-429
level: Einsteiger
value: Die Schritte beider Anbieter nebeneinander, mit den Entscheidungen vor und direkt nach dem Erstellen des Schlüssels.
format: mini-project-walkthrough
opening: direct-answer
date: 2027-03-10
publish_at: 2027-03-10T09:00
verified: 2026-12-05
approved: 2026-12-05 owner standing rule 2026-12-04: web articles publish when QA passes; translation reviewed by a separate AI agent (owner decision 2026-12-05 relayed by coordinating session: no native review)
---

So bekommst du einen Gemini-API-Schlüssel: **Melde dich bei Google AI Studio an, öffne die [Seite für API-Schlüssel](https://aistudio.google.com/apikey), erstelle einen Schlüssel, schränke ihn ein und speichere ihn außerhalb deines Codes**. Für Claude meldest du dich in der Claude Console an, öffnest die Seite für API-Schlüssel, wählst Create key, legst Ablauf und Geltungsbereich fest und kopierst den Schlüssel sofort, weil er nur einmal angezeigt wird. Die folgenden Abschnitte zeigen, was du unterwegs entscheiden solltest, damit dich der Schlüssel später nicht überrascht.

Namen von Schaltflächen und Bildschirme ändern sich. Wo diese Seite und die Seite des Anbieters voneinander abweichen, folge dem Anbieter.

## Brauchst du überhaupt einen Schlüssel?

Mit einem Schlüssel kann ein Programm ein Modell aufrufen. Du brauchst einen, um ein eigenes Skript auszuführen oder ein Werkzeug anzubinden, das danach fragt. Um in einer App oder auf einer Website zu chatten, brauchst du keinen. Ist dir die Idee neu, lies zuerst, [was eine API ist](@guide:what-is-api). Willst du Gemini nur im Chat ausprobieren, ist die [Gemini-Anleitung für Einsteiger](@guide:gemini-beginner-guide) der leichtere Start.

| Frage | Gemini API | Claude API |
| --- | --- | --- |
| Wo Schlüssel entstehen | Google AI Studio | Claude Console |
| Variable, die die Werkzeuge lesen | `GEMINI_API_KEY` oder `GOOGLE_API_KEY` | `ANTHROPIC_API_KEY` |
| Abrechnung | Es gibt eine Gratisstufe; die bezahlte Stufe braucht eine Abrechnung | Getrennt von den Claude-Chat-Abos |
| Einen Schlüssel begrenzen | Auf die Gemini API beschränken und nach Herkunft | Ablaufdatum und Workspace-Bereich |

## Prüfe das, bevor du klickst

- **Alter und Bedingungen.** Googles [Nutzungsbedingungen der Gemini API](https://aistudio.google.com/docs/terms) verlangen, dass Nutzer mindestens 18 Jahre alt sind. Lies die aktuellen Bedingungen des Anbieters, den du wählst.
- **Was mit deinen Eingaben passiert.** Bei unbezahlten Gemini-Diensten gibt Google an, Eingaben und Antworten zur Verbesserung seiner Produkte zu nutzen, menschliche Prüfer können sie lesen, und du solltest keine sensiblen, vertraulichen oder persönlichen Informationen übermitteln. Bezahlte Dienste werden anders behandelt, und die Bedingungen enthalten eigene Regeln für Nutzer im EWR, in der Schweiz und im Vereinigten Königreich. Außerdem heißt es dort, dass nur bezahlte Dienste verwendet werden dürfen, wenn du eine App oder einen API-Client Nutzern in diesen Ländern bereitstellst.
- **Wer bezahlt.** Laut [Hilfecenter von Claude](https://support.claude.com/en/articles/9876003-i-have-a-paid-claude-subscription-pro-max-team-or-enterprise-plans-why-do-i-have-to-pay-separately-to-use-the-claude-api-and-console) wird die API-Nutzung getrennt von den bezahlten Chat-Abos abgerechnet. Manche Tarife enthalten eventuell API-Guthaben, also prüfe, was in deinem steht.
- **Wessen Konto.** Ein Arbeits- oder Schulkonto kann das Erstellen von Schlüsseln sperren oder eine Genehmigung verlangen. Frag zuerst, statt für Arbeitsdaten einen privaten Schlüssel zu benutzen.

## Einen Gemini-API-Schlüssel bekommen

1. Öffne Google AI Studio, indem du die Adresse eintippst oder ein Lesezeichen nutzt, und melde dich an.
2. Öffne die Seite für API-Schlüssel. Laut der [offiziellen Anleitung zu Schlüsseln](https://aistudio.google.com/docs/api-key) werden Schlüssel dort erstellt. Hast du bereits ein Google-Cloud-Projekt, musst du es vielleicht zuerst in AI Studio importieren.
3. Erstelle einen Schlüssel und wähle oder bestätige das Projekt. Gib ihm einen Namen, der sagt, wofür er ist, falls der Bildschirm das zulässt.
4. Kopiere den Schlüssel in einen Passwortmanager oder einen Secrets-Manager. Lege ihn nicht in einer Notiz-App, einem E-Mail-Entwurf oder einem Chat mit dir selbst ab.
5. Prüfe seine Einschränkungen.

Googles Anleitung zufolge sind neue Schlüssel, die in AI Studio erstellt werden, „auth keys“, die an ein Dienstkonto gebunden und standardmäßig auf die Gemini API beschränkt sind. Sie sagt auch, dass uneingeschränkte Schlüssel der älteren Art abgelehnt werden. Wenn du einen alten Schlüssel wiederverwendest und Aufrufe fehlschlagen, sieh zuerst hier nach. Für einen uneingeschränkten Schlüssel zeigt die Anleitung, wie du ihn auf die Gemini API allein beschränkst. Zusätzlich kannst du auf der Seite für Anmeldedaten in Google Cloud begrenzen, welche IP-Adressen oder Anwendungen einen Schlüssel nutzen dürfen.

Zu den Kosten: Laut der [Seite zur Abrechnung](https://aistudio.google.com/docs/billing) starten neue Konten in einer Gratisstufe mit bestimmten Modellen und Limits. Für den Wechsel in die bezahlte Stufe muss ein Abrechnungskonto verknüpft werden, und bei der Prüfung nannte die Seite eine Mindestvorauszahlung von 5 US-Dollar oder dem Gegenwert. Sie beschreibt auch Ausgabenlimits und sagt, dass Gebühren ein Projektlimit überschreiten können, weil die Abrechnungsdaten verzögert eintreffen. Ein Limit ist eine Bremse mit Verzögerung, keine Mauer.

## Einen Claude-API-Schlüssel bekommen

1. Melde dich bei der [Claude Console](https://platform.claude.com/) an oder erstelle dort ein Konto.
2. Öffne die Seite für API-Schlüssel.
3. Wähle **Create key**. Die [offiziellen Schritte](https://platform.claude.com/docs/en/get-api-key) weisen darauf hin, dass der Dialog zuerst andere Verbindungswege anbieten kann.
4. Benenne den Schlüssel und wähle dann, wie lange er gilt, in wessen Namen er handelt und welchen Workspace er abdeckt.
5. Kopiere ihn sofort. Die Console zeigt den vollständigen Schlüssel nur einmal. Verlierst du ihn, erstelle einen neuen.

Laut der [Schlüssel-Referenz](https://platform.claude.com/docs/en/manage-claude/api-keys) lässt sich der Ablauf nach dem Erstellen nicht mehr ändern. Für ein Wochenendexperiment wählst du eine kurze Laufzeit. Bei etwas, das unbeaufsichtigt läuft, entscheide, wer den Schlüssel austauscht, bevor du „kein Ablauf“ wählst. Dieselbe Referenz empfiehlt einen persönlichen Schlüssel für ein Werkzeug, das nur du ausführst, und einen Dienstkonto-Schlüssel für geteilte oder unbeaufsichtigte Arbeit.

Fehlt die Schaltfläche Create key oder ist sie ausgegraut, erlaubt deine Rolle sie vielleicht nicht, oder ein Administrator der Organisation hat das Erstellen von Schlüsseln abgeschaltet. Frag ihn. Leih dir nicht den Schlüssel eines Kollegen.

Vielleicht brauchst du auch gar keinen langlebigen Schlüssel. [Anthropics Seite zur Authentifizierung](https://platform.claude.com/docs/en/manage-claude/authentication) sagt, dass du dich auf deinem eigenen Computer mit dem Kommandozeilenwerkzeug anmelden kannst, statt einen Schlüssel zu erstellen. Beachte, dass ein gesetzter `ANTHROPIC_API_KEY` Vorrang vor dieser Anmeldung hat.

## Den Schlüssel an dein Programm übergeben

Beide Anbieter dokumentieren Umgebungsvariablen. In bash oder zsh liest dies den Wert ein, ohne ihn auf dem Bildschirm zu zeigen oder in den Befehlsverlauf zu schreiben:

```bash
read -rs GEMINI_API_KEY
export GEMINI_API_KEY
```

Füge den Schlüssel nach der ersten Zeile ein und drücke Enter. Für Claude verwendest du in beiden Zeilen `ANTHROPIC_API_KEY`. Die Variable gilt nur für diese Terminalsitzung, was beim Experimentieren gut ist. Unter Windows setzt du sie über die Einstellungen für Umgebungsvariablen und öffnest ein neues Terminal.

Eine Falle auf der Gemini-Seite: Google sagt, dass bei gesetztem `GOOGLE_API_KEY` und `GEMINI_API_KEY` der `GOOGLE_API_KEY` gewinnt. Ein alter Wert dort kann einen neuen Schlüssel defekt wirken lassen.

Um zu prüfen, ob die Variable existiert, ohne sie auszugeben, führe aus:

```bash
test -n "$GEMINI_API_KEY" && echo "set" || echo "missing"
```

Das beweist nur, dass die Variable nicht leer ist. Es beweist nicht, dass der Schlüssel gültig ist. Folge dafür dem Schnellstart des Anbieters, etwa [Get started with Claude](https://platform.claude.com/docs/en/get-started), mit einer sehr kleinen Anfrage. Installiere Bibliotheken in einer [virtuellen Python-Umgebung](@guide:python-venv), damit dein System sauber bleibt.

Den Schlüssel länger als eine Sitzung aufbewahren, eine `.env`-Datei verwenden, ihn aus Git heraushalten und mit einem Leak umgehen sind eigene Themen. Sie werden Schritt für Schritt in [API-Schlüssel sicher speichern](@guide:api-key-safety) behandelt. Lies das vor deinem ersten Commit.

## Wenn der erste Aufruf fehlschlägt

| Was du siehst | Wo du wahrscheinlich suchen solltest |
| --- | --- |
| Authentifizierungsfehler | Variable leer, falscher Name, überzähliges Leerzeichen, Schlüssel abgelaufen oder deaktiviert |
| Berechtigungsfehler | Rolle, Workspace oder Einschränkungen des Schlüssels |
| Fehler, der einen Workspace-Header nennt | Ein Claude-Schlüssel, der für die ganze Organisation gilt |
| Zu viele Anfragen | Rate-Limit oder Kontingent deiner Stufe |
| Meldung zu Abrechnung oder Guthaben | Abrechnungseinrichtung für dieses Projekt oder Konto |

Bei wiederholten Antworten „zu viele Anfragen“ sieh dir [429-Rate-Limits und Backoff](@guide:rate-limit-429) an. Wenn du um Hilfe bittest, schicke die Fehlerart und die Request-ID, niemals den Schlüssel.

## Zur Vertiefung

**Ein Schlüssel pro Zweck.** Getrennte Schlüssel für Tests und für alles Echte erlauben dir, einen abzuschalten, ohne den anderen zu beeinträchtigen. Anthropics [Artikel zu bewährten Verfahren](https://support.claude.com/en/articles/9767949-api-key-best-practices-keeping-your-keys-safe-and-secure) empfiehlt das, zusammen mit einem Blick auf die Nutzungs- und Protokollseiten.

**Werkzeuge von Drittanbietern.** Wer einen Schlüssel in die Website oder App eines anderen einfügt, ermöglicht diesem, auf dem eigenen Konto Geld auszugeben. Anthropic rät, das nur zu tun, wenn du dem Entwickler vertraust. Angebote von Fremden für kostenlose oder billige Schlüssel sind ein Grund, wegzugehen.

**Nie einen Schlüssel in einer App ausliefern.** Googles Anleitung sagt, Schlüssel nicht fest in Web- oder Mobil-Apps einzubauen. Setze deinen eigenen Server zwischen App und Anbieter.

**Erst schätzen, dann in Schleifen laufen lassen.** Ein Skript, das wiederholt versucht oder nach Zeitplan läuft, kann weit mehr verbrauchen als ein einzelner Test. Lerne, [wie Tokens gezählt werden](@guide:tokens) und warum [Agentenkosten wachsen](@guide:agent-cost). Setze das Ausgabenlimit, das dein Konto anbietet, bevor du etwas unbeaufsichtigt lässt.

**Entferne, was du nicht nutzt.** In der Claude Console kannst du einen Schlüssel deaktivieren, was rückgängig zu machen ist, oder löschen, was endgültig ist. Google rät, vor dem Deaktivieren eines alten Schlüssels, der noch in Betrieb ist, einen Ersatz zu erstellen und auszurollen. Ist ein Schlüssel durchgesickert, ist Tempo wichtiger als Verfügbarkeit.

## Häufige Fragen

### Ist ein Gemini-API-Schlüssel kostenlos?

Google beschreibt eine Gratisstufe mit begrenzten Modellen und Rate-Limits. Limits und Berechtigung können sich ändern, lies also die Abrechnungsseite deines Kontos, bevor du dich darauf verlässt.

### Enthält ein bezahltes Claude-Chat-Abo einen API-Schlüssel?

Die API wird getrennt von den bezahlten Chat-Abos abgerechnet. Schlüssel erstellst du in der Claude Console. Prüfe, ob dein Tarif API-Guthaben enthält.

### Ich habe das Fenster geschlossen, ohne den Claude-Schlüssel zu kopieren. Kann ich ihn noch einmal sehen?

Nein. Der vollständige Schlüssel wird einmal angezeigt. Lösche den unbenutzten und erstelle einen neuen.

### Kann ich denselben Schlüssel auf zwei Computern nutzen?

Technisch geht das, aber getrennte Schlüssel lassen sich leichter nachverfolgen und abschalten. Gib jeder Person einen eigenen Schlüssel.

### Soll ich meinen Schlüssel in einen Chatbot einfügen, um meinen Code zu debuggen?

Nein. Ersetze ihn durch einen Platzhalter. Hast du ihn schon eingefügt, erstelle einen neuen Schlüssel und lege den alten still.
