# Asiakkaan luominen

Tämä oppitunti perustuu [MCP-määrityksen versioon 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Taso:** Aloittelija. **Arvioitu kesto:** 45–90 minuuttia, käyttöönottoaika pois lukien.
**Esitietovaatimus:** [Ensimmäinen palvelimesi](../01-first-server/README.md).

**Oppimispolku:** [Edellinen: Ensimmäinen palvelin](../01-first-server/README.md) |
[Seuraava: LLM:ää käyttävä asiakas](../03-llm-client/README.md).

Asiakkaat ovat mukautettuja sovelluksia tai skriptejä, jotka kommunikoivat suoraan MCP-palvelimen kanssa pyytääkseen resursseja, työkaluja ja kehotteita. Toisin kuin tarkastustyökalu, joka tarjoaa graafisen käyttöliittymän palvelimen kanssa vuorovaikutukseen, oman asiakkaan kirjoittaminen mahdollistaa ohjelmallisen ja automatisoidun vuorovaikutuksen. Näin kehittäjät voivat integroida MCP-ominaisuuksia omiin työnkulkuihinsa, automatisoida tehtäviä ja rakentaa omiin tarpeisiinsa sopivia mukautettuja ratkaisuja.

## Yleiskatsaus

Tässä oppitunnissa esitellään asiakkaiden käsite Model Context Protocolin (MCP:n) ekosysteemissä. Opit kirjoittamaan oman asiakkaan ja yhdistämään sen MCP-palvelimeen.

## Oppimistavoitteet

Oppitunnin lopuksi osaat:

- Ymmärtää, mitä asiakas voi tehdä.
- Kirjoittaa oman asiakkaan.
- Yhdistää asiakkaan MCP-palvelimeen ja testata sitä varmistaaksesi, että palvelin toimii odotetusti.

## Mitä asiakkaan kirjoittaminen edellyttää?

Asiakkaan kirjoittaminen edellyttää seuraavia vaiheita:

- **Tuo oikeat kirjastot**. Käytät samaa kirjastoa kuin aiemmin, mutta eri rakenteita.
- **Luo asiakasolio**. Tämä edellyttää asiakasolion luomista ja sen yhdistämistä valittuun siirtotapaan.
- **Päätä, mitä resursseja luetellaan**. MCP-palvelimessasi on resursseja, työkaluja ja kehotteita. Sinun on päätettävä, mitkä niistä luetellaan.
- **Integroi asiakas isäntäsovellukseen**. Kun tiedät palvelimen ominaisuudet, sinun on integroitava ne isäntäsovellukseesi, jotta käyttäjän kirjoittaessa kehotteen tai muun komennon vastaava palvelimen ominaisuus otetaan käyttöön.

Kun nyt ymmärrämme pääpiirteissään, mitä aiomme tehdä, katsotaan seuraavaksi esimerkkiä.

### Mikä pyyntö tulee ensin?

Määrityksessä `2026-07-28` ei ole `initialize` kättelyä eikä vaadittua ensimmäistä kutsua.
Jokainen pyyntö sisältää protokollaversion ja asiakkaan ominaisuudet kentässä `_meta`,
joten molemmat seuraavista ovat kelvollisia ensimmäisiä pyyntöjä:

| Ensimmäinen pyyntö | Milloin asiakas valitsee sen | Mitä palvelin palauttaa |
| --- | --- | --- |
| `server/discover` | Se haluaa tietää tuetut versiot ja palvelimen ominaisuudet ennen kuin tekee mitään muuta. | `supportedVersions`, ominaisuudet ja palvelimen tiedot. |
| `tools/list` (tai mikä tahansa muu tavallinen pyyntö) | Se tietää jo, mitä versiota se haluaa käyttää. | Tavallinen tulos tai `-32022` tuetut versiot, jos versio on virheellinen. |

Palvelinten TÄYTYY toteuttaa `server/discover`; asiakkaat VOIVAT kutsua sitä. Useat
alla olevista esimerkeistä tekevät ensin selvityspyynnön; se on näiden asiakkaiden valinta, ei
protokollan sääntö. Vaihe `first-request-without-discovery` kohdan
[3.17 johtotapahtumien jäljennöksessä](../../../../03-GettingStarted/17-stateless-core/wire-transcript.json) osoittaa, että
toinen järjestys toimii oikeaa palvelinta vasten.

Jos haluat harjoitella paikallisen koodin ja prosessioikeuksien kanssa, kokeile
[Pythonin stdio-koodihakuharjoitusta](./solution/python/code-lookup/README.md).
Se käyttää väliaikaista repositoriota eikä vaadi mallia tai pilvitiliä.

### Esimerkkiasiakas

Katsotaanpa tätä esimerkkiasiakasta:

### TypeScript

Tämä kokonainen asiakas suoritetaan komennolla `solution/typescript` komennon `npm ci` jälkeen ja `npm run build`:

```typescript
import { Client } from "@modelcontextprotocol/client";
import { StdioClientTransport } from "@modelcontextprotocol/client/stdio";

const transport = new StdioClientTransport({
  command: "node",
  args: ["./build/index.js"]
});

const client = new Client(
  {
    name: "example-client",
    version: "1.0.0"
  },
  { versionNegotiation: { mode: { pin: "2026-07-28" } } }
);

await client.connect(transport);

// List prompts
const prompts = await client.listPrompts();

// Get a prompt
const prompt = await client.getPrompt({
  name: "review-code",
  arguments: {
    code: "console.log(\"hello\");"
  }
});

console.log("Prompt: ", prompt.messages[0].content);

// List resources
const resources = await client.listResources();
for(let resource in resources.resources) {
  console.log("Resource: ", resource);
}

// List resource templates
const templates = await client.listResourceTemplates();
for(let template of templates.resourceTemplates) {
  console.log("Resource template: ", template.name);
}

// Read a resource
const resource = await client.readResource({
  uri: "greeting://hello"
});
const content = resource.contents[0];
console.log("Resource: ", "text" in content ? content.text : content.blob);

// Call a tool
const result = await client.callTool({
  name: "add",
  arguments: {
    a: 1,
    b: 8
  }
});

console.log("Tool result: ", result);

await client.close();
```

versionhallintaan tallennetun asiakkaan `for...in` silmukka tulostaa resurssien hakemistoja, ei resurssien
nimiä. Se ei tulosta resurssihakemistoja, jos palvelin ei luettele konkreettisia
resursseja; mallit luetellaan erikseen.

## Harjoitus: Asiakkaan kirjoittaminen

Kuten edellä sanottiin, käydään koodi rauhassa läpi ja koodaa ihmeessä mukana, jos haluat.
Valitse yksi kieli. Seuraavat koodikatkelmat täydentävät toisiaan. Pythonissa
sijoita luettelo- ja kutsukatkelmat yhdistettyyn `async with`
lohkoon ennen sen päättymistä. Linkitetyissä ratkaisuissa on kokonaiset tiedostot.

### -1- Kirjastojen tuominen

Tuo asiakas- ja siirtokirjastot. Käytettäessä **stdioa**, asiakas käynnistää
paikallisen palvelimen ja vaihtaa viestejä sen vakiosyöte- ja vakiotulostevirtojen kautta.
Erillään isännöityä palvelinta varten katso
[Streamable HTTP](../06-http-streaming/README.md). Vanhempi HTTP+SSE
-siirtotapa on vanhentunut; älä käytä sitä uusissa toteutuksissa.

#### TypeScript

```typescript
import { Client } from "@modelcontextprotocol/client";
import { StdioClientTransport } from "@modelcontextprotocol/client/stdio";
```

#### Python

```python
from mcp import Client, StdioServerParameters
```

#### .NET

```csharp
using Microsoft.Extensions.Configuration;
using Microsoft.Extensions.Hosting;
using ModelContextProtocol.Client;
using ModelContextProtocol.Protocol;
```

#### Java

Javalla luot asiakkaan, joka yhdistää edellisen harjoituksen MCP-palvelimeen. Käytä samaa Java Spring Boot -projektirakennetta kuin oppaassa [MCP-palvelimen käytön aloittaminen](../../../../03-GettingStarted/01-first-server/solution/java), luo uusi Java-luokka nimeltä `SDKClient` kansioon `src/main/java/com/microsoft/mcp/sample/client/` ja lisää seuraavat tuonnit:

```java
import java.util.Map;
import io.modelcontextprotocol.modern.client.McpClient;
import io.modelcontextprotocol.modern.client.transport.HttpClientMcpTransport;
import io.modelcontextprotocol.modern.client.transport.McpClientTransport;
import io.modelcontextprotocol.modern.McpSchema.CallToolResult;
import io.modelcontextprotocol.modern.McpSchema.ListToolsResult;
```

#### Rust

Sinun on lisättävä seuraavat riippuvuudet tiedostoon `Cargo.toml` .

```toml
[package]
name = "calculator-client"
version = "0.1.0"
edition = "2024"

[dependencies]
rmcp = { version = "3.12.1", features = ["client", "transport-child-process"] }
serde_json = "1.0.141"
tokio = { version = "1.46.1", features = ["rt-multi-thread"] }
```

Sen jälkeen voit tuoda tarvittavat kirjastot asiakaskoodiisi.

```rust
use rmcp::{
    RmcpError,
    model::{CallToolRequestParams, ClientConfig, ProtocolVersion},
    service::{ClientLifecycleMode, ClientServiceExt},
    transport::{ConfigureCommandExt, TokioChildProcess},
};
use tokio::process::Command;
```

Siirrytään seuraavaksi olion luomiseen.

### -2- Asiakkaan ja siirtotavan luominen

Meidän on luotava siirtotavan ja asiakkaan instanssit:

#### TypeScript

Kiinnitä versio nimenomaisesti. `connect()` suorittaa `server/discover`; jos palvelin ei tarjoa tätä versiota, suoritus epäonnistuu hiljaisen alemman version käytön sijaan.

```typescript
const transport = new StdioClientTransport({
  command: "node",
  args: ["./build/index.js"]
});

const client = new Client(
  {
    name: "example-client",
    version: "1.0.0"
  },
  { versionNegotiation: { mode: { pin: "2026-07-28" } } }
);

await client.connect(transport);
```

#### Python

```python
from mcp.types import DiscoverResult
import asyncio
from pathlib import Path
import sys
from mcp import Client, StdioServerParameters

async def main() -> None:
    parameters = StdioServerParameters(
        command=sys.executable, args=[str(Path(__file__).with_name("server.py"))],
    )
    async with Client(parameters, mode="2026-07-28") as client:
        discovery = DiscoverResult.model_validate(await client.session.send_discover("2026-07-28"))
        client.session.adopt(discovery)
        print(discovery.supported_versions)

if __name__ == "__main__":
    asyncio.run(main())
```

Tässä esimerkissä `StdioServerParameters` määrittää palvelinprosessin.
`main` yhdistää asiakkaan, lähettää selvityspyynnön, vahvistaa vastauksen
ja ottaa käyttöön palvelimen ilmoittamat ominaisuudet. Sisääntulokohta suoritetaan `main`
komennolla `asyncio.run`.

#### .NET

```csharp
using Microsoft.Extensions.Configuration;
using Microsoft.Extensions.Hosting;
using ModelContextProtocol.Client;
using ModelContextProtocol.Protocol;

var builder = Host.CreateApplicationBuilder(args);

builder.Configuration
    .AddEnvironmentVariables()
    .AddUserSecrets<Program>();

var clientTransport = new StdioClientTransport(new()
{
    Name = "Demo Server",
    Command = Environment.GetEnvironmentVariable("DOTNET_HOST_PATH") ?? "dotnet",
    Arguments = [Path.GetFullPath(Path.Combine(AppContext.BaseDirectory,
        "../../../../server/bin/Debug/net10.0/server.dll"))],
    InheritEnvironmentVariables = false,
    EnvironmentVariables = new Dictionary<string, string?>
    {
        ["DOTNET_ROOT"] = Environment.GetEnvironmentVariable("DOTNET_ROOT")
    },
});

await using var mcpClient = await McpClient.CreateAsync(clientTransport,
    new McpClientOptions { ProtocolVersion = "2026-07-28" });
```

Edellä olevassa koodissa olemme:

- Tuoneet tarvittavat kirjastot.
- Luoneet stdio-siirtotavan ja asiakasolion `mcpClient`. Jälkimmäisen avulla luettelemme ja kutsumme MCP-palvelimen ominaisuuksia.

Argumentti osoittaa käännettyyn palvelin-DLL-tiedostoon. Rakenna rinnakkainen
[palvelinprojekti](./solution/server/README.md) ennen tämän asiakkaan suorittamista.

#### Java

```java
public class SDKClient {
    
    public static void main(String[] args) {
        var transport = HttpClientMcpTransport.builder("http://127.0.0.1:8080/mcp").build();
        new SDKClient(transport).run();
    }
    
    private final McpClientTransport transport;

    public SDKClient(McpClientTransport transport) {
        this.transport = transport;
    }

    public void run() {
        var client = McpClient.sync(this.transport).build();
        System.out.println("Server = " + client.discover());
        
        // Your client logic goes here
    }
}
```

Edellä olevassa koodissa olemme:

- Luoneet päämetodin, joka määrittää Streamable HTTP -siirtotavan osoittamaan kohteeseen `http://localhost:8080`; se käyttää palvelimen MCP-oletuspäätepistettä, `/mcp`.
- Luoneet asiakasluokan, joka ottaa siirtotavan konstruktoriparametrina.
- Luoneet synkronisen asiakkaan virallisen SDK:n `io.modelcontextprotocol.modern` paketista ja selvittäneet `2026-07-28`.
- Käytä `HttpClientMcpTransport` pyyntökohtaisessa Streamable HTTP -yhteydessä ilman vanhaa alustusta tai protokollaistuntoja.

#### Rust

Versionhallintaan tallennettu Rust-asiakas käynnistää palvelimen kohteesta `03-GettingStarted/01-first-server/solution/rust`. Se käyttää selvitystä, ja sen ainoa ensisijainen versio on `2026-07-28` .

```rust
async fn main() -> Result<(), Box<dyn std::error::Error>> {
    let server_dir = std::path::Path::new(env!("CARGO_MANIFEST_DIR"))
        .join("../../../01-first-server/solution/rust");

    let client = ClientConfig::default()
        .with_protocol_version(ProtocolVersion::V_2026_07_28)
        .serve_with_lifecycle(
            TokioChildProcess::new(Command::new("cargo").configure(|cmd| {
                cmd.args(["run", "--quiet", "--locked"])
                    .current_dir(server_dir);
            }))
            .map_err(RmcpError::transport_creation::<TokioChildProcess>)?,
            ClientLifecycleMode::Discover {
                preferred_versions: vec![ProtocolVersion::V_2026_07_28],
            },
        )
        .await?;

    // Discovery has completed; later requests carry their own protocol context.

    // TODO: List tools

    // TODO: Call add tool with arguments = {"a": 3, "b": 2}

    client.cancel().await?;
    Ok(())
}
```

### -3- Palvelimen ominaisuuksien luettelointi

Nyt meillä on asiakas, joka voi yhdistää palvelimeen, kun ohjelma suoritetaan. Se ei kuitenkaan vielä luettele sen ominaisuuksia, joten tehdään se seuraavaksi:

#### TypeScript

Tarkastele palvelimen ilmoittamia ominaisuuksia:

```typescript
const tools = await client.listTools();
const resources = await client.listResources();
const templates = await client.listResourceTemplates();
const prompts = await client.listPrompts();
```

#### Python

```python
# Inside the connected Client block:
resources = await client.list_resources()
print([str(resource.uri) for resource in resources.resources])
tools = await client.list_tools()
print([tool.name for tool in tools.tools])
templates = await client.list_resource_templates()
print([template.uri_template for template in templates.resource_templates])
```

Tässä luettelemme saatavilla olevat resurssit `list_resources()` ja työkalut `list_tools` ja tulostamme ne.

#### .NET

```csharp
Console.WriteLine("Listing tools");
var tools = await mcpClient.ListToolsAsync();
foreach (var tool in tools)
{
    Console.WriteLine($"Connected to server with tools: {tool.Name}");
}
```

Yllä on esimerkki siitä, miten voimme luetella palvelimen työkalut. Tulostamme sitten kunkin työkalun nimen.

#### Java

```java
// List and demonstrate tools
ListToolsResult toolsList = client.tools().list();
System.out.println("Available Tools = " + toolsList);
```

Edellä olevassa koodissa olemme:

- Kutsuneet `client.tools().list()` palvelimen työkalujen hakemiseksi.
- Saaneet `ListToolsResult` -olion, joka sisältää kaikkien työkalujen tiedot, myös niiden nimet, kuvaukset ja syöteskeemat.

Protokolla ei enää määritä toimintoa `ping`. Kun haluat tarkistaa tuen versioille tai ominaisuuksille, kutsu `server/discover`.

Hienoa, nyt olemme koonneet kaikki ominaisuudet. Seuraavaksi kysymys kuuluu, milloin niitä käytetään. Tämä asiakas on melko yksinkertainen: ominaisuudet on kutsuttava nimenomaisesti silloin, kun haluamme käyttää niitä. Seuraavassa luvussa luomme kehittyneemmän asiakkaan, jolla on käytössään oma suuri kielimalli eli LLM. Katsotaan kuitenkin ensin, miten voimme kutsua palvelimen ominaisuuksia:

#### Rust

-funktiossa lue asiakkaan yhdistämisen jälkeen palvelimen tiedot ja luettele sen ominaisuuksia. Erillistä `main` kättelyä ei ole; jokainen pyyntö sisältää omat protokollatietonsa. `initialize` -4- Ominaisuuksien kutsuminen

```rust
let server_info = client.peer_info();
println!("Server info: {:?}", server_info);

// List tools
let tools = client.list_tools(Default::default()).await?;
println!("Available tools: {:?}", tools);
```

### Ominaisuuksien kutsumista varten meidän on varmistettava, että määritämme oikeat argumentit ja joissakin tapauksissa kutsuttavan ominaisuuden nimen.

TypeScript

#### Lue tervehdys, hae tarkistuskehote ja kutsu yhteenlaskua:

Python

```typescript
const resource = await client.readResource({ uri: "greeting://Ada" });
const prompt = await client.getPrompt({ name: "review-code", arguments: { code: "const x = 1;" } });
const result = await client.callTool({ name: "add", arguments: { a: 1, b: 8 } });
console.log(resource.contents, prompt.messages, result.content);
await client.close();
```

#### Edellä olevassa koodissa olemme:

```python
from mcp.types import TextResourceContents

resource = await client.read_resource("greeting://World")
for content in resource.contents:
    if isinstance(content, TextResourceContents):
        print(content.text)
result = await client.call_tool("add", {"a": 1, "b": 7})
if result.is_error:
    raise RuntimeError(str(result.content))
print(result.structured_content)
```

Kutsuneet resurssia nimeltä

- komennolla `greeting` Kutsuneet työkalua nimeltä `read_resource`.
- komennolla `add` .NET `call_tool`.

#### Lisätään koodia työkalun kutsumiseen:

1. Tuloksen tulostamiseen tarvitaan seuraava koodi:

  ```csharp
  var result = await mcpClient.CallToolAsync(
      "add",
      new Dictionary<string, object?>() { ["a"] = 1, ["b"] = 3  },
      cancellationToken:CancellationToken.None);
  ```

1. Java

  ```csharp
  Console.WriteLine("Result: " + ((TextContentBlock)result.Content[0]).Text);
  // Result: Sum 4
  ```

#### Edellä olevassa koodissa olemme:

```java
// Call various calculator tools
CallToolResult resultAdd = client.tool("add").arguments(Map.of("a", 5.0, "b", 3.0)).call();
System.out.println("Add Result = " + resultAdd);

CallToolResult resultSubtract = client.tool("subtract").arguments(Map.of("a", 10.0, "b", 4.0)).call();
System.out.println("Subtract Result = " + resultSubtract);

CallToolResult resultMultiply = client.tool("multiply").arguments(Map.of("a", 6.0, "b", 7.0)).call();
System.out.println("Multiply Result = " + resultMultiply);

CallToolResult resultDivide = client.tool("divide").arguments(Map.of("a", 20.0, "b", 4.0)).call();
System.out.println("Divide Result = " + resultDivide);

CallToolResult resultHelp = client.tool("help").arguments(Map.of()).call();
System.out.println("Help = " + resultHelp);
```

Kutsuneet laskintyökaluja nykyaikaisen SDK:n

- rakentajalla. `client.tool(...).arguments(...).call()` Jokaisessa työkalukutsussa määritetään työkalun nimi ja sen tarvitsema
- argumenttien `Map` joukko.
- Palvelimen työkalut odottavat tiettyjä parametrien nimiä (kuten ”a” ja ”b” matemaattisissa operaatioissa).
- Tulokset palautetaan `CallToolResult` -olioina, jotka sisältävät palvelimen vastauksen.

#### Rust

```rust
// Call add tool with arguments = {"a": 3, "b": 2}
let a = 3;
let b = 2;
let tool_result = client
    .call_tool(
        CallToolRequestParams::new("add").with_arguments(
            serde_json::json!({ "a": a, "b": b })
                .as_object()
                .cloned()
                .unwrap_or_default(),
        ),
    )
    .await?;
println!("Result of {:?} + {:?}: {:?}", a, b, tool_result);
```

### -5- Asiakkaan suorittaminen

Suorita asiakas kirjoittamalla terminaaliin seuraava komento:

#### TypeScript

Suorita komento `solution/typescript`:

```sh
npm ci
npm run build
npm run client
```

Asiakas käynnistää rinnakkaisen `build/index.js` palvelimen, joten erillistä palvelinterminaalia ei tarvita.

#### Python

Suorita komento `solution/python`ja noudata sen
[asennusohjeita](./solution/python/README.md), suorita sitten:

```sh
python client.py
```

#### .NET

Rakenna rinnakkainen [palvelinprojekti](./solution/server/README.md)ja suorita sitten komento
asiakkaan kohteesta `solution/dotnet`:

```sh
dotnet run
```

#### Java

Varmista ensin, että MCP-palvelimesi on käynnissä osoitteessa `http://localhost:8080`. Suorita sitten asiakas:

```bash
# Build you project
./mvnw clean compile

# Run the client
./mvnw exec:java -Dexec.mainClass="com.microsoft.mcp.sample.client.SDKClient"
```

Vaihtoehtoisesti voit suorittaa ratkaisukansiossa olevan koko asiakasprojektin `03-GettingStarted\02-client\solution\java`:

```bash
# Navigate to the solution directory
cd 03-GettingStarted/02-client/solution/java

# Build and run the JAR
./mvnw clean package
java -jar target/calculator-client-0.0.1-SNAPSHOT.jar
```

#### Rust

Suorita komento `solution/rust`ja noudata
[Rustin asennusopasta](./solution/rust/README.md), suorita sitten:

```bash
cargo fmt
cargo run
```

## Tehtävä

Tässä tehtävässä sovellat oppimaasi asiakkaan luomisesta ja teet oman asiakkaan.

Voit käyttää tätä palvelinta, johon sinun tulee ottaa yhteys asiakaskoodistasi. Katso, pystytkö lisäämään palvelimeen ominaisuuksia, jotta siitä tulee kiinnostavampi.

### TypeScript

Käytä tehtävässä tätä nykyistä palvelinta. Lisää toinen työkalu ja laajenna sitten kiinnitettyä asiakasta kutsumaan sitä:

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

### Python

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


# Add a dynamic greeting resource
@mcp.resource("greeting://{name}")
def get_greeting(name: str) -> str:
    """Get a personalized greeting"""
    return f"Hello, {name}!"


if __name__ == "__main__":
    mcp.run()
```

### .NET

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

Katso virallisista esimerkeistä, miten lisätään [kehotteita](https://github.com/modelcontextprotocol/csharp-sdk/tree/main/samples/EverythingServer.Core/Prompts) ja [resursseja](https://github.com/modelcontextprotocol/csharp-sdk/tree/main/samples/EverythingServer.Core/Resources).

Katso myös tästä linkistä, miten kutsutaan [kehotteita ja resursseja](https://github.com/modelcontextprotocol/csharp-sdk/tree/main/src/ModelContextProtocol.Core/Client).

### Rust

-osiossa [edellisessä](../../../../03-GettingStarted/01-first-server)opit luomaan yksinkertaisen MCP-palvelimen Rustilla. Voit jatkaa sen kehittämistä tai katsoa tästä linkistä lisää Rust-pohjaisia MCP-palvelinesimerkkejä: [MCP-palvelinesimerkkejä](https://github.com/modelcontextprotocol/rust-sdk/tree/main/examples/servers)

## Ratkaisu

-kansiossa **on kielikohtaisia asiakkaita. Osa käynnistää** paikallisen palvelimen, kun taas Java-asiakas yhdistää erikseen käynnissä olevaan palvelimeen.
Ominaisuudet ja käyttöönotto vaihtelevat; noudata oman kielesi README-tiedoston ohjeita.
📁 Ratkaisun rakenne

### Valitse kieli

ratkaisujen hakemistosta [. Kukin ratkaisu](./solution/README.md)sisältää omat projektitiedostonsa ja käyttöönottamisen oppaan.
Hakemisto `solution/server` sisältää lisäksi .NET-palvelimen.
🚀 Mitä kukin ratkaisu sisältää

### Jokaiseen kielikohtaiseen ratkaisuun kuuluu projekti tai skripti sekä README-tiedosto,

jossa on käyttöönotto- ja suoritusohjeet.
📖 Ratkaisujen käyttäminen

### Noudata valitsemasi kielen README-tiedoston ohjeita riippuvuuksien asentamiseen sekä rakentamiseen ja suorittamiseen

asiakasohjelma.
TypeScript-esimerkin tuloste **sisältää kehoteolion ja tervehdyksen** .
mallipohjan, resurssitekstin ja työkalun tuloksen. Esimerkiksi:

```text
Prompt:  { type: 'text', text: 'Please review this code:\n\nconsole.log("hello");' }
Resource template:  greeting
Resource:  Hello, hello!
Tool result:  { _meta: ..., content: [ { type: 'text', text: '9' } ] }
```

Katso täydelliset ohjeet ja vaiheittaiset neuvot täältä: **[📖 Ratkaisun dokumentaatio](./solution/README.md)**

## 🎯 Täydelliset esimerkit

Nämä itsenäiset esimerkit havainnollistavat erilaisia asiakastoimintoja. Ne eivät
kaikki toteuta samoja ominaisuuksia tai käytä samaa siirtotapaa.

### Saatavilla olevat täydelliset esimerkit

| Kieli | Tiedosto | Kuvaus |
|----------|------|-------------|
| **Java** | [`client_example_java.java`](../../../../03-GettingStarted/02-client/client_example_java.java) | Java-asiakas, joka käyttää Streamable HTTP:tä |
| **C#** | [`client_example_csharp.cs`](../../../../03-GettingStarted/02-client/client_example_csharp.cs) | Täydellinen C# -asiakas, joka käyttää stdio-siirtotapaa ja käynnistää palvelimen automaattisesti |
| **TypeScript** | [`client_example_typescript.ts`](../../../../03-GettingStarted/02-client/client_example_typescript.ts) | TypeScript-asiakas, joka havainnollistaa työkaluja, resurssia ja kehotetta |
| **Python** | [`client_example_python.py`](../../../../03-GettingStarted/02-client/client_example_python.py) | Asynkroninen Python-asiakas, joka käy sivutusosoittimet läpi ja luettelee kaikki käytettävissä olevat työkalut |
| **Rust** | [`solution/rust/README.md`](./solution/rust/README.md) | Ajantasainen Rust-asiakas, joka käyttää Tokiota asynkronisiin toimintoihin |

**Mikä korvasi tämän:** Päällekkäinen Rust-luettelo poistettiin, koska siinä käytettiin
vanhentunutta elinkaarimallia ja olematonta rinnakkaisen palvelimen polkua. Käytä ajettavaa
[Rust-ratkaisua](./solution/rust/README.md), joka valitsee nykyaikaisen etsintätavan.
Katso [muutosloki 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28/changelog)
poistetusta kättelystä.

### Näin pääset alkuun täydellisten esimerkkien kanssa

1. **Valitse haluamasi kieli** yllä olevasta taulukosta
2. **Tutustu esimerkkitiedostoon kokonaisuudessaan** ymmärtääksesi koko toteutuksen
3. **Suorita esimerkki** komennolla [`complete_examples.md`](./complete_examples.md)
   tai Rust-ratkaisuoppaan ohjeiden mukaan
4. **Muokkaa ja laajenna** esimerkkiä omaan käyttötarkoitukseesi

Katso tarkemmat ohjeet näiden esimerkkien suorittamiseen ja mukauttamiseen täältä: **[📖 Täydellisten esimerkkien dokumentaatio](./complete_examples.md)**

### 💡 Ratkaisu vai täydelliset esimerkit

| **Ratkaisukansio** | **Täydelliset esimerkit** |
|--------------------|--------------------- |
| Koko projektin rakenne ja koontitiedostot | Yhden tiedoston toteutukset |
| Valmiina suoritettavaksi riippuvuuksineen | Rajatut koodiesimerkit |
| Kielikohtainen projekti | Opetuskäyttöön tarkoitettu lähdemateriaali |
| Kielikohtaiset työkalut | Kielten välinen vertailu |

Molemmat lähestymistavat ovat hyödyllisiä – käytä **ratkaisukansiota** kokonaisten projektien kanssa ja **täydellisiä esimerkkejä** oppimiseen ja hakuteoksena.

## Tärkeimmät opit

Tämän luvun tärkeimmät asiakkaita koskevat opit ovat seuraavat:

- Niitä voidaan käyttää sekä palvelimen ominaisuuksien etsimiseen että niiden kutsumiseen.
- Asiakas voi käynnistää palvelimen samalla kun se käynnistyy itse ((kuten tässä luvussa)) mutta asiakkaat voivat myös muodostaa yhteyden käynnissä oleviin palvelimiin.
- Se on hyvä tapa kokeilla palvelimen ominaisuuksia muiden vaihtoehtojen, kuten edellisessä luvussa esitellyn Inspectorin, rinnalla.

## Testaa ymmärrystäsi

Miksi työkalut luetellaan ennen yhden kutsumista? Luettelo kertoo asiakkaalle, mitkä työkalut ovat
käytettävissä ja mitä syötettä kukin työkalu odottaa.

## Lisäresurssit

- [Asiakkaiden rakentaminen MCP:ssä](https://modelcontextprotocol.io/quickstart/client)

## Esimerkit

- [Java-laskin](../samples/java/calculator/README.md)
- [.NET-laskin](../../../../03-GettingStarted/samples/csharp)
- [JavaScript-laskin](../samples/javascript/README.md)
- [TypeScript-laskin](../samples/typescript/README.md)
- [Python-laskin](../../../../03-GettingStarted/samples/python)
- [Rust-laskin](../../../../03-GettingStarted/samples/rust)

## Mitä seuraavaksi

- Seuraavaksi: [Asiakkaan luominen LLM:n avulla](../03-llm-client/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vastuuvapauslauseke**:
Tämä asiakirja on käännetty käyttämällä tekoälypohjaista käännöspalvelua [Co-op Translator](https://github.com/Azure/co-op-translator). Vaikka pyrimme tarkkuuteen, otathan huomioon, että automaattiset käännökset saattavat sisältää virheitä tai epätarkkuuksia. Alkuperäinen asiakirja sen alkuperäiskielellä on virallinen lähde. Tärkeissä asioissa suositellaan ammattimaista ihmiskäännöstä. Emme ole vastuussa tämän käännöksen käytöstä aiheutuvista väärinymmärryksistä tai tulkinnoista.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->