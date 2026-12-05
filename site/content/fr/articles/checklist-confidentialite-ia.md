---
id: ai-privacy-checklist
title: Confidentialité IA : la checklist des réglages en 10 minutes
description: Checklist des réglages de confidentialité IA pour ChatGPT, Claude et Gemini. Vérifiez entraînement, mémoire, historique et partage en dix minutes environ.
date: 2027-01-18
publish_at: 2027-01-18T10:00
order: 126
category: basics
tags: vie privée|réglages|sécurité
tagkeys: privacy|settings|safety
flow: Ouvrir les réglages>Vérifier l'entraînement>Revoir la mémoire>Nettoyer l'historique>Prendre des habitudes
glance: Temps nécessaire=Environ dix minutes|Couvre=ChatGPT, Claude, Gemini|Idée clé=Réglages et habitudes
anchors: checklist de confidentialité IA|réglages de confidentialité IA|confidentialité ChatGPT|checklist vie privée IA
sources: Aide OpenAI : contrôles des données dans ChatGPT|https://help.openai.com/en/articles/7730893-data-controls-in-chatgpt;;Centre de confidentialité Claude : mes données servent-elles à entraîner les modèles ?|https://privacy.claude.com/en/articles/10023580-is-my-data-used-for-model-training;;Aide Google Gemini : activité dans les applications Gemini|https://support.google.com/gemini/answer/13278892;;Cadre de gestion des risques de l'IA du NIST|https://www.nist.gov/itl/ai-risk-management-framework
related: safety, hallucination, context, prompts
level: Débutant
verified: 2026-12-02
value: Un script local de masquage à copier-coller et un tableau vert/orange/rouge de classification des données, fondés sur des détails de réglages revérifiés dans les pages d'aide des fournisseurs le 2026-12-02.
format: checklist
opening: myth
approved: 2026-12-05 owner standing rule 2026-12-04: web articles publish when QA passes; translation reviewed by a separate AI agent (owner decision 2026-12-05 relayed by coordinating session: no native review)
---

Le mythe : « J'ai désactivé l'entraînement, donc mes conversations sont privées. » Désactiver l'amélioration du modèle change la façon dont les futures conversations peuvent être utilisées. Cela ne supprime pas les conversations enregistrées, ne les masque pas à tous les systèmes et ne protège pas un compte auquel quelqu'un d'autre peut se connecter. Cette **checklist des réglages de confidentialité IA** est une mise au point de dix minutes pour les comptes que vous avez déjà, regroupée pour que vous puissiez cocher les points. Les noms de menus et les réglages par défaut changent : traitez donc les étapes comme des termes de recherche et confirmez chacune sur la page d'aide actuelle du fournisseur.

Aucun réglage ne rend le partage de données sensibles sans risque. La meilleure mesure de confidentialité reste de ne pas coller ce que vous ne pourriez pas vous permettre de voir fuiter. Notre guide pour [utiliser l'IA en sécurité](@guide:safety) et l'article [ChatGPT est-il sûr ?](@guide:is-chatgpt-safe) abordent cet état d'esprit.

## La checklist

Lancez un minuteur et parcourez chaque groupe pour chaque assistant que vous utilisez.

### Groupe 1 : Compte

- [ ] Je sais s'il s'agit d'un compte personnel, professionnel ou scolaire. Les offres professionnelles et entreprise relèvent souvent de conditions distinctes, et un administrateur peut contrôler certains réglages.
- [ ] Le compte a un mot de passe robuste et unique et la validation en deux étapes.
- [ ] J'ai supprimé les liens partagés dont je n'ai plus besoin.
- [ ] J'ai passé en revue les applications connectées, les plugins et les extensions de navigateur, et retiré ceux que je n'utilise pas.

### Groupe 2 : Entraînement et mémoire

- [ ] J'ai trouvé le réglage d'entraînement ou « améliorer le modèle » et j'ai choisi délibérément.
- [ ] J'ai trouvé le réglage de mémoire et décidé si je veux une personnalisation entre les conversations.
- [ ] Je sais quel mode de conversation est temporaire ou incognito, et je l'utilise pour les questions sensibles ponctuelles.

### Groupe 3 : Historique

- [ ] J'ai décidé combien de temps les conversations doivent être conservées et activé la suppression automatique là où le produit la propose.
- [ ] J'ai supprimé les anciennes conversations contenant des informations personnelles.
- [ ] Je comprends que supprimer une conversation la retire de ma vue, pas forcément de partout d'un seul coup.

### Groupe 4 : Habitudes

- [ ] J'ai noté ma liste de ce que je ne colle pas : mots de passe, numéros de carte et d'identité, données de santé et tout ce que je suis tenu de protéger.
- [ ] Je masque les noms, adresses et numéros de compte avant de coller (script ci-dessous).
- [ ] Je ne colle que le paragraphe qui compte, pas le fichier entier.
- [ ] J'ai programmé un rappel pour recommencer dans quelques mois.

## Où se trouvent les réglages, assistant par assistant

Les noms proviennent des pages d'aide des fournisseurs au moment de la rédaction, mais ils ont déjà changé par le passé. Les libellés de l'interface sont donnés en anglais.

| Assistant | Où regarder | Ce que dit la page d'aide | Source |
| --- | --- | --- | --- |
| ChatGPT | Settings, Data controls | Dans les espaces personnels Free, Plus et Pro, le partage pour améliorer le modèle est activé par défaut ; désactivez « Improve the model for everyone » et vous gardez l'historique. La mémoire est un contrôle distinct. Les conversations temporaires n'utilisent ni historique, ni souvenirs, ni amélioration du modèle, mais peuvent être conservées jusqu'à 30 jours pour la sécurité. | [OpenAI](https://help.openai.com/en/articles/7730893-data-controls-in-chatgpt) |
| Claude | Privacy settings | Dans les offres grand public (Free, Pro, Max), vous choisissez si les conversations et les sessions de code peuvent améliorer Claude (option appelée Model Improvement). Les conversations incognito ne sont pas utilisées même quand elle est activée. Les conversations signalées peuvent tout de même servir au travail de sécurité. Claude for Work et l'API ont des conditions distinctes. | [Anthropic](https://privacy.claude.com/en/articles/10023580-is-my-data-used-for-model-training) |
| Gemini | Gemini Apps Activity (Keep Activity) | Détermine si les conversations sont enregistrées dans votre compte Google. Les réglages par défaut dépendent du compte et de la région. Quand l'option est désactivée, les conversations peuvent encore être conservées pendant une durée limitée. La suppression automatique et « désactiver et supprimer » existent. Les comptes professionnels et scolaires peuvent ne pas autoriser de changement. | [Google](https://support.google.com/gemini/answer/13278892) |

## Ce que fait et ne fait pas chaque contrôle

| Contrôle | Ce qu'il fait en général | Ce qu'il ne fait pas |
| --- | --- | --- |
| Refus de l'entraînement | Empêche l'utilisation des futures conversations pour améliorer les modèles | Retirer les données déjà utilisées ou stockées |
| Mémoire désactivée | Arrête la personnalisation entre conversations | Supprimer à lui seul les anciennes conversations |
| Conversation temporaire ou incognito | Évite la mémoire et l'usage pour l'entraînement | Rendre le contenu invisible pour tous les systèmes |
| Suppression d'une conversation | La retire de votre vue et de votre historique | Garantir un effacement instantané partout |
| Sécurité renforcée du compte | Protège contre une connexion à votre place | Contrôler ce que le fournisseur fait des données |

## Pour aller plus loin : classer d'abord, nettoyer ensuite

Les réglages n'aident que si vous savez ce que vous protégez. Une règle à trois couleurs permet de décider en quelques secondes.

| Couleur | Exemples | Règle |
| --- | --- | --- |
| Vert | Texte public, vos propres écrits publiés | Collez librement |
| Orange | Notes internes, noms, brouillons, tout ce qui concerne des clients | Masquez, utilisez le mode temporaire ou un compte professionnel approuvé |
| Rouge | Mots de passe, numéros de carte et d'identité, données de santé, données réglementées ou protégées par contrat | Ne jamais coller dans une conversation grand public |

Ce script Python masque les motifs évidents sur votre propre ordinateur avant que vous ne colliez. Enregistrez-le sous `scrub.py` et lancez `python3 scrub.py < draft.txt`.

```python
import re, sys

# L'ordre compte : les cartes d'abord, pour que le motif téléphone ne les avale pas.
PATTERNS = [
    ("EMAIL", r"[\w.+-]+@[\w-]+\.[\w.-]+"),
    ("CARD", r"\b(?:\d[ -]?){13,19}\b"),
    ("IBAN", r"\b[A-Z]{2}\d{2}[A-Z0-9]{11,30}\b"),
    ("PHONE", r"\+?\d[\d\s().-]{7,}\d"),
]

text = sys.stdin.read()
for label, pattern in PATTERNS:
    text = re.sub(pattern, f"[{label}]", text)
print(text, end="")
```

Il ne repère ni les noms, ni les adresses postales, ni les secrets écrits en texte libre : relisez donc le résultat avant de coller. C'est un filet de sécurité, pas une garantie.

Des détails qui surprennent, tirés des pages des fournisseurs ci-dessus et vérifiés le 2026-12-02 (les conditions changent) :

- **Temporaire ne veut pas dire conservation nulle.** OpenAI indique que les conversations temporaires peuvent être conservées jusqu'à 30 jours pour des raisons de sécurité, même si elles ne servent pas à améliorer les modèles.
- **Les boutons d'avis peuvent copier une conversation entière.** La page d'Anthropic indique qu'un pouce levé ou baissé conserve la conversation concernée jusqu'à cinq ans.
- **Enregistrer une conversation temporaire change son statut.** OpenAI précise qu'une conversation temporaire enregistrée suit vos réglages habituels.
- **Un contenu collé peut transporter des instructions.** Un texte caché dans des documents ou des pages web peut orienter un assistant, un risque appelé injection de prompt. Vérifiez aussi les réponses ; le [guide sur les hallucinations](@guide:hallucination) montre comment, et ce que vous avez écrit auparavant reste dans le contexte de la conversation ([guide de la fenêtre de contexte](@guide:context)).

Si vous utilisez l'IA au travail, suivez d'abord la politique de votre employeur. Pour des prompts qui évitent complètement les informations privées, voyez le [guide des prompts](@guide:prompts) et le guide d'ingénierie des prompts. L'article sur les meilleurs outils d'IA gratuits indique ce que les offres gratuites demandent généralement en contrepartie. Le [cadre de gestion des risques de l'IA du NIST](https://www.nist.gov/itl/ai-risk-management-framework) est une référence neutre pour réfléchir aux risques.

**Quand cela ne s'applique PAS.** Sur un compte professionnel ou scolaire géré, la politique et le contrat de votre administrateur priment sur les interrupteurs personnels : interrogez-le d'abord. Et aucun réglage n'aide si quelqu'un d'autre accède à votre compte, la validation en deux étapes passe donc en premier.

## Faites votre mise au point maintenant

Imprimez ou enregistrez la [checklist de sécurité](@res:safety) gratuite, ouvrez les réglages de chaque assistant et cochez les groupes pendant que le minuteur tourne.

## À retenir

- La confidentialité a deux moitiés : les réglages du fournisseur et ce que vous choisissez de coller.
- Repérez dans chaque assistant le réglage d'entraînement, la mémoire, l'historique et le mode de conversation temporaire.
- Refuser l'entraînement affecte l'usage futur et n'efface pas tout.
- Le type de compte compte : les comptes professionnels et scolaires suivent d'autres règles.
- Masquez les informations personnelles avant de coller et revoyez vos réglages tous les quelques mois.

## Questions fréquentes

### Comment empêcher ChatGPT de s'entraîner sur mes conversations ?
Dans les réglages Data controls de ChatGPT, désactivez l'option qui concerne l'amélioration du modèle pour tout le monde. Les conversations temporaires sont également décrites comme non utilisées pour l'entraînement. Consultez la page d'aide actuelle d'OpenAI, car les noms de menus changent.

### Désactiver l'entraînement supprime-t-il mes anciennes conversations ?
Non. Cela touche en général l'usage des futures conversations, et vos conversations enregistrées restent jusqu'à ce que vous les supprimiez. La suppression est une étape distincte.

### La conversation incognito ou temporaire est-elle totalement privée ?
Non. Ces modes évitent généralement la mémoire et l'usage pour améliorer le modèle, mais les fournisseurs peuvent toujours traiter la conversation pour répondre, et des règles d'examen de sécurité peuvent s'appliquer. N'y voyez pas une autorisation de coller des secrets.

### Les comptes d'IA professionnels ou scolaires sont-ils différents ?
Souvent oui. Les offres entreprise et éducation s'accompagnent fréquemment de conditions de données distinctes, et les administrateurs peuvent contrôler les réglages. Interrogez votre service informatique ou lisez la documentation de l'offre.

### Que ne faut-il jamais coller dans une conversation avec une IA ?
Les mots de passe, les numéros de comptes financiers, les numéros d'identité officiels, les données confidentielles de clients et tout ce que la loi ou un contrat vous oblige à protéger. Dans le doute, masquez ou laissez de côté.
