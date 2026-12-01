---
title: Guía del email para testers beta — Etendo
tags:
  - guia-de-estilo
  - comunicacion
---

# Guía del email para testers beta

Esta guía define cómo se redacta el email con el que se anuncia una funcionalidad nueva al grupo de testers beta. La usa el agente de Comunicación (`egdocs-comunicacion`) y sirve de referencia al equipo de marketing.

El punto de partida es siempre la plantilla `overrides/knowledge-base/plantillas/email-beta.html`. El ejemplo aprobado es `overrides/knowledge-base/plantillas/ejemplo-email-beta-portal-del-cliente.html` (el email del portal del cliente tal como lo envió marketing).

El email terminado es una salida de la conversación, no un archivo del proyecto: se guarda fuera del repositorio (en la carpeta de salidas de la conversación o en `/tmp/email-beta/<slug>/`) y nunca se commitea.

## 1. Objetivo y lector

- **Lector**: un usuario de Etendo que participa en el programa beta y ya tiene la funcionalidad activada. Lleva su propio negocio y no tiene por qué saber nada técnico.
- **Objetivo**: que pruebe la funcionalidad en su próximo uso y nos cuente qué le parece. Todo el email empuja hacia eso.
- **Mensaje**: directo y claro. Una idea principal en el titular, el resto la apoya. El detalle está en la página de ayuda, a la que siempre se enlaza.

## 2. Estructura

Las secciones van en este orden, el mismo de la plantilla. Las marcadas como opcionales se quitan si la documentación no da material para ellas.

| # | Sección | Contenido |
|---|---|---|
| 1 | Barra superior | Imagen fija de marca «etendo.ai · Novedades · Beta» (`{{IMG_BARRA}}`). La aloja marketing. |
| 2 | Imagen de cabecera | Imagen ilustrativa de la funcionalidad (`{{IMG_CABECERA}}`). La diseña y aloja marketing; el agente propone el texto y la idea en la nota de entrega. |
| 3 | Área | Etiqueta en mayúsculas con el tema de la funcionalidad, como lo piensa el usuario (por ejemplo, *Ventas*, *Direcciones*). Si la funcionalidad aparece en varias ventanas, se nombra el tema, no una de las ventanas. |
| 4 | Titular | Una frase con el beneficio principal, hablando del usuario o de sus clientes. Máximo 8 palabras. |
| 5 | Entradilla | De dos a tres frases: qué es y qué gana el usuario. |
| 6 | Gancho y beneficios | Una frase gancho en negrita que termina en dos puntos y de 2 a 4 beneficios con la marca ✓: un título corto en negrita y una frase. |
| 7 | Cómo funciona | Diagrama de 3 a 5 pasos numerados. Si el email pide pruebas concretas a los testers, este bloque se titula **Qué te pedimos** y cada fila es una prueba (de 4 a 6). |
| 8 | Captura de detalle *(opcional)* | Una captura publicada que muestre el momento clave del flujo, con una leyenda de una línea. |
| 9 | Dónde se encuentra | Línea con 📍 y **Lo encontrarás**, con los nombres de la interfaz. |
| 10 | Antes de empezar | Bloque gris con lo que el usuario tiene que saber: limitaciones, condiciones o cambios respecto a lo de antes. De 2 a 4 puntos con •. |
| 11 | Llamada a la acción | Un solo botón principal (con borde, sin relleno), que lleva al artículo de ayuda. El texto del botón dice qué aprende el lector y sobre qué (por ejemplo, «Ver cómo añadir una dirección a un contacto»), y la URL lleva a la sección exacta (`#ancla`) si el artículo es largo. Debajo, *(opcional)* una frase que invite a probarlo y un enlace secundario a otro artículo de la Academy. |
| 12 | Opinión | Bloque oscuro «Estás en la beta: tu opinión decide qué sigue» con el botón **Dar mi opinión** (`{{LINK_OPINION}}`) y la invitación a responder al email. |
| 13 | Pie | Por qué recibe el email y que puede responder si tiene dudas. |

El email solo lo reciben testers que ya tienen la funcionalidad activada. No se avisa de activación progresiva ni se escribe «si ya lo tienes activado» o «puede que todavía no la veas».

## 3. Tono y léxico

- Mismo español neutro que la documentación: tuteo, sin voseo, sin «vosotros» ni «usted», sin nombrar países. Se aplica la tabla **Términos a evitar** de `guia-de-documentacion.md` (sección 3).
- Se puede ser más entusiasta que en un artículo de ayuda, pero sin superlativos vacíos («revolucionario», «increíble») ni promesas que la funcionalidad no cumpla.
- Cada beneficio habla del negocio del lector: «Cobras con menos recordatorios», no «Se muestra el saldo pendiente».
- Frases cortas. Una idea por frase.
- Extensión del cuerpo, sin el pie: entre 200 y 350 palabras. Si el email lleva **Qué te pedimos**, puede pasar algo de 350; se indica en la nota de entrega.
- Todo lo que se afirma tiene que estar en la documentación aprobada o haberlo confirmado el equipo de producto. Lo segundo se lista en la nota de entrega para que se agregue a la documentación.
- Se cuenta lo que el usuario ve y hace en su pantalla. Nada de cómo funcionaba antes por dentro ni de lo que el sistema calcula solo.
- Si el cambio no afecta a lo que el usuario ya tiene (sus documentos se imprimen igual, sus datos siguen ahí), se dice. Si afecta a datos que ya tenía, se cuenta cómo adaptarlos.
- Si producto define el enfoque, se respeta. Un cambio que responde a una normativa que no aplica a todos se presenta por lo que gana el usuario, sin nombrar la normativa.

## 4. Asunto y texto previo

- **Asunto**: el mismo mensaje que el titular o una variante. Máximo 50 caracteres, sin emojis ni mayúsculas enteras.
- **Texto previo** (el texto que se ve junto al asunto en la bandeja de entrada): completa el asunto con el beneficio concreto. Máximo 90 caracteres. Va en el `<div>` oculto del principio de la plantilla.

## 5. Marca

No se cambian los colores ni las tipografías de la plantilla.

| Uso | Color |
|---|---|
| Fondo de la barra, bloque de opinión, círculos de los pasos, titular y texto | `#1b1a1f` |
| Números de los pasos y botón de opinión | `#b8fa50` |
| Etiqueta de área y de sección, botón principal (borde y texto) y enlaces | `#325cff` |
| Texto del bloque de opinión | `#ffffff` y `#d6d9e0` |
| Texto secundario (aviso de beta, frase bajo el botón, pie) | `#4a4852` |
| Leyendas de las capturas | `#6b7280` |
| Fondo exterior, diagrama de pasos y bloque «Antes de empezar» | `#f3f5f9` |
| Borde de las capturas | `#e3e7ec` |

Tipografías: **Plus Jakarta Sans** para el texto y **Space Mono** para las etiquetas en mayúsculas y los números de los pasos, con Arial y Courier como alternativa (la mayoría de clientes de correo muestran la alternativa).

## 6. HTML compatible con clientes de correo

- Maquetación con tablas (`role="presentation"`) y estilos en línea. No hay bloque `<style>`.
- Ancho fijo de 600 px. La barra y la cabecera van a 600 px; las capturas, a 536 px con `width:100%;max-width:536px;height:auto`.
- Nada de JavaScript, formularios, vídeos, fuentes cargadas por `@import` ni `position`.
- Los diagramas se construyen con tablas y bloques de color, como en la plantilla, nunca como imagen generada.
- Todos los enlaces son absolutos (`https://`).
- El archivo se guarda en UTF-8 (los símbolos ✓, 📍 y • se pierden si se guarda en otra codificación).

## 7. Imágenes

Hay dos tipos de imagen:

- **Imágenes de marca** (barra superior y cabecera): las prepara y aloja marketing. En el HTML quedan como marcadores `{{IMG_BARRA}}` y `{{IMG_CABECERA}}`. Para la cabecera, el agente propone en la nota de entrega el texto que debería llevar y qué debería mostrar.
- **Capturas de producto**: solo de la documentación publicada, enlazadas desde `https://help.etendo.ai/`, la misma ruta que tienen en `docs/es/` sin `docs/es`. Ejemplo: `docs/es/comercial/ventas/que-es-el-portal-del-cliente/assets/que-es-el-portal-del-cliente-3.png` se enlaza como `https://help.etendo.ai/comercial/ventas/que-es-el-portal-del-cliente/assets/que-es-el-portal-del-cliente-3.png`.

Para las capturas:

- Antes de entregar, comprobar que cada URL responde 200, por ejemplo con `curl -sI <url> | head -1`.
- Máximo dos capturas (la plantilla prevé una). Todas con `alt` que describa lo que se ve.
- Nunca imágenes incrustadas (`data:`) en la versión para enviar: Gmail y la mayoría de clientes las bloquean. Para revisar el email con las imágenes se usa la vista previa.
- Si se renombra o se mueve una captura en la documentación, los emails ya enviados pierden esa imagen. Las capturas usadas en un email no se renombran.

## 8. Vista previa

La vista previa de archivos de Claude y muchos visores bloquean las imágenes de otros sitios. Para revisar el email, se genera una copia con las capturas incrustadas desde `docs/es/`:

```bash
python3 overrides/knowledge-base/email_preview.py <carpeta>/email-beta.html
```

El script crea `email-beta-vista-previa.html` al lado del original. Esa copia **no se envía**. Las imágenes de marca (`{{IMG_BARRA}}`, `{{IMG_CABECERA}}`) no aparecen en la vista previa hasta que marketing las reemplaza.

Para revisar el email tal como lo verá el lector, se abre en Chrome (por ejemplo, `open -a "Google Chrome" <carpeta>/email-beta.html`).

## 9. Marcadores

Lo que depende de marketing, de la herramienta de envío o de cada destinatario queda como marcador entre llaves dobles, y se lista en la nota de entrega:

- `{{IMG_BARRA}}` — URL alojada de la barra superior de marca.
- `{{IMG_CABECERA}}` — URL alojada de la imagen de cabecera del email.
- `{{LINK_OPINION}}` — enlace al formulario de opinión. Si es personal, lo completa la herramienta de envío masivo.

## 10. Comprobaciones antes de entregar

- [ ] Todo lo que dice el email está en la documentación aprobada o lo confirmó producto (y eso está listado en la nota de entrega).
- [ ] Sin avisos de activación progresiva.
- [ ] El artículo de origen está publicado y el botón principal lleva a él.
- [ ] Cada captura y cada enlace responden 200.
- [ ] Las capturas cumplen la sección 11 de `guia-de-documentacion.md`.
- [ ] Cuerpo entre 200 y 350 palabras (o justificado si lleva **Qué te pedimos**).
- [ ] Sin términos de la tabla **Términos a evitar**, sin voseo y sin países.
- [ ] Asunto de hasta 50 caracteres y texto previo de hasta 90.
- [ ] Marcadores listados en la nota de entrega, con la propuesta para la imagen de cabecera.
- [ ] Archivo en UTF-8.
- [ ] Vista previa generada.

## 11. Cómo lo envía marketing desde Gmail

1. Reemplazar los marcadores en `email-beta.html`.
2. Abrir el archivo en Chrome, seleccionar todo (**Cmd+A**) y copiar (**Cmd+C**).
3. En Gmail, **Redactar**, pegar en el cuerpo y escribir el asunto.
4. Mandar una prueba a un correo propio y revisar imágenes y colores.
5. Para todo el grupo, poner las direcciones en **CCO** o usar una herramienta de envío masivo si el enlace de opinión es personal.
