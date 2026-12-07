---
id: mcp-server-tutorial
title: Tutorial de servidor MCP: tu primera herramienta
description: Tutorial de servidor MCP para principiantes: crea una herramienta pequeña y segura, conéctala a una app de IA y aprende la seguridad básica.
date: 2026-12-25
publish_at: 2026-12-25T11:00
order: 106
category: agents-tools
tags: MCP|Agentes|Principiantes
tagkeys: mcp|agents|beginners
flow: Elige una herramienta mínima>Crea el servidor>Conéctalo a un host>Prueba con aprobaciones>Ajusta los permisos
glance: Primer objetivo=una herramienta de solo lectura|Transporte=stdio en local|Hábito clave=deja las aprobaciones activadas
anchors: tutorial de servidor MCP|servidor MCP|crear un servidor MCP|herramienta MCP|MCP para principiantes
sources: Visión general de la arquitectura de MCP|https://modelcontextprotocol.io/docs/learn/architecture;;Crear un servidor MCP|https://modelcontextprotocol.io/docs/develop/build-server;;Visión general de Claude Code|https://code.claude.com/docs/en/overview;;Inicio de la documentación de MCP|https://modelcontextprotocol.io
related: mcp, agents, safety, n8n-tutorial-beginners
level: Intermedio
value: Un servidor MCP en Python de solo lectura y ejecutable, con la configuración del host y una lista de amenazas, pensado como primera herramienta que no puede causar daño.
format: mini-project
opening: quote-from-docs
verified: 2026-12-02
approved: 2026-12-05 owner standing rule 2026-12-04: web articles publish when QA passes; translation reviewed by a separate AI agent (owner decision 2026-12-05 relayed by coordinating session: no native review)
---

¿Puedes crear un servidor MCP que funcione en menos de una hora sin darle a una IA nada peligroso que tocar? Sí, si la primera herramienta es de solo lectura. Este **tutorial de servidor MCP para principiantes** te guía por una pequeña herramienta en Python, `list_tasks`, que lee un archivo de texto, la conecta a una app de IA y muestra al asistente llamándola. MCP, el Model Context Protocol, es un estándar abierto para conectar aplicaciones de IA con herramientas y datos externos, y la [visión general de la arquitectura](https://modelcontextprotocol.io/docs/learn/architecture) lo divide en hosts, clientes y servidores. Si antes quieres el contexto, lee nuestra introducción a [qué es MCP](@guide:mcp).

## Qué vas a construir

Un servidor puede ofrecer tres primitivas: **herramientas** o *tools* (funciones que el modelo puede llamar), **recursos** (datos para leer) y **prompts** (plantillas reutilizables). Crearás una herramienta, `list_tasks`, que lee un pequeño archivo de texto con tareas. Nada puede borrar, enviar ni cambiar nada. Los tres participantes:

```text
 [ Host: Claude Desktop / IDE ]
        |  contiene
 [ Cliente ] ---- una conexión ---- [ Servidor: tu tasks_server.py ]
                                              |
                                        tasks.txt (solo lectura)
```

Requisitos previos: Python 3.10 o posterior y el SDK de MCP para Python tal como se describe en la guía oficial para [crear un servidor MCP](https://modelcontextprotocol.io/docs/develop/build-server). Los nombres del SDK cambian entre versiones, así que sigue esa guía para los comandos actuales. Adaptamos el código de abajo a partir de su guía rápida de Python, pero no lo hemos probado en todas las versiones del SDK.

Usamos **stdio**, un proceso local que arranca el host. No tiene exposición a la red ni inicio de sesión que diseñar. El otro transporte, Streamable HTTP, es para servidores remotos y necesita una autenticación adecuada (la documentación recomienda OAuth para los tokens), así que déjalo para más adelante.

## Hito 1: crea el archivo de tareas

Crea una carpeta y un archivo `tasks.txt` con tres o cuatro líneas, por ejemplo «Enviar informe - mar» y «Pedir cita con el dentista - jue».

Resultado esperado: `cat tasks.txt` muestra tus líneas. Anota su ruta absoluta.

## Hito 2: escribe el servidor

Guarda esto como `tasks_server.py`, sustituyendo la ruta de ejemplo:

```python
# tasks_server.py - una herramienta de solo lectura. Sustituye la ruta de ejemplo.
import logging
from pathlib import Path

from mcp.server import MCPServer
from mcp.server.mcpserver.exceptions import ToolError

logger = logging.getLogger(__name__)      # solo stderr: nunca uses print() en un servidor stdio
mcp = MCPServer("tasks")
TASKS_FILE = Path("/ABSOLUTE/PATH/TO/tasks.txt")   # ruta de ejemplo

@mcp.tool()
def list_tasks(max_lines: int = 50) -> str:
    """List tasks from the user's task file. Read-only. Use when asked what is due."""
    if not 1 <= max_lines <= 200:
        raise ToolError("max_lines must be between 1 and 200.")
    try:
        lines = TASKS_FILE.read_text(encoding="utf-8").splitlines()
    except OSError:
        raise ToolError("Cannot read the task file.")
    logger.info("list_tasks called")
    return "\n".join(lines[:max_lines]) or "The task list is empty."

if __name__ == "__main__":
    mcp.run(transport="stdio")
```

Por qué está construido así: la ruta está fijada en el código, así que el modelo no puede dirigirlo a otro archivo. El argumento tiene límites, los errores se entienden y el docstring indica cuándo usar la herramienta. El modelo elige las herramientas por su nombre y descripción, así que una redacción vaga provoca llamadas equivocadas. Un servidor stdio se comunica por la entrada y la salida estándar, así que nunca uses `print()`; registra los mensajes en la salida de error estándar o los mensajes del protocolo pueden corromperse.

Resultado esperado: al ejecutar el archivo desde una terminal, espera en silencio una entrada, sin errores. Deténlo con Ctrl+C.

## Hitos 3 y 4: probar y luego conectar

### Hito 3: prueba sin un modelo de IA

El proyecto MCP incluye un Inspector entre sus herramientas de desarrollo, que muestra la lista de herramientas y te permite probar una llamada sin ningún modelo de por medio. Sigue la guía de creación para el comando actual.

Resultado esperado: ves una herramienta, `list_tasks`, con su descripción y el argumento `max_lines`, y una llamada devuelve las líneas de tus tareas.

### Hito 4: regístralo en un host

En un host como Claude Desktop, la configuración usa una entrada `mcpServers` con un comando y argumentos (las rutas son de ejemplo; la ubicación del archivo varía según el host, así que consulta su documentación):

```json
{
  "mcpServers": {
    "tasks": {
      "command": "uv",
      "args": ["--directory", "/ABSOLUTE/PATH/TO/PROJECT", "run", "tasks_server.py"]
    }
  }
}
```

Reinicia el host por completo.

Resultado esperado: el host muestra una nueva herramienta o conector llamado «tasks».

## Hito 5: haz una pregunta que necesite la herramienta

Pregunta: «¿Qué vence esta semana?». El host debería mostrar una petición de aprobación para `list_tasks`. Así está diseñado: las herramientas son funciones que el modelo puede llamar con la aprobación del usuario. Apruébala.

Resultado esperado: la respuesta contiene las líneas de tus propias tareas. Lo que ocurrió por debajo: el cliente descubrió la lista de herramientas, el host dio al modelo los nombres, las descripciones y los esquemas, el modelo generó una llamada, el host la envió a tu servidor y el modelo usó el resultado. La salida de las herramientas también consume [ventana de contexto](@guide:context), así que devuelve solo lo necesario.

## No funcionó: causas ordenadas por probabilidad

| Síntoma | Causa más probable | Comprobación |
| --- | --- | --- |
| La herramienta nunca aparece | El host no se reinició del todo, comando de arranque incorrecto o el servidor falló | Ejecuta el comando a mano y lee la salida de error |
| La herramienta aparece pero nunca se llama | Descripción vaga | Di cuándo usarla, añade un ejemplo de entrada |
| Errores de protocolo extraños | Algo escribe en la salida estándar | Busca `print(`; registra en stderr |
| Resultado poco útil | Salida demasiado larga o sin etiquetas | Devuelve texto corto y claramente etiquetado |
| Dejó de funcionar tras una actualización | MCP y los SDK evolucionan | Vuelve a leer la documentación de tu versión |

## Para ir más a fondo: seguridad y cuándo ir más allá

Un servidor es código que actúa en nombre de una IA, así que aplica la misma cautela que con cualquier programa que acceda a tus archivos. Nuestras guías sobre [usar la IA con seguridad](@guide:safety) y sobre [agentes de IA](@guide:agents) van más lejos. Lo esencial: mínimo privilegio (una carpeta, no tu disco), primero solo lectura, aprobaciones activadas hasta que confíes, ejecutar solo servidores de fuentes que reconozcas después de leer su código y guardar los secretos en variables de entorno.

Antes de añadir una segunda herramienta, haz esta revisión de amenazas:

1. ¿Alguna herramienta lee texto no fiable y además escribe o envía algo? Sepáralas. El texto de archivos o correos puede llevar instrucciones dirigidas al modelo (inyección de prompts).
2. ¿Se valida y limita cada argumento?
3. ¿La salida podría contener instrucciones? Trata la salida de las herramientas como datos.
4. ¿Siguen activadas las aprobaciones para todo lo que cambie el estado?

| Necesidad | Mejor opción |
| --- | --- |
| Un archivo o script local para ti | Un pequeño servidor stdio como este |
| Integración estándar con una app | Un servidor existente en el que confíes, después de leer su código |
| Tareas programadas basadas en reglas | Un flujo de trabajo fijo, como los de nuestro [tutorial de n8n](@guide:n8n-tutorial-beginners) |

Siguientes pasos: añade una segunda herramienta, expón un archivo como recurso o escribe una plantilla de prompt. La [visión general de Claude Code](https://code.claude.com/docs/en/overview) menciona MCP entre las formas de ampliarlo, y el [inicio de la documentación de MCP](https://modelcontextprotocol.io) enlaza el resto. Para practicar con herramientas sin coste, mira las [mejores herramientas de IA gratuitas](@guide:best-free-ai-tools).

**Cuándo esto no se aplica:** Si solo quieres servidores ya hechos, no necesitas escribir uno. Y un servidor stdio en tu portátil es un montaje para aprender; un servidor remoto compartido necesita autenticación, registros y una revisión que van mucho más allá de esta lista.

Antes de dar a cualquier asistente un nuevo poder, lee la [lista de verificación para agentes de IA](@res:agents), que te ayuda a decidir qué puede hacer un agente, qué necesita aprobación y qué debe quedar fuera de su alcance.

## Ideas clave

- Un servidor MCP es un programa pequeño que expone herramientas, recursos o prompts a una app de IA a través de un cliente.
- Empieza con una herramienta de solo lectura y una conexión stdio local.
- Los nombres y descripciones claros son lo que permite al modelo usar bien tu herramienta.
- Prueba con una herramienta de desarrollo antes de involucrar a un asistente y sigue la guía oficial para el código actual.
- Aplica el mínimo privilegio, mantén las aprobaciones activadas y trata toda entrada como no fiable.

## Preguntas frecuentes

### ¿Qué es un servidor MCP?

Es un programa que pone herramientas, datos o plantillas de prompt a disposición de aplicaciones de IA mediante el Model Context Protocol. La app de IA se conecta a través de un cliente, descubre lo que ofrece el servidor y puede llamarlo cuando es relevante.

### ¿Necesito programar para crear un servidor MCP?

Sí, crear tu propio servidor requiere programar. Usar servidores ya hechos puede requerir solo configuración en los ajustes de una app. Elijas lo que elijas, lee primero a qué puede acceder el servidor.

### ¿Qué diferencia hay entre un servidor MCP local y uno remoto?

Un servidor local se ejecuta en tu propia máquina, normalmente con el transporte stdio. Un servidor remoto se ejecuta en una red y se accede por Streamable HTTP, por lo general con autenticación. Ninguno es automáticamente más seguro, así que juzga cada uno por quién lo ejecuta y a qué puede llegar.

### ¿Qué apps de IA pueden usar servidores MCP?

MCP es un estándar abierto, y la documentación oficial nombra varios hosts, entre ellos Claude Desktop y Claude Code. La compatibilidad varía según la app y la versión, así que consulta la documentación de tu app.

### ¿Es seguro conectar un servidor MCP a mi asistente?

Puede serlo si limitas el acceso, usas servidores de fuentes en las que confías y mantienes las aprobaciones activadas. El riesgo viene de lo que puede hacer el servidor y del contenido que lee el modelo, no solo del protocolo.
