---
id: video-llm-explained
title: C'est quoi, un LLM ? Il prédit le mot suivant, il ne cherche pas, et pourquoi fluide n'est pas vrai
description: C'est quoi, un LLM ? Il prédit le mot suivant, il ne cherche pas, et pourquoi fluide n'est pas vrai. Résumé par chapitre, chiffres sourcés et conseils à…
date: 2026-12-16
order: 900
category: basics
flow: Cherche-t-il vraiment ?>D'où viennent les motifs ?>Aller plus loin : l'attention>Pourquoi fluide ne veut pas dire vrai ?>Bon pour, mauvais pour
glance: Vidéo=5:34, 8 chapitres|Sources=7 documents primaires|Vérifié le=2026-12-16
sources: LLMs: What's a large language model? / Machine Learning / Google for Developers|https://developers.google.com/machine-learning/crash-course/llm/transformers;;[1706.03762] Attention Is All You Need|https://arxiv.org/abs/1706.03762;;[2005.14165] Language Models are Few-Shot Learners|https://arxiv.org/abs/2005.14165;;[2203.02155] Training language models to follow instructions with human feedback|https://arxiv.org/abs/2203.02155;;Tracing the thoughts of a large language model \ Anthropic|https://www.anthropic.com/research/tracing-thoughts-language-model;;[2509.04664] Why Language Models Hallucinate|https://arxiv.org/abs/2509.04664;;Reduce hallucinations - Claude Platform Docs|https://platform.claude.com/docs/en/test-and-evaluate/strengthen-guardrails/reduce-hallucinations
level: Débutant
verified: 2026-12-16
value: Companion to our own video: chapter timestamps, every number with a verified primary source, an expert layer and an FAQ.
format: video-walkthrough
opening: question
video: c-est-quoi-un-llm-il-predit-le
status: draft_post
---

Un chatbot cherche-t-il, ou fait-il 300 devinettes ? Pour une réponse supposée, il devine, sans jamais chercher.

Cette page accompagne la vidéo. En plus de la vidéo, vous trouverez les repères de chaque chapitre, un tableau des chiffres avec leurs sources, une partie plus technique et une FAQ.

{{video}}

Un moteur de recherche trouve une page qui existe déjà. Un modèle de langage, lui, écrit une réponse toute neuve.

Voici trois questions. Cherche-t-il ? D'où viennent ses motifs ? Et pourquoi fluide ne veut pas dire vrai ?

## Partie 1 : Cherche-t-il vraiment ?

*Dans la vidéo : 0:18–1:02*

D'abord, trois mythes courants : il cherche sur le web, garde une copie de chaque page, et un ton sûr prouve qu'il a raison.

- Il cherche sur le web
- Il garde des copies
- Un ton sûr a raison

Le cours d'apprentissage automatique de Google décrit un modèle de langage comme un mécanisme d'autocomplétion. C'est vraiment l'idée centrale.

> **AUTOCOMPLÉTION**: comment le cours de Google décrit un LLM ([source](https://developers.google.com/machine-learning/crash-course/llm/transformers))

Voici la boucle. Il lit le texte déjà écrit, note chaque morceau suivant possible, en choisit un, puis recommence.

1. Lire le texte actuel
2. Noter chaque suite
3. En choisir un, répéter

*Répété tant que la réponse n'est pas finie*

Un exemple inventé : après le chat est assis sur le, il note des options comme tapis, canapé ou toit.

Un calcul avec une hypothèse. Une réponse de trois cents tokens, c'est trois cents choix séparés, chacun notant chaque morceau.

1. Supposons 300 tokens
2. 300 choix séparés
3. Chacun note tout

*Le 300 est une hypothèse*

{{still:1}}

Chaque morceau s'appelle un token. Le cours de Google dit qu'un token peut être un mot, une partie de mot, ou un caractère.

- Un mot entier
- Une partie de mot
- Un seul caractère

Une longue réponse est donc une chaîne de petits choix, un morceau à la fois. Aucune étape n'ouvre un livre.

> **1 MORCEAU À LA FOIS**: une réponse est une chaîne de choix ([source](https://developers.google.com/machine-learning/crash-course/llm/transformers))

## Partie 2 : D'où viennent les motifs ?

*Dans la vidéo : 1:02–2:02*

Pourquoi devine-t-il si bien ? Il est pré-entraîné sur d'énormes quantités de texte : deviner, comparer, puis ajuster.

1. Le texte entre
2. Deviner la suite
3. Ajuster, moins d'erreurs

*Répété à très grande échelle*

L'article de GPT trois décrit exactement cela : un modèle pré-entraîné sur beaucoup de texte, puis guidé par des consignes en mots simples.

> Pré-entraîné sur du texte, consignes en mots simples.

Les nombres qu'il ajuste s'appellent des paramètres. Selon Google, les grands modèles en ont des centaines de milliards, voire des milliers de milliards.

> **CENTAINES DE MILLIARDS**: paramètres d'un grand modèle, voire des milliers de milliards ([source](https://developers.google.com/machine-learning/crash-course/llm/transformers))

Des nombres appris ne sont pas une bibliothèque. Une base de données stocke des enregistrements exacts, un modèle stocke des motifs et construit chaque réponse.

| Une base de données | Un modèle de langage |
| --- | --- |
| Stocke des données exactes | Stocke des motifs appris |
| Lit une ligne précise | Construit chaque réponse |

{{still:2}}

La recherche d'Anthropic le dit simplement : ces modèles apprennent leurs propres stratégies à partir des données, sans être programmés ligne par ligne.

> Ils apprennent leurs stratégies à partir des données.

Leur exemple : demandez la capitale de l'État où se trouve Dallas. Le modèle relie Dallas au Texas, puis le Texas à Austin.

1. Dallas est au Texas
2. Capitale du Texas : Austin
3. Réponse : Austin

*Deux faits combinés, pas récités*

Il combine des faits au lieu d'en réciter un. Remplacez le Texas par la Californie, et la réponse devient Sacramento.

| Texas | Californie |
| --- | --- |
| Dallas est au Texas | On met la Californie |
| Réponse : Austin | Réponse : Sacramento |

La même recherche a montré que pour écrire une rime, le modèle choisit d'abord le mot final, par exemple rabbit.

1. Choisir la rime : rabbit
2. Planifier le vers
3. Écrire vers ce mot

*Observé à l'intérieur du modèle*

Ensuite il écrit vers ce mot. Seul le texte affiché sort morceau par morceau ; le plan se forme plus tôt.

| Ce que vous voyez | Ce que montre la recherche |
| --- | --- |
| Texte par morceaux | Choisit la rime d'abord |
| Un morceau à la fois | Écrit ensuite vers elle |

## Partie 3 : Aller plus loin : l'attention

*Dans la vidéo : 2:02–2:42*

À l'intérieur, un Transformer utilise l'auto-attention. Pour chaque token, il demande combien chaque autre token façonne son sens.

1. Chaque token
2. Regarde les autres
3. Pèse les liens

*Chaque token est comparé à tous les autres*

{{still:3}}

Prenons une phrase de onze mots. Chaque mot regarde les dix autres avant que le modèle fixe son sens.

> **10**: autres mots pesés par chaque mot dans une phrase de 11 mots ([source](https://developers.google.com/machine-learning/crash-course/llm/transformers))

Chaque couche a plusieurs têtes, et empiler des couches construit une compréhension abstraite. La génération regarde dans un seul sens, vers le passé.

- Plusieurs têtes par couche
- Beaucoup de couches
- Génération dans un sens

Un calcul avec des longueurs supposées. Mille tokens donnent un million de paires. Deux mille tokens en donnent quatre millions.

Deux fois plus long, quatre fois plus de travail. Le coût de l'attention croît avec le carré de la longueur du contexte.

> **N²**: le coût de l'attention croît avec le carré du nombre de tokens ([source](https://developers.google.com/machine-learning/crash-course/llm/transformers))

L'idée vient d'un article de deux mille dix-sept, Attention Is All You Need. Il abandonne la récurrence et n'utilise que l'attention.

> 2017 · attention seule, sans récurrence

## Partie 4 : Pourquoi fluide ne veut pas dire vrai ?

*Dans la vidéo : 2:42–3:27*

Voici le piège. Le modèle est entraîné à produire du texte probable, pas des faits vérifiés.

| Probable | Vrai |
| --- | --- |
| Sonne naturel | Colle au monde |
| Suit les motifs | Demande une vérification |

Les deux coïncident souvent, d'où l'impression de fiabilité. Mais pas toujours, et il ne peut pas vous dire quand.

> **PROBABLE ≠ VRAI**: souvent pareil, pas toujours ([source](https://arxiv.org/abs/2509.04664))

Un article d'OpenAI l'explique : les hallucinations naissent d'erreurs de classification, quand des affirmations fausses ressemblent à des faits.

> Dur de distinguer faux et vrai, donc des erreurs.

La notation aggrave le problème. Une devinette peut rapporter des points, un blanc rien, donc les modèles apprennent à deviner.

- Une devinette peut rapporter
- Un blanc ne rapporte rien
- Il apprend donc à deviner

La plupart des évaluations récompensent la devinette quand on hésite, donc les modèles deviennent de bons candidats aux examens.

1. Les tests paient la devinette
2. Le modèle vise le score
3. Il devine dans le doute

*L'explication du même article*

Une illustration : posez une question sur un livre qui n'existe pas. Un modèle fluide peut quand même écrire un résumé sûr de lui.

Aucune recherche cachée ne vérifie chaque phrase. La réponse est construite, sauf si l'application ajoute des documents ou une recherche.

| Modèle seul | Modèle plus documents |
| --- | --- |
| Construit sur des motifs | Reçoit le vrai texte |
| Fluide mais parfois faux | Peut le citer |

{{still:4}}

## Partie 5 : Bon pour, mauvais pour

*Dans la vidéo : 3:27–4:19*

Il est bon quand un brouillon plausible aide et que vous pouvez le vérifier : reformuler, traduire, expliquer et chercher des idées.

- Reformuler et résumer
- Traduire et rédiger
- Expliquer, chercher des idées

Le code convient pour une raison claire : vous pouvez l'exécuter, et les tests disent s'il fonctionne.

1. L'exécuter pour vérifier
2. Les tests tranchent
3. Brouillon raté, peu cher

*Des vérifications rapides limitent le risque*

Vérifier coûte peu, donc un brouillon rapide qui s'avère faux vous prend très peu de temps.

> **FACILE À VÉRIFIER**: un brouillon faux coûte peu ([source](https://platform.claude.com/docs/en/test-and-evaluate/strengthen-guardrails/reduce-hallucinations))

Il est faible là où la précision compte : noms et dates rares, calcul exact, et tout ce qu'il n'a jamais appris.

- Noms et dates rares
- Calcul exact
- Ce qu'il n'a pas appris

La documentation de Claude conseille de valider ces détails avec soin, avant de vous y fier.

> Validez les détails importants avec soin.

Même son explication peut tromper. Pour une racine carrée, ses étapes concordaient ; pour un cosinus, il a prétendu un calcul jamais fait.

| Racine carrée de 0,64 | Cosinus d'un grand nombre |
| --- | --- |
| Étapes concordantes | A prétendu calculer |
| Explication fidèle | Aucune preuve trouvée |

{{still:5}}

L'entraînement change le comportement, pas seulement la taille. Des évaluateurs ont préféré un modèle ajusté d'un virgule trois milliard à un GPT trois brut.

> **1.3B > 175B**: modèle ajusté de 1,3 milliard préféré à GPT-3 brut de 175 milliards ([source](https://arxiv.org/abs/2203.02155))

Pourtant les auteurs admettent que le modèle ajusté fait encore des erreurs simples. L'ajustement l'a rendu utile, pas source de vérité.

> Les modèles ajustés font encore des erreurs simples.

Autre limite : il ne voit que ce qui se trouve dans son contexte à cet instant, c'est-à-dire le texte que vous lui donnez.

> **CONTEXTE**: ce qu'il voit en ce moment ([source](https://developers.google.com/machine-learning/crash-course/llm/transformers))

## Partie 6 : Que faire concrètement

*Dans la vidéo : 4:19–4:55*

Une règle simple. Pouvez-vous vérifier la réponse vite ? Si oui, utilisez le brouillon. Sinon, ajoutez des sources et vérifiez.

1. Facile à vérifier ?
2. Oui : le brouillon
3. Non : sources, vérifier

*Plus c'est dur à vérifier, plus il faut des sources*

Demandez ce que coûterait une mauvaise réponse. Une mauvaise idée de film coûte peu ; une mauvaise dose de médicament, beaucoup.

| Enjeu faible | Enjeu élevé |
| --- | --- |
| Une idée de film | Dose de médicament, délais |
| Un coup d'œil suffit | Vérifier à la source |

{{still:6}}

Trois types de réponses exigent toujours la source : les doses de médicament, les délais et les affirmations juridiques.

- Doses de médicament
- Délais
- Affirmations juridiques

Trois habitudes tirées de la documentation de Claude : autoriser je ne sais pas, demander des citations exactes, et vérifier avec des sources.

- Autoriser je ne sais pas
- Demander des citations
- Vérifier avec des sources

Ces habitudes réduisent les erreurs, mais la même documentation précise qu'elles ne les éliminent pas.

> **RÉDUIRE, PAS ÉLIMINER**: effet des habitudes sur les erreurs ([source](https://platform.claude.com/docs/en/test-and-evaluate/strengthen-guardrails/reduce-hallucinations))

Collez une ligne comme celle-ci dans votre prompt : répondez uniquement d'après le texte, et s'il manque, dites je ne sais pas.

## Partie 7 : Dès maintenant, vous saurez quand croire une IA

*Dans la vidéo : 4:55–5:34*

Prochain épisode : RAG, comment laisser l'IA lire vos vrais documents.

> Suite : RAG, l'IA lit de vrais documents

Corrigeons maintenant les trois mythes. Il ne cherche pas sur le web, ne garde pas de copies, et un ton sûr ne prouve rien.

| Mythe | Réalité |
| --- | --- |
| Cherche sur le web | Prédit le morceau suivant |
| Garde des copies de pages | Stocke des motifs appris |
| Un ton sûr a raison | Un ton sûr ne prouve rien |

En résumé : il lit, note et choisit le morceau suivant, d'après des motifs appris sur du texte. Fluide ne veut pas dire vrai.

1. Lire, noter, choisir
2. Motifs appris sur du texte
3. Fluide ≠ vrai

*Un outil puissant, pas une encyclopédie*

Essayez dès maintenant : prenez une réponse de chatbot, vérifiez un fait dedans, et demandez des citations la prochaine fois.

- Prenez une réponse de chatbot
- Vérifiez un fait dedans
- Demandez des citations

Trois cents devinettes et zéro recherche font une réponse fluide, alors la prochaine fois, vérifiez un fait avant d'y croire.

> 300 devinettes, 0 recherche : vérifiez un fait.

## Pour aller plus loin

### Les chiffres de la vidéo et leurs sources

| Chiffre | Ce qu'il signifie | Source |
| --- | --- | --- |
| 1 MORCEAU À LA FOIS | une réponse est une chaîne de choix | [developers.google.com](https://developers.google.com/machine-learning/crash-course/llm/transformers) |
| 10 | autres mots pesés par chaque mot dans une phrase de 11 mots | [developers.google.com](https://developers.google.com/machine-learning/crash-course/llm/transformers) |
| 1.3B > 175B | modèle ajusté de 1,3 milliard préféré à GPT-3 brut de 175 milliards | [arxiv.org](https://arxiv.org/abs/2203.02155) |

### Comment nous avons vérifié

Tous les liens de cette page ont été vérifiés automatiquement le 2026-12-16 : nous ne gardons que les liens qui renvoient HTTP 200 sur un domaine officiel (documentation, dépôts GitHub, articles scientifiques). Les chiffres sans source vérifiable sont exclus du tableau. La voix de cette vidéo est générée par IA et les images sont produites par du code ; les faits ont été vérifiés avec les sources liées. Les chiffres supposés sont des illustrations. Aucun locuteur natif n'a encore relu cette version française.

## À retenir

- Répété tant que la réponse n'est pas finie
- Répété à très grande échelle
- Chaque token est comparé à tous les autres
- Dur de distinguer faux et vrai, donc des erreurs.
- Des vérifications rapides limitent le risque
- Plus c'est dur à vérifier, plus il faut des sources

## Questions fréquentes

### Quelle différence entre Moteur de recherche et Modèle de langage ?

Un moteur de recherche trouve une page qui existe déjà. Un modèle de langage, lui, écrit une réponse toute neuve.

### Quelle différence entre Une base de données et Un modèle de langage ?

Des nombres appris ne sont pas une bibliothèque. Une base de données stocke des enregistrements exacts, un modèle stocke des motifs et construit chaque réponse.

### Quelle différence entre Texas et Californie ?

Il combine des faits au lieu d'en réciter un. Remplacez le Texas par la Californie, et la réponse devient Sacramento.

### Quelle différence entre Ce que vous voyez et Ce que montre la recherche ?

Ensuite il écrit vers ce mot. Seul le texte affiché sort morceau par morceau ; le plan se forme plus tôt.

### Quelle différence entre Probable et Vrai ?

Voici le piège. Le modèle est entraîné à produire du texte probable, pas des faits vérifiés.
