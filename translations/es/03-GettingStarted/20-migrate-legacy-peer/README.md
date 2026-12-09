# Migra un par de noviembre y demuestra qué protocolo se ejecutó

> Esta lección se basa en la [especificación MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Actualizar un SDK no te dice qué protocolo usa tu conexión. Un
cliente creado para 2026-07-28 puede seguir comunicándose con un servidor antiguo
mediante 2025-11-25, y nada falla. En este laboratorio, pruebas pares antiguos y
nuevos, recurres a la revisión de noviembre solo cuando lo has permitido y registras
una traza de red que demuestra qué revisión se ejecutó.

Piénsalo como una llamada telefónica en la que empiezas preguntando: «¿Hablas el
dialecto nuevo?». Si responde que sí, continúas. Si dice: «Sí, pero solo
estas versiones», eliges una de ellas y mantienes el dialecto nuevo. Si se
confunde o no responde, cambias al dialecto antiguo, pero solo si tienes
permiso. Y si dice: «No tienes permiso para llamar a este número», no cambias de
dialecto. Vas a pedir permiso.

## Objetivos de aprendizaje

- Comparar en la red una conexión 2025-11-25 con una conexión 2026-07-28.
- Probar con `server/discover` y gestionar todos los resultados definidos por la especificación.
- Crear un cliente que requiera 2026-07-28 y falle claramente en vez de bajar de versión.
- Mantener los errores de permisos fuera de la lógica de compatibilidad.
- Informar de una función no compatible de forma distinta a una que haya fallado.
- Encontrar las diferencias de migración para Python, TypeScript, C#, Java y Rust, y
  comprobar cada una con una transcripción de red compartida.

## Requisitos previos

Completa primero [Solicitudes sin estado y referencias explícitas](../17-stateless-core/README.md).
Presenta `server/discover`, `_meta` por solicitud y la transcripción de red compartida
que se reutiliza en este laboratorio.

| Lenguaje | Entorno de ejecución | SDK fijado | Instrucciones |
| --- | --- | --- | --- |
| Python | Python 3.13.17 | `mcp==2.3.0` | [Solución de Python](solution/python/README.md) |
| TypeScript | Node.js 26.14.0 | `@modelcontextprotocol/client` 2.4.0 | [Solución de TypeScript](solution/typescript/README.md) |
| C# | .NET SDK 10.0.404 | `ModelContextProtocol` 2.4.1 | [Solución de C#](solution/csharp/README.md) |
| Rust | Rust 1.100.1 | `rmcp` 3.12.1 | [Solución de Rust](solution/rust/README.md) |
| Java | Temurin JDK 25.0.5.1+2, Maven 3.9.11 | `io.modelcontextprotocol.sdk:mcp` 2.2.0 | [Solución de Java](solution/java/README.md) |

El laboratorio funciona sin conexión. Cada par es un proceso local; no se necesitan
recursos en la nube ni credenciales. Python es el recorrido principal, y los pares
Python congelados en [`solution/python`](../../../../03-GettingStarted/20-migrate-legacy-peer/solution/python) sirven para todos los lenguajes. Las soluciones de TypeScript,
C#, Rust y Java manejan esos mismos pares con sus propios SDK y
registran sus propias trazas. El SDK de Java 2.2.0 no tiene compatibilidad automática,
así que la solución de Java convierte la degradación en una elección explícita. Cada lenguaje también tiene una
[ficha de migración](#language-deltas). Go es solo una nota de referencia.

## Qué cambió entre las revisiones

El [registro de cambios 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28/changelog)
elimina el protocolo de enlace y las sesiones de `initialize` (SEP-2575, SEP-2567). Estas
filas muestran los cambios que puedes ver en la red:

| | 2025-11-25 (antes) | 2026-07-28 (después) |
| --- | --- | --- |
| Inicio | `initialize`, luego `notifications/initialized` | Sondeo opcional de `server/discover` |
| Dónde se encuentra la versión | En el protocolo de enlace, una vez por conexión | En `_meta` en cada solicitud |
| Identidad del servidor | `serverInfo` en el resultado de `initialize` | `io.modelcontextprotocol/serverInfo` en el resultado `_meta` |
| Estado | Una sesión por conexión (`Mcp-Session-Id` en HTTP) | Ninguno; cada solicitud es independiente ([ciclo de vida](https://modelcontextprotocol.io/specification/2026-07-28/basic/lifecycle)) |
| Resultados | Objetos de resultado simples | Incluyen `resultType`, como `"complete"` (SEP-2322); los resultados de listas también incluyen `ttlMs` y `cacheScope` (SEP-2549) |
| Desajuste de versión | El servidor elige una versión en su respuesta | `-32022` `UnsupportedProtocolVersionError` con `data.supported` ([versionado](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning)) |

En Python, el cambio en el servidor es pequeño. `MCPServer` reemplaza a `FastMCP`, y el
mismo proceso sigue aceptando el protocolo de enlace de un cliente antiguo. Por eso un servidor,
[`modern_peer.py`](../../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/modern_peer.py), generó tanto la traza de antes
como la de después que aparecen abajo:

```python
from mcp.server import MCPServer

server = MCPServer("modern-weather", version="2.0.0")
```

El cambio en el cliente es donde se esconden las degradaciones. Las capas creadas
manualmente siguen usando 2025-11-25 con el SDK 2.3.0. `Client` hace sondeos de forma predeterminada:

```python
# Before: always 2025-11-25, even on SDK 2.3.0
async with stdio_client(params) as (read, write):
    async with ClientSession(read, write) as session:
        await session.initialize()

# After: probes server/discover first (mode="auto")
async with Client(params) as client:
    print(client.protocol_version)  # 2026-07-28 against modern_peer.py
```

La [ficha de Python](cards/python.md) contiene el antes y el después completos, junto con la
tabla de modos y las trazas capturadas.

## Lee la red: antes, después y compatibilidad

Esta es la transcripción anotada del laboratorio. Se ha creado a partir de las tres trazas confirmadas
en [`solution/python/traces`](../../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/traces). Cada línea `→` o `←`
es un mensaje JSON-RPC compacto, con `…` donde se recortaron campos.
`→` va del cliente al servidor y `←` va del servidor al cliente.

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

Los archivos de traza también contienen registros `event` como `probe` y `negotiated`.
Son notas del cliente, no mensajes de red. `prove_revision()` las ignora
y determina la época solo a partir de los mensajes.

> [!TIP]
> Esta transcripción es para leerla. La versión que se comprueba automáticamente está en
> [`wire-transcript.json`](../../../../03-GettingStarted/17-stateless-core/wire-transcript.json), en la
> lección principal sobre solicitudes sin estado. [`test_transcript.py`](../../../../03-GettingStarted/17-stateless-core/test_transcript.py)
> la reproduce con el servidor de cualquier lenguaje, como se muestra en
> [Comprueba todos los lenguajes con una transcripción](#check-every-language-against-one-transcript).

## Decide cuándo recurrir a la compatibilidad

Las [reglas de compatibilidad con versiones anteriores de stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)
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

La compatibilidad **NO DEBE** depender de un código de error específico, porque los servidores antiguos
responden a una solicitud anterior a `initialize` desconocida con «errores definidos por la
implementación (comúnmente `-32601` o `-32602`) o no responden»
([stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)).

### Resultados de stdio

| Resultado del sondeo | Dictamen de la especificación | `negotiate()` de este laboratorio | `mode="auto"` del SDK 2.3.0 | Prueba |
| --- | --- | --- | --- | --- |
| (a) `DiscoverResult` | Moderno. Selecciona una versión de `supportedVersions`. | Moderno | Moderno | `test_discover_success_runs_modern` |
| (b) `-32022` con una versión común | Moderno. Usa una versión de la lista; no recurras a la anterior. | Reintenta una vez con esa versión | Reintenta una vez | `test_unsupported_version_error_retries_without_fallback` |
| `-32022`, sin versión común | Moderno. No recurras a la anterior. | `NoMutualVersionError` | Lanza una excepción si `supported` solo enumera versiones modernas; de lo contrario, recurre a la anterior | `test_no_mutual_version_never_falls_back` |
| `-32020` o `-32021` | Los errores modernos reconocidos identifican un servidor moderno | `ModernPeerError` | Recurre a la anterior | `test_other_modern_errors_never_fall_back` |
| (c) `-32601`, `-32602`, otro error o un resultado que no sea `DiscoverResult` | Antiguo. Recurre a la versión anterior. | Recurre a la anterior solo si está permitido | Recurre a la anterior | `test_unrecognized_legacy_replies_fall_back_when_allowed` |
| (d) No hay respuesta antes del tiempo de espera | Antiguo. Recurre a la versión anterior. | Recurre a la anterior solo si está permitido; el tiempo de espera se puede inyectar | Recurre a la anterior tras 10 segundos | `test_silent_peer_times_out_then_falls_back_when_allowed` |
| Error de permisos (`-32010`, un código definido por la implementación que usa este laboratorio) | Según la letra de la especificación, «cualquier otro error» indica que es antiguo | `PermissionDeniedError`; nunca recurre a la versión anterior | Recurre a la anterior | `test_permission_error_on_the_probe_never_falls_back` |

La columna del SDK se basa en `negotiate_auto` en
`mcp/client/_probe.py` (L52-114). El SDK vuelve a intentarlo si hay un `-32022` común (L72-77)
y envía `initialize` ante cualquier otro error JSON-RPC (L80-81). El tiempo de espera del sondeo
es `DISCOVER_TIMEOUT_SECONDS = 10.0` (`mcp/client/session.py` L68).

La fila de permisos es la única desviación deliberada del laboratorio respecto a la letra de
la especificación. La
[página de versionado](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#backward-compatibility-with-initialization-based-versions)
dice que cualquier cosa que no sea un error moderno reconocido «identifica un servidor
antiguo». El laboratorio considera que un error de permisos no aporta pruebas en ningún sentido y
se detiene. Un cliente siempre puede hacerlo: de todos modos, un cliente que solo admite versiones modernas falla aquí,
y enviar un `initialize` sin permiso no soluciona el
problema de permisos.

### Resultados de Streamable HTTP

En HTTP, un cliente compatible con ambas épocas **PUEDE** probar primero una solicitud moderna. Ante
`400 Bad Request`, **DEBERÍA** inspeccionar el cuerpo: un error moderno reconocido
significa que hay que reintentar o corregir la solicitud, y un cuerpo vacío o no reconocido significa
recurrir a la versión anterior
([Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#backward-compatibility)).

| Respuesta | Este laboratorio | Prueba |
| --- | --- | --- |
| 400 con cuerpo vacío | Posible servidor antiguo. Recurre a la versión anterior solo si está permitido. | `test_http_empty_400_falls_back_only_when_allowed` |
| 401 o 403 | `PermissionDeniedError`, aunque se permita recurrir a la versión anterior | `test_http_401_and_403_never_trigger_downgrade` |
| 5xx, 405, 3xx o tiempo de espera agotado | `PeerUnavailableError`. Una interrupción del servicio no demuestra qué época se usa. | Cubierto por el código de políticas; no hay un par congelado |

La regla de HTTP se refiere a cuerpos `400`. Un `401` o `403` proviene de
[la autorización](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization),
no del versionado, así que el laboratorio nunca lo interpreta como una época. La
política de sondeo del SDK de TypeScript toma la misma decisión. El `mode="auto"` del SDK 2.3.0 no lo hace: a través de HTTP,
un 401 sin más se convierte en un error JSON-RPC y el cliente baja de versión.
`test_sdk_auto_mode_downgrades_on_a_bare_401` registra ese comportamiento para que
veas por qué el laboratorio lo envuelve.

> [!IMPORTANT]
> Una degradación provocada por la falta de un token oculta el problema real. El cliente
> se conecta mediante 2025-11-25 y luego falla, o funciona con menos características, y
> nadie revisa las credenciales. Genera errores de permisos antes de considerar
> la época.

## Haz que una degradación silenciosa falle

La matriz de compatibilidad de la especificación indica que un cliente que solo admite versiones modernas falla ante un servidor
antiguo, y que el cliente **DEBERÍA** sondear primero para que el fallo sea
determinista y «muestre al usuario un error que permita tomar medidas»
([versionado](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#backward-compatibility-with-initialization-based-versions)).
El laboratorio lo aplica de dos maneras:

1. **Al conectarse.** `negotiate(allow_legacy=False)` lanza
   `DowngradeRefusedError` cuando el sondeo indica que el servidor es antiguo.
2. **En la traza.** `require_modern(records)` lanza `SilentDowngradeError`
   a menos que la red muestre un `server/discover` satisfactorio y que todas las solicitudes
   posteriores lleven `2026-07-28` en `_meta`. Úsalo como protección de CI.

`test_client_requiring_modern_fails_loudly_on_old_peer` cubre ambos casos.
`test_sdk_pinned_mode_skips_the_probe_so_the_trace_guard_catches_it` muestra
por qué importa la segunda protección: `Client(mode="2026-07-28")` no envía ningún sondeo, así que
el par antiguo ejecuta `tools/call` antes de que el SDK rechace la respuesta. La traza
muestra que se ejecutó la llamada, y `require_modern` lo detecta.

## No compatible no significa fallido

Cuando un par no anuncia una capacidad o no incluye una herramienta en la lista, el laboratorio
informa `unsupported` y no envía nada. Un resultado `failed` significa que la solicitud
se envió y algo falló: un error JSON-RPC, `isError` o un resultado que
incumple el `outputSchema` de la herramienta. Los dos casos requieren soluciones distintas. Si no se admite,
eliges otra vía. Si falla, investigas.

La [especificación de herramientas](https://modelcontextprotocol.io/specification/2026-07-28/server/tools)
dice que los servidores **DEBEN** devolver resultados estructurados que se ajusten al esquema
de salida, y que los clientes **DEBERÍAN** validarlos. SDK 2.3.0 valida en
`call_tool` (`ClientSession.validate_tool_result`, `mcp/client/session.py`
L1118) y genera "Invalid structured content returned by tool" (L1154). El
laboratorio lo informa como `failed` en ambas eras.

| Caso | Resultado | Prueba |
| --- | --- | --- |
| `structuredContent` coincide con `outputSchema` | `ok` | `test_structured_content_matches_the_output_schema` |
| `structuredContent` incumple `outputSchema` | `failed` | `test_structured_content_that_breaks_the_schema_is_rejected` |
| Par heredado sin la capacidad de recursos | `unsupported` | `test_unsupported_feature_is_reported_not_failed` |

## Diferencias entre lenguajes

Cada SDK conserva 2025-11-25 como valor predeterminado en algún lugar, así que una actualización por sí sola puede
dejarte en la revisión anterior. Esta tabla muestra qué debes cambiar. Cada ficha incluye
los detalles y las líneas de origen.

| Lenguaje | Antes (estilo 2025-11-25) | Después (2026-07-28) | Trampa de reversión | Origen | Ficha |
| --- | --- | --- | --- | --- | --- |
| Python | `FastMCP`; `stdio_client` + `ClientSession` + `initialize()` | `MCPServer`; `Client(target)` con `mode="auto"` o `mode="2026-07-28"` | Por HTTP, `mode="auto"` revierte ante un 401 sin más; un valor fijado no envía ninguna sonda | [Migración a v2](https://py.sdk.modelcontextprotocol.io/migration/) | [Python](cards/python.md) |
| TypeScript | `@modelcontextprotocol/sdk` 1.x; `server.connect(new StdioServerTransport())`; `client.connect(transport)` | Cliente, servidor y núcleo 2.4.0 más `@modelcontextprotocol/node` 2.1.2; `serveStdio()` o `createMcpHandler()` con `toNodeHandler()`; `versionNegotiation: { mode: 'auto' }` | Un valor predeterminado `connect()` sigue usando el protocolo de enlace de 2025 | [Compatibilidad con 2026-07-28](https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/docs/migration/support-2026-07-28.md) | [TypeScript](cards/typescript.md) |
| C# | HTTP con estado; `ProtocolVersion` se mantiene en una revisión anterior | `ProtocolVersion = "2026-07-28"` en las opciones del servidor y del cliente; `WithHttpTransport(o => o.Stateless = true)` | Un cliente sin revisión fijada recurre a la alternativa tras un `DiscoverProbeTimeout` de 5 segundos, que puede pasar inadvertido durante un arranque en frío | [Lanzamiento v2.0.0](https://github.com/modelcontextprotocol/csharp-sdk/releases/tag/v2.0.0) | [C#](cards/csharp.md) |
| Java | `io.modelcontextprotocol.server` y `.client`, incluido el servidor sin estado heredado | `io.modelcontextprotocol.modern.server.McpServer` y `.modern.client.McpClient`; Spring AI `protocol=MODERN` | El modo sin estado heredado no es 2026-07-28; Spring AI sigue usando el modo heredado sin la configuración | [Lanzamiento v2.2.0](https://github.com/modelcontextprotocol/java-sdk/releases/tag/v2.2.0) | [Java](cards/java.md) |
| Rust | `ServiceExt::serve`; `with_stateful_mode` | `serve_with_lifecycle` con `ClientLifecycleMode::Discover` o `Auto`; `with_legacy_session_mode(false)` | `serve()` sigue ejecutando `initialize` | [Lanzamiento rmcp-v3.0.0](https://github.com/modelcontextprotocol/rust-sdk/releases/tag/rmcp-v3.0.0) | [Rust](cards/rust.md) |

Go y Ruby no forman parte de las rutas de este curso. Las
[notas de referencia de Go y Ruby](cards/reference-go-ruby.md) cubren
`StreamableHTTPOptions.Stateless` de Go 1.9.0 y el bus de suscripciones de Ruby 1.13.0.

> [!NOTE]
> Las filas de diferencias se basan en las notas de lanzamiento etiquetadas y el código fuente de cada SDK. La
> transcripción compartida que aparece a continuación se ejecutó en todos los lenguajes el 2026-12-04. Cada ficha
> indica cuáles de sus otros fragmentos ejecutó su autor.

### Comprueba cada lenguaje con una misma transcripción

El servidor principal sin estado de cada lenguaje reproduce los mismos nueve pasos
[`wire-transcript.json`](../../../../03-GettingStarted/17-stateless-core/wire-transcript.json) con
[`test_transcript.py`](../../../../03-GettingStarted/17-stateless-core/test_transcript.py). Ejecuta cada uno desde
`03-GettingStarted/17-stateless-core/solution/<language>`:

| Lenguaje | Carpeta | Compilación | Prueba de transcripción | Ejecútalo aquí |
| --- | --- | --- | --- | --- |
| Python | `python` | `python -m pip install -r requirements.txt` | `python -W error ..\..\test_transcript.py -- python -W error server.py` | Sí: `Ran 1 test`, `OK` |
| TypeScript | `typescript` | `npm ci` y luego `npm run build` | `python -W error ..\..\test_transcript.py -- node build\server.js` | Sí, con una solución provisional para stdio (ver más abajo) |
| C# | `dotnet` | `dotnet restore` y luego `dotnet build --no-restore` | `python -W error ..\..\test_transcript.py -- dotnet bin\Debug\net10.0\Stateless.dll` | Sí: `Ran 1 test`, `OK` |
| Java | `java` | `mvn -B -ntp clean verify` | `python -W error ..\..\test_transcript.py -- java -jar target\server.jar` | Sí: `Ran 1 test`, `OK` |
| Rust | `rust` | `cargo build --locked` | `python -W error ..\..\test_transcript.py -- target\debug\server` | Sí: `Ran 1 test`, `OK` |

Los comandos usan rutas de Windows. En macOS o Linux, usa barras diagonales.
La CI de ejemplo ejecuta la misma transcripción para los cinco lenguajes.

La transcripción detectó una desviación del SDK. `serveStdio` del SDK de TypeScript 2.4.0
deja de comprobar la versión del protocolo después de la primera solicitud moderna, por lo que una
versión no admitida llegó al servidor en vez de devolver `-32022`. La
solución para TypeScript añade una comprobación etiquetada por solicitud. La
[ficha de TypeScript](cards/typescript.md#known-issue-sdk-240-stdio-checks-the-version-only-while-opening)
lo explica.

La [matriz de capacidades](capability-matrix.md) enumera, para cada funcionalidad y
lenguaje, la prueba que la demuestra, los casos que se espera que no se
admitan y el motivo por el que una celda está SIN VERIFICAR.

La [observación remota opcional con fecha](remote-observations/README.md) muestra
por qué importa esta distinción: el 5 de diciembre, Microsoft Learn rechazó el descubrimiento moderno,
mientras que una conexión heredada seleccionada por separado negoció 2025-06-18.
Las capturas no cambian el objetivo de julio del curso. El laboratorio normal sigue sin conexión.

## Los niveles y las herramientas responden preguntas distintas

- **Niveles de SDK.** En la [lista de SDK](https://modelcontextprotocol.io/docs/sdk),
  Rust y Ruby son de nivel 1, y Java es de nivel 2. Un nivel no garantiza
  la compatibilidad con extensiones: la [página de niveles de SDK](https://modelcontextprotocol.io/community/sdk-tiers)
  dice que extensiones como Tasks «no son obligatorias para ningún nivel».
- **Tres comprobaciones, tres preguntas.** Una restauración de paquetes responde «¿Se resuelven las versiones
  fijadas?». Un resultado correcto de [Inspector 2.17.0](https://github.com/modelcontextprotocol/inspector/releases/tag/2.17.0)
  responde «¿Respondió este servidor a este cliente?». Un escenario aprobado de
  [conformidad de origen](https://github.com/modelcontextprotocol/conformance)
  responde «¿Se comporta el servidor como espera ese escenario?».
  Conformance v0.1.16 se publicó el 2026-03-27, antes de la revisión 2026-07-28,
  así que comprueba que un escenario cubra la revisión que tienes como objetivo. Ninguna
  de las tres te dice qué revisión ejecutó una conexión específica. El registro de seguimiento
  sí lo hace.

## Ejecuta el laboratorio

Desde [`solution/python`](solution/python/README.md), instala el SDK fijado
y prueba primero un par moderno y luego uno heredado:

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
uno con datos basura y uno que rechaza la solicitud con un error de permisos.

## Verificación

Desde `solution/python`, ejecuta:

```powershell
python -W error -m unittest -v test_migration
```

Se espera `Ran 25 tests` y `OK`. La suite no necesita conexión de red y las pruebas
que esperan a un par silencioso superan un tiempo de espera de 0.5 segundos en vez de quedarse dormidas. También
comprueba lo siguiente:

- Los registros confirmados de antes, después y reversión demuestran 2025-11-25,
  2026-07-28 y una reversión intencional, y una captura nueva coincide con ellos
  (`test_committed_traces_prove_old_and_new`,
  `test_fresh_captures_match_the_committed_traces`).
- SDK 2.3.0 rechaza una anotación `x-mcp-header` en un parámetro `float` cuando
  registras la herramienta (`test_x_mcp_header_is_validated_at_registration`).
  La [especificación de herramientas](https://modelcontextprotocol.io/specification/2026-07-28/server/tools)
  permite la anotación solo en parámetros enteros, de cadena y booleanos.

El [README de la solución de Python](solution/python/README.md#verify) relaciona las 25
pruebas con lo que demuestran.

## Procedencia de las fuentes

- Especificación 2026-07-28:
  [compatibilidad retroactiva de stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility),
  [compatibilidad retroactiva de Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#backward-compatibility),
  [versionado](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning),
  [ciclo de vida](https://modelcontextprotocol.io/specification/2026-07-28/basic/lifecycle),
  [`server/discover`](https://modelcontextprotocol.io/specification/2026-07-28/server/discover),
  [herramientas](https://modelcontextprotocol.io/specification/2026-07-28/server/tools),
  y el [registro de cambios](https://modelcontextprotocol.io/specification/2026-07-28/changelog).
- `modelcontextprotocol/python-sdk@v2.3.0`: `src/mcp/client/client.py`,
  `src/mcp/client/_probe.py`, `src/mcp/client/session.py` y
  `src/mcp/server/mcpserver/tools/base.py`. Las
  [notas de lanzamiento de v2.3.0](https://github.com/modelcontextprotocol/python-sdk/releases/tag/v2.3.0)
  describen la validación `x-mcp-header` durante el registro (#3620).
- Las fuentes de TypeScript, C#, Java, Rust, Go y Ruby se enumeran en cada
  [ficha](#language-deltas).
- Los pares congelados en `solution/python` solo usan la biblioteca estándar para
  sus bytes de transmisión, así que una actualización del SDK no puede cambiar lo que envían.

Vuelve a la [ruta de aprendizaje del módulo](../README.md#your-learning-path).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Descargo de responsabilidad**:
Este documento ha sido traducido utilizando el servicio de traducción automática [Co-op Translator](https://github.com/Azure/co-op-translator). Aunque nos esforzamos por la precisión, tenga en cuenta que las traducciones automatizadas pueden contener errores o inexactitudes. El documento original en su idioma nativo debe considerarse la fuente autorizada. Para información crítica, se recomienda una traducción profesional humana. No somos responsables de cualquier malentendido o interpretación errónea que surja del uso de esta traducción.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->