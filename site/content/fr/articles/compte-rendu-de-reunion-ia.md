---
id: ai-meeting-notes
title: Compte rendu de réunion IA : passer à l'action
description: Comment un compte rendu de réunion par IA transforme une heure confuse en décisions et responsables, avec modèle, consentement et vérifications.
date: 2026-12-16
publish_at: 2026-12-16T10:00
order: 105
category: workflows
tags: Réunions|Productivité|Outils gratuits
tagkeys: meetings|productivity|free-tools
flow: Obtenir le consentement>Capturer la transcription>Résumer avec un modèle>Vérifier les détails>Envoyer les actions
glance: Résultat=Décisions, responsables, échéances|Étape clé=Demander le consentement d'abord|Toujours=Vérifier avant d'envoyer
anchors: compte rendu de réunion IA|prise de notes IA|résumé de réunion|résumé de réunion par IA|notes de réunion automatiques
sources: Aide Google Meet : prendre des notes avec Gemini|https://support.google.com/meet/answer/14754931;;Guide d'ingénierie de prompt d'OpenAI|https://developers.openai.com/api/docs/guides/prompt-engineering;;Bonnes pratiques de prompt d'Anthropic|https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices
related: safety, prompts, prompt-templates-for-work, best-free-ai-tools, ai-tools-for-students
level: Débutant
value: Un modèle JSON qui impose une citation à l'appui de chaque décision et action, pour vérifier les résumés et les transférer vers des outils de tâches.
format: teardown
opening: mistake
verified: 2026-12-02
approved: 2026-12-05 owner standing rule 2026-12-04: web articles publish when QA passes; translation reviewed by a separate AI agent (owner decision 2026-12-05 relayed by coordinating session: no native review)
---

L'erreur la plus courante avec un **compte rendu de réunion par IA** est aussi la plus facile à commettre : coller la transcription, taper « résume ça » et transférer le résultat sans le lire. Le résumé a l'air sûr de lui, donc personne ne vérifie, et un « on devrait peut-être regarder ça » devient discrètement « c'est acté ». Ce guide démonte un exemple réaliste ligne par ligne pour montrer ce qui dérape et comment un meilleur prompt le corrige.

Tout ce qui est marqué « exemple » ci-dessous a été construit par nous à des fins pédagogiques. Ce n'est pas la sortie d'un outil réel, et les vrais outils formuleront les choses autrement.

## Comment la capture et le résumé s'articulent

La plupart des dispositifs ont deux étapes. La **capture** transforme la parole en texte : transcription d'un outil de visioconférence, enregistrement importé ou fonction de notes intégrée. Le **résumé** est un modèle de langage qui lit ce texte. Les erreurs de la première étape passent directement dans la seconde.

Certains produits font les deux dans l'application de réunion. La page d'aide de Google sur Gemini dans Google Meet décrit une fonction « Prendre des notes pour moi ». Elle exige une édition Workspace ou un abonnement Google AI éligible, peut être désactivée par un administrateur et se limite aux langues prises en charge. La disponibilité varie, alors consulte la [page d'aide de Meet](https://support.google.com/meet/answer/14754931) pour ton compte. La voie la plus légère consiste à coller dans un assistant généraliste une transcription que tu as le droit de partager ; notre panorama des meilleurs outils d'IA gratuits peut t'aider à en choisir un.

## La pièce à examiner : une transcription et un prompt paresseux

Extrait de transcription (exemple inventé) :

```text
[00:12:40] Ana :   Bon, le lancement. Je pense que vendredi pourrait marcher, si la QA est finie.
[00:12:52] Ben :   La QA est presque finie. Je prends ça.
[00:13:05] Ana :   Super. Et on devrait sans doute regarder la page des tarifs à un moment.
[00:13:20] Chris : Ben, quel Ben ? J'ai deux Ben dans l'invitation.
[00:13:28] Ana :   Ben de la QA. Bon. On parle des tarifs la semaine prochaine.
```

Exemple de prompt paresseux et du genre de sortie qu'il tend à produire :

```text
PROMPT :  Résume cette réunion.

SORTIE (exemple) :
L'équipe a convenu de lancer vendredi. Ben finira la QA. La page des tarifs sera revue.
```

## Démontage ligne par ligne

| Ligne de sortie | Ce que dit réellement la transcription | Problème |
| --- | --- | --- |
| « L'équipe a convenu de lancer vendredi. » | « Vendredi pourrait marcher, si la QA est finie. » | Une condition est devenue une décision. |
| « Ben finira la QA. » | « Je prends ça », et il y a deux Ben. | Responsable ambigu ; « ça » n'a jamais été défini. |
| « La page des tarifs sera revue. » | « On devrait sans doute regarder... à un moment. » | Un vœu vague est devenu un engagement. Ni responsable ni date. |
| (absent) | « On parle des tarifs la semaine prochaine. » | Un vrai suivi a disparu. |

Le schéma est le même à chaque ligne : le modèle lisse l'incertitude en certitude. Ce n'est pas le bug d'un produit ; c'est ce que fait un résumé quand tu ne l'interdis pas. C'est la même famille de problèmes que dans notre [guide des hallucinations de l'IA](@guide:hallucination).

## La réécriture : structure, « non précisé » et preuves

La solution est un prompt qui nomme les rubriques, dit quoi faire des informations manquantes et exige des preuves. Colle ceci avant la transcription :

```text
À partir de la transcription ci-dessous, renvoie uniquement un JSON valide de cette forme :
{
  "summary": "trois phrases maximum",
  "decisions": [{"text": "", "decided_by": "non précisé", "evidence_quote": ""}],
  "actions": [{"owner": "non précisé", "task": "", "deadline": "non précisé", "evidence_quote": ""}],
  "open_questions": [""]
}
Règles : utilise uniquement les informations de la transcription. Chaque décision et chaque action
exige une citation exacte de la transcription comme preuve. Sans citation, n'inclus pas l'élément.
```

Voici, annoté, ce que chaque partie t'apporte :

- `"decided_by": "non précisé"` empêche le modèle de deviner les responsables.
- `evidence_quote` fait de la vérification une simple recherche : colle la citation dans la transcription et confirme que la personne l'a bien dit.
- « n'inclus pas l'élément » évite le remplissage.
- `open_questions` accueille le « quel Ben ? » et le suivi sur les tarifs.

Exemple de sortie corrigée (inventé) :

```json
{"decisions": [],
 "actions": [{"owner": "Ben (QA, à confirmer)", "task": "Finir la QA", "deadline": "non précisé",
              "evidence_quote": "La QA est presque finie. Je prends ça."}],
 "open_questions": ["Vendredi reste-t-il la date de lancement si la QA prend du retard ?", "Page des tarifs : qui s'en charge, et quand ?"]}
```

Remarque que la liste des décisions est vide. C'est la bonne réponse pour cet extrait, car personne n'a encore rien décidé. Les conseils de prompt d'[OpenAI](https://developers.openai.com/api/docs/guides/prompt-engineering) et d'[Anthropic](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices) s'accordent sur les principes employés ici : consignes claires, sortie structurée et exemples. Notre guide pour [mieux écrire ses prompts](@guide:prompts) propose d'autres schémas. Un JSON structuré s'importe aussi facilement dans un outil de tâches ou une automatisation comme celle de notre [tutoriel n8n](@guide:n8n-tutorial-beginners).

## Avant et après la réunion

Ce démontage montre que la qualité du prompt ne fait que la moitié du travail. L'autre moitié se joue autour de l'appel.

1. **Avant :** préviens les participants que l'IA créera des notes ou une transcription, demande si quelqu'un s'y oppose et propose de laisser un passage sensible hors enregistrement. Les règles varient selon le pays et l'entreprise ; suis la politique de ton employeur et consulte le service juridique ou les RH en cas de doute. La page d'aide de Google indique que Meet informe les participants quand la prise de notes est active et que les administrateurs peuvent exiger un consentement explicite, mais la courtoisie compte toujours. Vois [utiliser l'IA en sécurité](@guide:safety).
2. **Pendant :** énonce à voix haute décisions et responsables avec les noms complets : « Décision : on livre vendredi. Responsable : Ben de la QA. » C'est l'astuce de précision la moins chère qui soit.
3. **Après :** passe le modèle, relis la sortie face à tes propres notes, confirme auprès de la personne ce qui est flou et envoie sous un jour.
4. **Chaque semaine :** supprime les transcriptions devenues inutiles, selon ta politique de conservation.

## Pour aller plus loin : outils, limites et modes d'échec

Pour comparer des outils, teste avec un vrai enregistrement plutôt qu'avec une liste de fonctions. Demande-toi s'il prévient les participants et gère le consentement, où les données sont stockées et qui peut les voir, quelles langues il traite, si tu peux modifier transcription et résumé, quelles sont les limites gratuites et s'il exporte vers ton outil de tâches. Vérifie les offres sur les pages de chaque éditeur.

| Voie | Adaptée quand | Contrepartie |
| --- | --- | --- |
| Fonction intégrée de ton application de réunion | Tout le monde l'utilise déjà | Limites d'offre, d'administrateur et de langue |
| Transcription collée dans un assistant | Tu veux ton propre modèle | La confidentialité est à ta charge |
| Notes humaines puis nettoyage par IA | Réunions à fort enjeu | Plus lent, le plus fiable |

La page de Google montre à quoi ressemblent ces limites en pratique : une édition Workspace ou un abonnement Google AI éligible, un ensemble fixe de langues parlées prises en charge, une langue à la fois, une information des participants et un réglage de consentement facultatif pour les administrateurs.

Autres modes d'échec : erreurs de transcription sur les noms, les accents et les paroles qui se chevauchent ; confusions entre intervenants ; **dérive cumulative** quand tu résumes des résumés (reviens toujours à la transcription) ; et transcriptions oubliées, alors inscris une date de suppression dans l'invitation (30 jours est un exemple ; ta politique décide).

**Quand ce conseil ne s'applique pas :** renonce aux notes par IA pour les conversations juridiques, RH, médicales ou sensibles, sauf si ton organisation a approuvé un outil précis, et pour les courtes réunions debout où une liste partagée suffit.

Prêt à en faire une routine ? Utilise la [checklist de workflow IA gratuit](@res:free-workflow) pour enchaîner transcription, résumé et suivi des tâches avec des outils qui ne coûtent rien.

## À retenir

- Le compte rendu par IA se fait en deux étapes, capture puis résumé, et les deux peuvent introduire des erreurs.
- Demande le consentement avant d'enregistrer ou de transcrire, et suis les règles locales et celles de l'entreprise.
- Utilise un gabarit fixe qui sépare décisions, responsables, échéances et questions ouvertes.
- Dis au modèle d'écrire « non précisé » au lieu de deviner ce qui manque.
- Relis chaque résumé avant envoi, surtout les noms, les dates et les engagements.

## Questions fréquentes

### Quel est le meilleur outil d'IA pour les comptes rendus ?

Il n'y a pas une seule meilleure option. Les fonctions intégrées à ton application de réunion sont pratiques, et un assistant généraliste avec une transcription collée est souple. Compare-en quelques-uns sur un vrai enregistrement et vérifie l'offre et les langues actuelles de chaque éditeur.

### Est-il légal d'enregistrer une réunion avec l'IA ?

Les règles diffèrent selon le pays, la région et l'entreprise, et certains endroits exigent l'accord de tous les participants. Préviens à l'avance, obtiens leur accord et consulte le juridique ou les RH en cas de doute. Cet article est une information générale, pas un conseil juridique.

### Les résumés de réunion par IA sont-ils fiables ?

Ils peuvent aider mais ne sont pas toujours exacts. Des erreurs de transcription, des intervenants mal identifiés et des détails inventés peuvent s'y glisser. Traite le résumé comme un brouillon et vérifie décisions, responsables et dates avant de le partager.

### Peut-on utiliser des outils d'IA gratuits pour les notes ?

Souvent oui, dans les limites de l'offre gratuite sur les messages, la taille des fichiers ou les fonctions. Consulte les plafonds actuels sur la page des tarifs de l'éditeur et évite de coller du contenu confidentiel dans des outils que tu n'as pas examinés.

### Comment obtenir de meilleurs comptes rendus avec l'IA ?

Fournis un gabarit clair, énonce les décisions et responsables pendant la réunion, soigne l'audio et demande au modèle de ne pas ajouter de faits absents de la transcription. Relis ensuite le résultat toi-même.
