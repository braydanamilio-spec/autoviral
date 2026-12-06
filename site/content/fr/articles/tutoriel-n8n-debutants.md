---
id: n8n-tutorial-beginners
title: Tutoriel n8n pour débutants : votre 1er workflow
description: Tutoriel n8n pour débutants : comprenez déclencheurs, nœuds et identifiants, puis construisez pas à pas un workflow qui évite le copier-coller.
date: 2026-12-03
publish_at: 2026-12-03T10:00
order: 101
category: workflows
tags: n8n|automatisation|débutants
tagkeys: n8n|automation|beginners
flow: Déclencheur>Récupérer les données>Transformer>Envoyer>Tester puis publier
glance: Idée clé=un workflow est une chaîne de nœuds|Départ=un déclencheur (horaire, formulaire, message)|Réflexe=tester chaque nœud avant de publier
anchors: tutoriel n8n|n8n pour débutants|workflow n8n|automatiser avec n8n|premier workflow n8n
sources: Documentation n8n : premiers pas|https://docs.n8n.io/build-your-first-workflow;;Documentation n8n : les workflows|https://docs.n8n.io/build/understand-workflows;;Documentation n8n : hébergement|https://docs.n8n.io/deploy/host-n8n;;CNIL : déployer une IA générative|https://cnil.fr/fr/comment-deployer-une-ia-generative-la-cnil-apporte-de-premieres-precisions
related: agents, safety, automate-email-with-n8n, mcp, free-workflow
level: Débutant
format: mini-project
opening: myth
value: A copy-paste empty-data guard for the n8n Code node, a trigger decision table, a list of silent failure modes and a pre-publish checklist for a first workflow.
verified: 2026-12-02
---

**Idée reçue : l'automatisation serait réservée aux développeurs, un débutant ne devrait pas y toucher.** Le [tutoriel officiel du premier workflow](https://docs.n8n.io/build-your-first-workflow) construit un workflow fonctionnel à partir de nœuds posés sur un canevas, et un simple message planifié ne demande aucun code. Il faut en revanche une petite corvée aux règles claires et la patience de tester une étape à la fois. C'est le principe de ce mini-projet : un message hebdomadaire sur les ventes qui s'écrit tout seul, réalisable en une séance.

Comptez environ 30 à 60 minutes. C'est notre estimation de planification, pas une mesure, et elle suppose que vous disposez déjà d'une instance n8n (essai cloud ou copie auto-hébergée) et d'un tableur ou d'une API contenant quelques lignes d'exemple. Les boutons exacts peuvent changer avec le produit : gardez le tutoriel officiel ouvert à côté de cette page.

## Ce que vous allez construire

Chaque lundi à 8 h, un workflow lit la dernière ligne d'un tableur de ventes, écrit une phrase du type « Ventes de la semaine : 42 commandes » (le chiffre est purement illustratif) et vous l'envoie d'abord à vous, puis à votre équipe. Trois notions suffisent :

| Notion | Sens | Dans ce projet |
| --- | --- | --- |
| Déclencheur | Le premier nœud, ce qui lance une exécution : horaire, formulaire, webhook, message | Schedule Trigger, le lundi à 8 h |
| Nœud | Une tâche chacun : récupérer, transformer, envoyer, enregistrer. La sortie de l'un alimente le suivant | Lire le tableur, Edit Fields, envoyer le message |
| Exécution | Un passage enregistré ; les nœuds en échec sont identifiables | Le journal que vous lisez en cas de panne |

n8n convient quand vous répétez des étapes entre applications, que les règles sont claires et qu'une étape d'IA peut s'insérer au milieu. Il convient mal aux tâches qui demandent du jugement à chaque fois ou n'arrivent qu'une fois par an.

## Avant de commencer : cloud ou auto-hébergé

| Option | Utile pour | À savoir |
| --- | --- | --- |
| Cloud | Démarrage le plus rapide, pas de serveur à gérer | Le tutoriel officiel mentionne un essai gratuit ; vérifiez les tarifs et limites actuels |
| Auto-hébergé | Apprendre, projets personnels, maîtrise des données | Mises à jour, sauvegardes, sécurité et disponibilité sont à votre charge |

n8n décrit son édition Community comme gratuite à auto-héberger sous la Sustainable Use License, avec des limites sur l'usage commercial. La [FAQ sur la licence](https://docs.n8n.io/n8n-community-license/community-license/license-faq) précise que construire des automatisations pour des clients sur votre propre instance peut être acceptable, mais que laisser vos clients créer ou modifier eux-mêmes des workflows, ou proposer n8n comme service, est restreint. La page des [fonctions de l'édition Community](https://docs.n8n.io/deploy/host-n8n/community-edition-features/) liste ce qui est inclus. Les formules évoluent. Si les workflows manipulent des données de personnes, pensez aussi aux [repères de la CNIL sur le déploiement d'une IA générative](https://cnil.fr/fr/comment-deployer-une-ia-generative-la-cnil-apporte-de-premieres-precisions).

## Construisez-le : six étapes

### Étape 1 : écrire la corvée en phrases simples

À faire : écrivez « Chaque lundi à 8 h, lire la dernière ligne du tableur des ventes, écrire une phrase, l'envoyer. » Résultat attendu : une description de trois lignes que vous pourriez confier à un collègue. Si vous ne parvenez pas à l'écrire simplement, la corvée n'est pas prête à être automatisée.

### Étape 2 : ajouter le déclencheur

À faire : ajoutez un Schedule Trigger, réglez lundi à 8 h et vérifiez le fuseau horaire. Résultat attendu : l'exécution manuelle du nœud produit un élément avec des champs de date et d'heure, et le nœud affiche une coche verte.

### Étape 3 : lire les données

À faire : ajoutez un nœud pour votre service de tableur, ou un nœud HTTP Request si les données viennent d'une API. Connectez-le avec des identifiants saisis dans l'écran dédié de n8n, jamais collés dans un champ de nœud. Résultat attendu : l'exécution du nœud affiche vos lignes sous forme d'éléments que vous pouvez inspecter.

### Étape 4 : composer le message

À faire : ajoutez un nœud Edit Fields et construisez le texte avec des expressions qui insèrent les vraies valeurs. Si une expression devient pénible, utilisez le nœud Code ci-dessous. Résultat attendu : un élément contenant un champ `message` avec votre phrase.

### Étape 5 : ajouter l'action, vers vous seul

À faire : ajoutez un nœud qui envoie un message ou un e-mail et mettez-vous en destinataire. Résultat attendu : le message arrive et se lit bien. Ne passez à l'équipe qu'après quelques exécutions sans faute.

### Étape 6 : exécuter l'ensemble, puis publier

À faire : lancez une fois le workflow complet, puis publiez-le. D'après le tutoriel officiel, c'est la publication qui fait tourner la planification automatiquement. Résultat attendu : tous les nœuds verts, un message livré et une entrée d'exécution que vous pourrez rouvrir plus tard.

```javascript
// Nœud Code (« Run Once for All Items ») : construire le message du lundi
// Les noms de champs sont des exemples ; vérifiez la documentation du nœud Code pour votre version.
const rows = $input.all();                 // tous les éléments du nœud précédent
if (rows.length === 0) {
  throw new Error("Aucune ligne trouvée, vérifiez le tableur");  // échoue bruyamment, déclenche le workflow d'erreur
}
const latest = rows[rows.length - 1].json; // suppose que la ligne la plus récente est la dernière
return [{ json: { message: `Ventes de la semaine : ${latest.commandes} commandes` } }];
```

## Cela ne marche pas

Partez du symptôme, puis ouvrez l'exécution en échec et lisez quel nœud a cassé.

| Symptôme | Cause probable | Vérification ou correction |
| --- | --- | --- |
| La planification ne se déclenche jamais | Workflow non publié | Publiez-le ; un test manuel ne planifie rien |
| Se déclenche à la mauvaise heure | Fuseau horaire incohérent | Vérifiez le fuseau du workflow et de l'instance, surtout après le passage à l'heure d'été ou d'hiver |
| Le nœud de lecture ne renvoie rien | Mauvaise feuille, plage ou identifiants | Exécutez le nœud seul et inspectez sa sortie |
| Le message contient « undefined » | Le nom du champ dans l'expression ne correspond pas aux données | Ouvrez la sortie du nœud précédent et copiez le nom exact du champ |
| Exécution verte, message vide | Succès silencieux : rien ne validait l'entrée | Ajoutez un contrôle qui lève une erreur, comme dans le nœud Code ci-dessus |
| Deux messages envoyés | Une exécution en échec a été relancée | Ajoutez un indicateur « envoyé » ou une validation avant l'envoi |

## Facultatif : ajouter une étape d'IA avec prudence

Une fois le workflow de base en marche, une étape d'IA peut résumer un long texte, classer des messages en urgents ou normaux, extraire noms et dates, ou rédiger une réponse que vous relirez. Le tutoriel officiel mentionne un assistant n8n capable d'aider à décrire un workflow en langage courant. Les utilisateurs auto-hébergés devront peut-être disposer de leur propre compte chez un fournisseur d'IA : vérifiez les instructions actuelles. Gardez l'étape petite et contrôlable : demandez un format fixe, comme l'explique notre guide des [prompts efficaces](@guide:prompts), et placez une validation humaine avant tout ce qui atteint des clients. Pour voir où les automatisations deviennent des systèmes de décision, lisez le guide sur les [agents IA](@guide:agents).

Une automatisation agit sans que vous la regardiez : les erreurs se répètent. Commencez en lecture seule, avec des données de test, donnez aux identifiants la permission minimale, ajoutez une validation avant les actions irréversibles comme l'envoi à une liste, et ne collez jamais de secrets dans des prompts ou des captures d'écran. Notre guide pour [utiliser l'IA en sécurité](@guide:safety) approfondit le sujet, et l'explication du [MCP](@guide:mcp) montre comment donner des outils à un assistant via un protocole standard. Parcourez les [modèles de workflows](https://n8n.io/workflows/) pour trouver des idées, en lisant chacun avant de l'exécuter, et voyez notre [méthode de travail gratuite](@guide:free-workflow) si le budget est serré.

## Aller plus loin : rendre le workflow fiable

Un premier workflow qui tourne une fois ne prouve pas grand-chose. La vraie question : que se passe-t-il à la neuvième semaine, quand le tableur reçoit une ligne vide ou que l'API dépasse le délai ?

### Le workflow d'erreur, pas à pas

n8n documente un schéma de [workflow d'erreur](https://docs.n8n.io/flow-logic/error-handling). Créez un nouveau workflow dont le premier nœud est un **Error Trigger**, ajoutez un nœud qui vous prévient et enregistrez-le sous le nom « Gestion des erreurs ». Ouvrez le workflow à surveiller, allez dans Options puis Settings, et réglez **Error workflow** sur ce gestionnaire. Enregistrez. Quand le workflow surveillé échoue, le gestionnaire se lance, et un même gestionnaire peut servir plusieurs workflows. Selon la documentation, les données qu'il reçoit comprennent l'identifiant de l'exécution, le message d'erreur et le nom du workflow, avec une forme différente si c'est le déclencheur lui-même qui a échoué.

### La corvée vaut-elle l'automatisation ?

Hypothèses : 10 minutes par semaine à la main, 50 semaines travaillées, 2 heures pour construire et tester. Le travail manuel représente environ 500 minutes (8,3 heures) par an : le seuil de rentabilité tombe donc vers 12 semaines, avant maintenance. Si vous devez en plus corriger le workflow 15 minutes par mois, ajoutez 3 heures par an et le seuil passe à environ 19 semaines. Ce sont des hypothèses à remplacer par vos propres chiffres, pas des mesures.

### Identifiants et périmètre

Un seul identifiant administrateur partagé pour tout transforme un petit bogue en gros incident. Créez un identifiant étroit par workflow quand le service le permet.

**Quand ces conseils ne s'appliquent pas.** Pour une corvée annuelle, ou qui demande du jugement à chaque fois, une liste de contrôle vaut mieux qu'une automatisation. Et si votre usage est tourné vers des clients, c'est la FAQ de la licence, pas cet article, qui décide de ce que vous avez le droit de construire.

Envie de voir comment de simples automatisations deviennent des agents ? Téléchargez la [liste de contrôle sur les agents IA](@res:agents) et servez-vous-en pour choisir quelle corvée mérite un workflow en premier.

## À retenir

- n8n relie des applications avec un déclencheur suivi de nœuds, et chaque passage est une exécution que vous pouvez inspecter.
- Commencez par une petite corvée à règles claires et testez chaque nœud avant de publier.
- Envoyez d'abord à vous seul ; ne changez de destinataires qu'après des exécutions propres.
- Le cloud démarre plus vite ; l'auto-hébergement donne la maîtrise mais ajoute maintenance et règles de licence.
- Ajoutez l'IA par petites étapes contrôlables, avec une validation humaine avant toute action irréversible.

## Questions fréquentes

### n8n est-il gratuit ?

L'édition Community auto-hébergée est décrite par n8n comme gratuite sous sa Sustainable Use License, avec des limites sur l'usage commercial. Le produit cloud a ses propres formules et un essai. Consultez les pages actuelles de tarifs et de licence avant de vous engager.

### Faut-il savoir programmer pour utiliser n8n ?

Pas pour des workflows simples : vous reliez des nœuds sur un canevas. Certaines tâches utilisent des expressions ou de petits morceaux de code, plus faciles si vous connaissez un peu de programmation, mais beaucoup de workflows de débutant n'en demandent pas.

### n8n vaut-il mieux que les autres outils d'automatisation ?

Cela dépend de vos besoins. n8n est apprécié pour sa souplesse et la possibilité de l'auto-héberger, tandis que d'autres outils peuvent être plus simples pour des installations rapides sans maintenance. Testez votre cas dans la formule gratuite de chaque outil, si elle existe.

### Peut-on ajouter ChatGPT ou Claude à un workflow n8n ?

Oui, un workflow peut inclure des étapes d'IA via des nœuds dédiés ou des connexions d'API, selon le fournisseur et votre installation. Il faut généralement un compte ou une clé d'API du service d'IA. Consultez la documentation actuelle de n8n pour les intégrations prises en charge.

### Quelle différence entre automatisation et agent IA ?

Une automatisation suit des étapes que vous avez définies à l'avance. Un agent IA décide lui-même d'une partie de ses étapes pour atteindre un objectif. Un débutant gagne à commencer par des workflows fixes et à n'ajouter un comportement d'agent qu'avec des limites strictes et des validations.
