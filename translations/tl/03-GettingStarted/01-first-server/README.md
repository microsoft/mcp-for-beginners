# Pagsisimula sa MCP

Para sa araling ito, ginagamit ang [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Antas:** Baguhan. **Tinatayang oras:** 45–90 minuto, hindi kasama ang pag-setup.
**Kinakailangan:** [Mga pangunahing konsepto](../../01-CoreConcepts/README.md) at mga batayan ng
programming sa wikang pinili mo.

**Paglalakbay:** [Nakaraan: Mga pangunahing konsepto](../../01-CoreConcepts/README.md) |
[Susunod: Gumawa ng client](../02-client/README.md).

Maligayang pagdating sa mga unang hakbang mo sa Model Context Protocol (MCP)! Baguhan ka man sa MCP o nais pang palalimin ang iyong kaalaman, gagabayan ka ng gabay na ito sa mahahalagang proseso ng pag-setup at pag-develop. Malalaman mo kung paano nagbibigay-daan ang MCP sa tuluy-tuloy na integrasyon ng mga AI model at application, at kung paano ihanda agad ang iyong environment para bumuo at sumubok ng mga solusyong pinapagana ng MCP.

> TLDR; Kung gumagawa ka ng mga AI app, alam mong maaari kang magdagdag ng mga tool at iba pang resource sa iyong LLM (large language model)upang magkaroon ito ng mas maraming kaalaman. Gayunman, kung ilalagay mo ang mga tool at resource na iyon sa isang server, magagamit ng anumang client ang mga kakayahan ng app at server/kahit walang LLM.

## Pangkalahatang-ideya

Gagabayan ka ng araling ito sa pagbuo at pagsubok ng isang batayang MCP server. Ipinapakilala ng
susunod na aralin ang isang client na kumokonekta rito.

Ang Model Context Protocol (MCP) ay isang bukas na protocol na nagtatakda ng pamantayan kung paano nagbibigay ng context ang mga application sa mga LLM. Isipin ang MCP bilang USB-C port para sa mga AI application—nagbibigay ito ng standardized na paraan para ikonekta ang mga AI model sa iba't ibang data source at tool.

## Mga Layunin sa Pagkatuto

Sa pagtatapos ng araling ito, magagawa mong:

- Mag-set up ng mga development environment para sa MCP sa C#, Java, Python, TypeScript, at Rust
- Bumuo ng lokal na MCP server na may mga tool at resource na partikular sa wika
- Subukan ang server at lutasin ang mga karaniwang problema sa pag-setup

## Pag-set Up ng Iyong MCP Environment

Bago ka magsimulang gumamit ng MCP, mahalagang ihanda ang iyong development environment at unawain ang batayang workflow. Gagabayan ka ng seksiyong ito sa mga paunang hakbang sa pag-setup upang maging maayos ang pagsisimula mo sa MCP.

### Mga Kinakailangan

Bago sumabak sa pag-develop gamit ang MCP, tiyaking mayroon ka ng sumusunod:

- **Development environment**: Para sa wikang pinili mo (C#, Java, Python, TypeScript, o Rust)
- **IDE/Editor**: Visual Studio, Visual Studio Code, IntelliJ, Eclipse, PyCharm, o anumang makabagong code editor
- **Mga package manager**: NuGet, Maven/Gradle, pip, npm/yarn, o Cargo
- **Mga API key**: Hindi kailangan para sa lokal na server. Maaaring mangailangan ng key ang mga halimbawang tumatawag sa isang AI
  service; huwag itong i-commit kailanman sa source control.

## Batayang Istruktura ng MCP Server

Karaniwang kasama sa isang MCP server ang:

- **Konpigurasyon ng server**: Pag-set up ng port, authentication, at iba pang setting
- **Mga resource**: Data at context na ginagawang available sa mga LLM
- **Mga tool**: Mga function na maaaring tawagin ng mga model
- **Mga prompt**: Mga template para bumuo o mag-ayos ng teksto

Sa pagsasanay, gagawa ka ng server, magrerehistro ng tool, at sisimulan ito para
humawak ng mga request. Nagrerehistro rin ang halimbawa sa TypeScript ng greeting resource
at prompt para sa pagsusuri ng code.

### Ano ang hitsura ng isang request at response

Binubuo para sa iyo ng SDK ang JSON-RPC envelope, pero makatutulong na makilala ito
kapag nagbabasa ka ng mga log o trace ng Inspector. Narito ang isang `tools/call` request para sa
`add` tool na gagawin mo, kasunod ang resulta nito. Kapareho ng hugis nito ang nasa
nakabahaging wire transcript ng [kurso](../../../../03-GettingStarted/17-stateless-core/wire-transcript.json).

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

| Field | Kahulugan |
| --- | --- |
| `jsonrpc`, `id` | Pag-frame ng JSON-RPC 2.0. Inuulit ng response ang request `id` nito para maitugma ito ng client. Gumagamit ng bagong halaga ang retry `id`. |
| `method`, `params.name`, `params.arguments` | Gagawin: tawagin ang `add` tool gamit ang mga argumentong ito. |
| `_meta` › `protocolVersion` | Kinakailangan sa bawat request. Sumasagot ang server `-32022` kung hindi nito sinusuportahan ang bersyon. |
| `_meta` › `clientCapabilities` | Kinakailangan sa bawat request, kahit walang laman. HINDI DAPAT maghinuha ang mga server ng mga kakayahan mula sa mga naunang request. |
| `_meta` › `clientInfo` | Opsyonal. DAPAT itong ipadala ng mga client. Iniulat ito ng mismong client at hindi beripikado, kaya HINDI DAPAT itong gamitin ng mga server sa mga pasyang panseguridad. Dapat dumaan ang mga kredensyal sa transport, gaya ng HTTP `Authorization` header, at hindi rito. |
| `result.resultType` | Kinakailangan sa mga resultang gumagamit ng 2026-07-28. `complete` ay nangangahulugang ito ang huling sagot. |
| `result.content` | Ang output ng tool. Resulta pa rin ang nabigong pagtawag sa tool, na may `isError: true`. |
| `result._meta` › `serverInfo` | Opsyonal. DAPAT itong ipadala ng mga server; iniulat ito ng mismong server, gaya ng `clientInfo`. |

Walang `initialize` handshake bago ang request na ito at walang session ID: taglay ng bawat
request ang sarili nitong bersyon at mga kakayahan. Sa HTTP, ang parehong halaga ay
sinasalamin din sa mga `Mcp-Method`, `Mcp-Name`at `MCP-Protocol-Version`
header, na makikita mo sa [HTTP streaming](../06-http-streaming/README.md).
Para sa kumpletong listahan ng mga field sa bawat request, tingnan ang
[Mga pangkalahatang field: `_meta`](https://modelcontextprotocol.io/specification/2026-07-28/basic#_meta).

## Pagsubok at Pag-debug

Bago mo simulang subukan ang iyong MCP server, mahalagang maunawaan ang mga available na tool at pinakamahuhusay na kasanayan sa pag-debug. Tinitiyak ng epektibong pagsubok na kumikilos ang server ayon sa inaasahan at tinutulungan ka nitong mabilis na matukoy at malutas ang mga problema. Inilalatag sa sumusunod na seksiyon ang mga inirerekomendang paraan para patunayan ang iyong implementasyon ng MCP.

Nagbibigay ang MCP ng mga tool para tulungan kang subukan at i-debug ang iyong mga server:

- **Inspector tool**, nagbibigay-daan sa iyo ang graphical interface na ito na kumonekta sa iyong server at subukan ang mga tool, prompt, at resource nito.
- **curl**, maaari ka ring kumonekta sa iyong server gamit ang command-line tool gaya ng curl o iba pang client na makakagawa at makakapagpatakbo ng mga HTTP command.

### Paggamit ng MCP Inspector

Ang [MCP Inspector](https://github.com/modelcontextprotocol/inspector) ay isang visual na tool sa pagsubok na tumutulong sa iyo na:

1. **Tuklasin ang mga Kakayahan ng Server**: Awtomatikong makita ang mga available na resource, tool, at prompt
2. **Subukan ang Pagpapatakbo ng Tool**: Subukan ang iba't ibang parameter at tingnan ang mga tugon nang real-time
3. **Tingnan ang Metadata ng Server**: Suriin ang impormasyon, schema, at konpigurasyon ng server

```bash
# ex TypeScript, installing and running MCP Inspector
npx @modelcontextprotocol/inspector@2.18.0 node build/index.js
```

Patakbuhin ito mula sa binuong [solusyon sa TypeScript](./solution/typescript/README.md).
Piliin ang makabagong panahon ng protocol sa Inspector, pagkatapos ay kumonekta sa server at
ilista ang mga tool nito. Kung hindi available ang bersyong 2.18.0 sa iyong npm registry, tingnan ang
aralin tungkol sa [Inspector](../13-mcp-inspector/README.md#installation) para sa alternatibong
opisyal na release.

Ipinapakita ng mas lumang screenshot na ito ng Inspector 0.8.0 ang isang nakakonektang stdio server:
makikita ang berdeng **Nakakonekta** na indikasyon. Hindi dapat gamiting
sanggunian ang layout at mga tab nito para sa Inspector 2.18.0.

![Inspector 0.8.0 na nagpapakita ng nakakonektang stdio server at berdeng indikasyong Nakakonekta.](../../../../translated_images/tl/connected.73d1e042c24075d3.webp)

## Mga Karaniwang Problema sa Pag-setup at mga Solusyon

| Problema | Posibleng Solusyon |
|-------|-------------------|
| Tinanggihan ang koneksyon | Tingnan kung tumatakbo ang server at tama ang port |
| Mga error sa pagpapatakbo ng tool | Suriin ang pagpapatunay ng parameter at paghawak sa error |
| Mga pagkabigo sa authentication | Tiyakin ang mga API key at pahintulot |
| Mga error sa pagpapatunay ng schema | Tiyaking tugma ang mga parameter sa tinukoy na schema |
| Hindi nagsisimula ang server | Tingnan kung may magkasalungat na port o nawawalang dependency |
| Mga error sa CORS | I-configure ang wastong mga CORS header para sa mga cross-origin request |
| Mga problema sa authentication | Tiyakin ang bisa ng token at mga pahintulot |

## Lokal na Pag-develop

Para sa lokal na pag-develop, maaaring simulan ng isang client ang server bilang subprocess at
magpalitan ng mga mensahe gamit ang standard input at output (stdio). Ipinapaliwanag ng
[solusyon sa TypeScript](./solution/typescript/README.md) kung paano ito buuin
at patakbuhin. Naghihintay ito ng mga mensahe ng MCP sa stdin at hindi nagbubukas ng HTTP port;
huwag itong subukang konektahan gamit ang URL ng browser.

## Pagbuo ng Una Mong MCP Server

Natalakay na natin ang [mga pangunahing konsepto](../../01-CoreConcepts/README.md) sa nakaraang aralin; panahon na para gamitin ang kaalamang iyon.

### Mga kayang gawin ng server

Bago tayo magsimulang magsulat ng code, alalahanin muna natin ang mga kayang gawin ng server:

Halimbawa, kayang gawin ng MCP server ang mga sumusunod:

- Mag-access ng mga lokal na file at database
- Kumonekta sa mga remote API
- Magsagawa ng mga pagkukuwenta
- Makipag-integrate sa iba pang tool at serbisyo
- Magbigay ng user interface para sa pakikipag-ugnayan

Ngayong alam na natin kung ano ang magagawa natin dito, magsimula na tayong mag-code.

## Pagsasanay: Paglikha ng server

Pumili ng isang wika at sundin ang kaugnay nitong seksiyon sa bawat hakbang. Para gumawa ng server:

- I-install ang MCP SDK.
- Gumawa ng proyekto at i-set up ang istruktura nito.
- Isulat ang code ng server.
- Subukan ang server.

### -1- Gumawa ng proyekto

#### TypeScript

Gamitin ang naka-check in na [solusyon sa TypeScript](solution/typescript/README.md), o gumawa ng bagong ES module na proyekto:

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

Para sa Java, gumawa ng Spring Boot na proyekto:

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

I-extract ang zip file:

```bash
unzip calculator-server.zip -d calculator-server
cd calculator-server
```

Idagdag ang sumusunod na kumpletong konpigurasyon sa iyong *pom.xml* file:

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

Gumagamit ang naka-check in na sample ng Spring Boot 4.1.2, Spring AI 2.1.0, MCP Java SDK
2.2.0, at Java 25. Hindi kailangan ang mga snapshot o milestone repository.

Piliin ang self-contained na makabagong protocol na inihahatid sa `/mcp`, sa
*src/main/resources/application.properties*. Huwag umasa sa
default ng transport o ipalit ang lumang session-based na Streamable HTTP mode:

```properties
spring.application.name=calculator-server
server.address=127.0.0.1

# Serve MCP over the Streamable HTTP transport at http://localhost:8080/mcp
spring.ai.mcp.server.name=calculator-server
spring.ai.mcp.server.version=1.0.0
spring.ai.mcp.server.protocol=MODERN
```

Para sa lokal na HTTP server, kopyahin ang naka-check in na
[`TransportSecurityConfig.java`](../../../../03-GettingStarted/01-first-server/solution/java/src/main/java/com/microsoft/mcp/sample/server/config/TransportSecurityConfig.java)
sa kaparehong path ng package sa proyekto mo. Pinapatunayan nito ang mga Host at Origin header
para sa loopback access. Lokal na halimbawa ang server at hindi ito ligtas para sa remote
deployment.

#### Rust

```sh
mkdir calculator-server
cd calculator-server
cargo init
```

### -2- Magdagdag ng mga dependency

Ngayong nagawa mo na ang proyekto, idagdag naman natin ang mga dependency:

#### TypeScript

Gamitin ang Node.js 26.14.0 LTS. I-install ang magkakahiwalay na SDK, hindi ang lumang monolithic package:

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

Sa macOS o Linux, i-activate ang environment gamit ang `source venv/bin/activate`
sa halip.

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

### -3- Gumawa ng mga file ng proyekto

#### TypeScript

Kasama sa [package ng solusyon](../../../../03-GettingStarted/01-first-server/solution/typescript/package.json) ang reproducible na lockfile at mga build script. Gamitin ang `tsconfig.json`, likhain ang `src/index.ts`, at buuin gamit ang `npm run build`.

#### Python

Gumawa ng file na pinangalanang *server.py* sa iyong editor.

#### .NET

I-install ang mga kinakailangang NuGet package (ginagamit sa araling ito ang .NET 10 SDK):

```sh
dotnet add package ModelContextProtocol --version 2.4.1
dotnet add package Microsoft.Extensions.Hosting --version 10.0.15
```

#### Java

Para sa mga Java Spring Boot na proyekto, awtomatikong ginagawa ang istruktura ng proyekto.

#### Rust

Para sa Rust, ginagawa bilang default ang file na *src/main.rs* kapag pinatakbo mo ang `cargo init`. Buksan ang file at burahin ang default na code.

### -4- Gumawa ng code ng server

#### TypeScript

I-import ang makabagong server at entry para sa paghahatid. Ilagay ang mga pagpaparehistro sa isang factory; idinaragdag ng entry para sa paghahatid ang discovery, metadata sa bawat request, at mga field ng resulta sa wire.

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

Para sa Java, gawin ang mga pangunahing bahagi ng server. Una, baguhin ang pangunahing klase ng application:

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

Gumawa ng serbisyo ng calculator *src/main/java/com/microsoft/mcp/sample/server/service/CalculatorService.java*:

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
<summary>Opsyonal na mga bahagi para sa diagnostic ng Java</summary>

Hindi ginagawang ligtas ng mga karagdagang ito ang server
para sa production; nangangailangan ang remote deployment ng mga karagdagang kontrol.

Gumawa ng konpigurasyon sa pagsisimula *src/main/java/com/microsoft/mcp/sample/server/config/StartupConfig.java*:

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

Gumawa ng health controller *src/main/java/com/microsoft/mcp/sample/server/controller/HealthController.java*:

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

Gumawa ng exception handler *src/main/java/com/microsoft/mcp/sample/server/exception/GlobalExceptionHandler.java*:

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

Gumawa ng custom na banner *src/main/resources/banner.txt*:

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

Idagdag ang sumusunod na code sa itaas ng *src/main.rs* file. Ini-import nito ang mga kinakailangang library at module para sa iyong MCP server.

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

Magiging simple lang ang calculator server na ito: magdadagdag ito ng dalawang numero. Gumawa tayo ng struct na kakatawan sa kahilingan sa calculator.

```rust
#[derive(Debug, serde::Deserialize, schemars::JsonSchema)]
pub struct CalculatorRequest {
    pub a: f64,
    pub b: f64,
}
```

Susunod, gumawa ng struct na kakatawan sa calculator server. Maglalaman ang struct na ito ng tool router na ginagamit sa pagrerehistro ng mga tool.

```rust
#[derive(Debug, Clone)]
pub struct Calculator {
    tool_router: ToolRouter<Self>,
}
```

Ngayon, maipapatupad na natin ang `Calculator` struct para gumawa ng bagong instance ng server, at ipatupad ang server handler para magbigay ng impormasyon tungkol sa server.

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

Panghuli, kailangan nating ipatupad ang main function para simulan ang server. Gagawa ang function na ito ng instance ng `Calculator` struct at ihahatid ito gamit ang standard input/output.

```rust
#[tokio::main]
async fn main() -> Result<(), Box<dyn Error>> {
    let service = Calculator::new().serve(stdio()).await?;
    service.waiting().await?;
    Ok(())
}
```

Naka-set up na ang server para magbigay ng pangunahing impormasyon tungkol sa sarili nito. Susunod, magdaragdag tayo ng tool para magsagawa ng pagdaragdag.

### -5- Pagdaragdag ng tool at resource

Magdagdag ng tool at resource sa pamamagitan ng pagdaragdag ng sumusunod na code:

#### TypeScript

Sa loob ng factory, magrehistro ng tool na may kumpletong schema at resource template:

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

Naglalaman ang mga resulta ng tool ng `content`; naglalaman naman ang mga resulta ng resource ng `contents`. Idinadagdag ng SDK ang `resultType: "complete"` sa wire boundary.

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

Sa naunang code, ginawa natin ang mga sumusunod:

- Nagdefine ng tool `add` na tumatanggap ng mga parameter `a` at `b`, na parehong integer.
- Gumawa ng resource na tinatawag na `greeting` na tumatanggap ng parameter `name`.

#### .NET

Idagdag ito sa iyong Program.cs file:

```csharp
[McpServerToolType]
public static class CalculatorTool
{
    [McpServerTool, Description("Adds two numbers")]
    public static string Add(int a, int b) => $"Sum {a + b}";
}
```

#### Java

Nagawa na ang mga tool sa naunang hakbang.

#### Rust

Magdagdag ng bagong tool sa loob ng `impl Calculator` block:

```rust
#[tool(description = "Adds a and b")]
async fn add(
    &self,
    Parameters(CalculatorRequest { a, b }): Parameters<CalculatorRequest>,
) -> String {
    (a + b).to_string()
}
```

### -6- Panghuling code

Idagdag natin ang huling code na kailangan para masimulan ang server:

#### TypeScript

I-serve ang factory sa halip na manu-manong i-wire ang legacy na koneksyon. Kumpletuhin ang `src/index.ts`:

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

Gumawa ng Program.cs file na may sumusunod na content:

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

Ganito dapat ang hitsura ng kumpletong main application class mo:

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

Ganito dapat ang hitsura ng panghuling code para sa Rust server:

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

### -7- Pagsubok sa server

Simulan ang server gamit ang sumusunod na command:

#### TypeScript

I-build ito bago kumonekta ang client:

```sh
npm run build
```

`npm start` naghihintay ng JSON-RPC sa stdin. Karaniwang ang client o Inspector mismo ang nagpapasimula ng prosesong ito.

#### Python

```sh
mcp run server.py
```

Naghihintay ang server ng client sa pamamagitan ng stdio. Ihinto ito gamit ang Ctrl+C bago simulan ang
Inspector, na nagpapasimula ng sarili nitong proseso ng server.

#### .NET

Mula sa direktoryo ng proyekto:

```sh
dotnet run
```

#### Java

```bash
./mvnw clean install -DskipTests
java -jar target/calculator-server-0.0.1-SNAPSHOT.jar
```

#### Rust

Patakbuhin ang mga sumusunod na command para i-format at patakbuhin ang server:

```sh
cargo fmt
cargo run
```

### -8- Pagpapatakbo gamit ang Inspector

Mahusay na tool ang Inspector na kayang simulan ang server mo at nagbibigay-daan sa iyong makipag-ugnayan dito para masubukan kung gumagana ito. Simulan natin ito:

> [!NOTE]
> maaaring iba ang ipinapakita nito sa field na "command" dahil nakasaad doon ang command para magpatakbo ng server gamit ang partikular mong runtime/

#### TypeScript

Patakbuhin ang Inspector 2.18.0 nang naka-enable ang modern discovery:

```sh
npx @modelcontextprotocol/inspector@2.18.0 --cli node build/index.js --protocol-era modern --method tools/list
```

Piliin ang panahon ng protocol na **modern** sa UI ng Inspector din. Dapat itakda ng client ang `2026-07-28`; legacy ang default ng SDK client.

#### Python

Mula sa direktoryong kinaroroonan ng `server.py`, simulan ang nakatakdang bersyon ng Inspector:

```sh
npx @modelcontextprotocol/inspector@2.18.0 mcp run server.py
```

Kung gumagamit ka ng tool o IDE na nagbibigay-daan sa pag-configure ng mga command at argument para magpatakbo ng mga script, 
tiyaking itakda ang `python` sa field na `Command` at ang `server.py` bilang `Arguments`. Tinitiyak nito na tama ang pagpapatakbo ng script.

#### .NET

Mula sa direktoryo ng proyekto:

```sh
npx @modelcontextprotocol/inspector@2.18.0 dotnet run
```

#### Java

Tiyaking tumatakbo ang calculator server mo, pagkatapos ay simulan ang Inspector:

```cmd
npx @modelcontextprotocol/inspector@2.18.0
```

Sa web interface ng Inspector:

1. Piliin ang "Streamable HTTP" bilang uri ng transport
2. Itakda ang URL sa: `http://127.0.0.1:8080/mcp`
3. I-click ang "Connect"

Ipinapakita ng sumusunod na mas lumang screenshot ng Inspector 0.10.2 ang resulta ng isang tool. Ipinapakita nito ang
hindi na ginagamit na HTTP+SSE transport, hindi ang kasalukuyang Java setup sa itaas.

![Ipinapakita ng Inspector 0.10.2 ang resulta ng paghahati gamit ang legacy na HTTP+SSE.](../../../../translated_images/tl/tool.163d33e3ee307e20.webp)

Susunod, makipag-ugnayan sa server.

Ipinapakita ng susunod na dalawang screenshot ang Inspector 0.8.0 na may ibang stdio server.
Katayuan lang ng koneksyon ang ipinapakita ng mga ito, hindi ang Java configuration o ang
kasalukuyang layout ng Inspector.

![Ipinapakita ng Inspector 0.8.0 ang isang hindi nakakonektang stdio server at ang button na Connect.](../../../../translated_images/tl/connect.141db0b2bd05f096.webp)

1. Kumonekta sa server. Ipinapakita ng mas lumang screenshot sa ibaba ang berdeng
   **Connected** indikasyon.

   ![Ipinapakita ng Inspector 0.8.0 ang nakakonektang stdio server at ang berdeng indikasyong Connected.](../../../../translated_images/tl/connected.73d1e042c24075d3.webp)

1. Piliin ang **Tools**, para ilista ang mga tool, piliin ang `add`, at punan ang mga value ng parameter.

   Ipinapakita ng mas lumang stdio screenshot sa ibaba ang resulta ng `add` :

   ![Ipinapakita ng Inspector 0.8.0 ang mga input na 7 at 9 para sa pagdaragdag at ang resultang 16.](../../../../translated_images/tl/ran-tool.a5a6ee878c1369ec.webp)

Binabati kita, nagawa at napagana mo na ang una mong server!

#### Rust

Para patakbuhin ang Rust server gamit ang MCP Inspector CLI, gamitin ang sumusunod na command:

```sh
npx @modelcontextprotocol/inspector@2.18.0 --cli cargo run --protocol-era modern --method tools/call --tool-name add --tool-arg a=1 b=2
```

### Mga opisyal na SDK

Nagbibigay ang MCP ng mga opisyal na SDK para sa maraming wika:

- [C# SDK](https://github.com/modelcontextprotocol/csharp-sdk) - Pinananatili sa pakikipagtulungan sa Microsoft
- [Java SDK](https://github.com/modelcontextprotocol/java-sdk) - Pinananatili sa pakikipagtulungan sa Spring AI
- [TypeScript SDK](https://github.com/modelcontextprotocol/typescript-sdk) - Ang opisyal na implementasyon para sa TypeScript
- [Python SDK](https://github.com/modelcontextprotocol/python-sdk) - Ang opisyal na implementasyon para sa Python
- [Kotlin SDK](https://github.com/modelcontextprotocol/kotlin-sdk) - Ang opisyal na implementasyon para sa Kotlin
- [Swift SDK](https://github.com/modelcontextprotocol/swift-sdk) - Pinananatili sa pakikipagtulungan sa Loopwork AI
- [Rust SDK](https://github.com/modelcontextprotocol/rust-sdk) - Ang opisyal na implementasyon para sa Rust

## Mahahalagang punto

- Madaling mag-set up ng MCP development environment gamit ang mga SDK na nakalaan para sa bawat wika
- Sa pagbuo ng mga MCP server, gumagawa at nagrerehistro ng mga tool na may malinaw na schema
- Mahalaga ang pagsubok at pag-debug para sa maaasahang mga implementasyon ng MCP

## Suriin ang iyong pagkaunawa

Ano ang nangyayari kapag tumawag ang isang client sa tool ng server? Pinapatakbo ng server ang tool
handler at ibinabalik ang resulta nito sa client. Dapat tiyakin ng ligtas na handler na wasto ang
mga input nito.

## Mga halimbawa

- [Java Calculator](../samples/java/calculator/README.md)
- [.NET Calculator](../../../../03-GettingStarted/samples/csharp)
- [JavaScript Calculator](../samples/javascript/README.md)
- [TypeScript Calculator](../samples/typescript/README.md)
- [Python Calculator](../../../../03-GettingStarted/samples/python)
- [Rust Calculator](../../../../03-GettingStarted/samples/rust)

## Takdang-aralin

Gumawa ng simpleng MCP server na may tool na ikaw ang pipili:

1. Ipatupad ang tool sa wikang gusto mo (.NET, Java, Python, TypeScript, o Rust).
2. Tukuyin ang mga input parameter at return value.
3. Patakbuhin ang Inspector tool para matiyak na gumagana ang server ayon sa nilalayon.
4. Subukan ang implementasyon gamit ang iba't ibang input.

## Solusyon

[Solusyon](./solution/README.md)

## Mga karagdagang mapagkukunan

- [Bumuo ng mga agent gamit ang Model Context Protocol sa Azure](https://learn.microsoft.com/azure/developer/ai/intro-agents-mcp)

## Ano ang susunod

Susunod: [Pagsisimula sa mga MCP Client](../02-client/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Pagtatanggi**:
Ang dokumentong ito ay isinalin gamit ang serbisyo ng AI translation na [Co-op Translator](https://github.com/Azure/co-op-translator). Bagama't nagsusumikap kami para sa katumpakan, pakatandaan na ang awtomatikong pagsasalin ay maaaring maglaman ng mga pagkakamali o hindi pagkakatugma. Ang orihinal na dokumento sa orihinal nitong wika ang dapat ituring na pangunahing sanggunian. Para sa mahahalagang impormasyon, inirerekomenda ang propesyonal na pagsasalin ng tao. Hindi kami mananagot sa anumang maling pagkakaintindi o maling interpretasyon na nagmula sa paggamit ng pagsasaling ito.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->