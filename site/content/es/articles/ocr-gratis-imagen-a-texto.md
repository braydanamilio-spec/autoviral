---
id: ocr-text
title: OCR gratis: saca el texto de una foto o un PDF escaneado
seo_title: OCR gratis: copiar texto de fotos y PDF escaneados
description: Formas gratuitas de convertir una foto o un PDF escaneado en texto: móvil, Windows, Google Docs, Tesseract y OCRmyPDF, y un script Python que caza errores.
order: 214
category: workflows
tags: OCR|PDF escaneado|herramientas gratis
tagkeys: ocr|pdf|free-tools
flow: Consigue una imagen limpia>Elige una herramienta>Extrae el texto>Revisa cifras y nombres>Guárdalo junto al original
glance: Una foto=herramientas de texto del móvil o de Windows|PDF escaneado=OCRmyPDF|Revisa siempre=cifras, nombres, tablas
anchors: OCR gratis|copiar texto de una imagen|hacer buscable un PDF escaneado|revisar errores de OCR
sources: Ayuda de Google Drive: convertir PDF y fotos en texto|https://support.google.com/drive/answer/176692?hl=en;;Apple: copiar texto de una foto con Texto en Vivo|https://support.apple.com/guide/iphone/interact-with-content-in-a-photo-or-video-iph37fdd714b/ios;;Microsoft: usar la herramienta Recortes|https://support.microsoft.com/en-us/windows/use-snipping-tool-to-capture-screenshots-00246869-1843-655f-f220-97299b865f6b;;Microsoft: copiar texto de imágenes en OneNote|https://support.microsoft.com/en-us/office/copy-text-from-pictures-and-file-printouts-using-ocr-in-onenote-93a70a2f-ebcd-42dc-9f0b-19b09fd775b4;;Tesseract: mejorar la calidad del resultado|https://tesseract-ocr.github.io/tessdoc/ImproveQuality.html;;Tesseract: uso en línea de comandos|https://tesseract-ocr.github.io/tessdoc/Command-Line-Usage.html;;Tesseract: archivos de datos de idiomas|https://tesseract-ocr.github.io/tessdoc/Data-Files-in-different-versions.html;;OCRmyPDF: introducción|https://ocrmypdf.readthedocs.io/en/latest/introduction.html;;OCRmyPDF: recetario|https://ocrmypdf.readthedocs.io/en/latest/cookbook.html
related: ai-summarize-documents, ai-for-excel, canva-ai-slides, hallucination, ai-privacy-checklist
level: Principiante
value: Una tabla de decisión para vías de OCR gratis y una comprobación ejecutable en Python que encuentra cifras erróneas mediante la tasa de error de caracteres, palabras mezcladas y totales recalculados.
format: troubleshooting
opening: question
date: 2027-02-02
publish_at: 2027-02-02T11:00
verified: 2026-12-05
code_test: run
approved: 2026-12-05 owner standing rule 2026-12-04: web articles publish when QA passes; translation reviewed by a separate AI agent (owner decision 2026-12-05 relayed by coordinating session: no native review)
---

¿Necesitas las palabras de una foto o un escaneo sin volver a teclearlas? Usa lo que ya tienes. Para una sola foto, usa la herramienta de texto de tu móvil u ordenador. Para una imagen o un PDF pequeño que tengas permiso para subir, ábrelo con Google Docs desde Google Drive. Para un PDF escaneado que quieras mantener privado y buscable, ejecuta **OCRmyPDF** en tu propio ordenador. Después revisa cada cifra y cada nombre contra el original, porque el OCR comete errores silenciosos.

OCR significa reconocimiento óptico de caracteres: un software mira una imagen de letras y adivina qué caracteres son. La palabra «adivina» importa. Un escaneo que a ti te parece perfecto puede convertir un 7 en un 1.

## Elige la vía con una sola tabla

| Tu material | Vía gratuita | ¿Se queda en tu dispositivo? | Cuidado con |
| --- | --- | --- | --- |
| Una foto guardada en iPhone | Texto en Vivo | Consulta los términos de privacidad de Apple | No disponible en todos los idiomas o regiones |
| Algo en una pantalla de Windows 11 | Recortes, Text actions | Sí, según Microsoft | Copia y pega, luego revisa |
| Una imagen dentro de tus notas | OneNote, Copy Text from Picture | Depende de tu sincronización | El reconocimiento puede tardar |
| Una imagen o un PDF pequeño | Google Drive, abrir con Google Docs | No, se sube | Las tablas y columnas suelen perderse |
| PDF escaneado, muchas páginas | OCRmyPDF | Sí | Instalación y terminal |
| Imágenes sueltas en un script | Tesseract | Sí | La calidad de imagen importa mucho |

Antes de subir documentos de identidad, historiales médicos o contratos a cualquier sitio, lee la [lista de verificación de ajustes de privacidad](@guide:ai-privacy-checklist). Si el documento no es tuyo para compartirlo, mantenlo en local.

## Vía 1: la herramienta que ya tienes

**iPhone.** La [guía de Apple](https://support.apple.com/guide/iphone/interact-with-content-in-a-photo-or-video-iph37fdd714b/ios) lo describe así: asegúrate de que Texto en Vivo esté activado en los ajustes de Idioma y región, abre la foto, toca el botón de detectar texto, selecciona el texto y cópialo. Pégalo en una nota. Texto en Vivo no se ofrece para todos los idiomas y regiones, así que comprueba que el tuyo esté incluido.

**Windows 11.** La [página de Microsoft sobre Recortes](https://support.microsoft.com/en-us/windows/use-snipping-tool-to-capture-screenshots-00246869-1843-655f-f220-97299b865f6b) indica hacer un recorte, elegir **Text actions** (las acciones de texto) y copiar parte o todo el texto. Microsoft afirma que este reconocimiento se ejecuta localmente en tu dispositivo.

**OneNote.** Inserta la imagen, haz clic derecho sobre ella y elige **Copy Text from Picture** (copiar texto de la imagen). En una impresión de varias páginas, OneNote puede copiar una página o todas. [Microsoft señala](https://support.microsoft.com/en-us/office/copy-text-from-pictures-and-file-printouts-using-ocr-in-onenote-93a70a2f-ebcd-42dc-9f0b-19b09fd775b4) que el comando puede no aparecer enseguida mientras la imagen aún se está procesando.

## Vía 2: de Google Drive a Google Docs

En un ordenador, sube el archivo a Drive, haz clic derecho, elige **Abrir con** y luego **Google Docs**. Obtienes un documento nuevo con el texto reconocido.

La [página de ayuda de Google](https://support.google.com/drive/answer/176692?hl=en) fija condiciones que conviene conocer antes de culpar a la herramienta:

- El archivo debe pesar 2 MB o menos.
- El texto debe tener al menos 10 píxeles de alto.
- La página debe estar del derecho, así que gírala antes.
- Las imágenes nítidas, con luz uniforme y buen contraste funcionan mejor, igual que las tipografías comunes.
- La negrita, la cursiva y los saltos de línea probablemente se conserven. Las listas, tablas, columnas y notas al pie probablemente no.

Si tu PDF es más grande, divídelo o usa la vía local siguiente.

## Vía 3: local y privada, para PDF escaneados

[OCRmyPDF](https://ocrmypdf.readthedocs.io/en/latest/introduction.html) es de código abierto. Usa el motor Tesseract y añade una capa de texto a un PDF escaneado, de modo que puedas buscar y copiar mientras la página sigue viéndose como el escaneo. Tras instalarlo (sigue su documentación para tu sistema), el comando básico es:

```bash
ocrmypdf -l eng input.pdf output.pdf
```

Opciones útiles del [recetario](https://ocrmypdf.readthedocs.io/en/latest/cookbook.html):

- `-l eng+fra` para idiomas mezclados; cada paquete de idioma debe estar instalado. Sin `-l`, se asume inglés.
- `--deskew` endereza páginas ligeramente inclinadas.
- `--rotate-pages` corrige páginas de lado o boca abajo.
- `--sidecar output.txt` escribe además el texto reconocido en un archivo plano.

Si el PDF ya contiene texto, el programa se detiene con un error de forma predeterminada. Es una pista de que quizá no necesites OCR: prueba primero a seleccionar texto en tu lector de PDF.

Para una sola imagen, la [línea de comandos de Tesseract](https://tesseract-ocr.github.io/tessdoc/Command-Line-Usage.html) imprime el texto en pantalla usando `-` como nombre de salida:

```bash
tesseract page.png - -l eng
```

Su [lista de idiomas](https://tesseract-ocr.github.io/tessdoc/Data-Files-in-different-versions.html) da un código a cada idioma, como `vie` para el vietnamita. Añadir `tsv` al final del comando da una tabla con una columna `conf`, un valor de confianza para cada palabra reconocida. Los valores bajos te dicen dónde mirar primero. Un valor alto no es prueba de que sea correcto.

## Cuando el resultado es basura

Arregla la imagen antes de cambiar de herramienta. La [guía de calidad de Tesseract](https://tesseract-ocr.github.io/tessdoc/ImproveQuality.html) enumera las causas habituales:

| Síntoma | Causa probable | Qué probar |
| --- | --- | --- |
| Muchas letras erróneas por todas partes | Baja resolución | Volver a escanear a 300 DPI o más |
| Líneas fusionadas o revueltas | Página inclinada | Enderezar o repetir la foto de frente |
| Símbolos raros en los bordes | Bordes oscuros del escáner | Recortarlos |
| Resultado vacío o pobre en un recorte ajustado | Sin margen, o enorme | Dejar un borde pequeño |
| Motas leídas como puntuación | Ruido | Mejor luz, escaneo más limpio |
| Valores de tabla desordenados | Diseño no comprendido | Recortar columnas o teclear la tabla |

Con el móvil, sostenlo paralelo a la página, ilumínala de lado para evitar reflejos y llena el encuadre con la página.

La escritura a mano es otro problema. La documentación de OCRmyPDF dice que no puede reconocer manuscritos. También advierte de que el orden de lectura en varias columnas puede salir mal y de que puede producir galimatías.

## Revisa los errores, no te limites a echar un vistazo

Un vistazo rápido pasa por alto justo los errores que cuestan dinero. Usa tres comprobaciones baratas:

1. **Mide** en una muestra: teclea unas líneas a mano y compara.
2. **Marca las palabras sospechosas** que mezclan letras y cifras, como `B1ue`.
3. **Recalcula** todo lo que tenga aritmética: importes por línea y totales.

Guarda esto como `check_ocr.py` y ejecuta `python3 check_ocr.py`. Usa solo la biblioteca estándar. El recibo está **inventado a mano** para ilustrar el método; ningún motor de OCR lo produjo.

```python
import re
from unicodedata import normalize

# Made-up sample: a pretend receipt. TRUTH is typed by hand from the picture,
# OCR imitates typical misreadings. No OCR engine produced it.
TRUTH = """Notebook 2 x 15000 = 30000
Blue pen 3 x 5000 = 15000
Folder 1 x 12000 = 12000
TOTAL 57000"""
OCR = """Notebook 2 x 15000 = 30000
B1ue pen 3 x 5000 = 15000
Folder 1 x 12000 = 12O00
TOTAL 51000"""


def edit_distance(a, b):
    row = list(range(len(b) + 1))
    for i, x in enumerate(a, 1):
        new = [i]
        for j, y in enumerate(b, 1):
            new.append(min(row[j] + 1, new[j - 1] + 1, row[j - 1] + (x != y)))
        row = new
    return row[-1]


def error_rate(truth, got):
    truth, got = normalize("NFC", truth), normalize("NFC", got)
    return edit_distance(truth, got) / len(truth)


def mixed_tokens(text):
    """Words that contain both letters and digits: B1ue, 12O00."""
    return [w for w in re.findall(r"\w+", text)
            if re.search(r"\d", w) and re.search(r"[^\W\d_]", w)]


def check_sums(text):
    problems, running = [], 0
    for n, line in enumerate(text.splitlines(), 1):
        item = re.search(r"(\d+) x (\d+) = (\w+)$", line)
        total = re.search(r"^TOTAL (\w+)$", line)
        if item:
            qty, price, shown = item.groups()
            amount = int(qty) * int(price)
            running += amount
            if shown != str(amount):
                problems.append(f"line {n}: {qty} x {price} is {amount}, text says {shown}")
        elif total and total.group(1) != str(running):
            problems.append(f"line {n}: items add to {running}, text says {total.group(1)}")
    return problems


print(f"character error rate: {error_rate(TRUTH, OCR):.1%}")
print("mixed tokens:", mixed_tokens(OCR))
for p in check_sums(OCR):
    print(p)

assert edit_distance(TRUTH, OCR) == 3
assert mixed_tokens(OCR) == ["B1ue", "12O00"]
assert len(check_sums(OCR)) == 2
assert check_sums(TRUTH) == [] and mixed_tokens(TRUTH) == []
```

Imprime:

```text
character error rate: 3.4%
mixed tokens: ['B1ue', '12O00']
line 3: 1 x 12000 is 12000, text says 12O00
line 4: items add to 57000, text says 51000
```

Tres caracteres erróneos dan una tasa de error de solo el 3,4 %, que suena bien. Sin embargo, el total está mal. El tercer error, 57.000 leído como 51.000, no mezcla letras con cifras, así que solo lo detecta la comprobación aritmética. Por eso una sola puntuación no basta.

Adapta los patrones de `check_sums` a tu propio formato y sustituye `TRUTH` y `OCR` por tu texto. Actualiza o elimina las líneas `assert`, que fijan los resultados de la muestra.

## Limpiar con un asistente de IA

Un asistente de chat puede arreglar saltos de línea rotos o convertir líneas en una tabla. También puede «corregir» en silencio una cifra o inventar una palabra que falta, una forma de [alucinación](@guide:hallucination). Pídele que no cambie ningún carácter sin tu aprobación, que marque las partes ilegibles como `[?]`, y después compara su salida con el texto del OCR, no solo con tu memoria.

Para documentos largos, consulta [cómo resumir PDF con IA](@guide:ai-summarize-documents) y ejecuta antes el OCR. Para pasar tablas a una hoja de cálculo, lee [IA para Excel](@guide:ai-for-excel). Ten a mano la [lista de verificación de datos](@res:hallucination) para las cifras que vayas a citar.

## Para ir más a fondo

**Tasa de error de caracteres y de palabras.** El script calcula la distancia de edición (inserciones, borrados, sustituciones) dividida por la longitud del texto de referencia. La tasa de error de palabras hace lo mismo con palabras y es más dura, porque una letra mala estropea toda la palabra. Ambas necesitan una referencia fiable tecleada por una persona.

**Unicode importa en los idiomas con acentos.** La misma letra acentuada puede guardarse como un solo punto de código o como una letra más una marca. El script normaliza antes ambos textos a una misma forma, de modo que un texto idéntico a la vista no se cuenta como error.

**Muestrea donde duele.** En un archivo largo, revisa páginas de los peores escaneos, no solo la primera. Revisa cada cifra en cualquier documento legal, médico o financiero, diga lo que diga la tasa de error.

**Conserva el original.** La salida del OCR es una copia de conveniencia. El escaneo sigue siendo la prueba, así que guarda ambos y nómbralos igual.

## Dónde no funciona

Las tipografías estilizadas, los sellos sobre el texto, el papel térmico descolorido, la escritura a mano y los diseños densos de varias columnas suelen derrotar a las herramientas gratuitas. En esos casos, teclear a mano puede ser más rápido que corregir. La comprobación aritmética solo ayuda donde las cifras deben cuadrar; no puede verificar un número de cuenta erróneo ni un nombre mal leído.

## Ideas clave

- Usa la herramienta integrada del móvil o de Windows para una sola imagen.
- Usa OCRmyPDF cuando un PDF escaneado deba quedarse en tu ordenador.
- Mejora la imagen antes de cambiar de herramienta.
- Verifica cifras y nombres, y recalcula los totales.
- Guarda el escaneo original junto al texto.

## Preguntas frecuentes

### ¿Sirve el OCR gratis para facturas?

A menudo para un primer borrador, nunca sin revisar. Recalcula los totales y compara los identificadores carácter por carácter.

### ¿Cómo sé si un PDF está escaneado?

Intenta seleccionar una frase en tu lector. Si solo puedes seleccionar la página entera como imagen, probablemente sea un escaneo.

### ¿Puede el OCR conservar el formato de mi tabla?

No cuentes con ello. Google dice que probablemente no detecte tablas ni columnas, y la guía de Tesseract dice que las tablas son difíciles sin trabajo adicional de maquetación.

### ¿Es seguro subir un documento para hacer OCR?

Depende del documento y del servicio. Para material sensible, prefiere una herramienta local y lee los términos sobre datos del servicio.

Siguiente: [usa la IA para resumir el texto extraído](@guide:ai-summarize-documents).
