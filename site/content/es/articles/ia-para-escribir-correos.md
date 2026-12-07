---
id: ai-email-writer
title: IA para escribir correos difíciles con tu propia voz
description: Usa la IA para redactar un correo delicado a un cliente, ajustar el tono y que siga sonando a ti, sin filtrar datos privados ni enviar errores.
date: 2026-12-28
publish_at: 2026-12-28T11:00
order: 112
category: prompting
tags: IA para correos|prompts para correos|redacción profesional
tagkeys: email-writer|email-prompts|professional-writing
flow: Define el objetivo>Da contexto>Redacta>Ajusta el tono>Revisa y envía
glance: Mejor uso=Borradores y ajuste de tono|No compartas=Datos privados de clientes|Paso final=Tú lees y envías
anchors: IA para escribir correos|escribir emails con IA|asistente de correo con IA|prompts para correos|IA para redactar correos
sources: Anthropic: buenas prácticas de prompting|https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices;;Ayuda de OpenAI: preguntas sobre controles de datos|https://help.openai.com/en/articles/7730893-data-controls-faq;;Ayuda de Google Workspace: Ayúdame a escribir (Help me write) en Gmail|https://support.google.com/mail/answer/13955415;;Soporte de Microsoft: Copilot en Outlook|https://support.microsoft.com/en-us/copilot-outlook
related: prompts, safety, prompt-engineering-guide, ai-resume-builder
level: Principiante
verified: 2026-12-02
value: Una pareja reutilizable de nota de estilo y prompt de auditoría previa al envío para correos redactados con IA, una tabla según lo que esté en juego para decidir cuándo usarla y las trampas de filtración en hilos que la mayoría de guías ignora.
format: teardown
opening: quote-from-docs
approved: 2026-12-05 owner standing rule 2026-12-04: web articles publish when QA passes; translation reviewed by a separate AI agent (owner decision 2026-12-05 relayed by coordinating session: no native review)
---

La guía de prompting de Anthropic resume el oficio en un hábito que ya tienes: informa al modelo como informarías a un compañero nuevo y capaz que no ha visto tu proyecto, con instrucciones claras y el contexto que le falta ([Anthropic: buenas prácticas de prompting](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices), parafraseado). La mayoría de las decepciones al usar la **IA para escribir correos** se deben a que falta ese encargo, no a un modelo flojo.

La forma más rápida de verlo es desmontar una petición realista. Abajo hay un primer intento típico, marcado como ejemplo, y lo diseccionamos línea a línea: qué pide, qué se ve obligado a adivinar el modelo y la reescritura que cubre cada hueco.

## La muestra: un correo de retraso, primer intento

Ejemplo ilustrativo (inventado para este análisis; la situación es típica, no un caso real). Una diseñadora freelance tiene que decirle a un cliente de muchos años que la entrega llegará dos semanas tarde. El primer prompt:

```text
Escribe un correo a mi cliente diciendo que el proyecto se retrasa. Que sea profesional.
```

El modelo solo puede rellenar los huecos con las opciones más corrientes. Espera un borrador con «Espero que este correo te encuentre bien», unas vagas «circunstancias imprevistas», una disculpa que suena mayor que el problema y, a menudo, una fecha nueva inventada o una oferta que nunca hiciste. Aquí el modelo no tiene nada de malo. El prompt dejó cuatro decisiones abiertas y el modelo las tomó por ti.

## Disección línea a línea

| Fragmento del prompt | Qué tiene que adivinar el modelo | Fallo que verás |
| --- | --- | --- |
| «Escribe un correo» | Extensión, estructura, asunto | Cinco párrafos donde bastaban tres frases |
| «a mi cliente» | Relación, jerarquía, nombre o apellido | Un saludo rígido a alguien que conoces bien |
| «el proyecto se retrasa» | Por qué, cuánto, qué pasa después | Motivo inventado, fecha inventada |
| «Que sea profesional» | Cálido o frío, apologético o firme | Relleno corporativo genérico |
| (falta) | Reglas sobre lo que no debe añadir | Promesas, descuentos, admisiones de culpa |

Cada fila corresponde a una de las cinco partes de un buen encargo: quién escribe y quién lee, el objetivo, los hechos y solo los hechos, el tono y la extensión, y las reglas. Ese es todo el sistema. El resto de la página es una reescritura anotada.

## La reescritura, anotada

```text
Escribe un correo de mi parte, diseñadora freelance, a un cliente      <- quién escribe, quién lee
con el que trabajo desde hace dos años.                                <- relación
Objetivo: avisarle de que la entrega llegará dos semanas más tarde     <- un solo objetivo
y proponer una llamada el jueves.
Hechos: sus comentarios llegaron una semana tarde. Nueva entrega: el 28.<- solo hechos
Tono: cercano, directo, sin arrastrarse. Menos de 150 palabras.        <- tono y extensión
Usa solo los hechos anteriores. No añadas promesas, descuentos ni motivos. <- la regla que te salva
Si necesitas información, pregúntame. Dame dos opciones de asunto.
```

(Quita los comentarios con flechas antes de enviar el prompt; son anotaciones para esta página.)

Antes y después, como un diff de lo que cambió en el comportamiento de la salida:

```diff
- Escribe un correo a mi cliente diciendo que el proyecto se retrasa. Que sea profesional.
+ Escribe un correo de mi parte, diseñadora freelance, a un cliente de dos años.
+ Objetivo: entrega dos semanas más tarde; proponer llamada el jueves.
+ Hechos: los comentarios llegaron una semana tarde; nueva fecha, el 28.
+ Tono: cercano, directo, menos de 150 palabras. Solo estos hechos; pregunta si dudas.
```

Las dos últimas líneas aportan casi todo el valor. «Usa solo los hechos anteriores» frena la invención, y «pregúntame» convierte una suposición silenciosa en una pregunta que puedes responder. Para una guía general de este oficio, mira nuestra [guía para escribir mejores prompts](@guide:prompts) y la guía de ingeniería de prompts.

## Análisis del problema de la voz

Incluso el encargo reescrito puede dar un borrador que suena a un desconocido. Mira tres síntomas típicos en un borrador y la solución de una línea para cada uno:

| En el borrador | Por qué está ahí | Qué añadir al prompt |
| --- | --- | --- |
| «Espero que te encuentres bien» | La apertura más común en el texto de entrenamiento | «No uses nunca: espero que te encuentres bien, volvemos sobre el tema, signos de exclamación» |
| Frases largas y uniformes | No hay muestra de voz | Pega dos correos cortos tuyos: «Imita la longitud de las frases y la calidez» |
| Disculpa pesada | Los modelos tienden a complacer | «Factual, sin admitir culpa» (y si importa, que una persona cualificada revise la redacción legal) |

Después edita a mano dos o tres palabras para que el correo lleve tus huellas. Si el borrador sigue desviándose tras muchas ediciones, empieza de nuevo desde tus propios puntos en lugar de parchear.

## El tono es un parámetro, no una apuesta

Una vez fijados los hechos, puedes pedir varios tonos en segundos y elegir. Una tabla útil para empezar:

| Situación | Tono a pedir | Cuidado con |
| --- | --- | --- |
| Malas noticias | «Honesto, sereno, centrado en soluciones» | Esconder la noticia o disculparse de más |
| Pago atrasado | «Cortés pero firme, siguiente paso claro» | Sonar amenazante |
| Rechazar | «Amable, breve, sin falsas esperanzas» | Un «quizá» ambiguo |
| Escribir a un superior | «Respetuoso, conciso, la petición primero» | Demasiados antecedentes |
| Reclamar respuesta | «Ligero, sin culpabilizar, fácil de contestar» | Frases pasivo-agresivas |

Para cualquier cosa con consecuencias legales, financieras o de recursos humanos, usa la IA solo para la redacción y haz que una persona cualificada revise el contenido.

## Para ir más a fondo: el prompt de auditoría, la regla del riesgo y las filtraciones

Un segundo prompt aparte atrapa lo que inventó el prompt de redacción. Ejecútalo en un chat nuevo, pegando solo el borrador y tu lista de hechos:

```text
HECHOS: [tus hechos]
BORRADOR: [el correo]
Enumera cada fecha, cantidad, nombre, compromiso y petición del borrador. Marca cada uno como EN HECHOS o NO EN HECHOS.
Después enumera todo lo que un lector podría tomar como una promesa. No reescribas.
```

Guarda también una nota de estilo reutilizable y pégala al empezar cada chat: tu función, tu estilo, las frases que nunca usas, tu despedida y las reglas «usa solo los hechos que te doy; si falta un hecho, pregúntame». Cuánto de todo esto aplicar depende del riesgo:

| Lo que está en juego | Ejemplo | Enfoque |
| --- | --- | --- |
| Bajo | Cambiar la hora de una reunión | Redactar, ojear, enviar |
| Medio | Aviso de retraso | Tus puntos, redacción de la IA, prompt de auditoría, envías tú |
| Alto | Disputa contractual, RR. HH., aviso legal o regulado | Escríbelo tú; la IA puede revisar solo el tono; pide revisión |
| Emocional | Pésame, disculpa a un amigo | Tus propias palabras |

**Privacidad.** El correo contiene información de otras personas. Sustituye contraseñas, datos bancarios o de tarjeta, números de identidad, información de salud y condiciones confidenciales por marcadores como [CLIENTE] e [IMPORTE], y pega solo el último mensaje de un hilo, no la cadena entera, porque el texto citado antiguo y los datos de otras personas viajan con él. Revisa los ajustes de datos de tu herramienta; OpenAI documenta sus opciones en las [preguntas sobre controles de datos](https://help.openai.com/en/articles/7730893-data-controls-faq). Sigue la política de IA de tu empresa y mira nuestra guía para [usar la IA con seguridad](@guide:safety).

**Ayudas integradas.** Gmail tiene [Ayúdame a escribir (Help me write)](https://support.google.com/mail/answer/13955415) y Outlook tiene [Copilot](https://support.microsoft.com/en-us/copilot-outlook). La página de ayuda de Google dice que Ayúdame a escribir requiere un plan Google Workspace o Google AI que cumpla los requisitos y que las cuentas personales se limitan a ciertas regiones (consultado el 2026-12-02), así que lee la página de tu proveedor para ver qué te corresponde.

**Otras trampas.** Los errores de «responder a todos» y de destinatario equivocado no se arreglan con mejor redacción, así que revisa Para y CC al final. En un segundo idioma, pide una retrotraducción a tu idioma para comprobar el sentido. Los hechos que el modelo no puede saber, como tu contrato o el estado del proyecto, son donde inventa; consulta las [alucinaciones de la IA](@guide:hallucination).

**Cuándo esto no se aplica:** Las respuestas rutinarias muy cortas («Gracias, recibido») no necesitan ningún sistema. Los equipos con normas de comunicación estrictas, como finanzas reguladas o sanidad, deben usar solo plantillas y herramientas aprobadas.

## Llévate la plantilla

Nuestra [plantilla de prompt](@res:prompts), gratuita, incluye estructuras listas que puedes adaptar para correos, resúmenes y respuestas. Si estás armando un kit para buscar empleo, combínala con nuestra guía para [crear un currículum con IA](@guide:ai-resume-builder) y revisa las [mejores herramientas de IA gratis](@guide:best-free-ai-tools) para elegir asistente.

## Ideas clave

- Un correo de IA flojo suele ser un encargo flojo: cada frase vaga obliga al modelo a adivinar.
- Usa cinco partes: quién, objetivo, hechos, tono y extensión, y reglas como «usa solo estos hechos».
- Corrige la voz genérica con una muestra de tu escritura y una lista de frases prohibidas.
- Pasa un prompt de auditoría aparte al borrador, luego léelo, revisa Para y CC y envíalo tú.
- Ajusta el esfuerzo a lo que está en juego y no pegues nunca datos privados que no compartirías.

## Preguntas frecuentes

### ¿Puedo usar la IA para escribir correos en el trabajo?

A menudo sí, pero revisa primero la política de IA de tu empresa, sobre todo si el correo incluye datos de clientes o de la compañía. Usa herramientas aprobadas y deja los detalles confidenciales fuera del prompt.

### ¿Cómo hago que los correos con IA suenen menos robóticos?

Pega una muestra corta de tu escritura real, especifica el tono y la relación y prohíbe las frases que no te gusten. Luego edita unas palabras a mano. También funciona pedir dos o tres variantes y combinar lo mejor.

### ¿Es seguro pegar el correo de un cliente en ChatGPT?

Depende de los datos y de los ajustes de tu herramienta. Quita nombres, números e información confidencial, o sustitúyelos por marcadores, y revisa los controles de datos del proveedor. Para material regulado o confidencial, usa solo herramientas que tu organización haya aprobado.

### ¿Cuál es la mejor IA para escribir correos?

No hay una única mejor. Asistentes generales como ChatGPT, Claude y Gemini redactan bien correos, y las aplicaciones de correo ofrecen ayudas integradas. Las funciones, límites y precios cambian a menudo, así que prueba un correo real en uno o dos y compara el tono y la exactitud.

### ¿Debo decir que un correo se escribió con IA?

No hay una regla universal. Muchas personas usan la IA como editora y consideran suyo el correo, siempre que el contenido sea exacto y asuman la responsabilidad. Sigue las normas de tu trabajo o centro de estudios y sé transparente si te lo preguntan.
