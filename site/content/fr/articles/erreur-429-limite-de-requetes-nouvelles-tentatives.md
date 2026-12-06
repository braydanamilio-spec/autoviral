---
id: rate-limit-429
title: Erreur API 429 : réessayer avec backoff en Python
description: Respecte Retry-After, sinon applique un backoff avec jitter et arrête-toi sur les erreurs de quota. Une fonction de retry testée pour les API LLM.
order: 209
category: agents-tools
tags: limite de débit|HTTP 429|nouvelle tentative
tagkeys: rate-limit|http-429|retry
flow: Lire statut et corps>Peut-on réessayer ?>Utiliser Retry-After>Sinon backoff avec jitter>S'arrêter au budget
glance: Premier choix=respecter Retry-After|Repli=backoff exponentiel avec jitter|Ne jamais réessayer=erreurs de dépense ou de quota
anchors: erreur 429 limite de débit|429 Too Many Requests API|backoff exponentiel en Python|réessayer une API LLM
sources: Claude : limites de débit|https://platform.claude.com/docs/en/api/rate-limits;;Claude : erreurs et nouvelles tentatives|https://platform.claude.com/docs/en/api/errors;;OpenAI : limites de débit|https://developers.openai.com/api/docs/guides/rate-limits;;Gemini API : limites de débit|https://aistudio.google.com/docs/rate-limits;;RFC 6585 : statut 429|https://www.rfc-editor.org/rfc/rfc6585#section-4;;RFC 9110 : Retry-After|https://www.rfc-editor.org/rfc/rfc9110.html;;Python : urllib.error|https://docs.python.org/3/library/urllib.error.html
related: function-calling, caching, llm-tokens-per-second, agent-skills, tokens, agent-cost
level: Intermédiaire
value: Une fonction de nouvelle tentative testée avec analyse de Retry-After, jitter, budget de temps et détection du plafond de dépense, plus un tableau qui distingue les types de 429.
format: decision-tree
opening: question
date: 2027-01-27
publish_at: 2027-01-27T10:00
verified: 2026-12-05
code_test: run
approved: 2026-12-05 owner standing rule 2026-12-04: web articles publish when QA passes; translation reviewed by a separate AI agent (owner decision 2026-12-05 relayed by coordinating session: no native review)
---

Tu as reçu `429 Too Many Requests` d'une API ? **Attends, puis réessaie un nombre limité de fois.** Si la réponse a un en-tête `Retry-After`, attends au moins ce délai. Sinon, double un délai de base après chaque échec, ajoute de l'aléa et plafonne-le. Mais lis d'abord le corps de l'erreur : certains 429 signalent un plafond de dépense ou de quota, et aucune quantité de tentatives ne les corrige.

## Ce que dit vraiment le code

La [RFC 6585](https://www.rfc-editor.org/rfc/rfc6585#section-4) définit 429 comme le statut indiquant que l'utilisateur a envoyé trop de requêtes dans un temps donné. La réponse peut inclure `Retry-After`. La norme ne dit pas comment un serveur compte les requêtes ni comment il t'identifie : chaque API a ses propres règles.

Avec les API de modèles de langage, « trop » ne concerne souvent pas le nombre de requêtes. L'[API Claude](https://platform.claude.com/docs/en/api/rate-limits) mesure les requêtes, les tokens d'entrée et les tokens de sortie par minute. [OpenAI](https://developers.openai.com/api/docs/guides/rate-limits) cite entre autres les requêtes et tokens par minute et par jour. [Gemini](https://aistudio.google.com/docs/rate-limits) mesure en général les requêtes par minute, les tokens d'entrée par minute et les requêtes par jour, appliqués par projet et non par clé d'API. La première limite atteinte t'arrête.

Ainsi, dix requêtes très longues peuvent être limitées alors que cent courtes passent. [Ce que sont les tokens](@guide:tokens) explique l'unité, et le [compteur de tokens IA](/fr/apps/ai-token-counter/) t'aide à estimer la taille d'un prompt.

## Décide avant de réessayer

Parcours cette liste et arrête-toi à la première correspondance.

1. **Le corps mentionne un plafond de dépense, de quota ou de facturation ?** Arrête et préviens une personne.
2. **La réponse indique `Retry-After` ?** Attends au moins ce délai.
3. **L'erreur est temporaire (429, 500, 502, 503, 504 ou le 529 de Claude) ?** Applique un backoff avec jitter.
4. **Autre chose, comme 400, 401 ou 403 ?** Corrige la requête ou la clé. Réessayer répète la faute.
5. **Plus de tentatives ou de temps ?** Abandonne proprement et garde la tâche pour plus tard.

| Ce que tu vois | Signification | Action |
| --- | --- | --- |
| 429 avec `Retry-After` | Limite temporaire | Attendre, puis réessayer |
| Claude `enforced_spend_limit_reached` | Plafond mensuel de dépense du palier | Arrêter ; aucun `retry-after` n'est envoyé |
| OpenAI `insufficient_quota` ou `billing_hard_limit_reached` | Quota ou facturation | Une personne doit agir |
| Claude `ramp_limit_exceeded` | L'usage a monté trop brusquement | Attendre, puis augmenter progressivement |
| OpenAI `slow_down` | Le rythme des requêtes a monté trop vite | Réduire le trafic, remonter lentement |
| Claude 529 `overloaded_error` | Service surchargé | Backoff ; ce n'est pas ton quota |

Ces noms viennent des pages officielles lues le 2026-12-05. Note que le plafond de dépense de Claude et sa limite ordinaire partagent le type d'erreur `rate_limit_error` ; sur la Messages API, `error.details.error_code` permet de les distinguer.

## Une fonction de nouvelle tentative à exécuter

Bibliothèque standard uniquement. Les doublures de test lèvent de vrais objets `urllib.error.HTTPError` et le temps est simulé : tout tourne hors ligne et instantanément.

```python
import io
import json
import random
import time
import urllib.error
from datetime import timezone
from email.message import Message
from email.utils import parsedate_to_datetime

RETRY_STATUS = {429, 500, 502, 503, 504, 529}
HARD_CODES = {"enforced_spend_limit_reached", "insufficient_quota", "billing_hard_limit_reached"}

def retry_after(headers, now):
    value = (headers.get("Retry-After") or "").strip()
    if value.isascii() and value.isdigit():
        return float(value)
    try:
        when = parsedate_to_datetime(value)
    except (TypeError, ValueError):
        return None
    if when.tzinfo is None:
        when = when.replace(tzinfo=timezone.utc)
    return max(0.0, when.timestamp() - now)

def error_codes(error):
    try:
        info = json.loads(error.read())["error"]
        return {info.get("code"), info.get("type"), (info.get("details") or {}).get("error_code")}
    except (ValueError, KeyError, TypeError, AttributeError):
        return set()

def call_with_retry(send, max_attempts=5, budget=60.0, base=1.0, cap=20.0,
                    sleep=time.sleep, clock=time.time, rand=random.uniform):
    start = clock()
    for attempt in range(1, max_attempts + 1):
        try:
            return send()
        except urllib.error.HTTPError as error:
            hint = error.headers.get("x-should-retry")
            retryable = hint == "true" or (hint != "false" and error.code in RETRY_STATUS)
            if not retryable or error_codes(error) & HARD_CODES or attempt == max_attempts:
                raise
            wait = rand(0, min(cap, base * 2 ** (attempt - 1)))
            server = retry_after(error.headers, clock())
            if server is not None:
                wait = server + rand(0, 1)
            if clock() - start + wait > budget:
                raise
            print(f"attempt {attempt}: HTTP {error.code}, waiting {wait:.1f}s")
            sleep(wait)

# Offline test doubles: no network, no real waiting.
def failure(status, headers=None, body=None):
    head = Message()
    for key, value in (headers or {}).items():
        head[key] = value
    data = io.BytesIO(json.dumps(body or {}).encode())
    return urllib.error.HTTPError("https://api.example.test", status, "error", head, data)

def server(*outcomes):
    queue = list(outcomes)
    def send():
        item = queue.pop(0)
        if isinstance(item, Exception):
            raise item
        return item
    return send

now = [0.0]
def run(send, **options):
    now[0] = 0.0
    def sleep(seconds):
        now[0] += seconds
    return call_with_retry(send, sleep=sleep, clock=lambda: now[0],
                           rand=lambda low, high: high, **options)

print(run(server(failure(429, {"Retry-After": "7"}), failure(529), "ok")))

spent = failure(429, body={"error": {"type": "rate_limit_error",
                "details": {"error_code": "enforced_spend_limit_reached"}}})
for name, send, options in [
    ("spend limit", server(spent, "ok"), {}),
    ("bad request", server(failure(400), "ok"), {}),
    ("server says no", server(failure(500, {"x-should-retry": "false"}), "ok"), {}),
    ("wait too long", server(failure(429, {"Retry-After": "3600"}), "ok"), {}),
    ("attempts used up", server(*[failure(429)] * 3), {"max_attempts": 3}),
]:
    try:
        run(send, **options)
    except urllib.error.HTTPError as error:
        print(f"{name}: gave up with HTTP {error.code}")
    else:
        raise AssertionError(name)

assert retry_after({"Retry-After": "Thu, 01 Jan 1970 00:00:30 GMT"}, 10) == 20
assert retry_after({"Retry-After": "soon"}, 0) is None
```

Enregistre-le sous `retry429.py` et lance `python3 retry429.py`. Notre exécution du 2026-12-05 a affiché :

```text
attempt 1: HTTP 429, waiting 8.0s
attempt 2: HTTP 529, waiting 2.0s
ok
spend limit: gave up with HTTP 429
bad request: gave up with HTTP 400
server says no: gave up with HTTP 500
wait too long: gave up with HTTP 429
attempt 1: HTTP 429, waiting 1.0s
attempt 2: HTTP 429, waiting 2.0s
attempts used up: gave up with HTTP 429
```

Pour le test, la fonction aléatoire renvoie toujours la borne haute, afin que les nombres se répètent. En usage réel, chaque attente diffère.

Pour appeler une vraie API, fais de `send` une fonction qui effectue un seul appel `urllib.request.urlopen` avec un `timeout` et renvoie le corps analysé. Python lève [`HTTPError`](https://docs.python.org/3/library/urllib.error.html) avec `code` et `headers`, ce que lit la fonction. Les pannes réseau et les délais dépassés lèvent d'autres exceptions que cet exemple n'attrape pas ; à toi de décider s'il est sûr de les répéter.

## Pourquoi chaque ligne est là

- **`Retry-After` a deux formes.** La [RFC 9110](https://www.rfc-editor.org/rfc/rfc9110.html) autorise un nombre de secondes ou une date HTTP. L'analyseur gère les deux et ignore les valeurs invalides.
- **L'indication du serveur l'emporte sur ta formule.** L'exemple attend le délai indiqué plus un peu de jitter, jamais moins.
- **Le jitter disperse les clients.** Si de nombreux workers échouent ensemble et dorment tous exactement deux secondes, ils se heurtent de nouveau ensemble.
- **Deux limites, pas une.** Un nombre maximal de tentatives et un budget de temps total. Si le serveur demande une heure, une requête web ne doit pas rester bloquée une heure.
- **La dernière erreur est relancée.** L'appelant voit le vrai statut au lieu d'un vague « échec ». Son corps a déjà été lu à ce stade, alors sauvegarde-le dans `error_codes` si tu veux le journaliser.

## Vérifie ton SDK avant d'ajouter une boucle

Beaucoup de SDK réessaient déjà. Anthropic documente que son SDK réessaie deux fois par défaut, pour les erreurs de connexion, les délais dépassés, 408, 409, 429 et 500 ou plus, et qu'il respecte `retry-after` et `x-should-retry`. Si tu l'enveloppes dans ta propre boucle de cinq, une requête logique peut devenir quinze. Le guide d'OpenAI dit la même chose en termes généraux : désactive les tentatives du SDK ou compte-les dans tes limites.

Les tentatives s'empilent aussi entre les couches. Une file de tâches qui relance un worker qui relance un SDK multiplie les trois. Choisis une seule couche responsable des tentatives.

## Cesse de heurter la limite

Le backoff sert à se rétablir, pas à planifier la capacité.

- **Étale les requêtes.** La page de Claude indique qu'une limite par minute peut être appliquée sur des intervalles plus courts, donc une rafale peut échouer. Répartis le travail.
- **Limite la concurrence.** Utilise un petit nombre fixe de workers et partage une seule vision du temps de refroidissement.
- **Lis les en-têtes de capacité restante.** Claude envoie des en-têtes `anthropic-ratelimit-*` ; OpenAI envoie `x-ratelimit-*`. Ralentis avant d'atteindre zéro.
- **Envoie moins de tokens.** Raccourcis l'historique et retire les documents inutiles. Sur l'API Claude, les tokens lus depuis le cache ne comptent pas dans la limite de tokens d'entrée pour ses limites par défaut ; vois le [prompt caching](@guide:caching) et la [checklist de cache](@res:caching).
- **Sors le travail en masse du chemin en direct.** Les API par lots ont leurs propres limites.
- **Demande une limite plus haute** quand le trafic est réel et régulier.

Rappelle-toi que les requêtes en échec ne sont pas de la capacité gratuite : OpenAI indique que les requêtes infructueuses comptent dans ta limite par minute, donc marteler le point d'accès aggrave la situation.

## Nouvelles tentatives et effets de bord

Répéter une lecture est sans danger. Répéter une action peut ne pas l'être. La RFC 9110 classe PUT, DELETE et les méthodes sûres comme idempotentes ; POST n'en fait pas partie. Un 429 signifie normalement que la requête a été refusée, mais un délai dépassé te laisse dans le doute sur l'exécution du travail.

C'est important dans les boucles d'agents. Si un [agent qui utilise des outils](@guide:function-calling) a déjà envoyé un e-mail et que la requête suivante au modèle renvoie 429, ne réessaie que la requête au modèle. Ne relance pas toute la boucle et n'envoie pas l'e-mail de nouveau. Note ce qui a été fait, avec une clé d'idempotence si le service visé la prend en charge.

**Quand ce conseil ne s'applique pas :** Si une personne attend devant l'écran, de longues pauses sont un mauvais service. Indique que le service est occupé et propose de réessayer. Si tu exécutes des tâches sans surveillance, par exemple dans un premier workflow d'automatisation, mets l'élément en échec dans une file et alerte quelqu'un s'il continue d'échouer.

## Pour aller plus loin

La documentation de Claude indique que son API utilise un **seau à jetons** (token bucket) : la capacité se recharge en continu jusqu'au maximum au lieu de se réinitialiser à heures fixes. Un modèle à recharge récompense un trafic régulier et pénalise les rafales.

Claude décrit aussi des **limites de montée en charge**, qui peuvent renvoyer 429 alors que tu restes sous tes limites par minute, parce que l'usage a augmenté brusquement. Le conseil est de tenir un niveau qui fonctionne puis de l'augmenter pas à pas.

Pour les tokens de sortie, la même page indique que `max_tokens` ne compte pas dans la limite de sortie de Claude ; seuls les tokens réellement générés comptent. Ne suppose pas que les autres fournisseurs calculent de la même manière.

Enfin, journalise chaque 429 avec l'heure, le modèle, le code d'erreur, l'attente choisie et l'identifiant de requête s'il existe. Compte-les par heure. Un cas rare est normal ; un flux continu signifie que la conception a besoin de cadence, pas de plus de tentatives. Les longues exécutions d'agents rendent cela plus probable car l'historique grossit, comme le montre le [coût d'un agent IA](@guide:agent-cost).

## Questions fréquentes

### Combien de temps attendre après un 429 ?

Utilise `Retry-After` quand il est présent. Sinon, commence autour d'une seconde, double à chaque fois, ajoute un jitter aléatoire et plafonne l'attente unitaire comme le total. Les nombres de l'exemple sont des exemples, pas des règles de fournisseur.

### Pourquoi un 429 alors que j'envoie peu de requêtes ?

Tu as peut-être atteint une limite de tokens ou journalière, une limite de rafale courte, une limite de montée en charge ou un plafond de dépense ou de quota. Le corps de l'erreur et les en-têtes disent généralement laquelle.

### Créer une autre clé d'API aide-t-il ?

Non quand les limites s'appliquent à l'organisation ou au projet. Claude les fixe au niveau de l'organisation, Gemini par projet et OpenAI par organisation et par projet.

### Faut-il réessayer indéfiniment ?

Non. Plafonne les tentatives et le temps total, puis sauvegarde la tâche et signale l'échec.

### Un 429 est-il identique à un 503 ou un 529 ?

Non. Le 429 concerne ton usage. Le 503 et le 529 de Claude désignent un service temporairement indisponible ou surchargé. Les deux peuvent être retentés avec backoff.
