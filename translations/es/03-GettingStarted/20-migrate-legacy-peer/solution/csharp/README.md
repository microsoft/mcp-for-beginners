# Migra un servidor de noviembre con el SDK de C#

> Esta lección está dirigida a la [especificación MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Ejecuta los mismos servidores MCP antiguos y nuevos congelados que la
[solución de Python](../python/README.md) con el SDK oficial de C#,
`ModelContextProtocol` 2.4.1, y demuestra en el tráfico de red qué revisión se ejecutó. Lee
primero la [descripción general de la lección](../../README.md) y la [ficha de C#](../../cards/csharp.md).


La autoprueba responde para C# las mismas preguntas que las pruebas de Python responden
para Python:

- ¿El cliente llega a 2026-07-28 sin un intercambio `initialize`?
- ¿Retrocede a 2025-11-25 solo cuando se lo permites?
- ¿Un descenso silencioso de versión produce un error claro?
- ¿Se mantienen separados los casos «no compatible» y «fallido»?

## Requisitos previos

- **.NET SDK 10.0.404.** El proyecto tiene como destino `net10.0`.
- **Python 3.10 o posterior** en tu `PATH` como `python`. CI usa 3.13.17. Los
  servidores usan solo la biblioteca estándar de Python, así que no hay nada que instalar
  con pip. Para usar otro intérprete, configura la variable de entorno `PYTHON`,
  por ejemplo `$env:PYTHON = "py"`.

El único paquete NuGet es `ModelContextProtocol` 2.4.1. Después de `dotnet restore`,
la autoprueba no necesita conexión de red: todos los servidores se ejecutan en tu máquina y el servidor HTTP
escucha en `127.0.0.1`.

## Contenido de esta carpeta

| Archivo | Función |
| --- | --- |
| `MigrationLab.csproj` | Aplicación de consola. Trata las advertencias como errores. |
| `Program.cs` | Punto de entrada. Ejecuta la autoprueba. `--trace-dir <folder>` también escribe un seguimiento JSON Lines por escenario. |
| `SelfTest.cs` | Las siete comprobaciones. Imprime `PASS` o `FAIL` para cada una y termina con el código 1 si alguna falla. |
| `LabPolicy.cs` | Las reglas del laboratorio sobre el SDK: `ProveRevision`, la protección de seguimiento `RequireModern`, `RefusePermissionDowngrade`, `ConnectAsync`, `TryToolAsync`, `TryResourcesAsync` y un pequeño verificador `outputSchema`. |
| `Wire.cs` | Los registradores y los lanzadores de servidores. |

Los servidores no son copias. La autoprueba inicia los servidores congelados en
[`../python`](../python/README.md) con `python`, para que todos los lenguajes se comuniquen mediante
los mismos bytes:

| Servidor | Se usa como |
| --- | --- |
| `auth_error_peer.py` | El servidor moderno: un servidor estricto de 2026-07-28. Con `WEATHER_TOKEN=let-me-in`, `get_forecast` funciona. Sin él, la llamada falla con `-32010`. `--guard-discover` también rechaza la sonda. |
| `legacy_peer.py` | Un servidor congelado de 2025-11-25. `--discover-error` determina cómo responde a `server/discover`. |
| `broken_peer.py` | Un servidor inactivo que nunca responde (`--mode silent`) o escribe contenido que no es JSON (`--mode garbage`). |
| `http_peer.py` | Un servidor congelado de Streamable HTTP de 2025-11-25 que responde a `server/discover` con 400, 401 o 403. |

## Ejecución

Desde la raíz del repositorio:

```powershell
cd 03-GettingStarted\20-migrate-legacy-peer\solution\csharp
dotnet restore
dotnet build --no-restore
dotnet run --no-build
```

Salida esperada. La primera línea muestra la ruta completa en tu máquina, y los
tiempos varían:

```text
Peers: ...\03-GettingStarted\20-migrate-legacy-peer\solution\python (Python: python)
PASS 1 modern peer, no initialize: modern 2026-07-28; sent server/discover, tools/list, tools/call; structuredContent matches outputSchema
PASS 2 old peer falls back: method-not-found (-32601), invalid-params (-32602), implementation-defined (-32000) -> 2025-11-25, call works, trace guard flags it; empty-result fails loudly (JsonException, no initialize)
PASS 3 pinned client refuses downgrade: McpException before initialize; sent server/discover; proof unproven
PASS 4 silent and dead peers are bounded: silent discover -> cancelled, 2025-11-25 in 0.5s; pinned refuses in 0.5s (McpException); dead silent fails in 1.5s (TimeoutException, unproven); dead garbage fails in 1.5s (TimeoutException, unproven)
PASS 5 auth never selects an era: HTTP 401 -> HttpRequestException, no initialize; HTTP 403 -> HttpRequestException, no initialize; HTTP 400 -> 2025-11-25 (pinned refuses); stdio -32010 -> SDK sends initialize, peer answers -32022 (UnsupportedProtocolVersionException); lab wrapper stops it before initialize (PermissionDeniedException) but lets -32601 fall back; pinned SDK sends no initialize but reports a version mismatch, so the trace classifies -32010
PASS 6 unsupported is not failed: resources unsupported, get_alerts unsupported (no request sent); get_forecast without token failed (-32010), still 2026-07-28
PASS 7 output schema negative case: legacy_peer.py (2025-11-25): SDK accepted it, helper failed it; auth_error_peer.py (2026-07-28): SDK accepted it, helper failed it -> $.temperature_c: expected number; 'conditions' is missing
PASS Migration lab self-test: 7 checks in 9.6s, protocol 2026-07-28, ModelContextProtocol 2.4.1.
```

La ejecución tarda unos 10 segundos, principalmente por el inicio de los procesos de Python. Cada espera
tiene un límite: las sondas a servidores silenciosos agotan el tiempo de espera en 0,5 segundos, los servidores inactivos fallan
en menos de 6 segundos y cada escenario tiene un límite de 30 segundos.

Para conservar los seguimientos de red, pasa una carpeta:

```powershell
dotnet run --no-build -- --trace-dir traces
```

Cada archivo contiene un objeto JSON por mensaje, con `seq`, `dir`
(`client->server` o `server->client`), el estado HTTP para los escenarios HTTP
y el `message` de JSON-RPC. Los seguimientos de C# no se incluyen en el repositorio, porque cada ejecución
comprueba los mismos hechos. Elimina la carpeta cuando hayas terminado.

## Cómo se registra el tráfico de red

El SDK no registra el tráfico de red por sí solo, así que el laboratorio lo registra debajo del cliente:

- **stdio.** `RecordingClientTransport` envuelve `StdioClientTransport`. Registra
  cada `JsonRpcMessage` que envía el cliente y cada mensaje que el SDK
  lee como respuesta.
- **HTTP.** `RecordingHandler`, un `DelegatingHandler` en el `HttpClient` que
  usa `HttpClientTransport`, registra cada cuerpo de solicitud y el estado
  y el cuerpo de la respuesta.

Luego, `ProveRevision` determina la época basándose únicamente en esos mensajes. Un
`initialize` correcto demuestra que es heredado. Un `server/discover` correcto, seguido únicamente por
solicitudes que incluyen `io.modelcontextprotocol/protocolVersion` en `_meta`,
demuestra que es moderno. Cualquier otra cosa queda sin demostrar.

El seguimiento moderno, abreviado. No se envía ningún `initialize`, y cada solicitud
incluye la versión:

```text
client->server {"method":"server/discover","params":{"_meta":{"io.modelcontextprotocol/protocolVersion":"2026-07-28",...}},"id":1}
server->client {"result":{"resultType":"complete","supportedVersions":["2026-07-28"],"capabilities":{"tools":{}},...},"id":1}
client->server {"method":"tools/list","params":{"_meta":{"io.modelcontextprotocol/protocolVersion":"2026-07-28",...}},"id":2}
client->server {"method":"tools/call","params":{"name":"get_forecast",...,"_meta":{"io.modelcontextprotocol/protocolVersion":"2026-07-28",...}},"id":3}
server->client {"result":{"resultType":"complete",...,"structuredContent":{"city":"Seattle","temperature_c":21.5,"conditions":"sunny"},"isError":false},"id":3}
```

El seguimiento de la alternativa con `legacy_peer.py --discover-error method-not-found`:

```text
client->server {"method":"server/discover","params":{"_meta":{"io.modelcontextprotocol/protocolVersion":"2026-07-28",...}},"id":1}
server->client {"error":{"code":-32601,"message":"Method not found"},"id":1}
client->server {"method":"initialize","params":{"protocolVersion":"2025-11-25","capabilities":{},"clientInfo":{...}},"id":2}
server->client {"result":{"protocolVersion":"2025-11-25","capabilities":{"tools":{}},"serverInfo":{"name":"legacy-weather","version":"1.4.0"}},"id":2}
```

## Qué demuestra cada comprobación

Las reglas en **negrita** citan la especificación. Las filas marcadas como *práctica* son decisiones de ingeniería de este
laboratorio, no requisitos de la especificación.

| Comprobación | Qué demuestra | Regla |
| --- | --- | --- |
| 1. Servidor moderno, sin `initialize` | Con `ProtocolVersion` en `null`, el cliente negocia 2026-07-28 con `auth_error_peer.py`. El tráfico de red es exactamente `server/discover`, `tools/list`, `tools/call`. Cada solicitud incluye la versión en `_meta`. `structuredContent` coincide con `outputSchema` y `RequireModern` se acepta. | Un cliente compatible con ambas épocas **DEBERÍA** sondear con `server/discover` antes de cualquier otra solicitud ([stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)). |
| 2. El servidor antiguo permite retroceder | `-32601`, `-32602` y `-32000` en la sonda conducen cada uno a `initialize`. `NegotiatedProtocolVersion` es `2025-11-25`, `get_forecast` sigue funcionando, `ProveRevision` indica que es heredado y `RequireModern` lanza `SilentDowngradeException`. Un resultado vacío de `{}` lanza `JsonException` y no envía ningún `initialize`. | La alternativa **NO DEBE** depender de un código de error específico ([stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)). |
| 3. El cliente fijado rechaza el descenso de versión | Con `ProtocolVersion = "2026-07-28"`, el cliente lanza `McpException` («no admite la versión de protocolo solicitada '2026-07-28'») después de la sonda y antes de `initialize`. El tráfico de red contiene solo `server/discover`, y la prueba no demuestra nada. | Un cliente que solo admite la versión moderna **DEBERÍA** sondear primero para fallar de forma determinista y «mostrar al usuario un error que le permita actuar» ([control de versiones](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#backward-compatibility-with-initialization-based-versions)). |
| 4. Los servidores silenciosos e inactivos tienen límites | Un servidor que ignora la sonda recibe `notifications/cancelled` después del tiempo de espera de `DiscoverProbeTimeout` de 0,5 segundos, luego `initialize` y termina en 2025-11-25. Si está fijado, el mismo servidor falla con `McpException`. Un servidor inactivo, ya sea silencioso o que escriba datos basura, falla con `TimeoutException` en menos de 6 segundos, y su seguimiento no demuestra nada. | Los servidores heredados responden con «errores definidos por la implementación (comúnmente `-32601` o `-32602`) o no responden» ([stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)). El límite de 6 segundos es *práctica*. |
| 5. La autenticación nunca determina la época | Por HTTP, los estados 401 y 403 en la sonda lanzan `HttpRequestException`, y solo se envía `server/discover`. Un 400 vacío permite retroceder a 2025-11-25, mientras que un cliente fijado lo rechaza. Por stdio, el SDK responde a una sonda `-32010` enviando `initialize`. `LabPolicy.ConnectAsync` bloquea ese `initialize` antes de que llegue al tráfico de red y aun así permite que un servidor `-32601` use la alternativa. | Un cliente compatible con ambas épocas **PUEDE** intentar primero una solicitud moderna y, ante `400 Bad Request`, **DEBERÍA** inspeccionar el cuerpo ([Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#backward-compatibility)). Los estados 401 y 403 provienen de la [autorización](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization), no del control de versiones. Negarse a usar la alternativa después de `-32010` es *práctica*: el apartamiento deliberado del laboratorio de la letra de la especificación. |
| 6. «No compatible» no es lo mismo que «fallido» | Contra el servidor antiguo, `resources` no es compatible porque `ServerCapabilities.Resources` es `null` y no se envía ningún `resources/list`. `get_alerts` no es compatible porque `tools/list` no lo incluye y no se envía ningún `tools/call`. Una llamada a `get_forecast` sin el token falla con `-32010`, y el cliente permanece en 2026-07-28 sin ningún `initialize`. | *Práctica.* No compatible significa elegir otra vía. Fallido significa investigar. |
| 7. Caso negativo del esquema de salida | Con `--bad-output`, ambos servidores devuelven `"temperature_c": "warm"` y ningún `conditions`. `CallToolAsync` devuelve ese resultado sin error en ambas épocas. `TryToolAsync` lo valida frente a `outputSchema` e informa `failed`. | Los servidores **DEBEN** devolver resultados estructurados que cumplan el esquema de salida, y los clientes **DEBERÍAN** validarlos ([herramientas](https://modelcontextprotocol.io/specification/2026-07-28/server/tools)). |

Cada comprobación falla por el motivo correcto. Cuando se desactivaron la comprobación de permisos en
`RefusePermissionDowngrade` y la comprobación del esquema, las comprobaciones 5 y 7
fallaron y la ejecución terminó con el código 1:

```text
FAIL 5 auth never selects an era: InvalidOperationException: 401: not classified as permission
FAIL 7 output schema negative case: InvalidOperationException: legacy_peer.py: Outcome { Status = ok, ... }
FAIL Migration lab self-test: 5 auth never selects an era, 7 output schema negative case
```

## Qué hace el SDK 2.4.1

Estos comportamientos se desprenden de las ejecuciones anteriores y de
[`McpClientImpl.cs` en v2.4.1](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/src/ModelContextProtocol.Core/Client/McpClientImpl.cs).
La autoprueba verifica cada uno, así que cualquier cambio del SDK que los altere hará que falle la
ejecución.

- **Cualquier error de JSON-RPC durante la sonda activa la alternativa,** excepto `-32020`, `-32021`,
  y `-32022`
  ([L380-L392](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/src/ModelContextProtocol.Core/Client/McpClientImpl.cs#L380-L392)).
  Eso incluye `-32010`. El SDK no trata los errores de permisos de forma especial,
  por eso el laboratorio envuelve `ConnectAsync`.
- **Los estados HTTP 400 y 404 activan la alternativa. Los demás no**
  ([L393-L408](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/src/ModelContextProtocol.Core/Client/McpClientImpl.cs#L393-L408)).
  Un 401 o un 403 se muestra como `HttpRequestException`, así que por HTTP el SDK
  ya se niega a interpretar un error de permisos como una época.
- **El tiempo de espera agotado de una sonda activa la alternativa**
  ([L409-L414](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/src/ModelContextProtocol.Core/Client/McpClientImpl.cs#L409-L414)).
  El cliente también envía `notifications/cancelled` para la sonda.
- **Un cliente fijado sigue sondeando** y luego lanza `McpException` antes de
  `initialize`
  ([L437-L449](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/src/ModelContextProtocol.Core/Client/McpClientImpl.cs#L437-L449)).
  El mensaje indica que el servidor «parece requerir el intercambio de inicialización»,
  incluso cuando la sonda se rechazó con `-32010`. Lee el seguimiento para encontrar la
  causa real.
- **Un resultado vacío de detección no es una señal para usar la alternativa.** `{}` lanza
  `JsonException` porque faltan miembros obligatorios de `DiscoverResult`. La
  tabla de stdio de la lección considera heredado «un resultado que no es un `DiscoverResult`»,
  y el laboratorio de Python usa la alternativa. En cambio, el cliente de C# falla claramente.
- **El cliente no valida `structuredContent`.** `CallToolAsync`
  devuelve contenido que incumple `outputSchema` sin generar un error. Valídalo
  tú mismo, como hace `TryToolAsync`.
- **El lector de stdio descarta las líneas que no son JSON**
  ([`StreamClientSessionTransport.cs` L166](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/src/ModelContextProtocol.Core/Client/StreamClientSessionTransport.cs#L166)).
  Un par que escribe datos basura parece igual que uno que no responde, y el grabador
  no puede ver esas líneas porque está por encima del analizador.

`SchemaCheck` en `LabPolicy.cs` cubre solo las palabras clave que usan los esquemas del laboratorio:
`type`, `enum`, `required`, `properties`, `items` y el esquema `false`. En
producción, usa un validador completo de JSON Schema 2020-12.

## SIN VERIFICAR

Estos casos no se prueban, así que este README no afirma nada sobre ellos más allá de
lo que indica el código fuente del SDK:

- **`-32022` con una versión común, o sin una versión común.** Los pares
  congelados solo admiten una versión moderna, por lo que no pueden activar la ruta de
  reintento del SDK
  ([L335-L365](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/src/ModelContextProtocol.Core/Client/McpClientImpl.cs#L335-L365)).
- **`-32020` y `-32021` en la sonda.** Ningún par congelado los envía. El
  código fuente vuelve a lanzar ambos errores sin una alternativa
  ([L366-L379](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/src/ModelContextProtocol.Core/Client/McpClientImpl.cs#L366-L379)).
- **HTTP 404, 405, 5xx, redirecciones y tiempos de espera de HTTP.** `http_peer.py` solo
  responde con 400, 401 y 403.
- **Linux y macOS.** La autoprueba solo se superó en Windows. CI la ejecuta en
  `ubuntu-24.04`, que aún no se ha probado en este proyecto.
- **Arranques en frío.** Los pares que responden tienen un
  `DiscoverProbeTimeout` de 10 segundos, como sugiere la [ficha de C#](../../cards/csharp.md).
  No se ha medido la autoprueba en un agente de compilación sobrecargado.
- **OAuth y `subscriptions/listen`.** El laboratorio no cubre ninguno de los dos.

Vuelve a la [descripción general de la lección](../../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Descargo de responsabilidad**:
Este documento ha sido traducido utilizando el servicio de traducción automática [Co-op Translator](https://github.com/Azure/co-op-translator). Aunque nos esforzamos por la precisión, tenga en cuenta que las traducciones automatizadas pueden contener errores o inexactitudes. El documento original en su idioma nativo debe considerarse la fuente autorizada. Para información crítica, se recomienda una traducción profesional humana. No somos responsables de cualquier malentendido o interpretación errónea que surja del uso de esta traducción.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->