---
title: Gestionar la Bandeja de facturas
status: beta
description: >-
    Reúne en la Bandeja de facturas las facturas que te envían tus proveedores,
    revisa lo que Etendo ha leído de cada una y confírmalas como facturas de compra.
tags:
    - Bandeja de facturas
    - Factura de Compra
    - Compras
    - Operaciones
    - Beta
    - Etendo
features: [invoice-inbox]
---

# Gestionar la Bandeja de facturas

## Descripción general

La **Bandeja de facturas** reúne las facturas que te envían tus proveedores, para que las revises antes de que pasen a tu contabilidad. Etendo lee cada documento en segundo plano: el proveedor, la fecha, el número y las líneas. Tú compruebas los datos y, cuando una factura está bien, la confirmas, sola o junto con otras.

Mientras un documento está en la bandeja, todavía no es una factura: no aparece en **Compras > Factura** ni en tus informes. La factura de compra se crea al confirmarlo, ya **Completada** y con el archivo original adjunto.

```mermaid
flowchart LR
  A[Llega la factura] --> B[Procesando]
  B --> C[Pendiente de revisión]
  B --> D[Con error]
  D -->|Corriges los datos| C
  C -->|Marcar como revisada| E[Lista para confirmar]
  C -->|Confirmar| F[Confirmada]
  E -->|Confirmar| F
  C & D & E -->|Descartar| G[Descartada]
```

Es la forma recomendada de gestionar las facturas de tus proveedores, tanto si te llega una como si te llegan muchas a la vez, como a fin de mes.

## Añadir facturas a la bandeja

### 1. Abre la bandeja

Ve a **[Compras > Bandeja de facturas](https://app.etendo.ai/invoice-inbox){target="_blank"}**.

<figure markdown="span">
  ![Bandeja de facturas con la zona para subir archivos, el recuadro Recibir facturas por correo, las pestañas Todas, Pendientes, Con errores, Confirmadas y Descartadas, y documentos en varios estados](assets/bandeja-de-facturas-1.png)
  <figcaption>Bandeja de facturas con documentos con error, pendientes de revisión y ya confirmados. A la derecha, la dirección para recibirlas por correo.</figcaption>
</figure>

### 2. Sube los archivos

Si tienes las facturas en tu equipo, arrastra los archivos a la bandeja, o haz clic en **Cargar facturas** y elígelos.

- Se admiten archivos **PDF**, **JPG** y **PNG**.
- Puedes subir hasta **20 archivos** en cada carga.

<figure markdown="span">
  ![Recuadro Carga de facturas con dos archivos subidos y los documentos en estado Procesando en la lista](assets/bandeja-de-facturas-2.png)
  <figcaption>Carga completada: los dos documentos nuevos están en Procesando mientras Etendo los lee.</figcaption>
</figure>

El recuadro **Carga de facturas** muestra cómo va cada archivo. Cada documento entra en la lista como **Procesando** mientras Etendo lee sus datos. No hace falta esperar: puedes seguir trabajando con los demás documentos.

### 3. O reenvíalas por correo

Si las facturas te llegan por correo, no hace falta que las descargues. Junto a la zona de carga, el recuadro **Recibir facturas por correo** muestra la dirección de recepción de tu organización: haz clic en **Copiar** y reenvía ahí cada factura como adjunto, en PDF, JPG o PNG, igual que al subirlas.

La recepción por correo viene desactivada: hasta que la actives, el recuadro muestra **Recepción desactivada** en lugar de la dirección.

Para activar o desactivar la dirección, cambiar su alias, elegir qué remitentes pueden enviarte facturas, usa **Configurar** y para comprobar qué correos han llegado, **Historial de correo**, en el mismo recuadro. Consulta [Cómo recibir documentos por correo](../../../sistema/configuracion/como-recibir-documentos-por-correo/como-recibir-documentos-por-correo.md) *(beta)*.

Las facturas reenviadas entran solas en la bandeja, con el origen **Correo**, y Etendo las lee igual que las que subes tú.

### 4. Mira el resultado de la lectura

Al terminar, cada documento pasa a uno de estos estados:

- **Pendiente de revisión** — Etendo ha leído todos los datos obligatorios.
- **Con error** — falta algo o no se ha podido leer el documento. Debajo del estado verás el motivo, como *Faltan datos obligatorios* o *No se pudo leer el documento*.

Etendo busca el proveedor entre tus contactos, y cada producto de las líneas en tu catálogo. Si no encuentra el proveedor, lo marca como **Proveedor nuevo**.

## Revisar una factura

Haz clic en un documento para abrir el panel de revisión. A la izquierda tienes el documento original, que puedes ampliar o descargar. A la derecha, los datos que ha leído Etendo, listos para corregir.

<figure markdown="span">
  ![Panel de revisión con la factura original a la izquierda y, a la derecha, el proveedor vinculado, la cabecera con el método y las condiciones de pago, y las líneas con sus productos](assets/bandeja-de-facturas-3.png)
  <figcaption>Panel de revisión: el proveedor y los productos ya están vinculados a los de tu Etendo.</figcaption>
</figure>

Los cambios se guardan solos: arriba verás **Guardado**. Abajo, Etendo te indica cuántos datos obligatorios faltan. Con las flechas de arriba pasas al documento anterior o al siguiente de la lista.

### 1. Comprueba el proveedor

- Si el proveedor ya existe, aparece con una etiqueta que dice cómo se ha encontrado, como **Vinculado por nombre**. Para elegir otro, haz clic en **Cambiar**.
- Si Etendo no está seguro, te propone uno o varios proveedores. Elige el correcto, o marca **Ninguno** para crear uno nuevo o buscar otro.
- Si es **Proveedor nuevo**, revisa su nombre, NIF y dirección: se creará al confirmar la factura con esos datos. Si en realidad ya lo tienes en Etendo, haz clic en **Buscar existente** y elígelo.

Si ya tienes registrada una factura de ese proveedor con el mismo número, verás el aviso **Posible duplicado** y no podrás confirmarla. Si es un error de lectura, corrige el **Nº factura**; si te ha llegado dos veces, descarta el documento. También te avisa si hay otro documento igual en la bandeja.

### 2. Revisa la cabecera

- **Nº factura** — el número que le ha dado el proveedor.
- **Fecha de factura** *(obligatorio)*.
- **Método de pago** *(obligatorio)* — **Efectivo**, **Recibo**, **Tarjeta** o **Transferencia bancaria**. Si el documento indica la forma de pago, Etendo propone el método que le corresponde y lo marca con la etiqueta **del documento**.
- **Condiciones de pago** *(obligatorio)*.
- **Vencimiento** — se calcula con las condiciones de pago y la fecha de la factura.
- **Moneda** — la de la factura.

### 3. Resuelve el producto de cada línea

Cada línea muestra la **Descripción**, la **Cant.**, el **Precio**, el **Dto.**, el **Impuesto** y el **Importe**, tal como aparecen en la factura. Debajo, el producto de tu catálogo que le corresponde:

- **Coincidencia exacta**, **Según compras anteriores** o **Elegido por Copilot** con un porcentaje — ya hay un producto elegido. Para cambiarlo, abre la flecha de la línea.
- **Producto nuevo** — no hay ninguno parecido en tu catálogo. Se creará al confirmar, con la categoría y la unidad que verás en la línea. Abre la flecha para cambiarlas, o para vincular la línea a un producto existente.
- **N productos posibles · Elige uno** — Etendo duda entre varios. Hasta que elijas, el documento queda **Con error**.

<figure markdown="span">
  ![Panel de revisión con la línea Esterilla y un producto posible, Esterilla aislante marcado como Más probable, y la opción Ninguno crear producto nuevo](assets/bandeja-de-facturas-4.png)
  <figcaption>Línea con un producto posible: elige el producto o crea uno nuevo.</figcaption>
</figure>

Para resolver una línea dudosa, elige el producto propuesto, marca **Ninguno · crear producto nuevo** o búscalo en **Vincular a un producto existente**.

Si falta una línea, añádela con **Añadir línea**. Para quitar una, pasa el cursor sobre ella y haz clic en la papelera. Al final del panel puedes aplicar un **Descuento global** y comprobar la base imponible, los impuestos y el **Total**.

### 4. Corrige lo que falte

Si el documento está **Con error**, el panel marca en rojo lo que falta, por ejemplo *Selecciona una condición de pago para confirmar esta factura*. Al completarlo, el documento pasa a **Pendiente de revisión**.

<figure markdown="span">
  ![Panel de revisión de una factura con error porque faltan las condiciones de pago, con el aviso en rojo bajo el campo y 1 obligatorio pendiente abajo](assets/bandeja-de-facturas-5.png)
  <figcaption>Faltan las condiciones de pago: el documento no se puede confirmar hasta completarlas.</figcaption>
</figure>

Si un documento no se ha podido leer, por ejemplo porque la imagen está borrosa, puedes completar los datos a mano o descartarlo y volver a subirlo con más calidad.

### 5. Marca la factura como revisada

Cuando todo coincida con el documento, puedes hacer clic en **Marcar como revisada**. La factura pasa a **Lista para confirmar**, así sabes cuáles has revisado ya. Este paso es opcional: también puedes confirmar una factura que está en **Pendiente de revisión**.

## Confirmar las facturas

### Una a una

En el panel de revisión, haz clic en **Confirmar factura**. Etendo te muestra el proveedor y el total. Haz clic en **Confirmar factura** otra vez.

### Varias a la vez

<figure markdown="span">
  ![Lista de la bandeja con tres documentos seleccionados y la barra de acciones con Reprocesar, Descartar y Confirmar](assets/bandeja-de-facturas-6.png)
  <figcaption>Tres documentos seleccionados, listos para confirmar en lote.</figcaption>
</figure>

1. En la lista, marca las casillas de los documentos.
2. En la barra de abajo, haz clic en **Confirmar**.
3. Etendo te pregunta si quieres confirmar esas facturas. Haz clic en **Confirmar**.

### Qué pasa al confirmar

Etendo crea con cada documento una factura de compra **Completada**, con el archivo original adjunto, y da de alta los proveedores y productos nuevos. El documento pasa a **Confirmada**, con el número de la factura que se ha creado. Al abrirlo, verás un enlace a la factura, que también puedes consultar en [Compras > Factura](../gestionar-tus-facturas-de-compra/gestionar-tus-facturas-de-compra.md).

Etendo también relaciona cada línea con los albaranes y pedidos de ese proveedor que aún no has facturado. El aviso del final te dice si alguna línea se ha quedado sin vincular. Puedes consultar los vínculos en [Relación albarán-factura](../relacion-albaran-factura/relacion-albaran-factura.md).

### Si una factura no se puede crear

Si Etendo no puede crear una factura, el documento vuelve a **Con error** y el panel te explica por qué, en **No se pudo crear la factura**. En una confirmación en lote, las demás facturas se crean igualmente, y el aviso final indica cuáles han fallado.

<figure markdown="span">
  ![Panel de revisión con el aviso No se pudo crear la factura porque el período contable de la fecha del documento no está abierto, y el botón Reintentar](assets/bandeja-de-facturas-7.png)
  <figcaption>La factura no se ha creado porque su período contable no está abierto.</figcaption>
</figure>

Algunos motivos habituales:

- **El período contable de la fecha del documento no está abierto** — pide a quien lleva tu contabilidad que abra ese mes en **Finanzas > Calendario**.
- **El dígito de control no coincide** — el NIF del proveedor nuevo no es válido: el último carácter no cuadra con el resto. Corrígelo en el panel.

Cuando lo hayas resuelto, haz clic en **Reintentar**.

## Gestionar la bandeja

### Busca un documento

Las pestañas **Todas**, **Pendientes**, **Con errores**, **Confirmadas** y **Descartadas** muestran cuántos documentos tienes en cada estado. **Todas** no incluye los descartados.

Para acotar la lista, usa los filtros:

- **Proveedor**.
- **Fecha de carga** — **Hoy**, **Ayer**, **Últimos 7 días**, **Últimos 30 días**, **Últimos 12 meses** o un periodo **Personalizado**.
- **Origen** — **Carga manual** o **Correo**.

La lista se actualiza sola cuando Etendo termina de leer un documento. Si no ves un cambio, haz clic en **Actualizar**.

### Vuelve a leer un documento

Si Etendo ha leído mal un documento, haz clic en **Reprocesar**, en el panel o en la barra de abajo con varios documentos marcados. Etendo lo vuelve a leer.

### Descarta lo que no sea una factura

Si has subido un archivo por error, o es una factura que no quieres pasar a Compras, descártala: en el panel, con la papelera de arriba, o con **Descartar** en la barra de abajo. Etendo te pide que lo confirmes.

Un documento descartado no crea ninguna factura. Queda en **Descartadas**, en solo lectura, y se elimina definitivamente a los 90 días. No se puede recuperar: si lo descartaste por error, vuelve a subir el archivo.

## Estados del documento

| Estado | Qué significa |
|---|---|
| **Procesando** | Etendo está leyendo el documento. |
| **Pendiente de revisión** | Etendo ha leído los datos obligatorios. Puedes revisarlo, confirmarlo o descartarlo. |
| **Con error** | Falta un dato obligatorio, no se ha podido leer o no se ha podido crear la factura. El motivo aparece debajo del estado. |
| **Lista para confirmar** | La has marcado como revisada. Puedes confirmarla o descartarla. |
| **Confirmada** | La factura de compra ya está creada en Etendo. El documento queda en solo lectura. |
| **Descartada** | No se ha creado ninguna factura. Queda en solo lectura y se elimina a los 90 días. |

## Acciones disponibles

| Acción | Dónde está | Cuándo |
|---|---|---|
| **Cargar facturas** | Arriba de la lista | Siempre. Sube hasta 20 archivos PDF, JPG o PNG. |
| **Marcar como revisada** | Panel de revisión | Pendiente de revisión. Pasa el documento a Lista para confirmar. |
| **Confirmar factura** | Panel de revisión | Pendiente de revisión o Lista para confirmar. Crea la factura de compra. |
| **Confirmar** | Barra de abajo, con documentos marcados | Crea a la vez las facturas de los documentos marcados. |
| **Reintentar** | Panel de revisión | Con error, tras un fallo al confirmar. Vuelve a intentar crear la factura. |
| **Reprocesar** | Panel de revisión o barra de abajo | Antes de confirmar. Vuelve a leer el documento. |
| **Descartar** | Papelera del panel o barra de abajo | Antes de confirmar. Saca el documento de la bandeja sin crear ninguna factura. |

## Artículos Relacionados

- [Registrar una factura de compra](../registrar-una-factura-de-compra/registrar-una-factura-de-compra.md)
- [Gestionar tus facturas de compra](../gestionar-tus-facturas-de-compra/gestionar-tus-facturas-de-compra.md)
- [Relación albarán-factura](../relacion-albaran-factura/relacion-albaran-factura.md)

---
Esta obra está bajo la licencia :material-creative-commons: :fontawesome-brands-creative-commons-by: :fontawesome-brands-creative-commons-sa: [CC BY-SA 2.5 ES](https://creativecommons.org/licenses/by-sa/2.5/es/){target="_blank"} de [Futit Services S.L](https://etendo.ai){target="_blank"}.
