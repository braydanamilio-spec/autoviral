---
id: text-to-speech
title: Synthèse vocale gratuite : tes options et la licence à vérifier
seo_title: Synthèse vocale gratuite : options et licences
description: Synthèse vocale gratuite avec ton appareil, un moteur open source ou en ligne, et ce qu'il faut vérifier dans la licence avant de publier l'audio.
order: 236
category: workflows
tags: synthèse vocale|voix IA|licences
tagkeys: text-to-speech|ai-voice|licensing
flow: Définir l'usage>Choisir une voie>Lire les conditions>Tester un paragraphe>Garder une trace
glance: Écoute seule=la voix de l'appareil|Publication=lire d'abord la licence|Gratuit ne veut pas dire=libre de réutiliser
anchors: synthèse vocale gratuite|licence de synthèse vocale|voix IA gratuite pour vidéos|convertir un texte en audio
sources: Apple : contrat de licence de macOS Tahoe|https://www.apple.com/legal/sla/docs/macOSTahoe.pdf;;ElevenLabs : puis-je publier le contenu que je génère|https://elevenlabs.io/docs/help-center/legal/can-i-publish-the-content-i-generate-on-the-platform;;Google : conditions supplémentaires de l'API Gemini|https://aistudio.google.com/docs/terms;;Piper : moteur vocal open source|https://github.com/OHF-Voice/piper1-gpl;;Piper : voix et fiches de modèle|https://github.com/OHF-Voice/piper1-gpl/blob/main/docs/VOICES.md;;Piper : guide en ligne de commande|https://github.com/OHF-Voice/piper1-gpl/blob/main/docs/CLI.md;;MDN : SpeechSynthesis|https://developer.mozilla.org/en-US/docs/Web/API/SpeechSynthesis
related: transcribe-audio, audio-loudness, sharpen-photo, ai-for-youtube-creators, voice-clone-scams
level: Débutant
value: Distingue écoute et publication, compare quatre voies gratuites selon que tu obtiens un fichier ou non, et cite ce que les conditions officielles disent de la réutilisation de la voix.
format: decision-tree
opening: question
date: 2027-03-08
publish_at: 2027-03-08T10:00
verified: 2026-12-05
approved: 2026-12-05 owner standing rule 2026-12-04: web articles publish when QA passes; translation reviewed by a separate AI agent (owner decision 2026-12-05 relayed by coordinating session: no native review)
---

Quelle option de **synthèse vocale gratuite** choisir ? Cela dépend d'une question : quelqu'un d'autre que toi entendra-t-il le résultat ? Si tu veux seulement qu'on te lise un texte à voix haute, la voix déjà présente sur ton téléphone ou ton ordinateur suffit généralement. Si tu veux un fichier audio pour une vidéo, un cours, une boutique ou un podcast, choisis l'outil d'abord selon sa licence, ensuite selon son rendu.

« Gratuit à utiliser » et « gratuit à publier » sont deux promesses différentes. Un bouton qui lit à voix haute sans frais peut tout de même limiter ce que tu fais d'un enregistrement. Ce guide déroule le choix, puis montre quoi vérifier. Il rapporte ce que disaient les pages officielles à la date ci-dessus. Ce n'est pas un conseil juridique.

## Commence ici : à quoi sert l'audio ?

Réponds dans l'ordre et arrête-toi à la première réponse qui correspond.

1. **Je veux juste entendre mon propre texte**, pour le relire, étudier ou pour l'accessibilité. Utilise la lecture à voix haute de ton appareil ou les voix du navigateur. Pas besoin de fichier.
2. **Il me faut un fichier pour un projet privé.** Un moteur qui tourne sur ton ordinateur, ou une offre gratuite en ligne, peut convenir. Vérifie quand même les conditions, car les offres changent.
3. **Je vais le publier, sans argent en jeu.** Vérifie si le partage est autorisé et si tu dois créditer le fournisseur.
4. **Je vais le publier pour une entreprise ou un contenu monétisé.** Il te faut des conditions qui autorisent clairement l'usage commercial. Si tu ne trouves pas cette phrase, ne le présume pas.
5. **Je veux que cela sonne comme une personne réelle précise.** Stop. Il faut son autorisation, et les voix imitées servent aussi à la fraude. Vois [comment fonctionnent les arnaques à la voix IA](@guide:voice-clone-scams).

## Quatre voies gratuites comparées

| Voie | Obtiens-tu un fichier ? | Le texte quitte-t-il ton appareil ? | Licence à lire |
| --- | --- | --- | --- |
| Voix du système d'exploitation | Selon le système | Selon le système et la voix | Le contrat de licence du système |
| Fonction vocale du navigateur | Pas via l'API web | Selon la voix | Conditions du navigateur et du système |
| Piper sur ton ordinateur | Oui, un fichier WAV | Non, une fois installé et téléchargé | Licence du moteur et fiche de chaque voix |
| Offre gratuite d'un service en ligne | En général | Oui | Conditions du service et règles de l'offre |

### Voix du système d'exploitation

C'est le moyen le plus rapide d'écouter. C'est la réutilisation qui piège. La licence macOS Tahoe d'Apple en est un exemple clair. Sa section sur les voix autorise les voix du système pour ton propre contenu, au titre d'un « personal, non-commercial use » (usage personnel et non commercial). Elle précise qu'aucun autre usage n'est permis et cite l'enregistrement, la publication et la redistribution dans des contextes à but lucratif ou non, de partage public ou commerciaux.

Un enregistrement d'écran où une voix du Mac lit la description de ton produit n'est donc pas à publier sur cette base. Les autres systèmes ont leurs propres contrats. Lis celui de ton appareil au lieu d'y appliquer la règle d'Apple.

### Voix du navigateur

Les pages web peuvent demander au navigateur de parler via l'interface SpeechSynthesis. La [référence MDN](https://developer.mozilla.org/en-US/docs/Web/API/SpeechSynthesis) documente la lecture, la pause, la reprise, l'annulation et la liste des voix. Elle ne documente aucune méthode renvoyant un fichier audio. La liste des voix varie aussi d'un appareil à l'autre : la même page peut sonner différemment pour deux visiteurs.

### Piper, en local

[Piper](https://github.com/OHF-Voice/piper1-gpl) se présente comme un moteur de synthèse vocale neuronal, rapide et local, et son dépôt affiche une licence GPL-3.0. Sa liste de voix couvre de nombreuses langues, dont le vietnamien. La ligne importante figure sur la [page des voix](https://github.com/OHF-Voice/piper1-gpl/blob/main/docs/VOICES.md) : chaque voix a un fichier MODEL_CARD avec les informations de licence, et certaines voix peuvent avoir des licences restrictives. Que le moteur soit open source ne règle pas ce qu'autorise une voix donnée.

Si tu es à l'aise avec un terminal, la commande d'installation est `pip install piper-tts`. Le [guide en ligne de commande](https://github.com/OHF-Voice/piper1-gpl/blob/main/docs/CLI.md) montre ces deux étapes, qui peuvent évoluer :

```sh
python3 -m piper_tts.download_voices en_US-lessac-medium
python3 -m piper_tts -m en_US-lessac-medium -f test.wav -- 'This is a test.'
```

La voix citée ici n'est que l'exemple de la documentation. Lis sa fiche de modèle avant d'utiliser le résultat en public. Un [environnement virtuel Python](@guide:python-venv) garde l'installation séparée des autres projets.

### Services en ligne

Ils sonnent souvent plus naturel, et leurs conditions méritent la lecture la plus attentive. Deux exemples montrent à quel point les réponses peuvent différer.

ElevenLabs indique dans son [article d'aide](https://elevenlabs.io/docs/help-center/legal/can-i-publish-the-content-i-generate-on-the-platform) que l'offre gratuite ne permet pas l'usage commercial. Si tu publies du contenu de l'offre gratuite, tu dois créditer l'entreprise en mettant « elevenlabs.io » ou « 11.ai » dans le titre. L'article dit aussi qu'un contenu créé hors d'un abonnement payant ne peut pas être utilisé commercialement, même si tu t'abonnes plus tard. Les offres payantes incluent une licence commerciale, mais pas pour les contenus produits avec des services bêta, et d'autres conditions continuent de s'appliquer.

Les [conditions de l'API Gemini](https://aistudio.google.com/docs/terms) de Google indiquent que Google ne revendiquera pas la propriété du contenu généré. Pour les services non payants, elles précisent aussi que Google utilise le contenu envoyé et les réponses pour fournir et améliorer ses produits, et demandent de ne pas soumettre d'informations sensibles, confidentielles ou personnelles. Ne pas revendiquer la propriété ne revient pas à promettre que ton usage est licite.

## Ce que fait notre outil, et ce qu'il ne fait pas

Nous n'avons pas de convertisseur de synthèse vocale autonome. Ce qui s'en rapproche est le [Studio script vers vidéo](/fr/apps/script-to-video-studio/), un créateur de vidéos avec des fonctions vocales :

- Tu peux prévisualiser un script avec une voix intégrée à ton navigateur. Cette voix d'aperçu n'est **pas** enregistrée dans la vidéo ni sauvegardée comme fichier.
- Avec ta propre clé d'API Gemini ou ElevenLabs, il peut générer une voix IA, l'enregistrer dans la vidéo et te laisser la télécharger en fichier WAV.
- Le texte du script part alors de ton navigateur vers ce fournisseur, selon ses conditions et ton offre.
- Tu peux aussi importer un enregistrement de ta propre voix.

L'outil ne te donne aucun droit supplémentaire sur la voix. Les conditions du fournisseur continuent d'en décider. Traite la clé d'API comme un mot de passe, comme expliqué dans [stocker ses clés d'API en sécurité](@guide:api-key-safety).

## La vérification de licence en cinq questions

Avant de publier, trouve une réponse écrite à chacune sur les pages du fournisseur.

- **Usage commercial :** est-il autorisé avec l'offre que tu utilises réellement ?
- **Attribution :** dois-tu créditer le fournisseur, et où exactement ?
- **Moment :** passer à une offre payante couvre-t-il l'audio créé auparavant ?
- **Origine de la voix :** voix du catalogue, de la communauté ou clonée, avec ses propres conditions ?
- **Ton texte :** as-tu le droit de le faire lire ? Une licence vocale ne te donne aucun droit sur l'article ou le livre d'autrui.

Garde ensuite une petite trace. Copie ce bloc dans un fichier texte à côté de l'audio :

```text
Fichier audio :
Outil et offre :
Nom de la voix :
Page des conditions (URL) :
Date de ma lecture :
Usage commercial autorisé ? (citer la phrase)
Crédit obligatoire ? (formulation exacte)
Auteur du texte :
```

Si les conditions changent plus tard, tu sauras au moins sur quoi tu t'es appuyé et quand. Si un point reste flou et que de l'argent est en jeu, interroge le fournisseur par écrit ou consulte un professionnel qualifié. Pour la façon dont ce site traite les signalements de droits d'auteur, vois [droits d'auteur et retrait](@page:dmca).

## Faire sonner la voix juste

Teste un paragraphe difficile avant de tout convertir. Mets-y un nom, un nombre, une date, une abréviation et un mot étranger. Ce sont les endroits à écouter de près.

Quand quelque chose est mal lu, modifie le texte d'entrée au lieu de te battre avec les réglages. Écris « par exemple » à la place d'une abréviation. Écris un symbole en toutes lettres. Coupe en deux une phrase longue. Ajoute un point là où tu veux une pause. Garde le script original à part, pour que tes astuces d'orthographe ne finissent pas dans les sous-titres ou sur la page.

Écoute tout le fichier une fois du début à la fin. Une ligne sautée ou une marque mal prononcée échappe facilement quand on ne vérifie que le début. Si le niveau est nettement plus faible ou plus fort que celui de tes autres extraits, suis le [guide de normalisation du volume](@guide:audio-loudness).

## Prévenir les auditeurs quand c'est important

Une voix de synthèse peut être prise pour une voix humaine. Si les auditeurs risquent d'être induits en erreur, indique que la narration est générée par ordinateur. Les plateformes peuvent avoir leurs propres règles de divulgation : lis celles en vigueur là où tu publies. Les créateurs trouveront des habitudes voisines dans [IA pour créateurs YouTube](@guide:ai-for-youtube-creators). Le chemin inverse, de l'audio vers les mots, est traité dans [transcrire un enregistrement gratuitement](@guide:transcribe-audio).

## Pour aller plus loin

**Trois couches peuvent avoir leurs conditions.** Le logiciel qui exécute le modèle, le modèle vocal lui-même et le service qui l'héberge sont des choses distinctes. Avec Piper, cela se voit directement : une licence sur le dépôt et des informations séparées pour chaque voix.

**Local ne veut pas dire sans restriction.** Exécuter sur ta propre machine garde le texte privé, ce qui compte pour des contrats ou des lettres personnelles. Cela ne change pas la licence attachée à une voix. Pour des habitudes plus larges, vois la [checklist de confidentialité IA](@guide:ai-privacy-checklist).

**Enregistrer la sortie des haut-parleurs ne change rien.** Si les conditions limitent l'usage d'une voix, la capturer avec un enregistreur d'écran ne supprime pas la limite.

**Archiver les preuves.** Sauvegarde une copie de la page des conditions telle que tu l'as lue. Un lien seul ne montre que la version actuelle.

## Questions fréquentes

### Puis-je utiliser une synthèse vocale gratuite sur une vidéo monétisée ?

Seulement si les conditions de cette voix et de cette offre autorisent l'usage commercial. ElevenLabs dit que son offre gratuite ne le permet pas. La licence macOS d'Apple limite les voix du système à un usage personnel et non commercial. Vérifie ton outil précis.

### Comment transformer un texte en fichier audio gratuitement ?

Piper écrit des fichiers WAV sur ton propre ordinateur. Certains services en ligne permettent de télécharger l'audio avec une offre gratuite. L'interface vocale du navigateur, telle que la documente MDN, lit le texte à voix haute mais ne restitue pas de fichier.

### Créditer autorise-t-il l'usage commercial ?

Pas à lui seul. L'attribution et l'autorisation commerciale sont des conditions distinctes. Selon l'article d'ElevenLabs, le contenu de l'offre gratuite exige un crédit et ne peut quand même pas être utilisé commercialement.

### Mon texte reste-t-il privé ?

Cela dépend de la voie. Un moteur local peut fonctionner sans envoyer le texte ailleurs. Un service en ligne reçoit ce que tu colles : laisse de côté tout ce qui est sensible.
