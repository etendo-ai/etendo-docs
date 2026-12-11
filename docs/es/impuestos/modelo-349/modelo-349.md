---
title: Modelo 349
description: Declara tus operaciones con empresas de otros países de la Unión Europea, valida sus NIF-IVA en VIES y presenta el Modelo 349 normal o sustitutivo.
tags:
    - Impuestos
    - Fiscalidad
    - Modelo 349
    - Etendo
    - Cómo hacer
---

# Modelo 349

El **Modelo 349** es la declaración informativa de operaciones intracomunitarias: recoge las entregas y adquisiciones de bienes, y los servicios prestados y recibidos, con empresas de otros países de la Unión Europea. A diferencia del [Modelo 303](../modelo-303/modelo-303.md), no implica pagar ni pedir una devolución. Sirve para que las administraciones tributarias de la Unión Europea crucen esta información a través de VIES, el servicio de la Unión Europea que comprueba si un número de IVA intracomunitario es válido, y comprueben que lo que declaras coincide con lo que declara la otra empresa. Es un control clave contra el fraude en el IVA intracomunitario y una condición para que tus entregas a otros países de la Unión Europea puedan quedar exentas de IVA.

Se gestiona en **[Impuestos > Modelos Fiscales](https://app.etendo.ai/fiscal-models){target="_blank"}**. Lo que el 349 comparte con los demás modelos (activarlo, crear la declaración, el listado y los estados) está en [Modelos Fiscales](../modelos-fiscales/modelos-fiscales.md).

!!! info "Marco normativo del Modelo 349"
    Esta declaración recapitulativa está regulada por la Orden EHA/769/2010, de 18 de marzo, con última modificación relevante en la Orden HAC/174/2020:

    - **Operaciones que cubre** — entregas intracomunitarias de bienes exentas de IVA, adquisiciones intracomunitarias sujetas al impuesto y las llamadas operaciones triangulares (una adquisición intracomunitaria seguida de una entrega posterior también exenta).
    - **Periodicidad general** — mensual, dentro de los primeros 20 días naturales del mes siguiente.
    - **Periodicidad trimestral** — disponible si el importe de tus operaciones intracomunitarias no supera los 50.000 € (sin IVA) ni en el trimestre en curso ni en los cuatro anteriores; si lo superas a mitad de trimestre, tienes que presentar igualmente una declaración por los meses ya transcurridos.
    - **Presentación anual** — ya no existe: se suprimió en 2020.

## El Ejemplo de Este Artículo

Este artículo sigue un mismo caso de principio a fin: una distribuidora de productos lácteos prepara el 349 del **segundo trimestre de 2026**. Sus operaciones intracomunitarias no llegan a 50.000 € por trimestre, así que lo presenta de forma trimestral. En ese trimestre:

- En abril compró mercancía a su proveedor francés Atelier Rhône SARL.
- En mayo el mismo proveedor le facturó un servicio.
- En mayo vendió queso curado a su cliente alemán Bergmann Haustechnik GmbH, con el impuesto de entregas intracomunitarias.
- En junio compró cuajo y fermentos a un proveedor italiano nuevo, Caseificio Moretti SRL.

Cada sección explica primero cómo funciona la pantalla y después, salvo en las de preparación, qué ves en el ejemplo.

El proceso completo sigue esta secuencia:

1. Activas el Modelo 349 en el Catálogo de modelos (una única vez).
2. Compruebas que las facturas intracomunitarias del período estén confirmadas y **contabilizadas**.
3. Creas una declaración para el año y el período que corresponda.
4. Revisas las pestañas (Operadores, Rectificaciones, Facturas origen, Incidencias) y resuelves lo que haga falta, por ejemplo validar un NIF-IVA pendiente en VIES.
5. Generas el fichero con **Generar fichero 349** y lo presentas en la Sede electrónica de la AEAT.
6. Haces clic en **Registrar presentación**, con o sin acuse de recibo.
7. Si no subiste el justificante al registrar la presentación, lo subes después desde la pestaña **Justificante**.

## Antes de Empezar: Activar el Modelo

Activa el **Modelo 349 — Operaciones intracomunitarias** en el **[Catálogo de modelos](../glosario-de-impuestos/glosario-de-impuestos.md#catalogo-de-modelos)**, como se explica en [Modelos Fiscales](../modelos-fiscales/modelos-fiscales.md#antes-de-empezar-activar-los-modelos).

A diferencia del [Modelo 303](../modelo-303/modelo-303.md#antes-de-empezar-activar-el-modelo), activar el 349 no añade ninguna sección a la ventana **Organización**: ni el certificado digital ni las actividades del IAE dependen de este modelo. Lo que sí activa es la opción **Correctiva del 349** en las facturas rectificativas (ver [Marcar una rectificativa como correctiva del 349](#marcar-una-rectificativa-como-correctiva-del-349)).

!!! warning "Contabiliza las facturas intracomunitarias"
    A diferencia del Modelo 303, el Modelo 349 no incluye una factura confirmada mientras siga **Sin contabilizar**. Antes de crear la declaración, revisa que tus facturas intracomunitarias del período estén **Contabilizadas**. Si falta alguna, ábrela en **Ventas > Factura de Venta** (o Compras), haz clic en el menú **⋮** y elige **Contabilizar**. Si ya creaste la declaración, haz clic en **Calcular** después de contabilizarla.

    En el ejemplo, la venta a Bergmann Haustechnik GmbH estaba confirmada pero sin contabilizar: la declaración mostraba solo al proveedor francés hasta que la distribuidora contabilizó la factura y volvió a calcular.

## Cómo Crear una Declaración

<figure markdown="span">
  ![Ventana Nueva declaración con el Modelo 349, el año 2026, la frecuencia Trimestral y el período T2 elegidos](assets/modelo-349-1.png)
  <figcaption>Al pie, Etendo confirma qué declaración va a crear: Modelo 349 · T2 2026.</figcaption>
</figure>

1. Haz clic en **+ Nueva declaración**.
2. Elige el **Modelo 349**, el **Año**, la **Frecuencia** (**Trimestral** o **Mensual**, según el volumen de tus operaciones intracomunitarias) y el **Período**.
3. Comprueba la línea del pie y haz clic en **Crear declaración**.

La declaración se crea en **Borrador**, ya calculada con las facturas del período, con un título como *Modelo 349 - 2026/T2* o *Modelo 349 - 2026/octubre*. Los pasos comunes a todos los modelos están en [Crear una declaración](../modelos-fiscales/modelos-fiscales.md#crear-una-declaracion).

En el ejemplo, la distribuidora elige **2026**, **Trimestral** y **T2**. El T1 lleva un punto porque ya tiene su 349 presentado.

## El Detalle de una Declaración

<figure markdown="span">
  ![Detalle del Modelo 349 del T2 2026 en Borrador con 3 operadores, un total de 8.086,31 €, los totales por clave y la pestaña Operadores con tres NIF-IVA válidos y uno inválido](assets/modelo-349-2.png)
  <figcaption>El detalle de la declaración del ejemplo: las acciones arriba, los cuatro indicadores y la pestaña Operadores.</figcaption>
</figure>

La parte de arriba de una declaración en **Borrador** ofrece estas acciones:

- Selector **Tipo** — **Normal** para la primera declaración del período o **Sustitutiva** para reemplazar una ya presentada. Ver [Presentar una declaración sustitutiva](#presentar-una-declaracion-sustitutiva).
- **Calcular** — recalcula los totales por clave con las facturas intracomunitarias del período que estén **Completadas y Contabilizadas**. Una vez contabilizada, una factura entra en el cálculo sea cual sea el estado de su envío al Suministro Inmediato de Información (SII) o a TicketBAI (*Pendiente*, *Error* o *Aceptado*).
- **Generar fichero 349** — descarga el fichero para la AEAT. Ver [Generar el fichero](#generar-el-fichero).
- **Guardar** — guarda los cambios que hiciste a mano, como el tipo de declaración.
- **Registrar presentación** — registra en Etendo una presentación que hiciste en el portal de la AEAT u otra plataforma. Ver [Registrar la presentación](#registrar-la-presentacion).

Los cuatro indicadores resumen la declaración:

- **Operadores** — cuántos contactos tienen operaciones intracomunitarias en el período.
- **Total operaciones** — la base total declarada, sumando todas las claves.
- **Rectificaciones** — cuántas operaciones corrigen datos ya declarados en períodos anteriores.
- **Pendientes VIES** — cuántos operadores tienen el NIF-IVA sin validar en el sistema VIES de la Unión Europea.

Si algún operador tiene el NIF-IVA pendiente de validar, aparece sobre los indicadores el aviso *"NIF-IVA con validación VIES pendiente"*. Es informativo y no bloquea la declaración. Haz clic en **Validar VIES** para consultar en ese momento el servicio VIES.

En el ejemplo, la declaración tiene **3** operadores, el proveedor francés, el proveedor italiano y el cliente alemán, y un **Total operaciones** de 8.086,31 €. No hay rectificaciones ni NIF-IVA pendientes de validar. En la columna **VIES**, el proveedor francés y el cliente alemán figuran como *Válido*, y el proveedor italiano, como *Inválido*: la distribuidora puede generar el fichero igualmente, pero antes conviene que confirme con Caseificio Moretti su NIF-IVA, como se explica en la [pestaña Operadores](#pestana-operadores).

### Pestaña Operadores

Lista cada contacto con operaciones intracomunitarias en el período, con su **NIF-IVA**, el nombre del **Operador**, la **Clave** de la operación, la **Base imponible**, el estado de validación **VIES** y el **Origen**, que resume cuántas facturas componen ese total, por ejemplo *"1 factura compra"*. Un mismo operador aparece en una fila por cada clave. Las líneas que rectifican un período anterior llevan junto al operador una etiqueta como *Rectificativa 04 2026*.

La columna **VIES** indica qué respondió el servicio VIES sobre el NIF-IVA del operador: *Válido* si lo reconoce como operador intracomunitario, *Inválido* si no lo reconoce o *Pendiente* si todavía no se consultó.

!!! warning "NIF-IVA Inválido"
    Un NIF-IVA *Inválido* no impide generar el fichero, pero conviene que lo compruebes con tu cliente o proveedor: si no está dado de alta como operador intracomunitario, la operación podría no quedar exenta.

Con el filtro **Todas las claves** acotas la lista a una clave, y con el buscador **Buscar operador o NIF-IVA** encuentras un operador concreto. A la izquierda, **Totales por clave** suma la base de cada clave del período, y **Bases rectificadas por clave** muestra el mismo desglose para las operaciones que rectifican períodos anteriores.

Las cuatro claves de operación son:

- **E — Entregas** — venta de bienes a un cliente de otro país de la Unión Europea.
- **S — Servicios prestados** — servicios facturados a un cliente de otro país de la Unión Europea.
- **A — Adquisiciones** — compra de bienes a un proveedor de otro país de la Unión Europea.
- **I — Servicios recibidos** — servicios facturados por un proveedor de otro país de la Unión Europea.

En el ejemplo, la lista tiene cuatro filas:

- Atelier Rhône SARL con la clave **A — Adquisiciones** y una base de 900,15 €.
- Atelier Rhône SARL con la clave **I — Servicios recibidos** y una base de 150,16 €.
- Caseificio Moretti SRL con la clave **A — Adquisiciones** y una base de 1.240,00 €. Es la única fila con el NIF-IVA *Inválido*: la distribuidora acaba de dar de alta a este proveedor y tiene que confirmar con él su NIF-IVA antes de presentar.
- Bergmann Haustechnik GmbH con la clave **E — Entregas** y una base de 5.796,00 €.

### Pestaña Rectificaciones

Muestra las facturas rectificativas marcadas como **Correctiva del 349** (ver [Marcar una rectificativa como correctiva del 349](#marcar-una-rectificativa-como-correctiva-del-349)), que corrigen operaciones ya declaradas en un período anterior. Cada fila indica la **Fecha**, la **Factura rectificativa**, el **Tipo** (*Compra* o *Venta*), el **Operador** con su NIF-IVA, la **Factura original**, el **Periodo declarado** que se corrige y las bases corregidas, separadas en **Base · Productos** y **Base · Servicios**.

En el ejemplo la pestaña está vacía, porque en el trimestre no hubo rectificativas de operaciones ya declaradas.

### Pestaña Facturas Origen

<figure markdown="span">
  ![Pestaña Facturas origen del ejemplo con las dos facturas de compra de Atelier Rhône, la de Caseificio Moretti y la factura de venta a Bergmann Haustechnik, su clave y su base](assets/modelo-349-3.png)
  <figcaption>Facturas origen: las facturas del período que alimentan cada clave de la declaración.</figcaption>
</figure>

Muestra las facturas que Etendo usó para completar la declaración, con su **Fecha Factura**, **Fecha Contable**, **Nº documento**, **Clave**, **Contacto** y **Base**. Una declaración ya presentada no conserva este detalle: la pestaña te lo indica.

En el ejemplo aparecen las cuatro facturas del trimestre: la compra de abril, el servicio de mayo, la venta de mayo y la compra de junio.

### Otras Pestañas

- **Incidencias** — los avisos que detectó Etendo al calcular; si no hay ninguno, muestra *"Sin incidencias"*.
- **Justificante** — el comprobante de la presentación, en PDF. Aquí aparece el que subiste al registrar la presentación con acuse de recibo, o lo subes más adelante si la registraste sin acuse. Etendo no lo genera: lo subes tú.

## Generar el Fichero

<figure markdown="span">
  ![Ventana Generar fichero de declaración del 349 2026 T2 con el nombre del fichero, la persona y el teléfono de contacto, el NIF del representante legal y las casillas Navarra y Guipuzcoa](assets/modelo-349-4.png)
  <figcaption>Antes de descargar el fichero, Etendo te pide los datos de contacto que la AEAT exige en el 349.</figcaption>
</figure>

Haz clic en **Generar fichero 349** y completa la ventana:

- **Nombre del fichero** — la ventana muestra como referencia un nombre con el período, por ejemplo `349_T2_2026`.
- **Persona de contacto** y **Teléfono de contacto** — la persona con la que la AEAT puede hablar sobre la declaración.
- **NIF del representante legal** — si tu organización es una sociedad.
- **Navarra** y **Guipuzcoa** — déjalas sin marcar: Etendo solo prepara el 349 de la AEAT y no admite los modelos forales.

Haz clic en **Generar**. Si falta algún dato obligatorio, Etendo no genera el fichero y te lo indica. Después presentas el fichero en la Sede electrónica de la AEAT.

En el ejemplo, la distribuidora usa el nombre de referencia, `349_T2_2026`, completa la persona y el teléfono de contacto y el NIF de su representante legal, y deja sin marcar **Navarra** y **Guipuzcoa**.

## Registrar la Presentación

<figure markdown="span">
  ![Ventana Registrar presentación del Modelo 349 T2 2026 con las opciones Con acuse de recibo y Sin acuse de recibo](assets/modelo-349-5.png)
  <figcaption>El 349 se presenta fuera de Etendo: aquí solo registras que lo hiciste.</figcaption>
</figure>

El 349 no tiene presentación directa a la AEAT desde Etendo. Cuando ya lo presentaste, haz clic en **Registrar presentación**, elige una opción y haz clic en **Confirmar**:

- **Con acuse de recibo** — subes en ese momento el justificante en PDF.
- **Sin acuse de recibo** — confirmas la presentación sin adjuntar nada. La declaración queda como **Presentado · Sin acuse** y puedes subir el justificante después desde la pestaña **Justificante**.

<figure markdown="span">
  ![Modelo 349 del T2 2026 en estado Presentado · Sin acuse con sus 3 operadores y solo el botón Cancelar](assets/modelo-349-6.png)
  <figcaption>Una vez presentada, la declaración queda en solo lectura.</figcaption>
</figure>

Una vez presentada, la declaración queda en solo lectura y solo muestra **Cancelar**, que vuelve al listado. Si tienes que corregirla, usa **Reactivar** en el listado de [Modelos Fiscales](../modelos-fiscales/modelos-fiscales.md#el-listado-de-declaraciones) o presenta una [declaración sustitutiva](#presentar-una-declaracion-sustitutiva).

En el ejemplo, la distribuidora presenta el fichero en la Sede electrónica y registra la presentación con **Sin acuse de recibo**. En el listado, el 349 del T2 aparece como **Presentado · Sin acuse** con un resultado de 8.086,31 €.

## Presentar una Declaración Sustitutiva

<figure markdown="span">
  ![Modelo 349 del T2 2026 con el tipo Sustitutiva, el aviso Declaración sustitutiva y el campo Identificador declaración anterior vacío](assets/modelo-349-7.png)
  <figcaption>Mientras falte el Identificador declaración anterior, Registrar presentación no se puede usar.</figcaption>
</figure>

Una declaración sustitutiva reemplaza por completo un 349 que ya presentaste para el mismo período. Por ejemplo, si a la distribuidora le faltó declarar un operador del T2:

1. Crea una declaración nueva para el mismo año y período. Como ese período ya tiene una declaración presentada, Etendo la crea con el **Tipo** **Sustitutiva** y muestra el aviso *"Declaración sustitutiva"*.
2. Escribe el **Identificador declaración anterior** *(obligatorio)*: el número de 13 dígitos del justificante de la declaración que sustituyes. Mientras falte, **Registrar presentación** no se puede usar.
3. Haz clic en **Calcular**, revisa la declaración y haz clic en **Guardar**.
4. Genera el fichero, preséntalo en la AEAT y regístralo con **Registrar presentación**.

En el listado, la nueva declaración aparece con el tipo **Sustitutiva**.

## Marcar una Rectificativa como Correctiva del 349

<figure markdown="span">
  ![Línea de rectificación de una factura rectificativa en Borrador, con Correctiva del 349 marcada y los campos Año, Periodo y Base 349](assets/modelo-349-8.png)
  <figcaption>Al marcar <strong>Correctiva del 349</strong> aparecen <strong>Año</strong> y <strong>Periodo</strong>, que se completan solos al elegir la factura original, y las bases 349 de productos y servicios, que no se cambian aquí.</figcaption>
</figure>

Cuando una factura rectificativa corrige operaciones intracomunitarias que ya declaraste en un Modelo 349 anterior, indícalo en la propia rectificativa para que vaya a la pestaña **Rectificaciones** de la declaración:

1. Abre la factura rectificativa (de venta o de compra) mientras está en **Borrador** y ve a la pestaña **Rectificaciones**. Una vez confirmada, la casilla ya no se puede cambiar.
2. Haz clic en **+ Añadir rectificación** (o despliega una línea ya añadida) y elige la **Factura original**.
3. Marca **Correctiva del 349**. **Año** y **Periodo** se completan solos al elegir la factura original; revísalos y cámbialos si el período que declaraste era otro. Los campos **Base 349 · Productos** y **Base 349 · Servicios** son solo de lectura.
4. Haz clic en **Guardar**. En la lista, la columna **Modelo 349** indica si cada línea es correctiva.

La columna **Modelo 349** y la casilla **Correctiva del 349** solo se muestran mientras el Modelo 349 está activo en el Catálogo de modelos.

Por ejemplo, si en julio la distribuidora emite a Bergmann Haustechnik GmbH una factura rectificativa por la devolución de parte del queso de mayo, marca esa rectificativa como **Correctiva del 349** y comprueba que **Año** y **Periodo** sean los del 349 en que declaró esa venta. La corrección aparece en la pestaña **Rectificaciones** del 349 del T3.

## Artículos Relacionados

- [Modelos Fiscales](../modelos-fiscales/modelos-fiscales.md)
- [Modelo 303](../modelo-303/modelo-303.md)
- [Glosario de Impuestos](../glosario-de-impuestos/glosario-de-impuestos.md)

---
Esta obra está bajo la licencia :material-creative-commons: :fontawesome-brands-creative-commons-by: :fontawesome-brands-creative-commons-sa: [CC BY-SA 2.5 ES](https://creativecommons.org/licenses/by-sa/2.5/es/){target="_blank"} de [Futit Services S.L](https://etendo.ai){target="_blank"}.
