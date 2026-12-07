---
id: python-venv
title: Entornos virtuales de Python para ejecutar scripts de IA
seo_title: Entornos virtuales de Python para scripts de IA
description: Usa un entorno virtual de Python para scripts de IA sin tocar el Python del sistema: árbol de decisión, comandos y comprobador sin red.
order: 230
category: workflows
tags: programación|Principiantes|entorno virtual
tagkeys: coding|beginners
flow: Decide>Crea el venv>Actívalo>Instala>Guarda la lista
glance: Crear=python3 -m venv .venv|Comprobar=sys.prefix != sys.base_prefix|Si se rompe=borrar y recrear
anchors: entorno virtual de Python|python venv|externally managed environment|pip install script de IA
sources: Python: venv, creación de entornos virtuales|https://docs.python.org/3/library/venv.html;;Python Packaging User Guide: pip y entornos virtuales|https://packaging.python.org/en/latest/guides/installing-using-pip-and-virtual-environments/;;PyPA: entornos gestionados externamente|https://packaging.python.org/en/latest/specifications/externally-managed-environments/;;pip: pip freeze|https://pip.pypa.io/en/stable/cli/pip_freeze/;;Documentación de pipx|https://pipx.pypa.io/stable/
related: api-key-safety, git-for-ai-coding, review-ai-code, rate-limit-429
level: Principiante
value: Un árbol de decisión entre venv, pipx o nada, más un script ejecutable sin conexión que demuestra qué intérprete está aislado.
format: decision-tree
opening: mistake
date: 2027-02-24
publish_at: 2027-02-24T11:00
verified: 2026-12-05
code_test: run
approved: 2026-12-05 owner standing rule 2026-12-04: web articles publish when QA passes; translation reviewed by a separate AI agent (owner decision 2026-12-05 relayed by coordinating session: no native review)
---

El error habitual es ejecutar `pip install` para un script de IA directamente en el Python que tu ordenador ya usa. La solución: **da a cada proyecto su propio entorno virtual**. En la carpeta del proyecto, créalo con `python3 -m venv .venv`, actívalo con `source .venv/bin/activate` (Windows: `.venv\Scripts\activate`) e instala con `python -m pip install`. Si algo se rompe, borra `.venv` y constrúyelo de nuevo.

Un entorno virtual es una carpeta con su propio sitio para los paquetes instalados. La [documentación de venv de Python](https://docs.python.org/3/library/venv.html) dice que por defecto está aislado de los paquetes de la instalación base. Así, un proyecto puede tener las versiones de bibliotecas que necesita sin cambiar lo que ven los demás proyectos.

No es un sandbox de seguridad. Un script dentro de él puede seguir leyendo tus archivos y usando tu red con tus permisos. [Revisa el código escrito por IA](@guide:review-ai-code) antes de ejecutarlo.

## Decide qué necesitas

Recorre las preguntas y detente en el primer «sí».

```text
1. ¿Instalas una aplicación de línea de comandos que quieres en todas partes (no una biblioteca)?
   sí -> considera pipx
2. ¿Se negó pip con un mensaje "externally managed" (gestionado externamente)?
   sí -> crea un venv, no lo fuerces
3. ¿Es un experimento desechable?
   sí -> un venv en una carpeta temporal, bórralo después
4. ¿Importará el script algo fuera de la biblioteca estándar?
   sí -> un venv por proyecto
5. ¿Solo biblioteca estándar?
   sí -> el venv es opcional
```

| Tu situación | Elección | Motivo |
| --- | --- | --- |
| Un script que llama a un servicio de IA mediante una biblioteca | venv en el proyecto | Las versiones se quedan con el proyecto |
| Dos proyectos necesitan versiones distintas de una biblioteca | Dos venv | Un entorno guarda una sola versión |
| Una herramienta terminada, como un formateador | pipx | Crea un entorno por aplicación |
| Un script corto de biblioteca estándar | Nada, o un venv | No hay nada que instalar |

[pipx](https://pipx.pypa.io/stable/) es para aplicaciones que ejecutas como comandos. No sustituye a un entorno de proyecto donde tu propio código importa bibliotecas.

## Crea y activa el entorno

macOS y Linux:

```bash
cd my-ai-project
python3 -m venv .venv
source .venv/bin/activate
python -m pip install requests
```

PowerShell de Windows:

```powershell
cd my-ai-project
py -m venv .venv
.venv\Scripts\Activate.ps1
python -m pip install requests
```

En el antiguo Símbolo del sistema, ejecuta `.venv\Scripts\activate.bat`. Con la shell fish, usa `source .venv/bin/activate.fish`. `requests` es solo un paquete de ejemplo, y para instalarlo hace falta conexión de red.

Si PowerShell se niega a ejecutar el script de activación, la documentación de Python señala que quizá debas permitirlo para tu usuario:

```powershell
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser
```

Eso cambia un ajuste de seguridad de Windows para tu cuenta. En un ordenador del trabajo, pregunta antes a quienes lo administran, u omite la activación como se describe abajo.

Cuando termines, escribe `deactivate`. La próxima vez solo activas de nuevo; no recreas ni reinstalas.

Escribir `python -m pip` en lugar de `pip` a secas es un hábito útil. Instala en el intérprete al que apunte `python`, así que solo hay una cosa que comprobar.

## Omite la activación cuando estorbe

La activación es una comodidad para tu terminal. La documentación dice que en su lugar puedes llamar al intérprete del entorno por su ruta completa:

```bash
.venv/bin/python my_script.py
```

En Windows la ruta es `.venv\Scripts\python.exe`. Es práctico para tareas programadas y tareas del editor, donde nadie teclea `activate`. En un editor, selecciona el intérprete que está dentro de `.venv` para que el botón Ejecutar use el mismo que tu terminal.

## Comprueba qué Python usas de verdad

La mayoría de las confusiones de «módulo no encontrado» son un intérprete que instala y otro que ejecuta. La prueba documentada es que `sys.prefix` difiere de `sys.base_prefix` dentro de un entorno virtual.

El programa siguiente usa solo la biblioteca estándar y funciona sin conexión. Informa de si el intérprete actual está en un venv, crea uno temporal sin pip, le hace la misma pregunta a su intérprete y lo elimina. Guárdalo como `venv_check.py`.

```python
import json, os, subprocess, sys, tempfile, venv

PROBE = (
    "import json, sys; print(json.dumps({"
    "'in_venv': sys.prefix != sys.base_prefix, 'prefix': sys.prefix}))"
)

def interpreter(env_dir):
    """Path to the Python inside an environment, without activating it."""
    if os.name == "nt":
        return os.path.join(env_dir, "Scripts", "python.exe")
    return os.path.join(env_dir, "bin", "python")

def probe(python):
    done = subprocess.run([python, "-c", PROBE], capture_output=True, text=True, check=True)
    return json.loads(done.stdout)

def demo():
    print("current interpreter in a venv:", sys.prefix != sys.base_prefix)
    with tempfile.TemporaryDirectory() as tmp:
        env_dir = os.path.join(os.path.realpath(tmp), ".venv")
        venv.EnvBuilder(with_pip=False, symlinks=os.name != "nt").create(env_dir)
        info = probe(interpreter(env_dir))
        assert info["in_venv"]
        assert os.path.samefile(info["prefix"], env_dir)
        with open(os.path.join(env_dir, "pyvenv.cfg"), encoding="utf-8") as f:
            cfg = dict(line.split("=", 1) for line in f if "=" in line)
        cfg = {k.strip(): v.strip() for k, v in cfg.items()}
        print("new environment is a venv:", info["in_venv"])
        print("sees system packages:", cfg["include-system-site-packages"])
    print("temporary environment removed:", not os.path.exists(env_dir))

demo()
```

Ejecuta `python3 venv_check.py`. Lanzado desde un intérprete normal, sin activar, la salida es:

```text
current interpreter in a venv: False
new environment is a venv: True
sees system packages: false
temporary environment removed: True
```

La primera línea muestra `True` si lo ejecutas dentro de un entorno. La tercera línea muestra que los paquetes del sistema quedan ocultos para el entorno nuevo.

## Guarda y reconstruye tus dependencias

Un entorno es desechable. La documentación dice que no lo muevas ni lo copies, y que no lo subas a Git. Lo que conservas es la lista de paquetes.

```bash
python -m pip freeze > requirements.txt
# más tarde, o en otro ordenador, dentro de un venv nuevo
python -m pip install -r requirements.txt
```

La [referencia de pip freeze](https://pip.pypa.io/en/stable/cli/pip_freeze/) dice que la salida enumera los paquetes instalados en formato requirements. También dice que no es un lockfile ni el resultado de un solucionador de dependencias. Una lista hecha en un sistema puede necesitar cambios en otro.

Desde Python 3.13, `venv` escribe un `.gitignore` para Git dentro del entorno. Con versiones anteriores, añade `.venv/` al archivo de ignorados de tu proyecto. Consulta [Git para programar con IA](@guide:git-for-ai-coding) para los puntos de control.

Los scripts de IA suelen necesitar una clave de API. No la escribas en el código ni en `requirements.txt`, y no la guardes dentro de `.venv`. Sigue la guía para [guardar claves de API con seguridad](@guide:api-key-safety).

## Cuando pip dice que el sistema está gestionado externamente

Algunos sistemas operativos marcan su Python para que pip no instale en él fuera de un entorno virtual. La [especificación de empaquetado](https://packaging.python.org/en/latest/specifications/externally-managed-environments/) explica que otra herramienta, normalmente el gestor de paquetes del sistema, es la dueña de esos paquetes.

No recurras a `--break-system-packages`. La especificación considera arriesgada esa anulación y advierte que mezclar herramientas puede, en el peor caso, romper el sistema operativo. Crea un venv en su lugar. Para aplicaciones de línea de comandos, usa pipx.

Evita también `sudo pip install` para sortear un error de permisos. Eso coloca archivos en lugares que el sistema quiere gestionar él mismo.

## Soluciona los problemas más comunes

| Síntoma | Causa probable | Qué hacer |
| --- | --- | --- |
| `ModuleNotFoundError` tras instalar | Se instaló en otro intérprete | Ejecuta el comprobador y reinstala con `python -m pip` |
| El entorno se rompió al renombrar la carpeta | Los entornos no se pueden mover | Borra `.venv`, recrea y reinstala desde la lista |
| Dejó de funcionar tras actualizar Python | Apunta al Python base antiguo | Recréalo |
| No se encuentra `python` en macOS o Linux | El comando es `python3` | Crea con `python3`; tras activar, `python` funciona |
| La instalación falla al compilar un paquete | Versión de Python o herramientas de compilación | Lee la primera línea del error y los requisitos del paquete |

Cuando pidas ayuda a una herramienta de IA, dale el error exacto y la salida de `python --version`. Quita antes las claves y las rutas personales.

## Antes de ejecutar un script que te han dado

Venga de un compañero, un tutorial o un asistente, trata un script nuevo en este orden.

Primero, lee las líneas de import del principio. Todo lo que no forme parte de la biblioteca estándar hay que instalarlo, así que esto te dice si necesitas un entorno. Fíjate en que el nombre con el que instalas puede diferir del nombre que importas. Toma el nombre de instalación de la documentación de la propia biblioteca, no de una suposición.

Segundo, mira cada nombre de paquete antes de instalarlo. Un nombre mal escrito o inventado puede no existir, o puede pertenecer a alguien en quien no piensas confiar. Un entorno virtual no te protege de un paquete malicioso.

Tercero, crea el entorno, instala solo lo que el script necesita y ejecútalo sobre una copia de tus datos. Si funciona, guarda la lista de paquetes junto al código, con una nota breve de la versión de Python que usaste. La siguiente persona, incluido tú dentro de seis meses, no tendrá que adivinar.

## Ideas clave

- Un proyecto, una carpeta `.venv`, creada antes de la primera instalación.
- Instala con `python -m pip` para saber qué intérprete recibe el paquete.
- Conserva `requirements.txt`; trata `.venv` como desechable.
- Un entorno virtual separa paquetes, no permisos.
- No fuerces instalaciones en un Python gestionado por el sistema.

## Para ir más a fondo

**En qué se basa el aislamiento.** El entorno tiene un archivo `pyvenv.cfg`. Su entrada `include-system-site-packages` es `false` salvo que lo hayas creado con `--system-site-packages`.

**Un pip actualizado desde el principio.** `python3 -m venv --upgrade-deps .venv` actualiza pip al crear el entorno. Necesita conexión de red.

**Por dónde seguir.** Si tu script llama a un modelo alojado, añade [reintentos con backoff para errores 429](@guide:rate-limit-429). Si prefieres un modelo en tu propia máquina, mira cómo [ejecutar un modelo sin conexión](@guide:local-llm). Para scripts de datos, prueba a [limpiar un CSV desordenado](@guide:clean-csv). Si un asistente escribe el script contigo, empieza con una [primera sesión segura de Claude Code](@guide:claude-code).

## Preguntas frecuentes

### ¿Necesito un entorno virtual nuevo para cada script?

No. Usa uno por proyecto. Varios scripts que comparten las mismas bibliotecas pueden compartir un entorno.

### ¿Puedo borrar la carpeta .venv?

Sí, si tus propios archivos no están dentro. Mantén el código fuera de `.venv` y conserva una lista de paquetes; así la recreas cuando quieras.

### ¿Un venv instala otra versión de Python?

No. Se construye sobre un Python que ya tienes. Para otra versión, instala primero ese intérprete y crea el entorno con él.

### ¿Un entorno virtual hace seguro ejecutar un script desconocido?

No. Solo separa paquetes. El script y cualquier paquete que instales se ejecutan con los permisos de tu usuario.
