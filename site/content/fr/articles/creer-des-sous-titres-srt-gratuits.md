---
id: srt-subtitles
title: Créer des sous-titres SRT gratuits et les corriger
seo_title: Créer des sous-titres SRT gratuits (et les corriger)
description: Crée des sous-titres SRT gratuits par reconnaissance vocale dans ton navigateur, puis corrige mots, lignes et calage avec un script Python.
order: 205
category: workflows
tags: sous-titres SRT|reconnaissance vocale|vidéo
tagkeys: subtitles|speech-to-text|video
flow: Transcrire>Corriger les mots>Régler les lignes>Régler le calage>Vérifier>Mettre en ligne
glance: Coût=gratuit, dans ton navigateur|Fichier=.srt en UTF-8 brut|Indispensable=relire chaque ligne toi-même
anchors: comment faire des sous-titres SRT|générateur SRT gratuit|corriger le décalage des sous-titres|sous-titres par reconnaissance vocale
sources: Aide YouTube : fichiers de sous-titres pris en charge|https://support.google.com/youtube/answer/2734698;;Netflix : exigences générales Timed Text|https://partnerhelp.netflixstudios.com/hc/en-us/articles/215758617-Timed-Text-Style-Guide-General-Requirements;;Netflix : guide de style des sous-titres en anglais (États-Unis)|https://partnerhelp.netflixstudios.com/hc/en-us/articles/217350977-English-USA-Timed-Text-Style-Guide;;Fiche du modèle Whisper d'OpenAI|https://github.com/openai/whisper/blob/main/model-card.md;;MDN : format WebVTT|https://developer.mozilla.org/en-US/docs/Web/API/WebVTT_API/Web_Video_Text_Tracks_Format;;Aide YouTube : ajouter des sous-titres|https://support.google.com/youtube/answer/2734796
related: free-ai-video-tools, ai-for-youtube-creators, youtube-subtitles-fix, free-workflow, ai-meeting-notes
level: Beginner
value: Un script testé, bibliothèque standard uniquement, qui trouve les chevauchements et les sous-titres difficiles à lire et décale les temps, plus un tableau de réparation symptôme par symptôme.
format: troubleshooting-walkthrough
opening: direct-answer
date: 2026-12-30
publish_at: 2026-12-30T10:00
verified: 2026-12-05
code_test: run
approved: 2026-12-05 owner standing rule 2026-12-04: web articles publish when QA passes; translation reviewed by a separate AI agent (owner decision 2026-12-05 relayed by coordinating session: no native review)
---

Pour créer des sous-titres SRT gratuitement, ouvre le [Studio de sous-titres](/fr/apps/subtitle-studio/), ajoute ta vidéo ou ton audio sous « Sous-titres auto depuis un audio ou une vidéo », choisis la langue parlée, appuie sur **Créer les sous-titres**, corrige le texte dans la zone de saisie et télécharge le fichier `.srt`. La reconnaissance vocale (Whisper) tourne dans ton navigateur : le modèle est téléchargé, ton enregistrement n'est pas envoyé. Le brouillon aura quand même besoin d'une relecture humaine.

## Ce que contient un fichier SRT

Un fichier SRT est du texte brut. Chaque sous-titre (un bloc, ou « cue ») comporte un numéro, une plage de temps, une ou plusieurs lignes de texte, puis une ligne vide :

```text
1
00:00:01,000 --> 00:00:03,500
Bonjour et bienvenue.

2
00:00:03,600 --> 00:00:06,000
Aujourd'hui, on crée des sous-titres.
```

Le temps s'écrit en heures, minutes, secondes, puis une **virgule** et les millisecondes. [La page d'aide de YouTube](https://support.google.com/youtube/answer/2734698) range SubRip (.srt) parmi ses formats de base, indique que le fichier doit être en UTF-8 brut et que le balisage de style n'est pas reconnu. WebVTT est un proche cousin, mais il commence par la ligne `WEBVTT` et met un [point avant les millisecondes](https://developer.mozilla.org/en-US/docs/Web/API/WebVTT_API/Web_Video_Text_Tracks_Format). Renommer un `.vtt` en `.srt` ne le convertit donc pas.

## Faire le premier brouillon

Deux de nos outils gratuits produisent un SRT. Choisis selon ce que tu devras faire ensuite.

| | [Transcription audio en texte](/fr/apps/speech-to-text/) | [Studio de sous-titres](/fr/apps/subtitle-studio/) |
| --- | --- | --- |
| Entrée | Fichier audio, vidéo ou microphone | Fichier audio ou vidéo, ou un .srt, .vtt, .ass existant |
| Origine des temps | Horodatages par segment de Whisper | Horodatages par mot de Whisper, regroupés en blocs |
| Modèles | tiny (environ 44 Mo), base (environ 80 Mo) | tiny (environ 41 Mo), base (environ 77 Mo) |
| Téléchargements | .txt, .srt, .vtt | SRT, WebVTT, ASS |
| Réglage de la longueur de ligne | Non | 32, 37, 42 caractères ou désactivé ; 1 ou 2 lignes |
| Idéal pour | Une transcription avec un fichier de sous-titres rapide | Des sous-titres que tu comptes réparer |

Les étapes dans le Studio de sous-titres :

1. Fais défiler jusqu'à la section des sous-titres automatiques et ajoute ton fichier.
2. Choisis un modèle. Essaie d'abord base si ton appareil le supporte, et tiny s'il est trop lent.
3. Choisis la langue parlée plutôt que la détection automatique quand tu la connais.
4. Appuie sur **Créer les sous-titres** et patiente. Le premier lancement télécharge le modèle.
5. Les blocs apparaissent dans la zone de saisie. La zone de sortie en dessous suit tes modifications.
6. Appuie sur **Télécharger**.

Un piège dans l'outil de transcription : ses boutons `.srt` et `.vtt` construisent le fichier à partir des segments reconnus, **pas** de la zone de transcription. Les mots que tu corriges dans cette zone arrivent dans le texte copié et le fichier `.txt`, mais pas dans le fichier de sous-titres. Pour corriger des sous-titres, télécharge le SRT, ouvre-le dans le Studio de sous-titres et modifie-le là.

## Corriger les mots

La [fiche du modèle Whisper](https://github.com/openai/whisper/blob/main/model-card.md) prévient que le modèle peut écrire un texte qui n'a jamais été prononcé, peut se répéter et est moins précis pour certaines langues, certains accents et dialectes. Lance donc la vidéo et lis en même temps. Surveille surtout :

- les noms propres, noms de produits et termes techniques ;
- les nombres, prix, dates et négations (« peut » contre « ne peut pas ») ;
- les phrases qui apparaissent pendant un silence ou de la musique ;
- la même phrase répétée plusieurs fois.

Si tu veux qu'un chatbot aide pour la ponctuation, demande-lui de laisser les nombres et les plages de temps intacts, puis lance le vérificateur ci-dessous. Ne colle pas d'enregistrements privés dans un service que tu n'as pas vérifié.

## Régler la longueur des lignes et la vitesse de lecture

Netflix publie des règles de livraison pour ses propres productions. C'est un repère utile, pas une loi pour ta chaîne. Les [exigences générales](https://partnerhelp.netflixstudios.com/hc/en-us/articles/215758617-Timed-Text-Style-Guide-General-Requirements) autorisent deux lignes au maximum et un sous-titre durant de cinq sixièmes de seconde à 7 secondes. Le [guide de style anglais](https://partnerhelp.netflixstudios.com/hc/en-us/articles/217350977-English-USA-Timed-Text-Style-Guide) fixe 42 caractères par ligne et jusqu'à 20 caractères par seconde pour les programmes adultes.

Le Studio de sous-titres utilise par défaut 42 caractères et 2 lignes. Un bloc qui ne tient pas est découpé en plusieurs, et le temps est réparti au prorata des caractères quand aucun temps par mot n'est disponible. Vérifie à l'oreille les nouveaux points de coupe. L'outil ne corrige pas un sous-titre trop rapide à lire : raccourcis la phrase ou allonge le bloc.

## Corriger le calage

| Symptôme | Cause probable | Réparation |
| --- | --- | --- |
| Toutes les lignes en retard du même écart | Décalage constant, par exemple une intro ajoutée a été retirée | Nombre négatif dans **Décalage** |
| Toutes les lignes en avance du même écart | Quelque chose a été ajouté au début | Nombre positif dans **Décalage** |
| Bon au début, de pire en pire ensuite | Fréquence d'images ou vitesse de lecture différente | Étirer tous les temps d'un même facteur |
| Une partie est décalée après une coupe | La vidéo a été montée | Recaler à partir de la coupe, ou retranscrire |
| Deux sous-titres à l'écran en même temps | Temps qui se chevauchent | Terminer le premier avant le début du suivant |
| Caractères bizarres | Mauvais encodage du texte | Enregistrer en UTF-8 |

**Décalage** s'exprime en secondes. Une valeur positive fait apparaître les sous-titres plus tard, une valeur négative plus tôt, et les temps ne passent jamais sous zéro.

Le menu de fréquence d'images multiplie chaque temps par un rapport fixe. L'entrée « 23.976 → 25 » multiplie par environ 1,0427, ce qui retarde les temps. « 25 → 23.976 » multiplie par environ 0,959. Ne te fie pas au seul libellé : après ton choix, teste une ligne près de la **fin** de la vidéo. Si la dérive a doublé, prends l'entrée inverse.

## Vérifier le fichier avec Python

Les outils ci-dessus ne signalent ni les chevauchements ni la vitesse de lecture. Ce script n'utilise que la bibliothèque standard, n'a pas besoin du réseau et sait aussi décaler ou étirer les temps.

```python
import re

TIME = re.compile(r"(\d\d):([0-5]\d):([0-5]\d),(\d{3})")

def to_ms(text):
    m = TIME.fullmatch(text.strip())
    if not m:
        raise ValueError("bad time: " + text)
    h, mi, s, ms = map(int, m.groups())
    return (h * 3600 + mi * 60 + s) * 1000 + ms

def to_text(ms):
    h, ms = divmod(max(0, ms), 3600000)
    m, ms = divmod(ms, 60000)
    s, ms = divmod(ms, 1000)
    return f"{h:02}:{m:02}:{s:02},{ms:03}"

def parse(srt):
    srt = srt.lstrip("﻿").replace("\r\n", "\n").strip()
    cues = []
    for block in re.split(r"\n(?:[ \t]*\n)+", srt):
        lines = block.split("\n")
        if len(lines) < 3 or "-->" not in lines[1]:
            raise ValueError("bad block: " + lines[0])
        start, end = lines[1].split("-->")
        cues.append((to_ms(start), to_ms(end), lines[2:]))
    return cues

def check(cues):
    problems, last_end = [], 0
    for n, (start, end, lines) in enumerate(cues, 1):
        length = end - start
        chars = sum(len(x) for x in lines)
        if length <= 0:
            problems.append((n, "end is not after start"))
        else:
            if length < 833 or length > 7000:
                problems.append((n, "duration outside 5/6 to 7 s"))
            if chars * 1000 / length > 20:
                problems.append((n, "over 20 characters per second"))
        if start < last_end:
            problems.append((n, "overlaps an earlier cue"))
        if len(lines) > 2 or any(len(x) > 42 for x in lines):
            problems.append((n, "over 2 lines or 42 characters"))
        last_end = max(last_end, end)
    return problems

def retime(cues, shift_ms=0, factor=1.0):
    def f(t):
        return max(0, round(t * factor) + shift_ms)
    return [(f(a), f(b), lines) for a, b, lines in cues]

def write(cues):
    blocks = []
    for n, (a, b, lines) in enumerate(cues, 1):
        head = f"{n}\n{to_text(a)} --> {to_text(b)}\n"
        blocks.append(head + "\n".join(lines))
    return "\n\n".join(blocks) + "\n"

SAMPLE = """1
00:00:01,000 --> 00:00:03,500
Hello and welcome.

2
00:00:03,200 --> 00:00:03,700
Today we make subtitles.

3
00:00:05,000 --> 00:00:08,000
This single line is far too long to be read comfortably on a phone.
"""

cues = parse(SAMPLE)
for number, problem in check(cues):
    print(f"cue {number}: {problem}")
later = retime(cues, shift_ms=1500)
print(write(later[:1]), end="")

assert check(cues) == [
    (2, "duration outside 5/6 to 7 s"),
    (2, "over 20 characters per second"),
    (2, "overlaps an earlier cue"),
    (3, "over 20 characters per second"),
    (3, "over 2 lines or 42 characters"),
]
assert to_text(later[0][0]) == "00:00:02,500"
assert retime(cues, shift_ms=-2000)[0][0] == 0
assert parse(write(cues)) == cues
assert to_text(retime(cues, factor=25 / 23.976)[2][0]) == "00:00:05,214"
```

Enregistre-le sous `srtcheck.py` et lance `python3 srtcheck.py`. Quand nous avons exécuté ce bloc, il a affiché :

```text
cue 2: duration outside 5/6 to 7 s
cue 2: over 20 characters per second
cue 2: overlaps an earlier cue
cue 3: over 20 characters per second
cue 3: over 2 lines or 42 characters
1
00:00:02,500 --> 00:00:05,000
Hello and welcome.
```

Pour l'utiliser sur ton propre fichier, remplace `SAMPLE` par `open("video.srt", encoding="utf-8-sig").read()`, supprime les lignes `assert` (elles décrivent l'exemple) et enregistre le résultat dans un nouveau fichier avec `open("fixed.srt", "w", encoding="utf-8").write(write(retime(cues, shift_ms=1500)))`. Sans `encoding`, certains systèmes (souvent Windows) échouent sur le texte accentué ou l'enregistrent dans le mauvais encodage. Garde l'original.

L'analyseur est volontairement strict : il s'arrête sur une ligne vide manquante ou un point à la place d'une virgule. Un lecteur tolérant pourrait ignorer ce bloc en silence, une erreur bruyante est donc plus utile ici. Les numéros de bloc de son rapport comptent à partir du début du fichier.

## Mettre en ligne sur YouTube

Dans YouTube Studio, [les étapes documentées](https://support.google.com/youtube/answer/2734796) sont : ouvrir **Sous-titres** (Subtitles), choisir la vidéo, ajouter la langue, appuyer sur **Ajouter** (Add), choisir **Importer un fichier** (Upload file), sélectionner **Avec codes temporels** (With timing), appuyer sur **Continuer** (Continue), choisir le fichier et enregistrer. Regarde ensuite la vidéo avec les sous-titres activés.

Si tu montes aussi la vidéo elle-même, vois les outils vidéo d'IA gratuits, l'IA pour les créateurs YouTube et notre [checklist d'outils IA gratuits](@guide:free-workflow). Pour les enregistrements d'appels, le [compte rendu de réunion IA](@guide:ai-meeting-notes) couvre le volet résumé, et [ce que sont les tokens](@guide:tokens) explique comment les modèles découpent le texte en morceaux.

## Pour aller plus loin

**D'où viennent les horodatages.** Les deux outils décodent l'audio à 16 kHz dans le navigateur et le transcrivent par fenêtres de 30 secondes avec chevauchement. L'outil de transcription demande à Whisper des horodatages par segment. Le Studio de sous-titres demande des horodatages par mot, puis commence un nouveau bloc à une pause, après une ponctuation finale, au-delà d'une durée maximale ou quand le texte ne tient plus. Ce sont des estimations du modèle : un sous-titre peut commencer un peu avant ou après la voix.

**Les temps par mot ne sont pas conservés en SRT.** SRT ne stocke que la plage du bloc. Après les sous-titres automatiques, le studio travaille à partir du texte SRT de la zone de saisie, donc un ASS karaoké qui en est tiré doit être vérifié mot par mot.

**Fichiers stéréo.** Les outils font la moyenne des deux premiers canaux. Si un intervenant se trouve sur un canal très faible, corrige le mixage avant de transcrire.

**Choix du modèle.** Le [dépôt Whisper](https://github.com/openai/whisper) liste des modèles plus grands que tiny et base et précise que les performances varient beaucoup selon la langue. Les outils dans le navigateur ne proposent que les deux petits. Si le brouillon est médiocre, exécuter un modèle plus grand en local est une option, au prix d'une installation et de mémoire.

**Limites du vérificateur.** Il ne peut pas dire si les mots sont justes ni si un bloc colle à la voix. Il compte les caractères comme des points de code Python : normalise d'abord (NFC) un texte aux accents décomposés.

→ [Prompt : dissection d'une consigne faible, ligne à ligne](@guide:prompts) · [IA pour étudiants : 6 mythes face à la réalité](@guide:ai-tools-for-students)

## Questions fréquentes

### Puis-je faire des sous-titres sans envoyer ma vidéo ?

Oui. Dans les deux outils, l'enregistrement est traité sur ton appareil. Seuls le modèle et les fichiers d'exécution sont téléchargés.

### Les sous-titres sont-ils incrustés dans l'image ?

Non. Tu obtiens un fichier séparé. Le Studio de sous-titres ne peut pas incruster de sous-titres dans la vidéo ; importe le fichier dans un logiciel de montage si tu en as besoin.

### SRT ou VTT ?

Prends ce que demande la destination. YouTube accepte les deux. Les pages web utilisant l'élément HTML `track` utilisent WebVTT.

### L'outil peut-il traduire les sous-titres ?

Ces outils transcrivent la langue parlée ; ils sont réglés sur la transcription, pas sur la traduction. Traduis le texte à part, garde les temps et fais-le relire par quelqu'un qui connaît la langue.

### Combien de temps cela prend-il ?

Cela dépend de la durée de l'enregistrement, du modèle et de ton appareil. Nous ne donnons aucun chiffre ; teste d'abord un extrait d'une minute.
