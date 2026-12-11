---
title: VERI*FACTU
description: Activa VERI*FACTU en Etendo para que tus facturas se registren y se envíen a Hacienda de forma automática, y revisa sus detalles operativos.
tags:
    - Impuestos
    - Fiscalidad
    - VERI*FACTU
    - Etendo
    - Cómo hacer
---

# VERI\*FACTU

Con **VERI\*FACTU**, cada factura que emites en Etendo queda registrada y llega a Hacienda sola, sin que tengas que enviarla tú. Es la alternativa al SII si no estás obligado a él y tu domicilio fiscal está en **España / Baleares** o **Canarias (IGIC)**. Si tu domicilio fiscal está en **Ceuta / Melilla (IPSI)**, es la única opción: [te explicamos por qué](../como-activar-tu-sistema-fiscal/como-activar-tu-sistema-fiscal.md).

!!! tip "¿No sabes qué sistema te corresponde?"
    Este artículo asume que ya sabes que VERI\*FACTU es tu sistema fiscal. Si todavía no lo activaste, empieza por [Cómo Activar tu Sistema Fiscal](../como-activar-tu-sistema-fiscal/como-activar-tu-sistema-fiscal.md), que te guía según tu territorio.

!!! info "Para tu asesor"
    VERI\*FACTU es el sistema de verificación de facturas de la AEAT. Por cada factura, Etendo genera un registro de alta con su huella (*hash*) y un código QR. Después remite esos registros a la AEAT de forma automática y continuada.

## Cuándo Elegir VERI\*FACTU

Si **no estás obligado al SII**, el asistente de Configuración Fiscal te deja elegir entre VERI\*FACTU y el SII voluntario. [Revisa cuándo es obligatorio el SII](../sii/sii.md#cuando-aplica-el-sii).

<figure markdown="span">
  ![Comparación entre VERI*FACTU y SII voluntario en el asistente](assets/verifactu-1.png)
  <figcaption>Si no estás obligado al SII, el asistente te deja elegir entre SII voluntario y VERI*FACTU.</figcaption>
</figure>

- **VERI\*FACTU** es la opción más sencilla: Etendo envía tus facturas a Hacienda por ti, de forma automática.
- **SII voluntario** te pide más trabajo a cambio de algunas ventajas:

    - Tienes que enviar tus facturas a Hacienda en un plazo general de 4 días.
    - Lo solicitas con el modelo 036, la declaración con la que comunicas a Hacienda tus datos y tus obligaciones fiscales.
    - Ya no tienes que presentar el modelo 347, la declaración anual de tus operaciones con clientes y proveedores, ni el modelo 390, el resumen anual del IVA.

!!! warning "Son excluyentes"
    Si te acoges al SII, ya sea de forma obligatoria o voluntaria, quedas fuera del ámbito de VERI\*FACTU: son [excluyentes](../como-activar-tu-sistema-fiscal/como-activar-tu-sistema-fiscal.md).

## Cómo Activarlo

1. Ve a **[Impuestos > Configuración Fiscal](https://app.etendo.ai/fiscal-config){target="_blank"}**.
2. Selecciona tu territorio: **España / Baleares**, **Canarias (IGIC)** o **Ceuta / Melilla (IPSI)**, y haz clic en **Continuar**.
3. Si elegiste **España / Baleares** o **Canarias (IGIC)**, el asistente pregunta si estás obligado al SII. Elige **No, no estoy obligado al SII**, después **VERI\*FACTU**, y haz clic en **Continuar**.

    Si elegiste **Ceuta / Melilla (IPSI)**, el asistente no pregunta nada y pasa directo al resumen.
4. Revisa el resumen y haz clic en **Confirmar**.

    <figure markdown="span">
      ![Confirmación con sistema fiscal VERI*FACTU](assets/verifactu-2.png)
      <figcaption>Resumen de confirmación: territorio España / Baleares, Hacienda Régimen general · AEAT y sistema de verificación de facturas.</figcaption>
    </figure>

5. Con eso, VERI\*FACTU ya queda activado. Se abre su configuración: completa los detalles y haz clic en **Guardar**. Si haces clic en **Cancelar**, VERI\*FACTU sigue activo y puedes completar los detalles más tarde.

## Detalles Operativos

<figure markdown="span">
  ![Sección VERI*FACTU de Configuración Fiscal con el impuesto de aplicación, el certificado digital y el panel Estado](assets/verifactu-3.png)
  <figcaption>Con VERI*FACTU activo, ves el impuesto de aplicación y el certificado digital. A la derecha, el panel Estado confirma que el sistema está activo.</figcaption>
</figure>

Con VERI\*FACTU activo, **[Impuestos > Configuración Fiscal](https://app.etendo.ai/fiscal-config){target="_blank"}** muestra la sección **VERI\*FACTU** y, a la derecha, el panel **Estado**. Si ya subiste el certificado digital, aquí no tienes que completar nada más. Antes de tu primera factura, revisa la clave de tus impuestos ([ver abajo](#antes-de-facturar-completa-la-clave-de-tus-impuestos)):

- **Impuesto de aplicación** — el impuesto que se aplica a tus facturas, por ejemplo `IVA`. Se completa solo al confirmar el sistema y no se puede cambiar desde aquí.
- **Certificado digital** — el certificado con el que Etendo se identifica ante Hacienda al enviar tus registros. Muestra hasta cuándo es válido y un botón **Reemplazar** para cambiarlo cuando venza. Sin certificado, ningún envío llega a Hacienda: cada factura termina en estado **Inválido** después de 3 intentos. Es el mismo que ves en la sección **Certificado digital** de la ventana [Organización](../../sistema/configuracion/como-gestionar-tu-organizacion/como-gestionar-tu-organizacion.md#certificado-digital).

El panel **Estado** te confirma que VERI\*FACTU está activo y resume el territorio fiscal, la Hacienda, la validez del certificado y la fecha de activación.

Para saber qué facturas aceptó Hacienda y cuáles tienen algún problema, revisa el [Monitor Fiscal](../monitor-fiscal/monitor-fiscal.md#verifactu). Si quieres conocer el resto de la pantalla, consulta [Después de activarlo](../como-activar-tu-sistema-fiscal/como-activar-tu-sistema-fiscal.md#despues-de-activarlo).

## Antes de Facturar: Completa la Clave de tus Impuestos

<figure markdown="span">
  ![Ventana Completar configuración SIF del impuesto con el campo Verifactu - Régimen Especial IVA](assets/verifactu-4.png)
  <figcaption>Si a un impuesto le falta su clave, la completas desde la propia factura. Se aplica a todas las facturas que usen ese impuesto.</figcaption>
</figure>

Para enviar tus facturas, VERI\*FACTU necesita saber cómo se declara cada impuesto que usas en ellas. Eso se indica con la clave de régimen especial de cada impuesto, que depende de tu territorio:

- **España / Baleares:** **Verifactu - Régimen Especial IVA**.
- **Canarias (IGIC):** **Verifactu - Régimen Especial IGIC**.
- **Ceuta / Melilla (IPSI):** **Verifactu - Régimen Especial IPSI**.

Para una venta habitual, la clave es *01 - Operación de régimen general*. Si tu asesor te indica otra, usa la que te diga. Si el impuesto es exento o no sujeto, además tienes que completar **Verifactu - Causa de Exención** o **Verifactu - Causa No Sujeción**.

Puedes completar la clave de dos formas:

- **Todos los impuestos a la vez, al activar VERI\*FACTU** — en **[Impuestos > Impuesto](https://app.etendo.ai/tax){target="_blank"}**, abre cada impuesto que usas en tus ventas y elige su clave. Así no te encuentras ningún aviso al facturar.
- **A medida que los usas** — si una línea de la factura tiene un impuesto sin clave, ves un aviso ⚠ junto al impuesto. Haz clic en el aviso, elige la clave en la ventana **Completar configuración SIF del impuesto** (SIF: Sistema de Información Fiscal) y haz clic en **Guardar**. Si el impuesto es exento, la misma ventana te pide también la causa de exención. Lo que guardes se aplica a todas las facturas que usan ese impuesto.

!!! warning "Sin la clave, la factura no se puede confirmar"
    Si confirmas una factura con un impuesto sin clave, Etendo muestra un mensaje que te pide completarla (con IVA, *"Complete el campo de Clave Régimen Especial IVA para el impuesto…"*). La factura se queda en borrador y aparece como **Inválido** en la lista de facturas y en el Monitor Fiscal. Completa la clave desde el aviso ⚠ de la línea y vuelve a confirmar la factura: Etendo la envía en el siguiente ciclo. Los pedidos de venta también validan estas claves.

## Cómo se Envían tus Facturas

<figure markdown="span">
  ![Lista de facturas de venta con la columna Estado VERI*FACTU](assets/verifactu-5.png)
  <figcaption>En la lista de facturas de venta, la columna Estado VERI*FACTU te dice en qué punto está cada factura.</figcaption>
</figure>

Etendo envía las facturas de venta que confirmas después de activar VERI\*FACTU. Las anteriores no se envían y en la columna **Estado VERI\*FACTU** muestran un guion (—). Las facturas de compra y las emitidas con otro sistema de facturación no se envían nunca.

No tienes que enviar nada a mano. Así funciona:

1. Cuando confirmas una factura de venta, Etendo genera su registro de facturación, el resumen de la factura que exige Hacienda, y la deja pendiente de envío.
2. Etendo envía a Hacienda las facturas pendientes de forma automática, en ciclos. Normalmente cada ciclo dura 60 segundos, pero Hacienda puede pedir en cada respuesta que se espere más. Si acabas de activar VERI\*FACTU, la primera factura puede tardar hasta 5 minutos en enviarse.
3. Hacienda responde y la factura cambia de estado. Lo ves en la columna **Estado VERI\*FACTU** de la lista de [facturas de venta](../../comercial/ventas/gestionar-tus-facturas-de-venta/gestionar-tus-facturas-de-venta.md) y en el [Monitor Fiscal](../monitor-fiscal/monitor-fiscal.md#verifactu).

!!! warning "Una factura confirmada ya no se puede modificar ni anular"
    Al confirmarla, la factura ya forma parte de tu registro de facturación. Con VERI\*FACTU no se puede anular. Si detectas un error después, corrígelo con una [factura rectificativa](../../comercial/ventas/crear-una-factura-rectificativa/crear-una-factura-rectificativa.md). Al crearla, en el paso **SIF** (Sistema de Información Fiscal) tienes que elegir un código de rectificativa, de R1 a R5.

### Qué Significa Cada Estado

| Estado | Qué significa | Qué tienes que hacer |
|---|---|---|
| <span class="estado-sif estado-sif--neutral">Pendiente</span> | La factura todavía no se envió. Los borradores también aparecen como Pendiente, pero no se envían hasta que los confirmes. | Nada: Etendo la envía en el próximo ciclo. Las pendientes no aparecen en el Monitor Fiscal, solo en la columna **Estado VERI\*FACTU** de la lista de facturas. |
| <span class="estado-sif estado-sif--ok">Aceptado</span> | Hacienda aceptó la factura. | Nada. |
| <span class="estado-sif estado-sif--aviso">Parcialmente aceptado</span> | Hacienda aceptó la factura, pero con un aviso. | Revisa el aviso en el Monitor Fiscal. Cuando lo corrijas, márcala como subsanación para que Etendo la vuelva a enviar ([ver abajo](#si-hay-un-problema-con-el-envio)). Si no entiendes el aviso, consúltalo con tu asesor. |
| <span class="estado-sif estado-sif--error">Rechazado</span> | La factura llegó a Hacienda, pero Hacienda no la aceptó. | Revisa el motivo en el Monitor Fiscal y corrige la factura con una [factura rectificativa](../../comercial/ventas/crear-una-factura-rectificativa/crear-una-factura-rectificativa.md). |
| <span class="estado-sif estado-sif--error">Inválido</span> | La factura no llegó a Hacienda: Etendo no pudo generar su registro (por ejemplo, porque falta una clave) o no pudo enviarla después de 3 intentos. | Cuando el problema esté resuelto, vuelve a enviarla desde el Monitor Fiscal ([ver abajo](#si-hay-un-problema-con-el-envio)). |

### Si Hay un Problema con el Envío

Si Etendo no consigue enviar una factura, por ejemplo porque Hacienda no responde, lo intenta hasta 3 veces en total. Si sigue sin poder enviarla, la pasa al estado **Inválido**. Si no puede generar el registro de la factura, por ejemplo porque falta una clave, la pasa a **Inválido** de inmediato, sin reintentos. En los dos casos, la deja en la pestaña **Con problemas** del [Monitor Fiscal](../monitor-fiscal/monitor-fiscal.md#verifactu).

Para que Etendo vuelva a enviar una factura **Inválido** o **Parcialmente aceptado**:

1. Revisa el **Motivo error** de la factura en el Monitor Fiscal. Si la causa está en tus datos, corrígela. Si fue un problema de conexión, espera a que se resuelva.
2. Selecciona la factura con la casilla de la izquierda.
3. Haz clic en **Resolver Error** y elige la opción que corresponde:
    - Para una factura **Inválido**, **Corregir factura**.
    - Para una factura **Parcialmente aceptado**, **Marcar como subsanación**.

    Etendo la vuelve a enviar en el siguiente ciclo.

Selecciona facturas de un solo tipo a la vez: si mezclas **Inválido** con **Parcialmente aceptado**, o incluyes alguna **Rechazado**, el botón se desactiva. Con una factura **Rechazado**, **Resolver Error** solo muestra información: ya llegó a Hacienda y no se puede volver a enviar. La única forma de corregirla es con una [factura rectificativa](../../comercial/ventas/crear-una-factura-rectificativa/crear-una-factura-rectificativa.md).

!!! tip "Si necesitas cambiar de sistema"
    Si más adelante pasas a estar obligado al SII, puedes cambiar de sistema desde el menú **⋮** de Configuración Fiscal. Etendo no te deja cambiar mientras tengas facturas confirmadas pendientes de envío. Ten en cuenta también que, cuando VERI\*FACTU sea obligatorio, tendrás que mantenerlo hasta el 31 de diciembre del año en curso. Ver [Cambiar de sistema fiscal](../como-activar-tu-sistema-fiscal/como-activar-tu-sistema-fiscal.md#cambiar-de-sistema-fiscal).

## Artículos Relacionados

- [Cómo Activar tu Sistema Fiscal](../como-activar-tu-sistema-fiscal/como-activar-tu-sistema-fiscal.md)
- [Monitor Fiscal](../monitor-fiscal/monitor-fiscal.md)
- [Glosario de Impuestos](../glosario-de-impuestos/glosario-de-impuestos.md)

---
Esta obra está bajo la licencia :material-creative-commons: :fontawesome-brands-creative-commons-by: :fontawesome-brands-creative-commons-sa: [CC BY-SA 2.5 ES](https://creativecommons.org/licenses/by-sa/2.5/es/){target="_blank"} de [Futit Services S.L](https://etendo.ai){target="_blank"}.
