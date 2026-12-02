# Cómo escribir prompts para IA: 7 hábitos que funcionan

> Cómo escribir prompts más claros: siete hábitos con ejemplos antes y después, una plantilla reutilizable y cómo corregir respuestas flojas.

Un prompt es el texto que le das a un modelo de IA para decirle lo que quieres. Los buenos prompts no son hechizos mágicos ni frases secretas. Son **instrucciones claras con el contexto suficiente**, lo mismo que le darías a un colega nuevo y capaz que no sabe nada de tu situación. En esta guía aprenderás cómo escribir prompts mejores con siete hábitos que mejoran los resultados en cualquier asistente importante, una plantilla que puedes reutilizar y una manera sencilla de reparar una respuesta decepcionante.

## Por qué importan los prompts

Un modelo predice una respuesta útil a partir del texto que recibe. Si tu petición es vaga, el modelo tiene que adivinar el público, la extensión, el formato y el objetivo, y sus conjeturas muchas veces no coincidirán con lo que tenías en mente. La solución rara vez es "una redacción más ingeniosa". Casi siempre es **información más concreta**.

## Hábito 1: Indica el objetivo y el público

Débil: "Explica los tokens."

Mejor: "Explica qué son los tokens a la dueña de un pequeño negocio que nunca ha usado una API de IA. Quiere entender por qué le sube la factura."

Nombrar al lector le dice al modelo qué incluir, qué omitir y qué tono usar. Nombrar el propósito le dice cómo es una buena respuesta.

## Hábito 2: Aporta el contexto que el modelo no puede conocer

El modelo no conoce tu empresa, tus archivos, tus restricciones ni lo que intentaste ayer. Añade los datos que importan:

- quién eres y para qué sirve la tarea
- los antecedentes relevantes, pegados o resumidos
- restricciones como presupuesto, plazo, herramientas o límites de palabras
- lo que ya has probado

Eso sí, no pegues todo. El texto de más cuesta [tokens](https://aistepguide.com/es/guides/que-son-los-tokens-en-ia/) y puede distraer. Incluye lo que necesitaría una persona inteligente que viene de fuera.

## Hábito 3: Di exactamente cómo debe ser la salida

Describe el formato: una tabla, cinco viñetas, un correo de 150 palabras, JSON con campos con nombre, un plan numerado. Si quieres un orden o unos encabezados concretos, enuméralos.

Débil: "Dame ideas para un boletín."

Mejor: "Dame 8 ideas de temas para un boletín dirigido a fotógrafos principiantes. Entrega una tabla con tres columnas: título, enfoque en una frase y por qué los lectores lo abrirían."

## Hábito 4: Muestra un ejemplo

Uno o dos ejemplos del estilo o la estructura que buscas suelen funcionar mejor que párrafos de descripción. Esto se llama **few-shot prompting** (prompts con ejemplos). La [guía de prompting de Anthropic](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices) considera los ejemplos una de las formas más fiables de dirigir formato, tono y estructura, y sugiere varios y variados, mientras que la [guía de prompt engineering de OpenAI](https://developers.openai.com/api/docs/guides/prompt-engineering) recomienda unos pocos pares de entrada y salida diversos.

```
Reescribe los nombres de producto con este estilo:
Entrada: "Súper Mega Licuadora 3000"
Salida: "Licuadora 3000 - silenciosa, jarra de 1,5 L"
Entrada: "Ultra Aspiradora Limpia X"
Salida:
```

Asegúrate de que tus ejemplos coincidan con lo que realmente quieres, porque el modelo copiará sus patrones, incluidos los accidentales.

## Hábito 5: Divide las tareas grandes en pasos

Las peticiones grandes y enredadas producen respuestas confusas. Divide el trabajo:

1. Pide un esquema.
2. Revísalo y corrígelo.
3. Pide cada sección por turnos.
4. Pide una edición final contra una lista de verificación.

También puedes pedirle al modelo que planifique primero: "Antes de escribir, enumera los pasos que seguirás y la información que te falta". Dejar que el modelo haga preguntas suele ahorrar varias rondas de corrección.

## Hábito 6: Define qué significa "bueno"

Dale al modelo criterios con los que pueda comprobarse: "Usa solo los datos del texto de abajo", "Mantén las frases por debajo de 20 palabras", "Cita el número de párrafo de cada afirmación", "Si no estás seguro, dilo en lugar de adivinar".

Esa última instrucción es importante. Los modelos de lenguaje pueden producir textos muy seguros de sí mismos pero erróneos (lo explicamos en la guía sobre [alucinaciones](https://aistepguide.com/es/guides/alucinaciones-ia-que-son-y-como-evitarlas/)). Pedirles que separen los hechos de las suposiciones, y verificar tú mismo las afirmaciones importantes, forma parte de usarlos con responsabilidad.

## Hábito 7: Itera como un editor

Tu primer prompt es un borrador. Lee la respuesta, detecta la carencia y contesta con una corrección precisa:

- "Más corto, y quita la jerga."
- "Conserva las secciones 1 y 3, y reescribe la 2 para principiantes."
- "Asumiste un público de España. Los lectores están en Latinoamérica."

Los comentarios específicos funcionan mejor que "inténtalo de nuevo". Si una conversación se alarga y se desordena, empieza un chat nuevo con un resumen breve de lo que aprendiste. Consulta nuestra [guía de la ventana de contexto](https://aistepguide.com/es/guides/ventana-de-contexto-ia/) para entender por qué esto ayuda.

## Una plantilla de prompt reutilizable

Copia esto y completa los corchetes:

```
Rol: Eres [rol] y ayudas a [público].
Objetivo: [para qué sirve el resultado].
Contexto: [datos, material pegado, restricciones].
Tarea: [lo concreto que hay que hacer].
Formato: [estructura, extensión, tono].
Nivel de calidad: [reglas que seguir; avisa si no estás seguro].
```

No necesitas todas las líneas cada vez. Una petición breve con un objetivo y un formato claros ya supera a la mayoría de los prompts de una sola línea.

## Cómo arreglar una respuesta floja: un diagnóstico rápido

| Síntoma | Causa probable | Solución |
| --- | --- | --- |
| Demasiado genérica | Falta el público o el contexto | Añade para quién es y un escenario concreto |
| Formato equivocado | No se indicó el formato | Especifica estructura y extensión |
| Demasiado larga | Sin límite de longitud | Fija un número de palabras o de elementos |
| Datos inventados | El modelo adivina | Aporta el texto fuente y permite responder "no lo sé" |
| Ignora una regla | La regla quedó enterrada en un prompt largo | Muévela al final, hazla corta y explícita |
| Resultados inconsistentes entre ejecuciones | Instrucción vaga | Añade un ejemplo y una lista de verificación |

## ¿Funcionan las "palabras mágicas"?

Frases como "respira hondo" o "eres el mejor experto del mundo" son sobre todo folclore. Las instrucciones de rol pueden ayudar al modelo a elegir vocabulario y nivel, pero una tarea concreta, el contexto y el formato importan mucho más. Prueba los cambios con tu propia tarea en lugar de fiarte de un consejo viral.

## Nociones básicas de seguridad y privacidad

No pegues contraseñas, datos privados de clientes ni documentos confidenciales en una herramienta a menos que entiendas y aceptes su política de datos. Revisa los ajustes de la aplicación que usas para saber si las conversaciones pueden emplearse para mejorar los modelos (por ejemplo, los [controles de datos de OpenAI](https://help.openai.com/en/articles/7730893-data-controls-faq)). Tienes más en nuestra guía de [uso seguro de la IA](https://aistepguide.com/es/guides/usar-ia-de-forma-segura/).

## Para ir más a fondo

**Marco de decisión: ¿qué hábito aplicar primero?**

| Tu problema | Prueba primero | Contrapartida |
| --- | --- | --- |
| La salida es genérica | Hábitos 1 y 2 (público, contexto) | Prompt más largo, más tokens |
| El formato se desvía una y otra vez | Hábito 3 y luego el 4 (ejemplo) | El modelo puede copiar detalles accidentales de tu ejemplo |
| Una tarea de razonamiento o de varias partes sale mal | Hábito 5 (pasos) | Más turnos, más costo |
| Los datos son falsos | Pega el texto fuente y permite responder "no consta" | Tienes que aportar y comprobar la fuente |
| Necesitas el mismo resultado cada día | Guarda una plantilla y pruébala | Mantenimiento cuando cambia el modelo |

**Plantilla para material pegado.** Delimita el texto no fiable para que el modelo distinga los datos de las instrucciones. Las guías de OpenAI y de Anthropic sugieren delimitadores o etiquetas tipo XML para esto:

```
<instructions>
Resume en 5 viñetas el texto de <source> para [público].
Usa solo datos de <source>. Si falta algo, escribe "no consta".
</instructions>
<source>
[pega aquí el texto]
</source>
```

Ayuda, pero no te hace inmune. Si el texto pegado viene de una página web o de un correo, puede traer sus propias instrucciones; lee la [entrada de prompt injection de OWASP](https://genai.owasp.org/llmrisk/llm01-prompt-injection/) antes de darle herramientas a un modelo (y mira nuestra guía de [uso seguro de la IA](https://aistepguide.com/es/guides/usar-ia-de-forma-segura/)).

**Rutina de cinco casos (15 minutos).** Antes de fiarte de un prompt, pruébalo con cinco entradas reales: dos típicas, una muy corta, una desordenada y una que debería rechazarse o responderse con "no consta". Anota primero qué esperabas y compáralo después. La guía de OpenAI también aconseja fijar una versión del modelo y crear evaluaciones para los prompts en producción.

**Fallos típicos:**

- Contradecirte ("sé breve" y "cubre todo").
- Pegar la misma regla tres veces con palabras distintas.
- Ejemplos todos iguales, con lo que el modelo se sobreajusta.
- Fiarte de un prompt que funcionó una vez. Varía la entrada.
- Dar por probado un prompt viral. Nosotros no hicimos un benchmark de los siete hábitos; vienen de guías de los proveedores y de la práctica.

**Cuándo este consejo NO aplica.** Para preguntas casuales y puntuales basta una frase normal. En flujos automatizados hay que añadir salida estructurada y evaluación. Y los modelos de razonamiento pueden necesitar menos instrucciones paso a paso, así que consulta la guía vigente de tu proveedor.

## Ideas clave

- Lo específico supera a lo ingenioso: objetivo, público, contexto, formato y nivel de calidad.
- Los ejemplos enseñan el estilo más rápido que las descripciones.
- Divide los trabajos grandes en pasos e itera con comentarios precisos.
- Pide al modelo que señale la incertidumbre y verifica los datos importantes.
- Guarda como plantillas los prompts que funcionan.

Descarga la [plantilla de prompt y la hoja de diagnóstico gratuitas](https://aistepguide.com/es/resources/plantilla-de-prompt/) que encontrarás más abajo para tener estos hábitos a mano. Para seguir: cómo ahorrar [tokens](https://aistepguide.com/es/guides/que-son-los-tokens-en-ia/) y por qué importa la [ventana de contexto](https://aistepguide.com/es/guides/ventana-de-contexto-ia/).

**Fuentes (revisadas el 2026-12-02)**

- [Anthropic: Prompting best practices](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices)
- [OpenAI: Prompt engineering guide](https://developers.openai.com/api/docs/guides/prompt-engineering)
- [OWASP GenAI: LLM01 Prompt Injection](https://genai.owasp.org/llmrisk/llm01-prompt-injection/)

## Preguntas frecuentes

### ¿Qué longitud debe tener un prompt?

La que haga falta para incluir el objetivo, el contexto esencial y el formato, y ni una palabra más. Un prompt corto y preciso supera a uno largo y vago.

### ¿Debo ser amable con la IA?

La amabilidad es opcional para los resultados. Lo que importa más son las instrucciones claras. Usa el tono que te mantenga coherente y que resulte cómodo a tu equipo.

### ¿Los prompts funcionan igual en todos los modelos?

Los hábitos se trasladan bien, pero los modelos difieren en estilo y puntos fuertes. Si un prompt rinde menos, prueba cambios pequeños con el modelo concreto que usas.

### ¿Cuál es la diferencia entre un prompt de sistema y un prompt de usuario?

Un prompt de sistema fija reglas permanentes y un rol para toda la conversación, y suele colocarlo la aplicación o el desarrollador. Un prompt de usuario es tu petición del momento. Ambos cuentan para la ventana de contexto.

### ¿Puede la IA escribir mis prompts?

Sí. Puedes pedirle a un modelo que convierta una idea aproximada en un prompt estructurado o que te haga preguntas aclaratorias primero. Revisa el resultado y pruébalo antes de depender de él.

---
AI Step Guide · https://aistepguide.com/es/guides/como-escribir-prompts/
