---
title: ¿Qué es el MCP de Etendo?
description: >-
  Conoce el MCP de Etendo: la conexión que permite a tu agente de IA (Claude,
  ChatGPT, Cursor y otros) consultar y gestionar los datos de tu cuenta de
  Etendo con tus mismos permisos.
tags:
  - Conexiones
  - MCP
  - Inteligencia artificial
  - Sistema
  - Etendo
---

# ¿Qué es el MCP de Etendo?

El **MCP de Etendo** es la conexión que permite que un agente de inteligencia artificial (por ejemplo Claude, ChatGPT, Cursor o VS Code con Copilot) trabaje con los datos de tu cuenta de Etendo. Una vez conectado, puedes pedirle en lenguaje natural cosas como *"¿qué facturas de venta tengo pendientes de cobro?"* o *"crea un presupuesto para el cliente Acme con 10 unidades del producto X"*, y el agente lo hace directamente en Etendo.

MCP son las siglas de *Model Context Protocol*, un estándar abierto que usan los principales asistentes de IA para conectarse con aplicaciones externas. Como Etendo lo implementa, no necesitas instalar nada en tu cuenta: solo añadir Etendo como conector en tu aplicación de IA.

```mermaid
flowchart LR
  A[Tú] -->|Le pides algo en lenguaje natural| B[Tu agente de IA]
  B -->|MCP| C[Etendo]
  C -->|Datos y resultados| B
```

## Qué puede hacer tu agente con Etendo

Lo que tu agente puede hacer es, en esencia, lo mismo que tú puedes hacer desde la aplicación:

| Puede... | Por ejemplo |
|----------|-------------|
| **Consultar y buscar** información | Listar tus pedidos del mes, buscar un contacto por nombre o NIF, revisar el stock de un producto. |
| **Crear y modificar** registros | Dar de alta un contacto o un producto, crear un presupuesto, un pedido o una factura con sus líneas, corregir un dato. |
| **Eliminar** registros | Borrar un borrador que ya no necesitas. |
| **Procesar documentos** | Completar un pedido o una factura, registrar un cobro o un pago, contabilizar. |
| **Trabajar con PDF y correo** | Obtener el PDF de una factura o enviarla por email a tu cliente. |
| **Gestionar adjuntos** | Adjuntar un archivo a un documento o consultar los adjuntos que ya tiene. |
| **Leer facturas de proveedores** | Extraer los datos de una factura en PDF o imagen para registrarla como factura de compra. |
| **Generar informes** | Pedir informes de ventas, impuestos o stock. |
| **Repetir tareas con rutinas** | Guardar una tarea de varios pasos, como dar de alta un cliente con su dirección, y repetirla cambiando solo los datos. Solo con la conexión por URL del MCP, no con el conector oficial de Claude o ChatGPT. Consulta [Cómo usar rutinas con tu agente de IA](../../../primeros-pasos/como-usar-rutinas-con-tu-agente/como-usar-rutinas-con-tu-agente.md). |
| **Resolver dudas sobre Etendo** | Preguntarle cómo se hace algo en Etendo; el agente consulta esta misma documentación. |

## Seguridad y permisos

- **El agente actúa en tu nombre.** Cuando conectas tu agente, inicias sesión en Etendo con tu propio usuario y autorizas el acceso. A partir de ahí, todo lo que hace el agente queda registrado como hecho por ti.
- **Tiene exactamente tus permisos.** El agente solo ve y modifica lo que tu rol te permite ver y modificar. Si tu rol no tiene acceso a Finanzas, el agente tampoco.
- **No compartes tu contraseña con la aplicación de IA.** El inicio de sesión se hace siempre en la página de Etendo; tu aplicación de IA solo recibe un permiso de acceso.
- **Cada persona se conecta con su cuenta.** Si en tu equipo varias personas usan el agente, cada una debe conectarse con su propio usuario de Etendo, para que cada acción quede a nombre de quien la pidió.
- **Se aplican los límites de tu plan.** Los documentos que crea el agente cuentan igual que los que creas desde la aplicación.

!!! tip "Revisa antes de confirmar"
    Los agentes de IA pueden equivocarse. Antes de pedirle que complete, contabilice o envíe un documento, revisa lo que te propone. La mayoría de las aplicaciones de IA te piden confirmación antes de ejecutar cada acción: no la desactives para operaciones que modifiquen datos.

## Consejos para sacarle partido

- **Sé concreto.** *"Crea una factura de venta para Acme con fecha de hoy, 5 horas de consultoría a 60 €"* funciona mejor que *"hazme una factura"*.
- **Pide primero una consulta.** Si no estás seguro del resultado, pídele que te muestre lo que va a hacer antes de hacerlo.
- **Encadena tareas.** El agente puede hacer varias cosas seguidas: *"busca los pedidos de Acme sin facturar y crea una factura con todos ellos"*.

## Cómo empezar

Para conectar tu aplicación de IA, sigue la guía [Cómo conectar tu agente de IA a Etendo](../como-conectar-tu-agente-de-ia/como-conectar-tu-agente-de-ia.md).

## Artículos relacionados

- [Cómo conectar tu agente de IA a Etendo](../como-conectar-tu-agente-de-ia/como-conectar-tu-agente-de-ia.md)
- [¿Qué es la sección Roles y usuarios?](../../configuracion/que-es-roles-y-usuarios/que-es-roles-y-usuarios.md)

---
Esta obra está bajo la licencia :material-creative-commons: :fontawesome-brands-creative-commons-by: :fontawesome-brands-creative-commons-sa: [CC BY-SA 2.5 ES](https://creativecommons.org/licenses/by-sa/2.5/es/){target="_blank"} de [Futit Services S.L](https://etendo.ai){target="_blank"}.
