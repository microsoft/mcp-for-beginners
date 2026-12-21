# Probar localmente los ejemplos de .NET

Esta lección se basa en [la especificación MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Usa el SDK oficial de C# 2.4.1.

## Lo que aprenderás

Usa esta referencia opcional de nivel intermedio junto con
[Pruebas y depuración](../../08-testing/README.md).
Forma parte de la estimación de 45–90 minutos de esa lección, sin contar la configuración.
Compilarás los ejemplos, ejecutarás una comprobación local en cinco servidores y distinguirás el resultado de una
herramienta de una prueba con un modelo activo.

## Requisitos previos

Completa [El primer servidor en .NET](../../01-first-server/solution/dotnet/README.md).
Para repasar los clientes, las herramientas y los transportes, consulta
[Conceptos básicos](../../../01-CoreConcepts/README.md).
Usa un clon completo del repositorio, PowerShell 7 y el
[.NET 10 SDK 10.0.404](https://dotnet.microsoft.com/download/dotnet/10.0)
(runtime 10.0.15). El runtime por sí solo no puede compilar los ejemplos.

Si el SDK no está en `PATH`, establece `DOTNET_HOST_PATH` en el ejecutable `dotnet`
y `DOTNET_ROOT` en su directorio de instalación.

## Cómo funciona la comprobación

Una *prueba de humo* comprueba de extremo a extremo algunas operaciones esenciales. Esta inicia
los ensamblados (DLL) compilados en Debug, descubre las funciones de cada servidor y
llama a sus herramientas. Un sustituto local responde a la solicitud del modelo; no se necesitan
credenciales de la nube.

## Compilar y ejecutar

### Paso 1: Compilar los ejemplos

Desde la raíz del repositorio, ejecuta este bloque de PowerShell:

```powershell
$dotnet = if ($env:DOTNET_HOST_PATH) { $env:DOTNET_HOST_PATH } else { "dotnet" }
$projects = @(
    "03-GettingStarted/01-first-server/solution/dotnet/dotnet.csproj",
    "03-GettingStarted/02-client/solution/server/server.csproj",
    "03-GettingStarted/02-client/solution/dotnet/dotnet.csproj",
    "03-GettingStarted/03-llm-client/solution/dotnet/dotnet.csproj",
    "03-GettingStarted/05-stdio-server/solution/dotnet/server.csproj",
    "03-GettingStarted/06-http-streaming/solution/dotnet/server.csproj",
    "03-GettingStarted/samples/csharp/src/calculator.csproj"
)
foreach ($project in $projects) {
    & $dotnet build $project --configuration Debug
    if ($LASTEXITCODE -ne 0) { throw "Build failed: $project" }
}
```

### Paso 2: Ejecutar la prueba de humo

En la misma terminal, ejecuta:

```powershell
& $dotnet run --project 03-GettingStarted/tests/dotnet/SmokeTests.csproj
if ($LASTEXITCODE -ne 0) { throw "Smoke tests failed" }
```

Las dos últimas líneas de una ejecución satisfactoria son:

```text
PASS clients: stdio Sum 4; unapproved model tool call rejected (no cloud request).
PASS Module 03: calculator units and five MCP servers, protocol 2026-07-28.
```

Si PowerShell no encuentra un SDK, ejecuta `& $dotnet --list-sdks` y busca
`10.0.404`. Si falta una DLL, vuelve a ejecutar el paso 1 desde la raíz del repositorio:
el ejecutor busca `bin/Debug/net10.0`, no una compilación Release.

## Qué cubren las pruebas

El cliente solicita `2026-07-28` sin recurrir a una versión anterior.
Usa `server/discover` para averiguar qué admite cada servidor, `tools/list`
para enumerar sus herramientas y `tools/call` para invocar cada una. Las pruebas también comprueban
los tipos de resultado, la información de caché, el orden reproducible y el error
de versión no compatible (`-32022`). Las solicitudes HTTP incluyen su propia información de enrutamiento;
no necesitan una negociación de inicialización heredada ni un encabezado de sesión.

Las pruebas unitarias de aritmética comprueban directamente la calculadora, incluidos los números primos
y la división entre cero. El cliente básico debe imprimir `Result: Sum 4`. Para el
cliente del modelo, el sustituto solicita llamar a `add`; sin aprobación interactiva,
el cliente rechaza la llamada antes de enviarla al servidor MCP.

El ejecutor también compila el `02-client/client_example_csharp.cs` real
en un proyecto temporal y lo ejecuta con el servidor stdio real.

Tres comprobaciones de contrato fijan el comportamiento del SDK que podría cambiar con una actualización de versión.
Cada una ejecuta un servidor y un cliente en proceso, y lee el JSON en el cable:

- **Versión del protocolo fijada.** Un cliente con `McpClientOptions.ProtocolVersion` establecido en
  `2026-07-28` envía esa versión en el `_meta` de cada solicitud. Si se encuentra con un servidor
  que solo admite `2025-11-25`, falla en lugar de recurrir a
  `initialize`.
- **Salida estructurada anulable.** Un miembro `null` que el esquema de salida de la herramienta
  requiere se escribe como `null`, y se acepta un resultado `null` escalar.
  Un esquema que no permite `null` lo rechaza.
- **Contenido anotado.** El contenido `annotations` (audiencia y prioridad) y el
  `icons` del enlace al recurso realizan un recorrido de ida y vuelta. Se rechaza un rol de audiencia desconocido.

Las comprobaciones de valores anulables y contenido anotado fallan con C# SDK 2.4.0, que descartaba
miembros `null` obligatorios y devolvía `-32603` para el contenido anotado. La versión
2.4.1 corrigió ambos problemas.

Estos servidores anuncian herramientas, no recursos ni indicaciones. El conjunto de pruebas no
comprueba llamadas reales a la nube, Docker, implementación, editores interactivos ni
publicación nativa anticipada (compilación de un ejecutable independiente).
No se requieren credenciales ni servicios de pago.

## Comprobaciones de Inspector CLI

Para inspeccionar por tu cuenta un resultado individual, usa Node.js 26.14.0 LTS y
[Inspector 2.18.0](https://github.com/modelcontextprotocol/inspector/releases/tag/2.18.0).
Este paso opcional es independiente de las pruebas del SDK.

Pasa `--protocol-era modern` para probar el protocolo de esta lección. Inicia una
DLL compilada en lugar de `dotnet run` para que la salida de la compilación no aparezca
en la conexión. Si tu registro no tiene la versión fijada de Inspector,
usa la versión correspondiente del código fuente en lugar de una versión anterior.

Sigue la [guía para compilar Inspector desde el código fuente](../../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/inspector/README.md)
hasta la comprobación de versión. En esa sesión de PowerShell, `$inspector` contiene
la ruta absoluta del archivo CLI compilado. Vuelve a la raíz de este repositorio
y, a continuación, enumera las herramientas del primer servidor y llama a `add`:

```powershell
$dotnet = if ($env:DOTNET_HOST_PATH) { $env:DOTNET_HOST_PATH } else { "dotnet" }
$assembly = "03-GettingStarted\01-first-server\solution\dotnet\bin\Debug\net10.0\dotnet.dll"
$cli = @($inspector, $dotnet, $assembly)
$options = @("--protocol-era", "modern", "--connect-timeout", "15000",
    "--format", "json")
node @cli --method tools/list @options
node @cli --method tools/call --tool-name add --tool-arg a=2 b=4 @options
```

La lista incluye `add`; la llamada devuelve el texto `Sum 6`. Para HTTP, inicia primero el
ejemplo HTTP y reemplaza los argumentos del ejecutable y la DLL por
`http://127.0.0.1:3001/mcp --transport http`. Usa el nombre de herramienta `add_numbers`;
el texto de su resultado es `6`. La salida JSON de CLI envuelve los datos de la herramienta en `result`.
Estos comandos no comprueban la interfaz interactiva de Inspector.

## Análisis de dependencias nativas

Para comprobar los proyectos y los paquetes de los que dependen, usa la misma
sesión de PowerShell que en el paso 1:

```powershell
foreach ($project in $projects) {
    & $dotnet list $project package --vulnerable --include-transitive
    if ($LASTEXITCODE -ne 0) { throw "NuGet scan failed: $project" }
}
```

Lee tanto la salida del analizador como su código de salida. Un comando satisfactorio puede
seguir notificando paquetes vulnerables; una fuente de avisos no disponible no equivale a un
análisis limpio.

## Comprueba lo que has entendido

¿Por qué la llamada al modelo simulado no ejecuta la herramienta? La prueba se ejecuta sin
aprobación interactiva, por lo que el cliente rechaza la llamada propuesta.

## Resumen y siguiente paso

Las comprobaciones locales conectan un cliente real con los ejemplos sin llamar a un
modelo activo. Vuelve a [Pruebas y depuración](../../08-testing/README.md) para
elegir una comprobación para tu propio servidor.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Descargo de responsabilidad**:
Este documento ha sido traducido utilizando el servicio de traducción automática [Co-op Translator](https://github.com/Azure/co-op-translator). Aunque nos esforzamos por la precisión, tenga en cuenta que las traducciones automatizadas pueden contener errores o inexactitudes. El documento original en su idioma nativo debe considerarse la fuente autorizada. Para información crítica, se recomienda una traducción profesional humana. No somos responsables de cualquier malentendido o interpretación errónea que surja del uso de esta traducción.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->