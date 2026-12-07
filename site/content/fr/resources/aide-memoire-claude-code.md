---
id: claude-code
title: Première session Claude Code : pas à pas commenté et aide-mémoire
description: Une première session Claude Code commentée, avec de vraies commandes et commandes slash, des habitudes sûres, un modèle de prompt pour les tâches de code et une checklist imprimable.
date: 2026-11-24
updated: 2026-12-02
verified: 2026-12-02
format: session-transcript
tags: claude code | commandes slash | cli | débutants | workflow de code
value: Une première session commentée ligne à ligne, avec chaque commande vérifiée dans la documentation officielle de Claude Code, plus un modèle de prompt et des habitudes de sécurité.
image: /img/resources/claude-code-cheat-sheet.svg
image_alt: Session de terminal commentée montrant claude, une question de vue d'ensemble, un plan, la relecture d'un diff et un commit
---

Ta première session Claude Code peut se faire en dix minutes environ, et l'essentiel de la valeur vient de cinq gestes : démarrer dans un dépôt Git propre, poser une question en lecture seule, planifier avant de modifier, faire un petit changement et lire le diff. Cette page parcourt une session d'exemple ligne par ligne, puis rassemble les commandes et les habitudes dans un aide-mémoire. Les commandes et les fonctions changent, donc chaque commande ici a été vérifiée dans la documentation officielle le 2026-12-02.

![Première session commentée : claude, question de vue d'ensemble, /init, plan, petit changement, /diff, commit|Une session en six gestes, chacun expliqué plus bas.](/img/resources/claude-code-cheat-sheet.svg)

## Avant la session

Il te faut un terminal, un projet, et un abonnement Claude, un compte Console ou un fournisseur cloud pris en charge. Le guide de démarrage rapide de la documentation liste les commandes d'installation pour chaque système. Sur macOS, Linux et WSL, l'installateur natif est :

```bash
curl -fsSL https://claude.ai/install.sh | bash
claude --version
```

Si `claude --version` affiche un numéro de version suivi de `(Claude Code)`, l'installation a réussi. Si ton shell répond que la commande est introuvable, le dossier d'installation n'est pas dans ton PATH ; la documentation propose une solution. Préfère toujours les instructions officielles actuelles à toute copie, y compris celle-ci.

Assure-toi ensuite que le projet est un dépôt Git avec un commit propre. C'est ton bouton d'annulation.

```bash
cd ~/projects/shop-api
git status
```

## La session commentée

Voici une session **illustrative**. Les réponses sont des paraphrases condensées, pas un enregistrement réel, et ta sortie sera différente. Les commandes, en revanche, sont réelles. Les lignes qui commencent par `>` sont ce que tu tapes dans Claude Code. Les lignes qui commencent par `#` sont nos notes.

```text
$ claude
# Starts interactive mode from the project folder. On first use
# it asks you to log in through the browser.

> what does this project do?
> where is the main entry point?
# Read-only questions first. Claude reads files as needed; you
# do not paste context. You learn whether it understood the repo
# before it can break anything.

> /init
# Creates a starting CLAUDE.md for the project. Open it and
# edit it: keep what is true and short, delete the rest.

> /plan fix the discount bug in checkout
# Enters plan mode with a task. Claude proposes steps and does
# not edit files yet. Read the plan. Say "step 2 is too broad,
# change only discount.py" before approving.

> Goal: apply_discount() should never return a negative total.
> Symptom: order of 20 with a 25 coupon returns -5.
> Files: shop/discount.py, tests/test_discount.py
> Boundaries: do not touch the payment module.
> Verify: run pytest tests/test_discount.py
# The prompt pattern from the cheat sheet below. Claude changes
# the code and runs the verification you named.

> /diff
# Shows the working-tree changes, including what Claude edited.
# Read them like a pull request from a new teammate.

> commit this with a short message
# Git in plain language. You can also run git yourself.

> /clear
# Starts a new conversation with empty context for the next,
# unrelated task. Bring the old one back with /resume.
```

Ce que t'apporte chaque geste :

1. **`claude`**. Démarre une session dans le dossier courant. Variantes de la documentation : `claude "task"` démarre avec un prompt, `claude -p "query"` s'exécute une fois puis se termine, `claude -c` poursuit la dernière conversation de ce répertoire, `claude -r` reprend une conversation précédente.
2. **Questions en lecture seule.** Les premiers exemples de la documentation sont « what does this project do? » et « explain the folder structure ». Si la réponse est fausse, le vrai problème est ton CLAUDE.md ou la structure de tes dossiers.
3. **`/init`.** Selon la référence des commandes, elle initialise le projet avec un guide CLAUDE.md. Le CLAUDE.md contient des consignes que tu écris pour Claude ; il est chargé à chaque session. Garde-le court et exact.
4. **`/plan`.** Entre en mode plan depuis le prompt, avec une description facultative. Utilise-le pour les travaux importants ou risqués.
5. **Le modèle de prompt.** Cinq lignes étiquetées suppriment l'essentiel des devinettes.
6. **`/diff` et les tests.** Que Claude dise « terminé » n'est pas une preuve. La page des bonnes pratiques de la documentation le dit sans détour : donne à Claude une vérification à lancer. Tes tests sont cette vérification.

## Le modèle de prompt

```text
Goal: [what should work]
Symptom or context: [what happens now]
Files: [relevant paths]
Boundaries: [what not to touch]
Verify: [which tests or commands to run]
```

Pour les gros travaux, ajoute : « Propose un plan d'abord. Ne modifie rien pour l'instant. » Le conseil de la documentation va dans le même sens : sois précis. « Corrige le bug de connexion où les utilisateurs voient un écran blanc après avoir saisi de mauvais identifiants » vaut mieux que « corrige le bug ».

## Aide-mémoire des commandes

| Commande | Ce qu'elle fait (selon la référence des commandes) |
| --- | --- |
| `/help` | Affiche les commandes disponibles |
| `/init` | Initialise le projet avec un guide CLAUDE.md |
| `/plan [description]` | Entre en mode plan, éventuellement avec une tâche |
| `/diff` | Passe en revue les changements de l'arbre de travail, y compris les modifications de Claude |
| `/context` | Affiche l'utilisation actuelle du contexte sous forme de grille colorée |
| `/compact [instructions]` | Résume la conversation pour libérer du contexte |
| `/clear` | Démarre une nouvelle conversation avec un contexte vide |
| `/resume [session]` | Reprend une conversation par identifiant ou par nom, ou ouvre le sélecteur |
| `/rewind` | Remonte la conversation et/ou le code à un point antérieur |
| `/model [model]` | Change de modèle et l'enregistre par défaut pour les nouvelles sessions |
| `/memory` | Modifie les fichiers CLAUDE.md et les réglages de la mémoire automatique |
| `/permissions` | Gère les règles d'autorisation, de demande et de refus pour les outils |

Tape `/` pour voir tout ce qui est disponible chez toi ; la liste dépend de ta version, de tes plugins et de tes skills. Raccourcis du guide de démarrage rapide : Tab complète, la flèche haut rappelle l'historique, `Shift+Tab` fait défiler les modes d'autorisation.

## Habitudes de sécurité

- **Commite d'abord, crée une branche pour les expériences.** Ainsi, toute mauvaise modification est à un `git restore` près. `/rewind` peut aussi annuler les points de contrôle de la conversation et du code.
- **Connais ton mode d'autorisation.** La page des bonnes pratiques indique que les nouvelles sessions de terminal démarrent en mode auto, où un classifieur approuve les actions courantes et bloque les actions risquées ; ton organisation peut le changer. Appuie sur `Shift+Tab` pour voir ou changer le mode. Mets tes règles « jamais » dans des règles de refus, pas dans l'espoir : utilise `/permissions`.
- **Lis les commandes avant d'approuver**, surtout les suppressions, `sudo` et les installations, quand on te le demande.
- **Aucun secret dans les fichiers que Claude peut lire.** Utilise des variables d'environnement et garde les vraies clés hors du dépôt.
- **Méfie-toi du texte non fiable.** Les tickets, les pages web et les journaux collés peuvent contenir des consignes destinées à l'IA. Traite-les comme des données.
- **Lance les tests et lis `git diff` avant de commiter.**

## Erreurs courantes

- Démarrer dans un dépôt non propre, puis ne pas savoir quels changements viennent de Claude.
- Modifier un énorme CLAUDE.md que personne ne tient à jour.
- Demander « corrige tout » au lieu d'un seul petit changement.
- Ne jamais vider le contexte entre des tâches sans rapport, si bien que d'anciens détails fuient dans les nouvelles réponses.

## Pour aller plus loin

**Le contexte est le budget.** Chaque session commence avec une fenêtre de contexte neuve. Utilise `/context` pour voir l'utilisation, `/compact` pour résumer un long travail (tu peux passer des consignes de focalisation) et `/clear` entre des tâches sans rapport. La documentation précise que les conversations sont aussi compactées automatiquement avant que la fenêtre se remplisse ; la compaction manuelle sert donc à piloter ce qui est conservé.

**CLAUDE.md et mémoire automatique.** Le CLAUDE.md est à toi : normes de code, workflows, architecture. La mémoire automatique, ce sont des notes que Claude écrit lui-même à partir de tes corrections. Vois la documentation sur la mémoire pour les portées et les limites de chargement, et notre [guide de configuration de CLAUDE.md](@guide:claude-md-project-setup).

**Les règles qui ne peuvent pas avoir d'exceptions** relèvent des règles de refus, du sandboxing ou des hooks, pas des prompts. Le jugement d'un modèle peut être faux ; la documentation le dit du mode auto lui-même.

**Quand ce conseil ne s'applique pas :** Cette page couvre la CLI en terminal. Les versions pour ordinateur, web et IDE diffèrent par leur mise en page. De plus, les offres, la disponibilité et les valeurs par défaut varient selon le compte et l'organisation.

## Questions fréquentes

### Dois-je connaître Git avant de commencer ?

Assez pour commiter et regarder un diff. Commite avant de commencer pour pouvoir annuler, et demande à Claude d'expliquer toute commande Git que tu ne comprends pas.

### Quelle est la différence entre `/clear` et `/compact` ?

`/clear` démarre une nouvelle conversation avec un contexte vide. `/compact` garde la même conversation mais la résume pour libérer de la place. Utilise `/clear` entre des tâches sans rapport, `/compact` au sein d'une seule longue tâche.

### Comment retrouver une conversation que j'ai vidée ?

Utilise `/resume`, ou démarre avec `claude -r`. `claude -c` poursuit la conversation la plus récente du répertoire courant.

### Est-il sûr de le laisser lancer des commandes ?

Cela dépend du mode d'autorisation et de tes règles de refus. Lis ce qu'on te demande d'approuver, garde les secrets hors de portée, et relis le diff et les tests avant de commiter.

### Pourquoi ma liste de commandes diffère-t-elle de cette page ?

Les commandes varient selon la version, la plateforme, l'offre, les plugins et les skills. Tape `/help` ou `/` dans ta session pour la vraie liste.

## Sources

Dernière vérification : 2026-12-02.

- [Documentation de Claude Code : Quickstart](https://code.claude.com/docs/en/quickstart)
- [Documentation de Claude Code : Commands reference](https://code.claude.com/docs/en/commands.md)
- [Documentation de Claude Code : Best practices](https://code.claude.com/docs/en/best-practices.md)
- [Documentation de Claude Code : How Claude remembers your project (CLAUDE.md)](https://code.claude.com/docs/en/memory)

## Voir aussi

- [Guide de Claude Code](@guide:claude-code)
- [Configurer CLAUDE.md pour un projet](@guide:claude-md-project-setup)
- [La fenêtre de contexte expliquée](@guide:context)
- [Choisir un modèle d'IA](@guide:choosing-an-ai-model)
- [MCP expliqué](@guide:mcp)

## Checklist à imprimer {#print}

### Première session

- [ ] Le projet est dans un dépôt Git et commité.
- [ ] J'ai installé Claude Code avec les instructions officielles en vigueur.
- [ ] Je l'ai lancé depuis le dossier du projet avec `claude`.
- [ ] J'ai d'abord demandé une vue d'ensemble du projet en lecture seule.
- [ ] J'ai lancé `/init` et corrigé le CLAUDE.md généré.
- [ ] J'ai fait un petit changement et relu le diff.

### Commandes (tape `/help` pour la liste actuelle)

| Commande | Usage |
| --- | --- |
| `/help` | Lister les commandes |
| `/init` | Créer un CLAUDE.md de départ |
| `/clear` | Repartir de zéro pour une nouvelle tâche |
| `/compact` | Résumer une longue session |
| `/model` | Choisir un modèle |

### Modèle de prompt pour le code

```text
Goal: [what should work]
Symptom or context: [what happens now]
Files: [relevant paths]
Boundaries: [what not to touch]
Verify: [which tests or commands to run]
```

Pour les gros travaux, ajoute : « Propose un plan d'abord. Ne modifie rien pour l'instant. »

### Sécurité

- [ ] Je commite avant les gros changements ; j'utilise une branche pour les expériences.
- [ ] Je lis chaque commande avant d'approuver, surtout les suppressions, sudo et les installations.
- [ ] Aucun secret dans les fichiers que l'outil peut lire ; j'utilise des variables d'environnement.
- [ ] Je lance les tests et je lis `git diff` avant de commiter.
- [ ] Je me méfie du texte non fiable venant de tickets et de pages web.

### Garder un contexte léger

- [ ] `/clear` entre des tâches sans rapport.
- [ ] `/compact` quand une longue tâche a un historique volumineux.
- [ ] Garder le CLAUDE.md court et exact.

Les commandes et les fonctions changent. La documentation officielle fait foi.
