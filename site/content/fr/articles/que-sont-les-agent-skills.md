---
id: agent-skills
title: C'est quoi les Agent Skills ? Écrire son premier SKILL.md
seo_title: Agent Skills : écrire son premier SKILL.md
description: Les skills sont des dossiers d'instructions qu'un agent charge au besoin. Format SKILL.md, réparation d'un brouillon, vérification en Python et tests.
order: 243
category: agents-tools
tags: compétences d'agent|fichier SKILL.md|agents IA
tagkeys: agent-skills|skill-md|ai-agents
flow: Repérer une tâche répétée>Écrire la description>Écrire les étapes>Vérifier le fichier>Tester le déclenchement
glance: Une skill c'est=un dossier avec SKILL.md|Obligatoire=nom et description|Chargement=par étapes, seulement au besoin
anchors: c'est quoi les agent skills|comment écrire un SKILL.md|tutoriel agent skills|skills Claude
sources: Agent Skills specification|https://agentskills.io/specification;;Agent Skills overview (open format)|https://agentskills.io/home;;Claude: Agent Skills overview|https://platform.claude.com/docs/en/agents-and-tools/agent-skills/overview;;Claude: skill authoring best practices|https://platform.claude.com/docs/en/agents-and-tools/agent-skills/best-practices;;Claude Code: skills|https://code.claude.com/docs/en/skills
related: claude-md-project-setup, claude-code, mcp, prompt-injection
level: Intermédiaire
value: La réparation ligne à ligne d'un SKILL.md faible, un vérificateur exécutable des règles du frontmatter et un tableau de tests des cas qui doivent ou non déclencher la skill.
format: teardown
opening: definition-contrast
date: 2027-03-11
publish_at: 2027-03-11T10:00
verified: 2026-12-05
code_test: run
approved: 2026-12-05 owner standing rule 2026-12-04: web articles publish when QA passes; translation reviewed by a separate AI agent (owner decision 2026-12-05 relayed by coordinating session: no native review)
---

Un prompt dit au modèle quoi faire **cette fois-ci**. Une skill d'agent est une procédure enregistrée que l'agent peut reprendre **chaque fois qu'une tâche correspondante se présente**. Concrètement, une skill est un dossier contenant un fichier nommé `SKILL.md` : un nom et une description courts en tête, puis des instructions en Markdown, plus des scripts et des fichiers de référence facultatifs. L'agent voit d'abord le nom et la description, et n'ouvre le reste que lorsque la tâche l'exige.

Le format a été développé par Anthropic et publié comme [standard ouvert](https://agentskills.io/home), pris en charge par plusieurs produits d'agents. La prise en charge de chaque fonction varie : consulte la documentation de ton outil.

## Ce que contient une skill

La [spécification](https://agentskills.io/specification) n'exige que `SKILL.md`. Les autres dossiers sont des conventions :

```text
weekly-report/
├── SKILL.md        required: metadata and instructions
├── scripts/        optional: code the agent can run
├── references/     optional: documents read on demand
└── assets/         optional: templates and other files
```

Dans l'arborescence ci-dessus, `SKILL.md` est obligatoire (métadonnées et instructions) ; `scripts/` est du code que l'agent peut exécuter, `references/` des documents lus à la demande et `assets/` des modèles et autres fichiers, tous facultatifs.

Le chargement se fait par étapes, ce que la documentation appelle la divulgation progressive :

| Étape | Ce qui est chargé | Quand |
| --- | --- | --- |
| Découverte | `name` et `description` | Au démarrage, pour chaque skill |
| Activation | Le corps de `SKILL.md` | Quand la tâche correspond |
| Exécution | Les fichiers et scripts référencés | Seulement au besoin |

La [fenêtre de contexte](@guide:context) reste ainsi libre tant qu'une skill n'est pas pertinente. La spécification recommande de garder le fichier principal sous 500 lignes et de déplacer le détail dans des fichiers séparés.

## Skill, fichier de projet, serveur MCP ou prompt ?

| Tu as besoin de | Choisis |
| --- | --- |
| Une demande ponctuelle | Un [prompt bien écrit](@guide:prompts) ordinaire |
| Des faits et des règles valables à chaque session | Un fichier de projet comme [CLAUDE.md](@guide:claude-md-project-setup) |
| Une procédure en plusieurs étapes utilisée de temps en temps | Une skill |
| L'accès à un système ou à des données externes | Un outil ou un [serveur MCP](@guide:mcp) |
| Quelque chose qui doit arriver à chaque fois sans exception | Du code ou un hook, pas une formulation |

La [documentation de Claude Code](https://code.claude.com/docs/en/skills) concrétise la deuxième ligne : crée une skill quand tu recolles sans cesse la même procédure dans le chat, ou quand une section de CLAUDE.md est passée d'un fait à une procédure. Une skill et un serveur MCP peuvent travailler ensemble : le serveur fournit l'action, la skill explique comment ton équipe l'utilise.

## Dissection d'un brouillon faible

Ceci est un exemple écrit pour l'article, pas le fichier d'un projet réel.

```markdown
---
name: Weekly_Report
description: Helps with reports.
---
# Weekly report
Follow references/format.md.
```

**`name: Weekly_Report`** enfreint le format. Un nom compte au plus 64 caractères, utilise des lettres minuscules, des chiffres et des traits d'union, ne commence ni ne finit par un trait d'union, n'en a pas deux de suite et doit correspondre au nom du dossier. La plateforme de Claude [réserve aussi les mots](https://platform.claude.com/docs/en/agents-and-tools/agent-skills/overview) « claude » et « anthropic ».

**`description: Helps with reports.`** est valide mais inutile. C'est cette ligne que l'agent compare à ta demande. Elle doit dire ce que fait la skill **et quand l'utiliser**, avec des mots que les gens taperaient vraiment. Elle peut aller jusqu'à 1024 caractères. Le [guide de rédaction](https://platform.claude.com/docs/en/agents-and-tools/agent-skills/best-practices) d'Anthropic demande de l'écrire à la troisième personne.

**Le corps** ne fait que renvoyer ailleurs, et le fichier référencé n'existe pas dans l'exemple. Qui lit le fichier n'apprend ni étapes, ni limites, ni forme de sortie.

## La version réparée

```markdown
---
name: weekly-report
description: Turns raw task notes into a short weekly status report. Use when the user asks for a weekly report, status update or summary of finished work.
---
# Weekly report

## Steps
1. Read the notes the user gives. Ask for them if there are none.
2. Group items into Done, Blocked and Next.
3. For each blocked item, name what is needed and from whom.

## Rules
- Never invent progress, dates or numbers. Ask when a status is unclear.
- Keep it under 200 words.
- Show the draft. Do not send it anywhere.

## Output
Three headings (Done, Blocked, Next), each a bullet list.
```

La skill est en anglais : elle transforme des notes de tâches brutes en un court rapport d'avancement hebdomadaire. Ce qui a changé, et pourquoi :

- La description nomme désormais la tâche et les formules qui doivent la déclencher.
- Les étapes sont ordonnées et disent quoi faire quand il manque des informations.
- Les règles fixent des limites, dont celle de ne rien envoyer.
- La sortie a une forme que tu peux vérifier.

Le guide de rédaction demande aussi de supposer que le modèle est déjà compétent. N'explique pas ce qu'est un rapport. Écris ce qu'il ne pouvait pas savoir : tes titres, tes limites, tes exceptions.

## Vérifier le fichier avec Python

Enregistre ceci sous `check_skill.py` et lance `python3 check_skill.py`. Il n'utilise que la bibliothèque standard. Il lit des champs `clé: valeur` sur une seule ligne : c'est donc un lint rapide, pas un analyseur YAML. Il est aussi plus strict que la spécification sur les lettres, n'acceptant que de a à z.

```python
import re

SAMPLE = """---
name: Weekly_Report
description: Helps with reports.
---
# Weekly report
Follow references/format.md.
"""

FIXED = """---
name: weekly-report
description: Turns raw task notes into a short weekly status report. Use when the user asks for a weekly report, status update or summary of finished work.
---
# Weekly report
1. Group the notes into Done, Blocked and Next.
2. Never invent progress. Ask when a status is unclear.
"""


def check(text, folder):
    m = re.match(r"---\n(.*?)\n---\n(.*)\Z", text, re.S)
    if not m:
        return ["frontmatter must start on line 1 and be closed by ---"]
    meta = dict(line.split(":", 1) for line in m[1].splitlines() if ":" in line)
    name = meta.get("name", "").strip()
    desc = meta.get("description", "").strip()
    problems = []
    if not (len(name) <= 64 and re.fullmatch(r"[a-z0-9]+(-[a-z0-9]+)*", name)):
        problems.append("name: 1-64 of a-z, 0-9, single hyphens inside")
    if name != folder:
        problems.append("name must match the folder name")
    if not 1 <= len(desc) <= 1024:
        problems.append("description: 1-1024 characters")
    if "use when" not in desc.lower():
        problems.append("hint: say when to use it ('Use when ...')")
    if len(m[2].splitlines()) >= 500:
        problems.append("hint: keep SKILL.md under 500 lines")
    return problems


for label, text in (("draft", SAMPLE), ("fixed", FIXED)):
    print(label, check(text, "weekly-report") or "OK")

assert len(check(SAMPLE, "weekly-report")) == 3
assert check(FIXED, "weekly-report") == []
assert check("name: x", "x")
```

Il affiche :

```text
draft ['name: 1-64 of a-z, 0-9, single hyphens inside', 'name must match the folder name', "hint: say when to use it ('Use when ...')"]
fixed OK
```

Le test « Use when » est une habitude de notre part, pas une règle du format. Pour un contrôle de format plus complet, la spécification renvoie à sa bibliothèque de référence `skills-ref`.

## Où la placer

Dans Claude Code, les emplacements documentés sont `~/.claude/skills/<skill-name>/SKILL.md` pour tes propres projets et `.claude/skills/<skill-name>/SKILL.md` à l'intérieur d'un dépôt, que tu peux committer pour la partager. Tu peux laisser l'agent choisir la skill ou taper `/skill-name`. Les emplacements peuvent changer et les autres produits diffèrent. La présentation d'Anthropic note aussi que les skills personnalisées ne se synchronisent pas entre claude.ai, l'API et Claude Code. Si l'outil est nouveau pour toi, commence par le [guide Claude Code pour débutants](@guide:claude-code).

## Tester qu'elle se déclenche

Ouvre une session neuve pour que ta discussion précédente n'aide pas, puis essaie :

| Tu tapes | La skill doit-elle se charger ? |
| --- | --- |
| « Write my weekly report from these notes » | Oui |
| « Summarize what I finished this week » | Oui |
| « Summarize this research paper » | Non |
| « What is a status code? » | Non |

Si elle ne se charge pas, ajoute à la description les mots que tu as réellement employés et vérifie que le fichier est dans un emplacement chargé, avec le frontmatter à la ligne 1. Si elle se charge trop souvent, resserre la description. Dans Claude Code, une skill avec des effets de bord peut définir `disable-model-invocation: true` pour que toi seul puisses la lancer.

Le déclenchement n'est que la moitié du test. Compare la sortie avec et sans la skill sur les mêmes quelques entrées. La méthode de l'[évaluation de LLM pour débutants](@guide:llm-eval) fonctionne ici.

## La sécurité avant d'en installer une

Une skill, ce sont des instructions et éventuellement du code. Traite son installation comme celle d'un logiciel.

- Utilise des skills que tu as écrites ou qui viennent d'une source de confiance.
- Lis chaque fichier, scripts compris, à la recherche d'appels réseau ou d'accès à des fichiers que le but n'explique pas.
- Méfie-toi des skills qui vont chercher du contenu à l'extérieur, susceptible de porter des [instructions injectées](@guide:prompt-injection).
- Ne mets ni mots de passe ni clés dans les fichiers d'une skill.
- Examine avec soin les outils préapprouvés ; le champ `allowed-tools` est marqué expérimental dans la spécification. Dans Claude Code, une skill située dans un dépôt peut s'en servir pour lancer des outils sans te demander : vérifie avant de travailler dans le dépôt de quelqu'un d'autre.
- Cherche les lignes commençant par `!` suivi d'une commande, ou les blocs de code ouverts par trois accents graves et `!`. Claude Code peut les exécuter avant que le modèle lise la skill.

Les réflexes de [relecture du code écrit par une IA](@guide:review-ai-code) s'appliquent aux scripts fournis. Pour une référence d'une page sur l'outil, vois l'[aide-mémoire Claude Code](@res:claude-code).

## Pour aller plus loin

**Écris des cas de test tôt.** Anthropic suggère de lancer d'abord la tâche sans skill, de noter où elle échoue, de construire quelques scénarios de test puis d'écrire juste assez pour combler ces lacunes.

**Garde les références à un seul niveau.** Lie les fichiers d'appui directement depuis `SKILL.md`. Des chaînes de fichiers renvoyant à des fichiers risquent de n'être lues qu'en partie.

**Utilise des scripts pour les étapes fragiles.** Un script testé se comporte pareil à chaque fois, et seule sa sortie doit entrer dans le contexte. Dis clairement si l'agent doit exécuter un script ou seulement le lire.

**Attention à l'environnement.** Un script qui marche sur ton portable peut échouer ailleurs. La présentation indique que les skills sur l'API Claude n'ont pas d'accès réseau et ne peuvent pas installer de paquets à l'exécution.

## Questions fréquentes

### Faut-il savoir coder pour écrire une skill ?

Non. Une skill peut être un seul fichier Markdown. Les scripts sont facultatifs.

### Une skill est-elle la même chose qu'un agent ?

Non. L'[agent](@guide:agents) est ce qui planifie et agit. Une skill est un savoir et des étapes qu'il peut charger.

### Une skill sera-t-elle toujours suivie ?

Non. C'est une orientation donnée à un modèle, et l'agent peut ne pas la charger ou ne pas suivre chaque ligne. Impose les limites strictes avec des permissions ou du code.

### Ma skill fonctionnera-t-elle dans d'autres outils ?

Le format de base `SKILL.md` est partagé, mais les champs supplémentaires, les emplacements et les outils disponibles diffèrent. Teste-la dans chaque produit que tu comptes utiliser.
