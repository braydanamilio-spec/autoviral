---
id: mcp-server-tutorial
title: Tutoriel serveur MCP pour débutants : ton premier outil
description: Tutoriel serveur MCP pour débutants : construis un petit outil sûr, connecte-le à une application d'IA et apprends les bases de la sécurité.
date: 2026-12-21
publish_at: 2026-12-21T10:00
order: 106
category: agents-tools
tags: MCP|Agents|Débutants
tagkeys: mcp|agents|beginners
flow: Choisir un tout petit outil>Construire le serveur>Le connecter à un hôte>Tester avec des approbations>Resserrer les permissions
glance: Premier objectif=un outil en lecture seule|Transport=stdio en local|Réflexe clé=garder les approbations actives
anchors: tutoriel serveur MCP|serveur MCP|créer un serveur MCP|outil MCP|MCP pour débutants
sources: Vue d'ensemble de l'architecture MCP|https://modelcontextprotocol.io/docs/learn/architecture;;Créer un serveur MCP|https://modelcontextprotocol.io/docs/develop/build-server;;Vue d'ensemble de Claude Code|https://code.claude.com/docs/en/overview;;Accueil de la documentation MCP|https://modelcontextprotocol.io
related: mcp, agents, safety, n8n-tutorial-beginners
level: Intermédiaire
value: Un serveur MCP Python exécutable en lecture seule, avec la configuration de l'hôte et une checklist des menaces, conçu pour un premier outil qui ne peut pas faire de dégâts.
format: mini-project
opening: quote-from-docs
verified: 2026-12-02
approved: 2026-12-05 owner standing rule 2026-12-04: web articles publish when QA passes; translation reviewed by a separate AI agent (owner decision 2026-12-05 relayed by coordinating session: no native review)
---

Peut-on construire un serveur MCP fonctionnel en moins d'une heure sans donner à une IA quoi que ce soit de dangereux à toucher ? Oui, si le premier outil est en lecture seule. Ce **tutoriel serveur MCP pour débutants** te guide à travers un petit outil Python, `list_tasks`, qui lit un fichier texte, puis le connecte à une application d'IA et montre l'assistant en train de l'appeler. MCP, le Model Context Protocol, est un standard ouvert pour connecter des applications d'IA à des outils et des données externes, et la [vue d'ensemble de l'architecture](https://modelcontextprotocol.io/docs/learn/architecture) le découpe en hôtes, clients et serveurs. Si tu veux d'abord le contexte, lis notre introduction : [c'est quoi MCP](@guide:mcp).

## Ce que tu vas construire

Un serveur peut proposer trois primitives : des **outils** (fonctions que le modèle peut appeler), des **ressources** (données à lire) et des **prompts** (modèles réutilisables). Tu vas créer un outil, `list_tasks`, qui lit un petit fichier texte de tâches. Rien ne peut supprimer, envoyer ou modifier quoi que ce soit. Les trois participants :

```text
 [ Hôte : Claude Desktop / IDE ]
        |  contient
 [ Client ] ---- une connexion ---- [ Serveur : ton tasks_server.py ]
                                              |
                                        tasks.txt (lecture seule)
```

Prérequis : Python 3.10 ou plus récent, et le SDK Python MCP tel que décrit dans le guide officiel pour [créer un serveur MCP](https://modelcontextprotocol.io/docs/develop/build-server). Les noms du SDK changent d'une version à l'autre, donc suis ce guide pour les commandes actuelles. Nous avons adapté le code ci-dessous de son démarrage rapide Python, mais nous ne l'avons pas testé avec toutes les versions du SDK.

Nous utilisons **stdio**, un processus local lancé par l'hôte. Il n'a aucune exposition réseau et aucune authentification à concevoir. L'autre transport, Streamable HTTP, sert aux serveurs distants et demande une vraie authentification (la documentation recommande OAuth pour les tokens), donc garde-le pour plus tard.

## Étape 1 : créer le fichier de tâches

Crée un dossier et un fichier `tasks.txt` avec trois ou quatre lignes, par exemple « Envoyer le rapport - mar » et « Prendre rendez-vous chez le dentiste - jeu ».

Résultat attendu : `cat tasks.txt` affiche tes lignes. Note son chemin absolu.

## Étape 2 : écrire le serveur

Enregistre ceci sous `tasks_server.py`, en remplaçant le chemin d'exemple :

```python
# tasks_server.py - un outil en lecture seule. Remplace le chemin d'exemple.
import logging
from pathlib import Path

from mcp.server import MCPServer
from mcp.server.mcpserver.exceptions import ToolError

logger = logging.getLogger(__name__)      # stderr uniquement : jamais de print() dans un serveur stdio
mcp = MCPServer("tasks")
TASKS_FILE = Path("/ABSOLUTE/PATH/TO/tasks.txt")   # chemin d'exemple

@mcp.tool()
def list_tasks(max_lines: int = 50) -> str:
    """List tasks from the user's task file. Read-only. Use when asked what is due."""
    if not 1 <= max_lines <= 200:
        raise ToolError("max_lines must be between 1 and 200.")
    try:
        lines = TASKS_FILE.read_text(encoding="utf-8").splitlines()
    except OSError:
        raise ToolError("Cannot read the task file.")
    logger.info("list_tasks called")
    return "\n".join(lines[:max_lines]) or "The task list is empty."

if __name__ == "__main__":
    mcp.run(transport="stdio")
```

Pourquoi il est construit ainsi : le chemin est figé dans le code, donc le modèle ne peut pas l'orienter vers un autre fichier. L'argument est borné, les erreurs sont lisibles et la docstring dit quand utiliser l'outil. Le modèle choisit les outils d'après leur nom et leur description, donc une formulation vague provoque de mauvais appels. Un serveur stdio communique par l'entrée et la sortie standard, donc n'utilise jamais `print()` ; journalise vers la sortie d'erreur standard, sinon les messages du protocole peuvent être corrompus.

Résultat attendu : lancé depuis un terminal, le fichier attend silencieusement une entrée, sans erreur. Arrête-le avec Ctrl+C.

## Étapes 3 et 4 : tester, puis connecter

### Étape 3 : tester sans modèle d'IA

Le projet MCP propose un Inspector parmi ses outils de développement, qui affiche la liste des outils et te permet d'essayer un appel sans aucun modèle. Suis le guide de création pour la commande actuelle.

Résultat attendu : tu vois un outil, `list_tasks`, avec sa description et l'argument `max_lines`, et un appel renvoie les lignes de tes tâches.

### Étape 4 : l'enregistrer dans un hôte

Dans un hôte comme Claude Desktop, la configuration utilise une entrée `mcpServers` avec une commande et des arguments (les chemins sont des exemples ; l'emplacement du fichier diffère selon l'hôte, consulte donc sa documentation) :

```json
{
  "mcpServers": {
    "tasks": {
      "command": "uv",
      "args": ["--directory", "/ABSOLUTE/PATH/TO/PROJECT", "run", "tasks_server.py"]
    }
  }
}
```

Redémarre complètement l'hôte.

Résultat attendu : l'hôte affiche un nouvel outil ou connecteur nommé « tasks ».

## Étape 5 : poser une question qui a besoin de l'outil

Demande : « Qu'est-ce qui arrive à échéance cette semaine ? » L'hôte doit afficher une demande d'approbation pour `list_tasks`. C'est la conception même : les outils sont des fonctions que le modèle peut appeler avec l'approbation de l'utilisateur. Approuve-la.

Résultat attendu : la réponse contient les lignes de tes propres tâches. Ce qui s'est passé en coulisses : le client a découvert la liste des outils, l'hôte a donné au modèle les noms, descriptions et schémas, le modèle a produit un appel, l'hôte l'a envoyé à ton serveur et le modèle a utilisé le résultat. La sortie des outils consomme aussi de la [fenêtre de contexte](@guide:context), donc ne renvoie que le nécessaire.

## Ça ne marche pas : les causes classées

| Symptôme | Cause la plus probable | Vérification |
| --- | --- | --- |
| L'outil n'apparaît jamais | Hôte pas complètement redémarré, mauvaise commande de lancement ou serveur planté | Lance la commande à la main et lis la sortie d'erreur |
| L'outil apparaît mais n'est jamais appelé | Description vague | Dis quand l'utiliser, ajoute un exemple d'entrée |
| Erreurs de protocole étranges | Quelque chose écrit sur la sortie standard | Cherche `print(` ; journalise vers stderr |
| Résultat peu utile | Sortie trop longue ou sans libellés | Renvoie un texte court et clairement étiqueté |
| Cassé après une mise à jour | MCP et les SDK évoluent | Relis la documentation de ta version |

## Pour aller plus loin : la sécurité et le moment de passer à autre chose

Un serveur est du code qui agit pour une IA, donc applique la prudence que tu aurais envers tout programme ayant accès à tes fichiers. Nos guides sur [l'utilisation de l'IA en sécurité](@guide:safety) et sur [les agents IA](@guide:agents) vont plus loin. L'essentiel : moindre privilège (un dossier, pas ton disque), la lecture seule d'abord, les approbations actives tant que tu n'as pas confiance, n'exécuter que des serveurs de sources que tu reconnais après avoir lu leur code, et garder les secrets dans des variables d'environnement.

Avant d'ajouter un deuxième outil, passe cette vérification des menaces :

1. Un outil lit-il du texte non fiable et peut-il aussi écrire ou envoyer quelque chose ? Sépare ces rôles. Le texte de fichiers ou d'e-mails peut porter des instructions destinées au modèle (injection de prompt).
2. Chaque argument est-il validé et borné ?
3. La sortie pourrait-elle contenir des instructions ? Traite la sortie des outils comme des données.
4. Les approbations restent-elles actives pour tout ce qui modifie un état ?

| Besoin | Meilleur choix |
| --- | --- |
| Un fichier ou un script local pour toi | Un petit serveur stdio comme celui-ci |
| Une intégration standard avec une application | Un serveur existant de confiance, après lecture de son code |
| Des corvées planifiées à base de règles | Un workflow fixe, comme dans notre [tutoriel n8n](@guide:n8n-tutorial-beginners) |

Prochaines étapes : ajoute un deuxième outil, expose un fichier comme ressource ou écris un modèle de prompt. La [vue d'ensemble de Claude Code](https://code.claude.com/docs/en/overview) cite MCP parmi les moyens de l'étendre, et l'[accueil de la documentation MCP](https://modelcontextprotocol.io) renvoie vers le reste. Pour des outils gratuits avec lesquels t'exercer, vois les meilleurs outils d'IA gratuits.

**Quand ce conseil ne s'applique pas :** si tu veux seulement des serveurs prêts à l'emploi, tu n'as pas besoin d'en écrire un. Et un serveur stdio sur ton ordinateur portable est un montage d'apprentissage ; un serveur distant partagé demande une authentification, une journalisation et une revue qui dépassent largement cette checklist.

Avant de donner un nouveau pouvoir à un assistant, lis la [checklist des agents IA](@res:agents), qui t'aide à décider ce qu'un agent peut faire, ce qui nécessite une approbation et ce qui doit rester interdit.

## À retenir

- Un serveur MCP est un petit programme qui expose des outils, des ressources ou des prompts à une application d'IA via un client.
- Commence avec un outil en lecture seule et une connexion stdio locale.
- Des noms et des descriptions clairs sont ce qui permet au modèle d'utiliser correctement ton outil.
- Teste avec un outil de développement avant d'impliquer un assistant, et suis le guide officiel pour le code actuel.
- Applique le moindre privilège, garde les approbations actives et traite toute entrée comme non fiable.

## Questions fréquentes

### Qu'est-ce qu'un serveur MCP ?

C'est un programme qui met des outils, des données ou des modèles de prompt à disposition d'applications d'IA via le Model Context Protocol. L'application se connecte par un client, découvre ce que propose le serveur et peut l'appeler quand c'est pertinent.

### Faut-il savoir coder pour créer un serveur MCP ?

Oui, construire ton propre serveur demande de programmer. Utiliser des serveurs prêts à l'emploi peut ne demander qu'une configuration dans les réglages d'une application. Dans les deux cas, lis d'abord ce à quoi le serveur peut accéder.

### Quelle différence entre un serveur MCP local et distant ?

Un serveur local tourne sur ta propre machine, généralement via le transport stdio. Un serveur distant tourne sur un réseau et s'atteint par Streamable HTTP, le plus souvent avec authentification. Aucun n'est automatiquement plus sûr : juge chacun selon qui le fait tourner et ce qu'il peut atteindre.

### Quelles applications d'IA peuvent utiliser des serveurs MCP ?

MCP est un standard ouvert, et la documentation officielle cite plusieurs hôtes, dont Claude Desktop et Claude Code. La prise en charge varie selon l'application et la version, consulte donc la documentation de la tienne.

### Est-il sûr de connecter un serveur MCP à mon assistant ?

Ça peut l'être si tu limites les accès, utilises des serveurs de sources fiables et gardes les approbations actives. Le risque vient de ce que le serveur peut faire et du contenu que lit le modèle, pas du protocole seul.
