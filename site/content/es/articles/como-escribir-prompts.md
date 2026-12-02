---
id: prompts
title: Cómo escribir prompts para IA: 7 hábitos que funcionan
description: Cómo escribir prompts más claros para cualquier IA: siete hábitos con ejemplos antes y después, una plantilla reutilizable y cómo corregir respuestas flojas.
date: 2026-11-21
order: 4
resource: prompts
related: tokens, agents, free-workflow
---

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

Eso sí, no pegues todo. El texto de más cuesta [tokens](@guide:tokens) y puede distraer. Incluye lo que necesitaría una persona inteligente que viene de fuera.

## Hábito 3: Di exactamente cómo debe ser la salida

Describe el formato: una tabla, cinco viñetas, un correo de 150 palabras, JSON con campos con nombre, un plan numerado. Si quieres un orden o unos encabezados concretos, enuméralos.

Débil: "Dame ideas para un boletín."

Mejor: "Dame 8 ideas de temas para un boletín dirigido a fotógrafos principiantes. Entrega una tabla con tres columnas: título, enfoque en una frase y por qué los lectores lo abrirían."

## Hábito 4: Muestra un ejemplo

Uno o dos ejemplos del estilo o la estructura que buscas suelen funcionar mejor que párrafos de descripción. Esto se llama **few-shot prompting** (prompts con ejemplos).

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

Esa última instrucción es importante. Los modelos de lenguaje pueden producir textos muy seguros de sí mismos pero erróneos. Pedirles que separen los hechos de las suposiciones, y verificar tú mismo las afirmaciones importantes, forma parte de usarlos con responsabilidad.

## Hábito 7: Itera como un editor

Tu primer prompt es un borrador. Lee la respuesta, detecta la carencia y contesta con una corrección precisa:

- "Más corto, y quita la jerga."
- "Conserva las secciones 1 y 3, y reescribe la 2 para principiantes."
- "Asumiste un público de España. Los lectores están en Latinoamérica."

Los comentarios específicos funcionan mejor que "inténtalo de nuevo". Si una conversación se alarga y se desordena, empieza un chat nuevo con un resumen breve de lo que aprendiste. Consulta nuestra [guía de la ventana de contexto](@guide:context) para entender por qué esto ayuda.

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

No pegues contraseñas, datos privados de clientes ni documentos confidenciales en una herramienta a menos que entiendas y aceptes su política de datos. Revisa los ajustes de la aplicación que usas para saber si las conversaciones pueden emplearse para mejorar los modelos.

## Ideas clave

- Lo específico supera a lo ingenioso: objetivo, público, contexto, formato y nivel de calidad.
- Los ejemplos enseñan el estilo más rápido que las descripciones.
- Divide los trabajos grandes en pasos e itera con comentarios precisos.
- Pide al modelo que señale la incertidumbre y verifica los datos importantes.
- Guarda como plantillas los prompts que funcionan.

Descarga la plantilla de prompt y la hoja de diagnóstico gratuitas que encontrarás más abajo para tener estos hábitos a mano.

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
