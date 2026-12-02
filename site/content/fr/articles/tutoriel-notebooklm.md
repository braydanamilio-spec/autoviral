---
id: notebooklm-guide
title: Tutoriel NotebookLM : étudier avec vos propres PDF
description: Tutoriel NotebookLM : créez un carnet, ajoutez vos PDF, posez des questions avec citations et vérifiez les réponses pour réviser sereinement.
date: 2026-12-28
publish_at: 2026-12-28T10:00
order: 103
category: workflows
tags: NotebookLM|études|sources
tagkeys: notebooklm|study|sources
flow: Rassembler les sources>Créer le carnet>Poser des questions>Vérifier les citations>Produire une synthèse
glance: Principe=l'IA répond à partir de vos documents|Atout=des réponses avec citations vers la source|Limite=vérifier, car l'outil peut se tromper
anchors: tutoriel NotebookLM|NotebookLM|utiliser NotebookLM|NotebookLM pour réviser|carnet NotebookLM
sources: Aide Google : présentation de NotebookLM|https://support.google.com/gemininotebook/answer/16164461;;Aide Google : créer un carnet|https://support.google.com/gemininotebook/answer/16206563;;Aide Google : questions fréquentes|https://support.google.com/gemininotebook/answer/16269187;;Aide Google : ajouter des sources|https://support.google.com/gemininotebook/answer/16215270;;CNIL : déployer une IA générative|https://cnil.fr/fr/comment-deployer-une-ia-generative-la-cnil-apporte-de-premieres-precisions
related: rag, context, hallucination, safety
level: Débutant
value: A "canary question" test to audit a notebook before trusting it, a stated-assumptions source-budget calculation, copy-paste study prompts and a decision table for notebook-per-subject vs one big notebook.
verified: 2026-12-02
---

Inès a trois semaines avant un examen et un dossier qui ressemble à une avalanche : quatorze PDF de cours, deux articles, une captation vidéo et ses notes prises en vrac. Elle a essayé de tout coller dans un assistant généraliste, qui lui a répondu avec aplomb, mais en citant des choses qui ne figuraient nulle part dans ses documents. Elle change de méthode : elle dépose ses sources dans un carnet NotebookLM, pose ses questions, et clique sur chaque citation pour retrouver le passage d'origine. Son outil devient enfin un partenaire d'étude qui répond à partir de **ses** documents.

Ce **tutoriel NotebookLM** vous explique comment fonctionne l'outil de Google, comment créer un premier carnet, quelles questions poser, comment vérifier les réponses et où se situent ses limites. Les fonctions et les conditions d'accès évoluent : appuyez-vous sur les pages d'aide officielles pour les détails à jour.

## NotebookLM, c'est quoi exactement ?

NotebookLM est un outil de Google qui s'appuie sur des documents que vous lui fournissez. Plutôt que de répondre depuis tout ce qu'il a « appris » à l'entraînement, il se concentre sur vos sources, et ses réponses s'accompagnent de citations qui renvoient aux passages utilisés. C'est le principe de la génération augmentée par récupération, que notre article sur le [RAG pour débutants](@guide:rag) explique sans jargon.

Selon la [page d'aide de Google](https://support.google.com/gemininotebook/answer/16164461), vous pouvez y ajouter notamment des PDF, des sites web, des vidéos YouTube, des fichiers audio, des Google Docs et des Google Slides. À partir de ces sources, l'outil peut répondre à vos questions avec des citations, et produire des formats dérivés comme des synthèses audio, des guides d'étude, des documents de synthèse ou des cartes mentales.

Petite remarque de vocabulaire : certaines pages d'aide récentes de Google désignent l'outil sous le nom « Gemini Notebook », tandis que d'autres parlent de NotebookLM. Si vous voyez les deux noms, il s'agit du même produit tel que présenté par Google à ce jour, et ces appellations peuvent encore changer.

## Ce que NotebookLM fait bien (et moins bien)

Il est généralement efficace pour :

- retrouver rapidement une information dans un grand ensemble de documents ;
- comparer plusieurs sources sur un même thème ;
- résumer un chapitre, un rapport ou un article ;
- générer des questions de révision à partir de vos cours ;
- préparer un plan ou un fil conducteur à partir de vos notes.

Il est moins adapté pour :

- répondre à des questions dont la réponse ne figure pas dans vos sources (l'outil peut d'ailleurs ne pas répondre dans ce cas, selon Google) ;
- remplacer la lecture attentive d'un texte important ;
- fournir une expertise médicale, juridique ou financière : Google rappelle que l'outil peut faire des erreurs et qu'il faut consulter un professionnel qualifié pour ces sujets.

Gardez en tête qu'une citation n'est pas une preuve : elle vous indique où regarder, c'est à vous de lire le passage.

## Avant de commencer : accès et limites

Les points suivants viennent de l'aide officielle de Google et peuvent changer :

- Il faut être connecté avec un compte Google, et l'outil est disponible dans les pays et territoires pris en charge. Une vérification d'âge peut s'appliquer.
- Avec un compte professionnel ou scolaire, l'accès peut demander l'activation par un administrateur.
- La taille d'une source est limitée : la page d'aide mentionne jusqu'à 500 000 mots par source, ou jusqu'à 200 Mo pour un fichier importé depuis votre ordinateur.
- Les limites d'usage (nombre de questions, de synthèses audio, de sources par carnet) varient selon l'offre. Nous ne détaillons pas tous les chiffres ici, car ils changent : consultez la page des offres et la FAQ de Google avant de vous lancer dans un gros projet.

## Votre premier carnet, pas à pas

1. **Rassemblez vos sources.** Triez avant d'importer : cours à jour, articles pertinents, notes lisibles. Des PDF scannés de mauvaise qualité donnent de moins bons résultats.
2. **Créez un carnet.** Connectez-vous avec votre compte Google, ouvrez NotebookLM et créez un nouveau carnet, comme décrit dans la [page d'aide dédiée](https://support.google.com/gemininotebook/answer/16206563).
3. **Ajoutez vos sources.** Importez vos PDF, collez des liens ou ajoutez des documents depuis Google Drive. Donnez à chaque fichier un nom clair.
4. **Posez une première question simple**, par exemple : « Quels sont les trois thèmes principaux de ces documents ? »
5. **Cliquez sur les citations** pour vérifier que le passage cité dit bien ce que la réponse affirme.
6. **Affinez** en posant des questions plus ciblées, puis demandez un format de sortie : plan, guide d'étude, questions de révision.
7. **Enregistrez ce qui est utile** dans vos notes, en gardant la référence à la source.

Un carnet par thème fonctionne mieux qu'un carnet fourre-tout : plus vos sources sont cohérentes, plus les réponses restent ciblées.

### Quelles questions poser ?

Quelques formulations qui donnent de bons résultats :

- « Résume le chapitre sur [sujet] en dix lignes et cite les passages. »
- « Compare ce que disent la source A et la source B sur [question]. Où sont-elles en désaccord ? »
- « Quelles sont les définitions importantes dans ces documents ? Présente-les dans un tableau. »
- « Pose-moi cinq questions de révision sur [sujet], puis donne la réponse avec sa source. »
- « Qu'est-ce que ces documents ne disent pas sur [sujet] ? »

La dernière est précieuse : elle aide à repérer les trous de votre dossier au lieu de laisser l'outil les masquer.

## Vérifier les réponses, un réflexe indispensable

NotebookLM réduit le risque d'invention parce qu'il s'ancre dans vos documents, mais ne le supprime pas. Une réponse peut mal interpréter un passage, omettre une nuance ou mélanger deux sources. Google précise d'ailleurs que l'outil peut faire des erreurs. Pour limiter les risques :

- ouvrez la citation et relisez la phrase d'origine ;
- méfiez-vous des réponses trop nettes sur des sujets où vos sources sont contradictoires ;
- recoupez les chiffres, dates et définitions importants avec le texte ;
- ne copiez jamais une synthèse dans un devoir ou un rapport sans l'avoir relue.

Notre article sur les [hallucinations de l'IA](@guide:hallucination) détaille ces pièges, et la [fiche pratique sur les hallucinations](@res:hallucination) vous donne une liste de vérifications rapide à garder sous la main.

## Confidentialité : que mettre dans un carnet ?

Vos sources sont envoyées à un service en ligne. Les carnets sont privés par défaut, selon l'aide de Google, mais vous pouvez les partager avec des personnes précises ou publiquement. Quelques précautions raisonnables :

- ne chargez pas de documents contenant des données personnelles ou confidentielles sans connaître les règles de votre établissement ou de votre employeur ;
- vérifiez les paramètres de partage avant d'inviter quelqu'un ;
- lisez la politique de confidentialité du service pour savoir comment vos contenus sont traités ;
- respectez les droits d'auteur des documents que vous importez, surtout si vous partagez le carnet.

La CNIL propose des [premiers repères sur l'usage d'une IA générative](https://cnil.fr/fr/comment-deployer-une-ia-generative-la-cnil-apporte-de-premieres-precisions), et notre guide pour [utiliser l'IA en sécurité](@guide:safety) rappelle les règles de base. Pour comprendre pourquoi la longueur de vos sources compte, lisez aussi l'article sur la [fenêtre de contexte](@guide:context).

## Aller plus loin : auditer un carnet avant de lui faire confiance

### Le test des questions témoins

Avant de réviser, vérifiez que le carnet lit bien vos fichiers. Posez trois questions dont **vous** connaissez la réponse :

1. Une question dont la réponse figure en toutes lettres dans une source (test de lecture).
2. Une question qui demande de croiser deux sources (test de synthèse).
3. Une question dont la réponse ne figure dans **aucune** source (test d'honnêteté). Si l'outil répond avec aplomb au lieu de dire que l'information manque, durcissez vos consignes et vérifiez davantage.

Un PDF scanné sans texte exploitable peut être mal lu : ce test le révèle en une minute.

### Un budget de sources, avec hypothèses

D'après l'aide de Google, une source peut contenir jusqu'à 500 000 mots (ou 200 Mo en import local), et l'offre gratuite autorise un nombre limité de sources par carnet : 50 selon la [page d'aide sur l'ajout de sources](https://support.google.com/gemininotebook/answer/16215270) consultée le 2 décembre 2026, à revérifier. Hypothèses illustratives : 14 PDF de 40 pages, 450 mots par page, soit environ 252 000 mots au total. Les plafonds ne sont donc pas le vrai problème. Ce qui limite la qualité, c'est la cohérence du corpus : un carnet mêlant trois matières donne des réponses diluées.

| Choix | Quand | Compromis |
| --- | --- | --- |
| Un carnet par matière | Révisions, un examen | Réponses ciblées ; plusieurs carnets à gérer |
| Un carnet par projet (mémoire, dossier) | Sources qui se complètent | Bon pour comparer ; il faut nommer clairement les fichiers |
| Un carnet fourre-tout | À éviter | Réponses plus floues |

### Deux consignes à copier

```
Rôle : examinateur. À partir des seules sources de ce carnet, pose-moi une question
sur [chapitre], attends ma réponse, puis corrige-la en citant le passage exact.
Si mon erreur vient d'une confusion entre deux notions, dis-le.
```

```
Pour chaque affirmation de ta réponse, indique la source et la citation.
Termine par : « Points non couverts par les sources : » avec la liste.
```

### Pièges rencontrés en pratique

- **Citation qui ne dit pas ce que la réponse prétend** : cliquez, relisez.
- **Sources contradictoires** : la réponse peut lisser le désaccord. Demandez-le explicitement.
- **Version périmée d'un cours** : un ancien fichier laissé dans le carnet pollue les réponses. Supprimez-le.
- **Partage accidentel** : revérifiez les droits avant d'inviter quelqu'un.

**Quand ces conseils ne s'appliquent pas.** Pour un texte court que vous lisez en dix minutes, lisez-le directement. Pour un sujet médical, juridique ou financier à enjeu réel, l'outil ne remplace pas un professionnel, comme le rappelle Google. Et si votre établissement interdit l'envoi de ses documents vers un service externe, suivez cette règle.

## Une routine de révision qui fonctionne

Voici une façon concrète d'organiser trois semaines de préparation :

- **Semaine 1, comprendre** : un carnet par matière, des résumés de chapitres, une liste des notions à maîtriser.
- **Semaine 2, s'entraîner** : questions de révision générées, réponses vérifiées dans la source, notes personnelles sur ce qui pose problème.
- **Semaine 3, consolider** : synthèse en une page par chapitre, relue et corrigée à la main, puis questions sur vos zones faibles.

L'outil sert de partenaire, pas de substitut : c'est votre compréhension qui est évaluée, pas celle de l'IA. Si vous voulez ensuite relier vos outils d'étude à un workflow plus large, notre [guide du workflow gratuit](@guide:free-workflow) peut vous inspirer, et la [page de contact](@page:contact) reste ouverte si vous souhaitez nous suggérer un sujet.

Avant de passer à l'action, prenez la [liste de vérifications sur les hallucinations](@res:hallucination) et collez-la en tête de votre carnet : elle vous rappellera, à chaque session, les contrôles à faire avant de faire confiance à une réponse.

## À retenir

- NotebookLM répond à partir des sources que vous ajoutez (PDF, sites, vidéos, documents), avec des citations vers les passages.
- Un carnet par thème, avec des sources triées et bien nommées, donne de meilleurs résultats.
- Cliquez sur les citations : elles indiquent où regarder, mais ne remplacent pas votre relecture.
- Limites, offres et noms de l'outil changent : consultez l'aide officielle de Google.
- Ne chargez pas de documents sensibles sans connaître les règles de confidentialité applicables.

## Questions fréquentes

### NotebookLM est-il gratuit ?

Google propose un accès de base, avec des limites d'usage qui augmentent dans les offres supérieures, selon sa page d'aide. Les quotas et les tarifs changent : consultez la page des offres et la FAQ officielle pour connaître les conditions actuelles dans votre pays.

### Quels types de fichiers peut-on ajouter ?

La page d'aide de Google mentionne des PDF, des sites web, des vidéos YouTube, des fichiers audio, des Google Docs et des Google Slides. La liste peut évoluer. La taille d'une source est aussi limitée : vérifiez les plafonds en vigueur avant d'importer un gros fichier.

### NotebookLM peut-il se tromper ?

Oui. Même ancré dans vos documents, l'outil peut mal interpréter un passage ou omettre une nuance, et Google précise qu'il peut faire des erreurs. Cliquez sur les citations, relisez le passage d'origine et recoupez les informations importantes.

### Quelle différence avec ChatGPT ou Gemini ?

Un assistant généraliste répond d'abord depuis ce qu'il a appris à l'entraînement, alors que NotebookLM est conçu pour répondre à partir des sources de votre carnet, avec des citations. Les deux types d'outils se complètent : l'un pour explorer, l'autre pour travailler sur un corpus précis.

### Mes documents sont-ils visibles par d'autres ?

Selon l'aide de Google, un carnet est privé par défaut et peut être partagé avec des personnes précises ou publiquement. Vérifiez les icônes et les paramètres de partage avant d'inviter quelqu'un, et lisez la politique de confidentialité pour savoir comment vos contenus sont traités.
