---
id: clean-csv
title: Limpiar un CSV desordenado con IA y Python
description: Deja que la IA proponga las reglas de limpieza y que Python las aplique. Un script ejecutable que muestra las filas rechazadas y cuenta cada registro.
order: 223
category: workflows
tags: CSV|limpieza de datos|Python
tagkeys: csv|data-cleaning|python
flow: Copia el archivo original>Muestrea con cuidado>La IA propone reglas>Python las aplica>Cuadra los recuentos
glance: La IA=propone reglas|Python=las aplica siempre de la misma forma|Nunca=descartar o adivinar en silencio
anchors: limpiar un CSV desordenado|limpiar CSV con Python|limpieza de datos con IA|script para limpiar CSV
sources: Python: módulo csv|https://docs.python.org/3/library/csv.html;;RFC 4180: formato CSV|https://www.rfc-editor.org/rfc/rfc4180;;Python: códec utf-8-sig|https://docs.python.org/3/library/codecs.html#module-encodings.utf_8_sig;;OWASP: inyección CSV|https://community.owasp.org/attacks/CSV_Injection;;Python: unicodedata|https://docs.python.org/3/library/unicodedata.html
related: ai-for-excel, structured-output, faq-chatbot, prompts, safety
level: Intermedio
value: Un limpiador probado, solo con la biblioteca estándar, con reglas explícitas de fecha y decimales, informe de filas rechazadas, cuadre de registros y protección contra fórmulas.
format: mini-project
opening: answer-first
date: 2027-02-16
publish_at: 2027-02-16T11:00
verified: 2026-12-05
code_test: run
approved: 2026-12-05 owner standing rule 2026-12-04: web articles publish when QA passes; translation reviewed by a separate AI agent (owner decision 2026-12-05 relayed by coordinating session: no native review)
---

Para limpiar un CSV desordenado con IA y Python, no pegues el archivo entero en un chatbot y pidas una copia limpia. Enséñale los nombres de las columnas y unas pocas filas anonimizadas, pídele que **proponga reglas**, revisa tú esas reglas y deja que un script las aplique. El script trata la fila 5000 exactamente igual que la fila 5, conserva cada registro rechazado con su motivo y se puede volver a ejecutar el mes que viene. En este miniproyecto construyes ese script solo con la biblioteca estándar.

## El archivo desordenado y el objetivo

La muestra es una pequeña exportación de pedidos con los problemas habituales:

- una marca de orden de bytes al principio y puntos y coma en lugar de comas;
- dos estilos de fecha, y una fecha que no existe;
- espacios de más en los nombres;
- la misma categoría escrita de dos formas, además de una desconocida;
- el mismo pedido introducido dos veces, una fila corta y una celda que empieza por `=`.

El objetivo no es un archivo sin problemas. Es un archivo limpio **más** una lista de lo que no se pudo limpiar, donde buenos + rechazados + duplicados es igual al número de registros de entrada. Las líneas en blanco se ignoran.

## Paso 1: protege el original

Mantén el archivo original en solo lectura y escribe los resultados en un archivo nuevo. Si los datos contienen nombres, correos o datos de cuentas, sustitúyelos por valores inventados antes de enseñar nada a un asistente en línea, y sigue las normas de tu empresa. Consulta [usar la IA con seguridad](@guide:safety) y la [lista de uso seguro](@res:safety).

## Paso 2: pide a la IA reglas, no datos

```text
Estos son los nombres de las columnas y 8 filas inventadas de una exportación CSV.
Enumera todos los problemas de calidad de datos que veas.
Para cada uno, propón una regla: qué cambiar, qué rechazar y qué no puedes decidir.
No reescribas las filas. Pregúntame por el orden de la fecha y el separador decimal si tienes dudas.
```

La última frase importa. `05/12/2026` es el 5 de diciembre en una convención y el 12 de mayo en otra, y nada en ese único valor dice cuál. `1.250` puede ser mil doscientos cincuenta, o uno y un cuarto. Son datos sobre el sistema que exportó el archivo; averígualos, no dejes que nadie adivine. Lo mismo vale para las categorías: el asistente puede sugerir que dos grafías son un mismo grupo, y tú decides. Unos [mejores prompts](@guide:prompts) ayudan aquí, y si quieres recibir las reglas como datos, mira [JSON fiable desde un LLM](@guide:structured-output).

| Decisión | Quién la toma | Dónde vive |
| --- | --- | --- |
| Orden de la fecha, separador decimal | Tú, a partir del sistema de origen | `RULES` |
| Qué grafías son una sola categoría | La IA sugiere, tú apruebas | `RULES` |
| Qué cuenta como duplicado | Tú | el script |
| Aplicar las reglas | Python | el script |

## Paso 3: aplica las reglas en Python

El script necesita Python 3.9 o posterior. No usa red ni clave.

```python
import csv, io, re, unicodedata
from datetime import datetime
from decimal import Decimal

def tidy(value):
    return " ".join(unicodedata.normalize("NFC", value).split())

def read_rows(data, delimiter=None):
    text = data.decode("utf-8-sig")  # fails loudly if the file is not UTF-8
    if delimiter is None:
        first = text.split("\n", 1)[0]
        delimiter = max(",;\t", key=first.count)
    reader = csv.reader(io.StringIO(text, newline=""), delimiter=delimiter, strict=True)
    rows = [row for row in reader if any(cell.strip() for cell in row)]
    if not rows:
        raise ValueError("file is empty")
    header = [tidy(h).lower().replace(" ", "_") for h in rows[0]]
    if "" in header or len(set(header)) != len(header):
        raise ValueError(f"empty or repeated column name: {header}")
    return header, rows[1:]

def parse_date(value, formats):
    for fmt in formats:
        try:
            return datetime.strptime(value, fmt).date().isoformat()
        except ValueError:
            pass
    raise ValueError("unknown date")

def parse_amount(value, decimal_mark):
    group = "," if decimal_mark == "." else "."
    g, d = re.escape(group), re.escape(decimal_mark)
    if not re.fullmatch(rf"-?([1-9][0-9]{{0,2}}({g}[0-9]{{3}})+|[0-9]+)({d}[0-9]+)?", value):
        raise ValueError("unknown amount")
    return format(Decimal(value.replace(group, "").replace(decimal_mark, ".")), "f")

def clean(data, rules, delimiter=None):
    header, rows = read_rows(data, delimiter)
    missing = {rules["date"], rules["amount"], rules["category"]} - set(header)
    if missing:
        raise ValueError(f"missing columns: {sorted(missing)}")
    categories = {tidy(k).casefold(): v for k, v in rules["categories"].items()}
    good, rejected, seen, duplicates = [], [], set(), 0
    for number, row in enumerate(rows, 2):  # record number; the header is 1
        if len(row) != len(header):
            rejected.append((number, "wrong number of fields", row))
            continue
        record = {key: tidy(value) for key, value in zip(header, row)}
        try:
            record[rules["date"]] = parse_date(record[rules["date"]], rules["date_formats"])
            record[rules["amount"]] = parse_amount(record[rules["amount"]], rules["decimal_mark"])
            name = record[rules["category"]].casefold()
            record[rules["category"]] = categories[name]
        except KeyError:
            rejected.append((number, "unknown category", row))
            continue
        except ValueError as error:
            rejected.append((number, str(error), row))
            continue
        key = tuple(record.values())
        if key in seen:
            duplicates += 1
            continue
        seen.add(key)
        good.append(record)
    return header, good, rejected, duplicates

def safe_cell(value):
    """Mark text that a spreadsheet could run as a formula. Plain negative numbers stay."""
    if value.startswith(("=", "+", "-", "@", "\t", "\r", "\n", "＝", "＋", "－", "＠")):
        if not re.fullmatch(r"-[0-9]+(\.[0-9]+)?", value):
            return "'" + value
    return value

def to_csv(header, records):
    out = io.StringIO(newline="")
    writer = csv.writer(out)
    writer.writerow([safe_cell(h) for h in header])
    for record in records:
        writer.writerow([safe_cell(record[h]) for h in header])
    return out.getvalue()

RAW = ("\ufeffOrder Date;Customer;Category;Amount\r\n"
       "05/12/2026;  Ana   Silva ;Office;1.250,50\r\n"
       "2026-12-05;Ana Silva;office supplies;1250,50\r\n"
       "31/02/2026;Bo;office;10,00\r\n"
       "06/12/2026;=SUM(A1:A9);Travel;-20,00\r\n"
       "07/12/2026;Chi;gadgets;5,00\r\n"
       "08/12/2026;Dee;travel\r\n").encode("utf-8")

RULES = {
    "date": "order_date", "amount": "amount", "category": "category",
    "date_formats": ["%d/%m/%Y", "%Y-%m-%d"],
    "decimal_mark": ",",
    "categories": {"office": "Office", "office supplies": "Office", "travel": "Travel"},
}

header, good, rejected, duplicates = clean(RAW, RULES)
print(to_csv(header, good).replace("\r\n", "\n"), end="")
for number, reason, row in rejected:
    print("rejected record", number, reason)
print("duplicates removed:", duplicates)
assert len(good) + len(rejected) + duplicates == len(read_rows(RAW)[1])
assert (len(good), len(rejected), duplicates) == (2, 3, 1)

```

Guárdalo como `clean_csv.py` y ejecuta `python3 clean_csv.py`. Salida de la ejecución del 2026-12-05:

```text
order_date,customer,category,amount
2026-12-05,Ana Silva,Office,1250.50
2026-12-06,'=SUM(A1:A9),Travel,-20.00
rejected record 4 unknown date
rejected record 6 unknown category
rejected record 7 wrong number of fields
duplicates removed: 1
```

Entraron seis registros: dos salieron limpios, tres fueron rechazados y uno era un duplicado. El número de registro cuenta los registros no vacíos, con el encabezado como 1; puede diferir del número de línea en un editor si hay líneas en blanco o saltos de línea dentro de un campo.

## Paso 4: por qué el script se comporta así

**Lectura.** La [documentación de csv](https://docs.python.org/3/library/csv.html) de Python indica abrir los archivos con `newline=''` para que los saltos de línea dentro de campos entre comillas se lean bien; el script hace lo equivalente con `io.StringIO`. El [códec `utf-8-sig`](https://docs.python.org/3/library/codecs.html#module-encodings.utf_8_sig) elimina una marca de orden de bytes inicial, que de otro modo quedaría pegada al nombre de la primera columna. Un archivo en otra codificación produce un error; averigua la codificación real y cambia esa línea.

**Delimitador.** El script cuenta comas, puntos y coma y tabuladores en la primera línea. Es una suposición sencilla que falla si un encabezado contiene los otros caracteres, así que pasa `delimiter=` cuando lo sepas. La biblioteca estándar también tiene `csv.Sniffer`, que es a su vez una heurística.

**Estructura.** [RFC 4180](https://www.rfc-editor.org/rfc/rfc4180), una descripción informativa más que un estándar, dice que cada línea debería tener el mismo número de campos y que los espacios forman parte del campo. Los archivos reales varían. El script rechaza un registro con un número de campos erróneo en lugar de rellenarlo, porque el valor que falta puede estar en medio. `strict=True` hace que una entrada mal entrecomillada produzca un error.

**Valores.** El texto se normaliza a NFC, como describe la [página de unicodedata](https://docs.python.org/3/library/unicodedata.html), y las series de espacios en blanco, incluidos los saltos de línea dentro de un campo, se convierten en un solo espacio. Cambia `tidy` si tienes notas en las que los saltos de línea importan. Los importes usan `Decimal` y un patrón estricto, de modo que `1,2,3` se rechaza en vez de leerse como 123, y también `0.500` cuando el punto es el separador de millares. Un valor como `1.250` sigue dependiendo de tu ajuste `decimal_mark`, así que ese ajuste tiene que ser correcto.

**Duplicados.** Las filas son duplicadas solo cuando coinciden todas las columnas ya limpias. Dos compras reales con valores idénticos también se fusionarían, así que incluye un ID de pedido en la exportación si puedes.

**Fórmulas.** Una hoja de cálculo puede ejecutar una celda como `=SUM(A1:A9)`. La [página de OWASP sobre inyección CSV](https://community.owasp.org/attacks/CSV_Injection) enumera los primeros caracteres de riesgo. El script añade un apóstrofo inicial, pero OWASP advierte de que Excel puede quitar esa protección tras guardar y reabrir, y de que ningún método sirve para todos los programas. Trata los archivos de desconocidos como no fiables.

## Paso 5: ejecútalo con tu propio archivo

Sustituye la muestra `RAW` por `open("orders.csv", "rb").read()`, edita `RULES`, borra el último `assert`, que solo coincide con los recuentos de la muestra, y escribe el resultado:

```text
with open("orders_clean.csv", "w", newline="", encoding="utf-8-sig") as f:
    f.write(to_csv(header, good))
```

Después, cuadra las cifras. Cuenta los registros, compara un total que conozcas del sistema de origen y abre diez filas limpias al azar junto a las originales. Lee cada registro rechazado. Si muchos comparten un motivo, falta una regla; añádela y ejecuta de nuevo todo el archivo. No edites la salida a mano.

## Para ir más a fondo: archivos grandes y ejecuciones repetidas

Esta versión mantiene todo el archivo en memoria, lo que está bien para exportaciones modestas. Para las grandes, lee y escribe registro a registro y guarda solo un conjunto de claves para detectar duplicados. Bibliotecas como pandas ofrecen más herramientas, a costa de una dependencia y de una inferencia de tipos que tienes que controlar.

Guarda las reglas y un pequeño archivo de pruebas junto al script. Cuando aparezca un nuevo tipo de desorden, añade primero una fila al archivo de pruebas y luego cambia la regla. Si el trabajo vive en una hoja de cálculo y el problema es una fórmula y no la importación, usa nuestra guía de [IA para Excel](@guide:ai-for-excel). Las reglas sugeridas por la IA pueden estar equivocadas con total seguridad, como otras [alucinaciones](@guide:hallucination); la [lista de verificación de datos](@res:hallucination) es un hábito útil.

## Preguntas frecuentes

### ¿Puedo simplemente subir el CSV a una herramienta de IA y pedirle que lo limpie?

Con un archivo diminuto y no sensible puedes probar, pero debes verificar cada fila. Un script hace que los cambios se puedan inspeccionar y repetir.

### ¿Por qué no borrar las filas malas automáticamente?

Una fila rechazada puede ser un pedido real con una errata. Consérvala con su motivo para que alguien pueda corregirla en el origen.

### ¿Cómo limpio fechas en formatos mezclados?

Enumera, en orden, los formatos que sabes que produce el origen. Nunca añadas a la vez día primero y mes primero para el mismo patrón: los valores ambiguos se leerían con el que aparezca antes.

### ¿El script cambia mi archivo original?

No. La muestra lee bytes de una cadena, y la versión con archivo solo lee la entrada. Escribe en un archivo con otro nombre.
