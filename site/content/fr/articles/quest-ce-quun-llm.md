---
id: llm-explained
title: C'est quoi un LLM ? Les grands modèles de langage
description: C'est quoi un LLM ? Découvre simplement comment un grand modèle de langage prédit le mot suivant, apprend à partir de textes et écrit essais et code.
date: 2026-12-31
publish_at: 2026-12-31T10:00
order: 113
category: basics
tags: c'est quoi un LLM|grands modèles de langage|comment fonctionne l'IA
tagkeys: llm|language-models|how-ai-works
flow: Le texte devient des tokens>Le modèle prédit le token suivant>On répète de nombreuses fois>L'entraînement façonne les prédictions>Outils et vérifications
glance: Principe central=prédire le token suivant|Appris à partir de=d'énormes quantités de texte|Limite principale=fluide ne veut pas dire vrai
anchors: c'est quoi un LLM|grand modèle de langage|LLM expliqué|comment fonctionnent les LLM|grands modèles de langage
sources: Vaswani et al., Attention Is All You Need (arXiv)|https://arxiv.org/abs/1706.03762;;Ouyang et al., Training language models to follow instructions with human feedback (arXiv)|https://arxiv.org/abs/2203.02155;;Google for Developers: Machine Learning Crash Course|https://developers.google.com/machine-learning/crash-course;;Anthropic: prompting best practices|https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices
related: tokens, context, hallucination, prompts
level: Débutant
verified: 2026-12-02
value: Une démonstration exécutable de 15 lignes sur la température et softmax qui rend concret l'échantillonnage du token suivant, plus un tableau pour décider quand le bon outil est un LLM, un moteur de recherche ou du code classique.
format: explainer-deep
opening: question
approved: 2026-12-05 owner standing rule 2026-12-04: web articles publish when QA passes; translation reviewed by a separate AI agent (owner decision 2026-12-05 relayed by coordinating session: no native review)
---

Si un grand modèle de langage ne fait que deviner le mot suivant, comment peut-il écrire toute une dissertation ? La réponse honnête est que « deviner le mot suivant » est un travail bien plus riche qu'il n'y paraît, et ce guide explique **ce qu'est un LLM** en démontant la machine couche par couche. Un LLM (*large language model*), ou grand modèle de langage, est la technologie derrière ChatGPT, Claude, Gemini et bien d'autres assistants. Tu n'as pas besoin de mathématiques, mais nous allons jusqu'à une démonstration que tu peux exécuter.

## Une analogie : une saisie semi-automatique qui aurait lu une bibliothèque

Imagine la barre de suggestions au-dessus du clavier de ton téléphone. Après « à plus » elle propose trois mots. Imagine maintenant une version entraînée non pas sur tes messages, mais sur une énorme collection de livres, d'articles, de code et de conversations, et entraînée à suivre des consignes plutôt qu'à simplement continuer des phrases. Donne-lui « Le chat s'est assis sur le » et elle privilégiera « tapis » ou « sol ». Donne-lui un paragraphe, demande-lui de continuer, et elle choisit le morceau suivant, encore et encore.

L'analogie a des limites, et nous les signalons au fil du texte. Le clavier d'un téléphone regarde le dernier mot ou les deux derniers. Un LLM regarde tout ce que contient la conversation jusqu'ici. C'est de cette différence que naît la dissertation.

## Toute la machine en un schéma

```text
ton texte
   |
   v
[ 1. Tokeniseur ]   "The cat sat" -> [The][ cat][ sat]  -> des nombres
   |
   v
[ 2. Transformer ]  de nombreuses couches ; l'attention décide quels
   |                tokens précédents comptent pour le suivant
   v
[ 3. Scores ]       un score par token suivant possible
   |
   v
[ 4. Échantillonnage ] softmax -> probabilités -> en choisir un (température)
   |
   v
nouveau token --> ajouté au texte --> retour à l'étape 1 (répéter)
```

Chaque réponse est cette boucle exécutée de nombreuses fois. L'entraînement décide des nombres à l'intérieur de l'étape 2. Tout le reste est de la comptabilité.

## À l'intérieur, couche par couche

### Les tokens : ce que le modèle lit vraiment

Les modèles ne lisent pas les mots comme toi. Le texte est découpé en **tokens** : parfois un mot entier, parfois un morceau de mot, un signe de ponctuation ou une espace. Chaque token devient une liste de nombres. Les limites, la vitesse et la facturation se comptent généralement en tokens, pas en mots. Notre guide sur [les tokens](@guide:tokens) donne des exemples, et l'[aide-mémoire gratuit sur les tokens](@res:tokens) t'aide à estimer coûts et limites.

### L'attention : comment un pronom retrouve son nom

L'invention clé est le **transformer**, présenté dans l'article de 2017 [Attention Is All You Need](https://arxiv.org/abs/1706.03762). Son mécanisme d'attention permet au modèle d'évaluer quels tokens précédents comptent le plus pour le suivant. Dans « Le trophée ne rentrait pas dans la valise parce qu'il était trop grand », l'attention aide à relier « il » à « trophée », et non à « valise ». Empiler de nombreuses couches de ce type permet au modèle de garder le fil d'une dissertation sur plusieurs paragraphes. C'est la partie que l'analogie du clavier ne peut pas expliquer.

### L'entraînement : d'où viennent les nombres

L'entraînement se déroule par étapes, et les détails diffèrent d'une entreprise à l'autre.

| Étape | Ce qui se passe | Effet |
| --- | --- | --- |
| Pré-entraînement | Lit un très grand volume de texte et apprend à prédire les tokens suivants | Maîtrise de la langue, connaissances étendues |
| Réglage sur des consignes | Entraîné sur des exemples de questions et de bonnes réponses | Suit les demandes au lieu de seulement continuer le texte |
| Entraînement par retours | Des retours humains ou automatisés classent les réponses ; le modèle est poussé vers les préférées | Plus utile, plus sûr, mieux présenté |
| Évaluation | Des équipes testent les erreurs, les biais et les détournements | Corrections et nouvelles versions |

L'article sur l'[entraînement de modèles de langage à suivre des instructions avec des retours humains](https://arxiv.org/abs/2203.02155) décrit une manière influente de mener l'étape des retours. Le [Machine Learning Crash Course](https://developers.google.com/machine-learning/crash-course) gratuit de Google est une suite bien structurée.

### Pourquoi une dissertation émerge

Pour bien prédire le token suivant sur des milliards de phrases, un modèle doit assimiler la grammaire, le style, les faits courants, la structure des argumentations et la mise en forme du code. Une dissertation n'est pas planifiée comme le ferait un humain. Elle émerge de milliers de choix bien informés du token suivant, chacun conditionné par tout ce qui précède. Cela explique aussi pourquoi un modèle peut commencer une phrase avec assurance et s'enfermer dans une impasse : il ne connaît pas toujours la fin quand il écrit le début.

## Vois l'échantillonnage de tes propres yeux

Le modèle produit un score (un *logit*) pour chaque token suivant possible. Une fonction softmax transforme les scores en probabilités, et la température les remet à l'échelle avant qu'un token soit choisi. Ceci fonctionne avec n'importe quel Python 3. Les scores sont inventés pour l'illustration, ils ne viennent pas d'un modèle réel :

```python
import math, random

def softmax(logits, temperature=1.0):
    scaled = [x / temperature for x in logits]
    m = max(scaled)                      # subtract max for numeric stability
    exps = [math.exp(x - m) for x in scaled]
    total = sum(exps)
    return [e / total for e in exps]

tokens = ["mat", "floor", "sofa", "democracy"]
logits = [4.0, 3.0, 2.5, -2.0]          # made-up scores
for t in (0.2, 1.0, 2.0):
    print(t, [f"{w}:{p:.2f}" for w, p in zip(tokens, softmax(logits, t))])
print(random.choices(tokens, weights=softmax(logits, 1.0))[0])
```

À la température 0,2, « mat » obtient environ 0,99 ; à 2,0, il tombe à environ 0,47 et les mots improbables gagnent du terrain. Une température basse rend la sortie plus stable, une température élevée plus variée. Même avec des réglages très bas, les modèles hébergés ne sont souvent pas parfaitement reproductibles : ne construis donc pas un test qui exige deux fois un texte identique. Notre [guide des prompts](@guide:prompts) montre comment expérimenter ces réglages, et les [bonnes pratiques de prompting d'Anthropic](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices) couvrent le côté consignes.

## Là où l'analogie casse : les limites et le bon outil

**Ce qu'un LLM n'est pas.** Ce n'est pas un moteur de recherche : sauf s'il est relié à un outil de recherche ou de documents, il génère du texte à partir de motifs au lieu de consulter des sources. Ce n'est pas une base de données de faits : il stocke des régularités statistiques, il peut donc mélanger ou inventer des détails. Et son aisance est une qualité de l'écriture, pas une garantie d'exactitude.

**Pourquoi il invente.** Le but est une suite plausible : quand l'information fiable manque, le texte le plus plausible peut être faux. C'est plus probable avec les faits obscurs, les événements récents, les citations exactes, les nombres et les références. Voir [les hallucinations de l'IA](@guide:hallucination).

**La mémoire, c'est la fenêtre de contexte.** Le modèle ne « voit » que les tokens présents dans sa fenêtre : tes messages, ses réponses et les éventuels fichiers ou résultats d'outils. Il ne garde aucune mémoire cachée des conversations passées, sauf si une fonction de mémoire est activée. Voir le [guide de la fenêtre de contexte](@guide:context).

**Coût et limites des connaissances.** Dans la conception standard du transformer, le travail d'attention croît plus vite que linéairement avec la longueur de l'entrée ; c'est l'une des raisons pour lesquelles les longues entrées coûtent plus cher et sont plus lentes. Les fournisseurs facturent au token et publient leurs tarifs en vigueur. Le modèle ignore aussi tout ce qui suit la fin de ses données d'entraînement, sauf si un outil le lui apporte.

| Tâche | Meilleur choix | Pourquoi |
| --- | --- | --- |
| Rédiger, reformuler, résumer un texte fourni | LLM | La langue est son point fort |
| Chercher un fait actuel | Moteur de recherche, ou un LLM avec recherche | Il faut des sources fraîches et citables |
| Arithmétique exacte, dates, comptages | Code ou calculatrice | Déterministe et testable |
| Réponses tirées de tes documents | LLM avec recherche documentaire | On lui donne le bon texte à lire |

Les bons réflexes découlent du mécanisme : sois précis (voir [mieux écrire ses prompts](@guide:prompts) et le guide de l'ingénierie de prompts), fournis le texte source quand les faits comptent, vérifie les noms, les nombres, les dates et les citations, et traite la première réponse comme un brouillon. Notre liste des meilleurs outils d'IA gratuits montre en quoi les assistants diffèrent.

**Quand ce conseil ne s'applique pas :** l'image « prédire le token suivant » est exacte pour le mécanisme central, mais les produits réels ajoutent des étapes d'entraînement, des outils, de la recherche et parfois des étapes de raisonnement supplémentaires. Pour ces systèmes, « il ne fait que deviner le mot suivant » minimise ce que fait le produit entier, tandis que « il comprend » l'exagère. La taille des modèles n'est souvent pas publiée : méfie-toi de tout nombre unique de paramètres que tu vois cité.

## Entraîne-toi avec les tokens

Le moyen le plus rapide de sentir comment marche un LLM est d'observer les tokens et le contexte en pratique. Ouvre notre [aide-mémoire gratuit sur les tokens](@res:tokens), essaie l'un de tes propres prompts et vois comment un message plus long occupe davantage la fenêtre. Une fois que tu l'as vu, la prédiction du token suivant cesse d'être une abstraction.

## À retenir

- Un LLM est un grand modèle de langage entraîné à prédire le token suivant d'un texte.
- L'attention portée aux tokens précédents, répétée en boucle, est ce qui transforme la prédiction en dissertations, en code et en conversation.
- L'entraînement combine la lecture de grandes quantités de texte, des exemples de consignes et des retours.
- Ce n'est ni un moteur de recherche ni une base de données, et un texte fluide peut quand même être faux.
- Donne du contexte et du texte source, et vérifie les détails importants.

## Questions fréquentes

### Qu'est-ce qu'un LLM, en mots simples ?

Un LLM est un programme informatique entraîné sur une énorme quantité de texte pour prédire ce qui vient ensuite dans une phrase. En le faisant de nombreuses fois, il peut répondre à des questions, résumer, traduire et écrire. Il ne va pas chercher les réponses, sauf s'il est relié à des outils.

### ChatGPT est-il un LLM ?

ChatGPT est un produit de conversation construit sur de grands modèles de langage. Le modèle est le moteur ; l'application ajoute l'interface de discussion, les règles de sécurité et parfois des outils comme la recherche ou la lecture de fichiers. Claude et Gemini fonctionnent de façon semblable.

### Comment les LLM apprennent-ils ?

Ils apprennent d'abord les régularités de la langue en prédisant du texte à partir de très grands jeux de données. Ils sont ensuite réglés avec des exemples de bonnes réponses et avec des retours pour qu'ils suivent les consignes et se montrent plus utiles. Les entreprises emploient des méthodes différentes et publient rarement tous les détails.

### Pourquoi les LLM se trompent-ils sur les faits ?

Ils génèrent un texte plausible au lieu de récupérer des faits vérifiés. Quand l'information est rare, absente ou ambiguë, la suite la plus plausible peut être fausse. Donne au modèle des documents sources et vérifie tout ce qui compte.

### Un LLM pense-t-il ou comprend-il ?

La question est débattue. Il peut accomplir des tâches qui ressemblent à du raisonnement, mais il fonctionne en traitant des nombres appris à partir de textes et peut échouer de façon surprenante. Le plus sûr est de le considérer comme un puissant outil de texte dont tu relis la production, pas comme un esprit infaillible.
