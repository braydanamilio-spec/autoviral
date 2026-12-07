---
id: structured-output
title: Cómo obtener JSON fiable de un LLM
description: Usa salida estructurada con esquema y valida en tu código. Un validador en Python ejecutable con reintentos y los fallos que debes cubrir.
order: 204
category: prompting
tags: salida estructurada|JSON|prompts
tagkeys: structured-output|json|prompting
flow: Define un esquema>Usa salida estructurada>Revisa el motivo de parada>Valida en código>Reintenta con el error
glance: Mejor opción=esquema impuesto por la API|Sigue haciendo falta=comprobaciones en tu código|Vigila=rechazos y cortes
anchors: salida estructurada de un LLM|obtener JSON de un LLM|JSON schema LLM|hacer que la IA devuelva JSON
sources: Claude: salidas estructuradas|https://platform.claude.com/docs/en/build-with-claude/structured-outputs;;OpenAI: salidas estructuradas|https://developers.openai.com/api/docs/guides/structured-outputs;;API de Gemini: salida estructurada|https://aistudio.google.com/docs/structured-output;;Python: módulo json|https://docs.python.org/3/library/json.html
related: prompts, system-prompts, system-vs-user-prompt, ai-regex, agents, prompt-injection
level: Intermedio
value: Un validador con biblioteca estándar y un bucle de reintentos, probados, que rechazan entradas que Python acepta por defecto, más una tabla de síntoma y solución.
format: troubleshooting
opening: answer-first
date: 2027-01-11
publish_at: 2027-01-11T11:00
verified: 2026-12-05
code_test: run
approved: 2026-12-05 owner standing rule 2026-12-04: web articles publish when QA passes; translation reviewed by a separate AI agent (owner decision 2026-12-05 relayed by coordinating session: no native review)
---

Para obtener JSON fiable de un LLM, haz tres cosas. Primero, usa la función de **salida estructurada** de tu proveedor con un JSON Schema, no solo la frase «responde en JSON». Segundo, comprueba por qué se detuvo la respuesta. Tercero, **valida el resultado en tu propio código** y reintenta un número limitado de veces, devolviendo el error exacto. Un esquema fija la forma de la respuesta. No demuestra que los valores sean correctos.

## Por qué falla «devuelve JSON, por favor»

Un prompt es una petición, no una restricción. La respuesta puede verse bien en una ventana de chat y aun así romper tu analizador. Síntomas y soluciones habituales:

| Síntoma | Causa probable | Solución |
| --- | --- | --- |
| Texto antes del JSON | El modelo está siendo conversador | Salida estructurada; si no, rechaza y reintenta |
| JSON envuelto en un bloque de código | Costumbre de formato de chat | Quita un solo bloque exterior, nada más |
| Termina a la mitad | Límite de tokens de salida | Revisa el motivo de parada y sube el límite |
| Un número llega como cadena | Nunca se especificó el tipo | Pon los tipos en el esquema y compruébalos |
| Categoría inventada | Campo abierto | Usa `enum` |
| Forma válida, valor erróneo | El modelo adivinó | Comprobaciones de negocio, revisión humana |

Las primeras filas son problemas de formato. La última es un problema de [alucinación](@guide:hallucination), y ningún analizador puede resolverlo.

## Tres niveles de control

**Nivel 1: solo prompt.** Describe los campos, da un ejemplo y di que devuelva solo el objeto. Funciona en cualquier parte, incluida una app de chat, pero no garantiza nada. Ayuda [escribir prompts más claros](@guide:prompts), y el [creador de prompts](/es/apps/prompt-builder/) es un sitio para redactar la instrucción.

**Nivel 2: modo JSON.** Algunas API ofrecen un modo que produce JSON válido sin imponer tu esquema. La [guía de OpenAI](https://developers.openai.com/api/docs/guides/structured-outputs) traza esa línea: tanto el modo JSON como Structured Outputs dan JSON válido, pero solo el segundo sigue tu esquema, y recomienda usar Structured Outputs siempre que sea posible.

**Nivel 3: salida restringida por esquema.** Envías un JSON Schema con la petición. Es la opción a la que recurrir por defecto.

## Cómo lo llama cada proveedor

Los nombres de abajo se leyeron en páginas oficiales el 2026-12-05. Cambian, así que abre la página antes de copiar.

| Proveedor | Dónde va el esquema | Conviene saber |
| --- | --- | --- |
| [API de Claude](https://platform.claude.com/docs/en/build-with-claude/structured-outputs) | `output_config.format`, tipo `json_schema` | Los objetos necesitan `additionalProperties: false`; los límites numéricos y de longitud de cadena no se admiten en el esquema en bruto |
| [OpenAI](https://developers.openai.com/api/docs/guides/structured-outputs) | `text.format`, tipo `json_schema`, `strict: true` | Los rechazos y las respuestas incompletas se gestionan aparte |
| [API de Gemini](https://aistudio.google.com/docs/structured-output) | `response_format` con `mime_type: application/json` y `schema` | Solo un subconjunto de JSON Schema; algunas palabras clave no se imponen |

Cada uno admite un **subconjunto** de JSON Schema, y los subconjuntos difieren. En la API de Claude, las utilidades del SDK pueden quitar de lo que se envía las restricciones no admitidas y aun así validar las originales; con un esquema en bruto, una función no admitida devuelve un error 400.

Si el modelo debe llamar a tu función en lugar de contestarte, usa la llamada a herramientas. Es el caso habitual en montajes con [agentes de IA](@guide:agents) y [MCP](@guide:mcp).

## Diseña un esquema que el modelo pueda rellenar

- Nombra los campos por lo que significan: `delivery_date`, no `d1`.
- Usa `enum` para opciones cerradas. Añade un valor `other` o `unknown` para que el modelo no se vea obligado a mentir.
- Permite `null` en la información que puede no estar en la entrada.
- Mantén poca anidación. La página de Gemini advierte de que los esquemas muy grandes o muy anidados pueden ser rechazados.
- Añade texto en `description` donde un campo sea ambiguo.

Pon las reglas de la tarea en tu prompt del sistema y la forma en el esquema. No mantengas dos descripciones distintas de los mismos campos.

## Validar y reintentar (ejecutable)

Este script solo necesita Python 3.9 o posterior. No usa red ni clave. Un modelo falso devuelve tres respuestas fijas: una con charla, una con un tipo erróneo y una envuelta en bloque de código pero correcta.

```python
import json

SCHEMA = {"name": str, "priority": ("low", "medium", "high"), "quantity": int, "price": float}

def no_duplicates(pairs):
    keys = [k for k, _ in pairs]
    if len(keys) != len(set(keys)):
        raise ValueError("duplicate key")
    return dict(pairs)

def no_constants(name):
    raise ValueError("not valid JSON: " + name)

def parse(text):
    text = text.strip()
    fence = "`" * 3
    if text.startswith(fence) and text.endswith(fence):
        text = text[3:-3].removeprefix("json").strip()
    try:
        data = json.loads(text, object_pairs_hook=no_duplicates, parse_constant=no_constants)
    except RecursionError:
        raise ValueError("nested too deeply")
    if not isinstance(data, dict):
        raise ValueError("top level must be an object")
    if set(data) != set(SCHEMA):
        raise ValueError("missing or extra keys: " + ", ".join(sorted(set(data) ^ set(SCHEMA))))
    if not isinstance(data["name"], str) or not data["name"].strip():
        raise ValueError("name must be a non-empty string")
    if data["priority"] not in SCHEMA["priority"]:
        raise ValueError("priority must be low, medium or high")
    if type(data["quantity"]) is not int or data["quantity"] < 1:
        raise ValueError("quantity must be an integer >= 1")
    price = data["price"]
    if type(price) not in (int, float) or not 0 <= price <= 1e9:
        raise ValueError("price must be a number from 0 to 1e9")
    return data

def get_json(ask, prompt, max_tries=3):
    message = prompt
    for attempt in range(1, max_tries + 1):
        reply, stop = ask(message)
        if stop == "refusal":
            raise RuntimeError("model refused")
        try:
            if stop == "max_tokens":
                raise ValueError("reply was cut off")
            return parse(reply), attempt
        except ValueError as error:
            print(f"attempt {attempt} rejected: {error}")
            message = f"{prompt}\nYour last reply was rejected: {error}. Return only the JSON object."
    raise RuntimeError("no valid JSON after retries")

# A fake model with fixed replies, so the run is repeatable and offline.
good = '{"name": "keyboard", "priority": "high", "quantity": 2, "price": 19.5}'
fence = "`" * 3
replies = iter([
    ("Sure! Here is your JSON: " + good, "end_turn"),
    (good.replace("2,", '"2",'), "end_turn"),
    (fence + "json\n" + good + "\n" + fence, "end_turn"),
])
data, attempts = get_json(lambda message: next(replies), "Extract the order as JSON.")
print("accepted on attempt", attempts, data)

assert attempts == 3 and data["quantity"] == 2
bad = [
    good[:-10],
    good.replace("19.5", "NaN"),
    good.replace("19.5", "1e999"),
    good.replace("19.5", "1" + "0" * 400),
    "[" * 100000,
    good.replace('"quantity": 2', '"quantity": true'),
    good.replace('"name"', '"price": 1, "name"'),
    good.replace("high", "urgent"),
    "[" + good + "]",
]
for text in bad:
    try:
        parse(text)
    except ValueError:
        continue
    raise AssertionError("should have been rejected: " + text)
print("all", len(bad), "bad inputs rejected")
```

Guárdalo como `check_json.py` y ejecuta `python3 check_json.py`. La salida de nuestra ejecución del 2026-12-05:

```text
attempt 1 rejected: Expecting value: line 1 column 1 (char 0)
attempt 2 rejected: quantity must be an integer >= 1
accepted on attempt 3 {'name': 'keyboard', 'priority': 'high', 'quantity': 2, 'price': 19.5}
all 9 bad inputs rejected
```

Esto prueba el validador y el bucle, no ningún modelo. Para usarlo de verdad, sustituye la lambda por una función que llame a tu proveedor y devuelva `(text, stop_reason)`. Las cadenas de motivo `refusal` y `max_tokens` son las que usa Claude; traduce los valores de otros proveedores a ellas.

Ante una respuesta cortada, reintentar con el mismo límite probablemente volverá a fallar. Sube el límite de salida dentro de tu función `ask`. Mira [qué son los tokens](@guide:tokens) para saber cómo se cuentan los límites.

## Trampas que sobreviven a un esquema

**Rechazos y truncamiento.** La [página de Anthropic](https://platform.claude.com/docs/en/build-with-claude/structured-outputs) dice que un rechazo devuelve el estado 200 con `stop_reason: "refusal"`, y que el texto puede no ajustarse al esquema. Una parada por `max_tokens` puede dejarlo incompleto. OpenAI describe un campo `refusal` y un estado `incomplete`.

**Mayúsculas en los enum.** La misma página de Claude dice que no se garantizan las mayúsculas y minúsculas de las cadenas `enum` y `const`. Allí compara sin distinguirlas y después asigna tu valor canónico. El ejemplo de arriba es estricto a propósito.

**Python es permisivo.** Según la [documentación del módulo json](https://docs.python.org/3/library/json.html), `json.loads` acepta `NaN` e `Infinity`, y solo conserva el último valor de una clave repetida. Los dos ganchos del script rechazan ambas cosas. Un literal enorme como `1e999` sigue convirtiéndose en infinito, y un entero de 400 cifras se acepta pero es demasiado grande para convertirlo a float, de ahí el tope superior de `price` (pon el tuyo).

**`True` es un entero en Python.** `isinstance(True, int)` es verdadero, así que el script usa `type(...) is int`.

**Entrada no fiable.** Un JSON válido extraído de un correo puede seguir llevando los valores de un atacante. Lee sobre la [defensa contra la inyección de prompts](@guide:prompt-injection) antes de actuar sobre él automáticamente.

## Cuándo no conviene este enfoque

Si la respuesta la lee una persona, el texto plano suele ser mejor. Si la salida es prosa larga, meterla toda en una cadena JSON añade riesgo de escapado y poco valor. Y si una regla o una expresión regular puede extraer el campo exactamente, quizá no necesites ningún modelo.

## Para ir más a fondo

La decodificación restringida limita qué tokens puede producir el modelo para que la salida encaje en una gramática construida a partir de tu esquema. Anthropic documenta consecuencias que conviene prever: el primer uso de un esquema añade latencia de compilación, las gramáticas compiladas se guardan en caché durante 24 horas desde el último uso y los esquemas complejos pueden rechazarse con un error 400. Los campos opcionales y los tipos unión añaden complejidad.

El orden también puede importar. En la API de Claude, las propiedades obligatorias se emiten primero y después las opcionales. No dependas del orden de las claves en tu analizador.

El propio esquema JSON puede guardarse en caché aparte de tus mensajes, así que no pongas datos personales ni secretos en nombres de propiedades ni en valores de enum.

Por último, mide con tus propios datos. Guarda un archivo de entradas reales con las salidas esperadas, ejecútalo después de cada cambio de prompt, esquema o modelo, y cuenta dos cifras por separado: las respuestas que no pasan la validación y las que pasan pero están mal.

## Preguntas frecuentes

### ¿La salida estructurada garantiza respuestas correctas?

No. Restringe la forma. La documentación de Gemini también aconseja validar siempre los valores en tu aplicación.

### ¿Puedo obtener JSON de una app de chat sin API?

Puedes pedirlo con una lista de campos y un ejemplo. Trata el resultado como no verificado y pásalo por un analizador antes de usarlo.

### ¿Debe mi código reparar automáticamente el JSON roto?

Con cuidado. Quitar un bloque de código exterior es de bajo riesgo. Adivinar corchetes que faltan puede convertir una respuesta truncada en datos erróneos que parecen completos. Mejor reintenta.

### ¿Cuántos reintentos debo permitir?

Elige un número fijo y pequeño; el ejemplo usa tres. Si sigue fallando, registra la entrada y envíasela a una persona, porque probablemente haya que trabajar el esquema o el prompt.
