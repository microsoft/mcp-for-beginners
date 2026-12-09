# Núcleo sin estado con Java

> Esta lección está dirigida a la [especificación MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Aprende sobre descubrimiento, metadatos por solicitud, identificadores explícitos y
autorización entre réplicas con el SDK oficial de MCP para Java. Lee la
[lección y la advertencia sobre identidad solo local](../../README.md) antes de ejecutar el modo HTTP.


Este port usa solo la API moderna del SDK, `io.modelcontextprotocol.modern`. No
usa los paquetes heredados `io.modelcontextprotocol.server` y
`io.modelcontextprotocol.client` ni Spring. Se comporta como las soluciones de Python,
TypeScript y C#, y supera las mismas pruebas independientes del lenguaje.

## Requisitos previos y configuración

Usa Eclipse Temurin JDK 25.0.5.1+2, Apache Maven 3.9.x y Python 3.13.17 para
los ejecutores de pruebas de la biblioteca estándar. En este directorio:

```powershell
mvn -B -ntp clean verify
```

Esto compila con `--release 25`, ejecuta tres pruebas de JUnit y genera dos
archivos JAR ejecutables: `target\server.jar` y `target\client.jar`. La compilación trata
las advertencias como errores.

Las versiones fijadas son:

- `io.modelcontextprotocol.sdk:mcp` 2.2.0 (`mcp-core` más el mapeador JSON
  de Jackson 3).
- `tomcat-embed-core` 11.0.29, el contenedor de servlets que ejecuta el
  `HttpServletMcpTransport` del SDK.
- `slf4j-simple` 2.0.20, que registra los mensajes en stderr para mantener limpio STDIO.
- JUnit 6.1.3.

El SDK incluye `reactor-core` 3.9.0-RC1, que es la versión que
declara `mcp-core` 2.2.0. Este ejemplo no la reemplaza.

Los archivos de código fuente están en `src\main\java\com\microsoft\mcp\sample\stateless\`:

- `BasketTools.java` contiene las dos herramientas y el almacén compartido de cestas:
  identificadores emitidos por el servidor vinculados a quien llama, una caducidad de 300 segundos y un
  límite de 100 cestas.
- `StatelessServer.java` ejecuta un `McpServer` del SDK en STDIO, o con `--http`
  ejecuta dos réplicas de Tomcat detrás de una puerta de enlace.
- `LocalBoundary.java` es un filtro de servlets con comprobaciones de Origin, Host y
  un token didáctico. Pasa quien llama al SDK mediante el contexto de transporte.

- `Gateway.java` es una puerta de enlace HTTP round-robin que añade un encabezado `X-Replica`
  a cada respuesta.
- `StatelessClient.java` es el cliente del SDK: descubrimiento, una prueba de versión no compatible,
  sugerencias de caché y un identificador que continúa en otra réplica.

## Ejecutar

```powershell
java -jar target\client.jar
```

El cliente inicia `target\server.jar` mediante STDIO e imprime:

```text
Discovered 2026-07-28: complete
Unsupported version rejected: -32022
Cache hints: ttlMs=0, cacheScope=private
Created on stdio; continued on stdio
Documents: guide
```

El cliente fija la revisión y realiza un descubrimiento real, sin recurrir a
una alternativa heredada.

Para HTTP, deja este servidor en ejecución:

```powershell
java -jar target\server.jar --http
```

Imprime `{"url":"http://127.0.0.1:8017/mcp"}`. Usa `--port 0` para elegir un
puerto libre. En otra terminal:

```powershell
java -jar target\client.jar --url http://127.0.0.1:8017/mcp
```

Espera `Created on A; continued on B` (o `B` y luego `A`) y
`Documents: guide`. Detén el servidor con Ctrl+C.

## Verificar

```powershell
mvn -B -ntp clean verify
python -W error ..\..\test_protocol.py -- java -jar target\server.jar
python -W error ..\..\test_transcript.py -- java -jar target\server.jar
$inspector = "@modelcontextprotocol/inspector@2.17.0"
npx --yes $inspector --cli --protocol-era modern --transport stdio `
  --method tools/list java -jar target\server.jar
npx --yes $inspector --cli --protocol-era modern --transport stdio `
  --method tools/call --tool-name create_basket java -jar target\server.jar
```

Espera:

- **Maven:** `Tests run: 3, Failures: 0, Errors: 0, Skipped: 0`.
- **Prueba de protocolo:** cinco pruebas superadas.
- **Prueba de transcripción:** una prueba superada que reproduce los nueve pasos de la
  transcripción compartida del protocolo.
- **Inspector:** dos herramientas listadas, en este orden: `create_basket` y luego
  `add_document`.

Las pruebas inician y detienen sus propios servidores. La procedencia de la API y los límites
de las pruebas se encuentran en la [lección](../../README.md#inspector-and-source-provenance).

## Qué hace y qué no hace aquí el SDK de Java

El SDK gestiona el núcleo del protocolo. Este ejemplo depende de él para:

- `server/discover` y el sobre `_meta` por solicitud. Una solicitud sin
  `_meta` recibe Invalid Params (`-32602`). Una versión no compatible recibe
  `-32022`, con las versiones compatibles listadas en `data.supported`.
- Sugerencias de caché. `ToolsFeature.ofSync` establece por defecto `tools/list` en `ttlMs=0` y
  `cacheScope=private`. El repositorio devuelve las herramientas en un orden fijo.
- Comprobar que los encabezados `Mcp-Method` y `Mcp-Name` coincidan con el cuerpo, con
  `-32020` si no coinciden.
- Validar los argumentos de las herramientas y los resultados estructurados según los esquemas
  de entrada y salida de cada herramienta.
- Comprobaciones del encabezado Host mediante `DefaultServerTransportSecurityValidator`.
- Por HTTP, no hay encabezado de sesión. Cada solicitud se gestiona por separado, así que la
  puerta de enlace puede enviarla a cualquiera de las dos réplicas.

El ejemplo añade algunas cosas por su cuenta, y otras partes no están implementadas:

- **Validación de Origin.** La lección acepta solo Origins `http` para
  `localhost` o `127.0.0.1`; los orígenes vacíos y los que no son de loopback reciben 403.
- **Identidad de quien llama.** La correspondencia entre el token bearer y quien llama es código de ejemplo y
  solo acepta los dos tokens didácticos locales documentados. El SDK proporciona el
  hook `contextExtractor` que pasa quien llama a las herramientas. Por STDIO no hay
  encabezados, así que quien llama es `local-process`.
- **Prueba de versión no compatible.** El cliente del SDK siempre envía su propia versión del
  protocolo. El cliente construye a mano el sobre de solicitud `1900-01-01` y
  lo envía mediante el método `exchange` del transporte del SDK.
- **Réplicas y puerta de enlace.** Ambas réplicas se ejecutan en una JVM y comparten el almacén de cestas
  y la clave que sella el estado de las solicitudes de varios intercambios. Una flota de
  procesos independientes necesitaría una base de datos y una clave compartida configurada. La
  puerta de enlace es código de ejemplo, no forma parte del SDK.
- **No ejercitado.** Las solicitudes de varios intercambios (`input_required`),
  `subscriptions/listen` y los recursos son compatibles con el SDK, pero no se usan
  en esta lección, por lo que las pruebas no los comprueban.
- **No compatible.** La extensión Tasks no es compatible con el SDK de Java 2.2.0
  ([servidor](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/docs/server-modern.md#not-yet-supported),
  [cliente](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/docs/client-modern.md#not-yet-supported)).
  Este ejemplo no afirma que sea compatible con la extensión.
- **Estabilidad de la API.** La API moderna puede cambiar en versiones menores hasta la 3.0.
- **Directorios temporales.** Tomcat crea directorios temporales vacíos en
  `%TEMP%\mcp-for-beginners-17-java`. Puedes eliminarlos después de una ejecución.

## Diferencias de la migración

Estos son los cambios respecto a un servidor Java escrito para la revisión 2025-11-25.
Fuentes: las
[notas de la versión 2.2.0 del SDK de Java](https://github.com/modelcontextprotocol/java-sdk/releases/tag/v2.2.0),
[CHANGELOG](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/CHANGELOG.md),
[servidor MCP (2026-07-28)](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/docs/server-modern.md),
[cliente MCP (2026-07-28)](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/docs/client-modern.md),
y el [registro de cambios de la especificación](https://modelcontextprotocol.io/specification/2026-07-28/changelog).
Para ver los cambios de API dentro de la línea 2.x, consulta
[MIGRATION-2.0.md](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/MIGRATION-2.0.md).

- **Elección de la API.** Un servidor de la época de 2025-11-25 usa la API heredada
  `io.modelcontextprotocol.server.McpServer`. Este servidor usa
  `io.modelcontextprotocol.modern.server.McpServer`. El protocolo se elige
  al elegir el paquete; nada cambia automáticamente.
- **Negociación inicial.** El intercambio `initialize` y `notifications/initialized` ha
  desaparecido. El servidor moderno rechaza `initialize` con un error de versión
  no compatible. Los clientes llaman a `server/discover` o envían una solicitud directamente.
- **Capacidades y versión.** Se negociaban una vez por conexión. Ahora
  cada solicitud las incluye en `_meta`
  (`io.modelcontextprotocol/protocolVersion`, `clientCapabilities` y
  `clientInfo`).
- **Sesiones.** No hay encabezado `Mcp-Session-Id` ni estado por sesión.
  El servidor no envía encabezados de sesión. El estado reside en identificadores emitidos por el servidor
  y vinculados a quien llama.
- **Encabezados HTTP.** Los clientes envían `Mcp-Method` y `Mcp-Name`, y el servidor
  los compara con el cuerpo.
- **Catálogos.** Los registros de especificaciones en el servidor se reemplazan por
  repositorios que implementas, como `McpSyncToolRepository`, con sugerencias
  de caché.
- **Solicitudes del servidor al cliente.** Sampling, elicitation, roots y ping se
  reemplazan por resultados `input_required`. Roots, sampling y logging están
  obsoletos.

La opción heredada sin estado (`McpStatelessSyncServer` con
`HttpServletStatelessServerTransport`) no es el protocolo 2026-07-28. Sigue
usando 2025-11-25 y revisiones anteriores. Las notas de la versión 2.2.0 dicen que el paquete moderno
existe «para diferenciar este protocolo "moderno, sin estado" de la
implementación "heredada, sin estado"». Si usas Spring AI 2.1.0, selecciona explícitamente el modo
`MODERN`; un valor heredado predeterminado no hace que un servidor cumpla con
2026-07-28.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Descargo de responsabilidad**:
Este documento ha sido traducido utilizando el servicio de traducción automática [Co-op Translator](https://github.com/Azure/co-op-translator). Aunque nos esforzamos por la precisión, tenga en cuenta que las traducciones automatizadas pueden contener errores o inexactitudes. El documento original en su idioma nativo debe considerarse la fuente autorizada. Para información crítica, se recomienda una traducción profesional humana. No somos responsables de cualquier malentendido o interpretación errónea que surja del uso de esta traducción.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->