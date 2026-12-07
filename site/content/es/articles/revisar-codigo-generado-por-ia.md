---
id: review-ai-code
title: Cómo revisar el código escrito por IA antes de fiarte
seo_title: Cómo revisar código generado por IA antes de fiarte
description: Revisa código de IA en orden fijo: alcance, pruebas, dependencias, líneas de riesgo y ejecución propia. Con un escáner de diffs en Python.
order: 221
category: workflows
tags: revisión de código|programación|pruebas
tagkeys: code-review|coding
flow: Revisar el alcance>Revisar las pruebas>Revisar los paquetes>Leer las líneas>Ejecutarlo
glance: Lee primero=la lista de archivos cambiados|Señal roja=una prueba borrada|Prueba real=lo ejecutaste tú
anchors: revisar código generado por IA|cómo revisar código de IA|puedo confiar en el código de IA|lista de verificación de código IA
sources: Google: qué buscar en una revisión de código|https://google.github.io/eng-practices/review/reviewer/looking-for.html;;GitHub Docs: revisar código generado por IA|https://docs.github.com/en/copilot/tutorials/review-ai-generated-code;;Claude Code: buenas prácticas|https://code.claude.com/docs/en/best-practices;;git-diff|https://git-scm.com/docs/git-diff
related: git-for-ai-coding, claude-code, chatgpt-vs-claude-coding, prompt-injection
level: Intermedio
value: Un orden de revisión con condiciones de parada y un escáner en Python (solo biblioteca estándar) que señala las líneas del diff que conviene leer primero.
format: checklist
opening: situation
date: 2027-02-11
publish_at: 2027-02-11T11:00
verified: 2026-12-05
code_test: run
approved: 2026-12-05 owner standing rule 2026-12-04: web articles publish when QA passes; translation reviewed by a separate AI agent (owner decision 2026-12-05 relayed by coordinating session: no native review)
---

Tu herramienta de IA acaba de cambiar varios archivos y asegura que todo funciona. Antes de fiarte, **comprueba cinco cosas en orden: el alcance del cambio, las pruebas, las dependencias nuevas, las líneas de riesgo y el comportamiento cuando lo ejecutas tú**. Para y devuélvelo en cuanto una falle. No aceptes código que no puedas explicar.

Esta página trata de juzgar un cambio. No depende de qué herramienta lo escribió. Si antes necesitas una vía para deshacer, crea un [punto de control en Git](@guide:git-for-ai-coding).

## La lista de verificación

- Los archivos cambiados corresponden a la tarea, sin extras sin explicar.
- No se borró, omitió ni debilitó ninguna prueba.
- Cada dependencia nueva existe, es la que querías y es necesaria.
- No hay secretos, comprobaciones de seguridad desactivadas ni errores tragados en silencio.
- Puedes explicar cada línea cambiada con tus palabras.
- Ejecutaste las pruebas y probaste la función, incluida una entrada errónea.

El orden es deliberado. Las primeras comprobaciones son rápidas y pueden rechazar un cambio antes de que dediques tiempo a leerlo a fondo.

## 1. Comprueba el alcance

```bash
git status --short
git diff HEAD --stat
```

`git status` lista los archivos sin seguimiento, pero no aparecen en `git diff`, como se desprende del [manual de git diff](https://git-scm.com/docs/git-diff), que solo compara commits, el área de preparación y archivos con seguimiento. Ejecuta `git add -N .` para que los archivos nuevos se vean en el diff, y `git reset -q` cuando termines de leer. El reset saca todo del área de preparación y deja tus archivos como están. No te lo saltes: mientras un archivo nuevo esté marcado solo así, `git restore --staged --worktree` y `git reset --hard` lo borran, y `git stash` falla. Si la herramienta ya hizo commit, usa `git diff <checkpoint>..HEAD --stat`.

Pregunta, para cada archivo: ¿por qué tenía que cambiar? Una corrección de un bug que además reescribe la configuración, reformatea una carpeta entera o edita un script de compilación merece una pregunta. Los cambios grandes y mezclados son difíciles de revisar. Pide que se quiten las partes no relacionadas o que se separen en commits distintos.

## 2. Revisa las pruebas antes que el código

Abre primero los cambios en las pruebas. La [guía de GitHub para revisar código generado por IA](https://docs.github.com/en/copilot/tutorials/review-ai-generated-code) advierte específicamente sobre pruebas que se eliminan u omiten para que la compilación pase. Vigila también un valor esperado cambiado para que coincida con una salida errónea, y un mock que sustituye precisamente lo que se está probando.

La [guía para revisores de Google](https://google.github.io/eng-practices/review/reviewer/looking-for.html) pregunta si las pruebas fallarían de verdad si el código se rompiera. Puedes comprobarlo directamente: deshaz la corrección, conserva la prueba nueva y ejecútala. Una prueba que sigue pasando no demuestra nada sobre la corrección.

Que las pruebas pasen solo muestra que pasan los casos probados. Si la misma herramienta escribió el código y las pruebas, pueden compartir el mismo malentendido. Añade al menos un caso tuyo, sacado del requisito y no del código.

## 3. Comprueba cada dependencia nueva

Mira `requirements.txt`, `pyproject.toml`, `package.json` o su equivalente, y las líneas de import nuevas. El código generado puede nombrar un paquete o una función que no existe. La guía de GitHub menciona además el slopsquatting, que describe como un ataque teórico con paquetes falsos o maliciosos. El temor es que alguien publique un paquete con un nombre que los modelos tienden a inventar.

Antes de instalar, busca el paquete en su registro oficial. Confirma la ortografía, el enlace al código fuente del proyecto, su mantenimiento y su licencia. Que exista no basta, porque un paquete malicioso también existe. Pregunta si bastaría la biblioteca estándar o un paquete que ya usas.

## 4. Escanea y luego lee las líneas de riesgo

El script siguiente lee un diff y señala las líneas que merecen atención primero. Usa solo la biblioteca estándar, funciona sin conexión y no ejecuta tu código.

```python
import re

RULES = [
    ("test-removed", "-", re.compile(r"^\s*(def test_|it\(|test\(|assert\b|expect\()")),
    ("test-skipped", "+", re.compile(r"pytest\.mark\.skip|unittest\.skip|\b(it|test|describe)\.skip\(")),
    ("error-swallowed", "+", re.compile(r"^\s*except\s*((Base)?Exception(\s+as\s+\w+)?\s*)?:|catch\s*(\([^)]*\))?\s*\{\s*\}")),
    ("tls-off", "+", re.compile(r"verify\s*=\s*False|rejectUnauthorized:\s*false")),
    ("shell-or-eval", "+", re.compile(r"shell\s*=\s*True|\beval\(|\bexec\(")),
    ("possible-secret", "+", re.compile(r"(?i)(api_?key|secret|token|password)\w*\s*[:=]\s*['\"][^'\"]{8,}['\"]")),
    ("new-import", "+", re.compile(r"^\s*(import\s+\w|from\s+[\w.]+\s+import\b)")),
]
DEPENDENCY_FILES = ("requirements.txt", "pyproject.toml", "package.json")

def scan(diff):
    """Return (rule, file, line_number) for each suspicious line of a unified diff."""
    found, path, old, new, in_hunk = [], "?", 0, 0, False
    for line in diff.splitlines():
        if line.startswith("diff --git "):
            path, in_hunk = line.split(" b/", 1)[-1], False
            if path.rsplit("/", 1)[-1] in DEPENDENCY_FILES:
                found.append(("dependency-file", path, 0))
            continue
        hunk = re.match(r"@@ -(\d+)(?:,\d+)? \+(\d+)", line)
        if hunk:
            old, new, in_hunk = int(hunk[1]), int(hunk[2]), True
            continue
        if not in_hunk or line.startswith("\\"):
            continue
        sign, text = line[:1], line[1:]
        number = old if sign == "-" else new
        for rule, wanted, pattern in RULES:
            if sign == wanted and pattern.search(text):
                found.append((rule, path, number))
        old += sign != "+"
        new += sign != "-"
    return found

SAMPLE = """diff --git a/pay.py b/pay.py
--- a/pay.py
+++ b/pay.py
@@ -1,3 +1,7 @@
 import json
+import fastpay_utils
+API_KEY = "demo-not-a-real-key"
 def send(url, body):
-    return post(url, body)
+    try:
+        return post(url, body, verify=False)
+    except Exception:
+        pass
diff --git a/test_pay.py b/test_pay.py
--- a/test_pay.py
+++ b/test_pay.py
@@ -1,3 +1,2 @@
-def test_rejects_negative_amount():
-    assert send_amount(-1) is False
+@pytest.mark.skip
 def test_ok():
diff --git a/requirements.txt b/requirements.txt
--- a/requirements.txt
+++ b/requirements.txt
@@ -1 +1,2 @@
 requests
+fastpay-utils
"""

def main(argv):
    if argv:
        with open(argv[0], encoding="utf-8", errors="replace") as handle:
            found = scan(handle.read())
    else:
        found = scan(SAMPLE)
        assert [f[0] for f in found] == ["new-import", "possible-secret", "tls-off",
                                          "error-swallowed", "test-removed", "test-removed",
                                          "test-skipped", "dependency-file"], found
        assert scan("") == []
    for rule, path, number in found:
        print(f"{rule:16} {path}:{number}")
    print(f"{len(found)} line(s) to read first")

if __name__ == "__main__":
    import sys
    main([a for a in sys.argv[1:] if not a.startswith("-")])
```

Guárdalo como `diff_scan.py` y ejecuta `python3 diff_scan.py` sin argumentos para escanear la muestra incluida:

```text
new-import       pay.py:2
possible-secret  pay.py:3
tls-off          pay.py:6
error-swallowed  pay.py:7
test-removed     test_pay.py:1
test-removed     test_pay.py:2
test-skipped     test_pay.py:1
dependency-file  requirements.txt:0
8 line(s) to read first
```

Después ejecútalo sobre tu propio cambio, escribiendo el diff fuera del proyecto:

```bash
git add -N .
git diff HEAD > ../change.diff
git reset -q
python3 diff_scan.py ../change.diff
```

En las líneas eliminadas, el número se refiere al archivo antiguo; en las añadidas, al nuevo. Una entrada `dependency-file` usa 0 porque señala el archivo entero.

Esto es una búsqueda de patrones, no una herramienta de seguridad. Se le escapan errores de lógica, la mayoría de los secretos y muchos lenguajes, y puede marcar líneas inofensivas. Una aserción cambiada aparece como `test-removed` aunque la nueva esté bien. **Un informe vacío no significa que el código sea seguro.** Borra después el archivo del diff si puede contener datos privados.

### Lee lo que el escáner no puede juzgar

Ahora lee el diff completo. Para cada pieza de lógica nueva, pregunta:

- ¿Qué pasa con una entrada vacía, ausente, enorme u hostil?
- ¿Dónde llega la entrada del usuario a una consulta de base de datos, un comando de shell, una ruta de archivo o una página web?
- ¿Quién tiene permiso para llamarlo, y dónde se comprueba?
- ¿Qué pasa cuando la llamada de red o la escritura de un archivo falla a medias?
- ¿Ya existe en otra parte del proyecto?

La complejidad también es un hallazgo. La guía de Google considera demasiado complejo el código que los lectores no pueden entender con rapidez, y advierte contra construir para necesidades que aún no tienes. Pide la versión más simple.

## 5. Ejecútalo tú

Ejecuta las pruebas en tu propia terminal. Luego usa la función como lo haría un usuario: el caso normal, una entrada vacía, un tipo erróneo y una acción repetida. Usa datos y credenciales de prueba, nunca los de producción.

Un mensaje que dice «todas las pruebas pasan» es una afirmación. La evidencia es la salida en tu pantalla. Si el proyecto no tiene pruebas, anota los pasos que probaste y sus resultados, para repetirlos tras el próximo cambio. Para funciones que llaman a un modelo, ayudan unos pocos ejemplos fijos, como en la [evaluación de LLM para principiantes](@guide:llm-eval).

Ejecutar código desconocido tiene su propio riesgo. Lee los scripts de instalación y los comandos de shell nuevos antes de ejecutar nada, y prefiere un entorno aislado sin secretos reales.

## Cuándo rechazar en lugar de reparar

Devuelve el cambio, o empieza de nuevo, cuando no puedas explicarlo, cuando toque mucho más que la tarea, cuando se hayan debilitado pruebas sin motivo o cuando arreglarlo lleve más tiempo que reescribirlo. Da una razón precisa: «se eliminó la prueba del importe negativo; restáurala y corrige la función».

Ajusta el esfuerzo al riesgo. Un script desechable sobre datos copiados admite una pasada más ligera. El inicio de sesión, los pagos, los permisos, el borrado de datos y las migraciones necesitan a alguien que conozca esa área. Si no eres esa persona, dilo y pide una.

## Para ir más a fondo: un segundo revisor

Un revisor nuevo ayuda porque no ha seguido el razonamiento que produjo el código. Las [buenas prácticas de Claude Code](https://code.claude.com/docs/en/best-practices) describen revisar un diff en un subagente nuevo, y advierten también de que un revisor al que se le pide encontrar problemas tenderá a encontrar algo. Pídele que informe de las carencias que afectan a la exactitud del código, y verifica tú cada hallazgo.

Un modelo revisor puede equivocarse con total seguridad, por las razones explicadas en las [alucinaciones de la IA](@guide:hallucination). Añade un par de ojos; no asume la responsabilidad. Los comentarios o documentos dentro del código también pueden intentar dirigirlo, como describe la [inyección de prompts](@guide:prompt-injection).

Para elegir entre asistentes, haz [la misma prueba de programación](@guide:chatgpt-vs-claude-coding) con tu propia tarea. Para los hábitos de sesión al planificar y leer cambios, ten a mano la [hoja de referencia de Claude Code](@res:claude-code), y consulta el [proyecto de la primera sesión](@guide:claude-code) si el trabajo en terminal es nuevo para ti.

## Preguntas frecuentes

### ¿Puedo revisar código de IA si soy principiante?

Puedes comprobar el alcance, las pruebas borradas, los paquetes nuevos y el comportamiento. Pide a la herramienta que explique las líneas y confirma la explicación en la documentación oficial. Para seguridad o dinero, busca un revisor con experiencia.

### ¿Basta con que las pruebas pasen?

No. Las pruebas cubren solo los casos escritos en ellas. Lee qué comprueban, añade un caso propio y prueba la función a mano.

### ¿Debe la IA revisar su propio código?

Puede detectar algunos errores, sobre todo en una sesión nueva. Trata el resultado como sugerencias. No sustituye tu lectura ni tu ejecución de pruebas.

### ¿Cuánto código debo revisar de una vez?

Lo bastante poco como para entenderlo por completo. Si se te va la atención, pide un cambio más pequeño. Varios commits pequeños se revisan y se deshacen más fácilmente que uno grande.
