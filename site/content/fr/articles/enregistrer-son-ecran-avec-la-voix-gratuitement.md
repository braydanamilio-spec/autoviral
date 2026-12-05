---
id: screen-recording
title: Comment enregistrer son écran avec la voix gratuitement
seo_title: Enregistrer son écran avec la voix gratuitement
description: Enregistre ton écran avec ta voix, puis règle les soucis courants : pas de son, pas d'audio système, permission bloquée, saccades, formats étranges.
order: 227
category: workflows
tags: capture d'écran vidéo|vidéo|audio
tagkeys: video|audio
flow: Choisis la source>Autorise le micro>Test court>Enregistre>Vérifie le son>Télécharge
glance: Coût=gratuit, intégré au système ou au navigateur|Il faut=un navigateur capable de capturer l'écran|Indispensable=un test court avant la vraie prise
anchors: enregistrer son écran avec la voix gratuitement|enregistrement d'écran sans son|enregistreur d'écran gratuit avec micro|enregistrer écran et audio
sources: MDN : getDisplayMedia|https://developer.mozilla.org/en-US/docs/Web/API/MediaDevices/getDisplayMedia;;MDN : MediaRecorder.isTypeSupported|https://developer.mozilla.org/en-US/docs/Web/API/MediaRecorder/isTypeSupported_static;;Assistance Apple : enregistrer l'écran sur Mac|https://support.apple.com/en-us/102618;;Assistance Apple : autorisation d'écran et d'audio système|https://support.apple.com/guide/mac-help/control-access-screen-system-audio-recording-mchld6aa7d23/mac;;Assistance Apple : enregistrer l'écran sur iPhone|https://support.apple.com/en-us/102653;;Support Microsoft : Outil Capture d'écran|https://support.microsoft.com/en-us/windows/use-snipping-tool-to-capture-screenshots-00246869-1843-655f-f220-97299b865f6b;;Aide Chrome : autorisations caméra et micro|https://support.google.com/chrome/answer/2693767;;Matroska : identifiants de codecs|https://www.matroska.org/technical/codec_specs.html;;MP4 Registration Authority : handlers|https://mp4ra.org/registered-types/handlers;;FFmpeg : documentation de ffprobe|https://ffmpeg.org/ffprobe.html
related: compress-video, audio-loudness, denoise-audio, ai-for-youtube-creators
level: Débutant
value: Une liste de solutions, symptôme par symptôme, pour les enregistrements d'écran muets ou ratés, plus un script testé, en bibliothèque standard, qui cherche une piste audio dans le fichier.
format: troubleshooting
opening: situation
date: 2027-02-19
publish_at: 2027-02-19T10:00
verified: 2026-12-05
code_test: run
approved: 2026-12-05 owner standing rule 2026-12-04: web articles publish when QA passes; translation reviewed by a separate AI agent (owner decision 2026-12-05 relayed by coordinating session: no native review)
---

Tu as un cours à expliquer ou un bug à montrer, et tu appuies sur enregistrer. Puis la vidéo se lit en silence. Pour enregistrer gratuitement ton écran avec ta voix dans un navigateur, ouvre l'[Enregistreur d'écran](/fr/apps/screen-recorder/), laisse **Enregistrer le micro** coché, appuie sur **Démarrer l'enregistrement**, choisis l'écran, la fenêtre ou l'onglet et autorise le micro. Enregistre dix secondes, appuie sur **Arrêter** et visionne le résultat avant la vraie prise.

## Choisir un enregistreur

| Où tu es | Option gratuite | Voix |
| --- | --- | --- |
| Navigateur sur ordinateur | [Enregistreur d'écran](/fr/apps/screen-recorder/) | Case du micro, cochée par défaut |
| Mac | [Barre d'outils de capture d'écran](https://support.apple.com/en-us/102618), Shift-Command-5 | Choisis un micro sous Options |
| Windows | [Outil Capture d'écran](https://support.microsoft.com/en-us/windows/use-snipping-tool-to-capture-screenshots-00246869-1843-655f-f220-97299b865f6b), touche Windows + Maj + R | La page d'aide que nous avons lue ne décrit pas les réglages audio, alors teste |
| iPhone | [Enregistrement de l'écran dans le Centre de contrôle](https://support.apple.com/en-us/102653) | Maintiens le bouton d'enregistrement et active le micro |

Les menus diffèrent selon la version du système. Suis la page liée si les tiens sont différents. L'outil web ne peut pas capturer l'écran sur iPhone ou iPad, car ces navigateurs ne proposent pas la capture d'écran aux pages web.

## Enregistrer avec l'outil du navigateur

1. Règle **Que faut-il enregistrer** sur écran, fenêtre ou onglet.
2. Laisse **Enregistrer le micro** coché pour ta voix.
3. **Enregistrer le son de l'écran ou de l'onglet** est aussi coché. Décoche-le si tu ne veux que ta voix.
4. Coche **Incrustation webcam** si tu veux ton visage dans un coin, puis choisis le coin, la taille et la forme.
5. Garde le compte à rebours de trois secondes ou choisis-en un autre.
6. Appuie sur **Démarrer l'enregistrement**, choisis quoi partager et accepte les demandes d'autorisation.
7. Appuie sur **Arrêter**, regarde le résultat et appuie sur **Télécharger**.

Arrêter le partage avec la commande propre au navigateur met aussi fin à l'enregistrement. Télécharge avant de fermer la page, car l'enregistrement est gardé en mémoire. **Essayer un exemple** produit un court enregistrement avec une animation dessinée et une tonalité, sans demande d'autorisation. Il t'indique si ton navigateur peut enregistrer.

## Solution : il n'y a pas de voix

- Vérifie que **Enregistrer le micro** était coché avant de démarrer. La case est verrouillée pendant l'enregistrement.
- Vérifie l'autorisation du site dans le navigateur. Dans Chrome, le [chemin documenté](https://support.google.com/chrome/answer/2693767) est (libellés anglais) Settings, Privacy and security, Site settings, puis Microphone.
- Vérifie que ton système utilise le micro dans lequel tu parles. Un casque branché ou le micro d'une webcam est peut-être sélectionné à la place.
- Ferme les applications d'appel qui occupent peut-être l'appareil, puis réessaie.
- Si la page dit que l'accès a été bloqué, autorise-le et redémarre. Si elle dit qu'aucun micro n'a été trouvé, branches-en un.

L'outil demande le micro avec l'annulation d'écho et la réduction de bruit activées. Ce sont des demandes au navigateur, qui décide de ce qu'il peut appliquer.

## Solution : il n'y a pas le son de l'ordinateur

Ta voix et le son de l'ordinateur sont deux sources distinctes. Le navigateur décide s'il peut proposer la seconde. [MDN](https://developer.mozilla.org/en-US/docs/Web/API/MediaDevices/getDisplayMedia) explique qu'une piste audio n'est incluse que si l'audio est pris en charge et disponible pour ce que tu as choisi de partager.

Cherche donc dans la fenêtre de partage un interrupteur de partage du son. Essaie de partager un onglet du navigateur au lieu de tout l'écran, si le son vient d'une page web. Si aucun son partagé n'arrive, l'outil affiche un avertissement disant que l'enregistrement ne l'inclura pas. Lis cet avertissement avant de parler vingt minutes.

Si le navigateur ne peut pas mélanger deux sources, l'outil n'enregistre que le micro et le signale. Quand il le peut, il mélange les deux en une seule piste. Impossible de les rééquilibrer ensuite, alors règle le volume de l'autre son assez bas pour que ta voix reste claire.

## Solution : ça ne démarre pas

| Symptôme | Cause probable | Quoi essayer |
| --- | --- | --- |
| Message « Le partage d'écran a été annulé ou bloqué » | Tu as fermé la fenêtre de partage, ou le système bloque | Redémarre ; vérifie l'autorisation système |
| Rien à choisir sur un Mac | Le navigateur n'a pas l'autorisation d'écran | Menu Apple, System Settings, Privacy & Security, [Screen & System Audio Recording](https://support.apple.com/guide/mac-help/control-access-screen-system-audio-recording-mchld6aa7d23/mac) (libellés anglais) |
| Bouton de démarrage grisé | Il manque au navigateur une fonction nécessaire | Lis l'avis au-dessus des commandes ; essaie un autre navigateur à jour |
| Incrustation webcam refusée | Enregistrement canvas ou caméra indisponible | Décoche l'incrustation et enregistre l'écran seul |
| « Aucune caméra ni aucun micro trouvé » | Appareil absent | Branche-le ou décoche cette option |

Le partage d'écran doit partir d'un clic et tu dois l'accorder à chaque fois. L'interface du navigateur est conçue ainsi, ce n'est pas un défaut.

## Solution : la vidéo saccade ou semble étrange

Avec l'incrustation webcam, l'outil dessine les deux images sur un canvas environ 30 fois par seconde. Un onglet masqué ou réduit peut perdre des images, alors fais un test court avec tes vraies fenêtres. Sans incrustation, il n'y a pas d'étape canvas. Avec incrustation, l'image combinée est aussi limitée à 1920 pixels sur son plus grand côté.

Le fichier peut être en WebM ou en MP4. L'outil essaie les formats dans un ordre fixe, WebM d'abord, et garde le premier que le navigateur déclare pris en charge. Une [réponse de prise en charge n'est pas une garantie](https://developer.mozilla.org/en-US/docs/Web/API/MediaRecorder/isTypeSupported_static) que l'enregistrement réussira. Certains lecteurs ne peuvent pas avancer ni reculer dans un fichier fraîchement enregistré. Si un logiciel de montage le refuse, le convertir ou [compresser la vidéo](@guide:compress-video) peut aider ; garde l'original.

## Vérifier si le fichier a une piste audio

Le silence a deux significations différentes. Le fichier peut n'avoir aucune piste audio, ou avoir une piste qui n'a rien enregistré. Ce script en bibliothèque standard cherche des marqueurs de piste dans les fichiers WebM et MP4. Il utilise les [identifiants de codecs Matroska](https://www.matroska.org/technical/codec_specs.html) et les [codes handler MP4](https://mp4ra.org/registered-types/handlers) `vide` et `soun`.

```python
VIDEO_IDS = (b"V_VP8", b"V_VP9", b"V_AV1", b"V_MPEG4/ISO/AVC")
AUDIO_IDS = (b"A_OPUS", b"A_VORBIS", b"A_AAC")

def tracks(data):
    """Return (container, set of track kinds) found in the bytes of a recording."""
    kinds = set()
    if data[:4] == b"\x1a\x45\xdf\xa3":
        if any(x in data for x in VIDEO_IDS):
            kinds.add("video")
        if any(x in data for x in AUDIO_IDS):
            kinds.add("audio")
        return "webm/mkv", kinds
    if data[4:8] == b"ftyp":
        i = data.find(b"hdlr")
        while i != -1:
            handler = data[i + 12:i + 16]
            if handler == b"vide":
                kinds.add("video")
            elif handler == b"soun":
                kinds.add("audio")
            i = data.find(b"hdlr", i + 4)
        return "mp4/mov", kinds
    return "unknown", kinds

def report(data):
    kind, found = tracks(data)
    return f"{kind}: " + (" + ".join(sorted(found)) or "no tracks recognised")

# Tiny made-up byte strings that imitate the markers; they are not playable files.
webm = b"\x1a\x45\xdf\xa3....V_VP9....A_OPUS...."
silent = b"\x1a\x45\xdf\xa3....V_VP8...."
box = b"hdlr" + bytes(8)
mp4 = bytes(4) + b"ftypisom...." + box + b"vide...." + box + b"soun"

for sample in (webm, silent, mp4, b"hello"):
    print(report(sample))

assert tracks(webm) == ("webm/mkv", {"video", "audio"})
assert tracks(silent) == ("webm/mkv", {"video"})
assert tracks(mp4) == ("mp4/mov", {"video", "audio"})
assert tracks(b"hello") == ("unknown", set())
```

Enregistre-le sous `tracks.py` et lance `python3 tracks.py`. Quand nous avons exécuté ce bloc, il a affiché :

```text
webm/mkv: audio + video
webm/mkv: video
mp4/mov: audio + video
unknown: no tracks recognised
```

Pour ton propre fichier, remplace tout ce qui suit le commentaire de l'échantillon par `print(report(open("recording.webm", "rb").read()))`. Il lit tout le fichier en mémoire. C'est une recherche rapide de marqueurs, pas un analyseur complet : il peut donc manquer d'autres codecs ou correspondre à des octets par pur hasard. Pour une réponse complète, [ffprobe avec `-show_streams`](https://ffmpeg.org/ffprobe.html) liste chaque flux.

L'absence de piste audio signifie que la source n'a jamais été capturée : reviens à l'autorisation et aux cases à cocher. Une piste silencieuse désigne un mauvais micro ou un micro coupé.

## Avant la vraie prise

Ferme les notifications et tout ce qui est privé. Un enregistrement de l'écran entier capture tout ce qui apparaît, alors préfère une seule fenêtre ou un seul onglet. Ne montre ni mots de passe ni clés. Préviens les personnes si leur voix ou leur visage sera enregistré. Notre [politique de confidentialité](@page:privacy) couvre ce site, et la [checklist d'usage sûr de l'IA](@res:safety) aide si tu envoies ensuite le fichier à un service d'IA.

Après coup, tu voudras peut-être [harmoniser le volume](@guide:audio-loudness), [réduire le bruit de fond](@guide:denoise-audio) ou [transformer l'enregistrement en texte](@guide:transcribe-audio). Pour publier, vois [IA pour créateurs YouTube](@guide:ai-for-youtube-creators) et la [checklist du workflow gratuit](@res:free-workflow).

## Pour aller plus loin

**Pourquoi le chronomètre continue.** L'outil pilote son chronomètre et le dessin de l'incrustation depuis un processus d'arrière-plan, car les minuteurs des pages ralentissent dans les onglets masqués. Cela aide, sans promettre la fréquence d'images complète.

**Mémoire.** L'enregistreur recueille des données chaque seconde et construit un seul fichier à la fin. Les longues prises demandent plus de mémoire. Enregistre en plusieurs parties tout ce qui est important.

**Ce qui est mémorisé.** L'outil sauvegarde sur ton appareil tes cases cochées et tes choix de menu. Il n'y sauvegarde pas l'enregistrement.

## Questions fréquentes

### Mon enregistrement d'écran est-il envoyé ?

Non. Il reste dans la mémoire de la page jusqu'à ce que tu le télécharges.

### Puis-je n'enregistrer que ma voix ?

Oui. Règle **Que faut-il enregistrer** sur micro seul.

### Puis-je mettre en pause ?

Oui, si l'enregistreur du navigateur le permet. Utilise **Pause** puis **Reprendre**.

### Puis-je enregistrer l'écran d'un téléphone avec cette page ?

Pas sur iPhone ni iPad, et beaucoup d'autres navigateurs mobiles ne proposent pas non plus la capture d'écran. Utilise l'enregistreur du téléphone.
