---
id: automation
title: Planificateur de première automatisation : un exemple rempli à copier
description: Planifie ta première automatisation par IA sur une page. Vois le planificateur rempli pour un vrai exemple, avec le temps gagné, le prompt, les règles de sécurité et le plan de test.
date: 2026-11-28
updated: 2026-12-02
verified: 2026-12-02
format: worked-planner
tags: automatisation par IA | planification de workflow | première automatisation | n8n | automatisation d'e-mails | modèle de prompt
value: Un planificateur rempli de bout en bout pour une automatisation concrète, avec un calcul du temps gagné, un prompt fonctionnel et un plan de test à adapter.
image: /img/resources/first-automation-planner.svg
image_alt: Le planificateur de première automatisation rempli pour la boîte de réception d'une boutique : objectif, déclencheur, entrée, étape d'IA, sortie et responsable, le tout en brouillons uniquement avec relecture humaine.
---

Une bonne première automatisation fait gagner environ 40 minutes par semaine, ne touche à aucun argent et n'envoie jamais rien toute seule. Cette page montre le planificateur rempli pour un exemple, pour que tu voies à quoi ressemble du « bon » avant de remplir le tien.

![Le planificateur rempli pour la boîte de réception d'une boutique|Exemple : étiqueter et rédiger des brouillons de réponse, brouillons uniquement, une personne relit.](/img/resources/first-automation-planner.svg)

## L'exemple : la boîte de réception d'une boutique

Dana tient une petite boulangerie en ligne. Une boîte de réception partagée reçoit environ 25 e-mails par semaine, surtout « Où est ma commande ? », « Puis-je changer la date ? » et, de temps en temps, une réclamation. Elle passe environ 2 minutes sur chacun : lire, déterminer le type, rédiger une réponse. Cela fait environ 50 minutes par semaine.

**Hypothèses, énoncées pour que tu puisses les modifier :** 25 e-mails par semaine, 2 minutes chacun à la main, 10 minutes par semaine pour relire les brouillons. Temps gagné : 50 moins 10 = environ 40 minutes par semaine. Si ton volume est de 5 e-mails, le gain est faible et ce n'est pas un bon premier projet.

Cet exemple est inventé à des fins pédagogiques. Tes chiffres seront différents.

## Étape 1 : décris-la (remplie)

| Champ | Réponse de Dana |
| --- | --- |
| Objectif (une phrase) | Étiqueter chaque e-mail entrant de la boutique et enregistrer un brouillon de réponse, pour passer environ 40 minutes de moins par semaine. |
| Déclencheur (ce qui la lance, à quelle fréquence) | Un nouvel e-mail arrive dans la boîte partagée ; environ 25 par semaine. |
| Entrée (données exactes reçues) | Objet et texte du message. Aucune pièce jointe. Aucun détail de paiement. |
| Étape d'IA (ce qu'elle doit faire) | Choisir une étiquette (commande, réclamation, autre) et rédiger un court brouillon sur un ton aimable. |
| Sortie (où va le résultat) | Une étiquette sur l'e-mail et un brouillon enregistré dans la boîte. Rien n'est envoyé. |
| Responsable (qui relit) | Dana, chaque matin ; elle vérifie aussi 10 e-mails au hasard chaque semaine. |

**Pourquoi ça marche :** chaque case est assez précise pour qu'un inconnu puisse la construire. Si une case est vague, par exemple « gérer les e-mails des clients », la réalisation sera vague aussi. Pour vérifier : donne le tableau à un ami et demande-lui d'expliquer ce qui se passe quand un e-mail arrive. S'il se trompe, réécris la case.

## Étape 2 : est-ce une bonne première tâche ? (notée)

| Test | Vérification de Dana |
| --- | --- |
| Je la fais au moins une fois par semaine. | Oui, tous les jours. |
| Elle ne prend que quelques minutes à la main. | Oui, 2 minutes chacun. |
| Une erreur est facile à repérer et peu coûteuse à corriger. | Oui : une mauvaise étiquette se voit tout de suite, et les brouillons ne sont pas envoyés. |
| Je peux décrire à quoi ressemble un bon résultat. | Oui : bonne étiquette, poli, juste sur ce que demande l'e-mail. |
| C'est surtout du texte : résumer, étiqueter, rédiger ou extraire. | Oui. |
| Elle ne dépense pas d'argent, ne supprime pas de données et n'écrit pas aux clients automatiquement. | Oui : brouillons uniquement. |

Six oui, donc elle est validée. Un « non » est un signal, pas une interdiction. Si elle échoue au dernier test, repense-la (par exemple, rédiger un brouillon au lieu d'envoyer) jusqu'à ce qu'elle le passe.

## Étape 3 : le prompt (rempli)

Un bon prompt énonce le rôle et la tâche, liste les règles, y compris quoi faire en cas de doute, fixe le format de sortie et n'inclut que les données nécessaires.

```
You are an assistant for a small bakery's shared inbox.
Task: read one customer email and return a label and a draft reply.

Rules:
- Label must be exactly one of: order, complaint, other.
- Write the draft in a friendly, short tone, at most 90 words.
- Use only facts that are in the email. Do not invent order status,
  prices or delivery dates.
- If you are not sure of the label or what the customer wants,
  set label to "needs-attention" and leave the draft empty.

Output format (exactly these two lines):
LABEL: <label>
DRAFT: <text>

Email subject: {{subject}}
Email body: {{body}}
```

Note trois choix. L'étiquette « needs-attention » donne au modèle une sortie de secours au lieu de deviner. Le format fixe à deux lignes permet à une étape suivante de lire le résultat de façon fiable. Et seuls l'objet et le corps entrent : pas de carnet d'adresses des clients, pas de base de données des commandes.

## Étape 4 : sécurité (remplie)

- **Des brouillons, pas des envois :** l'outil de Dana enregistre des brouillons dans la boîte. Une personne appuie sur envoyer.
- **Permissions minimales :** la connexion peut lire la boîte partagée et créer des brouillons. Elle ne peut ni envoyer, ni supprimer, ni ouvrir d'autres dossiers.
- **Secrets dans des réglages sécurisés :** la clé d'API se trouve dans le coffre d'identifiants de l'outil, pas dans le prompt ni dans les notes du workflow.
- **Confidentialité vérifiée :** Dana a lu la documentation sur les données et la confidentialité du fournisseur d'IA et de l'outil d'automatisation, et a choisi le réglage d'entraînement en connaissance de cause. Les noms et adresses des clients sont de vraies données personnelles. Si tu traites les données d'autres personnes, voir [Usage sûr de l'IA](@res:safety).
- **Limites d'usage :** un plafond de dépenses mensuel et une limite d'exécutions par jour empêchent une boucle de faire grimper la facture.

## Étape 5 : test (rempli)

| Entrée de test | Ce que Dana attend |
| --- | --- |
| 10 e-mails d'exemple du mois dernier (noms retirés) | Les étiquettes correspondent aux siennes sur au moins 8 e-mails sur 10 |
| Un corps d'e-mail vide | Étiquette « needs-attention », pas de brouillon |
| Un fil transféré de 3 000 mots | Pas de plantage ; soit une étiquette, soit « needs-attention » |
| Un e-mail dans une autre langue | Une étiquette cohérente ou « needs-attention » |
| Un e-mail qui demande le remboursement de 500 | Étiquette « complaint » et un brouillon qui ne promet rien |

Ensuite, elle active les notifications d'erreur, s'assure que les éléments en échec atterrissent dans une étiquette « needs attention », et commence avec une poignée de vrais e-mails, pas tous. Le seuil de « 8 sur 10 » est son propre choix pour une tâche de brouillon à faibles enjeux. Choisis le tien avant de tester, pour ne pas déplacer les poteaux de but.

## Étape 6 : relecture (remplie)

Chaque semaine, Dana lit 10 e-mails au hasard avec leurs étiquettes et leurs brouillons. Si plus de deux sont faux, elle modifie le prompt ou met le workflow en pause. Elle garde aussi une courte note écrite du processus manuel : où sont les e-mails, comment elle les étiquette et ses réponses habituelles. Si l'outil tombe en panne, elle n'est pas bloquée.

## Erreurs courantes

- **Commencer trop gros :** un premier projet qui envoie, paie ou supprime t'apprendra la leçon à la dure. Commence par des brouillons.
- **Entrée vague :** « le message du client » n'est pas un champ. Nomme les données exactes.
- **Pas de sortie de secours pour le modèle :** sans « en cas de doute, dis-le », il devinera.
- **Tester seulement avec des données parfaites :** les vraies entrées sont vides, longues, impolies et bizarres.

## Pour aller plus loin

Traite le workflow comme un pipeline d'étapes dont une seule est une étape d'IA. Mets le travail déterministe (routage, filtres, mise en forme) dans du code ordinaire, et garde le modèle pour la tâche de langage. Les recommandations d'Anthropic sur la construction d'agents disent la même chose : préfère des workflows simples et composables aux systèmes autonomes complexes tant que tu n'as pas montré que tu as besoin de plus.

Deux habitudes paient tôt. Valide la sortie du modèle avant de l'utiliser : si l'étiquette n'est pas une valeur autorisée, envoie l'élément vers la liste « needs attention ». Et journalise chaque exécution (étiquette, heure, résultat) pour pouvoir mesurer le taux d'erreur. Dans n8n, des workflows d'erreur peuvent te prévenir des exécutions en échec.

**Quand ce conseil ne s'applique pas :** si l'e-mail contient des données réglementées, si un mauvais brouillon pourrait nuire à quelqu'un, ou si le volume est de moins de quelques éléments par semaine, un processus manuel ou une réponse type vaut mieux. Tout n'a pas besoin d'IA.

## Questions fréquentes

### Faut-il savoir coder pour construire ça ?

Non. Des outils visuels comme n8n, Zapier ou Make peuvent exécuter un déclencheur, une étape d'IA et une action de brouillon. Notre [tutoriel n8n](@guide:n8n-tutorial-beginners) en présente un.

### Quand puis-je la laisser envoyer automatiquement ?

Seulement après des semaines de brouillons exacts, pour des types de messages à faible risque, avec une limite de débit et un moyen simple de l'arrêter. Beaucoup d'équipes n'en ont jamais besoin.

## Sources

Dernière vérification : 2026-12-02.

- [Building effective agents (Anthropic)](https://www.anthropic.com/research/building-effective-agents)
- [Prompt engineering overview (Anthropic documentation)](https://docs.anthropic.com/en/docs/build-with-claude/prompt-engineering/overview)
- [Increase output consistency (Anthropic documentation)](https://docs.anthropic.com/en/docs/test-and-evaluate/strengthen-guardrails/increase-consistency)
- [Error handling (n8n documentation)](https://docs.n8n.io/flow-logic/error-handling/)

## Voir aussi

- L'automatisation par IA pour débutants
- [Tutoriel n8n pour débutants](@guide:n8n-tutorial-beginners)
- [Automatiser ses e-mails avec l'IA et n8n](@guide:automate-email-with-n8n)
- [Checklist d'usage sûr de l'IA](@res:safety)
- [Mieux écrire ses prompts](@guide:prompts)

## Checklist imprimable {#print}

### Étape 1 : décris-la

| Champ | Ta réponse |
| --- | --- |
| Objectif (une phrase) | |
| Déclencheur (ce qui la lance, à quelle fréquence) | |
| Entrée (données exactes reçues) | |
| Étape d'IA (ce qu'elle doit faire) | |
| Sortie (où va le résultat) | |
| Responsable (qui relit) | |

### Étape 2 : est-ce une bonne première tâche ?

- [ ] Je la fais au moins une fois par semaine.
- [ ] Elle ne prend que quelques minutes à la main.
- [ ] Une erreur est facile à repérer et peu coûteuse à corriger.
- [ ] Je peux décrire à quoi ressemble un bon résultat.
- [ ] C'est surtout du texte : résumer, étiqueter, rédiger ou extraire.
- [ ] Elle ne dépense pas d'argent, ne supprime pas de données et n'écrit pas aux clients automatiquement.

### Étape 3 : écris le prompt

- [ ] Le rôle et la tâche sont énoncés.
- [ ] Les règles sont listées, y compris « en cas de doute, dis-le ».
- [ ] Le format de sortie est fixé (par exemple, des champs nommés).
- [ ] Seules les données nécessaires sont incluses.

### Étape 4 : sécurité

- [ ] Les résultats sont enregistrés comme brouillons ou envoyés pour validation.
- [ ] Chaque connexion a les permissions minimales.
- [ ] Les mots de passe et les clés sont stockés dans des réglages sécurisés.
- [ ] J'ai vérifié les réglages de confidentialité de chaque outil concerné.
- [ ] Des limites d'usage sont définies.

### Étape 5 : test

- [ ] J'ai exécuté avec des données d'exemple, pas des données réelles.
- [ ] J'ai essayé des entrées normales, vides, très longues et inhabituelles.
- [ ] Les notifications d'erreur sont activées.
- [ ] Les éléments en échec vont dans une liste « needs attention ».
- [ ] J'ai commencé avec une poignée d'éléments réels.

### Étape 6 : relecture

- [ ] Je vérifierai un échantillon de sorties chaque semaine.
- [ ] J'ai gardé le processus manuel par écrit comme solution de repli.
