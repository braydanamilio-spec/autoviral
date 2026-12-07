---
id: llm-explained
title: ¿Qué es un LLM? Grandes modelos de lenguaje, fácil
description: ¿Qué es un LLM? Descubre en lenguaje claro cómo un gran modelo de lenguaje predice la siguiente palabra, aprende de textos y escribe ensayos y código.
date: 2026-12-31
publish_at: 2026-12-31T11:00
order: 113
category: basics
tags: qué es un LLM|grandes modelos de lenguaje|cómo funciona la IA
tagkeys: llm|language-models|how-ai-works
flow: El texto se vuelve tokens>El modelo predice el siguiente token>Se repite muchas veces>El entrenamiento ajusta las predicciones>Herramientas y comprobaciones
glance: Truco central=predecir el siguiente token|Aprende de=enormes cantidades de texto|Límite principal=fluido no es lo mismo que cierto
anchors: qué es un LLM|gran modelo de lenguaje|LLM explicado|cómo funcionan los LLM|grandes modelos de lenguaje
sources: Vaswani et al., Attention Is All You Need (arXiv)|https://arxiv.org/abs/1706.03762;;Ouyang et al., Training language models to follow instructions with human feedback (arXiv)|https://arxiv.org/abs/2203.02155;;Google for Developers: Machine Learning Crash Course|https://developers.google.com/machine-learning/crash-course;;Anthropic: prompting best practices|https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices
related: tokens, context, hallucination, prompts
level: Principiante
verified: 2026-12-02
value: Una demostración ejecutable de 15 líneas sobre temperatura y softmax que hace tangible el muestreo del siguiente token, además de una tabla para decidir cuándo la herramienta adecuada es un LLM, un buscador o código corriente.
format: explainer-deep
opening: question
approved: 2026-12-05 owner standing rule 2026-12-04: web articles publish when QA passes; translation reviewed by a separate AI agent (owner decision 2026-12-05 relayed by coordinating session: no native review)
---

Si un gran modelo de lenguaje solo adivina la siguiente palabra, ¿cómo puede escribir un ensayo entero? La respuesta honesta es que «adivinar la siguiente palabra» es una tarea mucho más rica de lo que parece, y esta guía explica **qué es un LLM** desmontando la máquina por capas. Un LLM (*large language model*), o gran modelo de lenguaje, es la tecnología que está detrás de ChatGPT, Claude, Gemini y muchos otros asistentes. No necesitas matemáticas, pero sí llegamos hasta una demostración que puedes ejecutar.

## Una analogía: un autocompletado que leyó una biblioteca

Imagina la barra de sugerencias sobre el teclado de tu teléfono. Después de «nos vemos» te ofrece tres palabras. Ahora imagina una versión entrenada no con tus mensajes, sino con una enorme colección de libros, artículos, código y conversaciones, y entrenada para seguir instrucciones en lugar de limitarse a continuar frases. Dale «El gato se sentó en el» y preferirá «tapete» o «suelo». Dale un párrafo, pídele que siga, y seguirá eligiendo el siguiente fragmento, una y otra vez.

La analogía tiene límites, y los iremos marcando. El teclado de un teléfono mira la última o las dos últimas palabras. Un LLM mira todo lo que hay en la conversación hasta ese momento. De esa diferencia sale el ensayo.

## Toda la máquina en un diagrama

```text
tu texto
   |
   v
[ 1. Tokenizador ]  "The cat sat" -> [The][ cat][ sat]  -> números
   |
   v
[ 2. Transformer ]  muchas capas; la atención decide qué tokens
   |                anteriores importan para el siguiente
   v
[ 3. Puntuaciones ] una puntuación por cada posible siguiente token
   |
   v
[ 4. Muestreo ]     softmax -> probabilidades -> elegir uno (temperatura)
   |
   v
token nuevo --> se añade al texto --> vuelta al paso 1 (repetir)
```

Cada respuesta es este bucle ejecutado muchas veces. El entrenamiento decide los números que hay dentro del paso 2. Todo lo demás es contabilidad.

## Por dentro, capa por capa

### Tokens: lo que el modelo lee de verdad

Los modelos no leen palabras como tú. El texto se corta en **tokens**: a veces una palabra entera, a veces parte de una palabra, un signo de puntuación o un espacio. Cada token se convierte en una lista de números. Los límites, la velocidad y la facturación suelen contarse en tokens, no en palabras. Nuestra guía sobre [qué son los tokens](@guide:tokens) trae ejemplos, y la [hoja de referencia gratuita sobre tokens](@res:tokens) te ayuda a estimar costes y límites.

### Atención: cómo un pronombre encuentra su sustantivo

El invento clave es el **transformer**, presentado en el artículo de 2017 [Attention Is All You Need](https://arxiv.org/abs/1706.03762). Su mecanismo de atención permite al modelo sopesar qué tokens anteriores importan más para el siguiente. En «El trofeo no cabía en la maleta porque era demasiado grande», la atención ayuda a relacionar «era demasiado grande» con «trofeo», no con «maleta». Al apilar muchas capas de este tipo, el modelo puede sostener el hilo de un ensayo a lo largo de varios párrafos. Esta es la parte que la analogía del teclado no puede explicar.

### Entrenamiento: de dónde salen los números

El entrenamiento ocurre por etapas, y los detalles varían de una empresa a otra.

| Etapa | Qué ocurre | Efecto |
| --- | --- | --- |
| Preentrenamiento | Lee un volumen muy grande de texto y aprende a predecir los siguientes tokens | Destreza con el lenguaje, conocimiento amplio |
| Ajuste con instrucciones | Se entrena con ejemplos de preguntas y buenas respuestas | Atiende peticiones en lugar de solo continuar el texto |
| Entrenamiento con retroalimentación | La retroalimentación humana o automática ordena las respuestas; se empuja al modelo hacia las preferidas | Más útil, más seguro, mejor formateado |
| Evaluación | Los equipos buscan errores, sesgos y usos indebidos | Correcciones y versiones nuevas |

El artículo sobre [entrenar modelos de lenguaje para seguir instrucciones con retroalimentación humana](https://arxiv.org/abs/2203.02155) describe una forma influyente de hacer la etapa de retroalimentación. El [Machine Learning Crash Course](https://developers.google.com/machine-learning/crash-course) gratuito de Google es un buen siguiente paso, bien estructurado.

### Por qué surge un ensayo

Para predecir bien el siguiente token en miles de millones de frases, un modelo tiene que captar la gramática, el estilo, los hechos comunes, cómo se estructuran los argumentos y cómo se formatea el código. Un ensayo no se planifica como lo haría una persona. Surge de miles de elecciones bien informadas del siguiente token, cada una condicionada por todo lo anterior. Eso explica también por qué un modelo puede empezar una frase con seguridad y acabar acorralado por su propio argumento: no siempre conoce el final cuando escribe el principio.

## Ve el muestreo con tus propios ojos

El modelo produce una puntuación (un *logit*) para cada posible siguiente token. Una función softmax convierte las puntuaciones en probabilidades, y la temperatura las reescala antes de que se elija un token. Esto funciona con cualquier Python 3. Las puntuaciones son inventadas a modo de ilustración, no proceden de un modelo real:

```python
import math, random

def softmax(logits, temperature=1.0):
    scaled = [x / temperature for x in logits]
    m = max(scaled)                      # subtract max for numeric stability
    exps = [math.exp(x - m) for x in scaled]
    total = sum(exps)
    return [e / total for e in exps]

tokens = ["mat", "floor", "sofa", "democracy"]
logits = [4.0, 3.0, 2.5, -2.0]          # made-up scores
for t in (0.2, 1.0, 2.0):
    print(t, [f"{w}:{p:.2f}" for w, p in zip(tokens, softmax(logits, t))])
print(random.choices(tokens, weights=softmax(logits, 1.0))[0])
```

Con temperatura 0,2, «mat» obtiene cerca de 0,99; con 2,0 cae a cerca de 0,47 y las palabras improbables ganan peso. Una temperatura baja hace la salida más estable; una alta, más variada. Incluso con valores muy bajos, los modelos alojados a menudo no son perfectamente reproducibles, así que no construyas una prueba que necesite dos veces un texto idéntico. Nuestra [guía de prompts](@guide:prompts) muestra cómo experimentar con estos ajustes, y las [buenas prácticas de prompting de Anthropic](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices) cubren la parte de las instrucciones.

## Donde se rompe la analogía: límites y la herramienta adecuada

**Lo que un LLM no es.** No es un buscador: salvo que esté conectado a una herramienta de búsqueda o de documentos, genera texto a partir de patrones en lugar de consultar datos. No es una base de datos de hechos: guarda patrones estadísticos, por lo que puede mezclar o inventar detalles. Y su fluidez es una propiedad de la redacción, no una garantía de exactitud.

**Por qué se inventa cosas.** El objetivo es una continuación plausible, así que cuando falta información fiable, el texto más plausible puede ser falso. Es más probable con datos poco conocidos, hechos recientes, citas textuales, números y referencias. Consulta [alucinaciones de IA](@guide:hallucination).

**La memoria es la ventana de contexto.** El modelo solo «ve» los tokens que están dentro de su ventana: tus mensajes, sus respuestas y los archivos o resultados de herramientas. No lleva ninguna memoria oculta de chats pasados, salvo que haya una función de memoria activada. Consulta la [guía de la ventana de contexto](@guide:context).

**Coste y límites de conocimiento.** En el diseño transformer estándar, el trabajo de atención crece más que linealmente con la longitud de la entrada, y es una de las razones por las que las entradas largas cuestan más y van más lentas. Los proveedores facturan por tokens y publican sus precios vigentes. Además, el modelo no sabe nada posterior al final de sus datos de entrenamiento, a menos que una herramienta se lo proporcione.

| Tarea | Lo más adecuado | Por qué |
| --- | --- | --- |
| Redactar, reformular, resumir un texto que aportas | LLM | El lenguaje es su fuerte |
| Consultar un dato actual | Buscador, o un LLM con búsqueda | Hacen falta fuentes recientes y citables |
| Aritmética exacta, fechas, recuentos | Código o una calculadora | Determinista y comprobable |
| Respuestas a partir de tus documentos | LLM con recuperación de documentos | Le da el texto correcto para leer |

Los hábitos prácticos se desprenden del mecanismo: sé específico (consulta [cómo escribir mejores prompts](@guide:prompts) y la guía de ingeniería de prompts), aporta el texto fuente cuando importen los hechos, verifica nombres, números, fechas y citas, y trata la primera respuesta como un borrador. Nuestra lista de las [mejores herramientas de IA gratis](@guide:best-free-ai-tools) muestra en qué se diferencian los asistentes.

**Cuándo esto no se aplica:** La imagen de «predecir el siguiente token» es exacta para el mecanismo central, pero los productos reales añaden etapas de entrenamiento, herramientas, búsqueda y a veces pasos extra de razonamiento. Para esos sistemas, «solo adivina la siguiente palabra» se queda corto sobre lo que hace el producto completo, mientras que «lo entiende» lo exagera. El tamaño de los modelos a menudo no se publica, así que desconfía de cualquier cifra concreta de parámetros que veas citada.

## Practica con tokens

La forma más rápida de notar cómo funciona un LLM es observar en la práctica los tokens y el contexto. Abre nuestra [hoja de referencia gratuita sobre tokens](@res:tokens), prueba uno de tus prompts y fíjate en que un mensaje más largo ocupa más ventana. Cuando lo hayas visto, la predicción del siguiente token deja de ser una abstracción.

## Ideas clave

- Un LLM es un gran modelo de lenguaje entrenado para predecir el siguiente token de un texto.
- La atención sobre los tokens anteriores, repetida en bucle, es lo que convierte la predicción en ensayos, código y conversación.
- El entrenamiento combina la lectura de grandes cantidades de texto con ejemplos de instrucciones y retroalimentación.
- No es un buscador ni una base de datos, y un texto fluido puede seguir siendo falso.
- Da contexto y texto fuente, y verifica los detalles importantes.

## Preguntas frecuentes

### ¿Qué es un LLM en palabras sencillas?

Un LLM es un programa entrenado con una cantidad enorme de texto para predecir lo que viene después en una frase. Haciéndolo muchas veces, puede responder preguntas, resumir, traducir y escribir. No consulta las respuestas a menos que esté conectado a herramientas.

### ¿ChatGPT es un LLM?

ChatGPT es un producto de chat construido sobre grandes modelos de lenguaje. El modelo es el motor; la aplicación añade la interfaz de chat, las reglas de seguridad y a veces herramientas como la búsqueda o la lectura de archivos. Claude y Gemini funcionan de forma similar.

### ¿Cómo aprenden los LLM?

Primero aprenden patrones del lenguaje prediciendo texto a partir de conjuntos de datos muy grandes. Después se ajustan con ejemplos de buenas respuestas y con retroalimentación para que sigan instrucciones y se comporten de forma más útil. Las empresas usan métodos distintos y rara vez publican todos los detalles.

### ¿Por qué los LLM se equivocan con los hechos?

Generan texto plausible en lugar de recuperar hechos verificados. Cuando la información es escasa, falta o es ambigua, la continuación más plausible puede ser falsa. Dale al modelo material fuente y verifica todo lo importante.

### ¿Un LLM piensa o entiende?

Es un tema debatido. Puede realizar tareas que parecen razonamiento, pero funciona procesando números aprendidos a partir de texto y puede fallar de maneras sorprendentes. Lo más seguro es tratarlo como una potente herramienta de texto cuya salida revisas, no como una mente infalible.
