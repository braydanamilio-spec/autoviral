---
id: ai-resume-builder
title: Crear currículum con IA: 7 errores que lo vuelven falso
description: Crear un currículum con IA sin mentir: reescríbelo para que reclutadores y software de selección lo entiendan, sin habilidades ni datos inventados.
date: 2026-12-17
publish_at: 2026-12-17T11:00
order: 107
category: workflows
tags: currículum con IA|búsqueda de empleo|redacción de CV
tagkeys: resume-builder|job-search|cv-writing
flow: Reunir los datos>Pegar la oferta>Reescribir>Verificar los hechos>Dar formato y exportar
glance: Tiempo=aproximadamente una tarde|Coste=los planes gratuitos bastan|Riesgo=habilidades y fechas inventadas
anchors: crear currículum con IA|redactor de CV con IA|reescribir tu CV con IA|herramientas de IA para currículum|currículum compatible con ATS
sources: Responsible AI in Recruitment (Gobierno del Reino Unido)|https://www.gov.uk/government/publications/responsible-ai-in-recruitment-guide/responsible-ai-in-recruitment;;ICO: decisiones automatizadas y elaboración de perfiles en selección|https://ico.org.uk/for-organisations/uk-gdpr-guidance-and-resources/employment/recruitment-and-selection/automated-decision-making-and-profiling-for-recruitment-and-selection;;Santa Clara University Career Center: errores de formato frecuentes ante un ATS|https://www.scu.edu/careercenter/toolkit/job-scan-common-ats-resume-formatting-mistakes/;;Documentación de prompting de Anthropic|https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices
related: prompts, hallucination, ai-interview-practice, prompt-engineering-guide, best-free-ai-tools
level: Principiante
verified: 2026-12-02
value: Un flujo de auditoría de afirmaciones para CV editados con IA (registro de pruebas, marcadores [NUMBER?], prompt de segunda pasada contra afirmaciones sin respaldo) y una tabla para decidir entre adaptar o mantener un CV maestro.
format: mistakes
opening: command-or-code
approved: 2026-12-05 owner standing rule 2026-12-04: web articles publish when QA passes; translation reviewed by a separate AI agent (owner decision 2026-12-05 relayed by coordinating session: no native review)
---

```text
Reescribe mi CV. Hazlo increíble.
```

Ese prompt de una línea es el primer error más común y explica casi todos los demás. Un modelo sin hechos y sin reglas describirá al candidato que mejor suene, y ese candidato puede haber "liderado un equipo de doce" y "dominado Kubernetes" cuando tú no hiciste ninguna de las dos cosas. Las herramientas para **crear un currículum con IA** no son máquinas de la verdad. Son editores que predicen texto fluido a partir de lo que les entregas.

Esta página está organizada como una lista de errores que se cometen, cada uno con qué pasa, por qué pasa y cómo arreglarlo. Corrígelos en orden y acabarás con un CV que pueden leer tanto un reclutador como una herramienta de filtrado, y que puedes defender línea por línea en una entrevista. El mismo consejo vale tanto si lo llamas currículum como CV, y tanto si usas un chatbot gratuito como un creador especializado.

## Dónde ayuda la IA al crear un currículum y dónde perjudica

La mayoría de las herramientas, desde chatbots generales como ChatGPT, Claude y Gemini hasta sitios especializados con plantillas y botón de descarga, hacen el mismo trabajo por dentro. Continúan texto. Eso las hace buenas para acortar frases largas, convertir una lista de tareas en frases de logros, ajustar tu redacción a una oferta y detectar incoherencias. Las hace arriesgadas porque pueden inventar cifras, cargos y herramientas, disimular huecos laborales con fechas falsas y reutilizar las frases genéricas que también usan todos los demás candidatos.

Nuestra guía sobre [alucinaciones de la IA](@guide:hallucination) explica por qué un modelo afirma cosas falsas con seguridad. En un CV, una alucinación no es un desliz gracioso. Puede costarte una oferta, o tu puesto más adelante si se descubre.

## Errores en la entrada

### Error 1: no darle a la IA nada con lo que trabajar

**Qué pasa:** pegas un CV antiguo y escaso y pides mejoras, así que el modelo completa los huecos con relleno verosímil.
**Por qué:** un modelo de lenguaje tiene que producir algo, y sin hechos el texto más probable es el genérico.
**Solución:** antes de abrir ninguna herramienta, escribe un documento sencillo llamado "hechos de origen". Recoge, para cada empleo, la empresa, tu cargo, el mes de inicio y de fin y de qué eras responsable. Añade los resultados que puedas respaldar, las herramientas divididas en "a diario", "a veces" y "solo un poco", y la formación con fechas. Marca con un signo de interrogación todo lo que no tengas claro. Si no sabes una cifra, déjala fuera o ve a buscarla en un informe o panel antiguo. Una frase creíble sin número vale más que un invento con apariencia de precisión.

### Error 2: saltarte la oferta de empleo

**Qué pasa:** la reescritura suena pulida pero no usa nada del lenguaje de la empresa, así que un reclutador cansado o una búsqueda por palabras clave no encuentra nada que coincida.
**Por qué:** si la oferta dice "gestión de stakeholders" y tu CV dice "tratar con personas", puede que describas la misma habilidad con otras palabras.
**Solución:** pega la oferta en un chat nuevo y pide solo una lista, sin reescribir nada todavía:

```text
Esta es una oferta de empleo. Enumera (1) los requisitos imprescindibles,
(2) los deseables, (3) las palabras clave y frases exactas que usa.
Todavía no reescribas nada.
```

Después decides tú qué puntos son ciertos en tu caso. Usar las palabras de la empresa para cosas que de verdad hiciste es traducir. Usarlas para cosas que no hiciste es inventar.

### Error 3: reescribir todo el CV de una vez

**Qué pasa:** detalles de un empleo se cuelan en otro y no puedes saber de dónde salió cada línea.
**Por qué:** un prompt largo con muchos puestos le da al modelo más margen para mezclar y suavizar.
**Solución:** reescribe un puesto cada vez. Dale al modelo los hechos de origen de ese empleo, la lista de palabras clave y reglas estrictas: "Eres un editor. No añades hechos. Usa solo la información que te he dado. Si falta una cifra, escribe [NUMBER?] en lugar de adivinar. Empieza cada viñeta con un verbo fuerte, máximo 20 palabras. Da de 4 a 6 viñetas y enumera todo aquello de lo que no estés seguro". Nuestra [guía para escribir prompts](@guide:prompts) explica por qué las reglas ganan a las peticiones vagas, y la guía de ingeniería de prompts profundiza más. El marcador es la parte más útil: cada [NUMBER?] señala un punto donde el modelo quería inventar algo, así que puedes aportar una cifra real o quitar la afirmación.

## Errores en la salida

### Error 4: fiarte del borrador sin verificar los hechos

**Qué pasa:** se cuelan mejoras silenciosas. Es el paso que la gente se salta, y es el que te protege.
**Por qué:** los verbos van subiendo de nivel porque los verbos más fuertes suenan mejor.
**Solución:** pon el borrador junto a tus hechos de origen y marca cada viñeta en verde, amarillo o rojo. Verde coincide exactamente con tus hechos, así que consérvala. Amarillo es más fuerte o más vaga que la verdad, así que suaviza el verbo o añade el detalle real. Rojo no está en tus hechos, así que bórrala. Revisa también fechas, cargos, tamaños de equipo y nombres de herramientas. Nuestra [lista de verificación de hechos](@res:hallucination) es una forma imprimible de hacerlo. Un amarillo típico es así:

```diff
- Lideré un equipo de doce para completar la migración
+ Ayudé al equipo de doce a completar la migración (mi parte: revisión de datos)
- Dominé Kubernetes
+ Usé Kubernetes para despliegues, unas pocas veces al mes
```

Las mentiras silenciosas habituales son que "ayudé con" pase a "lideré", "usé" a "dominé" y "asistí a" a "gestioné".

### Error 5: ignorar cómo lee el archivo el software

**Qué pasa:** un diseño precioso pierde contenido cuando un sistema de seguimiento de candidatos, o ATS, lo procesa.
**Por qué:** los sistemas difieren de una empresa a otra y nadie desde fuera puede prometer cómo te puntuará cualquiera de ellos, así que toma los consejos como una forma de evitar fallos, no como una fórmula mágica.
**Solución:** empieza por las orientaciones de centros de carreras profesionales. El [centro de carreras de Santa Clara University](https://www.scu.edu/careercenter/toolkit/job-scan-common-ats-resume-formatting-mistakes/) advierte de que los encabezados, pies de página y tablas pueden no procesarse correctamente y pide formatos de fecha coherentes. Otras sugerencias habituales, que esa página no necesariamente cubre, son un diseño sencillo de una sola columna con títulos claros, nada crítico dentro de cuadros de texto o imágenes y un archivo basado en texto generado con un procesador de textos. Una autoprueba rápida es guardar el CV como texto plano y leerlo. Si el orden queda revuelto o desaparece contenido, un analizador también puede tener problemas. Ignora los consejos de esconder texto blanco lleno de palabras clave; no son fiables y hacen que un lector humano desconfíe de ti.

### Error 6: perder tu propia voz

**Qué pasa:** el resumen parece un folleto, con frases como "profesional orientado a resultados" que los responsables de contratación ven en muchos CV.
**Por qué:** el modelo tira de la formulación más común.
**Solución:** lee el resumen en voz alta. Si suena a anuncio, reescríbelo con sencillez: qué haces y para quién. Pide tres opciones y combina las partes que más te gusten, o pega dos párrafos que hayas escrito con naturalidad y pide al modelo que iguale ese tono. Tú sigues siendo el autor; la herramienta es el editor.

### Error 7: subirlo todo sin pensar en la privacidad ni en la equidad

**Qué pasa:** tu dirección, teléfono e historial laboral van a un sitio cuya política de datos nunca leíste.
**Por qué:** los creadores especializados son fáciles de empezar y la página de privacidad es fácil de saltar.
**Solución:** lee la política, quita los datos que no necesites en la fase de borrador y consulta nuestra guía para [usar la IA con seguridad](@guide:safety). En cuanto a equidad, las empresas usan cada vez más herramientas automatizadas para ordenar candidaturas. La Oficina del Comisionado de Información del Reino Unido (ICO) publica [orientaciones sobre decisiones automatizadas en la selección de personal](https://ico.org.uk/for-organisations/uk-gdpr-guidance-and-resources/employment/recruitment-and-selection/automated-decision-making-and-profiling-for-recruitment-and-selection) (la página indica que está en revisión tras un cambio legal de 2025, así que comprueba su estado), y el Gobierno británico ha publicado [Responsible AI in Recruitment](https://www.gov.uk/government/publications/responsible-ai-in-recruitment-guide/responsible-ai-in-recruitment), que trata los riesgos de sesgo. Las normas varían según el país, así que consulta las de donde vives si crees que una decisión automatizada afectó a tu candidatura.

## Para ir más a fondo: un rastro de auditoría para cada afirmación

La revisión en verde, amarillo y rojo basta para una tarde. Si te presentas a muchos empleos, necesitas algo más sólido, porque cada versión adaptada es otra ocasión para que se cuele una pequeña mentira.

**Lleva un registro de pruebas.** Un archivo, una fila por afirmación: el texto de la viñeta, la fuente real (un informe antiguo, una evaluación de desempeño, un repositorio, un compañero que pueda confirmarlo) y una nota de confianza. Una viñeta sin fila de fuente no sale de casa. Cuando un reclutador pregunte "¿cómo mediste eso?", el registro es tu respuesta.

**Haz una segunda pasada con un prompt de auditoría.** Tras la reescritura, abre un chat nuevo y pega solo los hechos y las viñetas finales:

```text
Eres un verificador de hechos estricto, no un editor.
HECHOS: <pega los hechos de origen>
VIÑETAS DEL BORRADOR: <pega las viñetas finales>
Para cada viñeta, responde SUPPORTED, STRETCHED o UNSUPPORTED, y cita el hecho en que se apoya.
No reescribas nada. Si ningún hecho la respalda, di UNSUPPORTED.
```

Trátalo como una prueba rápida, no como una demostración. Un modelo que revisa a otro modelo puede pasar por alto mejoras sutiles, así que tu propia lectura sigue siendo el filtro final.

**¿CV maestro o CV adaptado?**

| Situación | Mejor opción | Por qué |
| --- | --- | --- |
| Te presentas a un solo tipo de puesto | Un CV maestro, con retoques ligeros | Menos versiones, menos errores que vigilar |
| Puestos que valoran habilidades distintas | Resumen y habilidades adaptados, mismos hechos | Cambia la redacción, no los hechos |
| Cientos de candidaturas | CV maestro más una breve carta adaptada | Las reescrituras completas no escalan e invitan a errores |

Otros modos de fallo: el relleno de palabras clave que hace ilegibles las viñetas, las fechas "suavizadas" para ocultar un hueco, las listas de herramientas que mezclan el uso diario con un único tutorial y todas las viñetas empezando con el mismo verbo porque el prompt lo decía. Además, una afirmación inflada es fácil de poner a prueba en una entrevista o en un filtro técnico.

**Cuándo este consejo NO se aplica.** Los CV académicos, las candidaturas médicas, jurídicas y de la administración pública, y cualquier país o sector con formatos fijos y credenciales verificadas siguen sus propias reglas, y algunos exigen formularios concretos. Las recomendaciones y las redes personales también cambian el panorama, porque primero lee tu CV una persona. En esos casos usa la IA solo para corregir y sigue la plantilla oficial.

## Pruébalo con un prompt reutilizable

No tienes que inventar estos prompts desde cero. Llévate nuestra hoja gratuita de plantillas de prompts, que incluye un prompt de estilo editor con la regla "no añadas hechos" que puedes adaptar. Descarga la [hoja de plantillas de prompts](@res:prompts), pega tus hechos de origen y trabaja un puesto cada vez. Si estás comparando herramientas donde ejecutarlo, nuestra lista de las [mejores herramientas de IA gratis](@guide:best-free-ai-tools) es un buen punto de partida, y si más adelante quieres automatizar tareas repetitivas de la búsqueda de empleo, el tutorial de n8n para principiantes muestra cómo se construye un flujo sencillo.

## Ideas clave

- La IA funciona mejor para crear un currículum cuando edita hechos que tú aportas, no cuando escribe otros nuevos.
- Empieza con un documento de "hechos de origen" y prohíbe al modelo usar nada que no esté en él.
- Usa marcadores como [NUMBER?] para que cada suposición se vea y se pueda comprobar.
- Marca cada línea en verde, amarillo o rojo y borra todo lo que no puedas respaldar.
- Usa un formato sencillo y las palabras de la empresa para las habilidades que de verdad tienes; ninguna herramienta puede garantizar cómo tratará tu CV un sistema de filtrado concreto.

## Preguntas frecuentes

### ¿Está bien crear un currículum con IA?

Sí, siempre que el documento final sea exacto y puedas explicar cada línea en una entrevista. Usar IA para mejorar la redacción se parece a pedir a un amigo que lo revise. Usarla para inventar experiencia es deshonesto, y es la parte que puede volverse en tu contra.

### ¿Un ATS rechazará mi currículum escrito con IA?

No hay pruebas fiables de que los sistemas rechacen automáticamente un texto solo porque una IA ayudó a escribirlo, y los sistemas varían según la empresa. Los problemas suelen venir de un formato desordenado o de la falta de vocabulario relevante. Mantén el diseño simple y el contenido veraz y concreto.

### ¿Qué IA es mejor para escribir un CV?

Varios asistentes generales, como ChatGPT, Claude y Gemini, pueden hacer el trabajo, y los creadores especializados añaden plantillas y exportación. Las funciones y los límites gratuitos cambian a menudo, así que prueba la versión gratuita de uno o dos y compara cómo respetan tu regla de "no añadas hechos".

### ¿Debo poner en mi currículum palabras clave de la oferta?

Sí, cuando describan cosas que de verdad has hecho. Refleja la redacción de la oferta en tus viñetas y en la sección de habilidades. No pegues la oferta entera ni escondas palabras clave en texto blanco, porque es fácil de detectar y parece deshonesto.

### ¿Es seguro subir mi CV a una herramienta de IA?

Depende de la herramienta. Un CV contiene datos personales, así que lee primero los ajustes de privacidad y datos del proveedor, quita todo lo que no necesites compartir y plantéate omitir tu dirección completa y tu teléfono en la fase de borrador. Puedes volver a añadirlos en el documento final.
