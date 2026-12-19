# Asiakkaan luominen LLM:ää käyttäen

Tämä oppitunti perustuu versioon [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Taso:** Aloittelija. **Arvioitu kesto:** 45–90 minuuttia, käyttöönottoaika pois lukien
ja palvelun käyttöönotto. **Edellytys:** [Asiakkaan luominen](../02-client/README.md).
Osa esimerkeistä vaatii ulkoisen mallipalvelun ja tunnistetiedot.

**Oppimispolku:** [Edellinen: Asiakkaan luominen](../02-client/README.md) |
[Seuraava: VS Code](../04-vscode/README.md).

> [!NOTE]
> Java-asiakasesimerkit muodostavat yhteyden Streamable HTTP:n kautta osoitteessa
> `http://127.0.0.1:8080/mcp`. Java-laskinpalvelin neuvottelee MCP-yhteydestä
> `2026-07-28` nykyaikaisen etsinnän avulla ilman vanhanmallista varamenettelyä.

Tähän mennessä olet luonut palvelimen ja asiakkaan, joka kutsuu sitä suoraan. Tässä
oppitunnissa lisäät asiakkaaseen suuren kielimallin (LLM) . Malli voi
tulkita luonnollisella kielellä esitetyn pyynnön ja ehdottaa MCP-työkalua; asiakas
lähettää sitten työkalukutsun palvelimelle. Tarkista työkalukutsut ennen kuin sallit
sivuvaikutuksia aiheuttavia toimintoja. Python-, TypeScript-, .NET-, Java- ja Rust-
ratkaisut pyytävät hyväksyntää. Käytä harjoituksessa vain luotettuja, harmittomia työkaluja.
Alla olevissa opetuskatkelmissa ei kaikissa ole näitä hyväksyntätarkistuksia; käytä
linkitettyjä kokonaisia ratkaisuja sen sijaan, että kopioisit suojaamattoman katkelman.
Kehotteet, työkalujen määritykset ja joissakin esimerkeissä työkalujen tulokset lähetetään
mallipalveluntarjoajalle. Älä käytä arkaluonteisia tietoja ja tarkista palveluntarjoajan ehdot ja kustannukset.

## Yleiskatsaus

Opi, miten asiakas tarjoaa palvelimen työkaluja mallille ja käsittelee sen ehdottaman
työkalukutsun.

## Oppimistavoitteet

Oppitunnin lopussa osaat:

- Luoda asiakkaan, joka käyttää LLM:ää.
- Käyttää MCP-palvelinta saumattomasti LLM:n avulla.
- Parantaa loppukäyttäjän käyttökokemusta asiakkaan puolella.

## Lähestymistapa

Näin asiakas toimii palvelimen kanssa:

1. Muodosta yhteys palvelimeen ja hae sen työkalut sekä niiden syöteskeemat.
1. Lähetä käyttäjän pyyntö ja työkalujen määritykset mallille.
1. Jos malli ehdottaa työkalukutsua, lähetä kutsu palvelimelle.
1. Tarkastele palvelimen palauttamaa tulosta.

## Harjoitus: Asiakkaan luominen LLM:ää käyttäen

Tässä harjoituksessa opimme lisäämään LLM:n asiakkaaseemme.
Valitse yksi kieli ja noudata siihen linkitettyä ratkaisuopasta riippuvuuksien,
komentojen, odotetun toiminnan ja vianmäärityksen osalta. Koodikatkelmat havainnollistavat
kunkin vaiheen, mutta ne eivät kaikki ole itsenäisesti suoritettavia ohjelmia.

### Määritä mallipalveluntarjoaja

TypeScript-, .NET- ja Rust-esimerkeissä käytetään Microsoft Foundrya. Esimerkissä
[Python-esimerkki](./solution/python/README.md) käyttää OpenAI-yhteensopivaa
palveluntarjoajaa, ja alla olevassa Java-esimerkissä käytetään MiniMaxia. Määritä vain
valitsemasi kielen edellyttämä palveluntarjoaja.

Luo TypeScriptiä, .NET:iä tai Rustia varten Microsoft Foundry -resurssi,
ota käyttöön aktiivinen malli, kuten `gpt-5.1`, ja aseta nämä ympäristömuuttujat:

```bash
export AZURE_OPENAI_ENDPOINT="https://<resource-name>.openai.azure.com"
export AZURE_OPENAI_API_KEY="<api-key>"
export AZURE_OPENAI_DEPLOYMENT="gpt-5.1"
```

Käytä API-kutsuissa käyttöönoton nimeä. Se voi poiketa taustalla olevan mallin
nimestä. Tarkista
[Microsoft Foundryn mallien käytöstäpoistoaikataulu](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule)
ennen mallin valintaa.

GitHub Models poistettiin käytöstä 30. heinäkuuta 2026.

### -1- Yhteyden muodostaminen palvelimeen

Luodaan ensin asiakas:

#### TypeScript

Käytä [suoritettavaa TypeScript-ratkaisua](solution/typescript/README.md) Node.js 26.14.0:n kanssa. Se käyttää `@modelcontextprotocol/client@2.4.0` ja kiinnittää käyttöön nykyaikaisen etsinnän:

```typescript
import { Client } from "@modelcontextprotocol/client";
import { StdioClientTransport } from "@modelcontextprotocol/client/stdio";

const client = new Client({ name: "example-client", version: "1.0.0" }, {
  versionNegotiation: { mode: { pin: "2026-07-28" } },
});
await client.connect(new StdioClientTransport({ command: process.execPath, args: ["build/index.js"] }));
```

#### Python

Asenna riippuvuudet, määritä palveluntarjoaja ja suorita koko asiakasohjelma [Python-ratkaisuoppaan](./solution/python/README.md) avulla.
edeltävässä koodissa teimme seuraavaa:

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

Edeltävässä koodissa teimme seuraavaa:

- Tuo tarvittavat MCP-kirjastot
- Luo asiakas

#### .NET

Käytä [.NET-ratkaisuopasta](./solution/dotnet/README.md) kokoamaan
palvelimen ja asiakkaan ennen esimerkin suorittamista.

```csharp
using ModelContextProtocol.Client;
using ModelContextProtocol.Protocol;
using OpenAI;
using OpenAI.Chat;
using System.ClientModel;
using System.Text.Json;

var endpoint = Environment.GetEnvironmentVariable("AZURE_OPENAI_ENDPOINT");
var apiKey = Environment.GetEnvironmentVariable("AZURE_OPENAI_API_KEY");
var deployment = Environment.GetEnvironmentVariable("AZURE_OPENAI_DEPLOYMENT") ?? "gpt-5.1";
if (string.IsNullOrWhiteSpace(endpoint) || string.IsNullOrWhiteSpace(apiKey))
{
    Console.WriteLine("Please set AZURE_OPENAI_ENDPOINT and AZURE_OPENAI_API_KEY.");
    return;
}

var client = new ChatClient(
    model: deployment,
    credential: new ApiKeyCredential(apiKey),
    options: new OpenAIClientOptions
    {
        Endpoint = new Uri($"{endpoint.TrimEnd('/')}/openai/v1/")
    });

var clientTransport = new StdioClientTransport(new()
{
    Name = "Demo Server",
    Command = Environment.GetEnvironmentVariable("DOTNET_HOST_PATH") ?? "dotnet",
    Arguments = [Path.GetFullPath(Path.Combine(AppContext.BaseDirectory,
        "../../../../../../02-client/solution/server/bin/Debug/net10.0/server.dll"))],
    InheritEnvironmentVariables = false,
    EnvironmentVariables = new Dictionary<string, string?>
    {
        ["DOTNET_ROOT"] = Environment.GetEnvironmentVariable("DOTNET_ROOT")
    },
});

await using var mcpClient = await McpClient.CreateAsync(clientTransport,
    new McpClientOptions { ProtocolVersion = "2026-07-28" });
```

#### Java

Käynnistä laskinpalvelin
[Java-ratkaisuoppaassa](./solution/java/README.md).

Kopioi ensin LangChain4j-riippuvuudet `pom.xml` tiedostoon. Lisää nämä riippuvuudet MCP-integraatiota ja OpenAI-yhteensopivaa MiniMax-rajapintaa varten:

```xml
<properties>
    <java.version>25</java.version>
    <langchain4j.version>1.24.1</langchain4j.version>
</properties>

<!-- The LangChain4j BOM pins every LangChain4j module to the matching release -->
<dependencyManagement>
    <dependencies>
        <dependency>
            <groupId>dev.langchain4j</groupId>
            <artifactId>langchain4j-bom</artifactId>
            <version>${langchain4j.version}</version>
            <type>pom</type>
            <scope>import</scope>
        </dependency>
    </dependencies>
</dependencyManagement>

<dependencies>
    <!-- LangChain4j MCP Integration (the BOM selects the matching version) -->
    <dependency>
        <groupId>dev.langchain4j</groupId>
        <artifactId>langchain4j-mcp</artifactId>
    </dependency>

    <!-- OpenAI Official API Client (the BOM selects the matching version) -->
    <dependency>
        <groupId>dev.langchain4j</groupId>
        <artifactId>langchain4j-open-ai-official</artifactId>
    </dependency>

    <!-- Spring Boot Starter (optional, for production apps) -->
    <dependency>
        <groupId>org.springframework.boot</groupId>
        <artifactId>spring-boot-starter-actuator</artifactId>
    </dependency>
</dependencies>
```

Aseta MiniMax API -avaimesi sekä halutessasi päätepiste ja malli.
Oletusmalli on `MiniMax-M3.1-Flash`; käytä `MiniMax-M3` toista
nykyistä mallia varten. Nimenomaisesti määritetyt vanhat tai mukautetut `MINIMAX_MODEL_ID` arvot välitetään
sellaisinaan; saatavuus riippuu päätepisteestä. Jos `OPENAI_BASE_URL`
ei ole asetettu, `MINIMAX_REGION` tukee `global_en` ja `cn_zh`.

```bash
export OPENAI_API_KEY=your_minimax_api_key_here
export OPENAI_BASE_URL=https://api.minimax.io/v1
export MINIMAX_MODEL_ID=MiniMax-M3.1-Flash
```

Jos haluat valita päätepisteen alueen perusteella, jätä sen sijaan pois `OPENAI_BASE_URL`:

```bash
unset OPENAI_BASE_URL
export MINIMAX_REGION=cn_zh
```

Luo sitten Java-asiakasluokkasi:

```java
import dev.langchain4j.mcp.McpToolProvider;
import dev.langchain4j.mcp.client.DefaultMcpClient;
import dev.langchain4j.mcp.client.McpClient;
import dev.langchain4j.mcp.client.transport.McpTransport;
import dev.langchain4j.mcp.client.transport.http.StreamableHttpMcpTransport;
import dev.langchain4j.model.chat.ChatModel;
import dev.langchain4j.model.openaiofficial.OpenAiOfficialChatModel;
import dev.langchain4j.service.AiServices;
import dev.langchain4j.service.tool.ToolProvider;

import java.time.Duration;
import java.util.List;
import java.util.Map;
import java.util.TreeSet;

public class LangChain4jClient {

    private static final String DEFAULT_BASE_URL = "https://api.minimax.io/v1";
    private static final String DEFAULT_MODEL_ID = "MiniMax-M3.1-Flash";
    private static final Map<String, String> REGIONAL_BASE_URLS = Map.of(
            "global_en", "https://api.minimax.io/v1",
            "cn_zh", "https://api.minimaxi.com/v1");

    public static void main(String[] args) throws Exception {
        ChatModel model = OpenAiOfficialChatModel.builder()
                .baseUrl(resolveBaseUrl())
                .apiKey(requireEnv("OPENAI_API_KEY"))
                .timeout(Duration.ofSeconds(60))
                .modelName(resolveModelName())
                .build();

        // Create MCP transport for connecting to server
        McpTransport transport = StreamableHttpMcpTransport.builder()
                .url("http://127.0.0.1:8080/mcp")
                .timeout(Duration.ofSeconds(60))
                .build();

        // Create MCP client
        McpClient mcpClient = new DefaultMcpClient.Builder()
                .protocolVersion("2026-07-28")
                .subscribeToToolListChanges(false)
                .transport(transport)
                .build();
    }

    private static String resolveBaseUrl() {
        String baseUrl = System.getenv("OPENAI_BASE_URL");
        if (baseUrl != null && !baseUrl.isBlank()) {
            return baseUrl;
        }

        String region = System.getenv("MINIMAX_REGION");
        if (region == null || region.isBlank()) {
            return DEFAULT_BASE_URL;
        }

        String regionalBaseUrl = REGIONAL_BASE_URLS.get(region);
        if (regionalBaseUrl == null) {
            throw new IllegalArgumentException("Unsupported MINIMAX_REGION value: " + region
                    + ". Supported values: " + new TreeSet<>(REGIONAL_BASE_URLS.keySet()));
        }
        return regionalBaseUrl;
    }

    private static String resolveModelName() {
        String modelId = System.getenv("MINIMAX_MODEL_ID");
        if (modelId == null || modelId.isBlank()) {
            return DEFAULT_MODEL_ID;
        }
        // Preserve explicit legacy and custom model IDs.
        return modelId;
    }

    private static String requireEnv(String name) {
        String value = System.getenv(name);
        if (value == null || value.isBlank()) {
            throw new IllegalStateException(name + " environment variable is not set");
        }
        return value;
    }
}
```

Edeltävässä koodissa teimme seuraavaa:

- **Lisäsimme LangChain4j-riippuvuudet**: Niitä tarvitaan MCP-integraatioon ja OpenAI-yhteensopivaan MiniMax-rajapintaan
- **Toimme LangChain4j-kirjastot**: MCP-integraatiota ja OpenAI-keskustelumallin toiminnallisuutta varten
- **Loimme `ChatModel`**: Määritetty käyttämään MiniMaxia MiniMax API -avaimellasi, päätepisteelläsi ja tuetulla mallin tunnuksella
- **Määritimme HTTP-siirron**: Yhdistä MCP-palvelimeen osoitteessa `http://127.0.0.1:8080/mcp` Streamable HTTP:n avulla.
- **Loimme MCP-asiakkaan**: Se hoitaa viestinnän palvelimen kanssa
- **Käytimme LangChain4j:n sisäänrakennettua MCP-tukea**: Se yksinkertaistaa LLM:ien ja MCP-palvelimien integrointia

#### Rust

Säilössä oleva [Rust-ratkaisu](./solution/rust/README.md) käynnistää
[first-server Rust -esimerkin](../01-first-server/solution/rust/README.md) aliprosessina. Projektissa on jo nämä riippuvuudet:
aliprosessina. Projektissa on jo nämä riippuvuudet:

```toml
[dependencies]
async-openai = { version = "0.29.0", features = ["byot"] }
rmcp = { version = "3.12.1", features = ["client", "transport-child-process"] }
serde_json = "1.0.141"
tokio = { version = "1.46.1", features = ["rt-multi-thread"] }
```

> [!NOTE]
> Rustille ei ole virallista OpenAI-kirjastoa, mutta `async-openai` crate [on yhteisön ylläpitämä kirjasto](https://docs.rs/async-openai/latest/async_openai/) jota käytetään yleisesti.

Avaa `src/main.rs` tiedosto ja korvaa sen sisältö seuraavalla koodilla:

```rust
use async_openai::{Client, config::OpenAIConfig};
use rmcp::{
    RmcpError,
    model::{CallToolRequestParams, ClientConfig, ListToolsResult, ProtocolVersion},
    service::{ClientLifecycleMode, ClientServiceExt, RoleClient, RunningService},
    transport::{ConfigureCommandExt, TokioChildProcess},
};
use serde_json::{Value, json};
use std::error::Error;
use tokio::process::Command;

#[tokio::main]
async fn main() -> Result<(), Box<dyn Error>> {
    // Initial message
    let mut messages = vec![json!({"role": "user", "content": "What is the sum of 3 and 2?"})];

    // Setup OpenAI client
    let endpoint = std::env::var("AZURE_OPENAI_ENDPOINT")?;
    let api_key = std::env::var("AZURE_OPENAI_API_KEY")?;
    let openai_client = Client::with_config(
        OpenAIConfig::new()
            .with_api_base(format!("{}/openai/v1", endpoint.trim_end_matches('/')))
            .with_api_key(api_key),
    );

    // Setup MCP client (point to 01-first-server/solution/rust)
    let server_dir = std::path::Path::new(env!("CARGO_MANIFEST_DIR"))
        .parent() // solution
        .and_then(|p| p.parent()) // 03-llm-client
        .and_then(|p| p.parent()) // 03-GettingStarted
        .map(|p| p.join("01-first-server/solution/rust"))
        .expect("Failed to resolve server directory path");

    let mcp_client = ClientConfig::default()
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

    // TODO: Get MCP tool listing 

    // TODO: LLM conversation with tool calls

    Ok(())
}
```

Tämä koodi määrittää Rust-sovelluksen, joka muodostaa yhteyden MCP-palvelimeen ja
Microsoft Foundry -mallin käyttöönottoon LLM-vuorovaikutusta varten.

> [!IMPORTANT]
> Aseta `AZURE_OPENAI_ENDPOINT`, `AZURE_OPENAI_API_KEY`, ja
> `AZURE_OPENAI_DEPLOYMENT` ennen sovelluksen suorittamista.

Hienoa! Seuraavaksi luetellaan palvelimen ominaisuudet.

### -2- Palvelimen ominaisuuksien luetteloiminen

Muodostamme nyt yhteyden palvelimeen ja pyydämme siltä sen ominaisuudet:

#### TypeScript

Nouda työkalujen täydelliset skeemat. Älä lähetä mallille vain niiden `properties` arvoja:

```typescript
const toolsResult = await client.listTools();
const tools = toolsResult.tools.map(tool => ({
  type: "function" as const,
  function: { name: tool.name, description: tool.description, parameters: tool.inputSchema },
}));
```

#### Python

```python
resources = await client.list_resources()
print([str(resource.uri) for resource in resources.resources])
tools = await client.list_tools()
for tool in tools.tools:
    print(tool.name, tool.input_schema)
```

Lisäsimme seuraavaa:

- Luettele resurssit ja työkalut sekä tulosta ne. Työkalujen kohdalla luettelemme myös `input_schema` (työkalun `inputSchema` MCP-protokollassa,) jota käytämme myöhemmin.

#### .NET

```csharp
async Task<List<ChatTool>> GetMcpTools()
{
    Console.WriteLine("Listing tools");
    var tools = await mcpClient.ListToolsAsync();

    List<ChatTool> toolDefinitions = [];

    foreach (var tool in tools)
    {
        Console.WriteLine($"Connected to server with tools: {tool.Name}");
        Console.WriteLine($"Tool description: {tool.Description}");
        Console.WriteLine($"Tool parameters: {tool.JsonSchema}");

        // TODO: convert tool definition from MCP tool to LLm tool     
    }

    return toolDefinitions;
}
```

Edeltävässä koodissa teimme seuraavaa:

- Luetteloimme MCP-palvelimen käytettävissä olevat työkalut
- Luetteloimme jokaisesta työkalusta nimen, kuvauksen ja skeeman. Käytämme jälkimmäistä pian työkalujen kutsumiseen.

#### Java

Tämä opetuskatkelma ei pyydä hyväksyntää. Java
[ratkaisu](./solution/java/README.md) käärii palveluntarjoajan siten, että se vaatii
hyväksynnän ennen mallin ehdottaman työkalun suorittamista.

```java
// Create a tool provider that automatically discovers MCP tools
ToolProvider toolProvider = McpToolProvider.builder()
        .mcpClients(List.of(mcpClient))
        .build();

// The MCP tool provider automatically handles:
// - Listing available tools from the MCP server
// - Converting MCP tool schemas to LangChain4j format
// - Managing tool execution and responses
```

Edeltävässä koodissa teimme seuraavaa:

- Loimme `McpToolProvider` joka etsii ja rekisteröi MCP-palvelimen kaikki työkalut automaattisesti
- Työkalupalveluntarjoaja muuntaa MCP-työkalujen skeemat LangChain4j:n työkalumuotoon sisäisesti
- Tämä lähestymistapa poistaa manuaalisen työkalujen luetteloinnin ja muuntamisen tarpeen

#### Rust

MCP-palvelimen työkalut noudetaan käyttämällä `list_tools` -metodia. Lisää omassa `main` funktiossasi seuraava koodi MCP-asiakkaan määrityksen jälkeen:

```rust
// Get MCP tool listing 
let tools = mcp_client.list_tools(Default::default()).await?;
```

### -3- Palvelimen ominaisuuksien muuntaminen LLM-työkaluiksi

Palvelimen ominaisuuksien luetteloinnin jälkeen ne muunnetaan LLM:n ymmärtämään muotoon. Sen jälkeen voimme tarjota nämä ominaisuudet LLM:lle työkaluina.

#### TypeScript

Välitä koko MCP:n `inputSchema` mallifunktion `parameters`-arvona. Säilytä `type`, `properties`, `required`ja kaikki sisäkkäiset rajoitteet ennallaan:

```typescript
import type { Tool } from "@modelcontextprotocol/client";

function openAiToolAdapter(tool: Tool) {
  return {
    type: "function" as const,
    function: { name: tool.name, description: tool.description, parameters: tool.inputSchema },
  };
}
```

#### Python

1. Luodaan ensin seuraava muunnosfunktio

    ```python
    def convert_to_llm_tool(tool):
        return {
            "type": "function",
            "function": {
                "name": tool.name,
                "description": tool.description or tool.name,
                "parameters": tool.input_schema,
            },
        }
    ```

    Yllä olevassa funktiossa `convert_to_llm_tools` muunnamme MCP-työkalun vastauksen LLM:n ymmärtämään muotoon.

2. Päivitetään seuraavaksi asiakaskoodia tämän funktion käyttämiseksi näin:

    ```python
    functions = [convert_to_llm_tool(tool) for tool in tools.tools]
    ```

    Tässä lisätään kutsu funktioon `convert_to_llm_tool` joka muuntaa MCP-työkalun vastauksen muotoon, jonka voimme myöhemmin antaa LLM:lle.

#### .NET

1. Lisätään koodi, joka muuntaa MCP-työkalun vastauksen LLM:n ymmärtämään muotoon

```csharp
ChatTool ConvertFrom(string name, string description, JsonElement jsonElement)
{ 
    return ChatTool.CreateFunctionTool(
        functionName: name,
        functionDescription: description,
        functionParameters: BinaryData.FromString(jsonElement.GetRawText()));
}
```

Edeltävässä koodissa teimme seuraavaa:

- Loimme funktion `ConvertFrom` joka vastaanottaa nimen, kuvauksen ja syöteskeeman.
- Loimme OpenAI- `ChatTool` MCP-työkalun JSON-skeemasta.

2. Katsotaan, miten voimme päivittää aiempaa koodia tämän funktion hyödyntämiseksi:

    ```csharp
    async Task<List<ChatTool>> GetMcpTools()
    {
        Console.WriteLine("Listing tools");
        var tools = await mcpClient.ListToolsAsync();

        List<ChatTool> toolDefinitions = [];

        foreach (var tool in tools)
        {
            Console.WriteLine($"Connected to server with tools: {tool.Name}");
            Console.WriteLine($"Tool description: {tool.Description}");
            Console.WriteLine($"Tool parameters: {tool.JsonSchema}");

            var def = ConvertFrom(tool.Name, tool.Description, tool.JsonSchema);
            Console.WriteLine($"Tool definition: {def}");
            toolDefinitions.Add(def);
        }

        return toolDefinitions;
    }
    ```

Edeltävässä koodissa teimme seuraavaa:

- Päivitä funktio muuntamaan MCP-työkalun vastaus LLM-työkaluksi. Tarkastellaan lisättyä koodia:

   ```csharp
   var def = ConvertFrom(tool.Name, tool.Description, tool.JsonSchema);
   Console.WriteLine($"Tool definition: {def}");
   toolDefinitions.Add(def);
   ```

Välitä koko `Tool.JsonSchema` arvo funktiolle `ConvertFrom`, mukaan lukien `type`, `properties`ja `required`. Pelkän `properties` arvon välittäminen kadottaa validointirajoitteet. Paikallinen mallivalaisin varmistaa, että koko skeema säilyy.

#### Java

```java
// Create a Bot interface for natural language interaction
public interface Bot {
    String chat(String prompt);
}

// Configure the AI service with LLM and MCP tools
Bot bot = AiServices.builder(Bot.class)
        .chatModel(model)
        .toolProvider(toolProvider)
        .build();
```

Edeltävässä koodissa teimme seuraavaa:

- Määrittelimme yksinkertaisen `Bot` käyttöliittymän luonnollisen kielen vuorovaikutusta varten
- Käytimme LangChain4j:n `AiServices` sitoa LLM:n automaattisesti MCP-työkalupalveluntarjoajaan
- Kehys käsittelee työkalujen skeemojen muuntamisen ja funktiokutsut automaattisesti taustalla
- Tämä lähestymistapa poistaa manuaalisen työkalujen muuntamisen – LangChain4j hoitaa kaiken MCP-työkalujen muuntamiseen LLM-yhteensopivaan muotoon liittyvän työn

#### Rust

Muuntaaksemme MCP-työkalun vastauksen LLM:n ymmärtämään muotoon lisäämme apufunktion, joka muotoilee työkaluluettelon. Lisää seuraava koodi `main.rs` tiedostoon, `main` funktion alapuolelle. Tätä kutsutaan, kun LLM:lle tehdään pyyntöjä:

```rust
fn format_tools(tools: &ListToolsResult) -> Result<Vec<Value>, Box<dyn Error>> {
    let tools_json = serde_json::to_value(tools)?;
    let tools_array = tools_json["tools"]
        .as_array()
        .ok_or("Missing MCP tools list")?;

    let formatted_tools = tools_array
        .iter()
        .map(|tool| {
            json!({
                "type": "function",
                "function": {
                    "name": tool["name"],
                    "description": tool["description"],
                    "parameters": tool["inputSchema"]
                }
            })
        })
        .collect();

    Ok(formatted_tools)
}
```

Hienoa, nyt voimme käsitellä käyttäjien pyyntöjä. Siirrytään siis siihen seuraavaksi.

### -4- Käyttäjän kehotteen käsittely

Tässä koodin osassa käsittelemme käyttäjien pyyntöjä.

#### TypeScript

TypeScript [ratkaisu](./solution/typescript/README.md) validoi mallin toimittamat argumentit ja pyytää
niiden hyväksyntää. Seuraava opetuskatkelma kutsuu työkaluja automaattisesti; älä käytä sitä sivuvaikutuksia aiheuttavien työkalujen kanssa. Suorita
paikallista mallivalaisinta varten; Azure OpenAI -kutsut edellyttävät
`npm test` tunnistetietoja, eikä niitä käsitellä tässä testissä.
tunnistetietoja, eikä niitä käsitellä tässä testissä.

```typescript
import { Client, type Tool } from "@modelcontextprotocol/client";
import { StdioClientTransport } from "@modelcontextprotocol/client/stdio";
import type { Transport } from "@modelcontextprotocol/client";
import OpenAI from "openai";
import { z } from "zod"; // Import zod for schema validation

class MyClient {
    private openai: OpenAI;
    private client: Client;
    constructor(){
      const endpoint = process.env.AZURE_OPENAI_ENDPOINT;
      const apiKey = process.env.AZURE_OPENAI_API_KEY;
      if (!endpoint || !apiKey) {
        throw new Error("AZURE_OPENAI_ENDPOINT and AZURE_OPENAI_API_KEY are required");
      }

        this.openai = new OpenAI({
        baseURL: `${endpoint.replace(/\/$/, "")}/openai/v1/`,
        apiKey,
        });



        this.client = new Client(
            {
                name: "example-client",
                version: "1.0.0"
            },
            {
              capabilities: {},
              versionNegotiation: { mode: { pin: "2026-07-28" } }
            }
            );    
    }

    async connectToServer(transport: Transport) {
        await this.client.connect(transport);
        console.error("MCPClient started on stdin/stdout");
        try {
          await this.run();
        } finally {
          // Close the connection so the process can exit
          await this.client.close();
        }
    }

    openAiToolAdapter(tool: Tool) {
          return {
            type: "function" as const, // Explicitly set type to "function"
            function: {
              name: tool.name,
              description: tool.description,
              parameters: tool.inputSchema,
            },
          };
    }

    async callTools(
        tool_calls: OpenAI.Chat.Completions.ChatCompletionMessageToolCall[]
      ) {
        for (const tool_call of tool_calls) {
          if (tool_call.type !== "function") {
            throw new Error(`Unsupported tool call type: ${tool_call.type}`);
          }
          const toolName = tool_call.function.name;
          const args = tool_call.function.arguments;

          console.log(`Calling tool ${toolName} with args ${JSON.stringify(args)}`);


          // 2. Call the server's tool 
          const toolResult = await this.client.callTool({
            name: toolName,
            arguments: z.record(z.string(), z.unknown()).parse(JSON.parse(args)),
          });

          console.log("Tool result: ", toolResult);

          // 3. Do something with the result
          // TODO  

         }
    }

    async run() {
        console.log("Asking server for available tools");
        const toolsResult = await this.client.listTools();
        const tools = toolsResult.tools.map((tool) => {
            return this.openAiToolAdapter({
              name: tool.name,
              description: tool.description,
              inputSchema: tool.inputSchema,
            });
        });

        const messages: OpenAI.Chat.Completions.ChatCompletionMessageParam[] = [
            {
                role: "user",
                content: "What is the sum of 2 and 3?",
            },
        ];

        console.log("Querying LLM: ", messages[0].content);
        let response = this.openai.chat.completions.create({
          model: process.env.AZURE_OPENAI_DEPLOYMENT ?? "gpt-5.1",
          max_completion_tokens: 1000,
            messages,
            tools: tools,
        });    

        // 1. Go through the LLM response, for each choice, check if it has tool calls
        for (const choice of (await response).choices) {
          const message = choice.message;
          if (message.tool_calls) {
              console.log("Making tool call")
              await this.callTools(message.tool_calls);
          }
        }
    }

}

let client = new MyClient();
 const transport = new StdioClientTransport({
            command: "node",
            args: ["./build/index.js"]
        });

await client.connectToServer(transport);
```

#### Python

1. Lisätään tarvittavat tuonnit LLM:n kutsumista varten

    ```python
    import json
    import os
    from openai import AsyncOpenAI
    ```

2. Lisätään seuraavaksi funktio, joka kutsuu LLM:ää. Tämä opetuskatkelma suorittaa
    kutsut automaattisesti;
    [Python-ratkaisu](./solution/python/README.md) vaatii sen sijaan hyväksynnän.
    Tässä esimerkissä käytetään
    aktiivista `gpt-5.1` mallia. Tarkista
    [Microsoft Foundryn mallien käytöstäpoistoaikataulu](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule)
    valitessasi sovelluksellesi mallia.

    ```python
    async def answer(client: Client, provider: AsyncOpenAI, model: str, prompt: str) -> str:
        """Return tool results to the model before requesting its final answer."""
        tools = (await client.list_tools()).tools
        definitions = [
            {"type": "function", "function": {
                "name": tool.name,
                "description": tool.description or tool.name,
                "parameters": tool.input_schema,
            }}
            for tool in tools
        ]
        allowed = {tool.name for tool in tools}
        messages = [{"role": "user", "content": prompt}]
        response = await provider.chat.completions.create(model=model, messages=messages, tools=definitions)
        message = response.choices[0].message
        messages.append(message.model_dump(exclude_none=True))
        for call in message.tool_calls or []:
            if call.type != "function" or call.function.name not in allowed:
                raise ValueError("Provider requested an unadvertised tool")
            arguments = json.loads(call.function.arguments)
            if not isinstance(arguments, dict):
                raise ValueError("Tool arguments must be a JSON object")
            result = await client.call_tool(call.function.name, arguments)
            messages.append({
                "role": "tool",
                "tool_call_id": call.id,
                "content": result.model_dump_json(by_alias=True, exclude_none=True),
            })
        if message.tool_calls:
            response = await provider.chat.completions.create(model=model, messages=messages)
            message = response.choices[0].message
        if not message.content:
            raise RuntimeError("The provider returned no final answer")
        return message.content
    ```

    Edeltävässä koodissa teimme seuraavaa:

    - Passed our functions, that we found on the MCP server and converted, to the LLM.
    - Then we called the LLM with said functions.
    - Then, we're inspecting the result to see what functions we should call, if any.
    - Finally, we pass an array of functions to call.

3. Viimeinen vaihe, päivitetään pääkoodimme:

    ```python
    # Inside the connected Client block; configure these values in .env.
    async with AsyncOpenAI(
        base_url=os.environ["OPENAI_BASE_URL"], api_key=os.environ["OPENAI_API_KEY"],
    ) as provider:
        print(await answer(client, provider, os.environ["OPENAI_MODEL"], "Add 2 to 20"))
    ```

    Siinä se, viimeinen vaihe. Yllä olevassa koodissa:

    - Calling an MCP tool via `call_tool` using a function that the LLM thought we should call based on our prompt.
    - Printing the result of the tool call to the MCP Server.

#### .NET

Seuraavat opetuskatkelmat suorittavat ehdotetut työkalut ilman hyväksyntää.
Käytä [.NET-ratkaisua](./solution/dotnet/README.md) tarkistaaksesi ja hyväksyäksesi
työkalun nimen ja argumentit ennen suorittamista.

1. Näytetään koodia LLM-kehotepyynnön tekemiseen:

    ```csharp
    var tools = await GetMcpTools();

    for (int i = 0; i < tools.Count; i++)
    {
        var tool = tools[i];
        Console.WriteLine($"MCP Tools def: {i}: {tool}");
    }

    // 0. Define the chat history and the user message
    var userMessage = "add 2 and 4";

    chatHistory.Add(new UserChatMessage(userMessage));


    // 2. Define options, including the tools
    var options = new ChatCompletionOptions
    {
        Tools = { tools[0] }
    };

    // 3. Call the model  

    ChatCompletion response = await client.CompleteChatAsync(chatHistory, options);
    var content = response.Content.FirstOrDefault()?.Text;

    ```

    Edeltävässä koodissa olemme:

    - Fetched tools from the MCP server, `var tools = await GetMcpTools()`.
    - Defined a user prompt `userMessage`.
    - Constructor an options object specifying model and tools.
    - Made a request towards the LLM.

2. Vielä yksi vaihe: katsotaan, uskooko LLM, että meidän pitäisi kutsua funktiota:

    ```csharp
    // 4. Check if the response contains a function call
    for (int i = 0; i < response.ToolCalls.Count; i++)
    {
        var call = response.ToolCalls[i];
        Console.WriteLine($"Tool call {i}: {call.FunctionName} with arguments {call.FunctionArguments}");
        //Tool call 0: add with arguments {"a":2,"b":4}

        var dict = JsonSerializer.Deserialize<Dictionary<string, object>>(call.FunctionArguments);
        var result = await mcpClient.CallToolAsync(
            call.FunctionName,
            dict!,
            cancellationToken: CancellationToken.None
        );

        var textBlock = result.Content.OfType<TextContentBlock>().FirstOrDefault();
        if (textBlock != null)
        {
            Console.WriteLine(textBlock.Text);
        }

    }
    ```

    Edeltävässä koodissa olemme:

    - Looped through a list of function calls.
    - For each tool call, parse out name and arguments and call the tool on the MCP server using the MCP client. Finally we print the results.

Tässä koodi kokonaisuudessaan:

```csharp
using ModelContextProtocol.Client;
using ModelContextProtocol.Protocol;
using OpenAI;
using OpenAI.Chat;
using System.ClientModel;
using System.Text.Json;

var endpoint = Environment.GetEnvironmentVariable("AZURE_OPENAI_ENDPOINT");
var apiKey = Environment.GetEnvironmentVariable("AZURE_OPENAI_API_KEY");
var deployment = Environment.GetEnvironmentVariable("AZURE_OPENAI_DEPLOYMENT") ?? "gpt-5.1";
if (string.IsNullOrWhiteSpace(endpoint) || string.IsNullOrWhiteSpace(apiKey))
{
    Console.WriteLine("Please set AZURE_OPENAI_ENDPOINT and AZURE_OPENAI_API_KEY.");
    return;
}

var client = new ChatClient(
    model: deployment,
    credential: new ApiKeyCredential(apiKey),
    options: new OpenAIClientOptions
    {
        Endpoint = new Uri($"{endpoint.TrimEnd('/')}/openai/v1/")
    });
var chatHistory = new List<ChatMessage>
{
    new SystemChatMessage("You are a helpful assistant that knows about AI")
};

var clientTransport = new StdioClientTransport(new()
{
    Name = "Demo Server",
    Command = Environment.GetEnvironmentVariable("DOTNET_HOST_PATH") ?? "dotnet",
    Arguments = [Path.GetFullPath(Path.Combine(AppContext.BaseDirectory,
        "../../../../../../02-client/solution/server/bin/Debug/net10.0/server.dll"))],
    InheritEnvironmentVariables = false,
    EnvironmentVariables = new Dictionary<string, string?>
    {
        ["DOTNET_ROOT"] = Environment.GetEnvironmentVariable("DOTNET_ROOT")
    },
});

Console.WriteLine("Setting up stdio transport");

await using var mcpClient = await McpClient.CreateAsync(clientTransport,
    new McpClientOptions { ProtocolVersion = "2026-07-28" });

ChatTool ConvertFrom(string name, string description, JsonElement jsonElement)
{ 
    return ChatTool.CreateFunctionTool(
        functionName: name,
        functionDescription: description,
        functionParameters: BinaryData.FromString(jsonElement.GetRawText()));
}

async Task<List<ChatTool>> GetMcpTools()
{
    Console.WriteLine("Listing tools");
    var tools = await mcpClient.ListToolsAsync();

    List<ChatTool> toolDefinitions = [];

    foreach (var tool in tools)
    {
        Console.WriteLine($"Connected to server with tools: {tool.Name}");
        Console.WriteLine($"Tool description: {tool.Description}");
        Console.WriteLine($"Tool parameters: {tool.JsonSchema}");

        var def = ConvertFrom(tool.Name, tool.Description, tool.JsonSchema);
        Console.WriteLine($"Tool definition: {def}");
        toolDefinitions.Add(def);
    }

    return toolDefinitions;
}

// 1. List tools on mcp server

var tools = await GetMcpTools();
for (int i = 0; i < tools.Count; i++)
{
    var tool = tools[i];
    Console.WriteLine($"MCP Tools def: {i}: {tool}");
}

// 2. Define the chat history and the user message
var userMessage = "add 2 and 4";

chatHistory.Add(new UserChatMessage(userMessage));

// 3. Define options, including the tools
var options = new ChatCompletionOptions
{
    Tools = { tools[0] }
};

// 4. Call the model  

ChatCompletion response = await client.CompleteChatAsync(chatHistory, options);
var content = response.Content.FirstOrDefault()?.Text;

// 5. Check if the response contains a function call
for (int i = 0; i < response.ToolCalls.Count; i++)
{
    var call = response.ToolCalls[i];
    Console.WriteLine($"Tool call {i}: {call.FunctionName} with arguments {call.FunctionArguments}");
    //Tool call 0: add with arguments {"a":2,"b":4}

    var dict = JsonSerializer.Deserialize<Dictionary<string, object>>(call.FunctionArguments);
    var result = await mcpClient.CallToolAsync(
        call.FunctionName,
        dict!,
        cancellationToken: CancellationToken.None
    );

    var textBlock = result.Content.OfType<TextContentBlock>().FirstOrDefault();
    if (textBlock != null)
    {
        Console.WriteLine(textBlock.Text);
    }

}

// 6. Print the generic response
Console.WriteLine($"Assistant response: {content}");
```

#### Java

```java
try {
    // Execute natural language requests that automatically use MCP tools
    String response = bot.chat("Calculate the sum of 24.5 and 17.3 using the calculator service");
    System.out.println(response);

    response = bot.chat("What's the square root of 144?");
    System.out.println(response);

    response = bot.chat("Show me the help for the calculator service");
    System.out.println(response);
} finally {
    mcpClient.close();
}
```

Edeltävässä koodissa olemme:

- Käytimme yksinkertaisia luonnollisen kielen kehotteita MCP-palvelimen työkalujen kanssa vuorovaikuttamiseen
- LangChain4j-kehys käsittelee automaattisesti:
  - Käyttäjän kehotteiden muuntamisen työkalukutsuiksi tarvittaessa
  - Sopivien MCP-työkalujen kutsumisen LLM:n päätöksen perusteella
  - Keskustelun kulun hallinnan LLM:n ja MCP-palvelimen välillä
- Metodi `bot.chat()` palauttaa luonnollisen kielen vastauksia, jotka voivat sisältää MCP-työkalujen suoritusten tuloksia
- Tämä lähestymistapa tarjoaa saumattoman käyttökokemuksen, jossa käyttäjien ei tarvitse tietää taustalla olevasta MCP-toteutuksesta

Koko asiakasohjelman, myös `Bot` rajapinnan, katso
[Java-ratkaisuopas](./solution/java/README.md).

#### Rust

Suurin osa työstä tapahtuu tässä. Kutsumme LLM:ää käyttäjän alkuperäisellä kehotteella ja käsittelemme sitten vastauksen selvittääksemme, pitääkö työkaluja kutsua. Jos pitää, kutsumme kyseisiä työkaluja ja jatkamme keskustelua LLM:n kanssa, kunnes työkaluja ei enää tarvitse kutsua ja saamme lopullisen vastauksen.

Seuraava opetuskatkelma suorittaa ehdotetut työkalut ilman hyväksyntää.
Käytä [Rust-ratkaisua](./solution/rust/README.md) tarkistaaksesi ja hyväksyäksesi
työkalun nimen ja argumentit ennen suorittamista.

Teemme useita kutsuja LLM:lle, joten määritellään funktio, joka käsittelee LLM-kutsun. Lisää seuraava funktio `main.rs` tiedostoon:

```rust
async fn call_llm(
    client: &Client<OpenAIConfig>,
    messages: &[Value],
    tools: &ListToolsResult,
) -> Result<Value, Box<dyn Error>> {
    let model = std::env::var("AZURE_OPENAI_DEPLOYMENT").unwrap_or_else(|_| "gpt-5.1".to_string());
    let response = client
        .chat()
        .create_byot(json!({
            "messages": messages,
            "model": model,
            "tools": format_tools(tools)?,
        }))
        .await?;
    Ok(response)
}
```

Tämä funktio ottaa LLM-asiakasohjelman, viestiluettelon (mukaan lukien käyttäjän kehotteen), MCP-palvelimen työkalut ja lähettää pyynnön LLM:lle sekä palauttaa vastauksen.

LLM:n vastaus sisältää taulukon `choices`. Meidän on käsiteltävä tulosta nähdäksemme, onko siinä `tool_calls` . Näin saamme tietää, pyytääkö LLM tietyn työkalun kutsumista argumentteineen. Lisää seuraava koodi `main.rs` tiedoston loppuun funktiota varten, joka käsittelee LLM:n vastauksen:

```rust
async fn process_llm_response(
    llm_response: &Value,
    mcp_client: &RunningService<RoleClient, ClientConfig>,
    openai_client: &Client<OpenAIConfig>,
    mcp_tools: &ListToolsResult,
    messages: &mut Vec<Value>,
) -> Result<(), Box<dyn Error>> {
    let Some(message) = llm_response
        .get("choices")
        .and_then(|c| c.as_array())
        .and_then(|choices| choices.first())
        .and_then(|choice| choice.get("message"))
    else {
        return Err("Model response is missing choices[0].message".into());
    };

    // Print content if available
    if let Some(content) = message.get("content").and_then(|c| c.as_str()) {
        println!("🤖 {}", content);
    }

    // Handle tool calls
    if let Some(tool_calls) = message.get("tool_calls").and_then(|tc| tc.as_array()) {
        messages.push(message.clone()); // Add assistant message

        // Execute each tool call
        for tool_call in tool_calls {
            let (tool_id, name, args) = extract_tool_call_info(tool_call)?;
            println!("⚡ Calling tool: {}", name);

            let result =
                mcp_client
                    .call_tool(CallToolRequestParams::new(name).with_arguments(
                        serde_json::from_str::<serde_json::Map<String, Value>>(&args)?,
                    ))
                    .await?;

            // Add tool result to messages
            messages.push(json!({
                "role": "tool",
                "tool_call_id": tool_id,
                "content": serde_json::to_string_pretty(&result)?
            }));
        }

        // Continue conversation with tool results
        let response = call_llm(openai_client, messages, mcp_tools).await?;
        Box::pin(process_llm_response(
            &response,
            mcp_client,
            openai_client,
            mcp_tools,
            messages,
        ))
        .await?;
    }
    Ok(())
}
```

Jos `tool_calls` on, se poimii työkalun tiedot, kutsuu MCP-palvelinta työkalupyynnöllä ja lisää tulokset keskusteluviesteihin. Sen jälkeen se jatkaa keskustelua LLM:n kanssa, ja viestit päivitetään avustajan vastauksella ja työkalukutsujen tuloksilla.

LLM:n MCP-kutsuja varten palauttamien työkalukutsutietojen poimimiseksi lisäämme toisen apufunktion, joka poimii kaiken kutsun tekemiseen tarvittavan. Lisää seuraava koodi `main.rs` tiedoston loppuun:

```rust
fn extract_tool_call_info(tool_call: &Value) -> Result<(String, String, String), Box<dyn Error>> {
    let tool_id = tool_call
        .get("id")
        .and_then(|id| id.as_str())
        .filter(|value| !value.is_empty())
        .ok_or("Missing tool call id")?
        .to_string();
    let function = tool_call.get("function").ok_or("Missing function")?;
    let name = function
        .get("name")
        .and_then(|n| n.as_str())
        .filter(|value| !value.is_empty())
        .ok_or("Missing tool name")?
        .to_string();
    let args = function
        .get("arguments")
        .and_then(|a| a.as_str())
        .ok_or("Missing tool arguments")?
        .to_string();
    Ok((tool_id, name, args))
}
```

Kun kaikki osat ovat paikoillaan, voimme nyt käsitellä alkuperäisen käyttäjän kehotteen ja kutsua LLM:ää. Päivitä `main` funktiosi sisältämään seuraava koodi:

```rust
// LLM conversation with tool calls
let response = call_llm(&openai_client, &messages, &tools).await?;
process_llm_response(
    &response,
    &mcp_client,
    &openai_client,
    &tools,
    &mut messages,
)
.await?;
mcp_client.cancel().await?;
```

Tämä kysyy LLM:ltä alkuperäisellä käyttäjän kehotteella kahden luvun summaa ja käsittelee vastauksen työkalukutsujen dynaamista käsittelyä varten.

Hienoa, onnistuit!!

## Tehtävä

Ota harjoituksen koodi ja laajenna palvelinta lisäämällä siihen työkaluja. Luo sitten harjoituksen tapaan LLM:ää käyttävä asiakasohjelma ja testaa sitä erilaisilla kehotteilla varmistaaksesi, että kaikkia palvelimesi työkaluja kutsutaan dynaamisesti. Tällä tavalla rakennettu asiakasohjelma tarjoaa loppukäyttäjälle erinomaisen käyttökokemuksen: hän voi käyttää tarkkojen asiakaskomentojen sijaan kehotteita eikä hänen tarvitse tietää, että MCP-palvelinta kutsutaan.

## Ratkaisu

[Ratkaisu](./solution/README.md)

## Tärkeimmät opit

- LLM:n lisääminen asiakasohjelmaan tarjoaa käyttäjille paremman tavan käyttää MCP-palvelimia.
- MCP-palvelimen vastaus on muunnettava muotoon, jonka LLM ymmärtää.

## Testaa ymmärryksesi

Suorittaako malli MCP-työkalun suoraan? Ei. Asiakasohjelma vastaanottaa
mallin työkalunvalinnan ja kutsuu palvelinta. Jotkin asiakasohjelmat palauttavat tuloksen
mallille; TypeScript- ja .NET-esimerkeissä se tulostetaan sen sijaan.

## Esimerkit

- [Java-laskin](../samples/java/calculator/README.md)
- [.NET-laskin](../../../../03-GettingStarted/samples/csharp)
- [JavaScript-laskin](../samples/javascript/README.md)
- [TypeScript-laskin](../samples/typescript/README.md)
- [Python-laskin](../../../../03-GettingStarted/samples/python)
- [Rust-laskin](../../../../03-GettingStarted/samples/rust)

## Lisäresurssit

## Mitä seuraavaksi

- Seuraavaksi: [Palvelimen käyttäminen Visual Studio Codessa](../04-vscode/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vastuuvapauslauseke**:
Tämä asiakirja on käännetty käyttämällä tekoälypohjaista käännöspalvelua [Co-op Translator](https://github.com/Azure/co-op-translator). Vaikka pyrimme tarkkuuteen, otathan huomioon, että automaattiset käännökset saattavat sisältää virheitä tai epätarkkuuksia. Alkuperäinen asiakirja sen alkuperäiskielellä on virallinen lähde. Tärkeissä asioissa suositellaan ammattimaista ihmiskäännöstä. Emme ole vastuussa tämän käännöksen käytöstä aiheutuvista väärinymmärryksistä tai tulkinnoista.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->