# Ejercicio con un par antiguo en Rust

> Esta lección se centra en la [especificación MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Este proyecto de Cargo ejecuta el ejercicio de la lección con un par antiguo/un par moderno usando el
SDK oficial de Rust, `rmcp` 3.12.1. Las pruebas inician los pares Python congelados en
[`../python`](../../../../../../03-GettingStarted/20-migrate-legacy-peer/solution/python), se conectan con cada modo de ciclo de vida de rmcp y registran
cada mensaje JSON-RPC. Demuestran qué revisión se ejecutó, fallan ante una
regresión silenciosa y distinguen una función no compatible de una fallida.
Lee primero la [lección](../../README.md) y la
[tarjeta de migración de Rust](../../cards/rust.md) .

## Requisitos previos

- Rust 1.100.1 (edición 2024, `rust-version = "1.100"`). El crate fija la versión de
  `rmcp = "=3.12.1"`, y `Cargo.lock` está incluido en el repositorio, así que pasa siempre
  `--locked`.
- Python 3.13 en `PATH` como `python`. Los pares solo usan la biblioteca estándar,
  así que no hay nada que instalar. Para usar otro intérprete, establece la variable de entorno `PYTHON`
  con su ruta.

Las pruebas HTTP usan el transporte reqwest de rmcp sin TLS, por lo que la compilación no
necesita un compilador de C. En la cadena de herramientas GNU de Windows, sigue las
[notas sobre la cadena de herramientas GNU de Windows](../../../17-stateless-core/solution/rust/README.md#windows-gnu-toolchain-notes)
de la lección 17.

## Ejecutar las pruebas

Desde esta carpeta:

```powershell
cargo test --locked
```

Deberían aparecer cuatro líneas de resultados, una por cada binario de prueba:

```text
test result: ok. 2 passed; 0 failed; ... (src\lib.rs unit tests)
test result: ok. 2 passed; 0 failed; ... (tests\http.rs)
test result: ok. 4 passed; 0 failed; ... (tests\outcomes.rs)
test result: ok. 5 passed; 0 failed; ... (tests\selection.rs)
```

`tests\selection.rs` tarda unos 13 segundos, porque `Auto` espera 10 segundos
a un par silencioso antes de recurrir a la alternativa. Cada inicio tiene un límite de tiempo,
de modo que un par defectuoso hace fallar la prueba en lugar de bloquearla.

## Contenido del proyecto

- [`src/lib.rs`](../../../../../../03-GettingStarted/20-migrate-legacy-peer/solution/rust/src/lib.rs) contiene las funciones auxiliares. Estas reflejan
  [`probe_client.py`](../../../../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/probe_client.py):
  - `Recording` envuelve cualquier transporte de cliente rmcp y escribe cada mensaje en un
    `Trace`, con el mismo `{"dir", "message"}` formato que las trazas de Python.
  - `connect` llama a `serve_with_lifecycle` dentro de `tokio::time::timeout`.
  - `refuse_downgrade` falla a menos que rmcp haya seleccionado 2026-07-28.
  - `prove_revision` y `require_modern` determinan solo a partir de la traza qué
    revisión se ejecutó.
  - `try_tool` y `try_resources` devuelven `ok`, `unsupported`, o `failed`.
  - `check_output` comprueba `structuredContent` frente al
    `outputSchema`de la herramienta. Abarca `type`, `properties`, `required`, y `items`,
    lo que basta para la herramienta de esta lección. Usa un validador completo de JSON Schema
    en producción.
- [`tests/selection.rs`](../../../../../../03-GettingStarted/20-migrate-legacy-peer/solution/rust/tests/selection.rs) cubre cómo `Discover` y `Auto`
  seleccionan una revisión.
- [`tests/http.rs`](../../../../../../03-GettingStarted/20-migrate-legacy-peer/solution/rust/tests/http.rs) cubre las respuestas de Streamable HTTP.
- [`tests/outcomes.rs`](../../../../../../03-GettingStarted/20-migrate-legacy-peer/solution/rust/tests/outcomes.rs) cubre los resultados de operaciones no compatibles y fallidas
  y el esquema de salida.

Los pares son:

| Par | Comportamiento |
| --- | --- |
| `auth_error_peer.py` con `WEATHER_TOKEN=let-me-in` | Servidor estricto de 2026-07-28. Rechaza `initialize` con `-32022`. Sin el token, `get_forecast` devuelve `-32010`. |
| `legacy_peer.py --discover-error <reply>` | Servidor congelado de 2025-11-25 que solo tiene la capacidad `tools` . `<reply>` determina cómo responde a `server/discover`. |
| `broken_peer.py --mode silent` | Lee las solicitudes y nunca responde. |
| `http_peer.py --discover-status <status>` | Servidor Streamable HTTP congelado de 2025-11-25 que responde a `server/discover` con `<status>`. |

## Qué demuestra cada prueba

| Prueba | Qué demuestra | Regla de la especificación |
| --- | --- | --- |
| `discover_runs_2026_07_28_against_a_modern_peer` | `Discover` selecciona 2026-07-28. En la comunicación aparece `server/discover`, `tools/list`, `tools/call`, sin `initialize`. `get_forecast` devuelve `structuredContent` que coincide con su `outputSchema`, y `require_modern` acepta la traza. | Un cliente compatible con ambas épocas "**DEBERÍA** sondear con `server/discover` antes de enviar cualquier otra solicitud" ([stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)). |
| `auto_falls_back_where_discover_fails_loudly` | Ante `-32601`, `-32602`, y `-32000`, `Discover` devuelve el error del par después de enviar solo `server/discover`. `Auto` envía `initialize` con la versión 2025-11-25 y selecciona 2025-11-25, y `refuse_downgrade` lo detecta. Un resultado `{}` detiene ambos modos con `ExpectedInitResult`. Ante el par moderno, `Auto` también selecciona 2026-07-28. | "El mecanismo de alternativa **NO DEBE** depender de un código de error específico" ([stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)). Un cliente solo moderno falla ante un servidor heredado: "En stdio, los clientes **DEBERÍAN** enviar `server/discover` primero para fallar de forma determinista; el cliente presenta entonces al usuario un error que permite tomar medidas" ([control de versiones](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#backward-compatibility-with-initialization-based-versions)). |
| `unpinned_auto_asks_initialize_for_2026_07_28` | Sin `legacy_version`, la alternativa `initialize` solicita la versión 2026-07-28, la versión `ClientConfig` . El par heredado sigue respondiendo con 2025-11-25. | Comportamiento del SDK. Consulta [la tarjeta](../../cards/rust.md#how-discover-and-auto-select-a-revision). |
| `require_modern_rejects_a_legacy_trace` | La comprobación de trazas rechaza una traza de 2025-11-25 aunque la llamada a la herramienta haya funcionado. Un `Discover` fallido deja una traza no verificada, que la comprobación también rechaza. | La misma regla de control de versiones: mostrar un error que permita tomar medidas, no continuar en silencio. |
| `silent_peers_are_bounded` | `Auto` recurre a la alternativa tras 10 segundos de silencio. `Discover` nunca retorna por sí solo, por lo que el límite del llamador (3 segundos aquí) lo detiene. Después de que `Auto` recurre a la alternativa, espera en `initialize` sin límite propio, por lo que solo el límite del llamador detiene a un par inactivo (13 segundos aquí). | Un par que "no responde dentro de un plazo razonable" es heredado ([stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)). |
| `http_401_and_403_stop_both_modes_without_a_fallback` | Un 401 o 403 en `server/discover` detiene ambos modos, con el desafío `WWW-Authenticate` de `auth_challenge()`. Ninguno envía `initialize`. | 401 y 403 provienen de [autorización](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization), no del control de versiones, así que no demuestran a qué época pertenece (política de la lección). |
| `http_empty_400_fails_discover_and_lets_auto_fall_back` | rmcp convierte un 400 vacío en `-32600`. `Discover` lo devuelve; `Auto` recurre a 2025-11-25. | Un cliente compatible con ambas épocas "**PUEDE** detectar qué época implementa el servidor intentando primero una solicitud moderna. Ante `400 Bad Request`, el cliente **DEBERÍA** inspeccionar el cuerpo de la respuesta antes de recurrir a la alternativa" ([Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#backward-compatibility)). |
| `missing_features_are_unsupported_and_never_sent` | El par heredado no tiene la capacidad `resources` ni la herramienta `get_alerts` Ambos son `unsupported`, y en la comunicación no aparece ningún `resources/list` y solo aparece un `tools/call`, para `get_forecast`. | Ambas partes **DEBEN** "Usar solo las capacidades que se hayan negociado correctamente" ([ciclo de vida de 2025-11-25](https://modelcontextprotocol.io/specification/2025-11-25/basic/lifecycle#operation)). |
| `a_call_error_is_a_failure_not_a_downgrade` | Sin el token, `get_forecast` devuelve `-32010`. El resultado es `failed`, el cliente permanece en 2026-07-28 y nada envía `initialize`, en ambos modos. | Solo el sondeo determina la época. Una llamada fallida es un fallo que debe investigarse (política de la lección). |
| `a_guarded_discover_fails_both_modes` | Cuando el par rechaza `server/discover` con `-32010`, `Discover` devuelve `-32010`. `Auto` lo trata como heredado, envía `initialize`, y devuelve `LegacyFallbackFailed` con `-32010` y el `-32022`. | Cualquier cosa distinta de un error moderno reconocido "identifica un servidor heredado" ([control de versiones](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#backward-compatibility-with-initialization-based-versions)). La política de la lección no recurre a la alternativa ante un error de permisos; en Rust, usa `Discover` para eso. |
| `output_that_breaks_the_schema_is_a_failure` | Con `--bad-output`, el `call_tool` de rmcp devuelve el `structuredContent` incorrecto como un éxito. `try_tool` notifica `failed`, en ambas épocas. | "Los servidores **DEBEN** proporcionar resultados estructurados que se ajusten a este esquema. Los clientes **DEBERÍAN** validar los resultados estructurados frente a este esquema" ([herramientas](https://modelcontextprotocol.io/specification/2026-07-28/server/tools)). |

Las dos pruebas unitarias en `src/lib.rs` comprueban `check_output` y que
`prove_revision` señala una solicitud sin la versión `_meta` 2026-07-28.

## Qué hace y qué no hace rmcp

Observamos estos comportamientos en rmcp 3.12.1. Las líneas del código fuente están en la
[tarjeta de migración de Rust](../../cards/rust.md).

- `Discover` nunca recurre a la alternativa. Devuelve el error del par y no tiene
  un tiempo de espera propio.
- `Auto` recurre a la alternativa ante cualquier error JSON-RPC del sondeo salvo los errores modernos
  siguientes: `-32022`, `-32021`, y `-32020`. Las pruebas lo muestran para `-32601`,
  `-32602`, `-32000`, `-32600` (HTTP), y `-32010`. También recurre a la alternativa tras
  10 segundos de silencio. Ese tiempo de espera no es configurable.
- Después de que `Auto` recurre a la alternativa, la solicitud `initialize` no tiene tiempo de espera. Envuelve el inicio de
  en `tokio::time::timeout` en ambos modos.
- Una respuesta exitosa que no sea un `DiscoverResult`, como `{}`, detiene ambos modos
  con `ExpectedInitResult`. La tabla de stdio de la lección clasifica esa respuesta
  como heredada, así que `Auto` no recurre a la alternativa donde la lección indica que puede hacerlo.
- Por HTTP, un 401 o 403 sigue siendo un error de transporte, así que `Auto` no
  cambia a una versión anterior. `auth_challenge()` devuelve el valor de `WWW-Authenticate` para ambos,
  pero `is_authorization_required()` es `true` solo para 401.
- rmcp no comprueba `structuredContent` frente a `outputSchema` en el cliente
  . Valídalo tú mismo, como hace `try_tool` .

## SIN VERIFICAR

- **Otras plataformas.** Solo ejecutamos las pruebas en Windows con la cadena de herramientas
  `x86_64-pc-windows-gnu` . No se ejecutaron compilaciones en Linux, macOS ni con MSVC
  .
- **Formato y comprobaciones estáticas.** `rustfmt` y `clippy` no estaban instalados en la cadena de herramientas
  de validación, por lo que `cargo fmt --check` y `cargo clippy` no se
  ejecutaron.
- **No cubierto.** Las pruebas no ejercitan un reintento de `-32022` ,
  `-32020` ni `-32021` en el sondeo, rondas MRTR `input_required` ni la extensión
  Tasks. Ningún par congelado de esta lección produce esas respuestas.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Descargo de responsabilidad**:
Este documento ha sido traducido utilizando el servicio de traducción automática [Co-op Translator](https://github.com/Azure/co-op-translator). Aunque nos esforzamos por la precisión, tenga en cuenta que las traducciones automatizadas pueden contener errores o inexactitudes. El documento original en su idioma nativo debe considerarse la fuente autorizada. Para información crítica, se recomienda una traducción profesional humana. No somos responsables de cualquier malentendido o interpretación errónea que surja del uso de esta traducción.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->