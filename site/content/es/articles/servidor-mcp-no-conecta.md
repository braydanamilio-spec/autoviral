---
id: mcp-config-errors
title: El servidor MCP no conecta: arregla el JSON de config
description: ¿El servidor MCP no conecta? Revisa la ruta del archivo, los campos JSON y los registros, y ejecuta un verificador en Python sobre tu configuración.
order: 206
category: agents-tools
tags: MCP|solución de problemas|Claude Code
tagkeys: mcp|ai-agent
flow: Lee el estado>Encuentra el archivo correcto>Revisa el JSON>Ejecuta el comando>Lee los registros
glance: Primera comprobación=claude mcp list|Trampa clásica=url sin type|Tras editar=reinicia el cliente
anchors: el servidor MCP no conecta|MCP failed to connect|configuración mcp json|claude_desktop_config.json
sources: MCP: Connect to local servers|https://modelcontextprotocol.io/docs/develop/connect-local-servers;;MCP: Debugging|https://modelcontextprotocol.io/docs/tools/debugging;;MCP Inspector|https://modelcontextprotocol.io/docs/tools/inspector;;Claude Code: MCP quickstart and troubleshooting|https://code.claude.com/docs/en/mcp-quickstart;;Claude Code: MCP reference|https://code.claude.com/docs/en/mcp
related: mcp, mcp-server-tutorial, claude-code, prompt-injection
level: Intermedio
value: Un verificador en Python de la biblioteca estándar para archivos de configuración MCP que nunca imprime tus valores, con un ejemplo roto ejecutable y una tabla de síntomas.
format: troubleshooting
opening: mistake
date: 2027-01-25
publish_at: 2027-01-25T11:00
verified: 2026-12-05
code_test: run
approved: 2026-12-05 owner standing rule 2026-12-04: web articles publish when QA passes; translation reviewed by a separate AI agent (owner decision 2026-12-05 relayed by coordinating session: no native review)
---

Si tu servidor MCP no conecta, el error suele estar en uno de cuatro sitios: **el archivo de configuración equivocado, un JSON roto o un campo erróneo, un comando de arranque que falla, o un cliente que no reiniciaste**. Revísalos en ese orden. En Claude Code, empieza con `claude mcp list`. En Claude Desktop, abre la configuración desde Settings, Developer, Edit Config y después lee los registros.

Esta página trata solo de la reparación. Para el concepto, lee [qué es MCP](@guide:mcp). Para construir un servidor desde cero, sigue el [tutorial de servidor MCP](@guide:mcp-server-tutorial).

## Primero identifica el síntoma

| Lo que ves | Causa probable | Primera acción |
| --- | --- | --- |
| Claude Code no muestra servidores MCP | Carpeta, ámbito o archivo equivocado | Consulta la tabla de archivos de abajo |
| `Failed to connect` | El comando falla o la URL no responde | `claude mcp get <name>`, y luego ejecuta tú el comando |
| `Pending approval` | Servidor de proyecto aún sin aprobar | Ejecuta `claude` y aprueba |
| `has a "url" but no "type"` | Entrada remota sin tipo | Añade `"type": "http"` (o `sse`, `ws`) |
| Tiempo de espera agotado al arrancar | Primera ejecución lenta, por ejemplo la descarga de un paquete | Reintenta, o sube `MCP_TIMEOUT` |
| Conectado, pero sin herramientas | A menudo falta una variable de entorno | Lee la documentación del servidor y rellena `env` |
| Falta el servidor en Claude Desktop | Sintaxis JSON, ruta mala, sin reinicio completo | Revisa la sintaxis, cierra del todo, lee los registros |

Las filas de Claude Code siguen su [guía de solución de problemas](https://code.claude.com/docs/en/mcp-quickstart). Los estados y mensajes cambian entre versiones, así que actualiza primero si los tuyos se ven distintos.

## ¿Estás editando el archivo correcto?

| Cliente y ámbito | Archivo |
| --- | --- |
| Claude Desktop, macOS | `~/Library/Application Support/Claude/claude_desktop_config.json` |
| Claude Desktop, Windows | `%APPDATA%\Claude\claude_desktop_config.json` |
| Claude Desktop, Linux | `~/.config/Claude/claude_desktop_config.json` |
| Claude Code, local (por defecto) | `~/.claude.json`, dentro de la entrada del proyecto |
| Claude Code, proyecto | `.mcp.json` en la raíz del proyecto |
| Claude Code, usuario | `~/.claude.json`, `mcpServers` en el nivel superior |

Claude Desktop y Claude Code no comparten estos archivos. La documentación de Claude Code también enumera rutas que **no** lee, entre ellas `~/.claude/mcp.json` y `~/.claude/.mcp.json`. Un servidor de ámbito local pertenece al proyecto donde lo añadiste, así que parece desaparecer en otra carpeta. Vuelve a añadirlo allí o usa `--scope user`.

¿Eres nuevo en la herramienta? Mira la [primera sesión con Claude Code](@guide:claude-code). Ten en cuenta que [CLAUDE.md](@guide:claude-md-project-setup) guarda instrucciones, no definiciones de servidores.

## Cómo es un archivo correcto

Este `.mcp.json`, tomado de la guía de inicio oficial, tiene un servidor remoto y uno local:

```json
{
  "mcpServers": {
    "claude-code-docs": {
      "type": "http",
      "url": "https://code.claude.com/docs/mcp"
    },
    "playwright": {
      "type": "stdio",
      "command": "npx",
      "args": ["-y", "@playwright/mcp@latest"]
    }
  }
}
```

Las entradas remotas necesitan `type` y `url`. Las locales (stdio) necesitan `command`, normalmente con `args`, y opcionalmente `env`. Claude Code lee una entrada sin `type` como stdio, y por eso falla una `url` sola. La guía oficial de Claude Desktop muestra entradas locales con `command` y `args`, así que no des por hecho que una entrada remota copiada de Claude Code funcione allí.

Errores típicos que buscar:

- Una coma tras el último elemento, o comentarios. El JSON estándar no permite ninguno de los dos.
- Barras invertidas simples en rutas de Windows. Escribe `C:\\Users\\name\\data` dentro del JSON.
- Toda la línea de comandos en `command`. Pon ahí el programa y cada argumento en `args`.
- Rutas relativas como `./data`. La [guía de depuración](https://modelcontextprotocol.io/docs/tools/debugging) advierte de que el directorio de trabajo puede no estar definido, así que usa rutas absolutas.
- La misma clave dos veces. El analizador de Python conserva solo la última, y otros analizadores pueden hacer lo mismo en silencio.

¿Prefieres no escribir el JSON a mano? El [generador de configuración MCP](/es/apps/mcp-config-generator/) arma el bloque para tu cliente.

## Ejecuta el script de diagnóstico

Guarda esto como `mcp_check.py`. Usa solo la biblioteca estándar, se ejecuta en tu máquina, no abre ninguna conexión de red y no arranca ningún servidor. Informa de nombres de campos, nombres de servidores y números de línea, nunca de los valores.

```python
import json, os, re, sys

TYPES = {"stdio", "http", "streamable-http", "sse", "ws"}
VAR = re.compile(r"\$\{([A-Za-z_][A-Za-z0-9_]*)(:-[^}]*)?\}")

def check(text, client="code", env=None):
    """client: 'code' (.mcp.json) or 'desktop'. Never returns config values."""
    env = os.environ if env is None else env
    out, dups = [], []

    def pairs(items):
        seen = {}
        for key, value in items:
            if key in seen:
                dups.append(key)
            seen[key] = value
        return seen

    try:
        data = json.loads(text, object_pairs_hook=pairs)
    except json.JSONDecodeError as e:
        return [f"ERROR json: line {e.lineno} column {e.colno}: {e.msg}"]
    out += [f"ERROR duplicate key '{k}': only the last one survives" for k in dups]
    servers = data.get("mcpServers") if isinstance(data, dict) else None
    if not isinstance(servers, dict):
        return out + ["ERROR top level: no 'mcpServers' object"]
    for name, s in servers.items():
        def add(level, msg):
            out.append(f"{level} {name}: {msg}")
        if not isinstance(s, dict):
            add("ERROR", "entry is not an object")
            continue
        kind = s.get("type")
        if kind is not None and (not isinstance(kind, str) or kind not in TYPES):
            add("ERROR", "unknown 'type'")
        if "url" in s and kind in (None, "stdio"):
            add("ERROR", "has 'url' but 'type' is missing or stdio")
        elif kind in (None, "stdio"):
            cmd = s.get("command")
            if not isinstance(cmd, str) or not cmd.strip():
                add("ERROR", "stdio server needs a 'command' string")
            elif " " in cmd and not os.path.isabs(cmd):
                add("WARN", "'command' contains spaces: move arguments into 'args'")
        elif not isinstance(s.get("url"), str) or not s["url"].strip():
            add("ERROR", "remote server needs 'url'")
        args = s.get("args", [])
        if not isinstance(args, list) or not all(isinstance(a, str) for a in args):
            add("ERROR", "'args' must be a list of strings")
            args = []
        envmap = s.get("env", {})
        if not isinstance(envmap, dict) or not all(isinstance(v, str) for v in envmap.values()):
            add("ERROR", "'env' must map names to strings")
            envmap = {}
        headers = s.get("headers", {})
        headers = headers if isinstance(headers, dict) else {}
        fields = [("command", s.get("command")), ("url", s.get("url"))]
        fields += [(f"args[{i}]", a) for i, a in enumerate(args)]
        fields += [(f"env.{k}", v) for k, v in envmap.items()]
        fields += [(f"headers.{k}", v) for k, v in headers.items()]
        for field, value in fields:
            if not isinstance(value, str):
                continue
            if value != value.strip():
                add("WARN", f"{field} has leading or trailing whitespace")
            if field.startswith(("command", "args")) and value.startswith(("./", "../", "~", ".\\")):
                add("WARN", f"{field} is not an absolute path")
            for var, default in VAR.findall(value):
                if client == "desktop":
                    add("WARN", f"{field} uses ${{{var}}}: expansion is documented for Claude Code")
                elif not default and var not in env:
                    add("WARN", f"{field}: variable {var} is not set and has no default")
    return out

SAMPLE = r"""{
  "mcpServers": {
    "files": {"command": "npx -y some-server", "args": "./data"},
    "remote": {"url": "https://example.com/mcp"},
    "db": {"type": "stdio", "command": "node", "args": ["./server.js"],
           "env": {"TOKEN": "${DEMO_TOKEN}"}}
  }
}"""

def selftest():
    found = check(SAMPLE, env={})
    for line in found:
        print(line)
    assert len(found) == 5, found
    assert sum(x.startswith("ERROR") for x in found) == 2
    assert check('{"mcpServers": {},}')[0].startswith("ERROR json: line 1")
    assert "duplicate" in check('{"mcpServers": {}, "mcpServers": {}}')[0]
    good = '{"mcpServers": {"a": {"type": "http", "url": "https://example.com/mcp"}}}'
    assert check(good) == []
    secret = '{"mcpServers": {"a": {"command": "x", "env": {"K": " s3cr3t "}}}}'
    assert "s3cr3t" not in " ".join(check(secret))
    print("self-test passed")

if __name__ == "__main__":
    if len(sys.argv) < 2:
        selftest()
    else:
        with open(sys.argv[1], encoding="utf-8-sig") as f:
            result = check(f.read(), sys.argv[2] if len(sys.argv) > 2 else "code")
        print("\n".join(result) or "No problems found by these checks")
        sys.exit(1 if any(x.startswith("ERROR") for x in result) else 0)
```

Ejecuta primero `python3 mcp_check.py` sin argumentos. Prueba un ejemplo roto a propósito incluido en el script y debe terminar con `self-test passed`. Esta es la salida de esa ejecución:

```text
WARN files: 'command' contains spaces: move arguments into 'args'
ERROR files: 'args' must be a list of strings
ERROR remote: has 'url' but 'type' is missing or stdio
WARN db: args[0] is not an absolute path
WARN db: env.TOKEN: variable DEMO_TOKEN is not set and has no default
self-test passed
```

Dos errores y tres advertencias, a partir de tres entradas rotas. Después revisa tu propio archivo:

```bash
python3 mcp_check.py .mcp.json code
python3 mcp_check.py "$HOME/Library/Application Support/Claude/claude_desktop_config.json" desktop
```

El código de salida es 1 cuando hay un `ERROR`. Las líneas `WARN` son pistas que pueden ser falsas alarmas. Un resultado limpio significa que la forma parece correcta, **no** que el servidor funcione. El script no lee las entradas por proyecto anidadas dentro de `~/.claude.json`; para esas usa `claude mcp get <name>`.

No pegues tu configuración en un chat ni en una incidencia pública para pedir ayuda. Puede contener tokens. Comparte en su lugar las líneas del verificador.

## Prueba el propio comando de arranque

Copia `command` y `args` en una terminal. La [guía de servidores locales](https://modelcontextprotocol.io/docs/develop/connect-local-servers) propone exactamente esto. Un programa que arranca y luego espera entrada es buena señal. Un error suele decir qué falta, como Node.js. Ejecuta solo paquetes en los que confíes, porque corren con tus permisos.

Si funciona en la terminal pero no en el cliente, compara el entorno:

- Un servidor stdio hereda solo un conjunto limitado de variables de entorno. Pásale lo que necesita mediante `env`.
- Puede que el cliente no encuentre el programa. Ejecuta `which npx` (macOS, Linux) y usa la ruta completa en `command`.
- Comprueba que el comando que muestra `claude mcp get <name>` es el que querías. Al añadirlo desde la CLI, `--` debe separar las opciones de Claude del comando del servidor.

```bash
claude mcp add --env API_KEY=YOUR_KEY --transport stdio myserver -- npx -y your-server-package
```

`your-server-package` y `YOUR_KEY` son marcadores de posición. Para un servidor remoto, `curl -I` con su URL muestra si responde: `401` o `403` significa que debes autenticarte, mientras que `404` o `405` aún pueden significar que el servidor está en marcha, porque muchos endpoints solo aceptan POST. En PowerShell, usa `curl.exe`.

## Aplica el cambio y lee los registros

Claude Code lee `.mcp.json` al iniciar la sesión, así que sal y vuelve a empezar. Si alguna vez rechazaste un servidor de proyecto, ejecuta `claude mcp reset-project-choices`. En Claude Desktop, cierra la aplicación por completo; cerrar la ventana no basta.

Para un primer arranque lento en Claude Code, sube el límite de arranque (milisegundos):

```bash
MCP_TIMEOUT=60000 claude
```

Claude Desktop escribe aquí los registros de MCP:

```bash
# macOS
tail -n 20 -F ~/Library/Logs/Claude/mcp*.log
# Linux
tail -n 20 -F ~/.config/Claude/logs/mcp*.log
```

```powershell
# Windows
type "$env:AppData\Claude\logs\mcp*.log"
```

`mcp.log` guarda eventos y fallos de conexión. `mcp-server-NAME.log` guarda el stderr de ese servidor, que no son solo errores. Los registros pueden contener datos privados, así que léelos antes de compartirlos.

## Para ir más a fondo

**stdout pertenece al protocolo.** Un servidor stdio no debe escribir registros en stdout; un `print()` suelto puede alterar los mensajes. Registra en stderr.

**Prueba sin tu cliente.** [MCP Inspector](https://modelcontextprotocol.io/docs/tools/inspector) se conecta directamente a un servidor:

```bash
npx @modelcontextprotocol/inspector node /absolute/path/to/server.js
```

Cuando lo comprobamos, requería Node.js 22.23.4+, 24.22.1+ o 26.12.1+. Si Inspector conecta y tu cliente no, mira la configuración, el entorno y los registros del cliente. Si fallan los dos, mira el servidor. Su documentación también advierte de que puede almacenar secretos de `env`, así que lee antes esa nota.

**Variables en `.mcp.json`.** Claude Code expande `${VAR}` y `${VAR:-default}` en `command`, `args`, `env`, `url` y `headers`. Así un equipo puede versionar el archivo sin versionar tokens. Una variable sin definir y sin valor por defecto queda como texto literal y genera una advertencia. Consulta la [referencia de MCP](https://code.claude.com/docs/en/mcp).

**Conectado no es lo mismo que seguro.** Los resultados de las herramientas son texto que lee el modelo, así que revisa los riesgos de [inyección de prompts](@guide:prompt-injection) y los hábitos de [usar la IA con seguridad](@guide:safety) antes de dar a los [agentes](@guide:agents) permiso de escritura.

## Preguntas frecuentes

### ¿Por qué el servidor funciona en Claude Desktop pero no en Claude Code?

Leen archivos distintos. Añade el servidor también a Claude Code. En macOS o WSL, `claude mcp add-from-claude-desktop` puede importar entradas.

### ¿Por qué mis cambios no hacen nada?

Comprueba la ruta y reinicia el cliente. En Claude Code, ejecuta `claude mcp list` y busca una advertencia de análisis; las entradas mal formadas se omiten mientras las demás siguen cargando.

### ¿Una comprobación superada significa que el servidor conectará?

No. El script lee texto. Los problemas de credenciales, paquetes, red y protocolo requieren la prueba del comando, los registros o Inspector.

### ¿Dónde pongo las claves de API?

En `env`, para un archivo que solo tú puedas leer, o, en Claude Code, detrás de una referencia `${VAR}`, que es la opción para un `.mcp.json` compartido. Nunca versiones una clave real y revoca cualquier clave que hayas compartido por accidente.
