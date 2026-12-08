---
id: caching
title: Prompt caching en 45 minutos: pruébalo con un script
description: Mini proyecto de prompt caching: un script en Python que escribe, acierta y rompe la caché para que veas el ahorro real y calcules tu punto de equilibrio.
date: 2026-11-20
order: 3
resource: caching
related: tokens, context, claude-code
value: Un cálculo del punto de equilibrio a partir de los multiplicadores de precio publicados, un fragmento correcto de cache_control y una guía de diagnóstico para cuando no hay aciertos de caché.
verified: 2026-12-06
sources: Anthropic, Prompt caching|https://platform.claude.com/docs/en/build-with-claude/prompt-caching;;OpenAI, Prompt caching|https://developers.openai.com/api/docs/guides/prompt-caching;;Google Gemini API, Context caching|https://aistudio.google.com/docs/caching;;Anthropic, Context windows|https://platform.claude.com/docs/en/build-with-claude/context-windows
format: mini-project
opening: quote-from-docs
---

La documentación de prompt caching de Anthropic dice, en esencia (es nuestra paráfrasis), que el proveedor puede reutilizar un prefijo guardado de tu prompt en lugar de procesarlo otra vez, y que el informe de uso te indica cuánto se escribió y cuánto se leyó. Las guías de OpenAI y de Google describen la misma idea con sus propios detalles. Es fácil asentir al leerlo, pero es mejor ver cómo cambian los números en tu propia pantalla.

En este mini proyecto vas a construir un script pequeño en Python, ejecutarlo cuatro veces y observar cómo la caché se escribe, acierta, se rompe y se recupera. Calcula entre 30 y 45 minutos y unos pocos céntimos de uso de API. Necesitas una clave de API de Anthropic en el entorno y Python 3. Si solo usas aplicaciones de chat, no controlas el caching (las herramientas que usas pueden aplicarlo por detrás), pero el modelo mental de abajo te sirve igual para ordenar prompts largos.

## Por qué molestarse: el problema en un párrafo

Un modelo de lenguaje lee toda su entrada en cada petición. Imagina un bot de atención al cliente con 6000 tokens de instrucciones y una pregunta de 50 tokens. Sin caching, cada una de las mil preguntas diarias hace que el modelo procese unos 6050 tokens, y el 99 % es idéntico. La entrada se factura por [token](@guide:tokens) y, además, una entrada larga tarda más en procesarse. Con caching, el proveedor guarda durante un tiempo limitado el estado ya procesado del **comienzo** de tu prompt. Si la siguiente petición empieza exactamente con el mismo texto, carga ese estado y solo procesa la parte nueva. La respuesta es el mismo tipo de respuesta: el caching cambia cómo se procesa y se factura la entrada, no el comportamiento del modelo.

## El proyecto, hito a hito

### Hito 0: preparación (5 minutos)

```
pip install anthropic
export ANTHROPIC_API_KEY="tu clave"   # nunca la pegues en el código ni en un chat
```

Elige un nombre de modelo vigente de la lista de modelos de Anthropic y déjalo a mano. Abajo usamos un marcador a propósito, porque los nombres de modelos cambian.

**Resultado esperado:** `python -c "import anthropic"` no imprime nada y termina sin errores.

### Hito 1: construir un prefijo suficientemente largo (5 minutos)

Los proveedores exigen una longitud mínima antes de aplicar caching. Anthropic indica mínimos de entre 512 y 4096 tokens según el modelo, y los prompts más cortos se procesan sin caché y sin error. Así que haz claramente largo el bloque estable. Guarda esto como `cache_test.py`:

```python
import sys, time
import anthropic

client = anthropic.Anthropic()  # lee ANTHROPIC_API_KEY del entorno
MODEL = "MODEL_ID_HERE"         # marcador: elige un modelo vigente

SENTENCE = "Los reembolsos los revisa el equipo de soporte dentro del plazo de la política descrita en la sección cuatro. "
STABLE = "Eres un asistente de soporte. Sigue esta política.\n" + SENTENCE * 400   # largo y nunca cambia

def ask(question, prefix=STABLE):
    resp = client.messages.create(
        model=MODEL,
        max_tokens=100,
        system=[{
            "type": "text",
            "text": prefix,
            "cache_control": {"type": "ephemeral"},   # punto de corte tras este bloque
        }],
        messages=[{"role": "user", "content": question}],
    )
    u = resp.usage
    print("creados:", u.cache_creation_input_tokens or 0,
          "| leídos:", u.cache_read_input_tokens or 0,
          "| sin caché:", u.input_tokens)

mode = sys.argv[1]
if mode == "a":
    ask("Resume la política en una frase.")
elif mode == "b":
    ask("¿Cómo se llama el plazo de revisión?")
elif mode == "c":   # rompe el prefijo a propósito
    ask("Resume la política en una frase.", prefix=f"Hora: {time.time()}\n" + STABLE)
```

**Resultado esperado:** el archivo se ejecuta sin errores de sintaxis. Reemplaza `MODEL_ID_HERE` antes del siguiente paso.

### Hito 2: escribir la caché (5 minutos)

Ejecuta `python cache_test.py a`.

**Resultado esperado:** `creados` es un número grande (el tamaño de tu prefijo), `leídos` es 0 y `sin caché` es pequeño (solo tu pregunta). Según la documentación, la entrada total es la suma de leídos, creados y sin caché. La escritura puede costar un poco más que la entrada normal; es el precio de entrada.

### Hito 3: acertar la caché (5 minutos)

Antes de que pasen cinco minutos, ejecuta `python cache_test.py b`. La pregunta es otra, pero el prefijo es idéntico.

**Resultado esperado:** `leídos` queda ahora cerca del `creados` anterior, `creados` es 0 y `sin caché` sigue pequeño. Eso es un acierto de caché: pagaste la tarifa baja de lectura por la parte larga.

### Hito 4: romperla a propósito (5 minutos)

Ejecuta `python cache_test.py c`. Esto pone una marca de tiempo cambiante justo al principio.

**Resultado esperado:** `leídos` vuelve a 0 y `creados` es grande otra vez. Un cambio mínimo al comienzo invalidó todo lo que viene después, porque la coincidencia debe ser al inicio e idéntica carácter por carácter (coincidencia de prefijo).

El orden importa, así que este es el esquema que conviene mantener en proyectos reales:

```
[ estable ]   instrucciones del sistema
[ estable ]   documentos de referencia
[ estable ]   ejemplos
[ variable ]  la pregunta actual del usuario
```

Otros saboteadores habituales: un nombre de usuario o un ID aleatorio arriba del todo, cambiar el orden de ejemplos o herramientas entre peticiones, ediciones mínimas en las instrucciones y un elemento variable en el medio (todo lo que sigue a la primera diferencia se recalcula).

### Hito 5: calcula tu punto de equilibrio (5 a 10 minutos)

Con los multiplicadores publicados por Anthropic, revisados el 2026-12-06 (escritura 1,25x para la duración predeterminada de 5 minutos, 2x para la opción de 1 hora, lectura 0,1x para la mayoría de los modelos; la documentación indica multiplicadores de lectura más bajos para algunos modelos más recientes, 0,05x para Opus 5.5 y Sonnet 5.5, así que usa la fila de tu modelo), el coste en unidades de tamaño del prefijo por precio base de entrada es:

| Peticiones dentro de la vida de la caché (N) | Sin caching | Con caching |
| --- | --- | --- |
| 1 | 1 | 1,25 |
| 2 | 2 | 1,35 |
| 10 | 10 | 2,15 |

La fórmula es `1,25 + 0,1 x (N - 1)`, suponiendo que todas las peticiones aciertan. Para prompts de una sola vez, el caching pierde. Si las peticiones llegan con más de 5 minutos de separación, cada una paga la escritura de nuevo y la opción de 1 hora puede encajar mejor. Rehaz las cuentas con la lista de precios vigente de tu proveedor. Otros proveedores difieren: la [guía de prompt caching de OpenAI](https://developers.openai.com/api/docs/guides/prompt-caching) dice que el caching viene activado por defecto en los modelos compatibles y que descuenta la entrada en caché hasta un 95 % según el modelo, y la [documentación de caché de Gemini](https://aistudio.google.com/docs/caching) describe un caching implícito (sin recargo de escritura) y otro explícito que gestionas tú.

**Resultado esperado:** un valor de N a partir del cual el caching empieza a ganar para tu propio tráfico.

## Si no funcionó: guía de diagnóstico

Si `leídos` se queda en 0 cuando esperas aciertos, sigue este orden:

1. ¿El prefijo supera la longitud mínima del modelo? Los prompts cortos no se cachean en silencio. Añade más frases repetidas y reintenta.
2. Compara los primeros 500 caracteres de dos peticiones. Las marcas de tiempo y los ID son el culpable habitual.
3. ¿Cambian las definiciones de herramientas, o su orden, entre llamadas?
4. ¿Pasó más tiempo que la vida de la caché entre llamadas? Ejecuta a y luego b seguidas.
5. ¿El bloque `cache_control` está en el último bloque estable, y el nombre del modelo es el mismo en ambas llamadas?
6. En OpenAI, mira `cached_tokens` en los detalles de uso y considera una `prompt_cache_key` estable; las claves influyen en el enrutamiento pero no garantizan un acierto.

## Para ir más a fondo

**Dónde encaja el caching.** Es una palanca de coste entre varias. Los prompts más cortos ahorran tokens de todo tipo, los modelos más pequeños bajan el precio por token, el [RAG](@guide:rag) evita enviar documentos enteros y resumir el historial recorta los chats largos. Un diseño común combina un prompt del sistema cacheado, recuperación de documentos relevantes y un resumen breve de los turnos anteriores. Los tokens cacheados siguen ocupando la ventana: el caching cambia lo que pagas, no si cuentan. Mira nuestra [guía de la ventana de contexto](@guide:context).

**Vida útil y límites.** El estado guardado es temporal, a menudo de minutos, y se renueva cuando se reutiliza. Los proveedores también limitan cuántos puntos de caché puedes marcar. Las duraciones y los mínimos cambian a menudo: lee la documentación vigente de tu modelo.

**Caching que ya usas.** Muchos asistentes de programación lo aplican por detrás para que las sesiones largas sean asequibles. Mantener una descripción estable del proyecto al principio del contexto les ayuda a reutilizarla. Nuestra [guía de Claude Code](@guide:claude-code) explica cómo encajan los archivos de proyecto y las sesiones.

**Seguridad y privacidad.** El contenido en caché sigue siendo tu dato. Lee las condiciones de retención de datos del proveedor y nunca pongas secretos de un usuario concreto en un prefijo compartido.

**Cuándo esto no se aplica:** Las aplicaciones de poco volumen, los prompts por debajo del mínimo y el tráfico muy repartido a lo largo de las horas verán poco beneficio. Quien usa una aplicación de chat no controla nada de esto. Además, nuestros números salen de multiplicadores publicados y de un script ilustrativo; no medimos latencia, así que mide la tuya.

Descarga la [lista de verificación gratuita de prompt caching](@res:caching) que aparece más abajo para auditar tus prompts antes de ponerlos en producción.

## Ideas clave

- El prompt caching reutiliza la forma ya procesada de un prefijo de prompt idéntico.
- Reduce coste y latencia en el contenido repetido, no en prompts de una sola vez.
- Pon el contenido estable primero y el variable al final.
- No te fíes de precios ni tiempos exactos de un artículo: consulta la documentación vigente del proveedor.
- Verifica con las cifras de uso que hay aciertos de caché, como en los hitos 2 a 4.

## Fuentes

**Última verificación: 2026-12-06.**

- [Anthropic: Prompt caching](https://platform.claude.com/docs/en/build-with-claude/prompt-caching)
- [OpenAI: Prompt caching](https://developers.openai.com/api/docs/guides/prompt-caching)
- [Google Gemini API: Context caching](https://aistudio.google.com/docs/caching)
- [Anthropic: Context windows](https://platform.claude.com/docs/en/build-with-claude/context-windows)

## Preguntas frecuentes

### ¿El prompt caching cambia las respuestas que recibo?

No. Cambia cómo se procesa y se factura la entrada, no lo que se le pregunta al modelo. No debería afectar la calidad de la salida.

### ¿Cuánto dura un prompt en caché?

Depende del proveedor y de la configuración. Muchas cachés duran unos minutos y se renuevan cada vez que se usan, y algunos proveedores ofrecen opciones más largas. Consulta la documentación para las cifras exactas.

### ¿Necesito ser desarrollador para usarlo?

El control directo requiere acceso a la API. Quienes no programan se benefician de forma indirecta, porque muchos productos de IA usan caching internamente.

### ¿El caching es lo mismo que el modelo me recuerde?

No. El caching es una optimización temporal de rendimiento sobre texto idéntico. No es memoria de ti ni de tus chats anteriores.

### ¿Qué rompe un acierto de caché?

Cualquier cambio en el prefijo: otra redacción, contenido reordenado, una marca de tiempo nueva o un modelo o una lista de herramientas distintos. Mantén estable el comienzo del prompt.
