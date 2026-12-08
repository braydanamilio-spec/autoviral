---
id: agent-cost
title: Coût d'un agent IA : pourquoi il grimpe et comment l'estimer
description: Une formule et un script Python pour chiffrer une exécution d'agent selon le nombre d'étapes, aux tarifs de l'API Claude, avec et sans cache.
order: 202
category: agents-tools
tags: agent IA|coût d'API|prompt caching
tagkeys: ai-agent|cost|prompt-caching
flow: Compter les tokens fixes>Compter les tokens par étape>Choisir le nombre d'étapes>Chiffrer avec et sans cache>Poser des limites
glance: Cause première=l'historique est renvoyé à chaque étape|20 étapes=595 000 tokens d'entrée (hypothèse)|Premier remède=plafonner les étapes
anchors: coût d'un agent IA|combien coûte un agent IA|calculateur de coût de l'API Claude|économies avec le prompt caching
sources: Tarifs de l'API Claude|https://platform.claude.com/docs/en/about-claude/pricing;;Claude : prompt caching|https://platform.claude.com/docs/en/build-with-claude/prompt-caching;;Claude : utilisation d'outils|https://platform.claude.com/docs/en/agents-and-tools/tool-use/overview;;Claude : comptage des tokens|https://platform.claude.com/docs/en/build-with-claude/token-counting
related: agents, caching, claude-api-errors-and-cost, context, tokens
level: Intermédiaire
value: Un modèle de coût exécutable selon le nombre d'étapes, un tableau pour trois modèles Claude avec et sans cache et des leviers classés par effet.
format: experiment
opening: number-from-a-source
date: 2026-12-07
publish_at: 2026-12-07T10:00
verified: 2026-12-06
code_test: run
approved: 2026-12-05 owner standing rule 2026-12-04: web articles publish when QA passes; translation reviewed by a separate AI agent (owner decision 2026-12-05 relayed by coordinating session: no native review)
---

Claude Sonnet 5.5 coûte 2 $ par million de tokens d'entrée et 10 $ par million de tokens de sortie ([page des tarifs](https://platform.claude.com/docs/en/about-claude/pricing), consultée le 2026-12-06). Cela paraît bon marché. Pourtant, une exécution d'agent en 20 étapes, avec les hypothèses ci-dessous, lit **595 000 tokens d'entrée** et coûte environ **1,29 $** sans cache, ou **0,29 $** avec. À cent exécutions par jour, l'écart est d'environ 100 $.

C'est un calcul à partir d'hypothèses explicites, pas une vraie facture. La formule suit, pour y mettre tes propres chiffres. Pour un formulaire rapide, utilise l'[estimateur de coût d'agent](/fr/apps/agent-cost-estimator/).

## Pourquoi la facture croît plus vite que les étapes

L'API ne se souvient pas à ta place. À chaque étape, un [agent](@guide:agents) renvoie le prompt système, les définitions d'outils et tous les appels et résultats précédents. L'étape 20 paie pour tout ce qui vient des 19 précédentes.

Soit `S` la partie fixe, `H` ce que chaque étape ajoute à l'historique et `n` le nombre d'étapes. Total des tokens d'entrée :

```text
n × S + H × n × (n − 1) / 2
```

Le second terme croît avec le carré. Avec `S` = 6 000 et `H` = 2 500 : 5 étapes lisent 55 000 tokens, 20 étapes en lisent 595 000, 40 étapes 2 190 000. Passer de 20 à 40 étapes multiplie l'entrée par environ 3,7.

## Les hypothèses

| Paramètre | Valeur | D'où vient ton vrai chiffre |
| --- | --- | --- |
| Prompt système et outils | 6 000 tokens | [Comptage des tokens](https://platform.claude.com/docs/en/build-with-claude/token-counting) avant l'envoi |
| Résultat d'outil par étape | 2 000 tokens | Comptage des tokens, ou la hausse de l'entrée totale entre deux étapes moins la sortie précédente |
| Sortie par étape | 500 tokens | Le champ `usage` |
| Cache | Écritures de 5 minutes, chaque étape en moins de 5 minutes | Champs de lecture et d'écriture du cache dans `usage` |

Les définitions d'outils sont aussi des tokens d'entrée. La page des tarifs mentionne en plus un prompt système d'utilisation d'outils ajouté par l'API, par exemple 286 tokens sur Sonnet 5.5 avec `auto`. Nous le comptons dans les 6 000.

## Les tarifs utilisés ici

En USD par million de tokens, d'après la [page des tarifs d'Anthropic](https://platform.claude.com/docs/en/about-claude/pricing) au 2026-12-06 :

| Modèle | Entrée | Écriture en cache 5 minutes | Lecture du cache | Sortie |
| --- | --- | --- | --- | --- |
| Claude Haiku 5.5 (prompts jusqu'à 100 000 tokens) | 0,10 | 0,125 | 0,01 | 0,50 |
| Claude Sonnet 5.5 | 2 | 2,50 | 0,10 | 10 |
| Claude Opus 5.5 | 4 | 5 | 0,20 | 20 |

Les lectures du cache coûtent 0,05 fois le prix d'entrée sur Sonnet 5.5 et Opus 5.5, et 0,1 fois sur Haiku 5.5, comme l'indique la page des tarifs. Haiku 5.5 a un palier supérieur pour les prompts de plus de 100 000 tokens (0,50 $ en entrée, 2,50 $ en sortie). Une longue exécution d'agent peut facilement le franchir.

## Fais le calcul

Enregistre sous `agent_cost.py`, modifie `SYSTEM`, `PER_STEP`, `OUT` et les nombres d'étapes dans la boucle `(5, 20, 40)`, puis lance `python3 agent_cost.py`.

```python
PRICES = {  # USD per 1M tokens: input, 5-minute cache write, cache read, output
    "Claude Haiku 5.5": (0.10, 0.125, 0.01, 0.50),
    "Claude Sonnet 5.5": (2.00, 2.50, 0.10, 10.00),
    "Claude Opus 5.5": (4.00, 5.00, 0.20, 20.00),
}

SYSTEM, PER_STEP, OUT = 6000, 2000, 500

def run(model, steps, system=SYSTEM, per_step=PER_STEP, out=OUT, cache=False):
    price_in, price_write, price_read, price_out = PRICES[model]
    total = tokens_in = 0
    history = 0
    for step in range(steps):
        prompt = system + history
        tokens_in += prompt
        if not cache:
            total += prompt * price_in
        else:
            new = prompt if step == 0 else per_step + out
            total += new * price_write + (prompt - new) * price_read
        total += out * price_out
        history += out + per_step
    return total / 1_000_000, tokens_in

for model in PRICES:
    for steps in (5, 20, 40):
        plain, tokens = run(model, steps)
        cached, _ = run(model, steps, cache=True)
        if model == "Claude Haiku 5.5" and SYSTEM + (steps - 1) * (PER_STEP + OUT) > 100_000:
            print(f"{model:18} {steps:2} steps: prompt passes 100k tokens, higher Haiku tier applies")
            continue
        print(f"{model:18} {steps:2} steps: {tokens:>9,} input tokens  no cache ${plain:.4f}  cache ${cached:.4f}")
```

Notre sortie, en USD par exécution :

| Modèle | 5 étapes | 20 étapes | 40 étapes |
| --- | --- | --- | --- |
| Haiku 5.5, sans cache / avec cache | 0,0067 / 0,0036 | 0,0645 / 0,0171 | plus de 100 000 tokens, autre palier |
| Sonnet 5.5, sans cache / avec cache | 0,135 / 0,069 | 1,290 / 0,288 | 4,580 / 0,667 |
| Opus 5.5, sans cache / avec cache | 0,270 / 0,138 | 2,580 / 0,576 | 9,160 / 1,335 |

Sur Sonnet 5.5 à 40 étapes, le cache revient près de 7 fois moins cher. À 5 étapes, seulement 2 fois environ, car il y a peu à relire.

## Les leviers, dans l'ordre

1. **Plafonne les étapes.** Mets `max_steps` dans ta boucle. Cela arrête un agent bloqué.
2. **Active le [prompt caching](@guide:caching).** Garde le début du prompt inchangé : un horodatage en tête des instructions suffit à le casser. Consulte la [documentation](https://platform.claude.com/docs/en/build-with-claude/prompt-caching) pour la longueur minimale et la durée de vie.
3. **Élague les résultats d'outils.** Renvoie les 20 lignes utiles, pas le fichier entier. `H` est dans le terme au carré.
4. **Résume l'historique ancien** quand la [fenêtre de contexte](@guide:context) se remplit, en acceptant que le cache soit ensuite réécrit.
5. **Adapte le modèle à la tâche.** Classification ou extraction peuvent aller vers un modèle moins cher, une fois la qualité mesurée. Reste ensuite à choisir le bon modèle.

Vérification rapide du levier 3 avec la formule : réduire les résultats d'outils de 2 000 à 500 tokens sur 20 étapes fait passer l'entrée de 595 000 à 310 000, presque la moitié.

## Mesure avant de t'y fier

Chaque réponse de l'API contient un champ `usage`. Journalise pour chaque exécution : étapes, tokens d'entrée, écritures en cache, lectures du cache, tokens de sortie. Si les lectures du cache restent à zéro dès la deuxième étape, le cache ne fonctionne pas.

Compare l'estimation aux journaux après 20 à 50 exécutions réelles. La dispersion compte plus que la moyenne : quelques exécutions de 60 étapes peuvent représenter l'essentiel de la facture.

## Pour aller plus loin

Ce calcul laisse des éléments de côté : les écritures en cache d'1 heure coûtent plus cher et les outils côté serveur ajoutent des frais (la page des tarifs indique la recherche web à 10 $ les 1 000 recherches, plus les tokens). Il y a aussi les nouvelles tentatives après erreur et les [tokens de réflexion](https://platform.claude.com/docs/en/build-with-claude/thinking). Ceux-ci sont activés par défaut sur ces trois modèles et facturés comme sortie (les 500 tokens de sortie par étape doivent les inclure). Si l'intervalle entre deux étapes dépasse la durée de vie du cache, tu paies une nouvelle écriture.

Pour continuer : [ce que sont les tokens](@guide:tokens), [as-tu besoin d'un agent](@guide:agents) et le [calculateur de prompt caching](/fr/apps/prompt-caching-calculator/).

## Questions fréquentes

### Les agents d'une application par abonnement coûtent-ils de la même façon ?

Non. Cet article chiffre l'API facturée au token. Les abonnements ont leurs propres limites et règles.

### Qu'est-ce qui pèse le plus, l'entrée ou la sortie ?

La sortie coûte 5 fois plus par token sur les modèles ci-dessus, mais un agent à plusieurs étapes lit énormément. Dans l'exécution Sonnet de 20 étapes sans cache, l'entrée vaut 1,19 $ et la sortie 0,10 $.

### Le cache dégrade-t-il les réponses ?

Le cache réutilise du texte de prompt déjà traité et ne change pas ce que tu envoies. Le travail consiste à garder le préfixe identique.

### Comment éviter une facture surprise ?

Fixe des limites d'étapes et de tokens dans le code, un plafond de dépenses dans la console de l'API, et une alerte quand une exécution dépasse le seuil de ton choix.
