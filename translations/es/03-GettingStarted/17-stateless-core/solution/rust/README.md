# Núcleo sin estado en Rust

> Esta lección está dirigida a la [especificación MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Aprende el descubrimiento, los metadatos por llamada, los identificadores explícitos y la
autorización con el SDK oficial de Rust (`rmcp`). Lee la
[lección y la advertencia sobre la identidad solo local](../../README.md) antes de ejecutar HTTP en
modo. Este port tiene las mismas herramientas, el mismo comportamiento de cable y las mismas pruebas que las versiones de Python,
TypeScript y C# .

## Requisitos previos y configuración

Usa Rust 1.100.1 (edición 2024, `rust-version = "1.100"`). El crate fija
`rmcp = "=3.12.1"`; `Cargo.lock` está confirmado en el repositorio, así que siempre pasa `--locked`. En
este directorio:

```powershell
cargo build --locked
```

Compila antes de ejecutar el cliente: inicia el binario hermano `server` desde
la misma `target` carpeta. Solo se necesita Python 3.13.17 con `mcp==2.3.0` para
las pruebas de protocolo compartidas en [Verificación](#verify).

## Ejecuta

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

Espera las mismas líneas, salvo que `Created on A; continued on B` (el orden puede
invertirse). Detén el servidor con Ctrl+C.

## Verificación

Ejecuta esto desde esta carpeta después de `cargo build --locked`. En macOS o Linux,
usa `target/debug/server`.

```powershell
cargo test --locked
python -W error ..\..\test_protocol.py -- target\debug\server
python -W error ..\..\test_transcript.py -- target\debug\server
npx --yes @modelcontextprotocol/inspector@2.17.0 --cli --protocol-era modern `
  --transport stdio --method tools/list target\debug\server
npx --yes @modelcontextprotocol/inspector@2.17.0 --cli --protocol-era modern `
  --transport stdio --method tools/call --tool-name create_basket `
  target\debug\server
```

Espera `4 passed` (pruebas unitarias) y `2 passed` (`tests/wire.rs`) cinco pruebas de Cargo,
cinco pruebas de protocolo aprobadas, una prueba de transcripción aprobada (nueve pasos de cable), y dos
herramientas enumeradas. El `tools/call` resultado contiene un `basket_id` y
`"replica": "stdio"`.

Dirige los arneses de prueba de Python al binario compilado, no a `cargo run`. Cada arnés
espera 15 segundos por respuesta, y una `cargo run` compilación en frío cuenta para
ese tiempo.

## Qué hace y qué no hace rmcp aquí

rmcp 3.12.1 proporciona, sin código adicional en este ejemplo:

- `server/discover` y `_meta` comprobaciones por solicitud. Una versión no compatible
  devuelve `-32022`; si faltan metadatos, devuelve `-32602`
  (`crates/rmcp/src/handler/server.rs`, `validate_request_meta`).
- `resultType: "complete"`, campos de sugerencia de caché y `Mcp-Method`/`Mcp-Name`
  validación de encabezados (`-32020`).
- El ciclo de vida del cliente, los metadatos por solicitud, las rondas MRTR en
  `RunningService::call_tool`y los encabezados HTTP estándar.
- Loopback `Host` y `Origin` comprobaciones; solo se aceptan `localhost` y `127.0.0.1` orígenes
  que usan HTTP.

Este ejemplo implementa:

- **Orden de las herramientas.** `ToolRouter::list_all()` ordena las herramientas por nombre
  (`handler/server/router/tool.rs`), así que `list_tools` se escribe a mano para mantener
  `create_basket` antes de `add_document`. Establece `ttlMs: 0` y
  `cacheScope: "private"`.
- **La `1900-01-01` sonda deliberada.** Con STDIO, el cliente sobrescribe
  `_meta` para una solicitud con `PeerRequestOptions::with_meta`. Con HTTP,
  envía un POST sin procesar: el transporte del SDK agrega `Mcp-Method` solo para
  2026-07-28 o versiones posteriores (`transport/streamable_http_client.rs`,
  `build_request_headers`).
- **Identidad, réplicas y la puerta de enlace.** El middleware de axum aplica los
  tokens de enseñanza y solo acepta orígenes loopback. rmcp copia la solicitud HTTP
  `Parts` al contexto de la solicitud, que es como el controlador lee quién llama.
  Las dos réplicas y la puerta de enlace de round-robin son de axum, no de rmcp.
- **Identificadores.** El almacén, los identificadores aleatorios de 24 bytes, la expiración de cinco minutos y el
  límite de 100 cestas se encuentran en `Store`, compartidos mediante un `Arc`.

Este ejemplo no expone recursos, así que no comprueba que `resources/read`
devuelva `-32602` para un recurso inexistente. Tampoco prueba los resultados MRTR,
`input_required` los resultados `subscriptions/listen`ni la extensión Tasks. rmcp
tiene tipos para todos ellos, pero esta lección no los verifica.

### Notas sobre la toolchain GNU de Windows

Validamos con `x86_64-pc-windows-gnu`, porque la toolchain MSVC necesita
Visual Studio Build Tools. Con la toolchain GNU:

- La `windows-link` dependencia necesita `dlltool`, que requiere un ensamblador
  (`as.exe`) que la toolchain GNU de Rust no incluye. El
  `dlltool` ejecutable de la toolchain se ejecuta `as` desde su propia carpeta, no desde `PATH`, así que copia los
  binutils `as.exe` (de MinGW-w64 y las DLL junto a él) en
  `<toolchain>\lib\rustlib\x86_64-pc-windows-gnu\bin\self-contained`. Si vuelves a ejecutar
  y colocas `as.exe` solo en `PATH` se produjo un error con `CreateProcess`.
- MinGW `dlltool` falla con rutas de más de 260 caracteres. Si la compilación
  indica `Can't open def file`, establece un `CARGO_TARGET_DIR`corto, como
  `C:\t`. Los binarios se guardarán allí en lugar de `target\debug`.

Estos pasos se aplican solo a la toolchain GNU de Windows. No se ejecutaron compilaciones de Linux, macOS ni MSVC
para este ejemplo.

## Diferencias de migración

Estos son los cambios de un servidor y cliente rmcp 2.x de la época de 2025-11-25 a este
ejemplo de 2026-07-28. rmcp 3.0.0 fue la primera versión compatible con 2026-07-28.

- **Inicio del cliente.** En rmcp 2.x, `client_config.serve(transport)` se ejecuta
  `initialize`, y luego `notifications/initialized`. Este cliente llama
  `serve_with_lifecycle` con
  `ClientLifecycleMode::Discover { preferred_versions: vec![V_2026_07_28] }`.
  Envía `server/discover` y selecciona la primera versión preferida que el
  servidor ofrece.
- **Negociación inicial.** Una sesión de 2025-11-25 se negocia una vez. 2026-07-28 no tiene
  negociación inicial. Este servidor solo ofrece 2026-07-28, así que rmcp rechaza una versión heredada
  `initialize` con `-32022`.
- **Metadatos de solicitud.** En 2025-11-25, la sesión incluye la versión y las
  capacidades. Ahora cada solicitud incluye `_meta` con la versión del protocolo,
  la información del cliente y las capacidades del cliente. El servidor rechaza una
  versión (`-32022`) o campos ausentes (`-32602`).
- **HTTP.** Los servidores de 2025-11-25 usan `Mcp-Session-Id`, un flujo GET y
  `with_stateful_mode`. Este servidor no envía un encabezado de sesión. Usa
  `with_legacy_session_mode(false)` (renombrado de `with_stateful_mode`) y
  `with_stateless_protocol_metadata_required(true)`.
- **Estado del servidor.** El estado del controlador solía durar una sesión. Con HTTP, rmcp
  ahora crea un controlador nuevo para cada solicitud, así que el almacén de cestas vive fuera de
  él.
- **Resultados de herramientas.** `call_tool` solía devolver `CallToolResult`. Ahora
  devuelve el formato compatible con MRTR `CallToolResponse`; `.into()` convierte un
  `CallToolResult`.
- **Política de versiones.** La versión solía ser implícita. Ahora
  `supported_protocol_versions()` y `get_info().with_protocol_version(...)`
  indican 2026-07-28. El cliente usa `Discover`, no `Auto`, así que un interlocutor heredado
  es un error, no una degradación silenciosa.

Para saber cómo `Discover` y `Auto` elegir un protocolo, consulta la
[tarjeta de migración de Rust](../../../20-migrate-legacy-peer/cards/rust.md). Para
comparar los modos por tu cuenta, ejecuta el `lifecycle` ejemplo con un interlocutor:

```powershell
cargo run --locked --quiet --example lifecycle -- discover target\debug\server
```

Espera `CONNECTED after ...: protocol 2026-07-28; tools/list -> Ok(2)`. Los
modos son `initialize`, `discover`, `auto`, y `auto-pinned`. Para un interlocutor HTTP,
pasa `http <url>` en lugar de un comando.

Fuentes:

- [notas de la versión rmcp-v3.0.0](https://github.com/modelcontextprotocol/rust-sdk/releases/tag/rmcp-v3.0.0)
  y la [guía de migración de RMCP 3.0](https://github.com/modelcontextprotocol/rust-sdk/discussions/969)
- [versión rmcp-v3.12.1](https://github.com/modelcontextprotocol/rust-sdk/releases/tag/rmcp-v3.12.1)
  y su [registro de cambios](https://github.com/modelcontextprotocol/rust-sdk/blob/rmcp-v3.12.1/crates/rmcp/CHANGELOG.md)
- El [registro de cambios](https://modelcontextprotocol.io/specification/2026-07-28/changelog),
  [ciclo de vida](https://modelcontextprotocol.io/specification/2026-07-28/basic/lifecycle),
  y el [transporte HTTP transmisible por secuencias](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Descargo de responsabilidad**:
Este documento ha sido traducido utilizando el servicio de traducción automática [Co-op Translator](https://github.com/Azure/co-op-translator). Aunque nos esforzamos por la precisión, tenga en cuenta que las traducciones automatizadas pueden contener errores o inexactitudes. El documento original en su idioma nativo debe considerarse la fuente autorizada. Para información crítica, se recomienda una traducción profesional humana. No somos responsables de cualquier malentendido o interpretación errónea que surja del uso de esta traducción.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->