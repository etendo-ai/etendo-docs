---
title: Modelo 390
status: beta
description: Prepara el resumen anual del IVA con tus facturas contabilizadas del ejercicio, comprueba que cuadra con tus Modelos 303 y preséntalo a la AEAT.
tags:
    - Impuestos
    - Fiscalidad
    - IVA
    - Modelo 390
    - Etendo
    - Cómo hacer
features: [fiscal-model-390]
---

# Modelo 390

--8<-- "overrides/snippets/funcionalidad-beta.md"

El **Modelo 390** es la declaración-resumen anual del IVA: recoge en una sola declaración todo lo que declaraste en los [Modelos 303](../modelo-303/modelo-303.md) del ejercicio. No supone un pago nuevo. Sirve para que la Agencia Tributaria compruebe que tus autoliquidaciones del año cuadran entre sí y con tu volumen de operaciones.

Se gestiona en **[Impuestos > Modelos Fiscales](https://app.etendo.ai/fiscal-models){target="_blank"}**. Etendo calcula sus casillas con tus facturas contabilizadas del ejercicio, trae los resultados de tus 303 y te avisa si algo no cuadra antes de que lo presentes. Lo que el 390 comparte con los demás modelos (activarlo, crear la declaración, el listado y los estados) está en [Modelos Fiscales](../modelos-fiscales/modelos-fiscales.md).

!!! info "Marco normativo del Modelo 390"
    - **Regulación** — el modelo está aprobado por la Orden EHA/3786/2008, de 29 de diciembre, la misma que regula el Modelo 303, y sus diseños se actualizan cada año.
    - **Plazo** — del 1 al 30 de enero del año siguiente, el mismo que la última autoliquidación del ejercicio. Si el último día es inhábil, el plazo se traslada al siguiente día hábil.
    - **Quién no tiene que presentarlo** — las empresas y profesionales que envían sus facturas por SII y algunos casos concretos, como quienes solo alquilan locales o tributan por módulos y declaran el IVA cada trimestre. Quienes no lo presentan completan en su lugar un apartado del último 303 del año.

    Consulta con tu asesor si tu organización está obligada.

## El Ejemplo de Este Artículo

Este artículo sigue un mismo caso de principio a fin: una distribuidora de productos lácteos prepara el 390 del **ejercicio 2026**. Durante el año presentó sus cuatro [Modelos 303](../modelo-303/modelo-303.md) trimestrales:

| Trimestre | Resultado del 303 |
| --- | --- |
| T1 | 508,04 € a compensar |
| T2 | 68,01 € a pagar |
| T3 | 94,41 € a compensar |
| T4 | 186,90 € a pagar |

Sumados, los cuatro dan un resultado de −347,54 €. Cada sección explica primero cómo funciona la pantalla y después, salvo en las de preparación, qué ves en el ejemplo.

El proceso completo sigue esta secuencia:

1. Activas el Modelo 390 en el Catálogo de modelos (una única vez) y completas en **Organización** la actividad del IAE principal y el representante legal.
2. Creas la declaración del ejercicio.
3. Al abrirla, Etendo la calcula con las facturas contabilizadas del año y los resultados de tus 303. Si cambias algo después, haces clic en **Calcular** para rehacer el cálculo.
4. Revisas los 11 bloques de casillas, la pestaña **Facturas** y la pestaña **Incidencias**, y resuelves las incidencias bloqueantes.
5. Generas el fichero con **Generar fichero 390**, que Etendo valida con la AEAT, o eliges la presentación directa a la AEAT con **Registrar/Presentar**.
6. Si no subiste el justificante al presentar, lo subes después desde la pestaña **Justificante**.

## Antes de Empezar: Activar el Modelo

Activa el **Modelo 390 - Resumen anual de IVA** en el **[Catálogo de modelos](../glosario-de-impuestos/glosario-de-impuestos.md#catalogo-de-modelos)**, como se explica en [Modelos Fiscales](../modelos-fiscales/modelos-fiscales.md#antes-de-empezar-activar-los-modelos). Si tu organización tiene el SII activo, Etendo te avisa de que las entidades acogidas al SII no están obligadas a presentarlo, pero te deja activarlo igualmente.

Al activarlo aparecen en **[Configuración > Organización](https://app.etendo.ai/organization){target="_blank"}** las secciones que el 390 necesita (ver [Secciones fiscales](../../sistema/configuracion/como-gestionar-tu-organizacion/como-gestionar-tu-organizacion.md#secciones-fiscales)). Complétalas antes de calcular, porque sin ellas la AEAT rechaza la declaración:

- **Actividades del IAE** — al menos una actividad marcada como **Principal**. El 390 recoge las actividades de esta sección con su código y su orden.
- **Representante legal / Modelo 390** — si tu organización es una sociedad, al menos un representante legal con su NIF.
- **Certificado digital** — solo si vas a usar la presentación directa a la AEAT.

## Cómo Crear la Declaración

<figure markdown="span">
  ![Ventana Nueva declaración con el Modelo 390 y el año 2026, con la nota de que el 390 no tiene frecuencia ni período](assets/modelo-390-1.png)
  <figcaption>El 390 solo pide el año: se declara el ejercicio completo.</figcaption>
</figure>

Haz clic en **+ Nueva declaración**, elige el **Modelo 390** y el **Año**. El 390 no tiene frecuencia ni período: la ventana te indica que se declara el ejercicio completo y, al pie, *"Se creará como Modelo 390 · Anual 2026"*. Haz clic en **Crear declaración**.

Al abrirse, la declaración se calcula sola: mientras tanto ves el aviso *"Calculando el Modelo 390 de 2026…"*, que te recuerda que se usan las facturas contabilizadas del ejercicio.

Solo puede haber un 390 ordinario por ejercicio. Si ya existe, Etendo te lo indica con el aviso *"Ya existe el Modelo 390 de 2026"* y el enlace **Abrir declaración**. Si te faltan 303 del año, puedes crear el 390 igualmente: Etendo te avisa al calcular.

En el ejemplo, la distribuidora elige el **Modelo 390** y el año **2026**, y hace clic en **Crear declaración**.

## El Detalle de la Declaración

<figure markdown="span">
  ![Detalle del Modelo 390 de 2026 en Borrador con los indicadores IVA devengado 1.462,82 €, IVA deducible 1.810,36 € y Resultado −347,54 €, el aviso verde de que el resultado coincide con los 303 y el índice de 11 bloques](assets/modelo-390-2.png)
  <figcaption>El detalle del 390 del ejemplo: las acciones arriba, los cuatro indicadores, el aviso de cuadre con los 303 y el índice de bloques de casillas.</figcaption>
</figure>

La parte de arriba de la declaración en **Borrador** ofrece estas acciones:

- **Tipo** — **Normal** o **Sustitutiva**. Ver [Presentar una declaración sustitutiva](#presentar-una-declaracion-sustitutiva).
- **Calcular** — vuelve a calcular las casillas con las facturas de compra y de venta **contabilizadas** del ejercicio y a traer los resultados de tus 303, sin tocar las casillas que cambiaste a mano. Las facturas sin contabilizar y las de otros ejercicios no entran.
- **Generar fichero 390** — te propone un nombre para el fichero (por ejemplo, `390_0A_2026.txt`, donde `0A` es el período anual), que puedes cambiar, y lo genera en el formato oficial. Etendo lo valida con la AEAT antes de descargarlo: el informe de la validación queda en la pestaña **Justificante** y, si la AEAT encuentra errores, los verás en la pestaña **Incidencias**.
- **Guardar** — guarda los datos que cambiaste a mano. Si intentas salir sin guardar, Etendo te pregunta si quieres **Guardar y salir** o **Descartar y salir**.
- **Registrar/Presentar** — la misma ventana que en el 303: registrar una presentación que hiciste fuera, con o sin acuse de recibo, o la **Presentación directa AEAT**. Ver [Presentar la declaración](../modelo-303/modelo-303.md#presentar-la-declaracion).

Mientras haya incidencias bloqueantes, Etendo no te deja generar el fichero ni presentar: te pide que las resuelvas primero.

Los cuatro indicadores resumen el ejercicio:

- **Incidencias** — cuántos avisos tiene la declaración. Si alguno es bloqueante, indica *Requiere revisión*.
- **IVA devengado [47]** — el IVA de tus ventas del año (casilla 47).
- **IVA deducible [64]** — el IVA de tus compras del año (casilla 64).
- **Resultado [86]** — el resultado de la liquidación anual (casilla 86). Si tributas a varias Administraciones, muestra la casilla 94.

Debajo de los indicadores, un aviso te dice si el resultado cuadra con tus 303. En los dos casos, **Ver detalle por trimestre** te lleva al bloque [Resultado de las liquidaciones](#cuadre-con-los-modelos-303):

- Si coincide, el aviso es verde: *"El resultado coincide con la suma de tus Modelos 303"*. Te recuerda que el 390 es informativo, porque el ingreso o la devolución ya se gestionaron en el último 303 (casillas 97 y 98).
- Si no coincide, el aviso indica *"El resultado no coincide con la suma de tus Modelos 303"*, con la diferencia y los 303 que faltan.

En el ejemplo, el IVA devengado del año es 1.462,82 € y el deducible 1.810,36 €, así que la casilla 86 da −347,54 €: **Resultado negativo**. Coincide con la suma de los cuatro 303, y la declaración no tiene incidencias.

### Pestaña Casillas

Las casillas se organizan en 11 bloques, con la numeración oficial de la AEAT:

- Recórrelos con el índice de la izquierda o con **Anterior** y **Siguiente**.
- Si buscas una casilla concreta, escribe su número o su nombre en **Buscar casilla**.
- Las casillas con el icono de lápiz las puedes cambiar a mano; el resto las calcula Etendo a partir de otras casillas o de tus facturas.
- Dentro de cada bloque, los tipos sin importe se agrupan en una fila *Sin operaciones* con el enlace **Mostrar**.

En el ejemplo, la casilla 47 (IVA devengado) suma 1.462,82 € y la 64 (IVA deducible) 1.810,36 €.

Cuando cambias una casilla a mano:

- La casilla se marca en ámbar y aparece a su lado el icono **Restaurar**.
- **Calcular** ya no la sobrescribe.
- Si quieres volver al valor calculado, haz clic en **Restaurar**.

!!! tip "De la casilla a sus facturas"
    Pasa el ratón por una casilla y haz clic en el icono que aparece para ir a la pestaña **Facturas** filtrada por esa casilla. Verás una columna con el importe que cada factura aporta a la casilla y, al pie, si el total cuadra con ella.

| Bloque | Qué contiene | De dónde sale |
| --- | --- | --- |
| **1. Identificación** | NIF y razón social, y si estás inscrito en el registro de devolución mensual o declarado en concurso de acreedores | Organización (con **Editar en Organización**) y lo que marques |
| **2. Devengo** | Ejercicio y tipo de declaración | La declaración y el selector **Tipo** |
| **3. Datos estadísticos** | Las actividades del IAE y si tienes que presentar el Modelo 347 (la declaración anual de operaciones con terceras personas) | Organización y lo que marques |
| **4. Representante** | Los representantes legales | Organización |
| **5. IVA devengado** | El IVA de tus ventas por tipo, las adquisiciones intracomunitarias, la inversión del sujeto pasivo y las modificaciones de bases y cuotas, hasta la casilla 47 | Facturas contabilizadas |
| **6. IVA deducible** | El IVA de tus compras por tipo de operación (interiores, bienes de inversión, importaciones y adquisiciones intracomunitarias) y sus rectificaciones, hasta la casilla 64 | Facturas contabilizadas |
| **7. Resultado liquidación anual** | De la casilla 65 (47 − 64) al resultado de la liquidación, casilla 86, con la compensación de cuotas del ejercicio anterior (85) y el pago a cuenta de carburantes (112) | Lo calcula Etendo; la 85 viene de los 303 |
| **8. Tributación por territorio** | Solo aparece si marcas **Tributo a varias Administraciones**, porque tributas a la vez a la Administración del Estado y a las Diputaciones Forales o a Navarra: el porcentaje de cada territorio, que tiene que sumar 100, y las casillas 92 a 94 | Viene del último 303 |
| **9. Resultado de las liquidaciones** | Los resultados de cada 303 del año, a pagar o a devolver, y las casillas 95 a 98 y 662 | Vienen de los 303 |
| **10. Volumen de operaciones** | Las operaciones del año por tipo (régimen general, entregas intracomunitarias, exportaciones, ventas a consumidores de otros países de la UE por la ventanilla única del IVA…) y el total, casilla 108 | Facturas contabilizadas |
| **11. Operaciones específicas** | Adquisiciones e importaciones exentas, IVA no deducible y otras operaciones que la AEAT pide desglosar | Facturas contabilizadas y lo que completes |

### Cuadre con los Modelos 303

<figure markdown="span">
  ![Bloque 9 del ejemplo con la casilla 95 en 254,91 €, la 662 en 602,45 € y la tabla Autoliquidaciones (Modelo 303) de 2026 con los cuatro trimestres presentados](assets/modelo-390-3.png)
  <figcaption>El bloque 9 lista los 303 del ejercicio con su estado y su resultado.</figcaption>
</figure>

El 390 tiene que cuadrar con los 303 que presentaste durante el año. Para que te resulte fácil, Etendo precarga el bloque **Resultado de las liquidaciones**, la casilla 85 y los porcentajes de **Tributación por territorio** con tus 303, al abrir la declaración y cada vez que calculas.

Debajo de las casillas del bloque 9 verás la tabla **Autoliquidaciones (Modelo 303)** del ejercicio, con el **Periodo**, el **Estado**, el **Resultado [71]**, el **Tipo de resultado** y un enlace **Abrir** a cada uno. Ten en cuenta que:

- De cada período se toma el resultado del último 303 presentado. Los períodos a pagar van a su mes o trimestre y suman en la casilla 95; los períodos a compensar suman en la casilla 662.
- Si el 303 de un período tiene una rectificativa, la tabla indica a cuál sustituye.
- Si un 303 todavía está en **Borrador**, se usa el valor calculado en ese momento, y la tabla lo indica con *calculado ahora*.
- Si falta algún 303 del año, Etendo te dice cuáles. El 390 se calcula igualmente, pero el resultado podría no cuadrar.
- Si falta el 303 del último período, no se precargan las casillas 97 y 98 ni los porcentajes de territorio.

Las casillas precargadas las puedes cambiar a mano. Lo que cambies se conserva al volver a calcular.

En el ejemplo, la tabla muestra los cuatro 303 de 2026 como **Presentado**. Los trimestres a pagar, el T2 (68,01 €) y el T4 (186,90 €), suman 254,91 € en la casilla 95. Los trimestres a compensar, el T1 (508,04 €) y el T3 (94,41 €), suman 602,45 € en la casilla 662.

Etendo hace dos comprobaciones distintas:

- **Coherencia del bloque 9 con la casilla 86** — es bloqueante. Si no coinciden, la AEAT rechaza la declaración, así que no puedes generar el fichero ni presentar hasta que cuadren.
- **Diferencia con los 303 presentados** — es una advertencia. Es el aviso de la parte de arriba del detalle y no te impide generar el fichero.

### Pestaña Facturas

<figure markdown="span">
  ![Pestaña Facturas del Modelo 390 del ejemplo con 34 filas, el buscador, los filtros IVA devengado y deducible y Todos los impuestos, y el botón Exportar CSV](assets/modelo-390-4.png)
  <figcaption>Las facturas del ejercicio que alimentan el 390, con el impuesto y las casillas en las que impacta cada una.</figcaption>
</figure>

Muestra las facturas contabilizadas del ejercicio que entran en el 390, una fila por cada impuesto de la factura, con su **Fecha Factura**, **Fecha Contable**, **Nº documento**, **Tipo** (*IVA Devengado* o *IVA Deducible*), **Contacto**, **Impuesto**, **Base**, **Cuota**, **Total** y las **Casillas** donde impacta.

Para comprobar de dónde sale una casilla, filtra la lista:

- Con el buscador encuentras una factura, un contacto o un importe.
- Con el primer filtro eliges **IVA devengado y deducible**, solo **IVA Devengado** o solo **IVA Deducible**.
- Con **Todos los impuestos** acotas la lista a un impuesto concreto.

Con **Exportar CSV** descargas la lista para revisarla con tu asesor.

Una declaración ya presentada no conserva el detalle por factura: la pestaña te lo indica.

En el ejemplo, la pestaña tiene 34 filas: las facturas de venta y de compra de todo 2026, entre ellas las del cuarto trimestre que ya viste en el [303 del T4](../modelo-303/modelo-303.md#pestana-facturas).

### Pestaña Incidencias

Reúne lo que tienes que revisar antes de presentar, con su **Severidad**, su **Origen** (la **Declaración**, la **Organización**, las **Facturas**, una casilla concreta o un código de error de la AEAT), un **Mensaje** y una **Acción** que te lleva a resolverlo (por ejemplo, **Editar en Organización**, **Ver detalle por trimestre**, **Ver facturas de venta** o **Ir a la casilla 95**).

- **Bloqueante** — la AEAT rechazaría la declaración. Mientras haya una, verás el aviso *"Resuélvelas antes de generar el fichero"* y no podrás generarlo. Por ejemplo: falta la actividad del IAE principal, una sociedad no tiene ningún representante legal con NIF, o el bloque 9 no coincide con la casilla 86.
- **Advertencia** — no impide presentar, pero conviene revisarla. Por ejemplo: hay facturas del ejercicio sin contabilizar que no entran en el 390, o faltan 303 del ejercicio.

Las incidencias se actualizan unos segundos después de guardar, y se conservan después de presentar.

### Pestaña Justificante

Reúne los PDF de la declaración, con su tamaño, sus fechas y el usuario que los subió: el informe de validación del fichero, el justificante de una prueba con **Validar sin presentar** y el acuse de recibo. Aquí aparece el que subiste al registrar la presentación con acuse de recibo, o lo subes más adelante si la registraste sin acuse, arrastrándolo o seleccionando el archivo.

## Generar el Fichero

<figure markdown="span">
  ![Ventana Generar fichero 390 con el nombre del fichero 390_0A_2026.txt, el tipo Normal y el resultado de la declaración](assets/modelo-390-5.png)
  <figcaption>Etendo te propone el nombre del fichero; el período anual se indica con 0A.</figcaption>
</figure>

Si vas a presentar el 390 tú mismo en la Sede electrónica de la AEAT:

1. Haz clic en **Generar fichero 390**.
2. Revisa el **Nombre del fichero** que te propone Etendo (por ejemplo, `390_0A_2026.txt`, donde `0A` es el período anual) y cámbialo si quieres.
3. Haz clic en **Generar**. Mientras ves el aviso *"Validando fichero con la AEAT..."*, Etendo envía el fichero al servicio de validación de la AEAT.
4. Al terminar, el fichero se descarga y el informe de la validación queda en la pestaña **Justificante**. Si la AEAT encuentra errores, los verás en la pestaña **Incidencias**.

<figure markdown="span">
  ![Pestaña Justificante del 390 de 2026 con el informe VALIDACION-390-2026-0A.pdf](assets/modelo-390-6.png)
  <figcaption>El informe de validación queda guardado junto a la declaración.</figcaption>
</figure>

En el ejemplo, la distribuidora genera `390_0A_2026.txt` y la pestaña **Justificante** guarda el informe `VALIDACION-390-2026-0A.pdf`.

## Presentar la Declaración

<figure markdown="span">
  ![Modelo 390 de 2026 en estado Presentado · Sin acuse con la tarjeta Presentación en la AEAT, los indicadores y el botón Crear declaración sustitutiva](assets/modelo-390-7.png)
  <figcaption>Una vez presentado, el 390 queda en solo lectura y muestra los datos de la presentación.</figcaption>
</figure>

Haz clic en **Registrar/Presentar**. Es la misma ventana que en el 303: registrar una presentación que hiciste fuera, con o sin acuse de recibo, o la **Presentación directa AEAT**. Ver [Presentar la declaración](../modelo-303/modelo-303.md#presentar-la-declaracion).

Una vez presentada, la declaración queda de solo lectura. Arriba muestra **Cancelar**, el estado, el **Tipo** y **Crear declaración sustitutiva**. Debajo aparece la tarjeta **Presentación en la AEAT** con:

- **Fecha y hora** de la presentación.
- **Número de justificante**.
- **CSV**, el código seguro de verificación.
- **Usuario** que la presentó o la registró.

Si registraste la presentación a mano, la tarjeta indica *Registrada manualmente*, y los datos que da la AEAT quedan vacíos.

En el ejemplo, la distribuidora presenta el fichero en la Sede electrónica y registra la presentación con **Sin acuse de recibo**. El 390 de 2026 queda como **Presentado · Sin acuse**.

## Presentar una Declaración Sustitutiva

Una declaración sustitutiva reemplaza por completo un 390 que ya presentaste para el mismo ejercicio:

1. Abre el 390 presentado y haz clic en **Crear declaración sustitutiva**. Etendo crea una declaración nueva en **Borrador**, con el **Tipo** *Sustitutiva*, calculada de nuevo con las facturas.
2. Escribe el **Identificador declaración anterior** *(obligatorio)*: el número de 13 dígitos del justificante del 390 que sustituyes. Mientras falte, tienes una incidencia bloqueante y no puedes generar el fichero.
3. Revisa la declaración y haz clic en **Guardar**.
4. Preséntala como cualquier otra.

Por ejemplo, si después de presentar el 390 la distribuidora presenta una rectificativa del 303 del T4, crea un 390 sustitutivo para que el resumen anual recoja el nuevo resultado.

## Artículos Relacionados

- [Modelos Fiscales](../modelos-fiscales/modelos-fiscales.md)
- [Modelo 303](../modelo-303/modelo-303.md)
- [Glosario de Impuestos](../glosario-de-impuestos/glosario-de-impuestos.md)

---
Esta obra está bajo la licencia :material-creative-commons: :fontawesome-brands-creative-commons-by: :fontawesome-brands-creative-commons-sa: [CC BY-SA 2.5 ES](https://creativecommons.org/licenses/by-sa/2.5/es/){target="_blank"} de [Futit Services S.L](https://etendo.ai){target="_blank"}.
