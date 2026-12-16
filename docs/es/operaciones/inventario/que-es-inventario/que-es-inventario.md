---
title: ¿Qué es la sección Inventario?
description: Qué puedes hacer en Inventario de Etendo: tus productos, categorías, tarifas y almacenes, el stock de cada almacén y los informes de stock.
tags:
  - Inventario
  - Almacén
  - Productos
  - Etendo
---

# ¿Qué es la sección Inventario?

La sección **Inventario** es donde Etendo gestiona tu stock, tus almacenes y los productos que vendes o compras. Desde aquí controlas qué tienes, dónde lo tienes, cuál es su costo, cuánto vale y a qué precio lo compras y lo vendes.

Inventario cubre el ciclo completo de entradas y salidas de mercancía:

```mermaid
flowchart LR
  A[Albarán de compra] --> C[Stock actual]
  B[Ajuste de inventario físico] --> C
  C -->|Transferencia| C
  C --> D[Albarán de venta]
  C --> E[Consumo interno]
```

El stock entra al sistema principalmente cuando recibes una compra o cuando ajustas un conteo físico. Desde ahí, cada unidad queda asignada a un almacén concreto y disponible para salir por una venta o por un consumo interno. En el medio, puedes mover mercancía de un almacén a otro sin que eso se registre como una venta ni como una compra.

El stock se gestiona **por almacén**: cada almacén mantiene su propio stock de forma independiente, y puedes transferir mercancía entre ellos. Esto te permite saber en todo momento cuánto tienes disponible y en qué ubicación física se encuentra.

## Qué incluye esta sección

<figure markdown="span">
  ![Menú de Inventario en Etendo](assets/que-es-inventario-1.png)
  <figcaption>Menú de Inventario expandido en la barra lateral, con todas sus ventanas.</figcaption>
</figure>

- **[Producto](../productos/index.md)** — el maestro central de todo lo que vendes o compras: su tipo (con o sin stock), su categoría, su unidad de medida y sus tarifas de precio.
- **[Categoría del producto](../productos/crear-una-categoria-de-producto/crear-una-categoria-de-producto.md)** — agrupa tus productos parecidos, por ejemplo «Cuerdas» o «Mochilas y accesorios».
- **[Tarifa](../productos/gestionar-tarifas-de-producto/gestionar-tarifas-de-producto.md)** — tus listas de precios de venta y de compra, con el precio de cada producto en cada una.
- **[Almacén](../almacenes/index.md)** — tus ubicaciones físicas de stock, cada una con su propia valoración y su historial de movimientos.
- **[Inventario físico](../crear-y-gestionar-inventarios-fisicos/crear-y-gestionar-inventarios-fisicos.md)** — concilia el stock que el sistema tiene registrado con el que cuentas realmente en un almacén.
- **[Consumo interno](../crear-y-gestionar-consumos-internos/crear-y-gestionar-consumos-internos.md)** — registra salidas de stock que no son una venta, como mercancía dañada o uso interno.
- **[Movimiento entre almacenes](../crear-y-gestionar-movimientos-entre-almacenes/crear-y-gestionar-movimientos-entre-almacenes.md)** — transfiere stock de un almacén a otro sin que sea una venta ni una compra.
- **Informes** — el [Reporte de Stock](../consultar-el-reporte-de-stock/consultar-el-reporte-de-stock.md) *(beta)*, para consultar, comparar y exportar lo que tienes en cada almacén.

## Acceso y roles

El acceso a las ventanas de Inventario depende del rol de cada usuario: por ejemplo, **Categoría del producto** es de solo lectura para los roles Ventas y Compras, y de acceso completo para Finanzas e Inventario. Consulta el detalle completo, ventana por ventana, en el [Glosario de Roles y usuarios](../../../sistema/configuracion/glosario-de-roles-y-usuarios/glosario-de-roles-y-usuarios.md#acceso-por-rol).

## Recursos y próximos pasos

Para empezar a operar, define primero tus [categorías de producto](../productos/crear-una-categoria-de-producto/crear-una-categoria-de-producto.md), después da de alta tus [productos](../productos/crear-un-producto/crear-un-producto.md) y por último tus [almacenes](../almacenes/crear-un-almacen/crear-un-almacen.md). Con esos tres elementos configurados, ya puedes empezar a registrar stock desde un [pedido de compra](../../compras/crear-un-pedido-de-compra/crear-un-pedido-de-compra.md), desde [Compras](../../compras/que-es-la-seccion-compras/que-es-la-seccion-compras.md) o desde un [inventario físico](../crear-y-gestionar-inventarios-fisicos/crear-y-gestionar-inventarios-fisicos.md).

---

## Artículos Relacionados

- [Gestionar tus productos](../productos/index.md)
- [Gestionar tus almacenes](../almacenes/index.md)
- [Crear y gestionar inventarios físicos](../crear-y-gestionar-inventarios-fisicos/crear-y-gestionar-inventarios-fisicos.md)

---
Esta obra está bajo la licencia :material-creative-commons: :fontawesome-brands-creative-commons-by: :fontawesome-brands-creative-commons-sa: [CC BY-SA 2.5 ES](https://creativecommons.org/licenses/by-sa/2.5/es/){target="_blank"} de [Futit Services S.L](https://etendo.ai){target="_blank"}.
