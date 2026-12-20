# Tarjeta de migración de Rust

> Esta lección está dirigida a la [especificación MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Usa esta tarjeta para migrar un par MCP de Rust de la revisión 2025-11-25 a la
2026-07-28 con el SDK oficial, `rmcp` 3.12.1. Abarca cómo un cliente
selecciona una revisión, los tipos de respuesta compatibles con MRTR y dónde
reside el estado del servidor. No incluye ejercicios de extensiones.

Los enlaces de origen apuntan a la
[`rmcp-v3.12.1` etiqueta](https://github.com/modelcontextprotocol/rust-sdk/tree/rmcp-v3.12.1/crates/rmcp/src).
Las rutas son relativas a `crates/rmcp/src`.

## Elige el punto de entrada

- **Cliente.** `ServiceExt::serve` sigue ejecutando el protocolo de enlace `initialize`
  heredado (`service/client.rs`, línea 746). Para usar 2026-07-28, llama a
  `ClientServiceExt::serve_with_lifecycle` (línea 768) con un
  `ClientLifecycleMode` (líneas 749–762). Las
  [notas de la versión rmcp-v3.0.0](https://github.com/modelcontextprotocol/rust-sdk/releases/tag/rmcp-v3.0.0)
  dicen que los clientes «optan por este ciclo de vida con `serve_with_lifecycle` y
  `ClientLifecycleMode::Discover` o `Auto`".
- **Servidor.** Devuelve las versiones que admites desde
  `ServerHandler::supported_protocol_versions`. Si la lista no contiene una versión
  durante el protocolo de enlace, rmcp rechaza `initialize` con `-32022`
  (`service/server.rs`, `negotiate_protocol_version`, líneas 478–505). A través de
  HTTP, usa `StreamableHttpServerConfig::with_legacy_session_mode(false)`
  (renombrado de `with_stateful_mode` en
  [#999](https://github.com/modelcontextprotocol/rust-sdk/pull/999)).

## Cómo Discover y Auto seleccionan una revisión

Ambos modos envían `server/discover` primero, mediante `discover_startup`
(`service/client.rs`, líneas 1070–1190):

- La `_meta` de la solicitud nombra cada entrada de `preferred_versions` por turno.
  La versión en `ClientConfig::with_protocol_version` no se usa aquí.
- En un `DiscoverResult`, rmcp elige la primera versión preferida que el
  servidor enumera (`select_protocol_version`, línea 326). Si no hay ninguna coincidencia,
  devuelve `NoCompatibleProtocolVersion` (línea 1126). Un
  `preferred_versions` vacío devuelve `NoPreferredProtocolVersion` (línea 1083).
- En `-32022`, rmcp vuelve a intentarlo con la siguiente versión preferida que
  `data.supported` enumera el error, o devuelve `NoCompatibleProtocolVersion`
  (línea 1169).
- Una respuesta satisfactoria que no sea un `DiscoverResult`, como `{}`, devuelve
  `ExpectedInitResult` (línea 1143). Ninguno de los dos modos recurre a una versión anterior.
- Cualquier otro error JSON-RPC correlacionado marca al par como heredado (línea 1187),
  excepto `-32021` y `-32020`, que son rechazos modernos
  (`is_modern_rejection_code`, línea 973). Los errores de transporte se devuelven; no se
  tratan como heredados.
- Con Streamable HTTP, una respuesta 4xx a `server/discover` se convierte en un error JSON-RPC correlacionado. rmcp conserva el error propio del servidor o genera
  para un cuerpo vacío o de texto sin formato. Los códigos 401 y 403 siguen siendo errores de transporte `-32600`
  líneas 412–454
  (`transport/streamable_http_client.rs`, `legacy_discover_response`,
  Los modos solo difieren en lo que ocurre a continuación).

líneas 886–964 (`service/client.rs`,
nunca envía):

- **`Initialize`** . Ejecuta el `server/discover`protocolo de enlace con la versión `initialize`
  versión. `ClientConfig` devuelve el error de un par heredado:
- **`Discover { preferred_versions }`** «El modo Discover no recurre a una versión anterior»
  línea 902 (. No tiene un tiempo de espera integrado,)así que sigue esperando a un par que no responde.
  ejecuta
- **`Auto { preferred_versions, legacy_version }`** después de una respuesta heredada. Si falla, devuelve `initialize` con ambos
  errores `LegacyFallbackFailed` líneas 924–937
  . También recurre a una versión anterior si el par no responde en (10 segundos), línea 764
  , y luego ignora una (`DEFAULT_AUTO_DISCOVER_TIMEOUT`respuesta Discover tardía)líneas 939–951
  . La alternativa (usa)si es `initialize` , de lo contrario usa la
  `legacy_version` versión `Some`líneas 926–928 y 941–943 `ClientConfig` La
  (versión predeterminada es).

, que es `ClientConfig` , líneas 156–159 y 176 `ProtocolVersion::LATEST`. Esa revisión no tiene
2026-07-28 (`model.rs`protocolo de enlace, así que una alternativa sin versión fijada)envía
con `Auto` . Fíjala con `initialize` , línea 201
`"protocolVersion": "2026-07-28"`. El tiempo de espera de 10 segundos no se puede configurar mediante
`legacy_version: Some(ProtocolVersion::LATEST_WITH_INITIALIZE)` (2025-11-25,
`model.rs`línea 862)Selección medida
`serve_with_lifecycle` (Ejecutamos cada modo frente a los pares congelados de la lección con el).

### ejemplo de la

solución principal sin estado de Rust `lifecycle`
Las primeras cinco filas usan
[. Las filas HTTP](../../17-stateless-core/solution/rust/README.md).
usan `legacy_peer.py --discover-error <reply>`. Una fecha es la revisión que
se `http_peer.py --discover-status <status>`indicó; cualquier otro valor es el error de
inicio. `peer_info().protocol_version` dio el mismo resultado con y sin una versión fijada
Respuesta del par `Auto` Sin resultado después de 20 s
`legacy_version`.

| 2025-11-25 después de 10 s | `Initialize` | `Discover` | `Auto` |
| --- | --- | --- | --- |
| `method-not-found` | 2025-11-25 | `-32601` | 2025-11-25 |
| `invalid-params` | 2025-11-25 | `-32602` | 2025-11-25 |
| `implementation-defined` | 2025-11-25 | `-32000` | 2025-11-25 |
| `empty-result` | 2025-11-25 | `ExpectedInitResult` | `ExpectedInitResult` |
| `silent` | 2025-11-25 | HTTP 400, cuerpo vacío | HTTP 401 |
| HTTP 403 | 2025-11-25 | `-32600` | 2025-11-25 |
| Servidor Rust 17 | 2025-11-25 | `AuthRequired` | `AuthRequired` |
| Fijar la versión importa en el tráfico de red, no en esta tabla. Como alternativa, sin versión fijada | 2025-11-25 | `InsufficientScope` | `InsufficientScope` |
| `modern_peer.py` | 2025-11-25 | 2026-07-28 | 2026-07-28 |
| envía | `-32022` | 2026-07-28 | 2026-07-28 |

con `Auto`
, y con una versión fijada `initialize` envía 2025-11-25. `"protocolVersion": "2026-07-28"`Qué significa esto para tu cliente: `Auto`
retrocede a cualquier error que parezca heredado, incluidos

y

- `Auto` , y también si el par responde lentamente. Después del inicio, comprueba `-32602` y registra o rechaza una degradación.
  `-32000`no retrocede ante HTTP 401 o 403, así que un intermediario de autenticación no puede obligarlo
  `peer_info().protocol_version` a usar el protocolo de enlace heredado.
- `Auto` nunca retrocede, pero no agota el tiempo de espera si el par no responde.
  Envuelve
- `Discover` en
  Un `serve_with_lifecycle` cliente no puede conectarse a un servidor que solo admita 2026-07-28. `tokio::time::timeout`.
- El cliente HTTP existente de Rust usa Discover `Initialize` en la lección 06 llama a

## con

[`calculator-httpclient`](../../../../../03-GettingStarted/06-http-streaming/solution/rust/calculator-httpclient/src/main.rs)
a través de `serve_with_lifecycle` líneas 20–27
`ClientLifecycleMode::Discover { preferred_versions: vec![V_2026_07_28] }`
. Imprime la revisión `StreamableHttpClientTransport` (seleccionada de)líneas 32 y 40
. Su llamada a `peer_info()` (líneas 14–18)no afecta a la selección de Discover.
`with_protocol_version(V_2026_07_28)` Como no tiene alternativa, falla con todos los pares heredados. Con (, termina con) para una respuesta 400 vacía,
para

401 y
`http_peer.py`para 403. Su prueba de humo comprueba que las `-32600` solicitudes son `AuthRequired` , luego
, con `InsufficientScope` , por solicitud
y sin `server/discover`, `tools/list`Tipos de respuesta compatibles con MRTR `tools/call`Servidor
`Mcp-Method`, `Mcp-Protocol-Version: 2026-07-28`devuelve `_meta`, no
`Mcp-Session-Id`.

## , línea 639

- **y.** `ServerHandler::call_tool` devuelven `CallToolResponse`y
  `CallToolResult` (`handler/server.rs`líneas 511 y 553). `get_prompt` es
  `read_resource` , o `GetPromptResponse` , líneas 105–113 `ReadResourceResponse`
  (, y convierte con). `CallToolResponse` línea 115 `Complete`, `InputRequired`. rmcp solo envía
  `Task` (`model/mrtr.rs`a pares 2026-07-28), líneas 86–113 `CallToolResult` Cliente
  `.into()` (responde)rondas `input_required` a través de tu
  (`handler/server.rs`, hasta).
- **, y.** `RunningService::call_tool` devuelve un `input_required` final
  , línea 2417; `ClientHandler`, línea 53 `DEFAULT_MRTR_MAX_ROUNDS` (10)envía una ronda y trata una respuesta
  MRTR o de tarea como inesperada `CallToolResult` (`service/client.rs`línea 1832
  `model/mrtr.rs`. Para inspeccionar la respuesta sin procesar, usa). `Peer::call_tool` línea 1583
  El servidor de la lección 17 solo devuelve (resultados. No prueba)ni
  `call_tool_once` (Mantén el estado fuera del controlador por solicitud).

Las notas de la versión rmcp-v3.0.0 dicen: «RMCP crea un controlador nuevo por `Complete` solicitud, así que el estado persistente debe residir fuera del controlador». La
`InputRequired` documentación añade que las solicitudes 2026-07-28 «siempre se `Task`.

## atienden sin estado», independientemente de la configuración de sesión heredada

, líneas 227–230
El servidor de la lección 17 guarda sus canastas en un
`StreamableHttpServerConfig` un
y lo clona en cada controlador desde la fábrica de servicios
(`transport/streamable_http_server/tower.rs`en).

Cada controlador está vinculado a quien lo creó, así que un cliente que cambia `Store` (entre réplicas conserva su canasta y los demás usuarios no pueden acceder a ella.
`Arc<Mutex<HashMap>>`) Niveles y extensiones
(`replica_app` Rust es de nivel 1 en la
[`src/lib.rs`](../../../../../03-GettingStarted/17-stateless-core/solution/rust/src/lib.rs)):

```rust
let service = StreamableHttpService::new(
    move || Ok(BasketServer::new(store.clone(), replica)),
    LocalSessionManager::default().into(),
    config,
);
```

lista del SDK
La

## página de niveles del SDK

indica que los SDK de nivel 1 «implementan todas las funciones no experimentales» y que [«las extensiones del protocolo](https://modelcontextprotocol.io/docs/sdk).
como Tasks y MCP Apps [no son obligatorias para ningún](https://modelcontextprotocol.io/community/sdk-tiers)
nivel». rmcp 3.12.1 incluye tipos para la
extensión, pero esta lección no las prueba. No afirmes que Rust admite extensiones (basándote en esta tarjeta.) Ejecuta el ejercicio con pares antiguos
El `io.modelcontextprotocol/tasks`
ejercicio de Rust con pares antiguos
ejecuta las pruebas de pares antiguos y modernos de la lección frente a los pares Python congelados. Desde

## , ejecuta

y espera 13 pruebas aprobadas en cuatro binarios. [Las pruebas confirman la tabla de selección medida y añaden lo siguiente:](../solution/rust/README.md) devuelve el error del par heredado después de enviar solo
, así que nunca degrada silenciosamente./{{242}}
`03-GettingStarted\20-migrate-legacy-peer\solution\rust`{{243}}
`cargo test --locked` {{244}}

{{245}}

- **`Discover`** {{246}}
  `server/discover`{{247}}
- **`Auto`** envía `initialize` y selecciona 2025-11-25 para `-32601`,
  `-32602`, `-32000`, un HTTP 400 vacío y 10 segundos de silencio. También
  recurre a `-32010` de la sonda. Frente a un par moderno estricto, eso
  termina en `LegacyFallbackFailed` con ambos errores.
- Después de que `Auto` recurre a `initialize` no tiene tiempo de espera, así que envuelve el inicio en
  `tokio::time::timeout` en ambos modos.
- rmcp no valida `structuredContent` frente a `outputSchema` en el
  cliente, así que el ejercicio sí lo `try_tool` hace.

## Ejecuta la comprobación de paridad

Usa Rust 1.100.1 y Python 3.13.17 con `mcp==2.3.0`. Desde
`03-GettingStarted\17-stateless-core\solution\rust`:

```powershell
cargo build --locked
cargo test --locked
python -W error ..\..\test_protocol.py -- target\debug\server
python -W error ..\..\test_transcript.py -- target\debug\server
```

Se espera:

- **Cargo:** `4 passed` (pruebas unitarias) y `2 passed` (`tests/wire.rs`).
- **Prueba del protocolo:** `Ran 5 tests` y `OK`.
- **Prueba de transcripción:** `Ran 1 test` y `OK`. La prueba reproduce los nueve pasos
  de la transcripción compartida del protocolo de comunicación.

Para reproducir una fila de la tabla de selección, ejecuta el `lifecycle` ejemplo con un modo
modo (`initialize`, `discover`, `auto`, o `auto-pinned`) y un par:

```powershell
cargo run --locked --quiet --example lifecycle -- auto `
  python ..\..\..\20-migrate-legacy-peer\solution\python\legacy_peer.py `
  --discover-error invalid-params
```

Se espera `CONNECTED after 0.2s: protocol 2025-11-25; tools/list -> Ok(1)`. Con
`discover`, se espera `ERROR after 0.1s: JSON-RPC error: -32602: Invalid request
parameters` y código de salida 1. Los tiempos varían.

Para un par HTTP, inicia `http_peer.py` en una terminal. Imprime
`Serving http://127.0.0.1:<port>/mcp`. En una segunda terminal, pasa esa URL:

```powershell
python ..\..\..\20-migrate-legacy-peer\solution\python\http_peer.py `
  --discover-status 400
```

```powershell
cargo run --locked --quiet --example lifecycle -- auto `
  http http://127.0.0.1:<port>/mcp
```

Para ejecutar la prueba rápida del cliente de la lección 06, desde
`03-GettingStarted\06-http-streaming\solution\rust\calculator-httpclient`:

```powershell
cargo test --locked
```

Se espera `1 passed` desde `tests/smoke.rs`.

Estas comprobaciones cubren la detección, el sobre por solicitud y los errores de versión,
las sugerencias de caché con un orden fijo de herramientas, un identificador asociado al llamante a través de dos
réplicas y la selección del ciclo de vida frente a pares congelados. No cubren las rondas de
MRTR `input_required` , `subscriptions/listen`, los recursos ni ninguna
extensión.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Descargo de responsabilidad**:
Este documento ha sido traducido utilizando el servicio de traducción automática [Co-op Translator](https://github.com/Azure/co-op-translator). Aunque nos esforzamos por la precisión, tenga en cuenta que las traducciones automatizadas pueden contener errores o inexactitudes. El documento original en su idioma nativo debe considerarse la fuente autorizada. Para información crítica, se recomienda una traducción profesional humana. No somos responsables de cualquier malentendido o interpretación errónea que surja del uso de esta traducción.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->