# Comment écrire un prompt efficace : 7 réflexes

> Comment écrire un prompt efficace pour ChatGPT, Claude ou Gemini : 7 réflexes, des exemples avant/après, un modèle à réutiliser et un diagnostic.

Un prompt est le texte que tu donnes à un modèle d'IA pour lui dire ce que tu veux. Les bons prompts ne sont ni des formules magiques ni des phrases secrètes. Ce sont des **consignes claires, avec assez de contexte**, exactement ce que tu donnerais à un collègue compétent qui débarque et ne sait rien de ta situation. Voici comment écrire un prompt efficace : sept réflexes qui améliorent les résultats avec n'importe quel grand assistant, un modèle à réutiliser et une méthode simple pour rattraper une réponse décevante.

## Pourquoi le prompt compte

Un modèle prédit une réponse utile à partir du texte qu'il reçoit. Si ta demande est vague, il doit deviner le public, la longueur, le format et l'objectif, et ses suppositions diffèrent souvent de ce que tu avais en tête. La solution n'est que rarement « une formulation plus astucieuse ». C'est presque toujours **plus d'informations précises**.

## Réflexe 1 : énonce l'objectif et le public

Faible : « Explique les tokens. »

Mieux : « Explique ce que sont les tokens à un artisan qui n'a jamais utilisé d'API d'IA. Il veut comprendre pourquoi sa facture augmente. »

Nommer le lecteur indique au modèle quoi inclure, quoi laisser de côté et quel ton adopter. Nommer le but lui indique à quoi ressemble une bonne réponse.

## Réflexe 2 : donne le contexte que le modèle ne peut pas connaître

Le modèle ne connaît ni ton entreprise, ni tes fichiers, ni tes contraintes, ni ce que tu as essayé hier. Ajoute les faits qui comptent :

- qui tu es et à quoi sert la tâche
- le contexte utile, collé ou résumé
- les contraintes : budget, délai, outils, nombre de mots
- ce que tu as déjà essayé

Ne colle pas tout, cependant. Le texte en trop coûte des [tokens](https://aistepguide.com/fr/guides/quest-ce-quun-token-ia/) et peut distraire. Inclus ce dont aurait besoin un tiers intelligent.

## Réflexe 3 : dis exactement à quoi doit ressembler la sortie

Décris le format : un tableau, cinq puces, un e-mail de 150 mots, du JSON avec des champs nommés, un plan numéroté. Si tu veux un certain ordre ou des intertitres, liste-les.

Faible : « Donne-moi des idées pour une newsletter. »

Mieux : « Donne-moi 8 idées de sujets de newsletter pour des photographes débutants. Réponds avec un tableau de trois colonnes : titre, angle en une phrase, et pourquoi les lecteurs l'ouvriraient. »

## Réflexe 4 : montre un exemple

Un ou deux exemples du style ou de la structure voulus valent souvent mieux que des paragraphes de description. C'est ce qu'on appelle le **few-shot prompting** (prompt avec exemples). Le [guide de prompting d'Anthropic](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices) range les exemples parmi les moyens les plus fiables d'orienter format, ton et structure, et conseille d'en donner plusieurs, variés ; le [guide de prompt engineering d'OpenAI](https://developers.openai.com/api/docs/guides/prompt-engineering) recommande lui aussi quelques paires entrée/sortie différentes les unes des autres.

```
Réécris les noms de produits dans ce style :
Entrée : « Super Mega Blender 3000 »
Sortie : « Blender 3000 - silencieux, bol de 1,5 L »
Entrée : « Ultra Clean Vac X »
Sortie :
```

Vérifie que tes exemples correspondent à ce que tu veux vraiment : le modèle va copier leurs schémas, y compris ceux qui sont accidentels.

## Réflexe 5 : découpe les grosses tâches en étapes

Les demandes longues et emmêlées produisent des réponses confuses. Divise le travail :

1. Demande un plan.
2. Relis-le et corrige-le.
3. Demande chaque partie à son tour.
4. Demande une relecture finale à partir d'une liste de critères.

Tu peux aussi demander au modèle de planifier d'abord : « Avant de rédiger, liste les étapes que tu comptes suivre et les informations qui te manquent. » Laisser le modèle poser des questions évite souvent plusieurs allers-retours de correction.

## Réflexe 6 : définis ce que « bien » veut dire

Donne au modèle des critères qu'il peut vérifier : « Utilise uniquement les faits du texte ci-dessous », « Garde des phrases de moins de 20 mots », « Cite le numéro du paragraphe pour chaque affirmation », « Si tu n'es pas sûr, dis-le au lieu de deviner. »

Cette dernière consigne est importante. Les modèles de langage peuvent produire un texte assuré, mais faux : c'est ce qu'on appelle une [hallucination](https://aistepguide.com/fr/guides/hallucinations-ia-explications/). Leur demander de distinguer les faits des hypothèses, et vérifier toi-même les affirmations importantes, fait partie d'un usage responsable.

## Réflexe 7 : itère comme un éditeur

Ton premier prompt est un brouillon. Lis la réponse, repère l'écart et réponds par une correction ciblée :

- « Plus court, et enlève le jargon. »
- « Garde les parties 1 et 3, réécris la partie 2 pour des débutants. »
- « Tu as supposé un public américain. Les lecteurs sont en France. »

Un retour précis vaut mieux qu'un « recommence ». Si une conversation devient longue et brouillonne, ouvre-en une nouvelle avec un court résumé de ce que tu as appris. Notre guide sur la [fenêtre de contexte](https://aistepguide.com/fr/guides/fenetre-de-contexte-expliquee/) explique pourquoi cela aide.

## Un modèle de prompt à réutiliser

Copie ceci et remplis les crochets :

```
Rôle : Tu es [rôle] et tu aides [public].
Objectif : [à quoi sert le résultat].
Contexte : [faits, matériel collé, contraintes].
Tâche : [la chose précise à faire].
Format : [structure, longueur, ton].
Critères de qualité : [règles à suivre ; dis-le si tu n'es pas sûr].
```

Tu n'as pas besoin de toutes les lignes à chaque fois. Une courte demande avec un objectif et un format clairs fait déjà mieux que la plupart des prompts d'une ligne.

## Corriger une réponse faible : diagnostic rapide

| Symptôme | Cause probable | Correction |
| --- | --- | --- |
| Trop générique | Public ou contexte manquant | Précise pour qui, avec un scénario concret |
| Mauvais format | Format non indiqué | Précise la structure et la longueur |
| Trop long | Aucune limite de longueur | Fixe un nombre de mots ou d'éléments |
| Faits inventés | Le modèle devine | Fournis le texte source, autorise « inconnu » en cas de doute |
| Une règle est ignorée | Règle noyée dans un long prompt | Place-la à la fin, courte et explicite |
| Résultats irréguliers | Consigne vague | Ajoute un exemple et une liste de critères |

## Les formules magiques fonctionnent-elles ?

Des phrases comme « respire profondément » ou « tu es le meilleur expert du monde » relèvent surtout du folklore. Une consigne de rôle peut aider le modèle à choisir son vocabulaire et son niveau, mais une tâche concrète, un contexte et un format comptent bien plus. Teste les changements sur ta propre tâche plutôt que de croire une astuce virale.

## Bases de sécurité et de confidentialité

Pour aller plus loin sur ce point, lis notre guide sur l'[usage sûr de l'IA](https://aistepguide.com/fr/guides/utiliser-lia-en-securite/). Ne colle pas de mots de passe, de données clients privées ni de documents confidentiels dans un outil, sauf si tu comprends et acceptes sa politique de données. Vérifie dans les paramètres de l'application si tes conversations peuvent servir à améliorer les modèles.

## Aller plus loin

**Cadre de décision : quel réflexe d'abord ?**

| Ton problème | À essayer en premier | Contrepartie |
| --- | --- | --- |
| La sortie est générique | Réflexes 1 et 2 (public, contexte) | Prompt plus long, plus de tokens |
| Le format dérive sans cesse | Réflexe 3, puis 4 (exemple) | Le modèle peut copier des détails accidentels de ton exemple |
| Le raisonnement ou la tâche en plusieurs parties déraille | Réflexe 5 (étapes) | Plus de tours, plus de coût |
| Les faits sont faux | Colle le texte source, autorise « inconnu » | Tu dois fournir et contrôler la source |
| Il te faut le même résultat chaque jour | Enregistre un modèle et teste-le | Entretien quand le modèle change |

**Modèle pour du texte collé.** Encadre le texte non fiable pour que le modèle distingue les données des instructions. Les guides d'OpenAI et d'Anthropic suggèrent tous deux des délimiteurs ou des balises de type XML :

```
<instructions>
Résume le texte de <source> en 5 puces pour [public].
Utilise uniquement les faits de <source>. S'il manque quelque chose, écris « non précisé ».
</instructions>
<source>
[colle le texte ici]
</source>
```

Cela aide, mais ne te met pas à l'abri. Si le texte collé vient d'une page web ou d'un e-mail, il peut contenir ses propres instructions : lis l'[entrée sur l'injection de prompt de l'OWASP](https://genai.owasp.org/llmrisk/llm01-prompt-injection/) avant de donner des outils à un modèle, et vois nos [agents IA](https://aistepguide.com/fr/guides/agents-ia-expliques/).

**Routine de test en cinq cas (15 minutes).** Avant de t'appuyer sur un prompt, lance-le sur cinq entrées réelles : deux typiques, une très courte, une brouillonne, une qui doit être refusée ou recevoir « inconnu ». Note d'abord ce que tu attends, puis compare. Le guide d'OpenAI conseille aussi de figer une version de modèle et de construire des évaluations pour les prompts en production.

**Pièges :**

- Te contredire (« sois bref » et « couvre tout »).
- Coller trois fois la même règle avec des mots différents.
- Des exemples tous identiques : le modèle les sur-apprend.
- Faire confiance à un prompt qui a marché une fois. Fais varier l'entrée.
- Tenir un prompt viral pour prouvé. Nous n'avons pas mesuré nous-mêmes les sept réflexes : ils viennent des guides des éditeurs et de la pratique.

**Quand ce conseil ne s'applique PAS.** Pour une question ponctuelle et sans enjeu, une simple phrase suffit. Pour des chaînes automatisées, ajoute des sorties structurées et de l'évaluation. Les modèles de raisonnement demandent parfois moins de guidage pas à pas : consulte le guide actuel de ton éditeur.

## À retenir

- Précis vaut mieux qu'astucieux : objectif, public, contexte, format et critères de qualité.
- Les exemples enseignent un style plus vite que les descriptions.
- Découpe les gros travaux en étapes et itère avec des retours ciblés.
- Demande au modèle de signaler ses incertitudes, et vérifie les faits importants.
- Garde les prompts qui marchent comme modèles.

Télécharge ci-dessous la [fiche gratuite avec le modèle de prompt et le diagnostic](https://aistepguide.com/fr/resources/modele-de-prompt/) pour garder ces réflexes à portée de main. Pour enchaîner des outils gratuits autour de tes prompts, vois notre [workflow gratuit](https://aistepguide.com/fr/guides/outils-ia-gratuits-workflow/).

**Sources (vérifiées le 2026-12-02)**

- [Anthropic : Prompting best practices](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices)
- [OpenAI : Prompt engineering guide](https://developers.openai.com/api/docs/guides/prompt-engineering)
- [OWASP GenAI : LLM01 Prompt Injection](https://genai.owasp.org/llmrisk/llm01-prompt-injection/)

## Questions fréquentes

### Quelle longueur doit avoir un prompt ?

Aussi long que nécessaire pour inclure l'objectif, le contexte essentiel et le format, et pas plus. Un prompt court et précis vaut mieux qu'un long prompt vague.

### Faut-il être poli avec l'IA ?

La politesse est facultative pour les résultats. Des consignes claires comptent davantage. Adopte le ton qui te garde cohérent et met ton équipe à l'aise.

### Les prompts fonctionnent-ils pareil sur tous les modèles ?

Les réflexes se transposent bien, mais les modèles diffèrent par leur style et leurs points forts. Si un prompt donne de moins bons résultats, teste de petites modifications sur le modèle précis que tu utilises.

### Quelle différence entre un prompt système et un prompt utilisateur ?

Un prompt système fixe des règles et un rôle permanents pour toute la conversation, souvent placés par l'application ou le développeur. Un prompt utilisateur est ta demande du moment. Les deux comptent dans la fenêtre de contexte.

### L'IA peut-elle écrire mes prompts à ma place ?

Oui. Tu peux demander à un modèle de transformer une idée brute en prompt structuré, ou de te poser d'abord des questions de clarification. Relis le résultat et teste-le avant de t'y fier.

---
AI Step Guide · https://aistepguide.com/fr/guides/mieux-ecrire-ses-prompts/
