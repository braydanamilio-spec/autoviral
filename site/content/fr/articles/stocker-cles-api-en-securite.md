---
id: api-key-safety
title: Stocker ses clés d'API en sécurité et gérer une fuite
description: Stocker ses clés d'API : variables d'environnement, fichiers .env, vérifications Git, rotation et réaction à une fuite, avec un scanner Python à lancer.
order: 211
category: workflows
tags: clés d'API|sécurité de l'IA|Git
tagkeys: api-keys|ai-security
flow: Sortir les clés du code>Ignorer .env>Analyser fichiers et historique>Limiter la clé>Renouveler ou révoquer
glance: Clé divulguée=révoquer d'abord|.gitignore=fichiers non suivis seulement|Partager=les noms, jamais les valeurs
anchors: stocker ses clés d'API en sécurité|fuite de clé d'API|fichier .env et git|renouveler une clé d'API
sources: OWASP : aide-mémoire sur la gestion des secrets|https://cheatsheetseries.owasp.org/cheatsheets/Secrets_Management_Cheat_Sheet.html;;GitHub : supprimer des données sensibles|https://docs.github.com/en/authentication/keeping-your-account-and-data-secure/removing-sensitive-data-from-a-repository;;GitHub : à propos de l'analyse des secrets|https://docs.github.com/en/code-security/secret-scanning/introduction/about-secret-scanning;;GitHub : à propos de la protection au push|https://docs.github.com/en/code-security/secret-scanning/introduction/about-push-protection;;Git : gitignore|https://git-scm.com/docs/gitignore;;Git : git log|https://git-scm.com/docs/git-log;;Python : os.environ|https://docs.python.org/3/library/os.html;;OpenAI Help : sécurité des clés d'API|https://help.openai.com/en/articles/5112595-best-practices-for-api-key-safety;;Claude Code : permissions|https://code.claude.com/docs/en/permissions
related: safety, claude-code, get-api-key, ai-on-phone, mcp-config-errors, claude-md-project-setup
level: Débutant
value: Un scanner basé sur la bibliothèque standard qui n'affiche jamais les valeurs trouvées, une séquence Git testée pour un .env suivi et une procédure en cas de fuite.
format: incident-runbook
opening: situation
date: 2027-01-29
publish_at: 2027-01-29T10:00
verified: 2026-12-05
code_test: run
approved: 2026-12-05 owner standing rule 2026-12-04: web articles publish when QA passes; translation reviewed by a separate AI agent (owner decision 2026-12-05 relayed by coordinating session: no native review)
---

Tu es sur le point de pousser un projet et tu remarques une clé d'API au milieu du code. Pour stocker tes clés d'API en sécurité, **garde-les hors du code source, lis-les depuis l'environnement ou un gestionnaire de secrets, ne committe jamais le fichier qui les contient et donne à chaque clé le moins de pouvoir possible**. Si une clé a déjà atterri dans un commit, une discussion ou une capture d'écran, révoque-la d'abord. Le nettoyage vient ensuite.

Une clé d'API fonctionne comme un mot de passe pour un programme. Celui qui la détient peut agir à ta place, dans la limite des permissions de cette clé. Cela peut signifier des frais sur ton compte ou un accès à tes données.

## Choisir où vit la clé

| Où | Raisonnable pour | Principale faiblesse |
| --- | --- | --- |
| Tapée dans le code source | Rien | Voyage avec chaque copie et chaque commit |
| Variable d'environnement | Scripts locaux, services simples | Visible par le processus et ses processus enfants |
| Fichier `.env`, ignoré par Git | La machine d'un seul développeur | Un fichier en texte clair sur le disque |
| Gestionnaire de secrets | Équipes et production | Plus de configuration et ses propres règles d'accès |

Les variables d'environnement sont un progrès par rapport à une clé écrite en dur, pas un coffre-fort. L'[aide-mémoire de l'OWASP](https://cheatsheetseries.owasp.org/cheatsheets/Secrets_Management_Cheat_Sheet.html) avertit qu'elles peuvent être exposées par les listes de processus, les processus enfants, les journaux et les vidages mémoire. En production, un gestionnaire de secrets dédié vaut la peine.

## Utiliser une variable d'environnement

En bash ou zsh, ceci lit la clé sans l'afficher et sans placer sa valeur dans ton historique de commandes :

```bash
read -rs DEMO_API_KEY
export DEMO_API_KEY
```

Colle la clé après la première ligne, puis appuie sur Entrée. La variable dure le temps de cette session du shell. Dans PowerShell, `$env:DEMO_API_KEY = "YOUR_KEY_HERE"` fait le même travail, mais ton historique peut conserver la ligne.

En Python, lis-la et arrête-toi tôt si elle manque :

```text
import os
key = os.environ.get("DEMO_API_KEY")
if not key:
    raise SystemExit("Set DEMO_API_KEY first")
```

Python capture `os.environ` au démarrage de l'interpréteur, comme l'explique la [documentation du module os](https://docs.python.org/3/library/os.html). Une variable définie plus tard dans une autre fenêtre n'apparaîtra pas dans un programme déjà lancé.

N'affiche pas la clé pour la vérifier. Affiche seulement si elle existe.

## Utiliser un fichier .env sans le committer

Un fichier `.env` est une liste de lignes `NAME=value`. La bibliothèque standard de Python ne le charge pas pour toi. Dans un shell POSIX, tu peux charger un fichier simple ainsi :

```bash
set -a
. ./.env
set +a
```

Le shell exécute ce fichier comme du code : ne charge donc qu'un fichier que tu as écrit ou entièrement vérifié. Mets entre guillemets les valeurs qui contiennent des espaces ou des symboles du shell.

Ensuite, protège-le avant ton premier commit :

```text
# .gitignore
.env
.env.*
!.env.example
```

Committe un `.env.example` avec uniquement des noms et de fausses valeurs, par exemple `DEMO_API_KEY=YOUR_KEY_HERE`. Tes coéquipiers savent quelles variables il leur faut, et aucun secret ne circule.

### Le piège : un fichier que Git suit déjà

La [documentation de gitignore](https://git-scm.com/docs/gitignore) indique que les fichiers déjà suivis ne sont pas concernés. Ajouter `.env` à `.gitignore` après coup ne change rien. Vérifie et corrige ainsi :

```bash
git check-ignore -v .env
git rm --cached .env
git check-ignore -v .env
git log --all --oneline -- .env
```

Nous avons lancé ceci dans un dépôt jetable avec une fausse clé. La première vérification n'a rien affiché, car le fichier était suivi. Après `git rm --cached`, la seconde a affiché la règle correspondante. Le log montrait toujours l'ancien commit. **Retirer le fichier du suivi ne le supprime pas de l'historique.** Committe le retrait et considère comme divulguée toute clé présente dans cet historique si le dépôt a été partagé un jour. Préviens d'abord tes coéquipiers : lorsqu'ils récupéreront ce commit, Git peut supprimer leur propre copie de `.env`, ils doivent donc la sauvegarder.

## Analyser tes fichiers avant de pousser

Ce script n'utilise que la bibliothèque standard. Il cherche des formes courantes de clés et signale le fichier, la ligne et le type. Il n'affiche jamais le texte trouvé. Enregistre-le hors de ton projet sous le nom `keyscan.py`.

```python
import os, re, sys, tempfile

# Rough shapes only. Add the prefixes your own providers use.
PATTERNS = [
    ("prefixed key", re.compile(r"\b(?:sk|pk|ghp|rk)[-_][A-Za-z0-9_-]{16,}")),
    ("assigned secret", re.compile(
        r"(?i)(?:api[_-]?key|secret|token|password)\w*[\"']?\s*[=:]\s*[\"']?(?!YOUR|<|\$|os\.)[A-Za-z0-9_\-]{12,}")),
]
SKIP_DIRS = {".git", "node_modules", ".venv", "venv", "__pycache__"}

def scan_text(text):
    """Return (line number, kind). The matched value is never returned."""
    hits = []
    for number, line in enumerate(text.splitlines(), 1):
        for kind, pattern in PATTERNS:
            if pattern.search(line):
                hits.append((number, kind))
                break
    return hits

def scan_folder(root):
    for folder, dirs, files in os.walk(root):
        dirs[:] = [d for d in dirs if d not in SKIP_DIRS]
        for name in sorted(files):
            if name == ".env" or name.startswith(".env."):
                if name != ".env.example":
                    continue  # real secrets belong here; keep it out of Git instead
            path = os.path.join(folder, name)
            if not os.path.isfile(path) or os.path.getsize(path) > 1_000_000:
                continue
            with open(path, encoding="utf-8", errors="ignore") as f:
                for number, kind in scan_text(f.read()):
                    yield os.path.relpath(path, root), number, kind

def env_is_ignored(root):
    """Simple check of the top .gitignore; `git check-ignore -v .env` is the real test."""
    try:
        with open(os.path.join(root, ".gitignore"), encoding="utf-8") as f:
            lines = {line.strip() for line in f}
    except FileNotFoundError:
        return False
    ignore = {".env", "/.env", ".env*", "*.env"}  # ".env.*" alone does not match ".env"
    undo = {"!.env", "!/.env", "!.env*", "!*.env"}
    return bool(lines & ignore) and not lines & undo

def require_key(name, env=None):
    env = os.environ if env is None else env
    value = env.get(name, "").strip()
    if not value:
        raise SystemExit(f"Set {name} first. It is not in this process's environment.")
    return value

def selftest():
    fake = "sk-FAKE-not-a-real-key-000000"  # obviously fake, for testing only
    with tempfile.TemporaryDirectory() as root:
        def write(name, text):
            with open(os.path.join(root, name), "w", encoding="utf-8") as f:
                f.write(text)
        write("app.py", f'import os\nAPI_KEY = "{fake}"\n')
        write("safe.py", 'import os\nAPI_KEY = os.environ["DEMO_API_KEY"]\n')
        write(".env", f"DEMO_API_KEY={fake}\n")
        write(".env.example", "DEMO_API_KEY=YOUR_KEY_HERE\n")
        found = list(scan_folder(root))
        assert found == [("app.py", 2, "prefixed key")], found
        assert fake not in str(found)
        assert not env_is_ignored(root)
        write(".gitignore", ".env\n")
        assert env_is_ignored(root)
        for path, number, kind in found:
            print(f"{path}:{number}: {kind}")
    assert require_key("DEMO_API_KEY", {"DEMO_API_KEY": fake}) == fake
    print("self-test passed")

if __name__ == "__main__":
    if len(sys.argv) < 2:
        selftest()
    else:
        root = sys.argv[1]
        if not os.path.isdir(root):
            sys.exit("Give a folder to scan.")
        results = list(scan_folder(root))
        for path, number, kind in results:
            print(f"{path}:{number}: {kind}")
        if not env_is_ignored(root):
            print("note: no simple .env rule in the top .gitignore")
        print(f"{len(results)} line(s) to review")
        sys.exit(1 if results else 0)
```

Lance-le sans argument pour le tester sur des fichiers temporaires avec une clé manifestement fausse :

```bash
python3 keyscan.py
```

Voici la sortie de notre exécution :

```text
app.py:2: prefixed key
self-test passed
```

Puis pointe-le vers un projet :

```bash
python3 keyscan.py path/to/project
```

Le code de sortie 1 signifie qu'il y a des lignes à examiner. Attends-toi à des fausses alertes comme à des oublis. Le script ne connaît que quelques formes, ignore les gros fichiers et saute volontairement les vrais fichiers `.env`. Il lit le dossier de travail, pas l'historique Git. Si tu l'enregistres dans le dossier analysé, il signalera sa propre fausse clé de test.

Pour chercher une chaîne précise dans l'historique, Git propose `-S`, qui trouve les commits ayant changé le nombre d'occurrences de cette chaîne :

```bash
git log --all --oneline -S"sk-FAKE"
```

Cherche un préfixe court et non secret. Taper une vraie clé entière dans une commande l'enregistre dans l'historique de ton shell.

## Si une clé a fuité, suis cet ordre

- **Révoque-la ou renouvelle-la** dans le tableau de bord du fournisseur. Le [guide de GitHub](https://docs.github.com/en/authentication/keeping-your-account-and-data-secure/removing-sensitive-data-from-a-repository) place cette étape avant tout nettoyage de l'historique.
- **Crée une nouvelle clé** avec uniquement les permissions nécessaires et mets à jour les endroits qui l'utilisent.
- **Vérifie la consommation et les journaux** à la recherche de requêtes que tu n'as pas faites. Contacte le fournisseur si tu en trouves.
- **Retire le secret** des fichiers actuels, des journaux, des tickets et des messages de discussion.
- **Décide pour l'historique.** Le réécrire est perturbant, et facultatif une fois l'ancienne clé morte.
- **Ajoute un garde-fou** pour que le même chemin ne puisse plus fuiter.

Pour réécrire l'historique, GitHub documente l'outil séparé `git-filter-repo`. Lis la page entière avant de le lancer. Les empreintes des commits changent, et un ancien clone peut repousser les données. Des copies peuvent aussi survivre dans des forks, des clones et des vues en cache. Supprimer un fichier ou un commit ne remplace donc jamais la révocation de la clé.

## Prévoir la rotation avant d'en avoir besoin

La rotation consiste à remplacer volontairement une clé. Une routine sereine ressemble à ceci : créer la nouvelle clé, la déployer, confirmer que les requêtes réussissent, puis révoquer l'ancienne. Si tu soupçonnes une fuite, saute la période de chevauchement et révoque tout de suite, même si quelque chose casse.

Note pour chaque clé : son nom, le service qui l'utilise, son responsable et l'endroit où elle est stockée. N'écris jamais la valeur. Choisis ensuite une date de revue adaptée au risque. L'OWASP conseille d'ajuster la fréquence de rotation aux privilèges et à l'exposition de la clé.

## Pour aller plus loin

**Réduire le rayon des dégâts.** Utilise une clé par projet et par personne. Fixe des plafonds de dépenses là où le fournisseur les propose, et vérifie si un plafond bloque les requêtes ou envoie seulement une alerte. Les [conseils d'OpenAI](https://help.openai.com/en/articles/5112595-best-practices-for-api-key-safety) couvrent aussi les dates d'expiration et les listes d'adresses IP autorisées.

**Garder les clés hors du client.** Tout ce qui est envoyé à un navigateur ou à une application mobile peut être extrait. Place ton propre serveur entre l'application et le fournisseur.

**Laisser aussi la plateforme surveiller.** GitHub indique que l'[analyse des secrets](https://docs.github.com/en/code-security/secret-scanning/introduction/about-secret-scanning) couvre sans frais tout l'historique des dépôts publics. La [protection au push](https://docs.github.com/en/code-security/secret-scanning/introduction/about-push-protection) peut bloquer un push contenant un type de secret pris en charge. Elle ne reconnaît pas tous les secrets, et un blocage peut être contourné.

**Se méfier des outils d'IA.** Un assistant de programmation peut lire des fichiers de ton projet. Dans [Claude Code](@guide:claude-code), une règle de refus peut bloquer la lecture de `.env` ; vois aussi [la configuration de CLAUDE.md](@guide:claude-md-project-setup) et l'[aide-mémoire Claude Code](@res:claude-code). Une règle limite les lectures de cet outil, pas celles de chaque programme que tu le laisses exécuter. Pour les serveurs d'outils, notre page sur les [erreurs de configuration MCP](@guide:mcp-config-errors) montre comment partager une configuration sans partager de valeurs. Le contenu lu par un agent peut porter des instructions hostiles : lis aussi notre page sur l'[injection de prompt](@guide:prompt-injection).

## Quand ces conseils ne s'appliquent pas

Cette page convient aux particuliers et aux petites équipes. Les organisations réglementées ou de grande taille ont généralement des règles obligatoires de stockage des secrets, de rotation et de signalement des incidents. Suis-les et préviens vite ton équipe de sécurité en cas de fuite. Notre scanner est un outil pédagogique, pas un remplacement d'un scanner maintenu. Pour des habitudes plus larges, vois [utiliser l'IA en sécurité](@guide:safety) et la [checklist d'usage sûr de l'IA](@res:safety).

## Questions fréquentes

### Un dépôt privé est-il un endroit sûr pour une clé ?

Non. Collaborateurs, intégrations et clones locaux en reçoivent tous une copie. Un dépôt peut aussi devenir public plus tard.

### J'ai supprimé le commit tout de suite. Faut-il quand même renouveler la clé ?

Oui. Tu ne peux pas savoir qui l'a copiée entre-temps. La révocation est l'étape qui rend la copie inutile.

### Chiffrer le fichier .env suffit-il ?

Cela aide en cas de disque perdu ou de dossier partagé. Le programme a toujours besoin de la valeur en clair, et la clé de déchiffrement doit elle aussi être à l'abri.

### Puis-je envoyer une clé à un collègue par messagerie ?

Évite. Donne à chacun sa propre clé, ou partage-la via un gestionnaire de secrets qui enregistre les accès.

### Que doit montrer un journal ?

Le nom de la variable et si elle était présente. Jamais la valeur, et attention aux en-têtes complets des requêtes.
