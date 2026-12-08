---
id: tokens
title: Tokens en IA: 6 mitos que te cuestan dinero
description: Seis creencias comunes sobre los tokens en IA, lo que es cierto y dónde comprobarlo, más un método propio para contar y presupuestar tokens.
date: 2026-11-18
order: 1
resource: tokens
related: context, caching, prompts
value: Un fragmento verificado para contar tokens, un cálculo de coste resuelto para chats que crecen y una lista de fallos habituales con enlaces a fuentes primarias.
verified: 2026-12-04
code_test: run
updated: 2026-12-04
sources: OpenAI: What are tokens and how to count them|https://help.openai.com/en/articles/4936856-what-are-tokens-and-how-to-count-them;;OpenAI tiktoken|https://github.com/openai/tiktoken;;Anthropic: Token counting|https://platform.claude.com/docs/en/build-with-claude/token-counting;;Anthropic: Context windows|https://platform.claude.com/docs/en/build-with-claude/context-windows;;Google Gemini API: Tokens|https://aistudio.google.com/docs/tokens
format: myth-fact
quiz: ¿Cuál de estos elementos cuenta en los tokens de una petición de chat?|3|Además de tu mensaje, cuentan los mensajes anteriores, las instrucciones del sistema, los archivos adjuntos, los resultados de herramientas y la propia respuesta.|Solo el mensaje que acabas de escribir|Tu mensaje y la respuesta, nada más|Las instrucciones, los mensajes anteriores, los archivos, los resultados de herramientas y la respuesta;;¿Por qué una respuesta de dos líneas puede seguir saliendo cara?|1|Algunos modelos gastan tokens de razonamiento antes de responder, y esos pueden contar como salida.|Los tokens de razonamiento ocultos pueden contar como salida|El tokenizador cobra por línea|Las respuestas cortas se facturan a una tarifa más alta;;¿Se puede confiar en un mismo recuento de tokens para todos los proveedores?|2|No: cada familia de modelos tiene su propio tokenizador y vocabulario, así que el mismo texto da recuentos distintos.|Sí, un token es una unidad estándar|No, cada familia tokeniza de forma distinta|Solo para texto en inglés
opening: generic-you-situation
---

Pegas un informe largo en un chat, pides un resumen, recibes una respuesta corta y das por hecho que el trabajo fue barato. Entonces aparece un aviso de uso, una factura de API más alta de lo esperado o un error que dice «maximum context length exceeded». Nada se rompió. Simplemente contaste en palabras, y el modelo cuenta en **tokens**.

Un token es un trozo pequeño de texto que el modelo lee y escribe; lo produce un programa llamado tokenizador. Abajo tienes seis suposiciones comunes que conviene comprobar. Después de cada una verás qué es cierto y dónde puedes comprobarlo tú mismo.

## Seis mitos sobre los tokens

### Mito 1: «Un token es una palabra»

**Lo cierto:** Las palabras cortas y comunes suelen ser un solo token, pero las palabras largas, los nombres raros, los números y los signos de puntuación pueden ocupar varios. La regla práctica de OpenAI para inglés corriente es de unos cuatro caracteres, o tres cuartas partes de una palabra, por token.

**Evidencia:** El artículo [OpenAI: What are tokens and how to count them](https://help.openai.com/en/articles/4936856-what-are-tokens-and-how-to-count-them) da la regla y avisa de que los recuentos varían. Las cifras de abajo son nuestra aritmética a partir de esa regla, no mediciones; úsalas solo como orden de magnitud:

| Texto en inglés | Tamaño aproximado en tokens |
| --- | --- |
| Un párrafo de unas 100 palabras | de 130 a 140 |
| Una página de unas 500 palabras | de 650 a 700 |
| Un artículo de 5000 palabras | de 6500 a 7000 |

### Mito 2: «Los tokens son solo lo que yo escribo»

**Lo cierto:** El recuento incluye el prompt del sistema, los mensajes anteriores, los archivos adjuntos, los resultados de herramientas y la propia respuesta. La mayoría de las API facturan la entrada y la salida por separado, y la salida suele costar más por token.

**Evidencia:** La [documentación de ventanas de contexto de Anthropic](https://platform.claude.com/docs/en/build-with-claude/context-windows) enumera qué ocupa la ventana, y la página de precios de tu proveedor muestra tarifas distintas para entrada y salida. Por eso la [ventana de contexto](@guide:context) se llena más rápido de lo que imaginas.

### Mito 3: «Una respuesta corta significa una factura pequeña»

**Lo cierto:** Algunos modelos gastan tokens extra en razonamiento interno antes de responder, y esos tokens de razonamiento pueden contar como salida y contra la ventana. Una respuesta de dos líneas puede esconder mucho trabajo.

**Evidencia:** La página de Anthropic citada arriba describe cómo se tratan los tokens de razonamiento en la ventana. Las reglas de facturación cambian según proveedor y modelo, así que lee las notas de precios del que usas en vez de suponer.

### Mito 4: «Todos los proveedores cuentan igual»

**Lo cierto:** Cada familia de modelos tiene su tokenizador y su vocabulario, de modo que un mismo texto da recuentos distintos. Además, los vocabularios cambian entre generaciones de una misma familia.

**Evidencia:** La [documentación de conteo de tokens de Anthropic](https://platform.claude.com/docs/en/build-with-claude/token-counting) cubre Claude, la biblioteca de código abierto [tiktoken](https://github.com/openai/tiktoken) cubre las codificaciones de OpenAI y Google documenta por separado los [tokens de Gemini](https://aistudio.google.com/docs/tokens). Anthropic indica además que Claude 4.7 y los modelos posteriores usan un tokenizador nuevo que produce cerca de un 30 % más de tokens para el mismo texto, así que una estimación vieja puede quedar desfasada tras un cambio de modelo.

### Mito 5: «Otros idiomas y el código cuestan lo mismo que el inglés»

**Lo cierto:** Los tokenizadores se construyen con grandes colecciones de texto donde suele dominar el inglés, por lo que el vietnamita y muchos otros idiomas a menudo se parten en más piezas. El código y el JSON con formato «bonito» suman tokens por la sangría, los corchetes, las comillas y los nombres largos. No existe un multiplicador único en el que confiar.

**Evidencia:** Escribimos 5 pares de frases en inglés y en vietnamita con el mismo significado y las contamos con tiktoken 0.14.0 (2026-12-03). Totales:

| Las mismas 5 frases | cl100k_base | o200k_base |
| --- | --- | --- |
| Inglés | 53 | 53 |
| Vietnamita (NFC, la forma habitual) | 111 (2,09x) | 77 (1,45x) |
| Vietnamita (NFD, con las marcas de acento separadas) | 227 (4,28x) | 191 (3,60x) |

Las frases y el script están en el [código fuente del sitio](https://github.com/braydanamilio-spec/autoviral/blob/main/scripts/measure_vi_tokens.py). Es una muestra pequeña con solo dos codificaciones de OpenAI, así que tómala como un ejemplo y mide tu propio texto (ver la sección siguiente). Si un recuento sale inusualmente alto, prueba a normalizar a NFC con `unicodedata.normalize("NFC", text)`.

### Mito 6: «El conteo de tokens es exacto»

**Lo cierto:** Los contadores son muy útiles, pero no perfectos para prever una factura. Anthropic describe su cifra como una estimación y el número real puede diferir un poco.

**Evidencia:** La página de [conteo de tokens de Anthropic](https://platform.claude.com/docs/en/build-with-claude/token-counting) lo dice de forma directa. Usa el contador para planificar y los campos de uso que devuelve cada respuesta para saber la verdad.

## Compruébalo tú en cinco minutos

Instala con `pip install tiktoken` y ejecuta esto con tu propio texto. Solo cuenta codificaciones de OpenAI.

```python
import tiktoken

enc = tiktoken.get_encoding("o200k_base")  # o tiktoken.encoding_for_model("gpt-4o")
samples = {
    "en": "Where is the nearest train station?",
    "es": "¿Dónde queda la estación de tren más cercana?",   # cámbiala por tu propio texto
    "code": "def add(a, b):\n    return a + b",
}
for name, text in samples.items():
    print(name, len(text), "caracteres ->", len(enc.encode(text)), "tokens")
```

Cómo leerlo: compara los caracteres por token de cada muestra. Si la línea en español o la de código sale con menos caracteres por token que la inglesa, tus propios datos confirman el mito 5 para esa codificación. Para Claude o Gemini usa los endpoints de cada proveedor enlazados arriba. Ejecútalo con tus prompts reales, no con los nuestros.

## Cuánto cuesta de verdad un chat que crece

Un ejemplo con supuestos declarados. Pegas un informe de 3000 palabras, que son unos 4000 tokens según la regla práctica. Tu instrucción de 50 palabras son unos 70 tokens y el resumen de 200 palabras, unos 270. Ese primer turno envía unos 4070 tokens de entrada y recibe unos 270 de salida.

Si haces una pregunta de seguimiento en el mismo chat, muchas aplicaciones reenvían todo el intercambio anterior, así que el siguiente turno arranca por encima de 4300 tokens antes de que escribas una palabra. Abrir un chat nuevo, o trabajar con un resumen breve escrito por ti, evita esa repetición. Si envías siempre las mismas instrucciones largas, el [prompt caching](@guide:caching) puede abaratar la parte repetida. Las peticiones concretas (mira nuestros [hábitos para escribir prompts](@guide:prompts)) mantienen cortas ambas partes, y la [recuperación (RAG)](@guide:rag) envía solo los pasajes que importan en lugar del informe entero.

## Para ir más a fondo

**Cómo se cuenta de verdad.** La mayoría de los tokenizadores usan alguna variante de codificación por pares de bytes (BPE): las secuencias de caracteres frecuentes pasan a ser una sola entrada del vocabulario y las raras se parten. Por eso `agua` puede ser un token y un apellido poco común, varios.

**Coste de un chat largo (con supuestos).** Imagina un chat que empieza con un prompt del sistema de 1000 tokens y en el que cada turno añade 500 tokens (tu mensaje más la respuesta), sin caché. El turno *n* envía unos 1000 + 500 x (n - 1) tokens de entrada. (Esta simplificación ignora tu mensaje nuevo en el turno que se envía.) En 10 turnos te facturan unos 32.500 tokens de entrada, aunque el chat termine en unos 6000. El coste es `(entrada x precio_in + salida x precio_out) / 1000000`, con los precios por millón de tokens de la página de tu proveedor.

**Fallos típicos que conviene vigilar:**

- Estimar a partir del número de palabras en vietnamita, portugués, código o JSON.
- Olvidar la entrada oculta: definiciones de herramientas, prompts del sistema y documentos recuperados.
- Poner un límite de salida muy bajo y recibir la respuesta cortada a media frase.
- Reutilizar una estimación vieja después de que el proveedor cambió el tokenizador.

**Cuándo esto no se aplica:** Si usas una aplicación de chat de tarifa plana y nunca llegas a los límites, contar tokens no te compensa el tiempo. Además, la regla de los cuatro caracteres está pensada para el inglés; en otros idiomas, mide.

¿Quieres un recordatorio de una sola página? Descarga la [guía rápida gratuita de tokens](@res:tokens) que encontrarás más abajo y tenla junto al teclado.

## Ideas clave

- Un token es un trozo de texto, más o menos cuatro caracteres de inglés, nunca exactamente una palabra.
- Se cuentan la entrada y la salida, y normalmente se facturan ambas.
- El idioma, el código, el formato y el tokenizador del modelo cambian el recuento: usa un contador real cuando importe.
- Chats nuevos, prompts enfocados y caching son los ahorros más fáciles.

*Actualizado 2026-12-04: añadimos nuestra medición en vietnamita y quitamos una estimación sin fuente.*

## Fuentes

**Última verificación: 2026-12-04.**

- [OpenAI: What are tokens and how to count them](https://help.openai.com/en/articles/4936856-what-are-tokens-and-how-to-count-them)
- [OpenAI tiktoken en GitHub](https://github.com/openai/tiktoken)
- [Anthropic: Token counting](https://platform.claude.com/docs/en/build-with-claude/token-counting)
- [Anthropic: Context windows](https://platform.claude.com/docs/en/build-with-claude/context-windows)
- [Google Gemini API: Tokens](https://aistudio.google.com/docs/tokens)

## Preguntas frecuentes

### ¿Cuántos tokens hay en 1000 palabras?

En inglés corriente, entre 1300 y 1400 aproximadamente, aplicando la regla de tres cuartas partes de una palabra por token. En español u otros idiomas, y con código, las cifras pueden ser más altas: usa el contador de tu proveedor para un valor exacto.

### ¿Los espacios y los signos de puntuación cuentan como tokens?

Sí, forman parte del texto que procesa el tokenizador. Los espacios suelen ir unidos a la palabra siguiente, y los signos de puntuación a menudo son tokens independientes.

### ¿Las imágenes y los archivos también usan tokens?

La mayoría de los modelos actuales aceptan imágenes, PDF y otros archivos, y también los convierten en tokens. La cantidad depende del tipo y el tamaño del archivo y de las reglas del proveedor, así que consulta la documentación de tu modelo.

### ¿Por qué el mismo texto da recuentos distintos en herramientas distintas?

Cada familia de modelos tiene su propio tokenizador con su propio vocabulario. Vocabularios diferentes dividen el mismo texto de maneras distintas, por lo que los recuentos no coinciden.

### ¿Puedo ver el consumo de tokens en una aplicación de chat?

Algunas aplicaciones muestran el consumo o avisan cuando la conversación se alarga. Si la tuya no lo hace, estima con la regla de los cuatro caracteres o pega tu texto en un contador de tokens del proveedor.
