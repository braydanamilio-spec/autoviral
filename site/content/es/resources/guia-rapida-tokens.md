---
id: tokens
title: Guía rápida de tokens (para imprimir)
description: Una página con reglas prácticas sobre tokens, una tabla de tamaños y una lista de 10 puntos para gastar menos tokens.
date: 2026-11-18
---

## Qué es un token

- Un token es un trozo de texto: una palabra, parte de una palabra, un signo de puntuación o un fragmento de código.
- Se cuentan tanto los tokens de entrada (lo que envías) como los de salida (lo que escribe el modelo).
- Ventana de contexto = el máximo de tokens que un modelo puede manejar en una conversación, sumando entrada y salida.

## Reglas prácticas (texto en inglés)

| Elemento | Tokens aproximados |
| --- | --- |
| 1 token | unos 4 caracteres o 0,75 palabras |
| 100 palabras | de 130 a 140 |
| 1 página (500 palabras) | de 650 a 700 |
| 1000 palabras | de 1300 a 1400 |

Otros idiomas, el código y los datos con mucho formato suelen necesitar más. Para obtener cifras exactas, usa el contador de tokens de tu proveedor.

## Lista para ahorrar

- [ ] Abro un chat nuevo cuando cambia el tema.
- [ ] Pido un formato y una extensión de salida concretos.
- [ ] Pego solo la parte relevante de un documento.
- [ ] Quité firmas, encabezados repetidos y texto de relleno.
- [ ] Sustituí explicaciones largas por una lista breve de viñetas.
- [ ] Reutilizo instrucciones estables con prompt caching cuando mi proveedor lo admite.
- [ ] Uso un modelo más pequeño para tareas simples.
- [ ] Comprobé el recuento real de tokens en los trabajos importantes o costosos.
- [ ] Sé que el razonamiento y los resultados de herramientas pueden añadir tokens.
- [ ] Pedí al modelo que resumiera los hilos largos antes de continuar.

## Recuerda

Menos tokens, pero mejores: un prompt enfocado suele costar menos y dar una respuesta mejor.
