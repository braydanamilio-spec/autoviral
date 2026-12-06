---
title: Créer un chatbot FAQ simple pour une boutique, avec relais humain
seo_title: Chatbot FAQ simple pour ta boutique
description: Construis un chatbot FAQ en Python pour une boutique ou un site : réponses approuvées, relais clair vers une personne, tests et limites honnêtes.
tags: chatbot FAQ|petite entreprise|Python
tagkeys: chatbot|small-business|python
flow: Collecter les questions>Définir le relais humain>Lancer le code>Le casser>Publier
glance: Nécessite=la bibliothèque standard de Python|Répond=uniquement avec du texte approuvé|En cas de doute=demander ou passer le relais
anchors: chatbot FAQ|chatbot simple pour un site|chatbot de service client pour petite boutique|chatbot avec transfert à un humain
level: Débutant
value: Un comparateur exécutable avec ses tests, y compris les cas d'égalité et de relais humain, et un compte rendu honnête des échecs de la recherche par mots-clés.
format: mini-project
order: 241
category: workflows
sources: Python: unicodedata|https://docs.python.org/3/library/unicodedata.html;;EU AI Act Service Desk: Article 50|https://ai-act-service-desk.ec.europa.eu/en/ai-act/article-50;;Claude: reduce hallucinations|https://platform.claude.com/docs/en/test-and-evaluate/strengthen-guardrails/reduce-hallucinations;;OWASP: LLM01 Prompt Injection|https://genai.owasp.org/llmrisk/llm01-prompt-injection/
related: ai-for-small-business, hallucination, clean-csv, ai-music-rights, llm-eval, prompt-injection
opening: situation
date: 2027-03-16
publish_at: 2027-03-16T10:00
verified: 2026-12-05
code_test: run
id: faq-chatbot
approved: 2026-12-05 owner standing rule 2026-12-04: web articles publish when QA passes; translation reviewed by a separate AI agent (owner decision 2026-12-05 relayed by coordinating session: no native review)
---

Un client écrit la nuit pour demander si vous livrez, et personne ne répond avant le matin. Pour une petite boutique, un **chatbot FAQ** simple peut couvrir ce cas : il garde une courte liste de réponses approuvées, associe la question à l'une d'elles et transmet tout le reste à une personne. Il n'a pas besoin d'un modèle de langage et ne peut pas inventer une politique de retour, puisqu'il ne fait que répéter le texte que tu as écrit.

Ci-dessous, tu en construis un en Python pur, tu le testes et tu décides comment le placer devant les clients.

## Choisir le type de bot

| Type | Comment il répond | Risque principal |
| --- | --- | --- |
| Boutons de menu | Le client touche un choix | Ne gère pas le texte libre |
| Comparateur de mots-clés (ce projet) | Trouve la réponse approuvée la plus proche | Comprend mal les formulations inhabituelles |
| Modèle de langage sur tes documents | Rédige une nouvelle phrase | Peut affirmer des choses fausses |

Commence par le plus simple qui couvre tes questions courantes. Si tu ajoutes un modèle plus tard, lis d'abord pourquoi [l'IA invente des choses](@guide:hallucination).

## Étape 1 : collecter de vraies questions

Parcours les messages que tu as le droit d'utiliser et regroupe-les. Retire les noms, numéros de téléphone et adresses. Les horaires, la livraison, les retours et le paiement sont des groupes typiques, mais utilise ce que demandent tes propres clients.

Pour chaque groupe, écris une réponse approuvée par le responsable. Garde-la courte et mets-y les faits. Tout ce qui change souvent, comme le stock ou l'état d'une commande, ne doit pas être une réponse fixe.

## Étape 2 : décider ce qui va à une personne

Écris cette liste avant tout code :

- litiges d'argent et remboursements ;
- marchandises abîmées ou manquantes ;
- colère ou réclamations ;
- tout ce qui touche à la santé, à la sécurité ou au droit ;
- un client qui demande à parler à un humain ;
- toute question que le bot ne sait pas associer clairement.

Le relais doit arriver à quelqu'un. Dis quand attendre une réponse et surveille la file d'attente.

## Étape 3 : lancer le code

Enregistre ceci sous `faq_bot.py` et lance `python3 faq_bot.py`. Il n'utilise que la bibliothèque standard. La boutique et ses règles sont inventées. Le code et ses messages sont en anglais ; en l'adaptant, écris tes réponses et tes mots-clés dans ta langue.

```python
import re
import unicodedata

# Made-up shop data. Replace with your real, approved answers.
FAQ = {
    "hours": ("opening hours open close time",
              "We are open 9:00 to 18:00, Monday to Saturday."),
    "shipping": ("shipping delivery ship long arrive parcel",
                 "Delivery usually takes 2 to 4 working days."),
    "returns": ("return exchange send back size wrong",
                "You can return unused items within 14 days with the receipt."),
    "payment": ("pay payment card cash transfer",
                "We accept bank transfer, card and cash on delivery."),
}
HUMAN = {"refund", "complaint", "broken", "damaged", "angry", "human", "staff"}
HANDOFF = "I will pass this to our staff. Please leave your order number."
UNSURE = "I am not sure I understood. Ask about hours, delivery, returns or payment, or type 'staff'."


def words(text):
    text = unicodedata.normalize("NFD", text.lower())
    text = "".join(c for c in text if not unicodedata.combining(c))
    return set(re.findall(r"[a-z0-9]+", text))


def reply(message):
    asked = words(message)
    if asked & HUMAN:
        return "handoff", HANDOFF
    scores = {key: len(asked & words(keys)) for key, (keys, _) in FAQ.items()}
    best = max(scores.values())
    winners = [key for key, score in scores.items() if score == best]
    if best == 0 or len(winners) > 1:
        return "unsure", UNSURE
    return winners[0], FAQ[winners[0]][1]


TESTS = [
    ("What time do you open?", "hours"),
    ("How long does delivery take?", "shipping"),
    ("Can I exchange the wrong size?", "returns"),
    ("Can I pay by card?", "payment"),
    ("My parcel arrived broken", "handoff"),
    ("I want a refund", "handoff"),
    ("Do you sell gift wrapping?", "unsure"),
    ("Can I pay for shipping?", "unsure"),
]

for message, expected in TESTS:
    intent, text = reply(message)
    assert intent == expected, (message, intent, expected)
    print(f"{message!r} -> {intent}")
print("all", len(TESTS), "tests passed")
```

La fonction `words` met le message en minuscules et retire les accents avec le module [`unicodedata`](https://docs.python.org/3/library/unicodedata.html) de Python. `reply` cherche d'abord les mots de relais. Sinon, elle compte les mots-clés communs et ne répond que si un seul sujet l'emporte. Une égalité ou aucune correspondance donne « unsure » (incertain). Dans ce script, « unsure » ne fait qu'envoyer un message : ta version réelle doit aussi placer cette conversation dans la file de l'équipe. Les mots de relais doivent correspondre exactement : « refunds » ne correspond pas à « refund » tant que tu ne l'ajoutes pas.

## Étape 4 : le casser exprès

Les huit tests montrent seulement que ces huit messages se comportent comme prévu. Ils ne disent rien de la fréquence à laquelle le bot a raison avec de vrais clients. Essaie des fautes de frappe, deux questions dans un message, de l'argot et des négations comme « I do not want to return it » (je ne veux pas le retourner). Ce dernier recevra quand même la réponse sur les retours, parce que compter des mots ignore le sens.

Chaque fois que tu trouves un raté, ajoute le message à `TESTS`, puis modifie les mots-clés jusqu'à ce que tous les tests passent de nouveau. C'est la même habitude qu'avec [un petit jeu d'évaluation](@guide:llm-eval). Relis régulièrement les messages sans correspondance : ils montrent les réponses qui manquent.

Résiste à l'envie d'ajouter comme mots-clés des termes très courants tels que « the » ou « you ». Ils gonflent le score de mauvais sujets.

## Étape 5 : le placer devant les clients

Le script n'a pas de fenêtre de discussion. Les voies courantes sont les fonctions de réponse automatique de la plateforme où les clients t'écrivent déjà, un service de widget de chat, ou ton propre petit service web qui appelle `reply`. Vérifie ce que ta plateforme autorise et ce que disent ses règles avant de connecter quoi que ce soit. Si tu fais le branchement toi-même, les prochaines choses à apprendre sont [ce qu'est une API](@guide:what-is-api) et comment [vérifier des webhooks](@guide:webhook).

Quelle que soit la voie :

- dis dès le début qu'il s'agit d'un assistant automatique ;
- propose un moyen visible de joindre une personne ;
- ne demande ni mots de passe, ni numéros de carte, ni pièces d'identité dans le chat ;
- ne conserve que les messages nécessaires et limite qui peut les lire.

Sur la transparence, l'[article 50 du règlement européen sur l'IA](https://ai-act-service-desk.ec.europa.eu/en/ai-act/article-50) dit que les fournisseurs doivent concevoir les systèmes d'IA qui interagissent directement avec des personnes de sorte qu'elles soient informées qu'elles ont affaire à un système d'IA, sauf si cela est évident. Savoir si un comparateur à base de règles compte comme système d'IA, et quelles règles s'appliquent là où tu vends, sont des questions auxquelles ce guide ne répond pas. Annoncer aux clients que c'est automatique reste de toute façon un réflexe raisonnable, et ceci n'est pas un conseil juridique.

## Si tu ajoutes plus tard un modèle de langage

Un modèle gère mieux la variété des formulations, mais apporte de nouveaux modes de défaillance. Le guide d'Anthropic pour [réduire les hallucinations](https://platform.claude.com/docs/en/test-and-evaluate/strengthen-guardrails/reduce-hallucinations) suggère d'autoriser explicitement le modèle à dire qu'il ne sait pas. L'OWASP décrit l'[injection de prompt](https://genai.owasp.org/llmrisk/llm01-prompt-injection/), où une entrée modifie le comportement du modèle de façon non voulue, et dit qu'il n'est pas clair qu'il existe une prévention infaillible. Ses mesures d'atténuation consistent notamment à limiter les privilèges du modèle et à exiger une approbation humaine pour les actions à haut risque.

Une conception prudente garde tes réponses approuvées comme seule source, laisse le modèle choisir parmi elles au lieu d'écrire librement, et ne le laisse jamais émettre de remboursements ni modifier des commandes. Vois [comment limiter l'injection de prompt](@guide:prompt-injection) pour en savoir plus.

## Pour aller plus loin

Associer par le sens plutôt que par les mots exacts est possible avec les [embeddings](@guide:embeddings). Répondre à partir de documents plus longs mène à la [recherche documentaire, construite pas à pas](@guide:rag-hands-on-tutorial). Avant l'un ou l'autre, vérifie que la version simple échoue réellement : le journal des messages sans correspondance te le dira. Pour d'autres endroits où l'IA peut aider une boutique, vois [l'IA pour petite entreprise](@guide:ai-for-small-business).

## Le garder exact

Confie la responsabilité des réponses à une personne. Quand une règle de prix, un transporteur ou le calendrier des jours fériés change, mets le bot à jour le jour même et relance les tests. Une mauvaise réponse automatique peut coûter plus cher qu'une réponse tardive. Garde un moyen simple d'éteindre le bot.

## Questions fréquentes

### Faut-il payer un modèle d'IA ?

Pas pour cette version. Le comparateur fonctionne sans modèle ni réseau. L'hébergement et les plateformes de chat ont leurs propres conditions.

### Peut-il consulter l'état d'une commande ?

Pas tel qu'il est écrit. Il faudrait une connexion à ton système de commandes et un moyen de confirmer qui demande : au début, transmets à une personne.

### Avec combien de réponses commencer ?

Seulement les questions que tu reçois souvent et auxquelles tu peux répondre pareil à chaque fois. Une liste courte et juste est plus facile à entretenir.

### Et si deux sujets correspondent ?

Le code répond qu'il n'est pas sûr et énumère les sujets. Deviner entre deux réponses est pire que redemander.
