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

Antes de poder facturar, cada organización debe activar el **sistema fiscal** que le corresponde según el territorio en el que opera, ya sea **SII**, **TicketBAI** o **VERI\*FACTU**. Etendo incluye un asistente guiado que determina automáticamente qué sistema aplica a partir de tu territorio fiscal y tu volumen de facturación, con una alternativa manual para configurarlo tú mismo.

## Cómo Activar el Sistema Fiscal (Asistente Guiado)

1. Ve a **[Impuestos > Configuración Fiscal](https://app.etendo.ai/fiscal-config){target="_blank"}**.
2. **Paso 1 — Territorio:** selecciona el territorio fiscal en el que opera tu organización.

    <figure markdown="span">
      ![Paso 1 del asistente de Configuración Fiscal, con los territorios agrupados por sistema fiscal](assets/como-activar-un-modelo-tributario-1.png)
      <figcaption>Paso 1: los territorios se agrupan según el sistema fiscal que les corresponde (SII para Navarra; TicketBAI o SII + TicketBAI para Álava, Vizcaya y Guipúzcoa; SII o VERI*FACTU para España / Baleares y Canarias (IGIC); solo VERI*FACTU para Ceuta / Melilla (IPSI)).</figcaption>
    </figure>

3. **Paso 2 — Detalles:** el asistente hace preguntas adicionales según el territorio elegido. Para **España / Baleares** y **Canarias (IGIC)**, primero pregunta si estás obligado al SII:

    <figure markdown="span">
      ![Pregunta sobre la obligatoriedad del SII](assets/como-activar-un-modelo-tributario-2.png)
      <figcaption>El SII es obligatorio para Grandes Empresas (más de 6.010.121,04 € de volumen de operaciones en el año anterior), grupos de IVA e inscritos en REDEME.</figcaption>
    </figure>

    Si no estás obligado, el asistente te deja elegir entre **VERI\*FACTU** y **SII voluntario**:

    <figure markdown="span">
      ![Comparación entre VERI*FACTU y SII voluntario](assets/como-activar-un-modelo-tributario-3.png)
      <figcaption>VERI*FACTU: tu software genera y remite automáticamente los registros de facturación. SII voluntario: envías tú los registros a la AEAT en un plazo de 4 días y te exonera de los modelos 347 y 390.</figcaption>
    </figure>

    !!! warning "Son excluyentes"
        Si te acoges al SII, ya sea de forma obligatoria o voluntaria, quedas fuera del ámbito de VERI\*FACTU.

    Para **Ceuta / Melilla (IPSI)**, el asistente no hace esta pregunta: pasa directo del territorio a confirmar **VERI\*FACTU**, la única opción disponible. El SII es un mecanismo de declaración del IVA, y Ceuta y Melilla no tributan por IVA sino por IPSI, así que el SII no aplica ahí ni de forma obligatoria ni voluntaria.

4. **Paso 3 — Confirmar:** revisa el territorio, la Hacienda y el sistema fiscal resultante antes de continuar.

    <figure markdown="span">
      ![Paso 3 de confirmación con el resumen de la configuración](assets/como-activar-un-modelo-tributario-4.png)
      <figcaption>Resumen final: territorio, Hacienda y sistema fiscal que se va a activar.</figcaption>
    </figure>

5. Haz clic en **Confirmar**. Se abre la configuración de tu sistema fiscal, donde puedes completar sus detalles operativos (por ejemplo, las autorizaciones AEAT del SII o el envío automático de TicketBAI).
6. Haz clic en **Guardar** para terminar de activarlo. Ver [SII](../sii/sii.md#detalles-operativos), [TicketBAI](../ticketbai/ticketbai.md#detalles-operativos) y [VERI\*FACTU](../verifactu/verifactu.md#detalles-operativos).

!!! tip "Territorios forales"
    Para **Navarra**, el sistema fiscal es siempre **SII** y el asistente salta directo del paso 1 al paso 3 (confirmar), sin preguntas adicionales. Para **Álava, Vizcaya y Guipúzcoa**, el paso 2 pregunta "¿También debes declarar por SII?", con las opciones **Solo TicketBAI** o **TicketBAI + SII**, y el resultado es **TicketBAI**, combinado o no con SII.

## Cómo Configurarlo Manualmente

Si prefieres elegir el sistema fiscal tú mismo, sin responder a las preguntas del asistente:

1. En **Configuración Fiscal**, haz clic en **¿Prefieres hacerlo manualmente? Seleccionar sistema fiscal**.
2. Elige el territorio.
3. Elige el sistema fiscal disponible para ese territorio (por ejemplo, para Navarra la única opción es SII).
4. Haz clic en **Continuar** y confirma.

## Después de Activarlo

Una vez confirmado, **[Impuestos > Configuración Fiscal](https://app.etendo.ai/fiscal-config){target="_blank"}** deja de mostrar el asistente y pasa a mostrar la configuración de tu sistema activo. La pantalla tiene:

- **Una pestaña por sistema** (por ejemplo, **SII** y **TicketBAI**) con sus detalles operativos y el **Certificado digital**. Si solo tienes un sistema, como VERI\*FACTU, ves directamente su sección. Ver [SII](../sii/sii.md#detalles-operativos), [TicketBAI](../ticketbai/ticketbai.md#detalles-operativos) y [VERI\*FACTU](../verifactu/verifactu.md#detalles-operativos).
- **El panel Estado**, a la derecha: resume el sistema activo y si está en **Producción**, el territorio fiscal, la Hacienda, si la operativa nacional (SII) está activa, la validez del certificado y la fecha de activación.
- **Guardar**, que solo se habilita cuando cambias algún dato.
- **Cambiar SIF** (SIF: Sistema de Información Fiscal), en el menú **⋮** junto a Guardar, para volver a elegir el sistema fiscal (ver [Cambiar de sistema fiscal](#cambiar-de-sistema-fiscal)).

Con un sistema fiscal configurado, la ventana **Organización** muestra además la sección **Certificado digital** (ver [Cómo gestionar tu organización](../../sistema/configuracion/como-gestionar-tu-organizacion/como-gestionar-tu-organizacion.md#secciones-fiscales)).

!!! info "Sistema fiscal no es lo mismo que modelo fiscal"
    Lo que activas aquí es el sistema por el que envías tus facturas (SII, TicketBAI o VERI\*FACTU). Los modelos de declaración periódica, como el [Modelo 303](../modelo-303/modelo-303.md) o el [Modelo 349](../modelo-349/modelo-349.md), se activan aparte, desde el [Catálogo de modelos](../glosario-de-impuestos/glosario-de-impuestos.md#catalogo-de-modelos) de **Impuestos > Modelos Fiscales**.

## Cambiar de Sistema Fiscal

Si tu situación cambia (por ejemplo, pasas a estar obligado al SII o trasladas tu domicilio fiscal), puedes elegir otro sistema fiscal:

1. En **[Impuestos > Configuración Fiscal](https://app.etendo.ai/fiscal-config){target="_blank"}**, haz clic en el menú **⋮** junto a **Guardar** y elige **Cambiar SIF**.
2. Lee la ventana **Cambiar sistema de facturación (SIF)**. Te explica qué pasa con tu sistema actual y te recuerda tus **Obligaciones de permanencia**.

    <figure markdown="span">
      ![Ventana Cambiar sistema de facturación (SIF) con el aviso de Obligaciones de permanencia y los botones Cancelar y Desactivar y cambiar](assets/como-activar-un-modelo-tributario-5.png)
      <figcaption>La ventana te recuerda las obligaciones de permanencia del sistema que tienes activo antes de desactivarlo.</figcaption>
    </figure>

3. Haz clic en **Desactivar y cambiar** para continuar, o en **Cancelar** si prefieres revisarlo antes.
4. Elige el nuevo sistema con el asistente, igual que la primera vez.

Al desactivar tu sistema actual, Etendo conserva su configuración como registro si ya enviaste facturas con él. Si todavía no enviaste ninguna, la elimina. También puedes dejar la organización sin ningún sistema activo.

!!! warning "Revisa tus obligaciones de permanencia antes de cambiar"
    Algunos sistemas no se pueden abandonar en cualquier momento. Por ejemplo, si te acogiste al SII de forma voluntaria, tienes que mantenerlo al menos un año natural, y TicketBAI solo se deja cuando termina la obligación foral. Si tienes dudas, consúltalo con tu asesor antes de hacer el cambio.

## Artículos Relacionados

- [SII](../sii/sii.md)
- [TicketBAI](../ticketbai/ticketbai.md)
- [VERI\*FACTU](../verifactu/verifactu.md)

---
Esta obra está bajo la licencia :material-creative-commons: :fontawesome-brands-creative-commons-by: :fontawesome-brands-creative-commons-sa: [CC BY-SA 2.5 ES](https://creativecommons.org/licenses/by-sa/2.5/es/){target="_blank"} de [Futit Services S.L](https://etendo.ai){target="_blank"}.
