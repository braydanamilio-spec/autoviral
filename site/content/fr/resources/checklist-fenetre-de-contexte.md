---
id: context
title: Pourquoi l'IA a oublié tes consignes : dépannage de la fenêtre de contexte
description: Pourquoi une longue conversation se dégrade : cinq symptômes, leurs causes et leurs solutions, plus un prompt de transmission de 200 mots et le calcul de tokens d'une conversation typique de 20 tours.
date: 2026-11-19
updated: 2026-12-02
verified: 2026-12-02
format: troubleshooting
tags: fenêtre de contexte | longue conversation | oubli | résumé de transmission | tokens | longs documents
value: Un tableau symptôme-solution pour les longues conversations et les gros collages, un prompt de transmission prêt à copier, et un calcul de tokens montrant pourquoi la plupart des « oublis » ne viennent pas d'une fenêtre pleine.
image: /img/resources/context-window-checklist.svg
image_alt: Tableau reliant cinq symptômes d'une longue conversation avec une IA, comme une règle ignorée ou une réponse coupée, à leur cause probable et à la solution.
---

Ta conversation était excellente pendant dix minutes. Puis l'IA a cessé de suivre ton format, s'est répétée ou a ignoré la dernière page de ton document. L'hypothèse habituelle : « la fenêtre est pleine ». Souvent, ce n'est pas le cas. Une conversation de 20 tours avec un document de 6 000 mots collé représente environ 17 000 tokens (nous montrons le calcul plus bas), bien en dessous des limites de la plupart des modèles actuels. La cause est généralement l'encombrement, la position ou la dérive, et chacune demande une solution différente.

![Symptômes d'une longue conversation, leurs causes et leurs solutions|Cinq symptômes reliés à leur cause et à leur solution](/img/resources/context-window-checklist.svg)

Utilise cette page comme un manuel de réparation : trouve le symptôme, vérifie la cause, applique la solution, puis contrôle. Pour le contexte général, lis [la fenêtre de contexte expliquée](@guide:context).

## D'abord, ce qui se trouve dans la fenêtre

La fenêtre de contexte est tout ce que le modèle lit pour produire une réponse. Chaque élément ci-dessous compte, et la réponse que tu attends prend aussi de la place.

| Élément | Compte-t-il ? |
| --- | --- |
| Prompt système | Oui |
| Tous les messages précédents | Oui |
| Fichiers collés ou joints | Oui |
| Résultats d'outils et de recherche | Oui |
| La réponse en cours d'écriture | Oui |

La taille des fenêtres varie selon le modèle et l'offre, et change souvent. La [documentation sur les fenêtres de contexte](https://platform.claude.com/docs/en/build-with-claude/context-windows) d'Anthropic indique des limites différentes selon les modèles, alors vérifie le modèle exact que tu utilises. Certaines applications tronquent ou résument aussi les anciens messages sans te le dire ; si le comportement change soudainement, soupçonne cela aussi.

## Symptôme 1 : « Il a ignoré la dernière partie de mon document »

**Cause probable :** tu as collé beaucoup plus que la tâche n'en demandait, donc la partie utile se trouve au milieu d'une longue entrée. Liu et al. ([Lost in the Middle](https://arxiv.org/abs/2307.03172)) ont constaté que les modèles utilisent moins fiablement l'information située au milieu d'une longue entrée qu'au début ou à la fin.

**Solution :**

- Demande-toi : ai-je besoin du document entier, ou d'une seule section ? Colle la section.
- Retire le superflu : en-têtes, signatures, texte répété.
- Énonce l'objectif et le format de sortie en une ou deux phrases.
- Place la question à côté du matériel, ou répète-la après. Le [guide de prompting](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices) d'Anthropic suggère de placer les longs documents en premier et la requête à la fin pour les longues entrées, et indique que cela peut améliorer la qualité dans ses tests. Prends-le comme une piste à vérifier sur ta tâche.

**Pour vérifier :** pose une question dont la réponse se trouve seulement dans la section du milieu. S'il la rate encore, découpe le document et pose une question par section.

## Symptôme 2 : « Il a cessé de suivre ma consigne du début »

**Cause probable :** les consignes du tour 1 sont en concurrence avec tout ce qui a été dit depuis. Une règle donnée une seule fois, loin en arrière, se perd facilement.

**Solution :** reformule la règle en une courte ligne au début de ton prochain message. Pour les règles dont tu as toujours besoin, mets-les dans un prompt système ou une consigne de projet plutôt que dans la conversation. Voir les prompts système expliqués.

**Pour vérifier :** après avoir reformulé, demande une sortie de test et contrôle-la. Si la règle fonctionne de nouveau pendant quelques tours, la dérive était la cause.

## Symptôme 3 : « La conversation s'est allongée et la qualité a baissé »

**Cause probable :** dérive de sujet. La conversation contient trois sujets, et les vieux détails tirent les réponses sur le côté.

**Solution :**

- Le sujet est-il toujours le même ? Sinon, ouvre une nouvelle conversation.
- Plus de 20 tours environ ? Demande un résumé et continue dans une conversation neuve. Les 20 tours sont notre règle empirique, pas une limite documentée.
- Utilise le prompt de transmission ci-dessous.

**Pour vérifier :** dans la nouvelle conversation, pose une question qui demande les anciennes décisions. Si le résumé est bon, la réponse correspond.

### Le résumé de transmission de 200 mots

```text
Summarize our conversation in under 200 words:
1. Goal
2. Decisions made
3. Constraints and preferences
4. Open questions
5. Next step
```

Colle le résultat comme premier message d'une nouvelle conversation. Lis-le avant de le coller : un résumé erroné transporte un fait erroné dans la nouvelle conversation.

## Symptôme 4 : « La réponse s'est arrêtée au milieu »

**Cause probable :** l'entrée et la sortie partagent la fenêtre. Un énorme collage laisse peu de place pour une longue réponse.

**Solution :** laisse de la place pour une longue réponse : raccourcis l'entrée, ou demande la sortie en plusieurs parties (« écris d'abord les sections 1 à 3 »). **Pour vérifier :** la réponse se termine maintenant normalement, pas au milieu d'une phrase.

## Symptôme 5 : « Il se répète ou se contredit »

**Cause probable :** les messages précédents contiennent les deux versions d'une décision (brouillon un et brouillon deux), et le modèle n'a aucune raison de préférer la dernière.

**Solution :** dis laquelle est définitive : « Ignore le brouillon 1. La version 3 est la version actuelle. » Ou ouvre une nouvelle conversation avec seulement le texte final.

## Exemple chiffré : quelle taille fait une conversation de 20 tours ?

Hypothèses (les nôtres, pour illustrer) : tes messages font en moyenne 80 mots, les réponses 250 mots, tu as collé un document de 6 000 mots, et 100 tokens valent environ 75 mots anglais (l'[article d'aide](https://help.openai.com/en/articles/4936856-what-are-tokens-and-how-to-count-them) d'OpenAI). Les vrais tokeniseurs varient, alors prends cela comme une estimation.

- Mots par tour : 80 + 250 = 330, donc 20 tours font 6 600 mots.
- Ajoute le document : 6 600 + 6 000 = 12 600 mots.
- Tokens : 12 600 / 0,75 = **16 800 tokens**.

Si la fenêtre de ton modèle est de 200 000 tokens, cela représente 8,4 %. Rien n'est tombé hors de la fenêtre. Donc ici, « il a oublié » tient à l'attention et à l'encombrement, pas à la capacité. Réduire le document à l'unique section pertinente de 1 500 mots ramènerait le total à 8 100 mots, soit environ 10 800 tokens.

## Erreurs fréquentes

- Conclure que « la fenêtre est pleine » avant d'avoir mesuré.
- Poursuivre une conversation qui mélange plusieurs tâches.
- Coller un rapport entier pour une question sur un seul tableau.
- Faire confiance à un résumé de transmission sans le lire.
- Supposer qu'une grande fenêtre annoncée garantit la même qualité sur toute son étendue.

## Pour aller plus loin

**Coût et vitesse.** Chaque tour renvoie tout l'historique, donc une longue conversation coûte plus cher à chaque tour et répond plus lentement. Si le début est identique d'une requête à l'autre, le [prompt caching](@guide:caching) peut rendre ce préfixe répété moins cher.

**Outils et résultats de recherche.** Les agents remplissent la fenêtre avec la sortie des outils. Demande aux outils de petits résultats, et efface ou résume les anciens.

**Récupération plutôt que collage.** Si tu as sans cesse besoin de parties d'un gros corpus, le [RAG](@guide:rag) n'envoie à chaque fois que les morceaux pertinents.

**Quand ce conseil ne s'applique pas :** si ton outil gère le contexte à ta place (résumés automatiques, fonctions de mémoire), certaines étapes sont déjà faites. Consulte sa documentation. Le chiffre de 20 tours et la limite de 200 mots sont des habitudes qui marchent pour nous, pas des spécifications.

## Questions fréquentes

### Comment savoir combien de tokens j'ai utilisés ?

Utilise le compteur de tokens de ton fournisseur ou le champ d'utilisation dans la réponse de l'API. Les applications de conversation n'affichent souvent rien, donc estime : 100 tokens valent environ 75 mots anglais.

### Dois-je toujours ouvrir une nouvelle conversation pour chaque tâche ?

Pour des tâches sans rapport, oui. Pour une seule tâche liée, garde une conversation et résume quand elle s'allonge.

### Une fenêtre plus grande règle-t-elle l'oubli ?

Elle supprime la limite stricte, pas les problèmes d'attention. La position et l'encombrement comptent toujours, alors garde des entrées ciblées.

### Où placer ma question dans un long prompt ?

À côté du matériel, ou répétée après lui. Vérifie ce qui marche le mieux sur ta propre tâche.

### Le résumé de transmission est-il sûr pour des données privées ?

Il copie tout ce que la conversation contenait. Retire tout ce que tu ne collerais pas dans un nouvel outil. Voir [utiliser l'IA en sécurité](@guide:safety).

## Sources

Dernière vérification : 2026-12-02.

- [Anthropic: Context windows](https://platform.claude.com/docs/en/build-with-claude/context-windows)
- [Anthropic: Prompting best practices (long context)](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices)
- [Liu et al., Lost in the Middle (arXiv 2307.03172)](https://arxiv.org/abs/2307.03172)
- [OpenAI: What are tokens and how to count them](https://help.openai.com/en/articles/4936856-what-are-tokens-and-how-to-count-them)

Le calcul de tokens est notre propre estimation à partir des hypothèses indiquées, pas une mesure.

## Voir aussi

- [La fenêtre de contexte expliquée](@guide:context)
- [Qu'est-ce qu'un token](@guide:tokens)
- [Le prompt caching expliqué](@guide:caching)
- [Le RAG pour débutants](@guide:rag)
- [Construire un petit RAG et le tester](@res:rag)

## Checklist à imprimer {#print}

### Avant de coller

- [ ] Ai-je besoin du document entier, ou seulement d'une section ?
- [ ] Ai-je retiré le superflu (en-têtes, signatures, texte répété) ?
- [ ] Ai-je écrit l'objectif et le format de sortie en une ou deux phrases ?
- [ ] La question est-elle placée à côté du matériel, ou répétée après lui ?

### Pendant une longue conversation

- [ ] Le sujet est-il toujours le même ? Sinon, j'ouvre une nouvelle conversation.
- [ ] Le modèle a-t-il cessé de suivre une consigne du début ? Je la reformule.
- [ ] Ai-je dépassé environ 20 tours ? Je demande un résumé.
- [ ] Est-ce que je laisse de la place pour une longue réponse ?

### Quand elle devient longue

- [ ] J'ai utilisé le résumé de transmission de 200 mots et je l'ai collé comme premier message d'une nouvelle conversation.
- [ ] Je me souviens de ce qui remplit la fenêtre : instructions, messages précédents, fichiers, résultats d'outils et la réponse.
- [ ] J'ai consulté la documentation de mon modèle, car la taille des fenêtres varie et change souvent.
