---
title: Modelos Fiscales
description: Activa los modelos 303, 349 y 390, crea tus declaraciones y sigue en un solo listado cuáles tienes pendientes, presentadas o con incidencias.
tags:
    - Impuestos
    - Fiscalidad
    - Modelos Fiscales
    - Etendo
    - Gestión
features: [fiscal-model-390]
---

# Modelos Fiscales

En **[Impuestos > Modelos Fiscales](https://app.etendo.ai/fiscal-models){target="_blank"}** preparas las declaraciones de impuestos que presentas a la Agencia Tributaria (AEAT): Etendo calcula sus casillas con tus facturas, te avisa de lo que falta y guarda el justificante de cada presentación. Este artículo explica lo que tienen en común todos los modelos: cómo activarlos, cómo crear una declaración y cómo leer el listado. Lo propio de cada modelo está en su artículo:

| Modelo | Para qué sirve | Periodicidad |
| --- | --- | --- |
| [Modelo 303](../modelo-303/modelo-303.md) | Autoliquidación del IVA: lo que pagas o te devuelven en cada período | Mensual o trimestral |
| [Modelo 349](../modelo-349/modelo-349.md) | Declaración informativa de tus operaciones con empresas de otros países de la Unión Europea | Mensual o trimestral |
| [Modelo 390](../modelo-390/modelo-390.md) *(beta)* | Resumen anual de todas tus autoliquidaciones de IVA del ejercicio | Anual |

!!! info "Solo modelos de la AEAT"
    Modelos Fiscales prepara los modelos de la AEAT, que corresponden al territorio común. Los modelos de las Haciendas Forales de Navarra, Álava, Vizcaya y Guipúzcoa no están disponibles: si presentas tus declaraciones ante una Hacienda Foral, tienes que prepararlas fuera de Etendo.

Los tres artículos siguen el mismo caso, una distribuidora de productos lácteos, desde que crea la declaración hasta que la presenta: el 303 del cuarto trimestre de 2026, el 349 del segundo trimestre y el 390 del ejercicio. Las capturas de este artículo son de esa misma empresa.

## Antes de Empezar: Activar los Modelos

<figure markdown="span">
  ![Panel Catálogo de modelos con los modelos 303, 349 y 390 activos y sus periodicidades](assets/modelos-fiscales-1.png)
  <figcaption>El Catálogo de modelos muestra cada modelo con las periodicidades que admite y un interruptor para activarlo.</figcaption>
</figure>

Para crear declaraciones de un modelo, primero tienes que activarlo en el **[Catálogo de modelos](../glosario-de-impuestos/glosario-de-impuestos.md#catalogo-de-modelos)**. Solo lo haces una vez:

1. Haz clic en **Catálogo de modelos**, arriba a la derecha. El botón indica entre paréntesis cuántos modelos tienes activos.
2. Activa el interruptor del modelo que necesitas. El cambio se guarda al momento.

Mientras no tengas ningún modelo activo, la ventana muestra el aviso *"No hay modelos activos. Configúralos desde el Catálogo de modelos."*

Activar un modelo también hace aparecer en la ventana [Organización](../../sistema/configuracion/como-gestionar-tu-organizacion/como-gestionar-tu-organizacion.md#secciones-fiscales) las secciones que ese modelo necesita:

- **Modelo 303** — **Certificado digital** y **Actividades del IAE**.
- **Modelo 390** — **Certificado digital**, **Actividades del IAE** y **Representante legal / Modelo 390**.
- **Modelo 349** — no añade ninguna sección a Organización, pero muestra la opción **Correctiva del 349** en las facturas rectificativas.

Si más adelante desactivas un modelo, esas secciones se ocultan, pero los datos que guardaste en ellas se conservan.

!!! warning "Modelo 390 con el SII activo"
    Si tu organización envía sus facturas por SII, al activar el Modelo 390 Etendo te avisa: *"Esta organización tiene el SII activo. Las entidades acogidas al SII no están obligadas a presentar el Modelo 390. ¿Desea activarlo igualmente?"*. El aviso no te impide activarlo. Consulta con tu asesor si tienes que presentarlo.

## Crear una Declaración

<figure markdown="span">
  ![Ventana Nueva declaración con el selector Modelo abierto y los modelos 303, 349 y 390 activos](assets/modelos-fiscales-2.png)
  <figcaption>El selector Modelo solo ofrece los modelos que tienes activos en el Catálogo de modelos.</figcaption>
</figure>

1. Haz clic en **+ Nueva declaración**.
2. Elige el **Modelo**. Solo aparecen los que tienes activos.
3. Elige el **Año**.
4. En el 303 y el 349, elige la **Frecuencia**, **Trimestral** o **Mensual**, y después el **Período**: un trimestre (T1 a T4) o un mes (01 a 12). Los períodos que ya tienen una declaración llevan un punto. El 390 no tiene frecuencia ni período, porque declara el ejercicio completo.
5. Comprueba la línea del pie, por ejemplo *"Se creará como Modelo 303 · T1 2026"*, y haz clic en **Crear declaración**.

La declaración se crea en estado **Borrador**, ya calculada con tus facturas, y se abre su detalle para que la revises.

Cada período admite un solo borrador a la vez:

- **Si el período ya tiene un borrador**, no puedes elegirlo. Al pasar el ratón, Etendo te recuerda que lo completes o lo elimines antes de crear otro.
- **Si el período ya tiene una declaración presentada**, sí puedes crear otra. En el 303 será una autoliquidación rectificativa, y Etendo te recuerda que marques **Autoliquidación rectificativa** en la nueva declaración. Ver [Cómo crear una rectificativa](../modelo-303/modelo-303.md#como-crear-una-autoliquidacion-rectificativa). En el 349 se crea directamente como **Sustitutiva**. Ver [Presentar una declaración sustitutiva](../modelo-349/modelo-349.md#presentar-una-declaracion-sustitutiva).
- **En el 390**, solo puede haber una declaración ordinaria por ejercicio. Si ya existe, Etendo lo indica y te ofrece **Abrir declaración**.

## El Listado de Declaraciones

<figure markdown="span">
  ![Listado de Modelos Fiscales con los indicadores Por vencer, Pendientes e Incidencias, los filtros y las declaraciones 303, 349 y 390 de 2026 presentadas sin acuse](assets/modelos-fiscales-3.png)
  <figcaption>El listado reúne todas tus declaraciones, de cualquier modelo, con su estado, su resultado y sus incidencias.</figcaption>
</figure>

### Indicadores

Los tres indicadores de arriba te dicen qué requiere tu atención. Haz clic en uno para ver solo esas declaraciones, y otra vez para quitar el filtro.

- **Por vencer** — declaraciones cuyo plazo de presentación termina esta semana.
- **Pendientes** — declaraciones que todavía no has presentado.
- **Incidencias** — declaraciones con algún aviso que tienes que revisar.

### Filtros y Orden

Encima de la lista puedes filtrar por año (**Todos los años**), por modelo (**Todos los modelos**) y por estado (**Todos los estados**). Con el botón de orden, a la derecha, ordenas la lista por **Modelo**, **Año**, **Período** o **Estado**.

### Columnas

- **Modelo** — el número del modelo y el año.
- **Período** — el mes (01 a 12), el trimestre (T1 a T4) o **Anual**.
- **Tipo** — **Ordinaria**, **Rectificativa** o **Sustitutiva**. Ver [Tipos de declaración](#tipos-de-declaracion).
- **Estado** — **Borrador** o **Presentado**. Una declaración presentada indica debajo cómo se registró la presentación, por ejemplo *Sin acuse*.
- **Resultado** — en el 303 y el 390, el importe y si es **A ingresar**, **A compensar/devolver** o **Resultado positivo**; *Sin resultado* hasta que calculas. En el 349, el total de las operaciones del período, o *Sin operadores* si no hay ninguna.
- **Rectificaciones** — en el 349, el importe que rectifica períodos anteriores. Si pasas el ratón por el icono ⓘ, ves qué períodos corrige.
- **Incidencias** — cuántos avisos tiene la declaración, separados en bloqueantes (rojo) y advertencias (amarillo), o *Sin incidencias*.
- **Última actualización** — la fecha del último cambio.

Haz clic en una fila para abrir el detalle de la declaración. Al pasar el ratón por una fila aparecen sus acciones:

- **Editar** y **Eliminar**, en las declaraciones en **Borrador**.
- **Reactivar**, en las declaraciones **Presentadas**: después de que lo confirmes, la devuelve a **Borrador** para que puedas editarla de nuevo. No se puede reactivar si ya existe otra declaración para ese período, por ejemplo su rectificativa o su sustitutiva.

## Estados de una Declaración

| Estado | Qué significa | Qué puedes hacer |
| --- | --- | --- |
| **Borrador** | La declaración está en preparación. | Calcular, cambiar los datos que admiten cambios, guardar, generar el fichero y presentarla. También puedes eliminarla. |
| **Presentado** | Registraste la presentación en Etendo, o Etendo la presentó directamente a la AEAT. Debajo se indica cómo, por ejemplo *Sin acuse*. | Consultarla y subir el justificante si todavía no lo hiciste. Todo lo demás queda en solo lectura. Si necesitas corregirla, usa **Reactivar** en el listado. |

## Tipos de Declaración

- **Ordinaria** — la primera declaración de un período.
- **Rectificativa** — solo en el 303. Corrige una autoliquidación ya presentada del mismo período. La creas como una declaración nueva de ese período, que llega con **Autoliquidación rectificativa** ya marcada en el bloque **Resultado**. Ver [Modelo 303](../modelo-303/modelo-303.md#como-crear-una-autoliquidacion-rectificativa).
- **Sustitutiva** — en el 349 y el 390. Reemplaza por completo una declaración ya presentada. En el 349, al crear una declaración nueva de un período ya presentado, Etendo la crea directamente con el **Tipo** **Sustitutiva** (en el detalle, la ordinaria se llama **Normal**); en el 390 la creas con **Crear declaración sustitutiva** desde el 390 presentado. En los dos casos escribes el **Identificador declaración anterior**, el número de 13 dígitos del justificante de la declaración que sustituyes.

## Acciones del Detalle

Todas las declaraciones comparten estas acciones en la parte de arriba del detalle:

- **Cancelar** — vuelve al listado.
- **Calcular** — recalcula las casillas con las facturas del período. Cada modelo tiene sus reglas sobre qué facturas entran: consúltalas en su artículo.
- **Generar fichero** — descarga el fichero en el formato oficial de la AEAT, para presentarlo tú en su Sede electrónica.
- **Guardar** — guarda los datos que cambiaste a mano. Si intentas salir de la declaración sin guardar, Etendo te pregunta si quieres **Guardar y salir** o **Descartar y salir**.
- **Registrar/Presentar** (en el 349, **Registrar presentación**) — registra en Etendo una presentación que hiciste fuera, con o sin justificante. En el 303 y el 390 también puedes elegir **Presentación directa AEAT**: Etendo envía la declaración a la AEAT con tu certificado digital y guarda el acuse.

Una vez presentada, la declaración solo muestra **Cancelar** y, en el 390, **Crear declaración sustitutiva**. El justificante lo ves y lo subes en la pestaña **Justificante**, que solo admite archivos PDF.

## Artículos Relacionados

- [Modelo 303](../modelo-303/modelo-303.md)
- [Modelo 349](../modelo-349/modelo-349.md)
- [Modelo 390](../modelo-390/modelo-390.md)

---
Esta obra está bajo la licencia :material-creative-commons: :fontawesome-brands-creative-commons-by: :fontawesome-brands-creative-commons-sa: [CC BY-SA 2.5 ES](https://creativecommons.org/licenses/by-sa/2.5/es/){target="_blank"} de [Futit Services S.L](https://etendo.ai){target="_blank"}.
