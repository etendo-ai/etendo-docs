---
title: Guía del email para testers beta — Etendo
tags:
  - guia-de-estilo
  - comunicacion
---

# Guía del email para testers beta

Esta guía define cómo se redacta el email con el que se anuncia una funcionalidad nueva al grupo de testers beta. La usa el agente de Comunicación (`egdocs-comunicacion`) y sirve de referencia al equipo de marketing.

El punto de partida es siempre la plantilla `overrides/knowledge-base/plantillas/email-beta.html`. El ejemplo aprobado es `comunicaciones/portal-del-cliente/email-beta.html`.

## 1. Objetivo y lector

- **Lector**: un usuario de Etendo que participa en el programa beta. Lleva su propio negocio y no tiene por qué saber nada técnico.
- **Objetivo**: que pruebe la funcionalidad en su próximo uso y nos cuente qué le parece. Todo el email empuja hacia eso.
- **Mensaje**: directo y claro. Una idea principal en el titular, el resto la apoya. El detalle está en la página de ayuda, a la que siempre se enlaza.

## 2. Estructura

Las secciones van en este orden. Las marcadas como opcionales se quitan si la documentación no da material para ellas.

| # | Sección | Contenido |
|---|---|---|
| 1 | Cabecera | «Etendo · Novedades» y la etiqueta **Beta** si la funcionalidad está en beta. |
| 2 | Titular | Una frase con el beneficio principal, hablando del usuario o de sus clientes. Máximo 8 palabras. |
| 3 | Entradilla | Una o dos frases: qué es y qué gana el usuario. El beneficio clave va en negrita. |
| 4 | Captura principal | La pantalla más representativa de la funcionalidad, con una leyenda de una línea. |
| 5 | Qué ganas | De 2 a 4 beneficios numerados: un título corto en negrita y una frase. |
| 6 | Cómo funciona | Diagrama de 3 a 5 pasos. El último paso, con la marca ✓, es el resultado para el usuario. |
| 7 | Captura de detalle *(opcional)* | Una segunda captura que muestre el momento clave del flujo. |
| 8 | Bloque lateral *(opcional)* | Imagen pequeña con texto al lado; por ejemplo, la versión para teléfono. |
| 9 | Antes de empezar | Lo que el usuario tiene que saber: limitaciones, condiciones o cambios respecto a lo de antes. De 2 a 4 puntos. |
| 10 | Llamada a la acción | Un solo botón principal, que lleva al artículo de ayuda, y una frase que invite a probarlo. |
| 11 | Opinión | Bloque oscuro con el botón **Dar mi opinión** (`{{LINK_OPINION}}`) y la invitación a responder al email. |
| 12 | Pie | Por qué recibe el email y, si es beta, que la funcionalidad se activa de forma progresiva. |

## 3. Tono y léxico

- Mismo español neutro que la documentación: tuteo, sin voseo, sin «vosotros» ni «usted», sin nombrar países. Se aplica la tabla **Términos a evitar** de `guia-de-documentacion.md` (sección 3).
- Se puede ser más entusiasta que en un artículo de ayuda, pero sin superlativos vacíos («revolucionario», «increíble») ni promesas que la funcionalidad no cumpla.
- Cada beneficio habla del negocio del lector: «Cobras con menos recordatorios», no «Se muestra el saldo pendiente».
- Frases cortas. Una idea por frase.
- Extensión del cuerpo, sin el pie: entre 200 y 350 palabras.
- Todo lo que se afirma tiene que estar en la documentación aprobada.

## 4. Asunto y texto previo

- **Asunto**: el mismo mensaje que el titular o una variante. Máximo 50 caracteres, sin emojis ni mayúsculas enteras.
- **Texto previo** (el texto que se ve junto al asunto en la bandeja de entrada): completa el asunto con el beneficio concreto. Máximo 90 caracteres. Va en el `<div>` oculto del principio de la plantilla.

## 5. Marca

No se cambian los colores ni las tipografías de la plantilla.

| Uso | Color |
|---|---|
| Fondo de cabecera, bloque de opinión y títulos | `#1b1a1f` |
| Texto «Etendo · Novedades» y botón de opinión | `#b8fa50` |
| Botón principal, etiquetas de sección y enlaces | `#325cff` |
| Etiqueta **Beta** y bloque «Antes de empezar» | `#6b2fd6` sobre `#f5f0ff` |
| Texto | `#40465c`; leyendas y pie `#6b7280` |
| Fondo exterior | `#f3f5f9` |

Tipografías: **Plus Jakarta Sans** para el texto y **Space Mono** para las etiquetas en mayúsculas, con Arial y Courier como alternativa (la mayoría de clientes de correo muestran la alternativa).

## 6. HTML compatible con clientes de correo

- Maquetación con tablas (`role="presentation"`) y estilos en línea. El único `<style>` es el bloque `@media` de la plantilla para teléfonos.
- Ancho fijo de 600 px. Las imágenes grandes van a 536 px de ancho con `width:100%;max-width:536px;height:auto`.
- Nada de JavaScript, formularios, vídeos, fuentes cargadas por `@import` ni `position`.
- Los diagramas se construyen con tablas y bloques de color, como en la plantilla, nunca como imagen generada.
- Todos los enlaces son absolutos (`https://`).

## 7. Imágenes

- Solo capturas de la documentación publicada, enlazadas desde `https://help.etendo.ai/`, la misma ruta que tienen en `docs/es/` sin `docs/es`. Ejemplo: `docs/es/comercial/ventas/que-es-el-portal-del-cliente/assets/que-es-el-portal-del-cliente-3.png` se enlaza como `https://help.etendo.ai/comercial/ventas/que-es-el-portal-del-cliente/assets/que-es-el-portal-del-cliente-3.png`.
- Antes de entregar, comprobar que cada URL responde 200, por ejemplo con `curl -sI <url> | head -1`.
- Máximo tres capturas. Todas con `alt` que describa lo que se ve.
- Nunca imágenes incrustadas (`data:`) en la versión para enviar: Gmail y la mayoría de clientes las bloquean. Para revisar el email con las imágenes se usa la vista previa.
- Si se renombra o se mueve una captura en la documentación, los emails ya enviados pierden esa imagen. Las capturas usadas en un email no se renombran.

## 8. Vista previa

La vista previa de archivos de Claude y muchos visores bloquean las imágenes de otros sitios. Para revisar el email, se genera una copia con las imágenes incrustadas desde `docs/es/`:

```bash
python3 overrides/knowledge-base/email_preview.py comunicaciones/<slug>/email-beta.html
```

El script crea `email-beta-vista-previa.html` al lado del original. Esa copia **no se envía**.

## 9. Marcadores

Lo que depende de la herramienta de envío o de cada destinatario queda como marcador entre llaves dobles, y se lista en la nota de entrega:

- `{{LINK_OPINION}}` — enlace al formulario de opinión. Si es personal, lo completa la herramienta de envío masivo.

## 10. Comprobaciones antes de entregar

- [ ] Todo lo que dice el email está en la documentación aprobada.
- [ ] El artículo de origen está publicado y el botón principal lleva a él.
- [ ] Cada imagen y cada enlace responden 200.
- [ ] Las capturas cumplen la sección 11 de `guia-de-documentacion.md`.
- [ ] Cuerpo entre 200 y 350 palabras.
- [ ] Sin términos de la tabla **Términos a evitar**, sin voseo y sin países.
- [ ] Asunto de hasta 50 caracteres y texto previo de hasta 90.
- [ ] Marcadores listados en la nota de entrega.
- [ ] Vista previa generada.

## 11. Cómo lo envía marketing desde Gmail

1. Reemplazar los marcadores en `email-beta.html`.
2. Abrir el archivo en Chrome, seleccionar todo (**Cmd+A**) y copiar (**Cmd+C**).
3. En Gmail, **Redactar**, pegar en el cuerpo y escribir el asunto.
4. Mandar una prueba a un correo propio y revisar imágenes y colores.
5. Para todo el grupo, poner las direcciones en **CCO** o usar una herramienta de envío masivo si el enlace de opinión es personal.
