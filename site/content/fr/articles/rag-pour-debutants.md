---
id: rag
title: RAG pour débutants : les questions d'un sceptique
description: Le RAG expliqué par les questions d'un collègue sceptique : de quoi il s'agit, quand l'éviter, comment il échoue et comment le tester.
date: 2026-11-22
order: 5
resource: rag
related: context, caching, settings, choose-approach, agents
value: Un contrôle mesurable de la récupération, un tableau de décision (coller, RAG ou fine-tuning) et des modes de défaillance sourcés.
verified: 2026-12-06
sources: Lewis et al., Retrieval-Augmented Generation (2020)|https://arxiv.org/abs/2005.11401;;Liu et al., Lost in the Middle|https://arxiv.org/abs/2307.03172;;Anthropic, Introducing Contextual Retrieval|https://www.anthropic.com/news/contextual-retrieval;;OWASP GenAI, LLM01 Prompt Injection|https://genai.owasp.org/llmrisk/llm01-prompt-injection/;;Sentence Transformers documentation|https://www.sbert.net/
format: qa-interview
opening: mistake
---

L'erreur de RAG la plus courante est de le construire trop tôt : une équipe monte une base de données vectorielle, un pipeline d'embeddings et un script de découpage pour une politique de trois pages qui aurait tenu dans le prompt. L'erreur inverse est tout aussi fréquente : coller mille pages à chaque requête, puis s'étonner que ce soit lent, cher et flou. Cette page est un entretien, bâti sur les questions qu'un collègue sceptique pose avant de valider un projet RAG. Les réponses sont courtes, exprès.

## Les bases

**Q : C'est quoi le RAG en une phrase ?**
Avant que le modèle réponde, ton logiciel va chercher du texte pertinent dans une source de confiance et le glisse dans le prompt : le modèle répond à partir de cette matière et pas seulement de sa mémoire. Le nom complet est « génération augmentée par récupération » (en anglais, retrieval-augmented generation).

**Q : Pourquoi ne pas coller tous nos documents dans le prompt ?**
S'ils tiennent, fais exactement cela. Chaque modèle a une [fenêtre de contexte](@guide:context) limitée, et même quand une grosse collection y tient, tout envoyer à chaque question est lent, coûteux et peut noyer le passage utile. Le RAG n'envoie que les quelques morceaux les plus pertinents pour chaque question.

**Q : Quelles sont les pièces du mécanisme ?**
Deux phases. En amont, tu collectes, nettoies, découpes en morceaux (*chunks*), vectorises (*embeddings*) et stockes les documents. À chaque question, tu vectorises la question, tu récupères les morceaux les plus proches, tu construis un prompt et tu génères.

```
question -> embedding -> recherche dans l'index -> meilleurs morceaux
                                                    |
     prompt = consignes + morceaux + question -> modèle -> réponse + sources
```

**Q : Un embedding, concrètement, c'est quoi ?**
Une liste de nombres qui place un texte sur une carte du sens. « Comment réinitialiser mon mot de passe ? » et « J'ai oublié mes identifiants » atterrissent tout près l'un de l'autre alors qu'ils partagent peu de mots. C'est pourquoi la récupération trouve des passages qu'une recherche par mots-clés rate. Beaucoup de systèmes en production combinent les deux, ce qu'on appelle la recherche hybride, pour que les termes exacts comme un code produit continuent de correspondre.

## Les objections du sceptique

**Q : Le fine-tuning n'est-il pas la « vraie » façon d'apprendre nos données au modèle ?**
Généralement pas pour des faits. Le fine-tuning change le comportement et le style ; il ne donne pas de connaissances fiables, citables et faciles à mettre à jour.

| | RAG | Fine-tuning |
| --- | --- | --- |
| Idéal pour | Faits, documents, informations qui changent | Style, format, comportement spécialisé |
| Mise à jour des connaissances | Remplacer ou ajouter des documents | Réentraîner le modèle |
| Peut montrer ses sources | Oui | Pas naturellement |
| Effort de mise en place | Modéré | Plus élevé |

**Q : Le RAG supprime-t-il les hallucinations ?**
Non. Il les réduit en ancrant la réponse dans un texte fourni. Le modèle peut encore mal lire un passage, fusionner deux passages à tort ou répondre au-delà de ce que dit le texte. Voir les [hallucinations](@guide:hallucination) pour le tableau général.

**Q : Puis-je faire confiance à une réponse qui cite une source ?**
Seulement si tu vérifies que le passage cité soutient l'affirmation. Une citation prouve ce qui a été récupéré, pas que le modèle l'a bien lu. Contrôle les citations à la main, par échantillon.

**Q : Quelle consigne donner à l'étape de génération ?**
Quelque chose de brutal :

```
Réponds à la question en utilisant uniquement les passages ci-dessous.
Si les passages ne contiennent pas la réponse, dis que tu ne l'as pas trouvée.
Après chaque affirmation, cite le numéro du passage, par exemple [2].

Passages :
[1] ...
[2] ...

Question : ...
```

**Q : Est-ce confidentiel ?**
Cela dépend de l'endroit où sont stockés documents et embeddings et des services qui les traitent. Lis la politique de données de chaque fournisseur et garde des contrôles d'accès. Voir aussi notre guide sur l'[usage sûr de l'IA](@guide:safety), notamment pour des données soumises au RGPD.

## Les décisions

**Q : Quand faut-il éviter le RAG ?**
Quand la matière tient confortablement dans le prompt (éventuellement avec du [prompt caching](@guide:caching) pour que les relectures restent bon marché), quand la tâche relève du raisonnement ou de la rédaction plutôt que de la recherche de faits, ou quand le savoir est assez petit et stable pour vivre dans les consignes.

**Q : Comment choisir entre coller, RAG et fine-tuning ?**

| Ta situation | À essayer d'abord | Contrepartie |
| --- | --- | --- |
| Quelques dizaines de pages au plus, qui changent peu | Tout coller et le mettre en cache | Simple, mais le coût croît à chaque question |
| Des centaines de pages, modifiées chaque semaine | RAG avec recherche hybride | À toi le découpage, l'indexation et l'évaluation |
| Les réponses doivent suivre un style maison, pas des faits | De meilleurs [prompts](@guide:prompts), puis le fine-tuning | Le fine-tuning n'ajoute pas de faits fiables ni citables |

**Q : Quel lien entre RAG et agents ?**
Un [agent IA](@guide:agents) peut utiliser la récupération comme un outil : il décide quand chercher, quoi chercher et s'il faut chercher de nouveau quand les résultats sont faibles. Beaucoup de systèmes modernes mêlent les deux idées.

## Comment ça échoue

**Q : Pourquoi les systèmes RAG donnent-ils de mauvaises réponses ?**
Surtout pour cinq raisons, à vérifier à peu près dans cet ordre :

- Mauvais morceaux : un chunk coupe un tableau en deux ou perd son titre.
- Mauvaise récupération : le bon passage existe mais n'est pas dans les premiers résultats. Un meilleur découpage, la recherche hybride et le reclassement aident.
- Mauvaise quantité de contexte : dix morceaux vaguement liés distraient ; un seul peut manquer la réponse.
- Le modèle ignore les sources : dis-lui explicitement de répondre uniquement à partir d'elles.
- Documents périmés ou contradictoires : d'anciennes versions d'une politique dans l'index produisent d'anciennes réponses.

**Q : Et le contrôle d'accès ?**
Filtre selon les droits de la personne qui interroge avant la récupération, pas après la génération. Sinon, un utilisateur peut recevoir un texte qu'il n'aurait jamais dû voir.

## Pour aller plus loin : rendre la récupération mesurable

**Q : Comment savoir si ma récupération est bonne ?**
Mesure-la avant de toucher au prompt. L'esquisse suivante suppose `pip install sentence-transformers numpy` ; le nom de modèle est un petit choix courant que cette page n'a pas confirmé dans la documentation, consulte la [documentation de Sentence Transformers](https://www.sbert.net/) pour les options actuelles.

```python
from sentence_transformers import SentenceTransformer
import numpy as np

chunks = ["...texte du morceau 0...", "...texte du morceau 1..."]   # tes propres morceaux
tests = [("Comment réinitialiser mon mot de passe ?", 0)]           # (question, indice du bon morceau)

model = SentenceTransformer("all-MiniLM-L6-v2")
emb = model.encode(chunks, normalize_embeddings=True)   # vecteurs unitaires : produit scalaire = cosinus

hits = 0
for question, right in tests:
    q = model.encode([question], normalize_embeddings=True)[0]
    top3 = np.argsort(-(emb @ q))[:3]
    hits += right in top3
print(f"taux de réussite@3 : {hits}/{len(tests)}")
```

Lance-le sur 20 questions que tu as écrites toi-même. Si le bon morceau est absent du top 3, répare d'abord la récupération. Le nombre affiché est le tien, pas un benchmark. Ce modèle est surtout entraîné sur l'anglais : si tes documents sont en français, choisis un modèle multilingue et teste-le de la même façon.

**Q : Quels modes de défaillance inquiètent les experts ?**

- **Morceaux orphelins.** Un chunk disant « le chiffre d'affaires a progressé de 3 % » ne nomme pas l'entreprise. L'article d'Anthropic sur la [récupération contextuelle](https://www.anthropic.com/news/contextual-retrieval) ajoute une courte explication devant chaque chunk ; sur ses propres jeux de test, il rapporte des échecs de récupération dans le top 20 qui passent de 5,7 % à 2,9 % combinés à la recherche par mots-clés (tes résultats différeront).
- **Biais de position.** Les modèles exploitent moins bien l'information au milieu de longues entrées qu'au début ou à la fin ([Liu et al.](https://arxiv.org/abs/2307.03172)). Mets les meilleurs morceaux en premier et garde leur nombre faible.
- **Documents empoisonnés.** Une page récupérée peut contenir des instructions visant le modèle. Traite le texte récupéré comme des données et suis les [consignes de l'OWASP contre l'injection de prompt](https://genai.owasp.org/llmrisk/llm01-prompt-injection/) : moindre privilège, contenu non fiable étiqueté, validation humaine des actions risquées.

**Q : Quand tout cela ne s'applique-t-il pas ?**
Si tout ton corpus tient dans un prompt, saute le pipeline. Si les questions demandent de raisonner sur beaucoup de documents à la fois (par exemple « résume tous les contrats »), une récupération top-k simple convient mal : envisage une recherche par agent ou des pré-résumés. L'idée d'origine est dans [Lewis et al. (2020)](https://arxiv.org/abs/2005.11401) ; prends-la comme contexte, pas comme recette.

## Ta première réalisation, en sept lignes

1. Choisis un petit cas réel, comme une FAQ de 30 pages.
2. Écris 20 questions de test avec les bonnes réponses et les pages où elles se trouvent.
3. Découpe par titres, vectorise, stocke dans un index léger.
4. Récupère les 3 à 5 meilleurs morceaux et utilise la consigne ci-dessus.
5. Note chaque réponse correcte, partiellement correcte ou fausse, et si la défaillance vient de la récupération ou de la génération.
6. Change une seule chose à la fois : taille des morceaux, recherche hybride, reclassement, formulation.
7. Montre les sources aux utilisateurs et donne-leur un moyen de signaler les mauvaises réponses.

Utilise la [checklist de démarrage gratuite](@res:rag) ci-dessous quand tu prépares ton premier projet.

## À retenir

- Le RAG récupère d'abord du texte pertinent, puis demande au modèle de répondre à partir de lui.
- Évite-le quand la matière tient dans le prompt.
- Il bat le fine-tuning pour des faits qui changent, et il peut montrer ses sources.
- La qualité dépend surtout du découpage, de la récupération et de consignes sans ambiguïté.
- Teste avec un jeu de questions fixe avant de lui faire confiance.

## Sources

Dernière vérification : 2026-12-06.

- [Lewis et al., Retrieval-Augmented Generation for Knowledge-Intensive NLP Tasks (2020)](https://arxiv.org/abs/2005.11401)
- [Liu et al., Lost in the Middle](https://arxiv.org/abs/2307.03172)
- [Anthropic : Introducing Contextual Retrieval](https://www.anthropic.com/news/contextual-retrieval)
- [OWASP GenAI : LLM01 Prompt Injection](https://genai.owasp.org/llmrisk/llm01-prompt-injection/)
- [Documentation Sentence Transformers](https://www.sbert.net/)

## Questions fréquentes

### Que signifie RAG ?

Retrieval-augmented generation, soit « génération augmentée par récupération » : la génération du modèle est augmentée par des informations récupérées.

### Le RAG supprime-t-il complètement les hallucinations ?

Non. Il les réduit en ancrant les réponses dans un texte fourni, mais le modèle peut encore mal lire ou sur-généraliser. Citations, consignes strictes et évaluation aident.

### Ai-je besoin d'une base vectorielle ?

Pour un petit prototype, pas forcément : un simple fichier ou un index en mémoire peut suffire. Pour des collections grandes ou souvent mises à jour, une base vectorielle ou une base de données avec recherche vectorielle est pratique.

### Quelle taille donner aux morceaux ?

Il n'y a pas de chiffre universel. Beaucoup de projets démarrent avec quelques centaines de mots puis ajustent après test. Respecte les frontières naturelles comme les titres, et teste plusieurs tailles sur ton jeu de questions.

### Le RAG est-il confidentiel ?

Cela dépend de l'endroit où sont stockés tes documents et embeddings et des services qui les traitent. Lis les politiques de données de chaque fournisseur concerné, et garde des contrôles d'accès.
