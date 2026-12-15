---
title: Crear un almacén
description: Da de alta un almacén con su nombre, su código y su dirección, y edítalo o elimínalo cuando lo necesites.
tags:
    - Almacén
    - Inventario
    - Etendo
---

# Crear un almacén

Sigue esta guía cuando necesites dar de alta un lugar donde guardas mercancía: un almacén, una nave o una tienda.

## Ve a la ventana Almacén

Ve a **[Inventario > Almacén](https://app.etendo.ai/warehouse){target="_blank"}** y haz clic en **+ Nuevo almacén**.

## Completa el formulario

- **Nombre** *(obligatorio)* — Nombre descriptivo del almacén.
- **Identificador** *(obligatorio)* — Código único. Ej. `ALM-01`.
- **Dirección** *(obligatorio)* — Al hacer clic se abre la ventana **Dirección**. Consulta [Completa la dirección del almacén](#completa-la-direccion-del-almacen).
- **Descripción** *(opcional)* — Observaciones internas.

<figure markdown="span">
  ![Formulario de un almacén nuevo](assets/como-crear-un-almacen-1.png)
  <figcaption>Formulario de un almacén nuevo, todavía sin datos de stock.</figcaption>
</figure>

## Completa la dirección del almacén

<figure markdown="span">
  ![Ventana Dirección de un almacén con Calle, Número, Nombre del edificio, la Vista previa de la dirección, Código postal, Ciudad, País y Región](assets/como-crear-un-almacen-direccion.png)
  <figcaption>Ventana Dirección del almacén, con la Vista previa de la dirección completada.</figcaption>
</figure>

1. Escribe la **Calle** sin el número (ej. *Calle de San Vicente Mártir*) y el **Número** en su propio campo. Si la dirección no tiene número, deja **Número** vacío: se guarda como *s/n*.
2. Si el almacén está en un edificio o una nave con nombre, escríbelo en **Nombre del edificio** (ej. *Nave 3*).
3. Revisa la **Vista previa de la dirección**: Etendo compone la **Primera línea** y la **Segunda línea** a partir de esos tres campos, y no se editan a mano.
4. Completa **Código postal**, **Ciudad**, **País** y **Región**, y haz clic en **Guardar** para volver al formulario del almacén.

Para el detalle de cada campo, consulta [Añadir una dirección](../../../../comercial/contactos/como-crear-un-contacto/como-crear-un-contacto.md#anadir-una-direccion).

## Guarda el almacén

Cuando termines de completar el formulario, haz clic en **Guardar**.

!!! info "Los datos de stock aparecen después de guardar"
    Hasta que el almacén no tiene movimientos, el panel **Datos de stock** muestra 0,00 € y 0 productos, y las pestañas **Productos** y **Transacciones** aparecen vacías. Con el primer movimiento verás ahí el stock y la valoración de cada producto en este almacén.

<figure markdown="span">
  ![Ficha de un almacén recién guardado](assets/como-crear-un-almacen-2.png)
  <figcaption>Ficha de un almacén recién guardado, todavía sin movimientos de stock.</figcaption>
</figure>

Al guardar, el almacén queda disponible para registrar su stock. Puedes hacerlo de dos formas: con un recuento desde la ventana [Inventario físico](../../crear-y-gestionar-inventarios-fisicos/crear-y-gestionar-inventarios-fisicos.md), o registrando lo que te llega de tus proveedores, porque el stock se suma al confirmar el [albarán de compra](../../../compras/crear-y-gestionar-albaranes-de-compra/crear-y-gestionar-albaranes-de-compra.md).

## Editar o eliminar un almacén

- **Editar** — abre el almacén desde la lista, o pasa el cursor sobre su fila y haz clic en **Editar**. Cambia lo que necesites y haz clic en **Guardar**.
- **Eliminar** — pasa el cursor sobre su fila y haz clic en **Eliminar**, o usa el icono de papelera dentro del almacén, y confirma en la ventana **Eliminar registro**. Si el almacén ya tiene movimientos de stock, Etendo no deja eliminarlo.

Un almacén no se puede desactivar: si deja de usarse pero ya tiene movimientos, se queda en la lista.

---

## Artículos Relacionados

- [Gestionar tus almacenes](../index.md)
- [Gestionar tus productos](../../productos/index.md)
- [¿Qué es la sección Inventario?](../../que-es-inventario/que-es-inventario.md)

---
Esta obra está bajo la licencia :material-creative-commons: :fontawesome-brands-creative-commons-by: :fontawesome-brands-creative-commons-sa: [CC BY-SA 2.5 ES](https://creativecommons.org/licenses/by-sa/2.5/es/){target="_blank"} de [Futit Services S.L](https://etendo.ai){target="_blank"}.
