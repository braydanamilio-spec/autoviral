---
id: function-calling
title: Function calling (appel d'outils) expliqué avec Python
description: Le modèle n'exécute pas ta fonction : il la demande, ton code l'exécute et renvoie le résultat. Une boucle d'outils en Python avec garde-fous.
order: 208
category: agents-tools
tags: function calling|appel d'outils|agent IA
tagkeys: function-calling|tool-use|ai-agent
flow: Décrire les outils>Le modèle demande un appel>Contrôler la demande>Exécuter ton code>Renvoyer le résultat
glance: Qui exécute le code=ton application|Lien entre appel et résultat=un identifiant d'appel|Indispensable=des contrôles et une limite de tours
anchors: c'est quoi le function calling|appel d'outils par un LLM|comment fonctionne le function calling|IA qui appelle une fonction
sources: Claude : présentation de l'appel d'outils|https://platform.claude.com/docs/en/agents-and-tools/tool-use/overview;;Claude : définir des outils|https://platform.claude.com/docs/en/agents-and-tools/tool-use/define-tools;;Claude : traiter les appels d'outils|https://platform.claude.com/docs/en/agents-and-tools/tool-use/handle-tool-calls;;OpenAI : function calling|https://developers.openai.com/api/docs/guides/function-calling;;Gemini API : function calling|https://aistudio.google.com/docs/function-calling
related: agents, structured-output, mcp-config-errors, mcp, prompt-injection
level: Intermédiaire
value: Une boucle d'outils testée hors ligne qui gère les appels parallèles, les outils inconnus, les recherches en échec et les écritures refusées, avec une correspondance des noms de champs dans trois API.
format: explainer-deep
opening: definition-contrast
date: 2027-01-26
publish_at: 2027-01-26T10:00
verified: 2026-12-05
code_test: run
approved: 2026-12-05 owner standing rule 2026-12-04: web articles publish when QA passes; translation reviewed by a separate AI agent (owner decision 2026-12-05 relayed by coordinating session: no native review)
---

Le function calling, aussi appelé appel d'outils, permet à un modèle de langage de **demander** à ton programme d'exécuter une fonction. Il ne permet pas au modèle de l'exécuter. Tu décris les fonctions, le modèle répond avec un nom et des arguments, ton code décide d'exécuter ou non, et tu renvoies le résultat pour que le modèle termine sa réponse.

Cette différence compte. Le modèle propose ; ton application agit, et ton application est responsable de ce qui se passe.

## L'aller-retour en mots simples

Imagine qu'un client demande à un bot de support où se trouve la commande A100. Le modèle n'a jamais vu ta base de données. L'échange se déroule ainsi :

1. Ton application envoie la question avec la description d'un outil `get_order`.
2. Le modèle répond en substance « appelle `get_order` avec `order_id` A100 ».
3. Ton code recherche la commande.
4. Ton application envoie une nouvelle requête contenant les messages précédents et le résultat.
5. Le modèle rédige la réponse ou demande un autre outil.

Les étapes 2 à 4 peuvent se répéter. Une boucle qui continue jusqu'à ce que le modèle cesse de demander est le cœur de la plupart des [agents IA](@guide:agents).

C'est différent de la [sortie JSON structurée](@guide:structured-output). La sortie structurée façonne la **réponse** que tu reçois. Le function calling est une **demande d'action** au milieu d'une conversation.

## Ce que contient la définition d'un outil

Une définition a trois parties : un nom, une description et un schéma des paramètres. Dans l'API Claude, ce sont `name`, `description` et `input_schema`, et la [documentation](https://platform.claude.com/docs/en/agents-and-tools/tool-use/define-tools) indique que des descriptions détaillées sont de loin le facteur le plus important pour la performance des outils.

Une description faible dit « Récupère une commande. » Une description utile dit ce que l'outil renvoie, quand l'utiliser, quand ne pas le faire et à quoi ressemble chaque argument. Par exemple :

```text
get_order: recherche une commande par son identifiant (une lettre suivie de chiffres).
Renvoie le statut et la ville de destination. À utiliser quand l'utilisateur
demande une commande précise. Ne cherche pas par nom de client et ne modifie rien.
```

Mets les règles de comportement de tout l'assistant dans le prompt système, et les règles propres à une fonction dans la description de cette fonction.

## La même idée, trois jeux de noms

Ces noms ont été lus sur les pages officielles le 2026-12-05. Vérifie la page avant de les copier.

| | [API Claude](https://platform.claude.com/docs/en/agents-and-tools/tool-use/handle-tool-calls) | [OpenAI Responses](https://developers.openai.com/api/docs/guides/function-calling) | [API Gemini](https://aistudio.google.com/docs/function-calling) |
| --- | --- | --- | --- |
| Le modèle demande | bloc `tool_use` | élément `function_call` | étape `function_call` |
| Arguments | objet `input` | `arguments`, une chaîne JSON à analyser | `arguments` |
| Identifiant d'appel | `id` | `call_id` | `id` |
| Tu réponds | `tool_result` avec `tool_use_id` | `function_call_output` avec `call_id` | `function_result` avec `call_id` |

Sur l'API Claude, une réponse qui veut un outil côté client a `stop_reason: "tool_use"`. Les résultats vont dans un message `user` placé immédiatement après le message de l'assistant, avec un résultat pour chaque appel, et les blocs de résultat placés avant tout texte.

Claude propose aussi des **outils serveur**, comme la recherche web, qui s'exécutent du côté d'Anthropic. Cet article porte sur les outils qui s'exécutent dans ton code.

## Une boucle d'outils que tu peux exécuter

Le script n'utilise que la bibliothèque standard de Python, sans clé et sans réseau. Un remplaçant scénarisé joue le modèle et utilise des blocs au format Claude. Il demande deux recherches à la fois, puis une annulation, puis un outil qui n'existe pas.

```python
import json

ORDERS = {"A100": {"status": "shipped", "city": "Da Nang"}}
sent = []

def get_order(order_id):
    if order_id not in ORDERS:
        raise LookupError("no order with id " + order_id)
    return ORDERS[order_id]

def cancel_order(order_id):
    sent.append(order_id)
    return {"cancelled": order_id}

# name: (function, required string arguments, changes data?)
TOOLS = {
    "get_order": (get_order, ("order_id",), False),
    "cancel_order": (cancel_order, ("order_id",), True),
}

def run_tool(call, approve):
    def result(content, error=False):
        return {"type": "tool_result", "tool_use_id": call["id"],
                "content": content, "is_error": error}
    if call["name"] not in TOOLS:
        return result("unknown tool: " + call["name"], True)
    function, required, writes = TOOLS[call["name"]]
    args = call["input"]
    if (not isinstance(args, dict) or set(args) != set(required)
            or not all(isinstance(args[k], str) for k in required)):
        return result("expected string arguments: " + ", ".join(required), True)
    if writes and not approve(call["name"], args):
        return result("the user did not approve this action", True)
    try:
        return result(json.dumps(function(**args)))
    except LookupError as error:
        return result(str(error), True)

def agent(model, question, approve, max_turns=5):
    messages = [{"role": "user", "content": question}]
    for _ in range(max_turns):
        reply = model(messages)
        messages.append({"role": "assistant", "content": reply["content"]})
        if reply["stop_reason"] != "tool_use":
            return reply["content"][0]["text"], messages
        results = [run_tool(block, approve)
                   for block in reply["content"] if block["type"] == "tool_use"]
        messages.append({"role": "user", "content": results})
    raise RuntimeError("too many tool turns")

def use(call_id, name, **args):
    return {"type": "tool_use", "id": call_id, "name": name, "input": args}

# A scripted stand-in for the model, so the run is offline and repeatable.
script = iter([
    {"stop_reason": "tool_use", "content": [use("t1", "get_order", order_id="A100"),
                                            use("t2", "get_order", order_id="Z999")]},
    {"stop_reason": "tool_use", "content": [use("t3", "cancel_order", order_id="A100")]},
    {"stop_reason": "tool_use", "content": [use("t4", "delete_everything")]},
    {"stop_reason": "end_turn", "content": [
        {"type": "text", "text": "A100 has shipped. I did not cancel it."}]},
])

answer, history = agent(lambda messages: next(script), "Where is A100? And Z999?",
                        approve=lambda name, args: False)
for message in history:
    if message["role"] == "user" and isinstance(message["content"], list):
        for item in message["content"]:
            print(item["tool_use_id"], "error" if item["is_error"] else "ok", item["content"])
print(answer)
assert sent == []
```

Enregistre-le sous `tool_loop.py` et lance `python3 tool_loop.py`. Notre exécution du 2026-12-05 a affiché :

```text
t1 ok {"status": "shipped", "city": "Da Nang"}
t2 error no order with id Z999
t3 error the user did not approve this action
t4 error unknown tool: delete_everything
A100 has shipped. I did not cancel it.
```

Lis la sortie ligne par ligne :

- `t1` a fonctionné, donc les données repartent comme un résultat normal.
- `t2` a échoué. La boucle ne plante pas ; elle renvoie la raison avec `is_error`, pour qu'un modèle puisse se corriger ou prévenir l'utilisateur.
- `t3` modifierait des données, et la fonction `approve` a dit non. Rien n'a été annulé, ce que vérifie l'`assert` final.
- `t4` n'est pas dans la liste. Seuls les noms que tu as enregistrés peuvent s'exécuter.

Cela teste la boucle et ses protections, pas le jugement d'un modèle. Pour utiliser une vraie API, remplace la `lambda` par une fonction qui envoie `messages` et tes définitions d'outils, et renvoie le `content` et le `stop_reason` de la réponse. L'exemple lit le premier bloc comme texte final et ne gère que `LookupError` ; un vrai code devrait chercher les blocs de texte, gérer d'autres raisons d'arrêt et attraper les erreurs que tes fonctions peuvent réellement lever.

## Les règles avant de le laisser toucher à du réel

Le schéma dit au modèle quoi envoyer. Ton code doit quand même le vérifier.

- **Liste blanche des noms.** Cherche la fonction dans un dictionnaire. Ne passe jamais une chaîne choisie par le modèle à `eval`, à `getattr` sur un module ou à un shell.
- **Valide les arguments.** Contrôle les types, les plages et la propriété. Un identifiant de commande bien formé peut appartenir à un autre client.
- **Prends l'identité dans la session, pas chez le modèle.** L'identifiant utilisateur doit venir de ton système de connexion, jamais d'un argument d'outil.
- **Verrouille les écritures.** Supprimer, payer et envoyer exigent une confirmation humaine ou une règle ferme dans le code.
- **Plafonne les tours.** L'exemple s'arrête après cinq. Sans plafond, une boucle confuse continue de dépenser.
- **Garde les résultats petits.** Renvoie les champs dont le modèle a besoin, pas toute la ligne de la base.

Les résultats d'outils transportent souvent du texte venu de l'extérieur, comme des e-mails ou des pages web. Anthropic recommande de traiter ce contenu comme non fiable, car il peut contenir des instructions destinées au modèle. Lis le guide sur la [défense contre l'injection de prompt](@guide:prompt-injection) avant de relier un outil qui lit le texte d'autrui à un outil capable d'agir.

Pour une version imprimable des questions de conception, consulte la [checklist de conception d'agents](@res:agents).

## Quand tu ne devrais pas l'utiliser

Si ton programme sait déjà quelle fonction appeler, appelle-la. Une étape fixe comme « récupère la commande, puis résume-la » n'a pas besoin d'une décision du modèle : fais la recherche toi-même et mets le résultat dans le prompt. C'est moins cher à tester et il y a moins de façons d'échouer.

L'appel d'outils se justifie quand le choix dépend de ce que la personne a écrit. Si tu veux partager les mêmes outils entre plusieurs applications d'IA, regarde [MCP](@guide:mcp), un protocole pour les exposer.

## Pour aller plus loin

**Les définitions coûtent des tokens.** Les noms, descriptions et schémas sont envoyés en entrée, tout comme les blocs d'appel et de résultat. Vois [ce que sont les tokens](@guide:tokens) et utilise l'[estimateur de coût d'agent](/fr/apps/agent-cost-estimator/) pour voir comment grossit une boucle qui renvoie l'historique.

**Trop d'outils nuisent à la sélection.** OpenAI suggère, à titre indicatif, de garder moins de 20 fonctions disponibles au début d'un tour. La page de Gemini indique que la précision de sélection baisse quand les candidats se multiplient. Fusionne les quasi-doublons et ne charge les outils rares qu'au besoin.

**Schémas stricts.** Claude et OpenAI proposent tous deux `strict: true`. Chez OpenAI, le mode strict exige `additionalProperties: false` sur chaque objet et toutes les propriétés listées dans `required` ; une valeur facultative s'exprime en autorisant `null`. Le mode strict contraint la forme, pas le bon sens des valeurs. Si les arguments arrivent sous forme de chaîne cassée pendant que tu débogues à la main, le [réparateur de JSON](/fr/apps/llm-json-fixer/) peut t'aider à comprendre pourquoi.

**Contrôler le choix.** Chaque API a un réglage `tool_choice` : automatique, forcé ou aucun, avec des orthographes différentes. Anthropic documente que certains modèles refusent l'appel forcé, alors vérifie avant d'en dépendre.

**Appels parallèles.** Une seule réponse peut contenir plusieurs appels. Traite-les tous. Exécute les lectures ensemble si tu veux, mais réfléchis à l'ordre avant de lancer des écritures en parallèle.

**Nouvelles tentatives.** L'API du modèle peut refuser une requête au milieu d'une boucle. Réessaie la requête à l'API, pas les outils déjà exécutés, et vois [comment gérer les limites 429](@guide:rate-limit-429). Pour les outils d'écriture, note les identifiants d'appel déjà exécutés afin qu'un redémarrage ne les répète pas.

**Mesure.** Garde une liste de questions avec l'outil et les arguments attendus, y compris des questions où aucun outil ne doit être appelé. Relance-la après tout changement de description ou de modèle, comme dans l'[évaluation de LLM pour débutants](@guide:llm-eval).

## Questions fréquentes

### Le modèle exécute-t-il mon code ?

Pas pour les outils que tu définis. Il renvoie une demande et ton application l'exécute. Les outils serveur fournis par un éditeur sont l'exception : ils tournent sur son infrastructure.

### Le function calling est-il la même chose qu'un agent ?

Non. Un appel et une réponse, c'est du function calling. Un agent répète en général la boucle, en choisissant l'étape suivante d'après les résultats précédents jusqu'à atteindre un but ou une limite.

### Que renvoyer quand un outil échoue ?

Renvoie une erreur courte et précise, par exemple l'identifiant introuvable. Sur l'API Claude, mets `is_error` à true. N'inclus ni trace de pile ni secrets.

### Pourquoi l'API rejette-t-elle mon résultat d'outil ?

Sur l'API Claude, les causes fréquentes sont un résultat manquant pour l'un des appels, un autre message intercalé entre l'appel et le résultat ou du texte placé avant les blocs de résultat.

### Le modèle peut-il inventer des valeurs d'arguments ?

Oui. Anthropic signale que lorsqu'une valeur obligatoire manque dans la demande, un modèle peut la déduire. Valide, et demande à l'utilisateur quand c'est important.
