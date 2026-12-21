---
title: Cómo usar rutinas con tu agente de IA
features: [mcp-routines]
description: >-
  Pide a tu agente de IA tareas de varios pasos para que las haga de una vez, y
  guárdalas como rutinas para repetirlas cambiando solo los datos.
tags:
  - Primeros pasos
  - Agente de IA
  - MCP
  - Rutinas
  - Etendo
---

# Cómo usar rutinas con tu agente de IA

Si trabajas con Etendo desde un agente de IA (Claude, Codex u otro cliente conectado al MCP de Etendo), puedes pedirle tareas de varios pasos y que las haga de una vez. Y las tareas que repites, como dar de alta un cliente con su dirección, puedes guardarlas como **rutinas** para volver a ejecutarlas cambiando solo los datos.

No hay ningún menú: todo se le pide al agente en lenguaje normal.

## Antes de empezar

- Tu agente tiene que estar conectado al MCP de Etendo. Si todavía no lo está, sigue [Cómo conectar tu agente de IA a Etendo](../../sistema/conexiones/como-conectar-tu-agente-de-ia/como-conectar-tu-agente-de-ia.md).
- Las rutinas solo están disponibles si conectaste Etendo con la URL del MCP (`https://app.etendo.ai/mcp`), como conector personalizado o servidor MCP. **No están disponibles en el conector oficial de Etendo de Claude ni en el de ChatGPT.** Si usas uno de esos conectores, añade además Etendo como conector personalizado con la URL del MCP.
- Si no encuentra las rutinas, vuelve a conectar Etendo en tu agente y abre una conversación nueva: los agentes guardan la lista de herramientas de la última vez que se conectaron. Para comprobarlo, pregúntale: «¿Tienes la herramienta de rutinas de Etendo (etendo_routine)?».

## Hacer una tarea de varios pasos de una vez

1. Pídele la tarea completa en un solo mensaje. Por ejemplo:

    > Crea el cliente «Prueba Rutinas» con dirección en Calle Mayor 1, Madrid, y hazle una factura de venta de 1 unidad de cualquier producto. Hazlo todo en una sola rutina.

2. El agente ejecuta los pasos en orden y te dice qué creó.

También puede repetir un paso para cada elemento de una lista o hacerlo solo si se cumple una condición:

> Busca los pedidos de venta en borrador del cliente «Prueba Rutinas» y, para cada uno, dime sus líneas y su total.

> Busca el cliente «Prueba Rutinas»; si no existe, créalo, y después hazle un presupuesto de una unidad de cualquier producto.

## Confirmar antes de completar un documento

Completar, contabilizar o anular un documento no se puede deshacer. Por eso, cuando la tarea incluye alguno de esos pasos, el agente primero te enseña el plan (qué va a hacer y en qué orden) y no hace nada hasta que le confirmas.

1. Revisa el plan que te enseña.
2. Si está bien, dile «adelante». Si no, dile qué cambiar.

Te lo pide cada vez, también al ejecutar una rutina guardada.

## Guardar una tarea como rutina

1. Cuando una tarea haya salido bien, pídele que la guarde y dile qué datos cambiarán cada vez:

    > Guarda lo que acabas de hacer como la rutina «cliente-con-factura», con el nombre del cliente y la ciudad como datos que te daré cada vez.

2. Para ejecutarla, dale el nombre y los datos nuevos:

    > Ejecuta la rutina «cliente-con-factura» para el cliente «Acme» en Sevilla.

## Gestionar tus rutinas

- **Ver tus rutinas:** «¿Qué rutinas tengo?».
- **Ver los pasos de una:** «Enséñame los pasos de cliente-con-factura».
- **Cambiarla:** «Cambia cliente-con-factura para que además complete la factura». Se guarda como una versión nueva.
- **Borrarla:** «Borra la rutina cliente-con-factura».

Tus rutinas son solo tuyas: nadie más las ve ni las puede ejecutar.

## Ten en cuenta

- **Los pasos se guardan uno a uno.** Si un paso falla, la tarea se detiene, pero los pasos anteriores quedan hechos. El agente te dice cuáles.
- **Trabaja con datos de prueba** las primeras veces: las rutinas crean y cambian registros reales.
- **Límites:** una tarea tiene como máximo 20 pasos, 100 elementos por lista y 100 llamadas en total. Para crear muchos registros del mismo tipo, pídele una carga en lote.
- **Permisos:** cada paso se hace con los permisos de tu usuario. Si no puedes hacer algo desde la pantalla, la rutina tampoco.
