# Ejercicio con pares antiguos en TypeScript

> Esta lección está dirigida a [la especificación MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Esta es la versión en TypeScript del ejercicio de la lección con pares antiguos/y modernos.
Conectarás el cliente oficial de TypeScript a los mismos pares congelados que usa la
[solución en Python](../../../../../../03-GettingStarted/20-migrate-legacy-peer/solution/python) y luego demostrarás a partir del protocolo qué
revisión se ejecutó. Las pruebas muestran cuándo SDK 2.4.0 recurre a 2025-11-25, cuándo
se niega y cómo hacer que una degradación silenciosa falle.

Lee [la lección](../../README.md) y la
[tarjeta de migración a TypeScript](../../cards/typescript.md) primero. Explican las
reglas que verifica esta suite.

## Requisitos

- Node.js 26.14.0.
- Python 3.10 o posterior en tu `PATH` como `python`. Los pares usan solo la
  biblioteca estándar de Python, así que no tienes que instalar nada para ejecutarlos. Si tu
  intérprete se llama `python3`, configura `PYTHON=python3` antes de ejecutar las
  pruebas.

El cliente está `@modelcontextprotocol/client` fijado en 2.4.0. TypeScript está
fijado en 6.0.3 y `@types/node` en 26.0.0. La `cross-spawn` anulación fija
la confirmación de la versión 7.1.1 de upstream `f408280b07671b1c24d22c7282259016da80403a`,
siguiendo la misma convención del repositorio que usa la [solución de núcleo sin estado](../../../17-stateless-core/solution/typescript/README.md)
. npm verifica la integridad del archivo de la versión bloqueada.

## Ejecutar las pruebas

Desde esta carpeta:

```powershell
npm ci
npm run build
npm test
```

Espera `tests 30`, `pass 30` y `fail 0` en menos de 15 segundos. Cada prueba
inicia su propio proceso par y lo detiene al terminar la prueba.

## Cómo funciona la suite

Las pruebas no incluyen un servidor MCP. Inician los pares de Python desde
`../python` con `python <peer>.py`:

| Par | Qué es |
| --- | --- |
| `auth_error_peer.py` | Un servidor stdio estricto de 2026-07-28. `get_forecast` requiere `WEATHER_TOKEN=let-me-in`, o devuelve `-32010`. Responde `initialize` con `-32022`. |
| `legacy_peer.py` | Un servidor stdio congelado de 2025-11-25. `--discover-error` elige cómo responder `server/discover`. |
| `broken_peer.py` | Un par inactivo que no responde o escribe datos basura. |
| `http_peer.py` | Un servidor Streamable HTTP congelado de 2025-11-25 que responde `server/discover` con 400, 401 o 403. |

Los asistentes de `src` se encargan del trabajo del laboratorio:

- `trace.ts` registra todos los mensajes JSON-RPC, ya sea por stdio (`recordTransport`) o
  HTTP (`recordingFetch`). `proveRevision()` determina solo a partir del registro
  qué revisión se ejecutó. `requireModern()` lanza una excepción `SilentDowngradeError` a menos que
  el registro muestre un `server/discover` correcto y que cada solicitud posterior
  lleve `2026-07-28` en `_meta`. Úsalo como control de CI.
- `peers.ts` inicia los pares. `InPlaceStdioClientTransport` es una subclase
  vacía de `StdioClientTransport`. SDK 2.4.0 ejecuta la prueba de stdio en un proceso hermano
  de corta duración solo para la clase base, así que la subclase mantiene
  la prueba en el proceso de la sesión, donde el registro puede verla.
- `outcomes.ts` informa `unsupported` cuando el par no anuncia una
  capacidad ni enumera una herramienta, sin enviar la solicitud. Informa
  `failed` cuando se envía una solicitud y falla.
- `policy.ts` contiene la regla de permisos del laboratorio, descrita en
  [Comportamiento observado del SDK](#observed-sdk-behavior).

## Qué demuestra cada prueba

Los nombres de las pruebas aparecen como `suite > test`.

| Prueba | Qué demuestra | Regla |
| --- | --- | --- |
| un par 2026-07-28 en modo automático > detecta 2026-07-28, nunca envía initialize y obtiene contenido estructurado válido según el esquema | `mode: 'auto'` proporciona `getProtocolEra() === 'modern'` y `2026-07-28`. El registro es `server/discover`, `tools/list`, `tools/call`, cada solicitud lleva `2026-07-28` en `_meta`y `requireModern()` se ejecuta correctamente. | stdio: un cliente de ambas eras "**DEBERÍA** probar con `server/discover` antes de enviar cualquier otra solicitud" ([stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)) |
| un par 2026-07-28 en modo automático > realiza la prueba en un proceso hermano con el StdioClientTransport base, por lo que el registro de la sesión no puede demostrar la era | Con el `StdioClientTransport`base, el registro de la sesión empieza en `tools/list`, así que `proveRevision()` indica `unproven` y `requireModern()` lanza una excepción, aunque `getProtocolEra()` indica `modern`. | Práctica: demuestra la era a partir de un registro que hayas grabado |
| un par 2025-11-25 en modo automático > recurre a initialize cuando el servidor/devuelve method-not-found, invalid-params, un resultado definido por la implementación o un resultado vacío para discover (4 pruebas) | `-32601`, `-32602`, `-32000` y un resultado vacío recurren a `initialize` en `2025-11-25`. La llamada sigue funcionando y `requireModern()` lanza una excepción. | stdio: «La alternativa **NO DEBE** depender de un código de error específico» |
| un par 2025-11-25 en modo automático > muestra initialize, pero no la prueba, cuando el StdioClientTransport base realiza la prueba en un proceso hermano | Con la prueba en el proceso hermano, el registro de la sesión muestra `initialize` y `notifications/initialized` y ningún `server/discover`. | Práctica, como arriba |
| una degradación silenciosa falla > el modo de versión fija rechaza un par 2025-11-25 antes de initialize | `{ pin: '2026-07-28' }` rechaza con el código `SdkError` de código `EraNegotiationFailed`. Solo se envió `server/discover` . | [Control de versiones](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#compatibility-matrix), cliente moderno contra servidor antiguo: «En stdio, los clientes **DEBERÍAN** enviar `server/discover` primero para fallar de forma determinista» |
| una degradación silenciosa falla > el modo de versión fija con una prueba en proceso hermano nunca inicia el proceso propio de la sesión | Con la prueba en el proceso hermano, el modo de versión fija falla antes de que el proceso de la sesión envíe nada. | Control de versiones, como arriba |
| una degradación silenciosa falla > el modo predeterminado se comunica en 2025-11-25 sin prueba, y el control del registro lo detecta | El modo predeterminado (`'legacy'`) envía `initialize` primero, se conecta en `2025-11-25`y la llamada funciona. Solo `requireModern()` se da cuenta. | Práctica: el control del registro del laboratorio |
| una degradación silenciosa falla > el modo predeterminado falla de forma explícita ante un par que solo admite 2026-07-28 | El par estricto rechaza `initialize` con `UnsupportedProtocolVersionError` (`-32022`) y `supported: ['2026-07-28']`, así que `connect()` rechaza. | [Control de versiones](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#compatibility-matrix): un cliente antiguo contra un servidor moderno falla, y el código de error está definido por la implementación. Un servidor que solo admite versiones modernas "**DEBERÍA** indicar las versiones del protocolo que admite en cualquier error que devuelva a una solicitud `initialize` » |
| un par que nunca responde a la prueba > se considera antiguo en stdio tras el tiempo de espera de 500 ms de la prueba en modo automático | Si no hay respuesta en `probe.timeoutMs` recurre a `initialize`. | stdio: «no responde dentro de un tiempo de espera razonable: el servidor es antiguo» |
| un par que nunca responde a la prueba > falla en el modo de versión fija en vez de recurrir a otra opción | El mismo silencio provoca un rechazo con `EraNegotiationFailed` en modo de versión fija. | Control de versiones, como arriba: fallar de forma determinista |
| un par que nunca responde a la prueba > falla dentro del límite cuando el par está (inactivo o envía datos basura) | Un par inactivo se rechaza con el código `SdkError` de código `RequestTimeout` dentro de los tiempos de espera de la prueba y de la solicitud. El registro permanece `unproven`. | Práctica: establece límites para todas las esperas |
| la autenticación nunca determina una era mediante Streamable HTTP > un 401 en la prueba rechaza la conexión() y nunca envía initialize | Un 401 provoca un rechazo con el código `SdkHttpError` de código `ClientHttpAuthentication`, estado 401. El único intercambio HTTP es la prueba. | Práctica: los 401 y 403 provienen de [la autorización](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization), no del control de versiones |
| la autenticación nunca determina una era mediante Streamable HTTP > un 403 con insufficient_scope se propaga como InsufficientScopeError y nunca envía initialize | Un 403 con `WWW-Authenticate: Bearer error="insufficient_scope"` se rechaza con `InsufficientScopeError`, que no es un `SdkError`. No se envía `initialize`. | Igual que arriba |
| la autenticación nunca determina una era mediante Streamable HTTP > un 403 sin más en la prueba se rechaza con ClientHttpForbidden | Un 403 sin ese encabezado se rechaza con el código `SdkHttpError` de código `ClientHttpForbidden`. La prueba responde a la consulta con un `fetch` doble local. | Igual que arriba |
| una interrupción no demuestra la era mediante Streamable HTTP > un 500 en la prueba se rechaza con EraNegotiationFailed | Un 500 se rechaza con el código `SdkHttpError` de código `EraNegotiationFailed`, estado 500. Usa un doble. | Práctica: una interrupción no demuestra la era |
| una interrupción no demuestra la era mediante Streamable HTTP > si no hay respuesta dentro del tiempo de espera de la prueba, se rechaza con RequestTimeout | Una prueba bloqueada se rechaza con el código `SdkError` de código `RequestTimeout` mediante HTTP. No recurre a otra opción. Usa un doble. | Igual que arriba |
| un 400 vacío en la prueba > recurre a 2025-11-25 en modo automático | Un 400 vacío recurre a `initialize`, luego `tools/list` y `tools/call` funcionan. | Streamable HTTP: ante un 400, el cliente "**DEBERÍA** inspeccionar el cuerpo de la respuesta»; un cuerpo vacío significa «recurrir a `initialize`" ([Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#backward-compatibility)) |
| un 400 vacío en la prueba > falla en el modo de versión fija en vez de recurrir a otra opción | El mismo 400 se rechaza con `EraNegotiationFailed` en modo de versión fija. | Igual que arriba |
| no admitido no significa fallido > informa que una capacidad y una herramienta no están disponibles, sin enviarlas | `resources` y `get_alerts` son `unsupported`. Ni `resources/list` ni `tools/call` se envía. | Práctica: no disponible y fallido requieren soluciones distintas |
| un error de permisos es un fallo, nunca una degradación > una llamada tools/está fallida, y la sesión permanece en 2026-07-28 | `-32010` en `tools/call` es `failed`, la era permanece `modern`y no se envía `initialize` . Con el token, la llamada se `ok`. | Práctica: corrige las credenciales, nunca hagas una degradación |
| un error de permisos es un fallo, nunca una degradación > el modo automático de SDK 2.4.0 interpreta una prueba stdio denegada como una versión antigua y envía initialize | Con `--guard-discover`, la prueba recibe `-32010`y `'auto'` envía `initialize` de todos modos. Registra el comportamiento del SDK. | stdio, literalmente: «cualquier otro error... significa que el servidor es antiguo» |
| un error de permisos es un fallo, nunca una degradación > el control del laboratorio detiene una prueba stdio denegada antes de initialize | `refusePermissionFallback()` rechaza `connect()` con `PermissionDeniedError` antes de que se envíe `initialize` . | Práctica: la desviación deliberada del laboratorio respecto de la norma literal |
| un error de permisos es un fallo, nunca una degradación > el modo de versión fija también detiene una prueba stdio denegada antes de initialize | El modo de versión fija rechaza con `EraNegotiationFailed`y solo se envió `server/discover` . | Control de versiones, como arriba: fallar de forma determinista |
| el contenido estructurado que incumple el esquema de salida > lo rechaza el cliente y se informa como error (moderno, heredado) | Con `--bad-output`, `callTool()` produce `ProtocolError` `-32602` «El contenido estructurado no coincide con el esquema de salida de la herramienta», en ambas generaciones. El contenido incorrecto está en el cable, así que la herramienta sí se ejecutó. | [Herramientas](https://modelcontextprotocol.io/specification/2026-07-28/server/tools#output-schema): «Los servidores **DEBEN** proporcionar resultados estructurados que se ajusten a este esquema» y «Los clientes **DEBERÍAN** validar los resultados estructurados conforme a este esquema» |
| el contenido estructurado que incumple el esquema de salida > no se comprueba con SDK 2.4.0 cuando callTool() se ejecuta antes de listTools() | Sin un `listTools()`, `callTool()` devuelve el contenido incorrecto sin error. Registra el comportamiento del SDK. | Igual que arriba |

## Comportamiento observado del SDK

Estos resultados proceden de las ejecuciones de prueba del 2026-12-05 con SDK 2.4.0, Node.js 26.14.0
y Python 3.13.14 en Windows.

- **La sonda de stdio se ejecuta en un proceso hermano.** La
  `StdioClientTransport` ejecuta las sondas en un segundo proceso de corta duración, así que el
  rastro de tu sesión nunca muestra `server/discover`. Usa una subclase, como
  `InPlaceStdioClientTransport`, si necesitas la sonda en el mismo rastro.
- **La autenticación en HTTP nunca selecciona una generación.** Un 401 da
  `SdkHttpError(ClientHttpAuthentication)` y un 403 sin más da
  `SdkHttpError(ClientHttpForbidden)`. Un 403 con
  `error="insufficient_scope"` da `InsufficientScopeError` en cambio: el
  transporte lo lanza en la ruta de escalado de ámbito cuando no has configurado un proveedor de
  OAuth, y el error llega a `connect()` sin cambios. Captura ambos si
  gestionas los 403. Python SDK 2.3.0 recurre al modo alternativo con un 401 sin más; TypeScript SDK
  2.4.0 no lo hace.
- **Un error de permiso en la sonda de stdio sí selecciona una generación.** `'auto'`
  trata `-32010` como cualquier otro error no reconocido y envía `initialize`.
  Eso cumple literalmente la regla de stdio, pero oculta el problema real.
  Usa el modo de fijación, o una protección como `refusePermissionFallback()`.
- **La validación de salida necesita una caché precalentada.** `callTool()` comprueba
  `structuredContent` con el `outputSchema` almacenado en caché por una llamada anterior a
  `listTools()`, en ambas generaciones. Sin esa llamada, no valida. Por eso
  el cliente `tryTool()` primero enumera las herramientas.
- **Un par de stdio desconectado alcanza `initialize`.** El silencio en la sonda de stdio
  significa heredado, así que `'auto'` envía `initialize` y luego agota el tiempo de espera con
  `RequestTimeout`. Pasa `{ timeout }` a `connect()` para limitar esa espera.

## No cubierto

**NO VERIFICADO:**

- **Linux y macOS.** La suite solo se ejecutó en Windows. La CI de ejemplo la ejecuta en
  Linux, y todavía no se ha ejecutado en ninguna ejecución de CI.
- **El `-32022` reintento correctivo.** La suite de Python comprueba que un cliente
  vuelve a intentarlo una vez con una versión común después de `-32022`. Este port no lo hace, porque
  necesitaría un cliente que ofreciera primero una versión desconocida. La
  `supportedProtocolVersions` opción del SDK podría permitirlo, pero no se probó.
- **`-32020` y `-32021` en la sonda.** Ningún par congelado los envía, así que no se probó cómo los
  gestiona el SDK.
- **Público `npm ci`.** El archivo de bloqueo registra el proxy npm interno que usan los
  otros archivos de bloqueo confirmados. `npm ci` del registro público no se
  ejecutó.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Descargo de responsabilidad**:
Este documento ha sido traducido utilizando el servicio de traducción automática [Co-op Translator](https://github.com/Azure/co-op-translator). Aunque nos esforzamos por la precisión, tenga en cuenta que las traducciones automatizadas pueden contener errores o inexactitudes. El documento original en su idioma nativo debe considerarse la fuente autorizada. Para información crítica, se recomienda una traducción profesional humana. No somos responsables de cualquier malentendido o interpretación errónea que surja del uso de esta traducción.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->