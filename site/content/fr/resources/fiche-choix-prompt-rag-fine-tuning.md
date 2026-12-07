---
id: choose-approach
title: Prompt, RAG ou fine-tuning : comment choisir
description: Prompt, RAG et fine-tuning comparés face à face : un tableau de décision noté, un guide par symptôme et un test de 30 cas à lancer avant de dépenser de l'argent.
date: 2026-12-02
updated: 2026-12-02
verified: 2026-12-02
format: head-to-head
tags: prompt | rag | fine-tuning | évaluation | guide de décision
value: Un tableau de notation pondéré et une méthode de jeu de test réduit pour choisir entre prompt, RAG et fine-tuning sur des preuves plutôt que par habitude.
image: /img/resources/prompt-rag-finetune-decision-sheet.svg
image_alt: Graphique en barres du score pondéré du prompt, du RAG et du fine-tuning dans un exemple de projet de bot de support
---

Une équipe construit un bot de support. Les réponses sont polies, mais fausses sur la politique de remboursement. Quelqu'un dit : « il nous faut du fine-tuning ». Quelqu'un d'autre dit : « il nous faut une base de données vectorielle ». Les deux devinent. Les mauvaises réponses viennent de faits manquants, et une seule des trois options règle ce problème bien mieux que les autres. Cette page met les trois options côte à côte, puis montre comment les noter avec tes propres chiffres.

![Exemple de scores pondérés : prompt 33, RAG 45, fine-tuning 20 (projet hypothétique)|Score pondéré pour un projet d'exemple. Tes pondérations seront différentes.](/img/resources/prompt-rag-finetune-decision-sheet.svg)

## Les trois options en un souffle

- **Le prompt** change ce que tu demandes. Tu écris des consignes plus claires, tu ajoutes des exemples, tu fixes un format.
- **Le RAG** (génération augmentée par récupération) change ce que le modèle voit. Ton logiciel cherche le bon texte et le place dans le prompt. Voir [le RAG pour débutants](@guide:rag).
- **Le fine-tuning** change le comportement du modèle. Tu l'entraînes davantage sur des exemples de la sortie que tu veux.

Une règle utile tirée du guide d'OpenAI sur la précision : sépare les problèmes en **problèmes de contexte** (le modèle manque de connaissances) et **problèmes de comportement** (le format, le ton ou le raisonnement sont irréguliers). Les problèmes de contexte mènent au RAG. Les problèmes de comportement mènent au fine-tuning. Les deux commencent par le prompt, parce qu'écrire un bon prompt oblige à définir ce que veut dire « bon ».

## Face à face

| Critère | Prompt | RAG | Fine-tuning |
| --- | --- | --- | --- |
| Ce qu'il change | La question | Les preuves dans le prompt | Les habitudes du modèle |
| Corrige les faits manquants | Seulement si tu les colles | Oui, c'est son rôle | Mal ; les faits deviennent périmés |
| Gère des faits qui changent chaque semaine | Colle-les à nouveau | Réindexe le document | Réentraîne |
| Peut montrer ses sources | Seulement si elles sont collées | Oui, tu sais quel chunk a servi | Non |
| Corrige le ton, le format, un style strict | Souvent, avec des exemples | Ce n'est pas son rôle | Oui, à grande échelle |
| Temps pour essayer | Des minutes | Des heures à des jours | Des jours ou plus |
| Qui le maintient | Le propriétaire du prompt | Le propriétaire des documents | Le propriétaire des données d'entraînement |
| Échec typique | Le prompt devient énorme et fragile | Le système de récupération renvoie le mauvais chunk | Données d'entraînement trop peu nombreuses ou différentes des vraies entrées |

Prends ce tableau comme un point de départ. Les fonctions et les limites des fournisseurs changent, alors consulte la documentation actuelle avant de t'engager (voir Sources).

## Note-les pour ton propre projet

Choisis 4 à 6 critères qui comptent pour toi. Donne à chacun un poids de 1 à 3. Note chaque option de 1 (mauvais) à 5 (bon). Multiplie, additionne.

Voici un bot de support hypothétique. Les poids et les notes sont des hypothèses pour illustrer, pas des mesures.

| Critère | Poids | Prompt | RAG | Fine-tuning |
| --- | --- | --- | --- | --- |
| Les réponses restent à jour | 3 | 2 | 5 | 1 |
| Doit citer une source | 3 | 2 | 5 | 1 |
| Style maison cohérent | 2 | 3 | 3 | 5 |
| Faible effort de mise en place | 2 | 5 | 3 | 1 |
| Faible entretien | 1 | 5 | 3 | 2 |

Totaux pondérés : prompt = 3x2 + 3x2 + 2x3 + 2x5 + 1x5 = **33**. RAG = 15 + 15 + 6 + 6 + 3 = **45**. Fine-tuning = 3 + 3 + 10 + 2 + 2 = **20**.

Le RAG gagne ici parce que l'actualité et les citations pèsent le plus lourd. Change les poids et la réponse change. Si ce bot avait besoin d'une seule voix rigide pour des millions de réponses et que ses faits étaient figés, le fine-tuning remonterait. Le but n'est pas le vainqueur. Le but est que le choix soit désormais écrit et discutable.

## Quel symptôme observes-tu ?

| Ce que tu vois | Cause probable | Premier geste |
| --- | --- | --- |
| Réponses vagues ou mauvais format | Demande floue | Meilleur prompt, 2 ou 3 exemples |
| Ne connaît pas tes documents | Contexte manquant | RAG, ou colle-les s'ils tiennent |
| Les faits changent souvent | Connaissances périmées | RAG |
| Doit montrer d'où vient une réponse | Pas de traçabilité | RAG avec les noms des sources |
| Même voix stricte à fort volume, le prompt ne cesse de grossir | Comportement | Fine-tuning, ou simplifie d'abord le prompt |

## Un test de 30 cas à lancer cette semaine

Avant toute étape coûteuse, mesure. Le guide d'OpenAI suggère un jeu d'évaluation d'au moins 20 questions avec des réponses correctes connues. La documentation d'Anthropic ajoute que les évaluations doivent refléter la vraie tâche et inclure des cas limites.

1. Écris **30 questions réalistes** tirées de vrais tickets ou e-mails. Inclus 5 questions pièges et 3 où la bonne réponse est « je ne sais pas ».
2. Pour chacune, écris la réponse attendue en une ligne.
3. Définis trois contrôles, valant chacun 1 point : **correct**, **bon format**, **bon ton**. Score maximal = 90.
4. Mets 10 cas de côté. Ne règle rien d'après eux. Ils forment ton contrôle final.
5. Lance le prompt actuel. Note le score et, pour chaque erreur, la cause : fait manquant, mauvais format, mauvais ton, détail inventé.
6. Change **une** seule chose. Relance les mêmes 30 cas.

Un exemple chiffré avec des nombres inventés : le prompt de départ obtient correct 18/30, format 21/30, ton 27/30 = 66/90 (73 %). Sur les 12 réponses incorrectes, 10 viennent de faits manquants. C'est un problème de contexte, donc tu ajoutes de la récupération sur les documents de politique. La relance donne correct 27/30, format 21/30, ton 27/30 = 75/90 (83 %). Le format n'a pas bougé, ce qui montre que la récupération n'était pas la solution pour ces 9 erreurs. Un prompt plus serré avec deux exemples est la prochaine étape économique, pas le fine-tuning.

## Erreurs fréquentes

- **Faire du fine-tuning pour ajouter des faits.** Il enseigne bien des habitudes et suit mal des faits qui changent. Utilise la récupération pour les faits.
- **Construire un RAG pour trois pages.** Si le texte tient dans le prompt, colle-le.
- **Aucune base de comparaison.** Sans premier score, tu ne peux pas savoir si un changement a aidé.
- **Tester sur les cas qui ont servi au réglage.** Garde un jeu de cas mis de côté.
- **Changer trois choses à la fois.** Tu ne sauras pas ce qui a marché.

## Pour aller plus loin

**La récupération a besoin de son propre score.** Si le bon chunk n'atteint jamais le modèle, aucun prompt ne peut te sauver. Note, pour chaque question de test, si le bon passage figurait parmi les premiers résultats. Corrige le découpage en chunks et la recherche avant de toucher au générateur.

**Combiner est normal.** Une configuration mature courante associe un bon prompt, de la récupération pour les connaissances et parfois un petit fine-tuning pour le format ou le style. Le guide d'OpenAI dit de combiner fine-tuning et RAG seulement quand le contexte et le comportement ont tous deux besoin d'être améliorés.

**La qualité des données de fine-tuning compte plus que le volume.** Les exemples d'entraînement doivent ressembler aux entrées de production, et il te faut un jeu de validation mis de côté. Prévois qui rafraîchira les données quand ton produit change.

**Le coût est une hypothèse, pas une constante.** Compare le coût par requête (des prompts plus longs à cause de la récupération) au coût unique d'entraînement et aux règles d'hébergement de ton fournisseur. Utilise la page de prix actuelle de ton fournisseur, pas un chiffre de ce guide.

**Quand ce conseil ne s'applique pas :** les domaines critiques pour la sécurité demandent une revue d'expert au-delà de ces tests. Les très petites tâches n'ont besoin de rien de tout cela : écris le prompt et livre.

## Questions fréquentes

### Dois-je toujours commencer par le prompt ?
Oui, dans presque tous les cas. C'est peu coûteux, rapide, et ça t'oblige à définir le succès. Ne passe à autre chose que si ton test montre un écart que le prompt ne peut pas combler.

### Le RAG est-il meilleur que le fine-tuning ?
Ils résolvent des problèmes différents. Le RAG apporte des connaissances au moment de la question. Le fine-tuning façonne le comportement. Choisis selon le symptôme, pas selon la mode.

### Combien de cas de test suffisent ?
Vingt à cinquante cas réalistes sont un bon début pratique, comme dans le guide d'OpenAI. Plus, c'est mieux quand tu les as. Couvre aussi les cas pièges et les cas « je ne sais pas ».

### Puis-je faire un fine-tuning d'un modèle pour qu'il connaisse mes documents ?
Il peut retenir une partie du contenu, mais les mises à jour sont lentes et tu ne peux pas pointer vers une source. Pour des documents qui changent, la récupération est le choix le plus sûr.

### Et si le test montre que le prompt suffit déjà ?
Alors arrête-toi. L'option la moins chère qui réussit ton test est la bonne.

## Sources

Dernière vérification : 2026-12-02.

- [OpenAI: Optimizing LLM accuracy](https://developers.openai.com/api/docs/guides/optimizing-llm-accuracy)
- [Anthropic: Define success criteria and build evaluations](https://platform.claude.com/docs/en/test-and-evaluate/develop-tests)
- [Lewis et al., Retrieval-Augmented Generation for Knowledge-Intensive NLP Tasks (arXiv 2005.11401)](https://arxiv.org/abs/2005.11401)

## Voir aussi

- [Le RAG pour débutants](@guide:rag)
- [Tutoriel pratique du RAG](@guide:rag-hands-on-tutorial)
- Guide de l'ingénierie de prompts
- [Pourquoi l'IA invente des choses](@guide:hallucination)
- [La fenêtre de contexte expliquée](@guide:context)

## Checklist à imprimer {#print}

### L'ordre à suivre

- [ ] Définir à quoi ressemble une bonne réponse.
- [ ] Essayer d'abord le prompt.
- [ ] Ajouter le RAG si le modèle manque de connaissances.
- [ ] Envisager le fine-tuning pour le comportement, le style ou le format à grande échelle.

### Évaluation

- [ ] J'ai écrit 20 à 50 cas de test réalistes.
- [ ] J'ai inclus des cas pièges et des cas « je ne sais pas ».
- [ ] J'ai défini la notation : correct, bon format, bon ton.
- [ ] J'ai gardé quelques cas de côté comme contrôle final.
- [ ] J'ai mesuré avant de changer quoi que ce soit.
- [ ] J'ai changé une seule chose à la fois et relancé les mêmes cas.

### Avant de choisir une option coûteuse

- [ ] J'ai prouvé que le prompt ne suffit pas.
- [ ] Je sais qui maintiendra les documents ou les données d'entraînement.
- [ ] J'ai consulté la documentation actuelle du fournisseur pour connaître la prise en charge et les limites.

Le prompt d'abord, la récupération pour les connaissances, le fine-tuning pour le comportement, et laisse les preuves décider.
