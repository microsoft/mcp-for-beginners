# Ficha de migración de Java

> Esta lección se centra en [la especificación MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Use esta ficha para migrar un par MCP de Java de la revisión 2025-11-25 a
2026-07-28. Solo cubre la paridad de las funciones principales y no incluye ejercicios de extensiones.

## Elija la biblioteca

- **SDK oficial.** Use MCP Java SDK 2.2.0 (`io.modelcontextprotocol.sdk:mcp`).
  La API 2026-07-28 está en `io.modelcontextprotocol.modern.server` (punto
  de entrada `McpServer`) y `io.modelcontextprotocol.modern.client` (punto de entrada
  `McpClient`). Los paquetes heredados `io.modelcontextprotocol.server` y
  `io.modelcontextprotocol.client` no han cambiado y siguen usando las
  revisiones anteriores. El protocolo se elige al elegir el paquete. Consulte las
  [notas de la versión 2.2.0](https://github.com/modelcontextprotocol/java-sdk/releases/tag/v2.2.0)
  y la
  [guía del servidor moderno](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/docs/server-modern.md).
- **Spring AI 2.1.0.** Seleccione explícitamente el protocolo moderno. Sin esta
  configuración, el servidor o la conexión permanece en el protocolo heredado:
  - Servidor: `spring.ai.mcp.server.protocol=MODERN`. Consulte
    [Servidores MCP 2026-07-28 ("Modernos") modernos](https://github.com/spring-projects/spring-ai/blob/v2.1.0/spring-ai-docs/src/main/antora/modules/ROOT/pages/api/mcp/mcp-modern-server-boot-starter-docs.adoc).
  - Cliente: establezca `protocol: MODERN` en cada entrada
    `spring.ai.mcp.client.streamable-http.connections.<name>` . Consulte
    [Conexiones MCP 2026-07-28 ("Modernas") modernas](https://github.com/spring-projects/spring-ai/blob/v2.1.0/spring-ai-docs/src/main/antora/modules/ROOT/pages/api/mcp/mcp-client-boot-starter-docs.adoc).
- **LangChain4j** no es el SDK oficial de MCP. La
  [lista de SDK](https://modelcontextprotocol.io/docs/sdk) menciona
  `modelcontextprotocol/java-sdk` para Java. Un ejemplo de LangChain4j no demuestra
  conformidad con 2026-07-28.

## El modo sin estado heredado no es el de julio

El servidor sin estado heredado del SDK (`McpStatelessSyncServer` con
`HttpServletStatelessServerTransport`) usa la revisión 2025-11-25 y las
anteriores. Ejecutarlo sin sesiones no lo convierte en un servidor 2026-07-28.
Las notas de la versión 2.2.0 sitúan el nuevo protocolo en su propio paquete «para
diferenciar este protocolo “moderno y sin estado” de la implementación
“heredada y sin estado”».

## Qué cambia

- No hay negociación `initialize` . El servidor moderno rechaza `initialize`
  con un error de versión no compatible. Los clientes llaman a `server/discover`, o envían una
  solicitud directamente.
- Cada solicitud lleva la versión del protocolo, las capacidades del cliente y la
  información del cliente en `_meta`. Si falta la envoltura, se devuelve Invalid Params (`-32602`), y si la
  versión no es compatible, se devuelve `-32022`.
- No hay cabecera `Mcp-Session-Id` . El estado reside en identificadores emitidos por el servidor
  que están vinculados a quien realiza la llamada.
- Los clientes HTTP envían `Mcp-Method` y `Mcp-Name`, y el servidor los comprueba
  frente al cuerpo (`-32020` si no coinciden).
- Las solicitudes iniciadas por el servidor se sustituyen por solicitudes de varios intercambios: el
  servidor devuelve un resultado con `resultType: "input_required"`. Roots,
  sampling y logging están
  [obsoletos](https://modelcontextprotocol.io/specification/2026-07-28/deprecated).
  Consulte el
  [registro de cambios](https://modelcontextprotocol.io/specification/2026-07-28/changelog).

## Nivel y extensiones

Java está en el nivel 2 de la [lista de SDK](https://modelcontextprotocol.io/docs/sdk).
La [página de niveles de SDK](https://modelcontextprotocol.io/community/sdk-tiers) indica que
los SDK de nivel 2 «se mantienen activamente y avanzan hacia la compatibilidad
completa con la especificación». Ningún nivel garantiza la compatibilidad con extensiones: la misma página indica que
las extensiones de protocolo como Tasks «no son obligatorias para ningún nivel». Java SDK
2.2.0 incluye Tasks en «Aún no compatible» para el
[servidor](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/docs/server-modern.md#not-yet-supported)
y menciona «Extensiones, incluidas Tasks» para el
[cliente](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/docs/client-modern.md#not-yet-supported).
No afirme que Java admite extensiones basándose en esta ficha.

## Ejecute la comprobación de paridad

La adaptación a Java de la
[lección principal sin estado](../../17-stateless-core/solution/java/README.md) ejecuta
las mismas pruebas independientes del lenguaje que las soluciones de Python, TypeScript y C# .
Use Temurin JDK 25.0.5.1+2, Maven 3.9.x y Python 3.13.17. Desde
`03-GettingStarted\17-stateless-core\solution\java`:

```powershell
mvn -B -ntp clean verify
python -W error ..\..\test_protocol.py -- java -jar target\server.jar
python -W error ..\..\test_transcript.py -- java -jar target\server.jar
```

Resultado esperado:

- **Maven:** `Tests run: 3, Failures: 0, Errors: 0, Skipped: 0`.
- **Prueba de protocolo:** `Ran 5 tests` y `OK`.
- **Prueba de transcripción:** `Ran 1 test` y `OK`. La prueba reproduce los nueve pasos
  de la transcripción compartida de las comunicaciones.

Estas comprobaciones cubren el descubrimiento, la envoltura por solicitud y los errores de versión,
las indicaciones de caché con un orden fijo de herramientas y un identificador vinculado a quien realiza la llamada en
dos réplicas. No cubren las solicitudes de varios intercambios,
`subscriptions/listen`, los recursos ni ninguna extensión.

## Ejecute el ejercicio con pares antiguos

El [ejercicio con pares antiguos en Java](../solution/java/README.md) conecta los clientes
moderno y heredado del SDK 2.2.0 a los mismos pares de Python con versiones fijadas que usa la solución de Python
y comprueba las comunicaciones. Use el mismo JDK y Maven, y Python 3.10 o
posterior como `python`. Desde
`03-GettingStarted\20-migrate-legacy-peer\solution\java`:

```powershell
mvn -B -ntp verify
```

Resultado esperado: `Tests run: 19, Failures: 0, Errors: 0, Skipped: 0`. Las pruebas
observaron lo siguiente sobre el SDK 2.2.0:

- **No hay reversión automática.** El cliente moderno nunca envía
  `initialize`, y el cliente heredado siempre lo hace. Elegir el paquete es
  elegir la época, por lo que la solución solo recurre al protocolo anterior si usted lo habilita.
- **El cliente moderno no sondea por sí solo.** Llame primero a `discover()` .
  Sin esa llamada, un `tools/call` a un par 2025-11-25 se completa sin errores,
  porque el cliente considera que la ausencia de `resultType` significa que está completo. Solo una comprobación de la traza
  detecta esto.
- **El cliente moderno no valida `structuredContent`** frente al
  `outputSchema`. La solución valida con el
  `JsonSchemaValidator`del SDK. El cliente heredado solo valida cuando se llama a
  `enableCallToolSchemaCaching(true)`.
- **Los códigos HTTP 401 y 403 llegan como `McpHttpStatusException`** con el estado,
  las cabeceras y el cuerpo, por lo que el desafío `WWW-Authenticate` se conserva. La
  solución nunca envía `initialize` después de ellos.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Descargo de responsabilidad**:
Este documento ha sido traducido utilizando el servicio de traducción automática [Co-op Translator](https://github.com/Azure/co-op-translator). Aunque nos esforzamos por la precisión, tenga en cuenta que las traducciones automatizadas pueden contener errores o inexactitudes. El documento original en su idioma nativo debe considerarse la fuente autorizada. Para información crítica, se recomienda una traducción profesional humana. No somos responsables de cualquier malentendido o interpretación errónea que surja del uso de esta traducción.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->