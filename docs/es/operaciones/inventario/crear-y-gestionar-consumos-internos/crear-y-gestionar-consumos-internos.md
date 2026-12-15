---
title: Crear y gestionar consumos internos
description: Da salida en Etendo al stock que no vendes, como muestras, mercancía dañada o material de uso propio, con un consumo interno.
tags:
    - Consumo interno
    - Inventario
    - Almacén
    - Stock
    - Etendo
---

# Crear y gestionar consumos internos

## Descripción general

Un consumo interno resta stock que sale de tu almacén sin venderse: muestras que regalas, mercancía que se rompe, material que usas en tu propio negocio. A diferencia de un [albarán de venta](../../../comercial/ventas/crear-y-gestionar-albaranes/crear-y-gestionar-albaranes.md), no va a ningún cliente ni genera factura.

Cada línea indica de qué almacén sale el producto, así que en un mismo consumo puedes sacar mercancía de varios almacenes.

```mermaid
flowchart LR
  A[Nuevo consumo] --> B[Borrador]
  B -->|Confirmar| C[Completado]
```

A continuación verás cómo crear un consumo interno y cómo consultar los que ya tienes.

## Crear un consumo interno

### 1. Abre un consumo nuevo

Ve a **[Inventario > Consumo interno](https://app.etendo.ai/internal-consumption){target="_blank"}** y haz clic en **+ Nuevo consumo**.

### 2. Completa la cabecera

- **Fecha del movimiento** *(obligatorio)* — el día en que sale la mercancía.
- **Nombre** *(obligatorio)* — una descripción breve del motivo, como *Sacos de muestra para la feria*. Es lo que verás en la lista.

### 3. Añade los productos que salen

<figure markdown="span">
  ![Consumo interno en borrador con una línea del producto Saco de dormir, 3 unidades de Almacén Principal](assets/crear-y-gestionar-consumos-internos-2.png)
  <figcaption>Consumo interno en borrador: salen 3 sacos de dormir de Almacén Principal.</figcaption>
</figure>

1. Haz clic en **+ Añadir líneas**. El botón aparece en cuanto escribes el **Nombre**, y al usarlo el consumo se guarda en borrador.
2. En **Buscar Producto...**, busca el producto. Solo aparecen los que tienen stock, con cuántos almacenes lo guardan. Haz clic en la flecha del producto para ver el stock de cada almacén y elige el almacén del que sale: se completan el **Producto** y el **Almacén** de la línea.
3. Escribe en **Cant. movida** cuántas unidades salen y guarda la fila con Enter o haciendo clic fuera de ella.
4. Para sacar otro producto, haz clic en **Añadir línea** y repite.

Para cambiar o quitar una línea, pasa el cursor sobre ella y haz clic en el lápiz o en la papelera.

### 4. Confirma el consumo

Revisa las líneas y haz clic en **Confirmar**. Etendo resta el stock de cada producto en el almacén de su línea, y el consumo pasa a **Completado**: ya no puedes cambiarlo.

## Gestionar tus consumos internos

### 1. Busca el consumo

<figure markdown="span">
  ![Vista lista de Consumo interno con las columnas Fecha del movimiento, Nombre, Estado y Contabilizado](assets/crear-y-gestionar-consumos-internos-1.png)
  <figcaption>Vista lista de Consumo interno, con un consumo completado y contabilizado.</figcaption>
</figure>

La lista muestra la **Fecha del movimiento**, el **Nombre**, el **Estado** y si está **Contabilizado**. Usa **Cualquier fecha** para acotar por periodo y **Filtros** para afinar la búsqueda.

### 2. Abre el consumo

<figure markdown="span">
  ![Consumo interno completado y contabilizado con su línea de Saco de dormir](assets/crear-y-gestionar-consumos-internos-3.png)
  <figcaption>Consumo interno completado: el stock ya ha salido del almacén.</figcaption>
</figure>

Haz clic en la fila para ver sus líneas. En la pestaña **Adjuntos** puedes guardar archivos relacionados, como una foto de la mercancía dañada.

## Estados del documento

| Estado | Qué significa |
|---|---|
| **Borrador** | Lo estás preparando. Puedes cambiar la cabecera y las líneas, y el stock todavía no cambia. |
| **Completado** | Confirmado. El stock ya ha salido de los almacenes y el consumo no se puede editar. |

La columna **Contabilizado** indica, aparte, si el consumo ya está en tu contabilidad: **Sin contabilizar**, **Contabilizado** o **Error al contabilizar**. Etendo lo contabiliza solo unos minutos después de confirmar.

!!! info "Para tu asesor"
    El consumo se contabiliza como un gasto, en la cuenta **Gastos del producto** de la [categoría del producto](../productos/crear-una-categoria-de-producto/crear-una-categoria-de-producto.md), y no como una venta. Si aparece **Error al contabilizar**, el stock ya ha salido igualmente: revisa las cuentas de esa categoría.

## Acciones disponibles

| Acción | Dónde está | Cuándo |
|---|---|---|
| **Confirmar** | Barra superior | Borrador. Resta el stock y completa el consumo. |
| **Eliminar** | Icono de papelera | Borrador. Borra el consumo sin tocar el stock. |
| **Contabilizar** | Menú **⋮** | Completado y sin contabilizar. Lo contabiliza en el momento, sin esperar. |
| **Anular** | Menú **⋮** | Completado. Deja sin efecto un consumo registrado por error. |

Si la mercancía sale porque se la vendes a un cliente, regístralo desde [Ventas](../../../comercial/ventas/que-es-la-seccion-ventas/que-es-la-seccion-ventas.md). Si lo que quieres es corregir el stock después de un recuento, usa un [inventario físico](../crear-y-gestionar-inventarios-fisicos/crear-y-gestionar-inventarios-fisicos.md).

## Artículos Relacionados

- [Crear y gestionar inventarios físicos](../crear-y-gestionar-inventarios-fisicos/crear-y-gestionar-inventarios-fisicos.md)
- [Gestionar tus almacenes](../almacenes/index.md)
- [¿Qué es la sección Inventario?](../que-es-inventario/que-es-inventario.md)

---
Esta obra está bajo la licencia :material-creative-commons: :fontawesome-brands-creative-commons-by: :fontawesome-brands-creative-commons-sa: [CC BY-SA 2.5 ES](https://creativecommons.org/licenses/by-sa/2.5/es/){target="_blank"} de [Futit Services S.L](https://etendo.ai){target="_blank"}.
