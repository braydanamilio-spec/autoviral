---
id: tokens
title: Fiche aide-mémoire sur les tokens (à imprimer)
description: Une page avec les règles empiriques sur les tokens, un tableau des tailles et une liste de 10 points pour consommer moins de tokens.
date: 2026-11-18
---

## Ce qu'est un token

- Un token (jeton) est un morceau de texte : un mot, une partie de mot, un signe de ponctuation ou un bout de code.
- Les tokens d'entrée (ce que tu envoies) et les tokens de sortie (ce que le modèle écrit) sont tous deux comptés.
- Fenêtre de contexte = le nombre maximal de tokens qu'un modèle peut traiter dans une conversation, entrée et sortie confondues.

## Règles empiriques (texte anglais)

| Élément | Tokens approximatifs |
| --- | --- |
| 1 token | environ 4 caractères ou 0,75 mot |
| 100 mots | 130 à 140 |
| 1 page (500 mots) | 650 à 700 |
| 1 000 mots | 1 300 à 1 400 |

Les autres langues (dont le français), le code et les données très mises en forme demandent en général plus. Pour des chiffres exacts, utilise le compteur de tokens de ton fournisseur.

## Checklist d'économies

- [ ] J'ouvre une nouvelle conversation quand le sujet change.
- [ ] Je demande un format et une longueur de sortie précis.
- [ ] Je ne colle que la partie pertinente d'un document.
- [ ] J'ai retiré les signatures, les en-têtes répétés et le texte superflu.
- [ ] J'ai remplacé les longues explications par une courte liste à puces.
- [ ] Je réutilise les consignes stables grâce au prompt caching quand mon fournisseur le propose.
- [ ] J'utilise un modèle plus petit pour les tâches simples.
- [ ] J'ai vérifié le vrai décompte de tokens pour les tâches importantes ou coûteuses.
- [ ] Je sais que le raisonnement et les résultats d'outils peuvent ajouter des tokens.
- [ ] J'ai demandé au modèle de résumer les longs échanges avant de continuer.

## À garder en tête

Moins de tokens, mais de meilleurs tokens : un prompt ciblé coûte généralement moins cher et donne une meilleure réponse.
