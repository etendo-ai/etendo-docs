---
title: Cómo recibir documentos por correo
status: beta
description: >-
    Activa la dirección de correo de tu organización en Etendo, elige quién puede
    enviarte documentos y revisa en el historial cada correo recibido.
tags:
    - Configuración
    - Correo
    - Bandeja de facturas
    - Beta
    - Etendo
features: [invoice-inbox]
---

# Cómo recibir documentos por correo

Tu organización tiene en Etendo su propia **dirección de recepción por correo**. Los documentos que llegan a esa dirección como adjuntos entran solos en Etendo, sin que tengas que descargarlos y volver a subirlos. Por ejemplo, si reenvías ahí la factura que te ha mandado un proveedor, aparece en tu [Bandeja de facturas](../../../operaciones/compras/gestionar-la-bandeja-de-facturas/gestionar-la-bandeja-de-facturas.md) *(beta)* lista para revisar.

La dirección tiene esta forma: `alias@inbox.etendo.ai`. Tú eliges el **alias**, la parte de antes de la @. La parte de después de la @ (`inbox.etendo.ai`) es fija.

Desde aquí puedes:

- Activar o desactivar la recepción por correo.
- Cambiar el alias de la dirección.
- Limitar qué remitentes pueden enviarte documentos.
- Consultar el historial de los correos recibidos.

## Qué documentos puedes recibir

Cada tipo de documento admite por correo los mismos formatos que al subirlo desde la pantalla donde llega.

| Documento | Formatos | Dónde llega |
|---|---|---|
| Facturas de proveedor | PDF, JPG o PNG | [Bandeja de facturas](../../../operaciones/compras/gestionar-la-bandeja-de-facturas/gestionar-la-bandeja-de-facturas.md) *(beta)*, con el origen **Correo**. |

## Configurar la dirección

La recepción por correo viene desactivada. Hasta que la actives, la dirección no recibe documentos.

1. Abre la configuración de una de estas dos formas:
    - En **[Compras > Bandeja de facturas](https://app.etendo.ai/invoice-inbox){target="_blank"}**, en el recuadro **Recibir facturas por correo**, haz clic en **Configurar**.
    - En el menú lateral, dentro de la sección **Sistema**, haz clic en **Configuración**, selecciona **[Historial de correo](https://app.etendo.ai/invoice-mail-history){target="_blank"}** y haz clic en **Configurar**.

2. En la ventana, completa los datos:
    - **Habilitar recepción por correo** — marca la casilla para que la dirección empiece a recibir documentos.
    - **Alias de correo** — la parte de la dirección anterior a la @. Usa letras de la a a la z y números. Puedes separarlos con un punto, un guion bajo o un guion.
    - **Remitentes permitidos** — las direcciones de correo desde las que aceptas documentos, una por línea. Si dejas el campo vacío, Etendo acepta correos de cualquier remitente cuya identidad haya po
dido comprobar.

3. Haz clic en **Guardar**.

<figure markdown="span">
  ![Ventana de configuración del correo con la casilla Habilitar recepción por correo, el Alias de correo con el dominio fijo inbox.etendo.ai y el campo Remitentes permitidos](assets/como-recibir-documentos-por-correo-1.png)
  <figcaption>Ventana de configuración, abierta desde el Historial de correo, con la recepción todavía desactivada.</figcaption>
</figure>

!!! tip "Limita los remitentes"
    Si solo vas a reenviar tú las facturas, o solo te las mandan unos pocos proveedores, escribe sus direcciones en **Remitentes permitidos**. Así Etendo solo acepta correos de esas direcciones.

!!! warning "Si cambias el alias, la dirección anterior deja de funcionar"
    Los correos que se envíen a la dirección anterior ya no llegan a Etendo. Avisa a tus proveedores de la nueva dirección y actualiza las reglas de reenvío de tu correo, si las tienes.

## Copiar la dirección

En **[Compras > Bandeja de facturas](https://app.etendo.ai/invoice-inbox){target="_blank"}**, el recuadro **Recibir facturas por correo** muestra el nombre de tu organización y su dirección. Haz clic en **Copiar** para llevártela al portapapeles y pegarla donde la necesites: en un reenvío, en una regla de tu correo o en un mensaje a tu proveedor.

## Consultar el historial de correo

El historial muestra cada correo que ha llegado a tu dirección. Te sirve para comprobar si un correo ha llegado y qué adjuntos traía.

1. En el menú lateral, dentro de la sección **Sistema**, haz clic en **Configuración**.
2. Selecciona **[Historial de correo](https://app.etendo.ai/invoice-mail-history){target="_blank"}**. También puedes abrirlo con **Historial de correo**, en el recuadro **Recibir facturas por correo** de la Bandeja de facturas.

<figure markdown="span">
  ![Pantalla Historial de correo en Sistema, Configuración, con las columnas Fecha de recepción, Remitente, Estado, Adjuntos y Detalle, y los botones Actualizar historial y Configurar](assets/como-recibir-documentos-por-correo-2.png)
  <figcaption>Historial de correo de una organización que todavía no ha recibido ningún correo.</figcaption>
</figure>

Arriba ves tu organización y su dirección. Si la recepción está desactivada, en lugar de la dirección aparece **Recepción desactivada**. Debajo, la lista de correos, con estas columnas:

- **Fecha de recepción** — día y hora en que llegó el correo.
- **Remitente** — la dirección desde la que se envió.
- **Estado** — qué ha pasado con el correo. Consulta [Estados del correo](#estados-del-correo).
- **Adjuntos** — los archivos que traía.
- **Detalle** — información adicional sobre el correo, si la hay.

Haz clic en **Actualizar historial** para ver los correos que acaban de llegar. Desde **Configurar** abres la misma ventana de [Configurar la dirección](#configurar-la-direccion).

### Estados del correo

| Estado | Qué significa |
|---|---|
| **Procesando** | El correo ha llegado y Etendo todavía no lo ha procesado. |
| **Recibido** | Los documentos del correo han llegado a la pantalla correspondiente, por ejemplo, a la Bandeja de facturas. |
| **Rechazado** | El correo no cumple los requisitos de recepción y sus documentos no han entrado en Etendo. |
| **Falló la entrega** | Hubo un error técnico al pasar los documentos a la pantalla correspondiente. |

Cuando un correo se rechaza, el historial indica el motivo. Por ejemplo:

- El remitente no está en **Remitentes permitidos**.
- No se ha podido comprobar que el correo venga realmente de quien lo envía.
- El correo no trae ningún adjunto válido.
- El formato del adjunto no se admite.
- El contenido se ha considerado inseguro.

!!! info "Recibido no significa que el documento esté bien leído"
    **Recibido** solo indica que el documento ha llegado. Que Etendo haya podido leer sus datos lo ves después, en el estado del documento dentro de la pantalla donde llega. Para las facturas, consulta los estados en [Gestionar la Bandeja de facturas](../../../operaciones/compras/gestionar-la-bandeja-de-facturas/gestionar-la-bandeja-de-facturas.md#estados-del-documento) *(beta)*.

## Artículos Relacionados

- [Gestionar la Bandeja de facturas](../../../operaciones/compras/gestionar-la-bandeja-de-facturas/gestionar-la-bandeja-de-facturas.md) *(beta)*
- [Cómo gestionar tu organización](../como-gestionar-tu-organizacion/como-gestionar-tu-organizacion.md)

---
Esta obra está bajo la licencia :material-creative-commons: :fontawesome-brands-creative-commons-by: :fontawesome-brands-creative-commons-sa: [CC BY-SA 2.5 ES](https://creativecommons.org/licenses/by-sa/2.5/es/){target="_blank"} de [Futit Services S.L](https://etendo.ai){target="_blank"}.
