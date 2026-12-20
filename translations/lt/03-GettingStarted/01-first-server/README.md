# Darbo su MCP pradžia

Ši pamoka skirta [MCP specifikacijai 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Lygis:** Pradedantiesiems. **Numatoma trukmė:** 45–90 minučių, neįskaitant paruošimo.
**Būtinos žinios:** [Pagrindinės sąvokos](../../01-CoreConcepts/README.md) ir pagrindai
programavimo pasirinkta kalba.

**Kelias:** [Ankstesnė: pagrindinės sąvokos](../../01-CoreConcepts/README.md) |
[Kita: kliento kūrimas](../02-client/README.md).

Sveiki pradėję pažintį su „Model Context Protocol“ (MCP)! Nesvarbu, ar tik pradedate naudoti MCP, ar norite pagilinti savo žinias, šiame vadove susipažinsite su esminiais paruošimo ir kūrimo etapais. Sužinosite, kaip MCP leidžia sklandžiai integruoti DI modelius ir programas, taip pat kaip greitai paruošti aplinką MCP pagrįstiems sprendimams kurti ir išbandyti.

> Trumpai: jei kuriate DI programas, žinote, kad prie LLM galite pridėti įrankių ir kitų išteklių (didelio kalbos modelio), kad LLM turėtų daugiau žinių. Tačiau jei šiuos įrankius ir išteklius įkelsite į serverį, programa ir serverio funkcijomis galės naudotis bet kuris klientas/ir be LLM.

## Apžvalga

Šioje pamokoje sužinosite, kaip sukurti ir išbandyti pagrindinį MCP serverį. Kitoje
pamokoje pristatomas prie jo prisijungiantis klientas.

„Model Context Protocol“ (MCP) yra atvirasis protokolas, standartizuojantis tai, kaip programos teikia kontekstą LLM. MCP galima įsivaizduoti kaip DI programų USB-C jungtį – tai standartizuotas būdas prijungti DI modelius prie įvairių duomenų šaltinių ir įrankių.

## Mokymosi tikslai

Baigę šią pamoką galėsite:

- Paruošti MCP kūrimo aplinkas C#, Java, Python, TypeScript ir Rust kalbomis
- Sukurti vietinį MCP serverį su konkrečiai kalbai skirtais įrankiais ir ištekliais
- Išbandyti serverį ir šalinti dažnas paruošimo problemas

## MCP aplinkos paruošimas

Prieš pradėdami dirbti su MCP, svarbu paruošti kūrimo aplinką ir suprasti pagrindinę darbo eigą. Šiame skyriuje aprašyti pradiniai paruošimo veiksmai padės sklandžiai pradėti dirbti su MCP.

### Būtinosios sąlygos

Prieš pradėdami kurti su MCP, įsitikinkite, kad turite:

- **Kūrimo aplinką**: Pasirinktai kalbai (C#, Java, Python, TypeScript arba Rust)
- **IDE/Redaktorių**: „Visual Studio“, „Visual Studio Code“, „IntelliJ“, „Eclipse“, „PyCharm“ arba bet kurį šiuolaikinį kodo redaktorių
- **Paketų tvarkykles**: NuGet, Maven/Gradle, pip, npm/yarn arba Cargo
- **API raktų**: Vietiniam serveriui jų nereikia. Pavyzdžiams, kurie iškviečia DI
  paslaugą, gali reikėti rakto; niekada jo neįtraukite į versijų valdymo sistemą.

## Pagrindinė MCP serverio struktūra

MCP serverį paprastai sudaro:

- **Serverio konfigūracija**: Prievado, autentifikavimo ir kitų nustatymų konfigūravimas
- **Ištekliai**: LLM prieinami duomenys ir kontekstas
- **Įrankiai**: Funkcijos, kurias gali iškviesti modeliai
- **Raginimai**: Teksto generavimo ar struktūravimo šablonai

Pratyboje sukursite serverį, užregistruosite įrankį ir paleisite jį, kad jis galėtų
apdoroti užklausas. TypeScript pavyzdyje taip pat užregistruojamas pasisveikinimo išteklius
ir kodo peržiūros raginimas.

### Kaip atrodo viena užklausa ir atsakymas

SDK sukuria JSON-RPC apvalkalą už jus, tačiau pravartu jį atpažinti
skaitant žurnalus ar „Inspector“ pėdsakus. Štai `tools/call` jūsų kuriamo įrankio
`add` užklausa ir po jos pateikiamas rezultatas. Struktūra atitinka
kurso [bendrą perdavimo laidu įrašą](../../../../03-GettingStarted/17-stateless-core/wire-transcript.json).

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

| Laukas | Reikšmė |
| --- | --- |
| `jsonrpc`, `id` | JSON-RPC 2.0 formatavimas. Atsakyme pakartojamas užklausos `id` , kad klientas galėtų juos susieti. Pakartojant užklausą naudojamas naujas `id`. |
| `method`, `params.name`, `params.arguments` | Veiksmas: iškviesti `add` įrankį su šiais argumentais. |
| `_meta` › `protocolVersion` | Privalomas kiekvienoje užklausoje. Jei serveris nepalaiko versijos, jis atsako `-32022` . |
| `_meta` › `clientCapabilities` | Privalomas kiekvienoje užklausoje, net jei tuščias. Serveriai NEGALI spręsti apie galimybes iš ankstesnių užklausų. |
| `_meta` › `clientInfo` | Pasirinktinis. Klientams REKOMENDUOJAMA jį siųsti. Jis nurodomas paties kliento ir nėra patvirtintas, todėl serveriams NEREKOMENDUOJAMA jo naudoti saugumo sprendimams priimti. Prisijungimo duomenys perduodami transporto lygmeniu, pavyzdžiui, HTTP `Authorization` antraštėje, o ne čia. |
| `result.resultType` | Privalomas 2026-07-28 rezultatams. `complete` reiškia, kad tai galutinis atsakymas. |
| `result.content` | Įrankio išvestis. Nepavykęs įrankio iškvietimas vis tiek pateikiamas kaip rezultatas su `isError: true`. |
| `result._meta` › `serverInfo` | Pasirinktinis. Serveriams REKOMENDUOJAMA jį siųsti; tai paties serverio nurodomi duomenys, kaip ir `clientInfo`. |

Prieš šią užklausą nėra `initialize` suderinimo etapo ir seanso ID: kiekviena
užklausa turi savo versiją ir galimybes. Naudojant HTTP tos pačios reikšmės
taip pat dubliuojamos `Mcp-Method`, `Mcp-Name`ir `MCP-Protocol-Version`
antraštėse, su kuriomis susipažinsite skyriuje [HTTP srautinis perdavimas](../06-http-streaming/README.md).
Visą vienos užklausos laukų sąrašą rasite skyriuje
[Bendrieji laukai: `_meta`](https://modelcontextprotocol.io/specification/2026-07-28/basic#_meta).

## Testavimas ir derinimas

Prieš pradėdami testuoti MCP serverį, svarbu susipažinti su prieinamais įrankiais ir geriausia derinimo praktika. Efektyvus testavimas užtikrina, kad serveris veiktų taip, kaip tikimasi, ir padeda greitai nustatyti bei išspręsti problemas. Toliau pateiktame skyriuje aprašomi rekomenduojami MCP realizacijos tikrinimo būdai.

MCP pateikia įrankių, padedančių testuoti ir derinti serverius:

- **„Inspector“ įrankis**, ši grafinė sąsaja leidžia prisijungti prie serverio ir išbandyti jo įrankius, raginimus bei išteklius.
- **curl**, prie serverio taip pat galite prisijungti naudodami komandų eilutės įrankį, pavyzdžiui, curl, arba kitus klientus, galinčius kurti ir vykdyti HTTP komandas.

### „MCP Inspector“ naudojimas

„ [MCP Inspector](https://github.com/modelcontextprotocol/inspector) “ yra vizualus testavimo įrankis, padedantis:

1. **Aptikti serverio galimybes**: Automatiškai aptikti prieinamus išteklius, įrankius ir raginimus
2. **Išbandyti įrankių vykdymą**: Išbandyti skirtingus parametrus ir matyti atsakymus realiuoju laiku
3. **Peržiūrėti serverio metaduomenis**: Peržiūrėti serverio informaciją, schemas ir konfigūracijas

```bash
# ex TypeScript, installing and running MCP Inspector
npx @modelcontextprotocol/inspector@2.18.0 node build/index.js
```

Paleiskite šią komandą iš sukurto [TypeScript sprendimo](./solution/typescript/README.md).
„Inspector“ pasirinkite šiuolaikinę protokolo versiją, tada prisijunkite prie serverio ir
pateikite jo įrankių sąrašą. Jei npm registre nėra 2.18.0 versijos, žr.
„ [Inspector“ pamoką](../13-mcp-inspector/README.md#installation) ir joje aprašytą
oficialaus leidimo alternatyvą.

Šioje senesnėje „Inspector 0.8.0“ ekrano kopijoje parodytas prijungtas stdio serveris:
matomas žalias **Prisijungta** indikatorius. Jo išdėstymas ir skirtukai nėra
„Inspector 2.18.0“ atskaitos pavyzdys.

![„Inspector 0.8.0“ su prijungtu stdio serveriu ir žaliu „Prisijungta“ indikatoriumi.](../../../../translated_images/lt/connected.73d1e042c24075d3.webp)

## Dažnos paruošimo problemos ir jų sprendimai

| Problema | Galimas sprendimas |
|-------|-------------------|
| Atsisakyta prisijungti | Patikrinkite, ar serveris veikia ir ar teisingas prievadas |
| Įrankio vykdymo klaidos | Patikrinkite parametrų tikrinimą ir klaidų apdorojimą |
| Autentifikavimo klaidos | Patikrinkite API raktus ir teises |
| Schemos tikrinimo klaidos | Įsitikinkite, kad parametrai atitinka apibrėžtą schemą |
| Serveris nepasileidžia | Patikrinkite, ar nėra prievadų konfliktų arba trūkstamų priklausomybių |
| CORS klaidos | Sukonfigūruokite tinkamas CORS antraštes kryžminėms užklausoms |
| Autentifikavimo problemos | Patikrinkite prieigos rakto galiojimą ir teises |

## Vietinis kūrimas

Vietinio kūrimo metu klientas gali paleisti serverį kaip antrinį procesą ir
keistis pranešimais per standartinius įvesties ir išvesties srautus (stdio).
[TypeScript sprendime](./solution/typescript/README.md) paaiškinta, kaip jį sukurti
ir paleisti. Jis laukia MCP pranešimų per stdin ir neatidaro HTTP prievado;
nebandykite prie jo prisijungti naršyklės URL adresu.

## Pirmojo MCP serverio kūrimas

Aptarėme [pagrindines sąvokas](../../01-CoreConcepts/README.md) ankstesnėje pamokoje, o dabar atėjo laikas pritaikyti šias žinias praktiškai.

### Ką gali atlikti serveris

Prieš pradėdami rašyti kodą, trumpai prisiminkime, ką gali atlikti serveris:

Pavyzdžiui, MCP serveris gali:

- Pasiekti vietinius failus ir duomenų bazes
- Prisijungti prie nuotolinių API
- Atlikti skaičiavimus
- Integruotis su kitais įrankiais ir paslaugomis
- Pateikti naudotojo sąsają, su kuria galima sąveikauti

Puiku, dabar, kai žinome, ką galime su juo daryti, pradėkime rašyti kodą.

## Pratyba: serverio kūrimas

Pasirinkite vieną kalbą ir kiekviename etape vadovaukitės atitinkamu jos skyriumi. Norėdami sukurti serverį:

- Įdiekite MCP SDK.
- Sukurkite projektą ir paruoškite jo struktūrą.
- Parašykite serverio kodą.
- Išbandykite serverį.

### -1- Projekto kūrimas

#### TypeScript

Naudokite į saugyklą įtrauktą [TypeScript sprendimą](solution/typescript/README.md)arba sukurkite naują ES modulių projektą:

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

Java projektui sukurkite „Spring Boot“ projektą:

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

Išskleiskite ZIP failą:

```bash
unzip calculator-server.zip -d calculator-server
cd calculator-server
```

Įtraukite visą toliau pateiktą konfigūraciją į failą *pom.xml* :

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

Į saugyklą įtrauktame pavyzdyje naudojamos „Spring Boot 4.1.2“, „Spring AI 2.1.0“, „MCP Java SDK“
2.2.0 ir Java 25. Momentinių versijų ar gairinių leidimų saugyklų nereikia.

Pasirinkite savarankišką šiuolaikinį protokolą, aptarnaujamą adresu `/mcp`, faile
*src/main/resources/application.properties*. Nepasikliaukite transporto
numatytuoju režimu ir nekeiskite jo senuoju, seansais pagrįstu „Streamable HTTP“ režimu:

```properties
spring.application.name=calculator-server
server.address=127.0.0.1

# Serve MCP over the Streamable HTTP transport at http://localhost:8080/mcp
spring.ai.mcp.server.name=calculator-server
spring.ai.mcp.server.version=1.0.0
spring.ai.mcp.server.protocol=MODERN
```

Vietiniam HTTP serveriui nukopijuokite į saugyklą įtrauktą failą
[`TransportSecurityConfig.java`](../../../../03-GettingStarted/01-first-server/solution/java/src/main/java/com/microsoft/mcp/sample/server/config/TransportSecurityConfig.java)
į tą patį paketo kelią savo projekte. Jis tikrina Host ir Origin antraštes
prieigai per vietinio kompiuterio sąsają. Serveris yra vietinis pavyzdys, o ne saugiai
nuotoliniu būdu įdiegiamas sprendimas.

#### Rust

```sh
mkdir calculator-server
cd calculator-server
cargo init
```

### -2- Priklausomybių įtraukimas

Sukūrę projektą, toliau įtraukime priklausomybes:

#### TypeScript

Naudokite Node.js 26.14.0 LTS. Įdiekite atskirus SDK paketus, o ne seną monolitinį paketą:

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

macOS arba Linux aplinkoje aktyvinkite aplinką naudodami `source venv/bin/activate`
vietoj to.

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

### -3- Projekto failų kūrimas

#### TypeScript

Į [sprendimo paketą](../../../../03-GettingStarted/01-first-server/solution/typescript/package.json) įtraukti atkuriamas užrakinimo failas ir kūrimo scenarijai. Naudokite jo `tsconfig.json`komandą, sukurkite `src/index.ts`ir sukurkite projektą naudodami `npm run build`.

#### Python

Savo redaktoriuje sukurkite failą pavadinimu *server.py* .

#### .NET

Įdiekite reikiamus NuGet paketus (šioje pamokoje naudojamas .NET 10 SDK):

```sh
dotnet add package ModelContextProtocol --version 2.4.1
dotnet add package Microsoft.Extensions.Hosting --version 10.0.15
```

#### Java

„Java Spring Boot“ projektuose projekto struktūra sukuriama automatiškai.

#### Rust

Rust kalboje *src/main.rs* failas sukuriamas pagal numatytuosius nustatymus paleidus `cargo init`. Atidarykite failą ir ištrinkite numatytąjį kodą.

### -4- Serverio kodo kūrimas

#### TypeScript

Importuokite šiuolaikinį serverį ir jo paleidimo įvesties tašką. Registracijas įrašykite gamyklos funkcijoje; paleidimo įvesties taškas prideda aptikimo, kiekvienos užklausos metaduomenų ir perdavimo laidu rezultatų laukus.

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

Java kalboje sukurkite pagrindinius serverio komponentus. Pirmiausia pakeiskite pagrindinę programos klasę:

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

Sukurkite skaičiuotuvo paslaugą *src/main/java/com/microsoft/mcp/sample/server/service/CalculatorService.java*:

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
<summary>Pasirinktiniai Java diagnostikos komponentai</summary>

Šie papildymai neapsaugo serverio
produkcinėje aplinkoje; nuotoliniam diegimui reikia papildomų kontrolės priemonių.

Sukurkite paleisties konfigūraciją *src/main/java/com/microsoft/mcp/sample/server/config/StartupConfig.java*:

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

Sukurkite būsenos kontrolės valdiklį *src/main/java/com/microsoft/mcp/sample/server/controller/HealthController.java*:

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

Sukurkite išimčių apdorojimo komponentą *src/main/java/com/microsoft/mcp/sample/server/exception/GlobalExceptionHandler.java*:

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

Sukurkite pasirinktinę reklamjuostę *src/main/resources/banner.txt*:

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

Failo *src/main.rs* viršuje pridėkite toliau pateiktą kodą. Taip importuojamos MCP serveriui reikalingos bibliotekos ir moduliai.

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

Skaičiuotuvo serveris bus paprastas – jis galės sudėti du skaičius. Sukurkime struktūrą skaičiuotuvo užklausai aprašyti.

```rust
#[derive(Debug, serde::Deserialize, schemars::JsonSchema)]
pub struct CalculatorRequest {
    pub a: f64,
    pub b: f64,
}
```

Tada sukurkite skaičiuotuvo serverio struktūrą. Joje bus įrankių maršrutizatorius, naudojamas įrankiams registruoti.

```rust
#[derive(Debug, Clone)]
pub struct Calculator {
    tool_router: ToolRouter<Self>,
}
```

Dabar galime įgyvendinti `Calculator` struktūrą, kad sukurtume naują serverio egzempliorių, ir serverio apdorojimo funkciją, kad pateiktume informaciją apie serverį.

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

Galiausiai turime įgyvendinti pagrindinę funkciją serveriui paleisti. Ši funkcija sukurs `Calculator` struktūros egzempliorių ir aptarnaus jį per standartinę įvestį/ir išvestį.

```rust
#[tokio::main]
async fn main() -> Result<(), Box<dyn Error>> {
    let service = Calculator::new().serve(stdio()).await?;
    service.waiting().await?;
    Ok(())
}
```

Dabar serveris paruoštas pateikti pagrindinę informaciją apie save. Toliau pridėsime sudėties įrankį.

### -5- Įrankio ir ištekliaus pridėjimas

Pridėkite įrankį ir išteklių, įrašydami šį kodą:

#### TypeScript

Gamykloje užregistruokite įrankį su išsamia schema ir ištekliaus šablonu:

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

Įrankių rezultatuose yra `content`; išteklių rezultatuose yra `contents`. SDK prideda `resultType: "complete"` perduodant duomenis.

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

Ankstesniame kode mes:

- Apibrėžėme įrankį `add` kuris priima parametrus `a` ir `b`, abu sveikuosius skaičius.
- Sukūrėme išteklių, pavadintą `greeting` kuris priima parametrą `name`.

#### .NET

Pridėkite tai į failą Program.cs:

```csharp
[McpServerToolType]
public static class CalculatorTool
{
    [McpServerTool, Description("Adds two numbers")]
    public static string Add(int a, int b) => $"Sum {a + b}";
}
```

#### Java

Įrankiai jau buvo sukurti ankstesniame žingsnyje.

#### Rust

Pridėkite naują įrankį į `impl Calculator` bloką:

```rust
#[tool(description = "Adds a and b")]
async fn add(
    &self,
    Parameters(CalculatorRequest { a, b }): Parameters<CalculatorRequest>,
) -> String {
    (a + b).to_string()
}
```

### -6- Galutinis kodas

Pridėkime paskutinį kodą, reikalingą serveriui paleisti:

#### TypeScript

Užuot rankiniu būdu sujungę senąjį ryšį, aptarnaukite gamyklą. Užbaikite `src/index.ts`:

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

Sukurkite failą Program.cs su šiuo turiniu:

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

Visa pagrindinė programos klasė turėtų atrodyti taip:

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

Galutinis Rust serverio kodas turėtų atrodyti taip:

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

### -7- Serverio testavimas

Paleiskite serverį naudodami šią komandą:

#### TypeScript

Prieš jungdamiesi klientu, sukurkite programą:

```sh
npm run build
```

`npm start` laukia JSON-RPC užklausų per stdin. Klientas arba Inspector paprastai paleidžia šį procesą pats.

#### Python

```sh
mcp run server.py
```

Serveris laukia kliento per stdio. Sustabdykite jį paspausdami Ctrl+C, prieš paleisdami
Inspector, kuris paleidžia atskirą serverio procesą.

#### .NET

Iš projekto katalogo:

```sh
dotnet run
```

#### Java

```bash
./mvnw clean install -DskipTests
java -jar target/calculator-server-0.0.1-SNAPSHOT.jar
```

#### Rust

Paleiskite šias komandas, kad suformatuotumėte ir paleistumėte serverį:

```sh
cargo fmt
cargo run
```

### -8- Paleidimas naudojant Inspector

Inspector yra puikus įrankis, galintis paleisti jūsų serverį ir leisti su juo sąveikauti, kad galėtumėte patikrinti, ar jis veikia. Paleiskime jį:

> [!NOTE]
> lauke „command“ gali būti rodoma kita reikšmė, nes ten pateikiama konkrečiai jūsų vykdymo aplinkai skirta serverio paleidimo komanda/

#### TypeScript

Paleiskite Inspector 2.18.0 įjungę šiuolaikinį aptikimą:

```sh
npx @modelcontextprotocol/inspector@2.18.0 --cli node build/index.js --protocol-era modern --method tools/list
```

Taip pat Inspector sąsajoje pasirinkite protokolo **modern** versiją. Klientas turi nustatyti `2026-07-28`; pagal numatytuosius nustatymus SDK klientas naudoja senąją versiją.

#### Python

Iš katalogo, kuriame yra `server.py`, paleiskite konkrečią Inspector versiją:

```sh
npx @modelcontextprotocol/inspector@2.18.0 mcp run server.py
```

Jei naudojate įrankį arba IDE, kuriame galima konfigūruoti scenarijų vykdymo komandas ir argumentus, 
būtinai nustatykite `python` lauke `Command` ir `server.py` kaip `Arguments`. Taip užtikrinama, kad scenarijus bus vykdomas tinkamai.

#### .NET

Iš projekto katalogo:

```sh
npx @modelcontextprotocol/inspector@2.18.0 dotnet run
```

#### Java

Įsitikinkite, kad skaičiuotuvo serveris veikia, tada paleiskite Inspector:

```cmd
npx @modelcontextprotocol/inspector@2.18.0
```

Inspector žiniatinklio sąsajoje:

1. Kaip transporto tipą pasirinkite „Streamable HTTP“
2. Nustatykite URL: `http://127.0.0.1:8080/mcp`
3. Spustelėkite „Connect“

Toliau pateiktoje senesnėje Inspector 0.10.2 ekrano kopijoje pavaizduotas įrankio rezultatas. Joje
naudojamas nebepalaikomas HTTP+SSE transportas, o ne anksčiau aprašyta dabartinė Java sąranka.

![Inspector 0.10.2: dalybos rezultatas per senąjį HTTP+SSE transportą.](../../../../translated_images/lt/tool.163d33e3ee307e20.webp)

Toliau sąveikaukite su serveriu.

Kitose dviejose ekrano kopijose parodyta Inspector 0.8.0 su kitu stdio serveriu.
Jose pavaizduota tik ryšio būsena, o ne Java konfigūracija ar
dabartinis Inspector išdėstymas.

![Inspector 0.8.0: atjungtas stdio serveris ir mygtukas „Connect“.](../../../../translated_images/lt/connect.141db0b2bd05f096.webp)

1. Prisijunkite prie serverio. Toliau pateiktoje senesnėje ekrano kopijoje matomas žalias
   **Prisijungta** indikatorius.

   ![Inspector 0.8.0: prijungtas stdio serveris ir žalias indikatorius „Prisijungta“.](../../../../translated_images/lt/connected.73d1e042c24075d3.webp)

1. Pasirinkite **Įrankiai**, , įrankių sąraše pasirinkite `add`ir užpildykite parametrų reikšmes.

   Toliau pateiktoje senesnėje stdio ekrano kopijoje parodytas `add` rezultatas:

   ![Inspector 0.8.0: sudėties įvestys 7 ir 9 bei rezultatas 16.](../../../../translated_images/lt/ran-tool.a5a6ee878c1369ec.webp)

Sveikiname – sukūrėte ir paleidote savo pirmąjį serverį!

#### Rust

Norėdami paleisti Rust serverį naudodami MCP Inspector CLI, vykdykite šią komandą:

```sh
npx @modelcontextprotocol/inspector@2.18.0 --cli cargo run --protocol-era modern --method tools/call --tool-name add --tool-arg a=1 b=2
```

### Oficialūs SDK

MCP pateikia oficialius SDK kelioms programavimo kalboms:

- [C# SDK](https://github.com/modelcontextprotocol/csharp-sdk) – kuriamas bendradarbiaujant su Microsoft
- [Java SDK](https://github.com/modelcontextprotocol/java-sdk) – kuriamas bendradarbiaujant su Spring AI
- [TypeScript SDK](https://github.com/modelcontextprotocol/typescript-sdk) – oficialus TypeScript įgyvendinimas
- [Python SDK](https://github.com/modelcontextprotocol/python-sdk) – oficialus Python įgyvendinimas
- [Kotlin SDK](https://github.com/modelcontextprotocol/kotlin-sdk) – oficialus Kotlin įgyvendinimas
- [Swift SDK](https://github.com/modelcontextprotocol/swift-sdk) – kuriamas bendradarbiaujant su Loopwork AI
- [Rust SDK](https://github.com/modelcontextprotocol/rust-sdk) – oficialus Rust įgyvendinimas

## Svarbiausios išvados

- MCP kūrimo aplinką paprasta paruošti naudojant konkrečioms kalboms skirtus SDK
- Kuriant MCP serverius reikia sukurti ir užregistruoti įrankius su aiškiomis schemomis
- Testavimas ir derinimas yra būtini, kad MCP įgyvendinimai veiktų patikimai

## Pasitikrinkite, ar supratote

Kas nutinka klientui iškvietus serverio įrankį? Serveris paleidžia įrankio
apdorojimo funkciją ir grąžina jos rezultatą klientui. Saugioje apdorojimo funkcijoje būtina patikrinti
įvesties duomenis.

## Pavyzdžiai

- [Java skaičiuotuvas](../samples/java/calculator/README.md)
- [.NET skaičiuotuvas](../../../../03-GettingStarted/samples/csharp)
- [JavaScript skaičiuotuvas](../samples/javascript/README.md)
- [TypeScript skaičiuotuvas](../samples/typescript/README.md)
- [Python skaičiuotuvas](../../../../03-GettingStarted/samples/python)
- [Rust skaičiuotuvas](../../../../03-GettingStarted/samples/rust)

## Užduotis

Sukurkite paprastą MCP serverį su pasirinktu įrankiu:

1. Įgyvendinkite įrankį pasirinkta kalba (.NET, Java, Python, TypeScript arba Rust).
2. Apibrėžkite įvesties parametrus ir grąžinamas reikšmes.
3. Paleiskite Inspector įrankį ir įsitikinkite, kad serveris veikia taip, kaip tikėtasi.
4. Išbandykite įgyvendinimą su įvairiomis įvestimis.

## Sprendimas

[Sprendimas](./solution/README.md)

## Papildomi ištekliai

- [Agentų kūrimas naudojant Model Context Protocol platformoje Azure](https://learn.microsoft.com/azure/developer/ai/intro-agents-mcp)

## Kas toliau

Toliau: [Darbo su MCP klientais pradžia](../02-client/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Atsakomybės apribojimas**:
Šis dokumentas buvo išverstas naudojant dirbtinio intelekto vertimo paslaugą [Co-op Translator](https://github.com/Azure/co-op-translator). Nors siekiame tikslumo, prašome atkreipti dėmesį, kad automatiniai vertimai gali turėti klaidų ar netikslumų. Originalus dokumentas jo gimtąja kalba laikomas autoritetingu šaltiniu. Svarbiai informacijai rekomenduojama naudoti profesionalų žmogiškąjį vertimą. Mes neatsakome už jokius nesusipratimus ar neteisingą interpretaciją, kilusią naudojantis šiuo vertimu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->