---
title: Cómo consultar la antigüedad de cobros y pagos
status: beta
description: >-
    Consulta en Etendo cuánto te deben tus clientes y cuánto debes a tus
    proveedores, separado por días de retraso, con los datos a hoy y filtros
    que se aplican al momento.
tags:
    - Tesorería
    - Informes
    - Antigüedad de cobros
    - Antigüedad de pagos
    - Etendo
features: [treasury-aging-reports]
---

# Cómo consultar la antigüedad de cobros y pagos

Los informes de antigüedad te muestran el importe pendiente de tus facturas separado por los días que lleva vencido. Hay dos:

- **Antigüedad de Cobros**: lo que te deben tus clientes por facturas de venta.
- **Antigüedad de Pagos**: lo que debes a tus proveedores por facturas de compra.

Al abrir el informe ya ves la situación a hoy. Si cambias la fecha o un filtro, el informe se actualiza al momento, sin tener que volver a generarlo.

Este artículo usa **Antigüedad de Cobros** como ejemplo. **Antigüedad de Pagos** funciona igual, con proveedores en lugar de clientes.

## Abrir el informe

<figure markdown="span">
  ![Informe Antigüedad de Cobros con el panel Personalizar informe a la izquierda y la tabla de clientes con sus importes por tramos y la fila Total](assets/como-consultar-la-antiguedad-de-cobros-y-pagos-1.png)
  <figcaption>Antigüedad de Cobros a la fecha de hoy.</figcaption>
</figure>

1. En el menú lateral, dentro de **Tesorería**, haz clic en **[Informes](https://app.etendo.ai/report-viewer?category=treasury){target="_blank"}**. Está justo debajo de **Condiciones de pago**.
2. Haz clic en **Antigüedad de Cobros** o en **Antigüedad de Pagos**.

El informe se abre con los datos a la fecha de hoy. Cada fila es un contacto, con su importe pendiente repartido en columnas según los días de retraso. Para encontrar uno, escríbelo en **Buscar por contacto o nº de documento**.

## Qué muestra cada columna

| Columna | Qué incluye |
|:--------|:------------|
| **Actual** | Importe pendiente que aún no ha llegado a su vencimiento. |
| **1-30**, **30-60**, **60-90**, **90-120** | Importe vencido hace ese número de días. |
| **>120** | Importe vencido hace más de 120 días. |
| **Total** | Todo lo pendiente del contacto: la suma de las columnas anteriores. |
| **Crédito** | Cobros o pagos del contacto que todavía no están aplicados a ninguna factura. |
| **Neto** | **Total** menos **Crédito**: lo que de verdad está pendiente. |

Los días se cuentan desde el vencimiento de cada factura hasta la fecha del informe. Las facturas rectificativas restan, por eso pueden aparecer importes negativos.

## Cambiar la fecha o los filtros

<figure markdown="span">
  ![Panel Personalizar informe con la fecha Hasta en el fin del mes anterior y dos contactos seleccionados, y la tabla filtrada a esos dos clientes](assets/como-consultar-la-antiguedad-de-cobros-y-pagos-2.png)
  <figcaption>Informe al cierre del mes anterior, solo para dos clientes.</figcaption>
</figure>

Usa el panel **Personalizar informe**, a la izquierda. Cada cambio se aplica al momento. Para ocultarlo y ganar espacio, haz clic en la flecha de su esquina.

- **Periodo** — en **Hasta** eliges la fecha a la que se calcula el informe. Tienes los atajos **Hoy**, **Fin mes ant.**, **Fin trim. ant.** y **Fin año ant.**
- **Alcance** — en **Contacto** puedes elegir uno o varios clientes o proveedores. Marca **Solo vencido** para ver solo lo que ya ha vencido.
- **Tramos de antigüedad** — cambia los días de **Días Tramo 1** a **Días Tramo 4** si quieres otros tramos. Por defecto son 30, 60, 90 y 120.

Arriba de la tabla ves la fecha y los filtros que tienes aplicados. Para quitarlos y volver a la fecha de hoy, haz clic en **Limpiar filtros**.

## Ver las facturas de un contacto

<figure markdown="span">
  ![Informe con todos los contactos desplegados: debajo de cada cliente, sus facturas pendientes con el número, la fecha y el importe en su tramo](assets/como-consultar-la-antiguedad-de-cobros-y-pagos-3.png)
  <figcaption>Facturas pendientes de cada cliente.</figcaption>
</figure>

1. Haz clic en la flecha de un contacto, o en **Expandir todo** dentro de **Detalle**. Debajo ves sus facturas pendientes, con el número, la **Fecha documento** y la columna en la que cae cada una.
2. Haz clic en el número de una factura para abrirla.

Para volver a ver solo los contactos, haz clic en **Contraer todo**.

## Descargar el informe

Arriba a la derecha tienes **PDF**, **Excel** y **CSV**. El archivo descargado respeta la fecha y los filtros que tengas aplicados.

## Artículos Relacionados

- [Gestionar pagos y cobros](../como-gestionar-pagos-y-cobros/como-gestionar-pagos-y-cobros.md)
- [Cómo configurar las condiciones de pago](../como-configurar-las-condiciones-de-pago/como-configurar-las-condiciones-de-pago.md)
- [Cómo consultar los informes financieros](../../finanzas/como-consultar-los-informes-financieros/como-consultar-los-informes-financieros.md)

---
Esta obra está bajo la licencia :material-creative-commons: :fontawesome-brands-creative-commons-by: :fontawesome-brands-creative-commons-sa: [CC BY-SA 2.5 ES](https://creativecommons.org/licenses/by-sa/2.5/es/){target="_blank"} de [Futit Services S.L](https://etendo.software){target="_blank"}.
