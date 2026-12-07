# Ejercicio de pares antiguos en TypeScript

> Esta lección está dirigida a la [especificación MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Esta es la versión en TypeScript del ejercicio de pares antiguos/pares modernos de la lección.
Conecta el cliente oficial de TypeScript a los mismos pares congelados que utiliza la
[solución de Python](../../../../../../03-GettingStarted/20-migrate-legacy-peer/solution/python) y luego demuestra a partir de la comunicación qué
revisión del protocolo se ejecutó. Las pruebas muestran cuándo el SDK 2.4.0 recurre a 2025-11-25, cuándo
se niega y cómo hacer que falle una degradación silenciosa.

Lee primero la [lección](../../README.md) y la
[tarjeta de migración de TypeScript](../../cards/typescript.md) . Explican las
reglas que comprueba este conjunto de pruebas.

## Qué necesitas

- Node.js 26.14.0.
- Python 3.10 o posterior en tu `PATH` como `python`. Los pares solo usan la
  biblioteca estándar de Python, por lo que no tienes que instalar nada para ellos. Si tu
  intérprete se llama `python3`, establece `PYTHON=python3` antes de ejecutar las
  pruebas.

La versión del cliente `@modelcontextprotocol/client` está fijada en 2.4.0. La de TypeScript
está fijada en 6.0.3 y la de `@types/node` en 26.0.0. La `cross-spawn` anulación fija
el commit de la versión original 7.1.1 `f408280b07671b1c24d22c7282259016da80403a`,
la misma convención del repositorio que usa la [solución principal sin estado](../../../17-stateless-core/solution/typescript/README.md)
. npm comprueba la integridad del archivo indicado en el archivo de bloqueo.

## Ejecutar las pruebas

Desde esta carpeta:

```powershell
npm ci
npm run build
npm test
```

Deberías obtener `tests 30`, `pass 30` y `fail 0` en menos de 15 segundos. Cada prueba
inicia su propio proceso de par y lo detiene al terminar.

## Cómo funciona el conjunto de pruebas

Las pruebas no incluyen un servidor MCP. Inician los pares de Python desde
`../python` con `python <peer>.py`:

| Par | Qué es |
| --- | --- |
| `auth_error_peer.py` | Un servidor stdio estricto de 2026-07-28. `get_forecast` necesita `WEATHER_TOKEN=let-me-in`, o devuelve `-32010`. Responde a `initialize` con `-32022`. |
| `legacy_peer.py` | Un servidor stdio congelado de 2025-11-25. `--discover-error` determina cómo responde a `server/discover`. |
| `broken_peer.py` | Un par inactivo que permanece en silencio o escribe datos basura. |
| `http_peer.py` | Un servidor Streamable HTTP congelado de 2025-11-25 que responde a `server/discover` con 400, 401 o 403. |

Las funciones auxiliares de `src` realizan el trabajo del laboratorio:

- `trace.ts` registra cada mensaje JSON-RPC, tanto en stdio (`recordTransport`) como en
  HTTP (`recordingFetch`). `proveRevision()` determina únicamente a partir de la traza
  qué revisión se ejecutó. `requireModern()` lanza una excepción `SilentDowngradeError` a menos que
  la traza muestre un `server/discover` correcto y que cada solicitud posterior
  incluyera `2026-07-28` en `_meta`. Úsalo como control de CI.
- `peers.ts` inicia los pares. `InPlaceStdioClientTransport` es una subclase vacía
  de `StdioClientTransport`. El SDK 2.4.0 ejecuta el sondeo stdio en un
  proceso hermano de corta duración solo para la clase base, por lo que la subclase mantiene
  el sondeo en el proceso de la sesión, donde la traza puede verlo.
- `outcomes.ts` informa de `unsupported` cuando el par no anuncia una
  capacidad o no incluye una herramienta en la lista, sin enviar la solicitud. Informa de
  `failed` cuando una solicitud se envió y falló.
- `policy.ts` contiene la regla de permisos del laboratorio, descrita en
  [Comportamiento observado del SDK](#observed-sdk-behavior).

## Qué demuestra cada prueba

Los nombres de las pruebas se muestran como `suite > test`.

| Prueba | Qué demuestra | Regla |
| --- | --- | --- |
| un par 2026-07-28 en modo automático > descubre 2026-07-28, nunca envía initialize y obtiene contenido estructurado válido según el esquema | `mode: 'auto'` proporciona `getProtocolEra() === 'modern'` y `2026-07-28`. La traza es `server/discover`, `tools/list`, `tools/call`, cada solicitud incluye `2026-07-28` en `_meta`, y `requireModern()` pasa. | stdio: un cliente compatible con ambas eras "**DEBERÍA** sondear con `server/discover` antes de enviar cualquier otra solicitud" ([stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)) |
| un par 2026-07-28 en modo automático > sondea en un proceso hermano con el StdioClientTransport base, por lo que la traza de la sesión no puede demostrar la era | Con el `StdioClientTransport`base, la traza de la sesión comienza en `tools/list`, por lo que `proveRevision()` indica `unproven` y `requireModern()` lanza una excepción, aunque `getProtocolEra()` indica `modern`. | Práctica: demostrar la era a partir de una comunicación registrada |
| un par 2025-11-25 en modo automático > recurre a initialize cuando server/discover devuelve método no encontrado, parámetros no válidos, error definido por la implementación o resultado vacío (4 pruebas) | `-32601`, `-32602`, `-32000` y un resultado vacío hacen que se recurra a `initialize` en `2025-11-25`. La llamada sigue funcionando y `requireModern()` lanza una excepción. | stdio: "La alternativa **NO DEBE** depender de un código de error específico" |
| un par 2025-11-25 en modo automático > muestra initialize pero no el sondeo cuando el StdioClientTransport base sondea en un proceso hermano | Con el sondeo en un proceso hermano, la traza de la sesión muestra `initialize` y `notifications/initialized` pero no `server/discover`. | Práctica, como antes |
| una degradación silenciosa falla > el modo de fijación rechaza un par 2025-11-25 antes de initialize | `{ pin: '2026-07-28' }` rechaza con `SdkError` código `EraNegotiationFailed`. Solo se envió `server/discover` . | [Control de versiones](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#compatibility-matrix), cliente moderno frente a servidor antiguo: "En stdio, los clientes **DEBERÍAN** enviar `server/discover` primero para fallar de forma determinista" |
| una degradación silenciosa falla > el modo de fijación con un sondeo en un proceso hermano nunca inicia el propio proceso de la sesión | Con el sondeo en un proceso hermano, el modo de fijación falla antes de que el proceso de la sesión envíe nada. | Control de versiones, como antes |
| una degradación silenciosa falla > el modo predeterminado usa 2025-11-25 sin sondeo y el control de traza lo detecta | El modo predeterminado (`'legacy'`) envía `initialize` primero, se conecta con `2025-11-25`y la llamada funciona. Solo `requireModern()` lo detecta. | Práctica: el control de traza del laboratorio |
| una degradación silenciosa falla > el modo predeterminado falla de forma explícita frente a un par que solo admite 2026-07-28 | El par estricto rechaza `initialize` con `UnsupportedProtocolVersionError` (`-32022`) y `supported: ['2026-07-28']`, por lo que `connect()` rechaza la conexión. | [Control de versiones](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#compatibility-matrix): un cliente antiguo frente a un servidor moderno falla, y el código de error lo define la implementación. Un servidor solo moderno "**DEBERÍA** indicar las versiones del protocolo que admite en cualquier error que devuelva a una solicitud `initialize` " |
| un par que nunca responde al sondeo > se considera antiguo en stdio tras el tiempo de espera de 500 ms del sondeo en modo automático | Si no hay respuesta en `probe.timeoutMs` se recurre a `initialize`. | stdio: "no responde dentro de un tiempo de espera razonable: el servidor es antiguo" |
| un par que nunca responde al sondeo > falla en modo de fijación en lugar de recurrir a la versión anterior | El mismo silencio provoca el rechazo con `EraNegotiationFailed` en modo de fijación. | Control de versiones, como antes: fallar de forma determinista |
| un par que nunca responde al sondeo > falla dentro del límite cuando el par está inactivo (silencio, datos basura) | Un par inactivo provoca el rechazo con `SdkError` código `RequestTimeout` dentro de los tiempos de espera del sondeo y de la solicitud. La traza permanece `unproven`. | Práctica: limitar cada espera |
| la autenticación nunca selecciona una era en Streamable HTTP > un 401 en el sondeo rechaza connect() y nunca envía initialize | Un 401 provoca el rechazo con `SdkHttpError` código `ClientHttpAuthentication`, estado 401. El único intercambio HTTP es el sondeo. | Práctica: 401 y 403 provienen de la [autorización](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization), no del control de versiones |
| la autenticación nunca selecciona una era en Streamable HTTP > un 403 con insufficient_scope se propaga como InsufficientScopeError y nunca envía initialize | Un 403 con `WWW-Authenticate: Bearer error="insufficient_scope"` provoca el rechazo con `InsufficientScopeError`, que no es un `SdkError`. No hay `initialize`. | Igual que antes |
| la autenticación nunca selecciona una era en Streamable HTTP > un 403 sin más en el sondeo provoca el rechazo con ClientHttpForbidden | Un 403 sin esa cabecera provoca el rechazo con `SdkHttpError` código `ClientHttpForbidden`. La prueba responde al sondeo con un stub local de `fetch` . | Igual que antes |
| una interrupción no es evidencia de la era en Streamable HTTP > un 500 en el sondeo provoca el rechazo con EraNegotiationFailed | Un 500 provoca el rechazo con `SdkHttpError` código `EraNegotiationFailed`, estado 500. Usa un stub. | Práctica: una interrupción no es evidencia de la era |
| una interrupción no es evidencia de la era en Streamable HTTP > la ausencia de respuesta dentro del tiempo de espera del sondeo provoca el rechazo con RequestTimeout | Un sondeo bloqueado provoca el rechazo con `SdkError` código `RequestTimeout` en HTTP. No recurre a la versión anterior. Usa un stub. | Igual que antes |
| un 400 vacío en el sondeo > recurre a 2025-11-25 en modo automático | Un 400 vacío hace que se recurra a `initialize`, y luego `tools/list` y `tools/call` funcionan. | Streamable HTTP: ante un 400, el cliente "**DEBERÍA** inspeccionar el cuerpo de la respuesta"; un cuerpo vacío significa "recurrir a `initialize`" ([Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#backward-compatibility)) |
| un 400 vacío en el sondeo > falla en modo de fijación en lugar de recurrir a la versión anterior | El mismo 400 provoca el rechazo con `EraNegotiationFailed` en modo de fijación. | Igual que antes |
| no admitido no significa fallido > informa de una capacidad y una herramienta ausentes como no admitidas sin enviar las solicitudes correspondientes | `resources` y `get_alerts` son `unsupported`. No se envían ni `resources/list` ni `tools/call` . | Práctica: lo no admitido y lo fallido requieren soluciones distintas |
| un error de permisos es un fallo, nunca una degradación > una llamada tools/denegada falla y la sesión permanece en 2026-07-28 | `-32010` en `tools/call` es `failed`, la era sigue siendo `modern`y no se envía `initialize` . Con el token, la llamada es `ok`. | Práctica: corregir las credenciales, nunca degradar |
| un error de permisos es un fallo, nunca una degradación > el modo automático del SDK 2.4.0 interpreta un sondeo stdio denegado como antiguo y envía initialize | Con `--guard-discover`, el sondeo recibe `-32010`y `'auto'` envía `initialize` de todos modos. Registra el comportamiento del SDK. | stdio, al pie de la letra: "cualquier otro error ... el servidor es antiguo" |
| un error de permisos es un fallo, nunca una degradación > el control del laboratorio detiene un sondeo stdio denegado antes de initialize | `refusePermissionFallback()` rechaza `connect()` con `PermissionDeniedError` antes de que se envíe `initialize` . | Práctica: la desviación deliberada del laboratorio respecto a la letra |
| un error de permisos es un fallo, nunca una degradación > el modo de fijación también detiene un sondeo stdio denegado antes de initialize | El modo de fijación provoca el rechazo con `EraNegotiationFailed`, y solo se envió `server/discover` . | Control de versiones, como antes: fallar de forma determinista |
| el contenido estructurado que incumple el esquema de salida > el cliente lo rechaza y lo informa como fallido (moderno, heredado) | Con `--bad-output`, `callTool()` lanza `ProtocolError` `-32602` "El contenido estructurado no coincide con el esquema de salida de la herramienta", en ambas eras. El contenido incorrecto está en el cable, así que la herramienta sí se ejecutó. | [Herramientas](https://modelcontextprotocol.io/specification/2026-07-28/server/tools#output-schema): "Los servidores **DEBEN** proporcionar resultados estructurados que se ajusten a este esquema" y "Los clientes **DEBERÍAN** validar los resultados estructurados con respecto a este esquema" |
| el contenido estructurado que incumple el esquema de salida > no se comprueba en SDK 2.4.0 cuando callTool() se ejecuta antes de listTools() | Sin una llamada anterior a `listTools()`, `callTool()` devuelve el contenido incorrecto sin ningún error. Registra el comportamiento del SDK. | Igual que arriba |

## Comportamiento observado del SDK

Estos resultados provienen de las pruebas del 2026-12-05 con SDK 2.4.0, Node.js 26.14.0
y Python 3.13.14 en Windows.

- **La prueba de stdio se ejecuta en un proceso hermano.** La prueba base
  `StdioClientTransport` se ejecuta en un segundo proceso de corta duración, así que el
  registro de tu sesión nunca muestra `server/discover`. Usa una subclase, como
  `InPlaceStdioClientTransport`, si necesitas que la prueba aparezca en el mismo registro.
- **La autenticación en HTTP nunca selecciona una era.** Un 401 devuelve
  `SdkHttpError(ClientHttpAuthentication)` y un 403 sin más devuelve
  `SdkHttpError(ClientHttpForbidden)`. Un 403 con
  `error="insufficient_scope"` devuelve `InsufficientScopeError` en su lugar: el
  paso de aumento de permisos del transporte lanza este error cuando no has configurado un
  proveedor OAuth, y el error llega a `connect()` sin cambios. Captura ambos si
  gestionas los 403. Python SDK 2.3.0 recurre a la alternativa en un 401 sin más; TypeScript SDK
  2.4.0 no lo hace.
- **Un error de permisos en la prueba de stdio sí selecciona una era.** `'auto'`
  trata `-32010` como cualquier otro error no reconocido y envía `initialize`.
  Eso sigue literalmente la regla de stdio, pero oculta el problema real.
  Usa el modo de versión fija o una condición como `refusePermissionFallback()`.
- **La validación de la salida necesita una caché precalentada.** `callTool()` comprueba
  `structuredContent` con respecto a `outputSchema`, almacenado en caché por una llamada anterior a
  `listTools()`, en ambas eras. Sin esa llamada, no valida. Por eso
  `tryTool()` primero enumera las herramientas.
- **Un par de stdio desconectado llega a `initialize`.** El silencio durante la prueba de stdio
  significa que se usa la versión heredada, así que `'auto'` envía `initialize` y luego agota el tiempo de espera con
  `RequestTimeout`. Pasa `{ timeout }` a `connect()` para limitar esa espera.

## No cubierto

**SIN VERIFICAR:**

- **Linux y macOS.** El conjunto de pruebas solo se ejecutó en Windows. Una ejecución de CI de muestra lo ejecuta en
  Linux, y todavía no se ha ejecutado en ninguna ejecución de CI.
- **El reintento correctivo de `-32022`.** El conjunto de pruebas de Python comprueba que un cliente
  vuelve a intentarlo una vez con una versión mutua después de `-32022`. Esta adaptación no lo hace porque
  necesitaría un cliente que ofrezca primero una versión desconocida. La opción
  `supportedProtocolVersions` del SDK podría permitirlo, pero no se probó.
- **`-32020` y `-32021` en la prueba.** Ningún par congelado los envía, así que no se probó
  cómo los gestiona el SDK.
- **`npm ci` público.** El archivo de bloqueo registra el proxy npm interno que usan los
  otros archivos de bloqueo confirmados. No se ejecutó `npm ci` del registro público.
  ejecución.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Descargo de responsabilidad**:
Este documento ha sido traducido utilizando el servicio de traducción automática [Co-op Translator](https://github.com/Azure/co-op-translator). Aunque nos esforzamos por la precisión, tenga en cuenta que las traducciones automatizadas pueden contener errores o inexactitudes. El documento original en su idioma nativo debe considerarse la fuente autorizada. Para información crítica, se recomienda una traducción profesional humana. No somos responsables de cualquier malentendido o interpretación errónea que surja del uso de esta traducción.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->