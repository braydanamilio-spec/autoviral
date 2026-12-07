---
id: schedule-scripts
title: Programar un script gratis: guía de operación
seo_title: Programar un script gratis: cron y alternativas
description: Programa un script con cron, launchd, Task Scheduler o GitHub Actions, añade logs y latido y sigue una guía cuando una tarea deje de ejecutarse.
order: 232
category: workflows
tags: tarea cron|programación de tareas|scripting
tagkeys: cron|task-scheduling|scripting
flow: Ejecútalo a mano>Envuélvelo con log y bloqueo>Elige un programador>Pruébalo ya>Vigila el latido
glance: Coste=gratis en tu propio ordenador|Riesgo principal=fallo silencioso|Comprueba primero=si el equipo estaba despierto
anchors: programar un script|cron para principiantes|programar un script de Python|launchd o cron
sources: crontab(5) manual page|https://man7.org/linux/man-pages/man5/crontab.5.html;;Apple: scheduling timed jobs (archived)|https://developer.apple.com/library/archive/documentation/MacOSX/Conceptual/BPSystemStartup/Chapters/ScheduledJobs.html;;GitHub Docs: schedule event|https://docs.github.com/en/actions/reference/workflows-and-actions/events-that-trigger-workflows#schedule;;GitHub Docs: Actions billing|https://docs.github.com/en/billing/concepts/product-billing/github-actions
related: automation, api-key-safety, ai-crawlers, rate-limit-429, git-for-ai-coding
level: Principiante
value: Un envoltorio de tareas ejecutable, solo con la biblioteca estándar, con bloqueo, log y control de antigüedad, más una guía síntoma a síntoma para tareas que no se ejecutaron.
format: incident-runbook
opening: question
date: 2027-02-26
publish_at: 2027-02-26T11:00
verified: 2026-12-05
code_test: run
approved: 2026-12-05 owner standing rule 2026-12-04: web articles publish when QA passes; translation reviewed by a separate AI agent (owner decision 2026-12-05 relayed by coordinating session: no native review)
---

¿Cómo ejecutas un script cada mañana sin pagar un servidor? Usa el programador de tareas que tu sistema ya tiene: **cron** en Linux, **launchd** en un Mac, **Task Scheduler** (Programador de tareas) en Windows. Si tu ordenador suele estar apagado, la alternativa gratuita que conviene mirar es un flujo programado de GitHub Actions. En todos los casos, llama al script con su ruta completa, escribe un log y guarda un registro del último éxito para darte cuenta cuando se detenga.

Ejecutamos el envoltorio en Python que aparece más abajo. Los fragmentos de cron, launchd, Task Scheduler y GitHub Actions siguen la documentación y las páginas de manual enlazadas, pero no los ejecutamos como tareas programadas, así que prueba cada uno en tu propio sistema.

Esta página es una guía de operación (runbook). Primero configuras la tarea para que los fallos se vean. Después, cuando algo va mal, avanzas del síntoma a la causa.

## Elige dónde se ejecuta la tarea

| Opción | Sirve para | Mayor inconveniente |
| --- | --- | --- |
| cron | Equipos Linux que quedan encendidos | Las ejecuciones perdidas durante la suspensión se omiten |
| launchd | macOS | Un archivo de lista de propiedades es más verboso |
| Task Scheduler | Windows | Importan la cuenta y los ajustes de inicio de sesión |
| GitHub Actions | Tareas que no necesitan archivos locales | Las ejecuciones pueden retrasarse o perderse |

Si la tarea lee archivos de tu portátil, déjala en el portátil. Si solo llama a servicios web públicos, un ejecutor alojado puede servir. Para flujos que conectan aplicaciones sin código, lee cómo funciona la automatización con IA antes de escribir ningún script. El [planificador de tu primera automatización](@res:automation) te ayuda a anotar el disparador, los pasos y el plan ante fallos.

## Antes de programar: haz segura la tarea sin supervisión

Un programador arranca tu script sin que nadie mire. Comprueba antes estos puntos:

- Se ejecuta desde cualquier carpeta, porque construye las rutas a partir de su propia ubicación.
- Nunca espera entrada del teclado.
- Termina con un código distinto de cero cuando falla.
- No causa daño si se ejecuta dos veces el mismo día.
- Lee los secretos desde un lugar protegido, no desde la línea de comandos. Consulta [cómo guardar claves de API de forma segura](@guide:api-key-safety).

El envoltorio de abajo se ocupa de las partes que la gente suele saltarse. Toma un bloqueo para que dos copias no se solapen. Escribe un log con rotación, así el archivo no crece sin fin. Registra el último éxito y puede avisarte cuando ese registro es demasiado antiguo. Guárdalo como `job.py` y ejecuta `python3 job.py`. Solo usa la biblioteca estándar y no necesita red.

```python
import logging
import os
import tempfile
import time
from logging.handlers import RotatingFileHandler
from pathlib import Path


def make_logger(folder):
    log = logging.getLogger(str(folder))
    log.setLevel(logging.INFO)
    handler = RotatingFileHandler(folder / "job.log", maxBytes=200_000, backupCount=3, encoding="utf-8")
    handler.setFormatter(logging.Formatter("%(asctime)s %(levelname)s %(message)s"))
    log.addHandler(handler)
    return log


def run_job(task, folder, stale_lock_after=3600):
    """Return 0 on success, 1 on failure, 2 if another copy is running."""
    folder = Path(folder)
    log = make_logger(folder)
    lock = folder / "job.lock"
    if lock.exists() and time.time() - lock.stat().st_mtime > stale_lock_after:
        log.warning("removing old lock")
        lock.unlink(missing_ok=True)
    try:
        os.close(os.open(lock, os.O_CREAT | os.O_EXCL | os.O_WRONLY))
    except FileExistsError:
        log.warning("skipped: another run holds the lock")
        return 2
    try:
        log.info("start")
        log.info("done: %s", task())
        (folder / "last_success").write_text(str(time.time()))
        return 0
    except Exception:
        log.exception("failed")
        return 1
    finally:
        lock.unlink(missing_ok=True)
        for handler in list(log.handlers):
            handler.close()
            log.removeHandler(handler)


def is_stale(folder, max_age_hours, now=None):
    mark = Path(folder) / "last_success"
    try:
        last = float(mark.read_text())
    except (OSError, ValueError):
        return True
    now = time.time() if now is None else now
    return now - last > max_age_hours * 3600


def broken_task():
    raise RuntimeError("source file is missing")


with tempfile.TemporaryDirectory() as demo:
    print("before first run, stale:", is_stale(demo, 26))
    print("good run exit:", run_job(lambda: "3 files checked", demo))
    print("after success, stale:", is_stale(demo, 26))
    print("two days later, stale:", is_stale(demo, 26, now=time.time() + 48 * 3600))
    print("bad run exit:", run_job(broken_task, demo))
    (Path(demo) / "job.lock").write_text("")
    code = run_job(lambda: "never called", demo)
    print("overlap exit:", code)
    assert code == 2
    assert "source file is missing" in (Path(demo) / "job.log").read_text(encoding="utf-8")
```

Imprime:

```text
before first run, stale: True
good run exit: 0
after success, stale: False
two days later, stale: True
bad run exit: 1
overlap exit: 2
```

Para un uso real, sustituye el bloque de demostración por tu propia tarea. Usa una carpeta fija como `Path(__file__).resolve().parent` y termina con `raise SystemExit(run_job(my_task, folder))`. Una tarea diaria puede comprobarse con un límite de 26 horas, que deja un pequeño margen. La [documentación de RotatingFileHandler](https://docs.python.org/3/library/logging.handlers.html) explica los dos ajustes de tamaño.

## Configura cron en Linux

Abre tu tabla con `crontab -e`. Cada línea tiene cinco campos de tiempo y después el comando: minuto, hora, día del mes, mes y día de la semana. Esta línea se ejecuta cada día a las 06:17:

```text
17 6 * * * /usr/bin/python3 /home/you/jobs/job.py >> /home/you/jobs/cron.log 2>&1
```

El [manual de crontab](https://man7.org/linux/man-pages/man5/crontab.5.html) enumera trampas que conviene conocer. Un `%` sin escapar en el comando se convierte en un salto de línea, así que escribe `\%`. La última línea debe terminar con un salto de línea. Si restringes a la vez el día del mes y el día de la semana, la tarea se ejecuta cuando coincide cualquiera de los dos. Además, cron fija `SHELL` en `/bin/sh`, no en el shell en el que escribes. No te fíes del `PATH` de tu terminal: usa rutas completas, que encuentras con `which python3`.

## Configura launchd en un Mac

La [guía archivada de Apple sobre tareas temporizadas](https://developer.apple.com/library/archive/documentation/MacOSX/Conceptual/BPSystemStartup/Chapters/ScheduledJobs.html) prefiere launchd y califica cron de obsoleto. Guarda esto como `~/Library/LaunchAgents/local.daily-job.plist`, con tus propias rutas:

```xml
<?xml version="1.0" encoding="UTF-8"?>
<plist version="1.0">
<dict>
  <key>Label</key><string>local.daily-job</string>
  <key>ProgramArguments</key>
  <array>
    <string>/usr/bin/python3</string>
    <string>/Users/you/jobs/job.py</string>
  </array>
  <key>StartCalendarInterval</key>
  <dict>
    <key>Hour</key><integer>6</integer>
    <key>Minute</key><integer>17</integer>
  </dict>
  <key>StandardErrorPath</key><string>/Users/you/jobs/launchd.err</string>
</dict>
</plist>
```

Cárgalo con `launchctl bootstrap gui/$(id -u) ~/Library/LaunchAgents/local.daily-job.plist`. Arráncalo al momento con `launchctl kickstart gui/$(id -u)/local.daily-job`. Inspecciónalo con `launchctl print` y el mismo destino. `launchctl bootout` con ese destino lo elimina.

macOS puede impedir que una tarea en segundo plano lea tus carpetas Escritorio, Documentos o Descargas, así que guarda el script y sus archivos en otro sitio, como `~/jobs`.

Según el manual de `launchd.plist` en macOS, una tarea de calendario perdida durante la suspensión arranca cuando el Mac despierta. Una tarea con `StartInterval` pierde ese disparo. Ninguna se ejecuta mientras el Mac está apagado.

## Configura Task Scheduler en Windows

Desde un símbolo del sistema, esto crea una tarea diaria:

```text
schtasks /create /tn DailyJob /tr "C:\Python\python.exe C:\jobs\job.py" /sc daily /st 06:17
schtasks /run /tn DailyJob
schtasks /query /tn DailyJob /v
```

Sustituye la ruta de Python por la que muestre `where python`. Para tu primer intento, usa rutas sin espacios, y así evitas las comillas anidadas. La referencia de `schtasks create` en Microsoft Learn señala que `schtasks` no verifica las ubicaciones de archivos ni las contraseñas, de modo que una tarea puede crearse y no funcionar nunca. En la salida de `/v`, revisa **Logon Mode** (modo de inicio de sesión): `Interactive only` (que es lo que fija `/it`) significa que la tarea solo se ejecuta mientras ese usuario tiene la sesión iniciada. En un portátil, abre además la aplicación Task Scheduler y revisa la pestaña **Conditions** (Condiciones) de la tarea (el ajuste de corriente alterna) y la pestaña **Settings** (Configuración: ejecutar una tarea tras un inicio perdido), o una ejecución con batería o durante la suspensión puede sencillamente no producirse.

## Usa GitHub Actions cuando tu ordenador esté apagado

Pon un archivo de flujo de trabajo en `.github/workflows/`:

```yaml
name: daily-job
on:
  schedule:
    - cron: "17 6 * * *"
  workflow_dispatch:
jobs:
  run:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v7
      - run: python3 job.py
```

La [documentación del evento schedule](https://docs.github.com/en/actions/reference/workflows-and-actions/events-that-trigger-workflows#schedule) dice que las horas son UTC salvo que definas una zona horaria, y que el intervalo más corto es de cinco minutos. Las ejecuciones programadas usan solo la rama predeterminada. Pueden retrasarse cuando hay mucha carga, sobre todo al inicio de cada hora, y algunas pueden perderse. En un repositorio público, la programación se desactiva tras 60 días sin actividad.

Sobre el coste, la [página de facturación de GitHub](https://docs.github.com/en/billing/concepts/product-billing/github-actions) dice que los ejecutores alojados estándar son gratuitos para repositorios públicos. Los repositorios privados del plan gratuito tienen una asignación mensual limitada. Consulta la página antes de contar con ello. No esperes que los archivos escritos en una ejecución sigan ahí en la siguiente, así que guarda los resultados en un lugar duradero. ¿Nuevo en esto de los repositorios? Empieza por lo [básico de Git](@guide:git-for-ai-coding).

## Runbook: la tarea no se ejecutó

Avanza en este orden y detente en la primera respuesta.

1. **Ejecútala a mano** con el comando exacto que usa el programador. Si falla aquí, es un problema del script.
2. **Mira los logs.** Si no hay ninguna línea nueva, el script nunca arrancó. Una línea «skipped» significa que el bloqueo estaba ocupado. Una línea «failed» viene con el error. Un «start» sin «done» ni «failed» significa que sigue ejecutándose, está colgado o lo mataron.
3. **Comprueba el equipo.** ¿Estaba encendido y despierto a esa hora?
4. **Comprueba la programación.** Confirma la zona horaria y los cinco campos.
5. **Comprueba el entorno.** Compara rutas completas, carpeta de trabajo, cuenta de usuario y permisos.
6. **Lánzala ahora** con el comando de ejecución del propio programador y vuelve a leer el log.

## Runbook: se ejecutó pero hizo algo mal

| Síntoma | Causa probable | Primera acción |
| --- | --- | --- |
| «command not found» | `PATH` corto en el programador | Usa rutas completas |
| «file not found» | Carpeta de trabajo distinta | Construye las rutas desde `__file__` |
| Siempre «skipped» | Bloqueo dejado por una ejecución matada | Confirma que no hay nada en marcha y borra el bloqueo |
| Solo funciona a mano | Faltan variables o permisos | Registra el usuario y los nombres de las variables, nunca los valores |
| Las llamadas web fallan en ráfagas | Límite de frecuencia | Añade [reintentos con backoff](@guide:rate-limit-429) |
| Salida duplicada | Dos programadores tienen la misma tarea | Elimina uno |

Tras cada arreglo, lanza una ejecución y lee el log. Escribe una línea sobre qué se rompió y qué cambiaste.

## Para ir más a fondo

El archivo de latido solo ayuda si algo lo lee. Una segunda tarea programada, más sencilla, puede llamar a `is_stale` y avisarte. Si ambas viven en un mismo ordenador, ambas se detienen cuando este se detiene. Para cualquier cosa importante, pon la comprobación en otra máquina o en otro servicio.

El bloqueo de aquí es deliberadamente simple. Considera abandonado un bloqueo con más de una hora, así que sube ese límite si tu tarea puede durar más. Además, dos procesos podrían competir por eliminar un bloqueo antiguo. Si el solapamiento pudiera dañar datos, usa una transacción de base de datos o un bloqueo del sistema operativo.

Los cambios de horario de verano pueden hacer que una hora local ocurra dos veces o ninguna. Programar lejos de las horas del cambio, o usar UTC, evita el problema.

## Ideas clave

- Ejecuta primero el script a mano con el comando exacto del programador.
- Registra en el log el inicio, el resultado y el último éxito.
- Da por hecho que el equipo puede estar suspendido y decide si importa una ejecución perdida.
- Revisa cualquier script escrito por una IA antes de dejarlo sin supervisión, con esta [rutina de revisión de código](@guide:review-ai-code).

## Preguntas frecuentes

### ¿Se ejecuta una tarea cron si mi ordenador está suspendido?

El cron normal la omite y espera a la siguiente hora programada, según la guía de Apple. En macOS, una tarea de calendario de launchd se ejecuta al despertar. Ninguna se ejecuta con el equipo apagado.

### ¿Es mejor cron o launchd en un Mac?

Apple recomienda launchd. Cron sigue sirviendo para un experimento personal rápido, pero launchd gestiona mejor la suspensión en las tareas de calendario.

### ¿Puedo programar un script de Python gratis sin servidor?

Sí. Usa el programador de tu propio ordenador, o un flujo programado de GitHub Actions dentro de los límites descritos arriba.

### ¿Cómo sé que una tarea programada se ha detenido sin avisar?

Registra la hora de cada éxito y comprueba su antigüedad desde otro sitio. Una bandeja sin errores no demuestra que la tarea se haya ejecutado.
