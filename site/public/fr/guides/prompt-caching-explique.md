# Prompt caching expliqué : payer moins le texte répété

> Le prompt caching permet de réutiliser le texte répété d'une requête IA pour réduire coût et latence. Voici comment structurer tes prompts.

Si tu développes avec des API d'IA, ou si tu utilises des outils qui reposent dessus, tu as sans doute remarqué que la plupart des requêtes répètent le même gros bloc de texte : de longues instructions, un guide de style, un résumé de code, un document de référence. Tu paies pour traiter ce texte identique encore et encore. Le **prompt caching** est une fonctionnalité que plusieurs fournisseurs proposent pour que la partie répétée soit réutilisée au lieu d'être recalculée, ce qui peut réduire à la fois le coût et le temps d'attente.

Ce guide explique l'idée sans supposer que tu sois développeur, puis montre ce qui change si tu en es un.

## Le problème que résout le prompt caching

Un modèle de langage lit l'intégralité de son entrée à chaque requête. Imagine un bot de support dont les instructions font 6 000 tokens, suivies d'une question client de 50 tokens. Sans cache, chacune des mille questions quotidiennes oblige le modèle à traiter environ 6 050 tokens, dont 99 % sont identiques à chaque fois.

Cette répétition coûte de l'argent, car l'entrée est facturée au [token](https://aistepguide.com/fr/guides/quest-ce-quun-token-ia/), et elle coûte du temps, car traiter une longue entrée prend plus longtemps qu'en traiter une courte.

## Ce que fait vraiment le prompt caching

Quand le fournisseur traite ton prompt, il construit une représentation interne de ce texte. Avec le caching, il peut **conserver cet état déjà calculé pour le début de ton prompt** pendant une courte période. Si ta requête suivante commence exactement par le même texte, le fournisseur recharge l'état stocké au lieu de le recalculer, et ne traite que la partie nouvelle.

Points essentiels :

- La correspondance doit se faire au **début** du prompt et être **identique**, caractère pour caractère. On parle de correspondance de préfixe.
- L'état stocké est temporaire. Les fournisseurs le gardent pendant une durée limitée, souvent quelques minutes, et prolongent ce délai à chaque réutilisation. Les durées exactes varient et peuvent être configurables : lis la documentation.
- La réponse que tu obtiens est du même type que celle que tu aurais sans cache. Le caching optimise la façon dont l'entrée est traitée, il ne modifie pas le comportement du modèle.

## Comment fonctionne généralement la tarification

Les tarifs changent, prends donc ce qui suit comme un schéma général et confirme les chiffres sur la page de prix de ton fournisseur.

- La [documentation du prompt caching d'Anthropic](https://platform.claude.com/docs/en/build-with-claude/prompt-caching) décrit une **majoration à l'écriture** d'un préfixe (1,25 fois le prix d'entrée de base pour la durée de vie par défaut de 5 minutes, 2 fois pour l'option d'1 heure) et un **prix bien plus bas à la lecture** (0,1 fois par défaut, moins sur certains modèles), constats du 2026-12-02.
- Le [guide du prompt caching d'OpenAI](https://developers.openai.com/api/docs/guides/prompt-caching) indique que le caching est activé par défaut sur les modèles compatibles et réduit le prix de l'entrée mise en cache, jusqu'à 95 % selon le modèle.
- La [documentation de caching de Gemini](https://aistudio.google.com/docs/caching) distingue le caching implicite (actif par défaut, sans majoration à l'écriture) et le caching explicite que tu gères toi-même, avec des tarifs réduits en cas de succès de cache.

Comme l'écriture peut coûter un peu plus, le caching devient rentable quand le même préfixe est réutilisé plusieurs fois pendant la durée de vie du cache. Pour un prompt envoyé une seule fois, il n'apporte rien.

## Quand le prompt caching vaut le coup

Bons candidats :

1. **Les longs prompts système** partagés par tous les utilisateurs : politiques, guides de ton, descriptions d'outils.
2. **Les documents de référence** sur lesquels on pose de nombreuses questions : un manuel, un contrat, un article de recherche.
3. **Les exemples few-shot**, ces échantillons d'entrées et de sorties que tu inclus pour enseigner un format.
4. **Les conversations multi-tours et les agents**, où le début de la conversation est répété à chaque tour.
5. **Les grandes bases de code ou de connaissances** fournies comme contexte à un assistant de programmation.

Mauvais candidats : les prompts courts, ceux qui changent complètement à chaque requête, et les tâches ponctuelles.

## Comment structurer tes prompts pour le caching

Comme seul un **préfixe** identique peut être réutilisé, l'ordre compte.

**Mets le contenu stable en premier et le contenu variable en dernier.**

```
[ stable ] instructions système
[ stable ] documents de référence
[ stable ] exemples
[ variable ] la question en cours de l'utilisateur
```

Erreurs courantes qui cassent le cache :

- Placer un horodatage, un prénom d'utilisateur ou un identifiant aléatoire tout en haut du prompt.
- Réordonner les exemples ou les outils d'une requête à l'autre.
- Faire de minuscules retouches aux instructions, qui modifient le préfixe et créent une nouvelle entrée de cache.
- Insérer un élément variable au milieu en espérant que le texte qui suit soit réutilisé. Tout ce qui suit la première différence est recalculé.

## Longueur minimale et autres limites

Les fournisseurs exigent en général une longueur minimale de prompt avant que le caching s'applique, et ce minimum varie selon le fournisseur et le modèle. Les prompts très courts ne sont tout simplement pas mis en cache. Les fournisseurs limitent aussi le nombre de points de cache que tu peux marquer et la durée de vie des entrées. Vérifie toujours la documentation actuelle du modèle que tu utilises, car ces détails sont mis à jour fréquemment.

## Le caching dans les outils que tu utilises déjà

Tu n'as pas besoin d'appeler une API pour en profiter. De nombreux assistants de programmation et outils de chat utilisent le caching en coulisses pour que les longues conversations et les gros contextes de projet restent abordables et réactifs. Même dans ce cas, tes habitudes comptent : garder une description de projet stable au début de ton contexte, et éviter de la retoucher inutilement, aide ces systèmes à réutiliser ce qu'ils ont déjà traité. Si tu utilises un assistant comme Claude Code, notre [guide pour débutants](https://aistepguide.com/fr/guides/claude-code-guide-debutant/) explique comment les fichiers de projet et les sessions s'articulent avec tout cela.

## Prompt caching et autres moyens d'économiser

| Technique | Ce qu'elle économise | Contrepartie |
| --- | --- | --- |
| Prompt caching | Coût et temps de l'entrée répétée | Exige des préfixes stables, stockage temporaire |
| Prompts plus courts | Des tokens de toute sorte | Moins de détails pour le modèle |
| Modèles plus petits | Prix par token | Qualité parfois moindre sur les tâches difficiles |
| [RAG](https://aistepguide.com/fr/guides/rag-pour-debutants/) | Évite d'envoyer des documents entiers | Demande une mise en place de la récupération |
| Résumer l'historique | Tokens dans les longues conversations | Une partie du détail se perd |

Ces approches se combinent bien. Une architecture courante associe un prompt système mis en cache (voir nos [bases du prompt](https://aistepguide.com/fr/guides/mieux-ecrire-ses-prompts/)), de la récupération pour les documents pertinents et un court résumé des tours précédents.

## Comment vérifier que ça marche

Si tu utilises une API, lis les informations de consommation renvoyées avec chaque réponse. Les fournisseurs indiquent combien de tokens d'entrée ont été écrits dans le cache, lus depuis le cache et traités normalement. Si le chiffre de « lecture » reste à zéro alors que tu attends des succès, ton préfixe change probablement d'une requête à l'autre, ou le prompt est plus court que le minimum.

## Aller plus loin

**Calcul du seuil de rentabilité.** Hypothèses : cache par défaut d'Anthropic de 5 minutes, écriture à 1,25 fois et lecture à 0,1 fois le prix d'entrée de base (certains modèles lisent moins cher), un préfixe de P tokens, N requêtes dans la durée de vie du cache, chacune avec un succès de cache. Coût en unités de P x prix de base : sans cache, N ; avec cache, 1,25 + 0,1 x (N - 1). Pour N = 2, cela donne 1,35 contre 2. Pour N = 10, 2,15 contre 10. Pour N = 1, le cache coûte 1,25 contre 1 : il perd. Si les requêtes arrivent à plus de 5 minutes d'écart, chacune repaie l'écriture, et l'option d'1 heure (écriture à 2 fois) peut mieux convenir. Refais ce calcul avec la grille tarifaire actuelle de ton fournisseur.

**Exemple à copier (API Messages d'Anthropic, SDK Python ; vérifie dans la documentation actuelle les noms et versions de modèles).**

```python
import anthropic

client = anthropic.Anthropic()  # lit ANTHROPIC_API_KEY dans l'environnement
resp = client.messages.create(
    model="MODEL_ID_HERE",  # à remplacer : choisis un modèle actuel
    max_tokens=300,
    system=[{
        "type": "text",
        "text": LONG_STABLE_INSTRUCTIONS,           # ton préfixe stable
        "cache_control": {"type": "ephemeral"},     # point de coupure après ce bloc
    }],
    messages=[{"role": "user", "content": "La question qui change va ici"}],
)
print(resp.usage.cache_creation_input_tokens, resp.usage.cache_read_input_tokens, resp.usage.input_tokens)
```

Lance-le deux fois en moins de cinq minutes. Le premier appel doit indiquer des tokens de création de cache, le second des tokens de lecture. D'après la documentation, l'entrée totale est la somme des tokens lus, créés et non mis en cache.

**Procédure quand les succès restent à zéro :**

1. Le préfixe dépasse-t-il la longueur minimale du modèle ? Anthropic indique des minimums de 512 à 4 096 tokens selon le modèle, et les prompts plus courts sont traités sans cache, sans erreur.
2. Compare les 500 premiers caractères de deux requêtes. Horodatages et identifiants sont les coupables habituels.
3. Les définitions d'outils ou leur ordre changent-elles ?
4. Plus que la durée de vie du cache s'est-il écoulé entre deux appels ?
5. Chez OpenAI, lis `cached_tokens` dans le détail de consommation et envisage une `prompt_cache_key` stable ; les clés influencent le routage mais ne garantissent pas un succès.

**Sécurité et confidentialité.** Le contenu mis en cache reste ta donnée. Lis les conditions de conservation des données du fournisseur, et ne mets jamais de secrets propres à un utilisateur dans un préfixe partagé.

**Quand ce conseil ne s'applique PAS.** Les applications à faible volume, les prompts sous le minimum et le trafic étalé sur des heures en tireront peu de bénéfice. Les utilisateurs d'applications de chat ne contrôlent rien de tout cela. Pour savoir où se placent les tokens en cache par rapport à la fenêtre, vois notre guide sur la [fenêtre de contexte](https://aistepguide.com/fr/guides/fenetre-de-contexte-expliquee/).

## À retenir

- Le prompt caching réutilise la forme déjà traitée d'un préfixe de prompt identique.
- Il réduit le coût et la latence du contenu répété, pas ceux des prompts ponctuels.
- Mets le contenu stable en premier, le contenu variable en dernier.
- Ne te fie pas aux prix ou aux durées exacts d'un article : consulte la documentation actuelle du fournisseur.
- Vérifie dans les rapports de consommation que les succès de cache ont bien lieu.

Récupère la [checklist gratuite du prompt caching](https://aistepguide.com/fr/resources/checklist-prompt-caching/) ci-dessous pour auditer tes propres prompts avant de les mettre en production.

**Sources (vérifiées le 2026-12-02)**

- [Anthropic : Prompt caching](https://platform.claude.com/docs/en/build-with-claude/prompt-caching)
- [OpenAI : Prompt caching](https://developers.openai.com/api/docs/guides/prompt-caching)
- [Google Gemini API : Context caching](https://aistudio.google.com/docs/caching)
- [Anthropic : Context windows](https://platform.claude.com/docs/en/build-with-claude/context-windows)

## Questions fréquentes

### Le prompt caching change-t-il les réponses que j'obtiens ?

Non. Il change la façon dont l'entrée est traitée et facturée, pas ce qu'on demande au modèle. La qualité de la sortie n'est pas censée en être affectée.

### Combien de temps un prompt mis en cache reste-t-il disponible ?

Cela varie selon le fournisseur et les réglages. Beaucoup de caches durent quelques minutes et sont prolongés à chaque utilisation, et certains fournisseurs proposent des durées plus longues. Consulte la documentation pour les chiffres exacts.

### Faut-il être développeur pour l'utiliser ?

Le contrôle direct passe par l'accès à l'API. Les non-développeurs en profitent indirectement, car de nombreux produits d'IA utilisent le caching en interne.

### Le caching, c'est le modèle qui se souvient de moi ?

Non. Le caching est une optimisation de performance temporaire sur du texte identique. Ce n'est pas une mémoire de toi ni de tes conversations passées.

### Qu'est-ce qui empêche un succès de cache ?

Toute modification du préfixe : une formulation différente, un contenu réordonné, un nouvel horodatage, ou un autre modèle ou une autre liste d'outils. Garde le début du prompt stable.

---
AI Step Guide · https://aistepguide.com/fr/guides/prompt-caching-explique/
