---
title: Cómo acceder a la API pública de Etendo
status: alpha
description: >-
  Crea y gestiona tus claves de API para conectar otras aplicaciones con
  Etendo, y consulta la documentación de la API pública en app.etendo.ai/api.
tags:
    - Configuración
    - API
    - Seguridad
    - Etendo
features: [public-api-keys]
---

# Cómo acceder a la API pública de Etendo

La **API pública** es la vía para que otras aplicaciones, como tu tienda online o una herramienta de tu equipo, lean y registren datos de tu cuenta de Etendo sin que nadie tenga que copiarlos a mano. Para conectar una aplicación necesitas una **clave de API**: una credencial propia que le das a esa aplicación en lugar de tu usuario y contraseña. Desde la página **Claves de API públicas** creas tus claves, les cambias el nombre, las activas o desactivas, rotas su secreto, revocas sus tokens y las eliminas.

La referencia oficial para quien programa la conexión es la documentación de la API pública: **[app.etendo.ai/api](https://app.etendo.ai/api){target="_blank"}**.

## 1. Comprueba los requisitos

Antes de empezar, ten en cuenta lo siguiente:

- Solo los usuarios con rol **Administrador** ven la página de claves de API.
- Cada usuario ve y gestiona únicamente sus propias claves. Las claves de otros usuarios no aparecen en tu lista.
- Puedes tener hasta 10 claves activas a la vez.
- La funcionalidad se está activando de forma progresiva. Si eres administrador y no ves la página, es que tu cuenta todavía no la tiene disponible.

!!! info "Qué controla el acceso"
    Estas condiciones solo deciden quién ve la página en la interfaz. No cambian el funcionamiento de la API: una clave que ya existe sigue funcionando según sus capacidades y su estado.

## 2. Accede a la página de claves de API

1. Inicia sesión en Etendo con un usuario administrador.
2. En el menú lateral, dentro de la sección **Sistema**, abre **Configuración**.
3. Haz clic en **[Public API Keys](https://app.etendo.ai/api-keys){target="_blank"}**.

Se abre la página **Claves de API públicas**. La lista muestra, para cada clave, su **Nombre**, su **ID de cliente**, sus **Capacidades** y si está **Activo**. Haz clic en el **ID de cliente** para copiarlo.

Encima de la lista, el recuadro **Conecta una integración con Scalar** resume cómo usar una clave en la documentación de la API, y el enlace **Abrir documentación de Scalar** te lleva a [app.etendo.ai/api](https://app.etendo.ai/api){target="_blank"}.

## 3. Crea una clave

1. Haz clic en **Crear clave de API**. Si todavía no tienes ninguna, el botón se llama **Crear tu primera clave**.
2. En la ventana **Crear clave de API pública**, completa el **Nombre** *(obligatorio)*. Usa uno que te diga para qué es la clave, por ejemplo el nombre de la aplicación que vas a conectar. No puedes repetir el nombre de otra clave activa.
3. En **Capacidades permitidas**, marca lo que podrá hacer la aplicación con esta clave. Tienes que marcar al menos una:

    - `public-api:read` — **Leer datos publicados de la API pública**. Viene marcada.
    - `public-api:write` — **Crear, actualizar y eliminar datos permitidos**.
    - `public-api:process` — **Ejecutar procesos publicados explícitamente**.

4. Haz clic en **Crear clave**.

Las capacidades no se pueden cambiar después de crear la clave. Si más adelante necesitas otras, crea una clave nueva. Solo puedes elegir capacidades que tu propio rol tenga: si tu rol no puede modificar datos o ejecutar procesos, Etendo no deja crear la clave con esas capacidades.

!!! tip "Incluye siempre la lectura"
    Una clave sin `public-api:read` no puede consultar datos. Aunque la aplicación solo vaya a registrar información, marca también la lectura.

Al crear la clave, Etendo te muestra en una ventana tres valores, cada uno con su botón para copiarlo: el ID de cliente, el secreto y la credencial completa, con el formato `clientId:clientSecret`. Esa credencial completa es lo que necesita la aplicación que vas a conectar.

!!! warning "Copia el secreto ahora"
    El secreto se muestra una sola vez. Cuando cierras la ventana, ya no puedes volver a verlo. Guárdalo en un lugar seguro y compártelo solo con quien vaya a configurar la conexión. Si lo pierdes, rota el secreto para obtener uno nuevo.

## 4. Gestiona tus claves

Cada clave de la lista tiene un menú de acciones en el botón de los tres puntos (⋯), al final de su fila:

| Acción | Para qué sirve |
| --- | --- |
| **Editar** | Cambia el **Nombre** de la clave, o la desactiva y la vuelve a activar con el interruptor **Activo**. Guarda con **Guardar cambios**. |
| **Rotar secreto** | Genera un secreto nuevo para la clave. El ID de cliente no cambia. |
| **Revocar tokens** | Corta los accesos que la clave tiene abiertos en ese momento. La clave sigue funcionando. |
| **Eliminar** | Borra la clave para siempre. |

Antes de rotar, revocar o eliminar, Etendo te pide que lo confirmes.

- **Desactivar una clave** es la forma de pausarla sin perderla. Mientras está desactivada, la aplicación que la usa no puede conectarse y los accesos que ya tenía dejan de valer. Cuando la vuelves a activar, funciona con el mismo secreto.

- **Rotar el secreto** sirve cuando crees que alguien más lo conoce. El secreto anterior deja de funcionar de inmediato y Etendo te muestra el nuevo, también una sola vez. Actualiza la credencial en la aplicación conectada, o dejará de funcionar.

- **Revocar tokens** invalida los tokens activos de la clave. Un token es el acceso temporal que la aplicación obtiene con la credencial. La clave y su secreto siguen siendo válidos, así que la aplicación puede volver a conectarse con ellos. Si lo que quieres es que la credencial deje de servir, rota el secreto, desactiva la clave o elimínala.

- **Eliminar** borra la clave y sus tokens. No se puede deshacer: la aplicación que la usaba deja de conectarse y, si la necesitas otra vez, tienes que crear una clave nueva.

## 5. Consulta la documentación de la API

La documentación pública de la API está en **[app.etendo.ai/api](https://app.etendo.ai/api){target="_blank"}**. Es la referencia oficial para quien programa la integración, y se puede abrir sin ninguna clave. Contiene:

- La referencia interactiva de los recursos que publica la API, con las operaciones disponibles para cada uno y los datos que se envían y se reciben.
- Cómo autenticarse con una clave de API.

Para conectarse, la aplicación envía la credencial completa en cada petición, en la cabecera `Authorization: Bearer <clientId>:<clientSecret>`. Para probar la API desde la propia documentación:

1. Abre [app.etendo.ai/api](https://app.etendo.ai/api){target="_blank"}.
2. Pega la credencial `clientId:clientSecret` en el campo **Authentication / bearer**.
3. No escribas la palabra `Bearer`: la documentación la añade sola.

## Artículos Relacionados

- [¿Qué es la sección Roles y usuarios?](../que-es-roles-y-usuarios/que-es-roles-y-usuarios.md)
- [Glosario de Roles y usuarios](../glosario-de-roles-y-usuarios/glosario-de-roles-y-usuarios.md)
- [Gestionar tus usuarios](../gestionar-tus-usuarios/gestionar-tus-usuarios.md)

---
Esta obra está bajo la licencia :material-creative-commons: :fontawesome-brands-creative-commons-by: :fontawesome-brands-creative-commons-sa: [CC BY-SA 2.5 ES](https://creativecommons.org/licenses/by-sa/2.5/es/){target="_blank"} de [Futit Services S.L](https://etendo.software){target="_blank"}.
