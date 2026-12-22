---
title: Cómo crear y enviar una remesa SEPA
status: beta
description: >-
    Agrupa en una remesa los cobros a tus clientes o los pagos a tus
    proveedores y genera el fichero SEPA para enviarlo a tu banco.
tags:
    - Tesorería
    - Remesas
    - SEPA
    - Etendo
features: [sepa-remittances]
---

# Cómo crear y enviar una remesa SEPA

Una **remesa** agrupa varios cobros o pagos **en euros** para enviarlos a tu banco de una sola vez, en un fichero SEPA. Hay dos tipos:

- **Remesa de cobro (adeudo SEPA)**: cobras a tus clientes las facturas de venta pendientes. Tu banco cobra el importe de la cuenta de cada cliente.
- **Remesa de pago (transferencia SEPA)**: pagas a tus proveedores las facturas de compra pendientes. Tu banco envía una transferencia a cada proveedor.

Etendo prepara el fichero; tú lo descargas y lo subes a la banca online de tu banco.

## Antes de empezar

Para cualquier remesa necesitas:

- **Una cuenta en euros con IBAN.** Las remesas SEPA solo admiten euros: en la remesa solo puedes elegir cuentas en EUR, y solo aparecen facturas en la moneda de la cuenta. El IBAN se escribe en [Editar cuenta](../como-editar-una-cuenta/como-editar-una-cuenta.md#pestana-general).
- **Una cuenta bancaria con IBAN en cada contacto**, en la sección **Cuenta Bancaria** de su ficha. Consulta [Gestionar tus contactos](../../comercial/contactos/gestionar-tus-contactos/gestionar-tus-contactos.md#cuenta-bancaria).
- **Facturas confirmadas con importe pendiente.** Puedes remesar el total o solo una parte de cada vencimiento. No hace falta que tengan un método de pago concreto.

Para una remesa de cobro, además:

- **El Identificador del acreedor**: identifica a tu empresa como emisora de recibos SEPA. Te lo da tu banco al contratar los adeudos domiciliados. Etendo lo propone a partir de los datos de tu organización y lo puedes cambiar en la remesa.
- **Un Mandato SEPA en cada contacto**, en la solapa **Financiero** de su ficha, con su **ID de mandato** y su **Fecha de firma**. Si los dejas vacíos, Etendo los completa al guardar con el CIF y la fecha de alta. Consulta [Gestionar tus contactos](../../comercial/contactos/gestionar-tus-contactos/gestionar-tus-contactos.md#solapa-financiero).

## Crear la remesa

1. Ve a **[Tesorería > Remesas](https://app.etendo.ai/remittance){target="_blank"}** y haz clic en **Nueva remesa**.
2. Completa la cabecera:
    - **Cuenta**: la cuenta en euros desde la que se cobra o se paga.
    - **Tipo de remesa**: **Remesa de cobro (adeudo SEPA)** o **Remesa de pago (transferencia SEPA)**.
    - **Fecha esperada**: el día en que esperas que el banco cobre o pague. Al añadir facturas solo aparecen las que vencen hasta esa fecha, y es la fecha con la que se registra el movimiento en la cuenta cuando marcas la remesa como **Cobrada** o **Pagada**. En el fichero, cada recibo lleva normalmente la fecha de vencimiento de su factura.
    - **Nombre**: un nombre para reconocerla, por ejemplo *Cobros diciembre 2026*.
    - **Esquema de adeudo**, solo en remesas de cobro: **Core** para la mayoría de clientes, o **B2B** si cobras a empresas que firmaron un mandato B2B. En una remesa de pago no aparece.
3. Revisa **Datos para el fichero SEPA**: el **IBAN** de tu cuenta y, en remesas de cobro, el **Identificador del acreedor** de tu empresa.
4. Haz clic en **Guardar**. La remesa queda en estado **Pendiente**: todavía no tiene efecto en el banco y puedes añadir o quitar líneas.

<figure markdown="span">
  ![Remesa de cobro en estado Pendiente con Cuenta, Tipo de remesa, Fecha esperada, Nombre y Esquema de adeudo Core completados, y la sección Datos para el fichero SEPA con el IBAN y el Identificador del acreedor](assets/como-crear-y-enviar-una-remesa-sepa-1.png)
  <figcaption>Remesa de cobro en Pendiente, con la cabecera y los datos para el fichero SEPA completos.</figcaption>
</figure>

## Añadir las facturas

1. En la pestaña **Líneas**, haz clic en **Añadir facturas**. Se abre la ventana **Seleccionar facturas**.
2. Marca las facturas que quieres incluir. Puedes buscarlas por número de factura o por contacto.
3. En **A remesar**, deja el importe pendiente o escribe uno menor si solo quieres remesar una parte.
4. Haz clic en **Importar seleccionadas**.

Cada línea muestra la factura, su fecha, el vencimiento, el cliente o proveedor, el total, el pendiente, el importe **A remesar** y el **Estado del recibo**. Al pie ves el total de la remesa.

<figure markdown="span">
  ![Ventana Seleccionar facturas con tres facturas de venta, dos marcadas: una por su importe pendiente y otra con 150,00 en A remesar, y el botón Importar seleccionadas (2)](assets/como-crear-y-enviar-una-remesa-sepa-2.png)
  <figcaption>Ventana Seleccionar facturas con dos facturas marcadas, una de ellas por una parte de su importe.</figcaption>
</figure>

## Confirmar la remesa

1. Haz clic en **Confirmar**.
2. Si falta algún dato, Etendo te avisa antes de confirmar, por ejemplo un contacto sin IBAN o sin mandato SEPA. Corrígelo en la ficha del contacto y vuelve a la remesa.
3. En **Agrupación**, elige cómo agrupar los recibos en el fichero y haz clic en **Confirmar**:
    - **Sin agrupar**: cada recibo va como un adeudo independiente.
    - **Agrupar por cliente**: los recibos de un mismo cliente van en un único adeudo, aunque venzan en fechas distintas.
    - **Agrupar por cliente y vencimiento**: los recibos de un mismo cliente con la misma fecha de vencimiento van en un único adeudo.

La remesa pasa a **Pendiente de envío** y queda bloqueada. Todavía no se registra ningún cobro ni pago: en el listado de facturas, el **Saldo pendiente** de cada factura incluida muestra **En remesa** hasta que el banco procese la remesa.

<figure markdown="span">
  ![Ventana Confirmar remesa con el número de facturas, el total y la fecha esperada, y las opciones de Agrupación Sin agrupar, Agrupar por cliente y Agrupar por cliente y vencimiento](assets/como-crear-y-enviar-una-remesa-sepa-3.png)
  <figcaption>Ventana Confirmar remesa con las tres opciones de agrupación.</figcaption>
</figure>

## Descargar el fichero y enviarlo al banco

1. En la remesa **Pendiente de envío**, haz clic en **Descargar fichero SEPA**.
2. Sube el fichero a la banca online de tu banco, en el apartado de remesas o ficheros SEPA.
3. De vuelta en Etendo, abre el desplegable de estado, junto a **Cancelar**, y elige **Enviada al banco**. Si te equivocas, puedes volver a **Pendiente de envío** desde el mismo desplegable.

Si necesitas el fichero otra vez, puedes volver a descargarlo desde la misma remesa.

<figure markdown="span">
  ![Remesa en Pendiente de envío con el botón Descargar fichero SEPA y el desplegable de estado abierto con las opciones Pendiente de envío, Enviada al banco y Cobrada](assets/como-crear-y-enviar-una-remesa-sepa-4.png)
  <figcaption>Remesa en Pendiente de envío, con el desplegable de estado abierto.</figcaption>
</figure>

## Registrar el cobro o el pago

Cuando el banco procese la remesa, cambia su estado a **Cobrada** o **Pagada** desde el desplegable de estado. Puedes hacerlo desde **Enviada al banco** o directamente desde **Pendiente de envío**. Es en este momento cuando Etendo registra los cobros o pagos en la cuenta, y el **Saldo pendiente** de las facturas pasa de **En remesa** a **Cobrada** o **Pagada**.

Si un cliente devuelve un recibo de una remesa de cobro:

1. En la remesa **Cobrada**, haz clic en **Devolver**.
2. En la ventana **Devolver recibos**, marca los recibos que devolvió el banco.
3. Escribe la **Fecha de devolución**. No puede ser posterior a hoy.
4. Haz clic en **Devolver**.

Etendo anula el cobro de esos recibos, que pasan a **Devuelto**, y su factura vuelve a mostrar el importe como saldo pendiente. La remesa pasa a **Cobrada parcialmente**.

<figure markdown="span">
  ![Ventana Devolver recibos con los recibos de la remesa, uno marcado para devolver, la Fecha de devolución y el aviso de que su factura vuelve a quedar pendiente de cobro](assets/como-crear-y-enviar-una-remesa-sepa-5.png)
  <figcaption>Ventana Devolver recibos con un recibo marcado para devolver.</figcaption>
</figure>

## Qué cambia en una remesa de pago

El proceso es el mismo, con estas diferencias:

- Seleccionas **facturas de compra** pendientes de pago, y cada línea muestra el **proveedor**.
- No necesitas **Identificador del acreedor** ni **Mandato SEPA**, y no eliges **Esquema de adeudo**.
- Al confirmar, las opciones de **Agrupación** son **Sin agrupar**, **Agrupar por proveedor** y **Agrupar por proveedor y vencimiento**.
- El fichero ordena a tu banco una transferencia a cada proveedor.
- Cuando el banco la procesa, la remesa pasa a **Pagada** y las facturas quedan pagadas. Las remesas de pago no tienen devoluciones.

<figure markdown="span">
  ![Remesa de pago (transferencia SEPA) en Pendiente, sin Esquema de adeudo ni Identificador del acreedor, con una factura de compra de un proveedor en Líneas](assets/como-crear-y-enviar-una-remesa-sepa-6.png)
  <figcaption>Remesa de pago en Pendiente: solo pide el IBAN de la cuenta y las líneas muestran al proveedor.</figcaption>
</figure>

## Reactivar una remesa

Mientras la remesa está **Pendiente de envío** o **Enviada al banco**, puedes hacer clic en **Reactivar** para volver a **Pendiente** y cambiar sus líneas. Si ya la enviaste al banco, Etendo te avisa de que el banco tiene el fichero: anula la orden en tu banco antes de reactivarla.

## Estados de una remesa

Una remesa se prepara en **Pendiente**. Al confirmarla pasa a **Pendiente de envío**, y desde ahí cambias su estado con el desplegable:

| Estado | Qué significa | Saldo pendiente de las facturas |
|---|---|---|
| **Pendiente** | En preparación, antes de confirmar. Puedes cambiar sus líneas. | Sin cambios |
| **Pendiente de envío** | Confirmada y bloqueada. El fichero está listo para descargar. | **En remesa** |
| **Enviada al banco** | Enviaste el fichero y esperas a que el banco la procese. | **En remesa** |
| **Cobrada** / **Pagada** | El banco la procesó y Etendo registró los cobros o pagos. | **Cobrada** / **Pagada** |
| **Cobrada parcialmente** | Registraste la devolución de uno o más recibos. Solo en remesas de cobro. | Las facturas devueltas vuelven a mostrar su importe |

!!! info "Qué no cubren las remesas SEPA"
    Las remesas SEPA son solo en euros. Los pagos en otras monedas o a países fuera de la zona SEPA necesitan una transferencia internacional.

---

## Artículos Relacionados

- [Gestionar pagos y cobros](../como-gestionar-pagos-y-cobros/como-gestionar-pagos-y-cobros.md)
- [Gestionar tus contactos](../../comercial/contactos/gestionar-tus-contactos/gestionar-tus-contactos.md)
- [Conciliar o desconciliar movimientos contra documentos](../como-conciliar-o-desconciliar-movimientos-contra-documentos/como-conciliar-o-desconciliar-movimientos-contra-documentos.md)

---
Esta obra está bajo la licencia :material-creative-commons: :fontawesome-brands-creative-commons-by: :fontawesome-brands-creative-commons-sa: [CC BY-SA 2.5 ES](https://creativecommons.org/licenses/by-sa/2.5/es/){target="_blank"} de [Futit Services S.L](https://etendo.software){target="_blank"}.
