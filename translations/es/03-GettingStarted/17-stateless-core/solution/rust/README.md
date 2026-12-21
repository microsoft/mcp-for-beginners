# Núcleo sin estado en Rust

> Esta lección está dirigida a [especificación MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Aprende descubrimiento, metadatos por llamada, identificadores explícitos y entre réplicas
autorización con el SDK oficial de Rust (`rmcp`). Lee la
[lección y la advertencia sobre identidad solo local](../../README.md) antes de ejecutar el modo HTTP
modo. Esta adaptación tiene las mismas herramientas, el mismo comportamiento en el protocolo y las mismas pruebas que las versiones de Python,
TypeScript y C# soluciones.

## Requisitos previos y configuración

Usa Rust 1.100.1 (edición 2024, `rust-version = "1.100"`)La crate fija
`rmcp = "=3.12.1"`; `Cargo.lock` está confirmado en el repositorio, así que pasa siempre `--locked`. En
este directorio:

```powershell
cargo build --locked
```

Compila antes de ejecutar el cliente: este inicia el binario hermano `server` desde
la misma `target` carpeta. Python 3.13.17 con `mcp==2.3.0` solo se necesita para
las pruebas de protocolo compartidas en [Verificar](#verify).

## Ejecutar

```powershell
cargo run --locked --quiet --bin client
```

Salida esperada:

```text
Selected 2026-07-28 with server/discover
Unsupported version rejected: -32022
Discovered 2026-07-28: complete
Cache hints: ttlMs=0, cacheScope=private
Created on stdio; continued on stdio
Documents: guide
```

Para HTTP, deja este servidor en ejecución. Imprime
`{"url":"http://127.0.0.1:8017/mcp"}`; pasa `--port 0` para usar un puerto efímero.

```powershell
cargo run --locked --quiet --bin server -- --http
```

En otra terminal:

```powershell
cargo run --locked --quiet --bin client -- --url http://127.0.0.1:8017/mcp
```

Espera las mismas líneas, aunque `Created on A; continued on B` (el orden puede estar
invertido). Detén el servidor con Ctrl+C.

## Verificar

Ejecuta estos comandos desde esta carpeta después de `cargo build --locked`. En macOS o Linux,
usa `target/debug/server`.

```powershell
cargo test --locked
python -W error ..\..\test_protocol.py -- target\debug\server
python -W error ..\..\test_transcript.py -- target\debug\server
npx --yes @modelcontextprotocol/inspector@2.18.0 --cli --protocol-era modern `
  --transport stdio --method tools/list target\debug\server
npx --yes @modelcontextprotocol/inspector@2.18.0 --cli --protocol-era modern `
  --transport stdio --method tools/call --tool-name create_basket `
  target\debug\server
```

Espera `4 passed` (unitarias) y `2 passed` (`tests/wire.rs`) de Cargo, cinco
pruebas de protocolo correctas, una prueba de transcripción correcta (nueve pasos de protocolo)y dos
herramientas enumeradas. El `tools/call` resultado contiene un `basket_id` y
`"replica": "stdio"`.

Apunta los programas de prueba de Python al binario compilado, no a `cargo run`. Cada programa de prueba
espera 15 segundos por respuesta, y una `cargo run` compilación en frío cuenta para
ese tiempo de espera.

## Qué hace rmcp y qué no hace aquí

rmcp 3.12.1 proporciona, sin código adicional en este ejemplo:

- `server/discover` y comprobaciones por solicitud `_meta` Una versión no compatible
  devuelve `-32022`; los metadatos faltantes devuelven `-32602`
  (`crates/rmcp/src/handler/server.rs`, `validate_request_meta`).
- `resultType: "complete"`, campos de sugerencia de caché y `Mcp-Method`/`Mcp-Name`
  validación de encabezados (`-32020`).
- El ciclo de vida del cliente, los metadatos por solicitud, las rondas MRTR en
  `RunningService::call_tool`y los encabezados HTTP estándar.
- Bucle local `Host` y `Origin` comprobaciones; solo se aceptan `localhost` y `127.0.0.1` orígenes
  que usan HTTP.

Este ejemplo implementa:

- **Orden de las herramientas.** `ToolRouter::list_all()` ordena las herramientas por nombre
  (`handler/server/router/tool.rs`), por lo que `list_tools` está escrito a mano para mantener
  `create_basket` antes de `add_document`. Establece `ttlMs: 0` y
  `cacheScope: "private"`.
- **La deliberada `1900-01-01` sonda.** Por STDIO, el cliente sobrescribe
  `_meta` para una solicitud con `PeerRequestOptions::with_meta`. Por HTTP,
  envía un POST sin procesar: el transporte del SDK añade `Mcp-Method` solo para
  2026-07-28 o versiones posteriores (`transport/streamable_http_client.rs`,
  `build_request_headers`).
- **Identidad, réplicas y la puerta de enlace.** El middleware de axum impone los
  tokens didácticos y acepta solo orígenes de bucle local. rmcp copia la solicitud HTTP
  `Parts` al contexto de la solicitud, que es como el manejador lee quién llama.
  Las dos réplicas y la puerta de enlace round-robin son axum, no rmcp.
- **Identificadores.** El almacén, los identificadores aleatorios de 24 bytes, la caducidad de cinco minutos y el
  límite de 100 cestas están en `Store`, compartido mediante un `Arc`.

Este ejemplo no expone recursos, así que no comprueba que `resources/read`
devuelva `-32602` para un recurso inexistente. Tampoco ejercita los resultados MRTR,
`input_required` ni la extensión Tasks. rmcp `subscriptions/listen`tiene tipos para todos ellos, pero esta lección no los verifica.
tiene tipos para todos ellos, pero esta lección no los verifica.

### Notas sobre la cadena de herramientas GNU de Windows

Validamos con `x86_64-pc-windows-gnu`, porque la cadena de herramientas MSVC requiere
Visual Studio Build Tools. Con la cadena de herramientas GNU:

- La `windows-link` dependencia requiere `dlltool`, que requiere un ensamblador
  (`as.exe`) que la cadena de herramientas GNU de Rust no incluye. El
  `dlltool` ejecutable de la cadena de herramientas `as` se ejecuta desde su propia carpeta, no desde `PATH`, así que copia una distribución de MinGW-w64
  binutils `as.exe` (y los DLL junto a él) en
  `<toolchain>\lib\rustlib\x86_64-pc-windows-gnu\bin\self-contained`. Una nueva ejecución
  que puso `as.exe` solo en `PATH` falló con `CreateProcess`.
- MinGW `dlltool` falla con rutas de más de 260 caracteres. Si la compilación
  informa `Can't open def file`, establece un `CARGO_TARGET_DIR`corto, como
  `C:\t`. Los binarios se almacenarán allí en lugar de `target\debug`.

Estos pasos solo se aplican a la cadena de herramientas GNU de Windows. No se ejecutaron compilaciones para Linux, macOS ni MSVC
para este ejemplo.

## Diferencias de migración

Estos son los cambios de un servidor y cliente rmcp 2.x de la época de 2025-11-25 a este
ejemplo 2026-07-28. rmcp 3.0.0 fue la primera versión compatible con 2026-07-28.

- **Inicio del cliente.** En rmcp 2.x, `client_config.serve(transport)` se ejecuta
  `initialize`, luego `notifications/initialized`. Este cliente llama a
  `serve_with_lifecycle` con
  `ClientLifecycleMode::Discover { preferred_versions: vec![V_2026_07_28] }`.
  Envía `server/discover` y selecciona la primera versión preferida que el
  servidor enumera.
- **Intercambio de protocolo.** Una sesión 2025-11-25 se negocia una sola vez. 2026-07-28 no tiene
  intercambio de protocolo. Este servidor solo enumera 2026-07-28, así que rmcp rechaza un protocolo heredado
  `initialize` con `-32022`.
- **Metadatos de solicitud.** En 2025-11-25, la sesión incluye la versión y las
  capacidades. Ahora cada solicitud incluye `_meta` con la versión del protocolo,
  la información del cliente y las capacidades del cliente. El servidor rechaza una
  versión (`-32022`) o campos faltantes (`-32602`).
- **HTTP.** Los servidores 2025-11-25 usan `Mcp-Session-Id`, un flujo GET y
  `with_stateful_mode`. Este servidor no envía ningún encabezado de sesión. Usa
  `with_legacy_session_mode(false)` (cuyo nombre cambió de `with_stateful_mode`) y
  `with_stateless_protocol_metadata_required(true)`.
- **Estado del servidor.** El estado del manejador solía durar una sesión. Por HTTP, rmcp
  ahora crea un manejador nuevo por solicitud, así que el almacén de cestas vive fuera de
  él.
- **Resultados de herramientas.** `call_tool` solían devolver `CallToolResult`. Ahora
  devuelve el resultado compatible con MRTR `CallToolResponse`; `.into()` convierte un
  `CallToolResult`.
- **Política de versiones.** La versión solía ser implícita. Ahora
  `supported_protocol_versions()` y `get_info().with_protocol_version(...)`
  indican 2026-07-28. El cliente usa `Discover`, no `Auto`, así que un par heredado
  es un error, no una degradación silenciosa.

Para saber cómo `Discover` y `Auto` elegir un protocolo, consulta la
[tarjeta de migración de Rust](../../../20-migrate-legacy-peer/cards/rust.md). Para
comparar los modos tú mismo, ejecuta el `lifecycle` ejemplo contra un par:

```powershell
cargo run --locked --quiet --example lifecycle -- discover target\debug\server
```

Espera `CONNECTED after ...: protocol 2026-07-28; tools/list -> Ok(2)`. Los
modos son `initialize`, `discover`, `auto`y `auto-pinned`. Para un par HTTP
, pasa `http <url>` en lugar de un comando.

Fuentes:

- [notas de la versión rmcp-v3.0.0](https://github.com/modelcontextprotocol/rust-sdk/releases/tag/rmcp-v3.0.0)
  y la [guía de migración de RMCP 3.0](https://github.com/modelcontextprotocol/rust-sdk/discussions/969)
- [versión rmcp-v3.12.1](https://github.com/modelcontextprotocol/rust-sdk/releases/tag/rmcp-v3.12.1)
  y su [registro de cambios](https://github.com/modelcontextprotocol/rust-sdk/blob/rmcp-v3.12.1/crates/rmcp/CHANGELOG.md)
- El [registro de cambios de la especificación](https://modelcontextprotocol.io/specification/2026-07-28/changelog),
  [ciclo de vida](https://modelcontextprotocol.io/specification/2026-07-28/basic/lifecycle),
  y [transporte HTTP en streaming](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Descargo de responsabilidad**:
Este documento ha sido traducido utilizando el servicio de traducción automática [Co-op Translator](https://github.com/Azure/co-op-translator). Aunque nos esforzamos por la precisión, tenga en cuenta que las traducciones automatizadas pueden contener errores o inexactitudes. El documento original en su idioma nativo debe considerarse la fuente autorizada. Para información crítica, se recomienda una traducción profesional humana. No somos responsables de cualquier malentendido o interpretación errónea que surja del uso de esta traducción.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->