---
id: ai-for-excel
title: IA pour Excel : corriger les formules et vérifier
description: Utilise l'IA pour Excel pour expliquer, corriger et écrire des formules, puis vérifie le résultat avant qu'une erreur n'atteigne ton rapport.
date: 2027-01-01
publish_at: 2027-01-01T10:00
order: 114
category: workflows
tags: IA pour Excel|formules de tableur|vérification des données
tagkeys: ai-excel|spreadsheet-formulas|data-checking
flow: Décrire le problème>Partager un échantillon sûr>Obtenir formule et explication>Tester sur des lignes connues>Documenter et réutiliser
glance: Meilleur usage=expliquer et corriger des formules|Ne jamais partager=de vraies données personnelles ou clients|Toujours faire=des tests sur des lignes vérifiables à la main
anchors: IA pour Excel|IA pour tableur|formules Excel avec l'IA|ChatGPT pour Excel|corriger des formules Excel avec l'IA
sources: Microsoft Support: Get started with Copilot in Excel|https://support.microsoft.com/en-us/copilot-excel;;Microsoft Support: Evaluate a nested formula one step at a time|https://support.microsoft.com/en-us/excel/evaluate-a-nested-formula-one-step-at-a-time;;Anthropic: prompting best practices|https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices;;OpenAI Help: data controls FAQ|https://help.openai.com/en/articles/7730893-data-controls-faq
related: prompts, hallucination, best-free-ai-tools, ai-for-research-papers
level: Débutant
verified: 2026-12-02
value: Un guide de dépannage des formules (le piège du #VALUE! quand "" est multiplié par un nombre, les nombres stockés comme texte, les espaces en fin de cellule, la disponibilité selon la version) avec des formules de contrôle à copier qui prouvent qu'une formule écrite par l'IA est juste.
format: troubleshooting
opening: myth
approved: 2026-12-05 owner standing rule 2026-12-04: web articles publish when QA passes; translation reviewed by a separate AI agent (owner decision 2026-12-05 relayed by coordinating session: no native review)
---

**Mythe : si l'IA a écrit la formule et qu'Excel affiche un nombre, le nombre est juste.** C'est faux. Excel vérifie seulement que la formule est valide, pas qu'elle signifie ce que tu voulais dire. Une formule peut s'exécuter sans erreur et pourtant additionner les mauvaises lignes, ignorer des noms suivis d'une espace ou arrondir trop tôt. L'**IA pour Excel** est excellente pour expliquer et ébaucher, et peu fiable pour juger son propre travail.

Cette page est donc organisée comme les ennuis arrivent vraiment : par symptôme. Trouve ce que tu vois, passe en revue les causes probables dans l'ordre, confirme chacune par un contrôle rapide, puis applique le correctif. Les principes valent pour Excel, Google Sheets et les outils similaires.

**Note sur la langue d'Excel.** Les formules de ce guide utilisent les noms de fonctions anglais et la virgule comme séparateur. Excel en français traduit ces noms (par exemple, `IF` devient `SI`, `SUM` devient `SOMME`, `SUMIFS` devient `SOMME.SI.ENS`, `TRIM` devient `SUPPRESPACE` et `XLOOKUP` devient `RECHERCHEX`) ainsi que les erreurs (`#VALEUR!`, `#NOM?`), et attend généralement le point-virgule entre les arguments. Adapte les formules avant de les coller.

| Tu vois | Va à |
| --- | --- |
| #VALUE! sur de nombreuses lignes | Symptôme 1 |
| Un total faux sans alerte, ou juste seulement en ligne 2 | Symptôme 2 |
| #N/A, #NAME?, ou une formule collée refusée | Symptôme 3 |
| Aucune erreur mais tu n'as pas confiance | Prouver le correctif |

## Commence ici : ce qu'il faut donner à l'assistant

Un modèle ne voit pas ton classeur si tu ne le lui montres pas : il devine les colonnes, les plages et les types de données. Donne-lui ceci, avec des valeurs fictives à la place des vraies :

```text
J'utilise Excel pour Microsoft 365 sur Windows. Colonne A : codes produits (texte). Colonne B : quantités
(nombres, certaines vides). Feuille "Prices" : codes en A, prix unitaires en B. La colonne C doit afficher
quantité x prix, et ne rien afficher quand la quantité est vide.
Formule : [formule]. Erreur : [message exact].
Explique ce qui ne va pas, donne une formule corrigée pour la ligne 2 et trois cas de test que je peux vérifier à la main.
```

La dernière phrase est la plus importante : elle oblige l'assistant à dire à quoi ressemble une réponse correcte. Utilise dix lignes anonymisées au maximum. Remplace les noms, les e-mails et les montants, vérifie les contrôles de données de ton outil (OpenAI décrit ses options dans la [FAQ sur le contrôle des données](https://help.openai.com/en/articles/7730893-data-controls-faq)) et respecte les règles de ton employeur ; voir [utiliser l'IA en sécurité](@guide:safety). Notre [guide des prompts](@guide:prompts) et les [bonnes pratiques de prompting d'Anthropic](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices) expliquent pourquoi le contexte change les résultats. L'assistant de Microsoft est décrit dans [Get started with Copilot in Excel](https://support.microsoft.com/en-us/copilot-excel) ; ce que tu obtiens dépend de ton offre, de ta plateforme et de tes réglages.

## Symptôme 1 : #VALUE! sur de nombreuses lignes

**Causes probables, la plus fréquente d'abord**

1. Une formule en amont renvoie `""` (une chaîne vide). C'est du texte, et multiplier du texte donne #VALUE!. Un rapport mensuel typique avec quarante erreurs dans une colonne se résume souvent exactement à cela.
2. Des nombres stockés comme texte, par exemple après l'import d'un CSV.
3. Une espace parasite ou une espace insécable dans une cellule numérique.
4. Une plage utilisée là où une seule valeur est attendue.

**Pour confirmer :** Clique sur une cellule en erreur, puis utilise Formules > Évaluer la formule (Formulas > Evaluate Formula), que Microsoft décrit dans [Evaluate a nested formula one step at a time](https://support.microsoft.com/en-us/excel/evaluate-a-nested-formula-one-step-at-a-time). Avance pas à pas jusqu'à la première partie qui devient une erreur ou du texte. Pour compter les nombres stockés comme texte (ajuste la plage) :

```excel
=SUMPRODUCT(NOT(ISNUMBER(B2:B100))*(B2:B100<>""))
```

Tout résultat supérieur à 0 signifie que certaines saisies sont du texte.

**Solution :** Pour la cause 1, renvoie 0 au lieu de `""` et masque les zéros avec un format de nombre, ou protège la formule qui consomme la valeur : `=IF(C2="", "", C2*D2)`. Pour les causes 2 et 3, convertis dans une colonne auxiliaire et fais pointer la formule dessus.

## Symptôme 2 : le total est faux, ou seule la ligne 2 semble juste

Aucune erreur ne s'affiche, ce qui en fait le cas dangereux.

**Causes probables**

1. Des noms suivis d'espaces : SUMIFS ne fait pas correspondre « Acme » suivi d'une espace avec « Acme ».
2. Une plage qui s'arrête avant les nouvelles lignes, ou des références à des colonnes entières mélangées à des références fixes.
3. Un arrondi appliqué trop tôt, de sorte que de petits écarts s'accumulent.
4. Des doublons comptés deux fois, ou des vides traités comme des zéros alors qu'il faudrait les ignorer.

**Pour confirmer :** Filtre un client et additionne les montants à la main. Teste ensuite les lignes limites : une vide, un doublon, un négatif, une valeur texte, un client sans commande (affiche-t-il 0 plutôt qu'une erreur ?).

**Solution :** Nettoie les noms dans une colonne auxiliaire avec `=TRIM(A2)`, utilise un tableau pour que les nouvelles lignes soient incluses automatiquement, et arrondis une seule fois à la fin. Demande à l'assistant « une version qu'un débutant pourrait maintenir » plutôt qu'une formule astucieuse sur une seule ligne.

## Symptôme 3 : #N/A, #NAME?, ou la formule est refusée

**Causes probables**

1. **#NAME?** ou refus à cause d'une fonction absente de ta version. `XLOOKUP` existe dans Microsoft 365 et Excel 2021, mais pas dans les versions antérieures comme Excel 2016 ou 2019.
2. **Paramètres régionaux.** Certains réglages utilisent le point-virgule au lieu de la virgule entre les arguments : une formule collée est alors refusée pour cette seule raison.
3. **#N/A** provenant d'une recherche exacte qui ne trouve pas la clé : encore des espaces en fin de cellule, ou des nombres d'un côté et du texte de l'autre.
4. Un ordre d'arguments inversé, ce que les modèles produisent parfois.

**Pour confirmer :** Indique à l'assistant ta version et tes paramètres régionaux, et demande une variante avec INDEX/MATCH si le problème vient de XLOOKUP. Vérifie la clé de recherche avec `=ISNUMBER(A2)` des deux côtés.

**Solution :** Utilise la fonction compatible, remplace les virgules par des points-virgules si tes paramètres l'exigent, et nettoie les colonnes clés.

## Prouver le correctif : des cellules de contrôle qui ne croient pas l'auteur

Quel que soit l'auteur de la formule, ajoute une seconde méthode indépendante. Si la colonne F contient les totaux par client calculés avec SUMIFS à partir d'une feuille Orders :

```excel
=IF(ROUND(SUM(Orders!C:C)-SUM(F2:F50),2)=0, "OK", "MISMATCH")
```

Un client absent de la liste ou un nom avec une espace parasite fera afficher MISMATCH. Garde une feuille de données brutes que tu ne modifies jamais, construis les formules sur une autre feuille, colore les saisies différemment des formules et écris en commentaire le but des formules complexes. Si tu ne sais pas expliquer une formule à un collègue après que l'IA te l'a expliquée, simplifie-la.

## Pour aller plus loin : quel outil, et quand ce conseil ne s'applique pas

Demande à l'assistant quelle approche convient avant qu'il n'écrive une formule de 400 caractères.

| Besoin | Utiliser | Contrepartie |
| --- | --- | --- |
| Calcul ponctuel | Formule | Rapide, mais la logique est cachée dans les cellules |
| Nettoyage répété d'imports désordonnés | Power Query (Get & Transform) | Étapes reproductibles ; courbe d'apprentissage |
| Traitements volumineux ou récurrents | Un script ou une base de données | Plus de mise en place, tests plus faciles |

Pièges voisins : les fonctions volatiles qui ralentissent les gros fichiers, et les « corrections » de l'IA qui changent en silence une plage ou un arrondi. Le même réflexe, vérifier avant de croire, s'applique aux données de recherche, comme dans [IA pour lire des articles scientifiques](@guide:ai-for-research-papers). Les réponses fausses mais assurées sont le schéma décrit dans [les hallucinations de l'IA](@guide:hallucination), et un assistant gratuit se trouve facilement dans notre liste des [meilleurs outils d'IA gratuits](@guide:best-free-ai-tools).

**Quand ce conseil ne s'applique pas :** si le tableur alimente des rapports financiers, des audits ou des chiffres réglementés, la procédure de revue et de gestion des changements de ton organisation passe d'abord, et les suggestions de l'IA ne sont que des brouillons. Pour une liste personnelle à usage unique, autant de contrôles dépasse le nécessaire.

## Passer à l'étape suivante

Imprime ou enregistre notre [checklist gratuite de vérification des réponses IA](@res:hallucination) et garde-la à côté du tableur sur lequel tu travailles. Les questions sont les mêmes que celles qui gardent honnêtes les formules assistées par l'IA : d'où cela vient-il, puis-je le confirmer avec une seconde méthode, et que se passe-t-il aux cas limites. Associe-la au [guide de l'ingénierie de prompts](@guide:prompt-engineering-guide) pour une routine réutilisable sur chaque feuille.

## À retenir

- Une formule qui renvoie un nombre ne prouve pas que le nombre est juste.
- Pars du symptôme, examine les causes dans l'ordre et confirme chacune par un contrôle rapide.
- Donne à l'assistant ta version, le contenu des colonnes et l'erreur exacte, et demande des cas de test.
- Ajoute une cellule de rapprochement et anonymise toute donnée que tu partages.

## Questions fréquentes

### ChatGPT peut-il corriger des formules Excel ?

Oui, il peut souvent expliquer pourquoi une formule échoue et en proposer une corrigée si tu fournis la formule, l'erreur et une description de tes colonnes. Il ne voit pas ton fichier : teste donc le résultat sur des lignes que tu peux calculer à la main.

### Est-il sûr de téléverser mon tableur dans un outil d'IA ?

Pas sans réfléchir. Les tableurs contiennent souvent des informations personnelles ou confidentielles. Utilise des échantillons anonymisés, vérifie les réglages de données de l'outil et respecte la politique de ton employeur. Pour les fichiers sensibles, n'utilise que des outils approuvés par ton organisation.

### Quelle est la meilleure IA pour Excel ?

Cela dépend de ton environnement. Les assistants intégrés comme Copilot travaillent sur ton classeur réel là où ils sont disponibles, tandis que les chatbots généralistes sont souples et utiles pour expliquer des formules. La disponibilité et les limites changent : consulte les pages d'aide actuelles et essaie un petit exemple.

### Pourquoi l'IA me donne-t-elle une formule qui ne marche pas ?

Les raisons courantes sont un manque de contexte sur la disposition de tes données, une fonction absente de ta version d'Excel, des arguments dans le désordre ou des données stockées comme texte au lieu de nombres. Donne plus de détails et demande des cas de test pour repérer le problème.

### L'IA peut-elle nettoyer des données désordonnées dans Excel ?

Elle peut suggérer des formules, des fonctions de texte ou des étapes pour scinder, rogner et harmoniser des colonnes. Applique-les d'abord sur une copie de tes données et compare un échantillon des résultats à l'original avant de remplacer quoi que ce soit.
