---
id: ai-resume-builder
title: Créer un CV avec l'IA : 7 erreurs qui le rendent faux
description: Créer un CV avec l'IA sans mentir : réécris-le pour que recruteurs et logiciels de tri le comprennent, sans compétences ni faits inventés.
date: 2026-12-17
publish_at: 2026-12-17T10:00
order: 107
category: workflows
tags: CV avec IA|recherche d'emploi|rédaction de CV
tagkeys: resume-builder|job-search|cv-writing
flow: Rassembler les faits>Coller l'offre>Réécrire>Vérifier les faits>Mettre en forme et exporter
glance: Temps=environ une soirée|Coût=les offres gratuites suffisent|Risque=compétences et dates inventées
anchors: créer un CV avec l'IA|rédacteur de CV IA|réécrire son CV avec l'IA|outils d'IA pour CV|CV compatible ATS
sources: Responsible AI in Recruitment (gouvernement britannique)|https://www.gov.uk/government/publications/responsible-ai-in-recruitment-guide/responsible-ai-in-recruitment;;ICO : décision automatisée et profilage dans le recrutement|https://ico.org.uk/for-organisations/uk-gdpr-guidance-and-resources/employment/recruitment-and-selection/automated-decision-making-and-profiling-for-recruitment-and-selection;;Santa Clara University Career Center : erreurs de mise en forme fréquentes face aux ATS|https://www.scu.edu/careercenter/toolkit/job-scan-common-ats-resume-formatting-mistakes/;;Documentation Anthropic sur le prompting|https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices
related: prompts, hallucination, ai-interview-practice, prompt-engineering-guide, best-free-ai-tools
level: Débutant
verified: 2026-12-02
value: Un processus d'audit des affirmations pour les CV retouchés par IA (registre de preuves, marqueurs [NUMBER?], prompt de second passage contre les affirmations non étayées) et un tableau pour choisir entre adapter ou garder un CV maître.
format: mistakes
opening: command-or-code
approved: 2026-12-05 owner standing rule 2026-12-04: web articles publish when QA passes; translation reviewed by a separate AI agent (owner decision 2026-12-05 relayed by coordinating session: no native review)
---

```text
Réécris mon CV. Rends-le incroyable.
```

Ce prompt d'une ligne est la première erreur la plus courante, et il explique la plupart des autres. Un modèle sans faits ni règles décrira le candidat qui sonne le mieux, et ce candidat aura peut-être « dirigé une équipe de douze » et « maîtrisé Kubernetes » alors que tu n'as fait ni l'un ni l'autre. Les outils pour **créer un CV avec l'IA** ne sont pas des machines à vérité. Ce sont des éditeurs qui prédisent un texte fluide à partir de ce que tu leur donnes.

Cette page est organisée comme une liste d'erreurs courantes, chacune avec ce qui se passe, pourquoi et comment corriger. Corrige-les dans l'ordre et tu obtiendras un CV qu'un recruteur comme un outil de tri peuvent lire, et que tu peux défendre ligne par ligne en entretien. Le conseil vaut que tu utilises un chatbot gratuit ou un générateur spécialisé.

## Où l'IA aide pour un CV et où elle nuit

La plupart des outils, des chatbots généralistes comme ChatGPT, Claude et Gemini aux sites spécialisés avec modèles et bouton de téléchargement, font le même travail sous le capot. Ils continuent du texte. Cela les rend bons pour resserrer les phrases longues, transformer une liste de tâches en formulations de réalisations, ajuster ton vocabulaire à une offre et repérer les incohérences. Cela les rend aussi risqués, car ils peuvent inventer des chiffres, des intitulés et des outils, lisser les trous de parcours avec de fausses dates et recycler les formules génériques que tous les autres candidats emploient.

Notre guide sur les [hallucinations de l'IA](@guide:hallucination) explique pourquoi un modèle affirme des choses fausses avec assurance. Sur un CV, une hallucination n'est pas une bourde amusante. Elle peut te coûter une embauche, ou ton poste plus tard si elle est découverte.

## Les erreurs dans ce que tu donnes

### Erreur 1 : ne rien donner à l'IA

**Ce qui se passe :** tu colles un vieux CV maigre et demandes une amélioration, alors le modèle comble les vides avec du remplissage plausible.
**Pourquoi :** un modèle de langage doit produire quelque chose, et sans faits le texte le plus probable est générique.
**La correction :** avant d'ouvrir le moindre outil, rédige un document simple appelé « faits sources ». Il contient, pour chaque poste, l'employeur, ton intitulé, les mois de début et de fin et ce dont tu étais responsable. Ajoute les résultats que tu peux prouver, les outils répartis en « tous les jours », « parfois » et « un peu seulement », et les formations avec leurs dates. Marque d'un point d'interrogation tout ce dont tu n'es pas sûr. Si tu ignores un chiffre, laisse-le de côté ou va le chercher dans un ancien rapport ou tableau de bord. Une phrase crédible sans chiffre vaut mieux qu'une invention d'apparence précise.

### Erreur 2 : sauter l'offre d'emploi

**Ce qui se passe :** la réécriture est soignée mais n'emploie rien du vocabulaire de l'employeur, si bien qu'un recruteur fatigué ou une recherche par mots-clés ne trouve aucune correspondance.
**Pourquoi :** si l'offre dit « gestion des parties prenantes » et ton CV « travailler avec les gens », tu décris peut-être la même compétence avec d'autres mots.
**La correction :** colle l'offre dans une nouvelle conversation et demande seulement une liste, sans réécriture pour l'instant :

```text
Voici une offre d'emploi. Liste (1) les exigences indispensables,
(2) les atouts souhaités, (3) les mots-clés et expressions exacts utilisés.
Ne réécris rien pour l'instant.
```

C'est ensuite à toi de décider quels points sont vrais pour toi. Employer les mots de l'employeur pour des choses que tu as réellement faites, c'est de la traduction. Les employer pour des choses que tu n'as pas faites, c'est de l'invention.

### Erreur 3 : réécrire tout le CV d'un coup

**Ce qui se passe :** des détails d'un poste glissent dans un autre, et tu ne sais plus d'où vient chaque ligne.
**Pourquoi :** un long prompt avec plusieurs postes laisse au modèle plus de marge pour mélanger et lisser.
**La correction :** réécris un poste à la fois. Donne au modèle les faits sources de ce poste, la liste des mots-clés et des règles strictes : « Tu es un éditeur. Tu n'ajoutes aucun fait. Utilise uniquement les informations que j'ai fournies. S'il manque un chiffre, écris [NUMBER?] au lieu de deviner. Commence chaque puce par un verbe fort, 20 mots maximum. Donne 4 à 6 puces et liste tout ce dont tu n'étais pas sûr. » Notre [guide pour écrire des prompts](@guide:prompts) explique pourquoi des règles valent mieux que des demandes vagues, et le guide d'ingénierie des prompts va plus loin. Le marqueur est la partie la plus utile : chaque [NUMBER?] signale un endroit où le modèle voulait inventer, et tu peux alors fournir un vrai chiffre ou supprimer l'affirmation.

## Les erreurs dans ce que tu reçois

### Erreur 4 : faire confiance au brouillon sans vérifier les faits

**Ce qui se passe :** des surclassements discrets passent. C'est l'étape que les gens sautent, et c'est elle qui te protège.
**Pourquoi :** les verbes montent d'un cran parce que les verbes plus forts sonnent mieux.
**La correction :** place le brouillon à côté de tes faits sources et marque chaque puce en vert, jaune ou rouge. Vert correspond exactement à tes faits : garde-la. Jaune est plus fort ou plus flou que la vérité : adoucis le verbe ou ajoute le détail réel. Rouge ne figure pas dans tes faits : supprime-la. Vérifie aussi les dates, les intitulés, la taille des équipes et les noms d'outils. Notre [checklist de vérification des faits](@res:hallucination) en est une version imprimable. Un jaune typique ressemble à ceci :

```diff
- Dirigé une équipe de douze personnes pour livrer la migration
+ Aidé l'équipe de douze personnes à livrer la migration (ma part : contrôle des données)
- Maîtrisé Kubernetes
+ Utilisé Kubernetes pour des déploiements, quelques fois par mois
```

Les petits mensonges habituels : « aidé à » devient « dirigé », « utilisé » devient « maîtrisé » et « participé » devient « géré ».

### Erreur 5 : ignorer la façon dont le logiciel lit le fichier

**Ce qui se passe :** une belle mise en page perd du contenu quand un logiciel de suivi des candidatures, ou ATS, l'analyse.
**Pourquoi :** les systèmes diffèrent d'une entreprise à l'autre, et personne de l'extérieur ne peut promettre comment l'un d'eux te note ; prends donc les conseils comme un moyen d'éviter la casse, pas comme une formule magique.
**La correction :** pars des conseils des services d'orientation professionnelle. Le [centre carrière de la Santa Clara University](https://www.scu.edu/careercenter/toolkit/job-scan-common-ats-resume-formatting-mistakes/) avertit que les en-têtes, pieds de page et tableaux peuvent ne pas être analysés correctement et demande des formats de date cohérents. D'autres suggestions courantes, que cette page ne couvre pas forcément, sont une mise en page simple à une colonne avec des titres clairs, rien d'essentiel dans des zones de texte ou des images, et un fichier textuel issu d'un traitement de texte. Un test rapide consiste à enregistrer le CV en texte brut et à le relire. Si l'ordre est brouillé ou si du contenu disparaît, un analyseur risque de peiner aussi. Ignore les astuces consistant à cacher du texte blanc bourré de mots-clés : elles ne sont pas fiables et incitent un lecteur humain à se méfier de toi.

### Erreur 6 : perdre ta propre voix

**Ce qui se passe :** le résumé ressemble à une plaquette, avec des formules comme « professionnel orienté résultats » que les recruteurs voient sur de nombreux CV.
**Pourquoi :** le modèle va vers la formulation la plus courante.
**La correction :** lis le résumé à voix haute. S'il sonne comme une publicité, réécris-le simplement : ce que tu fais et pour qui. Demande trois propositions et combine les passages que tu préfères, ou colle deux paragraphes écrits naturellement par toi et demande au modèle d'adopter ce ton. Tu restes l'auteur ; l'outil est l'éditeur.

### Erreur 7 : tout envoyer sans penser à la vie privée ni à l'équité

**Ce qui se passe :** ton adresse, ton téléphone et ton parcours partent vers un site dont tu n'as jamais lu la politique de données.
**Pourquoi :** les générateurs spécialisés se lancent facilement et la page de confidentialité se saute facilement.
**La correction :** lis la politique, retire les détails inutiles au stade du brouillon et consulte notre guide pour [utiliser l'IA en sécurité](@guide:safety). Côté équité, les employeurs utilisent de plus en plus d'outils automatisés pour trier les candidatures. L'Information Commissioner's Office (ICO) britannique publie des [recommandations sur la décision automatisée dans le recrutement](https://ico.org.uk/for-organisations/uk-gdpr-guidance-and-resources/employment/recruitment-and-selection/automated-decision-making-and-profiling-for-recruitment-and-selection) (la page indique qu'elle est en cours de révision après un changement de loi en 2025, vérifie donc son statut), et le gouvernement britannique a publié [Responsible AI in Recruitment](https://www.gov.uk/government/publications/responsible-ai-in-recruitment-guide/responsible-ai-in-recruitment), qui traite des risques de biais. Les règles varient selon les pays : renseigne-toi sur celles de l'endroit où tu vis si tu penses qu'une décision automatisée a affecté ta candidature.

## Aller plus loin : une piste d'audit pour chaque affirmation

Le passage vert-jaune-rouge suffit pour une soirée. Si tu postules à beaucoup d'offres, il te faut plus solide, car chaque version adaptée est une nouvelle occasion pour qu'un petit mensonge s'installe.

**Tiens un registre de preuves.** Un fichier, une ligne par affirmation : le texte de la puce, la source réelle (un ancien rapport, une évaluation annuelle, un dépôt de code, un collègue capable de confirmer) et une note de confiance. Une puce sans ligne de source ne sort pas de chez toi. Quand un recruteur demande « comment avez-vous mesuré cela ? », le registre est ta réponse.

**Lance un prompt d'audit en second passage.** Après la réécriture, ouvre une nouvelle conversation et colle seulement les faits et les puces finales :

```text
Tu es un vérificateur de faits strict, pas un éditeur.
FAITS : <colle les faits sources>
PUCES DU BROUILLON : <colle les puces finales>
Pour chaque puce, réponds SUPPORTED, STRETCHED ou UNSUPPORTED, et cite le fait sur lequel elle s'appuie.
Ne réécris rien. Si aucun fait ne l'étaie, réponds UNSUPPORTED.
```

Considère cela comme un test rapide, pas comme une preuve. Un modèle qui en contrôle un autre peut manquer des surclassements subtils : ta propre relecture reste le dernier filtre.

**CV maître ou CV adapté ?**

| Situation | Meilleur choix | Pourquoi |
| --- | --- | --- |
| Tu vises un seul type de poste | Un CV maître, retouches légères | Moins de versions, moins d'erreurs à suivre |
| Des postes qui valorisent des compétences différentes | Résumé et compétences adaptés, mêmes faits | La formulation change, pas les faits |
| Des centaines de candidatures | CV maître plus une courte lettre adaptée | Les réécritures complètes ne tiennent pas à grande échelle et invitent aux erreurs |

Autres modes d'échec : le bourrage de mots-clés qui rend les puces illisibles, les dates « lissées » pour cacher un trou, les listes d'outils qui mélangent usage quotidien et unique tutoriel, et toutes les puces commençant par le même verbe parce que le prompt le demandait. Une affirmation gonflée est aussi facile à mettre à l'épreuve en entretien ou lors d'un test technique.

**Quand ce conseil ne s'applique PAS.** Les CV académiques, les candidatures médicales, juridiques ou dans la fonction publique, et tout pays ou secteur aux formats fixes et diplômes vérifiés suivent leurs propres règles, et certains exigent des formulaires précis. La cooptation et le réseau personnel changent aussi la donne, car une personne lit d'abord ton CV. Dans ces cas, n'utilise l'IA que pour la relecture et suis le modèle officiel.

## Essaie avec un prompt réutilisable

Tu n'as pas à inventer ces prompts de zéro. Prends notre aide-mémoire gratuit de modèles de prompts, qui contient un prompt de type éditeur avec une règle « n'ajoute aucun fait » à adapter. Télécharge l'[aide-mémoire de modèles de prompts](@res:prompts), colle tes faits sources et traite un poste à la fois. Si tu compares des outils pour l'exécuter, notre liste des meilleurs outils d'IA gratuits est un bon point de départ, et si tu veux plus tard automatiser des tâches répétitives de ta recherche d'emploi, le [tutoriel n8n pour débutants](@guide:n8n-tutorial-beginners) montre comment on construit un workflow simple.

## À retenir

- Pour créer un CV, l'IA fonctionne mieux comme correctrice des faits que tu fournis que comme autrice de nouveaux faits.
- Commence par un document de « faits sources » et interdis au modèle d'utiliser quoi que ce soit d'autre.
- Utilise des marqueurs comme [NUMBER?] pour que chaque supposition soit visible et vérifiable.
- Marque chaque ligne en vert, jaune ou rouge et supprime tout ce que tu ne peux pas étayer.
- Garde une mise en forme simple et les mots de l'employeur pour les compétences que tu as vraiment ; aucun outil ne peut garantir comment un système de tri donné traitera ton CV.

## Questions fréquentes

### Est-ce acceptable de créer un CV avec l'IA ?

Oui, tant que le document final est exact et que tu peux expliquer chaque ligne en entretien. Utiliser l'IA pour améliorer la formulation revient à demander à un ami de relire. L'utiliser pour inventer de l'expérience est malhonnête, et c'est la partie qui peut se retourner contre toi.

### Un ATS va-t-il rejeter mon CV rédigé avec l'IA ?

Aucune preuve fiable ne montre que les systèmes rejettent automatiquement un texte parce qu'une IA a aidé à l'écrire, et les systèmes varient selon l'employeur. Les problèmes viennent généralement d'une mise en forme confuse ou de l'absence du vocabulaire pertinent. Garde une présentation simple et un contenu vrai et précis.

### Quelle IA est la meilleure pour rédiger un CV ?

Plusieurs assistants généralistes, comme ChatGPT, Claude et Gemini, peuvent faire le travail, et les générateurs spécialisés ajoutent modèles et export. Fonctions et limites gratuites changent souvent : essaie la version gratuite d'un ou deux outils et compare leur respect de ta règle « n'ajoute aucun fait ».

### Faut-il mettre les mots-clés de l'offre dans son CV ?

Oui, quand ils décrivent des choses que tu as réellement faites. Reprends le vocabulaire de l'offre dans tes puces et ta rubrique compétences. Ne colle pas l'offre entière et ne cache pas de mots-clés en texte blanc, car c'est facile à repérer et cela paraît malhonnête.

### Est-il sûr d'envoyer son CV à un outil d'IA ?

Cela dépend de l'outil. Un CV contient des données personnelles : lis d'abord les réglages de confidentialité et de données du fournisseur, retire ce qui n'a pas besoin d'être partagé et envisage d'omettre ton adresse complète et ton téléphone au stade du brouillon. Tu pourras les remettre dans le document final.
