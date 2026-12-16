---
title: "Documentos de compra: preguntas frecuentes"
description: >-
  Respuestas a las preguntas más frecuentes sobre pedidos, albaranes, facturas,
  pagos y devoluciones de compra en Etendo, y cómo se relacionan entre sí.
tags:
    - Compras
    - Operaciones
    - Proveedores
    - Etendo
features: [sii-import-dua]
---

# Documentos de compra: preguntas frecuentes

## ¿Es obligatorio crear un pedido de compra antes de registrar la factura?

No. Puedes registrar la factura del proveedor directamente, desde la Bandeja de facturas *(beta)*, con Copilot o a mano, sin pedido previo. Si ya tienes el albarán de compra confirmado, también puedes generar la factura desde él con **Crear Factura**, sin pasar por un pedido. Consulta [Registrar una factura de compra](../registrar-una-factura-de-compra/registrar-una-factura-de-compra.md).

## ¿Qué pasa si el proveedor me entrega o me factura una parte del pedido?

Registra en el albarán solo lo que ha llegado. El pedido queda con **Recibido** por debajo del 100 % y, cuando llegue el resto, el botón **Gestionar recepción y factura** te propone solo las unidades que faltan por recibir. Con la factura pasa lo mismo: siempre se genera por el importe que queda pendiente, y el botón desaparece cuando **Recibido** y **Facturado** llegan al 100 %. Consulta [Gestionar tus pedidos de compra](../gestionar-tus-pedidos-de-compra/gestionar-tus-pedidos-de-compra.md#gestionar-los-documentos-pendientes).

## ¿Puedo cambiar un pedido o una factura de compra luego de confirmarlos?

No directamente: al confirmarlos quedan bloqueados. En algunos casos puedes devolverlos a Borrador con **Reactivar**, en el menú ⋮, corregirlos y confirmarlos de nuevo.

- En un **pedido**, **Reactivar** solo está disponible mientras no tenga ningún albarán ni factura relacionados. Si ya los tiene, usa **Clonar** para crear un pedido nuevo con los mismos datos.
- En una **factura**, **Reactivar** solo funciona si no tiene pagos registrados, si todavía no se ha enviado a la administración tributaria y, si incluye mercancía, si aún no la has recibido. Si no cumple estas condiciones, corrígela con una factura rectificativa: consulta [Registrar una factura rectificativa](../registrar-una-factura-rectificativa/registrar-una-factura-rectificativa.md).

Si el proveedor te ha enviado una factura rectificativa, regístrala siempre, aunque pudieras reactivar la original.

## ¿Cuándo uso una devolución y cuándo solo una factura rectificativa?

Usa una devolución cuando le devuelves mercancía al proveedor: registras el albarán de devolución desde el albarán de compra con **Crear Devolución** y, al confirmarlo, puedes crear la factura rectificativa en el mismo paso. Si no hay mercancía de por medio y solo hay que corregir un importe, como un precio mal facturado o un descuento del proveedor, basta con registrar la factura rectificativa. Consulta [Crear una devolución de compra](../crear-una-devolucion-de-compra/crear-una-devolucion-de-compra.md) y [Registrar una factura rectificativa](../registrar-una-factura-rectificativa/registrar-una-factura-rectificativa.md).

## ¿La factura rectificativa se descuenta sola de la factura original?

No. Si la rectificativa baja el importe, queda como saldo a tu favor con ese proveedor y la verás con la etiqueta **• A favor** en la columna **Saldo pendiente**. Ese saldo lo aplicas tú al pagar cualquier factura de ese proveedor, también la original si aún no la has pagado, desde la sección **Saldo a favor y crédito disponible**. Consulta [Aplicar saldo a favor y crédito disponible](../anadir-pagos-a-tu-factura-de-compra/anadir-pagos-a-tu-factura-de-compra.md#aplicar-saldo-a-favor-y-credito-disponible).

## ¿Puedo registrar pagos parciales de una factura de compra?

Sí. Puedes registrar tantos pagos parciales como necesites hasta cubrir el total: al añadir cada pago, cambia el **Importe** por lo que has pagado. El saldo pendiente se reduce con cada pago confirmado y, cuando llega a 0, la etiqueta de la factura cambia a **Pagado**. Consulta [Añadir pagos a tu factura de compra](../anadir-pagos-a-tu-factura-de-compra/anadir-pagos-a-tu-factura-de-compra.md).

## ¿Cómo sé qué recepciones están pendientes de facturar?

En la lista de albaranes de compra, la columna **Estado de facturación** te muestra el porcentaje de cada albarán que ya está facturado. Mientras quede algo pendiente, el albarán mantiene la acción **Crear Factura**. Para comprobar qué línea de factura se emparejó con cada línea de albarán, consulta [Relación albarán-factura](../relacion-albaran-factura/relacion-albaran-factura.md).

Si ocurre al revés y tienes la factura pero la mercancía llega después, la columna **Estado de recepción** de la lista de facturas te indica cuánto falta por recibir, y puedes crear el albarán desde la factura con **Gestionar recepción**.

## ¿Qué hago si Etendo lee mal un dato de una factura que he subido?

Corrígelo antes de confirmar. En la Bandeja de facturas *(beta)*, abre el documento: verás el original al lado de los datos que ha leído Etendo, y puedes cambiar cualquiera, incluidas las líneas. Los cambios se guardan solos. Si casi todo está mal, haz clic en **Reprocesar** para que lo vuelva a leer. La factura no se registra hasta que la confirmas. Consulta [Gestionar la Bandeja de facturas](../gestionar-la-bandeja-de-facturas/gestionar-la-bandeja-de-facturas.md#revisar-una-factura) *(beta)*.

Si la escaneaste con Copilot desde la propia factura, en la ventana **Líneas detectadas en la factura** puedes cambiar la descripción, la cantidad, el precio y el impuesto de cada línea. Copilot guarda la factura en Borrador, así que también puedes corregir cualquier otro dato antes de hacer clic en **Confirmar**. Consulta [Escanear facturas de compra con Copilot](../escanear-facturas-de-compra-con-copilot/escanear-facturas-de-compra-con-copilot.md).

## ¿Puedo enviar un pedido de compra por email al proveedor?

Sí, cuando el pedido está confirmado. Ábrelo y haz clic en **Enviar**: el destinatario y el asunto ya vienen completados con los datos del proveedor, y si no tiene un email registrado, escríbelo tú antes de enviar. Cada envío queda en el historial de la sección **EMAILS** del pedido. Consulta [Gestionar tus pedidos de compra](../gestionar-tus-pedidos-de-compra/gestionar-tus-pedidos-de-compra.md#vista-detalle).

## Importaciones con DUA (beta)

!!! experimental "Funcionalidad en beta"
    El registro de importaciones con DUA está en beta: puede que todavía no lo veas en tu cuenta.

### ¿Qué registro del SII lleva cada documento de una importación?

El DUA va como **F5 – Importación (DUA)**, con su número y su fecha, y es el que te permite deducir el IVA de importación. La factura del proveedor extranjero no es obligatoria si ya registraste el DUA; si la envías, va como **F6** con clave 13, en euros y sin IVA. La factura del transitario va como **F1**, solo con sus servicios sujetos y no exentos. Consulta [Registrar una factura de importación con DUA](../registrar-una-factura-de-importacion-con-dua/registrar-una-factura-de-importacion-con-dua.md#que-documentos-genera-una-importacion).

### ¿Por qué la factura del transitario suma el IVA de importación al total?

Porque el transitario pagó ese IVA en la Aduana por ti y te lo cobra en su factura. Solo suma la cuota: la base del DUA no forma parte del total. En el panel de totales lo ves por separado, en **Impuestos de importación (DUA)**.

### ¿Qué líneas de la factura del transitario van al SII en el F1?

Solo sus servicios sujetos a IVA y no exentos. El transporte, el seguro y los demás gastos exentos hasta el primer destino ya están en la base del DUA, y los suplidos no se declaran. Si la factura solo tiene líneas exentas o suplidos, Etendo envía solo el F5.

### ¿Cómo corrijo un DUA que ya envié al SII?

No con una factura rectificativa. Si te equivocaste al registrarlo, marca **Modificada error registral** en la pestaña **SIF** (Sistema de Información Fiscal), reactiva la factura, corrígela y confírmala. Si la Aduana rectificó el DUA o te reclama más IVA, registra una factura nueva. Consulta [Si tienes que corregir un DUA ya enviado](../registrar-una-factura-de-importacion-con-dua/registrar-una-factura-de-importacion-con-dua.md#si-tienes-que-corregir-un-dua-ya-enviado).

### ¿Por qué no me aparece Añadir línea compensatoria?

Solo aparece si el proveedor de la factura es de fuera de la UE, o de Canarias, Ceuta o Melilla: con un transitario de la península no se ofrece. Úsala solo si tu empresa eligió el IVA diferido, y recuerda escribir a mano la casilla 77 del modelo 303. Consulta [Si aplicas el IVA de importación diferido](../registrar-una-factura-de-importacion-con-dua/registrar-una-factura-de-importacion-con-dua.md#si-aplicas-el-iva-de-importacion-diferido).

### ¿Puedo registrar importaciones si no estoy acogido al SII?

Sí. **Importación con DUA** y sus bloques funcionan igual, y el **Número DUA** y la **Fecha DUA** no son obligatorios. Solo no tienes la pestaña **SIF** ni el envío.

## Artículos Relacionados

- [¿Qué es la sección Compras?](../que-es-la-seccion-compras/que-es-la-seccion-compras.md)
- [Gestionar tus facturas de compra](../gestionar-tus-facturas-de-compra/gestionar-tus-facturas-de-compra.md)
- [Crear una devolución de compra](../crear-una-devolucion-de-compra/crear-una-devolucion-de-compra.md)

---
Esta obra está bajo la licencia :material-creative-commons: :fontawesome-brands-creative-commons-by: :fontawesome-brands-creative-commons-sa: [CC BY-SA 2.5 ES](https://creativecommons.org/licenses/by-sa/2.5/es/){target="_blank"} de [Futit Services S.L](https://etendo.ai){target="_blank"}.
