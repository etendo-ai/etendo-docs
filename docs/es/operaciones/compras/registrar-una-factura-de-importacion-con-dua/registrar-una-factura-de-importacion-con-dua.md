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
| Factura del proveedor extranjero | El proveedor de fuera de la UE | **F6 – Justificantes contables**, con clave de régimen 13, en euros y sin cuota de IVA. No es obligatorio enviarla si ya registraste el DUA. |
| DUA | La Aduana, normalmente a través del transitario | **F5 – Importación (DUA)**: el número y la fecha del DUA hacen de número y fecha de factura, y tu propia empresa figura como emisora. Es el registro que te permite deducir el IVA de la importación. |
| Factura del transitario | El transitario | **F1 – Factura**, solo con sus servicios sujetos a IVA y no exentos. |
| Liquidación complementaria | La Aduana, después del DUA | **LC – Aduanas, liquidación complementaria**, solo si la Aduana te reclama más IVA. |

En Etendo, el DUA no es una factura aparte: lo registras **dentro de la factura del transitario**, que es quien te cobra el IVA de importación que adelantó en la Aduana. Al enviarla, Etendo genera los dos registros del SII, el F5 y el F1.

!!! info "Ejemplo que usaremos en esta guía"
    Los importes son los del ejemplo oficial de la Agencia Tributaria; las empresas y los números de documento son inventados.

    - Compras maquinaria a **Bayline Machinery Corp.**, de Houston (Estados Unidos). Te factura **7.500 USD** con la factura `BMC-INV-20418`.
    - Tu transitario es **Aduanas Levante Tránsitos, S.L.**, de Valencia. Despacha la mercancía con el DUA `26ES00461110084217`, admitido el 12/11/2026: base de **7.250 €** e IVA de importación de **1.522,50 €**.
    - Con su factura `ALT-26/1532`, el transitario te cobra **300 €** de transporte exento (art. 64 de la Ley del IVA), **500 €** de servicios de gestión aduanera con **105 €** de IVA y el IVA de importación que pagó por ti.

    Al SII van el F5 del DUA (7.250 / 1.522,50) y el F1 del transitario (500 / 105).

## 1. Registra la factura del proveedor extranjero

<!-- CAPTURA 1: pestaña SIF de la factura del proveedor extranjero con Tipo factura = F6 - Justificantes contables. -->

Este paso es opcional para el SII: si prefieres no enviarla, regístrala igual para tener la deuda con el proveedor y pasa al paso 2.

1. Crea la factura en **[Compras > Factura](https://app.etendo.ai/purchase-invoice){target="_blank"}** como cualquier otra, con el proveedor extranjero como **Contacto** (en el ejemplo, Bayline Machinery Corp.) y su número de factura en **Nº documento** (`BMC-INV-20418`). Consulta [Registrar una factura de compra](../crear-una-factura-de-compra/crear-una-factura-de-compra.md).
2. En **Moneda**, elige la moneda en la que te factura el proveedor: en el ejemplo, USD.
3. Añade las líneas con la mercancía. Para un proveedor de fuera de la UE, Etendo propone un impuesto de importación al 0 %, por ejemplo *Importaciones 21%=0%*, así que la factura no lleva IVA español: el IVA de la importación va en el DUA.
4. No marques **Importación con DUA**: esta factura no lleva el DUA.
5. En la pestaña **SIF**, elige en **Tipo factura** la opción **F6 - Justificantes contables**.
6. Haz clic en **Confirmar**.

Etendo envía el registro F6 con los importes convertidos a euros y sin cuota de IVA. Para el envío, sigue el [paso 3](#3-envia-las-facturas-al-sii).

## 2. Registra la factura del transitario con el DUA

<!-- CAPTURA 2: pestaña Líneas de la factura del transitario: grilla con flete exento y servicio al 21 %, interruptor Importación con DUA activado, bloque Importación (DUA) completo y bloque Impuestos de importación con una línea. -->

### Las líneas del transitario

1. Crea una factura nueva con el transitario como **Contacto** (en el ejemplo, Aduanas Levante Tránsitos, S.L.) y completa la cabecera. En **Nº documento**, escribe el número de su factura (`ALT-26/1532`): es obligatorio para enviarla al SII.
2. Añade en **Líneas** lo que te factura el transitario, cada concepto con su impuesto:
    - Sus **servicios** (gestión aduanera, despacho…) con su IVA. En el ejemplo, 500 € de gestión aduanera al *21%*.
    - El **transporte, el seguro y otros gastos hasta el primer destino**, con el impuesto exento que corresponda. Ya forman parte de la base del DUA. En el ejemplo, 300 € de transporte.
    - Los **suplidos** (gastos que el transitario paga en tu nombre, como tasas portuarias) con el impuesto de suplido.

    No añadas como línea el IVA de importación: va en el bloque **Impuestos de importación**, más abajo.

### Los datos del DUA

3. Debajo de las líneas, activa **Importación con DUA**. Aparecen los bloques **Importación (DUA)** e **Impuestos de importación**.
4. En **Importación (DUA)**, completa:
    - **DUA** *(obligatorio con el SII)* — el número del DUA, de hasta 18 caracteres. En el ejemplo, `26ES00461110084217`.
    - **Fecha DUA** *(obligatorio con el SII)* — la fecha en la que la Aduana admitió el DUA (12/11/2026). Tiene que ser igual o anterior a la **Fecha contable** de la factura.

    Si la factura incluye más de un DUA, consulta [Si el transitario te factura varios DUA](#si-el-transitario-te-factura-varios-dua).

5. En **Impuestos de importación**, haz clic en **Añadir impuesto** y completa:
    - **Impuesto** — el selector solo muestra impuestos de importación. Elige el tipo que figura en el DUA, por ejemplo *Importaciones 21%*.
    - **Base imponible** — la base del IVA que figura en el DUA (en el ejemplo, 7.250 €).

    Etendo calcula la **Cuota** (1.522,50 €). La línea se guarda al salir del campo. Si el DUA tiene bases con tipos distintos, añade una línea por cada tipo.

6. Haz clic en **Confirmar**. Con **Importación con DUA** activado, puedes confirmar la factura aunque no tenga líneas de producto, siempre que tenga alguna línea de impuesto de importación.

### Cómo quedan los totales

<!-- CAPTURA 3: panel de totales con las filas Impuestos de las líneas, Impuestos de importación (DUA) y Total. Hacerla tras recargar la página. -->

El IVA de importación **suma al total** de la factura, porque el transitario te lo cobra como suplido. La base del DUA, en cambio, no suma. En el panel de totales lo ves por separado:

- **Impuestos de las líneas** — el IVA de los servicios del transitario (105 €).
- **Impuestos de importación (DUA)** — el IVA de importación (1.522,50 €).
- **Total** — lo que le debes al transitario: 300 + 500 + 105 + 1.522,50 = **2.427,50 €**.

En el bloque **Impuestos de importación**, **Total DUA** te muestra el importe del documento aduanero (base + cuota), para que lo compares con el DUA en papel.

### Qué va al SII

<!-- CAPTURA 4: pestaña SIF de la factura del transitario con Tipo factura = F5 - Importación (DUA). -->

Si estás acogido al SII, abre la pestaña **SIF**: **Tipo factura** ya aparece como **F5 - Importación (DUA)** y Etendo toma el DUA, su fecha y los impuestos de importación de la pestaña **Líneas**. No tienes que volver a escribirlos.

Al enviarla, Etendo genera:

- Un **F5** con el número y la fecha del DUA, tu empresa como emisora y la base y la cuota de los impuestos de importación.
- Un **F1** del transitario, solo con sus servicios sujetos a IVA y no exentos (500 / 105). El transporte exento ya está en la base del DUA y los suplidos no se declaran, así que no van al F1. Si todas las líneas son exentas o suplidos, Etendo envía solo el F5.

## 3. Envía las facturas al SII

<!-- CAPTURA 5: pestaña SIF con la tabla Adjuntos mostrando los XML de envío y respuesta de los registros F5 y F1. -->

Etendo envía las facturas completadas en el envío automático, dos veces al día. Si necesitas enviar una ya, abre su menú **⋮** y elige **Enviar a SII**. Tienes el detalle en [SII](../../../impuestos/sii/sii.md#como-se-envian-tus-facturas).

<!-- PENDIENTE: estado de la factura con varios registros (F5 + F1) y qué pasa al reenviar tras un rechazo. Se verifica en vivo el 2026-12-10 antes de documentarlo. -->

En la pestaña **SIF**, la tabla **Adjuntos** guarda los XML de envío y de respuesta de todos los registros de la factura. Cada reenvío añade su par de archivos. Si tu asesor te pide el detalle de lo que se envió, puedes descargarlos desde ahí.

Una vez aceptada la factura, **Tipo factura** y **Múltiple DUA** ya no se pueden cambiar.

## Si el transitario te factura varios DUA

<!-- CAPTURA 6: bloque Impuestos de importación con Múltiple DUA activado: dos líneas, cada una con su DUA y su Fecha DUA, y tipos distintos (21 % y 10 %). -->

1. En **Importación (DUA)**, activa **Múltiple DUA**. Los campos **DUA** y **Fecha DUA** desaparecen del bloque y pasan a cada línea de impuesto.
2. En **Impuestos de importación**, añade una línea por cada DUA y completa en cada una su **DUA**, su **Fecha DUA**, el **Impuesto** y la **Base imponible**.

Etendo envía un F5 por cada DUA distinto, más el F1 del transitario.

## Si aplicas el IVA de importación diferido

<!-- CAPTURA 7: bloque Impuestos de importación con la línea Importaciones 21% y la línea compensatoria Importaciones 21%=0% en negativo; panel de totales con Total 0,00 €. Hacerla tras recargar la página. -->

Con el **IVA diferido**, la Aduana liquida el IVA de importación pero no te lo cobra: lo declaras y lo deduces en el mismo modelo 303. Solo pueden aplicarlo las empresas que liquidan el IVA cada mes y que lo eligieron en el modelo 036 en noviembre del año anterior.

1. Registra la factura con **Importación con DUA**, el DUA y la línea de impuesto de importación, como en el [paso 2](#2-registra-la-factura-del-transitario-con-el-dua).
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
2. En **DUA**, escribe el número de la liquidación complementaria, no el del DUA original. Empieza por *LC*, *A01*, *A02*, *QZC*, *QRC*, *QCL* o *Q7C*.
3. En **Fecha DUA**, la fecha de la liquidación. En **Impuestos de importación**, la base y la cuota complementarias.
4. En la pestaña **SIF**, cambia **Tipo factura** a **LC - Aduanas - liquidación complementaria**.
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
| No se guarda la factura y el mensaje pide **DUA** y **Fecha DUA** | Tienes activado **Importación con DUA** y falta alguno de los dos | Complétalos. Si la factura tiene varios DUA, activa **Múltiple DUA** |
| No se guarda una línea de impuesto de importación | Con **Múltiple DUA**, cada línea necesita su **DUA** y su **Fecha DUA** | Complétalos en la línea |
| Aviso: la **Fecha DUA** es posterior a la fecha contable | La fecha del DUA es más tardía que la **Fecha contable** de la factura | Revisa las dos fechas. Puedes guardar, pero Etendo no envía la factura al SII hasta que lo corrijas |
| Etendo no envía la factura y pide el **Nº documento** | Falta el número de la factura del transitario | Escríbelo en **Nº documento** |
| Aviso de número en una liquidación complementaria | El número no empieza por un prefijo válido | Escribe el número tal como figura en la liquidación |
| Etendo no te deja reactivar una factura ya aceptada | Falta marcar **Modificada error registral** | Márcala en la pestaña **SIF** y vuelve a reactivar |

## Artículos Relacionados

- [Registrar una factura de compra](../crear-una-factura-de-compra/crear-una-factura-de-compra.md)
- [SII](../../../impuestos/sii/sii.md)
- [Monitor Fiscal](../../../impuestos/monitor-fiscal/monitor-fiscal.md)

---
Esta obra está bajo la licencia :material-creative-commons: :fontawesome-brands-creative-commons-by: :fontawesome-brands-creative-commons-sa: [CC BY-SA 2.5 ES](https://creativecommons.org/licenses/by-sa/2.5/es/){target="_blank"} de [Futit Services S.L](https://etendo.ai){target="_blank"}.
