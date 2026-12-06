---
id: claude-md-project-setup
title: CLAUDE.md : configurer Claude Code pour votre projet
description: Comment configurer CLAUDE.md pour Claude Code : emplacements, commande /init, contenu utile, règles et erreurs à éviter pour ne plus vous répéter.
date: 2026-12-13
publish_at: 2026-12-13T10:00
order: 120
category: agents-tools
tags: Claude Code|CLAUDE.md|configuration
tagkeys: claude-code|claude-md|setup
flow: Lancer /init>Relire le brouillon>Garder l'essentiel>Ajouter des règles ciblées>Réviser régulièrement
glance: Rôle=instructions persistantes chargées à chaque session|Taille=viser moins de 200 lignes|Limite=un guide, pas une règle appliquée de force
anchors: CLAUDE.md|fichier CLAUDE.md|configurer Claude Code|mémoire de Claude Code|instructions de projet
sources: Claude Code : comment Claude retient votre projet|https://code.claude.com/docs/en/memory;;Claude Code : bonnes pratiques|https://code.claude.com/docs/en/best-practices;;Anthropic : bonnes pratiques de prompting|https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/overview
related: claude-code, context, claude-code-vs-codex-copilot, prompts, agents
level: Intermédiaire
format: teardown
opening: number-from-a-source
value: A decision table for what belongs in CLAUDE.md vs path-scoped rules vs skills vs permissions or hooks, plus copy-paste rule and deny-list templates and a debugging checklist for when Claude ignores an instruction.
verified: 2026-12-02
---

La documentation de Claude Code recommande de garder chaque fichier CLAUDE.md sous environ 200 lignes : au-delà, il consomme plus de contexte et les consignes sont moins bien suivies ([documentation de la mémoire](https://code.claude.com/docs/en/memory)). Les fichiers qui dépassent cette limite ne le font presque jamais à cause d'une grosse erreur. Ils s'allongent par dizaines de petites lignes qui semblaient raisonnables.

Plutôt qu'un énième tour d'horizon, voici donc une dissection. Nous avons écrit un fichier réaliste, présenté comme **exemple** (il ne vient d'aucun vrai projet), et nous le démontons ligne par ligne avant de montrer la version réparée. Si vous découvrez l'outil, passez d'abord par notre [guide de démarrage de Claude Code](@guide:claude-code) et la [présentation officielle](https://code.claude.com/docs/en/overview).

## L'exemple : un CLAUDE.md qui a l'air correct et ne l'est pas

```markdown
# Mon appli
C'est une appli web. Elle utilise TypeScript, React et un backend Node.
On aime le code propre. Écris du bon code et fais attention.
Le projet contient : src/index.ts, src/app.tsx, src/api/users.ts, ... (40 lignes de plus)
Toujours des tabulations. Jamais de tabulations. (voir le guide de style)
Tests : npm test
Le mot de passe de la base de recette est hunter2.
Ne touche surtout pas au dossier generated, c'est très important !!!
Pour l'authentification, voir le long texte ci-dessous.
(180 lignes de note de conception collées ici)
```

Rien de malveillant là-dedans. Chaque ligne a été ajoutée par quelqu'un qui avait une bonne raison. Passons à l'autopsie.

## Ligne par ligne : ce qui ne va pas et pourquoi

| Ligne de l'exemple | Problème | Conséquence |
| --- | --- | --- |
| « Elle utilise TypeScript, React et un backend Node. » | Claude le lit déjà dans le code | Coûte du contexte, n'apprend rien |
| « Écris du bon code et fais attention. » | Impossible à vérifier | Personne ne peut dire si la consigne a été suivie |
| La liste de tous les fichiers | Double le dépôt | Devient fausse vite ; la documentation indique que le nettoyage de `/doctor` retire les arborescences de dossiers et le contenu que Claude peut déduire du code |
| « Toujours des tabulations. Jamais de tabulations. » | Contradiction | La documentation prévient que Claude peut choisir l'une ou l'autre |
| « Le mot de passe est hunter2 » | Secret dans un fichier versionné | Il atterrit dans Git ; utilisez des variables d'environnement ou des permissions |
| « Ne touche surtout pas à generated !!! » | Règle stricte écrite en texte | CLAUDE.md est du contexte, pas une règle appliquée de force |
| « (180 lignes de texte) » | Long exposé collé dans le fichier | Fait dépasser les 200 lignes ; mieux vaut un lien ou un import |

Deux faits de la documentation expliquent l'essentiel du tableau. D'abord, CLAUDE.md est du **contexte, pas une configuration appliquée de force** : pour ce qui ne doit jamais arriver, elle renvoie vers les hooks et les permissions. Ensuite, **le précis et le concis fonctionnent le mieux** : plus la consigne est nette, plus elle est suivie régulièrement. Notre explication de la [fenêtre de contexte](@guide:context) montre pourquoi chaque ligne a un coût, et le guide sur les [tokens](@guide:tokens) pourquoi ce coût se répète à chaque session.

### Après : le fichier réparé

```markdown
# <Nom du projet>
<!-- Note de mainteneur : les commentaires HTML sur leur propre ligne sont retirés avant le chargement, donc gratuits -->

## Commandes
- Installer : `<npm ci>`   Tester : `<npm test>`   Style : `<npm run lint>`

## Règles
- Lance les tests et le linter avant d'annoncer qu'une tâche est terminée.
- Ne modifie pas `<src/generated/>` ; régénère-le avec `<npm run codegen>`.
- Demande avant d'ajouter une dépendance.
- TypeScript en mode strict ; les routes d'API vivent dans `src/api/`.

## Pour en savoir plus
@docs/architecture.md
```

Chaque ligne conservée est vérifiable (« les tests ont-ils tourné ? »), porte sur ce que Claude ne peut pas deviner, ou renvoie vers un fichier plus long. Remplacez les parties entre chevrons par vos propres valeurs et supprimez toute ligne que vous ne savez pas contrôler.

Les imports ne sont pas un passe-droit. La syntaxe `@chemin/vers/fichier` charge le fichier importé dans le contexte avec le fichier qui l'appelle : elle aide à organiser, pas à économiser. Si vous voulez seulement mentionner un chemin, entourez-le d'accents graves.

### Où ranger chaque ligne corrigée

Plusieurs lignes de l'exemple étaient simplement au mauvais endroit. Ce tableau suit la documentation de la mémoire.

| Vous voulez... | Utilisez | Pourquoi |
| --- | --- | --- |
| Partager commandes et conventions avec l'équipe | `./CLAUDE.md` ou `./.claude/CLAUDE.md` | Chargé à chaque session, versionné dans Git |
| Garder vos préférences sur tous vos projets | `~/.claude/CLAUDE.md` | S'applique partout |
| Garder des URL de test ou des données personnelles | `CLAUDE.local.md`, ignoré par Git | Privé, chargé comme CLAUDE.md |
| Fixer des standards pour toute l'entreprise | Un fichier de politique géré | Défini par le service informatique |
| Limiter des règles à certains fichiers | `.claude/rules/*.md` avec un champ `paths` | Chargé seulement quand Claude touche ces fichiers |
| Garantir qu'une chose n'arrive jamais | Une permission ou un hook | Appliqué par le client, pas par le jugement du modèle |

Les fichiers du dossier de travail et des dossiers au-dessus se chargent au démarrage, ceux des sous-dossiers à la demande. Ils se cumulent au lieu de s'écraser : un fichier parent, votre fichier personnel et un fichier imbriqué peuvent donc se contredire sans que personne le remarque.

Une règle limitée à certains chemins, enregistrée dans `.claude/rules/api.md` :

```markdown
---
paths:
  - "src/api/**/*.ts"
---
- Chaque route valide ses entrées et renvoie le format d'erreur standard.
```

Et la permission qui remplace le « ne touche surtout pas !!! ». Celle-ci interdit la lecture d'un fichier de secrets ; vérifiez la syntaxe actuelle dans la section permissions de la documentation, accessible depuis la [présentation](https://code.claude.com/docs/en/overview), avant de vous y fier.

```json
{ "permissions": { "deny": ["Read(./.env)"] } }
```

## À faire sur votre propre fichier

1. Ouvrez votre projet dans un terminal et lancez Claude Code.
2. Tapez `/init`. D'après la documentation, la commande analyse le code et rédige commandes et conventions ; si un CLAUDE.md existe déjà, elle suggère des améliorations sans l'écraser.
3. Appliquez le tableau de dissection au brouillon : supprimez l'évident, levez les contradictions, retirez les secrets.
4. Ajoutez ce que Claude ne devine pas : habitudes d'équipe, pièges cachés, bizarreries voulues.
5. Testez. Ouvrez une nouvelle session et demandez « Quelles commandes connais-tu pour ce projet ? ». Puis donnez une tâche qui doit déclencher une règle, comme modifier le dossier généré, et regardez si Claude refuse ou pose la question. Si une règle est ignorée, raccourcissez-la et rendez-la plus concrète avant d'ajouter de l'emphase.
6. Validez le fichier dans Git ; gardez les notes privées dans le fichier local, ajouté au `.gitignore`.

Pour l'entretenir : quand vous corrigez Claude deux fois sur le même point, ajoutez une ligne ; une fois par mois, supprimez les règles périmées ; `/memory` permet de gérer les réglages de mémoire. CLAUDE.md se distingue aussi de la mémoire automatique : le premier, c'est ce que vous écrivez, la seconde ce que Claude retient. Associez le fichier à de bonnes habitudes de formulation avec notre guide pour [écrire de meilleurs prompts](@guide:prompts).

## Pour les curieux : agents, AGENTS.md et limites

Claude Code peut agir comme un agent : lire des fichiers, lancer des commandes, utiliser des outils connectés. L'article d'Anthropic sur les [agents efficaces](https://www.anthropic.com/research/building-effective-agents) recommande des consignes claires et des limites raisonnables, ce que remplit justement un fichier de notes de projet. Pour étendre ce que l'outil peut atteindre, découvrez le [Model Context Protocol](https://modelcontextprotocol.io) et notre explication du [MCP](@guide:mcp) ; pour comprendre le principe d'agent, lisez le guide sur les [agents IA](@guide:agents). Si votre dépôt contient déjà un `AGENTS.md`, la documentation indique que Claude peut le lire en l'absence de CLAUDE.md, et qu'un CLAUDE.md peut l'importer pour éviter les doublons. Les détails dépendent de votre version : consultez la documentation.

**Quand ceci ne s'applique pas.** Pour un script jetable ou un dossier temporaire, un fichier de notes est excessif : décrivez simplement la tâche. Et un fichier de notes ne remplace jamais les tests, la relecture de code ni les permissions pour tout ce qui est risqué. Gardez aussi les secrets hors du fichier ; notre [fiche sécurité](@res:safety) donne les bons réflexes.

Pour garder les commandes et les étapes de configuration à portée de main pendant que vous nettoyez votre fichier, récupérez la [fiche pratique Claude Code](@res:claude-code) et gardez-la à côté de votre terminal.

## À retenir

- CLAUDE.md contient des instructions que Claude lit au début de chaque session.
- Lancez `/init` pour obtenir un brouillon, puis taillez-le et ajoutez ce qui n'est pas évident.
- Restez court et précis, sous environ 200 lignes.
- Le fichier oriente le comportement sans l'imposer : pour les règles strictes, passez par les hooks ou les permissions.
- Utilisez les fichiers utilisateur, projet et local selon la portée voulue, et gardez les secrets dehors.
- Relisez le fichier régulièrement pour retirer les règles périmées ou contradictoires.

## Questions fréquentes

### Qu'est-ce que CLAUDE.md dans Claude Code ?

C'est un fichier markdown d'instructions que Claude Code lit au début de chaque session, pour que vous n'ayez pas à répéter règles, commandes et conventions du projet. Il peut exister aux niveaux projet, utilisateur, local et organisation.

### Où placer le fichier CLAUDE.md ?

Pour un fichier partagé, utilisez `./CLAUDE.md` ou `./.claude/CLAUDE.md` à la racine du projet et versionnez-le. Pour vos préférences communes à tous les projets, utilisez `~/.claude/CLAUDE.md`. Pour des notes privées propres à un projet, prenez un fichier local ajouté au `.gitignore`.

### Quelle longueur pour un fichier CLAUDE.md ?

La documentation officielle conseille de rester sous environ 200 lignes par fichier, car un fichier plus long consomme plus de contexte et peut réduire le respect des consignes. Déplacez les détails rarement utiles vers des règles par chemin ou des fichiers liés.

### Claude suit-il toujours CLAUDE.md ?

Pas à coup sûr. Le fichier est traité comme du contexte et non comme une configuration imposée : des consignes concrètes et brèves fonctionnent le mieux. Pour ce qui ne doit jamais arriver, utilisez des permissions ou des hooks plutôt qu'une simple phrase.

### Peut-on générer CLAUDE.md automatiquement ?

Oui. La commande `/init` fait analyser votre code par Claude, qui rédige un fichier de départ avec les commandes et conventions trouvées. Relisez et corrigez ce brouillon : il ne peut pas connaître les règles non écrites de votre équipe.
