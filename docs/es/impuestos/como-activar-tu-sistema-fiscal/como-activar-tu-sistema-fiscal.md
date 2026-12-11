---
title: Cómo Activar tu Sistema Fiscal
description: Elige y activa el sistema fiscal que te corresponde (SII, TicketBAI o VERI*FACTU) con el asistente de Etendo, y cámbialo si tu situación cambia.
tags:
    - Impuestos
    - Fiscalidad
    - Configuración
    - Etendo
    - Cómo hacer
---

# Cómo Activar tu Sistema Fiscal

El **sistema fiscal** es el que envía tus facturas a Hacienda: **SII**, **TicketBAI** o **VERI\*FACTU**, según el territorio en el que opera tu organización. Actívalo antes de empezar a emitir facturas, para que se envíen desde la primera. Etendo incluye un asistente guiado que determina automáticamente qué sistema aplica a partir de tu territorio fiscal y tu volumen de facturación, con una alternativa manual para configurarlo tú mismo.

## Cómo Activar el Sistema Fiscal (Asistente Guiado)

1. Ve a **[Impuestos > Configuración Fiscal](https://app.etendo.ai/fiscal-config){target="_blank"}**.
2. **Paso 1 — Territorio:** selecciona el territorio fiscal en el que opera tu organización.

    <figure markdown="span">
      ![Paso 1 del asistente de Configuración Fiscal, con los territorios agrupados por sistema fiscal](assets/como-activar-tu-sistema-fiscal-1.png)
      <figcaption>Paso 1: los territorios se agrupan según el sistema fiscal que les corresponde: SII para Navarra; TicketBAI o SII + TicketBAI para Álava, Vizcaya y Guipúzcoa; SII o VERI\*FACTU para España / Baleares y Canarias (IGIC). Ceuta / Melilla (IPSI) aparece en este último grupo, pero su única opción es VERI\*FACTU.</figcaption>
    </figure>

3. **Paso 2 — Detalles:** el asistente hace preguntas adicionales según el territorio elegido. Para **España / Baleares** y **Canarias (IGIC)**, primero pregunta si estás obligado al SII:

    <figure markdown="span">
      ![Pregunta sobre la obligatoriedad del SII](assets/como-activar-tu-sistema-fiscal-2.png)
      <figcaption>El SII es obligatorio para Grandes Empresas (más de 6.010.121,04 € de volumen de operaciones en el año anterior), grupos de IVA e inscritos en REDEME.</figcaption>
    </figure>

    Si no estás obligado, el asistente te deja elegir entre **VERI\*FACTU** y **SII voluntario**:

    <figure markdown="span">
      ![Comparación entre VERI*FACTU y SII voluntario](assets/como-activar-tu-sistema-fiscal-3.png)
      <figcaption>VERI\*FACTU: cada factura se registra y se envía a Hacienda al emitirla. SII voluntario: los registros llegan a la AEAT en un plazo de 4 días y te exonera de los modelos 347 y 390.</figcaption>
    </figure>

    Aunque la pantalla diga que con el SII voluntario envías tú los registros, no tienes que enviarlos a mano: Etendo programa un envío automático dos veces al día. Ver [Cómo se envían tus facturas](../sii/sii.md#como-se-envian-tus-facturas).

    !!! warning "Son excluyentes"
        Si te acoges al SII, ya sea de forma obligatoria o voluntaria, quedas fuera del ámbito de VERI\*FACTU.

    Para **Ceuta / Melilla (IPSI)**, el asistente no hace esta pregunta: pasa directo del territorio a confirmar **VERI\*FACTU**, la única opción disponible. El SII es un mecanismo de declaración del IVA, y Ceuta y Melilla no tributan por IVA sino por IPSI, así que el SII no aplica ahí ni de forma obligatoria ni voluntaria.

4. **Paso 3 — Confirmar:** revisa el territorio, la Hacienda y el sistema fiscal resultante antes de continuar.

    <figure markdown="span">
      ![Paso 3 de confirmación con el resumen de la configuración](assets/como-activar-tu-sistema-fiscal-4.png)
      <figcaption>Resumen final: territorio, Hacienda y sistema fiscal que se va a activar.</figcaption>
    </figure>

5. Haz clic en **Confirmar**. En ese momento el sistema fiscal queda activado.
6. Se abre la configuración de tu sistema fiscal. Completa sus detalles operativos (por ejemplo, las autorizaciones AEAT del SII o el envío automático de TicketBAI) y haz clic en **Guardar**. Si haces clic en **Cancelar**, el sistema sigue activo y puedes completar los detalles más tarde. Ver [SII](../sii/sii.md#detalles-operativos), [TicketBAI](../ticketbai/ticketbai.md#detalles-operativos) y [VERI\*FACTU](../verifactu/verifactu.md#detalles-operativos).

!!! tip "Territorios forales"
    Para **Navarra**, el sistema fiscal es siempre **SII** y el asistente salta directo del paso 1 al paso 3 (confirmar), sin preguntas adicionales. Para **Álava, Vizcaya y Guipúzcoa**, el paso 2 pregunta "¿También debes declarar por SII?", con las opciones **Solo TicketBAI** o **TicketBAI + SII**, y el resultado es **TicketBAI**, combinado o no con SII.

!!! info "Si omites el asistente"
    El asistente tiene un botón **Omitir**. Puedes usarlo y facturar sin un sistema fiscal activo, pero esas facturas no se envían a Hacienda: los sistemas fiscales solo envían las facturas creadas después de activarlos.

## Cómo Configurarlo Manualmente

Si prefieres elegir el sistema fiscal tú mismo, sin responder a las preguntas del asistente:

1. En **Configuración Fiscal**, haz clic en **¿Prefieres hacerlo manualmente? Seleccionar sistema fiscal**.
2. Elige el territorio.
3. Elige el sistema fiscal disponible para ese territorio (por ejemplo, para Navarra la única opción es SII).
4. Haz clic en **Continuar** y confirma.

## Después de Activarlo

Una vez confirmado, **[Impuestos > Configuración Fiscal](https://app.etendo.ai/fiscal-config){target="_blank"}** deja de mostrar el asistente y pasa a mostrar la configuración de tu sistema activo. La pantalla tiene:

- **Los detalles operativos** de tu sistema y el **Certificado digital**. Si tienes **SII + TicketBAI**, aparecen en dos pestañas, **SII** y **TicketBAI**. Con cualquier otro sistema, incluido el SII solo, ves directamente su sección. Ver [SII](../sii/sii.md#detalles-operativos), [TicketBAI](../ticketbai/ticketbai.md#detalles-operativos) y [VERI\*FACTU](../verifactu/verifactu.md#detalles-operativos).
- **El panel Estado**, a la derecha: resume el sistema activo en **Producción**, el territorio fiscal, la Hacienda, la validez del certificado y la fecha de activación. En Álava, Vizcaya y Guipúzcoa muestra además la fila **Operativa nacional (SII)**.
- **Guardar**, que solo se habilita cuando cambias algún dato.
- **El menú ⋮**, junto a Guardar, con **Cambiar SIF** (SIF: Sistema de Información Fiscal) para volver a elegir el sistema fiscal (ver [Cambiar de sistema fiscal](#cambiar-de-sistema-fiscal)). Si tienes solo TicketBAI, el menú tiene además **Añadir SII** (ver [Añadir el SII a TicketBAI](#anadir-el-sii-a-ticketbai)).

Con un sistema fiscal configurado, la ventana **Organización** muestra además la sección **Certificado digital** (ver [Cómo gestionar tu organización](../../sistema/configuracion/como-gestionar-tu-organizacion/como-gestionar-tu-organizacion.md#secciones-fiscales)).

!!! info "Sistema fiscal no es lo mismo que modelo fiscal"
    Lo que activas aquí es el sistema por el que envías tus facturas (SII, TicketBAI o VERI\*FACTU). Los modelos de declaración periódica, como el [Modelo 303](../modelo-303/modelo-303.md) o el [Modelo 349](../modelo-349/modelo-349.md), se activan aparte, desde el [Catálogo de modelos](../glosario-de-impuestos/glosario-de-impuestos.md#catalogo-de-modelos) de **Impuestos > Modelos Fiscales**.

## Cambiar de Sistema Fiscal

Si tu situación cambia (por ejemplo, pasas a estar obligado al SII o trasladas tu domicilio fiscal), puedes elegir otro sistema fiscal.

!!! warning "Si usas TicketBAI y pasas a estar obligado al SII"
    No uses **Cambiar SIF**: desactivaría TicketBAI, que no puedes dejar mientras dure la obligación foral. Usa **Añadir SII** (ver [Añadir el SII a TicketBAI](#anadir-el-sii-a-ticketbai)).

Para cambiar de sistema:

1. En **[Impuestos > Configuración Fiscal](https://app.etendo.ai/fiscal-config){target="_blank"}**, haz clic en el menú **⋮** junto a **Guardar** y elige **Cambiar SIF**.
2. Lee la ventana **Cambiar sistema de facturación (SIF)**. Te explica qué pasa con tu sistema actual y te recuerda tus **Obligaciones de permanencia**.

    <figure markdown="span">
      ![Ventana Cambiar sistema de facturación (SIF) con el aviso de Obligaciones de permanencia y los botones Cancelar y Desactivar y cambiar](assets/como-activar-tu-sistema-fiscal-5.png)
      <figcaption>La ventana te recuerda las obligaciones de permanencia del sistema que tienes activo antes de desactivarlo.</figcaption>
    </figure>

3. Haz clic en **Desactivar y cambiar** para continuar, o en **Cancelar** si prefieres revisarlo antes.
4. Elige el nuevo sistema con el asistente, igual que la primera vez.

Al desactivar tu sistema actual, Etendo conserva su configuración como registro si ya enviaste facturas con él. Si todavía no enviaste ninguna, la elimina. También puedes dejar la organización sin ningún sistema activo.

!!! warning "Revisa tus obligaciones de permanencia antes de cambiar"
    Algunos sistemas no se pueden abandonar en cualquier momento. Por ejemplo, si te acogiste al SII de forma voluntaria, tienes que mantenerlo al menos un año natural, y TicketBAI solo se deja cuando termina la obligación foral. Si tienes dudas, consúltalo con tu asesor antes de hacer el cambio.

## Añadir el SII a TicketBAI

Si tu organización está en Álava, Vizcaya o Guipúzcoa, usa TicketBAI y pasa a estar obligada al SII, suma el SII sin dejar TicketBAI:

1. En **[Impuestos > Configuración Fiscal](https://app.etendo.ai/fiscal-config){target="_blank"}**, haz clic en el menú **⋮** junto a **Guardar** y elige **Añadir SII**. Etendo activa el SII en ese momento, sin pasar por el asistente.
2. Se abre la pestaña **SII**. Si Hacienda te concedió una autorización especial de facturación, escribe su número en **Autorizaciones especiales AEAT** y haz clic en **Guardar**. Si no, no tienes que hacer nada más.

A partir de ahí tienes **SII + TicketBAI**, con una pestaña para cada sistema. El panel Estado muestra **SII + TicketBAI activo** y la fila **Operativa nacional (SII)** pasa a **Activa**. **Añadir SII** desaparece del menú ⋮. Ver [SII](../sii/sii.md#detalles-operativos).

## Artículos Relacionados

- [SII](../sii/sii.md)
- [TicketBAI](../ticketbai/ticketbai.md)
- [VERI\*FACTU](../verifactu/verifactu.md)

---
Esta obra está bajo la licencia :material-creative-commons: :fontawesome-brands-creative-commons-by: :fontawesome-brands-creative-commons-sa: [CC BY-SA 2.5 ES](https://creativecommons.org/licenses/by-sa/2.5/es/){target="_blank"} de [Futit Services S.L](https://etendo.ai){target="_blank"}.
