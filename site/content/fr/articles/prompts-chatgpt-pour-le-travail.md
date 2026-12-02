---
id: prompt-templates-for-work
title: Prompts ChatGPT pour le travail : 6 modèles à réutiliser
description: Des prompts ChatGPT pour le travail, prêts à adapter : e-mails, comptes rendus, synthèses, relectures. Une structure simple pour des réponses utiles.
date: 2026-12-18
publish_at: 2026-12-18T10:00
order: 124
category: prompting
tags: prompts|travail|modèles
tagkeys: prompts|work|templates
flow: Choisir la tâche>Remplir le modèle>Lancer>Vérifier>Améliorer le modèle
glance: Structure=rôle, contexte, tâche, format, exemple|Gain=un modèle réutilisable par tâche récurrente|Réflexe=vérifier faits et chiffres avant d'envoyer
anchors: prompts ChatGPT pour le travail|modèles de prompts|prompts pour le travail|exemples de prompts|modèle de prompt
sources: OpenAI : guide de prompt engineering|https://developers.openai.com/api/docs/guides/prompt-engineering;;Anthropic : bonnes pratiques de prompting|https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/overview;;CNIL : déployer une IA générative|https://cnil.fr/fr/comment-deployer-une-ia-generative-la-cnil-apporte-de-premieres-precisions
related: prompts, hallucination, context, safety
level: Débutant
value: A delimiter-based master template with a built-in "missing information" rule, a decision table (one prompt vs example vs chain), and a pitfall list for reusable work prompts.
verified: 2026-12-02
---

Le vendredi après-midi, Sarah rédige son compte rendu hebdomadaire. Elle ouvre ChatGPT, tape « fais-moi un résumé de ma semaine », colle quelques notes et obtient un texte tiède, plein de généralités. Le vendredi suivant, elle recommence, avec une demande à peine différente et un résultat tout aussi décevant. Puis elle prend dix minutes pour écrire une fois pour toutes un modèle : qui lit, quel ton, quelle longueur, quelles rubriques. Depuis, son compte rendu prend un quart d'heure, et il ressemble enfin à ce qu'elle aurait écrit.

Voilà tout l'intérêt des **prompts ChatGPT pour le travail** : plutôt que d'improviser à chaque fois, vous gardez des squelettes de demande pour les tâches que vous répétez chaque semaine. Cet article vous donne une structure simple, six modèles à copier et adapter, et les réflexes de vérification qui évitent les mauvaises surprises. Les mêmes modèles fonctionnent avec Claude, Gemini et la plupart des assistants.

## Pourquoi des modèles plutôt que des demandes improvisées ?

Un assistant d'IA répond à ce que vous lui donnez, rien de plus. Si votre demande est vague, il comble les vides avec des hypothèses moyennes : un ton neutre, une structure standard, un contenu générique. Les guides officiels des éditeurs vont dans le même sens : le [guide de prompt engineering d'OpenAI](https://developers.openai.com/api/docs/guides/prompt-engineering) recommande des instructions explicites, des exemples du résultat attendu et un contexte pertinent, tandis que la [documentation d'Anthropic](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/overview) présente des principes comparables.

Un modèle de prompt vous apporte trois choses :

- **Du gain de temps** : vous ne réécrivez plus les mêmes consignes.
- **De la régularité** : les résultats gardent le même format d'une semaine à l'autre.
- **De l'amélioration continue** : à chaque correction, vous enrichissez le modèle au lieu de recommencer.

Si vous débutez, lisez d'abord notre guide sur [comment mieux écrire ses prompts](@guide:prompts), qui pose les bases. Ici, on passe directement à la pratique.

## La structure de base : cinq blocs

La plupart des bons prompts de travail tiennent en cinq blocs. Vous n'avez pas toujours besoin des cinq, mais les avoir en tête évite les oublis.

| Bloc | Question à se poser | Exemple |
| --- | --- | --- |
| **Rôle** | Qui doit répondre ? | « Tu es un assistant de direction attentif aux détails » |
| **Contexte** | Que faut-il savoir ? | « Je rédige pour mon équipe de dix personnes, qui connaît le projet » |
| **Tâche** | Que dois-je obtenir ? | « Résume ces notes en cinq points d'action » |
| **Format** | Sous quelle forme ? | « Liste à puces, 120 mots maximum, ton direct » |
| **Exemple** | À quoi ressemble une bonne réponse ? | Un court extrait que vous avez aimé |

Astuce pratique : les textes à traiter (notes, e-mail reçu, tableau) se placent à la fin du prompt, bien séparés des consignes par une ligne de repère, par exemple « Texte à traiter : » suivie du contenu. Le guide d'OpenAI recommande d'ailleurs de structurer les prompts longs et de placer le contexte vers la fin.

## Six modèles à copier et adapter

Chaque modèle comporte des champs entre crochets à remplacer. Gardez-les dans un fichier texte ou dans les instructions personnalisées de votre outil, et ajustez-les selon votre métier.

### 1. Répondre à un e-mail difficile

```
Tu m'aides à rédiger une réponse professionnelle.
Contexte : je suis [votre fonction]. Mon interlocuteur est [client / collègue / fournisseur].
Situation : [résumé en deux phrases].
Objectif de ma réponse : [ce que vous voulez obtenir].
Ton : [cordial et ferme / chaleureux / formel].
Format : un e-mail de 150 mots maximum, avec une phrase d'accroche et une demande claire à la fin.
E-mail reçu :
[coller le message]
```

### 2. Compte rendu de réunion

```
Transforme mes notes en compte rendu.
Public : [l'équipe / la direction].
Structure : 1) décisions prises, 2) actions (qui, quoi, pour quand), 3) points ouverts.
Si une information manque (responsable, échéance), écris « à préciser » au lieu de l'inventer.
Notes :
[coller les notes]
```

La consigne « à préciser » est précieuse : elle limite le risque que le modèle invente un nom ou une date.

### 3. Synthèse d'un long document

```
Résume le document ci-dessous pour [public].
Donne : l'idée principale en une phrase, cinq points clés, et les trois questions qu'il laisse sans réponse.
N'ajoute aucune information qui ne figure pas dans le texte.
Document :
[coller le texte]
```

### 4. Relecture et amélioration d'un texte

```
Relis ce texte destiné à [public]. Corrige l'orthographe et la grammaire,
puis propose trois améliorations de clarté, sans changer le sens ni mon style.
Présente d'abord les corrections, ensuite les suggestions.
Texte :
[coller le texte]
```

### 5. Préparer une réunion ou un entretien

```
Je prépare [type de réunion] avec [interlocuteur] sur [sujet].
Mon objectif : [objectif].
Propose un ordre du jour de 30 minutes, cinq questions à poser
et trois objections probables avec une réponse possible pour chacune.
```

### 6. Mettre en forme des données en tableau

```
Voici des informations en vrac. Organise-les dans un tableau
avec les colonnes : [colonne 1], [colonne 2], [colonne 3].
Si une valeur est absente, laisse la cellule vide. Ne devine rien.
Données :
[coller les données]
```

## Comment améliorer un modèle au fil du temps

Un modèle n'est jamais fini. Voici une routine simple :

1. **Lancez-le sur un cas réel**, avec de vraies données.
2. **Notez ce qui ne va pas** : ton trop sec, longueur excessive, rubrique oubliée.
3. **Transformez chaque défaut en consigne** : « jamais plus de 150 mots », « ne commence pas par une formule de politesse trop longue ».
4. **Ajoutez un exemple réussi** : un résultat que vous avez aimé guide le modèle mieux qu'une longue description.
5. **Testez à nouveau** sur un autre cas pour vérifier que l'amélioration tient.

Quand une conversation devient très longue, les consignes du début se diluent. Dans ce cas, repartez d'un nouveau chat en recollant votre modèle, comme l'explique notre article sur la [fenêtre de contexte](@guide:context).

## Vérifier avant d'envoyer

Un prompt bien écrit ne rend pas le résultat infaillible. Un assistant peut inventer un chiffre, une citation ou un nom avec beaucoup d'assurance. Avant d'utiliser un texte :

- vérifiez chaque chiffre, date et nom propre à la source ;
- relisez le ton comme si vous receviez le message ;
- demandez à l'outil de signaler ce qu'il n'est pas sûr d'avoir compris, plutôt que de le laisser deviner.

Notre guide sur les [hallucinations de l'IA](@guide:hallucination) détaille ces pièges, et la [fiche pratique sur les hallucinations](@res:hallucination) propose une liste de vérifications rapide.

### Et la confidentialité ?

Au travail, ne collez pas n'importe quoi dans un assistant en ligne. Données de clients, informations de santé, contrats confidentiels ou secrets de l'entreprise : renseignez-vous sur la politique de votre employeur et sur les conditions de l'outil. La CNIL a publié des [premières précisions sur le déploiement d'une IA générative](https://cnil.fr/fr/comment-deployer-une-ia-generative-la-cnil-apporte-de-premieres-precisions) utiles pour se poser les bonnes questions. Pour un tour d'horizon pratique, consultez notre guide pour [utiliser l'IA en sécurité](@guide:safety).

Remplacez les informations sensibles par des repères (« Client A », « Montant X ») quand cela suffit à obtenir la structure que vous cherchez.

## Aller plus loin : un gabarit maître et les cas où il faut changer de méthode

### Le gabarit maître avec délimiteurs

Les deux guides cités plus haut recommandent de séparer clairement les consignes du contenu à traiter, par exemple avec des balises de type XML. Voici un gabarit réutilisable (les champs entre crochets sont à remplacer) :

```
<consignes>
Rôle : [fonction de l'assistant].
Tâche : [verbe d'action + résultat attendu].
Public : [qui lira le résultat].
Format : [liste, tableau, nombre de mots maximum].
Règles : n'utilise que les informations de <texte>. Si une information manque,
écris « à préciser ». À la fin, liste en une ligne ce dont tu n'es pas sûr.
</consignes>

<exemple>
[un résultat que vous avez trouvé réussi, facultatif]
</exemple>

<texte>
[coller ici notes, e-mail ou données]
</texte>
```

La règle « n'utilise que » et la ligne finale d'incertitude coûtent dix secondes et réduisent le risque d'invention, sans le supprimer.

### Un prompt, un exemple ou une chaîne ?

| Situation | Méthode | Compromis |
| --- | --- | --- |
| Tâche simple et courante (reformuler un e-mail) | Un seul prompt clair | Rapide ; résultat parfois générique |
| Format précis ou ton très particulier | Ajouter un ou deux exemples | Plus fiable ; chaque exemple allonge le prompt |
| Tâche longue (analyser puis rédiger) | Enchaîner : d'abord extraire les faits, vérifier, puis rédiger | Plus de contrôle ; plus d'étapes manuelles |

### Les pièges rencontrés en pratique

- **Modèle trop long** : au-delà de quelques paragraphes de consignes, certaines se perdent. Gardez l'essentiel.
- **Consignes contradictoires** : « très court » et « détaillé » dans le même prompt.
- **Exemple trop marqué** : le modèle recopie ses phrases. Variez les exemples.
- **Confiance dans les chiffres** : vérifiez chaque chiffre à la source, même quand le ton est assuré.
- **Données sensibles dans le texte collé** : remplacez les noms par des repères avant l'envoi.

### Liste de contrôle avant de ranger un modèle dans votre bibliothèque

1. Testé sur trois cas réels différents.
2. Le cas « information manquante » donne bien « à préciser ».
3. Un exemple de bon résultat est conservé à côté.
4. La date de dernière révision est notée.

**Quand ces conseils ne s'appliquent pas.** Pour une question ponctuelle ou une exploration d'idées, un modèle rigide bride l'outil : discutez librement. Et si les consignes de votre employeur interdisent l'usage d'un assistant en ligne pour certaines données, elles priment sur tout modèle (comportements des outils vérifiés le 2 décembre 2026 ; ils évoluent).

## Construire votre bibliothèque de prompts

Gardez vos modèles dans un seul endroit, par exemple un document partagé avec un titre clair par tâche. Ajoutez pour chacun la date de dernière révision et deux ou trois exemples de résultats satisfaisants. Si votre outil permet des instructions personnalisées ou des projets, placez-y les consignes qui ne changent jamais (votre fonction, votre ton habituel, vos interdits).

Pour partir d'un socle prêt à l'emploi, téléchargez la [fiche pratique sur les prompts](@res:prompts), qui rassemble une structure de demande et une liste de contrôle à compléter avec vos propres cas. Si vous souhaitez nous proposer un modèle ou signaler une erreur, la [page de contact](@page:contact) est ouverte.

## À retenir

- Un bon prompt de travail tient en cinq blocs : rôle, contexte, tâche, format, exemple.
- Créez un modèle par tâche récurrente et améliorez-le à chaque usage.
- Demandez au modèle de signaler les informations manquantes plutôt que de les inventer.
- Vérifiez chiffres, dates et noms avant d'envoyer quoi que ce soit.
- Ne collez pas de données sensibles dans un outil dont vous ne connaissez pas les règles.

## Questions fréquentes

### Quel est le meilleur prompt ChatGPT pour le travail ?

Il n'existe pas de prompt universel. Le meilleur est celui qui précise votre rôle, le public visé, la tâche, le format attendu et, si possible, un exemple de résultat réussi. Partez d'un des modèles ci-dessus, testez-le sur un cas réel et corrigez-le jusqu'à obtenir un résultat régulier.

### Faut-il toujours donner un rôle à l'IA ?

Pas obligatoirement. Un rôle aide parfois à cadrer le ton ou le niveau de détail, mais le contexte, la tâche et le format comptent davantage. Si la consigne de rôle n'améliore pas vos résultats, vous pouvez la retirer sans regret.

### Ces modèles fonctionnent-ils avec Claude ou Gemini ?

Oui, la structure est la même : contexte clair, tâche précise, format défini, exemple. Les assistants réagissent un peu différemment, donc testez et ajustez chaque modèle pour l'outil que vous utilisez. Consultez la documentation de l'éditeur pour les fonctions propres à chacun.

### Peut-on faire confiance à une synthèse générée par l'IA ?

Pas sans vérification. Une synthèse peut omettre un point important ou déformer une nuance. Ajoutez la consigne de ne rien inventer, comparez avec le document d'origine pour les passages importants et gardez la relecture humaine pour tout ce qui engage votre responsabilité.

### Comment retrouver mes modèles de prompts facilement ?

Rangez-les dans un document unique, organisé par tâche, avec la date de dernière mise à jour. Beaucoup d'outils proposent aussi des instructions personnalisées ou des espaces de projet où conserver les consignes permanentes. Gardez de toute façon une copie dans vos propres fichiers.
