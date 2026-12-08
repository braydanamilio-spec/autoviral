---
id: caching
title: Prompt caching : mini-projet, vois les hits en 45 min
description: Simule un cache de prompt hors ligne, trouve ce qui casse le préfixe, calcule ton seuil de rentabilité, puis confirme les hits avec l'usage de l'API.
date: 2026-11-20
order: 3
resource: caching
related: tokens, context, claude-code
value: Un simulateur hors ligne de facturation du cache de préfixe (durée de 5 minutes ou 1 heure, quatre profils de trafic), un tableau de seuils selon les multiplicateurs de lecture et un outil de diff de préfixe, tous exécutés par nous.
verified: 2026-12-04
updated: 2026-12-08
code_test: run
sources: Anthropic, Prompt caching|https://platform.claude.com/docs/en/build-with-claude/prompt-caching;;OpenAI, Prompt caching|https://developers.openai.com/api/docs/guides/prompt-caching;;Google Gemini API, Caching|https://aistudio.google.com/docs/caching;;Anthropic, Context windows|https://platform.claude.com/docs/en/build-with-claude/context-windows
format: mini-project
opening: quote-from-docs
---

La documentation d'Anthropic dit en substance (notre paraphrase) que l'API peut reprendre à partir d'un préfixe stocké de ton prompt au lieu de le traiter de nouveau, et que le rapport d'usage indique combien a été écrit et combien a été lu. On hoche facilement la tête en lisant cela. La vraie question est plus difficile : *ton* trafic en profitera-t-il vraiment ? La même fonctionnalité peut faire baisser la facture ou la faire monter.

Ce mini-projet commence donc hors ligne. En 45 minutes environ, tu vas simuler un cache, calculer ton seuil de rentabilité, construire un petit outil qui trouve ce qui casse un hit, et seulement ensuite (en option) dépenser quelques centimes pour le confirmer sur une vraie API. Les étapes 1 à 3 n'exigent que Python 3. Si tu n'utilises que des applications de chat, tu ne contrôles pas le caching toi-même, mais la règle de mise en page t'aide quand même à structurer tes longs prompts.

## Le modèle mental en un paragraphe

Un modèle traite son entrée à chaque requête. Si un long bloc d'instructions, des milliers de [tokens](@guide:tokens), est identique dans mille questions par jour, ce travail est répété mille fois. Le prompt caching conserve le **préfixe** traité pendant une durée limitée. Une requête ultérieure qui commence exactement par le même contenu le relit à un tarif réduit. Écrire l'entrée peut coûter plus cher qu'une entrée ordinaire : un cache que personne ne lit est donc une perte. La réponse est produite de la même façon ; seuls le traitement et la facturation changent.

## Étape 1 : le seuil de rentabilité, avant tout code sur un serveur

Prends le prix du préfixe au tarif d'entrée de base comme valeur 1. Les multiplicateurs publiés par Anthropic (vérifiés le 2026-12-04) sont 1,25 pour une écriture de 5 minutes, 2 pour une écriture d'1 heure et 0,1 pour une lecture, avec des tarifs de lecture plus bas sur certains modèles récents (0,05 et 0,025). Compte combien de requêtes il faut avant que le caching devienne moins cher, en supposant que chaque requête après la première obtient un hit.

```python
def cached_cost(n, write, read):
    return write + read * (n - 1)

print("write  read    cheaper from request #   cost of 10 requests (no cache = 10)")
for write in (1.25, 2.0):
    for read in (0.1, 0.05, 0.025):
        first = next(n for n in range(1, 100) if cached_cost(n, write, read) < n)
        print(f"{write:<6} {read:<7} {first:<24} {cached_cost(10, write, read):.3f}")
```

```text
write  read    cheaper from request #   cost of 10 requests (no cache = 10)
1.25   0.1     2                        2.150
1.25   0.05    2                        1.700
1.25   0.025   2                        1.475
2.0    0.1     3                        2.900
2.0    0.05    3                        2.450
2.0    0.025   3                        2.225
```

Avec l'écriture de 5 minutes, la deuxième requête rembourse déjà l'écriture. Avec l'écriture d'1 heure, il en faut une troisième. Cela ne couvre que le préfixe mis en cache, pas la partie variable ni la sortie.

## Étape 2 : simule ton trafic

Le seuil de rentabilité suppose des hits. Les vrais hits dépendent des écarts entre les requêtes. Cette **simulation** suit des règles de la documentation d'Anthropic : la durée de vie est rafraîchie à chaque utilisation de l'entrée et se mesure depuis le début de la requête. Hypothèses : un seul préfixe stable, des requêtes données en minutes depuis le départ, chaque requête démarre exactement à l'heure indiquée, et aucune éviction pour d'autres raisons.

```python
def bill(arrivals, ttl, write, read=0.1):
    expires, cost, hits = -1, 0.0, 0
    for t in arrivals:
        if t <= expires:
            cost += read
            hits += 1
        else:
            cost += write
        expires = t + ttl           # refreshed on write and on read
    return hits, round(cost, 2)

traffic = {
    "burst: 20 requests, 1 min apart": [i * 1 for i in range(20)],
    "steady: every 4 min":             [i * 4 for i in range(20)],
    "slow: every 8 min":               [i * 8 for i in range(20)],
    "rare: every 90 min":              [i * 90 for i in range(20)],
}
print(f"{'traffic':<33}{'no cache':>9}{'5 min':>14}{'1 hour':>14}")
for name, a in traffic.items():
    h5, c5 = bill(a, 5, 1.25)
    h60, c60 = bill(a, 60, 2.0)
    print(f"{name:<33}{len(a):>9}{c5:>8} ({h5:>2}h){c60:>8} ({h60:>2}h)")
```

```text
traffic                           no cache         5 min        1 hour
burst: 20 requests, 1 min apart         20    3.15 (19h)     3.9 (19h)
steady: every 4 min                     20    3.15 (19h)     3.9 (19h)
slow: every 8 min                       20    25.0 ( 0h)     3.9 (19h)
rare: every 90 min                      20    25.0 ( 0h)    40.0 ( 0h)
```

Ce tableau est toute la décision. Avec un trafic dense, les deux durées fonctionnent et l'écriture la moins chère gagne. À une requête toutes les 8 minutes, le cache de 5 minutes est écrit 20 fois et **coûte plus cher que pas de cache du tout**, alors que le cache d'1 heure coûte bien moins. À une requête toutes les 90 minutes, les deux perdent. Remplace les listes par les horodatages de tes propres journaux.

## Étape 3 : trouve ce qui casse le préfixe

La correspondance part tout du début, et Anthropic construit le préfixe dans l'ordre outils, puis system, puis messages. Une seule différence en amont gâche tout ce qui suit. Cette fonction compare deux requêtes et montre où elles divergent.

```python
import json

def first_difference(a, b):
    x, y = (json.dumps(r, ensure_ascii=False) for r in (a, b))
    i = next((i for i, (p, q) in enumerate(zip(x, y)) if p != q), min(len(x), len(y)))
    return i, len(x), x[max(0, i - 20): i + 20]

policy = "Refunds are reviewed by the support team. " * 40
good_a = {"system": policy, "question": "Where is my order?"}
good_b = {"system": policy, "question": "Can I get a refund?"}
bad_a = {"system": "Time 09:00:01. " + policy, "question": "Where is my order?"}
bad_b = {"system": "Time 09:00:07. " + policy, "question": "Where is my order?"}

for label, a, b in (("stable first", good_a, good_b), ("timestamp first", bad_a, bad_b)):
    i, total, around = first_difference(a, b)
    print(f"{label:<16} shared {i:>5} of {total} characters; differs at: {around!r}")
```

```text
stable first     shared  1708 of 1728 characters; differs at: 'am. ", "question": "Where is my order?"}'
timestamp first  shared    24 of 1743 characters; differs at: 'stem": "Time 09:00:01. Refunds are revie'
```

Les caractères ne sont qu'un substitut : les fournisseurs comparent des tokens ou des blocs de contenu, pas des caractères. Ce qui compte, c'est la forme du résultat. Garde cet ordre dans tes vrais projets :

```
[ stable ]   tool definitions
[ stable ]   system instructions, reference documents, examples
[ changing ] timestamps, user data, the current question
```

## Étape 4 (optionnelle) : confirme sur une vraie API

Nous n'avons **pas** exécuté cette partie (il faut ta propre clé d'API). Elle suit la forme de requête de la documentation d'Anthropic. Installe `anthropic`, définis `ANTHROPIC_API_KEY` dans l'environnement, remplace l'espace réservé par le nom d'un modèle actuel, puis lance le script deux fois en moins de cinq minutes.

```py
import anthropic

client = anthropic.Anthropic()
STABLE = "You are a support assistant. " + "Refunds are reviewed by the support team. " * 600
resp = client.messages.create(
    model="MODEL_ID_HERE",
    max_tokens=100,
    system=[{"type": "text", "text": STABLE, "cache_control": {"type": "ephemeral"}}],
    messages=[{"role": "user", "content": "Summarize the policy."}],
)
u = resp.usage
print(u.cache_creation_input_tokens, u.cache_read_input_tokens, u.input_tokens)
```

Attends-toi à un grand premier nombre à la première exécution et à un grand deuxième nombre à la suivante. D'après la documentation, `input_tokens` ne compte que ce qui vient après le dernier point d'arrêt, donc le total réel des tokens d'entrée est la somme des trois.

Si les lectures restent à zéro :

1. Le préfixe dépasse-t-il le minimum du modèle ? Anthropic indique de 512 à 4 096 tokens selon le modèle, et les prompts plus courts sont traités sans cache et sans erreur.
2. Lance le diff de l'étape 3 sur deux vraies requêtes.
3. Les noms, descriptions ou paramètres des outils ont-ils changé ? Cela invalide tout le cache.
4. Plus que la durée de vie s'est-il écoulé entre les appels ?
5. As-tu envoyé les requêtes en parallèle ? Une entrée n'est disponible qu'une fois la première réponse commencée.
6. `cache_control` est-il sur le dernier bloc qui reste identique, et non sur un bloc qui change ?

## Pour aller plus loin

**Les limites qui surprennent.** Chez Anthropic, tu peux définir jusqu'à 4 points d'arrêt, et la recherche remonte d'au plus 20 blocs depuis chacun ; une conversation qui grandit de plus que cela entre deux écritures peut donc rater le cache. Les caches ne sont pas partagés entre organisations.

**Autres fournisseurs (vérifiés le 2026-12-04).** Le [guide](https://developers.openai.com/api/docs/guides/prompt-caching) d'OpenAI décrit un minimum de 1 024 tokens pour GPT-5.6 et les versions suivantes, un tarif d'écriture de 1,25x pour une durée par défaut de 30 minutes, des lectures à 0,1x ou 0,05x selon le modèle, et `cached_tokens` dans l'usage. La [documentation Gemini](https://aistudio.google.com/docs/caching) de Google décrit un cache implicite sans surcoût d'écriture, un minimum de 4 096 tokens sur les modèles Gemini 3 et 4, et précise que la conservation se fait au mieux, sans économie garantie.

**Où cela s'inscrit.** Le caching n'est qu'un levier. Des prompts plus courts, la [recherche d'information](@guide:rag) plutôt que des documents entiers, et un historique résumé réduisent tous ce que tu envoies. Les tokens en cache occupent quand même la [fenêtre de contexte](@guide:context). Une disposition courante est un [prompt système](@guide:system-prompts) en cache suivi du contenu variable. Les outils de code comme [Claude Code](@guide:claude-code) dépendent eux aussi d'un début stable.

**Confidentialité.** Le contenu mis en cache reste tes données. Lis les conditions de conservation, et ne mets jamais de secrets propres à un utilisateur dans un préfixe partagé.

**Quand ce conseil ne s'applique pas :** les prompts sous le minimum, les requêtes ponctuelles et le trafic très espacé. Nous n'avons mesuré aucune latence, donc nous n'avançons aucune affirmation de latence.

Utilise la [checklist gratuite du prompt caching](@res:caching) pour auditer un prompt avant de le mettre en production.

**Sources (vérifiées le 2026-12-04)**

- [Anthropic : Prompt caching](https://platform.claude.com/docs/en/build-with-claude/prompt-caching)
- [OpenAI : Prompt caching](https://developers.openai.com/api/docs/guides/prompt-caching)
- [Google Gemini API : Context caching](https://aistudio.google.com/docs/caching)
- [Anthropic : Context windows](https://platform.claude.com/docs/en/build-with-claude/context-windows)

## Questions fréquentes

### Le prompt caching change-t-il les réponses que j'obtiens ?

Il change le traitement et la facturation de l'entrée, pas ce qu'on demande au modèle.

### Combien de temps un prompt en cache est-il conservé ?

Cela dépend du fournisseur et du modèle : 5 minutes ou 1 heure chez Anthropic, avec d'autres durées par défaut ailleurs. Consulte la documentation actuelle.

### Le caching, c'est le modèle qui se souvient de moi ?

Non. C'est une optimisation temporaire pour du contenu identique, pas une mémoire de toi.

### Le caching peut-il faire grossir ma facture ?

Oui, quand les écritures coûtent plus cher et que les entrées expirent avant que quiconque les lise, comme le montre la ligne à 8 minutes ci-dessus.
