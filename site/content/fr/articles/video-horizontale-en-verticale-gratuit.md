---
id: vertical-video
title: Passer une vidéo horizontale en vertical 9:16 gratuitement
seo_title: Vidéo horizontale en vertical 9:16, gratuit
description: Transforme une vidéo 16:9 en 9:16 pour Shorts, Reels ou TikTok gratuitement : recadrage, fond flou ou bandes, avec ton navigateur ou FFmpeg.
order: 213
category: workflows
tags: vidéo verticale|Shorts YouTube|vidéo
tagkeys: vertical-video|shorts|video
flow: Choisir le cadrage>Découper le clip>Recadrer>Ajouter des sous-titres>Regarder sur un téléphone
glance: Coût=gratuit|Sortie courante=1080 x 1920|Compromis=le recadrage garde environ un tiers de la largeur
anchors: vidéo horizontale en verticale|16:9 en 9:16|faire des Shorts à partir d'une longue vidéo|ffmpeg recadrer 9:16
sources: Aide YouTube : Shorts de trois minutes|https://support.google.com/youtube/answer/15424877;;Aide YouTube : premiers pas avec les Shorts|https://support.google.com/youtube/answer/10059070;;TikTok Ads : spécifications des publicités in-feed aux enchères|https://ads.tiktok.com/resources/help/article/tiktok-auction-in-feed-ads;;Instagram Platform : IG User Media (spécifications des Reels)|https://developers.facebook.com/documentation/instagram-platform/instagram-graph-api/reference/ig-user/media;;Filtres FFmpeg : crop, scale, pad, overlay, boxblur|https://ffmpeg.org/ffmpeg-filters.html;;FFmpeg : streamcopy (copie de flux)|https://ffmpeg.org/ffmpeg.html
related: free-ai-video-tools, ai-for-youtube-creators, screen-recording, srt-subtitles, audio-loudness
level: Débutant
value: Un tableau de décision entre recadrage, flou ou mise en page, des commandes FFmpeg testées et un script en bibliothèque standard qui calcule la fenêtre de recadrage et la part d'image perdue.
format: decision-tree
opening: generic-you-situation
date: 2027-02-04
publish_at: 2027-02-04T10:00
verified: 2026-12-05
code_test: run
approved: 2026-12-05 owner standing rule 2026-12-04: web articles publish when QA passes; translation reviewed by a separate AI agent (owner decision 2026-12-05 relayed by coordinating session: no native review)
---

Tu as une bonne vidéo en grand écran et tu la veux sur un téléphone, à la verticale. Il existe des moyens gratuits : **recadrer** une fenêtre 9:16 si le sujet reste dans une zone, ou **faire tenir** l'image entière sur un fond flou si les bords comptent. [Clips verticaux](/fr/apps/vertical-clipper/) fait les deux dans ton navigateur sans envoyer le fichier ; FFmpeg fait les deux en ligne de commande. Une taille de sortie courante est 1080 x 1920.

## Choisis d'abord le cadrage

Passer au format d'un téléphone n'est pas un simple redimensionnement. Garder toute la hauteur d'une image 16:9 et la couper en 9:16 ne conserve qu'environ 31,6 % de la largeur. Décide ce que tu peux te permettre de perdre.

| Tes images | Utilise | Pourquoi |
| --- | --- | --- |
| Une personne, plutôt immobile | Recadrage | Le visage remplit l'écran |
| Un orateur qui passe d'un endroit à un autre | Recadrage, découpé en plusieurs clips | Chaque clip a sa propre position |
| Capture d'écran, diapos, graphique | Image entière sur fond flou | Recadrer supprimerait des mots |
| Deux personnes très éloignées | Image entière, ou un clip par orateur | Une fenêtre étroite ne peut pas contenir les deux |
| Petit texte qui doit être lu | Réenregistrer ou reconstruire en vertical | Un texte réduit peut être illisible sur un téléphone |

Un chemin de décision rapide :

1. Mets en pause à plusieurs moments. Dessine (ou imagine) une fenêtre étroite d'un tiers de la largeur.
2. Tout ce qui compte tient-il dans une seule position de la fenêtre ? Recadre.
3. Cela ne tient-il que si la fenêtre saute à certains moments ? Découpe la vidéo à ces moments.
4. Sinon, fais tenir l'image entière et utilise l'espace vide pour un titre ou des sous-titres.

## Ce que disent les plateformes

Vérifié le 2026-12-05, et les pages des plateformes changent :

- **YouTube :** sa [page d'aide sur les Shorts](https://support.google.com/youtube/answer/15424877) indique que les vidéos mises en ligne après les dates mentionnées, au format **carré ou vertical**, d'une durée maximale de **trois minutes**, sont classées comme Shorts. Une autre [page d'aide](https://support.google.com/youtube/answer/10059070) donne une résolution maximale de 1080p pour les Shorts.
- **Publicités TikTok :** la [spécification des publicités in-feed aux enchères](https://ads.tiktok.com/resources/help/article/tiktok-auction-in-feed-ads) recommande le vertical 9:16, au moins 540 x 960 pour les publicités non Spark. C'est une spécification publicitaire, pas une règle pour les publications ordinaires.
- **Instagram Reels via l'API :** la [référence de publication](https://developers.facebook.com/documentation/instagram-platform/instagram-graph-api/reference/ig-user/media) recommande le 9:16 pour éviter le recadrage ou les espaces vides, avec 23 à 60 FPS. La mise en ligne dans l'application peut suivre d'autres limites.

Nous ne publions pas de valeurs en pixels pour les « zones sûres ». Les boutons et les légendes couvrent des parties de l'écran différemment selon les applications et les formats : prévisualise sur un vrai téléphone.

## Option 1 : dans le navigateur avec Clips verticaux

1. Ouvre [Clips verticaux](/fr/apps/vertical-clipper/) et choisis un fichier vidéo sur ton appareil. Les liens vers YouTube ou des publications sur les réseaux ne sont pas acceptés.
2. Règle **Début (secondes)** et **Fin (secondes)** pour le clip. Il commence par les 30 premières secondes ; tu peux avoir jusqu'à 20 clips.
3. Sous **Cadrage**, choisis **Recadrer pour remplir** et ajuste la position horizontale, la position verticale et le zoom (jusqu'à 4 fois), ou choisis **Image entière sur fond flou**.
4. Joins éventuellement un fichier SRT ou WebVTT. Les temps des répliques se comptent à partir du début du clip : utilise le décalage si ton fichier est calé sur la vidéo complète.
5. Choisis la taille de sortie, 720 x 1280 (par défaut) ou 1080 x 1920, puis appuie sur **Exporter ce clip** ou **Tout exporter**.
6. Télécharge et regarde chaque fichier.

À savoir avant de commencer :

- l'export se fait en **temps réel** : un clip d'une minute prend environ une minute, et l'onglet doit rester visible ;
- la position du recadrage est fixe pour chaque clip ; elle ne suit pas les visages ;
- la vidéo est réencodée, une partie de la qualité est donc perdue ;
- le résultat est en MP4 ou en WebM selon ton navigateur ; vérifie que la destination l'accepte ;
- le cadre en pointillés de la zone sûre est un repère approximatif de l'outil, pas une spécification de plateforme, et il n'est pas exporté.

## Option 2 : avec FFmpeg

Ces trois commandes ont été exécutées avec FFmpeg 8.1.2 sur une vidéo de test synthétique en 1920 x 1080, et chacune a produit un fichier en 1080 x 1920. La [documentation des filtres](https://ffmpeg.org/ffmpeg-filters.html) explique chaque filtre utilisé.

**Recadrage centré :**

```bash
ffmpeg -i in.mp4 -vf "crop=ih*9/16:ih,scale=1080:1920,setsar=1" -c:v libx264 -c:a copy crop.mp4
```

**Image entière avec bandes noires :**

```bash
ffmpeg -i in.mp4 -vf "scale=1080:1920:force_original_aspect_ratio=decrease,pad=1080:1920:(ow-iw)/2:(oh-ih)/2,setsar=1" -c:v libx264 -c:a copy bars.mp4
```

**Image entière sur une copie floutée :**

```bash
ffmpeg -i in.mp4 -vf "split[a][b];[a]scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,boxblur=20:2[bg];[b]scale=1080:1920:force_original_aspect_ratio=decrease[fg];[bg][fg]overlay=(W-w)/2:(H-h)/2,setsar=1" -c:v libx264 -c:a copy blur.mp4
```

L'image doit être réencodée ; `-c:a copy` conserve le [flux audio tel quel](https://ffmpeg.org/ffmpeg.html). Si ton format audio ne peut pas aller dans un MP4, remplace-le par `-c:a aac`. Ajoute `-ss 60 -t 30` avant le nom de sortie pour exporter 30 secondes à partir de la première minute.

## Calcule le recadrage d'un sujet décentré

Si l'orateur se tient à gauche du centre, indique sa position par un nombre de 0 (bord gauche) à 1 (bord droit). Ce script en bibliothèque standard calcule la fenêtre et affiche la commande. Il n'a pas besoin de FFmpeg pour s'exécuter et n'ouvre aucune vidéo.

```python
def even(x):
    return int(x // 2) * 2

def crop_window(sw, sh, centre=0.5, tw=1080, th=1920):
    """Largest 9:16 window; centre = subject position, 0 left .. 1 right."""
    if sw * th >= sh * tw:          # source is wider than the target
        w, h = even(sh * tw / th), even(sh)
    else:
        w, h = even(sw), even(sw * th / tw)
    x = even(min(max(centre * sw - w / 2, 0), sw - w))
    return w, h, x, (sh - h) // 2

def report(sw, sh, centre=0.5):
    w, h, x, y = crop_window(sw, sh, centre)
    kept = 100 * w * h / (sw * sh)
    return w, h, x, y, round(kept, 1), round(1080 / w, 2)

def fitted(sw, sh, tw=1080, th=1920):
    """Size of the whole picture placed inside the vertical frame."""
    k = min(tw / sw, th / sh)
    w, h = even(sw * k), even(sh * k)
    return w, h, round(100 * w * h / (tw * th), 1)

def command(src, sw, sh, centre, out="vertical.mp4"):
    w, h, x, y = crop_window(sw, sh, centre)
    vf = f"crop={w}:{h}:{x}:{y},scale=1080:1920,setsar=1"
    return ["ffmpeg", "-i", src, "-vf", vf, "-c:v", "libx264",
            "-c:a", "copy", out]

if __name__ == "__main__":
    for sw, sh in ((1280, 720), (1920, 1080), (3840, 2160)):
        w, h, x, y, kept, up = report(sw, sh)
        print(f"{sw}x{sh}: crop {w}x{h} at x={x}, keeps {kept}%, scale x{up}")
    print("fit 1920x1080:", fitted(1920, 1080))
    print(" ".join(command("in.mp4", 1920, 1080, 0.3)))

    assert crop_window(1920, 1080) == (606, 1080, 656, 0)
    assert crop_window(1920, 1080, 0.0)[2] == 0
    assert crop_window(1920, 1080, 1.0)[2] == 1920 - 606
    assert fitted(1920, 1080)[:2] == (1080, 606)
    assert crop_window(1080, 1920)[:2] == (1080, 1920)
```

Enregistre-le sous `vertical.py` et lance `python3 vertical.py`. Notre exécution a affiché :

```text
1280x720: crop 404x720 at x=438, keeps 31.6%, scale x2.67
1920x1080: crop 606x1080 at x=656, keeps 31.6%, scale x1.78
3840x2160: crop 1214x2160 at x=1312, keeps 31.6%, scale x0.89
fit 1920x1080: (1080, 606, 31.6)
ffmpeg -i in.mp4 -vf crop=606:1080:272:0,scale=1080:1920,setsar=1 -c:v libx264 -c:a copy vertical.mp4
```

Lis ces chiffres comme un avertissement sur la qualité. Un recadrage depuis du 720p est agrandi 2,67 fois, depuis du 1080p 1,78 fois, alors que la 4K est réduite. Agrandir n'ajoute aucun détail. Avec l'image entière, celle-ci n'occupe que 31,6 % du cadre vertical, et son texte devient petit.

## Pièges à vérifier

- **Les sous-titres incrustés** dans la source peuvent être coupés par un recadrage. Pars d'un master propre et ajoute les sous-titres après le recadrage. Vois [comment créer des sous-titres SRT](@guide:srt-subtitles).
- **Les logos et bandeaux** sur les bords disparaissent ou sont coupés en deux.
- **Les mouvements rapides** peuvent sortir du cadre. Regarde le clip en entier, pas seulement la miniature.
- **Le son** n'est pas amélioré par le recadrage. Vérifie-le avec [notre guide du volume sonore](@guide:audio-loudness).
- **Droits.** Ne réutilise que des images et de la musique qui t'appartiennent ou que tu es autorisé à utiliser.

Un bon clip a aussi besoin d'un début compréhensible à lui seul. Pour la préparation, lis [IA pour créateurs YouTube](@guide:ai-for-youtube-creators), [outils vidéo IA gratuits](@guide:free-ai-video-tools) et la [checklist gratuite du workflow IA](@res:free-workflow). Avant de publier quoi que ce soit avec des voix ou des images synthétiques, regarde comment nous signalons le [contenu généré par IA](@page:ai).

## Pour aller plus loin

**Pourquoi des nombres pairs.** Le script arrondit les tailles et les décalages à la valeur paire inférieure, un choix sûr pour le format de pixel 4:2:0, très courant. La fenêtre fait ainsi 606 pixels au lieu des 607,5 exacts, soit un très léger étirement lors de la mise à l'échelle en 1080 x 1920.

**Rapport d'aspect des pixels.** `setsar=1` déclare les pixels carrés, pour que les lecteurs n'étirent pas le résultat. Dans notre test de recadrage, l'outil d'analyse a indiqué un rapport d'affichage 9:16.

**Comment l'outil du navigateur enregistre.** Il lit ton fichier, dessine chaque image sur un canevas et enregistre ce canevas avec le son grâce à MediaRecorder, en demandant 8 Mbps pour le 1080p et 5 Mbps pour le 720p. C'est le navigateur qui décide de l'encodage réel.

**Sujets en mouvement.** Aucune des deux méthodes ne suit un visage. Découper en clips est le substitut manuel. Pour un mouvement continu, utilise un logiciel de montage avec des images clés.

**Limites de notre test.** Nous avons vérifié les dimensions de sortie sur des images synthétiques. Nous n'avons pas comparé la qualité d'image, ni testé des fichiers de téléphone pivotés ou des sources HDR, ni mis les résultats en ligne sur une plateforme.

## Questions fréquentes

### Le format carré 1:1 suffit-il pour les Shorts ?

La page de YouTube compte les vidéos carrées ou verticales de trois minutes au maximum. Un carré ne remplit pas un écran de téléphone tout en hauteur.

### Faut-il exporter en 720 x 1280 ou en 1080 x 1920 ?

Utilise 1080 x 1920 quand ta source a assez de détail et que ton appareil peut l'enregistrer de façon fluide ; sinon, essaie 720 x 1280.

### Clips verticaux envoie-t-il ma vidéo ?

Non. Elle est lue, jouée et enregistrée dans l'onglet du navigateur.

### Puis-je plutôt pivoter la vidéo de 90 degrés ?

Le public verrait alors tout de côté. Ne pivote que si les images ont été tournées à la verticale et enregistrées couchées.

### Puis-je obtenir des sous-titres sans les taper ?

[Studio de sous-titres](/fr/apps/subtitle-studio/) peut créer un brouillon à partir de la parole dans ton navigateur. Relis-le avant de l'incruster.
