---
title: Añadir pagos a tu factura de compra
description: Registra uno o varios pagos a un proveedor sobre una factura de compra confirmada y sigue lo que queda pendiente hasta saldarla.
tags:
  - Factura de Compra
  - Pagos
  - Compras
  - Operaciones
  - Etendo
---

# Añadir pagos a tu factura de compra

Sigue esta guía cuando necesites registrar uno o varios pagos a un proveedor sobre una factura ya confirmada, y hacer seguimiento del importe pendiente hasta saldarla por completo.

**Antes de empezar**, necesitas una [factura de compra](../registrar-una-factura-de-compra/registrar-una-factura-de-compra.md) en estado **Completado**: mientras esté en Borrador, la opción de añadir pagos no está disponible.

## Registrar un pago

1. Abre la factura desde la vista lista o desde la vista detalle. En la cabecera del detalle, junto a los botones de cabecera, encuentras una etiqueta con el saldo pendiente de la factura, por ejemplo **Pendiente · 632,47 €**. Haz clic en esa etiqueta para gestionar los pagos.

    <figure markdown="span">
      ![Detalle de la factura de compra con la etiqueta Pendiente en la cabecera](assets/pendiente.png)
      <figcaption>La etiqueta Pendiente · 632,47 € en la cabecera del detalle da acceso a los pagos de la factura.</figcaption>
    </figure>

2. Se abre la ventana **Pagos de la factura**. Si todavía no has registrado ningún pago, la lista aparece vacía y solo ves el botón **Añadir pago**.

    <figure markdown="span">
      ![Ventana Pagos de la factura sin pagos registrados todavía](assets/pagos-vacio.png)
      <figcaption>Ventana Pagos de la factura recién abierta, sin pagos registrados y con el botón Añadir pago.</figcaption>
    </figure>

3. Haz clic en **Añadir pago** para abrir la ventana de **Nuevo pago**. Allí se muestran cuatro datos principales de referencia:
    - **Proveedor** — el proveedor al que se le paga.
    - **Factura** — el número de la factura sobre la que se registra el pago.
    - **Estado** — el estado del propio pago que estás creando, no el de la factura. Este pago siempre empieza en Borrador y cambia de estado cuando lo confirmas. El estado de la factura (Completado) se muestra aparte, en la cabecera del detalle de la factura, y no cambia por este motivo.
    - **Pendiente** — el importe que todavía queda por pagar de la factura.

4. Completa los campos del pago:
    - **Importe** — viene con el importe total pendiente de la factura. Puedes cambiarlo si haces un pago parcial.
    - **Fecha** — viene con la fecha de hoy.
    - **Método de pago** — viene de la ficha de la factura. Puedes cambiarlo solo para este pago.
    - **Cuenta** — cuenta bancaria o de caja desde la que haces el pago. Viene de la factura y puedes cambiarla solo para este pago.
    - **Tasa de conversión** e **Importe en moneda de la cuenta** — solo aparecen si la factura está en una moneda distinta a la de la cuenta elegida. Convierten el importe pagado a la moneda de esa cuenta.
    - Panel de resumen **Total factura / Dinero / Aplicado / Diferencia** (o **Total factura / Dinero / A favor / Aplicado** si aplicas crédito disponible, ver más abajo) — muestra si el importe indicado cubre exactamente el total pendiente. El enlace **Igualar** ajusta el importe aplicado para que la diferencia quede en 0,00.

### Pago en efectivo

Si eliges una cuenta de tipo caja (por ejemplo *Caja Oficina Central*), completa Importe, Fecha, Método de pago y Cuenta, revisa el resumen y confirma.

<figure markdown="span">
  ![Ventana Nuevo pago con método Efectivo y cuenta Caja Oficina Central](assets/efectivo.png)
  <figcaption>Ventana Nuevo pago con método Efectivo y cuenta Caja Oficina Central, lista para confirmar. Debajo aparece el saldo a favor disponible del proveedor, sin usar.</figcaption>
</figure>

Haz clic en **Confirmar** para registrar el pago.

### Aplicar saldo a favor y crédito disponible

Si el proveedor tiene [facturas rectificativas](../registrar-una-factura-rectificativa/registrar-una-factura-rectificativa.md) con saldo a favor disponible, la ventana muestra también la sección **Saldo a favor y crédito disponible**, con la lista de esos documentos (número, fecha e importe disponible). Esta sección puede aparecer tanto en un pago en efectivo como en uno por transferencia.

Marca la casilla de uno o varios documentos para aplicar ese crédito al pago. Puedes consumir el saldo disponible total o parcialmente. Al marcarlo, el importe que queda por pagar en efectivo o por transferencia (**Dinero**) se reduce en la misma medida, y el panel de conciliación pasa a mostrar Total factura = Dinero + A favor = Aplicado.

<figure markdown="span">
  ![Ventana Nuevo pago en efectivo con saldo a favor de una factura rectificativa aplicado](assets/saldo-a-favor.png)
  <figcaption>Ventana Nuevo pago con la factura rectificativa FCR1000000 (132,86 € disponibles) marcada: el Dinero a pagar en efectivo baja a 499,61 € y el panel de conciliación muestra Total factura = Dinero + A favor = Aplicado.</figcaption>
</figure>

Esto te permite combinar el crédito de una factura rectificativa con un pago en efectivo o por transferencia por el importe restante.

### Pago por transferencia bancaria

Al elegir **Transferencia bancaria**, la ventana se comporta de una forma u otra según si la cuenta bancaria que eliges tiene o no una **conexión bancaria** activa en Etendo:

- **Cuenta sin conexión bancaria** — el pago ya lo hiciste por tu cuenta (por ejemplo, hiciste la transferencia desde la web o la app de tu banco) y en Etendo solo dejas constancia de que se realizó. La ventana no añade ningún campo adicional: completa Importe, Fecha, Método de pago y Cuenta, revisa el panel de conciliación y confirma con el botón **Confirmar**, igual que en un pago en efectivo.
- **Cuenta con conexión bancaria** — Etendo puede iniciar la transferencia por ti, sin que la hagas primero por tu cuenta. En este caso la ventana añade la sección **Transferencia bancaria** con estos campos:

    - **Plantilla de pago** — el estándar de transferencia a usar, por ejemplo *Single Euro Payments Area (SEPA)*, el formato europeo común para transferencias en euros.
    - **IBAN Destino** — la cuenta bancaria del proveedor a la que se transfiere el dinero.
    - Un aviso con el importe exacto que se transferirá, indicando que el banco solicitará una autorización mediante **SCA** (Autenticación Reforzada de Cliente): la verificación de seguridad adicional que piden los bancos, normalmente desde la app del banco o por SMS, antes de dar por buena la transferencia.

    <figure markdown="span">
      ![Ventana Nuevo pago con método Transferencia bancaria y cuenta con conexión bancaria](assets/transferencia.png)
      <figcaption>Ventana Nuevo pago con la cuenta Santander - EUR (con conexión bancaria activa): sección Transferencia bancaria con plantilla SEPA, IBAN Destino y aviso de transferencia de 97,00 € con autorización SCA.</figcaption>
    </figure>

    En este caso, el botón final ya no es **Confirmar** sino **Continuar al banco**: al hacer clic, se inicia el proceso de autorización con tu banco.

## Efecto sobre la factura

Cada vez que confirmas un pago, la ventana **Pagos de la factura** se actualiza: muestra el Proveedor, el Importe total, el Saldo pendiente y la lista de pagos ya registrados, con su número de documento, fecha, método, estado e importe. Cada pago tiene su propio estado, por ejemplo **Pago depositado**.

<figure markdown="span">
  ![Ventana Pagos de la factura tras confirmar un pago en efectivo con saldo a favor aplicado](assets/pago-depositado.png)
  <figcaption>Ventana Pagos de la factura después de confirmar el pago en efectivo con el saldo a favor aplicado: el pago aparece con estado Pago depositado y el saldo pendiente queda en 0,00 €.</figcaption>
</figure>

Cuando el saldo pendiente llega a 0, la etiqueta de la cabecera de la factura cambia de **Pendiente · importe** a **Pagado**.

<figure markdown="span">
  ![Detalle de la factura de compra con la etiqueta Pagado en la cabecera](assets/pagada.png)
  <figcaption>Detalle de la factura de compra con la etiqueta Pagado · 632,47 € en la cabecera, tras completar el pago.</figcaption>
</figure>

!!! info "Pagos parciales"
    Puedes registrar varios pagos parciales hasta cubrir el total de la factura. El Saldo pendiente se reduce con cada pago confirmado, y puedes repetir el paso **Añadir pago** desde la ventana **Pagos de la factura** tantas veces como necesites.

## Artículos Relacionados

- [Registrar una factura de compra](../registrar-una-factura-de-compra/registrar-una-factura-de-compra.md)
- [Gestionar tus facturas de compra](../gestionar-tus-facturas-de-compra/gestionar-tus-facturas-de-compra.md)

---
Esta obra está bajo la licencia :material-creative-commons: :fontawesome-brands-creative-commons-by: :fontawesome-brands-creative-commons-sa: [CC BY-SA 2.5 ES](https://creativecommons.org/licenses/by-sa/2.5/es/){target="_blank"} de [Futit Services S.L](https://etendo.ai){target="_blank"}.
