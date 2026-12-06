---
id: denoise-audio
title: Supprimer le bruit de fond d'un enregistrement gratuitement
seo_title: Supprimer le bruit de fond d'un audio gratuitement
description: Retire souffle, bourdonnement et bruit de pièce gratuitement avec Audacity ou FFmpeg, mesure ce qui change et découvre les bruits tenaces.
order: 217
category: workflows
tags: réduction du bruit|audio|FFmpeg
tagkeys: noise-reduction|audio|ffmpeg
flow: Garder l'original>Identifier le bruit>L'échantillonner>Réduire en douceur>Écouter>Exporter
glance: Coût=gratuit|Outils=Audacity ou FFmpeg|À surveiller=voix aqueuse ou creuse
anchors: supprimer le bruit de fond d'un audio|réduction de bruit gratuite|ffmpeg afftdn|profil de bruit audacity
sources: Filtres FFmpeg : afftdn, arnndn, anlmdn, highpass|https://ffmpeg.org/ffmpeg-filters.html;;FFmpeg : streamcopy (copie de flux)|https://ffmpeg.org/ffmpeg.html;;Manuel d'Audacity : Noise Reduction|https://manual.audacityteam.org/man/noise_reduction.html;;MDN : contrainte noiseSuppression|https://developer.mozilla.org/en-US/docs/Web/API/MediaTrackConstraints/noiseSuppression
related: audio-loudness, srt-subtitles, sharpen-photo, ai-meeting-notes, free-ai-video-tools, compress-video
level: Débutant
value: Un tableau des symptômes, une exécution mesurée d'afftdn qui montre pourquoi le plancher de bruit compte, et un mesureur de plancher de bruit en bibliothèque standard.
format: troubleshooting
opening: definition-contrast
date: 2027-02-08
publish_at: 2027-02-08T10:00
verified: 2026-12-05
code_test: run
approved: 2026-12-05 owner standing rule 2026-12-04: web articles publish when QA passes; translation reviewed by a separate AI agent (owner decision 2026-12-05 relayed by coordinating session: no native review)
---

La réduction de bruit abaisse un son indésirable situé **derrière** celui que tu veux garder ; ce n'est pas la même chose que réparer une voix déformée, saturée ou éloignée du micro. Pour retirer gratuitement un bruit constant : dans Audacity, sélectionne un passage qui ne contient que du bruit, relève son profil, puis applique Noise Reduction à toute la piste ; ou lance le filtre `afftdn` de FFmpeg. Commence doucement, écoute et garde l'original.

## Identifie d'abord le bruit

| Ce que tu entends | Type | Quoi essayer | Résultat réaliste |
| --- | --- | --- | --- |
| Souffle ou ventilateur constant | Stable, large bande | Noise Reduction d'Audacity ou `afftdn` | Souvent nettement meilleur |
| Grondement grave, chocs sur le bureau via le support | Basse fréquence | Filtre passe-haut | Aide contre le grondement sous la voix |
| Ronflement du secteur ou sifflement | Tons étroits | D'abord un filtre coupe-bande | Dépend des harmoniques |
| Circulation, foule, clavier, clics | Variable | Monter à la main ou réenregistrer | Faible avec les méthodes à profil |
| Pièce qui résonne | Réverbération | Se rapprocher, amortir la pièce | La réduction de bruit n'est pas l'outil |
| Distorsion qui crépite | Écrêtage | Baisser le niveau d'entrée et réenregistrer | Pas un problème de bruit |

Le [manuel d'Audacity](https://manual.audacityteam.org/man/noise_reduction.html) indique que son effet ne convient pas aux clics, aux pops ni aux bruits irréguliers comme la circulation ou un public. Il prévient aussi que les résultats peuvent décevoir quand le bruit est fort ou variable, ou quand la parole n'est pas beaucoup plus forte que le bruit.

## Voie 1 : Audacity

En suivant le manuel (nous n'avons pas exécuté Audacity pour ce guide) :

1. Ouvre une copie de ton enregistrement.
2. Sélectionne une partie qui ne contient **que du bruit**, par exemple une pause avant que tu parles. Le manuel demande au moins 2048 échantillons ; plus c'est long, mieux c'est.
3. Ouvre **Effect > Noise Removal and Repair > Noise Reduction** et appuie sur **Get Noise Profile**.
4. Sélectionne l'audio à nettoyer et rouvre l'effet.
5. Règle, écoute avec **Preview**, puis applique.
6. Exporte dans un nouveau fichier.

Le manuel énumère trois réglages : la réduction du bruit en dB, la sensibilité et le lissage en fréquence. Il conseille les valeurs les plus basses donnant un résultat acceptable. L'option **Residue** fait entendre ce qui serait retiré. Si tu y entends des mots, tu entames la voix.

## Voie 2 : FFmpeg

Pour un enregistrement ou un fichier vidéo :

```bash
ffmpeg -i in.mp4 -c:v copy -af "highpass=f=80,afftdn=nr=12:nf=-40" -c:a aac -b:a 192k -ar 48000 out.mp4
```

`-c:v copy` laisse l'image intacte, puisque la [copie de flux](https://ffmpeg.org/ffmpeg.html) ne la décode ni ne l'encode. Pour un fichier audio, utilise `ffmpeg -i in.wav -af "afftdn=nr=12:nf=-40" out.wav`.

La [documentation des filtres](https://ffmpeg.org/ffmpeg-filters.html) donne ceci pour `afftdn` :

- `nr` : quantité de réduction en dB ; 12 par défaut, de 0,01 à 97.
- `nf` : plancher de bruit estimé ; -50 par défaut, de -80 à -20.
- `tn` : suivre un plancher de bruit changeant ; désactivé par défaut.
- `om` : mode de sortie ; `om=n` ne sort que le bruit retiré, utile comme contrôle à l'oreille.

Le filtre `highpass` supprime ce qui se trouve sous une fréquence de coupure. Sa valeur par défaut documentée est de 3000 Hz, ce qui ruinerait la parole : règle donc toujours `f` toi-même. Les 80 Hz utilisés ici sont notre valeur de départ prudente ; écoute bien les voix graves.

FFmpeg propose aussi `anlmdn`, pour le bruit à large bande par moyennes non locales, et `arnndn`, un débruiteur de parole à réseau de neurones. `arnndn` exige un fichier de modèle que tu dois fournir ; n'en utilise un que s'il vient d'une source de confiance. Nous n'avons testé ni l'un ni l'autre.

## Ce qui s'est passé quand nous l'avons exécuté

Nous avons fabriqué un fichier synthétique avec FFmpeg 8.1.2 : deux secondes de bruit blanc seul, puis une tonalité de 300 Hz avec le même bruit. La tonalité remplace une voix ; ce n'est pas de la parole. Enregistre ceci sous `n.sh` dans un dossier vide et lance `bash n.sh`.

```bash
ffmpeg -y -v error -f lavfi -i sine=frequency=300:sample_rate=48000:duration=8 -f lavfi -i anoisesrc=color=white:amplitude=0.02:seed=7:sample_rate=48000:duration=8 -filter_complex "[0]volume=0:enable='lt(t,2)'[s];[s][1]amix=inputs=2:normalize=0" -c:a pcm_s16le noisy.wav
rms() { ffmpeg -hide_banner -i "$1" -af "atrim=$2:$3,astats=measure_perchannel=none:measure_overall=RMS_level" -f null - 2>&1 | grep -o 'RMS level dB: .*' | awk '{print $4}'; }
for f in highpass=f=80 afftdn=nr=12 afftdn=nr=12:nf=-40 afftdn=nr=24:nf=-40; do
  ffmpeg -y -v error -i noisy.wav -af "$f" -c:a pcm_s16le out.wav
  echo "$f noise=$(rms out.wav 0.5 1.5) tone=$(rms out.wav 4 6)"
done
echo "before noise=$(rms noisy.wav 0.5 1.5) tone=$(rms noisy.wav 4 6)"
```

Notre exécution a affiché :

```text
highpass=f=80 noise=-38.767793 tone=-21.026134
afftdn=nr=12 noise=-39.819677 tone=-21.019050
afftdn=nr=12:nf=-40 noise=-47.397804 tone=-21.064975
afftdn=nr=24:nf=-40 noise=-50.580902 tone=-21.069955
before noise=-38.740530 tone=-21.002609
```

Les valeurs sont des niveaux RMS en dBFS ; plus c'est négatif, plus c'est faible.

| Réglage | La partie bruit seul a baissé de | La partie tonalité a changé de |
| --- | --- | --- |
| Passe-haut à 80 Hz | presque rien | presque rien |
| `afftdn`, plancher par défaut | environ 1 dB | presque rien |
| `nf=-40`, `nr=12` | environ 9 dB | moins de 0,1 dB |
| `nf=-40`, `nr=24` | environ 12 dB | moins de 0,1 dB |

La leçon : avec le plancher par défaut de -50, le filtre a fait très peu, car notre bruit se situait vers -39. Lui indiquer où est le plancher a compté plus que tout le reste. De plus, doubler `nr` n'a pas doublé le bénéfice. Une tonalité pure est bien plus facile à préserver qu'une voix : cela ne dit donc rien du naturel qu'aura la parole.

## Mesure ton propre plancher de bruit

Ce script en bibliothèque standard repère la demi-seconde la plus calme et la plus forte d'un fichier WAV 16 bits et suggère un `nf` de départ.

```python
import array, math, random, wave

def read_mono(path):
    with wave.open(path, "rb") as w:
        if w.getsampwidth() != 2:
            raise ValueError("need 16-bit PCM WAV")
        n, rate = w.getnchannels(), w.getframerate()
        data = array.array("h", w.readframes(w.getnframes()))  # little-endian host
    return [v / 32768 for v in data[::n]], rate   # first channel only

def db(block):
    power = sum(v * v for v in block) / len(block)
    return 10 * math.log10(power) if power else -120.0

def report(samples, rate, window=0.5):
    """Quietest and loudest window levels in dBFS."""
    size = int(rate * window)
    levels = sorted(db(samples[i:i + size])
                    for i in range(0, len(samples) - size + 1, size))
    if not levels:
        raise ValueError("recording shorter than one window")
    return levels[0], levels[-1]

def suggest_nf(floor):
    """Starting noise_floor for afftdn, kept inside its -80..-20 range."""
    return max(-80, min(-20, round(floor)))

if __name__ == "__main__":
    random.seed(1)
    rate = 8000
    hiss = [random.gauss(0, 0.01) for _ in range(rate * 4)]
    voice = [0.2 * math.sin(2 * math.pi * 300 * i / rate) if i >= rate * 2 else 0.0
             for i in range(rate * 4)]
    mix = [a + b for a, b in zip(hiss, voice)]
    floor, loud = report(mix, rate)
    print(f"floor {floor:.1f} dBFS, loudest {loud:.1f} dBFS, "
          f"gap {loud - floor:.1f} dB, try nf={suggest_nf(floor)}")

    assert abs(floor - (-40)) < 0.5
    assert abs(loud - (-17)) < 0.5
    assert suggest_nf(-100) == -80 and suggest_nf(-3) == -20
    assert db([0.0] * 10) == -120.0
```

Lance `python3 floor.py`. Il construit son propre signal de test et a affiché :

```text
floor -40.1 dBFS, loudest -17.0 dBFS, gap 23.2 dB, try nf=-40
```

Pour ton enregistrement, convertis-le avec `ffmpeg -i in.mp4 -vn -ac 1 -c:a pcm_s16le a.wav`, puis lance :

```bash
python3 -c "from floor import *; f, l = report(*read_mono('a.wav')); print(f, l, suggest_nf(f))"
```

La commande suppose que ton fichier contient au moins une demi-seconde sans parole. Sinon, le « plancher » est en réalité de la parole faible et la suggestion est trop haute. Un fichier avec un silence numérique indiquera un plancher irréaliste, trop bas. Considère ce chiffre comme une première estimation.

## Écoute comme un critique

Mets un casque et compare les mêmes dix secondes avant et après. Les signes que tu es allé trop loin :

- la voix sonne aqueuse ou métallique ;
- les fins de mots ou les consonnes douces disparaissent ;
- le fond pompe, montant et descendant entre les mots ;
- le silence est si mort que les coupures deviennent évidentes.

Si tu entends cela, diminue la réduction. Un léger souffle constant est généralement plus agréable à écouter qu'une voix abîmée. C'est notre préférence éditoriale.

## Évite le problème la prochaine fois

Rapproche le micro de la bouche, éteins les ventilateurs quand c'est sans risque, ferme les fenêtres, ajoute des meubles rembourrés et des tissus et enregistre quelques secondes d'ambiance de la pièce au début. Quand tu enregistres avec un micro dans notre [Enregistreur d'écran](/fr/apps/screen-recorder/), il demande au navigateur l'annulation d'écho et la suppression du bruit. Ce sont des demandes : [MDN](https://developer.mozilla.org/en-US/docs/Web/API/MediaTrackConstraints/noiseSuppression) précise qu'un simple `true` est une préférence, et que la prise en charge est limitée. Il ne nettoie pas les fichiers que tu as déjà, et aucun de nos outils dans le navigateur ne le fait.

## Où placer la réduction de bruit dans l'ordre du travail

Nettoie d'abord le bruit, puis règle le niveau, car monter un enregistrement monte aussi son bruit. Vois [normaliser le volume sonore](@guide:audio-loudness). Ensuite, [crée les sous-titres](@guide:srt-subtitles), et seulement à la fin [compresse la vidéo](@guide:compress-video). Pour les appels, vois [compte rendu de réunion IA](@guide:ai-meeting-notes) ; pour la boîte à outils au sens large, les [outils vidéo IA gratuits](@guide:free-ai-video-tools) et la [checklist gratuite du workflow](@res:free-workflow). [Contrôle vidéo](/fr/apps/video-checker/) peut mesurer la sonie du résultat, mais ne mesure pas le bruit.

## Pour aller plus loin

**Pourquoi un échantillon de bruit aide.** Les méthodes à profil estiment à quoi ressemble le bruit selon les fréquences, puis atténuent les parties qui lui ressemblent. Quand la voix et le bruit partagent des fréquences, atténuer l'un touche l'autre.

**Échantillonner dans FFmpeg.** `afftdn` possède une commande `sample_noise` pour démarrer et arrêter l'apprentissage d'un profil à partir de l'entrée ; la documentation la montre avec `asendcmd`. Nous ne l'avons pas utilisée ici.

**Stéréo.** Si chaque canal a un bruit différent, vérifie les deux. Le script ne lit que le premier.

## Questions fréquentes

### Peut-on supprimer complètement le bruit ?

En général pas sans abîmer le son que tu veux garder. Vise un bruit qui se fait oublier.

### Faut-il débruiter avant de transcrire ?

Essaie les deux et compare le texte. Nous n'avons pas mesuré si cela aide.

### Puis-je retirer la musique derrière une voix ?

C'est de la séparation de sources, une tâche différente des méthodes présentées ici.

### Cela réduit-il la qualité vidéo ?

Pas avec `-c:v copy`. L'audio est réencodé : garde donc ton original.

### Est-il sûr d'envoyer des enregistrements à un nettoyeur en ligne ?

Vérifie qui les traite et ce qui est conservé, et obtiens le consentement des personnes enregistrées. Les deux voies ci-dessus s'exécutent sur ton ordinateur.
