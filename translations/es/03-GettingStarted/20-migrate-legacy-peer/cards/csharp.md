# C# tarjeta de migración

> Esta lección está dirigida a [especificación MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Usa esta tarjeta para migrar un par MCP de C# de la revisión 2025-11-25 a
2026-07-28 con el SDK oficial de C# 2.4.1. Cubre el parche de la versión 2.4.0 a la 2.4.1,
HTTP sin estado, clientes que priorizan el descubrimiento, API obsoletas y dónde
se encuentra la extensión Tasks.

## Elige la biblioteca

- **SDK oficial.** Usa C# SDK 2.4.1 en .NET SDK 10.0.404 (tiempo de ejecución 10.0.15),
  con destino a `net10.0`. C# está en el nivel 1 en la
  [lista de SDK](https://modelcontextprotocol.io/docs/sdk).
  - `ModelContextProtocol` 2.4.1: hospedaje, inyección de dependencias y stdio.
  - `ModelContextProtocol.AspNetCore` 2.4.1: servidores HTTP Streamable
    (`WithHttpTransport` y `MapMcp`).
  - `ModelContextProtocol.Core` 2.4.1 se incluye en ambos paquetes.
- **Un paquete, ambas revisiones.** A diferencia de Java, no hay un paquete «moderno»
  separado. Se elige la revisión con `ProtocolVersion` en el servidor y las
  opciones del cliente.

## De 2.4.0 a 2.4.1

[La versión 2.4.1](https://github.com/modelcontextprotocol/csharp-sdk/releases/tag/v2.4.1)
se publicó el 2026-12-04. Es un parche de serialización, no un cambio de protocolo. La
[vista de comparación](https://github.com/modelcontextprotocol/csharp-sdk/compare/v2.4.0...v2.4.1)
no modifica el código de descubrimiento ni de negociación del cliente. Los tres cambios:

- **Contenido anotado
  ([#2039](https://github.com/modelcontextprotocol/csharp-sdk/pull/2039)).**
  En 2.4.0, el contenido con `annotations` y los enlaces a recursos con `icons`
  no se serializaban. El cliente recibía `-32603` «Se produjo un error». La versión 2.4.1
  lo corrige.
- **Propiedades nulas
  ([#2067](https://github.com/modelcontextprotocol/csharp-sdk/pull/2067)).**
  Ahora, las opciones predeterminadas del serializador escriben `null` las propiedades definidas por el usuario,
  en `structuredContent` y en los argumentos de herramientas que envían los clientes. Los tipos de
  protocolo siguen omitiendo los miembros nulos. Un servidor de Tasks ahora siempre escribe `ttlMs`
  (`null` significa ilimitado), y un cliente de Tasks 2.4.0 no puede leer
  `"ttlMs": null`. Actualiza primero los clientes de Tasks o asigna un valor finito al almacén
  `DefaultTimeToLive`.
- **Medios de muestreo
  ([#2034](https://github.com/modelcontextprotocol/csharp-sdk/pull/2034)).**
  Los datos de imagen y audio del muestreo ya no se codifican dos veces en base64.

Ninguno de estos cambios afecta a las llamadas que hacen los ejemplos de la lección. Todos los ejemplos de C# de ejemplo
compilados con `0 Warning(s)` y `0 Error(s)` superaron su conjunto de pruebas en ambas
versiones. Las comprobaciones del contrato en
[`SdkContractSmoke.cs`](../../../../../03-GettingStarted/tests/dotnet/SdkContractSmoke.cs) demuestran las dos
correcciones. En 2.4.0 fallan por el motivo esperado:

```text
FAIL contract nullable structured output: ...$.note: required property missing in {"id":"a1"}
FAIL contract annotated content: McpProtocolException: Request failed (remote): An error occurred.
```

## Servidor: HTTP sin estado es el comportamiento predeterminado

`HttpServerTransportOptions.SessionMode` tiene como valor predeterminado
`HttpServerSessionMode.Stateless` desde 2026-07-28 (SEP-2567). `Stateless` es
una propiedad de conveniencia sobre `SessionMode`: `Stateless = true` selecciona
`HttpServerSessionMode.Stateless`. Los ejemplos de la lección la establecen explícitamente para que la
intención sea evidente:

```csharp
builder.Services.AddMcpServer(o => o.ProtocolVersion = "2026-07-28")
    .WithHttpTransport(o => o.Stateless = true)
    .WithTools<BasketTools>();
// ...
app.MapMcp("/mcp");
```

| `SessionMode` | solicitudes 2026-07-28 | `initialize` clientes |
| --- | --- | --- |
| `Stateless` (predeterminado) | Se atienden por solicitud. Sin `Mcp-Session-Id`; GET, DELETE y `/sse` están desactivados. | Sin sesión; cada solicitud es independiente. |
| `Stateful` | Se rechaza con `-32022`, por lo que un cliente con ambas rutas recurre a la alternativa. | Obtener una sesión. |
| `StatefulForInitializeClients` | Se atienden por solicitud en el mismo punto de conexión. | Obtener una sesión. Úsalo para migrar clientes gradualmente. |

El modo sin estado no puede enviar solicitudes del servidor al cliente. Usa solicitudes
de varios intercambios (`input_required`) en su lugar; consulta la
[lección 18](../../18-multi-round-trip/README.md). Las opciones que solo tienen
sentido con sesiones, como `IdleTimeout`, `MaxIdleSessionCount`y
`EventStreamStore`, quedan obsoletas con `MCP9006`.

`McpServerOptions.ProtocolVersion` determina qué acepta el servidor:

- `null`: las cinco revisiones. `initialize` los clientes reciben la versión que solicitan
  o `2025-11-25`. Los clientes de descubrimiento obtienen `2026-07-28`.
- `"2026-07-28"`: el servidor rechaza `initialize`.
- Un valor anterior: el servidor rechaza los metadatos por solicitud de 2026-07-28.

## Cliente: primero el descubrimiento, luego la alternativa

`McpClientOptions.ProtocolVersion` controla la negociación:

- **`null` (predeterminada).** El cliente prefiere 2026-07-28 y sondea con
  `server/discover`. Si el sondeo devuelve un error o agota el tiempo de espera, recurre al
  `initialize` protocolo de enlace y cambia a una versión que ofrezca el servidor.
- **`"2026-07-28"`.** Esta es tanto la versión solicitada como la mínima.
  El cliente nunca recurre a otra versión; en su lugar, lanza `McpException` . Cada
  solicitud lleva `io.modelcontextprotocol/protocolVersion` en `_meta`.
- **Una versión anterior, como `"2025-11-25"`.** El cliente omite el sondeo
  y usa `initialize`.

El sondeo espera `DiscoverProbeTimeout`, 5 segundos de forma predeterminada. Un proceso secundario stdio de inicio en frío, como
que `dotnet` carga una DLL en un agente de compilación ocupado, puede no responder a
tiempo. Entonces, un cliente con versión fija lanza «El servidor no admite la
versión de protocolo solicitada '2026-07-28'», y un cliente sin versión fija recurre discretamente a
`initialize`. Aumenta el tiempo de espera para los pares que se inician en frío:

```csharp
await using var client = await McpClient.CreateAsync(transport, new()
{
    ProtocolVersion = "2026-07-28",
    DiscoverProbeTimeout = TimeSpan.FromSeconds(30),
});
```

Esto ocurrió durante la validación de 2.4.1. Con varias suites ejecutándose a la vez,
las pruebas del cliente SDK stdio de las lecciones 17 y 18 fallaron con ese error. Ejecutadas
por separado, ambas suites se aprobaron dos veces.

## Las API obsoletas generan advertencias en tiempo de compilación

Roots, sampling y logging comparten el diagnóstico `MCP9005`. Cada mensaje dice
«La *función* función está obsoleta desde la versión de la especificación 2026-07-28
y podría eliminarse en una versión futura. Consulta SEP-2577 para obtener más información»
Los miembros afectados:

- Roots: `McpClientHandlers.RootsHandler` y `McpServer.RequestRootsAsync`.
- Sampling: `McpClientHandlers.SamplingHandler`, ambas `McpServer.SampleAsync`
  sobrecargas, `McpServer.AsSamplingChatClient`y
  `McpServerOptions.MaxSamplingOutputTokens`.
- Logging: `McpServer.AsClientLoggerProvider`.

Trata cada advertencia como una tarea de migración. Cambia las solicitudes del servidor al cliente por
solicitudes de varios intercambios, en lugar de suprimir la advertencia. Si debes
mantener una llamada para pares antiguos, suprime `MCP9005` solo alrededor de esa llamada. Otras
API obsoletas que debes buscar: `MCP9004` (SSE heredado), `MCP9006` (solo para sesiones
opciones HTTP), y `MCP9007` (`AuthorizationRedirectDelegate`; usa
`AuthorizationCallbackHandler`). Consulta la
[lista de diagnósticos](https://github.com/modelcontextprotocol/csharp-sdk/blob/main/docs/list-of-diagnostics.md#obsolete-apis).
Los ejemplos de C# de este repositorio se compilan sin advertencias, por lo que ninguno de ellos
llama a estas API.

## Tasks es un paquete independiente

La extensión Tasks se distribuye como
[`ModelContextProtocol.Extensions.Tasks` 2.4.1](https://www.nuget.org/packages/ModelContextProtocol.Extensions.Tasks/2.4.1).
Su paquete depende exactamente de `ModelContextProtocol [2.4.1]`, así que actualiza ambos
a la vez. No está marcada como experimental.

- Servidor: `WithTasks(store)` anuncia `io.modelcontextprotocol/tasks` y
  ofrece `tasks/get`, `tasks/update`, y `tasks/cancel`.
- Cliente: `CallToolAsTaskAsync`, `GetTaskAsync`, `CancelTaskAsync`, y
  `CallToolWithPollingAsync`.

Dos carencias que debes resolver por tu cuenta:

- `InMemoryMcpTaskStore` no vincula una tarea con quien la llama.
- El `tasks/cancel` controlador confirma la solicitud incluso cuando el almacén
  la rechaza. Para denegar una cancelación, el almacén debe lanzar una excepción.

El [ejemplo de# Tasks de C](../../../05-AdvancedTopics/mcp-tasks/solution/csharp/README.md)
muestra la activación opcional, el sondeo, la cancelación y un almacén que vincula cada tarea con quien la llama.

## Ejecútalo

Usa .NET SDK 10.0.404 y Python 3.13.17. Las pruebas de Python solo usan la
biblioteca estándar. Cada bloque se inicia desde la raíz del repositorio.

Núcleo sin estado
([lección 17](../../17-stateless-core/solution/dotnet/README.md)):

```powershell
cd 03-GettingStarted\17-stateless-core\solution\dotnet
dotnet restore
dotnet build --no-restore
python -W error ..\..\test_protocol.py -- dotnet bin\Debug\net10.0\Stateless.dll
python -W error ..\..\test_transcript.py -- dotnet bin\Debug\net10.0\Stateless.dll
```

Varios intercambios
([lección 18](../../18-multi-round-trip/solution/dotnet/README.md)):

```powershell
cd 03-GettingStarted\18-multi-round-trip\solution\dotnet
dotnet restore
dotnet build --no-restore
python -W error ..\..\test_protocol.py -- dotnet bin\Debug\net10.0\MultiRoundTrip.dll
```

Pruebas de humo del módulo 03 y comprobaciones del contrato del SDK: compila los siete proyectos indicados
en la [guía de pruebas de .NET](../../tests/dotnet/README.md), y luego ejecuta:

```powershell
dotnet run --project 03-GettingStarted/tests/dotnet/SmokeTests.csproj
```

Tasks:

```powershell
cd 05-AdvancedTopics\mcp-tasks\solution\csharp
dotnet run -- --self-test
```

Se esperan estos resultados en 2.4.1:

- **Se compila:** `0 Warning(s)` y `0 Error(s)` para cada proyecto.
- **Prueba de protocolo de la lección 17:** `Ran 5 tests` y `OK`.
- **prueba de transcripción de la lección 17:** `Ran 1 test` y `OK`. La prueba reproduce los
  nueve pasos de la transcripción compartida del intercambio de datos, desde
  `first-request-without-discovery` hasta `missing-envelope`.
- **Prueba de protocolo de la lección 18:** `Ran 5 tests` y `OK`.
- **Pruebas de humo:** tres `PASS contract` líneas (fijación de protocolo, salida estructurada anulable
  y contenido anotado), y luego
  `PASS Module 03: calculator units and five MCP servers, protocol 2026-07-28.`
- **Tasks:** cinco `PASS` comprobaciones, y luego
  `PASS Tasks self-test: 5 checks, protocol 2026-07-28, ModelContextProtocol.Extensions.Tasks 2.4.1.`

Estas comprobaciones abarcan el descubrimiento, el sobre por solicitud y los errores de versión,
las sugerencias de caché, los identificadores vinculados a quien llama, las solicitudes de varios intercambios y la
extensión Tasks. No abarcan `subscriptions/listen` ni la autorización.

## Ejecuta el ejercicio con el par antiguo

La [autoprueba de migración de# C](../solution/csharp/README.md) ejecuta los
pares de Python congelados en [`solution/python`](../solution/python/README.md) con el SDK
2.4.1. Registra el intercambio de datos y demuestra qué revisión se ejecutó. Necesitas Python
3.10 o posterior en tu `PATH`.

```powershell
cd 03-GettingStarted\20-migrate-legacy-peer\solution\csharp
dotnet restore
dotnet build --no-restore
dotnet run --no-build
```

Se esperan siete `PASS` comprobaciones, y luego
`PASS Migration lab self-test: 7 checks in ...s, protocol 2026-07-28, ModelContextProtocol 2.4.1.`

La ejecución confirma el comportamiento del cliente descrito anteriormente y muestra detalles que esta
tarjeta no cubre en otros apartados:

- **Todos los errores JSON-RPC del sondeo provocan que se recurra a la alternativa,** incluidos `-32601`,
  `-32602`, `-32000`, y el error de permisos `-32010`. A través de stdio, el
  cliente sin versión fija envía `initialize` después de un `-32010`. El
  `ConnectAsync` envoltorio del laboratorio detiene eso `initialize` antes de que llegue al intercambio de datos.
- **Los errores HTTP 401 y 403 no provocan que se recurra a otra versión.** Se muestran como
  `HttpRequestException`, y solo se envía `server/discover` . Un error HTTP 400 vacío provoca que se recurra a la alternativa.
  El tiempo de espera agotado del sondeo envía
- **y luego `notifications/cancelled`,** Un cliente con versión fija sigue sondeando `initialize`.
- **y luego lanza,** antes de `McpException` . Después de un
  `initialize`, el mensaje sigue diciendo que el servidor «parece `-32010`requerir el protocolo de enlace initialize», así que consulta el registro para conocer la causa real.
  Un resultado discover vacío
- **provoca una excepción `{}` en lugar de recurrir `JsonException`** a la alternativa.
  El cliente no valida
- **con respecto a `structuredContent` Valídalo tú mismo. `outputSchema`.**
  Valídalo tú mismo.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Descargo de responsabilidad**:
Este documento ha sido traducido utilizando el servicio de traducción automática [Co-op Translator](https://github.com/Azure/co-op-translator). Aunque nos esforzamos por la precisión, tenga en cuenta que las traducciones automatizadas pueden contener errores o inexactitudes. El documento original en su idioma nativo debe considerarse la fuente autorizada. Para información crítica, se recomienda una traducción profesional humana. No somos responsables de cualquier malentendido o interpretación errónea que surja del uso de esta traducción.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->