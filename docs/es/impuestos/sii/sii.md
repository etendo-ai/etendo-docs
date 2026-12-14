---
title: SII
description: Activa el SII en Etendo, de forma obligatoria o voluntaria, y configura el certificado digital y las autorizaciones para enviar tus facturas a Hacienda.
tags:
    - Impuestos
    - Fiscalidad
    - SII
    - Etendo
    - Cómo hacer
---

# SII

Con el **SII** (Suministro Inmediato de Información), Etendo envía los datos de tus facturas a Hacienda poco después de emitirlas o recibirlas, para que la administración tributaria los tenga casi al momento. Es el sistema obligatorio para las empresas grandes y una opción voluntaria para el resto. Si tu domicilio fiscal está en **Navarra**, es el sistema que te corresponde siempre, con la Hacienda Foral de Navarra. Si está en **Ceuta / Melilla (IPSI)**, no puedes elegirlo: [te explicamos por qué](../como-activar-tu-sistema-fiscal/como-activar-tu-sistema-fiscal.md).

!!! tip "¿No sabes qué sistema te corresponde?"
    Este artículo asume que ya sabes que el SII es tu sistema fiscal. Si todavía no lo activaste, empieza por [Cómo Activar tu Sistema Fiscal](../como-activar-tu-sistema-fiscal/como-activar-tu-sistema-fiscal.md), que te guía según tu territorio.

## Cuándo Aplica el SII

<figure markdown="span">
  ![Pregunta sobre la obligatoriedad del SII en el asistente de Configuración Fiscal](assets/sii-1.png)
  <figcaption>El asistente de Configuración Fiscal te pregunta si estás obligado al SII y te explica cuándo lo estás.</figcaption>
</figure>

El SII es **obligatorio** si cumples alguno de estos supuestos:

- Eres una **Gran Empresa**: tu volumen de operaciones superó los 6.010.121,04 € en el año anterior.
- Perteneces a un **grupo de IVA**.
- Estás inscrito en **REDEME** (Registro de Devolución Mensual del IVA).

Si no estás en ninguno de estos supuestos, puedes elegir el SII de forma **voluntaria**, como alternativa a [VERI\*FACTU](../verifactu/verifactu.md). Si tu domicilio fiscal está en **Navarra**, el SII es siempre tu sistema, sin importar estos supuestos. En **Álava, Vizcaya y Guipúzcoa**, el SII siempre va junto con TicketBAI: lo eliges como **TicketBAI + SII** al activar TicketBAI, o lo sumas después con [Añadir SII](../como-activar-tu-sistema-fiscal/como-activar-tu-sistema-fiscal.md#anadir-el-sii-a-ticketbai).

!!! warning "Excluye VERI\*FACTU"
    Acogerte al SII, ya sea de forma obligatoria o voluntaria, te deja fuera del ámbito de VERI\*FACTU: son [excluyentes](../como-activar-tu-sistema-fiscal/como-activar-tu-sistema-fiscal.md).

## Cómo Activarlo

1. Ve a **[Impuestos > Configuración Fiscal](https://app.etendo.ai/fiscal-config){target="_blank"}**.
2. Selecciona tu territorio y haz clic en **Continuar**.

    Si elegiste **Navarra**, el asistente no pregunta nada y pasa directo al resumen.

3. Si elegiste **España / Baleares** o **Canarias (IGIC)**, el asistente pregunta si estás obligado al SII:

    - Si lo estás, elige **Sí, estoy obligado al SII**.
    - Si no lo estás pero prefieres el SII, elige **No, no estoy obligado al SII** y después **SII voluntario**.

    Haz clic en **Continuar**.

4. Revisa el resumen y haz clic en **Confirmar**.

    <figure markdown="span">
      ![Resumen de confirmación con el sistema fiscal SII](assets/sii-2.png)
      <figcaption>Resumen de confirmación: territorio España / Baleares, Hacienda Régimen general · AEAT y sistema fiscal SII - Suministro Inmediato de Información.</figcaption>
    </figure>

5. Con eso, el SII ya queda activado. Se abre su configuración: completa los detalles y haz clic en **Guardar**. Si haces clic en **Cancelar**, el SII sigue activo y puedes completar los detalles más tarde.

## Detalles Operativos

Con el SII activo, **[Impuestos > Configuración Fiscal](https://app.etendo.ai/fiscal-config){target="_blank"}** muestra los datos del SII y, a la derecha, el panel **Estado**. Si además tienes TicketBAI, cada sistema tiene su propia pestaña.

<figure markdown="span">
  ![Configuración Fiscal con el SII activo: Autorizaciones especiales AEAT, Certificado digital y el panel Estado](assets/sii-3.png)
  <figcaption>Con el SII activo, completas las autorizaciones especiales si tienes alguna y revisas el certificado digital. A la derecha, el panel Estado confirma que el sistema está activo.</figcaption>
</figure>

- **Autorizaciones especiales AEAT** — si Hacienda te concedió alguna autorización especial de facturación, escribe aquí su **N.º de registro de la autorización**. Si no tienes ninguna, déjalo vacío.
- **Certificado digital** — el certificado con el que Etendo se identifica ante Hacienda al enviar tus facturas. Muestra hasta cuándo es válido y un botón **Reemplazar** para cambiarlo cuando venza. Es el mismo certificado que ves en la pestaña **TicketBAI**, si la tienes, y en la sección **Certificado digital** de la ventana [Organización](../../sistema/configuracion/como-gestionar-tu-organizacion/como-gestionar-tu-organizacion.md#certificado-digital), y el que usa Etendo cuando presentas el [Modelo 303](../modelo-303/modelo-303.md) directamente desde Etendo.

!!! info "Sin certificado no se envía nada"
    Si no subiste un certificado digital, los envíos al [SIF](../glosario-de-impuestos/glosario-de-impuestos.md#sif) (Sistema de Información Fiscal) no se pueden completar (ver [Monitor Fiscal](../monitor-fiscal/monitor-fiscal.md)).

Si a un cliente le emites normalmente un tipo de factura distinto, por ejemplo facturas simplificadas, puedes indicarlo en su ficha: dentro de **Valores por Defecto SIF**, activa **Clave por Defecto** y elige el tipo en **Clave tipo factura**. Así no tienes que cambiarlo en cada factura (ver [Gestionar tus contactos](../../comercial/contactos/gestionar-tus-contactos/gestionar-tus-contactos.md)).

Si una factura lleva un impuesto exento, Etendo te avisa con el mensaje *"Debería indicarse una causa de exención"*. Abre la pestaña **SIF** de la factura y, en la sección **SII**, elige la **Causa exención** (por ejemplo, *E2 - Exenta por el artículo 21 de la Ley del IVA*) antes de confirmarla.

Si importas mercancía de fuera de la UE, el DUA y la factura del transitario se envían al SII con tipos propios (F5 y F1). Consulta [Registrar una factura de importación con DUA](../../operaciones/compras/registrar-una-factura-de-importacion-con-dua/registrar-una-factura-de-importacion-con-dua.md) *(beta)*.

El panel **Estado** te confirma que el SII está activo en **Producción** y resume el territorio fiscal, la Hacienda, la validez del certificado y la fecha de activación. Para saber qué facturas aceptó Hacienda y cuáles tienen algún problema, revisa el [Monitor Fiscal](../monitor-fiscal/monitor-fiscal.md#pestana-sii).

## Cómo se Envían tus Facturas

<figure markdown="span" class="figura-derecha">
  ![Vista rápida de una factura de venta con el botón Enviar a SII y el Estado SII](assets/sii-4.png)
  <figcaption>En la vista rápida de la factura ves su Estado SII y, mientras esté pendiente, el botón Enviar a SII.</figcaption>
</figure>

Etendo envía al SII tus facturas de venta y de compra completadas, siempre que su fecha sea igual o posterior a la activación del SII. Las anteriores no se envían nunca y en la columna **Estado SII** muestran un guion (—).

Las envía de dos formas:

- **De forma automática** — dos veces al día, a las 12:00 y a las 00:00 hora peninsular española (13:00 y 01:00 en horario de verano), Etendo envía a Hacienda las facturas completadas que todavía no se enviaron. No tienes que hacer nada.
- **A mano, si necesitas enviarla antes** — en la lista de [facturas de venta](../../comercial/ventas/gestionar-tus-facturas-de-venta/gestionar-tus-facturas-de-venta.md), haz clic en la factura para abrir su vista rápida. Haz clic en **Enviar a SII** y después en **Enviar**. También tienes **Enviar a SII** en el menú **⋮** de la factura y de su fila en la lista, y en las facturas de compra. La opción aparece mientras la factura no se haya enviado, y vuelve a aparecer cuando marcas **Modificada error registral** ([ver abajo](#si-necesitas-corregir-una-factura-ya-aceptada)).

<figure markdown="span">
  ![Mensaje Enviado al SII correctamente](assets/sii-5.png)
  <figcaption>Cuando envías una factura a mano, Etendo te confirma el resultado al momento.</figcaption>
</figure>

El resultado se ve en el **Estado SII** de la vista rápida, en la columna **Estado SII** de la lista de facturas y en el [Monitor Fiscal](../monitor-fiscal/monitor-fiscal.md#pestana-sii).

### Qué Significa Cada Estado

| Estado | Qué significa | Qué tienes que hacer |
|---|---|---|
| <span class="estado-sif estado-sif--neutral">Pendiente</span> | La factura todavía no se envió. | Nada: Etendo la envía en el próximo envío automático. Si necesitas enviarla antes, usa **Enviar a SII**. |
| <span class="estado-sif estado-sif--ok">Aceptado</span> | Hacienda aceptó la factura. En la pestaña **SIF** de la factura aparece como **Correcto**. | Nada. |
| <span class="estado-sif estado-sif--aviso">Aceptado con errores</span> | Hacienda aceptó la factura, pero con un aviso. Por ejemplo, si el cliente es un particular cuyo NIF no figura en el censo de Hacienda. | Revisa el aviso en el Monitor Fiscal. Si no lo entiendes, consúltalo con tu asesor. |
| <span class="estado-sif estado-sif--error">Rechazado</span> | La factura llegó a Hacienda, pero Hacienda no la aceptó. | Corrígela y confírmala de nuevo ([ver abajo](#si-hacienda-rechaza-una-factura)). Hasta que la corrijas, Etendo la vuelve a enviar en cada envío automático y Hacienda la sigue rechazando. |
| <span class="estado-sif estado-sif--error">Error</span> | La factura no llegó a Hacienda, por un problema de conexión o porque le falta algún dato. | Revisa el **Motivo error** en el [Monitor Fiscal](../monitor-fiscal/monitor-fiscal.md#pestana-sii). Si falta un dato, corrígelo: reenviarla no lo soluciona. Si fue un problema de conexión, Etendo la vuelve a enviar en el próximo envío automático. |
| <span class="estado-sif estado-sif--neutral">Anulado</span> | La factura se anuló. | Nada. |
| <span class="estado-sif estado-sif--neutral">Baja</span> | La factura se dio de baja en el SII. | Nada. |
| <span class="estado-sif estado-sif--neutral">No registrable</span> | La factura no se tiene que informar al SII. | Nada. |

!!! info "En la pestaña SIF de la factura, los estados tienen otro nombre"
    La pestaña **SIF** de la factura muestra **Correcto** en lugar de Aceptado, **Incorrecto** en lugar de Rechazado, **Error de envío** en lugar de Error, y **Anulada** o **Dada de baja** en lugar de Anulado o Baja.

### Si Hacienda Rechaza una Factura

Una factura rechazada no llegó a quedar registrada en Hacienda, así que puedes corregirla y volver a enviarla:

1. Revisa el **Motivo error** de la factura en el [Monitor Fiscal](../monitor-fiscal/monitor-fiscal.md#pestana-sii) para saber qué tienes que corregir.
2. Abre la factura y, en el menú **⋮**, elige **Reactivar**.
3. Corrige el dato que causó el rechazo. Si el problema está en los datos del cliente, por ejemplo su identificación fiscal, corrígelo en su ficha de [contacto](../../comercial/contactos/gestionar-tus-contactos/gestionar-tus-contactos.md).
4. Haz clic en **Confirmar**. Etendo vuelve a enviar la factura en el próximo envío automático. Si necesitas enviarla antes, usa **Enviar a SII**.

### Qué Significa Cada Error

Cuando Hacienda rechaza una factura o la acepta con errores, la columna **Motivo error** del [Monitor Fiscal](../monitor-fiscal/monitor-fiscal.md#pestana-sii) muestra el código del error y su descripción. Normalmente la descripción ya te indica qué dato revisar.

Si necesitas más detalle sobre un código, búscalo en el [documento de validaciones y errores del SII](https://sede.agenciatributaria.gob.es/static_files/Sede/Procedimiento_ayuda/G417/FicherosSuministros/V_1_1/Validaciones_ErroresSII_v1.1.pdf){target="_blank"} que publica la Agencia Tributaria. Si no sabes cómo corregirlo, consúltalo con tu asesor o con soporte.

### Si Necesitas Corregir una Factura ya Aceptada

<figure markdown="span">
  ![Pestaña SIF de una factura con los datos del SII y las casillas Autorización y Modificada error registral](assets/sii-6.png)
  <figcaption>En la pestaña SIF de la factura están los datos que se envían al SII y la casilla Modificada error registral.</figcaption>
</figure>

Si Hacienda ya aceptó una factura, o la aceptó con errores, y después descubres que algún dato no quedó bien registrado, puedes enviarle la corrección. Esto sirve solo si la factura en sí es correcta y el error no afecta a su número, a su fecha, a quién la emitió, al cliente o proveedor ni a la referencia del proveedor:

1. Abre la factura y, en el menú **⋮**, elige **Reactivar**.
2. Corrige el dato.
3. En la pestaña **SIF** de la factura, marca **Modificada error registral**. Así Etendo sabe que tiene que volver a enviarla como una corrección de la que ya envió.
4. Haz clic en **Confirmar** y después en **Enviar a SII** para enviar la corrección.

!!! warning "Las correcciones no se envían solas"
    El envío automático no incluye las facturas marcadas como **Modificada error registral**. Si no haces clic en **Enviar a SII**, Hacienda se queda con los datos anteriores.

La casilla **Modificada error registral** solo se puede marcar en facturas con estado **Aceptado** o **Aceptado con errores**.

!!! warning "Tienes un plazo para enviar la corrección"
    Hacienda pide que envíes la corrección antes del día 16 del mes siguiente al período en que detectaste el error.

Esta casilla no sirve si el error está en el número de la factura, en su fecha, en los datos de quién la emitió, en el cliente o proveedor o en la referencia del proveedor, ni si la factura no tendría que existir. En esos casos, corrígela con una [factura rectificativa](../../comercial/ventas/crear-una-factura-rectificativa/crear-una-factura-rectificativa.md). Pregunta a tu asesor si además hay que dar de baja la factura original en Hacienda.

### Si Emites Facturas con una Autorización Especial

Si Hacienda te concedió una autorización especial de facturación, cada factura que emitas con ella tiene que llevar su número de registro:

1. Escribe el número una sola vez en **Autorizaciones especiales AEAT** de la configuración del SII ([ver arriba](#detalles-operativos)). Es el número de registro que te da Hacienda cuando le presentas la autorización, y empieza por *RGE*.
2. En la pestaña **SIF** de cada factura emitida con esa autorización, marca **Autorización**. Etendo completa solo el **Número de autorización** con el que configuraste.

Si marcas **Autorización** sin haber configurado el número, Etendo te muestra un error.

!!! info "Para tu asesor"
    Antes de enviar la primera factura emitida con la autorización, hay que presentar a Hacienda una copia de la autorización. Cada autorización tiene su propio número de registro, y Etendo guarda uno solo por organización.

!!! tip "Si necesitas cambiar de sistema"
    El menú **⋮** de Configuración Fiscal tiene la opción **Cambiar SIF**. Si te acogiste al SII de forma voluntaria, recuerda que tienes que mantenerlo al menos un año natural. Ver [Cambiar de sistema fiscal](../como-activar-tu-sistema-fiscal/como-activar-tu-sistema-fiscal.md#cambiar-de-sistema-fiscal).

## Artículos Relacionados

- [Cómo Activar tu Sistema Fiscal](../como-activar-tu-sistema-fiscal/como-activar-tu-sistema-fiscal.md)
- [Monitor Fiscal](../monitor-fiscal/monitor-fiscal.md)
- [Modelo 303](../modelo-303/modelo-303.md)

---
Esta obra está bajo la licencia :material-creative-commons: :fontawesome-brands-creative-commons-by: :fontawesome-brands-creative-commons-sa: [CC BY-SA 2.5 ES](https://creativecommons.org/licenses/by-sa/2.5/es/){target="_blank"} de [Futit Services S.L](https://etendo.ai){target="_blank"}.
