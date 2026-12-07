# Ejemplo de configuración de VS Code

Esta lección se basa en la [especificación MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Configura un servidor local para Copilot en VS Code y, luego, compara el formato
de configuración heredado administrado por el editor.

## Qué aprenderás

Agrega un servidor stdio y comprueba el resultado de una llamada a una herramienta.

## Requisitos previos

Usa VS Code con Copilot y el [primer servidor de TypeScript](../../01-first-server/solution/typescript/README.md)
creado en un clon completo del repositorio.

## Configuración actual de Copilot

Crea el [primer servidor de TypeScript](../../01-first-server/solution/typescript/README.md).
En una sesión de Copilot, ejecuta **MCP: Add Server**, elige **Command (stdio)**
e introduce `node` seguido de la ruta absoluta al `build/index.js` creado.
Asígnale el nombre `hello-mcp` y elige **Global** > **Copilot Global**. Pídele a Copilot
que use su herramienta `add` y comprueba el resultado. Consulta la [lección](../README.md)
para ver todos los pasos.

## Ejemplo de configuración heredada

La siguiente configuración es un ejemplo antiguo administrado por el editor para el
Local harness obsoleto. Las entradas aptas se pueden reenviar a Copilot, pero no
se puede reenviar la solicitud de entrada específica de Local del ejemplo de .NET. Consulta la
[referencia de configuración](https://code.visualstudio.com/docs/agents/reference/mcp-configuration)
antes de reutilizarla.

### mcp.json heredado administrado por el editor

Este es un archivo de referencia, [mcp.json](../../../../../03-GettingStarted/04-vscode/solution/mcp.json). Cópialo en una carpeta `.vscode` del espacio de trabajo que abras en VS Code.

Modifica la entrada del servidor según sea necesario para que apunte a tu servidor, incluido el comando completo para ejecutarlo. Usa una ruta absoluta o `${workspaceFolder}`: una ruta relativa como `build/index.js` solo funciona cuando el espacio de trabajo que abriste es la propia carpeta del servidor.

En el archivo de ejemplo mencionado arriba, la entrada del servidor es así. Supone que abriste este repositorio como espacio de trabajo e inicia el servidor de TypeScript desde [01-first-server](../../../../../03-GettingStarted/01-first-server/solution/typescript), así que primero crea ese servidor:

```bash
cd 03-GettingStarted/01-first-server/solution/typescript
npm install
npm run build
```

<details>
<summary>node.js</summary>

```json
{
    "servers": {
        "hello-mcp": {
            "type": "stdio",
            "command": "node",
            "args": [
                "${workspaceFolder}/03-GettingStarted/01-first-server/solution/typescript/build/index.js"
            ]
        }
    }
}
```

</details>

<details>
<summary>.NET</summary>

Puede que tengas que introducir la raíz del repositorio de GitHub, que se puede obtener con el comando `git rev-parse --show-toplevel`.

```jsonc
{
  "inputs": [
    {
      "type": "promptString",
      "id": "repository-root",
      "description": "The absolute path to the repository root"
    }
  ],
  "servers": {
    "calculator-mcp-dotnet": {
      "type": "stdio",
      "command": "dotnet",
      "args": [
        "run",
        "--project",
        "${input:repository-root}/03-GettingStarted/02-client/solution/server/server.csproj"
      ]
    }
  }
}
```

</details>

La entrada de node.js corresponde a ejecutar `node <repository-root>/03-GettingStarted/01-first-server/solution/typescript/build/index.js`. La entrada de .NET también funciona con `${workspaceFolder}` en lugar de `${input:repository-root}` si abriste el repositorio como espacio de trabajo.

- Cambia esta entrada del servidor para que coincida con la ubicación del archivo del servidor o con lo que sea necesario para iniciarlo, según el entorno de ejecución y la ubicación del servidor que hayas elegido.

## Usar las funcionalidades del servidor heredado

- Haz clic en el icono `play` después de agregar *mcp.json* a la carpeta *.vscode*,

    Observa cómo cambia el icono de herramientas para indicar que hay más herramientas disponibles. El icono de herramientas está justo encima del campo de chat de GitHub Copilot.

## Ejecutar una herramienta en la interfaz heredada

- Escribe en la ventana de chat una indicación que coincida con la descripción de tu herramienta. Por ejemplo, para activar la herramienta `add`, escribe algo como «suma 3 a 20».

    Deberías ver una herramienta encima del cuadro de texto del chat que te indique que la selecciones para ejecutarla, como en esta imagen:

    ![Interfaz de chat anterior que solicita aprobación para ejecutar la herramienta de suma.](../../../../../translated_images/es/vscode-agent.d5a0e0b897331060.webp)

    Al seleccionar la herramienta, debería aparecer el resultado numérico «23» si escribiste una indicación como la que mencionamos antes.

## Solución de problemas

Si Copilot no puede iniciar el servidor, comprueba que se haya creado y que la
ruta absoluta configurada apunte a `build/index.js`.

## Comprueba lo que has aprendido

¿A qué se refiere `${workspaceFolder}` en el ejemplo administrado por el editor? Es la
carpeta que abriste en VS Code, por lo que la ruta del servidor debe ser relativa a esa
carpeta. La configuración nativa de Copilot usa otro formato.

## Resumen

La configuración actual de Copilot y la configuración heredada administrada por el editor usan
formatos distintos para registrar un servidor.

## Qué sigue

Continúa con el [transporte stdio](../../05-stdio-server/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Descargo de responsabilidad**:
Este documento ha sido traducido utilizando el servicio de traducción automática [Co-op Translator](https://github.com/Azure/co-op-translator). Aunque nos esforzamos por la precisión, tenga en cuenta que las traducciones automatizadas pueden contener errores o inexactitudes. El documento original en su idioma nativo debe considerarse la fuente autorizada. Para información crítica, se recomienda una traducción profesional humana. No somos responsables de cualquier malentendido o interpretación errónea que surja del uso de esta traducción.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->