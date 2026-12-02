---
id: mcp
title: Qué es MCP (Model Context Protocol): guía para empezar
description: MCP es un estándar abierto para conectar apps de IA con herramientas y datos. Aprende qué son clientes, servidores, recursos y la seguridad básica.
date: 2026-11-29
order: 12
related: agents, claude-code, rag
value: A copy-paste minimal MCP server, a threat-to-mitigation table based on the spec's own security principles and a pre-install checklist for third-party servers.
verified: 2026-12-02
sources: Presentación del Model Context Protocol (Anthropic, 25 nov 2024)|https://www.anthropic.com/news/model-context-protocol;;Especificación de MCP|https://modelcontextprotocol.io/specification/latest;;Crear un servidor MCP (guía oficial)|https://modelcontextprotocol.io/docs/develop/build-server;;OWASP Top 10 para aplicaciones LLM|https://genai.owasp.org/llm-top-10/
---

Si sigues las noticias de IA, habrás visto las siglas **MCP** junto a palabras como "conectores", "integraciones" y "agentes". MCP significa **Model Context Protocol** (protocolo de contexto de modelos). Es un estándar abierto que Anthropic [presentó el 25 de noviembre de 2024](https://www.anthropic.com/news/model-context-protocol) para dar a las aplicaciones de IA una forma común de conectarse con herramientas y datos. Desde entonces, muchas otras empresas y proyectos de código abierto han incorporado su compatibilidad.

Esta guía explica **qué es MCP** sin jerga: qué problema resuelve, cómo encajan las piezas, los tres conceptos principales, la diferencia entre servidores locales y remotos y los hábitos de seguridad que necesitas antes de conectar nada.

## El problema que resuelve MCP

Un modelo de lenguaje por sí mismo solo puede trabajar con el texto que tú le das. Para ser útil en el trabajo real, a menudo necesita llegar al exterior: leer un archivo, consultar una base de datos, mirar un calendario, crear una incidencia. Antes de que existiera un estándar compartido, cada aplicación de IA necesitaba una integración a medida para cada herramienta. Si tienes cinco aplicaciones y diez herramientas, eso podría suponer hasta cincuenta conexiones distintas que construir y mantener.

MCP ofrece un "enchufe" común. Una herramienta se envuelve una sola vez como **servidor** MCP y cualquier aplicación de IA que hable MCP puede usarla. Una analogía popular es la del puerto universal: en lugar de un cable diferente para cada dispositivo, usas un único conector estándar.

## La arquitectura básica

MCP tiene tres papeles:

- **Host o aplicación cliente**: la aplicación de IA que usas, como un asistente de chat, una herramienta de programación o un marco de trabajo para agentes. Contiene un **cliente** MCP que se comunica con los servidores.
- **Servidor**: un programa pequeño que expone capacidades de alguna herramienta o fuente de datos, como un sistema de archivos, una base de datos, un calendario o un gestor de proyectos.
- **El modelo**: decide, a partir de tu petición, si usa lo que ofrecen los servidores.

El flujo es este:

1. Conectas (configuras) un servidor en tu aplicación de IA.
2. La aplicación le pregunta al servidor qué ofrece.
3. Cuando haces una petición, el modelo puede elegir llamar a una capacidad.
4. La aplicación envía esa llamada al servidor y devuelve el resultado al modelo.
5. El modelo usa el resultado para responderte.

Muchas aplicaciones te piden que apruebes una llamada antes de ejecutarla. Mantén activado ese paso de aprobación hasta que entiendas del todo lo que hace un servidor.

## Los tres conceptos fundamentales

Los servidores MCP pueden ofrecer tres tipos de cosas:

| Concepto | Qué es | Ejemplo sencillo |
| --- | --- | --- |
| **Herramientas** (tools) | Acciones que el modelo puede pedir que se ejecuten | "Crear un evento de calendario", "ejecutar una consulta a una base de datos" |
| **Recursos** (resources) | Datos que la aplicación puede leer como contexto | Un archivo, un documento, un registro de una base de datos |
| **Prompts** | Plantillas de prompt reutilizables que el usuario puede elegir | "Resume este informe con un formato estándar" |

Una regla práctica: **las herramientas hacen cosas, los recursos aportan información y los prompts ofrecen puntos de partida.** Un mismo servidor puede ofrecer solo uno de ellos o los tres. No todas las aplicaciones de IA admiten todos los conceptos, así que consulta la documentación de la que uses.

## Servidores locales frente a remotos

Los servidores pueden ejecutarse en dos lugares:

- **Los servidores locales** se ejecutan en tu propio ordenador, a menudo iniciados por tu aplicación de IA. Son prácticos para trabajar con tus archivos o con herramientas locales. Pueden tener acceso a todo lo que alcance tu cuenta de usuario, así que ten cuidado con lo que se les permite tocar.
- **Los servidores remotos** se ejecutan en internet y suelen estar a cargo de un proveedor de servicios. Te conectas a través de la red, a menudo con un inicio de sesión o una pantalla de permisos. Son cómodos para los servicios en línea, pero confías a ese proveedor tus peticiones y tus datos.

Ninguno es automáticamente más seguro. La pregunta correcta es: ¿quién escribió este servidor, a qué puede acceder y qué hace con mis datos?

## ¿Qué puedes hacer con MCP?

Algunos ejemplos cotidianos de lo que podría hacer un asistente con MCP, según los servidores que conectes:

- leer y resumir archivos de una carpeta elegida
- consultar información en un sitio de documentación
- consultar una base de datos en modo de solo lectura
- crear o actualizar tareas en una herramienta de proyectos
- ayudar a un asistente de programación a inspeccionar un repositorio

MCP es una de las formas en que un [agente de IA](@guide:agents) obtiene sus manos y sus ojos. Herramientas como [Claude Code](@guide:claude-code) pueden usar servidores MCP para ampliar lo que son capaces de hacer. También complementa al [RAG](@guide:rag): un servidor puede ser el puente por el que un asistente recupera datos relevantes.

## Seguridad: la parte que no debes saltarte

Dar a una IA acceso a herramientas significa darle la capacidad de actuar, así que aplica la misma cautela que tendrías con cualquier software que accede a tus cuentas.

### Aplica el mínimo privilegio

Da a cada servidor el menor acceso que necesite. Prefiere el acceso de solo lectura siempre que sea posible. Limita un servidor de archivos a una carpeta, no a todo tu disco. Usa cuentas o tokens con permisos reducidos y evita conectar una cuenta de administrador principal.

### Confía solo en los servidores en los que confías

Un servidor es código que puede ejecutarse en tu equipo o manejar tus datos. Instala servidores solo de fuentes que reconozcas, lee los permisos que solicitan y consulta la documentación vigente del proyecto. Desconfía de los paquetes desconocidos con un nombre llamativo.

### Cuidado con la inyección de prompts

El texto que lee el modelo puede contener instrucciones ocultas, por ejemplo en una página web, un correo o un documento. Esto se llama **inyección de prompts** (prompt injection). Si un asistente lee contenido no confiable y además tiene herramientas potentes, un atacante podría intentar engañarlo para que las use mal. Reduce el riesgo así:

- mantén activadas las solicitudes de aprobación para las acciones sensibles
- no combines contenido no confiable con acceso a datos privados y con la capacidad de enviarlos al exterior
- revisa lo que el asistente piensa hacer antes de permitirlo

### Protege los secretos

Mantén las claves y los tokens fuera de los prompts y de los documentos compartidos. Usa las opciones de configuración segura que ofrezcan la aplicación o el servidor y revoca los accesos que ya no uses.

### Mantén el orden

Desactiva los servidores que no estés usando, revisa de vez en cuando tu lista de conexiones y consulta la documentación vigente del proveedor por si hay actualizaciones y avisos de seguridad.

## Una forma segura de empezar

1. Elige un caso de uso de bajo riesgo, como leer una carpeta de notas no sensibles.
2. Escoge un servidor de una fuente que reconozcas y lee su documentación.
3. Concede acceso de solo lectura y con un alcance limitado.
4. Mantén activada la aprobación manual.
5. Prueba con datos inofensivos y observa lo que el asistente pide hacer.
6. Amplía paso a paso, solo si te sientes cómodo.

## Para ir más a fondo: un servidor mínimo, el modelo de amenazas y una lista de comprobación

MCP es la fontanería; los [agentes de IA](@guide:agents) son quienes la usan. Esta es la forma útil más corta (para los hábitos generales, mira [usar la IA de forma segura](@guide:safety); y si te preocupa que el asistente invente datos, las [alucinaciones](@guide:hallucination)).

### Un servidor mínimo (Python, stdio)

La [guía oficial de inicio](https://modelcontextprotocol.io/docs/develop/build-server) instala `mcp[cli]` con `uv`, pide Python 3.10 o superior e indica usar el SDK de Python 2.0.0 o superior. Los nombres de las clases del SDK han cambiado entre versiones, así que **revisa la documentación vigente** antes de copiar.

```python
# Esbozo basado en la guía oficial. Los nombres entre comillas son marcadores.
from mcp.server import MCPServer

mcp = MCPServer("notes-demo")          # nombre del servidor que ve el cliente

@mcp.tool()
async def word_count(text: str) -> str:
    """Cuenta las palabras de un texto."""   # el modelo lee esta descripción
    return str(len(text.split()))

if __name__ == "__main__":
    mcp.run(transport="stdio")          # servidor local que lanza la app de IA
```

La guía advierte de que un servidor stdio nunca debe escribir en la salida estándar (o sea, nada de `print()`), porque eso corrompe los mensajes JSON-RPC. Escribe los registros en stderr.

### Amenazas y mitigaciones

Los [principios de seguridad](https://modelcontextprotocol.io/specification/latest) de la especificación dicen que los usuarios deben dar su consentimiento antes de que se compartan datos o se invoque una herramienta, que las herramientas representan ejecución arbitraria de código y que las descripciones de herramientas deben tratarse como no fiables salvo que el servidor sea de confianza. El protocolo no puede imponerlo, así que tienen que hacerlo el host y tú.

| Riesgo | Ejemplo | Mitigación |
| --- | --- | --- |
| Alcance demasiado amplio | Un servidor de archivos apuntando a todo tu disco | Una sola carpeta, solo lectura |
| Texto de herramienta no fiable | Una descripción o un resultado con instrucciones ocultas | Solo fuentes de confianza, aprobaciones activadas |
| Inyección de prompts por el contenido | Una página web que lee el asistente | No combines entrada no fiable, datos privados y herramientas que envían al exterior |
| Exceso de autonomía | Una herramienta que puede borrar o pagar | Separa herramientas de lectura y de escritura y exige confirmación |
| Secretos filtrados | Un token en una configuración que compartes | Variables de entorno, tokens estrechos y de corta duración |

Esto se corresponde con entradas como Prompt Injection y Excessive Agency del [OWASP Top 10 para aplicaciones LLM](https://genai.owasp.org/llm-top-10/).

### Lista de comprobación antes de instalar

1. ¿Quién lo mantiene y puedes leer el código fuente?
2. ¿Qué permisos o ámbitos pide exactamente?
3. ¿Se ejecuta en local con tus derechos de usuario, o en remoto con tus datos saliendo de la máquina?
4. ¿Puedes empezar con una cuenta desechable y acceso de solo lectura?
5. ¿Sabes cómo quitarlo y revocar su token?

**Cuándo este consejo NO aplica:** si solo usas los conectores integrados de una aplicación alojada con una política gestionada por un administrador, buena parte de esto ya está resuelto, aunque la idea del mínimo privilegio sigue valiendo. Y para una tarea puntual, un script o una llamada a una API puede ser más simple que MCP.

## Conclusiones clave

- MCP es un estándar abierto, presentado por Anthropic a finales de 2024, para conectar aplicaciones de IA (clientes) con herramientas y datos (servidores).
- Sustituye muchas integraciones a medida por una forma común de conectar.
- Los servidores pueden ofrecer herramientas (acciones), recursos (datos) y prompts (plantillas).
- Los servidores locales se ejecutan en tu equipo y los remotos, en línea. Ninguno es seguro de forma automática.
- Aplica el mínimo privilegio, confía solo en los servidores en los que confías, vigila la inyección de prompts y mantén activadas las aprobaciones.

## Preguntas frecuentes

### ¿MCP es solo para Claude?

No. Lo presentó Anthropic, pero es un estándar abierto y otras aplicaciones y herramientas de IA pueden admitirlo. Consulta la documentación de cada aplicación para saber qué admite.

### ¿Necesito saber programar para usar MCP?

No siempre. Muchas aplicaciones permiten añadir servidores ya hechos desde los ajustes. Construir tu propio servidor sí requiere conocimientos de programación.

### ¿Cuál es la diferencia entre MCP y una API?

Una API es una interfaz específica de un servicio. MCP es un protocolo común que permite a las aplicaciones de IA descubrir y usar de forma coherente las capacidades de muchos servidores, y un servidor suele envolver una API por debajo.

### ¿Es seguro MCP?

El protocolo es una forma de conectar cosas, así que la seguridad depende de los servidores que elijas, de los permisos que concedas y de tu configuración. Aplica el mínimo privilegio y mantén activadas las aprobaciones.

### ¿Qué es la inyección de prompts?

Es cuando el texto que lee la IA, como una página web o un correo, contiene instrucciones que intentan hacer que la IA haga algo que tú no pediste. Es una buena razón para tener cuidado con las herramientas potentes y el contenido no confiable.
