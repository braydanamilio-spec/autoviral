---
id: api-key-safety
title: Guardar claves de API seguras y actuar ante filtraciones
description: Guarda claves de API con seguridad: variables de entorno, archivos .env, revisiones en Git, rotación y respuesta a filtraciones, con un escáner en Python.
order: 211
category: workflows
tags: claves de API|seguridad de IA|Git
tagkeys: api-keys|ai-security
flow: Deja las claves fuera del código>Ignora .env>Revisa archivos e historial>Limita la clave>Rota o revoca
glance: Clave filtrada=primero revoca|.gitignore=solo archivos sin seguimiento|Compartir=nombres, nunca valores
anchors: guardar claves de API de forma segura|filtración de clave de API|archivo .env en git|rotar clave de API
sources: OWASP: hoja de referencia de gestión de secretos|https://cheatsheetseries.owasp.org/cheatsheets/Secrets_Management_Cheat_Sheet.html;;GitHub: eliminar datos sensibles|https://docs.github.com/en/authentication/keeping-your-account-and-data-secure/removing-sensitive-data-from-a-repository;;GitHub: acerca del escaneo de secretos|https://docs.github.com/en/code-security/secret-scanning/introduction/about-secret-scanning;;GitHub: acerca de la protección de envíos|https://docs.github.com/en/code-security/secret-scanning/introduction/about-push-protection;;Git: gitignore|https://git-scm.com/docs/gitignore;;Git: git log|https://git-scm.com/docs/git-log;;Python: os.environ|https://docs.python.org/3/library/os.html;;OpenAI Help: seguridad de las claves de API|https://help.openai.com/en/articles/5112595-best-practices-for-api-key-safety;;Claude Code: permisos|https://code.claude.com/docs/en/permissions
related: safety, claude-code, get-api-key, ai-on-phone, mcp-config-errors, claude-md-project-setup
level: Principiante
value: Un escáner con la biblioteca estándar que nunca imprime los valores encontrados, una secuencia de Git probada para un .env con seguimiento y un procedimiento ante filtraciones.
format: incident-runbook
opening: situation
date: 2027-01-29
publish_at: 2027-01-29T11:00
verified: 2026-12-05
code_test: run
approved: 2026-12-05 owner standing rule 2026-12-04: web articles publish when QA passes; translation reviewed by a separate AI agent (owner decision 2026-12-05 relayed by coordinating session: no native review)
---

Estás a punto de subir un proyecto y ves una clave de API metida en el código. Para guardar claves de API con seguridad, **mantenlas fuera del código fuente, léelas del entorno o de un gestor de secretos, no hagas nunca commit del archivo que las contiene y da a cada clave el menor poder posible**. Si una clave ya ha llegado a un commit, un chat o una captura de pantalla, revócala primero. La limpieza viene después.

Una clave de API funciona como una contraseña para un programa. Quien la tenga puede actuar en tu nombre, dentro de los permisos de esa clave. Eso puede significar cargos en tu cuenta o acceso a tus datos.

## Elige dónde vive la clave

| Dónde | Razonable para | Principal debilidad |
| --- | --- | --- |
| Escrita en el código fuente | Nada | Viaja con cada copia y cada commit |
| Variable de entorno | Scripts locales, servicios sencillos | Visible para el proceso y sus procesos hijos |
| Archivo `.env`, ignorado por Git | La máquina de un solo desarrollador | Un archivo de texto plano en el disco |
| Gestor de secretos | Equipos y producción | Más configuración y sus propias reglas de acceso |

Las variables de entorno son un avance respecto a escribir la clave en el código, no una caja fuerte. La [hoja de referencia de OWASP](https://cheatsheetseries.owasp.org/cheatsheets/Secrets_Management_Cheat_Sheet.html) advierte que pueden quedar expuestas en listados de procesos, procesos hijos, registros y volcados de memoria. En producción merece la pena usar un gestor de secretos dedicado.

## Usa una variable de entorno

En bash o zsh, esto lee la clave sin mostrarla y sin dejar su valor en el historial de comandos:

```bash
read -rs DEMO_API_KEY
export DEMO_API_KEY
```

Pega la clave después de la primera línea y pulsa Enter. La variable dura lo que dure esa sesión de la terminal. En PowerShell, `$env:DEMO_API_KEY = "YOUR_KEY_HERE"` hace lo mismo, pero tu historial puede conservar la línea.

En Python, léela y detente pronto si falta:

```text
import os
key = os.environ.get("DEMO_API_KEY")
if not key:
    raise SystemExit("Set DEMO_API_KEY first")
```

Python captura `os.environ` cuando arranca el intérprete, como explica la [documentación de os](https://docs.python.org/3/library/os.html). Una variable que definas después en otra ventana no aparecerá en un programa que ya está en marcha.

No imprimas la clave para comprobarla. Imprime si existe.

## Usa un archivo .env sin hacer commit de él

Un archivo `.env` es una lista de líneas `NAME=value`. La biblioteca estándar de Python no lo carga por ti. En una shell POSIX puedes cargar un archivo sencillo así:

```bash
set -a
. ./.env
set +a
```

La shell ejecuta ese archivo como código, así que carga solo un archivo que hayas escrito o revisado por completo. Pon entre comillas los valores que contengan espacios o símbolos de la shell.

Después, protégelo antes de tu primer commit:

```text
# .gitignore
.env
.env.*
!.env.example
```

Haz commit de un `.env.example` solo con nombres y valores falsos, como `DEMO_API_KEY=YOUR_KEY_HERE`. Tus compañeros sabrán qué variables necesitan y ningún secreto viaja.

### La trampa: un archivo que Git ya sigue

La [documentación de gitignore](https://git-scm.com/docs/gitignore) dice que los archivos que ya tienen seguimiento no se ven afectados. Añadir `.env` a `.gitignore` después no cambia nada. Compruébalo y arréglalo así:

```bash
git check-ignore -v .env
git rm --cached .env
git check-ignore -v .env
git log --all --oneline -- .env
```

Ejecutamos esto en un repositorio desechable con una clave falsa. La primera comprobación no imprimió nada, porque el archivo tenía seguimiento. Después de `git rm --cached`, la segunda comprobación imprimió la regla coincidente. El log seguía mostrando el commit antiguo. **Quitar el archivo del seguimiento no lo borra del historial.** Haz commit de la eliminación y trata como filtrada cualquier clave de ese historial si el repositorio se compartió alguna vez. Avisa antes a tus compañeros: cuando traigan ese commit, Git puede borrar su propia copia de `.env`, así que deberían hacer una copia de seguridad.

## Revisa tus archivos antes de hacer push

Este script usa solo la biblioteca estándar. Busca formas habituales de claves e informa del archivo, la línea y el tipo. Nunca imprime el texto coincidente. Guárdalo fuera de tu proyecto como `keyscan.py`.

```python
import os, re, sys, tempfile

# Rough shapes only. Add the prefixes your own providers use.
PATTERNS = [
    ("prefixed key", re.compile(r"\b(?:sk|pk|ghp|rk)[-_][A-Za-z0-9_-]{16,}")),
    ("assigned secret", re.compile(
        r"(?i)(?:api[_-]?key|secret|token|password)\w*[\"']?\s*[=:]\s*[\"']?(?!YOUR|<|\$|os\.)[A-Za-z0-9_\-]{12,}")),
]
SKIP_DIRS = {".git", "node_modules", ".venv", "venv", "__pycache__"}

def scan_text(text):
    """Return (line number, kind). The matched value is never returned."""
    hits = []
    for number, line in enumerate(text.splitlines(), 1):
        for kind, pattern in PATTERNS:
            if pattern.search(line):
                hits.append((number, kind))
                break
    return hits

def scan_folder(root):
    for folder, dirs, files in os.walk(root):
        dirs[:] = [d for d in dirs if d not in SKIP_DIRS]
        for name in sorted(files):
            if name == ".env" or name.startswith(".env."):
                if name != ".env.example":
                    continue  # real secrets belong here; keep it out of Git instead
            path = os.path.join(folder, name)
            if not os.path.isfile(path) or os.path.getsize(path) > 1_000_000:
                continue
            with open(path, encoding="utf-8", errors="ignore") as f:
                for number, kind in scan_text(f.read()):
                    yield os.path.relpath(path, root), number, kind

def env_is_ignored(root):
    """Simple check of the top .gitignore; `git check-ignore -v .env` is the real test."""
    try:
        with open(os.path.join(root, ".gitignore"), encoding="utf-8") as f:
            lines = {line.strip() for line in f}
    except FileNotFoundError:
        return False
    ignore = {".env", "/.env", ".env*", "*.env"}  # ".env.*" alone does not match ".env"
    undo = {"!.env", "!/.env", "!.env*", "!*.env"}
    return bool(lines & ignore) and not lines & undo

def require_key(name, env=None):
    env = os.environ if env is None else env
    value = env.get(name, "").strip()
    if not value:
        raise SystemExit(f"Set {name} first. It is not in this process's environment.")
    return value

def selftest():
    fake = "sk-FAKE-not-a-real-key-000000"  # obviously fake, for testing only
    with tempfile.TemporaryDirectory() as root:
        def write(name, text):
            with open(os.path.join(root, name), "w", encoding="utf-8") as f:
                f.write(text)
        write("app.py", f'import os\nAPI_KEY = "{fake}"\n')
        write("safe.py", 'import os\nAPI_KEY = os.environ["DEMO_API_KEY"]\n')
        write(".env", f"DEMO_API_KEY={fake}\n")
        write(".env.example", "DEMO_API_KEY=YOUR_KEY_HERE\n")
        found = list(scan_folder(root))
        assert found == [("app.py", 2, "prefixed key")], found
        assert fake not in str(found)
        assert not env_is_ignored(root)
        write(".gitignore", ".env\n")
        assert env_is_ignored(root)
        for path, number, kind in found:
            print(f"{path}:{number}: {kind}")
    assert require_key("DEMO_API_KEY", {"DEMO_API_KEY": fake}) == fake
    print("self-test passed")

if __name__ == "__main__":
    if len(sys.argv) < 2:
        selftest()
    else:
        root = sys.argv[1]
        if not os.path.isdir(root):
            sys.exit("Give a folder to scan.")
        results = list(scan_folder(root))
        for path, number, kind in results:
            print(f"{path}:{number}: {kind}")
        if not env_is_ignored(root):
            print("note: no simple .env rule in the top .gitignore")
        print(f"{len(results)} line(s) to review")
        sys.exit(1 if results else 0)
```

Ejecútalo sin argumentos para probarlo con archivos temporales y una clave claramente falsa:

```bash
python3 keyscan.py
```

Esta es la salida de nuestra ejecución:

```text
app.py:2: prefixed key
self-test passed
```

Después, apúntalo a un proyecto:

```bash
python3 keyscan.py path/to/project
```

El código de salida 1 significa que hay líneas que revisar. Espera tanto falsas alarmas como omisiones. El script solo conoce unas pocas formas, se salta los archivos grandes y omite a propósito los archivos `.env` reales. Lee la carpeta de trabajo, no el historial de Git. Si guardas el script dentro de la carpeta revisada, marcará su propia clave de prueba falsa.

Para buscar una cadena concreta en el historial, Git ofrece `-S`, que encuentra los commits que cambiaron el número de veces que aparece esa cadena:

```bash
git log --all --oneline -S"sk-FAKE"
```

Busca un prefijo corto que no sea secreto. Escribir una clave real completa en un comando la guarda en el historial de tu shell.

## Si una clave se filtró, sigue este orden

- **Revócala o rótala** en el panel del proveedor. La [guía de GitHub](https://docs.github.com/en/authentication/keeping-your-account-and-data-secure/removing-sensitive-data-from-a-repository) pone este paso antes de cualquier limpieza del historial.
- **Crea una clave nueva** solo con los permisos que necesitas y actualiza los sitios que la usan.
- **Revisa el uso y los registros** en busca de peticiones que no hiciste. Contacta con el proveedor si encuentras alguna.
- **Elimina el secreto** de los archivos actuales, registros, tickets y mensajes de chat.
- **Decide qué hacer con el historial.** Reescribirlo es disruptivo y opcional una vez que la clave antigua está muerta.
- **Añade una protección** para que no pueda volver a filtrarse por la misma vía.

Para reescribir el historial, GitHub documenta la herramienta independiente `git-filter-repo`. Lee la página entera antes de ejecutarla. Los hashes de los commits cambian y un clon antiguo puede volver a subir los datos. También pueden sobrevivir copias en forks, clones y vistas en caché. Por eso, borrar un archivo o un commit nunca sustituye a revocar la clave.

## Planifica la rotación antes de necesitarla

Rotar significa reemplazar una clave a propósito. Una rutina tranquila es así: crea la clave nueva, despliégala, confirma que las peticiones funcionan y después revoca la antigua. Si sospechas una filtración, sáltate el solapamiento y revoca de inmediato, aunque algo se rompa.

Anota para cada clave: su nombre, qué servicio la usa, quién es su responsable y dónde está guardada. Nunca anotes el valor. Después elige una fecha de revisión acorde con el riesgo. OWASP aconseja ajustar la frecuencia de rotación a los privilegios y la exposición de la clave.

## Para ir más a fondo

**Reduce el radio de daño.** Usa una clave por proyecto y por persona. Fija límites de gasto donde el proveedor los ofrezca y comprueba si un límite bloquea las peticiones o solo envía una alerta. El [consejo de OpenAI](https://help.openai.com/en/articles/5112595-best-practices-for-api-key-safety) también trata las fechas de caducidad y las listas de IP permitidas.

**Mantén las claves fuera del cliente.** Todo lo que se envía a un navegador o a una app móvil se puede extraer. Pon tu propio servidor entre la app y el proveedor.

**Deja que la plataforma también vigile.** GitHub dice que el [escaneo de secretos](https://docs.github.com/en/code-security/secret-scanning/introduction/about-secret-scanning) cubre todo el historial de los repositorios públicos sin coste. La [protección de envíos](https://docs.github.com/en/code-security/secret-scanning/introduction/about-push-protection) puede bloquear un push que contenga un tipo de secreto compatible. No reconoce todos los secretos y un bloqueo se puede saltar.

**Cuidado con las herramientas de IA.** Un asistente de programación puede leer archivos de tu proyecto. En [Claude Code](@guide:claude-code), una regla de denegación puede bloquear la lectura de `.env`; consulta también [la configuración de CLAUDE.md](@guide:claude-md-project-setup) y la [hoja de referencia de Claude Code](@res:claude-code). Una regla limita las lecturas de esa herramienta, no las de todos los programas que le dejes ejecutar. Para servidores de herramientas, nuestra página sobre [errores de configuración de MCP](@guide:mcp-config-errors) muestra cómo compartir una configuración sin compartir valores. El contenido que lee un agente puede llevar instrucciones hostiles, así que lee también sobre la [inyección de prompts](@guide:prompt-injection).

## Cuándo no se aplica este consejo

Esta página está pensada para particulares y equipos pequeños. Las organizaciones reguladas o grandes suelen tener normas obligatorias de almacenamiento de secretos, rotación y notificación de incidentes. Síguelas e informa pronto de una filtración a tu equipo de seguridad. Nuestro escáner es una herramienta didáctica, no un sustituto de un escáner mantenido. Para hábitos más generales, consulta [usar la IA con seguridad](@guide:safety) y la [lista de uso seguro de la IA](@res:safety).

## Preguntas frecuentes

### ¿Es un repositorio privado un lugar seguro para una clave?

No. Colaboradores, integraciones y clones locales reciben una copia. Además, un repositorio puede hacerse público más adelante.

### Borré el commit enseguida. ¿Aún tengo que rotar?

Sí. No puedes saber quién la copió mientras tanto. Revocar es el paso que deja la copia inservible.

### ¿Basta con cifrar el archivo .env?

Ayuda ante un disco perdido o una carpeta compartida. El programa sigue necesitando el valor en claro, y la clave de descifrado también necesita un lugar seguro.

### ¿Puedo enviar una clave a un colega por chat?

Evítalo. Da a cada persona su propia clave, o compártela mediante un gestor de secretos que registre los accesos.

### ¿Qué debe mostrar un registro?

El nombre de la variable y si estaba presente. Nunca el valor, y ten cuidado con las cabeceras completas de las peticiones.
