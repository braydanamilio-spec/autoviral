---
id: what-is-api
title: ¿Qué es una API? Guía sencilla para usuarios de IA
description: Una API permite que un programa pida algo a otro. Mira peticiones, claves, códigos de estado y costes, con una demo en Python sin conexión.
order: 228
category: basics
tags: API|HTTP|herramientas de IA
tagkeys: api|http|ai-tools
flow: Tu programa>Petición con clave>El servidor la revisa>Respuesta con estado>Tu código la lee
glance: API=un contrato entre programas|Petición=método, dirección, cabeceras, cuerpo|Clave=trátala como una contraseña
anchors: qué es una API|API explicada para principiantes|clave de API de IA|cómo funciona una API
sources: MDN: API (glosario)|https://developer.mozilla.org/en-US/docs/Glossary/API;;MDN: visión general de HTTP|https://developer.mozilla.org/en-US/docs/Web/HTTP/Guides/Overview;;MDN: códigos de estado HTTP|https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Status;;Visión general de la API de Claude|https://platform.claude.com/docs/en/api/overview;;Centro de ayuda de Claude: por qué la API se factura aparte|https://support.claude.com/en/articles/9876003-i-have-a-paid-claude-subscription-pro-max-team-or-enterprise-plans-why-do-i-have-to-pay-separately-to-use-the-claude-api-and-console
related: api-key-safety, tokens, n8n-pricing-api-community, function-calling, automation
level: Principiante
value: Explica qué es una API a través de las decisiones de quien usa herramientas de IA (chat o API, claves, facturación), con una demo de petición y respuesta sin conexión que cubre nueve casos de fallo.
format: explainer-deep
opening: question
date: 2027-02-22
publish_at: 2027-02-22T11:00
verified: 2026-12-05
code_test: run
approved: 2026-12-05 owner standing rule 2026-12-04: web articles publish when QA passes; translation reviewed by a separate AI agent (owner decision 2026-12-05 relayed by coordinating session: no native review)
---

¿Por qué una herramienta te pide pegar una «clave de API» cuando ya tienes una cuenta de chat que funciona? Porque son dos puertas distintas. Una **API** (interfaz de programación de aplicaciones) es la puerta para el software: un conjunto de reglas que permite que un programa pida algo a otro programa y obtenga una respuesta predecible. La ventana de chat es la puerta para las personas. La clave le dice al servicio qué cuenta está llamando a la puerta del software.

En la práctica, usar una API de IA significa que tu programa envía una **petición** por la web, el servicio comprueba la clave, hace el trabajo y devuelve una **respuesta** con un código de estado y datos. El resto de esta guía desmonta esa frase.

## La idea, sin la jerga

El [glosario de MDN](https://developer.mozilla.org/en-US/docs/Glossary/API) describe una API como funciones y reglas dentro de un programa que permiten que otro software interactúe con él, en contraposición a una persona que usa la pantalla. También la llama un contrato sencillo.

«Contrato» es la palabra útil. El proveedor indica qué puedes pedir, en qué forma y qué recibes a cambio. No necesitas saber cómo se hace el trabajo por dentro. Mientras ambas partes cumplan el contrato, el proveedor puede cambiar sus tripas y tu programa sigue funcionando.

El término es más amplio que los servicios web. Un navegador ofrece API para la cámara o tu ubicación. Cuando las herramientas de IA dicen «API», normalmente se refieren a una **API web**: el contrato se usa enviando mensajes por HTTP, el mismo protocolo que usa tu navegador para cargar páginas.

## ¿Aplicación de chat o API?

| Pregunta | Aplicación de chat | API |
| --- | --- | --- |
| Quién la maneja | Tú, escribiendo | Tu programa, o una herramienta que actúa por ti |
| Qué envías | Un mensaje | Datos estructurados, normalmente JSON |
| Qué recibes | Texto en pantalla | Datos que tu código puede leer |
| Qué te identifica | Un inicio de sesión | Una clave o token de acceso |
| Sirve para | Pensar, redactar, preguntas puntuales | Repetir la misma tarea, conectar sistemas |

No des por hecho que una suscripción de chat cubre el uso de la API. En el caso de Claude, el [artículo de ayuda de Anthropic](https://support.claude.com/en/articles/9876003-i-have-a-paid-claude-subscription-pro-max-team-or-enterprise-plans-why-do-i-have-to-pay-separately-to-use-the-claude-api-and-console) dice que los planes de pago y la Console son productos separados y que la API se factura aparte; también dice que algunos planes incluyen créditos de API mensuales. Otros proveedores fijan sus propias condiciones, así que lee la página de precios antes de conectar nada.

## Qué hay dentro de una petición

La [visión general de HTTP de MDN](https://developer.mozilla.org/en-US/docs/Web/HTTP/Guides/Overview) enumera las partes. Dicho en lenguaje cotidiano:

- **Método:** el tipo de acción. `GET` suele leer algo; `POST` envía datos para que se procesen.
- **Dirección (URL):** qué servicio y qué función. La dirección de cada función suele llamarse endpoint.
- **Cabeceras:** etiquetas en el sobre, como quién eres y en qué formato está el contenido.
- **Cuerpo:** el contenido en sí, por ejemplo tu texto y los ajustes, escrito como JSON.

Un ejemplo real del contrato: la [visión general de la API de Claude](https://platform.claude.com/docs/en/api/overview) da la dirección base `api.anthropic.com`, indica `POST /v1/messages` para enviar mensajes y nombra las cabeceras que necesita una petición HTTP directa, entre ellas una credencial, `anthropic-version` y `content-type`. Las bibliotecas cliente oficiales (SDK) añaden la mayoría por ti.

JSON es simplemente texto con campos con nombre, como `{"text": "hello"}`. Si quieres que la propia respuesta de un modelo siga una forma fija, eso es otro tema: consulta [JSON fiable de un LLM](@guide:structured-output).

## Qué recibes de vuelta

Una respuesta lleva un **código de estado**, cabeceras y normalmente un cuerpo. Lee primero el código. Estos significados siguen la [referencia de códigos de estado de MDN](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Status):

| Código | Significado | Tu primer paso |
| --- | --- | --- |
| 200 | La petición tuvo éxito | Lee el cuerpo |
| 400 | El servidor no procesa una petición mal formada | Revisa el cuerpo y los campos |
| 401 | Sin autenticar | Comprueba que la clave está y es correcta |
| 403 | Te conoce, pero no tienes permiso | Revisa los permisos de la cuenta |
| 404 | Recurso no encontrado | Revisa la dirección |
| 429 | Demasiadas peticiones en un periodo | Baja el ritmo; consulta [cómo manejar errores 429](@guide:rate-limit-429) |
| 500 | El servidor tuvo un problema inesperado | Espera y reintenta un número limitado de veces |

Un 200 significa que el intercambio funcionó. No significa que la respuesta de una IA sea cierta. Comprueba las afirmaciones importantes, porque los modelos pueden [inventarse cosas](@guide:hallucination).

## Pruébalo sin conexión (ejecutable)

Este script necesita Python 3.9 o posterior, sin red y sin ninguna clave real. Construye un objeto de petición auténtico, pero nunca lo envía. Una función llamada `fake_server` hace de la otra parte y «resume» devolviendo la primera frase. No interviene ninguna IA: se trata de ver el contrato.

```python
import json
from urllib.parse import urlsplit
from urllib.request import Request

DEMO_KEY = "demo-key-not-real"
MAX_BODY = 10_000

def fake_server(request):
    """Plays the server: reads one request, returns (status, dict). No network."""
    url = urlsplit(request.full_url)
    if url.path != "/v1/summaries":
        return 404, {"error": "no such endpoint"}
    if request.get_method() != "POST":
        return 405, {"error": "use POST"}
    if request.get_header("Authorization") != "Bearer " + DEMO_KEY:
        return 401, {"error": "missing or wrong key"}
    raw = request.data or b""
    if len(raw) > MAX_BODY:
        return 413, {"error": "body too large"}
    try:
        body = json.loads(raw)
    except (ValueError, RecursionError):
        return 400, {"error": "body is not valid JSON"}
    text = body.get("text") if isinstance(body, dict) else None
    if not isinstance(text, str) or not text.strip():
        return 400, {"error": "field 'text' must be a non-empty string"}
    first = text.strip().split(".")[0]
    return 200, {"summary": first, "characters_in": len(text)}

def build(text, key=DEMO_KEY, path="/v1/summaries", method="POST", raw=None):
    data = raw if raw is not None else json.dumps({"text": text}).encode("utf-8")
    headers = {"Authorization": "Bearer " + key, "Content-Type": "application/json"}
    return Request("https://api.example.com" + path, data=data, headers=headers, method=method)

request = build("An API is a contract. The rest is detail.")
print(request.get_method(), request.full_url)
status, reply = fake_server(request)
print(status, reply)
assert status == 200 and reply["summary"] == "An API is a contract"

cases = [
    ("wrong key", build("hi", key="oops"), 401),
    ("wrong path", build("hi", path="/v1/summary"), 404),
    ("wrong method", build("hi", method="GET"), 405),
    ("broken JSON", build("", raw=b'{"text": '), 400),
    ("not an object", build("", raw=b'["hi"]'), 400),
    ("empty text", build("   "), 400),
    ("number as text", build(42), 400),
    ("bad bytes", build("", raw=b"\xff\xfe\x00"), 400),
    ("too large", build("x" * 20_000), 413),
]
for name, bad_request, expected in cases:
    status, reply = fake_server(bad_request)
    assert status == expected, (name, status, reply)
    print(f"{name}: {status} {reply['error']}")
```

Guárdalo como `try_api.py` y ejecuta `python3 try_api.py`. Salida de nuestra ejecución el 2026-12-05:

```text
POST https://api.example.com/v1/summaries
200 {'summary': 'An API is a contract', 'characters_in': 41}
wrong key: 401 missing or wrong key
wrong path: 404 no such endpoint
wrong method: 405 use POST
broken JSON: 400 body is not valid JSON
not an object: 400 field 'text' must be a non-empty string
empty text: 400 field 'text' must be a non-empty string
number as text: 400 field 'text' must be a non-empty string
bad bytes: 400 body is not valid JSON
too large: 413 body too large
```

Cambia una cosa cada vez y predice el código antes de ejecutar. Las aserciones detendrán el script si un caso deja de comportarse como se describe. Fíjate en el orden de las comprobaciones: dirección, método, clave, tamaño y después contenido. Los servicios reales eligen su propio orden y sus códigos, así que sigue su documentación.

## Claves, coste y límites

Una clave de API funciona como una contraseña que puede gastar dinero. Mantenla fuera de capturas de pantalla, documentos compartidos, código de front-end y Git. Nuestra guía para [guardar claves de API con seguridad](@guide:api-key-safety) explica dónde ponerla y qué hacer tras una filtración.

Las API de IA suelen facturarse según la cantidad de texto procesado, contada en [tokens](@guide:tokens). La [guía rápida de tokens](@res:tokens) te ayuda a estimar. Los proveedores también limitan lo rápido que puedes llamar y, en algunos casos, cuánto puedes gastar; la visión general de Claude enlazada arriba menciona ambos tipos de límite.

Todo lo que pongas en una petición sale de tu ordenador. Antes de enviar datos de clientes o personales, lee las condiciones de datos del proveedor y repasa la [lista de uso seguro de la IA](@res:safety).

## Dónde encuentras API sin escribir código

Las herramientas de automatización conectan aplicaciones a través de sus API y esconden la petición detrás de un formulario. Cuando una de estas herramientas pide una clave, llamará al servicio con tu cuenta. La guía de automatización con IA para principiantes muestra cómo encajan los pasos.

Los modelos de IA también pueden pedir a tu programa que ejecute una función, que a su vez puede llamar a una API. Eso es [function calling](@guide:function-calling). Y [MCP](@guide:mcp) es un protocolo compartido para conectar aplicaciones de IA con herramientas y datos, de modo que no haya que inventar cada conexión desde cero.

También existe la dirección inversa. Con una API, tu programa pregunta. Con un webhook, el otro servicio te llama cuando ocurre algo.

## Cuándo no necesitas una API

Si haces una tarea unas pocas veces al mes y lees tú cada respuesta, una aplicación de chat suele bastar. Una API añade una clave que proteger, una factura que vigilar y errores que manejar. Empieza a compensar cuando la misma forma de entrada llega una y otra vez, o cuando el resultado tiene que ir directo a otro sistema.

## Para ir más a fondo

Muchas API web se describen como REST o RESTful, como Anthropic describe la suya. De manera informal, significa que los recursos tienen direcciones y actúas sobre ellos con métodos HTTP. Es un estilo de diseño, no una garantía de que dos API se parezcan.

Tres detalles importan cuando tu código se ejecuta sin supervisión. **Tiempos de espera:** decide cuánto esperar. **Reintentos:** repetir una lectura suele ser inofensivo, pero repetir un `POST` puede hacer el trabajo, y cobrarlo, dos veces. Comprueba si el proveedor documenta una forma de marcar una repetición. **Versiones:** algunas API te piden indicar una versión, como hace la cabecera `anthropic-version`, para que el comportamiento no cambie sin avisarte.

Los resultados grandes suelen dividirse en páginas. La visión general de Claude describe endpoints de listado que devuelven una página y un cursor para la siguiente. Si a tu informe parecen faltarle filas, busca la paginación antes de sospechar de los datos.

## Preguntas frecuentes

### ¿Es una API lo mismo que un sitio web?

No. Un sitio web devuelve páginas para que las lean personas. Una API web devuelve datos para programas. Una empresa suele ofrecer ambas, con reglas separadas.

### ¿Necesito saber programar para usar una API?

No siempre. Muchas herramientas solo necesitan que pegues una clave. Aun así, saber leer códigos de estado y saber qué datos envías ayuda cuando algo falla.

### ¿Es seguro compartir una clave de API con un compañero?

Mejor no. Da a cada persona o herramienta su propia clave cuando el proveedor lo permita, para poder revocar una sin romper las demás.

### ¿Por qué mi petición funcionaba ayer y hoy falla?

Lee primero el código de estado y el mensaje de error. Sitios habituales donde mirar: una clave caducada o revocada, un límite de frecuencia o de gasto, un cambio de dirección o de nombre de modelo, y un problema del lado del proveedor.
