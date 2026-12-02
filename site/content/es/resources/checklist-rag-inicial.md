---
id: rag
title: Checklist inicial de RAG (para imprimir)
description: Una lista paso a paso para planificar, construir y probar tu primer proyecto de generación aumentada por recuperación (RAG).
date: 2026-11-22
---

## Decide

- [ ] El material es demasiado grande para pegarlo en cada prompt.
- [ ] Elegí un caso de uso pequeño y real (por ejemplo, unas preguntas frecuentes o un manual).
- [ ] Sé quién puede ver cada documento (reglas de acceso).

## Prepara el conocimiento

- [ ] Documentos reunidos y limpios (sin menús ni duplicados).
- [ ] Divididos en fragmentos por títulos y párrafos, con un pequeño solapamiento.
- [ ] Cada fragmento conserva su título y su fuente para poder citarlo.
- [ ] Embeddings creados con un único modelo de embeddings, usado tanto para los fragmentos como para las preguntas.
- [ ] Fragmentos y embeddings guardados en un índice (almacén vectorial o base de datos con búsqueda vectorial).

## Responde

- [ ] La pregunta se convierte en embedding con el mismo modelo.
- [ ] Se recuperan los 3 a 5 mejores fragmentos (prueba la búsqueda híbrida para términos exactos).
- [ ] El prompt dice: responde solo con los pasajes, cita [n], avisa si no lo encuentras.

## Prueba

- [ ] 20 preguntas de prueba con respuestas conocidas y páginas de origen.
- [ ] Cada resultado marcado como correcto, parcialmente correcto o incorrecto.
- [ ] En cada fallo anoté si fue un problema de recuperación o de generación.
- [ ] Cambio una sola cosa a la vez: tamaño de fragmentos, búsqueda híbrida, re-ranking, prompt.

## Lanzamiento

- [ ] Los usuarios pueden ver las fuentes.
- [ ] Hay una forma de reportar una respuesta errónea.
- [ ] Las versiones antiguas de los documentos están eliminadas o etiquetadas.
- [ ] Revisé las políticas de privacidad de todos los proveedores implicados.

## Prompt para el paso de generación

```
Responde a la pregunta usando solo los pasajes de abajo.
Si los pasajes no contienen la respuesta, di que no la encontraste.
Después de cada afirmación, cita el número del pasaje así: [2].
```
