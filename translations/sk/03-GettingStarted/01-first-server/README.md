# Začíname s MCP

Táto lekcia sa týka [špecifikácie MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Úroveň:** Začiatočník. **Odhadovaný čas:** 45 – 90 minút bez času na nastavenie.
**Predpoklady:** [základné koncepty](../../01-CoreConcepts/README.md) a základy
programovania vo vami zvolenom jazyku.

**Postup:** [Predchádzajúce: Základné koncepty](../../01-CoreConcepts/README.md) |
[Nasledujúce: Vytvorenie klienta](../02-client/README.md).

Vitajte pri prvých krokoch s protokolom Model Context Protocol (MCP)! Či už s MCP začínate, alebo si chcete prehĺbiť svoje znalosti, táto príručka vás prevedie základným procesom nastavenia a vývoja. Zistíte, ako MCP umožňuje bezproblémovú integráciu modelov AI s aplikáciami, a naučíte sa rýchlo pripraviť prostredie na vytváranie a testovanie riešení využívajúcich MCP.

> V skratke: Ak vytvárate aplikácie s AI, viete, že do svojho LLM môžete pridať nástroje a ďalšie zdroje (veľký jazykový model), aby mal LLM viac informácií. Ak však tieto nástroje a zdroje umiestnite na server, aplikáciu aj možnosti servera môže používať ľubovoľný klient/bez LLM.

## Prehľad

V tejto lekcii si vytvoríte a otestujete základný server MCP. V
nasledujúcej lekcii predstavíme klienta, ktorý sa k nemu pripája.

Model Context Protocol (MCP) je otvorený protokol, ktorý štandardizuje spôsob, akým aplikácie poskytujú kontext LLM. Predstavte si MCP ako port USB-C pre aplikácie s AI – poskytuje štandardizovaný spôsob pripojenia modelov AI k rôznym zdrojom údajov a nástrojom.

## Ciele vzdelávania

Na konci tejto lekcie budete vedieť:

- Nastaviť vývojové prostredia MCP v jazykoch C#, Java, Python, TypeScript a Rust
- Vytvoriť lokálny server MCP s nástrojmi a zdrojmi špecifickými pre daný jazyk
- Otestovať server a riešiť bežné problémy s nastavením

## Nastavenie prostredia MCP

Skôr než začnete pracovať s MCP, je dôležité pripraviť vývojové prostredie a porozumieť základnému postupu. Táto časť vás prevedie úvodnými krokmi nastavenia, aby ste mohli s MCP začať bez problémov.

### Predpoklady

Pred začatím vývoja s MCP sa uistite, že máte:

- **Vývojové prostredie**: Pre zvolený jazyk (C#, Java, Python, TypeScript alebo Rust)
- **IDE/Editor**: Visual Studio, Visual Studio Code, IntelliJ, Eclipse, PyCharm alebo ľubovoľný moderný editor kódu
- **Správcovia balíkov**: NuGet, Maven/Gradle, pip, npm/yarn alebo Cargo
- **Kľúče API**: Pre lokálny server nie sú potrebné. Príklady, ktoré volajú službu
  AI, môžu vyžadovať kľúč; nikdy ho neukladajte do správy zdrojového kódu.

## Základná štruktúra servera MCP

Server MCP zvyčajne obsahuje:

- **Konfigurácia servera**: Nastavenie portu, overovania a ďalších možností
- **Zdroje**: Údaje a kontext sprístupnené LLM
- **Nástroje**: Funkcie, ktoré môžu modely vyvolať
- **Výzvy**: Šablóny na generovanie alebo štruktúrovanie textu

V tomto cvičení vytvoríte server, zaregistrujete nástroj a spustíte ho, aby
spracúval požiadavky. Príklad v TypeScripte zaregistruje aj zdroj pozdravu
a výzvu na kontrolu kódu.

### Ako vyzerá jedna požiadavka a odpoveď

SDK za vás vytvorí obálku JSON-RPC, no pri čítaní protokolov alebo záznamov Inspectora sa hodí vedieť,
ako vyzerá. Tu je `tools/call` požiadavka na
`add` nástroj, ktorý vytvoríte, a za ňou jeho výsledok. Štruktúra zodpovedá
spoločnému [protokolovému prepisu kurzu](../../../../03-GettingStarted/17-stateless-core/wire-transcript.json).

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

| Pole | Význam |
| --- | --- |
| `jsonrpc`, `id` | Formátovanie JSON-RPC 2.0. Odpoveď zopakuje `id` požiadavky, aby ju klient mohol priradiť. Pri opakovanom pokuse sa použije nové `id`. |
| `method`, `params.name`, `params.arguments` | Postup: zavolajte `add` nástroj s týmito argumentmi. |
| `_meta` › `protocolVersion` | Povinné pri každej požiadavke. Server odpovie `-32022` ak túto verziu nepodporuje. |
| `_meta` › `clientCapabilities` | Povinné pri každej požiadavke, aj keď je prázdne. Servery NESMÚ odvodzovať možnosti z predchádzajúcich požiadaviek. |
| `_meta` › `clientInfo` | Voliteľné. Klienti by ho MALI odosielať. Uvádza sa samo a nie je overené, preto by ho servery NEMALI používať pri bezpečnostných rozhodnutiach. Prihlasovacie údaje sa prenášajú v rámci prenosu, napríklad v hlavičke HTTP `Authorization` , nikdy nie tu. |
| `result.resultType` | Povinné vo výsledkoch verzie 2026-07-28. `complete` znamená, že ide o konečnú odpoveď. |
| `result.content` | Výstup nástroja. Aj neúspešné volanie nástroja je výsledkom, ktorý obsahuje `isError: true`. |
| `result._meta` › `serverInfo` | Voliteľné. Servery by ho MALI odosielať; uvádza sa samo, rovnako ako `clientInfo`. |

Pred touto požiadavkou neprebieha `initialize` podanie rúk a nie je k dispozícii ID relácie: každá
požiadavka obsahuje vlastnú verziu a možnosti. Pri prenose cez HTTP sa rovnaké hodnoty
zrkadlia aj v hlavičkách `Mcp-Method`, `Mcp-Name`a `MCP-Protocol-Version`
, s ktorými sa oboznámite v časti [HTTP streaming](../06-http-streaming/README.md).
Úplný zoznam polí jednotlivých požiadaviek nájdete v časti
[Všeobecné polia: `_meta`](https://modelcontextprotocol.io/specification/2026-07-28/basic#_meta).

## Testovanie a ladenie

Skôr než začnete testovať server MCP, je dôležité oboznámiť sa s dostupnými nástrojmi a osvedčenými postupmi ladenia. Účinné testovanie zabezpečí, že sa server správa podľa očakávaní, a pomôže vám rýchlo identifikovať a vyriešiť problémy. V nasledujúcej časti sú uvedené odporúčané postupy na overenie implementácie MCP.

MCP poskytuje nástroje na testovanie a ladenie serverov:

- **Nástroj Inspector**, toto grafické rozhranie umožňuje pripojiť sa k serveru a testovať jeho nástroje, výzvy a zdroje.
- **curl**, k serveru sa môžete pripojiť aj pomocou nástroja príkazového riadka, napríklad curl, alebo iných klientov, ktoré dokážu vytvárať a spúšťať príkazy HTTP.

### Používanie MCP Inspector

Nástroj [MCP Inspector](https://github.com/modelcontextprotocol/inspector) je vizuálny nástroj na testovanie, ktorý vám pomôže:

1. **Zisťovať možnosti servera**: Automaticky rozpoznávať dostupné zdroje, nástroje a výzvy
2. **Testovať vykonávanie nástrojov**: Vyskúšať rôzne parametre a sledovať odpovede v reálnom čase
3. **Zobrazovať metadáta servera**: Skontrolovať informácie o serveri, schémy a konfigurácie

```bash
# ex TypeScript, installing and running MCP Inspector
npx @modelcontextprotocol/inspector@2.18.0 node build/index.js
```

Spustite to v zostavenom riešení [v TypeScripte](./solution/typescript/README.md).
V Inspectore vyberte modernú éru protokolu, potom sa pripojte k serveru a
vypíšte jeho nástroje. Ak vo vašom registri npm nie je dostupná verzia 2.18.0, pozrite si
lekciu [o Inspectore](../13-mcp-inspector/README.md#installation) s
alternatívou s oficiálnym vydaním.

Táto staršia snímka obrazovky Inspectora 0.8.0 zobrazuje pripojený server stdio:
je viditeľný zelený indikátor **Pripojené** . Jeho rozloženie a karty nie sú
referenciou pre Inspector 2.18.0.

![Inspector 0.8.0 zobrazuje pripojený server stdio a zelený indikátor Pripojené.](../../../../translated_images/sk/connected.73d1e042c24075d3.webp)

## Bežné problémy s nastavením a ich riešenia

| Problém | Možné riešenie |
|-------|-------------------|
| Pripojenie odmietnuté | Skontrolujte, či server beží a či je port správny |
| Chyby pri vykonávaní nástrojov | Skontrolujte overovanie parametrov a spracovanie chýb |
| Zlyhania overovania | Overte kľúče API a povolenia |
| Chyby overovania schémy | Uistite sa, že parametre zodpovedajú definovanej schéme |
| Server sa nespúšťa | Skontrolujte konflikty portov alebo chýbajúce závislosti |
| Chyby CORS | Nakonfigurujte správne hlavičky CORS pre požiadavky z rôznych zdrojov |
| Problémy s overovaním | Overte platnosť tokenu a povolenia |

## Lokálny vývoj

Pri lokálnom vývoji môže klient spustiť server ako podproces a
vymieňať si správy cez štandardný vstup a výstup (stdio).
[Riešenie v TypeScripte](./solution/typescript/README.md) vysvetľuje, ako ho vytvoriť
a spustiť. Server čaká na správy MCP na stdin a neotvára port HTTP;
nepokúšajte sa k nemu pripojiť pomocou adresy URL v prehliadači.

## Vytvorenie prvého servera MCP

Prebrali sme [základné koncepty](../../01-CoreConcepts/README.md) v predchádzajúcej lekcii; teraz je čas využiť tieto poznatky v praxi.

### Čo dokáže server

Skôr než začneme písať kód, pripomeňme si, čo server dokáže:

Server MCP môže napríklad:

- Pristupovať k miestnym súborom a databázam
- Pripájať sa k vzdialeným rozhraniam API
- Vykonávať výpočty
- Integrovať sa s ďalšími nástrojmi a službami
- Poskytovať používateľské rozhranie na interakciu

Výborne, teraz keď vieme, čo s ním môžeme robiť, začnime programovať.

## Cvičenie: Vytvorenie servera

Vyberte si jeden jazyk a v každom kroku postupujte podľa príslušnej časti. Vytvorenie servera:

- Nainštalujte SDK MCP.
- Vytvorte projekt a nastavte jeho štruktúru.
- Napíšte kód servera.
- Otestujte server.

### -1- Vytvorenie projektu

#### TypeScript

Použite verziu [riešenia v TypeScripte](solution/typescript/README.md), ktorá je súčasťou úložiska, alebo vytvorte nový projekt s modulmi ES:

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

V prípade Javy vytvorte projekt Spring Boot:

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

Rozbaľte súbor zip:

```bash
unzip calculator-server.zip -d calculator-server
cd calculator-server
```

Pridajte do súboru *pom.xml* nasledujúcu úplnú konfiguráciu:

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

Ukážka v úložisku používa Spring Boot 4.1.2, Spring AI 2.1.0, MCP Java SDK
2.2.0 a Java 25. Nie sú potrebné žiadne úložiská snapshot ani milestone.

Vyberte samostatný moderný protokol poskytovaný na adrese `/mcp`, v
*src/main/resources/application.properties*. Nespoliehajte sa na predvolený prenos
ani nenahrádzajte ho starším režimom Streamable HTTP založeným na reláciách:

```properties
spring.application.name=calculator-server
server.address=127.0.0.1

# Serve MCP over the Streamable HTTP transport at http://localhost:8080/mcp
spring.ai.mcp.server.name=calculator-server
spring.ai.mcp.server.version=1.0.0
spring.ai.mcp.server.protocol=MODERN
```

Pre lokálny server HTTP skopírujte súbor
[`TransportSecurityConfig.java`](../../../../03-GettingStarted/01-first-server/solution/java/src/main/java/com/microsoft/mcp/sample/server/config/TransportSecurityConfig.java)
z úložiska do rovnakej cesty balíka vo svojom projekte. Overuje hlavičky Host a Origin
pri prístupe cez loopback. Server je lokálnym príkladom, nie zabezpečeným vzdialeným
nasadením.

#### Rust

```sh
mkdir calculator-server
cd calculator-server
cargo init
```

### -2- Pridanie závislostí

Teraz, keď máte vytvorený projekt, pridajme závislosti:

#### TypeScript

Použite Node.js 26.14.0 LTS. Nainštalujte rozdelené SDK, nie starý monolitický balík:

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

V systémoch macOS alebo Linux aktivujte prostredie pomocou `source venv/bin/activate`
namiesto toho.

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

### -3- Vytvorenie súborov projektu

#### TypeScript

Balík [riešenia](../../../../03-GettingStarted/01-first-server/solution/typescript/package.json) obsahuje reprodukovateľný súbor zámku a skripty na zostavenie. Použite jeho `tsconfig.json`, vytvorte `src/index.ts`a zostavte pomocou `npm run build`.

#### Python

V editore vytvorte súbor s názvom *server.py* .

#### .NET

Nainštalujte požadované balíky NuGet (táto lekcia používa súpravu SDK .NET 10):

```sh
dotnet add package ModelContextProtocol --version 2.4.1
dotnet add package Microsoft.Extensions.Hosting --version 10.0.15
```

#### Java

Pri projektoch Java Spring Boot sa štruktúra projektu vytvorí automaticky.

#### Rust

V prípade Rustu sa súbor *src/main.rs* vytvorí predvolene po spustení `cargo init`. Otvorte súbor a odstráňte predvolený kód.

### -4- Vytvorenie kódu servera

#### TypeScript

Importujte moderný server a vstupný bod na obsluhu. Registrácie umiestnite do továrenskej funkcie; vstupný bod obsluhy pridá zisťovanie, metadáta jednotlivých požiadaviek a polia výsledku protokolu.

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

V prípade Javy vytvorte základné komponenty servera. Najprv upravte hlavnú triedu aplikácie:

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

Vytvorte službu kalkulačky *src/main/java/com/microsoft/mcp/sample/server/service/CalculatorService.java*:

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
<summary>Voliteľné diagnostické komponenty Java</summary>

Tieto doplnenia nezabezpečujú server
pre produkčné prostredie; vzdialené nasadenie vyžaduje ďalšie opatrenia.

Vytvorte konfiguráciu pri spustení *src/main/java/com/microsoft/mcp/sample/server/config/StartupConfig.java*:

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

Vytvorte radič stavu *src/main/java/com/microsoft/mcp/sample/server/controller/HealthController.java*:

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

Vytvorte obslužnú rutinu výnimiek *src/main/java/com/microsoft/mcp/sample/server/exception/GlobalExceptionHandler.java*:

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

Vytvorte vlastný banner *src/main/resources/banner.txt*:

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

Do hornej časti súboru *src/main.rs* . Tým sa importujú potrebné knižnice a moduly pre váš server MCP.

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

Kalkulačka bude jednoduchá a bude vedieť sčítať dve čísla. Vytvorme štruktúru, ktorá bude reprezentovať požiadavku na kalkulačku.

```rust
#[derive(Debug, serde::Deserialize, schemars::JsonSchema)]
pub struct CalculatorRequest {
    pub a: f64,
    pub b: f64,
}
```

Ďalej vytvorte štruktúru, ktorá bude reprezentovať server kalkulačky. Táto štruktúra bude obsahovať smerovač nástrojov, ktorý sa používa na ich registráciu.

```rust
#[derive(Debug, Clone)]
pub struct Calculator {
    tool_router: ToolRouter<Self>,
}
```

Teraz môžeme implementovať `Calculator` štruktúru, ktorá vytvorí novú inštanciu servera, a implementovať obslužnú rutinu servera, ktorá poskytne informácie o serveri.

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

Nakoniec musíme implementovať hlavnú funkciu, ktorá spustí server. Táto funkcia vytvorí inštanciu štruktúry `Calculator` a bude ju obsluhovať cez štandardný vstup/a výstup.

```rust
#[tokio::main]
async fn main() -> Result<(), Box<dyn Error>> {
    let service = Calculator::new().serve(stdio()).await?;
    service.waiting().await?;
    Ok(())
}
```

Server je teraz nastavený tak, aby poskytoval základné informácie o sebe. Ďalej pridáme nástroj na vykonávanie sčítania.

### -5- Pridanie nástroja a zdroja

Pridajte nástroj a zdroj pomocou nasledujúceho kódu:

#### TypeScript

Vo vnútri továrenskej funkcie zaregistrujte nástroj s úplnou schémou a šablónu zdroja:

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

Výsledky nástrojov obsahujú `content`; výsledky zdrojov obsahujú `contents`. Súprava SDK pridáva `resultType: "complete"` na hranici prenosu.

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

V predchádzajúcom kóde sme:

- Definovali nástroj `add` ktorý prijíma parametre `a` a `b`, pričom oba sú celé čísla.
- Vytvorili zdroj s názvom `greeting` ktorý prijíma parameter `name`.

#### .NET

Pridajte toto do súboru Program.cs:

```csharp
[McpServerToolType]
public static class CalculatorTool
{
    [McpServerTool, Description("Adds two numbers")]
    public static string Add(int a, int b) => $"Sum {a + b}";
}
```

#### Java

Nástroje už boli vytvorené v predchádzajúcom kroku.

#### Rust

Pridajte nový nástroj do bloku `impl Calculator` :

```rust
#[tool(description = "Adds a and b")]
async fn add(
    &self,
    Parameters(CalculatorRequest { a, b }): Parameters<CalculatorRequest>,
) -> String {
    (a + b).to_string()
}
```

### -6- Záverečný kód

Pridajme posledný potrebný kód, aby sa server mohol spustiť:

#### TypeScript

Namiesto ručného zapájania zastaraného pripojenia obsluhujte továrenskú funkciu. Dokončite `src/index.ts`:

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

Vytvorte súbor Program.cs s nasledujúcim obsahom:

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

Celá hlavná trieda aplikácie by mala vyzerať takto:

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

Záverečný kód servera Rust by mal vyzerať takto:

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

### -7- Testovanie servera

Spustite server nasledujúcim príkazom:

#### TypeScript

Pred pripojením klienta vykonajte zostavenie:

```sh
npm run build
```

`npm start` čaká na správy JSON-RPC na štandardnom vstupe. Klient alebo nástroj Inspector tento proces zvyčajne spúšťa sám.

#### Python

```sh
mcp run server.py
```

Server čaká na klienta cez stdio. Zastavte ho pomocou Ctrl+C pred spustením
nástroja Inspector, ktorý spustí vlastný proces servera.

#### .NET

Z adresára projektu:

```sh
dotnet run
```

#### Java

```bash
./mvnw clean install -DskipTests
java -jar target/calculator-server-0.0.1-SNAPSHOT.jar
```

#### Rust

Spustite nasledujúce príkazy na formátovanie a spustenie servera:

```sh
cargo fmt
cargo run
```

### -8- Spustenie pomocou nástroja Inspector

Nástroj Inspector dokáže spustiť váš server a umožňuje vám s ním pracovať, aby ste mohli otestovať jeho funkčnosť. Spustime ho:

> [!NOTE]
> pole „command“ môže vyzerať inak, pretože obsahuje príkaz na spustenie servera pre vaše konkrétne prostredie/

#### TypeScript

Spustite nástroj Inspector 2.18.0 s povoleným moderným vyhľadávaním:

```sh
npx @modelcontextprotocol/inspector@2.18.0 --cli node build/index.js --protocol-era modern --method tools/list
```

Vyberte éru protokolu **modern** aj v používateľskom rozhraní nástroja Inspector. Klient musí pripnúť verziu `2026-07-28`; predvolená verzia klienta SDK je legacy.

#### Python

V adresári obsahujúcom `server.py`spustite pripnutú verziu nástroja Inspector:

```sh
npx @modelcontextprotocol/inspector@2.18.0 mcp run server.py
```

Ak používate nástroj alebo IDE, ktoré umožňuje konfigurovať príkazy a argumenty na spúšťanie skriptov, 
nezabudnite nastaviť `python` do poľa `Command` a `server.py` ako `Arguments`. Tým sa zabezpečí správne spustenie skriptu.

#### .NET

Z adresára projektu:

```sh
npx @modelcontextprotocol/inspector@2.18.0 dotnet run
```

#### Java

Uistite sa, že server kalkulačky beží, a potom spustite nástroj Inspector:

```cmd
npx @modelcontextprotocol/inspector@2.18.0
```

Vo webovom rozhraní nástroja Inspector:

1. Ako typ prenosu vyberte „Streamable HTTP“
2. Nastavte URL na: `http://127.0.0.1:8080/mcp`
3. Kliknite na tlačidlo „Connect“

Nasledujúca staršia snímka obrazovky nástroja Inspector 0.10.2 zobrazuje výsledok nástroja. Zobrazuje
zastaraný prenos HTTP+SSE, nie aktuálne nastavenie Java uvedené vyššie.

![Nástroj Inspector 0.10.2 zobrazuje výsledok delenia cez zastaraný prenos HTTP+SSE.](../../../../translated_images/sk/tool.163d33e3ee307e20.webp)

Ďalej pracujte so serverom.

Nasledujúce dve snímky obrazovky zobrazujú nástroj Inspector 0.8.0 s iným serverom stdio.
Zobrazujú iba stav pripojenia, nie konfiguráciu Java ani
aktuálne rozloženie nástroja Inspector.

![Nástroj Inspector 0.8.0 zobrazuje odpojený server stdio a tlačidlo Connect.](../../../../translated_images/sk/connect.141db0b2bd05f096.webp)

1. Pripojte sa k serveru. Staršia snímka obrazovky nižšie zobrazuje zelený indikátor
   **Connected** .

   ![Nástroj Inspector 0.8.0 zobrazuje pripojený server stdio a zelený indikátor Connected.](../../../../translated_images/sk/connected.73d1e042c24075d3.webp)

1. Vyberte **Tools**, zoznam nástrojov, vyberte `add`a vyplňte hodnoty parametrov.

   Staršia snímka obrazovky servera stdio nižšie znázorňuje výsledok `add` :

   ![Nástroj Inspector 0.8.0 zobrazuje vstupy 7 a 9 pre sčítanie a výsledok 16.](../../../../translated_images/sk/ran-tool.a5a6ee878c1369ec.webp)

Gratulujeme, podarilo sa vám vytvoriť a spustiť váš prvý server!

#### Rust

Ak chcete spustiť server Rust pomocou rozhrania CLI nástroja MCP Inspector, použite nasledujúci príkaz:

```sh
npx @modelcontextprotocol/inspector@2.18.0 --cli cargo run --protocol-era modern --method tools/call --tool-name add --tool-arg a=1 b=2
```

### Oficiálne súpravy SDK

MCP poskytuje oficiálne súpravy SDK pre viaceré jazyky:

- [C# SDK](https://github.com/modelcontextprotocol/csharp-sdk) – Spravovaná v spolupráci so spoločnosťou Microsoft
- [Java SDK](https://github.com/modelcontextprotocol/java-sdk) – Spravovaná v spolupráci so Spring AI
- [TypeScript SDK](https://github.com/modelcontextprotocol/typescript-sdk) – Oficiálna implementácia jazyka TypeScript
- [Python SDK](https://github.com/modelcontextprotocol/python-sdk) – Oficiálna implementácia jazyka Python
- [Kotlin SDK](https://github.com/modelcontextprotocol/kotlin-sdk) – Oficiálna implementácia jazyka Kotlin
- [Swift SDK](https://github.com/modelcontextprotocol/swift-sdk) – Spravovaná v spolupráci so spoločnosťou Loopwork AI
- [Rust SDK](https://github.com/modelcontextprotocol/rust-sdk) – Oficiálna implementácia jazyka Rust

## Kľúčové poznatky

- Nastavenie vývojového prostredia MCP je jednoduché vďaka súpravám SDK pre jednotlivé jazyky
- Vytváranie serverov MCP zahŕňa tvorbu a registráciu nástrojov s jasne definovanými schémami
- Testovanie a ladenie sú nevyhnutné na zabezpečenie spoľahlivých implementácií MCP

## Overte si svoje porozumenie

Čo sa stane, keď klient zavolá nástroj servera? Server spustí obslužnú rutinu nástroja
a vráti jej výsledok klientovi. Bezpečná obslužná rutina musí overiť
vstupy.

## Ukážky

- [Kalkulačka v jazyku Java](../samples/java/calculator/README.md)
- [Kalkulačka v jazyku .NET](../../../../03-GettingStarted/samples/csharp)
- [Kalkulačka v jazyku JavaScript](../samples/javascript/README.md)
- [Kalkulačka v jazyku TypeScript](../samples/typescript/README.md)
- [Kalkulačka v jazyku Python](../../../../03-GettingStarted/samples/python)
- [Kalkulačka v jazyku Rust](../../../../03-GettingStarted/samples/rust)

## Úloha

Vytvorte jednoduchý server MCP s nástrojom podľa vlastného výberu:

1. Implementujte nástroj vo vami preferovanom jazyku (.NET, Java, Python, TypeScript alebo Rust).
2. Definujte vstupné parametre a návratové hodnoty.
3. Spustite nástroj Inspector a overte, či server funguje podľa očakávaní.
4. Otestujte implementáciu s rôznymi vstupmi.

## Riešenie

[Riešenie](./solution/README.md)

## Ďalšie zdroje

- [Vytváranie agentov pomocou protokolu Model Context Protocol v Azure](https://learn.microsoft.com/azure/developer/ai/intro-agents-mcp)

## Čo ďalej

Ďalej: [Začíname s klientmi MCP](../02-client/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->