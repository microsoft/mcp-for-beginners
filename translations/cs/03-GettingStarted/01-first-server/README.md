# Začínáme s MCP

Tato lekce se zaměřuje na [specifikaci MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Úroveň:** Začátečník. **Odhadovaná doba:** 45–90 minut bez započítání přípravy.
**Předpoklady:** [Základní koncepty](../../01-CoreConcepts/README.md) a základy
programování ve vámi zvoleném jazyce.

**Průvodce:** [Předchozí: Základní koncepty](../../01-CoreConcepts/README.md) |
[Další: Vytvoření klienta.](../02-client/README.md).

Vítejte u prvních kroků s protokolem Model Context Protocol (MCP)! Ať už s MCP začínáte, nebo si chcete prohloubit znalosti, tento průvodce vás provede nezbytnou přípravou a vývojem. Dozvíte se, jak MCP umožňuje bezproblémovou integraci modelů AI s aplikacemi, a naučíte se rychle připravit prostředí pro tvorbu a testování řešení využívajících MCP.

> Stručně: Pokud vytváříte aplikace AI, víte, že do LLM můžete přidat nástroje a další prostředky (velkému jazykovému modelu), aby měl více znalostí. Když však tyto nástroje a prostředky umístíte na server, může aplikace i možnosti serveru využívat libovolný klient/bez LLM.

## Přehled

Tato lekce vás provede vytvořením a testováním základního serveru MCP. V
následující lekci představíme klienta, který se k němu připojí.

Model Context Protocol (MCP) je otevřený protokol, který standardizuje způsob, jakým aplikace poskytují kontext LLM. Představte si MCP jako port USB-C pro aplikace AI – poskytuje standardizovaný způsob připojení modelů AI k různým zdrojům dat a nástrojům.

## Cíle výuky

Na konci této lekce budete umět:

- Připravit vývojová prostředí pro MCP v jazycích C#, Java, Python, TypeScript a Rust
- Vytvořit místní server MCP s nástroji a prostředky pro konkrétní jazyk
- Otestovat server a řešit běžné problémy s nastavením

## Příprava prostředí MCP

Než začnete pracovat s MCP, je důležité připravit vývojové prostředí a porozumět základnímu postupu. Tato část vás provede úvodní přípravou, která zajistí hladký začátek práce s MCP.

### Předpoklady

Než se pustíte do vývoje pro MCP, ujistěte se, že máte:

- **Vývojové prostředí**: Pro zvolený jazyk (C#, Java, Python, TypeScript nebo Rust)
- **IDE/Editor**: Visual Studio, Visual Studio Code, IntelliJ, Eclipse, PyCharm nebo jakýkoli moderní editor kódu
- **Správci balíčků**: NuGet, Maven/Gradle, pip, npm/yarn nebo Cargo
- **Klíče API**: Pro místní server nejsou potřeba. Příklady volající službu AI
  mohou vyžadovat klíč; nikdy ho neukládejte do správy zdrojového kódu.

## Základní struktura serveru MCP

Server MCP obvykle obsahuje:

- **Konfigurace serveru**: Nastavení portu, ověřování a dalších možností
- **Prostředky**: Data a kontext zpřístupněné LLM
- **Nástroje**: Funkce, které mohou modely volat
- **Výzvy**: Šablony pro vytváření nebo strukturování textu

V tomto cvičení vytvoříte server, zaregistrujete nástroj a spustíte ho, aby
zpracovával požadavky. Příklad v TypeScriptu také zaregistruje prostředek pro pozdrav
a výzvu pro kontrolu kódu.

### Jak vypadá jeden požadavek a odpověď

SDK za vás vytvoří obálku JSON-RPC, ale je užitečné vědět, jak ji rozpoznat,
když čtete protokoly nebo trasování Inspectoru. Zde je `tools/call` požadavek na
`add` nástroj, který vytvoříte, a následující výsledek. Struktura odpovídá
sdílenému [přepisu komunikace na drátové úrovni](../../../../03-GettingStarted/17-stateless-core/wire-transcript.json).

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
| `jsonrpc`, `id` | Formátování JSON-RPC 2.0. Odpověď opakuje ID požadavku, `id` aby ho klient mohl spárovat. Opakovaný pokus používá nové ID. `id`. |
| `method`, `params.name`, `params.arguments` | Co provést: zavolat nástroj `add` s těmito argumenty. |
| `_meta` › `protocolVersion` | Povinné u každého požadavku. Pokud server tuto verzi nepodporuje, odpoví `-32022` chybou. |
| `_meta` › `clientCapabilities` | Povinné u každého požadavku, i když je prázdné. Servery NESMÍ odvozovat možnosti z předchozích požadavků. |
| `_meta` › `clientInfo` | Nepovinné. Klienti BY HO MĚLI posílat. Jde o údaj, který klient uvádí sám a který není ověřený, takže servery BY HO NEMĚLY používat pro bezpečnostní rozhodnutí. Přihlašovací údaje se posílají v transportu, například v hlavičce HTTP `Authorization` , nikdy ne zde. |
| `result.resultType` | Povinné ve výsledcích podle specifikace 2026-07-28. `complete` znamená, že jde o konečnou odpověď. |
| `result.content` | Výstup nástroje. I neúspěšné volání nástroje je výsledkem, který obsahuje `isError: true`. |
| `result._meta` › `serverInfo` | Nepovinné. Servery BY HO MĚLY posílat; stejně jako `clientInfo`. |

tu není žádné `initialize` navázání spojení před tímto požadavkem ani ID relace: každý
požadavek obsahuje vlastní verzi a možnosti. Přes HTTP se stejné hodnoty
zrcadlí také v hlavičkách `Mcp-Method`, `Mcp-Name`a `MCP-Protocol-Version`
, se kterými se seznámíte v části [Streamování HTTP](../06-http-streaming/README.md).
Úplný seznam polí jednotlivých požadavků najdete v části
[Obecná pole: `_meta`](https://modelcontextprotocol.io/specification/2026-07-28/basic#_meta).

## Testování a ladění

Než začnete testovat server MCP, je důležité se seznámit s dostupnými nástroji a osvědčenými postupy pro ladění. Efektivní testování ověřuje, zda se server chová podle očekávání, a pomáhá rychle odhalit a vyřešit problémy. Následující část popisuje doporučené způsoby ověření implementace MCP.

MCP nabízí nástroje, které vám pomohou testovat a ladit servery:

- **Nástroj Inspector**, Toto grafické rozhraní umožňuje připojit se k serveru a testovat jeho nástroje, výzvy a prostředky.
- **curl**, K serveru se můžete připojit také pomocí nástroje příkazového řádku, jako je curl, nebo jiného klienta, který umí vytvářet a spouštět požadavky HTTP.

### Použití MCP Inspectoru

Nástroj [MCP Inspector](https://github.com/modelcontextprotocol/inspector) slouží k vizuálnímu testování a pomáhá vám:

1. **Zjišťovat možnosti serveru**: Automaticky rozpoznat dostupné prostředky, nástroje a výzvy
2. **Testovat spouštění nástrojů**: Zkoušet různé parametry a sledovat odpovědi v reálném čase
3. **Zobrazovat metadata serveru**: Prohlížet informace o serveru, schémata a konfigurace

```bash
# ex TypeScript, installing and running MCP Inspector
npx @modelcontextprotocol/inspector@2.18.0 node build/index.js
```

Spusťte tento příkaz z vytvořeného [řešení v TypeScriptu](./solution/typescript/README.md).
V Inspectoru vyberte moderní generaci protokolu, připojte se k serveru a
zobrazte seznam jeho nástrojů. Pokud ve vašem registru npm není k dispozici verze 2.18.0, podívejte se na
lekci o [Inspectoru](../13-mcp-inspector/README.md#installation) s
alternativou využívající oficiální vydání.

Tento starší snímek obrazovky Inspectoru 0.8.0 znázorňuje připojený server stdio:
je vidět zelený **stav Připojeno** . Jeho rozvržení a karty nejsou
referenčním příkladem pro Inspector 2.18.0.

![Inspector 0.8.0 zobrazuje připojený server stdio a zelený indikátor Připojeno.](../../../../translated_images/cs/connected.73d1e042c24075d3.webp)

## Běžné problémy s nastavením a jejich řešení

| Problém | Možné řešení |
|-------|-------------------|
| Připojení odmítnuto | Zkontrolujte, zda server běží a zda je port správný |
| Chyby při spouštění nástroje | Zkontrolujte ověřování parametrů a zpracování chyb |
| Chyby ověřování | Ověřte klíče API a oprávnění |
| Chyby ověřování schématu | Ujistěte se, že parametry odpovídají definovanému schématu |
| Server se nespouští | Zkontrolujte konflikty portů nebo chybějící závislosti |
| Chyby CORS | Nastavte správné hlavičky CORS pro požadavky z jiných zdrojů |
| Problémy s ověřováním | Ověřte platnost tokenu a oprávnění |

## Místní vývoj

Při místním vývoji může klient spustit server jako podproces a
vyměňovat si zprávy prostřednictvím standardního vstupu a výstupu (stdio).
[Řešení v TypeScriptu](./solution/typescript/README.md) vysvětluje, jak ho sestavit
a spustit. Čeká na zprávy MCP na stdin a neotevírá port HTTP;
nepokoušejte se k němu připojit pomocí adresy URL v prohlížeči.

## Vytvoření prvního serveru MCP

Probrali jsme [základní koncepty](../../01-CoreConcepts/README.md) v předchozí lekci; teď je čas využít tyto znalosti v praxi.

### Co server umí

Než začneme psát kód, připomeňme si, co server dokáže:

Server MCP může například:

- Přistupovat k místním souborům a databázím
- Připojovat se ke vzdáleným rozhraním API
- Provádět výpočty
- Integrovat se s dalšími nástroji a službami
- Poskytovat uživatelské rozhraní pro interakci

Výborně, teď už víme, k čemu ho můžeme využít, a můžeme začít programovat.

## Cvičení: Vytvoření serveru

Vyberte jeden jazyk a v každém kroku postupujte podle příslušné části. Vytvoření serveru:

- Nainstalujte SDK MCP.
- Vytvořte projekt a připravte jeho strukturu.
- Napište kód serveru.
- Otestujte server.

### -1- Vytvoření projektu

#### TypeScript

Použijte řešení [v TypeScriptu](solution/typescript/README.md)uložené v úložišti, nebo vytvořte nový projekt ES modulů:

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

Pro Javu vytvořte projekt Spring Boot:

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

Rozbalte archiv zip:

```bash
unzip calculator-server.zip -d calculator-server
cd calculator-server
```

Do souboru *pom.xml* přidejte následující úplnou konfiguraci:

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

Ukázka uložená v úložišti používá Spring Boot 4.1.2, Spring AI 2.1.0, MCP Java SDK
2.2.0 a Java 25. Nejsou potřeba žádné repozitáře se snapshoty ani milníkovými verzemi.

Zvolte samostatný moderní protokol poskytovaný na adrese `/mcp`, v
*src/main/resources/application.properties*. Nespoléhejte na výchozí nastavení transportu
ani nenahrazujte režim zastaralým Streamable HTTP založeným na relacích:

```properties
spring.application.name=calculator-server
server.address=127.0.0.1

# Serve MCP over the Streamable HTTP transport at http://localhost:8080/mcp
spring.ai.mcp.server.name=calculator-server
spring.ai.mcp.server.version=1.0.0
spring.ai.mcp.server.protocol=MODERN
```

Pro místní server HTTP zkopírujte soubor uložený v úložišti
[`TransportSecurityConfig.java`](../../../../03-GettingStarted/01-first-server/solution/java/src/main/java/com/microsoft/mcp/sample/server/config/TransportSecurityConfig.java)
do stejné cesty balíčku ve vašem projektu. Ověřuje hlavičky Host a Origin
pro přístup přes loopback. Server je místní ukázka, nikoli zabezpečené vzdálené
nasazení.

#### Rust

```sh
mkdir calculator-server
cd calculator-server
cargo init
```

### -2- Přidání závislostí

Teď, když máte projekt vytvořený, přidejme do něj závislosti:

#### TypeScript

Použijte Node.js 26.14.0 LTS. Nainstalujte rozdělené SDK, nikoli zastaralý monolitický balíček:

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

V systému macOS nebo Linux aktivujte prostředí příkazem `source venv/bin/activate`
místo toho.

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

### -3- Vytvoření souborů projektu

#### TypeScript

Balíček [řešení](../../../../03-GettingStarted/01-first-server/solution/typescript/package.json) obsahuje reprodukovatelný soubor zámku a skripty pro sestavení. Použijte jeho `tsconfig.json`, vytvořte `src/index.ts`a sestavte pomocí `npm run build`.

#### Python

Vytvořte soubor s názvem *server.py* ve svém editoru.

#### .NET

Nainstalujte požadované balíčky NuGet (v této lekci se používá sada SDK .NET 10):

```sh
dotnet add package ModelContextProtocol --version 2.4.1
dotnet add package Microsoft.Extensions.Hosting --version 10.0.15
```

#### Java

U projektů Java Spring Boot se struktura projektu vytvoří automaticky.

#### Rust

V Rustu se soubor *src/main.rs* vytvoří automaticky při spuštění příkazu `cargo init`. Otevřete soubor a odstraňte výchozí kód.

### -4- Vytvoření kódu serveru

#### TypeScript

Importujte moderní server a vstupní bod pro obsluhu. Registrace umístěte do tovární funkce; vstupní bod pro obsluhu doplní zjišťování, metadata jednotlivých požadavků a pole výsledku na drátové úrovni.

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

V Javě vytvořte základní komponenty serveru. Nejprve upravte hlavní třídu aplikace:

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

Vytvořte službu kalkulačky *src/main/java/com/microsoft/mcp/sample/server/service/CalculatorService.java*:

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
<summary>Volitelné diagnostické komponenty Java</summary>

Tyto doplňky nezabezpečují server
pro produkční prostředí; vzdálené nasazení vyžaduje další opatření.

Vytvořte konfiguraci při spuštění *src/main/java/com/microsoft/mcp/sample/server/config/StartupConfig.java*:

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

Vytvořte řadič stavu *src/main/java/com/microsoft/mcp/sample/server/controller/HealthController.java*:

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

Vytvořte obslužnou rutinu výjimek *src/main/java/com/microsoft/mcp/sample/server/exception/GlobalExceptionHandler.java*:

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

Vytvořte vlastní banner *src/main/resources/banner.txt*:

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

Přidejte následující kód na začátek souboru *src/main.rs* Tím se importují potřebné knihovny a moduly pro váš server MCP.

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

Kalkulačkový server bude jednoduchý server, který umí sčítat dvě čísla. Vytvořme strukturu reprezentující požadavek na kalkulačku.

```rust
#[derive(Debug, serde::Deserialize, schemars::JsonSchema)]
pub struct CalculatorRequest {
    pub a: f64,
    pub b: f64,
}
```

Dále vytvořte strukturu reprezentující kalkulačkový server. Tato struktura bude obsahovat směrovač nástrojů, který slouží k jejich registraci.

```rust
#[derive(Debug, Clone)]
pub struct Calculator {
    tool_router: ToolRouter<Self>,
}
```

Nyní můžeme implementovat `Calculator` strukturu, která vytvoří novou instanci serveru, a implementovat obslužnou rutinu serveru, jež poskytne informace o serveru.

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

Nakonec je potřeba implementovat hlavní funkci, která server spustí. Tato funkce vytvoří instanci `Calculator` struktury a bude ji obsluhovat prostřednictvím standardního vstupu/a výstupu.

```rust
#[tokio::main]
async fn main() -> Result<(), Box<dyn Error>> {
    let service = Calculator::new().serve(stdio()).await?;
    service.waiting().await?;
    Ok(())
}
```

Server je nyní nastaven tak, aby poskytoval základní informace o sobě. Dále přidáme nástroj pro sčítání.

### -5- Přidání nástroje a prostředku

Nástroj a prostředek přidáte následujícím kódem:

#### TypeScript

Uvnitř továrny zaregistrujte nástroj s úplným schématem a šablonu prostředku:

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

Výsledky nástrojů obsahují `content`; výsledky prostředků obsahují `contents`. SDK přidává `resultType: "complete"` na hranici přenosu.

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

V předchozím kódu jsme:

- Definovali nástroj `add` který přijímá parametry `a` a `b`, obojí typu celé číslo.
- Vytvořili prostředek s názvem `greeting` který přijímá parametr `name`.

#### .NET

Přidejte toto do souboru Program.cs:

```csharp
[McpServerToolType]
public static class CalculatorTool
{
    [McpServerTool, Description("Adds two numbers")]
    public static string Add(int a, int b) => $"Sum {a + b}";
}
```

#### Java

Nástroje byly vytvořeny už v předchozím kroku.

#### Rust

Přidejte nový nástroj do bloku `impl Calculator` :

```rust
#[tool(description = "Adds a and b")]
async fn add(
    &self,
    Parameters(CalculatorRequest { a, b }): Parameters<CalculatorRequest>,
) -> String {
    (a + b).to_string()
}
```

### -6- Konečný kód

Přidejme poslední potřebný kód, aby se server mohl spustit:

#### TypeScript

Obsluhujte továrnu místo ručního zapojování zastaralého připojení. Dokončete `src/index.ts`:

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

Vytvořte soubor Program.cs s následujícím obsahem:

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

Vaše úplná hlavní aplikační třída by měla vypadat takto:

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

Konečný kód serveru Rust by měl vypadat takto:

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

### -7- Testování serveru

Spusťte server následujícím příkazem:

#### TypeScript

Před připojením klienta proveďte sestavení:

```sh
npm run build
```

`npm start` čeká na zprávy JSON-RPC na standardním vstupu. Klient nebo Inspector obvykle spustí tento proces sám.

#### Python

```sh
mcp run server.py
```

Server čeká na klienta přes stdio. Před spuštěním
Inspectoru, který spouští vlastní proces serveru, jej zastavte pomocí Ctrl+C.

#### .NET

Z adresáře projektu:

```sh
dotnet run
```

#### Java

```bash
./mvnw clean install -DskipTests
java -jar target/calculator-server-0.0.1-SNAPSHOT.jar
```

#### Rust

Server naformátujte a spusťte následujícími příkazy:

```sh
cargo fmt
cargo run
```

### -8- Spuštění pomocí Inspectoru

Inspector je skvělý nástroj, který dokáže spustit váš server a umožňuje s ním pracovat, abyste mohli ověřit, že funguje. Spusťme ho:

> [!NOTE]
> pole „command“ může vypadat jinak, protože obsahuje příkaz ke spuštění serveru pro vaše konkrétní běhové prostředí/

#### TypeScript

Spusťte Inspector 2.18.0 se zapnutým moderním vyhledáváním:

```sh
npx @modelcontextprotocol/inspector@2.18.0 --cli node build/index.js --protocol-era modern --method tools/list
```

Vyberte éru protokolu **modern** také v uživatelském rozhraní Inspectoru. Klient musí připnout `2026-07-28`; výchozí nastavení klienta SDK je legacy.

#### Python

Z adresáře obsahujícího `server.py`spusťte připnutou verzi Inspectoru:

```sh
npx @modelcontextprotocol/inspector@2.18.0 mcp run server.py
```

Pokud používáte nástroj nebo IDE, které umožňuje konfigurovat příkazy a argumenty pro spouštění skriptů, 
nezapomeňte nastavit `python` do pole `Command` a `server.py` jako `Arguments`. Tím zajistíte správné spuštění skriptu.

#### .NET

Z adresáře projektu:

```sh
npx @modelcontextprotocol/inspector@2.18.0 dotnet run
```

#### Java

Ujistěte se, že kalkulačkový server běží, a poté spusťte Inspector:

```cmd
npx @modelcontextprotocol/inspector@2.18.0
```

Ve webovém rozhraní Inspectoru:

1. Jako typ přenosu vyberte „Streamable HTTP“
2. Nastavte adresu URL na: `http://127.0.0.1:8080/mcp`
3. Klikněte na „Connect“

Následující starší snímek obrazovky z Inspectoru 0.10.2 znázorňuje výsledek nástroje. Ukazuje
zastaralý přenos HTTP+SSE, nikoli současné nastavení Javy uvedené výše.

![Inspector 0.10.2 zobrazující výsledek dělení přes zastaralý přenos HTTP+SSE.](../../../../translated_images/cs/tool.163d33e3ee307e20.webp)

Dále se serverem pracujte.

Následující dva snímky obrazovky zobrazují Inspector 0.8.0 s jiným serverem stdio.
Znázorňují pouze stav připojení, nikoli konfiguraci Javy ani
současné rozhraní Inspectoru.

![Inspector 0.8.0 zobrazující odpojený server stdio a tlačítko Connect.](../../../../translated_images/cs/connect.141db0b2bd05f096.webp)

1. Připojte se k serveru. Starší snímek obrazovky níže zobrazuje zelený indikátor
   **Connected** .

   ![Inspector 0.8.0 zobrazující připojený server stdio a zelený indikátor Connected.](../../../../translated_images/cs/connected.73d1e042c24075d3.webp)

1. Vyberte **Tools**, seznam nástrojů, vyberte `add`a vyplňte hodnoty parametrů.

   Starší snímek obrazovky serveru stdio níže znázorňuje výsledek `add` :

   ![Inspector 0.8.0 zobrazující vstupy 7 a 9 pro sčítání a výsledek 16.](../../../../translated_images/cs/ran-tool.a5a6ee878c1369ec.webp)

Gratulujeme, podařilo se vám vytvořit a spustit váš první server!

#### Rust

Server Rust spustíte pomocí rozhraní příkazového řádku MCP Inspectoru tímto příkazem:

```sh
npx @modelcontextprotocol/inspector@2.18.0 --cli cargo run --protocol-era modern --method tools/call --tool-name add --tool-arg a=1 b=2
```

### Oficiální SDK

MCP nabízí oficiální SDK pro několik jazyků:

- [SDK pro C# SDK](https://github.com/modelcontextprotocol/csharp-sdk) – Vyvíjeno ve spolupráci se společností Microsoft
- [SDK pro Javu](https://github.com/modelcontextprotocol/java-sdk) – Vyvíjeno ve spolupráci se Spring AI
- [SDK pro TypeScript](https://github.com/modelcontextprotocol/typescript-sdk) – Oficiální implementace TypeScriptu
- [SDK pro Python](https://github.com/modelcontextprotocol/python-sdk) – Oficiální implementace Pythonu
- [SDK pro Kotlin](https://github.com/modelcontextprotocol/kotlin-sdk) – Oficiální implementace Kotlinu
- [SDK pro Swift](https://github.com/modelcontextprotocol/swift-sdk) – Vyvíjeno ve spolupráci se společností Loopwork AI
- [SDK pro Rust](https://github.com/modelcontextprotocol/rust-sdk) – Oficiální implementace Rustu

## Klíčová shrnutí

- Nastavení vývojového prostředí MCP je snadné díky SDK pro jednotlivé jazyky
- Tvorba serverů MCP zahrnuje vytváření a registraci nástrojů s jasně definovanými schématy
- Testování a ladění jsou nezbytné pro spolehlivé implementace MCP

## Ověřte si své znalosti

Co se stane, když klient zavolá nástroj serveru? Server spustí obslužnou rutinu nástroje
a vrátí její výsledek klientovi. Bezpečná obslužná rutina musí ověřovat
vstupní hodnoty.

## Ukázky

- [Kalkulačka v Javě](../samples/java/calculator/README.md)
- [Kalkulačka v .NET](../../../../03-GettingStarted/samples/csharp)
- [Kalkulačka v JavaScriptu](../samples/javascript/README.md)
- [Kalkulačka v TypeScriptu](../samples/typescript/README.md)
- [Kalkulačka v Pythonu](../../../../03-GettingStarted/samples/python)
- [Kalkulačka v Rustu](../../../../03-GettingStarted/samples/rust)

## Úkol

Vytvořte jednoduchý server MCP s nástrojem podle vlastního výběru:

1. Implementujte nástroj ve vámi preferovaném jazyce (.NET, Java, Python, TypeScript nebo Rust).
2. Definujte vstupní parametry a návratové hodnoty.
3. Spusťte nástroj Inspector a ověřte, že server funguje podle očekávání.
4. Otestujte implementaci s různými vstupy.

## Řešení

[Řešení](./solution/README.md)

## Další zdroje

- [Vytváření agentů pomocí Model Context Protocol v Azure](https://learn.microsoft.com/azure/developer/ai/intro-agents-mcp)

## Co dál

Další: [Začínáme s klienty MCP](../02-client/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Prohlášení o omezení odpovědnosti**:
Tento dokument byl přeložen pomocí AI překladatelské služby [Co-op Translator](https://github.com/Azure/co-op-translator). Přestože usilujeme o co největší přesnost, mějte prosím na paměti, že automatizované překlady mohou obsahovat chyby nebo nepřesnosti. Originální dokument v jeho mateřském jazyce by měl být považován za autoritativní zdroj. Pro kritické informace se doporučuje profesionální lidský překlad. Nejsme odpovědní za jakékoli nedorozumění nebo nesprávné interpretace vzniklé použitím tohoto překladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->