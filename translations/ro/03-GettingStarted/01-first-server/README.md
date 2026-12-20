# Primii pași cu MCP

Această lecție vizează [specificația MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Nivel:** Începător. **Durată estimată:** 45–90 de minute, fără timpul pentru configurare.
**Prerechizită:** [Concepte de bază](../../01-CoreConcepts/README.md) și cunoștințe de bază de
programare în limbajul ales.

**Parcurs:** [Anterior: Concepte de bază](../../01-CoreConcepts/README.md) |
[Următorul: Creați un client](../02-client/README.md).

Bun venit la primii pași cu Model Context Protocol (MCP)! Fie că abia descoperiți MCP, fie că doriți să vă aprofundați cunoștințele, acest ghid vă va prezenta procesul esențial de configurare și dezvoltare. Veți descoperi cum permite MCP integrarea fără probleme între modelele AI și aplicații și veți învăța cum să vă pregătiți rapid mediul pentru a crea și testa soluții bazate pe MCP.

> Pe scurt: dacă dezvoltați aplicații AI, știți că puteți adăuga instrumente și alte resurse la LLM (model lingvistic de mari dimensiuni), pentru a-i oferi LLM-ului mai multe cunoștințe. Totuși, dacă plasați aceste instrumente și resurse pe un server, aplicația și capabilitățile serverului pot fi folosite de orice client,/chiar și fără un LLM.

## Prezentare generală

Această lecție vă îndrumă în crearea și testarea unui server MCP de bază. În
lecția următoare veți crea un client care se conectează la acesta.

Model Context Protocol (MCP) este un protocol deschis care standardizează modul în care aplicațiile furnizează context pentru LLM-uri. Gândiți-vă la MCP ca la un port USB-C pentru aplicațiile AI: oferă o modalitate standardizată de a conecta modelele AI la diferite surse de date și instrumente.

## Obiective de învățare

La sfârșitul acestei lecții, veți putea să:

- Configurați medii de dezvoltare MCP în C#, Java, Python, TypeScript și Rust
- Creați un server MCP local cu instrumente și resurse specifice limbajului
- Testați serverul și depanați problemele obișnuite de configurare

## Configurarea mediului MCP

Înainte de a începe să lucrați cu MCP, este important să vă pregătiți mediul de dezvoltare și să înțelegeți fluxul de lucru de bază. Această secțiune vă va ghida prin pașii inițiali de configurare, pentru a vă asigura un început fără probleme cu MCP.

### Prerechizite

Înainte de a începe dezvoltarea cu MCP, asigurați-vă că aveți:

- **Mediu de dezvoltare**: pentru limbajul ales (C#, Java, Python, TypeScript sau Rust)
- **IDE/Editor**: Visual Studio, Visual Studio Code, IntelliJ, Eclipse, PyCharm sau orice editor de cod modern
- **Manageri de pachete**: NuGet, Maven/Gradle, pip, npm/yarn sau Cargo
- **Chei API**: Nu sunt necesare pentru serverul local. Exemplele care apelează un serviciu AI
  pot necesita o cheie; nu o includeți niciodată în sistemul de control al versiunilor.

## Structura de bază a unui server MCP

Un server MCP include de obicei:

- **Configurarea serverului**: Configurarea portului, a autentificării și a altor setări
- **Resurse**: Date și context puse la dispoziția LLM-urilor
- **Instrumente**: Funcționalități pe care modelele le pot invoca
- **Prompturi**: Șabloane pentru generarea sau structurarea textului

În exercițiu, veți crea un server, veți înregistra un instrument și îl veți porni pentru a
gestiona solicitările. Exemplul TypeScript înregistrează și o resursă de salut
și un prompt pentru revizuirea codului.

### Cum arată o solicitare și un răspuns

SDK-ul creează pentru dvs. plicul JSON-RPC, dar este util să îl recunoașteți
atunci când citiți jurnalele sau trasele Inspector. Iată o `tools/call` solicitare pentru
`add` instrumentul pe care îl veți crea, urmată de rezultatul acestuia. Structura corespunde
transcrierii [partajate de protocol](../../../../03-GettingStarted/17-stateless-core/wire-transcript.json).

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

| Câmp | Semnificație |
| --- | --- |
| `jsonrpc`, `id` | Încadrarea JSON-RPC 2.0. Răspunsul repetă valoarea `id` solicitării, astfel încât clientul să le poată corela. O reîncercare folosește un `id`. |
| `method`, `params.name`, `params.arguments` | Ce trebuie făcut: apelați instrumentul `add` cu aceste argumente. |
| `_meta` › `protocolVersion` | Obligatoriu pentru fiecare solicitare. Serverul răspunde cu `-32022` dacă nu acceptă versiunea. |
| `_meta` › `clientCapabilities` | Obligatoriu pentru fiecare solicitare, chiar și atunci când este gol. Serverele NU TREBUIE să deducă capabilitățile din solicitările anterioare. |
| `_meta` › `clientInfo` | Opțional. Clienții AR TREBUI să îl trimită. Este autodeclarat și neverificat, deci serverele NU AR TREBUI să îl folosească pentru decizii de securitate. Credențialele se transmit prin transport, de exemplu în antetul HTTP `Authorization` , niciodată aici. |
| `result.resultType` | Obligatoriu în rezultatele pentru 2026-07-28. `complete` înseamnă că acesta este răspunsul final. |
| `result.content` | Rezultatul instrumentului. Chiar și un apel de instrument eșuat produce un rezultat, cu `isError: true`. |
| `result._meta` › `serverInfo` | Opțional. Serverele AR TREBUI să îl trimită; este autodeclarat, la fel ca `clientInfo`. |

Nu există o `initialize` negociere inițială înainte de această solicitare și nici un ID de sesiune: fiecare
solicitare conține propria versiune și propriile capabilități. Prin HTTP, aceleași valori
sunt, de asemenea, reflectate în antetele `Mcp-Method`, `Mcp-Name`și `MCP-Protocol-Version`
, pe care le veți întâlni în [HTTP cu flux de date](../06-http-streaming/README.md).
Pentru lista completă a câmpurilor per solicitare, consultați
[Câmpuri generale: `_meta`](https://modelcontextprotocol.io/specification/2026-07-28/basic#_meta).

## Testare și depanare

Înainte de a începe testarea serverului MCP, este important să înțelegeți instrumentele disponibile și cele mai bune practici de depanare. Testarea eficientă asigură comportamentul așteptat al serverului și vă ajută să identificați și să rezolvați rapid problemele. Secțiunea următoare prezintă abordările recomandate pentru validarea implementării MCP.

MCP oferă instrumente care vă ajută să testați și să depanați serverele:

- **Instrumentul Inspector**, această interfață grafică vă permite să vă conectați la server și să testați instrumentele, prompturile și resursele.
- **curl**, vă puteți conecta la server și folosind un instrument de linie de comandă precum curl sau alți clienți care pot crea și executa comenzi HTTP.

### Utilizarea MCP Inspector

Instrumentul [MCP Inspector](https://github.com/modelcontextprotocol/inspector) este un instrument vizual de testare care vă ajută să:

1. **Descoperiți capabilitățile serverului**: Detectați automat resursele, instrumentele și prompturile disponibile
2. **Testați execuția instrumentelor**: Încercați parametri diferiți și vedeți răspunsurile în timp real
3. **Vizualizați metadatele serverului**: Examinați informațiile, schemele și configurațiile serverului

```bash
# ex TypeScript, installing and running MCP Inspector
npx @modelcontextprotocol/inspector@2.18.0 node build/index.js
```

Rulați această comandă din soluția [TypeScript compilată](./solution/typescript/README.md).
Selectați în Inspector generația modernă a protocolului, apoi conectați-vă la server și
listați instrumentele acestuia. Dacă versiunea 2.18.0 nu este disponibilă în registrul npm, consultați
lecția [despre Inspector](../13-mcp-inspector/README.md#installation) pentru alternativa cu
versiunea oficială.

Această captură de ecran mai veche din Inspector 0.8.0 ilustrează un server stdio conectat:
indicatorul verde **Conectat** este vizibil. Aspectul și filele sale nu sunt un
reper pentru Inspector 2.18.0.

![Inspector 0.8.0 afișând un server stdio conectat și un indicator verde „Conectat”.](../../../../translated_images/ro/connected.73d1e042c24075d3.webp)

## Probleme obișnuite de configurare și soluții

| Problemă | Soluție posibilă |
|-------|-------------------|
| Conexiune refuzată | Verificați dacă serverul rulează și dacă portul este corect |
| Erori la executarea instrumentului | Verificați validarea parametrilor și tratarea erorilor |
| Erori de autentificare | Verificați cheile API și permisiunile |
| Erori de validare a schemei | Asigurați-vă că parametrii corespund schemei definite |
| Serverul nu pornește | Verificați dacă există conflicte de porturi sau dependențe lipsă |
| Erori CORS | Configurați antetele CORS corespunzătoare pentru solicitările între origini |
| Probleme de autentificare | Verificați valabilitatea tokenului și permisiunile |

## Dezvoltare locală

Pentru dezvoltarea locală, un client poate porni un server ca subprocess și poate
schimba mesaje prin intrarea și ieșirea standard (stdio). Soluția
[TypeScript](./solution/typescript/README.md) explică modul de creare
și de rulare. Așteaptă mesajele MCP pe stdin și nu deschide un port HTTP;
nu încercați să vă conectați la acesta folosind URL-ul unui browser.

## Crearea primului server MCP

Am parcurs [conceptele de bază](../../01-CoreConcepts/README.md) într-o lecție anterioară; acum este momentul să punem în practică aceste cunoștințe.

### Ce poate face un server

Înainte să începem să scriem cod, să ne reamintim ce poate face un server:

De exemplu, un server MCP poate:

- Accesa fișiere și baze de date locale
- Conecta la API-uri la distanță
- Efectua calcule
- Se integra cu alte instrumente și servicii
- Oferi o interfață cu utilizatorul pentru interacțiune

Acum că știm ce putem face cu el, să începem să scriem cod.

## Exercițiu: Crearea unui server

Alegeți un limbaj și urmați secțiunea corespunzătoare la fiecare pas. Pentru a crea un server:

- Instalați SDK-ul MCP.
- Creați un proiect și configurați-i structura.
- Scrieți codul serverului.
- Testați serverul.

### -1- Crearea proiectului

#### TypeScript

Folosiți [soluția TypeScript](solution/typescript/README.md)inclusă în depozit sau creați un proiect ES module nou:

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

Pentru Java, creați un proiect Spring Boot:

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

Extrageți fișierul zip:

```bash
unzip calculator-server.zip -d calculator-server
cd calculator-server
```

Adăugați următoarea configurație completă în fișierul *pom.xml* :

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

Exemplul inclus în depozit folosește Spring Boot 4.1.2, Spring AI 2.1.0, MCP Java SDK
2.2.0 și Java 25. Nu sunt necesare depozite de versiuni snapshot sau milestone.

Selectați protocolul modern autonom, furnizat la adresa `/mcp`, în
*src/main/resources/application.properties*. Nu vă bazați pe o valoare implicită a transportului și nu înlocuiți cu modul vechi Streamable HTTP bazat pe sesiuni:
Pentru serverul HTTP local, copiați fișierul inclus în depozit

```properties
spring.application.name=calculator-server
server.address=127.0.0.1

# Serve MCP over the Streamable HTTP transport at http://localhost:8080/mcp
spring.ai.mcp.server.name=calculator-server
spring.ai.mcp.server.version=1.0.0
spring.ai.mcp.server.protocol=MODERN
```

în aceeași cale de pachet în proiectul dvs. Acesta validează antetele Host și Origin
[`TransportSecurityConfig.java`](../../../../03-GettingStarted/01-first-server/solution/java/src/main/java/com/microsoft/mcp/sample/server/config/TransportSecurityConfig.java)
pentru accesul loopback. Serverul este un exemplu local, nu o implementare securizată
pentru utilizare la distanță.
Rust

#### -2- Adăugarea dependențelor

```sh
mkdir calculator-server
cd calculator-server
cargo init
```

### Acum că ați creat proiectul, să adăugăm dependențele:

TypeScript

#### Folosiți Node.js 26.14.0 LTS. Instalați SDK-ul modular, nu vechiul pachet monolitic:

Python

```sh
npm install @modelcontextprotocol/server@2.4.0 zod@^4.6.7
npm install --save-dev typescript @types/node
```

#### Pe macOS sau Linux, activați mediul cu

```sh
# Create a virtual env and install dependencies
python -m venv venv
venv\Scripts\activate
pip install "mcp[cli]>=2.3.0,<3"
```

în schimb. `source venv/bin/activate`
Java

#### Rust

```bash
./mvnw clean install -DskipTests
```

#### -3- Crearea fișierelor proiectului

```sh
cargo add rmcp@3.12.1 --features server,transport-io
cargo add serde
cargo add tokio --features rt-multi-thread
```

### TypeScript

#### Pachetul

soluției [include un fișier lock reproductibil și scripturi de compilare. Folosiți comenzile](../../../../03-GettingStarted/01-first-server/solution/typescript/package.json) , creați cu `tsconfig.json`, apoi compilați cu `src/index.ts`Python `npm run build`.

#### Creați un fișier numit

server.py *în editorul dvs.* .NET

#### Instalați pachetele NuGet necesare

această lecție folosește SDK-ul .NET 10 (Java):

```sh
dotnet add package ModelContextProtocol --version 2.4.1
dotnet add package Microsoft.Extensions.Hosting --version 10.0.15
```

#### Pentru proiectele Java Spring Boot, structura proiectului este creată automat.

Rust

#### Pentru Rust, un fișier

src *main.rs/este creat implicit când executați* . Deschideți fișierul și ștergeți codul implicit. `cargo init`-4- Scrierea codului serverului

### TypeScript

#### Importați serverul modern și punctul de intrare pentru servire. Plasați înregistrările într-o funcție de tip factory; punctul de intrare pentru servire adaugă descoperirea, metadatele per solicitare și câmpurile rezultatului transmis prin protocol.

Python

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

#### .NET

```python
# server.py

from mcp.server import MCPServer

# Create an MCP server
mcp = MCPServer("Demo")
```

#### Java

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

#### Pentru Java, creați componentele de bază ale serverului. Mai întâi, modificați clasa principală a aplicației:

src

*main/java/com/microsoft/mcp/sample/server/McpServerApplication.java/Creați serviciul calculator*:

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

src *main/java/com/microsoft/mcp/sample/server/service/CalculatorService.java/Componente de diagnosticare Java opționale*:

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
<summary>Aceste completări nu securizează serverul</summary>

pentru producție; implementarea la distanță necesită controale suplimentare.
Creați o configurație de pornire

src *main/java/com/microsoft/mcp/sample/server/config/StartupConfig.java/Creați un controler de stare de funcționare*:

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

src *main/java/com/microsoft/mcp/sample/server/controller/HealthController.java/Creați un gestionar de excepții*:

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

src *main/java/com/microsoft/mcp/sample/server/exception/GlobalExceptionHandler.java/Creați un banner personalizat*:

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

src *main/resources/banner.txt/Rust*:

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

Adăugați următorul cod la începutul fișierului *src/main.rs* . Acesta importă bibliotecile și modulele necesare pentru serverul MCP.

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

Serverul calculator va fi unul simplu, care poate aduna două numere. Să creăm o structură care să reprezinte cererea către calculator.

```rust
#[derive(Debug, serde::Deserialize, schemars::JsonSchema)]
pub struct CalculatorRequest {
    pub a: f64,
    pub b: f64,
}
```

Apoi, creați o structură care să reprezinte serverul calculator. Această structură va conține routerul de instrumente, folosit pentru înregistrarea instrumentelor.

```rust
#[derive(Debug, Clone)]
pub struct Calculator {
    tool_router: ToolRouter<Self>,
}
```

Acum putem implementa `Calculator` structura pentru a crea o nouă instanță a serverului și putem implementa handlerul serverului pentru a furniza informații despre server.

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

În cele din urmă, trebuie să implementăm funcția principală pentru a porni serverul. Această funcție va crea o instanță a structurii `Calculator` și o va servi prin intrarea standard/și ieșirea standard.

```rust
#[tokio::main]
async fn main() -> Result<(), Box<dyn Error>> {
    let service = Calculator::new().serve(stdio()).await?;
    service.waiting().await?;
    Ok(())
}
```

Serverul este acum configurat să furnizeze informații de bază despre sine. În continuare, vom adăuga un instrument pentru efectuarea adunării.

### -5- Adăugarea unui instrument și a unei resurse

Adăugați un instrument și o resursă introducând următorul cod:

#### TypeScript

În interiorul fabricii, înregistrați un instrument cu o schemă completă și un șablon de resursă:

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

Rezultatele instrumentelor conțin `content`; rezultatele resurselor conțin `contents`. SDK-ul adaugă `resultType: "complete"` la limita de transport.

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

În codul de mai sus am:

- Definit un instrument `add` care primește parametri `a` și `b`, ambii întregi.
- Creat o resursă numită `greeting` care primește parametrul `name`.

#### .NET

Adăugați acest cod în fișierul Program.cs:

```csharp
[McpServerToolType]
public static class CalculatorTool
{
    [McpServerTool, Description("Adds two numbers")]
    public static string Add(int a, int b) => $"Sum {a + b}";
}
```

#### Java

Instrumentele au fost deja create în etapa anterioară.

#### Rust

Adăugați un instrument nou în blocul `impl Calculator` :

```rust
#[tool(description = "Adds a and b")]
async fn add(
    &self,
    Parameters(CalculatorRequest { a, b }): Parameters<CalculatorRequest>,
) -> String {
    (a + b).to_string()
}
```

### -6- Codul final

Să adăugăm ultimul cod de care avem nevoie pentru a porni serverul:

#### TypeScript

Serviți fabrica în loc să configurați manual o conexiune veche. Completați `src/index.ts`:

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

Creați un fișier Program.cs cu următorul conținut:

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

Clasa completă a aplicației principale ar trebui să arate astfel:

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

Codul final pentru serverul Rust ar trebui să arate astfel:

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

### -7- Testarea serverului

Porniți serverul cu următoarea comandă:

#### TypeScript

Construiți proiectul înainte de a conecta un client:

```sh
npm run build
```

`npm start` așteaptă mesaje JSON-RPC pe stdin. În mod normal, clientul sau Inspector lansează acest proces.

#### Python

```sh
mcp run server.py
```

Serverul așteaptă un client prin stdio. Opriți-l cu Ctrl+C înainte de a porni
Inspector, care își lansează propriul proces de server.

#### .NET

Din directorul proiectului:

```sh
dotnet run
```

#### Java

```bash
./mvnw clean install -DskipTests
java -jar target/calculator-server-0.0.1-SNAPSHOT.jar
```

#### Rust

Rulați următoarele comenzi pentru a formata și porni serverul:

```sh
cargo fmt
cargo run
```

### -8- Rularea cu Inspector

Inspector este un instrument excelent, care poate porni serverul și vă permite să interacționați cu acesta pentru a testa dacă funcționează. Să-l pornim:

> [!NOTE]
> câmpul „command” poate arăta diferit, deoarece conține comanda pentru rularea unui server cu mediul de execuție specific/

#### TypeScript

Rulați Inspector 2.18.0 cu descoperirea modernă activată:

```sh
npx @modelcontextprotocol/inspector@2.18.0 --cli node build/index.js --protocol-era modern --method tools/list
```

Selectați generația protocolului **modernă** și în interfața Inspector. Clientul trebuie să fixeze `2026-07-28`; valoarea implicită a clientului SDK este cea veche.

#### Python

Din directorul care conține `server.py`, porniți versiunea fixată a Inspector:

```sh
npx @modelcontextprotocol/inspector@2.18.0 mcp run server.py
```

Dacă folosiți un instrument sau un IDE care vă permite să configurați comenzile și argumentele pentru rularea scripturilor, 
asigurați-vă că setați `python` în câmpul `Command` și `server.py` ca `Arguments`. Astfel, scriptul va rula corect.

#### .NET

Din directorul proiectului:

```sh
npx @modelcontextprotocol/inspector@2.18.0 dotnet run
```

#### Java

Asigurați-vă că serverul calculator rulează, apoi porniți Inspector:

```cmd
npx @modelcontextprotocol/inspector@2.18.0
```

În interfața web Inspector:

1. Selectați „Streamable HTTP” ca tip de transport
2. Setați adresa URL la: `http://127.0.0.1:8080/mcp`
3. Faceți clic pe „Connect”

Următoarea captură de ecran, realizată cu versiunea mai veche Inspector 0.10.2, ilustrează rezultatul unui instrument. Aceasta
arată transportul HTTP+SSE învechit, nu configurația Java actuală de mai sus.

![Inspector 0.10.2 afișând un rezultat de împărțire prin HTTP+SSE vechi.](../../../../translated_images/ro/tool.163d33e3ee307e20.webp)

În continuare, interacționați cu serverul.

Următoarele două capturi de ecran prezintă Inspector 0.8.0 cu un alt server stdio.
Acestea ilustrează doar starea conexiunii, nu configurația Java sau
aspectul actual al Inspector.

![Inspector 0.8.0 afișând un server stdio deconectat și un buton Connect.](../../../../translated_images/ro/connect.141db0b2bd05f096.webp)

1. Conectați-vă la server. Captura de ecran mai veche de mai jos afișează indicatorul verde
   **Conectat** .

   ![Inspector 0.8.0 afișând un server stdio conectat și indicatorul verde „Conectat”.](../../../../translated_images/ro/connected.73d1e042c24075d3.webp)

1. Selectați **Instrumente**, pentru a afișa lista instrumentelor, selectați `add`și completați valorile parametrilor.

   Captura de ecran stdio mai veche de mai jos ilustrează un rezultat de `add` :

   ![Inspector 0.8.0 afișând valorile de intrare 7 și 9 pentru adunare și rezultatul 16.](../../../../translated_images/ro/ran-tool.a5a6ee878c1369ec.webp)

Felicitări, ați creat și rulat primul server!

#### Rust

Pentru a rula serverul Rust cu interfața CLI MCP Inspector, folosiți următoarea comandă:

```sh
npx @modelcontextprotocol/inspector@2.18.0 --cli cargo run --protocol-era modern --method tools/call --tool-name add --tool-arg a=1 b=2
```

### SDK-uri oficiale

MCP oferă SDK-uri oficiale pentru mai multe limbaje:

- [C# SDK](https://github.com/modelcontextprotocol/csharp-sdk) - Întreținut în colaborare cu Microsoft
- [SDK Java](https://github.com/modelcontextprotocol/java-sdk) - Întreținut în colaborare cu Spring AI
- [SDK TypeScript](https://github.com/modelcontextprotocol/typescript-sdk) - Implementarea oficială TypeScript
- [SDK Python](https://github.com/modelcontextprotocol/python-sdk) - Implementarea oficială Python
- [SDK Kotlin](https://github.com/modelcontextprotocol/kotlin-sdk) - Implementarea oficială Kotlin
- [SDK Swift](https://github.com/modelcontextprotocol/swift-sdk) - Întreținut în colaborare cu Loopwork AI
- [SDK Rust](https://github.com/modelcontextprotocol/rust-sdk) - Implementarea oficială Rust

## Idei principale

- Configurarea unui mediu de dezvoltare MCP este simplă cu SDK-uri specifice limbajului
- Crearea serverelor MCP implică definirea și înregistrarea instrumentelor cu scheme clare
- Testarea și depanarea sunt esențiale pentru implementări MCP fiabile

## Verificați-vă înțelegerea

Ce se întâmplă când un client apelează un instrument al serverului? Serverul execută handlerul instrumentului
și îi returnează rezultatul clientului. Un handler sigur trebuie să valideze
datele de intrare.

## Exemple

- [Calculator Java](../samples/java/calculator/README.md)
- [Calculator .NET](../../../../03-GettingStarted/samples/csharp)
- [Calculator JavaScript](../samples/javascript/README.md)
- [Calculator TypeScript](../samples/typescript/README.md)
- [Calculator Python](../../../../03-GettingStarted/samples/python)
- [Calculator Rust](../../../../03-GettingStarted/samples/rust)

## Temă

Creați un server MCP simplu cu un instrument la alegere:

1. Implementați instrumentul în limbajul preferat (.NET, Java, Python, TypeScript sau Rust).
2. Definiți parametrii de intrare și valorile returnate.
3. Rulați instrumentul Inspector pentru a vă asigura că serverul funcționează conform așteptărilor.
4. Testați implementarea cu diverse valori de intrare.

## Soluție

[Soluție](./solution/README.md)

## Resurse suplimentare

- [Creați agenți folosind Model Context Protocol pe Azure](https://learn.microsoft.com/azure/developer/ai/intro-agents-mcp)

## Ce urmează

Următorul: [Noțiuni introductive despre clienții MCP](../02-client/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->