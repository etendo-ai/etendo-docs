# Checklist del Revisor

Resumen de lo que el Revisor comprueba con criterio. Lo mecánico ya lo hace `check_docs.py`: no lo repitas a mano. Si necesitas el detalle de una regla, abre solo la sección citada de `guia-de-documentacion.md`.

## 1. Corre el script primero

```bash
python3 overrides/knowledge-base/check_docs.py <archivos.md>
```

Copia en tu informe los errores que dé. Cubre: front matter, «Artículos Relacionados» (máx. 3), tabla de **Términos a evitar**, voseo, países, líneas en blanco de las listas, imágenes en `assets/` con alt y en PNG, enlaces rotos y capturas recortadas. Los **avisos** (Hacienda, NIF, países…) los decides tú: son válidos solo en artículos que tratan de ese tema fiscal o si son literales de la interfaz.

## 2. Estructura (guía §2 y §4)

- El artículo declara un tipo y sigue su plantilla de encabezados, sin mezclar dos tipos.
- Tareas con pasos numerados; referencia con listas o tablas.
- Hay una frase orientadora antes de los pasos (§10).
- Cada artículo en su carpeta homónima, imágenes en `assets/`.
- Captura justo después del encabezado, con `<figcaption>` que describe lo que muestra (§5).
- Funcionalidad en beta: `status: beta` en el front matter y el fragmento `overrides/snippets/funcionalidad-beta.md` debajo del H1 (§5, «Funcionalidades en beta»).

## 3. Registro (guía §3, «Léxico y registro»)

- Habla del negocio del usuario, no del sistema («saber cuánto le debes», no «registrar la obligación de pago»).
- Primero el para qué, después el cómo.
- Una idea por frase. Bloques de más de 4 oraciones, a lista.
- El detalle contable va en `!!! info "Para tu asesor"`, no en mitad de un paso.
- Términos técnicos (API, MCP, webhook…) explicados en la misma frase la primera vez.
- Los nombres de la interfaz en negrita se copian tal cual, aunque choquen con la tabla.

## 4. Informe

Veredicto (Aprobado, pasa a QA / Requiere cambios), hallazgos por sección y la salida del script.
