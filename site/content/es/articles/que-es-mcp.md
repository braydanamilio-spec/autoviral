---
id: mcp
title: Qué es MCP (Model Context Protocol): guía para empezar
description: MCP es un estándar abierto para conectar apps de IA con herramientas y datos. Aprende qué son clientes, servidores, recursos y la seguridad básica.
date: 2026-11-29
order: 12
related: agents, claude-code, rag
value: Un servidor MCP mínimo listo para copiar y pegar, una tabla de amenazas y mitigaciones basada en los principios de seguridad de la propia especificación y una lista de verificación previa a instalar servidores de terceros.
verified: 2026-12-02
sources: Presentación del Model Context Protocol (Anthropic, 25 nov 2024)|https://www.anthropic.com/news/model-context-protocol;;Especificación de MCP|https://modelcontextprotocol.io/specification/latest;;Crear un servidor MCP (guía oficial)|https://modelcontextprotocol.io/docs/develop/build-server;;OWASP Top 10 para aplicaciones LLM|https://genai.owasp.org/llm-top-10/
format: explainer-deep
opening: mistake

---

El error más común al empezar con MCP suele ser este: encuentras un servidor de archivos, lo apuntas a toda tu carpeta personal, desactivas los avisos de aprobación «para ahorrar clics» y le pides al asistente que «ordene un poco». Nada en el protocolo te lo impidió, porque MCP es fontanería, no un sistema de seguridad. Para evitar ese error necesitas una imagen clara de qué es MCP y dónde encaja cada pieza. Eso es lo que construye esta guía, partiendo de una analogía y terminando en los detalles del cable.

**MCP** significa **Model Context Protocol** (protocolo de contexto de modelos). Es un estándar abierto que Anthropic [presentó el 25 de noviembre de 2024](https://www.anthropic.com/news/model-context-protocol) para dar a las aplicaciones de IA una forma común de conectarse con herramientas y datos. Desde entonces, muchas otras empresas y proyectos de código abierto han incorporado su compatibilidad.

## Una analogía: el puerto universal

Antes de existir un estándar compartido, cada aplicación de IA necesitaba una integración a medida para cada herramienta. Con cinco aplicaciones y diez herramientas, eso podían ser hasta cincuenta conexiones que construir y mantener. Piensa en un portátil con una toma distinta para cada aparato que tienes. MCP es el puerto único y estándar: envuelves una herramienta una vez como servidor MCP y cualquier aplicación que hable MCP puede enchufarse. La [especificación](https://modelcontextprotocol.io/specification/latest) indica que los mensajes son JSON-RPC 2.0 y que el diseño se inspiró en el Language Server Protocol.

La analogía tiene un límite que conviene recordar: un puerto mueve datos y nada más. No decide si el aparato del otro extremo es de fiar.

## El esquema en palabras

```
  TÚ
   |  preguntas, apruebas o rechazas
   v
+--------------------------+        +-------------------+
| ANFITRIÓN (la app de IA) |        | MODELO            |
|  +--------------------+  | <----> | decide si usar    |
|  | CLIENTE MCP        |  |        | una herramienta   |
|  +---------+----------+  |        +-------------------+
+------------|-------------+
             |  mensajes JSON-RPC 2.0
             |  (local: stdio  |  remoto: red)
             v
+--------------------------+
| SERVIDOR MCP             |   expone: herramientas / recursos / prompts
|  envuelve un sistema de  |
|  archivos, una base de   |
|  datos, un calendario... |
+--------------------------+
```

El flujo tiene cinco pasos. Configuras un servidor en tu aplicación de IA. La aplicación le pregunta qué ofrece. Cuando haces una petición, el modelo puede elegir llamar a una capacidad. La aplicación envía esa llamada al servidor y devuelve el resultado al modelo. El modelo usa el resultado para responderte. Muchas aplicaciones te piden aprobar una llamada antes de ejecutarla: déjalo activado hasta que entiendas bien el servidor.

## Dentro de la caja: las tres cosas que ofrece un servidor

| Concepto | Qué es | Quién lo controla | Ejemplo sencillo |
| --- | --- | --- | --- |
| **Herramientas (tools)** | Acciones que el modelo puede pedir ejecutar | El modelo propone, tú apruebas | «Crear un evento de calendario», «ejecutar una consulta a una base de datos» |
| **Recursos (resources)** | Datos que la aplicación puede leer como contexto | La aplicación o el usuario los selecciona | Un archivo, un documento, un registro de base de datos |
| **Prompts** | Plantillas de prompt reutilizables | El usuario elige una | «Resume este informe con un formato estándar» |

Regla práctica: **las herramientas hacen cosas, los recursos aportan información y los prompts aportan puntos de partida.** Un servidor puede ofrecer una sola de las tres o todas, y no todas las aplicaciones admiten todos los conceptos, así que consulta la documentación de la que uses.

Los servidores también se ejecutan en dos lugares. Los **servidores locales** corren en tu propio ordenador, a menudo lanzados por tu aplicación, y pueden alcanzar lo que alcance tu cuenta de usuario. Los **servidores remotos** corren en internet, normalmente operados por un proveedor, de modo que confías a ese proveedor tus peticiones y tus datos. Ninguno es automáticamente más seguro. Pregunta: ¿quién escribió este servidor, a qué puede acceder y qué hace con mis datos? En la práctica, MCP es una de las formas en que un [agente de IA](@guide:agents) obtiene manos y ojos, herramientas como [Claude Code](@guide:claude-code) pueden usar servidores para ampliar lo que hacen, y un servidor puede ser el puente por el que un asistente recupera datos, algo que complementa al [RAG](@guide:rag).

## Un servidor mínimo (Python, stdio)

La [guía oficial](https://modelcontextprotocol.io/docs/develop/build-server) instala `mcp[cli]` con `uv`, requiere Python 3.10 o superior e indica usar el SDK de Python 2.0.0 o superior. Los nombres de clase del SDK han cambiado entre versiones, así que **consulta la documentación vigente** antes de copiar.

```python
# Esbozo basado en la guía oficial. Los nombres entre comillas son marcadores.
from mcp.server import MCPServer

mcp = MCPServer("notas-demo")          # nombre del servidor que ve el cliente

@mcp.tool()
async def contar_palabras(text: str) -> str:
    """Cuenta las palabras de un texto."""   # el modelo lee esta descripción
    return str(len(text.split()))

if __name__ == "__main__":
    mcp.run(transport="stdio")          # servidor local lanzado por la app de IA
```

Dos detalles muestran cómo encajan las piezas. El docstring se convierte en la descripción de la herramienta que lee el modelo, y por eso la especificación trata las descripciones como entrada no fiable procedente de servidores no fiables. Y la guía advierte de que un servidor stdio nunca debe escribir en stdout (nada de `print()`), porque corrompe los mensajes JSON-RPC. Registra en stderr. Cada descripción de herramienta ocupa espacio en la [ventana de contexto](@guide:context) y gasta [tokens](@guide:tokens), así que conviene exponer pocas y bien descritas. Para una construcción completa, sigue la [guía oficial para crear un servidor MCP](https://modelcontextprotocol.io/docs/develop/build-server) paso a paso.

## Donde la analogía se rompe: seguridad por dentro

Los [principios de seguridad](https://modelcontextprotocol.io/specification/latest) de la especificación dicen que los usuarios deben dar su consentimiento antes de que se compartan datos o se invoque cualquier herramienta, que las herramientas representan ejecución arbitraria de código y que las descripciones de herramientas deben tratarse como no fiables salvo que el servidor sea de confianza. El protocolo no puede imponerlo, así que deben hacerlo la aplicación anfitriona y tú. Los hábitos generales están en [usar la IA de forma segura](@guide:safety).

| Riesgo | Ejemplo | Mitigación |
| --- | --- | --- |
| Alcance excesivo | Servidor de archivos apuntando a todo tu disco | Una sola carpeta, solo lectura |
| Texto de herramienta no fiable | Una descripción o resultado con instrucciones ocultas | Solo fuentes de confianza y aprobaciones activadas |
| Inyección de prompts por el contenido | Una página web que lee el asistente | No combines entrada no fiable, datos privados y herramientas que envían al exterior |
| Exceso de autonomía | Una herramienta que puede borrar o pagar | Separa herramientas de lectura y escritura, exige confirmación |
| Secretos filtrados | Un token en una configuración que compartes | Variables de entorno, tokens estrechos y de corta vida |

La **inyección de prompts** es texto que el modelo lee, en una página web, un correo o un documento, y que contiene instrucciones que intentan hacerle hacer algo que no pediste. Estos riesgos se corresponden con entradas como Prompt Injection y Excessive Agency del [OWASP Top 10 para aplicaciones LLM](https://genai.owasp.org/llm-top-10/).

Antes de instalar un servidor de terceros, responde cinco preguntas: quién lo mantiene y si puedes leer el código fuente; qué permisos o ámbitos pide exactamente; si corre en local con tus derechos de usuario o en remoto con tus datos saliendo de la máquina; si puedes empezar con una cuenta desechable y acceso de solo lectura; y si sabes cómo quitarlo y revocar su token. Después empieza poco a poco: un caso de uso de bajo riesgo, como una carpeta de notas no sensibles, acceso de solo lectura, aprobación manual activada, datos de prueba inofensivos, y amplía paso a paso.

**Cuándo esto no se aplica:** si solo usas los conectores integrados de una aplicación alojada con una política gestionada por un administrador, buena parte de esto ya está resuelto, aunque la idea de mínimo privilegio sigue valiendo. Y para una tarea puntual, un script normal o una llamada a una API pueden ser más simples que MCP.

¿Piensas darle herramientas a un asistente? Descarga nuestra [lista gratuita de diseño de agentes](@res:agents) y repasa objetivo, herramientas, límites y puntos de revisión antes de conectar nada.

## Ideas clave

- MCP es un estándar abierto, presentado por Anthropic en noviembre de 2024, para conectar aplicaciones de IA (clientes) con herramientas y datos (servidores).
- Sustituye muchas integraciones a medida por una forma común de conectar.
- Los servidores pueden ofrecer herramientas (acciones), recursos (datos) y prompts (plantillas).
- Los servidores locales corren en tu máquina; los remotos, en línea. Ninguno es seguro por sí mismo.
- Aplica mínimo privilegio, confía solo en servidores de confianza, vigila la inyección de prompts y mantén las aprobaciones activadas.

## Fuentes

**Última verificación: 2026-12-02.**

- [Introducing the Model Context Protocol, Anthropic, 25 Nov 2024](https://www.anthropic.com/news/model-context-protocol)
- [MCP specification](https://modelcontextprotocol.io/specification/latest)
- [Build an MCP server, official quickstart](https://modelcontextprotocol.io/docs/develop/build-server)
- [OWASP Top 10 for LLM Applications](https://genai.owasp.org/llm-top-10/)

## Preguntas frecuentes

### ¿MCP es solo para Claude?

No. Lo presentó Anthropic, pero es un estándar abierto y otras aplicaciones y herramientas de IA pueden admitirlo. Consulta la documentación de cada aplicación para ver qué soporta.

### ¿Necesito programar para usar MCP?

No siempre. Muchas aplicaciones permiten añadir servidores ya hechos desde los ajustes. Crear tu propio servidor sí exige saber programar.

### ¿Cuál es la diferencia entre MCP y una API?

Una API es una interfaz específica de un servicio. MCP es un protocolo común que permite a las aplicaciones de IA descubrir y usar las capacidades de muchos servidores de forma coherente, y un servidor suele envolver una API por debajo.

### ¿MCP es seguro?

El protocolo es una forma de conectar cosas, así que la seguridad depende de los servidores que elijas, de los permisos que concedas y de tus ajustes. Aplica el mínimo privilegio y mantén las aprobaciones activadas.

### ¿Qué es la inyección de prompts?

Es cuando el texto que lee la IA, como una página web o un correo, contiene instrucciones que intentan que la IA haga algo que no pediste. Es una buena razón para tener cuidado con las herramientas potentes y el contenido no fiable.
