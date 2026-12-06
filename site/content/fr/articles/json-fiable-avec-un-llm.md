---
id: structured-output
title: Comment obtenir un JSON fiable d'un LLM
description: Utilise la sortie structurée avec un schéma, puis valide en code. Un validateur Python exécutable avec relances et les échecs à gérer.
order: 204
category: prompting
tags: sortie structurée|JSON|prompts
tagkeys: structured-output|json|prompting
flow: Définir un schéma>Utiliser la sortie structurée>Vérifier la raison d'arrêt>Valider en code>Relancer avec l'erreur
glance: Meilleure option=schéma imposé par l'API|Toujours nécessaire=des contrôles dans ton code|À surveiller=refus et coupures
anchors: sortie structurée d'un LLM|obtenir du JSON d'un LLM|JSON schema LLM|faire renvoyer du JSON par une IA
sources: Claude : sorties structurées|https://platform.claude.com/docs/en/build-with-claude/structured-outputs;;OpenAI : sorties structurées|https://developers.openai.com/api/docs/guides/structured-outputs;;API Gemini : sortie structurée|https://aistudio.google.com/docs/structured-output;;Python : module json|https://docs.python.org/3/library/json.html
related: prompts, system-prompts, system-vs-user-prompt, ai-regex, agents, prompt-injection
level: Intermédiaire
value: Un validateur en bibliothèque standard et une boucle de relance, testés, qui rejettent des entrées que Python accepte par défaut, plus un tableau symptôme et solution.
format: troubleshooting
opening: answer-first
date: 2027-01-11
publish_at: 2027-01-11T10:00
verified: 2026-12-05
code_test: run
approved: 2026-12-05 owner standing rule 2026-12-04: web articles publish when QA passes; translation reviewed by a separate AI agent (owner decision 2026-12-05 relayed by coordinating session: no native review)
---

Pour obtenir un JSON fiable d'un LLM, fais trois choses. D'abord, utilise la fonction de **sortie structurée** de ton fournisseur avec un JSON Schema, et pas seulement la phrase « réponds en JSON ». Ensuite, vérifie pourquoi la réponse s'est arrêtée. Enfin, **valide le résultat dans ton propre code** et relance un nombre limité de fois en renvoyant l'erreur exacte. Un schéma fixe la forme de la réponse. Il ne prouve pas que les valeurs sont justes.

## Pourquoi « renvoie du JSON, s'il te plaît » casse

Un prompt est une demande, pas une contrainte. La réponse peut sembler correcte dans une fenêtre de discussion et quand même faire planter ton analyseur. Symptômes et solutions typiques :

| Symptôme | Cause probable | Solution |
| --- | --- | --- |
| Du texte avant le JSON | Le modèle fait la conversation | Sortie structurée ; sinon rejeter et relancer |
| JSON enveloppé dans un bloc de code | Habitude de mise en forme du chat | Retirer un seul bloc extérieur, rien de plus |
| S'arrête au milieu | Limite de tokens de sortie | Vérifier la raison d'arrêt, relever la limite |
| Un nombre arrive en chaîne | Le type n'a jamais été précisé | Mettre les types dans le schéma et les contrôler |
| Catégorie inventée | Champ ouvert | Utiliser `enum` |
| Forme valide, valeur fausse | Le modèle a deviné | Contrôles métier, relecture humaine |

Les premières lignes sont des problèmes de format. La dernière est un problème d'[hallucination](@guide:hallucination), et aucun analyseur ne peut le résoudre.

## Trois niveaux de contrôle

**Niveau 1 : le prompt seul.** Décris les champs, donne un exemple et demande de ne renvoyer que l'objet. Cela marche partout, y compris dans une application de discussion, mais ne garantit rien. [Écrire des prompts plus clairs](@guide:prompts) aide, et le [générateur de prompts](/fr/apps/prompt-builder/) permet de rédiger l'instruction.

**Niveau 2 : le mode JSON.** Certaines API proposent un mode qui produit du JSON valide sans imposer ton schéma. Le [guide d'OpenAI](https://developers.openai.com/api/docs/guides/structured-outputs) trace cette frontière : le mode JSON et Structured Outputs donnent tous deux du JSON valide, mais seul le second suit ton schéma, et il recommande Structured Outputs dès que possible.

**Niveau 3 : la sortie contrainte par un schéma.** Tu envoies un JSON Schema avec la requête. C'est le choix à faire par défaut.

## Comment chaque fournisseur l'appelle

Les noms ci-dessous ont été relevés sur des pages officielles le 2026-12-05. Ils changent : ouvre la page avant de copier.

| Fournisseur | Où va le schéma | Bon à savoir |
| --- | --- | --- |
| [API Claude](https://platform.claude.com/docs/en/build-with-claude/structured-outputs) | `output_config.format`, type `json_schema` | Les objets exigent `additionalProperties: false` ; les limites numériques et de longueur de chaîne ne sont pas prises en charge dans le schéma brut |
| [OpenAI](https://developers.openai.com/api/docs/guides/structured-outputs) | `text.format`, type `json_schema`, `strict: true` | Les refus et les réponses incomplètes doivent être traités à part |
| [API Gemini](https://aistudio.google.com/docs/structured-output) | `response_format` avec `mime_type: application/json` et `schema` | Seulement un sous-ensemble de JSON Schema ; certains mots-clés ne sont pas appliqués |

Chacun prend en charge un **sous-ensemble** de JSON Schema, et ces sous-ensembles diffèrent. Pour l'API Claude, les utilitaires du SDK peuvent retirer de l'envoi les contraintes non prises en charge tout en validant les originales ; avec un schéma brut, une fonction non prise en charge renvoie une erreur 400.

Si le modèle doit appeler ta fonction plutôt que te répondre, passe par l'appel d'outils. C'est le cas habituel avec les [agents IA](@guide:agents) et les montages [MCP](@guide:mcp).

## Concevoir un schéma que le modèle peut remplir

- Nomme les champs d'après leur sens : `delivery_date`, pas `d1`.
- Utilise `enum` pour les choix fermés. Ajoute une valeur `other` ou `unknown` pour que le modèle ne soit pas forcé de mentir.
- Autorise `null` pour une information qui peut être absente de l'entrée.
- Garde une imbrication faible. La page de Gemini avertit que les schémas très grands ou très imbriqués peuvent être rejetés.
- Ajoute un texte `description` là où un champ est ambigu.

Mets les règles de la tâche dans ton prompt système et la forme dans le schéma. Ne maintiens pas deux descriptions différentes des mêmes champs.

## Valider et relancer (exécutable)

Ce script ne demande que Python 3.9 ou une version ultérieure. Il n'utilise ni réseau ni clé. Un faux modèle renvoie trois réponses fixes : une avec du bavardage, une avec un mauvais type, une entourée d'un bloc de code mais correcte.

```python
import json

SCHEMA = {"name": str, "priority": ("low", "medium", "high"), "quantity": int, "price": float}

def no_duplicates(pairs):
    keys = [k for k, _ in pairs]
    if len(keys) != len(set(keys)):
        raise ValueError("duplicate key")
    return dict(pairs)

def no_constants(name):
    raise ValueError("not valid JSON: " + name)

def parse(text):
    text = text.strip()
    fence = "`" * 3
    if text.startswith(fence) and text.endswith(fence):
        text = text[3:-3].removeprefix("json").strip()
    try:
        data = json.loads(text, object_pairs_hook=no_duplicates, parse_constant=no_constants)
    except RecursionError:
        raise ValueError("nested too deeply")
    if not isinstance(data, dict):
        raise ValueError("top level must be an object")
    if set(data) != set(SCHEMA):
        raise ValueError("missing or extra keys: " + ", ".join(sorted(set(data) ^ set(SCHEMA))))
    if not isinstance(data["name"], str) or not data["name"].strip():
        raise ValueError("name must be a non-empty string")
    if data["priority"] not in SCHEMA["priority"]:
        raise ValueError("priority must be low, medium or high")
    if type(data["quantity"]) is not int or data["quantity"] < 1:
        raise ValueError("quantity must be an integer >= 1")
    price = data["price"]
    if type(price) not in (int, float) or not 0 <= price <= 1e9:
        raise ValueError("price must be a number from 0 to 1e9")
    return data

def get_json(ask, prompt, max_tries=3):
    message = prompt
    for attempt in range(1, max_tries + 1):
        reply, stop = ask(message)
        if stop == "refusal":
            raise RuntimeError("model refused")
        try:
            if stop == "max_tokens":
                raise ValueError("reply was cut off")
            return parse(reply), attempt
        except ValueError as error:
            print(f"attempt {attempt} rejected: {error}")
            message = f"{prompt}\nYour last reply was rejected: {error}. Return only the JSON object."
    raise RuntimeError("no valid JSON after retries")

# A fake model with fixed replies, so the run is repeatable and offline.
good = '{"name": "keyboard", "priority": "high", "quantity": 2, "price": 19.5}'
fence = "`" * 3
replies = iter([
    ("Sure! Here is your JSON: " + good, "end_turn"),
    (good.replace("2,", '"2",'), "end_turn"),
    (fence + "json\n" + good + "\n" + fence, "end_turn"),
])
data, attempts = get_json(lambda message: next(replies), "Extract the order as JSON.")
print("accepted on attempt", attempts, data)

assert attempts == 3 and data["quantity"] == 2
bad = [
    good[:-10],
    good.replace("19.5", "NaN"),
    good.replace("19.5", "1e999"),
    good.replace("19.5", "1" + "0" * 400),
    "[" * 100000,
    good.replace('"quantity": 2', '"quantity": true'),
    good.replace('"name"', '"price": 1, "name"'),
    good.replace("high", "urgent"),
    "[" + good + "]",
]
for text in bad:
    try:
        parse(text)
    except ValueError:
        continue
    raise AssertionError("should have been rejected: " + text)
print("all", len(bad), "bad inputs rejected")
```

Enregistre-le sous `check_json.py` et lance `python3 check_json.py`. Voici la sortie de notre exécution du 2026-12-05 :

```text
attempt 1 rejected: Expecting value: line 1 column 1 (char 0)
attempt 2 rejected: quantity must be an integer >= 1
accepted on attempt 3 {'name': 'keyboard', 'priority': 'high', 'quantity': 2, 'price': 19.5}
all 9 bad inputs rejected
```

Cela teste le validateur et la boucle, pas un modèle. Pour un usage réel, remplace la lambda par une fonction qui appelle ton fournisseur et renvoie `(text, stop_reason)`. Les chaînes de raison `refusal` et `max_tokens` sont celles de Claude ; fais correspondre les valeurs des autres fournisseurs à celles-ci.

Sur une réponse coupée, relancer avec la même limite échouera probablement encore. Relève la limite de sortie dans ta fonction `ask`. Vois [ce que sont les tokens](@guide:tokens) pour comprendre comment les limites sont comptées.

## Les pièges qui survivent à un schéma

**Refus et troncature :** la [page d'Anthropic](https://platform.claude.com/docs/en/build-with-claude/structured-outputs) indique qu'un refus renvoie le statut 200 avec `stop_reason: "refusal"`, et que le texte peut ne pas respecter le schéma. Un arrêt `max_tokens` peut le laisser incomplet. OpenAI décrit un champ `refusal` et un statut `incomplete`.

**Casse des enum :** la même page Claude indique que la casse des chaînes `enum` et `const` n'est pas garantie. Compare alors sans tenir compte de la casse, puis ramène à ta valeur canonique. L'exemple ci-dessus est strict exprès.

**Python est tolérant :** d'après la [documentation du module json](https://docs.python.org/3/library/json.html), `json.loads` accepte `NaN` et `Infinity`, et ne garde que la dernière valeur d'une clé répétée. Les deux hooks du script rejettent les deux. Un littéral énorme comme `1e999` est quand même lu comme l'infini, et un entier de 400 chiffres est accepté mais trop grand pour être converti en float, d'où la borne supérieure sur `price` (fixe la tienne).

**`True` est un entier en Python :** `isinstance(True, int)` est vrai, c'est pourquoi le script utilise `type(...) is int`.

**Entrée non fiable :** un JSON valide extrait d'un e-mail peut quand même porter les valeurs d'un attaquant. Lis la [défense contre l'injection de prompt](@guide:prompt-injection) avant d'agir automatiquement sur lui.

**Quand ce conseil ne s'applique pas :** si c'est une personne qui lit la réponse, le texte simple vaut généralement mieux. Si la sortie est un long texte, tout mettre dans une seule chaîne JSON ajoute un risque d'échappement pour peu de valeur. Et si une règle ou une expression régulière peut extraire exactement le champ, tu n'as peut-être pas besoin d'un modèle.

## Pour aller plus loin

Le décodage contraint limite les tokens que le modèle peut produire afin que la sortie respecte une grammaire construite à partir de ton schéma. Anthropic documente des conséquences à anticiper : la première utilisation d'un schéma ajoute une latence de compilation, les grammaires compilées sont mises en cache 24 heures après la dernière utilisation, et les schémas complexes peuvent être rejetés avec une erreur 400. Les champs facultatifs et les types union ajoutent de la complexité.

L'ordre peut aussi compter. Sur l'API Claude, les propriétés obligatoires sont émises en premier, puis les facultatives. Ne dépends pas de l'ordre des clés dans ton analyseur.

Le schéma JSON lui-même peut être mis en cache séparément de tes messages : ne place donc aucune donnée personnelle ou secrète dans les noms de propriétés ou les valeurs d'enum.

Enfin, mesure sur tes propres données. Conserve un fichier d'entrées réelles avec les sorties attendues, exécute-le après chaque changement de prompt, de schéma ou de modèle, et compte deux nombres séparément : les réponses qui échouent à la validation et celles qui passent mais sont fausses.

## Questions fréquentes

### La sortie structurée garantit-elle des réponses correctes ?

Non. Elle contraint la forme. La documentation de Gemini conseille aussi de toujours valider les valeurs dans ton application.

### Puis-je obtenir du JSON d'une application de discussion sans API ?

Tu peux le demander avec une liste de champs et un exemple. Considère le résultat comme non vérifié et fais-le passer dans un analyseur avant de l'utiliser.

### Mon code doit-il réparer automatiquement un JSON cassé ?

Avec prudence. Retirer un bloc de code extérieur est peu risqué. Deviner des crochets manquants peut transformer une réponse tronquée en données fausses qui paraissent complètes. Relance plutôt.

### Combien de relances faut-il autoriser ?

Choisis un petit nombre fixe ; l'exemple en utilise trois. Si l'échec persiste, journalise l'entrée et transmets-la à une personne, car le schéma ou le prompt a probablement besoin d'être retravaillé.
