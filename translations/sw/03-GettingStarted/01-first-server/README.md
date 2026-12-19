# Kuanza kutumia MCP

Somo hili linahusu [vipimo vya MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Kiwango:** Mwanzo. **Makadirio ya muda:** Dakika 45–90, bila kujumuisha usanidi.
**Sharti la awali:** [Dhana za msingi](../../01-CoreConcepts/README.md) na misingi ya
upangaji programu katika lugha uliyochagua.

**Mtiririko wa masomo:** [Iliyotangulia: Dhana za msingi](../../01-CoreConcepts/README.md) |
[Linalofuata: Kuunda mteja](../02-client/README.md).

Karibu katika hatua zako za kwanza za kutumia Itifaki ya Muktadha wa Modeli (MCP)! Iwe wewe ni mgeni katika MCP au unataka kuongeza uelewa wako, mwongozo huu utakuelekeza katika mchakato muhimu wa usanidi na uendelezaji. Utajifunza jinsi MCP inavyowezesha miunganisho rahisi kati ya modeli za AI na programu, na jinsi ya kuandaa mazingira yako haraka ili kuunda na kujaribu suluhisho zinazotumia MCP.

> Kwa kifupi; ikiwa unatengeneza programu za AI, unajua kwamba unaweza kuongeza zana na rasilimali nyingine kwenye LLM yako (modeli kubwa ya lugha), ili kuifanya LLM iwe na maarifa zaidi. Hata hivyo, ukiweka zana na rasilimali hizo kwenye seva, uwezo wa programu na seva unaweza kutumiwa na mteja yeyote/bila LLM.

## Muhtasari

Somo hili litakuongoza katika kuunda na kujaribu seva ya msingi ya MCP. Somo
linalofuata litatambulisha mteja anayeiunganisha.

Itifaki ya Muktadha wa Modeli (MCP) ni itifaki huria inayosanifisha jinsi programu zinavyotoa muktadha kwa LLM. Fikiria MCP kama mlango wa USB-C wa programu za AI—hutoa njia sanifu ya kuunganisha modeli za AI na vyanzo tofauti vya data na zana.

## Malengo ya Kujifunza

Mwisho wa somo hili, utaweza:

- Kuweka mazingira ya uendelezaji wa MCP katika C#, Java, Python, TypeScript na Rust
- Kuunda seva ya ndani ya MCP yenye zana na rasilimali mahususi kwa lugha
- Kujaribu seva na kutatua matatizo ya kawaida ya usanidi

## Kuweka Mazingira Yako ya MCP

Kabla ya kuanza kutumia MCP, ni muhimu kuandaa mazingira yako ya uendelezaji na kuelewa mtiririko wa msingi wa kazi. Sehemu hii itakuongoza katika hatua za awali za usanidi ili kuhakikisha unaanza kwa urahisi kutumia MCP.

### Mahitaji ya Awali

Kabla ya kuanza uendelezaji wa MCP, hakikisha una:

- **Mazingira ya Uendelezaji**: Kwa lugha uliyochagua (C#, Java, Python, TypeScript au Rust)
- **IDE/Kihariri**: Visual Studio, Visual Studio Code, IntelliJ, Eclipse, PyCharm, au kihariri chochote cha kisasa cha msimbo
- **Wasimamizi wa Vifurushi**: NuGet, Maven/Gradle, pip, npm/yarn au Cargo
- **Funguo za API**: Hazihitajiki kwa seva ya ndani. Mifano inayotumia AI
  huenda ikahitaji ufunguo; usiwahi kuuhifadhi kwenye mfumo wa udhibiti wa msimbo.

## Muundo wa Msingi wa Seva ya MCP

Seva ya MCP kwa kawaida huwa na:

- **Usanidi wa Seva**: Kuweka mlango, uthibitishaji na mipangilio mingine
- **Rasilimali**: Data na muktadha unaopatikana kwa LLM
- **Zana**: Utendaji ambao modeli zinaweza kutumia
- **Maelekezo**: Violezo vya kuunda au kupanga maandishi

Katika zoezi hili, utaunda seva, kusajili zana na kuiwasha ili
ishughulikie maombi. Mfano wa TypeScript pia husajili rasilimali ya salamu
na agizo la kukagua msimbo.

### Jinsi ombi na jibu moja vinavyoonekana

SDK hukuundia bahasha ya JSON-RPC, lakini ni vyema kuitambua
unaposoma kumbukumbu au mfuatilio wa Inspector. Huu hapa ni `tools/call` ombi la
`add` zana utakayounda, likifuatiwa na matokeo yake. Muundo wake unalingana na
maandishi ya waya ya [pamoja ya kozi](../../../../03-GettingStarted/17-stateless-core/wire-transcript.json).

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

| Sehemu | Maana yake |
| --- | --- |
| `jsonrpc`, `id` | Muundo wa JSON-RPC 2.0. Jibu hurudia `id` ya ombi ili mteja aweze kulilinganisha. Jaribio jipya hutumia `id`. |
| `method`, `params.name`, `params.arguments` | Cha kufanya: ita `add` zana kwa kutumia hoja hizi. |
| `_meta` › `protocolVersion` | Huhitajika katika kila ombi. Seva hujibu `-32022` ikiwa haitumii toleo hilo. |
| `_meta` › `clientCapabilities` | Huhitajika katika kila ombi, hata ikiwa hakuna chochote. Seva HAZIPASWI kukisia uwezo kutokana na maombi ya awali. |
| `_meta` › `clientInfo` | Si lazima. Wateja WANAPASWA kuituma. Taarifa hii hutolewa na mteja mwenyewe na haijathibitishwa, kwa hiyo seva HAZIPASWI kuitumia kufanya maamuzi ya usalama. Hati za utambulisho hupitishwa kupitia usafirishaji, kama vile kichwa cha HTTP cha `Authorization` , wala si hapa. |
| `result.resultType` | Huhitajika katika matokeo ya 2026-07-28. `complete` humaanisha kuwa hili ndilo jibu la mwisho. |
| `result.content` | Matokeo ya zana. Hata simu ya zana iliyoshindwa bado ni matokeo, ikiwa na `isError: true`. |
| `result._meta` › `serverInfo` | Si lazima. Seva ZINAPASWA kuituma; taarifa yake hutolewa na seva yenyewe, kama `clientInfo`. |

Hakuna `initialize` makubaliano ya awali kabla ya ombi hili wala kitambulisho cha kipindi: kila
ombi hubeba toleo na uwezo wake yenyewe. Kupitia HTTP, thamani hizo hizo
pia huakisiwa katika vichwa vya `Mcp-Method`, `Mcp-Name`na `MCP-Protocol-Version`
, utakavyokutana navyo katika [utiririshaji wa HTTP](../06-http-streaming/README.md).
Kwa orodha kamili ya sehemu zinazohusu kila ombi, angalia
[Sehemu za jumla: `_meta`](https://modelcontextprotocol.io/specification/2026-07-28/basic#_meta).

## Kujaribu na Kutatua Hitilafu

Kabla ya kuanza kujaribu seva yako ya MCP, ni muhimu kuelewa zana zinazopatikana na mbinu bora za kutatua hitilafu. Majaribio bora huhakikisha seva yako inafanya kazi inavyotarajiwa na hukusaidia kutambua na kutatua matatizo haraka. Sehemu ifuatayo inaeleza mbinu zinazopendekezwa za kuthibitisha utekelezaji wako wa MCP.

MCP hutoa zana za kukusaidia kujaribu na kutatua hitilafu kwenye seva zako:

- **Zana ya Inspector**, kiolesura hiki cha picha hukuwezesha kuunganisha seva yako na kujaribu zana, maelekezo na rasilimali zako.
- **curl**, unaweza pia kuunganisha seva yako kwa kutumia zana ya mstari wa amri kama curl, au wateja wengine wanaoweza kuunda na kutuma amri za HTTP.

### Kutumia MCP Inspector

Zana ya [MCP Inspector](https://github.com/modelcontextprotocol/inspector) ni zana ya majaribio ya kuona inayokusaidia:

1. **Kugundua Uwezo wa Seva**: Kutambua kiotomatiki rasilimali, zana na maelekezo yanayopatikana
2. **Kujaribu Utekelezaji wa Zana**: Kujaribu vigezo tofauti na kuona majibu papo hapo
3. **Kuangalia Metadata ya Seva**: Kukagua maelezo, miundo na usanidi wa seva

```bash
# ex TypeScript, installing and running MCP Inspector
npx @modelcontextprotocol/inspector@2.18.0 node build/index.js
```

Endesha hili kutoka kwenye suluhisho la [TypeScript lililoundwa](./solution/typescript/README.md).
Chagua enzi ya kisasa ya itifaki katika Inspector, kisha uunganishe kwenye seva na
uorodheshe zana zake. Ikiwa toleo la 2.18.0 halipatikani katika sajili yako ya npm, tazama
somo la [Inspector](../13-mcp-inspector/README.md#installation) kwa
mbadala wa toleo rasmi.

Picha hii ya zamani ya Inspector 0.8.0 inaonyesha seva ya stdio iliyounganishwa:
kiashiria cha kijani cha **Imeunganishwa** kinaonekana. Muundo wake na vichupo si
kielelezo cha Inspector 2.18.0.

![Inspector 0.8.0 ikionyesha seva ya stdio iliyounganishwa na kiashiria cha kijani cha Imeunganishwa.](../../../../translated_images/sw/connected.73d1e042c24075d3.webp)

## Matatizo ya Kawaida ya Usanidi na Suluhisho Zake

| Tatizo | Suluhisho Linalowezekana |
|-------|-------------------|
| Muunganisho umekataliwa | Angalia ikiwa seva inaendeshwa na mlango ni sahihi |
| Hitilafu za utekelezaji wa zana | Kagua uthibitishaji wa vigezo na ushughulikiaji wa hitilafu |
| Hitilafu za uthibitishaji | Thibitisha funguo za API na ruhusa |
| Hitilafu za uthibitishaji wa schema | Hakikisha vigezo vinalingana na schema iliyobainishwa |
| Seva haianzi | Angalia migongano ya milango au vitegemezi vinavyokosekana |
| Hitilafu za CORS | Sanidi vichwa sahihi vya CORS kwa maombi ya vyanzo tofauti |
| Matatizo ya uthibitishaji | Thibitisha uhalali wa tokeni na ruhusa |

## Uendelezaji wa Ndani

Kwa uendelezaji wa ndani, mteja anaweza kuanzisha seva kama mchakato mdogo na
kubadilishana ujumbe kupitia ingizo na towe sanifu (stdio). Suluhisho la
[TypeScript](./solution/typescript/README.md) linaeleza jinsi ya kulijenga
na kuliendesha. Husubiri ujumbe wa MCP kwenye stdin na halifungui mlango wa HTTP;
usijaribu kuunganisha nalo kwa URL ya kivinjari.

## Kuunda Seva Yako ya Kwanza ya MCP

Tumejifunza [dhana za msingi](../../01-CoreConcepts/README.md) katika somo lililopita; sasa ni wakati wa kutumia maarifa hayo kwa vitendo.

### Seva inaweza kufanya nini

Kabla ya kuanza kuandika msimbo, tukumbuke tu kile ambacho seva inaweza kufanya:

Kwa mfano, seva ya MCP inaweza:

- Kufikia faili na hifadhidata za ndani
- Kuunganisha kwenye API za mbali
- Kufanya hesabu
- Kuunganishwa na zana na huduma nyingine
- Kutoa kiolesura cha mtumiaji kwa ajili ya mwingiliano

Sawa, kwa kuwa sasa tunajua tunachoweza kuifanya ifanye, tuanze kuandika msimbo.

## Zoezi: Kuunda seva

Chagua lugha moja na ufuate sehemu yake katika kila hatua. Ili kuunda seva:

- Sakinisha MCP SDK.
- Unda mradi na usanidi muundo wake.
- Andika msimbo wa seva.
- Jaribu seva.

### -1- Unda mradi

#### TypeScript

Tumia suluhisho la [TypeScript lililojumuishwa kwenye hifadhi](solution/typescript/README.md), au unda mradi mpya wa moduli ya ES:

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

Kwa Java, unda mradi wa Spring Boot:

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

Toa faili kutoka kwenye zip:

```bash
unzip calculator-server.zip -d calculator-server
cd calculator-server
```

Ongeza usanidi kamili ufuatao kwenye *pom.xml* faili:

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

Sampuli iliyojumuishwa kwenye hifadhi hutumia Spring Boot 4.1.2, Spring AI 2.1.0, MCP Java SDK
2.2.0 na Java 25. Hakuna hazina za snapshot au milestone zinazohitajika.

Chagua itifaki ya kisasa inayojitosheleza, inayotolewa kwenye `/mcp`, katika
*src/main/resources/application.properties*. Usiegemee kwenye
chaguo-msingi la usafirishaji wala kutumia hali ya zamani ya Streamable HTTP inayotumia vipindi:

```properties
spring.application.name=calculator-server
server.address=127.0.0.1

# Serve MCP over the Streamable HTTP transport at http://localhost:8080/mcp
spring.ai.mcp.server.name=calculator-server
spring.ai.mcp.server.version=1.0.0
spring.ai.mcp.server.protocol=MODERN
```

Kwa seva ya HTTP ya ndani, nakili
[`TransportSecurityConfig.java`](../../../../03-GettingStarted/01-first-server/solution/java/src/main/java/com/microsoft/mcp/sample/server/config/TransportSecurityConfig.java)
iliyojumuishwa kwenye hifadhi hadi kwenye njia ileile ya kifurushi katika mradi wako. Huthibitisha vichwa vya Host na Origin
kwa ufikiaji wa loopback. Seva hii ni mfano wa ndani, si
usambazaji uliolindwa.

#### Rust

```sh
mkdir calculator-server
cd calculator-server
cargo init
```

### -2- Ongeza vitegemezi

Kwa kuwa sasa umeunda mradi wako, tuongeze vitegemezi:

#### TypeScript

Tumia Node.js 26.14.0 LTS. Sakinisha SDK iliyogawanywa, si kifurushi cha zamani cha monolithic:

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

Kwenye macOS au Linux, washa mazingira kwa `source venv/bin/activate`
badala yake.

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

### -3- Unda faili za mradi

#### TypeScript

Kifurushi cha [suluhisho](../../../../03-GettingStarted/01-first-server/solution/typescript/package.json) kina faili ya lock inayohakikisha matokeo yanayoweza kuzalishwa tena na hati za ujenzi. Tumia yake ya `tsconfig.json`, unda `src/index.ts`, na ujenge kwa kutumia `npm run build`.

#### Python

Unda faili inayoitwa *server.py* katika kihariri chako.

#### .NET

Sakinisha vifurushi vinavyohitajika vya NuGet (somo hili linatumia .NET 10 SDK):

```sh
dotnet add package ModelContextProtocol --version 2.4.1
dotnet add package Microsoft.Extensions.Hosting --version 10.0.15
```

#### Java

Kwa miradi ya Java Spring Boot, muundo wa mradi huundwa kiotomatiki.

#### Rust

Kwa Rust, faili ya *src/main.rs* huundwa kwa chaguo-msingi unapoendesha `cargo init`. Fungua faili na ufute msimbo wa chaguo-msingi.

### -4- Unda msimbo wa seva

#### TypeScript

Ingiza seva ya kisasa na kiingilio cha uwasilishaji. Weka usajili katika kiwanda; kiingilio cha uwasilishaji huongeza ugunduzi, metadata ya kila ombi na sehemu za matokeo ya waya.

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

Kwa Java, unda vipengele vya msingi vya seva. Kwanza, rekebisha darasa kuu la programu:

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

Unda huduma ya kikokotoo *src/main/java/com/microsoft/mcp/sample/server/service/CalculatorService.java*:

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
<summary>Vipengele vya hiari vya uchunguzi wa Java</summary>

Nyongeza hizi haziulindi seva
kwa matumizi ya uzalishaji; usambazaji wa mbali unahitaji vidhibiti vya ziada.

Unda usanidi wa uanzishaji *src/main/java/com/microsoft/mcp/sample/server/config/StartupConfig.java*:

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

Unda kidhibiti cha afya *src/main/java/com/microsoft/mcp/sample/server/controller/HealthController.java*:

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

Unda kishughulikiaji cha vighairi *src/main/java/com/microsoft/mcp/sample/server/exception/GlobalExceptionHandler.java*:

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

Unda bango maalum *src/main/resources/banner.txt*:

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

Ongeza msimbo ufuatao mwanzoni mwa faili *src/main.rs* Hii huingiza maktaba na moduli zinazohitajika kwa seva yako ya MCP.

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

Seva ya kikokotoo itakuwa rahisi na itaweza kujumlisha nambari mbili. Hebu tuunde muundo wa kuwakilisha ombi la kikokotoo.

```rust
#[derive(Debug, serde::Deserialize, schemars::JsonSchema)]
pub struct CalculatorRequest {
    pub a: f64,
    pub b: f64,
}
```

Kisha, unda muundo wa kuwakilisha seva ya kikokotoo. Muundo huu utashikilia kipanga njia cha zana, kinachotumika kusajili zana.

```rust
#[derive(Debug, Clone)]
pub struct Calculator {
    tool_router: ToolRouter<Self>,
}
```

Sasa, tunaweza kutekeleza `Calculator` muundo ili kuunda mfano mpya wa seva na kutekeleza kidhibiti cha seva ili kutoa taarifa za seva.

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

Hatimaye, tunahitaji kutekeleza chaguo la kukokotoa kuu ili kuwasha seva. Chaguo hili la kukokotoa litaunda mfano wa `Calculator` muundo na kuuhudumia kupitia ingizo la kawaida/na towe.

```rust
#[tokio::main]
async fn main() -> Result<(), Box<dyn Error>> {
    let service = Calculator::new().serve(stdio()).await?;
    service.waiting().await?;
    Ok(())
}
```

Sasa seva imewekwa ili kutoa taarifa za msingi kuihusu. Kisha, tutaongeza zana ya kufanya jumlisho.

### -5- Kuongeza zana na rasilimali

Ongeza zana na rasilimali kwa kuongeza msimbo ufuatao:

#### TypeScript

Ndani ya kiwanda, sajili zana yenye schema kamili na kiolezo cha rasilimali:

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

Matokeo ya zana huwa na `content`; matokeo ya rasilimali huwa na `contents`. SDK huongeza `resultType: "complete"` kwenye mpaka wa mawasiliano.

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

Katika msimbo uliotangulia tumefanya yafuatayo:

- Tumefafanua zana `add` inayopokea vigezo `a` na `b`, vyote vikiwa nambari kamili.
- Tumeunda rasilimali inayoitwa `greeting` inayopokea kigezo `name`.

#### .NET

Ongeza haya kwenye faili yako ya Program.cs:

```csharp
[McpServerToolType]
public static class CalculatorTool
{
    [McpServerTool, Description("Adds two numbers")]
    public static string Add(int a, int b) => $"Sum {a + b}";
}
```

#### Java

Zana tayari zimeundwa katika hatua iliyotangulia.

#### Rust

Ongeza zana mpya ndani ya `impl Calculator` kizuizi:

```rust
#[tool(description = "Adds a and b")]
async fn add(
    &self,
    Parameters(CalculatorRequest { a, b }): Parameters<CalculatorRequest>,
) -> String {
    (a + b).to_string()
}
```

### -6- Msimbo wa mwisho

Hebu tuongeze msimbo wa mwisho tunaohitaji ili seva iweze kuwashwa:

#### TypeScript

Toa huduma kwa kiwanda badala ya kuunganisha mwenyewe muunganisho wa zamani. Kamilisha `src/index.ts`:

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

Unda faili ya Program.cs yenye maudhui yafuatayo:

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

Darasa lako kamili la programu kuu linapaswa kuonekana hivi:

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

Msimbo wa mwisho wa seva ya Rust unapaswa kuonekana hivi:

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

### -7- Kujaribu seva

Washa seva kwa amri ifuatayo:

#### TypeScript

Jenga kabla ya kuunganisha mteja:

```sh
npm run build
```

`npm start` husubiri JSON-RPC kupitia stdin. Kwa kawaida mteja au Inspector huanzisha mchakato huu wenyewe.

#### Python

```sh
mcp run server.py
```

Seva husubiri mteja kupitia stdio. Isimamishe kwa Ctrl+C kabla ya kuanzisha
Inspector, ambayo huanzisha mchakato wake wa seva.

#### .NET

Kutoka kwenye saraka ya mradi:

```sh
dotnet run
```

#### Java

```bash
./mvnw clean install -DskipTests
java -jar target/calculator-server-0.0.1-SNAPSHOT.jar
```

#### Rust

Tekeleza amri zifuatazo ili kupanga na kuendesha seva:

```sh
cargo fmt
cargo run
```

### -8- Kuendesha kwa kutumia Inspector

Inspector ni zana bora inayoweza kuwasha seva yako na kukuwezesha kuingiliana nayo ili ujaribu kama inafanya kazi. Hebu tuiwashe:

> [!NOTE]
> inaweza kuonekana tofauti katika sehemu ya "command" kwa kuwa ina amri ya kuendesha seva kwa mazingira yako mahususi ya utekelezaji/

#### TypeScript

Endesha Inspector 2.18.0 huku ugunduzi wa kisasa ukiwashwa:

```sh
npx @modelcontextprotocol/inspector@2.18.0 --cli node build/index.js --protocol-era modern --method tools/list
```

Chagua enzi ya itifaki **ya kisasa** pia katika kiolesura cha Inspector. Mteja lazima abainishe `2026-07-28`; chaguo-msingi la mteja wa SDK ni ya zamani.

#### Python

Kutoka kwenye saraka iliyo na `server.py`, anzisha Inspector iliyobainishwa:

```sh
npx @modelcontextprotocol/inspector@2.18.0 mcp run server.py
```

Ikiwa unatumia zana au IDE inayokuruhusu kusanidi amri na hoja za kuendesha hati, 
hakikisha umeweka `python` kwenye sehemu ya `Command` na `server.py` kama `Arguments`. Hii huhakikisha kuwa hati inaendeshwa kwa usahihi.

#### .NET

Kutoka kwenye saraka ya mradi:

```sh
npx @modelcontextprotocol/inspector@2.18.0 dotnet run
```

#### Java

Hakikisha seva yako ya kikokotoo inaendeshwa, kisha anzisha Inspector:

```cmd
npx @modelcontextprotocol/inspector@2.18.0
```

Katika kiolesura cha wavuti cha Inspector:

1. Chagua "Streamable HTTP" kama aina ya usafirishaji
2. Weka URL hii: `http://127.0.0.1:8080/mcp`
3. Bofya "Connect"

Picha ya skrini ifuatayo ya zamani ya Inspector 0.10.2 inaonyesha matokeo ya zana. Ina
onyesha usafirishaji wa HTTP+SSE ulioacha kutumika, si usanidi wa sasa wa Java ulio hapo juu.

![Inspector 0.10.2 ikionyesha matokeo ya kugawanya kupitia HTTP+SSE ya zamani.](../../../../translated_images/sw/tool.163d33e3ee307e20.webp)

Kisha, wasiliana na seva.

Picha mbili za skrini zifuatazo zinaonyesha Inspector 0.8.0 yenye seva tofauti ya stdio.
Zinaonyesha hali ya muunganisho pekee, si usanidi wa Java au mpangilio wa sasa wa
Inspector.

![Inspector 0.8.0 ikionyesha seva ya stdio iliyokatika muunganisho na kitufe cha Connect.](../../../../translated_images/sw/connect.141db0b2bd05f096.webp)

1. Unganisha kwenye seva. Picha ya zamani ya skrini iliyo hapa chini inaonyesha kiashirio cha kijani cha
   **Imeunganishwa** .

   ![Inspector 0.8.0 ikionyesha seva ya stdio iliyounganishwa na kiashirio cha kijani cha Imeunganishwa.](../../../../translated_images/sw/connected.73d1e042c24075d3.webp)

1. Chagua **Zana**, ili kuorodhesha zana, chagua `add`, kisha ujaze thamani za vigezo.

   Picha ya zamani ya skrini ya stdio iliyo hapa chini inaonyesha matokeo ya `add` :

   ![Inspector 0.8.0 ikionyesha ingizo za jumlisho 7 na 9 na matokeo 16.](../../../../translated_images/sw/ran-tool.a5a6ee878c1369ec.webp)

Hongera, umeweza kuunda na kuendesha seva yako ya kwanza!

#### Rust

Ili kuendesha seva ya Rust kwa kutumia CLI ya MCP Inspector, tumia amri ifuatayo:

```sh
npx @modelcontextprotocol/inspector@2.18.0 --cli cargo run --protocol-era modern --method tools/call --tool-name add --tool-arg a=1 b=2
```

### SDK Rasmi

MCP hutoa SDK rasmi kwa lugha nyingi:

- [C# SDK](https://github.com/modelcontextprotocol/csharp-sdk) - Hudumishwa kwa ushirikiano na Microsoft
- [SDK ya Java](https://github.com/modelcontextprotocol/java-sdk) - Hudumishwa kwa ushirikiano na Spring AI
- [SDK ya TypeScript](https://github.com/modelcontextprotocol/typescript-sdk) - Utekelezaji rasmi wa TypeScript
- [SDK ya Python](https://github.com/modelcontextprotocol/python-sdk) - Utekelezaji rasmi wa Python
- [SDK ya Kotlin](https://github.com/modelcontextprotocol/kotlin-sdk) - Utekelezaji rasmi wa Kotlin
- [SDK ya Swift](https://github.com/modelcontextprotocol/swift-sdk) - Hudumishwa kwa ushirikiano na Loopwork AI
- [SDK ya Rust](https://github.com/modelcontextprotocol/rust-sdk) - Utekelezaji rasmi wa Rust

## Mambo Muhimu ya Kukumbuka

- Kuweka mazingira ya uundaji wa MCP ni rahisi kwa kutumia SDK zinazolenga lugha mahususi
- Kuunda seva za MCP kunahusisha kuunda na kusajili zana zenye schema zilizo wazi
- Kujaribu na kutatua hitilafu ni muhimu ili utekelezaji wa MCP uweze kutegemewa

## Kagua uelewa wako

Nini hutokea mteja anapoiita zana ya seva? Seva huendesha
kidhibiti cha zana na kurudisha matokeo yake kwa mteja. Kidhibiti salama lazima kihakiki
ingizo zake.

## Mifano

- [Kikokotoo cha Java](../samples/java/calculator/README.md)
- [Kikokotoo cha .NET](../../../../03-GettingStarted/samples/csharp)
- [Kikokotoo cha JavaScript](../samples/javascript/README.md)
- [Kikokotoo cha TypeScript](../samples/typescript/README.md)
- [Kikokotoo cha Python](../../../../03-GettingStarted/samples/python)
- [Kikokotoo cha Rust](../../../../03-GettingStarted/samples/rust)

## Kazi ya Kufanya

Unda seva rahisi ya MCP yenye zana unayochagua:

1. Tekeleza zana hiyo kwa lugha unayoipendelea (.NET, Java, Python, TypeScript, au Rust).
2. Fafanua vigezo vya ingizo na thamani za kurudisha.
3. Endesha zana ya Inspector ili kuhakikisha seva inafanya kazi inavyotarajiwa.
4. Jaribu utekelezaji kwa kutumia ingizo mbalimbali.

## Suluhisho

[Suluhisho](./solution/README.md)

## Nyenzo za Ziada

- [Jenga Mawakala kwa kutumia Model Context Protocol kwenye Azure](https://learn.microsoft.com/azure/developer/ai/intro-agents-mcp)

## Nini kinachofuata

Inayofuata: [Kuanza kutumia Wateja wa MCP](../02-client/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Kionyozo**:
Hati hii imetafsiriwa kwa kutumia huduma ya tafsiri ya AI [Co-op Translator](https://github.com/Azure/co-op-translator). Ingawa tunajitahidi kupata usahihi, tafadhali fahamu kwamba tafsiri za kiotomatiki zinaweza kuwa na makosa au upungufu wa usahihi. Hati ya asili katika lugha yake halisi inapaswa kuchukuliwa kama chanzo cha mamlaka. Kwa taarifa muhimu, tafsiri ya kitaalamu inayofanywa na binadamu inapendekezwa. Hatutojibu kwa kuelewa vibaya au tafsiri potofu zinazotokea kutokana na matumizi ya tafsiri hii.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->