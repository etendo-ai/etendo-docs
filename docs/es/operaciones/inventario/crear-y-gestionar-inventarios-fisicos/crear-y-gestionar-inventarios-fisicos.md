---
title: Crear y gestionar inventarios físicos
description: Cuenta lo que tienes en un almacén y ajusta el stock de Etendo a esa cantidad con un inventario físico.
tags:
    - Inventario físico
    - Inventario
    - Almacén
    - Stock
    - Etendo
---

# Crear y gestionar inventarios físicos

## Descripción general

Un inventario físico iguala el stock que esta registrado en Etendo con lo que cuentas de verdad en un almacén. Te sirve para corregir diferencias después de un recuento, por ejemplo por mercancía rota o perdida, y para registrar el stock inicial de un almacén nuevo.

Cada inventario es de un solo almacén. Por cada producto, comparas lo que Etendo tiene registrado con lo que has contado. Al confirmarlo, Etendo suma o resta la diferencia, y el stock del almacén queda igual que tu recuento.

```mermaid
flowchart LR
  A[Nuevo inventario] --> B[Borrador]
  B -->|Confirmar| C[Procesado]
```

A continuación verás cómo crear un inventario y cómo consultar los que ya tienes.

## Crear un inventario físico

### 1. Abre un inventario nuevo

Ve a **[Inventario > Inventario físico](https://app.etendo.ai/physical-inventory){target="_blank"}** y haz clic en **+ Nuevo inventario**.

### 2. Completa la cabecera

- **Fecha del movimiento** *(obligatorio)* — el día del recuento.
- **Nombre** *(obligatorio)* — se completa con la fecha. Puedes cambiarlo por algo que lo identifique mejor, como *Recuento de fin de año*.
- **Almacén** *(obligatorio)* — el almacén que cuentas. Cuando el inventario ya tiene líneas, no se puede cambiar.

### 3. Añade los productos contados

<figure markdown="span">
  ![Inventario físico en borrador con una línea del producto Saco de dormir, su conteo del sistema, el conteo del usuario y una diferencia de -15](assets/crear-y-gestionar-inventarios-fisicos-2.png)
  <figcaption>Inventario en borrador: se contaron 15 unidades menos de las que tenía Etendo.</figcaption>
</figure>

Añade una línea por cada producto que cuentes. Tienes dos formas:

- **+ Añadir líneas** — elige el producto en **Buscar Producto...**, escribe lo que contaste en **Conteo del usuario** y guarda la fila con Enter o haciendo clic fuera de ella. Para añadir otro producto, haz clic en **Añadir línea**.
- **Generar líneas automáticamente** — Etendo crea una línea por cada producto del almacén. Antes de generarlas puedes acotar:
    - **Categoría de producto** — solo los productos de una categoría.
    - **Cantidad de inventario** — según el stock que tienen ahora: **distinto de 0**, **> 0**, **< 0** o **0**.
    - **Establecer cantidad registrada en cero** — marca esta opción si en el almacén ya no queda nada de esos productos: las líneas se crean con el conteo en 0.

    Con líneas ya añadidas, está en la flecha que hay junto a **Añadir línea**.

Al añadir la primera línea, el inventario se guarda en borrador. Cada línea muestra:

- **Producto** y su **Unidad**.
- **Conteo del sistema** — lo que Etendo tiene registrado de ese producto en el almacén. Se completa solo.
- **Conteo del usuario** — lo que has contado. Al elegir el producto viene con el conteo del sistema, así que solo tienes que cambiar los que no coinciden.
- **Diferencia** — lo que se va a sumar o restar. En verde si has contado más de lo que había registrado; en rojo si has contado menos.

Para cambiar o quitar una línea, pasa el cursor sobre ella y haz clic en el lápiz o en la papelera.

!!! tip "Si se ha movido stock mientras contabas"
    Si entre que creas el inventario y lo confirmas entra o sale mercancía de ese almacén, el **Conteo del sistema** se queda desfasado. Abre el menú **⋮** y haz clic en **Actualizar cantidad del sistema** para traer el stock de ese momento.

### 4. Confirma el inventario

Revisa las diferencias y haz clic en **Confirmar**. Etendo ajusta el stock de cada producto con diferencia: suma lo que sobra y resta lo que falta. Las líneas sin diferencia no cambian nada.

El inventario pasa a **Procesado** y queda bloqueado: ya no se puede editar ni eliminar.

## Gestionar tus inventarios físicos

### 1. Busca el inventario

<figure markdown="span">
  ![Vista lista de Inventario físico con las columnas Fecha del movimiento, Nombre, Almacén, Estado y Contabilizado](assets/crear-y-gestionar-inventarios-fisicos-1.png)
  <figcaption>Vista lista de Inventario físico, con dos inventarios del Almacén Principal ya procesados y contabilizados.</figcaption>
</figure>

La lista muestra la **Fecha del movimiento**, el **Nombre**, el **Almacén**, el **Estado** y si está **Contabilizado**. Usa **Cualquier fecha** para acotar por periodo y **Filtros** para afinar la búsqueda.

### 2. Abre el inventario

<figure markdown="span">
  ![Inventario físico procesado con el aviso Este documento está bloqueado y su línea con una diferencia de -15](assets/crear-y-gestionar-inventarios-fisicos-3.png)
  <figcaption>Inventario procesado: el stock ya está ajustado y el documento, bloqueado.</figcaption>
</figure>

Haz clic en la fila para ver sus líneas. En la pestaña **Adjuntos** puedes guardar archivos del recuento, como la hoja que completaste en el almacén.

### 3. Corrige un inventario ya confirmado

Un inventario procesado no se puede cambiar. Si te equivocaste en un conteo, haz clic en **Crear nuevo inventario**, en el aviso de arriba, y cuenta de nuevo ese producto: la nueva diferencia corrige la anterior.

## Estados del documento

| Estado | Qué significa |
|---|---|
| **Borrador** | Lo estás preparando. Puedes cambiar la cabecera y las líneas, y el stock todavía no cambia. |
| **Procesado** | Confirmado. El stock del almacén ya está ajustado y el documento está bloqueado. |

La columna **Contabilizado** indica, aparte, si el ajuste ya está en tu contabilidad: **Sin contabilizar**, **Contabilizado** o **Error al contabilizar**. Etendo lo contabiliza solo unos minutos después de confirmar.

!!! info "Para tu asesor"
    El ajuste se contabiliza contra la cuenta **Diferencias de almacén**, que se indica en la pestaña **Contabilidad** del [almacén](../almacenes/index.md). Si aparece **Error al contabilizar**, el stock ya está ajustado igualmente: revisa esa cuenta y las de la [categoría del producto](../productos/crear-una-categoria-de-producto/crear-una-categoria-de-producto.md).

## Acciones disponibles

| Acción | Dónde está | Cuándo |
|---|---|---|
| **Confirmar** | Barra superior | Borrador. Ajusta el stock y bloquea el inventario. |
| **Actualizar cantidad del sistema** | Menú **⋮** | Borrador. Recalcula el **Conteo del sistema** con el stock de ese momento. |
| **Eliminar** | Icono de papelera | Borrador. Borra el inventario sin tocar el stock. |
| **Contabilizar** | Menú **⋮** | Procesado y sin contabilizar. Lo contabiliza en el momento, sin esperar. |
| **Descontabilizar** | Menú **⋮** | Procesado y contabilizado. Quita el asiento, por ejemplo para corregir una cuenta y volver a contabilizarlo. |
| **Crear nuevo inventario** | Aviso de un inventario procesado | Procesado. Abre un inventario nuevo para corregir el anterior. |

Si solo necesitas dar salida a mercancía que no vendes, como muestras o material dañado, usa [Consumo interno](../crear-y-gestionar-consumos-internos/crear-y-gestionar-consumos-internos.md). Para pasar mercancía a otro almacén, usa [Movimiento entre almacenes](../crear-y-gestionar-movimientos-entre-almacenes/crear-y-gestionar-movimientos-entre-almacenes.md).

## Artículos Relacionados

- [Gestionar tus almacenes](../almacenes/index.md)
- [Consultar los movimientos de un producto](../productos/consultar-los-movimientos-de-un-producto/consultar-los-movimientos-de-un-producto.md)
- [¿Qué es la sección Inventario?](../que-es-inventario/que-es-inventario.md)

---
Esta obra está bajo la licencia :material-creative-commons: :fontawesome-brands-creative-commons-by: :fontawesome-brands-creative-commons-sa: [CC BY-SA 2.5 ES](https://creativecommons.org/licenses/by-sa/2.5/es/){target="_blank"} de [Futit Services S.L](https://etendo.ai){target="_blank"}.
