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
related: claude-code, context, prompts, agents
level: Intermédiaire
value: A decision table for what belongs in CLAUDE.md vs path-scoped rules vs skills vs permissions or hooks, plus copy-paste rule and deny-list templates and a debugging checklist for when Claude ignores an instruction.
verified: 2026-12-02
---

Chaque matin, Antoine ouvre une nouvelle session de Claude Code et commence par les mêmes phrases : « Les tests se lancent avec cette commande », « On n'utilise pas cette bibliothèque », « Les messages de commit sont en français ». Au bout de trois semaines, il s'aperçoit qu'il passe plus de temps à rappeler les règles qu'à avancer. Un collègue lui souffle la solution : écrire tout cela une fois pour toutes dans un fichier à la racine du projet. Le fichier s'appelle **CLAUDE.md**.

Ce guide explique comment **configurer CLAUDE.md pour Claude Code** : à quoi sert le fichier, où le placer, ce qu'il faut y écrire (et surtout ce qu'il vaut mieux ne pas y mettre), puis comment le faire évoluer. Les fonctionnalités de Claude Code évoluent vite (voir aussi les [bonnes pratiques officielles](https://code.claude.com/docs/en/best-practices)) ; la documentation officielle reste la référence, et les points ci-dessous s'appuient sur sa version consultée au moment de la rédaction.

## À quoi sert CLAUDE.md ?

Chaque session de Claude Code démarre avec une fenêtre de contexte vierge : l'outil ne se souvient pas de la conversation d'hier. Pour transmettre une connaissance d'une session à l'autre, la documentation décrit deux mécanismes : les fichiers CLAUDE.md, que vous écrivez, et la mémoire automatique, des notes que Claude rédige lui-même à partir de vos corrections.

Le fichier CLAUDE.md contient des instructions que Claude lit au début de chaque session : commandes de build et de test, conventions de code, architecture du projet, règles d'équipe. Si vous découvrez Claude Code, commencez par notre [guide de démarrage de Claude Code](@guide:claude-code), puis revenez ici.

Un point à bien comprendre, que la documentation souligne : CLAUDE.md est du **contexte**, pas une configuration appliquée de force. Claude s'y réfère, mais rien ne garantit qu'il suivra chaque ligne à la lettre. Pour interdire réellement une action, la documentation renvoie vers d'autres mécanismes, comme les hooks ou les permissions. Considérez donc le fichier comme une note de passation à un collègue sérieux, pas comme un règlement automatisé.

## Où placer le fichier ?

Les fichiers CLAUDE.md peuvent vivre à plusieurs endroits, avec des portées différentes :

| Portée | Emplacement | Usage typique |
| --- | --- | --- |
| Projet | `./CLAUDE.md` (ou `./.claude/CLAUDE.md`) | Règles partagées avec l'équipe, versionnées dans Git |
| Utilisateur | `~/.claude/CLAUDE.md` | Vos préférences personnelles, valables pour tous vos projets |
| Local au projet | `./CLAUDE.local.md` | Préférences perso pour ce projet, à ajouter au `.gitignore` |

Claude Code charge les fichiers du dossier courant et de ceux situés au-dessus. Les fichiers placés dans des sous-dossiers se chargent à la demande, quand Claude lit ou modifie un fichier de ce dossier. Pour un monorepo, vous pouvez donc avoir un fichier général à la racine et des notes spécifiques dans chaque module. Les détails de l'ordre de chargement figurent dans la [documentation officielle](https://code.claude.com/docs/en/memory) et peuvent évoluer.

## Démarrer avec /init

Inutile de partir d'une page blanche. La commande `/init` analyse votre base de code et génère un CLAUDE.md de départ avec les commandes de build, les instructions de test et les conventions qu'elle découvre. Si un fichier existe déjà, elle propose des améliorations au lieu de l'écraser.

Voici une démarche simple :

1. **Placez-vous à la racine du projet** et lancez `claude`.
2. **Tapez `/init`** et laissez l'outil explorer le dépôt.
3. **Relisez le brouillon ligne par ligne.** Supprimez ce qui est évident, corrigez ce qui est faux.
4. **Ajoutez ce que Claude ne peut pas deviner** : vos choix d'équipe, vos pièges, vos interdits.
5. **Validez dans Git** pour que l'équipe partage le même fichier.
6. **Testez** en ouvrant une nouvelle session et en posant une question dont la réponse figure dans le fichier.

## Que mettre dans CLAUDE.md ?

La règle d'or, reprise par la documentation : plus vos instructions sont précises et concises, plus Claude les suit de façon régulière. Pensez « ce que ferait un nouveau collègue le premier jour, s'il ne pouvait pas me poser de question ».

Contenu qui a généralement sa place :

- **Les commandes essentielles** : installer, lancer, tester, vérifier le style.
- **Les conventions qui ne se déduisent pas du code** : nommage, structure des dossiers, format des messages de commit.
- **Les décisions d'architecture** et leur raison, en deux lignes.
- **Les pièges connus** : un test fragile, une variable d'environnement obligatoire, un dossier généré à ne pas modifier.
- **Les interdits** : bibliothèques à éviter, fichiers à ne pas toucher.

À l'inverse, évitez :

- de recopier ce que le code dit déjà clairement ;
- d'ajouter de longues explications générales ou des tutoriels ;
- d'entasser des règles contradictoires, car Claude peut en choisir une au hasard ;
- d'y mettre des secrets, des clés ou des mots de passe, surtout si le fichier est versionné. Notre [liste de contrôle sécurité](@res:safety) détaille les bons réflexes.

### Un exemple minimal

```markdown
# Mon projet

## Commandes
- Installer : npm install
- Tests : npm test
- Style : npm run lint

## Conventions
- Messages de commit en français, à l'impératif
- Les composants vivent dans src/components, un fichier par composant

## À éviter
- Ne pas modifier le dossier dist/ (généré)
- Ne pas ajouter de dépendance sans en discuter
```

Adaptez les commandes à votre propre projet : celles ci-dessus ne sont qu'une illustration.

## Garder le fichier court et lisible

La documentation recommande de viser moins de 200 lignes par fichier CLAUDE.md. Un fichier plus long consomme davantage de contexte et réduit le respect des consignes. C'est cohérent avec ce que l'on sait de la [fenêtre de contexte](@guide:context) : tout ce que vous y mettez occupe de la place qui n'est plus disponible pour votre tâche.

Quelques techniques pour rester concis :

- **Importer d'autres fichiers** avec la syntaxe `@chemin/vers/fichier`. Attention : les fichiers importés se chargent avec le CLAUDE.md, donc cela organise le contenu sans réduire son coût en contexte.
- **Découper en règles** dans le dossier `.claude/rules/`, un sujet par fichier. Les règles peuvent être limitées à certains chemins, et ne se chargent alors que lorsque Claude travaille sur les fichiers concernés.
- **Utiliser des skills** pour les procédures longues, utiles seulement dans certaines tâches : elles ne se chargent qu'à la demande, selon la documentation.

## Les erreurs fréquentes

- **Le fichier fourre-tout.** Tout y est, donc rien n'est suivi. Triez sans pitié.
- **Les consignes vagues.** « Écris du bon code » n'apporte rien. « Utilise des fonctions de moins de 40 lignes » est vérifiable.
- **Les règles périmées.** Un fichier jamais relu finit par contredire le code. Révisez-le à chaque changement de pratique.
- **Croire à une garantie.** Si une règle est critique (ne jamais toucher à la production, par exemple), appuyez-la par des permissions ou un contrôle automatique, pas seulement par une phrase.
- **Oublier la relecture humaine.** Même bien configuré, un agent peut se tromper. Relisez les modifications avant de les valider, comme expliqué dans l'article sur les [agents IA](@guide:agents).

## Aller plus loin : où ranger chaque consigne, et que faire quand elle est ignorée

### Quel mécanisme pour quelle consigne ?

| Type de consigne | Où la mettre | Pourquoi |
| --- | --- | --- |
| Valable partout, courte (commande de test, conventions) | `CLAUDE.md` à la racine | Chargé à chaque session |
| Valable seulement pour certains fichiers | `.claude/rules/` avec un champ `paths` | Chargé quand Claude touche ces fichiers |
| Procédure longue, rare | Un skill | Chargé à la demande |
| Interdiction réelle (lire `.env`, supprimer des fichiers) | Permissions ou hooks | Appliqué par l'outil, pas par la bonne volonté du modèle |
| Préférence purement personnelle | `~/.claude/CLAUDE.md` ou `CLAUDE.local.md` | Ne pollue pas le dépôt |

### Une règle limitée à certains fichiers

Fichier `.claude/rules/api.md` (la documentation décrit ce champ `paths` en en-tête YAML) :

```markdown
---
paths:
  - "src/api/**/*.ts"
---
# Règles pour l'API
- Toute route valide ses entrées avant de les traiter.
- Les erreurs renvoient le format { code, message }.
```

### Une interdiction qui tient vraiment

Une phrase dans CLAUDE.md reste une consigne. Pour bloquer l'accès à un fichier, déclarez-le dans les permissions, par exemple dans `.claude/settings.json` (vérifiez la syntaxe dans la documentation de votre version) :

```json
{
  "permissions": {
    "deny": ["Read(./.env)", "Read(./secrets/**)"]
  }
}
```

### Deux détails utiles

- Les commentaires HTML sur leur propre ligne (`<!-- note pour l'équipe -->`) sont retirés avant l'injection dans le contexte : parfait pour des notes de mainteneur qui ne coûtent rien.
- Après `/compact`, le CLAUDE.md de la racine est relu depuis le disque. Une consigne donnée seulement dans la conversation, elle, peut disparaître : si elle compte, écrivez-la dans le fichier.

### Claude ignore une consigne : par où commencer ?

1. Ouvrez `/memory` pour voir quels fichiers sont réellement chargés.
2. Cherchez deux règles qui se contredisent.
3. Reformulez en phrase vérifiable (« fonctions de moins de 40 lignes », pas « code propre »).
4. Vérifiez la taille : au-delà de 200 lignes, l'application des consignes se dégrade, selon la documentation.
5. Si la règle est critique, passez aux permissions ou aux hooks.

**Quand ces conseils ne s'appliquent pas.** Pour un petit script jetable, un CLAUDE.md est inutile : une phrase dans votre demande suffit. Et la structure ci-dessus vise surtout les dépôts partagés ; en solo sur un projet simple, un fichier d'une vingtaine de lignes est souvent le bon choix. Les noms de réglages, les versions et le comportement exact évoluent : (vérifié le 2 décembre 2026) la [documentation officielle](https://code.claude.com/docs/en/memory) prime.

## Faire vivre le fichier

Un bon CLAUDE.md se construit par petites touches. Chaque fois que vous devez corriger Claude pour la deuxième fois sur le même point, c'est le signe qu'une ligne manque. Ajoutez-la, relancez, vérifiez. Tous les mois environ, relisez l'ensemble, retirez ce qui est devenu inutile et fusionnez les doublons.

Si vous voulez de l'aide, vous pouvez même demander à Claude de relire vos fichiers d'instructions pour repérer les contradictions ; la documentation décrit un audit de ce genre. Et pour apprendre à formuler des consignes nettes, notre guide sur les [prompts efficaces](@guide:prompts) et la [documentation d'Anthropic sur le prompting](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/overview) restent utiles, car les mêmes principes s'appliquent.

Pour passer à l'action, récupérez la [fiche pratique Claude Code](@res:claude-code) : elle contient un modèle de départ et une liste de vérifications à reprendre pour votre premier CLAUDE.md. Une question sur ce guide ? Passez par notre [page de contact](@page:contact).

## À retenir

- CLAUDE.md est un fichier d'instructions lu au début de chaque session ; c'est du contexte, pas une règle appliquée de force.
- Lancez `/init` pour obtenir un brouillon, puis relisez et complétez avec ce que Claude ne peut pas deviner.
- Visez moins de 200 lignes, avec des consignes précises, vérifiables et sans contradictions.
- Utilisez les imports, les règles par chemin et les skills pour organiser sans tout charger en permanence.
- Ne mettez jamais de secrets dans le fichier, et révisez-le régulièrement.

## Questions fréquentes

### Où se trouve le fichier CLAUDE.md ?

Le fichier du projet se place à la racine (`./CLAUDE.md`) ou dans `./.claude/CLAUDE.md`. Vos préférences personnelles se rangent dans `~/.claude/CLAUDE.md`, et les préférences locales à un projet dans `CLAUDE.local.md`. Vérifiez la documentation actuelle si vous utilisez une version récente.

### À quoi sert la commande /init ?

Elle analyse votre projet et génère un CLAUDE.md de départ avec les commandes et conventions qu'elle découvre. Si le fichier existe déjà, elle suggère des améliorations plutôt que de l'écraser. Relisez toujours le résultat : il peut contenir des évidences ou des erreurs.

### Claude Code suit-il toujours ce qui est écrit dans CLAUDE.md ?

Non, pas systématiquement. Le fichier est traité comme du contexte, et la documentation précise qu'il ne s'agit pas d'une configuration imposée. Plus les instructions sont courtes, précises et cohérentes, mieux elles sont respectées. Pour une interdiction stricte, utilisez les permissions ou les hooks.

### Quelle différence entre CLAUDE.md et la mémoire automatique ?

Vous écrivez CLAUDE.md et il contient des règles et instructions. La mémoire automatique est constituée de notes que Claude rédige lui-même d'après vos corrections et préférences. Les deux se complètent, et la documentation décrit comment activer ou désactiver la seconde.

### Peut-on partager CLAUDE.md avec son équipe ?

Oui : le fichier de projet est fait pour être versionné dans Git et partagé. Gardez dans `CLAUDE.local.md`, ajouté au `.gitignore`, ce qui relève de vos préférences personnelles, comme des adresses de test ou des réglages qui ne concernent que vous.
