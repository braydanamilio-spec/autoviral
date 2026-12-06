---
id: what-is-api
title: C'est quoi une API ? Guide simple pour utiliser l'IA
description: Une API permet à un programme d'en solliciter un autre. Requêtes, clés, codes de statut et coûts, avec une démo Python hors ligne.
order: 228
category: basics
tags: API|HTTP|outils IA
tagkeys: api|http|ai-tools
flow: Ton programme>Requête avec clé>Le serveur la vérifie>Réponse avec statut>Ton code la lit
glance: API=un contrat entre programmes|Requête=méthode, adresse, en-têtes, corps|Clé=à traiter comme un mot de passe
anchors: c'est quoi une API|API expliquée aux débutants|clé d'API d'IA|comment fonctionne une API
sources: MDN : API (glossaire)|https://developer.mozilla.org/en-US/docs/Glossary/API;;MDN : aperçu de HTTP|https://developer.mozilla.org/en-US/docs/Web/HTTP/Guides/Overview;;MDN : codes de statut HTTP|https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Status;;Aperçu de l'API Claude|https://platform.claude.com/docs/en/api/overview;;Centre d'aide Claude : pourquoi l'API est facturée à part|https://support.claude.com/en/articles/9876003-i-have-a-paid-claude-subscription-pro-max-team-or-enterprise-plans-why-do-i-have-to-pay-separately-to-use-the-claude-api-and-console
related: api-key-safety, tokens, n8n-pricing-api-community, function-calling, automation
level: Débutant
value: Explique l'API à travers les choix d'une personne qui utilise des outils d'IA (chat ou API, clés, facturation), avec une démo hors ligne de requête et réponse couvrant neuf cas d'échec.
format: explainer-deep
opening: question
date: 2027-02-22
publish_at: 2027-02-22T10:00
verified: 2026-12-05
code_test: run
approved: 2026-12-05 owner standing rule 2026-12-04: web articles publish when QA passes; translation reviewed by a separate AI agent (owner decision 2026-12-05 relayed by coordinating session: no native review)
---

Pourquoi un outil te demande-t-il de coller une « clé d'API » alors que tu as déjà un compte de chat qui fonctionne ? Parce que ce sont deux portes différentes. Une **API** (interface de programmation d'application) est la porte réservée aux logiciels : un ensemble de règles qui permet à un programme de demander quelque chose à un autre programme et d'obtenir une réponse prévisible. La fenêtre de chat est la porte réservée aux personnes. La clé indique au service quel compte frappe à la porte des logiciels.

Concrètement, utiliser une API d'IA signifie que ton programme envoie une **requête** sur le web, que le service vérifie la clé, fait le travail et renvoie une **réponse** avec un code de statut et des données. La suite de ce guide démonte cette phrase.

## L'idée, sans le jargon

Le [glossaire de MDN](https://developer.mozilla.org/en-US/docs/Glossary/API) décrit une API comme des fonctionnalités et des règles à l'intérieur d'un programme qui permettent à d'autres logiciels d'interagir avec lui, par opposition à une personne qui utilise l'écran. Il l'appelle aussi un contrat simple.

« Contrat » est le mot utile. Le fournisseur indique ce que tu peux demander, sous quelle forme, et ce que tu reçois. Tu n'as pas besoin de savoir comment le travail est fait à l'intérieur. Tant que les deux parties respectent le contrat, le fournisseur peut modifier ses mécanismes internes et ton programme continue de fonctionner.

Le terme est plus large que les services web. Un navigateur propose des API pour la caméra ou ta position. Quand les outils d'IA disent « API », ils parlent en général d'une **API web** : le contrat s'utilise en envoyant des messages par HTTP, le même protocole que ton navigateur emploie pour charger des pages.

## Application de chat ou API ?

| Question | Application de chat | API |
| --- | --- | --- |
| Qui la pilote | Toi, en tapant | Ton programme, ou un outil qui agit pour toi |
| Ce que tu envoies | Un message | Des données structurées, souvent du JSON |
| Ce qui revient | Du texte à l'écran | Des données que ton code peut lire |
| Ce qui t'identifie | Une connexion à ton compte | Une clé ou un jeton d'accès |
| Utile pour | Réfléchir, rédiger, questions ponctuelles | Répéter la même tâche, relier des systèmes |

Ne suppose pas qu'un abonnement de chat couvre l'usage de l'API. Pour Claude, l'[article d'aide d'Anthropic](https://support.claude.com/en/articles/9876003-i-have-a-paid-claude-subscription-pro-max-team-or-enterprise-plans-why-do-i-have-to-pay-separately-to-use-the-claude-api-and-console) indique que les offres payantes et la Console sont des produits distincts et que l'API est facturée séparément ; il précise aussi que certaines offres incluent des crédits d'API mensuels. Les autres fournisseurs fixent leurs propres conditions : lis la page des tarifs avant de brancher quoi que ce soit.

## Ce que contient une requête

L'[aperçu de HTTP de MDN](https://developer.mozilla.org/en-US/docs/Web/HTTP/Guides/Overview) énumère les parties. En langage courant :

- **Méthode :** le type d'action. `GET` sert en général à lire quelque chose ; `POST` envoie des données à traiter.
- **Adresse (URL) :** quel service et quelle fonction. L'adresse de chaque fonction est souvent appelée un endpoint.
- **En-têtes :** les étiquettes sur l'enveloppe, par exemple qui tu es et le format du contenu.
- **Corps :** le contenu lui-même, par exemple ton texte et les réglages, écrit en JSON.

Un exemple réel de contrat : l'[aperçu de l'API Claude](https://platform.claude.com/docs/en/api/overview) donne l'adresse de base `api.anthropic.com`, indique `POST /v1/messages` pour envoyer des messages et nomme les en-têtes nécessaires à une requête HTTP directe, dont un identifiant d'accès, `anthropic-version` et `content-type`. Les bibliothèques clientes officielles (SDK) en ajoutent la plupart à ta place.

Le JSON est simplement du texte avec des champs nommés, comme `{"text": "hello"}`. Si tu veux que la réponse du modèle elle-même suive une forme fixe, c'est un autre sujet : vois [obtenir un JSON fiable d'un LLM](@guide:structured-output).

## Ce qui revient

Une réponse contient un **code de statut**, des en-têtes et en général un corps. Lis d'abord le code. Ces significations suivent la [référence des codes de statut de MDN](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Status) :

| Code | Signification | Ton premier réflexe |
| --- | --- | --- |
| 200 | La requête a réussi | Lire le corps |
| 400 | Le serveur refuse de traiter une requête mal formée | Vérifier le corps et les champs |
| 401 | Non authentifié | Vérifier que la clé est présente et correcte |
| 403 | Reconnu, mais pas autorisé | Vérifier les permissions du compte |
| 404 | Ressource introuvable | Vérifier l'adresse |
| 429 | Trop de requêtes sur une période | Ralentir ; voir [gérer les erreurs 429](@guide:rate-limit-429) |
| 500 | Le serveur a rencontré un problème imprévu | Attendre, puis réessayer un nombre limité de fois |

Un 200 signifie que l'échange a fonctionné. Il ne signifie pas que la réponse d'une IA est vraie. Vérifie les affirmations importantes, car les modèles peuvent [inventer des choses](@guide:hallucination).

## Essaie hors ligne (exécutable)

Ce script demande Python 3.9 ou plus récent, sans réseau et sans clé réelle. Il construit un véritable objet de requête, mais ne l'envoie jamais. Une fonction nommée `fake_server` joue l'autre côté et « résume » en renvoyant la première phrase. Aucune IA n'intervient : le but est de voir le contrat.

```python
import json
from urllib.parse import urlsplit
from urllib.request import Request

DEMO_KEY = "demo-key-not-real"
MAX_BODY = 10_000

def fake_server(request):
    """Plays the server: reads one request, returns (status, dict). No network."""
    url = urlsplit(request.full_url)
    if url.path != "/v1/summaries":
        return 404, {"error": "no such endpoint"}
    if request.get_method() != "POST":
        return 405, {"error": "use POST"}
    if request.get_header("Authorization") != "Bearer " + DEMO_KEY:
        return 401, {"error": "missing or wrong key"}
    raw = request.data or b""
    if len(raw) > MAX_BODY:
        return 413, {"error": "body too large"}
    try:
        body = json.loads(raw)
    except (ValueError, RecursionError):
        return 400, {"error": "body is not valid JSON"}
    text = body.get("text") if isinstance(body, dict) else None
    if not isinstance(text, str) or not text.strip():
        return 400, {"error": "field 'text' must be a non-empty string"}
    first = text.strip().split(".")[0]
    return 200, {"summary": first, "characters_in": len(text)}

def build(text, key=DEMO_KEY, path="/v1/summaries", method="POST", raw=None):
    data = raw if raw is not None else json.dumps({"text": text}).encode("utf-8")
    headers = {"Authorization": "Bearer " + key, "Content-Type": "application/json"}
    return Request("https://api.example.com" + path, data=data, headers=headers, method=method)

request = build("An API is a contract. The rest is detail.")
print(request.get_method(), request.full_url)
status, reply = fake_server(request)
print(status, reply)
assert status == 200 and reply["summary"] == "An API is a contract"

cases = [
    ("wrong key", build("hi", key="oops"), 401),
    ("wrong path", build("hi", path="/v1/summary"), 404),
    ("wrong method", build("hi", method="GET"), 405),
    ("broken JSON", build("", raw=b'{"text": '), 400),
    ("not an object", build("", raw=b'["hi"]'), 400),
    ("empty text", build("   "), 400),
    ("number as text", build(42), 400),
    ("bad bytes", build("", raw=b"\xff\xfe\x00"), 400),
    ("too large", build("x" * 20_000), 413),
]
for name, bad_request, expected in cases:
    status, reply = fake_server(bad_request)
    assert status == expected, (name, status, reply)
    print(f"{name}: {status} {reply['error']}")
```

Enregistre-le sous `try_api.py` et lance `python3 try_api.py`. Sortie de notre exécution du 2026-12-05 :

```text
POST https://api.example.com/v1/summaries
200 {'summary': 'An API is a contract', 'characters_in': 41}
wrong key: 401 missing or wrong key
wrong path: 404 no such endpoint
wrong method: 405 use POST
broken JSON: 400 body is not valid JSON
not an object: 400 field 'text' must be a non-empty string
empty text: 400 field 'text' must be a non-empty string
number as text: 400 field 'text' must be a non-empty string
bad bytes: 400 body is not valid JSON
too large: 413 body too large
```

Change une chose à la fois et prédis le code avant de lancer. Les assertions arrêteront le script si un cas cesse de se comporter comme décrit. Note l'ordre des contrôles : adresse, méthode, clé, taille, puis contenu. Les vrais services choisissent leur propre ordre et leurs propres codes, suis donc leur documentation.

## Clés, coût et limites

Une clé d'API fonctionne comme un mot de passe capable de dépenser de l'argent. Garde-la hors des captures d'écran, des documents partagés, du code front-end et de Git. Notre guide pour [stocker ses clés d'API en sécurité](@guide:api-key-safety) explique où la placer et que faire après une fuite.

Les API d'IA sont généralement facturées selon la quantité de texte traitée, comptée en [tokens](@guide:tokens). La [fiche aide-mémoire sur les tokens](@res:tokens) t'aide à estimer. Les fournisseurs limitent aussi la vitesse des appels et, pour certains, le montant dépensable ; l'aperçu de Claude cité plus haut mentionne les deux types de limite.

Tout ce que tu mets dans une requête quitte ton ordinateur. Avant d'envoyer des données de clients ou des données personnelles, lis les conditions de traitement des données du fournisseur et parcours la [checklist d'usage sûr de l'IA](@res:safety).

## Où tu croises des API sans écrire de code

Les outils d'automatisation relient des applications par leurs API et cachent la requête derrière un formulaire. Quand un tel outil demande une clé, il appellera le service avec ton compte. Le guide de l'automatisation par l'IA pour débutants montre comment les étapes s'assemblent.

Les modèles d'IA peuvent aussi demander à ton programme d'exécuter une fonction, qui peut à son tour appeler une API. C'est le [function calling](@guide:function-calling). Et [MCP](@guide:mcp) est un protocole commun pour connecter des applications d'IA à des outils et à des données, afin de ne pas réinventer chaque connexion de zéro.

Il existe aussi le sens inverse. Avec une API, ton programme demande. Avec un webhook, c'est l'autre service qui t'appelle quand quelque chose se produit.

## Quand tu n'as pas besoin d'une API

Si tu fais une tâche quelques fois par mois et que tu lis chaque réponse toi-même, une application de chat suffit généralement. Une API ajoute une clé à protéger, une facture à surveiller et des erreurs à gérer. Elle devient rentable quand la même forme d'entrée revient sans cesse, ou quand le résultat doit aller directement dans un autre système.

## Pour aller plus loin

Beaucoup d'API web se décrivent comme REST ou RESTful, ainsi qu'Anthropic décrit la sienne. De façon informelle, cela signifie que les ressources ont des adresses et qu'on agit sur elles avec des méthodes HTTP. C'est un style de conception, pas la garantie que deux API se ressemblent.

Trois détails comptent dès que ton code tourne sans surveillance. **Délais d'attente :** décide combien de temps patienter. **Nouvelles tentatives :** répéter une lecture est en général sans danger, mais répéter un `POST` peut faire le travail, et le facturer, deux fois. Vérifie si le fournisseur documente un moyen de signaler une répétition. **Versions :** certaines API te demandent de nommer une version, comme le fait l'en-tête `anthropic-version`, pour que le comportement ne change pas à ton insu.

Les gros résultats sont souvent découpés en pages. L'aperçu de Claude décrit des endpoints de liste qui renvoient une page et un curseur pour la suivante. S'il semble manquer des lignes dans ton rapport, cherche la pagination avant de soupçonner les données.

## Questions fréquentes

### Une API, est-ce la même chose qu'un site web ?

Non. Un site web renvoie des pages que des personnes lisent. Une API web renvoie des données destinées à des programmes. Une entreprise propose souvent les deux, avec des règles distinctes.

### Faut-il savoir programmer pour utiliser une API ?

Pas toujours. Beaucoup d'outils demandent seulement de coller une clé. Savoir lire les codes de statut et savoir quelles données tu envoies aide quand même en cas de panne.

### Peut-on partager une clé d'API avec un collègue ?

Mieux vaut éviter. Donne à chaque personne ou outil sa propre clé quand le fournisseur le permet, pour pouvoir en révoquer une sans casser les autres.

### Pourquoi ma requête marchait hier et échoue aujourd'hui ?

Lis d'abord le code de statut et le message d'erreur. Les pistes courantes : une clé expirée ou révoquée, une limite de débit ou de dépense, une adresse ou un nom de modèle modifié, ou un problème du côté du fournisseur.
