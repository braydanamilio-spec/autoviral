---
id: video-choosing-a-model
title: Choisir un modèle d'IA pour votre travail : un test de 5 cas, sans classement
description: Choisir un modèle d'IA pour votre travail : un test de 5 cas, sans classement. Résumé par chapitre, chiffres sourcés et conseils à appliquer tout de suite.
date: 2026-12-29
order: 900
category: basics
flow: Définir le travail>Tester avec cinq cas>Comparer sur quatre axes>Aller plus loin : outils, effort, dérive>Désormais, votre test choisit le modèle, pas le battage
glance: Vidéo=5:13, 6 chapitres|Sources=6 documents primaires|Vérifié le=2026-12-29
sources: Choosing the right model - Claude Platform Docs|https://platform.claude.com/docs/en/about-claude/models/choosing-a-model;;Model selection / OpenAI API|https://developers.openai.com/api/docs/guides/model-selection;;Define success criteria and build evaluations - Claude Platform Docs|https://platform.claude.com/docs/en/test-and-evaluate/develop-tests;;Model optimization / OpenAI API|https://developers.openai.com/api/docs/guides/model-optimization;;Data controls in the OpenAI platform|https://developers.openai.com/api/docs/guides/your-data;;Context windows - Claude Platform Docs|https://platform.claude.com/docs/en/build-with-claude/context-windows
level: Débutant
verified: 2026-12-29
value: Companion to our own video: chapter timestamps, every number with a verified primary source, an expert layer and an FAQ.
format: video-walkthrough
opening: question
video: choisir-un-modele-d-ia-pour-votre-travail
status: draft_post
---

Quel modèle d'IA est le meilleur ? Demandez à cinq personnes : cinq réponses, et aucune n'a testé votre travail.

Cette page accompagne la vidéo. En plus de la vidéo, vous trouverez les repères de chaque chapitre, un tableau des chiffres avec leurs sources, une partie plus technique et une FAQ.

{{video}}

Il y a deux façons de choisir. Un classement montre qui a gagné le test d'un autre. Une méthode montre qui gagne le vôtre.

Cette vidéo enseigne la méthode : un test de cinq cas, à lancer soi-même, sur deux candidats, pour un travail.

Ici, pas de noms de modèles ni de scores. Les deux changent à chaque nouveau modèle et se périment vite.

Le plan : définir le travail, tester cinq cas, comparer quatre axes, puis aller plus loin.

## Partie 1 : Définir le travail

*Dans la vidéo : 0:28–1:22*

Un guide officiel commence par une seule idée sur la façon de bien choisir un modèle.

> Un bon jeu d'évaluation est l'étape la plus importante.

Un bon jeu d'évaluation est l'étape la plus importante. Cette vidéo commence donc par le test, pas par le modèle.

> **TEST D'ABORD**: puis le modèle ([source](https://platform.claude.com/docs/en/about-claude/models/choosing-a-model))

Avant tout test, écrivez le travail sur une fiche. Quatre questions : qu'est-ce qui entre, qu'est-ce qui sort ?

- Qu'est-ce qui entre ?
- Qu'est-ce qui sort ?
- Qu'est-ce qui suffit ?
- À quelle fréquence ?

Puis deux autres : qu'est-ce qui suffit, et à quelle fréquence cela tourne-t-il ? Quatre lignes courtes suffisent.

1. Entrée
2. Sortie
3. Suffisant
4. Fréquence

*Une fiche par travail*

Une fiche en illustration. La tâche : résumer un e-mail de support. L'entrée : du texte collé.

Suffisant : trois phrases, rien d'inventé. Volume : environ quarante e-mails par jour, un chiffre supposé.

Aide-moi à écrire est trop vague pour être noté. Un e-mail en trois phrases, lui, se note.

| Vague | Testable |
| --- | --- |
| Aide-moi à écrire | 1 e-mail en 3 phrases |
| Aucune bonne réponse | Réussite ou échec net |
| Impossible de comparer | Même tâche pour tous |

{{still:1}}

Gardez un seul travail par test. Si vous en avez trois, lancez trois petits tests, chacun sur sa fiche.

> **1 TRAVAIL**: par test, pour un résultat net ([source](https://platform.claude.com/docs/en/about-claude/models/choosing-a-model))

Trois pièges à éviter : choisir sur une démo léchée, une réponse chanceuse, ou un score affiché.

- Une démo léchée
- Une réponse chanceuse
- Un score affiché

Chaque piège semble rapide, mais chacun cache la façon dont le modèle gère votre vrai travail.

> Rapide à choisir, aveugle à votre travail.

## Partie 2 : Tester avec cinq cas

*Dans la vidéo : 1:22–2:31*

La méthode tient en trois étapes : la fiche, les mêmes cinq cas réels, la même notation.

1. Fiche
2. 5 cas réels
3. Même notation

*Mêmes cas, même notation*

Lancez ensuite le test équitablement. Collez le même texte chez chaque candidat et notez les réglages utilisés.

Gardez chaque réponse dans un seul fichier, pour noter plus tard sans dépendre de la mémoire.

- Chaque réponse
- Un seul fichier
- Noter plus tard

Prenez des cas réels, pas des cas polis. Le guide dit de refléter la répartition réelle des tâches.

> Reflétez la répartition réelle de vos tâches.

Un échantillon fait pour impressionner est le mauvais. Vos cas quotidiens et brouillons sont le bon.

| Fait pour impressionner | Cas quotidiens |
| --- | --- |
| Propre et léché | Brouillon et réel |
| Cache les faiblesses | Montre les failles |

Une illustration pour choisir les cinq : trois cas typiques, un cas très difficile, un échec passé.

N'oubliez pas les cas limites. Le guide le dit clairement : pensez à inclure les cas limites.

> Pensez à inclure les cas limites.

Rendez la notation répétable avec des questions claires : bon format, bonne longueur, tout couvert, rien d'inventé.

- Bon format ?
- Bonne longueur ?
- Tout est couvert ?
- Du contenu inventé ?

Le guide conseille des questions notables automatiquement, et préfère beaucoup de questions à peu de questions corrigées à la main.

> **PLUS > MOINS**: plus de questions valent mieux que peu corrigées à la main ([source](https://platform.claude.com/docs/en/test-and-evaluate/develop-tests))

Cinq cas, c'est un début, pas une preuve. Un premier coup d'œil repère les gros écarts. Pour un gros enjeu, ajoutez-en.

| 5 cas | Plus de cas |
| --- | --- |
| Un premier coup d'œil | Image plus stable |
| Repère les gros écarts | Plus long |
| Pas une preuve | Utile pour les gros enjeux |

{{still:2}}

Un tableau illustratif. A réussit trois sur cinq. B en réussit quatre. C aussi quatre, mais lentement.

Gardez ce premier résultat comme référence. Le guide d'optimisation dit d'en établir une avant de changer vos consignes.

1. Premier résultat
2. Garder comme référence
3. Comparer les changements

*Établir une référence avant de changer*

## Partie 3 : Comparer sur quatre axes

*Dans la vidéo : 2:31–3:32*

Comparez maintenant sur quatre axes : qualité, vitesse, coût et confidentialité. Notez les quatre près de votre fiche.

- Qualité : taux de réussite
- Vitesse : temps d'attente
- Coût : par exécution
- Confidentialité : données

Capacités, vitesse et coût sont les critères officiels. La confidentialité est notre propre ajout à la liste.

| Critères officiels | Notre ajout |
| --- | --- |
| Capacités | Confidentialité |
| Vitesse |  |
| Coût |  |

{{still:3}}

Comptez aussi votre temps. Un guide conseille de comparer le temps passé à vérifier et à corriger.

> **VÉRIFIER + CORRIGER**: comptez votre temps, pas seulement la facture ([source](https://developers.openai.com/api/docs/guides/model-selection))

Une réponse bon marché à réécrire peut coûter plus cher. Le temps est un coût, même quand la facture est nulle.

> Le temps est un coût, même à zéro sur la facture.

La fréquence compte aussi. Un travail hebdomadaire n'a rien à voir avec un travail qui tourne toute la journée.

| Travail rare | Travail constant |
| --- | --- |
| Quelques exécutions | Tourne toute la journée |
| Qualité d'abord | Vitesse et coût s'additionnent |
| Coût à peine visible | Un choix plus léger peut gagner |

Une esquisse de coût supposée. Disons quarante exécutions par jour. Cherchez le prix par exécution, puis multipliez.

Le calcul est simple. L'important est de le faire avant de vous engager, avec vos propres chiffres.

1. Vos chiffres
2. Faire le calcul
3. Puis s'engager

*Les prix changent, vérifiez*

La confidentialité est un vrai axe. La page d'un fournisseur dit que les données API ne servent pas à l'entraînement par défaut.

> Lisez d'abord la page du fournisseur.

Cette page explique aussi la conservation des journaux. Lisez ces règles avant de coller du sensible, et notez la date.

- Sert à l'entraînement ?
- Journaux conservés comment ?
- La date de votre vérification

Vérifiez aussi la taille du contexte. La fenêtre de contexte est la mémoire de travail, et sa taille varie selon le modèle.

1. Entrée la plus longue
2. Taille de fenêtre
3. Ça tient ? Testez

*Cherchez la taille sur la page du fournisseur*

## Partie 4 : Aller plus loin : outils, effort, dérive

*Dans la vidéo : 3:32–4:42*

Mais plus grand n'est pas forcément mieux. Quand les tokens augmentent, dit la doc, la précision et le rappel se dégradent.

> Plus de contexte n'est pas forcément mieux.

La doc appelle cela le context rot. Testez donc avec votre vrai long texte, pas un court échantillon.

> **CONTEXT ROT**: la précision baisse quand les tokens augmentent ([source](https://platform.claude.com/docs/en/build-with-claude/context-windows))

Listez ce que le travail exige hors texte : images ou documents, outils ou actions, très long texte, mode plus rapide.

- Images ou documents ?
- Outils ou actions ?
- Une très longue entrée ?
- Un mode plus rapide ?

Il y a deux façons de démarrer. L'efficacité d'abord commence léger et monte en gamme au besoin. La capacité d'abord commence fort.

| Efficacité d'abord | Capacité d'abord |
| --- | --- |
| Démarrer léger | Démarrer au plus fort |
| Tester à fond | Régler la consigne |
| Monter en gamme au besoin | Optimiser ensuite |

{{still:4}}

Certains fournisseurs ajoutent un réglage d'effort. Il échange de l'intelligence contre vitesse et coût, dans un même modèle.

> Essayez l'effort avant de changer de modèle.

Un guide dit que régler l'effort est souvent un meilleur levier que changer de modèle, le plus gros changement.

| Changer de modèle | Régler l'effort |
| --- | --- |
| Le plus gros changement | Le plus petit changement |
| Tout retester | Relancer le même jeu |

L'autre guide donne une règle : choisissez le réglage le plus léger qui atteint votre niveau de qualité, et non le plus fort.

> **LE PLUS LÉGER**: réglage qui atteint encore votre seuil ([source](https://developers.openai.com/api/docs/guides/model-selection))

Vous pouvez aussi combiner des modèles. Un modèle moins cher fait le gros du travail, un plus fort tranche les cas difficiles.

1. Moins cher : gros volume
2. Cas durs montent
3. Plus fort : tranche

*La plupart des tokens au tarif bas*

Le guide cite deux schémas : exécutant et conseiller, ou orchestrateur et ouvriers. Ajoutez un second modèle seulement pour combler un manque.

- Exécutant + conseiller
- Orchestrateur + ouvriers
- Commencer avec un modèle

Restez si votre test enregistré passe encore. Changez si un candidat gagne sur vos cinq cas, ou égalise pour moins cher.

1. Ça passe ? Restez
2. Gagne sur 5 ? Changez
3. Égal, moins cher ? Changez

*Sinon, gardez ce qui marche*

Les résultats dérivent quand les modèles changent. À chaque nouveau modèle, le guide dit de revoir vos réglages.

| Aucun test enregistré | Vos 5 cas |
| --- | --- |
| La mémoire décide | Relancer le même jeu |
| Le battage décide | Comparer à la référence |
| On ignore ce qui a changé | Une décision prouvée |

## Partie 5 : Désormais, votre test choisit le modèle, pas le battage

*Dans la vidéo : 4:42–5:13*

Au prochain épisode : agents IA, l'IA qui agit.

> Ensuite : agents IA, l'IA qui agit

Pour résumer : écrire la fiche, tester cinq cas réels, comparer quatre axes, choisir le plus léger qui réussit.

1. Fiche
2. 5 cas réels
3. 4 axes
4. Le plus léger

*Une méthode, pas un classement*

{{still:5}}

À faire maintenant : écrivez votre fiche, puis lancez cinq cas réels sur deux candidats. Et gardez le jeu.

- Écrire la fiche
- Choisir 5 cas réels
- Lancer 2 candidats
- Garder pour la prochaine fois

Cinq personnes donnent cinq réponses, mais la prochaine fois vos cinq cas choisiront le modèle adapté à votre travail.

> 5 réponses, 1 test, 1 modèle pour votre travail.

## Pour aller plus loin

### Les chiffres de la vidéo et leurs sources

| Chiffre | Ce qu'il signifie | Source |
| --- | --- | --- |
| 1 TRAVAIL | par test, pour un résultat net | [platform.claude.com](https://platform.claude.com/docs/en/about-claude/models/choosing-a-model) |

### Comment nous avons vérifié

Tous les liens de cette page ont été vérifiés automatiquement le 2026-12-29 : nous ne gardons que les liens qui renvoient HTTP 200 sur un domaine officiel (documentation, dépôts GitHub, articles scientifiques). Les chiffres sans source vérifiable sont exclus du tableau. La voix de cette vidéo est générée par IA et les images sont produites par du code ; les faits ont été vérifiés avec les sources liées. Les chiffres supposés sont des illustrations. Aucun locuteur natif n'a encore relu cette version française.

## À retenir

- Un bon jeu d'évaluation est l'étape la plus importante.
- Mêmes cas, même notation
- Le temps est un coût, même à zéro sur la facture.
- Plus de contexte n'est pas forcément mieux.
- Ensuite : agents IA, l'IA qui agit

## Questions fréquentes

### Quelle différence entre Un classement et Une méthode ?

Il y a deux façons de choisir. Un classement montre qui a gagné le test d'un autre. Une méthode montre qui gagne le vôtre.

### Quelle différence entre Vague et Testable ?

Aide-moi à écrire est trop vague pour être noté. Un e-mail en trois phrases, lui, se note.

### Quelle différence entre Fait pour impressionner et Cas quotidiens ?

Un échantillon fait pour impressionner est le mauvais. Vos cas quotidiens et brouillons sont le bon.

### Quelle différence entre 5 cas et Plus de cas ?

Cinq cas, c'est un début, pas une preuve. Un premier coup d'œil repère les gros écarts. Pour un gros enjeu, ajoutez-en.

### Quelle différence entre Critères officiels et Notre ajout ?

Capacités, vitesse et coût sont les critères officiels. La confidentialité est notre propre ajout à la liste.
