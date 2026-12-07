---
id: function-calling
title: Function calling (uso de herramientas) explicado en Python
description: El modelo no ejecuta tu función: la pide, tu código la ejecuta y le devuelve el resultado. Un bucle de herramientas con controles de seguridad.
order: 208
category: agents-tools
tags: function calling|uso de herramientas|agente de IA
tagkeys: function-calling|tool-use|ai-agent
flow: Describe las herramientas>El modelo pide una llamada>Comprueba la petición>Ejecuta tu código>Devuelve el resultado
glance: Quién ejecuta el código=tu aplicación|Enlace entre llamada y resultado=un identificador de llamada|Imprescindible=comprobaciones y un límite de turnos
anchors: qué es function calling|uso de herramientas en LLM|cómo funciona function calling|que la IA llame a una función
sources: Claude: visión general del uso de herramientas|https://platform.claude.com/docs/en/agents-and-tools/tool-use/overview;;Claude: definir herramientas|https://platform.claude.com/docs/en/agents-and-tools/tool-use/define-tools;;Claude: gestionar llamadas a herramientas|https://platform.claude.com/docs/en/agents-and-tools/tool-use/handle-tool-calls;;OpenAI: function calling|https://developers.openai.com/api/docs/guides/function-calling;;Gemini API: function calling|https://aistudio.google.com/docs/function-calling
related: agents, structured-output, mcp-config-errors, mcp, prompt-injection
level: Intermedio
value: Un bucle de herramientas probado sin conexión que gestiona llamadas paralelas, herramientas desconocidas, búsquedas fallidas y acciones de escritura rechazadas, más un mapa de los nombres de campo en tres API.
format: explainer-deep
opening: definition-contrast
date: 2027-01-26
publish_at: 2027-01-26T11:00
verified: 2026-12-05
code_test: run
approved: 2026-12-05 owner standing rule 2026-12-04: web articles publish when QA passes; translation reviewed by a separate AI agent (owner decision 2026-12-05 relayed by coordinating session: no native review)
---

Function calling, también llamado uso de herramientas, permite que un modelo de lenguaje **pida** a tu programa que ejecute una función. No permite que el modelo la ejecute. Tú describes las funciones, el modelo responde con un nombre y unos argumentos, tu código decide si ejecutarla y le devuelves el resultado para que el modelo termine su respuesta.

Esa diferencia importa. El modelo propone; tu aplicación actúa, y tu aplicación es responsable de lo que ocurra.

## El viaje de ida y vuelta en palabras sencillas

Imagina que un cliente pregunta a un bot de soporte dónde está el pedido A100. El modelo nunca ha visto tu base de datos. El intercambio es así:

1. Tu app envía la pregunta junto con la descripción de una herramienta `get_order`.
2. El modelo responde, en la práctica, «llama a `get_order` con `order_id` A100».
3. Tu código busca el pedido.
4. Tu app envía una nueva petición que contiene los mensajes anteriores y el resultado.
5. El modelo escribe la respuesta o pide otra herramienta.

Los pasos 2 a 4 pueden repetirse. Un bucle que sigue hasta que el modelo deja de pedir es el núcleo de la mayoría de los [agentes de IA](@guide:agents).

Esto es distinto de la [salida JSON estructurada](@guide:structured-output). La salida estructurada da forma a la **respuesta** que recibes. Function calling es una **petición de acción** en mitad de una conversación.

## Qué contiene la definición de una herramienta

Una definición tiene tres partes: un nombre, una descripción y un esquema para los parámetros. En la API de Claude son `name`, `description` e `input_schema`, y la [documentación](https://platform.claude.com/docs/en/agents-and-tools/tool-use/define-tools) dice que las descripciones detalladas son con diferencia el factor más importante en el rendimiento de las herramientas.

Una descripción débil dice «Obtiene un pedido». Una útil dice qué devuelve la herramienta, cuándo usarla, cuándo no y qué forma tiene cada argumento. Por ejemplo:

```text
get_order: Busca un pedido por su identificador (una letra seguida de dígitos).
Devuelve el estado y la ciudad de destino. Úsala cuando el usuario pregunte por
un pedido concreto. No puede buscar por nombre de cliente y no cambia nada.
```

Pon las reglas de comportamiento de todo el asistente en el prompt del sistema, y las reglas sobre una función en la descripción de esa función.

## La misma idea, tres juegos de nombres

Estos nombres se leyeron en las páginas oficiales el 2026-12-05. Revisa la página antes de copiarlos.

| | [API de Claude](https://platform.claude.com/docs/en/agents-and-tools/tool-use/handle-tool-calls) | [OpenAI Responses](https://developers.openai.com/api/docs/guides/function-calling) | [API de Gemini](https://aistudio.google.com/docs/function-calling) |
| --- | --- | --- | --- |
| El modelo pide | bloque `tool_use` | elemento `function_call` | paso `function_call` |
| Argumentos | objeto `input` | `arguments`, una cadena JSON que hay que analizar | `arguments` |
| Identificador de llamada | `id` | `call_id` | `id` |
| Tú respondes | `tool_result` con `tool_use_id` | `function_call_output` con `call_id` | `function_result` con `call_id` |

En la API de Claude, una respuesta que quiere una herramienta de cliente tiene `stop_reason: "tool_use"`. Los resultados van en un mensaje `user` que llega inmediatamente después del mensaje del asistente, con un resultado por cada llamada y los bloques de resultado colocados antes de cualquier texto.

Claude también ofrece **herramientas de servidor**, como la búsqueda web, que se ejecutan del lado de Anthropic. Este artículo trata de las herramientas que se ejecutan en tu código.

## Un bucle de herramientas que puedes ejecutar

El script usa solo la biblioteca estándar de Python, sin clave y sin red. Un modelo simulado con respuestas fijas hace de sustituto y usa bloques al estilo de Claude. Pide dos búsquedas a la vez, luego una cancelación y después una herramienta que no existe.

```python
import json

ORDERS = {"A100": {"status": "shipped", "city": "Da Nang"}}
sent = []

def get_order(order_id):
    if order_id not in ORDERS:
        raise LookupError("no order with id " + order_id)
    return ORDERS[order_id]

def cancel_order(order_id):
    sent.append(order_id)
    return {"cancelled": order_id}

# name: (function, required string arguments, changes data?)
TOOLS = {
    "get_order": (get_order, ("order_id",), False),
    "cancel_order": (cancel_order, ("order_id",), True),
}

def run_tool(call, approve):
    def result(content, error=False):
        return {"type": "tool_result", "tool_use_id": call["id"],
                "content": content, "is_error": error}
    if call["name"] not in TOOLS:
        return result("unknown tool: " + call["name"], True)
    function, required, writes = TOOLS[call["name"]]
    args = call["input"]
    if (not isinstance(args, dict) or set(args) != set(required)
            or not all(isinstance(args[k], str) for k in required)):
        return result("expected string arguments: " + ", ".join(required), True)
    if writes and not approve(call["name"], args):
        return result("the user did not approve this action", True)
    try:
        return result(json.dumps(function(**args)))
    except LookupError as error:
        return result(str(error), True)

def agent(model, question, approve, max_turns=5):
    messages = [{"role": "user", "content": question}]
    for _ in range(max_turns):
        reply = model(messages)
        messages.append({"role": "assistant", "content": reply["content"]})
        if reply["stop_reason"] != "tool_use":
            return reply["content"][0]["text"], messages
        results = [run_tool(block, approve)
                   for block in reply["content"] if block["type"] == "tool_use"]
        messages.append({"role": "user", "content": results})
    raise RuntimeError("too many tool turns")

def use(call_id, name, **args):
    return {"type": "tool_use", "id": call_id, "name": name, "input": args}

# A scripted stand-in for the model, so the run is offline and repeatable.
script = iter([
    {"stop_reason": "tool_use", "content": [use("t1", "get_order", order_id="A100"),
                                            use("t2", "get_order", order_id="Z999")]},
    {"stop_reason": "tool_use", "content": [use("t3", "cancel_order", order_id="A100")]},
    {"stop_reason": "tool_use", "content": [use("t4", "delete_everything")]},
    {"stop_reason": "end_turn", "content": [
        {"type": "text", "text": "A100 has shipped. I did not cancel it."}]},
])

answer, history = agent(lambda messages: next(script), "Where is A100? And Z999?",
                        approve=lambda name, args: False)
for message in history:
    if message["role"] == "user" and isinstance(message["content"], list):
        for item in message["content"]:
            print(item["tool_use_id"], "error" if item["is_error"] else "ok", item["content"])
print(answer)
assert sent == []
```

Guárdalo como `tool_loop.py` y ejecuta `python3 tool_loop.py`. Nuestra ejecución del 2026-12-05 imprimió:

```text
t1 ok {"status": "shipped", "city": "Da Nang"}
t2 error no order with id Z999
t3 error the user did not approve this action
t4 error unknown tool: delete_everything
A100 has shipped. I did not cancel it.
```

Lee la salida línea por línea:

- `t1` funcionó, así que los datos vuelven como un resultado normal.
- `t2` falló. El bucle no se cae; devuelve el motivo con `is_error`, para que un modelo pueda corregirse o avisar al usuario.
- `t3` cambiaría datos, y la función `approve` dijo que no. No se canceló nada, algo que comprueba el `assert` final.
- `t4` no está en la lista. Solo pueden ejecutarse los nombres que registraste.

Esto prueba el bucle y sus protecciones, no el criterio de ningún modelo. Para usar una API real, sustituye la `lambda` por una función que envíe `messages` y tus definiciones de herramientas, y devuelva el `content` y el `stop_reason` de la respuesta. El ejemplo lee el primer bloque como texto final y solo gestiona `LookupError`; el código real debería buscar bloques de texto, gestionar otros motivos de parada y capturar los errores que tus funciones puedan lanzar de verdad.

## Reglas antes de dejar que toque algo real

El esquema le dice al modelo qué enviar. Tu código aún tiene que comprobarlo.

- **Lista blanca de nombres.** Busca la función en un diccionario. Nunca pases una cadena elegida por el modelo a `eval`, a `getattr` sobre un módulo o a una shell.
- **Valida los argumentos.** Comprueba tipos, rangos y propiedad. Un identificador de pedido bien formado puede pertenecer a otro cliente.
- **Toma la identidad de la sesión, no del modelo.** El identificador de usuario debe venir de tu sistema de inicio de sesión, nunca de un argumento de herramienta.
- **Protege las escrituras.** Borrar, pagar y enviar necesitan confirmación humana o una regla fija en el código.
- **Limita los turnos.** El ejemplo se detiene tras cinco. Sin un límite, un bucle confundido sigue gastando.
- **Mantén pequeños los resultados.** Devuelve los campos que el modelo necesita, no toda la fila de la base de datos.

Los resultados de las herramientas a menudo traen texto de fuera, como correos o páginas web. La recomendación de Anthropic es tratar ese contenido como no fiable, porque puede contener instrucciones dirigidas al modelo. Lee sobre la [defensa contra la inyección de prompts](@guide:prompt-injection) antes de conectar una herramienta que lee texto de otras personas con una herramienta que puede actuar.

Para una versión imprimible de las preguntas de diseño, consulta la [lista de verificación de diseño de agentes](@res:agents).

**Cuándo esto no se aplica:** Si tu programa ya sabe qué función llamar, llámala. Un paso fijo como «obtén el pedido y luego resúmelo» no necesita que el modelo decida: haz tú la búsqueda y pon el resultado en el prompt. Es más barato de probar y tiene menos formas de fallar.

El uso de herramientas se gana su sitio cuando la elección depende de lo que escribió la persona. Si quieres compartir las mismas herramientas entre varias aplicaciones de IA, mira [MCP](@guide:mcp), un protocolo para exponerlas.

## Para ir más a fondo

**Las definiciones cuestan tokens.** Los nombres, las descripciones y los esquemas se envían como entrada, igual que los bloques de llamada y resultado. Mira [qué son los tokens](@guide:tokens) y usa el [estimador de coste de agentes](/es/apps/agent-cost-estimator/) para ver cómo crece un bucle que reenvía el historial.

**Demasiadas herramientas perjudican la selección.** OpenAI sugiere, como orientación flexible, mantener menos de 20 funciones disponibles al comienzo de un turno. La página de Gemini dice que la precisión de selección baja a medida que crecen los candidatos. Fusiona las casi duplicadas y carga las herramientas raras solo cuando hagan falta.

**Esquemas estrictos.** Claude y OpenAI ofrecen `strict: true`. En OpenAI, el modo estricto exige `additionalProperties: false` en cada objeto y que todas las propiedades figuren en `required`; un valor opcional se expresa permitiendo `null`. El modo estricto limita la forma, no que los valores sean sensatos. Si los argumentos llegan como una cadena rota mientras depuras a mano, el [reparador de JSON](/es/apps/llm-json-fixer/) puede ayudarte a ver por qué.

**Controlar la elección.** Cada API tiene un ajuste `tool_choice`: automático, forzado o ninguno, con grafías distintas. Anthropic documenta que algunos modelos rechazan el uso forzado de herramientas, así que compruébalo antes de depender de ello.

**Llamadas paralelas.** Una sola respuesta puede contener varias llamadas. Gestiónalas todas. Ejecuta las lecturas juntas si quieres, pero piensa en el orden antes de ejecutar escrituras en paralelo.

**Reintentos.** La API del modelo puede rechazar una petición en mitad de un bucle. Reintenta la petición a la API, no las herramientas que ya se ejecutaron, y consulta [cómo gestionar los límites 429](@guide:rate-limit-429). Para las herramientas de escritura, registra qué identificadores de llamada has ejecutado para que un reinicio no los repita.

**Mídelo.** Mantén una lista de preguntas con la herramienta y los argumentos que esperas, incluidas preguntas en las que no se deba llamar a ninguna. Vuelve a ejecutarla tras cualquier cambio en descripciones o modelos, como en la [evaluación de LLM para principiantes](@guide:llm-eval).

## Preguntas frecuentes

### ¿El modelo ejecuta mi código?

No en las herramientas que tú defines. Devuelve una petición y tu aplicación la ejecuta. Las herramientas de servidor que ofrece un proveedor son la excepción: se ejecutan en la infraestructura del proveedor.

### ¿Es function calling lo mismo que un agente?

No. Una llamada y una respuesta es function calling. Un agente suele repetir el bucle, eligiendo el siguiente paso a partir de resultados anteriores hasta alcanzar un objetivo o un límite.

### ¿Qué debo devolver cuando falla una herramienta?

Devuelve un error breve y concreto, como qué identificador no se encontró. En la API de Claude, pon `is_error` en true. No incluyas trazas de pila ni secretos.

### ¿Por qué la API rechaza mi resultado de herramienta?

En la API de Claude, las causas habituales son que falta un resultado para una de las llamadas, que hay otro mensaje entre la llamada y el resultado o que hay texto antes de los bloques de resultado.

### ¿Puede el modelo inventar valores de argumentos?

Sí. Anthropic señala que cuando falta en la petición un valor obligatorio, un modelo puede deducirlo. Valida y pregunta al usuario cuando importe.
