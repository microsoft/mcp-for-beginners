# Tarjeta de migración de TypeScript

> Esta lección tiene como objetivo la [especificación MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Usa esta tarjeta para migrar un servidor y cliente MCP de TypeScript desde el paquete
`@modelcontextprotocol/sdk` paquete (y anteriores) a los
paquetes modulares (2026-07-28). Todos los nombres de API de aquí se verificaron con la
[etiqueta v2.4.0](https://github.com/modelcontextprotocol/typescript-sdk/tree/v2.4.0)
del código fuente del SDK.

> [!IMPORTANT]
> El paso 5 se ejecutó con Node.js 26.14.0 y Python 3.13.14 (2026-12-04). Los
> otros fragmentos no se ejecutaron por separado. Los nombres de API y el comportamiento citado
> provienen del código fuente etiquetado y de la documentación enlazada en cada sección.

Las dos guías oficiales son:

- [Migración de v1.x a v2](https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/docs/migration/upgrade-to-v2.md):
  el cambio de paquete.
- [Compatibilidad con la revisión 2026-07-28](https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/docs/migration/support-2026-07-28.md):
  el cambio de protocolo. Los números de línea siguientes se refieren a este archivo, salvo que se indique lo contrario.

## Paso 1: Deja atrás el monolito v1

v1 incluía todo en `@modelcontextprotocol/sdk`. v2 lo divide:

| Paquete | Versión | Qué importas de él |
| --- | --- | --- |
| `@modelcontextprotocol/client` | 2.4.0 | `Client`, `StreamableHTTPClientTransport`. Stdio está en el subpath: `./stdio` subruta: `StdioClientTransport`. |
| `@modelcontextprotocol/server` | 2.4.0 | `McpServer`, `createMcpHandler`. Stdio está en el subpath: `./stdio` subruta: `serveStdio`, `StdioServerTransport`. |
| `@modelcontextprotocol/core` | 2.4.0 | Zod `*Schema` constantes. |
| `@modelcontextprotocol/node` | 2.1.2 | `toNodeHandler`. El adaptador de Node tiene su propia secuencia de versiones. |

Ejecuta el codemod en la raíz del paquete, no en `./src`, porque también reescribe
`package.json` (`skills/mcp-typescript-sdk-upgrade-to-v2/SKILL.md` L21-26):

```bash
npx @modelcontextprotocol/codemod@latest v1-to-v2 .
grep -rn '@mcp-codemod-error' .
```

El codemod se encarga de la mayoría de los cambios de nombre. Los que notarás son:

- **Las importaciones de Stdio pasan a una subruta**
  ([imports-transports.md](https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/skills/mcp-typescript-sdk-upgrade-to-v2/references/imports-transports.md)
  L14-30). `@modelcontextprotocol/sdk/client/stdio.js` se convierte en
  `@modelcontextprotocol/client/stdio`.
- **El registro variádico `server.tool()` se elimina**
  ([server-registration.md](https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/skills/mcp-typescript-sdk-upgrade-to-v2/references/server-registration.md)
  L3-17). Usa `server.registerTool(name, { description, inputSchema, outputSchema }, handler)`.
- **`McpError` ahora es `ProtocolError`**
  ([errors.md](https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/skills/mcp-typescript-sdk-upgrade-to-v2/references/errors.md)
  L5-9, L33-35). Los errores locales son `SdkError`, y los errores HTTP son
  `SdkHttpError` con un tipo `.status`.

## Paso 2: La actualización por sí sola sigue hablando 2025-11-25

Cambiar los paquetes no cambia el protocolo. La guía de actualización lo dice en el paso 7
(`SKILL.md` L38-44): un servidor que todavía llama a
`server.connect(new StdioServerTransport())` solo sirve a clientes de la era 2025, y
«un cliente fijado a 2026-07-28 no puede conectarse a él». Del lado del cliente,
«De forma predeterminada, `Client.connect()` realiza el mismo `initialize` intercambio
que v1.x, byte por byte» (L43-44).

Así que un cliente predeterminado creado a mano sigue siendo un cliente heredado:

```typescript
// Still 2025-11-25 after the upgrade: no versionNegotiation option
import { Client } from '@modelcontextprotocol/client';
import { StdioClientTransport } from '@modelcontextprotocol/client/stdio';

const client = new Client({ name: 'migration-lab', version: '1.0.0' });
await client.connect(new StdioClientTransport({ command: 'node', args: ['build/server.js'] }));
```

## Paso 3: Habilítalo en el cliente

Agrega `versionNegotiation` a las opciones del cliente (L47-58;
`packages/client/src/client/client.ts` L234):

```typescript
const client = new Client(
    { name: 'migration-lab', version: '1.0.0' },
    { versionNegotiation: { mode: 'auto', probe: { timeoutMs: 5000 } } }
);
await client.connect(transport);
client.getProtocolEra(); // 'modern' | 'legacy'
client.getNegotiatedProtocolVersion(); // '2026-07-28' against a modern server
```

`VersionNegotiationMode` está en `'legacy' | 'auto' | { pin: string }`
(`packages/client/src/client/versionNegotiation.ts` L90). `getProtocolEra()`
y `getNegotiatedProtocolVersion()` están en `client.ts` L1397 y L1386.

| `mode` | Qué ocurre con un par que solo admite 2025 |
| --- | --- |
| ausente o `'legacy'` (predeterminado) | No sondea. `initialize`, como en v1. |
| `'auto'` | Sondea `server/discover`, luego vuelve a `initialize`. `getProtocolEra()` devuelve `'legacy'`. |
| `{ pin: '2026-07-28' }` | No hay alternativa. `connect()` rechaza con `SdkError(EraNegotiationFailed)` (L57-58; «no hay alternativa en el modo de fijación» en `versionNegotiation.ts` L528-530). |

La fila de fijación es la regla de este laboratorio «si la degradación silenciosa falla», incorporada en el SDK.

### Qué `'auto'` considera evidencia de la era

La política de sondeo de la guía (L68-89) coincide con las reglas de la especificación para
[stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)
y
[HTTP transmitible](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#backward-compatibility)
la compatibilidad con versiones anteriores, y es más estricta que Python SDK 2.3.0 con la autenticación:

- **La autenticación nunca determina la era.** «Un HTTP `401` o `403` rechazo del sondeo
  nunca es evidencia de la era». `connect()` rechaza con un `SdkHttpError` cuyo código es
  `ClientHttpAuthentication` o `ClientHttpForbidden`, y no vuelve a la alternativa
  (L75-82). En el código fuente, el sondeo lo clasifica como `'auth-required'`
  (`versionNegotiation.ts` L410).
- **Un 5xx tampoco es evidencia de la era.** Lo rechaza con
  `SdkHttpError(EraNegotiationFailed)` (L82-83).
- **Los tiempos de espera dependen del transporte.** En stdio, si no hay respuesta en `timeoutMs`
  significa que es heredado, así que el cliente vuelve a la alternativa. En HTTP, lo rechaza con
  `SdkError(RequestTimeout)` (L83-87). `timeoutMs` está en
  `versionNegotiation.ts` L53.
- **El sondeo de stdio se ejecuta en un proceso hermano.** En `StdioClientTransport`, el
  SDK sondea desde un segundo proceso de corta duración. El proceso de tu propia sesión
  nunca ve `server/discover` (L91-98). La razón que da la guía: los servidores rmcp terminan
  con cualquier solicitud que llegue antes de `initialize`. Por lo tanto, una captura de tráfico de TypeScript
  no mostrará el sondeo como lo hace el registro de Python de este laboratorio
  . Registra el proceso hermano o consulta `getProtocolEra()`.

La guía también indica quiénes no deberían usar de forma predeterminada `'auto'`: herramientas CLI que crean un proceso por invocación
y herramientas de depuración, porque el sondeo modifica las transcripciones registradas (L118-123).

## Paso 4: Ofrece ambas eras en el servidor

Un servidor creado con `McpServer` no cambia. Lo que cambia es su punto de entrada.

**Stdio.** Reemplaza `await server.connect(new StdioServerTransport())` por
`serveStdio(() => buildServer())` de `@modelcontextprotocol/server/stdio`
(L197-213). Pasa `{ legacy: 'reject' }` para rechazar aperturas de la era 2025. La
opción se declara como `legacy?: 'serve' | 'reject'` en
`packages/server/src/server/serveStdio.ts` L98, y `serveStdio` está en L375.

```typescript
// Before: v1 stdio entry point
import { McpServer } from '@modelcontextprotocol/sdk/server/mcp.js';
import { StdioServerTransport } from '@modelcontextprotocol/sdk/server/stdio.js';
await server.connect(new StdioServerTransport());

// After: one factory, both eras (or legacy: 'reject' for 2026-07-28 only)
import { McpServer } from '@modelcontextprotocol/server';
import { serveStdio } from '@modelcontextprotocol/server/stdio';
await serveStdio(() => buildServer());
```

**HTTP.** Usa `createMcpHandler(factory)` de `@modelcontextprotocol/server`
(L138-155; `createMcpHandler.ts` L682). De forma predeterminada, `legacy: 'stateless'`
atiende solicitudes de la era 2025 sin sesiones, y `'reject'` las rechaza
(`createMcpHandler.ts` L168). En Node, envuélvelo una vez con `toNodeHandler(handler)`
de `@modelcontextprotocol/node` (L176; `packages/middleware/node/src/toNodeHandler.ts`
L129). Si tienes un servidor HTTP v1 con sesiones, dirige el tráfico 2025 a él usando
`isLegacyRequest(request)` delante de un controlador `{ legacy: 'reject' }` controlador
(L157-174).

El propio
[ejemplo de ambas eras](https://github.com/modelcontextprotocol/typescript-sdk/tree/v2.4.0/examples/dual-era)
del SDK `serveStdio(buildServer)` (`server.ts` L47) y
`createMcpHandler(buildServer)` (`server.ts` L50), con un cliente que se conecta
una vez con `mode: 'legacy'` y otra con `mode: 'auto'` (`client.ts` L24-43).

## Paso 5: Ejecuta la transcripción compartida

La [solución de TypeScript de la lección sobre el núcleo sin estado](../../17-stateless-core/solution/typescript/README.md)
ya usa `serveStdio(..., { legacy: 'reject' })` y
`createMcpHandler(..., { legacy: 'reject' })` con paquetes fijados en la versión 2.4.0
y el adaptador de Node en la versión 2.1.2. Usa Node.js 26.14.0 y Python 3.13.17. Desde
`03-GettingStarted\17-stateless-core\solution\typescript`:

```powershell
npm ci
npm run build
python -W error ..\..\test_transcript.py -- node build\server.js
```

Se espera que `Ran 1 test` y `OK`. `npm test` ejecuten esta transcripción después de la
propia `test_protocol.py`de la lección, y que las ejecuciones de CI de muestra `npm test`. La prueba
reproduce la
[transcripción del protocolo](../../../../../03-GettingStarted/17-stateless-core/wire-transcript.json), la misma que
reproduce cualquier otro lenguaje.

### Problema conocido: stdio de SDK 2.4.0 solo verifica la versión al abrir

La especificación dice que, si un servidor no implementa la versión solicitada,
**DEBE** responder con `UnsupportedProtocolVersionError`, y que «el servidor
acepta o rechaza cada solicitud de forma independiente»
([Negociación de la versión del protocolo](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning)).

En SDK 2.4.0, `serveStdio` solo clasifica los mensajes de apertura. Después de la
primera solicitud moderna que no es `server/discover`, la conexión queda fijada
y las solicitudes posteriores pasan directamente al servidor sin verificación de versión. La
transcripción de la `unsupported-version` captó este problema: después de `tools/list` en
`2026-07-28`, un `tools/list` que afirmaba `1900-01-01` devolvió un resultado en lugar
de `-32022`. El controlador HTTP no se ve afectado, porque verifica cada solicitud.

El servidor de la lección lo soluciona con un pequeño `VersionCheckedStdio`
transporte, pasado mediante `serveStdio`la opción de `transport` . El transporte
responde con `-32022` a cualquier solicitud que afirme una versión no admitida, y deja pasar los valores
`supported` y `requested` . Elimínalo
cuando una versión del SDK verifique todas las solicitudes de stdio. **SIN VERIFICAR:** si una versión posterior del SDK corrige esto. No se ha presentado ningún problema en el proyecto original desde este
curso.
curso.

## Paso 6: Ejecuta el ejercicio con el par antiguo

La [solución de TypeScript para el par antiguo](../solution/typescript/README.md) ejecuta
`@modelcontextprotocol/client` la versión 2.4.0 contra los mismos pares de Python congelados que
la solución de Python, y registra todos los mensajes del protocolo. Usa Node.js
26.14.0 y Python 3.10 o posterior. Desde
`03-GettingStarted\20-migrate-legacy-peer\solution\typescript`:

```powershell
npm ci
npm run build
npm test
```

Se espera que `tests 30` y `pass 30`. Las pruebas confirman la tabla de modos del paso 3:
`'auto'` se mantiene en modo moderno con un par 2026-07-28, vuelve a `initialize`
para cada respuesta de sondeo heredada, y `{ pin: '2026-07-28' }` rechaza con
`EraNegotiationFailed` antes de `initialize`. También se observaron estos detalles,
que no se explican en las viñetas del paso 3:

- **El sondeo del proceso hermano oculta la era en tu propio registro.** Con
  `StdioClientTransport`, el registro de la sesión no contiene `server/discover`, así que no puede demostrarlo
  tampoco. Una subclase vacía de `2026-07-28` sondea en el proceso propio de la sesión, donde puedes
  `StdioClientTransport` registrarlo.
  registrarlo.
- **Un 403 puede aparecer como `InsufficientScopeError`.** Un 403 sin más produce
  `SdkHttpError(ClientHttpForbidden)`, pero un 403 con
  `error="insufficient_scope"` y sin proveedor OAuth produce
  `InsufficientScopeError`, que no es un `SdkError`. Ninguno de los dos envía
  `initialize`.
- **En stdio, un error de permisos en la sonda sí determina una versión.** Si la
  sonda recibe `-32010`, `'auto'` lo trata como legado y envía `initialize`.
  Usa el modo pin o rechaza tú mismo la alternativa, como hace
  `refusePermissionFallback()` de la solución. Esa protección es una práctica de este laboratorio, no
  una regla de la especificación.
- **La validación de la salida necesita primero `listTools()`.** `callTool()` rechaza
  el contenido estructurado que infringe `outputSchema` de la herramienta, en ambas versiones, pero
  solo cuando un `listTools()` anterior almacenó en caché el esquema.

Vuelve al [resumen de la lección](../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Descargo de responsabilidad**:
Este documento ha sido traducido utilizando el servicio de traducción automática [Co-op Translator](https://github.com/Azure/co-op-translator). Aunque nos esforzamos por la precisión, tenga en cuenta que las traducciones automatizadas pueden contener errores o inexactitudes. El documento original en su idioma nativo debe considerarse la fuente autorizada. Para información crítica, se recomienda una traducción profesional humana. No somos responsables de cualquier malentendido o interpretación errónea que surja del uso de esta traducción.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->