---
id: schedule-scripts
title: Planifier un script gratuitement : le runbook
seo_title: Planifier un script gratuitement : le runbook
description: Planifie un script avec cron, launchd, Task Scheduler ou GitHub Actions, ajoute logs et heartbeat, et suis un runbook quand une tâche s'arrête.
order: 232
category: workflows
tags: tâche cron|planification de tâches|scripting
tagkeys: cron|task-scheduling|scripting
flow: Lancer à la main>Ajouter log et verrou>Choisir un planificateur>Tester tout de suite>Surveiller le heartbeat
glance: Coût=gratuit sur ton propre ordinateur|Risque principal=échec silencieux|À vérifier d'abord=la machine était-elle éveillée
anchors: planifier un script|cron pour débutants|planifier un script Python|launchd ou cron
sources: crontab(5) manual page|https://man7.org/linux/man-pages/man5/crontab.5.html;;Apple: scheduling timed jobs (archived)|https://developer.apple.com/library/archive/documentation/MacOSX/Conceptual/BPSystemStartup/Chapters/ScheduledJobs.html;;GitHub Docs: schedule event|https://docs.github.com/en/actions/reference/workflows-and-actions/events-that-trigger-workflows#schedule;;GitHub Docs: Actions billing|https://docs.github.com/en/billing/concepts/product-billing/github-actions
related: automation, api-key-safety, ai-crawlers, rate-limit-429, git-for-ai-coding
level: Débutant
value: Un script d'encadrement de tâche exécutable, en bibliothèque standard, avec verrou, log et contrôle de fraîcheur, plus un runbook symptôme par symptôme pour les tâches qui ne se sont pas lancées.
format: incident-runbook
opening: question
date: 2027-02-26
publish_at: 2027-02-26T10:00
verified: 2026-12-05
code_test: run
approved: 2026-12-05 owner standing rule 2026-12-04: web articles publish when QA passes; translation reviewed by a separate AI agent (owner decision 2026-12-05 relayed by coordinating session: no native review)
---

Comment lancer un script chaque matin sans payer de serveur ? Utilise le planificateur que ton système possède déjà : **cron** sous Linux, **launchd** sur Mac, **Task Scheduler** (le Planificateur de tâches) sous Windows. Si ton ordinateur est souvent éteint, l'alternative gratuite à examiner est un workflow GitHub Actions planifié. Dans tous les cas, appelle le script par son chemin complet, écris un log et garde la trace du dernier succès pour remarquer quand il s'arrête.

Nous avons exécuté le script d'encadrement Python ci-dessous. Les extraits cron, launchd, Task Scheduler et GitHub Actions suivent la documentation et les pages de manuel citées, mais nous ne les avons pas exécutés comme tâches planifiées : teste donc chacun sur ton propre système.

Cette page est un runbook. D'abord, tu configures la tâche pour que l'échec soit visible. Ensuite, quand quelque chose ne va pas, tu remontes du symptôme à la cause.

## Choisir où la tâche s'exécute

| Option | Adaptée à | Principal inconvénient |
| --- | --- | --- |
| cron | Les machines Linux qui restent allumées | Les exécutions manquées pendant la veille sont sautées |
| launchd | macOS | Un fichier de liste de propriétés est plus verbeux |
| Task Scheduler | Windows | Les réglages de compte et d'ouverture de session comptent |
| GitHub Actions | Les tâches sans fichiers locaux | Les exécutions peuvent être retardées ou abandonnées |

Si la tâche lit des fichiers sur ton portable, laisse-la sur le portable. Si elle n'appelle que des services web publics, un exécuteur hébergé peut convenir. Pour les flux qui relient des applications sans code, lis comment fonctionne l'automatisation par IA avant d'écrire le moindre script. Le [planificateur de première automatisation](@res:automation) t'aide à noter le déclencheur, les étapes et le plan en cas d'échec.

## Avant de planifier : rends la tâche sûre sans surveillance

Un planificateur lance ton script sans que personne regarde. Vérifie d'abord ces points :

- Il fonctionne depuis n'importe quel dossier, car il construit ses chemins à partir de son propre emplacement.
- Il n'attend jamais de saisie au clavier.
- Il se termine avec un code différent de zéro quand il échoue.
- Il ne fait aucun dégât s'il tourne deux fois le même jour.
- Il lit les secrets depuis un endroit protégé, pas depuis la ligne de commande. Voir [comment stocker ses clés d'API en sécurité](@guide:api-key-safety).

Le script d'encadrement ci-dessous gère les parties qu'on a tendance à sauter. Il prend un verrou pour que deux copies ne se chevauchent pas. Il écrit un log avec rotation, pour que le fichier ne grossisse pas indéfiniment. Il enregistre le dernier succès et peut te dire quand cette trace est trop ancienne. Enregistre-le sous `job.py` et lance `python3 job.py`. Il n'utilise que la bibliothèque standard et n'a pas besoin de réseau.

```python
import logging
import os
import tempfile
import time
from logging.handlers import RotatingFileHandler
from pathlib import Path


def make_logger(folder):
    log = logging.getLogger(str(folder))
    log.setLevel(logging.INFO)
    handler = RotatingFileHandler(folder / "job.log", maxBytes=200_000, backupCount=3, encoding="utf-8")
    handler.setFormatter(logging.Formatter("%(asctime)s %(levelname)s %(message)s"))
    log.addHandler(handler)
    return log


def run_job(task, folder, stale_lock_after=3600):
    """Return 0 on success, 1 on failure, 2 if another copy is running."""
    folder = Path(folder)
    log = make_logger(folder)
    lock = folder / "job.lock"
    if lock.exists() and time.time() - lock.stat().st_mtime > stale_lock_after:
        log.warning("removing old lock")
        lock.unlink(missing_ok=True)
    try:
        os.close(os.open(lock, os.O_CREAT | os.O_EXCL | os.O_WRONLY))
    except FileExistsError:
        log.warning("skipped: another run holds the lock")
        return 2
    try:
        log.info("start")
        log.info("done: %s", task())
        (folder / "last_success").write_text(str(time.time()))
        return 0
    except Exception:
        log.exception("failed")
        return 1
    finally:
        lock.unlink(missing_ok=True)
        for handler in list(log.handlers):
            handler.close()
            log.removeHandler(handler)


def is_stale(folder, max_age_hours, now=None):
    mark = Path(folder) / "last_success"
    try:
        last = float(mark.read_text())
    except (OSError, ValueError):
        return True
    now = time.time() if now is None else now
    return now - last > max_age_hours * 3600


def broken_task():
    raise RuntimeError("source file is missing")


with tempfile.TemporaryDirectory() as demo:
    print("before first run, stale:", is_stale(demo, 26))
    print("good run exit:", run_job(lambda: "3 files checked", demo))
    print("after success, stale:", is_stale(demo, 26))
    print("two days later, stale:", is_stale(demo, 26, now=time.time() + 48 * 3600))
    print("bad run exit:", run_job(broken_task, demo))
    (Path(demo) / "job.lock").write_text("")
    code = run_job(lambda: "never called", demo)
    print("overlap exit:", code)
    assert code == 2
    assert "source file is missing" in (Path(demo) / "job.log").read_text(encoding="utf-8")
```

Il affiche :

```text
before first run, stale: True
good run exit: 0
after success, stale: False
two days later, stale: True
bad run exit: 1
overlap exit: 2
```

En usage réel, remplace le bloc de démonstration par ta propre tâche. Utilise un dossier fixe comme `Path(__file__).resolve().parent`, et termine par `raise SystemExit(run_job(my_task, folder))`. Une tâche quotidienne peut être contrôlée avec une limite de 26 heures, qui laisse un peu de marge. La [documentation de RotatingFileHandler](https://docs.python.org/3/library/logging.handlers.html) explique les deux réglages de taille.

## Configurer cron sous Linux

Ouvre ta table avec `crontab -e`. Chaque ligne comporte cinq champs de temps puis la commande : minute, heure, jour du mois, mois, jour de la semaine. Cette ligne s'exécute à 06:17 tous les jours :

```text
17 6 * * * /usr/bin/python3 /home/you/jobs/job.py >> /home/you/jobs/cron.log 2>&1
```

Le [manuel de crontab](https://man7.org/linux/man-pages/man5/crontab.5.html) liste des pièges à connaître. Un `%` non échappé dans la commande devient un saut de ligne, écris donc `\%`. La dernière ligne doit se terminer par un saut de ligne. Si tu restreins à la fois le jour du mois et le jour de la semaine, la tâche s'exécute quand l'un ou l'autre correspond. Cron fixe aussi `SHELL` à `/bin/sh`, et non au shell dans lequel tu tapes. Ne compte pas sur le `PATH` de ton terminal : utilise des chemins complets, trouvés avec `which python3`.

## Configurer launchd sur Mac

Le [guide archivé d'Apple sur les tâches planifiées](https://developer.apple.com/library/archive/documentation/MacOSX/Conceptual/BPSystemStartup/Chapters/ScheduledJobs.html) privilégie launchd et qualifie cron d'obsolète. Enregistre ceci sous `~/Library/LaunchAgents/local.daily-job.plist`, avec tes propres chemins :

```xml
<?xml version="1.0" encoding="UTF-8"?>
<plist version="1.0">
<dict>
  <key>Label</key><string>local.daily-job</string>
  <key>ProgramArguments</key>
  <array>
    <string>/usr/bin/python3</string>
    <string>/Users/you/jobs/job.py</string>
  </array>
  <key>StartCalendarInterval</key>
  <dict>
    <key>Hour</key><integer>6</integer>
    <key>Minute</key><integer>17</integer>
  </dict>
  <key>StandardErrorPath</key><string>/Users/you/jobs/launchd.err</string>
</dict>
</plist>
```

Charge-le avec `launchctl bootstrap gui/$(id -u) ~/Library/LaunchAgents/local.daily-job.plist`. Démarre-le immédiatement avec `launchctl kickstart gui/$(id -u)/local.daily-job`. Inspecte-le avec `launchctl print` et la même cible. `launchctl bootout` avec cette cible le supprime.

macOS peut empêcher une tâche d'arrière-plan de lire tes dossiers Bureau, Documents ou Téléchargements ; range donc le script et ses fichiers ailleurs, par exemple dans `~/jobs`.

D'après le manuel de `launchd.plist` sur macOS, une tâche calendaire manquée pendant la veille démarre au réveil du Mac. Une tâche `StartInterval` manque ce déclenchement. Aucune des deux ne s'exécute quand le Mac est éteint.

## Configurer Task Scheduler sous Windows

Depuis une invite de commandes, ceci crée une tâche quotidienne :

```text
schtasks /create /tn DailyJob /tr "C:\Python\python.exe C:\jobs\job.py" /sc daily /st 06:17
schtasks /run /tn DailyJob
schtasks /query /tn DailyJob /v
```

Remplace le chemin de Python par celui qu'affiche `where python`. Pour ton premier essai, garde des chemins sans espaces, ce qui évite les guillemets imbriqués. La référence `schtasks create` de Microsoft Learn précise que `schtasks` ne vérifie ni l'emplacement des fichiers ni les mots de passe : une tâche peut donc être créée et ne jamais fonctionner. Dans la sortie de `/v`, regarde **Logon Mode** (mode d'ouverture de session) : `Interactive only` (ce que fixe `/it`) signifie que la tâche ne s'exécute que lorsque cet utilisateur a une session ouverte. Sur un portable, ouvre aussi l'application Task Scheduler et vérifie l'onglet **Conditions** de la tâche (le réglage sur secteur) et l'onglet **Settings** (Paramètres : exécuter la tâche après un démarrage manqué), sinon une exécution sur batterie ou pendant la veille peut tout simplement ne pas avoir lieu.

## Utiliser GitHub Actions quand ton ordinateur est éteint

Place un fichier de workflow dans `.github/workflows/` :

```yaml
name: daily-job
on:
  schedule:
    - cron: "17 6 * * *"
  workflow_dispatch:
jobs:
  run:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v7
      - run: python3 job.py
```

La [documentation de l'événement schedule](https://docs.github.com/en/actions/reference/workflows-and-actions/events-that-trigger-workflows#schedule) indique que les heures sont en UTC sauf si tu définis un fuseau horaire, et que l'intervalle le plus court est de cinq minutes. Les exécutions planifiées utilisent uniquement la branche par défaut. Elles peuvent être retardées en cas de charge, surtout au début de chaque heure, et certaines peuvent être abandonnées. Dans un dépôt public, la planification est désactivée après 60 jours sans activité.

Côté coût, la [page de facturation de GitHub](https://docs.github.com/en/billing/concepts/product-billing/github-actions) dit que les exécuteurs hébergés standard sont gratuits pour les dépôts publics. Les dépôts privés de l'offre gratuite disposent d'un quota mensuel limité. Consulte la page avant d'y compter. N'espère pas retrouver à l'exécution suivante les fichiers écrits par la précédente, enregistre donc les résultats dans un endroit durable. Les dépôts sont une nouveauté pour toi ? Commence par les [bases de Git](@guide:git-for-ai-coding).

## Runbook : la tâche ne s'est pas exécutée

Suis cet ordre et arrête-toi à la première réponse.

1. **Lance-la à la main** avec la commande exacte qu'utilise le planificateur. Si elle échoue ici, c'est un problème de script.
2. **Regarde les logs.** Aucune nouvelle ligne signifie que le script n'a jamais démarré. Une ligne « skipped » signifie que le verrou était pris. Une ligne « failed » s'accompagne de l'erreur. Un « start » sans « done » ni « failed » signifie que la tâche tourne encore, est bloquée ou a été tuée.
3. **Vérifie la machine.** Était-elle allumée et éveillée à ce moment-là ?
4. **Vérifie la planification.** Confirme le fuseau horaire et les cinq champs.
5. **Vérifie l'environnement.** Compare chemins complets, dossier de travail, compte utilisateur et permissions.
6. **Déclenche-la maintenant** avec la commande d'exécution du planificateur, puis relis le log.

## Runbook : elle s'est exécutée, mais le résultat est faux

| Symptôme | Cause probable | Première action |
| --- | --- | --- |
| « command not found » | `PATH` court dans le planificateur | Utiliser des chemins complets |
| « file not found » | Dossier de travail différent | Construire les chemins depuis `__file__` |
| Toujours « skipped » | Verrou laissé par une exécution tuée | Vérifier que rien ne tourne, supprimer le verrou |
| Ne marche qu'à la main | Variables ou permissions manquantes | Consigner l'utilisateur et les noms des variables, jamais les valeurs |
| Les appels web échouent par rafales | Limite de débit | Ajouter des [réessais avec backoff](@guide:rate-limit-429) |
| Sortie en double | Deux planificateurs détiennent la même tâche | En supprimer un |

Après chaque correction, déclenche une exécution et lis le log. Écris une ligne sur ce qui a cassé et ce que tu as changé.

## Pour aller plus loin

Le fichier de heartbeat n'aide que si quelque chose le lit. Une seconde tâche planifiée, plus simple, peut appeler `is_stale` et te prévenir. Si les deux vivent sur un même ordinateur, les deux s'arrêtent quand il s'arrête. Pour tout ce qui est important, place le contrôle sur une autre machine ou un autre service.

Le verrou présenté ici est volontairement simple. Il considère comme abandonné un verrou de plus d'une heure : augmente cette limite si ta tâche peut durer davantage. Deux processus pourraient aussi se disputer la suppression d'un vieux verrou. Si un chevauchement risque d'abîmer des données, utilise plutôt une transaction de base de données ou un verrou du système d'exploitation.

Les changements d'heure peuvent faire qu'une heure locale survienne deux fois ou pas du tout. Planifier loin des heures de bascule, ou utiliser UTC, évite la question.

## À retenir

- Lance d'abord le script à la main avec la commande exacte du planificateur.
- Consigne le démarrage, le résultat et le dernier succès.
- Pars du principe que la machine peut être en veille, et décide si une exécution manquée compte.
- Relis tout script écrit par une IA avant de le laisser sans surveillance, avec cette [routine de relecture de code](@guide:review-ai-code).

## Questions fréquentes

### Une tâche cron s'exécute-t-elle si mon ordinateur est en veille ?

Le cron classique la saute et attend le prochain horaire prévu, d'après le guide d'Apple. Sur macOS, une tâche calendaire launchd s'exécute après le réveil. Aucune ne s'exécute quand la machine est éteinte.

### Sur Mac, vaut-il mieux cron ou launchd ?

Apple recommande launchd. Cron convient encore à une petite expérience personnelle, mais launchd gère mieux la veille pour les tâches calendaires.

### Puis-je planifier un script Python gratuitement sans serveur ?

Oui. Utilise le planificateur de ton propre ordinateur, ou un workflow GitHub Actions planifié dans les limites décrites plus haut.

### Comment savoir qu'une tâche planifiée s'est arrêtée sans bruit ?

Enregistre l'heure de chaque succès et vérifie son ancienneté depuis un autre endroit. Une boîte e-mail sans erreur ne prouve pas que la tâche a tourné.
