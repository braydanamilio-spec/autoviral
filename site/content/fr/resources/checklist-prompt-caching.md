---
id: caching
title: Expérience sur le prompt caching : le calcul des coûts et un test à lancer
description: Le prompt caching est-il rentable ? Calcul détaillé pour un prompt de 8 000 tokens : 10 requêtes coûtent 19 200 unités au lieu de 82 000, mais des requêtes espacées coûtent 24 % de plus.
date: 2026-11-20
updated: 2026-12-02
verified: 2026-12-02
format: experiment
tags: prompt caching | coût | expérience | seuil de rentabilité | API de LLM | préfixe
value: Un calcul de coût détaillé avec hypothèses explicites et prix symboliques, le seuil de rentabilité, le cas où le cache perd, et un test en trois appels pour vérifier toi-même les succès de cache.
image: /img/resources/prompt-caching-checklist.svg
image_alt: Comparaison en barres du coût relatif de 10 requêtes : 82 000 unités sans cache, 19 200 avec cache dans les cinq minutes, 102 000 quand les requêtes sont trop espacées.
---

Le cache n'est pas de l'argent gratuit. Avec les multiplicateurs documentés par Anthropic, dix requêtes qui partagent un préfixe de 8 000 tokens coûtent environ **19 200 unités au lieu de 82 000** si elles arrivent pendant la durée de vie du cache. Les mêmes dix requêtes, espacées de plus de cinq minutes, coûtent **102 000**, soit 24 % de plus que sans cache. Cette page montre le calcul, puis une expérience en trois appels pour le confirmer sur tes propres prompts.

![Coût relatif de dix requêtes avec et sans cache|82 000 sans cache, 19 200 avec cache dans la fenêtre, 102 000 quand les requêtes sont trop espacées](/img/resources/prompt-caching-checklist.svg)

## La question et l'hypothèse

**Question :** pour un prompt avec un long préfixe stable, à partir de quel rythme de requêtes le cache fait-il baisser la facture, et quand la fait-il monter ?

**Hypothèse :** le cache gagne quand au moins deux requêtes réutilisent le même préfixe avant l'expiration du cache, et perd quand chaque requête paie la surcharge d'écriture sans jamais obtenir de succès.

Nous n'avons appelé aucune API pour tester cela. Les chiffres ci-dessous sont de l'arithmétique à partir de multiplicateurs documentés. La troisième section te donne les essais pour le mesurer toi-même.

## Hypothèses (toutes explicites, toutes modifiables)

D'après la [documentation du prompt caching](https://platform.claude.com/docs/en/build-with-claude/prompt-caching) d'Anthropic, telle que nous l'avons lue le 2026-12-02 :

- Écrire dans le cache par défaut de 5 minutes coûte **1,25 fois** le prix de base d'entrée. L'option d'une heure coûte **2 fois**.
- Lire depuis le cache coûte **0,1 fois** le prix de base d'entrée pour la plupart des modèles. Certains modèles indiquent un multiplicateur de lecture plus bas (0,05 ou 0,025), vérifie donc le tien.
- La durée de vie par défaut est de 5 minutes, prolongée sans frais supplémentaires chaque fois que le contenu en cache est utilisé.
- Les prompts sous une longueur minimale ne sont pas mis en cache, et aucune erreur n'est renvoyée. Le minimum dépend du modèle (la page indique 512, 1 024, 2 048 et 4 096 tokens selon les modèles).

Notre scénario (illustratif, pas un benchmark) :

- Préfixe stable : T = 8 000 tokens (consignes, texte de référence, exemples).
- Partie nouvelle par requête : 200 tokens (la question de l'utilisateur).
- Les tokens de sortie sont ignorés, puisque le cache ne les change pas.
- Nous mesurons le coût en **unités de tokens** au prix de base d'entrée. Multiplie par ton prix par token pour obtenir de l'argent. Les prix restent volontairement symboliques : prends-les sur la page de tarifs actuelle de ton fournisseur.

## Expérience 1 : sans cache contre avec cache dans la fenêtre

Dix requêtes, toutes dans les 5 minutes.

| Cas | Calcul | Unités de tokens |
| --- | --- | --- |
| Sans cache | 10 x (8 000 + 200) | 82 000 |
| Avec cache, lecture 0,1 | écriture 8 000 x 1,25 + 200, puis 9 x (8 000 x 0,1 + 200) | 10 200 + 9 000 = 19 200 |
| Avec cache, lecture 0,05 | 10 200 + 9 x (400 + 200) | 15 600 |

Économie : 19 200 / 82 000 = 23,4 % du coût d'origine, donc **76,6 % de moins**. Avec un taux de lecture de 0,05, 81 % de moins.

**Seuil de rentabilité.** Le coût du préfixe avec cache après N requêtes est `T x (1.25 + 0.1 x (N - 1))` ; sans cache, `T x N`. Résous `1.25 + 0.1 (N - 1) < N` : N > 1,22. Donc **la deuxième requête est déjà rentable**, si elle obtient un succès de cache.

## Expérience 2 : là où le cache perd

Si les requêtes arrivent à plus de 5 minutes d'intervalle, chacune trouve un cache expiré et paie de nouveau l'écriture.

| Cas | Calcul | Unités de tokens |
| --- | --- | --- |
| Sans cache | 10 x 8 200 | 82 000 |
| Avec cache, chaque requête échoue | 10 x (8 000 x 1,25 + 200) | 102 000 |
| Cache d'une heure, intervalles inférieurs à 1 heure | 8 000 x 2 + 200, puis 9 x (800 + 200) | 16 200 + 9 000 = 25 200 |

Trafic espacé avec le cache par défaut : **24,4 % de plus** que sans cache. L'option d'une heure coûte une écriture plus chère mais gagne si les intervalles se situent entre 5 et 60 minutes. Calcule tes vrais intervalles à partir des journaux avant de choisir.

**Total sur une journée.** Cinq rafales de dix requêtes par jour : sans cache 5 x 82 000 = 410 000 unités ; avec cache 5 x 19 200 = 96 000 unités. C'est le même 76,6 %, à l'échelle de ton prix.

## Expérience 3 : lance-le toi-même en trois appels

Ce croquis utilise l'API Messages d'Anthropic. Nous n'avons pas exécuté ce code exact ici ; vérifie les noms de champs dans la documentation. Utilise un préfixe plus long que le minimum de ton modèle.

```python
import anthropic
client = anthropic.Anthropic()
LONG_TEXT = open("reference.txt").read()   # your stable prefix

def ask(question, prefix=LONG_TEXT):
    r = client.messages.create(
        model="YOUR-MODEL", max_tokens=100,
        system=[{"type": "text", "text": prefix,
                 "cache_control": {"type": "ephemeral"}}],
        messages=[{"role": "user", "content": question}],
    )
    u = r.usage
    print(u.cache_creation_input_tokens, u.cache_read_input_tokens, u.input_tokens)

ask("Question one?")   # expect: write > 0, read = 0
ask("Question two?")   # expect: write = 0, read > 0
```

Les trois nombres sont les tokens d'écriture dans le cache, de lecture depuis le cache et d'entrée normale. D'après la documentation, l'entrée totale est la somme des trois. Si l'écriture et la lecture valent toutes deux 0, le prompt n'a pas été mis en cache.

Forme attendue du tableau de résultats (remplis-le avec tes propres chiffres) :

| Essai | Écriture | Lecture | Entrée normale |
| --- | --- | --- | --- |
| 1 : premier appel | environ T | 0 | environ 200 |
| 2 : deuxième appel, même préfixe | 0 | environ T | environ 200 |
| 3 : deuxième appel, un horodatage ajouté en haut | environ T | 0 | environ 200 |

L'essai 3 montre le bug classique : toute modification dans le préfixe fait tout recalculer après la première différence.

## Règles de structure et pourquoi chacune marche

Le cache réutilise le **préfixe** d'un prompt, donc l'ordre compte.

```text
[ stable ]   system instructions
[ stable ]   reference documents
[ stable ]   examples
[ changing ] current question   <- only this part is new
```

- **Le contenu stable d'abord.** Pourquoi : le cache compare depuis le début. Pour vérifier : ton nombre de lectures égale la taille de la partie stable.
- **Le contenu qui change à la fin.** Pourquoi : la question de l'utilisateur diffère à chaque fois, elle doit donc se placer après la partie en cache.
- **Pas d'horodatages, de noms d'utilisateurs ni d'identifiants aléatoires près du début.** Pourquoi : un seul caractère modifié tôt casse la correspondance. Pour vérifier : compare les 500 premiers caractères de deux requêtes.
- **Outils, exemples et documents toujours dans le même ordre.** Pourquoi : réordonner, c'est modifier.
- **Évite les petites retouches de formulation dans la partie stable.** Pourquoi : chaque retouche force une nouvelle écriture au prix majoré.

## Erreurs courantes

- Activer le cache pour des prompts ponctuels.
- Ne lire que le total des tokens d'entrée, sans séparer écriture et lecture.
- Supposer un succès de cache alors que le prompt est sous la longueur minimale.
- Mettre la date du jour dans le prompt système.
- Comparer des fournisseurs sur la remise affichée sans vérifier les coûts d'écriture et les durées de vie.

## Pour aller plus loin

**Autres fournisseurs.** Le [guide du prompt caching](https://developers.openai.com/api/docs/guides/prompt-caching) d'OpenAI décrit un cache activé par défaut pour les modèles pris en charge, avec une remise sur l'entrée en cache qui dépend du modèle. La [documentation de cache de Gemini](https://aistudio.google.com/docs/caching) de Google décrit un cache implicite et un cache explicite que tu gères toi-même. La logique du seuil de rentabilité est la même ; les chiffres diffèrent.

**Latence.** Le cache peut aussi réduire le délai avant le premier token pour les longs préfixes. Mesure-le plutôt que de le supposer.

**Rafales parallèles.** Si tu envoies de nombreuses requêtes identiques au même instant, la première peut encore être en train d'écrire le cache quand les autres démarrent. Nous ne l'avons pas testé ; mesure-le avec le test en trois appels avant de t'y fier.

**Quand ce conseil ne s'applique pas :** les prompts courts, les tâches ponctuelles et les prompts qui changent en haut n'y gagnent rien. Et le cache change la facturation et la vitesse, pas les réponses.

## Questions fréquentes

### Le cache change-t-il les réponses du modèle ?

Non. Il change la façon dont l'entrée répétée est traitée et facturée.

### Comment savoir que ça a marché ?

Lis les champs d'usage : une lecture de cache supérieure à zéro à la deuxième requête et aux suivantes. Si les lectures restent à zéro, compare deux prompts consécutifs et cherche la première différence.

### Et si mes requêtes sont espacées de plusieurs minutes ?

Compare le cache par défaut de 5 minutes avec l'option d'une heure en utilisant tes vrais intervalles, comme dans l'expérience 2.

### Mon préfixe est-il trop court ?

Les modèles ont une longueur minimale pour la mise en cache. En dessous, rien n'est mis en cache et aucune erreur n'apparaît.

### Puis-je utiliser les mêmes chiffres pour d'autres fournisseurs ?

Non. Les multiplicateurs, les minimums et les durées de vie diffèrent. Refais le tableau avec leur grille tarifaire actuelle.

## Sources

Dernière vérification : 2026-12-02.

- [Anthropic: Prompt caching](https://platform.claude.com/docs/en/build-with-claude/prompt-caching)
- [OpenAI: Prompt caching](https://developers.openai.com/api/docs/guides/prompt-caching)
- [Google Gemini API: Context caching](https://aistudio.google.com/docs/caching)
- [Anthropic: Context windows](https://platform.claude.com/docs/en/build-with-claude/context-windows)

Les prix, les longueurs minimales et les durées de vie changent : revérifie-les avant de te fier à un chiffre de cette page.

## Voir aussi

- [Le prompt caching expliqué](@guide:caching)
- [Qu'est-ce qu'un token](@guide:tokens)
- [La fenêtre de contexte expliquée](@guide:context)
- Les prompts système expliqués
- [Pourquoi l'IA a oublié : dépannage du contexte](@res:context)

## Checklist imprimable {#print}

### Le cache convient-il à ce prompt ?

- [ ] Le même long texte (consignes, documents, exemples) est envoyé de nombreuses fois.
- [ ] Les requêtes arrivent assez souvent pour réutiliser le cache avant son expiration.
- [ ] Le prompt est plus long que la longueur minimale de mise en cache du fournisseur.

Si les trois sont vrais, le cache a de bonnes chances d'aider.

### Structure

- [ ] Le contenu stable vient d'abord : consignes, documents de référence, exemples.
- [ ] Le contenu qui change vient à la fin : la question en cours de l'utilisateur.
- [ ] Pas d'horodatages, de noms d'utilisateurs ni d'identifiants aléatoires près du début.
- [ ] Les outils, les exemples et les documents sont toujours dans le même ordre.
- [ ] J'évite les petites retouches de formulation dans la partie stable.

### Vérifier

- [ ] J'ai lu le rapport d'usage : tokens d'écriture dans le cache, de lecture depuis le cache et d'entrée normale.
- [ ] Les lectures de cache sont supérieures à zéro à la deuxième requête et aux suivantes.
- [ ] Si les lectures sont à zéro, je compare deux prompts consécutifs pour trouver la première différence.

### Rappels

- [ ] J'ai consulté la documentation actuelle de mon fournisseur pour les prix, les longueurs minimales et les durées de vie.
- [ ] Je me rappelle que le cache ne change pas les réponses, seulement la façon dont l'entrée répétée est traitée et facturée.
