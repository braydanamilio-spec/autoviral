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
format: story-case
opening: definition-contrast
value: A "canary question" test to audit a notebook before trusting it, a stated-assumptions source-budget calculation, copy-paste study prompts and a decision table for notebook-per-subject vs one big notebook.
verified: 2026-12-02
---

NotebookLM n'est pas un chatbot qui sait des choses. C'est un lecteur qui ne connaît que ce que vous lui donnez. Cette différence détermine la façon de l'utiliser, la confiance à lui accorder et ce qui peut encore mal tourner. Ce **tutoriel NotebookLM** s'appuie sur un cas illustratif unique qui montre les trois.

Un mot sur le nom d'abord. Google a annoncé en juillet 2026 que NotebookLM s'appelle désormais Gemini Notebook. D'anciens articles, des vidéos et certaines pages d'aide parlent encore de NotebookLM : ce guide emploie les deux noms pour la même famille de produits.

## Ce que c'est, et ce que ce n'est pas

La [page d'aide de Google](https://support.google.com/gemininotebook/answer/16164461) décrit l'ajout à un carnet de sources comme des PDF, des sites web, des vidéos YouTube, des fichiers audio, des Google Docs et des Google Slides, avec des réponses de chat fondées sur ces sources et accompagnées de citations. C'est donc un carnet ancré dans vos sources, pas un assistant généraliste qui accepte des fichiers en passant.

Le changement de nom est expliqué dans l'article de Google [NotebookLM devient Gemini Notebook](https://blog.google/innovation-and-ai/products/gemini-notebook/notebooklm-gemini-notebook/) et dans une [note de Workspace Updates](https://workspaceupdates.googleblog.com/2026/07/notebooklm-now-gemini-notebook.html) qui précise que les carnets partagés et les liens existants continuent de fonctionner. Menus, formules et disponibilité varient selon le compte et le pays : considérez toute liste d'étapes, la nôtre comprise, comme un modèle, et suivez ce qu'affiche votre écran.

Le mécanisme sous le capot est la recherche de passages : l'outil retrouve des extraits dans vos fichiers et répond à partir d'eux. Notre [guide du RAG](@guide:rag) explique l'idée, et celui sur la [fenêtre de contexte](@guide:context) pourquoi un modèle ne peut pas lire un texte illimité d'un seul coup.

## Cas illustratif : douze PDF et une revue de littérature

Ce scénario est illustratif, pas le compte rendu d'un test réel. Un étudiant en master prépare une revue de littérature avec douze fichiers : trois articles de revue, un rapport institutionnel, des diapositives de cours et plusieurs polycopiés scannés. Il en a lu deux. Un chatbot généraliste ne voit pas ces fichiers, et feuilleter dix documents pour retrouver une statistique à moitié mémorisée prend un temps fou.

L'histoire sous forme de chronologie :

```text
1. Créer un carnet réservé à cette revue. Y ajouter les douze fichiers. Les renommer
   (« Martin 2023 enquête », pas « scan_0034 »).
2. Question large :  « Quels sont les principaux arguments de ces sources, et où divergent-elles ? »
3. Réponse :         quatre thèmes, chacun avec des citations.
4. Clic sur la citation du thème 2 : le passage décrit une position OPPOSÉE.
   -> la réponse avait exagéré l'accord entre les sources.
5. Nouvelle demande : « Réécris le thème 2 en n'utilisant que les sources qui l'appuient,
   et liste celles qui défendent le contraire. »
6. Question :        « Définis <terme clé> dans chaque source. Cite la formulation exacte. »
   -> deux auteurs emploient le terme différemment. Cela devient un paragraphe de la revue.
7. Il rédige sa propre analyse et cite les œuvres originales. L'outil lui a dit où lire ;
   il n'a pas écrit le mémoire.
```

## Ce que le cas montre

Trois enseignements se transposent à votre propre travail.

**La première réponse est une carte, pas une conclusion.** L'étape 4 contient toute la leçon : une citation placée à côté d'une phrase ne prouve pas la phrase. Traitez la première réponse comme une liste d'endroits à lire.

**Affiner vaut mieux que redemander.** L'étape 5 a changé la consigne, pas seulement la formulation. Demander les sources qui disent le contraire oblige l'outil à montrer ce qu'il avait laissé de côté. Voici des demandes qui cherchent des preuves :

- « Liste toutes les affirmations sur X, avec la source de chacune. »
- « Compare la définition de Y dans la source A et la source B. Cite les termes exacts. »
- « Que dit ce document sur Z ? S'il ne le dit pas, indique-le. »

La dernière est la plus importante. Un outil ancré dans des sources réduit le risque de faits inventés, sans le supprimer. Pour formuler des demandes plus nettes, consultez notre guide des [prompts efficaces](@guide:prompts).

**Les supports générés sont des brouillons.** La page d'aide cite des formats comme les guides d'étude, les synthèses, les Audio Overviews et les cartes mentales, et des pages voisines couvrent les cartes mémoire et les quiz. La disponibilité change : regardez les options dans votre propre carnet.

| Production | À vérifier avant de s'y fier |
| --- | --- |
| Guide d'étude | Points manquants ou déformés |
| Cartes mémoire et quiz | Questions fausses ou ambiguës |
| Résumé audio | Un résumé oral peut lisser les nuances |
| Synthèse ou rapport | Citations et dates |
| Carte mentale | Les liens entre les idées sont-ils réels ? |

## Là où le cas aurait pu mal tourner

Si l'une de ces situations s'était présentée, la même méthode aurait échoué sans bruit.

- Une source manquante, périmée ou fausse produit des réponses manquantes, périmées ou fausses. L'outil ne peut pas deviner qu'une édition plus récente existe.
- Les polycopiés scannés avec colonnes, tableaux ou notes de bas de page peuvent être mal extraits. Comparez un tableau avec le PDF.
- Les documents confidentiels ou personnels exigent d'abord une vérification de la politique applicable. Lisez les conditions de Google et les règles de votre établissement ou de votre entreprise, et voyez notre guide pour [utiliser l'IA en sécurité](@guide:safety). La CNIL propose aussi des [premiers repères sur l'usage d'une IA générative](https://cnil.fr/fr/comment-deployer-une-ia-generative-la-cnil-apporte-de-premieres-precisions).
- Les devoirs et mémoires ont leurs propres règles : suivez la charte de votre université ou de votre école.

Pour combiner l'outil avec d'autres solutions sans dépenser, voyez notre [méthode de travail gratuite](@guide:free-workflow). Si vous atteignez une limite de sources ou de taille de fichier, consultez les pages d'aide actuelles de Google, car plafonds et fonctions de chaque formule changent.

## Aller plus loin : registre des affirmations, dérive des citations et test du canari

Ne copiez jamais la sortie de l'outil telle quelle. Consignez chaque affirmation que vous utilisez vraiment.

```text
| Affirmation (mes mots) | Fichier source | Page / section | Passage ouvert et vérifié ? | Notes |
| ---------------------- | -------------- | -------------- | --------------------------- | ----- |
| <affirmation>          | <fichier>      | <p. 12>        | oui / non                   |       |
```

Un prompt qui alimente ce registre :

```text
Liste les cinq affirmations les plus importantes sur <sujet>. Pour chacune, donne : l'affirmation
en une phrase, le nom de la source et la phrase exacte qui l'appuie. Si une affirmation n'a pas
d'appui direct, écris « aucun appui direct ».
```

La défaillance à surveiller est la **dérive des citations** : le passage cité est proche de l'affirmation mais ne la soutient pas. Lisez la phrase, pas seulement le numéro de page. La recherche a aussi un angle mort : si le bon passage n'est jamais retrouvé, la réponse peut l'ignorer sans le dire. Demandez donc au carnet de lister ce qu'il n'a pas trouvé.

Avant de faire confiance à un carnet, vous pouvez l'auditer avec trois questions « canari » :

1. Une question dont la réponse figure en toutes lettres dans une source (test de lecture).
2. Une question qui demande de croiser deux sources (test de synthèse).
3. Une question dont la réponse ne figure dans **aucune** source (test d'honnêteté). Si l'outil répond avec aplomb au lieu de signaler l'absence, durcissez vos consignes et vérifiez davantage.

Un PDF scanné sans texte exploitable peut être mal lu : ce test le révèle en une minute.

Un ordre de grandeur sur les plafonds, avec hypothèses : d'après l'aide de Google, une source peut contenir jusqu'à 500 000 mots (ou 200 Mo en import local), et l'offre gratuite limite le nombre de sources par carnet, 50 selon la [page d'aide sur l'ajout de sources](https://support.google.com/gemininotebook/answer/16215270) consultée le 2 décembre 2026 (à revérifier). Hypothèses illustratives : douze PDF de 40 pages à 450 mots par page, soit environ 216 000 mots. Les plafonds ne sont pas le vrai problème : c'est la cohérence du corpus qui limite la qualité, car un carnet mêlant trois matières donne des réponses diluées.

| Situation | Meilleur choix | Contrepartie |
| --- | --- | --- |
| Beaucoup de fichiers, besoin de réponses citées | Carnet ancré dans les sources | Vérifier les limites actuelles de la formule |
| Un seul document court | Le coller dans n'importe quel assistant | Rapide, mais sans interface de citations |
| Faits qui dépassent vos fichiers | Assistant généraliste et vérifications sur le web | Plus de risques de détails inventés |
| Matériel confidentiel | Ni l'un ni l'autre avant vérification de la politique | Anonymiser ou s'abstenir |

**Quand ces conseils ne s'appliquent pas.** Si vos sources sont minuscules, ou si la réponse recherchée n'y figure pas, un carnet ajoute de la friction. Et le registre est excessif pour une lecture de loisir : réservez-le aux cas où vous citerez, publierez ou déciderez à partir du résultat.

Avant de vous appuyer sur une réponse, parcourez la [fiche anti-hallucinations](@res:hallucination) : elle donne une routine simple pour repérer les affirmations assurées mais fausses.

## À retenir

- NotebookLM, désormais Gemini Notebook, répond à partir des sources que vous ajoutez et affiche des citations.
- Un sujet par carnet donne des réponses plus nettes qu'un tas de fichiers mélangés.
- Demandez des preuves et ce qui manque, puis ouvrez vous-même les citations.
- Guides d'étude, quiz et résumés audio sont des brouillons à contrôler, pas des faits acquis.
- Limites, fonctions et noms changent : les pages d'aide actuelles de Google font référence.

## Questions fréquentes

### À quoi sert NotebookLM ?

À interroger, résumer et organiser vos propres documents : PDF, pages web, notes. Les réponses viennent de vos sources et comportent des citations. Étudiants, chercheurs et professionnels s'en servent pour assimiler plus vite de grandes quantités de lecture.

### NotebookLM et Gemini Notebook, est-ce la même chose ?

Google a annoncé en juillet 2026 que NotebookLM s'appelle désormais Gemini Notebook. Les carnets et liens existants sont censés continuer de fonctionner, et certaines pages d'aide ou tutoriels utilisent encore l'ancien nom. Consultez les pages actuelles de Google pour votre compte.

### NotebookLM est-il gratuit ?

La disponibilité et les limites dépendent du type de compte Google et évoluent : nous ne citons donc pas de chiffres définitifs. Consultez les pages d'aide actuelles de Google et le détail de votre formule pour savoir ce qui est inclus.

### NotebookLM peut-il se tromper ?

Oui. S'appuyer sur des sources réduit les réponses inventées sans éliminer les erreurs de lecture, les manques de contexte ou les défauts d'extraction d'un texte mal numérisé. Ouvrez les citations et comparez avec le document d'origine.

### Puis-je importer des documents privés ou confidentiels ?

Seulement si vous avez le droit de les partager et que vous avez lu les conditions de confidentialité du produit et les règles de votre organisation. En cas de doute, n'importez pas le fichier : utilisez des documents publics ou anonymisés pour apprendre l'outil.
