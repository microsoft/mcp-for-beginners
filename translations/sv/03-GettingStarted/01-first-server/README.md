# Kom igång med MCP

Den här lektionen gäller [MCP-specifikationen 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Nivå:** Nybörjare. **Beräknad tidsåtgång:** 45–90 minuter, exklusive installation.
**Förkunskaper:** [Grundläggande begrepp](../../01-CoreConcepts/README.md) och grundläggande
programmering i det språk du valt.

**Resa:** [Föregående: Grundläggande begrepp](../../01-CoreConcepts/README.md) |
[Nästa: Skapa en klient](../02-client/README.md).

Välkommen till dina första steg med Model Context Protocol (MCP)! Oavsett om du är ny på MCP eller vill fördjupa dina kunskaper går den här guiden igenom de viktigaste stegen för installation och utveckling. Du får se hur MCP möjliggör smidig integration mellan AI-modeller och appar och lär dig snabbt förbereda din miljö för att bygga och testa MCP-drivna lösningar.

> Kort sagt: Om du bygger AI-appar vet du att du kan lägga till verktyg och andra resurser till din LLM (stor språkmodell), så att LLM:n får mer kunskap. Om du däremot placerar verktygen och resurserna på en server kan appens och serverns funktioner användas av vilken klient som helst,/även utan en LLM.

## Översikt

Den här lektionen guidar dig genom att bygga och testa en enkel MCP-server. I
nästa lektion introduceras en klient som ansluter till den.

Model Context Protocol (MCP) är ett öppet protokoll som standardiserar hur appar tillhandahåller kontext till LLM:er. Tänk på MCP som en USB-C-port för AI-appar – det ger ett standardiserat sätt att ansluta AI-modeller till olika datakällor och verktyg.

## Lärandemål

När lektionen är slut kan du:

- Konfigurera utvecklingsmiljöer för MCP i C#, Java, Python, TypeScript och Rust
- Bygga en lokal MCP-server med språkspecifika verktyg och resurser
- Testa servern och felsöka vanliga installationsproblem

## Konfigurera din MCP-miljö

Innan du börjar arbeta med MCP är det viktigt att förbereda utvecklingsmiljön och förstå det grundläggande arbetsflödet. Det här avsnittet guidar dig genom de första konfigurationsstegen så att du får en smidig start med MCP.

### Förkunskaper

Se till att du har följande innan du börjar utveckla med MCP:

- **Utvecklingsmiljö**: För det språk du valt (C#, Java, Python, TypeScript eller Rust)
- **IDE/Redigerare**: Visual Studio, Visual Studio Code, IntelliJ, Eclipse, PyCharm eller valfri modern kodredigerare
- **Pakethanterare**: NuGet, Maven/Gradle, pip, npm/yarn eller Cargo
- **API-nycklar**: Behövs inte för den lokala servern. Exempel som anropar en AI-
  tjänst kan kräva en nyckel; checka aldrig in den i källkodshanteringen.

## Grundläggande MCP-serverstruktur

En MCP-server innehåller vanligtvis:

- **Serverkonfiguration**: Konfigurera port, autentisering och andra inställningar
- **Resurser**: Data och kontext som görs tillgängliga för LLM:er
- **Verktyg**: Funktioner som modeller kan anropa
- **Promptar**: Mallar för att generera eller strukturera text

I övningen skapar du en server, registrerar ett verktyg och startar den för att
hantera förfrågningar. TypeScript-exemplet registrerar också en hälsningsresurs
och en prompt för kodgranskning.

### Så här ser en förfrågan och ett svar ut

SDK:t bygger JSON-RPC-kuvertet åt dig, men det är bra att känna igen det
när du läser loggar eller spårningar i Inspector. Här är en `tools/call` förfrågan för
`add` verktyget du ska bygga, följt av resultatet. Strukturen motsvarar
kursens [gemensamma trådavskrift](../../../../03-GettingStarted/17-stateless-core/wire-transcript.json).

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

| Fält | Vad det betyder |
| --- | --- |
| `jsonrpc`, `id` | JSON-RPC 2.0-inramning. Svaret upprepar förfrågans `id` så att klienten kan matcha dem. Ett nytt försök använder ett nytt `id`. |
| `method`, `params.name`, `params.arguments` | Åtgärd: anropa `add` verktyget med dessa argument. |
| `_meta` › `protocolVersion` | Obligatoriskt i varje förfrågan. Servern svarar `-32022` om den inte stöder versionen. |
| `_meta` › `clientCapabilities` | Obligatoriskt i varje förfrågan, även när det är tomt. Servrar FÅR INTE härleda funktioner från tidigare förfrågningar. |
| `_meta` › `clientInfo` | Valfritt. Klienter BÖR skicka det. Det rapporteras av klienten själv och verifieras inte, så servrar BÖR INTE använda det för säkerhetsbeslut. Autentiseringsuppgifter skickas i transporten, till exempel i HTTP- `Authorization` huvudet, aldrig här. |
| `result.resultType` | Obligatoriskt i resultat från och med 2026-07-28. `complete` betyder att detta är det slutgiltiga svaret. |
| `result.content` | Verktygets utdata. Ett misslyckat verktygsanrop är fortfarande ett resultat, med `isError: true`. |
| `result._meta` › `serverInfo` | Valfritt. Servrar BÖR skicka det; det rapporteras av servern själv, precis som `clientInfo`. |

Det finns ingen `initialize` handskakning före den här förfrågan och inget sessions-ID: varje
förfrågan innehåller sin egen version och sina egna funktioner. Via HTTP speglas samma värden
även i `Mcp-Method`, `Mcp-Name`, och `MCP-Protocol-Version`
-huvudena, som du får bekanta dig med i [HTTP-strömning](../06-http-streaming/README.md).
Se
[Allmänna fält: `_meta`](https://modelcontextprotocol.io/specification/2026-07-28/basic#_meta).

## Testning och felsökning

Innan du börjar testa MCP-servern är det viktigt att förstå vilka verktyg som finns och vilka metoder som fungerar bäst vid felsökning. Effektiv testning säkerställer att servern beter sig som förväntat och hjälper dig att snabbt identifiera och lösa problem. I följande avsnitt beskrivs rekommenderade metoder för att verifiera MCP-implementeringen.

MCP tillhandahåller verktyg som hjälper dig att testa och felsöka servrar:

- **Inspector-verktyget**, med det här grafiska gränssnittet kan du ansluta till servern och testa verktyg, promptar och resurser.
- **curl**, du kan också ansluta till servern med ett kommandoradsverktyg som curl eller andra klienter som kan skapa och köra HTTP-anrop.

### Använda MCP Inspector

Den [MCP Inspector](https://github.com/modelcontextprotocol/inspector) är ett visuellt testverktyg som hjälper dig att:

1. **Identifiera serverfunktioner**: Automatiskt hitta tillgängliga resurser, verktyg och promptar
2. **Testa verktygskörning**: Prova olika parametrar och se svar i realtid
3. **Visa servermetadata**: Granska serverinformation, scheman och konfigurationer

```bash
# ex TypeScript, installing and running MCP Inspector
npx @modelcontextprotocol/inspector@2.18.0 node build/index.js
```

Kör detta från den byggda [TypeScript-lösningen](./solution/typescript/README.md).
Välj den moderna protokolleran i Inspector, anslut sedan till servern och
lista dess verktyg. Om version 2.18.0 inte finns i ditt npm-register kan du läsa
om [Inspector-lektionen](../13-mcp-inspector/README.md#installation) för
alternativet med den officiella versionen.

Den här äldre skärmbilden av Inspector 0.8.0 visar en ansluten stdio-server:
den gröna **Ansluten** indikatorn visas. Layouten och flikarna är inte en
referens för Inspector 2.18.0.

![Inspector 0.8.0 som visar en ansluten stdio-server och en grön Ansluten-indikator.](../../../../translated_images/sv/connected.73d1e042c24075d3.webp)

## Vanliga installationsproblem och lösningar

| Problem | Möjlig lösning |
|-------|-------------------|
| Anslutningen nekades | Kontrollera att servern körs och att porten är korrekt |
| Fel vid verktygskörning | Granska parametervalidering och felhantering |
| Autentiseringsfel | Verifiera API-nycklar och behörigheter |
| Fel vid schemavalidering | Se till att parametrarna överensstämmer med det definierade schemat |
| Servern startar inte | Kontrollera om det finns portkonflikter eller saknade beroenden |
| CORS-fel | Konfigurera lämpliga CORS-huvuden för förfrågningar mellan olika ursprung |
| Autentiseringsproblem | Verifiera tokenens giltighet och behörigheter |

## Lokal utveckling

Vid lokal utveckling kan en klient starta en server som en underprocess och
utbyta meddelanden via standard in och ut (stdio).
[TypeScript-lösningen](./solution/typescript/README.md) förklarar hur du bygger
och kör den. Den väntar på MCP-meddelanden på stdin och öppnar ingen HTTP-port;
försök inte ansluta till den med en webbläsar-URL.

## Bygga din första MCP-server

Vi har gått igenom [grundläggande begrepp](../../01-CoreConcepts/README.md) i en tidigare lektion; nu är det dags att omsätta kunskaperna i praktiken.

### Vad en server kan göra

Innan vi börjar skriva kod kan vi påminna oss om vad en server kan göra:

En MCP-server kan till exempel:

- Komma åt lokala filer och databaser
- Ansluta till fjärr-API:er
- Utföra beräkningar
- Integrera med andra verktyg och tjänster
- Tillhandahålla ett användargränssnitt för interaktion

Nu vet vi vad vi kan göra med den, så låt oss börja koda.

## Övning: Skapa en server

Välj ett språk och följ avsnittet för det språket i varje steg. Så här skapar du en server:

- Installera MCP SDK.
- Skapa ett projekt och konfigurera projektstrukturen.
- Skriv serverkoden.
- Testa servern.

### -1- Skapa projekt

#### TypeScript

Använd den incheckade [TypeScript-lösningen](solution/typescript/README.md), eller skapa ett nytt ES-modulprojekt:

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

Skapa ett Spring Boot-projekt för Java:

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

Packa upp zip-filen:

```bash
unzip calculator-server.zip -d calculator-server
cd calculator-server
```

Lägg till följande fullständiga konfiguration i filen *pom.xml* :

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

Det incheckade exemplet använder Spring Boot 4.1.2, Spring AI 2.1.0, MCP Java SDK
2.2.0 och Java 25. Inga snapshot- eller milestone-arkiv behövs.

Välj det fristående moderna protokollet, som körs på `/mcp`, i
*src/main/resources/application.properties*. Förlita dig inte på en standardtransport
och ersätt den inte med det äldre sessionsbaserade Streamable HTTP-läget:

```properties
spring.application.name=calculator-server
server.address=127.0.0.1

# Serve MCP over the Streamable HTTP transport at http://localhost:8080/mcp
spring.ai.mcp.server.name=calculator-server
spring.ai.mcp.server.version=1.0.0
spring.ai.mcp.server.protocol=MODERN
```

För den lokala HTTP-servern kopierar du den incheckade filen
[`TransportSecurityConfig.java`](../../../../03-GettingStarted/01-first-server/solution/java/src/main/java/com/microsoft/mcp/sample/server/config/TransportSecurityConfig.java)
till samma paketväg i projektet. Den validerar Host- och Origin-huvuden
för loopback-åtkomst. Servern är ett lokalt exempel, inte en säker
fjärrdriftsättning.

#### Rust

```sh
mkdir calculator-server
cd calculator-server
cargo init
```

### -2- Lägg till beroenden

Nu när du har skapat projektet är det dags att lägga till beroenden:

#### TypeScript

Använd Node.js 26.14.0 LTS. Installera det uppdelade SDK:t, inte det äldre monolitiska paketet:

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

På macOS eller Linux aktiverar du miljön med `source venv/bin/activate`
i stället.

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

### -3- Skapa projektfiler

#### TypeScript

Paketet med [lösningen](../../../../03-GettingStarted/01-first-server/solution/typescript/package.json) innehåller en reproducerbar låsfil och byggskript. Använd dess `tsconfig.json`, skapa `src/index.ts`och bygg med `npm run build`.

#### Python

Skapa en fil med namnet *server.py* i redigeraren.

#### .NET

Installera de NuGet-paket som krävs (den här lektionen använder .NET 10 SDK):

```sh
dotnet add package ModelContextProtocol --version 2.4.1
dotnet add package Microsoft.Extensions.Hosting --version 10.0.15
```

#### Java

För Java Spring Boot-projekt skapas projektstrukturen automatiskt.

#### Rust

För Rust skapas en *src/main.rs* fil som standard när du kör `cargo init`. Öppna filen och ta bort standardkoden.

### -4- Skapa serverkod

#### TypeScript

Importera den moderna servern och startfunktionen för servern. Lägg registreringarna i en fabrik; startfunktionen lägger till identifiering, metadata per förfrågan och resultatfält i trådformatet.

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

För Java skapar du serverns grundkomponenter. Ändra först programmets huvudklass:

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

Skapa kalkylatortjänsten *src/main/java/com/microsoft/mcp/sample/server/service/CalculatorService.java*:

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
<summary>Valfria diagnostikkomponenter för Java</summary>

Dessa tillägg säkrar inte servern
för produktion; fjärrdriftsättning kräver ytterligare skyddsåtgärder.

Skapa en startkonfiguration *src/main/java/com/microsoft/mcp/sample/server/config/StartupConfig.java*:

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

Skapa en hälsokontrollerare *src/main/java/com/microsoft/mcp/sample/server/controller/HealthController.java*:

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

Skapa en undantagshanterare *src/main/java/com/microsoft/mcp/sample/server/exception/GlobalExceptionHandler.java*:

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

Skapa en anpassad banderoll *src/main/resources/banner.txt*:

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

Lägg till följande kod högst upp i filen *src/main.rs* . Den importerar de bibliotek och moduler som behövs för MCP-servern.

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

Kalkylatorservern blir enkel och kan addera två tal. Vi skapar en struct som representerar kalkylatorns begäran.

```rust
#[derive(Debug, serde::Deserialize, schemars::JsonSchema)]
pub struct CalculatorRequest {
    pub a: f64,
    pub b: f64,
}
```

Skapa sedan en struct som representerar kalkylatorservern. Den här structen innehåller verktygsroutern, som används för att registrera verktyg.

```rust
#[derive(Debug, Clone)]
pub struct Calculator {
    tool_router: ToolRouter<Self>,
}
```

Nu kan vi implementera `Calculator` -structen för att skapa en ny instans av servern och implementera serverhanteraren, som tillhandahåller information om servern.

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

Slutligen behöver vi implementera huvudfunktionen för att starta servern. Funktionen skapar en instans av `Calculator` -structen och hanterar den via standard in-/utdata.

```rust
#[tokio::main]
async fn main() -> Result<(), Box<dyn Error>> {
    let service = Calculator::new().serve(stdio()).await?;
    service.waiting().await?;
    Ok(())
}
```

Servern är nu konfigurerad för att tillhandahålla grundläggande information om sig själv. Nu lägger vi till ett verktyg för addition.

### -5- Lägga till ett verktyg och en resurs

Lägg till ett verktyg och en resurs genom att lägga till följande kod:

#### TypeScript

Registrera ett verktyg med ett fullständigt schema och en resursmall i fabriken:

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

Verktygsresultat innehåller `content`; resursresultat innehåller `contents`. SDK:t lägger till `resultType: "complete"` vid trådgränsen.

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

I den föregående koden har vi:

- Definierat ett verktyg `add` som tar parametrar `a` och `b`, båda heltal.
- Skapat en resurs med namnet `greeting` som tar parametern `name`.

#### .NET

Lägg till detta i filen Program.cs:

```csharp
[McpServerToolType]
public static class CalculatorTool
{
    [McpServerTool, Description("Adds two numbers")]
    public static string Add(int a, int b) => $"Sum {a + b}";
}
```

#### Java

Verktygen har redan skapats i föregående steg.

#### Rust

Lägg till ett nytt verktyg i `impl Calculator` -blocket:

```rust
#[tool(description = "Adds a and b")]
async fn add(
    &self,
    Parameters(CalculatorRequest { a, b }): Parameters<CalculatorRequest>,
) -> String {
    (a + b).to_string()
}
```

### -6- Slutlig kod

Vi lägger till den sista koden som behövs för att starta servern:

#### TypeScript

Hantera fabriken i stället för att koppla in en äldre anslutning manuellt. Slutför `src/index.ts`:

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

Skapa en fil med namnet Program.cs och med följande innehåll:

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

Hela huvudprogramklassen bör se ut så här:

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

Den slutliga koden för Rust-servern bör se ut så här:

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

### -7- Testa servern

Starta servern med följande kommando:

#### TypeScript

Bygg projektet innan du ansluter en klient:

```sh
npm run build
```

`npm start` väntar på JSON-RPC via stdin. Klienten eller Inspector startar vanligtvis själv den här processen.

#### Python

```sh
mcp run server.py
```

Servern väntar på en klient via stdio. Stoppa den med Ctrl+C innan du startar
Inspector, som startar en egen serverprocess.

#### .NET

Från projektkatalogen:

```sh
dotnet run
```

#### Java

```bash
./mvnw clean install -DskipTests
java -jar target/calculator-server-0.0.1-SNAPSHOT.jar
```

#### Rust

Kör följande kommandon för att formatera och köra servern:

```sh
cargo fmt
cargo run
```

### -8- Köra med Inspector

Inspector är ett utmärkt verktyg som kan starta servern och låta dig interagera med den så att du kan testa att den fungerar. Nu startar vi den:

> [!NOTE]
> det kan se annorlunda ut i fältet ”command”, eftersom det innehåller kommandot för att köra en server med just din körmiljö/

#### TypeScript

Kör Inspector 2.18.0 med modern upptäckt aktiverad:

```sh
npx @modelcontextprotocol/inspector@2.18.0 --cli node build/index.js --protocol-era modern --method tools/list
```

Välj protokollgenerationen **modern** även i Inspector-gränssnittet. En klient måste ange `2026-07-28`; klientens SDK använder äldre som standard.

#### Python

Starta den angivna Inspector-versionen från katalogen som innehåller `server.py`:

```sh
npx @modelcontextprotocol/inspector@2.18.0 mcp run server.py
```

Om du använder ett verktyg eller en IDE där du kan konfigurera kommandon och argument för att köra skript, 
ser du till att ange `python` i fältet `Command` och `server.py` som `Arguments`. Då körs skriptet korrekt.

#### .NET

Från projektkatalogen:

```sh
npx @modelcontextprotocol/inspector@2.18.0 dotnet run
```

#### Java

Se till att kalkylatorservern körs och starta sedan Inspector:

```cmd
npx @modelcontextprotocol/inspector@2.18.0
```

I Inspectors webbgränssnitt:

1. Välj ”Streamable HTTP” som transporttyp
2. Ange URL:en: `http://127.0.0.1:8080/mcp`
3. Klicka på ”Connect”

Följande äldre skärmbild från Inspector 0.10.2 visar ett verktygsresultat. Den
visar den utfasade HTTP+SSE-transporten, inte den aktuella Java-konfigurationen ovan.

![Inspector 0.10.2 visar ett divisionsresultat via äldre HTTP+SSE.](../../../../translated_images/sv/tool.163d33e3ee307e20.webp)

Interagera sedan med servern.

De följande två skärmbilderna visar Inspector 0.8.0 med en annan stdio-server.
De visar endast anslutningsstatus, inte Java-konfigurationen eller den
aktuella Inspector-layouten.

![Inspector 0.8.0 visar en frånkopplad stdio-server och en Connect-knapp.](../../../../translated_images/sv/connect.141db0b2bd05f096.webp)

1. Anslut till servern. Den äldre skärmbilden nedan visar den gröna
   **Ansluten** indikatorn.

   ![Inspector 0.8.0 visar en ansluten stdio-server och en grön Ansluten-indikator.](../../../../translated_images/sv/connected.73d1e042c24075d3.webp)

1. Välj **Verktyg**, för att visa verktygen, välj `add`och fyll i parametervärdena.

   Den äldre stdio-skärmbilden nedan visar ett `add` resultat:

   ![Inspector 0.8.0 visar indata 7 och 9 för addition och resultatet 16.](../../../../translated_images/sv/ran-tool.a5a6ee878c1369ec.webp)

Grattis, du har skapat och kört din första server!

#### Rust

Kör Rust-servern med MCP Inspector CLI genom att använda följande kommando:

```sh
npx @modelcontextprotocol/inspector@2.18.0 --cli cargo run --protocol-era modern --method tools/call --tool-name add --tool-arg a=1 b=2
```

### Officiella SDK:er

MCP tillhandahåller officiella SDK:er för flera språk:

- [C# SDK](https://github.com/modelcontextprotocol/csharp-sdk) – Underhålls i samarbete med Microsoft
- [Java-SDK](https://github.com/modelcontextprotocol/java-sdk) – Underhålls i samarbete med Spring AI
- [TypeScript-SDK](https://github.com/modelcontextprotocol/typescript-sdk) – Den officiella TypeScript-implementeringen
- [Python-SDK](https://github.com/modelcontextprotocol/python-sdk) – Den officiella Python-implementeringen
- [Kotlin-SDK](https://github.com/modelcontextprotocol/kotlin-sdk) – Den officiella Kotlin-implementeringen
- [Swift-SDK](https://github.com/modelcontextprotocol/swift-sdk) – Underhålls i samarbete med Loopwork AI
- [Rust-SDK](https://github.com/modelcontextprotocol/rust-sdk) – Den officiella Rust-implementeringen

## Viktiga punkter

- Det är enkelt att konfigurera en utvecklingsmiljö för MCP med språkspecifika SDK:er
- MCP-servrar byggs genom att skapa och registrera verktyg med tydliga scheman
- Testning och felsökning är avgörande för tillförlitliga MCP-implementationer

## Kontrollera att du har förstått

Vad händer när en klient anropar ett serververktyg? Servern kör verktygets
hanterare och returnerar resultatet till klienten. En säker hanterare måste validera
indata.

## Exempel

- [Java-kalkylator](../samples/java/calculator/README.md)
- [.NET-kalkylator](../../../../03-GettingStarted/samples/csharp)
- [JavaScript-kalkylator](../samples/javascript/README.md)
- [TypeScript-kalkylator](../samples/typescript/README.md)
- [Python-kalkylator](../../../../03-GettingStarted/samples/python)
- [Rust-kalkylator](../../../../03-GettingStarted/samples/rust)

## Uppgift

Skapa en enkel MCP-server med ett valfritt verktyg:

1. Implementera verktyget i det språk du föredrar (.NET, Java, Python, TypeScript eller Rust).
2. Definiera indataparametrar och returvärden.
3. Kör Inspector-verktyget för att kontrollera att servern fungerar som avsett.
4. Testa implementeringen med olika indata.

## Lösning

[Lösning](./solution/README.md)

## Ytterligare resurser

- [Bygg agenter med Model Context Protocol på Azure](https://learn.microsoft.com/azure/developer/ai/intro-agents-mcp)

## Nästa steg

Nästa: [Kom igång med MCP-klienter](../02-client/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfriskrivning**:
Detta dokument har översatts med hjälp av AI-översättningstjänsten [Co-op Translator](https://github.com/Azure/co-op-translator). Även om vi strävar efter noggrannhet, var vänlig notera att automatiska översättningar kan innehålla fel eller brister. Det ursprungliga dokumentet på dess modersmål bör betraktas som den auktoritativa källan. För kritisk information rekommenderas professionell mänsklig översättning. Vi ansvarar inte för några missförstånd eller feltolkningar som uppstår till följd av användningen av denna översättning.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->