# Primeros pasos con MCP

Esta lección se basa en la [especificación de MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Nivel:** Principiante. **Estimación de planificación:** 45–90 minutos, sin incluir la configuración.
**Requisito previo:** [Conceptos básicos](../../01-CoreConcepts/README.md) y conocimientos básicos de
programación en el lenguaje que hayas elegido.

**Recorrido:** [Anterior: Conceptos básicos](../../01-CoreConcepts/README.md) |
[Siguiente: Crear un cliente](../02-client/README.md).

¡Te damos la bienvenida a tus primeros pasos con el Protocolo de Contexto de Modelo (MCP)! Tanto si eres nuevo en MCP como si quieres profundizar tus conocimientos, esta guía te mostrará el proceso esencial de configuración y desarrollo. Descubrirás cómo MCP permite una integración fluida entre modelos de IA y aplicaciones, y aprenderás a preparar rápidamente tu entorno para crear y probar soluciones basadas en MCP.

> En resumen; Si creas aplicaciones de IA, sabes que puedes añadir herramientas y otros recursos a tu LLM (modelo de lenguaje grande) para que tenga más conocimientos. Sin embargo, si colocas esas herramientas y recursos en un servidor, cualquier cliente puede usar las capacidades de la aplicación y del servidor, tenga o no un LLM.

## Descripción general

Esta lección te guía en la creación y prueba de un servidor MCP básico. La
siguiente lección presenta un cliente que se conecta a él.

El Protocolo de Contexto de Modelo (MCP) es un protocolo abierto que estandariza cómo las aplicaciones proporcionan contexto a los LLM. Piensa en MCP como un puerto USB-C para aplicaciones de IA: ofrece una forma estandarizada de conectar modelos de IA a distintas fuentes de datos y herramientas.

## Objetivos de aprendizaje

Al final de esta lección, podrás:

- Configurar entornos de desarrollo para MCP en C#, Java, Python, TypeScript y Rust
- Crear un servidor MCP local con herramientas y recursos específicos del lenguaje
- Probar el servidor y solucionar problemas comunes de configuración

## Configurar tu entorno MCP

Antes de empezar a trabajar con MCP, es importante preparar tu entorno de desarrollo y comprender el flujo de trabajo básico. En esta sección se indican los pasos iniciales de configuración para que puedas empezar sin problemas con MCP.

### Requisitos previos

Antes de empezar a desarrollar con MCP, asegúrate de contar con lo siguiente:

- **Entorno de desarrollo**: Para el lenguaje que hayas elegido (C#, Java, Python, TypeScript o Rust)
- **IDE/editor**: Visual Studio, Visual Studio Code, IntelliJ, Eclipse, PyCharm o cualquier editor de código moderno
- **Administradores de paquetes**: NuGet, Maven/Gradle, pip, npm/yarn o Cargo
- **Claves de API**: No se necesitan para el servidor local. Los ejemplos que llaman a un
  servicio de IA pueden requerir una clave; nunca la incluyas en el control de código fuente.

## Estructura básica de un servidor MCP

Un servidor MCP suele incluir:

- **Configuración del servidor**: Configuración del puerto, la autenticación y otros ajustes
- **Recursos**: Datos y contexto disponibles para los LLM
- **Herramientas**: Funcionalidad que los modelos pueden invocar
- **Indicaciones**: Plantillas para generar o estructurar texto

En el ejercicio, crearás un servidor, registrarás una herramienta y lo iniciarás para
que gestione solicitudes. El ejemplo de TypeScript también registra un recurso de saludo
y una indicación para revisión de código.

### Aspecto de una solicitud y una respuesta

El SDK crea por ti el sobre JSON-RPC, pero es útil reconocerlo
cuando lees registros o trazas de Inspector. Aquí tienes una solicitud `tools/call` para la
herramienta `add` que vas a crear, seguida de su resultado. La estructura coincide con la
[transcripción compartida del protocolo](../../../../03-GettingStarted/17-stateless-core/wire-transcript.json) del curso.

```json
{
  "jsonrpc": "2.0",
  "id": 4,
  "method": "tools/call",
  "params": {
    "name": "add",
    "arguments": { "a": 5, "b": 3 },
    "_meta": {
      "io.modelcontextprotocol/protocolVersion": "2026-07-28",
      "io.modelcontextprotocol/clientCapabilities": {},
      "io.modelcontextprotocol/clientInfo": { "name": "my-client", "version": "1.0.0" }
    }
  }
}
```

```json
{
  "jsonrpc": "2.0",
  "id": 4,
  "result": {
    "resultType": "complete",
    "content": [{ "type": "text", "text": "8" }],
    "_meta": {
      "io.modelcontextprotocol/serverInfo": { "name": "Demo", "version": "1.0.0" }
    }
  }
}
```

| Campo | Qué significa |
| --- | --- |
| `jsonrpc`, `id` | El formato JSON-RPC 2.0. La respuesta repite el `id` de la solicitud para que el cliente pueda relacionarlos. Un reintento usa un `id` nuevo. |
| `method`, `params.name`, `params.arguments` | Qué hacer: llamar a la herramienta `add` con estos argumentos. |
| `_meta` › `protocolVersion` | Obligatorio en cada solicitud. El servidor responde con `-32022` si no admite la versión. |
| `_meta` › `clientCapabilities` | Obligatorio en cada solicitud, incluso si está vacío. Los servidores NO DEBEN inferir capacidades a partir de solicitudes anteriores. |
| `_meta` › `clientInfo` | Opcional. Los clientes DEBERÍAN enviarlo. Se informa automáticamente y no está verificado, así que los servidores NO DEBERÍAN usarlo para tomar decisiones de seguridad. Las credenciales se envían en el transporte, como el encabezado HTTP `Authorization`; nunca aquí. |
| `result.resultType` | Obligatorio en los resultados de 2026-07-28. `complete` significa que esta es la respuesta final. |
| `result.content` | El resultado de la herramienta. Una llamada fallida a una herramienta sigue siendo un resultado, con `isError: true`. |
| `result._meta` › `serverInfo` | Opcional. Los servidores DEBERÍAN enviarlo; se informa automáticamente, igual que `clientInfo`. |

No hay un protocolo de enlace `initialize` antes de esta solicitud ni un ID de sesión: cada
solicitud incluye su propia versión y sus propias capacidades. En HTTP, los mismos valores
también se reflejan en los encabezados `Mcp-Method`, `Mcp-Name` y `MCP-Protocol-Version`,
que conocerás en [Transmisión HTTP](../06-http-streaming/README.md).
Para ver la lista completa de campos por solicitud, consulta
[Campos generales: `_meta`](https://modelcontextprotocol.io/specification/2026-07-28/basic#_meta).

## Pruebas y depuración

Antes de empezar a probar tu servidor MCP, es importante comprender las herramientas disponibles y las prácticas recomendadas para depurar. Las pruebas eficaces garantizan que tu servidor se comporte según lo previsto y te ayudan a identificar y resolver problemas rápidamente. En la siguiente sección se describen los métodos recomendados para validar tu implementación de MCP.

MCP proporciona herramientas que te ayudan a probar y depurar tus servidores:

- **Herramienta Inspector**: esta interfaz gráfica te permite conectarte a tu servidor y probar tus herramientas, indicaciones y recursos.
- **curl**: también puedes conectarte a tu servidor mediante una herramienta de línea de comandos como curl u otros clientes capaces de crear y ejecutar comandos HTTP.

### Uso de MCP Inspector

[MCP Inspector](https://github.com/modelcontextprotocol/inspector) es una herramienta visual de pruebas que te ayuda a:

1. **Descubrir las capacidades del servidor**: Detectar automáticamente los recursos, herramientas e indicaciones disponibles
2. **Probar la ejecución de herramientas**: Probar distintos parámetros y ver las respuestas en tiempo real
3. **Ver los metadatos del servidor**: Examinar la información, los esquemas y las configuraciones del servidor

```bash
# ex TypeScript, installing and running MCP Inspector
npx @modelcontextprotocol/inspector@2.17.0 node build/index.js
```

Ejecútalo desde la [solución de TypeScript](./solution/typescript/README.md) compilada.
Selecciona la era moderna del protocolo en Inspector, luego conéctate al servidor y
muestra sus herramientas. Si la versión 2.17.0 no está disponible en tu registro npm, consulta
la [lección de Inspector](../13-mcp-inspector/README.md#installation) para ver la
alternativa de lanzamiento oficial.

Esta captura de pantalla anterior de Inspector 0.8.0 muestra un servidor stdio conectado:
se ve el indicador verde **Connected**. Su diseño y sus pestañas no son una
referencia para Inspector 2.17.0.

![Inspector 0.8.0 muestra un servidor stdio conectado y un indicador verde Connected.](../../../../translated_images/es/connected.73d1e042c24075d3.webp)

## Problemas comunes de configuración y soluciones

| Problema | Posible solución |
|-------|-------------------|
| Conexión rechazada | Comprueba que el servidor esté en ejecución y que el puerto sea correcto |
| Errores de ejecución de herramientas | Revisa la validación de parámetros y el manejo de errores |
| Errores de autenticación | Verifica las claves de API y los permisos |
| Errores de validación de esquema | Asegúrate de que los parámetros coincidan con el esquema definido |
| El servidor no se inicia | Comprueba si hay conflictos de puertos o dependencias faltantes |
| Errores de CORS | Configura los encabezados CORS adecuados para las solicitudes de origen cruzado |
| Problemas de autenticación | Verifica la validez del token y los permisos |

## Desarrollo local

Para el desarrollo local, un cliente puede iniciar un servidor como subproceso y
intercambiar mensajes mediante la entrada y salida estándar (stdio). La
[solución de TypeScript](./solution/typescript/README.md) explica cómo compilarlo
y ejecutarlo. Espera mensajes MCP en stdin y no abre un puerto HTTP;
no intentes conectarte mediante una URL de navegador.

## Crear tu primer servidor MCP

Ya hemos visto los [Conceptos básicos](../../01-CoreConcepts/README.md) en una lección anterior; ahora es momento de poner esos conocimientos en práctica.

### Qué puede hacer un servidor

Antes de empezar a escribir código, recordemos qué puede hacer un servidor:

Por ejemplo, un servidor MCP puede:

- Acceder a archivos y bases de datos locales
- Conectarse a API remotas
- Realizar cálculos
- Integrarse con otras herramientas y servicios
- Proporcionar una interfaz de usuario para la interacción

Muy bien, ahora que sabemos qué podemos hacer con él, empecemos a programar.

## Ejercicio: Crear un servidor

Elige un lenguaje y sigue la sección correspondiente en cada paso. Para crear un servidor:

- Instala el SDK de MCP.
- Crea un proyecto y configura su estructura.
- Escribe el código del servidor.
- Prueba el servidor.

### -1- Crear el proyecto

#### TypeScript

Usa la [solución de TypeScript](solution/typescript/README.md) incluida en el repositorio, o crea un proyecto nuevo de módulo ES:

```sh
mkdir mcp-server
cd mcp-server
npm init -y
npm pkg set type=module
npm pkg set "scripts.build=tsc" "scripts.start=node build/index.js"
```

#### Python

```sh
# Create project dir
mkdir calculator-server
cd calculator-server
# Open the folder in Visual Studio Code - Skip this if you are using a different IDE
code .
```

#### .NET

```sh
dotnet new console -n McpCalculatorServer --framework net10.0
cd McpCalculatorServer
```

#### Java

Para Java, crea un proyecto de Spring Boot:

```bash
curl https://start.spring.io/starter.zip \
  -d dependencies=web \
  -d javaVersion=25 \
  -d type=maven-project \
  -d groupId=com.example \
  -d artifactId=calculator-server \
  -d name=McpServer \
  -d packageName=com.microsoft.mcp.sample.server \
  -o calculator-server.zip
```

Extrae el archivo zip:

```bash
unzip calculator-server.zip -d calculator-server
cd calculator-server
```

Añade la siguiente configuración completa a tu archivo *pom.xml*:

```xml
<?xml version="1.0" encoding="UTF-8"?>
<project xmlns="http://maven.apache.org/POM/4.0.0"
    xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance"
    xsi:schemaLocation="http://maven.apache.org/POM/4.0.0 http://maven.apache.org/xsd/maven-4.0.0.xsd">
    <modelVersion>4.0.0</modelVersion>
    
    <!-- Spring Boot parent for dependency management -->
    <parent>
        <groupId>org.springframework.boot</groupId>
        <artifactId>spring-boot-starter-parent</artifactId>
        <version>4.1.2</version>
        <relativePath />
    </parent>

    <!-- Project coordinates -->
    <groupId>com.example</groupId>
    <artifactId>calculator-server</artifactId>
    <version>0.0.1-SNAPSHOT</version>
    <name>Calculator Server</name>
    <description>Basic calculator MCP service for beginners</description>

    <!-- Properties -->
    <properties>
        <java.version>25</java.version>
        <maven.compiler.source>25</maven.compiler.source>
        <maven.compiler.target>25</maven.compiler.target>
    </properties>

    <!-- Spring AI BOM for version management -->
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

    <!-- Dependencies -->
    <dependencies>
        <dependency>
            <groupId>org.springframework.ai</groupId>
            <artifactId>spring-ai-starter-mcp-server-webflux</artifactId>
        </dependency>
        <dependency>
            <groupId>org.springframework.boot</groupId>
            <artifactId>spring-boot-starter-actuator</artifactId>
        </dependency>
        <dependency>
         <groupId>org.springframework.boot</groupId>
         <artifactId>spring-boot-starter-test</artifactId>
         <scope>test</scope>
      </dependency>
    </dependencies>

    <!-- Build configuration -->
    <build>
        <plugins>
            <plugin>
                <groupId>org.springframework.boot</groupId>
                <artifactId>spring-boot-maven-plugin</artifactId>
            </plugin>
            <plugin>
                <groupId>org.apache.maven.plugins</groupId>
                <artifactId>maven-compiler-plugin</artifactId>
                <configuration>
                    <release>25</release>
                </configuration>
            </plugin>
        </plugins>
    </build>
</project>
```

El ejemplo incluido en el repositorio usa Spring Boot 4.1.2, Spring AI 2.1.0, MCP Java SDK
2.2.0 y Java 25. No se necesitan repositorios de snapshots ni milestones.

Selecciona el protocolo moderno autónomo, disponible en `/mcp`, en
*src/main/resources/application.properties*. No dependas de un valor predeterminado del transporte
ni lo sustituyas por el modo antiguo de Streamable HTTP basado en sesiones:

```properties
spring.application.name=calculator-server
server.address=127.0.0.1

# Serve MCP over the Streamable HTTP transport at http://localhost:8080/mcp
spring.ai.mcp.server.name=calculator-server
spring.ai.mcp.server.version=1.0.0
spring.ai.mcp.server.protocol=MODERN
```

Para el servidor HTTP local, copia el archivo incluido en el repositorio
[`TransportSecurityConfig.java`](../../../../03-GettingStarted/01-first-server/solution/java/src/main/java/com/microsoft/mcp/sample/server/config/TransportSecurityConfig.java)
en la misma ruta de paquete de tu proyecto. Valida los encabezados Host y Origin
para el acceso de bucle invertido. El servidor es un ejemplo local, no una implementación remota
segura.

#### Rust

```sh
mkdir calculator-server
cd calculator-server
cargo init
```

### -2- Añadir dependencias

Ahora que ya creaste tu proyecto, añadamos las dependencias:

#### TypeScript

Usa Node.js 26.14.0 LTS. Instala el SDK dividido, no el paquete monolítico antiguo:

```sh
npm install @modelcontextprotocol/server@2.4.0 zod@^4.6.7
npm install --save-dev typescript @types/node
```

#### Python

```sh
# Create a virtual env and install dependencies
python -m venv venv
venv\Scripts\activate
pip install "mcp[cli]>=2.3.0,<3"
```

En macOS o Linux, activa el entorno con `source venv/bin/activate`
en su lugar.

#### Java

```bash
./mvnw clean install -DskipTests
```

#### Rust

```sh
cargo add rmcp@3.12.1 --features server,transport-io
cargo add serde
cargo add tokio --features rt-multi-thread
```

### -3- Crear archivos del proyecto

#### TypeScript

El [paquete de la solución](../../../../03-GettingStarted/01-first-server/solution/typescript/package.json) incluye un archivo de bloqueo reproducible y scripts de compilación. Usa su `tsconfig.json`, crea `src/index.ts` y compila con `npm run build`.

#### Python

Crea un archivo llamado *server.py* en tu editor.

#### .NET

Instala los paquetes NuGet necesarios (esta lección usa el SDK de .NET 10):

```sh
dotnet add package ModelContextProtocol --version 2.4.1
dotnet add package Microsoft.Extensions.Hosting --version 10.0.15
```

#### Java

En los proyectos de Java Spring Boot, la estructura del proyecto se crea automáticamente.

#### Rust

En Rust, se crea un archivo *src/main.rs* de forma predeterminada al ejecutar `cargo init`. Abre el archivo y elimina el código predeterminado.

### -4- Crear el código del servidor

#### TypeScript

Importa el servidor moderno y la entrada de servicio. Coloca los registros en una factoría; la entrada de servicio añade el descubrimiento, los metadatos por solicitud y los campos de resultado del protocolo.

```typescript
import { McpServer, ResourceTemplate } from "@modelcontextprotocol/server";
import { serveStdio } from "@modelcontextprotocol/server/stdio";
import { z } from "zod";

function createServer(): McpServer {
  const server = new McpServer({ name: "Demo", version: "1.0.0" });
  // Add the registrations from the next step here.
  return server;
}
```

#### Python

```python
# server.py

from mcp.server import MCPServer

# Create an MCP server
mcp = MCPServer("Demo")
```

#### .NET

```csharp
using Microsoft.Extensions.DependencyInjection;
using Microsoft.Extensions.Hosting;
using Microsoft.Extensions.Logging;
using ModelContextProtocol.Server;
using System.ComponentModel;

var builder = Host.CreateApplicationBuilder(args);
builder.Logging.AddConsole(consoleLogOptions =>
{
    // Configure all logs to go to stderr
    consoleLogOptions.LogToStandardErrorThreshold = LogLevel.Trace;
});

builder.Services
    .AddMcpServer()
    .WithStdioServerTransport()
    .WithToolsFromAssembly();
await builder.Build().RunAsync();

// add features
```

#### Java

En Java, crea los componentes principales del servidor. Primero, modifica la clase principal de la aplicación:

*src/main/java/com/microsoft/mcp/sample/server/McpServerApplication.java*:

```java
package com.microsoft.mcp.sample.server;

import org.springframework.ai.tool.ToolCallbackProvider;
import org.springframework.ai.tool.method.MethodToolCallbackProvider;
import org.springframework.boot.SpringApplication;
import org.springframework.boot.autoconfigure.SpringBootApplication;
import org.springframework.context.annotation.Bean;
import com.microsoft.mcp.sample.server.service.CalculatorService;

@SpringBootApplication
public class McpServerApplication {

    public static void main(String[] args) {
        SpringApplication.run(McpServerApplication.class, args);
    }
    
    @Bean
    public ToolCallbackProvider calculatorTools(CalculatorService calculator) {
        return MethodToolCallbackProvider.builder().toolObjects(calculator).build();
    }
}
```

Crea el servicio de calculadora *src/main/java/com/microsoft/mcp/sample/server/service/CalculatorService.java*:

```java
package com.microsoft.mcp.sample.server.service;

import org.springframework.ai.tool.annotation.Tool;
import org.springframework.stereotype.Service;

/**
 * Service for basic calculator operations.
 * This service provides simple calculator functionality through MCP.
 */
@Service
public class CalculatorService {

    /**
     * Add two numbers
     * @param a The first number
     * @param b The second number
     * @return The sum of the two numbers
     */
    @Tool(description = "Add two numbers together")
    public String add(double a, double b) {
        double result = a + b;
        return formatResult(a, "+", b, result);
    }

    /**
     * Subtract one number from another
     * @param a The number to subtract from
     * @param b The number to subtract
     * @return The result of the subtraction
     */
    @Tool(description = "Subtract the second number from the first number")
    public String subtract(double a, double b) {
        double result = a - b;
        return formatResult(a, "-", b, result);
    }

    /**
     * Multiply two numbers
     * @param a The first number
     * @param b The second number
     * @return The product of the two numbers
     */
    @Tool(description = "Multiply two numbers together")
    public String multiply(double a, double b) {
        double result = a * b;
        return formatResult(a, "*", b, result);
    }

    /**
     * Divide one number by another
     * @param a The numerator
     * @param b The denominator
     * @return The result of the division
     */
    @Tool(description = "Divide the first number by the second number")
    public String divide(double a, double b) {
        if (b == 0) {
            return "Error: Cannot divide by zero";
        }
        double result = a / b;
        return formatResult(a, "/", b, result);
    }

    /**
     * Calculate the power of a number
     * @param base The base number
     * @param exponent The exponent
     * @return The result of raising the base to the exponent
     */
    @Tool(description = "Calculate the power of a number (base raised to an exponent)")
    public String power(double base, double exponent) {
        double result = Math.pow(base, exponent);
        return formatResult(base, "^", exponent, result);
    }

    /**
     * Calculate the square root of a number
     * @param number The number to find the square root of
     * @return The square root of the number
     */
    @Tool(description = "Calculate the square root of a number")
    public String squareRoot(double number) {
        if (number < 0) {
            return "Error: Cannot calculate square root of a negative number";
        }
        double result = Math.sqrt(number);
        return String.format("√%.2f = %.2f", number, result);
    }

    /**
     * Calculate the modulus (remainder) of division
     * @param a The dividend
     * @param b The divisor
     * @return The remainder of the division
     */
    @Tool(description = "Calculate the remainder when one number is divided by another")
    public String modulus(double a, double b) {
        if (b == 0) {
            return "Error: Cannot divide by zero";
        }
        double result = a % b;
        return formatResult(a, "%", b, result);
    }

    /**
     * Calculate the absolute value of a number
     * @param number The number to find the absolute value of
     * @return The absolute value of the number
     */
    @Tool(description = "Calculate the absolute value of a number")
    public String absolute(double number) {
        double result = Math.abs(number);
        return String.format("|%.2f| = %.2f", number, result);
    }

    /**
     * Get help about available calculator operations
     * @return Information about available operations
     */
    @Tool(description = "Get help about available calculator operations")
    public String help() {
        return "Basic Calculator MCP Service\n\n" +
               "Available operations:\n" +
               "1. add(a, b) - Adds two numbers\n" +
               "2. subtract(a, b) - Subtracts the second number from the first\n" +
               "3. multiply(a, b) - Multiplies two numbers\n" +
               "4. divide(a, b) - Divides the first number by the second\n" +
               "5. power(base, exponent) - Raises a number to a power\n" +
               "6. squareRoot(number) - Calculates the square root\n" + 
               "7. modulus(a, b) - Calculates the remainder of division\n" +
               "8. absolute(number) - Calculates the absolute value\n\n" +
               "Example usage: add(5, 3) will return 5 + 3 = 8";
    }

    /**
     * Format the result of a calculation
     */
    private String formatResult(double a, String operator, double b, double result) {
        return String.format("%.2f %s %.2f = %.2f", a, operator, b, result);
    }
}
```

<details>
<summary>Componentes de diagnóstico opcionales de Java</summary>

Estas incorporaciones no protegen el servidor
para producción; la implementación remota requiere controles adicionales.

Crea una configuración de inicio *src/main/java/com/microsoft/mcp/sample/server/config/StartupConfig.java*:

```java
package com.microsoft.mcp.sample.server.config;

import org.springframework.boot.CommandLineRunner;
import org.springframework.context.annotation.Bean;
import org.springframework.context.annotation.Configuration;

@Configuration
public class StartupConfig {
    
    @Bean
    public CommandLineRunner startupInfo() {
        return args -> {
            System.out.println("\n" + "=".repeat(60));
            System.out.println("Calculator MCP Server is starting...");
            System.out.println("MCP endpoint (Streamable HTTP): http://localhost:8080/mcp");
            System.out.println("Health check: http://localhost:8080/actuator/health");
            System.out.println("=".repeat(60) + "\n");
        };
    }
}
```

Crea un controlador de estado *src/main/java/com/microsoft/mcp/sample/server/controller/HealthController.java*:

```java
package com.microsoft.mcp.sample.server.controller;

import org.springframework.http.ResponseEntity;
import org.springframework.web.bind.annotation.GetMapping;
import org.springframework.web.bind.annotation.RestController;
import java.time.LocalDateTime;
import java.util.HashMap;
import java.util.Map;

@RestController
public class HealthController {
    
    @GetMapping("/health")
    public ResponseEntity<Map<String, Object>> healthCheck() {
        Map<String, Object> response = new HashMap<>();
        response.put("status", "UP");
        response.put("timestamp", LocalDateTime.now().toString());
        response.put("service", "Calculator MCP Server");
        return ResponseEntity.ok(response);
    }
}
```

Crea un controlador de excepciones *src/main/java/com/microsoft/mcp/sample/server/exception/GlobalExceptionHandler.java*:

```java
package com.microsoft.mcp.sample.server.exception;

import org.springframework.http.HttpStatus;
import org.springframework.http.ResponseEntity;
import org.springframework.web.bind.annotation.ExceptionHandler;
import org.springframework.web.bind.annotation.RestControllerAdvice;

@RestControllerAdvice
public class GlobalExceptionHandler {

    @ExceptionHandler(IllegalArgumentException.class)
    public ResponseEntity<ErrorResponse> handleIllegalArgumentException(IllegalArgumentException ex) {
        ErrorResponse error = new ErrorResponse(
            "Invalid_Input", 
            "Invalid input parameter: " + ex.getMessage());
        return new ResponseEntity<>(error, HttpStatus.BAD_REQUEST);
    }

    public static class ErrorResponse {
        private String code;
        private String message;

        public ErrorResponse(String code, String message) {
            this.code = code;
            this.message = message;
        }

        // Getters
        public String getCode() { return code; }
        public String getMessage() { return message; }
    }
}
```

Crea un banner personalizado *src/main/resources/banner.txt*:

```text
_____      _            _       _             
 / ____|    | |          | |     | |            
| |     __ _| | ___ _   _| | __ _| |_ ___  _ __ 
| |    / _` | |/ __| | | | |/ _` | __/ _ \| '__|
| |___| (_| | | (__| |_| | | (_| | || (_) | |   
 \_____\__,_|_|\___|\__,_|_|\__,_|\__\___/|_|   
                                                
Calculator MCP Server v1.0
Spring Boot MCP Application
```

</details>

#### Rust

Añade el siguiente código al principio del archivo *src/main.rs*. Esto importa las bibliotecas y los módulos necesarios para tu servidor MCP.

```rust
use rmcp::{
    handler::server::{router::tool::ToolRouter, wrapper::Parameters},
    model::{ProtocolVersion, ServerCapabilities, ServerConfig},
    schemars, tool, tool_handler, tool_router,
    transport::stdio,
    ServerHandler, ServiceExt,
};
use std::error::Error;
```

El servidor de calculadora será sencillo: podrá sumar dos números. Vamos a crear una estructura que represente la solicitud de la calculadora.

```rust
#[derive(Debug, serde::Deserialize, schemars::JsonSchema)]
pub struct CalculatorRequest {
    pub a: f64,
    pub b: f64,
}
```

A continuación, crea una estructura que represente el servidor de calculadora. Esta estructura contendrá el enrutador de herramientas, que se utiliza para registrar herramientas.

```rust
#[derive(Debug, Clone)]
pub struct Calculator {
    tool_router: ToolRouter<Self>,
}
```

Ahora podemos implementar la estructura `Calculator` para crear una nueva instancia del servidor e implementar el controlador del servidor para proporcionar información sobre este.

```rust
#[tool_router]
impl Calculator {
    pub fn new() -> Self {
        Self {
            tool_router: Self::tool_router(),
        }
    }
}

#[tool_handler(router = self.tool_router)]
impl ServerHandler for Calculator {
    fn get_info(&self) -> ServerConfig {
        ServerConfig::new(ServerCapabilities::builder().enable_tools().build())
            .with_protocol_version(ProtocolVersion::V_2026_07_28)
            .with_instructions("A simple calculator tool")
    }

    fn supported_protocol_versions(&self) -> std::borrow::Cow<'static, [ProtocolVersion]> {
        std::borrow::Cow::Borrowed(&[ProtocolVersion::V_2026_07_28])
    }
}
```

Por último, tenemos que implementar la función principal para iniciar el servidor. Esta función creará una instancia de la estructura `Calculator` y la servirá a través de la entrada/salida estándar.

```rust
#[tokio::main]
async fn main() -> Result<(), Box<dyn Error>> {
    let service = Calculator::new().serve(stdio()).await?;
    service.waiting().await?;
    Ok(())
}
```

El servidor ya está configurado para proporcionar información básica sobre sí mismo. A continuación, añadiremos una herramienta para realizar sumas.

### -5- Añadir una herramienta y un recurso

Añade una herramienta y un recurso incorporando el siguiente código:

#### TypeScript

Dentro de la fábrica, registra una herramienta con un esquema completo y una plantilla de recurso:

```typescript
server.registerTool("add",
  { inputSchema: z.object({ a: z.number(), b: z.number() }) },
  async ({ a, b }) => ({
    content: [{ type: "text", text: String(a + b) }]
  })
);

// Add a dynamic greeting resource
server.registerResource(
  "greeting",
  new ResourceTemplate("greeting://{name}", { list: undefined }),
  { mimeType: "text/plain" },
  async (uri, { name }) => ({
    contents: [{
      uri: uri.href,
      text: `Hello, ${name}!`
    }]
  })
);
```

Los resultados de las herramientas contienen `content`; los resultados de los recursos contienen `contents`. El SDK añade `resultType: "complete"` en el límite de comunicación.

#### Python

```python
# Add an addition tool
@mcp.tool()
def add(a: int, b: int) -> int:
    """Add two numbers"""
    return a + b

# Add a dynamic greeting resource
@mcp.resource("greeting://{name}")
def get_greeting(name: str) -> str:
    """Get a personalized greeting"""
    return f"Hello, {name}!"
```

En el código anterior hemos:

- Definido una herramienta `add` que recibe los parámetros `a` y `b`, ambos números enteros.
- Creado un recurso llamado `greeting` que recibe el parámetro `name`.

#### .NET

Añade esto a tu archivo Program.cs:

```csharp
[McpServerToolType]
public static class CalculatorTool
{
    [McpServerTool, Description("Adds two numbers")]
    public static string Add(int a, int b) => $"Sum {a + b}";
}
```

#### Java

Las herramientas ya se crearon en el paso anterior.

#### Rust

Añade una nueva herramienta dentro del bloque `impl Calculator`:

```rust
#[tool(description = "Adds a and b")]
async fn add(
    &self,
    Parameters(CalculatorRequest { a, b }): Parameters<CalculatorRequest>,
) -> String {
    (a + b).to_string()
}
```

### -6- Código final

Añadamos el último código necesario para que el servidor pueda iniciarse:

#### TypeScript

Sirve la fábrica en lugar de conectar manualmente una conexión heredada. Completa `src/index.ts`:

```typescript
import { McpServer, ResourceTemplate } from "@modelcontextprotocol/server";
import { serveStdio } from "@modelcontextprotocol/server/stdio";
import { z } from "zod";

function createServer(): McpServer {
const server = new McpServer({
  name: "Demo",
  version: "1.0.0"
});

// Add an addition tool
server.registerTool("add",
  { inputSchema: z.object({ a: z.number(), b: z.number() }) },
  async ({ a, b }) => ({
    content: [{ type: "text", text: String(a + b) }]
  })
);

// Add a dynamic greeting resource
server.registerResource(
  "greeting",
  new ResourceTemplate("greeting://{name}", { list: undefined }),
  { mimeType: "text/plain" },
  async (uri, { name }) => ({
    contents: [{
      uri: uri.href,
      text: `Hello, ${name}!`
    }]
  })
);

server.registerPrompt(
  "review-code",
  { argsSchema: z.object({ code: z.string() }) },
  ({ code }) => ({
    messages: [{
      role: "user",
      content: {
        type: "text",
        text: `Please review this code:\n\n${code}`
      }
    }]
  })
);

return server;
}

serveStdio(createServer, { legacy: "reject", onerror: console.error });
```

#### Python

```python
# server.py
from mcp.server import MCPServer

# Create an MCP server
mcp = MCPServer("Demo")


# Add an addition tool
@mcp.tool()
def add(a: int, b: int) -> int:
    """Add two numbers"""
    return a + b

@mcp.tool()
def subtract(a: int, b: int) -> int:
    """Subtract two numbers"""
    return a - b

# Add a dynamic greeting resource
@mcp.resource("greeting://{name}")
def get_greeting(name: str) -> str:
    """Get a personalized greeting"""
    return f"Hello, {name}!"


# Main execution block - this is required to run the server
if __name__ == "__main__":
    mcp.run()
```

#### .NET

Crea un archivo Program.cs con el siguiente contenido:

```csharp
using Microsoft.Extensions.DependencyInjection;
using Microsoft.Extensions.Hosting;
using Microsoft.Extensions.Logging;
using ModelContextProtocol.Server;
using System.ComponentModel;

var builder = Host.CreateApplicationBuilder(args);
builder.Logging.AddConsole(consoleLogOptions =>
{
    // Configure all logs to go to stderr
    consoleLogOptions.LogToStandardErrorThreshold = LogLevel.Trace;
});

builder.Services
    .AddMcpServer()
    .WithStdioServerTransport()
    .WithToolsFromAssembly();
await builder.Build().RunAsync();

[McpServerToolType]
public static class CalculatorTool
{
    [McpServerTool, Description("Adds two numbers")]
    public static string Add(int a, int b) => $"Sum {a + b}";
}
```

#### Java

La clase principal completa de tu aplicación debería tener este aspecto:

```java
// McpServerApplication.java
package com.microsoft.mcp.sample.server;

import org.springframework.ai.tool.ToolCallbackProvider;
import org.springframework.ai.tool.method.MethodToolCallbackProvider;
import org.springframework.boot.SpringApplication;
import org.springframework.boot.autoconfigure.SpringBootApplication;
import org.springframework.context.annotation.Bean;
import com.microsoft.mcp.sample.server.service.CalculatorService;

@SpringBootApplication
public class McpServerApplication {

    public static void main(String[] args) {
        SpringApplication.run(McpServerApplication.class, args);
    }
    
    @Bean
    public ToolCallbackProvider calculatorTools(CalculatorService calculator) {
        return MethodToolCallbackProvider.builder().toolObjects(calculator).build();
    }
}
```

#### Rust

El código final del servidor Rust debería tener este aspecto:

```rust
use rmcp::{
    ServerHandler, ServiceExt,
    handler::server::{router::tool::ToolRouter, wrapper::Parameters},
    model::{ProtocolVersion, ServerCapabilities, ServerConfig},
    schemars, tool, tool_handler, tool_router,
    transport::stdio,
};
use std::error::Error;

#[derive(Debug, Clone)]
pub struct Calculator {
    tool_router: ToolRouter<Self>,
}

#[derive(Debug, serde::Deserialize, schemars::JsonSchema)]
pub struct CalculatorRequest {
    pub a: f64,
    pub b: f64,
}

impl Default for Calculator {
    fn default() -> Self {
        Self::new()
    }
}

#[tool_router]
impl Calculator {
    pub fn new() -> Self {
        Self {
            tool_router: Self::tool_router(),
        }
    }

    #[tool(description = "Adds a and b")]
    async fn add(
        &self,
        Parameters(CalculatorRequest { a, b }): Parameters<CalculatorRequest>,
    ) -> String {
        (a + b).to_string()
    }
}

#[tool_handler(router = self.tool_router)]
impl ServerHandler for Calculator {
    fn get_info(&self) -> ServerConfig {
        ServerConfig::new(ServerCapabilities::builder().enable_tools().build())
            .with_protocol_version(ProtocolVersion::V_2026_07_28)
            .with_instructions("A simple calculator tool")
    }

    fn supported_protocol_versions(&self) -> std::borrow::Cow<'static, [ProtocolVersion]> {
        std::borrow::Cow::Borrowed(&[ProtocolVersion::V_2026_07_28])
    }
}

#[tokio::main]
async fn main() -> Result<(), Box<dyn Error>> {
    let service = Calculator::new().serve(stdio()).await?;
    service.waiting().await?;
    Ok(())
}
```

### -7- Probar el servidor

Inicia el servidor con el siguiente comando:

#### TypeScript

Compila antes de conectar un cliente:

```sh
npm run build
```

`npm start` espera mensajes JSON-RPC en stdin. Normalmente, el cliente o Inspector inicia este proceso.

#### Python

```sh
mcp run server.py
```

El servidor espera a un cliente a través de stdio. Deténlo con Ctrl+C antes de iniciar
Inspector, que inicia su propio proceso de servidor.

#### .NET

Desde el directorio del proyecto:

```sh
dotnet run
```

#### Java

```bash
./mvnw clean install -DskipTests
java -jar target/calculator-server-0.0.1-SNAPSHOT.jar
```

#### Rust

Ejecuta los siguientes comandos para dar formato al servidor y ejecutarlo:

```sh
cargo fmt
cargo run
```

### -8- Ejecutar con Inspector

Inspector es una excelente herramienta que puede iniciar tu servidor y te permite interactuar con él para comprobar que funciona. Vamos a iniciarlo:

> [!NOTE]
> puede que el campo "command" se vea diferente, ya que contiene el comando para ejecutar un servidor con tu entorno de ejecución específico/

#### TypeScript

Ejecuta Inspector 2.17.0 con la detección moderna habilitada:

```sh
npx @modelcontextprotocol/inspector@2.17.0 --cli node build/index.js --protocol-era modern --method tools/list
```

Selecciona también la era del protocolo **modern** en la interfaz de Inspector. Un cliente debe fijar `2026-07-28`; el cliente SDK usa legacy de forma predeterminada.

#### Python

Desde el directorio que contiene `server.py`, inicia la versión fijada de Inspector:

```sh
npx @modelcontextprotocol/inspector@2.17.0 mcp run server.py
```

Si utilizas una herramienta o un IDE que te permite configurar comandos y argumentos para ejecutar scripts,
asegúrate de establecer `python` en el campo `Command` y `server.py` como `Arguments`. Esto garantiza que el script se ejecute correctamente.

#### .NET

Desde el directorio del proyecto:

```sh
npx @modelcontextprotocol/inspector@2.17.0 dotnet run
```

#### Java

Asegúrate de que el servidor de calculadora esté en ejecución y, después, inicia Inspector:

```cmd
npx @modelcontextprotocol/inspector@2.17.0
```

En la interfaz web de Inspector:

1. Selecciona "Streamable HTTP" como tipo de transporte
2. Establece la URL en: `http://127.0.0.1:8080/mcp`
3. Haz clic en "Connect"

La siguiente captura de pantalla antigua de Inspector 0.10.2 muestra el resultado de una herramienta. Muestra
el transporte HTTP+SSE obsoleto, no la configuración actual de Java anterior.

![Inspector 0.10.2 mostrando un resultado de división a través del transporte HTTP+SSE heredado.](../../../../translated_images/es/tool.163d33e3ee307e20.webp)

A continuación, interactúa con el servidor.

Las dos capturas de pantalla siguientes muestran Inspector 0.8.0 con otro servidor stdio.
Solo ilustran el estado de la conexión, no la configuración de Java ni el diseño
actual de Inspector.

![Inspector 0.8.0 mostrando un servidor stdio desconectado y un botón Connect.](../../../../translated_images/es/connect.141db0b2bd05f096.webp)

1. Conéctate al servidor. La captura antigua de abajo muestra el indicador verde
   **Connected**.

   ![Inspector 0.8.0 mostrando un servidor stdio conectado y un indicador verde Connected.](../../../../translated_images/es/connected.73d1e042c24075d3.webp)

1. Selecciona **Tools**, muestra la lista de herramientas, selecciona `add` y rellena los valores de los parámetros.

   La captura antigua de stdio de abajo muestra un resultado `add`:

   ![Inspector 0.8.0 mostrando las entradas 7 y 9 de add y el resultado 16.](../../../../translated_images/es/ran-tool.a5a6ee878c1369ec.webp)

¡Enhorabuena, has logrado crear y ejecutar tu primer servidor!

#### Rust

Para ejecutar el servidor Rust con la CLI de MCP Inspector, usa el siguiente comando:

```sh
npx @modelcontextprotocol/inspector@2.17.0 --cli cargo run --protocol-era modern --method tools/call --tool-name add --tool-arg a=1 b=2
```

### SDK oficiales

MCP ofrece SDK oficiales para varios lenguajes:

- [SDK de C#](https://github.com/modelcontextprotocol/csharp-sdk) - Mantenido en colaboración con Microsoft
- [SDK de Java](https://github.com/modelcontextprotocol/java-sdk) - Mantenido en colaboración con Spring AI
- [SDK de TypeScript](https://github.com/modelcontextprotocol/typescript-sdk) - La implementación oficial de TypeScript
- [SDK de Python](https://github.com/modelcontextprotocol/python-sdk) - La implementación oficial de Python
- [SDK de Kotlin](https://github.com/modelcontextprotocol/kotlin-sdk) - La implementación oficial de Kotlin
- [SDK de Swift](https://github.com/modelcontextprotocol/swift-sdk) - Mantenido en colaboración con Loopwork AI
- [SDK de Rust](https://github.com/modelcontextprotocol/rust-sdk) - La implementación oficial de Rust

## Ideas clave

- Configurar un entorno de desarrollo MCP es sencillo con SDK específicos para cada lenguaje
- Crear servidores MCP implica crear y registrar herramientas con esquemas claros
- Las pruebas y la depuración son esenciales para que las implementaciones MCP sean fiables

## Comprueba lo que sabes

¿Qué ocurre cuando un cliente llama a una herramienta del servidor? El servidor ejecuta el
controlador de la herramienta y devuelve el resultado al cliente. Un controlador seguro debe validar
sus entradas.

## Ejemplos

- [Calculadora de Java](../samples/java/calculator/README.md)
- [Calculadora de .NET](../../../../03-GettingStarted/samples/csharp)
- [Calculadora de JavaScript](../samples/javascript/README.md)
- [Calculadora de TypeScript](../samples/typescript/README.md)
- [Calculadora de Python](../../../../03-GettingStarted/samples/python)
- [Calculadora de Rust](../../../../03-GettingStarted/samples/rust)

## Tarea

Crea un servidor MCP sencillo con una herramienta de tu elección:

1. Implementa la herramienta en el lenguaje que prefieras (.NET, Java, Python, TypeScript o Rust).
2. Define los parámetros de entrada y los valores de retorno.
3. Ejecuta la herramienta Inspector para asegurarte de que el servidor funciona según lo previsto.
4. Prueba la implementación con varias entradas.

## Solución

[Solución](./solution/README.md)

## Recursos adicionales

- [Crear agentes con Model Context Protocol en Azure](https://learn.microsoft.com/azure/developer/ai/intro-agents-mcp)

## Qué sigue

Siguiente: [Primeros pasos con clientes MCP](../02-client/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Descargo de responsabilidad**:
Este documento ha sido traducido utilizando el servicio de traducción automática [Co-op Translator](https://github.com/Azure/co-op-translator). Aunque nos esforzamos por la precisión, tenga en cuenta que las traducciones automatizadas pueden contener errores o inexactitudes. El documento original en su idioma nativo debe considerarse la fuente autorizada. Para información crítica, se recomienda una traducción profesional humana. No somos responsables de cualquier malentendido o interpretación errónea que surja del uso de esta traducción.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->