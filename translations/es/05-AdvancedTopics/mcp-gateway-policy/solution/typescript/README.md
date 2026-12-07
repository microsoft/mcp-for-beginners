# Política de gateway en TypeScript

> Esta lección está dirigida a la [especificación MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Esta adaptación del [fixture de Python](../python/README.md) utiliza el SDK modular de
TypeScript 2.4.0 (`@modelcontextprotocol/client` y
`@modelcontextprotocol/server`). Solo contiene pruebas, sin ningún script de recorrido
guiado. Lee primero el [resumen de la lección](../../README.md).

## Requisitos previos y configuración

Usa Node.js 26.14.0. En este directorio:

```powershell
npm ci
```

`npm ci` instala las versiones exactas de `package-lock.json`. Los paquetes del SDK
están fijados a la versión 2.4.0. El laboratorio también usa `jose` para firmar y verificar los tokens del laboratorio
y `zod` para los esquemas de entrada de las herramientas.

## Verificación

```powershell
npm test
npm run build
```

Se esperan 27 pruebas aprobadas: el resumen muestra `tests 27`, `pass 27` y
`fail 0`. `npm run build`
comprueba los tipos del código fuente y las pruebas en modo estricto, y escribe `dist/`.

Las pruebas se ejecutan sin conexión. Solo el gateway escucha en un puerto de loopback, que el
sistema operativo selecciona. El gateway llama al servidor MCP y al stub del proveedor
en el mismo proceso, por lo que este puerto no tiene un servidor ni un listener de proveedor aparte.

| Grupo de pruebas | Criterio |
| --- | --- |
| "los encabezados de enrutamiento deben coincidir con el cuerpo" | `Mcp-Method`, `Mcp-Name` y la versión del protocolo coinciden con el cuerpo; `tools/list` sin `Mcp-Name` pasa. |
| "Mcp-Param-Region refleja el argumento de región anotado" | El cliente SDK refleja `Region`; se rechazan las anotaciones no válidas y las discrepancias entre encabezado y cuerpo. |
| "la autorización proviene del token, nunca de los encabezados" | Los errores de emisor, audiencia y expiración (401) se distinguen de los errores de alcance (403); la identidad proviene únicamente del token. |
| "autorización con elevación de privilegios" | Desafío, consentimiento, unión de alcances, un reintento, rechazo, reintentos limitados y `iss` de RFC 9207. |
| "el contexto de traza W3C atraviesa el salto MCP" | Mismo ID de traza, nuevos ID de span, `tracestate` conservado y baggage sensible descartado. |
| "se reintenta una respuesta descartada sin un segundo efecto secundario" | Un nuevo ID de solicitud con la misma clave de operación realiza una sola reserva. |

La tabla [Verificar el comportamiento](../../README.md#verify-the-behavior) de la lección
relaciona cada nombre de prueba con su criterio.

## Archivos

| Archivo | Contenido |
| --- | --- |
| `src/gateway.ts` | El gateway de políticas, `startStack()` y el fallo de respuesta descartada. |
| `src/mcpParams.ts` | Análisis de `x-mcp-header`, codificación de `Mcp-Param-*` y validación de encabezado/cuerpo. |
| `src/server.ts` | `McpServer` con `get_forecast` y `book_slot`, el `BookingStore` idempotente y `ProviderStub`. |
| `src/client.ts` | `HostClient`: reflejo de encabezados, elevación de privilegios limitada, contexto de traza y reintentos seguros. |
| `src/tokens.ts` | El emisor del laboratorio: tokens HS256, jerarquía de alcances, consentimiento e intercambio de código con `iss`. |
| `src/tracing.ts` | Análisis de `traceparent` de W3C, filtrado de baggage y un registro de spans en memoria. |
| `test/gateway.test.ts` | 27 pruebas de `node:test` ejecutadas mediante `tsx`. |

## Diferencias con el fixture de Python

- El SDK de TypeScript 2.4.0 registra una advertencia para una anotación `x-mcp-header`
  no válida y aun así registra la herramienta. Python genera `InvalidSignature`.
  Por eso, `src/mcpParams.ts` analiza las anotaciones por su cuenta, y el gateway utiliza ese
  análisis.
- El SDK mantiene internamente sus comprobaciones de encabezados de enrutamiento, así que `src/gateway.ts` comprueba
  `Mcp-Method`, `Mcp-Name` y la versión del protocolo por su cuenta.
- Solo las pruebas de Python cubren la comprobación de URI de `resources/read`, los rechazos de `Origin`
  y GET, y la demostración de doble reserva con una clave nueva. El
  gateway de TypeScript también rechaza encabezados `Origin` y solicitudes que no sean POST, pero
  ninguna prueba de TypeScript ejercita esas rutas.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Descargo de responsabilidad**:
Este documento ha sido traducido utilizando el servicio de traducción automática [Co-op Translator](https://github.com/Azure/co-op-translator). Aunque nos esforzamos por la precisión, tenga en cuenta que las traducciones automatizadas pueden contener errores o inexactitudes. El documento original en su idioma nativo debe considerarse la fuente autorizada. Para información crítica, se recomienda una traducción profesional humana. No somos responsables de cualquier malentendido o interpretación errónea que surja del uso de esta traducción.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->