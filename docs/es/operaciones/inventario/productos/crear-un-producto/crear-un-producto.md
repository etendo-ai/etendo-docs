---
title: Crear un producto
description: Da de alta un producto en Inventario > Producto con su código, tipo, categoría, unidad e impuesto, y después añade sus precios y su costo.
tags:
    - Producto
    - Inventario
    - Productos
    - Etendo
---

# Crear un producto

Sigue esta guía cuando necesites dar de alta algo que compras o vendes, ya sea un artículo que guardas en el almacén o un servicio. Si tienes muchos productos, puedes darlos de alta a la vez con [Importar productos](../importar-productos/importar-productos.md).

## Completa los datos del producto

<figure markdown="span">
  ![Formulario de un producto nuevo con Código, Nombre, Tipo, Categoría, Unidad, Grupo de impuesto y las casillas Almacenable, Retornable y Activo](assets/como-crear-un-producto-1.png)
  <figcaption>Formulario de un producto nuevo, con la zona para subir la imagen a la derecha.</figcaption>
</figure>

1. Accede a **[Inventario > Producto](https://app.etendo.ai/product){target="_blank"}** y haz clic en **+ Nuevo producto**.
2. Completa los datos del producto:
    - **Código** *(obligatorio)* — el código interno con el que lo identificas, por ejemplo la referencia del proveedor.
    - **Nombre** *(obligatorio)* — el nombre con el que aparece en tus documentos.
    - **Tipo** *(obligatorio)* — viene en **Artículo**. Puedes elegir **Artículo**, **Servicio**, **Recurso** o **Gasto** (consulta [Qué tipo elegir](#que-tipo-elegir)).
    - **Categoría** *(obligatorio)* — viene con la categoría marcada como predeterminada. Las categorías te sirven para agrupar productos parecidos. Consulta [Crear y configurar una categoría de producto](../crear-una-categoria-de-producto/crear-una-categoria-de-producto.md).
    - **Unidad** *(obligatorio)* — viene en **Unidad**. Cámbiala si lo compras o lo vendes por peso o volumen, por ejemplo **Kilogramo**.
    - **Grupo de impuesto** *(obligatorio)* — el impuesto que se aplica al producto en tus compras y ventas. Viene en **IVA Normal**. Ver [Categorías de Impuesto](../../../../impuestos/categorias-de-impuesto/categorias-de-impuesto.md).
    - **Almacenable** — márcala si guardas el producto en tu almacén y quieres saber cuánto te queda. Viene marcada.
    - **Retornable** — márcala si el producto se puede devolver, a tu proveedor o de tu cliente. Viene marcada.
    - **Activo** — mientras esté marcada, el producto aparece para usarlo en documentos nuevos. Viene marcada.
    - **Descripción** *(opcional)* — cualquier detalle que quieras guardar del producto.
3. Si quieres, añade una imagen en **Imagen del producto**: arrástrala o haz clic para seleccionarla (JPEG, JPG o PNG, hasta 30 MB). Se ve en la vista de cuadrícula de la lista.
4. Haz clic en **Guardar**.

### Qué tipo elegir

- **Artículo** — algo físico que compras o vendes y que guardas en tu almacén, como una mochila o una cuerda. Sus entradas y salidas cambian el stock.
- **Servicio** — algo que facturas pero no se almacena, como una instalación o una formación. No genera movimientos de stock.
- **Recurso** y **Gasto** — para casos menos habituales, como recursos de un proyecto o gastos que facturas a un cliente.

## Añade los precios y el costo

Los precios y el costo se añaden con el producto ya guardado. Hasta entonces, la pestaña **Precio** muestra «Guarda primero el producto».

- **Precio** — en la pestaña **Precio** indicas lo que cobras y lo que pagas por el producto en cada tarifa, separado en **Venta** y **Compra**. Consulta [Gestionar tarifas de producto](../gestionar-tarifas-de-producto/gestionar-tarifas-de-producto.md).
- **Costo** — en la pestaña **Costo**, haz clic en **+ Añadir Costo** e indica el **Costo** y su **Fecha de inicio**.

!!! warning "Añade el costo antes de mover stock"
    Si el producto es almacenable, añade siempre su costo. Sin costo, Etendo no puede valorar las entradas y salidas de stock del producto (compras, ventas, inventarios, consumos y movimientos entre almacenes) ni contabilizarlas. Mientras no lo tenga, la ficha muestra el aviso «Sin costo definido no se podrán calcular los costes ni contabilizar los movimientos de este producto».

Al guardar, el producto ya está disponible para tus presupuestos, pedidos, albaranes y facturas.

## Artículos Relacionados

- [Gestionar tus productos](../index.md)
- [Gestionar tarifas de producto](../gestionar-tarifas-de-producto/gestionar-tarifas-de-producto.md)
- [Crear y configurar una categoría de producto](../crear-una-categoria-de-producto/crear-una-categoria-de-producto.md)

---
Esta obra está bajo la licencia :material-creative-commons: :fontawesome-brands-creative-commons-by: :fontawesome-brands-creative-commons-sa: [CC BY-SA 2.5 ES](https://creativecommons.org/licenses/by-sa/2.5/es/){target="_blank"} de [Futit Services S.L](https://etendo.ai){target="_blank"}.
