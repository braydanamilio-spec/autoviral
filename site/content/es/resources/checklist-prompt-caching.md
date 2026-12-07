---
id: caching
title: Experimento de prompt caching: cálculo de costes y una prueba que puedes ejecutar
description: ¿Compensa el prompt caching? Cálculo de costes para un prompt de 8000 tokens: 10 peticiones cuestan 19.200 unidades en lugar de 82.000, pero con peticiones espaciadas cuestan un 24 % más.
date: 2026-11-20
updated: 2026-12-02
verified: 2026-12-02
format: experiment
tags: prompt caching | coste | experimento | punto de equilibrio | API de LLM | prefijo
value: Un cálculo de costes resuelto con supuestos declarados y precios simbólicos, el punto de equilibrio, el caso en que la caché pierde y una prueba de tres ejecuciones para verificar tú mismo los aciertos de caché.
image: /img/resources/prompt-caching-checklist.svg
image_alt: Comparación de barras del coste relativo de 10 peticiones: 82.000 unidades sin caché, 19.200 con caché dentro de cinco minutos y 102.000 cuando las peticiones están demasiado espaciadas.
---

La caché no es dinero gratis. Con los multiplicadores que documenta Anthropic, diez peticiones que comparten un prefijo de 8000 tokens cuestan unas **19.200 unidades en lugar de 82.000** si llegan dentro de la vida útil de la caché. Las mismas diez peticiones, espaciadas más de cinco minutos, cuestan **102.000**, es decir, un 24 % más que no usar caché. Esta página muestra las cuentas y después un experimento de tres ejecuciones para confirmarlo con tus propios prompts.

![Coste relativo de diez peticiones con y sin caché|82.000 sin caché, 19.200 con caché dentro de la ventana, 102.000 cuando las peticiones están demasiado espaciadas](/img/resources/prompt-caching-checklist.svg)

## La pregunta y la hipótesis

**Pregunta.** En un prompt con un prefijo largo y estable, ¿con qué patrón de peticiones baja la factura la caché y cuándo la sube?

**Hipótesis.** La caché gana cuando al menos dos peticiones reutilizan el mismo prefijo antes de que la caché caduque, y pierde cuando cada petición paga el recargo de escritura y nunca obtiene un acierto.

No llamamos a ninguna API para probarlo. Las cifras de abajo son aritmética a partir de multiplicadores documentados. La tercera sección te da las ejecuciones para medirlo tú mismo.

## Supuestos (todos declarados, todos modificables)

De la [documentación de prompt caching](https://platform.claude.com/docs/en/build-with-claude/prompt-caching) de Anthropic, tal como la leímos el 2026-12-02:

- Escribir la caché predeterminada de 5 minutos cuesta **1,25 veces** el precio base de entrada. La opción de 1 hora cuesta **2 veces**.
- Leer de la caché cuesta **0,1 veces** el precio base de entrada en la mayoría de los modelos. Algunos modelos indican un multiplicador de lectura menor (0,05 o 0,025), así que comprueba el tuyo.
- La vida útil predeterminada es de 5 minutos, y se renueva sin coste adicional cada vez que se usa el contenido en caché.
- Los prompts por debajo de una longitud mínima no se guardan en caché y no se devuelve ningún error. El mínimo depende del modelo (la página indica 512, 1024, 2048 y 4096 tokens según el modelo).

Nuestro escenario (ilustrativo, no es un benchmark):

- Prefijo estable: T = 8000 tokens (instrucciones, texto de referencia, ejemplos).
- Parte nueva en cada petición: 200 tokens (la pregunta del usuario).
- Se ignoran los tokens de salida, porque la caché no los cambia.
- Medimos el coste en **unidades de token** al precio base de entrada. Multiplica por tu precio por token para obtener dinero. Los precios se dejan a propósito como símbolos: tómalos de la página de precios vigente de tu proveedor.

## Experimento 1: sin caché frente a caché dentro de la ventana

Diez peticiones, todas dentro de 5 minutos.

| Caso | Cálculo | Unidades de token |
| --- | --- | --- |
| Sin caché | 10 x (8000 + 200) | 82.000 |
| Con caché, lectura 0,1 | escritura 8000 x 1,25 + 200, después 9 x (8000 x 0,1 + 200) | 10.200 + 9000 = 19.200 |
| Con caché, lectura 0,05 | 10.200 + 9 x (400 + 200) | 15.600 |

Ahorro: 19.200 / 82.000 = 23,4 % del coste original, es decir, **un 76,6 % menos**. Con una tarifa de lectura de 0,05, un 81 % menos.

**Punto de equilibrio.** El coste del prefijo con caché tras N peticiones es `T x (1.25 + 0.1 x (N - 1))`; sin ella, `T x N`. Resuelve `1.25 + 0.1 (N - 1) < N`: N > 1,22. Por tanto, **la segunda petición ya compensa**, si acierta en la caché.

## Experimento 2: dónde pierde la caché

Si las peticiones llegan con más de 5 minutos de separación, cada una encuentra la caché caducada y vuelve a pagar la escritura.

| Caso | Cálculo | Unidades de token |
| --- | --- | --- |
| Sin caché | 10 x 8200 | 82.000 |
| Con caché, todas las peticiones fallan | 10 x (8000 x 1,25 + 200) | 102.000 |
| Caché de 1 hora, intervalos de menos de 1 hora | 8000 x 2 + 200, después 9 x (800 + 200) | 16.200 + 9000 = 25.200 |

Tráfico espaciado con la caché predeterminada: **un 24,4 % más** que sin caché. La opción de 1 hora tiene una escritura más cara, pero gana si los intervalos están entre 5 y 60 minutos. Calcula tus intervalos reales a partir de los registros antes de elegir.

**Total del día.** Cinco ráfagas de diez peticiones al día: sin caché, 5 x 82.000 = 410.000 unidades; con caché, 5 x 19.200 = 96.000 unidades. Es el mismo 76,6 %, escalado por tu precio.

## Experimento 3: ejecútalo tú mismo en tres llamadas

Este esquema usa la API de Mensajes de Anthropic. No hemos ejecutado este código exacto aquí; comprueba los nombres de los campos en la documentación. Usa un prefijo más largo que el mínimo de tu modelo.

```python
import anthropic
client = anthropic.Anthropic()
LONG_TEXT = open("reference.txt").read()   # your stable prefix

def ask(question, prefix=LONG_TEXT):
    r = client.messages.create(
        model="YOUR-MODEL", max_tokens=100,
        system=[{"type": "text", "text": prefix,
                 "cache_control": {"type": "ephemeral"}}],
        messages=[{"role": "user", "content": question}],
    )
    u = r.usage
    print(u.cache_creation_input_tokens, u.cache_read_input_tokens, u.input_tokens)

ask("Question one?")   # expect: write > 0, read = 0
ask("Question two?")   # expect: write = 0, read > 0
```

Los tres números son la escritura en caché, la lectura de caché y los tokens de entrada normales. Según la documentación, la entrada total es la suma de los tres. Si la escritura y la lectura son ambas 0, el prompt no se guardó en caché.

Forma esperada de la tabla de resultados (rellénala con tus propios números):

| Ejecución | Escritura | Lectura | Entrada normal |
| --- | --- | --- | --- |
| 1: primera llamada | unos T | 0 | unos 200 |
| 2: segunda llamada, mismo prefijo | 0 | unos T | unos 200 |
| 3: segunda llamada, con una marca de tiempo añadida al principio | unos T | 0 | unos 200 |

La ejecución 3 muestra el error clásico: cualquier cambio en el prefijo vuelve a calcular todo lo que viene después de la primera diferencia.

## Reglas de estructura y por qué funciona cada una

La caché reutiliza el **prefijo** de un prompt, así que el orden importa.

```text
[ stable ]   system instructions
[ stable ]   reference documents
[ stable ]   examples
[ changing ] current question   <- only this part is new
```

- **Primero el contenido estable.** Por qué: la caché compara desde el principio. Cómo comprobarlo: tu recuento de lecturas es igual al tamaño de la parte estable.
- **Al final el contenido cambiante.** Por qué: la pregunta del usuario es distinta cada vez, así que debe ir después de la parte en caché.
- **Sin marcas de tiempo, nombres de usuario ni identificadores aleatorios cerca del principio.** Por qué: un solo carácter cambiado al principio rompe la coincidencia. Cómo comprobarlo: compara los primeros 500 caracteres de dos peticiones.
- **Herramientas, ejemplos y documentos siempre en el mismo orden.** Por qué: reordenar es un cambio.
- **Evita pequeños retoques de redacción en la parte estable.** Por qué: cada edición obliga a una escritura nueva al precio con recargo.

## Errores frecuentes

- Activar la caché en prompts que se usan una sola vez.
- Leer solo el total de entrada, y no la escritura y la lectura por separado.
- Dar por hecho un acierto cuando el prompt está por debajo de la longitud mínima.
- Poner la fecha actual en el prompt del sistema.
- Comparar proveedores por el descuento de portada sin revisar los costes de escritura y las vidas útiles.

## Para ir más a fondo

**Otros proveedores.** La [guía de prompt caching](https://developers.openai.com/api/docs/guides/prompt-caching) de OpenAI describe la caché como activada por defecto en los modelos compatibles, con un descuento en la entrada en caché que depende del modelo. La [documentación de caché de Gemini](https://aistudio.google.com/docs/caching) de Google describe la caché implícita y la explícita, que gestionas tú. La lógica del punto de equilibrio es la misma; las cifras cambian.

**Latencia.** La caché también puede reducir el tiempo hasta el primer token en prefijos largos. Mídelo en lugar de darlo por hecho.

**Ráfagas en paralelo.** Si lanzas muchas peticiones idénticas en el mismo instante, puede que la primera aún esté escribiendo la caché cuando empiecen las demás. No lo hemos probado; mídelo con la prueba de tres llamadas antes de confiar en ello.

**Cuándo nuestro consejo no se aplica.** Los prompts cortos, las tareas puntuales y los prompts que cambian al principio no ganan nada. Y la caché cambia la facturación y la velocidad, no las respuestas.

## Preguntas frecuentes

### ¿La caché cambia las respuestas del modelo?

No. Cambia cómo se procesa y se factura la entrada repetida.

### ¿Cómo sé que ha funcionado?

Lee los campos de uso: una lectura de caché superior a cero en la segunda petición y en las siguientes. Si las lecturas se quedan en cero, compara dos prompts consecutivos y busca la primera diferencia.

### ¿Y si mis peticiones están separadas por varios minutos?

Compara la caché predeterminada de 5 minutos con la opción de 1 hora usando tus intervalos reales, como en el experimento 2.

### ¿Es demasiado corto el prefijo?

Los modelos tienen una longitud mínima almacenable en caché. Por debajo de ella no se guarda nada y no aparece ningún error.

### ¿Puedo usar las mismas cifras con otros proveedores?

No. Los multiplicadores, los mínimos y las vidas útiles son distintos. Rehaz la tabla con su lista de precios vigente.

## Fuentes

Última verificación: 2026-12-02.

- [Anthropic: Prompt caching](https://platform.claude.com/docs/en/build-with-claude/prompt-caching)
- [OpenAI: Prompt caching](https://developers.openai.com/api/docs/guides/prompt-caching)
- [Google Gemini API: Context caching](https://aistudio.google.com/docs/caching)
- [Anthropic: Context windows](https://platform.claude.com/docs/en/build-with-claude/context-windows)

Los precios, las longitudes mínimas y las vidas útiles cambian, así que vuelve a comprobarlos antes de fiarte de cualquier cifra de esta página.

## Relacionado

- [El prompt caching, explicado](@guide:caching)
- [Qué son los tokens](@guide:tokens)
- [La ventana de contexto, explicada](@guide:context)
- Los prompts del sistema, explicados
- [Por qué la IA olvidó: solución de problemas de contexto](@res:context)

## Lista imprimible {#print}

### ¿Es adecuada la caché para este prompt?

- [ ] El mismo texto largo (instrucciones, documentos, ejemplos) se envía muchas veces.
- [ ] Las peticiones llegan con la frecuencia suficiente para reutilizar la caché antes de que caduque.
- [ ] El prompt es más largo que la longitud mínima almacenable en caché del proveedor.

Si las tres condiciones se cumplen, es probable que la caché ayude.

### Estructura

- [ ] El contenido estable va primero: instrucciones, material de referencia, ejemplos.
- [ ] El contenido cambiante va al final: la pregunta actual del usuario.
- [ ] Sin marcas de tiempo, nombres de usuario ni identificadores aleatorios cerca del principio.
- [ ] Las herramientas, los ejemplos y los documentos van siempre en el mismo orden.
- [ ] Evito los pequeños retoques de redacción en la parte estable.

### Verificar

- [ ] Leí el informe de uso: escritura en caché, lectura de caché y tokens de entrada normales.
- [ ] Las lecturas de caché son superiores a cero en la segunda petición y en las siguientes.
- [ ] Si las lecturas son cero, comparo dos prompts consecutivos para encontrar la primera diferencia.

### Recordatorios

- [ ] Revisé la documentación vigente de mi proveedor para ver precios, longitudes mínimas y vidas útiles.
- [ ] Recuerdo que la caché no cambia las respuestas, solo cómo se procesa y se factura la entrada repetida.
