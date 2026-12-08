---
id: context
title: Fenêtre de contexte : pourquoi ton IA oublie
description: Dépanne les problèmes de fenêtre de contexte : consignes oubliées, réponses qui dérivent, erreurs « trop long », faits ignorés, avec causes et remèdes.
date: 2026-11-19
order: 2
resource: context
related: tokens, caching, claude-code
value: Une formule de budget de contexte, un gabarit de prompt pour les longs documents, un auto-test de position et une liste de modes de défaillance, le tout appuyé sur des sources primaires.
verified: 2026-12-06
sources: Anthropic, Context windows|https://platform.claude.com/docs/en/build-with-claude/context-windows;;Anthropic, Prompting best practices (long context)|https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices;;Liu et al., Lost in the Middle|https://arxiv.org/abs/2307.03172;;OpenAI Help, What are tokens and how to count them|https://help.openai.com/en/articles/4936856-what-are-tokens-and-how-to-count-them
format: troubleshooting
opening: mistake
---

L'erreur la plus fréquente avec les longues conversations IA, c'est d'accuser le modèle. « Il a oublié ce que j'ai dit » ressemble à de l'inattention, alors on répète plus fort. Dans la plupart des cas, le modèle n'a rien oublié : le texte n'était tout simplement plus sur son bureau, ou il était enfoui si profond qu'il pesait à peine. Ce bureau, c'est la **fenêtre de contexte** : la quantité maximale de texte, mesurée en [tokens](@guide:tokens), qu'un modèle peut considérer en une fois. Le modèle ne se souvient pas de toi d'un tour à l'autre. Chaque réponse est écrite à partir du texte qu'on lui renvoie en entrée, et la fenêtre est la limite de cette entrée plus la réponse à venir.

Cette page est organisée par symptôme. Repère le tien, lis les causes probables dans l'ordre, fais la vérification rapide, puis applique le remède.

## Index des symptômes

| Ce que tu observes | Cause la plus probable | Aller à |
| --- | --- | --- |
| Il a oublié ma première consigne | Anciens messages supprimés ou enfouis | Symptôme 1 |
| Les réponses deviennent vagues quand la conversation s'allonge | Attention diluée dans une fenêtre encombrée | Symptôme 2 |
| « Trop long » ou erreur 400 | Entrée plus réponse dépassent la fenêtre | Symptôme 3 |
| Il rate un fait que j'ai collé | Le fait est au milieu d'une très longue entrée | Symptôme 4 |
| La conversation est lente et chère | Tout est renvoyé à chaque tour | Symptôme 5 |

## Symptôme 1 : « Il a oublié ce que je lui ai dit au début »

**Causes probables, par ordre**

1. L'application a supprimé en silence les plus anciens messages quand la fenêtre s'est remplie. Les produits gèrent une fenêtre pleine de trois façons : ils refusent, ils suppriment les vieux messages, ou ils résument les parties anciennes et gardent le résumé.
2. La consigne est toujours là, mais noyée sous de nombreux messages plus récents.
3. Une fonction de « mémoire » a inséré d'autre texte qui lui fait concurrence. La mémoire enregistre des faits choisis et les réinsère dans les futures conversations : elle consomme donc de nouveau de la fenêtre.

**Pour confirmer :** Demande : « Cite ma première consigne mot pour mot. » S'il en est incapable, le texte a disparu (cause 1). S'il la cite mais l'ignore, soupçonne la cause 2.

**Solution :** Reformule les règles clés dans un message récent, garde-les courtes, et place les règles permanentes dans un prompt système là où le produit le permet. Pour un long projet, repars d'une conversation neuve avec un résumé : « Résume nos décisions, les questions ouvertes et les contraintes en moins de 200 mots. » C'est de la compression de contexte manuelle, et elle marche dans n'importe quelle application.

## Symptôme 2 : « Les réponses se dégradent quand la conversation s'allonge »

**Causes probables, par ordre**

1. L'encombrement. De vieux textes à moitié pertinents rivalisent avec ta question actuelle. La documentation d'Anthropic parle de « context rot » : plus le nombre de tokens grandit, plus la précision et le rappel se dégradent.
2. Des contradictions entre consignes anciennes et récentes.
3. De grosses sorties d'outils ou de recherche collées dans la conversation et jamais retirées.

**Pour confirmer :** Colle ta dernière question dans une conversation toute neuve, avec seulement les faits nécessaires. Si la réponse est nettement meilleure, l'encombrement était le problème.

**Solution :** Nouvelle tâche, nouvelle conversation, avec un court résumé en guise de bagage. Ne remplis pas la fenêtre sous prétexte que tu le peux : une grande fenêtre permet d'en mettre plus, mais elle peut rendre chaque tour plus lent et plus coûteux.

## Symptôme 3 : « Message trop long » ou erreur 400 de l'API

**Causes probables, par ordre**

1. L'entrée seule dépasse la fenêtre.
2. L'entrée tient, mais pas avec la place réservée à la réponse.
3. De l'entrée cachée que tu n'as pas comptée : prompt système, définitions d'outils, documents récupérés, images, tokens de réflexion.

**Pour confirmer :** Compte avec l'outil de ton fournisseur au lieu de deviner. Comme ordre de grandeur, l'[article d'aide d'OpenAI sur les tokens](https://help.openai.com/en/articles/4936856-what-are-tokens-and-how-to-count-them) estime 100 tokens à environ 75 mots anglais : 100 000 tokens, c'est donc de l'ordre de 75 000 mots, et un peu moins en français. Les tailles varient selon le modèle et l'offre : la [documentation d'Anthropic](https://platform.claude.com/docs/en/build-with-claude/context-windows) mentionne jusqu'à 1 million de tokens sur certains modèles et 200 000 sur d'autres. Vérifie le modèle exact que tu utilises.

**Solution :** Envoie la tranche utile, pas tout le fichier : colle le chapitre 3 si seul le chapitre 3 compte, ou une fonction et ses dépendances directes plutôt que tout le dépôt. Pour de grandes collections de documents, la [récupération (RAG)](@guide:rag) retrouve les passages pertinents à ta place. Réduis la longueur de réponse demandée si c'est elle qui fait déborder.

## Symptôme 4 : « Il a ignoré un fait que j'avais collé »

**Causes probables, par ordre**

1. La position. Liu et al., [« Lost in the Middle »](https://arxiv.org/abs/2307.03172), ont constaté que les modèles exploitent moins bien l'information située au milieu d'une longue entrée qu'au début ou à la fin.
2. La question est loin du passage auquel elle renvoie.
3. Le fait était ambigu ou formulé autrement que la question.

**Pour confirmer :** Fais le test de position de la section « Pour aller plus loin » ci-dessous : une dizaine de minutes pour obtenir une preuve sur ton propre modèle.

**Solution :** Place la matière longue d'abord et la question en dernier, répète la question à la fin, et demande au modèle de citer le passage sur lequel il s'appuie. Un gabarit suit.

## Symptôme 5 : « La conversation est lente et chère »

**Causes probables, par ordre**

1. Toute la conversation est renvoyée à chaque tour : coût et délai croissent avec sa longueur.
2. De grosses sorties d'outils sont renvoyées à chaque tour d'une boucle d'[agent](@guide:agents).
3. Un long préfixe inchangé est recalculé à chaque fois.

**Pour confirmer :** Regarde les chiffres d'usage renvoyés par l'API ou affichés par ton application. Des tokens d'entrée qui grossissent à chaque tour confirment la cause 1.

**Solution :** Résume l'historique, élague les résultats d'outils, et réutilise le texte stable avec le [prompt caching](@guide:caching) quand le fournisseur le propose. Le caching change ce que tu paies, pas le fait que le texte compte dans la fenêtre.

## Pour aller plus loin

**Formule de budget.** Entrée utilisable = fenêtre - sortie réservée - prompt système - définitions d'outils. Tout ce qui figure dans une requête compte, y compris résultats d'outils, images et, sur beaucoup de modèles, tokens de réflexion. Exemple avec des chiffres supposés : fenêtre de 200 000, 8 000 réservés pour la réponse, 2 000 de prompt système et 3 000 d'outils laissent environ 187 000 pour les documents et l'historique.

**Comportement aux limites (API Anthropic, d'après sa documentation).** Si l'entrée seule dépasse la fenêtre, l'API renvoie une erreur 400. Sur les modèles récents, entrée plus sortie maximale peuvent dépasser la fenêtre et la génération s'arrête alors avec un motif d'arrêt dédié. Les autres fournisseurs diffèrent : teste.

**Gabarit pour les longs documents.** Matière d'abord, question en dernier :

```
<documents>
  <document><source>[nom du fichier]</source><document_content>[texte]</document_content></document>
</documents>
<instructions>[règles, format de sortie, « cite le passage sur lequel tu t'appuies »]</instructions>
<question>[ta question, répétée ici à la fin]</question>
```

Le [guide de prompting d'Anthropic](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices) recommande cet ordre pour les entrées de 20 000 tokens et plus, et indique qu'une question placée à la fin peut améliorer la qualité dans ses tests. Prends cela comme une piste à vérifier sur ta tâche.

**Test de position (10 minutes).** Choisis un long document et un fait que tu connais. Pose la même question avec le fait au début, au milieu et à la fin. Lance chaque cas trois fois et note les réussites.

| Position du fait | Essai 1 | Essai 2 | Essai 3 |
| --- | --- | --- | --- |
| Début | | | |
| Milieu | | | |
| Fin | | | |

C'est ta preuve à toi, sur ton modèle à toi. Cet article ne publie aucun benchmark.

**Modes de défaillance :**

- Troncature silencieuse dans les applications de chat : les règles s'évaporent.
- Renvoi de sorties d'outils énormes à chaque tour d'un agent.
- Fonctions de mémoire qui ajoutent du texte caché.

**Quand ce conseil ne s'applique pas :** Pour les conversations courtes et les petits fichiers, rien de tout cela n'a d'importance. Et si un fournisseur résume côté serveur les anciens tours, vérifie comment avant de bricoler le tien. Pour les sessions de programmation, la façon dont fichiers de projet et sessions occupent la fenêtre est détaillée dans notre [guide de Claude Code](@guide:claude-code).

## À retenir

- La fenêtre de contexte est le maximum de tokens qu'un modèle traite à la fois, entrée et sortie confondues.
- Consignes, historique, fichiers, résultats d'outils et réponse se partagent le même espace.
- Une longue conversation peut se dégrader avant d'atteindre la limite : garde-la ciblée.
- Résumés, conversations neuves, extraits ciblés et caching sont les principaux remèdes.
- Les tailles de fenêtre changent souvent : vérifie la documentation de ton modèle exact.

Notre [checklist gratuite sur la fenêtre de contexte](@res:context) ci-dessous te donne une courte routine à suivre avant de coller un gros document ou de poursuivre une longue conversation. Pour structurer tes consignes, vois nos [réflexes de prompt](@guide:prompts).

## Sources

Dernière vérification : 2026-12-06.

- [Anthropic : Context windows](https://platform.claude.com/docs/en/build-with-claude/context-windows)
- [Anthropic : Prompting best practices (long context)](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices)
- [Liu et al., Lost in the Middle (arXiv 2307.03172)](https://arxiv.org/abs/2307.03172)
- [OpenAI : What are tokens and how to count them](https://help.openai.com/en/articles/4936856-what-are-tokens-and-how-to-count-them)

## Questions fréquentes

### La fenêtre de contexte, c'est la mémoire du modèle ?

À peu près : c'est sa mémoire de travail à court terme pour la réponse en cours, pas un stockage durable. Les fonctions de mémoire de certaines applications sont une couche à part qui réinsère des faits enregistrés dans la fenêtre.

### Une fenêtre plus grande donne-t-elle toujours de meilleures réponses ?

Non. Une grande fenêtre permet d'inclure plus de matière, mais de très longues entrées peuvent être plus lentes, plus chères et parfois moins fiables pour exploiter les détails du milieu. Un contexte ciblé gagne généralement.

### Pourquoi l'IA a-t-elle oublié ma première consigne ?

Soit la conversation a dépassé la fenêtre et les plus anciens messages ont été supprimés, soit la consigne était noyée parmi de nombreux messages plus récents. Reformule les règles clés et garde des conversations courtes.

### Comment savoir quelle part de la fenêtre j'ai utilisée ?

Certaines applications et API affichent la consommation. Sinon, estime avec la règle d'environ quatre caractères par token ou utilise le compteur de ton fournisseur.

### Puis-je agrandir la fenêtre ?

Pas toi-même : c'est une propriété du modèle, parfois de ton offre. Tu peux l'utiliser plus efficacement ou choisir un modèle à plus grande fenêtre.
