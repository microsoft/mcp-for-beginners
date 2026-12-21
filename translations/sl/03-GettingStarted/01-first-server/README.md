# Začetek uporabe MCP

Ta lekcija je namenjena [specifikaciji MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Raven:** Začetna. **Predvideni čas:** 45–90 minut, brez časa za namestitev.
**Predpogoj:** [Osnovni koncepti](../../01-CoreConcepts/README.md) in osnove
programiranja v izbranem jeziku.

**Pot:** [Prejšnje: Osnovni koncepti](../../01-CoreConcepts/README.md) |
[Naslednje: Ustvarjanje odjemalca](../02-client/README.md).

Dobrodošli pri prvih korakih s protokolom Model Context Protocol (MCP)! Ne glede na to, ali MCP šele spoznavate ali želite poglobiti svoje znanje, vas bo ta vodnik popeljal skozi osnovni postopek namestitve in razvoja. Spoznali boste, kako MCP omogoča nemoteno povezovanje modelov umetne inteligence z aplikacijami, in izvedeli, kako hitro pripraviti okolje za izdelavo in preizkušanje rešitev, ki uporabljajo MCP.

> Na kratko: če razvijate aplikacije z umetno inteligenco, veste, da lahko svojemu LLM dodate orodja in druge vire (velikemu jezikovnemu modelu), da bo LLM bolje obveščen. Če pa ta orodja in vire namestite na strežnik, lahko aplikacija in zmogljivosti strežnika uporablja kateri koli odjemalec/tudi brez LLM.

## Pregled

V tej lekciji boste izdelali in preizkusili osnovni strežnik MCP. V
naslednji lekciji bomo predstavili odjemalca, ki se poveže z njim.

Model Context Protocol (MCP) je odprt protokol, ki standardizira način, kako aplikacije posredujejo kontekst LLM-jem. MCP si predstavljajte kot vrata USB-C za aplikacije z umetno inteligenco – zagotavlja standardiziran način povezovanja modelov umetne inteligence z različnimi viri podatkov in orodji.

## Cilji učenja

Ob koncu te lekcije boste znali:

- Nastaviti razvojna okolja za MCP v jezikih C#, Java, Python, TypeScript in Rust
- Izdelati lokalni strežnik MCP z orodji in viri, prilagojenimi posameznemu jeziku
- Preizkusiti strežnik in odpraviti pogoste težave pri namestitvi

## Nastavitev okolja MCP

Preden začnete delati z MCP, je pomembno, da pripravite razvojno okolje in spoznate osnovni potek dela. V tem razdelku so opisani začetni koraki nastavitve, ki vam bodo olajšali začetek uporabe MCP.

### Predpogoji

Preden se lotite razvoja za MCP, poskrbite, da imate:

- **Razvojno okolje**: za izbrani jezik (C#, Java, Python, TypeScript ali Rust)
- **IDE/Urejevalnik**: Visual Studio, Visual Studio Code, IntelliJ, Eclipse, PyCharm ali kateri koli sodoben urejevalnik kode
- **Upravitelji paketov**: NuGet, Maven/Gradle, pip, npm/yarn ali Cargo
- **Ključi API**: Za lokalni strežnik niso potrebni. Primeri, ki kličejo storitev
  umetne inteligence, lahko zahtevajo ključ; nikoli ga ne dodajte v sistem za nadzor različic izvorne kode.

## Osnovna struktura strežnika MCP

Strežnik MCP običajno vključuje:

- **Konfiguracija strežnika**: Nastavitev vrat, preverjanja pristnosti in drugih možnosti
- **Viri**: Podatki in kontekst, ki so na voljo LLM-jem
- **Orodja**: Funkcionalnosti, ki jih lahko prikličejo modeli
- **Pozivi**: Predloge za ustvarjanje ali strukturiranje besedila

V vaji boste ustvarili strežnik, registrirali orodje in ga zagnali, da bo
obravnaval zahteve. Primer TypeScript registrira tudi vir za pozdrav
in poziv za pregled kode.

### Kako sta videti ena zahteva in en odgovor

SDK za vas sestavi ovoj JSON-RPC, vendar je koristno, da ga prepoznate,
ko pregledujete dnevnike ali sledi Inspectorja. Tukaj je `tools/call` zahteva za
`add` orodje, ki ga boste izdelali, in njen rezultat. Oblika se ujema s
skupnim [prepisom komunikacije](../../../../03-GettingStarted/17-stateless-core/wire-transcript.json).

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

| Polje | Pomen |
| --- | --- |
| `jsonrpc`, `id` | Ovojnica JSON-RPC 2.0. Odgovor ponovi ID zahteve, `id` da ga lahko odjemalec poveže z zahtevo. Pri ponovnem poskusu se uporabi nov `id`. |
| `method`, `params.name`, `params.arguments` | Dejanje: pokličite orodje `add` s temi argumenti. |
| `_meta` › `protocolVersion` | Obvezno pri vsaki zahtevi. Strežnik odgovori z `-32022` če različice ne podpira. |
| `_meta` › `clientCapabilities` | Obvezno pri vsaki zahtevi, tudi če je prazno. Strežniki NE SMEJO sklepati o zmogljivostih na podlagi prejšnjih zahtev. |
| `_meta` › `clientInfo` | Izbirno. Odjemalci NAJ ga pošljejo. Podatek sporoči odjemalec sam in ni preverjen, zato ga strežniki NE SMEJO uporabiti za varnostne odločitve. Poverilnice se pošiljajo prek transporta, na primer v glavi HTTP `Authorization` in ne tukaj. |
| `result.resultType` | Obvezno v rezultatih za različico 2026-07-28. `complete` pomeni, da je to končni odgovor. |
| `result.content` | Izhod orodja. Tudi neuspešen klic orodja vrne rezultat, ki vsebuje `isError: true`. |
| `result._meta` › `serverInfo` | Izbirno. Strežniki NAJ ga pošljejo; tako kot `clientInfo`. |

Pred to zahtevo ni `initialize` rokovanja, prav tako ni ID-ja seje: vsaka
zahteva vsebuje svojo različico in zmogljivosti. Pri uporabi HTTP so iste vrednosti
zrcaljene tudi v glavah `Mcp-Method`, `Mcp-Name`in `MCP-Protocol-Version`
, s katerimi se boste seznanili v lekciji o [pretakanju HTTP](../06-http-streaming/README.md).
Celoten seznam polj za posamezno zahtevo najdete v razdelku
[Splošna polja: `_meta`](https://modelcontextprotocol.io/specification/2026-07-28/basic#_meta).

## Preizkušanje in odpravljanje napak

Preden začnete preizkušati strežnik MCP, je pomembno, da poznate razpoložljiva orodja in dobre prakse za odpravljanje napak. Učinkovito preizkušanje zagotavlja pričakovano delovanje strežnika ter vam pomaga hitro prepoznati in odpraviti težave. V nadaljevanju so opisani priporočeni načini preverjanja vaše izvedbe MCP.

MCP ponuja orodja za preizkušanje strežnikov in odpravljanje napak v njih:

- **Orodje Inspector**, ta grafični vmesnik omogoča povezavo s strežnikom ter preizkušanje orodij, pozivov in virov.
- **curl**, s strežnikom se lahko povežete tudi z orodjem ukazne vrstice, kot je curl, ali z drugimi odjemalci, ki lahko sestavljajo in izvajajo zahteve HTTP.

### Uporaba MCP Inspectorja

Orodje [MCP Inspector](https://github.com/modelcontextprotocol/inspector) je vizualno orodje za preizkušanje, ki vam pomaga:

1. **Odkriti zmogljivosti strežnika**: Samodejno zaznati razpoložljive vire, orodja in pozive
2. **Preizkusiti izvajanje orodij**: Preizkusiti različne parametre in si sproti ogledati odgovore
3. **Ogledati si metapodatke strežnika**: Pregledati informacije o strežniku, sheme in konfiguracije

```bash
# ex TypeScript, installing and running MCP Inspector
npx @modelcontextprotocol/inspector@2.18.0 node build/index.js
```

To zaženite iz pripravljene [rešitve TypeScript](./solution/typescript/README.md).
V Inspectorju izberite sodobno obdobje protokola, nato se povežite s strežnikom in
izpišite njegova orodja. Če različica 2.18.0 ni na voljo v vašem registru npm, si oglejte
lekcijo o [Inspectorju](../13-mcp-inspector/README.md#installation) za
alternativo z uradno izdajo.

Ta starejši posnetek zaslona Inspectorja 0.8.0 prikazuje povezan strežnik stdio:
viden je zeleni **indikator »Connected«** . Njegova postavitev in zavihki niso
referenca za Inspector 2.18.0.

![Inspector 0.8.0 s povezanim strežnikom stdio in zelenim indikatorjem »Connected«.](../../../../translated_images/sl/connected.73d1e042c24075d3.webp)

## Pogoste težave pri nastavitvi in rešitve

| Težava | Možna rešitev |
|-------|-------------------|
| Povezava zavrnjena | Preverite, ali strežnik deluje in ali so vrata pravilna |
| Napake pri izvajanju orodja | Preglejte preverjanje parametrov in obravnavo napak |
| Napake pri preverjanju pristnosti | Preverite ključe API in dovoljenja |
| Napake pri preverjanju sheme | Poskrbite, da se parametri ujemajo z določeno shemo |
| Strežnik se ne zažene | Preverite, ali so vrata zasedena oziroma ali manjkajo odvisnosti |
| Napake CORS | Nastavite ustrezne glave CORS za zahteve iz drugih izvorov |
| Težave s preverjanjem pristnosti | Preverite veljavnost žetona in dovoljenja |

## Lokalni razvoj

Pri lokalnem razvoju lahko odjemalec zažene strežnik kot podproces in
izmenjuje sporočila prek standardnega vhoda in izhoda (stdio). Rešitev
[TypeScript](./solution/typescript/README.md) pojasnjuje, kako ga zgraditi
in zagnati. Čaka na sporočila MCP na stdin in ne odpre vrat HTTP;
zato se z njim ne poskušajte povezati prek URL-ja v brskalniku.

## Izdelava prvega strežnika MCP

Obravnavali smo [osnovne koncepte](../../01-CoreConcepts/README.md) v prejšnji lekciji; zdaj je čas, da pridobljeno znanje uporabite v praksi.

### Kaj zmore strežnik

Preden začnemo pisati kodo, se spomnimo, kaj zmore strežnik:

Strežnik MCP lahko na primer:

- Dostopa do lokalnih datotek in podatkovnih zbirk
- Povezuje se z oddaljenimi API-ji
- Izvaja izračune
- Se povezuje z drugimi orodji in storitvami
- Ponuja uporabniški vmesnik za interakcijo

Zdaj, ko vemo, kaj lahko z njim počnemo, se lotimo kodiranja.

## Vaja: Ustvarjanje strežnika

Izberite en jezik in pri vsakem koraku sledite ustreznemu razdelku. Ustvarite strežnik tako, da:

- Namestite SDK MCP.
- Ustvarite projekt in nastavite njegovo strukturo.
- Napišete kodo strežnika.
- Preizkusite strežnik.

### -1- Ustvarite projekt

#### TypeScript

Uporabite vključeno rešitev [TypeScript](solution/typescript/README.md)ali ustvarite nov projekt z modulom ES:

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

Za Java ustvarite projekt Spring Boot:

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

Razširite datoteko zip:

```bash
unzip calculator-server.zip -d calculator-server
cd calculator-server
```

V datoteko *pom.xml* dodajte naslednjo celotno konfiguracijo:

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

Priloženi primer uporablja Spring Boot 4.1.2, Spring AI 2.1.0, MCP Java SDK
2.2.0 in Java 25. Repozitoriji za posnetke ali mejnike niso potrebni.

Izberite samostojni sodobni protokol, ki je na voljo na naslovu `/mcp`, v datoteki
*src/main/resources/application.properties*. Ne zanašajte se na privzeti transport in ne uporabljajte starega načina Streamable HTTP, ki temelji na sejah:
uporabite samostojni način Streamable HTTP:

```properties
spring.application.name=calculator-server
server.address=127.0.0.1

# Serve MCP over the Streamable HTTP transport at http://localhost:8080/mcp
spring.ai.mcp.server.name=calculator-server
spring.ai.mcp.server.version=1.0.0
spring.ai.mcp.server.protocol=MODERN
```

Za lokalni strežnik HTTP kopirajte vključeno datoteko
[`TransportSecurityConfig.java`](../../../../03-GettingStarted/01-first-server/solution/java/src/main/java/com/microsoft/mcp/sample/server/config/TransportSecurityConfig.java)
na isto pot paketa v svojem projektu. Preverja glavi Host in Origin
za dostop prek povratne zanke. Strežnik je lokalni primer, ne pa zavarovana
namestitev na oddaljenem strežniku.

#### Rust

```sh
mkdir calculator-server
cd calculator-server
cargo init
```

### -2- Dodajte odvisnosti

Ko ustvarite projekt, dodajte še odvisnosti:

#### TypeScript

Uporabite Node.js 26.14.0 LTS. Namestite razdeljeni SDK in ne zastarelega monolitnega paketa:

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

V macOS ali Linux aktivirajte okolje z ukazom `source venv/bin/activate`
namesto tega.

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

### -3- Ustvarite projektne datoteke

#### TypeScript

Paket [rešitve](../../../../03-GettingStarted/01-first-server/solution/typescript/package.json) vsebuje ponovljivo datoteko za zaklepanje odvisnosti in skripte za gradnjo. Uporabite njegov ukaz `tsconfig.json`, ustvarite projekt z ukazom `src/index.ts`in ga zgradite z ukazom `npm run build`.

#### Python

V urejevalniku ustvarite datoteko z imenom *server.py* .

#### .NET

Namestite zahtevane pakete NuGet (ta lekcija uporablja SDK .NET 10):

```sh
dotnet add package ModelContextProtocol --version 2.4.1
dotnet add package Microsoft.Extensions.Hosting --version 10.0.15
```

#### Java

Pri projektih Java Spring Boot se struktura projekta ustvari samodejno.

#### Rust

V Rustu se datoteka *src/main.rs* privzeto ustvari, ko zaženete `cargo init`. Odprite datoteko in izbrišite privzeto kodo.

### -4- Ustvarite kodo strežnika

#### TypeScript

Uvozite sodobni strežnik in vstopno točko za streženje. Registracije umestite v tovarniško funkcijo; vstopna točka za streženje doda odkrivanje, metapodatke za vsako zahtevo in polja rezultatov v komunikacijskem formatu.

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

Za Java ustvarite osnovne komponente strežnika. Najprej spremenite glavni razred aplikacije:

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

Ustvarite storitev kalkulatorja *src/main/java/com/microsoft/mcp/sample/server/service/CalculatorService.java*:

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
<summary>Izbirne diagnostične komponente za Java</summary>

Te dopolnitve strežnika ne zavarujejo
za produkcijsko uporabo; oddaljena namestitev zahteva dodatne varnostne ukrepe.

Ustvarite konfiguracijo ob zagonu *src/main/java/com/microsoft/mcp/sample/server/config/StartupConfig.java*:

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

Ustvarite krmilnik za preverjanje stanja *src/main/java/com/microsoft/mcp/sample/server/controller/HealthController.java*:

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

Ustvarite obravnavo izjem *src/main/java/com/microsoft/mcp/sample/server/exception/GlobalExceptionHandler.java*:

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

Ustvarite pasico po meri *src/main/resources/banner.txt*:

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

Dodajte naslednjo kodo na vrh datoteke *src/main.rs* datoteke. Ta uvozi potrebne knjižnice in module za vaš strežnik MCP.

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

Strežnik kalkulatorja bo preprost in bo znal sešteti dve števili. Ustvarimo strukturo, ki predstavlja zahtevo kalkulatorja.

```rust
#[derive(Debug, serde::Deserialize, schemars::JsonSchema)]
pub struct CalculatorRequest {
    pub a: f64,
    pub b: f64,
}
```

Nato ustvarite strukturo, ki predstavlja strežnik kalkulatorja. Ta struktura bo vsebovala usmerjevalnik orodij, ki se uporablja za registracijo orodij.

```rust
#[derive(Debug, Clone)]
pub struct Calculator {
    tool_router: ToolRouter<Self>,
}
```

Zdaj lahko implementiramo `Calculator` strukturo, da ustvarimo nov primerek strežnika, in implementiramo obravnavalnik strežnika, ki posreduje informacije o strežniku.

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

Na koncu moramo implementirati glavno funkcijo za zagon strežnika. Ta funkcija bo ustvarila primerek strukture `Calculator` in ga servirala prek standardnega vhoda/in izhoda.

```rust
#[tokio::main]
async fn main() -> Result<(), Box<dyn Error>> {
    let service = Calculator::new().serve(stdio()).await?;
    service.waiting().await?;
    Ok(())
}
```

Strežnik je zdaj nastavljen tako, da posreduje osnovne informacije o sebi. Nato bomo dodali orodje za seštevanje.

### -5- Dodajanje orodja in vira

Orodje in vir dodajte z naslednjo kodo:

#### TypeScript

V tovarni registrirajte orodje s popolno shemo in predlogo vira:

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

Rezultati orodij vsebujejo `content`; rezultati virov vsebujejo `contents`. SDK doda `resultType: "complete"` na meji prenosa.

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

V zgornji kodi smo:

- Določili orodje `add` ki sprejema parametre `a` in `b`, ki sta oba cela števila.
- Ustvarili vir z imenom `greeting` ki sprejema parameter `name`.

#### .NET

To dodajte v datoteko Program.cs:

```csharp
[McpServerToolType]
public static class CalculatorTool
{
    [McpServerTool, Description("Adds two numbers")]
    public static string Add(int a, int b) => $"Sum {a + b}";
}
```

#### Java

Orodja so bila ustvarjena že v prejšnjem koraku.

#### Rust

Dodajte novo orodje znotraj bloka `impl Calculator` :

```rust
#[tool(description = "Adds a and b")]
async fn add(
    &self,
    Parameters(CalculatorRequest { a, b }): Parameters<CalculatorRequest>,
) -> String {
    (a + b).to_string()
}
```

### -6- Končna koda

Dodajmo še zadnjo kodo, ki jo potrebujemo za zagon strežnika:

#### TypeScript

Servirajte tovarno namesto ročnega povezovanja z zastarelo povezavo. Dopolnite `src/index.ts`:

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

Ustvarite datoteko Program.cs z naslednjo vsebino:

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

Celoten razred glavne aplikacije naj bo videti takole:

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

Končna koda strežnika Rust naj bo videti takole:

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

### -7- Preizkus strežnika

Zaženite strežnik z naslednjim ukazom:

#### TypeScript

Pred povezovanjem odjemalca izvedite gradnjo:

```sh
npm run build
```

`npm start` čaka na JSON-RPC na stdin. Odjemalec ali Inspector običajno sam zažene ta proces.

#### Python

```sh
mcp run server.py
```

Strežnik čaka na odjemalca prek stdio. Ustavite ga s Ctrl+C, preden zaženete
Inspector, ki zažene lasten proces strežnika.

#### .NET

V imeniku projekta:

```sh
dotnet run
```

#### Java

```bash
./mvnw clean install -DskipTests
java -jar target/calculator-server-0.0.1-SNAPSHOT.jar
```

#### Rust

Za formatiranje in zagon strežnika izvedite naslednje ukaze:

```sh
cargo fmt
cargo run
```

### -8- Zagon z Inspectorjem

Inspector je odlično orodje, ki lahko zažene vaš strežnik in omogoča interakcijo z njim, da lahko preverite, ali deluje. Zaženimo ga:

> [!NOTE]
> v polju »command« je lahko prikazano nekaj drugega, saj vsebuje ukaz za zagon strežnika z vašim konkretnim izvajalnim okoljem/

#### TypeScript

Zaženite Inspector 2.18.0 z omogočenim sodobnim odkrivanjem:

```sh
npx @modelcontextprotocol/inspector@2.18.0 --cli node build/index.js --protocol-era modern --method tools/list
```

Izberite obdobje protokola **moderno** tudi v uporabniškem vmesniku Inspectorja. Odjemalec mora določiti `2026-07-28`; privzeta nastavitev odjemalca SDK je zastarela različica.

#### Python

V imeniku, ki vsebuje `server.py`, zaženite določeno različico Inspectorja:

```sh
npx @modelcontextprotocol/inspector@2.18.0 mcp run server.py
```

Če uporabljate orodje ali IDE, ki omogoča nastavitev ukazov in argumentov za zagon skriptov, 
nastavite `python` v polju `Command` in `server.py` kot `Arguments`. Tako zagotovite pravilno izvajanje skripta.

#### .NET

V imeniku projekta:

```sh
npx @modelcontextprotocol/inspector@2.18.0 dotnet run
```

#### Java

Prepričajte se, da strežnik kalkulatorja deluje, nato zaženite Inspector:

```cmd
npx @modelcontextprotocol/inspector@2.18.0
```

V spletnem vmesniku Inspectorja:

1. Kot vrsto prenosa izberite »Streamable HTTP«
2. Za URL nastavite: `http://127.0.0.1:8080/mcp`
3. Kliknite »Connect«

Naslednji starejši posnetek zaslona Inspectorja 0.10.2 prikazuje rezultat orodja. Prikazuje
opuščeni prenos HTTP+SSE, ne pa trenutno uporabljene nastavitve Java zgoraj.

![Inspector 0.10.2 prikazuje rezultat deljenja prek starejšega HTTP+SSE.](../../../../translated_images/sl/tool.163d33e3ee307e20.webp)

Nato izvedite interakcijo s strežnikom.

Naslednja dva posnetka zaslona prikazujeta Inspector 0.8.0 z drugim strežnikom stdio.
Prikazujeta samo stanje povezave, ne pa konfiguracije Java ali
trenutne postavitve Inspectorja.

![Inspector 0.8.0 prikazuje nepovezan strežnik stdio in gumb Connect.](../../../../translated_images/sl/connect.141db0b2bd05f096.webp)

1. Povežite se s strežnikom. Spodnji starejši posnetek zaslona prikazuje zeleni
   **Connected** indikator.

   ![Inspector 0.8.0 prikazuje povezan strežnik stdio in zeleni indikator Connected.](../../../../translated_images/sl/connected.73d1e042c24075d3.webp)

1. Izberite **Tools**, za prikaz seznama orodij, izberite `add`in izpolnite vrednosti parametrov.

   Spodnji starejši posnetek zaslona stdio prikazuje `add` rezultat:

   ![Inspector 0.8.0 prikazuje vhodni vrednosti 7 in 9 za seštevanje ter rezultat 16.](../../../../translated_images/sl/ran-tool.a5a6ee878c1369ec.webp)

Čestitamo, uspelo vam je ustvariti in zagnati svoj prvi strežnik!

#### Rust

Za zagon strežnika Rust z vmesnikom ukazne vrstice MCP Inspector uporabite naslednji ukaz:

```sh
npx @modelcontextprotocol/inspector@2.18.0 --cli cargo run --protocol-era modern --method tools/call --tool-name add --tool-arg a=1 b=2
```

### Uradni SDK-ji

MCP ponuja uradne SDK-je za več jezikov:

- [C# SDK](https://github.com/modelcontextprotocol/csharp-sdk) - Vzdržuje se v sodelovanju z Microsoftom
- [SDK za Java](https://github.com/modelcontextprotocol/java-sdk) - Vzdržuje se v sodelovanju s Spring AI
- [SDK za TypeScript](https://github.com/modelcontextprotocol/typescript-sdk) - Uradna implementacija za TypeScript
- [SDK za Python](https://github.com/modelcontextprotocol/python-sdk) - Uradna implementacija za Python
- [SDK za Kotlin](https://github.com/modelcontextprotocol/kotlin-sdk) - Uradna implementacija za Kotlin
- [SDK za Swift](https://github.com/modelcontextprotocol/swift-sdk) - Vzdržuje se v sodelovanju z Loopwork AI
- [SDK za Rust](https://github.com/modelcontextprotocol/rust-sdk) - Uradna implementacija za Rust

## Ključne ugotovitve

- Nastavitev razvojnega okolja MCP je preprosta z jezikovno specifičnimi SDK-ji
- Izdelava strežnikov MCP vključuje ustvarjanje in registracijo orodij z jasnimi shemami
- Preizkušanje in odpravljanje napak sta ključnega pomena za zanesljive implementacije MCP

## Preverite svoje razumevanje

Kaj se zgodi, ko odjemalec pokliče orodje strežnika? Strežnik zažene obravnavalnik orodja
in njegov rezultat vrne odjemalcu. Varni obravnavalnik mora preveriti
vhodne podatke.

## Primeri

- [Kalkulator Java](../samples/java/calculator/README.md)
- [Kalkulator .NET](../../../../03-GettingStarted/samples/csharp)
- [Kalkulator JavaScript](../samples/javascript/README.md)
- [Kalkulator TypeScript](../samples/typescript/README.md)
- [Kalkulator Python](../../../../03-GettingStarted/samples/python)
- [Kalkulator Rust](../../../../03-GettingStarted/samples/rust)

## Naloga

Ustvarite preprost strežnik MCP z orodjem po lastni izbiri:

1. Implementirajte orodje v želenem jeziku (.NET, Java, Python, TypeScript ali Rust).
2. Določite vhodne parametre in vrnjene vrednosti.
3. Zaženite orodje Inspector in preverite, ali strežnik deluje po pričakovanjih.
4. Preizkusite implementacijo z različnimi vhodnimi podatki.

## Rešitev

[Rešitev](./solution/README.md)

## Dodatni viri

- [Izdelava agentov s protokolom Model Context Protocol v Azure](https://learn.microsoft.com/azure/developer/ai/intro-agents-mcp)

## Kaj sledi

Naprej: [Uvod v odjemalce MCP](../02-client/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Omejitev odgovornosti**:
Ta dokument je bil preveden z uporabo AI prevajalske storitve [Co-op Translator](https://github.com/Azure/co-op-translator). Čeprav si prizadevamo za natančnost, vas prosimo, da upoštevate, da avtomatizirani prevodi lahko vsebujejo napake ali netočnosti. Izvirni dokument v njegovem izvirnem jeziku je treba obravnavati kot avtoritativni vir. Za kritične informacije je priporočljiv strokovni človeški prevod. Ne odgovarjamo za morebitna nesporazume ali napačne interpretacije, ki izhajajo iz uporabe tega prevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->