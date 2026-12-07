# Ejecuta este ejemplo

Esta lección está dirigida a [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28) con el SDK oficial de C# 2.4.1.

Ejecuta un cliente de .NET que conecta un modelo a un servidor de calculadora local.

## Qué aprenderás

Convierte las herramientas MCP en definiciones de herramientas para el modelo y ejecuta una herramienta seleccionada.

## Requisitos previos

> [!NOTE]
> Implementa un modelo activo, como `gpt-5.1`, en Microsoft Foundry y configura
> su punto de conexión, clave de API y nombre de implementación.
>
> ```bash
> # zsh/bash
> export AZURE_OPENAI_ENDPOINT="https://<resource-name>.openai.azure.com"
> export AZURE_OPENAI_API_KEY="<api-key>"
> export AZURE_OPENAI_DEPLOYMENT="gpt-5.1"
> ```
>
> ```powershell
> # PowerShell
> $env:AZURE_OPENAI_ENDPOINT = "https://<resource-name>.openai.azure.com"
> $env:AZURE_OPENAI_API_KEY = "<api-key>"
> $env:AZURE_OPENAI_DEPLOYMENT = "gpt-5.1"
> ```

Usa [.NET 10 SDK 10.0.404](https://dotnet.microsoft.com/download/dotnet/10.0) (runtime 10.0.15).
Usa un clon completo del repositorio y ejecuta los comandos desde este directorio. Las solicitudes
al proveedor pueden generar cargos. El prompt de aritmética fija y las definiciones de herramientas
se envían al proveedor del modelo; usa ejemplos que no sean sensibles si los cambias.
Se imprimen los argumentos de las llamadas a herramientas, así que revisa el resultado antes de compartirlo.

El cliente MCP fija la versión del protocolo `2026-07-28` para que el descubrimiento y los metadatos de cada solicitud no recurran silenciosamente a un protocolo de enlace heredado. El cliente de OpenAI llama directamente al modelo; este ejemplo no usa el muestreo MCP iniciado por el servidor.

## Compilar el servidor

El cliente inicia el servidor de .NET compilado desde `02-client/solution/server`, así que compílalo primero:

```sh
cd ../../../02-client/solution/server
dotnet build
cd ../../../03-llm-client/solution/dotnet
```

## Instalar las bibliotecas

```sh
dotnet restore
```

Esto instala el cliente de .NET de OpenAI y el SDK de Model Context Protocol.

## Ejecutar

```sh
dotnet run
```

Con un modelo que selecciona la herramienta `add`, revisa su nombre y sus argumentos e
introduce `y` para aprobarla. Una denegación o una entrada no interactiva falla de forma segura. El resultado
puede parecerse al siguiente; la elección y la respuesta del modelo pueden variar.

```text
Setting up stdio transport
Listing tools
Connected to server with tools: add
Tool description: Adds two numbers
Tool parameters: {"type":"object","properties":{"a":{"type":"integer"},"b":{"type":"integer"}},"required":["a","b"]}
Tool definition: OpenAI.Chat.ChatTool
MCP Tools def: 0: OpenAI.Chat.ChatTool
Approve tool call {"tool":"add","arguments":{"a":2,"b":4}}? [y/N] y
Sum 6
```

El cliente enumera las herramientas del servidor, proporciona sus definiciones al modelo
y muestra el resultado cuando el modelo selecciona una herramienta. Este ejemplo no envía
el resultado de la herramienta de vuelta al modelo para obtener otra respuesta.

## Probar sin credenciales de la nube

Desde un clon completo del repositorio, sigue [las instrucciones de prueba de .NET](../../../tests/dotnet/README.md). El conjunto de pruebas inicia un punto de conexión de modelo simulado local, comprueba la definición de herramienta generada y verifica que se rechace una llamada a herramienta no interactiva. No realiza llamadas a la nube y no necesita credenciales.

La ejecución en Microsoft Foundry requiere credenciales y una implementación activa.
El simulacro no valida la autorización en la nube ni la disponibilidad del modelo.

## Solución de problemas

Si el cliente no puede iniciar su servidor, comprueba que `dotnet build` se haya completado en
el directorio del servidor. Si hay errores del proveedor, comprueba el punto de conexión, el nombre de implementación
y la clave de API en la misma terminal; no compartas la clave.

## Comprueba lo que has aprendido

¿El simulacro sin conexión verifica el acceso a tu implementación en la nube? No. Prueba el
cliente y el servidor MCP sin realizar una solicitud a la nube.

## Resumen

El cliente proporciona al modelo las definiciones de herramientas MCP y llama al servidor.

## Qué sigue

Continúa con [usar un servidor en VS Code](../../../04-vscode/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Descargo de responsabilidad**:
Este documento ha sido traducido utilizando el servicio de traducción automática [Co-op Translator](https://github.com/Azure/co-op-translator). Aunque nos esforzamos por la precisión, tenga en cuenta que las traducciones automatizadas pueden contener errores o inexactitudes. El documento original en su idioma nativo debe considerarse la fuente autorizada. Para información crítica, se recomienda una traducción profesional humana. No somos responsables de cualquier malentendido o interpretación errónea que surja del uso de esta traducción.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->