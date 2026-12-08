---
id: tokens
title: Tokens en IA : 6 idées reçues qui coûtent cher
description: Six croyances courantes sur les tokens de l'IA, ce qui est vrai, les sources officielles, et une méthode pour compter et budgéter tes tokens toi-même.
date: 2026-11-18
order: 1
resource: tokens
related: context, caching, prompts
value: Un extrait de code vérifié pour compter les tokens, un calcul de coût détaillé pour des conversations qui s'allongent et une liste de pièges avec liens vers les sources primaires.
verified: 2026-12-04
code_test: run
updated: 2026-12-04
sources: sources: OpenAI: What are tokens and how to count them|https://help.openai.com/en/articles/4936856-what-are-tokens-and-how-to-count-them;;OpenAI tiktoken|https://github.com/openai/tiktoken;;Anthropic: Token counting|https://platform.claude.com/docs/en/build-with-claude/token-counting;;Anthropic: Context windows|https://platform.claude.com/docs/en/build-with-claude/context-windows;;Google Gemini API: Tokens|https://aistudio.google.com/docs/tokens
format: myth-fact
quiz: Laquelle de ces réponses compte dans les tokens d'une seule requête de chat ?|3|En plus du message que tu tapes, les messages précédents, les consignes système, les fichiers joints, les résultats d'outils et la réponse elle-même comptent aussi.|Seulement le message que tu viens de taper|Ton message et la réponse seulement|Les consignes, les messages précédents, les fichiers, les résultats d'outils et la réponse;;Pourquoi une réponse de deux lignes peut-elle quand même coûter cher ?|1|Certains modèles dépensent des tokens de raisonnement (thinking) avant de répondre, et ceux-ci peuvent compter dans la sortie.|Les tokens de raisonnement cachés peuvent compter dans la sortie|Le tokenizer facture à la ligne|Les réponses courtes sont facturées à un tarif plus élevé;;Un même décompte de tokens vaut-il pour tous les fournisseurs ?|2|Non : chaque famille de modèles a son propre tokenizer et son propre vocabulaire, donc le même texte donne des décomptes différents.|Oui, un token est une unité standard|Non, chaque famille découpe différemment|Seulement pour le texte en anglais
opening: generic-you-situation
---

Tu colles un long rapport dans un chat, tu demandes un résumé, la réponse tient en dix lignes, et tu en conclus que l'opération a coûté trois fois rien. Puis tu vois un avertissement de quota, une facture d'API plus salée que prévu, ou ce message : « maximum context length exceeded ». Rien n'est cassé. Tu as simplement compté en mots, alors que le modèle compte en **tokens**.

Un token (« jeton » en français) est un petit morceau de texte que le modèle lit et écrit. Il est produit par un programme, le *tokenizer*, qui découpe ton texte avant que le modèle ne le lise. Voici six idées reçues courantes à vérifier. Pour chacune : ce qui est vrai, et où vérifier.

## Six idées reçues sur les tokens

**Idée reçue 1 : « Un token, c'est un mot »**


**Ce qui est vrai :** Un mot court et fréquent tient souvent en un seul token, mais un mot long, un nom propre rare, un nombre ou un signe de ponctuation peuvent en demander plusieurs. La règle empirique d'OpenAI pour l'anglais courant : environ quatre caractères, soit à peu près trois quarts de mot, par token.

**Preuve :** L'article d'aide d'OpenAI [What are tokens and how to count them](https://help.openai.com/en/articles/4936856-what-are-tokens-and-how-to-count-them) donne cette règle et précise que les décomptes varient. Les tailles ci-dessous sont notre calcul à partir de cette règle, pas des mesures ; utilise-les pour des ordres de grandeur, pas davantage :

| Texte en anglais | Taille approximative en tokens |
| --- | --- |
| Un paragraphe d'environ 100 mots | 130 à 140 |
| Une page d'environ 500 mots | 650 à 700 |
| Un article de 5 000 mots | 6 500 à 7 000 |

**Idée reçue 2 : « Les tokens, c'est ce que je tape »**


**Ce qui est vrai :** Le décompte inclut les prompts système, les messages précédents, les fichiers joints, les résultats d'outils et la réponse elle-même. La plupart des API facturent l'entrée et la sortie séparément, et la sortie coûte en général plus cher par token.

**Preuve :** La documentation [Context windows](https://platform.claude.com/docs/en/build-with-claude/context-windows) d'Anthropic liste ce qui remplit la fenêtre, et la page tarifaire de ton fournisseur affiche des prix distincts pour l'entrée et la sortie. C'est aussi pour cela que la [fenêtre de contexte](@guide:context) se remplit plus vite qu'on ne le croit.

**Idée reçue 3 : « Une réponse courte, c'est une facture légère »**


**Ce qui est vrai :** Certains modèles dépensent des tokens en raisonnement interne avant de répondre. Ces tokens de réflexion peuvent compter dans la sortie et dans la fenêtre. Une réponse de deux lignes peut cacher beaucoup de travail.

**Preuve :** La page Context windows d'Anthropic décrit le traitement des tokens de réflexion dans la fenêtre. Les règles de facturation diffèrent selon le fournisseur et le modèle : lis les notes tarifaires du tien au lieu de supposer.

**Idée reçue 4 : « Tous les fournisseurs comptent pareil »**


**Ce qui est vrai :** Chaque famille de modèles a son tokenizer et son vocabulaire, donc le même texte donne des totaux différents. Les vocabulaires changent aussi d'une génération à l'autre au sein d'une même famille.

**Preuve :** La documentation [Token counting](https://platform.claude.com/docs/en/build-with-claude/token-counting) d'Anthropic couvre Claude, la bibliothèque open source [tiktoken](https://github.com/openai/tiktoken) couvre les encodages OpenAI, et Google documente séparément les [tokens Gemini](https://aistudio.google.com/docs/tokens). Anthropic indique aussi que Claude 4.7 et les versions suivantes utilisent un tokenizer plus récent, qui produit environ 30 % de tokens en plus pour le même texte : une ancienne estimation peut donc devenir fausse après une mise à jour de modèle.

**Idée reçue 5 : « Le français et le code coûtent comme l'anglais »**


**Ce qui est vrai :** Les tokenizers sont construits sur de vastes corpus où l'anglais domine souvent. Le vietnamien et beaucoup d'autres langues sont donc fréquemment découpés en davantage de morceaux. Le code et le JSON indenté ajoutent des tokens par l'indentation, les accolades, les guillemets et les noms longs. Il n'existe pas de multiplicateur unique fiable.

**Preuve :** Nous avons écrit 5 paires de phrases en anglais et en vietnamien, de même sens, et les avons comptées avec tiktoken 0.14.0 (2026-12-03). Totaux :

| Les mêmes 5 phrases | cl100k_base | o200k_base |
| --- | --- | --- |
| Anglais | 53 | 53 |
| Vietnamien (NFC, la forme usuelle) | 111 (2,09x) | 77 (1,45x) |
| Vietnamien (NFD, accents séparés) | 227 (4,28x) | 191 (3,60x) |

Les phrases et le script se trouvent dans le [code source du site](https://github.com/braydanamilio-spec/autoviral/blob/main/scripts/measure_vi_tokens.py). C'est un petit échantillon, sur deux encodages OpenAI seulement : vois-le comme un exemple et mesure ton propre texte (section suivante). Si un décompte te paraît anormalement élevé, essaie de normaliser en NFC avec `unicodedata.normalize("NFC", text)`.

**Idée reçue 6 : « Le décompte est exact »**


**Ce qui est vrai :** Les compteurs sont très utiles, mais pas parfaits pour une prévision de facture. Anthropic présente son décompte comme une estimation, et le chiffre réel peut différer légèrement.

**Preuve :** La page [Token counting](https://platform.claude.com/docs/en/build-with-claude/token-counting) d'Anthropic le dit en toutes lettres. Sers-toi du compteur pour planifier, et des champs d'usage renvoyés avec chaque réponse pour connaître la vérité.

## Vérifie par toi-même en cinq minutes

Installe la bibliothèque avec `pip install tiktoken`, puis lance ce script sur ton propre texte. Il ne compte que les encodages OpenAI.

```python
import tiktoken

enc = tiktoken.get_encoding("o200k_base")  # ou tiktoken.encoding_for_model("gpt-4o")
exemples = {
    "fr": "Où se trouve la gare la plus proche ?",
    "en": "Where is the nearest train station?",
    "code": "def add(a, b):\n    return a + b",
}
for nom, texte in exemples.items():
    print(nom, len(texte), "caractères ->", len(enc.encode(texte)), "tokens")
```

Comment lire le résultat : compare le nombre de caractères par token d'un exemple à l'autre. Si la ligne française ou la ligne de code donne moins de caractères par token que la ligne anglaise, tes propres données confirment l'idée reçue 5 pour cet encodage. Pour Claude ou Gemini, passe par les points d'accès des fournisseurs cités plus haut. Lance le script sur tes vrais prompts, pas sur nos exemples.

## Ce que coûte une conversation qui s'allonge

Prenons un calcul avec ses hypothèses. Tu colles un rapport de 3 000 mots, soit environ 4 000 tokens d'après la règle empirique (et sans doute davantage en français). Tes 50 mots de consigne font à peu près 70 tokens, le résumé de 200 mots environ 270. Ce premier tour envoie donc environ 4 070 tokens d'entrée et en reçoit environ 270 de sortie.

Tu poses une question de suivi dans la même conversation : beaucoup d'applications renvoient tout l'échange précédent, et le tour suivant démarre au-dessus de 4 300 tokens avant même que tu aies écrit un mot. Ouvrir une nouvelle conversation, ou repartir d'un court résumé écrit par toi, évite cette répétition. Si tu envoies les mêmes longues instructions à chaque requête, le [prompt caching](@guide:caching) peut baisser le prix de la partie répétée. Des demandes précises ([nos réflexes de prompt](@guide:prompts)) gardent entrée et sortie courtes, et la [récupération (RAG)](@guide:rag) n'envoie que les passages utiles au lieu du rapport entier.

## Pour aller plus loin

**Comment le décompte fonctionne vraiment.** La plupart des tokenizers reposent sur une forme de *byte pair encoding* : les suites de caractères fréquentes deviennent une seule entrée du vocabulaire, les rares sont découpées. C'est pourquoi `eau` peut tenir en un token alors qu'un nom de famille peu courant en demande plusieurs.

**Coût d'une longue conversation (hypothèses explicites).** Suppose une conversation qui démarre avec un prompt système de 1 000 tokens, où chaque tour ajoute 500 tokens (ton message plus la réponse), sans cache. Le tour *n* envoie environ 1 000 + 500 x (n - 1) tokens d'entrée. (Cette simplification ignore ton nouveau message dans le tour envoyé.) Sur 10 tours, tu es facturé pour environ 32 500 tokens d'entrée, alors que la conversation ne pèse qu'environ 6 000 tokens à la fin. Le coût vaut `(entrée x prix_entrée + sortie x prix_sortie) / 1 000 000`, avec les prix par million de tokens de la page tarifaire de ton fournisseur. Le même effet de cumul explique pourquoi les [agents IA](@guide:agents), qui renvoient l'historique à chaque étape, coûtent vite cher.

**Pièges à surveiller :**

- Estimer d'après le nombre de mots pour du français accentué, du code ou du JSON.
- Oublier l'entrée invisible : définitions d'outils, prompts système, documents récupérés.
- Réutiliser une ancienne estimation après un changement de tokenizer chez le fournisseur.
- Fixer une limite de sortie trop basse et obtenir une réponse coupée en pleine phrase.

**Quand ce conseil ne s'applique pas :** si tu utilises seulement une application de chat à abonnement fixe et que tu n'atteins jamais de limite, compter les tokens ne vaut pas ton temps. La règle des quatre caractères est aussi centrée sur l'anglais : pour le français, mesure.

## À retenir

- Un token est un morceau de texte, environ quatre caractères en anglais, jamais exactement un mot.
- L'entrée et la sortie sont toutes deux comptées, et en général toutes deux facturées.
- La langue, le code, la mise en forme et le tokenizer du modèle changent le décompte : utilise un vrai compteur quand cela compte.
- Conversations neuves, prompts ciblés et caching sont les économies les plus simples.

Envie d'un aide-mémoire d'une page ? Télécharge la [fiche gratuite sur les tokens](@res:tokens) ci-dessous et garde-la près de ton clavier.

*Mis à jour le 2026-12-04 : ajout de notre mesure sur le vietnamien, suppression d'une estimation sans source.*

## Sources

Dernière vérification : 2026-12-04.

- [OpenAI : What are tokens and how to count them](https://help.openai.com/en/articles/4936856-what-are-tokens-and-how-to-count-them)
- [OpenAI tiktoken sur GitHub](https://github.com/openai/tiktoken)
- [Anthropic : Token counting](https://platform.claude.com/docs/en/build-with-claude/token-counting)
- [Anthropic : Context windows](https://platform.claude.com/docs/en/build-with-claude/context-windows)
- [Google Gemini API : Tokens](https://aistudio.google.com/docs/tokens)

## Questions fréquentes

### Combien de tokens contiennent 1 000 mots ?

Pour de l'anglais ordinaire, environ 1 300 à 1 400 tokens, d'après la règle des trois quarts de mot par token. Le français et le code peuvent donner des totaux plus élevés : utilise le compteur de ton fournisseur pour un chiffre exact.

### Les espaces et la ponctuation comptent-ils comme des tokens ?

Oui, ils font partie du texte que traite le tokenizer. Les espaces sont généralement rattachées au mot suivant, et les signes de ponctuation forment souvent des tokens à part.

### Les images et les fichiers consomment-ils aussi des tokens ?

La plupart des modèles récents acceptent les images, les PDF et d'autres fichiers, qui sont eux aussi convertis en tokens. La quantité dépend du type de fichier, de sa taille et des règles du fournisseur : consulte la documentation de ton modèle.

### Pourquoi le même texte donne-t-il des décomptes différents selon les outils ?

Chaque famille de modèles a son propre tokenizer, avec son propre vocabulaire. Des vocabulaires différents découpent le même texte différemment, donc les totaux varient.

### Puis-je voir ma consommation de tokens dans une application de chat ?

Certaines applications affichent la consommation ou t'avertissent quand la conversation devient longue. Si la tienne ne le fait pas, estime avec la règle des quatre caractères ou colle ton texte dans un compteur de tokens fourni par le fournisseur.
