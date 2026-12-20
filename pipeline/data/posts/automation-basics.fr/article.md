---
id: video-automation-basics
title: Automatisez une tâche ennuyeuse, sans risque
description: Automatisez une tâche ennuyeuse, sans risque. Résumé par chapitre, chiffres sourcés et conseils à appliquer tout de suite.
date: 2026-12-20
order: 900
category: basics
flow: Choisir une tâche>Déclencheur et action>Contrôle et journal>Tester avec de fausses données>Un humain dit oui
glance: Vidéo=5:48, 8 chapitres|Sources=7 documents primaires|Vérifié le=2026-12-20
sources: Understand workflows / Build / n8n Docs|https://docs.n8n.io/build/understand-workflows;;Key concept glossary / n8n Docs|https://docs.n8n.io/key-concept-glossary;;Understand executions / Build / n8n Docs|https://docs.n8n.io/build/understand-workflows/understand-executions;;Pin and mock data / Build / n8n Docs|https://docs.n8n.io/build/work-with-data/pin-and-mock-data;;Handle errors gracefully / Build / n8n Docs|https://docs.n8n.io/build/flow-logic/handle-errors-gracefully;;Work with nodes / Build / n8n Docs|https://docs.n8n.io/build/understand-workflows/workflow-components/work-with-nodes;;Human-in-the-loop for tools / Build / n8n Docs|https://docs.n8n.io/build/integrate-ai/ai-examples/human-in-the-loop-for-tools
level: Débutant
verified: 2026-12-20
value: Companion to our own video: chapter timestamps, every number with a verified primary source, an expert layer and an FAQ.
format: video-walkthrough
opening: question
video: automatisez-une-tache-ennuyeuse-sans-risque
status: draft_post
---

Quelles trois étapes d'automatisation ne tournent jamais seules ? Envoyer, dépenser et supprimer. Ici, les trois attendent l'accord d'une personne.

Cette page accompagne la vidéo. En plus de la vidéo, vous trouverez les repères de chaque chapitre, un tableau des chiffres avec leurs sources, une partie plus technique et une FAQ.

{{video}}

À la main, vous y pensez, faites chaque étape et espérez. En automatique, un déclencheur démarre, des actions travaillent, un contrôle rend compte.

Toute automatisation sûre a donc trois parties : un déclencheur qui la lance, une action et un contrôle.

Le plan : choisir une petite tâche, ajouter déclencheur, action et contrôle, tester avec de fausses données, puis demander à un humain.

Ici, on planifie seulement, rien n'est construit. Une phrase et un stylo suffisent pour toute la vidéo.

## Partie 1 : Choisir une tâche

*Dans la vidéo : 0:33–1:14*

Étape un : commencer petit. Choisissez une tâche ennuyeuse et répétée que vous pouvez décrire en une seule phrase.

> Une tâche. Une phrase.

Une bonne première tâche a trois marques : elle se répète souvent, ses étapes ne changent pas, et une erreur se défait facilement.

- Se répète souvent
- Mêmes étapes à chaque fois
- Une erreur se défait vite

Deux idées inventées. Copier les réponses d'un formulaire chaque lundi est petit et sûr. Un robot qui rembourse des commandes, non.

| Commencer ici | Trop grand pour l'instant |
| --- | --- |
| Copier les nouvelles réponses | Répondre aux clients |
| Tourner chaque lundi | Rembourser des commandes |
| Facile à défaire | Difficile à défaire |

{{still:1}}

Copier des lignes, classer un rapport ou ranger une liste conviennent bien. Chacune se répète et se défait facilement.

- Copier des lignes
- Classer un rapport
- Ranger une liste

Écrivez-la maintenant avec trois blancs : quand ceci arrive, faire cela, et me dire le résultat.

1. Quand ceci arrive
2. Faire cela
3. Me dire le résultat

*Notre propre modèle, à adapter*

Par exemple : chaque lundi, copier les nouvelles réponses dans une feuille, et me dire combien de lignes ont bougé.

Si vous ne pouvez pas le dire en une phrase, c'est trop grand pour un premier essai. Réduisez-le.

> Trop long ? Trop grand.

## Partie 2 : Déclencheur et action

*Dans la vidéo : 1:14–2:12*

Étape deux : le déclencheur. La doc de n8n dit que les déclencheurs lancent un workflow en réponse à des événements précis.

> Qu'est-ce qui le lance ?

Et une règle de la même doc : tout workflow de production a besoin d'au moins un déclencheur. Sans déclencheur, rien ne tourne.

> **AU MOINS UN**: déclencheur par workflow de production ([source](https://docs.n8n.io/build/understand-workflows/workflow-components/work-with-nodes))

Il existe trois types courants de déclencheur : un calendrier à heures fixes, un webhook quand une requête arrive, ou l'interrogation.

- Calendrier : heures fixes
- Webhook : une requête arrive
- Interrogation : chercher du neuf

Notre exemple du lundi utilise un calendrier. Le lundi arrive, le déclencheur part, et le workflow démarre tout seul.

1. Le lundi arrive
2. Le déclencheur part
3. Le workflow démarre

*Un déclencheur calendrier*

Étape trois : l'action. Une action accomplit une tâche précise, comme récupérer des données, les modifier ou les envoyer.

> Un travail par étape.

Gardez le premier workflow petit : deux ou trois actions au plus. Moins d'étapes, moins d'endroits où ça casse.

> **2 OU 3**: actions pour un premier workflow (notre conseil) ([source](https://docs.n8n.io/build/understand-workflows/workflow-components/work-with-nodes))

Pensez en ligne droite : récupérer les nouvelles lignes, nettoyer les valeurs, puis les écrire dans la feuille.

1. Récupérer les lignes
2. Nettoyer les valeurs
3. Écrire dans la feuille

*Un nœud, un travail*

Chaque étape est un nœud, et chaque nœud fait un petit travail. Ainsi, vous voyez où un problème commence.

> Un nœud. Un travail.

Lire et copier sont sûrs. Envoyer, dépenser et supprimer changent le monde, et ne se défont pas toujours.

| Sûres | À risque |
| --- | --- |
| Lire une liste | Envoyer un message |
| Copier une valeur | Dépenser de l'argent |
| Écrire une note pour soi | Supprimer quoi que ce soit |

{{still:2}}

## Partie 3 : Contrôle et journal

*Dans la vidéo : 2:12–2:52*

Étape quatre : le contrôle. Une automatisation qu'on ne voit pas, on ne peut pas lui faire confiance.

> Qu'a-t-il fait ? Ça a marché ?

Dans n8n, un passage d'un workflow s'appelle une exécution. La doc la définit comme un seul passage.

> **EXÉCUTION**: un seul passage d'un workflow ([source](https://docs.n8n.io/key-concept-glossary))

À chaque passage, notez quatre choses : l'heure de départ, la fin, le nombre d'éléments touchés et ce qui a changé.

- Heure de départ
- Comment ça a fini
- Éléments touchés
- Ce qui a changé

La liste des exécutions peut montrer les passages d'un workflow, ou ceux de tous vos workflows.

| Un workflow | Tous les workflows |
| --- | --- |
| Ses propres passages | Chaque passage |
| Trouver un problème | Vue d'ensemble |

{{still:3}}

Quand un passage échoue, n8n peut lancer un workflow d'erreur. Il commence par un Error Trigger et peut vous alerter.

1. Un passage échoue
2. Le workflow d'erreur part
3. Vous recevez une alerte

*Vu dans la doc de n8n*

Un seul workflow d'erreur peut servir plusieurs workflows, donc une seule alerte peut tous les surveiller.

> **1 → PLUSIEURS**: un workflow d'erreur, plusieurs workflows ([source](https://docs.n8n.io/build/flow-logic/handle-errors-gracefully))

Le silence n'est pas un succès. Si vous n'entendez rien, ouvrez la liste des exécutions et regardez vous-même.

> Le silence n'est pas un succès.

## Partie 4 : Tester avec de fausses données

*Dans la vidéo : 2:52–3:42*

Étape cinq : tester avec de fausses données. Ne visez jamais de vrais clients ou de l'argent réel avec une nouvelle automatisation.

> D'abord des lignes factices.

Créez d'abord quelques lignes factices, avec trois cas bizarres : une valeur vide, un nom très long et un doublon.

- Une valeur vide
- Un nom très long
- Une ligne en double

n8n a une fonction pour cela : l'épinglage de données. Elle garde la sortie d'un nœud pour la réutiliser aux tests suivants.

> **ÉPINGLEZ**: réutiliser les données gardées en construisant ([source](https://docs.n8n.io/build/work-with-data/pin-and-mock-data))

Récupérez une fois, épinglez la sortie, puis réutilisez-la en construisant. Cela évite d'user les limites des services externes.

1. Récupérer une fois
2. Épingler la sortie
3. Réutiliser en construisant

*Économise les limites externes*

Voici une illustration : trois lignes factices, dont une cassée exprès. Lancez le test, puis lisez le résultat.

On attend deux lignes écrites et une signalée. Si les chiffres diffèrent, corrigez avant de toucher aux vraies données.

> **2 + 1**: écrites, signalée (test inventé) ([source](https://docs.n8n.io/build/work-with-data/pin-and-mock-data))

Une exécution manuelle, vous la lancez vous-même depuis l'éditeur. Une exécution de production démarre quand le déclencheur part.

| Exécution manuelle | Exécution de production |
| --- | --- |
| Vous appuyez sur le bouton | Le déclencheur part |
| Données épinglées permises | Données épinglées ignorées |
| Sûr à répéter | Effets réels |

{{still:4}}

Testez donc à la main d'abord. Ne publiez que si le faux essai donne exactement le résultat attendu.

> Faux essai d'abord. Puis publier.

## Partie 5 : Un humain dit oui

*Dans la vidéo : 3:42–4:21*

Étape six : un humain dit oui. Tout ce qui envoie, dépense ou supprime attend une personne, au début.

> Envoyer, dépenser, supprimer : demander.

Voici l'approbation dans le guide n8n : le workflow se met en pause, une personne voit l'action, puis approuve ou refuse.

1. Le workflow s'arrête
2. Une personne voit l'action
3. Approuver ou refuser

*Guide de relecture humaine de n8n*

{{still:5}}

Si la personne refuse, l'action est annulée. Rien ne part, et rien n'est dépensé.

> **REFUS = STOP**: une action refusée est annulée ([source](https://docs.n8n.io/build/integrate-ai/ai-examples/human-in-the-loop-for-tools))

Quelles étapes demandent un accord ? Quatre sortes : envoyer à d'autres, dépenser, supprimer ou écraser, et changer les accès.

- Envoyer à d'autres personnes
- Dépenser quoi que ce soit
- Supprimer ou écraser
- Changer les accès

Voici une demande d'approbation inventée. Elle dit exactement ce qui va se passer, puis attend d'approuver ou de refuser.

Le conseil du guide : commencer avec la relecture activée, puis réduire la supervision quand la confiance grandit. Au moindre doute, ajoutez l'approbation.

> Relecture d'abord.

## Partie 6 : Aller plus loin

*Dans la vidéo : 4:21–5:15*

Voyons plus en profondeur. Trois pièges attrapent la plupart des débutants : les données épinglées, les relances aveugles et trop de pouvoir.

Piège un : les données épinglées cachent le changement. La doc dit que la production les ignore et récupère des données fraîches.

- Le test passe
- La production les ignore
- Les vraies données diffèrent

Un test réussi sur des données épinglées peut donc échouer en réel. Désépinglez, puis retestez un petit échantillon réel, en lecture seule.

1. Désépingler
2. Petit échantillon réel
3. Retest en lecture seule

*Avant de publier*

Piège deux : une relance n'est pas une réparation. Le réglage Retry On Fail de n8n relance un nœud tant qu'il échoue.

> Relancer n'est pas réparer.

Relancer une lecture va bien. Relancer un envoi peut envoyer deux fois. C'est notre propre raisonnement, donc choisissez étape par étape.

| Relance sans risque | Relance risquée |
| --- | --- |
| Lire une liste | Envoyer un message |
| Récupérer une page | Créer un enregistrement |
| Vérifier un statut | Payer une facture |

{{still:6}}

Le réglage On Error permet à un nœud d'arrêter le workflow ou de continuer. Notre avis : les étapes à risque doivent s'arrêter.

- Arrêter le workflow
- Ou continuer
- À risque : arrêter

Piège trois : trop de pouvoir. Les identifiants sont des données d'authentification enregistrées qui permettent à un nœud d'atteindre un service.

> Moins d'accès, moins de risque.

Donnez à chaque workflow l'accès le plus étroit qui fait le travail, et ne collez jamais de clé dans une note.

1. Nommer le travail
2. Accorder seulement cela
3. Aucune clé dans les notes

*L'accès le plus étroit qui marche*

## Partie 7 : Dès maintenant, votre première automatisation est sûre

*Dans la vidéo : 5:15–5:48*

Prochain épisode : comment repérer les arnaques créées par IA.

> Suite : repérer les arnaques créées par IA

En résumé : choisir une petite tâche, un déclencheur, ajouter action et contrôle, tester avec de fausses données, et demander à un humain.

- Choisir une petite tâche
- Choisir un déclencheur
- Ajouter action et contrôle
- Tester avec de fausses données
- Un humain valide le risque

Essayez dès maintenant : écrivez une tâche ennuyeuse en une phrase, marquez l'étape à risque et ajoutez un contrôle humain.

1. Écrire la phrase
2. Marquer l'étape à risque
3. Ajouter un contrôle humain

*Dix minutes suffisent*

Trois étapes à risque : envoyer, dépenser et supprimer. La prochaine fois, aucune ne tourne sans qu'une personne dise oui.

> 3 étapes à risque. 0 sans accord.

## Pour aller plus loin

### Les chiffres de la vidéo et leurs sources

| Chiffre | Ce qu'il signifie | Source |
| --- | --- | --- |
| 2 OU 3 | actions pour un premier workflow (notre conseil) | [docs.n8n.io](https://docs.n8n.io/build/understand-workflows/workflow-components/work-with-nodes) |
| 1 → PLUSIEURS | un workflow d'erreur, plusieurs workflows | [docs.n8n.io](https://docs.n8n.io/build/flow-logic/handle-errors-gracefully) |
| 2 + 1 | écrites, signalée (test inventé) | [docs.n8n.io](https://docs.n8n.io/build/work-with-data/pin-and-mock-data) |

### Comment nous avons vérifié

Tous les liens de cette page ont été vérifiés automatiquement le 2026-12-20 : nous ne gardons que les liens qui renvoient HTTP 200 sur un domaine officiel (documentation, dépôts GitHub, articles scientifiques). Les chiffres sans source vérifiable sont exclus du tableau. La voix de cette vidéo est générée par IA et les images sont produites par du code ; les faits ont été vérifiés avec les sources liées. Les chiffres supposés sont des illustrations. Aucun locuteur natif n'a encore relu cette version française.

## À retenir

- Une tâche. Une phrase.
- Qu'est-ce qui le lance ?
- Qu'a-t-il fait ? Ça a marché ?
- D'abord des lignes factices.
- Envoyer, dépenser, supprimer : demander.
- Avant de publier

## Questions fréquentes

### Quelle différence entre À la main et Automatique ?

À la main, vous y pensez, faites chaque étape et espérez. En automatique, un déclencheur démarre, des actions travaillent, un contrôle rend compte.

### Quelle différence entre Commencer ici et Trop grand pour l'instant ?

Deux idées inventées. Copier les réponses d'un formulaire chaque lundi est petit et sûr. Un robot qui rembourse des commandes, non.

### Quelle différence entre Sûres et À risque ?

Lire et copier sont sûrs. Envoyer, dépenser et supprimer changent le monde, et ne se défont pas toujours.

### Quelle différence entre Un workflow et Tous les workflows ?

La liste des exécutions peut montrer les passages d'un workflow, ou ceux de tous vos workflows.

### Quelle différence entre Exécution manuelle et Exécution de production ?

Une exécution manuelle, vous la lancez vous-même depuis l'éditeur. Une exécution de production démarre quand le déclencheur part.
