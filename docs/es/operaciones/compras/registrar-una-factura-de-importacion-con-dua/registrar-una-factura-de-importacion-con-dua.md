---
title: Registrar una factura de importación con DUA
status: beta
description: >-
  Aprende a registrar en Etendo las facturas de una importación —la del
  proveedor extranjero y la del transitario con el DUA— y a enviarlas al SII
  con el tipo correcto.
tags:
  - Factura de Compra
  - Compras
  - Importaciones
  - DUA
  - SII
  - Operaciones
  - Etendo
features: [sii-import-dua]
---

# Registrar una factura de importación con DUA

--8<-- "overrides/snippets/funcionalidad-beta.md"

Cuando compras mercancía fuera de la Unión Europea, recibes varios documentos por una misma compra. Esta guía te explica cuáles tienes que registrar en Etendo, cómo hacerlo y qué se envía al [SII](../../../impuestos/sii/sii.md) con cada uno.

Antes de empezar, necesitas:

- El **proveedor extranjero** y el **transitario** (el agente de aduanas que tramita tu importación) dados de alta como [contactos](../../../comercial/contactos/gestionar-tus-contactos/gestionar-tus-contactos.md).
- Los **impuestos de importación** en tu configuración de impuestos: los que empiezan por *Importaciones*, por ejemplo *Importaciones 21%*. Si aplicas el IVA diferido, también los que terminan en *=0%*. Consulta [Tipos de impuestos y sus porcentajes](../../../impuestos/tipos-de-impuestos-y-sus-porcentajes/tipos-de-impuestos-y-sus-porcentajes.md).
- Para enviar las facturas a Hacienda, el [SII activado](../../../impuestos/sii/sii.md#como-activarlo). Si no estás acogido al SII, puedes registrar igual las importaciones: sigue los mismos pasos y omite lo que se refiere a la pestaña **SIF** (Sistema de Información Fiscal) y al envío.

## Qué documentos genera una importación

Una importación de bienes desde fuera de la UE, o desde Canarias, Ceuta o Melilla, suele dejarte tres documentos. El IVA de la importación no lo cobra el proveedor: lo liquida la Aduana en el **DUA** (Documento Único Administrativo).

```mermaid
flowchart LR
  P[Factura del proveedor extranjero] -->|F6 o no se registra en el SII| SII[(SII · Facturas recibidas)]
  T[Factura del transitario con el DUA] -->|F5: datos del DUA| SII
  T -->|F1: servicios del transitario| SII
  A[Liquidación complementaria de la Aduana] -->|LC, solo si la hay| SII
```

| Documento | Quién te lo envía | Cómo va al SII |
|:----------|:------------------|:---------------|
| Factura del proveedor extranjero | El proveedor de fuera de la UE | **F6 – Documento contable**, en euros y sin cuota de IVA. No es obligatorio enviarla si ya registraste el DUA. |
| DUA | La Aduana, normalmente a través del transitario | **F5 – Importación (DUA)**: el número y la fecha del DUA hacen de número y fecha de factura, y tu propia empresa figura como emisora. Es el registro que te permite deducir el IVA de la importación. |
| Factura del transitario | El transitario | **F1 – Factura**, solo con sus servicios sujetos a IVA y no exentos. |
| Liquidación complementaria | La Aduana, después del DUA | **LC – Aduanas, liquidación complementaria**, solo si la Aduana te reclama más IVA. |

En Etendo, el DUA no es una factura aparte: lo registras **dentro de la factura del transitario**, que es quien te cobra el IVA de importación que adelantó en la Aduana. Si aplicas el IVA diferido, lo registras en la del proveedor extranjero. Al enviarla, Etendo genera los dos registros del SII, el F5 y el F1.

!!! info "Ejemplo que usaremos en esta guía"
    Los importes son los del ejemplo oficial de la Agencia Tributaria. El proveedor extranjero y los números de documento son inventados.

    - Compras maquinaria a **Bayline Machinery Corp.**, de Houston (Estados Unidos). Te factura **7.500 USD** con la factura `BMC-INV-20418`.
    - Tu transitario es **DHL Express Spain, S.L.U.** Despacha la mercancía con el DUA `26ES00461110084217`, admitido el 11/12/2026: base de **7.250 €** e IVA de importación de **1.522,50 €**.
    - Con su factura `ALT-26/1532`, el transitario te cobra **300 €** de transporte exento (art. 64 de la Ley del IVA), **500 €** de servicios de gestión aduanera con **105 €** de IVA y el IVA de importación que pagó por ti.

    Al SII van el F5 del DUA (7.250 / 1.522,50) y el F1 del transitario (500 / 105).

## 1. Registra la factura del proveedor extranjero

<figure markdown="span">
  ![Pestaña SIF de la factura de Bayline Machinery Corp. con Tipo factura F6 - Documento contable, estado Correcto y en Adjuntos los XML de envío y respuesta del registro F6](assets/registrar-una-factura-de-importacion-con-dua-1.png)
  <figcaption>La factura del proveedor extranjero, en dólares, enviada como F6: en Adjuntos ves su registro F6 en estado Correcto.</figcaption>
</figure>

Este paso es opcional para el SII: si prefieres no enviarla, regístrala igual para tener la deuda con el proveedor y pasa al paso 2.

1. Crea la factura en **[Compras > Factura](https://app.etendo.ai/purchase-invoice){target="_blank"}** como cualquier otra, con el proveedor extranjero como **Contacto** (en el ejemplo, Bayline Machinery Corp.) y su número de factura en **Nº documento** (`BMC-INV-20418`). Consulta [Registrar una factura de compra](../registrar-una-factura-de-compra/registrar-una-factura-de-compra.md).
2. En **Moneda**, elige la moneda en la que te factura el proveedor: en el ejemplo, USD.
3. Añade las líneas con la mercancía. Para un proveedor de fuera de la UE, Etendo propone un impuesto de importación al 0 %, por ejemplo *Importaciones 21%=0%*, así que la factura no lleva IVA español: el IVA de la importación va en el DUA.
4. No marques **Importación con DUA**: el DUA va en la factura del transitario. Solo si aplicas el IVA diferido lo registras en esta factura; consulta [Si aplicas el IVA de importación diferido](#si-aplicas-el-iva-de-importacion-diferido).
5. En la pestaña **SIF**, elige en **Tipo factura** la opción **F6 - Documento contable**.
6. Haz clic en **Confirmar**.

Etendo envía el registro F6 con los importes convertidos a euros y sin cuota de IVA. Para el envío, sigue el [paso 3](#3-envia-las-facturas-al-sii).

## 2. Registra la factura del transitario con el DUA

<figure markdown="span">
  ![Factura de DHL Express Spain, S.L.U. con dos líneas, Gestión aduanera al 21 % y Transporte internacional exento, y debajo Importación con DUA activado con el Número DUA, la Fecha DUA y una línea de Importaciones 21% con base 7.250,00 € y cuota 1.522,50 €](assets/registrar-una-factura-de-importacion-con-dua-2.png)
  <figcaption>La factura del transitario: arriba, sus servicios; debajo, el DUA con su número, su fecha y el impuesto de importación.</figcaption>
</figure>

1. Crea una factura nueva con el transitario como **Contacto** (en el ejemplo, DHL Express Spain, S.L.U.) y completa la cabecera. En **Nº documento**, escribe el número de su factura (`ALT-26/1532`): es obligatorio para enviarla al SII.
2. Añade en **Líneas** lo que te factura el transitario, cada concepto con su impuesto:
    - Sus **servicios** (gestión aduanera, despacho…) con su IVA. En el ejemplo, 500 € de gestión aduanera al *21%*.
    - El **transporte, el seguro y otros gastos hasta el primer destino**, con un impuesto exento, por ejemplo *Adquisiciones interiores exentas (art 22)*. Ya forman parte de la base del DUA. En el ejemplo, 300 € de transporte.
    - Los **suplidos** (gastos que el transitario paga en tu nombre, como tasas portuarias) con el impuesto *Prestación servicios exenta por suplido*.

    No añadas como línea el IVA de importación: va en el bloque **Impuestos de importación**, más abajo.

3. Debajo de las líneas, activa **Importación con DUA**. Aparecen los datos del DUA y el bloque **Impuestos de importación**.
4. Completa los datos del DUA:
    - **Número DUA** *(obligatorio con el SII)* — el número del DUA, de hasta 18 caracteres. En el ejemplo, `26ES00461110084217`.
    - **Fecha DUA** *(obligatorio con el SII)* — la fecha en la que la Aduana admitió el DUA (11/12/2026). Tiene que ser igual o anterior a la **Fecha contable** de la factura.

    Si la factura incluye más de un DUA, consulta [Si el transitario te factura varios DUA](#si-el-transitario-te-factura-varios-dua).

5. En **Impuestos de importación**, haz clic en **Añadir impuesto** y completa:
    - **Impuesto** — el selector solo muestra impuestos de importación. Elige el tipo que figura en el DUA, por ejemplo *Importaciones 21%*.
    - **Base imponible** — la base del IVA que figura en el DUA (en el ejemplo, 7.250 €).

    Etendo calcula la **Cuota** (1.522,50 €). La línea se guarda al salir del campo. Si el DUA tiene bases con tipos distintos, añade una línea por cada tipo.

6. Haz clic en **Confirmar**. Con **Importación con DUA** activado, puedes confirmar la factura aunque no tenga líneas de producto, siempre que tenga alguna línea de impuesto de importación.

### Cómo quedan los totales

<figure markdown="span">
  ![Bloque Impuestos de importación con Total DUA 8.772,50 € y panel de totales con Subtotal 800,00 €, Impuestos de las líneas 105,00 €, Impuestos de importación (DUA) 1.522,50 € y Total 2.427,50 €](assets/registrar-una-factura-de-importacion-con-dua-3.png)
  <figcaption>El IVA de importación suma al total de la factura en su propia fila; la base del DUA no.</figcaption>
</figure>

El IVA de importación **suma al total** de la factura, porque el transitario te lo cobra como suplido. La base del DUA, en cambio, no suma. En el panel de totales lo ves por separado:

- **Impuestos de las líneas** — el IVA de los servicios del transitario (105 €).
- **Impuestos de importación (DUA)** — el IVA de importación (1.522,50 €).
- **Total** — lo que le debes al transitario: 300 + 500 + 105 + 1.522,50 = **2.427,50 €**.

En el bloque **Impuestos de importación**, **Total DUA** te muestra el importe del documento aduanero (base + cuota: 8.772,50 €), para que lo compares con el DUA en papel.

### Qué va al SII

Si estás acogido al SII, abre la pestaña **SIF**: **Tipo factura** ya aparece como **F5 - Importación (DUA)** y Etendo toma el número y la fecha del DUA y los impuestos de importación de la pestaña **Líneas**. No tienes que volver a escribirlos.

Al enviarla, Etendo genera:

- Un **F5** con el número y la fecha del DUA, tu empresa como emisora y la base y la cuota de los impuestos de importación.
- Un **F1** del transitario, solo con sus servicios sujetos a IVA y no exentos (500 / 105). El transporte exento ya está en la base del DUA y los suplidos no se declaran, así que no van al F1. Si todas las líneas son exentas o suplidos, Etendo envía solo el F5.

Una vez que Hacienda acepta la factura, **Tipo factura** y **Múltiples DUA** ya no se pueden cambiar.

## 3. Envía las facturas al SII

<figure markdown="span">
  ![Pestaña SIF de la factura de DHL Express Spain, S.L.U. con Tipo factura F5 - Importación (DUA), estado Correcto y en Adjuntos cuatro XML: envío y respuesta del F1 y del F5, todos en estado Correcto](assets/registrar-una-factura-de-importacion-con-dua-4.png)
  <figcaption>Después del envío, la pestaña SIF muestra el tipo F5 y, en Adjuntos, un envío y una respuesta por cada registro: el F1 del transitario y el F5 del DUA.</figcaption>
</figure>

Etendo envía las facturas completadas en el envío automático, dos veces al día. Si necesitas enviar una ya, abre su menú **⋮** y elige **Enviar a SII**. Tienes el detalle en [SII](../../../impuestos/sii/sii.md#como-se-envian-tus-facturas).

En la pestaña **SIF**, la tabla **Adjuntos** muestra un registro por cada tipo enviado (el F5 y el F1, o varios F5), con su **Tipo** y su **Estado**: *Correcto*, o *Incorrecto* con el motivo que devuelve Hacienda. Ahí también tienes los XML de envío y de respuesta de cada registro, por si tu asesor te pide el detalle. Cada reenvío añade los suyos.

El estado de la factura muestra el peor de sus registros: si Hacienda acepta el F5 pero rechaza el F1, la factura aparece como rechazada.

### Si Hacienda rechaza uno de los registros

- **El error está en datos que no son de la factura**, por ejemplo el NIF del transitario: corrígelo en su ficha de [contacto](../../../comercial/contactos/gestionar-tus-contactos/gestionar-tus-contactos.md) y vuelve a hacer clic en **Enviar a SII**. Etendo reenvía solo los registros rechazados o pendientes.
- **Hay que cambiar algo de la factura**: en la pestaña **SIF**, marca **Modificada error registral**. Después, en el menú **⋮**, elige **Reactivar**, corrige el dato y haz clic en **Confirmar**. Al enviarla, los registros que Hacienda ya había aceptado van como corrección y los rechazados se vuelven a enviar. Puedes marcar la casilla aunque algún registro de la factura esté rechazado.


## Si el transitario te factura varios DUA

<figure markdown="span">
  ![Importación con DUA con la casilla Múltiples DUA marcada y dos impuestos de importación, Importaciones 21% con base 4.800,00 € e Importaciones 10% con base 2.300,00 €, cada uno con su Número DUA y su Fecha DUA, y Total DUA 8.338,00 €](assets/registrar-una-factura-de-importacion-con-dua-5.png)
  <figcaption>Con Múltiples DUA, cada impuesto de importación lleva su propio número y fecha de DUA.</figcaption>
</figure>

1. Junto a **Importación con DUA**, marca **Múltiples DUA**. Los campos **Número DUA** y **Fecha DUA** pasan a cada línea de impuesto.
2. En **Impuestos de importación**, añade una línea por cada DUA con **Añadir impuesto** y completa en cada una el **Impuesto**, la **Base imponible**, el **Número DUA** y la **Fecha DUA**.

Etendo envía un F5 por cada DUA distinto, más el F1 del transitario.

## Si aplicas el IVA de importación diferido

<figure markdown="span">
  ![Factura de Bayline Machinery Corp. con Importación con DUA y dos impuestos de importación: Importaciones 21% con base 3.700,00 € y cuota 777,00 €, e Importaciones 21%=0% con base -3.700,00 € y cuota -777,00 €; el botón Añadir línea compensatoria aparece deshabilitado y el Total de la factura es 0,00 €](assets/registrar-una-factura-de-importacion-con-dua-6.png)
  <figcaption>Con IVA diferido, la línea compensatoria anula la cuota del DUA y la factura queda en 0,00 €.</figcaption>
</figure>

Con el **IVA diferido**, la Aduana liquida el IVA de importación pero no te lo cobra: lo declaras y lo deduces en el mismo modelo 303. Solo pueden aplicarlo las empresas que liquidan el IVA cada mes y que lo eligieron en el modelo 036 en noviembre del año anterior.

1. Registra el DUA en la factura del proveedor de fuera de la UE, o de Canarias, Ceuta o Melilla, y no en la de un transitario de la península: el botón de la línea compensatoria depende del proveedor de la factura. En el ejemplo, es la factura de Bayline Machinery Corp. Activa **Importación con DUA**, completa el **Número DUA** y la **Fecha DUA** y añade el impuesto de importación, como en los pasos 3 a 5 de [Registra la factura del transitario con el DUA](#2-registra-la-factura-del-transitario-con-el-dua).
2. En **Impuestos de importación**, haz clic en **Añadir línea compensatoria**. Etendo crea una línea con el impuesto *=0%* y la misma base y cuota en negativo.
3. Haz clic en **Confirmar**.

La parte de importación de la factura queda en 0,00 €: no le debes ese IVA a nadie. Al SII va solo el F5.

El botón **Añadir línea compensatoria** solo aparece si el proveedor de la factura es de fuera de la UE, o de Canarias, Ceuta o Melilla. Con un transitario de la península no aparece. Etendo no comprueba si tu empresa eligió el IVA diferido: usa el botón solo si es tu caso.

!!! warning "Informa a mano la casilla 77 del modelo 303"
    Etendo deduce la cuota en el [Modelo 303](../../../impuestos/modelo-303/modelo-303.md) (casillas 32 y 33), pero no calcula la casilla 77, *IVA a la importación liquidado por la Aduana pendiente de ingreso*. Escríbela a mano con la suma de las cuotas diferidas del período. Si no lo haces, el 303 deduce un IVA que no declaras como debido.

!!! info "Para tu asesor"
    El asiento de la línea compensatoria carga y abona la cuota en la misma cuenta de IVA soportado (472 al Debe y 472 al Haber). La deuda con Hacienda no queda en una cuenta propia.

## Si la Aduana emite una liquidación complementaria

Si después del DUA la Aduana revisa la importación y te reclama más IVA, te envía una **liquidación complementaria**:

1. Crea una factura nueva y activa **Importación con DUA**.
2. En **Número DUA**, escribe el número de la liquidación complementaria, no el del DUA original. Empieza por *LC*, *A01*, *A02*, *QZC*, *QRC*, *QCL* o *Q7C*.
3. En **Fecha DUA**, la fecha de la liquidación. En **Impuestos de importación**, la base y la cuota complementarias.
4. En la pestaña **SIF**, cambia **Tipo factura** a **LC - Aduanas - Liquidación complementaria**.
5. Haz clic en **Confirmar**.

Si el número no empieza por uno de esos prefijos, Etendo te avisa en la pestaña **SIF**. Corrígelo antes de enviar: Hacienda rechaza la liquidación con otro formato.

## Si tienes que corregir un DUA ya enviado

Un DUA ya enviado no se corrige con una factura rectificativa. Depende de lo que haya pasado:

- **Te equivocaste al registrarlo** (base, fecha o importe) — en la pestaña **SIF**, marca **Modificada error registral**. Después, en el menú **⋮**, elige **Reactivar**, corrige el dato y haz clic en **Confirmar**. Etendo envía una corrección del mismo F5. Consulta [Si necesitas corregir una factura ya aceptada](../../../impuestos/sii/sii.md#si-necesitas-corregir-una-factura-ya-aceptada).
- **La Aduana rectificó el DUA y le dio un número nuevo** — registra una factura nueva con **Importación con DUA**, el número de la rectificación, su fecha de admisión y una línea de impuesto por la diferencia. Si la diferencia es a la baja, escribe la base en negativo.
- **La Aduana te reclama más IVA** — registra una [liquidación complementaria](#si-la-aduana-emite-una-liquidacion-complementaria).

Etendo no permite dar de baja un registro en el SII.

## Errores frecuentes

| Qué ves | Por qué pasa | Qué hacer |
|:--------|:-------------|:----------|
| No se guarda la factura y el mensaje pide **DUA** y **Fecha DUA** | Tienes activado **Importación con DUA** y falta el **Número DUA** o la **Fecha DUA** | Complétalos. Si la factura tiene varios DUA, marca **Múltiples DUA** |
| No se guarda una línea de impuesto de importación | Con **Múltiples DUA**, cada línea necesita su **Número DUA** y su **Fecha DUA** | Complétalos en la línea |
| Aviso: «La Fecha DUA es posterior a la Fecha registro contable. Revisa las fechas.» | La fecha del DUA es más tardía que la **Fecha contable** de la factura | Revisa las dos fechas. Puedes guardar, pero Etendo no envía la factura al SII hasta que lo corrijas |
| Etendo no envía la factura y pide el **Nº documento** | Falta el número de la factura del transitario | Escríbelo en **Nº documento** |
| Aviso de número en una liquidación complementaria | El número no empieza por un prefijo válido | Escribe el número tal como figura en la liquidación |
| Etendo no te deja reactivar una factura ya aceptada | Falta marcar **Modificada error registral** | Márcala en la pestaña **SIF** y vuelve a reactivar |

## Artículos Relacionados

- [Registrar una factura de compra](../registrar-una-factura-de-compra/registrar-una-factura-de-compra.md)
- [SII](../../../impuestos/sii/sii.md)
- [Monitor Fiscal](../../../impuestos/monitor-fiscal/monitor-fiscal.md)

---
Esta obra está bajo la licencia :material-creative-commons: :fontawesome-brands-creative-commons-by: :fontawesome-brands-creative-commons-sa: [CC BY-SA 2.5 ES](https://creativecommons.org/licenses/by-sa/2.5/es/){target="_blank"} de [Futit Services S.L](https://etendo.ai){target="_blank"}.
