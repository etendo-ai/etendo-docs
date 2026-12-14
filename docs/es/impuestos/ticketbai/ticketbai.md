---
title: TicketBAI
description: Activa TicketBAI en Etendo si tu domicilio fiscal está en Álava, Vizcaya o Guipúzcoa, y configura el envío automático de tus facturas.
tags:
    - Impuestos
    - Fiscalidad
    - TicketBAI
    - Etendo
    - Cómo hacer
---

# TicketBAI

Con **TicketBAI**, Etendo firma cada factura que emites, le asigna un identificador TicketBAI y un código QR, y envía sus datos a la Hacienda Foral de tu territorio. Es el sistema que te corresponde si tu domicilio fiscal está en **Álava**, **Vizcaya** o **Guipúzcoa**.

!!! tip "¿No sabes qué sistema te corresponde?"
    Este artículo asume que ya sabes que TicketBAI es tu sistema fiscal. Si todavía no lo activaste, empieza por [Cómo Activar tu Sistema Fiscal](../como-activar-tu-sistema-fiscal/como-activar-tu-sistema-fiscal.md), que te guía según tu territorio.

## Cuándo Aplica TicketBAI

TicketBAI es **obligatorio** para las empresas y los profesionales independientes con domicilio fiscal en **Álava**, **Vizcaya** o **Guipúzcoa**. No depende de tu volumen de facturación: solo del territorio.

Lo que sí depende de tu situación es si además tienes que declarar por el [SII](../sii/sii.md):

- **Solo TicketBAI** — el caso habitual: no eres Gran Empresa, no estás inscrito en REDEME, no perteneces a un grupo de IVA y no elegiste el SII de forma voluntaria.
- **TicketBAI + SII** — si estás obligado al SII o lo elegiste de forma voluntaria. Si ya tienes TicketBAI activo y pasas a estar obligado al SII, súmalo con [Añadir SII](../como-activar-tu-sistema-fiscal/como-activar-tu-sistema-fiscal.md#anadir-el-sii-a-ticketbai).

## Cómo Activarlo

1. Ve a **[Impuestos > Configuración Fiscal](https://app.etendo.ai/fiscal-config){target="_blank"}**.
2. Selecciona tu territorio, **Álava**, **Vizcaya** o **Guipúzcoa**, y haz clic en **Continuar**.

    <figure markdown="span">
      ![Paso Territorio del asistente con Álava seleccionado](assets/ticketbai-1.png)
      <figcaption>Los tres territorios forales aparecen en el grupo TicketBAI / SII + TicketBAI.</figcaption>
    </figure>

3. El asistente pregunta si también debes declarar por SII. Elige **Solo TicketBAI** o **TicketBAI + SII** y haz clic en **Continuar**.

    <figure markdown="span">
      ![Pregunta ¿También debes declarar por SII? con las opciones Solo TicketBAI y TicketBAI + SII](assets/ticketbai-2.png)
      <figcaption>Si no sabes qué elegir, el recuadro azul resume cuándo suele aplicar el SII.</figcaption>
    </figure>

4. Revisa el resumen y haz clic en **Confirmar**.

    <figure markdown="span">
      ![Resumen de confirmación con Álava, TicketBAI · Hacienda Foral de Álava y SII nacional y TicketBAI](assets/ticketbai-3.png)
      <figcaption>Resumen de confirmación: territorio, Hacienda Foral y sistema fiscal que se va a activar.</figcaption>
    </figure>

5. Con eso, TicketBAI ya queda activado. Se abre su configuración: espera unos segundos a que aparezca el certificado digital, completa los detalles y haz clic en **Guardar**. Si haces clic en **Cancelar**, TicketBAI sigue activo y puedes completar los detalles más tarde.

## Detalles Operativos

<figure markdown="span">
  ![Pestaña TicketBAI de Configuración Fiscal con el territorio, el envío automático, el certificado digital y el panel Estado](assets/ticketbai-4.png)
  <figcaption>Pestaña TicketBAI: el territorio, el envío automático y el certificado digital. A la derecha, el panel Estado.</figcaption>
</figure>

Con TicketBAI activo, **[Impuestos > Configuración Fiscal](https://app.etendo.ai/fiscal-config){target="_blank"}** muestra la pestaña **TicketBAI** y, si además tienes el SII, la pestaña **SII**. A la derecha, el panel **Estado** te confirma qué sistemas tienes activos.

- **Territorio** — el territorio foral que elegiste al activarlo.
- **Facturación** — el interruptor **Envío automático al completar factura**. Actívalo para que cada factura se envíe a la Hacienda Foral en el momento en que la confirmas. Si lo dejas desactivado, Etendo la envía en el siguiente envío automático o cuando la envíes tú a mano ([ver abajo](#como-se-envian-tus-facturas)).
- **Certificado digital** — el certificado con el que Etendo firma tus facturas y se identifica ante la Hacienda Foral. Muestra hasta cuándo es válido y un botón **Reemplazar** para cambiarlo cuando venza. Etendo te avisa 60 días antes de que venza. Es el mismo que ves en la pestaña **SII** y en la sección **Certificado digital** de la ventana [Organización](../../sistema/configuracion/como-gestionar-tu-organizacion/como-gestionar-tu-organizacion.md#certificado-digital).

## Antes de Facturar: Completa la Clave de tus Impuestos

<figure markdown="span" class="figura-derecha">
  ![Ventana Completar configuración SIF del impuesto con el campo TBAI - Clave de Régimen Especial de IVA y sus opciones](assets/ticketbai-5.png)
  <figcaption>Si a un impuesto le falta su clave, la completas desde la propia factura.</figcaption>
</figure>

TicketBAI necesita saber cómo se declara cada impuesto que usas en tus facturas. Eso se indica con la **TBAI - Clave de Régimen Especial de IVA** de cada impuesto. Para una venta habitual es *01 - Operación de régimen general*. Si tu asesor te indica otra, usa la que te diga. Si el impuesto es exento o no sujeto, además tienes que completar **TBAI - Causa de Exención** o **TBAI - Causa de No Sujeción**.

Puedes completarla de dos formas:

- **Todos los impuestos a la vez, al activar TicketBAI** — en **[Impuestos > Impuesto](https://app.etendo.ai/tax){target="_blank"}**, abre cada impuesto que usas en tus ventas y elige su clave (ver [Tipos de Impuestos y sus Porcentajes](../tipos-de-impuestos-y-sus-porcentajes/tipos-de-impuestos-y-sus-porcentajes.md#campos-del-registro-impuesto)).
- **A medida que los usas** — si una línea de la factura tiene un impuesto sin clave, ves un aviso ⚠ junto al impuesto. Haz clic en el aviso, elige la clave en la ventana **Completar configuración SIF del impuesto** (SIF: Sistema de Información Fiscal) y haz clic en **Guardar**. La clave se aplica a todas las facturas que usen ese impuesto.

!!! warning "Con TicketBAI, el aviso ⚠ no impide confirmar la factura"
    Si confirmas una factura con un impuesto al que le falta la clave o la causa de exención, Etendo la confirma igual, pero la Hacienda Foral la rechaza al recibirla (por ejemplo, con un error de esquema XSD en **Motivo error**). Completa el aviso ⚠ antes de confirmar. Si ya se rechazó, sigue los pasos de [Si Hacienda rechaza una factura o da error](#si-hacienda-rechaza-una-factura-o-da-error).

## Cómo se Envían tus Facturas

<figure markdown="span" class="figura-derecha">
  ![Vista rápida de una factura con el botón Enviar a SII y TicketBAI y los estados SII y TicketBAI](assets/ticketbai-6.png)
  <figcaption>En la vista rápida ves el estado de la factura en cada sistema y, mientras esté pendiente, el botón para enviarla.</figcaption>
</figure>

Etendo envía tus facturas de venta completadas a la Hacienda Foral de tres formas:

- **Al confirmar la factura** — si tienes activado **Envío automático al completar factura**. Si ese envío falla, la factura igual queda completada, con el estado **Error**.
- **De forma automática, dos veces al día** — a las 12:00 y a las 00:00 hora peninsular española (13:00 y 01:00 en horario de verano), Etendo envía todas las facturas completadas que todavía no se enviaron.
- **A mano, si necesitas enviarla antes** — en la lista de [facturas de venta](../../comercial/ventas/gestionar-tus-facturas-de-venta/gestionar-tus-facturas-de-venta.md), haz clic en la factura para abrir su vista rápida. Haz clic en **Enviar a TicketBAI** y después en **Enviar**. Si también tienes el SII, el botón se llama **Enviar a SII y TicketBAI** y envía la factura a los dos sistemas a la vez.

!!! info "En Vizcaya, también las facturas de compra"
    Si tu territorio es **Vizcaya**, Etendo también envía tus facturas de compra a la Hacienda Foral (Batuz). Tienen su propio botón, **Enviar a Batuz**, y su propio estado.

El resultado se ve en el **Estado TicketBAI** de la vista rápida, en la columna **Estado TicketBAI** de la lista de facturas y en el [Monitor Fiscal](../monitor-fiscal/monitor-fiscal.md#pestana-ticketbai).

!!! info "Si tienes SII y TicketBAI, cada sistema va por separado"
    Una factura puede quedar aceptada en TicketBAI y dar error en el SII, o al revés. En ese caso, el botón de la vista rápida solo ofrece volver a enviarla al sistema que falló, por ejemplo **Enviar a SII**.

### Qué Significa Cada Estado

| Estado | Qué significa | Qué tienes que hacer |
|---|---|---|
| <span class="estado-sif estado-sif--neutral">Pendiente</span> | La factura todavía no se envió. | Nada: Etendo la envía en el próximo envío automático. Si necesitas enviarla antes, usa **Enviar a TicketBAI**. |
| <span class="estado-sif estado-sif--ok">Aceptado</span> | La Hacienda Foral recibió la factura. Puede traer algún aviso en **Motivo error**. | Nada, salvo que el aviso te pida revisar algo ([ver abajo](#avisos-en-facturas-aceptadas)). |
| <span class="estado-sif estado-sif--error">Rechazado</span> | La Hacienda Foral no aceptó la factura, así que no quedó registrada. | Reactívala, corrige la causa y vuelve a enviarla ([ver abajo](#si-hacienda-rechaza-una-factura-o-da-error)). |
| <span class="estado-sif estado-sif--error">Error</span> | Etendo no pudo enviar la factura, por ejemplo por un problema del certificado. | Corrige la causa y vuelve a enviarla ([ver abajo](#si-hacienda-rechaza-una-factura-o-da-error)). |
| <span class="estado-sif estado-sif--neutral">No aplica</span> | La factura no se tiene que enviar a TicketBAI, por ejemplo porque es anterior a la fecha en que activaste el sistema. | Nada. |

### Si Hacienda Rechaza una Factura o Da Error

!!! warning "Una factura aceptada no se puede reactivar"
    Cuando la Hacienda Foral acepta una factura, Etendo ya no te deja reactivarla para cambiarla: cualquier corrección se hace con una factura rectificativa ([ver abajo](#corregir-una-factura-con-una-rectificativa)). Además, con TicketBAI activo no puedes anular ninguna factura, se haya enviado o no.

Una factura rechazada o con error no quedó registrada en la Hacienda Foral, así que puedes corregirla y volver a enviarla:

1. Revisa el **Motivo error** de la factura en el [Monitor Fiscal](../monitor-fiscal/monitor-fiscal.md#pestana-ticketbai) para saber qué tienes que corregir.
2. Si el problema está en la factura, ábrela y, en el menú **⋮**, elige **Reactivar**. Corrige el dato y haz clic en **Confirmar**. Si el problema está en los datos del cliente, corrígelo en su ficha de [contacto](../../comercial/contactos/gestionar-tus-contactos/gestionar-tus-contactos.md). Si es el certificado, reemplázalo en Configuración Fiscal.
3. Vuelve a enviar la factura con **Enviar a TicketBAI** desde su vista rápida en la lista de facturas, o espera al próximo envío automático.

La rectificativa no sirve para estas facturas: es solo para corregir facturas que la Hacienda Foral ya aceptó.

### Avisos en Facturas Aceptadas

Algunas facturas aparecen como **Aceptado** pero con un aviso en **Motivo error**. La factura ya está registrada en la Hacienda Foral, así que no tienes que volver a enviarla. Los avisos más comunes son:

- **Error en verificación de firma** — la Hacienda Foral no pudo verificar la firma de la factura. No la reenvíes. Si se repite en muchas facturas, revisa que tu certificado digital sea válido o consulta con soporte.
- **Fecha de recepción muy posterior a la fecha de expedición** — la factura llegó a la Hacienda Foral más de 24 horas después de emitirla. Si fue algo puntual, no tienes que hacer nada. Si te pasa a menudo, activa **Envío automático al completar factura** para que cada factura se envíe al confirmarla.
- **Posible error de encadenamiento** — suele aparecer cuando la factura anterior fue rechazada. Revisa que la factura anterior esté aceptada.

Si necesitas más detalle sobre un aviso o un error, consulta la [guía de corrección de errores de TicketBAI](https://web.araba.eus/documents/d/araba/guia-correcion-de-errores-pdf){target="_blank"} de la Hacienda Foral de Álava. Si no sabes cómo resolverlo, consúltalo con tu asesor o con soporte.

### Corregir una Factura con una Rectificativa

Cuando corriges una factura enviada a TicketBAI, la [factura rectificativa](../../comercial/ventas/crear-una-factura-rectificativa/crear-una-factura-rectificativa.md) tiene que indicar por qué la rectificas. Elige el motivo en el campo **Código de Factura Rectificativa** de su pestaña **SIF**. Al crear la rectificativa, lo eliges en el paso **SIF** (Sistema de Información Fiscal). Sin este código, la rectificativa no se puede confirmar:

| Código | Cuándo se usa |
|---|---|
| **R1 - Error fundado en derecho** | Corriges un error de la factura, por ejemplo un tipo de IVA mal aplicado. |
| **R2 - Art. 80.3 de la Ley del IVA** | Tu cliente está en concurso de acreedores. |
| **R3 - Art. 80.4 de la Ley del IVA** | Tu cliente no te pagó y la deuda se considera incobrable. |
| **R4 - Resto** | Cualquier otro caso, por ejemplo una devolución o un descuento posterior. |
| **R5 - Facturas simplificadas** | La factura que rectificas es una factura simplificada. |

Si tienes dudas sobre qué código usar, consúltalo con tu asesor.

!!! warning "Envía primero la factura original"
    Etendo no envía una rectificativa si la factura que rectifica todavía no se envió, y muestra el mensaje *"Debe enviar la Factura Rectificada primero"*. Envía la factura original y después la rectificativa.

!!! info "Si configuras las secuencias de documentos"
    Para enviar rectificativas a TicketBAI, el prefijo de la secuencia del documento tiene que tener como máximo 20 caracteres, y solo puede contener letras mayúsculas sin tilde (sin I, O, Y, W ni Ñ), números y guion medio. Si no cumple estas reglas, Etendo muestra un error al confirmar la rectificativa.

!!! tip "Si necesitas cambiar de sistema"
    El menú **⋮** de Configuración Fiscal tiene la opción **Cambiar SIF** (SIF: Sistema de Información Fiscal). Ten en cuenta que TicketBAI solo se puede dejar cuando termina la obligación foral. Si lo que pasa es que ahora estás obligado al SII, no cambies de sistema: usa **Añadir SII** en el mismo menú. Ver [Añadir el SII a TicketBAI](../como-activar-tu-sistema-fiscal/como-activar-tu-sistema-fiscal.md#anadir-el-sii-a-ticketbai).

## Artículos Relacionados

- [Cómo Activar tu Sistema Fiscal](../como-activar-tu-sistema-fiscal/como-activar-tu-sistema-fiscal.md)
- [Monitor Fiscal](../monitor-fiscal/monitor-fiscal.md)
- [SII](../sii/sii.md)

---
Esta obra está bajo la licencia :material-creative-commons: :fontawesome-brands-creative-commons-by: :fontawesome-brands-creative-commons-sa: [CC BY-SA 2.5 ES](https://creativecommons.org/licenses/by-sa/2.5/es/){target="_blank"} de [Futit Services S.L](https://etendo.ai){target="_blank"}.
