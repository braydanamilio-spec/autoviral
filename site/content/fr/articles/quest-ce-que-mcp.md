---
id: mcp
title: C'est quoi MCP (Model Context Protocol) ? Le guide
seo_title: C'est quoi MCP en IA ? Le Model Context Protocol expliqué
description: C'est quoi MCP en IA ? Un standard ouvert pour relier assistants et outils : clients, serveurs, ressources, prompts et bases de sécurité.
date: 2026-11-29
order: 12
related: agents, claude-code, rag
value: Un serveur MCP minimal à copier-coller, un tableau risques et parades fondé sur les principes de sécurité de la spécification et une checklist à passer avant d'installer un serveur tiers.
verified: 2026-12-02
format: explainer-deep
opening: mistake
sources: Introducing the Model Context Protocol (Anthropic, 25 nov. 2024)|https://www.anthropic.com/news/model-context-protocol;;Spécification MCP|https://modelcontextprotocol.io/specification/latest;;Build an MCP server (tutoriel officiel)|https://modelcontextprotocol.io/docs/develop/build-server;;OWASP Top 10 for LLM Applications|https://genai.owasp.org/llm-top-10/
---

La première erreur classique avec MCP ressemble à ça : tu trouves un serveur de fichiers, tu le pointes sur tout ton dossier personnel, tu désactives les demandes d'approbation « pour gagner des clics », et tu demandes à l'assistant de « faire le ménage ». Rien dans le protocole ne t'en empêche, car MCP est de la tuyauterie, pas un système de sécurité. Pour éviter cette erreur, il faut une image claire de ce qu'est MCP et de la place de chaque pièce. C'est ce que construit ce guide, en partant d'une analogie pour arriver aux détails du fil.

**MCP** signifie **Model Context Protocol**. C'est un standard ouvert qu'Anthropic a [présenté le 25 novembre 2024](https://www.anthropic.com/news/model-context-protocol) pour offrir aux applications d'IA une manière commune de se connecter à des outils et à des données. Depuis, de nombreuses autres entreprises et projets open source l'ont pris en charge.

## Une analogie : la prise universelle

Avant l'existence d'un standard partagé, chaque application d'IA avait besoin d'une intégration sur mesure pour chaque outil. Avec cinq applications et dix outils, cela pouvait faire jusqu'à cinquante connexions à développer et à maintenir. Imagine un ordinateur portable doté d'une prise différente pour chaque appareil que tu possèdes. MCP est la prise standard unique : tu enveloppes un outil une seule fois dans un **serveur** MCP, et toute application qui parle MCP peut s'y brancher. La [spécification](https://modelcontextprotocol.io/specification/latest) indique que les messages sont du JSON-RPC 2.0 et que la conception s'inspire du Language Server Protocol.

L'analogie a une limite à retenir : une prise transporte des données, rien de plus. Elle ne décide pas si l'appareil à l'autre bout est digne de confiance.

## Le schéma en mots

```
  TOI
   |  tu demandes, tu approuves ou tu refuses
   v
+--------------------------+        +-------------------+
| HÔTE (l'appli d'IA)      |        | MODÈLE            |
|  +--------------------+  | <----> | décide s'il       |
|  | CLIENT MCP         |  |        | utilise un outil  |
|  +---------+----------+  |        +-------------------+
+------------|-------------+
             |  messages JSON-RPC 2.0
             |  (local : stdio  |  distant : réseau)
             v
+--------------------------+
| SERVEUR MCP              |   expose : outils / ressources / prompts
|  enveloppe un système de |
|  fichiers, une base, un  |
|  agenda...               |
+--------------------------+
```

Le déroulement tient en cinq étapes. Tu configures un serveur dans ton application d'IA. L'application demande au serveur ce qu'il propose. Quand tu fais une demande, le modèle peut choisir d'appeler une capacité. L'application transmet cet appel au serveur et renvoie le résultat au modèle. Le modèle s'appuie dessus pour te répondre. Beaucoup d'applications te demandent d'approuver un appel avant son exécution : garde cette étape activée tant que tu ne comprends pas parfaitement ce que fait un serveur.

## Dans la boîte : les trois choses qu'un serveur propose

| Concept | Ce que c'est | Qui contrôle | Exemple simple |
| --- | --- | --- | --- |
| **Outils** (tools) | Des actions que le modèle peut demander d'exécuter | Le modèle propose, tu approuves | « Créer un événement d'agenda », « lancer une requête sur une base de données » |
| **Ressources** (resources) | Des données que l'application peut lire comme contexte | L'application ou l'utilisateur les sélectionne | Un fichier, un document, un enregistrement de base de données |
| **Prompts** | Des modèles de prompt réutilisables | L'utilisateur en choisit un | « Résume ce rapport selon un format standard » |

Règle simple : **les outils agissent, les ressources informent, les prompts donnent un point de départ.** Un serveur peut en proposer un seul ou les trois, et toutes les applications ne gèrent pas tous les concepts : consulte la documentation de celle que tu utilises.

Les serveurs tournent aussi à deux endroits. Les **serveurs locaux** s'exécutent sur ton ordinateur, souvent lancés par ton application, et peuvent atteindre tout ce que ton compte utilisateur peut atteindre. Les **serveurs distants** tournent sur internet, généralement exploités par un fournisseur : tu lui fais confiance pour tes demandes et tes données. Aucun des deux n'est automatiquement plus sûr. La bonne question : qui a écrit ce serveur, à quoi peut-il accéder et que fait-il de mes données ? Dans la pratique, MCP est une des façons dont un [agent IA](@guide:agents) obtient ses mains et ses yeux, des outils comme [Claude Code](@guide:claude-code) peuvent utiliser des serveurs pour étendre leurs capacités, et un serveur peut servir de passerelle par laquelle un assistant récupère des données, en complément du [RAG](@guide:rag).

## Un serveur minimal (Python, stdio)

Le [tutoriel officiel](https://modelcontextprotocol.io/docs/develop/build-server) installe `mcp[cli]` avec `uv`, exige Python 3.10 ou supérieur et demande d'utiliser le SDK Python 2.0.0 ou plus récent. Les noms de classes du SDK ont changé d'une version à l'autre : **vérifie la doc actuelle** avant de copier. Chaque description d'outil occupe aussi de la place dans la [fenêtre de contexte](@guide:context) du modèle.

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

Deux détails montrent comment les pièces s'emboîtent. La docstring devient la description d'outil que le modèle lit, ce qui explique pourquoi la spécification traite les descriptions comme une entrée non fiable venant d'un serveur non fiable. Et le tutoriel avertit qu'un serveur stdio ne doit jamais écrire sur la sortie standard (donc pas de `print()`), car cela corrompt les messages JSON-RPC. Écris tes logs sur stderr.

## Là où l'analogie casse : les rouages de la sécurité

Les [principes de sécurité de la spécification](https://modelcontextprotocol.io/specification/latest) disent que l'utilisateur doit consentir avant que des données soient partagées ou qu'un outil soit appelé, que les outils représentent de l'exécution de code arbitraire, et que les descriptions d'outils doivent être traitées comme non fiables sauf si le serveur l'est. Le protocole ne peut pas l'imposer lui-même : c'est à l'application hôte, et à toi, de le faire. Les réflexes généraux sont dans notre guide pour [utiliser l'IA en sécurité](@guide:safety).

| Risque | Exemple | Parade |
| --- | --- | --- |
| Périmètre trop large | Serveur de fichiers pointé sur tout ton disque | Un seul dossier, en lecture seule |
| Texte d'outil non fiable | Une description ou un résultat contenant des instructions cachées | Sources de confiance uniquement, approbations actives |
| Injection de prompt via le contenu | Une page web lue par l'assistant | Ne pas combiner entrée non fiable, données privées et outils d'envoi |
| Autonomie excessive | Un outil qui peut supprimer ou payer | Séparer outils de lecture et d'écriture, exiger une confirmation |
| Secrets divulgués | Un jeton dans une config que tu partages | Variables d'environnement, jetons étroits et de courte durée |

L'**injection de prompt**, c'est du texte lu par le modèle, dans une page web, un e-mail ou un document, qui contient des instructions cherchant à lui faire faire ce que tu n'as pas demandé. Ces risques correspondent à des entrées comme Prompt Injection et Excessive Agency dans le [OWASP Top 10 for LLM Applications](https://genai.owasp.org/llm-top-10/).

Avant d'installer un serveur tiers, réponds à cinq questions : qui le maintient, et peux-tu lire le code source ? Quelles permissions ou portées demande-t-il exactement ? Tourne-t-il en local avec tes droits d'utilisateur, ou à distance avec tes données qui quittent la machine ? Peux-tu commencer avec un compte jetable et un accès en lecture seule ? Sais-tu comment le désinstaller et révoquer son jeton ? Démarre ensuite petit : un cas d'usage peu risqué comme un dossier de notes non sensibles, un accès en lecture seule, l'approbation manuelle activée, des données de test sans importance, puis élargis étape par étape.

**Quand ce conseil ne s'applique pas :** si tu n'utilises que les connecteurs intégrés d'une application hébergée avec une politique gérée par un administrateur, une bonne partie de tout cela est déjà prise en charge, même si l'idée du moindre privilège reste valable. Et pour une tâche ponctuelle, un simple script ou un appel d'API peut être plus simple que MCP.

Tu prévois de donner des outils à un assistant ? Télécharge [la checklist gratuite de conception d'agent](@res:agents) et passe en revue objectif, outils, limites et points de contrôle avant de connecter quoi que ce soit.

## À retenir

- MCP est un standard ouvert, présenté par Anthropic fin 2024, pour relier des applications d'IA (clients) à des outils et des données (serveurs).
- Il remplace de nombreuses intégrations sur mesure par une seule façon commune de se connecter.
- Les serveurs peuvent proposer des outils (actions), des ressources (données) et des prompts (modèles).
- Les serveurs locaux tournent sur ta machine, les serveurs distants en ligne. Aucun n'est sûr par nature.
- Applique le moindre privilège, ne fais confiance qu'aux serveurs de confiance, surveille l'injection de prompt et garde les approbations actives.

## Sources

Dernière vérification : 2026-12-02.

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
