---
id: ai-writing-detectors
title: Fiabilité des détecteurs de texte IA : ce que prouve un score
seo_title: Détecteur de texte IA : peut-on s'y fier ?
description: Un détecteur de texte IA donne une estimation, pas une preuve. Tests publiés, poids des faux positifs et méthode pour examiner un texte signalé.
order: 235
category: basics
tags: détecteurs d'IA|faux positifs|intégrité académique
tagkeys: ai-detectors|false-positives|academic-integrity
flow: Obtenir un score>Le traiter comme un indice>Réunir d'autres éléments>Parler avec l'auteur>Décider avec équité
glance: Un score est=une estimation, pas une preuve|Risque principal=accuser un véritable auteur|Meilleurs éléments=brouillons, sources, discussion
anchors: détecteur de texte IA|les détecteurs d'IA sont-ils fiables|faux positif d'un détecteur d'IA|fiabilité de la détection de texte IA
sources: OpenAI : un classifieur pour repérer le texte écrit par IA|https://openai.com/index/new-ai-classifier-for-indicating-ai-written-text/;;Aide OpenAI : enseignants et contenus générés par IA|https://help.openai.com/en/articles/8313351-how-can-educators-respond-to-students-presenting-ai-generated-content-as-their-own;;Weber-Wulff et al. : test d'outils de détection|https://arxiv.org/abs/2306.15666;;Liang et al. : détecteurs GPT et auteurs non natifs|https://arxiv.org/abs/2304.02819;;Université de Sydney : usage responsable de l'IA par les étudiants|https://www.sydney.edu.au/students/exams-assessments/responsible-ai-use.html;;Université Vanderbilt : désactivation du détecteur d'IA de Turnitin|https://www.vanderbilt.edu/brightspace/2023/08/16/guidance-on-ai-detection-and-why-were-disabling-turnitins-ai-detector/
related: ai-essay-rules, hallucination, spot-ai-images, safety
level: Débutant
value: Un calculateur exécutable de taux de base montrant combien de signalements visent de vrais auteurs avec des taux d'erreur supposés, plus une checklist d'examen équitable.
format: explainer-deep
opening: number-from-a-source
date: 2027-03-04
publish_at: 2027-03-04T10:00
verified: 2026-12-05
code_test: run
approved: 2026-12-05 owner standing rule 2026-12-04: web articles publish when QA passes; translation reviewed by a separate AI agent (owner decision 2026-12-05 relayed by coordinating session: no native review)
---

26 % et 9 %. Ce sont les chiffres qu'OpenAI a publiés pour son propre classifieur sur un jeu de test en anglais. Il a étiqueté 26 % des textes écrits par une IA comme « likely AI-written » (probablement écrit par une IA), et a donné cette même étiquette à 9 % des textes écrits par des humains. OpenAI a retiré l'outil le 20 juillet 2023, en invoquant son faible taux de réussite.

C'était un outil ancien : ces chiffres ne décrivent donc pas tous les produits actuels. La leçon reste valable : un **détecteur de texte IA** renvoie une supposition sur un texte. Il n'observe pas qui l'a écrit. Sers-toi d'un score comme d'une raison de regarder de plus près, jamais comme de la preuve elle-même.

## Ce qu'un détecteur peut savoir ou non

Un détecteur lit le texte terminé et compare ses motifs à ceux qu'il a appris sur des exemples. Il n'était pas là quand le texte a été écrit. Il ne voit ni les brouillons, ni les notes, ni l'auteur.

| Un résultat peut suggérer | Un résultat ne montre pas |
|---|---|
| La formulation ressemble à ce que l'outil considère comme produit par une machine | Qui a tapé les mots |
| Ce passage mérite peut-être un second regard | Qu'une règle a été enfreinte |
| L'estimation de l'outil pour cette version du texte | Si l'aide de l'IA était autorisée pour ce travail |
| Rien de certain quand le score est bas | Qu'une personne l'a écrit |

Les deux dernières lignes s'oublient vite. Un étudiant a pu utiliser un outil autorisé et le déclarer. Un score bas n'est pas non plus un certificat.

## Ce qu'ont trouvé les tests publiés

- **Un test sur plusieurs outils.** Weber-Wulff et ses collègues ont testé 12 outils publics et deux systèmes commerciaux sur des textes de l'ère ChatGPT. Ils ont conclu que les outils n'étaient ni précis ni fiables et tendaient à classer le texte comme écrit par un humain.
- **Auteurs non natifs.** Liang et ses collègues ont testé plusieurs détecteurs largement utilisés. Les textes d'auteurs dont l'anglais n'est pas la langue maternelle étaient régulièrement classés à tort comme générés par IA, alors que les textes de natifs étaient identifiés correctement. Les auteurs ont appelé à la prudence dans les contextes d'évaluation ou d'enseignement.
- **L'éditeur de ChatGPT.** Un article d'aide d'OpenAI destiné aux enseignants indique que ses recherches n'ont pas montré que les détecteurs étaient assez fiables pour juger des étudiants. Il avertit aussi qu'un texte humain est parfois signalé comme généré par IA.
- **Textes courts ou inhabituels.** OpenAI a indiqué que son classifieur n'était pas fiable sur les textes courts, moins bon hors de l'anglais et peu fiable sur le code.

Ces études datent de 2023. Les outils et les modèles ont changé depuis, dans les deux sens. Prends ces résultats comme la preuve de types d'échec connus, pas comme un classement actuel. Pour tout outil envisagé, demande sur quelles langues, quelles longueurs de texte et quels groupes d'auteurs sa précision annoncée a été testée.

## Pourquoi un petit taux d'erreur fait quand même du mal

Deux chiffres comptent. Le **taux de faux positifs** est la part des textes humains qui sont signalés. Le **taux de détection** est la part des textes d'IA qui sont signalés. Aucun des deux ne te dit la probabilité qu'un texte signalé précis soit réellement écrit par une IA. Elle dépend aussi de la fréquence des textes d'IA dans la pile.

L'université Vanderbilt l'a souligné en désactivant le détecteur d'IA de Turnitin en 2023. Elle a noté que Turnitin revendiquait un taux de faux positifs de 1 %. Appliqué aux 75 000 copies que l'université avait soumises en 2022, ce taux aurait pu représenter environ 750 copies mal étiquetées.

Tu peux essayer tes propres hypothèses avec ce court script. Toutes les valeurs d'entrée sont inventées pour l'illustration. Aucune ne mesure un produit.

```python
def review(total, ai_share, detection_rate, false_positive_rate):
    ai = total * ai_share
    human = total - ai
    true_flags = ai * detection_rate
    false_flags = human * false_positive_rate
    flagged = true_flags + false_flags
    wrong_share = false_flags / flagged if flagged else 0.0
    return round(flagged), round(false_flags), wrong_share

# Assumed values only, not measurements of a real tool
for ai_share in (0.50, 0.10, 0.02):
    flagged, wrong, share = review(1000, ai_share, 0.80, 0.02)
    print(f"AI share {ai_share:>4.0%}: {flagged:>3} flagged, "
          f"{wrong:>2} are human ({share:.0%} of flags)")
```

La sortie est la suivante :

```text
AI share  50%: 410 flagged, 10 are human (2% of flags)
AI share  10%:  98 flagged, 18 are human (18% of flags)
AI share   2%:  36 flagged, 20 are human (55% of flags)
```

L'outil est identique sur les trois lignes. Seule la part de texte d'IA a changé. Sur la dernière ligne, plus de la moitié des auteurs signalés n'ont rien fait de tel. Dans la vie réelle, tu connais rarement cette part : tu ne peux donc pas calculer les chances pour une personne donnée.

## Une manière équitable de traiter un signalement

Pour les enseignants, les éditeurs et les responsables, un signalement doit ouvrir une démarche, pas la clore.

1. Note l'outil, la date, le texte vérifié et la formulation exacte du résultat.
2. Vérifie la règle qui s'appliquait. L'aide de l'IA était-elle interdite, limitée ou autorisée avec déclaration ?
3. Ouvre les sources citées. Les références inventées sont une chose que tu peux vérifier directement. Vois [pourquoi l'IA invente des choses](@guide:hallucination).
4. Demande des brouillons, des notes ou l'historique des versions, en gardant à l'esprit que tout le monde ne les conserve pas.
5. Parle avec l'auteur de son argumentation et de la façon dont il l'a construite. Laisse-le répondre avant toute décision.
6. Suis la procédure publiée, recours compris. Ne fonde pas la conclusion sur le seul score.

La page étudiante de l'université de Sydney indique qu'un score de détecteur n'est pas le seul élément utilisé dans ses dossiers d'intégrité. D'autres établissements ont leurs propres procédures : lis la tienne.

Pense aussi à la confidentialité. Coller le travail de quelqu'un sur un site tiers l'envoie à cette entreprise. Vanderbilt a cité parmi ses inquiétudes un traitement des données peu clair. Consulte d'abord les outils approuvés par ton établissement et la [checklist de confidentialité IA](@guide:ai-privacy-checklist).

## Si ton propre texte a été signalé

Ne panique pas et n'invente rien. Demande quel outil a été utilisé, ce que disait le résultat et quels autres éléments existent. Rassemble tes brouillons, notes, sources et l'historique de tes fichiers. Explique ton raisonnement à voix haute. Si tu as utilisé l'IA d'une manière ou d'une autre, dis exactement comment.

Ne fais pas passer ton texte de détecteur en détecteur en le réécrivant jusqu'à ce que le score baisse. Cela modifie les éléments et n'apprend rien sur la paternité du texte. Pour les travaux à venir, apprends les règles de ton cours et garde une trace, comme dans [utiliser l'IA pour une dissertation sans tricher](@guide:ai-essay-rules).

## Pour aller plus loin

**La précision n'est pas un seul chiffre.** Un outil peut être réglé pour signaler moins. Il accuse alors moins de vrais auteurs et laisse passer plus de texte d'IA. Un fournisseur qui ne cite qu'un côté te raconte la moitié de l'histoire.

**Paternité mixte.** Beaucoup de textes sont en partie humains et en partie issus d'un outil : une suggestion grammaticale ici, une phrase traduite là. La question « est-ce écrit par une IA ? » n'a peut-être pas de réponse par oui ou non. Une politique claire sur l'aide autorisée fonctionne mieux qu'un verdict sur le style.

**Conception de l'évaluation.** Des brouillons par étapes, de brefs échanges oraux et des questions liées au travail fait en classe apportent une preuve directe de l'apprentissage. Les étudiants peuvent en être informés à l'avance.

**Les chatbots comme juges.** Demander à ChatGPT s'il a écrit un passage n'est pas un test. OpenAI indique que ces réponses n'ont aucune base fiable et peuvent être inventées.

**Les images sont un autre problème.** Les détecteurs de texte ne disent rien des photos. Vois [comment savoir si une image est générée par IA](@guide:spot-ai-images). Pour les habitudes quotidiennes, lis [utiliser l'IA en sécurité](@guide:safety), et pour les études, [IA pour étudiants](@guide:ai-tools-for-students).

## Questions fréquentes

### Un détecteur d'IA peut-il prouver qu'une personne a utilisé l'IA ?

Non. Il estime à partir du texte seul. Une preuve ou une conclusion équitable exige d'autres éléments, comme le récit de la personne, des brouillons ou des erreurs vérifiables, dans le cadre d'une procédure publiée.

### Pourquoi mon propre texte a-t-il été signalé ?

En général, on ne peut pas le savoir, car beaucoup d'outils n'expliquent pas leur résultat. Des recherches publiées ont montré que les textes en anglais de non natifs étaient plus souvent mal classés. OpenAI cite aussi une écriture très formatée ou très concise comme facteur possible.

### Les détecteurs payants sont-ils plus précis que les gratuits ?

Le prix seul ne le dit pas. L'étude de 2023 sur plusieurs outils incluait deux systèmes commerciaux et aboutissait quand même à une conclusion globale critique. Demande des tests indépendants sur des textes semblables aux tiens.

### Un détecteur fonctionne-t-il en vietnamien ou dans d'autres langues ?

Ne le suppose pas. OpenAI a signalé des performances plus faibles hors de l'anglais pour son propre classifieur. Pour tout autre outil, cherche des tests dans ta langue avant de t'y fier.
