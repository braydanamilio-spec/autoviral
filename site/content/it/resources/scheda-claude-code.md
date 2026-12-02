---
id: claude-code
title: Scheda Claude Code per principianti (da stampare)
description: Passi della prima sessione, comandi con barra più usati, abitudini sicure e un modello di prompt per i compiti di programmazione.
date: 2026-11-24
---

## Prima sessione

- [ ] Il progetto è in un repository Git e ha un commit.
- [ ] Ho installato Claude Code seguendo le istruzioni ufficiali e aggiornate.
- [ ] L'ho avviato dalla cartella del progetto con `claude`.
- [ ] Ho chiesto prima una panoramica del progetto in sola lettura.
- [ ] Ho eseguito `/init` e modificato il CLAUDE.md generato.
- [ ] Ho fatto una piccola modifica e ho riletto il diff.

## Comandi (digita `/help` per l'elenco aggiornato)

| Comando | Uso |
| --- | --- |
| `/help` | Elenca i comandi |
| `/init` | Crea un CLAUDE.md iniziale |
| `/clear` | Riparte da zero per un nuovo compito |
| `/compact` | Riassume una sessione lunga |
| `/model` | Sceglie un modello |

## Modello di prompt per il codice

```
Obiettivo: [che cosa deve funzionare]
Sintomo o contesto: [che cosa succede ora]
File: [percorsi rilevanti]
Limiti: [che cosa non toccare]
Verifica: [quali test o comandi eseguire]
```

Per i lavori grandi aggiungi: "Proponi prima un piano. Per ora non modificare nulla."

## Sicurezza

- [ ] Commit prima delle modifiche importanti; branch separato per gli esperimenti.
- [ ] Leggo ogni comando prima di approvarlo, soprattutto cancellazioni, sudo e installazioni.
- [ ] Nessun segreto nei file che lo strumento può leggere; uso variabili d'ambiente.
- [ ] Eseguo i test e leggo `git diff` prima del commit.
- [ ] Attenzione al testo non attendibile di issue e pagine web.

## Contesto sempre snello

- [ ] `/clear` tra compiti che non c'entrano l'uno con l'altro.
- [ ] `/compact` quando un lavoro lungo ha una cronologia ingombrante.
- [ ] CLAUDE.md breve e accurato.

Comandi e funzioni cambiano. La documentazione ufficiale è la fonte di verità.
