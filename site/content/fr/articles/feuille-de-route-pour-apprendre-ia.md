---
id: ai-learning-roadmap
title: Apprendre l'IA : ta feuille de route de 30 jours en 1 h
description: Construis ta feuille de route pour apprendre l'IA en moins d'une heure : six jalons donnent un plan de 30 jours, un journal et un premier pas.
date: 2027-01-22
publish_at: 2027-01-22T10:00
order: 130
category: basics
tags: feuille de route|apprentissage|Débutants
tagkeys: roadmap|learning|beginners
flow: Semaine 1 Bases>Semaine 2 Prompts>Semaine 3 Outils>Semaine 4 Workflow>Continue à pratiquer
glance: Durée=30 jours, environ 20 minutes par jour|Résultat=Un workflow personnel qui fonctionne|Niveau=Aucun code nécessaire
anchors: feuille de route pour apprendre l'IA|apprendre l'IA pour débutants|apprendre l'IA pas à pas|comment apprendre l'IA de zéro
sources: Google Machine Learning Crash Course|https://developers.google.com/machine-learning/crash-course;;Glossaire du Machine Learning de Google|https://developers.google.com/machine-learning/glossary;;OpenAI Docs : prompt engineering|https://developers.openai.com/api/docs/guides/prompt-engineering;;Cadre de gestion des risques de l'IA du NIST|https://www.nist.gov/itl/ai-risk-management-framework
related: tokens, prompts, agents, free-workflow
level: Débutant
verified: 2026-12-02
value: Un calcul de budget temps, un journal d'apprentissage à copier-coller avec une colonne de vérification et un tableau de décision pour les 30 jours suivants (utiliser, automatiser ou construire).
format: mini-project
opening: question
approved: 2026-12-05 owner standing rule 2026-12-04: web articles publish when QA passes; translation reviewed by a separate AI agent (owner decision 2026-12-05 relayed by coordinating session: no native review)
---

Pourquoi six onglets ouverts, trois cours à moitié suivis et une pile de newsletters te laissent-ils moins savant sur l'IA qu'avant de commencer ? Parce que l'information n'est pas un chemin. Ce qui aide, c'est un plan court avec un ordre, un endroit où noter ce que tu as appris et un moyen de prouver que ça a marché.

Ce mini-projet construit exactement cela, en 45 à 60 minutes. Tu finiras avec une **feuille de route pour apprendre l'IA** d'une page pour les 30 prochains jours (environ vingt minutes par jour, sans code), un journal d'apprentissage et le jour 1 déjà fait. Tu ne seras pas expert après un mois, mais tu comprendras les idées clés, tu écriras des prompts utiles, tu utiliseras les outils en sécurité et tu auras un workflow à toi.

## Ce que tu vas construire

Il te faut une application de notes ou un fichier texte, un calendrier et un compte gratuit sur un assistant. La feuille de route terminée est une seule note en quatre parties : un budget temps, un tableau de quatre semaines, un journal à remplir chaque jour et une direction choisie pour après le jour 30.

Cela te convient si tu as utilisé un assistant conversationnel quelques fois et veux mieux t'en servir, si tu veux le vocabulaire sans diplôme d'informatique et si tu préfères de petits projets pratiques aux longs cours. Si tu veux construire des modèles de machine learning de zéro, il te faut un parcours plus poussé en mathématiques et en programmation, et le [Machine Learning Crash Course](https://developers.google.com/machine-learning/crash-course) de Google est un point de départ reconnu pour plus tard. Cette feuille de route sert à bien **utiliser** l'IA.

## La construction : six jalons

### Jalon 1 (5 minutes) : fixe ton budget temps

Vingt minutes pendant 30 jours font 600 minutes, soit 10 heures. Écris ce nombre en haut de ta note. Si tu manques quatre jours, cela fait 26 séances, environ 8,7 heures, ce qui suffit encore car les projets sont petits. Si ton agenda ne permet que deux créneaux de 20 minutes par semaine, étale le plan sur environ 15 semaines au lieu de te presser, car l'ordre des sujets compte plus que le rythme.

**Résultat attendu :** une ligne dans ta note, par exemple « 20 min x 30 jours = 600 min », et un nombre de séances que tu penses sincèrement pouvoir tenir.

### Jalon 2 (10 minutes) : crée le journal d'apprentissage

Crée une seconde note et colle cet en-tête :

```
date | ce que j'ai fait (guide / exercice) | une chose que je sais maintenant expliquer | comment j'ai vérifié que ça marchait
[DATE] | [ex. exercice sur les hallucinations du jour 5] | [une phrase] | [ex. cherché les 3 sources, 1 n'existait pas]
```

La dernière colonne est l'essentiel. « J'ai vérifié » transforme la lecture en preuve et crée l'habitude de contrôler les réponses.

**Résultat attendu :** un journal vide avec les quatre colonnes, enregistré là où tu le verras chaque jour.

### Jalon 3 (20 minutes) : remplis les quatre semaines

Copie ce tableau dans ta note de feuille de route, ouvre chaque guide une fois pour confirmer que c'est celui que tu veux et supprime ce que tu préfères sauter. Ne vise pas l'assiduité parfaite : si tu manques trois jours, reprends là où tu t'es arrêté.

| Semaine | Thème et étapes quotidiennes | Projet de la semaine |
| --- | --- | --- |
| 1 (jours 1 à 7) | Bases. Parcours le [glossaire de l'IA](@guide:ai-glossary) et repère dix termes inconnus ; lis [ce que sont les tokens](@guide:tokens) et estime les tokens d'un e-mail ; lis [comment fonctionne un LLM](@guide:llm-explained) ; lis le guide sur la [fenêtre de contexte](@guide:context) et teste-la dans une longue discussion ; lis le [guide des hallucinations](@guide:hallucination) et vérifie trois sources données par un assistant ; explique un chatbot en un paragraphe ; révise | Un aide-mémoire d'une page avec tes dix termes |
| 2 (jours 8 à 14) | Prompts. Lis le guide d'ingénierie de prompts et note objectif, contexte, contraintes et format ; réécris un prompt vague avec les quatre ; pose une question de trois façons ; essaie le [guide des prompts pour débutants](@guide:prompts) ; monte un squelette à partir des [modèles de prompts pour le travail](@guide:prompt-templates-for-work) ; demande à l'assistant de contester ton plan ; garde tes cinq meilleurs | Cinq prompts réutilisables pour des tâches que tu fais vraiment (le [guide d'ingénierie de prompts](https://developers.openai.com/api/docs/guides/prompt-engineering) d'OpenAI aide quand l'un d'eux déçoit) |
| 3 (jours 15 à 21) | Outils et confiance. Lis le guide des meilleurs outils d'IA gratuits et choisis-en deux ; fais la même tâche avec les deux (notre [guide pour choisir un modèle](@guide:choosing-an-ai-model) donne une méthode) ; passe en revue les réglages de confidentialité avec la [checklist confidentialité IA](@guide:ai-privacy-checklist) ; lis [utiliser l'IA en sécurité](@guide:safety) et écris ta liste « ne jamais coller » ; combine des outils sur une tâche ; lis le guide sur les [agents IA](@guide:agents) ; range tes notes | Une fiche « outils et confiance » d'une page : outils, points forts, réglages vérifiés et données que tu ne colleras jamais |
| 4 (jours 22 à 28) | Workflow. Choisis une tâche hebdomadaire, comme transformer des notes de réunion en actions ; cartographie entrée, prompt, contrôle, sortie et l'endroit où un humain relit ; exécute-la à la main ; corrige l'étape la plus faible ; rédige un mode d'emploi ; en option, regarde comment [n8n pour débutants](@guide:n8n-tutorial-beginners) pourrait automatiser une étape ; chronomètre face à l'ancienne méthode | Un workflow documenté |

Les jours 29 et 30 sont le bilan (voir le jalon 6).

**Résultat attendu :** une note de feuille de route avec quatre semaines, chacune avec un thème et un projet, et des liens cliquables.

### Jalon 4 (5 minutes) : mets-le au calendrier

Planifie 30 créneaux de vingt minutes, ou le nombre du jalon 1, à la même heure chaque jour. Nomme chaque créneau avec son numéro de jour. Des séances courtes et répétées valent mieux qu'un marathon de week-end, et s'exercer sur de vraies tâches (e-mails, notes, plans que tu as déjà) vaut mieux que des exemples jouets.

**Résultat attendu :** des entrées de calendrier de « IA jour 1 » à « IA jour 30 », la première pour demain.

### Jalon 5 (15 minutes) : fais le jour 1 maintenant

Ouvre le glossaire, repère dix termes que tu ne connaissais pas et ajoute la première ligne à ton journal, en indiquant comment tu as vérifié (par exemple, « réexpliqué trois termes à voix haute sans regarder »).

**Résultat attendu :** une ligne remplie dans le journal et une liste de dix termes. Si cela a pris plus de vingt minutes, tes étapes quotidiennes sont trop grosses : découpe-les.

### Jalon 6 (5 minutes) : décide de la suite après le jour 30

Les jours 29 et 30, tu regarderas en arrière et demanderas : quelles idées puis-je maintenant expliquer, quels prompts et outils ai-je réutilisés, où l'IA m'a-t-elle fait défaut et comment l'ai-je repéré, qu'est-ce que j'automatiserais ensuite et qu'est-ce que je ne comprends toujours pas ? Choisis la direction maintenant pour pouvoir l'ajuster plus tard :

| Ton objectif | 30 jours suivants | Compromis |
| --- | --- | --- |
| Mieux utiliser l'IA au travail | Approfondir les prompts, construire deux workflows de plus | Gain le plus rapide, peu de profondeur technique |
| Créer du contenu | [IA pour créateurs YouTube](@guide:ai-for-youtube-creators) ou un [workflow de rédaction](@guide:ai-content-writing-workflow) | Concret, mais exige l'habitude de vérifier les faits |
| Automatiser des tâches répétitives | Un outil no-code comme n8n, une automatisation à la fois | Demande de la prudence avec les permissions et les données |
| Construire des produits ou des modèles | La programmation et le Machine Learning Crash Course de Google | Beaucoup plus long ; de vraies maths et du vrai code |
| Diriger ou encadrer l'usage de l'IA | Des lectures sur le risque et les politiques, comme le [cadre de gestion des risques de l'IA du NIST](https://www.nist.gov/itl/ai-risk-management-framework) | Moins de pratique, plus de jugement |

**Résultat attendu :** une ligne choisie, écrite en bas de ta note de feuille de route.

## Si ça n'a pas marché

- **Tu as sauté trois jours et tu te sens en retard.** Reprends au numéro de jour suivant. Le plan ne pénalise pas les trous, et l'ordre compte plus que les dates.
- **Vingt minutes ne suffisent pas pour les étapes d'une journée.** Répartis la journée sur deux séances et passe le plan à environ 15 semaines, comme au jalon 1.
- **Tu ajoutes sans cesse de nouvelles vidéos et de nouveaux outils.** Termine d'abord le projet de la semaine et compare les outils une seule fois, en semaine 3. Notre [guide pour choisir un modèle](@guide:choosing-an-ai-model) explique pourquoi changer sans cesse coûte plus que cela ne rapporte.
- **Tu ne peux pas dire comment tu as vérifié quelque chose.** Ne l'inscris pas encore. Une réponse fluide n'est pas une réponse vérifiée, alors reviens dessus et contrôle.
- **Tu ne sais pas ce que tu peux coller sans risque.** Établis tôt la liste « ne jamais coller » et entraîne-toi avec du contenu fictif ou public.

## Pour aller plus loin : pourquoi cette structure

L'ordre est voulu : d'abord le vocabulaire, pour que les tokens, les fenêtres de contexte et les hallucinations expliquent la plupart des surprises à venir ; puis les prompts, la compétence au plus fort effet de levier car elle améliore toutes les autres étapes ; ensuite les outils et la confidentialité ; enfin un workflow que tu documentes. Le [glossaire du Machine Learning](https://developers.google.com/machine-learning/glossary) de Google est une bonne référence quand un terme d'un guide t'est inconnu.

**Quand ce conseil ne s'applique pas :** Si tu te reconvertis dans l'ingénierie du machine learning, 30 jours d'usage d'outils ne sont que la première étape, et il te faudra des mathématiques et de la programmation. Si ton employeur restreint les outils d'IA, suis sa politique et entraîne-toi seulement sur du contenu public. Si tu écris déjà de bons prompts, saute la semaine 2 et consacre ce temps à la semaine 4.

## Commence ta première semaine aujourd'hui

Ouvre la [ressource gratuite sur le workflow](@res:free-workflow), copie le modèle dans une application de notes à côté de ton journal et planifie pour demain ta première séance de vingt minutes.

## À retenir

- Un plan court et structuré vaut mieux qu'un flux de contenu sans fin.
- Les bases d'abord, puis les prompts, puis les outils et la confiance, puis un workflow documenté.
- Tiens un journal avec une colonne « comment j'ai vérifié que ça marchait », et vérifie avant de faire confiance.
- Prends tôt des habitudes de confidentialité et compare les outils une fois, pas chaque semaine.
- Choisis ta prochaine direction avant la fin du jour 30.

## Questions fréquentes

### Combien de temps faut-il pour apprendre l'IA quand on débute ?
Tu peux apprendre à bien utiliser les outils d'IA en un mois environ de courtes séances quotidiennes. Devenir ingénieur ou chercheur en IA prend bien plus longtemps et demande davantage de mathématiques et de programmation.

### Faut-il savoir coder pour apprendre l'IA ?
Pas pour utiliser des assistants, écrire des prompts ou construire des workflows simples. Le code devient important si tu veux construire des modèles ou des applications sur mesure.

### Que dois-je apprendre en premier sur l'IA ?
Commence par le vocabulaire de base : tokens, fenêtres de contexte et hallucinations. Passe ensuite aux prompts, qui améliorent presque toutes les autres tâches.

### Par quel outil d'IA un débutant doit-il commencer ?
N'importe quel grand assistant avec une offre gratuite est un bon point de départ. Essaie-en deux, compare-les sur une tâche qui compte pour toi et vérifie les limites actuelles de l'offre et les réglages de confidentialité avant de t'engager.

### Comment suivre une actualité de l'IA qui va si vite ?
Tu n'as pas besoin de la suivre chaque jour. Apprends les fondamentaux, revois tes outils une fois par mois et consulte la documentation officielle des éditeurs pour les fonctions et les prix actuels.
