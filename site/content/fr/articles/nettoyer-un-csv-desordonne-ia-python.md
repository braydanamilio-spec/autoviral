---
id: clean-csv
title: Nettoyer un CSV désordonné avec l'IA et Python
description: Laisse l'IA proposer les règles de nettoyage et Python les appliquer. Un script exécutable qui garde les lignes rejetées visibles et compte tout.
order: 223
category: workflows
tags: CSV|nettoyage de données|Python
tagkeys: csv|data-cleaning|python
flow: Copie le fichier brut>Échantillonne prudemment>L'IA propose des règles>Python les applique>Rapproche les comptes
glance: L'IA=propose des règles|Python=les applique toujours de la même façon|Jamais=supprimer ou deviner en silence
anchors: nettoyer un CSV désordonné|nettoyer un CSV avec Python|nettoyage de données avec l'IA|script de nettoyage CSV
sources: Python : module csv|https://docs.python.org/3/library/csv.html;;RFC 4180 : format CSV|https://www.rfc-editor.org/rfc/rfc4180;;Python : codec utf-8-sig|https://docs.python.org/3/library/codecs.html#module-encodings.utf_8_sig;;OWASP : injection CSV|https://community.owasp.org/attacks/CSV_Injection;;Python : unicodedata|https://docs.python.org/3/library/unicodedata.html
related: ai-for-excel, structured-output, faq-chatbot, prompts, safety
level: Intermédiaire
value: Un nettoyeur testé, en bibliothèque standard, avec des règles explicites pour les dates et les décimales, un rapport des lignes rejetées, un rapprochement des enregistrements et une protection contre les formules.
format: mini-project
opening: answer-first
date: 2027-02-16
publish_at: 2027-02-16T10:00
verified: 2026-12-05
code_test: run
approved: 2026-12-05 owner standing rule 2026-12-04: web articles publish when QA passes; translation reviewed by a separate AI agent (owner decision 2026-12-05 relayed by coordinating session: no native review)
---

Pour nettoyer un CSV désordonné avec l'IA et Python, ne colle pas tout le fichier dans un chatbot en demandant une copie propre. Montre-lui les noms de colonnes et quelques lignes anonymisées, demande-lui de **proposer des règles**, vérifie ces règles toi-même et laisse un script les appliquer. Le script traite la ligne 5 000 exactement comme la ligne 5, conserve chaque enregistrement rejeté avec un motif et peut être relancé le mois prochain. Dans ce mini-projet, tu construis ce script avec la seule bibliothèque standard.

## Le fichier désordonné et l'objectif

L'échantillon est un petit export de commandes avec les problèmes habituels :

- une marque d'ordre des octets au début et des points-virgules à la place des virgules ;
- deux styles de date, et une date qui n'existe pas ;
- des espaces en trop dans les noms ;
- la même catégorie écrite de deux façons, plus une inconnue ;
- la même commande saisie deux fois, une ligne trop courte et une cellule qui commence par `=`.

L'objectif n'est pas un fichier sans problème. C'est un fichier propre **plus** la liste de ce qui n'a pas pu être nettoyé, où bons + rejetés + doublons est égal au nombre d'enregistrements en entrée. Les lignes vides sont ignorées.

## Étape 1 : protéger l'original

Garde le fichier brut en lecture seule et écris les résultats dans un nouveau fichier. Si les données contiennent des noms, des e-mails ou des informations de compte, remplace-les par des valeurs inventées avant de montrer quoi que ce soit à un assistant en ligne, et suis les règles de ton employeur. Voir [utiliser l'IA en sécurité](@guide:safety) et la [checklist d'usage sûr](@res:safety).

## Étape 2 : demander à l'IA des règles, pas des données

```text
Voici les noms de colonnes et 8 lignes inventées issues d'un export CSV.
Liste tous les problèmes de qualité des données que tu vois.
Pour chacun, propose une règle : quoi modifier, quoi rejeter et ce que tu ne peux pas décider.
Ne réécris pas les lignes. En cas de doute, demande-moi l'ordre des dates et le séparateur décimal.
```

La dernière phrase compte. `05/12/2026` est le 5 décembre dans une convention et le 12 mai dans une autre, et rien dans cette seule valeur ne dit laquelle. `1.250` peut valoir mille deux cent cinquante, ou un et quart. Ce sont des faits sur le système qui a exporté le fichier ; renseigne-toi, ne laisse personne deviner. Même chose pour les catégories : l'assistant peut suggérer que deux orthographes forment un seul groupe, et c'est toi qui décides. De [meilleurs prompts](@guide:prompts) aident ici, et si tu veux récupérer les règles sous forme de données, vois [obtenir un JSON fiable d'un LLM](@guide:structured-output).

| Décision | Qui la prend | Où elle se trouve |
| --- | --- | --- |
| Ordre des dates, séparateur décimal | Toi, d'après le système source | `RULES` |
| Quelles orthographes forment une catégorie | L'IA suggère, tu approuves | `RULES` |
| Ce qui compte comme doublon | Toi | le script |
| L'application des règles | Python | le script |

## Étape 3 : appliquer les règles en Python

Le script nécessite Python 3.9 ou plus récent. Il n'utilise ni réseau ni clé.

```python
import csv, io, re, unicodedata
from datetime import datetime
from decimal import Decimal

def tidy(value):
    return " ".join(unicodedata.normalize("NFC", value).split())

def read_rows(data, delimiter=None):
    text = data.decode("utf-8-sig")  # fails loudly if the file is not UTF-8
    if delimiter is None:
        first = text.split("\n", 1)[0]
        delimiter = max(",;\t", key=first.count)
    reader = csv.reader(io.StringIO(text, newline=""), delimiter=delimiter, strict=True)
    rows = [row for row in reader if any(cell.strip() for cell in row)]
    if not rows:
        raise ValueError("file is empty")
    header = [tidy(h).lower().replace(" ", "_") for h in rows[0]]
    if "" in header or len(set(header)) != len(header):
        raise ValueError(f"empty or repeated column name: {header}")
    return header, rows[1:]

def parse_date(value, formats):
    for fmt in formats:
        try:
            return datetime.strptime(value, fmt).date().isoformat()
        except ValueError:
            pass
    raise ValueError("unknown date")

def parse_amount(value, decimal_mark):
    group = "," if decimal_mark == "." else "."
    g, d = re.escape(group), re.escape(decimal_mark)
    if not re.fullmatch(rf"-?([1-9][0-9]{{0,2}}({g}[0-9]{{3}})+|[0-9]+)({d}[0-9]+)?", value):
        raise ValueError("unknown amount")
    return format(Decimal(value.replace(group, "").replace(decimal_mark, ".")), "f")

def clean(data, rules, delimiter=None):
    header, rows = read_rows(data, delimiter)
    missing = {rules["date"], rules["amount"], rules["category"]} - set(header)
    if missing:
        raise ValueError(f"missing columns: {sorted(missing)}")
    categories = {tidy(k).casefold(): v for k, v in rules["categories"].items()}
    good, rejected, seen, duplicates = [], [], set(), 0
    for number, row in enumerate(rows, 2):  # record number; the header is 1
        if len(row) != len(header):
            rejected.append((number, "wrong number of fields", row))
            continue
        record = {key: tidy(value) for key, value in zip(header, row)}
        try:
            record[rules["date"]] = parse_date(record[rules["date"]], rules["date_formats"])
            record[rules["amount"]] = parse_amount(record[rules["amount"]], rules["decimal_mark"])
            name = record[rules["category"]].casefold()
            record[rules["category"]] = categories[name]
        except KeyError:
            rejected.append((number, "unknown category", row))
            continue
        except ValueError as error:
            rejected.append((number, str(error), row))
            continue
        key = tuple(record.values())
        if key in seen:
            duplicates += 1
            continue
        seen.add(key)
        good.append(record)
    return header, good, rejected, duplicates

def safe_cell(value):
    """Mark text that a spreadsheet could run as a formula. Plain negative numbers stay."""
    if value.startswith(("=", "+", "-", "@", "\t", "\r", "\n", "＝", "＋", "－", "＠")):
        if not re.fullmatch(r"-[0-9]+(\.[0-9]+)?", value):
            return "'" + value
    return value

def to_csv(header, records):
    out = io.StringIO(newline="")
    writer = csv.writer(out)
    writer.writerow([safe_cell(h) for h in header])
    for record in records:
        writer.writerow([safe_cell(record[h]) for h in header])
    return out.getvalue()

RAW = ("\ufeffOrder Date;Customer;Category;Amount\r\n"
       "05/12/2026;  Ana   Silva ;Office;1.250,50\r\n"
       "2026-12-05;Ana Silva;office supplies;1250,50\r\n"
       "31/02/2026;Bo;office;10,00\r\n"
       "06/12/2026;=SUM(A1:A9);Travel;-20,00\r\n"
       "07/12/2026;Chi;gadgets;5,00\r\n"
       "08/12/2026;Dee;travel\r\n").encode("utf-8")

RULES = {
    "date": "order_date", "amount": "amount", "category": "category",
    "date_formats": ["%d/%m/%Y", "%Y-%m-%d"],
    "decimal_mark": ",",
    "categories": {"office": "Office", "office supplies": "Office", "travel": "Travel"},
}

header, good, rejected, duplicates = clean(RAW, RULES)
print(to_csv(header, good).replace("\r\n", "\n"), end="")
for number, reason, row in rejected:
    print("rejected record", number, reason)
print("duplicates removed:", duplicates)
assert len(good) + len(rejected) + duplicates == len(read_rows(RAW)[1])
assert (len(good), len(rejected), duplicates) == (2, 3, 1)

```

Enregistre-le sous `clean_csv.py` et lance `python3 clean_csv.py`. Sortie de l'exécution du 2026-12-05 :

```text
order_date,customer,category,amount
2026-12-05,Ana Silva,Office,1250.50
2026-12-06,'=SUM(A1:A9),Travel,-20.00
rejected record 4 unknown date
rejected record 6 unknown category
rejected record 7 wrong number of fields
duplicates removed: 1
```

Six enregistrements sont entrés : deux sont sortis propres, trois ont été rejetés et un était un doublon. Le numéro d'enregistrement compte les enregistrements non vides, l'en-tête valant 1 ; il peut différer du numéro de ligne dans un éditeur s'il y a des lignes vides ou des retours à la ligne à l'intérieur d'un champ.

## Étape 4 : pourquoi le script se comporte ainsi

**Lecture.** La [documentation csv](https://docs.python.org/3/library/csv.html) de Python demande d'ouvrir les fichiers avec `newline=''` pour que les retours à la ligne dans les champs entre guillemets soient lus correctement ; le script fait l'équivalent avec `io.StringIO`. Le [codec `utf-8-sig`](https://docs.python.org/3/library/codecs.html#module-encodings.utf_8_sig) retire une marque d'ordre des octets initiale, qui sinon resterait collée au nom de la première colonne. Un fichier dans un autre encodage provoque une erreur ; trouve le véritable encodage et modifie cette ligne.

**Délimiteur.** Le script compte les virgules, points-virgules et tabulations de la première ligne. C'est une supposition simple qui échoue si un en-tête contient les autres caractères, alors passe `delimiter=` quand tu le connais. La bibliothèque standard propose aussi `csv.Sniffer`, qui est lui-même une heuristique.

**Structure.** La [RFC 4180](https://www.rfc-editor.org/rfc/rfc4180), une description informative plutôt qu'une norme, dit que chaque ligne devrait avoir le même nombre de champs et que les espaces font partie d'un champ. Les fichiers réels varient. Le script rejette un enregistrement au mauvais nombre de champs au lieu de le compléter, car la valeur manquante peut se trouver au milieu. `strict=True` fait qu'une entrée mal mise entre guillemets provoque une erreur.

**Valeurs.** Le texte est normalisé en NFC, comme le décrit la [page unicodedata](https://docs.python.org/3/library/unicodedata.html), et les suites d'espaces blancs, retours à la ligne dans un champ compris, deviennent une seule espace. Modifie `tidy` si tu as des notes où les retours à la ligne comptent. Les montants utilisent `Decimal` et un motif strict : `1,2,3` est donc rejeté au lieu d'être lu 123, tout comme `0.500` quand le point est le séparateur des milliers. Une valeur telle que `1.250` suit toujours ton réglage `decimal_mark`, qui doit donc être juste.

**Doublons.** Des lignes sont des doublons seulement quand toutes les colonnes nettoyées concordent. Deux achats réels aux valeurs identiques seraient aussi fusionnés, alors inclus si possible un identifiant de commande dans l'export.

**Formules.** Une cellule comme `=SUM(A1:A9)` peut être exécutée par un tableur. La [page OWASP sur l'injection CSV](https://community.owasp.org/attacks/CSV_Injection) liste les premiers caractères à risque. Le script ajoute une apostrophe en tête, mais l'OWASP prévient qu'Excel peut retirer cette protection après enregistrement et réouverture, et qu'aucune méthode ne convient à tous les programmes. Traite les fichiers d'inconnus comme non fiables.

## Étape 5 : le lancer sur ton propre fichier

Remplace l'échantillon `RAW` par `open("orders.csv", "rb").read()`, modifie `RULES`, supprime le dernier `assert`, qui ne correspond qu'aux comptes de l'échantillon, et écris le résultat :

```text
with open("orders_clean.csv", "w", newline="", encoding="utf-8-sig") as f:
    f.write(to_csv(header, good))
```

Ensuite, rapproche les chiffres. Compte les enregistrements, compare un total que tu connais du système source et ouvre dix lignes propres au hasard à côté des originales. Lis chaque enregistrement rejeté. Si beaucoup partagent un même motif, une règle manque ; ajoute-la et relance tout le fichier. Ne modifie pas la sortie à la main.

## Pour aller plus loin : gros fichiers et exécutions répétées

Cette version garde tout le fichier en mémoire, ce qui convient aux exports modestes. Pour les gros, lis et écris enregistrement par enregistrement et ne conserve qu'un ensemble de clés pour détecter les doublons. Des bibliothèques comme pandas offrent plus d'outils, au prix d'une dépendance et d'une devinette de types qu'il faut maîtriser.

Garde les règles et un petit fichier de test à côté du script. Quand un nouveau type de désordre apparaît, ajoute d'abord une ligne au fichier de test, puis change la règle. Si le travail vit dans un tableur et que le problème est une formule plutôt que l'import, utilise notre guide [IA pour Excel](@guide:ai-for-excel). Les règles suggérées par l'IA peuvent être fausses avec aplomb, comme d'autres [hallucinations](@guide:hallucination) ; la [checklist de vérification des faits](@res:hallucination) est une habitude utile.

## Questions fréquentes

### Puis-je simplement envoyer le CSV à un outil d'IA et lui demander de le nettoyer ?

Pour un fichier minuscule et non sensible, tu peux essayer, mais tu dois vérifier chaque ligne. Un script rend les changements contrôlables et reproductibles.

### Pourquoi ne pas supprimer automatiquement les mauvaises lignes ?

Une ligne rejetée peut être une vraie commande avec une faute de frappe. Garde-la avec son motif pour que quelqu'un la corrige à la source.

### Comment nettoyer des dates aux formats mélangés ?

Liste, dans l'ordre, les formats que tu sais produits par la source. N'ajoute jamais à la fois jour en premier et mois en premier pour le même motif : les valeurs ambiguës seraient lues par celui qui vient en premier.

### Le script modifie-t-il mon fichier d'origine ?

Non. L'échantillon lit des octets depuis une chaîne, et la version avec fichier ne fait que lire l'entrée. Écris dans un fichier portant un autre nom.
