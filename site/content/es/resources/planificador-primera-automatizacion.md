---
id: automation
title: Planificador de tu primera automatización: un ejemplo completo que puedes copiar
description: Planifica tu primera automatización con IA en una página. Mira el planificador completado con un ejemplo real, con el tiempo ahorrado, el prompt, las reglas de seguridad y el plan de pruebas.
date: 2026-11-28
updated: 2026-12-02
verified: 2026-12-02
format: worked-planner
tags: automatización con IA | planificación de flujos de trabajo | primera automatización | n8n | automatización del correo | plantilla de prompt de IA
value: Un planificador completado de principio a fin para una automatización concreta, con un cálculo del tiempo ahorrado, un prompt que funciona y un plan de pruebas que puedes adaptar.
image: /img/resources/first-automation-planner.svg
image_alt: El planificador de la primera automatización completado para la bandeja de entrada de una tienda: objetivo, disparador, entrada, paso de IA, salida y responsable, todo en borradores y con revisión humana.
---

Una buena primera automatización ahorra unos 40 minutos a la semana, no toca dinero y nunca envía nada por sí sola. Esta página muestra el planificador completado para un ejemplo, para que veas qué aspecto tiene lo «bueno» antes de rellenar el tuyo.

![El planificador completado para la bandeja de entrada de una tienda|Ejemplo: etiquetar y redactar respuestas, solo borradores, una persona los revisa.](/img/resources/first-automation-planner.svg)

## El ejemplo: la bandeja de entrada de una tienda

Dana lleva una pequeña pastelería en línea. Una bandeja de entrada compartida recibe unos 25 correos a la semana, sobre todo «¿Dónde está mi pedido?», «¿Puedo cambiar la fecha?» y, de vez en cuando, una queja. Dedica unos 2 minutos a cada uno: leer, decidir el tipo y escribir una respuesta. Son unos 50 minutos a la semana.

**Supuestos, indicados para que puedas cambiarlos:** 25 correos a la semana, 2 minutos cada uno a mano, 10 minutos a la semana para revisar los borradores. Tiempo ahorrado: 50 menos 10 = unos 40 minutos a la semana. Si tu volumen es de 5 correos, el ahorro es pequeño y este no es un buen primer proyecto.

Este ejemplo es inventado, con fines didácticos. Tus cifras serán distintas.

## Paso 1: descríbela (completado)

| Campo | Respuesta de Dana |
| --- | --- |
| Objetivo (una frase) | Etiquetar cada correo entrante de la tienda y guardar un borrador de respuesta, para dedicar unos 40 minutos menos a la semana. |
| Disparador (qué la inicia, con qué frecuencia) | Llega un correo nuevo a la bandeja compartida; unos 25 a la semana. |
| Entrada (datos exactos que se reciben) | Asunto y texto del cuerpo. Sin archivos adjuntos. Sin datos de pago. |
| Paso de IA (qué debe hacer) | Elegir una etiqueta (pedido, queja, otro) y escribir un borrador breve en un tono amable. |
| Salida (adónde va el resultado) | Una etiqueta en el correo y un borrador guardado en la bandeja. No se envía nada. |
| Responsable (quién revisa) | Dana, cada mañana; además revisa 10 correos de muestra cada semana. |

**Por qué funciona:** cada celda es lo bastante concreta como para que un desconocido pudiera construirla. Si una celda es vaga, como «gestionar los correos de clientes», la construcción también será vaga. Para comprobarlo: entrega la tabla a un amigo y pídele que explique qué ocurre cuando llega un correo. Si se equivoca, reescribe la celda.

## Paso 2: ¿es una buena primera tarea? (puntuada)

| Prueba | Comprobación de Dana |
| --- | --- |
| La hago al menos una vez por semana. | Sí, a diario. |
| A mano me lleva solo unos minutos. | Sí, 2 minutos cada una. |
| Un error es fácil de detectar y barato de corregir. | Sí: una etiqueta equivocada se ve al instante y los borradores no se envían. |
| Puedo describir cómo es un buen resultado. | Sí: etiqueta correcta, educado y acertado sobre lo que pide el correo. |
| Es sobre todo texto: resumir, etiquetar, redactar o extraer. | Sí. |
| No gasta dinero, no borra datos ni escribe a los clientes automáticamente. | Sí: solo borradores. |

Seis síes, así que la aprueba. Un «no» es una señal, no una prohibición. Si no pasa la última prueba, rediséñala (por ejemplo, redactar en lugar de enviar) hasta que la pase.

## Paso 3: el prompt (completado)

Un buen prompt indica el rol y la tarea, enumera las reglas, incluido qué hacer cuando hay dudas, fija el formato de salida e incluye solo los datos necesarios.

```
You are an assistant for a small bakery's shared inbox.
Task: read one customer email and return a label and a draft reply.

Rules:
- Label must be exactly one of: order, complaint, other.
- Write the draft in a friendly, short tone, at most 90 words.
- Use only facts that are in the email. Do not invent order status,
  prices or delivery dates.
- If you are not sure of the label or what the customer wants,
  set label to "needs-attention" and leave the draft empty.

Output format (exactly these two lines):
LABEL: <label>
DRAFT: <text>

Email subject: {{subject}}
Email body: {{body}}
```

Fíjate en tres decisiones. La etiqueta «needs-attention» da al modelo una salida segura en lugar de adivinar. El formato fijo de dos líneas permite que un paso posterior lea el resultado de forma fiable. Y solo entran el asunto y el cuerpo: ni la libreta de direcciones de clientes ni la base de datos de pedidos.

## Paso 4: seguridad (completado)

- **Borradores, no envíos:** la herramienta de Dana guarda borradores en la bandeja. Una persona pulsa enviar.
- **Permisos mínimos:** la conexión puede leer la bandeja compartida y crear borradores. No puede enviar, borrar ni abrir otras carpetas.
- **Secretos en ajustes seguros:** la clave de API está en el almacén de credenciales de la herramienta, no en el prompt ni en las notas del flujo de trabajo.
- **Privacidad comprobada:** Dana leyó la documentación de datos y privacidad del proveedor de IA y de la herramienta de automatización, y eligió el ajuste de entrenamiento a propósito. Los nombres y las direcciones de los clientes son datos personales reales. Si manejas datos de otras personas, consulta [Uso seguro de la IA](@res:safety).
- **Límites de uso:** un tope de gasto mensual y un límite de ejecuciones por día evitan que un bucle genere una factura enorme.

## Paso 5: pruebas (completado)

| Entrada de prueba | Qué espera Dana |
| --- | --- |
| 10 correos de muestra del mes pasado (sin nombres) | Las etiquetas coinciden con las suyas en al menos 8 de 10 |
| Un cuerpo de correo vacío | Etiqueta «needs-attention», sin borrador |
| Un hilo reenviado de 3000 palabras | Sin fallos; una etiqueta o «needs-attention» |
| Un correo en otro idioma | Una etiqueta razonable o «needs-attention» |
| Un correo que pide un reembolso de 500 | Etiqueta «complaint» y un borrador que no promete nada |

Después activa las notificaciones de error, se asegura de que los elementos fallidos acaben en una etiqueta «needs attention» y empieza con un puñado de correos reales, no con todos. El listón de «8 de 10» es decisión suya para una tarea de borradores de bajo riesgo. Elige el tuyo antes de probar, para no mover la portería.

## Paso 6: revisión (completado)

Cada semana Dana lee 10 correos al azar con sus etiquetas y borradores. Si más de dos están mal, cambia el prompt o pone el flujo de trabajo en pausa. También conserva una nota breve por escrito del proceso manual: dónde están los correos, cómo los etiqueta y cuáles son sus respuestas habituales. Si la herramienta falla, no se queda bloqueada.

## Errores comunes

- **Empezar demasiado grande:** un primer proyecto que envía, paga o borra te enseñará por las malas. Empieza con borradores.
- **Entrada vaga:** «el mensaje del cliente» no es un campo. Nombra los datos exactos.
- **Sin salida para el modelo:** sin «si dudas, dilo», adivinará.
- **Probar solo con datos perfectos:** las entradas reales llegan vacías, largas, groseras y raras.

## Para ir más a fondo

Trata el flujo de trabajo como una cadena de pasos, de los cuales solo uno es de IA. Pon el trabajo determinista (enrutado, filtros, formato) en código normal y reserva el modelo para la tarea de lenguaje. La guía de Anthropic sobre cómo construir agentes dice lo mismo: prefiere flujos de trabajo simples y componibles frente a sistemas autónomos complejos hasta que hayas demostrado que necesitas más.

Dos hábitos dan resultado pronto. Valida la salida del modelo antes de usarla: si la etiqueta no es un valor permitido, envía el elemento a la lista «needs attention». Y registra cada ejecución (etiqueta, hora, resultado) para poder medir la tasa de errores. En n8n, los flujos de error pueden avisarte de las ejecuciones fallidas.

**Cuándo esto no encaja:** si el correo contiene datos regulados, si un borrador equivocado podría perjudicar a alguien o si el volumen es de menos de unos pocos elementos a la semana, es mejor un proceso manual o una respuesta de plantilla. No todo necesita IA.

## Preguntas frecuentes

### ¿Necesito programar para construir esto?

No. Herramientas visuales como n8n, Zapier o Make pueden ejecutar un disparador, un paso de IA y una acción de borrador. Nuestro tutorial de n8n para principiantes muestra uno.

### ¿Cuándo debo dejar que envíe automáticamente?

Solo después de semanas de borradores acertados, para tipos de mensaje de bajo riesgo, con un límite de frecuencia y una forma fácil de detenerlo. Muchos equipos nunca lo necesitan.

## Fuentes

Última verificación: 2026-12-02.

- [Building effective agents (Anthropic)](https://www.anthropic.com/research/building-effective-agents)
- [Prompt engineering overview (Anthropic documentation)](https://docs.anthropic.com/en/docs/build-with-claude/prompt-engineering/overview)
- [Increase output consistency (Anthropic documentation)](https://docs.anthropic.com/en/docs/test-and-evaluate/strengthen-guardrails/increase-consistency)
- [Error handling (n8n documentation)](https://docs.n8n.io/flow-logic/error-handling/)

## Relacionado

- Automatización con IA para principiantes
- Tutorial de n8n para principiantes
- [Automatiza el correo con IA y n8n](@guide:automate-email-with-n8n)
- [Lista de verificación de uso seguro de la IA](@res:safety)
- [Escribe mejores prompts](@guide:prompts)

## Lista de verificación imprimible {#print}

### Paso 1: descríbela

| Campo | Tu respuesta |
| --- | --- |
| Objetivo (una frase) | |
| Disparador (qué la inicia, con qué frecuencia) | |
| Entrada (datos exactos que se reciben) | |
| Paso de IA (qué debe hacer) | |
| Salida (adónde va el resultado) | |
| Responsable (quién revisa) | |

### Paso 2: ¿es una buena primera tarea?

- [ ] La hago al menos una vez por semana.
- [ ] A mano me lleva solo unos minutos.
- [ ] Un error es fácil de detectar y barato de corregir.
- [ ] Puedo describir cómo es un buen resultado.
- [ ] Es sobre todo texto: resumir, etiquetar, redactar o extraer.
- [ ] No gasta dinero, no borra datos ni escribe a los clientes automáticamente.

### Paso 3: escribe el prompt de IA

- [ ] El rol y la tarea están indicados.
- [ ] Las reglas están enumeradas, incluido «si dudas, dilo».
- [ ] El formato de salida está fijado (por ejemplo, campos con nombre).
- [ ] Solo se incluyen los datos necesarios.

### Paso 4: seguridad

- [ ] Los resultados se guardan como borradores o se envían para su aprobación.
- [ ] Cada conexión tiene los permisos mínimos.
- [ ] Las contraseñas y las claves se guardan en ajustes seguros.
- [ ] He revisado los ajustes de privacidad de todas las herramientas implicadas.
- [ ] Los límites de uso están configurados.

### Paso 5: pruebas

- [ ] La he ejecutado con datos de muestra, no con datos reales.
- [ ] He probado entradas normales, vacías, muy largas e inusuales.
- [ ] Las notificaciones de error están activadas.
- [ ] Los elementos fallidos van a una lista de «necesita atención».
- [ ] He empezado con un puñado de elementos reales.

### Paso 6: revisión

- [ ] Revisaré una muestra de los resultados cada semana.
- [ ] He dejado por escrito el proceso manual como respaldo.
