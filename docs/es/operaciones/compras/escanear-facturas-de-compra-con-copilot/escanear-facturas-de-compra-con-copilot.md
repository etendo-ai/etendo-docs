---
title: Escanear facturas de compra con Copilot
description: >-
  Aprende a subir el PDF o la imagen de una factura de proveedor para que Copilot lea sus
  datos y complete la factura de compra en Etendo sin escribirlos a mano.
tags:
  - Copilot
  - Factura de Compra
  - Compras
  - Operaciones
  - Etendo
---

# Escanear facturas de compra con Copilot

!!! tip "Te recomendamos la Bandeja de facturas (beta)"
    Para gestionar las facturas que te envían tus proveedores, usa la [Bandeja de facturas](../gestionar-la-bandeja-de-facturas/gestionar-la-bandeja-de-facturas.md) *(beta)*. Admite PDF e imágenes, lee varias facturas a la vez y crea las facturas de compra ya completadas, con el archivo original adjunto. Puedes abrirla desde **[Compras > Bandeja de facturas](https://app.etendo.ai/invoice-inbox){target="_blank"}** o con el botón **Bandeja de facturas**, junto a **+ Nueva factura**, en la lista de facturas de compra. El escaneo desde la propia factura de compra, que se explica aquí, sigue disponible.

Sigue esta guía cuando recibas la factura de un proveedor y quieras registrarla sin escribir los datos a mano. **Copilot**, el agente de IA integrado en la interfaz de Etendo (un agente dentro de la propia plataforma que te ayuda a consultar información y a ejecutar acciones sin salir del sistema), lee el archivo de la factura, detecta el proveedor, la fecha, el número y las líneas, y completa la factura de compra por ti. Tú solo revisas lo que encontró y confirmas.

**Antes de empezar**, necesitas tener la factura del proveedor en **PDF** o como imagen (**JPG**, **PNG** o **WEBP**). Si la tienes en papel, escanéala o hazle una foto.

No hace falta que el proveedor exista en tus [contactos](../../../comercial/contactos/que-es-la-seccion-contactos/que-es-la-seccion-contactos.md): si Copilot no lo encuentra, lo crea durante el escaneo con los datos del documento (razón social, NIF y dirección), y tú solo los revisas y guardas (consulta [Crear el proveedor durante el proceso](#crear-el-proveedor-durante-el-proceso)).

Si algún producto de la factura no está en tu catálogo, puedes crearlo durante el proceso (consulta [Crear los productos durante el proceso](#crear-los-productos-durante-el-proceso)).

## Subir la factura y revisar los datos

1. Accede a **[Compras > Factura](https://app.etendo.ai/purchase-invoice){target="_blank"}** y haz clic en **+ Nueva factura**.
2. En el panel **Subir Factura**, a la derecha del formulario, arrastra el archivo a la zona "Arrastra una factura aquí" o haz clic en **selecciona un archivo**.

    <figure markdown="span">
      ![Formulario de una factura nueva con el PDF del proveedor subido en el panel Subir Factura y el botón Extraer y completar](assets/copilot-subir-archivo.png)
      <figcaption>Factura nueva todavía vacía, con el PDF del proveedor subido en el panel Subir Factura: nombre, tamaño, vista previa y el botón Extraer y completar.</figcaption>
    </figure>

3. El panel muestra el nombre y el tamaño del archivo y una vista previa del documento. Revisa que sea la factura correcta y haz clic en **Extraer y completar**. La lectura no empieza sola. Mientras Copilot lee el documento, el botón cambia a "Procesando…" y aparece el mensaje "Extrayendo datos de la factura…". Puede tardar unos segundos.
4. En la ventana **Datos detectados en la factura**, revisa el **Proveedor**, el **Nº documento** y la **Fecha de la factura** que encontró Copilot. Cada dato tiene un interruptor, activado por defecto. Haz clic en **Continuar**.

    Si la factura no indica el NIF de tu empresa, la ventana muestra el aviso "La factura no indica el NIF del destinatario." Comprueba que la factura sea realmente para tu organización antes de continuar.

    <figure markdown="span">
      ![Ventana Datos detectados en la factura con Proveedor, Nº documento y Fecha de la factura](assets/copilot-datos-detectados.png)
      <figcaption>Ventana Datos detectados en la factura, con un interruptor por cada dato de cabecera que Copilot encontró en el documento.</figcaption>
    </figure>

    Si el proveedor no está registrado en Etendo, el interruptor de **Proveedor** aparece apagado y **Continuar** queda deshabilitado: Copilot te propone crearlo con los datos del documento, como se explica en [Crear el proveedor durante el proceso](#crear-el-proveedor-durante-el-proceso) y vuelve a este paso. Si prefieres hacerlo más tarde, haz clic en **Cancelar**. La ventana se cierra sin completar nada y el archivo sigue subido, para que vuelvas a hacer clic en **Extraer y completar**.

5. En la ventana **Líneas detectadas en la factura**, confirma o ajusta cada línea: puedes cambiar la **DESCRIPCIÓN**, la **CANTIDAD** y el **PRECIO TARIFA**, y elegir el **IMPUESTO**. Haz clic en **Completar automáticamente**. Si Copilot no reconoce algún producto de la factura, se abre la ventana **Asociar productos**: consulta [Crear los productos durante el proceso](#crear-los-productos-durante-el-proceso).

    <figure markdown="span">
      ![Ventana Líneas detectadas en la factura con las columnas Descripción, Cantidad, Precio tarifa e Impuesto](assets/copilot-lineas-detectadas.png)
      <figcaption>Ventana Líneas detectadas en la factura, con las líneas que Copilot leyó del documento listas para revisar antes de completar el formulario.</figcaption>
    </figure>

6. Etendo completa y guarda la factura en **Borrador**, con su **Nº interno**. Un aviso confirma que el proceso se ejecutó. La factura queda con:
    - **Contacto** y **Dirección** del proveedor detectado.
    - **Nº documento** (tras **Mostrar más datos**) y **Fecha de la factura** del documento.
    - Las líneas vinculadas a los productos de tu catálogo, con cantidad, precio e impuesto.
    - El archivo original en la pestaña **Adjuntos** y a la vista en el panel derecho.

    <figure markdown="span">
      ![Factura de compra en Borrador completada por Copilot con contacto, líneas, totales y el PDF adjunto](assets/copilot-factura-completada.png)
      <figcaption>Factura en Borrador completada a partir del PDF: cabecera, líneas y totales completados, y el documento a la vista en el panel derecho.</figcaption>
    </figure>

## Crear el proveedor durante el proceso

<figure markdown="span">
  ![Ventana Datos detectados en la factura con el buscador de Proveedor, el mensaje Sin coincidencias y la opción Crear nuevo contacto](assets/copilot-proveedor-nuevo.png)
  <figcaption>Proveedor no encontrado: Sin coincidencias y la opción + Crear nuevo contacto.</figcaption>
</figure>

Si Copilot no encuentra el proveedor entre tus contactos, en la ventana **Datos detectados en la factura** ves un buscador con el nombre del proveedor tal como figura en la factura y el mensaje "Sin coincidencias". Copilot crea el proveedor ahí mismo con los datos que leyó del documento, sin salir del flujo:

1. Elige **+ Crear nuevo contacto** en la lista. Se abre la ventana **Nuevo contacto**, en modo Empresa, con la **Razón Social**, la **Categoría de contacto** (Proveedor) y el **NIF** ya completados con los datos del documento.

    <figure markdown="span">
      ![Ventana Nuevo contacto en modo Empresa con Razón Social, Categoría de contacto Proveedor y NIF ya completados](assets/copilot-nuevo-contacto.png)
      <figcaption>Ventana Nuevo contacto con los datos del proveedor leídos del PDF y el botón Completado todavía deshabilitado.</figcaption>
    </figure>

2. Revisa los datos y haz clic en **Guardar**. Etendo comprueba el **NIF**. Si no es correcto, muestra "El dígito de control no coincide. Revisa el número." y no guarda el contacto hasta que lo corrijas. Si es correcto, un aviso "Registro creado" confirma que se creó el contacto y el botón **Completado** se habilita.
3. Se abre la ventana **Dirección**, con la dirección de la factura ya completada (primera línea, código postal, ciudad y país) y las casillas **Dir.envíos** y **Dir.factura** marcadas. La **Región** queda vacía y puedes completarla si la necesitas. Revísala y haz clic en **Guardar**. La dirección aparece en la pestaña Dirección de la ventana **Nuevo contacto**.

    <figure markdown="span">
      ![Ventana Dirección con la dirección del PDF ya completada y las casillas Dir.envíos y Dir.factura marcadas](assets/copilot-nuevo-contacto-direccion.png)
      <figcaption>Ventana Dirección del nuevo proveedor, con la dirección leída del PDF marcada como de envío y de facturación.</figcaption>
    </figure>

4. Haz clic en **Completado**. Vuelves a la ventana **Datos detectados en la factura**: el proveedor queda seleccionado, su interruptor se activa y **Continuar** se habilita. Sigue desde el paso 4 de [Subir la factura y revisar los datos](#subir-la-factura-y-revisar-los-datos).

    <figure markdown="span">
      ![Ventana Datos detectados en la factura con el proveedor recién creado seleccionado y su interruptor activado](assets/copilot-proveedor-creado.png)
      <figcaption>Proveedor recién creado ya seleccionado en la ventana, con su interruptor activado y Continuar habilitado.</figcaption>
    </figure>

## Crear los productos durante el proceso

<figure markdown="span">
  ![Ventana Asociar productos con la línea extraída del PDF y el selector Producto en + Crear producto](assets/copilot-asociar-productos.png)
  <figcaption>Ventana Asociar productos: por cada línea no identificada, lo extraído del PDF y el selector Producto, con Continuar deshabilitado.</figcaption>
</figure>

Si Copilot no identifica algún producto de la factura, al hacer clic en **Completar automáticamente** se abre la ventana **Asociar productos**, que muestra por cada línea lo **EXTRAÍDO** de la factura (nombre, cantidad y precio unitario) y un selector **PRODUCTO**. En cada línea puedes elegir un producto existente, crear uno nuevo u omitir la línea. Como indica la ventana, las líneas omitidas puedes añadirlas a mano más tarde. **Continuar** se habilita cuando todas las líneas están resueltas.

1. Abre el selector **PRODUCTO** de la línea. Muestra un buscador con el nombre detectado y las opciones **+ Crear producto** y **Omitir línea**. Si no hay coincidencias, indica "Sin resultados".

    <figure markdown="span">
      ![Selector Producto de la ventana Asociar productos con el buscador, Sin resultados, + Crear producto y Omitir línea](assets/copilot-asociar-productos-opciones.png)
      <figcaption>Opciones del selector Producto: buscador con el nombre detectado, + Crear producto y Omitir línea.</figcaption>
    </figure>

2. Elige **+ Crear producto**. Se abre la ventana **Nuevo producto**, con los campos obligatorios ya completados: **Nombre** y **Clave de búsqueda** (tomados de la factura), **Unidad de medida** y **Categoría fiscal**.

    <figure markdown="span">
      ![Ventana Nuevo producto con Nombre, Clave de búsqueda, Unidad de medida y Categoría fiscal ya completados](assets/copilot-nuevo-producto.png)
      <figcaption>Ventana Nuevo producto con los datos leídos del PDF y los campos obligatorios ya completados.</figcaption>
    </figure>

3. Revisa los datos y haz clic en **Crear**. El producto queda asociado a la línea en la ventana **Asociar productos**.

    <figure markdown="span">
      ![Ventana Asociar productos con el producto recién creado asociado a la línea y Continuar habilitado](assets/copilot-producto-asociado.png)
      <figcaption>Producto recién creado asociado a la línea, con Continuar ya habilitado.</figcaption>
    </figure>

4. Cuando todas las líneas estén resueltas, haz clic en **Continuar**. Etendo guarda la factura en **Borrador** con todas las líneas, incluida la del producto nuevo, como en el paso 6 de [Subir la factura y revisar los datos](#subir-la-factura-y-revisar-los-datos).

## Revisar y confirmar la factura

Revisa los datos, sobre todo el contacto y los productos de cada línea, y haz clic en **Confirmar** cuando todo coincida con el documento del proveedor. A partir de ahí puedes consultarla en [Gestionar tus facturas de compra](../gestionar-tus-facturas-de-compra/gestionar-tus-facturas-de-compra.md) y registrar su pago con [Añadir pagos a tu factura de compra](../anadir-pagos-a-tu-factura-de-compra/anadir-pagos-a-tu-factura-de-compra.md).

## Artículos Relacionados

- [Registrar una factura de compra](../registrar-una-factura-de-compra/registrar-una-factura-de-compra.md)
- [Gestionar tus facturas de compra](../gestionar-tus-facturas-de-compra/gestionar-tus-facturas-de-compra.md)
- [Añadir pagos a tu factura de compra](../anadir-pagos-a-tu-factura-de-compra/anadir-pagos-a-tu-factura-de-compra.md)

---
Esta obra está bajo la licencia :material-creative-commons: :fontawesome-brands-creative-commons-by: :fontawesome-brands-creative-commons-sa: [CC BY-SA 2.5 ES](https://creativecommons.org/licenses/by-sa/2.5/es/){target="_blank"} de [Futit Services S.L](https://etendo.ai){target="_blank"}.
