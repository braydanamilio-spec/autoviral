---
id: spot-ai-images
title: Comment savoir si une image est générée par IA (et limites)
seo_title: Savoir si une image est générée par IA
description: Vérifie si une image vient d'une IA : source, Content Credentials, étiquettes IPTC, détecteurs de filigrane et indices visuels, avec leurs limites.
order: 218
category: workflows
tags: images IA|provenance du contenu|vérification
tagkeys: ai-images|content-provenance|verification
flow: Trouver la source>Lire la provenance>Vérifier le filigrane>Inspecter les pixels>Décider
glance: Meilleur premier réflexe=trouver la source|Un résultat négatif prouve=très peu|En cas de doute=ne pas partager
anchors: comment savoir si une image est générée par IA|repérer les images IA|cette photo est-elle une IA|vérifier les Content Credentials
sources: C2PA : document explicatif|https://spec.c2pa.org/specifications/specifications/2.2/explainer/Explainer.html;;C2PA : FAQ|https://c2pa.org/faqs/;;Google : vérifier un contenu généré par IA dans Gemini|https://support.google.com/gemini/answer/16722517;;IPTC : guide des métadonnées photo|https://www.iptc.org/std/photometadata/documentation/userguide/;;FBI IC3 : IA générative et fraude|https://www.ic3.gov/PSA/2024/PSA241203
related: safety, hallucination, ai-crawlers, free-ai-image-generators, ai-privacy-checklist, voice-clone-scams
level: Débutant
value: Un tableau succès ou échec pour chaque vérification et un script hors ligne qui cherche des marqueurs de provenance, avec ses limites énoncées.
format: checklist
opening: direct-answer
date: 2027-02-09
publish_at: 2027-02-09T10:00
verified: 2026-12-05
code_test: run
approved: 2026-12-05 owner standing rule 2026-12-04: web articles publish when QA passes; translation reviewed by a separate AI agent (owner decision 2026-12-05 relayed by coordinating session: no native review)
---

Tu ne peux pas savoir de façon fiable, rien qu'en la regardant, si une image a été générée par une IA. L'approche la plus utile combine quatre vérifications, dans cet ordre : **trouver d'où vient l'image**, **lire les données de provenance du fichier**, **interroger un détecteur de filigrane qui couvre l'outil probable**, et seulement ensuite **chercher des défauts visuels**. Un résultat positif venant d'un signal digne de confiance peut t'apprendre quelque chose. Un résultat négatif ne prouve presque jamais que l'image est réelle.

La réponse honnête à « est-ce de l'IA ? » est donc souvent « je ne peux pas le dire ». C'est tout de même utile : si une image cherche à te faire payer, partager ou paniquer, ne pas pouvoir la confirmer est une raison suffisante d'attendre.

## Ce que chaque vérification peut dire ou non

| Vérification | Un résultat positif signifie | Un résultat négatif signifie |
| --- | --- | --- |
| Source d'origine | Quelqu'un de responsable l'a publiée, avec du contexte | Tu ne l'as pas encore trouvée |
| Content Credentials | Il existe un enregistrement signé de l'origine et des retouches | Rien : ils sont facultatifs et peuvent être retirés |
| Étiquette de source IPTC | Le fichier déclare une source IA | Rien : les étiquettes peuvent manquer ou être effacées |
| Détecteur de filigrane | Le filigrane qu'il connaît a été trouvé | Seulement que ce filigrane n'a pas été détecté |
| Inspection visuelle | Une raison de douter | Rien : une image propre peut quand même être générée |

Lis la colonne de droite deux fois. C'est là que se produisent la plupart des erreurs.

## Étape 1 : trouve la source avant de zoomer

Demande-toi qui l'a publiée en premier, quand, et ce que cette personne dit qu'elle montre. Lance une recherche d'image inversée dans un moteur de recherche que tu utilises déjà. Cherche une copie plus ancienne, une version plus grande, ou un média ou un compte officiel qui en a pris la responsabilité.

Cette étape détecte aussi un problème qu'aucun détecteur d'IA ne verra : une **vraie photo avec une fausse légende**. Une ancienne photo d'inondation présentée comme celle d'aujourd'hui n'est pas du tout synthétique, et elle trompe pourtant.

Si l'affirmation compte, applique les mêmes réflexes que pour des réponses textuelles. La [checklist de vérification des réponses IA](@res:hallucination) est une liste courte pour cela.

## Étape 2 : lis les données de provenance

Certains appareils photo, logiciels de retouche et générateurs joignent des **Content Credentials**, fondés sur la norme C2PA. Le [document explicatif de la C2PA](https://spec.c2pa.org/specifications/specifications/2.2/explainer/Explainer.html) les décrit comme un enregistrement de la provenance d'un fichier, lié à lui par cryptographie. Les modifications qui rompent le lien entre l'enregistrement et le fichier peuvent être détectées.

Le même document est clair sur les limites :

- La provenance seule ne peut pas te dire si le contenu est vrai ou exact.
- L'historique peut être incomplet, par exemple après une retouche dans un outil qui ne l'enregistre pas.
- Ces informations sont facultatives : leur absence ne rend pas une image indigne de confiance.

La [FAQ de la C2PA](https://c2pa.org/faqs/) indique aussi que les données peuvent être séparées du fichier. Des filigranes ou empreintes invisibles peuvent aider à les retrouver, mais tu ne dois pas compter dessus pour chaque image.

Un second signal, plus simple, est un champ de métadonnées appelé Digital Source Type. Le [guide IPTC des métadonnées photo](https://www.iptc.org/std/photometadata/documentation/userguide/) indique que les médias générés par IA doivent utiliser la valeur `trainedAlgorithmicMedia`. C'est une déclaration écrite dans le fichier, pas une conclusion d'expertise.

## Une vérification locale rapide avec Python

Ce script cherche dans un fichier quelques-uns de ces marqueurs textuels. Il fonctionne hors ligne, n'utilise que la bibliothèque standard et n'envoie rien. C'est important quand l'image est privée.

```python
import sys
from pathlib import Path

# Byte strings worth noticing (compared in lower case).
MARKERS = {
    b"c2pa": "mentions c2pa",
    b"trainedalgorithmicmedia": "AI source label",
    b"compositewithtrainedalgorithmicmedia": "AI-composite label",
    b"compositesynthetic": "synthetic composite label",
}


def scan(data):
    low = data.lower()
    return [label for marker, label in MARKERS.items() if marker in low]


def report(name, data):
    found = scan(data)
    print(f"{name}: " + ("; ".join(found) if found else "no marker found (this proves nothing)"))
    return found


if len(sys.argv) > 1:
    for arg in sys.argv[1:]:
        report(arg, Path(arg).read_bytes())
else:
    # Self-test on made-up bytes. These are not real image files.
    a = report("demo-labelled", b"....Iptc4xmpExt:DigitalSourceType=trainedAlgorithmicMedia....")
    b = report("demo-credentials", b"....jumb....c2pa....")
    c = report("demo-stripped", b"....pixels only....")
    assert a == ["AI source label"] and b == ["mentions c2pa"] and c == []
```

Enregistre-le sous `scan_marks.py`. Lance `python3 scan_marks.py photo.jpg` sur ton propre fichier, ou lance-le sans argument pour l'autotest, qui affiche :

```text
demo-labelled: AI source label
demo-credentials: mentions c2pa
demo-stripped: no marker found (this proves nothing)
```

Sois précis sur ce que vaut un résultat positif. Le script **ne vérifie aucune signature**. Il remarque seulement que certaines lettres apparaissent quelque part dans le fichier. N'importe qui peut taper ces lettres dans un fichier, et des données compressées ou stockées ailleurs lui échapperont. Considère un résultat positif comme une raison d'examiner les Content Credentials avec un vrai outil de vérification.

Travaille sur le fichier d'origine quand tu le peux. Une capture d'écran est une nouvelle image de l'écran : n'attends pas qu'elle porte les métadonnées du fichier d'origine. Demande à l'expéditeur le fichier lui-même.

## Étape 3 : utilise un détecteur de filigrane en connaissant sa portée

Google intègre un filigrane invisible appelé SynthID dans les contenus de ses modèles d'IA, et l'application Gemini peut le rechercher. Selon la [page d'aide de Google](https://support.google.com/gemini/answer/16722517) :

- La recherche de filigrane ne reconnaît que les contenus créés avec les outils d'IA de Google.
- Si SynthID n'est pas détecté, un autre système d'IA peut tout de même avoir créé l'image.
- Le résultat peut être non concluant, par exemple quand il y a trop peu de détails pour porter un filigrane ou quand une retouche était très petite.
- Gemini peut aussi lire les Content Credentials de version 2.2 et ultérieure des produits répertoriés ; les métadonnées stockées à distance ne sont pas prises en charge.
- Il existe des limites de taille de fichier et un quota quotidien.

« Gemini n'a pas trouvé de SynthID » est donc une affirmation étroite, pas un certificat d'authenticité. De plus, l'envoi transmet le fichier à un tiers. N'envoie pas de pièces d'identité, d'images médicales ou de photos privées d'autres personnes sans réfléchir ; vois la [checklist des réglages de confidentialité IA](@guide:ai-privacy-checklist).

Les sites qui promettent un score unique de « probabilité d'IA » méritent la prudence. Demande sur quels générateurs ils ont été testés, ce qu'ils font des fichiers redimensionnés ou recompressés, et où les preuves sont publiées. Si tu ne trouves pas, ne prends pas le score pour une preuve.

## Étape 4 : regarde l'image, en dernier

L'[annonce publique du FBI sur la fraude à l'IA générative](https://www.ic3.gov/PSA/2024/PSA241203) suggère de chercher des imperfections comme des mains ou des pieds déformés, des dents ou des yeux irréalistes, des visages étranges, des accessoires invraisemblables, des ombres inexactes, des filigranes et des mouvements bizarres en vidéo.

Un ordre pratique pour une image fixe :

1. Mains, oreilles, dents et yeux.
2. Texte sur les panneaux, badges et emballages.
3. Ombres et reflets : s'accordent-ils sur la position de la lumière ?
4. Contours où les cheveux, les lunettes ou les bijoux rencontrent l'arrière-plan.
5. Détails répétés ou fondus dans les foules et les motifs.

Ce sont des indices, pas des tests. De vraies photos peuvent paraître étranges à cause du flou de mouvement, des filtres, de la compression ou des réglages d'embellissement. Les générateurs évoluent : un défaut autrefois fréquent peut ne pas apparaître sur la prochaine image que tu verras. Si tu veux comprendre comment ces images sont produites, lis le guide des [générateurs d'images IA gratuits](@guide:free-ai-image-generators).

## Un exemple de décision

Imagine une photo transférée montrant un pont effondré dans ta ville, avec la demande de la partager tout de suite.

- Tu cherches et ne trouves aucune autorité locale ni aucun média qui le signale.
- Le fichier n'a pas de Content Credentials, ce qui ne t'apprend rien.
- La recherche de filigrane ne signale rien, ce qui n'écarte que ce qu'elle peut voir.
- Un garde-corps semble tordu de façon curieuse, ce qui peut venir des dégâts, de la compression ou de la génération.

La bonne conclusion est **non vérifié**. Ne la partage pas. Tu n'as pas besoin de prouver qu'elle est fausse pour refuser de la transmettre.

## Quand de l'argent ou la sécurité sont en jeu

Une fausse image n'est souvent qu'une partie d'une arnaque : un « proche » à l'hôpital, un « colis » avec la photo d'un dommage, le profil de quelqu'un que tu n'as jamais rencontré. Dans ces cas, arrête d'analyser les pixels et vérifie la personne par un canal en lequel tu as déjà confiance. Le guide sur les [appels frauduleux avec voix IA et deepfakes](@guide:voice-clone-scams) explique comment mettre cela en place avec ta famille.

Pour les habitudes quotidiennes avec les outils d'IA, le [guide pour utiliser l'IA en sécurité](@guide:safety) et la [checklist imprimable d'usage sûr de l'IA](@res:safety) sont de bons compagnons. Si tu publies toi-même des images, indique quand l'IA les a créées ou modifiées ; notre page sur le [contenu généré par IA](@page:ai) montre une façon de le déclarer.

## Pour aller plus loin : vérifier une signature ou deviner

Deux sortes d'outils se confondent facilement. Un **vérificateur de provenance** contrôle une signature : cet enregistrement a-t-il été signé, et correspond-il toujours au fichier ? Un **détecteur** estime quelque chose à partir du contenu ou cherche une marque cachée. Le premier peut être catégorique sur l'enregistrement tout en ne disant rien des fichiers qui n'en ont pas. Le second peut couvrir des fichiers sans métadonnées, mais seulement dans la limite de sa méthode.

Même une signature valide laisse une question : fais-tu confiance au signataire, et qu'a-t-il affirmé exactement ? Le document explicatif de la C2PA n'attribue à un signataire que certaines assertions précises et listées, et indique que l'identité n'est pas couverte par la seule spécification de base. Lis ce que dit l'enregistrement au lieu de t'arrêter à un badge.

## À retenir

- Commence par la source, pas par les pixels.
- Un résultat positif peut t'informer ; un résultat négatif prouve très peu.
- Sache quels générateurs un détecteur couvre.
- Quand quelqu'un veut de l'argent ou une action urgente, vérifie la personne plutôt que l'image.

## Questions fréquentes

### Un outil peut-il affirmer avec certitude qu'une photo est réelle ?

Pas à partir de l'absence de signaux. Une provenance valide, d'un signataire en qui tu as confiance, peut étayer l'origine d'un fichier. Elle ne prouve toujours pas que la scène signifie ce que la légende prétend.

### Retirer les métadonnées signifie-t-il que quelqu'un cache quelque chose ?

Pas forcément. Les métadonnées peuvent se perdre lors d'une copie ordinaire, d'une capture d'écran ou d'un traitement. Des données manquantes sont simplement manquantes.

### Puis-je me fier à mes yeux pour les visages ?

Sers-t'en pour éveiller un doute, pas pour le trancher. Vérifie la source et, pour les demandes de personnes que tu connais, appelle-les sur un numéro enregistré.

### Que dire si je n'arrive pas à décider ?

Dis « Je n'ai pas pu vérifier cette image » et énumère ce que tu as vérifié. C'est plus utile qu'une supposition pleine d'assurance.
