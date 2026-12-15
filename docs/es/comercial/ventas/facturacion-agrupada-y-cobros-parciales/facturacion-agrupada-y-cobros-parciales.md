---
title: Facturación agrupada y cobros parciales
status: new
description: >-
  Aprende a emitir una sola factura de venta con varios pedidos o albaranes
  del mismo cliente, facturar solo una parte y cobrarla en varios pagos.
tags:
  - Factura de Venta
  - Facturación agrupada
  - Cobros parciales
  - Ventas
  - Comercial
---

# Facturación agrupada y cobros parciales

Si un cliente te hace varios pedidos a lo largo del mes, o recibe la mercancía en varias entregas, no necesitas emitirle una factura por cada uno. Puedes reunirlos en una sola **factura de venta**, facturar solo lo que ya le has entregado y cobrársela en varios pagos.

**Antes de empezar**, necesitas tener confirmados los [pedidos de venta](../crear-y-gestionar-pedidos/crear-y-gestionar-pedidos.md) o completados los [albaranes](../crear-y-gestionar-albaranes/crear-y-gestionar-albaranes.md) que vas a facturar. Todos tienen que ser del mismo cliente y estar en la misma moneda.

```mermaid
flowchart LR
  P1[Pedido 1] --> F[Una factura]
  P2[Pedido 2] --> F
  A1[Albarán] --> F
  F -->|Cobro 1| C[Pendiente]
  C -->|Cobro 2| D[Cobrada]
```

---

## 1. Crea la factura

1. Accede a **[Ventas > Factura](https://app.etendo.ai/sales-invoice){target="_blank"}** y haz clic en **+ Nueva factura**.
2. Elige el **Contacto**. Revisa que la **Moneda** sea la de los pedidos o albaranes que vas a facturar: el importador solo te muestra los que están en la misma moneda que la factura.

Para el resto de la cabecera, consulta [Crear una factura de venta](../crear-una-factura-de-venta/crear-una-factura-de-venta.md).

## 2. Importa varios pedidos

<figure markdown="span">
  ![Ventana Importar desde pedido con dos pedidos seleccionados, sus líneas desplegadas y la cantidad del monitor cambiada a 1 de las 2 pedidas](assets/facturacion-agrupada-y-cobros-parciales-1.png)
  <figcaption>Ventana Importar desde pedido: eliges los pedidos y, en cada línea, cuánto facturas.</figcaption>
</figure>

1. En la pestaña **Líneas**, haz clic en **Importar desde pedido**. Se abre una ventana con los pedidos confirmados del cliente que tienen algo pendiente de facturar, con su fecha y el importe que queda por facturar.
2. Marca la casilla de cada pedido que quieras incluir, o usa **Seleccionar todo**. Al marcar un pedido se marcan todas sus líneas y se despliegan.
3. En cada línea, revisa la **Cant.**: viene con todo lo pendiente. Si solo vas a facturar una parte, por ejemplo lo que ya has entregado, bájala con **−** o escribe la cantidad. Desmarca las líneas que no quieras facturar todavía.
4. Abajo, la ventana te dice cuántas líneas llevas marcadas. Haz clic en **Importar seleccionadas**. Las líneas se añaden a la factura con el precio, el impuesto y el descuento de cada pedido, y un mensaje te confirma cuántas se importaron.

### Si los pedidos tienen descuento global

!!! info "También en las facturas de compra"
    El descuento global, los avisos y la regla de las facturas en borrador funcionan igual al importar un pedido de compra en una factura de compra (ver [Registrar una factura de compra](../../../operaciones/compras/registrar-una-factura-de-compra/registrar-una-factura-de-compra.md#si-el-pedido-tiene-descuento-global)).

Si en el pedido le hiciste al cliente un **Descuento total**, puedes llevarlo a la factura sin volver a escribirlo. En la ventana, ese pedido aparece con la etiqueta **% Dto. global**, por ejemplo **% Dto. global 10%**.

<figure markdown="span">
  ![Ventana Importar desde pedido con un pedido de descuento global del 10 % marcado, sus tres líneas desplegadas y el interruptor Llevar el descuento global del pedido (10 %) activado](assets/facturacion-agrupada-y-cobros-parciales-5.png)
  <figcaption>Al marcar un pedido con descuento global, aparece el interruptor para llevarlo a la factura.</figcaption>
</figure>

Al marcar un pedido con descuento global, abajo en la ventana aparece el interruptor **Llevar el descuento global del pedido**, con el porcentaje. Viene activado:

- **Activado** — el porcentaje del pedido pasa a la factura como **Descuento total**. Debajo del interruptor lees *Se aplicará como Descuento total de la factura*.
- **Desactivado** — las líneas llegan solo con su propio descuento, y la factura queda sin descuento sobre el total.

En los dos casos, el **% Descuento** de cada línea no cambia.

**Cuándo no se puede llevar.** Hay casos en los que el descuento del pedido no puede pasar a la factura.

<figure markdown="span">
  ![Ventana Importar desde pedido con dos pedidos marcados, uno con descuento global del 5 % y otro del 10 %, y el aviso Los pedidos seleccionados tienen descuentos globales distintos](assets/facturacion-agrupada-y-cobros-parciales-6.png){ width=560 }
  <figcaption>Si los pedidos tienen descuentos distintos, el interruptor no aparece y ves un aviso.</figcaption>
</figure>

En ellos el interruptor no aparece y, en su lugar, ves un aviso. Puedes importar igual:

| Situación | Aviso | Qué pasa con la factura |
| :--- | :--- | :--- |
| Marcas pedidos con descuentos distintos, o uno con descuento y otro sin él | *Los pedidos seleccionados tienen descuentos globales distintos* | Queda sin **Descuento total**. |
| La factura ya tiene un **Descuento total** distinto al del pedido | *La factura ya tiene un Descuento total del…* | Mantiene su propio **Descuento total**, que se aplica también a las líneas nuevas. |
| La factura ya tiene líneas y no tiene **Descuento total** | *La factura ya tiene líneas y no tiene Descuento total* | Sigue sin **Descuento total**, para no cambiar el importe de las líneas que ya tenía. |

Si en esos casos necesitas el descuento, haz una factura por cada porcentaje o añádelo tú con **+ Añadir descuento total**.

**Cómo queda la factura.** El descuento llega al panel de totales, donde puedes cambiarlo.

<figure markdown="span">
  ![Factura de venta con tres líneas importadas del pedido PV1000130 y el panel de totales con la casilla Descuento total marcada al 10 %](assets/facturacion-agrupada-y-cobros-parciales-7.png)
  <figcaption>El descuento del pedido llega como Descuento total de la factura, y puedes cambiarlo.</figcaption>
</figure>

Al importar, un mensaje te dice cuántas líneas se importaron y si se aplicó el descuento, por ejemplo *3 líneas importadas · Descuento total del 10 % aplicado a la factura*. En el panel de totales, la casilla **Descuento total** queda marcada con el porcentaje. Puedes cambiarlo, o desmarcar la casilla para quitarlo. Si la factura no tiene descuento, ves el enlace **+ Añadir descuento total**.

!!! info "Para tu asesor"
    El descuento pasa a la factura como porcentaje, no como importe fijo. El **Descuento total** se calcula sobre el subtotal que queda después de los descuentos de cada línea. Por ejemplo, con 240,00 € de productos y 9,50 € de descuento por producto, el 10 % se aplica sobre 230,50 € y resta 23,05 €.

!!! tip "Con Copilot"
    También puedes pedirle a Copilot que importe uno o varios pedidos a una factura en borrador. Sigue las mismas reglas que la ventana: lleva el descuento global cuando se puede y, si los descuentos no coinciden, te explica por qué antes de importar nada y solo importa sin el descuento si se lo confirmas.

## 3. O importa varios albaranes

<figure markdown="span">
  ![Ventana Importar desde albarán con dos albaranes seleccionados, cada uno con su pedido de origen y su línea de producto con la cantidad a facturar](assets/facturacion-agrupada-y-cobros-parciales-2.png)
  <figcaption>Ventana Importar desde albarán: cada albarán muestra el pedido del que sale.</figcaption>
</figure>

Si facturas por lo entregado, haz clic en **Importar desde albarán**. Funciona igual: marcas los albaranes, ajustas la **Cant.** de cada línea y haz clic en **Importar seleccionadas**. Al lado de cada albarán ves el pedido del que sale.

!!! warning "El descuento global no viaja con el albarán"
    Al importar desde un albarán, el descuento global del pedido no pasa a la factura y no aparece ningún aviso. Si el pedido tenía descuento global, añádelo tú con **+ Añadir descuento total** antes de confirmar la factura.

Cuando la factura ya tiene líneas, el botón pasa a **+ Añadir línea** y las dos opciones de importar están en su desplegable, así que puedes combinar pedidos y albaranes en la misma factura. Etendo nunca factura dos veces lo mismo: lo que ya está en otra factura, aunque sea un borrador, no se puede volver a importar (ver [Factura más adelante lo pendiente](#5-factura-mas-adelante-lo-pendiente)).

## 4. Revisa y confirma la factura

<figure markdown="span">
  ![Factura de venta con dos líneas importadas de dos pedidos distintos y, en DOCUMENTOS, los enlaces a los dos pedidos de origen](assets/facturacion-agrupada-y-cobros-parciales-3.png)
  <figcaption>La factura agrupada enlaza en DOCUMENTOS cada pedido del que sale.</figcaption>
</figure>

En **DOCUMENTOS**, debajo de las líneas, ves cada pedido y cada albarán del que sale la factura. Antes de confirmarla, revisa:

- **Condiciones de pago** — la factura usa las del contacto, no las de los pedidos. Si con este cliente acordaste otro plazo para estos pedidos, cámbialo aquí.
- **Total** — comprueba el descuento total si lo hubiera.

Haz clic en **Confirmar**.

## 5. Factura más adelante lo pendiente

<figure markdown="span">
  ![Pedido de venta completado con la etiqueta Facturado 50 %, una línea de 2 monitores y, en DOCUMENTOS, el enlace a la factura que cubre una parte](assets/facturacion-agrupada-y-cobros-parciales-4.png)
  <figcaption>Un pedido facturado en parte muestra cuánto lleva facturado.</figcaption>
</figure>

Si facturaste solo una parte de un pedido, el pedido muestra el porcentaje facturado, por ejemplo **Facturado 50%**, y en **DOCUMENTOS** enlaza a la factura. Lo que queda sigue apareciendo en **Importar desde pedido** para tu siguiente factura.

Facturar una parte no gasta el descuento global del pedido. Lo que queda sigue mostrando la etiqueta **% Dto. global**, y cada factura lleva el mismo porcentaje, calculado solo sobre sus líneas. Por ejemplo, un pedido con un 10 % de descuento de 5 unidades a 10 € que facturas en dos veces, 2 y 3 unidades, da 2,00 € y 3,00 € de descuento: los mismos 5,00 € del pedido.

!!! tip "Termina desde el pedido lo que empezaste desde el pedido"
    Si facturaste parte de un pedido antes de entregarlo, el albarán que haces después no aparece en **Importar desde albarán**. Factura lo que falta con **Importar desde pedido**.

### Lo que ya está en una factura en borrador

<figure markdown="span">
  ![Ventana Importar desde pedido en una segunda factura: el monitor indica 2 en factura borrador FV1000338 y deja importar la unidad que falta, y las otras dos líneas aparecen en gris con en factura borrador FV1000338](assets/facturacion-agrupada-y-cobros-parciales-8.png){ width=560 }
  <figcaption>Cada línea te dice en qué factura en borrador está lo que ya no puedes importar.</figcaption>
</figure>

Lo que ya está en una factura en borrador cuenta como facturado, aunque esa factura no esté confirmada. Así no facturas dos veces lo mismo. En la ventana lo ves en cada línea:

| Qué pasa con la línea | Qué ves | ¿Puedes importarla? |
| :--- | :--- | :--- |
| Está entera en otra factura en borrador | En gris, con *en factura borrador* y el número de esa factura | No |
| Una parte está en otra factura en borrador | Cuántas unidades están en esa factura, por ejemplo *2 en factura borrador FV1000338* | Sí, lo que falta |
| Una parte ya está en esta misma factura | Cuántas unidades ya tiene, por ejemplo *2 ya en esta factura* | Sí, lo que falta |
| Está entera en esta misma factura | En gris, con *ya importado* | No |

Para poder importar una línea que está en otra factura en borrador, confirma esa factura o quita la línea de ella.

!!! tip "Genera la factura desde el pedido"
    Si quieres facturar todo lo que falta de un solo pedido, no hace falta importarlo a mano. En el pedido, haz clic en **Gestionar envío y factura** y marca **Crear factura** (ver [Crear y gestionar pedidos](../crear-y-gestionar-pedidos/crear-y-gestionar-pedidos.md#4-genera-los-documentos-pendientes)). La factura sale con lo pendiente, sin lo que ya está en otra factura en borrador, y con el mismo descuento global del pedido.

## 6. Cobra la factura en varios pagos

Cada factura tiene una única fecha de vencimiento, que Etendo calcula con sus **Condiciones de pago** (ver [Cómo configurar las condiciones de pago](../../../tesoreria/como-configurar-las-condiciones-de-pago/como-configurar-las-condiciones-de-pago.md)). Si con el cliente acordaste pagar en varios plazos, registra cada pago como un cobro parcial cuando llegue:

1. Abre la factura y haz clic en **Añadir cobro**.
2. Escribe en **Importe** lo que te ha pagado esta vez. La **Diferencia** muestra lo que falta, por ejemplo **Falta 200,00 €**.
3. Deja desactivado **Ajustar diferencia** y haz clic en **Confirmar**. La factura queda con ese importe pendiente.
4. Repite con cada pago hasta que la factura quede cobrada.

Mientras quede saldo, el indicador de la factura muestra **Parcial** con lo cobrado y el total, y pasa a **Vencido** si llega la fecha de vencimiento sin cobrarse del todo. Todos los detalles del cobro están en [Añadir cobros a tu factura de venta](../anadir-cobros-a-tu-factura-de-venta/anadir-cobros-a-tu-factura-de-venta.md).

---

## Artículos relacionados

- [Crear una factura de venta](../crear-una-factura-de-venta/crear-una-factura-de-venta.md)
- [Añadir cobros a tu factura de venta](../anadir-cobros-a-tu-factura-de-venta/anadir-cobros-a-tu-factura-de-venta.md)
- [Crear y gestionar pedidos](../crear-y-gestionar-pedidos/crear-y-gestionar-pedidos.md)

---
Esta obra está bajo la licencia :material-creative-commons: :fontawesome-brands-creative-commons-by: :fontawesome-brands-creative-commons-sa: [CC BY-SA 2.5 ES](https://creativecommons.org/licenses/by-sa/2.5/es/){target="_blank"} de [Futit Services S.L](https://etendo.ai){target="_blank"}.
