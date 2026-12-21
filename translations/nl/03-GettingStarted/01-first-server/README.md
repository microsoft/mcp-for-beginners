# Aan de slag met MCP

Deze les is gericht op [MCP-specificatie 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Niveau:** Beginner. **Geschatte tijd:** 45–90 minuten, exclusief installatie.
**Vereiste voorkennis:** [Basisconcepten](../../01-CoreConcepts/README.md) en basiskennis van
programmeren in de taal van je keuze.

**Leertraject:** [Vorige: Basisconcepten](../../01-CoreConcepts/README.md) |
[Volgende: Een client maken](../02-client/README.md).

Welkom bij je eerste stappen met het Model Context Protocol (MCP)! Of je nu nieuw bent met MCP of je kennis wilt verdiepen, deze gids leidt je door de essentiële installatie- en ontwikkelstappen. Je ontdekt hoe MCP naadloze integratie tussen AI-modellen en toepassingen mogelijk maakt en leert hoe je je omgeving snel klaarzet voor het bouwen en testen van oplossingen op basis van MCP.

> Kort gezegd: als je AI-apps bouwt, weet je dat je tools en andere bronnen kunt toevoegen aan je LLM (groot taalmodel), zodat de LLM meer kennis heeft. Als je die tools en bronnen echter op een server plaatst, kunnen de mogelijkheden van de app en de server door elke client worden gebruikt/ook zonder LLM.

## Overzicht

In deze les leer je hoe je een eenvoudige MCP-server bouwt en test. De
volgende les introduceert een client die ermee verbinding maakt.

Het Model Context Protocol (MCP) is een open protocol dat standaardiseert hoe toepassingen context aan LLM's aanbieden. Je kunt MCP zien als een USB-C-poort voor AI-toepassingen: het biedt een gestandaardiseerde manier om AI-modellen met verschillende gegevensbronnen en tools te verbinden.

## Leerdoelen

Na deze les kun je:

- Ontwikkelomgevingen voor MCP instellen in C#, Java, Python, TypeScript en Rust
- Een lokale MCP-server bouwen met taalspecifieke tools en bronnen
- De server testen en veelvoorkomende installatieproblemen oplossen

## Je MCP-omgeving instellen

Voordat je met MCP aan de slag gaat, is het belangrijk om je ontwikkelomgeving voor te bereiden en de basisworkflow te begrijpen. In dit gedeelte doorloop je de eerste installatiestappen, zodat je soepel met MCP aan de slag kunt.

### Vereisten

Zorg voordat je met MCP-ontwikkeling begint voor het volgende:

- **Ontwikkelomgeving**: Voor de taal van je keuze (C#, Java, Python, TypeScript of Rust)
- **IDE/Editor**: Visual Studio, Visual Studio Code, IntelliJ, Eclipse, PyCharm of een andere moderne code-editor
- **Pakketbeheerders**: NuGet, Maven/Gradle, pip, npm/yarn of Cargo
- **API-sleutels**: Niet nodig voor de lokale server. Voorbeelden die een AI-
  service aanroepen, vereisen mogelijk een sleutel; commit deze nooit naar versiebeheer.

## Basisstructuur van een MCP-server

Een MCP-server bevat doorgaans:

- **Serverconfiguratie**: De poort, verificatie en andere instellingen configureren
- **Bronnen**: Gegevens en context die beschikbaar worden gesteld aan LLM's
- **Tools**: Functionaliteit die modellen kunnen aanroepen
- **Prompts**: Sjablonen voor het genereren of structureren van tekst

In de oefening maak je een server, registreer je een tool en start je deze om
verzoeken af te handelen. Het TypeScript-voorbeeld registreert ook een begroetingsbron
en een prompt voor codebeoordeling.

### Hoe één verzoek en antwoord eruitzien

De SDK bouwt de JSON-RPC-envelop voor je op, maar het is handig om deze te herkennen
wanneer je logboeken of Inspector-traces bekijkt. Hier is een `tools/call` verzoek voor de
`add` tool die je gaat bouwen, gevolgd door het resultaat. De structuur komt overeen met het
gedeelde wire-transcript van de cursus [gedeelde wire-transcript](../../../../03-GettingStarted/17-stateless-core/wire-transcript.json).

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

| Veld | Betekenis |
| --- | --- |
| `jsonrpc`, `id` | JSON-RPC 2.0-framing. Het antwoord herhaalt de `id` van het verzoek, zodat de client deze kan koppelen. Bij een nieuwe poging wordt een nieuwe gebruikt. `id`. |
| `method`, `params.name`, `params.arguments` | Wat je moet doen: roep de `add` tool aan met deze argumenten. |
| `_meta` › `protocolVersion` | Vereist bij elk verzoek. De server antwoordt `-32022` als deze de versie niet ondersteunt. |
| `_meta` › `clientCapabilities` | Vereist bij elk verzoek, ook als het leeg is. Servers MOGEN mogelijkheden NIET afleiden uit eerdere verzoeken. |
| `_meta` › `clientInfo` | Optioneel. Clients ZOUDEN dit moeten meesturen. De waarde wordt door de client zelf opgegeven en is niet geverifieerd, dus servers ZOUDEN deze NIET moeten gebruiken voor beveiligingsbeslissingen. Referenties worden via het transport verzonden, bijvoorbeeld in de HTTP- `Authorization` header, nooit hier. |
| `result.resultType` | Vereist in resultaten van 2026-07-28. `complete` betekent dat dit het definitieve antwoord is. |
| `result.content` | De tooluitvoer. Een mislukte toolaanroep is nog steeds een resultaat, met `isError: true`. |
| `result._meta` › `serverInfo` | Optioneel. Servers ZOUDEN dit moeten meesturen; het wordt door de server zelf opgegeven, net als `clientInfo`. |

Er is geen `initialize` handshake vóór dit verzoek en geen sessie-ID: elk
verzoek bevat zijn eigen versie en mogelijkheden. Via HTTP worden dezelfde waarden
ook gespiegeld in de `Mcp-Method`, `Mcp-Name`- en `MCP-Protocol-Version`
headers, die je tegenkomt in [HTTP-streaming](../06-http-streaming/README.md).
Zie voor de volledige lijst met velden per verzoek
[Algemene velden: `_meta`](https://modelcontextprotocol.io/specification/2026-07-28/basic#_meta).

## Testen en fouten opsporen

Voordat je je MCP-server gaat testen, is het belangrijk om de beschikbare tools en aanbevolen werkwijzen voor foutopsporing te begrijpen. Door effectief te testen, gedraagt je server zich zoals verwacht en kun je problemen snel opsporen en oplossen. In het volgende gedeelte vind je aanbevolen manieren om je MCP-implementatie te valideren.

MCP biedt tools waarmee je je servers kunt testen en fouten kunt opsporen:

- **Inspector-tool**, Met deze grafische interface kun je verbinding maken met je server en je tools, prompts en bronnen testen.
- **curl**, Je kunt ook verbinding maken met je server via een opdrachtregelprogramma zoals curl of een andere client waarmee je HTTP-opdrachten kunt maken en uitvoeren.

### MCP Inspector gebruiken

De [MCP Inspector](https://github.com/modelcontextprotocol/inspector) is een visuele testtool waarmee je het volgende kunt doen:

1. **Servermogelijkheden ontdekken**: Beschikbare bronnen, tools en prompts automatisch detecteren
2. **Tooluitvoering testen**: Verschillende parameters uitproberen en antwoorden in realtime bekijken
3. **Servermetadata bekijken**: Serverinformatie, schema's en configuraties onderzoeken

```bash
# ex TypeScript, installing and running MCP Inspector
npx @modelcontextprotocol/inspector@2.18.0 node build/index.js
```

Voer dit uit vanuit de gebouwde [TypeScript-oplossing](./solution/typescript/README.md).
Selecteer in Inspector het moderne protocoltijdperk, maak vervolgens verbinding met de server en
geef de tools weer. Als versie 2.18.0 niet beschikbaar is in je npm-register, raadpleeg dan
de [Inspector-les](../13-mcp-inspector/README.md#installation) voor het alternatief met de
officiële release.

Deze oudere schermafbeelding van Inspector 0.8.0 toont een verbonden stdio-server:
de groene **Verbonden** indicator is zichtbaar. De lay-out en tabbladen zijn geen
referentie voor Inspector 2.18.0.

![Inspector 0.8.0 met een verbonden stdio-server en een groene indicator 'Verbonden'.](../../../../translated_images/nl/connected.73d1e042c24075d3.webp)

## Veelvoorkomende installatieproblemen en oplossingen

| Probleem | Mogelijke oplossing |
|-------|-------------------|
| Verbinding geweigerd | Controleer of de server actief is en of de poort klopt |
| Fouten bij tooluitvoering | Controleer de validatie van parameters en de foutafhandeling |
| Verificatiefouten | Controleer API-sleutels en machtigingen |
| Fouten bij schemavalidatie | Controleer of de parameters overeenkomen met het gedefinieerde schema |
| Server start niet | Controleer op poortconflicten of ontbrekende afhankelijkheden |
| CORS-fouten | Configureer de juiste CORS-headers voor cross-origin-verzoeken |
| Problemen met verificatie | Controleer de geldigheid en machtigingen van het token |

## Lokale ontwikkeling

Bij lokale ontwikkeling kan een client een server starten als subprocess en
berichten uitwisselen via standaardinvoer en -uitvoer (stdio). De
[TypeScript-oplossing](./solution/typescript/README.md) legt uit hoe je deze bouwt
en uitvoert. De server wacht op MCP-berichten op stdin en opent geen HTTP-poort;
probeer er dus geen verbinding mee te maken via een browser-URL.

## Je eerste MCP-server bouwen

We hebben [de basisconcepten](../../01-CoreConcepts/README.md) in een eerdere les behandeld; nu is het tijd om die kennis in de praktijk te brengen.

### Wat een server kan doen

Voordat we code gaan schrijven, staan we eerst even stil bij wat een server kan doen:

Een MCP-server kan bijvoorbeeld:

- Lokale bestanden en databases benaderen
- Verbinding maken met externe API's
- Berekeningen uitvoeren
- Integreren met andere tools en services
- Een gebruikersinterface bieden voor interactie

Mooi, nu we weten wat we ermee kunnen doen, gaan we coderen.

## Oefening: een server maken

Kies één taal en volg in elke stap het bijbehorende gedeelte. Zo maak je een server:

- Installeer de MCP-SDK.
- Maak een project en stel de projectstructuur in.
- Schrijf de servercode.
- Test de server.

### -1- Project maken

#### TypeScript

Gebruik de ingecheckte [TypeScript-oplossing](solution/typescript/README.md), of maak een nieuw ES-moduleproject:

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

Maak voor Java een Spring Boot-project:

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

Pak het zipbestand uit:

```bash
unzip calculator-server.zip -d calculator-server
cd calculator-server
```

Voeg de volgende volledige configuratie toe aan je *pom.xml* bestand:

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

Het ingecheckte voorbeeld gebruikt Spring Boot 4.1.2, Spring AI 2.1.0, MCP Java SDK
2.2.0 en Java 25. Snapshot- of milestone-repositories zijn niet nodig.

Selecteer het zelfstandige moderne protocol, dat wordt aangeboden op `/mcp`, in
*src/main/resources/application.properties*. Vertrouw niet op een standaardtransport
en vervang het niet door de verouderde sessiegebaseerde modus Streamable HTTP:

```properties
spring.application.name=calculator-server
server.address=127.0.0.1

# Serve MCP over the Streamable HTTP transport at http://localhost:8080/mcp
spring.ai.mcp.server.name=calculator-server
spring.ai.mcp.server.version=1.0.0
spring.ai.mcp.server.protocol=MODERN
```

Kopieer voor de lokale HTTP-server het ingecheckte bestand
[`TransportSecurityConfig.java`](../../../../03-GettingStarted/01-first-server/solution/java/src/main/java/com/microsoft/mcp/sample/server/config/TransportSecurityConfig.java)
naar hetzelfde pakketpad in je project. Het valideert de Host- en Origin-headers
voor loopback-toegang. De server is een lokaal voorbeeld, geen beveiligde externe
implementatie.

#### Rust

```sh
mkdir calculator-server
cd calculator-server
cargo init
```

### -2- Afhankelijkheden toevoegen

Nu je project is aangemaakt, voegen we vervolgens de afhankelijkheden toe:

#### TypeScript

Gebruik Node.js 26.14.0 LTS. Installeer de opgesplitste SDK, niet het verouderde monolithische pakket:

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

Activeer de omgeving op macOS of Linux met `source venv/bin/activate`
in plaats daarvan.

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

### -3- Projectbestanden maken

#### TypeScript

Het [oplossingspakket](../../../../03-GettingStarted/01-first-server/solution/typescript/package.json) bevat een reproduceerbaar lockbestand en buildscripts. Gebruik de scripts `tsconfig.json`, maak `src/index.ts`en bouw met `npm run build`.

#### Python

Maak een bestand met de naam *server.py* in je editor.

#### .NET

Installeer de vereiste NuGet-pakketten (in deze les gebruiken we de .NET 10 SDK):

```sh
dotnet add package ModelContextProtocol --version 2.4.1
dotnet add package Microsoft.Extensions.Hosting --version 10.0.15
```

#### Java

Bij Java Spring Boot-projecten wordt de projectstructuur automatisch aangemaakt.

#### Rust

Voor Rust wordt standaard een *src/main.rs* bestand gemaakt wanneer je uitvoert `cargo init`. Open het bestand en verwijder de standaardcode.

### -4- Servercode maken

#### TypeScript

Importeer de moderne server en het entrypoint voor het aanbieden. Plaats registraties in een factory; het entrypoint voor het aanbieden voegt ontdekking, metadata per verzoek en wire-resultaatvelden toe.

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

Maak voor Java de kernonderdelen van de server. Pas eerst de hoofdklasse van de toepassing aan:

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

Maak de calculatorservice *src/main/java/com/microsoft/mcp/sample/server/service/CalculatorService.java*:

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
<summary>Optionele Java-diagnoseonderdelen</summary>

Deze toevoegingen beveiligen de server niet
voor productie; voor externe implementatie zijn aanvullende maatregelen vereist.

Maak een opstartconfiguratie *src/main/java/com/microsoft/mcp/sample/server/config/StartupConfig.java*:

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

Maak een healthcontroller *src/main/java/com/microsoft/mcp/sample/server/controller/HealthController.java*:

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

Maak een exceptionhandler *src/main/java/com/microsoft/mcp/sample/server/exception/GlobalExceptionHandler.java*:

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

Maak een aangepaste banner *src/main/resources/banner.txt*:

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

Voeg de volgende code toe bovenaan het *src/main.rs* bestand. Hiermee importeer je de benodigde bibliotheken en modules voor je MCP-server.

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

De calculatorserver wordt eenvoudig en kan twee getallen bij elkaar optellen. Laten we een struct maken om het calculatorverzoek weer te geven.

```rust
#[derive(Debug, serde::Deserialize, schemars::JsonSchema)]
pub struct CalculatorRequest {
    pub a: f64,
    pub b: f64,
}
```

Maak vervolgens een struct om de calculatorserver weer te geven. Deze struct bevat de toolrouter, die wordt gebruikt om tools te registreren.

```rust
#[derive(Debug, Clone)]
pub struct Calculator {
    tool_router: ToolRouter<Self>,
}
```

Nu kunnen we de `Calculator` struct implementeren om een nieuwe instantie van de server te maken en de serverhandler implementeren om serverinformatie te verstrekken.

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

Tot slot moeten we de hoofdfunctie implementeren om de server te starten. Deze functie maakt een instantie van de `Calculator` struct en bedient deze via standaardinvoer/en -uitvoer.

```rust
#[tokio::main]
async fn main() -> Result<(), Box<dyn Error>> {
    let service = Calculator::new().serve(stdio()).await?;
    service.waiting().await?;
    Ok(())
}
```

De server is nu ingesteld om basisinformatie over zichzelf te verstrekken. Vervolgens voegen we een tool toe om optellingen uit te voeren.

### -5- Een tool en een resource toevoegen

Voeg een tool en een resource toe met de volgende code:

#### TypeScript

Registreer binnen de factory een tool met een volledig schema en een resourcesjabloon:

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

Toolresultaten bevatten `content`; resourceresultaten bevatten `contents`. De SDK voegt `resultType: "complete"` toe op de wire-grens.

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

In de voorgaande code hebben we:

- Een tool gedefinieerd `add` die parameters `a` en `b`accepteert, beide gehele getallen.
- Een resource gemaakt met de naam `greeting` die de parameter `name`.

#### accepteert.

Voeg dit toe aan je Program.cs-bestand:

```csharp
[McpServerToolType]
public static class CalculatorTool
{
    [McpServerTool, Description("Adds two numbers")]
    public static string Add(int a, int b) => $"Sum {a + b}";
}
```

#### Java

De tools zijn al in de vorige stap gemaakt.

#### Rust

Voeg een nieuwe tool toe binnen het `impl Calculator` blok:

```rust
#[tool(description = "Adds a and b")]
async fn add(
    &self,
    Parameters(CalculatorRequest { a, b }): Parameters<CalculatorRequest>,
) -> String {
    (a + b).to_string()
}
```

### -6- Definitieve code

Laten we de laatste code toevoegen die nodig is om de server te starten:

#### TypeScript

Bedien de factory in plaats van een verouderde verbinding handmatig te koppelen. Voltooi `src/index.ts`:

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

Maak een Program.cs-bestand met de volgende inhoud:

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

Je volledige hoofdapplicatieklasse ziet er als volgt uit:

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

De definitieve code voor de Rust-server ziet er als volgt uit:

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

### -7- De server testen

Start de server met de volgende opdracht:

#### TypeScript

Bouw het project voordat je een client verbindt:

```sh
npm run build
```

`npm start` wacht op JSON-RPC via stdin. De client of Inspector start dit proces doorgaans zelf.

#### Python

```sh
mcp run server.py
```

De server wacht via stdio op een client. Stop de server met Ctrl+C voordat je
Inspector start, die een eigen serverproces opstart.

#### .NET

Voer dit uit vanuit de projectmap:

```sh
dotnet run
```

#### Java

```bash
./mvnw clean install -DskipTests
java -jar target/calculator-server-0.0.1-SNAPSHOT.jar
```

#### Rust

Voer de volgende opdrachten uit om de server op te maken en te starten:

```sh
cargo fmt
cargo run
```

### -8- Uitvoeren met Inspector

Inspector is een handig hulpmiddel waarmee je je server kunt starten en ermee kunt communiceren om te testen of deze werkt. Laten we Inspector starten:

> [!NOTE]
> het kan er anders uitzien in het veld "command", omdat daar de opdracht staat om een server met jouw specifieke runtime uit te voeren/

#### TypeScript

Voer Inspector 2.18.0 uit met moderne detectie ingeschakeld:

```sh
npx @modelcontextprotocol/inspector@2.18.0 --cli node build/index.js --protocol-era modern --method tools/list
```

Selecteer protocolperiode **modern** ook in de Inspector-gebruikersinterface. Een client moet `2026-07-28`vastleggen; de standaardinstelling van de SDK-client is legacy.

#### Python

Voer vanuit de map met `server.py`de vastgelegde Inspector uit:

```sh
npx @modelcontextprotocol/inspector@2.18.0 mcp run server.py
```

Als je een tool of IDE gebruikt waarmee je opdrachten en argumenten kunt configureren om scripts uit te voeren, 
zorg er dan voor dat je `python` instelt in het veld `Command` en `server.py` als `Arguments`. Zo weet je zeker dat het script correct wordt uitgevoerd.

#### .NET

Voer dit uit vanuit de projectmap:

```sh
npx @modelcontextprotocol/inspector@2.18.0 dotnet run
```

#### Java

Zorg dat je calculatorserver actief is en start vervolgens Inspector:

```cmd
npx @modelcontextprotocol/inspector@2.18.0
```

In de webinterface van Inspector:

1. Selecteer "Streamable HTTP" als transporttype
2. Stel de URL in op: `http://127.0.0.1:8080/mcp`
3. Klik op "Connect"

De volgende oudere schermafbeelding van Inspector 0.10.2 toont een toolresultaat. Deze
toont het verouderde HTTP+SSE-transport, niet de huidige Java-configuratie hierboven.

![Inspector 0.10.2 toont een delingsresultaat via het verouderde HTTP+SSE.](../../../../translated_images/nl/tool.163d33e3ee307e20.webp)

Communiceer vervolgens met de server.

De volgende twee schermafbeeldingen tonen Inspector 0.8.0 met een andere stdio-server.
Ze tonen alleen de verbindingsstatus, niet de Java-configuratie of de
huidige indeling van Inspector.

![Inspector 0.8.0 toont een niet-verbonden stdio-server en een Connect-knop.](../../../../translated_images/nl/connect.141db0b2bd05f096.webp)

1. Maak verbinding met de server. De oudere schermafbeelding hieronder toont de groene
   **Verbonden** indicator.

   ![Inspector 0.8.0 toont een verbonden stdio-server en een groene indicator met de tekst Connected.](../../../../translated_images/nl/connected.73d1e042c24075d3.webp)

1. Selecteer **Tools**, om de tools weer te geven, selecteer je `add`en vul je de parameterwaarden in.

   De oudere stdio-schermafbeelding hieronder toont een `add` resultaat:

   ![Inspector 0.8.0 toont de invoerwaarden 7 en 9 voor optellen en het resultaat 16.](../../../../translated_images/nl/ran-tool.a5a6ee878c1369ec.webp)

Gefeliciteerd, je hebt je eerste server gemaakt en uitgevoerd!

#### Rust

Gebruik de volgende opdracht om de Rust-server uit te voeren met de MCP Inspector CLI:

```sh
npx @modelcontextprotocol/inspector@2.18.0 --cli cargo run --protocol-era modern --method tools/call --tool-name add --tool-arg a=1 b=2
```

### Officiële SDK's

MCP biedt officiële SDK's voor meerdere talen:

- [C# SDK](https://github.com/modelcontextprotocol/csharp-sdk) - Onderhouden in samenwerking met Microsoft
- [Java-SDK](https://github.com/modelcontextprotocol/java-sdk) - Onderhouden in samenwerking met Spring AI
- [TypeScript-SDK](https://github.com/modelcontextprotocol/typescript-sdk) - De officiële TypeScript-implementatie
- [Python-SDK](https://github.com/modelcontextprotocol/python-sdk) - De officiële Python-implementatie
- [Kotlin-SDK](https://github.com/modelcontextprotocol/kotlin-sdk) - De officiële Kotlin-implementatie
- [Swift-SDK](https://github.com/modelcontextprotocol/swift-sdk) - Onderhouden in samenwerking met Loopwork AI
- [Rust-SDK](https://github.com/modelcontextprotocol/rust-sdk) - De officiële Rust-implementatie

## Belangrijkste punten

- Een MCP-ontwikkelomgeving instellen is eenvoudig met taalspecifieke SDK's
- Voor het bouwen van MCP-servers maak en registreer je tools met duidelijke schema's
- Testen en debuggen zijn essentieel voor betrouwbare MCP-implementaties

## Controleer je begrip

Wat gebeurt er wanneer een client een servertool aanroept? De server voert de toolhandler uit
en retourneert het resultaat aan de client. Een veilige handler moet
de invoer valideren.

## Voorbeelden

- [Java-calculator](../samples/java/calculator/README.md)
- [.NET-calculator](../../../../03-GettingStarted/samples/csharp)
- [JavaScript-calculator](../samples/javascript/README.md)
- [TypeScript-calculator](../samples/typescript/README.md)
- [Python-calculator](../../../../03-GettingStarted/samples/python)
- [Rust-calculator](../../../../03-GettingStarted/samples/rust)

## Opdracht

Maak een eenvoudige MCP-server met een tool naar keuze:

1. Implementeer de tool in de taal van je voorkeur (.NET, Java, Python, TypeScript of Rust).
2. Definieer invoerparameters en retourwaarden.
3. Voer de Inspector-tool uit om te controleren of de server naar behoren werkt.
4. Test de implementatie met verschillende invoerwaarden.

## Oplossing

[Oplossing](./solution/README.md)

## Aanvullende bronnen

- [Agents bouwen met Model Context Protocol op Azure](https://learn.microsoft.com/azure/developer/ai/intro-agents-mcp)

## Wat nu

Volgende: [Aan de slag met MCP-clients](../02-client/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dit document is vertaald met behulp van de AI vertaaldienst [Co-op Translator](https://github.com/Azure/co-op-translator). Hoewel we streven naar nauwkeurigheid, dient u er rekening mee te houden dat geautomatiseerde vertalingen fouten of onnauwkeurigheden kunnen bevatten. Het originele document in de oorspronkelijke taal moet worden beschouwd als de gezaghebbende bron. Voor kritieke informatie wordt professionele menselijke vertaling aanbevolen. Wij zijn niet aansprakelijk voor eventuele misverstanden of verkeerde interpretaties die voortvloeien uit het gebruik van deze vertaling.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->