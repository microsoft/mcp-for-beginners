# Ejercicio con pares antiguos en Java

> Esta lección está dirigida a la [especificación MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Esta es la versión Java del ejercicio de la lección con pares antiguos y modernos. Conecta
el
[SDK Java oficial de MCP 2.2.0](https://github.com/modelcontextprotocol/java-sdk/releases/tag/v2.2.0)
con los mismos pares congelados que usa la [solución en Python](../python/README.md),
y luego demuestra a partir del tráfico qué revisión del protocolo se ejecutó. Solo cubre las funciones principales.
No hay ejercicios de extensión para Java.

El SDK Java 2.2.0 no tiene una alternativa automática. Su cliente moderno
(`io.modelcontextprotocol.modern.client`) solo habla 2026-07-28 y nunca
envía `initialize`. Su cliente heredado (`io.modelcontextprotocol.client`)
habla las revisiones de 2025 y siempre empieza con `initialize`. Ninguno
cambia al otro. Por eso esta solución hace que la degradación sea una opción explícita
y voluntaria, y las pruebas muestran que un cliente que requiere 2026-07-28
falla de forma explícita ante un par antiguo en vez de ejecutar silenciosamente 2025-11-25.

Lee primero la [lección](../../README.md) y la
[tarjeta de migración de Java](../../cards/java.md). Explican las reglas que comprueba
esta suite.

## Requisitos previos

- Temurin JDK 25 (comprobado con 25.0.5.1+2) y Maven 3.9.x (comprobado con
  3.9.11).
- Python 3.10 o posterior en tu `PATH` como `python`. Los pares usan solo la
  biblioteca estándar de Python, así que no tienes que instalar nada para ellos. Si tu
  intérprete tiene otro nombre, configura la variable de entorno `PYTHON`, por
  ejemplo, `$env:PYTHON = "python3"`.

El proyecto fija las versiones de `io.modelcontextprotocol.sdk:mcp` 2.2.0, `slf4j-simple`
2.0.20 para los registros y JUnit 6.1.3.

## Ejecutar las pruebas

Desde esta carpeta:

```powershell
mvn -B -ntp verify
```

Espera `Tests run: 19, Failures: 0, Errors: 0, Skipped: 0` y
`BUILD SUCCESS` en unos 20 segundos. Cada prueba inicia su propio proceso de par
y lo detiene cuando termina. Para ejecutar una clase, añade
`-Dtest=SilentDowngradeTest`.

La ejecución también muestra intencionalmente algunas líneas de registro del SDK. Son esperadas:

- `DiscoverResult: missing required fields during deserialization;
  substituting defaults`: un par heredado respondió a la sonda con `{}`.
- `Ignoring a malformed message from the server` y
  `Error processing inbound message for line: <html>502 Bad Gateway</html>`:
  el par basura, tal como lo ven los transportes moderno y luego heredado.
- `Tool call result validation failed`: el cliente heredado rechaza
  `--bad-output`.
- `MCP server process failed with code 1`: Windows informa este código de salida
  cuando el cliente heredado detiene un par.

## Cómo funciona la suite

La suite no incluye un servidor MCP. Las pruebas inician los pares de Python
desde `../python` con `python -u <peer>.py`:

<!-- markdownlint-disable MD013 -->
| Par | Qué es |
| --- | --- |
| `auth_error_peer.py` | Un servidor stdio estricto 2026-07-28. `get_forecast` necesita `WEATHER_TOKEN=let-me-in` o devuelve `-32010`. Responde a `initialize` con `-32022`. Con el token, es el par moderno. |
| `legacy_peer.py` | Un servidor stdio congelado 2025-11-25. `--discover-error` elige cómo responde a `server/discover`: `-32601`, `-32602`, `-32000`, `{}` o silencio. |
| `broken_peer.py` | Un par inactivo que guarda silencio o escribe basura. |
| `http_peer.py` | Un servidor Streamable HTTP congelado 2025-11-25 que responde a `server/discover` con 400, 401 o 403. |
<!-- markdownlint-enable MD013 -->

Las clases de `src/main/java/com/microsoft/mcp/sample/migration` hacen el
trabajo del laboratorio:

- `Negotiator` es la política de conexión. Sondea con `server/discover`
  a través del cliente moderno y determina la época a partir de la respuesta. Cambia
  al cliente heredado solo cuando `Options.allowLegacy()` es true.
  `Options.strict()` nunca cambia a la alternativa heredada.
- `RecordingTransport` y `RecordingLegacyTransport` envuelven los
  transportes propios del SDK y registran cada mensaje JSON-RPC en un solo `WireTrace`.
- `RevisionProof.prove()` determina únicamente a partir del rastro qué revisión se ejecutó.
  `requireModern()` lanza `SilentDowngrade` a menos que el rastro muestre un
  `server/discover` correcto y que cada solicitud posterior llevara `2026-07-28`
  en `_meta`. Úsalo como protección de CI.
- `Exercise.tryTool()` y `tryResources()` devuelven un `Outcome`:
  `unsupported` cuando el par no anuncia una capacidad ni incluye una herramienta en la lista
  (no se envía nada), `failed` cuando se envió una solicitud y falló, o `ok`.
- `NegotiationException` tiene una subclase por cada resultado de la política:
  `DowngradeRefused`, `NoMutualVersion`, `ModernPeer`, `PermissionDenied`,
  `PeerUnavailable` y `SilentDowngrade`. Las pruebas verifican el tipo, no solo
  que algo haya fallado.

### Cómo se registra el tráfico

Ambos clientes del SDK aceptan un transporte que se construye y se pasa. El
`McpClientTransport` moderno tiene un método, `exchange()`, así que `RecordingTransport`
registra cada solicitud antes de entregarla al transporte real y
registra cada mensaje que vuelve. `RecordingLegacyTransport` hace lo
mismo con los métodos heredados `sendMessage()` y `connect()`.

Cada mensaje que envía un cliente pasa por el envoltorio, así que la lista de métodos
enviados está completa. Cuando una prueba verifica que el cliente envió exactamente
`server/discover`, `tools/list` y `tools/call`, eso demuestra que no se envió
ningún `initialize`. El par no tiene que cooperar.

## Qué demuestra cada prueba

Los nombres de las pruebas se muestran como `Class.method`. Cada clase refleja la clase de Python
en [`test_migration.py`](../../../../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/test_migration.py), cuyo nombre termina en
`Tests` en lugar de `Test`. Por ejemplo, `StdioCompatibilityTest` refleja
`StdioCompatibilityTests`.

<!-- markdownlint-disable MD013 -->
| Prueba | Qué demuestra | Regla |
| --- | --- | --- |
| `StdioCompatibilityTest.discoverSuccessRunsModern` | Frente al par moderno, un cliente estricto negocia `2026-07-28`. El cliente envía exactamente `server/discover`, `tools/list`, `tools/call`, así que no envía ningún `initialize`. `structuredContent` coincide con el `outputSchema` y `requireModern()` pasa. | Un cliente compatible con ambas épocas "**DEBERÍA** sondear con `server/discover` antes de enviar cualquier otra solicitud" ([stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)) |
| `StdioCompatibilityTest.unsupportedVersionErrorRetriesWithoutFallback` | Un `-32022` que incluye `2026-07-28` en la lista hace que el SDK reintente `server/discover` una vez. El resultado es moderno, sin cambio a la alternativa heredada, incluso si esta está permitida. Usa un transporte simulado. | "El cliente **DEBERÍA** seleccionar una versión compatible con ambas partes de la lista `supported` y reintentar la solicitud" ([control de versiones](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#protocol-version-negotiation)) |
| `StdioCompatibilityTest.noMutualVersionNeverFallsBack` | Un `-32022` que solo incluye `2099-01-01` en la lista lanza `NoMutualVersion`, incluso si se permite la alternativa heredada. Usa un transporte simulado. | Control de versiones: "o mostrar un error al usuario si no existe una versión compatible"; stdio: "**No** cambiar a `initialize`" |
| `StdioCompatibilityTest.otherModernErrorsNeverFallBack` | `-32020` y `-32021` lanzan `ModernPeer`. Usa un transporte simulado. | "un error JSON-RPC moderno reconocido ... identifica un servidor moderno" ([control de versiones](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#backward-compatibility-with-initialization-based-versions)) |
| `StdioCompatibilityTest.unrecognizedLegacyRepliesFallBackWhenAllowed` | `-32601`, `-32602`, `-32000` y `{}` cambian a `initialize` en `2025-11-25` si se permite la alternativa heredada. El rastro es `server/discover`, `initialize`, `notifications/initialized`, `tools/list` y `requireModern()` lo rechaza como `legacy`. | "La alternativa heredada **NO DEBE** depender de un código de error específico" (stdio) |
| `StdioCompatibilityTest.silentPeerTimesOutThenFallsBackWhenAllowed` | Si no hay respuesta dentro del tiempo de espera de 1 segundo de la sonda, se cambia a la alternativa heredada cuando está permitida. Un cliente estricto lanza `DowngradeRefused` ("sin respuesta a server/discover en 1 s") en su lugar. | "no responde dentro de un tiempo de espera razonable: el servidor es heredado" (stdio) |
| `StdioCompatibilityTest.deadPeerFailsWithinTheBound` | Un par silencioso o que devuelve basura lanza `PeerUnavailable` en menos de 7 segundos, incluso después de cambiar a la alternativa heredada. El rastro sigue siendo `unproven`. | Práctica: limitar cada espera |
| `SilentDowngradeTest.clientRequiringModernFailsLoudlyOnOldPeer` | Un cliente estricto frente a `legacy_peer` (`-32601` y `-32000`) lanza `DowngradeRefused` con el mensaje "server/discover falló con -32601 (Método no encontrado). El par podría ser un servidor 2025-11-25, pero este cliente requiere 2026-07-28 y no cambiará a initialize." Solo se envió `server/discover`. | Cliente moderno frente a servidor heredado: "En stdio, los clientes **DEBERÍAN** enviar primero `server/discover` para fallar de forma determinista; el cliente entonces muestra al usuario un error útil" ([control de versiones](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#compatibility-matrix)) |
| `SilentDowngradeTest.sdkPinnedModeSkipsTheProbeSoTheTraceGuardCatchesIt` | Un cliente moderno básico, sin sonda, envía `tools/call` a `legacy_peer`. El par lo ejecuta según las reglas de 2025 y el SDK devuelve el pronóstico sin error. Solo `requireModern()` se da cuenta: "el rastro muestra que no está demostrado: se respondieron las solicitudes, pero no hubo éxito en la negociación ni en el descubrimiento". | "se **RECOMIENDA** seguir sondeando: algunos servidores heredados ... procesarían un método de época ambigua (como `tools/call`) según la semántica heredada" (stdio) |
| `SilentDowngradeTest.legacyClientIsADeliberateChoice` | El cliente heredado del SDK envía `initialize` y `notifications/initialized` y recibe `2025-11-25`. Solo se obtiene 2025 eligiendo ese paquete. `requireModern()` sigue rechazando el rastro como `legacy`. | Práctica: hacer que la degradación sea una opción visible |
| `SilentDowngradeTest.traceGuardRejectsMixedEras` | Un rastro en el que tanto `server/discover` como `initialize` tuvieron éxito demuestra `conflict`, y `requireModern()` lo rechaza. | Práctica: la verificación de rastros del laboratorio |
| `PermissionTest.permissionErrorOnTheProbeNeverFallsBack` | `-32010` en la sonda (`--guard-discover`) lanza `PermissionDenied`, incluso si se permite la alternativa heredada. | Desviación deliberada del laboratorio respecto al texto literal de la especificación; consulta [Decidir cuándo cambiar a la alternativa heredada](../../README.md#decide-when-to-fall-back) |
| `PermissionTest.permissionErrorOnACallFailsWithoutDowngrading` | Sin el token, la época sigue siendo moderna y `get_forecast` es `failed` con "Error JSON-RPC -32010: Permiso denegado: configura WEATHER_TOKEN". `requireModern()` sigue pasando. | Práctica: corregir las credenciales, nunca degradar |
| `PermissionTest.http401And403NeverTriggerDowngrade` | Las respuestas HTTP 401 y 403 a la sonda lanzan `PermissionDenied` y solo se envió `server/discover`. El `McpHttpStatusException` del SDK conserva el desafío `WWW-Authenticate` (`resource_metadata=` o `insufficient_scope`). | Práctica: 401 y 403 corresponden a la [autorización](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization), no al control de versiones |
| `PermissionTest.httpEmpty400FallsBackOnlyWhenAllowed` | Un 400 vacío hace que un cliente estricto lance `DowngradeRefused`. Cuando se permite el protocolo heredado, el cliente HTTP heredado recurre a la misma URL, y `get_forecast` funciona sin credenciales. Por eso la alternativa está desactivada de forma predeterminada. | "En `400 Bad Request`, el cliente **DEBERÍA** inspeccionar el cuerpo de la respuesta antes de recurrir a la alternativa"; "Si el cuerpo está vacío o no es un error JSON-RPC moderno reconocido, recurrir a `initialize`" ([HTTP transmisible](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#backward-compatibility)) |
| `OutputSchemaTest.structuredContentMatchesTheOutputSchema` | `structuredContent` válido es `ok` en ambas épocas. | "Los servidores **DEBEN** proporcionar resultados estructurados que se ajusten a este esquema" ([herramientas](https://modelcontextprotocol.io/specification/2026-07-28/server/tools#output-schema)) |
| `OutputSchemaTest.structuredContentThatBreaksTheSchemaIsRejected` | Con `--bad-output`, el cliente moderno devuelve el contenido incorrecto sin comprobarlo, por lo que `Exercise` lo valida e informa `failed` ("Contenido estructurado no válido: ..."). El cliente heredado lo rechaza por sí mismo ("Falló la validación del resultado de la llamada a la herramienta"). El contenido incorrecto está en la conexión, así que la herramienta sí se ejecutó. | "Los clientes **DEBERÍAN** validar los resultados estructurados según este esquema" (herramientas) |
| `UnsupportedFeatureTest.unsupportedFeatureIsReportedNotFailed` | En ambas épocas, `resources` y la herramienta `get_alerts` están `unsupported`. Tras conectarse, la única solicitud que se envía es `tools/list`; no se envía ni `resources/list` ni `tools/call`. | Práctica: «no compatible» y «fallido» requieren soluciones distintas; consulta [No compatible no significa fallido](../../README.md#unsupported-isnt-failed) |
| `TraceTest.committedTracesProveOldAndNew` | La protección de trazas de Java concuerda con la de Python en las transcripciones de `../python/traces`: `before` es `legacy` en `2025-11-25`, `after` pasa `requireModern()` sin `initialize`, y `fallback` es `legacy` después de una respuesta a la sonda `-32601`. | Práctica: comprobar cada lenguaje con una misma transcripción |
<!-- markdownlint-enable MD013 -->

## Comportamiento observado del SDK

Estos datos provienen de ejecuciones de pruebas del 2026-12-05 con Java SDK 2.2.0, JDK
25.0.5.1+2, Maven 3.9.11 y Python 3.13.14 en Windows.

- **Sin alternativa automática.** El cliente moderno nunca envía `initialize`, y
  no puedes cambiar su lista de versiones: el método del generador `protocolVersions()`
  es privado del paquete (`McpClient.java` L165), y la lista tiene como valor predeterminado
  `[2026-07-28]` (L91). El cliente heredado siempre envía `initialize`. Para
  admitir ambas épocas, tu código elige el cliente, como hace `Negotiator`.
- **Sin sonda automática.** El cliente moderno llama a `server/discover` solo cuando
  llamas a `discover()`. Sin ella, una llamada a un par antiguo puede tener éxito
  sin avisar, como muestra `sdkPinnedModeSkipsTheProbeSoTheTraceGuardCatchesIt`.
- **La ausencia de `resultType` cuenta como `complete`.** La respuesta de 2025 no tiene
  `resultType`, y el cliente moderno la acepta. El
  [README de la lección 18 de Java](../../../18-multi-round-trip/solution/java/README.md#what-the-java-sdk-does-and-doesnt-do-here)
  describe la misma brecha.
- **Una respuesta `{}` se decodifica como un `DiscoverResult`.** El SDK rellena los valores predeterminados
  y registra una advertencia. `Negotiator` comprueba la respuesta sin procesar en busca de
  `supportedVersions`, por lo que `{}` cuenta como heredado.
- **El cliente moderno no comprueba `outputSchema`.** `Exercise` valida
  `structuredContent` con el propio `JsonSchemaValidator` del SDK
  (`McpJsonDefaults.getSchemaValidator()`).
- **El cliente heredado comprueba `outputSchema`** cuando activas
  `enableCallToolSchemaCaching(true)`. Entonces lanza
  `IllegalArgumentException` ("Falló la validación del resultado de la llamada a la herramienta"). Con
  el almacenamiento en caché activado, también envía `tools/list` dentro de `initialize()`, por lo que
  la traza de alternativa termina con `tools/list`.
- **`-32022` se reintenta una vez** con la primera versión del cliente que aparece en la
  lista `supported` del error. De lo contrario, el cliente lanza
  `McpException`. `-32021` llega como `McpMissingClientCapabilityException`,
  una subclase de `McpException`.
- **Los errores HTTP conservan sus detalles.** `McpHttpStatusException` tiene
  `statusCode()`, `headers()` y `body()`, así que puedes leer el desafío
  `WWW-Authenticate` e iniciar el flujo de autenticación.
- **El transporte stdio moderno descarta las líneas que no son JSON-RPC**, así que un
  par que envía basura parece no responder: la sonda termina con
  `McpTimeoutException`.
- **Una alternativa stdio reinicia el par.** Los dos clientes no comparten un
  transporte, así que el cliente heredado inicia un proceso nuevo. Por HTTP, reutiliza
  la URL.

## Elementos no compatibles esperados

Estas son funciones que Java SDK 2.2.0 no ofrece. Las pruebas las consideran
esperadas, no fallos:

- **Un modo automático para ambas épocas.** `mode="auto"` de Python y
  `versionNegotiation: { mode: 'auto' }` de TypeScript no tienen equivalente en Java; las
  pruebas están en [Comportamiento observado del SDK](#observed-sdk-behavior). Por eso,
  `test_sdk_auto_mode_downgrades_on_a_bare_401` de Python no tiene un equivalente
  en Java: no hay un modo automático para retroceder de versión.
- **Elegir una versión del protocolo en el cliente moderno.**
- **Validación del esquema de salida en el cliente moderno.** `Exercise` lo hace.
- **Rechazar la ausencia de `resultType`.** El resultado decodificado no indica
  si el campo estaba ausente, así que la protección de trazas es la única comprobación.
- **Extensiones, incluidas las tareas.** Consulta la
  [ficha](../../cards/java.md#tier-and-extensions).

## El SDK oficial, no LangChain4j

Esta suite usa `io.modelcontextprotocol.sdk:mcp`, el SDK oficial de Java que aparece en
la [lista de SDK](https://modelcontextprotocol.io/docs/sdk). LangChain4j no es
el SDK oficial de MCP, y un ejemplo de LangChain4j no demuestra conformidad con 2026-07-28.
Spring AI 2.1.0 se basa en el SDK oficial, pero sigue usando el protocolo
heredado salvo que configures `protocol: MODERN`; consulta la
[ficha](../../cards/java.md#choose-the-library).

## SIN VERIFICAR

- **CI de muestra.** La carpeta está registrada en `.github/samples.json`, y
  `python .github/scripts/samples_ci.py --run` se ejecutó localmente (19 pruebas).
  Todavía no se ha ejecutado en GitHub Actions. El trabajo de Maven necesita Python en el
  ejecutor para iniciar los pares.
- **macOS y Linux.** Solo se ejecutó en Windows. Los pares y los tiempos de espera no
  dependen del sistema operativo, pero las líneas del registro pueden variar.
- **Spring AI `protocol: MODERN`.** La suite usa el SDK directamente.
- **`-32022`, `-32020` y `-32021` de un par real.** Ningún par congelado los envía,
  así que estas pruebas usan un transporte simulado.
- **Errores HTTP 5xx, 405, 3xx y tiempos de espera HTTP.** `Negotiator` los trata como una
  interrupción (`PeerUnavailable`), pero ningún par congelado los envía, así que ninguna prueba
  los cubre.
- **La línea basura en la traza.** El transporte stdio moderno la descarta
  antes de que `RecordingTransport` la vea, así que la traza no puede mostrarla.
- **`modern_peer.py`.** Requiere el SDK de Python. Esta suite usa la
  biblioteca estándar `auth_error_peer.py` con el token como par moderno, así que
  no necesitas instalar nada para Python.
- **Las otras comprobaciones de Python.** `RegistrationTests` comprueba el registro
  `x-mcp-header` de un servidor Python, y
  `test_fresh_captures_match_the_committed_traces` vuelve a grabar las transcripciones
  con el SDK de Python. Esta suite solo prueba el cliente y no incluye ninguna de las dos.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Descargo de responsabilidad**:
Este documento ha sido traducido utilizando el servicio de traducción automática [Co-op Translator](https://github.com/Azure/co-op-translator). Aunque nos esforzamos por la precisión, tenga en cuenta que las traducciones automatizadas pueden contener errores o inexactitudes. El documento original en su idioma nativo debe considerarse la fuente autorizada. Para información crítica, se recomienda una traducción profesional humana. No somos responsables de cualquier malentendido o interpretación errónea que surja del uso de esta traducción.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->