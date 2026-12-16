---
title: Consultar el Reporte de Stock
status: beta
description: >-
    Consulta cuánto stock tienes y cuánto vale, por almacén, categoría o producto,
    en cualquier fecha, y compáralo con otra fecha.
tags:
    - Inventario
    - Stock
    - Informes
    - Almacén
    - Beta
    - Etendo
features: [dynamic-stock-report]
---

# Consultar el Reporte de Stock

El **Reporte de Stock** te dice qué tienes en tus almacenes y cuánto vale, a la fecha que elijas. Te sirve para revisar tu stock antes de un cierre, preparar un recuento o ver cuánto ha cambiado desde el mes pasado.

## Abre el informe

Ve a **[Inventario › Informes](https://app.etendo.ai/report-viewer?category=inventory){target="_blank"}** y haz clic en la tarjeta **Reporte de Stock**.

<figure markdown="span">
  ![Página Informes de Inventario con la tarjeta Reporte de Stock y los formatos PDF, XLSX y CSV](assets/consultar-el-reporte-de-stock-1.png)
  <figcaption>Inventario › Informes, con la tarjeta del Reporte de Stock.</figcaption>
</figure>

## Lee el informe

<figure markdown="span">
  ![Reporte de Stock agrupado por almacén, con el panel Personalizar informe a la izquierda, los indicadores de valor y productos, y la tabla de cada almacén con sus productos](assets/consultar-el-reporte-de-stock-2.png)
  <figcaption>Reporte de Stock de hoy, agrupado por almacén.</figcaption>
</figure>

Arriba tienes tres indicadores:

- **Valor del stock** — cuánto vale todo lo que tienes.
- **Productos con stock** — cuántos productos tienen existencias.
- **Productos sin stock** — cuántos productos están a cero.

Debajo, una tabla por grupo, por ejemplo por almacén, lista sus productos con la **Cantidad**, la **Unidad**, el **Coste** y el **Valor**. Al final hay una fila de **TOTALES**.

El valor se calcula con el coste medio de tus compras en la fecha del informe (coste medio ponderado).

## Ajusta lo que ves

Usa el panel **Personalizar informe**, a la izquierda. Los cambios se aplican al momento.

- **Stock a fecha** — la fecha del informe. Los atajos **Hoy**, **Fin mes ant.**, **Fin trim. ant.** y **Fin año ant.** la cambian con un clic.
- **Almacenes**, **Categorías** y **Productos** — acota el informe a los que elijas.
- **Incluir productos sin stock** — añade también los productos que están a cero.
- **Agrupar por** — **Almacén**, **Categoría**, **Producto** o **Sin agrupar**. Con **Y después por** puedes añadir un segundo nivel, por **Categoría** o por **Producto**.
- **Nivel**, **Expandir todo** y **Contraer todo** — cuánto detalle se ve de cada grupo.
- **Mostrar** — **Cantidad, unidad y valor**, solo **Cantidad y unidad**, o solo **Valor**.
- **Limpiar filtros** — vuelve al informe de partida.

Para ganar espacio, pliega el panel con la flecha de su esquina.

## Compara con otra fecha

En **Comparar con**, elige **Cierre del mes anterior**, **Misma fecha año anterior** u **Otra fecha…**, y en ese caso indica la **Fecha de comparación**.

<figure markdown="span">
  ![Reporte de Stock comparado con el día anterior, con las columnas de cantidad y valor de cada fecha y su variación](assets/consultar-el-reporte-de-stock-3.png)
  <figcaption>Comparación con el día anterior: el Saco de dormir baja 20 unidades y Tienda Centro aparece como nuevo.</figcaption>
</figure>

La tabla muestra la cantidad y el valor de las dos fechas, con su variación en unidades, en importe y en porcentaje. Si algo no existía en la fecha de comparación, aparece como **nuevo**. Los indicadores de arriba también muestran la diferencia. Para quitar la comparación, haz clic en la **×** junto a **Comparado con**.

## Mira de dónde sale una cantidad

Haz clic en la cantidad de un producto para ver sus movimientos en ese almacén.

<figure markdown="span">
  ![Panel Movimientos de stock de los Bastones de trekking en Almacén Principal, con el stock inicial, las entradas, las salidas, el stock final y la lista de movimientos](assets/consultar-el-reporte-de-stock-4.png)
  <figcaption>Movimientos de un producto en un almacén, desde el Reporte de Stock.</figcaption>
</figure>

El panel resume el stock al cierre del año anterior, las **Entradas**, las **Salidas**, el stock en la fecha del informe y el **Coste**. Debajo lista cada movimiento con su **Fecha**, **Tipo**, **Documento**, **Entrada**, **Salida** y **Saldo**. Puedes buscar un movimiento por su documento, el contacto o la fecha, y filtrar por tipo. Haz clic en una fila para abrir el documento que originó el movimiento.

## Descarga el informe

Para guardarlo o compartirlo, usa **PDF**, **Excel** o **CSV**, arriba a la derecha.

## Artículos Relacionados

- [Gestionar tus almacenes](../almacenes/index.md)
- [Consultar los movimientos de un producto](../productos/consultar-los-movimientos-de-un-producto/consultar-los-movimientos-de-un-producto.md)
- [Crear y gestionar inventarios físicos](../crear-y-gestionar-inventarios-fisicos/crear-y-gestionar-inventarios-fisicos.md)

---
Esta obra está bajo la licencia :material-creative-commons: :fontawesome-brands-creative-commons-by: :fontawesome-brands-creative-commons-sa: [CC BY-SA 2.5 ES](https://creativecommons.org/licenses/by-sa/2.5/es/){target="_blank"} de [Futit Services S.L](https://etendo.ai){target="_blank"}.
