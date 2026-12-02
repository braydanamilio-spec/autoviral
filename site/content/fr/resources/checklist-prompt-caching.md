---
id: caching
title: Checklist du prompt caching (à imprimer)
description: Une checklist avant mise en production pour structurer tes prompts, réutiliser le texte répété et réduire tes coûts d'IA.
date: 2026-11-20
---

## Le caching convient-il à ce prompt ?

- [ ] Le même long texte (instructions, documents, exemples) est envoyé de nombreuses fois.
- [ ] Les requêtes arrivent assez souvent pour réutiliser le cache avant son expiration.
- [ ] Le prompt dépasse la longueur minimale que le fournisseur accepte de mettre en cache.

Si les trois points sont vrais, le caching a de bonnes chances de t'aider.

## Structure

- [ ] Le contenu stable vient en premier : instructions, documents de référence, exemples.
- [ ] Le contenu variable vient en dernier : la question en cours de l'utilisateur.
- [ ] Aucun horodatage, prénom d'utilisateur ou identifiant aléatoire en haut du prompt.
- [ ] Les outils, les exemples et les documents sont toujours dans le même ordre.
- [ ] J'évite les petites retouches de formulation dans la partie stable.

## Vérification

- [ ] J'ai lu le rapport de consommation : écriture du cache, lecture du cache et tokens d'entrée normaux.
- [ ] Les lectures du cache sont supérieures à zéro dès la deuxième requête.
- [ ] Si les lectures sont à zéro, je compare deux prompts consécutifs pour trouver la première différence.

## Schéma du préfixe

```
[ stable ]   instructions système
[ stable ]   documents de référence
[ stable ]   exemples
[ variable ] question en cours   <- seule cette partie est nouvelle
```

## Rappels

- Les prix, les longueurs minimales et les durées de vie changent. Consulte la documentation actuelle de ton fournisseur.
- Le caching ne change pas les réponses. Il change la façon dont l'entrée répétée est traitée et facturée.
