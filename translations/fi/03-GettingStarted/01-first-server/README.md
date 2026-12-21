# Aloittaminen MCP:n kanssa

Tämä oppitunti käsittelee [MCP-määritystä 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Taso:** Aloittelija. **Arvioitu suunnitteluaika:** 45–90 minuuttia, käyttöönottoa lukuun ottamatta.
**Edellytys:** [Peruskäsitteet](../../01-CoreConcepts/README.md) ja valitun kielen
ohjelmoinnin perusteet.

**Oppimispolku:** [Edellinen: Peruskäsitteet](../../01-CoreConcepts/README.md) |
[Seuraava: Asiakkaan luominen](../02-client/README.md).

Tervetuloa ottamaan ensimmäiset askeleesi Model Context Protocolin parissa (MCP)! Olitpa uusi MCP:n käyttäjä tai haluat syventää ymmärrystäsi, tämä opas käy läpi olennaiset käyttöönoton ja kehityksen vaiheet. Opit, miten MCP mahdollistaa saumattoman integroinnin tekoälymallien ja sovellusten välillä, ja miten saat ympäristösi nopeasti valmiiksi MCP-pohjaisten ratkaisujen rakentamista ja testaamista varten.

> Lyhyesti: Jos rakennat tekoälysovelluksia, tiedät, että LLM:ään voi lisätä työkaluja ja muita resursseja (suureen kielimalliin), jotta LLM:stä tulisi tietävämpi. Jos kuitenkin sijoitat nämä työkalut ja resurssit palvelimelle, kuka tahansa asiakas voi käyttää sovellusta ja palvelimen ominaisuuksia/ilman LLM:ää.

## Yleiskatsaus

Tässä oppitunnissa opastetaan perus-MCP-palvelimen rakentamisessa ja testaamisessa. Seuraavassa
oppitunnissa esitellään siihen yhdistävä asiakas.

Model Context Protocol (MCP) on avoin protokolla, joka vakioi tavan, jolla sovellukset tarjoavat kontekstia LLM:ille. Ajattele MCP:tä tekoälysovellusten USB-C-porttina: se tarjoaa vakioidun tavan yhdistää tekoälymalleja eri tietolähteisiin ja työkaluihin.

## Oppimistavoitteet

Oppitunnin lopussa osaat:

- Määrittää MCP-kehitysympäristöt kielillä C#, Java, Python, TypeScript ja Rust
- Rakentaa paikallisen MCP-palvelimen, jossa on kielikohtaisia työkaluja ja resursseja
- Testata palvelinta ja selvittää yleisiä käyttöönotto-ongelmia

## MCP-ympäristön määrittäminen

Ennen kuin aloitat MCP:n käytön, on tärkeää valmistella kehitysympäristösi ja ymmärtää peruskulku. Tässä osiossa käydään läpi alkuvaiheen määritysvaiheet, jotta MCP:n käyttöönotto sujuu ongelmitta.

### Edellytykset

Ennen MCP-kehityksen aloittamista varmista, että käytössäsi on:

- **Kehitysympäristö**: Valitsemallesi kielelle (C#, Java, Python, TypeScript tai Rust)
- **IDE/Koodieditori**: Visual Studio, Visual Studio Code, IntelliJ, Eclipse, PyCharm tai mikä tahansa moderni koodieditori
- **Pakettienhallintaohjelmat**: NuGet, Maven/Gradle, pip, npm/yarn tai Cargo
- **API-avaimet**: Paikallinen palvelin ei tarvitse niitä. Tekoälypalvelua kutsuvat esimerkit
  saattavat vaatia avaimen; älä koskaan tallenna sitä lähdekoodinhallintaan.

## MCP-palvelimen perusrakenne

MCP-palvelin sisältää tavallisesti seuraavat osat:

- **Palvelimen määritys**: Määritä portti, todennus ja muut asetukset
- **Resurssit**: LLM:ien käytettävissä olevat tiedot ja konteksti
- **Työkalut**: Toiminnot, joita mallit voivat kutsua
- **Kehotteet**: Mallit tekstin luomiseen tai jäsentämiseen

Harjoituksessa luot palvelimen, rekisteröit työkalun ja käynnistät sen käsittelemään
pyyntöjä. TypeScript-esimerkissä rekisteröidään myös tervehdysresurssi
ja koodin tarkistuskehote.

### Miltä yksi pyyntö ja vastaus näyttävät

SDK muodostaa JSON-RPC-kääreen puolestasi, mutta se kannattaa tunnistaa,
kun luet lokeja tai Inspectorin jäljitystietoja. Tässä on `tools/call` pyyntö työkalulle, jonka
`add` rakennat, ja sitä seuraava tulos. Rakenne vastaa
kurssin [jaettua tiedonsiirron jäljitystä](../../../../03-GettingStarted/17-stateless-core/wire-transcript.json).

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

| Kenttä | Merkitys |
| --- | --- |
| `jsonrpc`, `id` | JSON-RPC 2.0 -kehystys. Vastaus toistaa pyynnön `id` tunnisteen, jotta asiakas voi yhdistää ne. Uudelleenyrityksessä käytetään uutta tunnistetta. `id`. |
| `method`, `params.name`, `params.arguments` | Toiminto: kutsu `add` työkalua näillä argumenteilla. |
| `_meta` › `protocolVersion` | Pakollinen jokaisessa pyynnössä. Palvelin vastaa `-32022` virheellä, jos se ei tue versiota. |
| `_meta` › `clientCapabilities` | Pakollinen jokaisessa pyynnössä, myös tyhjänä. Palvelimet EIVÄT SAA päätellä ominaisuuksia aiemmista pyynnöistä. |
| `_meta` › `clientInfo` | Valinnainen. Asiakkaiden PITÄISI lähettää se. Se ilmoitetaan itse eikä sitä varmenneta, joten palvelinten EI PITÄISI käyttää sitä tietoturvaa koskeviin päätöksiin. Tunnistetiedot välitetään siirtokerroksessa, esimerkiksi HTTP-otsakkeessa `Authorization` eikä tässä. |
| `result.resultType` | Pakollinen vuoden 2026-07-28 tuloksissa. `complete` tarkoittaa, että kyseessä on lopullinen vastaus. |
| `result.content` | Työkalun tuloste. Myös epäonnistunut työkalukutsu palauttaa tuloksen, jossa on `isError: true`. |
| `result._meta` › `serverInfo` | Valinnainen. Palvelinten PITÄISI lähettää se; se ilmoitetaan itse, kuten `clientInfo`. |

Ennen tätä pyyntöä ei ole `initialize` kättelyä eikä istuntotunnusta: jokainen
pyyntö sisältää oman versionsa ja ominaisuutensa. HTTP:n kautta samat arvot
peilataan myös `Mcp-Method`, `Mcp-Name`ja `MCP-Protocol-Version`
otsakkeisiin, joihin tutustut osiossa [HTTP-virtautus](../06-http-streaming/README.md).
Katso pyynnöissä käytettävien kenttien täydellinen luettelo kohdasta
[Yleiset kentät: `_meta`](https://modelcontextprotocol.io/specification/2026-07-28/basic#_meta).

## Testaus ja virheenkorjaus

Ennen kuin aloitat MCP-palvelimen testaamisen, on tärkeää ymmärtää käytettävissä olevat työkalut ja virheenkorjauksen parhaat käytännöt. Tehokas testaus varmistaa, että palvelin toimii odotetusti, ja auttaa tunnistamaan ja ratkaisemaan ongelmat nopeasti. Seuraavassa osiossa esitellään suositeltuja tapoja MCP-toteutuksen kelpoisuuden tarkistamiseen.

MCP tarjoaa työkaluja palvelinten testaamiseen ja virheenkorjaukseen:

- **Inspector-työkalu**, Tämän graafisen käyttöliittymän avulla voit muodostaa yhteyden palvelimeen sekä testata sen työkaluja, kehotteita ja resursseja.
- **curl**, Voit muodostaa yhteyden palvelimeen myös komentorivityökalulla, kuten curlilla, tai muilla asiakkailla, jotka pystyvät luomaan ja suorittamaan HTTP-komentoja.

### MCP Inspectorin käyttö

MCP Inspector [MCP Inspector](https://github.com/modelcontextprotocol/inspector) on visuaalinen testaustyökalu, jonka avulla voit:

1. **Selvittää palvelimen ominaisuudet**: Tunnistaa automaattisesti käytettävissä olevat resurssit, työkalut ja kehotteet
2. **Testata työkalujen suorittamista**: Kokeilla eri parametreja ja nähdä vastaukset reaaliajassa
3. **Tarkastella palvelimen metatietoja**: Tutkia palvelimen tietoja, skeemoja ja määrityksiä

```bash
# ex TypeScript, installing and running MCP Inspector
npx @modelcontextprotocol/inspector@2.18.0 node build/index.js
```

Suorita tämä kootusta [TypeScript-ratkaisusta](./solution/typescript/README.md).
Valitse Inspectorissa moderni protokollakausi, yhdistä sitten palvelimeen ja
luettele sen työkalut. Jos npm-rekisteristäsi ei löydy versiota 2.18.0, katso
aiheesta [Inspector-oppitunti](../13-mcp-inspector/README.md#installation) viralliseen julkaisuun perustuvan
vaihtoehdon ohjeet.

Tässä vanhassa Inspector 0.8.0:n kuvakaappauksessa näkyy yhdistetty stdio-palvelin:
vihreä **Yhdistetty** ilmaisin näkyy. Sen asettelu ja välilehdet eivät ole
viite Inspector 2.18.0:lle.

![Inspector 0.8.0, jossa näkyy yhdistetty stdio-palvelin ja vihreä Yhdistetty-ilmaisin.](../../../../translated_images/fi/connected.73d1e042c24075d3.webp)

## Yleisiä käyttöönotto-ongelmia ja ratkaisuja

| Ongelma | Mahdollinen ratkaisu |
|-------|-------------------|
| Yhteys evätty | Tarkista, että palvelin on käynnissä ja portti on oikea |
| Työkalun suoritusvirheet | Tarkista parametrien kelpoisuuden tarkistus ja virheenkäsittely |
| Todennuksen epäonnistuminen | Varmista API-avainten ja käyttöoikeuksien oikeellisuus |
| Skeeman kelpoisuuden tarkistusvirheet | Varmista, että parametrit vastaavat määritettyä skeemaa |
| Palvelin ei käynnisty | Tarkista porttiristiriidat ja puuttuvat riippuvuudet |
| CORS-virheet | Määritä asianmukaiset CORS-otsakkeet eri alkuperistä tuleville pyynnöille |
| Todennusongelmat | Varmista tunnuksen kelvollisuus ja käyttöoikeudet |

## Paikallinen kehitys

Paikallisessa kehityksessä asiakas voi käynnistää palvelimen aliprosessina ja
vaihtaa viestejä vakiosyötteen ja -tulosteen kautta (stdio).
[TypeScript-ratkaisussa](./solution/typescript/README.md) kerrotaan, miten se rakennetaan
ja suoritetaan. Se odottaa MCP-viestejä stdin-virrasta eikä avaa HTTP-porttia;
älä yritä yhdistää siihen selaimen URL-osoitteella.

## Ensimmäisen MCP-palvelimen rakentaminen

Olemme käsitelleet [peruskäsitteet](../../01-CoreConcepts/README.md) edellisessä oppitunnissa. Nyt on aika soveltaa opittua käytäntöön.

### Mitä palvelin voi tehdä

Ennen koodin kirjoittamista palautetaan mieleen, mitä palvelin voi tehdä:

MCP-palvelin voi esimerkiksi:

- Käyttää paikallisia tiedostoja ja tietokantoja
- Yhdistää etä-API-rajapintoihin
- Suorittaa laskutoimituksia
- Integroitua muihin työkaluihin ja palveluihin
- Tarjota käyttöliittymän vuorovaikutukseen

Nyt kun tiedämme, mitä palvelin voi tehdä, aloitetaan koodaaminen.

## Harjoitus: Palvelimen luominen

Valitse yksi kieli ja noudata sen osion ohjeita kussakin vaiheessa. Palvelimen luominen:

- Asenna MCP SDK.
- Luo projekti ja määritä projektin rakenne.
- Kirjoita palvelimen koodi.
- Testaa palvelin.

### -1- Luo projekti

#### TypeScript

Käytä versionhallintaan tallennettua [TypeScript-ratkaisua](solution/typescript/README.md)tai luo uusi ES-moduuliprojekti:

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

Luo Javaa varten Spring Boot -projekti:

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

Pura zip-tiedosto:

```bash
unzip calculator-server.zip -d calculator-server
cd calculator-server
```

Lisää seuraava täydellinen määritys tiedostoon *pom.xml* :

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

Versionhallintaan tallennetussa esimerkissä käytetään Spring Boot 4.1.2:ta, Spring AI 2.1.0:aa, MCP Java SDK
2.2.0:aa ja Java 25:tä. Snapshot- tai milestone-tietovarastoja ei tarvita.

Valitse itsenäinen moderni protokolla, jota palvellaan osoitteessa `/mcp`, tiedostossa
*src/main/resources/application.properties*. Älä luota siirtotavan
oletusarvoon tai korvaa sitä vanhalla istuntopohjaisella Streamable HTTP -tilalla:

```properties
spring.application.name=calculator-server
server.address=127.0.0.1

# Serve MCP over the Streamable HTTP transport at http://localhost:8080/mcp
spring.ai.mcp.server.name=calculator-server
spring.ai.mcp.server.version=1.0.0
spring.ai.mcp.server.protocol=MODERN
```

Kopioi paikallista HTTP-palvelinta varten versionhallintaan tallennettu
[`TransportSecurityConfig.java`](../../../../03-GettingStarted/01-first-server/solution/java/src/main/java/com/microsoft/mcp/sample/server/config/TransportSecurityConfig.java)
samaan pakettipolkuun projektissasi. Se tarkistaa Host- ja Origin-otsakkeet
loopback-yhteyksiä varten. Palvelin on paikallinen esimerkki, ei suojattu etä
käyttöönotto.

#### Rust

```sh
mkdir calculator-server
cd calculator-server
cargo init
```

### -2- Lisää riippuvuudet

Kun projekti on luotu, lisää seuraavaksi riippuvuudet:

#### TypeScript

Käytä Node.js 26.14.0 LTS -versiota. Asenna jaettu SDK, älä vanhaa monoliittista pakettia:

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

Ota ympäristö käyttöön macOS:ssä tai Linuxissa komennolla `source venv/bin/activate`
sen sijaan.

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

### -3- Luo projektitiedostot

#### TypeScript

Ratkaisupaketti [sisältää toistettavan lukitustiedoston ja koontiskriptit. Käytä sen](../../../../03-GettingStarted/01-first-server/solution/typescript/package.json) -komentoa, luo `tsconfig.json`-komennolla ja koosta komennolla `src/index.ts`. `npm run build`.

#### Python

Luo editorissasi tiedosto nimeltä *server.py* .

#### .NET

Asenna tarvittavat NuGet-paketit (tässä oppitunnissa käytetään .NET 10 SDK:ta):

```sh
dotnet add package ModelContextProtocol --version 2.4.1
dotnet add package Microsoft.Extensions.Hosting --version 10.0.15
```

#### Java

Java Spring Boot -projekteissa projektirakenne luodaan automaattisesti.

#### Rust

Rustissa *src/main.rs* tiedosto luodaan oletusarvoisesti, kun suoritat komennon `cargo init`. Avaa tiedosto ja poista oletuskoodi.

### -4- Kirjoita palvelimen koodi

#### TypeScript

Tuo moderni palvelin ja sen käynnistysosa. Sijoita rekisteröinnit tehdasfunktioon; käynnistysosa lisää etsinnän, pyyntökohtaiset metatiedot ja tiedonsiirron tuloskentät.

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

Luo Javassa palvelimen keskeiset osat. Muokkaa ensin sovelluksen pääluokkaa:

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

Luo laskinpalvelu *src/main/java/com/microsoft/mcp/sample/server/service/CalculatorService.java*:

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
<summary>Valinnaiset Java-diagnostiikkakomponentit</summary>

Nämä lisäykset eivät suojaa palvelinta
tuotantokäytössä; etäkäyttöönotto vaatii lisävalvontaa.

Luo käynnistysmääritys *src/main/java/com/microsoft/mcp/sample/server/config/StartupConfig.java*:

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

Luo terveystarkistin *src/main/java/com/microsoft/mcp/sample/server/controller/HealthController.java*:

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

Luo poikkeuskäsittelijä *src/main/java/com/microsoft/mcp/sample/server/exception/GlobalExceptionHandler.java*:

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

Luo mukautettu banneri *src/main/resources/banner.txt*:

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

Lisää seuraava koodi tiedoston *src/main.rs* alkuun. Tämä tuo MCP-palvelinta varten tarvittavat kirjastot ja moduulit käyttöön.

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

Laskinpalvelin on yksinkertainen: se pystyy laskemaan yhteen kaksi lukua. Luodaan tietorakenne laskinpyynnön kuvaamiseen.

```rust
#[derive(Debug, serde::Deserialize, schemars::JsonSchema)]
pub struct CalculatorRequest {
    pub a: f64,
    pub b: f64,
}
```

Luo seuraavaksi tietorakenne laskinpalvelinta varten. Tähän rakenteeseen tallennetaan työkalureititin, jota käytetään työkalujen rekisteröintiin.

```rust
#[derive(Debug, Clone)]
pub struct Calculator {
    tool_router: ToolRouter<Self>,
}
```

Nyt voimme toteuttaa `Calculator` rakenteen, joka luo palvelimesta uuden ilmentymän, sekä palvelinkäsittelijän, joka tarjoaa palvelimen tiedot.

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

Lopuksi meidän on toteutettava main-funktio, joka käynnistää palvelimen. Tämä funktio luo ilmentymän rakenteesta `Calculator` ja palvelee sen kautta vakiosyötteen/ja -tulosteen välityksellä.

```rust
#[tokio::main]
async fn main() -> Result<(), Box<dyn Error>> {
    let service = Calculator::new().serve(stdio()).await?;
    service.waiting().await?;
    Ok(())
}
```

Palvelin on nyt määritetty tarjoamaan perustiedot itsestään. Seuraavaksi lisäämme yhteenlaskun suorittavan työkalun.

### -5- Työkalun ja resurssin lisääminen

Lisää työkalu ja resurssi lisäämällä seuraava koodi:

#### TypeScript

Rekisteröi factoryn sisällä työkalu täydellisellä skeemalla ja resurssimallilla:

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

Työkalutulokset sisältävät `content`; resurssitulokset sisältävät `contents`. SDK lisää `resultType: "complete"` rajapinnan ulkorajalla.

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

Edellä olevassa koodissa olemme:

- Määrittäneet työkalun `add` joka ottaa parametreja `a` ja `b`, jotka molemmat ovat kokonaislukuja.
- Luoneet resurssin nimeltä `greeting` joka ottaa parametrin `name`.

#### .NET

Lisää tämä Program.cs-tiedostoosi:

```csharp
[McpServerToolType]
public static class CalculatorTool
{
    [McpServerTool, Description("Adds two numbers")]
    public static string Add(int a, int b) => $"Sum {a + b}";
}
```

#### Java

Työkalut luotiin jo edellisessä vaiheessa.

#### Rust

Lisää uusi työkalu `impl Calculator` lohkon sisään:

```rust
#[tool(description = "Adds a and b")]
async fn add(
    &self,
    Parameters(CalculatorRequest { a, b }): Parameters<CalculatorRequest>,
) -> String {
    (a + b).to_string()
}
```

### -6- Lopullinen koodi

Lisätään vielä viimeinen koodi, jota tarvitsemme palvelimen käynnistämiseen:

#### TypeScript

Tarjoa factory sen sijaan, että kytket vanhan yhteyden käsin. Viimeistele `src/index.ts`:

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

Luo Program.cs-tiedosto, jonka sisältö on seuraava:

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

Koko pääsovellusluokkasi pitäisi näyttää tältä:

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

Rust-palvelimen lopullisen koodin pitäisi näyttää tältä:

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

### -7- Palvelimen testaaminen

Käynnistä palvelin seuraavalla komennolla:

#### TypeScript

Käännä ohjelma ennen asiakkaan yhdistämistä:

```sh
npm run build
```

`npm start` odottaa JSON-RPC-pyyntöjä stdin-syötteestä. Asiakas tai Inspector käynnistää tämän prosessin yleensä itse.

#### Python

```sh
mcp run server.py
```

Palvelin odottaa asiakasta stdio-yhteyden kautta. Pysäytä se painamalla Ctrl+C ennen kuin käynnistät
Inspectorin, joka käynnistää oman palvelinprosessinsa.

#### .NET

Projektihakemistosta:

```sh
dotnet run
```

#### Java

```bash
./mvnw clean install -DskipTests
java -jar target/calculator-server-0.0.1-SNAPSHOT.jar
```

#### Rust

Suorita seuraavat komennot palvelimen muotoiluun ja käynnistämiseen:

```sh
cargo fmt
cargo run
```

### -8- Suorittaminen Inspectorilla

Inspector on kätevä työkalu, joka voi käynnistää palvelimesi ja jonka avulla voit käyttää sitä ja testata, että se toimii. Käynnistetään se:

> [!NOTE]
> se voi näyttää erilaiselta "command"-kentässä, sillä kentässä on tietylle suoritusympäristöllesi tarkoitettu palvelimen käynnistyskomento/

#### TypeScript

Suorita Inspector 2.18.0 siten, että moderni etsintä on käytössä:

```sh
npx @modelcontextprotocol/inspector@2.18.0 --cli node build/index.js --protocol-era modern --method tools/list
```

Valitse protokollan aikakaudeksi **modern** myös Inspectorin käyttöliittymässä. Asiakkaan on lukittava `2026-07-28`; SDK-asiakkaan oletusarvo on legacy.

#### Python

Käynnistä lukittu Inspector hakemistosta, jossa `server.py`sijaitsee:

```sh
npx @modelcontextprotocol/inspector@2.18.0 mcp run server.py
```

Jos käytät työkalua tai IDE:tä, jossa voit määrittää komennot ja argumentit komentosarjojen suorittamista varten, 
muista asettaa `python` kentässä `Command` ja `server.py` arvoksi `Arguments`. Näin varmistat, että komentosarja suoritetaan oikein.

#### .NET

Projektihakemistosta:

```sh
npx @modelcontextprotocol/inspector@2.18.0 dotnet run
```

#### Java

Varmista, että laskinpalvelin on käynnissä, ja käynnistä sitten Inspector:

```cmd
npx @modelcontextprotocol/inspector@2.18.0
```

Inspectorin verkkokäyttöliittymässä:

1. Valitse siirtotyypiksi "Streamable HTTP"
2. Aseta URL-osoitteeksi: `http://127.0.0.1:8080/mcp`
3. Napsauta "Connect"

Seuraavassa vanhemmassa Inspector 0.10.2:n kuvakaappauksessa näkyy työkalun tulos. Siinä
näkyy vanhentunut HTTP+SSE-siirtotapa, ei yllä kuvattua nykyistä Java-asetusta.

![Inspector 0.10.2 näyttää jakolaskun tuloksen vanhan HTTP+SSE-siirtotavan kautta.](../../../../translated_images/fi/tool.163d33e3ee307e20.webp)

Seuraavaksi käytä palvelinta.

Seuraavissa kahdessa kuvakaappauksessa näkyy Inspector 0.8.0 ja eri stdio-palvelin.
Ne havainnollistavat vain yhteyden tilaa, eivät Java-asetuksia tai
Inspectorin nykyistä asettelua.

![Inspector 0.8.0 näyttää katkaistun stdio-palvelinyhteyden ja Connect-painikkeen.](../../../../translated_images/fi/connect.141db0b2bd05f096.webp)

1. Yhdistä palvelimeen. Alla olevassa vanhemmassa kuvakaappauksessa näkyy vihreä
   **Yhdistetty** ilmaisin.

   ![Inspector 0.8.0 näyttää yhdistetyn stdio-palvelimen ja vihreän Yhdistetty-ilmaisimen.](../../../../translated_images/fi/connected.73d1e042c24075d3.webp)

1. Valitse **Työkalut**, listataksesi työkalut, valitse `add`ja täytä parametrien arvot.

   Alla oleva vanhempi stdio-kuvakaappaus havainnollistaa `add` tulosta:

   ![Inspector 0.8.0 näyttää yhteenlaskun syötteet 7 ja 9 sekä tuloksen 16.](../../../../translated_images/fi/ran-tool.a5a6ee878c1369ec.webp)

Onnittelut, loit ja käynnistit ensimmäisen palvelimesi!

#### Rust

Suorita Rust-palvelin MCP Inspector CLI:llä seuraavalla komennolla:

```sh
npx @modelcontextprotocol/inspector@2.18.0 --cli cargo run --protocol-era modern --method tools/call --tool-name add --tool-arg a=1 b=2
```

### Viralliset SDK:t

MCP tarjoaa viralliset SDK:t useille kielille:

- [C# SDK](https://github.com/modelcontextprotocol/csharp-sdk) – ylläpidetään yhteistyössä Microsoftin kanssa
- [Java SDK](https://github.com/modelcontextprotocol/java-sdk) – ylläpidetään yhteistyössä Spring AI:n kanssa
- [TypeScript SDK](https://github.com/modelcontextprotocol/typescript-sdk) – virallinen TypeScript-toteutus
- [Python SDK](https://github.com/modelcontextprotocol/python-sdk) – virallinen Python-toteutus
- [Kotlin SDK](https://github.com/modelcontextprotocol/kotlin-sdk) – virallinen Kotlin-toteutus
- [Swift SDK](https://github.com/modelcontextprotocol/swift-sdk) – ylläpidetään yhteistyössä Loopwork AI:n kanssa
- [Rust SDK](https://github.com/modelcontextprotocol/rust-sdk) – virallinen Rust-toteutus

## Keskeiset asiat

- MCP-kehitysympäristön käyttöönotto on suoraviivaista kielikohtaisten SDK:iden avulla
- MCP-palvelinten rakentamiseen kuuluu työkalujen luominen ja rekisteröinti selkeillä skeemoilla
- Testaus ja virheenkorjaus ovat olennaisia luotettavien MCP-toteutusten kannalta

## Testaa ymmärrystäsi

Mitä tapahtuu, kun asiakas kutsuu palvelimen työkalua? Palvelin suorittaa työkalun
käsittelijän ja palauttaa sen tuloksen asiakkaalle. Turvallisen käsittelijän on validoitava
syötteensä.

## Esimerkit

- [Java-laskin](../samples/java/calculator/README.md)
- [.NET-laskin](../../../../03-GettingStarted/samples/csharp)
- [JavaScript-laskin](../samples/javascript/README.md)
- [TypeScript-laskin](../samples/typescript/README.md)
- [Python-laskin](../../../../03-GettingStarted/samples/python)
- [Rust-laskin](../../../../03-GettingStarted/samples/rust)

## Tehtävä

Luo yksinkertainen MCP-palvelin, jossa on valitsemasi työkalu:

1. Toteuta työkalu haluamallasi kielellä (.NET, Java, Python, TypeScript tai Rust).
2. Määritä syöteparametrit ja palautusarvot.
3. Suorita Inspector-työkalu ja varmista, että palvelin toimii tarkoitetusti.
4. Testaa toteutusta erilaisilla syötteillä.

## Ratkaisu

[Ratkaisu](./solution/README.md)

## Lisäresurssit

- [Rakenna agentteja Azureen Model Context Protocolin avulla](https://learn.microsoft.com/azure/developer/ai/intro-agents-mcp)

## Mitä seuraavaksi

Seuraavaksi: [MCP-asiakkaiden käytön aloittaminen](../02-client/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vastuuvapauslauseke**:
Tämä asiakirja on käännetty käyttämällä tekoälypohjaista käännöspalvelua [Co-op Translator](https://github.com/Azure/co-op-translator). Vaikka pyrimme tarkkuuteen, otathan huomioon, että automaattiset käännökset saattavat sisältää virheitä tai epätarkkuuksia. Alkuperäinen asiakirja sen alkuperäiskielellä on virallinen lähde. Tärkeissä asioissa suositellaan ammattimaista ihmiskäännöstä. Emme ole vastuussa tämän käännöksen käytöstä aiheutuvista väärinymmärryksistä tai tulkinnoista.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->