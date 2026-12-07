---
id: ai-translation
title: Traducir documentos con IA sin perder la terminología
description: Fija primero un glosario, traduce por secciones adjuntándolo y comprueba términos y números con código. Incluye un verificador ejecutable sin conexión.
order: 222
category: workflows
tags: traducción con IA|glosario|documentos
tagkeys: ai-translation|glossary|documents
flow: Extraer el texto>Acordar un glosario>Traducir por secciones>Comprobar con código>Revisión humana
glance: Herramienta clave=un glosario aprobado|Comprobar=términos, números, marcadores|Aún hace falta=un lector del idioma de destino
anchors: traducir documentos con IA|glosario para traducción con IA|terminología consistente en traducción|traducción de documentos con IA
sources: DeepL API: glosarios|https://developers.deepl.com/api-reference/multilingual-glossaries;;Google Cloud Translation: glosarios|https://docs.cloud.google.com/translate/docs/advanced/glossary;;Claude: buenas prácticas de prompts|https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices;;Python: unicodedata|https://docs.python.org/3/library/unicodedata.html
related: prompts, ai-summarize-documents, hallucination, safety
level: Principiante
value: Una rutina que empieza por el glosario y un verificador probado (biblioteca estándar) que maneja términos solapados e informa de términos ausentes, números cambiados y marcadores perdidos.
format: mistakes
opening: mistake
date: 2027-02-15
publish_at: 2027-02-15T11:00
verified: 2026-12-05
code_test: run
approved: 2026-12-05 owner standing rule 2026-12-04: web articles publish when QA passes; translation reviewed by a separate AI agent (owner decision 2026-12-05 relayed by coordinating session: no native review)
---

El error más habitual es pegar un documento largo en una ventana de chat y pedir una traducción sin lista de palabras. Para **traducir documentos con IA** y mantener la terminología consistente, haz cuatro cosas: acuerda un glosario antes de empezar, envía el glosario pertinente con cada sección, comprueba con código los términos y los números de la salida y pide a alguien que lea el idioma de destino que la revise. El glosario es la parte que la gente se salta, y es la que evita que una función del producto aparezca con tres nombres.

## Error 1: empezar sin glosario

Un modelo elige cada vez una palabra razonable. Razonable no es lo mismo que idéntica, sobre todo cuando el documento se traduce en varias peticiones. Anota los términos que no deben variar:

- nombres de productos, funciones y menús, incluidos los que se quedan en el idioma original;
- cargos y roles, como «propietario» frente a «administrador»;
- palabras legales, médicas o técnicas con un equivalente acordado en tu organización;
- palabras ambiguas, con el significado que quieres.

Bastan dos columnas: término de origen y término de destino. Guarda el archivo como CSV para que lo lean tanto personas como programas. Puedes pedir a un modelo que proponga términos candidatos a partir del original, pero una persona que conozca el campo debe aprobar cada línea. Una entrada errónea del glosario se repite fielmente en todas partes.

El ejemplo siguiente va de inglés a francés:

| Término de origen | Francés aprobado | Nota |
| --- | --- | --- |
| workspace | espace de travail | El área compartida, no un escritorio |
| billing account | compte de facturation | No abreviar como «compte» |
| workspace owner | propriétaire de l'espace de travail | Un rol con permisos adicionales |

## Error 2: enviar una petición enorme o frases sueltas

Una petición enorme es difícil de comprobar y puede toparse con un límite de salida; mira [qué son los tokens](@guide:tokens) y [cómo funciona la ventana de contexto](@guide:context). Las frases sueltas pierden el contexto que decide qué significa «it» o «charge». Divide por título o por sección, conserva los saltos de párrafo y numera los archivos.

Un prompt que puedes adaptar:

```text
<glossary>
workspace => espace de travail
billing account => compte de facturation
</glossary>
<document>
[una sección del original]
</document>
Traduce el documento al francés para clientes empresariales.
Usa el término de destino del glosario para cada término de origen, ajustando solo la gramática, como la concordancia.
Mantén sin cambios de significado los saltos de párrafo, los números, las fechas y el texto entre {llaves}.
Si una frase es ambigua o falta un término en el glosario, indícalo después de la traducción.
```

La [guía de prompts de Anthropic](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices) recomienda etiquetas de estilo XML para separar las instrucciones de la entrada, colocar los documentos largos cerca del principio y explicar el motivo de cada instrucción. Hay más en [cómo escribir prompts](@guide:prompts). Si llamas a un modelo por API, pon las reglas permanentes en un [prompt del sistema](@guide:system-prompts).

## Error 3: suponer que el glosario de la herramienta se comporta como crees

Los servicios de traducción dedicados tienen funciones de glosario, con reglas que conviene leer antes. Estos puntos figuraban en las páginas oficiales el 2026-12-05.

| Servicio | Lo que dice su página |
| --- | --- |
| [DeepL API](https://developers.deepl.com/api-reference/multilingual-glossaries) | Un glosario contiene diccionarios, uno por par de idiomas, y se selecciona con `glossary_id`. La traducción de documentos con glosario requiere `source_lang`. Tamaño máximo 10 MiB; el tailandés no admite glosarios. |
| [Google Cloud Translation](https://docs.cloud.google.com/translate/docs/advanced/glossary) | Por defecto la coincidencia distingue mayúsculas y minúsculas, y se puede desactivar. Un glosario CSV o TSV unidireccional tiene dos columnas y ninguna fila de encabezado. Se ignoran los términos de más de 1024 bytes y ciertas palabras vacías (stopwords). |

Son API para desarrolladores. Una app o web de consumo de la misma empresa puede ofrecer funciones distintas, así que consulta la ayuda del producto que de verdad usas. Los planes, precios e idiomas admitidos cambian.

## Error 4: comprobar solo leyéndolo de corrido

Una traducción fluida puede aun así saltarse una frase, convertir 30 días en 60 o intercambiar el nombre de un rol. Un script no puede juzgar el estilo, pero sí comparar cosas contables. El siguiente necesita solo Python 3.9 o posterior, sin red ni clave. Hace esto:

1. carga un glosario de dos columnas y rechaza duplicados o celdas vacías;
2. cuenta primero los términos más largos, para que «workspace» dentro de «workspace owner» no se cuente dos veces;
3. compara números y `{placeholders}`;
4. comprueba párrafo por párrafo, tras confirmar que coincide el número de párrafos.

El texto se normaliza primero, porque una letra acentuada puede almacenarse como un solo carácter o como letra más una marca; la [página de unicodedata de Python](https://docs.python.org/3/library/unicodedata.html) explica la forma NFC usada aquí.

```python
import csv, io, re, unicodedata
from collections import Counter

def norm(text):
    return unicodedata.normalize("NFC", text).casefold()

def load_glossary(csv_text):
    terms = {}
    for row in csv.reader(io.StringIO(csv_text.lstrip("\ufeff")), strict=True):
        if not row:
            continue
        if len(row) != 2 or not row[0].strip() or not row[1].strip():
            raise ValueError(f"bad glossary row: {row}")
        source, target = norm(row[0].strip()), row[1].strip()
        if source in terms:
            raise ValueError(f"term listed twice: {row[0]}")
        terms[source] = target
    return terms

def find(term, text):
    pattern = r"(?<!\w)" + re.escape(norm(term)) + r"(?!\w)"
    return [m.span() for m in re.finditer(pattern, text)]

def count_terms(terms, text):
    """Count longest terms first, so a short term inside a long one is not counted again."""
    text, counts = norm(text), {}
    for term in sorted(terms, key=lambda t: len(norm(t)), reverse=True):
        spans = find(term, text)
        counts[term] = len(spans)
        for start, end in reversed(spans):
            text = text[:start] + "|" * (end - start) + text[end:]
    return counts

def numbers(text):
    return Counter(re.sub(r"[.,]", "", n) for n in re.findall(r"[0-9]+(?:[.,][0-9]+)*", text))

def check(glossary, source, target):
    problems = []
    if not target.strip():
        return ["empty translation"]
    wanted = count_terms(glossary, source)
    found = count_terms({norm(v) for v in glossary.values()}, target)
    need = Counter()
    for term, n in wanted.items():
        need[norm(glossary[term])] += n
    for translated, n in need.items():
        if found[translated] < n:
            problems.append(f"term '{translated}': expected {n}, found {found[translated]}")
    if numbers(source) != numbers(target):
        problems.append("numbers differ")
    if Counter(re.findall(r"\{[^{}]*\}", source)) != Counter(re.findall(r"\{[^{}]*\}", target)):
        problems.append("placeholders differ")
    return problems

def check_document(glossary, source_doc, target_doc):
    split = lambda doc: [p.strip() for p in re.split(r"\n\s*\n", doc) if p.strip()]
    source, target = split(source_doc), split(target_doc)
    if not source:
        return ["empty source"]
    if len(source) != len(target):
        return [f"paragraph count: source {len(source)}, translation {len(target)}"]
    return [f"paragraph {i}: {p}" for i, (s, t) in enumerate(zip(source, target), 1) for p in check(glossary, s, t)]

GLOSSARY = """workspace,espace de travail
billing account,compte de facturation
workspace owner,propriétaire de l'espace de travail"""
SOURCE = """Each workspace has one billing account.

The workspace owner can export {count} invoices within 30 days."""
GOOD = """Chaque espace de travail dispose d'un compte de facturation.

Le propriétaire de l'espace de travail peut exporter {count} factures sous 30 jours."""
BAD = """Chaque espace de travail dispose d'un compte client.

L'administrateur peut exporter {count} factures sous 60 jours."""

terms = load_glossary(GLOSSARY)
print("good:", check_document(terms, SOURCE, GOOD))
for line in check_document(terms, SOURCE, BAD):
    print("bad:", line)
assert check_document(terms, SOURCE, GOOD) == []
assert len(check_document(terms, SOURCE, BAD)) == 3

```

Guárdalo como `check_terms.py` y ejecuta `python3 check_terms.py`. Salida de la ejecución del 2026-12-05:

```text
good: []
bad: paragraph 1: term 'compte de facturation': expected 1, found 0
bad: paragraph 2: term 'propriétaire de l'espace de travail': expected 1, found 0
bad: paragraph 2: numbers differ
```

Para usarlo con tus archivos, sustituye las tres cadenas de ejemplo por el contenido de tu glosario, la sección de origen y la sección traducida, y elimina las dos líneas `assert`, que solo prueban la muestra.

### Lo que el script no detecta

Compara formas exactas de las palabras. Los plurales, las desinencias de caso y otras flexiones se notificarán como ausentes aunque sean correctas, así que lista las formas que esperas o trata el informe como una lista de cosas a revisar. No funciona con idiomas escritos sin espacios entre palabras, como el japonés, el chino o el tailandés. La comparación de números ignora puntos y comas para que 1,000.5 y 1.000,5 coincidan, lo que también significa que 1.5 y 15 parecen iguales. Los números escritos con letras, las unidades convertidas y las fechas reformateadas necesitan una persona.

## Error 5: saltarse la revisión humana y la cuestión de la privacidad

Pide al revisor que mire donde los errores cuestan más: negaciones, importes, plazos, obligaciones («may» frente a «must»), nombres y títulos. Pedir al modelo que traduzca el resultado de vuelta puede sacar a la luz un «no» perdido, pero una retrotraducción que se lee bien no demuestra que la traducción sea correcta. Los modelos también pueden añadir o suavizar contenido, el problema descrito en las [alucinaciones de la IA](@guide:hallucination). Nuestra [lista de verificación de datos](@res:hallucination) sirve para esta pasada.

Antes de subir nada, pregunta si el documento puede salir de tu organización. Contratos, expedientes de RR. HH. e información de pacientes a menudo no pueden. Mira [usar la IA con seguridad](@guide:safety) y ten a mano la [lista de uso seguro](@res:safety).

Si tu original es un escaneado, [convierte la imagen en texto](@guide:ocr-text) y corrige primero ese texto. Si solo necesitas la idea general y no una traducción, [resumir el documento](@guide:ai-summarize-documents) es una tarea distinta y más pequeña.

## Para ir más a fondo: mantener la consistencia entre versiones

Trata el glosario como código fuente. Ponle versión, registra quién aprobó cada cambio y guarda qué versión se usó en cada archivo traducido. Cuando se revise el documento original, traduce solo las secciones cambiadas, pero ejecuta el verificador sobre el documento completo para comparar las secciones antiguas con el glosario nuevo.

Cuando haya muchos archivos, envía solo las líneas del glosario cuyo término de origen aparece en la sección actual. Así las peticiones son cortas y el revisor ve más fácilmente qué reglas se aplicaron. Conserva un par de traducción aprobado de unos pocos párrafos difíciles y vuelve a ejecutarlos cuando cambies de modelo o de prompt, como se describe en la [evaluación de respuestas de IA](@guide:llm-eval).

Cuándo no basta este enfoque: las traducciones certificadas, juradas o reguladas tienen sus propios requisitos, y un borrador de IA no los cumple por sí solo. Pregunta al organismo receptor qué acepta.

## Preguntas frecuentes

### ¿Puede la IA traducir un PDF entero y mantener el diseño?

Algunos servicios traducen directamente archivos de documentos, pero el resultado depende del formato y del producto. Revisa unas páginas con tablas, notas al pie y encabezados antes de confiar en ello, y compara los números con el original.

### ¿Qué tamaño debe tener mi glosario?

Empieza por los términos que causarían confusión real si variaran. Una lista corta, aprobada y mantenida por personas es más útil que una larga que nadie ha comprobado.

### ¿Por qué el modelo ignora un término del glosario?

El glosario puede estar enterrado en un prompt largo, el término puede aparecer en otra forma gramatical o dos entradas pueden contradecirse. Envía menos entradas y pertinentes, indica que son obligatorias y comprueba la salida con código.

### ¿Es mejor un chatbot general o un servicio de traducción?

Depende del par de idiomas y del texto. Traduce la misma página representativa con ambos y pide a un lector del idioma de destino que las compare sin saber cuál es cuál.
