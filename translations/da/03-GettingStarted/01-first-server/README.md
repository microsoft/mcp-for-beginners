# Kom godt i gang med MCP

Denne lektion tager udgangspunkt i [MCP-specifikationen 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Niveau:** Begynder. **Estimeret tidsforbrug:** 45–90 minutter, eksklusive opsætning.
**Forudsætning:** [Grundlæggende begreber](../../01-CoreConcepts/README.md) og grundlæggende
programmering i det valgte sprog.

**Forløb:** [Forrige: Grundlæggende begreber](../../01-CoreConcepts/README.md) |
[Næste: Opret en klient](../02-client/README.md).

Velkommen til dine første skridt med Model Context Protocol (MCP)! Uanset om du er ny inden for MCP eller ønsker at udvide din forståelse, guider denne vejledning dig gennem den grundlæggende opsætning og udviklingsproces. Du vil opdage, hvordan MCP muliggør problemfri integration mellem AI-modeller og applikationer, og lære, hvordan du hurtigt gør dit miljø klar til at bygge og teste MCP-drevne løsninger.

> Kort fortalt: Hvis du bygger AI-apps, ved du, at du kan føje værktøjer og andre ressourcer til din LLM (stor sprogmodel)for at gøre LLM'en mere vidende. Men hvis du placerer disse værktøjer og ressourcer på en server, kan enhver klient bruge appens og serverens funktioner/uden en LLM.

## Oversigt

Denne lektion guider dig gennem opbygning og test af en grundlæggende MCP-server. Den
næste lektion introducerer en klient, der opretter forbindelse til den.

Model Context Protocol (MCP) er en åben protokol, der standardiserer, hvordan applikationer leverer kontekst til LLM'er. Tænk på MCP som en USB-C-port til AI-applikationer – den giver en standardiseret måde at forbinde AI-modeller med forskellige datakilder og værktøjer på.

## Læringsmål

Når du er færdig med denne lektion, kan du:

- Konfigurere udviklingsmiljøer til MCP i C#, Java, Python, TypeScript og Rust
- Bygge en lokal MCP-server med sprogspecifikke værktøjer og ressourcer
- Teste serveren og fejlfinde almindelige problemer med opsætningen

## Konfiguration af dit MCP-miljø

Før du begynder at arbejde med MCP, er det vigtigt at klargøre dit udviklingsmiljø og forstå den grundlæggende arbejdsgang. Dette afsnit guider dig gennem de indledende konfigurationstrin, så du får en god start med MCP.

### Forudsætninger

Før du går i gang med MCP-udvikling, skal du sikre dig, at du har:

- **Udviklingsmiljø**: Til det valgte sprog (C#, Java, Python, TypeScript eller Rust)
- **IDE/Editor**: Visual Studio, Visual Studio Code, IntelliJ, Eclipse, PyCharm eller en anden moderne kodeeditor
- **Pakkehåndteringer**: NuGet, Maven/Gradle, pip, npm/yarn eller Cargo
- **API-nøgler**: Ikke nødvendigt til den lokale server. Eksempler, der kalder en AI
  tjeneste, kræver muligvis en nøgle; læg den aldrig i versionsstyringen.

## Grundlæggende MCP-serverstruktur

En MCP-server indeholder typisk:

- **Serverkonfiguration**: Konfiguration af port, godkendelse og andre indstillinger
- **Ressourcer**: Data og kontekst, der stilles til rådighed for LLM'er
- **Værktøjer**: Funktionalitet, som modeller kan aktivere
- **Prompter**: Skabeloner til generering eller strukturering af tekst

I øvelsen opretter du en server, registrerer et værktøj og starter den for at
håndtere anmodninger. TypeScript-eksemplet registrerer også en hilseressource
og en prompt til kodegennemgang.

### Sådan ser én anmodning og ét svar ud

SDK'et opbygger JSON-RPC-indpakningen for dig, men det er nyttigt at kunne genkende den,
når du læser logfiler eller Inspector-spor. Her er en `tools/call` anmodning om det
`add` værktøj, du skal bygge, efterfulgt af resultatet. Strukturen svarer til
kursets [fælles wire-transskription](../../../../03-GettingStarted/17-stateless-core/wire-transcript.json).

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

| Felt | Betydning |
| --- | --- |
| `jsonrpc`, `id` | JSON-RPC 2.0-indramning. Svaret gentager anmodningens `id` så klienten kan matche dem. En ny kørsel bruger et nyt `id`. |
| `method`, `params.name`, `params.arguments` | Handling: kald `add` værktøjet med disse argumenter. |
| `_meta` › `protocolVersion` | Påkrævet ved hver anmodning. Serveren svarer `-32022` hvis den ikke understøtter versionen. |
| `_meta` › `clientCapabilities` | Påkrævet ved hver anmodning, også når det er tomt. Servere MÅ IKKE udlede funktioner ud fra tidligere anmodninger. |
| `_meta` › `clientInfo` | Valgfrit. Klienter BØR sende det. Det er selvrapporteret og ubekræftet, så servere BØR IKKE bruge det til sikkerhedsbeslutninger. Legitimationsoplysninger sendes i transportlaget, f.eks. i HTTP- `Authorization` headeren, aldrig her. |
| `result.resultType` | Påkrævet i resultater fra 2026-07-28. `complete` betyder, at dette er det endelige svar. |
| `result.content` | Værktøjets output. Et mislykket værktøjskald er stadig et resultat med `isError: true`. |
| `result._meta` › `serverInfo` | Valgfrit. Servere BØR sende det; det er selvrapporteret ligesom `clientInfo`. |

Der er ingen `initialize` håndtryk før denne anmodning og intet sessions-id: hver
anmodning indeholder sin egen version og sine egne funktioner. Over HTTP afspejles de samme værdier
også i `Mcp-Method`, `Mcp-Name`- og `MCP-Protocol-Version`
-headere, som du møder i [HTTP-streaming](../06-http-streaming/README.md).
Se den fulde liste over felter pr. anmodning i
[Generelle felter: `_meta`](https://modelcontextprotocol.io/specification/2026-07-28/basic#_meta).

## Test og fejlfinding

Før du begynder at teste din MCP-server, er det vigtigt at forstå de tilgængelige værktøjer og bedste praksis for fejlfinding. Effektiv test sikrer, at serveren opfører sig som forventet, og hjælper dig med hurtigt at finde og løse problemer. I det følgende afsnit beskrives anbefalede metoder til validering af din MCP-implementering.

MCP stiller værktøjer til rådighed, som hjælper dig med at teste og fejlfinde dine servere:

- **Inspector-værktøj**, denne grafiske grænseflade gør det muligt at oprette forbindelse til serveren og teste værktøjer, prompter og ressourcer.
- **curl**, du kan også oprette forbindelse til serveren med et kommandolinjeværktøj som curl eller andre klienter, der kan oprette og udføre HTTP-anmodninger.

### Brug af MCP Inspector

MCP [Inspector](https://github.com/modelcontextprotocol/inspector) er et visuelt testværktøj, der hjælper dig med at:

1. **Find serverens funktioner**: Registrere tilgængelige ressourcer, værktøjer og prompter automatisk
2. **Teste værktøjskørsel**: Afprøve forskellige parametre og se svar i realtid
3. **Se serverens metadata**: Undersøge serveroplysninger, skemaer og konfigurationer

```bash
# ex TypeScript, installing and running MCP Inspector
npx @modelcontextprotocol/inspector@2.18.0 node build/index.js
```

Kør dette fra den færdigbyggede [TypeScript-løsning](./solution/typescript/README.md).
Vælg den moderne protokolæra i Inspector, opret derefter forbindelse til serveren, og
vis dens værktøjer. Hvis version 2.18.0 ikke er tilgængelig i dit npm-register, kan du se
i [Inspector-lektionen](../13-mcp-inspector/README.md#installation) for
alternativet med den officielle udgivelse.

Dette ældre skærmbillede fra Inspector 0.8.0 viser en tilsluttet stdio-server:
den grønne **Tilsluttet** indikator er synlig. Layoutet og fanerne er ikke en
reference til Inspector 2.18.0.

![Inspector 0.8.0 viser en tilsluttet stdio-server og en grøn Tilsluttet-indikator.](../../../../translated_images/da/connected.73d1e042c24075d3.webp)

## Almindelige problemer med opsætningen og løsninger

| Problem | Mulig løsning |
|-------|-------------------|
| Forbindelsen afvist | Kontrollér, at serveren kører, og at porten er korrekt |
| Fejl ved kørsel af værktøj | Gennemgå parametervalidering og fejlhåndtering |
| Godkendelsesfejl | Kontrollér API-nøgler og tilladelser |
| Fejl ved skemavalidering | Sørg for, at parametrene stemmer overens med det definerede skema |
| Serveren starter ikke | Kontrollér, om der er portkonflikter eller manglende afhængigheder |
| CORS-fejl | Konfigurér de korrekte CORS-headere til anmodninger på tværs af oprindelser |
| Problemer med godkendelse | Kontrollér tokenets gyldighed og tilladelser |

## Lokal udvikling

Ved lokal udvikling kan en klient starte en server som en underproces og
udveksle meddelelser via standard input og output (stdio).
[TypeScript-løsningen](./solution/typescript/README.md) forklarer, hvordan du bygger
og kører den. Den venter på MCP-meddelelser på stdin og åbner ikke en HTTP-port;
forsøg ikke at oprette forbindelse til den med en browser-URL.

## Byg din første MCP-server

Vi har gennemgået [grundlæggende begreber](../../01-CoreConcepts/README.md) i en tidligere lektion; nu er det tid til at bruge den viden i praksis.

### Hvad en server kan gøre

Før vi begynder at skrive kode, lad os lige genopfriske, hvad en server kan gøre:

En MCP-server kan for eksempel:

- Få adgang til lokale filer og databaser
- Oprette forbindelse til eksterne API'er
- Udføre beregninger
- Integrere med andre værktøjer og tjenester
- Tilbyde en brugergrænseflade til interaktion

Godt, nu hvor vi ved, hvad vi kan bruge den til, kan vi begynde at kode.

## Øvelse: Opret en server

Vælg ét sprog, og følg dets afsnit i hvert trin. Sådan opretter du en server:

- Installér MCP SDK'et.
- Opret et projekt, og konfigurer projektstrukturen.
- Skriv serverkoden.
- Test serveren.

### -1- Opret projekt

#### TypeScript

Brug den medfølgende [TypeScript-løsning](solution/typescript/README.md), eller opret et nyt ES-modulprojekt:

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

Opret et Spring Boot-projekt til Java:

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

Udpak zip-filen:

```bash
unzip calculator-server.zip -d calculator-server
cd calculator-server
```

Føj følgende komplette konfiguration til din *pom.xml* fil:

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

Det medfølgende eksempel bruger Spring Boot 4.1.2, Spring AI 2.1.0, MCP Java SDK
2.2.0 og Java 25. Der er ikke brug for snapshot- eller milestone-lagre.

Vælg den selvstændige moderne protokol, der leveres på `/mcp`, i
*src/main/resources/application.properties*. Brug ikke en standardindstilling for transportlaget,
og erstat den ikke med den ældre sessionsbaserede Streamable HTTP-tilstand:

```properties
spring.application.name=calculator-server
server.address=127.0.0.1

# Serve MCP over the Streamable HTTP transport at http://localhost:8080/mcp
spring.ai.mcp.server.name=calculator-server
spring.ai.mcp.server.version=1.0.0
spring.ai.mcp.server.protocol=MODERN
```

Til den lokale HTTP-server skal du kopiere den medfølgende
[`TransportSecurityConfig.java`](../../../../03-GettingStarted/01-first-server/solution/java/src/main/java/com/microsoft/mcp/sample/server/config/TransportSecurityConfig.java)
til den samme pakkesti i dit projekt. Den validerer Host- og Origin-headere
for adgang via loopback. Serveren er et lokalt eksempel, ikke en sikret fjern-
installation.

#### Rust

```sh
mkdir calculator-server
cd calculator-server
cargo init
```

### -2- Tilføj afhængigheder

Nu, hvor du har oprettet dit projekt, kan vi tilføje afhængigheder:

#### TypeScript

Brug Node.js 26.14.0 LTS. Installér den opdelte SDK-pakke, ikke den ældre monolitiske pakke:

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

Aktivér miljøet på macOS eller Linux med `source venv/bin/activate`
i stedet.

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

### -3- Opret projektfiler

#### TypeScript

Pakken med [løsningen](../../../../03-GettingStarted/01-first-server/solution/typescript/package.json) indeholder en reproducerbar lockfil og build-scripts. Brug dens `tsconfig.json`, opret `src/index.ts`og byg med `npm run build`.

#### Python

Opret en fil med navnet *server.py* i din editor.

#### .NET

Installér de nødvendige NuGet-pakker (denne lektion bruger .NET 10 SDK):

```sh
dotnet add package ModelContextProtocol --version 2.4.1
dotnet add package Microsoft.Extensions.Hosting --version 10.0.15
```

#### Java

I Java Spring Boot-projekter oprettes projektstrukturen automatisk.

#### Rust

For Rust oprettes en *src/main.rs* fil som standard, når du kører `cargo init`. Åbn filen, og slet standardkoden.

### -4- Opret serverkode

#### TypeScript

Importér den moderne server og serveringsindgang. Placér registreringerne i en fabrik; serveringsindgangen tilføjer opdagelse, metadata pr. anmodning og wire-resultatfelter.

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

I Java skal du oprette serverens grundlæggende komponenter. Først skal du ændre programmets hovedklasse:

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

Opret beregningstjenesten *src/main/java/com/microsoft/mcp/sample/server/service/CalculatorService.java*:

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
<summary>Valgfrie Java-diagnosekomponenter</summary>

Disse tilføjelser sikrer ikke serveren
til produktionsbrug; fjerninstallation kræver yderligere kontroller.

Opret en startkonfiguration *src/main/java/com/microsoft/mcp/sample/server/config/StartupConfig.java*:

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

Opret en sundhedskontroller *src/main/java/com/microsoft/mcp/sample/server/controller/HealthController.java*:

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

Opret en undtagelseshåndtering *src/main/java/com/microsoft/mcp/sample/server/exception/GlobalExceptionHandler.java*:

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

Opret et brugerdefineret banner *src/main/resources/banner.txt*:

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

Tilføj følgende kode øverst i *src/main.rs* filen. Dette importerer de nødvendige biblioteker og moduler til din MCP-server.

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

Lommeregner-serveren bliver enkel og kan lægge to tal sammen. Lad os oprette en struct til at repræsentere lommeregneranmodningen.

```rust
#[derive(Debug, serde::Deserialize, schemars::JsonSchema)]
pub struct CalculatorRequest {
    pub a: f64,
    pub b: f64,
}
```

Opret derefter en struct til at repræsentere lommeregner-serveren. Denne struct indeholder værktøjsrouteren, som bruges til at registrere værktøjer.

```rust
#[derive(Debug, Clone)]
pub struct Calculator {
    tool_router: ToolRouter<Self>,
}
```

Nu kan vi implementere `Calculator` structen for at oprette en ny instans af serveren og implementere serverhandleren, der leverer oplysninger om serveren.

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

Til sidst skal vi implementere hovedfunktionen for at starte serveren. Denne funktion opretter en instans af `Calculator` structen og betjener den via standardinput/og standardoutput.

```rust
#[tokio::main]
async fn main() -> Result<(), Box<dyn Error>> {
    let service = Calculator::new().serve(stdio()).await?;
    service.waiting().await?;
    Ok(())
}
```

Serveren er nu konfigureret til at give grundlæggende oplysninger om sig selv. Derefter tilføjer vi et værktøj, der kan udføre addition.

### -5- Tilføjelse af et værktøj og en ressource

Tilføj et værktøj og en ressource ved at tilføje følgende kode:

#### TypeScript

Registrer et værktøj med et fuldstændigt skema og en ressourcesskabelon inde i fabrikken:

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

Værktøjsresultater indeholder `content`; ressource-resultater indeholder `contents`. SDK'et tilføjer `resultType: "complete"` ved protokolgrænsen.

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

I den foregående kode har vi:

- Defineret et værktøj `add` der tager parametrene `a` og `b`, som begge er heltal.
- Oprettet en ressource med navnet `greeting` der tager parameteren `name`.

#### .NET

Tilføj dette til din Program.cs-fil:

```csharp
[McpServerToolType]
public static class CalculatorTool
{
    [McpServerTool, Description("Adds two numbers")]
    public static string Add(int a, int b) => $"Sum {a + b}";
}
```

#### Java

Værktøjerne blev allerede oprettet i det foregående trin.

#### Rust

Tilføj et nyt værktøj inde i `impl Calculator` blokken:

```rust
#[tool(description = "Adds a and b")]
async fn add(
    &self,
    Parameters(CalculatorRequest { a, b }): Parameters<CalculatorRequest>,
) -> String {
    (a + b).to_string()
}
```

### -6- Den endelige kode

Lad os tilføje den sidste kode, vi skal bruge for at starte serveren:

#### TypeScript

Betjen fabrikken i stedet for manuelt at tilslutte en ældre forbindelse. Færdiggør `src/index.ts`:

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

Opret en Program.cs-fil med følgende indhold:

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

Din komplette hovedapplikationsklasse skal se sådan ud:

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

Den endelige kode til Rust-serveren skal se sådan ud:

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

### -7- Test serveren

Start serveren med følgende kommando:

#### TypeScript

Byg projektet, før du opretter forbindelse fra en klient:

```sh
npm run build
```

`npm start` venter på JSON-RPC via stdin. Klienten eller Inspector starter normalt selv denne proces.

#### Python

```sh
mcp run server.py
```

Serveren venter på en klient via stdio. Stop den med Ctrl+C, før du starter
Inspector, som starter sin egen serverproces.

#### .NET

Fra projektmappen:

```sh
dotnet run
```

#### Java

```bash
./mvnw clean install -DskipTests
java -jar target/calculator-server-0.0.1-SNAPSHOT.jar
```

#### Rust

Kør følgende kommandoer for at formatere og køre serveren:

```sh
cargo fmt
cargo run
```

### -8- Kør med Inspector

Inspector er et nyttigt værktøj, der kan starte din server og lade dig interagere med den, så du kan teste, om den fungerer. Lad os starte den:

> [!NOTE]
> det kan se anderledes ud i feltet "command", da det indeholder kommandoen til at køre en server med din specifikke runtime/

#### TypeScript

Kør Inspector 2.18.0 med moderne discovery aktiveret:

```sh
npx @modelcontextprotocol/inspector@2.18.0 --cli node build/index.js --protocol-era modern --method tools/list
```

Vælg protokolgenerationen **modern** også i Inspector-brugerfladen. En klient skal fastlåse `2026-07-28`; SDK-klienten bruger legacy som standard.

#### Python

Start den fastlåste Inspector fra mappen, der indeholder `server.py`:

```sh
npx @modelcontextprotocol/inspector@2.18.0 mcp run server.py
```

Hvis du bruger et værktøj eller en IDE, hvor du kan konfigurere kommandoer og argumenter til at køre scripts, 
skal du sørge for at angive `python` i feltet `Command` og `server.py` som `Arguments`. Dette sikrer, at scriptet kører korrekt.

#### .NET

Fra projektmappen:

```sh
npx @modelcontextprotocol/inspector@2.18.0 dotnet run
```

#### Java

Sørg for, at lommeregner-serveren kører, og start derefter Inspector:

```cmd
npx @modelcontextprotocol/inspector@2.18.0
```

I Inspectors webgrænseflade:

1. Vælg "Streamable HTTP" som transporttype
2. Angiv URL'en: `http://127.0.0.1:8080/mcp`
3. Klik på "Connect"

Følgende ældre skærmbillede fra Inspector 0.10.2 viser et værktøjsresultat. Det
viser den forældede HTTP+SSE-transport, ikke den aktuelle Java-opsætning ovenfor.

![Inspector 0.10.2, der viser et divisionsresultat via ældre HTTP+SSE.](../../../../translated_images/da/tool.163d33e3ee307e20.webp)

Interagér derefter med serveren.

De næste to skærmbilleder viser Inspector 0.8.0 med en anden stdio-server.
De viser kun forbindelsesstatus, ikke Java-konfigurationen eller det
aktuelle Inspector-layout.

![Inspector 0.8.0, der viser en stdio-server uden forbindelse og en Connect-knap.](../../../../translated_images/da/connect.141db0b2bd05f096.webp)

1. Opret forbindelse til serveren. Det ældre skærmbillede nedenfor viser den grønne
   **Connected** indikator.

   ![Inspector 0.8.0, der viser en tilsluttet stdio-server og en grøn Connected-indikator.](../../../../translated_images/da/connected.73d1e042c24075d3.webp)

1. Vælg **Tools**, for at få vist værktøjerne, vælg `add`, og udfyld parameterværdierne.

   Det ældre stdio-skærmbillede nedenfor viser et `add` resultat:

   ![Inspector 0.8.0, der viser add med inputværdierne 7 og 9 samt resultatet 16.](../../../../translated_images/da/ran-tool.a5a6ee878c1369ec.webp)

Tillykke, du har oprettet og kørt din første server!

#### Rust

Brug følgende kommando til at køre Rust-serveren med MCP Inspector CLI:

```sh
npx @modelcontextprotocol/inspector@2.18.0 --cli cargo run --protocol-era modern --method tools/call --tool-name add --tool-arg a=1 b=2
```

### Officielle SDK'er

MCP leverer officielle SDK'er til flere sprog:

- [C# SDK](https://github.com/modelcontextprotocol/csharp-sdk) - Vedligeholdes i samarbejde med Microsoft
- [Java SDK](https://github.com/modelcontextprotocol/java-sdk) - Vedligeholdes i samarbejde med Spring AI
- [TypeScript SDK](https://github.com/modelcontextprotocol/typescript-sdk) - Den officielle TypeScript-implementering
- [Python SDK](https://github.com/modelcontextprotocol/python-sdk) - Den officielle Python-implementering
- [Kotlin SDK](https://github.com/modelcontextprotocol/kotlin-sdk) - Den officielle Kotlin-implementering
- [Swift SDK](https://github.com/modelcontextprotocol/swift-sdk) - Vedligeholdes i samarbejde med Loopwork AI
- [Rust SDK](https://github.com/modelcontextprotocol/rust-sdk) - Den officielle Rust-implementering

## Vigtige pointer

- Det er ligetil at konfigurere et MCP-udviklingsmiljø med sprogspecifikke SDK'er
- MCP-servere bygges ved at oprette og registrere værktøjer med tydelige skemaer
- Test og fejlfinding er afgørende for pålidelige MCP-implementeringer

## Test din forståelse

Hvad sker der, når en klient kalder et serverværktøj? Serveren kører værktøjets
handler og returnerer resultatet til klienten. En sikker handler skal validere
sine input.

## Eksempler

- [Java-lommeregner](../samples/java/calculator/README.md)
- [.NET-lommeregner](../../../../03-GettingStarted/samples/csharp)
- [JavaScript-lommeregner](../samples/javascript/README.md)
- [TypeScript-lommeregner](../samples/typescript/README.md)
- [Python-lommeregner](../../../../03-GettingStarted/samples/python)
- [Rust-lommeregner](../../../../03-GettingStarted/samples/rust)

## Opgave

Opret en enkel MCP-server med et værktøj efter eget valg:

1. Implementer værktøjet på det sprog, du foretrækker (.NET, Java, Python, TypeScript eller Rust).
2. Definer inputparametre og returværdier.
3. Kør Inspector-værktøjet for at sikre, at serveren fungerer som forventet.
4. Test implementeringen med forskellige input.

## Løsning

[Løsning](./solution/README.md)

## Yderligere ressourcer

- [Byg agenter med Model Context Protocol på Azure](https://learn.microsoft.com/azure/developer/ai/intro-agents-mcp)

## Hvad er det næste?

Næste: [Kom godt i gang med MCP-klienter](../02-client/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokument er blevet oversat ved hjælp af AI-oversættelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selvom vi bestræber os på nøjagtighed, skal du være opmærksom på, at automatiserede oversættelser kan indeholde fejl eller unøjagtigheder. Det originale dokument på dets oprindelige sprog bør betragtes som den autoritative kilde. For kritisk information anbefales professionel menneskelig oversættelse. Vi påtager os intet ansvar for misforståelser eller fejltolkninger, der opstår som følge af brugen af denne oversættelse.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->