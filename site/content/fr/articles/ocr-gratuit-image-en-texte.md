---
id: ocr-text
title: OCR gratuit : extraire le texte d'une photo ou d'un PDF scanné
seo_title: OCR gratuit : copier le texte de photos et PDF scannés
description: Photo ou PDF scanné en texte, gratuitement : téléphone, Windows, Google Docs, Tesseract, OCRmyPDF et un script Python qui repère les erreurs.
order: 214
category: workflows
tags: OCR|PDF scanné|outils gratuits
tagkeys: ocr|pdf|free-tools
flow: Obtenir une image propre>Choisir un outil>Extraire le texte>Vérifier chiffres et noms>Conserver avec l'original
glance: Une photo=outils texte du téléphone ou de Windows|PDF scanné=OCRmyPDF|Toujours vérifier=chiffres, noms, tableaux
anchors: OCR gratuit|copier le texte d'une image|rendre un PDF scanné interrogeable|vérifier les erreurs d'OCR
sources: Aide Google Drive : convertir des PDF et des photos en texte|https://support.google.com/drive/answer/176692?hl=en;;Apple : copier du texte d'une photo avec Texte en direct|https://support.apple.com/guide/iphone/interact-with-content-in-a-photo-or-video-iph37fdd714b/ios;;Microsoft : utiliser l'Outil Capture d'écran|https://support.microsoft.com/en-us/windows/use-snipping-tool-to-capture-screenshots-00246869-1843-655f-f220-97299b865f6b;;Microsoft : copier le texte d'images dans OneNote|https://support.microsoft.com/en-us/office/copy-text-from-pictures-and-file-printouts-using-ocr-in-onenote-93a70a2f-ebcd-42dc-9f0b-19b09fd775b4;;Tesseract : améliorer la qualité du résultat|https://tesseract-ocr.github.io/tessdoc/ImproveQuality.html;;Tesseract : utilisation en ligne de commande|https://tesseract-ocr.github.io/tessdoc/Command-Line-Usage.html;;Tesseract : fichiers de données de langues|https://tesseract-ocr.github.io/tessdoc/Data-Files-in-different-versions.html;;OCRmyPDF : introduction|https://ocrmypdf.readthedocs.io/en/latest/introduction.html;;OCRmyPDF : recettes|https://ocrmypdf.readthedocs.io/en/latest/cookbook.html
related: ai-summarize-documents, ai-for-excel, canva-ai-slides, hallucination, ai-privacy-checklist
level: Débutant
value: Un tableau de décision des voies d'OCR gratuites et une vérification Python exécutable qui trouve les chiffres faux grâce au taux d'erreur par caractère, aux mots mêlés et aux totaux recalculés.
format: troubleshooting
opening: question
date: 2027-02-02
publish_at: 2027-02-02T10:00
verified: 2026-12-05
code_test: run
approved: 2026-12-05 owner standing rule 2026-12-04: web articles publish when QA passes; translation reviewed by a separate AI agent (owner decision 2026-12-05 relayed by coordinating session: no native review)
---

Besoin des mots d'une image ou d'un scan sans les retaper ? Utilise ce que tu as déjà. Pour une seule photo, sers-toi de l'outil texte de ton téléphone ou de ton ordinateur. Pour une image ou un petit PDF que tu as le droit d'envoyer, ouvre-le avec Google Docs depuis Google Drive. Pour un PDF scanné que tu veux garder privé et interrogeable, lance **OCRmyPDF** sur ton propre ordinateur. Vérifie ensuite chaque chiffre et chaque nom sur l'original, car l'OCR commet des erreurs silencieuses.

OCR signifie reconnaissance optique de caractères : un logiciel regarde une image de lettres et devine de quels caractères il s'agit. Le mot « devine » compte. Un scan qui te paraît parfait peut quand même transformer un 7 en 1.

## Choisir la voie avec un seul tableau

| Ton document | Voie gratuite | Reste sur ton appareil ? | Attention à |
| --- | --- | --- | --- |
| Une photo enregistrée sur iPhone | Texte en direct | Voir les conditions de confidentialité d'Apple | Pas disponible dans toutes les langues ou régions |
| Quelque chose à l'écran sous Windows 11 | Outil Capture d'écran, Text actions | Oui, selon Microsoft | Copier, coller, puis vérifier |
| Une image dans tes notes | OneNote, Copy Text from Picture | Dépend de ta synchronisation | La reconnaissance peut prendre un moment |
| Une image ou un petit PDF | Google Drive, ouvrir avec Google Docs | Non, le fichier est envoyé | Tableaux et colonnes souvent perdus |
| PDF scanné, nombreuses pages | OCRmyPDF | Oui | Installation et terminal |
| Images isolées dans un script | Tesseract | Oui | La qualité d'image compte énormément |

Avant d'envoyer où que ce soit des pièces d'identité, des dossiers médicaux ou des contrats, lis la [checklist des réglages de confidentialité](@guide:ai-privacy-checklist). Si tu n'as pas le droit de partager le document, garde-le en local.

## Voie 1 : l'outil que tu as déjà

**iPhone.** Le [guide d'Apple](https://support.apple.com/guide/iphone/interact-with-content-in-a-photo-or-video-iph37fdd714b/ios) le décrit ainsi : vérifie que Texte en direct est activé dans les réglages Langue et région, ouvre la photo, touche le bouton de détection de texte, sélectionne le texte et copie-le. Colle-le dans une note. Texte en direct n'est pas proposé pour toutes les langues et régions : vérifie que la tienne est couverte.

**Windows 11.** La [page de Microsoft sur l'Outil Capture d'écran](https://support.microsoft.com/en-us/windows/use-snipping-tool-to-capture-screenshots-00246869-1843-655f-f220-97299b865f6b) indique de faire une capture, de choisir **Text actions** (actions sur le texte), puis de copier tout ou partie du texte. Microsoft précise que cette reconnaissance s'exécute localement sur ton appareil.

**OneNote.** Insère l'image, fais un clic droit dessus et choisis **Copy Text from Picture** (copier le texte de l'image). Pour une impression de plusieurs pages, OneNote peut copier une page ou toutes. [Microsoft signale](https://support.microsoft.com/en-us/office/copy-text-from-pictures-and-file-printouts-using-ocr-in-onenote-93a70a2f-ebcd-42dc-9f0b-19b09fd775b4) que la commande peut ne pas apparaître tout de suite tant que l'image est en cours de traitement.

## Voie 2 : de Google Drive à Google Docs

Sur un ordinateur, envoie le fichier dans Drive, fais un clic droit, choisis **Ouvrir avec**, puis **Google Docs**. Tu obtiens un nouveau document contenant le texte reconnu.

La [page d'aide de Google](https://support.google.com/drive/answer/176692?hl=en) fixe des conditions à connaître avant d'accuser l'outil :

- Le fichier doit faire 2 Mo au maximum.
- Le texte doit mesurer au moins 10 pixels de haut.
- La page doit être à l'endroit : fais-la pivoter d'abord.
- Les images nettes, à l'éclairage uniforme et bien contrastées donnent les meilleurs résultats, tout comme les polices courantes.
- Le gras, l'italique et les sauts de ligne sont probablement conservés. Les listes, tableaux, colonnes et notes de bas de page probablement pas.

Si ton PDF est plus gros, découpe-le ou utilise la voie locale ci-dessous.

## Voie 3 : locale et privée, pour les PDF scannés

[OCRmyPDF](https://ocrmypdf.readthedocs.io/en/latest/introduction.html) est open source. Il utilise le moteur Tesseract et ajoute une couche de texte à un PDF scanné : tu peux chercher et copier tandis que la page garde l'aspect du scan. Après l'installation (suis sa documentation pour ton système), la commande de base est :

```bash
ocrmypdf -l eng input.pdf output.pdf
```

Options utiles tirées des [recettes](https://ocrmypdf.readthedocs.io/en/latest/cookbook.html) :

- `-l eng+fra` pour des langues mélangées ; chaque pack de langue doit être installé. Sans `-l`, l'anglais est supposé.
- `--deskew` redresse les pages légèrement inclinées.
- `--rotate-pages` corrige les pages couchées ou à l'envers.
- `--sidecar output.txt` écrit aussi le texte reconnu dans un fichier brut.

Si le PDF contient déjà du texte, le programme s'arrête par défaut avec une erreur. C'est un indice que tu n'as peut-être pas besoin d'OCR : essaie d'abord de sélectionner du texte dans ton lecteur PDF.

Pour une seule image, la [ligne de commande de Tesseract](https://tesseract-ocr.github.io/tessdoc/Command-Line-Usage.html) affiche le texte à l'écran avec `-` comme nom de sortie :

```bash
tesseract page.png - -l eng
```

Sa [liste de langues](https://tesseract-ocr.github.io/tessdoc/Data-Files-in-different-versions.html) donne un code à chaque langue, comme `vie` pour le vietnamien. Ajouter `tsv` à la fin de la commande produit un tableau avec une colonne `conf`, un indice de confiance pour chaque mot reconnu. Les valeurs basses indiquent où regarder en premier. Une valeur haute ne prouve pas que c'est juste.

## Quand le résultat est du charabia

Corrige l'image avant de changer d'outil. Le [guide qualité de Tesseract](https://tesseract-ocr.github.io/tessdoc/ImproveQuality.html) liste les causes habituelles :

| Symptôme | Cause probable | À essayer |
| --- | --- | --- |
| Beaucoup de lettres fausses partout | Résolution trop faible | Rescanner à 300 DPI ou plus |
| Lignes fusionnées ou mélangées | Page inclinée | Redresser ou reprendre la photo bien de face |
| Symboles étranges sur les bords | Bordures sombres du scanner | Les rogner |
| Résultat vide ou médiocre sur un recadrage serré | Aucune marge, ou marge énorme | Laisser une petite bordure |
| Mouchetures lues comme de la ponctuation | Bruit | Meilleur éclairage, scan plus propre |
| Valeurs de tableau en désordre | Mise en page non comprise | Recadrer les colonnes, ou saisir le tableau |

Avec un téléphone, tiens-le parallèle à la page, éclaire de côté pour éviter les reflets et remplis le cadre avec la page.

L'écriture manuscrite est un autre problème. La documentation d'OCRmyPDF dit qu'il ne sait pas la reconnaître. Elle prévient aussi que l'ordre de lecture sur plusieurs colonnes peut être faux et que le logiciel peut produire du charabia.

## Contrôler les erreurs, pas seulement survoler

Survoler laisse passer précisément les erreurs qui coûtent de l'argent. Utilise trois contrôles peu coûteux :

1. **Mesure** sur un échantillon : tape quelques lignes à la main et compare.
2. **Signale les mots suspects** qui mêlent lettres et chiffres, comme `B1ue`.
3. **Recalcule** tout ce qui comporte de l'arithmétique : montants par ligne et totaux.

Enregistre ceci sous `check_ocr.py` et lance `python3 check_ocr.py`. Il n'utilise que la bibliothèque standard. Le reçu est **inventé à la main** pour illustrer la méthode ; aucun moteur d'OCR ne l'a produit.

```python
import re
from unicodedata import normalize

# Made-up sample: a pretend receipt. TRUTH is typed by hand from the picture,
# OCR imitates typical misreadings. No OCR engine produced it.
TRUTH = """Notebook 2 x 15000 = 30000
Blue pen 3 x 5000 = 15000
Folder 1 x 12000 = 12000
TOTAL 57000"""
OCR = """Notebook 2 x 15000 = 30000
B1ue pen 3 x 5000 = 15000
Folder 1 x 12000 = 12O00
TOTAL 51000"""


def edit_distance(a, b):
    row = list(range(len(b) + 1))
    for i, x in enumerate(a, 1):
        new = [i]
        for j, y in enumerate(b, 1):
            new.append(min(row[j] + 1, new[j - 1] + 1, row[j - 1] + (x != y)))
        row = new
    return row[-1]


def error_rate(truth, got):
    truth, got = normalize("NFC", truth), normalize("NFC", got)
    return edit_distance(truth, got) / len(truth)


def mixed_tokens(text):
    """Words that contain both letters and digits: B1ue, 12O00."""
    return [w for w in re.findall(r"\w+", text)
            if re.search(r"\d", w) and re.search(r"[^\W\d_]", w)]


def check_sums(text):
    problems, running = [], 0
    for n, line in enumerate(text.splitlines(), 1):
        item = re.search(r"(\d+) x (\d+) = (\w+)$", line)
        total = re.search(r"^TOTAL (\w+)$", line)
        if item:
            qty, price, shown = item.groups()
            amount = int(qty) * int(price)
            running += amount
            if shown != str(amount):
                problems.append(f"line {n}: {qty} x {price} is {amount}, text says {shown}")
        elif total and total.group(1) != str(running):
            problems.append(f"line {n}: items add to {running}, text says {total.group(1)}")
    return problems


print(f"character error rate: {error_rate(TRUTH, OCR):.1%}")
print("mixed tokens:", mixed_tokens(OCR))
for p in check_sums(OCR):
    print(p)

assert edit_distance(TRUTH, OCR) == 3
assert mixed_tokens(OCR) == ["B1ue", "12O00"]
assert len(check_sums(OCR)) == 2
assert check_sums(TRUTH) == [] and mixed_tokens(TRUTH) == []
```

Il affiche :

```text
character error rate: 3.4%
mixed tokens: ['B1ue', '12O00']
line 3: 1 x 12000 is 12000, text says 12O00
line 4: items add to 57000, text says 51000
```

Trois caractères faux donnent un taux d'erreur de seulement 3,4 pour cent, ce qui paraît correct. Pourtant le total est faux. La troisième erreur, 57000 lu comme 51000, ne mêle aucune lettre aux chiffres : seul le contrôle arithmétique la détecte. C'est pourquoi un seul score ne suffit pas.

Adapte les motifs de `check_sums` à ta propre mise en page et remplace `TRUTH` et `OCR` par ton texte. Mets à jour ou supprime les lignes `assert`, qui figent les résultats de l'échantillon.

## Nettoyer avec un assistant IA

Un assistant de discussion peut réparer des retours à la ligne cassés ou transformer des lignes en tableau. Il peut aussi « corriger » un chiffre en silence ou inventer un mot manquant, une forme d'[hallucination](@guide:hallucination). Demande-lui de ne modifier aucun caractère sans ton accord, de marquer les parties illisibles par `[?]`, puis compare sa sortie au texte de l'OCR, pas seulement à ta mémoire.

Pour les longs documents, vois [comment résumer un PDF avec l'IA](@guide:ai-summarize-documents), et lance d'abord l'OCR. Pour déplacer des tableaux dans un tableur, lis [l'IA pour Excel](@guide:ai-for-excel). Garde à portée la [checklist de vérification des faits](@res:hallucination) pour les chiffres que tu citeras.

## Pour aller plus loin

**Taux d'erreur par caractère et par mot.** Le script calcule la distance d'édition (insertions, suppressions, substitutions) divisée par la longueur du texte de référence. Le taux d'erreur par mot fait de même avec les mots et se montre plus sévère, puisqu'une seule lettre fausse gâche le mot entier. Les deux exigent une référence fiable tapée par une personne.

**Unicode compte pour les langues accentuées.** La même lettre accentuée peut être stockée comme un seul point de code ou comme une lettre plus un signe. Le script normalise d'abord les deux textes sous une même forme, pour qu'un texte visuellement identique ne soit pas compté comme une erreur.

**Échantillonne là où ça fait mal.** Sur une longue archive, contrôle des pages des pires scans, pas seulement la première. Vérifie chaque chiffre de tout document juridique, médical ou financier, quel que soit le taux d'erreur.

**Conserve l'original.** La sortie de l'OCR est une copie de commodité. Le scan reste la preuve : garde les deux et nomme-les de la même façon.

## Là où cela ne marche pas

Les polices stylisées, les tampons sur le texte, le papier thermique pâli, l'écriture manuscrite et les mises en page denses à plusieurs colonnes mettent souvent les outils gratuits en échec. Dans ces cas, taper à la main peut être plus rapide que corriger. Le contrôle arithmétique n'aide que là où les chiffres doivent concorder ; il ne peut pas vérifier un numéro de compte faux ni un nom mal lu.

## À retenir

- Utilise l'outil intégré du téléphone ou de Windows pour une seule image.
- Utilise OCRmyPDF quand un PDF scanné doit rester sur ton ordinateur.
- Améliore l'image avant de changer d'outil.
- Vérifie les chiffres et les noms, et recalcule les totaux.
- Garde le scan original à côté du texte.

## Questions fréquentes

### L'OCR gratuit suffit-il pour des factures ?

Souvent pour un premier jet, jamais sans vérification. Recalcule les totaux et compare les identifiants caractère par caractère.

### Comment savoir si un PDF est scanné ?

Essaie de sélectionner une phrase dans ton lecteur. Si tu ne peux sélectionner que la page entière comme image, c'est probablement un scan.

### L'OCR peut-il conserver la mise en page de mon tableau ?

N'y compte pas. Google dit que les tableaux et colonnes ne sont probablement pas détectés, et le guide de Tesseract dit que les tableaux sont difficiles sans travail de mise en page supplémentaire.

### Est-il sûr d'envoyer un document pour l'OCR ?

Cela dépend du document et du service. Pour des contenus sensibles, préfère un outil local et lis les conditions du service sur les données.

Ensuite : [utiliser l'IA pour résumer le texte extrait](@guide:ai-summarize-documents).
