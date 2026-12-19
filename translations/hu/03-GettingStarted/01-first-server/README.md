# Bevezetés az MCP használatába

Ez a lecke erre vonatkozik: [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Szint:** Kezdő. **Becsült idő:** 45–90 perc, a beállítási idő nélkül.
**Előfeltétel:** [Alapfogalmak](../../01-CoreConcepts/README.md) és alapszintű
programozási ismeretek az általad választott nyelven.

**Tanulási útvonal:** [Előző: Alapfogalmak](../../01-CoreConcepts/README.md) |
[Következő: Kliens létrehozása](../02-client/README.md).

Üdvözlünk a Model Context Protocol használatának első lépéseinél (MCP)! Akár most ismerkedsz az MCP-vel, akár tovább szeretnéd mélyíteni a tudásodat, ez az útmutató végigvezet az alapvető beállítási és fejlesztési folyamaton. Megtudhatod, hogyan teszi lehetővé az MCP az AI-modellek és az alkalmazások zökkenőmentes integrációját, és azt is, hogyan készítheted fel gyorsan a környezetedet az MCP-alapú megoldások fejlesztésére és tesztelésére.

> Röviden: ha AI-alkalmazásokat készítesz, tudod, hogy eszközöket és más erőforrásokat adhatsz az LLM-edhez (nagy nyelvi modell), hogy az LLM több ismerettel rendelkezzen. Ha azonban ezeket az eszközöket és erőforrásokat egy szerveren helyezed el, az alkalmazás és a szerver képességeit bármely kliens használhatja/LLM nélkül is.

## Áttekintés

Ez a lecke végigvezet egy egyszerű MCP-szerver létrehozásán és tesztelésén. A
következő lecke egy hozzá csatlakozó klienst mutat be.

A Model Context Protocol (MCP) egy nyílt protokoll, amely szabványosítja, hogyan biztosítanak az alkalmazások kontextust az LLM-eknek. Gondolj az MCP-re úgy, mint az AI-alkalmazások USB-C-portjára: szabványos módot kínál az AI-modellek különböző adatforrásokhoz és eszközökhöz való csatlakoztatására.

## Tanulási célok

A lecke végére képes leszel:

- fejlesztői környezetet beállítani MCP-hez C#, Java, Python, TypeScript és Rust nyelven
- helyi MCP-szervert készíteni nyelvspecifikus eszközökkel és erőforrásokkal
- tesztelni a szervert és elhárítani a gyakori beállítási problémákat

## Az MCP-környezet beállítása

Mielőtt nekilátnál az MCP használatának, fontos előkészítened a fejlesztői környezetedet, és megismerned az alapvető munkafolyamatot. Ez a szakasz végigvezet a kezdeti beállítás lépésein, hogy zökkenőmentesen indulhass el az MCP-vel.

### Előfeltételek

Mielőtt belevágnál az MCP-fejlesztésbe, győződj meg róla, hogy rendelkezel a következőkkel:

- **Fejlesztői környezet**: A választott nyelvhez (C#, Java, Python, TypeScript vagy Rust)
- **IDE/Szerkesztő**: Visual Studio, Visual Studio Code, IntelliJ, Eclipse, PyCharm vagy bármely korszerű kódszerkesztő
- **Csomagkezelők**: NuGet, Maven/Gradle, pip, npm/yarn vagy Cargo
- **API-kulcsok**: A helyi szerverhez nincs rájuk szükség. Az AI-szolgáltatást
  hívó példákhoz szükség lehet kulcsra; soha ne véglegesítsd verziókezelőben.

## Az MCP-szerver alapvető felépítése

Az MCP-szerver általában a következőket tartalmazza:

- **Szerverkonfiguráció**: Port, hitelesítés és egyéb beállítások megadása
- **Erőforrások**: Az LLM-ek számára elérhetővé tett adatok és kontextus
- **Eszközök**: A modellek által meghívható funkciók
- **Promptok**: Szövegek létrehozására vagy strukturálására szolgáló sablonok

A gyakorlatban létrehozol egy szervert, regisztrálsz egy eszközt, majd elindítod, hogy
kérelmeket kezeljen. A TypeScript-példa egy üdvözlő erőforrást
és egy kódellenőrző promptot is regisztrál.

### Egy kérés és válasz felépítése

Az SDK összeállítja helyetted a JSON-RPC-burkolót, de hasznos felismerni
a naplók vagy az Inspector nyomkövetéseinek olvasásakor. Íme egy `tools/call` kérés az általad elkészítendő
`add` eszközhöz, majd az eredménye. A felépítés megfelel a kurzus
közös [protokollüzenet-példájának](../../../../03-GettingStarted/17-stateless-core/wire-transcript.json).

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

| Mező | Jelentése |
| --- | --- |
| `jsonrpc`, `id` | JSON-RPC 2.0-keretezés. A válasz megismétli a kérés `id` azonosítóját, így a kliens párosítani tudja őket. Újrapróbáláskor új `id`. |
| `method`, `params.name`, `params.arguments` | Teendő: hívd meg az `add` eszközt ezekkel az argumentumokkal. |
| `_meta` › `protocolVersion` | Minden kérésben kötelező. Ha a szerver nem támogatja a verziót, `-32022` hibával válaszol. |
| `_meta` › `clientCapabilities` | Minden kérésben kötelező, akkor is, ha üres. A szerverek NEM következtethetnek képességekre korábbi kérésekből. |
| `_meta` › `clientInfo` | Nem kötelező. A klienseknek ÉRDEMES elküldeniük. A mező értéke a kliens által megadott, nem ellenőrzött adat, ezért a szervereknek NEM SZABAD biztonsági döntésekhez használniuk. A hitelesítő adatok a kommunikációs csatornán, például a HTTP `Authorization` fejlécben utaznak, nem itt. |
| `result.resultType` | A 2026-07-28-as eredményekben kötelező. `complete` azt jelzi, hogy ez a végső válasz. |
| `result.content` | Az eszköz kimenete. A sikertelen eszközhívás is eredmény, amely `isError: true`. |
| `result._meta` › `serverInfo` | Nem kötelező. A szervereknek ÉRDEMES elküldeniük; a `clientInfo`. |

előzőhöz hasonlóan a kliens által megadott adat. Nincs `initialize` kézfogás e kérés előtt, és nincs munkamenet-azonosító: minden
kérés tartalmazza a saját verzióját és képességeit. HTTP-n keresztül ugyanezek az értékek
a következő fejlécekben is megjelennek: `Mcp-Method`, `Mcp-Name`és `MCP-Protocol-Version`
– ezekkel a [HTTP streaming](../06-http-streaming/README.md).
résznél találkozol. A kérésenkénti mezők teljes listájáért lásd:
[Általános mezők: `_meta`](https://modelcontextprotocol.io/specification/2026-07-28/basic#_meta).

## Tesztelés és hibakeresés

Mielőtt elkezdenéd tesztelni az MCP-szerveredet, fontos megismerned a rendelkezésre álló eszközöket és a hibakeresés bevált gyakorlatait. A hatékony tesztelés biztosítja, hogy a szerver az elvárásoknak megfelelően működjön, és segít gyorsan azonosítani, majd megoldani a problémákat. A következő szakasz az MCP-megvalósítás ellenőrzésének ajánlott módszereit ismerteti.

Az MCP eszközöket kínál a szerverek teszteléséhez és hibakereséséhez:

- **Inspector eszköz**, ez a grafikus felület lehetővé teszi, hogy csatlakozz a szerveredhez, és teszteld az eszközeidet, promptjaidat és erőforrásaidat.
- **curl**, a szerveredhez parancssori eszközzel, például a curl-lel, vagy HTTP-parancsokat létrehozni és futtatni képes más klienssel is csatlakozhatsz.

### Az MCP Inspector használata

Az [MCP Inspector](https://github.com/modelcontextprotocol/inspector) egy vizuális tesztelőeszköz, amely segít a következőkben:

1. **A szerverképességek felderítése**: Az elérhető erőforrások, eszközök és promptok automatikus felismerése
2. **Az eszközök végrehajtásának tesztelése**: Különböző paraméterek kipróbálása és a válaszok valós idejű megtekintése
3. **A szerver metaadatainak megtekintése**: A szerver adatainak, sémáinak és konfigurációinak vizsgálata

```bash
# ex TypeScript, installing and running MCP Inspector
npx @modelcontextprotocol/inspector@2.18.0 node build/index.js
```

Ezt a lefordított [TypeScript-megoldásból](./solution/typescript/README.md).
futtasd. Válaszd ki az Inspectorban a modern protokollkorszakot, majd csatlakozz a szerverhez, és
listázd az eszközeit. Ha az npm-regiszterből nem érhető el a 2.18.0-s verzió, lásd
az [Inspector-leckét](../13-mcp-inspector/README.md#installation) a
hivatalos kiadás használatának alternatívájáért.

Ez a régebbi, Inspector 0.8.0-s képernyőkép egy csatlakoztatott stdio-szervert mutat:
látható a zöld **Csatlakoztatva** jelzés. Az elrendezése és a lapjai nem tekinthetők az Inspector 2.18.0-s
verziója mintájának.

![Az Inspector 0.8.0 egy csatlakoztatott stdio-szervert és egy zöld, Csatlakoztatva jelzést mutat.](../../../../translated_images/hu/connected.73d1e042c24075d3.webp)

## Gyakori beállítási problémák és megoldások

| Probléma | Lehetséges megoldás |
|-------|-------------------|
| A kapcsolat visszautasítva | Ellenőrizd, hogy fut-e a szerver, és helyes-e a port |
| Eszköz-végrehajtási hibák | Ellenőrizd a paraméterek érvényesítését és a hibakezelést |
| Hitelesítési hibák | Ellenőrizd az API-kulcsokat és az engedélyeket |
| Sémaérvényesítési hibák | Győződj meg róla, hogy a paraméterek megfelelnek a megadott sémának |
| A szerver nem indul el | Ellenőrizd a portütközéseket és a hiányzó függőségeket |
| CORS-hibák | Állítsd be megfelelően a különböző eredetű kérésekhez szükséges CORS-fejléceket |
| Hitelesítési problémák | Ellenőrizd a token érvényességét és az engedélyeket |

## Helyi fejlesztés

Helyi fejlesztéskor a kliens alfolyamatként elindíthatja a szervert, és
üzeneteket válthat vele a szabványos bemeneten és kimeneten keresztül (stdio). A
[TypeScript-megoldás](./solution/typescript/README.md) bemutatja, hogyan hozhatod létre
és futtathatod. A szerver az stdin-en várja az MCP-üzeneteket, és nem nyit HTTP-portot;
ne próbálj böngésző-URL-lel csatlakozni hozzá.

## Az első MCP-szervered elkészítése

Áttekintettük az [alapfogalmakat](../../01-CoreConcepts/README.md) az előző leckében; most itt az ideje, hogy a gyakorlatban is alkalmazzuk a tanultakat.

### Mire képes egy szerver?

Mielőtt kódolni kezdenénk, idézzük fel, mire képes egy szerver:

Egy MCP-szerver például képes:

- helyi fájlokhoz és adatbázisokhoz hozzáférni
- távoli API-khoz csatlakozni
- számításokat végezni
- más eszközökkel és szolgáltatásokkal integrálódni
- felhasználói felületet biztosítani az interakcióhoz

Most, hogy már tudjuk, mire használhatjuk, kezdjünk el kódolni.

## Gyakorlat: szerver létrehozása

Válassz egy nyelvet, és kövesd az adott szakasz lépéseit. Szerver létrehozásához:

- Telepítsd az MCP SDK-t.
- Hozz létre egy projektet, és állítsd be a projekt struktúráját.
- Írd meg a szerver kódját.
- Teszteld a szervert.

### -1- Projekt létrehozása

#### TypeScript

Használd a verziókezelőben megtalálható [TypeScript-megoldást](solution/typescript/README.md), vagy hozz létre egy új ES-modul projektet:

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

Java esetén hozz létre egy Spring Boot-projektet:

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

Csomagold ki a zip-fájlt:

```bash
unzip calculator-server.zip -d calculator-server
cd calculator-server
```

Add hozzá a következő teljes konfigurációt a *pom.xml* fájlhoz:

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

A verziókezelőben található példa a Spring Boot 4.1.2, a Spring AI 2.1.0, az MCP Java SDK
2.2.0 és a Java 25 verzióját használja. Nincs szükség snapshot- vagy milestone-tárolókra.

Válaszd az önálló, modern protokollt, amely itt érhető el: `/mcp`a
*src/main/resources/application.properties*. Ne hagyatkozz a transzport
alapértelmezésére, és ne helyettesítsd a régi, munkamenet-alapú Streamable HTTP módra:

```properties
spring.application.name=calculator-server
server.address=127.0.0.1

# Serve MCP over the Streamable HTTP transport at http://localhost:8080/mcp
spring.ai.mcp.server.name=calculator-server
spring.ai.mcp.server.version=1.0.0
spring.ai.mcp.server.protocol=MODERN
```

Helyi HTTP-szerverhez másold a verziókezelőben megtalálható
[`TransportSecurityConfig.java`](../../../../03-GettingStarted/01-first-server/solution/java/src/main/java/com/microsoft/mcp/sample/server/config/TransportSecurityConfig.java)
fájlt a projektedben ugyanarra a csomagútvonalra. A fájl ellenőrzi a Host és az Origin fejléceket
a loopback-hozzáféréshez. A szerver helyi példa, nem biztonságos távoli
telepítésre.

#### Rust

```sh
mkdir calculator-server
cd calculator-server
cargo init
```

### -2- Függőségek hozzáadása

Most, hogy létrehoztad a projektet, adjuk hozzá a függőségeket:

#### TypeScript

Használd a Node.js 26.14.0 LTS-verzióját. Az új, különálló SDK-csomagokat telepítsd, ne a régi, monolitikus csomagot:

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

macOS vagy Linux rendszeren aktiváld a környezetet ezzel: `source venv/bin/activate`
helyette.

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

### -3- Projektfájlok létrehozása

#### TypeScript

A [megoldáscsomag](../../../../03-GettingStarted/01-first-server/solution/typescript/package.json) reprodukálható lockfile-t és buildszkripteket tartalmaz. Használd a csomag `tsconfig.json`parancsát, hozd létre a `src/index.ts`fájlt, majd futtasd a buildet a `npm run build`.

#### Python

Hozz létre egy *server.py* nevű fájlt a szerkesztődben.

#### .NET

Telepítsd a szükséges NuGet-csomagokat (ehhez a leckéhez a .NET 10 SDK-t használjuk):

```sh
dotnet add package ModelContextProtocol --version 2.4.1
dotnet add package Microsoft.Extensions.Hosting --version 10.0.15
```

#### Java

Java Spring Boot-projektek esetén a projektstruktúra automatikusan létrejön.

#### Rust

Rust esetén egy *src/main.rs* fájl alapértelmezés szerint létrejön a következő futtatásakor: `cargo init`. Nyisd meg a fájlt, és töröld az alapértelmezett kódot.

### -4- Szerverkód létrehozása

#### TypeScript

Importáld a modern szervert és a kiszolgáló belépési pontját. A regisztrációkat egy gyárfüggvényben helyezd el; a kiszolgáló belépési pontja hozzáadja a felderítést, a kérésenkénti metaadatokat és a protokolleredmény mezőit.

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

Java esetén hozd létre az alapszerver összetevőit. Először módosítsd a fő alkalmazásosztályt:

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

Hozd létre a számológép-szolgáltatást: *src/main/java/com/microsoft/mcp/sample/server/service/CalculatorService.java*:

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
<summary>Opcionális Java-diagnosztikai összetevők</summary>

Ezek a kiegészítések nem teszik biztonságossá a szervert
éles környezetben; a távoli telepítéshez további védelmi intézkedések szükségesek.

Hozz létre egy indítási konfigurációt: *src/main/java/com/microsoft/mcp/sample/server/config/StartupConfig.java*:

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

Hozz létre egy állapotellenőrző vezérlőt: *src/main/java/com/microsoft/mcp/sample/server/controller/HealthController.java*:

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

Hozz létre egy kivételkezelőt: *src/main/java/com/microsoft/mcp/sample/server/exception/GlobalExceptionHandler.java*:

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

Hozz létre egy egyéni bannert: *src/main/resources/banner.txt*:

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

Adja hozzá a következő kódot a *src/main.rs* fájl elejére. Ez importálja az MCP-kiszolgálóhoz szükséges könyvtárakat és modulokat.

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

A számológép-kiszolgáló egy egyszerű kiszolgáló lesz, amely két számot ad össze. Hozzunk létre egy struktúrát a számológép kérésének reprezentálására.

```rust
#[derive(Debug, serde::Deserialize, schemars::JsonSchema)]
pub struct CalculatorRequest {
    pub a: f64,
    pub b: f64,
}
```

Ezután hozzunk létre egy struktúrát a számológép-kiszolgáló reprezentálására. Ez a struktúra tartalmazza az eszközök regisztrálására szolgáló eszközútválasztót.

```rust
#[derive(Debug, Clone)]
pub struct Calculator {
    tool_router: ToolRouter<Self>,
}
```

Most megvalósíthatjuk a `Calculator` struktúrát a kiszolgáló új példányának létrehozásához, valamint a kiszolgálókezelőt, amely információkat szolgáltat a kiszolgálóról.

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

Végül meg kell valósítanunk a fő függvényt a kiszolgáló elindításához. Ez a függvény létrehoz egy példányt a(z) `Calculator` struktúrából, és a szabványos bemeneten/és kimeneten keresztül szolgálja ki a kéréseket.

```rust
#[tokio::main]
async fn main() -> Result<(), Box<dyn Error>> {
    let service = Calculator::new().serve(stdio()).await?;
    service.waiting().await?;
    Ok(())
}
```

A kiszolgáló most már alapvető információkat szolgáltat önmagáról. Ezután hozzáadunk egy eszközt az összeadás elvégzéséhez.

### -5- Eszköz és erőforrás hozzáadása

Eszköz és erőforrás hozzáadásához adja hozzá a következő kódot:

#### TypeScript

A gyárfüggvényen belül regisztráljon egy teljes sémával rendelkező eszközt és egy erőforrássablont:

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

Az eszköz eredményei `content`; az erőforrás eredményei pedig `contents`. Az SDK hozzáadja a(z) `resultType: "complete"` értéket a kommunikációs protokoll határán.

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

Az előző kódban a következőket végeztük el:

- Létrehoztunk egy eszközt `add` amely paramétereket fogad `a` és `b`is, mindkettő egész szám.
- Létrehoztunk egy erőforrást, amelynek neve `greeting` és amely egy paramétert fogad: `name`.

#### .NET

Adja hozzá ezt a Program.cs fájlhoz:

```csharp
[McpServerToolType]
public static class CalculatorTool
{
    [McpServerTool, Description("Adds two numbers")]
    public static string Add(int a, int b) => $"Sum {a + b}";
}
```

#### Java

Az eszközöket már létrehoztuk az előző lépésben.

#### Rust

Adjon hozzá egy új eszközt a(z) `impl Calculator` blokkba:

```rust
#[tool(description = "Adds a and b")]
async fn add(
    &self,
    Parameters(CalculatorRequest { a, b }): Parameters<CalculatorRequest>,
) -> String {
    (a + b).to_string()
}
```

### -6- Végleges kód

Adjuk hozzá az utolsó szükséges kódot a kiszolgáló elindításához:

#### TypeScript

A gyárfüggvényt szolgálja ki ahelyett, hogy kézzel állítana össze egy elavult kapcsolatot. Egészítse ki a(z) `src/index.ts`:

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

Hozzon létre egy Program.cs fájlt a következő tartalommal:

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

A teljes fő alkalmazásosztálynak így kell kinéznie:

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

A Rust-kiszolgáló végleges kódjának így kell kinéznie:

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

### -7- A kiszolgáló tesztelése

Indítsa el a kiszolgálót a következő paranccsal:

#### TypeScript

A kliens csatlakoztatása előtt készítse el a buildet:

```sh
npm run build
```

`npm start` JSON-RPC kérésekre vár stdin-en. A kliens vagy az Inspector általában maga indítja el ezt a folyamatot.

#### Python

```sh
mcp run server.py
```

A kiszolgáló stdio-n keresztül várja a klienst. Állítsa le a Ctrl+C billentyűkombinációval, mielőtt elindítaná az
Inspectort, amely a saját kiszolgálófolyamatát indítja el.

#### .NET

A projektkönyvtárból:

```sh
dotnet run
```

#### Java

```bash
./mvnw clean install -DskipTests
java -jar target/calculator-server-0.0.1-SNAPSHOT.jar
```

#### Rust

Futtassa a következő parancsokat a kiszolgáló formázásához és elindításához:

```sh
cargo fmt
cargo run
```

### -8- Futtatás az Inspectorral

Az Inspector remek eszköz, amely elindítja a kiszolgálót, és lehetővé teszi a vele való interakciót, így ellenőrizheti, hogy megfelelően működik-e. Indítsuk el:

> [!NOTE]
> a „command” mező tartalma eltérő lehet, mivel a kiszolgáló adott futtatókörnyezetben történő futtatására szolgáló parancsot tartalmazza/

#### TypeScript

Futtassa az Inspector 2.18.0-s verzióját a modern felderítés engedélyezésével:

```sh
npx @modelcontextprotocol/inspector@2.18.0 --cli node build/index.js --protocol-era modern --method tools/list
```

Válassza ki a protokoll korszakát **modern** lehetőséget is az Inspector felületén. A kliensnek rögzítenie kell a(z) `2026-07-28`értéket; az SDK-kliens alapértelmezése az örökölt mód.

#### Python

Abból a könyvtárból, amely tartalmazza a(z) `server.py`fájlt, indítsa el a rögzített verziójú Inspectort:

```sh
npx @modelcontextprotocol/inspector@2.18.0 mcp run server.py
```

Ha olyan eszközt vagy IDE-t használ, amely lehetővé teszi a parancsok és argumentumok beállítását a szkriptek futtatásához, 
állítsa be a(z) `python` értéket a(z) `Command` mezőben, és a(z) `server.py` értéket adja meg `Arguments`értékként. Ez biztosítja a szkript megfelelő futását.

#### .NET

A projektkönyvtárból:

```sh
npx @modelcontextprotocol/inspector@2.18.0 dotnet run
```

#### Java

Győződjön meg róla, hogy a számológép-kiszolgáló fut, majd indítsa el az Inspectort:

```cmd
npx @modelcontextprotocol/inspector@2.18.0
```

Az Inspector webes felületén:

1. Válassza a „Streamable HTTP” lehetőséget átviteli típusként
2. Állítsa be az URL-t erre: `http://127.0.0.1:8080/mcp`
3. Kattintson a „Connect” gombra

Az alábbi, régebbi Inspector 0.10.2-es képernyőkép egy eszköz eredményét mutatja. A kép
az elavult HTTP+SSE átvitelt mutatja, nem a fenti, jelenlegi Java-beállítást.

![Az Inspector 0.10.2 egy osztási eredményt mutat az örökölt HTTP+SSE protokollon keresztül.](../../../../translated_images/hu/tool.163d33e3ee307e20.webp)

Ezután lépjen kapcsolatba a kiszolgálóval.

A következő két képernyőkép az Inspector 0.8.0-s verzióját mutatja egy másik stdio-kiszolgálóval.
Ezek csak a kapcsolat állapotát szemléltetik, nem a Java-konfigurációt vagy a
jelenlegi Inspector-elrendezést.

![Az Inspector 0.8.0 egy leválasztott stdio-kiszolgálót és egy Connect gombot mutat.](../../../../translated_images/hu/connect.141db0b2bd05f096.webp)

1. Csatlakozzon a kiszolgálóhoz. Az alábbi régebbi képernyőképen a zöld
   **Connected** jelző látható.

   ![Az Inspector 0.8.0 egy csatlakoztatott stdio-kiszolgálót és egy zöld Connected jelzőt mutat.](../../../../translated_images/hu/connected.73d1e042c24075d3.webp)

1. Válassza ki a(z) **Tools**, lehetőséget az eszközök listázásához, válassza a(z) `add`lehetőséget, majd töltse ki a paraméterek értékeit.

   Az alábbi régebbi stdio-képernyőkép egy `add` eredményt szemléltet:

   ![Az Inspector 0.8.0 az add eszköz 7-es és 9-es bemenetét, valamint a 16-os eredményt mutatja.](../../../../translated_images/hu/ran-tool.a5a6ee878c1369ec.webp)

Gratulálunk, sikerült létrehoznia és futtatnia az első kiszolgálóját!

#### Rust

A Rust-kiszolgáló MCP Inspector CLI-vel történő futtatásához használja a következő parancsot:

```sh
npx @modelcontextprotocol/inspector@2.18.0 --cli cargo run --protocol-era modern --method tools/call --tool-name add --tool-arg a=1 b=2
```

### Hivatalos SDK-k

Az MCP több programozási nyelvhez is biztosít hivatalos SDK-kat:

- [C# SDK](https://github.com/modelcontextprotocol/csharp-sdk) - A Microsofttal együttműködésben karbantartva
- [Java SDK](https://github.com/modelcontextprotocol/java-sdk) - A Spring AI-jal együttműködésben karbantartva
- [TypeScript SDK](https://github.com/modelcontextprotocol/typescript-sdk) - A hivatalos TypeScript-megvalósítás
- [Python SDK](https://github.com/modelcontextprotocol/python-sdk) - A hivatalos Python-megvalósítás
- [Kotlin SDK](https://github.com/modelcontextprotocol/kotlin-sdk) - A hivatalos Kotlin-megvalósítás
- [Swift SDK](https://github.com/modelcontextprotocol/swift-sdk) - A Loopwork AI-jal együttműködésben karbantartva
- [Rust SDK](https://github.com/modelcontextprotocol/rust-sdk) - A hivatalos Rust-megvalósítás

## Legfontosabb tudnivalók

- Az MCP-fejlesztői környezet beállítása egyszerű a nyelvspecifikus SDK-kkal
- Az MCP-kiszolgálók létrehozásához egyértelmű sémákkal rendelkező eszközöket kell létrehozni és regisztrálni
- A tesztelés és a hibakeresés elengedhetetlen a megbízható MCP-megvalósításokhoz

## Ellenőrizze tudását

Mi történik, amikor egy kliens meghívja a kiszolgáló egyik eszközét? A kiszolgáló futtatja az eszköz
kezelőjét, és visszaküldi annak eredményét a kliensnek. A biztonságos kezelőnek ellenőriznie kell
a bemeneteit.

## Példák

- [Java-számológép](../samples/java/calculator/README.md)
- [.NET-számológép](../../../../03-GettingStarted/samples/csharp)
- [JavaScript-számológép](../samples/javascript/README.md)
- [TypeScript-számológép](../samples/typescript/README.md)
- [Python-számológép](../../../../03-GettingStarted/samples/python)
- [Rust-számológép](../../../../03-GettingStarted/samples/rust)

## Feladat

Hozzon létre egy egyszerű MCP-kiszolgálót egy tetszőleges eszközzel:

1. Valósítsa meg az eszközt az Ön által választott nyelven (.NET, Java, Python, TypeScript vagy Rust).
2. Határozza meg a bemeneti paramétereket és a visszatérési értékeket.
3. Futtassa az Inspector eszközt annak ellenőrzésére, hogy a kiszolgáló a kívánt módon működik-e.
4. Tesztelje a megvalósítást különböző bemenetekkel.

## Megoldás

[Megoldás](./solution/README.md)

## További források

- [Ügynökök létrehozása a Model Context Protocol használatával az Azure-on](https://learn.microsoft.com/azure/developer/ai/intro-agents-mcp)

## Mi következik?

Következő: [Bevezetés az MCP-kliensekbe](../02-client/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Jogi nyilatkozat**:
Ez a dokumentum az AI fordítási szolgáltatás, a [Co-op Translator](https://github.com/Azure/co-op-translator) segítségével készült. Bár az pontosságra törekszünk, kérjük, vegye figyelembe, hogy az automatikus fordítások hibákat vagy pontatlanságokat tartalmazhatnak. Az eredeti dokumentum az anyanyelvén tekintendő hiteles forrásnak. Fontos információk esetén professzionális emberi fordítást javasolunk. Nem vállalunk felelősséget semmilyen félreértésért vagy téves értelmezésért, amely ebből a fordításból ered.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->