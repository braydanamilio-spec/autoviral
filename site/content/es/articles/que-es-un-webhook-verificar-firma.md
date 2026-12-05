---
id: webhook
title: ¿Qué es un webhook? Verifica su firma con seguridad
description: Un webhook es un servicio que llama a tu URL cuando pasa algo. Crea un receptor seguro en Python: firma HMAC, cuerpo sin procesar, reenvíos y duplicados.
order: 229
category: workflows
tags: webhook|HMAC|seguridad
tagkeys: webhook|hmac|security
flow: Ocurre un evento>El emisor firma el cuerpo>Verificas los bytes originales>Compruebas antigüedad e ID del evento>Encolas y respondes 2xx
glance: Verifica primero=antes de interpretar o actuar|Compara con=hmac.compare_digest|Gestiona además=reenvíos y duplicados
anchors: qué es un webhook|verificar la firma de un webhook|webhook HMAC en Python|ataque de repetición de webhook
sources: GitHub: validating webhook deliveries|https://docs.github.com/en/webhooks/using-webhooks/validating-webhook-deliveries;;GitHub: best practices for webhooks|https://docs.github.com/en/webhooks/using-webhooks/best-practices-for-using-webhooks;;Stripe: receive events in your webhook endpoint|https://docs.stripe.com/webhooks;;Python: hmac module|https://docs.python.org/3/library/hmac.html;;Python: http.server module|https://docs.python.org/3/library/http.server.html
related: api-key-safety, automation, rate-limit-429, prompt-injection
level: Intermedio
value: Un receptor probado, solo con la biblioteca estándar, que comprueba el vector de prueba publicado por GitHub y luego ensaya sin red manipulación, reenvío, duplicados, cabeceras mal formadas y rotación de claves.
format: mini-project
opening: situation
date: 2027-03-02
publish_at: 2027-03-02T11:00
verified: 2026-12-05
code_test: run
approved: 2026-12-05 owner standing rule 2026-12-04: web articles publish when QA passes; translation reviewed by a separate AI agent (owner decision 2026-12-05 relayed by coordinating session: no native review)
---

El sistema de pedidos de tu tienda necesita saber en el momento en que se confirma un pago, así que le das al servicio de pagos una URL de tu servidor. A partir de entonces, cualquiera que conozca esa URL también puede enviarle un mensaje que diga "pagado". Ese es todo el problema de los webhooks en una sola escena.

Un **webhook** es una petición HTTP, normalmente un `POST`, que un servicio envía a tu URL cuando ocurre algo. Para aceptarlo con seguridad: calcula un HMAC del **cuerpo sin procesar de la petición** con el secreto que compartes con el emisor, compáralo en tiempo constante con la cabecera de firma, rechaza las entregas antiguas o repetidas y solo entonces actúa. En este miniproyecto construyes esas comprobaciones y las atacas tú mismo.

## ¿Webhook o sondeo?

Con una llamada normal a una [API](@guide:what-is-api), tu programa pregunta y el servicio responde. Para enterarte así de eventos nuevos tienes que seguir preguntando, y a eso se le llama sondeo (polling). Un webhook invierte la dirección.

| | Sondear una API | Recibir un webhook |
| --- | --- | --- |
| Quién empieza | Tú | El emisor |
| Necesitas | Un programador de tareas | Una dirección HTTPS pública |
| Riesgo principal | Llamadas desperdiciadas, [límites de frecuencia](@guide:rate-limit-429) | Entregas falsificadas, repetidas o perdidas |
| Cómo te pones al día | En el siguiente sondeo | Reintentos del emisor o una herramienta de reenvío, si la ofrece |

En las herramientas sin código, un webhook suele ser el disparador que inicia un flujo de trabajo. Si es tu caso, empieza por los fundamentos de la automatización con IA y el [planificador de tu primera automatización](@res:automation), y comprueba qué verificaciones de firma hace tu herramienta.

## Cómo funciona la firma

Tú y el emisor compartís un secreto. El emisor pasa el cuerpo por HMAC con SHA-256, usando ese secreto como clave, y pone el resultado en una cabecera. Tú repites el cálculo. Si coinciden, queda demostrado que el emisor conocía el secreto y que los bytes firmados no se modificaron. No oculta el contenido; de eso se encarga HTTPS.

Los proveedores difieren, así que copia la receta exacta de la página del tuyo:

| Proveedor | Cabecera | Qué se firma |
| --- | --- | --- |
| [GitHub](https://docs.github.com/en/webhooks/using-webhooks/validating-webhook-deliveries) | `X-Hub-Signature-256`, el valor empieza por `sha256=` | La carga útil (payload) |
| [Stripe](https://docs.stripe.com/webhooks) | `Stripe-Signature`, con entradas `t=` y `v1=` | La marca de tiempo, un punto y el cuerpo sin procesar |

Cuando el proveedor distribuya una biblioteca oficial, prefiérela. Stripe recomienda sus propias bibliotecas antes que una comprobación manual. Escribir la comprobación a mano una vez sigue siendo la forma más rápida de entender qué puede salir mal.

## El proyecto: qué vas a construir

Nuestra demo usa su propia cabecera, `t=<seconds>,v1=<hex>`, con una forma parecida a la idea de Stripe. **No** es un verificador que puedas usar tal cual con ningún proveedor. Los pasos, en orden:

1. Rechazar un secreto ausente y un cuerpo demasiado grande.
2. Analizar la cabecera de forma estricta: una marca de tiempo y al menos una firma.
3. Calcular el HMAC sobre los bytes exactamente como se recibieron.
4. Comparar con `hmac.compare_digest`.
5. Comprobar que la marca de tiempo está dentro de los cinco minutos.
6. Solo entonces interpretar el JSON y leer el ID del evento.
7. Encolar los eventos nuevos una sola vez y responder rápido.

## El código (ejecutable)

Python 3.9 o posterior, solo biblioteca estándar, sin red. El reloj se pasa como un número para que cada ejecución se comporte igual. La primera comprobación reproduce el secreto, la carga útil y la firma de prueba que publica GitHub.

```python
import hashlib
import hmac
import json
import re

TOLERANCE = 300          # seconds
MAX_BODY = 100_000       # bytes
SECRET = b"test-secret-only-for-this-demo"

def sign(secret, timestamp, body):
    message = str(timestamp).encode("ascii") + b"." + body
    return hmac.new(secret, message, hashlib.sha256).hexdigest()

def verify(secret, header, body, now):
    """Return None if the signature and age are fine, else the reason."""
    if not secret:
        return "server has no secret"
    if len(body) > MAX_BODY:
        return "body too large"
    stamps, signatures = [], []
    for part in (header or "")[:1000].split(","):
        name, _, value = part.strip().partition("=")
        if name == "t":
            stamps.append(value)
        elif name == "v1":
            signatures.append(value)
    if len(stamps) != 1 or not re.fullmatch(r"[0-9]{1,12}", stamps[0]) or not signatures:
        return "malformed header"
    expected = sign(secret, stamps[0], body).encode("ascii")
    if not any(hmac.compare_digest(expected, s.encode("utf-8", "replace")) for s in signatures):
        return "bad signature"
    if abs(now - int(stamps[0])) > TOLERANCE:
        return "timestamp outside tolerance"
    return None

def receive(header, body, now, seen, queue):
    """Return an HTTP status code. Slow work happens later, from the queue."""
    problem = verify(SECRET, header, body, now)
    if problem:
        print("  rejected:", problem)
        return 413 if problem == "body too large" else 401
    try:
        event = json.loads(body)
        event_id = event["id"]
    except (ValueError, KeyError, TypeError, RecursionError):
        return 400
    if not isinstance(event_id, str) or not event_id:
        return 400
    if event_id in seen:
        return 200               # already accepted: say OK, do nothing
    queue.append(event)
    seen.add(event_id)
    return 200

# Check the HMAC itself against the test values GitHub publishes.
github = hmac.new(b"It's a Secret to Everybody", b"Hello, World!", hashlib.sha256).hexdigest()
assert github == "757107ea0eb2509fc211221cce984b8a37570b6d7586c22c46f4379c8b043e17"
print("GitHub test vector: ok")

NOW = 1_800_000_000          # a fixed clock, so every run is the same
body = b'{"id": "evt_1", "type": "order.paid", "amount": 25}'
header = f"t={NOW},v1={sign(SECRET, NOW, body)}"
seen, queue = set(), []

def check(label, expected, head, data, now=NOW):
    status = receive(head, data, now, seen, queue)
    print(label, status)
    assert status == expected, label

def signed(data, stamp=NOW):
    return f"t={stamp},v1={sign(SECRET, stamp, data)}"

check("valid delivery", 200, header, body)
check("same delivery again", 200, header, body)
check("body changed", 401, header, body.replace(b"25", b"2500"))
check("re-serialised JSON", 401, header, json.dumps(json.loads(body), indent=2).encode())
check("old delivery replayed", 401, header, body, now=NOW + 301)
check("no header", 401, None, body)
check("non-ASCII signature", 401, f"t={NOW},v1=chữ-ký", body)
check("timestamp not a number", 401, "t=abc,v1=00", body)
check("two timestamps", 401, "t=1," + header, body)
check("old key plus new key", 200, f"t={NOW},v1=00,v1={sign(SECRET, NOW, body)}", body)
check("signed but not JSON", 400, signed(b"hello"), b"hello")
check("signed but no id", 400, signed(b"[1]"), b"[1]")
check("body too large", 413, header, b"x" * 100_001)
assert verify(b"", header, body, NOW) == "server has no secret"
assert len(queue) == 1
print("events queued:", len(queue))
```

Guárdalo como `hook.py` y ejecuta `python3 hook.py`. Salida de nuestra ejecución del 2026-12-05:

```text
GitHub test vector: ok
valid delivery 200
same delivery again 200
  rejected: bad signature
body changed 401
  rejected: bad signature
re-serialised JSON 401
  rejected: timestamp outside tolerance
old delivery replayed 401
  rejected: malformed header
no header 401
  rejected: bad signature
non-ASCII signature 401
  rejected: malformed header
timestamp not a number 401
  rejected: malformed header
two timestamps 401
old key plus new key 200
signed but not JSON 400
signed but no id 400
  rejected: body too large
body too large 413
events queued: 1
```

## Interpreta los resultados

**Cuerpo modificado.** Alterar el importe rompe la firma.

**JSON reserializado.** Los datos son idénticos, pero cambian los espacios, así que cambian los bytes. Este es el error que hay que vigilar en los frameworks web: interpretan el cuerpo por ti y entonces firmas tu propia versión reescrita. La página de Stripe dice claramente que necesita el cuerpo sin procesar. Lee primero los bytes, verifica y después interpreta.

**Firma no ASCII.** Según la [documentación de hmac](https://docs.python.org/3/library/hmac.html), `compare_digest` acepta texto solo si es ASCII. Codificar ambos lados a bytes hace que una cabecera extraña se rechace en lugar de lanzar un error. No uses `==`, que puede filtrar información de tiempos.

**Clave antigua más clave nueva.** La cabecera puede llevar varias firmas y basta con que una coincida. Stripe describe esto durante la rotación de secretos.

**La misma entrega otra vez.** Devuelve 200 pero no encola nada. Un duplicado no es un ataque por sí mismo; responder con un error solo puede invitar a más reintentos.

## Reenvíos y duplicados

Un mensaje capturado con una firma válida sigue siendo válido a menos que lo limites. Hay dos herramientas que ayudan. Una **marca de tiempo firmada** te permite rechazar mensajes antiguos; las bibliotecas de Stripe usan por defecto una tolerancia de cinco minutos, y un reintento recibe una marca de tiempo nueva. Un **registro de IDs ya procesados** impide que el mismo evento actúe dos veces.

El esquema de GitHub firma la carga útil sin marca de tiempo. Sus [buenas prácticas](https://docs.github.com/en/webhooks/using-webhooks/best-practices-for-using-webhooks) remiten a la cabecera `X-GitHub-Delivery`, que se mantiene igual en un reenvío. Nuestra deducción: como la firma cubre la carga útil y no esa cabecera, trata la cabecera como una ayuda contra los duplicados y haz además que la propia acción se pueda repetir sin daño, por ejemplo comprobando si el pedido ya está marcado como pagado.

## Llévalo a un servidor real

`receive` solo entiende la cabecera de demostración de arriba. Para GitHub, Stripe u otro emisor real, sustituye `verify` por la receta o la biblioteca oficial de ese proveedor, o se rechazarán todas las entregas legítimas. Pásale la cadena de la cabecera y los bytes del cuerpo sin tocar, con la hora actual de `int(time.time())`. Después:

- Sirve solo por HTTPS y mantén activadas las comprobaciones de certificado en el emisor.
- Carga el secreto desde el entorno o un almacén de secretos, nunca desde el código. Consulta [cómo guardar claves de forma segura](@guide:api-key-safety).
- Limita el tamaño del cuerpo mientras lees, no después de cargarlo todo en memoria.
- Sustituye el conjunto y la lista en memoria por una base de datos y una cola reales. Haz que "registrar el ID" y "encolar" tengan éxito o fallen juntos, con una restricción de unicidad en el ID.
- Responde rápido. GitHub espera una respuesta 2xx en un máximo de 10 segundos; Stripe la pide antes de cualquier trabajo lento.
- No construyas un receptor público sobre `http.server`; su [documentación](https://docs.python.org/3/library/http.server.html) dice que no se recomienda para producción.
- Registra los rechazos con un motivo, pero no el secreto ni la carga útil completa.

Algunos frameworks bloquean las peticiones `POST` externas con su protección contra la falsificación de peticiones entre sitios (CSRF). Stripe señala que quizá tengas que eximir la ruta del webhook. Hazlo solo para esa ruta y solo con la comprobación de firma en marcha.

## Lo que una firma válida no demuestra

No vuelve inofensivo el contenido. La nota de un cliente dentro de un evento auténtico sigue siendo texto escrito por un desconocido. Si se lo pasas a un modelo, lee sobre la [inyección de prompts](@guide:prompt-injection) y mantén las acciones de riesgo detrás de una comprobación humana. La [lista de uso seguro de la IA](@res:safety) es una útil segunda revisión. Si los datos son personales, decide cuánto tiempo los conservas y dilo en tu aviso de privacidad.

Si encuentras un error en esta guía, [avísanos](@page:contact).

## Para ir más a fondo

**El orden no está garantizado.** Stripe dice que los eventos pueden no llegar en el orden en que se generaron. No dejes que un evento "creado" que llega tarde sobrescriba un estado "pagado" más reciente. En caso de duda, pide el objeto actual a la API.

**Hay entregas que se pierden.** El comportamiento de los reintentos varía. Stripe documenta reintentos automáticos con espera exponencial durante hasta tres días en modo real (live); la página de GitHub te indica que reenvíes los webhooks perdidos tras una caída. No des por hecho que tu proveedor reintenta hasta que hayas leído su página. Una tarea periódica de conciliación que compare tus registros con los del proveedor es una sensata red de seguridad.

**¿Por qué HMAC y no un hash simple?** Cualquiera puede calcular el hash de un cuerpo. Solo quien tiene el secreto puede producir el HMAC correspondiente. También significa que tú podrías producirlo, así que prueba el origen entre dos partes, no ante un tercero.

## Preguntas frecuentes

### ¿Basta con un token secreto en la URL?

Es más débil. Las URL suelen acabar en logs y capturas de pantalla, y el token no dice nada sobre si se modificó el cuerpo. Usa firmas cuando el emisor las ofrezca.

### ¿Y si mi proveedor no firma los webhooks?

Trata la llamada solo como un aviso. Antes de actuar, pide el objeto real a la API del proveedor con tus propias credenciales, y restringe el acceso de las demás formas que documente el proveedor.

### ¿Por qué falla la verificación si el secreto es correcto?

Comprueba que firmas los bytes sin procesar, que usas el secreto de ese endpoint y modo exactos, que incluyes la marca de tiempo o el prefijo como describe el proveedor y que comparas hexadecimal con hexadecimal.

### ¿Puedo probar sin una URL pública?

Sí. El script de arriba no la necesita. Para eventos reales, algunos proveedores ofrecen herramientas de reenvío, como la Stripe CLI, y los servicios de túnel pueden exponer un puerto local para pruebas temporales.
