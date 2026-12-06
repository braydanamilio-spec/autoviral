---
id: transcribe-audio
title: Comment transcrire un enregistrement en texte gratuitement
seo_title: Transcrire un enregistrement en texte gratuitement
description: Transforme un enregistrement en texte avec Whisper dans ton navigateur, puis décortique le brouillon : erreurs, noms, chiffres, répétitions, paragraphes.
order: 226
category: workflows
tags: reconnaissance vocale|transcription|audio
tagkeys: speech-to-text|audio
flow: Enregistre>Transcris>Relis avec l'audio>Corrige chiffres et noms>Découpe en paragraphes>Sauvegarde
glance: Coût=outil gratuit dans ton navigateur|Envoi=ton enregistrement reste sur ton appareil|Indispensable=vérifier le brouillon avec l'audio
anchors: transcrire un audio en texte gratuitement|transformer un enregistrement en texte|transcription gratuite dans le navigateur|mémo vocal en texte
sources: Fiche du modèle Whisper d'OpenAI|https://github.com/openai/whisper/blob/main/model-card.md;;Dépôt Whisper d'OpenAI|https://github.com/openai/whisper;;MDN : decodeAudioData|https://developer.mozilla.org/en-US/docs/Web/API/BaseAudioContext/decodeAudioData;;Aide Google Docs : saisie vocale|https://support.google.com/docs/answer/4492226;;Support Microsoft : transcrire des enregistrements|https://support.microsoft.com/en-us/office/transcribe-your-recordings-7fc2efec-245e-45f0-b053-2a97531ecf57
related: srt-subtitles, ai-meeting-notes, denoise-audio, audio-loudness
level: Débutant
value: Une dissection, partie par partie, d'une transcription brute et un script testé, en bibliothèque standard, qui liste les chiffres et les phrases répétées à vérifier.
format: teardown
opening: direct-answer
date: 2027-02-18
publish_at: 2027-02-18T10:00
verified: 2026-12-05
code_test: run
approved: 2026-12-05 owner standing rule 2026-12-04: web articles publish when QA passes; translation reviewed by a separate AI agent (owner decision 2026-12-05 relayed by coordinating session: no native review)
---

Pour transformer gratuitement un enregistrement en texte, ouvre [Transcription audio en texte](/fr/apps/speech-to-text/), ajoute ton fichier audio ou vidéo, choisis la langue parlée, appuie sur **Transcrire**, puis copie le texte ou télécharge-le en `.txt`. L'outil exécute le modèle Whisper d'OpenAI dans ton navigateur. Les fichiers du modèle sont téléchargés, mais ton audio n'est pas envoyé. Tu obtiens un brouillon, et le travail utile consiste à le vérifier.

Si ton but est un fichier de sous-titres, lis [comment créer des sous-titres SRT](@guide:srt-subtitles). Si ton but est de tirer des décisions et des tâches d'un appel, vois [le compte rendu de réunion avec l'IA](@guide:ai-meeting-notes). Cette page traite d'une seule chose : un texte lisible et digne de confiance.

## Faire le premier passage

1. Ouvre [Transcription audio en texte](/fr/apps/speech-to-text/).
2. Choisis un modèle. Tiny est annoncé à environ 44 Mo et base à environ 80 Mo. Base est le plus précis des deux, tiny le plus rapide.
3. Vérifie **Langue parlée**. Le menu est peut-être déjà réglé sur la langue de la page, ou sur ton dernier choix. Mets la langue réellement parlée, ou choisis la détection automatique.
4. Ajoute un fichier audio ou vidéo. Si un fichier ne peut pas être lu, la page suggère MP3, WAV, M4A ou MP4. Tu peux aussi appuyer sur **Enregistrer avec le micro**.
5. Appuie sur **Transcrire**. La première exécution télécharge le modèle et un fichier d'environnement d'exécution, alors utilise une connexion sur laquelle tu acceptes de consommer des données.
6. Quand le texte apparaît, copie-le ou télécharge-le avant de partir. Lancer une nouvelle exécution vide la zone.

Le bouton du micro n'enregistre que pour permettre à l'outil de transcrire. La page ne propose aucun bouton pour sauvegarder cet audio, alors utilise d'abord un enregistreur si tu dois le conserver. Notre [enregistreur d'écran](/fr/apps/screen-recorder/) a un mode micro seul avec un bouton de téléchargement.

Le navigateur doit lire et décoder le [fichier complet](https://developer.mozilla.org/en-US/docs/Web/API/BaseAudioContext/decodeAudioData) avant que la transcription commence. Un enregistrement très long demande donc beaucoup de mémoire. Découpe-le si la page peine, et teste une minute avant de t'engager sur une heure.

## Dissection d'une transcription brute

Voici un exemple inventé du genre de brouillon que tu peux obtenir. Il a été écrit pour ce guide, ce n'est pas le résultat d'un test :

```text
donc la réunion passe à 14:30 vendredi il nous faut 25 chaises merci d'avoir regardé
merci d'avoir regardé le budget est maintenant approuvé encore demande à lan avant le 12
```

Démonte-le pièce par pièce.

**La forme en bloc.** L'outil affiche la transcription comme un seul bloc de texte. Il n'ajoute ni titres ni noms de locuteurs. La ponctuation et les majuscules viennent du modèle et peuvent être irrégulières. Les paragraphes, c'est ton travail.

**Les heures et les quantités.** « 14:30 » et « 25 » paraissent précis, ce qui incite à leur faire confiance. Réécoute ces moments. Un chiffre faux se lit aussi facilement qu'un chiffre juste.

**La phrase parasite.** « Merci d'avoir regardé » n'a rien à faire dans une réunion. La [fiche du modèle Whisper](https://github.com/openai/whisper/blob/main/model-card.md) indique que la sortie peut contenir du texte qui n'a pas réellement été prononcé, et que du texte répété peut apparaître. Écoute ce passage. Si personne ne l'a dit, supprime les deux copies.

**Le sens inversé.** « Le budget est maintenant approuvé encore » est bizarre. La personne a probablement dit « n'est pas encore ». Un petit mot renverse la décision, alors vérifie chaque négation à l'oreille.

**Les noms.** Un modèle ne peut que deviner l'orthographe d'un nom de personne ou de produit. Garde à côté de toi la liste des bonnes orthographes et cherche chacune.

**Le locuteur.** Rien n'indique qui a dit « demande à Lan ». La même fiche du modèle précise que la classification des locuteurs et la diarisation n'ont pas été évaluées de façon robuste. Ajoute les noms toi-même, et seulement quand tu en es sûr.

## Comparer les solutions gratuites

| Solution | Accepte un fichier ? | Où va l'audio | Bon à savoir |
| --- | --- | --- | --- |
| [Transcription audio en texte](/fr/apps/speech-to-text/) | Oui, audio ou vidéo | Traité sur ton appareil | Deux petits modèles ; pas d'étiquettes de locuteur |
| [Saisie vocale de Google Docs](https://support.google.com/docs/answer/4492226) | La page d'aide ne décrit que la parole en direct au micro | Consulte les conditions de Google | Nécessite Chrome, Edge ou Safari |
| [Transcription de Word](https://support.microsoft.com/en-us/office/transcribe-your-recordings-7fc2efec-245e-45f0-b053-2a97531ecf57) | Oui : WAV, MP4, M4A, MP3 | Enregistré dans ton OneDrive | Nécessite un abonnement Microsoft 365, donc gratuit seulement si tu en as déjà un |

Word sépare les locuteurs en « Speaker 1 », « Speaker 2 » et ainsi de suite, et sa page indique une limite mensuelle pour l'audio importé. Les offres changent, alors lis la page liée avant de t'y fier. Diffuser un fichier par les haut-parleurs vers une zone de saisie vocale peut se tenter, mais cela ajoute le bruit de la pièce et nous ne le recommandons pas.

## Améliorer l'audio avant de relancer

Quand un brouillon est mauvais, le corriger mot à mot peut être plus long que de réparer l'entrée.

- Retire un souffle ou un bourdonnement régulier avec la méthode pour [supprimer le bruit de fond](@guide:denoise-audio), puis compare à l'oreille.
- Remonte un enregistrement très faible avec les étapes sur le [volume sonore](@guide:audio-loudness).
- Essaie le modèle base si tu as utilisé tiny.
- Règle la langue parlée à la main si la détection automatique s'est trompée.
- Si une personne est loin du micro, attends-toi à plus d'erreurs sur ses répliques et vérifie-les en premier.

Le [dépôt Whisper](https://github.com/openai/whisper) signale que les performances varient beaucoup d'une langue à l'autre. Un bon résultat sur un enregistrement en dit peu sur un autre.

## Lister avec Python ce qu'il faut vérifier

Ce script n'utilise que la bibliothèque standard et n'a pas besoin du réseau. Il regroupe les phrases en paragraphes, liste les chiffres à vérifier et signale les phrases présentes plusieurs fois. Il dépend de la ponctuation finale, alors ajoute d'abord des points si ton brouillon n'en a pas.

```python
import re
from collections import Counter

def sentences(text):
    parts = re.split(r"(?<=[.!?…])\s+", " ".join(text.split()))
    return [p for p in parts if p]

def paragraphs(text, per=3):
    s = sentences(text)
    return [" ".join(s[i:i + per]) for i in range(0, len(s), per)]

def numbers(text):
    return re.findall(r"\d+(?:[.,:/]\d+)*%?", text)

def repeats(text):
    keys = [s.casefold().strip(" .!?…") for s in sentences(text)]
    return [(k, n) for k, n in Counter(keys).items() if n > 1]

SAMPLE = """So the meeting moves to 14:30 on Friday. We need 25 chairs.
Thank you for watching. Thank you for watching.
The budget is not approved yet. Ask Lan before the 12th."""

for block in paragraphs(SAMPLE):
    print("-", block)
print("check numbers:", numbers(SAMPLE))
print("repeated:", repeats(SAMPLE))

assert numbers(SAMPLE) == ["14:30", "25", "12"]
assert repeats(SAMPLE) == [("thank you for watching", 2)]
assert len(paragraphs(SAMPLE)) == 2
assert " ".join(paragraphs(SAMPLE)) == " ".join(SAMPLE.split())
```

Enregistre-le sous `review.py` et lance `python3 review.py`. Quand nous avons exécuté ce bloc, il a affiché :

```text
- So the meeting moves to 14:30 on Friday. We need 25 chairs. Thank you for watching.
- Thank you for watching. The budget is not approved yet. Ask Lan before the 12th.
check numbers: ['14:30', '25', '12']
repeated: [('thank you for watching', 2)]
```

Pour ta propre transcription, remplace `SAMPLE` par `open("transcript.txt", encoding="utf-8").read()` et supprime les lignes `assert`. Le script ne fait qu'indiquer des endroits à vérifier. Il ne peut pas savoir ce qui a été dit, et les nombres écrits en lettres ne sont pas listés.

## Terminer et conserver

Relis tout le texte une fois avec l'audio en lecture. Marque ce que tu ne comprends pas par « [inaudible 12:40] » au lieu de deviner. Garde l'enregistrement original jusqu'à ce que le texte soit accepté.

Sur un ordinateur partagé, note que ce site sauvegarde aussi les 80 premiers caractères d'un résultat dans le stockage local de ton navigateur, pour montrer ce que tu as fait en dernier. Efface les données du site si cela compte.

Pense aux personnes présentes dans l'enregistrement. Demande leur accord avant de les enregistrer ou de les transcrire. Si tu prévois de coller le texte dans un chatbot pour le mettre au propre, passe par la [checklist d'usage sûr de l'IA](@res:safety) et le [guide des réglages de confidentialité IA](@guide:ai-privacy-checklist). Demande-lui de ne pas changer les noms ni les chiffres, puis compare avec ton brouillon à l'aide de la [checklist de vérification des faits](@res:hallucination). Notre [politique de confidentialité](@page:privacy) explique comment ce site traite les données.

## Pour aller plus loin

**Ce que devient l'audio.** L'outil décode en 16 kHz dans le navigateur. Pour un fichier à deux canaux ou plus, il fait la moyenne des deux premiers. Il transcrit ensuite par fenêtres de 30 secondes avec un pas de 5 secondes, dans un processus d'arrière-plan. Une personne placée sur un troisième canal serait laissée de côté.

**Ce que contient chaque téléchargement.** Le fichier `.txt` reprend ce qui se trouve dans la zone de transcription, corrections comprises. Les boutons `.srt` et `.vtt` sont construits à partir des segments reconnus, donc les modifications faites dans la zone ne les atteignent pas.

**Transcrire, pas traduire.** L'outil est réglé sur la transcription. Choisir une langue différente de celle parlée n'est pas un moyen fiable de traduire.

## Questions fréquentes

### Mon enregistrement est-il envoyé ?

Non. Les fichiers du modèle et de l'environnement d'exécution sont téléchargés, et l'audio est traité sur ton appareil.

### Peut-il distinguer les locuteurs ?

Non. L'outil renvoie du texte sans étiquettes de locuteur. Ajoute-les pendant que tu écoutes.

### Puis-je utiliser un fichier vidéo ?

Oui. Le sélecteur de fichiers accepte l'audio et la vidéo. Le décodage d'un fichier donné dépend de ton navigateur.

### Quelle est sa précision ?

Nous ne donnons aucun chiffre. Elle dépend de l'enregistrement, de la langue, des voix et du modèle. Teste un court extrait et compte les erreurs toi-même.
