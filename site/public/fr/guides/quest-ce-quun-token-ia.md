# C'est quoi un token en IA ? Le guide simple

> C'est quoi un token en IA ? Le jeton est l'unité de texte que les modèles lisent et facturent. Apprends à l'estimer et à en dépenser moins.

Si tu as déjà utilisé ChatGPT, Claude ou Gemini, tu as croisé le mot **token**. Il apparaît sur les pages de tarifs, dans les limites d'utilisation et dans des messages d'erreur comme « maximum context length exceeded ». Pourtant, la plupart des explications l'esquivent ou l'enterrent sous les formules. Alors, c'est quoi un token en IA ? Ce guide répond en langage simple, t'apprend à l'estimer sans aucun outil et te donne des réflexes concrets pour gagner du temps et de l'argent.

## C'est quoi un token en IA ?

Un token (en français, on dit aussi « jeton ») est la plus petite unité de texte avec laquelle un modèle de langage travaille. Avant qu'un modèle lise ton message, un programme appelé **tokenizer** (ou tokeniseur) découpe le texte en morceaux. Ces morceaux, ce sont les tokens. Le modèle ne voit jamais des lettres ou des phrases entières comme toi. Il voit une suite d'identifiants, c'est-à-dire de simples nombres qui renvoient à des entrées d'un vocabulaire fixe.

Un token peut être :

- un mot courant entier, comme `le` ou `eau`
- un fragment d'un mot long ou rare, comme `anti` + `constitution` + `nelle` + `ment`
- un seul caractère ou un signe de ponctuation
- une espace collée au mot qui suit
- un bout de code, comme `def` ou `();`

Le découpage exact dépend du tokenizer du modèle. Chaque famille de modèles a le sien : une même phrase peut donc produire un nombre de tokens différent selon le produit que tu utilises.

## Comment estimer des tokens rapidement

Pas besoin de logiciel pour une estimation grossière. L'[article d'aide d'OpenAI sur les tokens](https://help.openai.com/en/articles/4936856-what-are-tokens-and-how-to-count-them) donne une règle empirique pour un texte anglais ordinaire : **un token représente environ quatre caractères, soit environ trois quarts de mot**. Voici ce que cela donne :

| Texte | Taille approximative en tokens |
| --- | --- |
| Une phrase courte | 15 à 25 |
| Un paragraphe d'environ 100 mots | 130 à 140 |
| Une page d'environ 500 mots | 650 à 700 |
| Un article de 5 000 mots | 6 500 à 7 000 |

Prends ces chiffres comme des ordres de grandeur. Le décompte réel varie selon le vocabulaire, la mise en forme et la langue. Pour un chiffre exact, utilise le compteur de ton fournisseur : Anthropic propose un [point d'accès de comptage de tokens](https://platform.claude.com/docs/en/build-with-claude/token-counting), OpenAI publie la bibliothèque open source [tiktoken](https://github.com/openai/tiktoken), et l'API Gemini de Google a une [méthode de comptage](https://aistudio.google.com/docs/tokens).

## Pourquoi le français et le code coûtent souvent plus

Les tokenizers sont construits à partir de grandes collections de textes, où l'anglais domine généralement. Résultat : un mot anglais tient souvent en un seul token, alors qu'un mot français, avec ses accents, ses accords et ses terminaisons, est plus souvent découpé en plusieurs morceaux. Une même idée exprimée dans deux langues peut donc consommer un nombre de tokens sensiblement différent. L'écart dépend du tokenizer, il n'existe donc pas de multiplicateur universel auquel te fier.

Le code et les données structurées se comportent de façon voisine. L'indentation, les accolades, les guillemets et les noms de variables à rallonge ajoutent tous des tokens. Un fichier JSON très imbriqué peut être bien plus lourd que la même information présentée sous forme de courte liste.

La leçon pratique : **mesure, ne devine pas**, surtout si tu travailles en plusieurs langues ou si tu colles beaucoup de code.

## Pourquoi les tokens comptent

### 1. Les tokens déterminent le prix

La plupart des API d'IA facturent au token. Tu paies en général un tarif pour les **tokens d'entrée** (ce que tu envoies) et un autre, souvent plus élevé, pour les **tokens de sortie** (ce que le modèle écrit). Les abonnements des applications de chat masquent cela derrière un prix mensuel, mais ils limitent quand même ton usage, et ces limites sont liées à la consommation de tokens.

### 2. Les tokens fixent la limite de mémoire

Chaque modèle possède une **fenêtre de contexte**, c'est-à-dire le nombre maximal de tokens qu'il peut traiter dans une même conversation. Ton prompt, les messages précédents, les fichiers joints et la réponse du modèle comptent tous. Quand tu atteins la limite, l'application refuse, supprime les anciens messages ou les résume. Notre guide sur la [fenêtre de contexte](https://aistepguide.com/fr/guides/fenetre-de-contexte-expliquee/) détaille ce point.

### 3. Les tokens influencent la vitesse

Un modèle génère le texte token par token. Une réponse plus longue met plus de temps à arriver, et une entrée plus longue met plus de temps à être traitée. Pour des réponses plus rapides, demande des sorties plus courtes.

### 4. Les tokens influencent la qualité

Plus de tokens ne veut pas dire mieux. Un énorme prompt confus peut noyer la consigne importante. Donner au modèle exactement ce qu'il lui faut, et rien de plus, améliore souvent la réponse en plus de réduire le coût.

## Comment dépenser moins de tokens

Voici des réflexes qui fonctionnent avec presque tous les outils.

1. **Ouvre une nouvelle conversation pour chaque nouveau sujet.** Une longue conversation est renvoyée au modèle à chaque tour : les vieux messages hors sujet continuent donc de te coûter.
2. **Précise la sortie attendue.** « Résume en cinq puces » coûte moins cher et sert davantage qu'une demande ouverte.
3. **Ne colle que le nécessaire** (nos [réflexes pour écrire un prompt](https://aistepguide.com/fr/guides/mieux-ecrire-ses-prompts/) montrent comment). Au lieu d'un document entier, colle la section utile, ou demande au modèle de partir d'un court résumé que tu as écrit.
4. **Supprime le superflu.** Signatures d'e-mail, en-têtes répétés et longs avertissements ajoutent des tokens sans ajouter de sens.
5. **Structure intelligemment.** Une liste à puces bien tenue est en général plus légère que de longs paragraphes de contexte, mais un JSON profondément imbriqué peut être plus lourd que du texte brut.
6. **Réutilise les consignes stables.** Si tu envoies chaque fois les mêmes longues instructions, regarde du côté du [prompt caching](https://aistepguide.com/fr/guides/prompt-caching-explique/), que de nombreux fournisseurs proposent pour réduire le coût du texte répété.
7. **Choisis la bonne taille de modèle.** Les petits modèles coûtent moins cher par token et suffisent souvent pour des tâches simples comme la classification ou la mise en forme.

## Idées reçues fréquentes

**« Un token égale un mot. »** Faux. Les mots courts et fréquents tiennent souvent en un token, mais les mots longs, les noms propres et les nombres peuvent en demander plusieurs.

**« Les tokens, c'est seulement ce que je tape. »** Faux aussi. Les instructions système, les messages précédents, les fichiers importés, les résultats d'outils et la réponse du modèle comptent tous.

**« Si la réponse est courte, la facture est petite. »** Certains modèles dépensent des tokens supplémentaires en raisonnement interne avant de répondre, et ces tokens de raisonnement peuvent être facturés comme des tokens de sortie. Consulte la documentation de ton fournisseur pour savoir comment cela fonctionne avec le modèle que tu utilises.

**« Tous les fournisseurs comptent pareil. »** Non. Vérifie toujours le compteur du modèle précis que tu utilises.

## Un petit exemple chiffré

Imagine que tu colles un rapport de 3 000 mots et que tu demandes un résumé. Avec la règle empirique, le rapport pèse environ 4 000 tokens. Tu ajoutes une consigne de 50 mots, soit environ 70 tokens, et tu reçois un résumé de 200 mots, soit environ 270 tokens. Sur ce seul tour, tu as envoyé environ 4 070 tokens d'entrée et reçu environ 270 tokens de sortie. Si tu poses ensuite une question complémentaire dans la même conversation, beaucoup d'applications renvoient tout l'échange précédent : le tour suivant démarre donc avec plus de 4 300 tokens avant même que tu aies tapé un mot. C'est pourquoi ouvrir une nouvelle conversation, ou demander au modèle de repartir d'un court résumé, fait économiser autant.

## Aller plus loin

**Comment le décompte fonctionne vraiment.** La plupart des tokenizers reposent sur une forme de *byte pair encoding* : les suites de caractères fréquentes deviennent une seule entrée du vocabulaire, les rares sont découpées. C'est pour cela que `eau` tient en un token alors qu'un nom de famille peu courant en demande plusieurs. Les vocabulaires changent d'une génération de modèles à l'autre. La documentation d'Anthropic indique que les modèles Claude 4.7 et suivants utilisent un tokenizer plus récent, qui produit environ 30 % de tokens en plus pour le même texte : recompte donc avant de réutiliser une ancienne estimation pour un budget.

**Compte toi-même (encodages OpenAI uniquement).** Installe avec `pip install tiktoken`, puis :

```python
import tiktoken

enc = tiktoken.get_encoding("o200k_base")  # vérifie dans le README de tiktoken l'encodage de ton modèle
exemples = {
    "fr": "Où se trouve la gare la plus proche ?",
    "en": "Where is the nearest train station?",
    "code": "def add(a, b):\n    return a + b",
}
for nom, texte in exemples.items():
    print(nom, len(texte), "caractères ->", len(enc.encode(texte)), "tokens")
```

Ce script ne compte pas les tokens de Claude ni de Gemini : pour ceux-là, passe par les points d'accès des fournisseurs cités plus haut. Lance-le sur tes vrais prompts, pas sur nos exemples.

**Calcul de coût (hypothèses explicites).** Imagine une conversation qui démarre avec un prompt système de 1 000 tokens, et où chaque tour ajoute 500 tokens (ton message plus la réponse), sans cache. Le tour *n* envoie environ 1 000 + 500 x (n - 1) tokens d'entrée. Sur 10 tours, tu es facturé pour environ 32 500 tokens d'entrée, alors que la conversation elle-même ne pèse qu'environ 6 000 tokens à la fin. Le coût vaut `(entrée x prix_entrée + sortie x prix_sortie) / 1 000 000`, avec les prix par million de tokens de la page tarifaire de ton fournisseur. Le même effet de cumul explique pourquoi les [agents IA](https://aistepguide.com/fr/guides/agents-ia-expliques/), qui renvoient tout l'historique à chaque étape, coûtent vite cher.

**Pièges à surveiller :**

- Estimer à partir du nombre de mots pour du français accentué, du code ou du JSON, où le ratio change.
- Oublier l'entrée invisible : définitions d'outils, prompts système, documents récupérés.
- Oublier que les tokens de raisonnement peuvent compter comme sortie.
- Fixer une limite de sortie trop basse et obtenir une réponse coupée en pleine phrase.
- Prendre un décompte pour une valeur exacte : Anthropic précise que le sien est une estimation.

**Quand ce conseil ne s'applique PAS.** Si tu utilises seulement une application de chat à abonnement fixe et que tu n'atteins jamais de limite, compter les tokens ne vaut pas ton temps. La règle des quatre caractères est aussi centrée sur l'anglais : pour le français, mesure.

## À retenir

- Un token est un petit morceau de texte, environ quatre caractères en anglais.
- L'entrée et la sortie sont toutes deux comptées, et généralement toutes deux facturées.
- Les fenêtres de contexte se mesurent en tokens : les tokens limitent donc ce qu'un modèle peut « garder en tête » à la fois.
- La langue, le code et la mise en forme changent le décompte : utilise un vrai compteur quand cela compte.
- Des prompts courts et ciblés, des conversations neuves et le caching sont les économies les plus simples.

Envie d'un aide-mémoire d'une page ? Télécharge la [fiche gratuite sur les tokens](https://aistepguide.com/fr/resources/fiche-aide-memoire-tokens/) ci-dessous et garde-la près de ton clavier.

**Sources (vérifiées le 2026-12-02)**

- [OpenAI : What are tokens and how to count them](https://help.openai.com/en/articles/4936856-what-are-tokens-and-how-to-count-them)
- [OpenAI tiktoken sur GitHub](https://github.com/openai/tiktoken)
- [Anthropic : Token counting](https://platform.claude.com/docs/en/build-with-claude/token-counting)
- [Anthropic : Context windows](https://platform.claude.com/docs/en/build-with-claude/context-windows)
- [Google Gemini API : Tokens](https://aistudio.google.com/docs/tokens)

## Questions fréquentes

### Combien de tokens contiennent 1 000 mots ?

Pour de l'anglais ordinaire, environ 1 300 à 1 400 tokens, d'après la règle des trois quarts de mot par token. Les autres langues, dont le français, et le code peuvent donner des totaux plus élevés : utilise le compteur de ton fournisseur pour un chiffre exact.

### Les espaces et la ponctuation comptent-ils comme des tokens ?

Oui, ils font partie du texte que traite le tokenizer. Les espaces sont généralement rattachées au mot suivant, et les signes de ponctuation forment souvent des tokens à part.

### Les images et les fichiers consomment-ils aussi des tokens ?

La plupart des modèles récents acceptent les images, les PDF et d'autres fichiers, qui sont eux aussi convertis en tokens. La quantité dépend du type de fichier, de sa taille et des règles du fournisseur : consulte la documentation de ton modèle.

### Pourquoi le même texte donne-t-il des décomptes différents selon les outils ?

Chaque famille de modèles a son propre tokenizer, avec son propre vocabulaire. Des vocabulaires différents découpent le même texte différemment, donc les totaux varient.

### Puis-je voir ma consommation de tokens dans une application de chat ?

Certaines applications affichent la consommation ou t'avertissent quand la conversation devient longue. Si la tienne ne le fait pas, estime avec la règle des quatre caractères ou colle ton texte dans un compteur de tokens fourni par le fournisseur.

---
AI Step Guide · https://aistepguide.com/fr/guides/quest-ce-quun-token-ia/
