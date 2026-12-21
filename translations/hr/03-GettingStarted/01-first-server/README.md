# Početak rada s MCP-om

Ova lekcija odnosi se na [specifikaciju MCP-a 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Razina:** Početna. **Procijenjeno vrijeme:** 45–90 minuta, ne uključujući postavljanje.
**Preduvjet:** [Osnovni koncepti](../../01-CoreConcepts/README.md) i osnovno poznavanje
programiranja u odabranom jeziku.

**Put učenja:** [Prethodno: Osnovni koncepti](../../01-CoreConcepts/README.md) |
[Sljedeće: Izrada klijenta](../02-client/README.md).

Dobro došli na prve korake s Model Context Protocolom (MCP-om)! Bez obzira na to jeste li novi u svijetu MCP-a ili želite produbiti svoje znanje, ovaj će vas vodič provesti kroz osnovni postupak postavljanja i razvoja. Otkrit ćete kako MCP omogućuje jednostavnu integraciju AI modela i aplikacija te naučiti kako brzo pripremiti svoje okruženje za izradu i testiranje rješenja koja upotrebljavaju MCP.

> Ukratko; ako izrađujete AI aplikacije, znate da svojem LLM-u možete dodati alate i druge resurse (velikom jezičnom modelu), kako bi LLM bio bolje informiran. Međutim, ako te alate i resurse postavite na poslužitelj, mogućnosti aplikacije i poslužitelja može upotrebljavati bilo koji klijent/bez LLM-a.

## Pregled

U ovoj ćete lekciji naučiti kako izraditi i testirati osnovni MCP poslužitelj. U
sljedećoj lekciji predstavit ćemo klijent koji se povezuje s njim.

Model Context Protocol (MCP) otvoreni je protokol koji standardizira način na koji aplikacije LLM-ovima pružaju kontekst. Zamislite MCP kao USB-C priključak za AI aplikacije – pruža standardizirani način povezivanja AI modela s različitim izvorima podataka i alatima.

## Ciljevi učenja

Na kraju ove lekcije moći ćete:

- Postaviti razvojna okruženja za MCP u jezicima C#, Java, Python, TypeScript i Rust
- Izraditi lokalni MCP poslužitelj s alatima i resursima specifičnima za jezik
- Testirati poslužitelj i otklanjati uobičajene probleme s postavljanjem

## Postavljanje MCP okruženja

Prije nego što počnete raditi s MCP-om, važno je pripremiti razvojno okruženje i razumjeti osnovni tijek rada. U ovom ćete odjeljku proći početne korake postavljanja kako biste mogli jednostavno započeti rad s MCP-om.

### Preduvjeti

Prije nego što počnete razvijati za MCP, provjerite imate li:

- **Razvojno okruženje**: za odabrani jezik (C#, Java, Python, TypeScript ili Rust)
- **IDE/Uređivač**: Visual Studio, Visual Studio Code, IntelliJ, Eclipse, PyCharm ili bilo koji suvremeni uređivač koda
- **Upravitelji paketa**: NuGet, Maven/Gradle, pip, npm/yarn ili Cargo
- **API ključeve**: Nisu potrebni za lokalni poslužitelj. Za primjere koji pozivaju AI
  uslugu može biti potreban ključ; nikad ga nemojte predati u sustav za upravljanje izvornim kodom.

## Osnovna struktura MCP poslužitelja

MCP poslužitelj obično obuhvaća:

- **Konfiguracija poslužitelja**: Postavljanje priključka, provjera autentičnosti i druge postavke
- **Resursi**: Podaci i kontekst dostupni LLM-ovima
- **Alati**: Funkcionalnosti koje modeli mogu pozivati
- **Upiti**: Predlošci za generiranje ili strukturiranje teksta

U ovoj ćete vježbi izraditi poslužitelj, registrirati alat i pokrenuti ga kako bi
obrađivao zahtjeve. Primjer u TypeScriptu registrira i resurs za pozdravljanje
te upit za pregled koda.

### Kako izgleda jedan zahtjev i odgovor

SDK za vas izrađuje omotnicu JSON-RPC, no korisno je prepoznati je
kad pregledavate zapisnike ili tragove alata Inspector. Evo `tools/call` zahtjeva za
`add` alat koji ćete izraditi, a zatim slijedi njegov rezultat. Oblik odgovara
zajedničkom [prikazu komunikacije na žici](../../../../03-GettingStarted/17-stateless-core/wire-transcript.json).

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

| Polje | Značenje |
| --- | --- |
| `jsonrpc`, `id` | Oblikovanje prema JSON-RPC-u 2.0. Odgovor ponavlja ID zahtjeva `id` kako bi ga klijent mogao povezati s njim. Ponovni pokušaj upotrebljava novi ID `id`. |
| `method`, `params.name`, `params.arguments` | Radnja: pozovite `add` alat s ovim argumentima. |
| `_meta` › `protocolVersion` | Obavezno uz svaki zahtjev. Poslužitelj odgovara `-32022` ako ne podržava tu verziju. |
| `_meta` › `clientCapabilities` | Obavezno uz svaki zahtjev, čak i kad je prazno. Poslužitelji NE SMIJU zaključivati o mogućnostima na temelju ranijih zahtjeva. |
| `_meta` › `clientInfo` | Neobavezno. Klijenti BI TREBALI poslati ovo polje. Vrijednost navodi sam klijent i nije provjerena pa je poslužitelji NE BI TREBALI upotrebljavati za sigurnosne odluke. Vjerodajnice se prenose putem transporta, primjerice u HTTP `Authorization` zaglavlju, a nikad ovdje. |
| `result.resultType` | Obavezno u rezultatima verzije 2026-07-28. `complete` znači da je ovo konačan odgovor. |
| `result.content` | Izlaz alata. Neuspješan poziv alata i dalje vraća rezultat s poljem `isError: true`. |
| `result._meta` › `serverInfo` | Neobavezno. Poslužitelji BI TREBALI poslati ovo polje; vrijednost navodi sam poslužitelj, kao i `clientInfo`. |

Prije ovog zahtjeva nema `initialize` rukovanja vezom ni ID-ja sesije: svaki
zahtjev sadrži vlastitu verziju i mogućnosti. Putem HTTP-a iste se vrijednosti
također preslikavaju u zaglavlja `Mcp-Method`, `Mcp-Name`i `MCP-Protocol-Version`
koja ćete upoznati u lekciji [HTTP streaming](../06-http-streaming/README.md).
Potpuni popis polja za pojedinačne zahtjeve potražite u odjeljku
[Opća polja: `_meta`](https://modelcontextprotocol.io/specification/2026-07-28/basic#_meta).

## Testiranje i otklanjanje pogrešaka

Prije nego što počnete testirati MCP poslužitelj, važno je razumjeti dostupne alate i najbolje postupke za otklanjanje pogrešaka. Učinkovito testiranje osigurava da se poslužitelj ponaša prema očekivanjima te vam pomaže brzo prepoznati i riješiti probleme. U sljedećem su odjeljku navedeni preporučeni načini provjere implementacije MCP-a.

MCP nudi alate za testiranje poslužitelja i otklanjanje pogrešaka:

- **Alat Inspector**, Ovo grafičko sučelje omogućuje povezivanje s poslužiteljem i testiranje alata, upita i resursa.
- **curl**, S poslužiteljem se možete povezati i alatom naredbenog retka kao što je curl ili drugim klijentima koji mogu izrađivati i slati HTTP naredbe.

### Upotreba alata MCP Inspector

Alat [MCP Inspector](https://github.com/modelcontextprotocol/inspector) vizualni je alat za testiranje koji vam pomaže da:

1. **Otkrijete mogućnosti poslužitelja**: Automatski otkrijete dostupne resurse, alate i upite
2. **Testirate izvođenje alata**: Isprobate različite parametre i vidite odgovore u stvarnom vremenu
3. **Pregledate metapodatke poslužitelja**: Pregledate podatke o poslužitelju, sheme i konfiguracije

```bash
# ex TypeScript, installing and running MCP Inspector
npx @modelcontextprotocol/inspector@2.18.0 node build/index.js
```

Pokrenite ovo iz ugrađenog rješenja za [TypeScript](./solution/typescript/README.md).
U alatu Inspector odaberite suvremeno razdoblje protokola, zatim se povežite s poslužiteljem i
izlistajte njegove alate. Ako verzija 2.18.0 nije dostupna u vašem npm registru, pogledajte
lekciju o [alatu Inspector](../13-mcp-inspector/README.md#installation) za
alternativu sa službenim izdanjem.

Ova starija snimka zaslona alata Inspector 0.8.0 prikazuje povezani stdio poslužitelj:
vidljiv je zeleni **Povezano** pokazatelj. Njegov raspored i kartice nisu
referentni prikaz za Inspector 2.18.0.

![Inspector 0.8.0 prikazuje povezani stdio poslužitelj i zeleni pokazatelj Povezano.](../../../../translated_images/hr/connected.73d1e042c24075d3.webp)

## Uobičajeni problemi s postavljanjem i rješenja

| Problem | Moguće rješenje |
|-------|-------------------|
| Veza odbijena | Provjerite je li poslužitelj pokrenut i je li priključak ispravan |
| Pogreške pri izvođenju alata | Pregledajte provjeru valjanosti parametara i obradu pogrešaka |
| Neuspješna provjera autentičnosti | Provjerite API ključeve i dozvole |
| Pogreške pri provjeri valjanosti sheme | Provjerite odgovaraju li parametri definiranoj shemi |
| Poslužitelj se ne pokreće | Provjerite sukobe priključaka ili nedostaju li ovisnosti |
| Pogreške CORS-a | Konfigurirajte odgovarajuća CORS zaglavlja za zahtjeve s drugih izvora |
| Problemi s provjerom autentičnosti | Provjerite valjanost tokena i dozvole |

## Lokalni razvoj

U lokalnom razvoju klijent može pokrenuti poslužitelj kao potproces i
razmjenjivati poruke putem standardnog ulaza i izlaza (stdio). Rješenje za
[TypeScript](./solution/typescript/README.md) objašnjava kako ga izraditi
i pokrenuti. Čeka MCP poruke na stdin-u i ne otvara HTTP priključak;
nemojte se pokušavati povezati s njim putem URL-a preglednika.

## Izrada prvog MCP poslužitelja

Obradili smo [osnovne koncepte](../../01-CoreConcepts/README.md) u prethodnoj lekciji; sada je vrijeme da to znanje primijenite.

### Što poslužitelj može raditi

Prije nego što počnemo pisati kod, prisjetimo se što poslužitelj može raditi:

MCP poslužitelj može, primjerice:

- Pristupati lokalnim datotekama i bazama podataka
- Povezivati se s udaljenim API-jima
- Izvoditi izračune
- Integrirati se s drugim alatima i uslugama
- Pružati korisničko sučelje za interakciju

Odlično, sad kad znamo što možemo napraviti, počnimo pisati kod.

## Vježba: Izrada poslužitelja

Odaberite jedan jezik i pratite odgovarajući odjeljak u svakom koraku. Da biste izradili poslužitelj:

- Instalirajte MCP SDK.
- Izradite projekt i postavite njegovu strukturu.
- Napišite kod poslužitelja.
- Testirajte poslužitelj.

### -1- Izrada projekta

#### TypeScript

Upotrijebite uključeno rješenje za [TypeScript](solution/typescript/README.md)ili izradite novi projekt ES modula:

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

Za Javu izradite projekt Spring Boot:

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

Raspakirajte ZIP datoteku:

```bash
unzip calculator-server.zip -d calculator-server
cd calculator-server
```

Dodajte sljedeću cjelovitu konfiguraciju u datoteku *pom.xml* :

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

Uključeni primjer upotrebljava Spring Boot 4.1.2, Spring AI 2.1.0, MCP Java SDK
2.2.0 i Java 25. Nisu potrebna spremišta za snimke ni međufaze.

Odaberite samostalni suvremeni protokol koji se poslužuje na adresi `/mcp`, u datoteci
*src/main/resources/application.properties*. Nemojte se oslanjati na zadani transport
niti ga zamijeniti zastarjelim načinom Streamable HTTP koji se temelji na sesijama:

```properties
spring.application.name=calculator-server
server.address=127.0.0.1

# Serve MCP over the Streamable HTTP transport at http://localhost:8080/mcp
spring.ai.mcp.server.name=calculator-server
spring.ai.mcp.server.version=1.0.0
spring.ai.mcp.server.protocol=MODERN
```

Za lokalni HTTP poslužitelj kopirajte uključenu datoteku
[`TransportSecurityConfig.java`](../../../../03-GettingStarted/01-first-server/solution/java/src/main/java/com/microsoft/mcp/sample/server/config/TransportSecurityConfig.java)
na istu putanju paketa u projektu. Provjerava zaglavlja Host i Origin
radi pristupa putem loopbacka. Poslužitelj je lokalni primjer, a ne zaštićena
implementacija za udaljeno okruženje.

#### Rust

```sh
mkdir calculator-server
cd calculator-server
cargo init
```

### -2- Dodavanje ovisnosti

Sad kad ste izradili projekt, dodajmo ovisnosti:

#### TypeScript

Upotrijebite Node.js 26.14.0 LTS. Instalirajte podijeljeni SDK, a ne zastarjeli monolitni paket:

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

U sustavu macOS ili Linux aktivirajte okruženje naredbom `source venv/bin/activate`
umjesto toga.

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

### -3- Izrada datoteka projekta

#### TypeScript

Paket [rješenja](../../../../03-GettingStarted/01-first-server/solution/typescript/package.json) sadrži ponovljivu datoteku zaključavanja i skripte za izgradnju. Upotrijebite njegove skripte `tsconfig.json`, izradite `src/index.ts`i izgradite projekt pomoću `npm run build`.

#### Python

Izradite datoteku pod nazivom *server.py* u uređivaču.

#### .NET

Instalirajte potrebne NuGet pakete (u ovoj se lekciji upotrebljava .NET 10 SDK):

```sh
dotnet add package ModelContextProtocol --version 2.4.1
dotnet add package Microsoft.Extensions.Hosting --version 10.0.15
```

#### Java

U projektima Java Spring Boot struktura projekta izrađuje se automatski.

#### Rust

Za Rust se datoteka *src/main.rs* stvara prema zadanim postavkama pri pokretanju naredbe `cargo init`. Otvorite datoteku i izbrišite zadani kod.

### -4- Izrada koda poslužitelja

#### TypeScript

Uvezite suvremeni poslužitelj i ulaznu točku za posluživanje. Registracije postavite u tvornicu; ulazna točka za posluživanje dodaje otkrivanje, metapodatke za pojedinačne zahtjeve i polja rezultata na žici.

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

Za Javu izradite osnovne komponente poslužitelja. Najprije izmijenite glavnu klasu aplikacije:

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

Izradite uslugu kalkulatora *src/main/java/com/microsoft/mcp/sample/server/service/CalculatorService.java*:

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
<summary>Neobavezne dijagnostičke komponente za Javu</summary>

Ovi dodaci ne štite poslužitelj
za produkcijsku upotrebu; za udaljenu implementaciju potrebne su dodatne mjere zaštite.

Izradite konfiguraciju pri pokretanju *src/main/java/com/microsoft/mcp/sample/server/config/StartupConfig.java*:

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

Izradite kontroler stanja *src/main/java/com/microsoft/mcp/sample/server/controller/HealthController.java*:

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

Izradite rukovatelj iznimkama *src/main/java/com/microsoft/mcp/sample/server/exception/GlobalExceptionHandler.java*:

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

Izradite prilagođeni natpis *src/main/resources/banner.txt*:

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

Dodajte sljedeći kôd na početak datoteke *src/main.rs* . Time se uvoze potrebne biblioteke i moduli za vaš MCP poslužitelj.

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

Poslužitelj kalkulatora bit će jednostavan i zbrajat će dva broja. Stvorimo strukturu koja će predstavljati zahtjev kalkulatora.

```rust
#[derive(Debug, serde::Deserialize, schemars::JsonSchema)]
pub struct CalculatorRequest {
    pub a: f64,
    pub b: f64,
}
```

Zatim stvorite strukturu koja će predstavljati poslužitelj kalkulatora. Ta će struktura sadržavati usmjerivač alata koji se koristi za registraciju alata.

```rust
#[derive(Debug, Clone)]
pub struct Calculator {
    tool_router: ToolRouter<Self>,
}
```

Sada možemo implementirati `Calculator` strukturu za stvaranje nove instance poslužitelja i implementirati rukovatelj poslužitelja koji pruža informacije o poslužitelju.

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

Na kraju trebamo implementirati glavnu funkciju za pokretanje poslužitelja. Ta će funkcija stvoriti instancu strukture `Calculator` i posluživati je putem standardnog ulaza/i izlaza.

```rust
#[tokio::main]
async fn main() -> Result<(), Box<dyn Error>> {
    let service = Calculator::new().serve(stdio()).await?;
    service.waiting().await?;
    Ok(())
}
```

Poslužitelj je sada postavljen tako da pruža osnovne informacije o sebi. Zatim ćemo dodati alat za zbrajanje.

### -5- Dodavanje alata i resursa

Dodajte alat i resurs pomoću sljedećeg kôda:

#### TypeScript

Unutar tvornice registrirajte alat s potpunom shemom i predložak resursa:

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

Rezultati alata sadrže `content`; rezultati resursa sadrže `contents`. SDK dodaje `resultType: "complete"` na granici protokola.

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

U prethodnom smo kôdu:

- Definirali alat `add` koji prima parametre `a` i `b`, oba cijeli brojevi.
- Stvorili resurs naziva `greeting` koji prima parametar `name`.

#### .NET

Dodajte ovo u datoteku Program.cs:

```csharp
[McpServerToolType]
public static class CalculatorTool
{
    [McpServerTool, Description("Adds two numbers")]
    public static string Add(int a, int b) => $"Sum {a + b}";
}
```

#### Java

Alati su već stvoreni u prethodnom koraku.

#### Rust

Dodajte novi alat unutar bloka `impl Calculator` :

```rust
#[tool(description = "Adds a and b")]
async fn add(
    &self,
    Parameters(CalculatorRequest { a, b }): Parameters<CalculatorRequest>,
) -> String {
    (a + b).to_string()
}
```

### -6- Završni kôd

Dodajmo posljednji kôd potreban za pokretanje poslužitelja:

#### TypeScript

Poslužujte tvornicu umjesto da ručno povezujete zastarjelu vezu. Dovršite `src/index.ts`:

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

Stvorite datoteku Program.cs sa sljedećim sadržajem:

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

Cijela vaša glavna klasa aplikacije trebala bi izgledati ovako:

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

Završni kôd poslužitelja Rust trebao bi izgledati ovako:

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

### -7- Testiranje poslužitelja

Pokrenite poslužitelj sljedećom naredbom:

#### TypeScript

Izgradite projekt prije povezivanja klijenta:

```sh
npm run build
```

`npm start` čeka JSON-RPC na stdin. Klijent ili Inspector obično sam pokreće taj proces.

#### Python

```sh
mcp run server.py
```

Poslužitelj čeka klijenta putem stdio sučelja. Zaustavite ga kombinacijom Ctrl+C prije pokretanja
Inspectora, koji pokreće vlastiti proces poslužitelja.

#### .NET

Iz direktorija projekta:

```sh
dotnet run
```

#### Java

```bash
./mvnw clean install -DskipTests
java -jar target/calculator-server-0.0.1-SNAPSHOT.jar
```

#### Rust

Pokrenite sljedeće naredbe za formatiranje i pokretanje poslužitelja:

```sh
cargo fmt
cargo run
```

### -8- Pokretanje pomoću Inspectora

Inspector je izvrstan alat koji može pokrenuti vaš poslužitelj i omogućuje vam interakciju s njim kako biste provjerili radi li. Pokrenimo ga:

> [!NOTE]
> polje „command” može izgledati drukčije jer sadrži naredbu za pokretanje poslužitelja s vašim konkretnim okruženjem za izvođenje/

#### TypeScript

Pokrenite Inspector 2.18.0 s omogućenim modernim otkrivanjem:

```sh
npx @modelcontextprotocol/inspector@2.18.0 --cli node build/index.js --protocol-era modern --method tools/list
```

Odaberite razdoblje protokola **modern** i u sučelju Inspectora. Klijent mora odrediti `2026-07-28`; zadana postavka klijenta SDK-a je legacy.

#### Python

Iz direktorija koji sadrži `server.py`, pokrenite verziju Inspectora s fiksiranom verzijom:

```sh
npx @modelcontextprotocol/inspector@2.18.0 mcp run server.py
```

Ako upotrebljavate alat ili IDE koji vam omogućuje konfiguriranje naredbi i argumenata za pokretanje skripti, 
obavezno postavite `python` u polje `Command` i `server.py` kao `Arguments`. Time se osigurava ispravno pokretanje skripte.

#### .NET

Iz direktorija projekta:

```sh
npx @modelcontextprotocol/inspector@2.18.0 dotnet run
```

#### Java

Provjerite je li poslužitelj kalkulatora pokrenut, a zatim pokrenite Inspector:

```cmd
npx @modelcontextprotocol/inspector@2.18.0
```

U web-sučelju Inspectora:

1. Odaberite „Streamable HTTP” kao vrstu prijenosa
2. Postavite URL na: `http://127.0.0.1:8080/mcp`
3. Kliknite „Connect”

Sljedeća starija snimka zaslona Inspectora 0.10.2 prikazuje rezultat alata. Ona
prikazuje zastarjeli prijenos HTTP+SSE, a ne trenutačnu postavku za Javu iznad.

![Inspector 0.10.2 prikazuje rezultat dijeljenja putem naslijeđenog HTTP+SSE prijenosa.](../../../../translated_images/hr/tool.163d33e3ee307e20.webp)

Zatim stupite u interakciju s poslužiteljem.

Sljedeće dvije snimke zaslona prikazuju Inspector 0.8.0 s drugim stdio poslužiteljem.
One prikazuju samo status veze, a ne konfiguraciju za Javu niti
trenutačni izgled Inspectora.

![Inspector 0.8.0 prikazuje odspojeni stdio poslužitelj i gumb Connect.](../../../../translated_images/hr/connect.141db0b2bd05f096.webp)

1. Povežite se s poslužiteljem. Starija snimka zaslona u nastavku prikazuje zeleni pokazatelj
   **Povezano** .

   ![Inspector 0.8.0 prikazuje povezani stdio poslužitelj i zeleni pokazatelj Connected.](../../../../translated_images/hr/connected.73d1e042c24075d3.webp)

1. Odaberite **Alati**, za prikaz popisa alata, odaberite `add`i unesite vrijednosti parametara.

   Starija snimka zaslona stdio veze u nastavku prikazuje rezultat `add` :

   ![Inspector 0.8.0 prikazuje ulazne vrijednosti 7 i 9 za zbrajanje te rezultat 16.](../../../../translated_images/hr/ran-tool.a5a6ee878c1369ec.webp)

Čestitamo, uspjeli ste izraditi i pokrenuti svoj prvi poslužitelj!

#### Rust

Za pokretanje poslužitelja Rust pomoću naredbenog retka MCP Inspectora upotrijebite sljedeću naredbu:

```sh
npx @modelcontextprotocol/inspector@2.18.0 --cli cargo run --protocol-era modern --method tools/call --tool-name add --tool-arg a=1 b=2
```

### Službeni SDK-ovi

MCP nudi službene SDK-ove za više jezika:

- [C# SDK](https://github.com/modelcontextprotocol/csharp-sdk) – održava se u suradnji s tvrtkom Microsoft
- [Java SDK](https://github.com/modelcontextprotocol/java-sdk) – održava se u suradnji sa Spring AI-jem
- [TypeScript SDK](https://github.com/modelcontextprotocol/typescript-sdk) – službena implementacija za TypeScript
- [Python SDK](https://github.com/modelcontextprotocol/python-sdk) – službena implementacija za Python
- [Kotlin SDK](https://github.com/modelcontextprotocol/kotlin-sdk) – službena implementacija za Kotlin
- [Swift SDK](https://github.com/modelcontextprotocol/swift-sdk) – održava se u suradnji s Loopwork AI-jem
- [Rust SDK](https://github.com/modelcontextprotocol/rust-sdk) – službena implementacija za Rust

## Ključne napomene

- Postavljanje razvojnog okruženja za MCP jednostavno je uz SDK-ove za pojedine jezike
- Izrada MCP poslužitelja uključuje stvaranje i registraciju alata s jasno definiranim shemama
- Testiranje i otklanjanje pogrešaka ključni su za pouzdane implementacije MCP-a

## Provjerite svoje razumijevanje

Što se događa kada klijent pozove alat poslužitelja? Poslužitelj pokreće rukovatelj alata
i vraća njegov rezultat klijentu. Siguran rukovatelj mora provjeriti
ulazne podatke.

## Primjeri

- [Java kalkulator](../samples/java/calculator/README.md)
- [.NET kalkulator](../../../../03-GettingStarted/samples/csharp)
- [JavaScript kalkulator](../samples/javascript/README.md)
- [TypeScript kalkulator](../samples/typescript/README.md)
- [Python kalkulator](../../../../03-GettingStarted/samples/python)
- [Rust kalkulator](../../../../03-GettingStarted/samples/rust)

## Zadatak

Izradite jednostavan MCP poslužitelj s alatom po vlastitom izboru:

1. Implementirajte alat na jeziku koji preferirate (.NET, Java, Python, TypeScript ili Rust).
2. Definirajte ulazne parametre i povratne vrijednosti.
3. Pokrenite alat Inspector kako biste provjerili radi li poslužitelj prema očekivanjima.
4. Testirajte implementaciju s različitim ulaznim vrijednostima.

## Rješenje

[Rješenje](./solution/README.md)

## Dodatni resursi

- [Izrada agenata pomoću protokola Model Context Protocol na Azureu](https://learn.microsoft.com/azure/developer/ai/intro-agents-mcp)

## Što slijedi

Sljedeće: [Početak rada s MCP klijentima](../02-client/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Napomena**:
Ovaj dokument je preveden korištenjem AI prevoditeljskog servisa [Co-op Translator](https://github.com/Azure/co-op-translator). Iako težimo točnosti, imajte na umu da automatski prijevodi mogu sadržavati greške ili netočnosti. Izvorni dokument na izvornom jeziku treba smatrati autoritativnim izvorom. Za važne informacije preporuča se profesionalni ljudski prijevod. Nismo odgovorni za bilo kakva nesporazumevanja ili pogrešne interpretacije koje proizlaze iz korištenja ovog prijevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->