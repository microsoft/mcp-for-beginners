# Servidor MCP stdio - solución .NET

Esta lección está dirigida a [la especificación MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28) con el SDK oficial de C# 2.4.1.

## Descripción general

Esta solución se comunica a través de la entrada y salida estándar en lugar de abrir un escuchador HTTP. El SDK implementa la detección, los metadatos de versión y capacidades por solicitud, y los campos `resultType`.

## Qué aprenderás

Iniciar un servidor stdio e inspeccionar sus cuatro herramientas.

## Requisitos previos

- [.NET 10 SDK 10.0.404](https://dotnet.microsoft.com/download/dotnet/10.0) (entorno de ejecución 10.0.15)
- [Node.js 26.14.0 LTS](https://nodejs.org/) para Inspector 2.18.0
- Comprensión básica de la inyección de dependencias de .NET
- Revisa la [lección de stdio](../../README.md).

## Instrucciones de configuración

Ejecuta estos comandos desde este directorio.

### Paso 1: Restaurar dependencias

```bash
dotnet restore
```

### Paso 2: Compilar el proyecto

```bash
dotnet build
```

## Ejecutar el servidor

El servidor stdio se ejecuta de manera diferente al antiguo servidor basado en HTTP. En lugar de iniciar un servidor web, se comunica a través de stdin/stdout:

```bash
dotnet run
```

**Importante**: Parecerá que el servidor se queda bloqueado; ¡esto es normal! Está esperando mensajes JSON-RPC desde stdin.
El servidor registra los nombres y números proporcionados en stderr. Usa ejemplos que no sean confidenciales
y revisa los registros antes de compartirlos.

## Probar el servidor

Para las comprobaciones automatizadas, sigue [las instrucciones de pruebas de .NET](../../../tests/dotnet/README.md) desde un clon completo del repositorio. Estas fijan la versión del protocolo `2026-07-28` y prueban la detección y las cuatro herramientas.

### Método 1: Usar MCP Inspector (recomendado)

```powershell
npx @modelcontextprotocol/inspector@2.18.0 dotnet .\bin\Debug\net10.0\mcp-stdio-server.dll
```

Esto hará lo siguiente:
1. Iniciar tu servidor como un subproceso
2. Abrir una interfaz web para realizar pruebas
3. Permitir probar interactivamente todas las herramientas del servidor

### Método 2: Pruebas directas desde la línea de comandos

Enumerar las herramientas sin abrir la interfaz interactiva:

```powershell
npx @modelcontextprotocol/inspector@2.18.0 --cli dotnet .\bin\Debug\net10.0\mcp-stdio-server.dll --method tools/list --protocol-era modern
```

Si el registro de npm no contiene la versión fijada de Inspector, las
[instrucciones de pruebas de .NET](../../../tests/dotnet/README.md) explican cómo
compilarlo desde el código fuente. Mantén `--protocol-era modern` para evitar el valor
predeterminado heredado de la CLI.

### Herramientas disponibles

El servidor proporciona estas herramientas:

- **add_numbers(a, b)**: Sumar dos números
- **multiply_numbers(a, b)**: Multiplicar dos números
- **get_greeting(name)**: Generar un saludo personalizado
- **get_server_info()**: Obtener información sobre el servidor

Los métodos de C# se llaman `AddNumbers`, `MultiplyNumbers` y así sucesivamente; el SDK de MCP para C# los publica en snake_case, así que usa estos nombres al llamar a las herramientas.

### Probar con Claude Desktop

Para usar este servidor con Claude Desktop, añade esta configuración a tu `claude_desktop_config.json`:

```json
{
  "mcpServers": {
    "example-stdio-server": {
      "command": "dotnet",
      "args": ["/absolute/path/to/mcp-stdio-server.dll"]
    }
  }
}
```

Primero compílalo y usa la ruta absoluta al archivo DLL compilado, porque Claude
Desktop no inicia el servidor desde esta carpeta. Así también se evita que la salida de la compilación
se mezcle con el flujo del protocolo stdio.

## Estructura del proyecto

```text
dotnet/
├── Program.cs           # Main server setup and configuration
├── Tools.cs            # Tool implementations
├── server.csproj       # Project file with dependencies
├── server.sln         # Solution file
└── README.md          # This file
```

## Elección del transporte

Esta aplicación de consola usa `Host.CreateApplicationBuilder()` y `WithStdioServerTransport()`. Para un servicio de red, usa el [ejemplo de Streamable HTTP](../../../06-http-streaming/solution/dotnet/README.md) por separado, que usa ASP.NET Core y `app.MapMcp()`.

**Nota sobre legado:** HTTP+SSE está obsoleto. Streamable HTTP sigue siendo compatible; no es el mismo transporte que el enfoque HTTP+SSE obsoleto.

## Características de desarrollo

- **Inyección de dependencias**: Compatibilidad completa con DI para servicios y registro
- **Registro estructurado**: Registro adecuado en stderr mediante `ILogger<T>`
- **Atributos de herramientas**: Definición clara de herramientas mediante los atributos `[McpServerTool]`
- **Compatibilidad con async**: Todas las herramientas admiten operaciones asíncronas
- **Gestión de errores**: Gestión de errores y registro adecuados

## Consejos de desarrollo

- Usa `ILogger` para el registro (nunca escribas directamente en stdout)
- Compila con `dotnet build` antes de probar
- Prueba con Inspector para depurar visualmente
- Todo el registro va a stderr: `Program.cs` establece `LogToStandardErrorThreshold = LogLevel.Trace` en el registrador de consola, cuyo destino predeterminado es stdout
- El servidor gestiona las señales de apagado correctamente

Esta solución demuestra el transporte stdio con .NET y la especificación MCP
actual.

## Solución de problemas

Si Inspector no puede iniciar el servidor, comprueba que `dotnet build` haya terminado y
que el archivo DLL compilado exista en la ruta indicada anteriormente.

## Comprueba lo que has aprendido

¿Por qué los registros del servidor deben ir a stderr? Stdout lleva los mensajes MCP al cliente.

## Resumen

El servidor gestiona las llamadas a herramientas a través de stdio sin abrir un puerto HTTP.

## Qué sigue

Continúa con [Streamable HTTP](../../../06-http-streaming/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Descargo de responsabilidad**:
Este documento ha sido traducido utilizando el servicio de traducción automática [Co-op Translator](https://github.com/Azure/co-op-translator). Aunque nos esforzamos por la precisión, tenga en cuenta que las traducciones automatizadas pueden contener errores o inexactitudes. El documento original en su idioma nativo debe considerarse la fuente autorizada. Para información crítica, se recomienda una traducción profesional humana. No somos responsables de cualquier malentendido o interpretación errónea que surja del uso de esta traducción.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->