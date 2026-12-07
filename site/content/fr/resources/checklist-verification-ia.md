---
id: hallucination
title: Checklist de vérification d'une réponse d'IA : comment la contrôler
description: Comment vérifier une réponse d'IA en 20 minutes : un cas pratique avec six affirmations, les huit types d'affirmations à toujours contrôler et une checklist imprimable.
date: 2026-11-27
updated: 2026-12-02
verified: 2026-12-02
format: case-study
tags: hallucinations de l'IA | vérification des faits | vérifier les réponses d'une IA | citations | prompts pour plus de fiabilité
value: Un cas pratique qui montre comment six affirmations d'une seule réponse d'IA ont été vérifiées, corrigées ou supprimées, et les types d'affirmations à contrôler à chaque fois.
image: /img/resources/ai-fact-check-checklist.svg
image_alt: Tableau de six affirmations tirées d'une réponse d'IA, avec le contrôle effectué et le résultat : deux conservées, deux corrigées, deux supprimées.
---

Dans une réponse d'IA qui contient six faits, il y en a souvent deux de faux ou d'introuvables. Ce n'est pas une promesse valable pour un modèle en particulier. C'est une raison de vérifier avant de publier. Voici d'abord un cas pratique, puis la checklist qui en découle.

![Six affirmations d'une réponse d'IA et ce que la vérification a trouvé|Scénario illustratif : chiffres inventés, méthode réelle.](/img/resources/ai-fact-check-checklist.svg)

## Le cas : un dossier avec six « faits »

**Précision importante : il s'agit d'un scénario illustratif, pas d'un événement réel. L'entreprise, les noms et les chiffres sont inventés pour montrer la méthode.**

Mai tient une petite boutique de vélos électriques. Elle a un rendez-vous à la banque vendredi. Mercredi soir, elle demande à un assistant IA : « Fais-moi un court panorama du marché des vélos électriques, avec des statistiques, une source universitaire et une citation d'expert. »

La réponse arrive en quelques secondes. Elle a l'air soignée. Elle contient six affirmations vérifiables :

1. Le marché du vélo électrique a progressé de 38 % en 2023.
2. Un article de 2022 signé « Chen et Ruiz » montre que les vélos électriques réduisent les trajets domicile-travail en voiture.
3. Une citation du PDG d'une marque connue : « Les cyclistes veulent de l'autonomie avant tout. »
4. Un lien vers un rapport sectoriel.
5. La marque leader a été fondée en 2015.
6. Une batterie typique dure 80 km.

Mai ne se fie pas au ton. Elle suit la checklist : surligner chaque affirmation vérifiable, puis ouvrir chaque source.

### Ce qu'elle a trouvé (environ 20 minutes)

| # | Affirmation | Ce qu'elle a fait | Résultat |
| --- | --- | --- | --- |
| 1 | 38 % de croissance | Elle a cherché le rapport de marché d'origine | Le rapport indique 12 %. **Corrigé.** |
| 2 | Chen et Ruiz, 2022 | Elle a cherché le titre et les auteurs dans une base d'articles | Cet article n'existe pas. **Supprimé.** |
| 3 | Citation du PDG | Elle a cherché dans la transcription de l'interview | Elle n'y est pas. **Supprimée.** |
| 4 | Lien vers le rapport sectoriel | Elle l'a ouvert et a lu la page correspondante | Il fonctionne et dit ce que dit la réponse. **Conservé.** |
| 5 | Fondée en 2015 | Elle a consulté le site officiel de la marque | Exact. **Conservé.** |
| 6 | Batterie de 80 km | Elle a lu la fiche technique du fabricant | 60 km pour ce modèle. **Corrigé.** |

Deux conservées, deux corrigées, deux supprimées. Remarque le schéma. La réponse était juste quand elle restait *générale* (une année de fondation, un lien facile). Elle était fausse quand elle était *précise et difficile à retrouver* : un pourcentage, un article, une citation.

Mai a envoyé un dossier plus propre, avec trois faits solides et une note sur l'origine de chacun. La banque a posé une question sur les 12 %. Elle avait le rapport sous les yeux.

## Pourquoi cela arrive sans cesse

Un modèle de langage écrit les mots suivants les plus probables. Il ne cherche pas les faits, sauf si tu lui donnes un outil de recherche ou ton propre texte. Quand il ne sait pas, une supposition fluide est aussi facile à produire qu'une affirmation vraie. Une réponse fausse sonne donc exactement comme une réponse juste. C'est pourquoi on dit : fluide ne veut pas dire vrai.

## Étape 1 : avant de demander

Ces quatre habitudes éliminent beaucoup d'erreurs avant même qu'elles existent.

- **Colle le texte source** quand la réponse doit venir d'un document. Le modèle résume alors ton texte au lieu de sa mémoire. Pour vérifier : demande « Quelle phrase appuie cela ? » et retrouve-la.
- **Écris « Si tu n'es pas sûr, dis-le. »** Cela donne au modèle une sortie de secours. Pour vérifier : essaie sur une question dont tu sais qu'elle n'a pas de réponse ; une bonne réponse l'admet.
- **Demande-lui de ne pas inventer de sources, de liens ni de citations.** Cela n'arrêtera pas tout, mais le nombre d'éléments inventés baisse. Pour vérifier : contrôle que chaque lien s'ouvre.
- **Garde la tâche étroite.** « Résume cette page en cinq points » est plus sûr que « dis-moi tout sur les vélos électriques ». Pour vérifier : compte combien d'affirmations tu dois maintenant contrôler ; moins, c'est mieux.

## Étape 2 : les huit types d'affirmations à toujours contrôler

| Type d'affirmation | Pourquoi elle échoue | Comment vérifier |
| --- | --- | --- |
| Noms, titres, fonctions | Les gens changent de poste ; les noms se mélangent | Site officiel ou annuaire fiable |
| Chiffres et statistiques | Des chiffres plausibles sont faciles à produire | Rapport ou jeu de données d'origine |
| Dates et événements récents | Les données d'entraînement ont une date limite | Presse fiable ou annonce officielle |
| Citations et articles scientifiques | Des titres peuvent être assemblés avec de vrais mots | Chercher le titre et l'auteur dans une bibliothèque ou une base de données |
| Liens | Une adresse peut sembler correcte et ne mener nulle part | Les ouvrir et lire le passage concerné |
| Citations de personnes | Le modèle paraphrase, puis ajoute des guillemets | Retrouver le texte d'origine |
| Code, commandes, réglages | Les options changent selon la version | Documentation officielle et un test |
| Points juridiques, médicaux, financiers | Les règles dépendent du lieu et de la personne | Professionnel qualifié ou source officielle |

## Étape 3 : après la réponse

Suis cet ordre. C'est celui de Mai.

1. **Surligne chaque affirmation vérifiable.** Si tu ne peux pas dire ce qui prouverait qu'elle est fausse, c'est une opinion, pas un fait.
2. **Ouvre chaque source et confirme qu'elle dit ce que la réponse affirme.** Une vraie source peut quand même être citée de travers.
3. **Recoupe les points importants avec une seconde source indépendante.** Deux pages qui se copient comptent pour une seule source.
4. **Pour les réponses fondées sur un document, demande « Quelle partie de mon texte appuie cela ? »** Puis retrouve toi-même ce passage.
5. **Repose la question autrement et compare.** Si les réponses divergent, considère les deux comme non vérifiées.
6. **Supprime ou atténue tout ce que tu n'as pas pu vérifier.** « Des rapports suggèrent » n'est honnête que si un rapport existe.
7. **Note les sources que tu as utilisées.** La semaine prochaine, tu ne t'en souviendras plus.
8. **Demande à une personne qualifiée de relire les contenus à fort enjeu.** Santé, droit, argent et sécurité en font partie.

## Erreurs courantes

- **Ne contrôler que l'affirmation qui semble bizarre.** Les hallucinations ont souvent l'air ordinaires.
- **Demander au même modèle « tu es sûr ? »** Il peut confirmer ou se rétracter sans aucun élément nouveau. Utilise une source extérieure.
- **Faire confiance à une source parce qu'elle existe.** Lis la page ; beaucoup d'affirmations fausses citent de vrais documents.
- **Sauter la vérification parce que l'outil a une recherche web.** La recherche aide, mais le résumé de ce qu'elle a trouvé peut quand même être faux.

## Pour aller plus loin

Les chercheurs décrivent deux grandes familles d'hallucinations : une sortie qui contredit la source fournie, et une sortie qu'aucune source ne peut appuyer. Ta première correction diffère. Pour la première famille, resserre le contexte et les consignes. Pour la seconde, ajoute de la récupération ou une vérification. Une revue du domaine donne la taxonomie, et OpenAI a publié une analyse qui soutient que l'entraînement et l'évaluation récompensent la supposition plutôt que l'aveu d'incertitude, ce qui aide à comprendre pourquoi les modèles devinent avec assurance.

La génération augmentée par récupération (voir [RAG pour débutants](@guide:rag)) réduit les réponses sans appui mais ne les supprime pas : le modèle peut ignorer, mal lire ou trop croire le texte récupéré. Dans ton propre pipeline, journalise chaque affirmation avec sa source et teste un jeu de questions fixe après chaque changement.

**Quand ce conseil ne s'applique pas :** pour un brainstorming, une recherche de nom ou un premier jet, une vérification complète fait perdre du temps. Adapte l'effort à l'enjeu. Une blague fausse coûte peu ; une dose fausse, non.

## Questions fréquentes

### Peut-on empêcher une IA d'halluciner ?

Non. Tu peux réduire le problème avec un texte source, des tâches étroites et la permission de dire « je ne sais pas », mais tu ne peux pas le supprimer. Prévois de vérifier tout ce qui compte.

### Les citations d'une IA dotée d'une recherche web comptent-elles comme vérifiées ?

Non. Ouvre le lien et lis le passage correspondant. La citation montre où l'outil a cherché, pas que le résumé est juste.

### Combien de temps la vérification doit-elle prendre ?

Adapte-la à l'enjeu. Dans le cas ci-dessus, six affirmations ont pris environ 20 minutes. Un brouillon sans importance peut demander deux minutes de lecture rapide.

## Sources

Dernière vérification : 2026-12-02.

- [Why language models hallucinate (OpenAI)](https://openai.com/index/why-language-models-hallucinate/)
- [Survey of Hallucination in Natural Language Generation (Ji et al.)](https://arxiv.org/abs/2202.03629)
- [Retrieval-Augmented Generation for Knowledge-Intensive NLP Tasks (Lewis et al.)](https://arxiv.org/abs/2005.11401)
- [Reduce hallucinations (documentation Anthropic)](https://docs.anthropic.com/en/docs/test-and-evaluate/strengthen-guardrails/reduce-hallucinations)

## Voir aussi

- [Les hallucinations de l'IA expliquées](@guide:hallucination)
- [Utiliser l'IA en sécurité](@guide:safety)
- [RAG pour débutants](@guide:rag)
- [Checklist d'usage sûr de l'IA](@res:safety)
- [Écrire de meilleurs prompts](@guide:prompts)

## Checklist imprimable {#print}

### Avant de demander

- [ ] J'ai collé le texte source quand la réponse doit venir d'un document.
- [ ] J'ai dit au modèle : « Si tu n'es pas sûr, dis-le. »
- [ ] Je lui ai demandé de ne pas inventer de sources, de liens ni de citations.
- [ ] J'ai gardé la tâche étroite et précise.

### Affirmations à risque : toujours contrôler

| Type d'affirmation | Comment vérifier |
| --- | --- |
| Noms, titres, fonctions | Site officiel ou annuaire fiable |
| Chiffres et statistiques | Rapport ou jeu de données d'origine |
| Dates et événements récents | Presse fiable ou annonce officielle |
| Citations et articles scientifiques | Chercher le titre et l'auteur dans une bibliothèque ou une base de données |
| Liens | Les ouvrir et lire le passage concerné |
| Citations de personnes | Retrouver le texte d'origine |
| Code, commandes, réglages | Documentation officielle et un test |
| Points juridiques, médicaux, financiers | Professionnel qualifié ou source officielle |

### Après la réponse

- [ ] J'ai surligné chaque affirmation vérifiable.
- [ ] J'ai ouvert chaque source et confirmé qu'elle dit ce que la réponse affirme.
- [ ] J'ai recoupé les points importants avec une seconde source indépendante.
- [ ] J'ai demandé « Quelle partie de mon texte appuie cela ? » pour les réponses fondées sur un document.
- [ ] J'ai reposé la question autrement et comparé les réponses.
- [ ] J'ai supprimé ou atténué tout ce que je n'ai pas pu vérifier.
- [ ] J'ai noté les sources utilisées.
- [ ] J'ai demandé à une personne qualifiée de relire les contenus à fort enjeu.

### Signaux d'alerte

- Des détails très précis sur un sujet obscur
- Des sources introuvables
- Des réponses qui changent quand tu redemandes
- Un ton sûr de lui, sans base indiquée

### À garder en tête

La sortie d'une IA est un brouillon. Fluide ne veut pas dire vrai.
