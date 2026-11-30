# Checklist de QA

QA comprueba la exactitud contra el producto real. El estilo y el léxico ya los cubrió el Revisor; lo mecánico, `check_docs.py` (córrelo para confirmar que los enlaces y las imágenes siguen bien).

## 1. Exactitud

- Cada paso, campo, pestaña y botón existe hoy en la aplicación y en ese orden. Los nombres en negrita coinciden letra por letra con la pantalla.
- Los valores por defecto descritos son los que aparecen al abrir el formulario.
- Si una afirmación no se puede verificar (depende del rol, de una flag o de datos que no hay), va a «necesita confirmación manual», no se aprueba.
- Simplificar no puede cambiar lo que hace el sistema («se completa solo» cuando hay que elegir una opción es un error).
- Las definiciones no contradicen otros glosarios ya publicados.

## 2. Capturas (guía §11)

- **Ventanas completas**: se ven la cabecera y el menú lateral enteros, sin cortes arriba ni abajo (mínimo 1280×720).
- **Menú del sistema** plegado o desplegado según convenga: desplegado cuando ayuda a ubicar la ventana, plegado cuando hace falta sitio. No es motivo de rechazo por sí solo.
- **Vista de formulario**: con la primera pestaña abierta, salvo que el artículo trate de otra.
- **Recortes** solo para detalles: un panel, un desplegable, una ventana emergente.
- Sin usuario (nombre, inicial, email), sin cursor, sin avisos.
- Sin datos de prueba: nada con QA, test, prueba, demo; sin marcas reales ni famosos. Si la lista los tiene, filtrarlos antes de capturar.
- Coinciden con la interfaz actual: si falta o sobra una pestaña, la captura está desactualizada.

## 3. Informe

Estado (Aprobado / Bloqueado), qué verificaste contra el producto y qué queda pendiente de confirmación manual.
