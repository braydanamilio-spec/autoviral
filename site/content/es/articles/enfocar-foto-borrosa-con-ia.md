---
id: sharpen-photo
title: Cómo enfocar una foto borrosa con IA y dónde falla
seo_title: Cómo enfocar una foto borrosa con IA (y límites)
description: Cómo enfocar una foto borrosa: identifica el desenfoque, elige filtro o restauración con IA y revisa los detalles que el programa pueda haber inventado.
order: 237
category: workflows
tags: nitidez de fotos|ampliación con IA|edición de imágenes
tagkeys: photo-sharpening|ai-upscaling|image-editing
flow: Busca el original>Identifica el desenfoque>Elige un método>Compara a tamaño real>Etiqueta el resultado
glance: Suavidad leve=prueba un filtro|Resultado de IA=una estimación, no una recuperación|Nunca confíes en él para=caras, matrículas, documentos
anchors: enfocar una foto borrosa|quitar el desenfoque de una foto con IA|límites de los ampliadores de fotos con IA|arreglar una foto desenfocada
sources: Google Fotos: funciones de edición|https://www.google.com/photos/editing/;;Pillow: referencia de ImageFilter|https://pillow.readthedocs.io/en/stable/reference/ImageFilter.html;;Repositorio de Real-ESRGAN|https://github.com/xinntao/Real-ESRGAN;;Repositorio y nota de PULSE|https://github.com/adamian98/pulse;;Google: generación y edición de imágenes con Gemini|https://aistudio.google.com/docs/image-generation
related: free-ai-image-generators, spot-ai-images, ocr-text, ai-privacy-checklist
level: Principiante
value: Una demostración ejecutable de que dos señales distintas pueden quedar con valores idénticos al desenfocarse, más una tabla de síntomas para elegir el arreglo y comprobaciones de detalles inventados.
format: troubleshooting
opening: myth
date: 2027-03-05
publish_at: 2027-03-05T11:00
verified: 2026-12-05
code_test: run
approved: 2026-12-05 owner standing rule 2026-12-04: web articles publish when QA passes; translation reviewed by a separate AI agent (owner decision 2026-12-05 relayed by coordinating session: no native review)
---

Las películas hacen creer que puedes ampliar un borrón y pulsar «mejorar» hasta que aparezca la verdad. El software real no puede prometer eso. Para **enfocar una foto borrosa**, busca primero un original mejor, luego averigua qué tipo de desenfoque tienes y después prueba el arreglo más suave que funcione. Las herramientas de IA pueden hacer que una imagen parezca mucho más nítida, pero parte de esa nitidez puede ser una suposición del modelo.

Eso está bien para una foto de vacaciones que quieres imprimir. No está bien cuando alguien usará la imagen para decidir quién es una persona, qué dice un número o qué pasó.

## Antes de cualquier herramienta: busca un archivo mejor

Muchas fotos «borrosas» son solo copias pequeñas o muy comprimidas.

- Busca en el carrete original de la cámara o en la biblioteca en la nube, no en la copia enviada por una app de chat.
- Pide a quien la envió el archivo en sí, no una captura de pantalla.
- Revisa las tomas vecinas. Una ráfaga o un segundo intento puede estar nítido.
- Si es una foto impresa, vuelve a escanear la copia con el cristal limpio en lugar de ampliar un escaneo antiguo.
- Deja intacto el original y edita una copia.

Un fotograma real más nítido gana a cualquier reconstrucción, porque contiene información que de verdad se captó.

## Identifica el problema

Amplía al tamaño real y mira los bordes pequeños.

| Lo que ves | Causa probable | Qué probar primero |
| --- | --- | --- |
| Ligeramente suave en todas partes | Pequeño fallo de enfoque o redimensionado | Un filtro de enfoque, intensidad baja |
| Bordes dobles o arrastrados en una dirección | Cámara movida o sujeto en movimiento | Una función de quitar desenfoque, con expectativas modestas |
| Sujeto suave, fondo nítido | El enfoque cayó detrás del sujeto | Quitar el desenfoque con IA y revisar bien las caras |
| Bloques cuadrados y halos | Compresión fuerte | Busca el archivo original |
| Nítida pero diminuta | Baja resolución | Un ampliador |
| Grano y motas de color | Ruido por poca luz | Reduce el ruido antes de enfocar |

Ampliar y enfocar son tareas distintas. Ampliar añade píxeles. Enfocar o quitar el desenfoque cambia el aspecto de los bordes. Una herramienta puede hacer bien una y mal la otra.

## Arreglo 1: un filtro de enfoque normal

Un filtro clásico no inventa objetos. Sube el contraste alrededor de los bordes que ya existen. En la biblioteca Pillow de Python, la [referencia de ImageFilter](https://pillow.readthedocs.io/en/stable/reference/ImageFilter.html) incluye `UnsharpMask` con tres ajustes: radio (radius), porcentaje (percent, la intensidad) y un umbral (threshold) para el cambio de brillo mínimo que se enfoca. Los editores de fotos ofrecen controles parecidos con nombres que varían.

Empieza bajo. Busca contornos claros alrededor de bordes oscuros, piel áspera y grano más marcado. Eso significa que te has pasado. Valóralo a tamaño real y otra vez al tamaño en que la gente lo verá.

## Arreglo 2: el botón de quitar desenfoque de una app de fotos

Google describe Photo Unblur en su [página de edición de Fotos](https://www.google.com/photos/editing/) como una función que mejora fotos desenfocadas, nuevas y antiguas, y en su sección de preguntas dice que está pensada para tratar el desenfoque por movimiento y por cámara movida. Los pasos que muestra son: abre la foto borrosa, toca Edit, toca Actions y selecciona Unblur (nombres de los botones en inglés). Los menús cambian y una función puede no aparecer en todos los dispositivos o cuentas, así que sigue la página actual si la tuya es distinta.

Pruébalo en una copia y compara el resultado lado a lado con el original.

## Arreglo 3: un modelo de restauración o ampliación con IA

[Real-ESRGAN](https://github.com/xinntao/Real-ESRGAN) es un proyecto de código abierto para restaurar y ampliar imágenes y vídeo. Su repositorio dice que los modelos se entrenan con datos sintéticos e incluye modelos pensados para imágenes de anime. Ofrece un script de Python y un programa portátil, y señala que la versión portátil puede diferir un poco y mostrar inconsistencias por bloques porque procesa la imagen en mosaicos.

Elige un modelo pensado para tu tipo de imagen. Un modelo adecuado para dibujos puede aplanar la textura de una fotografía. Si ejecutas un script, un [entorno virtual de Python](@guide:python-venv) mantiene sus paquetes separados del resto de tu trabajo.

## Arreglo 4: pedírselo a un editor de imágenes por chat

Algunos asistentes pueden editar una imagen subida a partir de una instrucción escrita. Google lo documenta para la [edición de imágenes de Gemini](https://aistudio.google.com/docs/image-generation), indica que las imágenes generadas llevan una marca de agua SynthID y recuerda a los usuarios que deben tener los derechos de lo que suben. Esta vía redibuja el contenido, así que pide poco y concreto:

```text
Reduce el desenfoque de esta foto y mantenla sin ningún otro cambio.
No cambies caras, expresiones, texto, logotipos, colores ni el encuadre.
No añadas ni quites objetos.
Si un detalle es ilegible, déjalo suave en lugar de adivinarlo.
```

La instrucción reduce la probabilidad de cambios. No garantiza nada, así que tienes que comparar igualmente. Para saber qué son estos editores, mira los [generadores de imágenes con IA gratis](@guide:free-ai-image-generators).

## Por qué el detalle perdido no puede volver sin más

El desenfoque mezcla valores vecinos. Originales distintos pueden dar exactamente el mismo resultado borroso, y entonces ningún método puede saber, solo a partir de ese resultado, de cuál partiste. Este pequeño script lo muestra en una sola fila de valores de brillo de píxeles:

```python
def blur(row):
    """Average each group of three neighbouring pixels."""
    return [sum(row[i:i + 3]) // 3 for i in range(len(row) - 2)]

flat = [100] * 9              # plain grey
striped = [160, 40, 100] * 3  # strong fine detail

assert flat != striped
assert blur(flat) == blur(striped) == [100] * 7
print("original A:", flat)
print("original B:", striped)
print("both blur to:", blur(flat))
```

Una fila gris uniforme y otra con rayas marcadas quedan idénticas. El desenfoque real de una cámara es más complejo y una parte se puede revertir parcialmente, sobre todo cuando es leve y se conoce bien. La idea se mantiene: donde el detalle ha desaparecido, una herramienta que te muestra detalle lo ha traído de otro sitio, por ejemplo de sus datos de entrenamiento.

El proyecto de ampliación de caras [PULSE](https://github.com/adamian98/pulse) lo dice claramente. Su nota afirma que crea caras imaginarias de personas que no existen y que no ayudará a identificar ni a reconstruir la imagen original. Esa nota trata de PULSE, no de todos los productos. Aun así, es una buena advertencia para cualquier mejorador de rostros.

## Revisa si hay detalle inventado

Pon las dos versiones lado a lado al mismo nivel de ampliación y recorre esta lista.

- **Caras:** forma de los ojos, dientes, lunares, arrugas. Pregunta a alguien que conozca a la persona si todavía se le parece.
- **Texto:** carteles, etiquetas, matrículas. Una letra nítida puede ser la letra equivocada.
- **Patrones:** tela, pelo, hojas, ladrillo. Vigila las texturas repetidas o cerosas.
- **Manos y objetos pequeños:** cuenta dedos, botones y cristales de ventana.
- **Bordes:** busca halos y contornos que se hayan desplazado.

Si un detalle solo existe en la versión procesada, trátalo como no confirmado. Para leer texto de una imagen, trabaja desde el original y verifícalo a ojo, como se describe en [OCR gratis para fotos y escaneos](@guide:ocr-text).

## Cuándo parar

Detente cuando cada pasada nueva añada aspereza sin añadir nada que puedas verificar. Encadenar varias herramientas tiende a acumular sus conjeturas. A veces el resultado honesto es una impresión más pequeña: una foto suave mostrada en pequeño suele verse mejor que una grande con cara de plástico.

No uses una imagen mejorada con IA para identificar a un sospechoso, resolver una disputa, interpretar una imagen médica o confirmar un documento. Conserva el original y entrégalo a la persona cualificada para examinarlo.

## Privacidad y honestidad

Muchas herramientas suben tu foto. Antes de enviar fotos familiares, de menores, documentos de identidad o material de trabajo, lee cómo trata el servicio las subidas. La [lista de verificación de privacidad en IA](@guide:ai-privacy-checklist) ayuda, y la [Política de Privacidad](@page:privacy) de este sitio cubre nuestras páginas. Actualmente no ofrecemos una herramienta para enfocar fotos. Nuestro [compresor de imágenes](/es/apps/image-compressor/) sirve para redimensionar y reducir archivos. No restaura detalle.

Cuando compartas una imagen mejorada donde la exactitud importe, di que se procesó con IA y conserva el original. Si te interesa la otra cara de este problema, mira [cómo saber si una imagen está generada por IA](@guide:spot-ai-images).

## Para ir más a fondo

**Orden de las operaciones.** Un orden sensato es recortar, reducir ruido, quitar desenfoque o ampliar, y luego aplicar un enfoque ligero para el tamaño final. Si enfocas antes de reducir el ruido, el ruido parecerá detalle.

**Guarda sin dañar más.** Conserva una copia de trabajo sin pérdida y exporta una comprimida solo al final.

**Movimiento frente a enfoque.** El desenfoque por movimiento tiene una dirección. El fallo de enfoque se extiende de forma más pareja. Una herramienta hecha para uno puede hacer poco por el otro.

**Compara con justicia.** Un resultado ampliado junto a un original pequeño siempre impresiona. Mira ambos al mismo tamaño de visualización.

**Anota lo que hiciste.** Apunta la herramienta, el modelo y los ajustes junto al archivo exportado para que se pueda repetir o cuestionar el resultado.

## Preguntas frecuentes

### ¿Puede la IA dejar una foto borrosa perfectamente nítida?

No de forma fiable. A menudo puede mejorar el aspecto de una foto ligeramente suave. Donde falta información, la estima, y la estimación puede ser errónea aunque parezca convincente.

### ¿Puedo enfocar una foto borrosa sin IA?

Sí, si la suavidad es leve. Una máscara de enfoque sube el contraste de los bordes sin un modelo generativo. No puede restaurar un detalle que nunca se registró.

### ¿Un ampliador es lo mismo que una herramienta para quitar el desenfoque?

No. Un ampliador aumenta las dimensiones en píxeles. Quitar el desenfoque intenta corregir la suavidad o el arrastre. Algunos productos combinan ambas cosas.

### ¿Puedo usar una foto mejorada para identificar a alguien?

No te fíes de ella. La mejora puede cambiar rasgos faciales. Usa el archivo original y consulta a un perito cualificado.
