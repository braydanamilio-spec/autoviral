---
id: choosing-an-ai-model
title: Quel modèle d'IA utiliser ? Un arbre de décision
description: Quel modèle d'IA utiliser ? Réponds à quelques questions oui/non sur ta tâche et tes contraintes pour trouver le bon niveau, sans courir après chaque nouveauté.
date: 2027-01-21
publish_at: 2027-01-21T10:00
order: 129
category: basics
tags: modèles d'IA|comparaison|guide de décision
tagkeys: models|comparison|decision-guide
flow: Définir la tâche>Poser les contraintes>Choisir un niveau>Tester sur tes données>Revoir chaque mois
glance: Méthode=la tâche d'abord, le modèle ensuite|Niveaux=rapide, équilibré, le plus capable|Test clé=lance tes propres exemples
anchors: quel modèle d'IA utiliser|choisir un modèle d'IA|quel est le meilleur modèle d'IA|comment choisir un modèle d'IA
sources: Anthropic Docs: Models overview|https://platform.claude.com/docs/en/models/overview;;OpenAI Docs: Models|https://developers.openai.com/api/docs/models;;Google AI for Developers: Gemini models|https://aistudio.google.com/docs/models;;NIST AI Risk Management Framework|https://www.nist.gov/itl/ai-risk-management-framework
related: compare, tokens, caching, context
level: Débutant
verified: 2026-12-02
value: Un calcul de coût mensuel avec des prix fictifs annoncés, une grille de notation à copier-coller et une règle de coût attendu des erreurs pour décider quand payer un plus gros modèle.
format: decision-tree
opening: definition-contrast
approved: 2026-12-05 owner standing rule 2026-12-04: web articles publish when QA passes; translation reviewed by a separate AI agent (owner decision 2026-12-05 relayed by coordinating session: no native review)
---

Choisir un modèle, ce n'est pas choisir une marque. Une marque, c'est un logo et un abonnement. Un modèle est une combinaison précise de qualité, de vitesse, de prix, de quantité de texte qu'il peut prendre en compte, d'outils qu'il peut utiliser et de politique de données applicable, et tout cela varie selon le niveau, même au sein d'une seule entreprise. Demander « quel est le meilleur modèle ? » mélange la marque et le modèle, et aucun classement ne peut répondre pour ta tâche de mardi.

Ce guide part donc de ta situation. Réponds aux questions ci-dessous dans l'ordre, suis la branche, et tu arrives à un niveau et à un petit test, pas à un nom de produit. Les noms changent toutes les quelques semaines : pour les gammes actuelles, consulte les pages des éditeurs : l'[aperçu des modèles d'Anthropic](https://platform.claude.com/docs/en/models/overview), la [page des modèles d'OpenAI](https://developers.openai.com/api/docs/models) et la [page des modèles Gemini de Google](https://aistudio.google.com/docs/models). Les benchmarks publics servent à établir une présélection, mais ils testent des choses précises dans des conditions précises et reflètent rarement tes documents, ton style ou ta tolérance au risque.

## L'arbre

Lis de haut en bas. Arrête-toi à la première branche qui s'applique.

```
Q1  L'entrée contient-elle des données privées ou confidentielles ?
 |- OUI -> Vérifie D'ABORD le type de compte et les conditions de données. Inacceptable ?
 |         Arrête, ou retire les données. Acceptable ? Passe à Q2, outils approuvés seulement.
 '- NON -> Q2

Q2  Une mauvaise réponse te coûte-t-elle plus d'environ une heure de rattrapage ?
 |- OUI -> Feuille C (le plus capable) + vérification indépendante
 '- NON -> Q3

Q3  L'entrée est-elle longue (rapport complet, contrat ou de nombreuses pages) ?
 |- OUI -> Choisis un modèle avec assez de contexte ; feuille B ou C. Vérifie avec la source.
 '- NON -> Q4

Q4  L'exécutes-tu des centaines ou des milliers de fois (classer, étiqueter, extraire) ?
 |- OUI -> Feuille A (rapide, peu cher) + liste d'étiquettes claire + test sur un échantillon
 '- NON -> Q5

Q5  As-tu besoin de recherche web, de fichiers, d'images, de tableurs ou d'exécution de code ?
 |- OUI -> Choisis l'application/la formule qui propose l'outil, puis son niveau équilibré (feuille B)
 '- NON -> Feuille B (équilibré), descends vers A si c'est plus qu'il n'en faut
```

## Lire chaque branche

### Q1 : la sensibilité d'abord

Tester la qualité ne sert à rien si le type de compte ou les conditions de données excluent l'outil : règle cela avant tout le reste. Notre [checklist de confidentialité](@guide:ai-privacy-checklist) et le [guide de sécurité](@guide:safety) indiquent quoi regarder. Si tu ne peux pas confirmer les conditions, retire les détails sensibles ou utilise un autre outil, approuvé.

### Q2 : le coût attendu d'une erreur

Une règle simple : si une mauvaise réponse te coûte une heure de rattrapage dans ne serait-ce que quelques pour cent des cas, un niveau plus capable peut se rentabiliser. Pour une décision à fort enjeu, utilise l'option la plus capable à laquelle tu as accès, puis vérifie de façon indépendante et fais intervenir une personne qualifiée. Notre [guide sur les hallucinations](@guide:hallucination) montre comment contrôler une réponse.

### Q3 : la longueur

Combien de texte le modèle doit-il retenir à la fois ? Lis ce qui concerne la [fenêtre de contexte](@guide:context) et les [tokens](@guide:tokens), car les entrées longues coûtent plus cher et peuvent mettre les modèles en difficulté. Pour un long rapport, fournis le texte intégral et vérifie les points clés dans l'original.

### Q4 : le volume

Une question par jour ou dix mille requêtes par mois ? À fort volume, le coût et le cache dominent ; vois le [prompt caching expliqué](@guide:caching).

### Q5 : les outils et le reste

Tous les modèles et applications ne proposent pas les mêmes outils. La vitesse et le budget (gratuit, abonnement ou paiement à l'usage, donc consulte la page tarifaire actuelle) départagent. Certaines applications choisissent le modèle automatiquement ; les niveaux ci-dessous décrivent tout de même le principe.

## Les feuilles : ce que tu choisis et ce que cela coûte

La plupart des fournisseurs proposent à peu près trois niveaux. Les noms diffèrent, mais les compromis sont stables.

| Feuille | Niveau | Adapté à | Contrepartie |
| --- | --- | --- | --- |
| A | Rapide et petit | Reformuler, étiqueter, résumés courts, brouillons que tu vas retoucher | Peut décevoir sur un raisonnement fin ou des documents longs |
| B | Équilibré | Écriture courante, analyse, aide au code | Un choix par défaut raisonnable, ni le moins cher ni le plus fort |
| C | Le plus capable (souvent avec raisonnement étendu) | Problèmes difficiles, longs documents, erreurs coûteuses | Plus lent et plus cher |

La règle pratique : **commence au milieu, descends si c'est plus qu'il n'en faut, et monte seulement si les résultats ne sont pas à la hauteur sur ton test.** Monter doit répondre à des preuves, pas à l'engouement.

Où tombent en général les tâches courantes : reformuler un paragraphe sur un ton plus amical, c'est A ou B. Résumer un long rapport, B ou C avec vérification. Déboguer un script, B ou C, idéalement avec exécution de code ou intégration à l'éditeur (pour une comparaison sur le code, vois [ChatGPT vs Claude pour coder](@guide:chatgpt-vs-claude-coding)). Les questions du quotidien et l'apprentissage conviennent à un assistant gratuit, et notre [guide Gemini pour débutants](@guide:gemini-beginner-guide) montre une façon d'explorer un compte gratuit. Classer des centaines de messages d'assistance, c'est A avec une liste d'étiquettes claire. Pour un face-à-face des grands assistants, lis notre [comparatif ChatGPT vs Claude vs Gemini](@guide:compare), et pour la boîte à outils élargie, les meilleurs outils d'IA gratuits.

## Teste avant de t'engager

L'arbre te donne un candidat. Un test de dix minutes le confirme.

1. Réunis **trois à cinq exemples réels** de ta tâche, sans les détails sensibles.
2. Écris **un prompt clair**, formulé à l'identique pour chaque modèle. Vois le guide d'ingénierie de prompts pour débutants.
3. Passe chaque exemple dans deux ou trois modèles ou niveaux candidats.
4. **Note les résultats** sur l'exactitude, l'utilité, le ton et l'effort de correction.
5. Note la **vitesse et le coût** à côté de la qualité.
6. **Choisis l'option la moins chère qui atteint ton exigence,** et écris pourquoi.

Note les résultats toi-même, ou au moins par sondage, plutôt que de laisser un modèle évaluer ses propres réponses. Puis donne une durée de vie à la décision : revois-la chaque mois ou quand un prix, une politique, un niveau ou une tâche change, et ignore les annonces de nouveaux modèles entre-temps. Changer sans cesse te coûte tes habitudes de prompt et tes instructions enregistrées.

## Pour aller plus loin : chiffrer la décision

### Estimer le coût avec des hypothèses annoncées

Pour une API ou toute offre facturée à l'usage, le coût mensuel vaut à peu près requêtes x (tokens d'entrée x prix d'entrée + tokens de sortie x prix de sortie). Les prix ci-dessous sont des **valeurs fictives d'illustration**, pas les prix réels d'un éditeur. Remplace-les par les chiffres de la page tarifaire actuelle.

| | Niveau A (fictif) | Niveau B (fictif) |
| --- | --- | --- |
| Prix d'entrée par million de tokens | 1 | 5 |
| Prix de sortie par million de tokens | 4 | 20 |
| Charge : 10 000 requêtes, 2 000 tokens d'entrée et 500 de sortie chacune (20 M d'entrée, 5 M de sortie) | 20 + 20 = 40 par mois | 100 + 100 = 200 par mois |

L'écart est de 160 par mois. Ne monte que si les meilleurs résultats valent davantage. Si les mêmes longues instructions se répètent dans chaque requête, le [prompt caching](@guide:caching) peut changer ce calcul.

### Une grille de notation à copier

```
tâche : [UNE PHRASE]       règle éliminatoire : [ex. aucun chiffre inventé]
exemple | modèle/niveau | correct ? (0-2) | ton ok ? (0-2) | minutes de correction | secondes pour répondre
1       | [A]           |                 |                |                       |
1       | [B]           |                 |                |                       |
```

Utilise le même prompt pour chaque ligne. Tout manquement à la règle éliminatoire disqualifie un modèle, quelles que soient ses autres notes.

### Pièges rencontrés en pratique

- **Juger sur un seul exemple :** utilises-en au moins trois à cinq.
- **Prompt réglé pour un modèle :** une heure sur le prompt A, puis une comparaison injuste avec un prompt B non réglé.
- **Oublier les retraits :** les éditeurs retirent les anciennes versions selon des calendriers publiés (vois la [page des obsolescences d'Anthropic](https://platform.claude.com/docs/en/about-claude/model-deprecations)), donc fige une version dans les automatisations et planifie un contrôle.
- **La politique de données en dernier :** c'est pourquoi Q1 est en haut de l'arbre.

**Quand ce conseil ne s'applique pas :** si ton application choisit le modèle à ta place, ou si ton employeur en impose un, tu ne peux pas choisir de niveau, et la partie utile est le test : repère ce qu'il fait mal et compense dans ton prompt. Les prix de cet article ne sont volontairement pas réels : consulte toujours les pages des éditeurs.

## Récupère la grille de comparaison

Tu veux une structure pour tes propres tests ? Utilise la [ressource gratuite de comparaison](@res:free-workflow) pour consigner au même endroit ta tâche, tes contraintes, tes notes et ton choix final.

## À retenir

- Pars de la tâche et des contraintes, pas d'un classement ni d'une marque.
- Règle d'abord la sensibilité des données, puis le coût d'une erreur, la longueur, le volume et les outils.
- Raisonne en niveaux (rapide, équilibré, le plus capable) et ne monte que lorsque ton test l'exige.
- Teste deux ou trois options sur trois à cinq exemples réels avant de décider.
- Fixe une date de révision et ignore le bruit des annonces entre-temps.

## Questions fréquentes

### Quel est le meilleur modèle d'IA dans l'absolu ?
Il n'existe pas de modèle unique meilleur pour toutes les tâches. La qualité, la vitesse, le coût et les outils disponibles varient : le bon choix dépend de ton travail, de tes contraintes et d'un test rapide avec tes propres exemples.

### Me faut-il à chaque fois le modèle le plus récent ?
En général non. Le modèle le plus récent ou le plus capable peut être plus lent et plus cher, et un plus petit peut très bien gérer les tâches simples. Passe au supérieur quand ton test montre un écart réel.

### Les scores de benchmarks sont-ils fiables pour choisir ?
Ils aident à établir une présélection, mais mesurent des tâches précises dans des conditions précises. Tes propres documents et critères sont un meilleur guide.

### Un seul assistant pour tout, ou plusieurs ?
Un seul est plus simple, et beaucoup de gens s'en sortent très bien avec un assistant équilibré. En ajouter un second pour certains travaux, comme les longs documents ou le code, a du sens quand tu as la preuve qu'il aide.

### À quelle fréquence revoir mon choix ?
Un contrôle mensuel ou trimestriel suffit à la plupart des gens. Revois-le plus tôt si les prix, les politiques ou tes tâches changent.
