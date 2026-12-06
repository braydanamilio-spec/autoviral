---
id: rag
title: Checklist de démarrage RAG (à imprimer)
description: Une checklist pas à pas pour planifier, construire et tester ton premier projet de génération augmentée par récupération (RAG).
date: 2026-11-22
---

## Décider

- [ ] Le matériel est trop volumineux pour être collé dans chaque prompt.
- [ ] J'ai choisi un cas d'usage petit et réel (par exemple une FAQ ou un manuel).
- [ ] Je sais qui peut voir quels documents (règles d'accès).

## Préparer la connaissance

- [ ] Documents rassemblés et nettoyés (menus et doublons retirés).
- [ ] Découpage en chunks selon les titres et les paragraphes, avec un léger chevauchement.
- [ ] Chaque chunk garde son titre et sa source pour pouvoir être cité.
- [ ] Embeddings créés avec un seul modèle d'embedding, utilisé pour les chunks comme pour les questions.
- [ ] Chunks et embeddings stockés dans un index (base de données vectorielle ou base classique avec recherche vectorielle).

## Répondre

- [ ] La question est convertie en embedding avec le même modèle.
- [ ] Les 3 à 5 meilleurs chunks sont récupérés (essaie la recherche hybride pour les termes exacts).
- [ ] Le prompt dit : réponds uniquement à partir des passages, cite [n], dis-le si tu ne trouves pas.

## Tester

- [ ] 20 questions de test avec réponses connues et pages sources.
- [ ] Chaque résultat noté : correct, partiellement correct ou faux.
- [ ] Pour chaque échec, j'ai noté : problème de récupération ou de génération.
- [ ] Je ne change qu'une chose à la fois : taille des chunks, recherche hybride, re-classement, prompt.

## Lancer

- [ ] Les sources sont visibles pour les utilisateurs.
- [ ] Il existe un moyen de signaler une mauvaise réponse.
- [ ] Les anciennes versions de documents sont retirées ou étiquetées.
- [ ] Les politiques de confidentialité de tous les fournisseurs concernés sont vérifiées.

## Prompt pour l'étape de génération

```
Réponds à la question en utilisant uniquement les passages ci-dessous.
Si les passages ne contiennent pas la réponse, dis que tu ne l'as pas trouvée.
Après chaque affirmation, cite le numéro du passage, par exemple [2].
```
