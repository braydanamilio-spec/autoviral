---
id: claude-code
title: Claude Code : mini-projet pour ta première session
seo_title: Claude Code : guide pour débuter, de l'install au 1er test
description: Claude Code, c'est quoi ? Installation, commandes essentielles, bons réflexes et précautions pour le laisser modifier tes fichiers sans stress.
date: 2026-11-24
order: 7
resource: claude-code
related: agents, context, prompts
value: Une procédure d'installation vérifiée, un modèle de CLAUDE.md et des règles d'autorisation et de refus avec leur ordre de priorité.
verified: 2026-12-06
updated: 2026-12-10
sources: Claude Code quickstart|https://code.claude.com/docs/en/quickstart;;How Claude remembers your project (CLAUDE.md)|https://code.claude.com/docs/en/memory;;Configure permissions|https://code.claude.com/docs/en/permissions;;Claude Code commands reference|https://code.claude.com/docs/en/commands
format: mini-project
opening: generic-you-situation
---

Tu as un terminal ouvert et un dossier de code que tu ne maîtrises qu'à moitié. On t'a dit qu'un assistant de programmation peut lire le projet, modifier des fichiers et lancer les tests à ta place, et tu voudrais essayer sans mettre ton travail en danger. Ce mini-projet est fait pour ce moment-là. En une quarantaine de minutes, tu vas installer Claude Code, le laisser expliquer un projet, ajouter une petite modification testée, puis relire le résultat toi-même. Les fonctionnalités et les commandes évoluent vite : la documentation officielle reste la référence, cette page est une carte du territoire.

**Ce que tu vas construire :** une petite modification testée dans un dépôt Git jetable, un CLAUDE.md court et deux règles de permission.

**Durée :** 30 à 60 minutes. **Il te faut :** un terminal (macOS, Linux, ou Windows avec une configuration prise en charge), Git, et un compte qui inclut Claude Code. D'après le [guide de démarrage](https://code.claude.com/docs/en/quickstart), il s'agit d'un abonnement Claude (Pro, Max, Ultra, Team ou Enterprise), d'un compte Claude Console ou d'un fournisseur cloud pris en charge. Les offres et les limites changent : vérifie la page actuelle.

## Le chantier, jalon par jalon

### Jalon 0 : préparer un bac à sable (5 min)

Choisis un petit projet que tu peux te permettre de casser : une copie d'un projet perso, ou un dossier neuf avec une fonction et un test. Place-le sous Git et fais un commit, pour que chaque changement soit facile à relire et à annuler.

```
git status          # doit afficher : nothing to commit, working tree clean
git switch -c essai-claude
```

**Résultat attendu :** un arbre de travail propre sur une nouvelle branche. Si `git status` montre des modifications, fais un commit ou un `git stash` d'abord.

### Jalon 1 : installer et lancer (10 min)

Au 2026-12-06, le [guide de démarrage](https://code.claude.com/docs/en/quickstart) recommande l'installateur natif pour macOS, Linux et WSL (`curl -fsSL https://claude.ai/install.sh | bash`), avec aussi Homebrew, WinGet et des variantes Windows. Les commandes bougent : confirme-les sur cette page avant de copier. Attention, `curl | bash` exécute un script distant : lis-le d'abord si ta politique de sécurité l'exige.

```
claude --version
cd chemin/vers/ton-projet
claude
```

**Résultat attendu :** un numéro de version s'affiche, le premier lancement te guide pour te connecter, puis tu arrives sur une invite de commandes où tu tapes tes demandes en langage courant.

### Jalon 2 : visite en lecture seule (5 min)

Demande : « Fais-moi une vue d'ensemble de ce projet : ce qu'il fait, comment il est organisé et comment le lancer. » Tu vérifies ainsi que l'outil comprend ta base de code, et tu vois comment il lit les fichiers. Rien ne doit changer sur le disque.

**Résultat attendu :** un résumé en langage clair. Confirme avec `git status` que l'arbre est toujours propre.

### Jalon 3 : créer le CLAUDE.md (5 min)

Lance `/init`. La commande analyse le projet et écrit un fichier **CLAUDE.md** : commandes de build et de test, conventions, dossiers importants. Ouvre-le et supprime tout ce qui est faux ou flou. La [documentation sur la mémoire](https://code.claude.com/docs/en/memory) précise qu'il est traité comme du contexte, pas comme une règle imposée, et conseille de rester sous environ 200 lignes par fichier. Une forme de départ (les crochets sont à remplacer) :

```markdown
# Notes du projet
## Commandes
- Tests : [ta commande de test]
- Lint : [ta commande de lint]
## Règles
- Ne jamais modifier [dossier généré]/
- Demander avant d'ajouter une dépendance
```

**Résultat attendu :** un CLAUDE.md court à la racine, avec une commande qui lance vraiment tes tests.

### Jalon 4 : une petite modification, avec un plan (10 min)

Choisis quelque chose de peu risqué : « Ajoute un test unitaire pour la fonction qui analyse les dates ». Commence par demander un plan : « Propose un plan avec les fichiers que tu modifierais. Ne modifie encore rien. » Ton terminal propose peut-être un mode plan, où Claude propose et attend ta validation ; d'après le guide de démarrage, `Shift+Tab` fait défiler les modes de permission. Puis valide.

Un bon prompt tient en quatre éléments : l'objectif et le symptôme (« La connexion échoue avec une erreur 500 quand l'adresse e-mail contient un signe plus »), la façon de vérifier (« Lance les tests de `tests/auth` »), les limites (« Ne touche qu'aux fichiers de `src/billing` ») et les noms de fichiers utiles. Le détail est dans notre [guide pour mieux écrire ses prompts](@guide:prompts).

À chaque demande d'autorisation, lis ce qu'on te demande. Tu peux accepter une fois, accepter pour la session, ou refuser en disant ce que tu veux à la place. Méfie-toi surtout des commandes qui suppriment des fichiers, installent des paquets, changent des réglages système ou touchent au réseau.

**Résultat attendu :** un plan que tu as compris, puis un petit diff qui ne touche que les fichiers prévus.

### Jalon 5 : vérifier toi-même (5 min)

```
git diff
[ta commande de test]
```

Lis le diff. Lance les tests toi-même au lieu de croire « les tests passent ». Demande des explications sur tout ce que tu ne comprends pas. Si c'est faux, dis précisément ce qui ne va pas.

**Résultat attendu :** les tests passent dans ton propre terminal et tu sais expliquer chaque ligne modifiée. Fais alors un `git commit` sur ta branche d'essai.

### Jalon 6 : verrouiller deux règles (5 min)

La [documentation des permissions](https://code.claude.com/docs/en/permissions) décrit des règles allow (autoriser), ask (demander) et deny (refuser), évaluées dans l'ordre deny, ask, allow : un refus l'emporte toujours. Voici un exemple calqué sur la syntaxe de la doc (l'emplacement du fichier et les clés peuvent changer, vérifie la doc) :

```json
{
  "permissions": {
    "allow": ["Bash(npm run *)", "Bash(git commit *)"],
    "deny": ["Bash(git push *)", "Read(./.env)"]
  }
}
```

Mets l'`*` après la sous-commande : la doc prévient que `Bash(git * main)` correspond aussi à des options git que tu n'avais pas prévues.

**Résultat attendu :** les commandes de routine ne demandent plus rien, tandis que le push et la lecture de `.env` restent bloqués.

## Un exercice au résultat vérifiable : repérer un correctif qui ne passe que les exemples

Pas encore de projet pour essayer ? Prenez celui-ci. Une fonction qui répartit un montant (un nombre entier) entre plusieurs personnes perd le reste : 100 divisé par 3 donne trois parts de 33. Enregistrez `split_v1` dans un fichier, faites un commit, puis demandez à Claude Code :

```
split_v1 doit renvoyer une part par personne, la somme des parts doit être égale au montant d'origine et elles ne peuvent différer que de 1 au maximum.
Écris des tests pour de nombreux montants et de nombreuses tailles de groupe, pas un par exemple. Ne modifie que ce fichier.
```

Nous avons exécuté le code ci-dessous. Les trois versions sont écrites à la main, **ce n'est pas une sortie de Claude** : l'originale, un « correctif » qui ne rafistole que l'exemple et une version correcte.

```python
def split_v1(total, people):            # originale, boguée
    return [round(total / people)] * people

def split_v2(total, people):            # faux correctif qui ne passe que l'exemple
    if (total, people) == (100, 3):
        return [34, 33, 33]
    return [round(total / people)] * people

def split_v3(total, people):            # correctif juste
    share, rest = divmod(total, people)
    return [share + 1] * rest + [share] * (people - rest)

def correct(fn, total, people):
    out = fn(total, people)
    return len(out) == people and sum(out) == total and max(out) - min(out) <= 1

for name, fn in [("v1", split_v1), ("v2", split_v2), ("v3", split_v3)]:
    examples = correct(fn, 100, 4) and correct(fn, 100, 3)
    bad = sum(not correct(fn, t, n) for t in range(501) for n in range(1, 13))
    print(name, "| 2 exemples:", "réussi" if examples else "échec", "| cas faux:", bad, "/", 501 * 12)
```

```
v1 | 2 exemples: échec | cas faux: 4452 / 6012
v2 | 2 exemples: réussi | cas faux: 4451 / 6012
v3 | 2 exemples: réussi | cas faux: 0 / 6012
```

La leçon est dans la ligne `v2` : elle réussit les deux exemples et reste fausse sur un très grand nombre d'entrées. Si vous ne donnez que des exemples avant de demander si les tests passent, vous ne pouvez pas distinguer `v2` de `v3`. Énoncez les **propriétés** (le total est inchangé, les parts diffèrent de 1 au maximum), collez la fonction écrite par Claude à la place de `split_v3` et exécutez-la vous-même.

## Ça n'a pas marché : dépannage rapide

- **`claude` est introuvable après l'installation.** Ouvre un nouveau terminal pour que le chemin soit rechargé, puis revérifie `claude --version` et compare avec le guide de démarrage.
- **Il modifie plus de fichiers que prévu.** Refuse, répète la limite (« ne touche qu'à `src/billing` ») et demande un plan d'abord.
- **Il affirme que les tests passent, mais ils échouent chez toi.** Crois ton terminal. Colle l'erreur et demande une correction.
- **Les réponses dérivent dans une longue session.** `/clear` pour une nouvelle tâche, `/compact` pour résumer une tâche longue, selon les réflexes de la [fenêtre de contexte](@guide:context).
- **Les demandes ne s'arrêtent jamais.** Résiste à une règle trop large comme `Bash(git *)` : elle autorise toutes les sous-commandes git.

## Pour aller plus loin : mémoire, coût et limites

Claude Code travaille dans une fenêtre de contexte que les longues sessions remplissent de contenu de fichiers et de sorties de commandes, et l'usage est compté en [tokens](@guide:tokens) sur ton abonnement ou ta facture d'API. Garde un CLAUDE.md concis, car il est chargé souvent ; les systèmes derrière ces outils s'appuient sur le [prompt caching](@guide:caching) pour que le contexte répété reste abordable. Selon la doc, chaque session démarre avec une fenêtre neuve : les règles durables vont donc dans CLAUDE.md, pas dans le chat. Claude Code est un [agent IA](@guide:agents) spécialisé dans le logiciel ; pour brancher des outils externes, passe par le [guide MCP](@guide:mcp).

**Habitudes de sécurité :** ne laisse pas de secrets dans des fichiers que l'outil peut lire, utilise des variables d'environnement et des listes d'exclusion. Méfie-toi du contenu non fiable (tickets, pages web) : il peut contenir du texte qui cherche à détourner l'outil. Teste les expériences risquées sur une branche.

**Quand ce conseil ne s'applique pas :** si tu n'utilises pas de terminal, Claude Code existe aussi en application de bureau, sur le web et dans les IDE, où les étapes diffèrent. Si ton équipe impose des réglages gérés, les règles de ton administrateur peuvent écraser les tiennes. Dans tous les cas, traite sa production comme le travail d'un collègue junior très rapide : utile, souvent juste, toujours à relire.

Télécharge [l'aide-mémoire gratuit](@res:claude-code) ci-dessous pour garder l'essentiel à côté de ton terminal.

## À retenir

- Travaille sur une branche Git, commence en lecture seule, lance `/init`, puis fais une seule petite modification.
- Demande un plan avant les modifications et lis chaque demande d'autorisation.
- Vérifie avec ton propre `git diff` et ta propre exécution des tests.
- Le refus l'emporte : évite les règles allow trop larges juste pour ne plus voir de demandes.
- Garde des sessions ciblées : `/clear` entre deux tâches, `/compact` pour les longues.

## Sources

Dernière vérification : 2026-12-06.

- [Claude Code, guide de démarrage](https://code.claude.com/docs/en/quickstart)
- [Comment Claude retient ton projet (CLAUDE.md)](https://code.claude.com/docs/en/memory)
- [Configurer les permissions](https://code.claude.com/docs/en/permissions)
- [Référence des commandes de Claude Code](https://code.claude.com/docs/en/commands)

## Questions fréquentes

### Faut-il savoir programmer pour utiliser Claude Code ?

Une base aide beaucoup, car c'est à toi de juger si les modifications sont correctes et sûres. Un débutant peut s'en servir pour apprendre en demandant des explications, mais il doit garder des changements petits et relus.

### Claude Code est-il gratuit ?

L'accès dépend des offres et des tarifs d'API d'Anthropic, qui changent. Consulte le site officiel pour savoir ce qui est inclus et connaître les limites d'usage.

### Claude Code peut-il casser mon projet ?

Il peut se tromper, comme n'importe quel outil. Le contrôle de version, les demandes d'autorisation et les tests sont ta protection. Fais un commit avant les gros changements pour pouvoir revenir en arrière.

### Qu'est-ce que le fichier CLAUDE.md ?

Un simple fichier texte dans ton projet qui contient des consignes et des notes pour Claude Code, par exemple comment lancer les tests et quelles conventions suivre. Tu peux le modifier comme n'importe quel document.

### En quoi est-ce différent d'un chatbot qui écrit du code ?

Un chatbot te donne du texte à copier. Claude Code agit à l'intérieur de ton projet : il lit les fichiers, fait des modifications, lance des commandes et vérifie les résultats en boucle, en demandant ton autorisation en cours de route.
