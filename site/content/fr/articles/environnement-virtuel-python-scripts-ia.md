---
id: python-venv
title: Environnements virtuels Python pour lancer des scripts IA
seo_title: Environnement virtuel Python pour scripts IA
description: Lance tes scripts IA dans un environnement virtuel Python sans toucher au système : arbre de décision, commandes et test hors ligne.
order: 230
category: workflows
tags: Programmation|Débutants|environnement virtuel
tagkeys: coding|beginners
flow: Décider>Créer le venv>Activer>Installer>Enregistrer la liste
glance: Créer=python3 -m venv .venv|Vérifier=sys.prefix != sys.base_prefix|En cas de casse=supprimer et recréer
anchors: environnement virtuel Python|python venv|externally managed environment|pip install script IA
sources: Python : venv, création d'environnements virtuels|https://docs.python.org/3/library/venv.html;;Python Packaging User Guide : pip et environnements virtuels|https://packaging.python.org/en/latest/guides/installing-using-pip-and-virtual-environments/;;PyPA : environnements gérés de l'extérieur|https://packaging.python.org/en/latest/specifications/externally-managed-environments/;;pip : pip freeze|https://pip.pypa.io/en/stable/cli/pip_freeze/;;Documentation de pipx|https://pipx.pypa.io/stable/
related: api-key-safety, git-for-ai-coding, review-ai-code, rate-limit-429
level: Débutant
value: Un arbre de décision entre venv, pipx ou rien, plus un script exécutable hors ligne qui prouve quel interpréteur est isolé.
format: decision-tree
opening: mistake
date: 2027-02-24
publish_at: 2027-02-24T10:00
verified: 2026-12-05
code_test: run
approved: 2026-12-05 owner standing rule 2026-12-04: web articles publish when QA passes; translation reviewed by a separate AI agent (owner decision 2026-12-05 relayed by coordinating session: no native review)
---

L'erreur courante consiste à lancer `pip install` pour un script d'IA directement dans le Python que ton ordinateur utilise déjà. La solution : **donne à chaque projet son propre environnement virtuel**. Dans le dossier du projet, crée-le avec `python3 -m venv .venv`, active-le avec `source .venv/bin/activate` (Windows : `.venv\Scripts\activate`), puis installe avec `python -m pip install`. Si quelque chose casse, supprime `.venv` et reconstruis-le.

Un environnement virtuel est un dossier qui possède son propre emplacement pour les paquets installés. La [documentation de venv](https://docs.python.org/3/library/venv.html) indique qu'il est par défaut isolé des paquets de l'installation de base. Un projet peut ainsi avoir les versions de bibliothèques dont il a besoin sans changer ce que voient les autres.

Ce n'est pas un bac à sable de sécurité. Un script placé dedans peut toujours lire tes fichiers et utiliser ton réseau avec tes permissions. [Relis le code écrit par une IA](@guide:review-ai-code) avant de l'exécuter.

## Détermine ce qu'il te faut

Descends les questions et arrête-toi au premier « oui ».

```text
1. Installes-tu une application en ligne de commande voulue partout (pas une bibliothèque) ?
   oui -> envisage pipx
2. pip a-t-il refusé avec un message "externally managed" (géré de l'extérieur) ?
   oui -> crée un venv, ne force pas
3. S'agit-il d'un essai jetable ?
   oui -> un venv dans un dossier temporaire, à supprimer ensuite
4. Le script importera-t-il autre chose que la bibliothèque standard ?
   oui -> un venv par projet
5. Bibliothèque standard uniquement ?
   oui -> le venv est facultatif
```

| Ta situation | Choix | Raison |
| --- | --- | --- |
| Un script qui appelle un service d'IA via une bibliothèque | venv dans le projet | Les versions restent avec le projet |
| Deux projets veulent des versions différentes d'une bibliothèque | Deux venvs | Un environnement contient une seule version |
| Un outil fini, par exemple un formateur de code | pipx | Il crée un environnement par application |
| Un court script en bibliothèque standard | Rien, ou un venv | Il n'y a rien à installer |

[pipx](https://pipx.pypa.io/stable/) sert aux applications que tu lances comme des commandes. Il ne remplace pas un environnement de projet où ton propre code importe des bibliothèques.

## Crée et active l'environnement

macOS et Linux :

```bash
cd my-ai-project
python3 -m venv .venv
source .venv/bin/activate
python -m pip install requests
```

PowerShell sous Windows :

```powershell
cd my-ai-project
py -m venv .venv
.venv\Scripts\Activate.ps1
python -m pip install requests
```

Dans l'ancienne Invite de commandes, lance `.venv\Scripts\activate.bat`. Avec le shell fish, utilise `source .venv/bin/activate.fish`. `requests` n'est qu'un paquet d'exemple, et son installation exige une connexion réseau.

Si PowerShell refuse d'exécuter le script d'activation, la documentation de Python signale qu'il faudra peut-être l'autoriser pour ton utilisateur :

```powershell
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser
```

Cela modifie un réglage de sécurité de Windows pour ton compte. Sur un ordinateur professionnel, demande d'abord aux personnes qui le gèrent, ou passe-toi de l'activation comme décrit plus bas.

Quand tu as fini, tape `deactivate`. La fois suivante, il suffit de réactiver ; pas besoin de recréer ni de réinstaller.

Écrire `python -m pip` au lieu de `pip` tout court est une bonne habitude. L'installation va dans l'interpréteur que désigne `python`, et tu n'as que cette seule chose à vérifier.

## Passe-toi de l'activation quand elle gêne

L'activation est une commodité pour ton terminal. La documentation indique que tu peux à la place appeler l'interpréteur de l'environnement par son chemin complet :

```bash
.venv/bin/python my_script.py
```

Sous Windows, le chemin est `.venv\Scripts\python.exe`. C'est pratique pour les tâches planifiées et les tâches de l'éditeur, où personne ne tape `activate`. Dans un éditeur, sélectionne l'interpréteur situé dans `.venv` pour que le bouton Exécuter utilise le même que ton terminal.

## Vérifie quel Python tu utilises vraiment

La plupart des confusions « module introuvable » viennent d'un interpréteur qui installe et d'un autre qui exécute. Le test documenté : dans un environnement virtuel, `sys.prefix` diffère de `sys.base_prefix`.

Le programme ci-dessous n'utilise que la bibliothèque standard et fonctionne hors ligne. Il indique si l'interpréteur courant est dans un venv, en construit un temporaire sans pip, pose la même question à son interpréteur, puis le supprime. Enregistre-le sous `venv_check.py`.

```python
import json, os, subprocess, sys, tempfile, venv

PROBE = (
    "import json, sys; print(json.dumps({"
    "'in_venv': sys.prefix != sys.base_prefix, 'prefix': sys.prefix}))"
)

def interpreter(env_dir):
    """Path to the Python inside an environment, without activating it."""
    if os.name == "nt":
        return os.path.join(env_dir, "Scripts", "python.exe")
    return os.path.join(env_dir, "bin", "python")

def probe(python):
    done = subprocess.run([python, "-c", PROBE], capture_output=True, text=True, check=True)
    return json.loads(done.stdout)

def demo():
    print("current interpreter in a venv:", sys.prefix != sys.base_prefix)
    with tempfile.TemporaryDirectory() as tmp:
        env_dir = os.path.join(os.path.realpath(tmp), ".venv")
        venv.EnvBuilder(with_pip=False, symlinks=os.name != "nt").create(env_dir)
        info = probe(interpreter(env_dir))
        assert info["in_venv"]
        assert os.path.samefile(info["prefix"], env_dir)
        with open(os.path.join(env_dir, "pyvenv.cfg"), encoding="utf-8") as f:
            cfg = dict(line.split("=", 1) for line in f if "=" in line)
        cfg = {k.strip(): v.strip() for k, v in cfg.items()}
        print("new environment is a venv:", info["in_venv"])
        print("sees system packages:", cfg["include-system-site-packages"])
    print("temporary environment removed:", not os.path.exists(env_dir))

demo()
```

Lance `python3 venv_check.py`. Depuis un interpréteur normal, non activé, la sortie est la suivante :

```text
current interpreter in a venv: False
new environment is a venv: True
sees system packages: false
temporary environment removed: True
```

La première ligne affiche `True` si tu l'exécutes dans un environnement. La troisième montre que les paquets du système sont masqués au nouvel environnement.

## Enregistre et reconstruis tes dépendances

Un environnement est jetable. La documentation dit de ne pas le déplacer ni le copier, et de ne pas le versionner dans Git. Ce que tu conserves, c'est la liste des paquets.

```bash
python -m pip freeze > requirements.txt
# plus tard, ou sur un autre ordinateur, dans un nouveau venv
python -m pip install -r requirements.txt
```

La [référence de pip freeze](https://pip.pypa.io/en/stable/cli/pip_freeze/) indique que la sortie liste les paquets installés au format requirements. Elle précise aussi que ce n'est ni un fichier de verrouillage ni le résultat d'un solveur de dépendances. Une liste produite sur un système peut demander des changements sur un autre.

À partir de Python 3.13, `venv` écrit un `.gitignore` pour Git dans l'environnement. Avec les versions plus anciennes, ajoute `.venv/` au fichier d'exclusion du projet. Vois [Git pour coder avec l'IA](@guide:git-for-ai-coding) pour créer des points de sauvegarde.

Les scripts d'IA ont souvent besoin d'une clé d'API. Ne l'écris ni dans le code ni dans `requirements.txt`, et ne la garde pas dans `.venv`. Suis le guide pour [stocker ses clés d'API en sécurité](@guide:api-key-safety).

## Quand pip dit que le système est géré de l'extérieur

Certains systèmes d'exploitation marquent leur Python pour que pip n'y installe rien hors d'un environnement virtuel. La [spécification d'empaquetage](https://packaging.python.org/en/latest/specifications/externally-managed-environments/) explique qu'un autre outil, en général le gestionnaire de paquets du système, est propriétaire de ces paquets.

Ne te rabats pas sur `--break-system-packages`. La spécification juge ce contournement risqué et avertit que mélanger les outils peut, au pire, casser le système d'exploitation. Crée plutôt un venv. Pour les applications en ligne de commande, utilise pipx.

Évite aussi `sudo pip install` pour contourner une erreur de permission. Cela dépose des fichiers là où ton système entend être le seul maître.

## Répare les problèmes courants

| Symptôme | Cause probable | Que faire |
| --- | --- | --- |
| `ModuleNotFoundError` après installation | Installé dans un autre interpréteur | Lancer le vérificateur, puis réinstaller avec `python -m pip` |
| Environnement cassé après avoir renommé le dossier | Un environnement ne se déplace pas | Supprimer `.venv`, recréer, réinstaller depuis la liste |
| Ne marche plus après une mise à jour de Python | Il pointe vers l'ancien Python de base | Le recréer |
| `python` introuvable sous macOS ou Linux | La commande est `python3` | Créer avec `python3` ; après activation, `python` fonctionne |
| L'installation échoue en compilant un paquet | Version de Python ou outils de compilation | Lire la première ligne d'erreur et les prérequis du paquet |

Quand tu demandes de l'aide à un outil d'IA, donne-lui l'erreur exacte et la sortie de `python --version`. Retire d'abord les clés et les chemins personnels.

## Avant d'exécuter un script qu'on t'a donné

Qu'il vienne d'un collègue, d'un tutoriel ou d'un assistant, traite un nouveau script dans cet ordre.

D'abord, lis les lignes d'import en tête. Tout ce qui ne fait pas partie de la bibliothèque standard doit être installé : tu sais ainsi s'il te faut un environnement. Note que le nom à installer peut différer du nom importé. Prends le nom d'installation dans la documentation de la bibliothèque, pas dans une supposition.

Ensuite, regarde chaque nom de paquet avant de l'installer. Un nom mal tapé ou inventé peut ne pas exister, ou appartenir à quelqu'un à qui tu n'as pas l'intention de faire confiance. Un environnement virtuel ne te protège pas d'un paquet malveillant.

Enfin, crée l'environnement, installe seulement ce dont le script a besoin et lance-le sur une copie de tes données. S'il fonctionne, enregistre la liste des paquets à côté du code, avec une courte note sur la version de Python utilisée. La personne suivante, toi compris dans six mois, n'aura pas à deviner.

## À retenir

- Un projet, un dossier `.venv`, créé avant la première installation.
- Installe avec `python -m pip` pour savoir quel interpréteur reçoit le paquet.
- Conserve `requirements.txt` ; considère `.venv` comme jetable.
- Un environnement virtuel sépare les paquets, pas les permissions.
- Ne force pas d'installation dans un Python géré par le système.

## Pour aller plus loin

**Sur quoi repose l'isolation.** L'environnement contient un fichier `pyvenv.cfg`. Son entrée `include-system-site-packages` vaut `false`, sauf si tu l'as créé avec `--system-site-packages`.

**Un pip à jour dès le départ.** `python3 -m venv --upgrade-deps .venv` met pip à jour pendant la création de l'environnement. Cela exige une connexion réseau.

**Et ensuite.** Si ton script appelle un modèle hébergé, ajoute des [nouvelles tentatives avec backoff sur les erreurs 429](@guide:rate-limit-429). Si tu préfères un modèle sur ta machine, vois comment [faire tourner un modèle hors ligne](@guide:local-llm). Pour les scripts de données, essaie de [nettoyer un CSV désordonné](@guide:clean-csv). Si un assistant écrit le script avec toi, commence par une [première session sûre avec Claude Code](@guide:claude-code).

## Questions fréquentes

### Faut-il un nouvel environnement virtuel pour chaque script ?

Non. Un par projet. Plusieurs scripts qui partagent les mêmes bibliothèques peuvent partager un environnement.

### Puis-je supprimer le dossier .venv ?

Oui, si tes propres fichiers n'y sont pas. Garde le code hors de `.venv` et conserve une liste des paquets, puis recrée-le quand tu veux.

### Un venv installe-t-il une autre version de Python ?

Non. Il est bâti sur un Python que tu possèdes déjà. Pour une autre version, installe d'abord cet interpréteur, puis crée l'environnement avec lui.

### Un environnement virtuel rend-il sûr un script inconnu ?

Non. Il sépare seulement les paquets. Le script et tout paquet installé s'exécutent avec les permissions de ton utilisateur.
