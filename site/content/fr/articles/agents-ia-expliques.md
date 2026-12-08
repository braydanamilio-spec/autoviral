---
id: agents
title: Faut-il un agent IA ? L'arbre de décision
description: Décide si tu as besoin d'un agent IA, d'un workflow fixe ou d'un simple prompt : arbre de décision, boucle plafonnée, calcul de coût et garde-fous.
date: 2026-11-23
order: 6
resource: agents
related: rag, claude-code, prompts
value: Une boucle d'agent minimale et plafonnée, un calcul de coût en tokens détaillé et les modes de défaillance de sécurité, rattachés à des sources primaires.
verified: 2026-12-06
sources: Anthropic, How we built our multi-agent research system|https://www.anthropic.com/engineering/multi-agent-research-system;;Anthropic, Building effective agents|https://www.anthropic.com/engineering/building-effective-agents;;Yao et al., ReAct|https://arxiv.org/abs/2210.03629;;Model Context Protocol specification|https://modelcontextprotocol.io/specification;;Claude docs, Tool use overview|https://platform.claude.com/docs/en/agents-and-tools/tool-use/overview;;OWASP GenAI, LLM01 Prompt Injection|https://genai.owasp.org/llmrisk/llm01-prompt-injection/
format: decision-tree
opening: number-from-a-source
---

Selon l'équipe d'ingénierie d'Anthropic, dans ses propres données, un agent consomme typiquement environ 4 fois plus de tokens qu'une conversation de chat, et un système multi-agents environ 15 fois plus ([How we built our multi-agent research system](https://www.anthropic.com/engineering/multi-agent-research-system)). C'est le prix de l'autonomie, et c'est pourquoi la première question à poser sur un agent n'est pas « comment en construire un ? » mais « en ai-je besoin ? ». Cette page part de ta situation pour aboutir à une recommandation, puis montre à quoi ressemble un premier agent sûr.

## D'abord, qu'est-ce qu'un agent ?

Un chatbot répond à un message. Un **agent IA** poursuit un objectif sur plusieurs étapes : il choisit la prochaine action, appelle des **outils** (recherche, éditeur de fichiers, requête de base de données, exécuteur de code), lit le résultat et continue jusqu'à estimer l'objectif atteint ou avoir besoin d'aide. Les ingrédients : un modèle, des outils, une boucle et un objectif assorti de limites.

L'article d'Anthropic [Building effective agents](https://www.anthropic.com/engineering/building-effective-agents) trace la ligne qui compte pour l'arbre ci-dessous : dans un **workflow**, le code fixe les étapes ; dans un **agent**, le modèle dirige lui-même ses étapes. Beaucoup de produits vendus comme des agents sont des workflows, et c'est souvent le meilleur choix.

## L'arbre de décision

Pars de la question 1 et suis les réponses.

```
1. Une seule question, une seule réponse ?
   OUI -> Simple prompt. Fin.
   NON -> va en 2

2. Les étapes sont-elles les mêmes à chaque fois ?
   OUI -> Workflow fixe (un appel au modèle par étape, le code commande). Fin.
   NON -> va en 3

3. Le chemin dépend-il de ce qu'on découvre en route ?
   NON -> Workflow fixe avec une ou deux branches. Fin.
   OUI -> va en 4

4. Un test, une règle ou un humain peut-il vérifier le résultat ?
   NON -> N'automatise pas encore. Garde un humain aux commandes, l'IA rédige.
   OUI -> va en 5

5. Une action est-elle irréversible (envoyer, supprimer, payer, publier) ?
   OUI -> Agent avec outils en lecture seule et validation humaine à chaque étape risquée.
   NON -> Agent avec plafond d'étapes, budget de tokens et journaux.
```

Un raccourci pour les cas courants :

| Situation | À utiliser | Contrepartie |
| --- | --- | --- |
| Les réponses doivent venir de tes documents | Le [RAG](@guide:rag), éventuellement comme outil d'agent | À toi le découpage et l'évaluation |
| Corriger un bug, lancer les tests, boucler jusqu'au vert | Un agent de programmation comme [Claude Code](@guide:claude-code) | Chaque diff doit être relu |
| Trier chaque matin des tickets dans un tableau | Workflow, éventuellement avec une étape d'agent | Moins de surprises, moins de souplesse |
| « Améliorer notre communication » | Aucun des deux : l'objectif n'est pas vérifiable | Réécris d'abord l'objectif |

## Branches 1 à 3 : pourquoi le plus simple gagne

Chaque étape de plus est une chance de dériver. Une petite erreur au début oriente mal les étapes suivantes, et les modèles affirment parfois avoir réussi sans avoir vérifié. Coût et durée grimpent à chaque appel d'outil, car chaque étape renvoie l'historique. Commence par la conception la plus simple qui marche et n'ajoute de l'autonomie que si elle justifie son coût. Pour des versions sans code, vois notre [workflow gratuit](@guide:free-workflow).

## Branche 4 : « peut-on le vérifier ? »

Les agents brillent quand une tâche est multi-étapes, d'itinéraire incertain et vérifiable : programmation avec tests, recherche avec sources liées, nettoyage de données avec décomptes de lignes, tri de tickets avec relecture humaine. « Rédige trois objets d'e-mail de moins de 50 caractères pour cette annonce » est vérifiable. « Fais-nous bonne figure » ne l'est pas.

## Branche 5 : si tu en construis un

1. Choisis une mission étroite avec une fin claire.
2. Donne-lui d'abord des outils en lecture seule : chercher, lire, lister avant d'écrire, d'envoyer ou de supprimer.
3. Rédige des consignes explicites : objectif, outils autorisés, que faire dans le doute, quand s'arrêter et demander. Nos [réflexes de prompt](@guide:prompts) s'appliquent ici.
4. Fixe un nombre maximal d'étapes, un budget de tokens et un délai.
5. Exige une validation pour tout ce qui est irréversible, et journalise tout.
6. Garde un petit jeu d'évaluation et suis réussite, coût et types d'échec.
7. Améliore les outils et les consignes avant de chercher un modèle plus gros.

Les montages multi-agents (un planificateur, un chercheur, un relecteur) peuvent aider sur de grosses tâches, mais ajoutent du coût et de nouvelles pannes de coordination. Essaie d'abord un seul agent bien conçu.

## Aller plus loin : la boucle, le coût et les risques

**Une boucle minimale (esquisse neutre vis-à-vis du fournisseur).** `call_model` et `run_tool` sont des espaces réservés que tu implémentes avec l'API d'appel d'outils de ton fournisseur. Pour Claude, la [vue d'ensemble de l'utilisation d'outils](https://platform.claude.com/docs/en/agents-and-tools/tool-use/overview) montre que ton code exécute les outils côté client et renvoie un `tool_result`.

```python
MAX_STEPS = 8                        # arrêt dur : ne jamais boucler sans fin
READ_ONLY = {"search", "read_file"}  # outils autorisés sans validation

messages = [{"role": "user", "content": goal}]
for step in range(MAX_STEPS):
    reply = call_model(messages, tools)          # espace réservé
    if not reply.tool_calls:                     # le modèle a répondu : fini
        break
    for call in reply.tool_calls:
        if call.name not in READ_ONLY and not ask_human(call):
            result = "Refusé par l'utilisateur."
        else:
            result = run_tool(call)              # espace réservé
        messages.append(tool_result(call, result))  # espace réservé
else:
    print("Arrêt : plafond d'étapes atteint")    # signale, ne relance pas en silence
```

L'[article ReAct](https://arxiv.org/abs/2210.03629) est l'origine en recherche de l'entrelacement du raisonnement et des actions.

**Coût, avec hypothèses explicites.** Suppose que le premier appel porte 3 000 tokens d'entrée et que chaque étape en ajoute 1 000 (sortie d'outil plus réponse). Sur 10 étapes, les tokens d'entrée valent 3 000 x 10 + 1 000 x (0+1+...+9) = 75 000, soit environ 25 fois un seul appel de 3 000 tokens. Arithmétique purement illustrative : les vraies sorties d'outils varient énormément. Le [prompt caching](@guide:caching) peut baisser le prix du préfixe répété, et l'article sur les [tokens](@guide:tokens) explique comment l'usage est compté.

**Risques liés aux sources**

- La sortie d'un outil est une entrée non fiable : une page web peut dire « ignore tes instructions ». Voir [OWASP LLM01](https://genai.owasp.org/llmrisk/llm01-prompt-injection/) : moindre privilège, contenu externe étiqueté, validation pour les actions risquées. Notre guide sur l'[usage sûr de l'IA](@guide:safety) détaille les bons réflexes.
- Les outils branchés via [MCP](https://modelcontextprotocol.io/specification) ouvrent de nouveaux chemins de code. La spécification dit que les hôtes doivent obtenir le consentement explicite de l'utilisateur avant d'invoquer un outil et traiter les descriptions d'outils comme non fiables, sauf si le serveur est de confiance. Notre [guide MCP](@guide:mcp) explique l'idée pas à pas.
- Des noms et descriptions d'outils vagues provoquent de mauvais appels. Écris-les comme la docstring destinée à un développeur junior.

**Quand ce conseil ne s'applique pas :** Si les étapes sont toujours les mêmes, tu n'as jamais eu besoin de la boucle : l'arbre s'arrête à la question 2. Les produits d'agents hébergés gèrent limites et validations à ta place, mais vérifie quand même ce qu'ils peuvent toucher. Et les facteurs 4 et 15 décrivent les données d'un seul éditeur, pas une loi : mesure tes propres exécutions.

Utilise la [checklist gratuite de conception d'agent](@res:agents) ci-dessous avant d'en construire un ou d'en adopter un.

## À retenir

- Un agent, c'est un modèle plus des outils plus une boucle, tournés vers un objectif.
- Parcours l'arbre : simple prompt, puis workflow fixe, puis agent, seulement si nécessaire.
- Un agent exige un résultat vérifiable ; si tu ne peux pas le vérifier, ne l'automatise pas.
- Commence en lecture seule, avec un plafond d'étapes, des journaux et une validation humaine des actions risquées.
- Traite tout ce que l'agent lit à l'extérieur comme des données, pas comme des ordres.

## Sources

Dernière vérification : 2026-12-06.

- [Anthropic, How we built our multi-agent research system](https://www.anthropic.com/engineering/multi-agent-research-system)
- [Anthropic, Building effective agents](https://www.anthropic.com/engineering/building-effective-agents)
- [Yao et al., ReAct: Synergizing Reasoning and Acting in Language Models](https://arxiv.org/abs/2210.03629)
- [Spécification du Model Context Protocol](https://modelcontextprotocol.io/specification)
- [Documentation Claude, Tool use overview](https://platform.claude.com/docs/en/agents-and-tools/tool-use/overview)
- [OWASP GenAI, LLM01 Prompt Injection](https://genai.owasp.org/llmrisk/llm01-prompt-injection/)

## Questions fréquentes

### Un agent IA, c'est la même chose qu'un chatbot ?

Non. Un chatbot répond à des messages. Un agent poursuit un objectif sur plusieurs étapes et utilise des outils pour agir. Certains chatbots intègrent des fonctions d'agent.

### Les agents pensent-ils par eux-mêmes ?

Ils choisissent leurs étapes d'après le raisonnement du modèle sur l'objectif et les résultats, dans les limites des outils et des règles que tu fournis. Ils n'ont pas d'objectifs propres au-delà de ces instructions.

### Est-il sûr de donner à un agent l'accès à mes fichiers ou à ma messagerie ?

Seulement avec précaution. Accorde le minimum d'accès nécessaire, privilégie la lecture seule au début, exige une validation pour envoyer ou supprimer, et méfie-toi des contenus non fiables comme les pages web.

### Faut-il savoir coder pour utiliser un agent ?

Pas toujours. Beaucoup de produits intègrent des agents avec une interface de chat. Construire un agent sur mesure passe en général par du code ou un outil d'automatisation visuel.

### Qu'est-ce que MCP ?

Le Model Context Protocol est un standard ouvert pour connecter des applications d'IA à des outils et des sources de données de façon cohérente.
