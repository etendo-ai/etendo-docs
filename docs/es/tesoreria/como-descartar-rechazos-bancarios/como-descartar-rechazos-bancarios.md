---
title: Cómo descartar los rechazos bancarios
description: >-
    Excluye de la conciliación las transferencias que tu banco rechazó y
    devolvió, para que la salida y su devolución dejen de quedar pendientes.
status: beta
tags:
    - Tesorería
    - Conciliación Bancaria
    - Beta
    - Etendo
---

# Cómo descartar los rechazos bancarios

Cuando tu banco rechaza una transferencia que enviaste, el extracto trae dos movimientos por el mismo importe: la salida y su devolución, con un concepto como *Retrocesión* o *Devolución*. Ninguno de los dos tiene un documento con el que conciliarlo, así que quedarían pendientes para siempre. Etendo detecta esas parejas y te propone **descartarlas**: las dos líneas salen de la conciliación sin generar asiento.

!!! warning "Función en beta"
    Los rechazos bancarios están en **beta**: la función puede cambiar y es posible que todavía no esté disponible en tu cuenta. Si no ves la sección **Posibles rechazos bancarios** al abrir el **Automatch**, tu cuenta aún no la tiene activa.

**Antes de empezar**, ten en cuenta que Etendo solo busca rechazos en las cuentas **conectadas con tu banco**. En una cuenta sin conexión, cuyos extractos importas desde un archivo, los rechazos quedan pendientes y los resuelves a mano. Consulta [Conectar, desconectar, archivar, desarchivar o eliminar una cuenta](../como-conectar-desconectar-desactivar-o-eliminar-una-cuenta-bancaria/como-conectar-desconectar-desactivar-o-eliminar-una-cuenta-bancaria.md).

## Cuándo Etendo propone un rechazo

Etendo propone una pareja de salida y rechazo cuando se cumplen estas condiciones:

- Los dos movimientos tienen el **mismo importe** y **signo contrario**: uno sale y el otro entra.
- El rechazo llega **el mismo día o hasta 60 días después** de la salida.
- Hay al menos un indicio de que es un rechazo: el concepto del banco lo dice (*Retrocesión*, *Devolución*, *Rechazo*, *Impagado*…), los dos movimientos son de la misma contraparte o el pago se hizo desde Etendo.

Nunca propone una salida que ya tiene un pago registrado en Etendo, para no dejar una factura pagada sin su movimiento. Tampoco detecta los rechazos con comisiones o importes que no coinciden exactamente: esos quedan pendientes como cualquier otro movimiento.

## Excluir rechazos desde el Automatch

<figure markdown="span">
  ![Ventana Conciliación automática sugerida con dos secciones: arriba, Posibles rechazos bancarios, con un par marcado con Confianza alta, otro sin marcar con la etiqueta Revisar y 2 salidas posibles, y el botón Excluir de la conciliación (1); debajo, en verde, Líneas del extracto bancario, con una línea Con sugerencia y su operación del sistema](assets/como-descartar-rechazos-bancarios-1.png)
  <figcaption>Los posibles rechazos aparecen arriba, en su propia sección. Debajo, en verde, siguen las coincidencias para conciliar.</figcaption>
</figure>

1. Ve a **[Tesorería > Cuentas](https://app.etendo.ai/financial-account){target="_blank"}**, abre la cuenta y entra en la pestaña **Conciliación**.
2. Haz clic en **Automatch**. Si Etendo encuentra parejas, se muestran arriba, en la sección **Posibles rechazos bancarios**, con la salida a la izquierda (**Movimiento original**) y la devolución a la derecha (**Rechazo**). El contador **Posibles rechazos** del resumen indica cuántas hay. Debajo, en verde, la sección **Líneas del extracto bancario** muestra como siempre las líneas que sí tienen una operación con la que conciliarse.
3. Revisa cada pareja según su etiqueta:
    - **Confianza alta** — hay indicios claros de que es un rechazo, por ejemplo porque el concepto del banco lo indica y no hay otra salida posible. Viene marcada.
    - **Revisar** — hay dudas, normalmente porque hay **2 salidas posibles** del mismo importe. Viene sin marcar para que decidas tú. Si aparece un porcentaje con el icono de IA, es la probabilidad que estima la IA de que esa salida sea la pareja del rechazo.
4. Marca las parejas que quieras descartar y desmarca las que no. Para comparar las salidas posibles antes de decidir, haz clic en **Revisar en el panel** (ver la sección siguiente).
5. Haz clic en **Excluir de la conciliación**. El botón indica entre paréntesis cuántas parejas vas a excluir.

Etendo descarta siempre la pareja completa, nunca una línea suelta. Cada sección tiene su propio botón: excluir los rechazos no concilia las líneas de la sección verde, que siguen en la ventana para que las concilies con **Conciliar seleccionadas** (ver [Conciliar o desconciliar movimientos contra documentos](../como-conciliar-o-desconciliar-movimientos-contra-documentos/como-conciliar-o-desconciliar-movimientos-contra-documentos.md)).

## Revisar un rechazo en el panel

<figure markdown="span">
  ![Pestaña Conciliación filtrada por Posibles rechazos: a la izquierda las salidas candidatas con la etiqueta Posible salida original y su porcentaje de IA, a la derecha el rechazo con Confianza baja y 2 salidas posibles, y al pie el Efecto neto del par en +0,00 € con los botones No es un rechazo y Descartar par](assets/como-descartar-rechazos-bancarios-2.png)
  <figcaption>En el panel eliges con qué salida emparejar el rechazo y compruebas que el efecto neto es cero.</figcaption>
</figure>

Cuando un rechazo tiene varias salidas posibles, el panel te deja elegir la correcta:

1. En la pestaña **Conciliación**, elige **Posibles rechazos** en el desplegable de estados, o haz clic en **Revisar en el panel** desde el Automatch.
2. A la izquierda, bajo **Salidas**, selecciona la salida que crees que el banco rechazó. Cada una lleva la etiqueta **Posible salida original** y, si la hay, la probabilidad de la IA.
3. A la derecha, bajo **Rechazos**, selecciona la devolución. El aviso de la parte superior explica la confianza de la pareja.
4. Revisa el resumen del pie: **Rechazo seleccionado**, **Salida seleccionada** y **Efecto neto del par**, que debe quedar en **+0,00 €**.
5. Elige qué hacer:
    - **Descartar par** — las dos líneas salen de la conciliación.
    - **No es un rechazo** — oculta la sugerencia, pero las dos líneas siguen pendientes. Etendo no guarda esta decisión: la pareja vuelve a sugerirse la próxima vez que ejecutes el Automatch.

## Qué pasa con las líneas descartadas

- No se concilian ni generan asiento contable.
- Dejan de aparecer como pendientes de conciliar y no se sugieren en el Automatch.
- No vuelven a importarse cuando la cuenta se sincroniza con el banco: Etendo las reconoce y las mantiene descartadas.
- El saldo de la cuenta no cambia: la salida y su rechazo se compensan.

## Restaurar un par descartado

<figure markdown="span">
  ![Pestaña Conciliación filtrada por Descartadas: la salida descartada a la izquierda, su rechazo a la derecha, el aviso con la fecha del descarte y el botón Restaurar par](assets/como-descartar-rechazos-bancarios-3.png)
  <figcaption>Desde el filtro Descartadas ves cada par excluido y puedes devolverlo a pendientes.</figcaption>
</figure>

Si descartaste una pareja por error:

1. En la pestaña **Conciliación**, elige **Descartadas** en el desplegable de estados.
2. Selecciona la salida. A la derecha aparece el rechazo con el que se descartó, y el aviso superior indica la fecha del descarte.
3. Haz clic en **Restaurar par**. Las dos líneas vuelven a pendientes y puedes conciliarlas o volver a descartarlas.

---

## Artículos Relacionados

- [¿Qué es la conciliación bancaria en Etendo?](../que-es-la-conciliacion-bancaria-en-etendo/que-es-la-conciliacion-bancaria-en-etendo.md)
- [Conciliar o desconciliar movimientos contra documentos](../como-conciliar-o-desconciliar-movimientos-contra-documentos/como-conciliar-o-desconciliar-movimientos-contra-documentos.md)
- [Configurar reglas de matcheo](../como-configurar-reglas-para-automatizar-la-conciliacion-bancaria/como-configurar-reglas-para-automatizar-la-conciliacion-bancaria.md)

---
Esta obra está bajo la licencia :material-creative-commons: :fontawesome-brands-creative-commons-by: :fontawesome-brands-creative-commons-sa: [CC BY-SA 2.5 ES](https://creativecommons.org/licenses/by-sa/2.5/es/){target="_blank"} de [Futit Services S.L](https://etendo.software){target="_blank"}.
