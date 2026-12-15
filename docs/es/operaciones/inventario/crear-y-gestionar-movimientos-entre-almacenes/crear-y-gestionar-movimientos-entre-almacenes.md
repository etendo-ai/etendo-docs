---
title: Crear y gestionar movimientos entre almacenes
description: Pasa mercancía de un almacén a otro en Etendo con un movimiento entre almacenes, sin que cuente como una venta ni como una compra.
tags:
    - Movimiento entre almacenes
    - Inventario
    - Almacén
    - Stock
    - Etendo
---

# Crear y gestionar movimientos entre almacenes

## Descripción general

Un movimiento entre almacenes pasa mercancía de uno de tus almacenes a otro: por ejemplo, para reponer una tienda desde el almacén central. El stock sale de un almacén y entra en el otro, así que tu stock total no cambia, y no cuenta como una venta ni como una compra.

En un mismo movimiento puedes pasar varios productos, cada uno con su almacén de origen y de destino.

```mermaid
flowchart LR
  A[Nuevo movimiento] --> B[Borrador]
  B -->|Procesar| C[Procesado]
```

Para usarlo necesitas al menos dos almacenes. Si te falta alguno, consulta [Crear un almacén](../almacenes/crear-un-almacen/crear-un-almacen.md).

## Crear un movimiento entre almacenes

### 1. Abre un movimiento nuevo

Ve a **[Inventario > Movimiento entre almacenes](https://app.etendo.ai/goods-movements){target="_blank"}** y haz clic en **+ Nuevo movimiento**.

### 2. Completa la cabecera

- **Nombre** *(obligatorio)* — se completa con la fecha. Cámbialo por algo que lo identifique, como *Reposición Tienda Centro*.
- **Fecha del movimiento** *(obligatorio)* — el día en que mueves la mercancía.
- **Nº documento** — el número que le da Etendo. No se puede cambiar.

### 3. Añade los productos que mueves

<figure markdown="span">
  ![Movimiento entre almacenes en borrador con una línea: 20 unidades de Saco de dormir de Almacén Principal a Tienda Centro](assets/crear-y-gestionar-movimientos-entre-almacenes-2.png)
  <figcaption>Movimiento en borrador: 20 sacos de dormir pasan de Almacén Principal a Tienda Centro.</figcaption>
</figure>

1. Haz clic en **+ Añadir líneas**. Al usarlo, el movimiento se guarda en borrador.
2. En **Buscar Producto...**, busca el producto. Solo aparecen los que tienen stock. Haz clic en la flecha del producto para ver el stock de cada almacén y elige el almacén del que sale: se completan el **Producto** y el **Almacén origen**.
3. En **Almacén destino**, elige a qué almacén va. La lista no incluye el almacén de origen.
4. Escribe la **Cantidad** y guarda la fila con Enter o haciendo clic fuera de ella.
5. Para mover otro producto, haz clic en **Añadir línea** y repite.

La cantidad no puede superar el stock del producto en el almacén de origen. Si la supera, Etendo te avisa con el stock disponible y no guarda la línea hasta que la corrijas.

Para cambiar o quitar una línea, pasa el cursor sobre ella y haz clic en el lápiz o en la papelera.

### 4. Procesa el movimiento

Revisa las líneas y haz clic en **Procesar**. Etendo resta la mercancía del almacén de origen y la suma al de destino. El movimiento pasa a **Procesado** y queda bloqueado.

## Gestionar tus movimientos entre almacenes

### 1. Busca el movimiento

<figure markdown="span">
  ![Vista lista de Movimiento entre almacenes con las columnas Nombre, Fecha del movimiento, Nº documento, Estado y Contabilizado](assets/crear-y-gestionar-movimientos-entre-almacenes-1.png)
  <figcaption>Vista lista de Movimiento entre almacenes, con un movimiento procesado y todavía sin contabilizar.</figcaption>
</figure>

La lista muestra el **Nombre**, la **Fecha del movimiento**, el **Nº documento**, el **Estado** y si está **Contabilizado**. Usa **Cualquier fecha** para acotar por periodo y **Filtros** para afinar la búsqueda.

### 2. Abre el movimiento

<figure markdown="span">
  ![Movimiento entre almacenes procesado con el aviso Este documento está bloqueado y su línea de Almacén Principal a Tienda Centro](assets/crear-y-gestionar-movimientos-entre-almacenes-3.png)
  <figcaption>Movimiento procesado: la mercancía ya está en Tienda Centro y el documento, bloqueado.</figcaption>
</figure>

Haz clic en la fila para ver sus líneas. En la pestaña **Adjuntos** puedes guardar archivos relacionados, como el albarán interno que acompaña a la mercancía.

### 3. Corrige un movimiento ya procesado

Un movimiento procesado no se puede cambiar. Si te equivocaste, haz clic en **Crear nuevo movimiento**, en el aviso de arriba, y mueve la mercancía en el sentido contrario o la cantidad que falte.

## Estados del documento

| Estado | Qué significa |
|---|---|
| **Borrador** | Lo estás preparando. Puedes cambiar la cabecera y las líneas, y el stock todavía no se mueve. |
| **Procesado** | La mercancía ya está en los almacenes de destino y el movimiento está bloqueado. |

La columna **Contabilizado** indica, aparte, si el movimiento ya está en tu contabilidad: **Sin contabilizar**, **Contabilizado** o **Error al contabilizar**. Etendo lo contabiliza solo unos minutos después de procesarlo.

## Acciones disponibles

| Acción | Dónde está | Cuándo |
|---|---|---|
| **Procesar** | Barra superior | Borrador. Mueve la mercancía y bloquea el movimiento. |
| **Eliminar** | Icono de papelera | Borrador. Borra el movimiento sin tocar el stock. |
| **Contabilizar** | Menú **⋮** | Procesado y sin contabilizar. Lo contabiliza en el momento, sin esperar. |
| **Crear nuevo movimiento** | Aviso de un movimiento procesado | Procesado. Abre un movimiento nuevo para corregir el anterior. |

Para ver el stock que queda en cada almacén, abre el almacén en [Gestionar tus almacenes](../almacenes/index.md).

## Artículos Relacionados

- [Gestionar tus almacenes](../almacenes/index.md)
- [Crear y gestionar inventarios físicos](../crear-y-gestionar-inventarios-fisicos/crear-y-gestionar-inventarios-fisicos.md)
- [Consultar los movimientos de un producto](../productos/consultar-los-movimientos-de-un-producto/consultar-los-movimientos-de-un-producto.md)

---
Esta obra está bajo la licencia :material-creative-commons: :fontawesome-brands-creative-commons-by: :fontawesome-brands-creative-commons-sa: [CC BY-SA 2.5 ES](https://creativecommons.org/licenses/by-sa/2.5/es/){target="_blank"} de [Futit Services S.L](https://etendo.ai){target="_blank"}.
