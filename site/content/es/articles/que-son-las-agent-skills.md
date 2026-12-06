---
id: agent-skills
title: ¿Qué son las Agent Skills? Escribe tu primer SKILL.md
seo_title: ¿Qué son las Agent Skills? Tu primer SKILL.md
description: Las skills son carpetas de instrucciones que un agente carga solo cuando hace falta. Formato SKILL.md, cómo arreglar un borrador, revisarlo y probarlo.
order: 243
category: agents-tools
tags: habilidades de agentes|archivo SKILL.md|agentes de IA
tagkeys: agent-skills|skill-md|ai-agents
flow: Detecta una tarea repetida>Escribe la descripción>Escribe los pasos>Revisa el archivo>Prueba la activación
glance: Una skill es=una carpeta con SKILL.md|Obligatorio=nombre y descripción|Se carga=por etapas, solo cuando hace falta
anchors: qué son las agent skills|cómo escribir un SKILL.md|tutorial de agent skills|skills de Claude
sources: Agent Skills specification|https://agentskills.io/specification;;Agent Skills overview (open format)|https://agentskills.io/home;;Claude: Agent Skills overview|https://platform.claude.com/docs/en/agents-and-tools/agent-skills/overview;;Claude: skill authoring best practices|https://platform.claude.com/docs/en/agents-and-tools/agent-skills/best-practices;;Claude Code: skills|https://code.claude.com/docs/en/skills
related: claude-md-project-setup, claude-code, mcp, prompt-injection
level: Intermedio
value: La reparación línea por línea de un SKILL.md flojo, un verificador ejecutable de las reglas del frontmatter y una tabla de pruebas de cuándo debe activarse y cuándo no.
format: teardown
opening: definition-contrast
date: 2027-03-11
publish_at: 2027-03-11T11:00
verified: 2026-12-05
code_test: run
approved: 2026-12-05 owner standing rule 2026-12-04: web articles publish when QA passes; translation reviewed by a separate AI agent (owner decision 2026-12-05 relayed by coordinating session: no native review)
---

Un prompt le dice al modelo qué hacer **esta vez**. Una skill de agente es un procedimiento guardado que el agente puede tomar **cada vez que aparece una tarea que encaja**. En concreto, una skill es una carpeta con un archivo llamado `SKILL.md`: arriba, un nombre y una descripción cortos; después, instrucciones en Markdown, además de scripts y archivos de referencia opcionales. El agente ve primero el nombre y la descripción y solo abre el resto cuando la tarea lo pide.

El formato lo desarrolló Anthropic y se publicó como un [estándar abierto](https://agentskills.io/home) que admiten varios productos de agentes. El soporte de cada función varía, así que consulta la documentación de tu herramienta.

## Qué hay dentro de una skill

La [especificación](https://agentskills.io/specification) solo exige `SKILL.md`. Las demás carpetas son convenciones:

```text
weekly-report/
├── SKILL.md        required: metadata and instructions
├── scripts/        optional: code the agent can run
├── references/     optional: documents read on demand
└── assets/         optional: templates and other files
```

En el árbol de arriba, `SKILL.md` es obligatorio (metadatos e instrucciones); `scripts/` es código que el agente puede ejecutar, `references/` son documentos que se leen bajo demanda y `assets/` son plantillas y otros archivos, todos opcionales.

La carga ocurre por etapas, algo que la documentación llama divulgación progresiva:

| Etapa | Qué se carga | Cuándo |
| --- | --- | --- |
| Descubrimiento | `name` y `description` | Al arrancar, para cada skill |
| Activación | El cuerpo de `SKILL.md` | Cuando la tarea encaja |
| Ejecución | Archivos y scripts referenciados | Solo según se necesite |

Así la [ventana de contexto](@guide:context) queda libre hasta que una skill es relevante. La especificación recomienda mantener el archivo principal por debajo de 500 líneas y mover el detalle a archivos aparte.

## ¿Skill, archivo de proyecto, servidor MCP o prompt?

| Necesitas | Recurre a |
| --- | --- |
| Una petición puntual | Un [prompt bien escrito](@guide:prompts) normal |
| Datos y reglas que valen para todas las sesiones | Un archivo de proyecto como [CLAUDE.md](@guide:claude-md-project-setup) |
| Un procedimiento de varios pasos que se usa de vez en cuando | Una skill |
| Acceso a un sistema o a datos externos | Una herramienta o un [servidor MCP](@guide:mcp) |
| Algo que debe ocurrir absolutamente siempre | Código o un hook, no redacción |

La [documentación de Claude Code](https://code.claude.com/docs/en/skills) concreta la segunda línea: crea una skill cuando sigas pegando el mismo procedimiento en el chat, o cuando una sección de CLAUDE.md haya pasado de ser un dato a ser un procedimiento. Una skill y un servidor MCP pueden trabajar juntos: el servidor aporta la acción y la skill explica cómo la usa tu equipo.

## Desmontando un borrador flojo

Este es un ejemplo escrito para el artículo, no el archivo de un proyecto real.

```markdown
---
name: Weekly_Report
description: Helps with reports.
---
# Weekly report
Follow references/format.md.
```

**`name: Weekly_Report`** incumple el formato. Un nombre tiene como máximo 64 caracteres, usa letras minúsculas, números y guiones, no empieza ni termina con guion, no lleva dos guiones seguidos y debe coincidir con el nombre de la carpeta. La plataforma de Claude además [reserva las palabras](https://platform.claude.com/docs/en/agents-and-tools/agent-skills/overview) «claude» y «anthropic».

**`description: Helps with reports.`** es válida pero inútil. Esa línea es lo que el agente compara con tu petición. Debe decir qué hace la skill **y cuándo usarla**, con palabras que la gente escribiría de verdad. Puede tener hasta 1024 caracteres. La [guía de redacción](https://platform.claude.com/docs/en/agents-and-tools/agent-skills/best-practices) de Anthropic dice que se escriba en tercera persona.

**El cuerpo** solo apunta a otro sitio, y el archivo referenciado no existe en el ejemplo. Quien lea el archivo no aprende pasos, ni límites, ni la forma de la salida.

## La versión reparada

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

La skill está en inglés: convierte notas de tareas sin ordenar en un informe semanal breve de estado. Qué cambió y por qué:

- La descripción ahora nombra la tarea y las frases que deben activarla.
- Los pasos van en orden y dicen qué hacer cuando falta información.
- Las reglas fijan límites, incluido el de no enviar nada.
- La salida tiene una forma que puedes comprobar.

La guía de redacción también pide dar por hecho que el modelo ya es capaz. No expliques qué es un informe. Escribe lo que no podría saber: tus encabezados, tus límites, tus excepciones.

## Revisa el archivo con Python

Guarda esto como `check_skill.py` y ejecuta `python3 check_skill.py`. Usa solo la biblioteca estándar. Lee campos `clave: valor` de una sola línea, así que es un lint rápido y no un analizador de YAML. También es más estricto que la especificación con las letras, pues solo acepta de la a a la z.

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

Imprime:

```text
draft ['name: 1-64 of a-z, 0-9, single hyphens inside', 'name must match the folder name', "hint: say when to use it ('Use when ...')"]
fixed OK
```

La comprobación de «Use when» es una costumbre nuestra, no una regla del formato. Para una verificación más completa del formato, la especificación remite a su biblioteca de referencia `skills-ref`.

## Dónde ponerla

En Claude Code, las ubicaciones documentadas son `~/.claude/skills/<skill-name>/SKILL.md` para tus propios proyectos y `.claude/skills/<skill-name>/SKILL.md` dentro de un repositorio, que puedes incluir en un commit para compartirla. Puedes dejar que el agente elija la skill o escribir `/skill-name`. Las ubicaciones pueden cambiar y otros productos difieren. La descripción general de Anthropic también señala que las skills personalizadas no se sincronizan entre claude.ai, la API y Claude Code. Si la herramienta es nueva para ti, empieza por la [guía de Claude Code para principiantes](@guide:claude-code).

## Comprueba que se activa

Abre una sesión nueva para que tu chat anterior no ayude y prueba:

| Escribes | ¿Debe cargarse la skill? |
| --- | --- |
| «Write my weekly report from these notes» | Sí |
| «Summarize what I finished this week» | Sí |
| «Summarize this research paper» | No |
| «What is a status code?» | No |

Si no se carga, añade a la descripción las palabras que usaste de verdad y confirma que el archivo está en una ubicación que se carga y con el frontmatter en la línea 1. Si se carga demasiado, estrecha la descripción. En Claude Code, una skill con efectos secundarios puede definir `disable-model-invocation: true` para que solo tú puedas iniciarla.

La activación es la mitad de la prueba. Compara la salida con y sin la skill con las mismas pocas entradas. El método de [la evaluación de LLM para principiantes](@guide:llm-eval) sirve aquí.

## Seguridad antes de instalar una

Una skill son instrucciones más, posiblemente, código. Trata instalarla como instalar software.

- Usa skills que hayas escrito tú o que vengan de una fuente en la que confíes.
- Lee todos los archivos, incluidos los scripts, en busca de llamadas de red o accesos a archivos que el propósito no explique.
- Desconfía de las skills que traen contenido de fuera, que puede llevar [instrucciones inyectadas](@guide:prompt-injection).
- No pongas contraseñas ni claves en los archivos de una skill.
- Revisa con cuidado las herramientas preaprobadas; el campo `allowed-tools` está marcado como experimental en la especificación. En Claude Code, una skill dentro de un repositorio puede usarlo para ejecutar herramientas sin preguntarte, así que compruébalo antes de trabajar en un repositorio ajeno.
- Busca líneas que empiecen por `!` seguido de un comando, o bloques de código abiertos con tres comillas invertidas y `!`. Claude Code puede ejecutarlos antes de que el modelo lea la skill.

Las costumbres de [revisar el código escrito por IA](@guide:review-ai-code) se aplican a los scripts incluidos. Para una referencia de una página sobre la herramienta, mira la [hoja de referencia de Claude Code](@res:claude-code).

## Para ir más a fondo

**Escribe casos de prueba pronto.** Anthropic sugiere ejecutar la tarea primero sin skill, anotar dónde falla, construir unos pocos escenarios de prueba y escribir solo lo suficiente para cubrir esos huecos.

**Mantén las referencias a un solo nivel.** Enlaza los archivos de apoyo directamente desde `SKILL.md`. Las cadenas de archivos que apuntan a archivos pueden leerse solo en parte.

**Usa scripts para los pasos frágiles.** Un script probado se comporta igual cada vez, y solo su salida necesita entrar en el contexto. Di claramente si el agente debe ejecutar un script o solo leerlo.

**Cuida el entorno.** Un script que funciona en tu portátil puede fallar en otro sitio. La descripción general dice que las skills en la API de Claude no tienen acceso a la red y no pueden instalar paquetes durante la ejecución.

## Preguntas frecuentes

### ¿Necesito programar para escribir una skill?

No. Una skill puede ser un único archivo Markdown. Los scripts son opcionales.

### ¿Es lo mismo una skill que un agente?

No. El [agente](@guide:agents) es lo que planifica y actúa. Una skill es conocimiento y pasos que puede cargar.

### ¿Se seguirá siempre una skill?

No. Es una orientación para un modelo, y el agente puede no cargarla o no seguir cada línea. Impón los límites estrictos con permisos o código.

### ¿Funcionará mi skill en otras herramientas?

El formato básico de `SKILL.md` es compartido, pero los campos extra, las ubicaciones y las herramientas disponibles difieren. Pruébala en cada producto que pienses usar.
