# Ficha de migración de Rust

> Esta lección se centra en [la especificación MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Usa esta ficha para migrar un par MCP de Rust de la revisión 2025-11-25 a
2026-07-28 con el SDK oficial, `rmcp` 3.12.1. Explica cómo un cliente
selecciona una revisión, los tipos de respuesta compatibles con MRTR y dónde reside
el estado del servidor. No incluye ejercicios de extensiones.

Los enlaces a las fuentes apuntan a la
[`rmcp-v3.12.1` etiqueta](https://github.com/modelcontextprotocol/rust-sdk/tree/rmcp-v3.12.1/crates/rmcp/src).
Las rutas son relativas a `crates/rmcp/src`.

## Elige el punto de entrada

- **Cliente.** `ServiceExt::serve` sigue ejecutando la negociación heredada de `initialize`
  conexión (`service/client.rs`, línea 746). Para usar 2026-07-28, llama a
  `ClientServiceExt::serve_with_lifecycle` (línea 768) con un
  `ClientLifecycleMode` (líneas 749–762). Las
  [notas de la versión rmcp-v3.0.0](https://github.com/modelcontextprotocol/rust-sdk/releases/tag/rmcp-v3.0.0)
  indican que los clientes «activan este ciclo de vida con `serve_with_lifecycle` y
  `ClientLifecycleMode::Discover` o `Auto`".
- **Servidor.** Devuelve las versiones compatibles desde
  `ServerHandler::supported_protocol_versions`. Si la lista no contiene ninguna versión
  con negociación de conexión, rmcp rechaza `initialize` con `-32022`
  (`service/server.rs`, `negotiate_protocol_version`, líneas 478–505). Para
  HTTP, usa `StreamableHttpServerConfig::with_legacy_session_mode(false)`
  (antes llamado `with_stateful_mode` en
  [#999](https://github.com/modelcontextprotocol/rust-sdk/pull/999)).

## Cómo seleccionan una revisión Discover y Auto

Ambos modos envían primero `server/discover` mediante `discover_startup`
(`service/client.rs`, líneas 1070–1190):

- El campo `_meta` de la solicitud indica cada entrada de `preferred_versions` por turno.
  La versión en `ClientConfig::with_protocol_version` no se usa aquí.
- Ante un `DiscoverResult`, rmcp elige la primera versión preferida que el
  servidor enumera (`select_protocol_version`, línea 326). Si ninguna coincide,
  devuelve `NoCompatibleProtocolVersion` (línea 1126). Un
  `preferred_versions` vacío devuelve `NoPreferredProtocolVersion` (línea 1083).
- Ante `-32022`, rmcp vuelve a intentar con la siguiente versión preferida que el
  `data.supported` del error enumera, o devuelve `NoCompatibleProtocolVersion`
  (línea 1169).
- Una respuesta correcta que no sea un `DiscoverResult`, como `{}`, devuelve
  `ExpectedInitResult` (línea 1143). Ninguno de los modos recurre al comportamiento alternativo.
- Cualquier otro error JSON-RPC correlacionado marca al par como heredado (línea 1187),
  excepto `-32021` y `-32020`, que son rechazos modernos
  (`is_modern_rejection_code`, línea 973). Los errores de transporte se devuelven, no
  se tratan como heredados.
- En Streamable HTTP, una respuesta 4xx a `server/discover` se convierte en un error
  JSON-RPC correlacionado. rmcp conserva el error del servidor o genera `-32600`
  si el cuerpo está vacío o es texto sin formato. 401 y 403 siguen siendo errores de transporte
  (`transport/streamable_http_client.rs`, `legacy_discover_response`,
  líneas 412–454).

Los modos solo difieren en lo que sucede después (`service/client.rs`,
líneas 886–964):

- **`Initialize`** nunca envía `server/discover`. Ejecuta la `initialize`
  negociación de conexión con la versión `ClientConfig` .
- **`Discover { preferred_versions }`** devuelve el error de un par heredado:
  «El modo Discover no recurre al comportamiento alternativo» (línea 902). No tiene un tiempo de espera integrado,
  por lo que sigue esperando si el par no responde.
- **`Auto { preferred_versions, legacy_version }`** ejecuta `initialize` después de una
  respuesta heredada. Si eso falla, devuelve `LegacyFallbackFailed` con ambos
  errores (líneas 924–937). También recurre al comportamiento alternativo si el par no responde en
  10 segundos (`DEFAULT_AUTO_DISCOVER_TIMEOUT`, línea 764), y después ignora una
  respuesta tardía de discover (líneas 939–951). El comportamiento alternativo de `initialize` usa
  `legacy_version` si es `Some`, o bien la versión `ClientConfig` de
  (líneas 926–928 y 941–943).

La versión de `ClientConfig` es por defecto `ProtocolVersion::LATEST`, que corresponde a 2026-07-28
2026-07-28 (`model.rs`, líneas 156–159 y 176). Esa revisión no tiene
negociación de conexión, por lo que un `Auto` sin versión fijada recurre al comportamiento alternativo y envía `initialize` con
`"protocolVersion": "2026-07-28"`. Fíjala con
`legacy_version: Some(ProtocolVersion::LATEST_WITH_INITIALIZE)` (2025-11-25,
`model.rs`, línea 201). El tiempo de espera de 10 segundos no se puede configurar mediante
`serve_with_lifecycle` (línea 862).

### Selección medida

Ejecutamos todos los modos contra los pares congelados de la lección con el ejemplo `lifecycle`
de la
[solución principal sin estado de Rust](../../17-stateless-core/solution/rust/README.md).
Las primeras cinco filas usan `legacy_peer.py --discover-error <reply>`. Las filas HTTP
usan `http_peer.py --discover-status <status>`. Una fecha es la revisión
que `peer_info().protocol_version` notificó; cualquier otro valor es el
error de inicio. `Auto` dio el mismo resultado con y sin un valor fijado de
`legacy_version`.

| Respuesta del par | `Initialize` | `Discover` | `Auto` |
| --- | --- | --- | --- |
| `method-not-found` | 2025-11-25 | `-32601` | 2025-11-25 |
| `invalid-params` | 2025-11-25 | `-32602` | 2025-11-25 |
| `implementation-defined` | 2025-11-25 | `-32000` | 2025-11-25 |
| `empty-result` | 2025-11-25 | `ExpectedInitResult` | `ExpectedInitResult` |
| `silent` | 2025-11-25 | Sin resultado después de 20 s | 2025-11-25 después de 10 s |
| HTTP 400, cuerpo vacío | 2025-11-25 | `-32600` | 2025-11-25 |
| HTTP 401 | 2025-11-25 | `AuthRequired` | `AuthRequired` |
| HTTP 403 | 2025-11-25 | `InsufficientScope` | `InsufficientScope` |
| `modern_peer.py` | 2025-11-25 | 2026-07-28 | 2026-07-28 |
| Servidor Rust de la lección 17 | `-32022` | 2026-07-28 | 2026-07-28 |

Fijar la versión importa en las comunicaciones, no en esta tabla. Al recurrir al comportamiento alternativo, `Auto`
sin fijar envía `initialize` con `"protocolVersion": "2026-07-28"`, y si está fijado, `Auto`
envía 2025-11-25.

Qué significa esto para tu cliente:

- `Auto` cambia a una versión anterior ante cualquier error que parezca heredado, incluidos `-32602` y
  `-32000`, y ante un par lento. Después del inicio, comprueba
  `peer_info().protocol_version` y registra o rechaza un cambio a una versión anterior.
- `Auto` no cambia a una versión anterior ante HTTP 401 o 403, por lo que un intermediario de autenticación no puede obligarlo
  a usar la negociación heredada.
- `Discover` nunca cambia a una versión anterior, pero no agota el tiempo de espera si el par no responde.
  Envuelve `serve_with_lifecycle` en `tokio::time::timeout`.
- Un cliente `Initialize` no puede conectarse a un servidor que solo admita 2026-07-28.

## El cliente HTTP de Rust existente usa Discover

[`calculator-httpclient`](../../../../../03-GettingStarted/06-http-streaming/solution/rust/calculator-httpclient/src/main.rs)
de la lección 06 llama a `serve_with_lifecycle` con
`ClientLifecycleMode::Discover { preferred_versions: vec![V_2026_07_28] }`
sobre `StreamableHttpClientTransport` (líneas 20–27). Imprime la revisión
seleccionada a partir de `peer_info()` (líneas 32 y 40). Su llamada a
`with_protocol_version(V_2026_07_28)` de (líneas 14–18) no afecta
la selección de Discover.

Como no tiene comportamiento alternativo, falla con todos los pares heredados. Ante
`http_peer.py`, termina con `-32600` para un 400 vacío, `AuthRequired` para
401 y `InsufficientScope` para 403. Su prueba de comprobación verifica que las
solicitudes sean `server/discover`, `tools/list`, luego `tools/call`, con
`Mcp-Method`, `Mcp-Protocol-Version: 2026-07-28`, un `_meta`por solicitud y sin
`Mcp-Session-Id`.

## Tipos de respuesta compatibles con MRTR

- **Servidor.** `ServerHandler::call_tool` devuelve `CallToolResponse`, no
  `CallToolResult` (`handler/server.rs`, línea 639). `get_prompt` y
  `read_resource` devuelven `GetPromptResponse` y `ReadResourceResponse`
  (líneas 511 y 553). `CallToolResponse` es `Complete`, `InputRequired`, o
  `Task` (`model/mrtr.rs`, líneas 105–113), y `CallToolResult` convierte con
  `.into()` (línea 115). rmcp envía `input_required` solo a pares 2026-07-28
  (`handler/server.rs`, líneas 86–113).
- **Cliente.** `RunningService::call_tool` responde a `input_required` rondas
  mediante tu `ClientHandler`, hasta un máximo de `DEFAULT_MRTR_MAX_ROUNDS` (10), y
  devuelve un `CallToolResult` (`service/client.rs`final, línea 2417;
  `model/mrtr.rs`, línea 53). `Peer::call_tool` envía una ronda y considera inesperada
  una respuesta MRTR o de tarea (línea 1832). Para inspeccionar la respuesta sin procesar, usa
  `call_tool_once` (línea 1583).

El servidor de la lección 17 solo devuelve resultados `Complete` . No ejercita
`InputRequired` ni `Task`.

## Mantén el estado fuera del manejador de cada solicitud

Las notas de la versión rmcp-v3.0.0 dicen: «RMCP crea un manejador nuevo por cada
solicitud, por lo que el estado persistente debe residir fuera del manejador». La documentación de
`StreamableHttpServerConfig` añade que las solicitudes 2026-07-28 «siempre se
atienden sin estado», independientemente de la configuración de sesión heredada
(`transport/streamable_http_server/tower.rs`, líneas 227–230).

El servidor de la lección 17 mantiene sus cestas en un `Store` (un
`Arc<Mutex<HashMap>>`) y lo clona en cada manejador de la fábrica de servicios
(`replica_app` en
[`src/lib.rs`](../../../../../03-GettingStarted/17-stateless-core/solution/rust/src/lib.rs)):

```rust
let service = StreamableHttpService::new(
    move || Ok(BasketServer::new(store.clone(), replica)),
    LocalSessionManager::default().into(),
    config,
);
```

Cada identificador está vinculado a quien lo creó, por lo que un cliente que se desplaza
entre réplicas conserva su cesta y otros clientes no pueden usarla.

## Nivel y extensiones

Rust es de nivel 1 en la [lista de SDK](https://modelcontextprotocol.io/docs/sdk).
La [página de niveles de SDK](https://modelcontextprotocol.io/community/sdk-tiers)
indica que los SDK de nivel 1 «implementan todas las funciones no experimentales» y que
«las extensiones de protocolo (como Tasks y MCP Apps) no son obligatorias para ningún
nivel». rmcp 3.12.1 tiene tipos para la extensión `io.modelcontextprotocol/tasks`
, pero esta lección no los prueba. No afirmes que Rust admite extensiones
basándote en esta ficha.

## Ejecuta el ejercicio de pares antiguos

El [ejercicio de pares antiguos de Rust](../solution/rust/README.md) ejecuta las pruebas
old-peer/modern-peer de la lección contra los pares congelados de Python. Desde
`03-GettingStarted\20-migrate-legacy-peer\solution\rust`, ejecuta
`cargo test --locked` y espera 13 pruebas superadas en cuatro binarios.

Las pruebas confirman la tabla de selección medida y añaden lo siguiente:

- **`Discover`** devuelve el error del par heredado después de enviar únicamente
  `server/discover`, por lo que nunca cambia a una versión anterior sin avisar.
- **`Auto`** envía `initialize` y selecciona 2025-11-25 para `-32601`,
  `-32602`, `-32000`, una respuesta HTTP 400 vacía y 10 segundos de silencio. También
  recurre a `-32010` de la sonda. Frente a un par moderno estricto, eso
  termina en `LegacyFallbackFailed` con ambos errores.
- Después de que `Auto` recurre a una alternativa, `initialize` no tiene tiempo de espera, así que envuelve el inicio en
  `tokio::time::timeout` en ambos modos.
- rmcp no valida `structuredContent` frente a `outputSchema` en el
  cliente, así que el ejercicio sí lo hace mediante `try_tool`.

## Ejecutar la comprobación de paridad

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
  de la transcripción compartida del protocolo.

Para reproducir una fila de la tabla de selección, ejecuta el ejemplo `lifecycle` con un
  modo (`initialize`, `discover`, `auto` o `auto-pinned`) y un par:

```powershell
cargo run --locked --quiet --example lifecycle -- auto `
  python ..\..\..\20-migrate-legacy-peer\solution\python\legacy_peer.py `
  --discover-error invalid-params
```

Se espera `CONNECTED after 0.2s: protocol 2025-11-25; tools/list -> Ok(1)`. Con
`discover`, se espera `ERROR after 0.1s: JSON-RPC error: -32602: Invalid request
parameters` y el código de salida 1. Los tiempos varían.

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

Para ejecutar la prueba de humo del cliente de la lección 06, desde
`03-GettingStarted\06-http-streaming\solution\rust\calculator-httpclient`:

```powershell
cargo test --locked
```

Se espera `1 passed` de `tests/smoke.rs`.

Estas comprobaciones cubren el descubrimiento, el sobre por solicitud y los errores de versión,
las indicaciones de caché con un orden fijo de herramientas, un identificador vinculado a quien llama en dos
réplicas y la selección del ciclo de vida frente a pares congelados. No cubren
las rondas MRTR `input_required`, `subscriptions/listen`, los recursos ni ninguna
extensión.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Descargo de responsabilidad**:
Este documento ha sido traducido utilizando el servicio de traducción automática [Co-op Translator](https://github.com/Azure/co-op-translator). Aunque nos esforzamos por la precisión, tenga en cuenta que las traducciones automatizadas pueden contener errores o inexactitudes. El documento original en su idioma nativo debe considerarse la fuente autorizada. Para información crítica, se recomienda una traducción profesional humana. No somos responsables de cualquier malentendido o interpretación errónea que surja del uso de esta traducción.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->