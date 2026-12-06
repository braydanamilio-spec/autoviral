---
id: ai-translation
title: Traduire des documents avec l'IA, termes cohérents
description: Fixe d'abord un glossaire, traduis section par section en le joignant, puis vérifie termes et nombres par code. Vérificateur hors ligne inclus.
order: 222
category: workflows
tags: traduction par IA|glossaire|documents
tagkeys: ai-translation|glossary|documents
flow: Extraire le texte>Convenir d'un glossaire>Traduire par section>Vérifier par code>Relecture humaine
glance: Outil central=un glossaire approuvé|Vérifier=termes, nombres, variables|Toujours nécessaire=un lecteur de la langue cible
anchors: traduire des documents avec l'IA|glossaire de traduction IA|terminologie cohérente en traduction|traduction de documents par IA
sources: API DeepL : glossaires|https://developers.deepl.com/api-reference/multilingual-glossaries;;Google Cloud Translation : glossaires|https://docs.cloud.google.com/translate/docs/advanced/glossary;;Claude : bonnes pratiques de prompt|https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices;;Python : unicodedata|https://docs.python.org/3/library/unicodedata.html
related: prompts, ai-summarize-documents, hallucination, safety
level: Débutant
value: Une méthode qui commence par le glossaire et un vérificateur testé (bibliothèque standard) qui gère les termes imbriqués et signale termes absents, nombres modifiés et variables perdues.
format: mistakes
opening: mistake
date: 2027-02-15
publish_at: 2027-02-15T10:00
verified: 2026-12-05
code_test: run
approved: 2026-12-05 owner standing rule 2026-12-04: web articles publish when QA passes; translation reviewed by a separate AI agent (owner decision 2026-12-05 relayed by coordinating session: no native review)
---

L'erreur la plus courante consiste à coller un long document dans une fenêtre de chat et à demander une traduction, sans liste de termes. Pour **traduire des documents avec l'IA** en gardant une terminologie cohérente, fais quatre choses : conviens d'un glossaire avant de commencer, envoie le glossaire utile avec chaque section, vérifie par code les termes et les nombres de la sortie, et fais relire par quelqu'un qui lit la langue cible. Le glossaire est l'étape que l'on saute, et c'est celle qui évite qu'une fonction d'un produit apparaisse sous trois noms.

## Erreur 1 : commencer sans glossaire

Un modèle choisit à chaque fois un mot raisonnable. Raisonnable ne veut pas dire identique, surtout quand le document est traduit en plusieurs requêtes. Note les termes qui ne doivent pas varier :

- les noms de produits, de fonctions et de menus, y compris ceux qui restent dans la langue d'origine ;
- les intitulés de poste et les rôles, comme « propriétaire » face à « administrateur » ;
- les termes juridiques, médicaux ou techniques ayant un équivalent convenu dans ton organisation ;
- les mots ambigus, avec le sens voulu.

Deux colonnes suffisent : terme source, terme cible. Conserve le fichier en CSV pour que les personnes comme les programmes puissent le lire. Tu peux demander à un modèle de proposer des termes candidats à partir de la source, mais une personne qui connaît le domaine doit approuver chaque ligne. Une entrée fausse dans le glossaire est fidèlement répétée partout.

L'exemple ci-dessous va de l'anglais vers le français :

| Terme source | Français approuvé | Remarque |
| --- | --- | --- |
| workspace | espace de travail | La zone partagée, pas un bureau |
| billing account | compte de facturation | Ne pas abréger en « compte » |
| workspace owner | propriétaire de l'espace de travail | Un rôle avec des droits supplémentaires |

## Erreur 2 : envoyer une requête énorme, ou des phrases isolées

Une requête énorme est difficile à vérifier et peut atteindre une limite de sortie ; vois [ce que sont les tokens](@guide:tokens) et [comment fonctionne la fenêtre de contexte](@guide:context). Des phrases isolées perdent le contexte qui décide du sens de « it » ou de « charge ». Découpe par titre ou par section, garde les sauts de paragraphe et numérote les fichiers.

Un prompt à adapter :

```text
<glossary>
workspace => espace de travail
billing account => compte de facturation
</glossary>
<document>
[une section de la source]
</document>
Traduis le document en français pour des clients professionnels.
Utilise la cible du glossaire pour chaque terme source, en n'adaptant que la grammaire, comme les accords.
Conserve sans en changer le sens les sauts de paragraphe, les nombres, les dates et le texte entre {accolades}.
Si une phrase est ambiguë ou qu'un terme manque au glossaire, signale-le après la traduction.
```

Le [guide de prompting d'Anthropic](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices) recommande des balises de style XML pour séparer les instructions de l'entrée, de placer les longs documents vers le début et d'expliquer la raison d'une instruction. Pour aller plus loin, vois [mieux écrire ses prompts](@guide:prompts). Si tu appelles un modèle par API, place les règles permanentes dans un prompt système.

## Erreur 3 : supposer que le glossaire de l'outil se comporte comme tu le crois

Les services de traduction spécialisés proposent des glossaires, avec des règles à lire d'abord. Ces points figuraient sur les pages officielles le 2026-12-05.

| Service | Ce qu'indique sa page |
| --- | --- |
| [API DeepL](https://developers.deepl.com/api-reference/multilingual-glossaries) | Un glossaire contient des dictionnaires, un par paire de langues, et se sélectionne avec `glossary_id`. La traduction de documents avec glossaire exige `source_lang`. Taille maximale 10 MiB ; le thaï n'est pas pris en charge pour les glossaires. |
| [Google Cloud Translation](https://docs.cloud.google.com/translate/docs/advanced/glossary) | La correspondance est sensible à la casse par défaut, ce qui peut être désactivé. Un glossaire CSV ou TSV à sens unique a deux colonnes et aucune ligne d'en-tête. Les termes de plus de 1024 octets sont ignorés, ainsi que certains mots vides (stopwords). |

Ce sont des API pour développeurs. Une application ou un site grand public de la même entreprise peut offrir des fonctions différentes : consulte l'aide du produit que tu utilises réellement. Les offres, les prix et les langues prises en charge changent.

## Erreur 4 : vérifier seulement en relisant d'une traite

Une traduction fluide peut tout de même omettre une phrase, changer 30 jours en 60 ou intervertir un nom de rôle. Un script ne juge pas le style, mais il compare ce qui se compte. Celui-ci ne demande que Python 3.9 ou plus récent, sans réseau ni clé. Il :

1. charge un glossaire à deux colonnes et rejette les doublons ou les cellules vides ;
2. compte d'abord les termes les plus longs, pour que « workspace » à l'intérieur de « workspace owner » ne soit pas compté deux fois ;
3. compare les nombres et les `{placeholders}` ;
4. vérifie paragraphe par paragraphe, après avoir confirmé que les nombres de paragraphes concordent.

Le texte est d'abord normalisé, car une lettre accentuée peut être stockée comme un seul caractère ou comme une lettre plus un signe ; la [page unicodedata de Python](https://docs.python.org/3/library/unicodedata.html) explique la forme NFC utilisée ici.

```python
import csv, io, re, unicodedata
from collections import Counter

def norm(text):
    return unicodedata.normalize("NFC", text).casefold()

def load_glossary(csv_text):
    terms = {}
    for row in csv.reader(io.StringIO(csv_text.lstrip("\ufeff")), strict=True):
        if not row:
            continue
        if len(row) != 2 or not row[0].strip() or not row[1].strip():
            raise ValueError(f"bad glossary row: {row}")
        source, target = norm(row[0].strip()), row[1].strip()
        if source in terms:
            raise ValueError(f"term listed twice: {row[0]}")
        terms[source] = target
    return terms

def find(term, text):
    pattern = r"(?<!\w)" + re.escape(norm(term)) + r"(?!\w)"
    return [m.span() for m in re.finditer(pattern, text)]

def count_terms(terms, text):
    """Count longest terms first, so a short term inside a long one is not counted again."""
    text, counts = norm(text), {}
    for term in sorted(terms, key=lambda t: len(norm(t)), reverse=True):
        spans = find(term, text)
        counts[term] = len(spans)
        for start, end in reversed(spans):
            text = text[:start] + "|" * (end - start) + text[end:]
    return counts

def numbers(text):
    return Counter(re.sub(r"[.,]", "", n) for n in re.findall(r"[0-9]+(?:[.,][0-9]+)*", text))

def check(glossary, source, target):
    problems = []
    if not target.strip():
        return ["empty translation"]
    wanted = count_terms(glossary, source)
    found = count_terms({norm(v) for v in glossary.values()}, target)
    need = Counter()
    for term, n in wanted.items():
        need[norm(glossary[term])] += n
    for translated, n in need.items():
        if found[translated] < n:
            problems.append(f"term '{translated}': expected {n}, found {found[translated]}")
    if numbers(source) != numbers(target):
        problems.append("numbers differ")
    if Counter(re.findall(r"\{[^{}]*\}", source)) != Counter(re.findall(r"\{[^{}]*\}", target)):
        problems.append("placeholders differ")
    return problems

def check_document(glossary, source_doc, target_doc):
    split = lambda doc: [p.strip() for p in re.split(r"\n\s*\n", doc) if p.strip()]
    source, target = split(source_doc), split(target_doc)
    if not source:
        return ["empty source"]
    if len(source) != len(target):
        return [f"paragraph count: source {len(source)}, translation {len(target)}"]
    return [f"paragraph {i}: {p}" for i, (s, t) in enumerate(zip(source, target), 1) for p in check(glossary, s, t)]

GLOSSARY = """workspace,espace de travail
billing account,compte de facturation
workspace owner,propriétaire de l'espace de travail"""
SOURCE = """Each workspace has one billing account.

The workspace owner can export {count} invoices within 30 days."""
GOOD = """Chaque espace de travail dispose d'un compte de facturation.

Le propriétaire de l'espace de travail peut exporter {count} factures sous 30 jours."""
BAD = """Chaque espace de travail dispose d'un compte client.

L'administrateur peut exporter {count} factures sous 60 jours."""

terms = load_glossary(GLOSSARY)
print("good:", check_document(terms, SOURCE, GOOD))
for line in check_document(terms, SOURCE, BAD):
    print("bad:", line)
assert check_document(terms, SOURCE, GOOD) == []
assert len(check_document(terms, SOURCE, BAD)) == 3

```

Enregistre-le sous `check_terms.py` et lance `python3 check_terms.py`. Sortie de l'exécution du 2026-12-05 :

```text
good: []
bad: paragraph 1: term 'compte de facturation': expected 1, found 0
bad: paragraph 2: term 'propriétaire de l'espace de travail': expected 1, found 0
bad: paragraph 2: numbers differ
```

Pour l'utiliser sur tes fichiers, remplace les trois chaînes d'exemple par le contenu de ton glossaire, de la section source et de la section traduite, et supprime les deux lignes `assert`, qui ne testent que l'échantillon.

### Ce que le script ne détecte pas

Il compare des formes exactes. Les pluriels, les désinences de cas et les autres flexions seront signalés comme absents même s'ils sont corrects : liste les formes attendues ou traite le rapport comme une liste de points à vérifier. Il ne fonctionne pas pour les langues écrites sans espaces entre les mots, comme le japonais, le chinois ou le thaï. La comparaison des nombres ignore points et virgules pour que 1,000.5 et 1.000,5 concordent, ce qui fait aussi que 1.5 et 15 paraissent identiques. Les nombres écrits en lettres, les unités converties et les dates reformatées demandent un humain.

## Erreur 5 : sauter la relecture humaine et la question de la confidentialité

Demande au relecteur de regarder là où les erreurs coûtent le plus : négations, montants, échéances, obligations (« may » face à « must »), noms et titres. Demander au modèle de retraduire le résultat peut révéler un « ne pas » disparu, mais une rétrotraduction qui se lit bien ne prouve pas que la traduction est juste. Les modèles peuvent aussi ajouter ou lisser du contenu, le problème décrit dans les [hallucinations de l'IA](@guide:hallucination). Notre [checklist de vérification des faits](@res:hallucination) convient à cette passe.

Avant tout envoi, demande-toi si le document a le droit de quitter ton organisation. Contrats, dossiers RH et informations sur des patients ne le peuvent souvent pas. Vois [utiliser l'IA en sécurité](@guide:safety) et garde la [checklist d'usage sûr](@res:safety) à portée de main.

Si ta source est un document scanné, [transforme l'image en texte](@guide:ocr-text) et relis d'abord ce texte. Si tu n'as besoin que de l'essentiel et non d'une traduction, [résumer le document](@guide:ai-summarize-documents) est une tâche différente et plus petite.

## Pour aller plus loin : rester cohérent d'une version à l'autre

Traite le glossaire comme du code source. Donne-lui une version, note qui a approuvé chaque changement et conserve la version utilisée pour chaque fichier traduit. Quand le document source est révisé, ne traduis que les sections modifiées, mais lance le vérificateur sur le document entier pour que les anciennes sections soient comparées au nouveau glossaire.

Pour de nombreux fichiers, n'envoie que les lignes du glossaire dont le terme source apparaît dans la section en cours. Les requêtes restent courtes et le relecteur voit plus facilement quelles règles ont été appliquées. Garde une paire de traduction approuvée pour quelques paragraphes difficiles et relance-les quand tu changes de modèle ou de prompt, comme décrit dans [tester les réponses d'une IA](@guide:llm-eval).

Quand cette approche ne suffit pas : les traductions certifiées, assermentées ou réglementées ont leurs propres exigences, et un brouillon d'IA ne les satisfait pas à lui seul. Demande à l'organisme destinataire ce qu'il accepte.

## Questions fréquentes

### L'IA peut-elle traduire un PDF entier en gardant la mise en page ?

Certains services traduisent directement les fichiers de documents, mais le résultat dépend du format et du produit. Vérifie quelques pages avec tableaux, notes de bas de page et en-têtes avant de t'y fier, et compare les nombres avec l'original.

### Quelle taille doit faire mon glossaire ?

Commence par les termes qui provoqueraient une vraie confusion s'ils variaient. Une courte liste approuvée et entretenue par des personnes est plus utile qu'une longue liste que personne n'a vérifiée.

### Pourquoi le modèle ignore-t-il un terme du glossaire ?

Le glossaire est peut-être noyé dans un long prompt, le terme apparaît sous une autre forme grammaticale, ou deux entrées se contredisent. Envoie moins d'entrées mais pertinentes, précise qu'elles sont obligatoires et vérifie la sortie par code.

### Un chatbot généraliste ou un service de traduction, lequel est meilleur ?

Cela dépend de la paire de langues et du texte. Traduis la même page représentative avec les deux, puis fais-les comparer par un lecteur de la langue cible qui ignore laquelle vient d'où.
