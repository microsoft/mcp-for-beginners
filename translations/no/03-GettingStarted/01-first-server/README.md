# Kom i gang med MCP

Denne leksjonen tar utgangspunkt i [MCP-spesifikasjonen 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Nivå:** Nybegynner. **Estimert tidsbruk:** 45–90 minutter, oppsett ikke medregnet.
**Forutsetning:** [Grunnleggende konsepter](../../01-CoreConcepts/README.md) og grunnleggende
programmering i språket du har valgt.

**Læringsløp:** [Forrige: Grunnleggende konsepter](../../01-CoreConcepts/README.md) |
[Neste: Opprett en klient](../02-client/README.md).

Velkommen til dine første steg med Model Context Protocol (MCP)! Enten du er ny i MCP eller ønsker å fordype forståelsen din, tar denne veiledningen deg gjennom det viktigste oppsettet og utviklingsprosessen. Du får se hvordan MCP muliggjør sømløs integrasjon mellom AI-modeller og applikasjoner, og lærer hvordan du raskt klargjør miljøet for å bygge og teste MCP-baserte løsninger.

> Kort fortalt: Hvis du bygger AI-apper, vet du at du kan legge til verktøy og andre ressurser i LLM-en din (stor språkmodell), slik at LLM-en får mer kunnskap. Men hvis du plasserer disse verktøyene og ressursene på en server, kan appen og serverens funksjonalitet brukes av enhver klient/uten en LLM.

## Oversikt

Denne leksjonen veileder deg gjennom bygging og testing av en grunnleggende MCP-server. Den
neste leksjonen introduserer en klient som kobler seg til den.

Model Context Protocol (MCP) er en åpen protokoll som standardiserer hvordan applikasjoner gir LLM-er kontekst. Tenk på MCP som en USB-C-port for AI-applikasjoner – den gir en standardisert måte å koble AI-modeller til ulike datakilder og verktøy på.

## Læringsmål

Når du er ferdig med denne leksjonen, kan du:

- sette opp utviklingsmiljøer for MCP i C#, Java, Python, TypeScript og Rust
- bygge en lokal MCP-server med språkspesifikke verktøy og ressurser
- teste serveren og feilsøke vanlige oppsettsproblemer

## Sette opp MCP-miljøet

Før du begynner å arbeide med MCP, er det viktig å klargjøre utviklingsmiljøet og forstå den grunnleggende arbeidsflyten. Denne delen veileder deg gjennom de første oppsettstrinnene, slik at du får en god start med MCP.

### Forutsetninger

Før du går i gang med MCP-utvikling, må du sørge for at du har:

- **Utviklingsmiljø**: For språket du har valgt (C#, Java, Python, TypeScript eller Rust)
- **IDE/Redigeringsprogram**: Visual Studio, Visual Studio Code, IntelliJ, Eclipse, PyCharm eller et hvilket som helst moderne kodeverktøy
- **Pakkeadministratorer**: NuGet, Maven/Gradle, pip, npm/yarn eller Cargo
- **API-nøkler**: Ikke nødvendig for den lokale serveren. Eksempler som kaller en AI
  tjeneste, kan kreve en nøkkel. Ikke sjekk den inn i versjonskontroll.

## Grunnleggende struktur for en MCP-server

En MCP-server inneholder vanligvis:

- **Serverkonfigurasjon**: Oppsett av port, autentisering og andre innstillinger
- **Ressurser**: Data og kontekst som gjøres tilgjengelig for LLM-er
- **Verktøy**: Funksjonalitet som modeller kan kalle
- **Ledetekster**: Maler for å generere eller strukturere tekst

I øvelsen oppretter du en server, registrerer et verktøy og starter den for å
behandle forespørsler. TypeScript-eksemplet registrerer også en hilseressurs
og en ledetekst for kodegjennomgang.

### Slik ser én forespørsel og ett svar ut

SDK-en bygger JSON-RPC-konvolutten for deg, men det er nyttig å kjenne den igjen
når du leser logger eller Inspector-spor. Her er en `tools/call` forespørsel for
`add` verktøyet du skal bygge, etterfulgt av resultatet. Strukturen samsvarer med
kursets [delte wire-transkripsjon](../../../../03-GettingStarted/17-stateless-core/wire-transcript.json).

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

| Felt | Hva det betyr |
| --- | --- |
| `jsonrpc`, `id` | JSON-RPC 2.0-innramming. Svaret gjentar forespørselens `id` slik at klienten kan koble dem sammen. Et nytt forsøk bruker en ny `id`. |
| `method`, `params.name`, `params.arguments` | Hva som skal gjøres: kall `add` verktøyet med disse argumentene. |
| `_meta` › `protocolVersion` | Påkrevd i hver forespørsel. Serveren svarer `-32022` hvis den ikke støtter versjonen. |
| `_meta` › `clientCapabilities` | Påkrevd i hver forespørsel, også når den er tom. Servere MÅ IKKE utlede funksjonalitet fra tidligere forespørsler. |
| `_meta` › `clientInfo` | Valgfritt. Klienter BØR sende dette. Det er selvrapportert og ubekreftet, så servere BØR IKKE bruke det til sikkerhetsbeslutninger. Legitimasjon sendes i transportlaget, for eksempel i HTTP- `Authorization` headeren, aldri her. |
| `result.resultType` | Påkrevd i resultater for 2026-07-28. `complete` betyr at dette er det endelige svaret. |
| `result.content` | Verktøyutdataene. Et mislykket verktøykall er fortsatt et resultat, med `isError: true`. |
| `result._meta` › `serverInfo` | Valgfritt. Servere BØR sende dette. Det er selvrapportert, i likhet med `clientInfo`. |

Det finnes ingen `initialize` håndtrykk før denne forespørselen, og ingen økt-ID: hver
forespørsel har sin egen versjon og funksjonalitet. Over HTTP speiles de samme verdiene
også i `Mcp-Method`, `Mcp-Name`- og `MCP-Protocol-Version`
-headerne, som du blir kjent med i [HTTP-strømming](../06-http-streaming/README.md).
Du finner den fullstendige listen over felter per forespørsel i
[Generelle felter: `_meta`](https://modelcontextprotocol.io/specification/2026-07-28/basic#_meta).

## Testing og feilsøking

Før du begynner å teste MCP-serveren, er det viktig å forstå hvilke verktøy som er tilgjengelige, og beste praksis for feilsøking. Effektiv testing sikrer at serveren oppfører seg som forventet, og hjelper deg raskt med å identifisere og løse problemer. Den følgende delen beskriver anbefalte metoder for å validere MCP-implementeringen din.

MCP tilbyr verktøy som hjelper deg med å teste og feilsøke serverne dine:

- **Inspector-verktøyet**, Dette grafiske grensesnittet lar deg koble til serveren og teste verktøyene, ledetekstene og ressursene dine.
- **curl**, Du kan også koble til serveren med et kommandolinjeverktøy som curl eller andre klienter som kan opprette og kjøre HTTP-kommandoer.

### Bruke MCP Inspector

Det [MCP Inspector](https://github.com/modelcontextprotocol/inspector) er et visuelt testverktøy som hjelper deg med å:

1. **Finne serverfunksjonalitet**: automatisk oppdage tilgjengelige ressurser, verktøy og ledetekster
2. **Teste verktøykjøring**: prøve ulike parametere og se svar i sanntid
3. **Vise servermetadata**: undersøke serverinformasjon, skjemaer og konfigurasjoner

```bash
# ex TypeScript, installing and running MCP Inspector
npx @modelcontextprotocol/inspector@2.18.0 node build/index.js
```

Kjør dette fra den ferdigbygde [TypeScript-løsningen](./solution/typescript/README.md).
Velg den moderne protokollgenerasjonen i Inspector, koble deretter til serveren og
vis verktøyene. Hvis versjon 2.18.0 ikke er tilgjengelig i npm-registeret ditt, kan du se
på [Inspector-leksjonen](../13-mcp-inspector/README.md#installation) for
alternativet med den offisielle utgivelsen.

Dette eldre skjermbildet fra Inspector 0.8.0 viser en tilkoblet stdio-server:
den grønne **Tilkoblet** indikatoren vises. Oppsettet og fanene er ikke en
referanse for Inspector 2.18.0.

![Inspector 0.8.0 viser en tilkoblet stdio-server og en grønn Tilkoblet-indikator.](../../../../translated_images/no/connected.73d1e042c24075d3.webp)

## Vanlige oppsettsproblemer og løsninger

| Problem | Mulig løsning |
|-------|-------------------|
| Tilkobling avvist | Kontroller at serveren kjører, og at porten er riktig |
| Feil under kjøring av verktøy | Se gjennom parametervalidering og feilhåndtering |
| Autentiseringsfeil | Kontroller API-nøkler og tillatelser |
| Valideringsfeil i skjema | Sørg for at parameterne samsvarer med det definerte skjemaet |
| Serveren starter ikke | Kontroller om det er portkonflikter eller manglende avhengigheter |
| CORS-feil | Konfigurer riktige CORS-headere for forespørsler fra andre opphav |
| Problemer med autentisering | Kontroller at tokenet er gyldig, og at tillatelsene er riktige |

## Lokal utvikling

Ved lokal utvikling kan en klient starte en server som en underprosess og
utveksle meldinger via standard inn- og utdata (stdio).
[TypeScript-løsningen](./solution/typescript/README.md) forklarer hvordan du bygger
og kjører den. Den venter på MCP-meldinger på stdin og åpner ikke en HTTP-port;
ikke prøv å koble til den med en nettleseradresse.

## Bygg din første MCP-server

Vi har gått gjennom [grunnleggende konsepter](../../01-CoreConcepts/README.md) i en tidligere leksjon; nå er det på tide å ta kunnskapen i bruk.

### Hva en server kan gjøre

Før vi begynner å skrive kode, la oss minne oss selv på hva en server kan gjøre:

En MCP-server kan for eksempel:

- få tilgang til lokale filer og databaser
- koble til eksterne API-er
- utføre beregninger
- integreres med andre verktøy og tjenester
- tilby et brukergrensesnitt for samhandling

Flott! Nå som vi vet hva vi kan bruke den til, kan vi begynne å kode.

## Øvelse: Opprett en server

Velg ett språk, og følg den tilhørende delen i hvert trinn. Slik oppretter du en server:

- Installer MCP SDK.
- Opprett et prosjekt, og sett opp prosjektstrukturen.
- Skriv serverkoden.
- Test serveren.

### -1- Opprett prosjekt

#### TypeScript

Bruk den innsjekkede [TypeScript-løsningen](solution/typescript/README.md), eller opprett et nytt ES-modulprosjekt:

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

For Java oppretter du et Spring Boot-prosjekt:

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

Pakk ut zip-filen:

```bash
unzip calculator-server.zip -d calculator-server
cd calculator-server
```

Legg til følgende komplette konfigurasjon i *pom.xml* filen:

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

Det innsjekkede eksemplet bruker Spring Boot 4.1.2, Spring AI 2.1.0, MCP Java SDK
2.2.0 og Java 25. Det er ikke nødvendig med snapshot- eller milepælsregistre.

Velg den selvstendige moderne protokollen, som leveres på `/mcp`, i
*src/main/resources/application.properties*. Ikke stol på en transport
standardinnstilling eller erstatt den med den eldre, øktbaserte Streamable HTTP-modusen:

```properties
spring.application.name=calculator-server
server.address=127.0.0.1

# Serve MCP over the Streamable HTTP transport at http://localhost:8080/mcp
spring.ai.mcp.server.name=calculator-server
spring.ai.mcp.server.version=1.0.0
spring.ai.mcp.server.protocol=MODERN
```

For den lokale HTTP-serveren kopierer du den innsjekkede
[`TransportSecurityConfig.java`](../../../../03-GettingStarted/01-first-server/solution/java/src/main/java/com/microsoft/mcp/sample/server/config/TransportSecurityConfig.java)
til den samme pakkebanen i prosjektet ditt. Den validerer Host- og Origin-headere
for loopback-tilgang. Serveren er et lokalt eksempel, ikke en sikret ekstern
distribusjon.

#### Rust

```sh
mkdir calculator-server
cd calculator-server
cargo init
```

### -2- Legg til avhengigheter

Nå som du har opprettet prosjektet, kan vi legge til avhengigheter:

#### TypeScript

Bruk Node.js 26.14.0 LTS. Installer den oppdelte SDK-en, ikke den eldre monolittiske pakken:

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

På macOS eller Linux aktiverer du miljøet med `source venv/bin/activate`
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

### -3- Opprett prosjektfiler

#### TypeScript

Pakken [med løsningen](../../../../03-GettingStarted/01-first-server/solution/typescript/package.json) inneholder en reproduserbar låsefil og byggeskript. Bruk dens `tsconfig.json`, opprett `src/index.ts`og bygg med `npm run build`.

#### Python

Opprett en fil med navnet *server.py* i redigeringsprogrammet ditt.

#### .NET

Installer de nødvendige NuGet-pakkene (denne leksjonen bruker .NET 10 SDK):

```sh
dotnet add package ModelContextProtocol --version 2.4.1
dotnet add package Microsoft.Extensions.Hosting --version 10.0.15
```

#### Java

For Java Spring Boot-prosjekter opprettes prosjektstrukturen automatisk.

#### Rust

For Rust opprettes en *src/main.rs* fil som standard når du kjører `cargo init`. Åpne filen og slett standardkoden.

### -4- Skriv serverkode

#### TypeScript

Importer den moderne serveren og inngangspunktet for servering. Plasser registreringene i en fabrikk; inngangspunktet for servering legger til oppdagelse, metadata per forespørsel og wire-resultatfelter.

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

For Java oppretter du serverens kjernekomponenter. Endre først hovedapplikasjonsklassen:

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

Opprett kalkulatortjenesten *src/main/java/com/microsoft/mcp/sample/server/service/CalculatorService.java*:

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

Disse tilleggene sikrer ikke serveren
for produksjonsbruk. Ekstern distribusjon krever ytterligere sikkerhetstiltak.

Opprett en oppstartskonfigurasjon *src/main/java/com/microsoft/mcp/sample/server/config/StartupConfig.java*:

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

Opprett en helsekontroller *src/main/java/com/microsoft/mcp/sample/server/controller/HealthController.java*:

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

Opprett en unntakshåndterer *src/main/java/com/microsoft/mcp/sample/server/exception/GlobalExceptionHandler.java*:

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

Opprett et egendefinert banner *src/main/resources/banner.txt*:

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

Legg til følgende kode øverst i *src/main.rs* filen. Dette importerer de nødvendige bibliotekene og modulene for MCP-serveren din.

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

Kalkulatorsserveren skal være enkel og kunne legge sammen to tall. La oss opprette en struct som representerer kalkulatorforespørselen.

```rust
#[derive(Debug, serde::Deserialize, schemars::JsonSchema)]
pub struct CalculatorRequest {
    pub a: f64,
    pub b: f64,
}
```

Deretter oppretter du en struct som representerer kalkulatorsserveren. Denne structen inneholder verktøyruteren, som brukes til å registrere verktøy.

```rust
#[derive(Debug, Clone)]
pub struct Calculator {
    tool_router: ToolRouter<Self>,
}
```

Nå kan vi implementere `Calculator` structen for å opprette en ny forekomst av serveren, og implementere serverbehandleren for å oppgi informasjon om serveren.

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

Til slutt må vi implementere hovedfunksjonen for å starte serveren. Denne funksjonen oppretter en forekomst av `Calculator` structen og betjener den via standard inn/utdata.

```rust
#[tokio::main]
async fn main() -> Result<(), Box<dyn Error>> {
    let service = Calculator::new().serve(stdio()).await?;
    service.waiting().await?;
    Ok(())
}
```

Serveren er nå satt opp til å oppgi grunnleggende informasjon om seg selv. Deretter legger vi til et verktøy for å utføre addisjon.

### -5- Legge til et verktøy og en ressurs

Legg til et verktøy og en ressurs ved å legge til følgende kode:

#### TypeScript

Registrer et verktøy med et fullstendig skjema og en ressursmal i fabrikken:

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

Verktøyresultater inneholder `content`; ressursresultater inneholder `contents`. SDK-et legger til `resultType: "complete"` ved wire-grensen.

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

I koden ovenfor har vi:

- Definert et verktøy `add` som tar parametere `a` og `b`, som begge er heltall.
- Opprettet en ressurs kalt `greeting` som tar parameteren `name`.

#### .NET

Legg dette til i Program.cs-filen:

```csharp
[McpServerToolType]
public static class CalculatorTool
{
    [McpServerTool, Description("Adds two numbers")]
    public static string Add(int a, int b) => $"Sum {a + b}";
}
```

#### Java

Verktøyene ble allerede opprettet i forrige trinn.

#### Rust

Legg til et nytt verktøy inni `impl Calculator` blokken:

```rust
#[tool(description = "Adds a and b")]
async fn add(
    &self,
    Parameters(CalculatorRequest { a, b }): Parameters<CalculatorRequest>,
) -> String {
    (a + b).to_string()
}
```

### -6- Endelig kode

La oss legge til den siste koden vi trenger for å starte serveren:

#### TypeScript

Betjen fabrikken i stedet for å koble til en eldre tilkobling manuelt. Fullfør `src/index.ts`:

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

Opprett en Program.cs-fil med følgende innhold:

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

Den fullstendige hovedprogramklassen din skal se slik ut:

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

Den endelige koden for Rust-serveren skal se slik ut:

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

Bygg før du kobler til en klient:

```sh
npm run build
```

`npm start` venter på JSON-RPC via stdin. Klienten eller Inspector starter vanligvis denne prosessen selv.

#### Python

```sh
mcp run server.py
```

Serveren venter på en klient via stdio. Stopp den med Ctrl+C før du starter
Inspector, som starter sin egen serverprosess.

#### .NET

Fra prosjektkatalogen:

```sh
dotnet run
```

#### Java

```bash
./mvnw clean install -DskipTests
java -jar target/calculator-server-0.0.1-SNAPSHOT.jar
```

#### Rust

Kjør følgende kommandoer for å formatere og kjøre serveren:

```sh
cargo fmt
cargo run
```

### -8- Kjør med Inspector

Inspector er et nyttig verktøy som kan starte serveren din og lar deg samhandle med den, slik at du kan teste at den fungerer. La oss starte den:

> [!NOTE]
> Det kan se annerledes ut i «command»-feltet, siden det inneholder kommandoen for å kjøre en server med din spesifikke kjøretidsplattform/

#### TypeScript

Kjør Inspector 2.18.0 med moderne oppdagelse aktivert:

```sh
npx @modelcontextprotocol/inspector@2.18.0 --cli node build/index.js --protocol-era modern --method tools/list
```

Velg protokollæraen **moderne** også i Inspector-grensesnittet. En klient må låse seg til `2026-07-28`; klientens standardinnstilling i SDK-et er eldre.

#### Python

Fra katalogen som inneholder `server.py`, start Inspector-versjonen som er låst til en bestemt versjon:

```sh
npx @modelcontextprotocol/inspector@2.18.0 mcp run server.py
```

Hvis du bruker et verktøy eller et IDE som lar deg konfigurere kommandoer og argumenter for å kjøre skript, 
må du angi `python` i `Command` feltet og `server.py` som `Arguments`. Dette sikrer at skriptet kjører som det skal.

#### .NET

Fra prosjektkatalogen:

```sh
npx @modelcontextprotocol/inspector@2.18.0 dotnet run
```

#### Java

Kontroller at kalkulatorsserveren kjører, og start deretter Inspector:

```cmd
npx @modelcontextprotocol/inspector@2.18.0
```

I Inspects webgrensesnitt:

1. Velg «Streamable HTTP» som transporttype
2. Angi URL-en til: `http://127.0.0.1:8080/mcp`
3. Klikk på «Connect»

Det følgende eldre skjermbildet fra Inspector 0.10.2 viser et verktøyresultat. Det
viser den utdaterte HTTP+SSE-transporten, ikke det nåværende Java-oppsettet ovenfor.

![Inspector 0.10.2 som viser et divisjonsresultat via eldre HTTP+SSE.](../../../../translated_images/no/tool.163d33e3ee307e20.webp)

Samhandle deretter med serveren.

De neste to skjermbildene viser Inspector 0.8.0 med en annen stdio-server.
De illustrerer bare tilkoblingsstatus, ikke Java-konfigurasjonen eller
det nåværende Inspector-oppsettet.

![Inspector 0.8.0 som viser en frakoblet stdio-server og en Connect-knapp.](../../../../translated_images/no/connect.141db0b2bd05f096.webp)

1. Koble til serveren. Det eldre skjermbildet nedenfor viser den grønne
   **Tilkoblet** indikatoren.

   ![Inspector 0.8.0 som viser en tilkoblet stdio-server og en grønn Tilkoblet-indikator.](../../../../translated_images/no/connected.73d1e042c24075d3.webp)

1. Velg **Verktøy**, for å vise verktøyene, velg `add`, og fyll ut parameterverdiene.

   Det eldre stdio-skjermbildet nedenfor viser et `add` resultat:

   ![Inspector 0.8.0 som viser add-inndataene 7 og 9 og resultatet 16.](../../../../translated_images/no/ran-tool.a5a6ee878c1369ec.webp)

Gratulerer, du har opprettet og kjørt din første server!

#### Rust

Bruk følgende kommando for å kjøre Rust-serveren med MCP Inspector CLI:

```sh
npx @modelcontextprotocol/inspector@2.18.0 --cli cargo run --protocol-era modern --method tools/call --tool-name add --tool-arg a=1 b=2
```

### Offisielle SDK-er

MCP tilbyr offisielle SDK-er for flere språk:

- [C# SDK](https://github.com/modelcontextprotocol/csharp-sdk) – vedlikeholdes i samarbeid med Microsoft
- [Java SDK](https://github.com/modelcontextprotocol/java-sdk) – vedlikeholdes i samarbeid med Spring AI
- [TypeScript SDK](https://github.com/modelcontextprotocol/typescript-sdk) – den offisielle TypeScript-implementasjonen
- [Python SDK](https://github.com/modelcontextprotocol/python-sdk) – den offisielle Python-implementasjonen
- [Kotlin SDK](https://github.com/modelcontextprotocol/kotlin-sdk) – den offisielle Kotlin-implementasjonen
- [Swift SDK](https://github.com/modelcontextprotocol/swift-sdk) – vedlikeholdes i samarbeid med Loopwork AI
- [Rust SDK](https://github.com/modelcontextprotocol/rust-sdk) – den offisielle Rust-implementasjonen

## Viktige punkter

- Det er enkelt å sette opp et MCP-utviklingsmiljø med språkspesifikke SDK-er
- Å bygge MCP-servere innebærer å opprette og registrere verktøy med tydelige skjemaer
- Testing og feilsøking er avgjørende for pålitelige MCP-implementasjoner

## Sjekk hva du har forstått

Hva skjer når en klient kaller et serververktøy? Serveren kjører verktøyets
behandler og returnerer resultatet til klienten. En sikker behandler må validere
inndataene.

## Eksempler

- [Java-kalkulator](../samples/java/calculator/README.md)
- [.NET-kalkulator](../../../../03-GettingStarted/samples/csharp)
- [JavaScript-kalkulator](../samples/javascript/README.md)
- [TypeScript-kalkulator](../samples/typescript/README.md)
- [Python-kalkulator](../../../../03-GettingStarted/samples/python)
- [Rust-kalkulator](../../../../03-GettingStarted/samples/rust)

## Oppgave

Opprett en enkel MCP-server med et verktøy du velger:

1. Implementer verktøyet på språket du foretrekker (.NET, Java, Python, TypeScript eller Rust).
2. Definer inndataparametere og returverdier.
3. Kjør Inspector-verktøyet for å sikre at serveren fungerer som den skal.
4. Test implementasjonen med ulike inndata.

## Løsning

[Løsning](./solution/README.md)

## Flere ressurser

- [Bygg agenter med Model Context Protocol på Azure](https://learn.microsoft.com/azure/developer/ai/intro-agents-mcp)

## Hva skjer videre

Neste: [Kom i gang med MCP-klienter](../02-client/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokumentet er oversatt ved hjelp av AI-oversettelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selv om vi streber etter nøyaktighet, vær oppmerksom på at automatiske oversettelser kan inneholde feil eller unøyaktigheter. Det opprinnelige dokumentet på originalspråket skal betraktes som den autoritative kilden. For kritisk informasjon anbefales profesjonell menneskelig oversettelse. Vi er ikke ansvarlige for eventuelle misforståelser eller feiltolkninger som oppstår ved bruk av denne oversettelsen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->