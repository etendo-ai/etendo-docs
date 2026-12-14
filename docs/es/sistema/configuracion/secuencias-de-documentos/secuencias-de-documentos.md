---
title: Cómo configurar las secuencias de documentos
description: >-
    Revisa en Etendo las secuencias de documentos y cambia el prefijo y el número
    con el que se numeran tus facturas, pedidos y presupuestos.
tags:
    - Configuración
    - Facturas
    - Pedidos
    - Etendo
---

# Cómo configurar las secuencias de documentos

Cada factura, pedido o presupuesto que creas recibe un número automático. Ese número lo arma su **secuencia de documento**: un **prefijo** seguido de un número que sube de uno en uno. Por ejemplo, la secuencia *Factura de venta* con prefijo `FV` numera tus facturas como `FV1000000`, `FV1000001`, `FV1000002`…

Conviene revisarlas **antes de emitir tu primera factura**, para que la numeración empiece como tú quieres.

## Consultar tus secuencias

1. En el menú lateral, dentro de la sección **Sistema**, haz clic en **Configuración**.
2. Selecciona **[Secuencias de documentos](https://app.etendo.ai/document-sequence){target="_blank"}**.

<figure markdown="span">
  ![Vista lista de Secuencias de documentos con las columnas Nombre, Descripción, Prefijo, Número inicial y Próximo número](assets/secuencias-de-documentos-1.png)
  <figcaption>Las siete secuencias que trae Etendo.</figcaption>
</figure>

Etendo trae una secuencia para cada tipo de documento: **Factura de compra**, **Factura de compra rectificativa**, **Factura de venta**, **Factura de venta rectificativa**, **Pedido de compra**, **Pedido de venta** y **Presupuesto de venta**. No se pueden crear ni borrar secuencias: solo modificar las que hay.

La lista muestra, de cada una, su **Prefijo**, su **Número inicial** y el **Próximo número** que se va a usar.

## Cambiar el prefijo o la numeración

1. Haz clic en la secuencia que quieres cambiar.
2. Modifica los campos que necesites:
    - **Prefijo** — las letras que van delante del número, por ejemplo `FV` o `F2027-`.
    - **Próximo número** *(obligatorio)* — el número que recibirá el siguiente documento.
    - **Número inicial** *(obligatorio)* — el número con el que empieza la secuencia.
    - **Descripción** — opcional, para dejar una nota.
3. Haz clic en **Guardar**.

<figure markdown="span">
  ![Ficha de la secuencia Presupuesto de venta con los campos Nombre, Descripción, Próximo número, Número inicial y Prefijo](assets/secuencias-de-documentos-2.png)
  <figcaption>Ficha de una secuencia. El Nombre no se puede cambiar.</figcaption>
</figure>

El cambio se aplica a los documentos que crees a partir de ese momento. Los que ya existen conservan su número.

!!! warning "No bajes el Próximo número"
    Si pones un **Próximo número** menor que el último que ya usaste, los documentos nuevos pueden repetir números. Las facturas deben tener una numeración correlativa y sin duplicados: si tienes dudas, consúltalo con tu asesor antes de cambiarla.

## Artículos Relacionados

- [Cómo crear tu cuenta](../../../primeros-pasos/como-crear-tu-cuenta/como-crear-tu-cuenta.md) — la tarea *Personaliza tus facturas* te trae a esta ventana.
- [Cómo gestionar tu organización](../como-gestionar-tu-organizacion/como-gestionar-tu-organizacion.md) — los datos de tu organización que aparecen en tus documentos.

---
Esta obra está bajo la licencia :material-creative-commons: :fontawesome-brands-creative-commons-by: :fontawesome-brands-creative-commons-sa: [CC BY-SA 2.5 ES](https://creativecommons.org/licenses/by-sa/2.5/es/){target="_blank"} de [Futit Services S.L](https://etendo.ai){target="_blank"}.
