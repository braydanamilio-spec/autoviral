---
id: claude-md-project-setup
title: Configurar CLAUDE.md en Claude Code: guía práctica
description: Configura CLAUDE.md en Claude Code para que recuerde las reglas del proyecto en cada sesión: dónde va el archivo, qué escribir y qué evitar.
date: 2027-01-12
publish_at: 2027-01-12T11:00
order: 120
category: agents-tools
tags: Claude Code|CLAUDE.md|configuración del proyecto
tagkeys: claude-code|claude-md|project-setup
flow: Ejecuta /init>Recorta el borrador>Añade reglas>Importa archivos>Revisa a menudo
glance: Ideal para=Instrucciones de proyecto repetidas|Busca que sea=Corto y específico|Recuerda=Es contexto, no una imposición
anchors: CLAUDE.md|configurar CLAUDE.md en Claude Code|archivo CLAUDE.md|configuración de proyecto en Claude Code
sources: Cómo recuerda Claude tu proyecto (documentación de Claude Code)|https://code.claude.com/docs/en/memory;;Visión general de Claude Code|https://code.claude.com/docs/en/overview;;Model Context Protocol|https://modelcontextprotocol.io;;Crear agentes eficaces (Anthropic)|https://www.anthropic.com/research/building-effective-agents
related: claude-code, context, claude-code-vs-codex-copilot, mcp-server-tutorial, ai-agents-examples
level: Intermedio
verified: 2026-12-02
format: teardown
opening: number-from-a-source
value: Una plantilla de CLAUDE.md con reglas verificables, un archivo de reglas limitado a ciertas rutas y una tabla para decidir qué va en CLAUDE.md, en reglas o en permisos y hooks, con una prueba para comprobar que el archivo se sigue de verdad.
approved: 2026-12-05 owner standing rule 2026-12-04: web articles publish when QA passes; translation reviewed by a separate AI agent (owner decision 2026-12-05 relayed by coordinating session: no native review)
---

La documentación de Claude Code sugiere mantener cada CLAUDE.md por debajo de unas 200 líneas, porque los archivos más largos consumen más contexto y pueden reducir la fidelidad con que se siguen las instrucciones ([documentación de memoria](https://code.claude.com/docs/en/memory)). La mayoría de los archivos que superan ese límite no fallan por un gran error. Fallan por decenas de líneas pequeñas y de aspecto razonable.

Así que, en lugar de otro repaso general, esto es una disección. Abajo hay un archivo realista, etiquetado como **ejemplo** (lo escribimos para este artículo; no es de un proyecto real). Lo desmontamos línea por línea y luego mostramos la versión reparada. Si la herramienta es nueva para ti, empieza por nuestra [guía de Claude Code para principiantes](@guide:claude-code) y la [visión general](https://code.claude.com/docs/en/overview) oficial.

## El ejemplo: un CLAUDE.md que parece correcto y no lo es

```markdown
# Mi app
Es una aplicación web. Usa TypeScript y React y un backend en Node.
Nos encanta el código limpio. Escribe buen código y ten cuidado.
El proyecto tiene estos archivos: src/index.ts, src/app.tsx, src/api/users.ts, ... (40 líneas más)
Usa siempre tabuladores. Nunca uses tabuladores. (ver guía de estilo)
Pruebas: npm test
La contraseña de la base de datos de staging es hunter2.
¡¡¡Por favor, no toques la carpeta generada, es muy importante!!!
Para la autenticación, ver el ensayo largo de abajo.
(180 líneas de un ensayo pegado sobre el diseño de autenticación)
```

Aquí no hay nada malintencionado. Cada línea la añadió alguien con una buena razón. Ahora, la disección.

## Línea por línea: qué está mal y por qué

| Línea del ejemplo | Problema | Por qué perjudica |
| --- | --- | --- |
| «Usa TypeScript y React y un backend en Node.» | Claude puede leerlo en el código | Cuesta contexto y no aporta información |
| «Escribe buen código y ten cuidado.» | No es verificable | Nadie, ni siquiera Claude, puede saber si se cumplió |
| Una lista con todos los archivos | Duplica el repositorio | Se queda obsoleta; la documentación indica que la poda de `/doctor` elimina los árboles de directorios y otro contenido que Claude puede deducir del código |
| «Usa siempre tabuladores. Nunca uses tabuladores.» | Contradicción | La documentación advierte de que Claude puede elegir cualquiera de las dos |
| «La contraseña de la base de datos es hunter2» | Un secreto en un archivo versionado | Acaba en el control de versiones; usa variables de entorno o reglas de permisos |
| «¡¡¡Por favor, no toques la carpeta generada!!!» | Una regla estricta escrita como texto | La documentación trata CLAUDE.md como contexto, no como imposición |
| «(180 líneas de ensayo)» | Explicación larga incrustada | Empuja el archivo más allá de la guía de 200 líneas; mejor enlazar o importar |

Dos datos de la documentación explican casi toda la tabla. Primero, CLAUDE.md es **contexto, no configuración impuesta**; para las acciones que nunca deben ocurrir remite a los hooks y los permisos. Segundo, **lo específico y conciso funciona mejor**: cuanto más precisa es la instrucción, con más constancia se sigue. Nuestra explicación de la [ventana de contexto](@guide:context) muestra por qué cada línea de más tiene un coste, y la [guía de tokens](@guide:tokens) explica por qué ese coste se repite en cada sesión.

### Después: el archivo reparado

```markdown
# <Nombre del proyecto>
<!-- Nota para mantenedores: los comentarios HTML de bloque se eliminan antes de cargar, así que no cuestan contexto -->

## Comandos
- Instalar: `<npm ci>`   Probar: `<npm test>`   Lint: `<npm run lint>`

## Reglas
- Ejecuta las pruebas y el lint antes de decir que una tarea está terminada.
- No edites `<src/generated/>`; regenéralo con `<npm run codegen>`.
- Pregunta antes de añadir una dependencia nueva.
- Usa el modo estricto de TypeScript; los manejadores de la API viven en `src/api/`.

## Más detalle
@docs/architecture.md
```

Cada línea que sobrevive se puede comprobar («¿se ejecutaron las pruebas?»), es algo que Claude no puede adivinar o apunta a un archivo más largo. Sustituye las partes entre corchetes angulares y borra cualquier línea que no puedas verificar.

Las importaciones no salen gratis. La sintaxis `@path/to/file` expande el archivo importado dentro del contexto junto al archivo que lo importa, así que, como deja claro la documentación, ayuda a organizar pero no reduce el coste de contexto. Si solo quieres mencionar una ruta, ponla entre comillas invertidas.

### Dónde debe vivir cada línea corregida

Varias líneas del ejemplo estaban en realidad en el lugar equivocado. Esta tabla sigue la documentación de memoria.

| Quieres... | Usa | Por qué |
| --- | --- | --- |
| Compartir comandos y convenciones con el equipo | `CLAUDE.md` del proyecto (`./CLAUDE.md` o `./.claude/CLAUDE.md`) | Se carga en cada sesión y se versiona en git |
| Guardar preferencias personales para todos los proyectos | `~/.claude/CLAUDE.md` | Se aplica en todas partes |
| Guardar URL de sandbox personales o datos de prueba | `CLAUDE.local.md`, en gitignore | Privado, con la misma carga que CLAUDE.md |
| Fijar normas para toda la empresa | Un archivo de políticas gestionadas | Lo define el departamento de TI |
| Aplicar reglas solo a ciertos archivos | `.claude/rules/*.md` con un campo `paths` | Se carga solo cuando Claude toca archivos que coinciden |
| Garantizar que algo nunca ocurra | Una regla de permisos o un hook | Lo impone el cliente, no el criterio del modelo |

Los archivos de tu directorio de trabajo y de los directorios superiores se cargan al iniciar la sesión, y los de subdirectorios se cargan bajo demanda. Se combinan en lugar de anularse entre sí, así que un archivo padre, tu archivo de usuario y uno anidado pueden contradecirse sin que lo notes.

Una regla limitada a rutas, guardada como `.claude/rules/api.md`:

```markdown
---
paths:
  - "src/api/**/*.ts"
---
- Cada endpoint valida la entrada y devuelve la estructura de error estándar.
```

Y la regla de permisos que sustituye a «¡¡¡por favor, no lo toques!!!». Esta bloquea la lectura de un archivo de secretos; consulta la sección de permisos de la documentación oficial, accesible desde la [visión general](https://code.claude.com/docs/en/overview), para conocer la sintaxis actual antes de confiar en ella.

```json
{ "permissions": { "deny": ["Read(./.env)"] } }
```

## Hazlo con tu propio archivo

1. Abre tu proyecto en un terminal e inicia Claude Code.
2. Ejecuta `/init`. Según la documentación, analiza el código y redacta un borrador con comandos y convenciones; si ya existe un CLAUDE.md, sugiere mejoras en lugar de sobrescribirlo.
3. Aplica la tabla de disección al borrador: borra lo obvio, resuelve contradicciones y elimina secretos.
4. Añade lo que Claude no puede adivinar: hábitos del equipo, trampas ocultas, rarezas intencionadas.
5. Pruébalo. Abre una sesión nueva y pregunta «¿Qué comandos conoces para este proyecto?». Luego pide una tarea que deba activar una regla, como editar la carpeta generada, y observa si Claude se niega o pregunta. Si ignora una regla, hazla más corta y concreta antes de añadir énfasis.
6. Haz commit del archivo; guarda las notas privadas en el archivo local y añádelo a `.gitignore`.

Mantenlo sano: cuando corrijas a Claude dos veces sobre lo mismo, añade una línea; una vez al mes borra las reglas que ya no valen; abre `/memory` para gestionar los ajustes de memoria. CLAUDE.md también es distinto de la memoria automática: CLAUDE.md es lo que tú escribes, la memoria automática es lo que Claude aprende. Combina el archivo con buenos hábitos de [escritura de prompts](@guide:prompts) y la guía de ingeniería de prompts.

## Para curiosos: agentes, AGENTS.md y límites

Claude Code puede actuar como un agente que lee archivos, ejecuta comandos y usa herramientas conectadas. El artículo de Anthropic sobre [cómo crear agentes eficaces](https://www.anthropic.com/research/building-effective-agents) recomienda instrucciones claras y límites sensatos, que es justo lo que aporta un archivo de notas del proyecto. Para ampliar el alcance de la herramienta, lee sobre el [Model Context Protocol](https://modelcontextprotocol.io) y nuestro [tutorial de servidor MCP](@guide:mcp-server-tutorial); para ver agentes pequeños en la práctica, consulta los [ejemplos de agentes de IA](@guide:ai-agents-examples). Si tu repositorio ya tiene un `AGENTS.md`, la documentación dice que Claude puede leerlo cuando no existe CLAUDE.md, y un CLAUDE.md puede importarlo para no duplicar reglas. Los detalles dependen de tu versión, así que consulta la documentación.

**Cuándo esto no se aplica:** Para un script puntual o una carpeta desechable, un archivo de notas es excesivo; basta con explicar la tarea. Un archivo de notas nunca sustituye a las pruebas, la revisión de código ni los permisos en nada arriesgado.

¿Quieres una referencia rápida mientras ordenas tu archivo? Descarga gratis nuestra [hoja de referencia de Claude Code](@res:claude-code) y ten los comandos y pasos de configuración junto al terminal.

## Ideas clave

- CLAUDE.md guarda instrucciones que Claude lee al comienzo de cada sesión.
- Ejecuta `/init` para generar un borrador; después recórtalo y añade lo que no es obvio.
- Mantenlo corto y específico, por debajo de unas 200 líneas.
- CLAUDE.md orienta el comportamiento, pero no lo impone; usa hooks o permisos para las reglas estrictas.
- Usa archivos de usuario, de proyecto y locales para distintos ámbitos, y deja fuera los secretos.
- Revisa el archivo con regularidad para quitar reglas obsoletas o contradictorias.

## Preguntas frecuentes

### ¿Qué es CLAUDE.md en Claude Code?

Es un archivo markdown con instrucciones que Claude Code lee al comienzo de cada sesión, para que no tengas que repetir las reglas, comandos y convenciones del proyecto. Puede existir a nivel de proyecto, de usuario, local y de organización.

### ¿Dónde debo poner el archivo CLAUDE.md?

Para un archivo de proyecto compartido, usa `./CLAUDE.md` o `./.claude/CLAUDE.md` en la raíz del proyecto y haz commit. Para preferencias personales en todos los proyectos, usa `~/.claude/CLAUDE.md`. Para notas privadas de un proyecto, usa un archivo local y añádelo a `.gitignore`.

### ¿Qué longitud debe tener un CLAUDE.md?

La documentación oficial sugiere quedarse por debajo de unas 200 líneas por archivo, porque los archivos más largos consumen más contexto y pueden reducir el cumplimiento de las instrucciones. Mueve los detalles de uso poco frecuente a reglas limitadas por ruta o a archivos enlazados.

### ¿Claude sigue siempre CLAUDE.md?

No está garantizado. El archivo se trata como contexto y no como configuración impuesta, así que las instrucciones concretas y concisas funcionan mejor. Para acciones que nunca deben ocurrir, usa permisos o hooks en lugar de confiar en el texto.

### ¿Puedo generar CLAUDE.md automáticamente?

Sí. Al ejecutar `/init`, Claude analiza tu código y redacta un archivo inicial con los comandos y convenciones que encuentra. Revisa y edita ese borrador, porque no puede conocer las reglas no escritas de tu equipo.
