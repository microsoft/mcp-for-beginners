# Solicitudes sin estado y manejadores explícitos

Esta lección está dirigida a la [especificación MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Crea una cesta en el servidor A y luego añade un documento en el servidor B. Una
puerta de enlace simple de round-robin alterna las solicitudes sin enrutamiento persistente. La cesta son
datos de la aplicación, no una sesión del protocolo.

## Objetivos de aprendizaje

- Descubrir un servidor mediante STDIO y seleccionar una revisión del protocolo compatible.
- Enviar metadatos de solicitud independientes y los encabezados de enrutamiento HTTP correspondientes.
- Pasar entre llamadas un manejador emitido por el servidor y autorizar cada uso.
- Sustituir Roots por un argumento de documento incluido en una lista de permitidos.
- Observar `resultType`, las indicaciones de caché privadas y los errores de versión en el cable.

## Requisitos previos

Completa [tu primer servidor](../01-first-server/README.md) y
[tu primer cliente](../02-client/README.md). Elige una implementación local:

| Lenguaje | Entorno de ejecución | SDK fijado | Instrucciones |
| --- | --- | --- | --- |
| Python | Python 3.13.17 | `mcp==2.3.0` | [Solución de Python](solution/python/README.md) |
| TypeScript | Node.js 26.14.0 | Paquetes modulares 2.4.0; adaptador de Node 2.1.2 | [Solución de TypeScript](solution/typescript/README.md) |
| C# | .NET SDK 10.0.404, `net10.0` | `ModelContextProtocol` e integración de ASP.NET Core 2.4.1 | [Solución de C#](solution/dotnet/README.md) |
| Java | Temurin JDK 25.0.5.1+2, Maven 3.9.x | `io.modelcontextprotocol.sdk:mcp` 2.2.0 (API moderna) | [Solución de Java](solution/java/README.md) |
| Rust | Rust 1.100.1, edición 2024 | `rmcp` 3.12.1 | [Solución de Rust](solution/rust/README.md) |

No se requieren recursos en la nube, API de modelos ni credenciales privadas. Las primeras
versiones estables de SDK compatibles se documentan en la
[tabla de versiones mínimas compatibles](../../working/mcp-2026-07-28-migration.md#sdk-support).
Estos ejemplos fijan las versiones de destino más recientes del repositorio en lugar de rebajarlas a esos
mínimos. Los cinco servidores superan las mismas comprobaciones de conexión por cable de `test_protocol.py` y
`test_transcript.py`. Las implementaciones en Java y Rust cubren únicamente el intercambio principal:
descubrimiento, `_meta` por solicitud, `-32022`, `tools/list` ordenados
y el manejador de cesta. Sus archivos README indican lo que no cubren.

## Ejecutar el ejercicio

En la carpeta de la solución elegida, sigue sus instrucciones de configuración. Ejecuta primero el cliente:
inicia un servidor STDIO real y sondea el descubrimiento, en lugar de asumir que
fijar una versión del paquete demuestra la compatibilidad. En modo HTTP, inicia el servidor en una terminal
y ejecuta el cliente con `--url http://127.0.0.1:8017/mcp` en otra.

El programa HTTP inicia dos escuchas MCP independientes y una puerta de enlace en un mismo
proceso. Ambas escuchas comparten un almacén de aplicaciones acotado. Imprime:

```json
{"url":"http://127.0.0.1:8017/mcp"}
```

El cliente crea una cesta y pasa su `basket_id` impredecible a
`add_document` con `document: "guide"`. La salida incluye `guide`; Python también
imprime `Created on A; continued on B` (el orden puede invertirse).
Las pruebas del protocolo verifican que la creación y la continuación llegan a réplicas diferentes
en todos los lenguajes.

Cada solicitud HTTP lleva `Mcp-Method`, `MCP-Protocol-Version` y, para
`tools/call`, `Mcp-Name`. La puerta de enlace conserva estos encabezados; el SDK los comprueba
con respecto al sobre JSON-RPC. Los metadatos incluyen la versión del protocolo, las capacidades del cliente
y la información del cliente en **cada** llamada.

## Límites importantes

> [!WARNING]
> Las cadenas públicas `Bearer local-alice` y `Bearer local-bob` son identidades didácticas,
> no autenticación para producción. Cualquier usuario local que las conozca puede
> suplantar cualquiera de las dos identidades. Todas las escuchas se enlazan a loopback, restringen Host
> y solo aceptan encabezados Origin de `http` para `localhost` o `127.0.0.1`.
> Se rechazan los valores Origin vacíos, malformados y otros. No expongas ni tunelices
> estos puntos de conexión.

El límite del proceso STDIO proporciona la identidad fija `local-process`.
Ni `clientInfo` ni un argumento de herramienta establecen la identidad. Una credencial didáctica HTTP
desconocida se rechaza antes del controlador del SDK.

Una cesta pertenece a quien la creó, caduca después de cinco minutos y solo contiene
claves de documento incluidas en una lista de permitidos. Otra identidad no puede usarla. Piensa en
`basket_id` como un comprobante de reclamo, no como una llave para la cesta de otra persona: indica
al servidor a qué cesta te refieres, pero no demuestra que tengas permiso para usarla. El
servidor comprueba la identidad de quien llama frente a la propietaria de la cesta en cada llamada.
`../private.txt`
no es una ruta que se pueda abrir: es una clave desconocida. Repetir una adición no crea
duplicados. El almacén contiene como máximo 100 cestas activas y desaparece al reiniciar.

Esto **no** es un ejemplo de persistencia distribuida: los procesos separados necesitarían
una base de datos compartida con autorización y actualizaciones atómicas. La creación del manejador
no es idempotente; no la reintentes a ciegas después de una respuesta incierta.

## Observar compatibilidad, almacenamiento en caché y errores

Los resultados normales llevan `resultType: "complete"`. Los resultados de descubrimiento/listado exponen
las indicaciones de caché del SDK; este ejercicio mantiene las listas de herramientas en `ttlMs: 0`,
`cacheScope: "private"`. No implementa una caché ni afirma que haya aislamiento
de aciertos de caché. Nunca compartas datos almacenados en caché específicos de un usuario solo porque coincida el nombre
del método.

Las pruebas envían una revisión no compatible en un proceso STDIO nuevo y esperan
`-32022`; luego muestran una solicitud HTTP válida después del rechazo de una versión.
El cliente Python también demuestra directamente esta recuperación de solo lectura.
La negociación automática de TypeScript solo permite `2026-07-28`; C# fija esa revisión.
Ninguno recurre silenciosamente a un protocolo de enlace heredado.

Las mismas pruebas comprueban el orden estable de las herramientas, los metadatos ausentes (`-32602`),
los encabezados con nombre que no coinciden (`-32020`), la propiedad privada, las claves de documento no permitidas,
las adiciones repetidas y los metadatos HTTP de los clientes SDK reales. Un
registrador de pruebas transparente reenvía las solicitudes a los servidores SDK reales; no
los sustituye por un servidor MCP simulado. Las solicitudes segmentadas independientes pasan directamente
por la puerta de enlace sin el registrador. Al almacenar una solicitud en un búfer, la puerta de enlace de TypeScript
elimina sus encabezados de encuadre entrantes para que `fetch` encuadre el siguiente salto.

## Inspector y procedencia del código fuente

Usa los comandos de Inspector 2.18.0 del README del lenguaje. Selecciona el modo moderno
explícitamente: el modo predeterminado de Inspector es el heredado. `tools/list` debería mostrar
`create_basket` y `add_document`; `tools/call create_basket` devuelve un handle.
Un comando de Inspector inicia un nuevo proceso STDIO, por lo que un handle no perdura
entre invocaciones independientes de la CLI. Usa el cliente del SDK o las pruebas para ese flujo.

Fuentes de las API:

- `modelcontextprotocol/python-sdk@v2.3.0:src/mcp/client/session.py` y
  `src/mcp/server/mcpserver/server.py`
  ([versión](https://github.com/modelcontextprotocol/python-sdk/releases/tag/v2.3.0)).
- `modelcontextprotocol/typescript-sdk@v2.4.0:docs/migration/support-2026-07-28.md`
  ([código fuente](https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/docs/migration/support-2026-07-28.md)).
- `modelcontextprotocol/csharp-sdk@v2.4.1:docs/concepts/stateless/stateless.md`
  ([código fuente](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/docs/concepts/stateless/stateless.md)).

Consulta las [reglas de versionado](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning)
y el [registro de funciones obsoletas](https://modelcontextprotocol.io/specification/2026-07-28/deprecated).
Las ejecuciones registradas y las limitaciones se encuentran en el [informe de migración](../../working/mcp-2026-07-28-migration.md).

## Próximos pasos

Continúa con [entrada del usuario en varios viajes de ida y vuelta](../18-multi-round-trip/README.md),
vuelve a la [ruta de aprendizaje del módulo](../README.md#your-learning-path) o estudia
los [clientes de proveedores directos](../03-llm-client/README.md) para la integración de modelos.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Descargo de responsabilidad**:
Este documento ha sido traducido utilizando el servicio de traducción automática [Co-op Translator](https://github.com/Azure/co-op-translator). Aunque nos esforzamos por la precisión, tenga en cuenta que las traducciones automatizadas pueden contener errores o inexactitudes. El documento original en su idioma nativo debe considerarse la fuente autorizada. Para información crítica, se recomienda una traducción profesional humana. No somos responsables de cualquier malentendido o interpretación errónea que surja del uso de esta traducción.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->