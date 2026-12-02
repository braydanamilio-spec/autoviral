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
related: agents, safety, mcp, free-workflow
level: Débutant
value: A copy-paste empty-data guard for the n8n Code node, a trigger decision table, a list of silent failure modes and a pre-publish checklist for a first workflow.
verified: 2026-12-02
---

Chaque lundi matin, Camille ouvre le même tableur, copie la même ligne de chiffres, la colle dans un autre fichier, puis envoie un message à son équipe pour dire que c'est fait. Cela prend vingt minutes, rien de grave, mais elle le fait depuis des mois. Un jour, un collègue lui montre un petit schéma avec quatre cases reliées par des flèches. Le lundi suivant, la ligne se copie toute seule et le message part sans elle. Ce schéma, c'était un workflow construit avec n8n.

Ce **tutoriel n8n pour débutants** vous guide dans la même direction : comprendre le vocabulaire (déclencheur, nœud, identifiant, exécution), choisir où faire tourner l'outil, puis construire votre premier workflow en gardant de bons réflexes de test et de sécurité. Aucune ligne de code n'est nécessaire pour démarrer, et vous pourrez ajouter de l'IA plus tard si le besoin se présente.

## Qu'est-ce que n8n, concrètement ?

n8n est un outil d'automatisation visuel. Vous dessinez sur un canevas une suite d'étapes : « quand ceci arrive, récupère cela, transforme-le, envoie-le là-bas ». La [documentation officielle de n8n](https://docs.n8n.io/build/understand-workflows) définit un workflow comme un ensemble de nœuds reliés entre eux pour automatiser un processus. Vous pouvez en créer un de zéro ou partir d'un modèle.

Le principe est le même que celui d'une chaîne de montage : chaque poste fait une seule chose et passe le résultat au suivant. Ce qui distingue n8n de beaucoup d'outils comparables, c'est la possibilité de l'héberger vous-même et de brancher des étapes d'IA au milieu du parcours. C'est aussi ce qui en fait un bon terrain d'entraînement avant de s'intéresser aux [agents IA](@guide:agents), qui décident eux-mêmes des étapes à suivre.

Une précision d'emblée : n8n automatise des tâches claires et répétitives. Si vous devez vous-même hésiter à chaque fois sur ce qu'il faut faire, ce n'est probablement pas un bon candidat pour un premier workflow.

## Le vocabulaire à connaître avant de commencer

Quatre mots reviennent tout le temps. Les maîtriser vous évitera la moitié des blocages.

| Terme | Ce que c'est | Exemple |
| --- | --- | --- |
| **Déclencheur (trigger)** | La première étape, celle qui lance le workflow | Un horaire, l'envoi d'un formulaire, l'arrivée d'un message |
| **Nœud (node)** | Une étape qui fait un seul travail | Lire un tableur, appeler une API, modifier des champs |
| **Identifiant (credential)** | L'accès enregistré à un service externe | La connexion à votre compte de messagerie |
| **Exécution (execution)** | Une passe complète du workflow | Celle de lundi 9 h, réussie ou en erreur |

Les nœuds s'exécutent dans l'ordre, et la sortie de l'un devient l'entrée du suivant. D'après la [documentation de prise en main](https://docs.n8n.io/build-your-first-workflow), un nœud « HTTP Request » appelle une adresse web et renvoie ses données, tandis qu'un nœud de modification de champs permet de créer ou transformer des valeurs avec des expressions qui insèrent des données en direct.

## Où faire tourner n8n : Cloud ou auto-hébergé ?

Vous avez deux grandes familles d'options, détaillées dans la [documentation d'hébergement](https://docs.n8n.io/deploy/host-n8n) :

- **n8n Cloud** : un service hébergé, avec un essai gratuit à l'inscription. C'est le plus simple pour un premier tutoriel, car il n'y a rien à installer.
- **Auto-hébergé** : vous faites tourner n8n sur votre machine ou sur un serveur, par exemple avec Docker. Sans clé de licence, l'installation fonctionne en édition Community gratuite, selon la documentation. Vous gardez la main sur vos données, mais vous devez aussi gérer les mises à jour, les sauvegardes et la sécurité.

Les tarifs, les limites d'exécutions et les conditions de licence changent : consultez les pages officielles avant de choisir, et n'engagez pas d'abonnement sur la foi d'un article de blog, y compris celui-ci. Pour apprendre, l'essai Cloud suffit largement (vérifié dans la documentation le 2 décembre 2026).

## Votre premier workflow, pas à pas

Reprenons l'histoire de Camille : chaque lundi, lire une ligne d'un tableur, la mettre en forme et prévenir l'équipe. Voici la démarche, que vous adapterez à votre cas.

1. **Écrivez la tâche en une phrase.** « Chaque lundi à 8 h, lire la dernière ligne du tableur, en faire un message et l'envoyer à l'équipe. » Si la phrase est floue, le workflow le sera aussi.
2. **Créez un nouveau workflow** et ajoutez un déclencheur. Pour une tâche hebdomadaire, choisissez le déclencheur de type horaire (Schedule Trigger) et réglez le jour et l'heure. La documentation de prise en main utilise justement un horaire quotidien à 8 h comme exemple.
3. **Ajoutez un nœud de lecture.** Choisissez le nœud correspondant à votre tableur ou à votre source de données, puis créez l'identifiant demandé en suivant les instructions affichées. n8n vous guide pour autoriser l'accès.
4. **Lancez cette étape seule** avec l'action « Execute step ». Vous voyez alors la sortie du nœud, ce qui permet de vérifier que les bonnes colonnes remontent.
5. **Ajoutez un nœud de transformation** (par exemple Edit Fields) pour construire le texte du message avec les valeurs lues.
6. **Ajoutez le nœud d'envoi** : messagerie, outil de discussion d'équipe ou autre, selon vos usages.
7. **Testez le tout** avec « Execute workflow ». Une coche verte sur chaque nœud indique qu'il a réussi.
8. **Publiez.** Dans la documentation, la publication active le workflow : le déclencheur se met à lancer l'exécution tout seul, sans vous.

Prenez l'habitude de tester après chaque ajout plutôt qu'à la fin. Une erreur repérée au troisième nœud se corrige en deux minutes ; la même erreur découverte après huit nœuds demande de tout reprendre.

### Utiliser les données d'un nœud dans le suivant

C'est le geste qui déroute le plus au début. Dans un champ de texte, vous pouvez insérer une valeur issue d'un nœud précédent à l'aide d'une expression. La documentation donne l'exemple d'une expression qui lit un champ de la donnée entrante. Le plus simple pour débuter est de passer par l'interface : faites glisser le champ voulu depuis la colonne de gauche vers le champ de destination, et laissez n8n écrire l'expression pour vous.

## Ajouter un peu d'IA au workflow

Une fois la mécanique comprise, on peut insérer une étape d'IA : résumer un message entrant, classer un e-mail par thème, reformuler un texte brouillon. n8n propose des nœuds pour brancher des modèles de langage. Les noms exacts et les options évoluent, donc regardez la liste des nœuds disponibles dans votre version.

Quelques repères pour que cela reste fiable :

- Donnez à l'IA **une seule tâche précise** par nœud, avec un [prompt clair](@guide:prompts) et un format de réponse attendu.
- Gardez une étape humaine pour tout ce qui part vers l'extérieur : un brouillon à valider vaut mieux qu'un envoi automatique à vos clients.
- Rappelez-vous qu'un modèle peut produire une réponse fausse mais convaincante. Notre guide sur les [hallucinations](@guide:hallucination) explique comment s'en protéger.
- Quand l'IA a besoin d'outils, de plus en plus de services passent par le protocole décrit dans l'article sur [MCP](@guide:mcp).

## Les erreurs classiques des débutants

- **Vouloir tout automatiser d'un coup.** Commencez par un workflow de trois nœuds. Vous l'enrichirez ensuite.
- **Publier sans tester avec de vraies données.** Un tableur vide ou une colonne renommée suffit à casser la chaîne.
- **Oublier de surveiller les exécutions.** Un workflow publié peut échouer en silence. Consultez de temps en temps la liste des exécutions pour repérer les erreurs.
- **Donner trop de droits.** Un identifiant qui peut tout faire est un risque inutile. Accordez l'accès minimal nécessaire.
- **Envoyer des données sensibles à un service externe sans réfléchir.** Si le workflow touche des informations sur des personnes, lisez les [conseils de la CNIL sur le déploiement d'une IA générative](https://cnil.fr/fr/comment-deployer-une-ia-generative-la-cnil-apporte-de-premieres-precisions) et notre guide pour [utiliser l'IA en sécurité](@guide:safety).

## Sécurité et bonnes pratiques

Un workflow automatique agit sans que vous regardiez. C'est son intérêt, et c'est aussi son danger. Quelques règles simples :

- Stockez les accès dans les identifiants de n8n, jamais en clair dans un champ de texte ou un message.
- Si vous auto-hébergez, tenez l'outil à jour et ne l'exposez pas sur internet sans protection.
- Commencez par des actions réversibles (écrire dans un brouillon, ajouter une ligne) avant d'envoyer, de supprimer ou de payer.
- Notez ce que fait chaque workflow : une ligne de description dans son nom suffit à vous éviter de longues recherches dans six mois.

Pour aller plus loin sur le sujet, la [liste de contrôle sur la sécurité](@res:safety) rassemble les vérifications à faire avant de connecter un outil à vos comptes.

## Aller plus loin : fiabiliser un workflow avant de le laisser seul

Un workflow qui réussit en test peut échouer silencieusement le lundi suivant. Cette section rassemble les réglages qui font la différence entre un essai et un outil sur lequel on compte.

### Quel déclencheur choisir ?

| Besoin | Déclencheur | Compromis |
| --- | --- | --- |
| Rythme fixe (rapport du lundi) | Schedule Trigger | Simple, mais dépend du fuseau horaire et du workflow publié |
| Réagir à un outil qui sait appeler une adresse web | Webhook | Immédiat, mais l'adresse doit être protégée |
| Surveiller une application (tableur, messagerie) | Nœud déclencheur de l'application | Selon l'application, interrogation régulière ou notification : voir la fiche du nœud |

### Un garde-fou contre les données vides

Une colonne renommée ou un tableur vide ne provoque pas toujours d'erreur : le message part simplement vide. Placez ce nœud Code juste après la lecture. Il fait échouer l'exécution de façon visible plutôt que d'envoyer du vide.

```javascript
// Nœud Code, mode « Run Once for All Items »
const lignes = $input.all();
if (lignes.length === 0) {
  throw new Error('Tableur vide : aucune ligne reçue'); // l'exécution passe en erreur
}
return lignes.slice(-1); // ne garde que la dernière ligne
```

Dans le nœud suivant, une valeur se lit avec une expression, par exemple `{{ $json["Chiffre d'affaires"] }}` (adaptez le nom exact de votre colonne, accents et espaces compris).

### Les pannes les plus fréquentes

- **Colonne renommée** : l'expression renvoie une valeur vide sans bruit.
- **Fuseau horaire** : le déclencheur part à une heure inattendue. Vérifiez le fuseau dans les paramètres du workflow.
- **Identifiant expiré** : mot de passe changé ou accès révoqué, l'exécution échoue sur l'authentification.
- **Doublons** : relancer à la main une exécution déjà réussie renvoie le message une seconde fois.
- **Boucle** : un workflow déclenché par une écriture que lui-même provoque.

### Être prévenu quand cela casse

n8n propose un nœud Error Trigger et un réglage « Error workflow » dans les paramètres : un second workflow, très court, vous envoie alors une alerte quand le premier échoue. Vérifiez l'intitulé exact dans votre version.

### Liste de contrôle avant publication

1. Chaque nœud a été exécuté seul avec des données réelles.
2. Le cas « aucune donnée » a été testé.
3. L'identifiant ne donne que les droits nécessaires.
4. Une alerte d'erreur est configurée.
5. Le nom du workflow dit ce qu'il fait.

**Quand ces conseils ne s'appliquent pas.** Si la tâche revient une fois par an, ou si une règle intégrée à votre messagerie ou à votre tableur suffit, n8n est superflu. Pour des volumes importants ou des exigences de disponibilité strictes, cette introduction ne suffit pas : lisez la documentation d'hébergement et de mise à l'échelle.

## Et après ce premier workflow ?

Gardez ce que vous avez appris : une tâche, un déclencheur, quelques nœuds, un test à chaque étape. Choisissez ensuite une deuxième corvée, par exemple trier les messages reçus par un formulaire ou préparer chaque semaine un résumé de vos notes. Si vous cherchez une méthode générale pour répartir le travail entre vous et les outils, parcourez notre [workflow gratuit pour utiliser l'IA](@guide:free-workflow). Et si cette page ne répond pas à une question précise, la [page de contact](@page:contact) est là pour ça.

Pour comprendre comment un workflow peut devenir plus autonome, prenez le temps de lire la ressource dédiée : [la fiche pratique sur les agents IA](@res:agents) montre la différence entre une chaîne fixe, comme dans n8n, et un système qui choisit ses propres étapes.

## À retenir

- Un workflow n8n est une chaîne de nœuds : un déclencheur démarre, chaque nœud fait une seule chose.
- Pour un premier essai, n8n Cloud évite toute installation ; l'auto-hébergement demande de gérer sécurité et mises à jour.
- Testez chaque nœud avec « Execute step », puis l'ensemble avec « Execute workflow », avant de publier.
- Commencez petit, avec des actions réversibles, et surveillez les exécutions après publication.
- Ajoutez l'IA seulement quand la mécanique de base fonctionne, avec une relecture humaine avant tout envoi externe.

## Questions fréquentes

### n8n est-il gratuit ?

Cela dépend de la façon de l'utiliser. L'inscription au Cloud propose un essai gratuit, et l'auto-hébergement sans clé de licence fonctionne en édition Community, d'après la documentation officielle. Les offres payantes, leurs limites et les conditions de licence changent : vérifiez les pages actuelles avant de vous engager.

### Faut-il savoir coder pour utiliser n8n ?

Non, un premier workflow se construit en reliant des nœuds dans l'interface. Savoir lire un peu de données structurées aide à comprendre ce que chaque nœud renvoie, et du code peut être ajouté plus tard pour des cas particuliers, mais ce n'est pas un prérequis pour débuter.

### Quelle différence entre n8n et un agent IA ?

Un workflow n8n suit un chemin que vous avez dessiné à l'avance : les étapes sont fixes. Un agent IA décide lui-même des étapes et des outils à utiliser pour atteindre un objectif. On peut d'ailleurs combiner les deux : un workflow qui appelle un modèle à une étape précise.

### Mon workflow publié ne se lance pas, que vérifier ?

Vérifiez d'abord qu'il est bien publié, puis que le déclencheur est correctement réglé (jour, heure, fuseau horaire). Consultez ensuite la liste des exécutions : si une exécution apparaît en erreur, ouvrez-la pour voir quel nœud a échoué et avec quelle donnée.

### Peut-on envoyer des données personnelles dans un workflow avec de l'IA ?

Il faut être prudent. Dès que des informations sur des personnes passent par un service externe, vous devez savoir où elles vont et pourquoi. Limitez les données au strict nécessaire, informez les personnes concernées si la loi l'exige, et consultez les recommandations de la CNIL ou un conseil juridique en cas de doute.
