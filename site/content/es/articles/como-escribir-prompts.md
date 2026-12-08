---
id: prompts
title: Cómo escribir prompts: un prompt flojo, línea por línea
description: Desarma un prompt flojo línea por línea y reconstrúyelo con siete hábitos para escribir prompts claros, con antes y después, plantilla y diagnóstico.
date: 2026-11-21
order: 4
resource: prompts
related: tokens, agents, free-workflow
value: Añade un marco rápido para decidir qué hábito aplicar, una plantilla con delimitadores para el texto pegado, una rutina de prueba de cinco casos y una lista de fallos con enlaces a las guías de los proveedores.
verified: 2026-12-06
sources: Anthropic, Prompting best practices|https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices;;OpenAI, Prompt engineering guide|https://developers.openai.com/api/docs/guides/prompt-engineering;;OWASP GenAI, LLM01 Prompt Injection|https://genai.owasp.org/llmrisk/llm01-prompt-injection/;;OpenAI Help, What are tokens and how to count them|https://help.openai.com/en/articles/4936856-what-are-tokens-and-how-to-count-them
format: teardown
opening: question
---

¿Por qué la misma IA le da a una persona una respuesta afilada y útil, y a otra una respuesta tibia? Casi siempre el modelo es el mismo y la diferencia está en el prompt. Un prompt es el texto que le das a un modelo de IA para decirle lo que quieres. Los buenos prompts no son hechizos ni frases secretas. Son **instrucciones claras con el contexto suficiente**, las que le darías a un colega nuevo y capaz que no sabe nada de tu situación.

En vez de enumerar reglas, esta guía toma **un prompt flojo y realista**, lo desarma línea por línea y lo reconstruye. Cada arreglo corresponde a un hábito que puedes reutilizar. Es la guía para el uso cotidiano; si construyes productos y quieres el catálogo de técnicas (cadena de pensamiento, evaluación, salidas estructuradas), apóyate en la [guía de ingeniería de prompts de OpenAI](https://developers.openai.com/api/docs/guides/prompt-engineering).

## El paciente: un prompt flojo (ejemplo)

El prompt de abajo es un **ejemplo que escribimos para este análisis**. Es típico de lo que la gente envía; no es una cita de una persona real ni un benchmark.

```
1  Eres el mejor experto en marketing del mundo. Respira hondo.
2  Escribe algo sobre nuestra nueva suscripción de café para el boletín.
3  Que quede bien, no muy largo, creativo pero profesional.
4  Aquí van mis notas: [tres páginas de notas pegadas]
5  No cometas ningún error.
```

Lo que suele llegar de vuelta: un párrafo genérico y animado con datos inventados, de longitud equivocada y con un tono que serviría para cualquier producto. Veamos por qué, línea por línea.

## Disección: qué hace cada línea

Numeración de los hábitos: 1 objetivo y público, 2 contexto que falta, 3 formato de salida, 4 ejemplos, 5 pasos más pequeños, 6 una definición de «bueno», 7 iterar como editor.

**Línea 1: «el mejor experto en marketing del mundo... respira hondo».** Casi pura tradición oral. Un rol puede ayudar al modelo a elegir vocabulario y nivel, pero el halago y las frases rituales no aportan información. Prueba los cambios con tu propia tarea en lugar de fiarte de un truco viral. Además, la línea nunca dice quién es el lector. *Solución: sustitúyela por objetivo y público (hábito 1).* Nombrar al lector le dice al modelo qué incluir, qué omitir y qué tono usar.

> Flojo: «Explica los tokens.»
> Mejor: «Explica qué son los tokens a la dueña de un pequeño negocio que nunca ha usado una API de IA. Quiere entender por qué le sube la factura.»

**Línea 2: «Escribe algo sobre nuestra nueva suscripción de café.»** «Algo» deja al azar el tipo de texto, el propósito y la llamada a la acción. El modelo tiene que adivinar, y sus apuestas muchas veces no coinciden con las tuyas. *Solución: di para qué sirve el resultado y cuál es la única tarea (hábitos 1 y 3).*

**Línea 3: «Que quede bien, no muy largo, creativo pero profesional.»** Cada adjetivo es imposible de medir. «No muy largo» no tiene número, «bien» no tiene prueba y «creativo pero profesional» tira en dos direcciones. *Solución: describe el formato y da límites comprobables: una tabla, cinco viñetas, un correo de 150 palabras, campos con nombre (hábito 3).* Todavía mejor, muestra un ejemplo (hábito 4). La [guía de prompts de Anthropic](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices) considera los ejemplos una de las formas más fiables de orientar formato, tono y estructura, y sugiere de 3 a 5 ejemplos. La guía de OpenAI recomienda unos pocos pares de entrada y salida diversos.

```
Reescribe los nombres de producto con este estilo:
Entrada: "Súper Mega Licuadora 3000"
Salida: "Licuadora 3000 - silenciosa, jarra de 1,5 L"
Entrada: "Ultra Aspiradora X"
Salida:
```

Asegúrate de que tus ejemplos coincidan con lo que de verdad quieres, porque el modelo copia sus patrones, incluidos los accidentales.

**Línea 4: las notas pegadas.** Es el instinto correcto (hábito 2: da el contexto que el modelo no puede conocer) con dos defectos. Tres páginas cuestan [tokens](@guide:tokens) (el [artículo de ayuda de OpenAI](https://help.openai.com/en/articles/4936856-what-are-tokens-and-how-to-count-them) explica cómo contarlos) y pueden enterrar la instrucción, y nada separa los datos de las instrucciones. *Solución: incluye solo lo que necesita un recién llegado listo y encierra el texto pegado entre etiquetas.* Decide también si la tarea es de un paso o de varios (hábito 5): para trabajos grandes, pide un esquema, revísalo y después pide cada sección.

**Línea 5: «No cometas ningún error.»** No se puede comprobar, así que no cambia nada. Lo que sí ayuda es una regla que el modelo pueda seguir: «Usa solo los datos de las notas», «Si falta algo, dilo en vez de adivinar» (hábito 6). Los modelos de lenguaje pueden producir texto seguro de sí mismo pero equivocado, así que pedirles que separen hechos de suposiciones, y verificar tú las afirmaciones importantes, es parte de usarlos con responsabilidad. Nuestra [guía sobre alucinaciones](@guide:hallucination) profundiza en esto.

## La reconstrucción: antes y después

```diff
- Eres el mejor experto en marketing del mundo. Respira hondo.
- Escribe algo sobre nuestra nueva suscripción de café para el boletín.
- Que quede bien, no muy largo, creativo pero profesional.
- Aquí van mis notas: [tres páginas de notas pegadas]
- No cometas ningún error.
+ Rol: Eres redactor de una pequeña tostaduría de café.
+ Objetivo: Anunciar la nueva suscripción a clientes actuales para que prueben el servicio.
+ Público: personas que preparan café en casa y ya compran nuestros granos; tono cercano, sin jerga.
+ Tarea: Escribe el texto del boletín.
+ Formato: un asunto y después entre 90 y 110 palabras, con una sola frase final de llamada a la acción.
+ Criterio de calidad: Usa solo los datos de <notas>. Si falta el precio o la fecha de entrega, escribe "no consta".
+ <notas>
+ [solo los párrafos relevantes, no tres páginas]
+ </notas>
```

Mira lo que cambió: cinco líneas vagas pasaron a seis líneas con etiqueta más un bloque delimitado. Cada etiqueta responde una pregunta que el modelo, si no, adivinaría. El prompt es algo más largo y cuesta unos tokens más, pero elimina las conjeturas que provocan una segunda y una tercera ronda de correcciones.

## Tras la primera respuesta: edita como un editor (hábito 7)

Tu primer prompt es un borrador. Lee la respuesta, localiza el hueco y contesta con una corrección concreta: «Más corto y sin jerga.» «Conserva el asunto y reescribe el cuerpo para principiantes.» «Asumiste público de España. Los lectores están en México.» El comentario específico supera a «inténtalo otra vez». Si la conversación se alarga y se enreda, abre un chat nuevo con un resumen breve de lo aprendido, como explica nuestra [guía de la ventana de contexto](@guide:context).

Cuando la respuesta sigue floja, esta tabla te ayuda a encontrar la causa:

| Síntoma | Causa probable | Solución |
| --- | --- | --- |
| Demasiado genérico | Falta público o contexto | Añade para quién es y un escenario concreto |
| Formato equivocado | No se indicó el formato | Especifica estructura y longitud |
| Demasiado largo | Sin límite de longitud | Fija un número de palabras o de elementos |
| Datos inventados | El modelo adivina | Aporta el texto fuente y pide «desconocido» si no está seguro |
| Ignora una regla | Regla enterrada en un prompt largo | Muévela al final, hazla corta y explícita |
| Resultados inconsistentes | Instrucción vaga | Añade un ejemplo y una lista de verificación |

## Plantilla reutilizable

Cópiala y rellena los corchetes. No necesitas todas las líneas cada vez; una petición corta con objetivo y formato claros ya supera a la mayoría de los prompts de una línea.

```
Rol: Eres [rol] y ayudas a [público].
Objetivo: [para qué sirve el resultado].
Contexto: [datos, material pegado, restricciones].
Tarea: [lo concreto que debe hacer].
Formato: [estructura, longitud, tono].
Criterio de calidad: [reglas a seguir; avisa si no estás seguro].
```

Las reglas permanentes que valen para todos los chats van en un prompt del sistema, que cuenta para la ventana de contexto igual que tu propio mensaje.

## Para ir más a fondo

**Marco de decisión: ¿qué arreglar primero?**

| Tu problema | Prueba primero | Contrapartida |
| --- | --- | --- |
| La salida es genérica | Público y contexto (hábitos 1 y 2) | Prompt más largo, más tokens |
| El formato se desvía | Formato y luego un ejemplo (hábitos 3 y 4) | El modelo puede copiar detalles accidentales de tu ejemplo |
| Falla un razonamiento o una tarea de varias partes | Pasos (hábito 5) | Más turnos, más coste |
| Los datos son erróneos | Pega el texto fuente y permite «desconocido» | Tú aportas y compruebas la fuente |
| Necesitas el mismo resultado cada día | Guarda una plantilla y pruébala | Mantenimiento cuando cambie el modelo |

**Plantilla para material pegado.** Delimita el texto no confiable para que el modelo distinga datos de instrucciones. Tanto OpenAI como Anthropic sugieren delimitadores o etiquetas tipo XML para esto:

```
<instrucciones>
Resume el texto de <fuente> en 5 viñetas para [público].
Usa solo los datos de <fuente>. Si falta algo, escribe "no consta".
</instrucciones>
<fuente>
[pega aquí el texto]
</fuente>
```

Esto ayuda, pero no te hace inmune. Si el texto pegado viene de una página web o de un correo, puede traer instrucciones propias. Lee la [entrada de OWASP sobre inyección de prompts](https://genai.owasp.org/llmrisk/llm01-prompt-injection/) antes de darle herramientas a un modelo, y mira nuestra [guía de agentes](@guide:agents) para saber qué cambian las herramientas.

**Rutina de cinco casos (15 minutos).** Antes de depender de un prompt, pruébalo con cinco entradas reales: dos típicas, una muy corta, una desordenada y una que deba rechazarse o responderse con «desconocido». Anota primero lo que esperabas y luego compara. La guía de OpenAI también aconseja fijar una versión del modelo y construir evaluaciones para prompts de producción.

**Fallos típicos:**

- Contradecirte («sé breve» y «cubre todo»).
- Pegar la misma regla tres veces con palabras distintas.
- Ejemplos que son todos iguales, de modo que el modelo se sobreajusta.
- Confiar en un prompt que funcionó una vez. Varía la entrada.

**Privacidad.** No pegues contraseñas, datos privados de clientes ni documentos confidenciales en una herramienta si no entiendes y aceptas su política de datos, y comprueba si las conversaciones pueden usarse para mejorar los modelos.

**Cuándo esto no se aplica:** Para una pregunta casual y puntual basta una frase normal. En procesos automatizados, añade salida estructurada y evaluación. Los modelos de razonamiento pueden necesitar menos instrucciones paso a paso, así que revisa la guía vigente de tu proveedor. No medimos estos hábitos nosotros mismos: salen de la guía de los proveedores y de la práctica, y el prompt de ejemplo es ilustrativo.

Descarga la [plantilla de prompts y hoja de diagnóstico gratuita](@res:prompts) que aparece más abajo para tener estos hábitos a mano.

## Ideas clave

- Lo específico gana a lo ingenioso: objetivo, público, contexto, formato y criterio de calidad.
- Sustituye los adjetivos por límites comprobables.
- Los ejemplos enseñan el estilo más rápido que las descripciones.
- Divide los trabajos grandes en pasos e itera con comentarios concretos.
- Pide al modelo que señale su incertidumbre y verifica los datos importantes.
- Guarda como plantillas los prompts que funcionan.

## Fuentes

**Última verificación: 2026-12-06.**

- [Anthropic: Prompting best practices](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices)
- [OpenAI: Prompt engineering guide](https://developers.openai.com/api/docs/guides/prompt-engineering)
- [OWASP GenAI: LLM01 Prompt Injection](https://genai.owasp.org/llmrisk/llm01-prompt-injection/)
- [OpenAI: What are tokens and how to count them](https://help.openai.com/en/articles/4936856-what-are-tokens-and-how-to-count-them)

## Preguntas frecuentes

### ¿Qué longitud debe tener un prompt?

La necesaria para incluir el objetivo, el contexto esencial y el formato, y ni una palabra más. Un prompt corto y preciso supera a uno largo y vago.

### ¿Debo ser amable con la IA?

La cortesía es opcional para los resultados. Importan más las instrucciones claras. Usa el tono que te mantenga constante y que resulte cómodo a tu equipo.

### ¿Los prompts funcionan igual en todos los modelos?

Los hábitos se trasladan bien, pero los modelos difieren en estilo y puntos fuertes. Si un prompt rinde poco, prueba cambios pequeños en el modelo concreto que usas.

### ¿Qué diferencia hay entre un prompt del sistema y uno de usuario?

El prompt del sistema fija reglas permanentes y un rol para toda la conversación, y suele colocarlo la aplicación o el desarrollador. El de usuario es tu petición del momento. Ambos cuentan para la ventana de contexto.

### ¿Puede la IA escribir mis prompts?

Sí. Puedes pedirle a un modelo que convierta una idea en bruto en un prompt estructurado o que te haga preguntas aclaratorias primero. Revisa el resultado y pruébalo antes de depender de él.
