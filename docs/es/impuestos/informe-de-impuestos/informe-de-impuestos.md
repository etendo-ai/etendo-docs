---
title: Cómo consultar el Informe de Impuestos
status: beta
description: Consulta el IVA repercutido y soportado de un período, agrupado por impuesto, categoría o tasa, revisa las facturas de cada importe y descárgalo en PDF, Excel o CSV.
tags:
    - Impuestos
    - Informes
    - IVA
    - Informe de Impuestos
    - Etendo
---

# Cómo consultar el Informe de Impuestos

--8<-- "overrides/snippets/funcionalidad-beta.md"

El **Informe de Impuestos** reúne los impuestos de tus facturas de un período: cuánto IVA repercutiste en tus ventas, cuánto soportaste en tus compras y de qué facturas sale cada importe. Te sirve para revisar las cifras antes de preparar tus [declaraciones](../modelos-fiscales/modelos-fiscales.md) o para enviárselas a tu asesor.

## El Ejemplo de Este Artículo

Este artículo sigue a la misma distribuidora de productos lácteos que los artículos de los modelos fiscales. Antes de presentar el [Modelo 303](../modelo-303/modelo-303.md) del **cuarto trimestre de 2026**, revisa en el informe el IVA de sus ventas y sus compras de octubre a diciembre.

## Abrir el Informe

<figure markdown="span">
  ![Ventana Informes de la sección Impuestos con la tarjeta Informe de Impuestos y sus formatos PDF, XLSX y CSV](assets/informe-de-impuestos-1.png)
  <figcaption>En Impuestos > Informes tienes los informes de la sección.</figcaption>
</figure>

1. En el menú lateral, dentro de **Impuestos**, haz clic en **[Informes](https://app.etendo.ai/report-viewer?category=taxes){target="_blank"}**.
2. Haz clic en **Informe de Impuestos**.

Al abrirlo, el informe muestra las ventas del trimestre en curso hasta hoy. Los cambios que haces en el panel **Personalizar informe**, a la izquierda, se aplican al momento.

## Leer el Informe

<figure markdown="span">
  ![Informe de Impuestos del 1 de octubre al 31 de diciembre de 2026 con ventas y compras, los indicadores IVA repercutido, IVA soportado, Diferencia y Nº facturas, y los importes agrupados por impuesto](assets/informe-de-impuestos-2.png)
  <figcaption>Con ventas y compras a la vez, el informe muestra la diferencia entre el IVA repercutido y el soportado.</figcaption>
</figure>

Arriba ves el **Período**, el **Tipo de Transacción** y la agrupación del informe. Debajo están los indicadores, que cambian según las facturas que incluyas:

- **Solo ventas o solo compras** — **Base imponible**, **IVA repercutido** o **IVA soportado**, **Nº facturas** y **Nº contactos**.
- **Ventas y compras a la vez** — **IVA repercutido**, **IVA soportado**, **Diferencia** (el repercutido menos el soportado) y **Nº facturas**.

Pasa el ratón por el icono ⓘ de cada indicador para ver cómo se calcula. Las facturas rectificativas restan de las bases y del IVA.

La tabla separa **Compras / Pagos** de **Ventas / Cobros** y, dentro de cada bloque, agrupa los importes. Cada grupo indica cuántas facturas tiene y suma su **Base imponible** y su **Importe impuesto**. La columna **Importe total** es el total de cada factura completa: si una factura lleva dos impuestos, aparece en los dos grupos con su total.

En el ejemplo, la distribuidora ve las compras y las ventas del trimestre:

- **IVA repercutido** de 875,70 € en 5 facturas de venta.
- **IVA soportado** de 688,80 € en 2 facturas de compra.
- **Diferencia** de 186,90 €, el mismo importe **A ingresar** de su Modelo 303 del cuarto trimestre.

!!! info "Una cifra orientativa"
    La **Diferencia** te sirve para comprobar tus cifras, pero no sustituye al [Modelo 303](../modelo-303/modelo-303.md): la declaración la preparas y la presentas en [Modelos Fiscales](../modelos-fiscales/modelos-fiscales.md).

## Personalizar el Informe

En el panel **Personalizar informe** eliges qué facturas entran en el informe y cómo se agrupan. Para ocultarlo y ganar espacio, haz clic en la flecha de su esquina.

- **Periodo** — cambia las fechas **Desde** y **Hasta**, o usa los atajos **Mes**, **Trimestre** y **Año** para el período en curso hasta hoy. En **Ejercicio** eliges el año del informe.
- **Tipo de Fecha** — **Fecha Contable** o **Fecha de Operación**: la fecha con la que una factura entra en el período.
- **Filtros** — limita el informe a uno o varios **Contacto**, **Impuesto** o **Categoría de Impuesto**. Al hacer clic en cada filtro, se abre una lista con un buscador para marcar los que quieras.
- **Alcance** — en **Tipo de Transacción** eliges **Ventas / Cobros**, **Compras / Pagos** o **Ambos**.
- **Agrupación** — en **Agrupar por** eliges cómo se agrupan las filas: por **Impuesto**, por **Categoría de impuesto** (por ejemplo, *IVA Normal* o *IVA Super Reducido*) o por **Tasa y contacto**, que separa cada porcentaje por contacto. **Expandir todo** y **Contraer todo** abren o cierran todos los grupos.

Para volver a la configuración inicial, haz clic en **Limpiar filtros**.

En el ejemplo, la distribuidora escribe en **Hasta** el 31/12/2026 para ver el trimestre completo y, en **Tipo de Transacción**, elige **Ambos**.

## Ver las Facturas de Cada Importe

<figure markdown="span">
  ![Grupo Entregas IVA 10 % abierto con las facturas FV1000101 y FV1000102 a Distribuciones Serrano SL, sus fechas, NIF, país, región, base, impuesto y total](assets/informe-de-impuestos-3.png)
  <figcaption>Al abrir un grupo ves cada factura con su contacto y sus importes.</figcaption>
</figure>

1. Haz clic en la flecha de un grupo para ver sus facturas.
2. Revisa en cada fila el número de la factura en **Concepto / Nº Doc.**, el **Tipo Doc.**, la **Fecha Doc.**, la **Fecha Contable**, el **Contacto** con su **NIF/CIF**, **País** y **Región**, y sus importes.
3. Haz clic en el número de una factura para abrirla en una pestaña nueva.

Para encontrar una factura, escríbela en el buscador **Buscar por nº de documento, contacto, NIF o importe**. Con el selector de al lado, ordenas las facturas por fecha o por base imponible.

En el ejemplo, la distribuidora abre **Entregas IVA 10%** y comprueba que sus 464,00 € de IVA salen de dos facturas de venta a Distribuciones Serrano SL, de octubre y de noviembre.

## Descargar el Informe

Arriba a la derecha tienes **PDF**, **Excel** y **CSV** para descargar el informe en el formato que necesites, por ejemplo para enviárselo a tu asesor.

## Artículos Relacionados

- [Modelos Fiscales](../modelos-fiscales/modelos-fiscales.md)
- [Modelo 303](../modelo-303/modelo-303.md)
- [Tipos de impuestos y sus porcentajes](../tipos-de-impuestos-y-sus-porcentajes/tipos-de-impuestos-y-sus-porcentajes.md)
