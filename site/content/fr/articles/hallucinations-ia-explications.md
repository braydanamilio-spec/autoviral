---
id: hallucination
title: Hallucination IA : pourquoi les modèles inventent des choses
seo_title: Hallucination IA : définition, causes et comment les éviter
description: Hallucination IA, c'est quoi ? Définition, causes, exemples à risque et réflexes concrets pour repérer et réduire les réponses inventées.
date: 2026-11-27
order: 10
resource: hallucination
related: rag, prompts, tokens
value: A stakes-based decision table, a quote-verification snippet and a 10-question probe set that turn hallucination advice into a routine you can run today.
verified: 2026-12-02
sources: Survey of Hallucination in Natural Language Generation (Ji et al.)|https://arxiv.org/abs/2202.03629;;Calibrated Language Models Must Hallucinate (Kalai et Vempala)|https://arxiv.org/abs/2311.14648;;Reduce hallucinations (docs Anthropic)|https://platform.claude.com/docs/en/test-and-evaluate/strengthen-guardrails/reduce-hallucinations;;OWASP Top 10 for LLM Applications|https://genai.owasp.org/llm-top-10/;;NIST AI Risk Management Framework|https://www.nist.gov/itl/ai-risk-management-framework
---

Tu demandes une source à un assistant IA, et il te sort une jolie référence, avec auteurs, revue et année. Tu la cherches : l'article n'existe pas. C'est une **hallucination** : une réponse qui paraît fluide et sûre d'elle, mais qui est fausse, non étayée ou inventée. Les chercheurs l'étudient depuis des années, comme dans cette [synthèse sur l'hallucination en génération de langage naturel](https://arxiv.org/abs/2202.03629). C'est l'une des limites les plus importantes à comprendre dès que tu utilises l'IA pour quelque chose qui compte.

Bonne nouvelle : une hallucination IA n'a rien de magique ni d'aléatoire. Elle suit des schémas, et quelques réflexes suffisent à en attraper la plupart. Ce guide explique simplement ce qui se passe et te donne une routine pratique pour les détecter et les réduire.

## Hallucination IA : définition

Une hallucination est une réponse qui ne repose ni sur la réalité ni sur les documents que tu as fournis, mais qui est présentée comme vraie. Les formes courantes :

- un fait, une date ou un nom inventé ;
- une citation, un lien ou une référence fausse ;
- une fonction, un réglage ou une commande inexistante dans un logiciel ;
- un résumé assuré d'un document qui lui fait dire ce qu'il ne dit pas ;
- une affirmation sur un événement que le modèle ne pouvait pas connaître.

Attention : une hallucination n'est pas un mensonge au sens humain. Le modèle n'a aucune intention de tromper. Il a simplement produit un texte qui avait l'air juste.

## Pourquoi les hallucinations se produisent

Sur le plan conceptuel, un modèle de langage est entraîné à prédire quel texte est susceptible de suivre. Sur d'énormes quantités de textes, il apprend les régularités du langage et beaucoup de connaissances générales. Mais sa mission centrale est de produire un texte **plausible**, pas de vérifier qu'il est **vrai**.

Plusieurs conséquences en découlent :

- **La fluidité n'est pas une preuve.** Une phrase élégante peut être fausse. Le modèle emploie le même ton assuré pour des faits qu'il connaît bien et pour des souvenirs à moitié flous.
- **Les trous sont comblés.** Quand l'information manque, le modèle peut quand même produire quelque chose qui colle au format d'une réponse, comme une référence qui ressemble à une référence.
- **La connaissance est compressée.** L'entraînement ne stocke pas une base de faits bien rangée. Les détails rares peuvent être flous ou absents.
- **La connaissance a une date limite.** Le modèle peut ignorer les événements récents, sauf s'il peut faire une recherche ou si tu lui fournis l'information.
- **Les questions peuvent pousser à répondre.** Si tu demandes « Que disait le rapport de 2019 de X sur Y ? », le modèle peut supposer que le rapport existe et inventer les détails.

Rien de tout cela ne rend les modèles inutiles. Cela signifie qu'il faut traiter leur production comme un **brouillon à vérifier**, surtout quand l'enjeu est élevé.

## Où le risque est le plus élevé

Les hallucinations ne sont pas aussi probables partout. Sois particulièrement attentif dans ces cas :

| Domaine à risque | Pourquoi |
| --- | --- |
| Faits obscurs | Peu de matière d'entraînement : le modèle devine |
| Chiffres, statistiques et dates | Facile de produire des valeurs plausibles mais fausses |
| Citations, liens et références | Le format est facile à imiter sans être réel |
| Événements récents | Les connaissances peuvent être dépassées |
| Détails techniques de niche | Noms exacts, paramètres et versions se brouillent facilement |
| Points juridiques, médicaux et financiers | Les erreurs peuvent causer de vrais dommages |
| Raisonnements longs en plusieurs étapes | De petites erreurs initiales se propagent |

Le risque est plus faible, mais jamais nul, pour reformuler un texte que tu as fourni, chercher des idées, mettre en forme ou expliquer des notions très connues.

## Comment détecter une hallucination

Intègre ces réflexes à ta routine :

1. **Cherche les détails précis.** Noms, chiffres, dates, citations et liens sont les affirmations à vérifier en premier.
2. **Vérifie toi-même les références.** Cherche le titre et l'auteur dans une bibliothèque, une base de données ou sur le site de l'éditeur. Si tu ne trouves rien, considère que ça n'existe pas.
3. **Ouvre les liens.** Vérifie que la page existe et dit vraiment ce que la réponse prétend.
4. **Recoupe avec une deuxième source.** Appuie-toi sur une référence fiable, une documentation officielle ou un expert.
5. **Demande au modèle de montrer son fondement.** « Quelle partie du texte appuie cette affirmation ? » peut révéler une affirmation sans support.
6. **Repose la question autrement.** Si la réponse change d'un essai à l'autre, considère-la comme incertaine.
7. **Méfie-toi des réponses trop parfaites.** Une réponse bien rangée à une question vague ou obscure mérite du soupçon.

Pour une routine imprimable, utilise notre checklist de vérification gratuite à la fin de ce guide.

## Comment réduire les hallucinations

Tu ne peux pas les éliminer, mais tu peux faire baisser les probabilités.

### Fournis le texte source au modèle

La technique la plus efficace consiste à fournir la matière et à demander au modèle de répondre **uniquement à partir d'elle**. Par exemple :

```
Réponds uniquement à partir du texte entre les balises <document>.
Si la réponse ne figure pas dans le texte, dis « Introuvable dans le document ».
Cite la phrase que tu as utilisée.

<document>
...colle le texte ici...
</document>
```

Quand la source est trop volumineuse pour être collée, une technique appelée **génération augmentée par récupération** (RAG) va chercher automatiquement les passages pertinents. Notre guide du [RAG pour débutants](@guide:rag) l'explique.

### Demande de l'incertitude et autorise le « je ne sais pas »

Les modèles essaient souvent d'être utiles en répondant toujours. Tu peux changer cela :

- « Si tu n'es pas sûr, dis-le et explique ce qui est incertain. »
- « Sépare ce dont tu es certain de ce que tu supposes. »
- « N'invente pas de sources. Si tu ne peux pas en nommer une vraie, dis-le. »

Cela ne rend pas le modèle parfaitement calibré, mais cela réduit les devinettes forcées.

### Rends la tâche plus étroite

Les prompts vagues invitent au remplissage. Des demandes claires et précises aident, comme le détaille notre guide pour [mieux écrire ses prompts](@guide:prompts). Découpe les longs travaux en étapes et vérifie chacune d'elles.

### Utilise des outils qui vont chercher l'information

Certains assistants peuvent chercher sur le web ou ouvrir des fichiers. Leurs réponses peuvent être mieux ancrées, mais vérifie-les quand même : le modèle peut mal lire une page ou la résumer abusivement. Préfère les réponses qui affichent leurs sources, et ouvre ces sources.

### Vérifie en proportion de l'enjeu

Un brainstorming décontracté demande peu de contrôle. Une affirmation médicale, juridique, financière ou destinée à être publiée exige une vérification complète, et souvent un humain qualifié.

## Un workflow de vérification rapide

1. Surligne chaque affirmation vérifiable : noms, chiffres, dates, citations, liens.
2. Marque chacune comme **vérifiée**, **non vérifiée** ou **supprimée**.
3. Vérifie auprès d'une source primaire ou faisant autorité.
4. Remplace tout ce que tu ne peux pas vérifier par une formulation prudente, ou supprime-le.
5. Garde une trace des sources utilisées.

## Pour aller plus loin : pourquoi le plancher n'est pas zéro, et comment composer avec

Un résultat théorique de [Kalai et Vempala](https://arxiv.org/abs/2311.14648) soutient qu'un modèle de langage statistiquement calibré doit halluciner sur les faits « arbitraires », ceux qu'on ne peut pas déduire de ses données d'entraînement, à peu près au rythme où ces faits n'apparaissent qu'une seule fois à l'entraînement. En clair : **les faits uniques (la date de création d'une petite entreprise, le numéro de page d'un article mineur) sont là où la devinette est inscrite dans le mécanisme.** Prends cela comme une raison de prudence, pas comme une mesure d'un produit précis.

### Adapter la technique à l'enjeu

| Situation | Routine minimale | Contrepartie |
| --- | --- | --- |
| Brainstorming, reformulation de ton propre texte | Lecture rapide | Rapide, peu de protection |
| Faits pour une note interne | Ouvrir chaque source, contrôler les chiffres par sondage | Quelques minutes par page |
| Réponses sur un long document | Prompt « citation d'abord » plus contrôle de chaîne (ci-dessous) | Prompts plus longs, plus de tokens |
| Publication, juridique, médical, financier | Source primaire plus humain qualifié | Le plus lent, la seule option sûre |

Les [conseils d'Anthropic contre les hallucinations](https://platform.claude.com/docs/en/test-and-evaluate/strengthen-guardrails/reduce-hallucinations) listent les mêmes gestes de base : autoriser le « je ne sais pas », extraire d'abord des citations mot pour mot, et faire citer un extrait pour chaque affirmation. Le document précise que cela réduit les hallucinations sans les éliminer.

### Vérifie les citations, pas l'impression

Un modèle peut aussi inventer une « citation ». Si tu as demandé des extraits d'un document, vérifie qu'ils existent. Ce petit script (Python pur, sans bibliothèque) signale toute citation absente de ton texte :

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

Écris dix questions dont tu connais déjà les réponses : quatre faits courants, trois faits obscurs, deux avec une prémisse fausse (« Que disait le rapport de 2019 de X ? » alors qu'il n'existe pas) et une qui demande une référence. Pose-les à l'assistant que tu utilises, note juste, faux et « a reconnu ne pas savoir », puis recommence après chaque changement de modèle. C'est ta propre mesure : tu n'as pas besoin du score de quelqu'un d'autre. Pour un usage plus intensif, lis nos [habitudes pour utiliser l'IA en sécurité](@guide:safety) et les limites de la [fenêtre de contexte](@guide:context) qui touchent les longs documents.

### Les modes d'échec courants

- Faire confiance à une référence parce qu'elle a un format de type DOI.
- Demander « tu es sûr ? » et considérer la nouvelle réponse comme vérifiée.
- Coller un énorme document en supposant que chaque partie a été utilisée de façon égale.
- Ne contrôler que la première affirmation d'une longue réponse.

**Quand ces conseils ne s'appliquent PAS :** pour l'écriture créative, la fiction ou le brainstorming, le contenu « inventé » est justement le but, et vérifier n'a pas de sens. Pour les tâches qui ont un vérificateur automatique (du code avec des tests, un calcul que tu peux refaire), lance ce vérificateur plutôt qu'une routine manuelle.

## À retenir

- Une hallucination est une production fluide et assurée, mais fausse ou non étayée.
- Les modèles prédisent du texte plausible : ils peuvent combler les trous avec des détails inventés.
- Le risque monte pour les faits obscurs, les chiffres, les références et les événements récents.
- Vérifie les détails précis, ouvre les sources et recoupe les affirmations importantes.
- Réduis le risque en fournissant le texte source, en autorisant le « je ne sais pas », en resserrant les tâches et en vérifiant selon l'enjeu.

Tu veux une version imprimable ? Télécharge [la checklist gratuite de vérification des réponses IA](@res:hallucination) ci-dessous.

**Sources (vérifiées le 2026-12-02)**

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
