---
title: Monitor Fiscal
description: Comprueba en el Monitor Fiscal si Hacienda aceptó tus facturas enviadas por SII, TicketBAI o VERI*FACTU, y qué hacer cuando alguna tiene un problema.
tags:
    - Impuestos
    - Fiscalidad
    - Monitor Fiscal
    - Etendo
---

# Monitor Fiscal

El **Monitor Fiscal**, en **[Impuestos > Monitor Fiscal](https://app.etendo.ai/fiscal-monitor){target="_blank"}**, es el panel donde compruebas si Hacienda recibió y aceptó tus facturas, y dónde ves qué falló cuando alguna tiene un problema. Funciona con el sistema fiscal activo de tu organización: SII, TicketBAI o VERI\*FACTU. Las facturas anteriores a la activación de cada sistema no aparecen nunca. Con el botón **Actualizar** recargas los datos.

Si tu rol no tiene permiso para el Monitor Fiscal, ves una pantalla de acceso denegado. Pide acceso a quien administra Etendo en tu organización.

## Antes de Activar un Sistema Fiscal

Si tu organización todavía no tiene un sistema fiscal configurado, el Monitor Fiscal muestra un estado vacío con acceso directo a la configuración:

<figure markdown="span">
  ![Estado vacío del Monitor Fiscal sin sistema fiscal configurado](assets/monitor-fiscal-1.png)
  <figcaption>Sin un sistema fiscal activo, el Monitor Fiscal no puede mostrar el estado de tus facturas.</figcaption>
</figure>

Haz clic en **Configurar sistema fiscal** para ir a Configuración Fiscal y activar SII, TicketBAI o VERI\*FACTU. Ver [Cómo Activar tu Sistema Fiscal](../como-activar-tu-sistema-fiscal/como-activar-tu-sistema-fiscal.md).

## Con un Sistema Fiscal Activo

Una vez que tu organización tiene un sistema fiscal configurado, el Monitor Fiscal muestra sus facturas. Si tienes **SII + TicketBAI**, la única combinación posible de dos sistemas, ves una pestaña por cada uno, con el número de facturas al lado. Con cualquier otro sistema ves directamente sus facturas. Si el certificado digital está por vencer, el Monitor te avisa.

<figure markdown="span">
  ![Monitor Fiscal con las pestañas SII y TicketBAI y la lista de facturas emitidas del SII](assets/monitor-fiscal-2.png)
  <figcaption>Con SII y TicketBAI activos, cada sistema tiene su pestaña con el número de facturas. En la pestaña SII ves las facturas emitidas y recibidas con su estado.</figcaption>
</figure>

### Pestaña SII

Se divide en **Facturas emitidas** y **Facturas recibidas**. **Facturas emitidas** lista todas tus facturas de venta, también las **Pendiente** que todavía no se enviaron, incluidos los borradores. Cada fila muestra la Fecha, el Nº de Factura (abre la vista rápida de la factura), el Cliente o Proveedor, el Tipo, el Total, el **Estado** del envío, una columna **Motivo error** y el **CSV AEAT** (el código de verificación que devuelve Hacienda una vez aceptado el envío). Con **Exportar** descargas en CSV todas las facturas de la pestaña activa, aunque hayas seleccionado algunas. El archivo trae las cabeceras en inglés y los estados con su código interno, no como los ves en pantalla.

El **Estado** puede ser, entre otros:

- **Aceptado** — Hacienda aceptó la factura. La fila muestra su CSV AEAT.
- **Aceptado con errores** — Hacienda la aceptó, pero con un aviso que ves en **Motivo error**.
- **Rechazado** — Hacienda no aceptó la factura. **Motivo error** te dice qué corregir. Etendo la vuelve a enviar en cada envío automático hasta que la corrijas.
- **Error** — la factura no llegó a Hacienda, por un problema de conexión o porque le falta algún dato. Si es un dato, el error se repite en cada envío hasta que lo corrijas.

Si haces clic en el estado de una factura con error, se abre la ficha del contacto, para que corrijas sus datos. Si haces clic en una **Pendiente**, se abre la vista rápida de la factura.

Para ver todos los estados y qué hacer en cada caso, consulta [SII](../sii/sii.md#que-significa-cada-estado).

### Pestaña TicketBAI

<figure markdown="span">
  ![Pestaña TicketBAI del Monitor Fiscal con facturas aceptadas y con error, y su motivo](assets/monitor-fiscal-3.png)
  <figcaption>Pestaña TicketBAI: cada envío muestra el estado que devolvió la Hacienda Foral y, si lo hay, el motivo del error o del aviso.</figcaption>
</figure>

Se divide en tres pestañas, cada una con su contador:

- **Todas** — la que se abre por defecto.
- **Enviadas** — solo las facturas que la Hacienda Foral aceptó.
- **Rechazadas** — las facturas con estado **Rechazado** o **Error**.

Cada fila muestra la Fecha, el Nº Factura (abre la vista rápida de la factura), la **Emisión**, la Descripción, la **Firma**, el **Estado** y el **Motivo error**. La marca de **Firma** aparece cuando la Hacienda Foral aceptó la factura. Si haces clic en el estado de una factura con error, se abre la ficha del contacto. Una factura puede estar **Aceptado** y traer igualmente un aviso en **Motivo error**: ya está registrada, pero conviene leerlo. Para saber qué hacer en cada caso, consulta [TicketBAI](../ticketbai/ticketbai.md#que-significa-cada-estado).

### VERI\*FACTU

<figure markdown="span">
  ![Pestaña Con problemas del Monitor Fiscal con una factura parcialmente aceptada y su motivo](assets/monitor-fiscal-5.png)
  <figcaption>Pestaña Con problemas: cada factura muestra su CSV AEAT, su estado y el motivo que devolvió Hacienda.</figcaption>
</figure>

Las facturas se dividen en dos pestañas, cada una con su contador:

- **Correctas** — los registros que Hacienda aceptó sin avisos.
- **Con problemas** — los que Hacienda rechazó o aceptó con un aviso, y los que Etendo no pudo enviar. Empieza por aquí: son las facturas que tienes que revisar.

Cada fila muestra el **Nº Factura** (abre la vista rápida de la factura), el **Tipo de Operación**, el **CSV AEAT**, el **Estado** y el **Motivo error**. Con **Exportar** descargas en CSV todas las facturas de la pestaña activa. El Monitor muestra solo el último registro de cada factura, no su historial.

El **Tipo de Operación** indica qué se envió a Hacienda:

- **ALTA** — el registro de una factura nueva.
- **BAJA** — la anulación de una factura que ya se había enviado.

El **Estado** puede ser:

- **Aceptado** — Hacienda validó el registro. La fila muestra su CSV AEAT, el código que lo identifica en Hacienda.
- **Parcialmente aceptado** — Hacienda aceptó el registro, pero con un aviso. La fila muestra su CSV AEAT y el aviso en **Motivo error**. Cuando lo corrijas, selecciona la factura, haz clic en **Resolver Error** y elige **Marcar como subsanación**: Etendo la vuelve a enviar.
- **Rechazado** — Hacienda no aceptó el registro. La columna **Motivo error** muestra el código y la explicación que devolvió Hacienda. Por ejemplo, *"El NIF no está identificado en el censo de la AEAT"* indica que la identificación fiscal del cliente no es correcta. Una factura rechazada no se puede volver a enviar: corrige el dato y emite una [factura rectificativa](../../comercial/ventas/crear-una-factura-rectificativa/crear-una-factura-rectificativa.md).
- **Inválido** — el registro no llegó a Hacienda: Etendo no pudo generarlo, por ejemplo por un dato que falta, o no pudo enviarlo después de 3 intentos. Cuando corrijas la causa, selecciona la factura con la casilla de la izquierda, haz clic en **Resolver Error** y confirma con **Corregir factura**. También puedes abrir esa ventana haciendo clic en el estado de la factura.

**Resolver Error** se desactiva si seleccionas a la vez facturas **Inválido** y **Parcialmente aceptado**, o alguna **Rechazado**.

Las facturas que todavía no se enviaron no aparecen aquí: su estado **Pendiente** se ve en la lista de facturas de venta. Ver [VERI\*FACTU](../verifactu/verifactu.md#como-se-envian-tus-facturas).

### Estado de envío en el detalle de la factura

El estado de envío también aparece directamente en el detalle de cada factura. La vista rápida (el panel que se abre al hacer clic en una factura del listado) resume su **Estado SII** junto al resto de su información general; si tu organización tiene varios sistemas activos (como SII y TicketBAI), muestra un indicador de estado por cada uno.

Para el detalle completo, la factura tiene su propia pestaña **[SIF](../glosario-de-impuestos/glosario-de-impuestos.md#sif)** (Sistema de Información Fiscal), con un panel por cada sistema fiscal activo (por ejemplo **SII**) que incluye su estado y los campos operativos del envío: **Fecha operación**, **Tipo factura** (por ejemplo *F1 - Factura*), **Descripción SII**, **Causa exención**, **Autorización** y **Modificada error registral**. La casilla **Modificada error registral** sirve para volver a enviar una factura que Hacienda ya aceptó, después de corregirla, y **Autorización** para las facturas emitidas con una autorización especial de facturación (ver [SII](../sii/sii.md#si-necesitas-corregir-una-factura-ya-aceptada)).

<figure markdown="span" class="figura-derecha">
  ![Vista rápida de una factura con el Estado SII en Error y el Estado TicketBAI en Aceptado](assets/monitor-fiscal-4.png)
  <figcaption>La vista rápida muestra el estado de la factura en cada sistema por separado.</figcaption>
</figure>

Si no quieres esperar al envío automático, puedes enviar una factura a mano desde su vista rápida. El botón se llama según tus sistemas activos: **Enviar a SII**, **Enviar a TicketBAI** o **Enviar a SII y TicketBAI**. En las facturas de compra se llama **Enviar a Batuz** o **Enviar a SII y Batuz**. Aparece mientras la factura no se haya enviado, y vuelve a aparecer cuando marcas **Modificada error registral**. Es la forma de reintentar al momento una factura en estado Pendiente o Error.

!!! warning "Sin certificado digital, el envío falla"
    Si tu organización todavía no subió un certificado digital válido en **Configuración Fiscal** (ver [SII](../sii/sii.md)), el envío a mano muestra el error *"No se ha encontrado ningún certificado válido. Sube el certificado de la organización en la sección Certificado digital de Impuestos → Configuración Fiscal."* y no llega a enviar nada.

!!! tip "Cada sistema fiscal tiene su propia configuración"
    Los campos operativos de cada sistema (por ejemplo, el certificado digital, las autorizaciones especiales AEAT del SII o el envío automático de TicketBAI) se gestionan desde Configuración Fiscal. Ver [SII](../sii/sii.md), [TicketBAI](../ticketbai/ticketbai.md) y [VERI\*FACTU](../verifactu/verifactu.md).

## Artículos Relacionados

- [Cómo Activar tu Sistema Fiscal](../como-activar-tu-sistema-fiscal/como-activar-tu-sistema-fiscal.md)
- [SII](../sii/sii.md)
- [VERI\*FACTU](../verifactu/verifactu.md)

---
Esta obra está bajo la licencia :material-creative-commons: :fontawesome-brands-creative-commons-by: :fontawesome-brands-creative-commons-sa: [CC BY-SA 2.5 ES](https://creativecommons.org/licenses/by-sa/2.5/es/){target="_blank"} de [Futit Services S.L](https://etendo.ai){target="_blank"}.
