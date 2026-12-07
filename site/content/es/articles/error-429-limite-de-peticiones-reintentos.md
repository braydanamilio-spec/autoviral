---
id: rate-limit-429
title: Error 429 en una API: reintenta con backoff en Python
description: Espera lo que indique Retry-After; si no, usa backoff con jitter y detente ante errores de cuota. Una función de reintento probada para API de LLM.
order: 209
category: agents-tools
tags: límite de peticiones|HTTP 429|reintentos
tagkeys: rate-limit|http-429|retry
flow: Lee estado y cuerpo>¿Se puede reintentar?>Usa Retry-After>Si no, backoff con jitter>Para al agotar el presupuesto
glance: Primera opción=obedecer Retry-After|Alternativa=backoff exponencial con jitter|Nunca reintentar=errores de gasto o cuota
anchors: error 429 rate limit|429 Too Many Requests en una API|backoff exponencial en Python|reintentos en una API de LLM
sources: Claude: límites de uso|https://platform.claude.com/docs/en/api/rate-limits;;Claude: errores y reintentos|https://platform.claude.com/docs/en/api/errors;;OpenAI: límites de uso|https://developers.openai.com/api/docs/guides/rate-limits;;Gemini API: límites de uso|https://aistudio.google.com/docs/rate-limits;;RFC 6585: estado 429|https://www.rfc-editor.org/rfc/rfc6585#section-4;;RFC 9110: Retry-After|https://www.rfc-editor.org/rfc/rfc9110.html;;Python: urllib.error|https://docs.python.org/3/library/urllib.error.html
related: function-calling, caching, llm-tokens-per-second, agent-skills, tokens, agent-cost
level: Intermedio
value: Una función de reintento probada con lectura de Retry-After, jitter, presupuesto de tiempo y detección de límite de gasto, más una tabla que separa los tipos de 429.
format: decision-tree
opening: question
date: 2027-01-27
publish_at: 2027-01-27T11:00
verified: 2026-12-05
code_test: run
approved: 2026-12-05 owner standing rule 2026-12-04: web articles publish when QA passes; translation reviewed by a separate AI agent (owner decision 2026-12-05 relayed by coordinating session: no native review)
---

¿Recibiste `429 Too Many Requests` de una API? **Espera y reintenta un número limitado de veces.** Si la respuesta trae una cabecera `Retry-After`, espera al menos ese tiempo. Si no, duplica un retardo base tras cada fallo, añade aleatoriedad y ponle un tope. Pero lee antes el cuerpo del error: algunos 429 significan un límite de gasto o de cuota, y ningún número de reintentos los arregla.

## Lo que dice realmente el código

[RFC 6585](https://www.rfc-editor.org/rfc/rfc6585#section-4) define el 429 como el estado que indica que el usuario ha enviado demasiadas peticiones en un tiempo dado. La respuesta puede incluir `Retry-After`. El estándar no dice cómo cuenta un servidor las peticiones ni cómo te identifica, así que cada API tiene sus propias reglas.

Con las API de modelos de lenguaje, «demasiadas» a menudo no se refiere al número de peticiones. La [API de Claude](https://platform.claude.com/docs/en/api/rate-limits) mide peticiones, tokens de entrada y tokens de salida por minuto. [OpenAI](https://developers.openai.com/api/docs/guides/rate-limits) enumera peticiones y tokens por minuto y por día, entre otros. [Gemini](https://aistudio.google.com/docs/rate-limits) suele medir peticiones por minuto, tokens de entrada por minuto y peticiones por día, aplicados por proyecto y no por clave de API. El primer límite que alcances es el que te detiene.

Así que diez peticiones muy largas pueden quedar limitadas mientras cien cortas pasan. [Qué son los tokens](@guide:tokens) explica la unidad, y el [contador de tokens de IA](/es/apps/ai-token-counter/) te ayuda a estimar el tamaño de un prompt.

## Decide antes de reintentar

Recorre esta lista y detente en la primera coincidencia.

1. **¿El cuerpo menciona un límite de gasto, cuota o facturación?** Detente y avisa a una persona.
2. **¿La respuesta dice `Retry-After`?** Espera al menos ese tiempo.
3. **¿El error es temporal (429, 500, 502, 503, 504 o el 529 de Claude)?** Aplica backoff con jitter.
4. **¿Es otra cosa, como 400, 401 o 403?** Corrige la petición o la clave. Reintentar repite el error.
5. **¿Sin intentos o sin tiempo?** Abandona de forma ordenada y guarda el trabajo para más tarde.

| Lo que ves | Significado | Acción |
| --- | --- | --- |
| 429 con `Retry-After` | Límite temporal | Espera y reintenta |
| Claude `enforced_spend_limit_reached` | Tope de gasto mensual del nivel | Detente; no se envía `retry-after` |
| OpenAI `insufficient_quota` o `billing_hard_limit_reached` | Cuota o facturación | Debe actuar una persona |
| Claude `ramp_limit_exceeded` | El uso subió demasiado bruscamente | Espera y luego aumenta gradualmente |
| OpenAI `slow_down` | El ritmo de peticiones subió demasiado rápido | Reduce el tráfico y sube despacio |
| Claude 529 `overloaded_error` | Servicio sobrecargado | Aplica backoff; no es tu cuota |

Estos nombres proceden de las páginas oficiales leídas el 2026-12-05. Ten en cuenta que el tope de gasto de Claude y su límite ordinario comparten el tipo de error `rate_limit_error`; en la Messages API, `error.details.error_code` permite distinguirlos.

## Una función de reintento que puedes ejecutar

Solo biblioteca estándar. Los dobles de prueba lanzan objetos `urllib.error.HTTPError` reales y el tiempo está simulado, así que funciona sin conexión y al instante.

```python
import io
import json
import random
import time
import urllib.error
from datetime import timezone
from email.message import Message
from email.utils import parsedate_to_datetime

RETRY_STATUS = {429, 500, 502, 503, 504, 529}
HARD_CODES = {"enforced_spend_limit_reached", "insufficient_quota", "billing_hard_limit_reached"}

def retry_after(headers, now):
    value = (headers.get("Retry-After") or "").strip()
    if value.isascii() and value.isdigit():
        return float(value)
    try:
        when = parsedate_to_datetime(value)
    except (TypeError, ValueError):
        return None
    if when.tzinfo is None:
        when = when.replace(tzinfo=timezone.utc)
    return max(0.0, when.timestamp() - now)

def error_codes(error):
    try:
        info = json.loads(error.read())["error"]
        return {info.get("code"), info.get("type"), (info.get("details") or {}).get("error_code")}
    except (ValueError, KeyError, TypeError, AttributeError):
        return set()

def call_with_retry(send, max_attempts=5, budget=60.0, base=1.0, cap=20.0,
                    sleep=time.sleep, clock=time.time, rand=random.uniform):
    start = clock()
    for attempt in range(1, max_attempts + 1):
        try:
            return send()
        except urllib.error.HTTPError as error:
            hint = error.headers.get("x-should-retry")
            retryable = hint == "true" or (hint != "false" and error.code in RETRY_STATUS)
            if not retryable or error_codes(error) & HARD_CODES or attempt == max_attempts:
                raise
            wait = rand(0, min(cap, base * 2 ** (attempt - 1)))
            server = retry_after(error.headers, clock())
            if server is not None:
                wait = server + rand(0, 1)
            if clock() - start + wait > budget:
                raise
            print(f"attempt {attempt}: HTTP {error.code}, waiting {wait:.1f}s")
            sleep(wait)

# Offline test doubles: no network, no real waiting.
def failure(status, headers=None, body=None):
    head = Message()
    for key, value in (headers or {}).items():
        head[key] = value
    data = io.BytesIO(json.dumps(body or {}).encode())
    return urllib.error.HTTPError("https://api.example.test", status, "error", head, data)

def server(*outcomes):
    queue = list(outcomes)
    def send():
        item = queue.pop(0)
        if isinstance(item, Exception):
            raise item
        return item
    return send

now = [0.0]
def run(send, **options):
    now[0] = 0.0
    def sleep(seconds):
        now[0] += seconds
    return call_with_retry(send, sleep=sleep, clock=lambda: now[0],
                           rand=lambda low, high: high, **options)

print(run(server(failure(429, {"Retry-After": "7"}), failure(529), "ok")))

spent = failure(429, body={"error": {"type": "rate_limit_error",
                "details": {"error_code": "enforced_spend_limit_reached"}}})
for name, send, options in [
    ("spend limit", server(spent, "ok"), {}),
    ("bad request", server(failure(400), "ok"), {}),
    ("server says no", server(failure(500, {"x-should-retry": "false"}), "ok"), {}),
    ("wait too long", server(failure(429, {"Retry-After": "3600"}), "ok"), {}),
    ("attempts used up", server(*[failure(429)] * 3), {"max_attempts": 3}),
]:
    try:
        run(send, **options)
    except urllib.error.HTTPError as error:
        print(f"{name}: gave up with HTTP {error.code}")
    else:
        raise AssertionError(name)

assert retry_after({"Retry-After": "Thu, 01 Jan 1970 00:00:30 GMT"}, 10) == 20
assert retry_after({"Retry-After": "soon"}, 0) is None
```

Guárdalo como `retry429.py` y ejecuta `python3 retry429.py`. Nuestra ejecución del 2026-12-05 imprimió:

```text
attempt 1: HTTP 429, waiting 8.0s
attempt 2: HTTP 529, waiting 2.0s
ok
spend limit: gave up with HTTP 429
bad request: gave up with HTTP 400
server says no: gave up with HTTP 500
wait too long: gave up with HTTP 429
attempt 1: HTTP 429, waiting 1.0s
attempt 2: HTTP 429, waiting 2.0s
attempts used up: gave up with HTTP 429
```

En la prueba, la función aleatoria devuelve siempre el límite superior, para que los números se repitan. En el uso real cada espera es distinta.

Para llamar a una API en vivo, haz que `send` sea una función que realice una sola llamada `urllib.request.urlopen` con un `timeout` y devuelva el cuerpo analizado. Python lanza [`HTTPError`](https://docs.python.org/3/library/urllib.error.html) con `code` y `headers`, que es lo que lee la función. Los fallos de red y los tiempos de espera lanzan otras excepciones que este ejemplo no captura; decide tú si es seguro repetirlos.

## Por qué está cada línea

- **`Retry-After` llega en dos formas.** [RFC 9110](https://www.rfc-editor.org/rfc/rfc9110.html) permite un número de segundos o una fecha HTTP. El analizador admite ambas e ignora los valores no válidos.
- **La indicación del servidor gana a tu fórmula.** El ejemplo espera el tiempo indicado más un poco de jitter, nunca menos.
- **El jitter dispersa a los clientes.** Si muchos procesos fallan a la vez y todos duermen exactamente dos segundos, vuelven a chocar juntos.
- **Dos límites, no uno.** Un máximo de intentos y un presupuesto total de tiempo. Si el servidor pide una hora, una petición web no debería quedarse colgada una hora.
- **Se vuelve a lanzar el último error.** Quien llama ve el estado real en lugar de un vago «falló». Su cuerpo ya se ha leído para entonces, así que guárdalo dentro de `error_codes` si quieres registrarlo.

## Revisa tu SDK antes de añadir un bucle

Muchos SDK ya reintentan. Anthropic documenta que su SDK reintenta dos veces por defecto, cubriendo errores de conexión, tiempos de espera, 408, 409, 429 y 500 o superior, y que respeta `retry-after` y `x-should-retry`. Si lo envuelves en tu propio bucle de cinco, una petición lógica puede convertirse en quince. La guía de OpenAI dice lo mismo en términos generales: desactiva los reintentos del SDK o cuéntalos en tus límites.

Los reintentos también se acumulan entre capas. Una cola de trabajos que reintenta un proceso que reintenta un SDK multiplica los tres. Elige una sola capa responsable de reintentar.

## Deja de chocar con el límite

El backoff es recuperación, no planificación de capacidad.

- **Dosifica las peticiones.** La página de Claude dice que un límite por minuto puede aplicarse en intervalos más cortos, así que una ráfaga puede fallar. Reparte el trabajo.
- **Limita la concurrencia.** Usa un número pequeño y fijo de procesos y comparte una sola visión del periodo de enfriamiento.
- **Lee las cabeceras de capacidad restante.** Claude envía cabeceras `anthropic-ratelimit-*`; OpenAI envía `x-ratelimit-*`. Frena antes de llegar a cero.
- **Envía menos tokens.** Recorta el historial y los documentos sin usar. En la API de Claude, los tokens leídos de la caché no cuentan para el límite de tokens de entrada en sus límites por defecto; consulta el [prompt caching](@guide:caching) y la [lista de verificación de caché](@res:caching).
- **Saca el trabajo masivo del camino en vivo.** Las API por lotes tienen sus propios límites.
- **Pide un límite más alto** cuando el tráfico sea real y estable.

Recuerda que las peticiones fallidas no son capacidad gratis: OpenAI indica que las peticiones sin éxito cuentan para tu límite por minuto, así que bombardear el endpoint con peticiones empeora las cosas.

## Reintentos y efectos secundarios

Repetir una lectura es inofensivo. Repetir una acción quizá no. RFC 9110 enumera PUT, DELETE y los métodos seguros como idempotentes; POST no está entre ellos. Un 429 normalmente significa que la petición se rechazó, pero un tiempo de espera agotado te deja sin saber si el trabajo se hizo.

Esto importa en los bucles de agentes. Si un [agente que usa herramientas](@guide:function-calling) ya ha enviado un correo y la siguiente petición al modelo devuelve 429, reintenta solo la petición al modelo. No reinicies todo el bucle ni vuelvas a enviar el correo. Registra lo que ya se hizo, usando una clave de idempotencia si el servicio de destino la admite.

## Cuándo esto no se aplica

Si una persona espera ante la pantalla, las esperas largas son un mal servicio. Muestra que el servicio está ocupado y ofrece reintentar. Si ejecutas trabajos desatendidos, por ejemplo en un primer flujo de automatización, pon el elemento fallido en una cola y avisa a alguien cuando siga fallando.

## Para ir más a fondo

La documentación de Claude dice que su API usa un **cubo de tokens** (token bucket): la capacidad se rellena de forma continua hasta el máximo en lugar de reiniciarse en momentos fijos. Un modelo de rellenado premia el tráfico constante y castiga las ráfagas.

Claude también describe los **límites de rampa**, que pueden devolver 429 aunque sigas por debajo de tus límites por minuto, porque el uso creció bruscamente. El consejo es mantenerte en un nivel que funcione y luego subirlo paso a paso.

Para los tokens de salida, la misma página dice que `max_tokens` no cuenta para el límite de salida de Claude; solo cuentan los tokens realmente generados. No supongas que otros proveedores lo calculan igual.

Por último, registra cada 429 con la hora, el modelo, el código de error, la espera elegida y el identificador de petición si existe. Cuéntalos por hora. Uno aislado es normal; un goteo constante significa que el diseño necesita dosificación, no más reintentos. Las ejecuciones largas de agentes lo hacen más probable porque el historial crece, como se muestra en el [coste de un agente de IA](@guide:agent-cost).

## Preguntas frecuentes

### ¿Cuánto debo esperar tras un 429?

Usa `Retry-After` cuando exista. Sin él, empieza en torno a un segundo, duplica cada vez, añade jitter aleatorio y limita tanto la espera individual como la total. Los números del ejemplo son ejemplos, no reglas del proveedor.

### ¿Por qué recibo 429 si envío pocas peticiones?

Puede que hayas alcanzado un límite de tokens o diario, un límite de ráfaga corta, un límite de rampa o un límite de gasto o cuota. El cuerpo del error y las cabeceras suelen decir cuál.

### ¿Ayuda crear otra clave de API?

No donde los límites se aplican a la organización o al proyecto. Claude los fija a nivel de organización, Gemini por proyecto y OpenAI por organización y proyecto.

### ¿Debo reintentar para siempre?

No. Limita los intentos y el tiempo total, guarda el trabajo e informa del fallo.

### ¿Es lo mismo 429 que 503 o 529?

No. El 429 trata de tu uso. El 503 y el 529 de Claude apuntan a un servicio temporalmente incapaz o sobrecargado. Ambos pueden reintentarse con backoff.
