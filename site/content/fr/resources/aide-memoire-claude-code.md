---
id: claude-code
title: Aide-mémoire Claude Code pour débutants (imprimable)
description: Étapes de la première session, commandes slash courantes, réflexes de sécurité et modèle de prompt pour les tâches de code.
date: 2026-11-24
---

## Première session

- [ ] Mon projet est dans un dépôt Git et un commit a été fait.
- [ ] J'ai installé Claude Code avec les instructions officielles en vigueur.
- [ ] Je l'ai lancé depuis le dossier du projet avec `claude`.
- [ ] J'ai d'abord demandé une vue d'ensemble du projet, en lecture seule.
- [ ] J'ai lancé `/init` et corrigé le CLAUDE.md généré.
- [ ] J'ai fait une petite modification et relu le diff.

## Commandes (tape `/help` pour la liste à jour)

| Commande | Usage |
| --- | --- |
| `/help` | Lister les commandes |
| `/init` | Créer un CLAUDE.md de départ |
| `/clear` | Repartir propre pour une nouvelle tâche |
| `/compact` | Résumer une longue session |
| `/model` | Choisir un modèle |

## Modèle de prompt pour le code

```
Objectif : [ce qui doit fonctionner]
Symptôme ou contexte : [ce qui se passe actuellement]
Fichiers : [chemins concernés]
Limites : [ce qu'il ne faut pas toucher]
Vérification : [quels tests ou commandes lancer]
```

Pour les gros chantiers, ajoute : « Propose d'abord un plan. Ne modifie encore rien. »

## Sécurité

- [ ] Commit avant les gros changements ; une branche pour les expériences.
- [ ] Lire chaque commande avant de l'approuver, surtout suppression, sudo et installations.
- [ ] Aucun secret dans les fichiers lisibles par l'outil ; utiliser des variables d'environnement.
- [ ] Lancer les tests et lire `git diff` avant de faire un commit.
- [ ] Se méfier du texte non fiable venant de tickets et de pages web.

## Garder un contexte léger

- [ ] `/clear` entre deux tâches sans rapport.
- [ ] `/compact` quand une longue tâche a un historique volumineux.
- [ ] Garder CLAUDE.md court et exact.

Les commandes et les fonctionnalités changent. La documentation officielle fait foi.
