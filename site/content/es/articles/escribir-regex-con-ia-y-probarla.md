---
id: ai-regex
title: Escribir una regex con IA y probarla antes de usarla
description: Pide bien una regex a la IA y pruébala con un script de Python: casos que deben coincidir y fallar, trampas ocultas y un límite para patrones lentos.
order: 224
category: prompting
tags: regex|programación con IA|calidad de la IA
tagkeys: regex|ai-coding|ai-testing
flow: Describe el formato>Lista ejemplos>Pide un patrón>Ejecuta las pruebas>Cronometra el peor caso
glance: Pide con=ejemplos que coincidan y que se rechacen|Comprueba con=re.fullmatch|Vigila=el retroceso lento
anchors: escribir regex con IA|generador de regex con IA|probar una regex|regex a partir de un prompt
sources: Documentación de Python: módulo re|https://docs.python.org/3/library/re.html;;OWASP: denegación de servicio por expresiones regulares|https://community.owasp.org/attacks/Regular_expression_Denial_of_Service_-_ReDoS;;Claude: buenas prácticas de prompting|https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices
related: prompts, prompt-engineering-guide, vibe-coding-checklist, llm-eval, hallucination
level: Principiante
value: Un banco de pruebas ejecutable, solo con la biblioteca estándar, que muestra una regex plausible que acepta dos entradas que debería rechazar, más una prueba con límite de tiempo que atrapa un patrón desbocado.
format: mini-project
opening: command-or-code
date: 2027-02-17
publish_at: 2027-02-17T11:00
verified: 2026-12-05
code_test: run
approved: 2026-12-05 owner standing rule 2026-12-04: web articles publish when QA passes; translation reviewed by a separate AI agent (owner decision 2026-12-05 relayed by coordinating session: no native review)
---

```text
^ORD-\d{4}-\d{4}$
```

Esa línea parece un patrón correcto para un código de pedido como `ORD-2026-0042`. En Python con `re.match`, también acepta el código seguido de un salto de línea, y un código escrito con dígitos arábigo-índicos. Así que la respuesta corta a **cómo escribir una regex con IA** es esta: dale a la IA el formato exacto más ejemplos que deben coincidir y que no deben coincidir, pide un patrón para tu lenguaje y ejecuta esos ejemplos como pruebas antes de que el patrón toque datos reales. Cronométralo también con una entrada larga que casi coincida.

Esta guía construye esa prueba en un solo archivo de Python. Usa solo la biblioteca estándar y no necesita red.

## Por qué una regex de la IA necesita una prueba

Una expresión regular es densa. Un carácter cambia lo que acepta, y un patrón erróneo normalmente no produce ningún error. Simplemente deja pasar datos malos, o descarta datos buenos. Un asistente de IA puede producir un patrón que se lee bien y aun así no cumple tus reglas, del mismo modo que puede afirmar un [dato falso con seguridad](@guide:hallucination). No puede conocer reglas que nunca le dijiste.

La buena noticia es que una regex es una de las cosas más fáciles de verificar. Para cualquier entrada la respuesta es sí o no. No necesitas fiarte de la explicación que acompaña al patrón. Necesitas casos.

## Paso 1: escribe las reglas antes del prompt

Dedica un minuto a escribir el formato en frases sencillas. Para el código de pedido:

- Empieza con las letras mayúsculas `ORD`.
- Después un guion, cuatro dígitos, un guion y cuatro dígitos.
- Dígitos significa solo del 0 al 9.
- No puede haber nada antes ni después, incluidos espacios y saltos de línea.

Luego lista ejemplos de ambos lados. Los rechazos son los que más importan, porque un patrón que lo acepta todo supera todos los ejemplos positivos.

| Entrada | ¿Debe coincidir? | Regla que pone a prueba |
| --- | --- | --- |
| `ORD-2026-0042` | Sí | Caso normal |
| texto vacío | No | No se escribió nada |
| `ORD-2026-42` | No | Faltan dígitos |
| `ORD-2026-00421` | No | Sobran dígitos |
| `ord-2026-0042` | No | Minúsculas |
| `ORD-2026-0042` más un espacio | No | Caracteres al final |
| `ORD-2026-0042` más un salto de línea | No | Salto de línea final |
| Dígitos arábigo-índicos | No | "Dígito" más amplio que 0-9 |

## Paso 2: pregunta a la IA

Di qué lenguaje o herramienta ejecutará el patrón, porque los dialectos de regex difieren. Un patrón escrito para JavaScript puede comportarse de otra forma en Python, en una base de datos o en un editor de texto.

```text
Escribe una expresión regular para Python 3, usada con re.fullmatch.
Formato: ORD, guion, 4 dígitos, guion, 4 dígitos. Los dígitos son solo ASCII 0-9.
Debe coincidir: ORD-2026-0042, ORD-1999-0000
NO debe coincidir: ORD-2026-42, ord-2026-0042, "ORD-2026-0042 " (espacio final)
Evita la repetición anidada. Explica cada parte en una línea.
Después enumera otras cinco entradas que podrían romper tu patrón.
```

La [guía de prompting de Anthropic](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices) describe los ejemplos como una de las formas más fiables de orientar la salida, y sugiere pedir al modelo que compruebe su respuesta con criterios de prueba. Eso ayuda, pero que el modelo se revise a sí mismo no es una prueba. La última línea del prompt es solo una fuente de ideas para más casos. Decide tú la respuesta esperada de cada uno. Para saber más sobre cómo estructurar peticiones, mira [cómo escribir mejores prompts](@guide:prompts), o redacta uno en el [creador de prompts de IA](/es/apps/prompt-builder/).

No pegues registros reales de clientes como ejemplos. Inventa valores con la misma forma, como aconseja para los datos privados en general la [lista de uso seguro de la IA](@res:safety).

## Paso 3: ejecuta las pruebas

En el archivo de abajo, `DRAFT` es un patrón **escrito a mano para ilustrar una primera respuesta plausible**. Ningún modelo lo produjo, y no dice nada sobre ningún producto. Sustitúyelo por lo que devuelva tu asistente. Guarda el archivo como `regex_test.py` y ejecuta `python3 regex_test.py`.

```python
import re
import subprocess
import sys

# DRAFT is a hand-written example of a plausible first answer, not real model output.
DRAFT = r"^ORD-\d{4}-\d{4}$"
FIXED = r"ORD-[0-9]{4}-[0-9]{4}"

# (text, should_match)
CASES = [
    ("ORD-2026-0042", True),
    ("ORD-1999-0000", True),
    ("", False),
    ("ORD-2026-42", False),
    ("ORD-2026-00421", False),
    ("ord-2026-0042", False),
    ("ORD-2026-0042 ", False),
    ("ORD-2026-0042\n", False),
    ("ORD-٢٠٢٦-0042", False),  # Arabic-Indic digits
    ("xORD-2026-0042", False),
]


def failures(pattern, whole=False):
    rx = re.compile(pattern)
    check = rx.fullmatch if whole else rx.match
    return [text for text, want in CASES if bool(check(text)) != want]


def finishes(pattern, text, seconds=2.0):
    """Run the match in a child process so a runaway pattern can be stopped."""
    child = "import re, sys; re.fullmatch(sys.argv[1], sys.argv[2])"
    try:
        subprocess.run([sys.executable, "-c", child, pattern, text],
                       check=True, timeout=seconds)
        return True
    except subprocess.TimeoutExpired:
        return False


print("draft fails on:", [ascii(t) for t in failures(DRAFT)])
print("fixed fails on:", [ascii(t) for t in failures(FIXED, whole=True)])

RISKY = r"(\w+\s?)+"
SAFER = r"\w+(?:\s\w+)*"
attack = "a" * 40 + "!"
print("risky finishes:", finishes(RISKY, attack))
print("safer finishes:", finishes(SAFER, attack))

assert len(failures(DRAFT)) == 2
assert failures(FIXED, whole=True) == []
assert not finishes(RISKY, attack)
assert finishes(SAFER, attack)
assert re.fullmatch(SAFER, "red blue green")
assert not re.fullmatch(SAFER, "red  blue")
assert not re.fullmatch(SAFER, "red ")
```

Imprime:

```text
draft fails on: ["'ORD-2026-0042\\n'", "'ORD-\\u0662\\u0660\\u0662\\u0666-0042'"]
fixed fails on: []
risky finishes: False
safer finishes: True
```

La ejecución tarda unos dos segundos porque el límite de tiempo detiene el patrón arriesgado.

## Paso 4: lee los dos fallos

**El salto de línea.** La [documentación de Python](https://docs.python.org/3/library/re.html) dice que `$` coincide al final de la cadena, o justo antes de un salto de línea final. Por eso `^...$` con `re.match` acepta un código que lleva un salto de línea. `re.fullmatch` exige que coincida la cadena entera, que es lo que necesita un validador.

**Los dígitos.** La misma documentación dice que en patrones de texto `\d` coincide con cualquier dígito decimal Unicode, no solo del 0 al 9. Escribe `[0-9]`, o pasa la opción `re.ASCII`, cuando un sistema posterior espere dígitos simples.

Ninguno de los dos fallos se ve cuando pruebas solo el caso normal. Ambos aparecen porque la lista de casos se escribió a partir de las reglas, no del patrón.

Si de verdad quieres dígitos Unicode, cambia el valor esperado en la lista de casos. La prueba registra tu decisión; no la toma por ti.

## Paso 5: cronometra el peor caso

Algunos patrones son correctos y aun así peligrosos. Muchos motores de regex funcionan por retroceso (backtracking): cuando una coincidencia falla, prueban otras formas de dividir el texto. La [página de OWASP sobre ReDoS](https://community.owasp.org/attacks/Regular_expression_Denial_of_Service_-_ReDoS) explica que, con ciertos patrones, el número de caminos crece exponencialmente con la longitud de la entrada. Su señal de alarma es un grupo repetido que contiene otra repetición, o alternativas solapadas, como `(a+)+$`.

`(\w+\s?)+` tiene esa forma. El espacio es opcional, así que una serie de letras puede repartirse entre las vueltas del grupo de muchísimas maneras. Con 40 letras seguidas de `!`, la coincidencia no terminó en los dos segundos permitidos. La reescritura `\w+(?:\s\w+)*` exige un separador antes de cada palabra nueva, lo que elimina la ambigüedad.

Los dos patrones no son idénticos. El arriesgado acepta un espacio final y el más seguro no. Cada vez que sustituyas un patrón por velocidad, vuelve a ejecutar los casos de coincidencia y de rechazo para ver qué más ha cambiado.

Una prueba con límite de tiempo es un indicio sobre las entradas que probaste, no una demostración. Prueba series largas de cada clase de caracteres que tu patrón repite, cada una terminada en un carácter que fuerce el fallo.

## Pide una reparación, no una nueva suposición

Cuando un caso falle, devuelve el patrón, la entrada que falla, lo que ocurrió y lo que esperabas:

```text
Patrón: ^ORD-\d{4}-\d{4}$  usado con re.match
Entrada: "ORD-2026-0042\n"  resultado: coincide  esperado: no coincide
Corrige solo esto y explica qué parte lo causó.
```

Tras la reparación, ejecuta **todos** los casos de nuevo. Arreglar una entrada puede romper otra. Es el mismo hábito que [probar un prompt antes de cambiarlo](@guide:llm-eval), solo que más barato, porque la calificación es exacta.

Guarda los casos junto al código. Cuando alguien edite el patrón más adelante, las reglas antiguas seguirán comprobándose. Si usas un asistente de programación dentro de tu proyecto, la [guía de Claude Code para principiantes](@guide:claude-code) muestra cómo dejar que ejecute un archivo así por ti; lee sus cambios en los casos con tanto cuidado como sus cambios en el patrón.

## Cuando una regex no es la herramienta adecuada

Usa un analizador o una biblioteca cuando la entrada tenga anidamiento o una gramática publicada, como HTML, JSON o CSV con campos entre comillas. En las fechas, un patrón puede comprobar la forma, pero no detectar que el 30 de febrero no existe; analiza el valor con `datetime`. En las direcciones de correo, una comprobación laxa de la forma más un mensaje de confirmación te dice más que un patrón larguísimo.

## Para ir más a fondo

**Escapado.** Escribe los patrones de Python como cadenas sin procesar, `r"..."`, para que las barras invertidas lleguen intactas al motor de regex. Si construyes un patrón a partir de texto del usuario, pasa ese texto por `re.escape`.

**Límites de longitud.** Comprueba la longitud de la entrada antes de buscar coincidencias. Es un límite barato a lo mal que puede ponerse un patrón lento, aunque los patrones exponenciales también pueden atascarse con entradas cortas, como muestra el caso de las 40 letras.

**Entradas aleatorias.** Además de los casos elegidos a mano, genera muchas cadenas con los caracteres que usa tu formato y compara la regex con una segunda comprobación más simple escrita con `split` e `isdigit`. Recuerda que `isdigit` también acepta dígitos no ASCII, así que comprueba también `isascii`.

**Otros motores.** Este banco de pruebas solo prueba el comportamiento de Python. Si el patrón va a ejecutarse en un navegador o en una base de datos, ejecuta los mismos casos allí.

## Ideas clave

- Escribe las reglas y los casos de rechazo antes de leer el patrón de la IA.
- Valida con `re.fullmatch`, y usa `[0-9]` cuando quieras decir dígitos ASCII.
- Considera la repetición anidada o solapada un motivo para ejecutar una prueba con límite de tiempo.
- Vuelve a ejecutar todos los casos tras cualquier cambio, por pequeño que sea.
- Guarda el archivo de pruebas junto al código que usa el patrón.

## Preguntas frecuentes

### ¿Puedo fiarme de una regex que la IA explica con claridad?

No solo por la explicación. Una explicación clara puede describir lo que el autor pretendía y no lo que hace el motor. Ejecuta casos.

### ¿Cuántos casos de prueba son suficientes?

No hay un número fijo. Cubre cada regla con al menos una entrada que rompa solo esa regla, además de la entrada vacía, caracteres de más en ambos extremos y una casi coincidencia larga.

### ¿Es seguro pegar mis datos en el prompt?

Usa valores inventados con la misma forma. Lee las condiciones de datos del servicio antes de compartir nada real, y mira cómo usa la IA este sitio en la [página sobre contenido con IA](@page:ai).

### ¿Y si no uso Python?

El método es el mismo: una lista de entradas con resultados esperados, ejecutada en el motor que usará el patrón.

Siguiente paso: practica con un formato de tu propio trabajo. Habrás terminado cuando puedas decir qué regla protege cada caso rechazado.
