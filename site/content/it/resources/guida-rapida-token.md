---
id: tokens
title: Guida rapida ai token IA (da stampare)
description: Una pagina con regole pratiche sui token, una tabella di dimensioni e una checklist di 10 punti per consumare meno token.
date: 2026-11-18
---

## Cos'è un token

- Un token è un frammento di testo: una parola, parte di una parola, un segno di punteggiatura o un pezzo di codice.
- Vengono contati sia i token di input (quelli che invii) sia i token di output (quelli che il modello scrive).
- Finestra di contesto = il massimo di token che un modello può gestire in una conversazione, input e output insieme.

## Regole pratiche (testo inglese)

| Elemento | Token approssimativi |
| --- | --- |
| 1 token | circa 4 caratteri o 0,75 parole |
| 100 parole | da 130 a 140 |
| 1 pagina (500 parole) | da 650 a 700 |
| 1.000 parole | da 1.300 a 1.400 |

Altre lingue, codice e dati molto formattati richiedono di solito di più. Per numeri esatti usa il contatore di token del tuo provider.

## Checklist del risparmio

- [ ] Apro una nuova chat quando cambia l'argomento.
- [ ] Chiedo un formato e una lunghezza precisi per l'output.
- [ ] Incollo solo la parte rilevante di un documento.
- [ ] Ho tolto firme, intestazioni ripetute e testo di rito.
- [ ] Ho sostituito le spiegazioni lunghe con un breve elenco puntato.
- [ ] Riutilizzo le istruzioni stabili con il prompt caching quando il mio provider lo supporta.
- [ ] Uso un modello più piccolo per i compiti semplici.
- [ ] Ho controllato il conteggio reale dei token per i lavori importanti o costosi.
- [ ] So che ragionamento e risultati degli strumenti possono aggiungere token.
- [ ] Ho chiesto al modello di riassumere le conversazioni lunghe prima di proseguire.

## Da ricordare

Meno token, ma migliori: un prompt mirato di solito costa meno e dà una risposta migliore.
