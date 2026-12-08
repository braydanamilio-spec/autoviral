---
id: caching
title: Prompt caching : mini-projet, vois les hits en 45 min
description: Construis un petit script qui prouve que le prompt caching marche : écrire le cache, le relire, le casser exprès, puis calculer ton seuil de rentabilité.
date: 2026-11-20
order: 3
resource: caching
related: tokens, context, claude-code
value: Un calcul de seuil de rentabilité fondé sur les multiplicateurs de prix publiés, un extrait cache_control correct et un pas-à-pas de débogage du taux de hits.
verified: 2026-12-06
sources: Anthropic, Prompt caching|https://platform.claude.com/docs/en/build-with-claude/prompt-caching;;OpenAI, Prompt caching|https://developers.openai.com/api/docs/guides/prompt-caching;;Google Gemini API, Context caching|https://aistudio.google.com/docs/caching;;Anthropic, Context windows|https://platform.claude.com/docs/en/build-with-claude/context-windows
format: mini-project
opening: quote-from-docs
---

La documentation du prompt caching d'Anthropic dit en substance (notre paraphrase) que le fournisseur peut réutiliser un préfixe de ton prompt déjà stocké au lieu de le retraiter, et que le rapport d'usage indique combien a été écrit et combien a été lu. Les guides d'OpenAI et de Google décrivent la même idée avec leurs propres détails. On hoche la tête en lisant cela. Voir les chiffres bouger sur son propre écran est bien plus convaincant.

Dans ce mini-projet, tu écris un petit script Python, tu le lances quatre fois, et tu observes le cache s'écrire, servir, se casser, puis se reconstruire. Compte 30 à 45 minutes et quelques centimes d'usage d'API. Il te faut une clé d'API Anthropic dans l'environnement et Python 3. Si tu n'utilises que des applications de chat, tu ne contrôles pas le caching (les outils peuvent l'utiliser en coulisses), mais le modèle mental ci-dessous t'aide quand même à structurer tes longs prompts.

## Pourquoi s'y mettre : le problème en un paragraphe

Un modèle de langage relit toute son entrée à chaque requête. Imagine un bot de support avec 6 000 tokens d'instructions et une question client de 50 tokens. Sans caching, chacune des mille questions quotidiennes fait traiter environ 6 050 tokens, dont 99 % sont identiques. L'entrée est facturée au [token](@guide:tokens), et une longue entrée prend aussi plus de temps. Avec le caching, le fournisseur garde pour une durée limitée l'état traité du **début** de ton prompt. Si la requête suivante commence par exactement le même texte, il recharge cet état et ne traite que la nouvelle partie. La réponse est de même nature : le caching change le traitement et la facturation de l'entrée, pas le comportement du modèle.

## Jalon 0 : préparer l'environnement (5 minutes)

```
pip install anthropic
export ANTHROPIC_API_KEY="ta clé"   # ne la colle jamais dans du code ni dans un chat
```

Choisis un nom de modèle actuel dans la liste des modèles d'Anthropic et garde-le sous la main. Nous utilisons un espace réservé exprès, car les noms de modèles changent.

**Résultat attendu :** `python -c "import anthropic"` n'affiche rien et se termine sans erreur.

## Jalon 1 : fabriquer un préfixe assez long (5 minutes)

Les fournisseurs exigent une longueur minimale avant d'appliquer le caching. Anthropic indique des minimums de 512 à 4 096 tokens selon le modèle ; en dessous, le prompt est traité sans cache et sans erreur. Rends donc la partie stable nettement longue. Enregistre ceci sous `cache_test.py` :

```python
import sys, time
import anthropic

client = anthropic.Anthropic()  # lit ANTHROPIC_API_KEY dans l'environnement
MODEL = "MODEL_ID_HERE"         # espace réservé : choisis un modèle actuel

PHRASE = "Les remboursements sont examinés par l'équipe support dans le délai prévu à la section quatre. "
STABLE = "Tu es un assistant de support. Suis cette politique.\n" + PHRASE * 400   # long, ne change jamais

def ask(question, prefix=STABLE):
    resp = client.messages.create(
        model=MODEL,
        max_tokens=100,
        system=[{
            "type": "text",
            "text": prefix,
            "cache_control": {"type": "ephemeral"},   # point d'arrêt après ce bloc
        }],
        messages=[{"role": "user", "content": question}],
    )
    u = resp.usage
    print("créés :", u.cache_creation_input_tokens or 0,
          "| lus :", u.cache_read_input_tokens or 0,
          "| hors cache :", u.input_tokens)

mode = sys.argv[1]
if mode == "a":
    ask("Résume la politique en une phrase.")
elif mode == "b":
    ask("Comment s'appelle le délai d'examen ?")
elif mode == "c":   # casse le préfixe exprès
    ask("Résume la politique en une phrase.", prefix=f"Heure : {time.time()}\n" + STABLE)
```

**Résultat attendu :** le fichier s'exécute sans erreur de syntaxe. Remplace `MODEL_ID_HERE` avant l'étape suivante.

## Jalon 2 : écrire le cache (5 minutes)

Lance `python cache_test.py a`.

**Résultat attendu :** `créés` est un grand nombre (la taille de ton préfixe), `lus` vaut 0 et `hors cache` est petit (seulement ta question). D'après la documentation, l'entrée totale est la somme des tokens lus, créés et hors cache. L'écriture peut coûter un peu plus que l'entrée normale : c'est le ticket d'entrée.

## Jalon 3 : toucher le cache (5 minutes)

Dans les cinq minutes, lance `python cache_test.py b`. La question change, le préfixe reste identique.

**Résultat attendu :** `lus` est désormais à peu près égal au `créés` précédent, `créés` vaut 0 et `hors cache` reste petit. C'est un cache hit : tu as payé le tarif réduit de lecture pour la longue partie.

## Jalon 4 : le casser exprès (5 minutes)

Lance `python cache_test.py c`. Un horodatage qui change est placé tout en haut.

**Résultat attendu :** `lus` retombe à 0 et `créés` redevient grand. Une infime modification au début invalide tout ce qui suit, car la correspondance doit se faire depuis le début et être identique au caractère près (un préfixe).

L'ordre compte, voici donc la disposition à garder dans tes vrais projets :

```
[ stable ]    instructions système
[ stable ]    documents de référence
[ stable ]    exemples
[ variable ]  la question en cours de l'utilisateur
```

Autres causes courantes de rupture du cache : un prénom d'utilisateur ou un identifiant aléatoire en haut, des exemples ou des outils réordonnés d'une requête à l'autre, de menues retouches des instructions, et un élément changeant au milieu (tout ce qui suit la première différence est recalculé).

## Jalon 5 : calculer ton seuil de rentabilité (5 à 10 minutes)

Avec les multiplicateurs publiés par Anthropic, vérifiés le 2026-12-06 (écriture 1,25x pour la durée de vie par défaut de 5 minutes, 2x pour l'option d'1 heure, lecture 0,1x pour la plupart des modèles ; la documentation indique des multiplicateurs de lecture plus bas pour certains modèles récents, 0,05x pour Opus 5.5 et Sonnet 5.5, donc utilise la ligne de ton modèle), le coût, exprimé en taille du préfixe fois prix de base de l'entrée, est :

| Requêtes dans la durée de vie du cache (N) | Sans caching | Avec caching |
| --- | --- | --- |
| 1 | 1 | 1,25 |
| 2 | 2 | 1,35 |
| 10 | 10 | 2,15 |

La formule est `1,25 + 0,1 x (N - 1)`, en supposant que chaque requête tombe sur le cache. Pour un prompt ponctuel, le caching perd. Si les requêtes arrivent à plus de 5 minutes d'écart, chacune repaie l'écriture, et l'option d'1 heure peut mieux convenir. Refais le calcul avec la grille tarifaire actuelle de ton fournisseur. Les autres fournisseurs diffèrent : le [guide d'OpenAI](https://developers.openai.com/api/docs/guides/prompt-caching) indique que le caching est activé par défaut sur les modèles compatibles et remise l'entrée en cache jusqu'à 95 % selon le modèle, et la [documentation Gemini](https://aistudio.google.com/docs/caching) décrit un cache implicite (sans surcoût d'écriture) et un cache explicite que tu gères toi-même.

**Résultat attendu :** une valeur de N à partir de laquelle le caching devient gagnant pour ton propre trafic.

## « Ça n'a pas marché » : le pas-à-pas de dépannage

Si `lus` reste à 0 alors que tu attends des hits, procède dans cet ordre :

1. Le préfixe dépasse-t-il la longueur minimale du modèle ? Un prompt trop court n'est pas mis en cache, sans message. Ajoute des phrases répétées et réessaie.
2. Compare les 500 premiers caractères de deux requêtes. Horodatages et identifiants sont les coupables habituels.
3. Les définitions d'outils ou leur ordre changent-ils entre deux appels ?
4. Le délai entre les deux appels dépasse-t-il la durée de vie du cache ? Lance a puis b à la suite.
5. Le bloc `cache_control` est-il sur le dernier bloc stable, et le nom du modèle est-il identique aux deux appels ?
6. Chez OpenAI, lis `cached_tokens` dans les détails d'usage et envisage une `prompt_cache_key` stable ; les clés influencent le routage mais ne garantissent pas un hit.

## Pour aller plus loin

**Où se place le caching.** Le caching est un levier de coût parmi d'autres. Des prompts plus courts économisent des tokens de toute nature, des modèles plus petits baissent le prix par token, le [RAG](@guide:rag) évite d'envoyer des documents entiers, et résumer l'historique allège les longues conversations. Une architecture courante associe un prompt système mis en cache (voir nos [bases du prompt](@guide:prompts)), de la récupération pour les documents pertinents et un court résumé des tours précédents. Les tokens en cache occupent toujours la fenêtre : le caching change ce que tu paies, pas le fait qu'ils comptent. Voir notre guide sur la [fenêtre de contexte](@guide:context).

**Durée de vie et limites.** L'état stocké est temporaire, souvent quelques minutes, et rafraîchi à chaque réutilisation. Les fournisseurs limitent aussi le nombre de points de cache que tu peux marquer. Durées et minimums changent souvent : lis la documentation actuelle de ton modèle.

**Du caching que tu utilises déjà.** De nombreux assistants de programmation s'appuient sur le caching en coulisses pour que les longues sessions restent abordables. Garder une description de projet stable au début du contexte les aide à la réutiliser. Notre [guide de Claude Code](@guide:claude-code) explique comment fichiers de projet et sessions s'articulent.

**Sécurité et confidentialité.** Un contenu mis en cache reste ta donnée. Lis les conditions de conservation des données du fournisseur, et ne mets jamais de secrets propres à un utilisateur dans un préfixe partagé.

**Quand ce conseil ne s'applique pas :** les applications à faible volume, les prompts sous le minimum et le trafic dilué sur des heures en tireront peu de bénéfice. Les utilisateurs d'applications de chat ne contrôlent rien de tout cela. Nos chiffres viennent de multiplicateurs publiés et d'un script illustratif ; nous n'avons pas mesuré la latence : mesure la tienne.

## À retenir

- Le prompt caching réutilise la forme traitée d'un préfixe de prompt identique.
- Il réduit coût et latence pour du contenu répété, pas pour des prompts ponctuels.
- Mets le contenu stable d'abord et le contenu variable à la fin.
- Ne te fie pas aux prix ni aux durées d'un article : consulte la documentation actuelle du fournisseur.
- Vérifie avec les chiffres d'usage que les hits ont bien lieu, comme aux jalons 2 à 4.

Récupère la [checklist gratuite du prompt caching](@res:caching) ci-dessous pour auditer tes propres prompts avant de les mettre en production.

## Sources

Dernière vérification : 2026-12-06.

- [Anthropic : Prompt caching](https://platform.claude.com/docs/en/build-with-claude/prompt-caching)
- [OpenAI : Prompt caching](https://developers.openai.com/api/docs/guides/prompt-caching)
- [Google Gemini API : Context caching](https://aistudio.google.com/docs/caching)
- [Anthropic : Context windows](https://platform.claude.com/docs/en/build-with-claude/context-windows)

## Questions fréquentes

### Le prompt caching change-t-il les réponses que j'obtiens ?

Non. Il change le traitement et la facturation de l'entrée, pas ce qu'on demande au modèle. La qualité de sortie n'est pas censée être affectée.

### Combien de temps un prompt en cache est-il conservé ?

Cela varie selon le fournisseur et les réglages. Beaucoup de caches durent quelques minutes et sont rafraîchis à chaque usage, et certains fournisseurs offrent des durées plus longues. Consulte la documentation pour les chiffres exacts.

### Faut-il être développeur pour en profiter ?

Le contrôle direct passe par l'accès à l'API. Les non-développeurs en profitent indirectement, car de nombreux produits d'IA utilisent le caching en interne.

### Le caching, c'est le modèle qui se souvient de moi ?

Non. C'est une optimisation de performance temporaire sur du texte identique, pas une mémoire de toi ni de tes conversations passées.

### Qu'est-ce qui casse un cache hit ?

Toute modification du préfixe : formulation différente, contenu réordonné, nouvel horodatage, autre modèle ou autre liste d'outils. Garde le début du prompt stable.
