---
id: webhook
title: C'est quoi un webhook ? Vérifier sa signature
description: Un webhook, c'est un service qui appelle ton URL quand il se passe quelque chose. Récepteur Python sûr : HMAC, corps brut, rejeu et doublons.
order: 229
category: workflows
tags: webhook|HMAC|sécurité
tagkeys: webhook|hmac|security
flow: Un événement survient>L'émetteur signe le corps>Tu vérifies les octets bruts>Tu contrôles l'âge et l'ID d'événement>Tu mets en file et réponds 2xx
glance: Vérifier d'abord=avant d'analyser ou d'agir|Comparer avec=hmac.compare_digest|Gérer aussi=rejeux et doublons
anchors: c'est quoi un webhook|vérifier la signature d'un webhook|webhook HMAC Python|attaque par rejeu de webhook
sources: GitHub: validating webhook deliveries|https://docs.github.com/en/webhooks/using-webhooks/validating-webhook-deliveries;;GitHub: best practices for webhooks|https://docs.github.com/en/webhooks/using-webhooks/best-practices-for-using-webhooks;;Stripe: receive events in your webhook endpoint|https://docs.stripe.com/webhooks;;Python: hmac module|https://docs.python.org/3/library/hmac.html;;Python: http.server module|https://docs.python.org/3/library/http.server.html
related: api-key-safety, automation, rate-limit-429, prompt-injection
level: Intermédiaire
value: Un récepteur testé, en bibliothèque standard, qui vérifie le vecteur de test publié par GitHub puis exerce hors ligne la falsification, le rejeu, le doublon, l'en-tête malformé et la rotation de clé.
format: mini-project
opening: situation
date: 2027-03-02
publish_at: 2027-03-02T10:00
verified: 2026-12-05
code_test: run
approved: 2026-12-05 owner standing rule 2026-12-04: web articles publish when QA passes; translation reviewed by a separate AI agent (owner decision 2026-12-05 relayed by coordinating session: no native review)
---

Le système de commandes de ta boutique doit savoir à l'instant où un paiement est validé : tu donnes donc au service de paiement une URL sur ton serveur. Dès lors, quiconque découvre cette URL peut aussi lui envoyer un message disant « payé ». Tout le problème des webhooks tient dans cette scène.

Un **webhook** est une requête HTTP, généralement un `POST`, qu'un service envoie à ton URL quand quelque chose se produit. Pour l'accepter en toute sécurité : calcule un HMAC du **corps brut de la requête** avec le secret que tu partages avec l'émetteur, compare-le en temps constant avec l'en-tête de signature, rejette les livraisons anciennes ou répétées, et n'agis qu'ensuite. Dans ce mini-projet, tu construis ces contrôles et tu les attaques toi-même.

## Webhook ou polling ?

Avec un appel d'[API](@guide:what-is-api) normal, ton programme demande et le service répond. Pour apprendre ainsi l'existence de nouveaux événements, tu dois redemander sans cesse : c'est le polling (interrogation périodique). Un webhook inverse le sens.

| | Interroger une API | Recevoir un webhook |
| --- | --- | --- |
| Qui commence | Toi | L'émetteur |
| Il te faut | Un planificateur | Une adresse HTTPS publique |
| Risque principal | Appels gaspillés, [limites de débit](@guide:rate-limit-429) | Livraisons falsifiées, répétées ou perdues |
| Comment rattraper | À l'interrogation suivante | Réessais de l'émetteur ou outil de renvoi, s'il existe |

Dans les outils sans code, un webhook est souvent le déclencheur qui lance un flux. Si c'est ton cas, commence par les bases de l'automatisation par IA et le [planificateur de première automatisation](@res:automation), et vérifie quels contrôles de signature ton outil effectue.

## Comment fonctionne la signature

Toi et l'émetteur partagez un secret. L'émetteur passe le corps dans HMAC avec SHA-256, en utilisant ce secret comme clé, et place le résultat dans un en-tête. Tu refais le calcul. Une correspondance montre que l'émetteur connaissait le secret et que les octets signés n'ont pas été modifiés. Cela ne cache pas le contenu ; c'est le rôle de HTTPS.

Les fournisseurs diffèrent, copie donc la recette exacte depuis la page du tien :

| Fournisseur | En-tête | Ce qui est signé |
| --- | --- | --- |
| [GitHub](https://docs.github.com/en/webhooks/using-webhooks/validating-webhook-deliveries) | `X-Hub-Signature-256`, la valeur commence par `sha256=` | La charge utile (payload) |
| [Stripe](https://docs.stripe.com/webhooks) | `Stripe-Signature`, avec des entrées `t=` et `v1=` | Horodatage, un point, puis le corps brut |

Quand le fournisseur propose une bibliothèque officielle, préfère-la. Stripe recommande ses propres bibliothèques plutôt qu'une vérification manuelle. Écrire une fois la vérification à la main reste pourtant le moyen le plus rapide de comprendre ce qui peut mal tourner.

## Le projet : ce que tu vas construire

Notre démo utilise son propre en-tête, `t=<seconds>,v1=<hex>`, inspiré de l'idée de Stripe. Ce n'est **pas** un vérificateur utilisable tel quel avec un fournisseur. Les étapes, dans l'ordre :

1. Refuser un secret manquant et un corps trop volumineux.
2. Analyser l'en-tête strictement : un horodatage, au moins une signature.
3. Calculer le HMAC sur les octets exactement tels que reçus.
4. Comparer avec `hmac.compare_digest`.
5. Vérifier que l'horodatage date de moins de cinq minutes.
6. Seulement alors, analyser le JSON et lire l'ID d'événement.
7. Mettre en file les nouveaux événements une seule fois, et répondre vite.

## Le code (exécutable)

Python 3.9 ou plus récent, bibliothèque standard uniquement, sans réseau. L'horloge est passée sous forme de nombre pour que chaque exécution se comporte de la même façon. La première vérification reproduit le secret, la charge utile et la signature de test que GitHub publie.

```python
import hashlib
import hmac
import json
import re

TOLERANCE = 300          # seconds
MAX_BODY = 100_000       # bytes
SECRET = b"test-secret-only-for-this-demo"

def sign(secret, timestamp, body):
    message = str(timestamp).encode("ascii") + b"." + body
    return hmac.new(secret, message, hashlib.sha256).hexdigest()

def verify(secret, header, body, now):
    """Return None if the signature and age are fine, else the reason."""
    if not secret:
        return "server has no secret"
    if len(body) > MAX_BODY:
        return "body too large"
    stamps, signatures = [], []
    for part in (header or "")[:1000].split(","):
        name, _, value = part.strip().partition("=")
        if name == "t":
            stamps.append(value)
        elif name == "v1":
            signatures.append(value)
    if len(stamps) != 1 or not re.fullmatch(r"[0-9]{1,12}", stamps[0]) or not signatures:
        return "malformed header"
    expected = sign(secret, stamps[0], body).encode("ascii")
    if not any(hmac.compare_digest(expected, s.encode("utf-8", "replace")) for s in signatures):
        return "bad signature"
    if abs(now - int(stamps[0])) > TOLERANCE:
        return "timestamp outside tolerance"
    return None

def receive(header, body, now, seen, queue):
    """Return an HTTP status code. Slow work happens later, from the queue."""
    problem = verify(SECRET, header, body, now)
    if problem:
        print("  rejected:", problem)
        return 413 if problem == "body too large" else 401
    try:
        event = json.loads(body)
        event_id = event["id"]
    except (ValueError, KeyError, TypeError, RecursionError):
        return 400
    if not isinstance(event_id, str) or not event_id:
        return 400
    if event_id in seen:
        return 200               # already accepted: say OK, do nothing
    queue.append(event)
    seen.add(event_id)
    return 200

# Check the HMAC itself against the test values GitHub publishes.
github = hmac.new(b"It's a Secret to Everybody", b"Hello, World!", hashlib.sha256).hexdigest()
assert github == "757107ea0eb2509fc211221cce984b8a37570b6d7586c22c46f4379c8b043e17"
print("GitHub test vector: ok")

NOW = 1_800_000_000          # a fixed clock, so every run is the same
body = b'{"id": "evt_1", "type": "order.paid", "amount": 25}'
header = f"t={NOW},v1={sign(SECRET, NOW, body)}"
seen, queue = set(), []

def check(label, expected, head, data, now=NOW):
    status = receive(head, data, now, seen, queue)
    print(label, status)
    assert status == expected, label

def signed(data, stamp=NOW):
    return f"t={stamp},v1={sign(SECRET, stamp, data)}"

check("valid delivery", 200, header, body)
check("same delivery again", 200, header, body)
check("body changed", 401, header, body.replace(b"25", b"2500"))
check("re-serialised JSON", 401, header, json.dumps(json.loads(body), indent=2).encode())
check("old delivery replayed", 401, header, body, now=NOW + 301)
check("no header", 401, None, body)
check("non-ASCII signature", 401, f"t={NOW},v1=chữ-ký", body)
check("timestamp not a number", 401, "t=abc,v1=00", body)
check("two timestamps", 401, "t=1," + header, body)
check("old key plus new key", 200, f"t={NOW},v1=00,v1={sign(SECRET, NOW, body)}", body)
check("signed but not JSON", 400, signed(b"hello"), b"hello")
check("signed but no id", 400, signed(b"[1]"), b"[1]")
check("body too large", 413, header, b"x" * 100_001)
assert verify(b"", header, body, NOW) == "server has no secret"
assert len(queue) == 1
print("events queued:", len(queue))
```

Enregistre-le sous `hook.py` et lance `python3 hook.py`. Sortie de notre exécution du 2026-12-05 :

```text
GitHub test vector: ok
valid delivery 200
same delivery again 200
  rejected: bad signature
body changed 401
  rejected: bad signature
re-serialised JSON 401
  rejected: timestamp outside tolerance
old delivery replayed 401
  rejected: malformed header
no header 401
  rejected: bad signature
non-ASCII signature 401
  rejected: malformed header
timestamp not a number 401
  rejected: malformed header
two timestamps 401
old key plus new key 200
signed but not JSON 400
signed but no id 400
  rejected: body too large
body too large 413
events queued: 1
```

## Lire les résultats

**Corps modifié.** Changer le montant casse la signature.

**JSON resérialisé.** Les données sont identiques, mais l'espacement diffère, donc les octets diffèrent. C'est l'erreur à surveiller dans les frameworks web : ils analysent le corps pour toi, et tu signes alors ta propre version réécrite. La page de Stripe dit clairement qu'il faut le corps brut. Lis d'abord les octets, vérifie, puis analyse.

**Signature non ASCII.** D'après la [documentation de hmac](https://docs.python.org/3/library/hmac.html), `compare_digest` n'accepte du texte que s'il est en ASCII. Encoder les deux côtés en octets fait qu'un en-tête étrange est rejeté au lieu de lever une erreur. N'utilise pas `==`, qui peut laisser fuiter des informations temporelles.

**Ancienne clé plus nouvelle clé.** L'en-tête peut porter plusieurs signatures, et une seule correspondance suffit. Stripe décrit ce cas pendant la rotation du secret.

**La même livraison à nouveau.** Elle renvoie 200 mais ne met rien en file. Un doublon n'est pas une attaque en soi ; répondre par une erreur risque seulement de provoquer plus de réessais.

## Rejeu et doublons

Un message capturé avec une signature valide reste valide tant que tu ne le limites pas. Deux outils aident. Un **horodatage signé** permet de rejeter les vieux messages ; les bibliothèques de Stripe appliquent par défaut une tolérance de cinq minutes, et un réessai reçoit un nouvel horodatage. Un **registre des ID traités** empêche qu'un même événement agisse deux fois.

Le schéma de GitHub signe la charge utile sans horodatage. Ses [bonnes pratiques](https://docs.github.com/en/webhooks/using-webhooks/best-practices-for-using-webhooks) renvoient à l'en-tête `X-GitHub-Delivery`, qui reste identique lors d'un renvoi. Notre déduction : comme la signature couvre la charge utile et pas cet en-tête, considère-le comme une aide contre les doublons, et rends aussi l'action elle-même sans danger à répéter, par exemple en vérifiant si la commande est déjà marquée comme payée.

## Le mettre sur un vrai serveur

`receive` ne comprend que l'en-tête de démonstration ci-dessus. Pour GitHub, Stripe ou un autre émetteur réel, remplace `verify` par la recette ou la bibliothèque officielle de ce fournisseur, sinon chaque livraison authentique sera rejetée. Passe-lui la chaîne de l'en-tête et les octets du corps intacts, avec l'heure actuelle donnée par `int(time.time())`. Ensuite :

- Ne sers qu'en HTTPS, et laisse la vérification des certificats activée chez l'émetteur.
- Charge le secret depuis l'environnement ou un coffre à secrets, jamais depuis le code. Voir [comment stocker ses clés en sécurité](@guide:api-key-safety).
- Limite la taille du corps pendant la lecture, pas après avoir tout chargé en mémoire.
- Remplace l'ensemble et la liste en mémoire par une base de données et une vraie file. Fais réussir ou échouer ensemble « enregistrer l'ID » et « mettre en file », avec une contrainte d'unicité sur l'ID.
- Réponds vite. GitHub attend une réponse 2xx en moins de 10 secondes ; Stripe la demande avant tout traitement lent.
- Ne construis pas un récepteur public sur `http.server` ; sa [documentation](https://docs.python.org/3/library/http.server.html) indique qu'il n'est pas recommandé en production.
- Consigne les rejets avec un motif, mais ni le secret ni la charge utile complète.

Certains frameworks bloquent les requêtes `POST` extérieures avec leur protection contre la falsification de requête intersites (CSRF). Stripe note qu'il faut parfois exempter la route du webhook. Fais-le uniquement pour cette route, et seulement avec la vérification de signature en place.

## Ce qu'une signature valide ne prouve pas

Elle ne rend pas le contenu inoffensif. La note d'un client dans un événement authentique reste un texte écrit par un inconnu. Si tu la transmets à un modèle, renseigne-toi sur l'[injection de prompt](@guide:prompt-injection) et garde les actions risquées derrière un contrôle humain. La [checklist pour un usage sûr de l'IA](@res:safety) offre un second passage utile. Si les données sont personnelles, décide combien de temps tu les conserves et dis-le dans ta notice de confidentialité.

Si tu trouves une erreur dans ce guide, [dis-le-nous](@page:contact).

## Pour aller plus loin

**L'ordre n'est pas garanti.** Stripe indique que les événements peuvent ne pas arriver dans l'ordre où ils ont été générés. Ne laisse pas un événement « créé » en retard écraser un état « payé » plus récent. En cas de doute, récupère l'objet actuel via l'API.

**Des livraisons se perdent.** Le comportement de réessai varie. Stripe documente des réessais automatiques avec backoff exponentiel pendant trois jours au maximum en mode réel (live) ; la page de GitHub te dit de renvoyer les webhooks manqués après une panne. Ne suppose pas que ton fournisseur réessaie tant que tu n'as pas lu sa page. Une tâche périodique de rapprochement qui compare tes enregistrements avec ceux du fournisseur est un filet de sécurité raisonnable.

**Pourquoi HMAC et pas un simple hachage ?** N'importe qui peut hacher un corps. Seul le détenteur du secret peut produire le HMAC correspondant. Cela veut aussi dire que toi, tu pourrais le produire : il prouve donc l'origine entre deux parties, pas auprès d'un tiers.

## Questions fréquentes

### Un jeton secret dans l'URL suffit-il ?

C'est plus faible. Les URL finissent souvent dans des logs et des captures d'écran, et le jeton ne dit rien sur une éventuelle modification du corps. Utilise les signatures quand l'émetteur les propose.

### Et si mon fournisseur ne signe pas ses webhooks ?

Traite l'appel comme un simple indice. Avant d'agir, récupère l'objet réel via l'API du fournisseur avec tes propres identifiants, et restreins l'accès par les autres moyens que le fournisseur documente.

### Pourquoi la vérification échoue-t-elle alors que le secret est bon ?

Vérifie que tu signes les octets bruts, que tu utilises le secret de ce point de terminaison et de ce mode précis, que tu inclus l'horodatage ou le préfixe comme le décrit le fournisseur, et que tu compares de l'hexadécimal avec de l'hexadécimal.

### Puis-je tester sans URL publique ?

Oui. Le script ci-dessus n'en a pas besoin. Pour des événements réels, certains fournisseurs proposent des outils de redirection, comme la Stripe CLI, et des services de tunnel peuvent exposer un port local pour des tests temporaires.
