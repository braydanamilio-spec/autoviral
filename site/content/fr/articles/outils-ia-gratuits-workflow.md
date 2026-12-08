---
id: free-workflow
title: Outils d'IA gratuits : la checklist de l'idée à la publication
seo_title: Outils d'IA gratuits : workflow pour rechercher, écrire, créer
description: Enchaîne des outils d'IA gratuits pour rechercher, rédiger, relire et illustrer, et apprends à rester dans les limites des offres gratuites.
date: 2026-11-25
order: 8
resource: free-workflow
related: prompts, tokens, rag
value: Un modèle de journal des limites et une règle pour décider de payer ou de changer d'outil, appuyés sur les pages officielles des éditeurs (limites actuelles et contrôle des données).
verified: 2026-12-06
sources: Gemini Notebook (NotebookLM) usage limits|https://support.google.com/notebooklm/answer/17670842;;Gemini Notebook (NotebookLM) plans|https://support.google.com/notebooklm/answer/16213268;;OpenAI, Data controls in ChatGPT|https://help.openai.com/en/articles/7730893-data-controls-faq;;NIST AI Risk Management Framework|https://www.nist.gov/itl/ai-risk-management-framework
format: checklist
opening: command-or-code
---

```
Outil | Étape | Type de limite | Réinitialisation | Entraîné sur mes données ? | Usage commercial OK ? | URL source | Date de vérif.
```

Cette ligne est l'habitude la plus utile de tout le guide : un **journal des limites**, une ligne par outil gratuit. Les offres gratuites changent sans arrêt ; la compétence durable, c'est de savoir les vérifier vite, pas de retenir des chiffres. Voici donc tout le workflow sous forme de checklist à cocher à chaque projet : planifier, rechercher, rédiger, relire, illustrer, publier. Nous évitons volontairement de citer des limites chiffrées : ouvre la page de chaque éditeur et note ce qu'elle dit aujourd'hui.

## Avant de commencer un projet

- [ ] Crée le journal des limites (ci-dessus) dans un simple fichier texte que tu maîtrises, pour pouvoir déplacer tes notes d'un outil à l'autre.
- [ ] Pour chaque outil prévu, remplis sa ligne à partir de la page officielle, pas d'un blog.
- [ ] Revérifie toute ligne vieille de plus d'un mois avant de t'y fier.
- [ ] Désactive l'entraînement ou l'historique quand l'outil le permet (voir le groupe confidentialité plus bas).
- [ ] Décide quel outil sert à quelle étape, pour garder le plus gros modèle pour l'étape difficile.

## Étapes 1 et 2 : planifier et rechercher

- [ ] Écris quatre lignes avec tes mots : l'objectif, le public, le format et les contraintes (longueur, échéance, ton).
- [ ] Colle-les dans un assistant généraliste et demande un plan, plus la liste des questions dont il a besoin. Applique les réflexes de notre [guide pour mieux écrire ses prompts](@guide:prompts) : objectif clair, contexte, format.
- [ ] Charge des sources fiables dans un outil de recherche sur documents comme NotebookLM de Google : c'est le principe du [RAG](@guide:rag) intégré à un produit.
- [ ] Demande des résumés, des comparaisons et des citations **avec leur emplacement**, puis ouvre vraiment ces emplacements.
- [ ] Privilégie les sources primaires : documentation officielle, articles scientifiques, communiqués d'entreprises.
- [ ] Considère toute statistique sans source comme non vérifiée et ne la publie pas. Le [cadre de gestion des risques de l'IA du NIST](https://www.nist.gov/itl/ai-risk-management-framework) est une bonne référence primaire pour réfléchir aux risques.
- [ ] Note la date à laquelle tu as vérifié chaque information qui évolue vite.

## Étapes 3 et 4 : rédiger et relire

- [ ] Donne à l'assistant le plan, tes notes et le public ; demande une section à la fois. Des demandes courtes et précises consomment moins de [tokens](@guide:tokens).
- [ ] Colle un court extrait de tes propres textes et demande d'imiter le ton.
- [ ] Si tu atteins une limite, passe à un autre outil pour la section suivante ou attends la réinitialisation.
- [ ] Change de rôle pour la relecture : l'assistant est relecteur, pas auteur. Demande-lui de lister les affirmations à sourcer, de repérer les phrases de plus de 25 mots, de signaler le jargon et de vérifier la cohérence des noms, des dates et des chiffres.
- [ ] Relis le texte à voix haute toi-même et corrige tout ce qui sonne faux.
- [ ] Passe un correcteur d'orthographe et de grammaire classique.

## Étapes 5 et 6 : visuels et publication

- [ ] Vérifie la licence et les conditions d'usage commercial des images générées ou issues de modèles.
- [ ] Ajoute un texte alternatif aux images importantes.
- [ ] Ne génère pas d'images trompeuses de personnes réelles.
- [ ] Indique qu'un média est généré par IA quand la plateforme l'exige ou quand les lecteurs voudraient raisonnablement le savoir.
- [ ] Vérifie faits et chiffres auprès des sources et assure-toi qu'aucune information privée ou confidentielle ne traîne.
- [ ] Clique sur chaque lien ; vérifie les mentions obligatoires (usage de l'IA, liens d'affiliation).
- [ ] Fais relire par une personne, de préférence autre que l'auteur.
- [ ] Après publication, note ce que les lecteurs ont demandé ou mal compris et réinjecte-le dans ton prochain plan.

## Faire durer les quotas gratuits

- [ ] Prends le plus petit outil qui fait le travail.
- [ ] Ouvre une conversation neuve pour chaque nouvelle tâche, pour que l'ancien contexte ne s'accumule pas (voir la [fenêtre de contexte](@guide:context)).
- [ ] Regroupe tes questions dans un seul message bien structuré.
- [ ] Plafonne la réponse : « cinq puces » ou « moins de 150 mots ».
- [ ] Garde une bibliothèque de prompts qui ont déjà fait leurs preuves.
- [ ] Place les gros travaux juste après une réinitialisation de quota.

## Groupe confidentialité

- [ ] Lis les réglages de confidentialité de chaque outil gratuit : les services gratuits traitent parfois les données autrement que les offres payantes ou professionnelles.
- [ ] Ne colle jamais mots de passe, fichiers clients, chiffres non publiés ou autres éléments confidentiels dans un outil que tu n'as pas évalué.
- [ ] Pour la liste complète, suis le [guide d'usage sûr de l'IA](@guide:safety).

## Pour aller plus loin : ce que disent les sources primaires, et quand payer

**Dernière vérification : 2026-12-06.** Les pages d'aide de Google appellent désormais NotebookLM « Gemini Notebook ». Sa [page sur les limites d'usage](https://support.google.com/notebooklm/answer/17670842) ne donne aucun chiffre fixe pour l'offre gratuite « standard », indique que le quota se renouvelle toutes les 5 heures jusqu'à une limite hebdomadaire, et prévient que les limites peuvent changer. Sa [page des offres](https://support.google.com/notebooklm/answer/16213268) mentionne 100 carnets par utilisateur et 50 sources par carnet sans offre payante. Côté OpenAI, la [page sur le contrôle des données](https://help.openai.com/en/articles/7730893-data-controls-faq) précise que l'option « Améliorer le modèle pour tous » est activée par défaut sur les comptes personnels et qu'on peut la désactiver tout en gardant son historique, et décrit le partage des données comme activé par défaut sur les espaces personnels ChatGPT Free, Plus et Pro. Pour choisir entre les grands assistants, lis notre [comparatif ChatGPT, Claude, Gemini](@guide:compare).

**Règle de décision : quand payer.** Ne paie que si les trois conditions sont réunies : la même limite te bloque au moins une fois par semaine, la tâche te rapporte ou te fait économiser de l'argent, et aucune alternative gratuite ne couvre cette étape. Sinon, fais tourner les outils selon les étapes. Contrepartie : la rotation coûte du temps de copier-coller, et tes notes doivent vivre dans un fichier simple que tu maîtrises.

**Les pièges**

- Se fier à une limite citée dans un blog : les chiffres périment en quelques semaines.
- Les boutons de retour (pouce, signalement) peuvent changer ce qui est éligible à l'entraînement sur certains services. Lis la page de réglages, pas seulement le nom de l'interrupteur.
- Mélanger des documents de clients dans un compte gratuit grand public.
- Publier un chiffre produit par l'assistant sans avoir ouvert sa source.

**Quand ce conseil ne s'applique pas :** si tu travailles avec un compte fourni par ton employeur ou ton école, ce sont les conditions et les contrôles de données de l'organisation qui remplacent les règles grand public ci-dessus : demande à ton administrateur. Les équipes qui ont besoin de traçabilité ou de limites garanties doivent plutôt regarder les offres professionnelles.

Télécharge [la checklist gratuite du workflow](@res:free-workflow) ci-dessous et réutilise-la pour chaque projet.

## À retenir

- Enchaîne les outils par étape : planifier, rechercher, rédiger, relire, visuels, publier.
- Tiens un journal des limites rempli depuis les pages officielles et revérifié chaque mois.
- Considère l'IA comme une aide à la rédaction et à la relecture, pas comme une source de vérité.
- Paie pour un blocage prouvé, pas pour chaque outil.
- Protège ta vie privée et indique le recours à l'IA quand c'est approprié.

## Sources

Dernière vérification : 2026-12-06.

- [Gemini Notebook (NotebookLM), limites d'usage](https://support.google.com/notebooklm/answer/17670842)
- [Gemini Notebook (NotebookLM), offres](https://support.google.com/notebooklm/answer/16213268)
- [OpenAI, contrôle des données dans ChatGPT](https://help.openai.com/en/articles/7730893-data-controls-faq)
- [NIST AI Risk Management Framework](https://www.nist.gov/itl/ai-risk-management-framework)

## Questions fréquentes

### Quel est le meilleur outil d'IA gratuit ?

Il n'y a pas de meilleur outil unique. Chaque assistant est plus fort sur certaines tâches, et leurs offres gratuites comme leurs modèles changent souvent. Essaie-en deux ou trois sur tes propres tâches et garde ceux qui te conviennent.

### Puis-je utiliser des contenus générés par IA à titre commercial ?

Souvent oui, mais cela dépend des conditions de chaque outil, de la loi locale et de la plateforme où tu publies. Lis les conditions de licence et signale l'usage de l'IA quand c'est exigé.

### Comment éviter les informations fausses ?

Demande des sources, ouvre-les, recoupe avec des documents primaires et ne publie jamais de statistiques non vérifiées. Les modèles peuvent paraître sûrs d'eux alors qu'ils se trompent.

### Les offres gratuites protègent-elles mes données ?

Pas forcément : les conditions varient. Vérifie les réglages de confidentialité et évite de coller des éléments confidentiels.

### Que faire si je n'ai plus de quota gratuit en plein projet ?

Enregistre tes notes dans un fichier simple, passe à un autre outil pour l'étape suivante, ou attends la réinitialisation. Un travail découpé en étapes rend la chose facile.
