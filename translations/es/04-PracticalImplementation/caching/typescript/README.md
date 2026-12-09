# Almacenar en caché un catálogo en TypeScript

> Esta lección está dirigida a la [especificación MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Esta adaptación de la [lección sobre almacenamiento en caché](../README.md) sirve el mismo catálogo con
el SDK de TypeScript. Sus pruebas cuentan las solicitudes que llegan al servidor en cada
escenario de la
[tabla de recuento de solicitudes](../README.md#count-the-requests-that-reach-the-server),
así que termina primero la lección de Python.

## Requisitos previos y configuración

Usa Node.js 26.14.0. En este directorio:

```powershell
npm ci
npm run build
```

Los paquetes modulares de cliente, servidor y núcleo están fijados a la versión 2.4.0; Zod, a
la 4.6.7; `@types/node`, a la 26.0.0; y TypeScript, a la 6.0.3.

La anulación `cross-spawn` fija el commit de la versión 7.1.1 de upstream
`f408280b07671b1c24d22c7282259016da80403a`, siguiendo la convención del repositorio
para la dependencia parcheada que inicia procesos en Windows. npm verifica la
integridad del archivo del lockfile; no hace falta omitir la verificación de TLS.

## Ejecutar

```powershell
npm run client
```

El cliente inicia el servidor mediante stdio e imprime lo que devolvió cada lectura.
Al igual que en la lección de Python, si se repite el número de respuesta, significa que el cliente atendió
esa lectura desde la caché:

```json
{
  "protocol_version": "2026-07-28",
  "catalog": { "ttl_ms": 60000, "cache_scope": "public", "resources": 6 },
  "item_reads": ["Item 001 (response 1)", "Item 001 (response 1)"],
  "live_reads": ["Live status (response 2)", "Live status (response 3)"],
  "profile_reads": [
    "Profile for the signed-in user (response 4)",
    "Profile for the signed-in user (response 4)",
    "Profile for the signed-in user (response 5)",
    "Profile for the signed-in user (response 5)"
  ],
  "report_reads": [
    "Report for the signed-in user as csv (response 7)",
    "Report for the signed-in user as json (response 9)"
  ]
}
```

La salida real se distribuye en más líneas con sangría. Cada lectura del informe requiere dos
solicitudes: una ronda `input_required` y luego un reintento que lleva la respuesta.
Ninguna se almacena en caché, así que los números saltan.

`npm start` sirve el mismo catálogo mediante stdio para cualquier cliente MCP.

## Entender los archivos

| Archivo | Qué hace |
| --- | --- |
| [src/catalog.ts](../../../../../04-PracticalImplementation/caching/typescript/src/catalog.ts) | El servidor del catálogo, un `RequestLog` de cada solicitud que recibe y un endpoint HTTP Streamable en proceso detrás de tokens de portador de prueba. |
| [src/cache-client.ts](../../../../../04-PracticalImplementation/caching/typescript/src/cache-client.ts) | `cachePartition()` para un contexto de autorización, `createCatalogClient()` y `readWithInput()` para rondas MRTR. |
| [src/client.ts](../../../../../04-PracticalImplementation/caching/typescript/src/client.ts) y [src/server.ts](../../../../../04-PracticalImplementation/caching/typescript/src/server.ts) | La demostración mediante stdio anterior. |
| [test/cache.test.ts](../../../../../04-PracticalImplementation/caching/typescript/test/cache.test.ts) | Una prueba por cada escenario de recuento de solicitudes. |

El servidor usa el `Server` de bajo nivel porque el catálogo controla sus propias
páginas. Establece la indicación de listado para todo el servidor con `cacheHints` y devuelve
`ttlMs` y `cacheScope` en cada lectura, al igual que el servidor de Python.

`createCatalogClient()` fija `2026-07-28`, pasa `cachePartition` y un
`responseCacheStore` compartido opcional, y desactiva el cumplimiento automático de MRTR.
La siguiente sección explica por qué.

## Cómo almacena en caché el cliente de TypeScript

El cliente de TypeScript almacena en caché de forma predeterminada, con un almacén privado en memoria por
cliente. Se diferencia del cliente de Python de maneras que las pruebas ponen de manifiesto:

| Comportamiento | Python `mcp` 2.3.0 | Cliente de TypeScript 2.4.0 |
| --- | --- | --- |
| Listado sin cursor | Almacena en caché solo la primera página. | Recorre todas las páginas y almacena un agregado bajo las indicaciones de la primera página. Un listado en frío envía dos solicitudes aquí. |
| Listado con cursor, incluido `""` | Siempre llega al servidor. Un error `-32602` elimina de la caché la primera página. | Siempre llega al servidor. Un error `-32602` no elimina nada, así que el laboratorio pasa `cacheMode: 'refresh'` para volver a empezar. |
| Partición privada | `CacheConfig(partition=...)` | La opción `cachePartition`. |
| Reloj | `CacheConfig(clock=...)` | `Date.now`, leído al crear el cliente. Las pruebas primero simulan `Date`. |
| Cambio en el listado o actualización de un recurso en un flujo `subscriptions/listen` | El SDK elimina la entrada automáticamente. | El SDK elimina la entrada automáticamente. |
| Un resultado obtenido mediante `input_required` o un reintento con semilla | Nunca se almacena en caché. | `readResource()` almacena en caché el resultado final de un intercambio completado automáticamente, con la URI como única clave, y sirve esa entrada a un reintento con semilla posterior. |

La especificación indica que los resultados de un reintento que lleva `inputResponses` o
`requestState` **NO DEBEN** almacenarse en caché. También indica que los clientes **NO DEBEN** servir
una respuesta almacenada en caché para una solicitud cuyo método o parámetros difieran de los de la
solicitud que la produjo. La última fila infringe ambas reglas. La prueba canario
`canary: SDK 2.4.0 readResource() caches a result reached through
input_required` lo demuestra: un reintento `json` con semilla obtiene el informe `csv` almacenado en caché.

Por eso, el cliente del laboratorio establece `inputRequired: { autoFulfill: false }`. Entonces
`readResource()` rechaza un resultado `input_required` con
`UNSUPPORTED_RESULT_TYPE` y `readWithInput()` canaliza cada ronda a través de
`client.request()`, que nunca lee ni escribe en la caché de respuestas. Si la
prueba canario empieza a fallar tras una actualización del SDK, consulta las notas de la versión antes de
quitar esta protección.

La especificación describe cada página como una respuesta que se puede almacenar en caché de forma independiente.
El agregado es una decisión de diseño del SDK; aquí sigue siendo seguro porque el
servidor aplica un único `cacheScope` a todas las páginas, tal como exige
la especificación.

## Verificar

```powershell
npm test
```

Se esperan `pass 8` y `fail 0`. Las pruebas ejecutan el servidor en proceso mediante
HTTP Streamable con un `fetch` personalizado, así que no hay nada escuchando en un puerto. Los
tokens de prueba `Bearer local-alice` y `Bearer local-bob` representan
credenciales validadas; no son autenticación real.

Como ejercicio de práctica, haz que `cachePartition()` devuelva un valor constante y vuelve a ejecutar las
pruebas. La prueba de cambio de usuario falla porque a Bob se le sirve el perfil de Alice
almacenado en caché:

```text
+ 'Profile for alice (response 1)'
- 'Profile for bob (response 2)'
```

Restaura el hash antes de continuar.

## Procedencia del código fuente

- `@modelcontextprotocol/client@2.4.0`: `Client.listResources()`,
  `Client._readResource()`, `Client._onnotification()` y
  `ClientResponseCache` del paquete `dist` publicado.
- `@modelcontextprotocol/server@2.4.0`: `Server`, `createMcpHandler()`,
  `inputRequired()`, `inputResponse()` y `acceptedContent()`.
- [Especificación de almacenamiento en caché](https://modelcontextprotocol.io/specification/2026-07-28/server/utilities/caching)
  y [especificación de paginación](https://modelcontextprotocol.io/specification/2026-07-28/server/utilities/pagination).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Descargo de responsabilidad**:
Este documento ha sido traducido utilizando el servicio de traducción automática [Co-op Translator](https://github.com/Azure/co-op-translator). Aunque nos esforzamos por la precisión, tenga en cuenta que las traducciones automatizadas pueden contener errores o inexactitudes. El documento original en su idioma nativo debe considerarse la fuente autorizada. Para información crítica, se recomienda una traducción profesional humana. No somos responsables de cualquier malentendido o interpretación errónea que surja del uso de esta traducción.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->