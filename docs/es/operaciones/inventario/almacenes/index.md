---
title: Gestionar tus almacenes
description: Consulta tus almacenes en Inventario > Almacén, revisa el stock y la valoración de cada uno y el historial de entradas y salidas.
tags:
    - Almacén
    - Inventario
    - Stock
    - Etendo
---

# Gestionar tus almacenes

La ventana **[Inventario > Almacén](https://app.etendo.ai/warehouse){target="_blank"}** reúne los lugares donde guardas tu mercancía. Cada almacén lleva su propio stock, y puedes pasar mercancía de uno a otro cuando lo necesites. Este artículo repasa la vista lista, la ficha de un almacén y sus acciones. Para dar de alta uno nuevo, consulta [Crear un almacén](crear-un-almacen/crear-un-almacen.md).

## Vista lista

<figure markdown="span">
  ![Vista lista de Almacén con las columnas Nombre, Identificador, Ubicación y Productos](assets/que-es-almacenes-1.png)
  <figcaption>Vista lista de Almacén, con la dirección de cada uno y cuántos productos tiene con stock.</figcaption>
</figure>

| Columna | Qué muestra |
|---|---|
| **Nombre** | El nombre del almacén. |
| **Identificador** | Su código. |
| **Ubicación** | La dirección del almacén. |
| **Productos** | Cuántos productos tienen stock en ese almacén. |

En la barra superior tienes **Filtros**, **Ordenar por**, **Actualizar** y **+ Nuevo almacén**. Al pasar el cursor sobre una fila aparecen los accesos **Editar** y **Eliminar**.

## Ficha del almacén

<figure markdown="span">
  ![Ficha de un almacén con el formulario, el panel Datos de stock y las pestañas Productos, Transacciones, Contabilidad y Adjuntos](assets/que-es-almacenes-2.png)
  <figcaption>Ficha de un almacén: sus datos, la valoración del stock y el stock de cada producto.</figcaption>
</figure>

Al abrir un almacén ves:

- **Datos del almacén** — **Identificador**, **Nombre**, **Dirección** y **Descripción**. Puedes cambiarlos aquí mismo y guardar.
- **Datos de stock** — dos indicadores:
    - **Valoración total** — cuánto vale lo que tienes en ese almacén: el stock de cada producto por su costo actual, sumado.
    - **Productos con stock** — cuántos productos tienen existencias en ese almacén.
- **Pestaña Productos** — el stock de cada producto en el almacén, con su **Unidad**, **Stock**, **Coste** y **Valoración**.
- **Pestaña Transacciones** — el historial de entradas y salidas: **Fecha**, **Tipo** (por ejemplo **Movimiento entrada**, **Movimiento salida**, **Inventario entrante**, **Consumo interno** o **Envío a cliente**), el **Documento** que lo originó, el **Producto** y la **Cantidad**. Haz clic en el documento para abrirlo.
- **Pestaña Contabilidad** — la cuenta contable de **Diferencias de almacén** asociada a ese almacén.
- **Pestaña Adjuntos** — archivos asociados al almacén.

Un almacén recién creado muestra la valoración en 0,00 € y las pestañas vacías hasta que registras su primer movimiento.

## Acciones disponibles

| Acción | Dónde está | Qué hace |
|---|---|---|
| **Editar** | Fila de la lista, o abriendo el almacén | Abre la ficha para cambiar sus datos. Guarda con **Guardar**. |
| **Eliminar** | Fila de la lista, o icono de papelera en la ficha | Borra el almacén, tras confirmar en la ventana **Eliminar registro**. Si el almacén ya tiene movimientos, Etendo no deja eliminarlo. |

Para registrar lo que tienes en un almacén, usa un [inventario físico](../crear-y-gestionar-inventarios-fisicos/crear-y-gestionar-inventarios-fisicos.md). Para pasar mercancía de un almacén a otro, usa un [movimiento entre almacenes](../crear-y-gestionar-movimientos-entre-almacenes/crear-y-gestionar-movimientos-entre-almacenes.md).

## Artículos Relacionados

- [Crear un almacén](crear-un-almacen/crear-un-almacen.md)
- [Gestionar tus productos](../productos/index.md)
- [¿Qué es la sección Inventario?](../que-es-inventario/que-es-inventario.md)

---
Esta obra está bajo la licencia :material-creative-commons: :fontawesome-brands-creative-commons-by: :fontawesome-brands-creative-commons-sa: [CC BY-SA 2.5 ES](https://creativecommons.org/licenses/by-sa/2.5/es/){target="_blank"} de [Futit Services S.L](https://etendo.ai){target="_blank"}.
