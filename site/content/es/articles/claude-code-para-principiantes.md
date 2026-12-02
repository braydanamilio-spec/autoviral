---
id: claude-code
title: Claude Code para principiantes: guía de la primera sesión
description: Qué es Claude Code, cómo instalarlo y empezar, los comandos y hábitos que más importan y cómo mantener la seguridad mientras edita tus archivos.
date: 2026-11-24
order: 7
resource: claude-code
related: agents, context, prompts
seo_title: Claude Code para principiantes: guía de la 1.ª sesión
---

Claude Code es el asistente de programación de Anthropic que funciona en tu terminal. A diferencia de una ventana de chat en la que copias y pegas fragmentos de código de un lado a otro, puede **leer tu proyecto, editar archivos, ejecutar comandos y pruebas** y explicarte lo que hizo, siempre pidiéndote permiso para las acciones que importan. Esta guía reúne lo que necesitas para una primera sesión tranquila y productiva. Las funciones y los comandos cambian con frecuencia, así que considera la documentación oficial como la fuente de referencia y usa este texto como un mapa.

## Qué es Claude Code y qué no es

Claude Code es un [agente de IA](@guide:agents) especializado en trabajo con software. Describes un objetivo en lenguaje natural y él decide qué archivos abrir, qué cambiar y qué comandos ejecutar, repitiendo el ciclo hasta que considera terminada la tarea.

Se le da bien:

- explicar una base de código que no conoces
- corregir un error cuando describes el síntoma
- añadir una función pequeña o escribir pruebas
- hacer refactorizaciones repetitivas en muchos archivos
- redactar mensajes de commit y documentación

**No** es una garantía de código correcto. Trata su resultado como el trabajo de un colega junior muy rápido: útil, a menudo acertado y siempre digno de una revisión.

## Antes de empezar

Vas a necesitar:

1. **Un ordenador con terminal** (macOS, Linux o Windows con una configuración compatible).
2. **Una carpeta de proyecto**, idealmente bajo control de versiones con Git, para que cada cambio sea fácil de revisar y de deshacer.
3. **Una cuenta de Anthropic u otro acceso compatible** que incluya Claude Code. Los planes, los límites y las opciones admitidas cambian, así que consulta la documentación vigente para saber qué incluye cada uno.

Usar Git es la mejor red de seguridad que existe. Haz un commit antes de empezar y siempre podrás comparar o revertir.

## Instalación y primer arranque

El método de instalación está documentado en las páginas oficiales de Claude Code de Anthropic y ha cambiado con el tiempo, con opciones como un instalador nativo y un paquete de npm. Sigue las instrucciones actuales de ahí en lugar de copiar comandos de un blog. Una vez instalado, el arranque básico es:

```
cd ruta/a/tu-proyecto
claude
```

La primera vez te guía para iniciar sesión. Después verás un indicador donde escribes tus peticiones en lenguaje normal.

## Tu primera sesión, paso a paso

### 1. Pídele que te explique el proyecto

Empieza en modo de solo lectura. Prueba con: "Dame una visión general de este proyecto: qué hace, cómo está organizado y cómo se ejecuta". Así aprendes cómo Claude Code lee los archivos y compruebas si entiende tu código.

### 2. Ejecuta `/init`

El comando `/init` analiza el proyecto y crea un archivo llamado **CLAUDE.md**. Este archivo contiene las instrucciones permanentes del proyecto: cómo compilar y probar, las convenciones de código, las carpetas importantes y reglas como "nunca edites los archivos generados". Claude Code lo lee al comienzo de las sesiones, de modo que funciona como unas notas persistentes. Revísalo y edítalo. Unas notas cortas y exactas valen más que unas largas.

### 3. Haz un solo cambio pequeño

Pide algo de bajo riesgo: "Añade una prueba unitaria para la función que interpreta fechas" o "Cambia el nombre de esta variable en todo el proyecto". Observa lo que propone.

### 4. Revisa las solicitudes de permiso

Claude Code pregunta antes de editar archivos o ejecutar comandos, a menos que lo hayas permitido de antemano. Lee cada solicitud. Puedes aprobar una vez, aprobar para toda la sesión o rechazar y explicar lo que quieres en su lugar. Ten especial cuidado con los comandos que borran, instalan paquetes, cambian la configuración del sistema o acceden a la red.

### 5. Comprueba el resultado tú mismo

Ejecuta las pruebas. Lee las diferencias con `git diff`. Pídele a Claude que te explique lo que no entiendas. Si el cambio es incorrecto, di con precisión qué está mal.

## Los comandos que conviene aprender primero

Los comandos se escriben con una barra al principio. La lista exacta cambia entre versiones, así que escribe `/help` para ver lo que ofrece la tuya. Estos suelen ser los más útiles:

| Comando | Para qué sirve |
| --- | --- |
| `/help` | Muestra los comandos disponibles |
| `/init` | Crea un CLAUDE.md inicial para el proyecto |
| `/clear` | Borra la conversación para empezar limpio una nueva tarea |
| `/compact` | Resume la conversación para liberar espacio |
| `/model` | Elige qué modelo usar |

Es posible que tu terminal también permita pasar a un **modo de planificación**, en el que Claude propone un plan y espera tu aprobación antes de cambiar nada. Es excelente para las tareas grandes. Consulta la documentación para ver el atajo de teclado y el comportamiento actuales.

## Prompts que funcionan bien

Todo lo de nuestra [guía de prompts](@guide:prompts) se aplica aquí. Para código, añade:

- **El objetivo y el síntoma**: "El inicio de sesión falla con un error 500 cuando el correo contiene un signo más".
- **Cómo verificar**: "Ejecuta las pruebas de `tests/auth` después del cambio".
- **Límites**: "No cambies la API pública" o "Toca solo los archivos de `src/billing`".
- **Archivos de referencia**: menciona los nombres de los archivos relevantes para que no tenga que buscar a ciegas.

Para las tareas grandes, pide primero un plan: "Propón un plan con los archivos que cambiarías. No edites nada todavía".

## Gestionar el contexto y el coste

Claude Code trabaja dentro de una [ventana de contexto](@guide:context), y las sesiones largas la llenan con el contenido de los archivos, la salida de los comandos y los mensajes anteriores. Además, el uso se cuenta en [tokens](@guide:tokens) contra tu plan o tu factura de la API. Algunos hábitos que ayudan:

- Usa `/clear` cuando pases a una tarea que no tiene relación con la anterior.
- Usa `/compact` cuando una tarea larga sigue en marcha pero el historial ya pesa demasiado.
- Mantén CLAUDE.md conciso, porque se carga con frecuencia. Los sistemas que hay detrás de estas herramientas se apoyan en el [prompt caching](@guide:caching) para que el contexto repetido sea asequible, así que unas notas de proyecto estables ayudan.
- Pide trabajo enfocado en archivos concretos en lugar de "mejora todo".

## Lista de seguridad

- Trabaja en un repositorio Git y haz un commit antes de los cambios grandes.
- No guardes secretos como las claves de API en archivos que la herramienta pueda leer, a menos que estés conforme con ello. Usa variables de entorno y un gestor de secretos, y añade los archivos secretos a tu lista de exclusión.
- Lee los comandos antes de aprobarlos, sobre todo cualquiera que incluya `rm`, `sudo`, `curl | sh` o instalaciones de paquetes.
- Prueba los experimentos arriesgados en una rama aparte o en una copia desechable del proyecto.
- Ten cuidado cuando la herramienta lea contenido que no es de confianza, como incidencias (issues) o páginas web, porque pueden contener texto que intente desviarla de su tarea.
- Revisa cada diferencia antes de hacer commit o de desplegar.

## Errores frecuentes de los principiantes

1. **Pedir demasiado de una vez.** Divide el trabajo en pasos pequeños y comprobables.
2. **Saltarse CLAUDE.md.** Sin notas, repites las mismas instrucciones en cada sesión.
3. **Aprobar todo sin leer.** Las solicitudes de permiso son tu punto de control.
4. **No ejecutar las pruebas.** El asistente puede decir que funciona. Compruébalo.
5. **No empezar nunca de cero.** Las sesiones largas y enredadas se desvían. Limpia el contexto y vuelve a enunciar el objetivo.

## Conclusiones clave

- Claude Code es un agente de terminal que lee, edita y ejecuta código con tu permiso.
- Usa Git, empieza en solo lectura, ejecuta `/init` y haz primero cambios pequeños.
- Aprende `/help`, `/clear`, `/compact` y `/model`, y prueba el modo de planificación para trabajos mayores.
- El contexto y los tokens son un presupuesto. Mantén las sesiones enfocadas.
- Revisa siempre tú mismo las diferencias y los resultados de las pruebas.

Descarga la hoja de referencia gratuita que aparece más abajo para tener lo esencial junto a tu terminal.

## Preguntas frecuentes

### ¿Necesito saber programar para usar Claude Code?

Tener nociones básicas ayuda mucho, porque debes juzgar si los cambios son correctos y seguros. Los principiantes pueden usarlo para aprender pidiendo explicaciones, pero deben mantener los cambios pequeños y revisados.

### ¿Claude Code es gratis?

El acceso depende de los planes y de los precios de la API vigentes de Anthropic, que cambian. Consulta el sitio oficial para saber qué está incluido y cuáles son los límites de uso.

### ¿Puede Claude Code estropear mi proyecto?

Puede cometer errores como cualquier herramienta. El control de versiones, las solicitudes de permiso y la ejecución de pruebas son tu protección. Haz un commit antes de los cambios grandes para poder revertir.

### ¿Qué es CLAUDE.md?

Un archivo de texto plano en tu proyecto que reúne instrucciones y notas para Claude Code, como la forma de ejecutar las pruebas y qué convenciones seguir. Puedes editarlo como cualquier documento.

### ¿En qué se diferencia de un chatbot que escribe código?

Un chatbot te entrega texto para copiar. Claude Code opera dentro de tu proyecto: lee archivos, hace ediciones, ejecuta comandos y comprueba los resultados en un ciclo, pidiendo permiso por el camino.
