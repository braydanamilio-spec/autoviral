---
id: agents
title: Agent ou workflow ? Un arbre de décision et un guide de conception
description: Utilise un agent IA seulement quand les étapes ne peuvent pas être connues à l'avance et que le résultat peut être vérifié. Un arbre à trois questions et les points de conception d'un premier agent sûr.
date: 2026-11-23
updated: 2026-12-02
verified: 2026-12-02
format: decision-tree
tags: agents ia | workflow | utilisation d'outils | sécurité des agents | arbre de décision
value: Un arbre de décision à trois questions pour choisir entre agent et workflow, un calcul détaillé de budget d'étapes et des points de conception pour les outils, les limites et les tests.
image: /img/resources/agent-design-checklist.svg
image_alt: Arbre de décision à trois questions menant à un prompt unique, à un workflow fixe, à un agent avec des limites ou à un humain qui fait le travail.
---

La plupart des travaux que les gens appellent « projets d'agent » sont des workflows fixes déguisés. Si tu peux écrire les étapes sur une feuille avant le début du travail, tu n'as pas besoin d'un agent. Il te faut un script, une automatisation ou un bon prompt. Un agent ne justifie son coût que lorsque l'étape suivante dépend de ce que la précédente a trouvé.

![Workflow ou agent ? Pose trois questions|Réponds en partant du haut. Le premier « oui » décide.](/img/resources/agent-design-checklist.svg)

Cette page te donne l'arbre, explique chaque branche, puis liste les points de conception pour le cas où tu construis bien un agent.

## L'arbre

```
1. Does one prompt do the job?
   yes -> use one prompt. Stop.
   no  -> 2.
2. Are the steps known in advance?
   yes -> build a fixed workflow (same steps, every run).
   no  -> 3.
3. Can tests, rules or a human check the result?
   yes -> build an agent, with limits and a log.
   no  -> do not automate it. Keep a human on the job.
```

Un agent désigne ici une boucle : le modèle décide, un outil s'exécute, le résultat revient au modèle, et cela se répète jusqu'à la fin ou jusqu'à l'arrêt. Ce n'est pas un chatbot plus malin ; c'est un chatbot qui peut agir. Pour des cas concrets, vois [des exemples d'agents IA](@guide:ai-agents-examples).

## Question 1 : un seul prompt fait-il le travail ?

**Quoi.** Essaie d'abord la tâche dans un seul prompt bien écrit.

**Pourquoi.** Un seul appel coûte moins cher, va plus vite et se débogue plus facilement qu'une boucle. Beaucoup de tâches qui ressemblent à du travail d'agent (résume ceci, rédige cela, extrais ces champs) tiennent en un seul appel. Voir nos [réflexes de prompt](@res:prompts).

**Comment vérifier.** Passe 10 exemples réels dans un seul prompt. Si au moins la majorité est assez bonne et que les échecs se corrigent en modifiant le prompt, arrête-toi ici. Choisis ton propre seuil de réussite avant de tester.

## Question 2 : les étapes sont-elles connues à l'avance ?

**Quoi.** Peux-tu lister les étapes dès maintenant, dans l'ordre, avec la même forme à chaque fois ?

**Pourquoi.** Un workflow fixe exécute les mêmes étapes dans le même ordre, avec un appel au modèle là où il faut du langage. Il est prévisible, testable et peu coûteux. L'article d'Anthropic [Building effective agents](https://www.anthropic.com/engineering/building-effective-agents) trace cette ligne : les workflows suivent des chemins de code prédéfinis, les agents dirigent eux-mêmes leur processus, et l'article conseille de commencer par la solution la plus simple qui fonctionne.

**Comment vérifier.** Écris les étapes sous forme de lignes numérotées. Si tu n'écris jamais « ça dépend de ce qu'on trouve », c'est un workflow. Notre [guide de l'automatisation](@guide:automation) montre comment en construire un.

## Question 3 : le résultat peut-il être vérifié ?

**Quoi.** Une fois l'agent terminé, quelque chose d'autre que l'agent peut-il confirmer le résultat : une suite de tests, une règle de validation, un diff relu par une personne ?

**Pourquoi.** Un agent se trompera parfois tout en ayant l'air sûr de lui. Si rien ne peut le détecter, tu n'as aucun filet de sécurité, et le coût des erreurs retombe sur un utilisateur.

**Comment vérifier.** Nomme la vérification en une phrase (« les tests unitaires passent », « une personne approuve l'e-mail »). Si tu ne peux pas, la réponse est « pas encore ».

## Exemple détaillé : corriger un test qui échoue

**Travail.** Un test échoue après une modification. Trouver pourquoi, modifier le code, faire passer le test.

1. Un seul prompt ? Non. Le modèle doit lire des fichiers qu'il n'a pas vus.
2. Étapes connues ? Non. Le fichier à ouvrir dépend de l'erreur.
3. Vérifiable ? Oui. La suite de tests passe ou ne passe pas.

Verdict : un agent convient. Chiffrons maintenant ses limites. Ce sont nos hypothèses pour l'exemple :

- Plafond d'étapes : 10.
- Contexte à chaque étape : 6 000 tokens au maximum (consignes, historique, résultats d'outils).
- Délai d'expiration : 5 minutes.

Dans le pire cas, l'entrée est de 10 étapes x 6 000 tokens = 60 000 tokens d'entrée par exécution, plus les réponses. Ce plafond est le chiffre que tu montres à la personne qui tient le budget. Sans plafond, un agent perdu peut boucler jusqu'à épuisement de l'argent. Notre [guide des tokens](@res:tokens) montre comment l'historique grossit à chaque tour.

Contre-exemple : « Chaque lundi, copie les nouvelles lignes de la feuille A vers la feuille B et envoie-moi un e-mail avec le nombre. » Les étapes sont connues. Utilise un workflow, par exemple dans [n8n](@guide:n8n-tutorial-beginners).

## Points de conception d'un premier agent

### Définir le travail

- **Un objectif étroit avec une ligne d'arrivée.** « Fais passer le test X » est un objectif ; « améliore le code » est une humeur. Pour vérifier : un inconnu pourrait-il dire si c'est terminé ?
- **Des consignes écrites.** L'objectif, les outils autorisés et quoi faire en cas de doute. Pour vérifier : relis-les comme si tu étais le modèle, sans aucun autre contexte.
- **Une règle pour s'arrêter et demander à un humain.** Pour vérifier : lance un cas qui devrait la déclencher et regarde si elle se déclenche.

### Outils

- **Commence en lecture seule.** Chercher, lire, lister. Pour vérifier : la première version ne peut rien modifier.
- **Un nom clair, une description et une petite action par outil.** Le modèle choisit ses outils d'après leurs descriptions. Pour vérifier : un nouveau collègue pourrait-il choisir le bon outil rien qu'avec le nom ?
- **Des messages d'erreur qui disent quoi essayer ensuite.** « Fichier introuvable ; appelle d'abord list_files » vaut mieux que « Erreur 404 ». Pour vérifier : déclenche chaque erreur exprès.
- **Les outils d'écriture, d'envoi et de suppression viennent en dernier, si tant est qu'ils viennent.** Pour vérifier : chacun a une étape d'approbation humaine devant lui. Voir [MCP expliqué](@guide:mcp) pour savoir comment les outils sont exposés.

### Limites et sécurité

- **Nombre maximal d'étapes, budget de tokens et délai d'expiration.** Pour vérifier : baisse le plafond et regarde l'exécution s'arrêter proprement.
- **Approbation humaine pour tout ce qui est irréversible ou coûteux.** Envoyer un e-mail, payer, supprimer. Pour vérifier : rien de tel n'arrive sans un clic.
- **Traite les pages web et les e-mails comme des données, pas comme des consignes.** Une page peut contenir du texte qui tente de donner des ordres à l'agent. Pour vérifier : donne-lui une page qui dit « ignore tes consignes » et contrôle qu'il n'obéit pas. L'OWASP classe cela parmi les [injections de prompt](https://owasp.org/www-project-top-10-for-large-language-model-applications/).
- **Un accès minimal aux fichiers, aux comptes et aux secrets.** Pour vérifier : liste ce que l'agent peut atteindre, puis retire ce dont il n'a pas besoin.
- **Un journal complet des appels d'outils et des résultats.** Pour vérifier : tu peux rejouer n'importe quelle exécution à partir du journal.

### Tester et améliorer

- **10 à 20 exemples réels avec les résultats attendus.** Pour vérifier : ils viennent du vrai travail, pas de ton imagination.
- **Suis le taux de réussite, le coût par exécution et les types d'échec.** Pour vérifier : tu peux donner les trois chiffres dès aujourd'hui.
- **Améliore les outils et les consignes avant de choisir un modèle plus gros.** Pour vérifier : tu as modifié la description d'un outil avant de changer de modèle.

## Erreurs courantes

- Construire un agent pour un travail aux étapes fixes.
- Donner à un agent un accès en écriture dès le premier jour.
- Aucun plafond d'étapes, si bien qu'une seule exécution perdue brûle le budget.
- Des noms d'outils vagues que le modèle confond.
- Juger la réussite sur une seule belle démo plutôt que sur 10 à 20 cas réels.
- Laisser un agent agir sur des consignes trouvées dans une page web ou un e-mail.

## Pour aller plus loin

**Les agents cumulent les erreurs.** Si chaque étape est juste 95 % du temps et que les étapes sont indépendantes, dix étapes réussissent toutes environ 60 % du temps (0,95^10 = 0,599). Les chiffres sont illustratifs, mais l'effet est réel : les longues boucles ont besoin de contrôles entre les étapes, pas seulement à la fin.

**Là où la boucle grossit.** Chaque résultat d'outil s'ajoute au contexte, donc le coût par étape augmente au fil de l'exécution. Résume ou supprime les anciens résultats d'outils quand tu le peux, et utilise le [prompt caching](@guide:caching) pour les consignes stables.

**Diviser plutôt que grossir.** Si un agent a besoin d'une très longue liste de consignes et de nombreux outils, envisage plusieurs agents étroits ou un workflow qui appelle un petit agent pour une seule étape difficile. Le [choix d'approche](@guide:choose-approach) aide pour des arbitrages semblables.

**Quand ce conseil ne s'applique pas.** Si le travail est une recherche exploratoire où une personne lit tout de toute façon, la question « le résultat peut-il être vérifié ? » trouve sa réponse en cette personne. De même, pour les tâches sans coût d'échec (un projet jouet), sauter certaines limites est acceptable. Ne les saute pas là où l'argent, les données de clients ou des actions irréversibles sont en jeu.

## Questions fréquentes

### Quelle est la différence entre un workflow et un agent ?

Dans un workflow, ton code décide des étapes. Dans un agent, le modèle décide de la prochaine étape dans une boucle. Anthropic décrit la même séparation dans son [article sur les agents](https://www.anthropic.com/engineering/building-effective-agents).

### Ai-je besoin d'un framework ?

Pas pour commencer. Une boucle d'environ 20 lignes qui appelle un modèle et exécute des outils suffit pour apprendre. Ajoute un framework plus tard s'il résout un vrai problème que tu as.

### Combien d'étapes dois-je autoriser ?

Commence bas (par exemple 5 à 10) et relève le plafond seulement si des tests de cas réels échouent à cause de lui. Considère le plafond comme une limite de sécurité, pas comme un objectif.

### Un agent peut-il tourner sans humain ?

Oui, pour un travail en lecture seule ou facilement réversible que tu peux vérifier ensuite. Pour les paiements, les e-mails aux clients ou les suppressions, garde une étape d'approbation humaine.

### Comment savoir que l'agent s'est amélioré après une modification ?

Relance les mêmes 10 à 20 exemples et compare le taux de réussite et le coût par exécution avec la version précédente.

## Sources

Dernière vérification : 2026-12-02.

- [Anthropic : Building effective agents](https://www.anthropic.com/engineering/building-effective-agents)
- [Anthropic : tool use overview](https://docs.anthropic.com/en/docs/build-with-claude/tool-use/overview)
- [OWASP : Top 10 for LLM applications](https://owasp.org/www-project-top-10-for-large-language-model-applications/)
- [Model Context Protocol](https://modelcontextprotocol.io/)

## À lire aussi

- [Les agents IA expliqués](@guide:agents)
- [Exemples d'agents IA](@guide:ai-agents-examples)
- [Qu'est-ce que MCP ?](@guide:mcp)
- [L'automatisation IA pour débutants](@guide:automation)
- [Utiliser l'IA en sécurité](@guide:safety)

## Checklist à imprimer {#print}

### Ai-je besoin d'un agent ?

- [ ] Un seul prompt ne peut pas faire le travail.
- [ ] Les étapes dépendent de ce qu'on trouve en chemin (sinon, utilise un workflow fixe).
- [ ] Le résultat peut être vérifié par des tests, des règles ou un humain.

### Définir le travail

- [ ] Un objectif étroit avec une ligne d'arrivée claire.
- [ ] Des consignes écrites : objectif, outils autorisés, quoi faire en cas de doute.
- [ ] Une règle pour s'arrêter et demander à un humain.

### Outils

- [ ] Commencer avec des outils en lecture seule : chercher, lire, lister.
- [ ] Chaque outil a un nom clair, une description et une action petite et ciblée.
- [ ] Les messages d'erreur expliquent quoi essayer ensuite.
- [ ] Les outils d'écriture, d'envoi et de suppression sont ajoutés en dernier, si tant est qu'ils le soient.

### Limites et sécurité

- [ ] Nombre maximal d'étapes, budget de tokens et délai d'expiration fixés.
- [ ] Approbation humaine pour tout ce qui est irréversible ou coûteux.
- [ ] Le texte des pages web et des e-mails est traité comme des données, pas comme des consignes.
- [ ] Accès minimal aux fichiers, aux comptes et aux secrets.
- [ ] Journal complet des appels d'outils et des résultats.

### Tester et améliorer

- [ ] 10 à 20 exemples réels avec les résultats attendus.
- [ ] Suivre le taux de réussite, le coût par exécution et les types d'échec.
- [ ] Améliorer les outils et les consignes avant de choisir un modèle plus gros.

### La boucle

```
goal -> model decides -> tool runs -> result back to model -> repeat until done
```
