---
title: Crear un pedido de compra
description: Pide productos o servicios a un proveedor con un pedido de compra y, al confirmarlo, genera su albarán y su factura.
tags:
  - Pedido de Compra
  - Compras
  - Operaciones
  - Inventario
  - Etendo
---

# Crear un pedido de compra

Sigue esta guía cuando necesites solicitar productos o servicios a un proveedor: el pedido de compra formaliza la solicitud y, una vez confirmado, te permite generar el albarán de recepción y la factura correspondientes.

No hace falta que tengas el proveedor dado de alta antes de empezar: si todavía no existe en tus [contactos](../../../comercial/contactos/que-es-la-seccion-contactos/que-es-la-seccion-contactos.md), puedes crearlo mientras haces el pedido.

```mermaid
flowchart LR
  A[Crear pedido] -->|Confirmar| B[Completado]
  B -->|Gestionar| C[Albarán de compra]
  B -->|Gestionar| D[Factura de compra]
```

---

## Crear el pedido

<figure markdown="span">
  ![Formulario de un Pedido de compra nuevo con los campos obligatorios y el enlace Mostrar más datos](assets/formulario-mostrar-mas-datos.png)
  <figcaption>Formulario de un Pedido de compra nuevo: cabecera con los campos obligatorios, el enlace Mostrar más datos y la pestaña Líneas todavía vacía.</figcaption>
</figure>

1. Accede a **[Compras > Pedido de Compra](https://app.etendo.ai/purchase-order){target="_blank"}** y haz clic en **+ Nuevo pedido**.
2. Completa la cabecera:
    - **Contacto** *(obligatorio)* — el proveedor al que le haces el pedido. Si aún no lo tienes dado de alta, puedes crearlo desde el mismo desplegable con **+ Crear contacto**. Al elegirlo, se completan solos **Dirección**, **Método de pago**, **Condiciones de pago**, **Moneda** y **Tarifa**.
    - **Fecha de pedido** *(obligatorio)* — viene con la fecha de hoy y puedes cambiarla.
    - **Dirección** *(obligatorio)* — viene de la ficha del proveedor. Puedes cambiarla solo para este pedido.
    - **Fecha de entrega esperada** *(obligatorio)* — el día en que esperas recibir la mercancía. Viene con la fecha de hoy y puedes cambiarla. Solo aparece en el pedido.
    - **Almacén** *(obligatorio)* — dónde vas a recibir la mercancía. Viene con tu almacén y puedes cambiarlo.
    - **Condiciones de pago** *(obligatorio)*, **Moneda** *(obligatorio)* y **Tarifa** *(obligatorio)* — vienen de la ficha del proveedor. Puedes cambiarlos solo para este pedido.

    !!! tip "Campos tras Mostrar más datos"
        Haz clic en **Mostrar más datos** para ver dos campos más: **Nº documento**, que se asigna solo al guardar y no se puede cambiar, y **Método de pago**, que viene de la ficha del proveedor y no es obligatorio. Para volver a ocultarlos, usa **Mostrar menos datos**.

3. Haz clic en **Guardar**. El pedido queda en Borrador y ya puedes añadir las líneas.
4. Si necesitas adjuntar algún archivo de referencia (por ejemplo, la cotización del proveedor), usa la pestaña **Adjuntos** — admite PDF, Word, Excel, PowerPoint e imágenes.

Una vez guardado el pedido, la barra superior muestra **Cancelar**, la etiqueta **Borrador** y las acciones **Eliminar** (icono de papelera), **Copiar enlace**, **Clonar**, **Guardar** y **Confirmar**. **Confirmar** está deshabilitado mientras el pedido no tenga líneas.

## Añadir las líneas

<figure markdown="span">
  ![Pestaña Líneas de Pedido de compra](assets/lineas.png)
  <figcaption>Pestaña Líneas con los productos y servicios incluidos en el Pedido de compra.</figcaption>
</figure>

Usa **+ Añadir líneas** para incorporar cada producto o servicio. El producto se elige en un buscador; si todavía no lo tienes registrado, puedes crearlo desde ahí con **+ Crear producto**. Cada línea tiene estas columnas:

- **Producto** — al elegirlo, se completan solos la descripción, el precio de tarifa y el impuesto.
- **Descripción** — viene de la ficha del producto. Puedes cambiarla en cada línea.
- **Cant. pedido** — cantidad solicitada al proveedor. Por defecto 1.
- **Unidad** — la unidad del producto. No se puede cambiar.
- **Precio** — el precio del producto según la tarifa de compra. Puedes cambiarlo.
- **% de descuento** — descuento aplicado sobre el precio de la línea.
- **Impuesto** — el tipo de impuesto que se aplica. Puedes cambiarlo.
- **Importe bruto de línea** — **Precio** × **Cant. pedido**, menos el descuento, más el impuesto de la línea.

Para guardar una línea, usa la tecla ++enter++ o haz clic fuera de la fila. Para cancelar sin guardar, usa la tecla ++esc++.

### Totales y notas

<figure markdown="span">
  ![Panel de totales de Pedido de compra](assets/totales.png)
  <figcaption>Panel de totales con desglose de subtotal, descuento, impuesto e importe final.</figcaption>
</figure>

El panel de totales muestra **Subtotal sin descuento**, **Descuento por producto**, **Subtotal**, **Impuesto** y **Total**, con la opción de añadir un descuento global vía **+ Añadir descuento total**. El campo **Notas** admite observaciones internas, no incluidas en el PDF enviado al proveedor.

## Confirmar el pedido

<figure markdown="span">
  ![Ventana Confirmar pedido con la sección Generar documentos opcional](assets/confirmar-pedido.png)
  <figcaption>Ventana Confirmar pedido, con el resumen del pedido y las casillas Crear albarán de proveedor y Crear factura, desmarcadas por defecto.</figcaption>
</figure>

Cuando el pedido esté listo, haz clic en **Confirmar** para pasarlo a estado Completado. Se abre la ventana **Confirmar pedido**, que muestra el proveedor, el importe y el número de líneas con el subtotal.

En la sección **Generar documentos** puedes marcar, si quieres, una o las dos casillas:

- **Crear albarán de proveedor** — crea un [albarán de compra](../crear-y-gestionar-albaranes-de-compra/crear-y-gestionar-albaranes-de-compra.md) en Borrador.
- **Crear factura** — crea y confirma una [factura de compra](../registrar-una-factura-de-compra/registrar-una-factura-de-compra.md): la factura queda directamente en estado Completado.

Haz clic en **Confirmar pedido** para terminar, o **Cancelar** para volver al formulario. Si no marcas ninguna casilla, el pedido queda Completado sin documentos asociados y puedes generarlos más adelante: abre el pedido y haz clic en el botón **Gestionar recepción y factura** de la barra superior, que abre la ventana **Generar factura** con las mismas dos opciones. Consulta [Gestionar tus pedidos de compra](../gestionar-tus-pedidos-de-compra/gestionar-tus-pedidos-de-compra.md#gestionar-los-documentos-pendientes) para el detalle de esa gestión.

!!! warning "El pedido no se puede editar tras confirmar"
    Una vez confirmado, el pedido queda bloqueado. Verifica las líneas, cantidades y precios antes de confirmar. Si todavía no tiene albaranes ni facturas, puedes devolverlo a Borrador con **Reactivar**, en el menú ⋮, para corregirlo y confirmarlo de nuevo. En cuanto el pedido tiene algún albarán o factura relacionados, **Reactivar** deja de estar disponible: usa **Clonar** para crear un pedido nuevo con los mismos datos.

## Artículos Relacionados

- [Gestionar tus pedidos de compra](../gestionar-tus-pedidos-de-compra/gestionar-tus-pedidos-de-compra.md)
- [Registrar una factura de compra](../registrar-una-factura-de-compra/registrar-una-factura-de-compra.md)
- [Contactos](../../../comercial/contactos/que-es-la-seccion-contactos/que-es-la-seccion-contactos.md)

---
Esta obra está bajo la licencia :material-creative-commons: :fontawesome-brands-creative-commons-by: :fontawesome-brands-creative-commons-sa: [CC BY-SA 2.5 ES](https://creativecommons.org/licenses/by-sa/2.5/es/){target="_blank"} de [Futit Services S.L](https://etendo.ai){target="_blank"}.
