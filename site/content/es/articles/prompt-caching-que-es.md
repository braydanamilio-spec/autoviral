---
id: caching
title: Prompt caching en 45 minutos: pruébalo con un script
description: Simula una caché de prompts sin conexión, descubre qué rompe el prefijo, calcula el punto de equilibrio y confirma aciertos con los campos de uso de la API.
date: 2026-11-20
order: 3
resource: caching
related: tokens, context, claude-code
value: Un simulador de facturación de caché de prefijos sin conexión (vida de 5 minutos frente a 1 hora, cuatro patrones de tráfico), una tabla de equilibrio con distintos multiplicadores de lectura y una herramienta de comparación de prefijos, todo ejecutado por nosotros.
verified: 2026-12-04
updated: 2026-12-08
code_test: run
sources: Anthropic, Prompt caching|https://platform.claude.com/docs/en/build-with-claude/prompt-caching;;OpenAI, Prompt caching|https://developers.openai.com/api/docs/guides/prompt-caching;;Google Gemini API, Caching|https://aistudio.google.com/docs/caching;;Anthropic, Context windows|https://platform.claude.com/docs/en/build-with-claude/context-windows
format: mini-project
opening: quote-from-docs
---

La documentación de Anthropic dice, en esencia (es nuestra paráfrasis), que la API puede retomar desde un prefijo guardado de tu prompt en lugar de procesarlo otra vez, y que el informe de uso muestra cuánto se escribió y cuánto se leyó. Es fácil asentir al leerlo. La pregunta más difícil es si *tu* tráfico se beneficiará de verdad, porque la misma función puede bajar una factura o subirla.

Por eso este mini proyecto empieza sin conexión. En unos 45 minutos vas a simular una caché, calcular tu punto de equilibrio, construir una pequeña herramienta que encuentra qué rompe un acierto y, solo entonces (de forma opcional), gastar unos céntimos para confirmarlo en una API real. Los pasos 1 a 3 solo necesitan Python 3. Si solo usas aplicaciones de chat, no controlas el caching, pero la regla de orden te sirve igual para estructurar prompts largos.

## El modelo mental en un párrafo

Un modelo procesa su entrada en cada petición. Si un bloque largo de instrucciones, miles de [tokens](@guide:tokens), es idéntico en mil preguntas al día, ese trabajo se repite mil veces. El prompt caching conserva el **prefijo** ya procesado durante un tiempo limitado. Una petición posterior que empiece exactamente con el mismo contenido lo lee a una tarifa más baja. Escribir la entrada puede costar más que la entrada normal, así que una caché que nadie lee es una pérdida. La respuesta se produce de la misma forma; solo cambian el procesamiento y la facturación.

## Paso 1: punto de equilibrio, antes de escribir código en un servidor

Toma el precio del prefijo a la tarifa base de entrada como 1. Los multiplicadores publicados por Anthropic (comprobados el 2026-12-04) son 1,25 para una escritura de 5 minutos, 2 para una escritura de 1 hora y 0,1 para una lectura, con tarifas de lectura menores en algunos modelos más recientes (0,05 y 0,025). Cuenta cuántas peticiones hacen falta para que el caching sea más barato, suponiendo que cada petición posterior a la primera acierta.

```python
def cached_cost(n, write, read):
    return write + read * (n - 1)

print("write  read    cheaper from request #   cost of 10 requests (no cache = 10)")
for write in (1.25, 2.0):
    for read in (0.1, 0.05, 0.025):
        first = next(n for n in range(1, 100) if cached_cost(n, write, read) < n)
        print(f"{write:<6} {read:<7} {first:<24} {cached_cost(10, write, read):.3f}")
```

```text
write  read    cheaper from request #   cost of 10 requests (no cache = 10)
1.25   0.1     2                        2.150
1.25   0.05    2                        1.700
1.25   0.025   2                        1.475
2.0    0.1     3                        2.900
2.0    0.05    3                        2.450
2.0    0.025   3                        2.225
```

Con la escritura de 5 minutos, la segunda petición ya la amortiza. Con la de 1 hora necesitas una tercera. Esto solo cubre el prefijo en caché, no la parte cambiante ni la salida.

## Paso 2: simula tu tráfico

El punto de equilibrio supone aciertos. Los aciertos reales dependen de los intervalos entre peticiones. Esta **simulación** sigue reglas de la documentación de Anthropic: la vida útil se renueva cada vez que se usa la entrada y se mide desde el inicio de la petición. Supuestos: un prefijo estable, peticiones dadas en minutos desde el inicio, cada petición empieza exactamente a la hora indicada y no hay expulsión por otros motivos.

```python
def bill(arrivals, ttl, write, read=0.1):
    expires, cost, hits = -1, 0.0, 0
    for t in arrivals:
        if t <= expires:
            cost += read
            hits += 1
        else:
            cost += write
        expires = t + ttl           # refreshed on write and on read
    return hits, round(cost, 2)

traffic = {
    "burst: 20 requests, 1 min apart": [i * 1 for i in range(20)],
    "steady: every 4 min":             [i * 4 for i in range(20)],
    "slow: every 8 min":               [i * 8 for i in range(20)],
    "rare: every 90 min":              [i * 90 for i in range(20)],
}
print(f"{'traffic':<33}{'no cache':>9}{'5 min':>14}{'1 hour':>14}")
for name, a in traffic.items():
    h5, c5 = bill(a, 5, 1.25)
    h60, c60 = bill(a, 60, 2.0)
    print(f"{name:<33}{len(a):>9}{c5:>8} ({h5:>2}h){c60:>8} ({h60:>2}h)")
```

```text
traffic                           no cache         5 min        1 hour
burst: 20 requests, 1 min apart         20    3.15 (19h)     3.9 (19h)
steady: every 4 min                     20    3.15 (19h)     3.9 (19h)
slow: every 8 min                       20    25.0 ( 0h)     3.9 (19h)
rare: every 90 min                      20    25.0 ( 0h)    40.0 ( 0h)
```

Esta tabla es toda la decisión. Con tráfico denso funcionan las dos duraciones y gana la escritura más barata. Con una petición cada 8 minutos, la caché de 5 minutos se escribe 20 veces y **cuesta más que no usar caché**, mientras que la de 1 hora es mucho más barata. Con una petición cada 90 minutos pierden las dos. Sustituye las listas por marcas de tiempo de tus propios registros.

## Paso 3: encuentra qué rompe el prefijo

La coincidencia se evalúa desde el mismo comienzo, y Anthropic construye el prefijo en este orden: herramientas, luego sistema, luego mensajes. Una diferencia temprana estropea todo lo que viene después. Esta función auxiliar compara dos peticiones y muestra dónde divergen.

```python
import json

def first_difference(a, b):
    x, y = (json.dumps(r, ensure_ascii=False) for r in (a, b))
    i = next((i for i, (p, q) in enumerate(zip(x, y)) if p != q), min(len(x), len(y)))
    return i, len(x), x[max(0, i - 20): i + 20]

policy = "Refunds are reviewed by the support team. " * 40
good_a = {"system": policy, "question": "Where is my order?"}
good_b = {"system": policy, "question": "Can I get a refund?"}
bad_a = {"system": "Time 09:00:01. " + policy, "question": "Where is my order?"}
bad_b = {"system": "Time 09:00:07. " + policy, "question": "Where is my order?"}

for label, a, b in (("stable first", good_a, good_b), ("timestamp first", bad_a, bad_b)):
    i, total, around = first_difference(a, b)
    print(f"{label:<16} shared {i:>5} of {total} characters; differs at: {around!r}")
```

```text
stable first     shared  1708 of 1728 characters; differs at: 'am. ", "question": "Where is my order?"}'
timestamp first  shared    24 of 1743 characters; differs at: 'stem": "Time 09:00:01. Refunds are revie'
```

Los caracteres son un sustituto: los proveedores comparan tokens o bloques de contenido, no caracteres. Lo que importa es la forma del resultado. En proyectos reales mantén este orden:

```
[ stable ]   tool definitions
[ stable ]   system instructions, reference documents, examples
[ changing ] timestamps, user data, the current question
```

## Paso 4 (opcional): confírmalo en una API real

**No** ejecutamos esta parte (necesita tu propia clave de API). Sigue la forma de petición de la documentación de Anthropic. Instala `anthropic`, define `ANTHROPIC_API_KEY` en el entorno, pon un nombre de modelo actual en lugar del marcador y ejecútalo dos veces en menos de cinco minutos.

```py
import anthropic

client = anthropic.Anthropic()
STABLE = "You are a support assistant. " + "Refunds are reviewed by the support team. " * 600
resp = client.messages.create(
    model="MODEL_ID_HERE",
    max_tokens=100,
    system=[{"type": "text", "text": STABLE, "cache_control": {"type": "ephemeral"}}],
    messages=[{"role": "user", "content": "Summarize the policy."}],
)
u = resp.usage
print(u.cache_creation_input_tokens, u.cache_read_input_tokens, u.input_tokens)
```

Espera un primer número grande en la primera ejecución y un segundo número grande en la siguiente. Según la documentación, `input_tokens` cuenta solo lo que viene después del último punto de corte, así que la entrada total real es la suma de los tres.

Si las lecturas se quedan en cero:

1. ¿El prefijo supera el mínimo del modelo? Anthropic indica entre 512 y 4096 tokens según el modelo, y los prompts más cortos se procesan sin caching y sin ningún error.
2. Ejecuta la comparación del paso 3 con dos peticiones reales.
3. ¿Cambiaron los nombres, las descripciones o los parámetros de las herramientas? Eso invalida toda la caché.
4. ¿Pasó entre las llamadas más tiempo que la vida útil?
5. ¿Lanzaste peticiones en paralelo? Una entrada solo está disponible cuando empieza la primera respuesta.
6. ¿Está `cache_control` en el último bloque que se mantiene idéntico, y no en uno que cambia?

## Para ir más a fondo

**Límites que sorprenden.** En Anthropic puedes definir hasta 4 puntos de corte, y la búsqueda retrocede como máximo 20 bloques desde cada uno, así que una conversación que crece más que eso entre dos escrituras puede fallar. Las cachés no se comparten entre organizaciones.

**Otros proveedores (comprobado el 2026-12-04).** La [guía](https://developers.openai.com/api/docs/guides/prompt-caching) de OpenAI describe un mínimo de 1024 tokens para GPT-5.6 y posteriores, una tarifa de escritura de 1,25x con una vida útil predeterminada de 30 minutos, lecturas a 0,1x o 0,05x según el modelo y `cached_tokens` en el uso. La [documentación de Gemini](https://aistudio.google.com/docs/caching) de Google describe un caching implícito sin recargo de escritura, un mínimo de 4096 tokens en los modelos Gemini 3 y 4, y afirma que la retención se hace con el mejor esfuerzo, sin ahorro garantizado.

**Dónde encaja.** El caching es una palanca entre varias. Los prompts más cortos, la [recuperación](@guide:rag) en lugar de documentos enteros y el historial resumido reducen lo que envías. Los tokens en caché siguen ocupando la [ventana de contexto](@guide:context). Un diseño común es un [prompt del sistema](@guide:system-prompts) en caché seguido del material cambiante. Herramientas de programación como [Claude Code](@guide:claude-code) también dependen de un comienzo estable.

**Privacidad.** El contenido en caché sigue siendo tu dato. Lee las condiciones de retención y nunca pongas secretos de un usuario concreto en un prefijo compartido.

**Cuándo esto no se aplica:** prompts por debajo del mínimo, peticiones aisladas y tráfico muy espaciado. No medimos latencia, así que no hacemos ninguna afirmación propia sobre ella.

Usa la [lista de verificación gratuita de prompt caching](@res:caching) para auditar un prompt antes de ponerlo en producción.

**Fuentes (comprobadas el 2026-12-04)**

- [Anthropic: Prompt caching](https://platform.claude.com/docs/en/build-with-claude/prompt-caching)
- [OpenAI: Prompt caching](https://developers.openai.com/api/docs/guides/prompt-caching)
- [Google Gemini API: Context caching](https://aistudio.google.com/docs/caching)
- [Anthropic: Context windows](https://platform.claude.com/docs/en/build-with-claude/context-windows)

## Preguntas frecuentes

### ¿El prompt caching cambia las respuestas que recibo?

Cambia cómo se procesa y se factura la entrada, no lo que se le pregunta al modelo.

### ¿Cuánto dura un prompt en caché?

Depende del proveedor y del modelo: 5 minutos o 1 hora en Anthropic, con otros valores predeterminados en otros sitios. Consulta la documentación vigente.

### ¿El caching es lo mismo que el modelo me recuerde?

No. Es una optimización temporal para contenido idéntico, no una memoria sobre ti.

### ¿Puede el caching aumentar mi factura?

Sí, cuando las escrituras cuestan extra y las entradas caducan antes de que alguien las lea, como muestra la fila de 8 minutos de arriba.
