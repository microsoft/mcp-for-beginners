# Migra un par de noviembre y demuestra qué protocolo se ejecutó

> Esta lección se basa en la [especificación MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Actualizar un SDK no indica qué protocolo usa tu conexión. Un
cliente creado para 2026-07-28 aún puede acabar comunicándose con 2025-11-25 con un
servidor antiguo, y nada falla. En este laboratorio, sondearás pares antiguos y nuevos, recurrirás
a la revisión de noviembre solo si lo has permitido y registrarás un seguimiento del tráfico
que demuestra qué revisión se ejecutó.

Imagínalo como una llamada telefónica en la que empiezas preguntando: «¿Hablas el nuevo
dialecto?». Si responden que sí, continúas. Si dicen: «Sí, pero solo
estas versiones», eliges una y mantienes el nuevo dialecto. Si están
confundidos o no responden, cambias al dialecto antiguo, pero solo si tienes
permiso. Y si dicen: «No tienes permiso para llamar a este número»,
no cambias de dialecto. Vas y pides permiso.

## Objetivos de aprendizaje

- Comparar en el tráfico una conexión 2025-11-25 con una conexión 2026-07-28.
- Sondear con `server/discover` y gestionar todos los resultados que define la especificación.
- Crear un cliente que requiera 2026-07-28 y falle de forma explícita en lugar de degradar la versión.
- Excluir los errores de permisos de la lógica de reserva.
- Informar de una función no compatible de forma distinta a una que ha fallado.
- Encontrar las diferencias de migración para Python, TypeScript, C#, Java y Rust, y
  comprobar cada una con una transcripción compartida del tráfico.

## Requisitos previos

Completa primero [las solicitudes sin estado y los identificadores explícitos](../17-stateless-core/README.md)
. Ahí se presentan `server/discover`, por solicitud, `_meta`, y la transcripción compartida del
tráfico que reutiliza este laboratorio.

| Lenguaje | Entorno de ejecución | SDK fijado | Instrucciones |
| --- | --- | --- | --- |
| Python | Python 3.13.17 | `mcp==2.3.0` | [Solución en Python](solution/python/README.md) |
| TypeScript | Node.js 26.14.0 | `@modelcontextprotocol/client` 2.4.0 | [Solución en TypeScript](solution/typescript/README.md) |
| C# | SDK de .NET 10.0.404 | `ModelContextProtocol` 2.4.1 | [Solución en# C](solution/csharp/README.md) |
| Rust | Rust 1.100.1 | `rmcp` 3.12.1 | [Solución en Rust](solution/rust/README.md) |
| Java | Temurin JDK 25.0.5.1+2, Maven 3.9.11 | `io.modelcontextprotocol.sdk:mcp` 2.2.0 | [Solución en Java](solution/java/README.md) |

El laboratorio funciona sin conexión. Cada par es un proceso local y no se necesitan recursos de la nube ni
credenciales. Python es la ruta principal y los pares Python congelados
en [`solution/python`](../../../../03-GettingStarted/20-migrate-legacy-peer/solution/python) sirven a todos los lenguajes. Las soluciones en TypeScript,
C#, Rust y Java manejan esos mismos pares con sus propios SDK y
registran su propio seguimiento. Java SDK 2.2.0 no tiene reserva automática, así que la solución
en Java convierte la degradación en una elección explícita. Cada lenguaje también cuenta con una
[ficha de migración](#language-deltas). Go solo se incluye como referencia.

## Qué cambió entre las revisiones

El [registro de cambios de 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28/changelog)
elimina el `initialize` protocolo de enlace y las sesiones (SEP-2575, SEP-2567). Estas
filas muestran los cambios que puedes observar en el tráfico:

| | 2025-11-25 (antes) | 2026-07-28 (después) |
| --- | --- | --- |
| Inicio | `initialize`, luego `notifications/initialized` | Sonda opcional `server/discover` Dónde se encuentra la versión |
| En el protocolo de enlace, una vez por conexión | En el protocolo de enlace, una vez por conexión | En `_meta` en cada solicitud |
| Identidad del servidor | `serverInfo` en el `initialize` resultado | `io.modelcontextprotocol/serverInfo` en el resultado `_meta` |
| Estado | Una sesión por conexión (`Mcp-Session-Id` en HTTP) | Ninguno; cada solicitud es independiente ([ciclo de vida](https://modelcontextprotocol.io/specification/2026-07-28/basic/lifecycle)) |
| Resultados | Objetos de resultado simples | Incluyen `resultType`, como `"complete"` (SEP-2322); los resultados de lista también incluyen `ttlMs` y `cacheScope` (SEP-2549) |
| Desajuste de versiones | El servidor elige una versión en su respuesta | `-32022` `UnsupportedProtocolVersionError` con `data.supported` ([versionado](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning)) |

En Python, el cambio del servidor es pequeño. `MCPServer` sustituye a `FastMCP`, y el
mismo proceso sigue aceptando el protocolo de enlace de un cliente antiguo. Por eso, un mismo servidor
[`modern_peer.py`](../../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/modern_peer.py), generó los seguimientos de antes
y de después que aparecen a continuación:

```python
from mcp.server import MCPServer

server = MCPServer("modern-weather", version="2.0.0")
```

Los cambios del cliente son donde se ocultan las degradaciones. Las capas creadas manualmente siguen hablando
2025-11-25 con SDK 2.3.0. `Client` sondea de forma predeterminada:

```python
# Before: always 2025-11-25, even on SDK 2.3.0
async with stdio_client(params) as (read, write):
    async with ClientSession(read, write) as session:
        await session.initialize()

# After: probes server/discover first (mode="auto")
async with Client(params) as client:
    print(client.protocol_version)  # 2026-07-28 against modern_peer.py
```

La [ficha de Python](cards/python.md) contiene las versiones de antes y después completas, con la
tabla de modos y los seguimientos capturados.

## Lee el tráfico: antes, después y reserva

Esta es la transcripción anotada del laboratorio. Se basa en los tres seguimientos confirmados
en [`solution/python/traces`](../../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/traces). Cada `→` o `←`
línea es un mensaje JSON-RPC compacto, con `…` los campos recortados.
`→` indica cliente a servidor y `←` indica servidor a cliente.

```text
# BEFORE: 2025-11-25 (before-2025-11-25.jsonl)
# [1] A handshake opens the connection. The version appears once, in params.
→ {"jsonrpc":"2.0","id":1,"method":"initialize","params":{"protocolVersion":"2025-11-25","capabilities":{},"clientInfo":{"name":"migration-lab","version":"1.0.0"}}}
# [2] The server fixes the version for the whole connection.
← {"jsonrpc":"2.0","id":1,"result":{"capabilities":{…},"protocolVersion":"2025-11-25","serverInfo":{"name":"modern-weather","version":"2.0.0"}}}
# [3] The client confirms. The connection is now the session.
→ {"jsonrpc":"2.0","method":"notifications/initialized"}
# [4] Later requests carry no version, so this line alone can't prove the era.
→ {"jsonrpc":"2.0","id":3,"method":"tools/call","params":{"name":"get_forecast","arguments":{"city":"Seattle"}}}
# [5] No resultType.
← {"jsonrpc":"2.0","id":3,"result":{"content":[…],"isError":false,"structuredContent":{"city":"Seattle","temperature_c":21.5,"conditions":"sunny"}}}

# AFTER: 2026-07-28 (after-2026-07-28.jsonl), same server, Client(mode="auto")
# [6] No handshake. The probe carries its own _meta.
→ {"jsonrpc":"2.0","id":1,"method":"server/discover","params":{"_meta":{"io.modelcontextprotocol/protocolVersion":"2026-07-28","io.modelcontextprotocol/clientInfo":{…},"io.modelcontextprotocol/clientCapabilities":{}}}}
# [7] A DiscoverResult: supportedVersions, cache hints, and serverInfo in _meta.
← {"jsonrpc":"2.0","id":1,"result":{"cacheScope":"private","capabilities":{…},"resultType":"complete","supportedVersions":["2026-07-28"],"ttlMs":0,"_meta":{"io.modelcontextprotocol/serverInfo":{…}}}}
# [8] Every request repeats the version, so every line is evidence.
→ {"jsonrpc":"2.0","id":3,"method":"tools/call","params":{"name":"get_forecast","arguments":{"city":"Seattle"},"_meta":{"io.modelcontextprotocol/protocolVersion":"2026-07-28",…}}}
# [9] The same structuredContent, now with resultType.
← {"jsonrpc":"2.0","id":3,"result":{"content":[…],"isError":false,"resultType":"complete","structuredContent":{"city":"Seattle","temperature_c":21.5,"conditions":"sunny"},"_meta":{…}}}

# FALLBACK: a frozen 2025-11-25 peer, legacy allowed (fallback-legacy-peer.jsonl)
# [10] The same probe goes out.
→ {"jsonrpc":"2.0","id":1,"method":"server/discover","params":{"_meta":{"io.modelcontextprotocol/protocolVersion":"2026-07-28",…}}}
# [11] The old server doesn't know the method.
← {"jsonrpc":"2.0","id":1,"error":{"code":-32601,"message":"Method not found"}}
# [12] The recorder writes why it fell back, then the handshake runs.
{"event":"fallback","reason":"server/discover failed with -32601 (Method not found)"}
→ {"jsonrpc":"2.0","id":2,"method":"initialize","params":{"protocolVersion":"2025-11-25",…}}
```

Los archivos de seguimiento también contienen `event` registros como `probe` y `negotiated`.
. Son notas del cliente, no mensajes transmitidos por la red. `prove_revision()` los ignora
y determina la época basándose únicamente en los mensajes.

> [!TIP]
> Esta transcripción es para leer. La que se comprueba automáticamente está
> [`wire-transcript.json`](../../../../03-GettingStarted/17-stateless-core/wire-transcript.json) en la
> lección básica sobre solicitudes sin estado. [`test_transcript.py`](../../../../03-GettingStarted/17-stateless-core/test_transcript.py)
> la reproduce con el servidor de cualquier lenguaje, como se muestra en
> [Comprueba cada lenguaje con una sola transcripción](#check-every-language-against-one-transcript).

## Decide cuándo recurrir a una versión anterior

Las [reglas de compatibilidad retrospectiva de stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)
indican que un cliente compatible con ambas épocas **DEBERÍA** sondear con `server/discover`
antes de cualquier otra solicitud. El resultado determina la época:

```mermaid
flowchart TD
    P["Send server/discover with _meta version 2026-07-28"] --> Q{"What came back?"}
    Q -->|DiscoverResult with a mutual version| M["Modern: use 2026-07-28"]
    Q -->|"-32022 with a supported list"| R{"Mutual modern version?"}
    R -->|Yes, first attempt| P
    R -->|No| N["Fail: no mutual version"]
    Q -->|"-32020 or -32021"| E["Fail: the modern peer refused"]
    Q -->|Permission error, HTTP 401 or 403| A["Fail: fix credentials, never downgrade"]
    Q -->|Any other error, a non-discover result, or stdio silence| L{"Legacy allowed?"}
    L -->|Yes| I["initialize at 2025-11-25"]
    L -->|No| D["Fail loudly: DowngradeRefusedError"]
    M --> T["Trace proves the revision"]
    I --> T
```

La reserva **NO DEBE** depender de un código de error específico, porque los servidores antiguos responden a una solicitud
anterior a la`initialize` desconocida con errores «definidos por la implementación
de uso frecuente (o `-32601` o `-32602`) no responden en absoluto»
([stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)).

### Resultados de stdio

| Resultado de la sonda | Regla de la especificación | SDK de este `negotiate()` | laboratorio 2.3.0 `mode="auto"` | Prueba |
| --- | --- | --- | --- | --- |
| (a) `DiscoverResult` | Moderno. Selecciona una versión de `supportedVersions`. | Moderno | Moderno | `test_discover_success_runs_modern` |
| (b) `-32022` con una versión compatible | Moderno. Usa una versión de la lista; no recurras a una versión anterior. | Reintenta una vez con esa versión | Reintenta una vez | `test_unsupported_version_error_retries_without_fallback` |
| `-32022`, sin versión compatible | Moderno. No recurras a una versión anterior. | `NoMutualVersionError` | Genera un error si `supported` solo enumera versiones modernas; de lo contrario, recurre a una versión anterior | `test_no_mutual_version_never_falls_back` |
| `-32020` o `-32021` | Los errores modernos reconocidos identifican un servidor moderno | `ModernPeerError` | Recurre a una versión anterior | `test_other_modern_errors_never_fall_back` |
| (c) `-32601`, `-32602`, otro error o un resultado que no sea un `DiscoverResult` | Antiguo. Recurre a una versión anterior. | Solo recurre a una versión anterior si está permitido | Recurre a una versión anterior | `test_unrecognized_legacy_replies_fall_back_when_allowed` |
| (d) No hay respuesta dentro del tiempo de espera | Antiguo. Recurre a una versión anterior. | Solo recurre a una versión anterior si está permitido; el tiempo de espera se puede inyectar | Recurre a una versión anterior después de 10 segundos | `test_silent_peer_times_out_then_falls_back_when_allowed` |
| Error de permisos (`-32010`, un código definido por la implementación que usa este laboratorio) | Literalmente, «cualquier otro error», así que es antiguo | `PermissionDeniedError`; nunca recurre a una versión anterior | Recurre a una versión anterior | `test_permission_error_on_the_probe_never_falls_back` |

La columna del SDK se basa en `negotiate_auto` en
`mcp/client/_probe.py` (L52-114). El SDK reintenta ante una versión compatible `-32022` (L72-77)
y envía `initialize` para cualquier otro error JSON-RPC (L80-81). El tiempo de espera de la sonda
es de `DISCOVER_TIMEOUT_SECONDS = 10.0` (`mcp/client/session.py` L68).

La fila de permisos es la única desviación deliberada del texto literal de la
especificación. La página de
[versionado](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#backward-compatibility-with-initialization-based-versions)
dice que todo lo que no sea un error moderno reconocido «identifica a un servidor
antiguo». El laboratorio considera que un error de permisos no aporta pruebas en ningún sentido y
se detiene. Un cliente siempre puede hacerlo: en este caso, un cliente que solo admite versiones modernas
fallaría de todos modos, y enviar una `initialize` sin permiso no soluciona el problema de
permisos.

### Resultados de Streamable HTTP

En HTTP, un cliente compatible con ambas épocas **PUEDE** probar primero una solicitud moderna. En
`400 Bad Request`, **DEBERÍA** inspeccionar el cuerpo: un error moderno reconocido
significa que hay que reintentar o corregir la solicitud, mientras que un cuerpo vacío o no reconocido significa que hay que
recurrir a una versión anterior
([Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#backward-compatibility)).

| Respuesta | Este laboratorio | Prueba |
| --- | --- | --- |
| 400 con cuerpo vacío | Posible servidor antiguo. Solo recurre a una versión anterior si está permitido. | `test_http_empty_400_falls_back_only_when_allowed` |
| 401 o 403 | `PermissionDeniedError`, incluso cuando se permite recurrir a una versión anterior | `test_http_401_and_403_never_trigger_downgrade` |
| 5xx, 405, 3xx o tiempo de espera agotado | `PeerUnavailableError`. Una interrupción del servicio no demuestra que se trate de otra época. | Lo cubre el código de políticas; no hay un par congelado |

La regla de HTTP se refiere a los `400` cuerpos. Un `401` o `403` proviene de la
[autorización](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization),
, no del versionado, así que el laboratorio nunca lo interpreta como indicio de la época. La
política de sondeo del SDK de TypeScript toma la misma decisión. El SDK 2.3.0 `mode="auto"` no lo hace: sobre HTTP,
un 401 sin más se convierte en un error JSON-RPC y el cliente degrada la versión.
`test_sdk_auto_mode_downgrades_on_a_bare_401` registra ese comportamiento para que
puedas ver por qué el laboratorio lo envuelve.

> [!IMPORTANT]
> Una degradación causada por la falta de un token oculta el problema real. El cliente
> se conecta con 2025-11-25 y luego falla, o funciona con menos funciones, y
> nadie revisa las credenciales. Genera errores de permisos antes de considerar
> la época.

## Haz que una degradación silenciosa falle

La matriz de compatibilidad de la especificación indica que un cliente que solo admite versiones modernas falla ante un
servidor antiguo, y que el cliente **DEBERÍA** sondear primero para fallar
de forma determinista y «mostrar al usuario un error que le permita actuar»
([versionado](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#backward-compatibility-with-initialization-based-versions)).
El laboratorio lo garantiza de dos maneras:

1. **Al conectar.** `negotiate(allow_legacy=False)` genera un error
   `DowngradeRefusedError` cuando la sonda indica que el servidor es antiguo.
2. **A partir del seguimiento.** `require_modern(records)` genera un error `SilentDowngradeError`
   a menos que el tráfico muestre un `server/discover` correcto y todas las solicitudes posteriores
   incluyan `2026-07-28` en `_meta`. Úsalo como control de CI.

`test_client_requiring_modern_fails_loudly_on_old_peer` cubre ambos casos.
`test_sdk_pinned_mode_skips_the_probe_so_the_trace_guard_catches_it` muestra
por qué es importante el segundo control: `Client(mode="2026-07-28")` no envía ninguna sonda, así que
el par antiguo ejecuta la `tools/call` antes de que el SDK rechace la respuesta. El seguimiento
muestra que la llamada se ejecutó y `require_modern` lo señala.

## No compatible no significa fallido

Cuando un par no anuncia una capacidad o no incluye una herramienta en la lista, el laboratorio
informa `unsupported` y no envía nada. Un `failed` resultado significa que la solicitud
se envió y algo falló: un error JSON-RPC, `isError`, o un resultado que
incumple el `outputSchema`de la herramienta. Cada caso requiere soluciones distintas. No compatible
significa que hay que elegir otra vía. Si falla, hay que investigar.

La [especificación de herramientas](https://modelcontextprotocol.io/specification/2026-07-28/server/tools)
indica que los servidores **DEBEN** devolver resultados estructurados que se ajusten al esquema de salida
y que los clientes **DEBERÍAN** validarlos. El SDK 2.3.0 los valida en
`call_tool` (`ClientSession.validate_tool_result`, `mcp/client/session.py`
L1118) y genera «Invalid structured content returned by tool» (L1154). El
laboratorio lo registra como `failed`, en ambas épocas.

| Caso | Resultado | Prueba |
| --- | --- | --- |
| `structuredContent` coincide `outputSchema` | `ok` | `test_structured_content_matches_the_output_schema` |
| `structuredContent` no coincide `outputSchema` | `failed` | `test_structured_content_that_breaks_the_schema_is_rejected` |
| Par heredado sin la capacidad de recursos | `unsupported` | `test_unsupported_feature_is_reported_not_failed` |

## Diferencias entre lenguajes

Todos los SDK conservan 2025-11-25 como predeterminado en algún lugar, así que una actualización por sí sola puede
dejarte en la revisión anterior. Esta tabla muestra qué cambiar. Cada ficha contiene
los detalles y las líneas de origen.

| Lenguaje | Antes (estilo 2025-11-25) | Después (2026-07-28) | Trampa al degradar | Origen | Ficha |
| --- | --- | --- | --- | --- | --- |
| Python | `FastMCP`; `stdio_client` + `ClientSession` + `initialize()` | `MCPServer`; `Client(target)` con `mode="auto"` o `mode="2026-07-28"` | Por HTTP, `mode="auto"` degrada ante un 401 sin más; una versión fijada no envía ninguna sonda | [Migración a v2](https://py.sdk.modelcontextprotocol.io/migration/) | [Python](cards/python.md) |
| TypeScript | `@modelcontextprotocol/sdk` 1.x; `server.connect(new StdioServerTransport())`; `client.connect(transport)` | Cliente, servidor y núcleo 2.4.0 más `@modelcontextprotocol/node` 2.1.2; `serveStdio()` o `createMcpHandler()` con `toNodeHandler()`; `versionNegotiation: { mode: 'auto' }` | Un valor predeterminado `connect()` sigue usando el protocolo de enlace de 2025 | [Compatibilidad con 2026-07-28](https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/docs/migration/support-2026-07-28.md) | [TypeScript](cards/typescript.md) |
| C# | HTTP con estado; `ProtocolVersion` se quedó en una revisión anterior | `ProtocolVersion = "2026-07-28"` en las opciones del servidor y del cliente; `WithHttpTransport(o => o.Stateless = true)` | Un cliente sin versión fijada recurre a una versión anterior tras 5 segundos `DiscoverProbeTimeout`, algo que puede pasar inadvertido al iniciar en frío | [versión v2.0.0](https://github.com/modelcontextprotocol/csharp-sdk/releases/tag/v2.0.0) | [C#](cards/csharp.md) |
| Java | `io.modelcontextprotocol.server` y `.client`, incluido el servidor heredado sin estado | `io.modelcontextprotocol.modern.server.McpServer` y `.modern.client.McpClient`; Spring AI `protocol=MODERN` | El modo heredado sin estado no es 2026-07-28; Spring AI sigue en modo heredado si no se configura la opción | [versión v2.2.0](https://github.com/modelcontextprotocol/java-sdk/releases/tag/v2.2.0) | [Java](cards/java.md) |
| Rust | `ServiceExt::serve`; `with_stateful_mode` | `serve_with_lifecycle` con `ClientLifecycleMode::Discover` o `Auto`; `with_legacy_session_mode(false)` | `serve()` sigue ejecutándose `initialize` | [versión rmcp-v3.0.0](https://github.com/modelcontextprotocol/rust-sdk/releases/tag/rmcp-v3.0.0) | [Rust](cards/rust.md) |

Go y Ruby no forman parte de este curso. Las
[notas de referencia de Go y Ruby](cards/reference-go-ruby.md) cubren la versión 1.9.0 de Go
`StreamableHTTPOptions.Stateless` y el bus de suscripciones de Ruby 1.13.0.

> [!NOTE]
> Las filas de diferencias se basan en las notas de versión etiquetadas y el código fuente de cada SDK. La
> transcripción compartida que aparece a continuación se ejecutó en todos los lenguajes el 2026-12-04. Cada ficha
> indica cuáles de sus otros fragmentos ejecutó su autor.

### Comprueba todos los lenguajes con una misma transcripción

El servidor central sin estado de cada lenguaje reproduce la misma secuencia de nueve pasos
[`wire-transcript.json`](../../../../03-GettingStarted/17-stateless-core/wire-transcript.json) con
[`test_transcript.py`](../../../../03-GettingStarted/17-stateless-core/test_transcript.py). Ejecuta cada uno desde
`03-GettingStarted/17-stateless-core/solution/<language>`:

| Lenguaje | Carpeta | Compilación | Prueba de transcripción | Ejecutar aquí |
| --- | --- | --- | --- | --- |
| Python | `python` | `python -m pip install -r requirements.txt` | `python -W error ..\..\test_transcript.py -- python -W error server.py` | Sí: `Ran 1 test`, `OK` |
| TypeScript | `typescript` | `npm ci` luego `npm run build` | `python -W error ..\..\test_transcript.py -- node build\server.js` | Sí, con una solución provisional para stdio (ver más abajo) |
| C# | `dotnet` | `dotnet restore` luego `dotnet build --no-restore` | `python -W error ..\..\test_transcript.py -- dotnet bin\Debug\net10.0\Stateless.dll` | Sí: `Ran 1 test`, `OK` |
| Java | `java` | `mvn -B -ntp clean verify` | `python -W error ..\..\test_transcript.py -- java -jar target\server.jar` | Sí: `Ran 1 test`, `OK` |
| Rust | `rust` | `cargo build --locked` | `python -W error ..\..\test_transcript.py -- target\debug\server` | Sí: `Ran 1 test`, `OK` |

Los comandos usan rutas de Windows. En macOS o Linux, usa barras diagonales.
La CI de ejemplo ejecuta la misma transcripción para los cinco lenguajes.

La transcripción detectó una desviación del SDK. El `serveStdio`
del SDK de TypeScript 2.4.0 deja de comprobar la versión del protocolo después de la primera solicitud moderna, por lo que una
versión no compatible llegó al servidor en lugar de devolver `-32022`. La
solución para TypeScript añade una comprobación etiquetada en cada solicitud. La
[ficha de TypeScript](cards/typescript.md#known-issue-sdk-240-stdio-checks-the-version-only-while-opening)
lo explica.

La [matriz de capacidades](capability-matrix.md) enumera, para cada función y
lenguaje, la prueba que la verifica, los casos que se espera que no sean compatibles
y el motivo por el que una celda figura como NO VERIFICADA.

La [observación remota fechada](remote-observations/README.md) muestra
por qué importa esta distinción: el 5 de diciembre, Microsoft Learn rechazó la detección moderna, mientras que una conexión heredada seleccionada por separado negoció 2025-06-18.
Las capturas no cambian el objetivo de julio del curso. El laboratorio normal sigue sin conexión.
Las capturas no cambian el objetivo de julio del curso. El laboratorio normal sigue sin conexión.

## Los niveles y las herramientas responden a preguntas distintas

- **Niveles del SDK.** En la [lista de SDK](https://modelcontextprotocol.io/docs/sdk),
  Rust y Ruby son de nivel 1, y Java es de nivel 2. Un nivel no garantiza la
  compatibilidad con extensiones: la página de [niveles de SDK](https://modelcontextprotocol.io/community/sdk-tiers)
  indica que las extensiones como Tasks «no son obligatorias para ningún nivel».
- **Tres comprobaciones, tres preguntas.** Una restauración de paquetes responde a «¿Se resuelven las
  versiones fijadas?». Una respuesta correcta de [Inspector 2.18.0](https://github.com/modelcontextprotocol/inspector/releases/tag/2.18.0)
  responde a «¿Respondió este servidor a este cliente en particular?». Una
  [prueba de conformidad ascendente](https://github.com/modelcontextprotocol/conformance)
  satisfactoria responde a «¿Se comporta el servidor como espera ese escenario?».
  Conformance v0.1.16 se publicó el 2026-03-27, antes de la revisión 2026-07-28,
  así que comprueba que un escenario cubra la revisión a la que apuntas. Ninguna
  de las tres te indica qué revisión se usó en una conexión concreta. Eso lo muestra el registro de seguimiento.
  Eso lo muestra el registro de seguimiento.

## Ejecutar el laboratorio

Desde [`solution/python`](solution/python/README.md), instala el SDK fijado
y prueba primero con un par moderno y luego con uno heredado:

```powershell
python -m pip install -r requirements.txt
python -W error probe_client.py --peer modern
python -W error probe_client.py --peer legacy
python -W error probe_client.py --peer legacy --allow-legacy
```

Salida esperada:

```text
Negotiated: modern 2026-07-28 (server/discover returned a DiscoverResult)
get_forecast: ok - structured content matched the output schema {'city': 'Seattle', 'temperature_c': 21.5, 'conditions': 'sunny'}
resources/list: ok - 0 resources
Trace proves: modern 2026-07-28 (server/discover succeeded and every later request carried 2026-07-28)

DowngradeRefusedError: server/discover failed with -32601 (Method not found). The peer may be a 2025-11-25 server, but this client requires 2026-07-28 and won't fall back to initialize.
Trace proves: unproven (requests were answered, but no handshake or discovery succeeded)

Negotiated: legacy 2025-11-25 (server/discover failed with -32601 (Method not found))
get_forecast: ok - structured content matched the output schema {'city': 'Seattle', 'temperature_c': 21.5, 'conditions': 'sunny'}
resources/list: unsupported - the peer doesn't advertise the resources capability
Trace proves: legacy 2025-11-25 (initialize negotiated 2025-11-25)
```

El segundo comando termina con el código 1, intencionalmente. La
[solución de Python](solution/python/README.md) enumera los otros pares: uno silencioso,
uno con datos basura y otro que rechaza la conexión con un error de permisos.

## Verificar

Desde `solution/python`, ejecuta:

```powershell
python -W error -m unittest -v test_migration
```

Se esperan `Ran 25 tests` y `OK`. La suite no necesita conexión a la red, y las pruebas
que esperan a un par silencioso pasan tras un tiempo de espera de 0,5 segundos, en lugar de quedarse dormidas. También
comprueba que:

- Los registros guardados de antes, después y de la alternativa demuestran 2025-11-25,
  2026-07-28 y una alternativa intencional, y una captura nueva coincide con ellos
  (`test_committed_traces_prove_old_and_new`,
  `test_fresh_captures_match_the_committed_traces`).
- El SDK 2.3.0 rechaza una `x-mcp-header` anotación en un `float` parámetro cuando
  registras la herramienta (`test_x_mcp_header_is_validated_at_registration`).
  La [especificación de herramientas](https://modelcontextprotocol.io/specification/2026-07-28/server/tools)
  solo permite la anotación en parámetros enteros, de cadena y booleanos.

El [README de la solución de Python](solution/python/README.md#verify) relaciona las 25
pruebas con aquello que demuestran.

## Procedencia de las fuentes

- Especificación 2026-07-28:
  [compatibilidad retroactiva con stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility),
  [compatibilidad retroactiva con Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#backward-compatibility),
  [versionado](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning),
  [ciclo de vida](https://modelcontextprotocol.io/specification/2026-07-28/basic/lifecycle),
  [`server/discover`](https://modelcontextprotocol.io/specification/2026-07-28/server/discover),
  [herramientas](https://modelcontextprotocol.io/specification/2026-07-28/server/tools),
  y el [registro de cambios](https://modelcontextprotocol.io/specification/2026-07-28/changelog).
- `modelcontextprotocol/python-sdk@v2.3.0`: `src/mcp/client/client.py`,
  `src/mcp/client/_probe.py`, `src/mcp/client/session.py`, y
  `src/mcp/server/mcpserver/tools/base.py`. Las
  [notas de la versión v2.3.0](https://github.com/modelcontextprotocol/python-sdk/releases/tag/v2.3.0)
  describen la validación durante el registro `x-mcp-header` validación (#3620).
- Las fuentes de TypeScript, C#, Java, Rust, Go y Ruby aparecen en cada
  [ficha](#language-deltas).
- Los pares congelados de `solution/python` solo usan la biblioteca estándar para
  sus bytes de protocolo, así que una actualización del SDK no puede cambiar lo que envían.

Volver a la [ruta de aprendizaje del módulo](../README.md#your-learning-path).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Descargo de responsabilidad**:
Este documento ha sido traducido utilizando el servicio de traducción automática [Co-op Translator](https://github.com/Azure/co-op-translator). Aunque nos esforzamos por la precisión, tenga en cuenta que las traducciones automatizadas pueden contener errores o inexactitudes. El documento original en su idioma nativo debe considerarse la fuente autorizada. Para información crítica, se recomienda una traducción profesional humana. No somos responsables de cualquier malentendido o interpretación errónea que surja del uso de esta traducción.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->