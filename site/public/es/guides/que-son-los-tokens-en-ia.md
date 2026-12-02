# Qué son los tokens en IA: guía simple y directa

> Qué son los tokens en IA: las unidades que los modelos leen, escriben y cobran. Aprende a estimarlos y a gastar menos tokens en tu día a día.

Si alguna vez has usado ChatGPT, Claude o Gemini, ya te has topado con la palabra **token**. Aparece en las páginas de precios, en los límites de uso y en mensajes de error como "maximum context length exceeded". Aun así, la mayoría de las explicaciones o la pasan por alto o la entierran bajo fórmulas matemáticas. En esta guía descubrirás **qué son los tokens en IA** con palabras claras, aprenderás a estimarlos sin ninguna herramienta y obtendrás hábitos prácticos que ahorran dinero y tiempo.

## ¿Qué es un token?

Un token es el trozo de texto más pequeño con el que trabaja un modelo de lenguaje. Antes de leer tu mensaje, un programa llamado **tokenizador** corta el texto en piezas. Esas piezas son los tokens. El modelo nunca ve letras ni frases completas como las ves tú. Recibe una secuencia de identificadores de token, que son simples números que apuntan a entradas de un vocabulario fijo.

Un token puede ser:

- una palabra completa y frecuente, como `de` o `agua`
- una parte de una palabra larga o poco común, como `in` + `creí` + `ble`
- un único carácter o un signo de puntuación
- un espacio unido a la palabra que viene después
- un fragmento de código, como `def` o `();`

La división exacta depende del tokenizador del modelo. Cada familia de modelos usa un tokenizador distinto, de modo que una misma frase puede producir recuentos diferentes en productos diferentes.

## Una forma rápida de estimar los tokens

Para una estimación aproximada no necesitas ningún programa. La [ayuda de OpenAI sobre tokens](https://help.openai.com/en/articles/4936856-what-are-tokens-and-how-to-count-them) ofrece una regla práctica para texto corriente en inglés: **un token equivale a unos cuatro caracteres, o a unas tres cuartas partes de una palabra**. En la práctica, eso significa:

| Texto | Tamaño aproximado en tokens |
| --- | --- |
| Una frase corta | de 15 a 25 |
| Un párrafo de unas 100 palabras | de 130 a 140 |
| Una página de unas 500 palabras | de 650 a 700 |
| Un artículo de 5000 palabras | de 6500 a 7000 |

Considera estas cifras como orientativas. El recuento real varía según el vocabulario, el formato y el idioma. Si necesitas un número exacto, usa el contador de tokens que ofrece tu proveedor. Anthropic ofrece un [endpoint de conteo de tokens](https://platform.claude.com/docs/en/build-with-claude/token-counting), OpenAI publica la biblioteca de código abierto [tiktoken](https://github.com/openai/tiktoken) y la API de Gemini tiene un [método para contar tokens](https://aistudio.google.com/docs/tokens).

## Por qué otros idiomas y el código suelen costar más

Los tokenizadores se construyen a partir de grandes colecciones de texto, y en ellas suele dominar el inglés. Por eso, muchas palabras inglesas ocupan un solo token, mientras que las palabras en español, portugués, alemán o vietnamita pueden dividirse en más piezas. Una misma idea expresada en dos idiomas puede consumir, por tanto, cantidades de tokens bastante distintas. La diferencia depende del tokenizador, así que no existe un multiplicador único en el que puedas confiar.

El código y los datos estructurados se comportan de manera parecida. La sangría, los corchetes, las comillas y los nombres largos de variables suman tokens. Un archivo JSON con muchos niveles de anidación y formato "bonito" puede pesar mucho más que la misma información escrita como una lista breve.

La lección práctica: **mide, no adivines**, sobre todo cuando trabajas en varios idiomas o pegas mucho código.

## Por qué importan los tokens

### 1. Los tokens fijan el precio

La mayoría de las API de IA cobran por token. Normalmente pagas una tarifa por los **tokens de entrada** (lo que envías) y otra, a menudo más alta, por los **tokens de salida** (lo que el modelo escribe como respuesta). Las suscripciones, como las de las aplicaciones de chat, esconden esto detrás de un precio mensual, pero igualmente limitan cuánto puedes usar, y esos límites están ligados al consumo de tokens.

### 2. Los tokens fijan el límite de memoria

Cada modelo tiene una **ventana de contexto**, el número máximo de tokens que puede manejar en una conversación. Tu mensaje, los mensajes anteriores, los archivos adjuntos y la respuesta del modelo cuentan para ese total. Cuando llegas al límite, la aplicación se niega a continuar, recorta los mensajes antiguos o los resume. Nuestra guía sobre la [ventana de contexto](https://aistepguide.com/es/guides/ventana-de-contexto-ia/) lo explica a fondo.

### 3. Los tokens influyen en la velocidad

Los modelos generan el texto token a token. Una respuesta más larga tarda más en llegar, y una entrada más larga tarda más en procesarse. Si quieres respuestas más rápidas, pide salidas más cortas.

### 4. Los tokens influyen en la calidad

Más tokens no siempre es mejor. Un prompt enorme y sin foco puede enterrar la instrucción importante. Darle al modelo exactamente lo que necesita, y nada más, suele mejorar la respuesta además de reducir el costo.

## Cómo gastar menos tokens

Estos hábitos funcionan con casi cualquier herramienta.

1. **Abre un chat nuevo para cada tema.** Una conversación larga se reenvía al modelo en cada turno, así que los mensajes viejos e irrelevantes siguen costándote.
2. **Sé específico con la salida.** "Resume en cinco viñetas" es más barato y más útil que una petición abierta.
3. **Pega solo lo necesario** (en nuestra guía de [cómo escribir prompts](https://aistepguide.com/es/guides/como-escribir-prompts/) verás cómo). En lugar de un documento entero, pega la sección relevante o pide al modelo que trabaje a partir de un resumen breve que hayas escrito tú.
4. **Elimina el relleno.** Las firmas de correo, los encabezados repetidos y los avisos legales largos añaden tokens sin aportar significado.
5. **Usa la estructura con criterio.** Una lista ordenada suele ser más ligera que largos párrafos de contexto, pero un JSON muy anidado puede pesar más que el texto plano.
6. **Reutiliza las instrucciones estables.** Si envías siempre las mismas instrucciones largas, investiga el [prompt caching](https://aistepguide.com/es/guides/prompt-caching-que-es/), que muchos proveedores ofrecen para abaratar el texto repetido.
7. **Elige el tamaño de modelo adecuado.** Los modelos pequeños cuestan menos por token y a menudo bastan para tareas simples como clasificar o dar formato.

## Malentendidos frecuentes

**"Un token es una palabra."** No es cierto. Las palabras cortas y comunes suelen ser un token, pero las palabras largas, los nombres propios y los números pueden ocupar varios.

**"Los tokens son solo lo que yo escribo."** Tampoco es cierto. Las instrucciones del sistema, los mensajes anteriores, los archivos subidos, los resultados de herramientas y la respuesta del modelo también cuentan.

**"Si la respuesta es corta, la factura es pequeña."** Algunos modelos gastan tokens adicionales en razonamiento interno antes de responder, y esos tokens de razonamiento pueden facturarse como salida. Consulta la documentación de tu proveedor para saber cómo funciona con el modelo que usas.

**"Todos los proveedores cuentan igual."** No es así. Comprueba siempre el contador del modelo concreto que utilizas.

## Un pequeño ejemplo práctico

Imagina que pegas un informe de 3000 palabras y pides un resumen. Con la regla práctica, el informe ronda los 4000 tokens. Añades una instrucción de 50 palabras, unos 70 tokens, y recibes un resumen de 200 palabras, unos 270 tokens. En ese único turno enviaste unos 4070 tokens de entrada y recibiste unos 270 de salida. Si ahora haces una pregunta de seguimiento en el mismo chat, muchas aplicaciones reenvían todo el intercambio anterior, de modo que el siguiente turno empieza con más de 4300 tokens antes de que hayas escrito una sola palabra. Por eso abrir un chat nuevo, o pedirle al modelo que trabaje a partir de un resumen breve, ahorra tanto.

## Para ir más a fondo

**Cómo se cuenta de verdad.** La mayoría de los tokenizadores usan alguna variante de codificación por pares de bytes (BPE): las secuencias de caracteres frecuentes pasan a ser una sola entrada del vocabulario y las raras se parten. Por eso `agua` puede ser un token y un apellido poco común, varios. Los vocabularios cambian entre generaciones de modelos. La documentación de Anthropic indica que Claude 4.7 y los modelos posteriores usan un tokenizador nuevo que produce aproximadamente un 30 % más de tokens para el mismo texto, así que vuelve a contar antes de reutilizar una estimación vieja para tu presupuesto (más en la [documentación de conteo de tokens](https://platform.claude.com/docs/en/build-with-claude/token-counting)).

**Cuéntalo tú mismo (solo codificaciones de OpenAI).** Instala con `pip install tiktoken` y ejecuta:

```python
import tiktoken

enc = tiktoken.get_encoding("o200k_base")  # mira el README de tiktoken para saber qué codificación usa tu modelo
samples = {
    "en": "Where is the nearest train station?",
    "es": "¿Dónde queda la estación de tren más cercana?",   # cámbiala por tu propio texto
    "code": "def add(a, b):\n    return a + b",
}
for name, text in samples.items():
    print(name, len(text), "caracteres ->", len(enc.encode(text)), "tokens")
```

Esto no cuenta tokens de Claude ni de Gemini; para ellos usa los endpoints de cada proveedor que enlazamos en las fuentes. Ejecútalo con tus prompts reales, no con nuestros ejemplos.

**Cálculo de costo (con supuestos explícitos).** Supón que un chat empieza con un prompt de sistema de 1000 tokens y que cada turno añade 500 tokens (tu mensaje más la respuesta), sin caché. El turno *n* envía unos 1000 + 500 x (n - 1) tokens de entrada. En 10 turnos te facturan unos 32500 tokens de entrada, aunque el chat termine en unos 6000 tokens. El costo es `(entrada x precio_in + salida x precio_out) / 1000000`, con los precios por millón de tokens de la página de precios de tu proveedor.

**Fallos típicos que conviene vigilar:**

- Estimar a partir del número de palabras en portugués, vietnamita, código o JSON, donde la proporción cambia.
- Olvidar la entrada oculta: definiciones de herramientas, prompts de sistema, documentos recuperados (por ejemplo con [RAG](https://aistepguide.com/es/guides/rag-ia-para-principiantes/)).
- Olvidar que los tokens de razonamiento pueden contar como salida.
- Poner un límite de salida muy bajo y recibir la respuesta cortada a mitad de frase.
- Tratar el conteo como exacto. Anthropic misma lo describe como una estimación.

**Cuándo este consejo NO aplica.** Si usas una aplicación de chat de tarifa plana y nunca llegas a los límites, contar tokens no te compensa el tiempo. Además, la regla de los cuatro caracteres está pensada para el inglés; en otros idiomas, mide.

## Ideas clave

- Un token es un trozo pequeño de texto, más o menos cuatro caracteres en inglés.
- La entrada y la salida se cuentan, y normalmente ambas se facturan.
- Las ventanas de contexto se miden en tokens, así que los tokens limitan cuánto puede "recordar" un modelo a la vez.
- El idioma, el código y el formato cambian el recuento, por lo que conviene usar un contador real cuando importa.
- Prompts breves y enfocados, chats nuevos y caching son los ahorros más fáciles.

¿Quieres un recordatorio de una sola página? Descarga la [guía rápida gratuita de tokens](https://aistepguide.com/es/resources/guia-rapida-tokens/) que encontrarás más abajo y tenla junto al teclado.

**Fuentes (revisadas el 2026-12-02)**

- [OpenAI: What are tokens and how to count them](https://help.openai.com/en/articles/4936856-what-are-tokens-and-how-to-count-them)
- [OpenAI tiktoken en GitHub](https://github.com/openai/tiktoken)
- [Anthropic: Token counting](https://platform.claude.com/docs/en/build-with-claude/token-counting)
- [Anthropic: Context windows](https://platform.claude.com/docs/en/build-with-claude/context-windows)
- [Google Gemini API: Tokens](https://aistudio.google.com/docs/tokens)

## Preguntas frecuentes

### ¿Cuántos tokens hay en 1000 palabras?

En inglés corriente, entre 1300 y 1400 tokens aproximadamente, aplicando la regla de tres cuartas partes de una palabra por token. Otros idiomas y el código pueden dar cifras más altas, así que usa el contador de tu proveedor para obtener un valor exacto.

### ¿Los espacios y los signos de puntuación cuentan como tokens?

Sí, forman parte del texto que procesa el tokenizador. Los espacios suelen ir unidos a la palabra siguiente, y los signos de puntuación a menudo son tokens independientes.

### ¿Las imágenes y los archivos también usan tokens?

La mayoría de los modelos actuales aceptan imágenes, PDF y otros archivos, y estos también se convierten en tokens. La cantidad depende del tipo y del tamaño del archivo y de las reglas del proveedor, así que consulta la documentación de tu modelo.

### ¿Por qué el mismo texto da recuentos distintos en herramientas distintas?

Cada familia de modelos tiene su propio tokenizador con su propio vocabulario. Vocabularios diferentes dividen el mismo texto de maneras distintas, por lo que los recuentos no coinciden.

### ¿Puedo ver el consumo de tokens en una aplicación de chat?

Algunas aplicaciones muestran el consumo o te avisan cuando la conversación se hace larga. Si la tuya no lo hace, estima con la regla de los cuatro caracteres o pega tu texto en un contador de tokens del proveedor.

---
AI Step Guide · https://aistepguide.com/es/guides/que-son-los-tokens-en-ia/
