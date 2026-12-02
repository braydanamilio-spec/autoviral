---
id: rag
title: RAG IA : le guide pour débutants, pas à pas
description: RAG IA expliqué simplement : comment fonctionne la génération augmentée par récupération, quand la préférer au fine-tuning et comment la tester.
date: 2026-11-22
order: 5
resource: rag
related: context, caching, agents
---

Les assistants d'IA savent beaucoup de choses, mais ils ne connaissent pas **tes** documents : le manuel interne de ton entreprise, tes notices produit, tes notes. Ils cessent aussi d'apprendre à une date limite d'entraînement. La **génération augmentée par récupération**, presque toujours abrégée en **RAG** (de l'anglais *retrieval-augmented generation*), est la méthode la plus courante pour combler cet écart. Ce guide sur le RAG en IA explique son fonctionnement, ses composants, ses pièges et la manière de construire une première petite version.

## Le RAG IA en une phrase

Le RAG, c'est : **avant que le modèle réponde, on va chercher les informations pertinentes dans une source fiable et on les place dans le prompt**, pour que le modèle réponde à partir de ce matériel plutôt que de sa seule mémoire.

C'est comme un examen à livre ouvert. L'élève (le modèle) reste celui qui rédige la réponse, mais il a le droit de consulter le manuel d'abord, et tu peux voir quelles pages il a utilisées.

## Pourquoi ne pas tout coller dans le prompt ?

Si ton matériel est court, tu peux, et tu devrais. Pour une politique de trois pages, la coller est plus simple que de construire quoi que ce soit. Le problème apparaît quand la matière est volumineuse. Chaque modèle a une [fenêtre de contexte](/fr/guides/fenetre-de-contexte-expliquee/) limitée, et même quand une grosse collection y tient, tout envoyer à chaque question est lent, coûteux et peut noyer la partie utile. Le RAG résout cela en n'envoyant que les **quelques extraits les plus pertinents** pour chaque question.

## Comment fonctionne le RAG : le pipeline

Un système RAG typique comporte deux phases.

### Phase 1 : préparer la connaissance (en amont)

1. **Rassembler** tes documents : PDF, pages web, pages de wiki, tickets de support, notes.
2. **Nettoyer** : retirer les menus, les doublons et le bruit évident.
3. **Découper en chunks** (segments) : diviser chaque document en passages, par exemple de quelques centaines de mots, souvent avec un léger chevauchement pour ne pas couper une idée en deux. Découper selon des frontières naturelles comme les titres et les paragraphes fonctionne généralement mieux qu'une coupe à longueur fixe.
4. **Créer des embeddings** (plongements vectoriels) : un modèle d'embedding transforme chaque chunk en une liste de nombres qui capture son sens. Les chunks qui traitent de sujets proches reçoivent des nombres proches.
5. **Stocker** les embeddings et le texte d'origine dans une **base de données vectorielle** ou un index de recherche. De nombreuses bases généralistes gèrent aujourd'hui aussi la recherche vectorielle.

### Phase 2 : répondre à une question (à chaque demande)

1. **Convertir la question en embedding** avec le même modèle d'embedding.
2. **Récupérer** les chunks dont les embeddings sont les plus proches de la question. C'est la recherche par similarité.
3. **Construire le prompt** : instructions, chunks récupérés et question.
4. **Générer** la réponse, idéalement avec des références aux chunks utilisés.

```
question -> embedding -> recherche dans l'index -> meilleurs chunks
                                                   |
        prompt = instructions + chunks + question -> modèle -> réponse + sources
```

## Les embeddings en termes simples

Un embedding est une manière de placer un texte sur une immense carte invisible, de sorte que les textes de sens voisin se retrouvent proches. « Comment réinitialiser mon mot de passe ? » et « J'ai oublié mon identifiant » sont proches l'un de l'autre alors qu'ils partagent peu de mots. C'est pourquoi le RAG peut retrouver des passages pertinents même quand la formulation diffère, ce qu'une simple recherche par mots-clés rate souvent.

Beaucoup de systèmes en production combinent les deux : recherche par mots-clés pour les termes exacts comme des références produit, et recherche par embeddings pour le sens. On parle souvent de **recherche hybride**.

## RAG ou fine-tuning ?

On demande souvent s'il faut « entraîner le modèle sur nos données ». Le fine-tuning (affinage) et le RAG résolvent des problèmes différents.

| | RAG | Fine-tuning |
| --- | --- | --- |
| Idéal pour | Faits, documents, informations qui changent souvent | Style, format, comportement spécialisé |
| Mise à jour des connaissances | Remplacer ou ajouter des documents | Ré-entraîner le modèle |
| Peut citer ses sources | Oui | Pas naturellement |
| Effort de mise en place | Modéré | Plus élevé |
| Risque de réponses périmées | Faible si l'index est rafraîchi | Plus élevé |

Pour « répondre à des questions à partir de nos documents », le RAG est généralement le bon premier choix.

## Là où le RAG se trompe

Le RAG n'est pas une garantie automatique d'exactitude. La plupart des échecs viennent de quelques causes :

- **De mauvais chunks.** Si un chunk coupe un tableau en deux ou perd son titre, le modèle voit un texte confus.
- **Une mauvaise récupération.** Le bon passage existe mais n'apparaît pas parmi les premiers résultats. Les remèdes : un meilleur découpage, la recherche hybride et le re-classement (reranking) des résultats par un autre modèle.
- **Trop ou trop peu de contexte.** Récupérer dix chunks vaguement liés peut distraire le modèle. En récupérer un seul peut manquer la réponse.
- **Le modèle ignore les sources.** Dis-le-lui explicitement : réponds uniquement à partir des passages fournis, et dis « je ne sais pas » si la réponse n'y figure pas.
- **Des documents périmés ou contradictoires.** D'anciennes versions d'une politique dans l'index mènent à d'anciennes réponses. Garde l'index à jour et étiquette les versions.
- **L'exposition de données sensibles.** Si les questions de tous les utilisateurs interrogent le même index, assure-toi que les règles d'accès sont respectées, pour que chacun ne retrouve que ce qu'il a le droit de voir.

## Une consigne simple pour l'étape de génération

```
Réponds à la question en utilisant uniquement les passages ci-dessous.
Si les passages ne contiennent pas la réponse, dis que tu ne l'as pas trouvée.
Après chaque affirmation, cite le numéro du passage, par exemple [2].

Passages :
[1] ...
[2] ...

Question : ...
```

Ce seul prompt évite de nombreuses hallucinations et rend les réponses plus faciles à vérifier.

## Construire ton premier RAG, étape par étape

1. **Choisis un cas d'usage petit et réel** : par exemple une FAQ de 30 pages ou un dossier de notices produit.
2. **Rédige 20 questions de test** avec les bonnes réponses et les pages où elles se trouvent. C'est ton jeu d'évaluation.
3. **Pars d'une configuration simple** : découpe par titres, embeddings avec un modèle d'embedding hébergé, stockage dans un magasin vectoriel léger, voire un fichier local pour un prototype.
4. **Récupère les 3 à 5 meilleurs chunks** et utilise la consigne ci-dessus.
5. **Passe tes 20 questions** et note chaque réponse : correcte, partiellement correcte ou fausse. Note si l'échec vient de la récupération ou de la génération.
6. **Améliore une seule chose à la fois** : taille des chunks, recherche hybride, re-classement, formulation du prompt.
7. **Montre les sources aux utilisateurs** et prévois un moyen de signaler une mauvaise réponse.

Il existe des frameworks et des services gérés qui automatisent une grande partie de ces étapes, et plusieurs produits d'IA intègrent une fonction « discuter avec tes fichiers ». C'est une bonne façon d'apprendre le concept avant d'écrire du code.

## Quand tu n'as pas besoin de RAG

- Ton matériel tient confortablement dans le prompt, éventuellement avec du [prompt caching](/fr/guides/prompt-caching-explique/) pour que les relectures répétées restent peu coûteuses.
- La tâche demande du raisonnement ou de la rédaction, pas une recherche de faits.
- Les connaissances sont assez petites et stables pour figurer dans les instructions.

## RAG et agents IA

Un [agent IA](/fr/guides/agents-ia-expliques/) peut utiliser la récupération comme l'un de ses outils : il décide quand chercher, quoi chercher et s'il faut chercher de nouveau quand les premiers résultats sont faibles. Beaucoup de systèmes modernes mêlent les deux idées.

## À retenir

- Le RAG récupère d'abord le texte pertinent, puis demande au modèle de répondre à partir de lui.
- Le pipeline : découper, créer des embeddings, stocker, récupérer, générer avec citations.
- Il vaut mieux que le fine-tuning pour des faits qui changent, et il peut citer ses sources.
- La qualité dépend surtout du découpage, de la récupération et de consignes claires.
- Teste avec un jeu de questions fixe avant de lui faire confiance.

Utilise la checklist de démarrage gratuite ci-dessous quand tu prépares ton premier projet.

## Questions fréquentes

### Que signifie RAG ?

*Retrieval-augmented generation* en anglais, soit « génération augmentée par récupération » : la génération du modèle est enrichie par des informations récupérées.

### Le RAG supprime-t-il complètement les hallucinations ?

Non. Il les réduit en ancrant les réponses dans un texte fourni, mais les modèles peuvent encore mal lire ou généraliser à l'excès. Les citations, des consignes strictes et l'évaluation aident.

### Ai-je besoin d'une base de données vectorielle ?

Pour un petit prototype, pas forcément. Un simple fichier ou un index en mémoire peut suffire. Pour des collections volumineuses ou fréquemment mises à jour, une base vectorielle ou une base généraliste avec recherche vectorielle est pratique.

### Quelle taille donner aux chunks ?

Il n'existe pas de chiffre universel. Beaucoup de projets commencent par quelques centaines de mots et ajustent après des tests. Respecte les frontières naturelles comme les titres, et teste plusieurs tailles avec ton jeu de questions.

### Le RAG est-il confidentiel ?

Cela dépend de l'endroit où sont stockés tes documents et tes embeddings, et des services qui les traitent. Lis les politiques de données de chaque fournisseur concerné, et garde des contrôles d'accès en place.
