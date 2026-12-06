---
id: rag-hands-on-tutorial
title: Tutoriel RAG pas à pas : fais lire ton manuel à l'IA
description: Tutoriel RAG pas à pas : découpe ton manuel en passages, crée des embeddings, récupère-les et laisse l'IA répondre avec tes documents et sources.
date: 2026-12-29
publish_at: 2026-12-29T10:00
order: 111
category: agents-tools
tags: tutoriel RAG|embeddings|base de connaissances
tagkeys: rag-tutorial|embeddings|knowledge-base
flow: Rassembler les documents>Découper en passages>Vectoriser et stocker>Récupérer les meilleurs>Répondre avec les sources
glance: Idée centrale=Récupérer d'abord, répondre ensuite|Le plus difficile=De bons passages et des documents propres|Contrôle de sécurité=Citer et vérifier les sources
anchors: tutoriel RAG|RAG pas à pas|construire un système RAG|comment faire du RAG|tutoriel génération augmentée par récupération
sources: Lewis et al., Retrieval-Augmented Generation for Knowledge-Intensive NLP Tasks (arXiv)|https://arxiv.org/abs/2005.11401;;Anthropic : Introducing Contextual Retrieval|https://www.anthropic.com/news/contextual-retrieval;;Documentation de l'API OpenAI : embeddings vectoriels|https://developers.openai.com/api/docs/guides/embeddings;;Anthropic : bonnes pratiques de prompting|https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices
code_test: run
code_data: handbook.md
related: rag, context, embeddings, mcp-server-tutorial, hallucination
level: Intermédiaire
verified: 2026-12-02
value: Un script exécutable et sans dépendances de découpage et de récupération, avec un banc d'essai recall@k, un tableau de décision pour le découpage et la récupération et les failles de sécurité (injection de prompt, contrôle d'accès) que la plupart des tutoriels oublient.
format: mini-project
opening: quote-from-docs
approved: 2026-12-05 owner standing rule 2026-12-04: web articles publish when QA passes; translation reviewed by a separate AI agent (owner decision 2026-12-05 relayed by coordinating session: no native review)
---

L'article de recherche qui a donné son nom au RAG, de [Lewis et ses collègues](https://arxiv.org/abs/2005.11401), associe un générateur de texte préentraîné à une mémoire de documents consultable, de sorte que le modèle peut chercher des informations au lieu de se reposer uniquement sur ce qu'il a mémorisé (c'est notre paraphrase du résumé de l'article). Voilà toute l'idée de la génération augmentée par récupération, et tu peux en construire une miniature qui fonctionne en moins d'une heure. Ce **tutoriel RAG pas à pas** est un mini-projet : cinq jalons, chacun avec un résultat que tu peux vérifier.

Si tu veux d'abord le concept, lis notre [explication du RAG pour débutants](@guide:rag).

## Ce que tu vas construire et ce qu'il te faut

Tu vas construire un petit assistant qui répond à des questions sur un manuel du personnel et cite la section utilisée. Il comporte deux phases : l'**indexation** (découper le document en passages, transformer chacun en une empreinte numérique appelée embedding, les stocker) et la **réponse** (vectoriser la question, trouver les passages les plus proches, les coller dans le prompt et dire au modèle de répondre uniquement à partir d'eux).

Il te faut Python 3 (bibliothèque standard seulement), un éditeur de texte et éventuellement un assistant conversationnel où coller le prompt final. Durée : 30 à 60 minutes. L'étape d'embedding de ce projet est un substitut jouet de type sac de mots, pour que tout fonctionne hors ligne ; le jalon 5 montre où se branche un vrai modèle d'embeddings. Si tu doutes que le RAG soit le bon outil, vois la note « quand ce conseil ne s'applique pas » vers la fin.

Tout ce qui suit a été exécuté par nous dans un environnement Python 3 le 2026-12-02. Les sorties montrées sont ce que nous avons observé sur le petit fichier d'exemple, pas des affirmations sur tes documents.

## Les jalons

### Jalon 1 : créer un petit fichier source propre

Enregistre ceci sous `handbook.md`. C'est un manuel d'exemple inventé, rédigé en anglais pour ce tutoriel :

```text
# Annual leave
Full-time staff get 25 days of paid annual leave per year. Request leave in the HR portal at least 14 days before the first day off. Leave of more than 10 days in a row needs written approval from your department head.

# Remote work
Staff may work from home up to 3 days per week. Core hours are 10:00 to 15:00 local time. Agree your home days with your manager each quarter.

# Expenses
Submit expense claims within 30 days of purchase, with a receipt. Purchases above 200 euros need approval from your manager before you buy. Meals while travelling are reimbursed up to 40 euros per day.

# Security
Use the company password manager. Report a lost laptop to the IT desk within 2 hours. Never paste customer data into public AI tools.
```

Résultat attendu : un fichier de quatre sections. Avec tes propres documents, garde les titres (ils portent du sens), supprime les doublons et les anciennes versions, convertis les scans en vrai texte par OCR et note le nom du fichier, la section et la date pour les citations. Vérifie d'abord la confidentialité ; vois [utiliser l'IA en sécurité](@guide:safety).

### Jalon 2 : découper selon les titres

Enregistre ceci sous `rag.py`. Il découpe selon les titres markdown, puis en fenêtres de mots qui se chevauchent, et conserve le titre comme métadonnée :

```python
import math, re
from collections import Counter

def chunk(text, max_words=120, overlap=20):
    out = []
    for section in re.split(r"\n(?=#{1,3} )", text):
        title = section.splitlines()[0].lstrip("# ").strip() if section.strip() else ""
        words = section.split()
        for i in range(0, max(len(words), 1), max_words - overlap):
            piece = " ".join(words[i:i + max_words])
            if piece:
                out.append({"heading": title, "text": piece})
            if i + max_words >= len(words):
                break
    return out

def embed(texts):  # TODO: swap for a real embedding model
    return [Counter(re.findall(r"[a-z0-9]+", t.lower())) for t in texts]

def cosine(a, b):
    dot = sum(a[w] * b[w] for w in a if w in b)
    na = math.sqrt(sum(v * v for v in a.values()))
    nb = math.sqrt(sum(v * v for v in b.values()))
    return dot / (na * nb) if na and nb else 0.0

def search(question, chunks, vectors, k=3):
    q = embed([question])[0]
    return sorted(range(len(chunks)), key=lambda i: cosine(q, vectors[i]), reverse=True)[:k]

def recall_at_k(tests, chunks, vectors, k=3):
    """tests = [(question, expected_heading), ...]"""
    hits = sum(any(chunks[i]["heading"] == want for i in search(q, chunks, vectors, k))
               for q, want in tests)
    return hits / len(tests)
```

Ajoute ceci à la fin, puis lance `python3 rag.py` :

```python
chunks = chunk(open("handbook.md").read())
vectors = embed([c["text"] for c in chunks])
print(len(chunks), "chunks:", [c["heading"] for c in chunks])
```

Résultat attendu (ce que nous avons vu) : `4 chunks: ['Annual leave', 'Remote work', 'Expenses', 'Security']`. Chaque section fait moins de 120 mots, d'où un passage chacune. Sur de longues sections, tu verrais plusieurs passages par titre.

### Jalon 3 : chercher et lire le premier résultat

Ajoute à la fin du fichier :

```python
q = "How many days can I work from home?"
for i in search(q, chunks, vectors, 2):
    print("[%s] %s" % (chunks[i]["heading"], chunks[i]["text"]))
```

Résultat attendu (ce que nous avons vu) : la première ligne commence par `[Remote work]` et contient « up to 3 days per week ». Le deuxième résultat était `[Annual leave]`, rappel que le rang 2 est souvent du bruit.

### Jalon 4 : tester en sceptique

C'est à la récupération que la plupart des systèmes RAG échouent, alors mesure-la avant de toucher au prompt. Ajoute des questions dont tu connais la section source :

```python
tests = [
    ("How many days of annual leave do I get?", "Annual leave"),
    ("How far ahead must I request holiday?", "Annual leave"),
    ("How many days can I work from home?", "Remote work"),
    ("What is the limit for meals on a business trip?", "Expenses"),
    ("Who do I tell if I lose my laptop?", "Security"),
]
print("recall@1", recall_at_k(tests, chunks, vectors, 1))
print("recall@3", recall_at_k(tests, chunks, vectors, 3))
```

Résultat attendu (ce que nous avons vu) : `recall@1 0.8` et `recall@3 1.0`. Une question a manqué le rang 1 : celle sur les repas est allée vers « Security », parce que l'embedding jouet rapproche les mots communs et que « meals », « business » et « trip » n'apparaissent pas dans le texte d'Expenses, qui dit « travelling ». Ce raté est la leçon, pas un bogue dans ta copie. Un vrai modèle d'embeddings saisit le sens et devrait mieux s'en sortir ; mesure pour le savoir au lieu de le supposer. Utilise 15 à 30 vraies questions sur tes propres documents, dont certaines sans aucune réponse. Vérifie la récupération, la fidélité, les refus, les citations et la façon dont tu mettras l'index à jour quand une règle change.

### Jalon 5 : assembler le prompt de réponse

Colle les meilleurs passages dans ce modèle et envoie-le à n'importe quel assistant. Notre [guide pour rédiger des prompts](@guide:prompts) et le guide d'ingénierie de prompts expliquent le rôle de chaque partie, tout comme les [bonnes pratiques de prompting d'Anthropic](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices) :

```text
You are an assistant for our staff handbook. Answer the question using only the
excerpts below. If the answer is not in the excerpts, say "I could not find this
in the handbook." After each claim, cite the source in brackets with section name.

Excerpts:
[Remote work] Staff may work from home up to 3 days per week. ...

Question: How many days can I work from home?
```

Résultat attendu : une réponse du type « Up to 3 days per week [Remote work] ». Pose ensuite une question que le manuel ne couvre pas, par exemple la politique de congé parental. Attendu : la phrase de refus. Si le modèle répond de mémoire, durcis la consigne « uniquement les extraits ». Pour aller plus loin, remplace `embed` par un appel à un vrai modèle d'embeddings ; utilise le même modèle pour les passages et les questions, note son nom et revectorise tout si tu en changes. Le [guide des embeddings d'OpenAI](https://developers.openai.com/api/docs/guides/embeddings) est une référence lisible.

## Ça n'a pas marché

| Symptôme | Cause probable | À essayer |
| --- | --- | --- |
| Bon document, mauvais paragraphe | Passages trop grands | Des passages plus petits suivant les titres |
| Réponse coupée en pleine idée | Passages trop petits, sans chevauchement | Plus de chevauchement, garder le titre dans le passage |
| Rate les codes et termes exacts | Les embeddings les estompent | Ajouter une recherche par mots-clés (hybride) |
| Le bon passage classé 6e | Classement faible | Reranking, ou augmenter k |
| Le modèle ignore les extraits | Le prompt manque de limite | Ajouter « uniquement les extraits » et la phrase de refus |
| `FileNotFoundError` | Mauvais dossier | Lancer depuis le dossier contenant `handbook.md` |

N'ajoute la recherche hybride ou le reranking qu'une fois la version de base fonctionnelle et la différence mesurable.

## Pour aller plus loin : contexte des passages, sécurité, coût et limites

**Contexte perdu.** Un passage peut perdre le contexte du document dont il vient. L'article d'Anthropic sur la [récupération contextuelle](https://www.anthropic.com/news/contextual-retrieval) ajoute, avant l'indexation, une courte explication de la place du passage. Il indique que l'ajout de contexte et la combinaison de la recherche par mots-clés et par embeddings ont réduit les récupérations ratées dans les tests d'Anthropic (par exemple de 5,7 % à 2,9 % pour les 20 premiers passages, et moins encore avec le reranking). Considère-les comme les résultats de l'entreprise sur ses propres données, et mesure sur les tiennes.

**Sécurité.** Traite le texte récupéré comme non fiable : un document peut contenir des instructions destinées au modèle (injection de prompt). Applique le contrôle d'accès au moment de la récupération, pour que chacun n'obtienne que les passages qu'il a le droit de lire. Journalise les passages utilisés pour chaque réponse.

**Le coût, en calcul.** Le coût des embeddings vaut à peu près (total des tokens de tous les passages) x (prix du fournisseur par token), une fois, plus la revectorisation en cas de changement. Compte les tokens avec un tokenizer (voir les [tokens](@guide:tokens)) et vérifie le prix actuel. Le coût des réponses croît avec k x taille du passage par question, et les passages occupent la [fenêtre de contexte](@guide:context).

**Données en direct.** Si tu veux que l'assistant aille chercher des données dans des outils plutôt que dans un dossier statique, vois notre [tutoriel de serveur MCP](@guide:mcp-server-tutorial). Le RAG diminue les hallucinations sans les supprimer ; vois les [hallucinations de l'IA](@guide:hallucination).

**Quand ce conseil ne s'applique pas :** si tout ton manuel tient à l'aise dans la fenêtre de contexte du modèle et change rarement, le coller peut valoir mieux que bâtir un pipeline. Si tu as besoin de réponses exactes et structurées, comme des totaux, une requête sur une base de données est le meilleur outil. Une voie sans code, comme téléverser des fichiers dans un assistant ancré sur les sources, convient aux essais personnels mais te donne moins de contrôle sur le découpage et la récupération ; les coûts et les limites varient, donc vérifie les tarifs et vois les meilleurs outils d'IA gratuits.

## Commencer par une checklist

Avant de pointer tout cela vers de vrais documents, parcours notre [checklist de démarrage RAG](@res:rag), gratuite. Elle transforme les jalons ci-dessus en un plan d'une page couvrant les documents, le découpage, les tests et la sécurité, pour repérer les problèmes sur le papier plutôt que devant tes collègues.

## À retenir

- Le RAG trouve d'abord les parties pertinentes de tes documents, puis demande au modèle de répondre à partir d'elles.
- Le pipeline : documents propres, passages, embeddings, recherche, prompt avec citations, test.
- Mesure la récupération avec un test de rappel avant de modifier le prompt.
- Dis au modèle de répondre uniquement à partir des extraits et de signaler quand il ne trouve pas.
- Teste aussi des questions sans réponse ; le RAG diminue les hallucinations sans les supprimer.

## Questions fréquentes

### Qu'est-ce que le RAG, en termes simples ?

RAG signifie génération augmentée par récupération. Le système cherche dans tes documents les passages les plus liés à une question et les donne à l'IA pour qu'elle réponde à partir d'eux, au lieu de se reposer seulement sur ce qu'elle a appris à l'entraînement.

### Faut-il savoir coder pour construire un système RAG ?

Pas pour un premier essai. Certains assistants permettent de téléverser des fichiers et de poser des questions avec citations. Pour mieux contrôler le découpage, la recherche et les coûts, l'étape suivante est un petit script ou un workflow low-code.

### Quelle différence entre RAG et fine-tuning ?

Le RAG fournit au modèle des informations fraîches au moment de la question et se met à jour facilement en changeant les documents. Le fine-tuning modifie le comportement du modèle par un entraînement supplémentaire et convient mieux au style ou au format qu'aux faits qui changent.

### Quelle taille pour mes passages ?

Il n'y a pas de taille idéale unique. Commence par des passages contenant chacun une idée complète, comme une section ou quelques paragraphes, ajoute un petit chevauchement et teste la récupération sur de vraies questions avant d'ajuster.

### Le RAG empêche-t-il l'IA d'halluciner ?

Il réduit le risque parce que le modèle a le bon texte sous les yeux, mais il ne le supprime pas. Une mauvaise récupération, des documents manquants ou un prompt faible peuvent encore produire des réponses fausses : exige des citations et vérifie les affirmations importantes.
