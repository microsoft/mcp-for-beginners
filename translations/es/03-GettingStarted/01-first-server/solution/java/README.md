# Servicio MCP de calculadora básica

> [!NOTE]
> Esta lección está dirigida a la [especificación MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
> Utiliza Spring Boot 4.1.2, Spring AI 2.1.0, MCP Java SDK 2.2.0 y Java 25 LTS.
> El transporte `MODERN` sirve solicitudes POST independientes en `/mcp`.

Este servicio proporciona operaciones básicas de calculadora a través del Model Context Protocol (MCP), mediante Spring Boot con el transporte HTTP Streamable de WebFlux. Está diseñado como un ejemplo sencillo para principiantes que están aprendiendo sobre implementaciones de MCP.

## Lo que aprenderás

Crear un servidor HTTP local y descubrir o llamar a sus herramientas de calculadora.

Para obtener más información, consulta la documentación de referencia de [MCP Server Boot Starter](https://docs.spring.io/spring-ai/reference/api/mcp/mcp-server-boot-starter-docs.html).


## Usar el servicio

El servicio expone las siguientes herramientas a través del protocolo MCP:

- `add(a, b)`: Sumar dos números
- `subtract(a, b)`: Restar el segundo número del primero
- `multiply(a, b)`: Multiplicar dos números
- `divide(a, b)`: Dividir el primer número por el segundo (con comprobación de división por cero)
- `power(base, exponent)`: Calcular la potencia de un número
- `squareRoot(number)`: Calcular la raíz cuadrada (con comprobación de números negativos)
- `modulus(a, b)`: Calcular el resto de una división
- `absolute(number)`: Calcular el valor absoluto
- `help()`: Enumerar las operaciones de calculadora disponibles

## Requisitos previos

- Java 25 LTS (JDK), por ejemplo [Eclipse Temurin 25.0.5.1+2](https://github.com/adoptium/temurin25-binaries/releases/tag/jdk-25.0.5.1%2B2). El contenedor Maven incluido descarga Maven 3.9.16.
- [Node.js 26.14.0 LTS](https://nodejs.org/) para `npx`, para probar el servidor
  con MCP Inspector.

Ejecuta los comandos siguientes desde este directorio.

## Dependencias

El proyecto requiere las siguientes dependencias clave:

```xml
<dependencyManagement>
    <dependencies>
        <dependency>
            <groupId>org.springframework.ai</groupId>
            <artifactId>spring-ai-bom</artifactId>
            <version>2.1.0</version>
            <type>pom</type>
            <scope>import</scope>
        </dependency>
    </dependencies>
</dependencyManagement>

<dependency>
    <groupId>org.springframework.ai</groupId>
    <artifactId>spring-ai-starter-mcp-server-webflux</artifactId>
</dependency>
```

El transporte se selecciona en `src/main/resources/application.properties`:

```properties
spring.ai.mcp.server.protocol=MODERN
```

El servidor se enlaza a `127.0.0.1`. Su validador de encabezados del SDK solo permite valores Host y Origin de loopback.
No requiere una sesión ni un protocolo de enlace de inicialización:
cada solicitud incluye su versión y sus capacidades.
Este ejemplo local no autentica a quienes lo usan; no lo expongas públicamente.

## Compilar el proyecto

Compila el proyecto mediante el contenedor Maven:

```bash
./mvnw clean verify
```

En Windows, usa `.\mvnw.cmd clean verify`. Las pruebas inician un puerto local aleatorio,
utilizan el cliente oficial del SDK para descubrir y llamar a las nueve herramientas, y comprueban
los tipos de resultado a nivel de protocolo, la política de caché, la discrepancia de versión y el rechazo de Origin.

## Ejecutar el servidor

### Usar Java

```bash
java -jar target/calculator-server-0.0.1-SNAPSHOT.jar
```

El servidor escucha en `127.0.0.1:8080`. Déjalo en ejecución mientras lo pruebas,
porque Inspector se conecta a él por HTTP. Compruébalo con
`curl http://127.0.0.1:8080/health`; la respuesta incluye `"status":"UP"`.

### Usar MCP Inspector

MCP Inspector es una herramienta útil para interactuar con servicios MCP. Para usarlo con este servicio de calculadora:

1. **Instala y ejecuta MCP Inspector** en una nueva ventana de terminal:
   ```bash
   npx @modelcontextprotocol/inspector@2.18.0
   ```

2. **Accede a la interfaz web** haciendo clic en la URL que muestra la aplicación (normalmente http://localhost:6274)

3. **Configura la conexión**:
   - Establece el tipo de transporte en «Streamable HTTP»
   - Establece la URL en el endpoint MCP de tu servidor en ejecución:
     `http://127.0.0.1:8080/mcp`
   - Haz clic en «Conectar»

4. **Usa las herramientas**:
   - Haz clic en «Listar herramientas» para ver las operaciones disponibles de la calculadora
   - Selecciona una herramienta y haz clic en «Ejecutar herramienta» para ejecutar una operación

Esta imagen histórica de Inspector 0.10.2 muestra una llamada a una herramienta. Muestra el
transporte HTTP+SSE obsoleto, no la configuración de conexión actual indicada arriba.

![Versión anterior de Inspector que muestra los valores de entrada de la división y un resultado correcto de 0.50.](../../../../../../translated_images/es/tool.40e180a7b0d0fe20.webp)

### Usar MCP Inspector en modo CLI

Con el servidor en ejecución, también puedes probarlo desde la línea de comandos:

```bash
npx @modelcontextprotocol/inspector@2.18.0 --cli http://127.0.0.1:8080/mcp --transport http --protocol-era modern --connect-timeout 15000 --format json --method tools/call --tool-name add --tool-arg a=5 b=3
```

El texto del resultado `add` es `5.00 + 3.00 = 8.00`. Otros campos de la
salida de Inspector pueden variar.

Especifica `--protocol-era modern` explícitamente: de lo contrario, los destinos ad hoc de Inspector
usan de forma predeterminada una versión anterior del protocolo. Inspector normaliza la salida de su CLI; la
respuesta sin procesar del servidor también incluye `resultType: "complete"`, que se comprueba en las
pruebas automatizadas del protocolo.

## Solución de problemas

Si el cliente no puede conectarse, comprueba que el servidor esté en ejecución en el puerto 8080.
Si el paquete fijado de Inspector no está en tu registro npm, sigue las
[instrucciones para compilar desde el código fuente](../../../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/inspector/README.md#build-the-official-cli)
como alternativa que solo usa la CLI.

## Comprueba lo que has aprendido

¿Por qué hay que mantener el servidor Java en ejecución al usar Inspector? Inspector se conecta al
endpoint HTTP existente del servidor en lugar de iniciar el servidor.

## Resumen

El servidor local expone herramientas de calculadora mediante Streamable HTTP.

## Qué sigue

Continúa con [tu primer cliente](../../../02-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Descargo de responsabilidad**:
Este documento ha sido traducido utilizando el servicio de traducción automática [Co-op Translator](https://github.com/Azure/co-op-translator). Aunque nos esforzamos por la precisión, tenga en cuenta que las traducciones automatizadas pueden contener errores o inexactitudes. El documento original en su idioma nativo debe considerarse la fuente autorizada. Para información crítica, se recomienda una traducción profesional humana. No somos responsables de cualquier malentendido o interpretación errónea que surja del uso de esta traducción.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->