# Servicio MCP de calculadora básica

> [!NOTE]
> Esta lección está dirigida a la [especificación MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
> Usa Java 25 LTS (Temurin 25.0.5.1+2), Maven 3.9.16, Spring Boot 4.1.2,
> Spring AI 2.1.0, MCP Java SDK 2.2.0 y LangChain4j 1.24.1.
> El transporte `MODERN` atiende solicitudes POST independientes en `/mcp`.

Este servicio proporciona operaciones básicas de calculadora mediante el Model Context Protocol (MCP) con Spring Boot y el transporte HTTP Streamable de WebFlux. Está diseñado como un ejemplo sencillo para principiantes que están aprendiendo sobre implementaciones de MCP.

Para obtener más información, consulta la documentación de referencia de [MCP Server Boot Starter](https://docs.spring.io/spring-ai/reference/api/mcp/mcp-server-boot-starter-docs.html).

## Lo que aprenderás

Crea un servidor de calculadora local, descubre sus herramientas y distingue una
prueba de protocolo sin conexión de un cliente respaldado por un modelo.

## Requisitos previos

Revisa la [lección del primer servidor](../../../01-first-server/README.md) e
instala Java 25. El contenedor Maven incluido descarga Maven cuando es necesario.
Inspector requiere Node.js 26.14.0; el cliente de modelo opcional también necesita una
implementación de Microsoft Foundry y credenciales.

## Descripción general

El servicio muestra:
- Compatibilidad con el transporte HTTP Streamable (punto de conexión `/mcp`)
- Registro automático de herramientas mediante la anotación `@Tool` de Spring AI
- Funciones básicas de calculadora:
  - Suma, resta, multiplicación y división
  - Cálculo de potencias y raíz cuadrada
  - Módulo (resto) y valor absoluto
  - Función de ayuda con descripciones de las operaciones

## Usa el servicio

El servicio expone los siguientes puntos de conexión de API a través del protocolo MCP:

- `add(a, b)`: Sumar dos números
- `subtract(a, b)`: Restar el segundo número del primero
- `multiply(a, b)`: Multiplicar dos números
- `divide(a, b)`: Dividir el primer número por el segundo (con comprobación de cero)
- `power(base, exponent)`: Calcular la potencia de un número
- `squareRoot(number)`: Calcular la raíz cuadrada (con comprobación de números negativos)
- `modulus(a, b)`: Calcular el resto de una división
- `absolute(number)`: Calcular el valor absoluto
- `help()`: Obtener información sobre las operaciones disponibles

## Cliente de prueba

Se incluye un cliente de prueba sencillo en el paquete `com.microsoft.mcp.sample.client`. La clase `SDKClient` muestra las operaciones disponibles del servicio de calculadora.

## Usa el cliente de LangChain4j

El proyecto incluye un cliente de ejemplo de LangChain4j en
`com.microsoft.mcp.sample.client.LangChain4jClient` que muestra cómo
integrar el servicio de calculadora con un modelo de Microsoft Foundry.

### Requisitos previos

1. Crea un recurso de Microsoft Foundry e implementa un modelo activo, como
   `gpt-5.1`.
2. Configura el punto de conexión del modelo, la clave de API y el nombre de la implementación:

   ```bash
   export AZURE_OPENAI_ENDPOINT="https://<resource-name>.openai.azure.com"
   export AZURE_OPENAI_API_KEY="<api-key>"
   export AZURE_OPENAI_DEPLOYMENT="gpt-5.1"
   ```

   En PowerShell, usa:

   ```powershell
   $env:AZURE_OPENAI_ENDPOINT = "https://<resource-name>.openai.azure.com"
   $env:AZURE_OPENAI_API_KEY = "<api-key>"
   $env:AZURE_OPENAI_DEPLOYMENT = "gpt-5.1"
   ```

3. Consulta el
   [calendario de retirada de modelos de Microsoft Foundry](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule)
   antes de seleccionar una implementación.
4. Asegúrate de que el servidor de calculadora esté ejecutándose en `localhost:8080`.

### Ejecuta el cliente de LangChain4j

Este ejemplo muestra:
- Cómo conectarse al servidor MCP de calculadora mediante el transporte HTTP Streamable (`http://localhost:8080/mcp`)
- Cómo usar LangChain4j para crear un bot de chat que aproveche las operaciones de calculadora
- Cómo integrarse con un modelo implementado de Microsoft Foundry

El cliente envía las siguientes consultas de ejemplo para mostrar la funcionalidad:
1. Calcular la suma de dos números
2. Hallar la raíz cuadrada de un número
3. Obtener información de ayuda sobre las operaciones de calculadora disponibles

Con el servidor en ejecución, abre una segunda terminal en este directorio del proyecto y
ejecuta el cliente. El cliente se encuentra en las fuentes de prueba, por lo que necesita la
ruta de clases de prueba:

```bash
./mvnw test-compile org.codehaus.mojo:exec-maven-plugin:3.6.2:java \
  -Dexec.classpathScope=test \
  -Dexec.mainClass=com.microsoft.mcp.sample.client.LangChain4jClient
```

En PowerShell, usa:

```powershell
.\mvnw.cmd test-compile org.codehaus.mojo:exec-maven-plugin:3.6.2:java `
  '-Dexec.classpathScope=test' `
  '-Dexec.mainClass=com.microsoft.mcp.sample.client.LangChain4jClient'
```

Comprueba la salida de la consola para ver cómo el modelo usa las herramientas de calculadora.
Las respuestas dependen del modelo implementado. El cliente registra las solicitudes y
las respuestas, así que no compartas registros que contengan información confidencial.

### Configuración del modelo de Microsoft Foundry

El cliente de LangChain4j usa el punto de conexión compatible con Azure OpenAI v1 que
expone Microsoft Foundry:

```java
String endpoint = System.getenv("AZURE_OPENAI_ENDPOINT");
ChatModel model = OpenAiOfficialChatModel.builder()
   .baseUrl(endpoint.replaceAll("/+$", "") + "/openai/v1/")
   .apiKey(System.getenv("AZURE_OPENAI_API_KEY"))
   .isMicrosoftFoundry(true)
   .modelName(System.getenv().getOrDefault("AZURE_OPENAI_DEPLOYMENT", "gpt-5.1"))
    .timeout(Duration.ofSeconds(60))
    .build();
```

`AZURE_OPENAI_DEPLOYMENT` debe coincidir con el nombre asignado cuando se implementó el modelo,
que puede diferir del nombre del modelo subyacente.

## Dependencias

El proyecto requiere las siguientes dependencias principales:

```xml
<!-- Pinned BOMs manage the Spring AI and LangChain4j module versions -->
<dependencyManagement>
    <dependencies>
        <dependency>
            <groupId>org.springframework.ai</groupId>
            <artifactId>spring-ai-bom</artifactId>
            <version>2.1.0</version>
            <type>pom</type>
            <scope>import</scope>
        </dependency>
        <dependency>
            <groupId>dev.langchain4j</groupId>
            <artifactId>langchain4j-bom</artifactId>
            <version>${langchain4j.version}</version>
            <type>pom</type>
            <scope>import</scope>
        </dependency>
    </dependencies>
</dependencyManagement>

<!-- For MCP Server -->
<dependency>
    <groupId>org.springframework.ai</groupId>
    <artifactId>spring-ai-starter-mcp-server-webflux</artifactId>
</dependency>

<!-- For LangChain4j integration (version managed by the BOM) -->
<dependency>
    <groupId>dev.langchain4j</groupId>
    <artifactId>langchain4j-mcp</artifactId>
</dependency>

<!-- For Microsoft Foundry's OpenAI-compatible endpoint -->
<dependency>
    <groupId>dev.langchain4j</groupId>
    <artifactId>langchain4j-open-ai-official</artifactId>
</dependency>
```

El servidor cambia al transporte HTTP Streamable en `src/main/resources/application.properties`:

```properties
spring.ai.mcp.server.protocol=MODERN
```

## Compila el proyecto

Compila el proyecto con Maven:
```bash
./mvnw clean verify
```

En Windows, ejecuta `.\mvnw.cmd clean verify`. Las pruebas inician un puerto de loopback
aleatorio y usan MCP Java SDK 2.2.0 y LangChain4j 1.24.1 para descubrir y llamar
a todas las herramientas de calculadora.
No se necesitan credenciales de servicios en la nube. Las llamadas en vivo a Microsoft Foundry son un
paso aparte que requiere credenciales.

El servidor se vincula a `127.0.0.1` y valida los encabezados Host y Origin con listas de permitidos
de loopback. Cada solicitud incluye su propia versión y capacidades.

## Ejecuta el servidor

### Usa Java

```bash
java -jar target/calculator-server-0.0.1-SNAPSHOT.jar
```

### Usa MCP Inspector

MCP Inspector es una herramienta útil para interactuar con servicios MCP. Para usarlo con este servicio de calculadora:

1. **Instala y ejecuta MCP Inspector** en una nueva ventana de terminal:
   ```bash
   npx @modelcontextprotocol/inspector@2.17.0
   ```

2. **Accede a la interfaz web** haciendo clic en la URL que muestra la aplicación (normalmente http://localhost:6274)

3. **Configura la conexión**:
   - Establece el tipo de transporte en "HTTP Streamable"
   - Establece la URL en el punto de conexión MCP de tu servidor en ejecución: `http://127.0.0.1:8080/mcp`
   - Haz clic en "Connect"

4. **Usa las herramientas**:
   - Haz clic en "List Tools" para ver las operaciones de calculadora disponibles
   - Selecciona una herramienta y haz clic en "Run Tool" para ejecutar una operación

La siguiente captura histórica de Inspector v0.10.2 muestra únicamente un resultado `divide`.
Su transporte SSE y la URL `/sse` no corresponden a la configuración actual anterior.

![Versión anterior de Inspector que muestra la división de 1 entre 2 con un resultado correcto de 0.50.](../../../../../../translated_images/es/tool.c75a0b2380efcf1a.webp)

Para una comprobación determinista de la CLI con el protocolo actual, indica explícitamente la versión del protocolo:

```powershell
npx @modelcontextprotocol/inspector@2.17.0 --cli http://127.0.0.1:8080/mcp --transport http --protocol-era modern --connect-timeout 15000 --method tools/call --tool-name add --tool-arg a=5 b=3
```

La herramienta devuelve `5.00 + 3.00 = 8.00`. De lo contrario, los destinos de Inspector ad hoc
usan como valor predeterminado la versión anterior del protocolo.

### Usa Docker

El proyecto incluye un Dockerfile para implementaciones en contenedores:

1. **Compila la imagen de Docker**:
   ```bash
   docker build -t calculator-mcp-service .
   ```

2. **Ejecuta el contenedor de Docker**:
   ```bash
   docker run --rm -p 127.0.0.1:8080:8080 -e SERVER_ADDRESS=0.0.0.0 calculator-mcp-service
   ```

Esto hará lo siguiente:
- Compilar una imagen de Docker multietapa con Maven 3.9.16 y Eclipse Temurin 25
- Crear una imagen de contenedor optimizada
- Exponer el servicio en el puerto 8080
- Iniciar el servicio MCP de calculadora dentro del contenedor

Puedes acceder al servicio en `http://localhost:8080` cuando el contenedor esté en ejecución.
`SERVER_ADDRESS` permite el reenvío de puertos del contenedor; el puerto publicado en el host
sigue estando limitado a loopback. Revisa las listas de permitidos y la autorización antes de
cualquier implementación no local. La ejecución del contenedor es independiente de las pruebas de Maven.

## Solución de problemas

### Problemas comunes de conexión del modelo

1. **Errores de autenticación**: Confirma que `AZURE_OPENAI_API_KEY` pertenece al
recurso identificado por `AZURE_OPENAI_ENDPOINT`.
2. **No se encuentra la implementación**: Confirma que `AZURE_OPENAI_DEPLOYMENT` coincide exactamente con
el nombre de la implementación en Microsoft Foundry.
3. **Limitación de velocidad**: Revisa la cuota de la implementación y vuelve a intentarlo después del intervalo
que indique el servicio.
4. **Conexión con la calculadora rechazada**: Confirma que el servidor se está ejecutando en el puerto
8080. El cliente de LangChain4j usa `localhost`, mientras que el servidor escucha en
loopback IPv4 (`127.0.0.1`). Si `localhost` se resuelve como IPv6 en tu
máquina, configura Java para que prefiera IPv4 antes de iniciar el cliente de Maven:

   ```powershell
   $env:MAVEN_OPTS = "$env:MAVEN_OPTS -Djava.net.preferIPv4Stack=true"
   ```

En un shell POSIX, usa
   `export MAVEN_OPTS="${MAVEN_OPTS} -Djava.net.preferIPv4Stack=true"` en su lugar.

Para obtener más ayuda, consulta la
[documentación de LangChain4j](https://github.com/langchain4j/langchain4j) y la
[documentación de Microsoft Foundry](https://learn.microsoft.com/azure/ai-foundry/).

## Comprueba lo que has aprendido

¿Una prueba local satisfactoria requiere una implementación de modelo en vivo? No. Las pruebas de Maven
usan recursos locales; las llamadas al modelo en vivo requieren credenciales y una implementación aparte.

## Resumen

La calculadora expone herramientas aritméticas mediante HTTP Streamable local. Las pruebas
sin conexión ejercitan el servicio MCP independientemente del cliente de modelo opcional.

## Qué sigue

Continúa con [tu primer cliente](../../../02-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Descargo de responsabilidad**:
Este documento ha sido traducido utilizando el servicio de traducción automática [Co-op Translator](https://github.com/Azure/co-op-translator). Aunque nos esforzamos por la precisión, tenga en cuenta que las traducciones automatizadas pueden contener errores o inexactitudes. El documento original en su idioma nativo debe considerarse la fuente autorizada. Para información crítica, se recomienda una traducción profesional humana. No somos responsables de cualquier malentendido o interpretación errónea que surja del uso de esta traducción.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->