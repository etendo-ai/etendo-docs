---
title: Cómo conectar tu agente de IA a Etendo
description: >-
  Conecta Claude, ChatGPT, Claude Code, Cursor, VS Code, Codex, OpenCode,
  Antigravity u otro cliente compatible con MCP a tu cuenta de Etendo, paso a
  paso.
tags:
  - Conexiones
  - MCP
  - Inteligencia artificial
  - Sistema
  - Etendo
---

# Cómo conectar tu agente de IA a Etendo

Conectar tu aplicación de IA a Etendo lleva un par de minutos: añades Etendo como servidor MCP en tu aplicación, inicias sesión en Etendo y apruebas el acceso. Si todavía no sabes qué es el MCP ni qué puede hacer tu agente, empieza por [¿Qué es el MCP de Etendo?](../que-es-el-mcp-de-etendo/que-es-el-mcp-de-etendo.md).

## Antes de empezar

- Necesitas un **usuario de Etendo** con acceso a los datos con los que quieres que trabaje el agente. El agente tendrá los mismos permisos que tu rol.
- Necesitas una **aplicación de IA compatible con MCP remoto**, por ejemplo Claude Desktop, ChatGPT Desktop, Claude Code, Cursor, VS Code, OpenAI Codex, OpenCode o Google Antigravity.
- Ten a mano la **URL del servidor MCP de Etendo**:

```text
https://app.etendo.ai/mcp
```

!!! info "Encuéntrala también dentro de Etendo"
    En el menú lateral, abre **Conexiones** y haz clic en **[Conectar agente de IA](https://app.etendo.ai/authorize){target="_blank"}**. Allí verás la URL de tu servidor MCP con un botón para copiarla y las mismas instrucciones de esta página para cada aplicación.

No necesitas crear claves, tokens ni contraseñas especiales: tu aplicación de IA te llevará a la página de inicio de sesión de Etendo cuando haga falta.

## Conecta tu aplicación

Elige tu aplicación y sigue los pasos:

=== "Claude Desktop"

    **Con una cuenta personal de Claude**

    1. Abre Claude Desktop y ve a **Configuración > Conectores** (menú lateral izquierdo).
    2. Haz clic en **Agregar** (arriba a la derecha del listado de conectores) > **Agregar conector personalizado**.
    3. Indica un **Nombre** (por ejemplo, *Etendo*) y la URL del servidor MCP:

        ```text
        https://app.etendo.ai/mcp
        ```

    4. Haz clic en **Agregar**.
    5. El conector *Etendo* aparece como **No conectado**: haz clic en **Conectar**.
    6. Inicia sesión en Etendo y aprueba el acceso.
    7. Listo. Ya puedes pedirle a Claude que consulte o actualice información de Etendo.

    **Con una organización de Claude (Team o Enterprise)**

    Primero, una persona con rol de *owner* o administrador de la organización de Claude añade el conector **una sola vez para todo el equipo**:

    1. Ve a **Configuración de la organización > Conectores**.
    2. Haz clic en **+ Añadir > Personalizado > Web**.
    3. Indica un **Nombre** (por ejemplo, *Etendo*) y la URL del servidor MCP:

        ```text
        https://app.etendo.ai/mcp
        ```

    4. En **Métodos de conexión**, deja activado **Inicio de sesión individual** (viene así por defecto), para que cada persona entre con su propia cuenta de Etendo. No uses la opción **Autorización administrada**.
    5. Haz clic en **Añadir**. El conector queda disponible para toda la organización.

    Después, cada miembro del equipo:

    1. Va a su **Configuración** personal (no la de la organización) y busca el conector *Etendo*.
    2. Hace clic en **Conectar**.
    3. Inicia sesión en Etendo y aprueba el acceso.
    4. Listo. Ya puede pedirle a Claude que consulte o actualice información de Etendo.

=== "ChatGPT Desktop"

    1. Abre la aplicación de escritorio de ChatGPT, haz clic en tu nombre de perfil (abajo a la izquierda) > **Configuración** y ve a **Complementos >** pestaña **MCP**.
    2. Haz clic en **Agregar** (arriba a la derecha) y elige conectar un MCP personalizado.
    3. Completa un **Nombre** (por ejemplo, *Etendo*), elige el tipo **HTTP secuenciable** y pega la URL del servidor MCP:

        ```text
        https://app.etendo.ai/mcp
        ```

    4. Deja vacíos el token portador y los encabezados, y haz clic en **Guardar**.
    5. El servidor aparece en la lista de servidores: haz clic en **Autenticarse**.
    6. Inicia sesión en Etendo y aprueba el acceso.
    7. Listo. Ya puedes pedirle a ChatGPT que consulte o actualice información de Etendo.

=== "Claude Code"

    1. Abre una terminal.
    2. Ejecuta este comando (`--scope user` registra el servidor para todos tus proyectos, no solo para la carpeta actual):

        ```bash
        claude mcp add --scope user --transport http etendo-mcp https://app.etendo.ai/mcp
        ```

    3. Dentro de Claude Code escribe `/mcp`, elige **etendo-mcp** y pulsa **Authenticate**.
    4. Se abre el navegador: inicia sesión en Etendo y aprueba el acceso.

=== "Cursor"

    1. Añade el servidor desde **Cursor Settings > Tools & MCP > New MCP Server**, o directamente en el archivo `~/.cursor/mcp.json` (o `.cursor/mcp.json` dentro de tu proyecto):

        ```json
        {
          "mcpServers": {
            "etendo-mcp": {
              "url": "https://app.etendo.ai/mcp"
            }
          }
        }
        ```

    2. Cursor te lleva a Etendo para iniciar sesión y aprobar el acceso.
    3. Cuando el indicador del servidor se pone verde, ya está conectado.

    !!! tip
        Desde la página **Conectar agente de IA** de Etendo tienes un botón **Instalar en Cursor** que hace este paso por ti.

=== "VS Code"

    1. Añade el servidor al archivo `.vscode/mcp.json` de tu proyecto (o al `mcp.json` global de tu usuario):

        ```json
        {
          "servers": {
            "etendo-mcp": {
              "type": "http",
              "url": "https://app.etendo.ai/mcp"
            }
          }
        }
        ```

    2. VS Code detecta el servidor y te pide iniciar sesión: entra en Etendo y aprueba el acceso.
    3. El servidor **etendo-mcp** aparece disponible en el panel de Copilot Chat.

    !!! tip
        Desde la página **Conectar agente de IA** de Etendo tienes un botón **Instalar en VS Code** que hace este paso por ti.

=== "OpenAI Codex"

    1. En una terminal, registra el servidor:

        ```bash
        codex mcp add etendo-mcp --url https://app.etendo.ai/mcp
        ```

    2. Luego inicia sesión:

        ```bash
        codex mcp login etendo-mcp
        ```

    3. Se abre el navegador: inicia sesión en Etendo y aprueba el acceso.
    4. Listo. Ya puedes usar Codex para consultar o actualizar datos de Etendo.

=== "OpenCode"

    1. Edita (o crea) el archivo `opencode.json` (global en `~/.config/opencode/opencode.json`, o en la raíz de tu proyecto) y añade:

        ```json
        {
          "$schema": "https://opencode.ai/config.json",
          "mcp": {
            "etendo-mcp": {
              "type": "remote",
              "url": "https://app.etendo.ai/mcp",
              "enabled": true
            }
          }
        }
        ```

    2. OpenCode abre el navegador para iniciar sesión: entra en Etendo y aprueba el acceso.
    3. Listo. El servidor **etendo-mcp** queda disponible en OpenCode.

=== "Google Antigravity"

    1. Abre (o crea) el archivo de configuración MCP de Antigravity y añade:

        ```json
        {
          "mcpServers": {
            "etendo-mcp": {
              "serverUrl": "https://app.etendo.ai/mcp"
            }
          }
        }
        ```

    2. Guarda el archivo y recarga Antigravity si hace falta.
    3. Inicia sesión en Etendo cuando se te pida y aprueba el acceso.
    4. Listo. El servidor **etendo-mcp** queda disponible en Antigravity.

=== "Otras aplicaciones"

    Cualquier aplicación compatible con servidores MCP remotos por HTTP puede conectarse a Etendo:

    1. En tu aplicación, busca la opción para añadir un **servidor MCP remoto (HTTP)**.
    2. Ponle un nombre (por ejemplo, *etendo-mcp*) y apúntalo a la URL del servidor:

        ```text
        https://app.etendo.ai/mcp
        ```

    3. Tu aplicación abrirá la página de Etendo para pedir acceso: revisa los permisos y autoriza.

    Muchos agentes pueden configurarlo por sí mismos. Pídeselo así:

    ```text
    Agrega el servidor MCP remoto de Etendo llamado etendo-mcp en https://app.etendo.ai/mcp usando transporte HTTP, y explícame cómo autenticarme.
    ```

## Autorizar el acceso

En todas las aplicaciones, el último paso es el mismo: se abre la página **Autorizar conexión** de Etendo.

1. Si no tienes la sesión abierta, inicia sesión con tu usuario de Etendo.
2. Revisa la **Aplicación** que pide acceso, el usuario con el que has iniciado sesión y los **Permisos solicitados**.
3. Haz clic en **Autorizar**. Etendo te devuelve a tu aplicación de IA y la conexión queda lista.

Si no reconoces la aplicación que pide acceso, haz clic en **Denegar**.

## Comprueba que funciona

Pídele a tu agente algo sencillo, por ejemplo:

```text
¿Con qué usuario y organización estás conectado a Etendo?
```

o

```text
Muéstrame mis últimas 5 facturas de venta en Etendo.
```

Si te responde con datos de tu cuenta, la conexión funciona.

## Desconectar tu agente

Para que tu agente deje de acceder a Etendo, elimina o desconecta el conector *Etendo* (o el servidor *etendo-mcp*) desde la configuración de conectores o servidores MCP de tu aplicación de IA.

## Si algo no funciona

| Problema | Qué hacer |
|----------|-----------|
| La aplicación no abre la página de inicio de sesión de Etendo | Comprueba que la URL es exactamente `https://app.etendo.ai/mcp` y que elegiste un servidor de tipo **HTTP** (remoto), no uno local. Busca en tu aplicación un botón **Conectar**, **Autenticarse** o **Authenticate** junto al servidor. |
| La conexión se pierde o pide iniciar sesión de nuevo | Es normal tras un tiempo sin uso o si cerraste sesión. Vuelve a pulsar **Conectar** o **Autenticarse** y autoriza otra vez. |
| El agente dice que no tiene acceso a una ventana o a unos datos | El agente tiene los permisos de tu rol. Pide a un administrador de tu cuenta que revise tu rol en [Roles y usuarios](../../configuracion/que-es-roles-y-usuarios/que-es-roles-y-usuarios.md). |
| El agente no puede crear más documentos | Puede que hayas alcanzado el límite de tu plan. Los documentos creados por el agente cuentan igual que los creados desde la aplicación. |
| Mi aplicación no aparece en esta lista | Usa las instrucciones de la pestaña **Otras aplicaciones**. Si tu aplicación solo admite servidores MCP locales, no podrá conectarse. |

## Artículos relacionados

- [¿Qué es el MCP de Etendo?](../que-es-el-mcp-de-etendo/que-es-el-mcp-de-etendo.md)
- [¿Qué es la sección Roles y usuarios?](../../configuracion/que-es-roles-y-usuarios/que-es-roles-y-usuarios.md)

---
Esta obra está bajo la licencia :material-creative-commons: :fontawesome-brands-creative-commons-by: :fontawesome-brands-creative-commons-sa: [CC BY-SA 2.5 ES](https://creativecommons.org/licenses/by-sa/2.5/es/){target="_blank"} de [Futit Services S.L](https://etendo.ai){target="_blank"}.
