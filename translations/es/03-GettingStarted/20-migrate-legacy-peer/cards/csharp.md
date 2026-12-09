# C# tarjeta de migración

> Esta lección se refiere a la [especificación MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Usa esta tarjeta para migrar un par MCP de C# de la revisión 2025-11-25 a
2026-07-28 con el SDK oficial de C# 2.4.1. Cubre el parche de la versión 2.4.0 a la 2.4.1,
HTTP sin estado, clientes que priorizan el descubrimiento, API obsoletas y dónde se encuentra
la extensión Tasks.

## Elige la biblioteca

- **SDK oficial.** Usa el SDK de C# 2.4.1 con .NET SDK 10.0.404 (runtime 10.0.15),
  con destino a `net10.0`. C# es de nivel 1 en la
  [lista de SDK](https://modelcontextprotocol.io/docs/sdk).
  - `ModelContextProtocol` 2.4.1: alojamiento, inyección de dependencias y stdio.
  - `ModelContextProtocol.AspNetCore` 2.4.1: servidores Streamable HTTP
    (`WithHttpTransport` y `MapMcp`).
  - `ModelContextProtocol.Core` 2.4.1 se incluye mediante ambos paquetes.
- **Un paquete, ambas revisiones.** A diferencia de Java, no hay un paquete «moderno»
  separado. Eliges la revisión con `ProtocolVersion` en el servidor y las opciones
  del cliente.

## De 2.4.0 a 2.4.1

[La versión 2.4.1](https://github.com/modelcontextprotocol/csharp-sdk/releases/tag/v2.4.1)
se publicó el 2026-12-04. Es un parche de serialización, no un cambio de protocolo. La
[vista comparativa](https://github.com/modelcontextprotocol/csharp-sdk/compare/v2.4.0...v2.4.1)
no modifica el código de descubrimiento ni de negociación del cliente. Los tres cambios son:

- **Contenido anotado
  ([#2039](https://github.com/modelcontextprotocol/csharp-sdk/pull/2039)).**
  En 2.4.0, el contenido con `annotations` y los enlaces a recursos con `icons`
  no se serializaban. El cliente recibía `-32603` «Se produjo un error». 2.4.1
  lo corrige.
- **Propiedades nulas
  ([#2067](https://github.com/modelcontextprotocol/csharp-sdk/pull/2067)).**
  Las opciones predeterminadas del serializador ahora escriben `null` las propiedades definidas por el usuario,
  en `structuredContent` y en los argumentos de herramientas que envían los clientes. Los tipos del protocolo
  siguen omitiendo los miembros nulos. Un servidor Tasks ahora siempre escribe `ttlMs`
  (`null` significa ilimitado), y un cliente Tasks 2.4.0 no puede leer
  `"ttlMs": null`. Actualiza primero los clientes Tasks o asigna al almacén un valor finito para
  `DefaultTimeToLive`.
- **Contenido multimedia de muestreo
  ([#2034](https://github.com/modelcontextprotocol/csharp-sdk/pull/2034)).**
  Los datos de imagen y audio de muestreo ya no se codifican dos veces en base64.

Ninguno de estos cambios afecta a las llamadas que hacen los ejemplos de la lección. Cada ejemplo de C# se compiló
con `0 Warning(s)` y `0 Error(s)` y superó su conjunto de pruebas en ambas
versiones. Las comprobaciones de contrato en
[`SdkContractSmoke.cs`](../../../../../03-GettingStarted/tests/dotnet/SdkContractSmoke.cs) demuestran las dos
correcciones. En 2.4.0 fallan por el motivo esperado:

```text
FAIL contract nullable structured output: ...$.note: required property missing in {"id":"a1"}
FAIL contract annotated content: McpProtocolException: Request failed (remote): An error occurred.
```

## Servidor: HTTP sin estado es la opción predeterminada

`HttpServerTransportOptions.SessionMode` tiene como valor predeterminado
`HttpServerSessionMode.Stateless` a partir del 2026-07-28 (SEP-2567). `Stateless` es
una propiedad de conveniencia sobre `SessionMode`: `Stateless = true` selecciona
`HttpServerSessionMode.Stateless`. Los ejemplos de la lección la establecen explícitamente para que
la intención sea visible:

```csharp
builder.Services.AddMcpServer(o => o.ProtocolVersion = "2026-07-28")
    .WithHttpTransport(o => o.Stateless = true)
    .WithTools<BasketTools>();
// ...
app.MapMcp("/mcp");
```

| `SessionMode` | Solicitudes 2026-07-28 | `initialize` clientes |
| --- | --- | --- |
| `Stateless` (predeterminado) | Se atiende por solicitud. Sin `Mcp-Session-Id`; GET, DELETE y `/sse` están desactivados. | Sin sesión; cada solicitud es independiente. |
| `Stateful` | Se rechaza con `-32022`, por lo que un cliente de doble vía recurre a una versión anterior. | Obtiene una sesión. |
| `StatefulForInitializeClients` | Se atiende por solicitud en el mismo endpoint. | Obtiene una sesión. Usa esto para migrar clientes gradualmente. |

El modo sin estado no puede enviar solicitudes del servidor al cliente. Usa solicitudes
de múltiples intercambios (`input_required`) en su lugar; consulta
[la lección 18](../../18-multi-round-trip/README.md). Las opciones que solo tienen
sentido con sesiones, como `IdleTimeout`, `MaxIdleSessionCount`, y
`EventStreamStore`, son obsoletas con `MCP9006`.

`McpServerOptions.ProtocolVersion` determina qué acepta el servidor:

- `null`: las cinco revisiones. `initialize` Los clientes obtienen la versión que
  solicitan, o `2025-11-25`. Los clientes de descubrimiento obtienen `2026-07-28`.
- `"2026-07-28"`: el servidor rechaza `initialize`.
- Un valor anterior: el servidor rechaza los metadatos por solicitud de 2026-07-28.

## Cliente: primero descubrimiento y luego alternativa

`McpClientOptions.ProtocolVersion` controla la negociación:

- **`null` (predeterminado).** El cliente prefiere 2026-07-28 y sondea con
  `server/discover`. Si el sondeo falla o agota el tiempo de espera, recurre al
  `initialize` handshake y cambia a una versión anterior que ofrezca el servidor.
- **`"2026-07-28"`.** Esta es tanto la versión solicitada como la mínima.
  El cliente nunca recurre a una alternativa; en su lugar, lanza `McpException` . Cada
  solicitud lleva `io.modelcontextprotocol/protocolVersion` en `_meta`.
- **Una versión anterior, como `"2025-11-25"`.** El cliente omite el sondeo
  y usa `initialize`.

El sondeo espera `DiscoverProbeTimeout`, 5 segundos por defecto. Un proceso hijo stdio de
arranque en frío, como `dotnet` al cargar una DLL en un agente de compilación ocupado, puede superar
ese plazo. Un cliente fijado a una versión lanza entonces «El servidor no admite la
versión de protocolo solicitada '2026-07-28'», y uno sin fijar recurre silenciosamente a
`initialize`. Aumenta el tiempo de espera para los pares con arranque en frío:

```csharp
await using var client = await McpClient.CreateAsync(transport, new()
{
    ProtocolVersion = "2026-07-28",
    DiscoverProbeTimeout = TimeSpan.FromSeconds(30),
});
```

Esto ocurrió durante la validación de 2.4.1. Con varios conjuntos de pruebas ejecutándose a la vez,
las pruebas del cliente SDK stdio de las lecciones 17 y 18 fallaron con ese error. Al ejecutarlos
por separado, ambos conjuntos pasaron dos veces.

## Las API obsoletas generan advertencias en tiempo de compilación

Roots, sampling y logging comparten el diagnóstico `MCP9005`. Cada mensaje dice
«La funcionalidad *funcionalidad* quedó obsoleta a partir de la versión 2026-07-28 de la especificación
y puede eliminarse en una versión futura. Consulta SEP-2577 para obtener más información».
Los miembros afectados:

- Roots: `McpClientHandlers.RootsHandler` y `McpServer.RequestRootsAsync`.
- Sampling: `McpClientHandlers.SamplingHandler`, ambas `McpServer.SampleAsync`
  sobrecargas de `McpServer.AsSamplingChatClient`, y
  `McpServerOptions.MaxSamplingOutputTokens`.
- Logging: `McpServer.AsClientLoggerProvider`.

Trata cada advertencia como una tarea de migración. Sustituye las solicitudes del servidor al cliente
por solicitudes de múltiples intercambios en lugar de suprimir la advertencia. Si debes
mantener una llamada para pares antiguos, suprime `MCP9005` solo alrededor de esa llamada. Otras
API obsoletas que debes buscar: `MCP9004` (SSE heredado), `MCP9006` (opciones HTTP
solo para sesiones), y `MCP9007` (`AuthorizationRedirectDelegate`; usa
`AuthorizationCallbackHandler`). Consulta la
[lista de diagnósticos](https://github.com/modelcontextprotocol/csharp-sdk/blob/main/docs/list-of-diagnostics.md#obsolete-apis).
Los ejemplos de C# de este repositorio se compilan sin advertencias, por lo que ninguno
llama a estas API.

## Tasks es un paquete independiente

La extensión Tasks se distribuye como
[`ModelContextProtocol.Extensions.Tasks` 2.4.1](https://www.nuget.org/packages/ModelContextProtocol.Extensions.Tasks/2.4.1).
Su paquete depende exactamente de `ModelContextProtocol [2.4.1]`, así que actualiza ambos
a la vez. No está marcado como experimental.

- Servidor: `WithTasks(store)` anuncia `io.modelcontextprotocol/tasks` y
  atiende `tasks/get`, `tasks/update`, y `tasks/cancel`.
- Cliente: `CallToolAsTaskAsync`, `GetTaskAsync`, `CancelTaskAsync`, y
  `CallToolWithPollingAsync`.

Dos carencias que debes resolver por tu cuenta:

- `InMemoryMcpTaskStore` no vincula una tarea con quien la invocó.
- El controlador de `tasks/cancel` confirma la solicitud incluso cuando el almacén
  la rechaza. Para denegar una cancelación, el almacén debe lanzar una excepción.

El [ejemplo de C# de Tasks](../../../05-AdvancedTopics/mcp-tasks/solution/csharp/README.md)
muestra la activación opcional, el sondeo, la cancelación y un almacén que vincula cada tarea con quien la invocó.

## Ejecútalo

Usa .NET SDK 10.0.404 y Python 3.13.17. Las pruebas de Python solo usan la
biblioteca estándar. Cada bloque comienza desde la raíz del repositorio.

Núcleo sin estado
([lección 17](../../17-stateless-core/solution/dotnet/README.md)):

```powershell
cd 03-GettingStarted\17-stateless-core\solution\dotnet
dotnet restore
dotnet build --no-restore
python -W error ..\..\test_protocol.py -- dotnet bin\Debug\net10.0\Stateless.dll
python -W error ..\..\test_transcript.py -- dotnet bin\Debug\net10.0\Stateless.dll
```

Múltiples intercambios
([lección 18](../../18-multi-round-trip/solution/dotnet/README.md)):

```powershell
cd 03-GettingStarted\18-multi-round-trip\solution\dotnet
dotnet restore
dotnet build --no-restore
python -W error ..\..\test_protocol.py -- dotnet bin\Debug\net10.0\MultiRoundTrip.dll
```

Pruebas básicas del módulo 03 y comprobaciones de contrato del SDK: compila los siete proyectos indicados
en la [guía de pruebas de .NET](../../tests/dotnet/README.md)y luego ejecuta:

```powershell
dotnet run --project 03-GettingStarted/tests/dotnet/SmokeTests.csproj
```

Tasks:

```powershell
cd 05-AdvancedTopics\mcp-tasks\solution\csharp
dotnet run -- --self-test
```

En 2.4.1 deberías obtener estos resultados:

- **Compilaciones:** `0 Warning(s)` y `0 Error(s)` para cada proyecto.
- **Prueba de protocolo de la lección 17:** `Ran 5 tests` y `OK`.
- **Prueba de transcripción de la lección 17:** `Ran 1 test` y `OK`. La prueba reproduce los
  nueve pasos de la transcripción compartida del tráfico, desde
  `first-request-without-discovery` hasta `missing-envelope`.
- **Prueba de protocolo de la lección 18:** `Ran 5 tests` y `OK`.
- **Pruebas básicas:** tres `PASS contract` líneas (fijación de protocolo, salida
  estructurada que admite valores nulos y contenido anotado), seguidas de
  `PASS Module 03: calculator units and five MCP servers, protocol 2026-07-28.`
- **Tasks:** cinco `PASS` comprobaciones, seguidas de
  `PASS Tasks self-test: 5 checks, protocol 2026-07-28, ModelContextProtocol.Extensions.Tasks 2.4.1.`

Estas comprobaciones cubren el descubrimiento, la envoltura por solicitud y los errores de versión,
las indicaciones de caché, los identificadores vinculados al invocador, las solicitudes de múltiples intercambios y la
extensión Tasks. No cubren `subscriptions/listen` ni la autorización.

## Ejecuta el ejercicio con pares antiguos

La [autoprueba de migración# de C](../solution/csharp/README.md) ejecuta los pares
de Python congelados en [`solution/python`](../solution/python/README.md) con el SDK
2.4.1. Registra el tráfico y demuestra qué revisión se ejecutó. Necesitas Python
3.10 o posterior en tu `PATH`.

```powershell
cd 03-GettingStarted\20-migrate-legacy-peer\solution\csharp
dotnet restore
dotnet build --no-restore
dotnet run --no-build
```

Deberías obtener siete comprobaciones `PASS` , seguidas de
`PASS Migration lab self-test: 7 checks in ...s, protocol 2026-07-28, ModelContextProtocol 2.4.1.`

La ejecución confirma el comportamiento del cliente descrito anteriormente y muestra detalles que esta
tarjeta no cubre de otro modo:

- **Cualquier error JSON-RPC en el sondeo activa la alternativa,** incluidos `-32601`,
  `-32602`, `-32000`, y el error de permisos `-32010`. A través de stdio, el
  cliente sin versión fijada envía `initialize` después de un `-32010`. El envoltorio
  `ConnectAsync` del laboratorio detiene ese `initialize` antes de que llegue al canal.
- **HTTP 401 y 403 no activan la alternativa.** Se presentan como
  `HttpRequestException`, y solo se envía `server/discover` . Un
  HTTP 400 vacío activa la alternativa.
- **Un tiempo de espera agotado en el sondeo envía `notifications/cancelled`,** y después `initialize`.
- **Un cliente con versión fijada también sondea,** y luego lanza `McpException` antes de
  `initialize`. Después de un `-32010`, el mensaje sigue diciendo que el servidor «parece
  requerir el handshake initialize», así que consulta la traza para conocer la causa real.
- **Un resultado de descubrimiento `{}` vacío lanza `JsonException`** en lugar de recurrir
  a la alternativa.
- **El cliente no valida `structuredContent` frente a `outputSchema`.**
  Valídalo tú mismo.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Descargo de responsabilidad**:
Este documento ha sido traducido utilizando el servicio de traducción automática [Co-op Translator](https://github.com/Azure/co-op-translator). Aunque nos esforzamos por la precisión, tenga en cuenta que las traducciones automatizadas pueden contener errores o inexactitudes. El documento original en su idioma nativo debe considerarse la fuente autorizada. Para información crítica, se recomienda una traducción profesional humana. No somos responsables de cualquier malentendido o interpretación errónea que surja del uso de esta traducción.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->