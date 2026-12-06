---
id: audio-loudness
title: Volume sonore d'une vidéo (LUFS) et comment le normaliser gratuitement
seo_title: Normaliser le volume d'une vidéo (LUFS) gratuitement
description: Ce que signifie LUFS, quelles cibles sont réellement publiées et comment mesurer et normaliser gratuitement le son de ta vidéo avec FFmpeg ou Audacity.
order: 212
category: workflows
tags: LUFS|audio|vidéo
tagkeys: loudness|audio|video
flow: Mesurer>Choisir une cible>Vérifier les crêtes>Normaliser>Mesurer à nouveau
glance: Coût=outils gratuits|Unité=LUFS (intégré)|À surveiller=crête vraie et fréquence d'échantillonnage
anchors: normaliser le volume audio|c'est quoi LUFS|ffmpeg loudnorm en deux passes|vidéo au son trop faible
sources: Recommandation ITU-R BS.1770|https://www.itu.int/rec/R-REC-BS.1770;;EBU R 128 (2023)|https://tech.ebu.ch/docs/r/r128.pdf;;Apple Podcasts : exigences audio|https://podcasters.apple.com/support/893-audio-requirements;;Spotify : normalisation du volume|https://support.spotify.com/us/artists/article/loudness-normalization/;;Filtres FFmpeg : loudnorm, ebur128|https://ffmpeg.org/ffmpeg-filters.html;;FFmpeg : streamcopy|https://ffmpeg.org/ffmpeg.html;;Manuel Audacity : Loudness Normalization|https://manual.audacityteam.org/man/loudness_normalization.html;;Aide YouTube : encodage recommandé à la mise en ligne|https://support.google.com/youtube/answer/1722171
related: free-ai-video-tools, ai-for-youtube-creators, screen-recording, text-to-speech, srt-subtitles, vertical-video
level: Débutant
value: Un mesureur de sonie et calculateur de gain testé avec la bibliothèque standard, plus une exécution FFmpeg en deux passes que nous avons mesurée, y compris les cas où il change de mode ou de fréquence d'échantillonnage sans prévenir.
format: experiment
opening: number-from-a-source
date: 2027-02-01
publish_at: 2027-02-01T10:00
verified: 2026-12-05
code_test: run
approved: 2026-12-05 owner standing rule 2026-12-04: web articles publish when QA passes; translation reviewed by a separate AI agent (owner decision 2026-12-05 relayed by coordinating session: no native review)
---

Spotify indique diffuser les titres à [-14 LUFS](https://support.spotify.com/us/artists/article/loudness-normalization/) ; Apple recommande aux podcasteurs de rester à [environ -16 LKFS](https://podcasters.apple.com/support/893-audio-requirements). Pour normaliser gratuitement ta propre vidéo : mesure sa sonie intégrée, choisis la cible réellement publiée par ta destination, lance deux fois le filtre `loudnorm` de FFmpeg (ou Loudness Normalization dans Audacity), laisse l'image intacte et mesure à nouveau le résultat.

## LUFS en mots simples

LUFS signifie « unités de sonie relatives à la pleine échelle ». C'est un nombre qui indique à quel point un programme entier **sonne** fort, pas la hauteur de sa forme d'onde. Dans les fichiers normaux, toutes les valeurs sont négatives, et plus on approche de zéro, plus c'est fort : -14 est plus fort que -23. LKFS est la même unité sous un autre nom.

La mesure est définie dans la norme [ITU-R BS.1770](https://www.itu.int/rec/R-REC-BS.1770) ; la version indiquée comme en vigueur lors de notre vérification était la BS.1770-5. En bref, le signal est filtré pour se rapprocher de notre audition, moyenné sur de courts blocs, et les blocs très faibles sont ignorés pour que les pauses ne tirent pas le chiffre vers le bas.

Trois chiffres se confondent facilement :

- **Sonie intégrée (LUFS) :** tout le fichier en une seule valeur. C'est à elle que se réfèrent les cibles.
- **Crête vraie (dBTP) :** le niveau le plus haut de la forme d'onde reconstruite, y compris ce qui se passe entre les échantillons.
- **Crête d'échantillon (dBFS) :** l'échantillon stocké le plus haut. Elle peut être inférieure à la crête vraie.

## Quelle cible utiliser ?

Utilise le chiffre publié par le lieu qui reçoit le fichier. Voici ceux que nous avons pu confirmer sur des pages officielles le 2026-12-05 :

| Publié par | S'applique à | Sonie | Crête |
| --- | --- | --- | --- |
| [EBU R 128](https://tech.ebu.ch/docs/r/r128.pdf) | Programmes de radiodiffusion | -23,0 LUFS | -1 dBTP en production |
| [Apple Podcasts](https://podcasters.apple.com/support/893-audio-requirements) | Audio de podcast | environ -16 LKFS, ±1 dB | pas plus de -1 dB FS en crête vraie |
| [Spotify for Artists](https://support.spotify.com/us/artists/article/loudness-normalization/) | Masters musicaux et lecture | -14 LUFS | sous -1 dB en crête vraie ; -2 si plus fort que -14 |

**Et YouTube, TikTok ou Reels ?** Nous ne donnons aucun chiffre. La [page YouTube sur l'encodage à la mise en ligne](https://support.google.com/youtube/answer/1722171) que nous avons consultée liste le codec audio, les canaux, la fréquence d'échantillonnage et le débit, mais aucune cible de sonie. Les chiffres répétés par les blogs pour ces plateformes ne sont pas vérifiables par nous. Si un client ou une plateforme te donne une cible écrite, utilise-la. Si personne n'en donne, choisis une valeur, applique-la à toutes tes vidéos et écoute-les à côté de vidéos que tu trouves confortables. C'est un style maison, pas une règle.

## Mesurer avant de changer quoi que ce soit

La voie la plus rapide ne demande aucune installation. Notre [Contrôle vidéo](/fr/apps/video-checker/) lit un fichier vidéo ou audio dans ton navigateur, sans l'envoyer, et affiche la sonie intégrée et la crête d'échantillon. Connais ses limites :

- il mesure seulement ; il ne modifie pas ton fichier ;
- la case cible démarre à -14 comme repère courant, pas comme règle : saisis la tienne ;
- il indique la **crête d'échantillon**, pas la crête vraie ;
- il ne mesure l'audio que jusqu'à 15 minutes et 500 Mo, après rééchantillonnage à 48 kHz par le navigateur.

Avec FFmpeg installé, ceci affiche les chiffres nécessaires à l'étape suivante et n'écrit aucun fichier :

```bash
ffmpeg -hide_banner -i in.mp4 -af loudnorm=I=-16:TP=-1.5:LRA=11:print_format=json -vn -f null -
```

Ici, -16 n'est qu'une cible d'exemple. Remplace-la par la tienne. À la fin du journal, tu obtiens `input_i`, `input_tp`, `input_lra`, `input_thresh` et `target_offset`.

## Normaliser avec FFmpeg en deux passes

La [documentation de loudnorm](https://ffmpeg.org/ffmpeg-filters.html) décrit l'usage en une et en deux passes. Pour un fichier terminé, fais-en deux : réinjecte les valeurs mesurées.

```bash
ffmpeg -i in.mp4 -af "loudnorm=I=-16:TP=-1.5:LRA=11:measured_I=-21.57:measured_TP=-17.88:measured_LRA=8.20:measured_thresh=-31.57:offset=0.17:linear=true:print_format=summary" -c:v copy -c:a aac -b:a 192k -ar 48000 out.mp4
```

Utilise **tes** chiffres mesurés, pas ceux-ci. `-c:v copy` [copie le flux vidéo](https://ffmpeg.org/ffmpeg.html) sans le réencoder, seul le son est donc traité. `TP=-1.5` laisse un peu plus de marge que -1 ; cette marge est notre choix. Si tu tapes ceci dans zsh avec des variables du shell, écris `${VAR}` à l'intérieur des guillemets, car `$VAR:l` y a un sens particulier.

### Ce qui s'est passé quand nous l'avons lancé

Nous avons fabriqué une vidéo de test de 40 secondes avec une tonalité synthétique de 997 Hz qui change de niveau toutes les 10 secondes, et utilisé FFmpeg 8.1.2. Cette commande la crée, pour que tu puisses refaire le test :

```bash
ffmpeg -f lavfi -i "testsrc2=size=640x360:rate=30:duration=40" -f lavfi -i "aevalsrc='if(lt(t,10),0.1,if(lt(t,20),0.18,if(lt(t,30),0.07,0.1)))*sin(2*PI*997*t)':s=48000:d=40" -c:v libx264 -pix_fmt yuv420p -c:a aac -b:a 192k -ac 2 in.mp4
```

C'est une tonalité, pas de la parole : considère donc les résultats comme une démonstration de comportement. Nous avons mesuré chaque fichier avec la commande de mesure ci-dessus (`input_i` et `input_tp`) et lancé la seconde passe une fois par cible, en changeant seulement `I=`. Une autre version de FFmpeg peut donner des chiffres légèrement différents.

| Exécution | Mode signalé | Sonie remesurée | Crête vraie remesurée |
| --- | --- | --- | --- |
| Avant | aucun | -21,57 LUFS | -17,88 dBTP |
| Cible -16 | Linear | -15,97 LUFS | -12,31 dBTP |
| Cible -5 (volontairement extrême) | Dynamic | -5,24 LUFS | -1,50 dBTP |

Deux leçons. D'abord, lis la ligne « Normalization Type ». La documentation dit que le mode linéaire exige les quatre valeurs mesurées, une plage de sonie cible pas inférieure à celle de la source et un gain qui ne pousse pas la crête vraie au-delà de ta limite ; sinon il revient au mode **dynamique**, qui fait varier le niveau au fil du temps. Ensuite, le mode dynamique n'est pas tombé exactement sur la cible extrême : la sortie mesurait -5,24 LUFS pour une cible de -5, avec la crête vraie à la limite de -1,5. Mesure toujours le fichier de sortie.

Nous avons aussi lancé une seule passe à -16 sans `-ar 48000` : l'audio produit était à **96000 Hz**. La documentation explique que le mode dynamique suréchantillonne à 192 kHz pour détecter les crêtes vraies et demande de fixer explicitement la fréquence de sortie.

## Normaliser plutôt avec Audacity

Si tu préfères les boutons et travailles sur un fichier audio, le [manuel d'Audacity](https://manual.audacityteam.org/man/loudness_normalization.html) place la fonction sous **Effect > Volume and Compression > Loudness Normalization**. Choisis la sonie perçue et saisis ta cible ; la valeur par défaut est -23 LUFS. Note l'option « dual mono » : activée par défaut, elle change la façon de mesurer une piste mono, si bien qu'un autre mesureur peut différer d'environ 3 LU. Nous n'avons pas lancé Audacity pour ce guide ; ce paragraphe suit le manuel. Replace ensuite l'audio exporté dans ta vidéo avec ton logiciel de montage.

## Vérifier l'arithmétique avec Python

Ce script n'a besoin que de la bibliothèque standard, sans FFmpeg. Il implémente la mesure à 48 kHz, puis pose la question : si je monte simplement le volume jusqu'à la cible, les crêtes tiennent-elles encore ?

```python
import array, json, math, wave

RATE = 48000
# ITU-R BS.1770 K-weighting for 48 kHz: (b0, b1, b2, a1, a2)
SHELF = (1.53512485958697, -2.69169618940638, 1.19839281085285,
         -1.69065929318241, 0.73248077421585)
HIGHPASS = (1.0, -2.0, 1.0, -1.99004745483398, 0.99007225036621)

def biquad(x, c):
    b0, b1, b2, a1, a2 = c
    x1 = x2 = y1 = y2 = 0.0
    out = []
    for v in x:
        y = b0 * v + b1 * x1 + b2 * x2 - a1 * y1 - a2 * y2
        x2, x1, y2, y1 = x1, v, y1, y
        out.append(y)
    return out

def lk(power):
    return -0.691 + 10 * math.log10(power)

def lufs(channels):
    """Integrated loudness of 1 or 2 channels of floats at 48 kHz."""
    weighted = [biquad(biquad(c, SHELF), HIGHPASS) for c in channels]
    block, hop = int(0.4 * RATE), int(0.1 * RATE)
    powers = []
    for i in range(0, len(channels[0]) - block + 1, hop):
        p = sum(sum(v * v for v in c[i:i + block]) / block for c in weighted)
        if p > 0 and lk(p) > -70:          # absolute gate
            powers.append(p)
    if not powers:
        return None
    gate = lk(sum(powers) / len(powers)) - 10   # relative gate
    kept = [p for p in powers if lk(p) > gate]
    return lk(sum(kept) / len(kept))

def peak_db(channels):
    """Sample peak in dBFS (not true peak)."""
    top = max(abs(v) for c in channels for v in c)
    return 20 * math.log10(top) if top else float("-inf")  # pure silence

def plan(measured, peak, target, ceiling):
    """Plain gain needed, and whether peaks stay under the ceiling."""
    gain = target - measured
    return gain, peak + gain, peak + gain <= ceiling

def read_wav(path):
    with wave.open(path, "rb") as w:
        n = w.getnchannels()
        if w.getframerate() != RATE or w.getsampwidth() != 2 or n > 2:
            raise ValueError("need 48 kHz, 16-bit, mono or stereo WAV")
        data = array.array("h", w.readframes(w.getnframes()))  # little-endian host
    return [[v / 32768 for v in data[c::n]] for c in range(n)]

def tone(seconds, amp, freq=997):
    return [amp * math.sin(2 * math.pi * freq * i / RATE)
            for i in range(int(seconds * RATE))]

if __name__ == "__main__":
    quiet = tone(4, 0.05)
    clicky = list(quiet)
    clicky[1000] = 0.9                      # one loud click
    for name, ch in (("quiet tone", [quiet]), ("same + click", [clicky])):
        i, p = lufs([ch[0], ch[0]]), peak_db(ch)
        gain, new_peak, ok = plan(i, p, target=-16, ceiling=-1)
        print(f"{name}: {i:.1f} LUFS, peak {p:.1f} dBFS, gain {gain:+.1f} dB,"
              f" new peak {new_peak:.1f} dBFS, {'ok' if ok else 'TOO HIGH'}")

    assert abs(lufs([tone(4, 1.0)]) + 3.01) < 0.05
    a = lufs([quiet])
    assert abs(lufs([[v * 2 for v in quiet]]) - a - 6.02) < 0.05
    assert abs(lufs([quiet, quiet]) - a - 3.01) < 0.05
    assert abs(lufs([quiet + [0.0] * RATE * 4]) - a) < 0.2   # silence is gated
```

Enregistre-le sous `loudness.py` et lance `python3 loudness.py`. Notre exécution a affiché :

```text
quiet tone: -26.0 LUFS, peak -26.0 dBFS, gain +10.0 dB, new peak -16.0 dBFS, ok
same + click: -26.0 LUFS, peak -0.9 dBFS, gain +10.0 dB, new peak 9.1 dBFS, TOO HIGH
```

Les deux signaux ont la même sonie, mais l'un ne peut pas être simplement monté : un seul clic est déjà proche de la pleine échelle. Le gain est une soustraction (cible moins mesure), et chaque crête se déplace d'autant. Quand cela ne tient pas, il faut réparer le clic, limiter les crêtes ou accepter une cible plus basse.

Pour mesurer ton propre fichier, exporte un WAV 48 kHz 16 bits (`ffmpeg -i in.mp4 -vn -ar 48000 -ac 2 -c:a pcm_s16le a.wav`), puis appelle `lufs(read_wav("a.wav"))`. Sur le fichier de test ci-dessus, ce script a donné -21,44 LUFS et le filtre `ebur128` de FFmpeg a indiqué -21,4 pour l'original AAC. Avec un fichier silencieux, `lufs` renvoie `None`. Le Python pur est lent sur les longs fichiers.

## Corriger les problèmes que la normalisation ne règle pas

- **La musique couvre la voix.** Une seule valeur de gain déplace les deux ensemble. Baisse d'abord la musique dans ton montage.
- **Un intervenant est beaucoup plus faible.** Ajuste ce passage ou cette piste avant de normaliser l'ensemble.
- **Le bruit monte aussi.** Monter un enregistrement faible monte son souffle d'autant.
- **Enregistrement écrêté.** La distorsion déjà présente dans le fichier y reste.

## La place de nos autres outils

[Studio script vers vidéo](/fr/apps/script-to-video-studio/) ajuste au niveau **RMS** la voix off IA qu'il génère (cible -16 dBFS, crête maintenue à -1 dBFS ou moins). Le RMS n'est pas le LUFS : mesure donc la vidéo exportée si tu as une exigence de sonie. [Clips verticaux](/fr/apps/vertical-clipper/) n'a pas de réglage de volume ; règle d'abord le niveau de ta source, puis vois comment transformer une vidéo horizontale en vidéo verticale.

Pour le reste de la chaîne de production, lis [les outils vidéo IA gratuits](@guide:free-ai-video-tools), [l'IA pour créateurs YouTube](@guide:ai-for-youtube-creators), [la création de sous-titres SRT](@guide:srt-subtitles) et notre [checklist gratuite du workflow d'IA](@res:free-workflow). Si des voix IA font partie de ta vidéo, consulte [notre page sur le contenu généré par IA](@page:ai) pour voir comment nous signalons les nôtres.

## Pour aller plus loin

**Seuillage (gating).** Le mesureur utilise des blocs de 400 ms avec 75 % de recouvrement. Les blocs égaux ou inférieurs à -70 LKFS sont écartés, puis ceux situés à plus de 10 LU sous la moyenne restante. C'est pourquoi la dernière vérification du script, qui ajoute du silence, déplace à peine le résultat.

**Canaux.** Le même signal mono sur deux canaux mesure environ 3 LU de plus que sur un seul. Décide ce que tu mesures avant de comparer des outils.

**Plage de sonie.** La LRA décrit l'ampleur des variations de sonie. Dans notre test, une tonalité constante à LRA mesurée de 0,00 est restée en mode dynamique même avec une cible de -16, toutes les valeurs mesurées fournies et `linear=true`. Nous l'avons créée avec `ffmpeg -f lavfi -i "sine=frequency=997:sample_rate=48000:duration=40" -ac 2 c.wav`. Si cela t'arrive, ne présume pas le mode linéaire : lis le résumé.

**La normalisation à la lecture n'est pas ta normalisation.** Spotify indique appliquer un gain pendant la lecture et pouvoir limiter la hausse d'un titre faible faute de marge (headroom). D'autres services peuvent se comporter autrement, et nous n'affirmons rien sur ceux que nous n'avons pas vérifiés.

**Limites du script.** Il gère un ou deux canaux, uniquement des coefficients pour 48 kHz, uniquement la crête d'échantillon, et n'a pas été certifié avec des signaux de test officiels au-delà des assertions montrées.

## Questions fréquentes

### Plus fort, est-ce toujours mieux ?

Non. Si un service baisse les fichiers forts, la sonie en plus n'apporte rien et une limitation lourde peut te coûter de la qualité.

### La normalisation en crête, est-ce la même chose ?

Non. Elle met à l'échelle selon la crête la plus haute. Deux fichiers aux crêtes égales peuvent avoir des sonies très différentes.

### La normalisation réduit-elle la qualité de la vidéo ?

Avec `-c:v copy`, la vidéo n'est pas réencodée. Dans notre commande, l'audio est réencodé en AAC : garde donc l'original.

### Puis-je le faire sur un téléphone ?

Tu peux mesurer avec Contrôle vidéo dans un navigateur mobile s'il sait décoder ton fichier. La voie FFmpeg décrite plus haut est destinée à un ordinateur.

### Pourquoi deux mesureurs ne sont-ils pas d'accord ?

Vérifie quel fichier chacun a lu, la crête vraie contre la crête d'échantillon, le rééchantillonnage et le traitement du mono.
