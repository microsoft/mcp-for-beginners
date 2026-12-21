# MCP-ga alustamine

See õppetund käsitleb [MCP spetsifikatsiooni 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Tase:** Algaja. **Eeldatav kestus:** 45–90 minutit, seadistusaega arvestamata.
**Eeldused:** [Põhimõisted](../../01-CoreConcepts/README.md) ja valitud keele algteadmised
.

**Teekond:** [Eelmine: Põhimõisted](../../01-CoreConcepts/README.md) |
[Järgmine: Kliendi loomine](../02-client/README.md).

Tere tulemast Model Context Protocoli esimestele sammudele (MCP)! Olenemata sellest, kas tutvud MCP-ga esimest korda või soovid oma teadmisi süvendada, juhendab see juhend sind vajalike seadistus- ja arendustoimingute käigus. Saad teada, kuidas MCP võimaldab tehisintellekti mudelite ja rakenduste sujuvat lõimimist ning kuidas keskkond kiiresti MCP-lahenduste loomiseks ja testimiseks valmis seada.

> Lühidalt: kui lood tehisintellekti rakendusi, tead, et saad LLM-ile lisada tööriistu ja muid ressursse (suure keelemudeli), et muuta LLM teadmiste poolest võimekamaks. Kui aga paigutad need tööriistad ja ressursid serverisse, saavad rakenduse ja serveri võimalusi kasutada kõik kliendid,/ka ilma LLM-ita.

## Ülevaade

Selles õppetunnis juhendatakse sind lihtsa MCP-serveri loomisel ja testimisel. Järgmises
õppetunnis tutvustatakse sellega ühenduvat klienti.

Model Context Protocol (MCP) on avatud protokoll, mis standardib viisi, kuidas rakendused annavad LLM-idele konteksti. Mõtle MCP-st kui tehisintellekti rakenduste USB-C-pordist – see pakub standardset viisi tehisintellekti mudelite ühendamiseks eri andmeallikate ja tööriistadega.

## Õpieesmärgid

Selle õppetunni lõpuks oskad:

- seadistada MCP arenduskeskkonna keeltes C#, Java, Python, TypeScript ja Rust
- luua kohaliku MCP-serveri koos keelepõhiste tööriistade ja ressurssidega
- serverit testida ja levinud seadistusprobleeme lahendada

## MCP-keskkonna seadistamine

Enne MCP-ga töötamise alustamist on oluline ette valmistada arenduskeskkond ja mõista põhitöövoogu. Selles jaotises tutvustatakse esialgseid seadistustoiminguid, et MCP-ga alustamine sujuks tõrgeteta.

### Eeldused

Enne MCP arendusse süvenemist veendu, et sul on olemas:

- **Arenduskeskkond**: Valitud keele jaoks (C#, Java, Python, TypeScript või Rust)
- **IDE/Redaktor**: Visual Studio, Visual Studio Code, IntelliJ, Eclipse, PyCharm või mõni tänapäevane koodiredaktor
- **Paketihaldurid**: NuGet, Maven/Gradle, pip, npm/yarn või Cargo
- **API-võtmed**: Kohaliku serveri jaoks pole neid vaja. Tehisintellekti
  teenust kasutavad näited võivad võtit vajada; ära lisa seda kunagi lähtekoodihoidlasse.

## MCP-serveri põhistruktuur

MCP-server sisaldab tavaliselt järgmist:

- **Serveri konfiguratsioon**: Pordi, autentimise ja muude seadete seadistamine
- **Ressursid**: LLM-idele kättesaadavaks tehtavad andmed ja kontekst
- **Tööriistad**: Funktsioonid, mida mudelid saavad käivitada
- **Viibad**: Teksti loomiseks või struktureerimiseks mõeldud mallid

Harjutuses lood serveri, registreerid tööriista ja käivitad selle päringute
käsitlemiseks. TypeScripti näites registreeritakse ka tervitusressurss
ja koodiülevaatuse viip.

### Kuidas näeb välja üks päring ja vastus

SDK koostab sinu eest JSON-RPC ümbrise, kuid logide või Inspectori jälgede
lugemisel on kasulik see ära tunda. Siin on `tools/call` loodava tööriista
`add` päring ja sellele järgnev tulemus. Struktuur vastab
kursuse [ühisele juhtmeprotokolli transkriptsioonile](../../../../03-GettingStarted/17-stateless-core/wire-transcript.json).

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

| Väli | Tähendus |
| --- | --- |
| `jsonrpc`, `id` | JSON-RPC 2.0 raamistik. Vastuses korratakse päringu `id` väärtust, et klient saaks need siduda. Uuesti proovimisel kasutatakse uut `id`. |
| `method`, `params.name`, `params.arguments` | Tegevus: käivita `add` tööriist nende argumentidega. |
| `_meta` › `protocolVersion` | Iga päringu korral kohustuslik. Kui server versiooni ei toeta, vastab ta `-32022` . |
| `_meta` › `clientCapabilities` | Kohustuslik iga päringu korral, ka siis, kui see on tühi. Serverid EI TOHI varasematest päringutest tuletada võimalusi. |
| `_meta` › `clientInfo` | Valikuline. Kliendid PEAKSID selle saatma. See on kasutaja enda teatatud ja kontrollimata, seega serverid EI PEAKS seda turvaotsuste tegemisel kasutama. Mandaadid edastatakse transpordikihis, näiteks HTTP `Authorization` päises, mitte siin. |
| `result.resultType` | Kohustuslik 2026-07-28 tulemustes. `complete` tähendab, et tegemist on lõpliku vastusega. |
| `result.content` | Tööriista väljund. Ka nurjunud tööriistakutse tagastab tulemuse, milles on `isError: true`. |
| `result._meta` › `serverInfo` | Valikuline. Serverid PEAKSID selle saatma; see on kasutaja enda teatatud, nagu `clientInfo`. |

Enne seda päringut ei toimu `initialize` käepigistust ega määrata seansi ID-d: iga
päring sisaldab oma versiooni ja võimalusi. HTTP korral kajastatakse samad väärtused
ka `Mcp-Method`, `Mcp-Name`ja `MCP-Protocol-Version`
päistes, millega tutvud jaotises [HTTP voogedastus](../06-http-streaming/README.md).
Päringupõhiste väljade täieliku loendi leiad jaotisest
[Üldväljad: `_meta`](https://modelcontextprotocol.io/specification/2026-07-28/basic#_meta).

## Testimine ja silumine

Enne MCP-serveri testimise alustamist on oluline mõista saadaolevaid tööriistu ja silumise häid tavasid. Tõhus testimine tagab, et server käitub ootuspäraselt, ning aitab probleeme kiiresti tuvastada ja lahendada. Järgmises jaotises kirjeldatakse MCP teostuse kontrollimiseks soovitatavaid meetodeid.

MCP pakub serverite testimiseks ja silumiseks tööriistu:

- **Inspectori tööriist**, see graafiline liides võimaldab luua ühenduse serveriga ning testida selle tööriistu, viipasid ja ressursse.
- **curl**, serveriga saab ühenduse luua ka käsureatööriistaga curl või muu kliendiga, millega saab HTTP-päringuid luua ja käivitada.

### MCP Inspectori kasutamine

Tööriist [MCP Inspector](https://github.com/modelcontextprotocol/inspector) on visuaalne testimistööriist, mis aitab sul:

1. **serveri võimalusi tuvastada**: saada automaatselt teada saadaolevad ressursid, tööriistad ja viibad
2. **tööriistade käivitamist testida**: proovida eri parameetreid ja näha vastuseid reaalajas
3. **serveri metaandmeid vaadata**: uurida serveri teavet, skeeme ja konfiguratsioone

```bash
# ex TypeScript, installing and running MCP Inspector
npx @modelcontextprotocol/inspector@2.18.0 node build/index.js
```

Käivita see valmis ehitatud [TypeScripti lahendusest](./solution/typescript/README.md).
Vali Inspectoris tänapäevane protokolliversioon, loo seejärel serveriga ühendus ja
loetle selle tööriistad. Kui npm-i registris pole versiooni 2.18.0 saadaval, vaata
jaotist [Inspectori õppetund](../13-mcp-inspector/README.md#installation) ametliku väljalaske
alternatiivi kohta.

See vana Inspectori 0.8.0 kuvatõmmis näitab ühendatud stdio-serverit:
näha on roheline **ühenduse loodud** indikaator. Selle paigutus ja vahekaardid ei ole
Inspectori 2.18.0 juhendmaterjal.

![Inspector 0.8.0, kus on näha ühendatud stdio-server ja roheline ühenduse loomise indikaator.](../../../../translated_images/et/connected.73d1e042c24075d3.webp)

## Levinud seadistusprobleemid ja lahendused

| Probleem | Võimalik lahendus |
|-------|-------------------|
| Ühendusest keelduti | Kontrolli, kas server töötab ja port on õige |
| Tööriista käivitamise vead | Vaata üle parameetrite valideerimine ja veakäsitlus |
| Autentimise nurjumine | Kontrolli API-võtmeid ja õigusi |
| Skeemi valideerimise vead | Veendu, et parameetrid vastavad määratletud skeemile |
| Server ei käivitu | Kontrolli, ega pordid pole konfliktis ja sõltuvused pole puudu |
| CORS-i vead | Seadista nõuetekohased CORS-päised päritoluüleste päringute jaoks |
| Autentimise probleemid | Kontrolli loa kehtivust ja õigusi |

## Kohalik arendus

Kohalikus arenduses saab klient käivitada serveri alamprotsessina ja
vahetada sõnumeid standardse sisendi ja väljundi kaudu (stdio).
[TypeScripti lahendus](./solution/typescript/README.md) selgitab, kuidas seda luua
ja käivitada. See ootab MCP-sõnumeid stdin-ist ega ava HTTP-porti;
ära proovi sellega brauseri URL-i kaudu ühendust luua.

## Esimese MCP-serveri loomine

Oleme käsitlenud [põhimõisteid](../../01-CoreConcepts/README.md) eelmises õppetunnis; nüüd on aeg need teadmised rakendada.

### Mida server teha saab

Enne koodi kirjutamist tuletame meelde, mida server teha saab:

MCP-server saab näiteks:

- pääseda ligi kohalikele failidele ja andmebaasidele
- ühenduda kaug-API-dega
- teha arvutusi
- lõimuda teiste tööriistade ja teenustega
- pakkuda suhtlemiseks kasutajaliidest

Hästi, nüüd kui teame, mida serveriga teha saab, hakkame koodi kirjutama.

## Harjutus: serveri loomine

Vali üks keel ja järgi selle jaotist igas etapis. Serveri loomiseks:

- Paigalda MCP SDK.
- Loo projekt ja seadista selle struktuur.
- Kirjuta serveri kood.
- Testi serverit.

### -1- Projekti loomine

#### TypeScript

Kasuta hoidlas olevat [TypeScripti lahendust](solution/typescript/README.md)või loo uus ES-mooduli projekt:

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

Java jaoks loo Spring Booti projekt:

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

Paki ZIP-fail lahti:

```bash
unzip calculator-server.zip -d calculator-server
cd calculator-server
```

Lisa oma *pom.xml* faili järgmine täielik konfiguratsioon:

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

Hoidlas olev näidis kasutab Spring Booti 4.1.2, Spring AI 2.1.0, MCP Java SDK-d
2.2.0 ja Java 25. Snapshot- ega milestone-hoidlaid pole vaja.

Vali iseseisev tänapäevane protokoll, mida pakutakse aadressil `/mcp`, failis
*src/main/resources/application.properties*. Ära tugine transpordi
vaikeseadetele ega asenda seda päranduseks olevat seansipõhist Streamable HTTP režiimi:

```properties
spring.application.name=calculator-server
server.address=127.0.0.1

# Serve MCP over the Streamable HTTP transport at http://localhost:8080/mcp
spring.ai.mcp.server.name=calculator-server
spring.ai.mcp.server.version=1.0.0
spring.ai.mcp.server.protocol=MODERN
```

Kohaliku HTTP-serveri jaoks kopeeri hoidlas olev
[`TransportSecurityConfig.java`](../../../../03-GettingStarted/01-first-server/solution/java/src/main/java/com/microsoft/mcp/sample/server/config/TransportSecurityConfig.java)
oma projekti samale paketiteele. See valideerib loopback-ühenduse jaoks Host- ja Origin-päiseid. Server on kohalik näidis, mitte turvaline kaug-
juurutus.
Rust

#### -2- Sõltuvuste lisamine

```sh
mkdir calculator-server
cd calculator-server
cargo init
```

### Nüüd, kui projekt on loodud, lisame järgmisena sõltuvused:

TypeScript

#### Kasuta Node.js 26.14.0 LTS-i. Paigalda tükeldatud SDK, mitte päranduseks olevat monoliitset paketti:

Python

```sh
npm install @modelcontextprotocol/server@2.4.0 zod@^4.6.7
npm install --save-dev typescript @types/node
```

#### macOS-is või Linuxis aktiveeri keskkond hoopis käsuga

```sh
# Create a virtual env and install dependencies
python -m venv venv
venv\Scripts\activate
pip install "mcp[cli]>=2.3.0,<3"
```

. `source venv/bin/activate`
Java

#### Rust

```bash
./mvnw clean install -DskipTests
```

#### -3- Projektifailide loomine

```sh
cargo add rmcp@3.12.1 --features server,transport-io
cargo add serde
cargo add tokio --features rt-multi-thread
```

### TypeScript

#### Pakett

lahendus [sisaldab taasesitatavat lukustusfaili ja ehitusskripte. Kasuta selle](../../../../03-GettingStarted/01-first-server/solution/typescript/package.json) loomiseks käsku `tsconfig.json`, loo `src/index.ts`ja ehita käsuga `npm run build`.

#### Python

Loo redaktoris fail nimega *server.py* .

#### .NET

Paigalda vajalikud NuGeti paketid (selles õppetunnis kasutatakse .NET 10 SDK-d):

```sh
dotnet add package ModelContextProtocol --version 2.4.1
dotnet add package Microsoft.Extensions.Hosting --version 10.0.15
```

#### Java

Java Spring Booti projektide puhul luuakse projekti struktuur automaatselt.

#### Rust

Rusti puhul luuakse *src/main.rs* fail vaikimisi käsu käivitamisel `cargo init`. Ava fail ja kustuta vaikimisi loodud kood.

### -4- Serverikoodi loomine

#### TypeScript

Impordi tänapäevane server ja teenindamise sisenemispunkt. Paiguta registreerimised tehasesse; teenindamise sisenemispunkt lisab avastamise, päringupõhised metaandmed ja juhtmeprotokolli tulemusväljad.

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

Java puhul loo serveri põhikomponendid. Esmalt muuda põhirakenduse klassi:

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

Loo kalkulaatori teenus *src/main/java/com/microsoft/mcp/sample/server/service/CalculatorService.java*:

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
<summary>Java diagnostikakomponendid (valikuline)</summary>

Need lisandused ei muuda serverit tootmiskeskkonnas turvaliseks;
kaugjuurutuseks on vaja lisakontrolle.

Loo käivituse konfiguratsioon *src/main/java/com/microsoft/mcp/sample/server/config/StartupConfig.java*:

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

Loo tervisekontroller *src/main/java/com/microsoft/mcp/sample/server/controller/HealthController.java*:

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

Loo erindikäsitleja *src/main/java/com/microsoft/mcp/sample/server/exception/GlobalExceptionHandler.java*:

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

Loo kohandatud bänner *src/main/resources/banner.txt*:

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

Lisa järgmine kood faili *src/main.rs* algusesse. See impordib MCP-serveri jaoks vajalikud teegid ja moodulid.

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

Kalkulaatoriserver on lihtne server, mis liidab kaks arvu. Loome struktuuri kalkulaatoripäringu tähistamiseks.

```rust
#[derive(Debug, serde::Deserialize, schemars::JsonSchema)]
pub struct CalculatorRequest {
    pub a: f64,
    pub b: f64,
}
```

Järgmisena loo struktuur kalkulaatoriserveri tähistamiseks. See struktuur sisaldab tööriistade ruuterit, mida kasutatakse tööriistade registreerimiseks.

```rust
#[derive(Debug, Clone)]
pub struct Calculator {
    tool_router: ToolRouter<Self>,
}
```

Nüüd saame rakendada `Calculator` struktuuri serveri uue eksemplari loomiseks ja serveri teabe esitamiseks serveri käsitleja rakendamiseks.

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

Lõpuks peame serveri käivitamiseks rakendama põhifunktsiooni. See funktsioon loob `Calculator` struktuuri eksemplari ja teenindab seda standardse sisendi/väljundi kaudu.

```rust
#[tokio::main]
async fn main() -> Result<(), Box<dyn Error>> {
    let service = Calculator::new().serve(stdio()).await?;
    service.waiting().await?;
    Ok(())
}
```

Server on nüüd seadistatud esitama enda kohta põhiteavet. Järgmisena lisame liitmist teostava tööriista.

### -5- Tööriista ja ressursi lisamine

Lisa tööriist ja ressurss, lisades järgmise koodi:

#### TypeScript

Registreeri tehases täieliku skeemiga tööriist ja ressursimall:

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

Tööriista tulemused sisaldavad `content`; ressursi tulemused sisaldavad `contents`. SDK lisab `resultType: "complete"` andmed üle protokollipiiri edastamisel.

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

Eelnevas koodis tegime järgmist:

- Määratlesime tööriista `add` mis võtab parameetrid `a` ja `b`, mõlemad täisarvud.
- Lõime ressursi nimega `greeting` mis võtab parameetri `name`.

#### .NET

Lisa see faili Program.cs:

```csharp
[McpServerToolType]
public static class CalculatorTool
{
    [McpServerTool, Description("Adds two numbers")]
    public static string Add(int a, int b) => $"Sum {a + b}";
}
```

#### Java

Tööriistad on juba eelmises etapis loodud.

#### Rust

Lisa uus tööriist `impl Calculator` ploki sisse:

```rust
#[tool(description = "Adds a and b")]
async fn add(
    &self,
    Parameters(CalculatorRequest { a, b }): Parameters<CalculatorRequest>,
) -> String {
    (a + b).to_string()
}
```

### -6- Lõplik kood

Lisame viimase koodi, mida serveri käivitamiseks vajame:

#### TypeScript

Kasuta tehase teenindamiseks pärandühenduse käsitsi seadistamise asemel. Täielik `src/index.ts`:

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

Loo fail Program.cs järgmise sisuga:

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

Sinu täielik põhirakenduse klass peaks välja nägema järgmine:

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

Rust-serveri lõplik kood peaks välja nägema järgmine:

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

### -7- Serveri testimine

Käivita server järgmise käsuga:

#### TypeScript

Koosta rakendus enne kliendiga ühenduse loomist:

```sh
npm run build
```

`npm start` ootab JSON-RPC-päringuid standardse sisendi kaudu. Klient või Inspector käivitab selle protsessi tavaliselt ise.

#### Python

```sh
mcp run server.py
```

Server ootab klienti standardse sisendi ja väljundi kaudu. Peata see klahvikombinatsiooniga Ctrl+C, enne kui käivitad
Inspectori, mis käivitab oma serveriprotsessi.

#### .NET

Projektikataloogis:

```sh
dotnet run
```

#### Java

```bash
./mvnw clean install -DskipTests
java -jar target/calculator-server-0.0.1-SNAPSHOT.jar
```

#### Rust

Serveri vormindamiseks ja käivitamiseks käivita järgmised käsud:

```sh
cargo fmt
cargo run
```

### -8- Käivitamine Inspectori abil

Inspector on suurepärane tööriist, millega saab serveri käivitada ja sellega suhelda, et kontrollida selle toimimist. Käivitame selle:

> [!NOTE]
> väli „command” võib välja näha teistsugune, sest seal kuvatakse sinu käitusajaga serveri käivitamiseks vajalik käsk/

#### TypeScript

Käivita Inspector 2.18.0, lubades uue tuvastusmehhanismi:

```sh
npx @modelcontextprotocol/inspector@2.18.0 --cli node build/index.js --protocol-era modern --method tools/list
```

Vali protokolli versioon **uus** ka Inspectori kasutajaliideses. Klient peab määrama `2026-07-28`; SDK kliendi vaikeväärtus on pärandversioon.

#### Python

Kataloogis, mis sisaldab faili `server.py`, käivita kindla versiooniga Inspector:

```sh
npx @modelcontextprotocol/inspector@2.18.0 mcp run server.py
```

Kui kasutad tööriista või IDE-d, mis võimaldab skriptide käivitamiseks käske ja argumente seadistada, 
veendu, et määrad `python` väljale `Command` ja `server.py` väärtuseks `Arguments`. Nii tagad skripti korrektse käivitumise.

#### .NET

Projektikataloogis:

```sh
npx @modelcontextprotocol/inspector@2.18.0 dotnet run
```

#### Java

Veendu, et kalkulaatoriserver töötab, ja käivita seejärel Inspector:

```cmd
npx @modelcontextprotocol/inspector@2.18.0
```

Inspectori veebiliideses:

1. Vali transporditüübiks „Streamable HTTP”
2. Määra URL-iks: `http://127.0.0.1:8080/mcp`
3. Klõpsa nupul „Connect”

Järgmisel Inspectori 0.10.2 vanemal kuvatõmmisel on näha tööriista tulemus. See
kuvab aegunud HTTP+SSE transpordi, mitte eespool kirjeldatud praegust Java seadistust.

![Inspector 0.10.2, kus on näha jagamistehe pärand-HTTP+SSE transpordi kaudu.](../../../../translated_images/et/tool.163d33e3ee307e20.webp)

Järgmisena suhtle serveriga.

Järgmisel kahel kuvatõmmisel on näha Inspector 0.8.0 teistsuguse standardse sisendi ja väljundi kaudu töötava serveriga.
Need näitavad ainult ühenduse olekut, mitte Java seadistust ega
Inspectori praegust paigutust.

![Inspector 0.8.0, kus on näha ühendamata standardse sisendi ja väljundi kaudu töötav server ning nupp Connect.](../../../../translated_images/et/connect.141db0b2bd05f096.webp)

1. Loo serveriga ühendus. Allpool oleval vanemal kuvatõmmisel on roheline
   **Ühendatud** näidik.

   ![Inspector 0.8.0, kus on näha ühendatud standardse sisendi ja väljundi kaudu töötav server ning roheline „Ühendatud” näidik.](../../../../translated_images/et/connected.73d1e042c24075d3.webp)

1. Vali **Tööriistad**, tööriistade loendi kuvamiseks, vali `add`ja täida parameetrite väärtused.

   Allpool olev vanem standardse sisendi ja väljundi kuvatõmmis näitab `add` tulemust:

   ![Inspector 0.8.0, kus on näha liitmise sisendid 7 ja 9 ning tulemus 16.](../../../../translated_images/et/ran-tool.a5a6ee878c1369ec.webp)

Palju õnne, oled loonud ja käivitanud oma esimese serveri!

#### Rust

Rust-serveri käivitamiseks MCP Inspectori CLI abil kasuta järgmist käsku:

```sh
npx @modelcontextprotocol/inspector@2.18.0 --cli cargo run --protocol-era modern --method tools/call --tool-name add --tool-arg a=1 b=2
```

### Ametlikud SDK-d

MCP pakub ametlikke SDK-sid mitme keele jaoks:

- [C# SDK](https://github.com/modelcontextprotocol/csharp-sdk) – hooldatakse koostöös Microsoftiga
- [Java SDK](https://github.com/modelcontextprotocol/java-sdk) – hooldatakse koostöös Spring AI-ga
- [TypeScripti SDK](https://github.com/modelcontextprotocol/typescript-sdk) – ametlik TypeScripti teostus
- [Pythoni SDK](https://github.com/modelcontextprotocol/python-sdk) – ametlik Pythoni teostus
- [Kotlini SDK](https://github.com/modelcontextprotocol/kotlin-sdk) – ametlik Kotlini teostus
- [Swifti SDK](https://github.com/modelcontextprotocol/swift-sdk) – hooldatakse koostöös Loopwork AI-ga
- [Rusti SDK](https://github.com/modelcontextprotocol/rust-sdk) – ametlik Rusti teostus

## Põhipunktid

- MCP arenduskeskkonna seadistamine on keelepõhiste SDK-de abil lihtne
- MCP-serverite loomine hõlmab selgete skeemidega tööriistade loomist ja registreerimist
- Testimine ja silumine on töökindlate MCP teostuste jaoks hädavajalikud

## Kontrolli oma arusaamist

Mis juhtub, kui klient kutsub serveri tööriista? Server käivitab tööriista
käsitleja ja tagastab selle tulemuse kliendile. Ohutu käsitleja peab valideerima
sisendid.

## Näited

- [Java kalkulaator](../samples/java/calculator/README.md)
- [.NET-i kalkulaator](../../../../03-GettingStarted/samples/csharp)
- [JavaScripti kalkulaator](../samples/javascript/README.md)
- [TypeScripti kalkulaator](../samples/typescript/README.md)
- [Pythoni kalkulaator](../../../../03-GettingStarted/samples/python)
- [Rusti kalkulaator](../../../../03-GettingStarted/samples/rust)

## Ülesanne

Loo lihtne MCP-server enda valitud tööriistaga:

1. Rakenda tööriist eelistatud keeles (.NET, Java, Python, TypeScript või Rust).
2. Määra sisendparameetrid ja tagastusväärtused.
3. Käivita Inspectori tööriist, et veenduda serveri ootuspärases toimimises.
4. Testi teostust mitmesuguste sisenditega.

## Lahendus

[Lahendus](./solution/README.md)

## Lisaressursid

- [Agentide loomine Azure'is Model Context Protocoli abil](https://learn.microsoft.com/azure/developer/ai/intro-agents-mcp)

## Mis järgmiseks

Järgmisena: [MCP klientidega alustamine](../02-client/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Lahtiütlus**:
See dokument on tõlgitud kasutades AI tõlketeenust [Co-op Translator](https://github.com/Azure/co-op-translator). Kuigi me püüdleme täpsuse poole, palun pange tähele, et automatiseeritud tõlgetes võib esineda vigu või ebatäpsusi. Originaaldokument selle emakeeles tuleks pidada autoriteetseks allikaks. Olulise teabe puhul soovitatakse kasutada professionaalset inimtõlget. Me ei vastuta selle tõlkega seotud eksimustest või valesti mõistmistest.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->