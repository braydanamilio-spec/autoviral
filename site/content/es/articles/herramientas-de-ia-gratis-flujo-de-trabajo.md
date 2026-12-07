---
id: free-workflow
title: Herramientas de IA gratis: flujo para investigar y crear
description: Un flujo práctico y sin coste con herramientas de IA gratis para investigar, redactar, editar y crear imágenes, con consejos sobre los límites.
date: 2026-11-25
order: 8
resource: free-workflow
related: prompts, tokens, rag
value: Una plantilla de registro de límites y una regla para decidir cuándo pagar o rotar de herramienta, respaldadas por las páginas oficiales de límites y controles de datos de cada proveedor.
verified: 2026-12-06
format: checklist
opening: command-or-code
---

```
Herramienta | Etapa | Tipo de límite | Reinicio | ¿Entrena con mis datos? | ¿Uso comercial? | URL de la fuente | Fecha de revisión
```

Esa sola línea es el hábito más útil de esta guía: un **registro de límites**, con una fila por herramienta gratuita. Los planes gratuitos cambian a menudo, así que la habilidad duradera es comprobarlos rápido, no memorizar cifras. Abajo tienes todo el flujo como una lista que puedes ir marcando en cada proyecto: planificar, investigar, redactar, editar, imágenes y publicar. A propósito no citamos límites exactos: abre la página de cada proveedor y apunta lo que dice hoy.

## Preparación: antes de empezar cualquier proyecto

- [ ] Crea el registro de límites (arriba) en un archivo de texto plano que controles tú, para poder mover las notas entre herramientas.
- [ ] Para cada herramienta que vayas a usar, rellena su fila con la página oficial, no con un blog.
- [ ] Vuelve a revisar cualquier fila con más de un mes antes de depender de ella.
- [ ] Desactiva el entrenamiento o el historial donde la herramienta lo permita (mira el grupo de privacidad más abajo).
- [ ] Decide qué herramienta sirve para cada etapa, para reservar el modelo más potente para el paso difícil.

## Etapas 1 y 2: planificar e investigar

- [ ] Escribe cuatro líneas con tus palabras: el objetivo, el público, el formato y las restricciones (extensión, plazo, tono).
- [ ] Pégalas en un asistente general y pide un esquema y las preguntas que necesita que le respondas. Aplica los hábitos de nuestra [guía de prompts](@guide:prompts): objetivo claro, contexto, formato.
- [ ] Carga fuentes fiables en una herramienta de investigación basada en documentos, como NotebookLM de Google. Es la idea del [RAG](@guide:rag) empaquetada como producto.
- [ ] Pide resúmenes, comparaciones y citas **con su ubicación**, y luego abre esas ubicaciones.
- [ ] Prefiere fuentes primarias: documentación oficial, artículos científicos, comunicados de empresas.
- [ ] Trata cualquier estadística sin fuente como no verificada y no la publiques. El [Marco de Gestión de Riesgos de IA del NIST](https://www.nist.gov/itl/ai-risk-management-framework) es una buena referencia primaria para pensar en los riesgos de la IA.
- [ ] Anota la fecha en que comprobaste cada dato que cambia rápido.

## Etapas 3 y 4: redactar y editar

- [ ] Dale al asistente el esquema, tus notas y el público; pide una sección cada vez. Las peticiones cortas y concretas gastan menos [tokens](@guide:tokens).
- [ ] Pega una muestra breve de tu propia escritura y pide que imite el tono.
- [ ] Si llegas a un límite, cambia de herramienta para la sección siguiente o espera al reinicio.
- [ ] Cambia de rol para editar: usa al asistente como editor, no como autor. Pídele que liste las afirmaciones que necesitan fuente, que localice frases de más de 25 palabras, que señale la jerga y que revise nombres, fechas y cifras.
- [ ] Lee el texto en voz alta tú mismo y corrige lo que suene mal.
- [ ] Pasa un corrector ortográfico y gramatical normal.

## Etapas 5 y 6: imágenes y publicación

- [ ] Revisa la licencia y las condiciones de uso comercial de las imágenes generadas o de plantilla.
- [ ] Añade texto alternativo a las imágenes importantes.
- [ ] No generes imágenes engañosas de personas reales.
- [ ] Indica que el contenido es generado por IA cuando la plataforma lo exija o el lector razonablemente quiera saberlo.
- [ ] Verifica hechos y cifras con las fuentes y asegúrate de que no se cuela información privada o confidencial.
- [ ] Haz clic en cada enlace y confirma que están las divulgaciones (ayuda de IA, enlaces de afiliados).
- [ ] Que lo lea una persona, preferiblemente alguien que no sea solo el autor.
- [ ] Tras publicar, anota lo que los lectores preguntaron o malentendieron y llévalo a tu próximo plan.

## Cómo hacer que duren los límites gratuitos

- [ ] Usa la herramienta más pequeña que resuelva la tarea.
- [ ] Abre chats nuevos para tareas nuevas, para que no se acumule contexto viejo (mira la guía de la [ventana de contexto](@guide:context)).
- [ ] Agrupa las preguntas en un solo mensaje bien estructurado.
- [ ] Limita la salida: «cinco viñetas» o «menos de 150 palabras».
- [ ] Guarda una biblioteca de prompts con plantillas que ya funcionan.
- [ ] Planifica las tareas pesadas en torno a los reinicios de cuota.

## Grupo de privacidad

- [ ] Lee los ajustes de privacidad de cada herramienta gratuita. Los servicios gratuitos pueden tratar los datos de otra forma que los planes de pago o de empresa.
- [ ] No pegues nunca contraseñas, listas de clientes, resultados financieros sin publicar ni otro material confidencial en una herramienta que no hayas evaluado.
- [ ] Usa la [lista de verificación de privacidad](@guide:ai-privacy-checklist) para el recorrido completo por los ajustes.

## Para ir más a fondo: lo que dicen las fuentes primarias y cuándo pagar

**Revisado el 2026-12-06.** Las páginas de ayuda de Google ya titulan NotebookLM como «Gemini Notebook». Su [página de límites de uso](https://support.google.com/notebooklm/answer/17670842) no da una cifra fija para el plan gratuito «estándar», dice que la cuota se renueva cada 5 horas hasta un límite semanal y advierte de que los límites pueden cambiar. Su [página de planes](https://support.google.com/notebooklm/answer/16213268) indica 100 cuadernos por usuario y 50 fuentes por cuaderno sin plan de pago. La [página de controles de datos](https://help.openai.com/en/articles/7730893-data-controls-faq) de OpenAI dice que el ajuste «Improve the model for everyone» viene activado por defecto en cuentas personales y se puede desactivar conservando el historial, y describe el uso compartido de datos como activado por defecto en los espacios de trabajo personales de ChatGPT Free, Plus y Pro. Para una comparación producto por producto, mira las [mejores herramientas de IA gratis](@guide:best-free-ai-tools).

**Regla de decisión: cuándo pagar.** Paga solo si se cumplen las tres condiciones: el mismo límite te bloquea al menos una vez por semana, la tarea te da o te ahorra dinero y ninguna alternativa gratuita cubre esa etapa. Si no, rota herramientas por etapa. La contrapartida: rotar cuesta tiempo de copiar y pegar, y tus notas deben vivir en un archivo plano que controles.

**Trampas habituales**

- Fiarse del límite que cita un blog; las cifras caducan en semanas.
- Los botones de valoración pueden cambiar qué se considera apto para entrenamiento en algunos servicios. Lee la página de ajustes, no solo el nombre del interruptor.
- Mezclar material de clientes en una cuenta gratuita de consumo.
- Publicar una cifra que produjo el asistente sin abrir su fuente.

**Cuándo esto no se aplica:** Si trabajas con una cuenta de tu empresa o de tu centro educativo, las condiciones y los controles de datos de la organización sustituyen a las reglas de consumo de arriba; consulta a tu administrador. Los equipos que necesitan registros de auditoría o límites garantizados deberían mirar los planes de empresa.

Descarga la lista de verificación gratuita del flujo de trabajo que aparece más abajo (@res:free-workflow) y reutilízala en cada proyecto.

## Ideas clave

- Encadena herramientas por etapas: planificar, investigar, redactar, editar, imágenes y publicar.
- Mantén un registro de límites rellenado con páginas oficiales y revísalo cada mes.
- Trata la IA como ayuda para redactar y editar, no como fuente de verdad.
- Paga por un cuello de botella demostrado, no por todas las herramientas.
- Protege la privacidad e indica la ayuda de la IA cuando corresponda.

## Fuentes

**Última verificación: 2026-12-06.**

- [Gemini Notebook (NotebookLM) usage limits](https://support.google.com/notebooklm/answer/17670842)
- [Gemini Notebook (NotebookLM) plans](https://support.google.com/notebooklm/answer/16213268)
- [OpenAI, Data controls in ChatGPT](https://help.openai.com/en/articles/7730893-data-controls-faq)
- [NIST AI Risk Management Framework](https://www.nist.gov/itl/ai-risk-management-framework)

## Preguntas frecuentes

### ¿Cuál es la mejor herramienta de IA gratuita?

No hay una única mejor herramienta. Cada asistente es más fuerte en tareas distintas y sus planes y modelos gratuitos cambian a menudo. Prueba dos o tres con tus propias tareas y quédate con las que te convengan.

### ¿Puedo usar contenido generado por IA con fines comerciales?

A menudo sí, pero depende de las condiciones de cada herramienta, de la ley local y de la plataforma donde publiques. Lee la licencia e indica el uso de IA cuando se exija.

### ¿Cómo evito los datos erróneos?

Pide fuentes, ábrelas, contrasta con documentos primarios y no publiques nunca estadísticas sin verificar. Los modelos pueden sonar seguros cuando se equivocan.

### ¿Los planes gratuitos protegen mis datos?

No necesariamente. Las condiciones varían. Revisa los ajustes de privacidad y evita pegar material confidencial.

### ¿Qué hago si se me acaba el uso gratuito a mitad de un proyecto?

Guarda tus notas en un archivo plano, cambia a otra herramienta para el paso siguiente o espera al reinicio. Planificar por etapas lo hace fácil.
