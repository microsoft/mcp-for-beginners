# Ficha de migración de Java

> Esta lección tiene como objetivo [la especificación MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Usa esta ficha para migrar un par MCP de Java de la revisión 2025-11-25 a
la versión 2026-07-28. Solo cubre la paridad de las funciones principales y no incluye ejercicios sobre extensiones.

## Elegir la biblioteca

- **SDK oficial.** Usa MCP Java SDK 2.2.0 (`io.modelcontextprotocol.sdk:mcp`).
  La API 2026-07-28 está en `io.modelcontextprotocol.modern.server` (punto de entrada
  de entrada `McpServer`) y `io.modelcontextprotocol.modern.client` (punto de entrada
  `McpClient`). Los paquetes `io.modelcontextprotocol.server` y
  `io.modelcontextprotocol.client` no han cambiado y siguen hablando las
  revisiones anteriores. El protocolo se elige al elegir el paquete. Consulta las
  [notas de la versión 2.2.0](https://github.com/modelcontextprotocol/java-sdk/releases/tag/v2.2.0)
  y la
  [guía del servidor moderno](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/docs/server-modern.md).
- **Spring AI 2.1.0.** Selecciona explícitamente el protocolo moderno. Sin la
  configuración, el servidor o la conexión se mantienen en el protocolo heredado:
  - Servidor: `spring.ai.mcp.server.protocol=MODERN`. Consulta
    [MCP 2026-07-28 («Moderno») Servidores](https://github.com/spring-projects/spring-ai/blob/v2.1.0/spring-ai-docs/src/main/antora/modules/ROOT/pages/api/mcp/mcp-modern-server-boot-starter-docs.adoc).
  - Cliente: configura `protocol: MODERN` en cada
    `spring.ai.mcp.client.streamable-http.connections.<name>` punto de entrada. Consulta
    [MCP 2026-07-28 («Moderno») Conexiones](https://github.com/spring-projects/spring-ai/blob/v2.1.0/spring-ai-docs/src/main/antora/modules/ROOT/pages/api/mcp/mcp-client-boot-starter-docs.adoc).
- **LangChain4j** no es el SDK MCP oficial. La
  [lista de SDK](https://modelcontextprotocol.io/docs/sdk) menciona
  `modelcontextprotocol/java-sdk` para Java. Un ejemplo de LangChain4j no demuestra la conformidad con
  2026-07-28.

## El modo sin estado heredado no es el modo sin estado de julio

El servidor sin estado heredado del SDK (`McpStatelessSyncServer` con
`HttpServletStatelessServerTransport`) habla las revisiones 2025-11-25 y anteriores
. Ejecutarlo sin sesiones no lo convierte en un servidor 2026-07-28.
Las notas de la versión 2.2.0 indican que el nuevo protocolo está en su propio paquete «para
distinguir este protocolo “moderno y sin estado” de la implementación
“heredada y sin estado”».

## Qué cambia

- No hay `initialize` intercambio de mensajes inicial. El servidor moderno rechaza `initialize`
  con un error de versión no compatible. Los clientes llaman a `server/discover`, o envían una
  solicitud directamente.
- Cada solicitud lleva la versión del protocolo, las capacidades del cliente y la
  información del cliente en `_meta`. Si falta el sobre, se devuelve Invalid Params (`-32602`), y una versión
  no compatible devuelve `-32022`.
- No hay `Mcp-Session-Id` encabezado. El estado reside en identificadores emitidos por el servidor
  que están vinculados a quien realiza la llamada.
- Los clientes HTTP envían `Mcp-Method` y `Mcp-Name`, y el servidor los comprueba
  con respecto al cuerpo (`-32020` si no coinciden).
- Las solicitudes iniciadas por el servidor se sustituyen por solicitudes de varios intercambios: el
  servidor devuelve un resultado con `resultType: "input_required"`. Las raíces,
  el muestreo y el registro
  [están obsoletos](https://modelcontextprotocol.io/specification/2026-07-28/deprecated).
  Consulta el
  [registro de cambios](https://modelcontextprotocol.io/specification/2026-07-28/changelog).

## Nivel y extensiones

Java es de nivel 2 en la [lista de SDK](https://modelcontextprotocol.io/docs/sdk).
La [página de niveles de los SDK](https://modelcontextprotocol.io/community/sdk-tiers) indica que
los SDK de nivel 2 «se mantienen activamente y trabajan para ofrecer compatibilidad total con la especificación». Ningún nivel garantiza la compatibilidad con extensiones: la misma página indica que
las extensiones de protocolo, como Tasks, «no son obligatorias para ningún nivel». Java SDK
2.2.0 incluye Tasks en la sección «Aún no compatible» para el
servidor
[y enumera «Extensiones, incluidas Tasks» para el](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/docs/server-modern.md#not-yet-supported)
cliente
[. No afirmes que Java admite extensiones basándote en esta ficha.](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/docs/client-modern.md#not-yet-supported).
No afirmes que Java admite extensiones basándote en esta ficha.

## Ejecutar la comprobación de paridad

La adaptación a Java de la
[lección principal sobre modo sin estado](../../17-stateless-core/solution/java/README.md) ejecuta
las mismas pruebas independientes del lenguaje que las soluciones de Python, TypeScript y C# .
Usa Temurin JDK 25.0.5.1+2, Maven 3.9.x y Python 3.13.17. Desde
`03-GettingStarted\17-stateless-core\solution\java`:

```powershell
mvn -B -ntp clean verify
python -W error ..\..\test_protocol.py -- java -jar target\server.jar
python -W error ..\..\test_transcript.py -- java -jar target\server.jar
```

Se espera:

- **Maven:** `Tests run: 3, Failures: 0, Errors: 0, Skipped: 0`.
- **Prueba de protocolo:** `Ran 5 tests` y `OK`.
- **Prueba de transcripción:** `Ran 1 test` y `OK`. La prueba reproduce los nueve pasos
  de la transcripción compartida de intercambio de datos.

Estas comprobaciones cubren el descubrimiento, el sobre por solicitud y los errores de versión,
las indicaciones de caché con un orden fijo de herramientas y un identificador vinculado a quien realiza la llamada entre
dos réplicas. No cubren las solicitudes de varios intercambios,
`subscriptions/listen`, los recursos ni ninguna extensión.

## Ejecutar el ejercicio con el par antiguo

El [ejercicio de Java con el par antiguo](../solution/java/README.md) conecta los clientes modernos y heredados de SDK 2.2.0
a los mismos pares de Python congelados que usa la solución de Python y comprueba el intercambio de datos. Usa el mismo JDK y Maven, y Python 3.10 o
posterior como
versión de Python. Desde `python`Se espera
`03-GettingStarted\20-migrate-legacy-peer\solution\java`:

```powershell
mvn -B -ntp verify
```

. Las pruebas `Tests run: 19, Failures: 0, Errors: 0, Skipped: 0`observaron lo siguiente sobre SDK 2.2.0:
No hay una alternativa automática

- **El cliente moderno nunca envía.** , y el cliente heredado siempre lo hace. Elegir el paquete es
  `initialize`elegir la época, así que la solución solo recurre a una alternativa si se opta por ella.
  El cliente moderno no sondea por sí solo
- **Llama primero a.** . `discover()` Sin ello, una
  solicitud a un par 2025-11-25 se completa sin errores, `tools/call` porque el cliente considera que la ausencia de
  equivale a una operación completada. Solo una traza `resultType` permite detectarlo.
  El cliente moderno no valida
- **con respecto al `structuredContent`** . La solución valida con
  `outputSchema`el SDK
  `JsonSchemaValidator`. El cliente heredado valida solo cuando llamas a
  `enableCallToolSchemaCaching(true)`.
- **HTTP 401 y 403 se reciben como `McpHttpStatusException`** con el estado,
  los encabezados y el cuerpo, por lo que se conserva el `WWW-Authenticate` desafío. La
  solución nunca los envía `initialize` después.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Descargo de responsabilidad**:
Este documento ha sido traducido utilizando el servicio de traducción automática [Co-op Translator](https://github.com/Azure/co-op-translator). Aunque nos esforzamos por la precisión, tenga en cuenta que las traducciones automatizadas pueden contener errores o inexactitudes. El documento original en su idioma nativo debe considerarse la fuente autorizada. Para información crítica, se recomienda una traducción profesional humana. No somos responsables de cualquier malentendido o interpretación errónea que surja del uso de esta traducción.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->