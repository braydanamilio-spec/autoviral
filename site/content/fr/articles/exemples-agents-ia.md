---
id: ai-agents-examples
title: Exemples d'agents IA : 3 utiles et 1 à éviter
description: Des exemples concrets d'agents IA pour les corvées du quotidien, leur fonctionnement étape par étape et pourquoi une idée populaire est à proscrire.
date: 2027-01-05
publish_at: 2027-01-05T10:00
order: 115
category: agents-tools
tags: agents IA|exemples|automatisation
tagkeys: ai-agents|examples|automation
flow: Choisir une corvée>Donner des outils>Fixer des limites>Relire la sortie>Élargir lentement
glance: Idéal pour=les corvées répétables|Risque clé=trop d'autonomie|Commencer par=un outil, en lecture seule
anchors: exemples d'agents IA|agents IA exemples|petits agents IA|agents IA concrets
sources: Building effective agents (Anthropic)|https://www.anthropic.com/research/building-effective-agents;;Model Context Protocol|https://modelcontextprotocol.io;;Human-in-the-loop for AI tool calls (n8n docs)|https://docs.n8n.io/advanced-ai/human-in-the-loop-tools;;Claude Code overview|https://code.claude.com/docs/en/overview
related: agents, mcp, agent-skills, mcp-server-tutorial, n8n-tutorial-beginners
level: Débutant
verified: 2026-12-02
value: Une règle pour choisir entre workflow et agent, un contrat d'agent en lecture seule à copier avec la règle UNKNOWN et un test des erreurs assurées réalisable en un après-midi.
format: story-case
opening: question
approved: 2026-12-05 owner standing rule 2026-12-04: web articles publish when QA passes; translation reviewed by a separate AI agent (owner decision 2026-12-05 relayed by coordinating session: no native review)
---

Laquelle de tes corvées hebdomadaires un agent IA pourrait-il reprendre dès aujourd'hui, et laquelle regretterais-tu de lui confier ? La plupart des **exemples d'agents IA** en ligne ne répondent qu'à la première moitié. Cet article répond aux deux, à partir d'un scénario puis d'une analyse simple qui explique ce résultat.

Si tu veux d'abord les définitions, lis notre [guide des agents IA en langage clair](@guide:agents) puis reviens. En bref, d'après le texte d'ingénierie d'Anthropic sur [la construction d'agents efficaces](https://www.anthropic.com/research/building-effective-agents) : les workflows suivent des chemins que tu as écrits à l'avance, tandis que les agents décident de leurs propres étapes. Le même article conseille de commencer par la solution la plus simple qui fonctionne et de n'ajouter de l'autonomie que lorsqu'elle aide clairement.

## Le scénario (illustratif)

C'est un cas inventé, pas quelque chose que nous avons mesuré. La propriétaire d'un petit studio de design, appelons-la Mara, a quatre idées d'agent :

1. Classer les reçus de la semaine dans un tableur.
2. Transformer des notes de réunion éparses en liste de tâches.
3. Vérifier les liens cassés dans un dossier de brouillons.
4. Répondre seul à chaque e-mail entrant des clients.

Trois d'entre elles font de bons petits agents. Une ne devrait jamais être construite comme elle l'imagine. Tout ce qui suit est l'analyse de cette séparation, plus ce que tu peux copier.

## Analyse 1 : ce que partagent les trois bonnes idées

Place les quatre idées côte à côte et le schéma saute aux yeux.

| Idée | Entrée | Risque en cas d'erreur | Verdict |
| --- | --- | --- | --- |
| Trieur de reçus | Des fichiers que tu contrôles | Un mauvais chiffre dans une feuille | Bon premier agent |
| Des notes aux tâches | Ton propre texte | Tâche oubliée ou inventée | Bien, avec citations de la source |
| Vérificateur de liens | Tes brouillons | Du temps perdu | Bien, à garder en lecture seule |
| Réponse automatique aux clients | Des messages extérieurs | Confiance perdue, fuite de données | À éviter, brouillons seulement |

Chaque agent qui passe le test a les quatre mêmes éléments : un objectif en une phrase simple, une courte liste d'outils, des limites sur ce qu'il peut toucher et un point de contrôle humain avant toute action irréversible. Les trois idées sûres lisent aussi ton propre contenu et écrivent à un endroit que tu consulteras avant tout le monde.

## Analyse 2 : comment chaque agent sûr est construit

**Trieur de reçus.** Il lit chaque fichier d'un dossier dédié, extrait la date, le fournisseur, le montant et une catégorie proposée, et écrit une ligne par reçu. Donne-lui accès à ce seul dossier, un jeu fixe de colonnes et une colonne « à vérifier » qu'il remplit dès qu'un champ est douteux. Il échoue sur les photos floues, les devises inhabituelles et les totaux incluant un pourboire, car un modèle peut deviner au lieu d'avouer son doute. Le remède est une règle : si une valeur est illisible, écrire UNKNOWN et ne jamais estimer. Notre article sur [les hallucinations de l'IA](@guide:hallucination) explique pourquoi cette règle compte.

**Des notes aux tâches.** Il transforme une transcription en actions, avec un responsable et une échéance seulement quand ils ont réellement été énoncés. C'est un bon premier agent, car l'entrée est un texte que tu as déjà et la sortie se compare facilement à la source. Fais-lui citer la phrase d'où vient chaque tâche, marquer « non précisé » les responsables non mentionnés, et, au début, transmets toi-même les tâches à tes coéquipiers. Pour les longues transcriptions, le guide de la [fenêtre de contexte](@guide:context) explique quand découper l'entrée.

**Vérificateur de liens et de fichiers.** Il ouvre un dossier de brouillons, trouve chaque lien, teste s'il répond et signale ceux qui sont cassés. Des outils comme [Claude Code](@guide:claude-code) sont conçus pour cette boucle lire, exécuter et rendre compte, et la [présentation officielle de Claude Code](https://code.claude.com/docs/en/overview) décrit comment il travaille avec les fichiers et les commandes sur ta machine. Celui-ci enseigne l'idée de sécurité principale : commence en lecture seule. Laisse-le d'abord rapporter, puis proposer des modifications, et relis un *diff* avant d'accepter quoi que ce soit.

## Analyse 3 : pourquoi la quatrième idée échoue

Un agent qui lit chaque message client et répond seul cumule d'un coup les trois propriétés les plus risquées :

- **Des actions irréversibles** : un e-mail envoyé ne peut pas être rappelé.
- **Une entrée ouverte** : les clients peuvent écrire n'importe quoi, y compris un texte qui cherche à orienter le modèle.
- **De forts enjeux** : un mauvais prix, une mauvaise promesse ou un mauvais ton peuvent abîmer une relation.

L'injection de prompt est une vraie préoccupation dès qu'un agent lit un texte non fiable et peut agir en conséquence. Notre guide pour [utiliser l'IA en sécurité](@guide:safety) l'aborde. La meilleure conception rédige les réponses dans ton dossier de brouillons, signale les messages urgents et attend que tu appuies sur envoyer. La documentation de n8n décrit ce schéma comme une [validation humaine des appels d'outils par l'IA](https://docs.n8n.io/advanced-ai/human-in-the-loop-tools) (*human-in-the-loop*) : une personne approuve ou refuse un appel d'outil précis, via des canaux comme Slack, Gmail ou Telegram, avant son exécution.

## Pour aller plus loin : workflow ou agent, et un contrat à coller

La plupart des corvées n'ont pas besoin d'un agent en roue libre. Applique cette règle empirique, qui suit la distinction du texte d'Anthropic.

| Si les étapes sont... | Construis un... | Pourquoi |
| --- | --- | --- |
| Toujours dans le même ordre (lire le fichier, extraire, écrire la ligne) | Workflow fixe avec un seul appel au modèle à l'intérieur | Moins cher, reproductible, facile à déboguer |
| Même objectif, mais le chemin dépend de ce qu'il trouve | Agent avec une courte liste d'outils et un plafond d'étapes | La souplesse vaut le coût et la variabilité en plus |
| Touchent à l'argent, aux clients ou à la suppression | Workflow ou agent qui ne fait que rédiger, plus une étape d'approbation | Une mauvaise action ne s'annule pas |

Voici un contrat réutilisable pour le trieur de reçus. Colle-le comme prompt système et remplace les parties entre chevrons.

```text
Objectif : lis chaque reçu de <DOSSIER> et produis une ligne CSV.
Colonnes : date (YYYY-MM-DD), vendor, total, currency, category, needs_review.
Règles :
- Utilise uniquement le contenu des fichiers. N'estime et ne déduis jamais.
- Si une valeur est illisible ou absente, écris UNKNOWN et mets needs_review=yes.
- Ne déplace, ne renomme et ne supprime aucun fichier.
- Arrête-toi après <20> fichiers et indique combien de lignes tu as écrites.
```

Des pièges qui reviennent sans cesse :

- **Aucun plafond d'étapes.** Un agent qui boucle sur un outil en échec peut brûler du temps et de la consommation payante. Fixe un nombre maximal d'étapes.
- **Des outils larges « au cas où ».** Chaque outil en plus est une surface d'attaque en plus.
- **Croire la ligne de résumé.** « Tout est fait » est une affirmation, pas une preuve. Vérifie au hasard des lignes en les comparant aux originaux.
- **Du texte non fiable à côté d'outils puissants.** E-mails, pages web et documents partagés peuvent contenir des instructions destinées au modèle. Ne mets jamais un contenu que tu ne contrôles pas dans le même agent qu'un outil d'envoi, de suppression ou de paiement.

**Quand ce conseil ne s'applique pas :** Si une tâche est purement déterministe, comme renommer des fichiers selon un modèle fixe, un script ordinaire est plus sûr que n'importe quel agent. Et dans les contextes réglementés comme la paie ou les dossiers médicaux, la politique de ton organisation prime sur tout conseil donné ici.

## Donner ses outils à un agent

Les agents deviennent plus utiles quand ils accèdent à de vrais systèmes, et les standards aident. Le [Model Context Protocol](https://modelcontextprotocol.io) est un standard ouvert pour relier les applications d'IA à des outils et à des données ; notre explication de [MCP](@guide:mcp) montre comment les serveurs exposent des actions, et le [tutoriel serveur MCP](@guide:mcp-server-tutorial) guide la construction d'un serveur. Si tu préfères un éditeur visuel, [n8n pour débutants](@guide:n8n-tutorial-beginners) relie un modèle à des applications avec peu de code. Quelle que soit la voie choisie :

1. Accorde l'accès minimal nécessaire, idéalement en lecture seule.
2. Utilise un compte ou un token séparé aux permissions étroites.
3. Journalise chaque action pour voir ce qui s'est passé.
4. Garde une étape d'approbation humaine avant tout ce qui envoie, supprime ou paie.

Les listes d'outils et les fonctions changent souvent : vérifie la documentation actuelle de chaque produit avant de compter sur une capacité.

## Teste avant de faire confiance

Lance l'agent dix fois sur de vrais exemples dont tu connais déjà les réponses. Compte combien de fois il a eu raison, combien de fois il a dit « pas sûr » et combien de fois il s'est trompé avec assurance. C'est le dernier chiffre qui compte : un total faux annoncé avec assurance fait plus de mal que dix cellules UNKNOWN honnêtes. Note aussi ce que te coûte la supervision. Un agent qui fait gagner dix minutes mais exige dix minutes de contrôle n'est pas encore un gain. Pour transformer un objectif vague en consignes précises, le [guide d'écriture des prompts](@guide:prompts) aide ; c'est l'essentiel du travail d'un bon agent.

Prêt à concevoir le tien ? Récupère notre [checklist gratuite de conception d'agent](@res:agents) et passe en revue l'objectif, les outils, les limites et les points de relecture avant de construire quoi que ce soit.

## À retenir

- Les bons petits agents ont un objectif clair, peu d'outils et des limites fermes.
- Commence en lecture seule, puis autorise les brouillons, puis les actions, dans cet ordre.
- Garde une approbation humaine avant d'envoyer, de supprimer ou de payer.
- Demande à l'agent de dire « inconnu » au lieu de deviner, et vérifie avec les sources.
- Renonce aux réponses entièrement autonomes aux messages extérieurs ; rédige puis relis.
- Mesure les erreurs assurées, pas seulement la précision moyenne.

## Questions fréquentes

### Quels sont des exemples simples d'agents IA ?

Par exemple un trieur de reçus qui remplit un tableur, un outil qui transforme des notes de réunion en tâches avec les sources citées, et un vérificateur qui trouve les liens cassés d'un dossier de brouillons. Chacun a un objectif, un accès limité et un moyen simple de vérifier le résultat.

### Un chatbot est-il la même chose qu'un agent IA ?

Pas tout à fait. Un chatbot répond à un prompt, tandis qu'un agent peut enchaîner plusieurs étapes vers un objectif, utiliser des outils et réagir aux résultats. Beaucoup de produits mêlent les deux : regarde si le système peut agir seul, et pas seulement parler.

### Puis-je créer un agent IA sans coder ?

Souvent oui. Des outils d'automatisation visuelle comme n8n permettent de relier un modèle à des applications et d'ajouter des étapes d'approbation avec peu ou pas de code. Pour des travaux plus souples, tu voudras peut-être un jour apprendre un peu de script, mais on apprend déjà beaucoup avec des outils sans code.

### Les agents IA sont-ils sûrs avec mes comptes ?

Ils peuvent l'être, si tu limites ce qu'ils atteignent. Utilise des permissions étroites, des tokens séparés, un accès en lecture seule quand c'est possible et une approbation humaine pour les actions sensibles. Ne donne jamais à un agent ton identifiant administrateur principal.

### Quel agent IA un débutant devrait-il construire en premier ?

Choisis une corvée en lecture seule sur des fichiers que tu contrôles, comme résumer des notes en tâches ou lister les liens cassés. L'entrée est à toi, la sortie est facile à vérifier et une erreur coûte peu. N'ajoute de la puissance qu'après qu'il a prouvé sa fiabilité.
