# Fenêtre de contexte IA : la mémoire de travail

> Fenêtre de contexte IA : ce qui la remplit, pourquoi les longues conversations se dégradent et comment la gérer avec ChatGPT, Claude ou Gemini.

Tu colles un long document dans un assistant IA, tu poses cinq questions, et vers la sixième les réponses commencent à dériver. Ou alors l'application t'annonce que la conversation est trop longue. La cause est presque toujours la même : la **fenêtre de contexte**. Comprendre la fenêtre de contexte d'une IA transforme une limite déroutante en quelque chose que tu peux gérer volontairement.

## Qu'est-ce que la fenêtre de contexte d'une IA ?

La fenêtre de contexte est la quantité maximale de texte, mesurée en [tokens](https://aistepguide.com/fr/guides/quest-ce-quun-token-ia/), qu'un modèle peut prendre en compte en une seule fois. Imagine sa **mémoire de travail**, ou un bureau de taille fixe. Tout ce dont le modèle a besoin pour la réponse en cours doit tenir sur le bureau. Ce qui n'y tient pas lui est tout simplement invisible.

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

Les tailles ont beaucoup augmenté au fil des ans, de quelques milliers de tokens à des centaines de milliers. La [documentation d'Anthropic sur les fenêtres de contexte](https://platform.claude.com/docs/en/build-with-claude/context-windows) indique jusqu'à 1 million de tokens selon le modèle, et 200 000 pour les autres. Les tailles varient selon le modèle et la formule, et elles changent souvent : consulte la documentation du modèle exact que tu utilises plutôt que de te fier à un chiffre lu dans un article. Pour un ordre de grandeur, l'[article d'aide d'OpenAI](https://help.openai.com/en/articles/4936856-what-are-tokens-and-how-to-count-them) compte 100 tokens pour environ 75 mots anglais : 100 000 tokens font donc de l'ordre de 75 000 mots, soit un long chapitre de livre ou plusieurs longs rapports.

Une grande fenêtre est utile, mais elle n'a rien de magique.

## Que se passe-t-il quand tu atteins la limite ?

Les produits gèrent une fenêtre pleine de façons différentes :

1. **Ils refusent** et te demandent de raccourcir l'entrée ou d'ouvrir une nouvelle conversation.
2. **Ils suppriment les plus anciens messages** sans rien dire : le modèle oublie alors le début.
3. **Ils résument** les parties anciennes de la conversation et gardent le résumé à leur place.

Le deuxième cas explique une plainte très courante : « Il a oublié ce que je lui ai dit au début. » La consigne a probablement été expulsée de la fenêtre.

## Pourquoi les longues conversations se dégradent avant même la limite

Des chercheurs (Liu et al., [« Lost in the Middle »](https://arxiv.org/abs/2307.03172)) ont observé que les modèles exploitent moins fiablement une information enfouie au milieu d'entrées très longues que celle placée au début ou à la fin. La documentation d'Anthropic décrit un effet voisin sous le nom de « context rot » : plus le nombre de tokens grandit, plus la précision et le rappel se dégradent. Même sans cet effet, une longue conversation est pleine de texte ancien, à moitié pertinent, qui rivalise d'attention avec ta question actuelle. Un contexte gigantesque peut aussi être plus lent et plus coûteux, puisqu'il faut traiter plus de tokens à chaque tour.

Une grande fenêtre ne signifie donc pas qu'il faille la remplir. Traite-la comme un budget.

## Comment gérer concrètement la fenêtre de contexte

### Place les consignes importantes là où elles seront vues

Énonce clairement ton objectif, tes contraintes et le format de sortie, et répète les règles clés dans un message ultérieur si la conversation est longue. Pour une tâche sur un long document, mets la question près du passage concerné, ou reformule-la à la fin.

### Repars de zéro quand le sujet change

Nouvelle tâche, nouvelle conversation. Tu ne perds rien d'important, et le modèle repart avec un bureau dégagé. Si tu as besoin de continuité, écris un court résumé des décisions prises et colle-le dans la nouvelle conversation.

### Résume au lieu de tout traîner

Demande au modèle : « Résume nos décisions, nos questions en suspens et nos contraintes en moins de 200 mots. » Puis ouvre une nouvelle conversation avec ce résumé. C'est de la compression de contexte manuelle, et cela marche dans n'importe quelle application.

### Envoie la tranche utile, pas le fichier entier

Si seul le chapitre 3 compte, colle le chapitre 3. Pour du code, partage la fonction et ses dépendances directes plutôt que tout le dépôt. Pour de très grandes collections de documents, pense à la [génération augmentée par récupération (RAG)](https://aistepguide.com/fr/guides/rag-pour-debutants/), qui retrouve automatiquement les passages pertinents.

### Réutilise à moindre coût le contexte répété

Si tu envoies à chaque requête les mêmes longues instructions ou les mêmes documents de référence, le [prompt caching](https://aistepguide.com/fr/guides/prompt-caching-explique/) peut réduire le coût et la latence de la partie répétée chez les fournisseurs qui le proposent.

### Garde en tête le budget de sortie

La réponse a aussi besoin de place. Si tu colles une entrée très longue et réclames une sortie très longue, le total peut dépasser la limite même si l'entrée seule y tient.

## Fenêtre de contexte et fonctions de mémoire

De nombreux assistants proposent désormais une fonction de « mémoire » qui conserve des informations sur toi d'une conversation à l'autre. C'est distinct de la fenêtre de contexte. Ces fonctions enregistrent certaines informations et les réinsèrent dans les conversations futures, ce qui consomme à nouveau une partie de la fenêtre à chaque fois. Elles ne donnent pas au modèle un rappel illimité. La fenêtre reste la limite stricte pour chaque réponse.

## Un modèle mental simple

Imagine un tableau blanc de taille fixe. À chaque tour, toi et l'application y écrivez. Quand il est plein, il faut effacer quelque chose ou prendre un nouveau tableau. Le modèle ne peut raisonner que sur ce qui est au tableau à cet instant. Ton rôle est de le garder propre : écrire ce qui compte, effacer ce qui ne compte pas, et placer les faits clés là où ils se repèrent facilement.

## Aller plus loin

**Formule de budget.** Entrée utile = fenêtre - sortie réservée - prompt système - définitions d'outils. Tout ce qui figure dans une requête compte : résultats d'outils, images et, sur beaucoup de modèles, tokens de réflexion. Les préfixes en cache occupent eux aussi la fenêtre : le caching change ce que tu paies, pas le fait qu'ils comptent. Exemple avec des chiffres supposés : fenêtre de 200 000, 8 000 réservés pour la réponse, 2 000 de prompt système et 3 000 d'outils laissent environ 187 000 tokens pour les documents et l'historique. Compte avec l'outil du fournisseur plutôt que de deviner.

**Comportement à la limite (API Anthropic, d'après sa documentation).** Si l'entrée seule dépasse la fenêtre, l'API renvoie une erreur 400. Sur les modèles récents, entrée plus sortie maximale peut dépasser la fenêtre : la génération s'arrête alors avec un motif d'arrêt dédié. Les autres fournisseurs se comportent différemment : teste.

**Modèle pour les longs documents.** Mets la matière d'abord et la question à la fin :

```
<documents>
  <document><source>[nom du fichier]</source><document_content>[texte]</document_content></document>
</documents>
<instructions>[règles, format de sortie, « cite le passage sur lequel tu t'appuies »]</instructions>
<question>[ta question, reformulée ici à la fin]</question>
```

Le [guide de prompting d'Anthropic](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices) recommande cet ordre pour les entrées de 20 000 tokens ou plus, et indique qu'une question placée à la fin peut améliorer la qualité dans ses propres tests. Prends cela comme une piste à vérifier sur ta tâche.

**Auto-test (10 minutes).** Prends un long document et un fait que tu connais. Pose la même question avec le fait au début, au milieu, puis à la fin. Lance chaque variante trois fois et note les réussites. Tu obtiens ta propre preuve pour ton propre modèle ; notre article ne publie aucun benchmark.

**Pièges :**

- La troncature silencieuse dans les applications de chat : les règles disparaissent sans prévenir.
- Renvoyer d'énormes sorties d'outils à chaque tour d'un [agent](https://aistepguide.com/fr/guides/agents-ia-expliques/).
- Remplir la fenêtre parce qu'on le peut, puis payer des réponses lentes et diluées.
- Les fonctions de mémoire qui ajoutent du texte caché.

**Quand ce conseil ne s'applique PAS.** Pour de courtes conversations et de petits fichiers, rien de tout cela n'a d'importance. Et si ton fournisseur résume côté serveur les anciens tours, regarde comment cela fonctionne avant de bricoler ta propre solution.

## À retenir

- La fenêtre de contexte est le nombre maximal de tokens qu'un modèle traite à la fois, entrée et sortie confondues.
- Instructions, historique, fichiers, résultats d'outils et réponse se partagent cet espace.
- Les longues conversations peuvent se dégrader avant d'atteindre la limite : garde-les ciblées.
- Résumés, conversations neuves, extraits ciblés et caching sont les principaux leviers.
- Les tailles de fenêtre changent souvent. Vérifie la documentation de ton modèle exact.

Notre [checklist gratuite sur la fenêtre de contexte](https://aistepguide.com/fr/resources/checklist-fenetre-de-contexte/) ci-dessous te donne une courte routine à suivre avant de coller un gros document ou de poursuivre une longue conversation. Pour les sessions de programmation, vois [Claude Code](https://aistepguide.com/fr/guides/claude-code-guide-debutant/) ; pour structurer tes consignes, nos [réflexes de prompt](https://aistepguide.com/fr/guides/mieux-ecrire-ses-prompts/).

**Sources (vérifiées le 2026-12-02)**

- [Anthropic : Context windows](https://platform.claude.com/docs/en/build-with-claude/context-windows)
- [Anthropic : Prompting best practices (contexte long)](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices)
- [Liu et al., Lost in the Middle (arXiv 2307.03172)](https://arxiv.org/abs/2307.03172)
- [OpenAI : What are tokens and how to count them](https://help.openai.com/en/articles/4936856-what-are-tokens-and-how-to-count-them)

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

---
AI Step Guide · https://aistepguide.com/fr/guides/fenetre-de-contexte-expliquee/
