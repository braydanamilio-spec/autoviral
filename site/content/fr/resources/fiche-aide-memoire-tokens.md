---
id: tokens
title: Les tokens de l'IA expliqués : mythes, faits et comment les compter
description: Ce qu'est un token d'IA, comment l'estimer (environ 4 caractères ou 0,75 mot) et six mythes qui font coûter plus cher les conversations, avec des exemples de comptage détaillés.
date: 2026-11-18
updated: 2026-12-02
verified: 2026-12-02
format: myth-fact
tags: tokens | fenêtre de contexte | coût | prompt caching | comptage
value: Six mythes courants sur les tokens, chacun avec un comptage détaillé que tu peux refaire, plus une checklist d'économies en dix points.
image: /img/resources/tokens-cheat-sheet.svg
image_alt: Graphique en barres montrant les tokens d'entrée passant de 3 050 à 3 750 sur trois tours d'une même conversation, avec la règle empirique des tokens pour l'anglais.
---

Une amie colle un rapport de trois pages dans une conversation et pose trois questions courtes. Elle pense avoir dépensé quelques centaines de tokens. Dans de nombreuses configurations de chat, elle a envoyé environ 10 200 tokens d'entrée, parce que chaque tour transportait de nouveau le rapport. Les chiffres ci-dessous sont un exemple avec des hypothèses explicites, pas la mesure d'un produit en particulier.

![Les tokens d'entrée grossissent à chaque tour d'une conversation|Exemple : un rapport de 3 000 tokens plus trois questions courtes. Illustration, pas une mesure.](/img/resources/tokens-cheat-sheet.svg)

Cette page passe en revue six mythes sur les tokens. Chacun a son fait, un comptage que tu peux refaire et la façon de le vérifier toi-même. Une checklist imprimable se trouve à la fin.

## D'abord, qu'est-ce qu'un token

Un token est un morceau de texte que le modèle lit ou écrit. Ce peut être un mot entier, une partie de mot, un signe de ponctuation ou un bout de code. Un programme appelé tokenizer découpe ton texte en ces morceaux avant que le modèle le voie. Consulte notre [guide des LLM en langage simple](@guide:llm-explained) pour voir où cela s'insère.

Pour de l'anglais courant, une règle approximative suffit pour planifier :

| Élément | Tokens approximatifs |
| --- | --- |
| 1 token | environ 4 caractères ou 0,75 mot |
| 100 mots | 130 à 140 |
| 1 page (500 mots) | 650 à 700 |
| 1 000 mots | 1 300 à 1 400 |

Ce sont des estimations. Les comptes exacts dépendent du modèle, car chaque famille de modèles a son propre tokenizer.

## Mythe 1 : « Un token, c'est un mot »

**Ce qui est vrai :** un token est souvent plus petit ou plus grand qu'un mot. Les mots courts et fréquents font généralement un token. Les mots longs ou rares se découpent en plusieurs morceaux. Les nombres, les emojis et le code se découpent souvent beaucoup.

**Pour le compter :** prends 1 000 mots d'anglais. Avec 0,75 mot par token, divise : 1 000 / 0,75 = environ 1 333 tokens. Cela correspond au tableau.

**Pour vérifier :** colle ton propre texte dans le compteur de tokens de ton fournisseur. Anthropic documente le [comptage des tokens](https://docs.anthropic.com/en/docs/build-with-claude/token-counting), et OpenAI propose une [page tokenizer](https://platform.openai.com/tokenizer) pour ses modèles.

## Mythe 2 : « Seul ce que je tape compte »

**Ce qui est vrai :** les deux côtés comptent : les tokens d'entrée (ce que tu envoies) et les tokens de sortie (ce que le modèle écrit). Les fournisseurs les tarifent en général séparément. Consulte la page de tarifs actuelle de ton fournisseur pour les prix réels.

**Pour le compter :** tu envoies un brief de 500 mots (environ 675 tokens) et tu reçois une réponse de 800 mots (environ 1 075 tokens). Ce tour a utilisé environ 1 750 tokens au total, et plus de la moitié correspondait à la réponse.

**Pour vérifier :** la plupart des API renvoient un champ d'usage avec les comptes d'entrée et de sortie de chaque appel. Dans une application de chat, cherche un indicateur d'usage ou de contexte, s'il en existe un.

## Mythe 3 : « Chaque nouveau message repart de zéro »

**Ce qui est vrai :** le modèle n'a aucune mémoire entre deux appels. Pour poursuivre une conversation, l'application renvoie les messages précédents. Chaque tour tend donc à être plus gros que le précédent.

**Exemple détaillé (nos hypothèses) :** un rapport de 3 000 tokens. Chaque question fait 50 tokens. Chaque réponse fait 300 tokens. L'application renvoie tout à chaque tour et ne raccourcit pas l'historique.

| Tour | Ce qui est envoyé | Tokens d'entrée | Sortie |
| --- | --- | --- | --- |
| 1 | rapport + question | 3 050 | 300 |
| 2 | tour 1 (entrée + réponse) + nouvelle question | 3 400 | 300 |
| 3 | tour 2 (entrée + réponse) + nouvelle question | 3 750 | 300 |
| Total | | 10 200 | 900 |

Si tu avais ouvert une conversation neuve avec seulement la section dont tu avais besoin (disons 500 tokens), trois tours coûteraient bien moins. Certaines applications coupent ou compressent les anciens messages, donc tes totaux réels peuvent différer.

**Pour vérifier :** appelle l'API deux fois et compare les comptes d'entrée renvoyés, ou surveille l'indicateur de contexte si ton application en a un.

## Mythe 4 : « Une plus grande fenêtre de contexte, c'est pour la remplir »

**Ce qui est vrai :** la fenêtre de contexte est le maximum qu'un modèle peut traiter dans une conversation, entrée et sortie confondues. C'est une limite, pas un objectif. Une fenêtre plus remplie coûte plus cher et est plus lente, et le passage pertinent peut se perdre parmi le reste. La [documentation sur les fenêtres de contexte](https://platform.claude.com/docs/en/build-with-claude/context-windows) d'Anthropic explique ce qui remplit la fenêtre. Notre [guide de la fenêtre de contexte](@guide:context) couvre l'aspect pratique.

**Pour le compter :** suppose que ta fenêtre fait 200 000 tokens. Un livre de 600 pages à environ 650 tokens par page fait environ 390 000 tokens. Il ne tient pas. Un chapitre de 10 pages (environ 6 500 tokens) tient sans peine et donne en général une réponse plus nette.

**Pour vérifier :** pose une question dont la réponse se trouve au milieu d'un long texte collé et regarde si le modèle la trouve. Puis recommence avec seulement la partie pertinente.

## Mythe 5 : « Les autres langues et le code coûtent pareil »

**Ce qui est vrai :** la règle des 4 caractères vaut pour la prose anglaise. De nombreuses autres langues, le code source, le JSON et les tableaux demandent en général plus de tokens pour le même sens. L'ampleur de l'écart dépend du tokenizer, donc nous ne donnons aucun multiplicateur fixe.

**Pour le compter :** ne devine pas. Prends le même paragraphe dans deux langues et passe les deux dans le compteur. Compare les totaux.

**Pour vérifier :** compte toujours tes vraies données quand le travail est volumineux ou répété.

## Mythe 6 : « Le raisonnement et les outils sont gratuits »

**Ce qui est vrai :** certains modèles dépensent des tokens pour un raisonnement interne avant la réponse visible. Les appels d'outils et leurs résultats entrent aussi dans le contexte. Consulte la documentation de ton fournisseur pour savoir comment ils sont facturés et comptés pour le modèle que tu utilises.

**Pour le compter :** un agent IA qui appelle cinq fois un outil de recherche, avec des résultats d'environ 800 tokens chacun, ajoute environ 4 000 tokens avant d'écrire quoi que ce soit. Consulte notre [guide des agents IA](@guide:agents) pour voir comment les boucles grossissent.

**Pour vérifier :** lis les champs d'usage après une exécution avec des outils, pas seulement le texte visible.

## Erreurs courantes

- Estimer à partir de la seule réponse visible en oubliant l'historique renvoyé.
- Coller un document entier alors qu'une section suffit.
- Garder une conversation ouverte des jours sur des sujets sans rapport.
- Se fier à la règle des 4 caractères pour du code, des tableaux ou du texte non anglais.
- Couper les tokens si fort que le prompt perd le contexte dont le modèle a besoin. Moins de tokens n'est pas toujours mieux ; mieux vaut moins de tokens, mais de meilleure qualité.

## Pour aller plus loin

**Les tokenizers diffèrent.** Le même texte donne des comptes différents selon les modèles, donc un budget construit sur un tokenizer peut être faux sur un autre. Compte avec le tokenizer du modèle que tu vas appeler.

**Le cache change le prix de l'entrée répétée.** Si tu envoies les mêmes longues consignes ou le même document à chaque appel, le [prompt caching](@guide:caching) peut réduire le coût de la partie répétée. La prise en charge, les tailles minimales et les limites de durée diffèrent selon les fournisseurs, lis donc la documentation actuelle. Voir la [documentation du prompt caching d'Anthropic](https://docs.anthropic.com/en/docs/build-with-claude/prompt-caching).

**La récupération plutôt que le collage.** Si la source est volumineuse, la [récupération (RAG)](@guide:rag) n'envoie que les passages utiles pour chaque question.

**Le choix du modèle.** Un modèle plus petit suffit souvent pour les tâches simples. Notre [guide du choix d'un modèle](@guide:choosing-an-ai-model) propose une méthode de décision.

**Quand ce conseil ne s'applique pas :** si tu utilises une offre de chat à tarif fixe et que tu n'appelles jamais d'API, tu ne paies peut-être pas au token. La limite de contexte et la vitesse s'appliquent quand même.

## Questions fréquentes

### Combien de tokens font 1 000 mots ?

Pour de la prose anglaise, environ 1 300 à 1 400. Prends cela comme une estimation et compte avec l'outil de ton fournisseur quand c'est important.

### Est-ce que je paie des tokens que je ne vois pas ?

Possiblement. L'historique renvoyé, le prompt système, les résultats d'outils et le raisonnement peuvent tous compter. Consulte les champs d'usage que renvoie ton fournisseur.

### Un prompt plus court donne-t-il toujours une meilleure réponse ?

Non. Supprime le texte répété et hors sujet, mais garde les faits que le modèle ne peut pas connaître. Notre [guide des habitudes de prompt](@guide:prompts) montre ce qu'il faut garder.

### Pourquoi ma longue conversation se dégrade-t-elle avec le temps ?

Le contexte se remplit de vieux contenu, et des faits clés peuvent se perdre. Résume le fil, puis ouvre une nouvelle conversation avec ce résumé.

### Un token est-il identique dans tous les modèles ?

Non. Chaque famille de modèles a son propre tokenizer et ses propres règles de comptage.

## Sources

Dernière vérification : 2026-12-02.

- [Anthropic: token counting](https://docs.anthropic.com/en/docs/build-with-claude/token-counting)
- [Anthropic: context windows](https://platform.claude.com/docs/en/build-with-claude/context-windows)
- [Anthropic: prompt caching](https://docs.anthropic.com/en/docs/build-with-claude/prompt-caching)
- [OpenAI: tokenizer tool](https://platform.openai.com/tokenizer)

## Voir aussi

- [Qu'est-ce qu'un token ? L'article complet](@guide:tokens)
- [La fenêtre de contexte expliquée](@guide:context)
- [Le prompt caching expliqué](@guide:caching)
- [Décortiquer un prompt : du mauvais au bon](@res:prompts)
- [RAG pour débutants](@guide:rag)

## Checklist imprimable {#print}

### Ce qu'est un token

- [ ] Un token est un morceau de texte : un mot, une partie de mot, un signe de ponctuation ou un bout de code.
- [ ] Les tokens d'entrée (ce que j'envoie) et les tokens de sortie (ce que le modèle écrit) sont tous deux comptés.
- [ ] Fenêtre de contexte = le maximum de tokens dans une conversation, entrée et sortie confondues.

### Règle empirique (texte anglais)

- [ ] 1 token fait environ 4 caractères ou 0,75 mot.
- [ ] 100 mots font 130 à 140 tokens ; 1 page (500 mots) en fait 650 à 700 ; 1 000 mots en font 1 300 à 1 400.
- [ ] Les autres langues, le code et les données très formatées en demandent en général plus ; j'utilise le compteur de tokens de mon fournisseur pour les chiffres exacts.

### Économies

- [ ] J'ouvre une nouvelle conversation quand le sujet change.
- [ ] Je demande un format et une longueur de sortie précis.
- [ ] Je ne colle que la partie utile d'un document.
- [ ] J'ai retiré les signatures, les en-têtes répétés et le texte standard.
- [ ] J'ai remplacé les longues explications par une courte liste.
- [ ] Je réutilise les consignes stables avec le prompt caching quand mon fournisseur le permet.
- [ ] J'utilise un modèle plus petit pour les tâches simples.
- [ ] J'ai vérifié le vrai nombre de tokens pour les tâches importantes ou coûteuses.
- [ ] Je sais que le raisonnement et les résultats d'outils peuvent ajouter des tokens.
- [ ] J'ai demandé au modèle de résumer les longs fils avant de continuer.

### À garder en tête

- [ ] De meilleurs tokens, en moins grand nombre : un prompt ciblé coûte en général moins cher et donne une meilleure réponse.
