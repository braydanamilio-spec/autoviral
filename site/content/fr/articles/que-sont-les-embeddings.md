---
id: embeddings
title: Les embeddings, c'est quoi ? Une petite recherche par similarité à lancer
seo_title: C'est quoi un embedding ? Recherche par similarité
description: Les embeddings changent un texte en liste de nombres pour comparer le sens. Découvre la similarité cosinus en Python pur, ses limites et comment la tester.
order: 215
category: basics
tags: embeddings|recherche sémantique|similarité cosinus
tagkeys: embeddings|semantic-search|how-ai-works
flow: Texte>Modèle d'embeddings>Vecteur>Comparer les vecteurs>Résultats classés
glance: Embedding=une liste de nombres|Comparer avec=similarité cosinus|Règle=le même modèle pour tous les vecteurs
anchors: c'est quoi les embeddings|les embeddings expliqués|exemple de similarité cosinus|recherche sémantique pour débutants
sources: Cours accéléré de ML de Google : espace d'embeddings|https://developers.google.com/machine-learning/crash-course/embeddings/embedding-space;;Documentation de l'API OpenAI : embeddings vectoriels|https://developers.openai.com/api/docs/guides/embeddings;;Documentation Claude : embeddings|https://platform.claude.com/docs/en/build-with-claude/embeddings;;Sentence Transformers : recherche sémantique|https://www.sbert.net/examples/sentence_transformer/applications/semantic-search/README.html;;Sentence Transformers : modèles préentraînés|https://www.sbert.net/docs/sentence_transformer/pretrained_models.html
related: llm-explained, tokens, rag, rag-hands-on-tutorial
level: Débutant
value: Une expérience exécutable qui oppose des vecteurs de sens à des vecteurs fondés sur l'orthographe seule, montrant pourquoi des mots communs ne sont pas le sens, avec une méthode pour tester un vrai modèle.
format: experiment
opening: definition-contrast
date: 2027-02-03
publish_at: 2027-02-03T10:00
verified: 2026-12-05
code_test: run
approved: 2026-12-05 owner standing rule 2026-12-04: web articles publish when QA passes; translation reviewed by a separate AI agent (owner decision 2026-12-05 relayed by coordinating session: no native review)
---

Un **embedding** est une liste de nombres qui représente un morceau de texte (ou une image, ou un autre élément), produite par un modèle de sorte que les éléments au sens proche reçoivent des listes voisines. Ce n'est ni un résumé ni les mots eux-mêmes. Tu compares deux listes avec un peu d'arithmétique, et le score te dit à quel point le modèle les juge liées. C'est le moteur de la recherche par le sens.

Tout l'intérêt est dans le contraste avec la recherche ordinaire. La recherche par mots-clés demande « ces textes partagent-ils des mots ? ». La recherche par embeddings demande « le modèle a-t-il placé ces textes près l'un de l'autre ? ». « Je n'arrive pas à me connecter » et « Réinitialisez votre mot de passe » ne partagent aucun mot significatif, et pourtant une personne voit le lien immédiatement.

## Une carte, en mots simples

Imagine que tu épingles des phrases sur une carte. Les phrases sur les mots de passe se regroupent dans un coin, celles sur les remboursements dans un autre. Un embedding correspond aux coordonnées d'une épingle. Les vraies cartes ont deux coordonnées ; les embeddings en ont bien davantage, souvent des centaines ou des milliers.

Le [cours accéléré de machine learning de Google](https://developers.google.com/machine-learning/crash-course/embeddings/embedding-space) décrit un embedding comme un vecteur dans un espace d'embeddings, où la distance entre deux éléments peut se lire comme leur similarité relative. Il avertit aussi que les dimensions prises une à une sont rarement aussi compréhensibles que des étiquettes comme « degré de dessert ». Ne t'attends donc pas à ce que la position 17 signifie « argent ».

Les modèles d'embeddings sont des cousins des [grands modèles de langage](@guide:llm-explained), mais la sortie diffère. Un modèle de discussion écrit du texte. Un modèle d'embeddings renvoie des nombres. Les deux lisent d'abord le texte sous forme de [tokens](@guide:tokens).

## À quoi on les utilise

Le [guide des embeddings d'OpenAI](https://developers.openai.com/api/docs/guides/embeddings) cite des usages comme ceux-ci :

| Usage | Question à laquelle il répond |
| --- | --- |
| Recherche | Quels textes sont les plus liés à ma requête ? |
| Regroupement | Quels messages forment des groupes ? |
| Recommandations | Qu'est-ce qui ressemble encore à cet élément ? |
| Détection d'anomalies | Quel élément ne ressemble pas aux autres ? |
| Classification | De quelle étiquette ce texte est-il le plus proche ? |

Les cinq reposent sur le même geste : transformer des choses en vecteurs, puis comparer des distances.

## La similarité cosinus, une fois pour toutes

Le score courant est la **similarité cosinus** : à quel point deux flèches pointent dans la même direction. Multiplie les positions correspondantes, additionne-les, puis divise par les deux longueurs. La même direction donne 1. Un angle droit donne 0. La longueur est ignorée : `[1, 2]` et `[10, 20]` obtiennent donc 1.

Un exemple détaillé avec deux positions : prends `a = [3, 4]` et `b = [4, 3]`. Les produits correspondants valent 12 et 12, soit 24 au total. Chaque flèche a pour longueur 5. Le score est donc 24 divisé par 25, soit 0,96.

OpenAI recommande la similarité cosinus pour ses embeddings et précise qu'ils sont normalisés à la longueur 1 : un simple produit scalaire donne la même valeur. La [documentation de Claude](https://platform.claude.com/docs/en/build-with-claude/embeddings) dit de même à propos des embeddings de Voyage AI et indique qu'Anthropic ne propose pas son propre modèle d'embeddings.

## L'expérience : le sens contre l'orthographe

Voici une minuscule recherche que tu peux lancer avec Python seul. Elle comporte deux parties :

- **Des vecteurs de type « sens »** que j'ai fixés à la main, avec trois positions étiquetées. Aucun modèle ne les a produits. Ils montrent ce qu'un bon modèle d'embeddings cherche à faire.
- **Des vecteurs d'orthographe seule** calculés à partir du texte : le décompte des fragments de trois lettres. Ce sont de vrais calculs, et ils ne savent rien du sens.

Enregistre-le sous `embed_demo.py` et lance `python3 embed_demo.py`.

```python
from math import sqrt

# Hand-made teaching vectors, NOT output of any model. Real embeddings are
# produced by a model, are much longer, and their positions have no labels.
# Positions here: [account access, payment, delivery]
DOCS = {
    "Reset your password from the sign-in page.": [0.9, 0.1, 0.0],
    "Refunds go back to the card you paid with.": [0.1, 0.9, 0.2],
    "Parcels can be tracked with your order code.": [0.0, 0.2, 0.9],
}
QUERIES = {
    "I cannot log in": [0.8, 0.0, 0.1],
    "Where is my package?": [0.1, 0.1, 0.8],
    "I want my money back": [0.0, 0.8, 0.1],
}


def cosine(a, b):
    dot = sum(x * y for x, y in zip(a, b))
    return dot / (sqrt(sum(x * x for x in a)) * sqrt(sum(y * y for y in b)))


def search(vector, index):
    return sorted(((cosine(vector, v), text) for text, v in index.items()), reverse=True)


def trigrams(text):
    """Spelling-only vector: counts of 3-character pieces."""
    t = f"  {text.lower()}  "
    counts = {}
    for i in range(len(t) - 2):
        counts[t[i:i + 3]] = counts.get(t[i:i + 3], 0) + 1
    return counts


def sparse_cosine(a, b):
    keys = sorted(set(a) | set(b))
    return cosine([a.get(k, 0) for k in keys], [b.get(k, 0) for k in keys])


print("meaning-style vectors (hand-made):")
for query, vector in QUERIES.items():
    score, best = search(vector, DOCS)[0]
    print(f"  {query!r} -> {best!r} ({score:.2f})")

print("spelling-only vectors (computed):")
for query in QUERIES:
    ranked = sorted(((sparse_cosine(trigrams(query), trigrams(d)), d) for d in DOCS), reverse=True)
    print(f"  {query!r} -> {ranked[0][1]!r} ({ranked[0][0]:.2f})")

assert round(cosine([1, 0], [0, 1]), 6) == 0
assert round(cosine([1, 2], [10, 20]), 6) == 1
assert search(QUERIES["I cannot log in"], DOCS)[0][1].startswith("Reset")
assert search(QUERIES["Where is my package?"], DOCS)[0][1].startswith("Parcels")
assert search(QUERIES["I want my money back"], DOCS)[0][1].startswith("Refunds")
```

Il affiche :

```text
meaning-style vectors (hand-made):
  'I cannot log in' -> 'Reset your password from the sign-in page.' (0.99)
  'Where is my package?' -> 'Parcels can be tracked with your order code.' (0.99)
  'I want my money back' -> 'Refunds go back to the card you paid with.' (0.99)
spelling-only vectors (computed):
  'I cannot log in' -> 'Parcels can be tracked with your order code.' (0.07)
  'Where is my package?' -> 'Reset your password from the sign-in page.' (0.09)
  'I want my money back' -> 'Refunds go back to the card you paid with.' (0.13)
```

## Ce que montre le résultat

Le premier bloc réussit parce que j'ai écrit la réponse dans les nombres. Cela ne prouve rien sur aucun modèle. Cela montre seulement la mécanique : une fois que les textes liés ont des vecteurs proches, chercher revient à trier par score.

Le second bloc est la vraie leçon. Avec l'orthographe seule, les trois requêtes choisissent la mauvaise phrase, avec des scores proches de zéro. Les paires qui vont ensemble partagent très peu de fragments de trois lettres. Combler cet écart est le travail d'un modèle d'embeddings entraîné : il apprend sur de grandes quantités de texte quelles expressions vont ensemble, si bien que tu n'as pas à étiqueter les positions.

Note aussi que chaque recherche renvoie quelque chose. Même un score de 0,07 produit une « meilleure correspondance ». Un système qui ne dit jamais « rien de pertinent » affichera des absurdités avec assurance. Fixe un score minimal et choisis-le à partir de tes propres questions de test, car les plages de scores diffèrent d'un modèle à l'autre.

## Brancher un vrai modèle

Remplace les vecteurs faits à la main par un appel à un modèle. Tout le reste (`cosine` et `search`) reste. Tu as deux grandes options :

- **Une API hébergée.** Tu envoies du texte et reçois des vecteurs. Vérifie les conditions de traitement des données et les tarifs actuels du fournisseur avant d'envoyer quoi que ce soit de privé.
- **Une bibliothèque locale** comme Sentence Transformers. Sa [page sur la recherche sémantique](https://www.sbert.net/examples/sentence_transformer/applications/semantic-search/README.html) explique comment encoder une collection et une requête dans le même espace. Les fichiers du modèle doivent être téléchargés une fois, et la qualité varie.

Pour les langues autres que l'anglais, cherche un modèle multilingue. La [page des modèles préentraînés](https://www.sbert.net/docs/sentence_transformer/pretrained_models.html) en liste certains qui couvrent le vietnamien parmi de nombreuses langues, et conseille de tester les candidats sur ta propre tâche plutôt que de te fier à un classement.

Une règle ne souffre aucune exception : encode les documents et la requête avec le **même modèle**. Des vecteurs issus de modèles différents vivent sur des cartes différentes. Si tu changes de modèle, recalcule tout.

Certains modèles veulent savoir si un texte est une requête ou un document. La [page de Sentence Transformers](https://www.sbert.net/examples/sentence_transformer/applications/semantic-search/README.html) qualifie d'« asymétrique » la recherche d'une question courte vers un long passage et propose des méthodes distinctes pour la requête et le document. Le paramètre `input_type` de Voyage sert un but similaire.

## Tester avant de faire confiance

Écris 20 requêtes réelles et indique quel texte devrait arriver en premier pour chacune. Lance la recherche et compte combien de fois le bon texte est premier, et combien de fois il figure dans les trois premiers. Ajoute quelques requêtes qui ne devraient correspondre à rien. Compare ensuite deux modèles sur la même liste. C'est la même habitude que pour toute [petite évaluation](@guide:llm-eval).

Lis les échecs. Les causes typiques sont des textes très courts, des textes longs qui mêlent plusieurs sujets, un jargon interne et des codes exacts. Pour des codes comme `ERR-4012`, ajoute en parallèle une recherche classique par mots-clés.

## La place de tout cela dans le RAG

La génération augmentée par récupération utilise la recherche par embeddings pour trouver des passages et les transmet à un modèle de discussion. Cette page s'arrête à l'étape de recherche. Pour la chaîne complète, lis [le RAG pour débutants](@guide:rag), puis construis le [tutoriel RAG pas à pas](@guide:rag-hands-on-tutorial). Si tu n'es pas sûr d'avoir besoin de récupération, compare-la aux autres options : prompting, RAG ou fine-tuning. La [checklist de démarrage RAG](@res:rag) aide à planifier un premier projet.

Beaucoup de projets utiles avec des embeddings n'ont besoin d'aucun modèle de discussion : regrouper des tickets d'assistance, repérer des questions presque en double ou suggérer des articles liés. Chacun produit une liste que tu peux inspecter.

## Pour aller plus loin

**Normalise une fois.** Divise chaque vecteur par sa longueur au moment de le stocker. Ensuite, la similarité cosinus n'est qu'un produit scalaire, moins coûteux.

**Les dimensions coûtent de la mémoire.** Un calcul simple : 100 000 vecteurs fois 1 024 nombres fois 4 octets font environ 410 mégaoctets, avant tout index. Des vecteurs plus courts économisent de la place ; mesure la précision que tu perds. Si tu raccourcis toi-même des vecteurs OpenAI, son guide demande de les normaliser à nouveau.

**Chercher à grande échelle.** Comparer la requête à chaque vecteur est simple et exact. La page de Sentence Transformers suggère cette approche pour des collections allant jusqu'à environ un million d'entrées ; au-delà, regarde les index des plus proches voisins approximatifs, qui échangent un peu de précision contre de la vitesse.

**Similaire ne veut pas dire vrai.** « Le magasin est ouvert dimanche » et « Le magasin est fermé dimanche » parlent de la même chose et peuvent obtenir des scores proches. La similarité n'est ni un accord ni une vérification des faits.

**Les vecteurs stockés sont des données.** Traite-les avec le même soin et les mêmes règles d'accès que le texte dont ils proviennent.

## Les limites de cette page

Les vecteurs fixés à la main n'illustrent que la géométrie. Je n'ai pas lancé ici de vrai modèle d'embeddings : cette page n'affirme donc rien sur la façon dont un modèle note tes phrases. Lance ta propre liste de tests avant de t'appuyer sur l'un d'eux.

## À retenir

- Un embedding est une liste de nombres placée de sorte que les éléments liés soient proches.
- La similarité cosinus compare la direction, pas la longueur.
- Utilise un seul modèle pour les documents et les requêtes.
- Chaque recherche renvoie un premier résultat : fixe et teste un seuil.
- Similaire ne signifie pas correct.

## Questions fréquentes

### Un embedding est-il la même chose qu'un token ?

Non. Un token est un morceau de texte que le modèle lit. Un embedding est un vecteur qui décrit un élément, qui peut être une phrase ou un document entier.

### Ai-je besoin d'une base de données vectorielle ?

Pas pour une petite collection. Une liste en mémoire et la fonction `search` ci-dessus suffisent pour apprendre et tester.

### Peut-on retrouver le texte à partir d'un embedding ?

Un embedding n'est pas conçu pour être décodé, mais ne le considère pas comme anonyme. Protège-le comme le texte source.

### Pourquoi ma meilleure correspondance est-elle fausse ?

Souvent le morceau de texte couvre plusieurs sujets, le modèle est faible dans ta langue, ou la requête utilise un code exact. Examine les échecs et ajoute une recherche par mots-clés là où les termes doivent correspondre exactement.

Ensuite : [comment le RAG utilise cette recherche](@guide:rag).
