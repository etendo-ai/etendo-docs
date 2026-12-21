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
- **Productos con stock** — cuántos productos tienen existencias, sobre el total de tus productos.
- **Productos sin stock** — cuántos productos están a cero. Debajo verás cuántos de ellos no tienen historial de stock y el enlace **Mostrarlos en la tabla**.

Debajo, una tabla por grupo, por ejemplo por almacén, lista sus productos con la **Cantidad**, la **Unidad**, el **Coste** y el **Valor**. Al final hay una fila de **TOTALES**.

El **Valor** de cada producto es su cantidad en stock por su coste estándar.

### Productos sin historial de stock

Son productos que nunca han tenido entradas ni salidas en ningún almacén, por ejemplo uno que acabas de crear y todavía no has recibido. No aparecen en la tabla hasta que haces clic en **Mostrarlos en la tabla** o marcas **Incluir productos sin stock**.

Entonces se muestran al final, en el grupo **Sin historial de stock**, con la etiqueta **Sin historial de stock**, la cantidad a 0 y sin coste ni valor. Si alguno debería tener existencias, registra su stock inicial con un [inventario físico](../crear-y-gestionar-inventarios-fisicos/crear-y-gestionar-inventarios-fisicos.md).

## Ajusta lo que ves

Usa el panel **Personalizar informe**, a la izquierda. Los cambios se aplican al momento.

- **Stock a fecha** — la fecha del informe. Los atajos **Hoy**, **Fin mes ant.**, **Fin trim. ant.** y **Fin año ant.** la cambian con un clic.
- **Almacenes**, **Categorías** y **Productos** — acota el informe a los que elijas.
- **Incluir productos sin stock** — añade también los productos que están a cero, y los que no tienen historial de stock en su propio grupo.
- **Agrupar por** — **Almacén**, **Categoría**, **Producto** o **Sin agrupar**. Con **Y después por** puedes añadir un segundo nivel, por **Categoría** o por **Producto**.
- **Nivel** (**1** o **2**), **Expandir todo** y **Contraer todo** — cuánto detalle se ve de cada grupo.
- **Mostrar** — **Cantidad, unidad y valor**, solo **Cantidad y unidad**, o solo **Valor**.
- **Limpiar filtros** — vuelve al informe de partida: el stock de hoy, agrupado por almacén, sin productos a cero y sin comparación.

Para ganar espacio, pliega el panel con la flecha de su esquina.

## Compara con otra fecha

En **Comparar con**, elige **Cierre del mes anterior**, **Misma fecha año anterior** u **Otra fecha…**, y en ese caso indica la **Fecha de comparación**. Para dejar sitio a las columnas, Etendo pliega el panel **Personalizar informe**; ábrelo de nuevo con la flecha de la izquierda.

<figure markdown="span">
  ![Reporte de Stock comparado con otra fecha, con las columnas de cantidad, coste y valor de cada fecha y su variación, y dos productos marcados como Agotado](assets/consultar-el-reporte-de-stock-3.png)
  <figcaption>Comparación con el 16/12/2026: la Tienda de campaña 2 plazas y el Hornillo de gas compacto de Tienda Centro se han agotado.</figcaption>
</figure>

La tabla muestra la cantidad y el valor de las dos fechas, con su variación en unidades, en importe y en porcentaje. Si algo no existía en la fecha de comparación, aparece como **nuevo**. Si un producto tenía stock en la fecha de comparación y ahora está a cero, lleva la etiqueta **Agotado**. Los indicadores de arriba también muestran la diferencia. Para quitar la comparación, haz clic en la **×** junto a **Comparado con**.

## Mira de dónde sale una cantidad

Haz clic en la cantidad de un producto para ver sus movimientos en ese almacén.

<figure markdown="span">
  ![Panel Movimientos de stock de los Bastones de trekking en Almacén Principal, con el stock inicial, las entradas, las salidas, el stock final y la lista de movimientos con todas sus columnas](assets/consultar-el-reporte-de-stock-4.png)
  <figcaption>Movimientos de un producto en un almacén, desde el Reporte de Stock.</figcaption>
</figure>

El panel resume el stock al cierre del año anterior, las **Entradas**, las **Salidas**, el stock en la fecha del informe y el **Coste**, y te confirma si el stock final coincide con las unidades del informe. Debajo lista cada movimiento con su **Fecha**, **Tipo**, **Documento**, **Entrada**, **Salida**, **Coste de la transacción** y **Stock resultante**. Si no ves todas las columnas, ensancha el panel arrastrando su borde izquierdo. Arriba de la lista puedes ver solo las **Entradas** o las **Salidas** y acotar por periodo (por defecto, **Todo el tiempo**). Haz clic en una fila para abrir el documento que originó el movimiento.

## Descarga el informe

Para guardarlo o compartirlo, usa **PDF**, **Excel** o **CSV**, arriba a la derecha.

## Artículos Relacionados

- [Gestionar tus almacenes](../almacenes/index.md)
- [Consultar los movimientos de un producto](../productos/consultar-los-movimientos-de-un-producto/consultar-los-movimientos-de-un-producto.md)
- [Crear y gestionar inventarios físicos](../crear-y-gestionar-inventarios-fisicos/crear-y-gestionar-inventarios-fisicos.md)

---
Esta obra está bajo la licencia :material-creative-commons: :fontawesome-brands-creative-commons-by: :fontawesome-brands-creative-commons-sa: [CC BY-SA 2.5 ES](https://creativecommons.org/licenses/by-sa/2.5/es/){target="_blank"} de [Futit Services S.L](https://etendo.ai){target="_blank"}.
