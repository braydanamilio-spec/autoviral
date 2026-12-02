---
id: context
title: Fenêtre de contexte IA : la mémoire de travail
description: Fenêtre de contexte IA : ce qui la remplit, pourquoi les longues conversations se dégradent et comment la gérer avec ChatGPT, Claude ou Gemini.
date: 2026-11-19
order: 2
resource: context
related: tokens, caching, claude-code
---

Tu colles un long document dans un assistant IA, tu poses cinq questions, et vers la sixième les réponses commencent à dériver. Ou alors l'application t'annonce que la conversation est trop longue. La cause est presque toujours la même : la **fenêtre de contexte**. Comprendre la fenêtre de contexte d'une IA transforme une limite déroutante en quelque chose que tu peux gérer volontairement.

## Qu'est-ce que la fenêtre de contexte d'une IA ?

La fenêtre de contexte est la quantité maximale de texte, mesurée en [tokens](/fr/guides/quest-ce-quun-token-ia/), qu'un modèle peut prendre en compte en une seule fois. Imagine sa **mémoire de travail**, ou un bureau de taille fixe. Tout ce dont le modèle a besoin pour la réponse en cours doit tenir sur le bureau. Ce qui n'y tient pas lui est tout simplement invisible.

Un modèle de langage ne se souvient pas de toi d'une conversation à l'autre comme le ferait une personne. À chaque réponse, il reçoit de nouveau le texte utile en entrée, et la fenêtre de contexte est la limite de taille de cette entrée, additionnée de la réponse qu'il s'apprête à écrire.

## Qu'est-ce qui occupe la fenêtre ?

On croit souvent que seul ton dernier message compte. En réalité, la fenêtre contient généralement tout ceci :

- **Les instructions système**, définies par l'application ou par toi, par exemple « Tu es un tuteur bienveillant ».
- **Toute la conversation jusqu'ici**, tes messages comme les réponses précédentes du modèle.
- **Le matériel collé ou joint** : documents, code, tableurs, pages web, images.
- **Les résultats d'outils et de recherche** que l'application a récupérés pour toi.
- **La réponse en cours d'écriture**, qui a aussi besoin de place.

C'est pourquoi une conversation peut se passer très bien pendant dix tours, puis buter soudain sur la limite. Chaque tour s'ajoute au tas.

## Quelle est la taille des fenêtres de contexte ?

Les tailles ont beaucoup augmenté au fil des ans, de quelques milliers de tokens à des centaines de milliers et, pour certains modèles et certaines offres, environ un million ou plus. Elles varient selon le modèle et la formule, et elles changent souvent : consulte la documentation du modèle exact que tu utilises plutôt que de te fier à un chiffre lu dans un article. Pour donner un ordre de grandeur, 100 000 tokens correspondent à environ 75 000 mots anglais, soit un long chapitre de livre ou plusieurs longs rapports.

Une grande fenêtre est utile, mais elle n'a rien de magique.

## Que se passe-t-il quand tu atteins la limite ?

Les produits gèrent une fenêtre pleine de façons différentes :

1. **Ils refusent** et te demandent de raccourcir l'entrée ou d'ouvrir une nouvelle conversation.
2. **Ils suppriment les plus anciens messages** sans rien dire : le modèle oublie alors le début.
3. **Ils résument** les parties anciennes de la conversation et gardent le résumé à leur place.

Le deuxième cas explique une plainte très courante : « Il a oublié ce que je lui ai dit au début. » La consigne a probablement été expulsée de la fenêtre.

## Pourquoi les longues conversations se dégradent avant même la limite

Des chercheurs ont observé que les modèles peuvent exploiter moins fiablement une information enfouie au milieu d'entrées très longues, un phénomène souvent appelé « lost in the middle » (perdu au milieu). Même sans cet effet, une longue conversation est pleine de texte ancien, à moitié pertinent, qui rivalise d'attention avec ta question actuelle. Un contexte gigantesque peut aussi être plus lent et plus coûteux, puisqu'il faut traiter plus de tokens à chaque tour.

Une grande fenêtre ne signifie donc pas qu'il faille la remplir. Traite-la comme un budget.

## Comment gérer concrètement la fenêtre de contexte

### Place les consignes importantes là où elles seront vues

Énonce clairement ton objectif, tes contraintes et le format de sortie, et répète les règles clés dans un message ultérieur si la conversation est longue. Pour une tâche sur un long document, mets la question près du passage concerné, ou reformule-la à la fin.

### Repars de zéro quand le sujet change

Nouvelle tâche, nouvelle conversation. Tu ne perds rien d'important, et le modèle repart avec un bureau dégagé. Si tu as besoin de continuité, écris un court résumé des décisions prises et colle-le dans la nouvelle conversation.

### Résume au lieu de tout traîner

Demande au modèle : « Résume nos décisions, nos questions en suspens et nos contraintes en moins de 200 mots. » Puis ouvre une nouvelle conversation avec ce résumé. C'est de la compression de contexte manuelle, et cela marche dans n'importe quelle application.

### Envoie la tranche utile, pas le fichier entier

Si seul le chapitre 3 compte, colle le chapitre 3. Pour du code, partage la fonction et ses dépendances directes plutôt que tout le dépôt. Pour de très grandes collections de documents, pense à la [génération augmentée par récupération (RAG)](/fr/guides/rag-pour-debutants/), qui retrouve automatiquement les passages pertinents.

### Réutilise à moindre coût le contexte répété

Si tu envoies à chaque requête les mêmes longues instructions ou les mêmes documents de référence, le [prompt caching](/fr/guides/prompt-caching-explique/) peut réduire le coût et la latence de la partie répétée chez les fournisseurs qui le proposent.

### Garde en tête le budget de sortie

La réponse a aussi besoin de place. Si tu colles une entrée très longue et réclames une sortie très longue, le total peut dépasser la limite même si l'entrée seule y tient.

## Fenêtre de contexte et fonctions de mémoire

De nombreux assistants proposent désormais une fonction de « mémoire » qui conserve des informations sur toi d'une conversation à l'autre. C'est distinct de la fenêtre de contexte. Ces fonctions enregistrent certaines informations et les réinsèrent dans les conversations futures, ce qui consomme à nouveau une partie de la fenêtre à chaque fois. Elles ne donnent pas au modèle un rappel illimité. La fenêtre reste la limite stricte pour chaque réponse.

## Un modèle mental simple

Imagine un tableau blanc de taille fixe. À chaque tour, toi et l'application y écrivez. Quand il est plein, il faut effacer quelque chose ou prendre un nouveau tableau. Le modèle ne peut raisonner que sur ce qui est au tableau à cet instant. Ton rôle est de le garder propre : écrire ce qui compte, effacer ce qui ne compte pas, et placer les faits clés là où ils se repèrent facilement.

## À retenir

- La fenêtre de contexte est le nombre maximal de tokens qu'un modèle traite à la fois, entrée et sortie confondues.
- Instructions, historique, fichiers, résultats d'outils et réponse se partagent cet espace.
- Les longues conversations peuvent se dégrader avant d'atteindre la limite : garde-les ciblées.
- Résumés, conversations neuves, extraits ciblés et caching sont les principaux leviers.
- Les tailles de fenêtre changent souvent. Vérifie la documentation de ton modèle exact.

Notre checklist gratuite ci-dessous te donne une courte routine à suivre avant de coller un gros document ou de poursuivre une longue conversation.

## Questions fréquentes

### La fenêtre de contexte est-elle la même chose que la mémoire du modèle ?

À peu près : c'est la mémoire de travail à court terme du modèle pour la réponse en cours. Ce n'est pas un stockage à long terme. Les fonctions de mémoire de certaines applications forment une couche distincte, qui réinsère des informations enregistrées dans la fenêtre.

### Une plus grande fenêtre de contexte donne-t-elle toujours de meilleures réponses ?

Non. Une grande fenêtre permet d'inclure plus de matière, mais des entrées très longues peuvent être plus lentes, plus coûteuses et parfois moins fiables pour exploiter les détails situés au milieu. Un contexte ciblé l'emporte généralement.

### Pourquoi l'IA a-t-elle oublié ma première consigne ?

Soit la conversation a dépassé la fenêtre et les plus anciens messages ont été supprimés, soit la consigne s'est retrouvée noyée sous de nombreux messages ultérieurs. Reformule les règles clés et garde des conversations courtes.

### Comment savoir quelle part de la fenêtre j'ai utilisée ?

Certaines applications et API affichent la consommation. Sinon, estime avec la règle d'environ quatre caractères par token, ou utilise le compteur de tokens de ton fournisseur.

### Puis-je agrandir la fenêtre ?

Pas toi-même. C'est une propriété du modèle et parfois de ton offre. Tu peux en revanche l'utiliser plus efficacement ou choisir un modèle à plus grande fenêtre.
