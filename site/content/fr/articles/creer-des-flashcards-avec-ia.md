---
id: ai-flashcards
title: Créer des flashcards et un plan de révision avec l'IA
seo_title: Créer flashcards et plan de révision avec l'IA
description: Transforme tes notes en flashcards IA vérifiées, exporte-les vers Anki et bâtis un plan de révision espacée avec un script Python.
order: 225
category: workflows
tags: Cartes mémoire|Études|Étudiants
tagkeys: flashcards|study|students
flow: Choisir ses notes>Demander des cartes avec citations>Vérifier chaque carte>Importer>Planifier les révisions
glance: Chaque carte exige=une citation de tes notes|Format=texte séparé par des tabulations|Plan=révisions espacées puis rappel
anchors: créer des flashcards avec l'IA|générateur de flashcards IA|plan de révision avec l'IA|notes en cartes Anki
sources: Manuel Anki : importer des fichiers texte|https://docs.ankiweb.net/importing/text-files.html;;Manuel Anki : principes|https://docs.ankiweb.net/background.html;;Dunlosky : Strengthening the Student Toolbox (American Educator)|https://www.aft.org/ae/fall2013/dunlosky;;Aide Gemini Notebook : flashcards et quiz|https://support.google.com/gemininotebook/answer/16958963?hl=en
related: ai-tools-for-students, notebooklm-guide, ai-essay-rules, ai-music-rights, hallucination, ai-summarize-documents
level: Débutant
value: Un script exécutable qui rejette les cartes IA sans appui dans tes notes, exporte un fichier texte pour Anki et case les tours de révision avant la date d'examen.
format: checklist
opening: question
date: 2027-02-23
publish_at: 2027-02-23T10:00
verified: 2026-12-05
code_test: run
approved: 2026-12-05 owner standing rule 2026-12-04: web articles publish when QA passes; translation reviewed by a separate AI agent (owner decision 2026-12-05 relayed by coordinating session: no native review)
---

L'IA peut-elle transformer une pile de notes en flashcards fiables ? Oui, si tu traites son résultat comme un brouillon. La méthode courte pour **créer des flashcards avec l'IA** : donne-lui uniquement tes propres notes, demande un fait par carte avec la phrase exacte qui le justifie, rejette toute carte dont la phrase n'est pas dans tes notes, lis toi-même les autres, puis étale tes révisions sur les jours précédant l'examen. L'IA épargne la saisie. La mémorisation reste ton travail.

Ce guide ne porte que sur les cartes et le calendrier de révision. Pour ce qui est autorisé à l'école et les cas où l'IA ne doit pas penser à ta place, lis d'abord [l'IA pour les étudiants](@guide:ai-tools-for-students).

## Ce que dit la recherche sur les cartes

Les flashcards sont utiles parce qu'elles obligent à retrouver une réponse au lieu de la relire. Dans un [article d'American Educator résumant une revue de recherche](https://www.aft.org/ae/fall2013/dunlosky), John Dunlosky classe les tests d'entraînement et la pratique distribuée (étaler l'étude dans le temps) parmi les stratégies les plus efficaces, et rapporte que la relecture a des effets irréguliers. Le [manuel d'Anki](https://docs.ankiweb.net/background.html) s'appuie sur les deux mêmes idées, qu'il nomme rappel actif et répétition espacée.

Cette recherche porte sur la façon dont les gens étudient. Elle ne concerne pas les cartes écrites par une IA et ne promet aucune note.

## Étape 1 : choisis une petite source

Prends un cours ou une section de chapitre. Une source courte se vérifie facilement, et la vérification est la partie lente. Utilise tes propres notes ou des documents que tu as le droit de téléverser. Retire les noms, les numéros d'étudiant et les informations d'autrui ; la [checklist d'usage sûr de l'IA](@res:safety) en parle. Le traitement des données personnelles par un site est décrit dans sa politique, comme la nôtre sur la [page de confidentialité](@page:privacy).

Si ta source est un long PDF, [le résumer avec l'IA](@guide:ai-summarize-documents) peut t'aider à choisir la partie importante. Fais les cartes à partir du texte d'origine, pas du résumé, pour que les erreurs ne s'accumulent pas.

## Étape 2 : demande des cartes vérifiables

```text
Crée des flashcards à partir des notes entre les repères. N'utilise rien d'autre.
Règles :
- Un fait par carte. Réponse de 15 mots maximum.
- Ajoute un troisième champ : une citation exacte des notes qui justifie la réponse.
- Ignore tout ce que les notes n'indiquent pas. Ne comble pas les trous.
- Écris chaque ligne ainsi : question | réponse | citation
DÉBUT DES NOTES
(colle tes notes)
FIN DES NOTES
```

La citation est l'élément clé. Elle transforme « est-ce vrai ? » en « cette phrase est-elle dans mes notes, et dit-elle bien cela ? ». Un script peut vérifier la première moitié. La seconde a besoin de toi.

Un outil ancré sur tes sources est une autre voie. D'après la [page d'aide de Google](https://support.google.com/gemininotebook/answer/16958963?hl=en), Gemini Notebook (anciennement NotebookLM) peut générer des flashcards à partir des sources que tu importes, permet de régler la difficulté et de supprimer des cartes, et propose un téléchargement CSV. Le téléchargement peut être bloqué pour certaines sources restreintes. Vois le [tutoriel NotebookLM](@guide:notebooklm-guide). L'ancrage réduit le risque de [contenu inventé](@guide:hallucination) ; il ne supprime pas ta relecture.

## Étape 3 : vérifie, exporte et planifie les révisions

Enregistre ceci sous `cards.py` et lance `python3 cards.py`. Il n'utilise que la bibliothèque standard. Les notes et les six cartes brouillon sont des **données d'exemple que j'ai écrites à la main** ; aucun modèle ne les a produites. Copie ta réponse dans `DRAFT` sous forme de tuples question, réponse, citation.

```python
import csv
import io
from datetime import date, timedelta
from unicodedata import normalize

# Your own study notes. These three lines are sample data.
NOTES = """A token is a piece of text that a model reads and writes.
The context window is the limit on how much a model can handle at once.
An embedding is a list of numbers that represents a piece of text."""

# Hand-written sample of an AI reply: (question, answer, quote). Not model output.
DRAFT = [
    ("What is a token?", "A piece of text a model reads and writes",
     "A token is a piece of text"),
    ("What does the context window limit?", "How much a model can handle at once",
     "limit on how much a model can handle at once"),
    ("What is an embedding?", "A list of numbers representing text",
     "An embedding is a list of numbers"),
    ("How many letters is one token?", "Always four", "one token is four letters"),
    ("What is a token?", "A unit of text", "A token is a piece of text"),
    ("Describe embeddings.", "An embedding is a list of numbers that represents a piece of text and is used for many things such as search",
     "An embedding is a list of numbers"),
]
MAX_ANSWER_WORDS = 15


def fold(s):
    return " ".join(normalize("NFC", s).casefold().split())


def check(cards, notes):
    good, bad, seen = [], [], set()
    for number, card in enumerate(cards, 1):
        question, answer, quote = (part.strip() for part in card)
        if not (question and answer and quote):
            bad.append((number, "empty field"))
        elif fold(quote) not in fold(notes):
            bad.append((number, "quote not in notes"))
        elif fold(question) in seen:
            bad.append((number, "duplicate question"))
        elif len(answer.split()) > MAX_ANSWER_WORDS:
            bad.append((number, "answer too long"))
        else:
            seen.add(fold(question))
            good.append((question, answer))
    return good, bad


def to_anki(cards):
    out = io.StringIO()
    out.write("#separator:tab\n#html:false\n")
    csv.writer(out, delimiter="\t", lineterminator="\n").writerows(cards)
    return out.getvalue()


def plan(topics, start, exam, gaps=(0, 1, 3, 7), per_day=3):
    """Put each review round on the first day with room, before the exam day."""
    days = {start + timedelta(d): [] for d in range((exam - start).days)}
    missed = []
    for topic in topics:
        earliest = start
        for round_number, gap in enumerate(gaps, 1):
            if round_number > 1:
                earliest = previous + timedelta(gap)
            day = earliest
            while day in days and len(days[day]) >= per_day:
                day += timedelta(1)
            if day not in days:
                missed.append((topic, round_number))
                break
            days[day].append(f"{topic} #{round_number}")
            previous = day
    return days, missed


good, bad = check(DRAFT, NOTES)
print("kept:", len(good), "rejected:", bad)
print(to_anki(good), end="")

topics = ["tokens", "context", "embeddings", "prompts"]
days, missed = plan(topics, date(2027, 3, 1), date(2027, 3, 15))
for day, work in days.items():
    if work:
        print(day.isoformat(), ", ".join(work))
print("does not fit:", missed)

assert len(good) == 3 and [n for n, _ in bad] == [4, 5, 6]
assert missed == []
assert all(len(work) <= 3 for work in days.values())
assert plan(topics, date(2027, 3, 1), date(2027, 3, 3))[1]
assert plan(topics, date(2027, 3, 1), date(2027, 3, 1))[0] == {}
```

Il affiche ceci (les tabulations entre question et réponse apparaissent comme des espaces) :

```text
kept: 3 rejected: [(4, 'quote not in notes'), (5, 'duplicate question'), (6, 'answer too long')]
#separator:tab
#html:false
What is a token?    A piece of text a model reads and writes
What does the context window limit? How much a model can handle at once
What is an embedding?   A list of numbers representing text
2027-03-01 tokens #1, context #1, embeddings #1
2027-03-02 tokens #2, context #2, embeddings #2
2027-03-03 prompts #1
2027-03-04 prompts #2
2027-03-05 tokens #3, context #3, embeddings #3
2027-03-07 prompts #3
2027-03-12 tokens #4, context #4, embeddings #4
2027-03-14 prompts #4
does not fit: []
```

Trois cartes survivent. La carte 4 cite une phrase absente des notes. La carte 5 répète une question. La carte 6 entasse trop de choses dans une réponse.

## Ce que le script ne peut pas détecter

Une carte peut citer parfaitement tes notes et rester fausse. La citation peut ne pas justifier la réponse, la question peut être ambiguë, ou tes notes elles-mêmes contenir une erreur. Lis chaque carte conservée et passe cette liste :

- La citation répond-elle vraiment à la question ?
- N'y a-t-il qu'une seule réponse raisonnable ?
- Comprendras-tu la question dans un mois, sans le cours ouvert ?
- S'agit-il d'un seul fait, et non d'une liste de cinq ?
- La formule, la date ou le nom correspondent-ils à ton manuel ?

| Carte faible | Problème | Meilleure carte |
| --- | --- | --- |
| « Parle-moi des tokens » | Pas de réponse nette | « Qu'est-ce qu'un token ? » |
| « Un embedding est-il une liste de nombres ? » | Oui ou non devinable | « De quoi est fait un embedding ? » |
| « Liste toutes les propriétés de la fenêtre de contexte » | Trop de faits | Une carte par propriété |

## Étape 4 : importe dans une application de flashcards

La sortie du script est un fichier texte séparé par des tabulations avec deux lignes d'en-tête. Pour l'écrire sur le disque, enregistre le résultat de `to_anki(good)` en UTF-8, par exemple `open("cards.txt", "w", encoding="utf-8").write(to_anki(good))`.

Le [manuel Anki sur l'import de texte](https://docs.ankiweb.net/importing/text-files.html) demande un fichier texte brut en UTF-8 et documente des lignes d'en-tête comme `#separator` et `#html` pour Anki 2.1.54 et versions suivantes. Il indique aussi qu'Anki utilise le premier champ pour repérer les doublons et, par défaut, met à jour une note correspondante du même type. Vérifie les options d'import avant de confirmer, surtout si tu as déjà un paquet.

Le papier fonctionne aussi. Écris la question d'un côté et la réponse de l'autre.

## Étape 5 : construis le plan de révision

La fonction `plan` donne quatre tours à chaque thème. Chaque tour suivant arrive au moins 1, puis 3, puis 7 jours après le précédent, avec au maximum trois éléments par jour. **Ces écarts sont un exemple que j'ai choisi, pas un résultat de recherche.** Adapte-les à ton calendrier. Ce que les sources ci-dessus soutiennent, c'est que les révisions sont étalées et font appel au rappel.

Si l'examen est trop proche, la fonction liste ce qui ne rentre pas au lieu de le cacher. À toi de trancher : moins de thèmes, moins de tours ou plus d'éléments par jour. Elle remplit les jours dans l'ordre de ta liste, mets donc en premier les thèmes les plus difficiles ou les plus pondérés.

Si tu utilises une application avec son propre planificateur de répétition espacée, laisse-la fixer le moment de chaque carte. Réserve le calendrier aux nouveautés et aux annales.

Tu peux aussi demander à un assistant d'ébaucher le plan, mais donne-lui les faits puis vérifie les calculs :

```text
Date de l'examen : <date>. Jours de révision et minutes : <liste>.
Thèmes avec mon auto-évaluation de 1 à 5 : <liste>.
Ébauche un plan qui revoit chaque thème à des jours différents et commence par le rappel.
Liste tout ce qui ne rentre pas. Ne suppose aucun temps supplémentaire.
```

## Une séance qui exploite bien les cartes

1. Lis la question et dis ou écris ta réponse avant de retourner la carte.
2. Note-la honnêtement. « J'aurais trouvé » compte comme raté.
3. En cas d'erreur, ouvre tes notes d'origine à la phrase citée.
4. Réécris la carte qui t'a embrouillé au lieu d'apprendre sa formulation.
5. Termine en résolvant un problème ou en expliquant une idée sans aucune carte.

La dernière étape compte, car les cartes couvrent de petits faits. Les dissertations, les démonstrations et la résolution de problèmes s'entraînent sous leur propre forme.

## Pour aller plus loin

**Unicode et espaces.** Le script normalise le texte et ignore la casse et les espaces répétés avant de comparer les citations. Il rejettera quand même une citation à la ponctuation modifiée. C'est voulu : regarde le cas au lieu d'assouplir le contrôle.

**`#` en début de ligne.** Le manuel d'Anki dit que les lignes commençant par `#` sont traitées comme des commentaires. Si une question commence par ce caractère, reformule-la avant l'export.

**Citations courtes.** Une citation d'un seul mot passe le test et prouve peu. Si cela arrive souvent, exige une longueur minimale.

**Les deux sens.** Pour le vocabulaire, tu voudras peut-être terme vers définition et définition vers terme. Ajoute les paires inversées après vérification, et assure-toi que chaque question inversée garde une seule réponse.

**Garde une étiquette de source.** Ajoute le chapitre ou la page à chaque carte pour retrouver le passage.

**Règles du cours.** Certains cours restreignent le téléversement de supports vers des services en ligne. Demande avant d'importer, et consulte la page [contenu généré par IA](@page:ai) de ce site pour voir comment nous signalons notre propre usage.

## À retenir

- Donne à l'IA uniquement tes notes et demande une citation à l'appui sur chaque carte.
- Fais rejeter par le script les cartes sans appui, puis lis toi-même les autres.
- Un fait par carte, avec une réponse claire.
- Étale les révisions sur plusieurs jours et réponds avant de regarder.
- Considère les écarts de révision comme ajustables, pas comme une règle.

## Questions fréquentes

### Les flashcards créées par l'IA sont-elles exactes ?

Pas automatiquement. Elles peuvent déformer une source ou ajouter ce qu'elle n'a jamais dit. Le contrôle des citations repère les sources absentes et ta lecture repère les erreurs.

### Combien de cartes faut-il faire ?

Il n'y a pas de nombre universel. Fais-en autant que tu peux vérifier et réellement réviser. Supprime celles qui portent sur des détails inutiles à ton cours.

### Faut-il Anki ?

Non. N'importe quelle application de flashcards, un tableur ou le papier conviennent. Le fichier texte produit ici suit le format d'import documenté par Anki.

### L'IA peut-elle planifier toute ma révision ?

Elle peut en faire une ébauche. Tu connais tes heures réelles et tes points faibles : modifie-la et revois-la après chaque test blanc.

Pour la suite : prends dix phrases de tes dernières notes et fais cinq cartes. Si tu veux aussi une feuille imprimable, le [créateur de fiches de séance et d'exercices](/fr/apps/worksheet-maker/) permet de mettre tes questions vérifiées en page dans un document.
