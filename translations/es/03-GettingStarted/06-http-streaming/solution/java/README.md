# Transmitir el progreso de los cálculos de MCP mediante HTTP

Esta lección se basa en la [especificación de MCP del 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Ejecuta un servidor y un cliente Java que transmiten el progreso de los cálculos mediante HTTP.

## Requisitos previos

Usa Java 25 LTS (Temurin 25.0.5.1+2), Maven 3.9.16, Spring Boot 4.1.2,
Spring AI 2.1.0 y MCP Java SDK 2.2.0.
Primero, revisa la [lección sobre Streamable HTTP](../../README.md).

## Qué aprenderás

- Exponer operaciones aritméticas como una herramienta MCP real mediante Streamable HTTP.
- Enviar notificaciones de progreso antes de que se complete un cálculo.
- Consumir el progreso transmitido y el resultado final con el SDK oficial.
- Devolver errores explícitos de herramienta para operaciones no válidas.

**Nota sobre el legado:** La demostración anterior, improvisada, de `GET /calculate` se ha
reemplazado por `POST /mcp`. SSE sigue enmarcando una respuesta POST en streaming; no es
un transporte heredado independiente ni una conexión GET reanudable.

## Configuración

En el directorio `calculator-server`:

```powershell
mvn clean verify
java -jar target\calculator-server-0.0.1-SNAPSHOT.jar
```

El servidor se vincula a `127.0.0.1:8080` y solo permite encabezados Host y Origin de loopback.
No requiere una sesión ni un intercambio de inicialización.
Este ejemplo local no tiene autenticación; no lo expongas públicamente.

En otra terminal, desde `calculator-client`:

```powershell
mvn clean verify
java -jar target\calculator-client-0.0.1-SNAPSHOT.jar
```

En macOS y Linux, usa `/` en las rutas del JAR.

## Cómo funciona el streaming

`CalculatorController.calculate` es un método `@McpTool`. Su
parámetro `McpSyncNotifier` le indica a Spring AI que transmita la respuesta.
`notifier.progress` emite notificaciones de progreso antes de que la herramienta devuelva un
resultado MCP final. El SDK gestiona el enmarcado HTTP y los metadatos de la solicitud.

El cliente detecta el servidor y llama a:

```java
static CallToolResult calculate(McpSyncClient client) {
    return client.tool("calculate")
        .arguments(Map.of("a", 7, "b", 5, "op", "mul"))
        .progress(progress -> System.out.println(progress.message()))
        .call();
}
```

Verás `Calculating: 7.0 mul 5.0`, `Calculation complete` y un resultado final de
herramienta que contiene `35.0`. Cada resultado incluye `resultType`.

## Operaciones y errores

La herramienta `calculate` requiere un `a` numérico, un `b` numérico y una cadena `op`:
`add`, `sub`, `mul` o `div`. La división por cero y las operaciones desconocidas generan
errores de herramienta en lugar de un `NaN` satisfactorio.

## Pruebas

`mvn clean verify` en el servidor inicia un puerto local aleatorio y ejecuta un cliente
del SDK oficial. Comprueba la detección, la lista de herramientas, las cuatro operaciones,
los eventos de progreso ordenados, los casos de error y las listas vacías de recursos y mensajes.
No se necesitan credenciales ni servicios externos.

Con el servidor en ejecución, inspecciona la herramienta desde la línea de comandos:

```powershell
npx @modelcontextprotocol/inspector@2.17.0 `
  --cli http://127.0.0.1:8080/mcp --transport http --protocol-era modern `
  --connect-timeout 15000 --method tools/call --tool-name calculate `
  --tool-arg a=7 b=5 op=mul
```

La era de protocolo explícito evita el valor predeterminado anterior de Inspector para
destinos improvisados. El contenido final de la herramienta es `35.0`.

El cliente usa `127.0.0.1:8080` como punto de conexión fijo. Si el puerto 8080 está
ocupado, detén el otro servicio si es tuyo y luego inicia el servidor. Detén
las aplicaciones con Ctrl+C en las terminales donde se ejecutan.

## Solución de problemas

Si el cliente no puede conectarse, comprueba que el servidor esté en ejecución en
`127.0.0.1:8080`. Si no se encuentran los comandos de Maven, instala Maven 3.9.16 y
comprueba que esté en tu ruta.

## Comprueba lo que has aprendido

¿Cuándo recibe el cliente las notificaciones de progreso? Durante la solicitud,
antes del resultado final de la herramienta.

## Resumen

El servidor transmite notificaciones de progreso antes de devolver el resultado de una herramienta.

## Qué sigue

Continúa con [MCP Inspector](../../../13-mcp-inspector/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Descargo de responsabilidad**:
Este documento ha sido traducido utilizando el servicio de traducción automática [Co-op Translator](https://github.com/Azure/co-op-translator). Aunque nos esforzamos por la precisión, tenga en cuenta que las traducciones automatizadas pueden contener errores o inexactitudes. El documento original en su idioma nativo debe considerarse la fuente autorizada. Para información crítica, se recomienda una traducción profesional humana. No somos responsables de cualquier malentendido o interpretación errónea que surja del uso de esta traducción.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->