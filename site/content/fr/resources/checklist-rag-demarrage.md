---
id: rag
title: Construis un mini RAG sur tes propres documents et teste-le
description: Construis un mini RAG en 25 lignes de Python environ, lance un jeu de test de 17 questions et vois où la récupération échoue : 11 questions littérales sur 12 réussies, 0 paraphrase sur 5.
date: 2026-11-22
updated: 2026-12-02
verified: 2026-12-02
format: mini-project
tags: rag | récupération | jeu de test | découpage en chunks | embeddings | évaluation
value: Un moteur de récupération de 25 lignes qui tourne, un jeu de test de 17 questions avec nos vrais résultats, et une méthode pour distinguer les échecs de récupération des échecs de génération.
image: /img/resources/rag-starter-checklist.svg
image_alt: Flux des documents vers les chunks, puis l'index, puis les meilleurs résultats, avec des scores de test de 11 sur 12 pour les questions littérales et de 0 sur 5 pour les paraphrases.
---

Nous avons construit un petit RAG sur trois documents courts et lui avons posé 17 questions. Sur 12 questions qui reprenaient les mots des documents, le bon chunk arrivait en premier 11 fois. Sur 5 questions qui disaient la même chose avec d'autres mots, il arrivait en premier **0 fois**. Cet écart est la vraie leçon du RAG : le pipeline est facile, et c'est le jeu de test qui dit s'il fonctionne.

![Pipeline d'un mini RAG et nos résultats de test|Documents, chunks, index, meilleurs résultats et score sur les 17 questions](/img/resources/rag-starter-checklist.svg)

C'est un mini-projet. Tu vas construire le moteur de récupération, écrire un jeu de test, lire les résultats et décider quoi changer. Si tu veux d'abord le concept, lis [le RAG pour débutants](@guide:rag). Si tu veux un tutoriel complet avec un guide pratique, vois [le tutoriel RAG pas à pas](@guide:rag-hands-on-tutorial).

## Pourquoi commencer par une version minuscule

Le RAG (génération augmentée par récupération) consiste à ceci : avant que le modèle réponde, ton code cherche le texte le plus pertinent et le place dans le prompt. La plupart des échecs se produisent dans cette recherche, pas dans le modèle. Une version minuscule te permet de voir la recherche échouer, sur des données assez petites pour les lire toi-même.

**Notre corpus.** Les trois checklists d'origine de cette famille de ressources (RAG, fenêtre de contexte, prompt caching), telles qu'elles étaient avant cette réécriture. Après découpage aux titres `##` et suppression des sections de moins de 8 mots, nous avions **16 chunks** et environ 450 mots de contenu. C'est petit, mais c'est du vrai texte avec de vrais recoupements entre les sujets (les trois parlent de « prompt », de « question » et de « réponse »), ce qui rend la récupération difficile.

## Étape 1 : décide si tu as vraiment besoin d'un RAG

- **Le matériel est trop volumineux pour être collé dans chaque prompt.** Pourquoi : coller est plus simple et souvent meilleur. Pour vérifier : compte les tokens (environ 100 tokens pour 75 mots anglais, selon [l'article d'aide d'OpenAI](https://help.openai.com/en/articles/4936856-what-are-tokens-and-how-to-count-them)). Si tout tient dans la fenêtre de ton modèle avec de la place pour la réponse, colle tout et arrête-toi là. Voir [prompting, RAG ou fine-tuning](@guide:choose-approach).
- **Un seul cas d'usage, petit et réel.** Pourquoi : « discuter avec tous nos documents » ne se teste pas. Pour vérifier : tu sais écrire 20 questions pour ce cas.
- **Qui peut voir quels documents.** Pourquoi : la récupération ignore les droits d'accès tant que tu ne les ajoutes pas. Pour vérifier : choisis deux utilisateurs aux droits différents et contrôle qu'un chunk issu d'un fichier restreint n'arrive jamais dans le prompt de l'autre.

## Étape 2 : prépare et découpe

Commence par nettoyer : retire les menus, les doublons et les anciennes versions. Découpe ensuite selon les titres et les paragraphes, avec un léger chevauchement si les sections sont longues. Chaque chunk garde son nom de fichier et son titre, pour qu'une réponse puisse le citer. Notre script fait cela en quelques lignes.

```python
import re, math, glob, os, sys
from collections import Counter

STOP = set("the a an of to and or in is it for on do i my are be with that this at as by from".split())
tok = lambda s: [w for w in re.findall(r"[a-z0-9]+", s.lower()) if w not in STOP]

chunks = []
for f in sorted(glob.glob(sys.argv[1] + "/*.md")):
    body = open(f).read().split("---", 2)[2]          # skip front matter
    for sec in re.split(r"\n(?=## )", body):
        sec = sec.strip()
        if len(sec.split()) >= 8:
            chunks.append((os.path.basename(f), sec.splitlines()[0].lstrip("# "), tok(sec)))

N = len(chunks)
df = Counter(w for _, _, d in chunks for w in set(d))

def score(q, d):
    c = Counter(d)
    s = sum((1 + math.log(c[w])) * math.log(1 + N / df[w]) for w in set(q) if w in c)
    return s / math.sqrt(len(d) + 1)

def retrieve(question, k=3):
    q = tok(question)
    ranked = sorted(chunks, key=lambda ch: -score(q, ch[2]))
    return [(f, h) for f, h, _ in ranked[:k]]
```

Nous l'avons lancé le 2026-12-02 avec Python 3. Il note les chunks selon les mots partagés, pondérés par leur rareté (un score de type TF-IDF). Il n'utilise **aucun embedding** : c'est donc un moteur de récupération par mots-clés. C'est voulu : c'est la référence qu'un modèle d'embedding doit battre.

## Étape 3 : calcule les embeddings et stocke-les (la vraie version)

Dans un RAG de production, tu remplaces `score` par ceci : tu calcules une fois l'embedding de chaque chunk avec un seul modèle d'embedding, tu stockes les vecteurs dans un index, tu calcules l'embedding de chaque question avec **le même modèle** et tu prends les chunks les plus proches. Mélanger deux modèles donne des distances sans signification. Pour vérifier : stocke le nom du modèle à côté de l'index et refuse toute requête avec un autre modèle.

## Étape 4 : réponds à partir des passages

Envoie les 3 à 5 meilleurs chunks au modèle avec des consignes strictes. Utilise une recherche hybride (mots-clés plus vecteurs) si des termes exacts, comme des codes produit, comptent. Le prompt :

```text
Answer the question using only the passages below.
If the passages do not contain the answer, say you could not find it.
After each claim, cite the passage number like [2].
```

Pour vérifier : pose une question dont la réponse ne figure pas dans tes documents. La bonne réponse est « je n'ai pas trouvé ». Si le modèle répond quand même, resserre le prompt avant de toucher à autre chose.

## Étape 5 : le jeu de test et nos résultats

Écris 20 questions avec une réponse connue et une source connue. Nous en avons écrit 17 : 12 qui reprennent les mots des documents et 5 paraphrases. Pour chacune, nous avons noté le rang du bon chunk.

| Jeu de questions | Questions | Bon chunk classé 1er | Bon chunk dans le top 3 |
| --- | --- | --- | --- |
| Littérales (mots des documents repris) | 12 | 11 | 12 |
| Paraphrasées (même sens, autres mots) | 5 | 0 | 1 |

Quatre des paraphrases et leur position :

| Question | Bon chunk | Rang obtenu (sur 16) |
| --- | --- | --- |
| Which things get billed against my token budget? | What fills the window | 6 |
| My bill did not drop after the change, what now? | Verify (caching) | 12 |
| How do I stop the bot from making things up? | Prompt for the generation step | 16 |
| Is it safe to ship this to customers? | Launch | 15 |

Rang 16 sur 16 : le bon chunk est arrivé dernier. Ce sont des **problèmes de récupération** : le bon passage n'a jamais atteint le modèle, donc aucun changement de prompt ne peut les corriger. Classe chaque échec comme récupération (mauvais chunks) ou génération (bons chunks, mauvaise réponse). La solution dépend de la cause.

**Réserve.** Nous avons écrit les 12 questions littérales après avoir lu les chunks, donc ce score est optimiste. De vrais utilisateurs ressemblent plus aux paraphrases.

## Étape 6 : change une seule chose à la fois

Les prochaines expériences, dans cet ordre, chacune relancée sur les mêmes 17 questions :

1. Remplace le score par mots-clés par des embeddings. Les paraphrases devraient s'améliorer.
2. Ajoute une recherche hybride, pour que les termes exacts correspondent encore.
3. Essaie plusieurs tailles de chunk. Trop petit perd du contexte ; trop grand dilue la correspondance.
4. Ajoute un re-ranker sur les 10 premiers pour choisir les 3 meilleurs.
5. Seulement ensuite, modifie le prompt.

Si un changement aide un jeu et pénalise l'autre, garde l'ancien réglage. Si tu changes deux choses à la fois, tu ne sauras pas laquelle a marché.

## Avant le lancement

Montre les sources aux utilisateurs, donne-leur un moyen de signaler une mauvaise réponse, retire ou étiquette les anciennes versions de documents, et vérifie la politique de confidentialité de chaque fournisseur concerné. La checklist imprimable ci-dessous contient la liste complète.

## Erreurs courantes

- Tester avec des questions copiées dans les documents, puis se fier au score.
- Changer le découpage et le prompt dans la même exécution.
- Laisser d'anciennes versions de documents dans l'index.
- Cacher les sources : sans citation, personne ne peut vérifier une réponse.
- Sauter le test « introuvable », si bien que le bot invente des réponses.

## Pour aller plus loin

**Métriques.** Les chiffres ci-dessus sont un taux de réussite à k (le bon chunk est-il dans les k premiers). Quand plusieurs chunks sont pertinents par question, ajoute le rappel à k et un score qui tient compte du rang. Garde-les séparés de la qualité des réponses, qui demande une notation humaine ou par grille.

**Récupération contextuelle.** L'[article d'Anthropic sur la récupération contextuelle](https://www.anthropic.com/news/contextual-retrieval) décrit l'ajout d'un court contexte propre à chaque chunk avant le calcul de l'embedding, pour réduire les échecs dus au contexte perdu. Teste-le sur ton propre jeu ; ne suppose pas que les gains se transfèrent.

**Sécurité.** Le texte récupéré est une entrée non fiable. Un document peut contenir des consignes destinées au modèle, et les chunks issus de fichiers restreints doivent être filtrés avant d'arriver dans le prompt.

**Quand ce conseil ne s'applique pas :** Si tes données tiennent dans la fenêtre, si tu as besoin de réponses exactes d'une base de données (utilise SQL), ou si tu as besoin d'une nouvelle compétence plutôt que de nouveaux faits, le RAG est probablement le mauvais outil.

## Questions fréquentes

### De combien de questions de test ai-je besoin ?

Commence par 20 : assez pour voir une tendance, assez peu pour les noter à la main. Ajoute ensuite à ce jeu chaque échec réel d'un utilisateur.

### Un moteur de récupération par mots-clés est-il du « vrai » RAG ?

L'étape de récupération peut être par mots-clés, vectorielle ou hybride. Notre version par mots-clés est une référence à battre, pas une recommandation.

### Pourquoi la récupération a-t-elle échoué alors que la réponse était dans les documents ?

La question et le passage partagent le sens, mais pas les mots. Les embeddings, la recherche hybride et de meilleurs titres de chunks aident en général. Mesure plutôt que de deviner.

### Ai-je besoin d'une base de données vectorielle ?

Pour quelques centaines de chunks, un fichier et un index en mémoire suffisent. Passe à une base de données vectorielle quand la taille ou la vitesse t'y obligent.

### Le RAG peut-il supprimer complètement les hallucinations ?

Non. Il les réduit en donnant des sources au modèle, mais le modèle peut encore mal lire les passages. Les citations permettent aux lecteurs de vérifier. Voir [les hallucinations de l'IA expliquées](@guide:hallucination).

## Sources

Dernière vérification : 2026-12-02.

- [Lewis et al., Retrieval-Augmented Generation for Knowledge-Intensive NLP Tasks](https://arxiv.org/abs/2005.11401)
- [Anthropic : Introducing Contextual Retrieval](https://www.anthropic.com/news/contextual-retrieval)
- [Documentation de l'API OpenAI : vector embeddings](https://developers.openai.com/api/docs/guides/embeddings)
- [OpenAI : What are tokens and how to count them](https://help.openai.com/en/articles/4936856-what-are-tokens-and-how-to-count-them)

Nos chiffres de test viennent de notre propre exécution du script ci-dessus le 2026-12-02. Ils ne valent que pour ce tout petit corpus.

## À lire aussi

- [Le RAG pour débutants : les questions d'un sceptique](@guide:rag)
- [Tutoriel RAG pas à pas](@guide:rag-hands-on-tutorial)
- [Prompting, RAG ou fine-tuning](@guide:choose-approach)
- [La fenêtre de contexte expliquée](@guide:context)
- [Dépannage de la fenêtre de contexte](@res:context)

## Checklist à imprimer {#print}

### Décider

- [ ] Le matériel est trop volumineux pour être collé dans chaque prompt.
- [ ] J'ai choisi un cas d'usage petit et réel (par exemple une FAQ ou un manuel).
- [ ] Je sais qui peut voir quels documents (règles d'accès).

### Préparer la connaissance

- [ ] Documents rassemblés et nettoyés (menus et doublons retirés).
- [ ] Découpage en chunks selon les titres et les paragraphes, avec un léger chevauchement.
- [ ] Chaque chunk garde son titre et sa source pour pouvoir être cité.
- [ ] Embeddings créés avec un seul modèle d'embedding, utilisé pour les chunks comme pour les questions.
- [ ] Chunks et embeddings stockés dans un index (base de données vectorielle ou base classique avec recherche vectorielle).

### Répondre

- [ ] L'embedding de la question est calculé avec le même modèle.
- [ ] 3 à 5 meilleurs chunks récupérés (essaie la recherche hybride pour les termes exacts).
- [ ] Le prompt dit : réponds uniquement à partir des passages, cite [n], dis si tu n'as pas trouvé.

### Tester

- [ ] 20 questions de test avec des réponses connues et des pages sources.
- [ ] Chaque résultat noté correct, partiellement correct ou faux.
- [ ] Pour chaque échec, j'ai noté : problème de récupération ou problème de génération.
- [ ] Je change une seule chose à la fois : taille des chunks, recherche hybride, re-ranking, prompt.

### Lancer

- [ ] Les sources sont visibles pour les utilisateurs.
- [ ] Il existe un moyen de signaler une mauvaise réponse.
- [ ] Les anciennes versions de documents sont retirées ou étiquetées.
- [ ] Les politiques de confidentialité de tous les fournisseurs concernés sont vérifiées.
