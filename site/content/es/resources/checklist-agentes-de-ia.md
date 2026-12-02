---
id: agents
title: Checklist de diseño de agentes de IA (para imprimir)
description: Una lista para elegir entre un flujo de trabajo y un agente, y para lanzar un primer agente de IA de forma segura.
date: 2026-11-23
---

## ¿Necesito un agente?

- [ ] Un solo prompt no puede hacer el trabajo.
- [ ] Los pasos dependen de lo que se encuentre por el camino (si no, uso un flujo de trabajo fijo).
- [ ] El resultado puede comprobarse mediante pruebas, reglas o una persona.

## Define el trabajo

- [ ] Un objetivo acotado con una meta clara.
- [ ] Instrucciones escritas: objetivo, herramientas permitidas, qué hacer ante la duda.
- [ ] Una regla para saber cuándo detenerse y preguntar a una persona.

## Herramientas

- [ ] Empiezo con herramientas de solo lectura: buscar, leer, listar.
- [ ] Cada herramienta tiene un nombre y una descripción claros y una acción pequeña y enfocada.
- [ ] Los mensajes de error explican qué probar a continuación.
- [ ] Las herramientas de escribir, enviar y borrar se añaden al final, si es que se añaden.

## Límites y seguridad

- [ ] Número máximo de pasos, presupuesto de tokens y tiempo límite definidos.
- [ ] Aprobación humana para todo lo irreversible o costoso.
- [ ] El texto de páginas web y correos se trata como datos, no como instrucciones.
- [ ] Acceso mínimo a archivos, cuentas y secretos.
- [ ] Registro completo de las llamadas a herramientas y sus resultados.

## Prueba y mejora

- [ ] De 10 a 20 ejemplos reales con resultados esperados.
- [ ] Sigo la tasa de éxito, el costo por ejecución y los tipos de fallo.
- [ ] Mejoro las herramientas y las instrucciones antes de elegir un modelo más grande.

## Bucle

```
objetivo -> el modelo decide -> la herramienta se ejecuta -> el resultado vuelve al modelo -> se repite hasta terminar
```
