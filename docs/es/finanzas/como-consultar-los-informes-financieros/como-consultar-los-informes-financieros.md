---
title: Cómo consultar los informes financieros
status: beta
description: >-
    Consulta en Etendo la cuenta de pérdidas y ganancias, el balance de situación,
    el balance de sumas y saldos, el libro mayor y el diario de asientos, filtra
    sus datos al momento y baja hasta el asiento y el documento de cada importe.
tags:
    - Informes
    - Pérdidas y ganancias
    - Balance de situación
    - Balance de sumas y saldos
    - Libro mayor
    - Diario de asientos
    - Finanzas
    - Etendo
features: [dynamic-reports, dynamic-balance-reports]
---

# Cómo consultar los informes financieros

--8<-- "overrides/snippets/funcionalidad-beta.md"

En **Finanzas > Informes** tienes los informes contables de tu empresa. Al abrir uno, ya muestra los datos desde el primer día de tu ejercicio hasta hoy. Los cambios que haces en el panel **Personalizar informe** se aplican al momento, sin tener que volver a generarlo.

Este artículo usa **Pérdidas y ganancias** como ejemplo. **Balance de situación**, **Balance de sumas y saldos**, **Libro mayor** y **Diario de asientos** funcionan igual, con las diferencias que verás al final.

## Abrir un informe

<figure markdown="span">
  ![Informe Pérdidas y ganancias con el panel Personalizar informe a la izquierda, los indicadores Ingresos, Gastos, Resultado del ejercicio y Margen, y la tabla por epígrafes](assets/como-consultar-los-informes-financieros-1.png)
  <figcaption>Informe Pérdidas y ganancias del ejercicio en curso.</figcaption>
</figure>

1. En el menú lateral, dentro de **Finanzas**, haz clic en **[Informes](https://app.etendo.ai/report-viewer?category=finance){target="_blank"}**.
2. Haz clic en el informe que quieres consultar, por ejemplo **Pérdidas y ganancias**.

Arriba ves el **Período** del informe y, en **Pérdidas y ganancias**, cuatro indicadores: **Ingresos**, **Gastos**, **Resultado del ejercicio** y **Margen**. Pasa el ratón por el icono ⓘ de cada uno para ver cómo se calcula. Debajo está la tabla con cada epígrafe y sus cuentas.

## Personalizar el informe

Usa el panel **Personalizar informe**, a la izquierda. Para ocultarlo y ganar espacio, haz clic en la flecha de su esquina.

- **Periodo** — cambia la **Fecha de Inicio** y la **Fecha de Fin**, o usa los atajos **Mes**, **Trimestre** y **Año**. En **Ejercicio** puedes elegir otro año.
- **Filtros** — limita el informe a un **Contacto** o a un **Producto**.
- **Agrupación** — en **Nivel de cuenta** eliges hasta qué detalle ves las cuentas: **Epígrafe**, **Cuenta**, **Subcuenta** o **Desglose**. **Expandir todo** y **Contraer todo** abren o cierran todas las filas. En **Desglosar cuentas por** puedes ver cada cuenta separada por **Contacto** o por **Producto**.
- **Comparación** — en **Columnas** ves el **Total** o lo separas **Por mes** o **Por trimestre**. En **Comparar con**, elige **Mismo período del año anterior** o **Período anterior**.

Para quitar lo que hayas cambiado, haz clic en **Limpiar filtros**.

## Ver de dónde sale un importe

<figure markdown="span">
  ![Panel lateral de la subcuenta 70000000 Ventas de mercaderías con Saldo inicial, Debe, Haber, Saldo final y la lista de movimientos con su fecha](assets/como-consultar-los-informes-financieros-2.png)
  <figcaption>Movimientos de una subcuenta, abiertos desde el informe.</figcaption>
</figure>

1. Haz clic en la flecha de una cuenta, y de las que aparecen debajo, hasta llegar a la subcuenta.
2. Haz clic en el nombre de una subcuenta. Se abre un panel con su **Saldo inicial**, **Debe**, **Haber**, **Saldo final** y **Movimiento del período**, y la lista de movimientos. Usa **Buscar líneas** para encontrar uno, o haz clic en **Abrir mayor completo** para ver la cuenta en el **Libro mayor**.
3. Haz clic en la fecha de un movimiento para ver el asiento completo.
4. Haz clic en **Abrir documento** para ir a la factura, el cobro o el documento que lo generó.

## Descargar el informe

Arriba a la derecha tienes **PDF**, **Excel** y **CSV** para descargar el informe en el formato que necesites.

## Qué cambia en cada informe

| Informe | Qué muestra | Diferencias en el panel |
|:--------|:------------|:------------------------|
| **Pérdidas y ganancias** | Ingresos, gastos y resultado del período. | — |
| **Balance de situación** | Activo, pasivo y patrimonio neto a una fecha. | Solo eliges la **Fecha de Fin**, con atajos como **Hoy** o **Fin del último mes**. **Nivel de cuenta** suma **Masa** y **Grupo**. Compara con la **Misma fecha del año anterior** o el **Cierre del ejercicio anterior**. |
| **Balance de sumas y saldos** | Debe, haber y saldo de cada cuenta en el período. | Filtra también por rango de cuentas, **Proyecto** y **Centro de costos**. Tiene **Opciones** para los asientos de apertura y cierre y para mostrar solo las cuentas con valor. Indica si el informe cuadra. |
| **Libro mayor** | Los movimientos de cada cuenta con su saldo. | Filtra por rango de cuentas o por **Cuentas** concretas, **Proyecto** y **Centro de costos**. Tiene **Agrupar por** y **Opciones** para incluir los asientos de apertura y cierre, incluir las cuentas sin movimientos y mostrar las dimensiones contables. No tiene comparación. |
| **Diario de asientos** | Todos los asientos del período, uno detrás de otro. | Filtra también por rango de asientos y por **Tipo** (facturas, cobros, pagos, amortizaciones, asientos manuales y otros). **Agrupar por** **Día**, **Mes** o **Tipo**, y ordena por fecha o por número de asiento. No tiene comparación. |

!!! info "Para tu asesor"
    - **Pérdidas y ganancias** y **Balance de situación** siguen el modelo de cuentas anuales: los epígrafes (por ejemplo, *P.G.1 - 1. Importe neto de la cifra de negocios*) agrupan las cuentas del plan contable.
    - **Ingresos** suma las cuentas del grupo 7 y **Gastos** las del grupo 6.

## Artículos Relacionados

- [Gestionar tu plan de cuentas](../gestionar-tu-plan-de-cuentas/gestionar-tu-plan-de-cuentas.md)
- [Cómo revisar los documentos no contabilizados](../como-revisar-los-documentos-no-contabilizados/como-revisar-los-documentos-no-contabilizados.md)
- [Glosario de Finanzas](../glosario-de-finanzas/glosario-de-finanzas.md)

---
Esta obra está bajo la licencia :material-creative-commons: :fontawesome-brands-creative-commons-by: :fontawesome-brands-creative-commons-sa: [CC BY-SA 2.5 ES](https://creativecommons.org/licenses/by-sa/2.5/es/){target="_blank"} de [Futit Services S.L](https://etendo.software){target="_blank"}.
