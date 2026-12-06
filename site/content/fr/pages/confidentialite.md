---
id: privacy
title: Politique de confidentialité
short: Confidentialité
description: Les données personnelles que nous collectons, pourquoi, qui les reçoit, combien de temps nous les conservons et vos droits.
effective: 2026-12-02
updated: 2026-12-02
---

La présente Politique de confidentialité explique comment {{operator}} (« nous », « notre ») traite les données personnelles lorsque vous consultez AI Step Guide (le « Site »). Le Site est un site pédagogique statique, qui sert aussi de point de ralliement à nos chaînes YouTube et Facebook. Nous l'avons conçu pour collecter le moins de données personnelles possible, et cette politique décrit en termes simples ce que cela signifie concrètement.

En résumé : nous ne proposons ni comptes utilisateurs, ni commentaires, ni publicité, ni suivi publicitaire, nous n'utilisons pas de cookies de traçage, et nous ne vendons ni ne partageons vos informations personnelles. Les seules données que nous traitons sont les données techniques nécessaires à l'affichage du Site, une petite préférence de langue enregistrée dans votre propre navigateur, et les messages que vous choisissez de nous envoyer. Nous mesurons la fréquentation uniquement avec Cloudflare Web Analytics, respectueux de la vie privée (sans cookies, sans suivi inter-sites).

## 1. Qui sommes-nous

Le Site est exploité par {{operator}}, établi(e) en {{country}}. Au sens du Règlement général sur la protection des données (« RGPD »), du RGPD britannique, de la loi française n° 78-17 du 6 janvier 1978 relative à l'informatique, aux fichiers et aux libertés (« loi Informatique et Libertés ») et des textes similaires, {{operator}} est le « responsable de traitement » (au Brésil, le « controlador » de la LGPD ; en Californie, la « business » du CCPA/CPRA) pour les données personnelles limitées décrites ci-dessous.

Vous pouvez nous contacter pour toute question relative à cette politique via : {{contact}}.

## 2. Données que nous collectons

Cette liste est volontairement courte. Nous ne traitons que les catégories de données suivantes.

### 2.1 Journaux du serveur et du CDN

Lorsque vous chargez une page, votre navigateur envoie une requête à notre hébergeur. Comme la quasi-totalité des sites web, l'infrastructure d'hébergement enregistre automatiquement des informations techniques sur cette requête, en général :

- votre adresse IP ;
- le type de navigateur et d'appareil (le « user agent ») ;
- l'URL de la page ou du fichier demandé ;
- la date et l'heure de la requête, ainsi que le code de réponse.

Le Site est hébergé sur Firebase Hosting, un service de Google. Ces journaux sont générés et traités par l'hébergeur afin que le Site puisse être diffusé, sécurisé et protégé contre les abus. Nous n'en tirons aucun profil de visiteur.

### 2.2 Correspondance

Si vous nous contactez, par exemple par e-mail ou via le formulaire de contact, nous recevons le contenu de votre message et les informations que vous choisissez d'y inclure. Le formulaire de contact des pages [Contact](/fr/contact/) et [Collaborer avec nous](/fr/partenariats/) collecte votre nom, votre adresse e-mail, le thème, l'objet, votre message et la langue d'interface de la page. Nous n'utilisons ces informations que pour vous répondre : ni prospection ni newsletter, ni profilage, et nous ne les vendons ni ne les partageons. Pour protéger le formulaire contre les robots et les abus, votre adresse IP est traitée techniquement (sans être conservée par nous) par Cloudflare Turnstile (protection anti-robots, sans cookie publicitaire) et par un Worker Cloudflare qui limite le nombre de requêtes. Votre message est remis par e-mail dans la boîte de l'exploitant du site (messagerie Google) via Cloudflare Email Routing. Nous ne tenons ni base de données ni copie des messages sur nos propres serveurs. Cloudflare et Google agissent comme sous-traitants ou destinataires (voir la section 7).

### 2.3 Espace d'administration réservé au propriétaire

Il existe un espace réservé à l'exploitant. Il utilise la connexion Google et n'existe que pour l'exploitant. Il n'est pas destiné aux visiteurs, vous n'avez rien à y faire et nous ne créons pas de comptes pour les visiteurs.

### 2.4 Ce qui se passe dans votre navigateur (préférence de langue)

Certaines opérations ont lieu uniquement dans votre navigateur et ne sont jamais envoyées ni à nous ni à un serveur :

- **Choix de la langue :** si vous choisissez manuellement une langue dans le sélecteur de langue, le Site enregistre un élément fonctionnel dans le localStorage de votre navigateur, sous la clé `lang` (avec la valeur en, vi, pt, de ou fr), afin de mémoriser votre choix lors de vos prochaines visites. Si vous fermez le bandeau de suggestion de langue, il enregistre `langbar` avec la valeur 1 pour que le bandeau ne réapparaisse pas. Ces éléments ne sont pas des cookies, ne servent pas au suivi, ne quittent jamais votre navigateur, et vous pouvez les effacer à tout moment dans les paramètres de votre navigateur. Rien n'est enregistré tant que vous n'avez pas fait ce choix.
- **Suggestion de langue :** lors d'une première visite sur la page d'accueil et les guides en anglais, le Site lit localement, dans votre navigateur, le réglage de langue de celui-ci (navigator.languages) et votre fuseau horaire afin de vous suggérer, ou d'ouvrir, la langue correspondante. Ces informations ne sont envoyées à aucun serveur et aucun service de géolocalisation par IP n'est utilisé.
- **Recherche et estimateur de tokens :** la page de recherche et l'estimateur de tokens fonctionnent dans votre navigateur. Ce que vous y saisissez est traité sur votre appareil et ne nous est pas transmis.
- **Outils gratuits et créateur de vidéos :** les outils gratuits de ce site, y compris le créateur de vidéos, fonctionnent entièrement dans votre navigateur. Le texte, les réglages et les vidéos que vous créez ne sont pas envoyés vers nos serveurs. Si nous activons un jour un assistant facultatif d'écriture de script par IA, le sujet que vous saisiriez serait envoyé à notre serveur et à un fournisseur d'IA tiers pour générer un brouillon, et nous mettrions à jour cette politique au préalable.

Ces données restant sur votre appareil, nous ne les recevons pas et nous ne pouvons pas y accéder.

### 2.5 Rien d'autre

Nous ne collectons aucune autre donnée personnelle auprès des visiteurs. Voir notamment la section 3.

## 3. Données que nous ne collectons pas

Pour éviter tout doute, à la date de cette politique, le Site :

- n'a **aucun compte utilisateur**, aucune inscription ni connexion pour les visiteurs ;
- n'a **aucun commentaire**, forum ni contenu généré par les utilisateurs ;
- n'a **aucun formulaire** collectant des données personnelles, hormis le formulaire de contact décrit à la section 2.2 ;
- n'a **aucune publicité**, ni cookie ou identifiant publicitaire ;
- utilise uniquement Cloudflare Web Analytics, respectueux de la vie privée (sans cookies, sans suivi inter-sites), et aucun autre cookie ou pixel de traçage ;
- n'utilise **pas de fingerprinting** (empreinte numérique) ni de suivi inter-sites ;
- n'utilise **aucun service de géolocalisation par IP** ;
- ne **collecte pas sciemment de données sensibles** (par exemple de santé, biométriques ou financières) ni de données concernant des enfants.

Si nous ajoutons un jour un outil de mesure d'audience, de la publicité, des commentaires ou toute autre fonctionnalité traitant des données personnelles, nous mettrons cette politique à jour avant la mise en ligne de la fonctionnalité. Si nous ajoutons un outil de mesure d'audience gratuit, nous nommerons l'outil, décrirons ce qu'il collecte et, lorsque la loi l'exige, nous recueillerons d'abord votre consentement.

## 4. Bases légales du traitement

Lorsque le RGPD, le RGPD britannique ou des lois similaires s'appliquent, chaque utilisation de données personnelles doit reposer sur une base légale (article 6 du RGPD). Les nôtres sont les suivantes :

- **Intérêt légitime** (RGPD, art. 6, par. 1, point f) : pour les journaux du serveur, la sécurité, la prévention des abus et le maintien du Site en état de fonctionnement et de disponibilité. Nous mettons en balance ces intérêts avec vos droits et limitons les données au strict minimum.
- **Consentement** (art. 6, par. 1, point a) : lorsque nous nous y fions, par exemple pour d'éventuels outils de mesure d'audience ou cookies optionnels que nous ajouterions à l'avenir. Vous pouvez retirer votre consentement à tout moment, sans que cela affecte les traitements antérieurs.
- **Obligation légale** (art. 6, par. 1, point c) : lorsque nous devons conserver ou communiquer des informations pour respecter la loi, une décision de justice ou une demande valable d'une autorité.
- **Mesures précontractuelles prises à votre demande / intérêt légitime** : lorsque vous nous écrivez et que nous devons lire votre message et y répondre.

La préférence de langue enregistrée dans votre navigateur est fonctionnelle et n'est définie qu'à votre demande, lorsque vous choisissez une langue. Au titre de la LGPD brésilienne, nous nous appuyons sur les bases équivalentes (intérêt légitime, consentement et respect d'une obligation légale). Au titre du droit vietnamien, nous traitons les données sur la base du consentement ou d'autres fondements autorisés par le décret 13/2023/ND-CP et la loi sur la protection des données personnelles, le cas échéant.

## 5. Pourquoi nous utilisons des données

Nous n'utilisons les données limitées décrites ci-dessus que pour :

1. diffuser le Site vers votre navigateur et le maintenir fiable et sécurisé ;
2. mémoriser votre choix de langue et vous proposer une langue pertinente ;
3. détecter, prévenir et analyser les abus, les attaques et les problèmes techniques ;
4. lire les messages que vous nous envoyez et y répondre ;
5. conserver des enregistrements lorsque la loi nous y oblige ;
6. protéger nos droits, nous défendre dans le cadre de réclamations juridiques et faire respecter nos [Conditions d'utilisation](/fr/conditions-utilisation/).

Nous n'utilisons pas vos données à des fins publicitaires, de profilage ou de prise de décision automatisée, et nous ne les vendons pas.

## 6. Cookies et traceurs

Le Site ne dépose actuellement aucun cookie qui lui soit propre et n'utilise aucune technologie de suivi. Il utilise les éléments de localStorage décrits à la section 2.4 uniquement pour votre préférence de langue. Les détails complets, y compris ce qui se passe lorsque vous suivez des liens vers des sites tiers, figurent dans notre [Politique de cookies](/fr/politique-cookies/). Sur les pages qui contiennent le formulaire de contact, Cloudflare Turnstile est chargé pour la protection anti-robots ; il ne dépose aucun cookie publicitaire ni de suivi (voir la [Politique de cookies](/fr/politique-cookies/)).

Conformément à l'article 82 de la loi Informatique et Libertés (transposition de la directive ePrivacy) et aux lignes directrices de la CNIL sur les cookies et autres traceurs, le dépôt ou la lecture d'informations sur votre terminal est exempté de consentement lorsqu'il est strictement nécessaire à la fourniture du service que vous avez demandé. Ce qui précède est notre analyse ; elle n'est pas un avis juridique.

## 7. Qui reçoit les données (sous-traitants et destinataires)

Nous ne vendons ni ne louons de données personnelles. Les données peuvent être traitées par les parties suivantes :

- **Google (Firebase Hosting et infrastructure associée) :** héberge le Site et traite les journaux du serveur et du CDN en qualité de prestataire de services. La connexion Google utilisée pour l'espace d'administration réservé au propriétaire est également fournie par Google. Google traite les données selon ses propres conditions et sa propre politique de confidentialité.
- **Cloudflare :** fournit Turnstile (protection anti-robots du formulaire de contact), un Worker qui traite le formulaire et limite le nombre de requêtes, ainsi qu'Email Routing qui transmet votre message. Cloudflare traite votre adresse IP et le contenu de votre message pour notre compte, en tant que sous-traitant.
- **Google (messagerie) :** reçoit votre message dans la boîte de l'exploitant du site, en tant que prestataire de messagerie et destinataire.
- **YouTube (Google) et Meta (Facebook) :** le Site renvoie vers nos chaînes. Lorsque vous cliquez sur un lien et quittez le Site, YouTube ou Meta reçoit vos données conformément à ses propres politiques et peut déposer des cookies (voir la section 11). Nous n'intégrons actuellement ni leurs lecteurs ni leurs widgets sur le Site.
- **Autres sites liés :** les articles et ressources peuvent renvoyer vers des sites externes, comme ceux de fournisseurs d'outils d'IA. Une fois que vous avez quitté le Site, les pratiques de confidentialité de ce site s'appliquent.
- **Conseillers professionnels et autorités :** lorsque cela est nécessaire pour respecter la loi, protéger nos droits ou répondre à une demande légale.
- **Ayants cause :** si le Site est transféré à un autre exploitant, les données seraient transférées sous réserve de la présente politique.

## 8. Transferts internationaux

Notre hébergeur exploite une infrastructure mondiale ; les journaux relatifs à votre visite peuvent donc être traités dans des pays autres que le vôtre, notamment aux États-Unis. Lorsque le RGPD, le RGPD britannique ou des lois similaires s'appliquent, ces transferts reposent sur des garanties mises en place par le prestataire, telles qu'une décision d'adéquation de la Commission européenne, les clauses contractuelles types de la Commission européenne (et l'addendum britannique ou l'IDTA le cas échéant) ou d'autres mécanismes de transfert licites. Vous pouvez nous demander des informations sur ces garanties via le moyen de contact indiqué plus haut. Le formulaire de contact repose sur Cloudflare et la messagerie Google, qui opèrent eux aussi à l'échelle mondiale ; ce que vous envoyez par ce biais peut donc être traité aux États-Unis ou dans d'autres pays. Lorsque le RGPD, le RGPD britannique ou des lois similaires s'appliquent, nous nous appuyons, pour ces prestataires, sur les mêmes types de garanties que ci-dessus.

## 9. Durée de conservation

- **Journaux du serveur :** conservés par l'hébergeur pour la durée prévue par ses propres politiques. Nous ne maîtrisons ni ne prolongeons cette durée.
- **Préférence de langue :** reste dans votre navigateur jusqu'à ce que vous l'effaciez ; nous ne pouvons ni la voir ni la supprimer à votre place.
- **Correspondance :** conservée uniquement le temps nécessaire pour traiter votre demande et son suivi, puis supprimée. Les messages du formulaire de contact ne sont pas stockés dans une base de données ni copiés sur nos serveurs ; ils n'existent que dans la boîte de l'exploitant. Vous pouvez nous demander à tout moment de supprimer votre message en écrivant à {{contact}}. Nous pouvons la conserver plus longtemps lorsque la loi l'exige ou pour défendre des droits en justice.
- **Données techniques du formulaire de contact :** votre adresse IP est traitée par Cloudflare (Turnstile et le Worker de limitation) uniquement pour effectuer la vérification et n'est pas conservée par nous ; les règles de conservation propres à Cloudflare s'appliquent.
- **Tout le reste :** nous ne conservons aucune autre donnée personnelle de visiteur.

## 10. Sécurité

Nous nous appuyons sur les mesures de sécurité de l'hébergeur (y compris la diffusion chiffrée en HTTPS) et gardons le Site simple : il est statique, n'a aucune base de données de visiteurs et aucun compte visiteur, ce qui réduit les risques. L'espace d'administration est réservé à l'exploitant par connexion Google. Aucun système n'est parfaitement sûr et nous ne pouvons garantir une sécurité absolue. Si une violation de données personnelles vous concerne et que la loi l'exige, nous vous en informerons ainsi que l'autorité compétente, comme requis.

## 11. Liens et plateformes tiers

Le Site contient des liens vers YouTube, Facebook et d'autres sites externes. Nous ne contrôlons ni ces sites, ni leur contenu, ni leurs cookies et pratiques en matière de données. Cliquer sur un lien, regarder une vidéo sur YouTube ou suivre notre page Facebook relève des politiques de la plateforme concernée. Nous vous encourageons à les lire. Toute relation d'affiliation, si elle devait être mise en place, serait signalée et expliquée dans notre [Déclaration d'affiliation et de revenus](/fr/liens-affilies/).

## 12. Vos droits

Selon l'endroit où vous vivez, vous pouvez disposer de tout ou partie des droits suivants. Nous les respectons pour tous les visiteurs dans la mesure du raisonnable, même lorsque la loi ne l'exige pas strictement.

### 12.1 Union européenne et Royaume-Uni (RGPD et RGPD britannique), France comprise

Vous avez le droit d'accéder à vos données personnelles (art. 15), de les faire rectifier (art. 16), de les faire effacer (« droit à l'oubli », art. 17), d'en obtenir la limitation (art. 18), de les recevoir dans un format portable (art. 20), de vous opposer à un traitement fondé sur l'intérêt légitime (art. 21), de ne pas faire l'objet d'une décision fondée exclusivement sur un traitement automatisé (art. 22) et de retirer votre consentement à tout moment lorsque le traitement repose sur celui-ci (art. 7, par. 3). En France, vous pouvez également définir des directives relatives au sort de vos données après votre décès (art. 85 de la loi Informatique et Libertés). Vous avez enfin le droit d'introduire une réclamation auprès d'une autorité de contrôle : en France, la Commission nationale de l'informatique et des libertés (CNIL, www.cnil.fr) ; dans un autre État de l'UE, l'autorité de protection des données de votre pays ; au Royaume-Uni, l'Information Commissioner's Office (ICO).

### 12.2 Californie (CCPA/CPRA)

Les résidents de Californie ont le droit de savoir quelles informations personnelles sont collectées, utilisées et communiquées, de demander leur suppression, de demander la correction d'informations inexactes, de s'opposer à la « vente » ou au « partage » d'informations personnelles, et de ne subir aucune discrimination pour l'exercice de ces droits. **Nous ne vendons ni ne partageons d'informations personnelles** au sens de la loi californienne, et nous ne les utilisons pas pour de la publicité comportementale intercontextuelle.

### 12.3 Brésil (LGPD)

En vertu de l'article 18 de la LGPD, vous pouvez demander la confirmation que nous traitons vos données ; l'accès à celles-ci ; la correction de données incomplètes, inexactes ou périmées ; l'anonymisation, le blocage ou la suppression de données inutiles ou excessives ; la portabilité ; des informations sur les entités avec lesquelles nous partageons des données ; des informations sur la possibilité de refuser de donner votre consentement et sur les conséquences d'un refus ; et la révocation du consentement. Vous pouvez aussi déposer une réclamation auprès de l'Autorité nationale brésilienne de protection des données (ANPD).

### 12.4 Vietnam

En vertu du décret 13/2023/ND-CP relatif à la protection des données personnelles et de la loi sur la protection des données personnelles, vous disposez notamment des droits d'être informé, de donner ou de retirer votre consentement, d'accéder à vos données, de les rectifier et de les supprimer, d'en restreindre le traitement ou de vous y opposer, de demander la communication de vos données et d'introduire une réclamation. Un traitement fondé sur le consentement exige un consentement clair, volontaire et spécifique, et le consentement pour les données d'enfants de moins de 16 ans requiert celui d'un parent ou d'un tuteur.

### 12.5 Ailleurs

Si le droit local vous accorde d'autres droits, nous les respecterons dans la mesure où ils s'appliquent.

## 13. Comment exercer vos droits

Adressez votre demande via le moyen de contact suivant : {{contact}}. Pour nous aider à vous répondre, indiquez-nous le droit que vous souhaitez exercer et le droit de quel pays s'applique, et donnez-nous suffisamment de détails pour retrouver vos informations. Comme nous détenons très peu de données (principalement de la correspondance), nous pouvons être amenés à vous demander de justifier de votre identité avant de donner suite à une demande, sans jamais exiger plus d'informations que nécessaire.

Nous nous efforçons de répondre dans un délai d'un mois (ou dans le délai fixé par la loi applicable, par exemple 45 jours au titre du CCPA) et vous préviendrons si nous avons besoin de plus de temps. Au titre du RGPD, ce délai peut être prolongé de deux mois compte tenu de la complexité ou du nombre de demandes (art. 12). Nous ne facturons pas de frais, sauf si une demande est manifestement infondée ou excessive. Notez que nous ne pouvons ni consulter ni supprimer les journaux du serveur conservés par l'hébergeur, mais vous pouvez peut-être vous adresser directement à lui. Les résidents de Californie peuvent recourir à un mandataire autorisé pour présenter une demande en leur nom. Si notre réponse ne vous satisfait pas, vous pouvez saisir votre autorité de protection des données, en France la CNIL.

## 14. Enfants

Le Site s'adresse à un public général et ne cible pas les enfants. Nous ne collectons pas sciemment de données personnelles auprès d'enfants de moins de 13 ans (COPPA aux États-Unis), ni en dessous de l'âge du consentement numérique dans votre pays (entre 13 et 16 ans selon l'État membre au titre du RGPD ; 15 ans en France, art. 45 de la loi Informatique et Libertés), ni de moins de 16 ans au Vietnam sans accord parental. Si vous pensez qu'un enfant nous a transmis des données personnelles, contactez-nous et nous les supprimerons.

## 15. Décisions automatisées et profilage

Nous ne procédons à aucune prise de décision automatisée ni à aucun profilage produisant des effets juridiques ou significatifs similaires à votre égard. Le Site ne personnalise pas son contenu en fonction de votre comportement ; la seule adaptation est la suggestion de langue décrite à la section 2.4, qui s'exécute localement dans votre navigateur.

## 16. Contenus créés avec l'IA

Une partie de nos contenus est rédigée avec l'aide de l'IA et vérifiée par l'IA et des tests automatisés, et la narration de nos vidéos est générée par IA. Cela n'implique pas le traitement de données personnelles de visiteurs. Voir notre page [Contenu généré par IA](/fr/contenu-genere-par-ia/) pour en savoir plus.

## 17. Modifications de cette politique

Nous pouvons mettre à jour cette politique de temps à autre, par exemple si nous ajoutons une fonctionnalité qui traite des données personnelles. Nous modifierons la date de « mise à jour » en haut de la page et, pour les changements importants, nous rendrons la modification visible sur le Site avant ou au moment de son entrée en vigueur. Merci de la consulter régulièrement.

## 18. Contact

Pour toute question sur cette politique ou pour exercer vos droits, contactez {{operator}} via : {{contact}}.

Pages associées : [Politique de cookies](/fr/politique-cookies/), [Conditions d'utilisation](/fr/conditions-utilisation/), [Avertissement](/fr/avertissement/), [Mentions légales](/fr/mentions-legales/), [Contact](/fr/contact/).
