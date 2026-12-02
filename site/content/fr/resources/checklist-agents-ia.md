---
id: agents
title: Checklist de conception d'un agent IA (à imprimer)
description: Une checklist pour choisir entre un workflow et un agent, et pour lancer un premier agent IA en toute sécurité.
date: 2026-11-23
---

## Ai-je besoin d'un agent ?

- [ ] Un seul prompt ne peut pas faire le travail.
- [ ] Les étapes dépendent de ce qu'on trouve en chemin (sinon, utilise un workflow fixe).
- [ ] Le résultat peut être vérifié par des tests, des règles ou un humain.

## Définir la mission

- [ ] Un seul objectif étroit, avec une ligne d'arrivée claire.
- [ ] Des instructions écrites : objectif, outils autorisés, quoi faire en cas de doute.
- [ ] Une règle pour savoir quand s'arrêter et demander à un humain.

## Outils

- [ ] Commencer par des outils en lecture seule : chercher, lire, lister.
- [ ] Chaque outil a un nom clair, une description claire et une action petite et ciblée.
- [ ] Les messages d'erreur expliquent quoi essayer ensuite.
- [ ] Les outils d'écriture, d'envoi et de suppression sont ajoutés en dernier, voire jamais.

## Limites et sécurité

- [ ] Nombre maximal d'étapes, budget de tokens et délai d'expiration fixés.
- [ ] Validation humaine pour tout ce qui est irréversible ou coûteux.
- [ ] Le texte des pages web et des e-mails est traité comme des données, pas comme des instructions.
- [ ] Accès minimal aux fichiers, aux comptes et aux secrets.
- [ ] Journal complet des appels d'outils et des résultats.

## Tester et améliorer

- [ ] 10 à 20 exemples réels avec les résultats attendus.
- [ ] Suivi du taux de réussite, du coût par exécution et des types d'échec.
- [ ] Améliorer les outils et les instructions avant de choisir un modèle plus gros.

## Boucle

```
objectif -> le modèle décide -> l'outil s'exécute -> résultat renvoyé au modèle -> répéter jusqu'à la fin
```
