---
id: video-ai-summarize-pdf
title: Résumer un long PDF avec l'IA sans perdre les faits : citations, sections, 3 contrôles
description: Résumer un long PDF avec l'IA sans perdre les faits : citations, sections, 3 contrôles. Résumé par chapitre, chiffres sourcés et conseils à appliquer…
date: 2026-12-27
order: 900
category: basics
flow: Pourquoi les longs PDF dérapent>Étape 1 : citations et pages>Étape 2 : une section à la fois>Étape 3 : vérifier trois affirmations>Approfondir : perdu au milieu
glance: Vidéo=5:16, 7 chapitres|Sources=6 documents primaires|Vérifié le=2026-12-27
sources: [2307.03172] Lost in the Middle: How Language Models Use Long Contexts|https://arxiv.org/abs/2307.03172;;Lost in the Middle: How Language Models Use Long Contexts - ACL Anthology|https://aclanthology.org/2024.tacl-1.9/;;Prompting best practices - Claude Platform Docs|https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices;;Reduce hallucinations - Claude Platform Docs|https://platform.claude.com/docs/en/test-and-evaluate/strengthen-guardrails/reduce-hallucinations;;Context windows - Claude Platform Docs|https://platform.claude.com/docs/en/build-with-claude/context-windows;;PDF support - Claude Platform Docs|https://platform.claude.com/docs/en/build-with-claude/pdf-support
level: Débutant
verified: 2026-12-27
value: Companion to our own video: chapter timestamps, every number with a verified primary source, an expert layer and an FAQ.
format: video-walkthrough
opening: question
video: resumer-un-long-pdf-avec-l-ia-sans
status: draft_post
---

Pourquoi la précision chute-t-elle de 76 à 54 % ? Seule la place d'un fait a changé.

Cette page accompagne la vidéo. En plus de la vidéo, vous trouverez les repères de chaque chapitre, un tableau des chiffres avec leurs sources, une partie plus technique et une FAQ.

{{video}}

Votre résumé de PDF cache le même risque. Vous voyez des phrases fluides. Vous ne voyez ni la page, ni un chiffre modifié.

La solution tient en trois étapes, et la dernière consiste à vérifier trois affirmations vous-même, sur la page.

Une : demander des citations avec numéros de page. Deux : une section à la fois. Trois : vérifier trois affirmations.

D'abord, pourquoi les longs PDF dérapent. Puis les trois étapes. Puis l'étude derrière ces deux chiffres.

## Partie 1 : Pourquoi les longs PDF dérapent

*Dans la vidéo : 0:29–1:11*

D'abord, la taille. La documentation PDF d'Anthropic indique qu'une page coûte en général mille cinq cents à trois mille tokens de texte.

> **1500–3000**: tokens par page, texte seul ([source](https://platform.claude.com/docs/en/build-with-claude/pdf-support))

Chaque page entre aussi sous forme d'image, ce qui ajoute au plus mille cinq cent soixante-huit tokens.

> **≤ 1568**: tokens d'image en plus par page ([source](https://platform.claude.com/docs/en/build-with-claude/pdf-support))

Un rapport supposé de trois cents pages : à mille cinq cents par page, quatre cent cinquante mille tokens. À trois mille, neuf cent mille.

| À 1500 par page | À 3000 par page |
| --- | --- |
| 300 × 1500 | 300 × 3000 |
| = 450000 tokens | = 900000 tokens |

{{still:1}}

Une requête accepte au plus six cents pages avec une fenêtre d'un million de tokens, mais cent avec deux cent mille.

- Fenêtre 1M tokens : 600 pages max
- Fenêtre 200K tokens : 100 pages max
- Un PDF dense la remplit plus vite

Et tout faire tenir, ce n'est pas comprendre. La documentation prévient : plus de contexte n'est pas forcément mieux.

> Plus de contexte n'est pas forcément mieux.

Quand le nombre de tokens grandit, la précision et le rappel se dégradent. La documentation nomme cet effet context rot.

> **CONTEXT ROT**: plus de tokens, moins de précision et de rappel ([source](https://platform.claude.com/docs/en/build-with-claude/context-windows))

Imaginez, à titre d'illustration et non de mesure : une longue entrée, un rappel plus flou, et des trous comblés par du texte plausible.

1. Longue entrée
2. Rappel plus flou
3. Trous comblés

*Une illustration, pas une mesure*

## Partie 2 : Étape 1 : citations et pages

*Dans la vidéo : 1:11–2:04*

Étape un. Pour les longs documents, Anthropic conseille de demander au modèle de citer d'abord les passages utiles.

> Citez d'abord les passages utiles, puis répondez.

Cela le garde sur le vrai texte : trouver les passages, citer chaque page, et seulement ensuite répondre.

1. Trouver les passages
2. Citer chaque page
3. Puis répondre

*Les preuves avant la réponse*

Voici une consigne à copier. Citez les passages qui répondent à ma question, avec le numéro de page de chaque citation.

S'il n'y en a aucune, dites : aucune citation pertinente. Puis répondez en vous appuyant seulement sur ces citations.

Pourquoi des numéros de page ? On ouvre la page exacte en quelques secondes. Une citation inventée n'y sera pas. Sans citation, pas encore de preuve.

- Ouvrir la page exacte
- Citation inventée : introuvable
- Pas de citation : pas de preuve

Autorisez le modèle à dire je ne sais pas. Le guide affirme que cela peut réduire fortement les fausses informations.

> Si ce n'est pas dans le document, dites-le.

Un simple résumé donne un texte fluide sans rien à vérifier. Citations d'abord met une preuve près de chaque affirmation, donc la vérification est rapide.

| Résumé simple | Citations d'abord |
| --- | --- |
| Texte fluide | Citation et page |
| Rien à vérifier | Vérification rapide |

{{still:2}}

Attention : le guide dit que ces techniques réduisent les hallucinations sans les éliminer. Moins d'erreurs, pas zéro.

> **MOINS ≠ ZÉRO**: les citations réduisent les erreurs, pas toutes ([source](https://platform.claude.com/docs/en/test-and-evaluate/strengthen-guardrails/reduce-hallucinations))

## Partie 3 : Étape 2 : une section à la fois

*Dans la vidéo : 2:04–2:42*

Étape deux. N'envoyez pas tout le PDF d'un coup. Découpez par chapitre, résumez chaque partie, puis fusionnez.

1. Découper par chapitre
2. Résumer chaque partie
3. Fusionner les notes

*La doc conseille aussi de découper les PDF denses*

Une consigne pour une partie : la partie trois seulement, pages quarante et une à cinquante-huit, en cinq puces.

Chaque puce reçoit une citation et son numéro de page. Et aucune connaissance extérieure, du tout.

Pour la fusion, donnez au modèle seulement vos notes courtes, et dites-lui de garder chaque numéro de page.

- Seulement des notes vérifiées
- Garder chaque numéro de page
- La copie finale reste vérifiable

Notre logique, pas un test comparatif : de petites parties prêtent moins à confusion, et de petites notes se vérifient facilement.

| Un gros prompt | Section par section |
| --- | --- |
| Tout le PDF d'un coup | Une partie par essai |
| Les pages denses saturent la fenêtre | Petites notes vérifiables |

{{still:3}}

Un piège : un tableau peut commencer dans une partie et finir dans la suivante. Chevauchez quelques lignes, puis revérifiez les chiffres.

- Faits à cheval sur deux parties
- Chevaucher quelques lignes
- Revérifier noms et chiffres

## Partie 4 : Étape 3 : vérifier trois affirmations

*Dans la vidéo : 2:42–3:34*

Étape trois. Choisissez trois affirmations : un chiffre ou une date, un nom ou une citation, et une qui vous a surpris.

- 1 chiffre ou date
- 1 nom ou citation
- 1 affirmation surprenante

Vérifiez surtout la surprise. Si cette affirmation est fausse, cela change votre lecture de tout le document.

> Vérifiez surtout la surprise.

Pour que le modèle se vérifie lui-même : pour chaque affirmation, trouver une citation directe qui la soutient.

Pas de citation ? Alors supprimez l'affirmation, et marquez la suppression avec des crochets vides.

Vient ensuite la part humaine : ouvrir la page citée, lire la citation en contexte, et comparer le chiffre ou le nom.

1. Ouvrir la page citée
2. La lire en contexte
3. Valider ou marquer faux

*Un raté : relancer cette section*

Un exemple supposé : le résumé dit douze semaines, avec la page quatorze. La page quatorze indique en fait huit semaines.

| Le résumé dit | La page 14 dit |
| --- | --- |
| 12 semaines | 8 semaines |
| Cite la page 14 | Écart |

C'est une erreur sur trois. Relancez toute cette section, et vérifiez aussi ses autres affirmations.

> **1 SUR 3**: affirmations ratées : relancer la section ([source](https://platform.claude.com/docs/en/test-and-evaluate/strengthen-guardrails/reduce-hallucinations))

Soyons honnêtes sur trois contrôles. Ils repèrent vite les erreurs évidentes et les fausses citations. Ils ne prouvent pas que le reste est juste.

| Ils montrent | Ils ne prouvent pas |
| --- | --- |
| Les erreurs évidentes, vite | Que tout le reste est juste |
| Si les citations existent | Que rien d'important manque |

{{still:4}}

Pour un contrat ou un article médical, lisez vous-même les pages clés. Un échantillon n'est pas une preuve.

> Un échantillon n'est pas une preuve.

## Partie 5 : Approfondir : perdu au milieu

*Dans la vidéo : 3:34–4:38*

Allons plus loin. En deux mille vingt-trois, Nelson Liu et ses collègues ont publié un article intitulé Lost in the Middle.

> Lost in the Middle

Il est ensuite paru dans la revue TACL, volume douze, en deux mille vingt-quatre.

> **TACL 2024**: revue, volume 12 ([source](https://aclanthology.org/2024.tacl-1.9/))

Le test : dix, vingt ou trente documents, un seul contient la réponse, et ils déplacent ce document.

1. 10, 20 ou 30 documents
2. Un seul a la réponse
3. Le déplacer, mesurer

*Questions-réponses, NaturalQuestions-Open*

Le résultat : une courbe en U. La précision était la meilleure au début ou à la fin, et la plus faible au milieu.

> **EN FORME DE U**: haute au début et à la fin, basse au milieu ([source](https://arxiv.org/abs/2307.03172))

GPT trois point cinq Turbo, vingt documents : réponse en premier, soixante-quinze virgule huit pour cent. En dixième, cinquante-trois virgule huit.

| Réponse dans le document 1 | Réponse dans le document 10 |
| --- | --- |
| 75,8 % de justes | 53,8 % de justes |
| La meilleure position | Près du milieu |

{{still:5}}

Et sans aucun document, le même modèle a obtenu cinquante-six virgule un pour cent.

> **56,1 %**: précision sans aucun document ([source](https://arxiv.org/abs/2307.03172))

Donc, avec la réponse au milieu, ajouter des documents donnait un score plus bas que n'en ajouter aucun.

> Réponse au milieu : pire que sans documents.

Restons honnêtes sur la portée : des modèles de deux mille vingt-trois, sur des questions-réponses. Cela ne prédit pas les modèles actuels ni votre PDF.

| L'article montre | Il ne montre pas |
| --- | --- |
| Modèles de 2023 | Le comportement des modèles actuels |
| Questions-réponses, recherche clé-valeur | Que votre PDF échouera |

Que faire : placer l'essentiel au début ou à la fin, préférer de petites parties, et tester avec un fait caché.

- L'essentiel au début ou à la fin
- Préférer de petites parties
- Test : cacher 1 fait au milieu

Anthropic conseille aussi les longs documents en haut, la question à la fin : trente pour cent de mieux dans leurs tests.

> **30 % DE MIEUX**: dans les tests d'Anthropic, question à la fin ([source](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices))

Lancez le test du fait caché : choisissez un fait connu, sur une page du milieu, résumez, et voyez s'il survit.

## Partie 6 : Désormais, chaque affirmation renvoie à une page

*Dans la vidéo : 4:38–5:16*

Prochain épisode : mieux écrire ses consignes, pour toute tâche.

> Prochain : mieux écrire ses consignes

En résumé : des citations avec numéros de page, une section à la fois, puis trois affirmations à vérifier vous-même.

1. Citations et pages
2. Une section à la fois
3. Vérifier 3 affirmations

*Puis ouvrez la page vous-même*

Essayez : prenez un PDF que vous connaissez bien, lancez la consigne de citations, et ouvrez trois pages citées.

- Prendre un PDF connu
- Lancer la consigne de citations
- Ouvrir 3 pages citées

Si les trois correspondent, faites un peu plus confiance au résumé. Si une seule rate, relancez cette section.

| Les 3 correspondent | 1 rate |
| --- | --- |
| Un peu plus de confiance | Relancer cette section |
| Toujours pas une preuve | Vérifier ses autres affirmations |

{{still:6}}

En résumé, 76 est tombé à 54 au milieu, donc la prochaine fois, chaque affirmation doit renvoyer à une page ouvrable.

> 76 → 54. Chaque affirmation renvoie à une page.

## Pour aller plus loin

### Les chiffres de la vidéo et leurs sources

| Chiffre | Ce qu'il signifie | Source |
| --- | --- | --- |
| 1500–3000 | tokens par page, texte seul | [platform.claude.com](https://platform.claude.com/docs/en/build-with-claude/pdf-support) |
| ≤ 1568 | tokens d'image en plus par page | [platform.claude.com](https://platform.claude.com/docs/en/build-with-claude/pdf-support) |
| 1 SUR 3 | affirmations ratées : relancer la section | [platform.claude.com](https://platform.claude.com/docs/en/test-and-evaluate/strengthen-guardrails/reduce-hallucinations) |
| TACL 2024 | revue, volume 12 | [aclanthology.org](https://aclanthology.org/2024.tacl-1.9/) |
| 56,1 % | précision sans aucun document | [arxiv.org](https://arxiv.org/abs/2307.03172) |
| 30 % DE MIEUX | dans les tests d'Anthropic, question à la fin | [platform.claude.com](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices) |

### Comment nous avons vérifié

Tous les liens de cette page ont été vérifiés automatiquement le 2026-12-27 : nous ne gardons que les liens qui renvoient HTTP 200 sur un domaine officiel (documentation, dépôts GitHub, articles scientifiques). Les chiffres sans source vérifiable sont exclus du tableau. Cette vidéo utilise une voix générée par IA (synthétique) et des visuels créés par code ; les faits ont été vérifiés avec les sources liées. Les chiffres marqués comme supposés sont des illustrations.

## À retenir

- Plus de contexte n'est pas forcément mieux.
- Citez d'abord les passages utiles, puis répondez.
- La doc conseille aussi de découper les PDF denses
- Vérifiez surtout la surprise.
- Lost in the Middle
- Prochain : mieux écrire ses consignes

## Questions fréquentes

### Quelle différence entre Vous voyez et Vous ne voyez pas ?

Votre résumé de PDF cache le même risque. Vous voyez des phrases fluides. Vous ne voyez ni la page, ni un chiffre modifié.

### Quelle différence entre À 1500 par page et À 3000 par page ?

Un rapport supposé de trois cents pages : à mille cinq cents par page, quatre cent cinquante mille tokens. À trois mille, neuf cent mille.

### Quelle différence entre Résumé simple et Citations d'abord ?

Un simple résumé donne un texte fluide sans rien à vérifier. Citations d'abord met une preuve près de chaque affirmation, donc la vérification est rapide.

### Quelle différence entre Un gros prompt et Section par section ?

Notre logique, pas un test comparatif : de petites parties prêtent moins à confusion, et de petites notes se vérifient facilement.

### Quelle différence entre Le résumé dit et La page 14 dit ?

Un exemple supposé : le résumé dit douze semaines, avec la page quatorze. La page quatorze indique en fait huit semaines.
