---
title: Gestionar tus productos
description: Consulta tus productos en Inventario > Producto, filtra y exporta la lista, y revisa en la ficha de cada uno sus precios, su costo, sus movimientos y su stock por almacén.
tags:
    - Productos
    - Inventario
    - Stock
    - Etendo
---

# Gestionar tus productos

La ventana **[Inventario > Producto](https://app.etendo.ai/product){target="_blank"}** reúne todo lo que compras y vendes: cada línea de un presupuesto, pedido, albarán o factura usa un producto de esta lista. Este artículo repasa la vista lista, la ficha de un producto y las acciones que tienes en cada una. Para dar de alta uno nuevo, consulta [Crear un producto](crear-un-producto/crear-un-producto.md).

## Vista lista

<figure markdown="span">
  ![Vista lista de Producto con las columnas Identificador / Nombre, Categoría, Unidad, Tipo, Venta, Compra, Costo y Stock](assets/que-es-productos-1.png)
  <figcaption>Vista lista de Producto, con el precio de venta y de compra, el costo y el stock de cada producto.</figcaption>
</figure>

La lista muestra estas columnas:

| Columna | Qué muestra |
|---|---|
| **Identificador / Nombre** | El nombre del producto y, debajo, su código. |
| **Categoría** | La [categoría de producto](crear-una-categoria-de-producto/crear-una-categoria-de-producto.md) a la que pertenece. |
| **Unidad** | La unidad en la que lo compras y lo vendes, por ejemplo **Unidad** o **Kilogramo**. |
| **Tipo** | **Artículo**, **Servicio**, **Recurso** o **Gasto**. |
| **Venta** y **Compra** | El precio del producto en tu tarifa de venta y en tu tarifa de compra principales. |
| **Costo** | El costo vigente del producto. Si no tiene ninguno definido, verás un guion. |
| **Stock** | La cantidad disponible, sumando todos tus almacenes. Es un valor calculado: el icono junto al título te avisa de que puede tardar un poco en actualizarse. Para ver el detalle por almacén, abre el producto o el [almacén](../almacenes/index.md). |

En la barra superior tienes:

- **Filtros** — filtra la lista por una o varias condiciones, por ejemplo por categoría o por tipo. Puedes guardar tus filtros en **Mis filtros** para usarlos otra vez.
- **Columnas** y **Guardar vista** *(beta)* — elige qué columnas ver y en qué orden, y guarda esa configuración. Consulta [Cómo personalizar las columnas de una tabla](../../../primeros-pasos/personalizar-columnas/personalizar-columnas.md).
- **Vista lista** y **vista de cuadrícula** — la cuadrícula muestra la imagen de cada producto, útil para reconocerlos de un vistazo.
- **Ordenar por** — ordena por nombre, categoría, unidad, tipo, venta, compra, costo o stock.
- **Actualizar** — actualiza la lista con los últimos cambios.
- **Importar** — da de alta muchos productos a la vez desde un archivo. Consulta [Importar productos](importar-productos/importar-productos.md).
- **Exportar** — descarga la lista en **CSV** o en **Excel**.
- **+ Nuevo producto** — abre el formulario de un producto nuevo.

Al pasar el cursor sobre una fila aparecen los accesos **Editar** y **Eliminar**.

## Ficha del producto

<figure markdown="span">
  ![Ficha de un producto con el formulario, la imagen, las pestañas Precio, Costo, Contabilidad, Movimientos y Adjuntos y el panel de stock](assets/que-es-productos-2.png)
  <figcaption>Ficha de un producto: datos principales, imagen, pestañas y, a la derecha, el panel de stock.</figcaption>
</figure>

Al abrir un producto ves su ficha, lista para editar:

- **Datos principales** — **Código**, **Nombre**, **Tipo**, **Categoría**, **Unidad**, **Grupo de impuesto**, las casillas **Almacenable**, **Retornable** y **Activo**, y la **Descripción**. Consulta qué es cada uno en [Crear un producto](crear-un-producto/crear-un-producto.md).
- **Imagen del producto** — arrastra una imagen o selecciónala (JPEG, JPG o PNG, hasta 30 MB).
- **Pestaña Precio** — los precios del producto en cada tarifa, separados en **Venta** y **Compra**. Consulta [Gestionar tarifas de producto](gestionar-tarifas-de-producto/gestionar-tarifas-de-producto.md).
- **Pestaña Costo** — el costo del producto, con su **Fecha de inicio** y su **Fecha de expiración**. Para añadir uno, haz clic en **+ Añadir Costo**.
- **Pestaña Contabilidad** — las cuentas contables del producto: **Inmovilizado del producto**, **Gastos del producto**, **Ingresos por el producto**, **Costo del producto** y **Desviación pr. factura**.
- **Pestaña Movimientos** *(beta)* — cada entrada y salida de stock del producto, con su documento, su almacén y el stock que quedó. Solo aparece en los productos almacenables. Consulta [Consultar los movimientos de un producto](consultar-los-movimientos-de-un-producto/consultar-los-movimientos-de-un-producto.md).
- **Pestaña Adjuntos** — archivos asociados al producto, como fichas técnicas o certificados.

!!! warning "Define el costo de los productos que almacenas"
    Si un producto no tiene costo, la ficha muestra el aviso «Sin costo definido no se podrán calcular los costes ni contabilizar los movimientos de este producto». Añade una línea en la pestaña **Costo** para que tu stock quede valorado.

### Panel de stock

A la derecha de la ficha tienes el stock del producto y cómo ha cambiado. Arriba eliges el periodo: **Últimos 3 meses**, **Últimos 6 meses** o **Últimos 12 meses** (el que viene por defecto). Debajo ves las fechas exactas que abarca.

El panel tiene dos pestañas:

- **Resumen** — el **Stock disponible** total, con cuántas ubicaciones lo tienen. Haz clic en la tarjeta para pasar a **Almacenes**.
- **Almacenes** — una tarjeta por almacén con su stock **Disponible**, marcada con el color de su línea en el gráfico.

<div class="grid" markdown>

<figure markdown="span">
  ![Panel de stock en la pestaña Resumen con el stock disponible y el gráfico Movimiento de stock](assets/que-es-productos-panel-resumen.png){ width=260 }
  <figcaption>Pestaña Resumen del panel.</figcaption>
</figure>

<figure markdown="span">
  ![Panel de stock en la pestaña Almacenes con una tarjeta por almacén y el gráfico Movimiento de stock](assets/que-es-productos-panel-almacenes.png){ width=260 }
  <figcaption>Pestaña Almacenes del panel.</figcaption>
</figure>

</div>

En las dos pestañas, el gráfico **Movimiento de stock** muestra la evolución del stock con una línea por almacén:

- Pasa el cursor sobre el gráfico para ver el stock de cada almacén en un día concreto y, si tienes más de uno, el total.
- Haz clic en un almacén de la leyenda para ocultar su línea o volver a mostrarla. Siempre queda al menos uno visible.
- Haz clic en el icono **Expandir**, junto al título, para ver el gráfico en grande (ver más abajo).
- Haz clic en **Ver movimientos** para abrir la pestaña [Movimientos](consultar-los-movimientos-de-un-producto/consultar-los-movimientos-de-un-producto.md) con el mismo periodo.

<figure markdown="span">
  ![Ventana Movimiento de stock con el gráfico ampliado, el selector de periodo y la lista Stock por almacén](assets/que-es-productos-panel-expandir.png)
  <figcaption>Gráfico ampliado, con el stock de cada almacén y el total a la derecha.</figcaption>
</figure>

La ventana ampliada abre con el periodo y los almacenes que tengas visibles en el panel. A la derecha, la lista **Stock por almacén**: haz clic en un almacén para ver solo su línea, y otra vez para volver a verlos todos. Lo que cambies en esta ventana no afecta al panel.

Si necesitas más espacio para el formulario, contrae el panel con el botón que hay sobre la línea que lo separa de la ficha. Queda una franja estrecha con los iconos de **Resumen** y **Almacenes**: haz clic en cualquiera para volver a abrirlo en esa pestaña. Etendo recuerda si lo dejaste abierto o contraído.

Si el producto todavía no tiene movimientos, el panel muestra «Sin movimientos de stock» y dos accesos directos:

- **Ajustar stock** — abre un [inventario físico](../crear-y-gestionar-inventarios-fisicos/crear-y-gestionar-inventarios-fisicos.md) nuevo para registrar lo que tienes en el almacén.
- **Reponer stock** — abre un [pedido de compra](../../compras/crear-un-pedido-de-compra/crear-un-pedido-de-compra.md) nuevo para pedírselo a tu proveedor.

## Acciones disponibles

| Acción | Dónde está | Qué hace |
|---|---|---|
| **Editar** | Fila de la lista, o abriendo el producto | Abre la ficha para cambiar sus datos. Guarda con **Guardar**. |
| **Eliminar** | Fila de la lista, o icono de papelera en la ficha | Borra el producto. No se puede si ya tiene movimientos o documentos. Consulta [Editar o eliminar un producto](editar-o-eliminar-un-producto/editar-o-eliminar-un-producto.md). |
| **Ver movimientos** | Panel de stock, debajo del gráfico | Abre la pestaña Movimientos *(beta)* con el periodo del panel. |
| **Expandir** | Panel de stock, junto al gráfico | Abre el gráfico en una ventana más grande. |
| **Ajustar stock** | Panel de stock, sin movimientos | Abre un inventario físico nuevo. |
| **Reponer stock** | Panel de stock, sin movimientos | Abre un pedido de compra nuevo. |
| **Exportar** | Barra de la lista | Descarga la lista en CSV o Excel. |
| **Importar** | Barra de la lista | Da de alta productos desde un archivo. |

## Artículos Relacionados

- [Crear un producto](crear-un-producto/crear-un-producto.md)
- [Editar o eliminar un producto](editar-o-eliminar-un-producto/editar-o-eliminar-un-producto.md)
- [Gestionar tarifas de producto](gestionar-tarifas-de-producto/gestionar-tarifas-de-producto.md)

---
Esta obra está bajo la licencia :material-creative-commons: :fontawesome-brands-creative-commons-by: :fontawesome-brands-creative-commons-sa: [CC BY-SA 2.5 ES](https://creativecommons.org/licenses/by-sa/2.5/es/){target="_blank"} de [Futit Services S.L](https://etendo.ai){target="_blank"}.
