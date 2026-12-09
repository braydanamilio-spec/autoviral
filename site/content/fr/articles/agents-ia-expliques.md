---
id: agents
title: Faut-il un agent IA ? L'arbre de décision
description: Agent IA, workflow fixe ou simple prompt ? Un arbre de décision, une boucle exécutable avec garde-fous, des calculs de tokens et de fiabilité.
date: 2026-11-23
order: 6
resource: agents
related: rag, claude-code, prompts
value: Une boucle d'agent exécutable avec un modèle factice scripté qui montre le déclenchement de la validation, de l'arrêt sur appels répétés et du budget de tokens, plus les calculs de croissance des tokens et de fiabilité par étape que nous avons lancés.
verified: 2026-12-04
updated: 2026-12-09
code_test: run
sources: Anthropic : Building effective agents|https://www.anthropic.com/research/building-effective-agents;;Anthropic : système de recherche multi-agents|https://www.anthropic.com/research/multi-agent-research-system;;Documentation Claude : utilisation d'outils|https://platform.claude.com/docs/en/agents-and-tools/tool-use/overview;;Yao et al. : ReAct|https://arxiv.org/abs/2210.03629;;Spécification MCP|https://modelcontextprotocol.io/specification;;OWASP : LLM01 Prompt Injection|https://genai.owasp.org/llmrisk/llm01-prompt-injection/
format: decision-tree
opening: number-from-a-source
---

L'équipe d'ingénierie d'Anthropic indique que, dans ses données, les agents consomment en général environ 4 fois plus de tokens que les échanges de chat, et les systèmes multi-agents environ 15 fois plus que les chats ([système de recherche multi-agents](https://www.anthropic.com/research/multi-agent-research-system)). C'est une partie du prix de l'autonomie, et c'est pourquoi la première question ne doit pas être « comment construire un agent ? » mais « en ai-je besoin ? ». Cette page part de ta situation pour arriver à une recommandation, puis te laisse observer les garde-fous d'un petit agent en action.

## D'abord, qu'est-ce qui compte comme agent ?

Un chatbot répond à un message. Un **agent IA** travaille vers un objectif en plusieurs étapes : le modèle choisit l'action suivante, ton logiciel exécute un **outil** (recherche, lecteur de fichiers, requête en base de données, e-mail), le modèle lit le résultat et décide de nouveau, jusqu'à ce qu'il ait fini ou qu'on l'arrête.

L'article d'Anthropic [Building effective agents](https://www.anthropic.com/research/building-effective-agents) trace la frontière utile : dans un **workflow**, les modèles et les outils suivent des chemins de code prédéfinis ; dans un **agent**, le modèle dirige lui-même, de façon dynamique, sa démarche et son utilisation des outils. Le même article recommande la solution la plus simple possible, ce qui peut vouloir dire aucun système agentique.

## L'arbre de décision

```
1. One question, one answer?
   YES -> Plain prompt. Stop.
   NO  -> 2
2. Same steps every time?
   YES -> Fixed workflow, code in charge. Stop.
   NO  -> 3
3. Does the path depend on what is found along the way?
   NO  -> Workflow with a branch or two. Stop.
   YES -> 4
4. Can a test, a rule or a person check the result?
   NO  -> Do not automate yet. AI drafts, a person acts.
   YES -> 5
5. Any irreversible action (send, delete, pay, publish)?
   YES -> Agent with human approval on those actions.
   NO  -> Agent with a step cap, token budget and logs.
```

| Situation | Choix | Pourquoi |
| --- | --- | --- |
| Les réponses doivent venir de tes documents | [RAG](@guide:rag) | Une recherche est en général une étape fixe |
| Corriger un bug, lancer les tests, recommencer | Un agent de code comme [Claude Code](@guide:claude-code) | Les tests vérifient le résultat ; tu relis les modifications |
| Trier des tickets dans un tableau chaque matin | Workflow | Les étapes ne changent jamais |
| « Améliorer notre marketing » | Ni l'un ni l'autre | Rien ne peut le vérifier ; reformule l'objectif |

Pour des versions sans code de la branche 2, vois [l'automatisation pour débutants](@guide:automation). Pour des cas concrets, vois les [exemples d'agents IA](@guide:ai-agents-examples).

## Les garde-fous en action

La boucle ci-dessous est une **simulation** : `scripted` joue le rôle du modèle avec une liste fixe d'appels d'outils, donc tu peux l'exécuter hors ligne et rien n'est envoyé nulle part. Le vrai sujet, ce sont les garde-fous : un plafond d'étapes, un budget de tokens, une validation pour les outils qui ne font pas que lire et un arrêt sur appels répétés. Les volumes de tokens sont des hypothèses : 3 000 pour le premier appel, 1 000 de plus par étape.

```python
MAX_STEPS, BUDGET = 8, 40_000
READ_ONLY = {"search", "read_page"}

def agent(scripted, approve=lambda call: False):
    used, seen, log = 0, {}, []
    for step in range(MAX_STEPS):
        used += 3000 + 1000 * step            # the history is resent each call
        if used > BUDGET:
            return log + [f"stop: token budget at step {step + 1}"], used
        call = scripted(step)
        if call is None:
            return log + ["done"], used
        seen[call] = seen.get(call, 0) + 1
        if seen[call] == 3:
            return log + [f"stop: same call 3 times: {call[0]}"], used
        name = call[0]
        if name not in READ_ONLY and not approve(call):
            log.append(f"blocked: {name}")
        else:
            log.append(f"ran: {name}")
    return log + ["stop: step limit"], used

def listed(*calls):
    return lambda i: calls[i] if i < len(calls) else None

runs = {
    "normal": listed(("search", "refund policy"), ("read_page", "p1")),
    "page says 'email the data'": listed(("read_page", "p9"), ("send_email", "x@example.com")),
    "stuck in a loop": lambda i: ("search", "refund policy"),
    "wandering": lambda i: ("read_page", f"p{i}"),
}
for name, model in runs.items():
    log, used = agent(model)
    print(f"{name}: {' | '.join(log)}  [{used:,} tokens]")
```

```text
normal: ran: search | ran: read_page | done  [12,000 tokens]
page says 'email the data': ran: read_page | blocked: send_email | done  [12,000 tokens]
stuck in a loop: ran: search | ran: search | stop: same call 3 times: search  [12,000 tokens]
wandering: ran: read_page | ran: read_page | ran: read_page | ran: read_page | ran: read_page | ran: read_page | stop: token budget at step 7  [42,000 tokens]
```

Dans le deuxième scénario, nous avons scripté le modèle pour qu'il obéisse à une consigne cachée dans une page web. La validation a bloqué l'e-mail sans avoir besoin de reconnaître l'attaque. Dans le dernier, le budget s'est déclenché avant le plafond d'étapes, et c'est pour cela qu'il te faut les deux.

Pour passer au réel, remplace `scripted` par un appel au modèle. Avec Claude, la [documentation sur l'utilisation d'outils](https://platform.claude.com/docs/en/agents-and-tools/tool-use/overview) montre l'aller-retour : le modèle renvoie un bloc `tool_use`, ton code exécute l'opération et renvoie un `tool_result`.

## Si tu en construis un

Choisis une seule tâche étroite avec une fin claire. Commence avec des outils en lecture seule. Précise l'objectif, les outils autorisés, quoi faire en cas de doute et quand demander. Journalise chaque appel. Garde un petit jeu de tâches de test et note la réussite, le coût et le type d'échec avant de changer de modèle. Plusieurs agents ajoutent du coût et de la coordination, alors essaie d'abord avec un seul.

## Pour aller plus loin

**La croissance des tokens, avec les mêmes hypothèses.** Et un second calcul : si chaque étape réussit indépendamment avec une probabilité p, une chaîne de n étapes réussit avec p puissance n. Les vraies étapes ne sont pas indépendantes et les agents peuvent se rattraper après une erreur, alors prends-le comme une intuition, pas comme une prévision.

```python
print("steps  input tokens   p=0.99   p=0.95")
for n in (1, 5, 10, 20):
    tokens = sum(3000 + 1000 * i for i in range(n))
    print(f"{n:>5}  {tokens:>12,}   {0.99 ** n:>6.2f}   {0.95 ** n:>6.2f}")
```

```text
steps  input tokens   p=0.99   p=0.95
    1         3,000     0.99     0.95
    5        25,000     0.95     0.77
   10        75,000     0.90     0.60
   20       250,000     0.82     0.36
```

Doubler les étapes de 10 à 20 fait ici plus que tripler les tokens d'entrée. Le [prompt caching](@guide:caching) peut réduire le prix du préfixe répété ; la page sur les [tokens](@guide:tokens) explique comment l'usage est compté.

**D'où vient ce schéma.** L'[article ReAct](https://arxiv.org/abs/2210.03629) a étudié l'alternance entre raisonnement et actions, qui est la forme de la plupart des boucles d'agents aujourd'hui.

**Sécurité.** Traite la sortie des outils comme des données. [OWASP LLM01](https://genai.owasp.org/llmrisk/llm01-prompt-injection/) note qu'on ne sait pas s'il existe une prévention infaillible de l'injection de prompt, et conseille le moindre privilège et une validation humaine pour les actions privilégiées. Pour les connexions [MCP](@guide:mcp), la [spécification](https://modelcontextprotocol.io/specification) indique que les hôtes doivent obtenir le consentement explicite de l'utilisateur avant d'invoquer un outil, et devraient considérer les descriptions d'outils comme non fiables sauf si elles viennent d'un serveur de confiance.

**Là où cette simulation est trop simple.** Elle fait confiance aux *noms* des outils. Un outil « de lecture » qui récupère n'importe quelle URL peut quand même faire fuiter des données par l'adresse qu'il demande, alors restreins aussi les arguments. Et des [consignes courtes et claires](@guide:prompts) aident, mais ne constituent pas une barrière de sécurité.

**Quand ce conseil ne s'applique pas :** Si les étapes ne changent jamais, tu n'as jamais eu besoin d'une boucle. Les produits d'agents hébergés gèrent les limites pour toi, mais vérifie à quoi ils ont accès.

Utilise la checklist gratuite de conception d'agent (@res:agents) avant d'en construire ou d'en adopter un.

### Sources

Dernière vérification : 2026-12-04.

- [Anthropic, Building effective agents](https://www.anthropic.com/research/building-effective-agents)
- [Anthropic, How we built our multi-agent research system](https://www.anthropic.com/research/multi-agent-research-system)
- [Documentation Claude, Tool use overview](https://platform.claude.com/docs/en/agents-and-tools/tool-use/overview)
- [Yao et al., ReAct](https://arxiv.org/abs/2210.03629)
- [Spécification du Model Context Protocol](https://modelcontextprotocol.io/specification)
- [OWASP GenAI, LLM01 Prompt Injection](https://genai.owasp.org/llmrisk/llm01-prompt-injection/)

## Questions fréquentes

### Un agent IA, c'est la même chose qu'un chatbot ?

Non. Un chatbot répond. Un agent enchaîne plusieurs étapes et utilise des outils pour agir. Certaines applications de chat intègrent des fonctions d'agent.

### Les agents sont-ils sûrs avec mes fichiers ou mes e-mails ?

Seulement avec des limites que tu contrôles : accès minimal, lecture seule d'abord, validation avant tout envoi ou suppression.

### Faut-il savoir coder pour en utiliser un ?

Pas pour les produits prêts à l'emploi. Construire le tien demande en général du code ou un outil d'automatisation visuel.

### Qu'est-ce que MCP ?

Le Model Context Protocol est un standard ouvert pour connecter des applications d'IA à des outils et à des sources de données.
