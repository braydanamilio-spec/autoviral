---
id: git-for-ai-coding
title: Git pour coder avec l'IA : sauvegarder et annuler sans risque
seo_title: Git pour coder avec l'IA : sauvegarder et annuler
description: Les bases de Git avec un outil de code IA : un commit avant que l'agent agisse, puis la bonne commande pour annuler éditions, fichiers ou commits.
order: 220
category: workflows
tags: Git|Programmation|annuler des changements
tagkeys: git|coding
flow: Point de contrôle>Laisser l'outil travailler>Lire le diff>Garder ou annuler>Vérifier
glance: Avant l'outil=commit sur une branche|Nouveaux fichiers=restore les laisse|Jamais couverts=fichiers ignorés
anchors: git pour coder avec l'IA|annuler les changements de code d'une IA|point de contrôle git avant l'IA|git restore ou revert
sources: git-restore|https://git-scm.com/docs/git-restore;;git-stash|https://git-scm.com/docs/git-stash;;git-revert|https://git-scm.com/docs/git-revert;;git-reset|https://git-scm.com/docs/git-reset;;git-clean|https://git-scm.com/docs/git-clean;;git-reflog|https://git-scm.com/docs/git-reflog;;git-diff|https://git-scm.com/docs/git-diff;;Claude Code : checkpointing|https://code.claude.com/docs/en/checkpointing
related: review-ai-code, claude-code, claude-md-project-setup, api-key-safety
level: Débutant
value: Un tableau d'annulation par situation et une démo Python (bibliothèque standard) qui éprouve chaque commande dans un dépôt temporaire, y compris ce qu'elle laisse derrière.
format: incident-runbook
opening: direct-answer
date: 2027-02-12
publish_at: 2027-02-12T10:00
verified: 2026-12-05
code_test: run
approved: 2026-12-05 owner standing rule 2026-12-04: web articles publish when QA passes; translation reviewed by a separate AI agent (owner decision 2026-12-05 relayed by coordinating session: no native review)
---

Pour utiliser sans risque un outil de code IA, **fais un commit de ton état fonctionnel avant que l'outil y touche, travaille sur une branche séparée, lis le diff, puis garde ou annule**. Pour des modifications non commitées sur des fichiers suivis, utilise `git restore`. Pour de nouveaux fichiers, prévisualise avec `git clean -n`. Pour un commit déjà fait, utilise `git revert`. Un commit est ton point de contrôle. Tout ce que Git ne suit pas reste en dehors.

Cette page ne traite que de Git, elle s'applique donc à tout outil qui modifie des fichiers dans ton dossier. Pour une prise en main propre à un outil, vois la [première session Claude Code](@guide:claude-code). Pour juger si les changements sont bons, lis [comment relire du code écrit par IA](@guide:review-ai-code).

## Poser un point de contrôle avant que l'outil agisse

Lance ceci dans le dossier du projet :

```bash
git status
git add -A
git status
git commit -m "checkpoint before AI change"
git switch -c ai-attempt
```

Le second `git status` compte. `git add -A` indexe tout changement non ignoré, lis donc la liste avant de commiter. Si tu vois un fichier `.env`, une clé ou un gros fichier de données, retire-le de l'index avec `git restore --staged <file>` et ajoute-le à `.gitignore`. Dans un dépôt tout neuf sans aucun commit, cette commande n'a rien à partir de quoi restaurer : utilise alors `git rm --cached <file>`. Le guide pour [stocker ses clés d'API en sécurité](@guide:api-key-safety) explique que faire si une clé a déjà été commitée.

S'il n'y a rien à commiter, tu as déjà un point de contrôle : le dernier commit. Note son hash court avec `git log --oneline -1`. Grâce à la nouvelle branche, ta ligne principale reste telle quelle pendant que l'outil expérimente.

Fais de petites demandes. Une tâche par commit te donne de nombreux points de retour, au lieu d'un gros changement à accepter ou rejeter en bloc.

## Voir ce qui a réellement changé

```bash
git status --short
git diff HEAD
git diff --staged
```

D'après le [manuel de git diff](https://git-scm.com/docs/git-diff), `git diff` seul compare tes fichiers à l'index, `--staged` compare l'index au dernier commit, et `git diff HEAD` montre les deux ensemble. Aucun ne montre les fichiers non suivis. Un fichier tout neuf apparaît dans `git status` mais pas dans le diff. Lance `git add -N <file>` pour le marquer et son contenu s'affiche. **Lance ensuite `git restore --staged <file>` pour retirer la marque.** Tant que la marque est là, Git traite le fichier comme faisant partie de l'index : `git restore --staged --worktree` et `git reset --hard` le suppriment du disque, et `git stash` échoue.

Les outils qui exécutent des commandes shell peuvent aussi commiter d'eux-mêmes. Vérifie également `git log --oneline`. Si le travail est déjà commité sur ta branche, compare-le au point de contrôle avec `git diff <checkpoint>..HEAD`.

## Choisir l'annulation adaptée aux dégâts

| Situation | Commande | Ce qu'elle laisse |
| --- | --- | --- |
| Un fichier suivi est faux, non commité | `git restore --staged --worktree -- path` | Tous les autres changements |
| Toutes les modifications suivies sont fausses | `git restore --staged --worktree -- .` | Les fichiers non suivis et ignorés |
| De nouveaux fichiers dont tu ne veux pas | `git clean -nd`, puis `git clean -fd` | Les fichiers ignorés |
| Pas encore sûr, tu veux un dossier propre | `git stash push -u` | Les fichiers ignorés |
| Mauvais commit, l'historique doit rester | `git revert <commit>` | Les commits suivants |
| Besoin d'un seul fichier d'un ancien commit | `git restore --source=<commit> -- path` | L'index |
| Toute la branche est une impasse | commit ou stash, puis `git switch -` | La branche, que tu peux revisiter |

### Modifications non commitées

[`git restore`](https://git-scm.com/docs/git-restore) sans option restaure l'arbre de travail depuis l'index. Si l'outil a déjà indexé ses modifications, cela ramène la version indexée, pas ton point de contrôle. Ajouter `--staged --worktree` réinitialise les deux depuis le dernier commit. Un nouveau fichier déjà indexé est supprimé par cette commande, car le dernier commit ne le contient pas. Elle écrase aussi tes propres modifications non commitées, d'où le point de contrôle d'abord.

### Nouveaux fichiers

La restauration ne supprime pas les fichiers non suivis. [`git clean`](https://git-scm.com/docs/git-clean) le fait, définitivement. Lance toujours l'essai à blanc `git clean -nd` et lis chaque nom. N'ajoute pas `-x` à la légère : il supprime aussi les fichiers ignorés, où vivent souvent les réglages locaux.

### Mettre de côté plutôt que supprimer

[`git stash push -u`](https://git-scm.com/docs/git-stash) enregistre les changements suivis et les fichiers non suivis, puis nettoie le dossier. Récupère-les avec `git stash pop`. Si le pop provoque un conflit, Git conserve l'entrée du stash : rien n'est perdu pendant que tu le résous.

### Commits

[`git revert`](https://git-scm.com/docs/git-revert) enregistre un nouveau commit qui inverse un commit antérieur. Il exige un arbre de travail propre. Comme l'historique ne fait que s'allonger, c'est le bon choix pour un travail déjà poussé.

[`git reset --hard <commit>`](https://git-scm.com/docs/git-reset) fait reculer la branche et écrase les fichiers suivis. Les changements non commités sont perdus. Le manuel prévient aussi qu'il peut écraser des fichiers non suivis. Ne l'utilise qu'après avoir vérifié `git status` et en sachant ce que tu fais.

## Récupérer un commit abandonné

Si un reset t'a fait perdre un commit, consulte le [reflog](https://git-scm.com/docs/git-reflog) :

```bash
git reflog
git branch rescue "HEAD@{1}"
```

`HEAD@{1}` désigne l'endroit où se trouvait HEAD un déplacement plus tôt. Après d'autres déplacements, choisis la bonne ligne dans la liste. Le reflog est local à ton clone et ses entrées expirent ; le manuel indique par défaut 30 jours pour les entrées inaccessibles et 90 pour les accessibles. Il aide pour les commits. Ce n'est pas une sauvegarde du travail que tu n'as jamais commité.

## Le prouver dans un dépôt jetable

Enregistre ceci sous `undo_demo.py`. Il faut Python et le programme `git` ; le script n'utilise que la bibliothèque standard, fonctionne hors ligne et crée son propre dossier temporaire, supprimé à la fin. Il ignore tes réglages Git globaux et ne touche jamais à ton projet.

```python
import os, shutil, subprocess, tempfile
from pathlib import Path

def demo():
    root = Path(tempfile.mkdtemp(prefix="git-undo-"))
    env = dict(os.environ, GIT_CONFIG_GLOBAL=os.devnull, GIT_CONFIG_NOSYSTEM="1",
               GIT_AUTHOR_NAME="Demo", GIT_AUTHOR_EMAIL="demo@example.invalid",
               GIT_COMMITTER_NAME="Demo", GIT_COMMITTER_EMAIL="demo@example.invalid")
    for key in ("GIT_DIR", "GIT_WORK_TREE", "GIT_INDEX_FILE"):
        env.pop(key, None)

    def git(*args):
        done = subprocess.run(["git", *args], cwd=root, env=env, check=True,
                              capture_output=True, text=True)
        return done.stdout.strip()

    def write(name, text):
        (root / name).write_text(text, encoding="utf-8")

    def read(name):
        return (root / name).read_text(encoding="utf-8")

    try:
        git("init", "-q")
        write(".gitignore", ".env\n")
        write("app.py", "VERSION = 1\n")
        write(".env", "KEY=original\n")
        git("add", "-A")
        git("commit", "-qm", "checkpoint")
        start = git("rev-parse", "HEAD")

        # 1. An uncommitted bad edit plus a new file
        write("app.py", "VERSION = 'broken'\n")
        write("extra.py", "junk = True\n")
        write(".env", "KEY=changed\n")
        git("restore", "--staged", "--worktree", "--", ".")
        assert read("app.py") == "VERSION = 1\n"
        assert (root / "extra.py").exists()
        print("restore: tracked file is back, new file is still there")
        print("clean preview:", git("clean", "-nd"))

        # 2. Park everything, including untracked files
        git("stash", "push", "-u", "-q", "-m", "agent attempt")
        assert not (root / "extra.py").exists()
        assert read(".env") == "KEY=changed\n"
        print("stash -u: new file parked, ignored .env untouched")
        git("stash", "pop", "-q")
        assert (root / "extra.py").exists()

        # 3. A bad commit, undone by a new commit
        write("app.py", "VERSION = 2\n")
        git("add", "-A")
        git("commit", "-qm", "agent change")
        bad = git("rev-parse", "HEAD")
        git("revert", "--no-edit", bad)
        assert read("app.py") == "VERSION = 1\n"
        assert not (root / "extra.py").exists()
        assert git("rev-list", "--count", "HEAD") == "3"
        print("revert: content undone, history now has 3 commits")

        # 4. reset --hard, then find the lost commit again
        tip = git("rev-parse", "HEAD")
        git("reset", "-q", "--hard", start)
        assert git("rev-parse", "HEAD@{1}") == tip
        git("branch", "rescue", "HEAD@{1}")
        assert git("rev-parse", "rescue") == tip
        print("reflog: the dropped commit is saved on branch 'rescue'")
        assert read(".env") == "KEY=changed\n"
        print("ignored .env was never restored by any step")
    finally:
        shutil.rmtree(root, ignore_errors=True)

demo()
```

Lance `python3 undo_demo.py`. Une exécution réussie affiche :

```text
restore: tracked file is back, new file is still there
clean preview: Would remove extra.py
stash -u: new file parked, ignored .env untouched
revert: content undone, history now has 3 commits
reflog: the dropped commit is saved on branch 'rescue'
ignored .env was never restored by any step
```

Regarde la dernière ligne. Le script a modifié `.env` et aucune étape n'a rétabli l'ancienne valeur, parce que Git ne l'a jamais eue. Si un fichier de réglages compte, copie-le quelque part hors du projet avant une session risquée.

## Ce qu'un point de contrôle Git ne couvre pas

- Les fichiers ignorés, comme `.env` ou les bases locales listées dans `.gitignore`.
- Tout ce qui est hors du dossier du dépôt, y compris la configuration globale.
- Les effets des commandes : modifications de base de données, e-mails envoyés, versions déployées, paquets installés.
- Les commits déjà poussés, que d'autres ont pu récupérer.
- Un secret divulgué. Supprimer le fichier ne rend pas la clé sûre à nouveau ; révoque-la.

Pour ces cas, la défense intervient plus tôt. Limite ce que l'outil peut exécuter et tiens les vrais identifiants à l'écart. Le texte que lit l'outil peut aussi tenter de l'orienter, comme l'explique la page sur [l'injection de prompt](@guide:prompt-injection). Les réflexes généraux sont dans [utiliser l'IA en sécurité](@guide:safety).

## Pour aller plus loin : points de contrôle intégrés et règles du projet

Certains outils gardent leurs propres points de restauration. La [page sur le checkpointing](https://code.claude.com/docs/en/checkpointing) de Claude Code indique que `/rewind` restaure les fichiers modifiés par ses outils d'édition de fichiers. Un fichier modifié uniquement par des commandes shell n'est pas suivi, et la page précise que ces points de contrôle ne remplacent pas la gestion de versions. D'autres outils diffèrent : lis leur documentation avant de compter sur un bouton d'annulation.

Tu peux aussi écrire tes règles Git là où l'outil les lit, par exemple « ne fais ni commit ni push sans demander ». Le [guide de configuration de CLAUDE.md](@guide:claude-md-project-setup) montre comment faire pour un outil. Une instruction n'est pas un verrou, vérifie donc quand même `git log` ensuite. [L'aide-mémoire Claude Code](@res:claude-code) liste les commandes de session à côté des réflexes Git.

## Questions fréquentes

### Ai-je besoin de GitHub pour cela ?

Non. Toutes les commandes fonctionnent dans un dépôt local créé avec `git init`. Un dépôt distant ajoute une copie ailleurs, utile si ton disque lâche, mais il ne contient que ce que tu as poussé.

### Quelle différence entre restore, revert et reset ?

`restore` change le contenu des fichiers. `revert` ajoute un nouveau commit qui annule un précédent. `reset` déplace le pointeur de branche et, avec `--hard`, écrase aussi tes fichiers.

### Faut-il laisser l'outil d'IA exécuter des commandes Git ?

Les commandes de lecture comme `git status` et `git diff` présentent peu de risques. Réfléchis avant d'autoriser `commit`, et sois strict avec `push`, `reset` et `clean`, car leurs effets sont plus difficiles voire impossibles à annuler.

### Puis-je annuler si j'ai oublié le point de contrôle ?

En partie. Les fichiers suivis peuvent revenir au dernier commit, mais cela jette aussi ton propre travail non commité. Lance d'abord `git stash push -u` pour ne rien perdre, puis reprends ce qu'il te faut.
