---
id: text-to-speech
title: Texto a voz gratis: tus opciones y qué revisar en la licencia
seo_title: Texto a voz gratis: opciones y licencias
description: Texto a voz gratis desde tu dispositivo, un motor de código abierto o un servicio en la nube, y qué revisar en la licencia antes de publicar el audio.
order: 236
category: workflows
tags: texto a voz|voz con IA|licencias
tagkeys: text-to-speech|ai-voice|licensing
flow: Decide el uso>Elige una vía>Lee las condiciones>Prueba un párrafo>Guarda un registro
glance: Solo escuchar=voz del dispositivo|Publicar=lee antes la licencia|Gratis no significa=libre para reutilizar
anchors: texto a voz gratis|licencia de texto a voz|voz con IA gratis para vídeos|convertir texto en audio
sources: Apple: contrato de licencia de macOS Tahoe|https://www.apple.com/legal/sla/docs/macOSTahoe.pdf;;ElevenLabs: puedo publicar el contenido que genero|https://elevenlabs.io/docs/help-center/legal/can-i-publish-the-content-i-generate-on-the-platform;;Google: Condiciones adicionales de la API de Gemini|https://aistudio.google.com/docs/terms;;Piper: motor de voz de código abierto|https://github.com/OHF-Voice/piper1-gpl;;Piper: voces y fichas de modelo|https://github.com/OHF-Voice/piper1-gpl/blob/main/docs/VOICES.md;;Piper: guía de línea de comandos|https://github.com/OHF-Voice/piper1-gpl/blob/main/docs/CLI.md;;MDN: SpeechSynthesis|https://developer.mozilla.org/en-US/docs/Web/API/SpeechSynthesis
related: transcribe-audio, audio-loudness, sharpen-photo, ai-for-youtube-creators, voice-clone-scams
level: Principiante
value: Separa escuchar de publicar, compara cuatro vías gratuitas según si obtienes un archivo y cita lo que dicen las condiciones oficiales sobre reutilizar la voz.
format: decision-tree
opening: question
date: 2027-03-08
publish_at: 2027-03-08T11:00
verified: 2026-12-05
approved: 2026-12-05 owner standing rule 2026-12-04: web articles publish when QA passes; translation reviewed by a separate AI agent (owner decision 2026-12-05 relayed by coordinating session: no native review)
---

¿Qué opción de **texto a voz gratis** deberías usar? Depende de una pregunta: ¿oirá el resultado alguien más que tú? Si solo quieres que te lean un texto en voz alta, la voz que ya tiene tu teléfono u ordenador suele bastar. Si quieres un archivo de audio para un vídeo, un curso, una tienda o un pódcast, elige la herramienta primero por su licencia y después por cómo suena.

«Gratis de usar» y «gratis de publicar» son promesas distintas. Un botón que lee en voz alta sin coste puede limitar igualmente lo que haces con una grabación. Esta guía recorre la elección y luego muestra qué revisar. Informa de lo que decían las páginas oficiales en la fecha indicada arriba. No es asesoramiento legal.

## Empieza aquí: ¿para qué es el audio?

Responde en orden y detente en la primera que encaje.

1. **Solo quiero oír mi propio texto**, para corregir, estudiar o por accesibilidad. Usa la función de lectura en voz alta de tu dispositivo o las voces del navegador. No necesitas archivo.
2. **Necesito un archivo para un proyecto privado.** Un motor que se ejecuta en tu ordenador, o un plan gratuito en la nube, puede servir. Revisa igualmente las condiciones, porque los planes cambian.
3. **Lo publicaré, sin dinero de por medio.** Comprueba si está permitido compartirlo y si debes acreditar al proveedor.
4. **Lo publicaré para un negocio o contenido monetizado.** Necesitas condiciones que permitan claramente el uso comercial. Si no encuentras esa frase, no lo des por hecho.
5. **Quiero que suene como una persona real concreta.** Para. Eso requiere su permiso, y las voces imitadas también se usan en fraudes. Mira [cómo funcionan las estafas con voz clonada por IA](@guide:voice-clone-scams).

## Cuatro vías gratuitas comparadas

| Vía | ¿Obtienes un archivo? | ¿Sale el texto de tu dispositivo? | Licencia que leer |
| --- | --- | --- | --- |
| Voz del sistema operativo | Depende del sistema | Depende del sistema y de la voz | El contrato de licencia del sistema |
| Función de voz del navegador | No mediante la API web | Depende de la voz | Condiciones del navegador y del sistema |
| Piper en tu ordenador | Sí, un archivo WAV | No, una vez instalado y descargado | Licencia del motor y ficha de cada voz |
| Plan gratuito de un servicio en la nube | Normalmente | Sí | Condiciones del servicio y reglas del plan |

### Voces del sistema operativo

Son la forma más rápida de escuchar. En la reutilización es donde la gente tropieza. La licencia de macOS Tahoe de Apple es un ejemplo claro. Su sección sobre voces permite usar las voces del sistema para tu propio contenido solo para «personal, non-commercial use» (uso personal y no comercial). Dice además que no se permite ningún otro uso y menciona la grabación, publicación y redistribución en contextos con o sin ánimo de lucro, de difusión pública o comerciales.

Así que una grabación de pantalla de una voz de Mac leyendo la descripción de tu producto no es algo que publicar con esa base. Otros sistemas tienen sus propios contratos. Lee el de tu dispositivo en lugar de trasladarle la regla de Apple.

### Voces del navegador

Las páginas web pueden pedir al navegador que hable mediante la interfaz SpeechSynthesis. La [referencia de MDN](https://developer.mozilla.org/en-US/docs/Web/API/SpeechSynthesis) documenta cómo hablar, pausar, reanudar, cancelar y listar voces. No documenta ningún método que devuelva un archivo de audio. La lista de voces también varía entre dispositivos, así que la misma página puede sonar distinta para dos visitantes.

### Piper, en local

[Piper](https://github.com/OHF-Voice/piper1-gpl) se describe como un motor neuronal de texto a voz rápido y local, y su repositorio muestra una licencia GPL-3.0. Su lista de voces incluye muchos idiomas, entre ellos el vietnamita. La línea importante está en la [página de voces](https://github.com/OHF-Voice/piper1-gpl/blob/main/docs/VOICES.md): cada voz tiene un archivo MODEL_CARD con información de licencia, y algunas pueden tener licencias restrictivas. Que el motor sea de código abierto no decide lo que permite una voz concreta.

Si te manejas con la terminal, el comando de instalación es `pip install piper-tts`. La [guía de línea de comandos](https://github.com/OHF-Voice/piper1-gpl/blob/main/docs/CLI.md) muestra estos dos pasos, que pueden cambiar con el tiempo:

```sh
python3 -m piper_tts.download_voices en_US-lessac-medium
python3 -m piper_tts -m en_US-lessac-medium -f test.wav -- 'This is a test.'
```

La voz que se nombra aquí es solo el ejemplo de la documentación. Lee su ficha de modelo antes de usar el resultado en algo público. Un [entorno virtual de Python](@guide:python-venv) mantiene la instalación separada de otros proyectos.

### Servicios en la nube

A menudo suenan más naturales, y sus condiciones merecen la lectura más atenta. Dos ejemplos muestran lo distintas que pueden ser las respuestas.

ElevenLabs afirma en su [artículo de ayuda](https://elevenlabs.io/docs/help-center/legal/can-i-publish-the-content-i-generate-on-the-platform) que el plan gratuito no permite el uso comercial. Si publicas contenido del plan gratuito, debes acreditar a la empresa poniendo «elevenlabs.io» o «11.ai» en el título. También dice que el contenido creado fuera de una suscripción de pago no puede usarse comercialmente, aunque te suscribas después. Los planes de pago incluyen una licencia comercial, pero no para contenido hecho con servicios beta, y siguen aplicándose otras condiciones.

Las [condiciones de la API de Gemini](https://aistudio.google.com/docs/terms) de Google dicen que Google no reclamará la propiedad del contenido generado. En los servicios no pagados, dicen además que Google usa el contenido enviado y las respuestas para ofrecer y mejorar sus productos, y te piden no enviar información sensible, confidencial o personal. No reclamar la propiedad no es lo mismo que prometer que tu uso es legal.

## Lo que hace y no hace nuestra herramienta

No tenemos un conversor independiente de texto a voz. Lo más parecido es el [Estudio de guion a vídeo](/es/apps/script-to-video-studio/), un creador de vídeos con funciones de voz:

- Puedes previsualizar un guion con una voz integrada en tu navegador. Esa voz de vista previa **no** se graba en el vídeo ni se guarda como archivo.
- Con tu propia clave de API de Gemini o ElevenLabs, puede generar una voz con IA, grabarla en el vídeo y dejarte descargarla como archivo WAV.
- El texto del guion pasa entonces de tu navegador a ese proveedor, bajo las condiciones del proveedor y tu plan.
- También puedes subir una grabación de tu propia voz.

La herramienta no te da derechos adicionales sobre la voz. Siguen mandando las condiciones del proveedor. Trata la clave de API como una contraseña, como se explica en [cómo guardar claves de API seguras](@guide:api-key-safety).

## La revisión de licencia en cinco preguntas

Antes de publicar, busca una respuesta escrita a cada una en las páginas del propio proveedor.

- **Uso comercial:** ¿está permitido en el plan que realmente usas?
- **Atribución:** ¿debes acreditar al proveedor, y dónde exactamente?
- **Momento:** ¿mejorar de plan después cubre el audio creado antes?
- **Origen de la voz:** ¿es una voz de catálogo, de la comunidad o clonada, y tiene condiciones propias?
- **Tu texto:** ¿tienes derecho a leerlo en voz alta? Una licencia de voz no te da derechos sobre el artículo o el libro de otra persona.

Después guarda un registro breve. Copia este bloque en un archivo de texto junto al audio:

```text
Archivo de audio:
Herramienta y plan:
Nombre de la voz:
Página de condiciones (URL):
Fecha en que la leí:
¿Uso comercial permitido? (copia la frase)
¿Crédito obligatorio? (texto exacto)
Quién escribió el texto:
```

Si las condiciones cambian más tarde, al menos sabrás en qué te basaste y cuándo. Si un punto no está claro y hay dinero en juego, pregunta por escrito al proveedor o consulta a un profesional cualificado. Para saber cómo gestiona este sitio los avisos de derechos de autor, consulta [derechos de autor y retirada](@page:dmca).

## Haz que la voz suene bien

Prueba un párrafo difícil antes de convertirlo todo. Incluye un nombre, un número, una fecha, una abreviatura y una palabra extranjera. Son los puntos que hay que escuchar con atención.

Cuando algo se lea mal, cambia el texto de entrada en lugar de pelearte con los ajustes. Escribe «por ejemplo» en vez de una abreviatura. Escribe con letras los símbolos. Parte en dos una frase larga. Pon un punto donde quieras una pausa. Guarda aparte el guion original para que tus trucos de ortografía no acaben en los subtítulos o en la página.

Escucha el archivo entero una vez de principio a fin. Una línea saltada o una marca mal pronunciada pasa fácilmente inadvertida si solo revisas el comienzo. Si el nivel es mucho más bajo o alto que el de tus otros clips, sigue la [guía de normalización de volumen](@guide:audio-loudness).

## Avisa a los oyentes cuando importe

Una voz sintética puede confundirse con una humana. Si los oyentes pudieran llevarse a engaño, di que la narración está generada por ordenador. Las plataformas pueden tener sus propias normas de divulgación, así que lee las vigentes donde subas el contenido. Los creadores encontrarán hábitos relacionados en [IA para creadores de YouTube](@guide:ai-for-youtube-creators). El camino inverso, de audio a palabras, se trata en [cómo transcribir una grabación gratis](@guide:transcribe-audio).

## Para ir más a fondo

**Tres capas pueden tener sus propias condiciones.** El programa que ejecuta el modelo, el modelo de voz en sí y el servicio que lo aloja son cosas distintas. Con Piper se ve directamente: una licencia en el repositorio e información aparte en cada voz.

**Local no significa automáticamente sin restricciones.** Ejecutar en tu propio equipo mantiene el texto en privado, algo importante con contratos o cartas personales. No cambia la licencia asociada a una voz. Para hábitos más amplios, mira la [lista de verificación de privacidad en IA](@guide:ai-privacy-checklist).

**Grabar la salida de los altavoces no cambia nada.** Si las condiciones limitan el uso de una voz, capturarla con un grabador de pantalla no elimina el límite.

**Archiva la evidencia.** Guarda una copia de la página de condiciones tal como la leíste. Un enlace solo muestra la versión actual.

## Preguntas frecuentes

### ¿Puedo usar texto a voz gratis en un vídeo monetizado?

Solo si las condiciones de esa voz y ese plan permiten el uso comercial. ElevenLabs dice que su plan gratuito no. La licencia de macOS de Apple limita las voces del sistema al uso personal y no comercial. Revisa tu herramienta concreta.

### ¿Cómo convierto texto en un archivo de audio gratis?

Piper escribe archivos WAV en tu propio ordenador. Algunos servicios en la nube permiten descargar audio en un plan gratuito. La interfaz de voz del navegador, según la documentación de MDN, reproduce habla pero no devuelve un archivo.

### ¿Dar crédito permite el uso comercial?

No por sí solo. La atribución y el permiso comercial son condiciones separadas. Según el artículo de ElevenLabs, el contenido del plan gratuito necesita crédito y aun así no puede usarse comercialmente.

### ¿Es privado mi texto?

Depende de la vía. Un motor local puede funcionar sin enviar el texto fuera. Un servicio en la nube recibe lo que pegas, así que no incluyas nada sensible.
