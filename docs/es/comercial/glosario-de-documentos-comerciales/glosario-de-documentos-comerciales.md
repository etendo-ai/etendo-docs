---
title: Glosario de documentos comerciales
description: >-
    Definiciones de los términos que vas a encontrar en los documentos de
    Compras y Ventas de Etendo: presupuestos, pedidos, albaranes, facturas,
    pagos, cobros, devoluciones y rectificativas.
tags:
    - Compras
    - Ventas
    - Comercial
    - Glosario
    - Etendo
---

# Glosario de documentos comerciales

Compras y Ventas usan casi los mismos documentos y los mismos estados. Cuando un término funciona distinto en una compra que en una venta, la definición te lo indica.

## Albarán

Documento que acompaña la entrega de la mercancía, también llamado remito o nota de entrega. Solo recoge productos y cantidades, sin precios ni impuestos. En compras, el **albarán de compra** registra lo que te entrega un proveedor, y en Etendo también se le llama **recepción**. En ventas, el **albarán de venta** registra lo que le entregas al cliente, y su PDF tiene espacio para que lo firme al recibir la mercancía. Puedes generarlo desde un pedido o una factura confirmados, o crearlo con **+ Nuevo albarán**, y al confirmarlo puedes generar la factura en el mismo paso. Ver [Crear y gestionar albaranes de compra](../../operaciones/compras/crear-y-gestionar-albaranes-de-compra/crear-y-gestionar-albaranes-de-compra.md) y [Crear y gestionar albaranes](../ventas/crear-y-gestionar-albaranes/crear-y-gestionar-albaranes.md).

## Albarán de devolución

Documento que registra la mercancía que se devuelve, vinculado al albarán con el que se entregó. En compras, es la mercancía que le devuelves a un proveedor; en ventas, la que te devuelve un cliente y vuelve a tu almacén. Lo creas desde el albarán ya Completado con **Crear Devolución**, que abre un asistente de dos pasos, o con **+ Nuevo albarán de devolución**. Al confirmarlo, el interruptor **Crear Factura Rectificativa** viene activado para generar la rectificativa en el mismo paso. En ventas, algunas ventanas lo llaman **Recepción de Devolución**: es el mismo documento. Ver [Gestionar tus albaranes de devolución](../../operaciones/compras/gestionar-tus-albaranes-de-devolucion/gestionar-tus-albaranes-de-devolucion.md) y [Crear y gestionar devoluciones](../ventas/crear-y-gestionar-devoluciones/crear-y-gestionar-devoluciones.md#el-albaran-de-devolucion).

## Bajo evaluación

Solo en ventas. Estado de un presupuesto de venta que ya confirmaste y que espera la respuesta del cliente. En este estado solo puedes cambiar las **Notas**. Desde aquí, el presupuesto termina en uno de tres estados de cierre: **Cerrado - Rechazado**, si el cliente no acepta, o **Cerrado - Pedido creado** y **Cerrado - Factura creada**, si acepta. Ver [Crear y gestionar presupuestos](../ventas/crear-y-gestionar-presupuestos/crear-y-gestionar-presupuestos.md#estados-del-documento).

## Bandeja de facturas

*(beta)* Pantalla de Compras donde reúnes las facturas que te envían tus proveedores antes de que pasen a ser facturas de compra. Subes los archivos en PDF, JPG o PNG, hasta 20 a la vez, o reenvías las facturas a la [dirección de recepción por correo](#direccion-de-recepcion-por-correo) de tu organización, y Etendo lee de cada uno el proveedor, la fecha, el número y las líneas. Tú revisas y corriges los datos, y al confirmar se crea la factura de compra ya **Completada**, con el archivo original adjunto. Mientras un documento está en la bandeja no es todavía una factura: si no es una factura válida, lo descartas. Ver [Gestionar la Bandeja de facturas](../../operaciones/compras/gestionar-la-bandeja-de-facturas/gestionar-la-bandeja-de-facturas.md) *(beta)*.

## Borrador

Estado en el que se crean los documentos y en el que puedes cambiar cualquier dato. **Guardar** y la papelera para eliminar solo están disponibles en este estado, y todavía no puedes enviar ni imprimir el documento. Las facturas que generas desde un pedido o un albarán no pasan por Borrador: se crean ya en estado Completado, tanto en compras como en ventas. En ventas, el pedido o la factura que creas desde un presupuesto sí se crean en Borrador. La rectificativa que se genera al confirmar un albarán de devolución se crea en Borrador en ventas y ya Completada en compras. Ver [Gestionar tus pedidos de compra](../../operaciones/compras/gestionar-tus-pedidos-de-compra/gestionar-tus-pedidos-de-compra.md#estados-del-documento) y [Crear y gestionar pedidos](../ventas/crear-y-gestionar-pedidos/crear-y-gestionar-pedidos.md#estados-del-documento).

## Cant. movida

Columna de las líneas del albarán con las unidades que entregas, en ventas, o que recibes, en compras. A su lado, **Cant. pedido** muestra las unidades del pedido del que sale el albarán, como referencia. Si el albarán no sale de un pedido, queda vacía. En el albarán de devolución de compra, la columna se llama **Cant. a devolver**. Ver [Crear y gestionar albaranes de compra](../../operaciones/compras/crear-y-gestionar-albaranes-de-compra/crear-y-gestionar-albaranes-de-compra.md#2-completa-el-formulario) y [Crear y gestionar albaranes](../ventas/crear-y-gestionar-albaranes/crear-y-gestionar-albaranes.md#2-completa-el-formulario).

## Clonar

Acción que crea un borrador nuevo con los mismos datos de un documento, para no volver a escribirlos. Está en el pedido, el albarán y la factura, tanto de compra como de venta, y también en el presupuesto de venta. Te sirve cuando ya no puedes cambiar el original: por ejemplo, un pedido que ya tiene albarán o factura, o un presupuesto que rechazaste para rehacerlo. El albarán de devolución de compra no tiene esta acción. Ver [Gestionar tus pedidos de compra](../../operaciones/compras/gestionar-tus-pedidos-de-compra/gestionar-tus-pedidos-de-compra.md#acciones-disponibles) y [Crear y gestionar presupuestos](../ventas/crear-y-gestionar-presupuestos/crear-y-gestionar-presupuestos.md#acciones-disponibles).

## Cobro

Solo en ventas. Registro del dinero que te paga un cliente por una factura de venta Completada. Se crea con **Añadir cobro** y puedes cobrar la factura de una vez o en varios cobros parciales: el saldo pendiente baja con cada uno. Cada cobro tiene su propio estado, independiente del de la factura (por ejemplo, **Cobro depositado**). Si te pagan unos céntimos de menos por redondeo, la opción **Ajustar diferencia** da la factura por cobrada, pero no la uses para perdonar un saldo real. En compras, el equivalente es el [pago](#pago). Ver [Añadir cobros a tu factura de venta](../ventas/anadir-cobros-a-tu-factura-de-venta/anadir-cobros-a-tu-factura-de-venta.md).

## Completado

Estado de un documento que ya confirmaste con **Confirmar**. Queda bloqueado y no se puede cambiar. Desde un documento Completado generas los siguientes pasos: el albarán, la factura, la devolución, los pagos o los cobros, y ya puedes enviarlo e imprimirlo. En un albarán de venta, Completado significa además que la mercancía ya salió de tu almacén. El presupuesto de venta no usa este estado: pasa a [Bajo evaluación](#bajo-evaluacion). Para corregir un pedido o una factura Completados, consulta [Reactivar](#reactivar). Ver [Gestionar tus facturas de compra](../../operaciones/compras/gestionar-tus-facturas-de-compra/gestionar-tus-facturas-de-compra.md#estados-del-documento) y [Gestionar tus facturas de venta](../ventas/gestionar-tus-facturas-de-venta/gestionar-tus-facturas-de-venta.md#estados-del-documento).

## Condiciones de pago

Indican cuándo se tiene que pagar una factura: cuándo le pagas al proveedor, en compras, o cuándo te paga el cliente, en ventas. Vienen de la ficha del contacto y puedes cambiarlas solo para un presupuesto, un pedido o una factura. En compras, Etendo calcula con ellas la fecha de vencimiento, que ves en la columna **Vencimiento** de la lista de facturas. En ventas, si necesitas otras, puedes crearlas desde el propio documento con **+ Crear condición de pago**. Ver [Registrar una factura de compra](../../operaciones/compras/registrar-una-factura-de-compra/registrar-una-factura-de-compra.md#registrar-la-factura-a-mano) y [Crear y gestionar pedidos](../ventas/crear-y-gestionar-pedidos/crear-y-gestionar-pedidos.md#2-completa-el-formulario).

## Contacto

En los documentos de compra y de venta, el campo **Contacto** es la otra parte: el proveedor en compras y el cliente en ventas. Al elegirlo, la **Dirección**, la **Tarifa**, el **Método de pago** y las **Condiciones de pago** se completan con los datos de su ficha, y puedes cambiarlos solo para ese documento. En compras, el contacto tiene que tener el rol **Proveedor** activo. Si todavía no existe, puedes crearlo desde el documento con **+ Crear contacto**, o mientras Copilot lee una factura de compra con **+ Crear nuevo contacto**. En el presupuesto de venta, si el cliente ya superó el límite de crédito de su ficha, ves un aviso informativo que no te impide guardar ni confirmar. Ver [¿Qué es la sección Contactos?](../contactos/que-es-la-seccion-contactos/que-es-la-seccion-contactos.md).

## Copilot

El agente de inteligencia artificial (IA) integrado en Etendo, que te ayuda a consultar información y a ejecutar acciones sin salir del sistema. Actúa de dos formas en los documentos comerciales: como chat, desde el acceso **Copilot**, en la esquina superior derecha de la pantalla, al que le pides en lenguaje natural lo que necesitas (por ejemplo, *"Crea un cliente nuevo"* o *"Registra una venta"*); y en el escaneo de facturas de compra, donde lee la factura de un proveedor, en PDF o como imagen, y completa la factura de compra por ti. En ese caso la deja guardada en Borrador para que la revises y la confirmes. Ver [Navegar en Etendo](../../primeros-pasos/navegar-en-etendo/navegar-en-etendo.md#acciones-rapidas) y [Escanear facturas de compra con Copilot](../../operaciones/compras/escanear-facturas-de-compra-con-copilot/escanear-facturas-de-compra-con-copilot.md). Ver también [Bandeja de facturas](#bandeja-de-facturas) *(beta)*.

## Dejar a crédito / Dar vuelto

Solo en ventas. Opciones de la ventana **Nuevo cobro** cuando el cliente te paga más de lo que debe la factura. **Dejar a crédito** guarda el sobrante a favor del cliente, para aplicarlo a otra factura suya más adelante. **Dar vuelto** significa devolverle el sobrante, es decir, darle el cambio: el cobro se registra por el total exacto de la factura y no genera crédito. Hasta que elijas una de las dos no puedes confirmar el cobro. Ver [Añadir cobros a tu factura de venta](../ventas/anadir-cobros-a-tu-factura-de-venta/anadir-cobros-a-tu-factura-de-venta.md#si-el-cliente-paga-de-mas).

## Descuento total / Descuento global

**Descuento total** es un porcentaje de descuento sobre todo el documento, que se suma al descuento de cada línea. Se calcula sobre el subtotal que queda después de los descuentos de las líneas. Lo añades con **+ Añadir descuento total** en el panel de totales de un presupuesto, un pedido o una factura. Cuando importas un pedido a una factura, la ventana llama **descuento global** al **Descuento total** de ese pedido y te deja llevarlo a la factura con el mismo porcentaje. Ver [Facturación agrupada y cobros parciales](../ventas/facturacion-agrupada-y-cobros-parciales/facturacion-agrupada-y-cobros-parciales.md#si-los-pedidos-tienen-descuento-global) y [Registrar una factura de compra](../../operaciones/compras/registrar-una-factura-de-compra/registrar-una-factura-de-compra.md#si-el-pedido-tiene-descuento-global).

## Devolución

Operación con la que la mercancía vuelve a quien la envió: en compras, tú le devuelves al proveedor lo que te había enviado; en ventas, el cliente te devuelve lo que le habías entregado. Se registra en dos pasos: el [albarán de devolución](#albaran-de-devolucion), para la mercancía, y la [factura rectificativa](#factura-rectificativa), para el importe. Si no hay mercancía de por medio y solo hay que corregir un importe, basta con una factura rectificativa. Ver [Crear una devolución de compra](../../operaciones/compras/crear-una-devolucion-de-compra/crear-una-devolucion-de-compra.md) y [Crear y gestionar devoluciones](../ventas/crear-y-gestionar-devoluciones/crear-y-gestionar-devoluciones.md).

## Dirección de recepción por correo

*(beta)* Dirección de correo propia de tu organización, con la forma `alias@inbox.etendo.ai`, a la que puedes enviar o reenviar documentos para que entren solos en Etendo. Hoy recibe facturas de proveedor, que llegan a la [Bandeja de facturas](#bandeja-de-facturas) con el origen **Correo**. Tú eliges el alias y qué remitentes están permitidos, y en el **Historial de correo** ves cada correo recibido. Ver [Cómo recibir documentos por correo](../../sistema/configuracion/como-recibir-documentos-por-correo/como-recibir-documentos-por-correo.md) *(beta)*.

## Enviar / Descargar

Icono con forma de sobre que abre la ventana de envío por email, con el PDF del documento ya adjunto y el correo del contacto en **Para**. Desde esa ventana también puedes usar **Descargar PDF** para mandarlo por otro medio. Solo aparece cuando el documento ya salió de Borrador. Cada envío queda guardado en la sección **EMAILS** de la vista detalle, con la fecha, el destinatario y si salió bien, y reenviarlo no cambia el estado del documento. En ventas sirve para el presupuesto, el pedido, el albarán y la factura; en compras, para el pedido que le mandas al proveedor, porque la factura de compra la recibes tú. Ver [Enviar documentos por email](../ventas/enviar-documentos-por-email/enviar-documentos-por-email.md).

## Estado de entrega / Estado de recepción

Porcentaje de la mercancía de un pedido o una factura que ya entregaste o recibiste con un albarán. En ventas se llama **Estado de entrega** y en el documento aparece como **Entregado** (por ejemplo, **Entregado 0%**). En compras se llama **Estado de recepción** y en el documento aparece como **Recibido** (por ejemplo, **Recibido 100%**). Si falta mercancía, puedes crear el albarán desde el pedido o desde la factura. Ver [Gestionar tus facturas de compra](../../operaciones/compras/gestionar-tus-facturas-de-compra/gestionar-tus-facturas-de-compra.md#vista-lista) y [Gestionar tus facturas de venta](../ventas/gestionar-tus-facturas-de-venta/gestionar-tus-facturas-de-venta.md#vista-lista).

## Estado de facturación

Porcentaje de un pedido o un albarán que ya está facturado, con un indicador circular en la lista. En el documento aparece como **Facturado** (por ejemplo, **Facturado 100%**). Funciona igual en compras y en ventas. En el albarán de devolución, **Facturado** muestra cuánto de la devolución ya está en una factura rectificativa, y en la lista de devoluciones de compra la columna se llama **Estado de factura**. Ver [Crear y gestionar albaranes de compra](../../operaciones/compras/crear-y-gestionar-albaranes-de-compra/crear-y-gestionar-albaranes-de-compra.md#gestionar-albaranes) y [Crear y gestionar albaranes](../ventas/crear-y-gestionar-albaranes/crear-y-gestionar-albaranes.md#1-busca-el-albaran).

## Factura de compra

Solo en compras. Documento con el que registras lo que le debes a un proveedor y cuándo tienes que pagarle. Puedes registrarla con Copilot, a mano o generándola desde un pedido o un albarán de compra confirmados. En el campo **Tipo de documento** eliges *Factura* para una compra normal. Ver [Registrar una factura de compra](../../operaciones/compras/registrar-una-factura-de-compra/registrar-una-factura-de-compra.md).

## Factura de venta

Solo en ventas. Documento con el que formalizas la venta y dejas constancia de lo que te debe el cliente. Puedes crearla desde cero con **+ Nueva factura**, o generarla desde un presupuesto aceptado, un pedido confirmado o un albarán completado. Al confirmarla, se abre la ventana **¿Gestionar envío?** para crear el albarán en el mismo paso, si entregas la mercancía en ese momento. Con la factura confirmada ya puedes registrar los cobros y enviársela al cliente. Ver [Crear una factura de venta](../ventas/crear-una-factura-de-venta/crear-una-factura-de-venta.md).

## Factura rectificativa

Factura que corrige el importe de otra ya confirmada, por ejemplo por un precio mal facturado, un descuento o una devolución de mercancía. Solo recoge la diferencia, en más o en menos, y no sustituye a la original. En compras, registras la que te envía el proveedor; en ventas, la emites tú al cliente. Se crea en la ventana **Factura** eligiendo *Factura rectificativa* en **Tipo de documento**, y para confirmarla tienes que indicar en la pestaña **Rectificaciones** qué factura corrige. Si baja el importe, queda como [saldo a favor](#saldo-a-favor). Ver [Registrar una factura rectificativa](../../operaciones/compras/registrar-una-factura-rectificativa/registrar-una-factura-rectificativa.md) y [Crear una factura rectificativa](../ventas/crear-una-factura-rectificativa/crear-una-factura-rectificativa.md).

## Fecha del movimiento

Fecha de un albarán o de un albarán de devolución: el día en que la mercancía sale o entra en tu almacén. En ventas, es el día en que entregas la mercancía al cliente; en compras, el día en que la recibes del proveedor. Viene con la fecha de hoy y puedes cambiarla. Ver [Crear y gestionar albaranes de compra](../../operaciones/compras/crear-y-gestionar-albaranes-de-compra/crear-y-gestionar-albaranes-de-compra.md#2-completa-el-formulario) y [Crear y gestionar albaranes](../ventas/crear-y-gestionar-albaranes/crear-y-gestionar-albaranes.md#2-completa-el-formulario).

## Gestionar envío y factura / Gestionar recepción y factura

Botón de un pedido Completado que abre una ventana para crear lo que falta: el albarán con las unidades pendientes y la factura por el importe pendiente de facturar. En ventas se llama **Gestionar envío y factura**. En compras se llama **Gestionar recepción y factura**, y pasa a **Gestionar factura** cuando ya recibiste toda la mercancía. En los dos casos desaparece cuando el pedido está entregado o recibido, y facturado, al 100 %. En una factura Completada, el botón **Gestionar envío** (ventas) o **Gestionar recepción** (compras) crea el albarán con lo que falta. Ver [Gestionar tus pedidos de compra](../../operaciones/compras/gestionar-tus-pedidos-de-compra/gestionar-tus-pedidos-de-compra.md#gestionar-los-documentos-pendientes) y [Crear y gestionar pedidos](../ventas/crear-y-gestionar-pedidos/crear-y-gestionar-pedidos.md#4-genera-los-documentos-pendientes).

## Igualar

Botón de las ventanas **Nuevo pago** (compras) y **Nuevo cobro** (ventas) que ajusta el **Importe** para que la **Diferencia** del resumen quede en cero. También funciona cuando combinas dinero con saldo a favor. Ver [Añadir pagos a tu factura de compra](../../operaciones/compras/anadir-pagos-a-tu-factura-de-compra/anadir-pagos-a-tu-factura-de-compra.md#registrar-un-pago) y [Añadir cobros a tu factura de venta](../ventas/anadir-cobros-a-tu-factura-de-venta/anadir-cobros-a-tu-factura-de-venta.md#registrar-un-cobro).

## Importar desde recibo

Solo en compras. Opción de la pestaña **Líneas** de una factura de compra que trae las líneas de un albarán de compra de ese mismo proveedor. Aquí "recibo" significa albarán de compra (la recepción de la mercancía), no un comprobante de pago. Solo muestra los albaranes que tienen algo pendiente de facturar, y puedes elegir qué líneas y cuántas unidades traer. En la factura de venta, la opción equivalente se llama **Importar desde albarán**. Ver [Registrar una factura de compra](../../operaciones/compras/registrar-una-factura-de-compra/registrar-una-factura-de-compra.md#anadir-las-lineas).

## Método de pago

Forma de pago de un documento, por ejemplo **Efectivo** o **Transferencia bancaria**: cómo le pagas al proveedor o cómo te paga el cliente. Viene de la ficha del contacto y puedes cambiarlo solo para un documento. En el pedido, de compra o de venta, aparece tras **Mostrar más datos**. En la factura de compra es obligatorio. Al registrar un pago o un cobro también puedes cambiarlo solo para ese movimiento. Ver [Añadir pagos a tu factura de compra](../../operaciones/compras/anadir-pagos-a-tu-factura-de-compra/anadir-pagos-a-tu-factura-de-compra.md) y [Añadir cobros a tu factura de venta](../ventas/anadir-cobros-a-tu-factura-de-venta/anadir-cobros-a-tu-factura-de-venta.md).

## Nº documento / Nº interno

En ventas, el **Nº documento** es el número que Etendo le asigna al documento al guardarlo. En compras, la factura tiene dos números. El **Nº documento** es el que el proveedor puso en su factura, y lo escribes tú. El **Nº interno** es el número con el que Etendo guarda la factura (por ejemplo, `FC1000015`, o `FCR1000003` en una factura rectificativa), y no se puede cambiar. En el albarán de compra, el **Nº documento** también es el número del albarán del proveedor y puedes dejarlo en blanco. Ver [Registrar una factura de compra](../../operaciones/compras/registrar-una-factura-de-compra/registrar-una-factura-de-compra.md#registrar-la-factura-a-mano) y [Crear una factura de venta](../ventas/crear-una-factura-de-venta/crear-una-factura-de-venta.md#crear-la-factura).

## Pago

Solo en compras. Registro del dinero que le pagas a un proveedor por una factura de compra Completada. Se crea con **Añadir pago** y puedes repartir la factura en varios pagos parciales: el saldo pendiente baja con cada pago confirmado. Cada pago tiene su propio estado, independiente del de la factura: empieza en Borrador y cambia al confirmarlo (por ejemplo, **Pago depositado**). En ventas, el equivalente es el [cobro](#cobro). Ver [Añadir pagos a tu factura de compra](../../operaciones/compras/anadir-pagos-a-tu-factura-de-compra/anadir-pagos-a-tu-factura-de-compra.md).

## Pedido de compra

Solo en compras. Documento con el que solicitas productos o servicios a un proveedor. Al confirmarlo, puedes generar en el mismo paso el albarán y la factura, o hacerlo más adelante con **Gestionar recepción y factura**. No es obligatorio: puedes registrar una factura de compra sin pedido previo. Ver [Crear un pedido de compra](../../operaciones/compras/crear-un-pedido-de-compra/crear-un-pedido-de-compra.md).

## Pedido de venta

Solo en ventas. Documento con el que registras el compromiso con tu cliente: qué le entregas, a qué precio y en qué condiciones de pago. Puedes crearlo desde cero o desde un presupuesto aceptado, sin volver a escribir los datos. Al confirmarlo, puedes generar en el mismo paso el albarán y la factura, o hacerlo más adelante con **Gestionar envío y factura**. No es obligatorio: para servicios o ventas sin entrega puedes facturar directamente. Ver [Crear y gestionar pedidos](../ventas/crear-y-gestionar-pedidos/crear-y-gestionar-pedidos.md).

## Presupuesto de venta

Solo en ventas. Oferta que le envías a un cliente antes de que se comprometa a comprar, con productos, precios, descuentos y condiciones de pago. Es opcional, y en **Válido hasta** indicas hasta qué fecha mantienes la oferta. Cuando el cliente acepta, lo conviertes en un pedido de venta o en una factura con **Confirmar**; si no acepta, lo cierras con **Rechazar**. Una vez enviado a evaluación ya no puede volver a Borrador: para cambiarlo, lo rechazas y creas uno nuevo con [Clonar](#clonar). Ver [Crear y gestionar presupuestos](../ventas/crear-y-gestionar-presupuestos/crear-y-gestionar-presupuestos.md).

## Reactivar

Acción del menú ⋮ que devuelve un pedido o una factura Completados a Borrador, para corregirlos y confirmarlos de nuevo. Funciona igual en compras y en ventas. En un pedido, solo está disponible mientras no tenga albaranes ni facturas relacionados; si ya los tiene, usa [Clonar](#clonar). En una factura, solo si no tiene pagos o cobros, no se ha enviado a la administración tributaria y, si incluye mercancía, todavía no la has recibido (compras) o entregado (ventas). Si no puedes reactivar la factura, corrígela con una factura rectificativa. Ver [Gestionar tus facturas de compra](../../operaciones/compras/gestionar-tus-facturas-de-compra/gestionar-tus-facturas-de-compra.md#acciones-disponibles) y [Gestionar tus facturas de venta](../ventas/gestionar-tus-facturas-de-venta/gestionar-tus-facturas-de-venta.md#acciones-disponibles).

## Relación albarán-factura

Solo en compras. Ventana de solo consulta que muestra qué línea de cada factura de compra se emparejó con qué línea de albarán, de compra o de devolución. Te sirve para comprobar que lo que te facturó el proveedor coincide con lo que recibiste o devolviste. Ver [Relación albarán-factura](../../operaciones/compras/relacion-albaran-factura/relacion-albaran-factura.md).

## Saldo a favor

Dinero pendiente a favor de una de las partes, normalmente por una factura rectificativa que baja el importe. En compras, es lo que te debe el proveedor. En ventas, es lo que le debes al cliente, por una rectificativa o por un crédito de una vez que pagó de más. En la columna **Saldo pendiente** se muestra con la etiqueta **A favor** y el importe. No se descuenta solo de una factura concreta: lo aplicas tú en la sección **Saldo a favor y crédito disponible** de la ventana **Nuevo pago** (compras) o **Nuevo cobro** (ventas). Ver [Añadir pagos a tu factura de compra](../../operaciones/compras/anadir-pagos-a-tu-factura-de-compra/anadir-pagos-a-tu-factura-de-compra.md#aplicar-saldo-a-favor-y-credito-disponible) y [Añadir cobros a tu factura de venta](../ventas/anadir-cobros-a-tu-factura-de-venta/anadir-cobros-a-tu-factura-de-venta.md#aplicar-saldo-a-favor-o-credito-disponible).

## Saldo pendiente

Lo que queda por pagar, en compras, o por cobrar, en ventas, de una factura. Lo ves en la columna **Saldo pendiente** de la lista de facturas y, en una factura Completada, en la barra superior como **Pendiente** y el importe. Pasa a **Pagado** cuando el saldo llega a 0. En ventas, el indicador muestra **Vencido** si pasa la fecha de vencimiento sin cobrar todo. En compras, la barra superior no distingue si la factura está vencida, pero el punto de color de la columna **Vencimiento** sí. Ver [Gestionar tus facturas de compra](../../operaciones/compras/gestionar-tus-facturas-de-compra/gestionar-tus-facturas-de-compra.md#vista-lista) y [Gestionar tus facturas de venta](../ventas/gestionar-tus-facturas-de-venta/gestionar-tus-facturas-de-venta.md#vista-lista).

## Tarifa

Lista de precios que se aplica a un presupuesto, un pedido o una factura, y con la que se calculan los precios de las líneas. Viene de la ficha del contacto, es obligatoria y puedes cambiarla solo para ese documento. El albarán no tiene precios, así que al generar la factura desde un albarán eliges la tarifa en la ventana de creación. En compras, si el proveedor no tiene una tarifa de compra configurada, no puedes generar la factura desde el albarán. Ver [Crear y gestionar albaranes de compra](../../operaciones/compras/crear-y-gestionar-albaranes-de-compra/crear-y-gestionar-albaranes-de-compra.md#3-genera-la-factura-o-la-devolucion) y [Crear y gestionar albaranes](../ventas/crear-y-gestionar-albaranes/crear-y-gestionar-albaranes.md#4-genera-la-factura-pendiente).

---

## Artículos Relacionados

- [¿Qué es la sección Ventas?](../ventas/que-es-la-seccion-ventas/que-es-la-seccion-ventas.md)
- [¿Qué es la sección Compras?](../../operaciones/compras/que-es-la-seccion-compras/que-es-la-seccion-compras.md)
- [Glosario de Finanzas](../../finanzas/glosario-de-finanzas/glosario-de-finanzas.md)

---
Esta obra está bajo la licencia :material-creative-commons: :fontawesome-brands-creative-commons-by: :fontawesome-brands-creative-commons-sa: [CC BY-SA 2.5 ES](https://creativecommons.org/licenses/by-sa/2.5/es/){target="_blank"} de [Futit Services S.L](https://etendo.ai){target="_blank"}.
