---
title: Conectar, desconectar, archivar, desarchivar o eliminar una cuenta
description: >-
    Conecta una cuenta con tu banco y elige desde qué fecha se importan sus
    extractos, o desconéctala, archívala o elimínala cuando ya no la uses.
tags:
    - Cuentas
    - Tesorería
    - Bancos
    - Etendo
features: [psd2-statement-import-settings, psd2-sync-refresh]
---

# Conectar, desconectar, archivar, desarchivar o eliminar una cuenta

Una vez que tienes una cuenta creada en **Cuentas**, puedes conectarla con tu banco para recibir sus movimientos automáticamente, desconectarla, dejar de usarla sin perder su historial o eliminarla.

Todas las acciones de esta página están en el menú de la cuenta: ve a **[Tesorería > Cuentas](https://app.etendo.ai/financial-account){target="_blank"}**, pasa el cursor sobre la fila de la cuenta y haz clic en el icono **⋮** de la derecha. Las opciones dependen del tipo de cuenta y de si está conectada.

![Menú ⋮ de una cuenta sin conexión con las opciones Abrir cuenta, Editar cuenta, Nuevo movimiento, Transferir fondos, Conectar banco, Archivar cuenta y Eliminar cuenta](assets/como-conectar-desconectar-desactivar-o-eliminar-una-cuenta-bancaria-1.png)

## Conectar una cuenta con tu banco

Aplica a cuentas de tipo **Banco** o **Tarjeta** que están **Sin conexión**. Una **Caja** no se conecta con ningún banco: sus movimientos se registran a mano.

1. Haz clic en el enlace **Conectar banco** que aparece bajo el nombre de la cuenta, o elige **Conectar banco** en su menú **⋮**. También lo tienes en **Editar cuenta**, en la sección **Conexión bancaria**.
2. Etendo muestra el aviso **Conectando con tu banco…** y abre una ventana aparte, **Conectar Cuenta**.
3. En **Elige tu banco**, busca tu banco por su nombre y selecciónalo.
4. Completa la autenticación con tu banco. La ventana se cierra sola al terminar.

Cuando la conexión está activa, la cuenta muestra en el listado **Sincronizado hace…** con el tiempo transcurrido desde la última sincronización. Mientras esté conectada, sus extractos llegan desde tu banco, y también puedes traerlos cuando quieras con **Sincronizar movimientos bancarios**: está en su menú **⋮**, en el icono que aparece en la fila al pasar el cursor y en **Editar cuenta**, sección **Conexión bancaria**.

Mientras una cuenta se sincroniza, no puedes volver a sincronizarla hasta que termine. Bajo su nombre aparece **Trayendo extractos…** y, arriba del listado, el aviso **Trayendo extractos de** seguido del nombre de la cuenta: *Puedes seguir trabajando; te avisaremos cuando termine.* El icono de la fila y la opción del menú **⋮** quedan deshabilitados con el texto **Trayendo extractos, por favor espera…**, igual que **Desconectar banco** y **Borrar conexión bancaria**; en **Editar cuenta**, el botón pasa a **Trayendo extractos…**. Al terminar, Etendo muestra el resultado y puedes volver a sincronizar.

![Menú ⋮ de una cuenta conectada, con el estado Sincronizado hace 12 horas y las opciones Abrir cuenta, Editar cuenta, Nuevo movimiento, Transferir fondos, Sincronizar movimientos bancarios, Desconectar banco, Borrar conexión bancaria, Archivar cuenta y Eliminar cuenta](assets/como-conectar-desconectar-desactivar-o-eliminar-una-cuenta-bancaria-2.png)

!!! tip "Comprueba que tus extractos están al día"
    **Sincronizado hace…**, bajo el nombre de la cuenta, indica cuándo se trajeron los últimos extractos; pasa el cursor por encima para ver la fecha y la hora exactas. El mismo dato aparece en **Editar cuenta**, sección **Conexión bancaria** (**Última sincronización**), junto con los días que faltan para que expire la autorización de tu banco. Si la fecha deja de avanzar o la autorización está a punto de caducar, haz clic en **Re-autorizar** para no interrumpir la sincronización. Las cuentas sin conexión no muestran este dato.

## Traer los movimientos del momento (beta)

!!! experimental "Funcionalidad en beta"
    Esta función está en **beta** y todavía no está activada en todas las cuentas.

Tu banco actualiza los movimientos de una cuenta conectada una vez al día. Con esta función, cuando haces clic en **Sincronizar movimientos bancarios**, Etendo le pide primero al banco los movimientos de ese momento. Así, un cobro o un pago que acabas de hacer aparece el mismo día y puedes conciliarlo sin esperar a la actualización diaria.

Al terminar, Etendo te muestra uno de estos mensajes:

| Mensaje | Qué significa |
|:--------|:--------------|
| **Se importaron X movimientos nuevos.** | El banco tenía movimientos nuevos y ya están en la cuenta. |
| **El banco todavía no ha informado movimientos nuevos. Vuelve a sincronizar en unos minutos.** | El banco aún no tiene el movimiento que esperas. |
| **La actualización con el banco está en proceso. Vuelve a sincronizar en unos minutos.** | El banco sigue respondiendo. Lo nuevo llegará en la siguiente sincronización. |
| **Se ha consultado al banco hace un momento. Puedes volver a sincronizar en N minutos.** | Ya consultaste al banco hace poco. Los bancos solo permiten una consulta cada 15 o 20 minutos. |

En todos los casos, Etendo importa lo que el banco ya tenía disponible. Si la autorización de tu banco ha caducado, Etendo te avisa para que vuelvas a conectarlo con **Re-autorizar**.

Ten en cuenta que:

- Solo se importan movimientos confirmados por el banco. Los pendientes llegarán cuando el banco los confirme.
- En algunos bancos, como Santander, BBVA, Bankinter o ING, un movimiento puede tardar 2 o 3 días en aparecer como confirmado. Depende del banco, no de Etendo.
- La actualización diaria automática sigue funcionando igual.
- Si sincronizas varias veces, no se duplican los movimientos.

## Elegir desde qué fecha se importan los extractos (beta)

!!! experimental "Funcionalidad en beta"
    Elegir la fecha de importación y la agrupación de los extractos está en **beta** y todavía no está activado en todas las cuentas. Si no ves estos campos en la sección **Conexión bancaria**, tu cuenta aún no lo tiene.

Para que la primera sincronización no traiga todo el historial que guarda tu banco, puedes indicar desde qué fecha se importan los movimientos y cómo se agrupan en extractos. Etendo te pide estos datos al conectar la cuenta, y después puedes consultarlos y cambiarlos en **Editar cuenta**, sección **Conexión bancaria**. Las cuentas que ya estaban conectadas tienen unos valores por defecto que también puedes cambiar ahí.

![Sección Conexión bancaria de Editar cuenta con el estado Conectada, el botón Sincronizar movimientos bancarios, los campos Importar desde, Importar hasta y Agrupación de extractos, y el aviso de que la autorización bancaria expira en 49 días](assets/como-conectar-desconectar-desactivar-o-eliminar-una-cuenta-bancaria-5.png)

- **Importar desde** *(obligatorio)*: solo se importan los movimientos a partir de esta fecha. Al conectar, Etendo propone el primer día del mes en curso. Debajo del campo verás cuántos días de historial entrega como máximo tu banco, por ejemplo 365.
- **Importar hasta**: déjalo vacío para que cada sincronización siga trayendo los movimientos nuevos.
- **Agrupación de extractos** *(obligatorio)*: cómo se reparten los movimientos en extractos.
    - **Diaria**: las sincronizaciones de un mismo día se suman al mismo extracto.
    - **Semanal**: las sincronizaciones de una misma semana, de lunes a domingo, se suman al mismo extracto.
    - **Mensual**: las sincronizaciones de un mismo mes se suman al mismo extracto.
    - **Por extracto**: cada sincronización crea un extracto nuevo.

Si cambias algo en **Editar cuenta**, haz clic en **Guardar cambios**. Ten en cuenta que:

- La primera sincronización trae en un único extracto todos los movimientos desde **Importar desde** hasta hoy. La agrupación se aplica a las sincronizaciones siguientes.
- Cambiar la agrupación no modifica los extractos que ya se importaron, solo los nuevos.
- Si eliges una fecha futura en **Importar desde**, no se importa ningún movimiento hasta esa fecha.
- Si la sincronización trajo extractos que no querías, puedes borrarlos aunque la cuenta siga conectada, siempre que no tengan líneas conciliadas. Etendo no los vuelve a traer en las siguientes sincronizaciones. Consulta [Borrar un extracto o un movimiento](../como-borrar-transacciones-del-extracto-bancario/como-borrar-transacciones-del-extracto-bancario.md).

## Desconectar una cuenta de tu banco

Aplica solo a cuentas conectadas. Al desconectar se detiene la sincronización automática; la cuenta no se elimina.

1. En el menú **⋮** de la cuenta conectada, selecciona **Desconectar banco**. También está al pie de **Editar cuenta**.
2. Confirma con **Desconectar** en el diálogo **¿Desconectar esta conexión bancaria?**, que avisa de que dejarán de sincronizarse los extractos, pero se conserva el vínculo para poder reconectar más adelante sin perder el historial.

    ![Diálogo ¿Desconectar esta conexión bancaria? con los botones Cancelar y Desconectar](assets/como-conectar-desconectar-desactivar-o-eliminar-una-cuenta-bancaria-3.png)

!!! warning "Desconectar no es lo mismo que Borrar conexión bancaria"
    El menú de una cuenta conectada también ofrece **Borrar conexión bancaria**. Esta opción elimina la conexión con el proveedor bancario de forma permanente: no se puede restaurar y, si vuelves a conectar, se empieza de cero y los movimientos que ya tenías pueden volver a traerse. Si solo quieres pausar la sincronización, usa **Desconectar banco**.

## Archivar una cuenta

Archivar es la forma de **desactivar** una cuenta que ya no usas: deja de aparecer en el listado, pero conserva su historial y puedes recuperarla en cualquier momento.

1. En el menú **⋮** de la cuenta, selecciona **Archivar cuenta**. También tienes el botón **Archivar cuenta** al pie de [Editar cuenta](../como-editar-una-cuenta/como-editar-una-cuenta.md).
2. Confirma con **Archivar** en el diálogo **Archivar cuenta**.

    ![Diálogo Archivar cuenta con el aviso de que la cuenta dejará de aparecer en el listado y los botones Cancelar y Archivar](assets/como-conectar-desconectar-desactivar-o-eliminar-una-cuenta-bancaria-4.png)

La cuenta deja de aparecer en el listado. Para verla, abre el selector **Activa**, encima del listado, y elige **Archivada**.

## Desarchivar una cuenta

1. En el listado de **Cuentas**, abre el selector **Activa** y elige **Archivada**.
2. En el menú **⋮** de la cuenta, selecciona **Desarchivar cuenta**.
3. Confirma con **Desarchivar** en el diálogo **Desarchivar cuenta**. La cuenta vuelve a aparecer en el listado y puedes operar con ella con normalidad.

## Eliminar una cuenta

!!! warning "Acción irreversible"
    A diferencia de **Archivar cuenta**, **Eliminar cuenta** no se puede deshacer. Si no estás seguro, archívala.

1. En el menú **⋮** de la cuenta, selecciona **Eliminar cuenta**.
2. Confirma con **Eliminar** en el diálogo **Eliminar cuenta**: *"¿Seguro que quieres eliminar esta cuenta? Esta acción no se puede deshacer."*

---

## Artículos Relacionados

- [Añadir y configurar un banco, tarjeta o caja](../como-anadir-y-configurar-un-banco-tarjeta-o-caja/como-anadir-y-configurar-un-banco-tarjeta-o-caja.md)
- [Cómo editar una cuenta](../como-editar-una-cuenta/como-editar-una-cuenta.md)
- [Importar o descargar el extracto bancario](../como-importar-o-descargar-el-extracto-bancario/como-importar-o-descargar-el-extracto-bancario.md)

---
Esta obra está bajo la licencia :material-creative-commons: :fontawesome-brands-creative-commons-by: :fontawesome-brands-creative-commons-sa: [CC BY-SA 2.5 ES](https://creativecommons.org/licenses/by-sa/2.5/es/){target="_blank"} de [Futit Services S.L](https://etendo.ai){target="_blank"}.
