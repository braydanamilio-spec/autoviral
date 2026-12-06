---
id: ai-regex
title: Écrire une regex avec l'IA et la tester avant usage
description: Demande bien une regex à l'IA, puis teste-la en Python : cas à accepter et à rejeter, pièges cachés et limite de temps pour les motifs trop lents.
order: 224
category: prompting
tags: regex|programmation avec l'IA|qualité de l'IA
tagkeys: regex|ai-coding|ai-testing
flow: Décris le format>Liste des exemples>Demande un motif>Lance les tests>Chronomètre le pire cas
glance: Demander avec=des exemples à accepter et rejeter|Vérifier avec=re.fullmatch|Surveiller=le retour arrière lent
anchors: écrire une regex avec l'IA|générateur de regex IA|tester une regex|regex à partir d'un prompt
sources: Documentation Python : module re|https://docs.python.org/3/library/re.html;;OWASP : déni de service par expression régulière|https://community.owasp.org/attacks/Regular_expression_Denial_of_Service_-_ReDoS;;Claude : bonnes pratiques de prompting|https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices
related: prompts, prompt-engineering-guide, vibe-coding-checklist, llm-eval, hallucination
level: Débutant
value: Un banc de test exécutable, en bibliothèque standard, montrant une regex plausible qui accepte deux entrées qu'elle devrait rejeter, plus un test avec limite de temps qui attrape un motif emballé.
format: mini-project
opening: command-or-code
date: 2027-02-17
publish_at: 2027-02-17T10:00
verified: 2026-12-05
code_test: run
approved: 2026-12-05 owner standing rule 2026-12-04: web articles publish when QA passes; translation reviewed by a separate AI agent (owner decision 2026-12-05 relayed by coordinating session: no native review)
---

```text
^ORD-\d{4}-\d{4}$
```

Cette ligne ressemble à un motif correct pour un code de commande comme `ORD-2026-0042`. En Python avec `re.match`, elle accepte aussi le code suivi d'un retour à la ligne, et un code tapé avec des chiffres arabes orientaux. La réponse courte à **comment écrire une regex avec l'IA** est donc la suivante : donne à l'IA le format exact plus des exemples qui doivent correspondre et d'autres qui ne doivent pas, demande un motif pour ton langage, puis exécute ces exemples comme des tests avant que le motif ne touche de vraies données. Chronomètre-le aussi sur une longue entrée qui correspond presque.

Ce guide construit ce test dans un seul fichier Python. Il n'utilise que la bibliothèque standard et n'a pas besoin du réseau.

## Pourquoi une regex venue de l'IA a besoin d'un test

Une expression régulière est dense. Un caractère change ce qu'elle accepte, et un motif faux ne provoque généralement aucune erreur. Il laisse simplement entrer de mauvaises données, ou en écarte de bonnes. Un assistant IA peut produire un motif qui se lit bien et qui ne respecte pourtant pas tes règles, de la même façon qu'il peut affirmer un [fait faux avec assurance](@guide:hallucination). Il ne peut pas connaître des règles que tu ne lui as jamais données.

La bonne nouvelle, c'est qu'une regex est l'une des choses les plus faciles à vérifier. Pour n'importe quelle entrée, la réponse est oui ou non. Tu n'as pas à faire confiance à l'explication qui accompagne le motif. Il te faut des cas.

## Étape 1 : écrire les règles avant le prompt

Prends une minute pour écrire le format en phrases simples. Pour le code de commande :

- Il commence par les lettres majuscules `ORD`.
- Puis un trait d'union, quatre chiffres, un trait d'union et quatre chiffres.
- Chiffres veut dire de 0 à 9 uniquement.
- Rien ne doit venir avant ni après, espaces et retours à la ligne compris.

Liste ensuite des exemples des deux côtés. Les rejets comptent le plus, car un motif qui accepte tout réussit tous les exemples positifs.

| Entrée | Doit correspondre ? | Règle testée |
| --- | --- | --- |
| `ORD-2026-0042` | Oui | Cas normal |
| texte vide | Non | Rien de saisi |
| `ORD-2026-42` | Non | Pas assez de chiffres |
| `ORD-2026-00421` | Non | Trop de chiffres |
| `ord-2026-0042` | Non | Minuscules |
| `ORD-2026-0042` plus une espace | Non | Caractères en fin |
| `ORD-2026-0042` plus un retour à la ligne | Non | Saut de ligne final |
| Chiffres arabes orientaux | Non | « Chiffre » plus large que 0-9 |

## Étape 2 : interroger l'IA

Dis quel langage ou quel outil exécutera le motif, car les dialectes de regex diffèrent. Un motif écrit pour JavaScript peut se comporter autrement en Python, dans une base de données ou dans un éditeur de texte.

```text
Écris une expression régulière pour Python 3, utilisée avec re.fullmatch.
Format : ORD, trait d'union, 4 chiffres, trait d'union, 4 chiffres. Chiffres ASCII 0-9 uniquement.
Doit correspondre : ORD-2026-0042, ORD-1999-0000
Ne doit PAS correspondre : ORD-2026-42, ord-2026-0042, "ORD-2026-0042 " (espace finale)
Évite la répétition imbriquée. Explique chaque partie en une ligne.
Puis liste cinq autres entrées qui pourraient casser ton motif.
```

Le [guide de prompting d'Anthropic](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices) décrit les exemples comme l'un des moyens les plus fiables d'orienter la sortie, et suggère de demander au modèle de vérifier sa réponse selon des critères de test. Cela aide, mais un modèle qui se vérifie lui-même n'est pas un test. La dernière ligne du prompt n'est qu'une source d'idées de cas supplémentaires. Décide toi-même de la réponse attendue pour chacun. Pour mieux structurer tes demandes, vois [comment écrire de meilleurs prompts](@guide:prompts), ou rédiges-en un dans le [générateur de prompts](/fr/apps/prompt-builder/).

Ne colle pas de vraies fiches clients comme exemples. Invente des valeurs de même forme, comme le conseille la [checklist d'usage sûr de l'IA](@res:safety) pour les données privées en général.

## Étape 3 : lancer les tests

Dans le fichier ci-dessous, `DRAFT` est un motif **écrit à la main pour illustrer une première réponse plausible**. Aucun modèle ne l'a produit, et il ne dit rien d'aucun produit. Remplace-le par ce que ton assistant renvoie. Enregistre le fichier sous `regex_test.py` et lance `python3 regex_test.py`.

```python
import re
import subprocess
import sys

# DRAFT is a hand-written example of a plausible first answer, not real model output.
DRAFT = r"^ORD-\d{4}-\d{4}$"
FIXED = r"ORD-[0-9]{4}-[0-9]{4}"

# (text, should_match)
CASES = [
    ("ORD-2026-0042", True),
    ("ORD-1999-0000", True),
    ("", False),
    ("ORD-2026-42", False),
    ("ORD-2026-00421", False),
    ("ord-2026-0042", False),
    ("ORD-2026-0042 ", False),
    ("ORD-2026-0042\n", False),
    ("ORD-٢٠٢٦-0042", False),  # Arabic-Indic digits
    ("xORD-2026-0042", False),
]


def failures(pattern, whole=False):
    rx = re.compile(pattern)
    check = rx.fullmatch if whole else rx.match
    return [text for text, want in CASES if bool(check(text)) != want]


def finishes(pattern, text, seconds=2.0):
    """Run the match in a child process so a runaway pattern can be stopped."""
    child = "import re, sys; re.fullmatch(sys.argv[1], sys.argv[2])"
    try:
        subprocess.run([sys.executable, "-c", child, pattern, text],
                       check=True, timeout=seconds)
        return True
    except subprocess.TimeoutExpired:
        return False


print("draft fails on:", [ascii(t) for t in failures(DRAFT)])
print("fixed fails on:", [ascii(t) for t in failures(FIXED, whole=True)])

RISKY = r"(\w+\s?)+"
SAFER = r"\w+(?:\s\w+)*"
attack = "a" * 40 + "!"
print("risky finishes:", finishes(RISKY, attack))
print("safer finishes:", finishes(SAFER, attack))

assert len(failures(DRAFT)) == 2
assert failures(FIXED, whole=True) == []
assert not finishes(RISKY, attack)
assert finishes(SAFER, attack)
assert re.fullmatch(SAFER, "red blue green")
assert not re.fullmatch(SAFER, "red  blue")
assert not re.fullmatch(SAFER, "red ")
```

Il affiche :

```text
draft fails on: ["'ORD-2026-0042\\n'", "'ORD-\\u0662\\u0660\\u0662\\u0666-0042'"]
fixed fails on: []
risky finishes: False
safer finishes: True
```

L'exécution prend environ deux secondes, car la limite de temps arrête le motif risqué.

## Étape 4 : lire les deux échecs

**Le retour à la ligne.** La [documentation Python](https://docs.python.org/3/library/re.html) dit que `$` correspond à la fin de la chaîne, ou juste avant un retour à la ligne situé à la fin. Ainsi `^...$` avec `re.match` accepte un code qui porte un saut de ligne. `re.fullmatch` exige que la chaîne entière corresponde, ce dont un validateur a besoin.

**Les chiffres.** La même documentation dit que pour les motifs de texte, `\d` correspond à n'importe quel chiffre décimal Unicode, pas seulement de 0 à 9. Écris `[0-9]`, ou passe l'option `re.ASCII`, quand un système en aval attend des chiffres simples.

Aucun des deux échecs n'est visible quand on n'essaie que le cas normal. Les deux apparaissent parce que la liste de cas a été écrite à partir des règles, pas du motif.

Si tu veux réellement des chiffres Unicode, change la valeur attendue dans la liste de cas. Le test enregistre ta décision ; il ne la prend pas à ta place.

## Étape 5 : chronométrer le pire cas

Certains motifs sont corrects et pourtant dangereux. De nombreux moteurs de regex fonctionnent par retour arrière (backtracking) : quand une correspondance échoue, ils essaient d'autres façons de découper le texte. La [page de l'OWASP sur le ReDoS](https://community.owasp.org/attacks/Regular_expression_Denial_of_Service_-_ReDoS) explique que pour certains motifs, le nombre de chemins croît de façon exponentielle avec la longueur de l'entrée. Le signal d'alerte est un groupe répété qui contient une autre répétition, ou des alternatives qui se chevauchent, comme `(a+)+$`.

`(\w+\s?)+` a cette forme. L'espace est facultative, donc une suite de lettres peut être répartie entre les tours du groupe d'un nombre énorme de façons. Avec 40 lettres suivies de `!`, la correspondance ne s'est pas terminée dans les deux secondes accordées. La réécriture `\w+(?:\s\w+)*` exige un séparateur avant chaque nouveau mot, ce qui supprime l'ambiguïté.

Les deux motifs ne sont pas identiques. Le risqué accepte une espace finale et le plus sûr non. Chaque fois que tu remplaces un motif pour la vitesse, relance les cas d'acceptation et de rejet pour voir ce qui a changé d'autre.

Un test avec limite de temps est un indice sur les entrées essayées, pas une preuve. Essaie de longues suites de chaque classe de caractères que ton motif répète, chacune terminée par un caractère qui force l'échec.

## Demander une réparation, pas une nouvelle supposition

Quand un cas échoue, renvoie le motif, l'entrée en échec, ce qui s'est passé et ce que tu attendais :

```text
Motif : ^ORD-\d{4}-\d{4}$  utilisé avec re.match
Entrée : "ORD-2026-0042\n"  obtenu : correspondance  attendu : aucune correspondance
Corrige uniquement cela et explique quelle partie en était la cause.
```

Après la réparation, relance **tous** les cas. Corriger une entrée peut en casser une autre. C'est la même habitude que [tester un prompt avant de le modifier](@guide:llm-eval), en moins coûteux, car la notation est exacte.

Garde les cas à côté du code. Quand quelqu'un modifiera plus tard le motif, les anciennes règles seront toujours vérifiées. Si tu utilises un assistant de code dans ton projet, le [guide Claude Code pour débutants](@guide:claude-code) montre comment le laisser exécuter un tel fichier pour toi ; lis ses modifications des cas aussi attentivement que ses modifications du motif.

## Quand la regex n'est pas le bon outil

Utilise un analyseur ou une bibliothèque quand l'entrée comporte des imbrications ou une grammaire publiée, comme HTML, JSON ou un CSV avec des champs entre guillemets. Pour les dates, un motif peut vérifier la forme, mais pas détecter que le 30 février n'existe pas ; analyse la valeur avec `datetime`. Pour les adresses e-mail, un contrôle souple de la forme plus un message de confirmation t'en dit plus qu'un motif très long.

## Pour aller plus loin

**Échappement.** Écris les motifs Python en chaînes brutes, `r"..."`, pour que les barres obliques inverses parviennent intactes au moteur de regex. Si tu construis un motif à partir d'un texte saisi par l'utilisateur, passe ce texte par `re.escape`.

**Limites de longueur.** Vérifie la longueur de l'entrée avant la correspondance. Cela limite à peu de frais les dégâts d'un motif lent, même si les motifs exponentiels peuvent aussi bloquer sur des entrées courtes, comme le montre le cas des 40 lettres.

**Entrées aléatoires.** Au-delà des cas choisis à la main, génère de nombreuses chaînes avec les caractères de ton format, et compare la regex à un second contrôle, plus simple, écrit avec `split` et `isdigit`. Rappelle-toi que `isdigit` accepte aussi des chiffres non ASCII, alors teste aussi `isascii`.

**Autres moteurs.** Ce banc ne teste que le comportement de Python. Si le motif doit s'exécuter dans un navigateur ou une base de données, lance les mêmes cas là-bas.

## À retenir

- Écris les règles et les cas de rejet avant de lire le motif de l'IA.
- Valide avec `re.fullmatch`, et utilise `[0-9]` quand tu veux dire chiffres ASCII.
- Considère une répétition imbriquée ou chevauchante comme une raison de lancer un test avec limite de temps.
- Relance tous les cas après chaque changement, même minime.
- Garde le fichier de test à côté du code qui utilise le motif.

## Questions fréquentes

### Puis-je faire confiance à une regex que l'IA explique clairement ?

Pas sur la seule explication. Une explication claire peut décrire ce que l'auteur voulait et non ce que fait le moteur. Exécute des cas.

### Combien de cas de test suffisent ?

Il n'y a pas de nombre fixe. Couvre chaque règle avec au moins une entrée qui ne viole que cette règle, plus l'entrée vide, des caractères en trop aux deux extrémités et une longue quasi-correspondance.

### Est-il sûr de coller mes données dans le prompt ?

Utilise des valeurs inventées de même forme. Lis les conditions du service sur les données avant de partager quoi que ce soit de réel, et vois comment ce site utilise l'IA sur la [page consacrée au contenu généré par IA](@page:ai).

### Et si je n'utilise pas Python ?

La méthode est la même : une liste d'entrées avec les résultats attendus, exécutée dans le moteur qui utilisera le motif.

Ensuite : entraîne-toi sur un format issu de ton propre travail. Tu as fini quand tu peux dire quelle règle protège chaque cas rejeté.
