# Claude Code pour débutants : guide de la première session

> Claude Code, c'est quoi ? Installation, commandes essentielles, bons réflexes et précautions pour le laisser modifier tes fichiers sans stress.

Claude Code est l'assistant de programmation d'Anthropic. Ce guide utilise la version terminal (elle existe aussi en application de bureau, sur le web et dans les IDE). Contrairement à une fenêtre de chat où tu copies-colles du code dans les deux sens, il peut **lire ton projet, modifier des fichiers, lancer des commandes et des tests**, puis t'expliquer ce qu'il a fait, en te demandant ton accord pour les actions importantes. Ce guide t'accompagne pour une première session calme et productive. Les fonctionnalités et les commandes évoluent vite : considère la documentation officielle comme la référence, et cet article comme une carte du territoire.

## Claude Code, c'est quoi (et ce que ça n'est pas)

Claude Code est un [agent IA](https://aistepguide.com/fr/guides/agents-ia-expliques/) spécialisé dans le travail sur du logiciel. Tu décris un objectif en langage naturel, puis il décide quels fichiers ouvrir, quoi modifier et quelles commandes exécuter, en boucle, jusqu'à estimer que la tâche est terminée.

Il est efficace pour :

- t'expliquer une base de code que tu ne connais pas ;
- corriger un bug quand tu décris le symptôme ;
- ajouter une petite fonctionnalité ou écrire des tests ;
- faire des refactorisations répétitives sur de nombreux fichiers ;
- rédiger des messages de commit et de la documentation.

En revanche, il ne **garantit pas** un code correct. Traite sa production comme le travail d'un collègue junior très rapide : utile, souvent juste, et toujours à relire.

## Avant de commencer

Il te faut :

1. **Un ordinateur avec un terminal** (macOS, Linux, ou Windows avec une configuration prise en charge).
2. **Un dossier de projet**, idéalement versionné avec Git, pour que chaque changement soit facile à relire et à annuler.
3. **Un compte qui inclut Claude Code** : d'après le [guide de démarrage](https://code.claude.com/docs/en/quickstart), un abonnement Claude (Pro, Max, Ultra, Team ou Enterprise), un compte Claude Console, ou un fournisseur cloud pris en charge. Les offres et les limites changent : vérifie la documentation actuelle.

Git est le meilleur filet de sécurité qui soit. Fais un commit avant de commencer, et tu pourras toujours comparer ou revenir en arrière.

## Installer et lancer Claude Code

La méthode d'installation est décrite sur les pages officielles d'Anthropic et a évolué au fil du temps (installateur natif, paquet npm, etc.). Au 2026-12-02, le [guide de démarrage](https://code.claude.com/docs/en/quickstart) recommande l'installateur natif. Les commandes bougent : confirme-les là-bas avant de copier quoi que ce soit. Une fois installé, vérifie avec `claude --version`, puis lance :

```
cd chemin/vers/ton-projet
claude
```

Le premier lancement te guide pour te connecter. Ensuite, tu arrives sur une invite où tu tapes tes demandes en langage courant.

## Ta première session, pas à pas

### 1. Demande-lui d'expliquer le projet

Commence en lecture seule. Essaie par exemple : « Fais-moi une vue d'ensemble de ce projet : ce qu'il fait, comment il est organisé et comment le lancer. » Tu vois ainsi comment Claude Code lit les fichiers, et tu vérifies s'il comprend vraiment ta base de code.

### 2. Lance `/init`

La commande `/init` analyse le projet et crée un fichier nommé **CLAUDE.md**. Ce fichier contient les consignes permanentes du projet : comment compiler et tester, conventions de code, dossiers importants, règles comme « ne jamais modifier les fichiers générés ». Claude Code le lit au début des sessions, il sert donc de mémoire durable. Relis-le et corrige-le. Des notes courtes et exactes valent mieux que de longues notes approximatives.

### 3. Fais une seule petite modification

Demande quelque chose de peu risqué : « Ajoute un test unitaire pour la fonction qui analyse les dates » ou « Renomme cette variable dans tout le projet ». Observe ce qu'il propose avant d'accepter.

### 4. Lis les demandes d'autorisation

Claude Code demande ton accord avant de modifier des fichiers ou d'exécuter des commandes, sauf si tu les as déjà autorisées. Lis chaque demande. Tu peux accepter une fois, accepter pour toute la session, ou refuser en expliquant ce que tu veux à la place. Sois particulièrement prudent avec les commandes qui suppriment des fichiers, installent des paquets, changent des réglages système ou accèdent au réseau.

### 5. Vérifie le résultat toi-même

Lance les tests. Lis le diff avec `git diff`. Demande à Claude d'expliquer tout ce que tu ne comprends pas. Si la modification est mauvaise, dis précisément ce qui ne va pas.

## Les commandes à connaître en premier

Les commandes se tapent avec une barre oblique au début. La liste exacte change selon les versions : tape `/help` pour voir ce que propose la tienne. Voici les plus utiles :

| Commande | À quoi elle sert |
| --- | --- |
| `/help` | Affiche les commandes disponibles |
| `/init` | Crée un CLAUDE.md de départ pour le projet |
| `/clear` | Vide la conversation pour repartir propre sur une nouvelle tâche |
| `/compact` | Résume la conversation pour libérer de la place |
| `/model` | Choisit le modèle à utiliser |

Ton terminal peut aussi te permettre de passer en **mode plan** : Claude propose un plan et attend ta validation avant de toucher à quoi que ce soit. C'est excellent pour les tâches plus importantes. Consulte la documentation pour connaître le raccourci clavier et le comportement actuels.

## Des prompts qui fonctionnent bien

Tout ce que dit notre [guide pour mieux écrire ses prompts](https://aistepguide.com/fr/guides/mieux-ecrire-ses-prompts/) s'applique ici. Pour le code, ajoute :

- **L'objectif et le symptôme** : « La connexion échoue avec une erreur 500 quand l'adresse e-mail contient un signe plus. »
- **La façon de vérifier** : « Lance les tests de `tests/auth` après la modification. »
- **Les limites** : « Ne change pas l'API publique » ou « Ne touche qu'aux fichiers de `src/billing`. »
- **Les fichiers de référence** : cite les noms de fichiers pertinents pour qu'il n'ait pas à chercher à l'aveugle.

Pour une grosse tâche, demande d'abord un plan : « Propose un plan avec les fichiers que tu modifierais. Ne modifie encore rien. »

## Gérer le contexte et le coût

Claude Code travaille dans une [fenêtre de contexte](https://aistepguide.com/fr/guides/fenetre-de-contexte-expliquee/), et les longues sessions la remplissent avec le contenu des fichiers, les sorties de commandes et les messages précédents. L'usage est aussi compté en [tokens](https://aistepguide.com/fr/guides/quest-ce-quun-token-ia/) (jetons) sur ton forfait ou ta facture d'API. Quelques habitudes qui aident :

- Utilise `/clear` quand tu passes à une tâche sans rapport.
- Utilise `/compact` quand une longue tâche se poursuit mais que l'historique devient volumineux.
- Garde un CLAUDE.md concis, car il est chargé souvent. Les systèmes derrière ces outils s'appuient sur le [prompt caching](https://aistepguide.com/fr/guides/prompt-caching-explique/) pour garder un coût raisonnable quand le même contexte revient : des notes de projet stables aident donc.
- Demande un travail ciblé sur des fichiers précis plutôt que « améliore tout ».

## Checklist de sécurité

- Travaille dans un dépôt Git et fais un commit avant les gros changements.
- Ne stocke pas de secrets, comme des clés d'API, dans des fichiers que l'outil peut lire, sauf si tu l'assumes. Utilise des variables d'environnement et un gestionnaire de secrets, et ajoute les fichiers sensibles à ta liste d'exclusion.
- Lis les commandes avant de les approuver, surtout celles qui contiennent `rm`, `sudo`, `curl | sh` ou des installations de paquets.
- Teste les expériences risquées dans une branche séparée ou une copie jetable du projet.
- Sois prudent quand l'outil lit du contenu non fiable, comme des tickets ou des pages web : ils peuvent contenir du texte qui cherche à le détourner.
- Relis chaque diff avant de faire un commit ou de déployer.

## Erreurs fréquentes des débutants

1. **Demander trop de choses d'un coup.** Découpe le travail en petites étapes testables.
2. **Ignorer CLAUDE.md.** Sans notes, tu répètes les mêmes consignes à chaque session.
3. **Tout approuver sans lire.** Les demandes d'autorisation sont ton point de contrôle.
4. **Ne pas lancer les tests.** L'assistant peut affirmer que ça marche. Vérifie.
5. **Ne jamais repartir de zéro.** Les sessions longues et embrouillées dérivent. Vide le contexte et reformule l'objectif.

## Pour aller plus loin : mémoire, permissions et limites

Ce guide couvre la première session. Pour brancher des outils externes, passe par le [guide MCP](https://aistepguide.com/fr/guides/quest-ce-que-mcp/).

**CLAUDE.md, c'est du contexte, pas une règle imposée.** La [documentation sur la mémoire](https://code.claude.com/docs/en/memory) le dit clairement : le fichier est traité comme du contexte, et pour bloquer une action quoi que le modèle décide, il faut un hook ou une règle de permission. Elle conseille aussi de garder chaque fichier sous environ 200 lignes. Un modèle de départ (les crochets sont à remplacer) :

```markdown
# Notes du projet
## Commandes
- Tests : [ta commande de test]
- Lint : [ta commande de lint]
## Règles
- Ne jamais modifier [dossier généré]/
- Demander avant d'ajouter une dépendance
```

**Règles de permissions.** La [documentation des permissions](https://code.claude.com/docs/en/permissions) décrit des règles allow (autoriser), ask (demander) et deny (refuser), évaluées dans l'ordre deny, ask, allow : un refus l'emporte donc toujours. Voici un exemple calqué sur la syntaxe de la doc (l'emplacement du fichier et les clés peuvent changer, vérifie la doc) :

```json
{
  "permissions": {
    "allow": ["Bash(npm run *)", "Bash(git commit *)"],
    "deny": ["Bash(git push *)", "Read(./.env)"]
  }
}
```

Mets l'`*` après la sous-commande : la doc prévient que `Bash(git * main)` correspond aussi à des options git que tu n'avais pas prévues.

**Les pièges classiques**

- Autoriser un motif trop large comme `Bash(git *)` juste pour ne plus voir de demandes : cela autorise toutes les sous-commandes git.
- Laisser des secrets dans des fichiers que l'outil peut lire.
- Les sessions interminables : d'après la doc, chaque session démarre avec une fenêtre de contexte neuve, donc les règles durables vont dans CLAUDE.md, pas dans le chat.
- Croire « les tests passent » sans les avoir lancés toi-même.

**Vérifier l'installation.** Le [guide de démarrage](https://code.claude.com/docs/en/quickstart) propose un installateur natif pour macOS, Linux et WSL (`curl -fsSL https://claude.ai/install.sh | bash`), ainsi que Homebrew, WinGet et des variantes Windows. Vérifie avec `claude --version`. Attention : `curl | bash` exécute un script distant, lis-le d'abord si ta politique de sécurité l'exige. La même page indique que `Shift+Tab` fait défiler les modes de permission.

**Quand ces conseils ne s'appliquent PAS.** Si tu n'utilises pas de terminal, Claude Code existe aussi en application de bureau, sur le web et dans les IDE, où les étapes diffèrent. Si ton équipe impose des réglages gérés, les règles de ton administrateur peuvent écraser les tiennes.

## À retenir

- Claude Code est un agent de terminal qui lit, modifie et exécute du code avec ton autorisation.
- Utilise Git, commence en lecture seule, lance `/init` et fais d'abord de petites modifications.
- Apprends `/help`, `/clear`, `/compact`, `/model`, et essaie le mode plan pour les gros chantiers.
- Le contexte et les tokens sont un budget : garde des sessions ciblées.
- Relis toujours les diffs et les résultats de tests toi-même.

Télécharge [l'aide-mémoire gratuit](https://aistepguide.com/fr/resources/aide-memoire-claude-code/) ci-dessous pour garder l'essentiel à côté de ton terminal.

### Sources (vérifiées le 2026-12-02)

- [Claude Code, guide de démarrage](https://code.claude.com/docs/en/quickstart)
- [Comment Claude retient ton projet (CLAUDE.md)](https://code.claude.com/docs/en/memory)
- [Configurer les permissions](https://code.claude.com/docs/en/permissions)
- [Anthropic, Building effective agents](https://www.anthropic.com/engineering/building-effective-agents)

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

---
AI Step Guide · https://aistepguide.com/fr/guides/claude-code-guide-debutant/
