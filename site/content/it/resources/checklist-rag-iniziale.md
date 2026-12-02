---
id: rag
title: Checklist iniziale per il RAG (da stampare)
description: Una checklist passo dopo passo per pianificare, costruire e testare il tuo primo progetto di retrieval-augmented generation (RAG).
date: 2026-11-22
---

## Decidere

- [ ] Il materiale è troppo grande per essere incollato in ogni prompt.
- [ ] Ho scelto un solo caso d'uso piccolo e reale (per esempio una FAQ o un manuale).
- [ ] So chi può vedere quali documenti (regole di accesso).

## Preparare la conoscenza

- [ ] Documenti raccolti e puliti (menu e duplicati rimossi).
- [ ] Divisi in chunk lungo titoli e paragrafi, con una piccola sovrapposizione.
- [ ] Ogni chunk conserva titolo e fonte, così può essere citato.
- [ ] Embedding creati con un solo modello di embedding, usato sia per i chunk sia per le domande.
- [ ] Chunk ed embedding archiviati in un indice (vector store o database con ricerca vettoriale).

## Rispondere

- [ ] L'embedding della domanda è calcolato con lo stesso modello.
- [ ] Recuperati i 3-5 chunk migliori (prova la ricerca ibrida per i termini esatti).
- [ ] Il prompt dice: rispondi solo in base ai passaggi, cita [n], di' se non hai trovato nulla.

## Testare

- [ ] 20 domande di prova con risposte note e pagine di origine.
- [ ] Ogni risultato segnato come corretto, parzialmente corretto o sbagliato.
- [ ] Per ogni errore ho annotato: problema di recupero o di generazione.
- [ ] Cambio una cosa alla volta: dimensione dei chunk, ricerca ibrida, re-ranking, prompt.

## Lancio

- [ ] Le fonti sono visibili agli utenti.
- [ ] Esiste un modo per segnalare una risposta sbagliata.
- [ ] Le vecchie versioni dei documenti sono rimosse o etichettate.
- [ ] Ho controllato le politiche sulla privacy di tutti i provider coinvolti.

## Prompt per la fase di generazione

```
Rispondi alla domanda usando solo i passaggi qui sotto.
Se i passaggi non contengono la risposta, di' che non l'hai trovata.
Dopo ogni affermazione, cita il numero del passaggio, per esempio [2].
```
