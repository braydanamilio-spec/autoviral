---
id: gemini-beginner-guide
title: Guide Gemini pour débutants : commencer gratuitement
description: Guide Gemini pour débutants avec un compte gratuit : rédaction, fichiers, Gems et limites, plus des conseils honnêtes pour vérifier les réponses.
date: 2027-01-06
publish_at: 2027-01-06T10:00
order: 117
category: basics
tags: Gemini|Débutants|Outils gratuits
tagkeys: gemini|beginners|free-tools
flow: Se connecter>Essayer des tâches courantes>Ajouter des fichiers>Créer un Gem>Vérifier les réponses
glance: Idéal pour=La rédaction courante et les applications Google|Il faut=Un compte Google|Attention=Vérifier les faits et les limites
anchors: guide Gemini pour débutants|comment utiliser Gemini|Google Gemini pour débutants|Gemini pour les débutants
sources: Aide des applications Gemini|https://support.google.com/gemini/answer/13275745;;Utiliser les Gems dans les applications Gemini|https://support.google.com/gemini/answer/15146780;;Limites d'importation de fichiers dans Gemini|https://support.google.com/gemini/answer/14903178;;Cadre de gestion des risques liés à l'IA du NIST|https://www.nist.gov/itl/ai-risk-management-framework
related: compare, context, markdown-for-ai, best-free-ai-tools, chatgpt-vs-claude-coding
level: Débutant
verified: 2026-12-02
value: Une carte en langage clair des limites du compte gratuit Gemini et du passage des Gems aux skills, un prompt de question sur fichier à copier-coller et une routine de vérification des chiffres et des citations.
format: qa-interview
opening: definition-contrast
approved: 2026-12-05 owner standing rule 2026-12-04: web articles publish when QA passes; translation reviewed by a separate AI agent (owner decision 2026-12-05 relayed by coordinating session: no native review)
---

Gemini n'est ni un moteur de recherche ni une base de données de faits. C'est la famille de modèles d'IA de Google, et l'application Gemini est l'assistant de discussion construit dessus. Tu demandes, il écrit. Cette différence explique presque tout ce qui suit.

La suite prend la forme de questions et réponses, tirées de celles qu'un collègue sceptique pose avant de toucher à un nouvel outil. Les réponses sont volontairement courtes. Les fonctions et les limites changent, donc les pages d'aide de Google citées plus bas ont le dernier mot.

## Les bases

**Q : Que fait réellement Gemini ?**
D'après l'[aide des applications Gemini](https://support.google.com/gemini/answer/13275745) de Google, il aide à trouver des idées, à rédiger des plans et des e-mails, à résumer des sujets complexes et à organiser des projets. Tu tapes ou dictes une demande et il répond avec du texte, des plans, du code ou d'autres contenus.

**Q : À quel modèle est-ce que je parle ?**
La même page d'aide indique que Gemini choisit automatiquement un modèle pour chaque prompt, et que les utilisateurs connectés peuvent changer de modèle manuellement.

**Q : Alors, puis-je me fier à ce qu'il dit ?**
Pas les yeux fermés. Il prédit un texte utile au lieu de consulter des faits : il peut donc sembler sûr de lui et se tromper. La page d'aide de Google rappelle elle-même de vérifier les réponses et de ne pas s'y fier pour un avis professionnel.

**Q : Faut-il un compte ?**
Pour tout ce qui dépasse la simple discussion textuelle, oui. La page d'aide explique que sans connexion, l'usage se limite essentiellement aux conversations écrites, alors que l'importation de fichiers, les Gems, les anciennes discussions et la personnalisation demandent de se connecter. Les fonctions varient aussi selon le pays, l'âge et l'abonnement : ton écran peut donc différer des captures vues en ligne.

## Quoi essayer en premier

**Q : À quoi ressemble une première séance raisonnable ?**
Connecte-toi, choisis une tâche sans enjeu, par exemple réécrire un paragraphe de façon plus polie, lis la réponse, puis réponds par une correction comme « plus court, plus chaleureux, sans points d'exclamation ». La deuxième réponse est généralement meilleure. Dialoguer est la compétence principale.

**Q : Qu'est-ce qu'il fait bien ?**
Le travail sur du texte que tu peux vérifier toi-même : réécrire des e-mails et des publications, préparer des itinéraires ou des plannings de révision, expliquer une idée « comme si j'étais complètement novice », transformer des notes brutes en titres ou en listes à cocher, et proposer des noms ou des questions.

**Q : Pourquoi mes réponses sont-elles vagues ?**
Parce que la demande l'était. Compare :

| Prompt faible | Prompt plus solide |
| --- | --- |
| « Organise mon voyage » | « Organise un séjour tranquille de deux jours dans une ville côtière, budget moyen, sans conduire, avec une option en cas de pluie » |
| « Corrige cet e-mail » | « Réécris cet e-mail à mon propriétaire : poli, ferme, moins de 120 mots, garde les dates » |

Notre guide pour [mieux écrire ses prompts](@guide:prompts) explique pourquoi la précision l'emporte, et le guide d'ingénierie de prompts va plus loin.

## Fichiers et longs documents

**Q : Peut-il lire mon PDF ?**
Une fois connecté, utilise l'option « Add files » (ajouter des fichiers). Google indique les limites sur sa [page d'aide sur les limites de fichiers](https://support.google.com/gemini/answer/14903178). Lors de notre vérification du 2026-12-02, elle mentionnait jusqu'à 10 fichiers par prompt, jusqu'à 100 Mo par fichier pour la plupart des types et jusqu'à 2 Go par vidéo, ainsi que des durées maximales plus courtes pour l'audio et la vidéo avec l'offre de base et des limites d'usage glissantes sans chiffres publiés. Tout cela peut changer : lis donc cette page plutôt que de croire un article de blog, celui-ci compris.

**Q : Comment obtenir des réponses fiables à partir d'un fichier ?**
Pose d'abord une question étroite, par exemple « liste les échéances de ce document ». Demande-lui d'indiquer d'où vient chaque réponse. Pour les longs documents, travaille section par section, car même les modèles performants ont une mémoire de travail limitée ; notre explication sur la [fenêtre de contexte](@guide:context) dit pourquoi.

**Q : Peut-il produire des fichiers en retour ?**
La page d'aide indique que Gemini peut créer des fichiers dans plusieurs formats, comme Docs, Sheets, PDF, DOCX et CSV, et que la plupart peuvent être téléchargés ou exportés vers Google Drive. La disponibilité dépend de ton compte et de ton abonnement.

**Q : Y a-t-il des choses à ne pas importer ?**
Des secrets et les données privées d'autres personnes, sauf si tu as vérifié tes paramètres de confidentialité et les conditions d'utilisation.

## Les Gems, et le changement à connaître

**Q : Qu'est-ce qu'un Gem ?**
Google décrit les [Gems](https://support.google.com/gemini/answer/15146780) comme des versions personnalisées de Gemini que tu crées et enregistres pour des besoins précis. Sur ordinateur : ouvre Gemini, choisis Settings (paramètres), puis Gems, clique sur New Gem, ajoute un nom et des instructions, éventuellement des fichiers sous Knowledge, et enregistre.

**Q : Est-ce toujours ainsi que ça marche ?**
Peut-être pas. Lors de la vérification du 2026-12-02, la même page d'aide indiquait qu'à partir de novembre 2026, les Gems des comptes Google personnels disparaissent et sont automatiquement convertis en skills. Les noms des boutons et les écrans peuvent différer de ce guide. L'idée de fond reste : rédiger une fois de bonnes instructions réutilisables.

**Q : Que vaut-il la peine d'enregistrer comme premier Gem ou skill ?**
Trois pour commencer : un polisseur d'e-mails (« Réécris mes brouillons sur un ton chaleureux et concis. Ne modifie aucune date ni aucun chiffre. »), un partenaire de révision (« Interroge-moi une question à la fois sur le sujet que je te donne. Attends ma réponse. ») et un résumeur de réunion (« Transforme mes notes en décisions, tâches et questions ouvertes. Écris « non précisé » s'il manque un responsable. »). Briefe-le comme un nouvel assistant : objectif, ton, format et conduite à tenir en cas de doute.

## Confiance et comparaison

**Q : Quelle est la routine de vérification minimale ?**
Trois contrôles. Demande les sources, puis ouvre-les ; si une source n'existe pas ou ne dit pas cela, écarte l'affirmation. Vérifie les chiffres, les dates et les citations sur une page d'origine. Demande-lui de lister ce dont il n'est pas sûr avant de t'appuyer sur la réponse. Notre guide sur les [hallucinations de l'IA](@guide:hallucination) explique pourquoi les erreurs surviennent. Pour la santé, le droit ou l'argent, utilise des sources officielles et un professionnel qualifié ; le [cadre de gestion des risques liés à l'IA du NIST](https://www.nist.gov/itl/ai-risk-management-framework) est une référence publique et gratuite sur le risque.

**Q : Gemini, ChatGPT ou Claude ?**
Ils se recoupent beaucoup, diffèrent par le style et évoluent sans cesse. Gemini s'intègre naturellement si tu vis déjà dans les applications Google. Lance les trois mêmes tâches réelles dans deux assistants et compare ; notre [comparatif ChatGPT, Claude et Gemini](@guide:compare) montre comment faire. Pour coder, vois la [comparaison ChatGPT contre Claude en programmation](@guide:chatgpt-vs-claude-coding), et pour les options sans frais, parcours la sélection d'outils d'IA gratuits.

## Pour aller plus loin : un prompt de question sur fichier et les cas où Gemini n'est pas le bon choix

La plupart des mauvaises réponses sur des documents viennent de questions vagues. Ce modèle oblige à fournir des preuves. Colle-le après avoir joint un fichier et remplace les parties entre chevrons.

```text
Utilise UNIQUEMENT le fichier joint. Question : <ta question>.
Pour chaque affirmation, donne la page ou la section et une courte citation (moins de 15 mots).
Si le fichier ne le dit pas, réponds « absent du fichier ». Ne devine pas.
À la fin, liste tout ce dont tu n'es pas sûr.
```

Teste-le en posant une question dont tu connais déjà la réponse, et regarde s'il admet que le fichier ne traite pas un point.

| Situation | Meilleur choix | Pourquoi |
| --- | --- | --- |
| Rédiger ou réécrire un texte que tu retoucheras de toute façon | Gemini avec un compte gratuit | Peu de risque, retour rapide |
| Tes fichiers sont déjà dans Google Drive ou Docs | Gemini | Moins de copier-coller |
| De nombreuses sources longues à citer exactement | Un outil ancré sur les sources comme [Gemini Notebook](https://blog.google/innovation-and-ai/products/gemini-notebook/notebooklm-gemini-notebook/) (anciennement NotebookLM) | Les réponses restent liées à ce que tu importes |
| Données privées ou réglementées | Vérifie d'abord les règles de ton organisation | Un compte gratuit grand public n'est peut-être pas le bon endroit |

Pièges : les limites diffèrent selon l'abonnement et changent, et les limites glissantes n'ont pas de chiffres publiés ; si un long travail s'arrête à mi-chemin, attends ou découpe-le. Les résumés de PDF scannés peuvent omettre du texte perdu dans un mauvais scan, donc contrôle trois faits au hasard. Ouvre une nouvelle discussion pour une tâche sans rapport, afin que l'ancien contexte ne déborde pas. Et vérifie ce que ton compte enregistre sous la personnalisation dans tes paramètres Google.

**Quand ce conseil ne s'applique pas :** Avec un compte professionnel ou scolaire, ton administrateur peut activer des fonctions et des limites différentes. Si la tâche a un poids juridique, médical ou financier, Gemini sert tout au plus à préparer des questions pour un professionnel.

Tu veux une grille de notation comparative pour tes propres tâches ? Télécharge notre [checklist de comparaison](@res:free-workflow) gratuite et teste deux assistants avec les mêmes prompts.

## À retenir

- Connecte-toi à un compte Google pour débloquer les fichiers, les Gems et les discussions enregistrées.
- Commence par des tâches courantes sans enjeu et améliore les réponses par des messages de suivi.
- Des prompts précis, avec contexte et contraintes, valent mieux que des prompts vagues.
- Consulte les pages d'aide de Google pour les limites actuelles de fichiers et d'usage, car elles changent.
- Enregistre en Gem ou en skill, selon ce que permet ton compte, toute instruction que tu répètes.
- Vérifie les faits, les chiffres et les sources avant de t'appuyer sur une réponse.

## Questions fréquentes

### Gemini est-il gratuit ?

Tu peux utiliser l'application Gemini avec un compte Google gratuit, certaines fonctions étant limitées ou variables selon l'abonnement, le pays et l'âge. Google propose aussi des offres payantes avec des limites étendues. Consulte les pages d'aide et de tarifs actuelles de Google pour savoir ce que comprend ton compte.

### Que puis-je faire avec Gemini quand je débute ?

Commence par rédiger, réécrire, planifier et faire expliquer. Essaie ensuite d'importer un document et de poser des questions étroites, puis crée un Gem pour une tâche que tu répètes. Vérifie toujours toi-même les faits importants.

### Gemini peut-il lire des PDF et d'autres fichiers ?

Une fois connecté, tu peux ajouter des fichiers à un prompt. Google publie des limites sur le nombre de fichiers, la taille, la durée audio ou vidéo et l'usage glissant : lis donc la page d'aide actuelle. Pose des questions précises et demande d'où vient chaque réponse.

### Qu'est-ce qu'un Gem dans Gemini ?

Un Gem est une version enregistrée et personnalisée de Gemini, avec tes propres instructions pour un but précis, comme polir des e-mails ou t'interroger sur un sujet. La page d'aide de Google indique que les Gems des comptes personnels passent aux skills à partir de novembre 2026 : regarde donc ce qu'affiche ton compte aujourd'hui.

### Gemini est-il fiable ?

Il est souvent utile, mais il peut se tromper en ayant l'air sûr de lui. Google lui-même conseille de vérifier les réponses. Contrôle les chiffres, les dates et les citations, et utilise des sources officielles pour les décisions de santé, juridiques ou financières.
