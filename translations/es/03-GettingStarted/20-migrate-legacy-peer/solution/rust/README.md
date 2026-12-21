# Ejercicio con pares antiguos en Rust

> Esta lección tiene como objetivo [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Este proyecto de Cargo ejecuta el ejercicio de pares antiguos de la lección/y pares modernos con el
SDK oficial de Rust, `rmcp` 3.12.1. Las pruebas inician los pares de Python congelados en
[`../python`](../../../../../../03-GettingStarted/20-migrate-legacy-peer/solution/python), se conectan con cada modo del ciclo de vida de rmcp y registran
todos los mensajes JSON-RPC. Demuestran qué revisión se ejecutó, fallan ante una
degradación silenciosa e informan de una función no compatible de forma distinta a un fallo.
Lee primero la [lección](../../README.md) y la
[tarjeta de migración a Rust](../../cards/rust.md) .

## Requisitos previos

- Rust 1.100.1 (edición 2024, `rust-version = "1.100"`). El crate fija
  `rmcp = "=3.12.1"`, y `Cargo.lock` está confirmado en el repositorio, así que pasa siempre
  `--locked`.
- Python 3.13 en `PATH` como `python`. Los pares solo usan la biblioteca estándar,
  así que no hay nada que instalar. Para usar otro intérprete, establece la `PYTHON`
  variable de entorno con su ruta.

Las pruebas HTTP usan el transporte reqwest de rmcp sin TLS, así que la compilación no
necesita un compilador de C. En la cadena de herramientas GNU de Windows, sigue las
[notas sobre la cadena de herramientas GNU de Windows](../../../17-stateless-core/solution/rust/README.md#windows-gnu-toolchain-notes)
de la lección 17.

## Ejecutar las pruebas

Desde esta carpeta:

```powershell
cargo test --locked
```

Espera cuatro líneas de resultados, una por cada binario de prueba:

```text
test result: ok. 2 passed; 0 failed; ... (src\lib.rs unit tests)
test result: ok. 2 passed; 0 failed; ... (tests\http.rs)
test result: ok. 4 passed; 0 failed; ... (tests\outcomes.rs)
test result: ok. 5 passed; 0 failed; ... (tests\selection.rs)
```

`tests\selection.rs` tarda unos 13 segundos, porque `Auto` espera 10 segundos
a que responda un par silencioso antes de recurrir a la alternativa. Cada inicio se ejecuta con
un límite de tiempo, así que un par defectuoso hace que falle una prueba en vez de bloquearse.

## Contenido del proyecto

- [`src/lib.rs`](../../../../../../03-GettingStarted/20-migrate-legacy-peer/solution/rust/src/lib.rs) contiene los auxiliares. Estos reflejan
  [`probe_client.py`](../../../../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/probe_client.py):
  - `Recording` envuelve cualquier transporte de cliente de rmcp y escribe cada mensaje en un
    `Trace`, con la misma `{"dir", "message"}` estructura que los registros de Python.
  - `connect` llama a `serve_with_lifecycle` dentro de `tokio::time::timeout`.
  - `refuse_downgrade` falla a menos que rmcp haya seleccionado 2026-07-28.
  - `prove_revision` y `require_modern` determinan únicamente a partir del registro qué
    revisión se ejecutó.
  - `try_tool` y `try_resources` devuelven `ok`, `unsupported`, o `failed`.
  - `check_output` comprueba `structuredContent` frente al
    `outputSchema`de la herramienta. Abarca `type`, `properties`, `required`, y `items`,
    lo cual basta para la herramienta de esta lección. En producción, usa un validador completo de JSON Schema
    .
- [`tests/selection.rs`](../../../../../../03-GettingStarted/20-migrate-legacy-peer/solution/rust/tests/selection.rs) explica cómo `Discover` y `Auto`
  seleccionan una revisión.
- [`tests/http.rs`](../../../../../../03-GettingStarted/20-migrate-legacy-peer/solution/rust/tests/http.rs) abarca las respuestas de Streamable HTTP.
- [`tests/outcomes.rs`](../../../../../../03-GettingStarted/20-migrate-legacy-peer/solution/rust/tests/outcomes.rs) abarca los resultados no compatibles y fallidos
  y el esquema de salida.

Los pares son:

| Par | Comportamiento |
| --- | --- |
| `auth_error_peer.py` con `WEATHER_TOKEN=let-me-in` | Servidor estricto 2026-07-28. Rechaza `initialize` con `-32022`. Sin el token, `get_forecast` devuelve `-32010`. |
| `legacy_peer.py --discover-error <reply>` | Servidor congelado 2025-11-25 que solo tiene la `tools` capacidad. `<reply>` determina cómo responde `server/discover`. |
| `broken_peer.py --mode silent` | Lee las solicitudes y nunca responde. |
| `http_peer.py --discover-status <status>` | Servidor congelado de Streamable HTTP 2025-11-25 que responde `server/discover` con `<status>`. |

## Qué demuestra cada prueba

| Prueba | Qué demuestra | Regla de la especificación |
| --- | --- | --- |
| `discover_runs_2026_07_28_against_a_modern_peer` | `Discover` selecciona 2026-07-28. El tráfico usa `server/discover`, `tools/list`, `tools/call`, sin `initialize`. `get_forecast` devuelve `structuredContent` que coincide con su `outputSchema`, y `require_modern` acepta el registro. | Un cliente compatible con ambas épocas "**DEBERÍA** sondear con `server/discover` antes de enviar cualquier otra solicitud" ([stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)). |
| `auto_falls_back_where_discover_fails_loudly` | Frente a `-32601`, `-32602`, y `-32000`, `Discover` devuelve el error del par tras enviar únicamente `server/discover`. `Auto` envía `initialize` en 2025-11-25, selecciona 2025-11-25 y `refuse_downgrade` lo detecta. Un resultado `{}` detiene ambos modos con `ExpectedInitResult`. Frente al par moderno, `Auto` también selecciona 2026-07-28. | "La alternativa **NO DEBE** depender de un código de error específico" ([stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)). Un cliente que solo admite versiones modernas falla ante un servidor antiguo: "En stdio, los clientes **DEBERÍAN** enviar `server/discover` primero para fallar de forma determinista; luego, el cliente presenta al usuario un error que permite actuar" ([versionado](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#backward-compatibility-with-initialization-based-versions)). |
| `unpinned_auto_asks_initialize_for_2026_07_28` | Sin `legacy_version`, la alternativa `initialize` solicita 2026-07-28, la `ClientConfig` versión. El par antiguo sigue respondiendo con 2025-11-25. | Comportamiento del SDK. Consulta [la tarjeta](../../cards/rust.md#how-discover-and-auto-select-a-revision). |
| `require_modern_rejects_a_legacy_trace` | La protección del registro rechaza un registro 2025-11-25 aunque la llamada a la herramienta haya funcionado. Una llamada fallida `Discover` deja un registro sin demostrar, que la protección también rechaza. | La misma regla de versionado: presenta un error que permita actuar; no continúes en silencio. |
| `silent_peers_are_bounded` | `Auto` recurre a la alternativa tras 10 segundos de silencio. `Discover` nunca termina por sí solo, así que el límite del llamador (3 segundos aquí) lo detiene. Después de que `Auto` recurra a la alternativa, espera a `initialize` sin límite propio, así que el par inactivo solo se detiene con el límite del llamador (13 segundos aquí). | Un par que «no responde dentro de un tiempo razonable» es antiguo ([stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)). |
| `http_401_and_403_stop_both_modes_without_a_fallback` | Un 401 o 403 en `server/discover` detiene ambos modos, con el `WWW-Authenticate` desafío de `auth_challenge()`. Ninguno envía `initialize`. | 401 y 403 provienen de [autorización](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization), no del versionado, así que no demuestran la época (política de la lección). |
| `http_empty_400_fails_discover_and_lets_auto_fall_back` | rmcp convierte un 400 vacío en `-32600`. `Discover` lo devuelve; `Auto` recurre a la alternativa 2025-11-25. | Un cliente compatible con ambas épocas "**PUEDE** detectar qué época implementa el servidor intentando primero una solicitud moderna. En `400 Bad Request`, el cliente **DEBERÍA** inspeccionar el cuerpo de la respuesta antes de recurrir a la alternativa" ([Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#backward-compatibility)). |
| `missing_features_are_unsupported_and_never_sent` | El par antiguo no tiene la `resources` capacidad ni la `get_alerts` herramienta. Ambas son `unsupported`, y el tráfico no contiene `resources/list` y solo tiene una `tools/call`, para `get_forecast`. | Ambas partes **DEBEN** «Usar únicamente capacidades que se hayan negociado correctamente» ([ciclo de vida 2025-11-25](https://modelcontextprotocol.io/specification/2025-11-25/basic/lifecycle#operation)). |
| `a_call_error_is_a_failure_not_a_downgrade` | Sin el token, `get_forecast` devuelve `-32010`. El resultado es `failed`, el cliente permanece en 2026-07-28 y nada envía `initialize`, en ninguno de los modos. | Solo el sondeo determina la época. Una llamada fallida no permite investigarla (política de la lección). |
| `a_guarded_discover_fails_both_modes` | Cuando el par rechaza `server/discover` con `-32010`, `Discover` devuelve `-32010`. `Auto` lo trata como antiguo, envía `initialize`y devuelve `LegacyFallbackFailed` con `-32010` y el `-32022`. | Cualquier cosa que no sea un error moderno reconocido «identifica un servidor antiguo» ([versionado](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#backward-compatibility-with-initialization-based-versions)). La política de la lección no recurre a la alternativa ante un error de permisos; en Rust, usa `Discover` para ello. |
| `output_that_breaks_the_schema_is_a_failure` | Con `--bad-output`, el `call_tool` de rmcp devuelve el valor incorrecto `structuredContent` como si fuera un éxito. `try_tool` informa `failed`, en ambas épocas. | «Los servidores **DEBEN** proporcionar resultados estructurados que se ajusten a este esquema. Los clientes **DEBERÍAN** validar los resultados estructurados según este esquema» ([herramientas](https://modelcontextprotocol.io/specification/2026-07-28/server/tools)). |

Las dos pruebas unitarias de `src/lib.rs` comprueban `check_output` y que
`prove_revision` marca una solicitud sin la versión 2026-07-28 `_meta` .

## Qué hace y qué no hace rmcp

Observamos estos comportamientos en rmcp 3.12.1. Las líneas del código fuente están en la
[tarjeta de migración a Rust](../../cards/rust.md).

- `Discover` nunca recurre a la alternativa. Devuelve el error del par y no tiene
  un límite de tiempo propio.
- `Auto` recurre a la alternativa ante cualquier error JSON-RPC del sondeo, excepto los errores modernos
  , `-32022`, `-32021`y `-32020`. Las pruebas lo muestran para `-32601`,
  `-32602`, `-32000`, `-32600` (HTTP)y `-32010`. También recurre a la alternativa tras
  10 segundos de silencio. Ese tiempo de espera no se puede configurar.
- Después de que `Auto` recurra a la alternativa, la `initialize` solicitud no tiene límite de tiempo. Envuelve
  el inicio en `tokio::time::timeout` ambos modos.
- Un éxito que no sea un `DiscoverResult`, como `{}`, detiene ambos modos
  con `ExpectedInitResult`. La tabla de stdio de la lección clasifica esa respuesta como antigua, así que
  no recurre a la alternativa cuando la lección indica que podría hacerlo. `Auto` no recurre a la alternativa cuando la lección indica que podría hacerlo.
- Por HTTP, un 401 o 403 sigue siendo un error de transporte, así que `Auto` no
  degrada la versión. `auth_challenge()` devuelve el `WWW-Authenticate` valor en ambos casos,
  pero `is_authorization_required()` solo es `true` para 401.
- rmcp no valida `structuredContent` según `outputSchema` en el
  cliente. Valídalo tú mismo, como `try_tool` hace.

## NO VERIFICADO

- **Otras plataformas.** Solo ejecutamos las pruebas en Windows con la
  `x86_64-pc-windows-gnu` cadena de herramientas. No se
  probaron las compilaciones para Linux, macOS y MSVC.
- **Formato y análisis estático.** `rustfmt` y `clippy` no estaban instalados en la
  cadena de herramientas de validación, así que `cargo fmt --check` y `cargo clippy` no se
  ejecutaron.
- **No cubierto.** Las pruebas no ejercitan un `-32022` reintento,
  `-32020` ni `-32021` las rondas de MRTR `input_required` ni la extensión
  Tasks. Ningún par congelado de esta lección genera esas respuestas.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Descargo de responsabilidad**:
Este documento ha sido traducido utilizando el servicio de traducción automática [Co-op Translator](https://github.com/Azure/co-op-translator). Aunque nos esforzamos por la precisión, tenga en cuenta que las traducciones automatizadas pueden contener errores o inexactitudes. El documento original en su idioma nativo debe considerarse la fuente autorizada. Para información crítica, se recomienda una traducción profesional humana. No somos responsables de cualquier malentendido o interpretación errónea que surja del uso de esta traducción.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->