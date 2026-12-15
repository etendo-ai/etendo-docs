---
title: Consultar los movimientos de un producto
status: beta
description: >-
    Revisa en la pestaña Movimientos de un producto cada entrada y salida de
    stock, con su documento, su almacén, su costo y el stock que quedó después.
tags:
    - Producto
    - Inventario
    - Stock
    - Movimientos
    - Beta
    - Etendo
features: [product-movements-tab]
---

# Consultar los movimientos de un producto

La pestaña **Movimientos** de la ficha de un producto reúne todas las entradas y salidas que cambiaron su stock: compras, ventas, devoluciones, inventarios, consumos internos y movimientos entre almacenes. Úsala cuando el stock de un producto no te cuadre y quieras ver qué pasó, sin abrir los documentos uno a uno.

La pestaña solo aparece en los productos **almacenables**. Es de solo lectura: muestra los movimientos que generaron tus documentos, pero no deja crearlos, cambiarlos ni borrarlos desde aquí.

## Abrir la pestaña Movimientos

1. Accede a **[Inventario > Producto](https://app.etendo.ai/product){target="_blank"}** y abre el producto.
2. Haz clic en la pestaña **Movimientos**, debajo de los datos del producto.

También puedes hacer clic en **Ver movimientos**, debajo del gráfico del panel de stock. La pestaña se abre con el mismo periodo que tengas elegido en el panel.

<figure markdown="span">
  ![Pestaña Movimientos de un producto con los filtros, la tabla de movimientos y la fila Total del período](assets/consultar-los-movimientos-de-un-producto-1.png)
  <figcaption>Pestaña Movimientos: cada fila es una entrada o una salida de stock, con el total del periodo abajo.</figcaption>
</figure>

## Qué muestra cada movimiento

| Columna | Qué muestra |
|---|---|
| **Fecha** | El día y la hora en que se procesó el movimiento. |
| **Tipo** | Qué clase de movimiento es (ver [Tipos de movimiento](#tipos-de-movimiento)) y, al lado, el documento que lo generó. Haz clic en el documento para abrirlo en una pestaña nueva. |
| **Almacén** | El almacén donde entró o de donde salió el stock. |
| **Cantidad** | Las unidades que entraron (en verde, con **+**) o salieron (en rojo, con **−**). |
| **Costo de la transacción** | Lo que vale el movimiento: la cantidad por el costo unitario que tenía el producto en ese momento. |
| **Stock resultante** | El stock total del producto que quedó después del movimiento. |

Por defecto los movimientos más recientes aparecen primero. Haz clic en el título de **Fecha**, **Tipo**, **Almacén**, **Cantidad** o **Costo de la transacción** para ordenar por esa columna; vuelve a hacer clic para invertir el orden.

Al final de la tabla, la fila **Total del período** indica cuántos movimientos hay y la suma de sus cantidades: en verde si en el periodo entró más de lo que salió, y en rojo si salió más. Suma todos los movimientos que cumplen los filtros, también los que todavía no ves en pantalla.

## Filtrar los movimientos

Encima de la tabla tienes tres filtros que puedes combinar:

- **Todos / Entradas / Salidas** — muestra todos los movimientos, solo los que suman stock o solo los que lo restan.
- **Periodo** — por defecto, **Últimos 7 días**. Puedes elegir **Hoy**, **Ayer**, **Últimos 30 días**, **Últimos 3 meses**, **Últimos 6 meses**, **Últimos 12 meses**, **Todo el tiempo** o **Personalizado**, para marcar un día o un rango de fechas en el calendario y hacer clic en **Aplicar**.
- **Almacén** — por defecto, **Todos los almacenes**. Elige uno para ver solo sus movimientos.

<figure markdown="span">
  ![Selector de periodo de la pestaña Movimientos con los rangos rápidos y el calendario](assets/consultar-los-movimientos-de-un-producto-2.png)
  <figcaption>Selector de periodo, con los rangos rápidos a la izquierda y el calendario para elegir fechas concretas.</figcaption>
</figure>

## Tipos de movimiento

Cada tipo lleva una etiqueta de color: verde si suma stock, naranja si lo resta y gris para los movimientos entre almacenes.

| Tipo | Cantidad | Cuándo aparece |
|---|---|---|
| **Albarán de compra** | + | Recibes mercancía de un proveedor con un [albarán de compra](../../../compras/crear-y-gestionar-albaranes-de-compra/crear-y-gestionar-albaranes-de-compra.md). |
| **Devolución a proveedor** | − | Le devuelves mercancía a un proveedor con una [devolución de compra](../../../compras/crear-una-devolucion-de-compra/crear-una-devolucion-de-compra.md). |
| **Albarán de venta** | − | Entregas mercancía a un cliente con un [albarán de venta](../../../../comercial/ventas/crear-y-gestionar-albaranes/crear-y-gestionar-albaranes.md). |
| **Devolución de cliente** | + | Un cliente te devuelve mercancía con una [devolución de venta](../../../../comercial/ventas/crear-y-gestionar-devoluciones/crear-y-gestionar-devoluciones.md). |
| **Entrada de inventario** | + | Un [inventario físico](../../crear-y-gestionar-inventarios-fisicos/crear-y-gestionar-inventarios-fisicos.md) encuentra más unidades de las registradas. |
| **Salida de inventario** | − | Un [inventario físico](../../crear-y-gestionar-inventarios-fisicos/crear-y-gestionar-inventarios-fisicos.md) encuentra menos unidades de las registradas. |
| **Transferencia entre almacenes** | − y + | Un [movimiento entre almacenes](../../crear-y-gestionar-movimientos-entre-almacenes/crear-y-gestionar-movimientos-entre-almacenes.md). Genera dos filas: la salida del almacén de origen y la entrada en el de destino. |
| **Consumo interno** | − o + | Un [consumo interno](../../crear-y-gestionar-consumos-internos/crear-y-gestionar-consumos-internos.md), por ejemplo mercancía dañada o de uso propio. |

## Artículos Relacionados

- [Gestionar tus productos](../index.md)
- [Gestionar tus almacenes](../../almacenes/index.md)
- [Crear y gestionar inventarios físicos](../../crear-y-gestionar-inventarios-fisicos/crear-y-gestionar-inventarios-fisicos.md)

---
Esta obra está bajo la licencia :material-creative-commons: :fontawesome-brands-creative-commons-by: :fontawesome-brands-creative-commons-sa: [CC BY-SA 2.5 ES](https://creativecommons.org/licenses/by-sa/2.5/es/){target="_blank"} de [Futit Services S.L](https://etendo.ai){target="_blank"}.
