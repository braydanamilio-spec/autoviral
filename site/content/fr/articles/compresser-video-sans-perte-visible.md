---
id: compress-video
title: Compresser une vidéo gratuitement sans perte visible
seo_title: Compresser une vidéo sans perte de qualité visible
description: Réduis une vidéo gratuitement avec FFmpeg : choisis la qualité, teste un court extrait, compare à l'œil et par SSIM, et garde le fichier original.
order: 216
category: workflows
tags: compression|FFmpeg|vidéo
tagkeys: compression|ffmpeg|video
flow: Garder l'original>Tester un extrait>Choisir la qualité>Encoder>Comparer>Partager
glance: Coût=gratuit|Outil=FFmpeg avec libx264|Règle=juger de tes propres yeux
anchors: compresser une vidéo sans perte de qualité|réduire la taille d'une vidéo gratuitement|ffmpeg crf|rendre une vidéo plus légère
sources: FFmpeg : streamcopy (copie de flux)|https://ffmpeg.org/ffmpeg.html;;Codecs FFmpeg : options de libx264|https://ffmpeg.org/ffmpeg-codecs.html;;Formats FFmpeg : faststart en mov/mp4|https://ffmpeg.org/ffmpeg-formats.html;;Filtres FFmpeg : libvmaf|https://ffmpeg.org/ffmpeg-filters.html;;Aide YouTube : encodage recommandé pour la mise en ligne|https://support.google.com/youtube/answer/1722171
related: free-ai-video-tools, ai-for-youtube-creators, vertical-video, audio-loudness, denoise-audio
level: Débutant
value: Un test reproductible montrant comment le grain change la taille du fichier et le SSIM à CRF identique, plus un script en bibliothèque standard pour respecter une limite de taille.
format: head-to-head
opening: command-or-code
date: 2027-02-05
publish_at: 2027-02-05T10:00
verified: 2026-12-05
code_test: run
approved: 2026-12-05 owner standing rule 2026-12-04: web articles publish when QA passes; translation reviewed by a separate AI agent (owner decision 2026-12-05 relayed by coordinating session: no native review)
---

```bash
ffmpeg -i in.mp4 -c:v libx264 -preset slow -crf 20 -pix_fmt yuv420p -c:a copy -movflags +faststart out.mp4
```

Voici la réponse courte : garde ton original, réencode l'image avec un réglage de qualité constante (CRF), copie le son, puis regarde le résultat. Un CRF plus élevé donne un fichier plus petit et une qualité plus faible. Aucun réencodage avec perte n'est mathématiquement sans perte ; l'objectif honnête est donc une perte que tu ne vois pas à la taille à laquelle la vidéo sera réellement regardée. La valeur 20 proposée ici est notre point de départ pour un test, pas une réponse universelle.

## Avant de compresser : en as-tu besoin ?

La compression sacrifie toujours quelque chose. Vérifie d'abord ceci :

- **Coupe ce dont tu n'as pas besoin.** Retirer un long début silencieux économise de la place sans toucher au reste.
- **Vérifie la résolution.** [Contrôle vidéo](/fr/apps/video-checker/) affiche la résolution et la durée dans ton navigateur, sans envoyer le fichier.
- **Demande ce que la destination accepte.** Une plateforme peut de toute façon réencoder ton envoi : lui transmettre un fichier très petit peut donc signifier deux passes de perte.
- **Tu changes seulement le conteneur ?** Utilise la copie de flux. La [documentation de FFmpeg](https://ffmpeg.org/ffmpeg.html) indique qu'elle copie les paquets sans les décoder ni les encoder : aucune perte de qualité, et aussi peu ou pas de gain de taille.

```bash
ffmpeg -i in.mov -c copy out.mp4
```

Cela échoue si le conteneur visé ne peut pas accueillir le codec de ton fichier. Nous n'avons aucun compresseur vidéo parmi nos outils dans le navigateur : le [Compresseur d'images](/fr/apps/image-compressor/) ne traite que les images. Pour la vidéo, ce guide utilise FFmpeg sur un ordinateur.

## Trois façons d'alléger un fichier

| Méthode | Ce que tu contrôles | Utile quand | Faiblesse |
| --- | --- | --- | --- |
| Qualité constante (CRF) | Le niveau de qualité | Tu veux que le rendu soit bon | La taille finale n'est pas connue à l'avance |
| Débit cible | La taille approximative | Il y a une limite d'envoi stricte | Les scènes difficiles peuvent être moins belles |
| Résolution plus basse | Le nombre de pixels | Le public utilise de petits écrans | Les détails fins et le petit texte souffrent |

La [documentation des codecs de FFmpeg](https://ffmpeg.org/ffmpeg-codecs.html) décrit `crf` comme le réglage de qualité en mode qualité constante, et `preset` et `tune` comme le préréglage d'encodage et le réglage d'ajustement. Un preset plus lent consacre plus de temps de calcul à la compression. Ne suppose pas le gain obtenu sur tes images : teste deux presets sur le même extrait.

## La commande, option par option

- `-c:v libx264` encode en H.264, un choix largement pris en charge. La [page de mise en ligne de YouTube](https://support.google.com/youtube/answer/1722171) recommande H.264 en MP4 avec une chrominance 4:2:0 et la même fréquence d'images que l'enregistrement.
- `-crf 20` est la molette de qualité.
- `-preset slow` échange du temps contre de l'efficacité.
- `-pix_fmt yuv420p` produit une vidéo 4:2:0.
- `-c:a copy` laisse l'audio exactement tel qu'il était. Si le MP4 ne peut pas contenir ton codec audio, utilise `-c:a aac -b:a 192k`.
- `-movflags +faststart` déplace l'index au début du fichier après l'encodage, comme le décrit la [documentation des formats](https://ffmpeg.org/ffmpeg-formats.html). La page de YouTube le demande aussi.

N'ajoute pas `-r` pour changer la fréquence d'images, sauf si c'est voulu.

## Teste d'abord un court extrait

Encoder une longue vidéo pour découvrir qu'elle est laide fait perdre du temps. Découpe un passage de 20 secondes avec les images les plus difficiles : mouvements rapides, zones sombres, grain, feuillage, confettis ou petit texte.

```bash
ffmpeg -ss 60 -t 20 -i in.mp4 -c:v libx264 -preset slow -crf 20 -pix_fmt yuv420p -c:a copy sample20.mp4
```

Recommence avec quelques valeurs, par exemple 18, 23 et 28. Puis regarde en plein écran, à vitesse normale, sur l'écran qu'utilise ton public. Mets en pause sur la même image dans chaque version. Retiens le nombre le plus élevé dont tu ne distingues pas le résultat de l'original.

## Ce qui s'est passé quand nous l'avons exécuté

Nous avons fabriqué deux vidéos synthétiques de 4 secondes en 720p avec FFmpeg 8.1.2 : une mire propre, et la même mire avec du grain aléatoire ajouté. Enregistre ceci sous `c.sh` dans un dossier vide et lance `bash c.sh`. Le script écrase `clean.mp4`, `grainy.mp4` et `out.mp4`.

```bash
ffmpeg -y -v error -f lavfi -i testsrc2=size=1280x720:rate=30 -t 4 -c:v libx264 -crf 10 -pix_fmt yuv420p clean.mp4
ffmpeg -y -v error -f lavfi -i testsrc2=size=1280x720:rate=30 -t 4 -vf noise=alls=8:allf=t:all_seed=1 -c:v libx264 -crf 10 -pix_fmt yuv420p grainy.mp4
for src in clean grainy; do
  echo "$src source $(wc -c < $src.mp4)"
  for crf in 18 23 28; do
    ffmpeg -y -v error -i $src.mp4 -c:v libx264 -preset medium -crf $crf -pix_fmt yuv420p out.mp4
    ssim=$(ffmpeg -hide_banner -i out.mp4 -i $src.mp4 -lavfi ssim -f null - 2>&1 | grep -o 'All:[0-9.]*')
    echo "$src crf=$crf bytes=$(wc -c < out.mp4) $ssim"
  done
done
```

Notre exécution a affiché :

```text
clean source  3833059
clean crf=18 bytes= 2425385 All:0.998361
clean crf=23 bytes= 1568226 All:0.995498
clean crf=28 bytes=  762342 All:0.986832
grainy source  55343269
grainy crf=18 bytes= 24285740 All:0.937554
grainy crf=23 bytes= 3177509 All:0.796510
grainy crf=28 bytes=  831083 All:0.784016
```

Les tailles sont en octets. Le SSIM compare la sortie à sa source ; 1 signifie identiques selon cette mesure. Tes chiffres peuvent différer avec une autre version compilée ou une autre machine.

Trois choses à en retenir. Premièrement, le même CRF a donné des tailles très différentes : à 18, le fichier granuleux était environ dix fois plus gros que le propre. Deuxièmement, la taille du fichier granuleux a chuté brusquement entre 18 et 23, et son SSIM a beaucoup chuté au même palier : une grande partie de ce qui a été jeté était du grain. Troisièmement, il s'agit d'images artificielles avec un bruit artificiel. Elles montrent un comportement, pas les chiffres que tu obtiendras.

Le SSIM est un chiffre de tri, pas un verdict. Il ignore ce qui compte pour ton public. FFmpeg propose aussi un [filtre libvmaf](https://ffmpeg.org/ffmpeg-filters.html) pour la mesure VMAF, si ta version l'inclut ; nous ne l'avons pas utilisé ici.

## Quand la limite de taille est stricte

Si un formulaire ou une messagerie refuse tout fichier au-delà d'une certaine taille, fais le calcul à l'envers : la taille divisée par la durée donne le débit total. Retire l'audio, et ce qui reste va à la vidéo. Ce script n'utilise que la bibliothèque standard.

```python
def video_kbps(target_mb, seconds, audio_kbps=128, margin=0.03):
    """Video bitrate (kbit/s) that fits target_mb (1 MB = 1,000,000 bytes)."""
    if seconds <= 0:
        raise ValueError("duration must be positive")
    total = target_mb * 8000 * (1 - margin) / seconds
    video = total - audio_kbps
    if video <= 0:
        raise ValueError("audio alone does not fit")
    return int(video)

def size_mb(video, audio, seconds):
    return (video + audio) * seconds / 8000

def bits_per_pixel(kbps, width, height, fps):
    return kbps * 1000 / (width * height * fps)

if __name__ == "__main__":
    for minutes in (1, 5, 20):
        v = video_kbps(100, minutes * 60)
        bpp = bits_per_pixel(v, 1920, 1080, 30)
        print(f"{minutes:>2} min in 100 MB: video {v} kbit/s, "
              f"{bpp:.3f} bits per pixel at 1080p30")

    assert video_kbps(100, 60) == 12805
    assert size_mb(video_kbps(100, 300), 128, 300) <= 100
    assert abs(size_mb(8000, 0, 10) - 10) < 1e-9
    try:
        video_kbps(1, 3600)
    except ValueError:
        pass
    else:
        raise AssertionError("should not fit")
```

Lance `python3 budget.py`. Notre sortie :

```text
 1 min in 100 MB: video 12805 kbit/s, 0.206 bits per pixel at 1080p30
 5 min in 100 MB: video 2458 kbit/s, 0.040 bits per pixel at 1080p30
20 min in 100 MB: video 518 kbit/s, 0.008 bits per pixel at 1080p30
```

Les 100 Mo ne sont qu'un exemple ; utilise la limite réelle, et vérifie si elle compte un mégaoctet comme 1 000 000 ou 1 048 576 octets. Le script garde une marge de 3 % pour la surcharge du conteneur, ce qui est notre hypothèse. Quand les bits par pixel diminuent, attends-toi à des dégâts visibles et envisage une résolution plus basse.

Encode ensuite en deux passes, en remplaçant 2458 par ta valeur (syntaxe macOS et Linux ; sous Windows, écris `NUL` à la place de `/dev/null`) :

```bash
ffmpeg -y -i in.mp4 -c:v libx264 -b:v 2458k -pass 1 -pix_fmt yuv420p -an -f null /dev/null
ffmpeg -i in.mp4 -c:v libx264 -b:v 2458k -pass 2 -pix_fmt yuv420p -c:a aac -b:a 128k -movflags +faststart out.mp4
```

Vérifie ensuite la taille réelle ; l'encodeur vise une moyenne et ne la promet pas.

Pour réduire aussi la résolution, ajoute `-vf "scale=-2:720"` aux deux passes. Le `-2` conserve les proportions avec une largeur paire.

## Erreurs courantes

- Recompresser encore et encore un export déjà compressé. Repars de l'original.
- Écraser le fichier source.
- Lancer ces commandes sur des images HDR sans vérifier. Elles écrivent une vidéo 8 bits et ne font aucun mappage tonal HDR vers SDR : les couleurs peuvent être fausses. Teste d'abord un extrait.
- Juger sur un aperçu de la taille d'un téléphone alors que le public regarde sur une télévision.
- Augmenter le débit d'une mauvaise source en espérant voir revenir les détails.
- Compresser avant de monter. Monte d'abord, compresse en dernier.

Si le problème vient du son, compresser ne le réglera pas. Vois [comment supprimer le bruit de fond](@guide:denoise-audio) et [normaliser le volume sonore](@guide:audio-loudness). Pour le cadrage, vois [passer d'une vidéo horizontale à verticale](@guide:vertical-video), et pour les sous-titres, [créer des sous-titres SRT](@guide:srt-subtitles). Notre guide des [outils vidéo IA gratuits](@guide:free-ai-video-tools), celui sur l'[IA pour créateurs YouTube](@guide:ai-for-youtube-creators) et la [checklist gratuite du workflow](@res:free-workflow) couvrent le reste de la chaîne.

## Pour aller plus loin

**Pourquoi le grain coûte cher.** Un encodeur vidéo économise de la place en réutilisant ce qui se ressemble entre les images et à l'intérieur de chacune. Le grain aléatoire change à chaque image : il y a donc peu à réutiliser. Débruiter avant d'encoder donne des fichiers plus petits mais modifie l'image, et c'est un choix créatif.

**Comparer honnêtement.** Ne lance le SSIM que sur des fichiers de même résolution et dont les images sont alignées. Si tu as réduit la sortie, remets-la à l'échelle avant de comparer, et dis-le.

**Codecs plus récents.** Ton FFmpeg inclut peut-être des encodeurs H.265 ou AV1. Leurs valeurs de CRF ne sont pas interchangeables avec celles du H.264, et il faut confirmer la lecture sur les appareils visés. Nous ne les avons pas testés ici.

**Limites du test.** Quatre secondes, un contenu synthétique, un preset et une machine. Nous n'avons mené aucun test de visionnage formel.

## Questions fréquentes

### Peut-on compresser une vidéo sans aucune perte ?

Rarement avec un gain utile. La copie de flux ne perd rien mais change à peine la taille. Un réencodage avec perte gagne de la place et perd quelque chose.

### Quel CRF utiliser ?

Le nombre le plus élevé qui te paraît encore identique sur ton propre extrait. Les images varient trop pour une réponse unique.

### Pourquoi mon fichier a-t-il grossi ?

La source était sans doute déjà plus compressée que ce que demande ton réglage. Garde la source ou essaie un CRF plus élevé.

### `-c:a copy` affecte-t-il la qualité ?

Non. Les paquets audio sont transmis sans modification.

### Un compresseur gratuit en ligne convient-il ?

Peut-être, mais tu envoies ton fichier à quelqu'un d'autre. Lis d'abord ses conditions de confidentialité. FFmpeg fonctionne sur ton propre ordinateur.
