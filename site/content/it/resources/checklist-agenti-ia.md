---
id: agents
title: Checklist per progettare agenti IA (da stampare)
description: Una checklist per scegliere tra workflow e agente e per lanciare in sicurezza il tuo primo agente di intelligenza artificiale.
date: 2026-11-23
---

## Mi serve davvero un agente?

- [ ] Un singolo prompt non basta a fare il lavoro.
- [ ] I passaggi dipendono da ciò che si trova lungo la strada (altrimenti usa un workflow fisso).
- [ ] Il risultato può essere verificato da test, regole o una persona.

## Definire il lavoro

- [ ] Un solo obiettivo ristretto con un traguardo chiaro.
- [ ] Istruzioni scritte: obiettivo, strumenti consentiti, cosa fare nei casi dubbi.
- [ ] Una regola per quando fermarsi e chiedere a una persona.

## Strumenti

- [ ] Parto da strumenti di sola lettura: cerca, leggi, elenca.
- [ ] Ogni strumento ha un nome e una descrizione chiari e un'azione piccola e mirata.
- [ ] I messaggi di errore spiegano cosa provare dopo.
- [ ] Gli strumenti per scrivere, inviare e cancellare vengono aggiunti per ultimi, se proprio servono.

## Limiti e sicurezza

- [ ] Fissati numero massimo di passaggi, budget di token e timeout.
- [ ] Approvazione umana per tutto ciò che è irreversibile o costoso.
- [ ] Il testo di pagine web ed email è trattato come dato, non come istruzione.
- [ ] Accesso minimo a file, account e segreti.
- [ ] Registro completo delle chiamate agli strumenti e dei risultati.

## Testare e migliorare

- [ ] Da 10 a 20 esempi reali con risultati attesi.
- [ ] Monitoro tasso di successo, costo per esecuzione e tipi di fallimento.
- [ ] Miglioro strumenti e istruzioni prima di scegliere un modello più grande.

## Il ciclo

```
obiettivo -> il modello decide -> lo strumento gira -> risultato al modello -> ripeti finché ha finito
```
