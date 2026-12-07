---
id: git-for-ai-coding
title: Git para programar con IA: guardar y deshacer sin riesgo
description: Git básico para herramientas de código con IA: haz un commit antes de que actúe el agente y deshaz cambios, archivos o commits con el comando correcto.
order: 220
category: workflows
tags: Git|programación|deshacer cambios
tagkeys: git|coding
flow: Punto de control>Deja trabajar a la herramienta>Lee el diff>Conserva o deshaz>Verificar
glance: Antes de la herramienta=commit en una rama|Archivos nuevos=restore los deja|Nunca cubiertos=archivos ignorados
anchors: git para programar con IA|deshacer cambios de código de IA|checkpoint de git antes de la IA|git restore vs revert
sources: git-restore|https://git-scm.com/docs/git-restore;;git-stash|https://git-scm.com/docs/git-stash;;git-revert|https://git-scm.com/docs/git-revert;;git-reset|https://git-scm.com/docs/git-reset;;git-clean|https://git-scm.com/docs/git-clean;;git-reflog|https://git-scm.com/docs/git-reflog;;git-diff|https://git-scm.com/docs/git-diff;;Claude Code: checkpointing|https://code.claude.com/docs/en/checkpointing
related: review-ai-code, claude-code, claude-md-project-setup, api-key-safety
level: Principiante
value: Una tabla para deshacer según la situación y una demo en Python (biblioteca estándar) que prueba cada comando en un repositorio temporal, incluido lo que deja atrás.
format: incident-runbook
opening: direct-answer
date: 2027-02-12
publish_at: 2027-02-12T11:00
verified: 2026-12-05
code_test: run
approved: 2026-12-05 owner standing rule 2026-12-04: web articles publish when QA passes; translation reviewed by a separate AI agent (owner decision 2026-12-05 relayed by coordinating session: no native review)
---

Para usar con seguridad una herramienta de programación con IA, **haz commit de tu estado funcional antes de que la herramienta lo toque, trabaja en una rama aparte, lee el diff y luego conserva o deshaz**. Para ediciones sin commit en archivos con seguimiento, usa `git restore`. Para archivos nuevos, previsualiza con `git clean -n`. Para un commit ya hecho, usa `git revert`. Un commit es tu punto de control. Lo que Git no rastrea queda fuera de él.

Esta página trata solo de Git, así que sirve para cualquier herramienta que edite archivos en tu carpeta. Para un recorrido específico de una herramienta, mira la [primera sesión con Claude Code](@guide:claude-code). Para juzgar si los cambios valen algo, lee [cómo revisar código escrito por IA](@guide:review-ai-code).

## Crea un punto de control antes de que actúe la herramienta

Ejecuta esto en la carpeta de tu proyecto:

```bash
git status
git add -A
git status
git commit -m "checkpoint before AI change"
git switch -c ai-attempt
```

El segundo `git status` importa. `git add -A` prepara todos los cambios no ignorados, así que lee la lista antes de hacer commit. Si ves un archivo `.env`, una clave o un archivo de datos grande, sácalo del área de preparación con `git restore --staged <file>` y añádelo a `.gitignore`. En un repositorio recién creado sin ningún commit, ese comando no tiene desde dónde restaurar, así que usa `git rm --cached <file>`. La guía sobre [guardar claves de API con seguridad](@guide:api-key-safety) explica qué hacer si una clave ya quedó en un commit.

Si no hay nada que commitear, ya tienes un punto de control: el último commit. Anota su hash corto con `git log --oneline -1`. La rama nueva hace que tu línea principal quede como estaba mientras la herramienta experimenta.

Haz peticiones pequeñas. Una tarea por commit te da muchos puntos a los que volver, en lugar de un cambio grande que debes aceptar o rechazar entero.

## Mira qué cambió realmente

```bash
git status --short
git diff HEAD
git diff --staged
```

Según el [manual de git diff](https://git-scm.com/docs/git-diff), `git diff` a secas compara tus archivos con el área de preparación, `--staged` compara el área de preparación con el último commit, y `git diff HEAD` muestra ambas cosas juntas. Ninguno muestra archivos sin seguimiento. Un archivo recién creado aparece en `git status` pero no en el diff. Ejecuta `git add -N <file>` para marcarlo y su contenido aparecerá. **Después ejecuta `git restore --staged <file>` para quitar la marca.** Mientras la marca exista, Git trata el archivo como parte del área de preparación: `git restore --staged --worktree` y `git reset --hard` lo borran del disco, y `git stash` falla.

Las herramientas que ejecutan comandos de shell también pueden hacer commits por su cuenta. Revisa además `git log --oneline`. Si el trabajo ya está en un commit de tu rama, compáralo con el punto de control con `git diff <checkpoint>..HEAD`.

## Elige el deshacer que corresponde al daño

| Situación | Comando | Qué deja |
| --- | --- | --- |
| Un archivo con seguimiento está mal, sin commit | `git restore --staged --worktree -- path` | Todos los demás cambios |
| Todas las ediciones con seguimiento están mal | `git restore --staged --worktree -- .` | Archivos sin seguimiento e ignorados |
| Archivos nuevos que no quieres | `git clean -nd`, luego `git clean -fd` | Archivos ignorados |
| Aún no estás seguro y quieres la carpeta limpia | `git stash push -u` | Archivos ignorados |
| Commit malo y el historial debe conservarse | `git revert <commit>` | Los commits posteriores |
| Necesitas un archivo de un commit antiguo | `git restore --source=<commit> -- path` | El área de preparación |
| La rama entera es un callejón sin salida | commit o stash, luego `git switch -` | La rama, a la que puedes volver |

### Ediciones sin commit

[`git restore`](https://git-scm.com/docs/git-restore) sin opciones restaura el árbol de trabajo desde el área de preparación. Si la herramienta ya preparó sus ediciones, te devuelve la versión preparada, no tu punto de control. Añadir `--staged --worktree` restablece ambos desde el último commit. Un archivo nuevo que ya estaba preparado se borra con este comando, porque el último commit no lo contiene. También sobrescribe tus propias ediciones sin commit, y por eso el punto de control va primero.

### Archivos nuevos

Restaurar no elimina los archivos sin seguimiento. [`git clean`](https://git-scm.com/docs/git-clean) sí, y de forma permanente. Haz siempre el ensayo `git clean -nd` y lee cada nombre. No añadas `-x` a la ligera: también elimina los archivos ignorados, donde suele estar la configuración local.

### Aparcar en lugar de borrar

[`git stash push -u`](https://git-scm.com/docs/git-stash) guarda los cambios con seguimiento y los archivos sin seguimiento, y limpia la carpeta. Recupéralos con `git stash pop`. Si el pop provoca un conflicto, Git conserva la entrada del stash, así que no se pierde nada mientras lo resuelves.

### Commits

[`git revert`](https://git-scm.com/docs/git-revert) registra un commit nuevo que invierte uno anterior. Necesita un árbol de trabajo limpio. Como al historial solo se le añade, es la opción correcta para trabajo que ya subiste.

[`git reset --hard <commit>`](https://git-scm.com/docs/git-reset) mueve la rama hacia atrás y sobrescribe los archivos con seguimiento. Los cambios sin commit se pierden. El manual advierte además de que puede sobrescribir archivos sin seguimiento. Úsalo solo cuando hayas revisado `git status` y vayas en serio.

## Recupera un commit que descartaste

Si hiciste un reset y perdiste un commit, mira el [reflog](https://git-scm.com/docs/git-reflog):

```bash
git reflog
git branch rescue "HEAD@{1}"
```

`HEAD@{1}` significa dónde estaba HEAD un movimiento atrás. Tras más movimientos, elige la línea correcta de la lista. El reflog es local de tu clon y sus entradas caducan; el manual indica por defecto 30 días para las inalcanzables y 90 para las alcanzables. Ayuda con los commits. No es una copia de seguridad del trabajo que nunca commiteaste.

## Pruébalo en un repositorio desechable

Guarda esto como `undo_demo.py`. Necesita Python y el programa `git`, usa solo la biblioteca estándar, funciona sin conexión y crea su propia carpeta temporal que borra al final. Ignora tu configuración global de Git y nunca toca tu proyecto.

```python
import os, shutil, subprocess, tempfile
from pathlib import Path

def demo():
    root = Path(tempfile.mkdtemp(prefix="git-undo-"))
    env = dict(os.environ, GIT_CONFIG_GLOBAL=os.devnull, GIT_CONFIG_NOSYSTEM="1",
               GIT_AUTHOR_NAME="Demo", GIT_AUTHOR_EMAIL="demo@example.invalid",
               GIT_COMMITTER_NAME="Demo", GIT_COMMITTER_EMAIL="demo@example.invalid")
    for key in ("GIT_DIR", "GIT_WORK_TREE", "GIT_INDEX_FILE"):
        env.pop(key, None)

    def git(*args):
        done = subprocess.run(["git", *args], cwd=root, env=env, check=True,
                              capture_output=True, text=True)
        return done.stdout.strip()

    def write(name, text):
        (root / name).write_text(text, encoding="utf-8")

    def read(name):
        return (root / name).read_text(encoding="utf-8")

    try:
        git("init", "-q")
        write(".gitignore", ".env\n")
        write("app.py", "VERSION = 1\n")
        write(".env", "KEY=original\n")
        git("add", "-A")
        git("commit", "-qm", "checkpoint")
        start = git("rev-parse", "HEAD")

        # 1. An uncommitted bad edit plus a new file
        write("app.py", "VERSION = 'broken'\n")
        write("extra.py", "junk = True\n")
        write(".env", "KEY=changed\n")
        git("restore", "--staged", "--worktree", "--", ".")
        assert read("app.py") == "VERSION = 1\n"
        assert (root / "extra.py").exists()
        print("restore: tracked file is back, new file is still there")
        print("clean preview:", git("clean", "-nd"))

        # 2. Park everything, including untracked files
        git("stash", "push", "-u", "-q", "-m", "agent attempt")
        assert not (root / "extra.py").exists()
        assert read(".env") == "KEY=changed\n"
        print("stash -u: new file parked, ignored .env untouched")
        git("stash", "pop", "-q")
        assert (root / "extra.py").exists()

        # 3. A bad commit, undone by a new commit
        write("app.py", "VERSION = 2\n")
        git("add", "-A")
        git("commit", "-qm", "agent change")
        bad = git("rev-parse", "HEAD")
        git("revert", "--no-edit", bad)
        assert read("app.py") == "VERSION = 1\n"
        assert not (root / "extra.py").exists()
        assert git("rev-list", "--count", "HEAD") == "3"
        print("revert: content undone, history now has 3 commits")

        # 4. reset --hard, then find the lost commit again
        tip = git("rev-parse", "HEAD")
        git("reset", "-q", "--hard", start)
        assert git("rev-parse", "HEAD@{1}") == tip
        git("branch", "rescue", "HEAD@{1}")
        assert git("rev-parse", "rescue") == tip
        print("reflog: the dropped commit is saved on branch 'rescue'")
        assert read(".env") == "KEY=changed\n"
        print("ignored .env was never restored by any step")
    finally:
        shutil.rmtree(root, ignore_errors=True)

demo()
```

Ejecuta `python3 undo_demo.py`. Una ejecución correcta imprime:

```text
restore: tracked file is back, new file is still there
clean preview: Would remove extra.py
stash -u: new file parked, ignored .env untouched
revert: content undone, history now has 3 commits
reflog: the dropped commit is saved on branch 'rescue'
ignored .env was never restored by any step
```

Fíjate en la última línea. El script cambió `.env` y ningún paso recuperó el valor antiguo, porque Git nunca lo tuvo. Si un archivo de configuración importa, cópialo en algún sitio fuera del proyecto antes de una sesión arriesgada.

## Lo que un punto de control de Git no cubre

- Archivos ignorados, como `.env` o bases de datos locales listadas en `.gitignore`.
- Todo lo que está fuera de la carpeta del repositorio, incluida la configuración global.
- Efectos de los comandos: cambios en bases de datos, correos enviados, versiones desplegadas, paquetes instalados.
- Commits ya subidos, que otros pueden haber descargado.
- Un secreto filtrado. Quitar el archivo no vuelve segura la clave; revócala.

Para estos casos, la defensa va antes. Limita lo que la herramienta puede ejecutar y mantén las credenciales reales lejos de ella. El texto que la herramienta lee también puede intentar dirigirla, como explica la página sobre [inyección de prompts](@guide:prompt-injection). Los hábitos generales están en [usar la IA con seguridad](@guide:safety).

## Para ir más a fondo: puntos de control integrados y reglas del proyecto

Algunas herramientas guardan sus propios puntos de restauración. La [página de checkpointing](https://code.claude.com/docs/en/checkpointing) de Claude Code dice que `/rewind` restaura los archivos editados con sus herramientas de edición de archivos. Un archivo cambiado solo por comandos de shell no se rastrea, y la página afirma que los checkpoints no sustituyen al control de versiones. Otras herramientas difieren, así que lee su documentación antes de confiar en un botón de deshacer.

También puedes escribir tus reglas de Git donde la herramienta las lea, por ejemplo «no hagas commit ni push sin preguntar». La [guía de configuración de CLAUDE.md](@guide:claude-md-project-setup) muestra cómo en una herramienta. Una instrucción no es un candado, así que revisa igualmente `git log` después. La [hoja de referencia de Claude Code](@res:claude-code) recoge los comandos de sesión junto a los hábitos de Git.

## Preguntas frecuentes

### ¿Necesito GitHub para esto?

No. Todos los comandos funcionan en un repositorio local creado con `git init`. Un remoto añade una copia en otro lugar, útil si falla tu disco, pero solo contiene lo que subiste.

### ¿Qué diferencia hay entre restore, revert y reset?

`restore` cambia el contenido de los archivos. `revert` añade un commit nuevo que anula uno anterior. `reset` mueve el puntero de la rama y, con `--hard`, además sobrescribe tus archivos.

### ¿Debo dejar que la herramienta de IA ejecute comandos de Git?

Los comandos de lectura como `git status` y `git diff` son de bajo riesgo. Piensa antes de permitir `commit` y sé estricto con `push`, `reset` y `clean`, porque sus efectos son más difíciles o imposibles de revertir.

### ¿Puedo deshacer cambios si olvidé crear un punto de control?

En parte. Los archivos con seguimiento pueden volver al último commit, pero eso también descarta tu trabajo sin commit en ellos. Ejecuta antes `git stash push -u` para no perder nada y luego recupera lo que necesites.
