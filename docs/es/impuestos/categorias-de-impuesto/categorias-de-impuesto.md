---
title: Categorías de Impuesto
description: Consulta las categorías de impuesto de Etendo, qué indica el nombre de cada una y cuál viene por defecto en tus productos nuevos.
tags:
    - Impuestos
    - Categoría de Impuesto
    - Productos
    - Referencia
    - Etendo
---

# Categorías de Impuesto

Una **categoría de impuesto** reúne los impuestos de una misma clase, por ejemplo el IVA general de los servicios. Cada producto lleva una, y con ella Etendo sabe qué impuesto aplicar en tus ventas y en tus compras de ese producto. Las categorías ya vienen creadas: en **[Impuestos > Categoría de Impuesto](https://app.etendo.ai/tax-category){target="_blank"}** las consultas para saber cuál elegir en cada producto.

## Vista Lista

<figure markdown="span">
  ![Lista Categoría de Impuesto con las columnas Nombre y Valor por defecto y categorías como IVA Normal ISP, IGIC Reducido, No Sujeto Bienes o IVA Normal Servicios](assets/categorias-de-impuesto-1.png)
  <figcaption>La lista muestra el nombre de cada categoría y si es la que viene por defecto.</figcaption>
</figure>

La lista tiene dos columnas:

- **Nombre** — el nombre de la categoría. Te dice a qué impuesto y a qué tipo de operación corresponde (ver la tabla de abajo).
- **Valor por defecto** — **Sí** en la categoría que se pone sola en cada producto nuevo. En la lista de fábrica es **IVA Normal**. Si un producto lleva otro impuesto, cámbialo en su ficha.

Para encontrar una categoría, haz clic en **Filtros** y busca por su nombre.

## Dónde Se Usa la Categoría

La categoría se elige en la ficha de cada producto, en el campo **Grupo de impuesto**. Cuando añades ese producto a un pedido o a una factura, Etendo propone para la línea un impuesto de esa categoría: el de ventas si vendes y el de compras si compras.

Por ejemplo, la categoría **IVA Normal Servicios** reúne, entre otros, **Servicios prestados nacional 21%** para tus ventas y **Prestación servicios nacional 21%** para tus compras. Para ver qué impuestos tiene cada categoría, abre **[Impuestos > Impuesto](https://app.etendo.ai/tax){target="_blank"}** y mira la columna **Categoría de Impuesto**.

Ver [Crear un producto](../../operaciones/inventario/productos/crear-un-producto/crear-un-producto.md).

## Cómo Leer el Nombre de una Categoría

El nombre combina el impuesto, el tipo (general, reducido, exento…) y, a veces, el tipo de operación:

| El nombre empieza o termina por | Qué significa | Ejemplo |
|---|---|---|
| **IVA**, **IGIC** o **IPSI** | El impuesto que aplicas, según el territorio fiscal de tu organización | **IVA Reducido**, **IGIC General** |
| **Normal** o **General**, **Reducido**, **Super Reducido**, **Incrementado**, **Cero** | El tipo, es decir, el porcentaje que aplica | **IVA Super Reducido** |
| **Exento** o **No Sujeto** | Operaciones que no pagan el impuesto | **Exento**, **No Sujeto Bienes** |
| **Servicios** | Servicios que prestas o que te prestan. Sin esta palabra, la categoría es para la venta o compra de bienes | **IVA Normal Servicios** |
| **Bienes Inversión** | Bienes que compras para usar en tu negocio durante años, como maquinaria | **IVA Normal Bienes Inversión** |
| **B.Inmuebles** | Venta o compra de inmuebles | **IVA Reducido B.Inmuebles** |
| **ISP** | Operaciones con inversión del sujeto pasivo: el impuesto lo declara quien compra, no quien vende | **IVA Normal ISP** |

Si no sabes qué categoría corresponde a un producto, consúltalo con tu asesor.

!!! warning "No cambies las categorías de fábrica"
    Cada categoría indica a tu sistema fiscal y a tus declaraciones cómo tratar las facturas que la usan. Si cambias una, el cambio afecta a todos los productos y facturas con esa categoría. Antes de tocarla, consúltalo con tu asesor.

!!! info "Para tu asesor"
    Cada categoría guarda su **Tipo de impuesto** (IVA, IGIC o IPSI), su **Tipo de transacción** (bienes, servicios o inmuebles) y su **Tipo de tasa**, además de la marca **Declarable SII**, que indica si las facturas con esa categoría se envían al [SII](../sii/sii.md). En la lista de fábrica, la única categoría sin esta marca es **No declarable SII**.

## Artículos Relacionados

- [Tipos de impuestos y sus porcentajes](../tipos-de-impuestos-y-sus-porcentajes/tipos-de-impuestos-y-sus-porcentajes.md)
- [Crear un producto](../../operaciones/inventario/productos/crear-un-producto/crear-un-producto.md)
- [Glosario de Impuestos](../glosario-de-impuestos/glosario-de-impuestos.md)

---
Esta obra está bajo la licencia :material-creative-commons: :fontawesome-brands-creative-commons-by: :fontawesome-brands-creative-commons-sa: [CC BY-SA 2.5 ES](https://creativecommons.org/licenses/by-sa/2.5/es/){target="_blank"} de [Futit Services S.L](https://etendo.ai){target="_blank"}.
