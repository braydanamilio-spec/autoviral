---
id: prompts
title: Prompt : dissection d'une consigne faible, ligne à ligne
description: Dissection ligne à ligne d'un prompt IA faible : ce que chaque ligne te coûte, la réécriture, puis un gabarit réutilisable et une routine de test.
date: 2026-11-21
order: 4
resource: prompts
related: tokens, agents, free-workflow
value: Un cadre de décision pour choisir le bon réflexe, un gabarit à délimiteurs pour le texte collé, une routine de test en cinq cas et une liste des modes de défaillance avec les liens vers les guides des éditeurs.
verified: 2026-12-06
sources: Anthropic, Prompting best practices|https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices;;OpenAI, Prompt engineering guide|https://developers.openai.com/api/docs/guides/prompt-engineering;;OWASP GenAI, LLM01 Prompt Injection|https://genai.owasp.org/llmrisk/llm01-prompt-injection/;;OpenAI Help, What are tokens and how to count them|https://help.openai.com/en/articles/4936856-what-are-tokens-and-how-to-count-them
format: teardown
opening: question
---

Pourquoi la même IA donne-t-elle à l'un une réponse nette et utilisable, et à l'autre un texte fade ? Le plus souvent, le modèle est le même et la différence tient au prompt. Un prompt est le texte que tu donnes à un modèle pour dire ce que tu veux. Les bons prompts n'ont rien de formules magiques : ce sont des **consignes claires avec assez de contexte**, comme tu les donnerais à un collègue compétent qui arrive et ne sait rien de ta situation.

Plutôt qu'une liste de règles, ce guide prend **un prompt faible réaliste**, le découpe ligne à ligne et le reconstruit. Chaque correction renvoie à un réflexe réutilisable. C'est le guide pour l'usage quotidien ; si tu construis des produits, tu auras besoin de techniques plus poussées (évaluation, sorties structurées), pour lesquelles les guides des éditeurs cités plus bas sont le meilleur point de départ.

## Le patient : un prompt faible (exemple)

Le prompt ci-dessous est un **exemple écrit par nos soins pour cette dissection**. Il est typique de ce que les gens envoient, ce n'est ni la citation d'une personne réelle ni un benchmark.

```
1  Tu es le meilleur expert marketing du monde. Respire profondément.
2  Écris quelque chose sur notre nouvel abonnement café pour la newsletter.
3  Fais que ce soit bien, pas trop long, créatif mais professionnel.
4  Voici mes notes : [trois pages de notes collées]
5  Ne fais aucune erreur.
```

Ce qu'on obtient d'ordinaire : un paragraphe générique et enthousiaste, des détails inventés, une longueur à côté, un ton qui conviendrait à n'importe quel produit. Voyons pourquoi, ligne par ligne.

## Dissection : ce que fait chaque ligne

Numéros des réflexes ci-dessous : 1 objectif et public, 2 contexte manquant, 3 format de sortie, 4 exemples, 5 étapes plus petites, 6 une définition du « bien », 7 itérer en éditeur.

**Ligne 1 : « meilleur expert marketing du monde... respire profondément ».** Surtout du folklore. Un rôle peut aider le modèle à choisir vocabulaire et niveau, mais la flatterie et les formules rituelles n'ajoutent aucune information. Teste les changements sur ta propre tâche plutôt que de croire une astuce virale. La ligne ne dit pas non plus qui est le lecteur. *Correction : remplace-la par l'objectif et le public (réflexe 1).* Nommer le lecteur dit au modèle quoi inclure, quoi omettre, quel ton prendre.

> Faible : « Explique les tokens. »
> Mieux : « Explique ce qu'est un token à une gérante de PME qui n'a jamais utilisé d'API d'IA. Elle veut comprendre pourquoi sa facture augmente. »

**Ligne 2 : « Écris quelque chose sur notre nouvel abonnement café ».** « Quelque chose » laisse au hasard le type de texte, son but et l'appel à l'action. Le modèle devine, et ses choix diffèrent souvent des tiens. *Correction : dis à quoi sert le résultat et quelle est l'unique tâche (réflexes 1 et 3).*

**Ligne 3 : « Fais que ce soit bien, pas trop long, créatif mais professionnel ».** Chaque adjectif est invérifiable. « Pas trop long » n'a pas de chiffre, « bien » n'a pas de test, « créatif mais professionnel » tire dans deux directions. *Correction : décris le format et donne des limites vérifiables : un tableau, cinq puces, un e-mail de 150 mots, des champs nommés (réflexe 3).* Mieux encore, montre un exemple (réflexe 4). Le [guide de prompting d'Anthropic](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices) range les exemples parmi les moyens les plus fiables d'orienter format, ton et structure, et suggère 3 à 5 exemples. Le [guide d'OpenAI](https://developers.openai.com/api/docs/guides/prompt-engineering) recommande quelques paires entrée/sortie diversifiées.

```
Réécris les noms de produits dans ce style :
Entrée : « Super Méga Mixeur 3000 »
Sortie : « Mixeur 3000 - silencieux, bol 1,5 L »
Entrée : « Ultra Clean Aspi X »
Sortie :
```

Vérifie que tes exemples correspondent à ce que tu veux vraiment, car le modèle recopie leurs motifs, y compris les accidentels.

**Ligne 4 : les notes collées.** Bon réflexe (réflexe 2 : donner le contexte que le modèle ne peut pas connaître), avec deux défauts. Trois pages coûtent des [tokens](@guide:tokens) (l'[article d'aide d'OpenAI](https://help.openai.com/en/articles/4936856-what-are-tokens-and-how-to-count-them) explique comment les compter) et peuvent noyer la consigne, et rien ne sépare les données des instructions. *Correction : n'inclus que ce dont aurait besoin un tiers intelligent, et encadre le texte collé avec des balises.* Décide aussi si la tâche tient en une étape ou en plusieurs (réflexe 5) : pour un gros travail, demande un plan, relis-le, puis demande chaque partie.

**Ligne 5 : « Ne fais aucune erreur ».** Invérifiable, donc sans effet. Ce qui aide, c'est une règle que le modèle peut suivre : « Utilise uniquement les faits des notes », « S'il manque une information, dis-le au lieu de deviner » (réflexe 6). Les modèles de langage peuvent produire un texte assuré mais faux : leur demander de séparer faits et hypothèses, et vérifier toi-même les affirmations importantes, fait partie d'un usage responsable. Notre guide sur les [hallucinations](@guide:hallucination) va plus loin.

## La reconstruction : avant et après

```diff
- Tu es le meilleur expert marketing du monde. Respire profondément.
- Écris quelque chose sur notre nouvel abonnement café pour la newsletter.
- Fais que ce soit bien, pas trop long, créatif mais professionnel.
- Voici mes notes : [trois pages de notes collées]
- Ne fais aucune erreur.
+ Rôle : Tu es rédacteur et tu aides un petit torréfacteur.
+ Objectif : Annoncer le nouvel abonnement aux clients existants pour qu'ils essaient l'offre.
+ Public : amateurs de café qui achètent déjà nos grains ; ton chaleureux, sans jargon.
+ Tâche : Rédige l'accroche de la newsletter.
+ Format : un objet d'e-mail, puis 90 à 110 mots, terminés par une phrase d'appel à l'action.
+ Critère de qualité : Utilise uniquement les faits de <notes>. Si le prix ou la date de livraison manque, écris « non précisé ».
+ <notes>
+ [seulement les paragraphes utiles, pas trois pages]
+ </notes>
```

Compte ce qui a changé : cinq lignes vagues sont devenues six lignes étiquetées plus un bloc encadré. Chaque étiquette répond à une question que le modèle devrait sinon deviner. Le prompt est un peu plus long, donc coûte quelques tokens de plus, mais il supprime les approximations qui provoquent une deuxième et une troisième série de retouches.

## Après la première réponse : retouche en éditeur (réflexe 7)

Ton premier prompt est un brouillon. Lis la réponse, repère l'écart, puis réponds par une correction ciblée : « Plus court, et sans jargon. » « Garde l'objet, réécris le corps pour des débutants. » « Tu as supposé un public américain. Les lecteurs sont en France. » Un retour précis vaut mieux que « recommence ». Si la conversation devient longue et brouillonne, ouvre-en une nouvelle avec un court résumé de ce que tu as appris, comme l'explique notre guide sur la [fenêtre de contexte](@guide:context).

Quand la réponse reste faible, ce tableau t'aide à trouver la cause :

| Symptôme | Cause probable | Solution |
| --- | --- | --- |
| Trop générique | Public ou contexte manquant | Ajoute pour qui c'est et un scénario concret |
| Mauvais format | Format non précisé | Précise structure et longueur |
| Trop long | Aucune limite de longueur | Fixe un nombre de mots ou d'éléments |
| Faits inventés | Le modèle devine | Fournis le texte source, autorise « inconnu » |
| Une règle ignorée | Règle noyée dans un long prompt | Place-la à la fin, courte et explicite |
| Résultats instables d'un essai à l'autre | Consigne vague | Ajoute un exemple et une liste de critères |

## Gabarit réutilisable

Copie ceci et remplis les crochets. Tu n'as pas besoin de chaque ligne à chaque fois : une demande courte avec un objectif et un format clairs vaut déjà mieux que la plupart des prompts d'une ligne.

```
Rôle : Tu es [rôle] et tu aides [public].
Objectif : [à quoi sert le résultat].
Contexte : [faits, matière collée, contraintes].
Tâche : [la chose précise à faire].
Format : [structure, longueur, ton].
Critère de qualité : [règles à suivre ; dis-le en cas de doute].
```

Les règles permanentes valables pour toutes tes conversations relèvent d'un prompt système, qui compte dans la fenêtre de contexte comme ton propre message.

## Pour aller plus loin

**Cadre de décision : quelle correction en premier ?**

| Ton problème | À essayer d'abord | Contrepartie |
| --- | --- | --- |
| Sortie générique | Public et contexte (réflexes 1 et 2) | Prompt plus long, plus de tokens |
| Le format dérive | Format, puis un exemple (réflexes 3 et 4) | Le modèle peut copier des détails accidentels de l'exemple |
| Raisonnement ou tâche en plusieurs parties qui déraille | Étapes (réflexe 5) | Plus de tours, plus de coût |
| Faits faux | Colle le texte source, autorise « inconnu » | À toi de fournir et vérifier la source |
| Même résultat chaque jour | Enregistre un gabarit et teste-le | Entretien quand le modèle change |

**Gabarit pour la matière collée.** Encadre le texte non fiable pour que le modèle distingue données et instructions. Les guides d'OpenAI et d'Anthropic suggèrent des délimiteurs ou des balises de type XML :

```
<instructions>
Résume le texte de <source> en 5 puces pour [public].
Utilise uniquement les faits de <source>. S'il manque quelque chose, écris « non précisé ».
</instructions>
<source>
[colle le texte ici]
</source>
```

Cela aide mais ne te met pas à l'abri. Si le texte collé vient d'une page web ou d'un e-mail, il peut contenir ses propres instructions : lis l'[entrée de l'OWASP sur l'injection de prompt](https://genai.owasp.org/llmrisk/llm01-prompt-injection/) avant de donner des outils à un modèle, et vois nos [agents IA](@guide:agents) pour ce que changent les outils.

**Routine de test en cinq cas (15 minutes).** Avant de t'appuyer sur un prompt, lance-le sur cinq entrées réelles : deux typiques, une très courte, une brouillonne, une qui devrait être refusée ou recevoir « inconnu ». Note d'abord ce que tu attends, puis compare. Le guide d'OpenAI conseille aussi de figer une version de modèle et de bâtir des évaluations pour les prompts de production.

**Modes de défaillance :**

- Te contredire (« sois bref » et « couvre tout »).
- Coller la même règle trois fois avec d'autres mots.
- Des exemples tous identiques : le modèle sur-apprend le motif.
- Faire confiance à un prompt qui a marché une fois. Varie les entrées.

**Confidentialité :** ne colle pas de mots de passe, de données clients privées ni de documents confidentiels dans un outil sans comprendre et accepter sa politique de données, et vérifie si les conversations peuvent servir à améliorer les modèles. Notre guide sur l'[usage sûr de l'IA](@guide:safety) détaille ces réflexes.

**Quand ce conseil ne s'applique pas :** pour une question ponctuelle et sans enjeu, une phrase simple suffit. Pour des chaînes automatisées, ajoute sortie structurée et évaluation. Les modèles de raisonnement ont parfois besoin de moins de guidage pas à pas : consulte le guide actuel de ton éditeur. Nous n'avons pas mesuré ces réflexes nous-mêmes ; ils viennent des guides des éditeurs et de la pratique, et le prompt d'exemple ci-dessus est illustratif.

## À retenir

- Le précis bat l'astucieux : objectif, public, contexte, format et critère de qualité.
- Remplace les adjectifs par des limites vérifiables.
- Les exemples enseignent un style plus vite que les descriptions.
- Découpe les gros travaux en étapes et itère avec des retours ciblés.
- Demande au modèle de signaler ses doutes, et vérifie les faits importants.
- Enregistre les prompts qui marchent comme gabarits.

Télécharge ci-dessous la [fiche gratuite avec le gabarit de prompt et le diagnostic](@res:prompts) pour garder ces réflexes à portée de main. Pour enchaîner des outils gratuits autour de tes prompts, vois notre [workflow gratuit](@guide:free-workflow).

## Sources

Dernière vérification : 2026-12-06.

- [Anthropic : Prompting best practices](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices)
- [OpenAI : Prompt engineering guide](https://developers.openai.com/api/docs/guides/prompt-engineering)
- [OWASP GenAI : LLM01 Prompt Injection](https://genai.owasp.org/llmrisk/llm01-prompt-injection/)
- [OpenAI : What are tokens and how to count them](https://help.openai.com/en/articles/4936856-what-are-tokens-and-how-to-count-them)

## Questions fréquentes

### Quelle longueur doit avoir un prompt ?

Celle qu'il faut pour contenir l'objectif, le contexte essentiel et le format, pas plus. Un prompt court et précis bat un prompt long et vague.

### Faut-il être poli avec l'IA ?

La politesse n'est pas nécessaire pour les résultats ; des consignes claires comptent davantage. Adopte le ton qui te garde cohérent et qui convient à ton équipe.

### Les prompts marchent-ils pareil sur tous les modèles ?

Les réflexes se transposent bien, mais les modèles diffèrent par leur style et leurs points forts. Si un prompt déçoit, teste de petites modifications sur le modèle précis que tu utilises.

### Quelle différence entre prompt système et prompt utilisateur ?

Un prompt système fixe les règles permanentes et le rôle pour toute la conversation, souvent posés par l'application ou le développeur. Le prompt utilisateur est ta demande du moment. Les deux comptent dans la fenêtre de contexte.

### L'IA peut-elle écrire mes prompts ?

Oui. Tu peux demander à un modèle de transformer une idée brute en prompt structuré, ou de te poser d'abord des questions de clarification. Relis le résultat et teste-le avant de t'y fier.
