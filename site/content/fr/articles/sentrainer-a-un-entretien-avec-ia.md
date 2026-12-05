---
id: ai-interview-practice
title: S'entraîner à un entretien d'embauche avec l'IA
seo_title: S'entraîner à un entretien d'embauche avec l'IA
description: Répète un entretien avec une IA : prépare tes histoires, simule une question à la fois et contrôle tes réponses avec un petit script hors ligne.
order: 233
category: workflows
tags: entretien simulé|préparation d'entretien avec IA|recherche d'emploi
tagkeys: interview-practice|mock-interview|job-search
flow: Lire l'offre>Écrire des histoires vraies>Faire une simulation>Contrôler les réponses>Répéter à voix haute
glance: Durée=environ une soirée|Il te faut=une offre et 4 histoires vraies|Risque=réponses apprises par cœur ou inventées
anchors: s'entraîner à un entretien d'embauche avec l'IA|simulation d'entretien avec IA|prompt d'entraînement à l'entretien|pratiquer la méthode STAR
sources: National Careers Service: the STAR method|https://nationalcareers.service.gov.uk/careers-advice/interview-advice/the-star-method;;MIT CAPD: STAR method for behavioral interviews|https://capd.mit.edu/resources/the-star-method-for-behavioral-interviews;;Anthropic: prompting best practices|https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices;;OpenAI Help: data controls FAQ|https://help.openai.com/en/articles/7730893-data-controls-faq
related: ai-resume-builder, prompts, hallucination, ai-privacy-checklist
level: Débutant
value: Un prompt de recruteur simulé à copier et un contrôleur hors ligne exécutable qui signale les parties STAR manquantes, les réponses uniquement en « nous » et les chiffres que tu ne peux pas justifier.
format: mini-project
opening: generic-you-situation
date: 2027-03-03
publish_at: 2027-03-03T10:00
verified: 2026-12-05
code_test: run
approved: 2026-12-05 owner standing rule 2026-12-04: web articles publish when QA passes; translation reviewed by a separate AI agent (owner decision 2026-12-05 relayed by coordinating session: no native review)
---

Tu as un entretien dans quelques jours, personne de disponible pour répéter, et l'impression que tes réponses vont sortir dans le désordre. Tu peux **t'entraîner à un entretien d'embauche avec l'IA** ainsi : donne-lui l'offre, demande-lui de jouer le recruteur et de poser une question à la fois, réponds à voix haute, et ne demande un retour qu'ensuite. N'utilise que des histoires vraies. L'IA est un partenaire d'entraînement, pas un juge de tes chances d'être recruté.

Ce mini-projet prend environ une soirée. À la fin, tu as une petite réserve d'histoires, la transcription d'un entretien simulé et un script qui contrôle tes réponses écrites.

## Ce que tu construis

| Élément | Ce que c'est | Terminé quand |
| --- | --- | --- |
| Liste de questions | Des questions tirées de l'offre | Chacune renvoie à une exigence |
| Réserve d'histoires | Quatre exemples vrais de ta vie | Chacun a quatre parties courtes |
| Séance simulée | Un chat qui pose une question à la fois | Tu en as traité cinq à voix haute |
| Contrôleur | Un script Python hors ligne | Chaque alerte est corrigée ou expliquée |

Ton CV est un autre chantier. S'il a encore besoin de travail, commence par là avec le guide pour [retoucher honnêtement son CV avec l'IA](@guide:ai-resume-builder). Ici, on s'exerce seulement à parler de ce qui est déjà vrai.

## Étape 1 : transforme l'offre en questions

Copie l'offre dans une nouvelle conversation avec cette demande :

```text
Voici une offre d'emploi. Liste les cinq compétences qu'elle demande le plus clairement.
Pour chacune, cite les mots de l'offre, puis donne une question
d'entretien qui la mettrait à l'épreuve. N'invente pas d'exigences.
```

Vérifie toi-même les citations dans l'offre. Un modèle peut ajouter une exigence qui paraît habituelle mais n'y figure pas, ce qui est une forme d'[hallucination de l'IA](@guide:hallucination). Ajoute aussi les questions simples : pourquoi ce poste, pourquoi tu pars ou tu as du temps libre, et ce que tu aimerais leur demander.

## Étape 2 : écris ta réserve d'histoires avant de discuter

Beaucoup de questions d'entretien demandent un exemple. Une structure courante est STAR. Le [National Careers Service](https://nationalcareers.service.gov.uk/careers-advice/interview-advice/the-star-method) la décrit ainsi :

- **Situation :** le contexte auquel tu faisais face.
- **Tâche :** ce dont tu étais responsable.
- **Action :** les démarches précises que tu as menées.
- **Résultat :** ce qui s'est passé et ce que tu as appris.

La même page suggère d'adapter les exemples à la fiche de poste et de puiser dans le travail, la vie à la maison ou le bénévolat. Le [service carrières du MIT](https://capd.mit.edu/resources/the-star-method-for-behavioral-interviews) suggère de préparer trois à cinq histoires adaptables. Il suggère aussi de consacrer l'essentiel de la réponse à tes actions, avec environ 60 pour cent comme repère, et de dire « je » pour ta part.

Écris chaque histoire sous forme de quatre notes courtes, pas d'un texte à réciter. Si tu n'as pas eu d'emploi rémunéré, prends un projet de cours, un club ou une responsabilité familiale. Si un résultat n'a pas de chiffre, dis avec des mots ce qui a changé. N'en invente jamais.

## Étape 3 : lance l'entretien simulé

Colle ceci dans une nouvelle conversation, puis ajoute l'offre et tes notes :

```text
Joue le rôle d'un recruteur pour l'offre ci-dessous.
Règles :
1. Pose UNE question, puis arrête-toi et attends ma réponse.
2. Après ma réponse, pose une relance qui sonde un point faible.
3. Ne félicite pas, ne réécris pas et ne note pas avant que je tape FEEDBACK.
4. N'ajoute jamais de faits à mon expérience.
5. Après cinq questions, fais ton retour : cite mes mots,
   nomme ce qui n'était pas clair et demande ce qui manque.
Offre d'emploi : [coller]
Mes notes d'histoires : [coller, sans les noms]
```

Donner un rôle et des instructions claires et précises suit les [conseils de prompting d'Anthropic](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices), et l'idée vaut pour d'autres assistants. N'importe quel assistant conversationnel peut s'y essayer. S'il pose encore trois questions à la fois, répète la règle 1. Pour comprendre pourquoi la formulation change le comportement, vois [comment écrire de meilleurs prompts](@guide:prompts).

Réponds à voix haute avec un minuteur, puis tape ou dicte à peu près ce que tu as dit. Lire à l'écran une réponse bien polie entraîne la mauvaise compétence. Un mode vocal aide si ton outil en a un, mais vérifie à part ses réglages de confidentialité.

## Étape 4 : contrôle tes réponses hors ligne

Un script ne peut pas dire si une histoire convainc. Il peut repérer des manques mécaniques sans rien envoyer nulle part. Enregistre ceci sous `interview_check.py` et lance `python3 interview_check.py`. L'histoire d'exemple est **inventée pour démontrer le code**. Remplace-la par la tienne. Attention : le motif `[a-z0-9']+` et le comptage de « i » et « we » ne valent que pour un texte en anglais ; en français, le motif coupe les mots accentués, fausse les comptages et ne compare pas « je » et « nous ».

```python
import re

PARTS = ("situation", "task", "action", "result")


def words(text):
    return re.findall(r"[a-z0-9']+", text.lower())


def check(story, facts, max_seconds=120, words_per_minute=130):
    """Return a list of things to look at. An empty list is not a pass mark."""
    flags = []
    for part in PARTS:
        if not story.get(part, "").strip():
            flags.append("missing " + part)
    text = " ".join(story.get(p, "") for p in PARTS)
    total = len(words(text))
    seconds = round(total * 60 / words_per_minute)
    if seconds > max_seconds:
        flags.append(f"too long: about {seconds} s")
    if total and len(words(story.get("action", ""))) / total < 0.4:
        flags.append("action part is thin")
    # "I'm" and "we've" count as "i" and "we", with straight or curly apostrophes
    action = [w.split("'")[0] for w in words(story.get("action", "").replace("\u2019", "'"))]
    if action.count("we") > action.count("i"):
        flags.append("more 'we' than 'I' in action")
    for number in re.findall(r"\d+(?:[.,]\d+)?", text):
        if number not in facts:
            flags.append("unconfirmed number: " + number)
    return flags


draft = {
    "situation": "Our club's sign-up sheet was on paper and names got lost before events.",
    "task": "I was asked to sort out sign-ups.",
    "action": "We made a form. We told people.",
    "result": "Complaints fell by 90 percent.",
}
revised = {
    "situation": "Our club's sign-up sheet was on paper and names got lost.",
    "task": "I had to fix sign-ups before the next event.",
    "action": ("I asked two organisers what information they needed. I built an online form, "
               "tested it with three members, removed a confusing question, and I wrote "
               "a short note explaining how to use it."),
    "result": "At the next event the organisers had one list. I learned to test before announcing.",
}
confirmed = set()  # numbers you can prove, as strings

for name, story in (("draft", draft), ("revised", revised)):
    print(name, check(story, confirmed))

assert "unconfirmed number: 90" in check(draft, confirmed)
assert "action part is thin" in check(draft, confirmed)
assert check(revised, confirmed) == []
assert check({}, set())[:4] == ["missing " + p for p in PARTS]
```

Il affiche :

```text
draft ['action part is thin', "more 'we' than 'I' in action", 'unconfirmed number: 90']
revised []
```

Le débit de 130 mots par minute et la limite de deux minutes sont des hypothèses pour cet exercice, pas des normes. Chronomètre-toi une fois et modifie-les. Le seuil de 40 pour cent est volontairement plus souple que le repère du MIT : il ne signale donc que les parties action nettement trop maigres.

## Étape 5 : demande un retour exploitable

Tape FEEDBACK, puis réclame du concret :

```text
Pour chacune de mes réponses : cite une phrase qui n'était pas claire,
dis à quelle partie de la question je n'ai pas répondu et pose-moi
une question dont la réponse la renforcerait.
N'écris pas de réponse modèle.
```

Demander des questions plutôt qu'une réponse modèle garde les mots à toi. Si l'assistant réécrit quand même, compare ligne par ligne et supprime toute affirmation que tu ne lui as pas donnée.

Prends avec prudence les remarques sur le ton ou l'assurance. Un chat textuel n'a pas entendu ta voix. Enregistre-toi avec ton téléphone et écoute une fois en guettant le débit, les mots parasites et les fins de phrase qui s'éteignent.

## Étape 6 : recommence en plus difficile

Fais une deuxième manche avec des changements :

1. Range tes notes hors de vue.
2. Demande à l'IA de mélanger l'ordre des questions.
3. Demande une question sur une erreur que tu as commise.
4. Demande une question à laquelle tu ne sais pas répondre, et entraîne-toi à le dire honnêtement.
5. Termine en posant tes deux propres questions sur le poste.

Pour « je ne sais pas », un schéma simple fonctionne : dis ce que tu ignores, ce que tu sais d'approchant, et comment tu trouverais la réponse.

## Protège ta vie privée

Retire ton adresse, ton numéro de téléphone, tes numéros d'identité et les noms d'autres personnes avant de coller. Laisse de côté tout ce que ton employeur actuel ou ancien jugerait confidentiel. Dans ChatGPT, la [page d'OpenAI sur le contrôle des données](https://help.openai.com/en/articles/7730893-data-controls-faq) décrit un réglage pour empêcher que les nouvelles conversations servent à l'entraînement, ainsi qu'une option de chat temporaire. Les autres outils diffèrent, vérifie chacun. La [checklist des réglages de confidentialité](@guide:ai-privacy-checklist) et la [checklist pour un usage sûr de l'IA](@res:safety) couvrent le reste.

## Pour aller plus loin

**Demande un recruteur sceptique.** Un modèle aimable peut accepter des réponses vagues. Dis-lui de demander « qu'as-tu fait exactement ? » dès qu'une action manque de clarté.

**Compare deux séances.** Utilise les mêmes cinq questions à un jour d'intervalle. Note les relances qui te prennent encore de court.

**Travaille la langue de l'entretien.** S'il doit se tenir dans une seconde langue, réponds dans cette langue et demande les corrections après la manche, pas pendant.

**Connais les limites.** L'IA ignore la grille de notation de cet employeur, et les informations publiques qu'elle avance sur une entreprise peuvent être périmées ou fausses. Vérifie-les sur les pages de l'entreprise. Un ami, un mentor ou un conseiller en orientation peut remarquer ce qu'un chat ne voit pas.

## À retenir

- Écris d'abord des histoires vraies, puis laisse l'IA les questionner.
- Une question à la fois, réponse à voix haute, retour ensuite.
- Retire les chiffres que tu ne peux pas justifier.
- Arrête-toi avant que tes réponses sonnent apprises par cœur.

Si la simulation a révélé une compétence manquante, planifie-la avec la [feuille de route d'apprentissage de 30 jours](@guide:ai-learning-roadmap). Pour d'autres formes de prompts réutilisables, vois l'[aide-mémoire de modèles de prompts](@res:prompts).

## Questions fréquentes

### L'IA peut-elle dire si je vais réussir l'entretien ?

Non. Elle ne connaît ni les autres candidats ni la façon dont l'employeur décide. Sers-t'en pour repérer les réponses peu claires.

### Est-ce tricher de s'entraîner avec l'IA ?

Répéter à l'avance, c'est se préparer. Utiliser une aide cachée pendant un entretien en direct est différent : suis donc les règles de l'employeur.

### Faut-il apprendre par cœur la meilleure réponse ?

Non. Le National Careers Service conseille de parler naturellement, et le MIT déconseille les textes appris par cœur. Retiens les points, pas les phrases.

### Et si j'ai peu d'expérience professionnelle ?

Utilise des exemples vrais tirés des études, du bénévolat ou de la maison, et dis clairement d'où ils viennent.
