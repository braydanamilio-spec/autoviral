---
id: hallucination
title: Hallucination IA : 7 erreurs fréquentes et leurs solutions
seo_title: Hallucination IA : définition, causes et comment les éviter
description: Hallucination IA, c'est quoi ? Définition, causes, exemples à risque et réflexes concrets pour repérer et réduire les réponses inventées.
date: 2026-11-27
order: 10
resource: hallucination
related: rag, prompts, tokens
value: Un tableau de décision selon les enjeux, un script de vérification des citations et un jeu de 10 questions-sondes qui transforment les conseils sur les hallucinations en une routine applicable dès aujourd'hui.
verified: 2026-12-02
format: mistakes
opening: generic-you-situation
sources: Survey of Hallucination in Natural Language Generation (Ji et al.)|https://arxiv.org/abs/2202.03629;;Calibrated Language Models Must Hallucinate (Kalai et Vempala)|https://arxiv.org/abs/2311.14648;;Reduce hallucinations (docs Anthropic)|https://platform.claude.com/docs/en/test-and-evaluate/strengthen-guardrails/reduce-hallucinations;;OWASP Top 10 for LLM Applications|https://genai.owasp.org/llm-top-10/;;NIST AI Risk Management Framework|https://www.nist.gov/itl/ai-risk-management-framework
---

Tu demandes une source à un assistant IA, et il te sort une jolie référence, avec auteurs, revue et année. Tu la cherches : l'article n'existe pas. C'est une **hallucination** : une réponse qui paraît fluide et sûre d'elle, mais qui est fausse, non étayée ou inventée. Les chercheurs l'étudient depuis des années, comme dans cette [synthèse sur l'hallucination en génération de langage naturel](https://arxiv.org/abs/2202.03629). Le modèle n'a aucune intention de te tromper : il a produit un texte qui avait l'air juste.

Les hallucinations suivent des schémas, et les erreurs que l'on commet face à elles aussi. Voici sept erreurs que l'on retrouve sans cesse. Pour chacune : ce qui se passe, pourquoi, et la solution.

## Erreurs sur ce qui « a l'air juste » (1 à 3)

### Erreur 1 : prendre le fluide pour du vrai

**Ce qui se passe :** un paragraphe fluide et assuré est copié dans un rapport sans aucun contrôle.

**Pourquoi :** un modèle de langage est entraîné à prédire un texte probable. Sa mission centrale est de produire un texte **plausible**, pas de vérifier qu'il est **vrai**, et il emploie le même ton assuré pour des faits qu'il connaît bien et pour des souvenirs à moitié flous. Sa connaissance est aussi compressée plutôt que rangée dans une base bien propre : les détails rares peuvent être flous ou absents, et elle s'arrête à une date limite.

**Solution :** traite chaque sortie comme un brouillon à vérifier. Commence par les affirmations les plus faciles à falsifier : noms, chiffres, dates, citations et liens.

### Erreur 2 : se fier à une référence parce qu'elle ressemble à une référence

**Ce qui se passe :** tu gardes une référence parce qu'elle a un auteur plausible, une revue et un format de type DOI.

**Pourquoi :** le *format* d'une référence est facile à imiter sans qu'aucun article réel existe derrière. Quand l'information manque, le modèle comble le trou avec quelque chose qui colle au format d'une réponse.

**Solution :** cherche le titre et l'auteur dans une bibliothèque, une base de données ou sur le site de l'éditeur. Si tu ne trouves rien, considère que ça n'existe pas. Ouvre chaque lien et lis le passage censé appuyer l'affirmation.

### Erreur 3 : poser des questions qui orientent la réponse

**Ce qui se passe :** tu demandes « Que disait le rapport de 2019 de X sur Y ? » et tu reçois le résumé détaillé d'un rapport qui n'a jamais existé.

**Pourquoi :** la question suppose l'existence du rapport, et le modèle construit sur cette prémisse au lieu de la contester.

**Solution :** pose la question de façon neutre (« Existe-t-il un rapport de 2019 de X sur Y ? ») et autorise le refus : « Si tu n'es pas sûr, dis-le. N'invente pas de sources. »

## Erreurs sur les relances et les sources (4 et 5)

### Erreur 4 : compter sur « Tu es sûr ? »

**Ce qui se passe :** tu insistes, le modèle s'excuse et modifie une réponse juste, ou défend une réponse fausse.

**Pourquoi :** une deuxième réponse est une nouvelle génération de texte plausible, pas un audit de la première.

**Solution :** demande le fondement : « Cite la phrase du texte qui appuie cette affirmation. » Ou repose la question autrement : si la réponse change d'un essai à l'autre, considère-la comme incertaine. Mieux encore, recoupe avec une source indépendante.

### Erreur 5 : ne pas fournir le texte source

**Ce qui se passe :** tu interroges le modèle sur un document de mémoire et tu obtiens un résumé assuré qui lui fait dire ce qu'il ne dit pas.

**Pourquoi :** sans matière sur laquelle s'appuyer, le modèle retombe sur des schémas généraux.

**Solution :** fournis le texte et demande de répondre **uniquement** à partir de lui :

```
Réponds uniquement à partir du texte entre les balises <document>.
Si la réponse ne figure pas dans le texte, dis « Introuvable dans le document ».
Cite la phrase que tu as utilisée.

<document>
...colle le texte ici...
</document>
```

Quand la source est trop volumineuse pour être collée, la [génération augmentée par récupération (RAG)](@guide:rag) va chercher automatiquement les passages pertinents. Pour les longs collages, garde en tête les limites de la [fenêtre de contexte](@guide:context) : une longue entrée peut être exploitée de façon inégale. Une demande vague invite aussi au remplissage : resserre la tâche comme l'explique notre guide pour [mieux écrire ses prompts](@guide:prompts).

## Erreurs sur l'ampleur du contrôle (6 et 7)

### Erreur 6 : croire que la recherche web règle le problème

**Ce qui se passe :** l'assistant affiche des sources, alors tu arrêtes de vérifier.

**Pourquoi :** un assistant connecté au web peut mal lire une page, la résumer abusivement ou citer une source qui n'appuie pas l'affirmation.

**Solution :** ouvre les sources et lis le passage concerné. Préfère les réponses qui montrent leurs sources, et dose ton effort selon l'enjeu :

| Situation | Routine minimale | Contrepartie |
| --- | --- | --- |
| Brainstorming, reformulation de ton propre texte | Lecture rapide | Rapide, peu de protection |
| Faits pour une note interne | Ouvrir chaque source, contrôler les chiffres par sondage | Quelques minutes par page |
| Réponses sur un long document | Prompt « citation d'abord » plus contrôle de chaîne (ci-dessous) | Prompts plus longs, plus de [tokens](@guide:tokens) |
| Publication, juridique, médical, financier | Source primaire plus humain qualifié | Le plus lent, la seule option sûre |

### Erreur 7 : ne contrôler que la première affirmation

**Ce qui se passe :** la première phrase est correcte, alors les dix suivantes passent sans contrôle.

**Pourquoi :** dans les longues réponses en plusieurs étapes, de petites erreurs initiales se propagent, et les chiffres, statistiques et détails obscurs sont justement l'endroit où se cachent des valeurs plausibles mais fausses.

**Solution :** fais une passe simple. Surligne chaque affirmation vérifiable, marque-la **vérifiée**, **non vérifiée** ou **supprimée**, contrôle auprès d'une source primaire, remplace ce que tu ne peux pas vérifier par une formulation prudente ou supprime-le, et garde une trace des sources.

## Pour aller plus loin : pourquoi le plancher n'est pas zéro

Un résultat théorique de [Kalai et Vempala](https://arxiv.org/abs/2311.14648) soutient qu'un modèle de langage statistiquement calibré doit halluciner sur les faits « arbitraires », ceux qu'on ne peut pas déduire de ses données d'entraînement, à peu près au rythme où ces faits n'apparaissent qu'une seule fois à l'entraînement. En clair : **les faits uniques (la date de création d'une petite entreprise, le numéro de page d'un article mineur) sont là où la devinette est inscrite dans le mécanisme.** Prends cela comme une raison de prudence, pas comme une mesure d'un produit précis.

Les [conseils d'Anthropic contre les hallucinations](https://platform.claude.com/docs/en/test-and-evaluate/strengthen-guardrails/reduce-hallucinations) listent les mêmes gestes de base : autoriser le « je ne sais pas », extraire d'abord des citations mot pour mot, et faire citer un extrait pour chaque affirmation. Le document précise que cela réduit les hallucinations sans les éliminer. Le [Top 10 OWASP pour les applications LLM](https://genai.owasp.org/llm-top-10/) traite la désinformation comme une catégorie de risque à part entière ; pour les bons réflexes au-delà des faits, lis notre guide [utiliser l'IA en sécurité](@guide:safety).

### Vérifier les citations, pas l'impression

Un modèle peut aussi inventer une « citation ». Ce petit script (Python pur, sans bibliothèque) signale toute citation absente de ton texte :

```python
# À remplacer : document.txt et la liste quotes.
document = open("document.txt", encoding="utf-8").read()
norm = lambda t: " ".join(t.split()).lower()   # ignore espaces et casse

quotes = [
    "colle ici la citation 1 donnée par l'IA",
    "colle ici la citation 2 donnée par l'IA",
]
for q in quotes:
    status = "TROUVÉE" if norm(q) in norm(document) else "INTROUVABLE - à traiter comme inventée"
    print(f"{status} : {q[:60]}")
```

### Un jeu de 10 questions-sondes pour ton domaine

Écris dix questions dont tu connais déjà les réponses : quatre faits courants, trois faits obscurs, deux avec une prémisse fausse (un rapport qui n'existe pas) et une qui demande une référence. Pose-les à l'assistant que tu utilises, note juste, faux et « a reconnu ne pas savoir », puis recommence après chaque changement de modèle. C'est ta propre mesure : tu n'as pas besoin du score de quelqu'un d'autre.

**Quand ce conseil ne s'applique pas :** pour l'écriture créative, la fiction ou le brainstorming, le contenu « inventé » est justement le but, et vérifier n'a pas de sens. Pour les tâches qui ont un vérificateur automatique (du code avec des tests, un calcul que tu peux refaire), lance ce vérificateur plutôt qu'une routine manuelle.

Tu veux une version imprimable ? Télécharge [la checklist gratuite de vérification des réponses IA](@res:hallucination) ci-dessous.

## À retenir

- Une hallucination est une production fluide et assurée, mais fausse ou non étayée.
- Les modèles prédisent du texte plausible : ils peuvent combler les trous avec des détails inventés.
- Le risque monte pour les faits obscurs, les chiffres, les références et les événements récents.
- Vérifie les détails précis, ouvre les sources et recoupe les affirmations importantes.
- Réduis le risque en fournissant le texte source, en autorisant le « je ne sais pas », en resserrant les tâches et en vérifiant selon l'enjeu.

## Sources

Dernière vérification : 2026-12-02.

- [Survey of Hallucination in Natural Language Generation, Ji et al.](https://arxiv.org/abs/2202.03629)
- [Calibrated Language Models Must Hallucinate, Kalai et Vempala](https://arxiv.org/abs/2311.14648)
- [Reduce hallucinations, documentation Anthropic](https://platform.claude.com/docs/en/test-and-evaluate/strengthen-guardrails/reduce-hallucinations)
- [OWASP Top 10 for LLM Applications (LLM09 Misinformation)](https://genai.owasp.org/llm-top-10/)
- [NIST AI Risk Management Framework](https://www.nist.gov/itl/ai-risk-management-framework)

## Questions fréquentes

### Une hallucination signifie-t-elle que l'IA ment ?

Non. Mentir suppose une intention. Le modèle produit un texte qui colle à des schémas, et ce texte est parfois faux. L'effet sur toi est pourtant similaire : la vérification reste donc nécessaire.

### Les modèles plus récents cesseront-ils complètement d'halluciner ?

Les éditeurs travaillent à réduire les hallucinations, mais il serait imprudent de croire qu'elles ont disparu. Considère tout modèle comme capable d'erreurs et consulte sa documentation à jour pour connaître ses limites connues.

### Demander « Es-tu sûr ? » corrige-t-il une mauvaise réponse ?

Pas de façon fiable. Le modèle peut modifier une réponse correcte ou défendre une réponse fausse. Mieux vaut lui demander de citer le passage de ton texte source, ou vérifier l'affirmation avec une source indépendante.

### La recherche web suffit-elle à éviter les hallucinations ?

Elle aide, mais ne garantit rien. L'assistant peut mal lire une page ou citer une source qui n'appuie pas l'affirmation. Ouvre les sources et lis le passage concerné.

### Puis-je faire confiance à l'IA pour résumer mes propres documents ?

Résumer un texte que tu fournis est en général moins risqué que répondre de mémoire, mais les erreurs existent : nuances perdues, détails ajoutés. Contrôle par sondage les points clés par rapport à l'original.
