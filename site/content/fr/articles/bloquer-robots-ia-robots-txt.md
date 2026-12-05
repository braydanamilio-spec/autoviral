---
id: ai-crawlers
title: Bloquer les robots IA sans quitter la recherche IA
description: Quels robots IA entraînent, lesquels cherchent, un robots.txt à copier et un test Python, car la bibliothèque standard varie selon la version.
order: 201
category: workflows
tags: robots.txt|robots d'IA|SEO
tagkeys: robots-txt|ai-crawlers|seo
flow: Choisir l'objectif>Repérer les noms des robots>Écrire robots.txt>Lancer le test>Lire les journaux du serveur
glance: Entraînement=GPTBot, ClaudeBot|Recherche=OAI-SearchBot, Claude-SearchBot|Ce n'est pas=une barrière de sécurité
anchors: bloquer les robots IA|robots.txt pour les robots IA|bloquer GPTBot|c'est quoi llms.txt
sources: OpenAI : présentation des robots d'exploration|https://developers.openai.com/api/docs/bots;;Anthropic : exploration du web et blocage|https://support.claude.com/en/articles/8896518-does-anthropic-crawl-data-from-the-web-and-how-can-site-owners-block-the-crawler;;Google : robots d'exploration courants|https://developers.google.com/search/docs/crawling-indexing/google-common-crawlers;;Perplexity : robots d'exploration|https://docs.perplexity.ai/guides/bots;;RFC 9309 : protocole d'exclusion des robots|https://www.rfc-editor.org/rfc/rfc9309;;Python : urllib.robotparser|https://docs.python.org/3/library/urllib.robotparser.html;;Google : les fonctionnalités IA et votre site|https://developers.google.com/search/docs/appearance/ai-features;;La proposition llms.txt|https://llmstxt.org/
related: safety, mcp, tokens
level: Beginner
value: Un robots.txt qui sépare robots d'entraînement et robots de recherche, un comparateur RFC 9309 exécutable et une mesure montrant que Python 3.9.6 et 3.15.2 lisent différemment le même fichier.
format: mini-project
opening: question
date: 2026-12-10
publish_at: 2026-12-10T10:00
verified: 2026-12-05
code_test: run
approved: 2026-12-05 owner standing rule 2026-12-04: web articles publish when QA passes; translation reviewed by a separate AI agent (owner decision 2026-12-05 relayed by coordinating session: no native review)
---

Comment garder tes textes hors des données d'entraînement des IA tout en restant cité quand quelqu'un interroge ChatGPT ou Claude ? Réponse courte : dans `robots.txt`, **bloque les robots d'entraînement** (`GPTBot`, `ClaudeBot`, le jeton `Google-Extended`) et **laisse les robots de recherche tranquilles** (`OAI-SearchBot`, `Claude-SearchBot`, `PerplexityBot`). Place ce fichier à la racine de ton domaine :

```text
# Training crawlers: blocked
User-agent: GPTBot
User-agent: ClaudeBot
User-agent: Google-Extended
Disallow: /

# Everyone else, including AI search bots
User-agent: *
Disallow: /private/

Sitemap: https://example.com/sitemap.xml
```

Remplace `/private/` et l'adresse du sitemap par les tiens. Si tu préfères un formulaire, utilise notre [générateur de robots.txt et llms.txt](/fr/apps/llms-txt-robots-generator/).

## Ce que fait chaque robot

Ce tableau résume la documentation de chaque entreprise, lue le 5 décembre 2026. Les noms et les politiques évoluent : ouvre la source avant de modifier un fichier en production.

| Nom dans robots.txt | Entreprise | Usage documenté | Remarque |
| --- | --- | --- | --- |
| `GPTBot` | [OpenAI](https://developers.openai.com/api/docs/bots) | Contenu pouvant servir à l'entraînement | Réglé indépendamment du robot de recherche |
| `OAI-SearchBot` | OpenAI | Afficher des pages dans la recherche ChatGPT | Le refuser te retire des réponses de recherche ; des liens de navigation peuvent subsister |
| `ChatGPT-User` | OpenAI | Requêtes demandées par un utilisateur | robots.txt « peut ne pas s'appliquer » |
| `ClaudeBot` | [Anthropic](https://support.claude.com/en/articles/8896518-does-anthropic-crawl-data-from-the-web-and-how-can-site-owners-block-the-crawler) | Contenu pouvant contribuer à l'entraînement | `Crawl-delay` est pris en charge |
| `Claude-SearchBot` | Anthropic | Améliorer les résultats de recherche | Le bloquer peut réduire la visibilité |
| `Claude-User` | Anthropic | Récupérer des pages pour répondre à un utilisateur | Le bloquer empêche cette récupération |
| `Google-Extended` | [Google](https://developers.google.com/search/docs/crawling-indexing/google-common-crawlers) | Entraîner les futurs modèles Gemini et [grounding dans les produits Gemini](https://developers.google.com/crawling/docs/google-extended) ; aucun effet sur la recherche Google | Pas d'user agent HTTP distinct ; le bloquer peut te retirer comme source dans ces produits |
| `PerplexityBot` | [Perplexity](https://docs.perplexity.ai/guides/bots) | Résultats de recherche Perplexity | Annoncé comme non utilisé pour entraîner des modèles de fondation |
| `Perplexity-User` | Perplexity | Requêtes demandées par un utilisateur | Annoncé comme ignorant généralement robots.txt |

Les lignes sur les requêtes déclenchées par un utilisateur montrent la limite : robots.txt ne garantit pas qu'aucune machine ne lira jamais une page.

## Trois choses que robots.txt ne peut pas faire

- **Ce n'est pas de la sécurité.** La [RFC 9309](https://www.rfc-editor.org/rfc/rfc9309) précise que ces règles ne sont pas une forme d'autorisation d'accès. Le contenu privé se place derrière une connexion.
- **Il ne retire pas de pages de Google.** [Google](https://developers.google.com/search/docs/crawling-indexing/robots/intro) indique qu'une URL bloquée peut quand même être indexée si d'autres la citent. Pour cela, utilise `noindex` ou un mot de passe.
- **Il ne récupère pas les données déjà collectées.** Anthropic décrit le blocage de `ClaudeBot` comme un signal pour exclure le contenu **futur** des jeux d'entraînement.

## Le piège de l'ordre des règles

La RFC 9309 dit que la **règle correspondante la plus longue** l'emporte et que, lorsqu'un `Allow` et un `Disallow` sont équivalents, `Allow` devrait être retenu. Beaucoup supposent que c'est la première ligne qui gagne.

Nous avons passé un même fichier dans `urllib.robotparser`, de la [bibliothèque standard de Python](https://docs.python.org/3/library/urllib.robotparser.html). Ce fichier place `Disallow: /private/` avant `Allow: /private/press/` :

| Python | Un robot de recherche peut-il lire `/private/press/a` ? |
| --- | --- |
| 3.9.6 | Non (la règle la plus haute l'emporte) |
| 3.15.2 | Oui (correspondance la plus longue) |

Nous n'avons testé que ces deux versions, sous macOS. La leçon pratique : ne fais pas confiance à un vérificateur avant de savoir comment il compare les règles. Pour être tranquille avec les deux lectures, place la ligne `Allow` précise **avant** le `Disallow` large.

## Vérifie ton fichier en cinq minutes

Le script ci-dessous n'utilise que la bibliothèque standard. Remplace `ROBOTS` par ton fichier et lance `python3 check_robots.py`. La colonne `rfc` est notre petit comparateur écrit d'après la RFC 9309 (suffisant pour `*` et `$`). La colonne `stdlib` est la réponse de ton Python.

```python
import re
from urllib import robotparser

ROBOTS = """\
User-agent: GPTBot
Disallow: /

User-agent: OAI-SearchBot
User-agent: Claude-SearchBot
User-agent: *
Disallow: /private/
Allow: /private/press/
"""

def groups(text):
    out, agents, rules = [], [], []
    for line in text.splitlines():
        line = line.split("#")[0].strip()
        if ":" not in line:
            continue
        key, value = [x.strip() for x in line.split(":", 1)]
        key = key.lower()
        if key == "user-agent":
            if rules:
                out.append((agents, rules))
                agents, rules = [], []
            agents.append(value.lower())
        elif key in ("allow", "disallow"):
            rules.append((key, value))
    out.append((agents, rules))
    return out

def allowed(text, bot, path):
    g = groups(text)
    rules = [r for a, rs in g if bot.lower() in a for r in rs]
    if not any(bot.lower() in a for a, _ in g):
        rules = [r for a, rs in g if "*" in a for r in rs]
    best = (0, True)
    for kind, pattern in rules:
        if not pattern:
            continue
        regex = re.escape(pattern).replace(r"\*", ".*").replace(r"\$", "$")
        if re.match(regex, path):
            best = max(best, (len(pattern), kind == "allow"))
    return best[1]

def stdlib(text, bot, path):
    p = robotparser.RobotFileParser()
    p.parse(text.splitlines())
    return p.can_fetch(bot, "https://example.com" + path)

for bot in ["GPTBot", "OAI-SearchBot", "Claude-SearchBot", "ClaudeBot", "PerplexityBot"]:
    for path in ["/guide/", "/private/a", "/private/press/a"]:
        print(f"{bot:17} {path:17} rfc={allowed(ROBOTS, bot, path)!s:5} stdlib={stdlib(ROBOTS, bot, path)}")

```

Ce qu'il faut regarder avec le fichier d'exemple (tes valeurs dépendent de tes règles) : `GPTBot` doit afficher `False` pour tous les chemins, et `OAI-SearchBot` doit afficher `True` pour `/guide/`. Si les deux colonnes diffèrent, le résultat dépend de qui lit ton fichier : réordonne les lignes.

Une erreur facile : quand un robot a son propre groupe, il utilise **uniquement** ce groupe et n'ajoute pas les règles de `*`. Dans l'exemple, `GPTBot` est bloqué partout, donc rien n'est perdu. Si tu crées un groupe juste pour ajouter `Crawl-delay`, recopies-y tes lignes `Disallow`.

## As-tu besoin de llms.txt ?

[llms.txt](https://llmstxt.org/) est une **proposition** publiée en septembre 2024 : un fichier Markdown, généralement à la racine du site, avec un titre H1 obligatoire, puis un résumé et des listes de liens facultatifs. Il ne bloque rien.

Pour la recherche Google, la [documentation officielle](https://developers.google.com/search/docs/appearance/ai-features) indique que ces fichiers ne sont pas utilisés et n'aident ni ne pénalisent le classement. Vois-y un supplément pour les outils qui choisissent de le lire, pas une astuce SEO.

## Pour aller plus loin

Après la mise en ligne, ouvre `https://example.com/robots.txt` (avec ton domaine) et vérifie que le serveur renvoie le bon texte. Selon la RFC 9309, les robots ne devraient pas utiliser une copie en cache plus de 24 heures, sauf si le fichier est inaccessible. OpenAI précise que les changements côté recherche prennent environ 24 heures.

Lis ensuite les journaux de ton serveur. Une chaîne user-agent peut être falsifiée : si tu filtres au pare-feu, compare l'adresse IP aux listes publiées par l'entreprise (OpenAI et Perplexity en publient). Anthropic note que le blocage par IP peut ne pas préserver ton refus de façon fiable.

Pour continuer : [utiliser l'IA en sécurité](@guide:safety), [ce que sont les tokens](@guide:tokens), [ce qu'est MCP](@guide:mcp), les réglages de confidentialité de l'IA et [les hallucinations de l'IA](@guide:hallucination).

→ [Faut-il un agent IA ? L'arbre de décision](@guide:agents)

## Questions fréquentes

### Bloquer GPTBot me fait-il perdre du trafic ChatGPT ?

OpenAI documente `GPTBot` et `OAI-SearchBot` comme des réglages indépendants. Bloquer le premier tout en autorisant le second est une configuration valide.

### Bloquer Google-Extended nuit-il au classement Google ?

Google décrit `Google-Extended` comme un jeton de contrôle, distinct de `Googlebot`, qui sert la recherche. Ne bloque pas `Googlebot` si tu veux rester sur Google.

### Et si je veux bloquer tous les robots IA ?

Le tableau ne couvre qu'OpenAI, Anthropic, Google et Perplexity. Ajoute ces noms à un groupe `Disallow: /`, plus ceux que tu trouves dans tes journaux ; robots.txt ne peut pas garantir que tous les robots IA sont bloqués. Tu renonces aux citations dans la recherche IA, et des requêtes déclenchées par des utilisateurs peuvent encore avoir lieu.

### À quelle fréquence revoir le fichier ?

Tous les quelques mois. Les entreprises peuvent ajouter des noms de robots, et un nom que tu n'as pas listé tombe dans le groupe `*`.
