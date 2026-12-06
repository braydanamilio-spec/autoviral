---
id: get-api-key
title: Comment obtenir une clé d'API Gemini, ou Claude, en toute sécurité
seo_title: Comment obtenir une clé d'API Gemini (et Claude)
description: Obtenir une clé d'API dans Google AI Studio ou la console Claude : étapes officielles, facturation, données, limites et premières vérifications.
order: 239
category: workflows
tags: clés d'API|sécurité de l'IA|Gemini API
tagkeys: api-keys|ai-security
flow: Choisir le fournisseur>Lire les conditions>Créer la clé>La restreindre>Définir la variable
glance: Où=uniquement la console officielle|Abonnement chat Claude=facturé séparément de l'API|Première règle=ne jamais coller la clé dans un chat
anchors: comment obtenir une clé d'API Gemini|clé d'API Gemini|clé d'API Claude|créer une clé d'API
sources: Gemini API: using API keys|https://aistudio.google.com/docs/api-key;;Gemini API: billing|https://aistudio.google.com/docs/billing;;Gemini API additional terms|https://aistudio.google.com/docs/terms;;Claude docs: get your API key|https://platform.claude.com/docs/en/get-api-key;;Claude docs: authentication|https://platform.claude.com/docs/en/manage-claude/authentication;;Claude docs: developer API keys|https://platform.claude.com/docs/en/manage-claude/api-keys;;Claude Help: paid plans and the API are billed separately|https://support.claude.com/en/articles/9876003-i-have-a-paid-claude-subscription-pro-max-team-or-enterprise-plans-why-do-i-have-to-pay-separately-to-use-the-claude-api-and-console;;Claude Help: API key best practices|https://support.claude.com/en/articles/9767949-api-key-best-practices-keeping-your-keys-safe-and-secure
related: api-key-safety, what-is-api, ai-on-phone, gemini-beginner-guide, rate-limit-429
level: Débutant
value: Les étapes de création des deux fournisseurs côte à côte, avec les décisions à prendre avant et juste après la création de la clé.
format: mini-project-walkthrough
opening: direct-answer
date: 2027-03-10
publish_at: 2027-03-10T10:00
verified: 2026-12-05
approved: 2026-12-05 owner standing rule 2026-12-04: web articles publish when QA passes; translation reviewed by a separate AI agent (owner decision 2026-12-05 relayed by coordinating session: no native review)
---

Voici comment obtenir une clé d'API Gemini : **connecte-toi à Google AI Studio, ouvre sa [page des clés d'API](https://aistudio.google.com/apikey), crée une clé, restreins-la et range-la en dehors de ton code**. Pour Claude, connecte-toi à la Claude Console, ouvre la page des clés d'API, choisis Create key, définis son expiration et sa portée, puis copie-la aussitôt, car elle n'est affichée qu'une fois. Les sections suivantes expliquent les décisions à prendre en chemin, pour que la clé ne te réserve pas de surprise plus tard.

Les noms des boutons et les écrans changent. Quand cette page et celle du fournisseur ne disent pas la même chose, suis le fournisseur.

## Vérifie que tu as vraiment besoin d'une clé

Une clé permet à un programme d'appeler un modèle. Il t'en faut une pour lancer ton propre script, ou pour connecter un outil qui la demande. Il n'en faut pas pour discuter dans une application ou sur un site web. Si l'idée est nouvelle pour toi, lis d'abord [ce qu'est une API](@guide:what-is-api). Si tu veux seulement essayer Gemini en chat, le [guide Gemini pour débutants](@guide:gemini-beginner-guide) est un départ plus facile.

| Question | API Gemini | API Claude |
| --- | --- | --- |
| Où les clés sont créées | Google AI Studio | Claude Console |
| Variable lue par les outils | `GEMINI_API_KEY` ou `GOOGLE_API_KEY` | `ANTHROPIC_API_KEY` |
| Facturation | Une offre gratuite existe ; l'offre payante exige la facturation | Distincte des abonnements chat Claude |
| Limiter une clé | Restreindre à l'API Gemini, et par origine | Expiration et portée d'espace de travail |

## À vérifier avant de cliquer

- **Âge et conditions.** Les [conditions de l'API Gemini](https://aistudio.google.com/docs/terms) de Google exigent que les utilisateurs aient 18 ans ou plus. Lis les conditions en vigueur du fournisseur que tu choisis.
- **Ce que deviennent tes prompts.** Sur les services Gemini non payants, Google dit utiliser les prompts et les réponses pour améliorer ses produits, que des relecteurs humains peuvent les lire, et que tu ne devrais pas envoyer d'informations sensibles, confidentielles ou personnelles. Les services payants sont traités différemment, et les conditions ont leurs propres règles pour les utilisateurs de l'EEE, de la Suisse et du Royaume-Uni. Elles disent aussi que seuls les services payants peuvent être utilisés quand tu mets une application ou un client d'API à la disposition d'utilisateurs situés là.
- **Qui paie.** Le [centre d'aide de Claude](https://support.claude.com/en/articles/9876003-i-have-a-paid-claude-subscription-pro-max-team-or-enterprise-plans-why-do-i-have-to-pay-separately-to-use-the-claude-api-and-console) indique que l'usage de l'API est facturé séparément des abonnements chat payants. Certains abonnements peuvent inclure un crédit d'API : vérifie ce que dit le tien.
- **À qui est le compte.** Un compte professionnel ou scolaire peut bloquer la création de clés ou exiger une autorisation. Demande d'abord, au lieu d'utiliser une clé personnelle pour des données de travail.

## Obtenir une clé d'API Gemini

1. Va sur Google AI Studio en tapant l'adresse ou en utilisant un favori, et connecte-toi.
2. Ouvre la page des clés d'API. D'après le [guide officiel des clés](https://aistudio.google.com/docs/api-key), c'est là qu'elles sont créées. Si tu as déjà un projet Google Cloud, il faudra peut-être d'abord l'importer dans AI Studio.
3. Crée une clé et choisis ou confirme le projet. Donne-lui un nom qui dit à quoi elle sert, si l'écran le permet.
4. Copie la clé dans un gestionnaire de mots de passe ou de secrets. Ne la laisse pas dans une application de notes, un brouillon d'e-mail ou une discussion avec toi-même.
5. Vérifie ses restrictions.

Le guide de Google dit que les nouvelles clés créées dans AI Studio sont des « auth keys », liées à un compte de service et limitées à l'API Gemini par défaut. Il dit aussi que les anciennes clés sans restriction sont rejetées. Si tu réutilises une vieille clé et que les appels échouent, regarde cela avant tout le reste. Pour une clé sans restriction, le guide montre comment la restreindre à la seule API Gemini. Tu peux en plus limiter les adresses IP ou les applications autorisées à utiliser une clé, depuis la page des identifiants de Google Cloud.

Côté coût, [la page de facturation](https://aistudio.google.com/docs/billing) dit que les nouveaux comptes commencent sur une offre gratuite avec certains modèles et certaines limites. Passer à l'offre payante implique de lier un compte de facturation, et lors de la consultation la page décrivait un prépaiement minimal de 5 $ (dollars américains) ou l'équivalent. Elle décrit aussi des plafonds de dépense et précise que les frais peuvent dépasser le plafond d'un projet, car les données de facturation arrivent avec du retard. Un plafond est un frein qui réagit avec retard, pas un mur.

## Obtenir une clé d'API Claude

1. Connecte-toi à la [Claude Console](https://platform.claude.com/), ou crée un compte là.
2. Ouvre la page des clés d'API.
3. Choisis **Create key**. Les [étapes officielles](https://platform.claude.com/docs/en/get-api-key) précisent que la fenêtre peut d'abord proposer d'autres façons de se connecter.
4. Nomme la clé, puis choisis sa durée, sous quelle identité elle agit et quel espace de travail elle couvre.
5. Copie-la immédiatement. La Console n'affiche la clé complète qu'une fois. Si tu la perds, crée-en une nouvelle.

L'expiration ne peut plus être modifiée après la création, d'après la [référence sur les clés](https://platform.claude.com/docs/en/manage-claude/api-keys). Pour une expérience de week-end, choisis-en une courte. Pour quelque chose qui tourne sans surveillance, décide qui la renouvellera avant de choisir sans expiration. La même référence recommande une clé personnelle pour un outil que tu es seul à lancer, et une clé de compte de service pour un travail partagé ou sans surveillance.

Si le bouton Create key est absent ou grisé, ton rôle ne le permet peut-être pas, ou un administrateur de l'organisation a désactivé la création de clés. Demande-lui. N'emprunte pas la clé d'un collègue.

Tu n'as peut-être même pas besoin d'une clé à longue durée. La [page d'authentification d'Anthropic](https://platform.claude.com/docs/en/manage-claude/authentication) dit que sur ton propre ordinateur, tu peux te connecter avec son outil en ligne de commande au lieu de créer une clé. Note qu'un `ANTHROPIC_API_KEY` défini est prioritaire sur cette connexion.

## Transmettre la clé à ton programme

Les deux fournisseurs documentent des variables d'environnement. Sous bash ou zsh, ceci lit la valeur sans l'afficher à l'écran ni l'écrire dans l'historique des commandes :

```bash
read -rs GEMINI_API_KEY
export GEMINI_API_KEY
```

Colle la clé après la première ligne et appuie sur Entrée. Pour Claude, utilise `ANTHROPIC_API_KEY` dans les deux lignes. La variable ne dure que le temps de cette session de terminal, ce qui est une bonne chose pendant les essais. Sous Windows, définis-la dans les réglages des variables d'environnement et ouvre un nouveau terminal.

Un piège côté Gemini : Google dit que si `GOOGLE_API_KEY` et `GEMINI_API_KEY` sont toutes deux définies, `GOOGLE_API_KEY` l'emporte. Une ancienne valeur à cet endroit peut faire croire qu'une nouvelle clé est défectueuse.

Pour confirmer que la variable existe sans l'afficher, lance :

```bash
test -n "$GEMINI_API_KEY" && echo "set" || echo "missing"
```

Cela prouve seulement que la variable n'est pas vide. Cela ne prouve pas que la clé est valide. Pour cela, suis le démarrage rapide du fournisseur, comme [Get started with Claude](https://platform.claude.com/docs/en/get-started), avec une toute petite requête. Installe les bibliothèques dans un [environnement virtuel Python](@guide:python-venv) pour garder ton système propre.

Conserver la clé au-delà d'une session, utiliser un fichier `.env`, la tenir hors de Git et gérer une fuite sont des sujets à part. Ils sont traités pas à pas dans [comment stocker ses clés d'API en sécurité](@guide:api-key-safety). Lis-le avant ton premier commit.

## Quand le premier appel échoue

| Ce que tu vois | Où chercher en priorité |
| --- | --- |
| Erreur d'authentification | Variable vide, mauvais nom, espace en trop, clé expirée ou désactivée |
| Erreur de permission | Rôle, espace de travail ou restrictions de la clé |
| Erreur citant un en-tête d'espace de travail | Une clé Claude dont la portée couvre toute l'organisation |
| Trop de requêtes | Limite de débit ou quota de ton niveau |
| Message de facturation ou de crédit | Configuration de la facturation de ce projet ou de ce compte |

Pour des réponses « trop de requêtes » répétées, vois [les limites 429 et le backoff](@guide:rate-limit-429). Quand tu demandes de l'aide, envoie le type d'erreur et l'identifiant de la requête, jamais la clé.

## Pour aller plus loin

**Une clé par usage.** Des clés distinctes pour les tests et pour tout ce qui est réel permettent d'en couper une sans casser l'autre. L'[article de bonnes pratiques](https://support.claude.com/en/articles/9767949-api-key-best-practices-keeping-your-keys-safe-and-secure) d'Anthropic le suggère, tout comme de surveiller les pages d'utilisation et de journaux.

**Outils tiers.** Coller une clé dans le site ou l'application de quelqu'un d'autre lui donne la possibilité de dépenser sur ton compte. Anthropic conseille de ne le faire que si tu fais confiance au développeur. Les offres de clés gratuites ou bradées venant d'inconnus sont une raison de passer ton chemin.

**N'embarque jamais une clé dans une application.** Le guide de Google dit de ne pas écrire de clés en dur dans des applications web ou mobiles. Place ton propre serveur entre l'application et le fournisseur.

**Estime avant de boucler.** Un script qui réessaie ou s'exécute selon une planification peut consommer bien plus qu'un seul test. Apprends [comment les tokens sont comptés](@guide:tokens) et pourquoi [les coûts d'un agent grimpent](@guide:agent-cost). Fixe la limite de dépense que ton compte propose avant de laisser quoi que ce soit sans surveillance.

**Supprime ce que tu n'utilises pas.** La Claude Console permet de désactiver une clé, ce qui est réversible, ou de la supprimer, ce qui est définitif. Google conseille de créer et déployer une remplaçante avant de désactiver une ancienne clé encore en service. Si une clé a fuité, considère que la rapidité compte plus que la continuité de service.

## Questions fréquentes

### Une clé d'API Gemini est-elle gratuite ?

Google décrit une offre gratuite avec des modèles et des limites de débit restreints. Les limites et l'éligibilité peuvent changer : lis la page de facturation de ton compte avant de compter dessus.

### Un abonnement chat Claude payant inclut-il une clé d'API ?

L'API est facturée séparément des abonnements chat payants. Les clés se créent dans la Claude Console. Vérifie si ton abonnement inclut un crédit d'API.

### J'ai fermé la fenêtre sans copier la clé Claude. Puis-je la revoir ?

Non. La clé complète n'est montrée qu'une fois. Supprime celle qui ne sert pas et crée-en une autre.

### Puis-je utiliser la même clé sur deux ordinateurs ?

Cela fonctionne techniquement, mais des clés distinctes sont plus faciles à tracer et à couper. Donne à chaque personne sa propre clé.

### Dois-je coller ma clé dans un chatbot pour déboguer mon code ?

Non. Remplace-la par un texte factice. Si tu l'as déjà collée, crée une nouvelle clé et retire l'ancienne.
