---
title: Cómo gestionar la conversión de divisas
status: beta
features: [currency-conversion-v2]
description: >-
    Consulta los tipos de cambio de tus divisas, añade divisas nuevas con
    tu propia tasa y registra, modifica o elimina sus tasas.
tags:
    - Conversión de divisas
    - Tipo de cambio
    - Moneda
    - Configuración
    - Etendo
---

# Cómo gestionar la conversión de divisas

En **Conversión de divisas** ves a cuánto se cambia cada moneda con la de tu empresa. Si trabajas con una moneda que Etendo no actualiza solo, registras tú su tasa para poder emitir y recibir documentos en ella.

<div style="position: relative; width: 100%; aspect-ratio: 16 / 9; margin: 1em 0;">
  <iframe src="https://www.youtube-nocookie.com/embed/fCZFBftq3Gc" title="Cómo gestionar la conversión de divisas en Etendo" style="position: absolute; inset: 0; width: 100%; height: 100%; border: 0;" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture" allowfullscreen loading="lazy"></iframe>
</div>

<!-- TODO: confirmar qué roles pueden crear, modificar y eliminar tasas, y añadir el enlace a Acceso por rol como en Cómo configurar las condiciones de pago. -->

## Consultar tus divisas y sus tasas

<figure markdown="span">
  ![Ventana Conversión de divisas con una fila por divisa: ARS, JPY y PEN con la etiqueta Manual, GBP y USD con la etiqueta Automática, y PEN abierta con una tasa Vigente y otra Histórico](assets/como-gestionar-la-conversion-de-divisas-1.png)
  <figcaption>Cada divisa ocupa una fila; al abrirla ves todas sus tasas.</figcaption>
</figure>

1. En el menú lateral, dentro de **Configuración**, haz clic en **[Conversión de divisas](https://app.etendo.ai/conversion-rates){target="_blank"}**.
2. Revisa la lista. Cada divisa ocupa una fila, y en ella ves:
    - El símbolo, el código y el nombre de la divisa.
    - Una etiqueta con su origen: **Automática** o **Manual** (lo explicamos debajo).
    - A la derecha, la tasa que rige ahora, por ejemplo `1 EUR = 3,9500 S/.`, y desde cuándo rige.
3. Haz clic en una divisa para abrirla y ver todas sus tasas. Cada fila es un periodo, con estas columnas:
    - **Válido desde** y **Válido hasta** — la fecha y la hora en que empieza y termina la tasa. Si la tasa no tiene fin, verás `—`.
    - **1 EUR =** — cuántas unidades de la divisa equivalen a una de tu moneda.
    - **1 [divisa] = EUR** — la conversión al revés, en la misma fila.
    - **Estado** — **Vigente** si es la tasa que rige ahora, o **Histórico** si ya no rige.

Para encontrar una tasa concreta, usa los filtros de la barra superior: **Divisa**, **Periodo** (por defecto, las tasas que empezaron en los últimos 30 días) y **Estado**.

!!! info "Fechas y horas en tu zona horaria"
    Las fechas y horas se muestran en la zona horaria de tu ordenador, que aparece con su nombre junto a ellas.

### Divisas automáticas y manuales

| Origen | Qué divisas | Quién registra la tasa | Qué puedes hacer |
|:-------|:------------|:-----------------------|:-----------------|
| **Automática** | USD y GBP | Etendo, que la descarga cada día | Solo consultarla |
| **Manual** | Cualquier otra divisa que añadas | Tú, desde esta ventana | Registrar tasas nuevas, modificarlas y eliminarlas |

## Añadir una divisa nueva

<figure markdown="span">
  ![Ventana Nueva divisa con la Moneda origen EUR, la Moneda destino ARS, la Tasa 1580, el Válido desde de ahora y el resumen de la tasa que se crea](assets/como-gestionar-la-conversion-de-divisas-2.png){ width=420 }
  <figcaption>Ventana Nueva divisa, completada para empezar a trabajar en ARS.</figcaption>
</figure>

Si un cliente o un proveedor trabaja contigo en una moneda que todavía no tiene tasa, añádela aquí con su primera tasa:

1. Haz clic en **+ Nueva divisa**.
2. **Moneda origen** ya viene con la moneda de tu empresa y no se puede cambiar.
3. Elige la **Moneda destino**. Solo aparecen las divisas que todavía no tienen tasas. USD y GBP no aparecen porque Etendo las descarga solo.
4. Completa **Tasa** *(obligatorio)*: cuántas unidades de la moneda destino equivalen a una de tu moneda. Por ejemplo, `1580` si 1 EUR vale 1.580 ARS.
5. Revisa **Válido desde** *(obligatorio)*: viene con la fecha y la hora actuales. Como es la primera tasa de la divisa, puedes cambiarlo a un momento anterior, pero no a uno futuro.
6. Revisa el resumen con la tasa que se crea. Etendo la guarda en los dos sentidos, de tu moneda a la divisa y de la divisa a tu moneda.
7. Haz clic en **Crear divisa**.

La divisa aparece en la lista con la etiqueta **Manual**, y ya puedes elegirla en tus documentos.

## Registrar una tasa nueva

<figure markdown="span">
  ![Ventana Nueva tasa de PEN con la tasa vigente de 3,95 debajo de las monedas, la Tasa nueva 3,98 y el resumen que indica hasta cuándo rige la tasa anterior](assets/como-gestionar-la-conversion-de-divisas-3.png){ width=420 }
  <figcaption>Al registrar una tasa nueva, el resumen te muestra hasta cuándo rige la anterior.</figcaption>
</figure>

Cuando cambie el tipo de cambio de una divisa manual, registra la tasa nueva. La anterior se cierra sola.

1. En la fila de la divisa, haz clic en **+ Nueva tasa**. Este enlace solo aparece en las divisas manuales.
2. Las monedas ya vienen completadas. Debajo ves la tasa que rige ahora.
3. Completa **Tasa** *(obligatorio)*.
4. Revisa **Válido desde** *(obligatorio)*: viene con la fecha y la hora actuales.
5. Revisa el resumen: verás la tasa que se crea y hasta cuándo queda la tasa anterior.
6. Haz clic en **Crear tasa**.

### Desde cuándo puede empezar una tasa

Las tasas de una divisa se encadenan sin huecos ni solapamientos, siempre hacia adelante. Por eso Etendo aplica estas reglas:

- **No hace falta una fecha de fin.** La tasa nueva queda abierta, y la anterior se cierra sola un minuto antes de que empiece la nueva.
- **Puedes registrar varias tasas el mismo día**, cada una con su hora.
- **Una tasa nueva tiene que empezar después de la que rige ahora.** No puedes registrar una tasa en un periodo que ya tiene otra, ni antes de la primera tasa de la divisa.
- **Nunca en el futuro.** El **Válido desde** no puede ser posterior al momento actual: registra cada tasa cuando empiece a regir.
- **El periodo no se cambia.** Si te equivocaste de fecha, elimina la tasa y crea otra.

Si la fecha choca con otra tasa, el campo se marca en rojo, aparece el mensaje *Ya existe una tasa de conversión para EUR → [divisa] en las fechas indicadas (…). Elija una fecha de inicio posterior al …* y el botón queda desactivado hasta que cambies la fecha. Si la fecha es futura, verás *La fecha y hora de inicio no puede ser posterior al momento actual.*

Por ejemplo, con PEN:

| Qué haces | Qué pasa |
|:----------|:---------|
| Añades PEN con tasa 3,92 desde el 27/11 a las 09:00, una fecha pasada | Se permite porque es la primera tasa. Queda **Vigente**, sin fecha de fin |
| Registras una tasa 3,95 desde el 30/11 a las 15:19 | La de 3,92 queda hasta el 30/11 a las 15:18 y pasa a **Histórico**. La nueva es la **Vigente** |
| Intentas registrar una tasa desde el 26/11 | No se permite: es anterior a la primera tasa de PEN |
| Intentas registrar una tasa desde mañana | No se permite: la fecha no puede ser futura |

## Modificar o eliminar una tasa

<figure markdown="span">
  ![Divisa PEN abierta con la tasa vigente resaltada y, a su derecha, los iconos de lápiz y papelera](assets/como-gestionar-la-conversion-de-divisas-4.png)
  <figcaption>Iconos para modificar y eliminar una tasa manual.</figcaption>
</figure>

Pasa el cursor por una tasa manual, vigente o histórica, y verás el lápiz para modificarla y la papelera para eliminarla. Las tasas de USD y GBP no se pueden modificar ni eliminar.

### Modificar el valor de una tasa

<figure markdown="span">
  ![Ventana Modificar tasa de PEN con la Tasa 3,96, las fechas Válido desde y Válido hasta bloqueadas y el resumen del cambio de 3,9500 a 3,9600](assets/como-gestionar-la-conversion-de-divisas-5.png){ width=420 }
  <figcaption>En Modificar tasa solo puedes cambiar la tasa; las fechas no se tocan.</figcaption>
</figure>

1. Haz clic en el lápiz. Se abre la ventana **Modificar tasa** con las fechas a la vista: solo puedes cambiar la **Tasa**.
2. Escribe la tasa nueva. El resumen te muestra el cambio, por ejemplo `EUR → PEN · 3,9500 → 3,9600`.
3. Haz clic en **Guardar cambios**.
4. En **¿Confirma el cambio de tasa?**, revisa el cambio y el periodo, y haz clic en **Confirmar cambio**. Si prefieres revisarlo otra vez, haz clic en **Volver**: no se guarda nada.

<figure markdown="span">
  ![Diálogo ¿Confirma el cambio de tasa? con el cambio de 3,9500 a 3,9600, el periodo y el aviso sobre los documentos ya creados, y los botones Volver y Confirmar cambio](assets/como-gestionar-la-conversion-de-divisas-6.png){ width=420 }
  <figcaption>Etendo te pide confirmar antes de guardar el cambio.</figcaption>
</figure>

La tasa cambia en los dos sentidos.

!!! warning "Los documentos que ya tienes no cambian"
    El cambio solo se aplica a los documentos en los que elijas la divisa a partir de ahora. Las facturas, pedidos y presupuestos que ya habías creado conservan el tipo de cambio que tomaron, y tu contabilidad sigue usando ese.

### Eliminar una tasa

1. Haz clic en la papelera.
2. Confirma en la ventana **Eliminar tasa**.

La tasa se elimina en los dos sentidos. Si eliminas la tasa vigente, la divisa se queda sin tasa desde su **Válido desde**: la tasa anterior no vuelve a regir. Registra una tasa nueva antes de emitir documentos en esa divisa.

## Qué tasa toman tus documentos

Cuando eliges una divisa en un presupuesto, un pedido o una factura, el documento toma la tasa que rige en su fecha y se la queda guardada. Si ese día hubo varias tasas, toma la última que empezó ese día.

| Documento | Tasas de la divisa | Tasa que toma |
|:----------|:-------------------|:--------------|
| Factura en JPY del 30/11 | 170 desde las 15:04 y 173 desde las 15:06 del 30/11 | 173, la última del día |
| Factura en PEN del 28/11 | 3,92, vigente del 27/11 a las 09:00 al 30/11 a las 15:18 | 3,92 |
| Factura en ARS del 29/11 | ARS no tiene tasa ese día | Ninguna: Etendo te pide la tasa |

Si para esa fecha la divisa no tiene tasa, verás el aviso *No hay tipo de cambio de EUR a [divisa] para el [fecha] (Fecha contable)*. Escribe el tipo de cambio a mano en el documento, como se explica en [Facturar en otra moneda](../../../comercial/ventas/facturar-en-otra-moneda/facturar-en-otra-moneda.md#cambiar-el-tipo-de-cambio-a-mano), o registra antes la tasa en esta ventana.

!!! info "Para tu asesor"
    Etendo registra cada tasa en los dos sentidos: la inversa vale 1 dividido por la tasa y tiene las mismas fechas y horas. El documento guarda el tipo de cambio al elegir la divisa, y su contabilidad usa ese tipo de cambio, no el de esta ventana. Por eso modificar o eliminar una tasa no cambia documentos ya creados. La fecha contable de un documento no tiene hora: cuando ese día hay varias tasas, se usa la última que empezó ese día.

## Artículos Relacionados

- [Facturar en otra moneda](../../../comercial/ventas/facturar-en-otra-moneda/facturar-en-otra-moneda.md) — emite presupuestos, pedidos y facturas en la divisa que has configurado.
- [Cómo gestionar tu organización](../como-gestionar-tu-organizacion/como-gestionar-tu-organizacion.md) — revisa la moneda de tu empresa.
- [Cómo registrar un cobro](../../../tesoreria/como-registrar-un-cobro/como-registrar-un-cobro.md) — cobra en otra moneda y revisa la tasa de conversión del día.

---
Esta obra está bajo la licencia :material-creative-commons: :fontawesome-brands-creative-commons-by: :fontawesome-brands-creative-commons-sa: [CC BY-SA 2.5 ES](https://creativecommons.org/licenses/by-sa/2.5/es/){target="_blank"} de [Futit Services S.L](https://etendo.software){target="_blank"}.
