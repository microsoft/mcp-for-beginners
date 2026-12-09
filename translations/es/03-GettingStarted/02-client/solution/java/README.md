# Cliente calculadora MCP para Java

Esta lección está dirigida a la [especificación MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Usa el SDK oficial de MCP para Java 2.2.0, gestionado mediante Spring AI 2.1.0,
en Spring Boot 4.1.2.

## Lo que aprenderás

- Descubrir un servidor y enumerar sus herramientas.
- Llamar a cada herramienta de calculadora con los constructores de solicitudes tipados del SDK.
- Enviar solicitudes HTTP independientes sin una sesión ni una negociación inicial.

## Requisitos previos

- Java 25 LTS, como Temurin 25.0.5.1+2.
- Maven 3.9.16 o el wrapper de Maven incluido.
- El [servidor de calculadora del capítulo 1](../../../01-first-server/solution/java/README.md)
  en ejecución en `http://127.0.0.1:8080/mcp` con `spring.ai.mcp.server.protocol=MODERN`.
- Repasa la [primera lección sobre clientes](../../README.md).

## Compilar y probar

Desde este directorio:

```powershell
.\mvnw.cmd clean verify
```

En macOS o Linux, usa `./mvnw clean verify`.

## Ejecutar

Mantén el servidor de calculadora en ejecución en otra terminal:

```powershell
java -jar target\calculator-client-0.0.1-SNAPSHOT.jar
```

El cliente muestra el descubrimiento, la lista de herramientas y los resultados de la suma,
la resta, la multiplicación, la división, la potencia, la raíz cuadrada, el módulo,
el valor absoluto y la ayuda. Por ejemplo, la suma devuelve `5.00 + 3.00 = 8.00`.
El separador decimal depende de tu configuración regional.

## Cómo funcionan las solicitudes

`SDKClient.java` usa los paquetes modernos del SDK oficial:

```java
var transport = HttpClientMcpTransport.builder("http://127.0.0.1:8080/mcp").build();
```

Crea un cliente síncrono y descubre el servidor:

```java
var client = McpClient.sync(this.transport).build();
System.out.println("Server = " + client.discover());
```

Llama a una herramienta:

```java
CallToolResult resultAdd = client.tool("add").arguments(Map.of("a", 5.0, "b", 3.0)).call();
```

El SDK proporciona metadatos de versión y capacidades por solicitud, además de los encabezados HTTP
`MCP-Protocol-Version`, `Mcp-Method` y `Mcp-Name`.
El servidor devuelve los resultados con `resultType: "complete"` y metadatos de caché
para el descubrimiento y las listas.

## Solución de problemas

Si se rechaza la conexión, inicia primero el servidor del capítulo 1. Si falla el descubrimiento,
comprueba que use Spring AI 2.1.0 y `MODERN`, no el transporte heredado basado en sesiones.
Este cliente no inicia un servidor integrado.

## Comprueba lo que has aprendido

¿Por qué iniciar el servidor de calculadora por separado? Este cliente se conecta a su
endpoint HTTP Streamable en lugar de iniciar un proceso de servidor.

## Resumen

El cliente descubre un servidor HTTP en ejecución y llama a sus herramientas de calculadora.

## Qué sigue

Continúa con la [lección sobre el cliente LLM](../../../03-llm-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Descargo de responsabilidad**:
Este documento ha sido traducido utilizando el servicio de traducción automática [Co-op Translator](https://github.com/Azure/co-op-translator). Aunque nos esforzamos por la precisión, tenga en cuenta que las traducciones automatizadas pueden contener errores o inexactitudes. El documento original en su idioma nativo debe considerarse la fuente autorizada. Para información crítica, se recomienda una traducción profesional humana. No somos responsables de cualquier malentendido o interpretación errónea que surja del uso de esta traducción.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->