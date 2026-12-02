---
id: caching
title: Checklist de prompt caching (para imprimir)
description: Una lista previa al lanzamiento para estructurar prompts de modo que el texto repetido se reutilice y tus costos de IA se mantengan bajos.
date: 2026-11-20
---

## ¿Es el caching adecuado para este prompt?

- [ ] El mismo texto largo (instrucciones, documentos, ejemplos) se envía muchas veces.
- [ ] Las solicitudes llegan con la frecuencia suficiente para reutilizar la caché antes de que caduque.
- [ ] El prompt supera la longitud mínima almacenable en caché del proveedor.

Si las tres condiciones se cumplen, es probable que el caching ayude.

## Estructura

- [ ] El contenido estable va primero: instrucciones, material de referencia, ejemplos.
- [ ] El contenido cambiante va al final: la pregunta actual del usuario.
- [ ] No hay marcas de tiempo, nombres de usuario ni ID aleatorios cerca del principio.
- [ ] Las herramientas, los ejemplos y los documentos siempre están en el mismo orden.
- [ ] Evito pequeñas ediciones de redacción en la parte estable.

## Verificación

- [ ] Leí el informe de uso: escritura en caché, lectura de caché y tokens de entrada normales.
- [ ] Las lecturas de caché son mayores que cero a partir de la segunda solicitud.
- [ ] Si las lecturas son cero, comparo dos prompts consecutivos para encontrar la primera diferencia.

## Imagen del prefijo

```
[ estable ]   instrucciones del sistema
[ estable ]   documentos de referencia
[ estable ]   ejemplos
[ cambiante ] pregunta actual   <- solo esta parte es nueva
```

## Recordatorios

- Los precios, las longitudes mínimas y las duraciones cambian. Consulta la documentación actual de tu proveedor.
- El caching no cambia las respuestas. Cambia cómo se procesa y se factura la entrada repetida.
