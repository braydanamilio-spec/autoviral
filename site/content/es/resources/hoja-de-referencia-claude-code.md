---
id: claude-code
title: Primera sesión con Claude Code: recorrido anotado y hoja de referencia
description: Una primera sesión anotada de Claude Code con comandos reales y comandos con barra, hábitos seguros, un modelo de prompt para tareas de programación y una lista imprimible.
date: 2026-11-24
updated: 2026-12-02
verified: 2026-12-02
format: session-transcript
tags: claude code | comandos con barra | cli | principiantes | flujo de programación
value: Una primera sesión anotada línea por línea, con cada comando comprobado en la documentación oficial de Claude Code, más un modelo de prompt y hábitos de seguridad.
image: /img/resources/claude-code-cheat-sheet.svg
image_alt: Sesión de terminal anotada que muestra claude, una pregunta general, un plan, la revisión de un diff y un commit
---

Tu primera sesión con Claude Code se puede hacer en unos diez minutos, y la mayor parte del valor sale de cinco movimientos: empezar en un repositorio Git limpio, hacer una pregunta de solo lectura, planificar antes de editar, hacer un cambio pequeño y leer el diff. Esta página recorre una sesión de ejemplo línea por línea y después reúne los comandos y los hábitos en una hoja de referencia. Los comandos y las funciones cambian, así que cada comando de aquí se comprobó en la documentación oficial el 2026-12-02.

![Primera sesión anotada: claude, pregunta general, /init, plan, cambio pequeño, /diff, commit|Una sesión en seis movimientos, cada uno explicado abajo.](/img/resources/claude-code-cheat-sheet.svg)

## Antes de la sesión

Necesitas una terminal, un proyecto y una suscripción a Claude, una cuenta de Console o un proveedor de nube compatible. La guía de inicio rápido de la documentación enumera los comandos de instalación para cada sistema. En macOS, Linux y WSL, el instalador nativo es:

```bash
curl -fsSL https://claude.ai/install.sh | bash
claude --version
```

Si `claude --version` muestra un número de versión seguido de `(Claude Code)`, funcionó. Si tu shell dice que no encuentra el comando, la carpeta de instalación no está en tu PATH; la documentación tiene una solución. Prefiere siempre las instrucciones oficiales vigentes antes que cualquier copia, incluida esta.

Después asegúrate de que el proyecto sea un repositorio Git con un commit limpio. Ese es tu botón de deshacer.

```bash
cd ~/projects/shop-api
git status
```

## La sesión anotada

Esta es una sesión **ilustrativa**. Las respuestas son paráfrasis resumidas, no una grabación real, y lo que veas tú será distinto. Los comandos, en cambio, son reales. Las líneas que empiezan por `>` son lo que escribes dentro de Claude Code. Las líneas que empiezan por `#` son nuestras notas.

```text
$ claude
# Starts interactive mode from the project folder. On first use
# it asks you to log in through the browser.

> what does this project do?
> where is the main entry point?
# Read-only questions first. Claude reads files as needed; you
# do not paste context. You learn whether it understood the repo
# before it can break anything.

> /init
# Creates a starting CLAUDE.md for the project. Open it and
# edit it: keep what is true and short, delete the rest.

> /plan fix the discount bug in checkout
# Enters plan mode with a task. Claude proposes steps and does
# not edit files yet. Read the plan. Say "step 2 is too broad,
# change only discount.py" before approving.

> Goal: apply_discount() should never return a negative total.
> Symptom: order of 20 with a 25 coupon returns -5.
> Files: shop/discount.py, tests/test_discount.py
> Boundaries: do not touch the payment module.
> Verify: run pytest tests/test_discount.py
# The prompt pattern from the cheat sheet below. Claude changes
# the code and runs the verification you named.

> /diff
# Shows the working-tree changes, including what Claude edited.
# Read them like a pull request from a new teammate.

> commit this with a short message
# Git in plain language. You can also run git yourself.

> /clear
# Starts a new conversation with empty context for the next,
# unrelated task. Bring the old one back with /resume.
```

Qué te aporta cada movimiento:

1. **`claude`**. Inicia una sesión en la carpeta actual. Variantes de la documentación: `claude "task"` empieza con un prompt, `claude -p "query"` se ejecuta una vez y termina, `claude -c` continúa la última conversación de este directorio, `claude -r` retoma una anterior.
2. **Preguntas de solo lectura.** Los primeros ejemplos de la propia documentación son «what does this project do?» y «explain the folder structure». Si la respuesta es incorrecta, el problema real es tu CLAUDE.md o la estructura de carpetas.
3. **`/init`.** Según la referencia de comandos, inicializa el proyecto con una guía CLAUDE.md. CLAUDE.md son instrucciones que escribes para Claude; se carga en cada sesión. Mantenlo breve y preciso.
4. **`/plan`.** Entra en modo plan desde el prompt, con una descripción opcional. Úsalo para trabajos grandes o arriesgados.
5. **El modelo de prompt.** Cinco líneas con etiqueta eliminan la mayor parte de las suposiciones.
6. **`/diff` y las pruebas.** Que Claude diga «hecho» no es una prueba. La página de buenas prácticas de la documentación lo dice sin rodeos: dale a Claude una comprobación que ejecutar. Tus pruebas son esa comprobación.

## El modelo de prompt

```text
Goal: [what should work]
Symptom or context: [what happens now]
Files: [relevant paths]
Boundaries: [what not to touch]
Verify: [which tests or commands to run]
```

Para trabajos grandes añade: «Propón primero un plan. No edites nada todavía». El consejo de la documentación va en el mismo sentido: sé concreto. «Arregla el error de inicio de sesión por el que los usuarios ven una pantalla en blanco al introducir credenciales incorrectas» es mejor que «arregla el error».

## Hoja de referencia de comandos

| Comando | Qué hace (según la referencia de comandos) |
| --- | --- |
| `/help` | Muestra los comandos disponibles |
| `/init` | Inicializa el proyecto con una guía CLAUDE.md |
| `/plan [description]` | Entra en modo plan, opcionalmente con una tarea |
| `/diff` | Revisa los cambios del árbol de trabajo, incluidas las ediciones de Claude |
| `/context` | Muestra el uso actual del contexto como una cuadrícula de colores |
| `/compact [instructions]` | Resume la conversación para liberar contexto |
| `/clear` | Inicia una conversación nueva con el contexto vacío |
| `/resume [session]` | Retoma una conversación por ID o nombre, o abre el selector |
| `/rewind` | Rebobina la conversación y/o el código a un punto anterior |
| `/model [model]` | Cambia el modelo y lo guarda como predeterminado para las sesiones nuevas |
| `/memory` | Edita los archivos CLAUDE.md y los ajustes de la memoria automática |
| `/permissions` | Gestiona las reglas de permitir, preguntar y denegar de las herramientas |

Escribe `/` para ver todo lo que tienes disponible; la lista depende de tu versión, tus plugins y tus skills. Atajos de la guía de inicio rápido: Tab completa, la flecha arriba recupera el historial, `Shift+Tab` recorre los modos de permisos.

## Hábitos de seguridad

- **Haz commit primero y usa una rama para los experimentos.** Así cualquier mala edición queda a un `git restore` de distancia. `/rewind` también puede revertir los puntos de control de la conversación y del código.
- **Conoce tu modo de permisos.** La página de buenas prácticas dice que las sesiones nuevas de terminal empiezan en modo automático, donde un clasificador aprueba las acciones rutinarias y bloquea las arriesgadas; tu organización puede cambiarlo. Pulsa `Shift+Tab` para ver o cambiar el modo. Pon tus reglas de «nunca» en reglas de denegación, no en una esperanza: usa `/permissions`.
- **Lee los comandos antes de aprobarlos**, sobre todo borrados, `sudo` e instalaciones, cuando te lo pidan.
- **Sin secretos en archivos que Claude pueda leer.** Usa variables de entorno y mantén las claves reales fuera del repositorio.
- **Ten cuidado con el texto no fiable.** Las incidencias, las páginas web y los registros pegados pueden contener instrucciones dirigidas a la IA. Trátalos como datos.
- **Ejecuta las pruebas y lee `git diff` antes de hacer commit.**

## Errores frecuentes

- Empezar en un repositorio con cambios sin confirmar y luego no saber cuáles son de Claude.
- Editar un CLAUDE.md enorme que nadie mantiene al día.
- Pedir «arregla todo» en lugar de un cambio pequeño.
- No limpiar nunca el contexto entre tareas no relacionadas, de modo que los detalles antiguos se cuelan en las respuestas nuevas.

## Para ir más a fondo

**El contexto es el presupuesto.** Cada sesión empieza con una ventana de contexto nueva. Usa `/context` para ver el uso, `/compact` para resumir un trabajo largo (puedes pasarle instrucciones de enfoque) y `/clear` entre tareas no relacionadas. La documentación dice que las conversaciones también se compactan automáticamente antes de que se llene la ventana, así que la compactación manual sirve para dirigir qué se conserva.

**CLAUDE.md frente a la memoria automática.** CLAUDE.md es tuyo: estándares de código, flujos de trabajo, arquitectura. La memoria automática son notas que Claude escribe por sí mismo a partir de tus correcciones. Consulta la documentación de memoria para los ámbitos y los límites de carga, y nuestra [guía de configuración de CLAUDE.md](@guide:claude-md-project-setup).

**Las reglas que no pueden tener excepciones** pertenecen a las reglas de denegación, al aislamiento (sandboxing) o a los hooks, no a los prompts. El criterio de un modelo puede equivocarse; la documentación lo dice del propio modo automático.

**Dónde no se aplica este consejo.** Esta página cubre la CLI de terminal. Las versiones de escritorio, web e IDE difieren en el diseño. Además, los planes, la disponibilidad y los valores predeterminados varían según la cuenta y la organización.

## Preguntas frecuentes

### ¿Necesito saber Git antes?

Lo suficiente para hacer commit y mirar un diff. Haz commit antes de empezar para poder deshacer, y pídele a Claude que te explique cualquier comando de Git que no entiendas.

### ¿Cuál es la diferencia entre `/clear` y `/compact`?
`/clear` inicia una conversación nueva con el contexto vacío. `/compact` mantiene la misma conversación, pero la resume para liberar espacio. Usa `/clear` entre tareas no relacionadas y `/compact` dentro de una tarea larga.

### ¿Cómo recupero una conversación que borré?
Usa `/resume`, o empieza con `claude -r`. `claude -c` continúa la conversación más reciente del directorio actual.

### ¿Es seguro dejar que ejecute comandos?
Depende del modo de permisos y de tus reglas de denegación. Lee lo que te piden aprobar, mantén los secretos fuera de su alcance y revisa el diff y las pruebas antes de hacer commit.

### ¿Por qué mi lista de comandos es distinta de la de esta página?
Los comandos varían según la versión, la plataforma, el plan, los plugins y las skills. Escribe `/help` o `/` en tu sesión para ver la lista real.

## Fuentes

Última verificación: 2026-12-02.

- [Claude Code docs: Quickstart](https://code.claude.com/docs/en/quickstart)
- [Claude Code docs: Commands reference](https://code.claude.com/docs/en/commands.md)
- [Claude Code docs: Best practices](https://code.claude.com/docs/en/best-practices.md)
- [Claude Code docs: How Claude remembers your project (CLAUDE.md)](https://code.claude.com/docs/en/memory)

## Relacionado

- [Guía de Claude Code](@guide:claude-code)
- [Configuración de CLAUDE.md en un proyecto](@guide:claude-md-project-setup)
- [Las ventanas de contexto, explicadas](@guide:context)
- [Cómo elegir un modelo de IA](@guide:choosing-an-ai-model)
- [MCP, explicado](@guide:mcp)

## Lista imprimible {#print}

### Primera sesión

- [ ] El proyecto está en un repositorio Git y con el commit hecho.
- [ ] Instalé Claude Code siguiendo las instrucciones oficiales y vigentes.
- [ ] Lo inicié desde la carpeta del proyecto con `claude`.
- [ ] Pedí primero una visión general del proyecto, solo con lectura.
- [ ] Ejecuté `/init` y edité el CLAUDE.md generado.
- [ ] Hice un cambio pequeño y revisé el diff.

### Comandos (escribe `/help` para ver la lista actual)

| Comando | Uso |
| --- | --- |
| `/help` | Lista los comandos |
| `/init` | Crea un CLAUDE.md inicial |
| `/clear` | Empieza de cero para una tarea nueva |
| `/compact` | Resume una sesión larga |
| `/model` | Elige un modelo |

### Modelo de prompt para código

```text
Goal: [what should work]
Symptom or context: [what happens now]
Files: [relevant paths]
Boundaries: [what not to touch]
Verify: [which tests or commands to run]
```

Para trabajos grandes añade: «Propón primero un plan. No edites nada todavía».

### Seguridad

- [ ] Hago commit antes de los cambios grandes; uso una rama para los experimentos.
- [ ] Leo cada comando antes de aprobarlo, sobre todo borrados, sudo e instalaciones.
- [ ] Sin secretos en archivos que la herramienta pueda leer; uso variables de entorno.
- [ ] Ejecuto las pruebas y leo `git diff` antes de hacer commit.
- [ ] Tengo cuidado con el texto no fiable de incidencias y páginas web.

### Mantén el contexto ligero

- [ ] `/clear` entre tareas no relacionadas.
- [ ] `/compact` cuando una tarea larga tiene un historial voluminoso.
- [ ] Mantengo CLAUDE.md breve y preciso.

Los comandos y las funciones cambian. La documentación oficial es la fuente de verdad.
