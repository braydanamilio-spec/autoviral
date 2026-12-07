---
id: prompts
title: Modèle de prompt et décomposition : d'un prompt faible à un prompt solide
description: Décompose un prompt faible, reconstruis-le avec un modèle en six lignes et sept réflexes, et apprends à diagnostiquer les réponses d'IA décevantes avec un tableau symptôme-solution.
date: 2026-11-21
updated: 2026-12-02
verified: 2026-12-02
format: teardown
tags: prompts | modèle de prompt | ingénierie de prompts | rédaction avec l'IA | dépannage
value: Une vraie décomposition d'un prompt avant et après, qui montre quel changement corrige quel symptôme, avec un modèle réutilisable en six lignes.
image: /img/resources/prompt-template-cheat-sheet.svg
image_alt: Comparaison côte à côte d'un prompt faible d'une ligne et d'un prompt amélioré, avec les quatre changements qui comptent le plus.
---

La plupart des réponses d'IA décevantes viennent d'un prompt trop mince, pas d'un modèle faible. « Écris un post sur notre nouvelle application » tient en sept mots, et le modèle doit deviner le public, la longueur, le ton et les fonctions. Cette page décompose ce prompt, le reconstruit en quatre étapes et montre ce que chaque étape corrige.

![Un prompt d'une ligne, reconstruit en quatre étapes|Avant et après. Le prompt de droite fournit des faits, un public, un format et une issue pour les informations manquantes.](/img/resources/prompt-template-cheat-sheet.svg)

## La décomposition

### Avant

```
Write a post about our new app.
```

Ce que le modèle doit deviner : qui lit, ce que fait l'application, quelle est la longueur du post, quel ton adopter, quelles affirmations sont permises. Un modèle qui doit deviner produira souvent un post long et générique avec des fonctions que tu n'as jamais construites. C'est un problème de prompt, et tu peux le corriger sans changer d'outil.

### Après

```
Role: You are a social media editor for a small software company.
Goal: Announce version 2 of our invoicing app to existing users.
Context: Our readers own small shops and are not technical.
Facts (use only these):
- New: invoices can be sent by email in one click.
- New: monthly sales report as a PDF.
- Fixed: the app crashed when the tax rate had decimals.
Task: Write one social media post.
Format: Maximum 90 words, three bullet points, friendly tone,
one call to action at the end.
Quality bar: Use only the facts above. If something you need is
missing, write UNKNOWN instead of guessing.
```

C'est notre propre exemple, écrit pour cette page. Le prompt compte environ 100 mots, donc il coûte quelques centaines de tokens de plus que la version d'une ligne. Consulte notre [guide des tokens](@res:tokens) pour savoir comment les compter.

### Ce qui a changé et pourquoi

| Changement | Où ça se voit | Pourquoi ça aide |
| --- | --- | --- |
| Faits fournis | le bloc « Facts » | Le modèle ne peut pas connaître ton produit. Sans faits, il en invente. |
| Public nommé | « small shops, not technical » | Le choix des mots, la longueur et le niveau de détail suivent le lecteur. |
| Format et limite | « 90 words, three bullets » | Tu obtiens quelque chose que tu peux vérifier en quelques secondes. |
| Une issue pour les faits manquants | « write UNKNOWN » | Le modèle dispose d'une option sûre autre que l'invention. |

La ligne de rôle est le plus petit changement de la liste. Elle aide un peu pour le ton. Les faits et l'issue font le gros du travail.

## Le modèle, ligne par ligne

```
Role: You are [role] helping [audience].
Goal: [what the result is for].
Context: [facts, pasted material, constraints].
Task: [the specific thing to do].
Format: [structure, length, tone].
Quality bar: [rules to follow; say if unsure].
```

- **Rôle (Role).** Ce que c'est : une courte description de la personne que le modèle doit incarner. Pourquoi : il fixe le vocabulaire et le niveau. Pour vérifier : lis les deux premières phrases de la réponse ; sonnent-elles comme cette personne ?
- **Objectif (Goal).** Ce que c'est : le but du résultat. Pourquoi : « annoncer » et « convaincre » mènent à des brouillons différents. Pour vérifier : peux-tu dire en une phrase à quoi sert la sortie ?
- **Contexte (Context).** Ce que c'est : les faits et le matériel que le modèle ne peut pas connaître. Pourquoi : il remplace les suppositions par tes données. Pour vérifier : surligne chaque affirmation de la réponse et retrouve-la dans ton contexte.
- **Tâche (Task).** Ce que c'est : l'unique chose à faire. Pourquoi : des tâches mélangées donnent des résultats mélangés. Pour vérifier : la réponse accomplit-elle exactement un travail ?
- **Format.** Ce que c'est : la structure, la longueur, le ton. Pourquoi : il rend la sortie vérifiable et réutilisable. Pour vérifier : compte les mots et les puces.
- **Niveau d'exigence (Quality bar).** Ce que c'est : des règles, plus la permission de dire « inconnu ». Pourquoi : il réduit les faits inventés. Pour vérifier : teste en retirant volontairement un fait et vérifie que la réponse dit UNKNOWN.

## Les sept réflexes

1. **Indique l'objectif et le public.** Sans eux, le modèle écrit pour personne en particulier.
2. **Ajoute le contexte que le modèle ne peut pas connaître.** Noms, chiffres, règles, la source collée.
3. **Décris le format et la longueur exacts de la sortie.** « Tableau de trois colonnes », « 150 mots ».
4. **Inclus un ou deux exemples quand le style compte.** Une phrase d'exemple enseigne le ton plus vite que des adjectifs.
5. **Découpe la grosse tâche en étapes.** Plan d'abord, puis brouillon, puis relecture. Vérifie chaque étape avant la suivante.
6. **Définis à quoi ressemble un bon résultat.** Inclus « dis-le si tu n'es pas sûr ».
7. **Itère avec des retours précis.** « Raccourcis la deuxième puce et supprime le mot *révolutionnaire* » vaut mieux que « réessaie ». Notre guide de l'ingénierie de prompts va plus loin.

## Diagnostiquer une réponse faible

| Symptôme | Solution |
| --- | --- |
| Trop générique | Ajoute le public et un scénario concret |
| Mauvais format | Précise la structure et la longueur |
| Trop long | Fixe un nombre de mots ou d'éléments |
| Faits inventés | Fournis un texte source ; autorise « inconnu » |
| Ignore une règle | Mets-la à la fin, courte et explicite |
| Irrégulier | Ajoute un exemple et une checklist |

## Erreurs fréquentes

- Coller un long document et poser une question vague à son sujet.
- Donner cinq objectifs dans un seul prompt.
- Décrire le style avec des adjectifs seulement (« professionnel mais amusant ») et sans exemple.
- Demander des faits que le modèle ne peut pas connaître, puis croire la réponse.
- Relancer le même prompt encore et encore au lieu de le modifier.
- Prendre une seule réponse réussie pour une preuve. Lance un prompt plusieurs fois avant de t'y fier.

## Pour aller plus loin

**L'ordre compte.** Placer un long texte source en premier et la question après donne souvent de meilleurs résultats que l'inverse. L'[aperçu de l'ingénierie de prompts](https://docs.anthropic.com/en/docs/build-with-claude/prompt-engineering/overview) d'Anthropic est la référence principale pour des techniques comme les consignes claires, les exemples et les balises structurées.

**Les consignes réutilisables vont dans un prompt système.** Si tu colles à chaque fois le même rôle et les mêmes règles, déplace-les dans un prompt système. Voir les prompts système expliqués. Un texte stable peut aussi être mis en cache ; voir le [prompt caching](@guide:caching).

**Teste tes prompts comme du code.** Garde cinq vraies entrées et la sortie que tu attends. Relance-les après chaque modification du prompt. Un changement qui corrige un cas peut en casser un autre, et tu ne le vois qu'avec un jeu de test fixe.

**Quand ce conseil ne s'applique pas :** les questions factuelles courtes n'ont pas besoin de modèle. Pour un rapide « que veut dire cette erreur ? », une phrase simple suffit. Trop préciser peut aussi rendre la sortie raide, alors supprime les lignes qui n'aident pas.

## Questions fréquentes

### Ai-je besoin d'une ligne de rôle à chaque fois ?

Non. Elle aide souvent pour le ton, mais les faits, le format et l'issue pour les informations manquantes comptent généralement plus.

### Quelle doit être la longueur d'un prompt ?

Aussi long qu'il faut pour porter les faits et les contraintes, et pas plus. L'exemple ci-dessus fait environ 100 mots.

### Pourquoi le modèle ajoute-t-il encore des faits que je n'ai pas donnés ?

Les modèles comblent les trous par défaut. Dis « utilise seulement les faits ci-dessus » et autorise UNKNOWN. Puis vérifie toi-même les affirmations importantes. Notre [guide des hallucinations](@guide:hallucination) explique pourquoi cela arrive.

### Puis-je utiliser le même modèle dans n'importe quel outil d'IA ?

Oui, c'est du texte brut. Les outils traitent les longues entrées et les consignes un peu différemment, alors teste avec un vrai exemple.

### Est-il sûr de coller des données d'entreprise dans un prompt ?

Pas toujours. Vérifie comment ton outil utilise tes conversations avant de coller quoi que ce soit de privé. Notre [guide de sécurité](@guide:safety) couvre les bases.

## Sources

Dernière vérification : 2026-12-02.

- [Anthropic: prompt engineering overview](https://docs.anthropic.com/en/docs/build-with-claude/prompt-engineering/overview)
- [Anthropic: be clear and direct](https://docs.anthropic.com/en/docs/build-with-claude/prompt-engineering/be-clear-and-direct)
- [Anthropic: use examples (multishot prompting)](https://docs.anthropic.com/en/docs/build-with-claude/prompt-engineering/multishot-prompting)
- [OpenAI: prompt engineering guide](https://platform.openai.com/docs/guides/prompt-engineering)

## Voir aussi

- [Mieux écrire ses prompts](@guide:prompts)
- Guide de l'ingénierie de prompts
- Les prompts système expliqués
- [Mythes sur les tokens et comptage](@res:tokens)
- [Les hallucinations de l'IA expliquées](@guide:hallucination)

## Checklist à imprimer {#print}

### Modèle à compléter

```
Role: You are [role] helping [audience].
Goal: [what the result is for].
Context: [facts, pasted material, constraints].
Task: [the specific thing to do].
Format: [structure, length, tone].
Quality bar: [rules to follow; say if unsure].
```

### Sept réflexes

- [ ] J'ai indiqué l'objectif et le public.
- [ ] J'ai ajouté le contexte que le modèle ne peut pas connaître.
- [ ] J'ai décrit le format et la longueur exacts de la sortie.
- [ ] J'ai inclus un ou deux exemples quand le style compte.
- [ ] J'ai découpé la grosse tâche en étapes.
- [ ] J'ai défini à quoi ressemble un bon résultat, y compris « dis-le si tu n'es pas sûr ».
- [ ] Je vais itérer avec des retours précis, pas seulement « réessaie ».

### Diagnostiquer une réponse faible

- [ ] Trop générique : j'ai ajouté le public et un scénario concret.
- [ ] Mauvais format : j'ai précisé la structure et la longueur.
- [ ] Trop long : j'ai fixé un nombre de mots ou d'éléments.
- [ ] Faits inventés : j'ai fourni un texte source et autorisé « inconnu ».
- [ ] Ignore une règle : je l'ai mise à la fin, courte et explicite.
- [ ] Irrégulier : j'ai ajouté un exemple et une checklist.

### Avant d'envoyer

- [ ] Aucun mot de passe, aucune donnée privée de client, aucun fichier confidentiel.
- [ ] Je sais comment cet outil utilise mes conversations.
- [ ] Je vérifierai moi-même les faits importants.
