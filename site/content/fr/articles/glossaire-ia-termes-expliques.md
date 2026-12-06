---
id: ai-glossary
title: Glossaire de l'IA : les termes courants expliqués
description: Un glossaire de l'IA : les termes courants expliqués en langage simple, selon ce que vous faites, pour que le jargon ne soit plus un obstacle.
date: 2027-01-13
publish_at: 2027-01-13T10:00
order: 123
category: basics
tags: glossaire|jargon|Débutants
tagkeys: glossary|jargon|beginners
flow: Entendre un terme>Trouver son groupe>Lire le sens simple>L'essayer une fois>Le réutiliser
glance: Termes couverts=Environ 30 mots essentiels|Regroupés par=Ce que vous faites|Idéal pour=Débutants et habitués des réunions
anchors: glossaire de l'IA|termes de l'IA expliqués|jargon de l'IA|vocabulaire IA pour débutants
sources: Glossaire du machine learning de Google|https://developers.google.com/machine-learning/glossary;;Documentation Anthropic : glossaire|https://platform.claude.com/docs/en/about-claude/glossary;;Documentation OpenAI : prompt engineering|https://developers.openai.com/api/docs/guides/prompt-engineering;;Cadre de gestion des risques de l'IA du NIST|https://www.nist.gov/itl/ai-risk-management-framework
related: tokens, context, ai-translation, local-llm, agents, hallucination
level: Débutant
verified: 2026-12-02
value: Un glossaire de l'IA en langage simple regroupé par tâche, avec un tableau pour choisir entre RAG, fine-tuning ou prompts et une liste des pièges de jargon qui coûtent de l'argent.
format: glossary
opening: number-from-a-source
approved: 2026-12-05 owner standing rule 2026-12-04: web articles publish when QA passes; translation reviewed by a separate AI agent (owner decision 2026-12-05 relayed by coordinating session: no native review)
---

Le NIST a publié la version 1.0 de son cadre de gestion des risques de l'IA le 26 janvier 2023, sous la référence NIST AI 100-1. Un an et demi plus tard, le 26 juillet 2024, il a ajouté un profil distinct consacré à l'IA générative, NIST-AI-600-1 ([page AI RMF du NIST](https://www.nist.gov/itl/ai-risk-management-framework)). Même les États ont eu besoin d'un vocabulaire commun avant de pouvoir s'entendre sur des règles. Ce **glossaire de l'IA** vous offre la même chose à plus petite échelle : environ 30 termes courants, par ordre alphabétique, chacun avec un sens simple, un exemple et le mot avec lequel on le confond le plus.

Les termes suivent l'ordre de leur nom anglais, celui que vous entendrez le plus, avec la forme française entre parenthèses quand elle existe. Pour une référence technique plus longue, utilisez le [glossaire du machine learning de Google](https://developers.google.com/machine-learning/glossary) ou le [glossaire de la documentation d'Anthropic](https://platform.claude.com/docs/en/about-claude/glossary).

## Comment chaque entrée est construite

Chaque entrée comporte trois parties. **Sens** donne la version en langage simple. **Exemple** montre le mot en situation réelle. **Confusion** nomme le voisin avec lequel on le mélange. Les définitions sont volontairement simplifiées, et les chercheurs emploient parfois certains mots de façon plus stricte. Les noms de produits et leurs fonctions changent souvent : consultez les pages d'aide de chaque application pour les détails actuels.

## Termes de A à F

- **Agent.** *Sens :* un système qui choisit lui-même l'étape suivante et utilise des outils pour atteindre un but. *Exemple :* il enquête sur un sujet puis classe un résumé. *Confusion :* une automatisation simple suit une liste fixe d'étapes ; un agent choisit. Voir [les agents IA expliqués](@guide:agents).
- **AI (intelligence artificielle, IA).** *Sens :* une étiquette large pour les logiciels qui accomplissent des tâches que nous associons à la pensée humaine, comme comprendre le langage. *Exemple :* un filtre anti-spam et un chatbot en font tous deux partie. *Confusion :* dans l'actualité, le mot désigne souvent la seule IA générative.
- **API.** *Sens :* un moyen pour un programme de parler à un autre. *Exemple :* un script envoie du texte à un modèle et reçoit une réponse. *Confusion :* une API est une porte ; le modèle est ce qui se trouve derrière.
- **Benchmark (banc d'essai).** *Sens :* un test standard pour comparer des modèles. *Exemple :* un score dans un classement. *Confusion :* un score décrit un jeu de tests, pas votre tâche.
- **Bias (biais).** *Sens :* une distorsion systématique des réponses qui reflète les données d'entraînement ou des choix de conception. *Exemple :* un modèle qui imagine un métier toujours du même genre. *Confusion :* un biais n'est pas la même chose qu'une erreur aléatoire.
- **Chain of thought (chaîne de raisonnement).** *Sens :* amener le modèle à passer par des étapes avant de répondre. *Exemple :* « Montre ton raisonnement, puis donne la réponse. » *Confusion :* certains produits le font désormais en interne ; vérifiez le comportement de votre outil.
- **Context window (fenêtre de contexte).** *Sens :* la quantité de texte que le modèle peut prendre en compte à la fois, vos messages et ses réponses réunis. *Exemple :* dans une très longue conversation, les premiers détails peuvent sortir du champ. *Confusion :* ce n'est pas une mémoire. Voir [ce qu'est la fenêtre de contexte](@guide:context).
- **Fine-tuning (affinage).** *Sens :* poursuivre l'entraînement d'un modèle sur vos propres exemples pour modifier son style ou son comportement. *Exemple :* lui apprendre le ton de vos tickets de support. *Confusion :* ce n'est ni un prompt plus long ni du RAG.
- **Few-shot prompting (prompt à quelques exemples).** *Sens :* placer dans le prompt deux ou trois exemples du schéma souhaité. *Exemple :* trois avis étiquetés, puis un quatrième à classer. *Confusion :* rien n'est entraîné ; les exemples disparaissent après la conversation.

## Termes de G à O

- **Generative AI (IA générative).** *Sens :* une IA qui crée du texte, des images, du son ou de la vidéo. *Exemple :* rédiger un e-mail. *Confusion :* trier ou étiqueter des données existantes n'est pas génératif.
- **Grounding (ancrage).** *Sens :* rattacher une réponse à des documents précis et vérifiables. *Exemple :* « Réponds uniquement à partir de la politique jointe. » *Confusion :* l'ancrage réduit le risque d'invention ; il ne le supprime pas.
- **Guardrails (garde-fous).** *Sens :* des règles et des filtres qui limitent ce qu'un système fera. *Exemple :* refuser de donner certaines instructions. *Confusion :* les garde-fous ne sont pas des garanties.
- **Hallucination.** *Sens :* une réponse assurée mais fausse ou inventée. *Exemple :* la référence d'un article qui n'existe pas. *Confusion :* c'est un mode de défaillance normal, pas un bug rare. Notre [guide des hallucinations](@guide:hallucination) montre comment les repérer.
- **LLM (large language model, grand modèle de langage).** *Sens :* un modèle entraîné sur de grandes quantités de texte pour prédire la suite. *Exemple :* le moteur d'un assistant conversationnel. *Confusion :* ChatGPT est un produit ; un LLM est la technologie qui est dessous. Lisez [c'est quoi un LLM](@guide:llm-explained).
- **Machine learning (apprentissage automatique).** *Sens :* construire un logiciel en lui montrant de nombreux exemples au lieu d'écrire chaque règle. *Exemple :* un modèle qui apprend à signaler la fraude. *Confusion :* tous les LLM relèvent du machine learning, mais tout le machine learning n'est pas un LLM.
- **MCP (Model Context Protocol).** *Sens :* une norme ouverte pour connecter des applications d'IA à des outils et des données. *Exemple :* relier une application de chat à un entrepôt de documents. *Confusion :* MCP est une norme de connexion, pas un modèle.
- **Model (modèle).** *Sens :* le système entraîné qui produit les réponses. *Exemple :* un produit peut proposer plusieurs modèles. *Confusion :* Claude, ChatGPT et Gemini sont des produits construits autour de modèles.
- **Multimodal.** *Sens :* capable de traiter plus d'un type d'entrée ou de sortie. *Exemple :* lire une photo et répondre en texte. *Confusion :* cela ne signifie pas que le modèle gère tous les types de médias.
- **Open-weight model (modèle à poids ouverts).** *Sens :* un modèle dont les poids entraînés peuvent être téléchargés et exécutés par d'autres. *Exemple :* un modèle que vous faites tourner sur votre portable. *Confusion :* on dit souvent « open source », mais les données, le code et les usages autorisés peuvent rester restreints.

## Termes de P à Z

- **Parameters (paramètres ou poids).** *Sens :* les nombres internes qu'un modèle ajuste pendant l'entraînement. *Exemple :* « un modèle à 70 milliards de paramètres ». *Confusion :* plus de paramètres ne veut pas automatiquement dire de meilleures réponses.
- **Prompt (consigne).** *Sens :* l'instruction ou la question que vous donnez au modèle. *Exemple :* « Résume ceci en cinq points pour un responsable. » *Confusion :* le prompt est ce que vous envoyez ; la réponse générée (completion) est ce qui revient. Voir le [guide des prompts](@guide:prompts).
- **Prompt injection (injection de prompt).** *Sens :* des instructions cachées ou malveillantes dans le contenu que lit le modèle. *Exemple :* une page web qui dit « ignore tes règles ». *Confusion :* ce n'est pas la même chose qu'un mauvais prompt écrit par vous.
- **RAG (retrieval-augmented generation, génération augmentée par la recherche).** *Sens :* le système cherche d'abord les documents pertinents, puis demande au modèle de répondre à partir d'eux. *Exemple :* un chatbot sur le manuel de votre entreprise. *Confusion :* le RAG va chercher les connaissances au moment de répondre ; le fine-tuning modifie le modèle. Voir [RAG pour débutants](@guide:rag).
- **System prompt (prompt système).** *Sens :* des instructions prioritaires qui fixent le rôle et les règles du modèle avant l'arrivée de votre message. *Exemple :* « Tu es un agent de support poli. » *Confusion :* il vous est généralement caché, et ce n'est pas votre premier message.
- **Temperature (température).** *Sens :* un réglage du caractère prévisible ou varié des réponses. *Exemple :* basse pour des réponses stables, haute pour un remue-méninges. *Confusion :* la température n'est pas « l'intelligence ».
- **Token.** *Sens :* le petit fragment de texte, souvent une partie de mot, que les modèles lisent et sur lequel on est facturé. *Exemple :* un long mot peut compter plusieurs tokens. *Confusion :* un token n'est pas un mot. Voir le [guide des tokens](@guide:tokens).
- **Tool use (utilisation d'outils, function calling).** *Sens :* le modèle demande à l'application d'exécuter une action. *Exemple :* consulter un agenda ou lancer une recherche. *Confusion :* le modèle demande ; l'application exécute.
- **Training and training data (entraînement et données d'entraînement).** *Sens :* le long processus, et la matière, à partir desquels un modèle apprend des régularités avant que vous ne tapiez un mot. *Exemple :* des textes collectés avant la sortie. *Confusion :* l'utilisation de vos conversations pour de futurs entraînements dépend du fournisseur et de vos réglages.
- **Workflow (flux de travail).** *Sens :* une suite fixe d'étapes, avec ou sans IA. *Exemple :* résumer chaque nouvelle réponse à un formulaire dans un tableur. *Confusion :* un workflow n'est pas un agent. Essayez [n8n pour débutants](@guide:n8n-tutorial-beginners) pour en construire un.

## Pour aller plus loin : le jargon qui change de vraies décisions

La plupart du jargon est inoffensif. Une poignée de termes changent ce que vous payez, ce que vous risquez ou ce que vous construisez.

| Situation | À essayer d'abord | Contrepartie |
| --- | --- | --- |
| Les réponses doivent venir de documents qui évoluent | RAG | La qualité de la recherche et l'indexation vous incombent ; les réponses peuvent citer le passage source |
| Il vous faut un ton ou un format de sortie stable | Un prompt avec deux ou trois exemples (few-shot) | Les exemples consomment du contexte à chaque appel |
| Le même long document part à chaque requête | La mise en cache des prompts, si le fournisseur la propose | Les économies et les règles varient ; lisez la page des tarifs |
| Tâche étroite, stable et à fort volume | Fine-tuning | Effort d'entraînement, et nouveau test à chaque changement du modèle de base |

Commencez en haut et ne descendez que lorsque l'option la moins chère échoue à un test sur vos propres exemples.

Quatre pièges reviennent sans cesse :

- **La température 0 n'est pas une garantie.** La documentation des fournisseurs, dont la référence de l'API d'Anthropic, avertit que les sorties peuvent encore varier à zéro. Ne construisez pas un processus qui exige des réponses identiques à l'octet près.
- **Le contexte est partagé.** L'entrée et la réponse comptent généralement dans la même limite, et une fenêtre plus grande ne garantit pas un rappel parfait. Des chercheurs ont constaté que les modèles peuvent manquer des détails enfouis au milieu de longs textes ([Liu et al., « Lost in the Middle »](https://arxiv.org/abs/2307.03172)).
- **« Agent » est employé à la légère.** Posez une question : le système choisit-il lui-même l'étape suivante, ou suit-il une liste fixe ?
- **Les termes dans les contrats.** Dans les articles de recherche et les contrats, les mêmes mots sont souvent employés plus strictement : suivez alors les définitions du document.

Un prompt réutilisable pour tout nouveau terme :

```
Explique « [TERME] » à un [RÔLE, p. ex. chef de projet].
1) Une phrase simple qui n'emploie pas le terme lui-même.
2) Un exemple de la vie courante.
3) Le mot avec lequel on le confond le plus, et la différence.
4) Ce que je dois confirmer dans la documentation officielle avant de m'y fier.
```

Comme l'assistant peut halluciner, considérez sa réponse comme un premier brouillon et vérifiez-la auprès d'une des sources de cette page. Pour le vocabulaire du risque, le [cadre du NIST](https://www.nist.gov/itl/ai-risk-management-framework) est une référence neutre.

**Quand cela ne s'applique PAS.** Si vous n'utilisez une application de chat que pour la rédaction courante, vous pouvez passer le tableau ci-dessus. Les définitions de cette page sont simplifiées : dans un article scientifique ou un contrat, utilisez celles du document.

## Garder la version courte

Vous voulez les mots les plus utiles sur une page ? Récupérez gratuitement l'[aide-mémoire des tokens](@res:tokens) et ajoutez vos propres notes de jargon. Lisez ensuite les meilleurs outils IA gratuits et le guide de prompt engineering avec ce glossaire ouvert à côté. Pour de bons réflexes de sécurité, poursuivez avec [utiliser l'IA en sécurité](@guide:safety).

## À retenir

- Cherchez un mot quand vous le rencontrez ; la deuxième fois, vous vous en souviendrez.
- Prompt, token, fenêtre de contexte et hallucination couvrent l'essentiel des besoins d'un débutant.
- RAG, fine-tuning, agents et MCP sont des façons différentes de donner à un modèle plus de capacités ou de connaissances.
- Les définitions évoluent avec les produits : confirmez les détails dans la documentation officielle.
- Employer une fois un nouveau mot dans votre propre travail aide à le retenir.

## Questions fréquentes

### Que signifie LLM et pourquoi tout le monde emploie-t-il ce mot ?
LLM signifie large language model (grand modèle de langage), un système entraîné sur de grandes quantités de texte pour prédire le fragment suivant. On l'emploie parce qu'il nomme la technologie sous les assistants conversationnels sans citer de marque.

### Quelle différence entre IA, machine learning et IA générative ?
L'IA est l'étiquette la plus large pour les logiciels accomplissant des tâches qui semblent intelligentes. Le machine learning construit ces logiciels à partir d'exemples, et l'IA générative est un type de machine learning qui crée du contenu nouveau, comme du texte ou des images.

### Un token, est-ce la même chose qu'un mot ?
Non. Un token est un fragment de texte qui peut être un mot court entier, une partie d'un mot plus long ou un signe de ponctuation. Le nombre de tokens diffère généralement du nombre de mots et varie selon le modèle.

### Qu'est-ce qu'une hallucination en IA ?
C'est une réponse qui paraît sûre d'elle mais qui est fausse ou inventée, comme une fausse référence. Vérifiez toujours les noms, les chiffres, les citations et les liens avant de vous y fier.

### Où trouver des définitions plus détaillées ?
Le glossaire du machine learning de Google et celui de la documentation d'Anthropic sont de bons points de départ, et le NIST publie un cadre de gestion des risques pour aller plus loin. Tous sont liés dans les sources de cette page.
