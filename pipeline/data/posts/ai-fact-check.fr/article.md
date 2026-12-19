---
id: video-ai-fact-check
title: Vérifier n'importe quelle réponse d'IA en 5 minutes
description: Vérifier n'importe quelle réponse d'IA en 5 minutes. Résumé par chapitre, chiffres sourcés et conseils à appliquer tout de suite.
date: 2026-12-19
order: 900
category: basics
flow: Choisir trois affirmations>Trouver la source primaire>Noms, dates, chiffres>Citations et liens>Lire en latéral
glance: Vidéo=5:51, 8 chapitres|Sources=1 documents primaires|Vérifié le=2026-12-19
sources: Reduce hallucinations - Claude Platform Docs|https://platform.claude.com/docs/en/test-and-evaluate/strengthen-guardrails/reduce-hallucinations
level: Débutant
verified: 2026-12-19
value: Companion to our own video: chapter timestamps, every number with a verified primary source, an expert layer and an FAQ.
format: video-walkthrough
opening: question
video: verifier-n-importe-quelle-reponse-d-ia-en
status: draft_post
---

Une vérification de chatbot, cinq mille dollars d'amende ? En deux mille vingt-trois, deux avocats ont cru un oui du chatbot, mais les affaires étaient fausses.

Cette page accompagne la vidéo. En plus de la vidéo, vous trouverez les repères de chaque chapitre, un tableau des chiffres avec leurs sources, une partie plus technique et une FAQ.

{{video}}

Le chatbot a dit que les affaires étaient réelles. Elles n'existaient pas, et un tribunal fédéral de New York a sanctionné les avocats.

L'erreur : lire une réponse fluide, hocher la tête, la coller. La bonne habitude : la traiter en brouillon, vérifier l'essentiel, puis l'utiliser.

La solution tient en cinq étapes : choisir trois affirmations, trouver la source primaire, comparer les détails, ouvrir citations et liens, lire en latéral.

Cinq minutes en tout, selon notre règle empirique : une pour choisir, deux pour trouver les sources, deux pour comparer.

Et à la fin, nous appliquons toute la méthode à une fausse réponse d'IA, étape par étape.

## Partie 1 : Choisir trois affirmations

*Dans la vidéo : 0:40–1:12*

Étape un : ne vérifiez pas tout. Vérifiez ce qui compte, les affirmations qui changeraient votre décision si elles étaient fausses.

> Quelle affirmation, si fausse, change ma décision ?

Selon notre règle, c'est souvent trois affirmations, rarement plus. Trois suffisent pour attraper les erreurs qui font mal.

> **3 AFFIRMATIONS**: notre règle : souvent assez, rarement plus ([source](https://platform.claude.com/docs/en/test-and-evaluate/strengthen-guardrails/reduce-hallucinations))

Choisissez ce qui se vérifie et coûte cher si c'est faux : noms, dates, chiffres, et citations ou références.

- Noms de personnes, d'organisations
- Dates et lieux
- Chiffres et prix
- Citations et références

Vérifiez ce qui se vérifie : un nom, une date, un chiffre. Une opinion ou une prévision n'a pas de source à contrôler.

| Vérifiable | Rien à vérifier |
| --- | --- |
| Un nom | Une opinion |
| Une date | Une prévision |
| Un chiffre |  |

{{still:1}}

Les citations demandent un soin particulier, car elles s'inventent facilement. Dans l'affaire, les citations étaient la partie fausse.

1. Citation dans la réponse
2. Facile à inventer
3. À vérifier d'abord

*Dans l'affaire, les citations étaient fausses*

## Partie 2 : Trouver la source primaire

*Dans la vidéo : 1:12–1:48*

Étape deux : trouver une source primaire, là où un fait a été écrit pour la première fois.

> Allez là où le fait a été écrit en premier.

C'est un texte de loi, une page officielle, une étude originale, une décision de justice, ou la documentation d'une entreprise.

- Un texte de loi
- Une page officielle
- Une étude originale
- Une décision de justice
- La doc de l'entreprise

Primaire : docs officielles, décision de justice, étude originale. De seconde main : résumé de blog, réponse de forum, autre réponse d'IA.

| Primaire | Seconde main |
| --- | --- |
| Docs officielles | Un résumé de blog |
| La décision de justice | Une réponse de forum |
| L'étude originale | Une autre IA |

{{still:2}}

La seconde main peut vous orienter vers la source, mais elle n'est pas la preuve elle-même.

> La seconde main oriente. Ce n'est pas une preuve.

Pour chercher : prenez une phrase exacte de la réponse, ajoutez le nom de l'organisation, puis ouvrez la page d'origine.

Rien trouvé après quelques minutes ? Marquez l'affirmation non vérifiée, puis abandonnez-la, ou dites franchement que vous n'avez pas pu la confirmer.

1. Pas de source primaire
2. Marquer non vérifié
3. Abandonner ou le dire

*Pas de source, pas d'affirmation*

## Partie 3 : Noms, dates, chiffres

*Dans la vidéo : 1:48–2:24*

L'étape trois semble ennuyeuse, mais c'est la plus utile. Comparez chaque nom, date et chiffre avec la source.

> Même nom. Même date. Même chiffre.

Faites-le caractère par caractère : copiez le détail de la réponse, trouvez-le sur la page, et comparez côte à côte.

1. Copier depuis la réponse
2. Trouver sur la page
3. Comparer côte à côte

*Chaque caractère compte*

{{still:3}}

Surveillez les petites dérives : un nom proche mais faux, une année décalée d'un an, un chiffre qui a bougé, une unité échangée.

- Un nom proche mais faux
- Une année décalée d'un an
- Un chiffre qui a bougé
- Une unité échangée

Comme des minutes devenues des heures. Les petites erreurs passent, parce que la phrase sonne toujours juste.

> Les petites erreurs passent.

Le guide d'Anthropic prévient que ses techniques réduisent nettement les hallucinations, mais ne les éliminent pas.

> **RÉDUIRE, PAS ÉLIMINER**: le guide d'Anthropic sur les hallucinations ([source](https://platform.claude.com/docs/en/test-and-evaluate/strengthen-guardrails/reduce-hallucinations))

Le conseil du guide est donc clair : toujours valider les informations critiques, surtout pour les décisions à enjeu élevé.

> Toujours valider les informations critiques.

## Partie 4 : Citations et liens

*Dans la vidéo : 2:24–3:34*

Étape quatre : faites aider l'IA. Demandez la citation exacte et le lien derrière chaque affirmation.

> Cite la phrase exacte. Donne-moi le lien.

Le guide d'Anthropic le recommande : le modèle cherche une citation d'appui pour chaque affirmation, et retire celle qu'il ne peut étayer.

1. Chaque affirmation
2. Trouver une citation d'appui
3. Pas de citation : retirer

*Tiré du guide d'Anthropic*

{{still:4}}

Copiez ce prompt. Pour chaque affirmation, une citation exacte et un lien. Sinon, retirez-la. Et autorisez le « je ne sais pas ».

Mais une citation et un lien ne sont que des mots tant qu'on ne les ouvre pas. Alors cliquez sur chaque lien.

> Un lien est une piste, pas une preuve. Ouvrez-le.

Cliquez sur le lien, cherchez la citation dans la page, et si la page ne la contient pas, l'affirmation échoue.

- Cliquer sur le lien
- Chercher la citation dans la page
- Absente : l'affirmation échoue

Ce n'est pas de la théorie. En juin deux mille vingt-trois, un tribunal fédéral de New York a sanctionné deux avocats et leur cabinet de cinq mille dollars.

> **5 000 $**: amende d'un tribunal fédéral : deux avocats et leur cabinet

Ils avaient déposé un mémoire citant des décisions qui n'existaient pas. La décision date du vingt-deux juin deux mille vingt-trois.

> Des décisions qui n'existaient pas.

L'avocat a même demandé au chatbot si Varghese était une vraie affaire. Il a dit oui, trouvable dans les bases juridiques. C'était faux.

> Varghese est-elle une vraie affaire ?

La leçon : demander à la même IA si elle a raison n'est pas vérifier. Un oui de l'IA n'est pas une source.

1. Demander à la même IA
2. Elle dit oui
3. Pas une source

*Un oui de l'IA n'est pas une source*

Le juge a été équitable. Il a écrit qu'il n'y a rien d'intrinsèquement inapproprié à utiliser un outil d'intelligence artificielle fiable.

> Rien d'inapproprié à utiliser un outil d'IA fiable.

Mais les avocats gardent un rôle de garde-fou, pour que leurs dépôts soient exacts. Pour votre travail, le garde-fou, c'est vous.

- Outil d'IA : utilisable
- Avocats : garde-fous
- Votre travail : vous vérifiez

## Partie 5 : Lire en latéral

*Dans la vidéo : 3:34–4:28*

L'étape cinq concerne les sources que vous ne connaissez pas. N'étudiez pas cette page de plus près. Quittez-la.

> Quittez la page. Ouvrez de nouveaux onglets.

Ouvrez de nouveaux onglets et demandez ce que d'autres disent de ceux qui sont derrière. Cela s'appelle la lecture latérale.

1. Quitter la page
2. Ouvrir de nouveaux onglets
3. Qui est derrière ?

*Vérifiez la source, pas seulement la page*

Des chercheurs de Stanford ont comparé des vérificateurs professionnels à des historiens et des étudiants. Les vérificateurs étaient bien plus difficiles à tromper.

| Historiens, étudiants | Vérificateurs |
| --- | --- |
| Lire une page à fond | Lire en latéral |
| Plus faciles à tromper | Plus durs à tromper |

Le programme gratuit Civic Online Reasoning pose trois questions. Qui est derrière ? Quelles preuves ? Que disent les autres ?

- Qui est derrière ?
- Quelles sont les preuves ?
- Que disent les autres ?

Cela s'apprend-il vite ? Dans une expérience aléatoire avec environ cinq cents étudiants, six leçons de cinquante minutes ont aidé.

> **~500 ÉTUDIANTS**: expérience aléatoire, six leçons de 50 min

Après ces leçons, les étudiants repéraient deux fois plus souvent les sites douteux.

> **2X**: plus souvent, les sites douteux repérés

Bonne nouvelle : deux fois plus, après six leçons, avec un programme gratuit. La limite : la moitié des points, sur des sites, pas sur l'IA.

| La bonne nouvelle | La limite |
| --- | --- |
| Deux fois plus | La moitié des points |
| Seulement six leçons | Sur des sites web |
| Programme gratuit | Pas sur l'IA |

{{still:5}}

Appliquez-le à l'IA. La réponse cite une source inconnue ? Ouvrez un nouvel onglet, voyez qui la gère, et qui est d'accord.

1. Source inconnue dans la réponse
2. Ouvrir un nouvel onglet
3. Qui la gère ? Qui confirme ?

*Vérifiez la source, pas seulement l'affirmation*

## Partie 6 : Aller plus loin : une vérification complète

*Dans la vidéo : 4:28–5:17*

Voyons une vérification complète. Imaginons qu'une IA dise qu'une étude de Stanford a rendu les étudiants dix fois meilleurs après une leçon. C'est inventé.

Étape un : choisir les affirmations. Qui a mené l'étude, de combien on s'est amélioré, et après combien de leçons.

- Menée par Stanford
- Dix fois meilleurs
- Après une leçon

La page de Stanford dit environ cinq cents étudiants, six leçons de cinquante minutes, et deux fois plus. Pas dix fois, pas une leçon.

| L'IA a dit (inventé) | La source dit |
| --- | --- |
| Dix fois meilleurs | Deux fois plus |
| Une leçon | 6 leçons de 50 min |
| Taille inconnue | Environ 500 étudiants |

{{still:6}}

Verdict : deux affirmations sur trois échouent. Seule la source, Stanford, tient le coup.

> **2 SUR 3**: affirmations qui échouent à la vérification

Une astuce de plus du guide d'Anthropic : lancer le même prompt plusieurs fois, et comparer les réponses.

1. Lancer plusieurs fois
2. Comparer les réponses
3. Différences : méfiance

*Le désaccord est un signal*

Si les réponses divergent sur un nom ou un chiffre, méfiez-vous de cet endroit. Mais un simple accord ne prouve pas la vérité.

> Le désaccord alerte. L'accord ne prouve rien.

Limites honnêtes : les faits qui changent, comme les prix, exigent une date sur la source. Santé, droit, argent : consultez aussi un professionnel.

- Les prix changent : voir la date
- Santé, droit, argent : un pro

## Partie 7 : Désormais, vérifiez avant de coller

*Dans la vidéo : 5:17–5:51*

Prochain épisode : repérer les arnaques faites par IA.

> Prochain : repérer les arnaques faites par IA

Récapitulons : choisir trois affirmations, trouver la source primaire, comparer les détails, ouvrir citations et liens, lire en latéral.

- Choisir 3 affirmations
- Trouver la source primaire
- Comparer noms, dates, chiffres
- Ouvrir citations et liens
- Source inconnue : lire en latéral

Essayez maintenant : ouvrez votre dernière réponse d'IA, choisissez trois affirmations, et vérifiez-en une auprès d'une source primaire.

1. Ouvrir votre dernière réponse d'IA
2. Choisir 3 affirmations
3. En vérifier 1 à la source

*Cinq minutes, dès maintenant*

Un oui de chatbot a coûté cinq mille dollars, alors la prochaine fois, choisissez trois affirmations, trouvez la source, comparez chaque détail.

> Choisissez trois affirmations, trouvez la source, comparez chaque détail.

## Pour aller plus loin

### Les chiffres de la vidéo et leurs sources

| Chiffre | Ce qu'il signifie | Source |
| --- | --- | --- |
| 3 AFFIRMATIONS | notre règle : souvent assez, rarement plus | [platform.claude.com](https://platform.claude.com/docs/en/test-and-evaluate/strengthen-guardrails/reduce-hallucinations) |

### Comment nous avons vérifié

Tous les liens de cette page ont été vérifiés automatiquement le 2026-12-19 : nous ne gardons que les liens qui renvoient HTTP 200 sur un domaine officiel (documentation, dépôts GitHub, articles scientifiques). Les chiffres sans source vérifiable sont exclus du tableau. La voix de cette vidéo est générée par IA et les images sont produites par du code ; les faits ont été vérifiés avec les sources liées. Les chiffres supposés sont des illustrations. Aucun locuteur natif n'a encore relu cette version française.

## À retenir

- Quelle affirmation, si fausse, change ma décision ?
- Allez là où le fait a été écrit en premier.
- Même nom. Même date. Même chiffre.
- Cite la phrase exacte. Donne-moi le lien.
- Quittez la page. Ouvrez de nouveaux onglets.
- Le désaccord est un signal

## Questions fréquentes

### Quelle différence entre Copier-coller et Brouillon et vérif. ?

L'erreur : lire une réponse fluide, hocher la tête, la coller. La bonne habitude : la traiter en brouillon, vérifier l'essentiel, puis l'utiliser.

### Quelle différence entre Vérifiable et Rien à vérifier ?

Vérifiez ce qui se vérifie : un nom, une date, un chiffre. Une opinion ou une prévision n'a pas de source à contrôler.

### Quelle différence entre Primaire et Seconde main ?

Primaire : docs officielles, décision de justice, étude originale. De seconde main : résumé de blog, réponse de forum, autre réponse d'IA.

### Quelle différence entre Historiens, étudiants et Vérificateurs ?

Des chercheurs de Stanford ont comparé des vérificateurs professionnels à des historiens et des étudiants. Les vérificateurs étaient bien plus difficiles à tromper.

### Quelle différence entre La bonne nouvelle et La limite ?

Bonne nouvelle : deux fois plus, après six leçons, avec un programme gratuit. La limite : la moitié des points, sur des sites, pas sur l'IA.
