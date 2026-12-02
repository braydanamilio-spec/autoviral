---
id: mcp
title: C'est quoi MCP (Model Context Protocol) ? Le guide
seo_title: C'est quoi MCP en IA ? Le Model Context Protocol expliqué
description: C'est quoi MCP en IA ? Un standard ouvert pour relier assistants et outils : clients, serveurs, ressources, prompts et bases de sécurité.
date: 2026-11-29
order: 12
related: agents, claude-code, rag
value: A copy-paste minimal MCP server, a threat-to-mitigation table based on the spec's own security principles and a pre-install checklist for third-party servers.
verified: 2026-12-02
sources: Introducing the Model Context Protocol (Anthropic, 25 nov. 2024)|https://www.anthropic.com/news/model-context-protocol;;Spécification MCP|https://modelcontextprotocol.io/specification/latest;;Build an MCP server (tutoriel officiel)|https://modelcontextprotocol.io/docs/develop/build-server;;OWASP Top 10 for LLM Applications|https://genai.owasp.org/llm-top-10/
---

Si tu suis l'actualité de l'IA, tu as sûrement croisé les trois lettres **MCP** à côté de mots comme « connecteurs », « intégrations » et « agents ». Mais c'est quoi MCP, concrètement ? MCP signifie **Model Context Protocol**. C'est un standard ouvert qu'Anthropic a [présenté le 25 novembre 2024](https://www.anthropic.com/news/model-context-protocol) pour offrir aux applications d'IA une manière commune de se connecter à des outils et à des données. Depuis, de nombreuses autres entreprises et projets open source l'ont pris en charge.

Ce guide explique MCP sans jargon : quel problème il résout, comment s'articulent ses éléments, les trois concepts principaux, la différence entre serveurs locaux et distants, et les réflexes de sécurité à avoir avant de brancher quoi que ce soit.

## Le problème que MCP résout

Un modèle de langage seul ne peut travailler qu'avec le texte que tu lui donnes. Pour être utile dans le travail réel, il doit souvent sortir de sa bulle : lire un fichier, interroger une base de données, consulter un agenda, créer un ticket. Avant l'existence d'un standard partagé, chaque application d'IA nécessitait une intégration sur mesure pour chaque outil. Avec cinq applications et dix outils, cela pouvait faire jusqu'à cinquante connexions à développer et à maintenir.

MCP propose une « prise » commune. Un outil est enveloppé une seule fois dans un **serveur** MCP, et toute application d'IA qui parle MCP peut l'utiliser. La [spécification](https://modelcontextprotocol.io/specification/latest) décrit des messages JSON-RPC 2.0 échangés entre hôtes, clients et serveurs, et s'inspire du Language Server Protocol. Une analogie courante est celle du port universel : au lieu d'un câble différent pour chaque appareil, tu utilises un seul connecteur standard.

## L'architecture de base

MCP repose sur trois rôles :

- **L'hôte ou application cliente** : l'application d'IA que tu utilises, comme un assistant de chat, un outil de programmation ou un framework d'agents. Elle contient un **client** MCP qui dialogue avec les serveurs.
- **Le serveur** : un petit programme qui expose des capacités issues d'un outil ou d'une source de données, comme un système de fichiers, une base de données, un agenda ou un outil de suivi de projet.
- **Le modèle** : il décide, en fonction de ta demande, d'utiliser ou non ce que les serveurs proposent.

Le déroulement ressemble à ceci :

1. Tu connectes (configures) un serveur dans ton application d'IA.
2. L'application demande au serveur ce qu'il propose.
3. Quand tu fais une demande, le modèle peut choisir d'appeler une capacité.
4. L'application envoie cet appel au serveur et renvoie le résultat au modèle.
5. Le modèle s'appuie sur ce résultat pour te répondre.

Beaucoup d'applications te demandent d'approuver un appel avant son exécution. Garde cette étape d'approbation activée tant que tu ne comprends pas parfaitement ce que fait un serveur.

## Les trois concepts clés

Un serveur MCP peut proposer trois types d'éléments :

| Concept | Ce que c'est | Exemple simple |
| --- | --- | --- |
| **Outils** (tools) | Des actions que le modèle peut demander d'exécuter | « Créer un événement d'agenda », « lancer une requête sur une base de données » |
| **Ressources** (resources) | Des données que l'application peut lire comme contexte | Un fichier, un document, un enregistrement de base de données |
| **Prompts** | Des modèles de prompt réutilisables que l'utilisateur peut choisir | « Résume ce rapport selon un format standard » |

Une règle simple : **les outils agissent, les ressources informent, les prompts donnent un point de départ.** Un même serveur peut n'en proposer qu'un seul ou les trois. Toutes les applications d'IA ne prennent pas en charge tous les concepts : consulte la documentation de celle que tu utilises.

## Serveurs locaux et serveurs distants

Les serveurs peuvent tourner à deux endroits :

- **Les serveurs locaux** s'exécutent sur ton propre ordinateur, souvent lancés par ton application d'IA. Ils sont pratiques pour travailler avec tes fichiers ou tes outils locaux. Ils peuvent avoir accès à tout ce que ton compte utilisateur peut atteindre : sois donc attentif à ce qu'on les autorise à toucher.
- **Les serveurs distants** tournent sur internet, généralement exploités par un fournisseur de service. Tu t'y connectes via le réseau, souvent avec une connexion ou un écran d'autorisation. Ils sont pratiques pour les services en ligne, mais tu fais confiance à ce fournisseur pour tes demandes et tes données.

Aucun des deux n'est automatiquement plus sûr. La bonne question est : qui a écrit ce serveur, à quoi peut-il accéder et que fait-il de mes données ?

## Que peut-on faire avec MCP ?

Quelques exemples du quotidien de ce qu'un assistant compatible MCP pourrait faire, selon les serveurs que tu connectes :

- lire et résumer des fichiers d'un dossier choisi ;
- rechercher une information dans un site de documentation ;
- interroger une base de données en lecture seule ;
- créer ou mettre à jour des tâches dans un outil de gestion de projet ;
- aider un assistant de programmation à inspecter un dépôt.

MCP est l'une des façons dont un [agent IA](@guide:agents) obtient ses mains et ses yeux. Des outils comme [Claude Code](@guide:claude-code) peuvent utiliser des serveurs MCP pour étendre leurs capacités. Il complète aussi le [RAG](@guide:rag) : un serveur peut servir de passerelle par laquelle un assistant récupère des données pertinentes.

## Sécurité : la partie à ne pas sauter

Donner à une IA l'accès à des outils, c'est lui donner le pouvoir d'agir. Applique donc la même prudence qu'avec n'importe quel logiciel ayant accès à tes comptes (notre guide pour [utiliser l'IA en sécurité](@guide:safety) détaille les réflexes généraux).

### Applique le principe du moindre privilège

Accorde à chaque serveur le plus petit accès nécessaire. Préfère la lecture seule quand c'est possible. Limite un serveur de fichiers à un dossier, pas à tout ton disque. Utilise des comptes ou des jetons d'accès aux permissions étroites, et évite de connecter un compte administrateur principal.

### Ne fais confiance qu'aux serveurs de confiance

Un serveur est du code qui peut s'exécuter sur ta machine ou manipuler tes données. N'installe des serveurs que depuis des sources que tu connais, lis les permissions qu'ils demandent et consulte la documentation à jour du projet. Méfie-toi des paquets inconnus au nom accrocheur.

### Méfie-toi de l'injection de prompt

Le texte que le modèle lit peut contenir des instructions cachées, par exemple dans une page web, un e-mail ou un document. C'est ce qu'on appelle l'**injection de prompt** (prompt injection). Si un assistant lit du contenu non fiable tout en disposant d'outils puissants, un attaquant peut tenter de le piéger pour qu'il les utilise à mauvais escient. Réduis le risque en :

- gardant les demandes d'approbation actives pour les actions sensibles ;
- ne combinant pas contenu non fiable, accès à des données privées et possibilité de les envoyer à l'extérieur ;
- examinant ce que l'assistant prévoit de faire avant de l'autoriser.

### Protège tes secrets

Garde les clés et les jetons hors des prompts et des documents partagés. Utilise les options de configuration sécurisées que l'application ou le serveur fournit, et révoque les accès que tu n'utilises plus.

### Garde le tout bien rangé

Désactive les serveurs que tu n'utilises pas, passe en revue de temps en temps la liste de ceux qui sont connectés et consulte la documentation à jour du fournisseur pour les mises à jour et les avis de sécurité.

## Une façon prudente de démarrer

1. Choisis un cas d'usage peu risqué, comme lire un dossier de notes non sensibles.
2. Prends un serveur provenant d'une source que tu reconnais et lis sa documentation.
3. Accorde un accès en lecture seule, étroitement délimité.
4. Garde l'approbation manuelle activée.
5. Teste avec des données sans importance et observe ce que l'assistant demande de faire.
6. Élargis étape par étape, seulement si tu es à l'aise.

## Pour aller plus loin : un serveur minimal, le modèle de menaces et une checklist

MCP, c'est la tuyauterie ; les [agents IA](@guide:agents) en sont les utilisateurs. Voici la plus petite forme utile d'un serveur. Garde en tête que chaque description d'outil occupe de la place dans la [fenêtre de contexte](@guide:context) du modèle.

### Un serveur minimal (Python, stdio)

Le [tutoriel officiel](https://modelcontextprotocol.io/docs/develop/build-server) installe `mcp[cli]` avec `uv`, exige Python 3.10 ou supérieur et demande d'utiliser le SDK Python 2.0.0 ou plus récent. Les noms de classes du SDK ont changé d'une version à l'autre : **vérifie la doc actuelle** avant de copier.

```python
# Esquisse inspirée du tutoriel officiel. Les noms entre guillemets sont des exemples.
from mcp.server import MCPServer

mcp = MCPServer("notes-demo")          # nom du serveur affiché au client

@mcp.tool()
async def word_count(text: str) -> str:
    """Compte les mots d'un texte."""   # le modèle lit cette description
    return str(len(text.split()))

if __name__ == "__main__":
    mcp.run(transport="stdio")          # serveur local lancé par l'application d'IA
```

Le tutoriel avertit qu'un serveur stdio ne doit jamais écrire sur la sortie standard (donc pas de `print()`), car cela corrompt les messages JSON-RPC. Écris tes logs sur stderr.

### Menaces et parades

Les [principes de sécurité de la spécification](https://modelcontextprotocol.io/specification/latest) disent que l'utilisateur doit consentir avant que des données soient partagées ou qu'un outil soit appelé, que les outils représentent de l'exécution de code arbitraire, et que les descriptions d'outils doivent être traitées comme non fiables sauf si le serveur l'est. Le protocole ne peut pas l'imposer lui-même : c'est à l'application hôte, et à toi, de le faire.

| Risque | Exemple | Parade |
| --- | --- | --- |
| Périmètre trop large | Serveur de fichiers pointé sur tout ton disque | Un seul dossier, en lecture seule |
| Texte d'outil non fiable | Une description ou un résultat contenant des instructions cachées | Sources de confiance uniquement, approbations actives |
| Injection de prompt via le contenu | Une page web lue par l'assistant | Ne pas combiner entrée non fiable, données privées et outils d'envoi |
| Autonomie excessive | Un outil qui peut supprimer ou payer | Séparer outils de lecture et d'écriture, exiger une confirmation |
| Secrets divulgués | Un jeton dans une config que tu partages | Variables d'environnement, jetons étroits et de courte durée |

Ces risques correspondent à des entrées comme Prompt Injection et Excessive Agency dans le [OWASP Top 10 for LLM Applications](https://genai.owasp.org/llm-top-10/).

### Checklist avant d'installer un serveur tiers

1. Qui le maintient, et peux-tu lire le code source ?
2. Quelles permissions ou portées demande-t-il exactement ?
3. Tourne-t-il en local avec tes droits d'utilisateur, ou à distance avec tes données qui quittent la machine ?
4. Peux-tu commencer avec un compte jetable et un accès en lecture seule ?
5. Sais-tu comment le désinstaller et révoquer son jeton ?

**Quand ces conseils ne s'appliquent PAS :** si tu n'utilises que les connecteurs intégrés d'une application hébergée avec une politique gérée par un administrateur, une bonne partie de tout cela est déjà prise en charge, même si l'idée du moindre privilège reste valable. Et pour une tâche ponctuelle, un simple script ou un appel d'API peut être plus simple que MCP.

## À retenir

- MCP est un standard ouvert, présenté par Anthropic fin 2024, pour relier des applications d'IA (clients) à des outils et des données (serveurs).
- Il remplace de nombreuses intégrations sur mesure par une seule façon commune de se connecter.
- Les serveurs peuvent proposer des outils (actions), des ressources (données) et des prompts (modèles).
- Les serveurs locaux tournent sur ta machine, les serveurs distants en ligne. Aucun n'est sûr par nature.
- Applique le moindre privilège, ne fais confiance qu'aux serveurs de confiance, surveille l'injection de prompt et garde les approbations actives.

**Sources (vérifiées le 2026-12-02)**

- [Introducing the Model Context Protocol, Anthropic, 25 novembre 2024](https://www.anthropic.com/news/model-context-protocol)
- [Spécification MCP](https://modelcontextprotocol.io/specification/latest)
- [Build an MCP server, tutoriel officiel](https://modelcontextprotocol.io/docs/develop/build-server)
- [OWASP Top 10 for LLM Applications](https://genai.owasp.org/llm-top-10/)

## Questions fréquentes

### MCP est-il réservé à Claude ?

Non. Anthropic l'a introduit, mais c'est un standard ouvert que d'autres applications et outils d'IA peuvent prendre en charge. Consulte la documentation de chaque application pour savoir ce qu'elle gère.

### Faut-il savoir programmer pour utiliser MCP ?

Pas toujours. Beaucoup d'applications permettent d'ajouter des serveurs prêts à l'emploi via les réglages. Créer son propre serveur demande en revanche des compétences en programmation.

### Quelle différence entre MCP et une API ?

Une API est une interface spécifique à un service. MCP est un protocole commun qui permet aux applications d'IA de découvrir et d'utiliser les capacités de nombreux serveurs de façon cohérente, et un serveur enveloppe souvent une API en dessous.

### MCP est-il sûr ?

Le protocole est une manière de relier des éléments : la sécurité dépend donc des serveurs que tu choisis, des permissions que tu accordes et de tes réglages. Applique le moindre privilège et garde les approbations actives.

### Qu'est-ce que l'injection de prompt ?

C'est lorsque le texte lu par l'IA, comme une page web ou un e-mail, contient des instructions qui cherchent à lui faire faire quelque chose que tu n'as pas demandé. C'est une bonne raison d'être prudent avec des outils puissants et du contenu non fiable.
