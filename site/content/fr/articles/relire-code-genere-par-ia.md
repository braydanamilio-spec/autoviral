---
id: review-ai-code
title: Comment relire le code écrit par une IA avant de s'y fier
seo_title: Relire le code généré par IA avant de s'y fier
description: Relis le code d'une IA dans un ordre fixe : périmètre, tests, dépendances, lignes à risque, puis exécution. Avec un scanner de diff en Python.
order: 221
category: workflows
tags: revue de code|Programmation|tests logiciels
tagkeys: code-review|coding
flow: Vérifier le périmètre>Vérifier les tests>Vérifier les paquets>Lire les lignes>L'exécuter
glance: À lire d'abord=la liste des fichiers modifiés|Alerte rouge=un test supprimé|Preuve=tu l'as exécuté
anchors: relire du code généré par IA|comment vérifier le code d'une IA|peut-on faire confiance au code IA|checklist de revue de code IA
sources: Google : que chercher dans une revue de code|https://google.github.io/eng-practices/review/reviewer/looking-for.html;;GitHub Docs : relire du code généré par IA|https://docs.github.com/en/copilot/tutorials/review-ai-generated-code;;Claude Code : bonnes pratiques|https://code.claude.com/docs/en/best-practices;;git-diff|https://git-scm.com/docs/git-diff
related: git-for-ai-coding, claude-code, chatgpt-vs-claude-coding, prompt-injection
level: Intermédiaire
value: Un ordre de relecture avec des conditions d'arrêt et un scanner Python (bibliothèque standard seule) qui désigne les lignes du diff à lire en premier.
format: checklist
opening: situation
date: 2027-02-11
publish_at: 2027-02-11T10:00
verified: 2026-12-05
code_test: run
approved: 2026-12-05 owner standing rule 2026-12-04: web articles publish when QA passes; translation reviewed by a separate AI agent (owner decision 2026-12-05 relayed by coordinating session: no native review)
---

Ton outil d'IA vient de modifier plusieurs fichiers et annonce que tout fonctionne. Avant de t'y fier, **vérifie cinq choses dans l'ordre : le périmètre du changement, les tests, les nouvelles dépendances, les lignes à risque, puis le comportement quand tu l'exécutes toi-même**. Arrête-toi et renvoie-le dès que l'une échoue. N'accepte pas un code que tu ne sais pas expliquer.

Cette page porte sur le jugement d'un changement. Elle ne dépend pas de l'outil qui l'a écrit. S'il te faut d'abord un moyen de revenir en arrière, pose un [point de contrôle Git](@guide:git-for-ai-coding).

## La checklist de relecture

- Les fichiers modifiés correspondent à la tâche, sans ajouts inexpliqués.
- Aucun test n'a été supprimé, ignoré ou affaibli.
- Chaque nouvelle dépendance existe, est bien celle voulue et est nécessaire.
- Pas de secrets, de contrôles de sécurité désactivés ni d'erreurs avalées en silence.
- Tu peux expliquer chaque ligne modifiée avec tes propres mots.
- Tu as lancé les tests et essayé la fonctionnalité, y compris avec une mauvaise entrée.

L'ordre est voulu. Les premières vérifications sont rapides et peuvent faire rejeter un changement avant que tu passes du temps à le lire de près.

## 1. Vérifier le périmètre

```bash
git status --short
git diff HEAD --stat
```

Les fichiers non suivis apparaissent dans `git status` mais pas dans `git diff`, comme le laisse entendre le [manuel de git diff](https://git-scm.com/docs/git-diff), qui ne compare que les commits, l'index et les fichiers suivis. Lance `git add -N .` pour rendre les nouveaux fichiers visibles dans le diff, puis `git reset -q` quand tu as fini de lire. Le reset retire tout de l'index et ne touche pas à tes fichiers. Ne saute pas cette étape : tant qu'un nouveau fichier est seulement marqué ainsi, `git restore --staged --worktree` et `git reset --hard` le suppriment, et `git stash` échoue. Si l'outil a déjà fait un commit, utilise `git diff <checkpoint>..HEAD --stat`.

Demande-toi pour chaque fichier : pourquoi fallait-il le modifier ? Une correction de bug qui réécrit aussi la configuration, reformate un dossier entier ou modifie un script de build mérite une question. Les gros changements mélangés sont difficiles à relire. Demande de retirer les parties sans rapport, ou de les séparer en commits distincts.

## 2. Vérifier les tests avant le code

Ouvre d'abord les changements dans les tests. Le [guide de GitHub pour relire du code généré par IA](https://docs.github.com/en/copilot/tutorials/review-ai-generated-code) met spécifiquement en garde contre les tests supprimés ou ignorés pour que le build passe. Surveille aussi une valeur attendue modifiée pour correspondre à une sortie fausse, et un mock qui remplace précisément ce qui est testé.

Le [guide de relecture de Google](https://google.github.io/eng-practices/review/reviewer/looking-for.html) demande si les tests échoueraient réellement au cas où le code casserait. Tu peux le vérifier directement : annule la correction, garde le nouveau test et lance-le. Un test qui passe toujours ne prouve rien sur la correction.

Des tests qui passent montrent seulement que les cas testés passent. Si le même outil a écrit le code et les tests, ils peuvent partager le même malentendu. Ajoute au moins un cas à toi, tiré du besoin et non du code.

## 3. Vérifier chaque nouvelle dépendance

Regarde `requirements.txt`, `pyproject.toml`, `package.json` ou leur équivalent, ainsi que les nouvelles lignes d'import. Le code généré peut nommer un paquet ou une fonction qui n'existe pas. Le guide de GitHub cite aussi le slopsquatting, qu'il décrit comme une attaque théorique utilisant des paquets faux ou malveillants. La crainte est que quelqu'un publie un paquet sous un nom que les modèles ont tendance à inventer.

Avant d'installer, trouve le paquet sur son registre officiel. Confirme l'orthographe, le lien vers le code source du projet, sa maintenance et sa licence. Exister ne suffit pas, car un paquet malveillant existe aussi. Demande si la bibliothèque standard ou un paquet que tu utilises déjà ferait l'affaire.

## 4. Scanner, puis lire les lignes à risque

Le script ci-dessous lit un diff et désigne les lignes qui méritent ton attention en premier. Il n'utilise que la bibliothèque standard, fonctionne hors ligne et n'exécute pas ton code.

```python
import re

RULES = [
    ("test-removed", "-", re.compile(r"^\s*(def test_|it\(|test\(|assert\b|expect\()")),
    ("test-skipped", "+", re.compile(r"pytest\.mark\.skip|unittest\.skip|\b(it|test|describe)\.skip\(")),
    ("error-swallowed", "+", re.compile(r"^\s*except\s*((Base)?Exception(\s+as\s+\w+)?\s*)?:|catch\s*(\([^)]*\))?\s*\{\s*\}")),
    ("tls-off", "+", re.compile(r"verify\s*=\s*False|rejectUnauthorized:\s*false")),
    ("shell-or-eval", "+", re.compile(r"shell\s*=\s*True|\beval\(|\bexec\(")),
    ("possible-secret", "+", re.compile(r"(?i)(api_?key|secret|token|password)\w*\s*[:=]\s*['\"][^'\"]{8,}['\"]")),
    ("new-import", "+", re.compile(r"^\s*(import\s+\w|from\s+[\w.]+\s+import\b)")),
]
DEPENDENCY_FILES = ("requirements.txt", "pyproject.toml", "package.json")

def scan(diff):
    """Return (rule, file, line_number) for each suspicious line of a unified diff."""
    found, path, old, new, in_hunk = [], "?", 0, 0, False
    for line in diff.splitlines():
        if line.startswith("diff --git "):
            path, in_hunk = line.split(" b/", 1)[-1], False
            if path.rsplit("/", 1)[-1] in DEPENDENCY_FILES:
                found.append(("dependency-file", path, 0))
            continue
        hunk = re.match(r"@@ -(\d+)(?:,\d+)? \+(\d+)", line)
        if hunk:
            old, new, in_hunk = int(hunk[1]), int(hunk[2]), True
            continue
        if not in_hunk or line.startswith("\\"):
            continue
        sign, text = line[:1], line[1:]
        number = old if sign == "-" else new
        for rule, wanted, pattern in RULES:
            if sign == wanted and pattern.search(text):
                found.append((rule, path, number))
        old += sign != "+"
        new += sign != "-"
    return found

SAMPLE = """diff --git a/pay.py b/pay.py
--- a/pay.py
+++ b/pay.py
@@ -1,3 +1,7 @@
 import json
+import fastpay_utils
+API_KEY = "demo-not-a-real-key"
 def send(url, body):
-    return post(url, body)
+    try:
+        return post(url, body, verify=False)
+    except Exception:
+        pass
diff --git a/test_pay.py b/test_pay.py
--- a/test_pay.py
+++ b/test_pay.py
@@ -1,3 +1,2 @@
-def test_rejects_negative_amount():
-    assert send_amount(-1) is False
+@pytest.mark.skip
 def test_ok():
diff --git a/requirements.txt b/requirements.txt
--- a/requirements.txt
+++ b/requirements.txt
@@ -1 +1,2 @@
 requests
+fastpay-utils
"""

def main(argv):
    if argv:
        with open(argv[0], encoding="utf-8", errors="replace") as handle:
            found = scan(handle.read())
    else:
        found = scan(SAMPLE)
        assert [f[0] for f in found] == ["new-import", "possible-secret", "tls-off",
                                          "error-swallowed", "test-removed", "test-removed",
                                          "test-skipped", "dependency-file"], found
        assert scan("") == []
    for rule, path, number in found:
        print(f"{rule:16} {path}:{number}")
    print(f"{len(found)} line(s) to read first")

if __name__ == "__main__":
    import sys
    main([a for a in sys.argv[1:] if not a.startswith("-")])
```

Enregistre-le sous `diff_scan.py` et lance `python3 diff_scan.py` sans argument pour analyser l'exemple intégré :

```text
new-import       pay.py:2
possible-secret  pay.py:3
tls-off          pay.py:6
error-swallowed  pay.py:7
test-removed     test_pay.py:1
test-removed     test_pay.py:2
test-skipped     test_pay.py:1
dependency-file  requirements.txt:0
8 line(s) to read first
```

Lance-le ensuite sur ton propre changement, en écrivant le diff hors du projet :

```bash
git add -N .
git diff HEAD > ../change.diff
git reset -q
python3 diff_scan.py ../change.diff
```

Pour les lignes supprimées, le numéro renvoie à l'ancien fichier ; pour les lignes ajoutées, au nouveau. Une entrée `dependency-file` porte le numéro 0 parce qu'elle signale le fichier entier.

C'est une recherche de motifs, pas un outil de sécurité. Il manque les erreurs de logique, la plupart des secrets et beaucoup de langages, et il peut signaler des lignes inoffensives. Une assertion modifiée apparaît comme `test-removed` même si la nouvelle est correcte. **Un rapport vide ne signifie pas que le code est sûr.** Supprime ensuite le fichier diff s'il peut contenir des données privées.

### Lire ce que le scanner ne peut pas juger

Lis maintenant le diff en entier. Pour chaque nouvelle logique, demande-toi :

- Que se passe-t-il avec une entrée vide, absente, très volumineuse ou hostile ?
- Où la saisie de l'utilisateur atteint-elle une requête de base de données, une commande shell, un chemin de fichier ou une page web ?
- Qui a le droit d'appeler cela, et où est-ce vérifié ?
- Que se passe-t-il quand l'appel réseau ou l'écriture du fichier échoue à mi-chemin ?
- Est-ce que cela existe déjà ailleurs dans le projet ?

La complexité est aussi un constat. Le guide de Google juge trop complexe un code que les lecteurs ne comprennent pas rapidement, et déconseille de construire pour des besoins que tu n'as pas encore. Demande la version la plus simple.

## 5. L'exécuter toi-même

Lance les tests dans ton propre terminal. Utilise ensuite la fonctionnalité comme le ferait un utilisateur : le cas normal, une entrée vide, un mauvais type et une action répétée. Utilise des données et des identifiants de test, jamais ceux de production.

Un message disant « tous les tests passent » est une affirmation. La preuve, c'est la sortie à ton écran. Si le projet n'a pas de tests, note les étapes que tu as essayées et leurs résultats, pour les répéter après le prochain changement. Pour les fonctionnalités qui appellent un modèle, quelques exemples fixes aident, comme dans [l'évaluation de LLM pour débutants](@guide:llm-eval).

Exécuter du code inconnu comporte un risque propre. Lis les scripts d'installation et les nouvelles commandes shell avant de lancer quoi que ce soit, et préfère un environnement isolé sans vrais secrets.

## Quand rejeter au lieu de réparer

Renvoie le changement, ou recommence, quand tu ne peux pas l'expliquer, quand il touche bien plus que la tâche, quand des tests ont été affaiblis sans raison, ou quand le corriger prendrait plus de temps que le réécrire. Donne une raison précise : « le test du montant négatif a été supprimé, restaure-le et corrige la fonction ».

Adapte l'effort au risque. Un script jetable sur des données copiées supporte une relecture plus légère. La connexion, les paiements, les droits d'accès, la suppression de données et les migrations exigent une personne qui connaît ce domaine. Si ce n'est pas toi, dis-le et demande-en une.

## Pour aller plus loin : un second relecteur

Un relecteur neuf aide parce qu'il n'a pas suivi le raisonnement qui a produit le code. Les [bonnes pratiques de Claude Code](https://code.claude.com/docs/en/best-practices) décrivent la relecture d'un diff par un sous-agent neuf, et préviennent aussi qu'un relecteur à qui l'on demande de trouver des problèmes aura tendance à en trouver. Demande-lui de signaler les manques qui affectent l'exactitude, et vérifie toi-même chaque constat.

Un modèle relecteur peut se tromper avec assurance, pour les raisons exposées dans les [hallucinations de l'IA](@guide:hallucination). Il ajoute une paire d'yeux ; il ne porte pas la responsabilité. Des commentaires ou des documents dans le code peuvent aussi tenter de l'orienter, comme le décrit [l'injection de prompt](@guide:prompt-injection).

Pour choisir entre assistants, fais passer [le même test de code](@guide:chatgpt-vs-claude-coding) sur ta propre tâche. Pour les habitudes de session autour de la planification et de la lecture des changements, garde [l'aide-mémoire Claude Code](@res:claude-code) sous la main, et vois le [mini-projet de première session](@guide:claude-code) si le travail au terminal est nouveau pour toi.

## Questions fréquentes

### Puis-je relire du code d'IA en étant débutant ?

Tu peux vérifier le périmètre, les tests supprimés, les nouveaux paquets et le comportement. Demande à l'outil d'expliquer les lignes, puis confirme l'explication dans la documentation officielle. Pour la sécurité ou l'argent, fais appel à un relecteur expérimenté.

### Suffit-il que les tests passent ?

Non. Les tests ne couvrent que les cas qui y sont écrits. Lis ce qu'ils vérifient, ajoute ton propre cas et essaie la fonctionnalité à la main.

### L'IA doit-elle relire son propre code ?

Elle peut repérer certaines erreurs, surtout dans une session neuve. Traite le résultat comme des suggestions. Il ne remplace ni ta lecture ni ton exécution des tests.

### Quelle quantité de code relire à la fois ?

Assez peu pour tout comprendre. Si ton attention décroche, demande un changement plus petit. Plusieurs petits commits sont plus faciles à vérifier et à annuler qu'un gros.
