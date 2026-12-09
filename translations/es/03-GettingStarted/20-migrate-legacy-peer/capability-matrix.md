# Matriz de capacidades: qué demuestra cada lenguaje

Esta lección tiene como objetivo [la especificación MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Esta página muestra qué comportamientos de MCP `2026-07-28` demuestra este curso en cada
lenguaje y cómo. Cada celda es una de estas opciones:

- **Probado**: una prueba en la CI de ejemplo ejercita el comportamiento y falla por el
  motivo correcto. La celda indica la prueba.
- **Se espera que no sea compatible**: el SDK fijado no ofrece la funcionalidad. Es una
  limitación conocida, no un fallo.
- **No implementado**: el curso no tiene un ejemplo para esta combinación. La celda indica el
  motivo.
- **SIN VERIFICAR**: hay un ejemplo o fragmento de código, pero ninguna prueba de este repositorio
  ejecuta el comportamiento. La celda indica el motivo.

Go es solo una columna de referencia. El curso no tiene una trayectoria de Go, así que no se
evalúa ninguna celda de Go. Consulta las [notas de referencia de Go y Ruby](cards/reference-go-ruby.md).

Última comprobación: 2026-12-05, según las versiones fijadas en [AGENTS.md](../../AGENTS.md):
Python `mcp` 2.3.0, TypeScript 2.4.0 con el adaptador de Node 2.1.2, C# 2.4.1, Java
2.2.0 y Rust `rmcp` 3.12.1. Todas las celdas «Probado» superaron las pruebas en una ejecución
de la CI de ejemplo local los días 2026-12-04 y 2026-12-05.

> [!IMPORTANT]
> Esta matriz no garantiza todas las celdas. La API moderna de Java 2.2.0 no admite Tasks,
> dos endpoints alojados de Foundry no certifican una revisión del protocolo y el
> curso no tiene un módulo de Go. Vuelve a establecer la línea de referencia de esta página solo
> respecto a una revisión estable etiquetada de MCP.

## Protocolo básico

| Comportamiento | Python | TypeScript | C# | Java | Rust | Go (referencia) |
| --- | --- | --- | --- | --- | --- | --- |
| Transcripción compartida de nueve pasos del protocolo: descubrimiento, `_meta`, `-32022`, `tools/list` como primera solicitud moderna, identidad opcional | Probado: [`test_transcript.py`](../../../../03-GettingStarted/17-stateless-core/test_transcript.py) contra `solution/python` | Probado: `npm test` ejecuta `test_transcript.py` contra `solution/typescript` | Probado: `test_transcript.py` contra `solution/dotnet` | Probado: `test_transcript.py` contra `solution/java` | Probado: `test_transcript.py` contra `solution/rust` | Solo referencia |
| Identificadores sin estado vinculados a quien realiza la solicitud entre réplicas (M1) | Probado: [`17 test_protocol.py`](../../../../03-GettingStarted/17-stateless-core/test_protocol.py) `test_http_two_replicas_and_boundaries` | Probado: el mismo script mediante `npm test` | Probado: el mismo script contra `solution/dotnet` | Probado: `StatelessServerTest.handleIsBoundToTheCallerAcrossReplicas` | Probado: `tests/wire.rs` `http_gateway_spreads_calls_and_binds_handles_to_callers` | Solo referencia |
| Comprobación de versión por solicitud en stdio (M2) | Probado: `17 test_protocol.py` | Probado, con una solución alternativa etiquetada: el SDK 2.4.0 `serveStdio` solo comprueba la primera solicitud. Consulta la [ficha de TypeScript](cards/typescript.md#known-issue-sdk-240-stdio-checks-the-version-only-while-opening). | Probado: `17 test_protocol.py` | Probado: `17 test_protocol.py` | Probado: `17 test_protocol.py` | Solo referencia |
| El cliente del SDK fija la revisión (`ProtocolVersion`, salida estructurada anulable, contenido anotado) | Probado: [`test_migration.py`](../../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/test_migration.py) `test_sdk_pinned_mode_skips_the_probe_so_the_trace_guard_catches_it` | Probado: [`protocol.test.mjs`](../../../../03-GettingStarted/tests/javascript/protocol.test.mjs) | Probado: [`SdkContractSmoke.cs`](../../../../03-GettingStarted/tests/dotnet/SdkContractSmoke.cs) `ProtocolVersionPinAsync`, `NullableStructuredOutputAsync`, `AnnotatedContentAsync` | SIN VERIFICAR: la ficha de Java muestra el cliente moderno, pero solo el servidor y el cliente URL tienen pruebas | Probado: `tests/wire.rs` `stdio_client_discovers_and_completes_the_flow` | Solo referencia |
| Alternativa para pares antiguos, protección contra degradación silenciosa, incompatibilidad frente a fallo (lección 3.20) | Probado: [`test_migration.py`](../../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/test_migration.py), 25 pruebas, incluidas comprobaciones de evidencia remota fechada | Probado: [`solution/typescript`](solution/typescript/README.md), 30 casos `node --test`, incluido un error de permisos que nunca provoca una degradación y un `structuredContent` incorrecto | Probado: [`solution/csharp`](solution/csharp/README.md) `SelfTest.cs`, 7 comprobaciones; el SDK recurre a una alternativa ante un error de sondeo `-32010` en stdio, así que el contenedor del laboratorio lo rechaza | Probado: [`solution/java`](solution/java/README.md), 19 pruebas JUnit en la API moderna del SDK 2.2.0; no hay alternativa automática, así que la degradación es explícitamente opcional y un cliente estricto falla de forma explícita | Probado: [`solution/rust`](solution/rust/README.md), 13 casos `cargo test`; `Discover` rechaza `-32010`, `Auto` recurre a una alternativa | Solo referencia |
| Conformidad upstream, `0.2.0-alpha.12` en `c37eec8` | Probado: 32 escenarios requeridos del cliente del SDK y controles negativos para ambos roles en [`conformance.yml`](../../../../.github/workflows/conformance.yml). El artefacto de referencia supera los 37/37 escenarios requeridos del servidor sin línea de referencia; esto no certifica el servidor de cestas canónico, que mantiene 29 comprobaciones etiquetadas como `not implemented in lesson scope`. [Un mock del arnés de cliente es explícitamente antiguo](../../.github/conformance/README.md#sdk-client-and-negative-client) | No implementado: por diseño, un único lenguaje canónico | No implementado: por diseño, un único lenguaje canónico | No implementado: por diseño, un único lenguaje canónico | No implementado: por diseño, un único lenguaje canónico | Solo referencia |

## Patrones de interacción

| Comportamiento | Python | TypeScript | C# | Java | Rust | Go (referencia) |
| --- | --- | --- | --- | --- | --- | --- |
| MRTR `input_required`, ID de solicitud nuevo, estado opaco vinculado (M7) | Probado: [`18 test_protocol.py`](../../../../03-GettingStarted/18-multi-round-trip/test_protocol.py) | Probado: `npm test` ejecuta `18 test_protocol.py` | Probado: `18 test_protocol.py` contra `solution/dotnet` | No implementado: el ejemplo Java 3.18 es solo un cliente en modo URL | No implementado: no hay un ejemplo Rust 3.18; la [ficha de Rust](cards/rust.md) menciona los tipos de respuesta que admiten MRTR | Solo referencia |
| `resultType` desconocido rechazado; su ausencia significa que se completó solo para pares anteriores (M8) | Probado: [`test_result_type.py`](../../../../03-GettingStarted/18-multi-round-trip/solution/python/test_result_type.py) | No implementado | No implementado | Probado: [`parity_check.py`](../../../../03-GettingStarted/18-multi-round-trip/solution/java/parity_check.py) reescribe un `resultType` | No implementado | Solo referencia |
| Solicitud de datos en modo URL: destino exacto, consentimiento, sin precarga, reintento para obtener el resultado (m11) | Probado: [`test_url_mode.py`](../../../../03-GettingStarted/18-multi-round-trip/solution/python/test_url_mode.py) | No implementado | No implementado | Probado (paridad del cliente): `UrlClientTest` y `parity_check.py` | No implementado | Solo referencia |
| `subscriptions/listen`: confirmar, filtrar, volver a escuchar, sin reproducir; progreso en el flujo de la llamada (M4, M9) | Probado: [`test_subscriptions.py`](../../../../03-GettingStarted/19-subscriptions/solution/python/test_subscriptions.py) | No implementado: la descripción solicita TS o Python | No implementado | No implementado | No implementado | Solo referencia |
| Caché privada entre contextos de autorización; `listChanged` invalida una vez (m5) | Probado: [`test_caching.py`](../../../../04-PracticalImplementation/samples/python/tests/test_caching.py) | Probado: [`cache.test.ts`](../../../../04-PracticalImplementation/caching/typescript/test/cache.test.ts) | No implementado | No implementado | No implementado | Solo referencia |

## Extensiones

| Comportamiento | Python | TypeScript | C# | Java | Rust | Go (referencia) |
| --- | --- | --- | --- | --- | --- | --- |
| MCP Apps (estable) con alternativa de texto | No implementado | Probado: [`server.test.mjs`](../../../../03-GettingStarted/15-mcp-apps/code/typescript/my-app/server.test.mjs) | No implementado | No implementado | No implementado | Solo referencia |
| Tasks (beta): activación opcional, sondeo, `tasks/update`, cancelación, vinculación al solicitante, reinicio (M6) | Probado: [`test_tasks.py`](../../../../05-AdvancedTopics/mcp-tasks/solution/python/test_tasks.py) | No implementado | Probado: [`SelfTest.cs`](../../../../05-AdvancedTopics/mcp-tasks/solution/csharp/SelfTest.cs) con `ModelContextProtocol.Extensions.Tasks` | Se espera que no sea compatible: la API moderna del SDK Java 2.2.0 no tiene Tasks | No implementado | Solo referencia |
| Negociación de extensiones con y sin la extensión (m1) | Probado: `test_tasks.py` `test_without_opt_in_same_call_returns_complete_result_and_creates_no_task`; [`test_events.py`](../../../../05-AdvancedTopics/mcp-beta-extensions/solution/python/test_events.py) `test_core_is_unchanged_when_the_extension_is_not_offered` | No implementado | Probado: `SelfTest.cs` | Se espera que no sea compatible: no hay ejercicios de extensiones de Java | No implementado | Solo referencia |
| Eventos (beta) optativos | Probado: `test_events.py` | No implementado | No implementado | No implementado | No implementado | Solo referencia |
| Autorización gestionada por la empresa y credenciales de cliente (estable) | Probado: [`test_enterprise_auth.py`](../../../../05-AdvancedTopics/mcp-enterprise-auth/solution/python/test_enterprise_auth.py) | Probado: [`enterprise-auth.test.ts`](../../../../05-AdvancedTopics/mcp-enterprise-auth/solution/typescript/test/enterprise-auth.test.ts), solo el contrato principal | No implementado | No implementado | No implementado | Solo referencia |

## Transporte, puerta de enlace y autorización

| Comportamiento | Python | TypeScript | C# | Java | Rust | Go (referencia) |
| --- | --- | --- | --- | --- | --- | --- |
| `Mcp-Method`, `Mcp-Name`, `Mcp-Param-*` coinciden con el cuerpo; `400` con `-32020` (m4) | Probado: [`test_gateway.py`](../../../../05-AdvancedTopics/mcp-gateway-policy/solution/python/test_gateway.py) | Probado: [`gateway.test.ts`](../../../../05-AdvancedTopics/mcp-gateway-policy/solution/typescript/test/gateway.test.ts) | No implementado | No implementado | No implementado | Solo referencia |
| Los encabezados proyectados nunca autorizan; denegación de ámbito y elevación de privilegios | Probado: `test_gateway.py` | Probado: `gateway.test.ts` | No implementado | No implementado | No implementado | Solo referencia |
| Contexto de seguimiento W3C a través del salto (m2) | Probado: `test_gateway.py`; [`test_two_replicas.py`](../../../../11-MCPServerHandsOnLabs/10-Deployment/two-replicas/solution/python/test_two_replicas.py) | Probado: `gateway.test.ts` | No implementado | No implementado | No implementado | Solo referencia |
| Comprobación RFC 9207 `iss` antes de la solicitud del token (m7) | Probado: pruebas de elevación de privilegios de `test_gateway.py`; `test_enterprise_auth.py` | Probado: [`flow.test.ts`](../../../../02-Security/samples/cimd-dcr-auth/test/flow.test.ts); `enterprise-auth.test.ts` `rejects an iss mismatch before any token request` | No implementado | No implementado | No implementado | Solo referencia |
| CIMD primero, DCR como alternativa de compatibilidad (D4, m8) | Probado: pruebas de registro de `test_enterprise_auth.py` | Probado: [`registration.test.ts`](../../../../02-Security/samples/cimd-dcr-auth/test/registration.test.ts), [`dcr.test.ts`](../../../../02-Security/samples/cimd-dcr-auth/test/dcr.test.ts) | No implementado | No implementado | No implementado | Solo referencia |

## Observaciones remotas

El **2026-12-05 a las 01:47 UTC**, Python `mcp==2.3.0` observó el endpoint público de
Microsoft Learn. Las [capturas fechadas y la reproducción](remote-observations/README.md)
distinguen un sondeo moderno fallido de una conexión heredada seleccionada explícitamente.

| Comportamiento remoto | Evidencia y estado |
| --- | --- |
| Julio `server/discover` | Se observó que no era compatible: HTTP 200 incluía `-32601`. El cliente estricto rechazó la degradación; no se estableció la compatibilidad con julio. |
| Inicialización heredada y listado del catálogo | Observado: una conexión independiente negoció **2025-06-18** y enumeró tres herramientas públicas. No se llamó a ninguna herramienta. |
| Autorización, suscripciones, extensiones y ejecución de herramientas | SIN VERIFICAR: solo metadatos; no se probaron las capacidades anunciadas. |
| Endpoints alojados de Foundry Toolbox | SIN VERIFICAR: no se usaron endpoints de proyecto ni credenciales. [3.16](../16-foundry-toolbox/README.md) y [Foundry toolbox 5.x](../../05-AdvancedTopics/mcp-foundry-toolbox/README.md) mantienen sus salvedades; sus clientes usan artefactos locales en la CI. |
| Inspector, VS Code y otros hosts interactivos | SIN VERIFICAR mediante esta observación: utiliza el cliente del SDK de Python, no esos hosts. |

Las comprobaciones locales de `RemoteObservationTests` validan estas capturas sin conectarse a
Microsoft Learn, incluida una afirmación negativa que no demuestra el soporte de julio
. Un punto de conexión alojado puede cambiar independientemente de su SDK o de estas
instantáneas; no conviertas una observación en una garantía del protocolo.

## Cómo actualizar esta página

1. Añade o cambia una celda solo si hay una prueba que ejecute CI de los ejemplos, o con una razón
   indicada de NO VERIFICADO.
2. Registra la fecha y las versiones fijadas del SDK que comprobaste.
3. Si un SDK añade una función que estaba marcada como **Se esperaba que no fuera compatible**, cambia la celda
   solo después de que una prueba pase.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Descargo de responsabilidad**:
Este documento ha sido traducido utilizando el servicio de traducción automática [Co-op Translator](https://github.com/Azure/co-op-translator). Aunque nos esforzamos por la precisión, tenga en cuenta que las traducciones automatizadas pueden contener errores o inexactitudes. El documento original en su idioma nativo debe considerarse la fuente autorizada. Para información crítica, se recomienda una traducción profesional humana. No somos responsables de cualquier malentendido o interpretación errónea que surja del uso de esta traducción.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->