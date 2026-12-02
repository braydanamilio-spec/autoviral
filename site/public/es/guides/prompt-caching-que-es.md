# Prompt caching: qué es y cómo pagar menos por lo repetido

> Qué es el prompt caching: cómo los proveedores de IA reutilizan la entrada repetida, por qué reduce costo y latencia y cómo ordenar tus prompts.

Si desarrollas con API de IA, o usas herramientas construidas sobre ellas, quizá hayas notado que la mayoría de las solicitudes repiten el mismo bloque grande de texto: instrucciones largas, una guía de estilo, un resumen del código fuente, un documento de referencia. Pagas por procesar ese texto idéntico una y otra vez. El **prompt caching** es una función que ofrecen varios proveedores para que la parte repetida se reutilice en lugar de recalcularse, lo que puede reducir tanto el costo como el tiempo de espera.

Esta guía explica la idea sin suponer que eres desarrollador y después muestra qué cambia si lo eres.

## El problema que resuelve el caching

Un modelo de lenguaje lee toda su entrada cada vez que le envías una solicitud. Imagina un bot de atención al cliente cuyas instrucciones ocupan 6000 tokens, seguidas de una pregunta de cliente de 50 tokens. Sin caching, cada una de las mil preguntas diarias obliga al modelo a procesar unos 6050 tokens, y el 99 por ciento de ellos es idéntico en todas.

Esa repetición cuesta dinero, porque la entrada se factura por [token](https://aistepguide.com/es/guides/que-son-los-tokens-en-ia/), y cuesta tiempo, porque procesar una entrada larga tarda más que procesar una corta.

## Qué hace realmente el prompt caching

Cuando el proveedor procesa tu prompt, construye una representación interna de ese texto. Con el caching, el proveedor puede **guardar ese estado ya procesado para el comienzo de tu prompt** durante un período breve. Si tu siguiente solicitud empieza exactamente con el mismo texto, el proveedor carga el estado guardado en lugar de recalcularlo y solo procesa la parte nueva.

Puntos clave:

- La coincidencia debe producirse al **comienzo** del prompt y ser **idéntica**, carácter por carácter. Esto se llama coincidencia de prefijo.
- El estado guardado es temporal. Los proveedores lo conservan durante un tiempo limitado, a menudo minutos, y renuevan ese plazo cuando se reutiliza. Las duraciones exactas varían y a veces son configurables, así que lee la documentación.
- La respuesta que obtienes es del mismo tipo que la que obtendrías sin caching. El caching es una optimización de cómo se procesa la entrada, no un cambio en el comportamiento del modelo.

## Cómo suelen funcionar los precios

Los detalles de precios cambian, así que toma esto como un patrón y confirma las cifras en la página de precios de tu proveedor.

- La [documentación de prompt caching de Anthropic](https://platform.claude.com/docs/en/build-with-claude/prompt-caching) describe un **recargo por escribir** un prefijo (1,25 veces el precio base de entrada para la vida útil por defecto de 5 minutos, 2 veces para la opción de 1 hora) y un precio **mucho menor por leer** (0,1 veces por defecto, menos en algunos modelos), según la comprobación del 2026-12-02.
- La [guía de prompt caching de OpenAI](https://developers.openai.com/api/docs/guides/prompt-caching) indica que el caching viene activado por defecto en los modelos compatibles y descuenta la entrada en caché hasta un 95 por ciento según el modelo.
- La [documentación de caching de Gemini](https://aistudio.google.com/docs/caching) describe el caching implícito (activado por defecto, sin recargo de escritura) y el explícito, que gestionas tú, con precios reducidos en los aciertos.

Como escribir puede costar un poco más, el caching compensa cuando el mismo prefijo se reutiliza varias veces dentro de la vida útil de la caché. Para un prompt que envías una sola vez, no sirve de nada.

## Cuándo vale la pena usar caching

Buenos candidatos:

1. **Prompts de sistema largos** compartidos por todos los usuarios, como políticas, guías de tono y descripciones de herramientas.
2. **Documentos de referencia** sobre los que se hacen muchas preguntas: un manual, un contrato, un artículo científico.
3. **Ejemplos few-shot**, las entradas y salidas de muestra que incluyes para enseñar un formato.
4. **Conversaciones de varios turnos y agentes**, donde la parte anterior de la conversación se repite en cada turno.
5. **Grandes bases de código o de conocimiento** entregadas como contexto a un asistente de programación.

Malos candidatos: prompts cortos, prompts que cambian por completo en cada solicitud y tareas puntuales.

## Cómo estructurar los prompts para el caching

Como solo se puede reutilizar un **prefijo** idéntico, el orden importa.

**Pon primero el contenido estable y al final el contenido cambiante.**

```
[ estable ] instrucciones del sistema
[ estable ] documentos de referencia
[ estable ] ejemplos
[ cambiante ] la pregunta actual del usuario
```

Errores comunes que rompen la caché:

- Poner una marca de tiempo, un nombre de usuario o un ID aleatorio al principio del prompt.
- Cambiar el orden de los ejemplos o de las herramientas entre solicitudes.
- Hacer pequeñas ediciones en las instrucciones, que alteran el prefijo e inician una nueva entrada de caché.
- Insertar un elemento cambiante en el medio y esperar que el texto posterior se reutilice. Todo lo que sigue a la primera diferencia se recalcula.

## Longitud mínima y otros límites

Los proveedores suelen exigir una longitud mínima del prompt para que el caching se aplique, y ese mínimo varía según el proveedor y el modelo. Los prompts muy cortos simplemente no se almacenan en caché. Los proveedores también limitan cuántos puntos de caché separados puedes marcar y cuánto tiempo viven las entradas. Consulta siempre la documentación vigente del modelo que usas, porque estos detalles se actualizan a menudo.

## Caching en las herramientas que ya usas

No hace falta llamar a una API para beneficiarte. Muchos asistentes de programación y herramientas basadas en chat usan caching entre bastidores para que las conversaciones largas y los contextos de proyecto grandes sigan siendo asequibles y ágiles. Incluso así, tus hábitos cuentan: mantener una descripción estable del proyecto al comienzo de tu contexto y evitar ediciones innecesarias en ella ayuda a esos sistemas a reutilizar lo que ya han procesado. Si usas un asistente como Claude Code, nuestra [guía para principiantes](https://aistepguide.com/es/guides/claude-code-para-principiantes/) explica cómo encajan los archivos de proyecto y las sesiones.

## Caching frente a otras ideas para ahorrar

| Técnica | Qué ahorra | Contrapartida |
| --- | --- | --- |
| Prompt caching | Costo y tiempo de la entrada repetida | Requiere prefijos estables y almacenamiento temporal |
| Prompts más cortos | Tokens de todo tipo | Menos detalle para el modelo |
| Modelos más pequeños | Precio por token | Puede bajar la calidad en tareas difíciles |
| [RAG](https://aistepguide.com/es/guides/rag-ia-para-principiantes/) | Evita enviar documentos enteros | Requiere montar un sistema de recuperación |
| Resumir el historial | Tokens en chats largos | Se pierde algo de detalle |

Estos enfoques se combinan bien. Un diseño habitual es un prompt de sistema en caché (más sobre [cómo escribir buenos prompts](https://aistepguide.com/es/guides/como-escribir-prompts/)), recuperación para los documentos relevantes y un resumen breve de los turnos anteriores.

## Cómo comprobar que funciona

Si usas una API, lee la información de uso que se devuelve con cada respuesta. Los proveedores indican cuántos tokens de entrada se escribieron en la caché, cuántos se leyeron de ella y cuántos se procesaron de forma normal. Si el número de "lectura" se queda en cero cuando esperas aciertos, lo más probable es que el prefijo cambie entre solicitudes o que el prompt sea más corto que el mínimo.

## Para ir más a fondo

**Cálculo del punto de equilibrio.** Supuestos: caché por defecto de Anthropic de 5 minutos, escritura a 1,25 veces y lectura a 0,1 veces el precio base de entrada (algunos modelos leen más barato), un prefijo de P tokens, N solicitudes dentro de la vida útil de la caché y acierto en todas. El costo, en unidades de P x precio base, es N sin caching y 1,25 + 0,1 x (N - 1) con caching. Para N = 2 son 1,35 frente a 2. Para N = 10, 2,15 frente a 10. Para N = 1, el caching cuesta 1,25 frente a 1, así que pierde. Si las solicitudes llegan con más de 5 minutos de diferencia, cada una paga de nuevo la escritura, y la opción de 1 hora (escritura a 2x) puede encajar mejor. Rehaz la cuenta con la lista de precios vigente de tu proveedor.

**Ejemplo para copiar (API Messages de Anthropic, SDK de Python; revisa la documentación vigente para nombres de modelo y versiones).**

```python
import anthropic

client = anthropic.Anthropic()  # lee ANTHROPIC_API_KEY del entorno
resp = client.messages.create(
    model="MODEL_ID_HERE",  # marcador: elige un modelo vigente
    max_tokens=300,
    system=[{
        "type": "text",
        "text": LONG_STABLE_INSTRUCTIONS,           # tu prefijo estable
        "cache_control": {"type": "ephemeral"},     # punto de corte tras este bloque
    }],
    messages=[{"role": "user", "content": "Aquí va la pregunta que cambia"}],
)
print(resp.usage.cache_creation_input_tokens, resp.usage.cache_read_input_tokens, resp.usage.input_tokens)
```

Ejecútalo dos veces en menos de cinco minutos. La primera llamada debería informar tokens de creación de caché y la segunda, tokens de lectura. Según la documentación, la entrada total es lectura + creación + tokens sin caché.

**Guía de diagnóstico cuando los aciertos se quedan en cero:**

1. ¿El prefijo supera la longitud mínima del modelo? Anthropic indica mínimos de 512 a 4096 tokens según el modelo, y los prompts más cortos se procesan sin caché y sin avisar.
2. Compara los primeros 500 caracteres de dos solicitudes. Las marcas de tiempo y los ID suelen ser los culpables.
3. ¿Cambian las definiciones de herramientas o su orden?
4. ¿Pasó más tiempo que la vida útil de la caché entre las llamadas?
5. En OpenAI, lee `cached_tokens` en los detalles de uso y valora una `prompt_cache_key` estable; las claves influyen en el enrutamiento, pero no garantizan un acierto.

**Seguridad y privacidad.** El contenido en caché sigue siendo tu dato. Lee las condiciones de retención de datos del proveedor y nunca pongas secretos de un usuario concreto en un prefijo compartido (más en [usar IA de forma segura](https://aistepguide.com/es/guides/usar-ia-de-forma-segura/)).

**Cuándo este consejo NO aplica.** Las aplicaciones de poco volumen, los prompts por debajo del mínimo y el tráfico repartido a lo largo de muchas horas apenas se beneficiarán. Quien usa una aplicación de chat no puede controlar nada de esto. Para ver dónde encajan los tokens en caché respecto a la ventana, consulta nuestra [guía de la ventana de contexto](https://aistepguide.com/es/guides/ventana-de-contexto-ia/).

## Ideas clave

- El prompt caching reutiliza la forma ya procesada de un prefijo de prompt idéntico.
- Reduce el costo y la latencia del contenido repetido, no de los prompts únicos.
- Pon el contenido estable primero y el variable al final.
- No te fíes de precios ni límites de tiempo exactos que veas en un artículo. Consulta la documentación actual del proveedor.
- Verifica con los informes de uso que realmente se producen aciertos de caché.

Descarga la [lista de verificación gratuita de prompt caching](https://aistepguide.com/es/resources/checklist-prompt-caching/) de más abajo para revisar tus propios prompts antes de ponerlos en producción.

**Fuentes (revisadas el 2026-12-02)**

- [Anthropic: Prompt caching](https://platform.claude.com/docs/en/build-with-claude/prompt-caching)
- [OpenAI: Prompt caching](https://developers.openai.com/api/docs/guides/prompt-caching)
- [Google Gemini API: Context caching](https://aistudio.google.com/docs/caching)
- [Anthropic: Context windows](https://platform.claude.com/docs/en/build-with-claude/context-windows)

## Preguntas frecuentes

### ¿El prompt caching cambia las respuestas que obtengo?

No. Cambia cómo se procesa y se factura la entrada, no lo que se le pregunta al modelo. No debería afectar a la calidad de la respuesta.

### ¿Cuánto dura un prompt en caché?

Depende del proveedor y de la configuración. Muchas cachés duran unos minutos y se renuevan cada vez que se usan, y algunos proveedores ofrecen opciones más largas. Consulta la documentación para conocer las cifras exactas.

### ¿Necesito ser desarrollador para usarlo?

El control directo requiere acceso a la API. Las personas que no programan se benefician de forma indirecta, porque muchos productos de IA usan caching internamente.

### ¿Es lo mismo el caching que una memoria del modelo sobre mí?

No. El caching es una optimización temporal del rendimiento sobre texto idéntico. No es una memoria sobre ti ni sobre tus chats anteriores.

### ¿Qué rompe un acierto de caché?

Cualquier cambio en el prefijo: una redacción distinta, contenido reordenado, una marca de tiempo nueva o un modelo o una lista de herramientas diferente. Mantén estable el comienzo del prompt.

---
AI Step Guide · https://aistepguide.com/es/guides/prompt-caching-que-es/
