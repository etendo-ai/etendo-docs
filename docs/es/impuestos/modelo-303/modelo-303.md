---
title: Modelo 303
description: Calcula tu autoliquidación del IVA con las facturas del período, revisa sus casillas, crea una rectificativa y preséntala a la AEAT desde Etendo.
tags:
    - Impuestos
    - Fiscalidad
    - IVA
    - Modelo 303
    - Etendo
    - Cómo hacer
---

# Modelo 303

El **Modelo 303** es la autoliquidación trimestral (o mensual) del IVA. Tu empresa cobra IVA a sus clientes en cada venta y paga IVA en sus propias compras: con el Modelo 303 declaras a la Agencia Tributaria, en cada período, la diferencia entre los dos importes. Si el IVA de tus ventas supera al de tus compras, pagas la diferencia; si es al revés, la compensas en períodos siguientes o pides su devolución.

Se gestiona en **[Impuestos > Modelos Fiscales](https://app.etendo.ai/fiscal-models){target="_blank"}**, donde Etendo calcula sus casillas con los impuestos de tus facturas de venta y de compra del período. Lo que el 303 comparte con los demás modelos (activarlo, crear la declaración, el listado y los estados) está en [Modelos Fiscales](../modelos-fiscales/modelos-fiscales.md).

!!! info "Marco normativo del Modelo 303"
    Esta autoliquidación está regulada por la Orden EHA/3786/2008, de 29 de diciembre, con dos modificaciones relevantes recientes:

    - **Autoliquidación rectificativa** — la Orden HAC/819/2024, de 30 de julio, introdujo este sistema para corregir declaraciones ya presentadas, aplicable desde las declaraciones de septiembre 2024 (mensuales) o del tercer trimestre 2024 (trimestrales).
    - **Pago a cuenta de carburantes** — la Orden HAC/27/2026, de 22 de enero, añadió la deducción del pago a cuenta de entregas de gasolinas, gasóleos y biocarburantes del régimen de depósito distinto del aduanero, aplicable desde las declaraciones de febrero 2026 (mensuales) o del segundo trimestre 2026 (trimestrales).
    - **Periodicidad trimestral** — plazo del 1 al 20 del mes siguiente al trimestre, salvo el cuarto trimestre, que se presenta del 1 al 30 de enero del año siguiente.
    - **Periodicidad mensual** — obligatoria para Grandes Empresas (facturación superior a 6.010.121,04 € el año anterior), grupos de IVA y organizaciones inscritas en el REDEME; el plazo llega hasta el día 30 del mes siguiente (o el último día de febrero para el período de enero).

## El Ejemplo de Este Artículo

Para seguir el proceso de principio a fin, este artículo usa un mismo caso en todas sus secciones: una distribuidora de productos lácteos prepara el 303 del **cuarto trimestre de 2026**. En ese trimestre:

- Vendió leche y queso a su cliente Distribuciones Serrano SL en octubre y en noviembre, y en la factura de noviembre añadió un servicio de transporte refrigerado.
- Emitió otras ventas menores durante el trimestre, que también entran en el cálculo.
- Compró leche cruda y envases isotérmicos a su proveedor Suministros Castilla SL.
- Pagó el mantenimiento de su línea de envasado a Reformas Gran Vía SL.

Todas las facturas están confirmadas. Cada sección explica primero cómo funciona la pantalla y después, salvo en las de preparación, qué ves en el ejemplo.

El proceso completo sigue esta secuencia:

1. Activas el Modelo 303 en el Catálogo de modelos (una única vez).
2. Creas una declaración para el año y el período que corresponda.
3. Revisas las pestañas (Casillas, Facturas, Incidencias) y completas los datos pendientes, como el **Tipo de declaración**. Si cambias una factura del período, haces clic en **Calcular** para rehacer el cálculo, y en **Guardar** para no perder lo que cambiaste a mano.
4. Generas el fichero con **Generar fichero 303** si vas a presentarlo tú en la Sede electrónica de la AEAT.
5. Haces clic en **Registrar/Presentar**: registras una presentación que hiciste fuera, con o sin acuse de recibo, o eliges la presentación directa a la AEAT.
6. Si no subiste el justificante al presentar, lo subes después desde la pestaña **Justificante**.

## Antes de Empezar: Activar el Modelo

Activa el **Modelo 303 - Autoliquidación IVA** en el **[Catálogo de modelos](../glosario-de-impuestos/glosario-de-impuestos.md#catalogo-de-modelos)**, como se explica en [Modelos Fiscales](../modelos-fiscales/modelos-fiscales.md#antes-de-empezar-activar-los-modelos). Al activarlo aparecen en **[Configuración > Organización](https://app.etendo.ai/organization){target="_blank"}** las secciones **Certificado digital** y **Actividades del IAE** (ver [Secciones fiscales](../../sistema/configuracion/como-gestionar-tu-organizacion/como-gestionar-tu-organizacion.md#secciones-fiscales)).

!!! tip "Configura la actividad del IAE de tu organización"
    Al activar el interruptor, y también al crear una declaración, Etendo muestra el aviso *"Recuerda configurar la actividad del IAE de tu organización para poder generar el Modelo 303 correctamente"*, con un enlace directo **Ir a Organización**.

    El Impuesto sobre Actividades Económicas (IAE) identifica la actividad económica de tu empresa, y la AEAT lo espera en la declaración. Antes de presentar el último período del año (el 4T o diciembre), al menos una actividad tiene que estar marcada como **Principal** y con un **Código** asignado.

    Si no conoces tu epígrafe, el enlace **Buscar epígrafe** de esa sección abre el buscador de la Agencia Tributaria.

## Cómo Crear una Declaración

<figure markdown="span">
  ![Ventana Nueva declaración con el Modelo 303, el año 2026, la frecuencia Trimestral y el período T4 elegidos](assets/modelo-303-1.png)
  <figcaption>Al pie, Etendo confirma qué declaración va a crear: Modelo 303 · T4 2026.</figcaption>
</figure>

1. Haz clic en **+ Nueva declaración**.
2. Elige el **Modelo 303**, el **Año**, la **Frecuencia** (**Trimestral** o **Mensual**) y el **Período**.
3. Comprueba la línea del pie y haz clic en **Crear declaración**.

La declaración se crea en **Borrador**, ya calculada con las facturas del período, y se abre su detalle. Su título indica el período, por ejemplo *Modelo 303 - 2026/T4* o *Modelo 303 - 2026/octubre*. Qué pasa si el período ya tiene una declaración se explica en [Crear una declaración](../modelos-fiscales/modelos-fiscales.md#crear-una-declaracion).

En el ejemplo, la distribuidora elige **2026**, **Trimestral** y **T4**. Los trimestres T1 a T3 llevan un punto porque ya tienen su 303 presentado.

## El Detalle de una Declaración

<figure markdown="span">
  ![Detalle del Modelo 303 del T4 2026 en Borrador con los indicadores IVA devengado 875,70 €, IVA deducible 688,80 € y Resultado 186,90 € a pagar, y el bloque Identificación con el Tipo de declaración sin elegir](assets/modelo-303-2.png)
  <figcaption>El detalle de la declaración del ejemplo: las acciones arriba, los cuatro indicadores y las pestañas Casillas, Facturas, Incidencias y Justificante.</figcaption>
</figure>

Dentro de una declaración en **Borrador**, la parte de arriba ofrece estas acciones:

- **Calcular** — recalcula las casillas con las facturas **confirmadas** (estado Completado) del período. No exige que el envío a SII o TicketBAI esté Aceptado: una factura entra en el cálculo aunque su envío fiscal esté en *Pendiente* o incluso en *Error* (ver [SII](../sii/sii.md) y [TicketBAI](../ticketbai/ticketbai.md)). Tampoco exige que la factura esté **Contabilizada**, a diferencia del [Modelo 349](../modelo-349/modelo-349.md#el-detalle-de-una-declaracion), que sí lo requiere.
- **Generar fichero 303** — antes de descargar el fichero para la AEAT, te pide confirmar su nombre (por ejemplo, `303_T4_2026.txt`).
- **Guardar** — guarda los datos que completaste o cambiaste a mano, como el **Tipo de declaración** o una casilla con el icono de lápiz.
- **Registrar/Presentar** — abre una ventana con dos caminos. Ver [Presentar la declaración](#presentar-la-declaracion).

Los cuatro indicadores de debajo resumen la declaración:

- **Incidencias** — cuántos avisos tiene la declaración. Ver [Otras pestañas](#otras-pestanas).
- **IVA devengado** — el IVA de tus ventas del período.
- **IVA deducible** — el IVA de tus compras del período.
- **Resultado** — la diferencia entre los dos: **A ingresar** o **A compensar/devolver**.

En el ejemplo, el IVA de las ventas del trimestre suma 875,70 € y el de las compras 688,80 €, así que la distribuidora tiene 186,90 € **A ingresar**. La declaración no tiene incidencias.

### Pestaña Casillas

Las casillas se organizan en cuatro bloques, **Identificación**, **Liquidación**, **Información adicional** y **Resultado**, con la numeración oficial de la AEAT. Las casillas con el icono de lápiz las puedes cambiar a mano; el resto las calcula Etendo.

En **Identificación** ves el NIF y la razón social de tu organización. Marca las casillas que correspondan a tu situación: si estás inscrito en el Registro de devolución mensual (REDEME) o si fuiste declarado en concurso de acreedores en el período.

Elige también el **Tipo de declaración**, que es obligatorio y llega sin valor (*Seleccionar...*). Tiene que ser coherente con el resultado; si no lo es, Etendo te lo indica en la pestaña **Incidencias**. Ofrece las opciones oficiales de la AEAT:

- *Compensación*
- *Devolución*
- *Ingreso*
- *Ingreso mediante domiciliación bancaria*
- *Resultado cero*
- *Devolución Cuenta Corriente Tributaria*
- *Devolución por transferencia al extranjero*

En el ejemplo, como el resultado sale a pagar, la distribuidora elige **Ingreso** y hace clic en **Guardar**.

<figure markdown="span">
  ![Bloque Liquidación del ejemplo con la sección IVA Devengado y el régimen general al 4 %, 10 % y 21 %](assets/modelo-303-3.png)
  <figcaption>Liquidación: cada tipo de IVA muestra su Base imponible, Tipo % y Cuota con la numeración oficial de casillas.</figcaption>
</figure>

En **Liquidación**, la sección **IVA Devengado** tiene una fila por cada tipo de IVA (general, reducido, superreducido y recargo de equivalencia), con su Base imponible, Tipo % y Cuota. También recoge las adquisiciones intracomunitarias, las operaciones con inversión del sujeto pasivo y las modificaciones de bases y cuotas. La sección **IVA Deducible** funciona igual para el IVA de tus compras en operaciones interiores, importaciones y adquisiciones intracomunitarias. Su resultado (casilla 46) es la casilla 27 menos la 45.

En el ejemplo, el régimen general del IVA devengado reparte las ventas del trimestre por tipo:

- **4 %** (la leche) — base 7.528,04 € y cuota 301,12 € (casillas 01 a 03).
- **10 %** (el queso) — base 4.640,00 € y cuota 464,00 € (casillas 04 a 06).
- **21 %** (el transporte refrigerado y otras ventas) — base 526,57 € y cuota 110,58 € (casillas 07 a 09).

El bloque **Información adicional** recoge operaciones que no entran en el cálculo del resultado, pero que la AEAT pide declarar igualmente:

- Entregas intracomunitarias de bienes y servicios (casilla 59).
- Exportaciones y operaciones asimiladas (60).
- Operaciones no sujetas por reglas de localización (120).
- Operaciones sujetas con inversión del sujeto pasivo (122).
- Operaciones de los regímenes especiales de ventanilla única del IVA, que se usan para declarar ventas a consumidores de otros países de la UE: las no sujetas por las reglas de localización (123) y las sujetas y acogidas a esos regímenes (124).
- Las casillas informativas de quienes están acogidos al criterio de caja (62, 63, 74 y 75).

<figure markdown="span">
  ![Bloque Resultado del ejemplo con las casillas 64, 66, 69 y 71 en 186,90 € y la 65 al 100 %](assets/modelo-303-4.png)
  <figcaption>Resultado: de la suma de resultados a la casilla 71, la cifra final de la declaración.</figcaption>
</figure>

El bloque **Resultado** convierte todo lo anterior en una única cifra:

1. La casilla 64 suma los resultados del régimen general y las regularizaciones.
2. La casilla 65 indica el porcentaje atribuible a la Administración del Estado (100 % salvo que también tributes a las Diputaciones Forales), y la 66 aplica ese porcentaje.
3. Después se suman o restan ajustes, como el IVA a la importación liquidado por la Aduana pendiente de ingreso (77) o lo que compensas de períodos anteriores (78, tomado de lo pendiente en la casilla 110). Así se llega a la casilla 69, **Resultado de la autoliquidación**.
4. La casilla 70 resta lo que ya pagaste en anteriores autoliquidaciones del mismo período, la 109 suma las devoluciones ya acordadas y la 112 resta el **pago a cuenta de carburantes** (la suma de la casilla 36 de los modelos 319 del período).
5. La **casilla 71** es el resultado final: si es positivo lo pagas; si es negativo lo compensas en el siguiente período, o pides la devolución si es la última declaración del año.

En el ejemplo no hay ajustes: las casillas 64, 66, 69 y 71 valen lo mismo, 186,90 €.

Debajo de las casillas están la casilla de verificación **Sin actividad**, que marcas si no tuviste operaciones en el período, y la sección **Rectificativa** (ver [Cómo crear una autoliquidación rectificativa](#como-crear-una-autoliquidacion-rectificativa)).

### Pestaña Facturas

<figure markdown="span">
  ![Pestaña Facturas del ejemplo con las facturas de venta a Distribuciones Serrano y las de compra a Suministros Castilla y Reformas Gran Vía, su base, su cuota y sus casillas](assets/modelo-303-5.png)
  <figcaption>Cada fila indica en qué casillas del modelo impacta la factura.</figcaption>
</figure>

Muestra las facturas del período que Etendo usó para completar las casillas, una fila por cada impuesto de la factura, con su **Fecha Factura**, **Fecha Contable**, **Nº documento**, **Tipo** (*IVA Devengado* para las ventas o *IVA Deducible* para las compras), **Contacto**, **Base**, **Cuota**, **Total** y las **Casillas** donde impacta. Es la forma de comprobar de dónde sale cada importe de la declaración.

En el ejemplo, la factura de venta de noviembre aparece en tres filas, una por cada tipo de IVA: la leche al 4 %, el queso al 10 % y el transporte al 21 %.

!!! tip "¿Necesitas corregir el envío fiscal de una factura?"
    Aunque **Calcular** no depende del estado del envío a SII o TicketBAI, puedes corregirlo o reintentarlo desde la factura, en **Ventas > Factura de Venta** (o Compras), con el botón **Enviar a SIF** (Sistema de Información Fiscal). Ver [Monitor Fiscal](../monitor-fiscal/monitor-fiscal.md).

### Otras Pestañas

- **Incidencias** — los avisos que detectó Etendo al calcular, con su **Severidad** (**Bloqueante** o **Advertencia**), su **Origen** y un **Mensaje**. Si hay alguna bloqueante, verás arriba el aviso *"Resuélvelas antes de generar el fichero"*. Por ejemplo, el **Tipo de declaración** tiene que ser coherente con el resultado: si eliges *Ingreso* y el resultado sale a compensar, la AEAT lo rechaza.
- **Justificante** — el comprobante de la presentación, en PDF. Aquí aparece el que subiste al registrar la presentación con acuse de recibo, o lo subes más adelante si la registraste sin acuse. Etendo no lo genera: lo arrastras a la pestaña o lo seleccionas desde tu equipo.

## Presentar la Declaración

<figure markdown="span">
  ![Ventana Registrar/Presentar del Modelo 303 con las opciones Con acuse de recibo, Sin acuse de recibo y Presentación directa AEAT](assets/modelo-303-6.png)
  <figcaption>Registrar/Presentar ofrece dos caminos: registrar una presentación que hiciste fuera o presentar directamente a la AEAT.</figcaption>
</figure>

Haz clic en **Registrar/Presentar** y elige una opción:

- **Registrar presentación** — si ya presentaste la declaración en el portal de la AEAT u otra plataforma. Etendo solo registra el resultado. Elige la opción y haz clic en **Confirmar**:
    - **Con acuse de recibo** — subes en ese momento el justificante en PDF.
    - **Sin acuse de recibo** — confirmas la presentación sin adjuntar nada. La declaración queda como **Presentado · Sin acuse** y puedes subir el justificante después desde la pestaña **Justificante**.

- **Presentar a la AEAT** — elige **Presentación directa AEAT** y haz clic en **Continuar**: Etendo envía la declaración directamente a la AEAT y guarda el acuse. Ver [Presentación directa a la AEAT](#presentacion-directa-a-la-aeat).

### Presentación Directa a la AEAT

<figure markdown="span">
  ![Ventana Presentación directa AEAT con el resumen de la declaración del T4 2026, los datos del presentador, el campo NRC, la casilla Validar sin presentar y el botón Enviar a la AEAT](assets/modelo-303-7.png)
  <figcaption>Antes de enviar, revisas el resumen y completas los datos del presentador.</figcaption>
</figure>

La ventana muestra un resumen de lo que vas a enviar (**NIF**, **Razón social**, **Ejercicio / Periodo**, **Tipo de declaración** y **Resultado**) y te pide los datos del **Presentador (titular del certificado)**:

- **NIF del presentador** y **Nombre del presentador** *(obligatorios)* — los del titular del certificado digital. Se completan solos; si borras alguno, no puedes enviar.
- **NRC** *(obligatorio cuando la declaración sale a pagar)* — el Número de Referencia Completo que te da tu banco al pagar el importe de la declaración.
- **Validar sin presentar** — con esta casilla marcada, la AEAT comprueba los datos sin registrar una presentación real y te devuelve los errores que encuentre, por ejemplo un NIF con formato incorrecto.

Haz clic en **Enviar a la AEAT**. Sin **Validar sin presentar**, la declaración se presenta de verdad. Para eso necesitas el certificado digital, que ves y reemplazas en la sección **Certificado digital** de [Organización](../../sistema/configuracion/como-gestionar-tu-organizacion/como-gestionar-tu-organizacion.md#certificado-digital). Si además usas SII o TicketBAI, es el mismo certificado que ves en **[Impuestos > Configuración Fiscal](https://app.etendo.ai/fiscal-config){target="_blank"}**.

En el ejemplo, la declaración sale a pagar 186,90 €, así que la distribuidora necesitaría el NRC de ese pago para presentarla directamente. Como la presentó en la Sede electrónica de la AEAT, la registra con **Sin acuse de recibo**.

### Después de Presentar

<figure markdown="span">
  ![Modelo 303 del T4 2026 en estado Presentado · Sin acuse con el Tipo de declaración Ingreso y solo el botón Cancelar](assets/modelo-303-8.png)
  <figcaption>Una vez presentada, la declaración queda en solo lectura y solo muestra Cancelar.</figcaption>
</figure>

Una vez presentada, la declaración queda en solo lectura: desaparecen **Calcular**, **Generar fichero 303**, **Guardar** y **Registrar/Presentar**, y solo queda **Cancelar**, que vuelve al listado. Si necesitas cambiar algo, tienes dos caminos:

- Si registraste la presentación en Etendo por error, usa **Reactivar** en el listado de [Modelos Fiscales](../modelos-fiscales/modelos-fiscales.md#el-listado-de-declaraciones): vuelve a **Borrador**. No se puede reactivar si ya existe otra declaración para ese período, por ejemplo su rectificativa.
- Si ya la presentaste ante la AEAT y tienes que corregir datos, presenta una autoliquidación rectificativa.

En el ejemplo, el 303 del T4 queda como **Presentado · Sin acuse**. Su resultado, 186,90 € a pagar, es el que después recoge el [Modelo 390](../modelo-390/modelo-390.md) del ejercicio.

## Cómo Crear una Autoliquidación Rectificativa

<figure markdown="span">
  ![Sección Rectificativa de un nuevo 303 del T4 2026 con Autoliquidación rectificativa marcada y los campos Nº de justificante, Dar de baja/modificar la domiciliación efectuada y Motivo de la rectificación](assets/modelo-303-9.png)
  <figcaption>La rectificativa llega con la casilla marcada; completas los datos que identifican la declaración que corriges.</figcaption>
</figure>

Una autoliquidación rectificativa corrige un 303 que ya presentaste ante la AEAT, por ejemplo porque faltaba una factura. Para crearla:

1. En el listado de Modelos Fiscales, haz clic en **+ Nueva declaración** y elige el mismo modelo, año y período de la declaración que corriges. El período lleva un punto porque ya tiene una declaración.
2. Haz clic en **Crear declaración**. La nueva declaración se crea con el tipo **Rectificativa**.
3. En la pestaña **Casillas**, abre el bloque **Resultado**. En la sección **Rectificativa**, **Autoliquidación rectificativa** ya aparece marcada.
4. Completa los campos que aparecen:
    - **Nº de justificante** — el número de justificante de la declaración que corriges.
    - **Dar de baja/modificar la domiciliación efectuada** — márcalo si pagaste la declaración anterior por domiciliación bancaria y quieres cambiarla.
    - **Motivo de la rectificación** *(obligatorio)* — *Rectificaciones (excepto incluidas en el motivo siguiente)* o *Discrepancia criterio administrativo*.

5. Haz clic en **Guardar** y presenta la declaración como cualquier otra.

En el listado, la nueva declaración aparece con el tipo **Rectificativa**. La casilla 111 (**Rectificación. Importe**) recoge el importe de la rectificación, y las casillas 70 y 109 ajustan el resultado con lo que ya pagaste o te devolvieron por la declaración anterior.

Por ejemplo, si la distribuidora descubre en febrero una factura de compra de diciembre que no registró, la registra, crea un nuevo 303 del T4 2026 y lo marca como rectificativa con el número de justificante del que ya presentó.

## Artículos Relacionados

- [Modelos Fiscales](../modelos-fiscales/modelos-fiscales.md)
- [Modelo 390](../modelo-390/modelo-390.md)
- [Monitor Fiscal](../monitor-fiscal/monitor-fiscal.md)

---
Esta obra está bajo la licencia :material-creative-commons: :fontawesome-brands-creative-commons-by: :fontawesome-brands-creative-commons-sa: [CC BY-SA 2.5 ES](https://creativecommons.org/licenses/by-sa/2.5/es/){target="_blank"} de [Futit Services S.L](https://etendo.ai){target="_blank"}.
