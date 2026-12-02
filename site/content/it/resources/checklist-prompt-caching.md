---
id: caching
title: Checklist del prompt caching (da stampare)
description: Una checklist prima del lancio per strutturare i prompt in modo che il testo ripetuto venga riutilizzato e i costi dell'IA restino bassi.
date: 2026-11-20
---

## Il caching è adatto a questo prompt?

- [ ] Lo stesso testo lungo (istruzioni, documenti, esempi) viene inviato molte volte.
- [ ] Le richieste arrivano abbastanza spesso da riutilizzare la cache prima che scada.
- [ ] Il prompt è più lungo della lunghezza minima memorizzabile del provider.

Se tutte e tre le condizioni sono vere, il caching probabilmente aiuta.

## Struttura

- [ ] Il contenuto stabile viene per primo: istruzioni, materiale di riferimento, esempi.
- [ ] Il contenuto variabile viene per ultimo: la domanda attuale dell'utente.
- [ ] Nessun timestamp, nome utente o ID casuale vicino all'inizio.
- [ ] Strumenti, esempi e documenti sono sempre nello stesso ordine.
- [ ] Evito piccole modifiche di formulazione nella parte stabile.

## Verifica

- [ ] Ho letto il report di utilizzo: scrittura in cache, lettura dalla cache e token di input normali.
- [ ] Le letture dalla cache sono sopra zero dalla seconda richiesta in poi.
- [ ] Se le letture sono zero, confronto due prompt consecutivi per trovare la prima differenza.

## Il prefisso in un'immagine

```
[ stabile ]   istruzioni di sistema
[ stabile ]   documenti di riferimento
[ stabile ]   esempi
[ variabile ] domanda attuale   <- solo questa parte è nuova
```

## Promemoria

- Prezzi, lunghezze minime e durate cambiano. Controlla la documentazione aggiornata del tuo provider.
- Il caching non cambia le risposte. Cambia il modo in cui l'input ripetuto viene elaborato e fatturato.
